#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/scripts/detect_codex.sh plugins/spec-distill/scripts/codex-killswitch.conf shared/docreview/scripts/docreview_state.py plugins/spec-distill/scripts/build_brief_bundle.py shared/docreview/scripts/docreview_route.py
#
# `reviewing-brief` 의 codex 게이트 fence · `## 입력` · `## 번들` 블록을 **잘라내 차가운 셸
# (`env -i`)에서 실행**해 디스크 사후상태를 잰다. 읽어서 판정하지 않는다 — 읽으면 옳아 보이는
# fence 가 미할당 변수로 죽는 결함은 실행으로만 드러난다.
#
# 축은 `test_reviewing_spec_residue.sh` 와 같다:
#   A  돌지 못한 경로마다 직전 라운드 codex 산출물 자리에 이번 라운드의 사유가 남는가
#   D  하류(`prepare-recritic`)가 실제로 무엇을 섭취하는가 — 대조군과 같은가
#   A3 산출물을 치우지 못하는 조합에서 하류의 시점 판별이 막는가(그 전제 포함)
#   E  앞 블록의 `set -euo pipefail` 을 물려받아도 같은 사후상태 · 같은 판결인가
#   P  문서별 자리가 실행으로 갈리는가 · S 문서를 모르는 라운드가 다른 문서의 산출물을 건드리지 않는가
# 이 자리에만 있는 것:
#   · 게이트 입력이 하나 더 있다(번들) — 번들 부재도 codex 를 건너뛰는 skip 경로다(A·E 번들 부재).
#   · P×자리 — 같은 세션에서 design doc 자리(`spec-review`)와 brief 자리가 다른 자리를 받는가.
#   · S×자리 — payload 를 모르는 brief 쪽 fence 가 design doc 자리와 brief 자리의 어느 것도 건드리지 않는가.
#   · B 번들 조립이 실패한 라운드가 직전 번들을 남기지 않는가, 그 뒤 fence 가 codex 를 건너뛰는가.
#   · H 따로 도는 블록(Bash 호출마다 새 셸) — `## 입력` 만 돌아도 payload 가 절대경로가 되는가(I1),
#     `## 번들` 이 머리 없이 들어온 상대경로로도 조립되는가, 진입 게이트 실패가 직전 번들을 세 층으로
#     치우는가(M2), 상태 디렉토리 부재의 사유를 가르는가, 따로 돈 degrade-append 의 record 가 원장 또는
#     두 번째 채널에 닿는가(M3).
#   · Q 재비판을 건너뛴 라운드(`finalize --recritic-skipped`)를 엔진이 게이트 첫 줄 경고로 내는가(brief 프로필).
# 실제로 띄운 라운드와 모델 판단 건너뜀은 `shared/tests/test_codex_rounds.py` 가 잰다.
# 스크립트는 모두 리포 정본을 복사해 쓴다. PATH 는 진짜 `$PATH` 를
# 이어붙이지 않는다 — 실제 codex 로 새는 경로를 막는다. 리포의 배포 지점은 건드리지 않는다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SKILL="$ROOT/plugins/spec-distill/skills/reviewing-brief/SKILL.md"
SPEC_SKILL="$ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/scripts/detect_codex.sh"
  echo "plugins/spec-distill/scripts/codex-killswitch.conf"
  echo "shared/docreview/scripts/docreview_state.py"
  echo "plugins/spec-distill/scripts/build_brief_bundle.py"
  echo "shared/docreview/scripts/docreview_route.py"
  exit 0
fi

. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1

# macOS 기본 TMPDIR 는 / 로 끝난다 — `"${TMPDIR:-/tmp}/x"` 가 // 를 만들면 정규화된 경로와 글자로 견주는 단언이 어긋난다.
case "${TMPDIR:-}" in ?*/) TMPDIR="${TMPDIR%/}" ;; esac
# 임시 폴더가 git 레포 안이면 그 바깥 레포의 리뷰 기록 폴더에 시험용 폴더가 남는다 — 그때는 /tmp 를 쓴다.
# 아래 `env -i` 하위 셸처럼 물려받은 GIT_* 없이 본다(GIT_CEILING_DIRECTORIES 가 있으면 레포 밖으로 보인다).
if env -i PATH="$PATH" HOME="${HOME:-/}" git -C "${TMPDIR:-/tmp}" rev-parse --git-dir >/dev/null 2>&1; then TMPDIR=/tmp; fi
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/sd-rb-residue.XXXXXX")" || { echo "scratch 생성 실패" >&2; exit 1; }
cleanup() { chmod -R u+w "$SCRATCH" 2>/dev/null; rm -rf "$SCRATCH"; }
trap cleanup EXIT

OLD='STALE_BRIEF_ROUND1_k3'

# ── 블록 추출 ────────────────────────────────────────────────────────────────
cut_fence() {   # cut_fence <SKILL> → codex-gate 마커 사이의 bash 블록
  awk '/codex-gate:begin[[:space:]]+runner=codex_review\.py/ {g=1; next}
       /codex-gate:end/ {g=0}
       g && /^```bash$/ {b=1; next}
       g && b && /^```$/ {b=0; next}
       g && b' "$1"
}
cut_block() {   # cut_block <SKILL> <절 헤딩 정규식> → 그 절의 첫 bash 블록
  H="$2" awk '$0 ~ ENVIRON["H"] {s=1; next}
       s && /^## / {exit}
       s && !done && /^```bash$/ {b=1; next}
       s && b && /^```$/ {b=0; done=1; next}
       s && b' "$1"
}
cut_block_with() {   # cut_block_with <SKILL> <절 헤딩 정규식> <줄 정규식> → 그 절에서 그 줄을 담은 첫 bash 블록
  H="$2" P="$3" awk '$0 ~ ENVIRON["H"] {s=1; next}
       s && /^## / {exit}
       s && /^```bash$/ {b=1; buf=""; has=0; next}
       s && b && /^```$/ {b=0; if (has && !done) {printf "%s", buf; done=1}; next}
       s && b {buf = buf $0 "\n"; if ($0 ~ ENVIRON["P"]) has=1}' "$1"
}
FENCE="$SCRATCH/fence.sh";  cut_fence "$SKILL" > "$FENCE"
INPUT="$SCRATCH/input.sh";  cut_block "$SKILL" '^## 입력$' > "$INPUT"
BUNDLE_BLK="$SCRATCH/bundle.sh"; cut_block "$SKILL" '^## 번들' > "$BUNDLE_BLK"
# spec-review 의 `## 입력` 절에는 후보 펜스가 먼저 온다 — 첫 블록이 아니라 `STATE_DIR=` 대입을
# 담은 블록을 고른다. 없으면 아래 추출 검사가 RED 다.
S_INPUT="$SCRATCH/spec-input.sh"; cut_block_with "$SPEC_SKILL" '^## 입력$' '^STATE_DIR=' > "$S_INPUT"
S_FENCE="$SCRATCH/spec-fence.sh"; cut_fence "$SPEC_SKILL" > "$S_FENCE"
n_fence="$(grep -c . "$FENCE" || true)"
if [ "${n_fence:-0}" -lt 10 ]; then
  no "추출: brief codex-gate fence 가 ${n_fence:-0}줄이다 — 마커가 사라졌거나 추출이 깨졌다. 아래 판정은 전부 무의미하다"
  finish; exit
fi
for pair in 'fence:'"$FENCE"':codex_review\.py" start ' \
            "입력:$INPUT:^STATE_DIR=" "입력:$INPUT:^BUNDLE=" \
            "번들:$BUNDLE_BLK:build_brief_bundle.py" \
            "spec-review 입력:$S_INPUT:^STATE_DIR=" "spec-review fence:$S_FENCE:codex_review.py"; do
  label="${pair%%:*}"; rest="${pair#*:}"; f="${rest%%:*}"; pat="${rest#*:}"
  if grep -qE -- "$pat" "$f" 2>/dev/null && bash -n "$f" 2>/dev/null; then
    ok "추출: $label 블록이 '$pat' 을 담고 bash -n 을 통과한다"
  else
    no "추출: $label 블록이 비었거나 '$pat' 이 없거나 문법이 깨졌다 — 그 블록을 쓰는 판정은 무의미하다"
  fi
done
FENCE_E="$SCRATCH/fence-errexit.sh"; { echo 'set -euo pipefail'; cat "$FENCE"; } > "$FENCE_E"

# ── 가짜 플러그인 루트 + 문서 ────────────────────────────────────────────────
PR="$SCRATCH/plugin"; mkdir -p "$PR/scripts"
for f in state_path.py legacy_names.py detect_codex.sh codex-killswitch.conf docreview_state.py docreview_config.py nofollow_write.py ledger_marker.py codex_review.py seal-worktree.sh qg-worktree.sh; do
  cp "$ROOT/plugins/spec-distill/scripts/$f" "$PR/scripts/"
done
ln -s "$ROOT/plugins/spec-distill/scripts/build_brief_bundle.py" "$PR/scripts/build_brief_bundle.py"
ln -s "$ROOT/plugins/spec-distill/scripts/raw_source.py" "$PR/scripts/raw_source.py"   # `## 번들` 이 원자료 판결을 받는다
ln -s "$ROOT/plugins/spec-distill/references" "$PR/references"
DETECTOR="$PR/scripts/detect_codex.sh"
BIN_OK="$SCRATCH/bin-ok"; BIN_NONE="$SCRATCH/bin-none"; mkdir -p "$BIN_OK" "$BIN_NONE"
printf '#!/usr/bin/env bash\n[ "${1:-}" = "--version" ] && { echo "codex-cli 0.145.0"; exit 0; }\nexit 0\n' > "$BIN_OK/codex"
chmod +x "$BIN_OK/codex"
cp "$ROOT/plugins/quality-gates/tests/mocks/bin-stubs/"* "$BIN_OK/"   2>/dev/null || true
cp "$ROOT/plugins/quality-gates/tests/mocks/bin-stubs/"* "$BIN_NONE/" 2>/dev/null || true
BASE="/usr/bin:/bin"

FX="$ROOT/shared/tests/fixtures/docreview"
DOCS="$SCRATCH/docs"; mkdir -p "$DOCS"
cp "$FX/brief-sample.md" "$DOCS/brief-sample.md"
printf -- '---\nx: 1\n---\n\n## 6. 사용자 원문\n\n- id: S2\n  source: verbatim\n  round: 1\n  text: "둘째 발화"\n\n## 7. 확산 원자료\n\n없음\n' > "$DOCS/brief-sample.audit.md"
DOC_B="$DOCS/brief-sample.md"; AUD_B="$DOCS/brief-sample.audit.md"
# 설계문서도 스크래치(git 밖)에 사본으로 둔다 — 상태 루트는 문서가 사는 레포에서 오므로 레포 안 픽스처를
# 그대로 넘기면 원장 자리가 이 레포의 상태 폴더로 간다.
cp "$FX/design-sample.md" "$DOCS/design-sample.md"; DOC_D="$DOCS/design-sample.md"
PROF_B="$ROOT/plugins/spec-distill/references/docreview-profiles/brief.md"
SDS="$ROOT/plugins/spec-distill/scripts"

where() {   # where <sid> <doc> → 그 셀(홈)·문서의 엔진 상태 디렉토리 (fence 와 같은 엔진 도출 — 세션 칸 없음)
  python3 "$PR/scripts/docreview_state.py" state-dir-for \
      --root "$SCRATCH/$1/.claude/spec-distill" --doc "$2" 2>/dev/null
}
hold() {   # hold <상태 폴더> <sid> — 라운드를 여는 펜스가 하듯 이 세션의 리뷰 표지를 잡는다
  python3 "$PR/scripts/ledger_marker.py" acquire --dir "$1" --session "$2" >/dev/null
}
real() { python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$1"; }
state_of() {   # state_of <path> → absent | 0byte | <N>B
  if [ ! -e "$1" ]; then echo absent
  elif [ ! -s "$1" ]; then echo 0byte
  else printf '%sB\n' "$(wc -c < "$1" | tr -d ' ')"; fi
}
# 부재 · 0바이트 · 이번 라운드의 실패 기록 — 셋 다 하류에서 codex 부재다
cleared() { [ ! -s "$1" ] || { ! grep -q "$OLD" "$1" && grep -q '^  codex_failed: true' "$1"; }; }
verdict() { grep -qx "codex-review: $2" "$SCRATCH/$1.out" 2>/dev/null; }   # verdict <sid> <판결>
stale_into() {   # stale_into <path> — 직전 라운드가 정상으로 끝낸 codex 산출물
  printf 'findings:\n  - agent: codex-reviewer\n    ref: s1\n    layer: 2\n    category: distortion\n    anchor: "#2-제약"\n    disposition: fix\n    summary: "%s"\n    evidence: null\nmeta:\n  codex_failed: false\n  exit_code: 0\n' "$OLD" > "$1"
}

# ── 계측기 전제 — 쓰는 sid 전부가 세션 이름 검사와 문서별 도출을 통과하는가 ────
SIDS="rb01kill rb02noin rb03nopl rb04nobd rb06nodt
      rb10down rb11ctlx rb13pred rb21kill rb22noin rb23nopl rb24nobd
      rb26nodt rb30plce rb31swep rb32swpe rb40bndl rb41bndf rb42bnde rb43bndk rb44rsls rb45rsrc rb46rsnv
      rb50relx rb51relb rb52gtrm rb53gttr rb54gtst rb55gtre rb56bdst rb57nopl rb58apnd rb59nosd
     
     "
# python 한 번이 sid 마다 `BAD <sid>`(세션 검사 실패) · `DIR <sid> <자리>` 를 낸다. 표준 오류(거부된 sid 마다 한 줄)는 버린다.
RB_PREP='import os, sys
sys.path.insert(0, sys.argv[1])
import state_path, docreview_state
for s in sys.argv[4:]:
    os.environ["DEVBREW_SPEC_DISTILL_SESSION_ID"] = s
    if state_path.resolve_session_id() != s:
        print("BAD", s)
    try:
        print("DIR", s, docreview_state.state_dir_for(sys.argv[2] + "/" + s + "/.claude/spec-distill", sys.argv[3]))
    except Exception:
        pass'
rb_out="$(python3 -c "$RB_PREP" "$PR/scripts" "$SCRATCH" "$DOC_B" $SIDS 2>/dev/null)"
rb_nl='
'
bad=""; rb_n=0
for s in $SIDS; do
  rb_n=$((rb_n + 1))
  case "$rb_nl$rb_out$rb_nl" in *"${rb_nl}BAD ${s}${rb_nl}"*) bad="$bad $s" ;; esac
  case "$rb_nl$rb_out" in *"${rb_nl}DIR ${s} /"*) ;; *) bad="$bad $s(state-dir-for)" ;; esac
done
rb_bad_n="$(grep -c '^BAD ' <<< "$rb_out")"; rb_dir_n="$(grep -c '^DIR ' <<< "$rb_out")"
[ -z "$bad" ] && [ "$rb_bad_n" -eq 0 ] && [ "$rb_dir_n" -eq "$rb_n" ] \
  && ok "전제: 이 락의 sid 전부가 state_path.py 세션 검사와 state-dir-for 를 통과한다 (도출이 조용히 죽지 않는다)" \
  || no "전제: sid 도출 실패 —$bad. 그 셀들은 \$CODEX_YAML 이 비어 아무것도 재지 못한다"
# 짝 — 첫 sid 하나는 명령줄 두 호출(session-id · state-dir-for)로 돌린다. 묶은 확인은 명령줄의 main() 을 지나지 않는다.
for rb_first in $SIDS; do break; done
rb_sid="$(DEVBREW_SPEC_DISTILL_SESSION_ID="$rb_first" python3 "$PR/scripts/state_path.py" session-id 2>/dev/null)"; rb_sid_rc=$?
rb_dir="$(where "$rb_first" "$DOC_B")"; rb_dir_rc=$?
assert_eq "$rb_sid_rc $rb_dir_rc" "0 0" "전제 짝: 명령줄 두 호출(session-id · state-dir-for)이 종료 코드 0 으로 끝난다"
rb_cli="$rb_sid|$rb_dir"
rb_esc="$(printf '%s' "$SCRATCH" | sed -E 's/[][\.*^$+?(){}|]/\\&/g')"
assert_grep "$rb_cli" "^${rb_first}[|]${rb_esc}/${rb_first}/\.claude/spec-distill/\.docreview/brief-sample-[0-9a-f]{16}\$" \
  "전제 짝: 명령줄의 session-id 는 sid 그 자체를, state-dir-for 는 <홈>/.claude/spec-distill/.docreview/brief-sample-<16자> 를 낸다"
assert_eq "$rb_cli" "$rb_first|$(sed -n "s/^DIR $rb_first //p" <<< "$rb_out")" \
  "전제 짝: 명령줄 결과(<sid>|<자리>)가 묶은 확인의 첫 sid 결과와 글자까지 같다"

# `fire <sid> <bin> <plant|-> [env…]` → 산출물 경로를 stdout 으로. 판결 줄은 `$SCRATCH/<sid>.out` 에 남는다.
# 자리는 `${AT_DOC:-$DOC_B}` 의 것이고, `NO_BUNDLE` 이 비어 있으면 그 자리에 이번 라운드 번들을 둔다
# (번들이 없으면 모든 경로가 gate_inputs_missing 으로 합쳐져 skip 사유를 가를 수 없다).
fire() {
  local sid="$1" bin="$2" plant="$3"; shift 3
  local home="$SCRATCH/$sid" at yml
  at="$(where "$sid" "${AT_DOC:-$DOC_B}")"; [ -n "$at" ] || at="$home/.noplace"
  mkdir -p "$at"; hold "$at" "$sid"; yml="$at/docreview-codex.yaml"
  [ "$plant" = "plant" ] && stale_into "$yml"
  [ -n "${NO_BUNDLE:-}" ] || printf 'bundle %s\n' "$sid" > "$at/brief-bundle.md"
  ( cd "$home" && env -i PATH="$bin:$BASE" HOME="$home" CODEX_API_KEY=t PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" \
      "$@" bash "${WITH_FENCE:-$FENCE}" ) >"$SCRATCH/$sid.out" 2>"$SCRATCH/$sid.err"
  printf '%s' "$yml"
}

# ── A) 돌지 못한 경로 다섯 ────────────────────────────────────────────────────
a_case() {   # a_case <라벨> <sid> <bin> <기대 판결> [env…]
  local label="$1" sid="$2" bin="$3" want="$4"; shift 4
  local yml; yml="$(fire "$sid" "$bin" plant "$@")"
  { cleared "$yml" && verdict "$sid" "$want" && grep -q "reason.*${want#* }" "$yml"; }     && ok "A($label): 직전 라운드 codex 산출물 자리에 이번 라운드의 사유가 남는다 ($want)"     || no "A($label): 직전 라운드 산출물이 남았거나($(state_of "$yml")) 판결 · 사유가 '$want' 이 아니다 ($(tail -1 "$SCRATCH/$sid.out"))"
}
a_case "kill switch"              rb01kill "$BIN_OK"   "UNAVAILABLE kill_switch" PAYLOAD="$DOC_B" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1
a_case "codex 미설치"              rb02noin "$BIN_NONE" "UNAVAILABLE not_installed" PAYLOAD="$DOC_B"
# payload 미상 — fence 가 경로를 도출하지 못한다. 원장은 문서 단위라 세션을 넘어 공유되므로 그 자리의 codex
# 산출물은 다른 리뷰의 것일 수 있다 — 건드리지 않고 codex 축을 건너뛴다.
yml="$(fire rb03nopl "$BIN_OK" plant)"
{ [ -s "$yml" ] && grep -q "$OLD" "$yml" && verdict rb03nopl "FAILED gate_inputs_missing"; } \
  && ok "A(게이트 입력 부재 — payload): 문서를 모르면 그 자리의 codex 산출물을 건드리지 않고 codex 축을 건너뛴다 (gate_inputs_missing)" \
  || no "A(게이트 입력 부재 — payload): 문서를 모르는 라운드가 codex 산출물을 바꿨거나($(state_of "$yml")) gate_inputs_missing 공시가 없다"
mv "$DETECTOR" "$SCRATCH/detector.bak"
a_case "감지기 부재"               rb06nodt "$BIN_OK"   "FAILED detect_failed" PAYLOAD="$DOC_B"
mv "$SCRATCH/detector.bak" "$DETECTOR"
# 번들 부재 — 없는 번들로 codex 를 태우지 않는다. 목록은 건드리지 않고, 라운드보다 오래된 목록은 하류가 거른다(A3).
yml="$(NO_BUNDLE=1 fire rb04nobd "$BIN_OK" plant PAYLOAD="$DOC_B")"
{ verdict rb04nobd "FAILED gate_inputs_missing" && [ ! -e "${yml%/*}/codex" ]; }   && ok "A(번들 부재): 띄우지 않고 gate_inputs_missing 으로 끝난다"   || no "A(번들 부재): 번들이 없는데 띄우려 했거나 판결이 다르다 ($(tail -1 "$SCRATCH/rb04nobd.out"))"

# ── D) 하류가 실제로 무엇을 섭취하는가 (brief 프로필로 end-to-end) ───────────────
open_round() {   # open_round <dir> — brief payload 의 엔진 원장 + 라운드 1 시작
  python3 "$SDS/docreview_state.py" init --state-dir "$1" --doc "$DOC_B" --profile "$PROF_B" >/dev/null
  python3 "$SDS/docreview_state.py" begin-round --state-dir "$1" >/dev/null
}
ingest() {   # ingest <dir> <codex 경로> → "codex_absent|items|직전 마커 수|codex_reason"
  # prep.json 은 상태 디렉토리 «옆»에 쓴다 — A3 은 그 디렉토리를 쓰기 불가로 잠근 채 하류를 부른다.
  python3 "$SDS/docreview_route.py" prepare-recritic --state-dir "$1" --critic "$FX/critic-r1.txt" \
      --codex "$2" > "$1.prep.json" 2>/dev/null
  python3 -c 'import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); g = d.get("degrade", {}); it = d.get("items") or []
print("%s|%d|%d|%s" % (g.get("codex_absent"), len(it), json.dumps(it, ensure_ascii=False).count(sys.argv[2]), g.get("codex_reason")))' \
      "$1.prep.json" "$OLD" 2>/dev/null || echo "unreadable"
}
at="$(where rb10down "$DOC_B")"; mkdir -p "$at"; open_round "$at"
yml="$(fire rb10down "$BIN_OK" plant PAYLOAD="$DOC_B" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1)"
got="$(ingest "$at" "$yml")"
ct="$(where rb11ctlx "$DOC_B")"; mkdir -p "$ct"; open_round "$ct"
ctl="$(ingest "$ct" "$ct/never-written.yaml")"
case "$got" in
  True\|*\|0\|*) ok "D: kill switch 라운드에서 하류가 codex 부재로 읽고 직전 마커를 섭취하지 않는다 ($got)" ;;
  *) no "D: kill switch 라운드에서 하류가 codex 를 정상으로 읽는다 ($got) — 사용자가 끈 축이 켜진 것으로 보고된다" ;;
esac
[ "${got%|*}" = "${ctl%|*}" ] \
  && ok "D 대조군: 잔존물이 있던 라운드의 하류 판정이 파일이 애초에 없던 라운드와 같다 (${ctl%|*})" \
  || no "D 대조군: 잔존물 라운드($got)와 파일 없는 라운드($ctl)의 하류 판정이 다르다"

# ── A3) 둘 다 쓰기 불가 · 상태 파일은 쓰기 가능 — 집행은 하류의 시점 판별이다 ─────
# 전제부터 잰다: 이 조합에서 1단계는 통과하고(rc 0, 라운드 2) 잔존물은 두 라운드 시작 사이에
# 쓰였으며 fence 는 그것을 치우지 못한다. 전제가 무너지면 이 셀은 시점 판별을 재지 않는다.
at="$(where rb13pred "$DOC_B")"; mkdir -p "$at"; hold "$at" rb13pred; open_round "$at"; printf 'b\n' > "$at/brief-bundle.md"
yml="$at/docreview-codex.yaml"; stale_into "$yml"
cat > "$SCRATCH/rewind.py" <<'PY'
import os, sys
sys.path.insert(0, sys.argv[1])
import docreview_state as ds
st = ds.load_state(sys.argv[2])
r1 = st["rounds"]["1"]
r1["started_mtime_ns"] = int(r1["started_mtime_ns"]) - 120 * 10**9
ds.save_state(sys.argv[2], st)
t = r1["started_mtime_ns"] + 60 * 10**9
os.utime(sys.argv[3], ns=(t, t))
PY
cat > "$SCRATCH/between.py" <<'PY'
import os, sys
import yaml
text = open(sys.argv[1], encoding="utf-8").read()
rounds = yaml.safe_load(text[4:text.find("\n---\n", 4)])["docreview"]["rounds"]
m = os.stat(sys.argv[2]).st_mtime_ns
a = (rounds.get("1") or {}).get("started_mtime_ns"); b = (rounds.get("2") or {}).get("started_mtime_ns")
print(a is not None and b is not None and int(a) < m < int(b))
PY
python3 "$SCRATCH/rewind.py" "$SDS" "$at" "$yml"
chmod 444 "$yml"; chmod 555 "$at"
brc=0; python3 "$SDS/docreview_state.py" begin-round --state-dir "$at" >/dev/null 2>&1 || brc=$?
rnd="$(python3 "$FX/st_get.py" "$at/docreview-state.md" 'st["round"]' 2>/dev/null)"
win="$(python3 "$SCRATCH/between.py" "$at/docreview-state.md" "$yml" 2>/dev/null)"
( cd "$SCRATCH/rb13pred" && env -i PATH="$BIN_OK:$BASE" HOME="$SCRATCH/rb13pred" CODEX_API_KEY=t PYTHONDONTWRITEBYTECODE=1 \
    CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID=rb13pred PAYLOAD="$DOC_B" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 \
    bash "$FENCE" ) >/dev/null 2>"$SCRATCH/rb13pred.err"
left="$(state_of "$yml")"
pred="$(ingest "$at" "$yml")"
chmod 755 "$at"; chmod 644 "$yml"
if [ "$brc" = "0" ] && [ "$rnd" = "2" ] && [ "$win" = "True" ] && [ "$left" != "absent" ] && [ "$left" != "0byte" ]; then
  ok "A3 전제: 1단계는 통과하고(rc 0 · 라운드 2) 잔존물은 두 라운드 시작 사이에 있으며 fence 는 그것을 치우지 못한다 ($left)"
else
  no "A3 전제 붕괴: begin-round rc=$brc 라운드=$rnd 두 시작 사이=$win 잔존=$left — 이 셀은 시점 판별을 재지 않는다"
fi
p_abs="$(printf '%s' "$pred" | cut -d'|' -f1)"; p_old="$(printf '%s' "$pred" | cut -d'|' -f3)"; p_why="$(printf '%s' "$pred" | cut -d'|' -f4)"
{ [ "$p_abs" = "True" ] && [ "$p_old" = "0" ] && [ "$p_why" = "codex_predates_round" ]; } \
  && ok "A3(시점): 치우지 못한 직전 라운드 산출물을 하류가 codex_predates_round 로 부재 처리한다 ($pred)" \
  || no "A3(시점): 하류가 직전 라운드 산출물을 이번 라운드 판정으로 읽는다 ($pred)"

# ── E) `set -euo pipefail` 을 물려받아도 같은 사후상태·같은 공시인가 ─────────────
e_case() {   # e_case <라벨> <sid> <쌍둥이 sid> <bin> <기대 판결> [env…]
  local label="$1" sid="$2" twin="$3" bin="$4" want="$5"; shift 5
  local yml; yml="$(WITH_FENCE="$FENCE_E" fire "$sid" "$bin" plant "$@")"
  { cleared "$yml" && [ "$(state_of "$yml")" = "$(state_of "$(where "$twin" "$DOC_B")/docreview-codex.yaml")" ] && verdict "$sid" "$want"; }     && ok "E($label): errexit 아래서도 사후상태와 판결이 평상시와 같다 ($want)"     || no "E($label): errexit 아래 사후상태 $(state_of "$yml") 또는 판결($(tail -1 "$SCRATCH/$sid.out"))이 다르다 — fence 가 중간에 죽었다"
}
e_case "kill switch"              rb21kill rb01kill "$BIN_OK"   "UNAVAILABLE kill_switch"   PAYLOAD="$DOC_B" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1
e_case "codex 미설치"              rb22noin rb02noin "$BIN_NONE" "UNAVAILABLE not_installed" PAYLOAD="$DOC_B"
yml="$(WITH_FENCE="$FENCE_E" fire rb23nopl "$BIN_OK" plant)"
{ [ "$(state_of "$yml")" = "$(state_of "$(where rb03nopl "$DOC_B")/docreview-codex.yaml")" ] && grep -q "$OLD" "$yml" \
  && verdict rb23nopl "FAILED gate_inputs_missing"; } \
  && ok "E(게이트 입력 부재 — payload): errexit 아래서도 그 자리의 codex 산출물이 그대로이고 gate_inputs_missing 이 공시된다" \
  || no "E(게이트 입력 부재 — payload): errexit 아래 사후상태 $(state_of "$yml") 또는 공시가 평상시와 다르다"
NO_BUNDLE=1 WITH_FENCE="$FENCE_E" fire rb24nobd "$BIN_OK" plant PAYLOAD="$DOC_B" >/dev/null
verdict rb24nobd "FAILED gate_inputs_missing"   && ok "E(번들 부재): errexit 아래서도 gate_inputs_missing 으로 끝난다" || no "E(번들 부재): errexit 아래서 판결이 없다 — fence 가 죽었다"
mv "$DETECTOR" "$SCRATCH/detector.bak"
e_case "감지기 부재"               rb26nodt rb06nodt "$BIN_OK"   "FAILED detect_failed" PAYLOAD="$DOC_B"
mv "$SCRATCH/detector.bak" "$DETECTOR"
mkdir -p "$SCRATCH/nosid-e"
( cd "$SCRATCH/nosid-e" && env -i PATH="$BIN_OK:$BASE" HOME="$SCRATCH/nosid-e" CODEX_API_KEY=t PYTHONDONTWRITEBYTECODE=1 \
    CLAUDE_PLUGIN_ROOT="$PR" PAYLOAD="$DOC_B" bash "$FENCE_E" ) >"$SCRATCH/nosid-e.out" 2>"$SCRATCH/nosid-e.err"
verdict nosid-e "FAILED gate_inputs_missing" \
  && ok "E(sid 미해석): 세션 id 도출 실패가 fence 를 죽이지 않고 gate_inputs_missing 으로 공시된다" \
  || no "E(sid 미해석): errexit 아래서 gate_inputs_missing 공시가 없다 — 도출 실패가 fence 를 죽였다"

# ── P) 문서별 자리 — `## 입력` + fence 를 차가운 셸에서 실행해 경로를 관측한다 ─────
SEEN='printf "STATE=%s\nSTATE_DIR=%s\nCODEX_YAML=%s\nBUNDLE=%s\n" "${STATE:-}" "${STATE_DIR:-}" "${CODEX_YAML:-}" "${BUNDLE:-}" > "$OBS"'
{ cat "$INPUT"; cat "$FENCE"; printf '%s\n' "$SEEN"; } > "$SCRATCH/b-input-fence.sh"
{ cat "$FENCE"; printf '%s\n' "$SEEN"; } > "$SCRATCH/b-fence-only.sh"
{ cat "$S_INPUT"; cat "$S_FENCE"; printf '%s\n' "$SEEN"; } > "$SCRATCH/s-input-fence.sh"
place() {   # place <sid> <script> <관측 파일> [env…] — codex 는 kill switch 로 끈다
  local sid="$1" script="$2" obs="$3"; shift 3
  mkdir -p "$SCRATCH/$sid"
  ( cd "$SCRATCH/$sid" && env -i PATH="$BIN_OK:$BASE" HOME="$SCRATCH/$sid" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 \
      OBS="$obs" "$@" bash "$script" ) >/dev/null 2>"$obs.err"
}
seen() { sed -n "s/^$2=//p" "$1" 2>/dev/null; }
mkdir -p "$SCRATCH/rb30plce/docs"; cp "$DOC_B" "$SCRATCH/rb30plce/docs/rel-brief.md"
place rb30plce "$SCRATCH/b-input-fence.sh" "$SCRATCH/p-b1.obs" PAYLOAD="$DOC_B"
place rb30plce "$SCRATCH/b-input-fence.sh" "$SCRATCH/p-b2.obs" PAYLOAD="$DOC_B"
place rb30plce "$SCRATCH/b-fence-only.sh"  "$SCRATCH/p-b3.obs" PAYLOAD="$DOC_B"
place rb30plce "$SCRATCH/s-input-fence.sh" "$SCRATCH/p-s1.obs" spec_path="$DOC_D"
place rb30plce "$SCRATCH/b-input-fence.sh" "$SCRATCH/p-r1.obs" PAYLOAD="docs/rel-brief.md"
place rb30plce "$SCRATCH/b-input-fence.sh" "$SCRATCH/p-r2.obs" PAYLOAD="$SCRATCH/rb30plce/docs/rel-brief.md"
b_dir="$(seen "$SCRATCH/p-b1.obs" STATE_DIR)"; b_yml="$(seen "$SCRATCH/p-b1.obs" CODEX_YAML)"; b_bnd="$(seen "$SCRATCH/p-b1.obs" BUNDLE)"
b2_dir="$(seen "$SCRATCH/p-b2.obs" STATE_DIR)"; b3_yml="$(seen "$SCRATCH/p-b3.obs" CODEX_YAML)"; b3_bnd="$(seen "$SCRATCH/p-b3.obs" BUNDLE)"
s_dir="$(seen "$SCRATCH/p-s1.obs" STATE_DIR)"; s_yml="$(seen "$SCRATCH/p-s1.obs" CODEX_YAML)"
r1_dir="$(seen "$SCRATCH/p-r1.obs" STATE_DIR)"; r2_dir="$(seen "$SCRATCH/p-r2.obs" STATE_DIR)"
b_state="$(seen "$SCRATCH/p-b1.obs" STATE)"
if [ -n "$b_dir" ] && [ -n "$b_yml" ] && [ -n "$b_bnd" ] && [ -n "$s_dir" ] && [ -n "$s_yml" ] && [ -n "$r1_dir" ]; then
  ok "P 전제: brief·design doc 두 자리와 상대경로 호출 모두 STATE_DIR·CODEX_YAML(·BUNDLE) 을 도출한다 (빈 값끼리의 비교가 아니다)"
else
  no "P 전제 붕괴: brief='$b_dir'/'$b_yml'/'$b_bnd' design='$s_dir'/'$s_yml' 상대='$r1_dir' — 아래 비교는 공허하다 ($(head -c 300 "$SCRATCH/p-b1.obs.err" 2>/dev/null))"
fi
[ "$b_dir" != "$s_dir" ] && [ "$b_yml" != "$s_yml" ] \
  && ok "P×자리: 같은 세션에서 design doc 자리와 brief 자리가 다른 STATE_DIR · 다른 codex 산출물을 받는다" \
  || no "P×자리: 두 자리가 같은 자리를 나눠 쓴다 ($b_dir = $s_dir) — 둘째 자리가 첫 자리의 라운드·상한·finding 을 물려받는다"
[ -n "$b_dir" ] && [ "$b2_dir" = "$b_dir" ] \
  && ok "P2: 같은 payload 를 새 셸에서 다시 도출하면 같은 자리다 (라운드 연속성)" \
  || no "P2: 같은 payload 의 재도출이 다른 자리를 낸다 ($b_dir → $b2_dir)"
[ -n "$b_yml" ] && [ "$b3_yml" = "$b_yml" ] && [ "$b3_bnd" = "$b_bnd" ] \
  && ok "P3: \`## 입력\` 없이 fence 만 돌아도 같은 codex 산출물 · 같은 번들을 도출한다" \
  || no "P3: fence 단독 도출($b3_yml · $b3_bnd)이 \`## 입력\` 경유($b_yml · $b_bnd)와 다르다"
[ -n "$b_dir" ] && [ "$b_yml" = "$b_dir/docreview-codex.yaml" ] && [ "$b_bnd" = "$b_dir/brief-bundle.md" ] \
  && ok "P4: codex 산출물과 번들이 그 payload 의 상태 디렉토리 안에 있다" \
  || no "P4: codex 산출물($b_yml) 또는 번들($b_bnd)이 상태 디렉토리($b_dir) 밖이다"
[ -n "$r1_dir" ] && [ "$r1_dir" = "$r2_dir" ] \
  && ok "P5: 상대경로 payload 가 절대경로와 같은 자리를 받는다 (엔진은 상대 --doc 을 거부한다 — 자리가 cwd 의 함수가 되지 않는다)" \
  || no "P5: 상대경로 payload 의 자리($r1_dir)가 절대경로의 자리($r2_dir)와 다르다"
[ -n "$b_state" ] && [ "$b_state" = "${DOC_B%.md}.state.md" ] && [ -n "$b_dir" ] && [ "${b_dir%/*}" = "${s_dir%/*}" ] && [ "${b_dir%/*/*}/.docreview" = "${b_dir%/*}" ] \
  && ok "P6: degrade 원장(\$STATE)은 payload 이름에서 도출한 그 인터뷰의 상태 파일이고 두 자리의 문서별 디렉토리는 같은 상태 루트 아래 .docreview/ 에 앉는다 (세션 칸 없음)" \
  || no "P6: degrade 원장 또는 문서별 디렉토리의 자리가 어긋났다 (STATE $b_state · $b_dir · $s_dir)"

# ── S) payload 미상 — 다른 자리의 산출물을 건드리지 않는다 ────────────────────────
# brief 쪽 fence 가 `$PAYLOAD` 없이 돌면 경로를 도출하지 못한다. 원장은 문서 단위라 세션을 넘어 공유되고
# (`.docreview/`), 그 아래 다른 문서의 codex 산출물은 다른 리뷰(다른 세션일 수 있다)의 것이다 — 문서를 모르는
# 라운드는 아무것도 지우지 않는다. brief 자리와 design doc 자리에 codex 산출물 · 엔진 원장 · critic 원문 · 번들을,
# 세션 폴더에 옛 상태 파일 · 다른 이름의 파일을 심고 전부 바이트 동일로 남는지 잰다(잠근 산출물도).
unknown_payload_case() {   # unknown_payload_case <라벨> <sid> <fence>
  local label="$1" sid="$2" fence="$3" home S AB AD g i f lost=""
  home="$SCRATCH/$sid"; S="$home/.claude/spec-distill/$sid"; mkdir -p "$S"
  AB="$(where "$sid" "$DOC_B")"; AD="$(where "$sid" "$DOC_D")"; mkdir -p "$AB" "$AD"
  printf 'brief_review_degradations: []\n' > "$S/state.local.md"
  printf 'unrelated\n' > "$S/notes-unrelated.txt"
  open_round "$AB"
  printf 'critic verbatim\n' > "$AB/critic.txt"
  printf 'bundle bytes\n<<<AUDIT-VERBATIM>>>\n' > "$AB/brief-bundle.md"
  printf -- '---\ndocreview: {doc: design}\n---\n' > "$AD/docreview-state.md"
  stale_into "$AB/docreview-codex.yaml"; stale_into "$AD/docreview-codex.yaml"
  g="$SCRATCH/$sid.golden"; mkdir -p "$g"; i=0
  for f in "$S/state.local.md" "$S/notes-unrelated.txt" "$AB/docreview-state.md" "$AB/critic.txt" "$AB/brief-bundle.md" "$AB/docreview-codex.yaml" "$AD/docreview-state.md" "$AD/docreview-codex.yaml"; do
    i=$((i+1)); cp "$f" "$g/$i"
  done
  # design doc 자리를 잠근다(파일 444 · 디렉토리 555) — 복원은 cleanup 트랩의 `chmod -R u+w` 도 진다.
  chmod 444 "$AD/docreview-codex.yaml"; chmod 555 "$AD"
  ( cd "$home" && env -i PATH="$BIN_OK:$BASE" HOME="$home" CODEX_API_KEY=t PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" bash "$fence" ) >"$SCRATCH/$sid.out" 2>"$SCRATCH/$sid.err"
  chmod 755 "$AD"; chmod 644 "$AD/docreview-codex.yaml"
  { [ "$AB" != "$AD" ] && verdict "$sid" "FAILED gate_inputs_missing"; } \
    && ok "S($label) 전제: 두 자리가 다르고 fence 가 문서 미상 경로(gate_inputs_missing)로 돌았다" \
    || no "S($label) 전제 붕괴: 두 자리가 같거나 fence 가 문서 미상 경로로 돌지 않았다"
  i=0
  for f in "$S/state.local.md" "$S/notes-unrelated.txt" "$AB/docreview-state.md" "$AB/critic.txt" "$AB/brief-bundle.md" "$AB/docreview-codex.yaml" "$AD/docreview-state.md" "$AD/docreview-codex.yaml"; do
    i=$((i+1)); cmp -s "$g/$i" "$f" 2>/dev/null || lost="$lost ${f#"$home"/}"
  done
  [ -z "$lost" ] \
    && ok "S($label): 문서를 모르면 두 자리의 codex 산출물 · 엔진 원장 · critic 원문 · 번들 · 세션 폴더의 옛 상태 파일 · 다른 파일이 바이트 동일로 남는다" \
    || no "S($label): 문서를 모르는 라운드가 파일을 지우거나 바꿨다:$lost"
}
unknown_payload_case "평상시" rb31swep "$FENCE"
unknown_payload_case "errexit" rb32swpe "$FENCE_E"

# ── B) 번들 — 조립 성공은 파일을 남기고, 실패는 직전 번들을 남기지 않는다 ─────────
{ cat "$INPUT"; cat "$BUNDLE_BLK"; } > "$SCRATCH/b-bundle.sh"
{ echo 'set -euo pipefail'; cat "$INPUT"; cat "$BUNDLE_BLK"; } > "$SCRATCH/b-bundle-e.sh"
run_bundle() {   # run_bundle <sid> <script> <audit> → rc
  mkdir -p "$SCRATCH/$1"
  ( cd "$SCRATCH/$1" && env -i PATH="$BASE" HOME="$SCRATCH/$1" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" PAYLOAD="$DOC_B" AUDIT="$3" \
      bash "$2" ) >/dev/null 2>"$SCRATCH/$1.err"
}
bnd="$(where rb40bndl "$DOC_B")/brief-bundle.md"
rc=0; run_bundle rb40bndl "$SCRATCH/b-bundle.sh" "$AUD_B" || rc=$?
{ [ "$rc" = "0" ] && [ -s "$bnd" ] && grep -qF '<<<AUDIT-VERBATIM>>>' "$bnd" && grep -qF '둘째 발화' "$bnd"; } \
  && ok "B+: 유효한 payload·audit 에서 번들이 그 자리에 조립되고 audit 원문(S2)을 담는다 (양의 짝)" \
  || no "B+: 번들 조립 성공 경로가 무너졌다 (rc=$rc · $(state_of "$bnd"))"
bundle_fail() {   # bundle_fail <라벨> <sid> <script>
  local at b rc=0
  at="$(where "$2" "$DOC_B")"; mkdir -p "$at"; b="$at/brief-bundle.md"
  printf 'bundle from the previous round — %s\n' "$OLD" > "$b"
  run_bundle "$2" "$3" "$DOCS/missing.audit.md" || rc=$?
  if [ "$rc" != "0" ] && ! grep -q "$OLD" "$b" 2>/dev/null && grep -q '번들 조립 실패' "$SCRATCH/$2.err"; then
    ok "B($1): 조립이 실패한 라운드는 멈추고(rc $rc) 직전 번들을 남기지 않으며 그 사실을 공시한다 ($(state_of "$b"))"
  else
    no "B($1): 조립 실패 라운드가 rc=$rc 로 끝났거나 직전 번들이 남았다($(state_of "$b")) — 다음 셸이 그것을 이번 번들로 codex 에 넘긴다"
  fi
}
bundle_fail "평상시" rb41bndf "$SCRATCH/b-bundle.sh"
bundle_fail "errexit" rb42bnde "$SCRATCH/b-bundle-e.sh"
# 잠긴 번들 — 직전 번들 파일이 쓰기 불가여도 writer 는 그 파일에 쓰지 않고 옆 임시 파일을 이름 바꿔
# 새 번들로 놓는다(폴더 쓰기 권한으로). 라운드는 그대로 나아가고 직전 번들의 글은 남지 않는다.
at="$(where rb43bndk "$DOC_B")"; mkdir -p "$at"; b="$at/brief-bundle.md"
printf 'bundle from the previous round — %s\n' "$OLD" > "$b"; chmod 444 "$b"
rc=0; run_bundle rb43bndk "$SCRATCH/b-bundle.sh" "$AUD_B" || rc=$?
[ -e "$b" ] && chmod 644 "$b"
if [ "$rc" = "0" ] && ! grep -q "$OLD" "$b" 2>/dev/null && grep -qF '둘째 발화' "$b" 2>/dev/null; then
  ok "B(잠긴 번들): writer 가 이름을 바꿔 새 번들을 놓는다 — rc 0 · 직전 번들의 글 없음 ($(state_of "$b"))"
else
  no "B(잠긴 번들): rc=$rc 이거나 직전 번들이 남았거나 새 번들이 없다($(state_of "$b")) — 다음 셸의 fence 가 그것을 이번 번들로 codex 에 넘긴다"
fi
# 그 뒤 같은 자리에서 fence 가 돈다면 codex 를 건너뛰어야 한다 — 없는 번들로 `start` 를 부르지 않는다.
fire_at="$(where rb41bndf "$DOC_B")"
( cd "$SCRATCH/rb41bndf" && env -i PATH="$BIN_OK:$BASE" HOME="$SCRATCH/rb41bndf" CODEX_API_KEY=t PYTHONDONTWRITEBYTECODE=1 \
    CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID=rb41bndf PAYLOAD="$DOC_B" \
    bash "$FENCE" ) >"$SCRATCH/rb41bndf.out" 2>"$SCRATCH/rb41bndf.fence.err"
verdict rb41bndf "FAILED gate_inputs_missing" \
  && ok "B→fence: 번들 실패 라운드 뒤의 fence 는 start 를 부르지 않고 gate_inputs_missing 으로 공시한다" \
  || no "B→fence: 번들 실패 라운드 뒤에 start 가 불렸거나 공시가 없다 ($(state_of "$fire_at/brief-bundle.md") 번들)"

# ── H) 따로 도는 블록 — Bash 도구는 호출마다 새 셸이다 ─────────────────────────────
# 진입 게이트·degrade 원장은 check_brief.py · brief_review_state.py 의 형제 모듈이 필요해 리포의 배포
# 루트를 쓴다(상태 루트는 cwd 가 git 밖인 스크래치라 그 안에 생긴다). codex 를 부르지 않는 블록이라 스텁이 필요 없다.
RPR="$ROOT/plugins/spec-distill"
APPEND_BLK="$SCRATCH/append.sh"; cut_block "$SKILL" '^## kill switch' > "$APPEND_BLK"
GATE_BLK="$SCRATCH/gate.sh";     cut_block_with "$SKILL" '^## 진입 게이트' 'check_brief\.py" gate' > "$GATE_BLK"   # 절의 첫 펜스는 의존 확인이다
GATE_BLK_E="$SCRATCH/gate-e.sh"; { echo 'set -euo pipefail'; cat "$GATE_BLK"; } > "$GATE_BLK_E"
{ grep -q 'degrade-append' "$APPEND_BLK" && grep -q 'check_brief.py" gate' "$GATE_BLK" && bash -n "$GATE_BLK" 2>/dev/null; } \
  && ok "H 추출: degrade-append 블록과 진입 게이트 블록을 잘랐다 (bash -n 통과)" \
  || no "H 추출: degrade-append 또는 진입 게이트 블록이 비었거나 문법이 깨졌다 — 아래 H 셀은 무의미하다"
alone() {   # alone <sid> <script> <플러그인 루트> [env…] — 앞 블록 없이 새 셸에서 그 블록 하나만
  local sid="$1" script="$2" pr="$3"; shift 3
  mkdir -p "$SCRATCH/$sid/tmp"
  ( cd "$SCRATCH/$sid" && env -i PATH="$BASE" HOME="$SCRATCH/$sid" TMPDIR="$SCRATCH/$sid/tmp" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$pr" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" "$@" bash "$script" ) >/dev/null 2>"$SCRATCH/$sid.alone.err"
}

# I1 — `## 입력` 하나만 돌아도 payload·audit 가 절대경로가 된다. 엔진의 --doc 슬롯이 그 값을 받는다.
home="$SCRATCH/rb50relx"; mkdir -p "$home/docs"; cp "$DOC_B" "$AUD_B" "$home/docs/"
{ cat "$INPUT"; printf '%s\n' 'printf "PAYLOAD=%s\nAUDIT=%s\n" "$PAYLOAD" "$AUDIT" > "$OBS"'; } > "$SCRATCH/i1-input.sh"
alone rb50relx "$SCRATCH/i1-input.sh" "$PR" PAYLOAD="docs/brief-sample.md" AUDIT="docs/brief-sample.audit.md" OBS="$SCRATCH/i1.obs"
ip="$(seen "$SCRATCH/i1.obs" PAYLOAD)"; ia="$(seen "$SCRATCH/i1.obs" AUDIT)"
if [ "${ip#/}" != "$ip" ] && [ "${ia#/}" != "$ia" ] && [ "$(real "$ip")" = "$(real "$home/docs/brief-sample.md")" ] \
   && [ "$(real "$ia")" = "$(real "$home/docs/brief-sample.audit.md")" ]; then
  ok "I1: \`## 입력\` 만 돌아도 상대 payload·audit 가 같은 파일의 절대경로가 된다"
else
  no "I1: \`## 입력\` 뒤 PAYLOAD='$ip' AUDIT='$ia' — 상대경로가 남으면 엔진은 --doc 을 doc_not_absolute 로 거부한다"
fi
# I1 — `## 번들` 이 앞 블록 없이 상대 payload·audit 로 들어와도 제 머리로 절대화해 그 문서 자리에 조립한다.
home="$SCRATCH/rb51relb"; mkdir -p "$home/docs"; cp "$DOC_B" "$AUD_B" "$home/docs/"
rc=0; alone rb51relb "$BUNDLE_BLK" "$PR" PAYLOAD="docs/brief-sample.md" AUDIT="docs/brief-sample.audit.md" || rc=$?
bnd="$(where rb51relb "$home/docs/brief-sample.md")/brief-bundle.md"
{ [ "$rc" = "0" ] && grep -qF '<<<AUDIT-VERBATIM>>>' "$bnd" 2>/dev/null; } \
  && ok "I1: \`## 번들\` 이 따로 상대경로로 돌아도 그 문서의 자리에 번들을 조립한다" \
  || no "I1: \`## 번들\` 을 따로 상대경로로 돌리면 rc=$rc · 번들 $(state_of "$bnd") — $(head -c 200 "$SCRATCH/rb51relb.alone.err" 2>/dev/null)"

# RS — `## 번들` 펜스가 원자료 판결을 받아 조립기에 넘긴다. 찾지 못함은 공시 + degrade record 후 계속,
# 찾음은 번들에 `<<<RAW-SOURCE>>>` 블록이 실린다. 레포는 원자료 도우미로 짓는다(degrade-append 가 있는 배포 루트).
rs_repo() {   # rs_repo <폴더> <mode> → 키=값 줄
  python3 "$ROOT/plugins/spec-distill/tests/raw_source_fixture.py" make "$1" --mode "$2"
}
rs_kv() { printf '%s\n' "$2" | sed -n "s/^$1=//p"; }
m="$(rs_repo "$SCRATCH/rs-lost" lost)"; rsb="$(rs_kv brief "$m")"; rsa="$(rs_kv audit "$m")"; rss="$(rs_kv state "$m")"
python3 "$SDS/brief_review_state.py" init "$rss" >/dev/null 2>&1 || no "RS(lost) 전제: degrade 원장 줄을 심지 못했다"
rc=0; alone rb44rsls "$BUNDLE_BLK" "$RPR" PAYLOAD="$rsb" AUDIT="$rsa" || rc=$?
rs_rec=1
python3 - "$rss" <<'PY' && rs_rec=0
import sys
text = open(sys.argv[1], encoding="utf-8").read()
ledger = text.split("brief_review_degradations:", 1)[1].split("\n---", 1)[0]
sys.exit(0 if any("component: critic" in r and "affected_axis: fidelity" in r and "verification_status: degraded" in r
                  and "모델이 줄인 글" in r for r in ledger.split("\n  - ")) else 1)
PY
{ [ "$rc" = "0" ] && grep -qF '원자료(framing 기록 파일)를 찾지 못했다(' "$SCRATCH/rb44rsls.alone.err" && [ "$rs_rec" = 0 ]; } \
  && ok "RS(lost): 원자료를 찾지 못하면 공시하고 critic · fidelity · degraded record 를 남긴 뒤 번들을 조립한다 (rc 0)" \
  || no "RS(lost): rc=$rc · record=$rs_rec — $(head -c 300 "$SCRATCH/rb44rsls.alone.err" 2>/dev/null)"
m="$(rs_repo "$SCRATCH/rs-rec" recorded)"; rsb="$(rs_kv brief "$m")"; rsa="$(rs_kv audit "$m")"
rc=0; alone rb45rsrc "$BUNDLE_BLK" "$RPR" PAYLOAD="$rsb" AUDIT="$rsa" || rc=$?
rs_root="$(cd "$SCRATCH/rb45rsrc" && python3 "$RPR/scripts/state_path.py" state-root-for "$rsb")"
bnd="$(python3 "$RPR/scripts/docreview_state.py" state-dir-for --root "$rs_root" --doc "$rsb")/brief-bundle.md"
{ [ "$rc" = "0" ] && grep -qx '<<<RAW-SOURCE>>>' "$bnd" 2>/dev/null; } \
  && ok "RS(recorded): framing 기록을 찾으면 펜스가 조립기에 넘겨 번들에 <<<RAW-SOURCE>>> 블록이 실린다" \
  || no "RS(recorded): rc=$rc · 번들 $(state_of "$bnd") — $(head -c 300 "$SCRATCH/rb45rsrc.alone.err" 2>/dev/null)"

# RS(판결 없음) — 상태 파일을 UTF-8 로 읽지 못하면 raw_source.py 가 판결 줄 없이 rc 2 로 끝난다. 펜스는 직전 라운드
# 번들을 치우고 그 사실을 알린 뒤 rc 1 로 멈춘다 — 번들을 조립하지 않는다. 스크립트는 레포의 것 그대로다.
m="$(rs_repo "$SCRATCH/rs-nov" recorded)"; rsb="$(rs_kv brief "$m")"; rsa="$(rs_kv audit "$m")"; rss="$(rs_kv state "$m")"
printf '\377\376' > "$rss"
mkdir -p "$SCRATCH/rb46rsnv"
rs_root="$(cd "$SCRATCH/rb46rsnv" && python3 "$RPR/scripts/state_path.py" state-root-for "$rsb")"
bnd="$(python3 "$RPR/scripts/docreview_state.py" state-dir-for --root "$rs_root" --doc "$rsb")/brief-bundle.md"
mkdir -p "$(dirname "$bnd")"; printf 'bundle from the previous round\n' > "$bnd"
[ -s "$bnd" ] && pre_ok=1 || pre_ok=0   # 미리 심은 번들이 실제로 있어야 아래 「치워졌다」 가 공허하지 않다
rc=0; alone rb46rsnv "$BUNDLE_BLK" "$RPR" PAYLOAD="$rsb" AUDIT="$rsa" || rc=$?
rs_last="$(tail -n 1 "$SCRATCH/rb46rsnv.alone.err" 2>/dev/null)"
{ [ "$pre_ok" = "1" ] && [ "$rc" = "1" ] && [ ! -e "$bnd" ] \
    && [ "$rs_last" = "[spec-distill] 원자료 판결을 받지 못했다(rc 2) — 이 라운드를 시작하지 않는다(record 후 Step B)." ]; } \
  && ok "RS(판결 없음): 판결 줄을 받지 못하면 직전 번들을 치우고 알린 뒤 rc 1 로 멈춘다 — 그 알림이 마지막 줄이다" \
  || no "RS(판결 없음): 심은 번들 pre_ok=$pre_ok(1 이 아니면 번들 경로 도출이 죽어 「치워졌다」 가 공허하다) · rc=$rc · 번들 $(state_of "$bnd") · 마지막 줄: $rs_last"
# RS 문면 — vc_rc 표의 두 행과 「원자료 블록」 문단. 표시 위반 행의 두 갈래는 그 한 줄 안에서 문다 —
# 비슷한 문장이 first_cell 행에도 있어 파일 전체에서 찾으면 한 행이 갈래를 잃어도 통과한다.
fc_row_ok() {   # fc_row_ok <SKILL 사본> — first_cell 행이 하나뿐이고 행 전체가 FC_ROW 와 글자 그대로 같은가. 보안 갈래의 확인이라 행 전체를 글자 그대로 문다(행을 고쳐 쓰면 FC_ROW 도 함께 고친다)
  local row FC_ROW
  FC_ROW='| `1`(`first_cell`) | 첫 칸(`S1`)이 원자료 판결과 맞지 않는다 — 글자가 framing 기록과 다르거나 라벨이 판결과 어긋난다. 의도 맞추기 기록으로 시작한 일(상태 파일 머리에 `intent_record:` 칸이 있다)이면 글자가 그 기록 파일과 다를 때도 여기다(`record_mismatch`) — 첫 칸을 손으로 옮겨 적었거나, 실은 뒤에 첫 칸이나 기록이 바뀌었다 | **차단 — 건너뛰지 않는다.** 검사 출력 `advisories` 의 「첫 칸 위반 — …」 줄을 고쳐 쓰지 않고 그대로 사용자에게 보인다. `finishing-review.md` Step A.5 는 이 사유로 멈추면 같은 세션에서 판결대로 Step A 3 의 갈래를 다시 탄다(찾음이면 `place`, 아니면 그 갈래의 앵커 줄로 고쳐 쓴다). `intent_record:` 칸이 있으면 첫 칸을 손으로 고치지 않고 `record_source.py place --interview <brief 경로>` 로 기록 전문을 다시 싣는다 — 그 앞의 비밀값 확인과 판결 줄마다 할 일도 Step A 3 의 그 갈래를 따른다. 이 리뷰를 다른 세션에서 따로 불렀다면 끝난 결과물이라 고치지 않는다 |'
  [ "$(grep -cF '| `1`(`first_cell`) |' "$1")" = "1" ] || return 1
  row="$(grep -F '| `1`(`first_cell`) |' "$1")"
  [ "$row" = "$FC_ROW" ]
}
fc_row_ok "$SKILL" && ok "RS 문면: first_cell 행이 하나이고 행 전체가 기대한 글자 그대로다(차단 · 따로 부른 리뷰는 고치지 않음 두 갈래를 한 줄에 싣는다)" \
  || no "RS 문면: first_cell 행이 하나가 아니거나 행 글자가 기대와 다르다(차단이나 따로 부른 리뷰의 갈래가 없거나 가운데에 다른 문장이 끼었다)"
grep -qF '| `1`(`source_mismatch`) |' "$SKILL" && ok "RS 문면: vc_rc 표에 source_mismatch 행이 있다" || no "RS 문면: vc_rc 표에 source_mismatch 행이 없다"
grep -qF '실을 것이 없으면 블록이 없다 — degrade 가 아니다' "$SKILL" \
  && ok "RS 문면: 「원자료 블록」 문단이 빈 블록은 degrade 가 아니라고 말한다" || no "RS 문면: 「원자료 블록」 문단에 빈 블록의 뜻이 없다"
sm_row_ok() {   # sm_row_ok <SKILL 사본> — source_mismatch 행 한 줄 안에 두 갈래가 다 있는가
  local row
  row="$(grep -F '| `1`(`source_mismatch`) |' "$1" | head -n 1)"
  [ -n "$row" ] || return 1
  printf '%s\n' "$row" | grep -qF '같은 세션의 끝맺음(`finishing-review.md` Step A.5 가 부른 리뷰 — 아직 커밋 전이다)이면 그 S 의 앵커 줄 표시만 상태 파일의 `source` 에 맞게 고친다' \
    && printf '%s\n' "$row" | grep -qF '이 리뷰를 다른 세션에서 따로 불렀다면 끝난 결과물이라 표시를 고치지 않는다 — 위반 줄을 보이기만 한다'
}
sm_row_ok "$SKILL" && ok "RS 문면: source_mismatch 행이 끝맺음 중 고침 · 따로 부른 리뷰는 보이기만 함 두 갈래를 한 줄에 싣는다" \
  || no "RS 문면: source_mismatch 행에 두 갈래 중 하나가 없다"
sm_mutate() {   # sm_mutate <바꿀 글> <새 글> <사본> — source_mismatch 행에서만 바꾼다
  python3 - "$SKILL" "$3" "$1" "$2" <<'PY'
import sys
src, dst, old, new = sys.argv[1:5]
out = []
for line in open(src, encoding="utf-8").read().split("\n"):
    if line.startswith("| `1`(`source_mismatch`) |"):
        assert old in line, "변이 대상 글이 그 행에 없다"
        line = line.replace(old, new)
    out.append(line)
open(dst, "w", encoding="utf-8").write("\n".join(out))
PY
}
sm_mutate ' 이 리뷰를 다른 세션에서 따로 불렀다면 끝난 결과물이라 표시를 고치지 않는다 — 위반 줄을 보이기만 한다' '' "$SCRATCH/sm-m1.md" \
  && ! sm_row_ok "$SCRATCH/sm-m1.md" && ok "RS 문면 변이: 따로 부른 리뷰의 갈래 문장을 지우면 실패한다" \
  || no "RS 문면 변이: 따로 부른 리뷰의 갈래 문장을 지워도 통과한다 — 이 락은 이빨이 없다"
sm_mutate '표시를 고치지 않는다' '표시를 고친다' "$SCRATCH/sm-m2.md" \
  && ! sm_row_ok "$SCRATCH/sm-m2.md" && ok "RS 문면 변이: 「표시를 고치지 않는다」 를 「표시를 고친다」 로 바꾸면 실패한다" \
  || no "RS 문면 변이: 「표시를 고친다」 로 바꿔도 통과한다 — 이 락은 이빨이 없다"

# M2 — 진입 게이트가 막히면 직전 라운드 번들을 세 층으로 치운다(지움 → 절단 → 공시).
gate_case() {   # gate_case <라벨> <sid> <디렉토리 권한> <파일 권한> <기대: absent|0byte|stuck> <블록>
  local label="$1" sid="$2" dm="$3" fm="$4" want="$5" script="$6" at b rc=0 got tail
  at="$(where "$sid" "$DOC_B")"; mkdir -p "$at"; b="$at/brief-bundle.md"
  printf 'bundle from the previous round — %s\n' "$OLD" > "$b"; chmod "$fm" "$b"; chmod "$dm" "$at"
  alone "$sid" "$script" "$RPR" PAYLOAD="$DOC_B" AUDIT="$AUD_B" || rc=$?
  got="$(state_of "$b")"; chmod 755 "$at"; [ -e "$b" ] && chmod 644 "$b"
  tail="${b#"$SCRATCH"/}"
  if ! grep -q '구조 게이트 미통과' "$SCRATCH/$sid.alone.err"; then
    no "M2($label) 전제 붕괴: 진입 게이트가 실패 경로로 돌지 않았다 (rc=$rc) — 이 셀은 정리를 재지 않는다"; return
  fi
  if [ "$want" = "stuck" ]; then
    { [ "$rc" != "0" ] && [ "$got" != "absent" ] && [ "$got" != "0byte" ] \
      && grep -q '지우지도 비우지도 못했다' "$SCRATCH/$sid.alone.err" && grep -qF "$tail" "$SCRATCH/$sid.alone.err"; } \
      && ok "M2($label): 치울 수 없는 직전 번들은 그 경로와 함께 공시되고 라운드가 멈춘다 (rc $rc · $got 잔존)" \
      || no "M2($label): 치우지 못한 직전 번들이 공시되지 않았다 (rc=$rc · $got)"
  else
    { [ "$rc" != "0" ] && [ "$got" = "$want" ]; } \
      && ok "M2($label): 진입 게이트 실패가 직전 번들을 치운다 ($got)" \
      || no "M2($label): 진입 게이트가 막혔는데 직전 번들이 $got 로 남았다 (기대 $want) — codex 게이트의 -s 검사가 그것을 넘긴다"
  fi
}
gate_case "지움"          rb52gtrm 755 644 absent "$GATE_BLK"
gate_case "절단"          rb53gttr 555 644 0byte  "$GATE_BLK"
gate_case "중화 불가"     rb54gtst 555 444 stuck  "$GATE_BLK"
gate_case "지움 · errexit" rb55gtre 755 644 absent "$GATE_BLK_E"
# 번들 조립 쪽의 셋째 층 — 리다이렉트도 지움도 절단도 막히면 공시하고 멈춘다.
at="$(where rb56bdst "$DOC_B")"; mkdir -p "$at"; b="$at/brief-bundle.md"
printf 'bundle from the previous round — %s\n' "$OLD" > "$b"; chmod 444 "$b"; chmod 555 "$at"
rc=0; alone rb56bdst "$BUNDLE_BLK" "$PR" PAYLOAD="$DOC_B" AUDIT="$AUD_B" || rc=$?
got="$(state_of "$b")"; chmod 755 "$at"; chmod 644 "$b"
{ [ "$rc" != "0" ] && [ "$got" != "absent" ] && [ "$got" != "0byte" ] \
  && grep -q '지우지도 비우지도 못했다' "$SCRATCH/rb56bdst.alone.err" && grep -q '번들 조립 실패' "$SCRATCH/rb56bdst.alone.err"; } \
  && ok "M2(번들 · 중화 불가): 조립·지움·절단이 다 막히면 직전 번들을 공시하고 멈춘다 (rc $rc · $got 잔존)" \
  || no "M2(번들 · 중화 불가): 치우지 못한 직전 번들이 공시되지 않았다 (rc=$rc · $got)"

# M5 — 상태 디렉토리가 없는 사유를 가른다: 빈 payload 에 세션 id 처방을 내지 않는다.
rc=0; alone rb57nopl "$BUNDLE_BLK" "$PR" AUDIT="$AUD_B" || rc=$?
{ [ "$rc" != "0" ] && grep -q 'PAYLOAD 가 비었다' "$SCRATCH/rb57nopl.alone.err" && ! grep -q '세션 id 미해석' "$SCRATCH/rb57nopl.alone.err"; } \
  && ok "M5: 빈 payload 로 들어온 번들 블록이 그 사유(Skill 인자 1)를 대고 멈춘다" \
  || no "M5: 빈 payload 의 공시가 사유를 잘못 대거나 멈추지 않는다 (rc=$rc · $(head -c 200 "$SCRATCH/rb57nopl.alone.err" 2>/dev/null))"
# M5b — payload 는 있고 세션 id 가 없다. 엔진 자리는 세션 없이 도출되므로(`.docreview/`) 진입 게이트의
# 세션 검사만이 이 라운드를 막는다 — 세션 id 를 대고 멈추고, 번들을 만들지 않는다.
nosd_at="$(where rb59nosd "$DOC_B")"; mkdir -p "$SCRATCH/rb59nosd"
rc=0; ( cd "$SCRATCH/rb59nosd" && env -i PATH="$BASE" HOME="$SCRATCH/rb59nosd" PYTHONDONTWRITEBYTECODE=1 \
    CLAUDE_PLUGIN_ROOT="$PR" PAYLOAD="$DOC_B" AUDIT="$AUD_B" bash "$BUNDLE_BLK" ) >/dev/null 2>"$SCRATCH/rb59nosd.alone.err" || rc=$?
{ [ -n "$nosd_at" ] && [ "$rc" != "0" ] && grep -q '세션 id 미해석' "$SCRATCH/rb59nosd.alone.err" && [ ! -e "$nosd_at/brief-bundle.md" ]; } \
  && ok "M5b: payload 가 있어도 세션 id 가 없으면 번들 블록이 세션 id 를 대고 멈추고 번들을 만들지 않는다" \
  || no "M5b: 세션 id 없이 번들 블록이 진행했거나 사유를 대지 않았다 (rc=$rc · 번들 $(state_of "${nosd_at:-/nonexistent}/brief-bundle.md") · $(head -c 200 "$SCRATCH/rb59nosd.alone.err" 2>/dev/null))"

# M3 — 따로 돈 degrade-append 블록의 record 가 닿는다. 원장이 쓰기 불가면 두 번째 채널 파일에 닿는다.
# 슬롯(<a>·<b>·<c>·<r>)은 모델이 채우는 자리라 여기서도 채워 돌린다.
# 원장 = payload 옆 그 인터뷰의 상태 파일, 두 번째 채널 = 그 payload 의 원장 자리 안.
home="$SCRATCH/rb58apnd"; mkdir -p "$home/docs"
DOC_M3="$home/docs/brief-sample-interview.md"; AUD_M3="$home/docs/brief-sample-interview.audit.md"; SF_M3="$home/docs/brief-sample-interview.state.md"
cp "$DOC_B" "$DOC_M3"; cp "$AUD_B" "$AUD_M3"
printf -- '---\ntype: interview-state\nseed: 없음\nsession_id: rb58apnd\n---\n\nbody\n' > "$SF_M3"
alone rb58apnd "$INPUT" "$RPR" PAYLOAD="$DOC_M3" AUDIT="$AUD_M3"
FB_M3="$(where rb58apnd "$DOC_M3")/brief-degrade-fallback.txt"
mkdir -p "${FB_M3%/*}"   # 원장 자리는 원장 열기 펜스가 만든다 — 머리는 만들지 않는다
fill() { sed -e 's/<a>/pipeline/g' -e 's/<b>/all/g' -e 's/<c>/skipped/g' -e "s/<r>/$1/g" "$APPEND_BLK" > "$2"; }
fill probe-land-q1 "$SCRATCH/append-1.sh"; fill probe-fallback-q2 "$SCRATCH/append-2.sh"
if grep -q '^brief_review_degradations:' "$SF_M3"; then
  ok "M3 전제: \`## 입력\` 머리의 init 이 degrade 원장 키를 심었다"
else
  no "M3 전제 붕괴: degrade 원장 키가 없다 — 아래 셀은 append 를 재지 않는다 ($(head -c 200 "$SCRATCH/rb58apnd.alone.err" 2>/dev/null))"
fi
alone rb58apnd "$SCRATCH/append-1.sh" "$RPR" PAYLOAD="$DOC_M3" AUDIT="$AUD_M3"
grep -q 'probe-land-q1' "$SF_M3" \
  && ok "M3: 앞 블록 없이 따로 돈 degrade-append 의 record 가 원장에 닿는다" \
  || no "M3: 따로 돈 degrade-append 의 record 가 원장에 없다 — 그 record 는 「degrade 없음」으로 사라진다 ($(head -c 200 "$SCRATCH/rb58apnd.alone.err" 2>/dev/null))"
chmod 444 "$SF_M3"
alone rb58apnd "$SCRATCH/append-2.sh" "$RPR" PAYLOAD="$DOC_M3" AUDIT="$AUD_M3"
chmod 644 "$SF_M3"
{ [ "$FB_M3" != /brief-degrade-fallback.txt ] && grep -q 'probe-fallback-q2' "$FB_M3" 2>/dev/null && ! grep -q 'probe-fallback-q2' "$SF_M3"; } \
  && ok "M3: 원장이 쓰기 불가면 따로 돈 블록의 record 가 머리가 다시 도출한 두 번째 채널 파일에 닿는다" \
  || no "M3: 원장 쓰기 실패의 record 가 두 번째 채널 파일($FB_M3)에 없다 — \`>> \"\"\` 로 사라졌다"

# ── Q) 재비판을 건너뛴 라운드 — 엔진이 그 사실을 게이트 첫 줄의 경고로 낸다 (brief 프로필) ─────────
# 이 자리는 재비판을 `finalize --recritic-skipped` 로 건너뛴다. 양의 짝: 재비판 블록이 온 라운드에는 그 경고가 없다.
q_round() {   # q_round <dir> <finalize 인자…> → 게이트 렌더 첫 줄 (finalize rc 는 <dir>.rc)
  local d="$1"; shift
  mkdir -p "$d"; open_round "$d"; cp "$FX/critic-r1.txt" "$d/critic.txt"
  python3 "$SDS/docreview_route.py" prepare-recritic --state-dir "$d" --critic "$d/critic.txt" > "$d/prep.json" 2>/dev/null
  python3 "$SDS/docreview_route.py" finalize --state-dir "$d" "$@" --doc "$DOC_B" > "$d/fin.json" 2>/dev/null; echo "$?" > "$d.rc"
  python3 "$SDS/docreview_state.py" gate --state-dir "$d" --render 2>/dev/null | sed -n 1p
}
Q_WARN='재비판이 돌지 않아 잘못된 지적을 걸러 내지 못했다 (doc-recritic: '
q_skip="$(q_round "$SCRATCH/q-skip" --recritic-skipped)"
q_ran="$(q_round "$SCRATCH/q-ran" --recritic "$FX/recritic-empty.txt")"
assert_eq "$(cat "$SCRATCH/q-skip.rc" 2>/dev/null) $(cat "$SCRATCH/q-ran.rc" 2>/dev/null)" "0 0" "Q 전제: 두 라운드의 finalize 가 rc 0 이다 (brief 프로필)"
assert_contains "$q_skip" "$Q_WARN" "Q: 재비판을 건너뛴 라운드의 게이트 첫 줄이 재비판이 돌지 않았다고 경고한다"
assert_contains "$q_skip" "skipped)" "Q: 그 경고의 괄호가 건너뜀(skipped)을 싣는다"
assert_contains "$q_skip" "모델 판단" "Q: 건너뜀 사유가 모델 판단이다(양성 짝: 위 「재비판이 돌지 않아」 경고)"
assert_not_contains "$q_skip" "kill switch" "Q: 건너뜀 사유가 kill switch 가 아니다(양성 짝: 위 「모델 판단」 단언)"
assert_contains "$q_ran" "라운드를 마쳤다" "Q 양의 짝 전제: 재비판이 돈 라운드의 첫 줄을 읽었다"
assert_not_contains "$q_ran" "재비판이 돌지 않아" "Q 양의 짝: 재비판이 돈 라운드의 첫 줄에는 그 경고가 없다"
finish

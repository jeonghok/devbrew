#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/scripts/detect_codex.sh plugins/spec-distill/scripts/codex-killswitch.conf shared/docreview/scripts/docreview_state.py
#
# `spec-review` 의 codex 게이트를 **잘라내 실행**해, 직전 라운드의 산출물이 이번 라운드
# 판정으로 새지 않는지 잰다.
#
# ── 무엇을 지키는가 ──────────────────────────────────────────────────────────
# `start` 가 앞 목록을 지우는 자리를 가용성 판정 뒤로 옮기면 건너뛰는 경로마다 직전 라운드 finding 이 섭취되는
# 보안 결함이 되살아나는데, 산문을 읽는 락으로는 잡히지 않는다 — 이 파일이 실행으로 잰다.
#
# 펜스는 그 파일을 읽지 않는다 — 소비자는 절차서 5단계의 `docreview_route.py prepare-recritic` 이다. 그래서 둘을 잰다:
#   · A) 디스크의 사후상태 — 직전 라운드의 목록이 이번 라운드의 실패 기록(사유)으로 바뀌었는가.
#   · D · A3) 하류가 실제로 무엇을 보는가 — 직전 라운드의 지적이 섭취되지 않는다.
# 실제로 띄운 라운드(답을 받는 자리 · 라운드 사이)는 `shared/tests/test_codex_rounds.py` 가 잰다.
#
# ── 판정 방식 ────────────────────────────────────────────────────────────────
# 리터럴 존재가 아니라 **관측된 사후상태**로 판정한다. 주석·산문·죽은 분기는 스텁에
# 도달하지 못하므로 애초에 이 판정을 만족시킬 수 없다. 스크립트는 모두 리포
# 정본을 **복사**해 쓴다. PATH 는 진짜 `$PATH` 를 이어붙이지 않고 명시적으로만 구성한다 — 실제 codex 로
# 새는 경로를 그렇게 막는다. 리포의 배포 지점은 건드리지 않는다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SKILL="$ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/scripts/detect_codex.sh"
  echo "plugins/spec-distill/scripts/codex-killswitch.conf"
  echo "shared/docreview/scripts/docreview_state.py"
  exit 0
fi

. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1

# macOS 기본 TMPDIR 는 / 로 끝난다 — `"${TMPDIR:-/tmp}/x"` 가 // 를 만들면 정규화된 경로와 글자로 견주는 단언이 어긋난다.
case "${TMPDIR:-}" in ?*/) TMPDIR="${TMPDIR%/}" ;; esac
# 임시 폴더가 git 레포 안이면 그 바깥 레포의 리뷰 기록 폴더에 시험용 폴더가 남는다 — 그때는 /tmp 를 쓴다.
# 아래 `env -i` 하위 셸처럼 물려받은 GIT_* 없이 본다(GIT_CEILING_DIRECTORIES 가 있으면 레포 밖으로 보인다).
if env -i PATH="$PATH" HOME="${HOME:-/}" git -C "${TMPDIR:-/tmp}" rev-parse --git-dir >/dev/null 2>&1; then TMPDIR=/tmp; fi
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/sd-rs-residue.XXXXXX")" || { echo "scratch 생성 실패" >&2; exit 1; }
cleanup() { chmod -R u+w "$SCRATCH" 2>/dev/null; rm -rf "$SCRATCH"; }
trap cleanup EXIT
# 펜스에 넘기는 문서는 스크래치(git 밖)의 사본이다 — 상태 루트는 문서가 사는 레포에서 오므로 레포 안 파일을
# 그대로 넘기면 원장 자리가 이 레포의 상태 폴더로 간다. 펜스 추출은 원본 "$SKILL" 에서 한다.
mkdir -p "$SCRATCH/docs"; cp "$SKILL" "$SCRATCH/docs/SKILL.md"; SPEC_DOC="$SCRATCH/docs/SKILL.md"

STALE_MARK='STALE_ROUND1_zz9'

# ── 펜스 추출 ────────────────────────────────────────────────────────────────
FENCE="$SCRATCH/fence.sh"
awk '
  /codex-gate:begin[[:space:]]+runner=codex_review\.py/ {ing=1; next}
  /codex-gate:end/ {ing=0}
  ing && /^```bash$/ {inb=1; next}
  ing && inb && /^```$/ {inb=0; next}
  ing && inb {print}
' "$SKILL" > "$FENCE"
fence_lines="$(grep -c . "$FENCE" || true)"
if [ "${fence_lines:-0}" -lt 10 ]; then
  no "추출: codex-gate 펜스가 ${fence_lines:-0}줄이다 — 마커가 사라졌거나 추출이 깨졌다. 아래 판정은 전부 무의미하다"
  finish
  exit
fi
ok "추출: codex-gate 펜스 ${fence_lines}줄"
if bash -n "$FENCE" 2>/dev/null; then
  ok "추출: 펜스가 문법적으로 실행 가능하다 (bash -n)"
else
  no "추출: 펜스가 bash -n 을 통과하지 못한다 — 읽기로는 옳아 보여도 돌지 않는다"
fi
# 펜스의 계약은 「앞에 이어 붙여라」라서 앞 블록의 셸 옵션을 물려받을 수 있다. 가장 엄한
# 조합을 앞에 붙인 사본 — 아래 E 셀이 같은 경로를 그 아래서 다시 돌린다.
FENCE_E="$SCRATCH/fence-errexit.sh"
{ echo 'set -euo pipefail'; cat "$FENCE"; } > "$FENCE_E"
post_state() {   # post_state <path> → absent | 0byte | <N>B
  if [ ! -e "$1" ]; then echo absent
  elif [ ! -s "$1" ]; then echo 0byte
  else echo "$(wc -c < "$1" | tr -d ' ')B"; fi
}
yml_of() { printf '%s/docreview-codex.yaml' "$(dir_of "$1" "$SPEC_DOC")"; }

# ── 가짜 플러그인 루트 ───────────────────────────────────────────────────────
PR="$SCRATCH/plugin"
mkdir -p "$PR/scripts"
cp "$ROOT/plugins/spec-distill/scripts/state_path.py"        "$PR/scripts/"
cp "$ROOT/plugins/spec-distill/scripts/legacy_names.py"      "$PR/scripts/"
cp "$ROOT/plugins/spec-distill/scripts/detect_codex.sh"      "$PR/scripts/"
cp "$ROOT/plugins/spec-distill/scripts/codex-killswitch.conf" "$PR/scripts/"
cp -L "$ROOT/plugins/spec-distill/scripts/docreview_state.py" "$ROOT/plugins/spec-distill/scripts/docreview_config.py" \
  "$ROOT/plugins/spec-distill/scripts/nofollow_write.py" "$ROOT/plugins/spec-distill/scripts/ledger_marker.py" "$PR/scripts/"
ln -s "$ROOT/plugins/spec-distill/references" "$PR/references"
DETECTOR="$PR/scripts/detect_codex.sh"
# dir_of <sid> <doc> → 그 셀(홈)·문서의 엔진 상태 디렉토리. 펜스가 쓰는 도출과 같은 한 줄이다.
# 스크래치 홈은 git 밖이라 상태 루트가 cwd fallback(`<홈>/.claude/spec-distill`)이 된다. 셀마다 홈이
# 달라 상태 루트가 갈리므로 셀끼리 원장을 나눠 쓰지 않는다(도출 자체에는 세션 칸이 없다).
dir_of() {
  python3 "$PR/scripts/docreview_state.py" state-dir-for \
      --root "$SCRATCH/$1/.claude/spec-distill" --doc "$2" 2>/dev/null
}
hold() {   # hold <상태 폴더> <sid> — 라운드를 여는 펜스가 하듯 이 세션의 리뷰 표지를 잡는다
  python3 "$PR/scripts/ledger_marker.py" acquire --dir "$1" --session "$2" >/dev/null
}

cp -L "$ROOT/plugins/spec-distill/scripts/codex_review.py" "$ROOT/plugins/spec-distill/scripts/seal-worktree.sh" "$ROOT/plugins/spec-distill/scripts/qg-worktree.sh" "$PR/scripts/"

# ── PATH: 감지기의 `--version` probe 에만 답하는 자리표 ──────────────────────
BIN_OK="$SCRATCH/bin-ok"; BIN_NONE="$SCRATCH/bin-none"
mkdir -p "$BIN_OK" "$BIN_NONE"
printf '#!/usr/bin/env bash\n[ "${1:-}" = "--version" ] && { echo "codex-cli 0.145.0"; exit 0; }\nexit 0\n' > "$BIN_OK/codex"
chmod +x "$BIN_OK/codex"
cp "$ROOT/plugins/quality-gates/tests/mocks/bin-stubs/"* "$BIN_OK/"   2>/dev/null || true
cp "$ROOT/plugins/quality-gates/tests/mocks/bin-stubs/"* "$BIN_NONE/" 2>/dev/null || true
BASE="/usr/bin:/bin"

# ── 하니스 전제 — sid 가 «도출»을 통과하는가 (이 락 자신의 vacuity 바닥) ─────
# `state_path.py` 의 세션 이름 검사는 **8자 이상**을 요구한다. 짧은 sid 를 쓰면 도출이
# 조용히 실패해 `$CODEX_YAML` 이 비고, 그러면 게이트가 `start` 를 부르지 않아 앞 목록도 그대로다 —
# 아래 케이스는 「지우지 않았다」가 아니라 「아무것도 재지 않았다」가 되는데 둘의 겉모습이
# 같다. 쓰는 이름을 전부 미리 통과시켜, 계측기가 죽은 채로 판정이 나오는 것을 막는다.
SIDS="rs01kill rs02noin rs03noip rs04nodt rs09down rs10ctlx
      rs12pred rs21kill rs22noin rs23noip rs24nodt rs30plce
      rs31swep rs32swpe"
# 확인은 python 한 번이다 — sid 마다 세션 검사에 지면 `BAD <sid>`, 문서별 자리를 얻으면 `DIR <sid> <자리>`.
# 문서별 자리가 도출되지 않으면 셀이 심는 경로가 스크래치의 빈 자리로 떨어진다 — 같은 붕괴다.
spec_probe='import os, sys
scripts, scratch, doc = sys.argv[1:4]
sys.path.insert(0, scripts)
import state_path, docreview_state as ds
for sid in sys.argv[4:]:
    os.environ["DEVBREW_SPEC_DISTILL_SESSION_ID"] = sid
    if state_path.resolve_session_id(None) != sid:
        print("BAD", sid)
    try:
        print("DIR", sid, ds.state_dir_for(os.path.join(scratch, sid, ".claude", "spec-distill"), doc))
    except Exception:
        pass'
probe_out="$(python3 -c "$spec_probe" "$PR/scripts" "$SCRATCH" "$SPEC_DOC" $SIDS 2>/dev/null)"
LF='
'
bad_sid=""; sid_n=0
for s in $SIDS; do
  sid_n=$((sid_n + 1))
  case "$LF$probe_out$LF" in *"${LF}BAD ${s}${LF}"*) bad_sid="$bad_sid $s" ;; esac
  case "$LF$probe_out" in *"${LF}DIR ${s} /"*) ;; *) bad_sid="$bad_sid $s(state-dir-for)" ;; esac
done
n_bad="$(printf '%s\n' "$probe_out" | grep -c '^BAD ')"; n_dir="$(printf '%s\n' "$probe_out" | grep -c '^DIR ')"
if [ "$sid_n" -gt 0 ] && [ -z "$bad_sid" ] && [ "$n_bad" -eq 0 ] && [ "$n_dir" -eq "$sid_n" ]; then
  ok "전제: 이 락이 쓰는 sid 전부가 state_path.py 의 세션 이름 검사를 통과한다 (도출이 조용히 죽지 않는다)"
else
  no "전제: sid 도출 실패 —${bad_sid} (sid ${sid_n}개 · BAD ${n_bad}줄 · DIR ${n_dir}줄). 그 케이스들은 \$CODEX_YAML 이 비어 아무것도 재지 못한다(계측기 붕괴)"
fi
# 짝 — 첫 sid 하나는 명령줄 두 호출(session-id · state-dir-for)로 돈다. 묶은 확인은 명령줄의 main() 을 지나지 않는다.
set -- $SIDS; pair_sid="${1:-}"; set --
pair_id="$(DEVBREW_SPEC_DISTILL_SESSION_ID="$pair_sid" python3 "$PR/scripts/state_path.py" session-id 2>/dev/null)"; pair_id_rc=$?
pair_dir="$(dir_of "$pair_sid" "$SPEC_DOC")"; pair_dir_rc=$?
assert_eq "$pair_id_rc $pair_dir_rc" "0 0" "전제 짝: 명령줄 두 호출(session-id · state-dir-for)이 종료 코드 0 으로 끝난다"
pair_cli="$pair_id|$pair_dir"
scratch_re="$(printf '%s' "$SCRATCH" | sed -E 's/[][\.*^$+?(){}|]/\\&/g')"
assert_grep "$pair_cli" "^${pair_sid}[|]${scratch_re}/${pair_sid}/\.claude/spec-distill/\.docreview/SKILL-[0-9a-f]{16}\$" \
  "전제 짝: 명령줄의 session-id 는 sid 그대로를, state-dir-for 는 <홈>/.claude/spec-distill/.docreview/SKILL-<16자> 를 낸다"
assert_eq "$pair_cli" "${pair_sid}|$(printf '%s\n' "$probe_out" | sed -n "s/^DIR ${pair_sid} //p")" \
  "전제 짝: 명령줄 결과(<sid>|<자리>)가 묶은 확인의 같은 sid 결과와 글자까지 같다"

plant_stale() {   # plant_stale <path>
  printf 'findings:\n  - agent: codex-reviewer\n    ref: s1\n    layer: 2\n    category: placeholder\n    anchor: "#12-files-to-modify"\n    disposition: decide\n    summary: "%s"\n    evidence: null\nmeta:\n  codex_failed: false\n  exit_code: 0\n' "$STALE_MARK" > "$1"
}

# `run_fence <sid> <bin> <plant?> [env…]` → 산출물 경로를 stdout 으로. 판결 줄은 `$SCRATCH/<sid>.out` 에 남는다.
# 경로는 `${RUN_DOC:-$SPEC_DOC}` 문서의 자리다 — 셀이 넘기는 `spec_path` 와 같은 문서여야 한다.
CASE_ERR=""
run_fence() {
  local sid="$1" bin="$2" plant="$3"; shift 3
  local home="$SCRATCH/$sid" dir yml
  dir="$(dir_of "$sid" "${RUN_DOC:-$SPEC_DOC}")"; [ -n "$dir" ] || dir="$home/.nodir"
  mkdir -p "$dir"; hold "$dir" "$sid"; yml="$dir/docreview-codex.yaml"
  [ "$plant" = "plant" ] && plant_stale "$yml"
  CASE_ERR="$SCRATCH/$sid.err"
  # cwd 를 스크래치로 둔다 — `state_path.py` 가 git 밖에서 cwd fallback 을 쓰므로
  # 상태 루트가 리포의 `.claude/` 가 아니라 이 임시 트리 안에 생긴다.
  ( cd "$home" && env -i PATH="$bin:$BASE" HOME="$home" CODEX_API_KEY=t \
      PYTHONDONTWRITEBYTECODE=1 CLAUDE_PLUGIN_ROOT="$PR" \
      DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" \
      "$@" bash "${RUN_FENCE:-$FENCE}" ) >"$SCRATCH/$sid.out" 2>"$CASE_ERR"
  printf '%s' "$yml"
}

# 부재 · 0바이트 · 이번 라운드의 실패 기록 — 셋 다 하류에서 codex 부재다
neutralised() { [ ! -s "$1" ] || { ! grep -q "$STALE_MARK" "$1" && grep -q '^  codex_failed: true' "$1"; }; }
verdict() { grep -qx "codex-review: $2" "$SCRATCH/$1.out" 2>/dev/null; }   # verdict <sid> <판결>

# ── A) 잔존물 — 돌지 못한 네 경로 ─────────────────────────────────────────────
# skip 분기는 codex 호출 0회라 「게이트가 정확히 동작했다」와 구별되지 않는다. 호출 수를
# 세는 형제 하니스(qg `test_codex_gate_observation.sh`)가 이 자리를 못 보는 이유다.
residue_case() {   # residue_case <라벨> <sid> <bin> <기대 판결> [env…]
  local label="$1" sid="$2" bin="$3" want="$4"; shift 4
  local yml; yml="$(run_fence "$sid" "$bin" plant "$@")"
  if neutralised "$yml" && verdict "$sid" "$want" && grep -q "reason.*${want#* }" "$yml"; then
    ok "A($label): 직전 라운드 산출물 자리에 이번 라운드의 사유가 남는다 ($want)"
  else
    no "A($label): 직전 라운드 산출물이 남았거나($(post_state "$yml")) 판결 · 사유가 '$want' 이 아니다 ($(tail -1 "$SCRATCH/$sid.out"))"
  fi
}
residue_case "kill switch"          rs01kill  "$BIN_OK"   "UNAVAILABLE kill_switch" spec_path="$SPEC_DOC" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1
residue_case "codex 미설치"          rs02noin  "$BIN_NONE" "UNAVAILABLE not_installed" spec_path="$SPEC_DOC"
# 문서 미상 — 펜스가 경로를 도출하지 못한다. 원장은 문서 단위라 세션을 넘어 공유되므로(`.docreview/`)
# 다른 문서의 codex 산출물은 다른 리뷰의 것이다 — 건드리지 않는다. 그 라운드는 codex 축을 건너뛴다.
yml="$(run_fence rs03noip "$BIN_OK" plant)"
if [ -s "$yml" ] && grep -q "$STALE_MARK" "$yml" && verdict rs03noip "FAILED gate_inputs_missing"; then
  ok "A(게이트 입력 부재): 문서를 모르면 다른 문서의 codex 산출물을 건드리지 않고 codex 축을 건너뛴다 (gate_inputs_missing)"
else
  no "A(게이트 입력 부재): 문서를 모르는 라운드가 다른 문서의 codex 산출물을 바꿨거나($(post_state "$yml")) gate_inputs_missing 공시가 없다"
fi

# 감지기 부재 — 배포 지점이 사라진 상태. 리포를 건드리지 않고 «가짜 루트»에서만 지운다.
mv "$DETECTOR" "$SCRATCH/detector.bak"
residue_case "감지기 부재"           rs04nodt  "$BIN_OK"   "FAILED detect_failed" spec_path="$SPEC_DOC"
mv "$SCRATCH/detector.bak" "$DETECTOR"

# ── D) 하류가 실제로 무엇을 보는가 (end-to-end 한 셀 + 대조군) ───────────────
# A 는 디스크를 본다. 보안 결과는 **소비자가 무엇을 섭취하는가**이므로 그 채널을 직접 잰다.
SD_SCRIPTS="$ROOT/plugins/spec-distill/scripts"
FXD="$ROOT/shared/tests/fixtures/docreview"
PROFILE_D="$ROOT/plugins/spec-distill/references/docreview-profiles/design-doc.md"
# 원장을 여는 셀의 문서 — 원장의 `doc` 과 펜스의 `spec_path` 가 같은 문서라야 그 원장이
# 앉은 자리가 펜스가 도출하는 자리다.
mkdir -p "$SCRATCH/docs"; cp "$FXD/design-sample.md" "$SCRATCH/docs/design-sample.md"; DOC_D="$SCRATCH/docs/design-sample.md"
downstream() {   # downstream <상태dir> <codex 경로> → "absent|items|marks"
  python3 "$SD_SCRIPTS/docreview_route.py" prepare-recritic --state-dir "$1" \
      --critic "$FXD/critic-r1.txt" --codex "$2" > "$1/prep.json" 2>/dev/null
  python3 - "$1/prep.json" "$STALE_MARK" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
g = d.get("degrade", {})
items = d.get("items") or []
print("%s|%d|%d" % (g.get("codex_absent"), len(items),
                    json.dumps(items, ensure_ascii=False).count(sys.argv[2])))
PY
}
mk_state() {   # mk_state <dir>
  python3 "$SD_SCRIPTS/docreview_state.py" init --state-dir "$1" --doc "$DOC_D" --profile "$PROFILE_D" >/dev/null
  python3 "$SD_SCRIPTS/docreview_state.py" begin-round --state-dir "$1" >/dev/null
}
sid=rs09down; home="$SCRATCH/$sid"; D="$(dir_of "$sid" "$DOC_D")"; mkdir -p "$D"
mk_state "$D"
yml="$(RUN_DOC="$DOC_D" run_fence "$sid" "$BIN_OK" plant spec_path="$DOC_D" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1)"
got="$(downstream "$D" "$yml")"
sid=rs10ctlx; home2="$SCRATCH/$sid"; D2="$(dir_of "$sid" "$DOC_D")"; mkdir -p "$D2"
mk_state "$D2"
ctl="$(downstream "$D2" "$D2/never-written.yaml")"
if [ "${got%%|*}" != "True" ] || [ "${got##*|}" != "0" ]; then
  no "D: kill switch 라운드에서 하류가 codex 를 정상으로 읽는다 (absent|items|직전마커 = $got) — 사용자가 끈 축이 켜진 것으로 보고된다"
else
  ok "D: kill switch 라운드에서 하류가 codex 부재로 읽고 직전 라운드 마커를 하나도 섭취하지 않는다 ($got)"
fi
if [ "$got" = "$ctl" ]; then
  ok "D 대조군: 잔존물이 있던 라운드의 하류 판정이 «애초에 파일이 없던» 라운드와 완전히 같다 ($ctl)"
else
  no "D 대조군: 잔존물 라운드($got)와 파일 없는 라운드($ctl)의 하류 판정이 다르다 — 잔존물이 어떤 형태로든 판정에 남아 있다"
fi

# ── A3) 중화가 불가능한 조합 — 집행은 하류의 시점 판별이다 ──────────────────
# 디렉토리·파일 둘 다 쓰기 불가여도 상태 파일이 쓰기 가능하면 1단계 `begin-round` 는
# 통과한다(상태 파일은 제자리 덮어쓰기다). 그 라운드에 펜스는 잔존물을 치우지 못하고, 5단계는
# 새 셸에서 같은 경로를 다시 도출해 넘긴다 — 판정을 지키는 것은 `prepare-recritic` 이
# 라운드 시작보다 먼저 쓰인 파일을 부재로 읽는 것 하나다.
prep_view() {   # prep_view <prep.json> → "absent|reason|직전마커"
  python3 - "$1" "$STALE_MARK" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
g = d.get("degrade", {})
print("%s|%s|%d" % (g.get("codex_absent"), g.get("codex_reason"),
                    json.dumps(d.get("items") or [], ensure_ascii=False).count(sys.argv[2])))
PY
}
sid=rs12pred; home="$SCRATCH/$sid"; D="$(dir_of "$sid" "$DOC_D")"; mkdir -p "$D"; hold "$D" "$sid"
mk_state "$D"                                    # 라운드 1
yml="$D/docreview-codex.yaml"; plant_stale "$yml"  # 라운드 1 의 codex 산출물
# 직전 라운드의 산출물은 라운드 1 시작 «뒤» · 라운드 2 시작 «앞» 에 쓰인다. 라운드 1 시작을 120초
# 되돌리고 파일을 그 +60초(ns 명시)에 둔다 — 어떤 타임스탬프 해상도에서도 두 시작 사이다.
python3 -c 'import os, sys
sys.path.insert(0, sys.argv[1]); import docreview_state as s
st = s.load_state(sys.argv[2]); r = st["rounds"]["1"]
r["started_mtime_ns"] = int(r["started_mtime_ns"]) - 120 * 10**9; s.save_state(sys.argv[2], st)
t = r["started_mtime_ns"] + 60 * 10**9; os.utime(sys.argv[3], ns=(t, t))' "$SD_SCRIPTS" "$D" "$yml"
chmod 444 "$yml"; chmod 555 "$D"
python3 "$SD_SCRIPTS/docreview_state.py" begin-round --state-dir "$D" >/dev/null 2>&1; brc=$?
rnd="$(python3 "$FXD/st_get.py" "$D/docreview-state.md" 'st["round"]' 2>/dev/null)"
win="$(python3 -c 'import os, sys, yaml; t = open(sys.argv[1], encoding="utf-8").read(); r = yaml.safe_load(t[4:t.find("\n---\n", 4)])["docreview"]["rounds"]; m = os.stat(sys.argv[2]).st_mtime_ns; a = (r.get("1") or {}).get("started_mtime_ns"); b = (r.get("2") or {}).get("started_mtime_ns"); print(a is not None and b is not None and int(a) < m < int(b))' "$D/docreview-state.md" "$yml" 2>/dev/null)"
( cd "$home" && env -i PATH="$BIN_OK:$BASE" HOME="$home" CODEX_API_KEY=t \
    PYTHONDONTWRITEBYTECODE=1 CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" \
    spec_path="$DOC_D" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 \
    bash "$FENCE" ) >/dev/null 2>"$SCRATCH/$sid.err"
left="$(post_state "$yml")"
python3 "$SD_SCRIPTS/docreview_route.py" prepare-recritic --state-dir "$D" --critic "$FXD/critic-r1.txt" \
    --codex "$yml" > "$SCRATCH/$sid.prep.json" 2>/dev/null
chmod 755 "$D"; chmod 644 "$yml"
if [ "$brc" = "0" ] && [ "$rnd" = "2" ] && [ "$win" = "True" ] && [ "$left" != "absent" ] && [ "$left" != "0byte" ]; then
  ok "A3 전제: 이 조합에서 1단계는 통과하고(rc 0, 라운드 2) 잔존물은 두 라운드 시작 사이에 있으며 펜스는 그것을 치우지 못한다 ($left)"
else
  no "A3 전제 붕괴: begin-round rc=$brc 라운드=$rnd 두 시작 사이=$win 잔존=$left — 이 셀은 하류 판별을 재지 못한다"
fi
got="$(prep_view "$SCRATCH/$sid.prep.json")"
if [ "$got" = "True|codex_predates_round|0" ]; then
  ok "A3(시점): 치우지 못한 직전 라운드 산출물을 하류가 부재로 읽는다 — 섭취 0 ($got)"
else
  no "A3(시점): 하류가 직전 라운드 산출물을 이번 라운드 판정으로 읽는다 (absent|reason|직전마커 = $got)"
fi

# ── E) 셸 옵션 상속 — `set -euo pipefail` 을 앞에 붙여도 같은 사후상태인가 ──────
# 앞 블록의 errexit 는 실패한 명령 하나로 펜스를 죽인다. 앞 목록을 못 지우는 권한 조합이나
# `start` 의 0 아닌 종료 코드에서 펜스가 죽으면 잔존물이 살고 SKIPPED 공시조차 안 난다. 판정은 평상시
# 실행(A 의 쌍둥이 셀)과 **같은 디스크 사후상태** + 판결 줄이다.
errexit_case() {   # errexit_case <라벨> <sid> <쌍둥이 sid> <bin> <기대 판결> [env…]
  local label="$1" sid="$2" twin="$3" bin="$4" want="$5"; shift 5
  local yml; yml="$(RUN_FENCE="$FENCE_E" run_fence "$sid" "$bin" plant "$@")"
  if neutralised "$yml" && [ "$(post_state "$yml")" = "$(post_state "$(yml_of "$twin")")" ] && verdict "$sid" "$want"; then
    ok "E($label): errexit 아래서도 사후상태와 판결이 평상시와 같다 ($want)"
  else
    no "E($label): errexit 아래 사후상태 $(post_state "$yml") 또는 판결($(tail -1 "$SCRATCH/$sid.out"))이 다르다 — 펜스가 중간에 죽었다"
  fi
}
errexit_case "kill switch"      rs21kill rs01kill "$BIN_OK"   "UNAVAILABLE kill_switch"   spec_path="$SPEC_DOC" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1
errexit_case "codex 미설치"      rs22noin rs02noin "$BIN_NONE" "UNAVAILABLE not_installed" spec_path="$SPEC_DOC"
yml="$(RUN_FENCE="$FENCE_E" run_fence rs23noip "$BIN_OK" plant)"
if [ "$(post_state "$yml")" = "$(post_state "$(yml_of rs03noip)")" ] && grep -q "$STALE_MARK" "$yml" \
   && verdict rs23noip "FAILED gate_inputs_missing"; then
  ok "E(게이트 입력 부재): errexit 아래서도 다른 문서의 codex 산출물이 그대로이고 gate_inputs_missing 이 공시된다"
else
  no "E(게이트 입력 부재): errexit 아래 사후상태 $(post_state "$yml") 또는 공시가 평상시와 다르다"
fi
mv "$DETECTOR" "$SCRATCH/detector.bak"
errexit_case "감지기 부재"       rs24nodt rs04nodt "$BIN_OK"   "FAILED detect_failed" spec_path="$SPEC_DOC"
mv "$SCRATCH/detector.bak" "$DETECTOR"
# sid 미해석 — 경로를 도출할 수 없는 채로 들어온 라운드. 도출 실패의 rc 가 errexit 로 펜스를
# 죽이면 gate_inputs_missing 공시가 사라진다.
home="$SCRATCH/nosid-e"; mkdir -p "$home"
( cd "$home" && env -i PATH="$BIN_OK:$BASE" HOME="$home" CODEX_API_KEY=t \
    PYTHONDONTWRITEBYTECODE=1 CLAUDE_PLUGIN_ROOT="$PR" spec_path="$SPEC_DOC" \
    bash "$FENCE_E" ) >"$SCRATCH/nosid-e.out" 2>"$SCRATCH/nosid-e.err"
if verdict nosid-e "FAILED gate_inputs_missing"; then
  ok "E(sid 미해석): 세션 id 도출 실패가 펜스를 죽이지 않고 gate_inputs_missing 으로 공시된다"
else
  no "E(sid 미해석): errexit 아래서 gate_inputs_missing 공시가 없다 — 도출 실패가 펜스를 죽였다"
fi

# ── P) 문서별 자리 — `## 입력` + 펜스를 차가운 셸에서 실행해 경로를 관측한다 ──────────
# 문서 둘을 리뷰하면 둘의 엔진 상태와 codex 산출물이 다른 자리에 앉아야 한다 —
# 한 자리를 나눠 쓰면 둘째 문서가 첫 문서의 라운드·재리뷰 상한·finding 을 물려받는다. 같은
# 문서는 dispatch 를 넘어 같은 자리로 돌아와야 한다(라운드 연속성). 두 번째 문서는 첫 문서와
# **파일 이름이 같다** — 이름표(stem)만으로 갈리면 도출에서 문서 경로가 빠져도 통과한다.
# 텍스트가 아니라 실행 결과로 판정한다: 블록을 잘라 이어 붙이고 끝에 관측 줄 하나를 단다.
INPUT="$SCRATCH/input.sh"
# `## 입력` 절에는 후보 펜스가 먼저 온다 — 첫 블록이 아니라 줄머리 `STATE_DIR=` 대입을 담은
# 첫 블록을 고른다. 그런 블록이 없으면 아래 추출 검사가 RED 다.
awk '
  /^## 입력$/ {ins=1; next}
  /^## 프로필$/ {ins=0}
  ins && /^```bash$/ {inb=1; buf=""; has=0; next}
  ins && inb && /^```$/ {inb=0; if (has && !seen) {printf "%s", buf; seen=1}; next}
  ins && inb {buf = buf $0 "\n"; if ($0 ~ /^STATE_DIR=/) has=1}
' "$SKILL" > "$INPUT"
if grep -q '^STATE_DIR=' "$INPUT" && bash -n "$INPUT" 2>/dev/null; then
  ok "P 추출: \`## 입력\` 블록 $(grep -c . "$INPUT")줄 — STATE_DIR 대입을 담고 bash -n 을 통과한다"
else
  no "P 추출: \`## 입력\` 블록이 비었거나 STATE_DIR 대입이 없거나 문법이 깨졌다 — 아래 판정은 무의미하다"
fi
OBS_LINE='printf "ROOT=%s\nSID=%s\nSTATE_DIR=%s\nCODEX_YAML=%s\n" "${ROOT:-}" "${harness_sid:-}" "${STATE_DIR:-}" "${CODEX_YAML:-}" > "$OBS"'
{ cat "$INPUT"; cat "$FENCE"; printf '%s\n' "$OBS_LINE"; } > "$SCRATCH/input-fence.sh"
{ cat "$FENCE"; printf '%s\n' "$OBS_LINE"; } > "$SCRATCH/fence-only.sh"
mkdir -p "$SCRATCH/other"; cp "$DOC_D" "$SCRATCH/other/design-sample.md"
DOC_B="$SCRATCH/other/design-sample.md"
place() {   # place <sid> <doc> <script> <관측 파일> — codex 는 kill switch 로 끈다
  local home="$SCRATCH/$1"; mkdir -p "$home"
  ( cd "$home" && env -i PATH="$BIN_OK:$BASE" HOME="$home" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" \
      DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 spec_path="$2" OBS="$4" bash "$3" ) >/dev/null 2>"$4.err"
}
obs() { sed -n "s/^$2=//p" "$1" 2>/dev/null; }
place rs30plce "$DOC_D" "$SCRATCH/input-fence.sh" "$SCRATCH/p1.obs"
place rs30plce "$DOC_B" "$SCRATCH/input-fence.sh" "$SCRATCH/p2.obs"
place rs30plce "$DOC_D" "$SCRATCH/input-fence.sh" "$SCRATCH/p3.obs"
place rs30plce "$DOC_D" "$SCRATCH/fence-only.sh"  "$SCRATCH/p4.obs"
sa="$(obs "$SCRATCH/p1.obs" STATE_DIR)"; ca="$(obs "$SCRATCH/p1.obs" CODEX_YAML)"
sb="$(obs "$SCRATCH/p2.obs" STATE_DIR)"; cb="$(obs "$SCRATCH/p2.obs" CODEX_YAML)"
sa2="$(obs "$SCRATCH/p3.obs" STATE_DIR)"; ca2="$(obs "$SCRATCH/p3.obs" CODEX_YAML)"
ca4="$(obs "$SCRATCH/p4.obs" CODEX_YAML)"
r1="$(obs "$SCRATCH/p1.obs" ROOT)"; r2="$(obs "$SCRATCH/p2.obs" ROOT)"
id1="$(obs "$SCRATCH/p1.obs" SID)"; id2="$(obs "$SCRATCH/p2.obs" SID)"
if [ -n "$sa" ] && [ -n "$ca" ] && [ -n "$sb" ] && [ -n "$cb" ]; then
  ok "P 전제: 두 문서 모두 STATE_DIR · CODEX_YAML 이 도출된다 (빈 값끼리의 비교가 아니다)"
else
  no "P 전제 붕괴: STATE_DIR='$sa'/'$sb' CODEX_YAML='$ca'/'$cb' — 아래 비교는 공허하다 ($(head -c 300 "$SCRATCH/p1.obs.err" 2>/dev/null))"
fi
if [ "$sa" != "$sb" ] && [ "$ca" != "$cb" ]; then
  ok "P1: 한 세션의 다른 두 문서가 다른 STATE_DIR · 다른 CODEX_YAML 을 받는다"
else
  no "P1: 한 세션의 다른 두 문서가 같은 자리를 나눠 쓴다 (STATE_DIR $sa = $sb 또는 CODEX_YAML $ca = $cb)"
fi
if [ -n "$sa" ] && [ "$sa2" = "$sa" ] && [ "$ca2" = "$ca" ]; then
  ok "P2: 같은 문서를 새 셸에서 다시 도출하면 같은 STATE_DIR · CODEX_YAML 이다 (라운드 연속성)"
else
  no "P2: 같은 문서의 재도출이 다른 자리를 낸다 ($sa → $sa2 · $ca → $ca2)"
fi
if [ -n "$ca" ] && [ "$ca4" = "$ca" ]; then
  ok "P3: \`## 입력\` 없이 펜스만 돌아도 같은 CODEX_YAML 을 도출한다 (펜스의 재도출 = 같은 도출)"
else
  no "P3: 펜스 단독 재도출($ca4)이 \`## 입력\` 경유($ca)와 다르다"
fi
if [ -n "$sa" ] && [ "$ca" = "$sa/docreview-codex.yaml" ]; then
  ok "P4: codex 산출물이 그 문서의 상태 디렉토리 안에 있다"
else
  no "P4: codex 산출물($ca)이 그 문서의 상태 디렉토리($sa) 밖이다"
fi
# P5 — 문서별 디렉토리는 세션 칸 없이 상태 루트(`$ROOT`) 아래 `.docreview/` 에 앉는다(원장은 문서 단위라 세션을
# 넘어 이어진다). 두 문서가 같은 루트를 보는가와 sid 가 풀렸는가는 그대로 잰다 — sid 는 경로가 아니라 다른 장치
# (동시 리뷰 표지)가 쓴다.
if [ -n "$r1" ] && [ -n "$id1" ] && [ "$r1" = "$r2" ] && [ "$id1" = "$id2" ] && [ "${sa%/*}" = "$r1/.docreview" ] && [ "${sb%/*}" = "$r1/.docreview" ]; then
  ok "P5: 두 문서는 같은 상태 루트(\$ROOT)를 보고, 문서별 디렉토리는 그 아래 .docreview/ 에 앉는다 (세션 칸 없음)"
else
  no "P5: 상태 루트 또는 문서별 디렉토리의 자리가 어긋났다 (ROOT $r1 / $r2 · SID $id1 / $id2 · STATE_DIR $sa / $sb)"
fi

# ── S) 문서 미상 — 다른 문서의 산출물을 건드리지 않는다 ────────────────────────────
# `$spec_path` 가 비면 펜스는 경로를 도출하지 못한다. 원장은 문서 단위라 세션을 넘어 공유되고(`.docreview/`),
# 그 아래 다른 문서의 codex 산출물은 다른 리뷰(다른 세션일 수 있다)의 것이다 — 문서를 모르는 라운드는
# 아무것도 지우지 않는다. 그 라운드는 `init` 이 `state_dir_missing` 으로 멈추고 codex 축도 건너뛴다. 두 문서의
# 자리에 codex 산출물 · 원장 · 다른 이름의 파일을 심고 전부 바이트 동일로 남는지 잰다(잠근 파일도 같다).
unknown_doc_case() {   # unknown_doc_case <라벨> <sid> <펜스>
  local label="$1" sid="$2" fence="$3" home DA DB g f i lost=""
  home="$SCRATCH/$sid"
  DA="$(dir_of "$sid" "$DOC_D")"; DB="$(dir_of "$sid" "$DOC_B")"; mkdir -p "$DA" "$DB"
  mk_state "$DA"
  printf 'critic verbatim\n' > "$DA/critic.txt"
  printf -- '---\ndocreview: {doc: other}\n---\n' > "$DB/docreview-state.md"
  plant_stale "$DA/docreview-codex.yaml"; plant_stale "$DB/docreview-codex.yaml"
  g="$SCRATCH/$sid.golden"; mkdir -p "$g"; i=0
  for f in "$DA/docreview-state.md" "$DA/critic.txt" "$DA/docreview-codex.yaml" "$DB/docreview-state.md" "$DB/docreview-codex.yaml"; do
    i=$((i+1)); cp "$f" "$g/$i"
  done
  # 다른 문서의 자리를 잠근다(파일 444 · 디렉토리 555) — 복원은 cleanup 트랩의 `chmod -R u+w` 도 진다.
  chmod 444 "$DB/docreview-codex.yaml"; chmod 555 "$DB"
  ( cd "$home" && env -i PATH="$BIN_OK:$BASE" HOME="$home" CODEX_API_KEY=t \
      PYTHONDONTWRITEBYTECODE=1 CLAUDE_PLUGIN_ROOT="$PR" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" \
      bash "$fence" ) >"$SCRATCH/$sid.out" 2>"$SCRATCH/$sid.err"
  chmod 755 "$DB"; chmod 644 "$DB/docreview-codex.yaml"
  if [ "$DA" != "$DB" ] && verdict "$sid" "FAILED gate_inputs_missing"; then
    ok "S($label) 전제: 두 문서가 다른 자리이고 펜스가 문서 미상 경로(gate_inputs_missing)로 돌았다"
  else
    no "S($label) 전제 붕괴: 두 문서 자리가 같거나 펜스가 문서 미상 경로로 돌지 않았다 — 아래 판정은 그 경로를 재지 않는다"
  fi
  i=0
  for f in "$DA/docreview-state.md" "$DA/critic.txt" "$DA/docreview-codex.yaml" "$DB/docreview-state.md" "$DB/docreview-codex.yaml"; do
    i=$((i+1)); cmp -s "$g/$i" "$f" 2>/dev/null || lost="$lost ${f#"$home"/}"
  done
  if [ -z "$lost" ]; then
    ok "S($label): 문서를 모르면 두 문서의 codex 산출물 · 엔진 원장 · 다른 파일이 바이트 동일로 남는다 (다른 리뷰의 판정을 지우지 않는다)"
  else
    no "S($label): 문서를 모르는 라운드가 다른 문서의 파일을 지우거나 바꿨다:$lost"
  fi
}
unknown_doc_case "평상시" rs31swep "$FENCE"
unknown_doc_case "errexit" rs32swpe "$FENCE_E"

finish

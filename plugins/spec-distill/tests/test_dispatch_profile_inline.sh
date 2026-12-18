#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/references/docreview-profiles/brief.md plugins/spec-distill/references/docreview-profiles/design-doc.md plugins/spec-distill/scripts/brief_review_state.py plugins/spec-distill/scripts/state_path.py plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/references/docreview-profiles/seed.md plugins/spec-distill/scripts/clear_critic_outputs.sh
#
# 두 엔진 자리(`reviewing-brief` · `spec-review`)의 탐지 · 재비판 dispatch 가 `<profile>` 슬롯에 프로필
# **경로가 아니라 내용**을 싣는가. 설치본에서 프로필은 플러그인 캐시(사용자 cwd 밖)에 있어 리뷰어의 Read 가
# 권한 거부되고, 리뷰어는 기준 없이 판정한다 — 엔진은 그 사실을 모른다.
#
#   A  `## dispatch 블록 둘` 절 산문(펜스 밖)에 body-unique 문구 「경로가 아니라 **프로필 파일의 내용**을 싣는다」
#   B  양의 짝 — 같은 절에 `<profile>${PROFILE}</profile>` 슬롯이 brief 3 · spec 2 개 실재
#   C  `profile-content` 마커 사이 펜스가 그 절 안에 있고, `cat "$PROFILE"` 를 부르며, 실패 분기가
#      「dispatch 하지 않는다」를 말하고 rc 1 로 끝난다
#   X  그 펜스를 차가운 셸에서 실행한다 — 실제 플러그인 루트면 stdout 이 프로필 파일 내용 그대로(rc 0),
#      프로필이 없는 루트면 rc 1 · loud advisory · stdout 비움. 앞 블록의 `set -euo pipefail` 을 물려받아도 같다.
#      실패 분기는 미리 채워 둔 `$STATE_DIR/critic.txt`(직전 라운드 critic 출력)를 비우고, 성공 경로는 건드리지
#      않는다. brief 는 실패를 degrade 원장(없으면 두 번째 채널)에 남긴다.
#   S  (설계 2026-09-27-review-stopping-criterion AC16) 세 진입 skill(reviewing-brief · spec-review ·
#      intent-sync)의 profile-content 펜스 출력에 `must_catch:` 줄이 없고, 그 줄을 뺀 나머지는 프로필 파일과
#      바이트 동일하다 — 막는 축을 아는 리뷰어는 category 라벨로 차단 여부를 조종할 수 있다.
# 실제 agent · codex 는 부르지 않는다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/references/docreview-profiles/brief.md"
  echo "plugins/spec-distill/references/docreview-profiles/design-doc.md"
  echo "plugins/spec-distill/scripts/brief_review_state.py"
  echo "plugins/spec-distill/scripts/state_path.py"
  echo "plugins/spec-distill/skills/intent-sync/SKILL.md"
  echo "plugins/spec-distill/references/docreview-profiles/seed.md"
  echo "plugins/spec-distill/scripts/clear_critic_outputs.sh"
  exit 0
fi

. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/sd-profile-inline.XXXXXX")" || { echo "scratch 생성 실패" >&2; exit 1; }
[ -n "$SCRATCH" ] && [ -d "$SCRATCH" ] || { echo "scratch 가 유효한 디렉토리가 아니다" >&2; exit 1; }
trap 'rm -rf "$SCRATCH"' EXIT

PHRASE='경로가 아니라 **프로필 파일의 내용**을 싣는다'
SLOT='<profile>${PROFILE}</profile>'

section() {   # section <SKILL> <제목 정규식> → 그 `## ` 절 본문(다음 `## ` 직전까지, 펜스 인식)
  SEC="$2" awk '
    !on && $0 ~ ("^## " ENVIRON["SEC"]) {on=1; next}
    on && /^```/ {fence=!fence}
    on && !fence && /^## / {exit}
    on
  ' "$1"
}
prose_of() { awk '/^```/ {f=!f; next} !f' <<<"$1"; }
cut_marked() {   # cut_marked <SKILL> → profile-content 마커 사이의 bash 블록
  awk '/<!-- profile-content:begin -->/ {g=1; next}
       /<!-- profile-content:end -->/ {g=0}
       g && /^```bash$/ {b=1; next}
       g && b && /^```$/ {b=0; next}
       g && b' "$1"
}
fail_branch() {   # fail_branch <펜스 파일> → `if [ "$prof_rc" -ne 0 ]` 부터 짝 `fi` 까지
  awk '!inb && /^if \[ "\$prof_rc" -ne 0 \]/ {inb=1} inb {print} inb && /^fi$/ {exit}' "$1"
}
expect_stripped() {   # expect_stripped <프로필> → frontmatter 의 must_catch 줄만 뺀 내용. 오라클은
  # shared/tests/fixtures/docreview/strip_must_catch.py(독립 스크립트) — 펜스는 sed 로 같은 일을
  # 하므로, 여기서 그 로직을 python 으로 다시 베끼면 두 구현이 같은 결함을 공유할 수 있다(펜스와 독립이 아니게
  # 된다). 스크립트를 그대로 불러 결과를 비교한다.
  local dst="$SCRATCH/expect-stripped.$(basename "$1" .md).txt"
  python3 "$ROOT/shared/tests/fixtures/docreview/strip_must_catch.py" "$1" "$dst" >/dev/null 2>&1 || return 1
  cat "$dst"
}

# 차가운 셸의 python3 가 PyYAML 을 찾게 한다(셀마다 HOME 을 scratch 로 가둔다 — critic-select 락과 같은 전제).
BASE="/usr/bin:/bin"
YAML_SITE="$(env -i PATH="$BASE" HOME="$HOME" python3 -c 'import os, yaml; print(os.path.dirname(os.path.dirname(os.path.abspath(yaml.__file__))))' 2>/dev/null)"
[ -n "$YAML_SITE" ] && ok "전제: 차가운 셸의 python3 가 PyYAML 을 찾는다" \
  || no "전제: 차가운 셸의 python3 가 PyYAML 을 못 찾는다 — brief 실패 셀의 degrade 기록 판정이 흔들린다"

# 프로필이 없는 가짜 플러그인 루트 — scripts 는 실물, references 는 빈 디렉토리.
PR_NOPROF="$SCRATCH/pr-noprof"; mkdir -p "$PR_NOPROF/references"
ln -s "$SD/scripts" "$PR_NOPROF/scripts"
DOCS="$SCRATCH/docs"; mkdir -p "$DOCS"
cp "$ROOT/shared/tests/fixtures/docreview/brief-sample.md" "$DOCS/brief-sample.md"
cp "$ROOT/shared/tests/fixtures/docreview/design-sample.md" "$DOCS/design-sample.md"
printf -- '---\nx: 1\n---\n\n## 6. 사용자 원문\n\n- id: S2\n  source: verbatim\n  round: 1\n  text: "둘째 발화"\n' > "$DOCS/brief-sample.audit.md"

brief_doc() { printf '%s' "$SCRATCH/$1/docs/brief-sample-interview.md"; }   # brief_doc <셀> → 그 셀의 payload 경로
run_fence() {   # run_fence <셀> <펜스 파일> <플러그인 루트> [nodoc] — stdout·stderr·rc 를 scratch 에 남긴다
  # nodoc: 문서 슬롯(PAYLOAD · AUDIT · spec_path)을 넘기지 않는다 — 같은 Bash 호출에서 대입하지 않은 호출이다.
  # brief 의 degrade 원장은 그 인터뷰의 상태 파일(payload 이름에서 도출)이다 — 셀마다 따로 두어야 셀끼리 기록이 섞이지 않는다.
  local cell="$1" fence="$2" pr="$3" home="$SCRATCH/$1"
  local bdoc; bdoc="$(brief_doc "$cell")"
  local docvars=(PAYLOAD="$bdoc" AUDIT="${bdoc%.md}.audit.md" spec_path="$DOCS/design-sample.md")
  [ "${4:-}" = nodoc ] && docvars=()
  mkdir -p "$home/.claude/spec-distill" "$home/docs" "$home/tmp"
  cp "$DOCS/brief-sample.md" "$bdoc"; cp "$DOCS/brief-sample.audit.md" "${bdoc%.md}.audit.md"
  printf -- '---\ntype: interview-state\nseed: 없음\nsession_id: %s\n---\n\nbody\n' "$cell" > "${bdoc%.md}.state.md"
  ( cd "$home" && env -i PATH="$BASE" HOME="$home" TMPDIR="$home/tmp" PYTHONPATH="$YAML_SITE" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$pr" DEVBREW_SPEC_DISTILL_SESSION_ID="$cell" \
      ${docvars[@]+"${docvars[@]}"} "${RUN_SHELL:-bash}" "$fence" ) \
      >"$SCRATCH/$cell.out" 2>"$SCRATCH/$cell.err"
  echo $? > "$SCRATCH/$cell.rc"
}
# seed_critic <셀> <문서> — 그 셀의 문서별 상태 디렉토리(펜스와 같은 도출)에 직전 라운드의 critic 출력을 미리 둔다.
# 경로를 낸다. 도출이나 쓰기가 실패하면 빈 값 — 호출부가 전제로 잰다.
CRITIC_SEED='직전 라운드의 critic 출력'
seed_critic() {
  local cell="$1" doc="$2" home="$SCRATCH/$1" root sdir
  mkdir -p "$home/.claude/spec-distill/$cell" || return 0
  root="$(cd "$home" && env -i PATH="$BASE" HOME="$home" PYTHONPATH="$YAML_SITE" PYTHONDONTWRITEBYTECODE=1 \
      CLAUDE_PLUGIN_ROOT="$SD" DEVBREW_SPEC_DISTILL_SESSION_ID="$cell" python3 "$SD/scripts/state_path.py" state-root 2>/dev/null)"
  [ -n "$root" ] || return 0
  sdir="$(env -i PATH="$BASE" PYTHONPATH="$YAML_SITE" PYTHONDONTWRITEBYTECODE=1 \
      python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$root" --doc "$doc" 2>/dev/null)"
  # 번호 붙은 탐지 출력(critic-<번호>.txt — 탐지 리뷰어가 여럿일 때)도 함께 채운다 — 실패 분기는 둘 다 비운다.
  [ -n "$sdir" ] && mkdir -p "$sdir" && printf '%s\n' "$CRITIC_SEED" > "$sdir/critic.txt" \
    && printf '%s\n' "$CRITIC_SEED" > "$sdir/critic-2.txt" && echo "$sdir/critic.txt"
  return 0
}

seed_ok_plain_b=""; seed_no_plain_b=""   # brief 셀의 원장 자리(critic.txt 경로) — 아래 degrade 기록 판정이 쓴다
for spec in "reviewing-brief:brief.md:3" "spec-review:design-doc.md:2"; do
  sk="${spec%%:*}"; rest="${spec#*:}"; prof="${rest%%:*}"; want_slots="${rest#*:}"
  SKILL="$SD/skills/$sk/SKILL.md"
  PROF="$SD/references/docreview-profiles/$prof"
  SEC="$(section "$SKILL" 'dispatch 블록')"
  lines_sec="$(printf '%s\n' "$SEC" | grep -c . || true)"
  if [ "${lines_sec:-0}" -ge 10 ] && grep -q 'subagent_type:' <<<"$SEC"; then
    ok "$sk: \`## dispatch 블록 둘\` 절을 잘랐다 (${lines_sec}줄, dispatch 블록 포함 — 아래 절 단언이 공허하지 않다)"
  else
    no "$sk: \`## dispatch 블록 둘\` 절을 못 잘랐다 (${lines_sec:-0}줄) — 아래 절 단언이 공허하다"
  fi

  # A — 산문에만 산다(펜스의 echo 가 문구를 대신 만족시키지 못한다).
  assert_contains "$(prose_of "$SEC")" "$PHRASE" \
    "$sk A: dispatch 절 산문이 \`\${PROFILE}\` 에 경로가 아니라 프로필 파일의 내용을 싣는다고 말한다 (body-unique)"

  # B — 양의 짝: 문구가 가리키는 슬롯이 그 절에 실재한다.
  n_slot="$(printf '%s\n' "$SEC" | grep -oF "$SLOT" | wc -l | tr -d ' ')"
  assert_eq "$n_slot" "$want_slots" "$sk B: dispatch 절의 \`$SLOT\` 슬롯이 ${want_slots}개 (탐지 · 재비판)"

  # C — 내용을 얻는 펜스.
  FENCE="$SCRATCH/$sk.fence.sh"; cut_marked "$SKILL" > "$FENCE"
  n_fence="$(grep -c . "$FENCE" || true)"
  if [ "${n_fence:-0}" -ge 4 ] && bash -n "$FENCE" 2>/dev/null; then
    ok "$sk C: profile-content 펜스 ${n_fence}줄 · bash -n 통과"
  else
    no "$sk C: profile-content 펜스가 ${n_fence:-0}줄이거나 문법이 깨졌다 — 마커가 없거나 추출이 깨졌다"
  fi
  grep -qF '<!-- profile-content:begin -->' <<<"$SEC" \
    && ok "$sk C: 그 펜스가 \`## dispatch 블록 둘\` 절 안에 있다" \
    || no "$sk C: profile-content 펜스가 dispatch 절 밖이거나 없다"
  grep -v '^[[:space:]]*#' "$FENCE" | grep -qF 'cat "$PROFILE"' \
    && ok "$sk C: 펜스가 실행 줄에서 \`cat \"\$PROFILE\"\` 로 내용을 얻는다 (Read 가 아니다)" \
    || no "$sk C: 펜스에 \`cat \"\$PROFILE\"\` 실행 줄이 없다"
  FB="$(fail_branch "$FENCE")"
  { grep -qF 'dispatch 하지 않는다' <<<"$FB" && grep -qE '^[[:space:]]*exit 1$' <<<"$FB"; } \
    && ok "$sk C: 실패 분기가 dispatch 하지 않는다고 말하고 rc 1 로 끝난다" \
    || no "$sk C: 실패 분기(\`if [ \"\$prof_rc\" -ne 0 ]\`)가 없거나 dispatch 금지 · rc 1 이 빠졌다"

  # X — 실행. 셀마다 그 셀의 문서별 상태 디렉토리에 직전 라운드의 critic 출력을 미리 둔다 — 실패 분기는 그것을
  # 비워야 하고(5단계가 critic 사망으로 읽는다), 성공 경로는 건드리지 않아야 한다.
  sdoc() { case "$sk" in reviewing-brief) brief_doc "$1" ;; *) printf '%s' "$DOCS/design-sample.md" ;; esac; }   # sdoc <셀>
  if [ "${n_fence:-0}" -ge 4 ]; then
    FENCE_E="$SCRATCH/$sk.fence-errexit.sh"; { echo 'set -euo pipefail'; cat "$FENCE"; } > "$FENCE_E"
    for mode in plain errexit; do
      f="$FENCE"; [ "$mode" = errexit ] && f="$FENCE_E"
      seed_ok="$(seed_critic "ok-$sk-$mode" "$(sdoc "ok-$sk-$mode")")"
      [ "$sk-$mode" = reviewing-brief-plain ] && seed_ok_plain_b="$seed_ok"
      run_fence "ok-$sk-$mode" "$f" "$SD"
      assert_eq "$(cat "$SCRATCH/ok-$sk-$mode.rc")" "0" "$sk X($mode): 실제 루트면 rc 0"
      assert_eq "$(cat "$SCRATCH/ok-$sk-$mode.out")" "$(expect_stripped "$PROF")" "$sk X($mode): stdout 이 프로필 파일에서 must_catch 줄만 뺀 것과 같다 ($prof)"
      assert_eq "$(grep -c '^must_catch:' "$SCRATCH/ok-$sk-$mode.out" || true)" "0" "$sk S($mode): 펜스 출력에 must_catch 줄이 없다"
      assert_eq "$(grep -c '^must_catch:' "$PROF" || true)" "1" "$sk S 전제: 프로필 파일에는 must_catch 줄이 있다(벗기기 단언이 공허하지 않다)"
      assert_eq "$(cat "$seed_ok" 2>/dev/null)" "$CRITIC_SEED" "$sk X($mode) 양의 짝: 성공 경로는 미리 채운 \$STATE_DIR/critic.txt 를 건드리지 않는다"
      assert_eq "$(cat "${seed_ok%/*}/critic-2.txt" 2>/dev/null)" "$CRITIC_SEED" "$sk X($mode) 양의 짝: 성공 경로는 미리 채운 \$STATE_DIR/critic-2.txt 도 건드리지 않는다"
      seed_no="$(seed_critic "no-$sk-$mode" "$(sdoc "no-$sk-$mode")")"
      [ "$sk-$mode" = reviewing-brief-plain ] && seed_no_plain_b="$seed_no"
      { [ -n "$seed_no" ] && [ -s "$seed_no" ]; } \
        && ok "$sk X($mode) 전제: 실패 셀의 \$STATE_DIR/critic.txt 를 직전 라운드 출력으로 채워 뒀다 (아래 비움 단언이 공허하지 않다)" \
        || no "$sk X($mode) 전제: 실패 셀의 \$STATE_DIR/critic.txt 를 채우지 못했다 — 도출이 깨졌다 ('$seed_no')"
      run_fence "no-$sk-$mode" "$f" "$PR_NOPROF"
      assert_eq "$(cat "$SCRATCH/no-$sk-$mode.rc")" "1" "$sk X($mode): 프로필이 없는 루트면 rc 1"
      assert_eq "$(grep -c . "$SCRATCH/no-$sk-$mode.out" || true)" "0" "$sk X($mode): 그때 stdout 은 비었다 (빈 슬롯으로 dispatch 할 거리가 없다)"
      assert_contains "$(cat "$SCRATCH/no-$sk-$mode.err")" "dispatch 하지 않는다" "$sk X($mode): 그때 loud advisory 가 dispatch 금지를 말한다"
      assert_eq "$(wc -c < "$seed_no" 2>/dev/null | tr -d ' ')" "0" "$sk X($mode): 그때 실패 분기가 \$STATE_DIR/critic.txt(직전 라운드 critic 출력)를 비운다"
      assert_eq "$(wc -c < "${seed_no%/*}/critic-2.txt" 2>/dev/null | tr -d ' ')" "0" "$sk X($mode): 그때 실패 분기가 번호 붙은 탐지 출력(\$STATE_DIR/critic-2.txt)도 비운다"
      assert_contains "$(cat "$SCRATCH/no-$sk-$mode.err")" "critic-<번호>.txt)을 비웠다." "$sk X($mode): 그때 비운 «뒤에» 「비웠다」고 보고한다"
      # 문서 슬롯(brief 는 PAYLOAD · spec 은 spec_path)을 같은 Bash 호출에서 대입하지 않은 실패 분기 — STATE_DIR 이 비어
      # 비움을 건너뛰고, 그 사실을 말하며, 비웠다고 말하지 않는다.
      seed_nd="$(seed_critic "nd-$sk-$mode" "$(sdoc "nd-$sk-$mode")")"
      run_fence "nd-$sk-$mode" "$f" "$PR_NOPROF" nodoc
      assert_eq "$(cat "$SCRATCH/nd-$sk-$mode.rc")" "1" "$sk X($mode) 문서 슬롯 없음: 그래도 rc 1 (dispatch 하지 않는다)"
      assert_contains "$(cat "$SCRATCH/nd-$sk-$mode.err")" "critic 출력 파일을 비우지 않았다 — STATE_DIR 도출 실패" \
        "$sk X($mode) 문서 슬롯 없음: 비움을 건너뛰었다고 말한다"
      assert_not_contains "$(cat "$SCRATCH/nd-$sk-$mode.err")" "을 비웠다" "$sk X($mode) 문서 슬롯 없음: 비우지 않은 파일을 비웠다고 말하지 않는다"
      assert_eq "$(cat "$seed_nd" 2>/dev/null)" "$CRITIC_SEED" \
        "$sk X($mode) 문서 슬롯 없음: 건너뛴 분기는 그 문서의 critic.txt 를 건드리지 않는다 (채워 둔 값 그대로)"
    done
  fi
done

# S — intent-sync. 이 펜스는 `$PROFILE` 을 앞 블록(「## 상태」)에서 받으므로 그 값만 env 로 준다.
# Z — 실패 분기의 비움을 직전 출력 모양 셋으로 나눠 돌린다(z_shapes): bash 가 (both) critic.txt + critic-2.txt,
# zsh 가 (only) critic.txt 만 · (none) 아무것도 없음 — zsh 는 맞는 파일이 없는 글롭에서 멈추므로 그 둘은 zsh 에서 잰다.
# zsh 가 없으면 bash 가 셋을 다 돈다. intent-sync 의 링크 모양 둘은 두 셸 모두에서 돈다.
ZSH_BIN="$(command -v zsh 2>/dev/null || true)"
[ -n "$ZSH_BIN" ] || echo "  - Z(zsh): zsh 없음 — zsh 실행 확인을 건너뛴다"
shape_seed() {   # shape_seed <셀> <문서> <only|both|none> → 그 셀의 상태 디렉토리(비면 도출 실패)
  local c; c="$(seed_critic "$1" "$2")"
  [ -n "$c" ] || return 0
  case "$3" in only) rm -f "${c%/*}/critic-2.txt" ;; none) rm -f "$c" "${c%/*}/critic-2.txt" ;; esac
  printf '%s' "${c%/*}"
}
z_check() {   # z_check <라벨> <상태 디렉토리> <모양> <stderr 파일>
  case "$3" in
    none) { [ ! -e "$2/critic.txt" ] && [ ! -e "$2/critic-2.txt" ]; } \
            && ok "$1: 없던 critic 출력을 새로 만들지 않는다" || no "$1: 없던 critic 출력이 생겼다" ;;
    *) assert_eq "$(wc -c < "$2/critic.txt" 2>/dev/null | tr -d ' ')" "0" "$1: critic.txt 를 비운다" ;;
  esac
  [ "$3" = both ] && assert_eq "$(wc -c < "$2/critic-2.txt" 2>/dev/null | tr -d ' ')" "0" "$1: critic-2.txt 도 비운다"
  assert_not_contains "$(cat "$4")" "no matches found" "$1: 글롭이 셸을 멈추지 않는다"
}
z_shapes() {   # z_shapes <bash|zsh> → 그 셸에서 돌 모양. bash 는 (both), zsh 는 (only)·(none). zsh 가 없으면 bash 가 셋 다
  if [ -z "$ZSH_BIN" ]; then echo "only both none"; elif [ "$1" = bash ]; then echo both; else echo "only none"; fi
}
for sk in reviewing-brief spec-review; do
  FENCE="$SCRATCH/$sk.fence.sh"
  for zsh_name in bash zsh; do
    z_sh=bash; [ "$zsh_name" = zsh ] && { [ -n "$ZSH_BIN" ] || continue; z_sh="$ZSH_BIN"; }
    for shape in $(z_shapes "$zsh_name"); do
      cell="z-$sk-$zsh_name-$shape"
      case "$sk" in reviewing-brief) zdoc="$(brief_doc "$cell")" ;; *) zdoc="$DOCS/design-sample.md" ;; esac
      zdir="$(shape_seed "$cell" "$zdoc" "$shape")"
      [ -n "$zdir" ] || { no "$sk Z(${zsh_name}·$shape) 전제: 상태 디렉토리를 도출하지 못했다"; continue; }
      RUN_SHELL="$z_sh"; run_fence "$cell" "$FENCE" "$PR_NOPROF"; RUN_SHELL=bash
      assert_eq "$(cat "$SCRATCH/$cell.rc")" "1" "$sk Z(${zsh_name}·$shape): 프로필이 없는 루트면 rc 1"
      z_check "$sk Z(${zsh_name}·$shape)" "$zdir" "$shape" "$SCRATCH/$cell.err"
      assert_contains "$(cat "$SCRATCH/$cell.err")" "critic-<번호>.txt)을 비웠다." "$sk Z(${zsh_name}·$shape): 비운 뒤 「비웠다」고 보고한다"
    done
  done
done

# W — 두 펜스가 부르는 비움 스크립트(clear_critic_outputs.sh)를 직접 bash 와 zsh 로 돌린다. 펜스는 bash 로 부르지만
# 스크립트 자체도 어느 셸에서든 같게 동작해야 한다(글롭 · 단어 쪼개기를 쓰지 않는다). 모양: only · both · none ·
# planted(공백과 글롭 글자를 심은 이름 · 번호 없는 이름) · unlistable(목록을 못 읽는 폴더) · linked · hardlinked(폴더
# 밖 파일로 가는 링크) · notfile(폴더) · replanted*(지운 뒤 새로 만들기 전에 그 이름에 무엇이 다시 심김).
CLR="$SD/scripts/clear_critic_outputs.sh"
[ -f "$CLR" ] && ok "W 전제: 비움 스크립트가 있다" || no "W 전제: 비움 스크립트가 없다 ($CLR)"
# link_shape_seed <상태 폴더> <밖 파일 접두> <linked|hardlinked> — 폴더 밖 파일로 가는 링크 이름 둘을 심는다.
link_shape_seed() {
  case "$3" in
    linked) printf '%s\n' "$CRITIC_SEED" > "$2.a"; printf '%s\n' "$CRITIC_SEED" > "$2.b"
            ln -s "$2.a" "$1/critic.txt"; ln -s "$2.b" "$1/critic-2.txt" ;;
    hardlinked) printf '%s\n' "$CRITIC_SEED" > "$2.c"; printf '%s\n' "$CRITIC_SEED" > "$2.d"
                ln "$2.c" "$1/critic.txt"; ln "$2.d" "$1/critic-4.txt" ;;
  esac
}
# link_shape_check <라벨> <상태 폴더> <밖 파일 접두> <linked|hardlinked> <stderr 글> — 폴더 밖 파일 내용 그대로 ·
# 심볼릭 링크는 이름으로 알리고 「비웠다」고 하지 않는다 · 하드 링크 이름은 빈 보통 파일로 바꾸고 「비웠다」고 한다.
link_shape_check() {
  local l="$1" d="$2" o="$3" e="$5" hn
  case "$4" in
    linked)
      assert_eq "$(cat "$o.a" 2>/dev/null)" "$CRITIC_SEED" "$l: critic.txt 링크가 가리키는 폴더 밖 파일을 그대로 둔다"
      assert_eq "$(cat "$o.b" 2>/dev/null)" "$CRITIC_SEED" "$l: critic-2.txt 링크가 가리키는 폴더 밖 파일을 그대로 둔다"
      assert_contains "$e" "critic.txt(링크)" "$l: 비우지 않은 critic.txt 링크를 이름으로 알린다"
      assert_contains "$e" "critic-2.txt(링크)" "$l: 비우지 않은 critic-2.txt 링크를 이름으로 알린다"
      assert_not_contains "$e" "을 비웠다" "$l: 링크를 남겼는데 「비웠다」고 말하지 않는다" ;;
    hardlinked)
      assert_eq "$(cat "$o.c" 2>/dev/null)" "$CRITIC_SEED" "$l: critic.txt 와 하드 링크로 이어진 폴더 밖 파일을 그대로 둔다"
      assert_eq "$(cat "$o.d" 2>/dev/null)" "$CRITIC_SEED" "$l: critic-4.txt 와 하드 링크로 이어진 폴더 밖 파일을 그대로 둔다"
      for hn in critic.txt critic-4.txt; do
        { [ -f "$d/$hn" ] && [ ! -L "$d/$hn" ] && [ ! -s "$d/$hn" ]; } \
          && ok "$l: 상태 폴더의 $hn 는 빈 보통 파일로 남는다" || no "$l: 상태 폴더의 $hn 가 빈 보통 파일이 아니다"
      done
      assert_contains "$e" "critic-<번호>.txt)을 비웠다." "$l: 비운 뒤 「비웠다」고 보고한다" ;;
  esac
}
# replanted*: `rm` 대역 — 진짜 rm 을 절대 경로로 부른 뒤 같은 이름에 다시 심는다(지우기와 noclobber 만들기 사이에
# 다른 쓰는 쪽이 끼어든 꼴). 심는 자리는 이 시험의 scratch 안 REPLANT_DIR 의 이름뿐이다 — 그 밖이면 지우기만 한다.
RM_STUB="$SCRATCH/rm-stub"; mkdir -p "$RM_STUB"
{ printf '#!/bin/sh\nSCR=%s\n' "'$SCRATCH'"; cat <<'STUB'
/bin/rm "$@" || exit $?
for t in "$@"; do :; done
[ -n "${REPLANT_DIR:-}" ] || exit 0
case "$REPLANT_DIR" in "$SCR"/*) ;; *) exit 0 ;; esac
case "$t" in "$REPLANT_DIR"/*) ;; *) exit 0 ;; esac
case "${REPLANT_KIND:-}" in
  hard) /bin/ln "$REPLANT_SRC" "$t" ;;
  sym) /bin/ln -s "$REPLANT_SRC" "$t" ;;
esac
exit 0
STUB
} > "$RM_STUB/rm"; chmod +x "$RM_STUB/rm"
for zsh_name in bash zsh; do
  w_sh=bash; [ "$zsh_name" = zsh ] && { [ -n "$ZSH_BIN" ] || continue; w_sh="$ZSH_BIN"; }
  for shape in only both none planted unlistable linked notfile hardlinked replanted replanted-symlink replanted-nonfile; do
    wl="W(${zsh_name}·$shape)"; wdir="$SCRATCH/w-$zsh_name-$shape"; mkdir -p "$wdir"
    wout="$SCRATCH/w-outside-$zsh_name"   # linked · hardlinked · replanted*: 상태 폴더 밖의 파일 — 링크를 거쳐 비우면 안 된다
    w_path="$BASE"; w_rdir=""; w_kind=""; w_src=""
    case "$shape" in
      only) printf '%s\n' "$CRITIC_SEED" > "$wdir/critic.txt" ;;
      both|unlistable) printf '%s\n' "$CRITIC_SEED" > "$wdir/critic.txt"; printf '%s\n' "$CRITIC_SEED" > "$wdir/critic-2.txt" ;;
      planted) printf '%s\n' "$CRITIC_SEED" > "$wdir/critic-6 *.txt"; printf '%s\n' "$CRITIC_SEED" > "$wdir/critic-x.txt" ;;
      linked|hardlinked) link_shape_seed "$wdir" "$wout" "$shape" ;;
      notfile) printf '%s\n' "$CRITIC_SEED" > "$wdir/critic.txt"; mkdir -p "$wdir/critic-3.txt" ;;
      replanted*)
        printf '%s\n' "$CRITIC_SEED" > "$wdir/critic.txt"; printf '%s\n' "$CRITIC_SEED" > "$wdir/critic-2.txt"
        w_path="$RM_STUB:$BASE"; w_rdir="$wdir"
        case "$shape" in
          replanted) w_kind=hard; w_src="$wout.r"; printf '%s\n' "$CRITIC_SEED" > "$w_src" ;;
          replanted-symlink) w_kind=sym; w_src="$wout.s"; printf '%s\n' "$CRITIC_SEED" > "$w_src" ;;
          replanted-nonfile) w_kind=sym; w_src=/dev/null ;;   # 보통 파일이 아닌 것(장치)으로 가는 링크
        esac ;;
    esac
    [ "$shape" = unlistable ] && chmod 333 "$wdir"
    ( cd "$SCRATCH" && env -i PATH="$w_path" HOME="$SCRATCH" REPLANT_DIR="$w_rdir" REPLANT_KIND="$w_kind" REPLANT_SRC="$w_src" \
        "$w_sh" "$CLR" "$wdir" ) \
      > "$SCRATCH/w.out" 2>"$SCRATCH/w-$zsh_name-$shape.err"; w_rc=$?
    werr="$(cat "$SCRATCH/w-$zsh_name-$shape.err")"
    assert_eq "$(grep -c . "$SCRATCH/w.out" || true)" "0" "$wl: stdout 에 아무것도 쓰지 않는다 (펜스의 stdout 은 프로필 슬롯이다)"
    case "$shape" in only|both|none) ;; *) assert_not_contains "$werr" "no matches found" "$wl: 글롭이 셸을 멈추지 않는다" ;; esac   # 나머지 모양은 z_check 가 잰다
    case "$shape" in
      unlistable)
        if ( cd "$wdir" 2>/dev/null && ls >/dev/null 2>&1 ); then
          echo "  - $wl: 이 환경에서는 읽기 권한을 빼도 목록이 읽힌다 — 목록 실패 확인을 건너뛴다"
        else
          assert_eq "$w_rc" "1" "$wl: 목록을 못 읽으면 rc 1"
          assert_contains "$werr" "critic 출력 파일을 비우지 못했다" "$wl: 목록을 못 읽으면 「비우지 못했다」고 보고한다"
          assert_contains "$werr" "목록을 읽지 못함" "$wl: 그 사유(목록을 읽지 못함)를 댄다"
          assert_not_contains "$werr" "을 비웠다" "$wl: 목록을 못 읽었는데 「비웠다」고 말하지 않는다"
        fi
        chmod 755 "$wdir"
        assert_eq "$(wc -c < "$wdir/critic.txt" 2>/dev/null | tr -d ' ')" "0" "$wl: 이름을 아는 critic.txt 는 그래도 비운다" ;;
      planted)
        assert_eq "$w_rc" "0" "$wl: rc 0"
        assert_eq "$(wc -c < "$wdir/critic-6 *.txt" 2>/dev/null | tr -d ' ')" "0" "$wl: 공백 · 글롭 글자가 든 번호 이름을 쪼개지 않고 통째로 비운다"
        assert_eq "$(cat "$wdir/critic-x.txt" 2>/dev/null)" "$CRITIC_SEED" "$wl: 번호 없는 이름(critic-x.txt)은 건드리지 않는다"
        { [ ! -e "$wdir/critic.txt" ] && [ ! -e "$wdir/critic-6" ]; } \
          && ok "$wl: 없던 파일을 새로 만들지 않는다" || no "$wl: 없던 파일이 생겼다" ;;
      linked)
        assert_eq "$w_rc" "1" "$wl: 링크를 비우지 않았으니 rc 1"
        link_shape_check "$wl" "$wdir" "$wout" linked "$werr" ;;
      replanted*)
        # 전제(양의 대조): 대역이 실제로 돌아 그 이름에 다시 심었다 — 아니면 아래 단언이 「다시 심음」을 재지 않는다.
        if [ "$shape" = replanted-nonfile ]; then
          { [ -L "$wdir/critic.txt" ] && [ -L "$wdir/critic-2.txt" ]; } \
            && ok "$wl 전제: rm 대역이 두 이름에 링크를 다시 심었다" || no "$wl 전제: rm 대역이 다시 심지 않았다 — 「다시 심음」을 재지 못한다"
        else
          { [ "$wdir/critic.txt" -ef "$w_src" ] && [ "$wdir/critic-2.txt" -ef "$w_src" ]; } \
            && ok "$wl 전제: rm 대역이 두 이름을 폴더 밖 파일로 다시 이었다" || no "$wl 전제: rm 대역이 다시 심지 않았다 — 「다시 심음」을 재지 못한다"
          assert_eq "$(cat "$w_src" 2>/dev/null)" "$CRITIC_SEED" "$wl: 다시 심긴 이름이 가리키는 폴더 밖 파일을 그대로 둔다"
        fi
        assert_eq "$w_rc" "1" "$wl: 다시 심긴 이름을 비우지 못했으니 rc 1"
        assert_contains "$werr" "critic 출력 파일을 비우지 못했다:" "$wl: 「비우지 못했다」 목록을 낸다"
        assert_contains "$werr" " $wdir/critic.txt" "$wl: 그 목록에 critic.txt 를 이름으로 댄다"
        assert_contains "$werr" " $wdir/critic-2.txt" "$wl: 그 목록에 critic-2.txt 를 이름으로 댄다"
        assert_not_contains "$werr" "을 비웠다" "$wl: 다시 심긴 이름을 남겼는데 「비웠다」고 말하지 않는다" ;;
      notfile)
        assert_eq "$w_rc" "1" "$wl: 파일이 아닌 항목을 남겼으니 rc 1"
        assert_eq "$(wc -c < "$wdir/critic.txt" 2>/dev/null | tr -d ' ')" "0" "$wl: 보통 파일 critic.txt 는 비운다"
        [ -d "$wdir/critic-3.txt" ] && ok "$wl: 폴더인 critic-3.txt 는 건드리지 않는다" || no "$wl: 폴더인 critic-3.txt 가 사라지거나 바뀌었다"
        assert_contains "$werr" "critic-3.txt(파일이 아님)" "$wl: 건너뛴 항목을 이름으로 알린다" ;;
      hardlinked)
        assert_eq "$w_rc" "0" "$wl: 하드 링크 이름도 빈 파일로 바꿔 비우니 rc 0"
        link_shape_check "$wl" "$wdir" "$wout" hardlinked "$werr" ;;
      *)
        assert_eq "$w_rc" "0" "$wl: rc 0"
        z_check "$wl" "$wdir" "$shape" "$SCRATCH/w-$zsh_name-$shape.err"
        assert_contains "$werr" "critic-<번호>.txt)을 비웠다." "$wl: 비운 뒤 「비웠다」고 보고한다" ;;
    esac
  done
done
# W — 비움 스크립트가 없는 플러그인 루트: 펜스는 그래도 rc 1 이고, 스크립트가 돌지 않았다고 말하며, 비웠다고 말하지 않는다.
PR_NOCLR="$SCRATCH/pr-noclr"; mkdir -p "$PR_NOCLR/references" "$PR_NOCLR/scripts"
for f in "$SD/scripts"/*; do
  [ "${f##*/}" = clear_critic_outputs.sh ] || ln -s "$f" "$PR_NOCLR/scripts/${f##*/}"
done
for sk in reviewing-brief spec-review; do
  cell="wn-$sk"
  case "$sk" in reviewing-brief) wndoc="$(brief_doc "$cell")" ;; *) wndoc="$DOCS/design-sample.md" ;; esac
  wndir="$(shape_seed "$cell" "$wndoc" both)"
  [ -n "$wndir" ] || { no "$sk W(스크립트 없음) 전제: 상태 디렉토리를 도출하지 못했다"; continue; }
  run_fence "$cell" "$SCRATCH/$sk.fence.sh" "$PR_NOCLR"
  assert_eq "$(cat "$SCRATCH/$cell.rc")" "1" "$sk W(스크립트 없음): rc 1 (dispatch 하지 않는다)"
  assert_contains "$(cat "$SCRATCH/$cell.err")" "비우는 스크립트가 돌지 않았다" "$sk W(스크립트 없음): 비우는 스크립트가 돌지 않았다고 말한다"
  assert_not_contains "$(cat "$SCRATCH/$cell.err")" "을 비웠다" "$sk W(스크립트 없음): 비우지 않은 파일을 비웠다고 말하지 않는다"
done

FR_FENCE="$SCRATCH/intent-sync.fence.sh"; cut_marked "$SD/skills/intent-sync/SKILL.md" > "$FR_FENCE"
n_fr="$(grep -c . "$FR_FENCE" || true)"
if [ "${n_fr:-0}" -ge 4 ] && bash -n "$FR_FENCE" 2>/dev/null; then
  ok "intent-sync S: profile-content 마커 펜스 ${n_fr}줄 · bash -n 통과"
else
  no "intent-sync S: profile-content 마커 펜스가 없거나 깨졌다 (${n_fr:-0}줄)"
fi
SEED_PROF="$SD/references/docreview-profiles/seed.md"
( cd "$SCRATCH" && env -i PATH="$BASE" HOME="$SCRATCH" PROFILE="$SEED_PROF" bash "$FR_FENCE" ) \
  > "$SCRATCH/fr.out" 2>"$SCRATCH/fr.err"; fr_rc=$?
assert_eq "$fr_rc" "0" "intent-sync S: 펜스 rc 0"
assert_eq "$(cat "$SCRATCH/fr.out")" "$(expect_stripped "$SEED_PROF")" "intent-sync S: stdout 이 seed 프로필에서 must_catch 줄만 뺀 것과 같다"
assert_eq "$(grep -c '^must_catch:' "$SCRATCH/fr.out" || true)" "0" "intent-sync S: 펜스 출력에 must_catch 줄이 없다"
assert_eq "$(grep -c '^must_catch:' "$SEED_PROF" || true)" "1" "intent-sync S 전제: seed 프로필에는 must_catch 줄이 있다"
# Z — intent-sync 실패 분기(프로필 없음)의 비움도 두 셸이 나눠 모양 다섯을 덮는다(z_shapes 참고 — 링크 둘은 W 와 같은 기대).
# 펜스는 플러그인 루트(CLAUDE_PLUGIN_ROOT)의 비움 스크립트를 부른다. `fr_run <셀> <셸> <상태 폴더> <루트|"">`.
fr_run() {
  local rootvar=(CLAUDE_PLUGIN_ROOT="$4"); [ -n "$4" ] || rootvar=()
  ( cd "$SCRATCH" && env -i PATH="$BASE" HOME="$SCRATCH" PROFILE="$SCRATCH/no-such-profile.md" STATE_DIR="$3" \
      ${rootvar[@]+"${rootvar[@]}"} "$2" "$FR_FENCE" ) > "$SCRATCH/$1.out" 2>"$SCRATCH/$1.err"
  echo $? > "$SCRATCH/$1.rc"
}
for zsh_name in bash zsh; do
  z_sh=bash; [ "$zsh_name" = zsh ] && { [ -n "$ZSH_BIN" ] || continue; z_sh="$ZSH_BIN"; }
  for shape in $(z_shapes "$zsh_name") linked hardlinked; do
    zl="intent-sync Z(${zsh_name}·$shape)"; cell="frz-$zsh_name-$shape"
    zdir="$SCRATCH/$cell/state"; mkdir -p "$zdir"; zout="$SCRATCH/frz-outside-$zsh_name"
    case "$shape" in
      linked|hardlinked) link_shape_seed "$zdir" "$zout" "$shape" ;;
      *) [ "$shape" = none ] || printf '%s\n' "$CRITIC_SEED" > "$zdir/critic.txt"
         [ "$shape" = both ] && printf '%s\n' "$CRITIC_SEED" > "$zdir/critic-2.txt" ;;
    esac
    fr_run "$cell" "$z_sh" "$zdir" "$SD"
    zerr="$(cat "$SCRATCH/$cell.err")"
    assert_eq "$(cat "$SCRATCH/$cell.rc")" "1" "$zl: 프로필이 없으면 rc 1"
    assert_eq "$(grep -c . "$SCRATCH/$cell.out" || true)" "0" "$zl: stdout 에 아무것도 쓰지 않는다 (펜스의 stdout 은 프로필 슬롯이다)"
    case "$shape" in
      linked|hardlinked)
        assert_not_contains "$zerr" "no matches found" "$zl: 글롭이 셸을 멈추지 않는다"
        link_shape_check "$zl" "$zdir" "$zout" "$shape" "$zerr" ;;
      *)
        z_check "$zl" "$zdir" "$shape" "$SCRATCH/$cell.err"
        assert_contains "$zerr" "critic-<번호>.txt)을 비웠다." "$zl: 비운 뒤 「비웠다」고 보고한다" ;;
    esac
  done
done
# 비움 스크립트가 없는 루트 · 루트를 모름 · 상태 폴더 없음(빈 값 · 폴더 아닌 경로) — 그래도 rc 1, 비우지 않았다고
# 말하고 「비웠다」고 하지 않는다. 경로를 추측하지 않는다. 상태 폴더 없음의 문구는 reviewing-brief · spec-review 와 같은 꼴이다.
for case_name in noclr noroot nostate nodir; do
  cell="frw-$case_name"; zdir="$SCRATCH/$cell/state"; mkdir -p "$zdir"
  printf '%s\n' "$CRITIC_SEED" > "$zdir/critic.txt"; printf '%s\n' "$CRITIC_SEED" > "$zdir/critic-2.txt"
  case "$case_name" in
    noclr) fr_run "$cell" bash "$zdir" "$PR_NOCLR"; want="비우는 스크립트가 돌지 않았다"; zl="intent-sync W(스크립트 없음)" ;;
    noroot) fr_run "$cell" bash "$zdir" ""; want="critic 출력 파일을 비우지 않았다"; zl="intent-sync W(루트 모름)" ;;
    nostate) fr_run "$cell" bash "" "$SD"; want="critic 출력 파일을 비우지 않았다 — STATE_DIR 도출 실패"; zl="intent-sync W(상태 폴더 빈 값)" ;;
    nodir) fr_run "$cell" bash "$zdir/critic.txt" "$SD"; want="critic 출력 파일을 비우지 않았다 — STATE_DIR 도출 실패"; zl="intent-sync W(상태 폴더가 파일)" ;;
  esac
  zerr="$(cat "$SCRATCH/$cell.err")"
  assert_eq "$(cat "$SCRATCH/$cell.rc")" "1" "$zl: rc 1 (dispatch 하지 않는다)"
  assert_eq "$(grep -c . "$SCRATCH/$cell.out" || true)" "0" "$zl: stdout 에 아무것도 쓰지 않는다"
  assert_contains "$zerr" "$want" "$zl: 비우지 않았다고 말한다 («${want}»)"
  assert_not_contains "$zerr" "을 비웠다" "$zl: 비우지 않은 파일을 비웠다고 말하지 않는다"
  assert_eq "$(cat "$zdir/critic.txt" 2>/dev/null)" "$CRITIC_SEED" "$zl: critic.txt 를 건드리지 않는다 (채워 둔 값 그대로)"
done
# 부재 · 존재 락 — 펜스 본문(주석 줄을 뺀 것)에 제자리 자르기 `: > "$STATE_DIR/` 와 자체 번호 글롭이 없고, 공유 비움
# 스크립트를 `$STATE_DIR` 로 부르는 줄이 있다. echo 문구가 스크립트 이름을 말해도 호출 꼴은 만족시키지 못한다.
FR_BODY="$(grep -v '^[[:space:]]*#' "$FR_FENCE")"
assert_not_contains "$FR_BODY" ': > "$STATE_DIR/' "intent-sync 부재: 펜스 본문이 critic 출력을 제자리에서 자르지 않는다 (: > \"\$STATE_DIR/…\")"
assert_not_contains "$FR_BODY" 'critic-[0-9]*.txt' "intent-sync 부재: 펜스 본문이 번호 붙은 critic 이름을 스스로 맞추지 않는다"
assert_grep "$FR_BODY" 'bash "[^"]*/scripts/clear_critic_outputs\.sh" "\$STATE_DIR"' \
  "intent-sync 존재: 펜스 본문이 공유 비움 스크립트(scripts/clear_critic_outputs.sh)를 \$STATE_DIR 로 부른다"

# brief 는 실패를 degrade 원장에 남긴다(Step B 로 가는 채널). 원장이 못 쓰이면 두 번째 채널.
# 원장 = 그 셀의 상태 파일, 두 번째 채널 = 그 셀의 원장 자리(.docreview/<키>) 안.
st_b="$(brief_doc no-reviewing-brief-plain)"; st_b="${st_b%.md}.state.md"
fb_b="$(dirname "$seed_no_plain_b")/brief-degrade-fallback.txt"
if grep -qF '프로필 내용 판독 불가' "$st_b" 2>/dev/null || grep -qF '프로필 내용 판독 불가' "$fb_b" 2>/dev/null; then
  ok "reviewing-brief X: 프로필 판독 실패가 degrade 원장(또는 두 번째 채널)에 남는다"
else
  no "reviewing-brief X: 프로필 판독 실패가 degrade 원장에도 두 번째 채널에도 없다 — Step B 가 사유를 모른다"
fi
st_ok="$(brief_doc ok-reviewing-brief-plain)"; st_ok="${st_ok%.md}.state.md"
fb_ok="$(dirname "$seed_ok_plain_b")/brief-degrade-fallback.txt"
{ [ -f "$st_ok" ] && [ -n "$seed_ok_plain_b" ]; } && ok "reviewing-brief X(양의 짝) 전제: 성공 셀의 상태 파일 · 원장 자리가 있다" || no "reviewing-brief X(양의 짝) 전제: 성공 셀의 상태 파일 · 원장 자리를 못 찾았다"
{ grep -qF '프로필 내용 판독 불가' "$st_ok" 2>/dev/null || grep -qF '프로필 내용 판독 불가' "$fb_ok" 2>/dev/null; } \
  && no "reviewing-brief X(양의 짝): 성공 셀에도 판독 불가 기록이 있다 — 위 기록 판정이 무엇이든 참이 된다" \
  || ok "reviewing-brief X(양의 짝): 성공 셀에는 판독 불가 기록이 없다"

finish

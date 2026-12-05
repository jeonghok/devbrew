#!/usr/bin/env bash
# guards: plugins/spec-distill/scripts/conductor_toc.py plugins/spec-distill/references/*.md plugins/spec-distill/skills/*/references/*.md shared/tests/test_skill_reference_pointers.sh shared/tests/test_ask_recommendation.sh plugins/spec-distill/tests/test_repo_literals.sh plugins/spec-distill/tests/test_plain_gate_templates.sh
#
# 지휘 차례가 이름 붙이는 파일(차례 · 걸음 지시서 · 끝 절의 손 절차)마다 네 락의 대상 목록에 들어 있다 — 새 지시서가
# 질문 자리 · 쉬운 말 · 레포 전용 값 · 가리킴 락 어디서도 조용히 빠지지 않게 한다(AC7).
# Run (리포 루트에서): bash shared/tests/test_conducting_lock_targets.sh
set -u
# 차례 파서는 플러그인 루트를 링크를 푼 경로로 낸다 — 앞머리를 떼려면 ROOT 도 같은 방식(pwd -P)으로 푼다
# 사본을 보는 루트는 인자 `--copy-root <폴더>` 로만 받는다 — 환경 변수는 읽지 않는다(밖에서 물려받으면 이 레포를 못 본다)
COPY_ROOT=""; EMIT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --emit-scanned) EMIT=1 ;;
    --copy-root) shift; COPY_ROOT="${1:-}"; [ -n "$COPY_ROOT" ] || { echo "--copy-root 에 폴더가 없다" >&2; exit 2; } ;;
    *) echo "모르는 인자: $1" >&2; exit 2 ;;
  esac
  shift
done
ROOT="$(cd "${COPY_ROOT:-$(dirname "$0")/../..}" && pwd -P)" || { echo "루트 폴더를 열 수 없다" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
TOC_PY="$ROOT/plugins/spec-distill/scripts/conductor_toc.py"
if [ ! -f "$TOC_PY" ]; then echo "conductor_toc.py 가 없다" >&2; exit 1; fi
F="$(python3 -I "$TOC_PY" files --plugin-root "$ROOT/plugins/spec-distill" --kind all | sed "s#^$ROOT/##")"
LOCKS="plugins/spec-distill/tests/test_plain_gate_templates.sh:emit shared/tests/test_ask_recommendation.sh:emit plugins/spec-distill/tests/test_repo_literals.sh:emit shared/tests/test_skill_reference_pointers.sh:guards"
if [ "$EMIT" = 1 ]; then  # test_guards_coverage_bidirectional.sh 가 읽는다 — 이 락이 읽는 경로
  printf '%s\n' "$F" "${TOC_PY#"$ROOT"/}"  # 차례 파서도 이 락이 읽는다
  for entry in $LOCKS; do printf '%s\n' "${entry%%:*}"; done
  exit 0
fi
. "$(cd "$(dirname "$0")" && pwd)/assert.sh"
if [ -z "$F" ]; then no "차례가 이름 붙인 파일이 하나도 없다 — 아래 단언이 공허하다"; finish; exit $?; fi
NF="$(printf '%s\n' "$F" | grep -c .)"
ok "차례가 이름 붙인 파일 ${NF}개를 읽었다"
# 개수 하한 — 차례 · 걸음 일곱 · 끊고 잇기 · team · 머지 준비 틀 · 손 절차. 줄어들면 차례가 파일을 조용히 잃은 것이다
FLOOR=12
[ "$NF" -ge "$FLOOR" ] && ok "개수 하한: 차례가 이름 붙인 파일이 ${FLOOR}개 이상이다" || no "개수 하한: 차례가 이름 붙인 파일이 ${NF}개뿐이다 — 하한 ${FLOOR}개보다 적다"
printf '%s\n' "$F" | grep -qxF 'plugins/spec-distill/skills/epic-conductor/references/merge-prep.md' && ok "차례가 머지 준비 틀 merge-prep.md 를 이름 붙인다" || no "차례가 머지 준비 틀 merge-prep.md 를 이름 붙이지 않는다"

# 락마다 대상 목록(레포 상대경로 한 줄씩)
emit() { ( cd "$ROOT" && bash "$1" --emit-scanned ); }
guards_list() {  # 락 머리의 `# guards:` 글롭을 git ls-files 로 푼 것
  local globs; globs="$(grep -m1 '^# guards:' "$ROOT/$1" | sed 's/^# guards: *//')"
  # shellcheck disable=SC2086
  ( cd "$ROOT" && set -f && git ls-files -- $globs )
}
check() {  # check <대상 목록 재료 함수 접두> — 락마다 F 가 모두 들어 있는지
  local entry lock how list f
  for entry in $LOCKS; do
    lock="${entry%%:*}"; how="${entry##*:}"
    if [ "$how" = emit ]; then list="$(emit "$lock")"; else list="$(guards_list "$lock")"; fi
    [ -n "$list" ] || { no "$lock 의 대상 목록을 얻지 못했다"; continue; }
    for f in $F; do
      if printf '%s\n' "$list" | grep -qxF -- "$f"; then ok "$f 가 $lock 의 대상에 있다"; else no "$f 이 $lock 의 대상에 없다"; fi
    done
  done
}
check

# 변이 대조 — 사본을 한 번 짓고, 락마다 그 사본의 복사에서 락의 대상 목록에서 한 파일을 뺀다.
# 변이 전 사본은 「대상에 없다」 0줄이고, 변이한 락마다 그 락 이름을 가진 줄이 정확히 하나다. 사본(--copy-root)은 자기 안에서 다시 변이하지 않는다.
if [ -z "$COPY_ROOT" ]; then
  MT="$(mktemp -d "${TMPDIR:-/tmp}/lock-targets.XXXXXX")" || { no "mktemp 실패"; finish; exit $?; }
  [ -n "$MT" ] && [ -d "$MT" ] || { no "임시 디렉토리가 없다"; finish; exit 1; }
  trap 'rm -rf "$MT"' EXIT
  mkdir -p "$MT/base"
  ( cd "$ROOT" && git ls-files -z | while IFS= read -r -d '' p; do [ -L "$p" ] && continue; mkdir -p "$MT/base/$(dirname "$p")"; cp "$p" "$MT/base/$p"; done )
  (cd "$MT/base" && git init -q . >/dev/null 2>&1 && git add -A >/dev/null 2>&1)
  _SELF="$(cd "$(dirname "$0")" && pwd)/test_conducting_lock_targets.sh"
  missing() { printf '%s\n' "$1" | grep -c '대상에 없다' || true; }
  run_on() { bash "$_SELF" --copy-root "$1" 2>&1 || true; }
  mutate_file() {  # mutate_file <파일> <옛 글자> <새 글자> — 옛 글자가 없으면 실패(닿지 않은 변이를 통과로 읽지 않는다)
    python3 -I -c 'import sys
p, old, new = sys.argv[1:4]
s = open(p, encoding="utf-8").read()
if old not in s: sys.exit(3)
open(p, "w", encoding="utf-8").write(s.replace(old, new))' "$@"
  }
  BEFORE="$(run_on "$MT/base")"
  assert_eq "$(missing "$BEFORE")" "0" "변이 대조의 짝: 변이 전 사본에서는 「대상에 없다」 줄이 없다(임시 폴더 경로에 링크가 끼어도)"
  assert_not_contains "$BEFORE" "보다 적다" "변이 대조의 짝: 변이 전 사본에서는 개수 하한이 붉지 않다"
  # 락 하나의 변이 — 그 락의 목록에서 한 파일을 뺀다. 닿지 않으면 그 사실이 RED 다.
  # guards 락은 `*` 가 `/` 를 넘는 git 경로 꼴이라 skills 글롭만 빼면 references 글롭이 같은 파일을 덮는다 — 두 글롭을 함께 좁혀야 빠진다
  mutate_lock() {  # mutate_lock <락> <빠지는 파일> <사본 안 고칠 파일> <옛 글자> <새 글자>
    local lock="$1" gone="$2" target="$3" old="$4" new="$5" d
    d="$MT/m-$(printf '%s' "$lock" | tr '/.' '__')"
    cp -R "$MT/base" "$d" || { no "$lock 변이: 사본 복사 실패"; return; }
    mutate_file "$d/$target" "$old" "$new" || { no "$lock 변이: 옛 글자가 닿지 않았다(변이가 아무것도 바꾸지 못했다)"; return; }
    OUT="$(run_on "$d")"
    assert_eq "$(missing "$OUT")" "1" "변이 대조($lock): 목록에서 ${gone##*/} 를 빼면 「대상에 없다」 줄이 정확히 하나"
    assert_contains "$OUT" "$gone 이 $lock 의 대상에 없다" "변이 대조($lock): 그 줄이 이 락 이름을 가진다"
  }
  SDR=plugins/spec-distill/references
  S4=" $SDR/conducting-step-4.md"
  mutate_lock plugins/spec-distill/tests/test_plain_gate_templates.sh "$SDR/conducting-step-4.md" plugins/spec-distill/tests/test_plain_gate_templates.sh "$S4" ""
  mutate_lock plugins/spec-distill/tests/test_repo_literals.sh "$SDR/conducting-step-4.md" plugins/spec-distill/tests/test_repo_literals.sh " references/conducting-step-4.md" ""
  mutate_lock shared/tests/test_ask_recommendation.sh "$SDR/conducting-step-4.md" shared/tests/test_ask_recommendation.sh "| grep -v '/tests/' |" "| grep -v '/tests/' | grep -vF conducting-step-4.md |"
  mutate_lock shared/tests/test_skill_reference_pointers.sh plugins/spec-distill/skills/epic-conductor/references/merge-prep.md shared/tests/test_skill_reference_pointers.sh "plugins/*/skills/*/references/*.md plugins/*/references/*.md" "plugins/*/references/conducting*.md"
  # 개수 하한이 무는지 — 차례에서 머지 준비 틀 줄을 빼면 12개 아래로 내려가 하한이 붉다
  d="$MT/m-floor"
  cp -R "$MT/base" "$d" || no "개수 하한 변이: 사본 복사 실패"
  python3 -I -c 'import sys
p = sys.argv[1]
ls = open(p, encoding="utf-8").read().split("\n")
k = [l for l in ls if "skills/epic-conductor/references/merge-prep.md" not in l]
if len(k) == len(ls): sys.exit(3)
open(p, "w", encoding="utf-8").write("\n".join(k))' "$d/$SDR/conducting.md" || no "개수 하한 변이: 차례의 머지 준비 줄이 닿지 않았다"
  OUT="$(run_on "$d")"
  assert_contains "$OUT" "하한 ${FLOOR}개보다 적다" "변이 대조(개수 하한): 차례에서 줄 하나를 빼면 하한이 붉다"

  # 밖의 변수 — 사본 루트는 환경 변수로 바뀌지 않는다(짝: --copy-root 에 없는 폴더를 주면 멈춘다)
  _PLAIN="$(bash "$_SELF" --emit-scanned 2>&1)"
  _ENVED="$(LOCK_TARGETS_ROOT=/nonexistent bash "$_SELF" --emit-scanned 2>&1; echo "rc=$?")"
  assert_eq "$_ENVED" "$(printf '%s\nrc=0' "$_PLAIN")" "밖의 변수: LOCK_TARGETS_ROOT 를 /nonexistent 로 줘도 이 레포를 본다"
  bash "$_SELF" --copy-root /nonexistent --emit-scanned >/dev/null 2>&1 && no "밖의 변수의 짝: --copy-root 에 없는 폴더를 줘도 통과했다" || ok "밖의 변수의 짝: --copy-root 에 없는 폴더를 주면 멈춘다"
fi
finish

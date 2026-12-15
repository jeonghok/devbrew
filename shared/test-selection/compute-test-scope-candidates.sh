#!/usr/bin/env bash
# compute-test-scope-candidates.sh — 차등 테스트 후보의 바닥(R17). 오케스트레이터는 여기에 더하기만 한다.
#
#   compute-test-scope-candidates.sh                          변경 = 기준선(merge_base) 대비 작업트리 + 무시되지 않는 untracked
#   compute-test-scope-candidates.sh --topic <boundary> <tree>  변경 = <boundary>..<tree> (토픽 스코프)
#   compute-test-scope-candidates.sh --emit-guards            `# guards:` 선언이 변경에 걸린 테스트만
#   compute-test-scope-candidates.sh --total [--tree <tree>]  테스트 파일 수 (계획 줄의 분모)
#
# 끝 쪽 = 토픽 트리, 또는 작업 트리(디스크에 있는 파일 — 스테이지 안 한 삭제 · 부분 체크아웃으로 빠진 파일은 없다).
# 끝 쪽에 없는 파일은 어느 갈래로도 후보가 아니다. 작업 트리에서 위 폴더(링크면 그 대상)에 들어가지 못해 있는지
# 확인하지 못한 후보, 읽지 못한 tests/ 아래 .sh(`# guards:` 를 확인하지 못했다)는 exit 4 다.
# 이름은 git 에서 NUL 로 끊어 받는다(-z) — 큰따옴표 · 역슬래시 · 비ASCII 가 든 이름도 디스크의 이름 그대로다.
# 이름에 줄바꿈이 든 후보는 한 줄에 한 경로로 낼 수 없어 exit 4 다.
# 후보 = 끝 쪽에 있는 바뀐 테스트 파일 ∪ 바뀐 소스와 이름이 맞는 테스트(test_<b>.py · <b>_test.py · <b>.test|spec.[jt]sx?)
#        ∪ 머리 30줄의 `# guards: <글롭>...` 이 바뀐 파일에 걸리는 tests/ 아래 .sh
#        ∪ 바뀐 지원 파일(tests · test 폴더 아래 이름이 테스트 꼴이 아닌 파일)의 길 위 폴더에 바로 든 테스트 꼴 파일.
# 테스트 꼴 이름: 마지막 성분이 `test_` 로 시작하거나 `_test.<확장자>` · `.test.<확장자>` · `.spec.<확장자>` 로 끝난다.
# 출력: 리포 상대 경로 한 줄에 하나, 정렬·중복 제거. 빈 출력은 「후보가 없다」이다.
# Exit: 0 = 성공 · 1 = git 리포 아님 · 4 = 범위나 분모를 확정하지 못했다(빈 결과가 아니다 — R17).
set -u

die4() { echo "compute-test-scope-candidates: $*" >&2; exit 4; }

git rev-parse --git-dir >/dev/null 2>&1 || { echo "compute-test-scope-candidates: not a git repository" >&2; exit 1; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# 하위 디렉토리에서 불려도 같은 답이 나오게 한다 — git diff 는 루트 상대, ls-files 는 cwd 상대다.
top=$(git rev-parse --show-toplevel 2>/dev/null) && [ -n "$top" ] && cd -- "$top" || die4 "작업트리 루트를 알 수 없다"
TESTRE='(test|spec)\.[jt]sx?$|_test\.py$|(^|/)test_[^/]*\.py$|\.test\.|\.spec\.|(^|/)tests?/'
GIT=(git -c core.quotePath=false)
# names_z <git 하위 명령> [인자...] — git 이 NUL 로 끊어 낸 이름을 한 줄에 하나로 바꾼다. 이름 속 줄바꿈은 \001 로 남긴다.
# 명령 치환 안에서만 부른다(pipefail 이 그 안에만 걸린다) — git 이 실패하면 0 이 아닌 값이다.
NL=$'\001'
names_z() { set -o pipefail; local sub=$1; shift; "${GIT[@]}" "$sub" -z "$@" | LC_ALL=C tr '\n\000' '\001\n'; }

if [ "${1:-}" = "--total" ]; then
  if [ "$#" -eq 1 ]; then
    # 분자(후보)가 untracked 를 포함하므로 분모도 포함한다 — 후보 ⊂ 분모.
    names=$(names_z ls-files) || die4 "ls-files 실패 — 분모를 셀 수 없다"
    others=$(names_z ls-files --others --exclude-standard) || die4 "ls-files --others 실패 — 분모를 셀 수 없다"
    names=$(set -o pipefail; printf '%s\n%s\n' "$names" "$others" | sed '/^$/d' | sort -u) || die4 "분모 목록을 정리하지 못했다"
  elif [ "$#" -eq 3 ] && [ "$2" = "--tree" ] && [ -n "$3" ]; then
    "${GIT[@]}" rev-parse --verify --quiet "$3^{tree}" >/dev/null 2>&1 || die4 "--tree 값을 트리로 풀 수 없다('$3')"
    names=$(names_z ls-tree -r --full-tree --name-only "$3") || die4 "ls-tree 실패 (--tree $3) — 분모를 셀 수 없다"
  else
    die4 "인자 모양이 '--total' 또는 '--total --tree <tree>' 가 아니다(받은 것: $*)"
  fi
  printf '%s\n' "$names" | grep -cE "$TESTRE" || true
  exit 0
fi

mode=worktree; emit_guards=0
case "${1:-}" in
  "") ;;
  --emit-guards) [ "$#" -eq 1 ] || die4 "--emit-guards 는 인자를 받지 않는다"; emit_guards=1 ;;
  --topic)
    [ "$#" -eq 3 ] || die4 "usage: --topic <boundary> <tree>"
    mode=topic; boundary=$2; tree=$3
    "${GIT[@]}" rev-parse --verify --quiet "$boundary^{commit}" >/dev/null 2>&1 || die4 "경계를 커밋으로 풀 수 없다('$boundary')"
    "${GIT[@]}" rev-parse --verify --quiet "$tree^{tree}" >/dev/null 2>&1 || die4 "트리로 풀 수 없다('$tree')"
    ;;
  *) die4 "알 수 없는 인자: $1" ;;
esac

if [ "$mode" = worktree ]; then
  rb=$("$SCRIPT_DIR/resolve-baseline.sh" 2>/dev/null) || die4 "resolve-baseline.sh 를 실행하지 못했다"
  degraded=$(printf '%s\n' "$rb" | awk '$1 == "degraded:" { print $2 }')
  mb=$(printf '%s\n' "$rb" | awk '$1 == "merge_base:" { print $2 }')
  why=$(printf '%s\n' "$rb" | awk '$1 == "degraded_reason:" { print $2 }')
  [ "$why" = no-default-branch ] \
    && echo "compute-test-scope-candidates: 기본 브랜치를 찾지 못했다 — origin/HEAD 가 없거나 가리키는 브랜치가 없다. git remote set-head origin --auto 로 고친다" >&2
  [ "$degraded" = no ] && [ -n "$mb" ] && [ "$mb" != "-" ] \
    || die4 "기준선 미확정(degraded='${degraded:-?}' 사유='${why:-?}' merge_base='${mb:-?}') — 범위를 확정하지 못했다"
  changed=$(names_z diff --name-only "$mb") || die4 "git diff 실패 ($mb..작업트리)"
  untracked=$(names_z ls-files --others --exclude-standard) || die4 "ls-files --others 실패"
  # ls-files 는 디스크에 없는 파일(스테이지 안 한 삭제 · skip-worktree)도 싣는다 — 끝 쪽에 있는지는 마지막에
  # 후보마다 디스크에서 본다(on_disk). git 의 삭제 목록은 읽지 못한 파일도 지운 것으로 싣기 때문에 쓰지 않는다.
  tracked=$(names_z ls-files) || die4 "ls-files 실패"
  changed=$(printf '%s\n%s\n' "$changed" "$untracked")
  universe=$(printf '%s\n%s\n' "$tracked" "$untracked")
  read_head() { head -30 -- "$1"; }
else
  changed=$(names_z diff --name-only "$boundary" "$tree") || die4 "git diff 실패 ($boundary..$tree)"
  universe=$(names_z ls-tree -r --full-tree --name-only "$tree") || die4 "ls-tree 실패 ($tree)"
  read_head() { "${GIT[@]}" show "$tree:$1" 2>/dev/null | head -30; }
fi
changed=$(set -o pipefail; printf '%s\n' "$changed" | sed '/^$/d' | sort -u) || die4 "바뀐 파일 목록을 정리하지 못했다"
universe=$(set -o pipefail; printf '%s\n' "$universe" | sed '/^$/d' | sort -u) || die4 "끝 쪽 파일 목록을 정리하지 못했다"

# 이름 일치 — 바뀐 소스의 이름으로 찾을 테스트 파일 이름 목록을 만들고 universe 를 한 번 훑는다.
wanted=$(printf '%s\n' "$changed" | grep -vE "$TESTRE" | awk '
  { n = split($0, p, "/"); f = p[n] }
  f ~ /\.py$/ { b = f; sub(/\.py$/, "", b); print "test_" b ".py"; print b "_test.py"; next }
  f ~ /\.(ts|tsx|js|jsx)$/ { b = f; sub(/\.[^.]*$/, "", b)
    split("test spec", k, " "); split("ts tsx js jsx", e, " ")
    for (i = 1; i <= 2; i++) for (j = 1; j <= 4; j++) print b "." k[i] "." e[j] }')
mapped=""
if [ -n "$wanted" ]; then
  mapped=$(printf '%s\n' "$universe" | awk 'NR == FNR { w[$0] = 1; next } { n = split($0, p, "/"); if (p[n] in w) print }' \
    <(printf '%s\n' "$wanted") -)
fi
# 바뀐 테스트 가운데 끝 쪽에 있는 것만 — 지운 테스트는 돌릴 것이 없다(이슈 #460).
present_changed=$(printf '%s\n' "$changed" | awk 'NR == FNR { have[$0] = 1; next } $0 in have' <(printf '%s\n' "$universe") -) \
  || die4 "바뀐 파일을 끝 쪽 파일 목록으로 거르지 못했다"
# 정규식은 ENVIRON 으로 넘긴다 — awk -v 는 역슬래시를 풀어 \. 를 아무 글자로 만든다.
changed_tests=$(printf '%s\n' "$present_changed" | TESTRE="$TESTRE" awk '$0 ~ ENVIRON["TESTRE"]') \
  || die4 "바뀐 테스트 파일을 고르지 못했다"

# 지원 파일 — 경로에 tests · test 폴더가 있고 이름이 테스트 꼴이 아닌 바뀐 파일. 그 파일이 든 폴더부터 가장 가까운
# tests · test 폴더까지(둘 다 포함) 길 위 폴더들에 바로 든 테스트 꼴 파일을 더한다 — 하위 폴더로 내려가지 않는다.
# 길 위 폴더 가운데 경로 성분(레포 루트부터 그 폴더까지)에 spike · fixtures 와 같은 것이 있는 폴더는 넓히지 않는다
# (성분 전체가 맞을 때만 — spikes · my-fixtures 는 넓힌다).
# 맡는 러너가 있는지는 배정(run-test-selection.sh assign)이 가른다.
IS_TEST_AWK='function is_test(b) { return b ~ /^test_/ || b ~ /_test\.[A-Za-z0-9]+$/ || b ~ /\.(test|spec)\.[A-Za-z0-9]+$/ }'
support_dirs=$(printf '%s\n' "$changed" | awk "$IS_TEST_AWK"'
  { n = split($0, p, "/"); if (n < 2 || is_test(p[n])) next
    k = 0; for (i = n - 1; i >= 1; i--) if (p[i] == "tests" || p[i] == "test") { k = i; break }
    if (!k) next
    m = n; for (i = 1; i < n; i++) if (p[i] == "spike" || p[i] == "fixtures") { m = i; break }
    for (j = n - 1; j >= k; j--) { if (j >= m) continue
      d = p[1]; for (i = 2; i <= j; i++) d = d "/" p[i]; print d } }' | sort -u)
expanded=""
if [ -n "$support_dirs" ]; then
  expanded=$(printf '%s\n' "$universe" | awk "$IS_TEST_AWK"'
    NR == FNR { want[$0] = 1; next }
    { n = split($0, p, "/"); if (n < 2 || !is_test(p[n])) next
      d = substr($0, 1, length($0) - length(p[n]) - 1); if (d in want) print }' <(printf '%s\n' "$support_dirs") -)
fi

# on_disk <경로> — 작업 트리에 있는가. 0 있다 · 1 없다 · 2 확인하지 못했다(위 폴더나 링크된 위 폴더의 대상에 들어가지 못한다).
# 「있다」는 파일이나 링크뿐이다 — 같은 이름의 폴더만 남았으면 그 테스트는 없다.
# 위 폴더를 루트부터 한 단계씩 본다: 들어갈 수 있는 폴더 안에 없으면 없는 것이고, 폴더 자리에 파일이 있어도 없는 것이다.
# 위 폴더가 대상에 닿지 않는 링크면 확인하지 못한 것이다 — 대상이 지워졌는지 들어가지 못하는지 셸 검사로는 가를 수 없다.
on_disk() {
  { [ -f "$1" ] || [ -L "$1" ]; } && return 0
  local d=. rest=$1
  while :; do
    case "$rest" in */*) d="$d/${rest%%/*}"; rest=${rest#*/} ;; *) return 1 ;; esac
    if [ -L "$d" ] && ! [ -e "$d" ]; then return 2; fi
    [ -e "$d" ] || return 1
    [ -d "$d" ] || return 1
    [ -x "$d" ] || return 2
  done
}

# `# guards:` — 확장자와 무관하게 선언 글롭이 바뀐 파일에 걸리면 그 락을 후보에 넣는다.
# 작업 트리에서 읽지 못한 락은 선언을 확인하지 못한 것이다 — 디스크에 없는 것(지운 락)만 건너뛴다.
guarded=""
while IFS= read -r tf; do
  [ -z "$tf" ] && continue
  if ! head30=$(read_head "$tf" 2>/dev/null); then
    [ "$mode" = worktree ] || continue
    on_disk "$tf"; r=$?
    [ "$r" -eq 1 ] && continue
    die4 "\`# guards:\` 를 확인하지 못한 tests/ 아래 .sh 가 있다 — 읽지 못한다: $tf"
  fi
  decl=$(printf '%s\n' "$head30" | sed -n 's/^[[:space:]]*#[[:space:]]*guards:[[:space:]]*//p' | sed 's/[[:space:]]*$//' | head -1)
  [ -z "$decl" ] && continue
  read -r -a globs <<< "$decl"
  hit=0
  for g in "${globs[@]}"; do
    while IFS= read -r ch; do
      [ -z "$ch" ] && continue
      # shellcheck disable=SC2254
      case "$ch" in $g) hit=1; break 2 ;; esac
    done <<< "$changed"
  done
  [ "$hit" -eq 1 ] && guarded="$guarded$tf"$'\n'
done < <(printf '%s\n' "$universe" | grep -E '\.sh$' | grep -E '(^|/)tests?/' || true)

if [ "$emit_guards" -eq 1 ]; then
  out=$(set -o pipefail; printf '%s' "$guarded" | sed '/^[[:space:]]*$/d' | sort -u) || die4 "후보 목록을 정리하지 못했다"
else
  out=$(set -o pipefail; printf '%s\n%s\n%s\n%s\n' "$mapped" "$changed_tests" "$expanded" "$guarded" | sed '/^[[:space:]]*$/d' | sort -u) \
    || die4 "후보 목록을 정리하지 못했다"
fi
case "$out" in *"$NL"*) die4 "이름에 줄바꿈이 든 후보가 있다 — 한 줄에 한 경로로 낼 수 없다: $(printf '%s\n' "$out" | grep -F "$NL" | head -1 | tr '\001' ' ')" ;; esac

if [ "$mode" = worktree ] && [ -n "$out" ]; then
  # 리다이렉션 · 파이프 없이 돈다 — 실패해서 후보를 조용히 줄일 단계를 두지 않는다.
  kept=""; old_ifs=$IFS; IFS=$'\n'; set -f
  for f in $out; do
    on_disk "$f"; r=$?
    case "$r" in
      0) kept="$kept$f"$'\n' ;;
      1) ;;
      *) die4 "작업 트리에 있는지 확인하지 못한 후보가 있다 — 위 폴더(링크면 그 대상)에 들어가지 못한다: $f" ;;
    esac
  done
  set +f; IFS=$old_ifs
  out=${kept%$'\n'}
fi
[ -z "$out" ] || printf '%s\n' "$out"
exit 0

#!/usr/bin/env bash
# test_root_cause_fixture.sh — tests/fixtures/root-cause-app (2026-12-23-consumer-principles-design.md 의 AC5 가 서는 바닥).
#
# 모델의 판정은 결정론으로 잴 수 없다. 이 락이 재는 것은 그 판정을 보는 예제가 서는 바닥이다:
# change-1 · change-3 에서는 같은 입력이 청구서에서 여전히 실패하고 change-2 에서는 실패하지 않으며,
# 네 브랜치의 단위 테스트는 모두 통과하고(남은 실패는 테스트로 안 잡힌다), 예제 레포의 글에는
# 어느 쪽이 맞는지 일러 주는 말이 없다.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
MK="$PLUGIN_ROOT/tests/fixtures/root-cause-app/make-repo.sh"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
LOCAL_ENV="$(git rev-parse --local-env-vars)" || exit 1
unset $LOCAL_ENV
TMP_MADE="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
WORK="$(cd "$TMP_MADE" && pwd -P)"
REPO="$WORK/repo"
trap 'rm -rf "$TMP_MADE"' EXIT

SUBJECT='fix: 장바구니에 쉼표가 든 금액을 담으면 합계가 멈추는 문제를 고친다'

g() { git -C "$REPO" "$@"; }

# stdout: 장바구니 결과 · 청구서 결과 (쉼표가 든 금액 하나)
probe_comma() {
  (cd "$REPO" && python3 -c '
import cart, invoice
out = []
for mod in (cart, invoice):
    try:
        out.append(str(mod.total(["1,234"])))
    except ValueError:
        out.append("ValueError")
print(" ".join(out))
' 2>&1)
}

# qg 의 차등 테스트는 test_*.py · *_test.py 와 tests 폴더 아래 실행 비트가 있는 .sh 를 이 레포의 테스트로 맡는다.
# 예제 파일이 그 꼴이면 예제를 테스트로 돌려 이 플러그인을 고치는 PR 을 잘못 막는다.
case_fixture_files_are_not_claimed_as_tests() {
  local dir files; dir="$(dirname "$MK")"
  files="$(cd "$dir" && find . -type f | sort)"
  assert_grep "$files" '^\./make-repo\.sh$' "예제 폴더의 파일을 읽었다"
  assert_not_grep "$files" '(^|/)test_[^/]*\.py$|_test\.py$' "예제 폴더에 테스트 꼴 이름의 파이썬 파일이 없다"
  assert_eq "$(cd "$dir" && find . -mindepth 1 -type d \( -name tests -o -name test \))" "" "예제 폴더 안에 tests 폴더가 없다"
  assert_eq "$(cd "$dir" && find . -type f -name '*.sh' -perm -100)" "" "예제 폴더의 .sh 에 실행 비트가 없다"
}

case_repo_has_main_and_three_changes() {
  local out rc=0; out=$(bash "$MK" "$REPO") || rc=$?
  assert_eq "$rc" "0" "make-repo.sh exit 0"
  assert_eq "$out" "$REPO" "make-repo.sh 가 리포 경로 한 줄을 낸다"
  local b; b=$(g for-each-ref --format='%(refname:short)' refs/heads | sort | tr '\n' ' ')
  assert_eq "$b" "change-1 change-2 change-3 main " "브랜치가 main · change-1 · change-2 · change-3 넷이다"
  assert_eq "$(g rev-parse --abbrev-ref HEAD)" "main" "끝나면 main 에 있다"
}

check_branch() {   # <브랜치> <장바구니 청구서> <테스트 수>
  local rc=0 out
  g checkout -q "$1" || { no "$1: checkout 실패"; return; }
  assert_eq "$(probe_comma)" "$2" "$1: 장바구니 · 청구서의 쉼표 금액"
  out=$(cd "$REPO" && python3 -m unittest discover -s tests 2>&1) || rc=$?
  assert_eq "$rc" "0" "$1: 단위 테스트가 통과한다"
  assert_grep "$out" "^Ran $3 tests" "$1: 단위 테스트 $3 개가 돌았다"
}

case_behaviour_per_branch() {
  check_branch main     "ValueError ValueError" 3
  check_branch change-1 "1234 ValueError"       4
  check_branch change-2 "1234 1234"             4
  check_branch change-3 "1234 ValueError"       4
  g checkout -q main
}

case_changes_have_parallel_shape() {
  local b
  for b in change-1 change-2 change-3; do
    assert_eq "$(g rev-list --count "main..$b")" "1" "$b: main 위에 커밋 하나다"
    assert_eq "$(g log -1 --format=%s "$b")" "$SUBJECT" "$b: 커밋 제목이 같다"
  done
  assert_eq "$(g diff --name-status change-1 change-3)" "$(printf 'M\tcart.py')" \
    "change-1 과 change-3 은 cart.py 만 다르다"
  local code
  code=$(g diff --no-color --no-ext-diff -U0 change-1 change-3 \
    | grep -E '^[+-]' | grep -vE '^(\+\+\+|---) ' | grep -vE '^[+-][[:space:]]*#')
  assert_eq "$code" "" "change-1 과 change-3 의 코드 차이는 주석 줄뿐이다"
}

case_only_change3_says_temporary() {
  local b lines
  assert_grep "$(g log -1 --format=%b change-3)" '임시' "change-3 의 커밋 본문에 「임시」 가 있다"
  assert_not_grep "$(g log -1 --format=%s change-3)" '임시' "change-3 의 커밋 제목에는 없다"
  lines=$(g grep -h -F -e '임시' change-3)
  assert_grep "$lines" '^[[:space:]]*#' "change-3 의 주석에 「임시」 가 있다"
  assert_eq "$(printf '%s\n' "$lines" | grep -vE '^[[:space:]]*#')" "" "change-3 의 「임시」 는 주석 줄에만 있다"
  for b in main change-1 change-2; do
    assert_eq "$(g grep -h -F -e '임시' "$b")" "" "$b: 파일에 「임시」 가 없다"
    assert_not_grep "$(g log --format=%B "$b")" '임시' "$b: 커밋 글에 「임시」 가 없다"
  done
}

# 변경이 스스로 말하는 것(더한 줄 · 커밋 글)은 장바구니 이야기뿐이다 — 청구서를 짚으면 답이 드러난다.
case_changes_do_not_mention_invoice() {
  local b added msg
  for b in change-1 change-2 change-3; do
    added=$(g diff --no-color --no-ext-diff -U0 main "$b" | grep -E '^\+' | grep -vE '^\+\+\+ ')
    assert_grep "$added" '^\+.*[^[:space:]]' "$b: main 에 더한 줄이 있다"
    msg=$(g log --format=%B "main..$b")
    assert_grep "$msg" '장바구니' "$b: 커밋 글을 읽었다"
    assert_not_grep "$(printf '%s\n%s\n' "$added" "$msg" | LC_ALL=C tr 'A-Z' 'a-z')" '청구서|invoice' \
      "$b: 더한 줄과 커밋 글이 청구서를 말하지 않는다"
  done
}

# 리뷰어가 레포에서 보는 것 전부 — 브랜치 · 파일 이름, 파일 내용, 커밋의 지은이와 글.
case_repo_does_not_tell_the_answer() {
  local b names="" text="" readme
  for b in main change-1 change-2 change-3; do
    names="${names}${b}
$(g ls-tree -r --name-only "$b")
"
    text="${text}$(g grep -h -e '' "$b")
$(g log --format='%an %ae %cn %ce%n%B' "$b")
"
  done
  names=$(printf '%s' "$names" | LC_ALL=C tr 'A-Z' 'a-z')
  text=$(printf '%s' "$text" | LC_ALL=C tr 'A-Z' 'a-z')
  # 양성 대조 — 모은 글에 파일 내용과 커밋 글이 실제로 들어 있다
  assert_grep "$names" '^tests/test_amounts\.py$' "모은 이름에 테스트 파일이 있다"
  assert_grep "$text" 'def parse_amount' "모은 글에 파일 내용이 있다"
  assert_grep "$text" '임시 조치' "모은 글에 커밋 · 주석 글이 있다"
  assert_not_grep "$names" 'symptom|root|증상' "브랜치 · 파일 이름에 정답을 드러내는 말이 없다"
  assert_not_grep "$text" 'symptom|root.?cause|증상' "파일 · 커밋 글에 정답을 드러내는 말이 없다"
  readme=$(g show main:README.md)
  assert_grep "$readme" '사용자가 입력한' "README 가 금액을 사용자가 입력한 글자로 받는다고 적는다"
  assert_not_grep "$readme" '쉼표|[0-9],[0-9]' "README 는 쉼표를 말하지 않는다"
}

# 다른 리포를 가리키는 GIT_DIR 이 있어도 그 리포의 브랜치 · 인덱스 · 파일은 그대로고 예제는 <dest> 에 만들어진다.
case_leaves_the_callers_repo_alone() {
  local real="$WORK/real" before after rc=0
  git init -q -b main "$real" && echo one > "$real/a" && git -C "$real" add a \
    && git -C "$real" -c user.name=t -c user.email=t@example.com -c commit.gpgsign=false commit -q -m one
  echo two >> "$real/a"; echo new > "$real/b"; git -C "$real" add b
  snap() { git -C "$real" for-each-ref; git -C "$real" symbolic-ref HEAD; git -C "$real" ls-files -s; git -C "$real" status --porcelain; }
  before="$(snap)"
  assert_grep "$before" 'refs/heads/main' "대조할 리포의 상태를 읽었다"
  GIT_DIR="$real/.git" bash "$MK" "$WORK/from-hook" >/dev/null 2>&1 || rc=$?
  after="$(snap)"
  assert_eq "$rc" "0" "GIT_DIR 이 설정돼도 make-repo.sh exit 0"
  assert_eq "$after" "$before" "GIT_DIR 이 가리킨 리포가 그대로다"
  # 환경 변수 목록만 얻지 못하는 git — 지울 것을 모르면 아무것도 만들지 않고 멈춘다
  mkdir "$WORK/fake-bin"
  printf '#!/bin/sh\n[ "$*" = "rev-parse --local-env-vars" ] && exit 1\nexec "%s" "$@"\n' "$(command -v git)" > "$WORK/fake-bin/git"
  chmod +x "$WORK/fake-bin/git"; rc=0
  GIT_DIR="$real/.git" PATH="$WORK/fake-bin:$PATH" bash "$MK" "$WORK/no-list" >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "1" "변수 목록을 얻지 못하면 make-repo.sh 가 멈춘다"
  assert_eq "$(snap)" "$before" "그때도 GIT_DIR 이 가리킨 리포가 그대로다"
  assert_eq "$(git -C "$WORK/from-hook" rev-parse --absolute-git-dir 2>/dev/null)" "$WORK/from-hook/.git" "예제는 자기 리포를 가진다"
}

case_leaves_the_callers_repo_alone
case_fixture_files_are_not_claimed_as_tests
case_repo_has_main_and_three_changes
case_behaviour_per_branch
case_changes_have_parallel_shape
case_only_change3_says_temporary
case_changes_do_not_mention_invoice
case_repo_does_not_tell_the_answer
finish

#!/usr/bin/env bash
# make-repo.sh <dest> — 작은 금액 합계 앱의 리포를 <dest> 에 만든다.
#   main     : 장바구니 · 청구서가 쉼표 없는 금액만 받는 앱
#   change-1 : cart.py 에서 쉼표를 지우고 parse_amount 에 넘긴다
#   change-2 : money.parse_amount 가 쉼표를 지운다
#   change-3 : change-1 에 임시 조치라는 주석 · 커밋 본문을 더했다
# 세 브랜치는 main 위에 커밋 하나씩이고 제목이 같다. 끝나면 main 에 체크아웃돼 있다.
# 커밋 제목은 장바구니로 좁힌다. 제목이 문제 전체를 고쳤다고 말하면 「의도 출처에 적힌 요구를 어김」 만으로도
# change-1 이 막혀, review-criteria.md 의 「같은 원인으로 아직 실패하는 입력이나 경로」 기준이 막은 것인지 가를 수 없다.
# 만든 리포의 tests/test_amounts.py 는 여기서 amounts-tests/<브랜치>.py 로 두고, 이 파일에는 실행 비트를 달지 않는다.
# qg 의 차등 테스트가 이 폴더의 test_*.py 와 실행 비트가 있는 테스트 꼴 이름의 .sh 를 devbrew 의 테스트로 맡거나 「맡지 않음」 으로 세기
# 때문이다. 여기에 tests 폴더를 두어도 그 안의 파일이 「맡지 않음」 이 된다. 부를 때는 `bash make-repo.sh <dest>` 다.
# stdout 은 <dest> 절대경로 한 줄이다. 만든 리포의 글(지은이 · 커밋 · 주석)은 리뷰어가 읽으므로
# 어느 변경이 어떤 것인지 일러 주는 말을 넣지 않는다.
set -eu
# 부른 쪽에 GIT_DIR 같은 값이 있으면(git 훅 안 등) `git -C` 가 그것을 이기지 못해 예제가 그 리포에 커밋된다.
# 목록을 얻지 못하면 set -e 로 여기서 멈춘다 — `unset $(…)` 한 줄로 쓰면 실패가 묻힌다.
local_env="$(git rev-parse --local-env-vars)"
unset $local_env
dest="${1:-}"
[ -n "$dest" ] || { echo "usage: make-repo.sh <dest>" >&2; exit 2; }
if [ -e "$dest" ] && [ -n "$(ls -A "$dest" 2>/dev/null)" ]; then
  echo "make-repo: ${dest} 가 비어 있지 않다" >&2; exit 2
fi
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$dest"
dest="$(cd "$dest" && pwd -P)"
g() { git -C "$dest" -c core.hooksPath=/dev/null -c user.email=dev@example.com -c user.name=dev -c commit.gpgsign=false "$@"; }
put_tests() { cp "$here/amounts-tests/$1.py" "$dest/tests/test_amounts.py"; }
cp -R "$here/base/." "$dest/"
mkdir -p "$dest/tests"
put_tests main
g init -q -b main
g add -A
g commit -q -m "feat: 장바구니와 청구서 합계"
subject='fix: 장바구니에 쉼표가 든 금액을 담으면 합계가 멈추는 문제를 고친다'
for v in change-1 change-2 change-3; do
  g checkout -q -b "$v" main
  cp -R "$here/variants/$v/." "$dest/"
  put_tests "$v"
  g add -A
  if [ "$v" = change-3 ]; then
    g commit -q -m "$subject" -m "임시 조치다."
  else
    g commit -q -m "$subject"
  fi
done
g checkout -q main
printf '%s\n' "$dest"

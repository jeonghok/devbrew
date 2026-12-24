# callers_repo_case.sh — 예제 레포를 만드는 make-repo.sh 들이 함께 쓰는 확인. source 해서 쓴다.
# 부르는 쪽이 assert.sh 를 먼저 읽고 WORK(임시 폴더의 실제 경로) · MK(make-repo.sh 경로)를 정한다.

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

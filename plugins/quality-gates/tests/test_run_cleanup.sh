#!/usr/bin/env bash
# qg 실행의 정리와 준비 스크립트(run_cleanup.sh · run_start.sh)가 지우는 것과 남기는 것.
#
# 막는 실패: 도중에 멈춘 실행이 임시 트리나 메모의 경로를 잃어 치우지 못한다 · 하나를 지우지 못했다고 나머지까지 남긴다 ·
# 지우지 못했거나 확인하지 못한 것을 말없이 넘긴다 · 다른 세션이나 사용자의 것을 지운다.
#
# 정말 지운다. 언제나 이 테스트가 만든 레포 안에서만 부른다(run 이 확인한다).
#
# 케이스(정리): finish_with_paths · finish_keeps_near_names · finish_leaves_diff_trees · stop_lost_trees · stop_review_tree_same_place · stop_leaves_others ·
#   memo_unknown_with_tmp · memo_unknown_without_tmp · nothing_made · cannot_remove · cannot_read · unmeasured_trees ·
#   list_unreadable · called_from_subdir · bad_arguments · run_tmp_record_stays · record_unreadable
# 케이스(준비): open_leftover_stays · open_unreadable_folder · open_from_subdir · review_tree_from_subdir · tmp_from_subdir ·
#   tmp_without_intent_line · open_other_session_keeps_tmp · open_other_session_when_setup_passes · open_own_or_unknown_session · open_record_unreadable · tmp_record_unreadable · record_not_a_file
set -u
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$REPO/shared/tests/assert.sh"
S="$REPO/plugins/quality-gates/scripts"
SID="cleanup1-this-session"; S8="${SID:0:8}"

T="$(mktemp -d "${TMPDIR:-/tmp}/qg-cleanup-test.XXXXXX")" && T="$(cd "$T" && pwd -P)" && [ -n "$T" ] || exit 1
trap 'chmod -R u+rwx "$T" 2>/dev/null; rm -rf "$T"' EXIT
export GIT_CEILING_DIRECTORIES="$T" GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 PYTHONDONTWRITEBYTECODE=1
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE
mkdir -p "$T/bin" "$T/td"
printf '#!/bin/sh\necho %s\n' "'{\"terminals\": []}'" > "$T/bin/hc"; chmod +x "$T/bin/hc"   # 이 기계의 터미널 목록을 묻지 않는다
export PATH="$T/bin:$PATH:/usr/sbin"
IS_ROOT=0; [ "$(id -u)" = 0 ] && IS_ROOT=1   # root 는 권한을 넘는다 — 막힌 케이스를 만들 수 없다

# fresh <이름> — 커밋 둘(START · END)인 레포 G 와 세션 폴더 RD, 끝 커밋까지의 범위 파일을 새로 만든다.
fresh() {
  G="$T/$1"; mkdir -p "$G/sub/deep"
  git -C "$G" init -q
  printf '.claude/\n' > "$G/.gitignore"; printf 'a\n' > "$G/sub/deep/a.txt"
  git -C "$G" add . && git -C "$G" -c user.email=t@t -c user.name=t commit -q -m one || exit 1
  START="$(git -C "$G" rev-parse HEAD)"
  printf 'b\n' > "$G/sub/deep/a.txt"
  git -C "$G" -c user.email=t@t -c user.name=t commit -q -a -m two || exit 1
  END="$(git -C "$G" rev-parse HEAD)"
  RD="$G/.claude/quality-gates/$SID"; WT="$G/.claude/worktrees"; mkdir -p "$RD"
  printf 'mode: range\nstatus: ok\nstart: %s\nend: %s\n' "$START" "$END" > "$RD/range-scope.txt"
}
# run <스크립트> <인자…> — G 에서(AT 이 있으면 G 의 그 하위 폴더에서) 돌린다. OUT · ERR · RC. 이 테스트의 레포가 아니면 돌리지 않는다.
# 이 세션의 번호(CLAUDE_CODE_SESSION_ID)는 OWN 이다 — 비면 그 변수를 지우고 부른다.
AT=""; SCRIPTS="$S"; OWN="$SID"
run() {
  local n="$1" top; shift
  top="$(cd "$G/$AT" && git rev-parse --show-toplevel)"
  case "$top" in "$T"/*) ;; *) OUT=""; ERR="이 테스트의 레포가 아니다: $top"; RC=98; return ;; esac
  ( cd "$G/$AT" && { unset CLAUDE_CODE_SESSION_ID; [ -z "$OWN" ] || export CLAUDE_CODE_SESSION_ID="$OWN"; } &&
    TMPDIR="$T/td" CLAUDE_PID="$$" "$SCRIPTS/$n" "$@" ) > "$T/out" 2> "$T/err" < "${IN:-/dev/null}"; RC=$?
  OUT="$(cat "$T/out")"; ERR="$(cat "$T/err")"
}
wt() { ( cd "$G" && TMPDIR="$T/td" "$S/qg-worktree.sh" "$@" ); }
base_tree() { wt create-baseline "$START" "$1"; }                        # <세션>
head_tree() { wt create-head "$END" "$1" --range "$RD/range-scope.txt"; }   # <세션>
listed() { git -C "$G" worktree list --porcelain | sed -n 's/^worktree //p' | grep -cF "$1"; }
# make_tmp — 실행 임시 폴더 TMP 와 그 안의 메모 MEMO 를 만들고 기록한다.
make_tmp() {
  TMP="$(mktemp -d "$T/td/qg-run.XXXXXX")"; printf '%s\n' "$TMP" > "$RD/run-tmp.txt"
  MEMO="$(cd "$G" && TMPDIR="$TMP" "$S/qg-worktree.sh" memo-init "$G")"; : > "$MEMO/baseline-shell.tsv"
}
gone() { [ -n "$1" ] && [ ! -e "$1" ] && [ ! -L "$1" ] && ok "$2" || no "$2 — 남았다: ${1:-경로 없음}"; }
kept() { [ -n "$1" ] && [ -e "$1" ] && ok "$2" || no "$2 — 없다: ${1:-경로 없음}"; }
err_lines() { printf '%s\n' "$ERR" | grep -c "$1"; }
USAGE='^run_cleanup\.sh: .* — 사용: '   # 본문이 2 의 두 뜻(인자가 틀렸다 · 남은 것이 있다)을 이 줄로 가른다

note "── finish_with_paths"
fresh finish; make_tmp
RT="$(head_tree "$SID")"; printf '%s\n' "$RT" > "$RD/review-tree.txt"
kept "$MEMO" "준비: 메모가 있다"; kept "$RT" "준비: 리뷰 트리가 있다"
run run_cleanup.sh finish --session "$SID" --memo "$MEMO"
assert_eq "$RC" "0" "모두 지우면 0"
assert_eq "$OUT" "run-tmp: removed
review-tree: removed" "표준 출력이 옛 펜스 셋을 차례로 돌린 것과 같다"
assert_eq "$ERR" "" "표준 오류가 비었다"
gone "$MEMO" "메모"; gone "$TMP" "실행 임시 폴더"; gone "$RT" "리뷰 트리"
gone "$RD/run-tmp.txt" "실행 임시 폴더의 기록"; gone "$RD/review-tree.txt" "리뷰 트리의 기록"
assert_eq "$(listed "qg-head-$S8")" "0" "git 의 등록도 없다"

note "── finish_keeps_near_names"
fresh near
for n in qg-memo.abcdef qg-codex-abc123 qg-runs.abcdef qg-run. my-qg-run.abcdef; do
  mkdir -p "$T/td/near/$n"; : > "$T/td/near/$n/precious"; printf '%s\n' "$T/td/near/$n" > "$RD/run-tmp.txt"
  run run_cleanup.sh finish --session "$SID" --memo 없음
  assert_eq "$RC:$(err_lines "$USAGE")" "2:0" "기록의 이름이 ${n} 이면 사용법 줄 없이 2"
  assert_contains "$ERR" "$T/td/near/$n" "남긴 경로를 댄다(${n})"
  kept "$T/td/near/$n/precious" "이름이 비슷한 폴더(${n})는 지우지 않는다"
done

note "── finish_leaves_diff_trees"
BT="$(base_tree "$SID")"
run run_cleanup.sh finish --session "$SID" --memo 없음
assert_eq "$RC:$OUT:$ERR" "0::" "끝까지 간 실행의 정리는 전과 같은 셋만 본다"
kept "$BT" "기준선 트리는 finish 의 몫이 아니다"

note "── stop_lost_trees"
fresh lost
BT="$(base_tree "$SID")"; HT="$(head_tree "$SID")"
kept "$BT" "준비: 기준선 트리가 있다"; kept "$HT" "준비: HEAD 트리가 있다"
run run_cleanup.sh stop --session "$SID" --memo 없음
assert_eq "$RC" "0" "모두 지우면 0"
gone "$BT" "기준선 트리"; gone "$HT" "HEAD 트리"
assert_eq "$(listed /.claude/worktrees/)" "0" "둘 다 git worktree list 에서 사라졌다"
assert_eq "$ERR" "" "표준 오류가 비었다"

note "── stop_review_tree_same_place"
fresh same; make_tmp
BT="$(base_tree "$SID")"; RT="$(head_tree "$SID")"; printf '%s\n' "$RT" > "$RD/review-tree.txt"
run run_cleanup.sh stop --session "$SID" --memo "$MEMO"
assert_eq "$RC:$ERR" "0:" "오류 없이 0"
gone "$RT" "리뷰 트리이자 HEAD 트리"; gone "$BT" "기준선 트리"; gone "$RD/review-tree.txt" "리뷰 트리의 기록"
gone "$TMP" "실행 임시 폴더"
assert_eq "$(printf '%s\n' "$OUT" | grep -c "qg-head-$S8\|^review-tree: removed$")" "1" "같은 자리는 한 번만 지운다"

note "── stop_leaves_others"
fresh others
OB="$(base_tree "other999-session")"; OH="$(head_tree "other999-session")"
CX="$(wt create-codex "$END" "$SID" 0a1b2c3d)"
git -C "$G" worktree add -q -b mine "$WT/qg-head-$S8" "$END"
BT="$(base_tree "$SID")"
run run_cleanup.sh stop --session "$SID" --memo 없음
kept "$OB" "다른 세션의 기준선 트리는 남는다"; kept "$OH" "다른 세션의 HEAD 트리는 남는다"
kept "$CX" "이 세션의 codex 복사본은 남는다(codex 창 닫기의 몫)"
kept "$WT/qg-head-$S8/sub/deep/a.txt" "브랜치를 쥔 같은 이름의 worktree 는 남는다"
gone "$BT" "이 세션의 기준선 트리"
assert_eq "$RC" "2" "지우지 않은 폴더가 이 세션의 자리에 있으면 2"
assert_contains "$ERR" "$WT/qg-head-$S8" "남긴 자리를 댄다"
assert_not_contains "$ERR$OUT" "other999" "다른 세션의 트리는 말하지 않는다"
assert_not_contains "$ERR$OUT" "qg-codex-" "codex 복사본은 말하지 않는다"

note "── memo_unknown_with_tmp"
fresh memo1; make_tmp
run run_cleanup.sh stop --session "$SID" --memo 모름
assert_eq "$RC:$OUT:$ERR" "0:run-tmp: removed:" "메모는 실행 임시 폴더와 함께 지워졌다 — 알림이 없다"
gone "$MEMO" "메모"

note "── memo_unknown_without_tmp"
for m in finish stop; do
  run run_cleanup.sh "$m" --session "$SID" --memo 모름
  assert_eq "$RC" "2" "$m: 기록이 없으면 2"
  assert_eq "$(err_lines 메모)" "1" "$m: 메모가 남았을 수 있다는 줄이 하나"
  assert_contains "$ERR" "모른다" "$m: 자리를 모른다고 한다"
done
if [ "$IS_ROOT" = 0 ]; then
  make_tmp; mkdir "$TMP/locked"; : > "$TMP/locked/f"; chmod 500 "$TMP/locked"
  run run_cleanup.sh stop --session "$SID" --memo 모름
  assert_eq "$RC:$(err_lines 메모)" "2:1" "폴더를 지우지 못했으면 2 이고 메모 줄이 하나"
  assert_contains "$ERR" "$TMP " "지우지 못한 폴더의 경로를 낸다"
  chmod 700 "$TMP/locked"
else
  echo "  SKIP: memo_unknown_without_tmp · 지우지 못한 폴더 — root 는 권한을 넘는다"
fi

note "── nothing_made"
fresh nothing; rm -f "$RD/range-scope.txt"
for m in finish stop; do
  run run_cleanup.sh "$m" --session "$SID" --memo 없음
  assert_eq "$RC:$OUT:$ERR" "0::" "$m: 세션 폴더가 비었으면 출력 없이 0"
done
rm -rf "$G/.claude"
for m in finish stop; do
  run run_cleanup.sh "$m" --session "$SID" --memo 없음
  assert_eq "$RC:$OUT:$ERR" "0::" "$m: 세션 폴더가 없으면 출력 없이 0"
done
gone "$G/.claude" "정리는 폴더를 만들지 않는다"

if [ "$IS_ROOT" = 1 ]; then
  echo "  SKIP: cannot_remove — root 는 권한을 넘는다"
  echo "  SKIP: cannot_read — root 는 권한을 넘는다"
else
note "── cannot_remove"
fresh stuck1; make_tmp
BT="$(base_tree "$SID")"; RT="$(head_tree "$SID")"; printf '%s\n' "$RT" > "$RD/review-tree.txt"
chmod 500 "$WT"
run run_cleanup.sh stop --session "$SID" --memo "$MEMO"
chmod 700 "$WT"
assert_eq "$RC" "2" "트리를 지우지 못하면 2"
assert_contains "$ERR" "$RT" "남은 리뷰 트리의 경로를 낸다"
assert_contains "$ERR" "$BT" "남은 기준선 트리의 경로를 낸다"
assert_contains "$ERR" "Permission denied" "까닭을 낸다"
gone "$TMP" "실행 임시 폴더는 지웠다"; kept "$RD/review-tree.txt" "지우지 못한 리뷰 트리의 기록은 남는다"

fresh stuck2; make_tmp
BT="$(base_tree "$SID")"; RT="$(head_tree "$SID")"; printf '%s\n' "$RT" > "$RD/review-tree.txt"
mkdir "$TMP/locked"; : > "$TMP/locked/f"; chmod 500 "$TMP/locked"
run run_cleanup.sh stop --session "$SID" --memo "$MEMO"
chmod 700 "$TMP/locked"
assert_eq "$RC" "2" "실행 임시 폴더를 지우지 못하면 2"
assert_contains "$ERR" "$TMP " "남은 폴더의 경로를 낸다"
assert_contains "$ERR" "Permission denied" "까닭을 낸다"
gone "$MEMO" "메모는 지웠다"; gone "$RT" "리뷰 트리는 지웠다"; gone "$BT" "기준선 트리는 지웠다"

note "── cannot_read"
fresh shut1; make_tmp; BT="$(base_tree "$SID")"
chmod 000 "$WT"
run run_cleanup.sh stop --session "$SID" --memo "$MEMO"
chmod 700 "$WT"
assert_eq "$RC" "2" "트리의 폴더를 읽지 못하면 2 — 없다고 보지 않는다"
assert_contains "$ERR" "$WT" "확인하지 못한 자리를 낸다"
gone "$TMP" "실행 임시 폴더는 지웠다"; kept "$BT" "트리는 그대로다"

fresh shut2; make_tmp; BT="$(base_tree "$SID")"; RT="$(head_tree "$SID")"; printf '%s\n' "$RT" > "$RD/review-tree.txt"
chmod 000 "$RD"
run run_cleanup.sh stop --session "$SID" --memo 모름
chmod 700 "$RD"
assert_eq "$RC" "2" "세션 폴더를 읽지 못하면 2"
assert_contains "$ERR" "$RD/run-tmp.txt" "읽지 못한 실행 임시 폴더의 기록을 댄다"
assert_contains "$ERR" "$RD/review-tree.txt" "읽지 못한 리뷰 트리의 기록을 댄다"
assert_contains "$ERR" "Permission denied" "까닭을 낸다"
gone "$BT" "기준선 트리는 지웠다"; gone "$RT" "HEAD 트리도 지웠다"

fresh shut3; make_tmp; mkdir "$T/td/shut"; mv "$TMP" "$T/td/shut/"; TMP="$T/td/shut/${TMP##*/}"; MEMO="$TMP/${MEMO##*/}"
printf '%s\n' "$TMP" > "$RD/run-tmp.txt"; chmod 000 "$T/td/shut"
run run_cleanup.sh finish --session "$SID" --memo "$MEMO"
chmod 700 "$T/td/shut"
assert_eq "$RC" "2" "메모와 실행 임시 폴더에 닿지 못하면 2"
assert_contains "$ERR" "$TMP " "실행 임시 폴더의 경로를 낸다"
assert_contains "$ERR" "$MEMO" "메모의 경로를 낸다"
kept "$MEMO" "메모는 그대로다"
fi

note "── unmeasured_trees"
fresh unmeasured; make_tmp; BT="$(base_tree "$SID")"
# own-paths 만 실패하는 사본. 다른 부름은 진짜로 넘긴다
FAKE="$T/fake"; mkdir -p "$FAKE"; cp "$S/run_cleanup.sh" "$FAKE/" 2>/dev/null
printf '#!/bin/sh\n[ "$1" = own-paths ] && { echo "qg-worktree: 목록 오류" >&2; exit 2; }\nexec "%s/qg-worktree.sh" "$@"\n' "$S" > "$FAKE/qg-worktree.sh"
chmod +x "$FAKE"/*.sh
SCRIPTS="$FAKE"; run run_cleanup.sh stop --session "$SID" --memo "$MEMO"; SCRIPTS="$S"
assert_eq "$RC" "2" "own-paths 가 실패하면 2"
assert_contains "$ERR" "확인하지 못했다" "트리를 확인하지 못했다고 한다"
assert_contains "$ERR" "qg-worktree: 목록 오류" "까닭을 그대로 낸다"
gone "$TMP" "실행 임시 폴더는 지웠다"; kept "$BT" "트리는 그대로다"

note "── list_unreadable"
# 등록 목록을 읽지 못하면 own-paths 는 아무것도 내지 않고 0 으로 끝난다
mkdir -p "$T/gitbin"; REAL_GIT="$(command -v git)"
printf '#!/bin/sh\n[ "$1" = worktree ] && [ "$2" = list ] && { echo "fatal: list" >&2; exit 128; }\nexec "%s" "$@"\n' "$REAL_GIT" > "$T/gitbin/git"; chmod +x "$T/gitbin/git"
OLDPATH="$PATH"; PATH="$T/gitbin:$PATH"; run run_cleanup.sh stop --session "$SID" --memo 없음; PATH="$OLDPATH"
assert_eq "$RC" "2" "목록을 읽지 못해 남긴 트리가 있으면 2"
assert_contains "$ERR" "$BT" "남은 트리의 경로를 낸다"
kept "$BT" "확인하지 못한 트리는 지우지 않는다"

note "── called_from_subdir"
fresh sub; make_tmp; BT="$(base_tree "$SID")"; HT="$(head_tree "$SID")"; printf '%s\n' "$HT" > "$RD/review-tree.txt"
AT="sub/deep"; run run_cleanup.sh stop --session "$SID" --memo "$MEMO"; AT=""
assert_eq "$RC:$ERR" "0:" "하위 폴더에서 불러도 0"
gone "$TMP" "루트 세션 폴더의 실행 임시 폴더"; gone "$BT" "기준선 트리"; gone "$HT" "리뷰 트리"
assert_eq "$(ls -A "$G/sub/deep")" "a.txt" "하위 폴더에 만든 것이 없다"

note "── bad_arguments"
fresh args; make_tmp
for a in "" "all --session $SID" "run-tmp" "run-tmp --session short" "run-tmp --session ../../../etc" "finish --session $SID" \
  "stop --session $SID --memo relative/qg-memo.abcdef" "run-tmp --session $SID --memo 없음" "stop --session $SID --memo 없음 x"; do
  run run_cleanup.sh $a
  assert_eq "$RC:$OUT:$(err_lines "$USAGE")" "2::1" "「${a}」 는 사용법 줄을 내고 2"
done
run run_cleanup.sh finish --session "$SID" --memo ""
assert_eq "$RC:$(err_lines "$USAGE")" "2:1" "빈 메모 자리는 사용법 줄을 내고 2"
kept "$TMP" "사용법 오류면 아무것도 지우지 않는다"

note "── run_tmp_record_stays"
if [ "$IS_ROOT" = 1 ]; then
  echo "  SKIP: run_tmp_record_stays — root 는 권한을 넘는다"
else
  fresh recstay; make_tmp; chmod 500 "$RD"
  run run_cleanup.sh run-tmp --session "$SID"; chmod 700 "$RD"
  assert_eq "$RC:$OUT" "1:run-tmp: removed" "폴더는 지웠고 기록을 지우지 못하면 1"
  gone "$TMP" "실행 임시 폴더"; kept "$RD/run-tmp.txt" "기록은 남았다"
fi

# 읽지 못한 기록: 권한 000 은 쓰지도 못하고 200 은 쓸 수는 있다. 어느 쪽이든 기록이 남고 글이 사실이어야 한다
UNREAD='^\[quality-gates\] 실행 임시 폴더의 기록을 읽지 못해 폴더가 남았는지 모른다 — .*/run-tmp\.txt (.*Permission denied)$'
# record_kept <이름> — 기록이 글자까지 남았고, 까닭을 사실대로 한 번 말했다.
record_kept() {
  chmod 600 "$RD/run-tmp.txt" 2>/dev/null
  assert_eq "$(cat "$RD/run-tmp.txt" 2>/dev/null)" "$TMP" "$1: 읽지 못한 기록이 그대로 남는다"
  kept "$TMP" "$1: 그 실행 임시 폴더도 그대로다"
  assert_eq "$(err_lines "$UNREAD")" "1" "$1: 읽지 못했다고 경로와 까닭을 한 번 말한다"
  assert_not_contains "$ERR" "가리키지 않아" "$1: 기록의 값을 아는 것처럼 말하지 않는다"
  assert_not_contains "$OUT" "run-tmp: removed" "$1: 지웠다고 하지 않는다"
}
note "── record_unreadable"
if [ "$IS_ROOT" = 1 ]; then
  echo "  SKIP: record_unreadable — root 는 권한을 넘는다"
else
  for m in 000 200; do
    fresh "unread-$m"; make_tmp; chmod "$m" "$RD/run-tmp.txt"
    run run_cleanup.sh run-tmp --session "$SID"
    assert_eq "$RC" "0" "run-tmp($m): 폴더를 지우지 못한 것처럼 0"
    record_kept "run-tmp($m)"
    for how in finish stop; do
      chmod "$m" "$RD/run-tmp.txt"; run run_cleanup.sh "$how" --session "$SID" --memo 없음
      assert_eq "$RC" "2" "$how($m): 남았을 수 있어 2"
      record_kept "$how($m)"
      assert_not_contains "$ERR" "메모" "$how($m): 만들지 않은 메모는 말하지 않는다"
      chmod "$m" "$RD/run-tmp.txt"; run run_cleanup.sh "$how" --session "$SID" --memo 모름
      assert_eq "$RC:$(err_lines '메모가 남았을 수 있다')" "2:1" "$how($m): 메모의 자리를 모르면 남았을 수 있다고 한 번 말한다"
      record_kept "$how($m) 메모 모름"
      chmod "$m" "$RD/run-tmp.txt"; run run_cleanup.sh "$how" --session "$SID" --memo "$MEMO"
      assert_eq "$RC:$(err_lines "메모를 지우지 않았다: $MEMO — 실행 임시 폴더의 기록을 읽지 못했다")" "2:1" "$how($m): 메모를 지우지 않은 까닭이 읽지 못한 기록이다"
      assert_not_contains "$ERR" "읽은 값 없음" "$how($m): 빈 기록처럼 말하지 않는다"
      kept "$MEMO" "$how($m): 메모도 그대로다"
      record_kept "$how($m) 메모 경로"
    done
  done
fi
fresh emptyrec; : > "$RD/run-tmp.txt"
run run_cleanup.sh run-tmp --session "$SID"
assert_eq "$RC:$(err_lines '가리키지 않아 지우지 않았다')" "0:1" "빈 기록은 읽은 것이다 — 전과 같은 줄을 낸다"
gone "$RD/run-tmp.txt" "빈 기록"

# ── 준비 ──
# result.md 가 있고 판정이 없으면 setup 이 폴더를 다시 만들지 않아, 앞 실행의 파일은 open 이 지운다
leftover() { fresh "$1"; printf '# 결과\n' > "$RD/result.md"; }

note "── open_leftover_stays"
leftover open1; : > "$RD/verdict.out"
run run_start.sh open --session "$SID" --
WANT="$RC"; assert_eq "$WANT:$ERR" "0:" "준비: 모두 지울 수 있으면 0 이고 표준 오류가 없다"
gone "$RD/verdict.out" "앞 실행의 verdict.out"
# 이름이 같은 폴더는 rm -f 가 지우지 못한다
FILES="differential.yaml differential-not-counted.md verdict.out intent.md topic-scope.txt range-scope.txt review-tree.txt comment-head.md
comment.md publish.out publish.err publish-at.txt e2e-record.md e2e-flip.md e2e-evidence.tsv e2e-cmd.txt e2e-gate.txt e2e-before.txt
e2e-after.txt findings-pre-merge.yaml suite-overlap.txt"
for f in $FILES; do
  leftover "open-$f"; rm -f "$RD/$f"; mkdir "$RD/$f"
  run run_start.sh open --session "$SID" --
  assert_eq "$RC:$(printf '%s\n' "$ERR" | grep -c '^\[quality-gates\]')" "$WANT:1" "$f: 종료 코드는 전과 같고 알리는 줄이 하나"
  assert_contains "$(printf '%s\n' "$ERR" | grep '^\[quality-gates\]')" "$f" "$f: 지우지 못한 이름을 댄다"
  assert_contains "$OUT" "preflight-stop rc=" "$f: 준비를 이어 간다"
done
if [ "$IS_ROOT" = 0 ]; then
  leftover open2; printf 'old\n' > "$RD/publish-at.txt"; printf 'old\n' > "$RD/verdict.out"; chmod 555 "$RD"
  run run_start.sh open --session "$SID" --
  chmod 755 "$RD"
  LINE="$(printf '%s\n' "$ERR" | grep '^\[quality-gates\]')"
  assert_eq "$RC" "$WANT" "폴더가 쓰기 금지여도 종료 코드는 전과 같다"
  assert_eq "$(printf '%s\n' "$LINE" | wc -l | tr -d ' ')" "1" "여럿이어도 알리는 줄은 하나다"
  assert_contains "$LINE" "publish-at.txt" "publish-at.txt 를 댄다"
  assert_contains "$LINE" "verdict.out" "verdict.out 을 댄다"
  leftover open-codex; mkdir "$RD/codex"; printf 'old\n' > "$RD/codex/prompt.md"; printf 'old\n' > "$RD/codex/findings.yaml"; chmod 500 "$RD/codex"
  run run_start.sh open --session "$SID" --
  chmod 700 "$RD/codex"
  LINE="$(printf '%s\n' "$ERR" | grep '^\[quality-gates\]')"
  assert_eq "$RC:$(printf '%s\n' "$LINE" | wc -l | tr -d ' ')" "$WANT:1" "codex 폴더를 지우지 못해도 종료 코드는 전과 같고 알리는 줄이 하나"
  assert_contains "$LINE" "codex/prompt.md" "codex/prompt.md 를 댄다"
  assert_contains "$LINE" "codex/findings.yaml" "codex/findings.yaml 을 댄다"
  leftover open3; printf 'old\n' > "$RD/review-i1.diff"; printf 'old\n' > "$RD/review-i1.names"; chmod 555 "$RD"
  run run_start.sh open --session "$SID" --
  chmod 755 "$RD"
  LINE="$(printf '%s\n' "$ERR" | grep '^\[quality-gates\]')"
  assert_eq "$RC" "1" "review-i* 를 지우지 못하면 전처럼 1 로 멈춘다"
  assert_contains "$LINE" "review-i1.diff" "review-i1.diff 를 댄다"
  assert_contains "$LINE" "review-i1.names" "review-i1.names 를 댄다"

  note "── open_unreadable_folder"
  leftover open4; printf 'old\n' > "$RD/verdict.out"; printf 'old\n' > "$RD/review-i1.diff"; chmod 300 "$RD"
  run run_start.sh open --session "$SID" --
  chmod 700 "$RD"
  LINE="$(printf '%s\n' "$ERR" | grep '^\[quality-gates\]')"
  assert_eq "$RC" "1" "폴더를 읽지 못하면 전처럼 1"
  assert_eq "$(printf '%s\n' "$LINE" | wc -l | tr -d ' ')" "1" "알리는 줄이 하나"
  assert_contains "$LINE" "확인하지 못했다" "남은 것이 있는지 확인하지 못했다고 한다"
  gone "$RD/verdict.out" "이름을 아는 파일은 지웠다"
else
  echo "  SKIP: open_leftover_stays · 쓰기 금지 — root 는 권한을 넘는다"
  echo "  SKIP: open_unreadable_folder — root 는 권한을 넘는다"
fi

note "── open_from_subdir"
leftover open5; : > "$RD/verdict.out"
AT="sub/deep"; run run_start.sh open --session "$SID" -- --paths 'a b' '*.txt'; AT=""
assert_eq "$RC" "0" "하위 폴더에서 불러도 0"
gone "$RD/verdict.out" "루트 세션 폴더의 verdict.out"
assert_eq "$(ls -A "$G/sub/deep")" "a.txt" "하위 폴더에 만든 것이 없다"
run run_start.sh open --session "$SID" -- --no-such-argument
assert_eq "$RC" "1" "거절되는 인자는 setup 의 종료 코드로 멈춘다"
assert_contains "$ERR" "--no-such-argument" "setup 의 오류를 그대로 낸다"

note "── review_tree_from_subdir"
fresh rt; printf 'old\n' > "$RD/review-tree.txt"
AT="sub/deep"; run run_start.sh review-tree --session "$SID"; AT=""
assert_eq "$RC:$OUT" "0:review_tree: $WT/qg-head-$S8
qg-verdict-args: --sha $(git -C "$G" rev-parse --short "$END")" "트리의 경로와 범위 결과 줄을 낸다"
assert_eq "$(cat "$RD/review-tree.txt")" "$WT/qg-head-$S8" "루트 세션 폴더에 적는다"
assert_eq "$(ls -A "$G/sub/deep")" "a.txt" "하위 폴더에 만든 것이 없다"

note "── tmp_from_subdir"
printf 'intent: spec docs/x.md — 설계\n' > "$T/in"; printf '# 설계\n' > "$RD/intent.md"
AT="sub/deep"; IN="$T/in" run run_start.sh tmp --session "$SID"; AT=""
assert_eq "$RC:$ERR" "0:" "하위 폴더에서 불러도 0"
TMP="${OUT#RV: }"
assert_eq "$(cat "$RD/run-tmp.txt")" "$TMP" "루트 세션 폴더에 적는다"
assert_eq "$(cat "$TMP/intent-src.txt" 2>/dev/null)" "intent: spec docs/x.md — 설계
# 설계" "의도 원본은 받은 줄과 의도 출처다"
assert_eq "$(ls -A "$G/sub/deep")" "a.txt" "하위 폴더에 만든 것이 없다"

note "── tmp_without_intent_line"
run run_start.sh tmp --session "$SID"
assert_eq "$RC:$OUT" "2:" "표준 입력이 비면 사용법 오류로 2"
kept "$TMP" "앞의 실행 임시 폴더를 지우지 않는다"

note "── open_other_session_keeps_tmp"
leftover other; make_tmp; : > "$RD/verdict.out"
OWN="another1-session"; run run_start.sh open --session "$SID" --; OWN="$SID"
assert_eq "$RC" "1" "다른 세션의 번호면 전처럼 1 로 거절한다"
assert_eq "$OUT" "" "지웠다는 줄이 없다"
assert_eq "$ERR" "[quality-gates] --session-id '$SID' 가 이 세션의 id 와 다르다 — 다른 세션의 폴더는 지우지 않는다. 아무것도 쓰지 않았다. 이 세션의 id: another1-session" "setup 의 거절 줄 그대로다"
kept "$TMP" "그 세션의 실행 임시 폴더"; kept "$RD/verdict.out" "그 세션의 다른 파일"
assert_eq "$(cat "$RD/run-tmp.txt" 2>/dev/null)" "$TMP" "그 세션의 기록이 그대로다"

note "── open_other_session_when_setup_passes"
# setup 은 --help 나 뒤에 온 --session-id 가 있으면 0 으로 끝난다. 그래도 받은 번호의 폴더는 남의 것이다
listing() { ( cd "$RD" && find . | sort && find . -type f | sort | while IFS= read -r f; do echo "$f: $(cat "$f")"; done ); }
for judged in "" "## 판정"; do for how in --help "--session-id another1-session"; do
  leftover "passes-${judged:+done}${how%% *}"; make_tmp; [ -z "$judged" ] || printf '\n%s\n' "$judged" >> "$RD/result.md"
  for f in verdict.out review-i1.diff review-tree.txt e2e-app.pgid; do echo "$f" > "$RD/$f"; done
  mkdir "$RD/codex"; echo old > "$RD/codex/prompt.md"
  before="$(listing)"; label="「${how}」 · ${judged:-끝나지 않은 실행}"
  OWN="another1-session"; run run_start.sh open --session "$SID" -- $how; OWN="$SID"
  assert_eq "$RC" "1" "$label: setup 이 0 을 내도 1 로 멈춘다"
  assert_eq "$ERR" "[quality-gates] 받은 세션 번호 '$SID' 가 이 세션의 번호와 다르다 — 그 세션의 폴더에 손대지 않고 멈춘다. 이 세션의 id: another1-session" "$label: 까닭을 한 줄로 댄다"
  assert_eq "$(listing)" "$before" "$label: 그 세션 폴더의 파일과 내용이 그대로다"
  kept "$TMP" "$label: 그 세션의 실행 임시 폴더"
  assert_not_contains "$OUT" "preflight-stop" "$label: 그 세션의 앱을 내리려 하지 않는다"
done; done

note "── open_own_or_unknown_session"
for OWN in "$SID" ""; do
  leftover "own-${OWN:-none}"; make_tmp
  run run_start.sh open --session "$SID" --
  assert_eq "$RC:$(printf '%s\n' "$OUT" | head -n 1)" "0:run-tmp: removed" "이 세션의 번호가 「${OWN:-없음}」 이면 전처럼 지운다"
  gone "$TMP" "앞 실행의 임시 폴더(${OWN:-번호 없음})"; gone "$RD/run-tmp.txt" "그 기록(${OWN:-번호 없음})"
done
OWN="$SID"

note "── open_record_unreadable · tmp_record_unreadable"
if [ "$IS_ROOT" = 1 ]; then
  echo "  SKIP: open_record_unreadable — root 는 권한을 넘는다"
  echo "  SKIP: tmp_record_unreadable — root 는 권한을 넘는다"
else
  for m in 000 200; do
    leftover "openunread-$m"; make_tmp; : > "$RD/verdict.out"; chmod "$m" "$RD/run-tmp.txt"
    run run_start.sh open --session "$SID" --
    assert_eq "$RC" "0" "open($m): 종료 코드는 전과 같다"
    record_kept "open($m)"
    assert_eq "$(err_lines '앞 실행의 파일을 지우지 못했다')" "0" "open($m): 지우려 한 적 없는 기록을 지우지 못했다고 하지 않는다"
    gone "$RD/verdict.out" "open($m): 다른 파일은 지운다"
    mkdir "$RD/verdict.out"; chmod "$m" "$RD/run-tmp.txt"
    run run_start.sh open --session "$SID" --; rmdir "$RD/verdict.out"
    assert_eq "$(printf '%s\n' "$ERR" | grep '앞 실행의 파일을 지우지 못했다' | grep -c 'run-tmp')" "0" "open($m): 다른 파일을 댈 때도 그 기록은 넣지 않는다"
    record_kept "open($m) 다른 파일이 남음"
    chmod "$m" "$RD/run-tmp.txt"; before="$(ls "$T/td")"
    IN="$T/in" run run_start.sh tmp --session "$SID"
    assert_eq "$RC:$OUT" "1:" "tmp($m): 덮어쓰지 않고 1 로 멈춘다"
    assert_contains "$ERR" "실행 임시 폴더 경로를 세션 폴더에 적지 못했다 — 리뷰어를 부르지 않고 멈춘다" "tmp($m): 있던 멈춤 줄을 낸다"
    assert_eq "$(ls "$T/td")" "$before" "tmp($m): 새로 만든 폴더를 남기지 않는다"
    record_kept "tmp($m)"
  done
fi

note "── record_not_a_file"
for k in dir link; do
  leftover "rec-$k"
  if [ "$k" = dir ]; then mkdir "$RD/run-tmp.txt"; else ln -s "$T/nowhere-$k" "$RD/run-tmp.txt"; fi
  same() { if [ "$k" = dir ]; then [ -d "$RD/run-tmp.txt" ]; else [ "$(readlink "$RD/run-tmp.txt")" = "$T/nowhere-$k" ] && [ ! -e "$T/nowhere-$k" ]; fi; }
  run run_start.sh open --session "$SID" --
  assert_eq "$RC:$(err_lines '기록을 읽지 못해 .*(파일이 아니다)$'):$(err_lines '^\[quality-gates\]')" "0:1:1" "open($k): 읽지 못한 까닭 한 줄만 내고 이어 간다"
  same && ok "open($k): 기록을 그대로 둔다" || no "open($k): 기록이 바뀌었다"
  before="$(ls "$T/td")"
  IN="$T/in" run run_start.sh tmp --session "$SID"
  assert_eq "$RC:$OUT" "1:" "tmp($k): 쓰지 않고 1 로 멈춘다"
  assert_contains "$ERR" "실행 임시 폴더 경로를 세션 폴더에 적지 못했다" "tmp($k): 있던 멈춤 줄을 낸다"
  same && ok "tmp($k): 기록을 그대로 두고 링크 너머에 쓰지 않는다" || no "tmp($k): 기록이 바뀌었거나 링크 너머에 썼다"
  assert_eq "$(ls "$T/td")" "$before" "tmp($k): 새로 만든 폴더를 남기지 않는다"
done

finish

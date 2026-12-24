#!/usr/bin/env bash
# qg 준비(P2)가 끊겨 남은 자리를 거둔다.
#
# 막는 실패: 도중에 끊긴 qg 실행이 만든 코드 사본(`.claude/worktrees/qg-base-*` · `qg-head-*`)과 qg 담당자의 워크트리는
# 스스로 지우는 걸음까지 가지 못해 쌓인다. 다음 실행의 P2 가 `reclaim.py sweep` 으로 거둔다 — 무엇을 지울지는 그 파일이
# 정하고(shared/tests/test_reclaim.py), 여기서는 펜스가 그것을 부르는지, 거두지 못해도 준비가 이어지는지를 본다.
#
# 케이스: p2_reclaims_finished_copy · p2_continues_when_reclaim_fails · p2_keeps_the_running_worktree
#
# 펜스는 정말 지운다. 언제나 이 테스트가 만든 레포 안에서만 돌린다(fence_run 이 확인한다).
set -u
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$REPO/shared/tests/assert.sh"
SKILLF="$REPO/plugins/quality-gates/skills/quality-pipeline/SKILL.md"
QGP="$REPO/plugins/quality-gates"
P2_MARK='"$QG/scripts/setup-qg.sh" --ensure --session-id "<session-id>" $ARGUMENTS || exit'

T="$(mktemp -d "${TMPDIR:-/tmp}/qg-reclaim-test.XXXXXX")" && T="$(cd "$T" && pwd -P)" && [ -n "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
export GIT_CEILING_DIRECTORIES="$T" GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 LC_ALL=en_US.UTF-8
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE
mkdir -p "$T/bin" "$T/td"
printf '#!/bin/sh\necho %s\n' "'{\"terminals\": []}'" > "$T/bin/hc"   # 이 기계의 터미널 목록을 묻지 않는다
chmod +x "$T/bin/hc"
export PATH="$T/bin:$PATH:/usr/sbin"   # 거두기는 lsof 도 부른다

G="$T/repo"; mkdir -p "$G"
printf '.claude/\n' > "$G/.gitignore"
git -C "$G" init -q && git -C "$G" add .gitignore && git -C "$G" -c user.email=t@t -c user.name=t commit -q -m init || exit 1
/usr/bin/true & DEAD=$!; wait "$DEAD"   # 끝난 세션의 번호

# copy_of <세션> — 끝난 세션이 남긴 기준선 사본. 만든 경로를 낸다.
copy_of() { ( cd "$G" && CLAUDE_PID="$DEAD" bash "$QGP/scripts/qg-worktree.sh" create-baseline "$(git rev-parse HEAD)" "$1" ); }

# agent_of <번호> — 세션이 끝난 qg 담당자의 워크트리. 경로를 낸다.
agent_of() {
  local wt="$G/.claude/worktrees/agent-$1"
  git -C "$G" worktree add -q -b "worktree-agent-$1" "$wt" >&2 \
    && CLAUDE_PID="$DEAD" python3 -I -X utf8 "$QGP/scripts/workspace.py" own --worktree "$wt" --purpose "qg 리뷰" >/dev/null && printf '%s\n' "$wt"
}

# fence_run <이름> <돌릴 폴더> <플러그인 루트> — P2 펜스를 뽑아 그 폴더에서 돌린다. 그 폴더의 레포가 이 테스트의 것이 아니면 돌리지 않는다.
fence_run() {
  local n="$1" at="$2" qg="$3" top
  : > "$T/$n.out"; : > "$T/$n.err"
  top="$(cd "$at" && git rev-parse --show-toplevel)" || return 98
  case "$top" in "$T"/*) ;; *) echo "이 테스트의 레포가 아니다: $top" > "$T/$n.err"; return 98 ;; esac
  python3 "$QGP/tests/lib/skill_fence.py" "$SKILLF" "$P2_MARK" --sub '<session-id>' "setup-$n" --sub '$ARGUMENTS' '' > "$T/$n.sh" || return 99
  ( cd "$at" && TMPDIR="$T/td" CLAUDE_PLUGIN_ROOT="$qg" CLAUDE_CODE_SESSION_ID="setup-$n" CLAUDE_PID="$$" bash "$T/$n.sh" ) > "$T/$n.out" 2> "$T/$n.err"
}

note "── p2_reclaims_finished_copy"
WT="$(copy_of finished1)"
[ -n "$WT" ] && [ -d "$WT" ] && ok "끝난 세션의 사본이 있다" || no "사본을 만들지 못했다: ${WT:-없음}"
fence_run one "$G" "$QGP"
assert_eq "$?" "0" "P2 가 rc 0"
[ -n "$WT" ] && [ ! -e "$WT" ] && ok "P2 가 끝난 사본을 거뒀다" || { no "끝난 사본이 남았다: ${WT:-없음}"; cat "$T/one.out" "$T/one.err"; }
assert_eq "$(git -C "$G" worktree list --porcelain | grep -c '^worktree ')" "1" "git 의 등록도 없다"
assert_contains "$(cat "$T/one.out")" "지움 — $WT" "거둔 줄을 그대로 낸다"
[ -f "$G/.claude/quality-gates/setup-one/result.md" ] && ok "이 실행의 폴더가 준비됐다" || no "이 실행의 폴더가 없다"

note "── p2_continues_when_reclaim_fails"
BAD="$T/plugin"; mkdir -p "$BAD"
cp -RL "$QGP/scripts" "$QGP/.claude-plugin" "$BAD/"
rm -f "$BAD/scripts/reclaim.py"
printf 'import sys\nprint("거두지 않았다 — 까닭", file=sys.stderr)\nsys.exit(4)\n' > "$BAD/scripts/reclaim.py"
WT="$(copy_of finished2)"
fence_run two "$G" "$BAD"
assert_eq "$?" "0" "거두지 못해도 P2 는 rc 0"
assert_contains "$(cat "$T/two.out")" "preflight-stop rc=" "거두지 못해도 다음 줄로 간다"
assert_contains "$(cat "$T/two.err")" "거두지 않았다 — 까닭" "까닭을 그대로 낸다"
[ -f "$G/.claude/quality-gates/setup-two/result.md" ] && ok "이 실행의 폴더가 준비됐다" || no "이 실행의 폴더가 없다"
[ -d "$WT" ] && ok "사본은 그대로다" || no "사본이 없어졌다"

note "── p2_keeps_the_running_worktree"
HERE="$(agent_of a1)"; OTHER="$(agent_of b2)"
[ -d "$HERE" ] && [ -d "$OTHER" ] && ok "세션이 끝난 담당자의 워크트리 둘이 있다" || no "워크트리를 만들지 못했다"
fence_run three "$HERE" "$QGP"
assert_eq "$?" "0" "P2 가 rc 0"
[ -d "$HERE" ] && [ -f "$HERE/.claude/quality-gates/setup-three/result.md" ] && ok "펜스를 돌린 워크트리는 남는다" || no "펜스를 돌린 워크트리가 없어졌다"
assert_contains "$(grep -F "$HERE" "$T/three.out")" "안에서 도는 세션이 있다" "안에서 도는 세션을 까닭으로 댄다"
[ -n "$OTHER" ] && [ ! -e "$OTHER" ] && ok "아무도 없는 다른 워크트리는 거뒀다" || { no "다른 워크트리가 남았다"; cat "$T/three.out"; }

finish

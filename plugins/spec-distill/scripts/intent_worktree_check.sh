#!/usr/bin/env bash
# intent_worktree_check.sh <주제> — 의도 맞추기가 워크트리를 만들기 전에 볼 것 두 줄을 낸다. 아무것도 바꾸지 않는다.
#   branch: <접두><주제>       레포 설정의 접두를 붙인 브랜치 이름
#   local-only: <글>           origin 의 기본 브랜치에 없는 커밋 수. 재지 못하면 「확인 못함」 이다(0 이 아니다)
# 견주는 것은 원격 참조다 — EnterWorktree 의 기본(worktree.baseRef=fresh)이 거기서 가지를 치고, 지금 브랜치의 추적
# 브랜치와 견주면 push 를 마친 브랜치가 0 을 내고도 기본 브랜치와 갈라져 있을 수 있다. fetch 는 하지 않는다.
# 그 수가 새 워크트리에서 빠지는 커밋인 것은 기본 설정일 때다 — worktree.baseRef=head 면 로컬 HEAD 에서 가지를 쳐 빠지지 않는다.
# 기본 브랜치와 견주지 못했고 origin 의 원격 참조가 하나라도 있으면 그 참조 전부와 견준다. 그때 EnterWorktree 는 기본 브랜치를
# 받아 오면 거기서, 받아 오지 못하면 로컬 HEAD 에서 가지를 치므로 「빠질 수 있다」 고만 말한다.
# rc 0 = 두 줄을 냈다(「확인 못함」 포함) · 1 = 쓸 수 없는 브랜치 이름이거나 접두를 정하지 못했다 · 2 = 인자 오류.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다. 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
[ "$#" -eq 1 ] || { echo "[spec-distill] 인자 오류 — intent_worktree_check.sh <주제> 로 다시 부른다(받은 인자 ${#}개)" >&2; exit 2; }
topic="$1"
case "$topic" in ""|"<"*) echo "[spec-distill] 주제가 비었거나 자리표 그대로다 — 주제로 바꿔 다시 부른다" >&2; exit 2 ;; esac
here="$(cd "$(dirname "$0")" && pwd)" || { echo "[spec-distill] 스크립트 폴더를 찾지 못했다" >&2; exit 1; }

prefix="$(python3 "$here/repo_defaults.py" get branch_prefix)" || prefix=""
[ -n "$prefix" ] || { echo "[spec-distill] 브랜치 접두를 정하지 못했다 — 위 줄의 사유를 고친 뒤 다시 부른다" >&2; exit 1; }
name="${prefix}${topic}"
name_ok=1
case "$name" in *"'"*) name_ok=0 ;; esac
git check-ref-format --branch "$name" >/dev/null 2>&1 || name_ok=0
[ "$name_ok" -eq 1 ] || { echo "[spec-distill] 브랜치 이름 「${name}」 은 쓸 수 없다(작은따옴표가 들었거나 git 이 받지 않는 이름) — 레포 설정의 branch_prefix 나 주제를 고친 뒤 다시 부른다" >&2; exit 1; }

top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
def=""
[ -z "$top" ] || def="$(python3 "$here/repo_defaults.py" default-branch --root "$top")" || def=""
count=""
[ -z "$def" ] || count="$(git rev-list --count "refs/remotes/origin/${def}"..HEAD 2>/dev/null)" || count=""
anywhere=""
if [ -z "$count" ] && [ -n "$(git for-each-ref --count=1 refs/remotes/origin 2>/dev/null)" ]; then
  anywhere="$(git rev-list --count HEAD --not --remotes=origin 2>/dev/null)" || anywhere=""
fi
fix="git remote set-head origin --auto 로 기본 브랜치를 정한다"
case "${count:-any$anywhere}" in
  any0) note="확인 못함 — origin 기본 브랜치와 견주지 못했다. 지금 커밋은 모두 origin 의 원격 참조 가운데 어딘가에 있다. ${fix}" ;;
  any[1-9]*) note="origin 의 어느 원격 참조에도 없는 커밋 ${anywhere}개 — origin 기본 브랜치와 견주지 못해 원격 참조 전부와 견줬다. 새 워크트리에서 빠질 수 있다. ${fix}" ;;
  any*|*[!0-9]*) note="확인 못함 — origin 기본 브랜치를 못 찾았거나 git rev-list 실패(사유 불명). 원격 origin 을 연결하고 ${fix}" ;;
  0) note="origin/${def} 에 없는 커밋 0개" ;;
  *) note="origin/${def} 에 없는 커밋 ${count}개 — 워크트리 기본 base 엔 안 들어온다" ;;
esac
printf 'branch: %s\nlocal-only: %s\n' "$name" "$note"

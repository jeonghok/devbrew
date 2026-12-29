#!/usr/bin/env bash
# intent_record_commit.sh <기록 절대경로> — 의도 맞추기 기록 하나만 커밋한다. 미리 올려 둔 다른 파일은 건드리지 않는다.
# 마지막 줄: `record-commit: COMMITTED <해시>`(rc 0) — 이미 커밋돼 있고 바뀌지 않았으면 그 기록의 마지막 커밋이다.
#            `[spec-distill] 미커밋 — <사유>`(stderr, rc 1) — git 저장소가 아님 · 의도 폴더 밖 · 기본 브랜치 · detached HEAD ·
#            판정하지 못함 · git 실패. 기본 브랜치 위면 이미 커밋돼 있어도 커밋한 것으로 보지 않는다.
# rc 2 = 인자 오류.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다. 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
[ "$#" -eq 1 ] || { echo "[spec-distill] 미커밋 — 인자 오류. intent_record_commit.sh <기록 절대경로> 로 다시 부른다(받은 인자 ${#}개)" >&2; exit 2; }
record="$1"
stop() { echo "[spec-distill] 미커밋 — $1" >&2; exit 1; }
here="$(cd "$(dirname "$0")" && pwd)" || stop "스크립트 폴더를 찾지 못했다"

top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
if [ -z "$top" ]; then
  why="$(LC_ALL=C git rev-parse --show-toplevel 2>&1 >/dev/null | LC_ALL=C tr '\n' ' ')" || :
  case "$why" in
    *"not a git repository (or any "*) stop "git 저장소가 아니다" ;;
    *) stop "작업 트리를 확인하지 못했다 — ${why:-git 이 말을 내지 않았다}" ;;
  esac
fi
python3 "$here/repo_defaults.py" check-path intent_dir "$record" || stop "위 사유를 고친 뒤 다시 돌린다"
def="$(python3 "$here/repo_defaults.py" default-branch --check-remote --root "$top")" && [ -n "$def" ] || stop "기본 브랜치를 판정하지 못했다(위 사유)"
b_rc=0; cur="$(git branch --show-current)" || b_rc=$?
[ "$b_rc" -eq 0 ] || stop "현재 브랜치를 읽지 못했다(git rc ${b_rc} · 위 사유)"
[ -n "$cur" ] || stop "브랜치 위가 아니다(detached HEAD)"
[ "$cur" != "$def" ] || stop "기본 브랜치(${def})에 있다"

name="$(basename -- "$record")"; topic="${name#??????????-}"; topic="${topic%-intent.md}"
git add -- "$record" || stop "git add 가 실패했다(위 사유)"
# 이미 커밋돼 있고 바뀌지 않은 기록(「수정 필요」 뒤 고치지 않고 다시 고른 때) — 커밋할 것이 없다.
if git diff --cached --quiet HEAD -- "$record" 2>/dev/null && last="$(git log -1 --format=%h -- "$record")" && [ -n "$last" ]; then
  echo "record-commit: COMMITTED ${last}"; exit 0
fi
git commit -q --only -m "docs(intent): ${topic} 의도 맞추기 기록" -- "$record" || stop "git commit 이 실패했다(위 사유)"
echo "record-commit: COMMITTED $(git rev-parse --short HEAD)"

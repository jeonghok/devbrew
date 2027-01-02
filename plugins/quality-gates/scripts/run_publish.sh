#!/usr/bin/env bash
# run_publish.sh — 이번 실행의 판정을 게시 sink(publish-comment.sh)에 한 번 넘기고, 그 결과 한 줄을 result.md 의 `## 게시` 절에 남긴다.
#
#   run_publish.sh --session <id>
#
# 게시하지 않는 까닭을 차례로 본다: 범위 모드 → 판정이 여러 번 쌓였다 → 작업 트리(읽지 못했다 · 커밋 안 된 변경) → 판정 줄이나
# 이해글(comment-head.md)이 없다 → 이해글에 판정 줄 모양이 있다 → result.md 의 판정 줄이 마지막 판정인지
# 확인할 수 없거나 다르다(verdict.out 의 마지막 줄과 견준다. 기록한 뒤 다시 부른 판정이 멈추면 그 파일이 없다) → 게시할 글(comment.md)을 새로 쓰지 못하거나 온전히 만들지 못했다 →
# 게시 결과를 받을 파일(publish.out · publish.err)을 새로 쓰지 못했다. 하나라도 걸리면 sink 를 부르지 않고 `게시 안 함 — <까닭>` 한 줄이다.
# 어느 길로 끝나도 `## 게시` 절을 쓰고, 쓴 자리를 publish-at.txt(`<시작 바이트> <길이 바이트>`)에 적는다. 결과 파일에 쓰지 못하면 적지 않는다.
#
# 표준 출력: (있으면) sink 의 확인 못함 줄 → 결과 한 줄 → (있으면) 게시 절 자리가 맞지 않는다는 알림. sink 의 표준 오류 끝 다섯 줄은 표준 오류로 낸다.
# exit: 0 결과 줄을 냈다(건너뛰었거나 실패한 게시, 결과 파일에 쓰지 못한 것도 0 이다) · 1 세션 id 가 패턴 밖이거나 리포 루트를 못 찾았다 · 2 사용법 오류
set -u

{ [ $# -eq 2 ] && [ "$1" = --session ]; } || { echo "run_publish.sh: --session <id> 하나를 받는다 — 사용: run_publish.sh --session <id>" >&2; exit 2; }
SID="$2"
[[ "$SID" =~ ^[A-Za-z0-9_-]{8,}$ ]] || { echo "[quality-gates] 세션 id 가 패턴 밖이다 — 게시하지 않는다" >&2; exit 1; }
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] 리포 루트를 못 찾았다 — 게시하지 않는다" >&2; exit 1; }
cd "$TOP" || exit 1
D="$TOP/.claude/quality-gates/$SID"
RESULT="$D/result.md"
AT="$D/publish-at.txt"
# 게시 절(줄은 `line`)을 쓰는 한 자리 — 자리 파일이 없으면 끝에 덧붙이고 자리를 적는다. 있으면 그 자리(머리 `\n## 게시\n` ·
# 파일 안 · 끝 바이트 줄바꿈 · 그 뒤가 파일 끝이나 `\n## `)의 절을 바꿔 쓰고 길이를 다시 적는다. 맞지 않으면 쓰지 않고 줄 다음에 알림을 낸다.
put_section() {
  local head_hex len at_s at_l rsize hl got end
  len="$(printf '\n## 게시\n\n%s\n' "$line" | wc -c | tr -d ' ')"
  rsize="$(wc -c < "$RESULT" 2>/dev/null | tr -d ' ')"; [ -n "$rsize" ] || rsize=0
  if [ ! -e "$AT" ]; then
    printf '\n## 게시\n\n%s\n' "$line" >> "$RESULT" && printf '%s %s\n' "$rsize" "$len" > "$AT"
    printf '%s\n' "$line"
    return 0
  fi
  at_s=""; at_l=""
  read -r at_s at_l < "$AT" 2>/dev/null
  hl="$(printf '\n## 게시\n' | wc -c | tr -d ' ')"
  head_hex="$(printf '\n## 게시\n' | od -An -tx1 | tr -d ' \n')"
  got=""
  if [[ "$at_s" =~ ^(0|[1-9][0-9]{0,11})$ ]] && [[ "$at_l" =~ ^[1-9][0-9]{0,11}$ ]] && [ "$at_l" -ge "$hl" ] && [ $((at_s + at_l)) -le "$rsize" ]; then
    got="$(tail -c +$((at_s + 1)) "$RESULT" | head -c "$hl" | od -An -tx1 | tr -d ' \n')"
    end=$((at_s + at_l))
    [ "$(tail -c +"$end" "$RESULT" | head -c 1 | od -An -tx1 | tr -d ' \n')" = "0a" ] || got=""
    if [ "$end" -lt "$rsize" ] && [ "$(tail -c +$((end + 1)) "$RESULT" | head -c 4 | od -An -tx1 | tr -d ' \n')" != "0a232320" ]; then got=""; fi
  fi
  if [ -n "$got" ] && [ "$got" = "$head_hex" ] \
     && { head -c "$at_s" "$RESULT"; printf '\n## 게시\n\n%s\n' "$line"; tail -c +$((at_s + at_l + 1)) "$RESULT"; } > "$RESULT.tmp.$$" \
     && mv "$RESULT.tmp.$$" "$RESULT"; then
    printf '%s %s\n' "$at_s" "$len" > "$AT"
    printf '%s\n' "$line"
  else
    rm -f "$RESULT.tmp.$$"
    printf '%s\n' "$line"
    printf '%s\n' "> [quality-gates] 게시 절 자리 기록이 결과 파일과 맞지 않는다 — 게시 단계는 그대로 했고(위 줄), 결과 파일의 게시 절은 고쳐 쓰지 않았다."
  fi
}
# result.md 의 판정 줄(vline)이 verdict.out 의 마지막 줄과 같지 않으면 까닭을 `line` 에 넣고 0. 읽지 못한 것을 없다고 하지 않는다.
not_last() {
  local v="$D/verdict.out" last="" why
  if [ ! -e "$v" ] && [ ! -L "$v" ]; then why="세션 폴더에 verdict.out 이 없다(다시 부른 판정이 멈추면 지워진다)"
  elif [ ! -f "$v" ] || ! last="$(tail -n 1 "$v")"; then why="verdict.out 을 읽지 못했다"
  elif [ ! -s "$v" ]; then why="verdict.out 이 비었다"
  elif [ "$last" = "$vline" ]; then return 1
  else line="게시 안 함 — result.md 의 판정 줄이 verdict.out 의 마지막 줄과 다르다(기록한 뒤 판정을 다시 불렀을 수 있다)"; return 0; fi
  line="게시 안 함 — ${why} — result.md 의 판정 줄이 마지막 판정인지 확인할 수 없다"
}
if [ -f "$D/range-scope.txt" ]; then
  line="게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)"
  put_section
  exit 0
fi
vline="$(awk '/^## 판정$/{if(seen)exit; seen=1; f=1; next} f&&/^## /{exit} f' "$RESULT" | grep '^qg: ' | tail -n 1)"
# 실행 블록(`## 판정` · 빈 줄 · `verdict: `)의 수 — 둘 이상이면 판정이 쌓였다(앞 실행 · 같은 실행의 두 번째 기록). e2e 기록 속 `## 판정` 줄만으로는 세지 않는다.
runs="$(awk '{ if (b && /^verdict: /) n++; b = (h && /^$/); h = /^## 판정$/ } END { print n+0 }' "$RESULT" 2>/dev/null)"
if [ "${runs:-0}" -gt 1 ]; then
  line="게시 안 함 — 결과 파일에 판정이 ${runs}번 쌓였다(세션 id 가 바뀌어 앞 실행의 판정이 남았거나, 같은 실행에서 판정을 두 번 적었을 수 있다) — /quality-gates:quality-pipeline 을 다시 돌린다"
elif ! st="$(git status --porcelain --untracked-files=no -- . ':!.claude/quality-gates' 2>/dev/null)"; then
  line="게시 안 함 — 작업 트리 상태를 읽지 못했다(git status 실패)"
elif [ -n "$st" ]; then
  line="게시 안 함 — 커밋 안 된 변경이 있다(판정이 PR 의 커밋과 다르다 — 커밋·푸시 뒤 다시 /quality-gates:quality-pipeline)"
elif [ -z "$vline" ] || [ ! -s "$D/comment-head.md" ]; then
  line="게시 안 함 — result.md 의 판정 줄이나 이해글이 없다"
elif grep -q '^qg: ' "$D/comment-head.md"; then
  line="게시 안 함 — 이해글에 판정 줄 모양이 있다"
elif not_last; then
  :
else
  # 묶음은 뒤의 파일들이 새로 열려야 돈다 — 열지 못하면 표시 변수가 비어 있고, 그 파일에 남은 앞 실행의 글을 쓰지 않는다.
  opened=""; whole=""; called=""; pub_rc=0
  { opened=1; cat "$D/comment-head.md" && printf '\n---\n%s\n' "$vline" && whole=1; } > "$D/comment.md"
  [ -z "$whole" ] || { called=1; bash "$HERE/publish-comment.sh" --body-file "$D/comment.md" || pub_rc=$?; } > "$D/publish.out" 2> "$D/publish.err"
  if [ -z "$opened" ]; then
    line="게시 안 함 — 게시할 글(comment.md)을 세션 폴더에 새로 쓰지 못했다"
  elif [ -z "$whole" ]; then
    line="게시 안 함 — 게시할 글을 온전히 만들지 못했다(이해글을 읽지 못했거나 글을 다 쓰지 못했다)"
  elif [ -z "$called" ]; then
    line="게시 안 함 — 게시 결과를 받을 파일(publish.out · publish.err)을 세션 폴더에 새로 쓰지 못했다"
  else
    if [ -s "$D/publish.err" ]; then tail -n 5 "$D/publish.err" >&2; fi
    line="$(tail -n 1 "$D/publish.out")"
    case "$line" in
      "posted: "*|"skipped: "*|"failed: "*) ;;
      *) line="게시 결과 불명 — sink 출력 계약 위반(rc ${pub_rc})" ;;
    esac
    # sink 가 이미 단 댓글을 확인하지 못하고 게시했으면 그 한 줄을 결과 줄 앞에 보인다.
    grep '^> \[quality-gates\] 이미 단 댓글을 확인하지 못했다(' "$D/publish.out"
  fi
fi
put_section

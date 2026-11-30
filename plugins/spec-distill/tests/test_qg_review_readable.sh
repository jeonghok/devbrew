#!/usr/bin/env bash
# 지휘자의 qg 리뷰 절차가 지난 답을 qg 에 넘기고 돌려주는 꼴 3판만 읽는다 — 정적 락이다. 잠그는 파일:
#   plugins/spec-distill/skills/epic-conductor/references/qg-review.md(본문 대부분) · plugins/spec-distill/skills/epic-conductor/SKILL.md(## 보이기 의 qg 문장)
#   plugins/spec-distill/dependencies.md(quality-gates 행) · plugins/spec-distill/README.md · plugins/spec-distill/CHANGELOG.md(9.2.0 절)
#   plugins/quality-gates/scripts/intent_origin.py(화면에 남기는 두 줄의 머리 글자) · plugins/quality-gates/.claude-plugin/plugin.json(판)
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_qg_review_readable.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
DOC="$ROOT/plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
if [ ! -f "$DOC" ]; then no "qg-review.md 가 없다"; finish; exit $?; fi
WHOLE="$(cat "$DOC")"

# part <머리 줄> — 그 머리 아래 본문. 펜스 밖에서 깊이가 같거나 얕은 머리를 만나면 끝난다.
part() {
  awk -v h="$1" '
    BEGIN { depth = index(h, " ") - 1 }
    /^```/ { infence = !infence }
    !infence && $0 == h { on = 1; next }
    on && !infence && /^#+ / && index($0, " ") - 1 <= depth { exit }
    on { print }
  ' "$DOC"
}
# n_of <글> <글자> — 겹치지 않게 센 수
n_of() { printf '%s\n' "$1" | grep -oF -- "$2" | wc -l | tr -d ' '; }
one()  { assert_eq "$(n_of "$1" "$2")" "1" "$3"; }
zero() { assert_eq "$(n_of "$1" "$2")" "0" "$3"; }
# fenced <글> <표지> — 표지 글자가 든 첫 펜스의 본문(펜스 줄은 빼고)
fenced() {
  printf '%s\n' "$1" | awk -v m="$2" '
    /^```/ { if (inside) { if (index(body, m)) { printf "%s", body; exit } inside = 0 } else { inside = 1; body = "" } next }
    inside { body = body $0 "\n" }'
}
# lead <글> <머리> — 줄 첫머리가 머리인 첫 줄(앞의 빈칸은 떼고 본다)
lead() { printf '%s\n' "$1" | awk -v p="$2" '{ s = $0; sub(/^ +/, "", s) } index(s, p) == 1 { print s; exit }'; }
# in_order <줄> <이름> <글자>... — 글자들이 그 줄에 이 차례로 있다
in_order() {
  line="$1"; name="$2"; shift 2
  verdict="$(awk -v l="$line" 'BEGIN { for (i = 1; i < ARGC; i++) { p = index(l, ARGV[i]); if (p == 0) { print "없음:" ARGV[i]; exit } if (p <= last) { print "차례:" ARGV[i]; exit } last = p } print "ok"; exit }' "$@")"
  if [ "$verdict" = "ok" ]; then ok "$name"; else no "$name (${verdict})"; fi
}

CALL="$(part '## 호출 줄')"
BEAT="$(part '### 한 박자')"
SENT="$(part '### 이미 보낸 것')"
SEND="$(part '### 보내는 글')"
BACK="$(part '## 돌아왔을 때')"
RET="$(part '## 되돌리기')"
ANS="$(part '### 이미 답한 것')"
WRONG="$(part '## 「잘못 골랐다」 의 행선')"
for pair in "호출 줄:$CALL" "한 박자:$BEAT" "이미 보낸 것:$SENT" "보내는 글:$SEND" "돌아왔을 때:$BACK" "되돌리기:$RET" "이미 답한 것:$ANS" "행선:$WRONG"; do
  [ -n "${pair#*:}" ] && ok "절 본문을 읽었다: ${pair%%:*}" || no "절 본문이 비었다 — 아래 단언이 공허하다: ${pair%%:*}"
done
SF="$(fenced "$SEND" '너는 qg 리뷰 담당자다')"
REPORT="$(lead "$SF" '마지막 보고:')"
LIST="$(lead "$SF" '지적 목록:')"
[ -n "$SF" ] && ok "보내는 글 펜스를 읽었다" || no "보내는 글 펜스가 없다 — 아래 단언이 공허하다"
[ -n "$REPORT" ] && ok "마지막 보고 줄을 읽었다" || no "마지막 보고 줄이 없다 — 아래 단언이 공허하다"
[ -n "$LIST" ] && ok "지적 목록 줄을 읽었다" || no "지적 목록 줄이 없다 — 아래 단언이 공허하다"

# call-line-answered (AC15) — 지휘자가 내는 호출 줄은 --answered 를 붙인 한 꼴
CALL_LINE="/quality-gates:quality-pipeline range <시작 커밋>..<끝 커밋> --origin <원문 파일의 레포 상대경로> --answered <「이미 답한 것」 파일의 절대경로> --suite-lock '<스위트 잠금 경로>'"
assert_eq "$(fenced "$CALL" 'quality-pipeline range')" "$CALL_LINE" "call-line-answered: 호출 줄 펜스가 --answered · --suite-lock 을 붙인 그 한 줄뿐"
one "$CALL" "$CALL_LINE" "call-line-answered: 호출 줄 절에 그 줄이 한 번"
one "$WHOLE" 'quality-pipeline range' "call-line-answered: 파일 전체에서 quality-pipeline range 가 한 번(다른 꼴의 호출 줄이 없다)"

# old-qg-retry-once (AC8 · AC15 담당자 쪽 → R7 AC17: 모르는 인자마다 한 번씩) — 호출 줄 락과 따로 묶는다
RETRY='qg 가 모르는 인자라고 멈추면 멈춘 줄이 이름으로 든 인자와 그 값을 뺀 같은 줄로 다시 부른다 — 모르는 인자마다 한 번씩, 많아야 두 번.'
one "$SF" "$RETRY" "old-qg-retry-once: 보내는 글 펜스에 옛 qg 다시 부르기 문장이 한 번"
one "$WHOLE" "$RETRY" "old-qg-retry-once: 그 문장이 파일 전체에서 한 번(지휘자 쪽에 다른 꼴의 호출 지시가 없다)"
zero "$CALL" '그 값을 뺀' "old-qg-retry-once 음성: 호출 줄 절은 인자를 빼는 꼴을 싣지 않는다(양성 짝: 보내는 글의 다시 부르기 문장)"

# back-contract-3 (AC8)
one "$BACK" '`contract` 가 `3` 이 아니면' "back-contract-3: 돌아왔을 때가 판 3 만 읽는다"
zero "$WHOLE" '`contract` 가 `2` 가 아니면' "back-contract-3 음성: 판 2 만 읽던 옛 검사가 없다(양성 짝: 판 3 검사)"
one "$BACK" '결과 파일의 판(<값>)을 읽지 못한다' "back-contract-3: 판이 다르면 읽지 못한다는 줄을 보인다"

# answered-script-order (AC13 지휘 쪽) — 보관 폴더 → 「이미 답한 것」 파일 → 보내기
ORDER="$(lead "$BEAT" '보내는 차례는 ')"
in_order "$ORDER" "answered-script-order: 한 박자의 차례가 보관 폴더 → 「이미 답한 것」 파일 → 보내기" \
  '보관 폴더 만들기와 `## 자원` 에 적기' '「이미 답한 것」 파일 만들기' '→ 보내기 →'
one "$ORDER" '「이미 답한 것」 파일 만들기' "answered-script-order: 차례 문장에 「이미 답한 것」 파일 만들기 한 번"
assert_eq "$(grep -cxF '### 이미 답한 것' "$DOC")" "1" "answered-script-order: ### 이미 답한 것 머리가 한 번"
one "$ANS" 'qg_answered.py --roadmap <로드맵> --ref origin/HEAD' "answered-script-order: 스크립트를 기본 브랜치 ref 부터 부른다"
one "$ANS" '--out <보관 폴더>/qg-answered.yaml --notices <보관 폴더>/qg-answered-notices.txt' "answered-script-order: 출력과 알림 파일이 보관 폴더에"
PLACES="$(lead "$ANS" '- 읽는 자리')"
in_order "$PLACES" "answered-script-order(R9): 읽는 자리 둘이 기본 브랜치 → 기록 브랜치 차례" \
  '읽는 자리 `<ref>` 는 둘이고' '`origin/HEAD`(기본 브랜치)' '`origin/<기록 브랜치>`' '에픽 브랜치는 읽지 않는다'
CMDLINE="$(lead "$ANS" '- 부르는 꼴:')"
in_order "$CMDLINE" "answered-script-order(R9): 부르는 꼴의 --ref 도 같은 차례" \
  '--ref origin/HEAD' '--ref origin/<기록 브랜치>' '--out <보관 폴더>'
zero "$WHOLE" '--ref <에픽 브랜치>' "answered-script-order(R9) 음성: 에픽 브랜치를 로컬 ref 로 읽던 옛 --ref 가 없다(양성 짝: 위 두 --ref)"
zero "$WHOLE" 'origin/<에픽 브랜치>' "answered-script-order 음성: 에픽 브랜치 기록을 origin 으로도 읽지 않는다(양성 짝: 읽는 자리 둘)"
one "$ANS" '- rc 가 2 면 부른 꼴이 틀린 것이다 — 스크립트가 낸 stderr 줄을 보이고, 부른 꼴을 고쳐 다시 부른다.' "answered-script-order: rc 2 면 부른 꼴을 고쳐 다시 부른다"
one "$ANS" '- rc 가 3 이면 파일을 쓰지 못한 것이다 — 그 stderr 줄을 보이고 그대로 보낸다(qg 가 「넘겨받은 답을 읽지 못함 — 없음」 으로 알린다).' "answered-script-order: rc 3 이면 stderr 줄을 보이고 그대로 보낸다"
one "$SENT" '(아래 `### 이미 답한 것` 의 읽는 자리 둘)' "answered-script-order(R9): 이미 보낸 것 1 이 이미 답한 것의 읽는 자리 둘을 가리킨다"

# self-filter-gone (AC15) — 거르는 곳은 qg 한 곳
SELF='지휘자는 스스로 거르지 않는다 — 거르는 곳은 qg 한 곳이다.'
one "$WHOLE" "$SELF" "self-filter-gone: 파일에 「지휘자는 스스로 거르지 않는다」 문장이 한 번"
one "$ANS" "$SELF" "self-filter-gone: 그 문장이 ### 이미 답한 것 에"
zero "$WHOLE" '같은 대상에 전에 물은 것이 있어도 질문은 띄운다' "self-filter-gone 음성: 「있어도 질문은 띄운다」 가 없다(양성 짝: 스스로 거르지 않는다 문장)"
zero "$WHOLE" '돌아온 질문은 거르지 않는다' "self-filter-gone 음성: 「돌아온 질문은 거르지 않는다」 가 없다(양성 짝: 스스로 거르지 않는다 문장)"
zero "$WHOLE" '### 같은 대상에 전에 물은 것' "self-filter-gone 음성: 손 절차 절 머리가 없다(양성 짝: ### 이미 답한 것 머리)"

# report-only-wrong-list (AC15)
one "$REPORT" '`이미 「잘못 골랐다」 답이 있어 거른 질문:`' "report-only-wrong-list: 마지막 보고에 「잘못 골랐다」 로 거른 목록"
zero "$SF" '`이미 답한 질문이라 거른 질문:`' "report-only-wrong-list 음성: 보내는 글이 「이미 답한 질문」 목록을 싣게 하지 않는다(양성 짝: 「잘못 골랐다」 목록)"
one "$WRONG" '- 담당자 보고에 `이미 「잘못 골랐다」 답이 있어 거른 질문:` 목록이 있으면 그 질문마다 「앞서 잘못 골랐다고 답한 것이 아직 그대로다」 로 보이고 같은 행선을 적용한다 — 새로 나온 「잘못 골랐다」 가 없어도 같다.' "report-only-wrong-list: 머지 앞 행선이 그 목록을 읽는다"

# pre-merge-file (AC21 · Q2 고치면 · Q3 세지 않는다)
COPY="$(lead "$SF" '끝내기 전에')"
assert_contains "$COPY" 'findings-pre-merge.yaml' "pre-merge-file: 합쳐지기 전 지적 목록 파일을 보관 폴더로 옮긴다"
assert_contains "$COPY" '<보관 폴더> 로 셸 복사한다' "pre-merge-file: 옮기는 길은 셸 복사"
for lit in '세션 폴더의 findings-pre-merge.yaml' '묶음(막는 지적 · 제안 · 낮춘 지적)' '쉬운 한 문장(`plain`, 없으면 `summary`)' \
           '막는 지적엔 고치는 법(`proposed_fix`)의 첫 문장' '낮춘 지적엔 원래 심각도(`lowered_from`)와 낮춘 이유(`lowered_reason`)의 첫 문장' \
           '새로 깨진 테스트는 result.md 의 `### 차등 회귀` 에서 「새로 깨진 테스트: <테스트 이름>」 으로' \
           '`lowered: true` 인 항목은 낮춘 지적 묶음에만 싣는다' \
           '세션 폴더에 그 파일이 없으면 qg 의 고칠 목록(result.md 의 `### 막는 지적` · `### 제안` · `## 낮춘 지적`)에서 싣고 마지막 보고 첫머리에 「합쳐지기 전 목록 없이 실었다 — 같은 줄의 지적이 하나로 합쳐졌을 수 있다」 를 적는다'; do
  one "$LIST" "$lit" "pre-merge-file: 지적 목록 줄에 ${lit}"
done
one "$LIST" '지적이 하나도 없는 실행(합성 단계에 닿지 않아 그 파일이 없는 실행)에는 「합쳐지기 전 목록 없이 실었다」 줄을 적지 않는다 — 합쳐졌을 지적이 없다' "pre-merge-file(D31): 지적이 하나도 없는 실행에는 합쳐지기 전 목록 없이 실었다 줄을 적지 않는다"
assert_contains "$REPORT" '위 지적 목록' "pre-merge-file: 마지막 보고가 위 지적 목록을 싣는다"
one "$RET" '지적마다의 처리는 합쳐지기 전 지적 목록 파일(`findings-pre-merge.yaml`)의 항목 하나를 단위로 센다' "pre-merge-file: 되돌리기가 합쳐지기 전 목록의 항목 하나를 단위로 센다"
one "$RET" '그 파일 없이 qg 의 고칠 목록에서 실었으면' "pre-merge-file(Q2): 파일 없이 실은 때를 가른다"
one "$RET" '그 목록의 행 하나를 단위로 센다' "pre-merge-file(Q2): 그때는 그 목록의 행 하나를 단위로 센다"
zero "$WHOLE" '합성 표가 합치기 전의 목록' "pre-merge-file 음성: 출처 없는 「합성 표가 합치기 전의 목록」 이 없다(양성 짝: findings-pre-merge.yaml 줄)"
zero "$WHOLE" '합성 표가 한 행으로 합친 지적은' "pre-merge-file 음성: 담당자가 합친 행을 풀어 세던 옛 문장이 없다(양성 짝: 항목 하나를 단위로 센다)"

# degrade-lines-verbatim (AC16 담당자 쪽)
one "$REPORT" 'qg 가 무엇이 빠지거나 줄어든 채 돌았다고 알린 줄(넘겨받은 답을 읽지 못함 · 리뷰어나 codex 가 돌지 못함 · 재비판이 돌지 못함 같은 줄)과 의도 점검이 원문이나 로드맵 없이 돌았다는 줄(「원문 없음 — <사유>」 · 「로드맵 없음 — <사유>」)을 글자 그대로' "degrade-lines-verbatim(D34): 마지막 보고가 빠진 채 돈 알림 줄과 원문 없음 · 로드맵 없음 줄을 글자 그대로 싣는다"
zero "$REPORT" '재비판이 돌지 못함 같은 줄)을 글자 그대로' "degrade-lines-verbatim(D34) 음성: 원문 없음 · 로드맵 없음 줄을 빼던 옛 끝이 없다(양성 짝: 위 줄)"
# D34 결합 — 화면에 남기는 두 줄의 머리는 qg 의 intent_origin.py 가 내는 글자다
IO="$(cat "$ROOT/plugins/quality-gates/scripts/intent_origin.py")"
one "$IO" 'origin = "원문 없음 — " + reason' "degrade-lines-verbatim(D34) 결합: 「원문 없음 — <사유>」 는 intent_origin.py 가 내는 글자다"
one "$IO" 'line = "로드맵 없음 — " + reason' "degrade-lines-verbatim(D34) 결합: 「로드맵 없음 — <사유>」 는 intent_origin.py 가 내는 글자다"

# asked-then-recheck (AC22)
one "$RET" '구현이 끝난 머지 전 에픽을 이름으로 청해 본 리뷰(`asked`)가 막는 지적을 내 되돌린 뒤의 좁은 재리뷰는 `recheck-pr<번호>` 로 보내고 그 PR 의 「두 번까지」 에 센다. 그 뒤 자동 머지 앞 리뷰는 `premerge-pr<번호>` 로 평소대로 한 번 보낸다 — 이름으로 청한 리뷰는 그 횟수에 세지 않는다.' "asked-then-recheck: 이름으로 청한 리뷰 뒤의 좁은 재리뷰와 자동 머지 앞 리뷰의 자리 글자"

# recheck-intent-answered (§5 지휘 절차에서 바뀌는 것)
RI="$(lead "$RET" '- **좁은 재리뷰의 의도 점검.**')"
[ -n "$RI" ] && ok "좁은 재리뷰의 의도 점검 불릿을 읽었다" || no "좁은 재리뷰의 의도 점검 불릿이 없다 — 아래 단언이 공허하다"
one "$RI" '호출 줄은 첫 리뷰와 같은 꼴이라(`--answered` 포함)' "recheck-intent-answered: 좁은 재리뷰도 --answered 를 붙인 같은 꼴"
one "$RI" '근거가 같으면 그 질문은 돌아오지 않는다' "recheck-intent-answered: 같은 의심 · 의도다 · 근거가 같으면 그 질문은 돌아오지 않는다"
zero "$WHOLE" '다시 묻지 않는다' "recheck-intent-answered 음성: 금지 낱말이 없다(양성 짝: 위 줄)"
zero "$WHOLE" '호출 줄에 인자를 더하지 않으므로' "recheck-intent-answered 음성: 인자를 더하지 않는다던 옛 문장이 없다(양성 짝: --answered 포함)"

# 화면의 틀(Task 13) — 맥락 머리 · 질문 블록 · 결과 글 · 기록 틀 3판
RES="$(part '### 결과 글')"
ASK="$(part '## 묻기')"
REC="$(part '### 기록 파일')"
for pair in "결과 글:$RES" "묻기:$ASK" "기록 파일:$REC"; do
  [ -n "${pair#*:}" ] && ok "절 본문을 읽었다: ${pair%%:*}" || no "절 본문이 비었다 — 아래 단언이 공허하다: ${pair%%:*}"
done
# next_line <글> <머리> — 줄 첫머리가 머리인 첫 줄의 바로 다음 줄(빈칸을 떼지 않는다)
next_line() { printf '%s\n' "$1" | awk -v p="$2" 'hit { print; exit } index($0, p) == 1 { hit = 1 }'; }
# heads <글> <머리> — 줄 첫머리가 머리인 줄의 수
heads() { printf '%s\n' "$1" | awk -v p="$2" 'index($0, p) == 1 { c++ } END { print c + 0 }'; }

# context-head (AC1)
HEAD4='<대상 이름> — <자리의 쉬운 이름> 리뷰
이 에픽이 하기로 한 것: <로드맵 에픽 블록의 의도 줄 그대로>
결과: <막는 지적 n개 · 제안 n개 · 낮춘 지적 n개 | 막는 지적 없음 · …>
물을 것: <n개 | 없음>[ · 전에 답해 묻지 않은 것 <m>개]'
CH="$(fenced "$RES" '<자리의 쉬운 이름> 리뷰')"
assert_eq "$CH" "$HEAD4" "context-head: 결과 글의 맥락 머리 펜스가 네 줄 그대로"
for i in 2 3 4; do
  case $i in 2) want='이 에픽이 하기로 한 것:' ;; 3) want='결과:' ;; 4) want='물을 것:' ;; esac
  got="$(printf '%s\n' "$CH" | awk -v n="$i" 'NR == n')"
  case "$got" in "$want"*) ok "context-head: ${i}째 줄이 ${want} 로 시작" ;; *) no "context-head: ${i}째 줄이 ${want} 로 시작하지 않는다(${got:-없음})" ;; esac
done
one "$WHOLE" '<대상 이름> — <자리의 쉬운 이름> 리뷰' "context-head: 맥락 머리 펜스가 파일에 한 번"
one "$ASK" '`### 결과 글` 의 맥락 머리 아래에' "context-head: 묻기의 질문 블록이 결과 글의 맥락 머리를 가리킨다"
one "$WHOLE" '로드맵 에픽 블록의 `- 의도:` 줄을 글자 그대로 옮긴다' "context-head: 의도 줄을 글자 그대로 옮긴다"
EASY="$(lead "$RES" '- **자리의 쉬운 이름**')"
in_order "$EASY" "context-head: 자리의 쉬운 이름 다섯이 한 불릿에" \
  '`spec` 은 「설계 승인 앞」' '`premerge` 는 「머지 앞」' '`recheck` 는 「머지 앞 — 고친 부분만」' '`end` 는 「로드맵 끝」' '`asked` 는 「이름으로 청함」'
one "$RES" '로드맵 리뷰면 머리 낱말을 「이 로드맵이 하기로 한 것」 으로 바꾸고' "context-head: 로드맵 리뷰의 머리 낱말"
one "$RES" '판정 줄의 수는 같은 줄의 지적을 합친 뒤의 수라 쓰지 않는다' "context-head: 결과 개수는 판정 줄 수가 아니다"
one "$RES" '「막는 지적 n개(새로 깨진 테스트 k개 포함)」' "context-head: 새로 깨진 테스트를 막는 지적 수에 넣는 꼴"

# question-block (AC2)
QBLOCK='질문 <n> — <질문 문장>
  왜 묻나: <why>
  <「여기는 직접 확인해 보세요 — …」 줄 — 질문 글에 그 표지가 있을 때만>

자세히: <기록 파일 또는 보관 파일의 경로>
답은 qg 판정을 바꾸지 않는다. 이유를 남기려면 직접 입력 칸에 「의도다 — 이유」 처럼 쓴다.'
assert_eq "$(fenced "$ASK" '왜 묻나: <why>')" "$QBLOCK" "question-block: 묻기의 질문 블록 펜스가 그대로"
one "$WHOLE" '질문 <n> — <질문 문장>' "question-block: 질문 블록 펜스가 파일에 한 번"
for rule in '- 왜 묻나 — 그 항목의 `why` 를 그대로 쓴다. `why` 가 `-` 면 `왜 묻나: 리뷰어가 적지 않았다` 로 쓴다 — 줄을 빼지 않는다.' \
            '`asked_before` 의 넷째 칸이 `근거가 달라짐` 일 때 `전에 「<답>」 라고 답하셨는데(<날짜>) 이번에는 <새로 보인 것> 가 보였다. ` 를,' \
            '`고친 뒤에도 보임` 일 때 `전에 「잘못 골랐다」 라고 답하셨다(<날짜>) — 고친 뒤에도 같은 의심이 보인다. ` 를 붙인다.'; do
  one "$ASK" "$rule" "question-block: 왜 묻나 규칙 — ${rule}"
done
one "$ASK" '`<답>` 은 `asked_before` 의 첫째 칸, `<날짜>` 는 둘째 칸을 있는 그대로 쓴다.' "question-block: 날짜는 asked_before 둘째 칸 그대로"
one "$ASK" '`<새로 보인 것>` 은 `changed_observation` 의 첫 항목이다 — 스크립트가 옮긴 글이고 짓거나 줄이지 않는다.' "question-block: 새로 보인 것은 changed_observation 첫 항목"
HIDE="$(lead "$ASK" '- 화면에 싣지 않는 것')"
in_order "$HIDE" "question-block: 화면에 싣지 않는 것 다섯이 한 불릿에" '의심하는 인용' '근거 줄' '근거의 종류' '정체' '전에 물은 것의 질문 글'
zero "$WHOLE" 'intent-critic 은 의도대로 만들었는지가 아니라' "question-block 음성: 옛 고정 문장 첫째가 없다(양성 짝: 질문 블록 끝 줄)"
one "$WHOLE" '이유를 남기려면 직접 입력 칸에' "question-block: 이유 남기는 안내가 파일에 한 번"
assert_eq "$(heads "$WHOLE" '이유를 남기려면')" "0" "question-block 음성: 이유 남기는 안내가 홀로 선 줄로 없다(양성 짝: 끝 줄)"
assert_eq "$(heads "$WHOLE" '답은 qg 판정을 바꾸지 않는다. 이유를 남기려면 직접 입력 칸에 「의도다 — 이유」 처럼 쓴다.')" "1" "question-block: 그 안내는 끝 줄 안에만"
one "$ASK" '`자세히` 줄의 경로는 기록 파일에 그 리뷰의 `## 질문` 절이 이미 있으면' "question-block: 자세히 경로는 기록 파일에 그 리뷰의 질문 절이 있을 때만 기록 파일"
one "$ASK" '머리만 먼저 커밋된 기록 파일은 이미 있는 기록 파일로 치지 않는다' "question-block: 머리만 커밋된 기록 파일은 치지 않는다"
zero "$WHOLE" '- 근거로 본 것(' "question-block 음성: 옛 앞 글 틀의 근거 줄이 없다(양성 짝: 질문 블록 펜스)"

# result-text (AC3)
RTEXT='<맥락 머리 네 줄>
다음: <지금 일어나는 일 한 문장>

막는 지적
1. <그 지적의 쉬운 한 문장> (<파일>)
   고치는 법: <고치는 법의 첫 문장>
제안
3. <그 지적의 쉬운 한 문장> (<파일>)
낮춘 지적
6. <그 지적의 쉬운 한 문장> (<파일>) — 원래 <심각도>, 낮춘 이유: <한 구절>
자세히: <보관 폴더의 result.md 경로>'
assert_eq "$(fenced "$RES" '다음: <지금 일어나는 일 한 문장>')" "$RTEXT" "result-text: 결과 글 펜스가 그대로"
one "$WHOLE" '다음: <지금 일어나는 일 한 문장>' "result-text: 결과 글 펜스가 파일에 한 번"
for lit in '번호는 세 묶음을 이어서 매긴다' '`plain` 칸이고, 그 칸이 없는 지적은 `summary` 칸이다' '「새로 깨진 테스트: <테스트 이름>」' \
           '낮춘 이유 한 구절은 `lowered_reason` 의 첫 문장' \
           '「막는 지적을 구현 담당자에게 돌려보냈다 — 고친 부분만 다시 본다」, 「막는 지적이 없어 머지 전 확인으로 간다」, 「아래 질문 2개를 먼저 묻는다」' \
           '낮춘 지적은 낮춘 지적 묶음에만 한 번 싣고 제안 묶음과 제안 수에는 세지 않는다' \
           '고칠 목록의 `### 제안` 에 든 `(lowered)` 줄도 제안으로 세지 않는다' \
           '지적도 질문도 없으면 맥락 머리 네 줄 · 「다음」 줄과 끝의 `자세히: <보관 폴더의 result.md 경로>` 한 줄이다' \
           '지적이 없고 질문만 있는 리뷰는 맥락 머리 뒤에 바로 `## 묻기` 의 질문 블록이 온다' \
           '한 메시지에 결과 글을 먼저, 질문 블록을 뒤에 싣는다 — 맥락 머리는 한 번만 쓴다'; do
  one "$RES" "$lit" "result-text: ${lit}"
done
one "$LIST" '그때 `### 제안` 의 `(lowered)` 줄은 제안 묶음에 싣지 않는다' "result-text(Q3): 고칠 목록에서 실을 때도 낮춘 줄을 제안 묶음에 싣지 않는다"
# lowered-left-line (D35) — 낮춘 지적 묶음이 있을 때만 그 아래 한 줄. 펜스(설계 §3 그대로) 밖의 불릿이다
one "$RES" '- 낮춘 지적 묶음이 있으면 그 묶음의 마지막 줄 바로 아래에 「낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다」 한 줄을 글자 그대로 싣는다' "lowered-left-line(D35): 낮춘 지적 묶음의 마지막 줄 바로 아래에 그 한 줄"
one "$RES" '「그대로 둔다」 로 답했다. 낮춘 지적이 없으면 이 줄도 싣지 않는다.' "lowered-left-line(D35): 낮춘 지적이 없으면 그 줄도 없다"
one "$WHOLE" '낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다' "lowered-left-line(D35): 그 문장은 파일에 한 번 — 결과 글의 불릿에만"
zero "$(fenced "$RES" '다음: <지금 일어나는 일 한 문장>')" '낮춘 대로 뒀다' "lowered-left-line(D35) 음성: 결과 글 펜스에는 그 줄이 없다 — 낮춘 지적 없는 리뷰에도 실리지 않게(양성 짝: 위 불릿)"
zero "$WHOLE" '「낮춘 지적」 표를 빠짐없이' "result-text 음성: 옛 낮춘 지적 표가 없다(양성 짝: 결과 글 펜스)"
one "$RET" '- **낮춘 지적은 결과 글의 낮춘 지적 묶음에 보이고**(위 `### 결과 글`)' "result-text: 되돌리기가 결과 글의 낮춘 지적 묶음을 가리킨다"
one "$(part '### 보내기')" '화면의 꼴은 아래 `### 결과 글` 이다.' "result-text: 돌아오면 보이는 문단이 결과 글을 가리킨다"

# result-line-cases (AC4 · Q1)
one "$RES" '결과 줄 끝에 「 · 인증 못 함(<그 사유 글자 그대로>)」 를 붙인다' "result-line-cases: not-certified 면 인증 못 함"
one "$RES" '결과 줄 끝에 「 · 의도 점검은 셀 수 없음(<사유>)」 를 붙인다' "result-line-cases(Q1): 의도 점검만 읽지 못하면 개수 뒤에 붙인다"
one "$RES" '결과 파일을 옮기지 못함 · 판을 읽지 못함 · 보낸 범위의 것이 아님' "result-line-cases(Q1): 의도 점검만 읽지 못한 세 경우"
one "$RES" '이 꼬리는 담당자 보고에 지적 목록이 온 리뷰와, 담당자가 돌아오지 않았어도 보관 폴더의 파일에서 지적을 다시 실은 리뷰(`### 이미 보낸 것` 의 5 의 첫 갈래)에만 붙는다' "result-line-cases(D30 · D33): 의도 점검 꼬리는 지적 목록이 온 리뷰와 보관 파일에서 다시 실은 돌아오지 못한 리뷰에만"
one "$RES" '담당자가 돌아오지 않았고 보관 폴더에 `## 판정` 절이 있는 `result.md` 도 없거나(`### 이미 보낸 것` 의 5 의 둘째 갈래), 돌아왔어도 qg 가 끝까지 돌지 못해 보고에 지적 목록이 없으면(보고 첫머리의 「지적 목록 없음 — …」 줄) 결과 줄 전체를 「셀 수 없음 — <그 자리에서 지휘자가 보이는 사유 문장 그대로>」 로 쓴다' "result-line-cases(D30 · D33 · D39): 돌아오지 않았고 판정 절이 있는 result.md 도 없거나 지적 목록이 없으면 결과 줄 전체가 셀 수 없음"
zero "$WHOLE" '다시 실을 파일도 없거나' "result-line-cases(D39) 음성: 파일이 있기만 하면 다시 싣는다고 읽히던 옛 조건이 없다(양성 짝: 판정 절이 있는 result.md 도 없거나)"
zero "$WHOLE" '이 꼬리는 담당자 보고에 지적 목록이 온 리뷰에만 붙는다' "result-line-cases(D33) 음성: 돌아오지 못한 리뷰를 꼬리에서 빼던 옛 문장이 없다(양성 짝: 위 줄)"
zero "$WHOLE" '담당자가 돌아오지 않았거나(`### 이미 보낸 것` 의 5)' "result-line-cases(D33) 음성: 돌아오지 못한 리뷰를 늘 결과 줄 전체 셀 수 없음으로 쓰던 옛 문장이 없다(양성 짝: 5 의 둘째 갈래)"
one "$RES" '지적 목록 없이 「막는 지적 없음」 으로 쓰지 않는다' "result-line-cases(D30): 지적 목록 없이 막는 지적 없음으로 쓰지 않는다"
zero "$WHOLE" '로 쓰는 것은 담당자가 돌아오지 않은 리뷰' "result-line-cases(D30) 음성: 줄 전체 셀 수 없음을 돌아오지 않은 리뷰로만 좁힌 옛 문장이 없다(양성 짝: 지적 목록이 없으면 결과 줄 전체)"
zero "$WHOLE" '지적 목록도 없다)뿐이다' "result-line-cases(D30) 음성: 옛 「…뿐이다」 꼬리가 없다(양성 짝: 지적 목록이 없으면 결과 줄 전체)"
one "$RES" '두 경우 모두 「물을 것」 줄은 싣지 않는다' "result-line-cases: 두 경우 모두 물을 것 줄이 없다"
# back-no-file-split (D30) — 돌아왔을 때 1 이 지적 목록이 왔는가로 두 갈래
one "$BACK" '결과 줄(위 `### 결과 글`)은 지적 목록이 왔는가로 가른다' "back-no-file-split(D30): 옮겨진 파일이 없을 때 결과 줄을 지적 목록이 왔는가로 가른다"
one "$BACK" '담당자 보고에 지적 목록이 왔으면(지적이 0개인 목록도 온 것이다) 지적 개수를 그대로 쓰고 결과 줄 끝에 「 · 의도 점검은 셀 수 없음(<사유>)」 를 붙인다' "back-no-file-split(D30): 지적 목록이 왔으면 개수 뒤에 의도 점검 꼬리"
one "$BACK" '보고 첫머리에 「지적 목록 없음 — …」 줄이 있으면(qg 가 끝까지 돌지 못함) 결과 줄 전체를 「셀 수 없음 — <그 자리에서 지휘자가 보이는 사유 문장 그대로>」 로 쓴다 — 「막는 지적 없음」 으로 쓰지 않는다' "back-no-file-split(D30): 지적 목록이 없으면 결과 줄 전체가 셀 수 없음"
b1="$(printf '%s\n' "$BACK" | grep -nF '1. 옮겨진 파일이 없으면 ' | head -1 | cut -d: -f1)"
b1a="$(printf '%s\n' "$BACK" | grep -nF '담당자 보고에 지적 목록이 왔으면(' | head -1 | cut -d: -f1)"
b1b="$(printf '%s\n' "$BACK" | grep -nF '보고 첫머리에 「지적 목록 없음 — …」 줄이 있으면' | head -1 | cut -d: -f1)"
b2="$(printf '%s\n' "$BACK" | grep -nF '2. `contract` 가 ' | head -1 | cut -d: -f1)"
if [ -n "$b1" ] && [ -n "$b1a" ] && [ -n "$b1b" ] && [ -n "$b2" ] && [ "$b1" -lt "$b1a" ] && [ "$b1a" -lt "$b1b" ] && [ "$b1b" -lt "$b2" ]; then
  ok "back-no-file-split(D30): 두 갈래가 1 아래 · 2 앞에 이 차례로"
else
  no "back-no-file-split(D30): 두 갈래가 1 아래 · 2 앞에 있지 않다(1=${b1:-없음} · 왔음=${b1a:-없음} · 없음=${b1b:-없음} · 2=${b2:-없음})"
fi
one "$LIST" 'qg 가 끝까지 돌지 못해 지적 목록을 싣지 못하면 마지막 보고 첫머리에 「지적 목록 없음 — qg 가 끝까지 돌지 못했다(<이유>)」 를 적는다' "back-no-file-split(D30): 담당자가 목록이 없음을 보고 첫머리에 적는다(지적 0개 목록과 가른다)"

# filtered-count-and-notices (AC16)
one "$RES" '돌려주는 꼴의 `answered_filtered` 에서 오고 0 이면 붙지 않는다' "filtered-count-and-notices: 전에 답해 묻지 않은 것은 answered_filtered 에서"
one "$RES" '0 이면 붙지 않는다 — `-`(의도 점검을 건너뛰었거나 셀 수 없음)여도 붙지 않는다' "filtered-count-and-notices(통합 리뷰 F6): answered_filtered 가 - 여도 붙지 않는다"
one "$RES" '`qg-answered-notices.txt` 의 줄을 맥락 머리 바로 아래에 글자 그대로' "filtered-count-and-notices: 알림 파일의 줄을 맥락 머리 아래에"
one "$RES" '빠지거나 줄어든 채 돌았다고 알리는 줄과 의도 점검이 원문이나 로드맵 없이 돌았다는 줄(「원문 없음 — <사유>」 · 「로드맵 없음 — <사유>」)도 같은 자리에' "filtered-count-and-notices(D34): 빠진 채 돈 알림 줄과 원문 없음 · 로드맵 없음 줄도 같은 자리에"
zero "$RES" '빠지거나 줄어든 채 돌았다고 알리는 줄도 같은 자리에' "filtered-count-and-notices(D34) 음성: 원문 없음 · 로드맵 없음 줄을 빼던 옛 문장이 없다(양성 짝: 위 줄)"

# record-template-3 (AC17 · Q5)
TPL="$(fenced "$REC" 'type: roadmap-review')"
[ -n "$TPL" ] && ok "record-template-3: 기록 틀 펜스를 읽었다" || no "record-template-3: 기록 틀 펜스가 없다 — 아래 단언이 공허하다"
for k in 'contract: 3' '- 왜 묻나: <why>' '- 전에 한 답: <asked_before 그대로 | 없음>' '- 행선: <이 에픽 안에서 고친다 | 새 일의 씨앗 | 재분해 신호' \
         '- 달라진 관찰:' '- 질문: <question>' '- 답: <의도다 |' '- 답 원문: <직접 쓴 글 그대로 | ->'; do
  assert_eq "$(heads "$TPL" "$k")" "1" "record-template-3: 줄 첫머리 ${k} 가 한 번"
done
case "$(next_line "$TPL" '- 질문:')" in '- 왜 묻나:'*) ok "record-template-3: 왜 묻나 줄이 질문 줄 바로 다음" ;; *) no "record-template-3: 질문 줄 다음이 왜 묻나 줄이 아니다" ;; esac
case "$(next_line "$TPL" '- 전에 한 답:')" in '- 달라진 관찰:'*) ok "record-template-3(Q5): 달라진 관찰 줄이 전에 한 답 줄 바로 다음" ;; *) no "record-template-3(Q5): 전에 한 답 줄 다음이 달라진 관찰 줄이 아니다" ;; esac
case "$(next_line "$TPL" '- 달라진 관찰:')" in '  <changed_observation'*) ok "record-template-3(Q5): 달라진 관찰 아래 두 칸 들여 쓴 changed_observation 줄" ;; *) no "record-template-3(Q5): 달라진 관찰 아래에 두 칸 들여 쓴 changed_observation 줄이 없다" ;; esac
case "$(next_line "$TPL" '- 답:')" in '- 행선:'*) ok "record-template-3: 행선 줄이 답 줄 바로 다음" ;; *) no "record-template-3: 답 줄 다음이 행선 줄이 아니다" ;; esac
zero "$WHOLE" '- 같은 대상에 전에 물은 것:' "record-template-3 음성: 옛 「같은 대상에 전에 물은 것」 줄이 없다(양성 짝: 전에 한 답 줄)"
one "$REC" '`- 달라진 관찰:` 줄과 그 아래 두 칸 들여 쓴 줄은 근거가 달라져 다시 물은 질문' "record-template-3(Q5): 달라진 관찰은 근거가 달라져 다시 물은 질문에만"
# record-route-required — 「잘못 골랐다」 의 행선 줄은 반드시 적고 값은 셋 가운데 하나(없으면 기록 파일 전체를 읽지 못한다)
one "$REC" '「잘못 골랐다」 인 질문에는 반드시 적는다 — 값은 「이 에픽 안에서 고친다」 · 「새 일의 씨앗」 · 「재분해 신호」 가운데 하나를 글자 그대로 쓰고, 없거나 다른 값이면 `qg_answered.py` 가 그 기록 파일 전체를 읽지 못한 기록으로 센다' "record-route-required: 잘못 골랐다의 행선 줄은 반드시 · 값은 셋 가운데 하나 · 없으면 그 기록 파일 전체를 읽지 못한다"
one "$REC" '`- 질문:` · `- 답:` · `- 답 원문:` 줄의 이름과 자리 글자는 바꾸지 않는다' "record-template-3: 걸음 5 가 읽는 줄 이름은 그대로"
one "$REC" '2판 기록 파일(이 줄들이 없는 지난 기록)은 고치지 않는다 — `qg_answered.py` 가 그대로 읽는다' "record-template-3: 지난 2판 기록은 고치지 않고 qg_answered.py 가 읽는다"
one "$REC" '- `- 답 원문:` 이 여러 줄이면 첫 줄은 그 줄에 쓰고 둘째 줄부터 두 칸 들여 쓴다(관찰 줄과 같은 꼴)' "record-template(R9 AC15): 여러 줄 답 원문은 둘째 줄부터 두 칸 들여 쓴다"
one "$REC" '줄머리가 `## ` 인 답 줄도 들여 쓰면 질문 절을 끊지 않는다' "record-template(R9 AC15): 줄머리 ## 인 답 줄도 들여 쓰면 절을 끊지 않는다"
one "$REC" '- `- 답한 때:` 는 `YYYY-MM-DD HH:MM` 이나 `-` 로만 쓴다' "record-template(R9 AC30): 답한 때의 꼴"
one "$REC" '같은 이름이 쓰는 기록 브랜치나 기본 브랜치(origin/HEAD)에 이미 있으면 끝에 -2, -3 … 을 붙인다 — 두 자리를 모두 본다' "record-template(R9 AC15): 이름 번호는 쓰는 기록 브랜치와 기본 브랜치를 모두 본다"
zero "$WHOLE" '`- 답:` 줄을 자리 글자로 찾아 읽는다' "record-template(R9) 음성: 승인 기록 다시 보이기가 기록 파일의 답 줄을 찾아 읽던 옛 문장이 없다(양성 짝: render --kind approval)"
# answer-label-only (통합 리뷰 F2) — 직접 쓴 답은 `- 답:` 에 라벨만 · 다섯 값 밖이면 알림
one "$REC" '사용자가 직접 입력 칸에 쓴 답은 `- 답:` 에 그 라벨만 쓰고 쓴 글 전부는 `- 답 원문:` 에 적는다' "answer-label-only: 직접 쓴 답은 답 줄에 라벨만 · 쓴 글은 답 원문 줄에"
one "$REC" '다섯 값 밖이면 `qg_answered.py` 가 그 질문을 넘기지 않고 알림 한 줄을 남긴다' "answer-label-only: 다섯 값 밖인 답은 넘기지 않고 알림 한 줄"
one "$REC" '결과 파일의 글 칸은 글자 그대로 옮긴다. 사용자가 직접 쓴 답도 `- 답 원문:` 에 글자 그대로 적는다. 지휘자가 손으로 쓴다.' "answer-label-only(낱말): 직접 쓴 답을 글자 그대로 적는 줄은 답 원문 줄이다"
zero "$WHOLE" '사용자가 직접 쓴 답도 글자 그대로 적는다' "answer-label-only(낱말) 음성: 어느 줄인지 말하지 않던 옛 문장이 없다(양성 짝: 위 줄)"
one "$RES" '열쇠가 같은데 내용이 다른 기록 · 답이 틀의 값 밖이라 넘기지 않은 질문)이다' "answer-label-only: 결과 글이 보이는 알림에 틀 밖의 답이 든다"
one "$ANS" '열쇠가 같은데 내용이 다른 기록 · 답이 틀의 값 밖이라 넘기지 않은 질문)은 알림 파일에' "answer-label-only: 이미 답한 것의 알림 목록에 틀 밖의 답이 든다"
zero "$WHOLE" '열쇠가 같은데 내용이 다른 기록)' "answer-label-only 음성: 알림을 둘로만 적던 옛 괄호가 없다(양성 짝: 위 두 줄)"

# reenter-without-report (통합 리뷰 F1 · D33 · 재리뷰 N1) — 보고 없이 다시 들어오면 보관 폴더의 합쳐지기 전 목록에서 다시 싣는다.
# 그 규칙은 갈래 목록 아래 한 문단에 살고 갈래 3 · 4 · 5 가 그 문단을 가리킨다(갈래는 처음 맞는 줄대로라 4 에만 두면 3 · 5 가 비껴 간다).
RE="$(lead "$SENT" '**보고 없이 다시 들어왔을 때.**')"
RE3="$(lead "$SENT" '3. 묻는 중 — ')"
RE4="$(lead "$SENT" '4. 결과가 왔다 — ')"
RE5="$(lead "$SENT" '5. 돌아오지 못한 리뷰 — ')"
RE5A="$(lead "$SENT" '- 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있으면')"
RE5B="$(lead "$SENT" '- 그런 `result.md` 가 없으면')"
for pair in "다시 싣는 문단:$RE" "갈래 3:$RE3" "갈래 4:$RE4" "갈래 5:$RE5" "갈래 5 의 첫 갈래:$RE5A" "갈래 5 의 둘째 갈래:$RE5B"; do
  [ -n "${pair#*:}" ] && ok "reenter-without-report: 이미 보낸 것의 줄을 읽었다: ${pair%%:*}" || no "reenter-without-report: 이미 보낸 것의 줄이 없다 — 아래 단언이 공허하다: ${pair%%:*}"
done
for lit in '담당자 마지막 보고가 대화에 없이 다시 들어왔으면(압축 · 새 세션 뒤) — 갈래 3 · 4 · 5 어느 쪽이든 — 맥락 머리 결과 줄(`### 결과 글`)의 개수와 지적 목록(막는 지적은 원문까지)을 그 폴더의 `findings-pre-merge.yaml` 에서 보내는 글의 `지적 목록:` 규칙과 같은 꼴로 다시 싣는다' \
           '새로 깨진 테스트는 그 폴더의 `result.md` 의 `### 차등 회귀` 에서 싣는다' \
           '그 파일이 없으면 그 폴더의 `result.md` 의 고칠 목록에서 싣고 「합쳐지기 전 목록 없이 실었다 — 같은 줄의 지적이 하나로 합쳐졌을 수 있다」 를 보인다' \
           '다시 싣는 것은 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있을 때뿐이다 — 그 폴더의 `result.md` 에 `## 판정` 절이 없거나(qg 가 끝까지 돌지 못했다 — `findings-pre-merge.yaml` 이 남았어도 판정 앞에서 멈춘 실행이다) `result.md` 가 없으면(끝까지 돌았는지 알 수 없다) 개수를 쓰지 않고 결과 줄 전체를 「셀 수 없음 — <사유>」 로 쓴다 — 지적 목록 없이 「막는 지적 없음」 으로 쓰지 않는다' \
           '머지 앞 자리에서는 이 문단을 `next` 가 낸 할 일 앞에 쓴다 — 막는 지적의 원문은 `back` 이 이미 상태 파일에 옮겼으니 다시 적지 않는다'; do
  one "$RE" "$lit" "reenter-without-report: 다시 싣는 문단에 ${lit}"
done
in_order "$RE" "reenter-without-report: 합쳐지기 전 목록 → result.md → 셀 수 없음 차례" \
  '그 폴더의 `findings-pre-merge.yaml` 에서' '그 파일이 없으면 그 폴더의 `result.md`' '다시 싣는 것은 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있을 때뿐이다'
# 다시 싣기는 「파일이 있나」 가 아니라 판정 절이 있는 result.md 로 가른다(재리뷰 2회차 M1 · D39) — qg 는 시작 때 머리만 든 result.md 를 만들고 절은 끝에서 붙인다
zero "$WHOLE" '둘 다 없으면 결과 줄 전체를' "reenter-finished-only(D39) 음성: 두 파일이 모두 없을 때만 셀 수 없음이던 옛 조건이 없다(양성 짝: 판정 절이 있는 result.md 가 있을 때뿐)"
zero "$WHOLE" '`findings-pre-merge.yaml` 이나 `result.md` 가 있으면' "reenter-finished-only(D39) 음성: 파일이 있기만 하면 다시 싣던 갈래 5 의 옛 조건이 없다(양성 짝: 판정 절이 있는 result.md 가 있으면)"
one "$WHOLE" '`지적 목록:` 규칙과 같은 꼴로 다시 싣는다' "reenter-without-report: 다시 싣는 규칙은 파일에 한 번 — 그 문단에만"
# 갈래 3 · 4 는 그 문단을 가리키기만 한다 — 다시 싣는 글자는 갈래 줄에 없다
PTR='담당자 마지막 보고가 대화에 없으면 결과 줄과 지적 목록은 아래 「보고 없이 다시 들어왔을 때」 대로 싣는다.'
one "$RE3" "$PTR" "reenter-without-report(N1): 갈래 3(묻는 중)이 그 문단을 가리킨다"
one "$RE4" "$PTR" "reenter-without-report(N1): 갈래 4(결과가 왔다)가 그 문단을 가리킨다"
for gone in 'findings-pre-merge.yaml' '합쳐지기 전 목록 없이' '인증 못 함' '셀 수 없음' 'PR 본문'; do
  zero "$RE4" "$gone" "reenter-without-report(N1) 음성: 갈래 4 줄에 다시 싣는 글자 「${gone}」 가 없다(양성 짝: 다시 싣는 문단)"
done
assert_eq "$RE4" "4. 결과가 왔다 — 그 폴더 안에 \`intent-return.md\` 가 있으면 그 파일로 \`## 돌아왔을 때\` 를 잇는다. ${PTR}" "reenter-without-report(N1): 갈래 4 는 처음 한 문장과 가리키는 한 문장뿐"
# 갈래 5 를 둘로 — `## 판정` 절이 있는 result.md 가 남았으면 다시 싣고 의도 점검 꼬리, 그런 result.md 가 없으면 결과 줄 전체 셀 수 없음(D39)
one "$RE5" '결과 줄은 그 폴더에 남은 파일로 가른다.' "reenter-without-report(N1): 갈래 5 가 결과 줄을 남은 파일로 가른다"
one "$RE5A" '아래 「보고 없이 다시 들어왔을 때」 대로 지적을 다시 싣고 결과 줄 끝에 「 · 의도 점검은 셀 수 없음(<사유>)」 를 붙인다 — `## 돌아왔을 때` 의 1 의 첫 갈래와 같은 쪽이고, `<사유>` 는 위에서 보인 줄 그대로다.' "reenter-without-report(N1 · D33 · D39): 판정 절이 있는 result.md 가 남은 돌아오지 못한 리뷰는 다시 싣고 의도 점검 꼬리"
zero "$RE5A" '머지 앞 자리면 다시 실은 막는 지적은' "reenter-without-report(R9) 음성: 갈래 5 가 머지 앞 자리를 다루지 않는다 — 머지 앞은 next 가 정한다(양성 짝: 이미 보낸 것 머리의 머지 앞 문장)"
one "$SENT" '머지 앞 자리(첫 리뷰 · 좁은 재리뷰 · 구현이 끝난 머지 전 에픽을 이름으로 청한 리뷰)는 이 절의 확인과 셈을 쓰지 않는다' "reenter-without-report(R9): 머지 앞 자리는 이미 보낸 것의 갈래 대신 next(잇는 테스트: 훑기 · mf-calls-script)"
assert_eq "$RE5B" '- 그런 `result.md` 가 없으면(`result.md` 가 없거나 `## 판정` 절이 없다 — `findings-pre-merge.yaml` 이 남았어도 같다) 결과 줄 전체를 「셀 수 없음 — <사유>」 로 쓴다.' "reenter-without-report(N1 · D39): 판정 절이 있는 result.md 가 없으면 합쳐지기 전 목록이 남았어도 결과 줄 전체가 셀 수 없음"
n5="$(printf '%s\n' "$SENT" | grep -nF '5. 돌아오지 못한 리뷰 — ' | head -1 | cut -d: -f1)"
n5a="$(printf '%s\n' "$SENT" | grep -nF -- '   - 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있으면' | head -1 | cut -d: -f1)"
n5b="$(printf '%s\n' "$SENT" | grep -nF -- '   - 그런 `result.md` 가 없으면' | head -1 | cut -d: -f1)"
nre="$(printf '%s\n' "$SENT" | grep -nF '**보고 없이 다시 들어왔을 때.**' | head -1 | cut -d: -f1)"
nnx="$(printf '%s\n' "$SENT" | grep -nF '그다음 새로 보낼지를 자리마다 가린다.' | head -1 | cut -d: -f1)"
if [ -n "$n5" ] && [ -n "$n5a" ] && [ -n "$n5b" ] && [ -n "$nre" ] && [ -n "$nnx" ] && [ "$n5" -lt "$n5a" ] && [ "$n5a" -lt "$n5b" ] && [ "$n5b" -lt "$nre" ] && [ "$nre" -lt "$nnx" ]; then
  ok "reenter-without-report(N1): 갈래 5 의 두 갈래가 5 아래 · 다시 싣는 문단이 갈래 목록 아래 · 새로 보낼지 앞"
else
  no "reenter-without-report(N1): 자리가 어긋났다(5=${n5:-없음} · 첫=${n5a:-없음} · 둘째=${n5b:-없음} · 문단=${nre:-없음} · 다음=${nnx:-없음})"
fi
# 다시 싣는 문단의 「합쳐지기 전 목록 없이 실었다」 줄은 지적이 하나도 없으면 보이지 않는다(D31 과 같은 뜻 · 재리뷰 N2)
one "$RE" '지적이 하나도 없는 실행(합성 단계에 닿지 않아 그 파일이 없는 실행)에는 이 줄을 보이지 않는다 — 합쳐졌을 지적이 없다.' "reenter-no-findings(N2 · D31): 지적이 하나도 없으면 다시 싣는 화면에도 합쳐지기 전 목록 없이 실었다 줄이 없다"
in_order "$RE" "reenter-no-findings(N2): 합쳐지기 전 목록 없이 실었다 → 지적 없으면 보이지 않음 → 판정 절이 있는 result.md 로 가르기 차례" \
  '같은 줄의 지적이 하나로 합쳐졌을 수 있다」 를 보인다.' '지적이 하나도 없는 실행' '다시 싣는 것은 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있을 때뿐이다'
# 묻기의 압축 뒤 문장도 그 문단을 가리킨다
one "$ASK" '압축이나 새 세션 뒤에는 그 줄의 보관 폴더에서 `intent-return.md` 를 다시 읽어 묻는다 — 맥락 머리의 결과 줄과 지적 목록은 `### 이미 보낸 것` 의 「보고 없이 다시 들어왔을 때」 대로 싣는다.' "reenter-without-report(N1): 묻기의 압축 뒤 문장이 다시 싣는 문단을 가리킨다"
# reenter-tail-and-notice (D33 지휘자 답) — 보고 없이 다시 실을 때 인증 못 함 꼬리의 출처와 화면의 한 줄
one "$RE" '그 폴더의 파일에서 다시 실었으면 결과 줄 끝의 「 · 인증 못 함(<사유>)」 꼬리는 그 폴더의 `result.md` 의 `## 판정` 에 있는 판정 줄에서 읽고' "reenter-tail-and-notice: 다시 실을 때 인증 못 함 꼬리는 보관한 result.md 의 판정 줄에서"
one "$RE" '맥락 머리 바로 아래에 「담당자 보고 없이 보관 파일에서 다시 실었다 — 빠진 채 돌았다는 알림은 `자세히` 의 파일에서 확인한다」 한 줄을 보인다' "reenter-tail-and-notice: 다시 실을 때 맥락 머리 아래 그 한 줄"
one "$RE" '빠진 채 돌았다는 알림 줄은 담당자 보고에만 있던 것이라 다시 짓지 않는다' "reenter-tail-and-notice: 보고에만 있던 알림 줄은 다시 짓지 않는다"
one "$WHOLE" '담당자 보고 없이 보관 파일에서 다시 실었다 — ' "reenter-tail-and-notice: 그 줄은 파일에 한 번 — 다시 싣는 문단에만"
in_order "$RE" "reenter-tail-and-notice: 셀 수 없음 갈래 → 다시 실었을 때의 꼬리 · 한 줄 → PR 본문 차례" \
  '다시 싣는 것은 그 폴더에 `## 판정` 절이 있는 `result.md` 가 있을 때뿐이다' '그 폴더의 파일에서 다시 실었으면' '머지 앞 자리에서는 이 문단을'
one "$BACK" '예외는 셋이다 — 담당자 마지막 보고 없이 다시 들어왔을 때(`### 이미 보낸 것` 의 「보고 없이 다시 들어왔을 때」)와, 사용자가 제안을 고르거나 낮춘 지적을 되올렸을 때(`## 되돌리기`), 그리고 보인 지적을 후속 PR 의 고칠 목록이나 지휘 기록에 올릴 때(`### 결과 글` 의 「보인 지적을 받는 길」 과 그 아래 두 문단)는 보관 폴더의 `findings-pre-merge.yaml` 과 보관한 `result.md` 를 읽는다 — 어느 파일에서 무엇을 읽는지는 그 자리가 적는다.' "reenter-without-report(N1 · N3): 돌아왔을 때가 보관 파일을 읽는 예외 셋을 적는다 — 다시 싣는 문단 · 고르기와 되올리기 · 후속 PR 과 지휘 기록"
zero "$WHOLE" '예외는 둘이다' "reenter-without-report 음성: 셋을 둘이라 세던 옛 낱말이 없다(양성 짝: 예외는 셋이다)"
zero "$WHOLE" '(없으면 보관한 `result.md`)을 읽는다' "back-exception-files(낱말) 음성: result.md 를 yaml 이 없을 때만 읽는다던 옛 괄호가 없다 — 다시 싣는 길은 yaml 이 있어도 result.md 를 읽는다(양성 짝: 위 줄의 「과 보관한 result.md 를 읽는다」)"
zero "$WHOLE" '이미 보낸 것` 의 4)' "reenter-without-report(N1) 음성: 다시 싣기를 갈래 4 로 가리키던 옛 괄호가 없다(양성 짝: 「보고 없이 다시 들어왔을 때」 를 가리키는 괄호)"
zero "$WHOLE" 'qg 본문을 읽지 않는다. 아래를 차례로 본다.' "reenter-without-report 음성: 예외 없이 intent-return.md 만 읽던 옛 문장이 없다(양성 짝: 예외는 셋이다)"
# carry-original-onward (재리뷰 N3 · D33 의 둘째 예외를 넓힘) — 후속 PR 의 고칠 목록 · 지휘 기록에 올리는 지적도 보관 폴더의 원문을 싣는다
ORIG='올리는 글은 그 항목의 원문을 보관 폴더의 `findings-pre-merge.yaml`(없으면 보관한 `result.md` 의 그 줄)에서 읽어 싣는다.'
RWAY="$(lead "$RES" '**보인 지적을 받는 길.**')"
RRAISE="$(lead "$RES" '사용자가 되올릴 지적을 말하면 ')"
RPRE="$(lead "$RES" '구현이 끝나기 전의 자리(')"
for pair in "보인 지적을 받는 길:$RWAY" "되올림:$RRAISE" "구현이 끝나기 전:$RPRE"; do
  [ -n "${pair#*:}" ] && ok "carry-original-onward: 결과 글의 문단을 읽었다: ${pair%%:*}" || no "carry-original-onward: 결과 글의 문단이 없다 — 아래 단언이 공허하다: ${pair%%:*}"
done
one "$RWAY" "$ORIG" "carry-original-onward(N3): 로드맵 끝 · 이름으로 청한 머지된 에픽의 후속 PR 고칠 목록에 원문을 싣는다"
one "$RRAISE" "$ORIG" "carry-original-onward(N3): 되올린 지적을 지휘 기록 · 후속 PR 에 올릴 때 원문을 싣는다"
one "$RPRE" "$ORIG" "carry-original-onward(N3): 구현이 끝나기 전 자리의 지적을 지휘 기록에 적을 때 원문을 싣는다"
one "$WHOLE" '이름으로 청한 머지된 에픽의 지적도 후속 PR 하나의 고칠 목록에 올린다. 올리는 글은' "carry-original-onward(N3): 원문 문장이 후속 PR 문장 바로 뒤"
in_order "$RRAISE" "carry-original-onward(N3): 되올림 문단 — 후속 PR 에 올린다 → 원문 → 판정 줄은 낮춘 대로" \
  '후속 PR 의 고칠 목록에 올린다.' '올리는 글은 그 항목의 원문을' 'qg 가 낸 판정 줄은 낮춘 대로 남는다.'
in_order "$RPRE" "carry-original-onward(N3): 구현이 끝나기 전 문단 — 지휘 기록에 적어 → 원문 → 구현이 끝난 뒤" \
  '`## 지휘 기록` 에 적어' '올리는 글은 그 항목의 원문을' '구현이 끝난 뒤 이름으로 청한'
assert_eq "$(n_of "$WHOLE" "$ORIG")" "3" "carry-original-onward(N3): 원문 문장은 파일에 셋 — 결과 글의 받는 길 세 문단에만"
# carry-original (통합 리뷰 F1 · D33) — 고른 제안 · 되올린 낮춘 지적은 보관 폴더의 원문을 싣는다
RRE="$(lead "$RET" '- **돌아온 즉시 목록을 옮긴다.**')"
RSG="$(lead "$RET" '- **제안은 보이기만 한다.**')"
RLW="$(lead "$RET" '- **낮춘 지적은 결과 글의')"
for pair in "돌아온 즉시:$RRE" "제안:$RSG" "낮춘 지적:$RLW"; do
  [ -n "${pair#*:}" ] && ok "carry-original: 되돌리기 불릿을 읽었다: ${pair%%:*}" || no "carry-original: 되돌리기 불릿이 없다 — 아래 단언이 공허하다: ${pair%%:*}"
done
one "$RRE" '`back` 이 막는 지적과 새로 깨진 테스트의 원문(고칠 방법 포함, 합쳐지기 전 지적 목록의 항목마다)을 보관 폴더의 파일에서 상태 파일로 글자 그대로 옮긴다' "carry-original(R9): 원문은 back 이 보관 폴더에서 상태 파일로 옮긴다 — 담당자 보고가 없어도 같다"
zero "$RRE" 'PR 본문' "carry-original(R9) 음성: 원문을 PR 본문에 적던 옛 문장이 없다(양성 짝: 위 줄)"
zero "$WHOLE" '보관한 결과 파일에서 읽지 않는다.' "carry-original 음성: 예외 없이 끝나던 옛 문장이 없다(양성 짝: 위 줄)"
zero "$WHOLE" '이미 보낸 것` 의 4 대로' "carry-original(N1) 음성: 돌아온 즉시 목록이 갈래 4 를 가리키던 옛 말이 없다(양성 짝: 위 줄)"
one "$RSG" '넣는 글은 그 항목의 원문(파일 · 줄 · 심각도 · `summary` · `proposed_fix`)을 보관 폴더의 `findings-pre-merge.yaml` 에서 읽어 글자 그대로 싣는다 — 그 파일이 없으면 보관한 `result.md` 의 그 줄이다' "carry-original: 고른 제안은 보관 폴더의 원문을 글자 그대로"
one "$RLW" '넣는 글은 제안과 같이 그 항목의 원문을 보관 폴더의 `findings-pre-merge.yaml`(없으면 보관한 `result.md` 의 그 줄)에서 읽어 글자 그대로 싣는다' "carry-original: 되올린 낮춘 지적도 보관 폴더의 원문을 글자 그대로"
# words-in-qr (통합 리뷰 F6) — 정체를 견주던 말 · 새로 깨진 테스트로 맞춘 말
one "$ASK" '다음 리뷰가 그 의심을 다시 내면 그때 다시 간다' "words-in-qr: 답하지 않은 질문은 다음 리뷰가 그 의심을 다시 내면 다시 간다"
zero "$WHOLE" '같은 정체의 질문을 내면' "words-in-qr 음성: 정체로 잇던 옛 문장이 없다(양성 짝: 그 의심을 다시 내면)"
one "$RET" '같은 리뷰가 막는 지적 · 새로 깨진 테스트와 의도 점검 질문을 함께 돌려주면' "words-in-qr: 질문부터 묻는 불릿이 새로 깨진 테스트로 쓴다"
zero "$WHOLE" '막는 지적 · 차등 결함과 의도 점검 질문' "words-in-qr 음성: 질문부터 묻는 불릿의 옛 「차등 결함」 이 없다(양성 짝: 새로 깨진 테스트와 의도 점검 질문)"

# skill-show-line — SKILL.md ## 보이기 의 qg 문장
SKD="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
SHOW="$(awk '$0 == "## 보이기" { on = 1; next } on && /^## / { exit } on' "$SKD")"
[ -n "$SHOW" ] && ok "skill-show-line: SKILL.md 보이기 절을 읽었다" || no "skill-show-line: SKILL.md 보이기 절이 없다 — 아래 단언이 공허하다"
one "$SHOW" 'qg 담당자가 돌려준 리뷰 결과와 의도 점검 질문은 `references/qg-review.md` 의 `### 결과 글` · `## 묻기` 틀대로 맥락 머리로 시작하는 글로 보인 뒤 묻고, 질문 문장 앞머리에 에픽 이름(로드맵 리뷰면 「로드맵」)을 쓴다.' "skill-show-line: 보이기의 qg 문장이 맥락 머리로 시작하는 틀을 가리킨다"
zero "$SHOW" '따로 된 앞 글 뒤에 묻고' "skill-show-line 음성: 옛 앞 글 문장이 없다(양성 짝: 맥락 머리 문장)"

# deps-min-qg (AC8) — 의존 표의 quality-gates 최소 판이 17.0.0(`--answered` · 판 3 이 처음 나온 판) 이상이고
# 지금 quality-gates plugin.json 의 판 이하다(파일에서 읽어 수로 견준다 — quality-gates 만 올리는 PR 이 이 락을 깨지 않는다)
QGV="$(sed -n 's/^ *"version": *"\([^"]*\)".*/\1/p' "$ROOT/plugins/quality-gates/.claude-plugin/plugin.json" | head -1)"
QGROW="$(grep -F '| quality-gates | ' "$ROOT/plugins/spec-distill/dependencies.md" | head -1)"
QGMIN="$(printf '%s\n' "$QGROW" | awk -F'|' '{ gsub(/^ +| +$/, "", $3); print $3 }')"
[ -n "$QGV" ] && [ -n "$QGROW" ] && ok "deps-min-qg: 두 값을 읽었다" || no "deps-min-qg: 판 또는 표 행을 읽지 못했다 — 아래 단언이 공허하다"
# ver_cmp <a> <b> — a<b 면 -1, 같으면 0, a>b 면 1. 둘 중 하나라도 <수>.<수>.<수> 꼴이 아니면 bad
ver_cmp() {
  awk -v a="$1" -v b="$2" 'BEGIN {
    if (a !~ /^[0-9]+\.[0-9]+\.[0-9]+$/ || b !~ /^[0-9]+\.[0-9]+\.[0-9]+$/) { print "bad"; exit }
    split(a, x, "."); split(b, y, ".")
    for (i = 1; i <= 3; i++) { if (x[i] + 0 < y[i] + 0) { print -1; exit } if (x[i] + 0 > y[i] + 0) { print 1; exit } }
    print 0 }'
}
LOW="$(ver_cmp "$QGMIN" 17.0.0)"
HIGH="$(ver_cmp "$QGMIN" "$QGV")"
# qg_max_ok <라벨> — 최소 판(QGMIN)이 지금 qg plugin.json 의 판(QGV) 이하인가(HIGH). deps-min-qg · deps-min-qg-suite-lock 이 함께 쓴다
qg_max_ok() {
  case "$HIGH" in -1|0) ok "${1}: 그 판(${QGMIN})이 quality-gates plugin.json 의 판(${QGV}) 이하" ;; *) no "${1}: 그 판(${QGMIN})이 quality-gates plugin.json 의 판(${QGV}) 이하 (${HIGH})" ;; esac
}
case "$LOW" in 0|1) ok "deps-min-qg: dependencies.md 의 quality-gates 최소 판(${QGMIN})이 17.0.0 이상" ;; *) no "deps-min-qg: dependencies.md 의 quality-gates 최소 판(${QGMIN})이 17.0.0 이상 (${LOW})" ;; esac
# deps-low-qg (통합 리뷰 F7) — 「없을 때」 칸이 깔린 판이 낮을 때의 동작과 푸는 길도 적는다(판 칸은 check_deps.py 몫)
assert_contains "$QGROW" '깔린 판이 17.0.0(`--answered` 와 돌려주는 꼴 3판이 처음 나온 판)보다 낮으면 리뷰는 답 이어지기 없이 돌고 의도 점검 결과는 「셀 수 없음」 이 된다 — quality-gates 를 17.0.0 이상으로 올리면 풀린다' "deps-low-qg: 낮은 판의 동작과 푸는 길이 quality-gates 행에"
qg_max_ok deps-min-qg
# deps-min-qg-suite-lock (AC17) — 최소 판이 18.1.0(`--suite-lock` 이 처음 나온 판) 이상이고 지금 qg plugin.json 의 판 이하
SLLOW="$(ver_cmp "$QGMIN" 18.1.0)"
case "$SLLOW" in 0|1) ok "deps-min-qg-suite-lock: quality-gates 최소 판(${QGMIN})이 18.1.0 이상" ;; *) no "deps-min-qg-suite-lock: quality-gates 최소 판(${QGMIN})이 18.1.0 이상 (${SLLOW})" ;; esac
qg_max_ok deps-min-qg-suite-lock
# deps-low-qg-suite-lock (AC17) — 「없을 때」 칸이 잠금 인자를 모르는 낮은 판의 동작과 푸는 길도 적는다
assert_contains "$QGROW" '스위트 잠금 자리 없이 돈다' "deps-low-qg-suite-lock: 낮은 판이면 잠금 자리 없이 돈다"
assert_contains "$QGROW" '18.1.0 이상으로 올리면 풀린다' "deps-low-qg-suite-lock: 푸는 길(18.1.0 이상)"

# readme-new-words (AC20) — spec-distill README 가 새 동작의 이름을 쓴다
RD="$(cat "$ROOT/plugins/spec-distill/README.md")"
assert_contains "$RD" 'qg_answered.py' "readme-new-words: qg_answered.py"
assert_contains "$RD" '맥락 머리' "readme-new-words: 맥락 머리"
assert_contains "$RD" 'quality-pipeline range <시작>..<끝> --origin <원문> --answered <절대경로>' "readme-new-words: README 의 qg 호출 줄이 --answered 를 붙인 꼴"
# readme-matches-behavior (통합 리뷰 F5 나) — qg_answered.py 는 그 로드맵의 기록 전부를 대상 구분 없이 싣고, 전에 한 답은 다시 묻는 질문에만
assert_contains "$RD" '`--answered` 파일은 그 로드맵의 지난 리뷰 기록에 적힌 답(「의도다」 · 「잘못 골랐다」)을 대상을 가리지 않고 모아' "readme-matches-behavior: 답은 그 로드맵의 기록 전부에서 대상을 가리지 않고"
assert_contains "$RD" '질문마다 왜 묻는지를, 다시 묻는 질문에는 전에 한 답도 함께 보여 묻는다' "readme-matches-behavior: 전에 한 답은 다시 묻는 질문에만"
assert_not_contains "$RD" '같은 대상에 전에 한 답을 지난 리뷰 기록에서 모아' "readme-matches-behavior 음성: 같은 대상의 답만 모은다던 옛 문장이 없다(양성 짝: 대상을 가리지 않고)"
assert_not_contains "$RD" '왜 묻는지와 전에 한 답을 함께 보여' "readme-matches-behavior 음성: 질문마다 전에 한 답을 보인다던 옛 문장이 없다(양성 짝: 다시 묻는 질문에는)"

# changelog-reenter-finished (재리뷰 2회차 M1 · D39) — 9.2.0 절이 판정 절로 가르는 고침과 앞 고침의 결정 번호를 적는다
CL920="$(awk '/^## \[9\.2\.0\]/{on=1; next} on && /^## \[/{exit} on' "$ROOT/plugins/spec-distill/CHANGELOG.md")"
[ -n "$CL920" ] && ok "changelog-reenter-finished: 9.2.0 절을 읽었다" || no "changelog-reenter-finished: 9.2.0 절이 비었다 — 아래 단언이 공허하다"
one "$CL920" '보고 없이 다시 싣는 것은 보관한 `result.md` 에 `## 판정` 절이 있을 때뿐이다' "changelog-reenter-finished(D39): 판정 절이 있을 때만 다시 싣는다는 줄"
one "$CL920" '되돌리기로 간다(결정 기록 D39).' "changelog-reenter-finished(D39): 그 줄이 D39 를 가리킨다"
one "$CL920" '`- 답 원문:` 줄을 가리킨다(결정 기록 D33 · D38).' "changelog-reenter-finished(D38): 갈래 3 · 4 · 5 고침 줄이 D33 · D38 을 가리킨다"
zero "$CL920" '`- 답 원문:` 줄을 가리킨다(결정 기록 D33).' "changelog-reenter-finished(D38) 음성: 그 줄이 D33 만 가리키던 옛 번호가 없다(양성 짝: D33 · D38)"

finish

#!/usr/bin/env bash
# 지휘자의 qg 리뷰 절차가 호출 줄에 잠금 인자 하나만 싣고 돌아온 결과를 보관한 result.md 로 가린다 — 정적 락이다. 잠그는 파일:
#   plugins/spec-distill/skills/epic-conductor/references/qg-review.md(본문 대부분) · plugins/spec-distill/skills/epic-conductor/SKILL.md(## 보이기 의 qg 문장)
#   plugins/spec-distill/dependencies.md(quality-gates 행) · plugins/spec-distill/README.md · plugins/spec-distill/CHANGELOG.md(9.2.0 절)
#   plugins/quality-gates/.claude-plugin/plugin.json(판)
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
for pair in "호출 줄:$CALL" "한 박자:$BEAT" "이미 보낸 것:$SENT" "보내는 글:$SEND" "돌아왔을 때:$BACK" "되돌리기:$RET"; do
  [ -n "${pair#*:}" ] && ok "절 본문을 읽었다: ${pair%%:*}" || no "절 본문이 비었다 — 아래 단언이 공허하다: ${pair%%:*}"
done
SF="$(fenced "$SEND" '너는 qg 리뷰 담당자다')"
REPORT="$(lead "$SF" '마지막 보고:')"
LIST="$(lead "$SF" '지적 목록:')"
[ -n "$SF" ] && ok "보내는 글 펜스를 읽었다" || no "보내는 글 펜스가 없다 — 아래 단언이 공허하다"
[ -n "$REPORT" ] && ok "마지막 보고 줄을 읽었다" || no "마지막 보고 줄이 없다 — 아래 단언이 공허하다"
[ -n "$LIST" ] && ok "지적 목록 줄을 읽었다" || no "지적 목록 줄이 없다 — 아래 단언이 공허하다"

# old-qg-retry-once (AC8 · AC15 담당자 쪽 → R7 AC17 → 의도 점검 걷어내기 AC5: 뺄 수 있는 인자는 --suite-lock 하나) — 호출 줄 락과 따로 묶는다
RETRY='qg 가 모르는 인자라고 멈추면 멈춘 줄이 이름으로 든 인자와 그 값을 뺀 같은 줄로 한 번 다시 부른다 — 뺄 수 있는 인자는 `--suite-lock` 하나다.'
one "$SF" "$RETRY" "old-qg-retry-once: 보내는 글 펜스에 옛 qg 다시 부르기 문장이 한 번"
one "$WHOLE" "$RETRY" "old-qg-retry-once: 그 문장이 파일 전체에서 한 번(지휘자 쪽에 다른 꼴의 호출 지시가 없다)"
zero "$CALL" '그 값을 뺀' "old-qg-retry-once 음성: 호출 줄 절은 인자를 빼는 꼴을 싣지 않는다(양성 짝: 보내는 글의 다시 부르기 문장)"

# back-contract-3 (AC8) → result-md-read(AC6) — 돌아온 결과는 돌려주는 꼴이 아니라 보관한 result.md 의 판정 · 범위 절로 가린다
one "$BACK" '결과는 보관 폴더의 `result.md` 로 가린다 — 아래를 차례로 보고 처음 맞는 갈래대로 한다.' "result-md-read: 돌아왔을 때가 result.md 로 가른다"
zero "$WHOLE" '`contract` 가 ' "result-md-read 음성: 돌려주는 꼴의 판을 검사하던 옛 줄이 없다(양성 짝: result.md 로 가른다)"
zero "$WHOLE" '결과 파일의 판(<값>)을 읽지 못한다' "result-md-read 음성: 판을 읽지 못한다는 옛 줄이 없다(양성 짝: result.md 로 가른다)"
one "$BACK" '`결과가 보낸 범위의 것이 아니다(<결과 start 앞 8자>..<결과 end 앞 8자>)`' "result-md-read: 범위가 어긋나면 그 사유를 보인다"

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

# degrade-lines-verbatim (AC16 담당자 쪽) — 의도 점검 걷어내기: 원문 없음 · 로드맵 없음 줄이 없다
one "$REPORT" 'qg 가 무엇이 빠지거나 줄어든 채 돌았다고 알린 줄(리뷰어나 codex 가 돌지 못함 · 재비판이 돌지 못함 같은 줄)을 글자 그대로' "degrade-lines-verbatim: 마지막 보고가 빠진 채 돈 알림 줄을 글자 그대로 싣는다"
zero "$WHOLE" '원문 없음 — <사유>' "degrade-lines-verbatim 음성: 의도 점검의 원문 없음 줄이 없다(양성 짝: 위 줄)"
zero "$WHOLE" '로드맵 없음 — <사유>' "degrade-lines-verbatim 음성: 의도 점검의 로드맵 없음 줄이 없다(양성 짝: 위 줄)"
zero "$REPORT" '넘겨받은 답을 읽지 못함' "degrade-lines-verbatim 음성: 답 이어지기의 알림 예시가 없다(양성 짝: 위 줄)"

# asked-then-recheck (AC22)
one "$RET" '구현이 끝난 머지 전 에픽을 이름으로 청해 본 리뷰(`asked`)가 막는 지적을 내 되돌린 뒤의 좁은 재리뷰는 `recheck-pr<번호>` 로 보내고 그 PR 의 「두 번까지」 에 센다. 그 뒤 자동 머지 앞 리뷰는 `premerge-pr<번호>` 로 평소대로 한 번 보낸다 — 이름으로 청한 리뷰는 그 횟수에 세지 않는다.' "asked-then-recheck: 이름으로 청한 리뷰 뒤의 좁은 재리뷰와 자동 머지 앞 리뷰의 자리 글자"

# 화면의 틀(Task 13) — 맥락 머리 · 결과 글(의도 점검 걷어내기: 질문 블록 · 기록 틀 없음)
RES="$(part '### 결과 글')"
[ -n "$RES" ] && ok "절 본문을 읽었다: 결과 글" || no "절 본문이 비었다 — 아래 단언이 공허하다: 결과 글"
# next_line <글> <머리> — 줄 첫머리가 머리인 첫 줄의 바로 다음 줄(빈칸을 떼지 않는다)
next_line() { printf '%s\n' "$1" | awk -v p="$2" 'hit { print; exit } index($0, p) == 1 { hit = 1 }'; }
# heads <글> <머리> — 줄 첫머리가 머리인 줄의 수
heads() { printf '%s\n' "$1" | awk -v p="$2" 'index($0, p) == 1 { c++ } END { print c + 0 }'; }

# context-head (AC1) — 맥락 머리는 세 줄이다(「물을 것」 줄 없음)
HEAD3='<대상 이름> — <자리의 쉬운 이름> 리뷰
이 에픽이 하기로 한 것: <로드맵 에픽 블록의 의도 줄 그대로>
결과: <막는 지적 n개 · 제안 n개 · 낮춘 지적 n개 | 막는 지적 없음 · …>'
CH="$(fenced "$RES" '<자리의 쉬운 이름> 리뷰')"
assert_eq "$CH" "$HEAD3" "context-head: 결과 글의 맥락 머리 펜스가 세 줄 그대로"
for i in 2 3; do
  case $i in 2) want='이 에픽이 하기로 한 것:' ;; 3) want='결과:' ;; esac
  got="$(printf '%s\n' "$CH" | awk -v n="$i" 'NR == n')"
  case "$got" in "$want"*) ok "context-head: ${i}째 줄이 ${want} 로 시작" ;; *) no "context-head: ${i}째 줄이 ${want} 로 시작하지 않는다(${got:-없음})" ;; esac
done
zero "$WHOLE" '물을 것:' "context-head 음성: 맥락 머리에 「물을 것」 줄이 없다(양성 짝: 세 줄 머리)"
zero "$WHOLE" '맥락 머리 네 줄' "context-head 음성: 맥락 머리를 네 줄로 부르던 옛 말이 없다(양성 짝: 세 줄 머리)"
one "$WHOLE" '<대상 이름> — <자리의 쉬운 이름> 리뷰' "context-head: 맥락 머리 펜스가 파일에 한 번"
one "$WHOLE" '로드맵 에픽 블록의 `- 의도:` 줄을 글자 그대로 옮긴다' "context-head: 의도 줄을 글자 그대로 옮긴다"
EASY="$(lead "$RES" '- **자리의 쉬운 이름**')"
in_order "$EASY" "context-head: 자리의 쉬운 이름 셋이 한 불릿에" \
  '`premerge` 는 「머지 앞」' '`recheck` 는 「머지 앞 — 고친 부분만」' '`asked` 는 「이름으로 청함」'
zero "$EASY" '`spec` 은 「설계 승인 앞」' "context-head 음성: 지운 자리 spec 의 쉬운 이름이 없다(양성 짝: 셋)"
zero "$EASY" '`end` 는 「로드맵 끝」' "context-head 음성: 지운 자리 end 의 쉬운 이름이 없다(양성 짝: 셋)"
zero "$RES" '이 로드맵이 하기로 한 것' "context-head 음성: 로드맵 리뷰의 머리 낱말이 없다 — 로드맵 단위 qg 리뷰가 없다"
one "$RES" '판정 줄의 수는 같은 줄의 지적을 합친 뒤의 수라 쓰지 않는다' "context-head: 결과 개수는 판정 줄 수가 아니다"
one "$RES" '「막는 지적 n개(새로 깨진 테스트 k개 포함)」' "context-head: 새로 깨진 테스트를 막는 지적 수에 넣는 꼴"

# question-block (AC2) → 남는 질문 종류만 — 의도 점검 질문 블록 · 틀이 없고 질문 자리는 셋(되돌리기 둘 · 얻지 못함 하나)
zero "$WHOLE" '질문 <n> — <질문 문장>' "question-block 음성: 의도 점검 질문 블록 펜스가 없다(양성 짝: 아래 질문 자리 셋)"
zero "$WHOLE" '왜 묻나' "question-block 음성: 왜 묻나 규칙이 없다(양성 짝: 아래 질문 자리 셋)"
zero "$WHOLE" 'asked_before' "question-block 음성: 전에 한 답을 붙이던 규칙이 없다(양성 짝: 아래 질문 자리 셋)"
zero "$WHOLE" '이유를 남기려면' "question-block 음성: 이유 남기는 안내가 없다(양성 짝: 아래 질문 자리 셋)"
zero "$WHOLE" 'intent-critic 은 의도대로 만들었는지가 아니라' "question-block 음성: 옛 고정 문장 첫째가 없다"
zero "$WHOLE" '- 근거로 본 것(' "question-block 음성: 옛 앞 글 틀의 근거 줄이 없다"
for anchor in '**고치지 않은 막는 지적.**' '**두 번까지.**' '**리뷰가 지적 목록을 얻지 못했을 때.**'; do
  one "$WHOLE" "$anchor" "question-block: 남는 질문 자리 ${anchor} 가 파일에 한 번"
done

# result-text (AC3)
RTEXT='<맥락 머리 세 줄>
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
           '「막는 지적을 구현 담당자에게 돌려보냈다 — 고친 부분만 다시 본다」, 「막는 지적이 없어 머지 전 확인으로 간다」, 「지적 목록을 얻지 못해 아래 질문을 먼저 묻는다」' \
           '낮춘 지적은 낮춘 지적 묶음에만 한 번 싣고 제안 묶음과 제안 수에는 세지 않는다' \
           '고칠 목록의 `### 제안` 에 든 `(lowered)` 줄도 제안으로 세지 않는다' \
           '지적이 없으면 맥락 머리 세 줄 · 「다음」 줄과 끝의 `자세히: <보관 폴더의 result.md 경로>` 한 줄이다'; do
  one "$RES" "$lit" "result-text: ${lit}"
done
zero "$WHOLE" '질문 블록' "result-text 음성: 결과 글 뒤에 싣던 의도 점검 질문 블록이 없다(양성 짝: 지적이 없으면 세 줄 · 다음 · 자세히)"
one "$LIST" '그때 `### 제안` 의 `(lowered)` 줄은 제안 묶음에 싣지 않는다' "result-text(Q3): 고칠 목록에서 실을 때도 낮춘 줄을 제안 묶음에 싣지 않는다"
# lowered-left-line (D35) — 낮춘 지적 묶음이 있을 때만 그 아래 한 줄. 펜스(설계 §3 그대로) 밖의 불릿이다
one "$RES" '- 낮춘 지적 묶음이 있으면 그 묶음의 마지막 줄 바로 아래에 「낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다」 한 줄을 글자 그대로 싣는다' "lowered-left-line(D35): 낮춘 지적 묶음의 마지막 줄 바로 아래에 그 한 줄"
one "$RES" '「그대로 둔다」 로 답했다. 낮춘 지적이 없으면 이 줄도 싣지 않는다.' "lowered-left-line(D35): 낮춘 지적이 없으면 그 줄도 없다"
one "$WHOLE" '낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다' "lowered-left-line(D35): 그 문장은 파일에 한 번 — 결과 글의 불릿에만"
zero "$(fenced "$RES" '다음: <지금 일어나는 일 한 문장>')" '낮춘 대로 뒀다' "lowered-left-line(D35) 음성: 결과 글 펜스에는 그 줄이 없다 — 낮춘 지적 없는 리뷰에도 실리지 않게(양성 짝: 위 불릿)"
zero "$WHOLE" '「낮춘 지적」 표를 빠짐없이' "result-text 음성: 옛 낮춘 지적 표가 없다(양성 짝: 결과 글 펜스)"
one "$RET" '- **낮춘 지적은 결과 글의 낮춘 지적 묶음에 보이고**(위 `### 결과 글`)' "result-text: 되돌리기가 결과 글의 낮춘 지적 묶음을 가리킨다"
one "$(part '### 보내기')" '화면의 꼴은 아래 `### 결과 글` 이다.' "result-text: 돌아오면 보이는 문단이 결과 글을 가리킨다"

# result-line-cases (AC4 · Q1 → AC6) — 결과를 얻지 못한 리뷰는 담당자 보고가 있어도 결과 줄 전체가 셀 수 없음
one "$RES" '결과 줄 끝에 「 · 인증 못 함(<그 사유 글자 그대로>)」 를 붙인다' "result-line-cases: not-certified 면 인증 못 함"
zero "$WHOLE" '의도 점검은 셀 수 없음' "result-line-cases(AC6) 음성: 의도 점검만 셀 수 없다는 꼬리가 없다(양성 짝: 아래 결과 줄 전체 셀 수 없음)"
one "$RES" '결과를 얻지 못한 리뷰(`## 돌아왔을 때` 의 「얻지 못함」 — 결과 파일을 옮기지 못함 · 판정 없음 · 보낸 범위의 것이 아님. 머지 앞 자리는 `back` 이 얻지 못함으로 가른 리뷰 모두이고, 리뷰할 것 없음 밖의 사유로 인증하지 못한 판정도 든다)는 담당자 보고에 지적 목록이 왔어도 개수를 쓰지 않고 결과 줄 전체를 「셀 수 없음 — <그 자리에서 지휘자가 보이는 사유 문장 그대로>」 로 쓴다' "result-line-cases(AC6): 얻지 못한 세 경우는 보고가 있어도 결과 줄 전체가 셀 수 없음"
one "$RES" '머지 앞 자리의 사유는 `back` 이 낸 사유다.' "result-line-cases(AC6): 머지 앞의 셀 수 없음 사유는 back 의 사유 — next 의 질문과 같다"
one "$RES" '- 머지 앞 밖의 자리에서 판정 줄이 `qg: not-certified (<사유>)` 로 시작하면' "result-line-cases(AC6): 인증 못 함 꼬리는 머지 앞 밖의 자리에만 — 머지 앞의 not-certified 는 back 이 얻지 못함으로 가른다"
one "$RES" '보고 첫머리에 「지적 목록 없음 — …」 줄이 있는 리뷰(qg 가 끝까지 돌지 못함)도 같다' "result-line-cases(D30): 보고에 지적 목록이 없는 리뷰도 결과 줄 전체가 셀 수 없음"
zero "$WHOLE" '다시 실을 파일도 없거나' "result-line-cases(D39) 음성: 파일이 있기만 하면 다시 싣는다고 읽히던 옛 조건이 없다"
zero "$WHOLE" '이 꼬리는 담당자 보고에 지적 목록이 온 리뷰에만 붙는다' "result-line-cases(D33) 음성: 옛 꼬리 문장이 없다"
zero "$WHOLE" '담당자가 돌아오지 않았거나(`### 이미 보낸 것` 의 5)' "result-line-cases(D33) 음성: 옛 갈래 5 를 가리키던 문장이 없다"
one "$RES" '지적 목록 없이 「막는 지적 없음」 으로 쓰지 않는다' "result-line-cases(D30): 지적 목록 없이 막는 지적 없음으로 쓰지 않는다"
zero "$WHOLE" '로 쓰는 것은 담당자가 돌아오지 않은 리뷰' "result-line-cases(D30) 음성: 줄 전체 셀 수 없음을 돌아오지 않은 리뷰로만 좁힌 옛 문장이 없다"
zero "$WHOLE" '지적 목록도 없다)뿐이다' "result-line-cases(D30) 음성: 옛 「…뿐이다」 꼬리가 없다"
zero "$WHOLE" '「물을 것」' "result-line-cases 음성: 「물을 것」 줄을 말하는 문장이 없다(양성 짝: 세 줄 머리)"
# back-no-file-split (D30) → back-three-way(AC6) — 돌아왔을 때가 얻지 못함 → 리뷰할 것 없음 → 얻음 차례로 가른다
one "$BACK" '1. **얻지 못함** — 아래 가운데 하나면 담당자 보고에 지적 목록이 왔어도 싣지 않는다' "back-three-way(AC6): 얻지 못함은 담당자 보고의 지적을 싣지 않는다"
one "$BACK" '결과 줄 전체를 「셀 수 없음 — <사유>」 로 쓰고' "back-three-way(AC6): 얻지 못함은 결과 줄 전체가 셀 수 없음"
one "$BACK" '— 「막는 지적 없음」 으로 넘어가지 않는다.' "back-three-way(AC6): 얻지 못함이 막는 지적 없음으로 넘어가지 않는다"
b1="$(printf '%s\n' "$BACK" | grep -nF '1. **얻지 못함** — ' | head -1 | cut -d: -f1)"
b1a="$(printf '%s\n' "$BACK" | grep -nF -- '- 옮겨진 `result.md` 가 없으면' | head -1 | cut -d: -f1)"
b1b="$(printf '%s\n' "$BACK" | grep -nF -- '- `result.md` 에 `## 판정` 절이 없거나 그 안에 `verdict:` 값이 없으면' | head -1 | cut -d: -f1)"
b1c="$(printf '%s\n' "$BACK" | grep -nF -- '- `result.md` 의 `## 범위` 의 `start` · `end` 가' | head -1 | cut -d: -f1)"
b2="$(printf '%s\n' "$BACK" | grep -nF '2. **리뷰할 것 없음** — ' | head -1 | cut -d: -f1)"
b3="$(printf '%s\n' "$BACK" | grep -nF '3. **얻음** — ' | head -1 | cut -d: -f1)"
if [ -n "$b1" ] && [ -n "$b1a" ] && [ -n "$b1b" ] && [ -n "$b1c" ] && [ -n "$b2" ] && [ -n "$b3" ] && [ "$b1" -lt "$b1a" ] && [ "$b1a" -lt "$b1b" ] && [ "$b1b" -lt "$b1c" ] && [ "$b1c" -lt "$b2" ] && [ "$b2" -lt "$b3" ]; then
  ok "back-three-way(AC6): 얻지 못함의 세 경우(파일 없음 · 판정 없음 · 범위 어긋남)가 1 아래 · 2 · 3 앞에 이 차례로"
else
  no "back-three-way(AC6): 갈래 자리가 어긋났다(1=${b1:-없음} · 파일=${b1a:-없음} · 판정=${b1b:-없음} · 범위=${b1c:-없음} · 2=${b2:-없음} · 3=${b3:-없음})"
fi
one "$LIST" 'qg 가 끝까지 돌지 못해 지적 목록을 싣지 못하면 마지막 보고 첫머리에 「지적 목록 없음 — qg 가 끝까지 돌지 못했다(<이유>)」 를 적는다' "back-no-file-split(D30): 담당자가 목록이 없음을 보고 첫머리에 적는다(지적 0개 목록과 가른다)"

# 기록 틀 · 답 넘기기 음성(의도 점검 걷어내기) — 리뷰 기록 파일 · 이미 답한 것 파일이 없다(양성 짝: 위 결과 글)
for gone in 'type: roadmap-review' 'qg_answered.py' 'qg-answered-notices.txt' '- 답 원문:' '- 행선:' '「의도다」' '잘못 골랐다'; do
  zero "$WHOLE" "$gone" "record-template 음성: ${gone} 가 없다"
done

# reenter-without-report (통합 리뷰 F1 · D33 · 재리뷰 N1 → AC6) — 보고 없이 다시 들어오면 보관 폴더에서 다시 싣고, 결과가 왔는지는 result.md 로 가른다
RE="$(lead "$SENT" '**보고 없이 다시 들어왔을 때.**')"
[ -n "$RE" ] && ok "reenter-without-report: 다시 싣는 문단을 읽었다" || no "reenter-without-report: 다시 싣는 문단이 없다 — 아래 단언이 공허하다"
for lit in '담당자 마지막 보고가 대화에 없이 다시 들어왔으면(압축 · 새 세션 뒤) 맥락 머리 결과 줄(`### 결과 글`)의 개수와 지적 목록(막는 지적은 원문까지)을 그 리뷰의 보관 폴더에서 다시 싣는다' \
           '결과가 왔는지는 보관 폴더의 `result.md` 로 가른다 — 머지 앞 자리는 `back` 이 가르고, 그 밖의 자리는 `## 돌아왔을 때` 의 세 갈래대로 지휘자가 가른다' \
           '얻었으면 지적 목록을 그 폴더의 `findings-pre-merge.yaml` 에서 보내는 글의 `지적 목록:` 규칙과 같은 꼴로 싣는다' \
           '새로 깨진 테스트는 그 폴더의 `result.md` 의 `### 차등 회귀` 에서 싣는다' \
           '그 파일이 없으면 그 폴더의 `result.md` 의 고칠 목록에서 싣고 「합쳐지기 전 목록 없이 실었다 — 같은 줄의 지적이 하나로 합쳐졌을 수 있다」 를 보인다' \
           '얻지 못했으면 개수를 쓰지 않고 결과 줄 전체를 「셀 수 없음 — <사유>」 로 쓴다 — 지적 목록 없이 「막는 지적 없음」 으로 쓰지 않는다' \
           '머지 앞 자리에서는 이 문단을 `next` 가 낸 할 일 앞에 쓴다 — 막는 지적의 원문은 `back` 이 이미 상태 파일에 옮겼으니 다시 적지 않는다'; do
  one "$RE" "$lit" "reenter-without-report: 다시 싣는 문단에 ${lit}"
done
in_order "$RE" "reenter-without-report: 합쳐지기 전 목록 → result.md → 셀 수 없음 차례" \
  '그 폴더의 `findings-pre-merge.yaml` 에서' '그 파일이 없으면 그 폴더의 `result.md`' '얻지 못했으면 개수를 쓰지 않고'
zero "$WHOLE" '둘 다 없으면 결과 줄 전체를' "reenter-finished-only(D39) 음성: 두 파일이 모두 없을 때만 셀 수 없음이던 옛 조건이 없다"
zero "$WHOLE" '`findings-pre-merge.yaml` 이나 `result.md` 가 있으면' "reenter-finished-only(D39) 음성: 파일이 있기만 하면 다시 싣던 옛 조건이 없다"
one "$WHOLE" '`지적 목록:` 규칙과 같은 꼴로' "reenter-without-report: 다시 싣는 규칙은 파일에 한 번 — 그 문단에만"
# 옛 갈래 목록(끝난 리뷰 · 도는 중 · 묻는 중 · 결과가 왔다 · 돌아오지 못한 리뷰)은 자동 자리 둘(spec 승인 앞 · 로드맵 끝)의 것이라 함께 사라졌다
for gone in '3. 묻는 중 — ' '4. 결과가 왔다 — ' '5. 돌아오지 못한 리뷰 — ' '갈래 3 · 4 · 5' '이미 보낸 것` 의 5'; do
  zero "$WHOLE" "$gone" "reenter-without-report(AC5) 음성: 옛 갈래 목록의 글자 「${gone}」 가 없다(양성 짝: 다시 싣는 문단)"
done
one "$SENT" '둘 다 보내도 되는지 · 범위 · 횟수는 `open` 이, 다시 들어왔을 때 할 일은 `next` 가 상태 파일로 정한다' "reenter-without-report(R9 · AC5): 자동 자리는 next 가 정한다(잇는 테스트: 훑기 · mf-calls-script)"
nauto="$(printf '%s\n' "$SENT" | grep -nF '자동 자리는 머지 앞과 그 좁은 재리뷰 둘이다.' | head -1 | cut -d: -f1)"
nre="$(printf '%s\n' "$SENT" | grep -nF '**보고 없이 다시 들어왔을 때.**' | head -1 | cut -d: -f1)"
if [ -n "$nauto" ] && [ -n "$nre" ] && [ "$nauto" -lt "$nre" ]; then
  ok "reenter-without-report: 다시 싣는 문단이 자동 자리 문단 아래"
else
  no "reenter-without-report: 자리가 어긋났다(자동 자리=${nauto:-없음} · 문단=${nre:-없음})"
fi
# 다시 싣는 문단의 「합쳐지기 전 목록 없이 실었다」 줄은 지적이 하나도 없으면 보이지 않는다(D31 과 같은 뜻 · 재리뷰 N2)
one "$RE" '지적이 하나도 없는 실행(합성 단계에 닿지 않아 그 파일이 없는 실행)에는 이 줄을 보이지 않는다 — 합쳐졌을 지적이 없다.' "reenter-no-findings(N2 · D31): 지적이 하나도 없으면 다시 싣는 화면에도 합쳐지기 전 목록 없이 실었다 줄이 없다"
in_order "$RE" "reenter-no-findings(N2): 합쳐지기 전 목록 없이 실었다 → 지적 없으면 보이지 않음 → 얻지 못했으면 차례" \
  '같은 줄의 지적이 하나로 합쳐졌을 수 있다」 를 보인다.' '지적이 하나도 없는 실행' '얻지 못했으면 개수를 쓰지 않고'
# reenter-tail-and-notice (D33 지휘자 답) — 보고 없이 다시 실을 때 인증 못 함 꼬리의 출처와 화면의 한 줄
one "$RE" '그 폴더의 파일에서 다시 실었으면 결과 줄 끝의 「 · 인증 못 함(<사유>)」 꼬리는 그 폴더의 `result.md` 의 `## 판정` 에 있는 판정 줄에서 읽고' "reenter-tail-and-notice: 다시 실을 때 인증 못 함 꼬리는 보관한 result.md 의 판정 줄에서"
one "$RE" '맥락 머리 바로 아래에 「담당자 보고 없이 보관 파일에서 다시 실었다 — 빠진 채 돌았다는 알림은 `자세히` 의 파일에서 확인한다」 한 줄을 보인다' "reenter-tail-and-notice: 다시 실을 때 맥락 머리 아래 그 한 줄"
one "$RE" '빠진 채 돌았다는 알림 줄은 담당자 보고에만 있던 것이라 다시 짓지 않는다' "reenter-tail-and-notice: 보고에만 있던 알림 줄은 다시 짓지 않는다"
one "$WHOLE" '담당자 보고 없이 보관 파일에서 다시 실었다 — ' "reenter-tail-and-notice: 그 줄은 파일에 한 번 — 다시 싣는 문단에만"
in_order "$RE" "reenter-tail-and-notice: 셀 수 없음 갈래 → 다시 실었을 때의 꼬리 · 한 줄 → 머지 앞 차례" \
  '얻지 못했으면 개수를 쓰지 않고' '그 폴더의 파일에서 다시 실었으면' '머지 앞 자리에서는 이 문단을'
one "$BACK" '예외는 셋이다 — 담당자 마지막 보고 없이 다시 들어왔을 때(`### 이미 보낸 것` 의 「보고 없이 다시 들어왔을 때」)와, 사용자가 제안을 고르거나 낮춘 지적을 되올렸을 때(`## 되돌리기`), 그리고 보인 지적을 후속 PR 의 고칠 목록이나 지휘 기록에 올릴 때(`### 결과 글` 의 「보인 지적을 받는 길」 과 그 아래 두 문단)는 보관 폴더의 `findings-pre-merge.yaml` 과 보관한 `result.md` 를 읽는다 — 어느 파일에서 무엇을 읽는지는 그 자리가 적는다.' "reenter-without-report(N1 · N3): 돌아왔을 때가 보관 파일을 읽는 예외 셋을 적는다 — 다시 싣는 문단 · 고르기와 되올리기 · 후속 PR 과 지휘 기록"
zero "$WHOLE" '예외는 둘이다' "reenter-without-report 음성: 셋을 둘이라 세던 옛 낱말이 없다(양성 짝: 예외는 셋이다)"
zero "$WHOLE" '(없으면 보관한 `result.md`)을 읽는다' "back-exception-files(낱말) 음성: result.md 를 yaml 이 없을 때만 읽는다던 옛 괄호가 없다(양성 짝: 위 줄)"
zero "$WHOLE" 'qg 본문을 읽지 않는다. 아래를 차례로 본다.' "reenter-without-report 음성: 예외 없이 결과 파일만 읽던 옛 문장이 없다(양성 짝: 예외는 셋이다)"
# carry-original-onward (재리뷰 N3 · D33 의 둘째 예외를 넓힘) — 후속 PR 의 고칠 목록 · 지휘 기록에 올리는 지적도 보관 폴더의 원문을 싣는다
ORIG='올리는 글은 그 항목의 원문을 보관 폴더의 `findings-pre-merge.yaml`(없으면 보관한 `result.md` 의 그 줄)에서 읽어 싣는다.'
RWAY="$(lead "$RES" '**보인 지적을 받는 길.**')"
RRAISE="$(lead "$RES" '사용자가 되올릴 지적을 말하면 ')"
RPRE="$(lead "$RES" '구현이 끝나기 전의 자리(')"
for pair in "보인 지적을 받는 길:$RWAY" "되올림:$RRAISE" "구현이 끝나기 전:$RPRE"; do
  [ -n "${pair#*:}" ] && ok "carry-original-onward: 결과 글의 문단을 읽었다: ${pair%%:*}" || no "carry-original-onward: 결과 글의 문단이 없다 — 아래 단언이 공허하다: ${pair%%:*}"
done
one "$RWAY" "$ORIG" "carry-original-onward(N3): 이름으로 청한 머지된 에픽의 후속 PR 고칠 목록에 원문을 싣는다"
one "$RRAISE" "$ORIG" "carry-original-onward(N3): 되올린 지적을 지휘 기록 · 후속 PR 에 올릴 때 원문을 싣는다"
one "$RPRE" "$ORIG" "carry-original-onward(N3): 구현이 끝나기 전 자리의 지적을 지휘 기록에 적을 때 원문을 싣는다"
one "$WHOLE" '이름으로 청한 머지된 에픽의 지적은 후속 PR 하나의 고칠 목록에 올린다. 올리는 글은' "carry-original-onward(N3): 원문 문장이 후속 PR 문장 바로 뒤"
zero "$RWAY" '로드맵 끝' "carry-original-onward(AC5) 음성: 받는 길에 로드맵 끝 자리가 없다(양성 짝: 이름으로 청한 머지된 에픽)"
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
# skill-show-line — SKILL.md ## 보이기 의 qg 문장
SKD="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
SHOW="$(awk '$0 == "## 보이기" { on = 1; next } on && /^## / { exit } on' "$SKD")"
[ -n "$SHOW" ] && ok "skill-show-line: SKILL.md 보이기 절을 읽었다" || no "skill-show-line: SKILL.md 보이기 절이 없다 — 아래 단언이 공허하다"
one "$SHOW" 'qg 담당자가 돌려준 리뷰 결과는 `references/qg-review.md` 의 `### 결과 글` 틀대로 맥락 머리로 시작하는 글로 보인 뒤 묻고, 질문 문장 앞머리에 에픽 이름을 쓴다.' "skill-show-line(AC5 · 과제 3): 보이기의 qg 문장이 결과 글 틀만 가리킨다"
zero "$SHOW" '## 묻기' "skill-show-line(AC5 · 과제 3) 음성: 지운 ## 묻기 절을 가리키지 않는다(양성 짝: 위 줄)"
zero "$SHOW" '따로 된 앞 글 뒤에 묻고' "skill-show-line 음성: 옛 앞 글 문장이 없다(양성 짝: 맥락 머리 문장)"

# deps-min-qg (AC8) — 의존 표의 quality-gates 최소 판이 19.0.0(의도 점검 단계를 걷어 낸 판) 이상이고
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
LOW="$(ver_cmp "$QGMIN" 19.0.0)"
HIGH="$(ver_cmp "$QGMIN" "$QGV")"
# qg_max_ok <라벨> — 최소 판(QGMIN)이 지금 qg plugin.json 의 판(QGV) 이하인가(HIGH). deps-min-qg · deps-min-qg-suite-lock 이 함께 쓴다
qg_max_ok() {
  case "$HIGH" in -1|0) ok "${1}: 그 판(${QGMIN})이 quality-gates plugin.json 의 판(${QGV}) 이하" ;; *) no "${1}: 그 판(${QGMIN})이 quality-gates plugin.json 의 판(${QGV}) 이하 (${HIGH})" ;; esac
}
case "$LOW" in 0|1) ok "deps-min-qg: dependencies.md 의 quality-gates 최소 판(${QGMIN})이 19.0.0 이상" ;; *) no "deps-min-qg: dependencies.md 의 quality-gates 최소 판(${QGMIN})이 19.0.0 이상 (${LOW})" ;; esac
# deps-low-qg (통합 리뷰 F7) — 「없을 때」 칸이 깔린 판이 낮을 때의 동작과 푸는 길도 적는다(판 칸은 check_deps.py 몫)
assert_contains "$QGROW" '깔린 판이 19.0.0 보다 낮으면' "deps-low-qg: 낮은 판(19.0.0 미만)의 동작이 quality-gates 행에"
assert_contains "$QGROW" '지휘자는 그 결과를 읽지 않으므로 비용만 든다 — quality-gates 를 19.0.0 이상으로 올린다' "deps-low-qg: 낮은 판의 비용과 푸는 길이 quality-gates 행에"
zero "$QGROW" '--answered' "deps-low-qg 음성: 없는 인자 --answered 를 말하지 않는다(양성 짝: 19.0.0 줄)"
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
assert_not_contains "$RD" 'qg_answered.py' "readme-new-words 음성: 지운 qg_answered.py 를 말하지 않는다(양성 짝: 맥락 머리 · 호출 줄)"
assert_contains "$RD" '맥락 머리' "readme-new-words: 맥락 머리"
assert_contains "$RD" 'quality-pipeline range <시작>..<끝> --suite-lock' "readme-new-words(AC5): README 의 qg 호출 줄이 잠금 인자 하나만 붙인 꼴"
assert_not_contains "$RD" '--answered' "readme-new-words(AC5) 음성: README 가 --answered 를 말하지 않는다(양성 짝: 호출 줄)"
# readme-matches-behavior (통합 리뷰 F5 나 → AC5) — README 의 지휘자 qg 자리가 둘이고 답 넘기기 · 의도 점검 질문 문장이 없다
assert_contains "$RD" '머지 앞 · 이름으로 청한 리뷰' "readme-matches-behavior(AC5): README 가 지휘자 qg 자리 둘을 말한다"
assert_not_contains "$RD" '`--answered` 파일은' "readme-matches-behavior(AC5) 음성: 답 넘기기 문장이 없다(양성 짝: 자리 둘)"
assert_not_contains "$RD" '전에 한 답도 함께 보여 묻는다' "readme-matches-behavior(AC5) 음성: 전에 한 답을 보여 묻던 문장이 없다(양성 짝: 자리 둘)"
assert_not_contains "$RD" '같은 대상에 전에 한 답을 지난 리뷰 기록에서 모아' "readme-matches-behavior 음성: 같은 대상의 답만 모은다던 옛 문장이 없다"

# changelog-reenter-finished (재리뷰 2회차 M1 · D39) — 9.2.0 절이 판정 절로 가르는 고침과 앞 고침의 결정 번호를 적는다
CL920="$(awk '/^## \[9\.2\.0\]/{on=1; next} on && /^## \[/{exit} on' "$ROOT/plugins/spec-distill/CHANGELOG.md")"
[ -n "$CL920" ] && ok "changelog-reenter-finished: 9.2.0 절을 읽었다" || no "changelog-reenter-finished: 9.2.0 절이 비었다 — 아래 단언이 공허하다"
one "$CL920" '보고 없이 다시 싣는 것은 보관한 `result.md` 에 `## 판정` 절이 있을 때뿐이다' "changelog-reenter-finished(D39): 판정 절이 있을 때만 다시 싣는다는 줄"
one "$CL920" '되돌리기로 간다(결정 기록 D39).' "changelog-reenter-finished(D39): 그 줄이 D39 를 가리킨다"
one "$CL920" '`- 답 원문:` 줄을 가리킨다(결정 기록 D33 · D38).' "changelog-reenter-finished(D38): 갈래 3 · 4 · 5 고침 줄이 D33 · D38 을 가리킨다"
zero "$CL920" '`- 답 원문:` 줄을 가리킨다(결정 기록 D33).' "changelog-reenter-finished(D38) 음성: 그 줄이 D33 만 가리키던 옛 번호가 없다(양성 짝: D33 · D38)"

finish

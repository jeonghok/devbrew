#!/usr/bin/env bash
# R3 — 리더 경유 qg 리뷰 절차(skills/epic-conductor/references/qg-review.md)와 들어가는 문장. 정적 락이다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_qg_review_reference.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
QR="$ROOT/plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
[ -f "$QR" ] && ok "qg-review.md 가 있다" || { no "qg-review.md 가 없다"; finish; exit $?; }
sec() { awk -v h="$1" '/^```/{q=!q} !q&&$0==h{f=1;next} f&&!q&&/^## /{exit} f' "$QR"; }   # 절 본문(머리 줄 제외) — 펜스 안의 `## ` 줄은 절 머리가 아니다
once() { assert_eq "$(printf '%s\n' "$1" | grep -oF -- "$2" | wc -l | tr -d ' ')" "1" "$3"; }

ALL="$(cat "$QR")"
for h in '## 호출 줄' '## 자리' '## 담당자' '## 돌아왔을 때' '## 되돌리기' '## 보관'; do
  assert_eq "$(grep -cxF -- "$h" "$QR")" "1" "절 머리가 정확히 하나: ${h}"
  [ -n "$(sec "$h")" ] && ok "절 본문을 읽었다: ${h}" || no "절 본문이 비었다 — 아래 단언이 공허하다: ${h}"
done
# 의도 점검 걷어내기(AC5 · AC6) — 지운 절 머리가 없다(양성 짝: 위 남는 절 머리 여섯)
for h in '## 묻기' '## 「잘못 골랐다」 의 행선' '## 보관과 기록 파일' '### spec 승인 앞' '### 로드맵 끝' '### 기록 파일' '### 기록 브랜치' '### 이미 답한 것'; do
  assert_eq "$(grep -cxF -- "$h" "$QR")" "0" "지운 절 머리가 없다: ${h}"
done
CALL="$(sec '## 호출 줄')"
SITE="$(sec '## 자리')"
DISP="$(sec '## 담당자')"
BACK="$(sec '## 돌아왔을 때')"
KEEP="$(sec '## 보관')"
# 펜스 가운데 표지 글자가 든 첫 펜스의 본문(펜스 줄 제외)
fence_with() { printf '%s\n' "$1" | awk -v m="$2" '/^```/{ if (f) { if (index(b, m)) { printf "%s", b; exit } f=0; b="" } else { f=1; b="" } next } f { b = b $0 "\n" }'; }
# 줄 첫머리가 글자 p 인 줄의 수
starts() { printf '%s\n' "$1" | awk -v p="$2" 'index($0, p)==1' | wc -l | tr -d ' '; }

# L(x) — 글자가 정해진 문장
L_nodirect='리더 세션은 qg skill 을 직접 부르지 않는다 — 자리마다 담당자 하나를 백그라운드로 보내 이 줄을 부르게 한다.'  # Ruling: 옛 문장 그대로 — 「보내 이 줄을 부르게 한다」(담당자가 호출 줄을 부른다) 을 다른 테스트가 물지 않는다
L_norange='rc 가 3 이면 보내지 않고 「범위를 확인하지 못해 리뷰하지 못했다」 와 스크립트가 낸 사유를 보인다 — 범위를 추측해 맞추지 않는다. rc 가 4 면 보내지 않고 머지 커밋이 PR 캐시에 없다는 사실을 알린다.'  # Ruling: 옛 문장 그대로 — 「머지 커밋이 PR 캐시에 없다는 사실을 알린다」 을 다른 테스트가 물지 않는다
L_failed='범위를 확인하지 못했거나 머지 커밋이 없어 보내지 못한 리뷰와, 결과를 얻지 못해 「셀 수 없음」 으로 끝난 리뷰(결과 파일을 옮기지 못함 · 판정 없음 · 범위 어긋남 — `## 돌아왔을 때`)는 사용자에게 사유와 함께 보이고 `ledger add --section "쌓인 기록"` 으로 한 줄을 남긴다. 리더가 스스로 다시 보내지 않는다 — 사용자가 이름으로 청하면 그때 다시 시도한다.'   # Ruling: 옛 문장 그대로 — 「사용자가 이름으로 청하면 그때 다시 시도한다」 를 다른 테스트가 물지 않는다(:131 은 양성이라 겹쳐도 짝이 선다)
L_suitewait='스위트 잠금이 잡혀 있으면 qg 담당자를 보내지 않고 풀릴 때까지 기다린다. qg 담당자가 도는 동안 스위트 대조를 시작하지 않는다.'
L_raise='사용자가 되올릴 지적을 말하면 qg 를 다시 돌리지 않는다 — 그 지적을 「사용자가 되올림」 표시와 원래 심각도로 지휘 기록에 올리고, 머지 앞 자리면 다음 되돌리기에 원래 심각도로 넣는다(`## 되돌리기`).'  # Ruling: 옛 문장 그대로 — 「(`## 되돌리기`)」 을 다른 테스트가 물지 않는다
L_premerge='구현이 끝나기 전의 자리(구현 담당자가 아직 일하는 중에 이름으로 청한 머지 전 에픽)의 판정 줄과 코드 리뷰 지적은 보이기만 하고 구현을 막지 않으며, 그 에픽 설계문서의 `## 지휘 기록` 에 적어 설계 수정이나 구현의 입력으로 둔다. 올리는 글은 그 항목의 원문을 보관 폴더의 `findings-pre-merge.yaml`(없으면 보관한 `result.md` 의 그 줄)에서 읽어 싣는다. 구현이 끝난 뒤 이름으로 청한 머지 전 에픽의 막는 지적은 머지 앞과 같이 `## 되돌리기` 로 간다.'  # Ruling: 옛 문장 그대로 — 「구현이 끝난 뒤 … 머지 앞과 같이 `## 되돌리기` 로 간다」 을 다른 테스트가 물지 않는다

# AC1 · AC5 호출 줄 · 자리 표 — 호출 줄은 잠금 인자 하나만 싣는다(--origin · --answered 없음)
CALL_LINE="/quality-gates:quality-pipeline range <시작 커밋>..<끝 커밋> --suite-lock '<스위트 잠금 경로>'"
assert_eq "$(fence_with "$CALL" 'quality-pipeline range')" "$CALL_LINE" "AC5: 호출 줄 펜스가 잠금 인자 하나만 붙인 그 한 줄뿐"
once "$CALL" "$CALL_LINE" "AC5: 호출 줄이 호출 줄 절에 한 번"
for gone in '--origin' '--answered'; do
  assert_not_contains "$ALL" "$gone" "AC5 음성: ${gone} 가 파일 어디에도 없다(양성 짝: 호출 줄의 --suite-lock)"
done
assert_eq "$(printf '%s\n' "$ALL" | grep -oF 'quality-pipeline range' | wc -l | tr -d ' ')" "1" "AC1: quality-pipeline 을 부르는 꼴이 파일 전체에서 한 줄뿐"
assert_eq "$(printf '%s\n' "$ALL" | grep -oF '/quality-gates:quality-pipeline' | wc -l | tr -d ' ')" "1" "AC1: /quality-gates:quality-pipeline 호출이 파일 전체에서 한 번뿐(다른 꼴 --pr · 맨 호출 없음)"
once "$SITE" '| 자리 | 언제 | 시작 | 끝 |' "AC5: 자리 표 머리 줄이 네 칸으로 한 번"
assert_eq "$(printf '%s\n' "$SITE" | grep -c '^| 자리 | 언제 | 시작 | 끝 | ' | tr -d ' ')" "0" "AC5 음성: 자리 표 머리에 원문 · 「잘못 골랐다」 · 기록 칸이 없다(양성 짝: 네 칸 머리)"
rows="$(printf '%s\n' "$SITE" | awk -F'|' '/^\|/{c=$2; gsub(/^ +| +$/,"",c); if (c!="자리" && c !~ /^-+$/) print c}' | tr '\n' ',')"
assert_eq "$rows" "머지 앞,이름으로 청함," "AC5: 자리 표의 첫 칸이 차례로 자리 둘(spec 승인 앞 · 로드맵 끝 없음)"
ROW_PREMERGE='| 머지 앞 | 구현 담당자가 돌아와 구현 대조와 PR 열기(걸음 4)가 끝난 뒤, 걸음 5 의 스위트 대조 앞 | 그 PR 의 바탕 — 기본 브랜치에서 갈라진 커밋(`git merge-base origin/HEAD <브랜치>`). 앞 계획 브랜치에 쌓은 PR 이면 그 앞 브랜치의 끝 | 보낼 때의 브랜치 끝 |'
once "$SITE" "$ROW_PREMERGE" "AC5: 자리 표의 머지 앞 행이 네 칸 그대로 한 번"

# AC3 직접 부르지 않음 · 보내는 글 · 처분 · 되올림
once "$CALL" "$L_nodirect" "AC3: L(nodirect) 한 번"
assert_contains "$DISP" 'isolation: "worktree"' "AC3 양성 짝: 담당자를 격리 worktree 로 보낸다"
for lit in '한 번만 부른다' 'result.md' 'findings-pre-merge.yaml'; do
  assert_contains "$DISP" "$lit" "AC3 보내는 글: ${lit}"
done
for gone in 'intent-return.md' 'other_teams' 'intent-critic' '원문 파일'; do
  assert_not_contains "$DISP" "$gone" "AC6 음성: 보내는 글에 ${gone} 가 없다(양성 짝: result.md · findings-pre-merge.yaml)"
done
# 담당자의 끝맺음 차례 — 어긋나면 결과를 옮기기 전에 자리가 지워지거나, 끝난 자리가 남는다
SEND="$(fence_with "$DISP" '너는 qg 리뷰 담당자다')"
FINISH="$(printf '%s\n' "$SEND" | grep -E '^[0-9]+\. ')"
at() { printf '%s\n' "$FINISH" | grep -nF -- "$1" | cut -d: -f1 | tr '\n' ' '; }   # 낱말이 든 걸음 번호 전부
for pair in 'differential.yaml:1' 'archived:1' '배경 작업:2' '처음 브랜치:3' 'worker-done:4' '마지막 보고:5'; do
  assert_eq "$(at "${pair%:*}")" "${pair##*:} " "끝맺음: 「${pair%:*}」 은 걸음 ${pair##*:} 에만 있다"
done
MOVE="$(printf '%s\n' "$FINISH" | sed -n 1p)"
for lit in 'result.md' 'findings-pre-merge.yaml' 'differential.yaml'; do
  assert_contains "$MOVE" "$lit" "끝맺음: 옮길 파일 ${lit} 이 걸음 1 에 있다"
done
case "$FINISH" in *differential.yaml*archived*) ok "끝맺음: 복사가 거둠 표시보다 먼저다" ;; *) no "끝맺음: 거둠 표시가 복사보다 먼저다" ;; esac
HOLD="$(printf '%s\n' "$SEND" | grep -F 'devbrew-keep.txt 를 만들어')"   # 남길 때의 줄 — 셋이 한 줄에 있다
for lit in 'archived 를 두지 않' '3 · 4 를 하지 않' '`## 판정`'; do
  assert_contains "$HOLD" "$lit" "남길 때: $lit"
done
assert_contains "$DISP" '낮춘 지적엔 원래 심각도(`lowered_from`)와 낮춘 이유(`lowered_reason`)의 첫 문장' "R6: AC3 보내는 글 — 낮춘 지적의 원래 심각도 · 낮춘 이유를 합쳐지기 전 목록에서 싣는다(옛 「낮춘 지적 표 전부」)"
DLINE='**처분** — consumer=orchestrator · fail-closed · disclosure=담당자가 돌려준 판정 결과 · 지적 목록을 그 자리 이름과 함께 `### 결과 글` 대로 사용자에게 보이고, 판정 줄 원문 · 공시 줄은 보관 폴더의 파일로 가리킨다'
once "$DISP" "$DLINE" "R6: AC3 처분: 처분 줄이 글자 그대로 한 번"
PLINE="$(printf '%s\n' "$DISP" | grep -F -- '**처분** — consumer=orchestrator')"
[ -n "$PLINE" ] && ok "AC6: 처분 줄을 읽었다" || no "AC6: 처분 줄이 없다 — 아래 음성이 공허하다"
for gone in '의도 점검' '거른 질문' '질문 블록'; do
  assert_not_contains "$PLINE" "$gone" "AC6 음성: 처분 줄의 disclosure 에 ${gone} 가 없다(양성 짝: 위 처분 줄)"
done
a_n="$(printf '%s\n' "$DISP" | grep -nF 'Agent(' | head -1 | cut -d: -f1)"
d_n="$(printf '%s\n' "$DISP" | grep -nF -- "$DLINE" | head -1 | cut -d: -f1)"
if [ -n "$a_n" ] && [ -n "$d_n" ] && [ "$d_n" -gt "$a_n" ] && [ $((d_n - a_n)) -le 40 ]; then
  ok "R6: AC3 처분: 처분 줄이 Agent( 줄 아래 40줄 안"
else
  no "R6: AC3 처분: 처분 줄이 Agent( 줄 아래 40줄 안에 없다(Agent=${a_n:-없음} · 처분=${d_n:-없음})"
fi
DISC="${DLINE#*disclosure=}"
assert_contains "$(printf '%s\n' "$DISP" | grep -vF -- "$DLINE")" "$DISC" "R6: AC3 처분: disclosure 글이 처분 줄 밖 본문에도 있다(보이는 일이 절차에 있다)"
once "$DISP" "$L_raise" "AC3 되올림: L(raise) 한 번"
assert_contains "$DISP" 'qg 를 다시 돌리지 않는다' "AC3 되올림: qg 를 다시 돌리지 않는다"

# AC4 리더 쪽
assert_contains "$SITE" 'merged_pr_range.py --roadmap <로드맵> --pr <번호>' "AC4: 범위 확인 스크립트를 부른다"
once "$SITE" "$L_norange" "AC4: L(norange) 한 번"
assert_contains "$SITE" '바뀐 파일 수가 같다는 것은 근거로 쓰지 않는다' "AC4: 바뀐 파일 수는 근거가 아니다"
assert_not_contains "$ALL" '근거로 쓴다' "AC4 음성: 「근거로 쓴다」 가 없다"

# AC6 — 돌아온 결과는 보관한 result.md 로 세 갈래(얻지 못함 · 리뷰할 것 없음 · 얻음)로 가른다
assert_contains "$BACK" '결과를 가져오지 못했다 — <담당자가 적은 이유>' "AC6: result.md 를 옮기지 못했을 때 보이는 사유"
assert_contains "$BACK" '사유를 보이고,' "AC6: 얻지 못한 리뷰는 사유를 보인다"
assert_contains "$BACK" '`qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다`' "AC6: 판정이 없을 때의 사유"
assert_contains "$BACK" '`결과가 보낸 범위의 것이 아니다(<결과 start 앞 8자>..<결과 end 앞 8자>)`' "AC6: 범위가 어긋날 때의 사유"
once "$BACK" '(`## 범위` 가 없으면 값 없이 `(..)` 로 보인다)' "AC6: 범위 절이 없어도 같은 갈래(값 없이 (..) 로 보인다)"
once "$BACK" '담당자 보고에 지적 목록이 왔어도 싣지 않는다' "AC6: 범위가 어긋나거나 판정이 없으면 담당자 보고의 지적도 싣지 않는다"
once "$BACK" '관문이 까닭 3(지적 목록을 얻지 못함)으로 닫히고, `next` 가 「리뷰가 지적 목록을 얻지 못했을 때」 질문을 낸다' "AC6: 머지 앞이면 관문 까닭 3 · 「리뷰가 지적 목록을 얻지 못했을 때」 질문으로 간다"
SAR="$ROOT/plugins/spec-distill/scripts/qg_review_archive.py"
assert_contains "$(cat "$SAR")" 'NO_VERDICT = "qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다"' "AC6 결합: 판정 없음 사유가 back 이 쓰는 글자와 같다"
assert_contains "$(cat "$SAR")" 'OTHER_RANGE = "결과가 보낸 범위의 것이 아니다(%s..%s)"' "AC6 결합: 범위 어긋남 사유가 back 이 쓰는 글자와 같다"
assert_contains "$(cat "$ROOT/plugins/spec-distill/scripts/qg_review_state.py")" '3: "지적 목록을 얻지 못함"' "AC6 결합: 관문 까닭 3 의 이름이 스크립트와 같다"
# AC6 음 — 어느 갈래도 「막는 지적 없음」 으로 넘어가지 않는다: 돌아왔을 때 절에서 「막는 지적 없음」 이 든 줄은 모두 부정문이다
NOBLK="$(printf '%s\n' "$BACK" | grep -F '막는 지적 없음')"
[ -n "$NOBLK" ] && ok "AC6: 돌아왔을 때 절의 「막는 지적 없음」 줄을 읽었다" || no "AC6: 돌아왔을 때 절에 「막는 지적 없음」 을 막는 문장이 없다"
assert_eq "$(printf '%s\n' "$NOBLK" | grep -vF '「막는 지적 없음」 으로 넘어가지 않는다' | grep -c . | tr -d ' ')" "0" "AC6 음성: 돌아왔을 때 절에 「막는 지적 없음」 으로 넘어가는 문장이 없다(「넘어가지 않는다」 밖의 줄 0)"
for gone in 'intent-return' '`contract`' 'reviewed_base' 'reviewed_head' 'result_line' 'reason_text' 'answered_filtered' 'other_teams'; do
  assert_not_contains "$ALL" "$gone" "AC6 음성: 돌려주는 꼴의 ${gone} 를 읽지 않는다(양성 짝: result.md 의 판정 · 범위 절)"
done

# AC15
assert_contains "$CALL" '품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다' "AC15: qg 가 없을 때 알리는 글"
assert_contains "$(printf '%s\n' "$CALL" | grep -F '품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다')" '건너뛴다' "AC15: 그 줄에 건너뛴다"

# AC16
assert_contains "$SITE" 'ledger suite-lock --roadmap <로드맵>' "AC16: 스위트 잠금을 본다"
once "$SITE" "$L_suitewait" "AC16: L(suitewait) 한 번"
assert_contains "$SITE" '규모를 알리고 바로 보낸다' "AC16: 보내기 전에 규모를 알린다"

# AC22 — 다섯 상태는 불릿 머리
for head in '로드맵 —' '머지된 에픽 —' '설계문서가 브랜치에 있고 spec 승인 전인 에픽 —' 'spec 승인 뒤 · 머지 전인 에픽' '설계문서가 아직 없는 에픽 —'; do
  assert_eq "$(printf '%s\n' "$SITE" | grep -cF -- "- ${head}" | tr -d ' ')" "1" "AC22: 상태 불릿 머리 ${head}"
  assert_eq "$(printf '%s\n' "$SITE" | awk -v p="- ${head}" 'index($0, p)==1' | wc -l | tr -d ' ')" "1" "AC22: 줄 첫머리에 ${head}"
done
assert_contains "$SITE" 'PR 마다 한 번씩 보낸다' "AC22: 머지된 PR 이 여럿이면 PR 마다 한 번"

# AC23
once "$SITE" "$L_failed" "AC23: L(failed) 한 번"
assert_contains "$SITE" '리더가 스스로 다시 보내지 않는다' "AC23 양성: 리더가 스스로 다시 보내지 않는다"
assert_not_contains "$ALL" '스스로 다시 보낸다' "AC23 음성: 「스스로 다시 보낸다」 가 없다"
once "$SITE" '자리 글자는 보관 폴더 이름의 것과 같다(`premerge-pr<번호>` · `recheck-pr<번호>` · `asked`)' "AC23: 쌓인 기록 줄의 자리 글자가 보관 폴더 이름의 것과 같다(spec · end 없음)"
assert_not_contains "$ALL" 'merged-pr<번호>' "AC8(R4) 음성: 없어진 자동 자리의 자리 글자 merged-pr 가 없다(양성 짝: premerge-pr 자리 글자 줄)"

# AC24
once "$DISP" "$L_premerge" "AC24: L(premerge) 한 번"

# 리뷰할 것이 없던 실행(trivia · scope-empty)은 판정 줄을 그대로 보이고 끝낸다
assert_grep "$BACK" '리뷰할 것 없음[^.]*판정 줄을 그대로 보이고 끝낸다' "doc-path-skip: 「리뷰할 것 없음」 과 「판정 줄을 그대로 보이고 끝낸다」 가 한 문장에"

# AC6 보관
assert_contains "$KEEP" 'ledger resource-dir --roadmap <로드맵> --kind report --name qg-<대상>-<자리>-<날짜>' "AC6: 보관 폴더를 resource-dir 로 만든다"
assert_contains "$KEEP" '끝에 -2, -3 … 을 붙여 앞 사본을 덮지 않는다' "AC6: 같은 이름이면 -2, -3 을 붙여 덮지 않는다"
assert_contains "$KEEP" '(`premerge-pr<번호>` · `recheck-pr<번호>` · `asked`)' "AC6: 보관 폴더의 자리 글자가 쌓인 기록 줄과 같다(spec · end 없음)"
assert_not_contains "$ALL" '<로드맵 폴더>/reviews/' "AC5 음성: 기록 파일 이름 규칙이 없다 — 리뷰 기록 파일을 쓰지 않는다(양성 짝: 보관 폴더 자리 글자)"
# AC5 음성 — 기록 브랜치 · 이미 답한 것 · 의도 점검 질문 자리가 없다(양성 짝: 위 보관 · 아래 되돌리기의 질문 자리 셋)
for gone in 'qg_answered' 'type: roadmap-review' '기록 브랜치' '이미 답한 것' 'AskUserQuestion' '**의도 점검 질문.**' '**아직 묻지 못한 질문.**' 'repo_defaults.py'; do
  assert_not_contains "$ALL" "$gone" "AC5 음성: ${gone} 가 없다"
done

# 돌아왔을 때 차례 · rc 2 · rc 4 · 쌓인 기록 칸 · 보내는 글(측정)
L_rc2='rc 가 2 면 리더가 부른 꼴이 틀린 것이다 — 그 결과로는 보내지 않고 스크립트가 낸 stderr 줄을 보인 뒤, 부른 꼴을 고쳐 다시 부른다(`--pr` 은 `#` 없이 숫자만 쓴다).'   # Ruling: 옛 문장 그대로 — 「`--pr` 은 `#` 없이 숫자만 쓴다」 를 다른 테스트가 물지 않는다
L_rc4='rc 가 4 면 먼저 `ledger pr-refresh --roadmap <로드맵> --session <세션> --epic <에픽>` 을 돌린 뒤 스크립트를 한 번 더 부른다 — 그래도 4 면 아래 줄대로 보내지 않고 스크립트가 낸 줄을 보인다.'   # Ruling: 옛 문장 그대로 — 「그래도 4 면 … 스크립트가 낸 줄을 보인다」(rc 4 를 사용자에게 보이는 일)를 다른 테스트가 물지 않는다
L_cells='`ledger add --roadmap <로드맵> --session <세션> --section "쌓인 기록" --cells "<에픽 번호> · qg 리뷰 · <자리 글자> · <범위> · <판정 줄> · <보관 폴더 이름>"` 로 쓴다 — 에픽 칸에는 에픽 번호, 절 칸에는 `qg 리뷰`, 글 칸에는 자리 글자를 맨 앞에 두고 범위 · 판정 줄 · 보관 폴더 이름(마지막 경로 성분)을 잇는다.'  # Ruling: 옛 문장 그대로 — 「보관 폴더 이름(마지막 경로 성분)」 을 다른 테스트가 물지 않는다(:238–239 음성의 양성 짝)
L_cellsnq='보내지 못한 리뷰는 보관 폴더도 범위도 없으니 글 칸을 `<자리 글자> · <대상> · <사유>` 로 쓴다.'
L_skilltool='부르는 길은 Skill 도구다 — skill 은 `quality-gates:quality-pipeline`, args 는 위 호출 줄에서 skill 이름 뒤의 글 전부(`range` 부터 끝까지)다.'  # Ruling: 옛 문장 그대로 — 「(`range` 부터 끝까지)」 을 다른 테스트가 물지 않는다
b_fail="$(printf '%s\n' "$BACK" | grep -nF '1. **얻지 못함** — ' | head -1 | cut -d: -f1)"
b_none="$(printf '%s\n' "$BACK" | grep -nF '2. **리뷰할 것 없음** — ' | head -1 | cut -d: -f1)"
b_ok="$(printf '%s\n' "$BACK" | grep -nF '3. **얻음** — ' | head -1 | cut -d: -f1)"
if [ -n "$b_fail" ] && [ -n "$b_none" ] && [ -n "$b_ok" ] && [ "$b_fail" -lt "$b_none" ] && [ "$b_none" -lt "$b_ok" ]; then
  ok "M2 · AC6: 돌아왔을 때 — 얻지 못함 → 리뷰할 것 없음 → 얻음 차례로 본다(얻지 못함을 먼저)"
else
  no "M2 · AC6: 돌아왔을 때 세 갈래의 차례가 다르다(얻지 못함=${b_fail:-없음} · 없음=${b_none:-없음} · 얻음=${b_ok:-없음})"
fi
once "$SITE" "$L_rc2" "M3: 범위 스크립트 rc 2 — 부른 꼴을 고친다"
once "$SITE" "$L_rc4" "M3: 범위 스크립트 rc 4 — pr-refresh 뒤 한 번 더 부른다"
once "$SITE" "$L_cells" "M5 · AC6: 모든 리뷰의 쌓인 기록 줄 칸 대응 — 자리 글자 · 범위 · 판정 줄 · 보관 폴더 이름"
once "$SITE" "$L_cellsnq" "M5: 보내지 못한 리뷰의 쌓인 기록 줄 칸 대응"
assert_not_contains "$ALL" '<범위> · <결과 줄> · ' "통합 리뷰 F6 음성: 쌓인 기록 글 칸을 맨 「결과 줄」 로 적던 옛 칸이 없다(양성 짝: L(cells))"
assert_not_contains "$ALL" '(자리 · 범위 · 결과 줄)' "통합 리뷰 F6 음성: 쌓인 기록 줄을 맨 「결과 줄」 로 적던 옛 괄호가 없다(양성 짝: L(cells))"
assert_not_contains "$ALL" '로드맵 밖' "AC5 음성: 로드맵 단위 qg 리뷰가 없어 에픽 칸에 로드맵 밖을 쓰지 않는다(양성 짝: L(cells) 의 <에픽 번호>)"
once "$DISP" "$L_skilltool" "측정: 담당자는 Skill 도구로 부른다"
assert_contains "$(printf '%s\n' "$DISP" | awk 'index($0, "마지막 보고:")==1')" '절차에서 벗어난 것' "측정: 마지막 보고에 절차에서 벗어난 것"
assert_eq "$(printf '%s\n' "$DISP" | grep -cF 'suite_lock.py run' | tr -d ' ')" "0" "M4: 보내는 글 틀이 늘 싣는 것의 스위트 잠금 줄을 다시 싣지 않는다"
assert_contains "$DISP" '「늘 싣는 것」 가운데 자리 · 임시 폴더 · 금지 · 스위트 잠금 줄을 그대로 싣고' "M4 양성 짝: 늘 싣는 것의 줄은 그대로 싣는다"

# 통합 리뷰 뒤 반영 — 이미 보낸 것 · 스위트 잠금 · 돌아왔을 때 · qg 글자 결합
ssec() { awk -v h="$1" '/^```/{q=!q} !q&&$0==h{f=1;next} f&&!q&&/^##+ /{exit} f' "$QR"; }   # ### 절 본문(다음 ## · ### 머리 앞까지)
HEAD_="$(awk '/^## /{exit} 1' "$QR")"
SENT="$(ssec '### 이미 보낸 것')"
MERGED="$(ssec '### 이름으로 청함')"
FAILED="$(ssec '### 보내지 못했거나 셀 수 없이 끝난 리뷰')"
LOCK="$(ssec '### 스위트 잠금')"
STORE="$KEEP"
BEAT="$(ssec '### 한 박자')"
for v in "$SENT" "$MERGED" "$FAILED" "$LOCK" "$STORE" "$BEAT" "$HEAD_"; do
  [ -n "$v" ] && ok "### 절 본문을 읽었다(${#v}자)" || no "### 절 본문이 비었다 — 아래 단언이 공허하다"
done
L_stepmap='이 파일의 「걸음 N」 은 `conducting.md` 차례의 걸음이다 — 손 절차(`conducting-manual.md`)로 들어왔으면 걸음 4 는 손 절차 5(계획 · 구현), 걸음 5 는 손 절차 8(머지 전 확인), 걸음 7 은 손 절차 9(끝)로 읽고, 걸음 1 · 2 · 3 · 6 은 번호가 같다.'
L_order='머지 앞 자리가 아닌 리뷰(이름으로 청한 머지된 에픽 · 구현 담당자가 아직 일하는 중인 머지 전 에픽)의 보내는 차례는 규모 줄 → `### 스위트 잠금` 의 확인 → 보관 폴더 만들기와 `## 자원` 에 적기(`## 보관`) → 보내기 → 살아 있는 agent 줄 적기다.'
L_liverow='`ledger add --roadmap <로드맵> --session <세션> --section "살아 있는 agent" --cells "<하니스가 준 agent 이름> · <에픽 번호> · qg 리뷰 · <worktree> · <때>" --tmp <그 담당자의 임시 폴더>`'
L_livename='이름 칸 · 담당 칸은 다른 담당자처럼 하니스가 준 agent 이름이고, 그 담당자가 어느 자리의 것인지는 작업 표 줄의 근거 칸(보관 폴더 경로)으로 가린다.'  # Ruling: 옛 문장 그대로 — 「작업 표 줄의 근거 칸(보관 폴더 경로)으로 가린다」 을 다른 테스트가 물지 않는다(:282 음성의 양성 짝)
L_sentauto='자동 자리는 머지 앞과 그 좁은 재리뷰 둘이다.'
L_sentpre='`next` 가 상태 파일로 정한다(`## 머지 앞 리뷰 상태`) — 리더가 보관 폴더나 쌓인 기록 줄로 세지 않는다'
L_sentasks='이미 보낸 리뷰가 있어도 보낸다 — 사용자가 청했다. 구현이 끝난 머지 전 에픽은 `open --site asked` 가 받는지 정한다'
L_beat1='에픽 PR 마다 한 번(머지 앞)'
L_beat2='리더가 스스로 여는 PR(로드맵 수정 PR · 리더 수리 PR)에는 자동으로 걸지 않는다'
L_beat3='통합 리뷰 뒤 반영의 고침은 qg 를 다시 거치지 않는다'
L_sddef='`<SD>` 는 spec-distill 플러그인 폴더의 절대경로다.'
L_verdictfix='머지 앞의 막는 지적은 `## 되돌리기` 로'
L_fetchrange='범위 스크립트를 부르기 전에 `git fetch origin` 을 돌린다 — 걸음 1 의 받아오기 뒤에 머지된 PR 이면 머지 커밋이 아직 이 레포에 없다.'  # Ruling: 옛 문장 그대로 — 「— 걸음 1 의 받아오기 뒤에 머지된 PR 이면 머지 커밋이 아직 이 레포에 없다」 을 다른 테스트가 물지 않는다
L_specline='셀 수 없이 끝난 리뷰는 판정 줄 자리에 「셀 수 없음 — <사유>」 를 쓴다.'
L_qgdrop='절이 `qg 리뷰` 인 쌓인 기록 줄은 걸음 7 의 로드맵 수정 PR 만 본문에 싣고 뺀다 — 걸음 6 의 로드맵 수정 PR 은 이 줄을 싣지도 빼지도 않는다.'  # Ruling: 옛 문장 그대로 — 「걸음 6 의 로드맵 수정 PR 은 이 줄을 싣지도 빼지도 않는다」 을 다른 테스트가 물지 않는다
L_qgpending='`ledger pending` 은 절 칸을 보이지 않으니 글 칸 첫머리의 자리 글자로 가린다.'
L_lockfree='그 줄이 `스위트 잠금: 비어 있음` 이거나, `스위트 잠금:` 뒤의 까닭이 `주인 프로세스가 끝났다(남은 잠금)` · `주인 기록 없는 잠금` 이면 잡혀 있지 않은 것으로 보고 보낸다 — 남은 잠금은 다음에 잠금을 잡는 쪽이 치운다.'
L_lockorder='다른 PR 의 스위트 대조와 qg 담당자 보내기가 겹치면 기본은 스위트 대조를 먼저 하고 그 대조가 끝난 뒤 보내는 것이다 — 스위트 대조까지 간 PR 이 머지에 더 가깝다. 일의 모양이 다르면 판단하고 그 이유를 지휘 기록에 적는다.'  # Ruling: 옛 문장 그대로 — 「— 스위트 대조까지 간 PR 이 머지에 더 가깝다」 을 다른 테스트가 물지 않는다
L_innertests='전체 스위트를 따로 돌리지 않는다 — qg 안의 테스트 실행은 그대로 둔다.'
L_shownotice='빠진 채 돌았다는 알림 줄은 파일로 돌리지 않고 화면에 남긴다 — 담당자 보고 첫머리의 줄(「잠금 없이 돌았다 — …」 · 「합쳐지기 전 목록 없이 실었다 — …」), qg 가 무엇이 빠지거나 줄어든 채 돌았다고 알린 줄, qg 가 낸 겹침 줄(「차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — …」)을 글자 그대로 보인다.'   # Ruling: 옛 문장 그대로 — qg 가 빠진 채 돌았다고 알린 줄을 다른 테스트가 물지 않고, :266 음성의 양성 짝이다
L_relay='담당자가 미리 받은 답 밖의 질문에서 멈춰 (a) 요약 (b) 질문 원문을 돌려보냈으면 아래 차례를 보지 않는다 — 먼저 그 담당자의 worktree 가 아직 있는지 본다 — 지워졌으면 이어 부를 수 없으니 사용자에게 옮기지 않고 아래 세 갈래로 가린다.'
L_relayname='있으면 `<SD>/references/conductor-dispatch.md` 의 `## 사람 자리` 대로 사용자에게 옮기고, 답을 같은 담당자에게 이어 불러(`SendMessage`) 돌려준다. 「셀 수 없음」 으로 닫지 않는다. 그 relay 파일의 폴더는 `ledger resource-dir --roadmap <로드맵> --kind relay --name <에픽>` 이다.'
L_nofile='- 옮겨진 `result.md` 가 없으면 머지 앞 자리의 사유는 `back` 이 낸 `qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다` 이고(보이는 사유와 `next` 의 질문의 사유가 같다), 상태 파일이 없는 자리(이름으로 청한 머지된 에픽 · 구현 중인 에픽)의 사유는 「결과를 가져오지 못했다 — <담당자가 적은 이유>」 다.'
L_noverdict='- `result.md` 에 `## 판정` 절이 없거나 그 안에 `verdict:` 값이 없으면 사유는 `qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다` 다'
L_samerange='- `result.md` 의 `## 범위` 의 `start` · `end` 가 호출 줄에 쓴 시작 · 끝 커밋과 다르면(앞 8자로 견준다) 사유는 `결과가 보낸 범위의 것이 아니다(<결과 start 앞 8자>..<결과 end 앞 8자>)` 다'
L_storewhen='폴더는 스위트 잠금을 확인한 뒤에 만들고, 만들면 바로 `ledger add --roadmap <로드맵> --session <세션> --section "자원"` 으로 `## 자원` 에 적는다'  # Ruling: 옛 문장 그대로 — 「으로 `## 자원` 에 적는다」 을 다른 테스트가 물지 않는다
L_range8='범위는 `<시작 8자>..<끝 8자>` 로 적는다.'
L_workrow='`## 작업` 표에 `ledger add --roadmap <로드맵> --session <세션> --section "작업" --cells "qg 리뷰 · <자리 글자> · <에픽 번호> · 리뷰 중 · <같은 agent 이름> · <보관 폴더 경로>"` 로 한 줄을 적는다.'  # Ruling: 옛 문장 그대로 — 「`## 작업` 표에 … 로 한 줄을 적는다」 을 다른 테스트가 물지 않는다
once "$HEAD_" "$L_stepmap" "나 G: 걸음 번호는 지휘 순환의 것 — 파일 머리에 한 번"
once "$BEAT" "$L_order" "AC5: 머지 앞 밖의 보내는 차례(규모 → 잠금 → 폴더와 자원 → 보내기 → agent 줄)가 한 박자에 한 번"
assert_not_contains "$BEAT" '「이미 답한 것」 파일 만들기' "AC5 음성: 보내는 차례에 「이미 답한 것」 파일 만들기가 없다(양성 짝: L(order))"
once "$BEAT" "$L_liverow" "재리뷰 지적 4: 살아 있는 agent 줄의 칸 — 이름 칸은 하니스가 준 이름"
once "$BEAT" "$L_livename" "나 A: 이름 칸의 글자"
assert_not_contains "$ALL" '<이름> · <대상> · qg 리뷰' "나 A 음성: 살아 있는 agent 줄의 에픽 칸에 <대상>(roadmap) 이 없다(양성 짝: L(liverow))"
for v in L_sentauto L_sentpre L_sentasks; do
  once "$SENT" "${!v}" "AC5: 이미 보낸 것 — ${v}"
done
# 이미 보낸 것 — 자동 자리 둘은 상태 파일이 센다. 보관 폴더 · 쌓인 기록 줄로 세던 근거 목록과 셈은 없다
for gone in '1. 끝난 리뷰 — ' '2. 도는 중 — ' '3. 묻는 중 — ' '4. 결과가 왔다 — ' '5. 돌아오지 못한 리뷰 — ' '보내도 되는 횟수' 'ls-tree' '로드맵을 닫는 PR 이 머지된 로드맵' '앞쪽 경계도 같다'; do
  assert_not_contains "$SENT" "$gone" "AC5 음성: 이미 보낸 것에 옛 근거 목록 · 셈 「${gone}」 가 없다(양성 짝: L(sentpre))"
done
assert_not_contains "$SENT" 'premerge-pr3' "R9 m4 음성: 이미 보낸 것의 통째 견줌 예시가 머지 앞 자리 글자를 쓰지 않는다"
for gone in 'premerge-resend' '- 호출 · recheck-pr<번호> · ' '머지 앞과 그 좁은 재리뷰 · 로드맵 끝)은' 'spec-resend' 'roadmap-end'; do
  assert_not_contains "$ALL" "$gone" "R9 M8 · AC5 음성: 옛 표지 · 셈 글자 「${gone}」 가 없다(양성 짝: L(sentpre))"
done
# R4 — 머지 앞 자리
assert_eq "$(printf '%s\n' "$SITE" | grep -oF '에픽 머지 뒤' | wc -l | tr -d ' ')" "0" "AC8(R4) 음성: 「에픽 머지 뒤」 가 ## 자리 에 없다(양성 짝: 머지 앞 행 · L(sentpre))"
assert_not_contains "$ALL" '### 에픽 머지 뒤 — 범위' "AC8(R4) 음성: 에픽 머지 뒤 — 범위 절이 없다(양성 짝: 이름으로 청함 의 범위 스크립트 줄)"
assert_not_contains "$ALL" '그 폴더 경로를 덧붙인다' "행 31 음성: 쌓인 기록 줄에 폴더 경로를 덧붙이던 옛 문장이 없다(양성 짝: L(cells))"
assert_not_contains "$ALL" '그 폴더 경로를 글 칸에 담은' "행 31 음성: 끝난 리뷰를 폴더 경로로 찾던 옛 문장이 없다(양성 짝: L(cells))"
for v in L_beat1 L_beat2 L_beat3; do once "$BEAT" "${!v}" "premerge-unit · AC21: 한 박자 — ${v}"; done
assert_not_contains "$BEAT" '기록만 담은 PR' "AC5 음성: 한 박자에 기록 브랜치 흐름의 「기록만 담은 PR」 이 없다(양성 짝: L(beat2))"
assert_not_contains "$BACK" '괄호 안이 빈다' "AC6 음성: 범위 절이 없을 때를 「괄호 안이 빈다」 로 적던 옛 말이 없다(양성 짝: (..) 로 보인다)"
assert_not_contains "$BEAT" '설계에 한 번(spec 승인 앞)' "AC5 음성: 한 박자에 설계마다의 자동 자리가 없다(양성 짝: L(beat1))"
once "$HEAD_" "$L_sddef" "행 21: 파일 머리가 <SD> 를 스스로 정의한다"
once "$DISP" "$L_verdictfix" "R4 · AC5: 머지 앞의 막는 지적은 되돌리기로 · 이름으로 청한 머지된 에픽은 후속 PR"
assert_not_contains "$ALL" '머지 뒤 자리면 후속 PR' "R4 음성: 낮춘 지적을 머지 뒤 자리에서 후속 PR 로 올리던 옛 문장이 없다(양성 짝: L(raise))"
assert_not_contains "$ALL" '로 시작하는 보관 폴더가 있거나 `## 쌓인 기록`' "M8 음성: 보관 폴더가 있다는 것만으로 이미 보낸 것으로 치던 옛 문장이 없다(양성 짝: L(sentpre))"
assert_not_contains "$ALL" '이미 보냈는지 보는 확인은 걸음 6 의 자리에만 쓴다' "나 C 음성: 이미 보낸 것 확인을 걸음 6 에만 두던 옛 문장이 없다(양성 짝: L(sentauto))"
once "$SITE" '보낸 횟수를 세는 것은 머지 앞 자리뿐이다(위 `### 이미 보낸 것`)' "나 C: 이름으로 청한 머지된 에픽은 횟수를 세지 않는다"
once "$MERGED" "$L_fetchrange" "나 D: 범위 스크립트 앞에 fetch"
f_n="$(printf '%s\n' "$MERGED" | grep -nF -- "$L_fetchrange" | head -1 | cut -d: -f1)"
r_n="$(printf '%s\n' "$MERGED" | grep -nF -- '- 범위는 `python3 "<SD>"/scripts/merged_pr_range.py' | head -1 | cut -d: -f1)"
if [ -n "$f_n" ] && [ -n "$r_n" ] && [ "$f_n" -lt "$r_n" ]; then ok "나 D: fetch 줄이 범위 스크립트 줄보다 앞"; else no "나 D: fetch 줄이 범위 스크립트 줄보다 앞이 아니다(fetch=${f_n:-없음} · 스크립트=${r_n:-없음})"; fi
once "$FAILED" "$L_specline" "AC6: 셀 수 없이 끝난 리뷰의 쌓인 기록 줄은 판정 줄 자리에 「셀 수 없음 — <사유>」"
once "$FAILED" "$L_qgdrop" "나 B · M6: qg 리뷰 줄은 걸음 7 의 로드맵 수정 PR 에서만 뺀다(기록 브랜치 PR 갈래 없음)"
once "$FAILED" "$L_qgpending" "나 B: pending 출력에서 qg 리뷰 줄을 가리는 길"
once "$LOCK" "$L_lockfree" "나 H(1): 비었거나 주인이 끝난 잠금이면 보낸다"
SL="$(cat "$ROOT/plugins/spec-distill/scripts/suite_lock.py")"
assert_contains "$SL" '"스위트 잠금: 비어 있음"' "나 H(1) 결합: 비어 있음 글자가 suite_lock.py 에 있다"
assert_contains "$SL" '"주인 프로세스가 끝났다(남은 잠금)"' "나 H(1) 결합: 주인이 끝난 잠금 글자가 suite_lock.py 에 있다"
assert_contains "$SL" '"주인 기록 없는 잠금"' "나 H(1) 결합: 주인 기록 없는 잠금 글자가 suite_lock.py 에 있다"
assert_contains "$SL" '"스위트 잠금: %s — 주인 %s · 잡은 시각 %s"' "나 H(1) 결합: 잡힌 잠금 줄이 「스위트 잠금: <까닭> — 주인 …」 꼴이다"
once "$LOCK" "$L_lockorder" "나 H(2): 다음 PR 의 스위트 대조가 먼저(기본값과 판단)"
once "$DISP" "$L_innertests" "나 H(3): qg 안의 테스트 실행은 그대로 둔다"
once "$DISP" "$L_shownotice" "R6: 나 J · D34: 공시 줄은 파일로 가리키고 빠진 채 돈 알림 줄은 화면에 남긴다"
assert_not_contains "$ALL" '과 qg 가 무엇이 빠지거나 줄어든 채 돌았다고 알린 줄을 맥락 머리 바로 아래에' "D34 음성: 옛 문장이 없다(양성 짝: L(shownotice))"
assert_not_contains "$ALL" '담당자가 보고한 qg 공시 줄(「원문 없음」 · 「로드맵 없음」 · 거른 수 등)' "R6: 나 J 음성 — 공시 줄 전부를 화면에 보이던 옛 문장이 없다(양성 짝: L(shownotice))"
for gone in '원문 없음' '로드맵 없음' '답 이어지기 없이 돌았다'; do
  assert_not_contains "$ALL" "$gone" "AC6 음성: 의도 점검 · 답 이어지기의 알림 줄 「${gone}」 가 없다(양성 짝: L(shownotice))"
done
once "$BACK" "$L_relay" "나 E · 재리뷰: 옮기기 전에 담당자 worktree 가 있는지 본다"
once "$BACK" "$L_relayname" "나 E: 사람 자리대로 옮기고 이어 부른다 · relay 폴더 이름은 에픽"
b_first="$(printf '%s\n' "$BACK" | grep -v '^$' | head -1)"
assert_eq "$(starts "$b_first" "$L_relay")" "1" "나 E: 사람 자리 갈래가 돌아왔을 때 절의 맨 앞(첫 비지 않은 줄)"
once "$BACK" "$L_nofile" "AC6: 얻지 못함 — result.md 가 없음"
once "$BACK" "$L_noverdict" "AC6: 얻지 못함 — 판정이 없음"
once "$BACK" "$L_samerange" "AC6: 얻지 못함 — 결과가 보낸 범위의 것이 아님"
once "$STORE" "$L_storewhen" "AC5: 보관 폴더는 잠금 확인 뒤 만들고 바로 자원에 적는다"
once "$FAILED" "$L_range8" "나 C: 쌓인 기록 줄의 범위 꼴"
once "$BEAT" "$L_workrow" "재리뷰 지적 4: 작업 표 줄 — 담당은 같은 agent 이름 · 근거는 보관 폴더"
assert_not_contains "$ALL" '지금 보낼 끝 커밋' "재리뷰 지적 2 음성: spec 승인 앞을 끝 커밋으로 가르던 문장이 없다"
assert_not_contains "$ALL" '보관 폴더 이름(`qg-<대상>-<자리>-<날짜>`)을 써서' "재리뷰 지적 4 음성: 이름 칸을 보관 폴더 이름으로 쓰던 문장이 없다(양성 짝: L(livename))"

# 가 다섯째 · 나 K — qg 글자를 qg 파일에서 읽어 견준다(R4 가 바꾸면 빨개진다)
SKQ="$ROOT/plugins/quality-gates/skills/quality-pipeline/SKILL.md"
LOWLBL="$(awk 'index($0, "그 묶음의 지적들과 「"){sub(/^.*그 묶음의 지적들과 「/, ""); sub(/」 를 고를 수 있다.*$/, ""); print; exit}' "$SKQ")"
[ -n "$LOWLBL" ] && ok "qg 결합: 낮춘 지적 질문의 그대로 두기 라벨을 읽었다(${LOWLBL})" || no "qg 결합: 낮춘 지적 질문의 라벨을 qg SKILL.md 에서 읽지 못했다 — 아래 단언이 공허하다"
assert_contains "$DISP" "모든 묶음에 「${LOWLBL}」" "qg 결합: 미리 받은 답 — 낮춘 지적 질문의 라벨이 qg SKILL.md 와 같다"
# R4 — qg 본문에 범위 모드 끝내기 질문이 없다 → 미리 받은 답에서도 뺀다
once "$DISP" '모든 묶음에 「그대로 둔다」' "AC16(R4) 양성 짝: 미리 받은 답에 낮춘 지적의 「그대로 둔다」 한 번"
# Ruling: qg 담당자의 등급을 옮기면 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다 — 알림 줄의 꼴을 걷으며 이 자리를 무는 확인이 없어졌다
once "$DISP" 'qg 담당자를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다' "담당자 dispatch: 등급을 옮기면 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다"
assert_eq "$(printf '%s\n' "$ALL" | grep -oF '끝내기 질문' | wc -l | tr -d ' ')" "0" "AC16(R4) 음성: 범위 모드 끝내기 질문의 미리 받은 답이 없다"
assert_not_contains "$ALL" '지금 판정으로 끝내기' "AC16(R4) 음성: 「지금 판정으로 끝내기」 라벨이 없다"
L_lastfix='막는 지적과 새로 깨진 테스트의 원문(지적 목록과 같은 차례로 — 막는 지적은 그 항목의 파일 · 줄 · 심각도 · `summary` · `proposed_fix` 전부, 파일 없이 실었으면 고칠 목록의 그 줄, 새로 깨진 테스트는 `### 차등 회귀` 의 그 줄)을 글자 그대로'
once "$(printf '%s\n' "$DISP" | awk 'index($0, "마지막 보고:")==1')" "$L_lastfix" "R6: AC16(R4): 마지막 보고에 막는 지적 · 새로 깨진 테스트 원문을 합쳐지기 전 목록의 항목마다 글자 그대로"
# qg 결합 — 리더가 읽는 결과 파일의 절 이름(`## 판정` · `## 범위`)이 qg 의 result.md 꼴에 있다
SFF="$ROOT/plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
for h in '## 판정' '## 범위'; do
  assert_eq "$(grep -cxF -- "$h" "$SFF" | tr -d ' ')" "1" "qg 결합: result.md 꼴에 ${h} 절이 있다"
  assert_contains "$BACK" "\`${h}\`" "qg 결합: 돌아왔을 때가 result.md 의 ${h} 절을 읽는다"
done

# R4 — 되돌리기 · 좁은 재리뷰 · 머지 앞 「잘못 골랐다」 · 줄인 묻기 틀(AC10 · AC11 · AC12 · AC19 · AC20 · AC16 행 28)
RET="$(ssec '## 되돌리기')"
[ -n "$RET" ] && ok "되돌리기: 절 본문을 읽었다(${#RET}자)" || no "되돌리기: 절 본문이 비었다 — 아래 단언이 공허하다"
hb="$(grep -nxF '## 돌아왔을 때' "$QR" | head -1 | cut -d: -f1)"; hr="$(grep -nxF '## 되돌리기' "$QR" | head -1 | cut -d: -f1)"; hk="$(grep -nxF '## 보관' "$QR" | head -1 | cut -d: -f1)"
if [ -n "$hb" ] && [ -n "$hr" ] && [ -n "$hk" ] && [ "$hb" -lt "$hr" ] && [ "$hr" -lt "$hk" ]; then ok "되돌리기: 절이 돌아왔을 때 다음 · 보관 앞"; else no "되돌리기: 절 자리가 다르다(돌아왔을 때=${hb:-없음} · 되돌리기=${hr:-없음} · 보관=${hk:-없음})"; fi
line_of() { printf '%s\n' "$1" | awk -v p="$2" 'index($0, p)==1'; }   # 줄 첫머리가 p 인 줄
para() { printf '%s\n' "$1" | awk -v p="$2" 'index($0, p)==1{f=1} f&&/^$/{exit} f'; }   # 줄 첫머리가 p 인 줄부터 빈 줄 앞까지
R_REC="$(line_of "$RET" '- **돌아온 즉시 목록을 옮긴다.**')"
R_BLK="$(line_of "$RET" '- **막는 지적 · 차등 결함이 있으면**')"
# return-record-first (AC10 → R9) — 질문을 묻기 전에 `back` 이 원문을 상태 파일로 옮기고, 돌려보낼 목록은 render --kind return-list 가 짓는다
# (잇는 테스트: test_qg_review_state_sweep 의 test_each_row_yields_its_action · 위 mf-calls-script)
once "$RET" '질문을 묻기 전에' "return-record-first: 「질문을 묻기 전에」 가 되돌리기에 한 번"
assert_contains "$R_REC" '질문을 묻기 전에 `back` 을 부른다' "return-record-first(R9): 질문을 묻기 전에 back 을 부른다"
assert_contains "$R_REC" '보관 폴더의 파일에서 상태 파일로 글자 그대로 옮긴다' "return-record-first(R9): 원문은 back 이 상태 파일로 글자 그대로"
assert_contains "$R_REC" '돌려보내는 글의 목록은 `render --kind return-list` 가 상태 파일에서 짓는다' "return-record-first(R9): 돌려보낼 목록은 render --kind return-list"
assert_not_contains "$RET" 'PR 본문 `## qg 리뷰` 에 글자 그대로' "return-record-first(R9) 음성: 목록을 PR 본문에 적고 거기서 싣던 옛 문장이 없다(양성 짝: back · return-list)"
# return-questions-first (AC10) → 의도 점검 걷어내기: 막는 지적과 함께 오는 의도 점검 질문이 없다
assert_not_contains "$RET" '의도 점검 질문이 함께 오면' "AC5 음성: 되돌리기에 의도 점검 질문을 먼저 묻는 불릿이 없다(양성 짝: 막는 지적은 묻지 않고 돌려보낸다)"
assert_not_contains "$RET" '돌려보낸 뒤 묻' "return-questions-first 음성: 돌려보낸 뒤 묻는 차례가 없다"
# return-no-ask (AC10)
once "$RET" '묻지 않고' "return-no-ask: 「묻지 않고」 가 되돌리기에 한 번"
assert_contains "$R_BLK" '묻지 않고 구현 길로 돌려보낸다' "return-no-ask: 막는 지적은 묻지 않고 구현 길로"
once "$RET" '경로로 넘기지 않는다' "return-no-ask: 지적 목록을 경로로 넘기지 않는다"
once "$RET" '- **제안은 보이기만 한다.**' "return-no-ask: 제안은 보이기만 한다"
once "$RET" '원래 심각도로' "return-no-ask: 되올린 낮춘 지적은 원래 심각도로"
once "$RET" '사용자가 제안을 고르거나 낮춘 지적을 되올리면 그것만으로 되돌리기를 새로 연다' "return-no-ask(D32): 막는 지적 없이 끝난 리뷰에서도 되돌리기를 새로 연다"
for lit in 'superpowers:receiving-code-review' '`### 이어 부르기`' '`### 구현 agent`' '`SendMessage`'; do
  assert_contains "$R_BLK" "$lit" "return-no-ask: 돌려보내는 길 — ${lit}"
done
once "$RET" '`<SD>/references/conductor-dispatch.md` 의 `## 사람 자리` 대로 사용자에게 옮긴다 — 새 질문 자리가 아니다' "return-no-ask: 설계에 닿는 지적은 사람 자리 — 새 질문 자리가 아니다"
# return-per-finding-report (AC19)
once "$RET" '`고친 커밋 <해시>` · `반박 — <사유>` · `손대지 않음 — <사유>`' "return-per-finding-report: 지적마다 처리 하나"
assert_contains "$R_BLK" '`고친 커밋 <해시>` · `반박 — <사유>` · `손대지 않음 — <사유>`' "return-per-finding-report: 처리 셋이 돌려보내는 불릿에"
# 질문 자리 앵커 셋 — 파일에서 한 번 · 되돌리기 줄 첫머리 · 문단이 갈린다
for a in '**급한 배포.**' '**고치지 않은 막는 지적.**' '**두 번까지.**'; do
  assert_eq "$(printf '%s\n' "$ALL" | grep -oF -- "$a" | wc -l | tr -d ' ')" "1" "질문 자리 앵커가 파일에서 한 번: ${a}"
  assert_eq "$(starts "$RET" "- ${a}")" "1" "질문 자리 앵커가 되돌리기 줄 첫머리: ${a}"
done
UB="$(para "$RET" '- **고치지 않은 막는 지적.**')"
CAP="$(para "$RET" '- **두 번까지.**')"
assert_not_contains "$UB" '**두 번까지.**' "질문 자리: 고치지 않은 막는 지적 문단에 두 번까지 앵커가 없다(빈 줄로 갈린다)"
assert_not_contains "$CAP" '**고치지 않은 막는 지적.**' "질문 자리: 두 번까지 문단에 고치지 않은 막는 지적 앵커가 없다"
once "$CAP" '남기지 못한다' "두 번까지: 새로 깨진 테스트는 남기지 못한다"
once "$CAP" '선택지에서 뺀다' "두 번까지: 받지 않을 답은 보이지 않는다"
# order3 <문단> <라벨1> <라벨2> <라벨3> <이름>
order3() {
  o1="$(printf '%s\n' "$1" | grep -nF -- "  - 「$2」" | head -1 | cut -d: -f1)"
  o2="$(printf '%s\n' "$1" | grep -nF -- "  - 「$3」" | head -1 | cut -d: -f1)"
  o3="$(printf '%s\n' "$1" | grep -nF -- "  - 「$4」" | head -1 | cut -d: -f1)"
  if [ -n "$o1" ] && [ -n "$o2" ] && [ -n "$o3" ] && [ "$o1" -lt "$o2" ] && [ "$o2" -lt "$o3" ]; then ok "$5: 라벨 셋이 그 차례"; else no "$5: 라벨 셋의 차례가 다르다(${o1:-없음} · ${o2:-없음} · ${o3:-없음})"; fi
}
# urgent-ask(consumer-principles-design AC8) — 긴급 배포를 요청한 말이 있을 때만 돌려보내기 전에 묻는다
# (잇는 테스트: test_qg_review_state 의 test_urgent_* · test_qg_review_state_walk 의 test_walk_urgent*)
URG="$(para "$RET" '- **급한 배포.**')"
[ -n "$URG" ] && ok "urgent: 급한 배포 문단을 읽었다" || no "urgent: 급한 배포 문단이 없다 — 아래 단언이 공허하다"
assert_not_contains "$URG" '**고치지 않은 막는 지적.**' "urgent: 고치지 않은 막는 지적 문단과 빈 줄로 갈린다"
once "$URG" '사용자가 이 변경의 긴급 배포를 요청한 말이 있을 때만' "urgent: 묻는 조건"
once "$URG" '조사나 수정을 서두르라는 말은 들지 않는다' "urgent: 서두르라는 말은 아니다"
once "$URG" '구현 길로 돌려보내기 전에' "urgent: 돌려보내기 전에 묻는다"
order3 "$URG" '남은 지적을 적고 머지 준비로 간다' '고친 뒤 간다' '이 에픽을 멈춘다' "urgent"
once "$URG" '「돌려보낸다」 에서는 리뷰마다 한 번만 묻는다' "urgent: 리뷰마다 한 번만 묻는 것은 돌려보낸다 에서다"
once "$URG" '사용자가 마음을 바꾸면 새 답을 같은 법으로 적는다' "urgent: 보내기 전에 바뀐 답"
once "$URG" '`q-urgent`' "urgent: 정체"
once "$URG" '`original` 에 긴급 배포를 요청한 말을 글자 그대로' "urgent: 요청한 말을 글자 그대로"
once "$URG" '새로 깨진 테스트는 남기지 못한다' "urgent: 새로 깨진 테스트"
once "$URG" '고른 제안과 되올린 지적도 남게 된다' "urgent: 앞서 고른 것도 남는다"
once "$URG" '「두 번까지」 질문이 떠 있으면' "urgent: 질문 하나로 받는다"
once "$URG" '「한 번 더 돌려보낸다」 는 「고친 뒤 간다」 로 적는다' "urgent: 「두 번까지」 의 라벨을 급한 배포의 답으로 옮긴다"
once "$R_BLK" '긴급 배포를 요청했으면 돌려보내기 전에 아래 「급한 배포」 를 먼저 한다' "urgent: 묻지 않고 돌려보내는 불릿이 급한 배포를 먼저 가리킨다"
# 문서의 질문이 스크립트가 받는 글자와 같다 — 종류 · 정체 · 답 셋
URG_LITS="$(PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python3 -c '
import sys
sys.path.insert(0, sys.argv[1])
import qg_review_state as S
print("종류 「%s」" % S.ASK_URGENT)
print("`%s`" % S.ASK_URGENT_ID)
for c in S.CHOICES[S.ASK_URGENT]:
    print("  - 「%s」" % c)' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$(printf '%s\n' "$URG_LITS" | grep -c . | tr -d ' ')" "5" "urgent 결합: 스크립트에서 종류 · 정체 · 답 셋을 읽었다"
while IFS= read -r lit; do
  [ -n "$lit" ] || continue
  assert_contains "$URG" "$lit" "urgent 결합: 스크립트의 글자가 문단에 있다 — ${lit}"
done <<EOF
$URG_LITS
EOF
# unfixed-blocking-ask (AC19)
order3 "$UB" '다시 돌려보낸다' '반박을 받아들이고 남긴 지적으로 적는다' '이 에픽을 멈춘다' "unfixed-blocking-ask"
for l in '  - 「다시 돌려보낸다」' \
         '  - 「반박을 받아들이고 남긴 지적으로 적는다」' \
         '  - 「이 에픽을 멈춘다」'; do
  assert_eq "$(starts "$UB" "$l")" "1" "unfixed-blocking-ask: 선택지 줄 ${l%%」*}」"
done
once "$UB" '고친 커밋이 하나도 없이 돌아온 때도 같다' "unfixed-blocking-ask: 고친 커밋이 하나도 없이 돌아온 때도 같다"
once "$UB" '좁은 재리뷰가 통과해도 풀린 것으로 세지 않는다' "unfixed-blocking-ask: 좁은 재리뷰 판정과 무관하게 묻는다"
once "$UB" '어느 에픽의 질문인지' "unfixed-blocking-ask: 어느 에픽의 질문인지 알린다"
assert_contains "$UB" '답은 `record` 로 적는다 — 사유와 답은 상태 파일이 쥔다' "unfixed-blocking-ask(R9): 답은 record 로 — 상태 파일이 쥔다(잇는 테스트: test_return_line_and_empty_return_count)"
assert_not_contains "$UB" 'PR 본문' "unfixed-blocking-ask(R9) 음성: 사유와 답을 PR 본문에 적던 옛 문장이 없다(양성 짝: record)"
# unfixed-scope(consumer-principles-design AC10) — 사유가 범위 때문이면 넓힐지를 함께 묻고, 넓힌 답은 다시 보내는 글에 실린다
once "$UB" '사유가 범위인 지적이 있으면 그 사실과, 다시 돌려보내려면 범위를 넓힐지도' "unfixed: 범위 때문인 지적이 있을 때만 넓힐지도 묻는다"
once "$UB" '범위 때문인 지적이 없으면 범위는 묻지 않는다' "unfixed: 반박 · 쓸 처리 없음뿐이면 범위를 묻지 않는다"
once "$UB" '다시 보내기 전에' "unfixed: 넓힐지 말이 없으면 확인한다"
once "$UB" '`record` 로 적기 전에 한 번 확인한다' "unfixed: 확인은 답을 적기 전 — 적은 답은 그 리뷰에서 바꾸지 못한다"
once "$UB" '글자 그대로 그 답의 `original` 과 다음 보내는 글의 범위에 싣는다' "unfixed: 넓힌 말은 상태 파일과 다음 보내는 글로"
once "$UB" '고치지 않은 지적이 모두 범위 때문이면 다시 보내도 결과가 같으니 나머지 두 선택지로 답을 받고' "unfixed: 넓히지 않고 모두 범위 때문이면 나머지 두 선택지"
once "$UB" '다른 사유(반박 · 쓸 처리 없음)의 지적이 섞였으면 「다시 돌려보낸다」 답을 그대로 적고 같은 범위로 보낸다' "unfixed: 다른 사유가 섞였으면 그 답 그대로 같은 범위로 보낸다"
# 좁은 재리뷰 — 범위 · 여는 조건은 open 이 정한다.
# (잇는 테스트: test_recheck_start_is_last_obtained_end · test_display_has_no_paths(호출 줄 꼴) · test_qg_review_state 의 merge 커밋 케이스)
RC="$(para "$RET" '- **좁은 재리뷰.**')"
[ -n "$RC" ] && ok "좁은 재리뷰 문단을 읽었다" || no "좁은 재리뷰 문단이 없다 — 아래 단언이 공허하다"
once "$RC" '`next` 가 「열기」(`open --site recheck`)를 내면 연다' "recheck(R9): 좁은 재리뷰는 next 가 낸 open --site recheck 로 연다"
once "$RC" '`open` 이 git 에서 정한다' "recheck(R9): 범위 · 여는 조건은 open 이 git 에서 정한다"
assert_contains "$RC" '자리 글자는 `recheck-pr<번호>`' "recheck: 자리 글자 recheck-pr"
for gone in '`range <지난 리뷰의 끝>..<고친 뒤의 끝>`' '적어 둔 호출 줄에서 읽는다' '`- 호출 · ` 줄 가운데 마지막 줄' '같은 자리 글자 · 같은 범위의 줄이 이미 있으면 다시 적지 않는다'; do
  assert_not_contains "$ALL" "$gone" "recheck(R9) 음성: PR 본문 호출 줄로 범위를 정하던 옛 글자 「${gone}」 가 없다(양성 짝: open --site recheck)"
done
# recheck-cap-two (AC11)
once "$CAP" 'PR 하나에 두 번까지' "recheck-cap-two: PR 하나에 두 번"
once "$CAP" '따로 센다' "recheck-cap-two: 통합 리뷰의 재리뷰 횟수와 따로 센다"
assert_contains "$CAP" '첫 재리뷰를 보내기 전에 멈출 조건' "recheck-cap-two: 첫 재리뷰 전에 멈출 조건"
order3 "$CAP" '한 번 더 돌려보낸다' '남은 지적을 적고 머지 준비로 간다' '이 에픽을 멈춘다' "recheck-cap-two"
for l in '  - 「한 번 더 돌려보낸다」' \
         '  - 「남은 지적을 적고 머지 준비로 간다」' \
         '  - 「이 에픽을 멈춘다」'; do
  assert_eq "$(starts "$CAP" "$l")" "1" "recheck-cap-two: 선택지 줄 ${l%%」*}」"
done
assert_contains "$CAP" '멈출 조건(그 뒤에도 남는 지적을 어디에 적고 넘길지)을 `record` 의 `stop_rule` 로 적는다' "recheck-cap-two(R9): 멈출 조건은 record 의 stop_rule"
assert_contains "$CAP" '`next` 가 이 질문을 낸다' "recheck-cap-two(R9): 묻는 때는 next 가 낸다(잇는 테스트: test_cap_counts_only_obtained_rechecks · 훑기 test_cap_cases)"
assert_not_contains "$CAP" 'PR 본문' "recheck-cap-two(R9) 음성: 멈출 조건 · 답을 PR 본문에 적던 옛 문장이 없다(양성 짝: stop_rule · record)"
# recheck-intent-not-filtered (AC11) → 의도 점검 걷어내기: 좁은 재리뷰에 의도 점검 단계가 없다
assert_not_contains "$RET" '좁은 재리뷰의 의도 점검' "AC5 음성: 좁은 재리뷰의 의도 점검 불릿이 없다(양성 짝: 좁은 재리뷰 문단)"
# PR 본문 (AC19 → R9) — 절은 render --kind pr-body 의 글을 올린다 · 호출 줄 꼴(잇는 테스트: no-paths-to-reviewed · test_display_has_no_paths)
R_PR="$(line_of "$RET" '- **PR 본문.**')"
for lit in '`## qg 리뷰` 절은 `render --kind pr-body` 의 글을 올린다' '호출 줄은 `- 호출 · <자리 글자> · <범위>` 꼴까지다' '판정 줄' '사용자 답' '남긴 지적' '멈출 조건' '`## 통합 리뷰 인계` 절에도 받는 에픽과 함께' '리더는 그 절을 판단에 쓰지 않는다'; do
  assert_contains "$R_PR" "$lit" "PR 본문 불릿: ${lit}"
done
once "$R_PR" '긴급 배포를 요청한 말은 이 절 · 인계 절 · team 형식의 검수 결과 어디에도 싣지 않는다' "PR 본문 불릿: 긴급 배포를 요청한 말은 싣지 않는다"
assert_not_contains "$R_PR" '첫 리뷰가 돌아온 뒤와 좁은 재리뷰가 돌아올 때마다 고친다' "PR 본문 불릿(R9) 음성: 리더가 손으로 고치던 옛 문장이 없다(양성 짝: render --kind pr-body)"
assert_eq "$(printf '%s\n' "$RET" | grep -oF 'AskUserQuestion' | wc -l | tr -d ' ')" "0" "되돌리기: 도구 이름을 쓰지 않는다"
# 항목 (a)–(f)
once "$MERGED" '이름으로 청한 spec 승인 뒤 · 머지 전 에픽은 구현 담당자가 아직 일하는 중이면 이 줄대로, 구현이 끝난 뒤(구현 담당자가 돌아와 PR 을 연 뒤)면 위 자리 표의 「머지 앞」 줄대로 한다' "(a) 이름으로 청한 머지 전 에픽 — 구현 중 · 구현 뒤 갈래(설계 §2)"
assert_not_contains "$ALL" '머지 전 자리(spec 승인 앞 · 이름으로 청한 머지 전 에픽)' "(a) 음성: 이름으로 청한 머지 전 에픽을 통째로 막지 않는다던 옛 문장이 없다(양성 짝: L(premerge))"
assert_not_contains "$SITE" '구현이 끝난 머지 전 에픽은 에픽 브랜치' "(a)(R9) 음성: 이름으로 청함 행이 구현이 끝난 머지 전 에픽의 기록을 에픽 브랜치에 두던 옛 칸이 없다"
# AC5 — 이름으로 청함: spec 승인 전 에픽 · 로드맵 이름은 보내지 않고 알린다
once "$MERGED" '「설계는 spec 리뷰가 본다 — qg 로 볼 코드가 없다」 를 알리고 보내지 않는다' "AC5: spec 승인 전 에픽은 보내지 않고 알린다"
once "$MERGED" '「로드맵 단위 qg 리뷰는 없다 — 에픽 이름으로 청한다」 를 알리고 보내지 않는다' "AC5: 로드맵 이름은 보내지 않고 알린다"
for gone in '잘못 골랐다' '재분해 신호' '새 일의 씨앗' '원문은 에픽 묶음이다'; do
  assert_not_contains "$MERGED" "$gone" "AC5 음성: 이름으로 청함에 「${gone}」 가 없다(양성 짝: 범위 스크립트 줄)"
done
once "$FAILED" '옛 자동 자리의 `merged-pr` 에 PR 번호가 붙은 글자도 든다' "(d) 걸음 7 의 qg 리뷰 줄 거르기가 옛 merged-pr 자리 글자도 가린다"
assert_not_contains "$SENT" '- 머지 앞의 좁은 재리뷰 — 자리 글자는 `recheck-pr<번호>` 다.' "(e)(R9) 음성: 이미 보낸 것이 좁은 재리뷰를 세지 않는다 — 상태 파일이 센다(양성 짝: L(sentpre))"
assert_not_contains "$FAILED" '보낸 횟수에 세어 다시 보내지 않는다' "(e) · AC5 음성: 보내지 못한 리뷰 줄을 보낸 횟수에 세던 옛 문장이 없다(양성 짝: 머지 앞의 횟수는 상태 파일)"
# (c) → R9 — 머지 앞 보내기 차례는 open → … → send --phase start → 보내기 → send --phase done(잇는 테스트: test_walk_doc_fences_run)
L_ordermf='그 차례 대신 `open` → 규모 줄 → `### 스위트 잠금` 의 확인 → `send --phase start` → 보내기 → `send --phase done` → 살아 있는 agent 줄 적기의 차례로 보낸다'
once "$BEAT" "$L_ordermf" "이월 (c)(R9): 머지 앞 보내기 차례가 한 박자에 한 번"
once "$BEAT" '보관 폴더를 따로 만들지 않는다' "이월 (c)(R9): 머지 앞은 보관 폴더를 따로 만들지 않는다(open 이 한다)"
once "$BEAT" '호출 줄의 시작 · 끝 커밋은 `open` 이 낸 `범위 · <시작>..<끝>` 줄의 글자를' "이월 (c)(R9): 호출 줄의 범위는 open 이 낸 줄의 글자"
mo="$(printf '%s\n' "$BEAT" | grep -nF -- "$L_ordermf" | head -1 | cut -d: -f1)"; lo="$(printf '%s\n' "$BEAT" | grep -nF -- "$L_order" | head -1 | cut -d: -f1)"
[ -n "$mo" ] && [ -n "$lo" ] && [ "$lo" -lt "$mo" ] && ok "이월 (c)(R9): 머지 앞 차례가 머지 앞 밖 차례(L(order)) 뒤에서 그 차례를 대신한다" || no "이월 (c)(R9): 머지 앞 차례가 L(order) 뒤에 없다(order=${lo:-없음} · 머지 앞=${mo:-없음})"
o_open="$(printf '%s\n' "$L_ordermf" | awk '{print index($0, "`open`")}')"; o_start="$(printf '%s\n' "$L_ordermf" | awk '{print index($0, "`send --phase start`")}')"; o_done="$(printf '%s\n' "$L_ordermf" | awk '{print index($0, "`send --phase done`")}')"
[ "$o_open" -gt 0 ] && [ "$o_open" -lt "$o_start" ] && [ "$o_start" -lt "$o_done" ] && ok "이월 (c)(R9): open → send start → send done 차례" || no "이월 (c)(R9): open · send start · send done 의 차례가 다르다"
TEAMQ="$(line_of "$RET" '**team 형식 로드맵.**')"
[ -n "$TEAMQ" ] && ok "team 형식: 되돌리기 절에 team 형식 단락이 있다" || no "team 형식: 되돌리기 절에 team 형식 단락이 없다 — 아래 단언이 공허하다"
# team 단락(R9) — 같은 스크립트 · 대상 <과제>-plan<n> · --job-dir · 펜스는 render --kind team-fence 의 표시(잇는 테스트: team-sentences · team-review-qg)
for lit in '`conducting-team.md` 의 「검수 걸음의 qg」' '같은 스크립트와 상태 파일을 쓴다' '`--job-dir <과제 폴더>`' '`render --kind team-fence` 가 지은 글(바깥 펜스까지)을 싣는다' '그 펜스는 표시이고 리더는 거기서 판단하지 않는다' '`premerge-<과제>-plan<n>` · `recheck-<과제>-plan<n>` 이고' 'PR 이 열린 뒤에도 그 과제 · 계획의 자리 글자는 바꾸지 않는다'; do
  once "$TEAMQ" "$lit" "team 형식 단락: ${lit}"
done
# team 단락(consumer-principles-design AC10) — 보내는 글을 쓰지 않으니 같은 세 가지가 결정 기록으로 간다
for lit in '`superpowers:systematic-debugging`' '결정 기록' '`손대지 않음 — <사유>`' '그 지적만으로는 반려하거나 다음 시도를 열지 않는다'; do
  assert_contains "$TEAMQ" "$lit" "team: ${lit}"
done
once "$TEAMQ" '처리를 쓸 번호도 같은 기록에 적는다 — 검수 결과 펜스의 번호 전부가 아니라 `render --kind return-list` 가 낸 번호만이다.' "team: 처리를 쓸 번호는 돌려보낸 지적만이다"
# 담당자에게 실제로 가는 결정 기록 문구는 conducting-team.md 에 있다 — 두 문서가 같은 번호를 말해야 한다
CTQ="$(grep -F -- '- **검수 걸음의 qg.**' "$ROOT/plugins/spec-distill/references/conducting-team.md")"
once "$CTQ" '`막는 지적 <n>`(<돌려보낸 번호들>)마다 `고친 커밋 <해시>`' "team: 결정 기록 문구가 돌려보낸 번호만 말한다"
once "$CTQ" '번호는 `render --kind return-list` 가 낸 것만 적는다' "team: 번호의 출처가 return-list 다"
assert_not_contains "$CTQ" '펜스가 보인 `막는 지적 <n>` 번호마다' "team 음성: 펜스의 모든 번호에 처리를 쓰라는 옛 문구가 없다"
once "$CTQ" '사용자가 남긴 지적은 지적 목록에만 적고 반려로 세지 않는다' "team: 남긴 지적만으로 반려하지 않는다"
assert_not_contains "$TEAMQ" '거기서 세며' "team 형식 단락(R9) 음성: 펜스에 적고 거기서 세던 옛 문장이 없다(양성 짝: team-fence 표시)"
# 계획마다 PR 이 따로라 team 자리 글자에 계획 번호가 든다(둘째 계획의 리뷰가 첫 계획 폴더에 막히지 않게)
once "$TEAMQ" '계획마다 브랜치와 PR 이 따로라' "fix 1: team 자리 글자에 계획 번호를 넣는 까닭"
assert_eq "$(printf '%s\n' "$TEAMQ" | grep -oE '`(premerge|recheck|premerge-resend)-<과제>`' | wc -l | tr -d ' ')" "0" "fix 1 음성: 계획 번호 없는 team 자리 글자가 없다(양성 짝: -plan<n> 자리 글자 셋)"

# 레포 전용 값
for lit in 'origin/main' 'feature/' 'docs/superpowers'; do
  assert_not_contains "$ALL" "$lit" "레포 전용 값이 없다: ${lit}"
done
assert_contains "$ALL" 'origin/HEAD' "레포 전용 값 양성 짝: 기본 브랜치는 origin/HEAD"

# ── conducting.md 의 들어가는 문장(AC2 · AC13) — 절차는 qg-review.md 에만 있다
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
CD="$ROOT/plugins/spec-distill/references/conducting.md"
QE='`<SD>/skills/epic-conductor/references/qg-review.md` 를 읽고 그 자리('
LOOP="$(cd_loop | awk '$0=="## 지휘 순환"{f=1;next} f&&/^## /{exit} f')"
MAN="$(awk '$0=="## 손으로 따르는 절차"{f=1;next} f&&/^## /{exit} f' "$(cd_manual_file)")"
lstep() { printf '%s\n' "$LOOP" | awk -v n="$1" 'index($0, "### " n ". ")==1{f=1;next} f&&/^### /{exit} f'; }
mstep() { printf '%s\n' "$MAN" | awk -v n="$1" 'index($0, n ". ")==1{f=1;print;next} f&&/^[1-9]\. /{exit} f'; }
lhead() { printf '%s\n' "$LOOP" | awk 'index($0, "### 1. ")==1{exit} 1'; }
mhead() { printf '%s\n' "$MAN" | awk 'index($0, "1. ")==1{exit} 1'; }
cnt() { printf '%s\n' "$1" | grep -oF -- "$2" | wc -l | tr -d ' '; }
CDALL0="$(cd_all)"
[ -n "$LOOP" ] && [ -n "$MAN" ] && ok "conducting.md 의 두 절을 읽었다" || no "conducting.md 의 두 절이 비었다 — 아래 단언이 공허하다"
for pair in "5:머지 앞"; do
  n="${pair%%:*}"; name="${pair#*:}"
  assert_eq "$(cnt "$(lstep "$n")" "$QE")" "1" "지휘 순환 걸음 ${n}: 들어가는 문장 한 번"
  assert_contains "$(lstep "$n")" "${QE}「${name}」)" "지휘 순환 걸음 ${n}: 자리 이름 ${name}"
done
for pair in "8:머지 앞"; do
  n="${pair%%:*}"; name="${pair#*:}"
  assert_eq "$(cnt "$(mstep "$n")" "$QE")" "1" "손 절차 ${n}: 들어가는 문장 한 번"
  assert_contains "$(mstep "$n")" "${QE}「${name}」)" "손 절차 ${n}: 자리 이름 ${name}"
done
for w in "지휘 순환:$(lhead)" "손 절차:$(mhead)"; do
  t="${w%%:*}"; b="${w#*:}"
  assert_eq "$(cnt "$b" "${QE}「이름으로 청함」)")" "1" "${t} 머리: 이름으로 청함 한 번"
  assert_eq "$(cnt "$b" "$QE")" "1" "${t} 머리: 들어가는 문장은 그 한 번뿐"
done
for n in 3 7; do assert_eq "$(cnt "$(lstep "$n")" 'qg-review.md')" "0" "지휘 순환 걸음 ${n} 음성: 들어가는 문장이 없다(양성 짝: 아래 같은 걸음의 남은 문장)"; done
assert_contains "$(lstep 3)" '  - spec 리뷰: 설계문서는' "지휘 순환 걸음 3 양성 짝: spec 리뷰 줄이 남아 있다"
assert_contains "$(lstep 7)" '끝에서 끝 확인' "지휘 순환 걸음 7 양성 짝: 끝에서 끝 확인이 남아 있다"
for n in 3 9; do assert_eq "$(cnt "$(mstep "$n")" 'qg-review.md')" "0" "손 절차 ${n} 음성: 들어가는 문장이 없다(양성 짝: 아래 같은 절차의 남은 문장)"; done
assert_contains "$(mstep 3)" '**흐름과 설계.**' "손 절차 3 양성 짝: 절차 3 이 남아 있다"
assert_contains "$(mstep 9)" '**끝.**' "손 절차 9 양성 짝: 절차 9 가 남아 있다"
assert_eq "$(cnt "$(lstep 1)" '아직 묻지 못한 질문')" "0" "지휘 순환 걸음 1 음성: 아직 묻지 못한 질문 자리가 없다(양성 짝: 아래 같은 걸음의 머지 앞 리뷰 줄)"
assert_eq "$(cnt "$(mstep 1)" '아직 묻지 못한 질문')" "0" "손 절차 1 음성: 아직 묻지 못한 질문 자리가 없다(양성 짝: 아래 같은 절차의 머지 앞 리뷰 문장)"
assert_contains "$(lstep 1)" '머지 앞 리뷰: 머지 앞 리뷰가 있는 PR' "지휘 순환 걸음 1 양성 짝: 머지 앞 리뷰 줄이 남아 있다"
assert_contains "$(mstep 1)" '머지 앞 리뷰가 있는 PR(team 형식은 과제 · 계획)마다' "손 절차 1 양성 짝: 머지 앞 리뷰 문장이 남아 있다"
# R4 — 걸음 5 의 머지 앞 · 걸음 6 의 머지 뒤 qg 빼기 · 합치기 미루기(AC9 · AC11)
for n in 6; do
  assert_eq "$(cnt "$(lstep "$n")" 'qg-review.md')" "0" "AC9 음성: 지휘 순환 걸음 ${n} 에 qg 담당자를 보내는 문장이 없다(양성 짝: 걸음 5 의 머지 앞)"
  assert_eq "$(cnt "$(mstep "$n")" 'qg-review.md')" "0" "AC9 음성: 손 절차 ${n} 에 qg 담당자를 보내는 문장이 없다(양성 짝: 손 절차 8 의 머지 앞)"
  assert_eq "$(cnt "$(lstep "$n")" '머지 앞 리뷰를 보낸 뒤 그 PR 의 되돌리기가 끝나지 않은 브랜치는 끝난 뒤로 미룬다')" "1" "AC11: 지휘 순환 걸음 ${n} — 되돌리기가 끝나지 않은 브랜치는 합치기를 미룬다"
  assert_eq "$(cnt "$(mstep "$n")" '머지 앞 리뷰를 보낸 뒤 그 PR 의 되돌리기가 끝나지 않은 브랜치는 끝난 뒤로 미룬다')" "1" "AC11: 손 절차 ${n} — 되돌리기가 끝나지 않은 브랜치는 합치기를 미룬다"
done
assert_eq "$(cnt "$CDALL0" '에픽 머지 뒤')" "0" "AC9 음성: conducting.md 에 「에픽 머지 뒤」 자리 이름이 없다(양성 짝: 머지 앞 들어가는 문장)"
assert_eq "$(cnt "$(lstep 5)" '머지 앞 qg 리뷰와 되돌리기 → 관문(`gate`) → 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영(에픽 PR 은 머지 준비 담당자를 보내 맡기고, 리더가 스스로 연 PR 은 리더가 한다) → 결과 대조 → 머지 큐 · 보호 규칙 → 완료 전 확인')" "1" "AC9: 걸음 5 기본값의 차례 — 머지 앞 qg 리뷰 → 관문이 스위트 대조 앞(R9 §3)"
assert_not_contains "$(lstep 5)" '새로 채운 뒤 스위트 대조 → 통합 리뷰' "AC9 음성: qg 없이 스위트 대조부터 하던 옛 차례가 없다(양성 짝: 새 차례)"
S6J="$(lstep 6 | awk 'index($0, "- 판단:")==1')"
assert_eq "$(cnt "$S6J" '되돌리기가 끝나지 않은 브랜치에는 전하지 않는다')" "1" "fix 2: 걸음 6 판단 — 되돌리기 중인 브랜치에는 task 경계 merge 를 전하지 않는다"
assert_eq "$(cnt "$S6J" '다음 task 경계에서 merge 하라고 그 agent 에 전한다')" "1" "fix 2 양성 짝: 걸음 6 판단의 task 경계 merge 길은 남아 있다"
s6t="$(awk -v l="$S6J" 'BEGIN{a=index(l, "다음 task 경계에서 merge 하라고"); b=index(l, "되돌리기가 끝나지 않은 브랜치에는 전하지 않는다"); print (a>0 && b>a) ? 1 : 0}')"
assert_eq "$s6t" "1" "fix 2: 예외가 task 경계 merge 문장 뒤에 붙는다"
assert_eq "$(cnt "$(lstep 4)" '구현 담당자가 처음 돌아온 때(머지 앞 리뷰를 보내기 전)에만')" "1" "AC11: 걸음 4 — 기본 브랜치 합치기는 구현 담당자가 처음 돌아온 때에만"
assert_eq "$(cnt "$(lstep 4)" '되돌리기를 고치고 돌아온 때에는 합치지 않는다')" "1" "AC11: 걸음 4 — 되돌리기를 고치고 돌아온 때에는 합치지 않는다"
M8="$(mstep 8)"
m8q="$(printf '%s\n' "$M8" | grep -nF -- '- **머지 앞 qg 리뷰.**' | head -1 | cut -d: -f1)"
m8s="$(printf '%s\n' "$M8" | grep -nF -- '- **스위트 대조.**' | head -1 | cut -d: -f1)"
[ -n "$m8q" ] && [ -n "$m8s" ] && [ "$m8q" -lt "$m8s" ] && ok "AC9: 손 절차 8 — 머지 앞 qg 리뷰 불릿이 스위트 대조 앞" || no "AC9: 손 절차 8 — 머지 앞 qg 리뷰 불릿이 스위트 대조 앞에 없다(qg=${m8q:-없음} · 스위트=${m8s:-없음})"
assert_contains "$(printf '%s\n' "$M8" | grep -F -- '- **머지 앞 qg 리뷰.**')" "${QE}「머지 앞」)" "AC9: 손 절차 8 의 머지 앞 qg 리뷰 불릿이 들어가는 문장을 가진다"
assert_eq "$(cnt "$(printf '%s\n' "$M8" | grep -F -- '- **머지 앞 qg 리뷰.**')" '에픽 PR 이면 스위트 대조 앞에 품질 게이트 리뷰는')" "1" "AC9: 손 절차 8 의 머지 앞 qg 리뷰 불릿이 「스위트 대조 앞에」 를 낱말로 말한다"
assert_eq "$(cnt "$(printf '%s\n' "$M8" | head -1)" 'PR 마다 아래 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 셋을 한다')" "1" "손 절차 8 머리: 「아래 셋」 이 어느 셋인지 이름으로 말한다(qg 불릿은 그 앞에 따로)"
assert_eq "$(cnt "$(lstep 5 | grep -F -- '- 기록:')" '머지 앞 qg 리뷰 → 상태 파일(`qg_review_state.py` 만 쓴다) · PR 본문 `## qg 리뷰` 는 `render --kind pr-body` 의 글.')" "1" "AC9(R9 §5 · §6): 걸음 5 기록 줄 — 상태 파일 · PR 본문은 render 의 글"
assert_not_contains "$(lstep 5 | grep -F -- '- 기록:')" '머지 앞 qg 리뷰 → PR 본문 `## qg 리뷰`.' "AC9 음성(R9): 기록 줄이 PR 본문 절을 qg 리뷰의 기록 자리로 적던 옛 글이 없다(양성 짝: 상태 파일)"
assert_contains "$RET" '`## qg 리뷰`' "AC9 결합: qg-review.md 되돌리기가 같은 PR 본문 절 이름 \`## qg 리뷰\` 을 쓴다"
# 걸음 1 행 22 · 걸음 7 행 21 · 23 (AC16)
assert_eq "$(cnt "$(lstep 5)" '품질 게이트가 설치돼 있지 않을 때는 `qg-review.md` 의 `## 호출 줄` 대로 한다')" "1" "행 21: 걸음 5 의 설치 안 됨은 qg-review.md 의 호출 줄을 가리킨다"
assert_eq "$(cnt "$CDALL0" '설치돼 있지 않다')" "0" "행 21 음성: 「설치돼 있지 않다」 규칙이 conducting.md 에 없다(양성 짝: qg-review.md 호출 줄에 한 번)"
assert_eq "$(cnt "$CALL" '설치돼 있지 않다')" "1" "행 21 양성 짝: 「설치돼 있지 않다」 규칙이 qg-review.md 의 호출 줄에 한 번"
assert_eq "$(cnt "$(lstep 7)" '--name roadmap')" "0" "행 23 음성: 걸음 7 에 로드맵 담당자 relay 폴더 대조가 없다(양성 짝: 걸음 7 의 끝에서 끝 확인)"
# team 형식 절의 검수 걸음 qg(AC10 · AC11 · AC13 · AC19)
team_sec="$(awk '$0=="## team 형식 로드맵"{f=1;next} f&&/^## /{exit} f' "$(cd_team_file)")"
TQ="$(printf '%s\n' "$team_sec" | awk 'index($0, "- **검수 걸음의 qg.**")==1')"
assert_eq "$(starts "$team_sec" '- **검수 걸음의 qg.**')" "1" "team 형식: 「검수 걸음의 qg」 불릿이 줄 첫머리에 한 번"
for lit in '`quality-gates:quality-pipeline`' '다음 시도의 구현 결과 파일' '과제 결정 기록의 한 줄' '연속 실패 멈춤을 상한으로 쓰지 않는다' \
           '지적 목록 아래 펜스에는 `render --kind team-fence` 가 지은 글' 'PR 이 열리면 그 내용을 본문 `## qg 리뷰` 로 옮긴다'; do
  once "$team_sec" "$lit" "team 형식: ${lit}"
  assert_contains "$TQ" "$lit" "team 형식: 「검수 걸음의 qg」 불릿 안에 ${lit}"
done
assert_contains "$TQ" "${QE}「머지 앞」)" "team 형식: 검수 걸음의 qg 는 머지 앞 자리를 가리킨다"
assert_not_contains "$team_sec" '과제 결정 기록의 줄로 적고 거기서 센다' "team 형식 음성(P3 그대로 두면): 기록을 결정 기록 줄로 세는 다른 갈래가 없다(양성 짝: 지적 목록 아래 펜스)"
# AC2 음성 + 양성 짝 — 절차가 새지 않았다
CDALL="$(cd_all)"
assert_not_contains "$CDALL" '로드맵 시작 커밋부터' "AC2: 범위 절차(로드맵 시작 커밋부터)가 conducting.md 에 없다"
assert_contains "$(lstep 5)" "$QE" "AC2 양성 짝: 걸음 5 는 들어가는 문장을 가진다"
for lit in 'merged_pr_range.py' 'qg-<대상>-<자리>'; do
  assert_not_contains "$CDALL" "$lit" "절차가 새지 않았다: conducting.md 에 ${lit} 없음"
  assert_contains "$ALL" "$lit" "양성 짝: qg-review.md 에는 ${lit} 가 있다"
done
# 의도 점검 걷어내기 — 지운 절차의 글자는 qg-review.md 에도 conducting.md 에도 없다(양성 짝: 위 두 글자)
for lit in 'intent-return.md' '의도 점검 <n>' 'reviews/<YYYY-MM-DD>'; do
  assert_not_contains "$CDALL" "$lit" "절차가 새지 않았다: conducting.md 에 ${lit} 없음"
  assert_not_contains "$ALL" "$lit" "AC5 음성: qg-review.md 에도 ${lit} 가 없다"
done
assert_not_contains "$(lstep 7)" 'skill 목록에 `quality-gates:quality-pipeline` 이 없으면' "행 21 음성: 걸음 7 이 설치 안 됨 규칙을 따로 두지 않는다(양성 짝: 호출 줄을 가리키는 문장)"
# conducting.md 걸음 6 · 7 — 한 구절씩
L_cd6='아직 설계문서로 옮길(`ledger flush`) 줄은 두고, 절이 `qg 리뷰` 인 줄은 싣지 않고 둔다(걸음 7 의 로드맵 수정 PR 이 싣고 뺀다).'  # Ruling: 옛 문장 그대로 — 「아직 설계문서로 옮길」 을 다른 테스트가 물지 않는다(:544 음성의 양성 짝)
L_cd7='기록만 담은 로드맵 수정 PR 로 싣고'
assert_eq "$(cnt "$(lstep 6)" "$L_cd6")" "1" "재리뷰 지적 6: conducting.md 걸음 6 기록 칸 — qg 리뷰 줄은 싣지 않고 둔다"
assert_eq "$(cnt "$(lstep 7)" "$L_cd7")" "1" "재리뷰 지적 5: conducting.md 걸음 7 — 기록만 담은 로드맵 수정 PR 로 싣는다"
assert_not_contains "$(lstep 6)" '아직 설계문서로 옮길(`ledger flush`) 줄은 두고.' "나 B 음성: 걸음 6 의 옛 구절이 없다(양성 짝: L(cd6))"

SK="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
SKSEC() { awk -v h="$1" '/^```/{q=!q} !q&&$0==h{f=1;next} f&&!q&&/^## |^### /{exit} f' "$SK"; }
for lit in 'qg 담당자(에픽 PR 마다 머지 앞 1 · 좁은 재리뷰 PR 마다 기본 2 — 사용자가 더 열 수 있다)'; do
  assert_eq "$(cnt "$(SKSEC '### 4. 규모 공시')" "$lit")" "1" "SKILL.md 규모 공시: ${lit} 한 번"
done
assert_eq "$(cnt "$(SKSEC '### 4. 규모 공시')" '로드맵 끝 qg 담당자')" "0" "SKILL.md 규모 공시 음성: 로드맵 끝 qg 담당자를 더하던 글이 없다(양성 짝: 에픽 PR 마다 머지 앞 1)"
assert_not_contains "$(cat "$SK")" '머지된 PR 마다 1' "SKILL.md 규모 공시 음성: 머지 뒤 qg 담당자를 세던 옛 글이 없다(양성 짝: 에픽 PR 마다 머지 앞 1)"
assert_eq "$(cnt "$(SKSEC '## 보이기')" '의도 점검 질문')" "0" "SKILL.md 보이기 음성: 의도 점검 질문 문장이 없다(양성 짝: 아래 qg-review.md 를 가리킨다)"
assert_contains "$(SKSEC '## 보이기')" 'references/qg-review.md' "SKILL.md 보이기: qg-review.md 를 가리킨다"

# AC18 — README Prerequisites 의 quality-gates 줄(절 본문에서 읽는다) · dependencies.md 의 없을 때 칸
RDME="$ROOT/plugins/spec-distill/README.md"
DEPS="$ROOT/plugins/spec-distill/dependencies.md"
PREQ="$(awk '$0=="## Prerequisites"{f=1;next} f&&/^## /{exit} f' "$RDME")"
QGL="$(printf '%s\n' "$PREQ" | awk 'index($0, "- **quality-gates**")==1')"
[ -n "$QGL" ] && ok "README Prerequisites 절 본문의 quality-gates 줄을 읽었다" || no "README Prerequisites 절 본문에 quality-gates 줄이 없다 — 아래 AC18 단언이 공허하다"
for lit in '머지 앞 · 이름으로 청한 리뷰' '품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다' '리뷰할 diff 없음'; do
  assert_contains "$QGL" "$lit" "AC18 README: quality-gates 줄에 ${lit}"
done
assert_not_contains "$QGL" '걸음 7 이 범위 입력을 받으면' "AC18 음성 짝: quality-gates 줄에 걸음 7 범위 입력 문구가 없다"
assert_contains "$(awk 'index($0, "| quality-gates |")==1' "$DEPS")" '자리 둘' "AC18 dependencies.md: quality-gates 행 「없을 때」 칸에 자리 둘"

# 세션 담당자 되돌리기 · 걸음 4 대응 · P18 실례
RETX="$(sec '## 되돌리기')"
once "$RETX" '구현 담당자가 세션 담당자였으면 그 세션은 돌아왔을 때 이미 거둬 닫혔으니 이어 부를 수 없다' "IR1: 되돌리기에 세션 담당자였던 구현 담당자는 이어 부를 수 없다"
once "$RETX" '`<SD>/references/conductor-dispatch.md` 의 `## 세션 담당자` 대로 새 세션을 같은 브랜치로 보내고, 지적마다의 처리는 그 세션의 결과 파일에서 읽는다' "IR1: 새 세션을 보내고 처리는 결과 파일에서 읽는다"
assert_contains "$(grep -F '걸음 4 는 손 절차 5' "$QR")" '걸음 4 는 손 절차 5(계획 · 구현)' "IR4: 대응 줄에 걸음 4 → 손 절차 5"
CDOC="$(cd_all)"
assert_eq "$(printf '%s\n' "$CDOC" | awk '/^### 4\. 돌아오기/{f=1;next} f&&/^### /{exit} f' | grep -c '세션 담당자 거두기' | tr -d ' ')" "1" "IR4 짝: 걸음 4 는 돌아오기(세션 담당자 거두기가 든 걸음)"
assert_contains "$(printf '%s\n' "$CDOC" | grep -E '^5\. \*\*계획 · 구현')" '돌아오면 AC 보고' "IR4 짝: 손 절차 5 는 계획 · 구현이고 돌아옴을 다룬다"
once "$RETX" '- **두 번까지.**' "IR3: 되돌리기에 「두 번까지」 상한이 실재한다"

# ── R9 — 머지 앞 자리는 상태 스크립트를 부르고 그 답대로 한다 · 기록은 기록 브랜치에(설계 §1–§4 · §6–§9)
SST="$ROOT/plugins/spec-distill/scripts/qg_review_state.py"
SSF="$ROOT/plugins/spec-distill/scripts/qg_review_file.py"
MF="$(sec '## 머지 앞 리뷰 상태')"
[ -n "$MF" ] && ok "R9: 머지 앞 리뷰 상태 절을 읽었다(${#MF}자)" || no "R9: 머지 앞 리뷰 상태 절이 없다 — 아래 단언이 공허하다"
# mf-calls-script (AC1 · AC8) — 두 절의 머지 앞 갈래가 `next` 를 부르고, 명령마다 부르는 때 넷 · next 의 할 일 꼴이 표에 모두
NEXT_SENT='`next` 를 부르고 그 할 일대로 한다'
for pair in "돌아왔을 때:$BACK" "되돌리기:$RET"; do
  assert_contains "${pair#*:}" "$NEXT_SENT" "mf-calls-script: ${pair%%:*} 의 머지 앞 갈래가 next 를 부르고 그 할 일대로 한다"
done
[ -n "$(fence_with "$MF" 'qg_review_state.py next ')" ] && ok "mf-calls-script: next 를 부르는 펜스가 있다" || no "mf-calls-script: next 를 부르는 펜스가 없다"
for lit in '보내기 직전에 `send --phase start` 를 부른다' '보낸 뒤에 `send --phase done --worker <하니스가 준 agent 이름>` 을 부른다' \
           '담당자가 돌아오면 `back` 을 부른다' \
           '구현 길로 돌려보내면 보낸 즉시 `record` 의 `return` 을 적는다'; do
  once "$MF" "$lit" "mf-calls-script: 명령마다 부르는 때 — ${lit}"
done
once "$MF" '그 사실이 맞으면 그 줄이 말하는 대로 한다' "urgent: 리더가 가린다 줄은 그 줄이 말하는 대로 한다"
once "$MF" '사용자가 이 변경의 긴급 배포를 요청했는지' "urgent: 리더가 가리는 사실에 긴급 배포 요청이 든다"
once "$(line_of "$MF" '| `answer` |')" '「급한 배포」 는 띄운 질문 없이 적고' "urgent: answer 는 급한 배포를 띄운 질문 없이 받는다"
once "$(line_of "$MF" '| `answer` |')" '`original` 이 비면 받지 않는다' "urgent: 요청한 말이 비면 받지 않는다"
once "$MF" '`record` 가 내는 첫 줄은 살아 있는 담당자를 모르고 지은 줄이라 그 줄만 보고 다음 명령을 부르지 않는다' "mf-calls-script: record 뒤에는 next --alive 로 다시 본다"
# worker-ask-before-back (AC8) — 담당자가 옮긴 질문은 back · next 보다 먼저 worker_ask 로 적는다.
# worker_ask 는 단계 「보냄」 에서만 받아, back 을 먼저 부르면 그 질문을 적지 못하고 「지적 목록을 얻지 못함」 으로 떨어진다.
# 네 진입점(next 문단 · 명령마다 부르는 때 · 돌아왔을 때의 머지 앞 문단 · 되돌리기 첫머리)마다 worker_ask 가 back 앞에 온다.
L_wab='받는 즉시 `back` 보다 먼저 `record` 의 `worker_ask` 로 적고 `next` 를 부른다'
once "$MF" "$L_wab" "worker-ask-before-back: 명령마다 부르는 때의 worker_ask 불릿이 back 보다 먼저 적게 한다"
once "$MF" '그렇게 멈춘 게 아니면 담당자가 돌아오면 `back` 을 부른다' "worker-ask-before-back: back 불릿이 질문에서 멈춰 돌아온 경우를 뺀다"
w_at="$(printf '%s\n' "$MF" | grep -nF -- "$L_wab" | head -1 | cut -d: -f1)"
b_at="$(printf '%s\n' "$MF" | grep -nF -- '담당자가 돌아오면 `back` 을 부른다' | head -1 | cut -d: -f1)"
[ -n "$w_at" ] && [ -n "$b_at" ] && [ "$w_at" -lt "$b_at" ] && ok "worker-ask-before-back: worker_ask 불릿이 back 불릿 앞에" || no "worker-ask-before-back: worker_ask 불릿이 back 불릿 앞에 없다(worker_ask=${w_at:-없음} · back=${b_at:-없음})"
once "$MF" 'qg 담당자가 미리 받은 답 밖의 질문에서 멈춰 돌아왔으면 `next` 보다 먼저 `record` 의 `worker_ask` 로 그 질문을 적는다' "worker-ask-before-back: next 를 부르는 때의 문단이 worker_ask 를 먼저 적게 한다"
# 돌아왔을 때의 머지 앞 문단 — 이어 부를 수 있는 담당자가 질문을 돌려주면 back 없이 worker_ask → next, 답 뒤에는 기다린다
L_bwa='미리 받은 답 밖의 질문에서 멈춰 돌아왔고 그 담당자의 worktree 가 아직 있으면 `back` 을 부르지 않는다 — 위 문단대로 `record` 의 `worker_ask` 를 적고 `next` 를 부른다'
once "$BACK" "$L_bwa" "worker-ask-before-back: 돌아왔을 때의 머지 앞 문단 — 질문을 돌려준 담당자는 worker_ask → next"
once "$BACK" '같은 담당자를 이어 부른 뒤에는 그 담당자가 끝나기를 기다린다' "worker-ask-before-back: 돌아왔을 때의 머지 앞 문단 — 답을 적고 이어 부른 뒤에는 기다린다"
L_resume='답을 `record` 의 `answer` 로 적은 뒤에는 `next` 를 부르기 전에 같은 담당자를 이어 부르고, 그 이름을 `--alive` 로 넘겨 `next` 를 부른다'
once "$BACK" "$L_resume" "worker-ask-before-back: 답을 적은 뒤에는 이어 부르기가 next 보다 먼저다(이어 부르기 전 next 는 R1e 「돌아옴」)"
o_rs="$(printf '%s\n' "$L_resume" | awk '{print index($0, "이어 부르고")}')"; o_nx="$(printf '%s\n' "$L_resume" | awk '{print index($0, "`--alive` 로 넘겨 `next`")}')"
[ "$o_rs" -gt 0 ] && [ "$o_rs" -lt "$o_nx" ] && ok "worker-ask-before-back: 이어 부르기 → next --alive 차례" || no "worker-ask-before-back: 이어 부르기 · next 차례가 다르다"
once "$MF" '(담당자가 옮긴 질문의 답을 적은 뒤에는 그 담당자를 먼저 이어 부르고 부른다' "worker-ask-before-back: record 뒤 next 문장이 이어 부르기 먼저를 가리킨다"
once "$BACK" '- 그 담당자의 worktree 가 지워져 이어 부를 수 없으면(질문을 옮기기 전이든 답을 받은 뒤든) `back` 을 부르고 `next` 를 부른다.' "worker-ask-before-back: worktree 가 지워진 갈래는 back → next"
once "$BACK" '- 미리 받은 답 밖의 질문 없이 끝나 돌아왔으면 `back` 을 부르고 `next` 를 부른다.' "worker-ask-before-back: 돌아왔을 때의 머지 앞 문단 — back 은 질문 없이 끝난 갈래"
assert_not_contains "$BACK" '`back` 보다 먼저 위 문단대로 `worker_ask` 를 적는다' "worker-ask-before-back 음성: worker_ask 뒤에 곧장 back 을 부르던 옛 괄호가 없다(양성 짝: 위 갈래)"
bw_line="$(printf '%s\n' "$BACK" | grep -F -- "$L_bwa" | head -1)"
[ -n "$bw_line" ] && ! printf '%s\n' "$bw_line" | grep -qF -- '`back` 을 부르고' && ok "worker-ask-before-back: 질문 갈래 줄에 back 을 부르는 차례가 없다" || no "worker-ask-before-back: 질문 갈래 줄에 back 을 부르는 차례가 있거나 그 줄이 없다"
bw_at="$(printf '%s\n' "$BACK" | grep -nF -- "$L_bwa" | head -1 | cut -d: -f1)"; bb_at="$(printf '%s\n' "$BACK" | grep -nF -- '질문 없이 끝나 돌아왔으면 `back` 을 부르고' | head -1 | cut -d: -f1)"
[ -n "$bw_at" ] && [ -n "$bb_at" ] && [ "$bw_at" -lt "$bb_at" ] && ok "worker-ask-before-back: 질문 갈래가 back 갈래 앞에" || no "worker-ask-before-back: 질문 갈래가 back 갈래 앞에 없다(질문=${bw_at:-없음} · back=${bb_at:-없음})"
L_retwab='담당자가 미리 받은 답 밖의 질문에서 멈춰 돌아왔으면 `back` 을 부르지 않고 먼저 `## 돌아왔을 때` 의 첫 문단대로 `record` 의 `worker_ask` 를 적은 뒤 `next` 를 부른다. 그렇지 않으면 위 `### 보내기` 아래 문단대로 보이고 `back` 을 부른 뒤'
once "$RET" "$L_retwab" "worker-ask-before-back: 되돌리기 첫머리가 worker_ask 갈래를 back 앞에 둔다"
o_wa="$(printf '%s\n' "$RET" | grep -nF -- '`worker_ask` 를 적은 뒤 `next` 를 부른다' | head -1 | cut -d: -f1)"; o_bk="$(printf '%s\n' "$RET" | grep -nF -- '`back` 을 부른 뒤' | head -1 | cut -d: -f1)"
[ -n "$o_wa" ] && [ -n "$o_bk" ] && [ "$o_wa" -le "$o_bk" ] && o_wa="$(printf '%s\n' "$RET" | sed -n "${o_wa}p" | awk '{print index($0, "`worker_ask` 를 적은 뒤")}')" && o_bk="$(printf '%s\n' "$RET" | sed -n "${o_bk}p" | awk '{print index($0, "`back` 을 부른 뒤")}')" || { o_wa=0; o_bk=0; }
[ "$o_wa" -gt 0 ] && [ "$o_wa" -lt "$o_bk" ] && ok "worker-ask-before-back: 되돌리기 첫머리에서 worker_ask → back 차례" || no "worker-ask-before-back: 되돌리기 첫머리의 worker_ask · back 차례가 다르다"
once "$CALL" '그 사실을 「qg 없음」 인자 `--no-qg` 로 `gate` · `next` · `render` 에 넘긴다' "mf-calls-script: qg 없음이면 --no-qg 를 gate · next · render 에 넘긴다"
TODO_KINDS="$( { grep -oE 'Todo\("[^"]+"' "$SST" | sed 's/^Todo("//; s/"$//'; grep -oE '"할 일 · [^ ]+ [^ ]+ · ' "$SST" | sed 's/^"할 일 · //; s/ · $//'; } | LC_ALL=C sort -u)"
assert_contains "$TODO_KINDS" '상태 보이기' "mf-calls-script: 스크립트에서 할 일 꼴을 읽었다(끝 줄 상태 보이기 포함)"
while IFS= read -r k; do
  [ -n "$k" ] || continue
  assert_eq "$(starts "$MF" "| ${k} |")" "1" "mf-calls-script: next 의 할 일 꼴 「${k}」 이 하는 일 표에 한 줄"
done <<EOF
$TODO_KINDS
EOF
# mf-no-pr-body-read (AC1) — 음: `PR 본문` 이 든 줄(spec 승인 앞 · 로드맵 끝 절은 뺀다)에 읽 · 센다 · 세어 · 세는 · 싣는다 · 찾 이 없고(맨 「세」 는 세션 · 세운다에 맞아 쓰지 않는다),
# 펜스 밖 `- 답:` 이 든 줄에 읽 · 찾 이 없다. 한계 — 동사를 다른 말로 바꾼 문장(「거기서 가져온다」)은 지나간다. 그 몫은 양의 짝과
# 스크립트 테스트(test_back_moves_originals_without_pr_body)가 잰다.
PBL="$(awk '/^```/{q=!q} !q && /^#+ /{skip=($0=="### spec 승인 앞" || $0=="### 로드맵 끝")} !skip && index($0, "PR 본문")' "$QR")"
[ -n "$PBL" ] && ok "mf-no-pr-body-read: PR 본문 이 든 줄을 읽었다" || no "mf-no-pr-body-read: PR 본문 이 든 줄이 없다 — 아래 음 단언이 공허하다"
for v in 읽 센다 세어 세는 싣는다 찾; do
  assert_eq "$(printf '%s\n' "$PBL" | grep -F -- "$v")" "" "mf-no-pr-body-read 음: PR 본문 이 든 줄에 「${v}」 가 없다"
done
assert_not_contains "$ALL" '- 답:' "mf-no-pr-body-read · AC5 음: 기록 파일의 - 답: 줄을 읽는 자리가 없다 — 리뷰 기록 파일이 없다(양성 짝: render --kind pr-body)"
assert_contains "$ALL" '`## qg 리뷰` 절은 `render --kind pr-body` 의 글을 올린다' "mf-no-pr-body-read 양: PR 본문 절은 render --kind pr-body 의 글을 올린다"
# failed-review-question (AC7) — 선택지 셋의 글자 · 차례(설계 §3 그대로)
FQ="$(para "$MF" '- **리뷰가 지적 목록을 얻지 못했을 때.**')"
[ -n "$FQ" ] && ok "failed-review-question: 질문 문단을 읽었다" || no "failed-review-question: 질문 문단이 없다 — 아래 단언이 공허하다"
assert_eq "$(printf '%s\n' "$ALL" | grep -oF -- '**리뷰가 지적 목록을 얻지 못했을 때.**' | wc -l | tr -d ' ')" "1" "failed-review-question: 질문 자리 앵커가 파일에서 한 번"
order3 "$FQ" '다시 보낸다' '리뷰 없이 머지 준비로 간다' '이 에픽을 멈춘다' "failed-review-question"
for l in '  - 「다시 보낸다」' \
         '  - 「리뷰 없이 머지 준비로 간다」' \
         '  - 「이 에픽을 멈춘다」'; do
  assert_eq "$(starts "$FQ" "$l")" "1" "failed-review-question: 선택지 줄 ${l%%」*}」"
done
once "$FQ" '어느 에픽의 질문인지와 사유' "failed-review-question: 어느 에픽의 질문인지와 사유를 알린다"
once "$FQ" '「(권장)」 · 「(Recommended)」 꼬리를 뗀 라벨로 `record` 의 `answer` 에 적는다' "failed-review-question: 답은 꼬리를 뗀 라벨로 record 에"
assert_contains "$(cat "$SST")" 'RESEND, NO_REVIEW_GO = "다시 보낸다", "리뷰 없이 머지 준비로 간다"' "failed-review-question 결합: 스크립트가 받는 라벨(꼬리 뺌)이 문서 라벨과 같다"
RES="$(ssec '### 결과 글')"
[ -n "$RES" ] && ok "결과 글 절을 읽었다" || no "결과 글 절이 없다 — 아래 단언이 공허하다"
# finding-fold (AC18)
FF_="$(line_of "$RES" '**여러 줄 지적을 지휘 기록에.**')"
assert_contains "$FF_" '첫 줄만 싣고 끝에 「…(전문: <보관 폴더 이름>의 지적 목록)」 을 붙인다' "finding-fold: 첫 줄 + 전문 자리"
assert_contains "$FF_" '접은 글을 원문이라고 부르지 않는다' "finding-fold: 접은 글을 원문이라 부르지 않는다"
# return-text (AC23 · AC24) — 처리 파일 절대경로 · 하위 agent 길 / 음: 보내는 글 펜스에 보관 폴더 · 상태 파일 경로 없음
RTF="$(fence_with "$RET" 'worktree 밖이어도')"
[ -n "$RTF" ] && ok "return-text: 되돌리기의 보내는 글 펜스를 읽었다" || no "return-text: 되돌리기의 보내는 글 펜스가 없다 — 아래 단언이 공허하다"
assert_contains "$RTF" '`render --kind return-list --handling-file <처리 파일의 절대경로>`' "return-text: 보내는 글이 return-list 글을 싣는다"
assert_contains "$RTF" 'worktree 밖이어도 이 경로에 지적마다의 처리를 쓰고 끝낸다' "return-text: 하위 agent 길 문장"
# 구현 담당자가 글자 그대로 받는 세 줄 — 줄 전체를 견준다. 목록 바로 뒤, receiving-code-review 줄 앞이다(consumer-principles-design AC10)
RT2='고치기 전에 `superpowers:systematic-debugging` 으로 지적의 원인을 찾는다.'
RT3='범위 — <승인된 요청: 로드맵 에픽이면 승인된 설계의 목표와 하지 않을 것, 설계가 없는 승인된 흐름이면 과제의 요청과 결정 기록><사용자가 따로 정한 말이 있을 때만> 사용자가 정한 말(앞의 것보다 앞선다): 「<글자 그대로>」'
RT4='고침이 이 범위를 넘어야 하면 고치지 않고 처리에 `손대지 않음 — <사유>` 로 적은 뒤 나머지 지적을 계속 처리한다. 사유에는 원인과 근본 해결에 필요한 것을 적는다.'
rt_line() { printf '%s\n' "$RTF" | awk -v n="$1" 'NR==n'; }
assert_eq "$(rt_line 2)" "$RT2" "return-text: 둘째 줄 — 원인 먼저"
assert_eq "$(rt_line 3)" "$RT3" "return-text: 셋째 줄 — 범위"
assert_eq "$(rt_line 4)" "$RT4" "return-text: 넷째 줄 — 범위를 넘으면 손대지 않고 나머지는 계속"
assert_contains "$(rt_line 5)" '`superpowers:receiving-code-review`' "return-text: 다섯째 줄 — 받는 법은 그대로"
for bad in '보관 폴더' 'qg-review-state.md' '--answered'; do
  assert_not_contains "$RTF" "$bad" "return-text 음: 보내는 글 펜스에 ${bad} 가 없다"
done
once "$RET" '하위 agent 면 `ledger resource-dir --roadmap <로드맵> --kind report --name <에픽>` 안의 `handling-<자리 글자>-<n>.md` 다 — 돌려보낼 때마다 새 `<n>`' "return-text: 처리 파일 자리 — 하위 agent"
once "$RET" '세션 담당자면 그 세션의 결과 파일' "return-text: 처리 파일 자리 — 세션 담당자"
once "$RET" '리뷰 보관 폴더와 상태 파일의 경로는 싣지 않는다' "return-text: 검사받는 쪽에 보관 폴더 · 상태 파일 경로를 싣지 않는다"
assert_contains "$(cat "$SST")" 'HANDLING_FILE_RULE = "이 파일의 `%s` 머리 아래에 지적마다의 처리를 쓴다" % HANDLING_HEAD' "return-text 결합: return-list 글이 처리 파일에 쓰는 법을 싣는다"
# asked-after-close (AC33 · D77 · D78)
ASKED_L="$(line_of "$MERGED" '- spec 승인 뒤 · 머지 전인 에픽')"
for lit in '`open --site asked`' '마지막 리뷰가 닫힌 뒤에만 받고' '「에픽을 멈춤」 으로 닫혔으면 받지 않는다' '종료 코드 4' '그 할 일을 먼저 한다'; do
  assert_contains "$ASKED_L" "$lit" "asked-after-close: ${lit}"
done
assert_not_contains "$ASKED_L" '이미 보낸 리뷰가 있어도 보낸다' "asked-after-close 음: 구현이 끝난 머지 전 에픽 줄에 「이미 보낸 리뷰가 있어도 보낸다」 가 없다"
assert_not_contains "$ASKED_L" '잘못 골랐다' "asked-after-close · AC5 음: 받지 않는 닫힘에 「잘못 골랐다」 갈래가 없다(양성 짝: 에픽을 멈춤)"
assert_contains "$(cat "$SST")" 'return row if row.reason == 2 and not row.opens_review() else None' "asked-after-close 결합: 이름으로 청한 리뷰를 받지 않는 닫힘은 까닭 2(에픽을 멈춤) 하나"
assert_not_contains "$ALL" '이름으로 청한 리뷰에는 이 확인을 쓰지 않는다 — 사용자가 청했으므로 이미 보낸 리뷰가 있어도 보낸다.' "asked-after-close 음: 머지 앞까지 덮던 옛 문장이 없다(양성 짝: 범위를 밝힌 새 문장)"
once "$SENT" '이름으로 청한 리뷰 가운데 머지 앞 자리가 아닌 것' "asked-after-close 양: 이미 보낸 것을 쓰지 않는 이름으로 청한 리뷰의 범위"
assert_contains "$(cat "$SST")" '이름으로 청한 리뷰도 받지 않는다' "asked-after-close 결합: 스크립트가 이름으로 청한 리뷰를 거절한다"
# worker-description (D72)
once "$DISP" 'description: "qg <자리 글자> <차례>",' "worker-description: qg 담당자 설명 글의 꼴"
assert_not_contains "$ALL" 'Run quality gates for' "worker-description 음: 옛 설명 글이 없다(양성 짝: qg <자리 글자> <차례>)"
assert_contains "$(cat "$SST")" '설명(qg %s %d)' "worker-description 결합: next 가 같은 꼴의 설명 글로 담당자를 찾는다"
assert_contains "$DISP" '`## 자원` 에 적은 줄의 용도 칸(`qg 리뷰 <자리 글자> <차례>`) 끝의 차례' "worker-description(m5): 차례는 자원 줄의 용도 칸 끝"
assert_contains "$(cat "$SST")" '"qg 리뷰 %s %d" % (tag, order), a.at))' "worker-description(m5) 결합: open 이 용도 칸(넷째 칸)에 qg 리뷰 <자리 글자> <차례> 를 적고 끝 칸은 때다"
# gate-render-lines (m6) — 관문의 칸끼리 맞지 않음 줄 · render 의 qg 없음 무시 알림(표준 오류)
GATEP="$(line_of "$MF" '**관문.**')"
assert_contains "$GATEP" '`까닭 · 칸끼리 맞지 않음 — <사유>`' "gate-render-lines: 관문이 칸끼리 맞지 않음 줄을 낸다"
assert_contains "$(cat "$SST")" 'MISMATCH = "칸끼리 맞지 않음"' "gate-render-lines 결합: 스크립트의 까닭 글자"
assert_contains "$MF" '`알림 · qg 없음 인자를 쓰지 않았다 — 이 PR 에 상태 파일이 있다` 를 표준 오류로 낸다' "gate-render-lines: render 의 qg 없음 무시 알림은 표준 오류"
assert_contains "$(cat "$SST")" 'print(NO_QG_IGNORED, file=sys.stderr)' "gate-render-lines 결합: render 가 그 알림을 표준 오류로 낸다"
# legacy-show-once (AC19 · 설계 §9)
LG="$(para "$MF" '**이 변경 전에 시작한 PR.**')"
for lit in '`--legacy-trace pr-body`' '`--legacy-trace ledger`' '범위 · 횟수로 쓰지 않는다' '사용자에게 한 번 보인다' '새 리뷰가 같은 지적을 다시 낼 수 있다'; do
  assert_contains "$LG" "$lit" "legacy-show-once: ${lit}"
done
assert_eq "$(printf '%s\n' "$ALL" | grep -F '옛 흔적' | grep -F -e '읽' -e '센다')" "" "legacy-show-once 음: 옛 흔적에서 범위 · 횟수를 읽거나 세는 문장이 없다"
assert_contains "$(cat "$SST")" 'LEGACY_PR_BODY = "할 일 · 사용자 차례 · 옛 PR 본문의 막는 지적과 사용자 답을 한 번 보인다"' "legacy-show-once 결합: 스크립트가 옛 PR 본문을 한 번 보이라고 낸다"
# ledger-two-lines (AC28)
once "$FAILED" '머지 앞 자리도 이 줄을 같은 꼴로 적지만 보낸 횟수로 세지 않는다' "ledger-two-lines: 보내지 못한 리뷰의 줄 — 머지 앞도 적고 세지 않는다"
once "$FAILED" '보낸 리뷰는 모두 — 지적이 있든 없든, 셀 수 없이 끝났든 — 끝나면 한 줄을 남긴다' "ledger-two-lines · AC6: 모든 리뷰가 한 줄 — 머지 앞도 적는다"
once "$FAILED" '머지 앞의 횟수는 상태 파일이 정한다' "ledger-two-lines: 머지 앞의 보낸 횟수는 이 줄로 세지 않는다"
# doc-fence-args — 펜스 안 qg_review_state.py 줄은 그 명령의 --help 에 있는 인자만 쓰고 heredoc 이 없다(펜스를 돌리는 몫은 test_walk_doc_fences_run)
FL_="$(awk '/^```/{q=!q; next} q && index($0, "qg_review_state.py ")' "$QR")"
[ -n "$FL_" ] && ok "doc-fence-args: 펜스의 qg_review_state.py 줄을 읽었다" || no "doc-fence-args: 펜스에 qg_review_state.py 줄이 없다 — 아래 단언이 공허하다"
TOPCMDS="$(python3 "$SST" --help 2>&1 | grep -oE '\{[a-z,]+\}' | head -1 | tr -d '{}' | tr ',' '\n')"
for c in $TOPCMDS; do
  assert_contains "$FL_" "qg_review_state.py ${c} " "doc-fence-args: 펜스가 ${c} 를 부른다"
done
while IFS= read -r fl; do
  [ -n "$fl" ] || continue
  c="$(printf '%s\n' "$fl" | sed 's/.*qg_review_state\.py \([a-z]*\).*/\1/')"
  HELP="$(python3 "$SST" "$c" --help 2>&1)"
  KNOWN="$(printf '%s\n' "$HELP" | grep -oE -- '--[a-z][a-z-]*' | LC_ALL=C sort -u)"
  [ -n "$KNOWN" ] && ok "doc-fence-args: ${c} --help 를 읽었다" || no "doc-fence-args: ${c} --help 를 읽지 못했다(명령 ${c} 가 없다)"
  for f in $(printf '%s\n' "$fl" | grep -oE -- '--[a-z][a-z-]*'); do
    printf '%s\n' "$KNOWN" | grep -qxF -- "$f" && ok "doc-fence-args: ${c} ${f}" || no "doc-fence-args: ${c} 의 --help 에 ${f} 가 없다"
  done
  assert_not_contains "$fl" '<<' "doc-fence-args: ${c} 줄에 heredoc 이 없다"
done <<EOF
$FL_
EOF

# R7 §4 · AC17 — 지휘 절차 쪽 스위트 잠금: 호출 줄 · 다시 부르기 · 겹침 문장 · 기계 상태 행
# call_line_suite_lock — 호출 줄이 잠금 자리를 싣고, 값은 작은따옴표로 감싼다(qg 는 인자 글을 셸이 나눈 대로 읽는다 — 빈칸 든 경로가 쪼개지지 않게)
CFENCE="$(fence_with "$CALL" 'quality-pipeline range')"
assert_contains "$CFENCE" "--suite-lock '<스위트 잠금 경로>'" "call_line_suite_lock: 호출 줄에 --suite-lock 과 따옴표로 감싼 값 자리"
assert_eq "$(printf '%s\n' "$CFENCE" | grep -oF -- '--suite-lock' | wc -l | tr -d ' ')" "1" "call_line_suite_lock: 호출 줄에 --suite-lock 이 한 번"
once "$CALL" '값은 보내기 전에 `ledger suite-lock --roadmap <로드맵>` 의 첫 줄로 얻은 그 로드맵의 공유 스위트 잠금 경로' "call_line_suite_lock: 값은 ledger suite-lock 첫 줄(레포 전용 경로를 박지 않는다)"
# reinvoke_per_unknown_arg(AC5) — 다시 부르기 예외는 --suite-lock 하나 · 한 번 · 값 통째로 · 보고 줄 하나
DFENCE="$(fence_with "$DISP" '너는 qg 리뷰 담당자다')"
[ -n "$DFENCE" ] && ok "reinvoke_per_unknown_arg: 보내는 글 펜스를 읽었다" || no "reinvoke_per_unknown_arg: 보내는 글 펜스가 없다 — 아래 단언이 공허하다"
once "$DFENCE" '멈춘 줄이 이름으로 든 인자와 그 값을 뺀 같은 줄로 한 번 다시 부른다 — 뺄 수 있는 인자는 `--suite-lock` 하나다.' "reinvoke_per_unknown_arg(AC5): 다시 부르기는 한 번 · 뺄 수 있는 인자는 --suite-lock 하나"
assert_not_contains "$DFENCE" '많아야 두 번' "reinvoke_per_unknown_arg(AC5) 음성: 인자 둘을 빼던 「많아야 두 번」 이 없다(양성 짝: 한 번 다시 부른다)"
once "$DFENCE" '`--suite-lock` 을 빼면 따옴표로 감싼 값까지 통째로 뺀다 — 값의 일부만 남긴 줄로 부르지 않는다.' "reinvoke_per_unknown_arg: 잠금 인자는 값까지 통째로 뺀다"
once "$DFENCE" '멈춘 줄이 든 이름이 호출 줄의 `--suite-lock` 이 아니면 다시 부르지 않고 그 줄을 보고한다.' "reinvoke_per_unknown_arg(AC5): --suite-lock 밖의 이름(값 조각 포함)이면 다시 부르지 않는다"
assert_not_contains "$DFENCE" '--answered' "reinvoke_per_unknown_arg(AC5) 음성: 다시 부르기 예외에 --answered 가 없다(양성 짝: --suite-lock 하나)"
once "$DFENCE" '「잠금 없이 돌았다 — 깔린 quality-gates 가 `--suite-lock` 을 모른다」' "reinvoke_per_unknown_arg: --suite-lock 보고 줄"
assert_not_contains "$ALL" '한 번만 다시 부르고' "reinvoke_per_unknown_arg 음성: 「이미 답한 것」 인자 하나에 한 번이던 옛 규칙이 없다(양성 짝: 한 번 다시 부른다)"
# overlap_sentence — 겹침은 qg 가 낸 줄을 그대로 보인다 · 보내기와 대조를 엇갈리게 하는 두 규칙은 그대로
SLOCK="$(awk '/^```/{q=!q} !q&&$0=="### 스위트 잠금"{f=1;next} f&&!q&&/^##/{exit} f' "$QR")"
[ -n "$SLOCK" ] && ok "overlap_sentence: ### 스위트 잠금 절을 읽었다" || no "overlap_sentence: ### 스위트 잠금 절이 없다 — 아래 단언이 공허하다"
once "$SLOCK" 'qg 가 낸 겹침 줄을 그대로 보인다' "overlap_sentence: qg 가 낸 겹침 줄을 그대로 보인다"
assert_not_contains "$ALL" '경합일 수 있다고 보고에 적어' "overlap_sentence 음성: 리더가 경합을 따로 적던 옛 문장이 없다(양성 짝: 겹침 줄을 그대로)"
once "$SLOCK" "$L_suitewait" "overlap_sentence 짝: 잠금이 잡혀 있으면 보내지 않는 규칙은 그대로"
# overlap_line_carried — 「그대로 보인다」 는 겹침 줄이 담당자 마지막 보고와 화면에 남기는 줄의 열거에 이름으로 들어야 선다
OVL_LEAD='차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — '
once "$DFENCE" "판정 줄 · 겹침 줄(「${OVL_LEAD}…」 — 겹쳤을 때만)을 글자 그대로" "overlap_line_carried: 담당자 마지막 보고가 겹침 줄을 글자 그대로 싣는다"
assert_contains "$DISP" "qg 가 낸 겹침 줄(「${OVL_LEAD}…」)" "overlap_line_carried: 화면에 남기는 줄의 열거에 겹침 줄(L(shownotice) 안)"
assert_contains "$DISP" '「잠금 없이 돌았다 — …」' "overlap_line_carried: 화면에 남기는 담당자 첫머리 줄에 잠금 없이 돌았다"
assert_contains "$(cat "$ROOT/plugins/quality-gates/scripts/with-suite-lock.sh")" "$OVL_LEAD"'결과가 경합일 수 있다' "overlap_line_carried 짝: 인용한 머리가 qg 감싸개가 실제로 내는 화면 줄의 머리다"
once "$SLOCK" '다른 PR 의 스위트 대조와 qg 담당자 보내기가 겹치면 기본은 스위트 대조를 먼저 하고 그 대조가 끝난 뒤 보내는 것이다' "overlap_sentence 짝: 스위트 대조를 먼저 하는 규칙은 그대로"
# ontology_names_qg — 기계 상태 행의 잠금 문장이 qg 를 쓰는 쪽으로 든다
ONT="$ROOT/plugins/spec-distill/references/roadmap-ontology.md"
MROW="$(awk 'index($0, "| 기계 상태 |")==1' "$ONT")"
[ -n "$MROW" ] && ok "ontology_names_qg: 기계 상태 행을 읽었다" || no "ontology_names_qg: 기계 상태 행이 없다 — 아래 단언이 공허하다"
assert_contains "$MROW" '리더 스위트 대조 · 하위 agent 전체 스위트 · quality-gates 의 차등 테스트가 같이 쓴다' "ontology_names_qg: 잠금을 쓰는 쪽에 quality-gates 의 차등 테스트"
assert_contains "$MROW" '하위에게 싣고 qg 호출 줄에도 싣는다' "ontology_names_qg: 잠금 경로를 qg 호출 줄에도 싣는다"
# readme_names_qg — README 스크립트 목록의 잠금 줄도 잠금을 쓰는 쪽 셋을 든다
SLROW="$(awk 'index($0, "- `scripts/suite_lock.py` — ")==1' "$ROOT/plugins/spec-distill/README.md")"
[ -n "$SLROW" ] && ok "readme_names_qg: README 의 suite_lock.py 줄을 읽었다" || no "readme_names_qg: README 의 suite_lock.py 줄이 없다 — 아래 단언이 공허하다"
assert_contains "$SLROW" '리더의 스위트 대조 · 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트' "readme_names_qg: 잠금을 쓰는 쪽 셋"

finish

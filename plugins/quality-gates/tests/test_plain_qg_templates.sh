#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/e2e.md plugins/quality-gates/references/codex-review.md plugins/quality-gates/skills/artifact-critique/SKILL.md plugins/quality-gates/scripts/run_*.sh plugins/quality-gates/scripts/review_slots.sh plugins/quality-gates/scripts/reviewer_models.sh plugins/quality-gates/scripts/differential_axis.sh
#
# 쉬운 말 출력 설계 §4 · AC6 — /quality-gates:quality-pipeline 의 질문 · 완료 표 · trivia 줄 · 범위 경고가 한국어이고, 범위 알림은 알릴 내용이 적혀 있고,
# 완료 보고와 비평 최종 보고가 사용자가 할 일(여럿이거나 함께 할 수 있으면 밝힘)을 알리라고 지시받는다.
# 부재 단언마다 양성 짝이 있다 — 같은 자리에 두거나, 짝을 재는 다른 테스트를 그 절 머리에 밝힌다(부재 락은 통째로 지워도 통과한다).
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
# 본문이 여는 파일(리포 상대). 본문의 경로 변수와 --emit-scanned 가 이 배열을 쓴다 — 새 파일은 여기에 더하고 위 guards 선언에도 적는다. 단계 파일의 목록은 되붙이는 헬퍼가 낸다.
Q="plugins/quality-gates"
SCANNED=(
  "$Q/skills/quality-pipeline/SKILL.md"
  "$Q/skills/artifact-critique/SKILL.md"
  "$Q/references/e2e.md"
  "$Q/scripts/run_record.sh"
)
. "$PLUGIN_ROOT/tests/lib/reconstruct-skill.sh"
[ "${1:-}" = "--emit-scanned" ] && { reconstruct_sources; moved_scripts; printf '%s\n' "${SCANNED[@]:1}" | grep -vE '/(e2e\.md|run_record\.sh)$'; exit 0; }
. "$REPO_ROOT/shared/tests/assert.sh"
S="$(reconstruct_skill_md "$REPO_ROOT/${SCANNED[0]}")" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$S"' EXIT
CA="$REPO_ROOT/${SCANNED[1]}"
E2R="$REPO_ROOT/${SCANNED[2]}"
REC="$REPO_ROOT/${SCANNED[3]}"
# 산문은 줄바꿈을 지운 본문에서 잰다 — 다시 쓰일 때 문장이 줄을 넘을 수 있다.
flat() { tr '\n' ' ' < "$1" | tr -s ' '; }
SF="$(flat "$S")"
ALL="$(cat "$S")"$'\n'"$MOVED_TEXT"   # 옛 글이 「없다」 는 확인은 펜스에서 옮긴 스크립트까지 본다

assert_contains "$SF" '판정 값을 알리고, `not-certified` 면 그 사유도 알린다' "T1: 판정 값과 not-certified 의 사유를 알린다"

# ④ 완료 표 · 완료 보고
assert_file_grep "$REC" 'render-terminal\.py" table --title "Quality Gates — 끝"' "AC6: 완료 표 제목이 한국어다"
assert_not_grep "$ALL" 'Quality Gates — Complete' "AC6: 옛 완료 표 제목이 없다"
assert_not_grep "$ALL" "^[[:space:]]*printf 'Verdict" "AC6: 옛 영어 칸 이름이 없다"
assert_file_grep "$REC" "^printf '판정\\\\t%s\\\\n결과\\\\t%s\\\\n' \"\\\$LAST\" \"\\\$OUTCOME\"" "AC6 · R15: 완료 표 칸 이름이 한국어다"
assert_file_grep "$REC" '\*\[!\[:space:\]\]\*\) OUTCOME=finished ;;' "AC6 · R15: 판정이 있으면 결과 칸은 finished 다"
# 완료 보고가 알릴 것 — 「The completion report tells the user」 로 여는 문장만 잘라 사실마다 짧게 잰다. 알리라는 말이 바뀌면 창이 비어 모두 실패한다.
REP="$(grep -oE 'The completion report tells the user[^.]*\.' <<< "$SF" | head -1)"
assert_contains "$REP" 'looked once and ended' "완료 보고가 한 번 보고 끝났다는 것을 알린다"
assert_contains "$REP" 'the verdict value as-is' "완료 보고가 판정 값을 그대로 알린다"
assert_contains "$REP" "the user's next action" "AC2: 완료 보고가 다음 할 일을 알린다"
assert_contains "$REP" 'if there are several' "AC2: 완료 보고가 할 일이 여럿인 때를 다룬다"
assert_contains "$REP" 'can run together' "AC2: 완료 보고가 할 일을 함께 할 수 있는 때를 다룬다"
assert_contains "$REP" 'say so and name them' "AC2: 그때는 그렇다고 밝히고 할 일을 댄다"
assert_not_contains "$SF$MOVED_TEXT" 'exactly one next action' "AC2: exactly one 없음"
assert_contains "$SF" "the publish result line (or its skip notice) is the run's last script output." "게시 결과 줄(또는 건너뜀 공시)이 스크립트 출력의 마지막이다(할 일 줄과 충돌하지 않는다)"
assert_not_contains "$SF$MOVED_TEXT" "return block" "끝 흐름에 돌려주는 꼴(return block)이 없다(위 양성 짝)"
assert_not_contains "$SF$MOVED_TEXT" "intent-critic" "SKILL 에 게시 뒤 단계 이름이 없다(위 양성 짝)"

# ⑤ 모델이 그대로 내는 문구(trivia 줄 · 범위 경고)와 범위 알림(session · topic). 범위 알림은 정해진 문구가 아니라 알릴
# 내용이 적혀 있는지 잰다. 셋 다 옛 영어 문구의 부재를 짝으로 잰다.
assert_contains "$SF" '작은 수정이라 파이프라인을 건너뛰었다(trivia diff)' "AC6: trivia 줄이 한국어다"
assert_contains "$SF" '작은 수정이라 파이프라인을 건너뛰었다(trivia diff — <토픽 전체 | 범위 전체>)' "AC6 · AC28: 토픽 · 범위 전체 trivia 줄이 한국어다"
assert_not_grep "$ALL" 'Trivia diff — pipeline skipped' "AC6: 옛 trivia 줄이 없다"
assert_grep "$SF" '리뷰 범위가 브랜치에서 바뀐 것과 커밋 안 된 변경이라는 것[^.]*사용자에게 알린다' "AC6: session 범위 줄"
assert_grep "$SF" '리뷰 범위가 토픽이라는 것[^.]*구성원\(`branches:` 값\)을 알린다' "AC6: topic 범위 줄"
assert_not_grep "$ALL" 'Review scope: (session|topic)' "AC6: 옛 범위 줄이 SKILL 에 없다"
assert_file_grep "$S" '범위를 확인하지 못했다' "AC6: 범위 경고가 쉬운 말로 시작한다"
assert_file_grep "$S" '0개인지 보는 검사를 건너뛰었다' "AC6: 범위 경고가 건너뛴 검사를 말한다"
assert_not_grep "$ALL" 'empty-scope detection skipped' "AC6: 옛 영어 범위 경고 꼬리가 없다"

# ⑧ e2e 걷기 직후 게이트 — 선택지 넷 · 6 절 칸 행의 글자는 test_e2e_docs.sh 의 case_gate_rows_one_pass 가 잰다.
# 여기서는 옛 영어 라벨이 e2e 절 · 레퍼런스에 없는지만 잰다(양성 짝: 게이트 불릿 · 표 행).
E2S="$(awk '/^## e2e$/{f=1;next} f&&/^## /{exit} f' "$S")"
assert_grep "$E2S" '^\*\*E4 — 걷기 직후 게이트\.\*\*' "e2e 절을 잘랐다(양성 짝 — 창이 비면 아래 부재 단언이 공허하다)"
assert_grep "$E2S" '^- \*\*fail 로 둔다\*\* \(fail 행\) — ' "AC4: e2e 게이트 fail 행 불릿 「fail 로 둔다」"
assert_not_grep "$E2S" '^- \*\*(Retry|Accept|Accept and finish|Stop)\*\*' "AC4: e2e 게이트에 옛 영어 라벨 불릿이 없다"
assert_file_grep "$E2R" '^\| fail \| fail 로 둔다 / pass 로 뒤집기 / 다시 걷기 \|$' "AC4: e2e 레퍼런스 게이트 표의 fail 행이 새 라벨이다(양성 짝)"
assert_file_absent "$E2R" 'Accept and finish|Retry|Abort retry' "AC4: e2e 레퍼런스에 옛 영어 라벨이 없다"
E2RF="$(flat "$E2R")"
assert_contains "$E2RF" '증거표와 판정안을 보인 뒤 `AskUserQuestion` 하나를 띄운다. 질문에는 판정안, 충족하지 못한 기대 상태 전부(없으면 없다는 것), 증거표의 경로(세션 폴더의 `e2e-evidence.tsv`)를 싣는다' "AC10: e2e 판정 질문의 본문이 판정안 · 못 채운 기대 상태 · 증거표 자리를 싣는다"
assert_file_absent "$E2R" 'Accept|Stop|Retry /|Retry 를 넣지' "AC6: e2e 레퍼런스에 옛 선택지 이름이 없다"

# ⑨ 비평 최종 보고
CAF="$(flat "$CA")"
assert_contains "$CAF" '할 일이 여럿이거나 함께(병렬로) 할 수 있으면 그것도 밝힌다' "AC2: 비평 최종 보고 할 일 — 여럿이면 밝힘"
assert_not_contains "$CAF" '할 일 하나를 쓴다' "AC2: 비평 보고에 옛 「할 일 하나를 쓴다」 없음"

# ⑪ 게시 절에 완료 표의 옛 칸 이름이 없다
PB="$(awk '/^## Publish$/{f=1;next} f&&/^## /{exit} f' "$S")"
assert_grep "$PB" '^SID="<session-id>"$' "Publish 절을 잘랐다(양성 짝)"
assert_not_grep "$PB$(cat "$PLUGIN_ROOT/scripts/run_publish.sh")" 'Outcome 값' "AC6: 게시 게이트에 옛 칸 이름(Outcome 값)이 없다"
finish

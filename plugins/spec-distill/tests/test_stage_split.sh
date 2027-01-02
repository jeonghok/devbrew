#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/context-build/* plugins/spec-distill/skills/roadmap-draft/*
# 앞단 가르기(AC3 · AC4 · AC9 · AC15) — 표 짜기 · 생성 · PR 과 머지 · 리더 줄은 로드맵 잡기에만 있고,
# 컨텍스트 쌓기는 「나눌 것인가」 질문과 §7 분해됨 줄까지만 갖는다.
# 정적 락이다 — 모델이 이 글을 실제로 따르는지는 재지 못한다. 헤더 글자가 아니라 본문 토큰으로 문다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_stage_split.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then   # 읽는 파일: 컨텍스트 쌓기 · 로드맵 잡기 추적 파일 전부
  git -C "$ROOT" ls-files -- 'plugins/spec-distill/skills/context-build/*' 'plugins/spec-distill/skills/roadmap-draft/*'
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
FIN="$SD/skills/context-build/references/finishing.md"
CB_SKILL="$SD/skills/context-build/SKILL.md"
CB="$(git -C "$ROOT" ls-files 'plugins/spec-distill/skills/context-build/*')"
RD="$(git -C "$ROOT" ls-files 'plugins/spec-distill/skills/roadmap-draft/*')"
case "$CB" in *context-build/references/finishing.md*) ok "코퍼스(양성 짝): context-build 추적 파일 $(printf '%s\n' "$CB" | grep -c .)개에 finishing.md 가 든다" ;;
  *) no "코퍼스(양성 짝): context-build 추적 파일에 finishing.md 가 없다 — 부재 단언이 공허하다" ;; esac
case "$RD" in *roadmap-draft/SKILL.md*) ok "코퍼스(양성 짝): roadmap-draft 추적 파일에 SKILL.md 가 든다" ;;
  *) no "코퍼스(양성 짝): roadmap-draft 추적 파일이 없다 — 존재 단언이 공허하다" ;; esac

none_in() {   # none_in <파일 목록> <리터럴> — 목록의 어느 파일에도 없다
  local f hit=""
  for f in $1; do grep -qF -- "$2" "$ROOT/$f" && hit="${hit} ${f}"; done
  assert_eq "$hit" "" "context-build 어느 파일에도 「$2」 가 없다"
}
some_in() {   # some_in <파일 목록> <리터럴> — 목록의 어느 파일엔가 있다(rc 로만 답한다)
  local f
  for f in $1; do grep -qF -- "$2" "$ROOT/$f" && return 0; done
  return 1
}
has() {    # has <파일> <리터럴>
  if grep -qF -- "$2" "$1" 2>/dev/null; then ok "${1#"$ROOT"/}: 「$2」"; else no "${1#"$ROOT"/}: 「$2」 가 없다"; fi
}
lacks() {  # lacks <파일> <리터럴> — 파일이 없으면 실패(공허한 통과를 막는다)
  if [ ! -f "$1" ]; then no "${1#"$ROOT"/}: 파일이 없다 — 부재 단언이 공허하다"; return; fi
  if grep -qF -- "$2" "$1"; then no "${1#"$ROOT"/}: 「$2」 가 있다"; else ok "${1#"$ROOT"/}: 「$2」 가 없다"; fi
}
order() {  # order <파일> <앞 줄 리터럴> <뒤 줄 리터럴> — 둘 다 있고 앞이 먼저다
  local a b
  a="$(grep -nF -- "$2" "$1" | head -n 1 | cut -d: -f1)"; b="$(grep -nF -- "$3" "$1" | head -n 1 | cut -d: -f1)"
  if [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; then ok "${1#"$ROOT"/}: 「$2」(${a}) 가 「$3」(${b}) 앞"
  else no "${1#"$ROOT"/}: 「$2」(${a:-없음}) 가 「$3」(${b:-없음}) 앞이 아니다"; fi
}

# AC3 — 표 짜기 · 승인 · 고친 횟수 · 생성 · PR 과 머지 펜스 · 리더 줄은 context-build 에 없고 roadmap-draft 에 있다.
for tok in '3. **분해안 표.**' '4. **고치기 · 승인.**' 'roadmap_write.py" create' \
           'roadmap-pr:begin' 'roadmap-merge:begin' \
           '/spec-distill:epic-conductor' '고친 횟수: '; do
  none_in "$CB" "$tok"
  if some_in "$RD" "$tok"; then ok "roadmap-draft 에 「${tok}」 가 있다"
  else no "roadmap-draft 에 「${tok}」 가 없다 — 옮긴 곳이 비었다"; fi
done
# 「나눌 것인가」 질문은 조사를 닫은 직후, 결과물을 쓰기 전에 있다
order "$FIN" '### 분해 판단 — Step A 직전' '### Step A — brief 작성'
has "$FIN" '나눈다 — 확정 뒤 로드맵 잡기로'
for f in "$FIN" "${FIN%.md}-review.md" "${FIN%.md}-close.md"; do lacks "$f" '나눈다 — 분해안 보기'; done   # 마무리 세 파일
# AC9 — 다시 생성 걸음이 어느 단계의 글에도 없다
n=0
for f in $(git -C "$ROOT" ls-files 'plugins/spec-distill/skills/*'); do n=$((n + 1)); lacks "$ROOT/$f" '다시 생성'; done
[ "$n" -ge 3 ] && ok "AC9 코퍼스(양성 짝): skill 글 ${n}개" || no "AC9 코퍼스가 ${n}개 — 부재 단언이 공허하다"
# AC4 — 「나눈다」 결과물의 §7 첫 줄은 Step A 가 쓴다(구조 게이트의 「나눈 일은 건너뛸 수 없다」 가 이 줄을 읽는다)
has "$FIN" '§7 첫 줄에 `분해됨 — <로드맵 경로>` 를 쓰고'
# AC15 — 소개 문구와 종료 조건 문장이 모델 판단 건너뜀을 말한다
DESC="$(awk 'NR==1&&/^---$/{f=1;next} f&&/^---$/{exit} f' "$CB_SKILL" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$DESC" '또는 모델 판단으로 건너뛸 때(건너뜀 줄을 남긴다)' "AC15: 소개 문구(description)가 모델 판단 건너뜀을 말한다"
END="$(awk '/^## 종료 — /{f=1;next} f&&/^### /{exit} f' "$CB_SKILL" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$END" '또는 모델 판단으로 건너뛸 때(건너뜀 줄을 남긴다)' "AC15: \`## 종료\` 의 종료 조건 문장이 모델 판단 건너뜀을 말한다"
# 마무리 첫 파일을 읽는 조건은 `## 흐름과 읽을 파일` 표의 그 행이 정한다 — 조건 셋이 모두 있어야 한다
ROW="$(awk '/^## 흐름과 읽을 파일$/{f=1;next} f&&/^## /{exit} f' "$CB_SKILL" | grep -F -- '| 마무리 — 나눌지 묻고 결과 문서를 쓴다 | `finishing.md` — ')"
assert_eq "$(grep -c . <<< "$ROW")" "1" "AC15: 마무리로 가는 조건을 적은 표의 행이 하나다"
assert_contains "$ROW" '마지막 포화 판정이 «포화» 이거나' "AC15: 마무리로 가는 조건 — 포화 판정"
assert_contains "$ROW" '사용자가 종료를 골랐거나' "AC15: 마무리로 가는 조건 — 사용자가 종료를 고름"
assert_contains "$ROW" '`- 모델 판단으로 건너뜀 — 포화 판정: <이유>` 줄을 `## audit §2 대기 줄` 에 덧붙였을 때' "AC15: 마무리로 가는 조건 — 모델 판단 건너뜀 줄"
RROW="$(awk '/^## 흐름과 읽을 파일$/{f=1;next} f&&/^## /{exit} f' "$CB_SKILL" | grep -F -- '| 조사 | ')"
assert_contains "$RROW" '조사 agent 를 띄우거나 레포 · 웹을 직접 찾기 전에 `research.md`' "AC3: 본체가 직접 찾는 조사도 조사 파일을 먼저 읽는다"
# 압축되면 본문은 앞부분만 다시 붙는다 — 라운드 하나를 묻고 적고 닫는 절까지가 상태 파일의 스키마보다 앞에 있고 비어 있지 않다
order="$(awk '/^```/{c=!c} !c && /^## /{if (h != "") print n "|" h; h=$0; n=0; next} {n+=NF>0} END{print n "|" h}' "$CB_SKILL")"
want='## 진입 단계
## 압축된 뒤에 할 일
## 흐름과 읽을 파일
## 안전 규칙
## 라운드 규약 — 지금 이해 · 다음 결정 · 질문
## 3-path routing
## 사용자 발화 기록
## 닫힘 · 재개방
## State location'
assert_eq "$(sed 's/^[0-9]*|//' <<< "$order" | head -n 9)" "$want" "AC2: 압축 뒤에도 남아야 하는 절이 스키마보다 앞에 있다"
assert_eq "$(head -n 9 <<< "$order" | grep -c '^0|')" "0" "AC2: 그 절들이 비어 있지 않다"
# 새 상태 파일은 본문의 스키마로 만든다 — 그 글대로 만들면 결과 문서가 있어도 끝나지 않은 일이다
SCH="$(awk '/^## State location$/{f=1} f&&/^```yaml$/{c=1;next} c&&/^```$/{exit} c' "$CB_SKILL")"
assert_eq "$(cd "$ROOT/plugins/spec-distill/scripts" && printf '%s\n' "$SCH" | python3 -c 'import sys; from state_path import finished_value; print(finished_value(sys.stdin.read()))')" "no" "AC4: 본문의 스키마로 만든 상태 파일은 finished: no 다"
finish

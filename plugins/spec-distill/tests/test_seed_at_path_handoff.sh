#!/usr/bin/env bash
# guards: plugins/spec-distill/**
#
# 기록 `@경로` 핸드오프 — 의도 맞추기 게이트(이어 가는 게이트 · 기타 칸 `/new` 후 → `/spec-distill:context-build @<기록 경로>`) ·
# 공유 계약의 이어 가는 게이트 · 기타 칸 「/new 후」 · context-build `## 진입 단계` 2 · 옛 호출 모양 부재 · 이름 가드 공백 거부.
#
# 정본 `references/proceed-gate.md` 에 대한 단언은 **정본 자체**를 대상으로 한다 — 채택자
# presence 코퍼스에 정본을 넣는 것이 아니다(그 코퍼스 규칙은 test_proceed_gate_adopters.sh 에 있다).
# 부재 단언에는 코퍼스를 실제로 읽었다는 양성 짝이 붙는다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
SK="$SD/skills/intent-sync/SKILL.md"
CANON="$SD/references/proceed-gate.md"
SK_IV="$SD/skills/context-build/SKILL.md"
README="$SD/README.md"
. "$ROOT/shared/tests/assert.sh"

# 부재 코퍼스: CHANGELOG 와 tests/ 를 뺀 이 플러그인의 문서 전부(추적 + 미추적).
CORPUS=()
while IFS= read -r f; do
  [ -n "$f" ] && CORPUS+=("$ROOT/$f")
done < <(cd "$ROOT" && git ls-files --cached --others --exclude-standard -- 'plugins/spec-distill/*.md' \
  | grep -vE '^plugins/spec-distill/(CHANGELOG\.md$|tests/)')

if [ "${1:-}" = "--emit-scanned" ]; then
  for f in "${CORPUS[@]+"${CORPUS[@]}"}"; do printf '%s\n' "${f#"$ROOT"/}"; done
  exit 0
fi

# 헤딩 블록: 시작 ERE 줄부터 다음 멈춤 ERE 줄 전까지.
block() { awk -v s="$1" -v e="$2" '$0 ~ s {f=1; print; next} f && $0 ~ e {f=0} f' "$3"; }
flat()  { tr '\n' ' ' | tr -s ' '; }

# ── context-build `## 진입 단계` 와 「풀린 입력」 ──────────────────────────
sub() { awk -v h="$2" 'index($0,h)==1{f=1;next} f&&/^##+ /{exit} f' "$1"; }   # sub <file> <소절 제목 접두>
lent="$(grep -n '^## 진입 단계$' "$SK_IV" | head -1 | cut -d: -f1)"
l2="$(grep -n '^### 2[.] ' "$SK_IV" | head -1 | cut -d: -f1)"
l3="$(grep -n '^### 3[.] ' "$SK_IV" | head -1 | cut -d: -f1)"
# 진입 단계 절의 끝 = 그 제목 뒤 첫 `## ` 제목(없으면 파일 끝 + 1). 2 · 3 은 그 안에 있어야 한다.
lend="$(awk -v s="${lent:-0}" 'NR>s && /^## /{print NR; exit}' "$SK_IV")"
[ -n "$lend" ] || lend=$(( $(wc -l < "$SK_IV") + 1 ))
if [ -n "$lent" ] && [ -n "$l2" ] && [ -n "$l3" ] && [ "$lent" -lt "$l2" ] && [ "$l2" -lt "$l3" ] && [ "$l3" -lt "$lend" ]; then
  ok "AC5: \`## 진입 단계\` 안에서 \`### 2. \` 가 \`### 3. \` 보다 앞에 있다 (${lent} < ${l2} < ${l3} < 절 끝 ${lend})"
else
  no "AC5: \`### 2. \` · \`### 3. \` 가 \`## 진입 단계\` 안에 그 순서로 있지 않다 (진입=${lent:-없음} 2=${l2:-없음} 3=${l3:-없음} 절 끝=${lend})"
fi
s2="$(sub "$SK_IV" '### 2. ' | flat)"; s3="$(sub "$SK_IV" '### 3. ' | flat)"; s35="$(sub "$SK_IV" '### 3.5 ' | flat)"; s4="$(sub "$SK_IV" '### 4. ' | flat)"
[ -n "$s2" ] && ok "AC5(양성): 진입 단계 2 블록을 읽었다" || no "AC5(양성): 진입 단계 2 블록이 없다 — 아래 단언이 공허하다"
assert_contains "$s2" '`@` 로 시작하는 **공백 없는 한 토큰**일 때만' "AC5: 발동 조건 — 한 토큰 @"
assert_contains "$s2" '**절대경로로** Read 도구에 넘긴다' "AC5: 동작 — Read"
assert_contains "$s2" '`@` 를 뗀 경로를 감시줄 `root=` 기준으로 풀어' "§3: 상대경로의 기준은 감시줄 root= 다(세션 작업 디렉토리가 아니다)"
assert_contains "$s2" '같은 문자열을 `root=` 기준 상대경로로 보고 한 번 더 시도한다' "§3: 절대경로 Read 실패 → root= 기준 상대경로로 한 번 더"
assert_contains "$s2" '줄번호·탭 접두를 뗀 **파일 원문 전체(frontmatter 포함)**' "AC5: 풀린 입력 = frontmatter 포함 파일 전문"
assert_contains "$s2" '「풀린 입력」의 출처는 이 Read 결과다' "§3: 첨부가 따로 와도 출처는 Read 결과"
assert_contains "$s2" '관측한 사유 · 그 파일을 만든 워크트리 디렉토리에서 세션을 열었는지 확인하라는 것을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다.' "AC5: 읽기 실패 — 관측한 사유 · 워크트리 확인을 알리고 멈추며 시작하지 않는다"
assert_contains "$s2" '`@` 경로를 읽지 못했다는 것 · 시도한 절대경로 모두' "AC5: 읽기 실패 — 읽지 못했다는 것 · 시도한 절대경로 모두를 알린다"
assert_contains "$s2" '공백 없는 경로 한 토큰으로 다시 부르라는 것' "@ 경로의 공백을 알리고 멈춘다"
assert_contains "$s2" '발동하지 않았으면 「풀린 입력」은' "§3: 미발동이면 받은 입력 그대로"
assert_contains "$s3" '「풀린 입력」을 그 파일의 기준과 예시로 판정한다' "§3: 진입 단계 3 trivia 대조 대상 = 풀린 입력"
assert_contains "$s3" '「풀린 입력」의 frontmatter 에 `type: intent-seed`(옛 기록은 `interview-seed`)가 있으면 이 단계를 건너뛴다' "§3: seed 면 trivia 판정을 건너뛴다"
assert_contains "$s35" '「풀린 입력」의 frontmatter 에 `type: intent-seed`' "§3: 진입 단계 3.5 seed 판별 대상 = 풀린 입력"
assert_contains "$s4" '「풀린 입력」' "§3: 진입 단계 4 가 풀린 입력을 본 절차로 넘긴다"
assert_contains "$s4" '2 의 결과' "§3: 진입 단계 4 — 풀린 입력은 2 의 결과"

# 「풀린 입력」이 읽는 자리에 원 인자 토큰이 돌아오면 플랫폼이 거기에 `@경로` 문자열을 치환한다.
# 부재 코퍼스 = context-build SKILL · 그 references 전부 · trivia-escape. 양성 짝 = 「풀린 입력」을
# 반드시 말해야 하는 넷(steelman.md · state-migration.md 는 입력을 다루지 않아 양성 짝에서 뺀다).
PI_ABSENT=("$SK_IV")
for _f in "$SD"/skills/context-build/references/*.md; do [ -f "$_f" ] && PI_ABSENT+=("$_f"); done
PI_ABSENT+=("$SD/references/trivia-escape.md")
PI_MUST=("$SK_IV" "$SD/skills/context-build/references/seed-input.md" \
         "$SD/skills/context-build/references/finishing.md" "$SD/references/trivia-escape.md")
[ "${#PI_ABSENT[@]}" -ge 5 ] \
  && ok "§3(양성): 원 인자 부재 코퍼스 ${#PI_ABSENT[@]}개" \
  || no "§3(양성): 원 인자 부재 코퍼스가 ${#PI_ABSENT[@]}개 — references 글롭이 비었다"
for _f in "${PI_ABSENT[@]}"; do
  if [ ! -r "$_f" ] || [ ! -s "$_f" ]; then
    no "§3: ${_f#"$ROOT"/} 를 읽지 못했다 — 부재 단언이 공허하다"; continue
  fi
  _hits="$(grep -nF '$ARGUMENTS' "$_f")"; _rc=$?
  if [ "$_rc" -ge 2 ]; then no "§3: ${_f#"$ROOT"/} grep 실패(rc=$_rc)"
  elif [ -n "$_hits" ]; then no "§3: ${_f#"$ROOT"/} 에 원 인자 토큰이 남았다: $_hits"
  else ok "§3: ${_f#"$ROOT"/} 에 원 인자 토큰 없음"; fi
done
for _f in "${PI_MUST[@]}"; do
  assert_file_grep "$_f" '「풀린 입력」' "§3(양성 짝): ${_f#"$ROOT"/} 가 「풀린 입력」을 말한다"
done

# ── 의도 맞추기의 끝 질문과 넘기기(둘째 질문 · 옛 옵션 표 없음). 두 가드는 아래에서 정본으로 잰다 ──────────────
qf="$(block '^### 끝 질문' '^##' "$SK" | flat)"; call="$(block '^### 넘기기' '^##' "$SK")"; cf="$(printf '%s\n' "$call" | flat)"
{ [ -n "$qf" ] && [ -n "$cf" ]; } && ok "AC4(양성): 끝 질문 · 넘기기 절을 읽었다" || no "AC4(양성): 끝 질문이나 넘기기 절이 없다 — 아래 단언이 공허하다"
assert_contains "$cf" '`/spec-distill:context-build @<기록 경로>`' "AC1(양성): 다음 단계 줄이 남는다"
assert_contains "$cf" 'Skill 도구로 `spec-distill:context-build` 를 `@<기록 경로>` 인자로 부른다' "이어 가는 게이트: 컨텍스트 쌓기를 기록 경로로 부른다"
assert_contains "$cf" '| `COMMITTED` · `미커밋 — git 저장소가 아니다` | 같은 턴에 부른다 |' "이어 가는 게이트: 커밋했으면 같은 턴에 부른다"
assert_contains "$qf" '사용자의 글자(`## 원문` 절 · `받은 답:` 블록)는 고치지 않는다' "AC4: 「수정 필요」 로 돌아가도 사용자의 글자는 고치지 않는다"
assert_contains "$qf" '커밋한 뒤 `/new` 와 다음 단계 줄을 두 줄로, 따로 입력하라는 안내' "AC8: 기타 칸 「/new 후」 는 두 줄을 보인다"
assert_contains "$cf" '설명만 하고 끝내면 polite stop 이다' "§1: 「이어서」 를 고르고 설명만 하면 polite stop"
assert_not_contains "$(cat "$SK")" '「이어서 컨텍스트 쌓기」 나 ①/② 를 고르면' "워크트리 절차: 옛 ①/② 문장이 없다 (양성 짝: 위 단언)"
# 맥락 압축 · 치환 · 세션 이름은 정본이 정한다
CF_CANON="$(flat < "$CANON")"
for n in '기타 칸에 맥락 압축을 뜻하는 말을 적으면 위 두 줄 갈래로 다루지 않는다 — 불분명한 말로 보고 다시 묻는다' \
         '모든 자리표를 실제 경로로 치환한 뒤 노출한다' '`/new` 뒤 텍스트는 세션 이름이 된다. 그래서 두 줄을 따로 입력하라는 안내를 명령과 함께 낸다'; do
  assert_contains "$CF_CANON" "$n" "정본: ${n}"
done
assert_contains "$(flat < "$SK")" 'Read ${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md' "의도 맞추기가 그 정본을 읽는다"

# ── 이름 가드: 공백 거부 — 문구가 아니라 case 패턴을 실제로 돌려 잰다 ──────
# 기록 이름은 걸음 2 의 기록 경로 블록(`record-path`)이 주제(`TOPIC_ARG`)로 짓는다 — 그 case 패턴 하나가 이름을 거른다.
case_pat() { awk -v c="$1" 'index($0, c) {getline; print; exit}' "$SK" | sed -E 's/^[[:space:]]*//; s/\).*$//'; }
rejects()  { bash -c 'case "$2" in '"$1"') echo R ;; *) echo A ;; esac' _ "$1" "$2"; }
tp="$(case_pat 'case "${TOPIC_ARG:-}" in')"
[ -n "$tp" ] \
  && ok "이름 가드(양성): case 패턴을 읽었다" \
  || no "이름 가드(양성): case 패턴을 못 읽었다 (TOPIC_ARG='${tp}') — 아래 단언이 공허하다"
assert_eq "$(rejects "$tp" 'umbrella-kiosk')" A "이름 가드(양성 짝): 공백 없는 kebab TOPIC_ARG 은 통과"
assert_eq "$(rejects "$tp" 'umbrella kiosk')" R "이름 가드: 공백 든 TOPIC_ARG 거부"
assert_eq "$(rejects "$tp" "$(printf 'umbrella\tkiosk')")" R "이름 가드: 탭 든 TOPIC_ARG 거부"
assert_eq "$(rejects "$tp" '<kebab-topic>')" R "이름 가드: 자리표 TOPIC_ARG 거부 (기존 동작 유지)"

# ── 공유 계약: 정본 자체에 대한 단언 ───────────────────────────────────────
# Step B 의 꼴은 이어 가는 게이트 하나다 — 압축 꼴의 선택지 넷 표(①–④ 행)는 없다.
stepb="$(block '^## Step B' '^## ' "$CANON")"
STEPB_F="$(printf '%s\n' "$stepb" | flat)"
CONT="$(awk 'BEGIN{RS=""} index($0,"**이어 가는 게이트 — 선택지 셋.**")==1{print; exit}' "$CANON" | flat)"
OPTS="${CONT%%「멈춤」.*}"   # 선택지 목록(「멈춤」 앞까지) — 선택지 설명은 PR #391 이 지웠다
[ -n "$CONT" ] && [ "$OPTS" != "$CONT" ] && ok "AC4(양성): 정본 이어 가는 게이트 문단과 그 선택지 셋을 읽었다" || no "AC4(양성): 정본 이어 가는 게이트 문단(선택지 셋)이 없다 — 아래 단언이 공허하다"
assert_eq "$(printf '%s\n' "$stepb" | grep -cE '^\| [①②③④] \|')" "0" "AC4: Step B 에 선택지 넷 표(①–④ 행)가 없다 (양성 짝: 위 선택지 셋)"
for n in '「이어서 <다음 단계>」 · 「수정 필요」 · '; do
  assert_contains "$OPTS" "$n" "AC35: 이어 가는 게이트 선택지 셋 — $n"
done
assert_not_contains "$OPTS" '/new' "AC4: 「이어서」 선택지가 /new 를 못박지 않는다"
assert_contains "$CONT" '기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면 고유 단계를 마친 뒤 `/new` 와 다음 단계 줄 두 줄' "AC1(next-session): 기타 칸 「/new 후」 = /new + 다음 단계 줄"
NSC="$(block '^## 다음 단계 명령' '^## ' "$CANON" | flat)"
assert_contains "$NSC" '첫 줄은 `/new` 하나다.' "AC1(next-session): 규칙 1 — 첫 줄은 /new 하나"
assert_not_contains "$stepb" '바로 진행' "AC1(next-session): Step B 에 「바로 진행」이 없다 (양성 짝: 위 선택지 셋)"
# 기타 칸 — 정본 Step B 에 「여기서 계속」 을 따로 다루는 문단이 없다 — 「이어서」 로 읽는다.
for n in '**기타 칸 — 「여기서 계속」.**' '압축 없이 이 세션에서 다음 세션 줄의 지시를 그대로 따른다' '①/② 고유 단계' \
         '게이트를 건너뛴 것이 아니다' '가드 2 가 다루는 자리도 아니다' '「여기서 계속」(같은 뜻의 말 포함)은 ① 로 읽는다' \
         '권장 핸드오프 — ' '차선 핸드오프 — '; do
  assert_not_contains "$STEPB_F" "$n" "AC35: 정본 Step B 에 지운 압축 꼴 문장이 없다 — $n"
done
for n in '「여기서 계속」(같은 뜻의 말 포함)은 「이어서」 로 읽는다' '가드 2 가 다루는 자리가 아니다' '불분명하면 다시 묻는다'; do
  assert_contains "$STEPB_F" "$n" "AC35: 정본 Step B — $n"
done
# 정본의 리더 아래 경로(리더 세션이 돌린 로드맵 에픽): 질문 하나 · 같은 턴 계획 agent · 가드 1 그대로
for n in '**리더 아래 — 승인 질문 하나.**' \
         '「수정 필요」 · 「멈춤」 은 아래 이어 가는 게이트의 같은 이름 선택지와 같게 간다' '「승인 — 계획 담당자에게」 · 「수정 필요」 · 「멈춤」' \
         '같은 턴에 리더 세션이 계획 agent 를 보낸다' '가드 2 가 다루는 자리가 아니다' '가드 1 은 그대로다' \
         '넘김 표의 게이트는 아래 「이어 가는 게이트 — 선택지 셋」 꼴이다'; do
  assert_contains "$STEPB_F" "$n" "리더 수리 1: 정본 Step B — $n"
done
for n in '「수정 필요」는 ③ 과 같은 후속 갈래로' '압축 게이트인 넘김의 질문은 넷 그대로다' '리더 아래 승인 질문에는 이 갈래가 없다' \
         '압축 게이트의 옵션은 넷이고 순서가 고정이다(' '리더 세션이 끊기 좋은 자리에서 따로 권한다'; do
  assert_not_contains "$STEPB_F" "$n" "리더 수리 1: 정본 Step B 에 지운 압축 꼴 문장이 없다 — $n"
done
# 이어 가는 게이트 — 정본 Step B 의 선택지 셋 문단 · 실패 갈래
for n in '**이어 가는 게이트 — 선택지 셋.**' '부르지 않고 사유'; do
  assert_contains "$STEPB_F" "$n" "이어 가는 게이트: 정본 Step B — $n"
done
assert_contains "$NSC" '리더 세션이 리뷰를 돌린 로드맵 에픽은 이 두 줄을 노출하지 않는다' "리더 수리 1: 다음 단계 명령 — 리더 아래는 두 줄을 노출하지 않는다"
assert_not_contains "$NSC" '노출 뒤에는 같은 정지 요건대로 턴을 끝낸다' "리더 수리 1: 옛 「리더 아래 ①/② 는 정리 뒤 턴 종료」 문장이 없다(양성 짝: 위 단언)"
fill="$(awk '/^\*\*각 skill 이 채우는 것\*\*/{f=1} f && /^$/{exit} f' "$CANON" | flat)"
[ -n "$fill" ] && ok "AC1(next-session)(양성): 「각 skill 이 채우는 것」 문단을 읽었다" || no "AC1(next-session)(양성): 「각 skill 이 채우는 것」 문단이 없다 — 아래 단언이 공허하다"
assert_contains "$fill" '**읽힐 경로 목록과 다음 단계 줄**(`## 다음 단계 명령`)' "AC1(next-session): 각 skill 이 채우는 것 = 경로 목록과 다음 단계 줄"
assert_not_contains "$fill" '바로 진행' "AC1(next-session): 채우는 것에 「바로 진행」이 없다"
stepa="$(block '^## Step A' '^## ' "$CANON" | flat)"
assert_contains "$stepa" '핸드오프 명령도 노출하지 않는다' "AC4: Step A — 핸드오프 명령도 노출하지 않는다"
assert_not_contains "$stepa" '`/compact` 도 노출하지 않는다' "AC4: Step A 옛 문면이 없다"
g1="$(block '^### 가드 1' '^##' "$CANON" | flat)"
[ -n "$g1" ] && ok "AC1(next-session)(양성): 가드 1 블록을 읽었다" || no "AC1(next-session)(양성): 가드 1 블록이 없다 — 아래 단언이 공허하다"
assert_contains "$g1" '기타 칸 「`/new` 후」 의 완료 동작은 skill 고유 단계를 마친 뒤 두 줄 명령과 위치를 노출하고 턴을 끝내는 것이다' "AC4(next-session): 가드 1 — 「/new 후」 의 완료 = 두 줄과 위치 노출 후 턴 종료"
assert_contains "$g1" '「이어서」 의 완료 동작은 고유 단계를 마친 뒤 같은 턴에 다음 skill 을 부르는 것이다' "가드 1 — 「이어서」 의 완료 = 같은 턴에 다음 skill 을 부른다"
assert_not_contains "$g1" '①/②' "가드 1 에 지운 ①/② 가 없다 (양성 짝: 위 두 단언)"
assert_not_contains "$g1" '바로 진행' "AC1(next-session): 가드 1 에 「바로 진행」이 없다"
g2="$(block '^### 가드 2' '^##' "$CANON" | flat)"
[ -n "$g2" ] && ok "AC1(next-session)(양성): 가드 2 블록을 읽었다" || no "AC1(next-session)(양성): 가드 2 블록이 없다 — 아래 단언이 공허하다"
assert_contains "$g2" '명령 노출 뒤 조기 진행 금지 (AC19)' "§2: 가드 2 제목 — 명령 노출 뒤 조기 진행 금지(앵커 번호 AC19 는 그대로)"
assert_contains "$g2" '**명령을 노출하면 그 턴은 거기서 종료(STOP)한다.**' "AC4: 가드 2 — 명령 노출 → 턴 종료"
assert_contains "$g2" '기타 칸 「`/new` 후」 를 고르면' "AC1(next-session): 가드 2 — 대상은 기타 칸 「/new 후」"
assert_contains "$g2" '이 가드는 이어 가는 게이트의 기타 칸 「`/new` 후」 와 로드맵 잡기가 머지 뒤 기타 칸 「`/new` 후」 로 보이는 두 줄에 선다.' "AC8: 가드 2 는 기타 칸 「/new 후」 두 자리(이어 가는 게이트 · 로드맵 잡기 머지 뒤)에만 선다"
assert_not_contains "$g2" '바로 진행' "AC1(next-session): 가드 2 에 「바로 진행」이 없다"
assert_not_contains "$g2" '명시적 예외' "AC1(next-session): 가드 2 의 정지 요건에 예외가 없다"
assert_not_contains "$g2" '여기서 계속' "AC35: 기타 칸 규칙은 가드 2 블록이 아니라 Step B 에 있다(양성 짝: Step B 단언)"
ver="$(block '^## 검증' '^## ' "$CANON" | flat)"
assert_contains "$ver" '명령을 노출하는 자리(기타 칸 「`/new` 후」)의 서술 *블록 안에서*' "§2: 검증 절 리뷰 레이어 = 명령 노출 자리(기타 칸 「/new 후」)"
assert_contains "$ver" '「다음 단계 줄」 블록' "AC1(next-session): 앵커 절 — 세 skill 의 표지 블록"
assert_contains "$ver" '기타 칸 「`/new` 후」 문장' "앵커 절 — 기타 칸 「/new 후」 문장"
for n in '「호출 모양」 절 옵션 표 ①·② 행' '「①/② 의 정지 요건」 불릿' 'Step B 표의 ① 행' '명령을 노출하는 각 옵션의 서술'; do
  assert_not_contains "$ver" "$n" "앵커 절 — 지운 압축 꼴 앵커가 없다: $n (양성 짝: 위 표지 블록 · 기타 칸 단언)"
done

# ── 옛 호출 모양 부재(코퍼스 전수) + 새 모양 실재 ──────────────────────────
ncorp="${#CORPUS[@]}"
for need in "$SK" "$README" "$CANON"; do
  case " ${CORPUS[*]+"${CORPUS[*]}"} " in
    *" $need "*) ok "AC6(양성): 코퍼스에 ${need#"$ROOT"/} 가 들어 있다" ;;
    *) no "AC6(양성): 코퍼스에 ${need#"$ROOT"/} 가 없다 — 부재 단언이 그 파일을 안 본다" ;;
  esac
done
old_hits="$(grep -nF -e '<seed 전문>' -e '<seed 파일 전문>' -- "${CORPUS[@]+"${CORPUS[@]}"}" 2>&1)"; grc=$?
if [ "$ncorp" -eq 0 ]; then
  no "AC6: 코퍼스 0개 — 부재를 잴 수 없다"
elif [ "$grc" -ge 2 ]; then
  no "AC6: grep 실패(rc=$grc) — 부재를 확인하지 못했다: $old_hits"
elif [ -n "$old_hits" ]; then
  no "AC6: 옛 호출 모양이 남았다:"; printf '%s\n' "$old_hits"
else
  ok "AC6: 옛 호출 모양(<seed 전문> · <seed 파일 전문>) 0건 — 문서 ${ncorp}개"
fi
assert_file_grep "$SK" '/spec-distill:context-build @<기록 경로>' "AC6: 새 모양(완전명)이 ${SK#"$ROOT"/} 에 있다"
# README 는 사람용이라 짧은 이름을 쓴다(D5) — 호출 이름이 아니라 핸드오프 모양만 잰다.
assert_file_grep "$README" '/context-build @<기록 경로>' "AC6: 새 모양(@<기록 경로>)이 ${README#"$ROOT"/} 에 있다"

# ── 풀어 쓴 옛 서술의 동기화 (§4 목록) ──────────────────────────────────
FIN="$SD/skills/context-build/references/finishing.md"
# 옛 seed 로 시작한 일을 이어 가면 「풀린 입력」이 seed 전문이다 — finishing 은 그 조건으로 S1 갈래를 연다.
assert_file_grep   "$FIN"    '「풀린 입력」이 `intent-seed`\(옛 `interview-seed`\) 전문이면 `S1` 의 본문을 손으로 옮겨 치지 않는다' "§4: finishing S1 문장이 seed 전문의 갈래를 적는다"
assert_file_absent "$README" '다음 세션 첫 턴에 붙여넣는 메시지' "§4: README 흐름도에 옛 서술이 없다"

# ── 끝맺음의 원자료 판결 — 옛 seed 로 시작한 일의 framing 기록을 절대경로로 받는다. 레포 이름의 빈칸 · 작은따옴표 · `$` 는 그대로다 ──
RSC="$SD/scripts/raw_source_check.sh"
RW="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$RW" ] && [ -d "$RW" ] || { echo "mktemp 실패"; exit 1; }
RW="$(cd "$RW" && pwd -P)"; trap 'rm -rf "$RW"' EXIT
RP="$RW/a b'c\$HOME"; mkdir -p "$RP/docs"; git init -q "$RP"
printf -- '---\ntype: interview-seed\naudit_file: s.audit.md\n---\n\n한 줄.\n' > "$RP/docs/s.md"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n원문.\n' > "$RP/docs/s.audit.md"
printf -- '---\ntype: context-state\nseed: docs/s.md\n---\n\nx\n' > "$RP/docs/b.state.md"
rsc_run() { ( cd "$RP" && PYTHONDONTWRITEBYTECODE=1 bash "$RSC" "$RP/docs/$1.md" 2>"$RW/err" ); printf '|%s' "$?"; }
assert_eq "$(rsc_run b)" "$(printf 'raw-source: FOUND %s\n|0' "$RP/docs/s.audit.md")" "원자료 판결: framing 기록의 절대경로를 낸다"
assert_eq "$(cat "$RW/err")" "" "원자료 판결: 찾았으면 표준 오류가 비어 있다"
rm "$RP/docs/s.md"; got="$(rsc_run b)"
assert_contains "$got" "raw-source: LOST " "원자료 판결: seed 를 잃으면 LOST 줄을 낸다"
assert_eq "${got##*|}|$(cat "$RW/err")" "0|[spec-distill] 원자료 판결 종료 코드 3 — 위 판결 줄대로 간다(멈추지 않는다)" "원자료 판결: LOST 는 알리고 0 으로 끝난다"
assert_eq "$(rsc_run gone)|$(cat "$RW/err")" "|2|[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: $RP/docs/gone.state.md" "원자료 판결: 상태 파일이 없으면 판결 없이 2 로 끝난다"

finish

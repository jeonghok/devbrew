#!/usr/bin/env bash
# guards: plugins/spec-distill/**
#
# seed `@경로` 핸드오프 — framing 게이트(이어 가는 게이트 · 기타 칸 `/new` 후 → `/spec-distill:context-build @<seed 경로>`) ·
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
assert_contains "$s2" '(<관측한 사유>). seed 를 만든 워크트리 디렉토리에서 세션을 열었는지 확인하라. 컨텍스트 쌓기를 시작하지 않는다.' "AC5: 부재 문구"
assert_contains "$s2" '시도한 절대경로를 모두 담아 아래 문구를 내고 멈춘다' "AC5: 정지 지시"
assert_contains "$s2" '시도: ' "@ 실패 문구가 시도한 절대경로를 싣는다"
assert_contains "$s2" '공백 없는 경로 한 토큰으로 다시 불러라' "@ 경로의 공백을 알리고 멈춘다"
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

# ── framing 게이트: 이어 가는 게이트 · 호출 모양 · 두 가드(옛 옵션 표 부재) ──────────────────────────
call="$(block '^### 호출 모양' '^##' "$SK")"
cf="$(printf '%s\n' "$call" | flat)"
# 호출 모양 절의 꼴은 이어 가는 게이트 하나다 — 압축 꼴의 선택지 넷 표(①–④ 행)와 「/compact 후」 행은 없다.
rows="$(printf '%s\n' "$call" | grep -E '^\| [①②③④] \|')"
nrows="$(printf '%s\n' "$rows" | grep -c .)"
assert_contains "$cf" '이어서 컨텍스트 쌓기 (권장)' "AC4(양성): 호출 모양 절을 읽었고 이어 가는 게이트의 첫 선택지가 있다"
assert_eq "$nrows" "0" "AC4: 호출 모양 절에 옵션 표 행(①–④)이 없다 (양성 짝: 위 이어서 단언)"
assert_not_contains "$cf" '압축 게이트' "AC4: 호출 모양 절에 지운 「압축 게이트」 가 없다 (양성 짝: 위 이어서 단언)"
assert_not_contains "$cf" '/compact' "AC1: 호출 모양 절에 /compact 가 없다 (양성 짝: 위 이어서 단언)"
assert_not_contains "$cf" '바로 진행' "AC1: 호출 모양 절에 「바로 진행」 행이 없다 (양성 짝: 위 이어서 단언)"
assert_contains "$cf" '기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면' "AC8(양성): 기타 칸 「/new 후」 갈래가 남는다"
assert_contains "$cf" '맥락 압축을 뜻하는 말을 적으면 불분명한 말로 보고 다시 묻는다.' "Review Focus 1: 의도 맞추기 기타 칸도 맥락 압축을 뜻하는 말은 다시 묻는다"
assert_contains "$cf" '`/spec-distill:context-build @<seed 경로>`' "AC1(양성): 다음 세션 줄이 남는다"
assert_contains "$cf" '`<seed 경로>` 는 `$SEED` 의 실제 값' "AC2: 자리표를 실제 값으로 치환하라는 지시"
assert_contains "$cf" '`/new` 뒤 같은 줄에' "AC2: /new 뒤 같은 줄에 붙이지 말라는 안내"
assert_contains "$cf" '세션 이름' "AC2: 같은 줄 텍스트가 세션 이름이 된다는 사실"
assert_contains "$cf" '명령 노출(「/new 후」) 바로 앞' "§4: 핸드오프 직전 커밋 시점 = 명령 노출 바로 앞"
assert_not_contains "$cf" '명령 노출(①/②) 바로 앞' "§4: 옛 ①/② 커밋 시점 문장이 없다 (양성 짝: 위 단언)"
assert_not_contains "$cf" '<seed 전문>' "§1: 호출 모양 절에 옛 붙여넣기 자리표가 없다"
for n in '이어서 컨텍스트 쌓기 (권장)' '같은 턴에 Skill 도구로 `spec-distill:context-build` 를 `@<seed 경로>` 인자로 부른다' \
         '부르지 않고 사유 한 줄' '«미커밋 — <사유>» 를 적은 채 부른다'; do
  assert_contains "$cf" "$n" "이어 가는 게이트: 호출 모양 — $n"
done

# 이어 가는 게이트 문단 — 선택지 셋 · 권장은 「이어서」 하나 · 「수정 필요」 에 옛 ③ 행의 동작(원장 열기 다시 돌기)이 옮겨 있다.
CONT_SK="$(awk 'BEGIN{RS=""} index($0,"**제안이 없으면 — 이어 가는 게이트(선택지 셋).**")==1{print; exit}' "$SK" | flat)"
[ -n "$CONT_SK" ] && ok "AC4(양성): intent-sync 이어 가는 게이트 문단을 읽었다" || no "AC4(양성): intent-sync 이어 가는 게이트 문단이 없다 — 아래 단언이 공허하다"
for n in '「이어서 컨텍스트 쌓기 (권장)」(얻음:' ' · 「수정 필요」(얻음:' ' · 「멈춤」(얻음:' '「수정 필요」 를 고르면 압축을 다시 깎고 이 게이트로 돌아온다' \
         '리뷰 라운드를 다시 열면 그 전에 원장 열기(`ledger-open`)를 먼저 다시 돈다' '「멈춤」 을 고르면 seed 와 audit 을 남기고 종료한다' \
         '컨텍스트 쌓기가 문서보다 이 대화에 기대 돌 수 있다'; do
  assert_contains "$CONT_SK" "$n" "AC4: 이어 가는 게이트 문단 — $n"
done
assert_eq "$(printf '%s' "$CONT_SK" | grep -oF '(권장)' | wc -l | tr -d ' ')" "1" "AC4: 이어 가는 게이트 문단의 권장은 「이어서」 하나"
for n in '표 ③' '표 ④' '자동 압축'; do
  assert_not_contains "$CONT_SK" "$n" "AC4: 이어 가는 게이트 문단에 옛 말이 없다 — $n (양성 짝: 위 단언)"
done
# 둘째 질문이 떠도 이어 가는 게이트다 — 첫 이름은 「이어서 다음 단계로 (권장)」 이고 이어서를 고르면 같은 턴에 고른 단계를 부른다.
SEC_SK="$(awk 'BEGIN{RS=""} index($0,"**다른 다음 단계(둘째 질문).**")==1{print; exit}' "$SK" | flat)"
[ -n "$SEC_SK" ] && ok "AC4(양성): intent-sync 둘째 질문 문단을 읽었다" || no "AC4(양성): intent-sync 둘째 질문 문단이 없다 — 아래 단언이 공허하다"
for n in '둘째 질문이 떠도 선택지는 셋이고 첫 이름은 「이어서 다음 단계로 (권장)」 이다' '「이어서」 를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계를 부른다' \
         '다음 단계가 문서보다 이 대화에 기대 돌 수 있다'; do
  assert_contains "$SEC_SK" "$n" "AC4: 둘째 질문 — $n"
done
SKF="$(cat "$SK")"
assert_not_contains "$SKF" '압축 게이트' "AC2 · AC4: intent-sync 에 지운 「압축 게이트」 가 없다 (양성 짝: 위 둘째 질문 단언)"
assert_not_contains "$SKF" '/compact' "AC1: intent-sync 에 /compact 가 없다 (양성 짝: 위 이어서 · 둘째 질문 단언)"
assert_not_contains "$SKF" '네 옵션' "AC2 · AC4: intent-sync 에 지운 「네 옵션」 이 없다 (양성 짝: 위 선택지 셋 단언)"

assert_contains "$(cat "$SK")" '4. 진행 게이트에서 「이어서 컨텍스트 쌓기」(둘째 질문이 뜨면 「이어서 다음 단계로」) 나 기타 칸 「/new 후」 를 고르면 **handoff 직전** 커밋 1회' "워크트리 절차: 이어 가는 게이트의 선택도 handoff 직전 커밋"
assert_not_contains "$(cat "$SK")" '「이어서 컨텍스트 쌓기」 나 ①/② 를 고르면' "워크트리 절차: 옛 ①/② 문장이 없다 (양성 짝: 위 단언)"
gb="$(block '^### 두 가드' '^##' "$SK")"
stop="$(printf '%s\n' "$gb" | awk '/^- \*\*명령 노출 뒤 조기 진행 금지\*\*/{f=1; print; next} f && /^- /{f=0} f' | flat)"
pol="$(printf '%s\n' "$gb" | awk '/^- \*\*polite stop 금지/{f=1; print; next} f && /^- /{f=0} f' | flat)"
[ -n "$stop" ] && ok "AC3(양성): 정지 가드 불릿을 읽었다" || no "AC3(양성): 정지 가드 불릿이 없다 — 아래 단언이 공허하다"
for n in '「/new 후」 를 고르면' '턴 종료(STOP)' '같은 턴에서 컨텍스트 쌓기를 시작하지 않습니다' '**다음 턴**' '사용자 트리거로만'; do
  assert_contains "$stop" "$n" "AC3: 정지 가드 한 불릿 안에 $n"
done
[ -n "$pol" ] && ok "§1(양성): polite stop 불릿을 읽었다" || no "§1(양성): polite stop 불릿이 없다 — 아래 단언이 공허하다"
assert_contains "$pol" '두 줄 명령을 노출하지 않고 설명만 하고 끝내는 것' "§1: 핸드오프 옵션의 polite stop 정의"
assert_contains "$pol" '컨텍스트 쌓기를 부르지 않고 설명만 하고 끝내는 것' "이어 가는 게이트: polite stop = 컨텍스트 쌓기를 부르지 않고 설명만"
assert_not_contains "$gb" 'cross-compact' "AC8: 가드 2 의 옛 이름이 없다 (양성 짝: 위 정지 가드 단언)"
assert_not_contains "$gb" '①/②' "AC8: 두 가드에 지운 ①/② 가 없다 (양성 짝: 위 정지 가드 · polite stop 단언)"
assert_not_contains "$gb" '압축 게이트' "AC8: 두 가드에 지운 압축 게이트가 없다 (양성 짝: 위 정지 가드 단언)"
assert_not_contains "$gb" '다음 단계로 가지 않는 것은' "§1: 옛 polite stop 문면이 남지 않았다"

# ── 이름 가드: 공백 거부 — 문구가 아니라 case 패턴을 실제로 돌려 잰다 ──────
case_pat() { awk -v c="$1" 'index($0, c) {getline; print; exit}' "$SK" | sed -E 's/^[[:space:]]*//; s/\).*$//'; }
rejects()  { bash -c 'case "$2" in '"$1"') echo R ;; *) echo A ;; esac' _ "$1" "$2"; }
tp="$(case_pat 'case "$TOPIC" in')"
ip="$(case_pat 'case "$IV_NAME" in')"
{ [ -n "$tp" ] && [ -n "$ip" ]; } \
  && ok "이름 가드(양성): case 패턴 둘을 읽었다" \
  || no "이름 가드(양성): case 패턴을 못 읽었다 (TOPIC='${tp}' IV_NAME='${ip}') — 아래 단언이 공허하다"
assert_eq "$(rejects "$tp" 'umbrella-kiosk')" A "이름 가드(양성 짝): 공백 없는 kebab TOPIC 은 통과"
assert_eq "$(rejects "$tp" 'umbrella kiosk')" R "이름 가드: 공백 든 TOPIC 거부"
assert_eq "$(rejects "$tp" "$(printf 'umbrella\tkiosk')")" R "이름 가드: 탭 든 TOPIC 거부"
assert_eq "$(rejects "$tp" '<kebab-topic>')" R "이름 가드: 자리표 TOPIC 거부 (기존 동작 유지)"
assert_eq "$(rejects "$ip" '2026-09-10-umbrella-kiosk-interview')" A "이름 가드(양성 짝): 공백 없는 IV_NAME 은 통과"
assert_eq "$(rejects "$ip" '2026-09-10-umbrella kiosk-interview')" R "이름 가드: 공백 든 IV_NAME 거부"

# ── 공유 계약: 정본 자체에 대한 단언 ───────────────────────────────────────
# Step B 의 꼴은 이어 가는 게이트 하나다 — 압축 꼴의 선택지 넷 표(①–④ 행)는 없다.
stepb="$(block '^## Step B' '^## ' "$CANON")"
STEPB_F="$(printf '%s\n' "$stepb" | flat)"
CONT="$(awk 'BEGIN{RS=""} index($0,"**이어 가는 게이트 — 선택지 셋.**")==1{print; exit}' "$CANON" | flat)"
OPTS="${CONT%%다시 불러야 이어진다)*}"
[ -n "$CONT" ] && [ "$OPTS" != "$CONT" ] && ok "AC4(양성): 정본 이어 가는 게이트 문단과 그 선택지 셋을 읽었다" || no "AC4(양성): 정본 이어 가는 게이트 문단(선택지 셋)이 없다 — 아래 단언이 공허하다"
assert_eq "$(printf '%s\n' "$stepb" | grep -cE '^\| [①②③④] \|')" "0" "AC4: Step B 에 선택지 넷 표(①–④ 행)가 없다 (양성 짝: 위 선택지 셋)"
assert_eq "$(printf '%s' "$OPTS" | grep -oF '(권장)' | wc -l | tr -d ' ')" "1" "AC4: 정본 선택지 셋의 권장은 「이어서」 하나"
for n in '「이어서 <다음 단계> (권장)」(얻음:' ' · 「수정 필요」(얻음:' ' · 「멈춤」(얻음:'; do
  assert_contains "$OPTS" "$n" "AC35: 이어 가는 게이트 선택지 셋 — $n"
done
assert_not_contains "$OPTS" '/new' "AC4: 「이어서」 선택지가 /new 를 못박지 않는다"
assert_not_contains "$STEPB_F" '맨 `/compact`' "AC1(next-session): Step B 에 맨 /compact 노출이 없다 (양성 짝: 아래 기타 칸 「/new 후」)"
assert_contains "$CONT" '기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면 고유 단계를 마친 뒤 `/new` 와 다음 세션 줄 두 줄' "AC1(next-session): 기타 칸 「/new 후」 = /new + 다음 세션 줄"
NSC="$(block '^## 다음 세션 명령' '^## ' "$CANON" | flat)"
assert_contains "$NSC" '첫 줄은 `/new` 하나다.' "AC1(next-session): 규칙 1 — 첫 줄은 /new 하나"
assert_not_contains "$NSC" '/compact' "AC1(next-session): 다음 세션 명령 절에 /compact 가 없다 (양성 짝: 위 단언)"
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
# 정본의 지휘자 아래 경로(지휘 세션이 돌린 로드맵 에픽): 질문 하나 · 같은 턴 계획 agent · 가드 1 그대로
for n in '**지휘자 아래 — 승인 질문 하나.**' '내줌: 설계에 남은 결함이 있으면 계획 담당자가 그 위에 계획을 쌓는다) · 「수정 필요」(' '내줌: 리뷰를 다시 돌아 계획 시작이 늦어진다) · 「멈춤」(' \
         '「수정 필요」 · 「멈춤」 은 아래 이어 가는 게이트의 같은 이름 선택지와 같게 간다' '「승인 — 계획 담당자에게 (권장)」(얻음:' \
         '같은 턴에 지휘 세션이 계획 agent 를 보낸다' '가드 2 가 다루는 자리가 아니다' '가드 1 은 그대로다' \
         '넘김 표의 게이트는 아래 「이어 가는 게이트 — 선택지 셋」 꼴이다'; do
  assert_contains "$STEPB_F" "$n" "지휘자 수리 1: 정본 Step B — $n"
done
for n in '「수정 필요」는 ③ 과 같은 후속 갈래로' '압축 게이트인 넘김의 질문은 넷 그대로다' '지휘자 아래 승인 질문에는 이 갈래가 없다' \
         '압축 게이트의 옵션은 넷이고 순서가 고정이다(' '지휘 세션이 끊기 좋은 자리에서 따로 권한다'; do
  assert_not_contains "$STEPB_F" "$n" "지휘자 수리 1: 정본 Step B 에 지운 압축 꼴 문장이 없다 — $n"
done
# 이어 가는 게이트 — 정본 Step B 의 선택지 셋 문단 · 실패 갈래
for n in '**이어 가는 게이트 — 선택지 셋.**' '부르지 않고 사유 한 줄'; do
  assert_contains "$STEPB_F" "$n" "이어 가는 게이트: 정본 Step B — $n"
done
assert_contains "$NSC" '지휘 세션이 리뷰를 돌린 로드맵 에픽은 이 두 줄을 노출하지 않는다' "지휘자 수리 1: 다음 세션 명령 — 지휘자 아래는 두 줄을 노출하지 않는다"
assert_not_contains "$NSC" '노출 뒤에는 같은 정지 요건대로 턴을 끝낸다' "지휘자 수리 1: 옛 「지휘자 아래 ①/② 는 정리 뒤 턴 종료」 문장이 없다(양성 짝: 위 단언)"
fill="$(awk '/^\*\*각 skill 이 채우는 것\*\*/{f=1} f && /^$/{exit} f' "$CANON" | flat)"
[ -n "$fill" ] && ok "AC1(next-session)(양성): 「각 skill 이 채우는 것」 문단을 읽었다" || no "AC1(next-session)(양성): 「각 skill 이 채우는 것」 문단이 없다 — 아래 단언이 공허하다"
assert_contains "$fill" '**읽힐 경로 목록과 다음 세션 줄**(`## 다음 세션 명령`)' "AC1(next-session): 각 skill 이 채우는 것 = 경로 목록과 다음 세션 줄"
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
assert_not_contains "$g2" 'cross-compact' "§2: 가드 2 의 옛 이름이 없다 (양성 짝: 위 단언)"
assert_contains "$g2" '**명령을 노출하면 그 턴은 거기서 종료(STOP)한다.**' "AC4: 가드 2 — 명령 노출 → 턴 종료"
assert_contains "$g2" '기타 칸 「`/new` 후」 를 고르면' "AC1(next-session): 가드 2 — 대상은 기타 칸 「/new 후」"
assert_contains "$g2" '이 가드는 이어 가는 게이트의 기타 칸 「`/new` 후」 와 로드맵 잡기가 머지 뒤 기타 칸 「`/new` 후」 로 보이는 두 줄에 선다.' "AC8: 가드 2 는 기타 칸 「/new 후」 두 자리(이어 가는 게이트 · 로드맵 잡기 머지 뒤)에만 선다"
assert_not_contains "$g2" '/compact' "AC1(next-session): 가드 2 에 /compact 가 없다 (양성 짝: 위 단언)"
assert_not_contains "$g2" '바로 진행' "AC1(next-session): 가드 2 에 「바로 진행」이 없다"
assert_not_contains "$g2" '명시적 예외' "AC1(next-session): 가드 2 의 정지 요건에 예외가 없다"
assert_not_contains "$g2" '여기서 계속' "AC35: 기타 칸 규칙은 가드 2 블록이 아니라 Step B 에 있다(양성 짝: Step B 단언)"
ver="$(block '^## 검증' '^## ' "$CANON" | flat)"
assert_contains "$ver" '명령을 노출하는 자리(기타 칸 「`/new` 후」)의 서술 *블록 안에서*' "§2: 검증 절 리뷰 레이어 = 명령 노출 자리(기타 칸 「/new 후」)"
assert_contains "$ver" '「다음 세션 줄 — ①/② 공통」 블록' "AC1(next-session): 앵커 절 — 세 skill 의 표지 블록"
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
assert_file_grep "$SK" '/spec-distill:context-build @<seed 경로>' "AC6: 새 모양(완전명)이 ${SK#"$ROOT"/} 에 있다"
# README 는 사람용이라 짧은 이름을 쓴다(D5) — 호출 이름이 아니라 `@<seed 경로>` 핸드오프 모양만 잰다.
assert_file_grep "$README" '/context-build @<seed 경로>' "AC6: 새 모양이 ${README#"$ROOT"/} 에 있다"

# ── 풀어 쓴 옛 서술의 동기화 (§4 목록) ──────────────────────────────────
TPL="$SD/templates/interview-seed-audit-template.md"
SEEDIN="$SD/skills/context-build/references/seed-input.md"
FIN="$SD/skills/context-build/references/finishing.md"
assert_file_grep   "$TPL"    '`/spec-distill:context-build @<seed 경로>` 가 가리키는 것은 payload' "§4: audit 템플릿 인용 블록이 새 모양"
assert_file_absent "$TPL"    '첫 턴에 붙여넣는' "§4: audit 템플릿에 옛 핸드오프 서술이 없다"
assert_file_grep   "$SEEDIN" '`/spec-distill:context-build @<seed 경로>` 를 치게 하고' "§4: seed-input 도착 경로가 새 모양"
assert_file_absent "$SEEDIN" '붙여넣게 하고' "§4: seed-input 에 옛 도착 경로가 없다"
# 두 도착 경로(`@경로` · 붙여넣기) 모두 「풀린 입력」이 seed 전문이 된다 — finishing 은 그 조건 하나로 S1 갈래를 연다.
assert_file_grep   "$FIN"    '「풀린 입력」이 `intent-seed`\(옛 `interview-seed`\) 전문이면 `S1` 의 본문을 손으로 옮겨 치지 않는다' "§4: finishing S1 문장이 seed 전문(두 도착 경로)의 갈래를 적는다"
assert_file_absent "$README" '다음 세션 첫 턴에 붙여넣는 메시지' "§4: README 흐름도에 옛 서술이 없다"

finish

#!/usr/bin/env bash
# 규약 정렬: CLAUDE.md · philosophy · plugin-authoring.md에서 능력
# 상한(N≥5 하드 게이트 · 기본값 편향 · wall-clock budget · single-file trivia 제약)이
# 사라졌고, 그 자리를 대체하는 재평가-가능 원칙과 agent model 규약이 들어섰고,
# cost_class: high 는 지출 승인 대신 규모를 공시하되 범위를 고르는 질문(P17)은 남는지 검증한다.
#
# 왜 이 락이 필요한가: 코드/프롬프트에서 능력 억제를 제거해도, 그 억제를 정당화하던
# "규약"(CLAUDE.md·철학 문서)이 남아 있으면 다음 저자가 같은 억제를 "규약을 따른 것"이라며
# 재도입한다 — 이 락은 규약 쪽을 잠근다.
#
# 범위 밖 (기록이므로 무변경): CHANGELOG · docs/handoff/** · docs/superpowers/**
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT" || exit 1
. "$ROOT/shared/tests/assert.sh"

CLAUDE_MD="CLAUDE.md"
PHIL="docs/philosophy/devbrew-harness-philosophy.md"
AUTHORING="docs/plugin-authoring.md"

# 규약 문서 집합은 **도출**한다 — 세 변수 하드코딩은 네 번째 문서가 생기는 순간
# fail-open이다(같은 cap 문장을 다른 규약 문서에 옮기면 통과한다).
GOV_DOCS=("$CLAUDE_MD")
while IFS= read -r f; do [[ -n "$f" ]] && GOV_DOCS+=("$f"); done \
  < <(ls docs/philosophy/*.md docs/plugin-authoring.md 2>/dev/null)
if [[ "${#GOV_DOCS[@]}" -ge 3 ]]; then
  ok "코퍼스 도출: 규약 문서 ${#GOV_DOCS[@]}개 (하드코딩 아님)"
else
  no "코퍼스 도출 실패 — 규약 문서를 ${#GOV_DOCS[@]}개만 찾았다 (아래 판정 무의미)"
fi

# **인용부까지 본다**: 규칙을 정의 지점(`CLAUDE.md`·`docs/philosophy/`)에서 지워도
# `plugins/` 의 인용부가 그 규칙을 현존 백스톱으로 계속 인용하면 삭제 전보다 나쁘다
# (삭제 전엔 최소한 참이었다). 규칙의 제거는 정의부만 봐서는 인증할 수 없다.
# CHANGELOG·tests·fixtures는 이력/코퍼스이므로 제외한다(과거 기록은 고쳐 쓰지 않는다).
CITE_FILES=()
while IFS= read -r f; do [[ -n "$f" ]] && CITE_FILES+=("$f"); done < <(
  find plugins -name '*.md' -not -path '*/tests/*' -not -name 'CHANGELOG.md' 2>/dev/null)
if [[ "${#CITE_FILES[@]}" -ge 20 ]]; then
  ok "인용부 코퍼스 실재: plugins/ 산문 ${#CITE_FILES[@]}개 파일"
else
  no "인용부 코퍼스가 ${#CITE_FILES[@]}개뿐 — 경로가 깨졌다 (아래 인용 판정 무의미)"
fi

# --- 숫자 임계 · 기본값 편향 · wall-clock 부재, cost_class 는 규모 공시 ---
# N-접두 형태("N ≥ 5"/"N≥5")만 찾으면 접두 없는 bare "≥5" 를 놓친다 — ≥/>= 뒤에 5가
# 바로 오는 형태를 접두 유무와 무관하게 잡는다("N ≥ 5"·"N≥5"·bare "≥5"·"≥ 5"·">=5"·">= 5").
# 오탐 점검: CLAUDE.md의 끄기 변수 placeholder `…>=1`(5가 아니라 1), philosophy의
# "5-ritual gate"(비교 연산자 없이 숫자만 등장).
if grep -qE '(≥|>=)[[:space:]]*5' "${GOV_DOCS[@]}"; then
  no "fan-out 하드 게이트 임계(≥5, N-접두 여부 무관)가 규약 문서에 잔존한다"
else
  ok "fan-out 하드 게이트 임계(≥5, N-접두 여부 무관) 없음"
fi

# 위 assert는 **글리프**만 막는다 — 산문형 'fan-out이 5 이상이면 … 금지'나 다른 임계값은
# 그대로 통과한다. 리터럴 값을 쫓는 대신 **개념**을 잠근다: fan-out을 숫자 임계에 묶는 문장 자체.
# 개념·표기·언어 세 축을 모두 접는다 — 한글 수사("다섯을 넘으면" — 아라비아 숫자 없음),
# 개념 별칭("동시 subagent 수가 5 이상", "병렬 agent 3개를 초과"), 영어
# ("when fan-out exceeds 4"), 어미("팬아웃은 4개까지만 허용").
# 오탐 점검: 규약 문서의 fan-out 언급은 선언 요구이고 임계 숫자가 없다.
# 열거는 언제나 fail-open이므로 완전할 수 없지만, **값 하나만 바꾸면 통과**하는
# 상태에서 **개념을 다른 이름으로 부르고 다른 언어로 써야 통과**하는 상태로 올린다.
CAP_SUBJECT='fan-out|팬아웃|subagent[[:space:]]*(수|개수|count)|동시[[:space:]]*(실행|dispatch)|병렬[[:space:]]*(agent|에이전트)|parallel[[:space:]]+agents?|concurrent[[:space:]]+subagents?'
CAP_QUANT='[0-9]|하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열|한[[:space:]]*개|두[[:space:]]*개|세[[:space:]]*개|네[[:space:]]*개|다섯[[:space:]]*개'
CAP_COMPARE='이상|초과|넘으|넘는|부터|까지만|이하|미만|≥|>=|이면|exceeds?|more[[:space:]]+than|at[[:space:]]+most|no[[:space:]]+more[[:space:]]+than|maximum|max[[:space:]]+of|limit'
if grep -hE "$CAP_SUBJECT" "${GOV_DOCS[@]}" \
     | grep -E "$CAP_QUANT" \
     | grep -qE "$CAP_COMPARE"; then
  no "fan-out(및 개념 별칭)을 수량 임계에 묶는 문장이 잔존한다 — 값·표기·언어를 바꿔도 같은 억제다"
else
  ok "fan-out 개념을 수량 임계에 묶는 문장 없음 (별칭·한글수사·영어 포함)"
fi

# 두 particle 변형(를/가) 모두 커버 — 같은 문구가 "single-agent를 default로"와
# "single-agent가 default다"로 문서마다 다르게 적힐 수 있다.
if grep -qE 'single-agent(를|가) default' "${GOV_DOCS[@]}"; then
  no "'single-agent ... default' 기본값 편향 문구가 잔존한다"
else
  ok "기본값-편향(single-agent default) 문구 없음"
fi

# wall-clock은 규약 문서 전체에서 본다 — CLAUDE.md만 보면 philosophy에 같은 요구를
# 다시 써도 통과한다.
if grep -qE 'wall-clock' "${GOV_DOCS[@]}"; then
  no "규약 문서에 wall-clock budget 문구가 잔존한다 (spec-distill v0.17.0이 이미 폐기한 것을 규약이 요구 중)"
else
  ok "규약 문서에 wall-clock 문구 없음"
fi

# ── 삭제된 규칙을 **현존 백스톱으로 인용**하는 곳이 없다 ────────────────
# 규칙을 정의부에서 지우고 완료를 선언해도, 그 규칙이 인용부에서 계속 논거로
# 쓰이면 제거는 완료된 것이 아니다 — 오히려 삭제 전보다 나쁘다(삭제 전엔 참이었다).
#
# 식별자 grep으로는 못 찾는다: 인용부는 `AP9` 같은 식별자 없이 `devbrew N≥5 게이트`
# 처럼 적힐 수 있다. **개념 별칭으로** 훑는다.
# 자기 자신(이 락)과 이력(CHANGELOG)·테스트는 코퍼스에서 제외돼 있다.
cite_hits=""
if [[ "${#CITE_FILES[@]}" -gt 0 ]]; then
  cite_hits="$(grep -nE '(fan-out|팬아웃|N)[[:space:]]*(≥|>=)[[:space:]]*5|N≥5|single-file formatting|단일 파일 formatting|단일 파일 내 단일' "${CITE_FILES[@]}" 2>/dev/null \
    | grep -vE '제거|removed|no longer exists|더는|파일 수와 무관|파일 수는' || true)"
fi
if [[ -z "$cite_hits" ]]; then
  ok "plugins/ 산문에 삭제된 규칙의 현존-백스톱 인용 없음"
else
  no "삭제된 규칙을 현존 백스톱으로 인용하는 곳이 남았다"
  printf '      %s\n' $(printf '%s\n' "$cite_hits" | cut -d: -f1 | sort -u)
fi

# cost_class: high 는 지출 승인 대신 규모를 한 줄로 공시한다.
# CLAUDE.md 본문은 `cost_class`와 `high`를 별개 backtick span으로 적어 리터럴
# "cost_class: high" 문자열이 존재하지 않는다 — 그래서 cost 줄의 고유 문장을 앵커한다.
# 사용자 결정권(P17 사용자 주권)이 남는 자리는 범위 고르기다 — 범위 질문 양성 단언이 그것을 잠근다.
COST_C="$(grep -F '**모든 skill 은 frontmatter `metadata` 아래에 `cost_class` 를 선언한다**' "$CLAUDE_MD")"
p22="$(awk '/^### P22/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
assert_contains "$COST_C" '한 줄로 알리고 진행한다' "CLAUDE.md 공시 문장(양)"
assert_contains "$COST_C" '크게 쓰기 전에 규모' "CLAUDE.md 공시는 크게 쓰기 전에 한다"
assert_contains "$COST_C" '지출 승인을 묻지 않는다' "CLAUDE.md cost 줄: 지출 승인 없음"
assert_contains "$COST_C" '상한을 여는 질문은 지출 승인이 아니다' "CLAUDE.md cost 줄: 상한을 여는 질문은 지출 승인이 아니다"
assert_contains "$COST_C" '범위를 고르는 질문도 지출 승인이 아니라 그대로 묻는다' "P17 — 사용자 결정권은 범위 고르기에 남는다(양)"
for gone in '지출 전 명시적 `AskUserQuestion` 승인 게이트를 invoke해야 함' '이름 붙인 예외' 'worst-case 가 high 인 `variable`'; do
  assert_not_contains "$(cat "$CLAUDE_MD")" "$gone" "CLAUDE.md 에 「${gone}」 없음"
done
assert_contains "$p22" 'cost_class: high' "P22 리터럴"
assert_contains "$p22" '범위를 고르는 질문은 사용자 결정이라 남는다' "P22 범위 질문"
assert_not_contains "$p22" '승인 게이트가 필수' "P22 옛 게이트 없음"
assert_not_contains "$p22" '<Use_When>' "P22 죽은 장치 없음"
# P22 의 코드 줄이 규모 공시 장치를 가리킨다.
P22_CODE="$(grep -F '코드:' <<<"$p22")"
assert_contains "$P22_CODE" '규모 공시' "P22 코드 줄이 규모 공시 장치를 가리킨다"

# --- philosophy — Three Laws 집행은 불변, 개별 임계치는 재평가 대상 ---
# 부분 문자열 assert는 **자기 부정문에도 만족된다**: '재평가 대상'은
# '재평가 대상이 **아니다**' 안에 그대로 들어 있어, 정반대 정책으로 바꿔도 통과한다.
# 문장 전체를 앵커하고 부정형을 따로 막는다 — 긍정 assert 하나로는 의미를 잴 수 없다.
if grep -qF '재평가 대상이다' "$PHIL"; then
  ok "임계치·예산·상한이 재평가 대상임을 명시하는 문장 실재"
else
  no "philosophy에 '재평가 대상이다' 문장이 없다 — sweep 자체가 규칙 위반으로 읽힌다"
fi
if grep -qE '재평가 대상이[[:space:]]*아니' "$PHIL"; then
  no "'재평가 대상이 아니다'로 정책이 뒤집혔다 — 긍정 assert만으로는 못 잡는 반전이다"
else
  ok "재평가 가능성을 부정하는 문구 없음"
fi
if grep -qF '모델 성능이 향상돼도 이 메커니즘은 불변이다' "$PHIL"; then
  no "philosophy 옛 원문(전면 불변 선언)이 아직 남아 있다"
else
  ok "philosophy 옛 원문(전면 불변 선언) 제거됨"
fi

# --- P12 trivia escape에서 single-file 제약 제거 (섹션 윈도우로 스코프) ---
# 전역 grep은 문서 다른 절의 우연한 "single-file" 언급에도 만족될 수 있다 — P12
# 섹션(다음 ## 또는 ### 헤딩 전까지)으로 잘라서 그 안에서만 확인한다.
p12="$(awk '/^### P12/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
if [ -z "$p12" ]; then
  no "philosophy에서 ### P12 섹션을 찾지 못했다"
elif grep -qF 'single-file' <<<"$p12"; then
  no "P12 섹션에 single-file 제약이 잔존한다 (multi-file trivia diff가 여전히 게이트에 걸린다)"
else
  ok "P12 섹션에 single-file 제약 없음"
fi

# --- docs/plugin-authoring.md 의 agent model 규약 — «키 부재» ---
# `inherit` 도 사용자의 subagent 기본 티어 설정을 덮어쓴다(CLI 2.1.261 실측) — 규약은
# 「키를 두지 않는다」이고, 새 처방 · 옛 처방 리터럴 두 개로 방향을 못 박는다.
NEW_RULE='**agent frontmatter 에 `model` 키를 두지 않는다.**'
OLD_RULE='**agent `model:`은 `inherit`.**'
if [ ! -f "$AUTHORING" ]; then
  no "docs/plugin-authoring.md 부재 — 규약 문장 검사 3개를 판정할 수 없다 (fail-closed)"
else
  if grep -qF "$NEW_RULE" "$AUTHORING"; then
    ok "plugin-authoring.md 에 «model 키 부재» 처방 존재"
  else
    no "«model 키 부재» 처방 문장이 없다 — 신규 플러그인이 티어를 핀할 수 있다"
  fi
  if grep -qF "$OLD_RULE" "$AUTHORING"; then
    no "옛 처방(\`inherit\`)이 되살아났다 — 규약이 뒤집혔다"
  else
    ok "옛 inherit 처방 없음"
  fi
  if grep -qE '^model: inherit' "$AUTHORING"; then
    no "authoring 문서에 model: inherit 코드 예시가 있다"
  else
    ok "model: inherit 코드 예시 없음"
  fi
fi
# --- Law 1 — 지금 막는 자리(사실) · 중간 단계 · trivia escape 보존 ---
LAW1_C="$(grep -F '**Law 1 — Clarity Before Code.**' "$CLAUDE_MD")"
LAW1_P="$(grep -F '**Law 1 — Clarity Before Code.**' "$PHIL")"
MID_DEFAULT='기본은 설계 → 계획 → 구현이다'
MID='가벼운 꼴(PR 본문의 계획 · 짧은 brief)을 고를 수 있다'
MID_COVER='가벼운 꼴도 필수 섹션이 다루는 것을 짧게 덮고'
FACT='승인을 막는 지적으로 낸다 — 기계 게이트는 아니다'
assert_contains "$LAW1_C" "$MID_DEFAULT" "CLAUDE.md Law 1: 기본 흐름은 설계 → 계획 → 구현"
assert_contains "$LAW1_C" "$MID"   "CLAUDE.md Law 1 에 중간 단계 문장"
assert_contains "$LAW1_C" "$MID_COVER" "CLAUDE.md Law 1: 가벼운 꼴도 필수 섹션을 짧게 덮는다"
assert_contains "$p12"    "$MID_DEFAULT" "P12: 기본 흐름은 설계 → 계획 → 구현"
assert_contains "$p12"    "$MID"   "P12 에 중간 단계 문장"
assert_contains "$p12"    "$MID_COVER" "P12: 가벼운 꼴도 필수 섹션을 짧게 덮는다"
assert_contains "$LAW1_C" '**파일 수와 무관하게**)는 게이트 우회' "CLAUDE.md trivia escape 그대로(양)"
assert_contains "$p12"    '파일 수와 무관하게)만 게이트를 우회하고' "P12 trivia escape 그대로(양)"
assert_contains "$LAW1_C" "$FACT" "CLAUDE.md Law 1 이 설계문서 쪽 사실을 쓴다"
assert_contains "$LAW1_P" "$FACT" "철학 Law 1 이 설계문서 쪽 사실을 쓴다"
assert_contains "$(grep -F '**Law 1 (Clarity Before Code)**' plugins/spec-distill/README.md)" "$FACT" "spec-distill README Law 1 이 같은 사실"
assert_not_contains "$(cat plugins/spec-distill/README.md)" '필수 섹션 게이트 구현은 0' "README 옛 구 없음"
assert_contains "$LAW1_C" '`check_brief.py` 가 구조로 막는다' "CLAUDE.md Law 1 — brief 는 구조로 막는다"
assert_contains "$LAW1_P" '`check_brief.py` 가 구조로 막는다' "철학 Law 1 — brief 는 구조로 막는다"
assert_not_contains "$LAW1_C" '최소한 **구조적 게이트** (필수 섹션:' "CLAUDE.md 에 없는 구조 게이트를 있다고 쓰던 옛 구가 없다"
assert_not_contains "$LAW1_P" 'silent하게 skip할 수 없는 구조적 게이트' "철학 Law 1 의 옛 구가 없다"

# --- persona 편집은 기본값, 더 맞는 자리면 그것 ---
PERS_C="$(grep -F '**버그가 리뷰를 탈출하면**' "$CLAUDE_MD")"
p10="$(awk '/^### P10/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
NEWP='락 · 스크립트 · skill 이면 그것을 고치고'
assert_contains "$PERS_C" '기본 해결책은 잡았어야 할 reviewer persona 파일을 편집하는 것이다' "CLAUDE.md persona 편집이 기본 해결책이다"
assert_contains "$PERS_C" '코드만 패치하지 않는다' "CLAUDE.md 코드만 패치하지 않는다"
assert_contains "$PERS_C" "$NEWP" "CLAUDE.md — 더 맞는 자리면 그것"
assert_not_contains "$PERS_C" '메모리' "CLAUDE.md persona 문장에 메모리가 없다"
assert_contains "$p10" "$NEWP" "P10 — 더 맞는 자리면 그것"
assert_not_contains "$p10" '메모리' "P10 에 메모리가 없다"
assert_not_contains "$p10" 'fix는 코드 패치가 아니라 그 버그를 잡았어야 할 persona 파일 편집이고' "P10 옛 문장이 없다"
for f in plugins/quality-gates/README.md plugins/plugin-audit/README.md plugins/plugin-audit/skills/plugin-audit/SKILL.md; do
  assert_contains "$(tr '\n' ' ' < "$f" | tr -s ' ')" '락 · 스크립트 · skill 이면 그것을 고친다' "$f 가 같은 뜻"
done

# --- skill 로드는 기본 경로, 가이드의 qg 폴더와 감사 완전명 ---
assert_contains "$(grep -F 'plugin-dev:plugin-structure' "$CLAUDE_MD")" '다른 길이 맞으면 이유를 적는다' "CLAUDE.md 가 기본 경로 꼴"
assert_not_contains "$(cat "$CLAUDE_MD")" 'skill을 먼저 로드' "CLAUDE.md 강제 구 없음"
if [ ! -f "$AUTHORING" ]; then
  no "docs/plugin-authoring.md 부재 — 가이드 문장 검사를 판정할 수 없다 (fail-closed)"
else
AUTH="$(cat "$AUTHORING")"
AUTH_STEP="$(grep -F '**단계별 문법 레퍼런스**' "$AUTHORING")"
assert_contains "$AUTH_STEP" '기본은 해당 단계에 들어갈 때 그 단계의 skill 을 로드' "가이드 기본 경로: 단계에 들어갈 때 그 단계의 skill 을 로드"
assert_contains "$AUTH_STEP" '다른 순서가 맞으면 이유를 적는다' "가이드 기본 경로: 다른 순서는 이유를 적는다(같은 문단)"
for gone in '해당 단계에 진입할 때만 로드' '선행 일괄 로드는 progressive disclosure 위반' '이 단계에서 필요한 유일한 것' '`/plugin-audit` ('; do
  assert_not_contains "$AUTH" "$gone" "가이드에 「${gone}」 없음"
done
assert_contains "$AUTH" '`/plugin-audit:plugin-audit`' "가이드에 /plugin-audit:plugin-audit 완전명(양)"
assert_contains "$AUTH" '`agents/`, `references/`, `scripts/`, `skills/`를 shipping' "가이드의 qg 폴더 목록이 지금 폴더다"
assert_not_contains "$AUTH" 'writer + reviewer + hook 파이프라인' "qg 에 없는 hook 을 말하던 구가 없다"
fi

# --- 장치와 맞춘 규칙 문장 ---
cline() { grep -F -- "$1" "$CLAUDE_MD"; }
assert_not_contains "$(cline '**레포 전용 값 금지.**')" '`gh`' "레포 전용 값 글머리: gh 는 레포마다 정할 값이 아니다"
assert_contains "$(cline '**레포 전용 값 금지.**')" '경로 · 테스트 명령 · 브랜치 · 모델 같은 값' "레포 전용 값 글머리: 경로 · 테스트 명령 · 브랜치 · 모델(양)"
assert_contains "$(cline '**Scoped agents')" '첫머리에 맡는 일을 밝힌다' "Scoped agents 글머리: 첫머리에 맡는 일을 밝힌다"
assert_not_contains "$(cline '**Scoped agents')" 'You are NOT responsible for Z' "Scoped agents 글머리: 영어 공식 강제 없음"
assert_contains "$(cline '**최소 버전이 선언된 의존성.**')" '`dependencies.md` 표(이름 · 최소 판 · 강도 · 없을 때)' "의존성 글머리: dependencies.md 표의 칸"
assert_contains "$(cline '**최소 버전이 선언된 의존성.**')" '`check_deps.py measure`' "의존성 글머리: 판 측정"
assert_contains "$(cline '**최소 버전이 선언된 의존성.**')" '판을 잴 길이 없는 외부 플러그인 행만 판 칸 둘에 `—` 를 적는다' "의존성 글머리: 판을 잴 길이 없는 외부 플러그인 행만 예외"
assert_contains "$(cline '**JSON이 아니라 마크다운 state.**')" '로드맵 단위 지휘 기계 상태(`machine.md`)' "상태 글머리: 수명 넷"
assert_contains "$(cline '**JSON이 아니라 마크다운 state.**')" '링크 검사 없이 만든다' "상태 글머리: 링크 검사 없는 예외"
assert_not_contains "$(cline '**JSON이 아니라 마크다운 state.**')" '실패 시 디버깅을 위해' "상태 글머리: 없는 동작을 쓰지 않는다"
assert_contains "$(cline '**JSON이 아니라 마크다운 state.**')" '**Secret 기록 금지**' "상태 글머리가 Secret 기록을 금한다"
assert_contains "$(cline '**JSON이 아니라 마크다운 state.**')" '마지막 경로 성분의 링크를 따라가지 않는다' "상태 글머리: 상태 폴더 쓰기는 마지막 경로 성분의 링크를 따라가지 않는다"
assert_contains "$(cline '**끄는 길은 공식 장치 먼저.**')" '끄기 변수는 보안 컨트롤이다' "끄는 길 글머리: 끄기 변수는 보안 컨트롤이다"
assert_contains "$(cline '**끄는 길은 공식 장치 먼저.**')" '무시할 수 없고' "끄는 길 글머리: 읽는 코드는 끄기 변수 값을 무시할 수 없다"
assert_contains "$(cline '**끄는 길은 공식 장치 먼저.**')" '은퇴는 한 판 동안 옛 이름을 그대로 듣고 알린 뒤에 하며 CHANGELOG `Removed` 와 README 에 공시한다' "끄는 길 글머리: 끄기 변수 은퇴는 한 판 동안 옛 이름을 듣고 알린 뒤에 하고 공시한다"
assert_not_contains "$(cat "$CLAUDE_MD")" '모든 훅에 kill switch' "옛 kill switch 글머리가 없다(양의 짝은 위 끄는 길 글머리 단언)"
assert_contains "$(cline '**훅 공존.**')" 'Hooks Installed(한국어 README 는 「설치된 Hook」)' "훅 공존 글머리: 설치된 Hook 절 이름"
assert_contains "$(cline '**Loud logging')" '필수 의존(`dependencies.md` 강도 멈춤)은 이유와 설치 방법을 보이고 멈춘다' "Loud logging 글머리: 필수 의존은 이유와 설치 방법을 보이고 멈춘다"
assert_contains "$(grep -F '## 목차' "$CLAUDE_MD")" '한 번 쓰고 닫는 계획 · 기록은 모델이 판단한다' "목차 글머리: 한 번 쓰고 닫는 계획 · 기록은 모델이 판단한다"
p13="$(awk '/^### P13/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
assert_contains "$p13" '`plugins/project-init/hooks/hooks.json` · `shared/entry/entry_preflight.py`' "P13 코드 줄이 hooks.json · entry_preflight.py 를 가리킨다"
assert_not_contains "$p13" 'hook=집행 레이어' "P13 옛 구 없음"
STYLE="$(grep -F '`style/`' shared/README.md)"
assert_not_grep "$STYLE" '[0-9]+곳' "shared/README 에 사본 수 숫자가 없다"
assert_contains "$STYLE" '링크로 싣' "shared/README 가 플러그인이 링크로 싣는다고 말한다(양)"

# --- 공식 쪽으로 옮긴 규칙 문장 ---
META_C="$(cline '**`plugin.json` — 필수 키와 판 올림.**')"
assert_contains "$META_C" '`plugin.json` 의 필수 키는 `name` 하나다' "필수 키는 name 하나"
assert_contains "$META_C" '`version` · `description` · `author` 를 빼면 `claude plugin validate` 가 경고를 낸다' "빼면 경고하는 키 셋"
assert_contains "$META_C" '올림 단위는 기본 브랜치에 머지되는 PR 하나다 — PR 안에서 커밋마다 올리지 않는다.' "판 올림 단위"
assert_contains "$META_C" '① `plugins/<X>/` 아래 파일(그 폴더 바로 아래의 `plugins/<X>/tests/` 폴더 · `CHANGELOG.md` · `README.md` 는 제외)을 바꾸거나' "판을 올리는 때 ①"
assert_contains "$META_C" '② X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꿀 때다.' "판을 올리는 때 ②"
assert_contains "$META_C" '그 밖의 변경(`shared/tests/` · `tools/` · `docs/` 처럼 설치본에 실리지 않는 것)으로는 올리지 않는다.' "판을 올리지 않는 때"
assert_contains "$META_C" '동작에 닿지 않는 변경(주석 · 오탈자)만 있는 PR 은 이유를 PR 본문에 적고 올리지 않을 수 있다.' "판 올림 판단 문장"
# ps_banned <파일>: `## Plugin Shape` 절(제목 다음 줄부터 다음 `## ` 앞까지)에 있는 금지 낱말을 낸다
ps_banned() { awk '/^## Plugin Shape$/{f=1;next} /^## /{f=0} f' "$1" | grep -o -e 'integrity' -e '모든 PR마다' | sort -u; }
assert_eq "$(ps_banned "$CLAUDE_MD")" "" "Plugin Shape 절에 「모든 PR마다」 · integrity 가 없다"
PSD="$(mktemp -d)"
if [ -z "$PSD" ] || [ ! -d "$PSD" ]; then
  no "mktemp 실패"
else
  awk '{print} /^## Doc Conventions$/{print "모든 PR마다 integrity"}' "$CLAUDE_MD" > "$PSD/outside.md"
  awk '{print} /^## Plugin Shape$/{print "모든 PR마다 integrity"}' "$CLAUDE_MD" > "$PSD/inside.md"
  assert_eq "$(ps_banned "$PSD/outside.md")" "" "절 밖(Doc Conventions)의 두 낱말은 판정에 안 걸린다"
  assert_contains "$(ps_banned "$PSD/inside.md")" 'integrity' "절 안에 넣은 integrity 는 걸린다(양성 대조)"
  assert_contains "$(ps_banned "$PSD/inside.md")" '모든 PR마다' "절 안에 넣은 「모든 PR마다」 는 걸린다(양성 대조)"
  rm -rf "$PSD"
fi
p21="$(awk '/^### P21/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
assert_not_contains "$p21" 'integrity' "P21 에 integrity 가 없다"
assert_contains "$p21" '— state secret hygiene, description prompt-injection 리뷰가 floor.' "P21 의 남은 floor 둘(양)"
ALLOW_C="$(cline '**`allowed-tools` 는 제한이 아니다.**')"
assert_contains "$ALLOW_C" '**이 키는 제한이 아니다.**' "틀린 것은 키에 대한 믿음"
assert_not_contains "$ALLOW_C" '이 계층은 제한이 아니다' "「이 계층은」 이 없다"
assert_contains "$ALLOW_C" 'skill 이 도는 동안 도구를 실제로 빼는 실재 키는 `disallowed-tools`(kebab)다' "skill 의 disallowed-tools 는 실재 키"
assert_contains "$ALLOW_C" '막지 못하므로 Law 2 의 집행 지점이 아니다' "Law 2 집행 지점이 아니다"
assert_contains "$ALLOW_C" 'agent 에서 도구를 빼는 키는 camelCase `disallowedTools` 다.' "agent 쪽은 camelCase"
SCOPED_C="$(cline '**Scoped agents')"
assert_contains "$SCOPED_C" '**agent frontmatter 에서 도구를 다루는 실재 필드는 `tools`(allowlist)와 `disallowedTools`(denylist) 둘뿐이다**' "agent 도구 필드 문장"
assert_contains "$SCOPED_C" 'skill 의 `disallowed-tools`(kebab)를 agent에 그대로 적으면' "헷갈리는 짝에 skill 의 kebab 키"
AUTH6="$(cat "$AUTHORING")"
TREE6="$(awk '/^```$/{n++; next} n==1' "$AUTHORING")"
assert_contains "$TREE6" '# 필수 키는 name 하나 — version · description · author 를 빼면 claude plugin validate 가 경고' "가이드 plugin.json 주석"
assert_contains "$TREE6" '# frontmatter metadata 아래 cost_class 선언' "가이드 SKILL.md 주석"
assert_contains "$TREE6" '├── dependencies.md' "트리에 dependencies.md"
assert_contains "$TREE6" '├── references/' "트리에 references/"
assert_contains "$TREE6" '├── switches.md' "트리에 switches.md"
assert_not_contains "$TREE6" 'DEVBREW_<PLUGIN>_DISABLE=1 opt-out' "트리 hooks 주석에 통째 끄기 변수 opt-out 이 없다"
assert_contains "$TREE6" '진입 사전 검사 스크립트(entry_preflight.py' "가이드 트리: scripts 주석"
assert_contains "$TREE6" '## 진입 단계' "SKILL.md 주석이 진입 꼴을 가리킨다"
for gone in 'quality-gates:doc-recritic' 'Phase 1.5' 'command-development' '`/create-plugin`' 'hook에서 호출하는' '시작 버전 `0.1.0`' '이 플러그인의'; do
  assert_not_contains "$AUTH6" "$gone" "가이드에 「${gone}」 없음"
done
assert_contains "$AUTH6" '`spec-distill:doc-recritic`(문서 리뷰 엔진의 재비판, 공유 정본의 copy-of 사본)' "실재하는 예시 agent(양)"
assert_contains "$AUTH6" '`plugin-dev:create-plugin` 은' "create-plugin 완전명(양)"
assert_contains "$AUTH6" '`version` 을 적는 새 플러그인은 `0.1.0` 에서 시작한다.' "가이드 끝 줄: 새 플러그인은 0.1.0 에서 시작(양)"
# 가이드가 예시로 드는 이 리포의 agent · skill 이름은 실재한다
for p in plugins/spec-distill/agents/doc-recritic.md plugins/plugin-audit/agents/smoke-probe.md \
         plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md \
         plugins/plugin-audit/skills/plugin-audit/SKILL.md; do
  [ -f "$p" ] && ok "예시 이름 실재 — $p" || no "예시 이름이 없다 — $p"
done
RF="plugins/spec-distill/skills/intent-sync/SKILL.md"
assert_not_contains "$(cat "$RF")" '도구를 막을 수단이 없' "intent-sync 에 옛 믿음 문장이 없다"
assert_contains "$(cat "$RF")" '(does not — cannot 이 아닙니다. `allowed-tools` 는 제한이 아니고, 이 skill 은 도구를 빼는 키를 쓰지 않습니다.' "intent-sync 에 allowed-tools 는 제한이 아니라는 새 문장(양)"
CC="docs/git-workflow/commit-conventions.md"
assert_not_contains "$(cat "$CC")" 'release-please' "자동 릴리스 도구가 판을 올린다는 문장이 없다"
assert_contains "$(cat "$CC")" '이 레포는 자동 릴리스 도구를 쓰지 않는다 — 판은 [CLAUDE.md](../../CLAUDE.md) 의 판 올림 규칙대로' "커밋 규칙 문서가 CLAUDE.md 의 판 올림 규칙을 가리킨다(양)"
n_entry="$(find plugins/*/scripts -name entry_preflight.py -type l | grep -c .)"
case "$n_entry" in 3) w=세 ;; 4) w=네 ;; 5) w=다섯 ;; *) w="?" ;; esac
assert_contains "$(grep -F '`entry/`' shared/README.md)" "${w} 플러그인에 심볼릭 링크" "shared/README entry 수가 실제 링크 수(${n_entry})와 같다"
assert_eq "$(grep -rl --exclude-dir=tests 'copy-of: shared/python/devbrew-python.sh' plugins | grep -c .)" "1" "python 사본은 하나다(실측)"
assert_contains "$(grep -F '`python/`' shared/README.md)" '`project-init` 에 **물리 사본**으로 배포된다' "shared/README python 줄"
assert_contains "$(cat shared/README.md)" '플러그인이 심볼릭 링크로 싣는 파일의 내용은 설치할 때 설치본에 들어간다' "폴더와 링크 내용의 구분"
assert_contains "$(cat shared/README.md)" '판을 올리는지는 `CLAUDE.md` 의 판 올림 규칙을 따른다' "판 올림 안내"

# 에픽 머지 판정은 기계 상태의 PR 번호로 한다
p5="$(awk '/^### P5/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
U6='에픽의 머지됨은 지휘자가 PR 을 열 때 기계 상태에 적은 PR 번호로 판정한다 — 그 PR 이 기본 브랜치로 머지됐을 때만 머지됨이다. 번호가 없는 에픽만 브랜치 이름과 이력으로 알아보고, 그 추정의 틈(같은 이름의 옛 브랜치 · 늦게 들어온 문서)은 공시한다.'
assert_contains "$p5" "$U6" "P5 가 에픽 머지 판정 규칙을 쓴다"
assert_contains "$p5" '`plugins/spec-distill/scripts/roadmap_status.py`' "P5 코드 줄이 번호 판정 스크립트를 가리킨다"

# 철학 P13 · P17 · P21 절과 저술 가이드가 공식 플러그인 끄기와 끄기 변수 규칙을 말한다
p13="$(awk '/^### P13 —/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
p17="$(awk '/^### P17 —/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
p21="$(awk '/^### P21 —/{f=1;next} /^(## |### )/{f=0} f' "$PHIL")"
AC25_TREE="$p13
$p21
$(cat "$AUTHORING")"
for tok in 'per-plugin kill switch' 'hooks kill switch' '어떤 훅도 inspect해서 거부할 수 없고' 'DEVBREW_<PLUGIN>_DISABLE=1'; do
  assert_not_contains "$AC25_TREE" "$tok" "P13 · P21 · 가이드에 옛 구절 «${tok}» 가 없다"
done
assert_contains "$p13" '플러그인 끄기' "P13 절이 플러그인 끄기를 말한다(양)"
assert_contains "$p21" '끄기 변수는 보안 컨트롤' "P21 절이 끄기 변수는 보안 컨트롤이라 한다(양)"
assert_contains "$(cat "$AUTHORING")" '플러그인 끄기' "가이드가 플러그인 끄기를 말한다(양)"
assert_contains "$(cat "$AUTHORING")" '보안 컨트롤' "가이드가 보안 컨트롤을 말한다(양)"
assert_not_contains "$p17" 'DEVBREW_QUALITY_GATES_DISABLE=1' "P17 절에 은퇴한 전역 끄기 이름이 없다"
assert_contains "$p17" 'DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1' "P17 절에 남는 게시 끄기 이름은 있다(양)"

finish

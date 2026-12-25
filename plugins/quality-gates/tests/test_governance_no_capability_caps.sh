#!/usr/bin/env bash
# guards: CLAUDE.md docs/superpowers/roadmaps/HANDBOOK.md docs/plugin-authoring.md docs/git-workflow/commit-conventions.md shared/README.md plugins/**
# 규약 정렬: CLAUDE.md · HANDBOOK.md(원칙 줄) · plugin-authoring.md에 능력
# 상한(N≥5 하드 게이트 · 기본값 편향 · wall-clock budget)과 지출 승인 게이트가
# 없고, 저술 가이드가 agent model 규약 · 끄는 길 · 트리 주석을 지금 장치대로 말하는지 검증한다.
#
# 왜 이 락이 필요한가: 코드/프롬프트에서 능력 억제를 제거해도, 그 억제를 정당화하던
# "규약"(CLAUDE.md · HANDBOOK · 저술 가이드)이 남아 있으면 다음 저자가 같은 억제를 "규약을 따른 것"이라며
# 재도입한다 — 이 락은 규약 쪽을 잠근다.
#
# 범위 밖 (기록이므로 무변경): CHANGELOG · docs/handoff/** · docs/superpowers/**(CLAUDE.md 가 가져오는 HANDBOOK 은 뺀다)
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT" || exit 1
. "$ROOT/shared/tests/assert.sh"

CLAUDE_MD="CLAUDE.md"
HANDBOOK="docs/superpowers/roadmaps/HANDBOOK.md"
AUTHORING="docs/plugin-authoring.md"
CC="docs/git-workflow/commit-conventions.md"

# plugins/ 에서 읽는 경로 — 아래 단언과 --emit-scanned 가 같은 함수를 쓴다.
cite_files()  { find plugins -name '*.md' -not -path '*/tests/*' -not -name 'CHANGELOG.md' 2>/dev/null; }
entry_links() { find plugins/*/scripts -name entry_preflight.py -type l; }
py_copies()   { grep -rl --exclude-dir=tests 'copy-of: shared/python/devbrew-python.sh' plugins; }

if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' "$CLAUDE_MD" "$HANDBOOK" "$AUTHORING" "$CC" shared/README.md
  cite_files; entry_links; py_copies
  exit 0
fi

# 규약 문서는 CLAUDE.md · CLAUDE.md 가 가져오는 HANDBOOK · 저술 가이드 셋이다 — 하나라도 못 읽으면 아래 부재 판정은 뜻이 없다.
GOV_DOCS=()
for f in "$CLAUDE_MD" "$HANDBOOK" "$AUTHORING"; do [[ -f "$f" ]] && GOV_DOCS+=("$f"); done
if [[ "${#GOV_DOCS[@]}" -eq 3 ]]; then
  ok "코퍼스: 규약 문서 ${#GOV_DOCS[@]}개"
else
  no "코퍼스 도출 실패 — 규약 문서를 ${#GOV_DOCS[@]}개만 찾았다 (아래 판정 무의미)"
fi

# **인용부까지 본다**: 규칙을 정의 지점(규약 문서)에서 지워도
# `plugins/` 의 인용부가 그 규칙을 현존 백스톱으로 계속 인용하면 삭제 전보다 나쁘다
# (삭제 전엔 최소한 참이었다). 규칙의 제거는 정의부만 봐서는 인증할 수 없다.
# CHANGELOG·tests·fixtures는 이력/코퍼스이므로 제외한다(과거 기록은 고쳐 쓰지 않는다).
CITE_FILES=()
while IFS= read -r f; do [[ -n "$f" ]] && CITE_FILES+=("$f"); done < <(cite_files)
if [[ "${#CITE_FILES[@]}" -ge 20 ]]; then
  ok "인용부 코퍼스 실재: plugins/ 산문 ${#CITE_FILES[@]}개 파일"
else
  no "인용부 코퍼스가 ${#CITE_FILES[@]}개뿐 — 경로가 깨졌다 (아래 인용 판정 무의미)"
fi

# --- 숫자 임계 · 기본값 편향 · wall-clock 부재, cost_class 는 규모 공시 ---
# N-접두 형태("N ≥ 5"/"N≥5")만 찾으면 접두 없는 bare "≥5" 를 놓친다 — ≥/>= 뒤에 5가
# 바로 오는 형태를 접두 유무와 무관하게 잡는다("N ≥ 5"·"N≥5"·bare "≥5"·"≥ 5"·">=5"·">= 5").
# 오탐 점검: 끄기 변수 placeholder `…>=1`(5가 아니라 1), 비교 연산자 없이 숫자만 나오는 글.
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

# wall-clock은 규약 문서 전체에서 본다 — CLAUDE.md만 보면 저술 가이드에 같은 요구를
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

# 지출 승인 게이트를 요구하던 옛 구절이 CLAUDE.md 와 거기서 가져오는 HANDBOOK 에 돌아오지 않는다.
for gone in '지출 전 명시적 `AskUserQuestion` 승인 게이트를 invoke해야 함' '이름 붙인 예외' 'worst-case 가 high 인 `variable`'; do
  assert_not_contains "$(cat "$CLAUDE_MD")" "$gone" "CLAUDE.md 에 「${gone}」 없음"
  assert_not_contains "$(cat "$HANDBOOK")" "$gone" "HANDBOOK 에 「${gone}」 없음"
done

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
  # 판정 agent 규칙(등급 · 바닥) — 옛 «인자를 넘기지 않는다» 는 없고 새 규칙은 있다.
  # 문단 본문에만 있는 문장으로 잰다(머리말이 만족시키지 못하게).
  AUTH_FLAT="$(tr '\n' ' ' < "$AUTHORING" | tr -s ' ')"
  assert_not_contains "$AUTH_FLAT" '게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다' "authoring: 옛 «판정이면 인자 없음» 문장 없음"
  assert_not_contains "$AUTH_FLAT" 'dispatch 펜스에도 `model:` 인자가 없다' "authoring: 옛 doc-recritic «dispatch 인자 부재» 문장 없음"
  assert_contains "$AUTH_FLAT" '판정에 들어가는 agent 도 모델이 diff 크기 · 위험에 맞춰 등급을 고르되 센 등급 아래로는 고르지 않는다' "authoring: 판정 agent 는 센 등급 아래로 고르지 않는다"
  assert_contains "$AUTH_FLAT" '사용자 설정 파일을 agent 가 고쳐 바닥을 낮출 수 있다는 위험은 받아들인다' "authoring: 설정 파일 위험을 받아들인다고 적는다"
  assert_contains "$AUTH_FLAT" '리뷰어 모델 알림 줄' "authoring: 옮긴 등급을 알림 줄에 보인다"
fi
# --- spec-distill README 가 설계문서 쪽 사실(기계 게이트가 아니다)을 쓴다 ---
FACT='승인을 막는 지적으로 낸다 — 기계 게이트는 아니다'
assert_contains "$(cat plugins/spec-distill/README.md)" "$FACT" "spec-distill README 가 같은 사실을 말한다"
assert_not_contains "$(cat plugins/spec-distill/README.md)" '필수 섹션 게이트 구현은 0' "README 옛 구 없음"

# --- skill 로드는 기본 경로, 가이드의 qg 폴더 ---
assert_not_contains "$(cat "$CLAUDE_MD")" 'skill을 먼저 로드' "CLAUDE.md 강제 구 없음"
assert_not_contains "$(cat "$HANDBOOK")" 'skill을 먼저 로드' "HANDBOOK 강제 구 없음"
if [ ! -f "$AUTHORING" ]; then
  no "docs/plugin-authoring.md 부재 — 가이드 문장 검사를 판정할 수 없다 (fail-closed)"
else
AUTH="$(cat "$AUTHORING")"
AUTH_STEP="$(grep -F '**단계별 문법 레퍼런스**' "$AUTHORING")"
assert_contains "$AUTH_STEP" '기본은 해당 단계에 들어갈 때 그 단계의 skill 을 로드' "가이드 기본 경로: 단계에 들어갈 때 그 단계의 skill 을 로드"
assert_contains "$AUTH_STEP" '다른 순서가 맞으면 이유를 적는다' "가이드 기본 경로: 다른 순서는 이유를 적는다(같은 문단)"
for gone in '해당 단계에 진입할 때만 로드' '선행 일괄 로드는 progressive disclosure 위반' '이 단계에서 필요한 유일한 것'; do
  assert_not_contains "$AUTH" "$gone" "가이드에 「${gone}」 없음"
done
assert_contains "$AUTH" '`agents/`, `hooks/`, `references/`, `scripts/`, `skills/`를 shipping' "가이드의 qg 폴더 목록이 지금 폴더다"
assert_not_contains "$AUTH" 'writer + reviewer + hook 파이프라인' "qg 를 hook 이 든 리뷰 파이프라인으로 말하던 옛 구가 없다"
fi

assert_not_contains "$(cat "$CLAUDE_MD")" '모든 훅에 kill switch' "옛 kill switch 글머리가 없다"
assert_not_contains "$(cat "$HANDBOOK")" '모든 훅에 kill switch' "HANDBOOK 에도 옛 kill switch 글머리가 없다"

# 원칙은 HANDBOOK 의 줄이고, CLAUDE.md 의 가져오는 줄로 세션에 닿는다. 코드 펜스 안의 `@` 줄은 펼쳐지지 않으므로 세지 않는다.
assert_eq "$(awk '/^```/{f=!f; next} !f' "$CLAUDE_MD" | grep -cxF "@$HANDBOOK")" "1" "CLAUDE.md 가 HANDBOOK 을 가져온다"
assert_eq "$(grep -cE '^- \[장치\] .* · 출처: ([^·]* )?#444( |$)' "$HANDBOOK")" "1" "원칙: #444 에서 온 [장치] 규칙 줄이 하나 있다"
assert_contains "$(cat "$HANDBOOK")" 'skill 은 도중에 압축돼도 끝까지 간다' "원칙: skill 은 압축돼도 끝까지 간다"
assert_contains "$(grep -F 'skill 은 도중에 압축돼도 끝까지 간다' "$HANDBOOK")" '(docs/plugin-authoring.md)' "그 원칙 줄이 가이드를 가리킨다"
assert_contains "$(cat "$AUTHORING")" '## skill 의 크기와 압축' "원칙이 가리키는 절이 가이드에 있다"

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
for p in plugins/spec-distill/agents/doc-recritic.md \
         plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md; do
  [ -f "$p" ] && ok "예시 이름 실재 — $p" || no "예시 이름이 없다 — $p"
done
RF="plugins/spec-distill/skills/intent-sync/SKILL.md"
assert_not_contains "$(cat "$RF")" '도구를 막을 수단이 없' "intent-sync 에 옛 믿음 문장이 없다"
assert_contains "$(cat "$RF")" '(does not — cannot 이 아닙니다. `allowed-tools` 는 제한이 아니고, 이 skill 은 도구를 빼는 키를 쓰지 않습니다.' "intent-sync 에 allowed-tools 는 제한이 아니라는 새 문장(양)"
assert_not_contains "$(cat "$CC")" 'release-please' "자동 릴리스 도구가 판을 올린다는 문장이 없다"
assert_contains "$(cat "$CC")" '이 레포는 자동 릴리스 도구를 쓰지 않는다 — 판은 [CLAUDE.md](../../CLAUDE.md) 의 판 올림 규칙대로' "커밋 규칙 문서가 CLAUDE.md 의 판 올림 규칙을 가리킨다(양)"
n_entry="$(entry_links | grep -c .)"
case "$n_entry" in 3) w=세 ;; 4) w=네 ;; 5) w=다섯 ;; *) w="?" ;; esac
assert_contains "$(grep -F '`entry/`' shared/README.md)" "${w} 플러그인에 심볼릭 링크" "shared/README entry 수가 실제 링크 수(${n_entry})와 같다"
assert_eq "$(py_copies | grep -c .)" "3" "python 사본은 셋이다(실측)"
assert_contains "$(grep -F '`python/`' shared/README.md)" '세 플러그인에 **물리 사본**으로 배포된다' "shared/README python 줄"
assert_contains "$(cat shared/README.md)" '플러그인이 심볼릭 링크로 싣는 파일의 내용은 설치할 때 설치본에 들어간다' "폴더와 링크 내용의 구분"
assert_contains "$(cat shared/README.md)" '판을 올리는지는 `CLAUDE.md` 의 판 올림 규칙을 따른다' "판 올림 안내"
# 두 문서가 가리키는 판 올림 규칙이 CLAUDE.md 에 실재한다
BUMP_C="$(grep -F -- '- 판 올림:' "$CLAUDE_MD")"
assert_contains "$BUMP_C" '설치본이 바뀌는 PR 마다 한 번 판을 올린다' "CLAUDE.md 판 올림 규칙: PR 마다 한 번"
assert_contains "$BUMP_C" '`plugins/<X>/tests/` · `CHANGELOG.md` · `README.md` 제외' "CLAUDE.md 판 올림 규칙: 설치본에 안 실리는 자리는 제외"
assert_contains "$BUMP_C" 'X 가 심볼릭 링크로 싣는 `shared/` 파일' "CLAUDE.md 판 올림 규칙: 링크로 싣는 shared 파일"
assert_contains "$BUMP_C" '`## [Unreleased]` 에만 적는다' "CLAUDE.md 판 올림 규칙: 브랜치는 Unreleased 에만"
assert_contains "$BUMP_C" 'tools/release/merge_pr.py' "CLAUDE.md 판 올림 규칙: 머지 명령을 가리킨다"

# 저술 가이드가 공식 플러그인 끄기와 끄기 변수 규칙을 말한다
for tok in 'per-plugin kill switch' 'hooks kill switch' '어떤 훅도 inspect해서 거부할 수 없고' 'DEVBREW_<PLUGIN>_DISABLE=1'; do
  assert_not_contains "$(cat "$AUTHORING")" "$tok" "가이드에 옛 구절 «${tok}» 가 없다"
done
assert_contains "$(cat "$AUTHORING")" '플러그인 끄기' "가이드가 플러그인 끄기를 말한다(양)"
assert_contains "$(cat "$AUTHORING")" '보안 컨트롤' "가이드가 보안 컨트롤을 말한다(양)"

finish

#!/usr/bin/env bash
# 진입 skill epic-conductor(AC15 · AC44)와 통합 리뷰어 agent(결정 D)의 정적 락.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_epic_conductor_skill.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SK="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
AG="$ROOT/plugins/spec-distill/agents/integration-reviewer.md"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
[ -f "$SK" ] && ok "SKILL.md 가 있다" || { no "SKILL.md 가 없다"; finish; exit $?; }
[ -f "$AG" ] && ok "integration-reviewer.md 가 있다" || no "integration-reviewer.md 가 없다"
HEAD="$(python3 "$ROOT/shared/entry/check_invocation_surface.py" --print-head spec-distill epic-conductor)"
while IFS= read -r line; do
  [ -z "$line" ] && continue
  grep -qxF -- "$line" "$SK" && ok "머리 줄: $line" || no "머리 줄이 없다: $line"
done <<< "$HEAD"
fm() { awk 'NR==1&&$0=="---"{f=1;next} f&&$0=="---"{exit} f' "$1"; }
assert_eq "$(fm "$SK" | grep -A1 -xF 'metadata:' | grep -cxF '  cost_class: high')" "1" "cost_class: high (metadata 아래)"
assert_eq "$(fm "$SK" | grep -c '^cost_class:')" "0" "맨 위 cost_class 줄이 없다"
assert_eq "$(fm "$SK" | grep -c '^name: epic-conductor$')" "1" "name 이 디렉토리 이름과 같다"
BODY="$(cat "$SK")"
sec() { awk -v h="$1" '$0==h{f=1;next} f&&/^##/{exit} f' "$SK"; }
# Ruling: 옛 문장 그대로 — 「로드맵의 레포」 을 다른 테스트가 물지 않는다
for lit in 'conductor_ledger.py" roadmaps' '여럿이면 `AskUserQuestion`' '앞의 `@` 하나는 뗀다' \
           'cd "<root>" && git worktree list --porcelain' '그 경로를 품는 worktree(가장 깊은 것)' \
           '로드맵의 레포 상대경로는 어느 worktree 에서나 같다' '어느 worktree 안에도 없다'; do
  assert_contains "$(sec '### 2. 로드맵 정하기')" "$lit" "로드맵 정하기: $lit"
done
assert_not_contains "$(sec '### 2. 로드맵 정하기')" '절대경로면 `root=` 기준 상대경로로' "로드맵 정하기: root= 하나만 기준으로 삼던 옛 문장이 없다(다른 worktree 의 절대경로를 놓친다)"
assert_contains "$(sec '### 2. 로드맵 정하기')" '둘째 칸이 `검사 불가 — <사유>` 인 줄은 셀 수 없었던 로드맵이니 그 사유를 함께 보인다' "로드맵 정하기: ledger roadmaps 줄의 검사 불가 칸을 읽는 법"
assert_not_contains "$(sec '### 2. 로드맵 정하기')" '줄마다 `<경로><탭><끝나지 않은 에픽 수>` 다. 하나면' "로드맵 정하기: 검사 불가 칸 없이 하나면으로 잇던 옛 문장이 없다"
S3="$(sec '### 3. 맞추기 명령')"
for lit in 'conductor_sync.py" --roadmap "<로드맵>"' '세션 번호는 스스로 읽는다' '읽기 전용' '`--takeover`' '「읽기만」 을 권한다' '넘겨받기 — 그 세션은 쓰기를 멈춘다' \
           '`AskUserQuestion`' '옛 판이 쓴 PR 캐시 줄' '「옛 PR 캐시 다시 채우기」' '그 밖 모두' '기본 브랜치 확인 실패' '표지를 풀고'; do
  assert_contains "$S3" "$lit" "맞추기 명령 절: $lit"
done
for lit in 'conductor_ledger.py" claim' 'conductor_ledger.py" takeover' 'state_path.py" session-id' 'control_plane.py" show "<로드맵>"' 'claim_rc' 'default_rc' 'repo_defaults.py'; do
  assert_not_contains "$S3" "$lit" "맞추기 명령 절: 옛 펜스 흔적이 없다 — $lit"
done
APP="$(sec '### 4. 규모 공시')"
# Ruling: 옛 문장 그대로 — 「spec 리뷰는 라운드마다」 · 「구현 안」 을 다른 테스트가 물지 않는다
for lit in '`규모 —` 줄' '남은 에픽' 'agent 약' '라운드마다 부르는 리뷰어 agent' 'qg 담당자' \
           'spec 리뷰는 라운드마다 리뷰어 agent 둘 이상, 엔진의 재리뷰 상한까지(사용자가 더 열 수 있다)' \
           '구현 안 agent 수는 task 수에 따라 — 상한 없음' \
           '지출 승인을 묻지 않는다'; do
  assert_contains "$APP" "$lit" "규모 공시: $lit"
done
# 규모 줄의 꼴 낱말은 명령(conductor_sync.py)이 짓는다 — SKILL 이 적은 꼴이 명령의 것과 같다
# Ruling: 옛 문장 그대로 — 「spec 리뷰는 라운드마다」 · 「구현 안」 을 다른 테스트가 물지 않는다
for lit in '남은 에픽' 'agent 약' \
           'spec 리뷰는 라운드마다 리뷰어 agent 둘 이상, 엔진의 재리뷰 상한까지(사용자가 더 열 수 있다)' \
           '구현 안 agent 수는 task 수에 따라 — 상한 없음'; do
  assert_contains "$(cat "$ROOT/plugins/spec-distill/scripts/conductor_sync.py")" "$lit" "규모 줄(스크립트): $lit"
done
for lit in 'conductor_ledger.py" approval' 'conductor_ledger.py" approve' '`AskUserQuestion`' 'conductor_ledger.py" release' \
           '승인 전에는 agent 를 보내지 않는다' '이름 붙인 예외'; do
  assert_not_contains "$APP" "$lit" "규모 공시: 지출 승인 흔적이 없다 — $lit"
done
# 규모 공시 순서: 규모 줄을 만들고 → 보이고 5 로 간다
order="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
ks = ["`규모 —` 줄", "규모 줄을 보이고 5 로 간다"]
ix = [t.find(k) for k in ks]
print("yes" if min(ix) >= 0 and ix == sorted(ix) else "no")' "$APP")"
assert_eq "$order" "yes" "규모 공시: 명령이 낸 규모 줄을 그대로 보이고 5 로 간다 순서"
assert_contains "$BODY" 'Read ${CLAUDE_PLUGIN_ROOT}/references/conducting.md' "conducting.md 를 읽는다"
# [plan-mandated] AC1 — 지휘 순환 절이 처음에 읽는 것은 차례 하나
S5="$(sec '### 5. 지휘 순환')"
assert_eq "$(printf '%s\n' "$S5" | grep -c '^Read ')" "1" "AC1: 지휘 순환 절의 Read 줄이 정확히 하나다"
assert_eq "$(printf '%s\n' "$S5" | grep '^Read ')" 'Read ${CLAUDE_PLUGIN_ROOT}/references/conducting.md' "AC1: 그 Read 줄이 차례(conducting.md)다"
assert_not_contains "$BODY" 'Read ${CLAUDE_PLUGIN_ROOT}/references/conductor-dispatch.md' "AC1: SKILL 에 conductor-dispatch.md 를 읽으라는 줄이 없다"
assert_not_contains "$BODY" 'Read ${CLAUDE_PLUGIN_ROOT}/references/conductor-state-branch.md' "AC1: SKILL 에 conductor-state-branch.md 를 읽으라는 줄이 없다"
assert_contains "$S5" '차례의 걸음 표대로 돈다 — 걸음에 들어설 때 그 걸음의 지시서를 읽는다' "AC1: 걸음에 들어설 때 지시서를 읽는다"  # Ruling: 옛 문장 그대로 — 「차례의 걸음 표대로 돈다 — 걸음에」 을 다른 테스트가 물지 않는다
assert_contains "$S5" '차례와 지시서의 `<SD>`' "AC1: <SD> 는 차례와 지시서의 것"
assert_contains "$BODY" '지휘의 걸음은 차례(`${CLAUDE_PLUGIN_ROOT}/references/conducting.md`)와 그 걸음 지시서가 담는다' "AC1: 31행이 차례와 걸음 지시서를 가리킨다"  # Ruling: 옛 문장 그대로 — 「지휘의 걸음은」 을 다른 테스트가 물지 않는다
assert_not_contains "$BODY" '지휘의 걸음은 두 reference 가 담는다' "AC1: 옛 두 reference 문장이 없다"
# [plan-mandated] AC13 — 진입 단계의 정상 길 셸 호출: 1.5 하나 · 2 의 하나(둘 중 하나) · 맞추기 명령 하나
ENTRY_FENCES='import sys
t = sys.stdin.read()
a = t.index("## 진입 단계")
b = t.index("### 5. ")
parts = t[a:b].split("`" * 3)
fs = [parts[i] for i in range(1, len(parts), 2) if parts[i].startswith("bash")]
def n(k): return sum(1 for f in fs if k in f)
exc = sum(1 for f in fs if "pr-refresh" in f or "show --tasks" in f)
print("%d %d %d %d %d %d %d" % (len(fs), n("conductor_sync.py"), n("check_deps.py"), n("conductor_ledger.py\" claim") + n("conductor_ledger.py\" takeover"), n("state_path.py\" session-id"), n("control_plane.py\" show \"<로드맵>\""), exc))'
assert_eq "$(python3 -I -c "$ENTRY_FENCES" < "$SK")" "6 1 1 0 0 0 2" "AC13: 진입 bash 펜스 = 1.5 하나 · 2 의 둘(하나만 돈다) · 맞추기 명령 하나(정상 길 셋) + 갈래 둘(다시 채우기 · 읽기 전용 지도) — claim · 세션 id · 옛 show 가 없다"
mutated="$(python3 -I -c 'import sys
t = sys.stdin.read()
print(t.replace("### 4. ", "`" * 3 + "bash\npython3 \"$SD/scripts/state_path.py\" session-id\n" + "`" * 3 + "\n\n### 4. ", 1))' < "$SK")"
assert_eq "$(printf '%s\n' "$mutated" | python3 -I -c "$ENTRY_FENCES")" "7 1 1 0 1 0 2" "양성 대조: 진입에 세션 id 펜스가 생기면 AC13 락이 잡는다"
assert_contains "$BODY" '손 절차 파일은 지휘자를 부르지 않고 진행할 때의 것이다' "손 절차 파일은 이 skill 안에서 따르지 않는다고 적는다"
# 통합 리뷰어 dispatch 자리는 머지 준비 담당자 틀의 `## 통합 리뷰어` 절에 있다(설계 §4.4)
MP="$ROOT/plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
mpsec() { [ -f "$MP" ] && awk -v h="$1" '$0==h{f=1;next} f&&/^## /{exit} f' "$MP"; }
assert_contains "$(mpsec '## 통합 리뷰어')" 'subagent_type: "spec-distill:integration-reviewer"' "통합 리뷰어 dispatch 자리(머지 준비 틀의 ## 통합 리뷰어)"
assert_contains "$(sec '### 7. 옮김 대조')" 'subagent_type: "spec-distill:relay-checker"' "옮김 대조 dispatch 자리"
assert_not_contains "$(sec '### 6. 통합 리뷰어')" 'subagent_type: "spec-distill:integration-reviewer"' "### 6. 통합 리뷰어: dispatch 자리가 SKILL 본문에 없다(머지 준비 틀로 옮겼다)"
assert_contains "$(sec '### 6. 통합 리뷰어')" '`<SD>/skills/epic-conductor/references/merge-prep.md` 의 `## 통합 리뷰어` 절' "### 6. 통합 리뷰어: 머지 준비 틀의 절을 가리킨다(위 없음 단언의 양의 짝 — 절을 읽었다)"
for s in 'merge-prep.md ## 통합 리뷰어' '### 7. 옮김 대조'; do
  case "$s" in merge-prep.md*) t="$(mpsec '## 통합 리뷰어')" ;; *) t="$(sec "$s")" ;; esac
  # 모델 칸은 아래 펜스가 등급 모듈로 정한다 — 해결자 값을 쓰던 옛 산문(get 명령 · 「세션 모델로 가며」)이 남지 않는다.
  # 양성 짝: 펜스의 두 칸 자리표와 설정을 읽지 못했을 때의 줄(펜스 꼴 전체는 shared/tests/test_model_tier_sites.sh 가 잰다).
  assert_not_contains "$t" 'repo_defaults.py get' "$s: 해결자 get 으로 모델 칸을 주는 옛 산문이 없다"
  assert_not_contains "$t" '세션 모델로 가며' "$s: 칸을 빼 세션 모델로 간다는 옛 산문이 없다"
  assert_contains "$t" 'model: "<tier_line 의 첫 낱말>",' "$s: model 칸은 등급 모듈의 첫 낱말"
  assert_contains "$t" '설정을 읽지 못했으면 두 칸을 뺀다' "$s: 설정을 읽지 못하면 두 칸을 뺀다"
done
# 두 펜스는 등급 모듈의 센 등급을 묻는다 — 머지 준비 틀은 지휘 reference 라 루트를 `<SD>` 자리표로 쓴다(fill 이 절대경로로 바꾼다).
# 지휘 skill · 지휘 문서에 옛 키 이름이 없다는 확인은 test_model_routing_docs.py 의 ReviewModelGone.test_absent_everywhere 가 한다.
assert_contains "$(sec '### 7. 옮김 대조')" 'tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong)"' "### 7. 옮김 대조: 펜스가 등급 모듈의 센 등급을 묻는다"
assert_contains "$(mpsec '## 통합 리뷰어')" 'tier_line="$(python3 "<SD>"/scripts/model_tier.py tier strong)"' "merge-prep.md ## 통합 리뷰어: 펜스가 등급 모듈의 센 등급을 묻는다"
assert_contains "$(mpsec '## 통합 리뷰어')" '그 줄을 결과 파일의 `## 리더가 할 것` 에 글자 그대로 옮겨 적는다' "merge-prep.md ## 통합 리뷰어: [모델 등급] 줄은 담당자가 결과 파일로 옮긴다(리더는 보내는 글을 읽지 않는다)"
assert_contains "$(mpsec '## 통합 리뷰어')" '사유 줄을 같은 줄 끝에' "merge-prep.md ## 통합 리뷰어: 읽지 못한 사유를 [모델 등급] 줄에 붙여 옮긴다"
RC="$ROOT/plugins/spec-distill/agents/relay-checker.md"
assert_eq "$(fm "$RC" | grep -E '^tools:' )" "tools: Read, Grep, Glob" "relay-checker tools 는 Read, Grep, Glob 뿐"
assert_eq "$(fm "$RC" | grep -cE '^(disallowedTools|allowed-tools|allowedTools):' || true)" "0" "relay-checker 에 거부 목록 · 오기 필드가 없다"
for lit in 'You are the relay checker' 'You are responsible for' 'You are NOT responsible for' '확인 못 함 — <이유>' '판정: 일치'; do
  assert_file_grep "$RC" "$lit" "relay-checker: $lit"
done
assert_eq "$(fm "$RC" | grep -c 'tag: relay_files$')" "1" "relay-checker 입력 칸 relay_files"
for lit in '「문장 권장이 라벨 꼬리로 옮겨짐」' '「지휘자가 만든 질문의 라벨에 (권장)」' '라벨이 아니라 문장으로 냈는데 띄운 질문의 라벨에 「(권장)」 꼬리가 붙었으면 어긋남이다' \
           '선택지(라벨이든 설명이든)에 「(권장)」 이 있으면 어긋남이다' 'skill 이 붙인 자리에만, 그 자리에 그대로 있는가' '지휘자 권장은 선택지 밖 의견 줄에만 쓴다' \
           '돌려줄 값이 글자 그대로 같은가' '하위에게 돌려보낸 글에 글자 그대로 있는가' \
           '꼬리를 뗀 라벨' '출처 없는 꼬리' '꼬리를 더해도 되는 두 경우' '둘 중 하나일 때만 일치' '꼬리는 일치이고'; do
  assert_not_contains "$(cat "$RC")" "$lit" "옮김 대조: 옛 문장 없음 — $lit"
done
for lit in '3. 라벨 — 라벨이 글자 그대로 같은가 — 원문이 라벨에 붙인 추천 표시도 라벨의 일부다. 빠졌거나 원문에 없던 표시가 붙었으면 어긋남이다.' \
           '4. 지휘자 의견이 선택지 설명 안으로 들어갔으면 어긋남이다(「지휘자 의견:」 은 선택지 밖 한 줄이다).' \
           '5. 사용자 답 — 하위에게 돌려보낸 글에 원문 라벨 글자 그대로 있는가.' \
           '지휘자 의견이 선택지 설명 안에 들어간 것만 어긋남이다.' \
           '표시 없이 원문에 없는 선택지가 띄운 질문에 있어도 어긋남이다(원문에 없는 표시가 라벨에 붙은 것은 3 대로 본다)' \
           'compares choices (count · order · labels verbatim, recommendation marks included)' \
           '2. 순서 — 같은 차례인가.' '1. 선택지 수 — skill 원문과 띄운 질문의 선택지 수가 같은가.' \
           '근거 없는 「지휘자가 만든 질문」 표시'; do
  assert_contains "$(cat "$RC")" "$lit" "옮김 대조(양): $lit"
done
# 볼 것 1 · 2 · 「지휘자가 만든 질문」 문단 · 설명 줄도 줄 전체로 문다(부분 문자열은 끝 뒤에 덧붙인 부정을 통과시킨다).
for line in '1. 선택지 수 — skill 원문과 띄운 질문의 선택지 수가 같은가.' \
            '2. 순서 — 같은 차례인가.' \
            'relay 파일에 「지휘자가 만든 질문」 으로 표시된 질문은 그 항목의 하위 원문에 질문도 선택지도 정말 없는지(보고만 있는지) 먼저 원문에서 확인하고, 확인될 때만 1–4 를 「지휘자가 만든 질문 — 대조 대상 아님」 으로 적고 5 는 그대로 본다. 지휘자 의견이 선택지 설명 안에 들어간 것만 어긋남이다. 원문에 질문이나 선택지가 있는데 그 표시가 붙었으면 1–4 를 그대로 대조하고 판정을 어긋남으로 내며 「근거 없는 「지휘자가 만든 질문」 표시」 라고 적는다 — 표시 없이 원문에 없는 선택지가 띄운 질문에 있어도 어긋남이다(원문에 없는 표시가 라벨에 붙은 것은 3 대로 본다).' \
            '  compares choices (count · order · labels verbatim, recommendation marks included)' \
            '3. 라벨 — 라벨이 글자 그대로 같은가 — 원문이 라벨에 붙인 추천 표시도 라벨의 일부다. 빠졌거나 원문에 없던 표시가 붙었으면 어긋남이다.' \
            '4. 지휘자 의견이 선택지 설명 안으로 들어갔으면 어긋남이다(「지휘자 의견:」 은 선택지 밖 한 줄이다).' \
            '5. 사용자 답 — 하위에게 돌려보낸 글에 원문 라벨 글자 그대로 있는가.'; do
  grep -qxF -- "$line" "$RC" && ok "옮김 대조(줄 전체): $line" || no "옮김 대조 줄이 그대로가 아니다: $line"
done
assert_not_contains "$(cat "$RC")" '지휘자 것이라고 밝혀 두었는지' "AC9: 옛 문장 없음"
assert_not_contains "$BODY" '다른 세션을 열어' "다른 세션을 열라는 말이 없다"
# agent — 쓰기 도구 없음(Law 2) · 역할 문장 · 입력 칸
assert_eq "$(fm "$AG" | grep -E '^tools:' )" "tools: Read, Grep, Glob" "agent tools 는 Read, Grep, Glob 뿐"
assert_eq "$(fm "$AG" | grep -cE '^(disallowedTools|allowed-tools|allowedTools):' || true)" "0" "agent 에 거부 목록 · 오기 필드가 없다"
for lit in 'You are the integration reviewer' 'You are responsible for' 'You are NOT responsible for'; do
  assert_file_grep "$AG" "$lit" "agent 역할: $lit"
done
for t in review_request merged_copy pr_diff open_diffs handoffs; do
  assert_eq "$(fm "$AG" | grep -c "tag: $t$")" "1" "agent 입력 칸 $t"
done
# 3~4절 펜스: 세션 번호는 명령이 스스로 읽는다 — 이 절들의 펜스가 --session 을 넘기지 않는다
fence_check="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = open(sys.argv[1], encoding="utf-8").read()
a = t.index("### 3. ")
b = t.index("### 5. ")
parts = t[a:b].split("`" * 3)
n = 0
bad = 0
for i in range(1, len(parts), 2):
    f = parts[i]
    if "--session" in f:
        n += 1
        if "sid=\"$(" not in f or "CLAUDE_PLUGIN_ROOT" not in f:
            bad += 1
print("%d %d" % (n, bad))' "$SK")"
assert_eq "${fence_check#* }" "0" "3~4절: --session 을 쓰는 펜스가 같은 펜스에서 sid 와 루트 가드를 정한다"
assert_eq "${fence_check%% *}" "0" "3~4절: --session 을 넘기는 펜스가 없다(세션 번호는 명령이 스스로 읽는다)"
# 3~4절 산문(펜스 밖)에는 셸 변수 sid · SD 가 없고, sid 를 쓰는 펜스는 빈 값이면 멈춘다
fence_lint='import sys
t = sys.stdin.read()
a = t.index("### 3. ")
b = t.index("### 5. ")
parts = t[a:b].split("`" * 3)
prose = 0
nostop = 0
for i, f in enumerate(parts):
    if i % 2 == 0:
        prose += sum(1 for ln in f.split("\n") if "$sid" in ln or "$SD" in ln)
    elif "$sid" in f and "[ -n \"$sid\" ] ||" not in f and "if [ -n \"$sid\" ]" not in f:
        nostop += 1
print("%d %d" % (prose, nostop))'
lint="$(python3 -I -c "$fence_lint" < "$SK")"
assert_eq "$lint" "0 0" "3~4절: 산문에 셸 변수가 없고 sid 펜스는 빈 값이면 멈춘다"
mutated="$(python3 -I -c 'import sys
t = sys.stdin.read()
print(t.replace("### 5. ", "`--session \"$sid\"` 를 산문에서 돌린다\n\n### 5. ", 1))' < "$SK")"
bad_lint="$(printf '%s\n' "$mutated" | python3 -I -c "$fence_lint")"
assert_eq "${bad_lint%% *}" "1" "양성 대조: 산문의 --session 줄을 락이 잡는다"
mutated="$(python3 -I -c 'import sys
t = sys.stdin.read()
print(t.replace("### 5. ", "`" * 3 + "bash\npython3 x --session \"$sid\"\n" + "`" * 3 + "\n\n### 5. ", 1))' < "$SK")"
bad_fence="$(printf '%s\n' "$mutated" | python3 -I -c 'import sys
t = sys.stdin.read()
a = t.index("### 3. ")
b = t.index("### 5. ")
parts = t[a:b].split("`" * 3)
print(sum(1 for i in range(1, len(parts), 2) if "--session" in parts[i]))')"
assert_eq "$bad_fence" "1" "양성 대조: 3~4절에 --session 펜스가 생기면 락이 잡는다"
# 옛 PR 캐시 다시 채우기 — 3 + 옛 줄 문구면 멈추지 않고 reset → release → 맞추기 명령 다시.
# 문구는 conductor_state 가 실제로 내는 OldPrRows 메시지의 부분 문자열이어야 한다.
OLD_MSG="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
sys.path.insert(0, sys.argv[1])
import conductor_state as cs
try:
    cs.parse_machine("---\ntype: conductor-machine\nroadmap: r.md\n---\n\n## PR\n\n- feature/a · #3 · 열림 · 2026-10-17 10:00\n", "r.md")
except cs.OldPrRows as exc:
    print(exc)' "$ROOT/plugins/spec-distill/scripts")"
reset_branch_check='import re, sys
t, msg = sys.stdin.read(), sys.argv[1]
a = t.index("### 3. "); b = t.index("### 4. ")
s3 = t[a:b]
bad = []
bullet = next((l for l in s3.splitlines() if l.startswith("- `3` 이고 출력에")), "")
m = re.search(r"^- `3` 이고 출력에 `([^`]+)` 이 있으면 멈추지 않고 아래 「옛 PR 캐시 다시 채우기」 로 간다", bullet)
if not m:
    bad.append("3 이고 옛 줄 갈래가 없다")
elif not msg or m.group(1) not in msg:
    bad.append("갈래의 문구가 OldPrRows 메시지에 없다: %r" % m.group(1))
if "`--takeover` 를 붙여 돌린 출력에 그 문구가 있어도 같다" not in bullet:
    bad.append("takeover 출력 갈래가 없다")
parts = s3.split("`" * 3)
fence = next((parts[i] for i in range(1, len(parts), 2) if "pr-refresh" in parts[i]), "")
rs = "python3 \"$SD/scripts/conductor_ledger.py\" pr-refresh --roadmap \"<로드맵>\" --reset; reset_rc=$?"
rel = "if [ \"$reset_rc\" = 0 ]; then cd \"<root>\" && python3 \"$SD/scripts/conductor_ledger.py\" release --roadmap \"<로드맵>\"; fi"
ix = [fence.find(rs), fence.find(rel)]
if min(ix) < 0 or ix != sorted(ix):
    bad.append("다시 채우기 펜스가 reset → (0 이면) release 순서가 아니다: %r" % ix)
if "--session" in fence or "session-id" in fence:
    bad.append("다시 채우기 펜스가 세션 번호를 넘긴다")
tail = parts[parts.index(fence) + 1] if fence in parts else ""
for lit in ("- `reset_rc=` 가 0 이 아니면 그 사유", "멈춘다", "- `reset_rc=` 가 0 이면 위 맞추기 명령을 처음부터 다시 돈다", "위 5 와 같이 한다",
            "- 다시 돈 출력에도 `옛 판이 쓴 PR 캐시 줄` 이 있으면 다시 채우기로 다시 오지 않는다 — 그 출력을 그대로 보이고 멈춘다."):   # 고리에 끝이 있다
    if lit not in tail:
        bad.append("펜스 뒤 처리 줄이 없다: %s" % lit)
print(" | ".join(bad) or "ok")'
assert_contains "$OLD_MSG" "--reset" "OldPrRows 메시지를 실제로 얻었다(--reset 명령을 담는다)"
assert_eq "$(python3 -I -c "$reset_branch_check" "$OLD_MSG" < "$SK")" "ok" "3절: 3 + 옛 PR 캐시 줄 → reset → release → 맞추기 명령 다시 갈래"
for mut in '- `3` 이고 출력에|- `3` 이면 출력에' '`옛 판이 쓴 PR 캐시 줄` 이 있으면 멈추지 않고|`옛 판 PR 줄` 이 있으면 멈추지 않고' \
           'release --roadmap "<로드맵>"; fi|true; fi' '- `reset_rc=` 가 0 이 아니면|- reset 이 실패하면' \
           '(`--takeover` 를 붙여 돌린 출력에 그 문구가 있어도 같다)|' \
           '- 다시 돈 출력에도 `옛 판이 쓴 PR 캐시 줄` 이 있으면 다시 채우기로 다시 오지 않는다|- 다시 돈 출력에도 `옛 판이 쓴 PR 캐시 줄` 이 있으면 다시 채우기로 간다' ; do
  from="${mut%%|*}"; to="${mut#*|}"
  applied="$(grep -cF -- "$from" "$SK")"
  got="$(python3 -I -c 'import sys
t = sys.stdin.read()
print(t.replace(sys.argv[1], sys.argv[2], 1))' "$from" "$to" < "$SK" | python3 -I -c "$reset_branch_check" "$OLD_MSG")"
  [ "$applied" = "1" ] && [ -n "$got" ] && [ "$got" != "ok" ] && ok "양성 대조: 「${from}」 를 바꾸면 갈래 락이 잡는다" || no "양성 대조: 「${from}」 를 바꿔도 갈래 락이 통과한다"
done
assert_not_contains "$S3" '옛 시작 승인' "3절: 옛 시작 승인 언급이 없다"
# 5 는 두 뜻이다 — 멈춤 줄의 구간으로 가른다 · 읽기 전용 길은 지도 펜스를 돈다 · 새 세션을 열라고 하지 않는다
for lit in '`멈춤 — 표지:`' '`멈춤 — 기본 브랜치:`' 'control_plane.py" show --tasks "<로드맵>"' '새 세션을 열라고 하지 않는다' '`8 × 남은 에픽 수`'; do
  assert_contains "$(sec '### 3. 맞추기 명령')$(sec '### 4. 규모 공시')" "$lit" "맞추기 명령 절: $lit"
done
MAPFENCE="$(printf '%s\n' "$S3" | awk '/^```bash/{f=1;n++;next} /^```/{f=0} f&&/show --tasks/{print}')"
assert_eq "$(printf '%s\n' "$MAPFENCE" | grep -c .)" "1" "3절: 읽기 전용 지도 펜스가 하나다"
assert_not_contains "$MAPFENCE" 'conductor_ledger.py' "3절: 지도 펜스는 기계 상태를 쓰지 않는다(읽기 전용)"
assert_contains "$(sec '### 5. 지휘 순환')" '걸음 1 의 맞추기 명령은 진입 3 에서 돌았다' "5절: 진입의 맞추기가 걸음 1 의 맞추기다(다시 돌리지 않는다)"
assert_not_contains "$(cd_all)" '옛 시작 승인이 지워진다' "conducting: 옛 시작 승인 괄호가 없다"
assert_contains "$(cd_all)" '다시 채운 뒤 `ledger release` → `ledger claim` 으로 표지를 다시 잡는다' "conducting 걸음 1: 다시 채운 뒤 표지를 풀었다 다시 잡는다"  # Ruling: 옛 문장 그대로 — 「으로 표지를 다시 잡는다」 을 다른 테스트가 물지 않는다
assert_contains "$(cat "$AG")" '내는 형식은 아래 `## 내는 것`' "agent: 출력 형식은 내는 것 절"
CM="$ROOT/CLAUDE.md"
assert_eq "$(grep -c '이름 붙인 예외' "$CM")" "0" "CLAUDE.md: 이름 붙인 예외가 없다 — 물을 게이트가 없어 예외가 할 일이 없다"
# 검색의 양의 짝 — 글롭이 epic-conductor 를 포함한 skill 파일을 집었고, grep 이 「찾지 못함」(rc 1)으로 끝났다(오류 rc 2 는 「없음」 이 아니다).
SKILL_FILES=("$ROOT"/plugins/*/skills/*/SKILL.md)
n_sk=0; in_sk=0
for f in "${SKILL_FILES[@]}"; do [ -f "$f" ] && n_sk=$((n_sk+1)); [ "$f" = "$SK" ] && in_sk=1; done
[ "$in_sk" = 1 ] && [ "$n_sk" -ge 2 ] && ok "예외 검색(양의 짝): 글롭이 epic-conductor 를 포함한 skill 파일 ${n_sk}개를 집었다" \
  || no "예외 검색(양의 짝): 글롭이 집은 skill 파일 ${n_sk}개 · epic-conductor 포함 ${in_sk}"
grc=0; others="$(grep -l '이름 붙인 예외' "${SKILL_FILES[@]}")" || grc=$?
assert_eq "$grc" "1" "예외 검색: grep 이 찾지 못함(rc 1)으로 끝났다 — 오류(rc 2)가 아니다"
assert_eq "$others" "" "예외를 주장하는 skill 이 없다(epic-conductor 포함)"
# 보이기: 지휘자 질문과 brainstorming 대화의 모양을 나눈다 · 에픽 이름은 질문 문장 앞머리
SHOW="$(awk '$0=="## 보이기"{f=1;next} f&&/^## /{exit} f' "$SK")"
# Ruling: 옛 문장 그대로 — 「을 따른다」 · 「첫 줄 상태」 · 「따로 된 메시지로 보인다」 을 다른 테스트가 물지 않는다
for lit in '질문 문장 앞머리에 에픽 이름을 쓴다' 'brainstorming 대화는 brainstorming 이 정한 메시지 모양(첫 메시지 · 열린 문장 질문 하나 · 되비춤)을 따른다' \
           '위 규칙의 순서(첫 줄 상태 · 끝 할 일)를 붙이지 않고 낱말 규칙만 지키며' '그 메시지에 얹지 않고 따로 된 메시지로 보인다' '「계획 담당자」 · 「구현 담당자」'; do
  assert_contains "$SHOW" "$lit" "보이기: $lit"
done
assert_contains "$SHOW" '같은 턴에 원천(하니스 agent 목록 · 상태 계산 · 실행 원장)을 다시 조회하고 「HH:MM 기준」 을 붙인다' "보이기: 진행 상황은 원천에서 다시 세고 기준 시각을 붙인다"  # Ruling: 옛 문장 그대로 — 「같은 턴에 원천(하니스 agent 목록」 을 다른 테스트가 물지 않는다
assert_not_contains "$SHOW" '질문마다 첫 줄에 에픽 이름' "보이기: 에픽 이름을 따로 된 첫 줄로 쓰던 옛 문장이 없다(양성 짝: 질문 문장 앞머리)"
SKILL="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
assert_contains "$(sed -n '1,8p' "$SKILL")" '따로 띄운 담당자 세션(herdr-core 가 없으면 하위 agent)' "설명: 계획 · 구현은 담당자 세션으로"  # Ruling: 옛 문장 그대로 — 「따로 띄운」 을 다른 테스트가 물지 않는다
assert_not_contains "$(sed -n '1,8p' "$SKILL")" '계획 · 구현 · 머지 전 확인은 하위 agent 와 스크립트로' "설명: 옛 줄 없음"
assert_contains "$SHOW" 'hc 로 띄운 담당자 세션이 있으면 `hc ls` 의 내 자식도 원천으로 함께 센다' "보이기: 세션 담당자의 원천"
assert_contains "$(sec '### 2. 로드맵 정하기')" '토큰이 둘 이상이면 셸에 넘기지 않고' "로드맵 정하기: 두 토큰 이상(공백 든 경로)의 인자를 거부한다"
finish

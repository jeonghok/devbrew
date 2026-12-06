#!/usr/bin/env bash
# V7 — stale-term 회귀 락. rename 완결을 **production artifacts**에서 확인한다.
# (a) breadth-keeper → coverage-mapper 재명명이 production에 완결(잔존 0).
# (b) interview_round는 활성 코드서 제거, 잔존은 context-build의 migration 참조 파일
#     (skills/context-build/references/state-migration.md, Task 11b 로 SKILL.md 밖으로
#     분리)에만.
# (c) v0.23.0 권위 문법 6개 리터럴이 production에서 제거됐다(AC13). README.md도 스코프 안 —
#     제외했던 근거("Principles Instantiated가 무엇이 왜 사라졌는지 설명하려면 옛 용어를
#     인용해야 한다")는 검증 가능한 예측이었고 실패했다: v0.23.0 README는 이 6개 리터럴을
#     grep -cF로 **0건** 인용한다. CHANGELOG.md는 실제로 4건 인용하므로(released 기록) 그
#     제외만 유효하다.
# 스코프: $SD 아래 전체 production 파일 — 확장자 whitelist 없이 sweep(SKILL.md/README.md/agents/
#         templates/scripts/plugin.json 뿐 아니라 scripts/codex-killswitch.conf 같은 .conf/.yaml/
#         확장자없는 production 파일도 포함). 확장자 whitelist는 header 주장(scripts/ 커버)보다
#         좁아지는 grep-lock header-satisfiable 함정이라 폐기했다.
#         리포 루트의 docs/는 $SD 밖이라 자동으로 스코프 밖 — 중복 필터를 두지 않는다.
# 제외: (1) CHANGELOG.md(released 기록 + 이 rename을 서술하는 [0.22.0] 엔트리 — Keep-a-Changelog 불변),
#       (2) tests/(락·stage test가 토큰을 *집행/assert*하는 층 — stale ref면 그 테스트가 자체 fail),
#       (3) .pytest_cache/·__pycache__/·.git/(캐시·바이너리, production 아님),
#       (4) .claude/ — 플러그인 디렉토리 아래 .claude/는 **툴링이 쓰는 세션 상태**이지 플러그인이
#           출하하는 artifact가 아니다(quality-gates 세션 파일 등, git-untracked). 아무도 작성하지
#           않은 일시 파일이 락을 빨갛게 만들 수 있으면 사람들이 락을 무시하도록 훈련된다.
#           패턴은 **$SD 기준으로 앵커**한다('*/.claude/*'는 앵커가 없어, 하니스 워크트리가
#           <repo>/.claude/worktrees/<name>/ 아래 사는 순간 production 전량을 삼켰다 — 락이
#           워크트리에서 실행 불가였다). .claude-plugin/은 이름이 달라 여전히 제외되지 않는다.
#       테스트의 토큰 참조는 제거를 강제하는 enforcement 층이지 stale 참조가 아니다.
set -u -o pipefail
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
SKILL="$SD/skills/context-build/SKILL.md"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# grep은 세 결과를 구분한다: 0=매치(금지어 발견), 1=매치 없음(정상), >=2=grep 자체 실패
# (읽을 수 없는 파일·잘못된 인자 등). `|| true`로 상태를 삼키면 >=2가 1과 뭉뚱그려져
# **검사가 실행되지 않았는데 PASS**가 된다 — fail-closed가 존재 이유인 락에서 최악의 fail-open.
# 그래서 상태를 명시 포착하고(이 스크립트는 set -e를 쓰지 않으므로 안전) 호출자가 3-way로 분기한다.
# stderr를 2>/dev/null로 버리지 않고 캡처하는 이유: >=2일 때 원인 메시지가 유일한 단서다.
SCAN_OUT=""; SCAN_RC=0
scan() { SCAN_OUT="$(grep "$@" 2>&1)"; SCAN_RC=$?; }

# production artifact 파일 집합 — tests/·CHANGELOG.md·.claude/·cache/binary 제외,
# **확장자 whitelist 없이 전체**.
# (whitelist는 scripts/codex-killswitch.conf 같은 비-.md/.py production 파일을 놓쳐 lock이 자기 헤더 주장보다
#  좁아진다 — grep-lock header-satisfiable 함정. grep -I로 binary는 스킵.)
# .claude/ 제외는 V7a·V7b·V8이 **함께** 쓰는 이 find 한 곳에 둔다 — 한 검사에만 걸면
# 검사별 스코프가 갈려 헤더 주장이 다시 거짓이 된다.
prod_files=()
while IFS= read -r f; do prod_files+=("$f"); done < <(
  find "$SD" -type f \
    -not -path '*/tests/*' -not -name 'CHANGELOG.md' \
    -not -path "$SD/.claude/*" \
    -not -path '*/.pytest_cache/*' -not -path '*/__pycache__/*' -not -path '*/.git/*'
  # 해결자 묶음의 정본 자리 — scripts/ 에는 심볼릭 링크로 있어 위 `-type f` 가 건너뛴다.
  find "$REPO_ROOT/shared/settings" -type f -not -path '*/__pycache__/*'
)
# macOS bash 3.2: 빈 배열에 "${arr[@]}" 확장은 set -u 하에서 crash — 명시 guard(빈 집합=find 깨짐=FAIL).
if [[ ${#prod_files[@]} -eq 0 ]]; then
  no "V7: no production files found — find filter broken"
  echo; echo "Total: 1 | Pass: 0 | Fail: 1"; exit 1
fi

# V7a: breadth-keeper production 잔존 0
scan -InE 'breadth-keeper|breadth_keeper|Breadth-Keeper' "${prod_files[@]}"
if [[ $SCAN_RC -ge 2 ]]; then
  no "V7a: grep 자체 실패(exit=$SCAN_RC) — 검사가 실행되지 않았다:"; printf '%s\n' "$SCAN_OUT"
elif [[ $SCAN_RC -eq 0 ]]; then
  no "V7a: stale breadth-keeper in production:"; printf '%s\n' "$SCAN_OUT"
else
  ok "V7a: no breadth-keeper in production artifacts"
fi

# V12 (v0.57.0): 깊이 재설계가 제거한 어휘 — production 잔존 0 (SKILL·references·agents·templates·README).
# 번호는 V10 이 아니다 — 이 파일의 V10 은 이미 「삭제 대상 파일 부재」(v0.25.0/T5) 가 쓰고 있어
# 재사용하면 사람이 읽을 때 두 무관한 락이 같은 이름으로 헷갈린다. 다음 빈 번호(V12)를 쓴다.
scan -InE 'no_progress_streak|stall_episode|coverage_mapper_dispatched_episode|teach-lite|teach-heavy|teach-beat' "${prod_files[@]}"
if [[ $SCAN_RC -ge 2 ]]; then
  no "V12: grep 자체 실패(exit=$SCAN_RC):"; printf '%s\n' "$SCAN_OUT"
elif [[ $SCAN_RC -eq 0 ]]; then
  no "V12: v0.57.0 제거 어휘가 production 에 잔존:"; printf '%s\n' "$SCAN_OUT"
else
  ok "V12: v0.57.0 제거 어휘 production 잔존 0"
fi

# V14 (4.4.0): 조사 특화가 폐기한 리터럴 마커 — production 잔존 0.
# 번호는 V12 에 얹지 않는다 — 그 블록의 메시지가 「v0.57.0 제거 어휘」라고 말하므로 4.4.0 의
# 마커를 그 정규식에 넣으면 잔존이 잡힐 때 사람이 엉뚱한 릴리스를 본다. 이 파일의 머리 주석이
# 이미 그 규칙이다(「재사용하면 두 무관한 락이 같은 이름으로 헷갈린다」). V11 은 3.0.0 에서
# 대상과 함께 지웠고 번호를 재사용하지 않으므로 다음 빈 번호는 V14 다.
# 개념은 계약(`repo_claims[]`)으로 흡수됐고, 같은 행위의 audit §5 표기(`auto-confirmed:`)는
# **남는다** — 그래서 대괄호 쌍까지 포함해서 잰다. `auto-confirmed` 단독을 재면 정당한 표기가
# RED 가 된다(폐기된 것은 마커 리터럴이고 개념이 아니다).
scan -InE 'from-code\]\[auto-confirmed' "${prod_files[@]}"
if [[ $SCAN_RC -ge 2 ]]; then
  no "V14: grep 자체 실패(exit=$SCAN_RC):"; printf '%s\n' "$SCAN_OUT"
elif [[ $SCAN_RC -eq 0 ]]; then
  no "V14: 4.4.0 이 폐기한 리터럴 마커 [from-code][auto-confirmed] 가 production 에 잔존:"
  printf '%s\n' "$SCAN_OUT"
else
  ok "V14: 리터럴 마커 [from-code][auto-confirmed] production 잔존 0"
fi

# V7b-1: interview_round는 migration 섹션에만 (Task 11b: 그 섹션 전문이 SKILL.md 밖
# references/state-migration.md 로 옮겨갔다 — SKILL.md 자신은 이제 포인터만 갖고 조건절 산문에도
# 리터럴 `interview_round`를 쓰지 않으므로, 확인 대상이 「SKILL 안의 한 섹션」에서 「그 전용
# 파일 전체」로 바뀐다. SKILL.md 쪽 잔존은 0 이어야 한다 — 포인터가 조건을 산문으로만 서술한다).
MIG_REF="$SD/skills/context-build/references/state-migration.md"
skill_ir=$(grep -c interview_round "$SKILL" 2>/dev/null || true)
mig_ir=$(grep -c interview_round "$MIG_REF" 2>/dev/null || true)
{ [[ "$skill_ir" -eq 0 ]] && [[ "$mig_ir" -ge 1 ]]; } \
  && ok "V7b: interview_round confined to state-migration.md (mig=$mig_ir), 0 in SKILL.md itself" \
  || no "V7b: interview_round leaked (skill=$skill_ir mig=$mig_ir) — expected skill=0, mig>=1"

# V7b-2: interview_round production(SKILL·migration 참조 파일 제외) 잔존 0
# 파일별 루프라 grep 실패도 파일별로 모은다 — 한 파일이 안 읽히면 그 파일은 검사되지 않은 것이므로
# "매치 없음"으로 넘기지 않고 err 버킷에 쌓아 FAIL로 만든다.
ir=""; ir_err=""
for f in "${prod_files[@]}"; do
  [[ "$f" == "$SKILL" ]] && continue
  [[ "$f" == "$MIG_REF" ]] && continue
  scan -InH interview_round "$f"
  if [[ $SCAN_RC -ge 2 ]]; then ir_err+="$SCAN_OUT"$'\n'
  elif [[ $SCAN_RC -eq 0 ]]; then ir+="$SCAN_OUT"$'\n'
  fi
done
if [[ -n "$ir_err" ]]; then
  no "V7b: grep 자체 실패 — 아래 파일은 검사되지 않았다:"; printf '%s\n' "$ir_err"
elif [[ -z "$ir" ]]; then
  ok "V7b: no interview_round in production outside SKILL/state-migration.md"
else
  no "V7b: interview_round in unexpected production files:"; printf '%s\n' "$ir"
fi

# --- V8 (AC13): v0.23.0 권위 문법 6개 리터럴 회귀 락 ---
# 스코프 = prod_files 그대로(README.md 포함) — AC13이 production 전체를 요구한다.
# prod_files는 위에서 이미 비어있지 않음이 확인됐으므로 별도 empty-guard는 불필요하다.
# 배열 리터럴 + "${arr[@]}" 확장으로만 다룬다 — 6개 중 3개가 공백을 품은 구(句)라
# 단일 문자열 word-split은 그것들을 조용히 쪼갠다. 각 원소는 quote된 채 grep에 그대로 간다.
# 매칭은 반드시 -F(고정 문자열): 한국어 조사·markdown 백틱이 regex 경계를 소리 없이
# 깨뜨린 전례가 있다(Task 7). '·'는 metachar가 아니지만 -F면 그 판단 자체가 불필요해진다.
authority_terms=(
  'locked_directions'
  'pending_locked_decisions'
  '재논쟁 금지'
  'Locked Directions'
  '다시 묻지 않는다'
  '확정·재논쟁'
)
for term in "${authority_terms[@]}"; do
  scan -InIF -- "$term" "${prod_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V8/AC13: '$term' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V8/AC13: '$term' 가 production에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V8/AC13: '$term' 잔존 0건 (production)"
  fi
done

# --- V9 (v0.25.0 / T4): arm-once 삭제 스윕 완결 락 ---
# 스코프 = prod_files 그대로(README.md 포함, tests/·CHANGELOG.md 제외).
# 식별자만이 아니라 **같은 것을 다른 이름으로 부른 참조**까지 열거한다 — 식별자만
# grep하면 개념 별칭으로 살아남은 참조를 놓친다.
# CHANGELOG.md 제외는 released 기록이라 유효하다(이 삭제를 서술하는 [0.25.0] 엔트리가
# 이 리터럴들을 인용해야 한다). tests/ 제외는 이 파일 자신이 토큰을 *집행*하는 층이기
# 때문이다 — 배열 리터럴이 매치를 자기 자신에게서 찾으면 락이 영구 RED가 된다.
removed_terms=(
  'review_lock'
  'review_in_progress'
  'suppress_state'
  'suppressed_paths'
  'cancel_review'
  'cancel-review'
  'approve_handoff'
  'DEVBREW_SPEC_DISTILL_REVIEW_LOCK_TTL_SEC'
  # 되살아나면 안 되는 marker 하니스 계열(전 test_handoff_compact_chain.sh 가 잠그던
  # 토큰). 현재 잔존 0건이며, 이 항목들은 *부재*를 잠근다 — 사건 기록이 아니다.
  'FIRE_COUNT'
  'compact-induction'
  'compact-detect'
)

# 개념 별칭 — 식별자만 grep 하면 **같은 것을 다른 이름으로 부른 참조**가 살아남는다.
# 근거는 실적이다: 식별자 'review_lock' 만 열거했을 때 살아남았던 생존자 두 건이
#   scripts/state_path.py — "keys the review lock to the SAME state file" (공백 표기)
#   skills/spec-review/SKILL.md — "락이 훅에 보인다" (한국어)
# 였고, 영어 식별자 grep 은 어느 쪽에도 닿지 못했다. 세 번째 항목 'suppressed path' 는
# 위 두 건 같은 실적이 없는 **예방적 별칭**이다 — 같은 문단이 근거를 대는 척하면 안 되므로
# 여기서 구분해 적는다.
#
# 이 그룹은 **README.md 를 제외한** production 만 훑는다.
#
# 이유: 위 헤더가 선언한 "살아있는 주장만" 기준을 이 항목들이 지키지 못한다.
# 'review lock'·'suppressed path' 는 삭제를 정직하게 서술하는 문장에도 그대로 들어간다
# ("the review lock added in v0.18.0 was removed in v0.25.0"). 그리고 이 플러그인이
# 자기 삭제 연혁을 적는 곳이 정확히 README.md 다(README:50-62 가 이미 그 문체다).
# 측정으로 확인됐다 — 현실적 릴리스 노트 문장을 README 에 붙이면 이 항목들이 발화한다.
# 락이 정직한 문서 작성에 RED 를 내면 사람들은 락을 무시하게 된다.
#
# 커버리지는 줄지 않는다: 이 별칭들이 잡아낸 **실제 생존자 두 건**은 README 가 아니라
# scripts/state_path.py 와 skills/spec-review/SKILL.md 였다. README 만 면제하면
# 위양성 표면은 사라지고 실적은 그대로 남는다.
alias_terms=(
  'review lock'
  'suppressed path'
  '락이 훅에'
)
alias_files=()
for f in "${prod_files[@]}"; do
  [[ "$(basename "$f")" == "README.md" ]] || alias_files+=("$f")
done

# `-i` 를 붙인다. 기존 `-InIF` 는 `-I -n -I -F` 로 대문자 I 가 두 번 들어간 것이고
# `-i` 는 없었다 — 즉 대소문자를 구분했다. 되살아난 개념이 가장 먼저 자리잡는 곳은
# `### Review Lock` 같은 헤딩인데 그게 통째로 빠져나갔다.
for term in "${removed_terms[@]}"; do
  scan -inIF -- "$term" "${prod_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V9/T4: '$term' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V9/T4: '$term' 가 production에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V9/T4: '$term' 잔존 0건 (production)"
  fi
done
for term in "${alias_terms[@]}"; do
  scan -inIF -- "$term" "${alias_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V9/T4: 별칭 '$term' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V9/T4: 별칭 '$term' 가 production에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V9/T4: 별칭 '$term' 잔존 0건 (README 제외 production)"
  fi
done

# --- V10 (v0.25.0 / T5): 삭제 대상 파일 부재 ---
# 파일이 되살아나면 무참조 상태로 조용히 눌러앉는다 — 참조 스윕(V9)만으로는 못 잡는다.
removed_files=(
  'scripts/review_lock.py'
  'scripts/cancel_review.py'
  'scripts/approve_handoff.sh'
  'scripts/suppress_state.py'
  'commands/cancel-review.md'
  'tests/test_review_lock.py'
  'tests/test_review_lock_session_id.sh'
  'tests/test_reviewing_spec_lock.sh'   # Task 7 에서 test_reviewing_spec_state_keying.sh 로 개명
  'tests/test_cancel_review.py'
  'tests/test_approve_handoff.sh'
  'tests/test_handoff_compact_chain.sh'
  'tests/test_handoff_spec_path_validation.sh'
  # 전 test_handoff_compact_chain.sh 가 이 두 훅의 부재를 잠그고 있었다 — 그 락이
  # 승계 없이 삭제돼, 되살아나도 아무것도 잡지 못하는 상태였다.
  'hooks/compact-induction.py'
  'hooks/compact-detect.py'
  # v0.36.0 — 쓰기-경로 우회 수정. 두 훅은 도구 이름을 matcher 로 열거해서 Bash 로
  # 쓴 문서를 놓쳤고, 그 책임은 Stop 훅의 발견으로 흡수됐다. 되살아나면 같은 구멍이
  # 함께 돌아온다. 각 훅의 전용 테스트도 함께 잠근다 — 훅 없이 테스트만 되살아나면
  # 그 테스트는 존재하지 않는 파일을 실행하며 조용히 통과한다(실측: 그 모양에서
  # `run_validator` 는 rc 도 안 보고 no-op 이 됐다).
  'hooks/spec-write-validator.py'
  'hooks/pending-review-reminder.py'
  'tests/test_spec_write_validator.sh'
  'tests/test_design_mode_validator.sh'
  'tests/test_reminder_hook.sh'
  'tests/test_stale_state_truncate.sh'
  # depth audit 제거 — 사후 측정 층. 되살아나면 무참조로 조용히 눌러앉는다.
  # docs/superpowers/interview/depth/.gitkeep 은 $SD 밖이라 여기 넣지 않는다.
  'agents/depth-auditor.md'
  'scripts/depth_pairs.py'
  'scripts/depth_record.py'
  'tests/test_depth_pairs.py'
  'tests/test_depth_record.py'
  'tests/test_depth_auditor_frontmatter.sh'
  'tests/fixtures/depth-state-allnone.md'
  'tests/fixtures/depth-state-badstatements.md'
  'tests/fixtures/depth-state-elig0.md'
  'tests/fixtures/depth-state-elig1.md'
  'tests/fixtures/depth-state-elig3.md'
  'tests/fixtures/depth-state-emptystatements.md'
  'tests/fixtures/depth-state-nofrontmatter.md'
  'tests/fixtures/depth-state-normal.md'
  'tests/fixtures/depth-state-noround.md'
  'tests/fixtures/depth-state-nostatementskey.md'
  'tests/fixtures/depth-state-templatecomment.md'
  # skill-only surface — 진입은 각 skill 의 `## 진입 단계` 가 맡는다(alias 없음).
  'commands/inter''view.md'
  'commands/request''-framing.md'
)
# **개수를 먼저 잠근다.** 아래 루프는 배열을 도는 것이라, 항목을 지우면 검사가 하나
# 사라질 뿐 스위트는 GREEN 이다 — `ok` 줄이 하나 줄지만 아무도 세지 않는다. 즉 이
# 락은 자기 자신의 삭제에 대해 fail-open 이고, 그 방향은 "부재를 잠그던 파일이 조용히
# 되살아날 수 있다"이다. 항목 하나의 이빨(M4)은 배열이 온전하다는 증거가 아니다.
#
# 리터럴을 핀하는 것이 요점이다: 이 숫자를 고치는 것은 **의도된 편집**이어야 하고,
# 그 편집이 리뷰에서 보여야 한다.
[[ ${#removed_files[@]} -eq 39 ]] \
  && ok "V10/T5: 부재 락 목록이 39개다 (항목이 조용히 빠지지 않았다)" \
  || no "V10/T5: 부재 락 목록이 ${#removed_files[@]}개 — 39개여야 한다. 항목을 의도적으로 더하거나 뺐다면 이 숫자도 같은 커밋에서 고쳐라"
for rf in "${removed_files[@]}"; do
  [[ ! -e "$SD/$rf" ]] \
    && ok "V10/T5: '$rf' 부재" \
    || no "V10/T5: '$rf' 가 되살아났다"
done

# --- V13: depth audit 제거 — 사후 측정 층과 옛 라운드 형식의 어휘가 production 에 0건 ---
# 번호는 다음 빈 번호다(V10 · V12 가 쓰인다. V11 은 3.0.0 에서 대상과 함께 지웠고 번호는 재사용하지 않는다).
# 식별자 축 — 스코프 = prod_files 그대로(README.md 포함). README 는 이 제거를 개념으로 서술하고
# 식별자를 인용하지 않는다. `depth-audit`(센티널 이름)은 넣지 않는다: 이 제거의 설계문서
# 파일명(…-remove-depth-audit-design.md)과 겹치고, production 은 설계문서 경로를 출처로 인용하는
# 관례가 있어 정직한 인용까지 RED 가 된다. 그 이름이 살던 두 파일은 V10 이 부재를 잰다.
depth_terms=(
  'depth_pairs'
  'depth_record'
  'depth-auditor'
  '직전 답에서'
  'provisional_on'
  '깊이 측정'
)
for term in "${depth_terms[@]}"; do
  scan -inIF -- "$term" "${prod_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V13: '$term' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V13: '$term' 가 production에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V13: '$term' 잔존 0건 (production)"
  fi
done
# 개념 별칭 축 — 식별자만 재면 활용 · 어순이 다른 서술(«되비춘다» · «판정자 투입 조건»)이
# 살아남는다. V9 별칭과 같은 이유로 README 는 뺀다(alias_files): README 는 삭제 연혁을 정직하게
# 적는 자리라 별칭까지 재면 정직한 서술이 RED 가 되고, 그러면 락이 무시된다.
# `Q1` 은 넣지 않는다 — `OQ1` 과 겹친다.
depth_alias_terms=(
  '되비추'
  '되비춘'
  '판정자 조건'
  '판정자 투입'
)
for term in "${depth_alias_terms[@]}"; do
  scan -inIF -- "$term" "${alias_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V13: 별칭 '$term' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V13: 별칭 '$term' 가 production에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V13: 별칭 '$term' 잔존 0건 (README 제외 production)"
  fi
done
# 양성 짝 — 부재 락은 대상 절을 통째로 지워도 통과한다. 새 라운드 규약에만 있는 문구 둘이
# 그 절에 실재하는가(`### 지금 이해` 는 옛 형식에도 있던 소제목이라 새 형식의 증거가 못 된다).
v13_round="$(awk '/^```/{c=!c} /^## 라운드 규약/{f=1;print;next} !c && /^## /{f=0} f' "$SKILL")"
v13_flat="$(tr '\n' ' ' <<<"$v13_round" | tr -s ' ')"
[[ -n "$v13_round" ]] \
  && ok "V13(양성대조): 라운드 규약 절을 떴다" \
  || no "V13(양성대조): 라운드 규약 절 부재 — 아래 양성 짝이 공허하다"
grep -qF 'AskUserQuestion 1회다. 기본은 질문 1개이고' <<<"$v13_flat" \
  && ok "V13 양성 짝: 라운드 규약에 «질문 1개»" \
  || no "V13 양성 짝: 라운드 규약에 «질문 1개» 가 없다 — 새 형식이 사라졌다"
grep -qF '다음 질문의 선택지에 「이 주제를 더 파기」를 둔다' <<<"$v13_flat" \
  && ok "V13 양성 짝: 라운드 규약에 되묻기 뒤 선택지 문구" \
  || no "V13 양성 짝: 라운드 규약에 되묻기 뒤 선택지 문구가 없다 — 새 형식이 사라졌다"
# --- V15: /compact 권유 · 압축 게이트 꼴 부재 락 (AC1 · AC9) ---
# 스코프 = prod_files 그대로(README.md 포함, CHANGELOG.md · tests/ 제외) + spec-distill 이 심볼릭 링크로 싣는
# 공용 파일 전부(tests/ 밖). prod_files 의 find 는 `-type f` 라 링크를 건너뛰므로 `-type l` 로 따로 모은다 —
# 사람에게 보이는 글 규칙(plain-language.md) · 질문 글을 만드는 docreview_ask.py 도 링크로 실린다.
# grep 은 인자로 받은 링크를 따라 읽고, 링크와 실파일은 겹치지 않는다(실파일은 shared/ 에 있어 prod_files 밖).
SHARED_RD="$REPO_ROOT/shared/docreview/references/reviewing-document.md"
if [[ -f "$SHARED_RD" && ! -L "$SHARED_RD" && "$SD/references/reviewing-document.md" -ef "$SHARED_RD" ]]; then
  ok "V15: 공용 reviewing-document.md 는 실파일이고 spec-distill 링크가 그것을 가리킨다"
else
  no "V15: 공용 reviewing-document.md 가 실파일이 아니거나 링크가 다른 곳을 가리킨다 — 코퍼스 구성이 깨졌다"
fi
v15_links=()
while IFS= read -r f; do
  if [[ -f "$f" ]]; then v15_links+=("$f"); else no "V15: 링크 '${f#"$SD"/}' 가 파일을 가리키지 않는다 — 코퍼스에서 빠진다"; fi
done < <(find "$SD" -type l -not -path '*/tests/*' -not -path "$SD/.claude/*")
# 링크 수는 find 와 따로 선 출처(git 이 추적하는 mode 120000 항목, 같은 제외)와 등호로 맞춘다 — process substitution 은
# find 의 실패를 삼키므로, 일부만 모여도 하한으로는 통과한다. git 이 실패하면 0 이 되어 아래가 RED 다.
v15_git_n="$(git -C "$REPO_ROOT" -c core.quotePath=false ls-files -s -- plugins/spec-distill \
  | awk '$1=="120000"{p=$4; if (p !~ /\/tests\// && p !~ /^plugins\/spec-distill\/\.claude\//) n++} END{print n+0}')"
if [[ "$v15_git_n" =~ ^[1-9][0-9]*$ && ${#v15_links[@]} -eq $v15_git_n ]]; then
  ok "V15: 링크로 싣는 공용 파일 ${#v15_links[@]}개를 코퍼스에 더했다(git 이 추적하는 링크 수와 같다)"
else
  no "V15: 모은 링크 ${#v15_links[@]}개가 git 이 추적하는 링크 수(${v15_git_n})와 다르다 — 링크 모으기가 깨졌거나 커밋 안 된 링크가 있다"
fi
# 이름을 든 공용 파일 — 사람에게 보이는 글 규칙 · 질문 글 · 리뷰 절차가 코퍼스에 실제로 들었는지 본다.
for v15_named in "$SHARED_RD" "$REPO_ROOT/shared/style/plain-language.md" "$REPO_ROOT/shared/docreview/scripts/docreview_ask.py"; do
  v15_hit=0
  for f in ${v15_links[@]+"${v15_links[@]}"}; do [[ "$f" -ef "$v15_named" ]] && v15_hit=1; done
  if [[ $v15_hit -eq 1 ]]; then
    ok "V15: 공용 '${v15_named#"$REPO_ROOT"/}' 가 링크 코퍼스에 들었다"
  else
    no "V15: 공용 '${v15_named#"$REPO_ROOT"/}' 가 링크 코퍼스에 없다 — 링크가 사라졌거나 모으기가 깨졌다"
  fi
done
v15_files=("${prod_files[@]}" ${v15_links[@]+"${v15_links[@]}"})
# 금지 글자는 전부 고정 문자열(-F), 대소문자 무시.
compact_terms=(
  '/compact'
  '압축 게이트'
  'cross-compact'
  '넷 대신'
  '네 옵션'
  '옵션 넷'
  '선택지 넷'
  '네 선택지'
)
for term in "${compact_terms[@]}"; do
  scan -inIF -- "$term" "${v15_files[@]}"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V15: '${term}' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"
    printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V15: '${term}' 가 production 에 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V15: '${term}' 잔존 0건 (README 포함 production + 링크로 싣는 공용 파일 ${#v15_links[@]}개, ${#v15_files[@]}개 파일 점검)"
  fi
done
# 양성 짝 — 부재 락은 정본을 통째로 지워도 통과한다. 이어 가는 게이트의 이름과 가드 2 새 이름이 정본에 실재.
PG="$SD/references/proceed-gate.md"
for lit in '이어서 다음 단계로 (권장)' '명령 노출 뒤 조기 진행 금지'; do
  grep -qF -- "$lit" "$PG" \
    && ok "V15 양성 짝: 정본에 「${lit}」" \
    || no "V15 양성 짝: 정본 proceed-gate.md 에 「${lit}」 가 없다 — 위 부재 확인이 공허하다"
done
# AC9 — 이어서 의 내줌 문구에 「자동 압축」 이 없다: 정본과 세 채택자 표면. 양성 짝은 각 표면의 내줌 문구.
ac9_files=(
  "$SD/references/proceed-gate.md"
  "$SD/skills/intent-sync/SKILL.md"
  "$SD/skills/context-build/references/finishing.md"
  "$SD/skills/spec-review/SKILL.md"
)
for f in "${ac9_files[@]}"; do
  rel="${f#"$SD"/}"
  scan -nIF -- '자동 압축' "$f"
  if [[ $SCAN_RC -ge 2 ]]; then
    no "V15/AC9: '${rel}' 검사가 실행되지 않았다 — grep 자체 실패(exit=$SCAN_RC):"; printf '%s\n' "$SCAN_OUT"
  elif [[ $SCAN_RC -eq 0 ]]; then
    no "V15/AC9: '${rel}' 에 '자동 압축' 잔존:"; printf '%s\n' "$SCAN_OUT"
  else
    ok "V15/AC9: '${rel}' 에 '자동 압축' 0건"
  fi
done
# 양성 짝은 선택지마다 잰다 — 파일 단위로 한 번만 맞으면 같은 파일의 다른 「이어서」 선택지가 대신 채워,
# 한 선택지의 내줌이 압축 문구로 돌아가도 통과한다. 이름부터 내줌 끝까지를 글자 그대로, 나오는 횟수까지 잰다.
# 줄 꼴: <기대 횟수>|<SD 상대 경로>|<선택지 이름 · 설명 그대로>
ac9_opts=(
  '1|references/proceed-gate.md|「이어서 <다음 단계> (권장)」(얻음: 이 대화의 맥락을 안고 <다음 단계> 를 같은 턴에 시작한다 · 내줌: 다음 단계가 문서보다 이 대화에 기대 돌 수 있다)'
  '1|references/proceed-gate.md|「이어서 다음 단계로 (권장)」(얻음: 이 대화의 맥락을 안고 고른 다음 단계를 같은 턴에 시작한다 · 내줌: 다음 단계가 문서보다 이 대화에 기대 돌 수 있다)'
  '1|skills/intent-sync/SKILL.md|「이어서 컨텍스트 쌓기 (권장)」(얻음: 이 대화의 맥락을 안고 컨텍스트 쌓기를 같은 턴에 시작한다 · 내줌: 컨텍스트 쌓기가 문서보다 이 대화에 기대 돌 수 있다)'
  '1|skills/intent-sync/SKILL.md|「이어서 다음 단계로 (권장)」 이다 — 정본 예시처럼 단계를 가리키지 않는 이름이다(얻음: 이 대화의 맥락을 안고 고른 다음 단계를 같은 턴에 시작한다 · 내줌: 다음 단계가 문서보다 이 대화에 기대 돌 수 있다)'
  '2|skills/context-build/references/finishing.md|「확정하고 이어서 로드맵 잡기 (권장)」(얻음: 확정을 커밋하고 이 대화의 맥락을 안고 로드맵 잡기를 같은 턴에 시작한다 · 내줌: 로드맵 잡기가 문서보다 이 대화에 기대 돌 수 있다)'
  '1|skills/spec-review/SKILL.md|「승인 — 이어서 계획 작성 (권장)」(얻음: 이 대화의 맥락을 안고 계획 작성을 같은 턴에 시작한다 · 내줌: 계획 작성이 문서보다 이 대화에 기대 돌 수 있다)'
  '1|skills/spec-review/SKILL.md|「승인 — 이어서 지휘자 (권장)」(얻음: 이 대화의 맥락을 안고 지휘자를 같은 턴에 시작한다 · 내줌: 지휘자가 문서보다 이 대화에 기대 돌 수 있다)'
)
# ac9_row_ok <루트> <행> — 행의 기대 횟수와 그 루트 아래 파일의 실제 횟수가 같으면 참. 실제 횟수는 AC9_GOT 에 둔다.
# 아래 실제 확인과 양성 대조가 같은 함수를 쓴다 — 대조가 비교 논리까지 함께 증명한다.
ac9_row_ok() {
  local want rest rel opt
  want="${2%%|*}"; rest="${2#*|}"; rel="${rest%%|*}"; opt="${rest#*|}"
  [[ -f "$1/$rel" ]] || { AC9_GOT="(파일 없음)"; return 1; }
  AC9_GOT="$(grep -oF -- "$opt" "$1/$rel" | wc -l | tr -d ' ')"
  [[ "$AC9_GOT" == "$want" ]]
}
for row in "${ac9_opts[@]}"; do
  want="${row%%|*}"; rest="${row#*|}"; rel="${rest%%|*}"; opt="${rest#*|}"
  if ac9_row_ok "$SD" "$row"; then
    ok "V15/AC9 양성 짝: '${rel}' 의 「${opt:1:24}…」 내줌이 그대로 (${AC9_GOT}번)"
  else
    if [[ "$AC9_GOT" == "(파일 없음)" ]]; then
      no "V15/AC9 양성 짝: '${rel}' 파일이 없다 — 파일이 옮겨졌거나 지워졌는지 본다(행의 경로를 함께 고친다)"
    else
      no "V15/AC9 양성 짝: '${rel}' 의 「${opt:1:24}…」 이 ${want}번이 아니라 ${AC9_GOT}번 — 내줌 문구가 바뀌었는지(압축 문구로 돌아갔는지) 본다"
    fi
  fi
done
# 양성 대조 — 같은 파일의 다른 선택지가 남아도 한 선택지의 내줌만 바꾼 사본은 위 확인(같은 함수)에 걸린다.
AC9_PROBE="$(mktemp -d "${TMPDIR:-/tmp}/ac9-probe.XXXXXX")" || AC9_PROBE=""
if [[ -n "$AC9_PROBE" && -d "$AC9_PROBE" ]]; then
  for row in "${ac9_opts[@]}"; do
    rest="${row#*|}"; rel="${rest%%|*}"
    mkdir -p "$AC9_PROBE/$(dirname "$rel")" && cp -L "$SD/$rel" "$AC9_PROBE/$rel"
  done
  sed 's/· 내줌: 계획 작성이 문서보다 이 대화에 기대 돌 수 있다/· 내줌: 맥락이 무거우면 계획 작성 중간에 압축이 끼어들 수 있다/' \
    "$SD/skills/spec-review/SKILL.md" > "$AC9_PROBE/skills/spec-review/SKILL.md"
  probe_bad=""; probe_ok=0
  for row in "${ac9_opts[@]}"; do
    if ac9_row_ok "$AC9_PROBE" "$row"; then probe_ok=$((probe_ok + 1)); else probe_bad="${probe_bad}${row#*|}"$'\n'; fi
  done
  if [[ "$(printf '%s' "$probe_bad" | grep -c .)" == "1" && "$probe_bad" == *'승인 — 이어서 계획 작성'* && $probe_ok -eq $(( ${#ac9_opts[@]} - 1 )) ]]; then
    ok "V15/AC9 양성 대조: 계획 작성 선택지의 내줌만 바꾼 사본은 그 행 하나만 걸린다(지휘자 선택지가 남아도)"
  else
    no "V15/AC9 양성 대조: 내줌만 바꾼 사본에서 걸린 행이 기대(계획 작성 하나)와 다르다 — 걸린 행: ${probe_bad:-없음}"
  fi
  rm -rf -- "$AC9_PROBE"
else
  no "V15/AC9 양성 대조: 임시 폴더를 만들지 못해 대조를 돌리지 못했다"
fi
# 하나짜리 brief 의 brainstorming 선택지는 「brief 보다」 로 쓴다 — 같은 파일의 로드맵 선택지가 위 양성 짝을 대신 채우지 않게 그 선택지 줄에서 따로 잰다.
bs_opt="$(grep -F 'label: "확정하고 이어서 brainstorming (권장)"' "$SD/skills/context-build/references/finishing.md")"
[[ -n "$bs_opt" ]] && ok "V15/AC9(양성 대조): 하나짜리 brief 의 brainstorming 선택지 줄을 떴다" || no "V15/AC9: 하나짜리 brief 의 brainstorming 선택지 줄이 없다"
grep -qF -- '내줌: brainstorming 이 brief 보다 이 대화에 기대 돌 수 있다' <<<"$bs_opt" \
  && ok "V15/AC9 양성 짝: brainstorming 선택지의 내줌이 「brief 보다 이 대화에 기대 돌 수 있다」" \
  || no "V15/AC9 양성 짝: brainstorming 선택지의 내줌 문구가 바뀌었다 — 압축 문구로 돌아갔는지 본다"
finish

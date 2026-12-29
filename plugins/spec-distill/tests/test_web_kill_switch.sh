#!/usr/bin/env bash
# AC7b·AC7c — web kill switch가 소비자 각각에 살아 있는가. 컨텍스트 쌓기의 소비자는 `scripts/research_prep.sh <조사>` 로 묻고, 그 밖의 소비자는 인라인 확인 블록을 갖는다.
#
# 왜 소비자별로 나누는가: v0.24.12가 web_budget.py를 지우면서 kill switch 구현을
# 두 소비자로 이전했다. 한 파일에 대한 assert가 다른 파일을 덮으면, 한쪽에서
# 스위치가 사라져도 GREEN이 난다 — 스위치가 거짓말을 하는 상태다.
#
# codex 의 웹 검색은 여기서 보지 않는다 — `shared/tests/test_codex_review.py` 의 Switches 가 본다.
#
# 계약(설계 §6 S3d): 정확히 문자열 "1"만 참. 미설정 = 웹 활성. 평가는 각 웹 작업 직전.
set -u -o pipefail
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
PREP="$SD/scripts/research_prep.sh"   # 조사 하나를 띄우기 전 확인 — 스위치는 여기서 읽는다

# ── 소비자 목록은 **열거하지 않고 도출한다** ────────────────────────────────
# 열거는 공간에도 시간에도 fail-open이다.
#
# 도출 기준은 "스위치를 언급하는가"가 **아니다** — 그건 순환이다(스위치를 지우면
# 목록에서도 사라져 GREEN이 난다). 기준은 **웹에 도달할 수 있는가**이다 — 웹 도구를
# 가진 agent를 dispatch하는 skill 은 orchestrator가 확인해야 한다(agent는 `tools:`에
# Bash가 없어 자기 스위치를 볼 수 없다).
CHECK='^[[:space:]]*if \[\[ "\$\{DEVBREW_SPEC_DISTILL_DISABLE_WEB:-0\}" == "1" \]\]'

web_agents="$(grep -lE '^tools:.*Web(Search|Fetch)' "$SD"/agents/*.md 2>/dev/null \
              | while IFS= read -r a; do basename "$a" .md; done)"
if [[ -n "$web_agents" ]]; then
  ok "도출: 웹 도구 보유 agent $(echo "$web_agents" | wc -l | tr -d ' ')개 식별"
else
  no "도출: 웹 도구 보유 agent를 하나도 못 찾았다 — 도출 기준이 깨졌다(아래 결과 무의미)"
fi

# 웹 도구 agent를 dispatch하는 skill
#
# 앵커를 **피검자 손에서 뺏는다** (2026-08-05 qg 라운드 2, adversarial meta_note):
#   예전 판정은 `grep -q "spec-distill:$a"` 였다. 그러면 접두사 없이
#   `subagent_type: "spec-reviewer"` 로 쓴 저자는 **자기 skill을 감사 대상에서
#   스스로 빼낸다** — 검사받는 파일이 자기가 검사받을지를 결정하는 구조다.
#   실제로 spec-review이 그렇게 통째로 누락됐고, 그 사이 이 브랜치가
#   spec-reviewer에 WebSearch를 부여했다. 도구 권한은 Law 2로 나눠도 **감사 범위**가
#   피검자에게 있으면 소용없다. 그래서 접두사를 선택적으로 만든다.
#
# 그리고 존재 검사를 **지배 관계**로 바꾼다:
#   예전엔 "이 파일 어딘가에 CHECK가 있다"였다. 그 명제는 dispatch가 열 개여도
#   가드가 하나면 참이다 — context-build가 정확히 그 상태였다(R2 블록 하나가
#   coverage-mapper dispatch까지 '덮는' 것처럼 보였다). 이제 각 dispatch 지점마다
#   그 **위쪽 WINDOW줄 안에** 그 agent 이름으로 `research_prep.sh` 를 부르는 줄이 있어야 한다.
#   그 스크립트가 모르는 agent(종료 코드 2 — brief 리뷰의 doc-critic-web)는 인라인 확인 블록이 있어야 한다.
GUARD_WINDOW=40
# Task 32(무게 감축): 스킬 절차 전문이 `skills/<skill>/references/*.md` 로 분리되기
# 시작했다(context-build/references/finishing.md). 표면을 SKILL.md 로만 잡으면
# 아래 두 **부재** 검사(느슨한 참 판정 · 상한 게이트 재도입)가 분리분을 못 본다 —
# 부재 락은 코퍼스가 줄어도 RED 가 아니라 조용히 약해진다. 그래서 표면을 도출한다.
# 근접 가드는 파일 안 줄번호로 재므로 파일마다 독립적으로 도는 것이 맞다.
# Task 33: 두 skill 이 공유하는 절차는 **플러그인 레벨** `$SD/references/*.md` 로 간다
# (proceed-gate.md). `skills/*/references/` 만 도출하면 그 자리가 다시 밖이다.
surfaces=()
while IFS= read -r _f; do
  [[ -n "$_f" ]] && surfaces+=("$_f")
done < <(ls "$SD"/skills/*/SKILL.md "$SD"/skills/*/references/*.md "$SD"/references/*.md 2>/dev/null)
# macOS bash 3.2 + `set -u`: 빈 배열에 "${arr[@]}" 를 확장하면 unbound variable 로 죽는다
# (실측). 글롭이 0건이면 아래 vacuity 단언이 loud FAIL 해야지, 확장이 먼저 죽어서는 안 된다.
n_surf_ref=0
n_plugin_ref=0
for _f in "${surfaces[@]+"${surfaces[@]}"}"; do
  case "$_f" in
    */skills/*/references/*) n_surf_ref=$((n_surf_ref + 1)) ;;
    */references/*)          n_surf_ref=$((n_surf_ref + 1)); n_plugin_ref=$((n_plugin_ref + 1)) ;;
  esac
done
[[ "$n_surf_ref" -ge 1 ]] \
  && ok "코퍼스: references/*.md ${n_surf_ref}건 도출 (그중 플러그인 레벨 ${n_plugin_ref}건, vacuous 아님)" \
  || no "코퍼스: references/*.md 를 0건 도출했다 — 부재 스캔 범위가 조용히 좁아졌다"
# 디렉터리가 있는데 0건이면 글롭이 깨진 것이다(합집합 vacuity 는 통과해 조용히 지나간다).
if [[ -d "$SD/references" && "$n_plugin_ref" -lt 1 ]]; then
  no "코퍼스: $SD/references 는 있는데 도출이 0건 — 플러그인 레벨 글롭이 깨졌다"
fi

inline_agents=""   # 스크립트가 모르는 agent
for a in $web_agents; do
  prep_rc=0; bash "$PREP" "$a" >/dev/null 2>&1 || prep_rc=$?
  [[ "$prep_rc" -ne 2 ]] || inline_agents="$inline_agents $a"
done
n_disp_all=0
for sk in "${surfaces[@]+"${surfaces[@]}"}"; do
  [[ -f "$sk" ]] || continue
  case "$sk" in
    */references/*) name="$(basename "$(dirname "$(dirname "$sk")")")/references/$(basename "$sk")" ;;
    *) name="$(basename "$(dirname "$sk")")" ;;
  esac

  # 부재 검사는 dispatch 유무와 **무관하게** 표면 전량에서 돈다. dispatch 가 없는 파일에서
  # `continue` 로 빠지면 그 파일은 두 금지 패턴에 대해 영영 검사되지 않는다(분리된 절차
  # 전문이 정확히 그런 파일이다).
  # 스위치 이름 앞에 오는 비었는지 검사(`-n "${…:-}"` · `-z`)도 느슨한 참이다 — 이름 뒤만 보면 그 꼴이 빠진다.
  grep -qE 'DEVBREW_SPEC_DISTILL_DISABLE_WEB.*(true|yes|-n |!= *"")|-[nz][[:space:]]+"?\$\{?DEVBREW_SPEC_DISTILL_DISABLE_WEB' "$sk" \
    && no "$name: 느슨한 참 판정 — 계약은 정확히 \"1\"이다" \
    || ok "$name: 참 판정이 \"1\" 한정"
  grep -qE 'web_budget|SWEEP_CAP|SESSION_CAP' "$sk" \
    && no "$name: 상한 게이트 재도입" \
    || ok "$name: 상한 게이트 없음"

  # 이 skill이 dispatch하는 web agent 의 자리마다(접두사 선택적) 그 위 GUARD_WINDOW 줄 안의 확인을 찾는다.
  n_disp=0; unguarded=""
  for a in $web_agents; do
    guard="^bash \"\\\$SD/scripts/research_prep\\.sh\" ${a}\$"
    [[ " $inline_agents " != *" $a "* ]] || guard="$CHECK"
    for d in $(grep -nE "subagent_type:[[:space:]]*\"(spec-distill:)?${a}\"" "$sk" | cut -d: -f1); do
      n_disp=$((n_disp + 1)); n_disp_all=$((n_disp_all + 1))
      from=$((d - GUARD_WINDOW)); [[ "$from" -ge 1 ]] || from=1
      above="$(sed -n "${from},${d}p" "$sk")"
      grep -qE "$guard" <<<"$above" || unguarded="$unguarded ${a}:${d}"
    done
  done
  [[ "$n_disp" -gt 0 ]] || continue
  if [[ -z "$unguarded" ]]; then
    ok "$name: web agent dispatch ${n_disp}곳 전부가 그 agent 의 스위치 확인 아래에 있다"
  else
    no "$name: 스위치 확인 없는 web agent dispatch —$unguarded (위 ${GUARD_WINDOW}줄 내 확인 부재)"
  fi
done
[[ "$n_disp_all" -ge 5 ]] \
  && ok "도출: web agent dispatch ${n_disp_all}곳을 찾았다(위 근접 확인이 공허하지 않다)" \
  || no "도출: web agent dispatch 를 ${n_disp_all}곳만 찾았다 — 부름 틀의 꼴이 바뀌었나"

# 본체가 직접 하는 웹 Landscape 는 agent 가 없다 — 그 절에 확인 펜스가 있는지로 본다.
LAND="$(awk '/^```/{c=!c} !c && /^## 웹 Landscape/{f=1;next} !c && /^##/{f=0} f' "$SD/skills/context-build/references/research.md")"
grep -qxF 'bash "$SD/scripts/research_prep.sh" web-landscape' <<<"$LAND" \
  && ok "웹 Landscape: 절에 스위치 확인 펜스가 있다" || no "웹 Landscape: 절에 스위치 확인 펜스가 없다"
assert_contains "$(tr '\n' ' ' <<<"$LAND")" '검색할 때마다 직전에 다시' "웹 Landscape: 검색할 때마다 직전에 다시 돌린다"
assert_contains "$(tr '\n' ' ' <<<"$LAND")" 'stdout 첫 줄이 `research-prep: GO` 일 때만 검색합니다.' "웹 Landscape: 판결이 GO 일 때만 검색한다"

# ── research_prep.sh — 스위치의 값마다 판결을 본다. 끈 것은 정확히 "1" 뿐이다 ─────────────
prep() { bash "$PREP" "$@" 2>/dev/null; }   # 환경은 부르는 쪽이 붙인다
for a in open-researcher blind-spot-prober steelman-builder web-landscape; do
  rc=0; out="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 prep "$a")" || rc=$?
  assert_eq "$rc:$out" "0:research-prep: SKIP" "웹이 꺼지면 $a 를 띄우지 않는다(종료 코드 0, 실을 글 없음)"
  for v in 0 true "" 01 10 " 1"; do
    rc=0; out="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB="$v" prep "$a")" || rc=$?
    assert_eq "$rc:$(head -1 <<<"$out")" "0:research-prep: GO" "값 '$v' 는 끈 것이 아니다 — $a"
  done
  rc=0; out="$(unset DEVBREW_SPEC_DISTILL_DISABLE_WEB; prep "$a")" || rc=$?
  assert_eq "$rc:$(head -1 <<<"$out")" "0:research-prep: GO" "스위치가 없으면 켜진 것이다 — $a"
done
for v in 1:true 0:false true:false :false; do
  rc=0; out="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB="${v%:*}" prep coverage-mapper)" || rc=$?
  assert_eq "$rc:$(head -2 <<<"$out")" "$(printf '0:research-prep: GO\nweb_disabled=%s' "${v#*:}")" "coverage-mapper 는 스위치 '${v%:*}' 에서도 띄우고 web_disabled=${v#*:} 를 낸다"
done
assert_eq "$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 prep repo-researcher | head -1)" "research-prep: GO" "repo-researcher 는 웹 스위치를 보지 않는다"
# 꺼졌을 때 물러나는 길 — 조사마다 다르다.
while IFS='|' read -r a want; do
  err="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 bash "$PREP" "$a" 2>&1 >/dev/null)"
  assert_eq "$err" "[spec-distill] web 비활성 — $want" "웹이 꺼졌을 때의 길 — $a"
done <<'WAYS'
open-researcher|open-researcher 를 띄우지 않는다. 레포 질문은 repo-researcher 로 보내고, 웹 질문은 「웹이 꺼져 확인하지 못함」으로 «지금 이해»에 불확실로 적는다.
coverage-mapper|coverage-mapper가 codebase 근거만 사용
blind-spot-prober|blind-spot-prober 자동 생략, inline premortem으로 전환
steelman-builder|steelman 자동 생략, 사용자에게 의심 방향 수동 확인 요청
web-landscape|landscape 생략, codebase 근거만 사용
WAYS
# 모르는 이름 — 띄워도 된다고도, 띄우지 말라고도 하지 않는다.
for a in "" 'no-such' 'coverage-mapper;x' 'coverage-mapper ' 'coverage*' 'doc-critic-web'; do
  rc=0; out="$(prep "$a")" || rc=$?
  assert_eq "$rc:$out" "2:" "모르는 이름 '$a' 에는 판결을 내지 않는다"
done
rc=0; out="$(prep)" || rc=$?; assert_eq "$rc:$out" "2:" "이름이 없으면 판결을 내지 않는다"
rc=0; out="$(prep coverage-mapper open-researcher)" || rc=$?; assert_eq "$rc:$out" "2:" "이름이 둘이면 판결을 내지 않는다"

# ── reviewing-brief: 이 자리에서 스위치를 소비하는 것은 둘이다 ─────────────────────
# ① 탐지 dispatch 의 선택 펜스 — 웹 도구를 가진 doc-critic-web 을 dispatch 하므로 위 루프가
# 스위치 확인 블록을 요구하고, 스위치가 켜지면 웹 없는 doc-critic 으로 내려가는 것은
# test_reviewing_brief_critic_select.sh 가 차가운 셸 실행으로 잰다. ② codex — `codex_review.py start` 가 읽고, 그 집행은
# shared/tests/test_codex_review.py 의 Switches 가 잰다. 프로필의 `web` 은 ① 에만 걸린다. skill 표면은 스위치를 공시해야 한다. 둘 중 하나라도 무너지면 사용자가
# 끈 것과 실제로 꺼진 것이 갈린다.
RB="$SD/skills/reviewing-brief/SKILL.md"
BP="$SD/references/docreview-profiles/brief.md"
if [[ -f "$RB" ]]; then
  grep -qxE 'web:[[:space:]]*true' <<< "$(awk 'NR==1&&$0=="---"{f=1;next} f&&$0=="---"{exit} f' "$BP" 2>/dev/null)" \
    && ok "reviewing-brief: 프로필 brief.md 가 web: true — 탐지 리뷰어가 웹을 쓴다(스위치가 끌 대상이 있다)" \
    || no "reviewing-brief: 프로필 brief.md 에 web: true 가 없다 — 이 자리에서 DISABLE_WEB 은 아무것도 끄지 않는데 공시만 남는다"
  # 파이프로 `grep -q` 에 넘기지 않는다 — `pipefail` 아래서 grep 이 첫 매치에 먼저 끝나면, 그 뒤를 아직
  # 쓰는 awk 가 SIGPIPE(141)로 죽어 매치가 있어도 RED 가 된다. 표식 뒤 본문이 파이프 버퍼(16KB)를
  # 넘자 실제로 그렇게 됐다(13KB 에서는 3/3 통과, 17.7KB 에서 3/3 실패 — 같은 매치). 변수로 받아 잰다.
  after_codex_gate="$(awk '/codex-gate:end/{f=1; next} f' "$RB")"
  case "$after_codex_gate" in
    *'DEVBREW_SPEC_DISTILL_DISABLE_WEB=1'*) ok "reviewing-brief: codex 게이트 fence 밖 표면이 DISABLE_WEB 을 공시한다" ;;
    *) no "reviewing-brief: DISABLE_WEB 공시가 fence 밖 표면에 없다 — 사용자가 끌 수 있다는 사실을 알 경로가 없다" ;;
  esac
fi

# production 전역 — 스크립트와 카운터가 실제로 사라졌다(AC7a).
# tests/·CHANGELOG는 제외: 전자는 부재를 assert하는 층이고 후자는 이력이다(C2).
# shared/settings — scripts/ 에 심볼릭 링크로 실리는 해결자 묶음의 정본 자리(grep -r 은 링크를 따라가지 않는다).
leftover="$(grep -rln 'web_budget\|web_sweep_count\|web_search_count' "$SD" "$REPO_ROOT/shared/settings" \
  --exclude-dir=tests --exclude=CHANGELOG.md 2>/dev/null || true)"
if [[ -z "$leftover" ]]; then
  ok "AC7a: production에 web_budget/카운터 잔존 0"
else
  no "AC7a: production 잔존:"; printf '    %s\n' $leftover
fi
finish

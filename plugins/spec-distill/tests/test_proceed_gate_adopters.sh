#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/*/SKILL.md plugins/spec-distill/skills/*/references/*.md
#
# proceed 게이트 **공통 계약의 채택자 대칭** — `references/proceed-gate.md` 를 채택한
# 모든 skill 이 **자기 표면에** 기계적 검증 앵커를 갖는가.
#
# ── 왜 새 파일인가 (Task 33 fix round 2) ────────────────────────────────────
# 정본 `proceed-gate.md` 의 「검증」 절은 *"**각 skill 표면에** 정지 어휘가 실재하는지를
# grep 이 잰다"* 고 주장하고, `spec-review/SKILL.md` 의 AC19 불릿은 한 걸음 더 나가
# *"기계적 검증 앵커가 거기 산다"* 고 적는다. **둘 다 거짓이었다** 〔실측〕: `턴 종료|다음 턴`
# 을 재는 단언은 리포 전체에 둘뿐이고(`test_conducting_interview_stage.sh` 의 `ci_cat`,
# `test_brief_review_entry.sh` 의 `CI_FILES`) 둘 다 context-build 표면만 본다.
# `spec-review` 의 정지 어휘는 **아무도 재지 않았다** — 계약을 통일해 놓고 그 계약의
# 이행 검증은 한쪽에만 있었던 셈이다.
#
# 그 자리를 기존 `spec-review` 테스트 중 하나에 끼워 넣지 **않은** 이유: 그러면 같은
# 검사가 두 벌 독립 저술되고(interview 쪽 하나 + spec-review 쪽 하나) 스코프 규칙이
# 서로 다른 채로 자유롭게 갈라진다 — **이 결함을 만든 바로 그 구조**다. Task 33 의 산출물이
# "두 게이트가 한 계약을 공유한다"이므로, 그 계약의 이행 검증도 하나여야 하고 대상은
# **열거가 아니라 도출**이어야 한다. 아래는 채택자를 포인터에서 도출하고, 거기에 **정본이
# 이름을 대는 skill** 을 합집합으로 더한다 — 세 번째 skill 이 정본을 채택하면 자동으로 같은
# 요구를 받고, 포인터를 지워도 정본이 이름을 대는 한 대상에서 빠지지 않는다.
#
# interview 쪽은 자기 stage 테스트에도 같은 단언이 있다(AC21(i)/AC22). 중복이지만 출처가
# 다르다 — 그쪽은 *그 stage 의 계약*을, 여기는 *공유 계약의 채택자 대칭*을 잰다. 어느 한쪽이
# 지워져도 다른 쪽이 남는 defense-in-depth 이며, 둘 다 아래와 같은 스코프 규칙을 따른다.
#
# ── 코퍼스 스코프 (F1 위험이 여기에도 그대로 적용된다) ──────────────────────
# **정본 `plugins/spec-distill/references/proceed-gate.md` 를 코퍼스에 넣지 말 것.**
# 그 파일은 계약을 서술하느라 앵커 리터럴(`턴 종료` · `다음 턴` · `polite stop`)을 **그대로
# 담고 있다**. 코퍼스에 들어오면 아래 단언은 정본 하나로 만족되고, 채택 skill 이 자기 옵션 ①
# 문구를 통째로 잃어도 GREEN 이 된다. 각 채택자의 표면은 **그 skill 이 소유한 파일**
# (`skills/<s>/SKILL.md` + `skills/<s>/references/*.md`)로만 구성한다.
#
# "코퍼스를 넓혀 도출로 바꾸라"는 처방은 **부재** 검사의 것이다. 아래는 전부
# **존재** 검사이므로 그 처방을 적용하면 이빨이 0 이 된다. 아래 구조적 가드가
# 그 편집을 막는다.
set -u
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
CANON="$SD/references/proceed-gate.md"
CANON_REF='references/proceed-gate\.md'

. "$REPO_ROOT/shared/tests/assert.sh"
. "$REPO_ROOT/shared/tests/presence_corpus.sh"
. "$REPO_ROOT/shared/tests/adopter_derivation.sh"

# `--emit-scanned` — test_guards_coverage_bidirectional.sh 가 읽는다. 실제로 훑는 것은
# 채택자들의 표면뿐이다(정본은 스캔하지 않는다 — 위 스코프 규칙).
emit_only=0
[ "${1:-}" = "--emit-scanned" ] && emit_only=1

[ -f "$CANON" ] || { [ "$emit_only" -eq 1 ] && exit 0
  no "정본 $CANON 부재 — 채택자 대칭을 잴 대상이 없다"; finish; exit $?; }

# ── 채택자 도출 ─────────────────────────────────────────────────────────────
# "정본을 가리키는 포인터가 그 skill 표면 어딘가에 있는가." spec-review 은 SKILL.md 에서,
# context-build 는 references/finishing.md 에서 가리킨다 — 그래서 둘 다 본다.
#
# 도출 로직 자체는 `shared/tests/adopter_derivation.sh` 정본으로 옮겼다 —
# `test_compression_adopters.sh` 가 같은 골격을 두 번째로 쓰게 되면서 인라인 버전이 그
# 파일과 28줄 바이트 동일 블록을 만들어 `test_no_new_duplication.sh` 를 RED 로 냈다.
#
# **emit 을 이 파일이 한다**(형제 락과 다른 점): 아래 합집합까지 계산한 뒤여야 emit 이
# 실제로 스캔하는 집합과 일치한다. 그래서 헬퍼는 `0` 으로 부르고 emit 은 합집합 뒤에서
# 한다.
derive_reference_adopters "$SD" "$CANON_REF" "$REPO_ROOT" 0
adopters="$ADOPTERS"
scanned="$SCANNED"

# ── 대상 = {포인터에서 도출한 채택자} ∪ {정본이 이름을 대는 skill} ──────────
# 포인터 하나에만 걸린 도출은 **피검자가 자기를 측정 밖으로 빼낼 수 있다**: 리뷰어가
# `spec-review/SKILL.md` 의 정본 포인터 둘을 지우고 돌리자 15/15 가 11/11 GREEN 이
# 됐다 — 그 skill 의 앵커 단언 넷이 RED 도 아니고 «그냥 사라졌다». 아래 하한 2 는 그
# 상태를 못 잡는다: 남은 채택자가 여전히 둘이기 때문이다(하한은 개수이지 구성원이 아니다).
#
# 그래서 두 번째 방향을 더한다: **정본 본문이 이름을 대는 skill.** 그 앵커는 피검자가
# 아니라 정본이 쥐고 있어서, 포인터를 지워도 대상에서 빠지지 않는다. 이것도 열거가
# 아니다 — 후보는 `skills/*/` 라는 **구조**에서 나오고 어느 것이 대상인지는 정본 본문이
# 정한다. 세 번째 skill 이 계약을 채택하고 정본이 그것을 이름 대면 자동으로 들어온다.
canon_named=0
for skill_dir in "$SD"/skills/*/; do
  [ -d "$skill_dir" ] || continue
  sname="$(basename -- "${skill_dir%/}")"
  grep -qF -- "$sname" "$CANON" || continue
  printf '%s' "$adopters" | grep -qxF -- "${skill_dir%/}" && continue
  canon_named=$((canon_named + 1))
  adopters="$adopters${skill_dir%/}
"
  for f in "$skill_dir"SKILL.md "$skill_dir"references/*.md; do
    [ -f "$f" ] && scanned="$scanned$f
"
  done
done
# `--emit-scanned` 는 **합집합 뒤**에 낸다 — 실제로 훑는 것과 같아야 한다. 이 분기가
# 단언보다 «앞»인 것도 계약이다: emit 은 경로만 내야 하고, `ok` 한 줄이 섞이면 그것을
# 읽는 쪽이 경로로 오해한다(실측: 단언을 앞에 두자 `✓ …` 줄이 경로 목록에 섞였다).
if [ "$emit_only" -eq 1 ]; then
  printf '%s' "$scanned" | sed "s|^$REPO_ROOT/||"
  exit 0
fi

[ "$canon_named" -eq 0 ] \
  && ok "합집합: 정본이 이름 대는 skill 중 포인터 도출에 없던 것 0개 (두 방향이 오늘 일치)" \
  || ok "합집합: 포인터를 안 가졌지만 정본이 이름을 대는 skill ${canon_named}개를 대상에 더했다"

n_adopt=0
while IFS= read -r a; do [ -n "$a" ] && n_adopt=$((n_adopt + 1)); done < <(printf '%s' "$adopters")
# 하한이 1 이 아니라 **2** 인 이유: 이 파일이 플러그인 레벨에 사는 근거가 "여러 skill 이
# 공유한다"이기 때문이다. 대상이 1 로 떨어지면 그것은 정상 상태가 아니라 **공유가 끝났다**
# 는 뜻이고, 그때는 정본을 그 skill 밑으로 옮겨야 한다. 기대값을 숫자로 박는 것이 아니라
# **파일의 배치 근거**에서 도출한 하한이다.
#
# **이 하한이 잡는 것과 못 잡는 것을 지금 실제로 잡는 것으로 다시 쓴다.** 하한은
# 개수(cardinality)이지 구성원(membership)이 아니므로, 한 skill 이 포인터를 잃고 다른
# skill 이 얻으면 수는 그대로다. 그 치환을 잡는 것은 하한이 아니라 **위 합집합**이다 —
# 정본이 이름을 대는 skill 은 포인터와 무관하게 대상에 남으므로, 포인터를 지우는 편집은
# 그 skill 의 앵커 단언을 사라지게 하는 대신 그대로 돌게 한다(앵커가 실제로 없으면 RED).
# 정본이 이름을 대지 «않는» skill 은 여전히 자기 포인터에만 걸려 있다.
if [ "$n_adopt" -lt 2 ]; then
  no "채택자 도출 ${n_adopt}개 — 플러그인 레벨 공유 계약인데 채택자가 2 미만이다. 한쪽이 조용히 포인터를 잃었거나(그 skill 이 측정 밖으로 나간다), 애초에 공유가 아니라면 정본을 그 skill 밑으로 옮겨야 한다"
  finish; exit $?
fi
ok "채택자 도출 ${n_adopt}개 (열거 아님 — 정본 포인터에서 도출, 공유 하한 2 충족)"

# ── 이 도출이 재지 **못하는** 것 (알려진 채, 의도적으로 남긴다) ─────────────
#
# 1. **정본이 이름을 대지 않는 skill 은 여전히 자기 포인터에만 걸려 있다.** 합집합의
#    두 번째 방향은 정본 본문이 정하므로, 정본이 한 번도 이름을 대지 않은 채택자는
#    포인터를 지우는 것만으로 대상에서 빠진다. 오늘 그런 채택자는 `intent-sync`
#    였는데, 이 wave 에서 정본이 그것을 이름 대게 고쳐 셋 다 두 방향에 걸린다 — 즉
#    **이 갭은 오늘 비어 있고, 넷째 채택자가 생기면 다시 열린다.** 넷째를 정본이 이름
#    대게 하는 것이 그때의 수정이다.
# 1b. **판정은 리터럴 등장이다.** 정본이 어떤 skill 이름을 «쓰지 말라는 예시»로 적어도
#    그 skill 은 대상이 된다. fail-closed 방향(있는 앵커를 요구)이고 시끄러우므로 남긴다.
# 2. **도출은 리터럴 등장을 셀 뿐 "의도"를 못 읽는다.** skill 표면 어디든
#    `references/proceed-gate.md` 라는 문자열이 있으면 채택자로 등록된다 — HTML 주석 안이든
#    "이렇게 쓰지 말 것" 예시든 마찬가지다. 그 경우 그 skill 은 채택하지도 않은 계약의
#    앵커를 요구받아 **거짓 RED** 를 얻는다. fail-closed 방향이고 시끄러우므로 남긴다.

# ── 구조적 가드 ① 모양: 스캔 대상은 채택 skill 소유 파일뿐 (공용 단언) ──────
# 정본(또는 다른 플러그인 레벨 공유 파일)이 여기 섞이면 아래 존재 단언이 그 파일 하나로
# 만족된다. 그 편집은 그럴듯하므로(부재 락의 처방과 모양이 같다) 주석이 아니라 가드로 막는다.
SCANNED_ARR=()
while IFS= read -r f; do
  [ -n "$f" ] && SCANNED_ARR+=("$f")
done < <(printf '%s' "$scanned")
assert_presence_corpus_skill_owned "채택자 표면" "${SCANNED_ARR[@]+"${SCANNED_ARR[@]}"}"

# 정본이 정말 코퍼스 밖인지 이름으로 한 번 더 확인한다 — 위 case 는 *모양*을 보고, 이것은
# *그 파일*을 본다. 정본이 언젠가 skills/ 아래로 옮겨지면 모양 검사만으로는 못 잡는다.
if printf '%s' "$scanned" | grep -qxF -- "$CANON"; then
  no "코퍼스: 정본($CANON)이 스캔 대상에 들어 있다 — 앵커 리터럴을 담은 파일이라 단언이 그것으로 만족된다"
else
  ok "코퍼스: 정본이 스캔 대상에 없다 (자기 만족 불가)"
fi

# ── 채택자마다: 자기 표면에 기계적 앵커가 실재하는가 ───────────────────────
while IFS= read -r skill_dir; do
  [ -n "$skill_dir" ] || continue
  name="$(basename -- "$skill_dir")"
  files=()
  for f in "$skill_dir/SKILL.md" "$skill_dir"/references/*.md; do
    [ -f "$f" ] && files+=("$f")
  done
  if [ "${#files[@]}" -lt 1 ]; then
    no "$name: 표면 파일 0건 — 도출이 깨졌다"
    continue
  fi

  # 가드 2(AC19) 기계적 레이어: 옵션 ① 의 정지 어휘.
  cc="$(cat "${files[@]}" | grep -cE '턴 종료|다음 턴')"
  [ "$cc" -ge 1 ] \
    && ok "$name: 가드 2 기계적 앵커(정지 어휘) 실재 — ${cc}줄 (자기 표면 ${#files[@]}파일)" \
    || no "$name: 가드 2 기계적 앵커(턴 종료 / 다음 턴)가 자기 표면에 없다 — 정본에 있는 같은 어휘는 계약 서술이지 이 skill 의 앵커가 아니다"

  # 가드 1(AP2): polite stop 금지가 이 skill 어휘로 성립하는가.
  pc="$(cat "${files[@]}" | grep -ciF 'polite stop')"
  [ "$pc" -ge 1 ] \
    && ok "$name: 가드 1 앵커(polite stop 금지) 실재 — ${pc}줄" \
    || no "$name: 가드 1 앵커(polite stop)가 자기 표면에 없다"

  # Step B 의무: 자기 **degrade 채널**을 이름으로 댔는가.
  #
  # 재는 것은 **라벨 있는 절의 존재**이지 채널의 *형태*가 아니다. 형태는 채택자마다 다르고
  # (`brief_review_degradations` 원장 vs 엔진 `fin.json` 의 `advisory[]`·`blocks`) 둘로 일반화하면
  # 둘에 과적합한 정규식이 된다 — 그 검증은 세 번째 채택자가 나와야 형태가 생긴다.
  # 여기서 잡는 것은 정확히 하나, 계약이 두려워한
  # 실패다: 새 채택자가 이 의무를 **해당 없음으로 넘기는 것**. 그때 이 줄이 RED 다.
  # intent-sync 는 원장도 엔진도 없어 채널을 「이 skill 의 채널은」 으로 시작하는 걸음 5 의 한 문장으로 댄다 — 그 몫만 그 글자로 잰다.
  ch='degrade 채널'
  [ "$name" = intent-sync ] && ch='이 skill 의 채널은'
  dc="$(cat "${files[@]}" | grep -cF "$ch")"
  [ "$dc" -ge 1 ] \
    && ok "$name: Step B degrade 채널을 이름으로 댔다 — ${dc}줄" \
    || no "$name: Step B 가 요구하는 degrade 채널 절이 자기 표면에 없다 — 채널이 없다는 사실 자체가 degrade 이므로 '해당 없음'으로 넘길 수 없다"

  # P23: 각 채택자가 자기 표면에 **재결정 규약**을 갖는가.
  #
  # 정본(`proceed-gate.md`)에도 같은 어휘가 있지만 그것은 계약 서술이지 이 skill 의
  # 앵커가 아니다 — 위 코퍼스 규칙(정본은 스캔 대상 아님)이 그대로 적용된다.
  # 재는 것은 «규약을 자기 어휘로 적었는가» 이지 그 문면이 무엇인가가 아니다.
  # 앞 단계의 확정이 하류에서 반증됐을 때 피벗 경로가 그 skill 에 있는지가 요구다.
  rc="$(cat "${files[@]}" | grep -cE '재결정|반증')"
  [ "$rc" -ge 1 ] \
    && ok "$name: P23 재결정 규약 앵커 실재 — ${rc}줄" \
    || no "$name: P23 재결정 규약이 자기 표면에 없다 — 앞 단계의 확정을 뒤집을 근거가 생겨도 이 skill 에는 올릴 자리가 없다"

  # AC35: 정본의 Step B(기타 칸 규칙 포함)가 이 skill 의 게이트에 실제로 «읽혀» 들어오는가.
  # 정본을 이름으로만 가리키는 skill 은 정본의 규칙을 받지 못한다 — 정확한 Read 줄 한 줄을 요구한다.
  rl="$(cat "${files[@]}" | grep -cxF 'Read ${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md')"
  [ "$rl" -ge 1 ] \
    && ok "$name: 정본을 읽는 Read 줄 실재 — ${rl}줄" \
    || no "$name: 정본 proceed-gate.md 를 읽는 \`Read \${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md\` 줄이 자기 표면에 없다 — 정본의 새 규칙이 이 게이트에 닿지 않는다"
done < <(printf '%s' "$adopters")


# ── 넘김 표 ↔ 채택자 게이트 꼴 ──────────────────────────────────────────────
# 정본 `## 넘김 표` 의 행마다 «게이트 주인» 칸의 skill 표면에 «게이트 꼴» 칸이 말하는 꼴의
# 앵커가 있는가. 꼴은 하나다 — 이어 가는 게이트(승인하면 같은 턴에 다음 skill 을 부른다).
# 게이트가 아닌 넘김(로드맵 잡기 → 리더)은 주인이 없다. 표만 고치고 skill 을 안 고치거나,
# skill 만 고치고 표를 안 고친 넘김이 여기서 RED 가 된다. 모델이 실제로 같은 턴에 부르는지는
# 재지 못한다 — 글자 앵커뿐이다.
# 주인 표면은 위 채택자 표면과 같은 규칙이다(정본은 코퍼스가 아니다).
HT="$(awk '/^## 넘김 표/{f=1; next} f && /^## /{exit} f' "$CANON")"
if [ -z "$HT" ]; then
  no "정본에 ## 넘김 표 가 없다 — 넘김마다의 게이트 꼴을 잴 표가 없다"
else
  # 칸은 셋 — 넘김 · 게이트 주인 · 게이트 꼴. 압축 꼴의 `/compact` 칸은 없다(AC2).
  hdr="$(printf '%s\n' "$HT" | grep -E '^\| *넘김 *\|' | head -n 1 | tr -d ' ')"
  [ "$hdr" = "|넘김|게이트주인|게이트꼴|" ] \
    && ok "넘김 표: 칸이 셋 — 넘김 · 게이트 주인 · 게이트 꼴" \
    || no "넘김 표: 머리가 「| 넘김 | 게이트 주인 | 게이트 꼴 |」 가 아니다 — 지금: ${hdr}"
  printf '%s' "$HT" | grep -qF '/compact' \
    && no "넘김 표: \`/compact\` 가 남았다 — 압축 꼴의 칸이나 값이 되살아났다(AC2)" \
    || ok "넘김 표: \`/compact\` 칸 · 값이 없다 (양성 짝: 위 머리 단언)"
  rows="$(printf '%s\n' "$HT" | grep -E '^\| ' | grep -vE '^\| *넘김 *\||^\|[- |]+\|$')"
  forms_all="$(printf '%s\n' "$rows" | awk -F'|' '{print $4}')"
  n_rows="$(printf '%s\n' "$rows" | grep -c .)"
  n_cont="$(printf '%s\n' "$forms_all" | grep -cF '이어 가는 게이트')"
  n_none="$(printf '%s\n' "$forms_all" | grep -cF '게이트 아님')"
  assert_eq "$n_cont" "5" "넘김 표: 꼴 값이 「이어 가는 게이트」 인 행이 다섯"
  assert_eq "$n_none" "1" "넘김 표: 꼴 값이 「게이트 아님」 인 행이 하나"
  assert_eq "$n_rows" "$((n_cont + n_none))" "넘김 표: 꼴 값은 「이어 가는 게이트」 · 「게이트 아님」 뿐이다(행 ${n_rows}개)"
  # 칸 번호에 기대지 않게 절 전체에서 찾는다 — 칸이 밀려도 지운 꼴 이름이 남으면 잡힌다.
  printf '%s' "$HT" | grep -qF '압축 게이트' \
    && no "넘김 표: 「압축 게이트」 가 남았다 — 지운 꼴이다(AC2)" \
    || ok "넘김 표: 게이트 꼴 값과 절 글에 「압축 게이트」 가 없다 (양성 짝: 위 이어 가는 게이트 행 다섯)"
  owners=""
  cont_pairs=""   # 이어 가는 행의 「주인<TAB>다음 단계」 — 역방향 라벨 대조가 읽는다
  while IFS= read -r row; do
    [ -n "$row" ] || continue
    owner="$(printf '%s' "$row" | awk -F'|' '{print $3}' | tr -d '` ')"
    form="$(printf '%s' "$row" | awk -F'|' '{print $4}')"
    # 다음 단계 이름 — 넘김 칸의 「→ 」 뒤에서 괄호 풀이를 뗀 것(행 단위로 라벨을 도출한다)
    next="$(printf '%s' "$row" | awk -F'|' '{print $2}' | sed -e 's/^.*→ *//' -e 's/ *(.*$//' -e 's/ *$//')"
    [ -n "$owner" ] && [ "$owner" != "—" ] || continue
    owners="${owners}${owner}
"
    odir="$SD/skills/${owner}"
    if [ ! -d "$odir" ]; then
      no "넘김 표: 게이트 주인 「${owner}」 의 skill 폴더가 없다"
      continue
    fi
    ofiles=()
    for f in "$odir/SKILL.md" "$odir"/references/*.md; do
      [ -f "$f" ] && ofiles+=("$f")
    done
    surf="$(cat "${ofiles[@]}")"
    if printf '%s' "$form" | grep -qF '이어 가는 게이트'; then
      miss=""
      printf '%s' "$surf" | grep -qF '이어 가는 게이트' || miss="${miss} 「이어 가는 게이트」"
      printf '%s' "$surf" | grep -qF "이어서 ${next}" || miss="${miss} 이 행의 라벨 「이어서 ${next}」"
      printf '%s' "$surf" | grep -F '부르지 않' | grep -F '설명만 하고 끝내' | grep -qF 'polite stop' || miss="${miss} 「부르지 않고 설명만 하고 끝내면 polite stop」"
      cont_pairs="${cont_pairs}${owner}	${next}
"
      # 행이 「리더를 쓸 수 없는 레포면 다음 단계가 「X」」 라고 적었으면 그 이름의 라벨도 이 행의 것이다.
      alt="${form#*리더를 쓸 수 없는 레포면 다음 단계가 「}"
      if [ "$alt" != "$form" ]; then
        alt="${alt%%」*}"
        printf '%s' "$surf" | grep -qF "이어서 ${alt}" || miss="${miss} 리더를 쓸 수 없는 레포의 라벨 「이어서 ${alt}」"
        cont_pairs="${cont_pairs}${owner}	${alt}
"
      fi
      printf '%s' "$surf" | grep -E '같은 턴에' | grep -qF '부른다' || miss="${miss} 「같은 턴에 … 부른다」"
      printf '%s' "$surf" | grep -qE '부르지 않고 사유( 한 줄)? · ' || miss="${miss} 「부르지 않고 사유( 한 줄)? · 」"
      [ -z "$miss" ] \
        && ok "${owner}: 넘김 표의 이어 가는 게이트 앵커가 표면에 있다" \
        || no "${owner}: 넘김 표가 이어 가는 게이트라는데 표면에 없다 —${miss}"
    fi
  done <<EOF_ROWS
$rows
EOF_ROWS
  # 역방향(라벨) — 주인 표면의 「이어서 <이름>」 라벨마다 그 주인 · 그 다음 단계의 이어 가는 행이 표에 있어야 한다.
  # 표에서 한 행을 지우거나 다음 단계를 바꾸고 skill 은 그대로 둔 넘김이 여기서 RED 가 된다.
  # 둘째 질문이 뜰 때의 일반 이름 「이어서 다음 단계로」 는 단계를 가리키지 않으므로 이 대조에서 뺀다 —
  # 대신 아래 짝 확인이 그 이름이 둘째 질문 문단 안에서만 쓰이는지 본다.
  lab_owners=""
  pair_seen=" "
  for o in $(printf '%s' "$owners" | sort -u); do
    odir="$SD/skills/${o}"; [ -d "$odir" ] || continue
    labs="$(cat "$odir/SKILL.md" "$odir"/references/*.md 2>/dev/null | grep -oE '「[^」]*이어서 [^」]*」' | sed -e 's/^「[^」]*이어서 //' -e 's/」$//' | sort -u)"
    # 짝 확인 — 「이어서 다음 단계로」 가 나오는 문단은 둘째 질문 문단(「다음 단계 갈래」 또는 「둘째 질문」 을 담은 문단)이다.
    gin=0; gout=0
    for f in "$odir/SKILL.md" "$odir"/references/*.md; do
      [ -f "$f" ] || continue
      pair_out="$(awk 'BEGIN{RS=""} index($0,"이어서 다음 단계로"){ if (index($0,"다음 단계 갈래") || index($0,"둘째 질문")) i++; else o++ } END{printf "%d %d", i+0, o+0}' "$f")"; pair_rc=$?
      if [ "$pair_rc" -ne 0 ] || ! printf '%s' "$pair_out" | grep -Eqx '[0-9]+ [0-9]+'; then
        no "${o}: 짝 확인 awk 가 실패했다(rc ${pair_rc}, 출력 「${pair_out}」) — ${f}"; gout=$((gout + 1)); continue
      fi
      read -r pi po_ <<<"$pair_out"
      gin=$((gin + pi)); gout=$((gout + po_))
    done
    # 양성 짝 — 둘째 질문이 실제로 뜨는 두 skill 은 그 이름을 둘째 질문 문단에 적어야 한다(0 이면 아래 「밖에 없다」 가 공허하다).
    # 두 skill 이 이 루프에 들었는지는 루프 뒤에서 따로 센다 — 표에서 행이 빠지거나 폴더가 없으면 이 갈래가 돌지 않는다.
    case "$o" in
      intent-sync|context-build)
        pair_seen="${pair_seen}${o} "
        [ "$gin" -ge 1 ] \
          && ok "${o}: 「이어서 다음 단계로」 가 둘째 질문 문단에 있다 (양성 짝: ${gin}문단)" \
          || no "${o}: 둘째 질문 문단에 「이어서 다음 단계로」 가 없다 — 아래 「밖에 없다」 확인이 공허하다" ;;
    esac
    [ "$gout" -eq 0 ] \
      && ok "${o}: 「이어서 다음 단계로」 가 둘째 질문 문단 밖에 없다 (안: ${gin}문단)" \
      || no "${o}: 「이어서 다음 단계로」 가 둘째 질문 문단 밖 ${gout}문단에 있다 — 단계를 가리키지 않는 이름은 둘째 질문이 뜰 때만 쓴다"
    while IFS= read -r lab; do
      [ -n "$lab" ] || continue
      [ "$lab" = "다음 단계로" ] && continue
      [ "$lab" = "…" ] && continue   # 「확정하고 이어서 …」 는 이름들을 줄여 부르는 자리표다(finishing.md 전이 문장) — 다음 단계를 가리키지 않는다
      lab_owners="${lab_owners}${o}
"
      hit=""
      while IFS='	' read -r po pn; do
        [ "$po" = "$o" ] || continue
        case "$lab" in "$pn"*) hit=1 ;; esac
      done <<EOF_PAIRS
$cont_pairs
EOF_PAIRS
      [ -n "$hit" ] \
        && ok "${o}: 라벨 「이어서 ${lab}」 에 맞는 이어 가는 행이 표에 있다" \
        || no "${o}: 라벨 「이어서 ${lab}」 이 있는데 넘김 표에 그 다음 단계의 이어 가는 행이 없다 — 표와 skill 의 게이트 꼴이 갈라졌다"
    done <<EOF_LABS
$labs
EOF_LABS
  done
  while IFS= read -r co; do
    [ -n "$co" ] || continue
    printf '%b' "$lab_owners" | grep -qxF -- "$co" \
      && ok "양성 대조: ${co} 표면에서 「이어서 <이름>」 라벨을 하나 이상 뽑았다" \
      || no "양성 대조: ${co} 표면에서 「이어서 <이름>」 라벨을 하나도 못 뽑았다 — 이 주인의 역방향 대조가 공허하다"
  done < <(printf '%s' "$cont_pairs" | cut -f1 | sort -u)
  for o in intent-sync context-build; do
    case "$pair_seen" in
      *" ${o} "*) ok "${o}: 둘째 질문 양성 짝을 확인했다(넘김 표의 주인 루프에 들었다)" ;;
      *) no "${o}: 둘째 질문 양성 짝이 돌지 않았다 — 넘김 표에 행이 없거나 skill 폴더가 없다" ;;
    esac
  done
  # 역방향 — 정본을 채택한 skill 은 넘김 표에 자기 행이 있어야 한다.
  while IFS= read -r a; do
    [ -n "$a" ] || continue
    an="$(basename -- "$a")"
    printf '%s' "$owners" | grep -qxF -- "$an" \
      && ok "${an}: 넘김 표에 행이 있다" \
      || no "${an}: 정본을 채택했는데 넘김 표에 행이 없다 — 이 skill 의 넘김이 어느 꼴인지 표가 말하지 않는다"
  done < <(printf '%s' "$adopters")
fi

# ── 정본 자체 — 이어 가는 게이트가 Step B 의 유일한 꼴이다 ───────────────────
# 위 채택자 단언과 달리 대상이 정본 파일 하나다(채택자 코퍼스에 넣는 것이 아니다).
CF="$(tr '\n' ' ' < "$CANON" | tr -s ' ')"
para_of() { awk -v m="$1" 'BEGIN{RS=""} index($0,m)==1{print; exit}' "$CANON" | tr '\n' ' ' | tr -s ' '; }
assert_contains "$CF" '「이어서 다음 단계로」' "정본(AC3): 둘째 질문이 뜰 때 첫 선택지 이름이 「이어서 다음 단계로」"
assert_not_contains "$CF" '이 꼴에는 둘째 질문이 없다' "정본(AC3): 이어 가는 게이트가 둘째 질문을 막지 않는다 (양성 짝: 위 단언)"
assert_not_contains "$CF" '압축 게이트' "정본(AC2): 압축 게이트 꼴이 없다 (양성 짝: 아래 이어 가는 게이트 문단)"
assert_not_contains "$CF" '선택지 넷' "정본(AC2): 선택지 넷 꼴이 없다 (양성 짝: 아래 이어 가는 게이트 문단)"
assert_eq "$(grep -cxF '### 가드 2 — 명령 노출 뒤 조기 진행 금지 (AC19)' "$CANON")" "1" "정본: 가드 2 제목이 「명령 노출 뒤 조기 진행 금지 (AC19)」"
assert_not_contains "$CF" 'cross-compact' "정본: 가드 2 의 옛 이름 「cross-compact」 가 없다 (양성 짝: 위 제목 단언)"
CONT="$(para_of '**이어 가는 게이트 — 선택지 셋.**')"
[ -n "$CONT" ] && ok "정본(양성): 이어 가는 게이트 문단을 읽었다" || no "정본: 「**이어 가는 게이트 — 선택지 셋.**」 문단이 없다 — 아래 단언이 공허하다"
assert_contains "$CONT" '후속 질문' "정본: 이어 가는 게이트 문단이 「수정 필요」 를 정의한다 — 후속 질문으로 갈라진다"
assert_contains "$CONT" '상태를 보존' "정본: 이어 가는 게이트 문단이 「멈춤」 을 정의한다 — 상태를 보존하고 끝낸다"
assert_contains "$CF" '부르지 않고 사유' "정본(Review Focus 5): 부르지 못하면 부르지 않고 사유를 보인다"
# Review Focus 1 — 기타 칸에 맥락 압축을 뜻하는 말을 적으면 「/new 후」 처럼 두 줄을 내지 않고 다시 묻는다.
# 정본에서 「`/new` 후」 를 담은 문단들(기타 칸 문단 포함, 여럿이다) 가운데 한 문장 안에서 잰다 — 「불분명」 · 「다시 묻는다」 는
# 「맥락 압축」 과 «같은 문장»에 있어야 한다. 같은 문단의 「그 밖에 불분명하면 다시 묻는다」 가 대신 만족시키지 못하게.
OTHER="$(awk 'BEGIN{RS=""} index($0,"`/new` 후"){ gsub(/\n/," "); n=split($0,s,/\. /); for(i=1;i<=n;i++) if (index(s[i],"맥락 압축") && index(s[i],"불분명") && index(s[i],"다시 묻는다")) c++ } END{print c+0}' "$CANON")"
[ "$OTHER" -ge 1 ] \
  && ok "정본(Review Focus 1): 기타 칸 문단이 「\`/new\` 후」 와 함께 맥락 압축을 뜻하는 말은 불분명한 말로 보고 다시 묻는다고 적는다" \
  || no "정본(Review Focus 1): 「\`/new\` 후」 기타 칸 문단에 「맥락 압축」 · 「불분명」 · 「다시 묻는다」 를 함께 담은 문장이 없다"
assert_not_contains "$CF" '`/compact` 후' "정본: 기타 칸 「\`/compact\` 후」 갈래가 없다 (양성 짝: 위 기타 칸 단언)"

finish

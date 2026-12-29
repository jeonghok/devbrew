#!/usr/bin/env bash
# guards: plugins/spec-distill/references/research-claims.md plugins/spec-distill/skills/context-build/references/research.md plugins/spec-distill/skills/context-build/references/steelman.md plugins/spec-distill/agents/steelman-builder.md plugins/spec-distill/scripts/research_prep.sh
#
# 조사 주장 계약이 **경로가 아니라 내용으로** 조사 dispatch 마다 배달되는가, 그리고 정본과 사본이
# 갈라지지 않는가. 설치본에서 계약 파일은 플러그인 캐시(사용자 cwd 밖)에 있어 subagent 의 Read 가
# 권한 거부되고, 그러면 agent 는 계약 없이 판정하면서 orchestrator 는 그것을 모른다.
# 구조는 형제 `test_dispatch_profile_inline.sh` 를 상속한다(같은 문제를 이미 네 축으로 잰다).
#
#   A  research.md `## 조사 주장 계약` 절 산문(펜스 밖)에 body-unique 문구
#   B  양의 짝 — 슬롯 `<claims_contract>${CLAIMS_CONTRACT}</claims_contract>` 가 research.md 와 steelman.md 의 조사 dispatch 마다 있다
#   C  조사마다 부름 틀 앞에 `research_prep.sh <그 조사>` 를 부르는 펜스가 있고, 절이 SKIP 이면 띄우지 않는다고 말한다
#   X  그 펜스들을 차가운 셸에서 실행 — 실제 루트면 GO 와 계약 전문 블록(rc 0), 계약을 읽지 못하는 루트면
#      rc 1 이고 블록이 없으며 조사마다 자기 물러나는 길을 말한다
#   D  정합 — 정본의 필드 이름 집합 == steelman-builder 사본의 것 (집합 등호)
#   E  `fail-closed` 값의 회귀 감지 — 처분 락은 어휘만 보고 값을 단언하지 않는다. 필드 등호
#      (부분 문자열이 아니다) + 그 줄의 `fail-(open|closed)` 토큰이 정확히 하나임을 함께 잰다
#      (필드 등호만으로는 `disclosure=` 뒤에 반대 값을 이어붙여도 안 잡힌다)
# 실제 agent 는 부르지 않는다.
#
# 알려진 한계(축 A): `assert_contains` 는 순수 문자열 포함 검사라, PHRASE 리터럴을 그대로 두고
# 바로 뒤에 그 원칙을 부정하는 절을 이어붙이는 변이(표기 유지·의미만 반전 — 예:
# "...싣는다는 문구는 이제 무시하고 실제로는 경로 문자열만 싣는다")는 잡지 못하고 green 으로
# 남는다(실측). 펜스 자체(C·X)가 그 절의 실제 동작을 재므로 실행 경로는 여전히 커버되지만,
# 산문이 자기모순으로 갈라지는 것은 이 락이 아니라 사람 리뷰(문서 리뷰)의 몫이다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
RES="$SD/skills/context-build/references/research.md"
STEEL="$SD/skills/context-build/references/steelman.md"
CANON="$SD/references/research-claims.md"
COPY="$SD/agents/steelman-builder.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/references/research-claims.md"
  echo "plugins/spec-distill/skills/context-build/references/research.md"
  echo "plugins/spec-distill/skills/context-build/references/steelman.md"
  echo "plugins/spec-distill/agents/steelman-builder.md"
  echo "plugins/spec-distill/scripts/research_prep.sh"
  exit 0
fi

. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/sd-claims.XXXXXX")" || { echo "scratch 생성 실패" >&2; exit 1; }
[ -n "$SCRATCH" ] && [ -d "$SCRATCH" ] || { echo "scratch 가 유효한 디렉토리가 아니다" >&2; exit 1; }
trap 'rm -rf "$SCRATCH"' EXIT

PHRASE='경로가 아니라 **계약 파일의 내용**을 싣는다'
SLOT='<claims_contract>${CLAIMS_CONTRACT}</claims_contract>'
SLOT2='<open_decisions>${OPEN_DECISIONS}</open_decisions>'

section() {   # section <파일> <제목 정규식> → 그 `## ` 절 본문(다음 `## ` 직전까지, 펜스 인식)
  SEC="$2" awk '
    !on && $0 ~ ("^## " ENVIRON["SEC"]) {on=1; next}
    on && /^```/ {fence=!fence}
    on && !fence && /^## / {exit}
    on
  ' "$1"
}
prose_of() { awk '/^```/ {f=!f; next} !f' <<<"$1"; }
fence_calling() {   # fence_calling <조사> <파일> → research_prep.sh <조사> 를 부르는 ```bash 펜스 본문
  CALL="bash \"\$SD/scripts/research_prep.sh\" $1" awk '
    !b && /^```bash$/ {b=1; buf=""; hit=0; next}
    b && /^```$/ {if (hit) printf "%s", buf; b=0; next}
    b {buf = buf $0 "\n"; if ($0 == ENVIRON["CALL"]) hit=1}' "$2"
}
# YAML 키 이름 집합 — 펜스 안 `키:` 줄에서. 리스트 접두 `- ` 를 허용한다.
keys_of() {   # keys_of <파일> <블록 시작 정규식> <블록 끝 정규식>
  awk -v s="$2" -v e="$3" '$0 ~ s {f=1; next} f && $0 ~ e {f=0} f' "$1" \
    | sed -nE 's/^[[:space:]]*-?[[:space:]]*([a-z_]+):.*/\1/p' | sort -u
}

SEC="$(section "$RES" '조사 주장 계약')"
lines_sec="$(printf '%s\n' "$SEC" | grep -c . || true)"
if [ "${lines_sec:-0}" -ge 8 ]; then
  ok "절을 잘랐다 (${lines_sec}줄 — 아래 절 단언이 공허하지 않다)"
else
  no "\`## 조사 주장 계약\` 절을 못 잘랐다 (${lines_sec:-0}줄) — 아래 단언이 공허하다"
fi

# A — 산문에만 산다.
assert_contains "$(prose_of "$SEC")" "$PHRASE" \
  "A: 절 산문이 \`\${CLAIMS_CONTRACT}\` 에 경로가 아니라 계약 파일의 내용을 싣는다고 말한다 (body-unique)"

# A2 — `${OPEN_DECISIONS}` 렌더 형식(최종 리뷰 M-4). 조사 dispatch 들이 같은 슬롯을 싣는데 무엇을 어떤 모양으로
#      싣는지 정한 자리가 없으면 해결된 결정까지 실리거나(장치가 닫힌 결정에 `decides` 를 단다) id 없는
#      문장이 실린다. 열린 것만 · id 형식을 한 리터럴로 문다(`resolved` 로 바꾸면 사라진다). 평탄화해 재줄바꿈에 관용.
assert_contains "$(prose_of "$SEC" | tr '\n' ' ' | tr -s ' ')" '`${OPEN_DECISIONS}` 에는 `open_decisions[]` 중 `status: open` 인 것만 한 줄에 하나씩 `OQ<n>: <한 줄>` 로 싣는다' \
  "A2: 절 산문이 \`\${OPEN_DECISIONS}\` 의 렌더 형식(열린 것만 · OQ<n>: <한 줄>)을 정의한다"

# B — 양의 짝: 슬롯 개수. research.md 4(coverage-mapper · blind-spot-prober · repo-researcher · open-researcher) + steelman.md 1.
n_sk="$(grep -oF "$SLOT" "$RES" | wc -l | tr -d ' ')"
n_st="$(grep -oF "$SLOT" "$STEEL" | wc -l | tr -d ' ')"
assert_eq "$n_sk" "4" "B: research.md 의 \`claims_contract\` 슬롯이 4개 (coverage-mapper · blind-spot-prober · repo-researcher · open-researcher)"
assert_eq "$n_st" "1" "B: steelman.md 의 \`claims_contract\` 슬롯이 1개"
m_sk="$(grep -oF "$SLOT2" "$RES" | wc -l | tr -d ' ')"
m_st="$(grep -oF "$SLOT2" "$STEEL" | wc -l | tr -d ' ')"
assert_eq "$m_sk" "4" "B: research.md 의 \`open_decisions\` 슬롯이 4개 (coverage-mapper · blind-spot-prober · repo-researcher · open-researcher; 계약만 있고 결정 목록이 없으면 decides 를 채울 수 없다)"
assert_eq "$m_st" "1" "B: steelman.md 의 \`open_decisions\` 슬롯이 1개"

# F — 결정 연결 형식 넷과 레포 주장의 RC 상시 탑재(최종 리뷰 I-4). 정본이 말하지 않으면 계약을
#     받은 장치가 닿는 결정 없는 레포 주장을 `[→ 없음]` 으로 내려 RC 를 잃는다. 줄바꿈에 관용하도록
#     평탄화하고, 리터럴에 극성(「항상 … 싣는다」)과 짝(「웹 주장만 쓴다」)을 함께 문다.
CANON_FLAT="$(tr '\n' ' ' < "$CANON" | tr -s ' ')"
# AC5 — 인덱스만 읽고 판정하는 것의 금지와 그 출처. 삭제·반전이 다른 축에 안 보여 여기서 문다(qg iter 1).
assert_contains "$CANON_FLAT" '## 판정 전에 구현을 읽는다 > 인덱스·레지스트리·목차·description 필드만 읽고 판정하지 말 것. **구현을 읽어라.**' \
  "AC5: 인덱스만 읽기 금지 + 구현을 읽으라는 지시"
assert_contains "$CANON_FLAT" 'docs/archive/interview/2026-07-12-project-init-audit-interview.md' \
  "AC5: 출처 인용 경로"
assert_contains "$CANON_FLAT" 'subagent 가 낸 `id` 는 **임시값**이다 — orchestrator 가 V1 에서 컨텍스트 쌓기 전역 순번으로 다시 붙이고, 그 번호만 payload · audit 에 실린다.' \
  "규칙 4: RC id 의 발급 주체는 orchestrator(V1) — subagent 의 id 는 임시값"
assert_contains "$CANON_FLAT" '레포 `[RC<n> → OQ<n>]` · `[RC<n> → 없음]`, 웹 `[→ OQ<n>]` · `[→ 없음]`' \
  "F: 정본이 결정 연결 형식 넷(레포 둘 · 웹 둘)을 댄다"
assert_contains "$CANON_FLAT" '**레포 주장은 연결 안에 항상 `RC<n>` 을 싣는다** — 닿는 결정이 없어도 `[RC<n> → 없음]` 이고, `[→ …]` 는 웹 주장만 쓴다' \
  "F: 정본이 레포 주장의 RC 상시 탑재와 웹 전용 형식을 못 박는다"

# C — 조사마다 부름 틀 앞에 그 조사 이름으로 부르는 펜스가 하나씩 있다. 펜스 본문은 $SCRATCH/<조사>.sh 로 뜬다.
AGENTS="repo-researcher open-researcher coverage-mapper blind-spot-prober steelman-builder"
doc_of() { [ "$1" = steelman-builder ] && printf '%s' "$STEEL" || printf '%s' "$RES"; }
for a in $AGENTS; do
  doc="$(doc_of "$a")"; call="bash \"\$SD/scripts/research_prep.sh\" $a"
  fence_calling "$a" "$doc" > "$SCRATCH/$a.sh"
  assert_eq "$(grep -cxF "$call" "$SCRATCH/$a.sh")" "1" "C: ${a} 의 조사 준비 펜스가 하나다"
  bash -n "$SCRATCH/$a.sh" || no "C: ${a} 의 펜스 문법이 깨졌다"
  at="$(grep -nxF "$call" "$doc" | head -1 | cut -d: -f1)"; ag="$(grep -nF "subagent_type: \"spec-distill:$a\"" "$doc" | head -1 | cut -d: -f1)"
  [ -n "$at" ] && [ -n "$ag" ] && [ "$at" -lt "$ag" ] && ok "C: ${a} 의 펜스가 부름 틀보다 앞에 있다" || no "C: ${a} 의 펜스가 없거나 부름 틀 뒤에 있다(펜스 ${at:-없음} · 틀 ${ag:-없음})"
done
SEC_FLAT="$(prose_of "$SEC" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$SEC_FLAT" '`research-prep: SKIP` — **그 장치를 dispatch 하지 않는다**' "C: 절이 SKIP 이면 dispatch 하지 않는다고 말한다"
assert_contains "$SEC_FLAT" '컨텍스트 쌓기는 계속하되 그 차원을 자동으로 닫지 않' "C: 계약을 읽지 못해도 컨텍스트 쌓기는 계속하고 그 차원을 닫지 않는다"

# D — 정합: 정본과 사본의 필드 이름 집합이 **집합 등호**.
#     ⊇ 하나만 요구하면 사본이 `decides`·`id` 를 빠뜨려도 green 이고, 그 방향이 바로 이 축의
#     근거로 인용한 「한쪽만 고치는」 결함이다.
#     정규식을 한 문자열에 콜론으로 패킹하지 않는다 — 정규식 자체가 `:` 를 담아 구분자와
#     충돌하고, 그 충돌은 조용하지 않지만 **엉뚱하게** 터진다: 실측에서 `s_re` 가 `^evidence`
#     로 잘리고 `e_re` 가 `$:^repo_claims:$` 가 되어 awk 가 「정규식 구문 오류」로 죽었다.
#     블록마다 명시 호출한다.
cmp_block() {   # cmp_block <라벨> <시작 정규식> <끝 정규식>
  local blk="$1" s_re="$2" e_re="$3" k_canon k_copy
  k_canon="$(keys_of "$CANON" "$s_re" "$e_re")"
  k_copy="$(keys_of "$COPY" "$s_re" "$e_re")"
  if [ -z "$k_canon" ] || [ -z "$k_copy" ]; then
    no "D($blk) 양성대조: 키 집합 도출이 비었다 (정본='$k_canon' 사본='$k_copy') — 아래 등호가 공허하다"
  else
    ok "D($blk) 양성대조: 정본 $(printf '%s\n' "$k_canon" | grep -c .)키 · 사본 $(printf '%s\n' "$k_copy" | grep -c .)키 도출"
  fi
  assert_eq "$k_copy" "$k_canon" "D($blk): 정본과 사본의 필드 이름 집합이 같다 (집합 등호 — ⊇ 로는 사본의 누락을 못 잡는다)"
}
# 시작·끝 정규식에 `$` 앵커를 쓰지 않는다 — 정본의 `evidence:` 줄에는 정렬 공백과 주석이 붙어
# 있어 `^evidence:$` 가 매치하지 않는다(실측: 그 앵커로는 정본 쪽 도출이 통째로 비었다).
# `^evidence:` · `^repo_claims:` 는 두 파일에서 각각 정확히 한 줄만 매치하고(실측), 여는 펜스는
# ```yaml 이라 `^```$` 는 닫는 펜스만 잡는다.
cmp_block evidence    '^evidence:'    '^repo_claims:'
cmp_block repo_claims '^repo_claims:' '^```$'
# 신설 필드 둘이 실제로 그 집합에 있는지 — 등호만 요구하면 둘 다 빠져도 green 이다.
for f in decides id; do
  grep -qE "^[[:space:]]*-?[[:space:]]*${f}:" "$CANON" \
    && ok "D: 정본에 신설 필드 \`$f\`" || no "D: 정본에 신설 필드 \`$f\` 부재 (등호가 둘 다 빠진 채로 성립할 수 있다)"
done

# E — `fail-closed` 값의 회귀 감지. 처분 락(`test_dispatch_disposition.sh` 축 A④)은
#     `consumer=(\S+)\s+·\s+fail-(open|closed)(?:\s+·\s+disclosure=(.+?))?` 로 필드를
#     구분자 ` · ` 로 나눠 어휘만 검증하고 그 파일이 스스로 「값이 저자 손에 있는 한 축 B 급
#     이빨은 이 축에서 나오지 않는다」고 공시한다. 이 축은 그 값을 여기서 못 박는다 — **부분
#     문자열이 아니라 필드 등호**로: 같은 구분자로 나눠 `fail-` 로 시작하는 필드를 골라 그
#     값이 정확히 `fail-closed` 인지 비교한다. 그것만으로는 부족하다 — `disclosure=` 필드
#     뒤에 반대 절(`... (교정: 실제 구현은 fail-open 이다)`)을 이어붙여도 `fail-` 필드 자체는
#     `fail-closed` 그대로라 필드 등호를 통과한다(리뷰 실측). 그래서 그 줄 전체에서
#     `fail-(open|closed)` 토큰이 **정확히 하나**인지를 별도로 잰다 — 이어붙은 반대 값은
#     토큰을 둘로 늘린다. 대상은 «계약 슬롯을 싣는 dispatch» 로 도출한다 — 자리 목록을
#     리터럴로 열거하지 않는다.
SEP='**처분** — '
disp_total=0; disp_field_eq=0; disp_single_token=0
for f in "$RES" "$STEEL"; do
  while IFS= read -r ln; do
    disp_total=$((disp_total + 1))
    after="${ln#*"$SEP"}"
    faildir_field="$(printf '%s\n' "$after" | awk -F' · ' '{for (i=1;i<=NF;i++) if ($i ~ /^fail-/) print $i}')"
    [ "$faildir_field" = "fail-closed" ] && disp_field_eq=$((disp_field_eq + 1))
    n_tok="$(grep -oE 'fail-(open|closed)' <<<"$ln" | wc -l | tr -d ' ')"
    [ "$n_tok" = "1" ] && disp_single_token=$((disp_single_token + 1))
  done < <(grep -nE '^\s*(//|#)?\s*\*\*처분\*\*\s+—' "$f" | cut -d: -f2- )
done
if [ "$disp_total" -ge 3 ]; then
  ok "E 양성대조: 두 파일에서 처분 앵커 ${disp_total}건 도출 (아래 등식이 공허하지 않다)"
else
  no "E 양성대조: 처분 앵커 도출이 ${disp_total}건 — 3 미만이면 아래 등식이 공허하다"
fi
assert_eq "$disp_field_eq" "$disp_total" \
  "E: 이 자리의 처분 앵커 전부가 fail-closed (필드 등호 — \`consumer=... · fail-<값> · disclosure=...\` 로 나눈 <값> 자체를 비교, 부분 문자열이 아니다)"
assert_eq "$disp_single_token" "$disp_total" \
  "E: 각 처분 줄에 \`fail-(open|closed)\` 토큰이 정확히 하나 (둘 이상이면 뒤에 반대 값을 이어붙인 것 — 필드 등호만으로는 못 잡는다)"

# X — 실행. 문구가 있다는 것과 그 문구가 **돌아간다**는 것은 다른 사실이다.
BAD="$SCRATCH/pr bad"; mkdir -p "$BAD/scripts" "$BAD/references"
cp "$SD/scripts/research_prep.sh" "$BAD/scripts/"; cp "$SD/references/fresh-evidence.md" "$BAD/references/"
run_fence() {   # run_fence <셸> <조사> <플러그인 루트> [스위치 값] → $SCRATCH/x.{out,err}, 종료 코드는 $rc
  rc=0
  ( cd "$SCRATCH" && env -i PATH=/usr/bin:/bin HOME="$SCRATCH" CLAUDE_PLUGIN_ROOT="$3" ${4:+DEVBREW_SPEC_DISTILL_DISABLE_WEB="$4"} \
      "$1" "$SCRATCH/$2.sh" ) >"$SCRATCH/x.out" 2>"$SCRATCH/x.err" || rc=$?
}
way_of() {   # 조사마다 계약을 읽지 못했을 때의 길 — 설계 2 와 과제 표에서 옮긴 글자
  case "$1" in
    repo-researcher|open-researcher) echo '본체가 직접 조사한다' ;;
    coverage-mapper) echo '- coverage-mapper 0 (unavailable: 계약 배달 실패)' ;;
    blind-spot-prober) echo 'inline premortem' ;;
    steelman-builder) echo '수동 의심 게이트' ;;
  esac
}
zsh_bin="$(command -v zsh || true)"; [ -n "$zsh_bin" ] || echo "  SKIP: X zsh 에서도 — zsh 가 없다"
for sh_bin in bash ${zsh_bin:+"$zsh_bin"}; do
  for a in $AGENTS; do
    run_fence "$sh_bin" "$a" "$SD"
    assert_eq "$rc:$(head -1 "$SCRATCH/x.out")" "0:research-prep: GO" "X(${sh_bin##*/}): 실제 루트면 ${a} 를 띄운다"
    assert_eq "$(awk '$0=="</claims_contract>"{f=0} f; $0=="<claims_contract>"{f=1}' "$SCRATCH/x.out")" "$(cat "$CANON")" "X(${sh_bin##*/}): ${a} 의 계약 블록이 계약 파일 글자 그대로다"
  done
done
# 펜스가 `set -euo pipefail` 인 셸에서 돌아도 같다(계약이 아직 없는 $BAD 로 실패 쪽도 본다).
for a in $AGENTS; do
  { echo 'set -euo pipefail'; cat "$SCRATCH/$a.sh"; } > "$SCRATCH/$a-e.sh"
  run_fence bash "$a-e" "$SD"; assert_eq "$rc:$(head -1 "$SCRATCH/x.out")" "0:research-prep: GO" "X(errexit): 실제 루트면 ${a} 를 띄운다"
  run_fence bash "$a-e" "$BAD"; assert_eq "$rc:$(cat "$SCRATCH/x.out")" "1:research-prep: SKIP" "X(errexit): 계약이 없으면 ${a} 는 종료 코드 1 이고 실을 글이 없다"
done
for how in 없음 '빈 파일' '권한 없음'; do
  f="$BAD/references/research-claims.md"; rm -f "$f"
  case "$how" in
    '빈 파일') : > "$f" ;;
    '권한 없음') [ "$(id -u)" -ne 0 ] || { echo "  SKIP: 계약 권한 없음 — root 는 권한 000 도 읽는다"; continue; }; cp "$CANON" "$f"; chmod 000 "$f" ;;
  esac
  for a in $AGENTS; do
    run_fence bash "$a" "$BAD"
    assert_eq "$rc:$(cat "$SCRATCH/x.out")" "1:research-prep: SKIP" "X: 계약 ${how} — ${a} 는 종료 코드 1 이고 실을 글이 없다"
    err="$(cat "$SCRATCH/x.err")"
    assert_contains "$err" '이 장치를 dispatch 하지 않는다. 컨텍스트 쌓기는 계속하고, 그 차원을 자동으로 닫지 않는다.' "X: 계약 ${how} — ${a} 의 까닭이 모든 자리에 걸리는 규칙을 말한다"
    for b in $AGENTS; do   # 자기 길만 말한다
      [ "$(way_of "$b")" != "$(way_of "$a")" ] || continue
      assert_not_contains "$err" "$(way_of "$b")" "X: 계약 ${how} — ${a} 가 ${b} 의 길을 말하지 않는다"
    done
    assert_contains "$err" "$(way_of "$a")" "X: 계약 ${how} — ${a} 의 물러나는 길"
  done
  rc=0; out="$(env -u DEVBREW_SPEC_DISTILL_DISABLE_WEB bash "$BAD/scripts/research_prep.sh" web-landscape)" || rc=$?
  assert_eq "$rc:$out" "0:research-prep: GO" "X: 계약 ${how} — 계약을 싣지 않는 web-landscape 는 그대로 간다"
  # 웹이 꺼진 것과 겹치면 웹을 먼저 본다. 웹 없이 띄우는 coverage-mapper 만 계약에서 막힌다.
  for a in open-researcher blind-spot-prober steelman-builder; do
    run_fence bash "$a" "$BAD" 1
    assert_eq "$rc:$(cat "$SCRATCH/x.out")" "0:research-prep: SKIP" "X: 계약 ${how} · 웹 꺼짐 — ${a} 는 웹 때문에 멈춘다(종료 코드 0)"
    assert_not_contains "$(cat "$SCRATCH/x.err")" '계약을 읽지 못했다' "X: 계약 ${how} · 웹 꺼짐 — ${a} 는 계약까지 가지 않는다"
  done
  run_fence bash coverage-mapper "$BAD" 1
  assert_eq "$rc:$(cat "$SCRATCH/x.out")" "1:research-prep: SKIP" "X: 계약 ${how} · 웹 꺼짐 — coverage-mapper 는 계약 때문에 멈춘다"
done

finish

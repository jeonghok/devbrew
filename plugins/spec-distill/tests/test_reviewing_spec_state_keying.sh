#!/usr/bin/env bash
# state-keying 불변식 락 — spec-review 이 엔진 상태를 상태 루트 아래 문서별 디렉토리(`.docreview/`)로 연다.
#
# 재는 것:
#   · `## 입력` 창이 비지 않는다(구조 앵커).
#   · `## 입력` 이 `state_path.py` 의 state-root-for 로 문서가 사는 레포의 상태 루트를 해석한다.
#   · SKILL 의 모든 `STATE_DIR=` 대입이 같은 도출(엔진의 `state-dir-for --root "$ROOT" --doc "${spec_path:-}"`)을
#     거친다(실패 분기의 `STATE_DIR=""` 리셋만 뺀다).
#   · S3: SKILL 의 줄머리 `CODEX_YAML=` 대입이 1건 이상이고 전부 `$STATE_DIR/docreview-codex.yaml` 이다.
#   · `## 절차` 가 `--state-dir` 로 그 `$STATE_DIR` 을 넘긴다.
#
# 문서별 자리(두 문서가 원장을 나눠 쓰지 않고, 같은 문서는 세션을 넘어 같은 원장을 쓴다) · 옛 상태 파일
# 변수 `$STATE` 의 부재는 test_reviewing_spec_residue.sh 의 P 칸과 test_review_hook_removed.py 가 잰다. `## 입력` 상태 디렉토리 펜스의 STATE_DIR 줄 끝과 session-id 줄은
# test_reviewing_spec_entry_fence.sh 의 상태 디렉토리 절이 그 펜스를 실행해 잰다.
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SKILL="$REPO_ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"
. "$REPO_ROOT/shared/tests/assert.sh"

# 창의 끝 앵커가 실제로 범위를 닫았는지 본다 — sed 범위는 종료 주소가 없으면 EOF 까지 흐른다.
bounded_window() {  # $1=시작 정규식  $2=종료 정규식
  local out; out="$(sed -n "/$1/,/$2/p" "$SKILL")"
  [[ -n "$out" ]] || return 0
  grep -q "$2" <<<"$(tail -n1 <<<"$out")" || return 0
  printf '%s\n' "$out"
}

w_out="$(bounded_window '^## 입력$' '^## 프로필$')"
[[ -n "$w_out" ]] \
  && ok "W: 입력 윈도우가 비어 있지 않다 (앵커 생존)" \
  || no "W: 입력 윈도우가 비었다 — 구조 앵커 파손"

grep -qF 'state_path.py" state-root-for "${spec_path:-}"' <<<"$w_out" \
  && ok "S1b: 입력 절이 state_path.py state-root-for 로 문서가 사는 레포의 루트를 해석한다" \
  || no "S1b: 입력 절에 state-root-for 해석이 없다"

# S2a3 (∀): SKILL 안의 `STATE_DIR=` 대입이 **전부** 같은 도출을 거친다. `## 입력` 의 도출 줄 존재는
# test_review_hook_removed.py 의 test_new_input_contract_present 와 test_reviewing_spec_residue.sh 의 P 칸이
# 본다(S1b 는 같은 창의 state-root-for 를 본다) — 이 축은 펜스의 재도출이나 새 대입이 세션 디렉토리 자체를
# 쓰는 것을 잡는다. 하한 2(`## 입력` + codex 펜스)는 이 등식의 vacuity 바닥이다.
# 모집단에서 빼는 것은 **실패 분기의 리셋 줄 한 모양** — 들여쓴 정확히 `STATE_DIR=""` — 뿐이다(spec-distill
# 3.0.0 의 `## 입력` 골격이 상태 리졸버 부재 · sid 미해석 분기에서 비운다, R78 조건 4). 비우는 대입은 어느
# 디렉토리도 나눠 쓰지 않고 선결 `init` 을 `state_dir_missing` 으로 멈춘다. 들여쓰지 않은 빈 대입 · 주석이나
# 공백이 붙은 빈 대입 · 비지 않은 값은 전부 모집단에 남는다.
sd_all=$(grep -cE '^[[:space:]]*STATE_DIR=' "$SKILL")
sd_reset=$(grep -cE '^[[:space:]]+STATE_DIR=""$' "$SKILL")
sd_tot=$((sd_all - sd_reset))
sd_der=$(grep -cE '^[[:space:]]*STATE_DIR=.*docreview_state\.py" state-dir-for --root "\$ROOT" --doc "\$\{spec_path:-\}"' "$SKILL")
if [[ "$sd_tot" -lt 2 ]]; then
  no "S2a3: STATE_DIR 대입이 ${sd_tot}건뿐 — \`## 입력\` 과 codex 펜스 두 자리가 안 찼다. 아래 등식은 이 상태에서 공허하다"
elif [[ "$sd_tot" -eq "$sd_der" ]]; then
  ok "S2a3: STATE_DIR 대입 ${sd_tot}건이 전부 문서별 도출을 거친다 (실패 분기의 빈 리셋 ${sd_reset}건은 모집단 밖)"
else
  no "S2a3: STATE_DIR 대입 ${sd_tot}건 중 문서별 도출은 ${sd_der}건 — 나머지가 세션 디렉토리를 문서를 넘어 나눠 쓴다"
fi

# S3 (∀, 하한 1): 어느 펜스의 `CODEX_YAML=` 대입도 codex 산출물을 그 문서의 `$STATE_DIR` 밖으로 보내지 않는다.
cy_tot=$(grep -cE '^[[:space:]]*CODEX_YAML=' "$SKILL")
cy_ok=$(grep -cE '^[[:space:]]*CODEX_YAML="\$STATE_DIR/docreview-codex\.yaml"$' "$SKILL")
if [[ "$cy_tot" -ge 1 && "$cy_tot" -eq "$cy_ok" ]]; then
  ok "S3: codex 산출물 대입 ${cy_tot}건이 전부 그 문서의 \$STATE_DIR 안이다"
else
  no "S3: codex 산출물 대입 ${cy_tot}건 중 \$STATE_DIR/docreview-codex.yaml 은 ${cy_ok}건 — 엔진 상태와 다른 디렉토리로 갈린다"
fi

proc="$(bounded_window '^## 절차$' '^## dispatch 블록 둘$')"
grep -qF '`--state-dir` 는 위 `$STATE_DIR`' <<<"$proc" \
  && ok "S4: 절차 절이 --state-dir 로 \$STATE_DIR 을 넘긴다" \
  || no "S4: 절차 절의 --state-dir 가 \$STATE_DIR 이 아니다 (창 ${#proc}자)"
finish

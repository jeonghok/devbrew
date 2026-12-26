#!/usr/bin/env bash
# detect_codex.sh — emit YAML manifest describing Codex CLI availability.
# Spec AC1. Read-only, exit 0 always (graceful degradation).
#
# 이 파일이 정본이다. 두 플러그인(quality-gates · spec-distill)의
# scripts/detect_codex.sh 는 이 파일을 가리키는 **상대 심볼릭 링크**다(물리 사본이
# 아니다 — 2026-08-17 실측, 설계 §16.1). 유일하게 달라야 하는 값(kill switch 변수명)은
# 형제 파일 `codex-killswitch.conf` 로 나가 있다 — 인자가 아니라 파일인 이유는 그 conf
# 파일의 주석과 설계 §6.4 에 있다(기존 행동 등가 락이 두 배포 지점을 **인자 없이** 태운다).
#
# 이 정본은 spec-distill 사본 헤더의 provenance 를 흡수한다:
# "Vendored from quality-gates (spec-distill design §6 #1)" — spec-distill 사본의
# 출발점이 quality-gates 판이었다는 사실.
#
# 행동 등가는 `quality-gates/tests/test_codex_copies_agree.sh` 가 재고,
# 배포 지점이 이 정본을 가리키는지는 `shared/tests/test_copy_of_contract.sh` 가
# **잴 것이다 — 그 파일은 Task 16이 만든다. 이 커밋 시점에는 아직 없다.**
# 두 락은 각자 다른 것을 잰다(설계 §6.4). 앞의 락 헤더가 *"왜 파일 diff 가
# 아닌가: 두 사본은 의도된 차이를 갖는다"* 라고 적어 둔 그 전제는 이 통합이 없앴다.
# (바이트 동일성은 이제 "측정할" 대상이 아니다 — 심볼릭 링크라 애초에 갈라질 수 없다.)

set -u

emit_skip() {
  printf 'codex_available: false\n'
  printf 'skip_reason: %s\n' "$1"
}

# 0. 형제 설정 로드 — **fail-closed**.
#    변수명이 빈 값으로 해석되어 kill switch 가 조용히 무반응이 되는 것은
#    보안 컨트롤 훼손이다(CLAUDE.md:48). 설정이 없으면 codex 를 쓰지 않는 쪽으로 닫는다.
#    `dirname "${BASH_SOURCE[0]}"` 는 리포·설치본의 깊이 차이와 무관하고,
#    기존 락의 `env -i` 아래서도 작동한다(env -i 는 환경변수만 비운다).
_CONF="$(dirname -- "${BASH_SOURCE[0]}")/codex-killswitch.conf"
if [[ ! -r "$_CONF" ]]; then
  emit_skip 'killswitch_config_missing'
  exit 0
fi
# shellcheck source=/dev/null
. "$_CONF"
if [[ -z "${CODEX_KILL_SWITCH_VAR:-}" ]]; then
  emit_skip 'killswitch_config_incomplete'
  exit 0
fi
# 0a. **값이 유효한 식별자인가** — 비어 있지 않다는 것만으로는 부족하다.
#     〔2026-08-17 실측, 이 검사가 없던 판본을 반증한 기록〕 CRLF(`…CODEX\r`) · 공백만 ·
#     탭 · 메타문자 값은 위 `-z` 를 통과하는데, bash 3.2 의 `${!VAR:-0}` 는 유효하지 않은
#     식별자에 대해 **에러도 stderr 도 없이 `0`** 을 낸다. 사용자가 opt-out 을 걸어 둔 채로
#     codex 가 그대로 도는, kill switch 우회다(보안 컨트롤 훼손 — CLAUDE.md:48).
#     이 검사는 `${!VAR}` 가 **두 번째 코드 실행 sink** 인 것도 함께 닫는다:
#     `a[$(cmd)]` 같은 값은 배열 첨자 산술 평가로 명령 치환이 일어나는데(실측),
#     아래 정규식에 맞지 않아 여기서 걸린다.
#     정규식을 따옴표로 감싸지 말 것 — bash 3.2 는 인용된 우변을 리터럴로 취급한다.
if [[ ! "$CODEX_KILL_SWITCH_VAR" =~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]; then
  emit_skip 'killswitch_config_invalid'
  exit 0
fi

# 1. Kill switch (highest priority — explicit user opt-out)
if [[ "${!CODEX_KILL_SWITCH_VAR:-0}" == "1" ]]; then
  emit_skip 'kill_switch'
  exit 0
fi

# 2. Recursion guard: already inside a Codex sandbox
if [[ -n "${CODEX_SANDBOX:-}" || -n "${CODEX_SESSION_ID:-}" ]]; then
  emit_skip 'inside_codex_sandbox'
  exit 0
fi

# 3. Install check
CODEX_PATH="$(command -v codex 2>/dev/null || true)"
if [[ -z "$CODEX_PATH" || "$CODEX_PATH" != /* ]]; then
  emit_skip 'not_installed'
  exit 0
fi

# 4. Auth check — 로그인 파일은 codex 의 설정 폴더(`CODEX_HOME`, 없거나 비면 `$HOME/.codex`)에 있다.
if [[ -z "${CODEX_API_KEY:-}" && -z "${OPENAI_API_KEY:-}" && ! -f "${CODEX_HOME:-${HOME:-/nonexistent}/.codex}/auth.json" ]]; then
  emit_skip 'auth_missing'
  exit 0
fi

# 5. All checks pass
printf 'codex_available: true\n'
printf 'codex_path: %s\n' "$CODEX_PATH"
exit 0

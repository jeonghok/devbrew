#!/usr/bin/env bash
# codex_observation.sh — 실행 관측 공유 하니스. `source`해서 쓴다.
#
# 설계 §4.3. 이 파일이 소유하는 것:
#   (1) 후보 수집 — 무엇을 실행할지
#   (2) 관측 환경 — 가짜 codex 를 앞에 둔 PATH
#   (3) 캡처 판독 — 불린 횟수
#
# 수집기가 실제로 찾는지는 test_codex_gate_observation.sh 가 심어 둔 호출들로 본다.

OBS_REPO="${OBS_REPO:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)}"

# ── (1) 후보 수집 ────────────────────────────────────────────────────────────
# `plugins/` · `shared/` · `tools/` 에서 codex 를 띄우는 파일을 낸다. 모델을 부르지 않는 명령(SAFE)과 문서의
# 설명글은 세지 않는다 — 문서는 코드 펜스 안만 본다.
# 보지 못하는 것: 이름에 codex 가 없는 변수로 부르는 것(`"$BIN" exec -`), 목록이나 명령을 여러 줄의 코드로 나눠
# 짓는 것, 펜스 밖에서 말로 시키는 것, 문서 펜스 안의 Python 목록, 테스트(`tests/` 폴더와 `test_*` 파일). `exec` 없이 부르는 것
# 가운데 — 문자열이나 JSON 값으로 준 명령(shell=True · `bash -c '…'` · `{"command": "codex", …}`), 따옴표 없는 낱말을 프롬프트로
# 준 것(`codex fix-this`), 앞 명령에 옵션이 붙은 것(`timeout -k 5 60` · `env -u X` · `npx -y`), 앞에 리다이렉트나 빈칸 든 대입이 있는 것.
codex_candidates() {
  python3 -I - "$OBS_REPO" <<'PY'
import os, re, sys
SAFE = r"(?:login|logout|sandbox|debug|mcp|completion|features|help|--version|-V|--help|-h)\b"
NAME = r"""["']?(?:(?:[\w.~${}-]*/)*codex|\$\{?\w*codex\w*(?:\[[@*]\]|:-[^}\s]*)?\}?)["']?"""
START = (r"(?:^|[;|&({`]|(?:\b(?:if|while|until|then|do|else|exec|nohup|command|env|time|nice|sudo|xargs|g?timeout[ ]+\S+)|--|!)[ ])"   # 명령이 시작하는 자리
         r"[ \t]*(?:\w+=\S*[ ]+)*")
OPTS = r"(?:[ \t]+-\S+(?:[ \t]+(?!exec\b)[^\s-]\S*)?)*"
WORD = r"""(?:[\w.]+[(\[]\s*)?(?:["'](?:[\w.~-]*/)*codex["']|(?:\w+\.)*\w*codex\w*)\s*[)\]]?"""   # `which("codex")` · `self.codex` · `cfg["codex"]` 도
SHELL = [re.compile(rule, re.I | re.M) for rule in (
    r"(?<![\w./$-])" + NAME + OPTS + r"[ \t]+(?:exec|e)(?![\w-])",
    START + NAME + r"(?!" + OPTS + r"[ \t]+" + SAFE + r")(?:[ \t]+(?:[-\"'$<]|(?:review|resume|fork)\b)|[ \t]*$)")]
LIST = [re.compile(rule, re.I) for rule in (
    r"[\[(,]\s*" + WORD + r"\s*,\s*\[?\s*(?![\"']" + SAFE + r")(?:[\"'](?:-|(?:exec|e|review|resume|fork)[\"'])|\*)",
    r"\[\s*" + WORD + r"\s*(?:,\s*[A-Za-z_]|\]\s*\+)",
    r"\b(?:spawn|exec)\w*\(\s*" + WORD + r"\s*,\s*[A-Za-z_]")]
for top in ("plugins", "shared", "tools"):
    for base, dirs, names in os.walk(os.path.join(sys.argv[1], top)):
        dirs[:] = sorted(d for d in dirs if d not in ("tests", "__pycache__"))
        for name in sorted(names):
            path = os.path.join(base, name)
            if name.startswith("test_") or os.path.islink(path):   # 링크의 정본은 shared/ 에서 본다
                continue
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            rules = SHELL + LIST
            if name.endswith(".md"):
                text, rules = "\n".join(body for _, body in re.findall(r"^[ \t]*(```|~~~)[^\n]*\n(.*?)^[ \t]*\1", text, re.M | re.S)), SHELL
            text = re.sub(r"\\\n", " ", re.sub(r"^[ \t]*#.*$", "", text, flags=re.M))
            if any(rule.search(text) for rule in rules):
                print(os.path.relpath(path, sys.argv[1]))
PY
}

# ── (2) 관측 환경 ────────────────────────────────────────────────────────────
# $1 = scratch 디렉토리. OBS_SENTINEL / OBS_MOCKBIN을 세팅한다.
#
# 가짜 codex 를 두지 못하면 1 을 낸다. 그대로 이으면 `PATH="$OBS_MOCKBIN:$PATH"` 가 이 컴퓨터의 진짜 codex 로
# 풀려 실제 호출이 나가니, 부르는 쪽은 반환값을 보고 멈춘다. `test_codex_gate_observation.sh` 는 게이트를 돌리기 직전에도
# PATH 에서 codex 가 무엇으로 풀리는지 본다(`codex_premise_ok`).
# 실패해도 두 변수는 먼저 정해 둔다 — `set -u` 로 도는 쪽이 준비 실패 대신 「unbound variable」 로 죽지 않게.
obs_setup() {
  OBS_SCRATCH="$1"
  OBS_MOCKBIN="$OBS_SCRATCH/bin"
  # sentinel은 **입력 파일**에 심는다. 빌더가 그것을 프롬프트에 치환하므로,
  # sentinel이 stdin에 있으면 프롬프트가 stdin으로 갔다는 뜻이고 argv에 있으면
  # argv로 샜다는 뜻이다. 프롬프트 전문 대조보다 강하다 — `$(cat f)`가 후행 개행을
  # 삭제해도 sentinel은 온전하다.
  OBS_SENTINEL='CODEX_OBS_SENTINEL_7f3a9c2b'
  mkdir -p "$OBS_SCRATCH/bin"
  cp "$OBS_REPO/plugins/quality-gates/tests/mocks/capture-codex/codex" "$OBS_SCRATCH/bin/codex" || {
    echo "obs_setup: mock codex 복사 실패 — 계속하면 PATH가 real codex로 조용히 폴백한다" >&2
    return 1
  }
  chmod +x "$OBS_SCRATCH/bin/codex"
  cp "$OBS_REPO/plugins/quality-gates/tests/mocks/bin-stubs/"* "$OBS_SCRATCH/bin/" 2>/dev/null || true
  [ -x "$OBS_MOCKBIN/codex" ] || {
    echo "obs_setup: mock codex가 최종적으로 실행 가능한 상태가 아니다($OBS_MOCKBIN/codex) — real codex 폴백 위험" >&2
    return 1
  }
}

# ── (3) 캡처 판독 ────────────────────────────────────────────────────────────
# $1 = capture 디렉토리 → 기록된 호출 수
obs_call_count() {
  local n=0 d
  for d in "$1"/call-*; do [ -d "$d" ] && n=$((n + 1)); done
  printf '%s\n' "$n"
}

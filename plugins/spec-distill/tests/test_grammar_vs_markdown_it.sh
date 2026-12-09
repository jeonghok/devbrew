#!/usr/bin/env bash
# guards: plugins/spec-distill/scripts/brief_body.py plugins/spec-distill/scripts/seed_body.py plugins/spec-distill/scripts/section6.py shared/settings/brief_body.py shared/settings/section6.py pyproject.toml uv.lock
# AC19 — 허용 문법과 markdown-it-py 토큰의 교차 확인. 파서가 없으면 「확인 못 함」 rc 3.
# 확인 모듈(grammar_vs_markdown_it_check.py)은 이름을 test_ 로 시작하지 않는다 — 일반 unittest 수집이 줍지 않게(파서 없이 수집되면 rc 3).
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' plugins/spec-distill/scripts/brief_body.py plugins/spec-distill/scripts/seed_body.py \
    plugins/spec-distill/scripts/section6.py shared/settings/brief_body.py shared/settings/section6.py pyproject.toml uv.lock
  exit 0
fi
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
export PYTHONDONTWRITEBYTECODE=1
# 이 테스트와 하위 프로세스(uv · 픽스처의 tempfile)가 만드는 임시 파일을 한 폴더에 모으고 끝에 지운다(#392).
_OWN_TMP="$(mktemp -d "${TMPDIR:-/tmp}/sd-grammar-test.XXXXXX")" || exit 1
trap 'rm -rf -- "$_OWN_TMP"' EXIT
export TMPDIR="$_OWN_TMP"
if command -v uv >/dev/null 2>&1; then
  ( cd "$HERE" && uv run --locked --group dev --project "$ROOT" python -W ignore -m unittest -q grammar_vs_markdown_it_check )
else
  echo "확인 못 함(uv 없음) — 고정한 개발 의존(markdown-it-py)을 받을 수 없어 교차 확인을 돌리지 못했다"
  exit 3
fi

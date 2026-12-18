#!/usr/bin/env bash
# guards: plugins/spec-distill/scripts/* shared/settings/*
# AC23 — 옛 글자(종류 글자 · 파일 이름 끝 · 머리 키 · 옛 기본 폴더)의 리터럴은 대응표 모듈(scripts/legacy_names.py) 한 곳에만 있다.
# 대응표 모듈과 해결자 묶음의 정본은 shared/settings/ 에 있고 scripts/ 에는 링크로 있다 — 두 자리를 다 훑는다.
# 파이썬은 문자열을 ast 의 값으로, 주석을 tokenize 로 본다(변수 · 함수 이름은 보지 않는다). 셸은 본문 전체를 본다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_legacy_literals.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
if [ "${1:-}" = "--emit-scanned" ]; then
  git -C "$ROOT" ls-files -- 'plugins/spec-distill/scripts/*' 'shared/settings/*'
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
LIST="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"; OUT="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"
trap 'rm -f "$LIST" "$OUT"' EXIT
git -C "$ROOT" ls-files -- 'plugins/spec-distill/scripts/*' 'shared/settings/*' > "$LIST"
n_py="$(grep -c '\.py$' "$LIST")"
[ "$n_py" -ge 60 ] && ok "코퍼스(양성 짝): 스크립트 ${n_py}개" || no "코퍼스가 ${n_py}개 — 부재 단언이 공허하다"
python3 - "$ROOT" "$LIST" > "$OUT" <<'PY'
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

root = Path(sys.argv[1])
MODULES = ("plugins/spec-distill/scripts/legacy_names.py", "shared/settings/legacy_names.py")  # 링크 · 정본
OLD = [
    re.compile(r"interview-(?:seed-audit|seed|state|brief|audit)(?![-A-Za-z0-9_])"),
    re.compile(r"-interview\.(?:state\.|audit\.)?md"),
    re.compile(r"source_interview"),
    re.compile(r"docs/superpowers/interview/"),
]
# 줄기를 짓는 문자열 조각 — 문자열 값의 끝이나 값 안의 따옴표 앞에서 본다(값은 ast 가 주는 것이라 바깥 따옴표가 없다).
STEM = re.compile(r"(?<!-)-interview(?=[\"']|\Z)")


def py_pieces(text, rel):
    """(줄 번호, 종류, 글) — 문자열은 ast 의 값으로 읽는다: f-string 의 글자 조각과 이어 붙인 문자열이 파이썬 판에 관계없이
    합친 값으로 나온다. 주석은 ast 가 버리므로 tokenize 로 읽는다."""
    for node in ast.walk(ast.parse(text, filename=rel)):
        if isinstance(node, ast.Constant) and isinstance(node.value, (str, bytes)):
            value = node.value if isinstance(node.value, str) else node.value.decode("latin-1")
            yield node.lineno, "STRING", value
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.COMMENT:
            yield tok.start[0], "COMMENT", tok.string


hits = []
for rel in Path(sys.argv[2]).read_text(encoding="utf-8").split():
    if rel in MODULES:
        continue
    text = (root / rel).read_text(encoding="utf-8")
    if rel.endswith(".py"):
        pieces = sorted(py_pieces(text, rel))
    else:
        pieces = [(no, "TEXT", line) for no, line in enumerate(text.splitlines(), 1)]
    for no, name, s in pieces:
        bad = [p.pattern for p in OLD if p.search(s)]
        if name == "STRING" and STEM.search(s):
            bad.append(STEM.pattern)
        if bad:
            hits.append("%s:%d: %s" % (rel, no, (s.strip().splitlines() or [""])[0][:120]))
for h in hits:
    print("HIT " + h)
PY
rc_py=$?
[ "$rc_py" -eq 0 ] && ok "스캐너가 돌았다" || no "스캐너 rc=${rc_py}"
n_hit="$(grep -c '^HIT ' "$OUT")"
if [ "$n_hit" -eq 0 ]; then ok "대응표 모듈 밖의 스크립트에 옛 글자 리터럴이 없다"
else sed 's/^HIT /  /' "$OUT"; no "옛 글자 리터럴 ${n_hit}곳"; fi
# 양의 짝 — 모듈이 옛 글자를 실제로 쥐고, 읽는 스크립트가 모듈을 쓴다
M="$ROOT/shared/settings/legacy_names.py"
for lit in 'interview-seed-audit' 'interview-brief' '-interview' 'source_interview' 'docs/superpowers/interview/'; do
  grep -qF -- "$lit" "$M" && ok "모듈: 「${lit}」" || no "모듈에 「${lit}」 가 없다"
done
for s in state_path interview_state check_brief check_bundle_coverage spec_review_bundle roadmap_status raw_source \
         control_plane repo_defaults team_write team_check roadmap_draft_entry; do
  grep -qE '^(import legacy_names|from legacy_names import|import legacy_names as)' "$ROOT/plugins/spec-distill/scripts/$s.py" \
    && ok "${s}.py 가 대응표 모듈을 쓴다" || no "${s}.py 가 대응표 모듈을 쓰지 않는다"
done
finish

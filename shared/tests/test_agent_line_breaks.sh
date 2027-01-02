#!/usr/bin/env bash
# guards: plugins/** shared/**
#
# agent 정의 파일(정본 · 배포 사본)은 어디에도 CR · NEL · U+2028 · U+2029 를 담지 않는다. PyYAML 은 그 문자 뒤를
# 새 최상위 키로 읽어, 눈에 보이지 않는 frontmatter 키(권한 모드 등)를 숨길 수 있다.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT" || exit 1
CORPUS="$(git ls-files --cached --others --exclude-standard -- 'plugins/*' 'shared/*' | grep -vE '/(fixtures|mocks|harness)/')"
if [ "${1:-}" = "--emit-scanned" ]; then printf '%s\n' "$CORPUS"; exit 0; fi
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
TAB="$(printf '\t')"
TMPD="$(mktemp -d "${TMPDIR:-/tmp}/agent-breaks.XXXXXX")" || exit 1
[ -n "$TMPD" ] && [ -d "$TMPD" ] || exit 1
trap 'rm -rf "$TMPD"' EXIT
printf '%s\n' "$CORPUS" > "$TMPD/corpus.txt"
cat > "$TMPD/breaks.py" <<'PY'
import re
AGENT_DEF = re.compile(r'^(?:shared|plugins)/[^/]+/agents/[^/]+\.md$')
BREAKS = ((chr(0x0D), "U+000D"), (chr(0x85), "U+0085"), (chr(0x2028), "U+2028"), (chr(0x2029), "U+2029"))
def in_agent_scope(p): return bool(AGENT_DEF.match(p))
def nonlf_breaks(t): return [n for c, n in BREAKS if c in t]
PY

# ── 파일 전체 문자 금지 — agent 정의 파일 전부, 바이트로 ────────────────────────
# 대상은 코퍼스에서 `in_agent_scope` 로 도출한다(이름을 적지 않는다). 파일은 바이트로 읽는다 —
# 텍스트 모드의 universal newline 은 CR 을 LF 로 바꿔 보이지 않게 한다.
python3 - "$ROOT" "$TMPD/corpus.txt" "$TMPD/breaks.py" > "$TMPD/v4.txt" <<'PY'
import sys
root, corpus = sys.argv[1:3]
exec(open(sys.argv[3], encoding="utf-8").read())
n = 0
for p in open(corpus, encoding="utf-8").read().splitlines():
    if not in_agent_scope(p):
        continue
    n += 1
    try:
        t = open(root + "/" + p, "rb").read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print("%s\tunreadable:%s" % (p, type(exc).__name__))
        continue
    print("%s\t%s" % (p, ",".join(nonlf_breaks(t)) or "clean"))
print("COUNT\t%d" % n)
PY
n_agents="$(awk -F "$TAB" '$1=="COUNT"{print $2}' "$TMPD/v4.txt")"
# 하한은 오늘의 실측이다 — seed-critic 삭제(seed 자리 엔진 전환)로 20 → 19, test-scope-validator 삭제(⑤)로 19 → 18, 질문 옮김 검사 agent 삭제로 18 → 17, doc-critic-web 을 doc-critic 에 합쳐 정본 · 사본 하나씩 줄어 17 → 15.
[ "${n_agents:-0}" -ge 15 ] \
  && ok "agent 정의 파일 ${n_agents}개를 바이트로 읽었다 (코퍼스에서 도출 · 하한 15)" \
  || no "agent 정의 파일을 ${n_agents:-0}개만 읽었다 — 도출이 깨졌다. 아래 부재 판정이 공허하다"
dirty="$(awk -F "$TAB" '$1!="COUNT" && $2!="clean"' "$TMPD/v4.txt")"
if [ -z "$dirty" ]; then
  ok "agent 정의 파일 어디에도 CR · NEL · U+2028 · U+2029 가 없다"
else
  no "agent 정의 파일에 LF 밖 줄바꿈 문자가 있다 — $(printf '%s' "$dirty" | tr '\n' ' ')"
fi
# 검출 셀 — 문자마다 본문(frontmatter 밖)에만 그 문자를 둔 스크래치 파일을 같은 검출기에 태운다. 기대 목록은
# 이 락의 진술이다(검출기의 집합에서 문자 하나를 빼면 그 셀이 RED).
python3 - "$ROOT" "$TMPD/v4cells" "$TMPD/breaks.py" > "$TMPD/v4cells.txt" <<'PY'
import os, sys
root, d = sys.argv[1:3]
exec(open(sys.argv[3], encoding="utf-8").read())
os.makedirs(d, exist_ok=True)
for want, cp in (("U+000D", 0x0D), ("U+0085", 0x85), ("U+2028", 0x2028), ("U+2029", 0x2029)):
    p = os.path.join(d, want + ".md")
    open(p, "wb").write(("---\nname: x\n---\n\n본문" + chr(cp) + "숨김\n").encode("utf-8"))
    got = nonlf_breaks(open(p, "rb").read().decode("utf-8"))
    print("%s\t%s" % (want, ",".join(got) or "none"))
PY
n_v4c=0
while IFS="$TAB" read -r want got; do
  [ -n "$want" ] || continue
  n_v4c=$((n_v4c+1))
  assert_eq "$got" "$want" "검출 셀: 본문의 $want 하나를 검출기(nonlf_breaks)가 잡는다"
done < "$TMPD/v4cells.txt"
assert_eq "$n_v4c" "4" "검출 셀: 문자 넷을 모두 태웠다"
finish

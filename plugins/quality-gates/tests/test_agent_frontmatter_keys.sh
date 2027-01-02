#!/usr/bin/env bash
# agent frontmatter 가 읽히는가 — plugins/*/agents/*.md 마다 첫 두 `---` 사이를 PyYAML SafeLoader 로 읽어
# 예외 없음 · 같은 매핑의 중복 키 없음 · 매핑을 요구한다. 런타임은 frontmatter 를 읽지 못해도
# 오류 없이 파일명 이름으로 agent 를 싣는다.
# PyYAML 이 없거나 파이썬이 끝까지 돌지 않으면 FAIL 이다(조용히 건너뛰지 않는다).
#
# 사용: test_agent_frontmatter_keys.sh [scan_root]   (생략하면 repo 최상위)
set -u
ROOT="${1:-$(cd "$(dirname "$0")/../../.." && pwd)}"
cd "$ROOT" || { echo "FAIL: scan root 진입 불가: $ROOT" >&2; exit 1; }

FM_PY='
import os, sys
root = os.path.realpath(os.getcwd())
def inside(p):
    q = os.path.realpath(p or os.curdir)
    return q == root or q.startswith(root + os.sep)
sys.path[:] = [p for p in sys.path if not inside(p)]
import yaml
class DuplicateKey(Exception): pass
class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        if isinstance(node, yaml.MappingNode):
            self.flatten_mapping(node)
            seen = set()
            for k, _v in node.value:
                key = self.construct_object(k, deep=deep)
                if key in seen: raise DuplicateKey(key)
                seen.add(key)
        return yaml.SafeLoader.construct_mapping(self, node, deep=deep)
def why(path):
    try:
        lines = open(path, encoding="utf-8").read().split("\n")
        if lines[0] != "---" or "---" not in lines[1:]: return "no_frontmatter"
        data = yaml.load("\n".join(lines[1:lines.index("---", 1)]), Loader=Loader)
    except DuplicateKey as exc: return "duplicate_key:%s" % ascii(exc.args[0])
    except Exception as exc: return "load_error:%s" % type(exc).__name__
    return None if isinstance(data, dict) else "not_mapping"
for p in sys.argv[1:]:
    print("%s\t%s" % (why(p) or "ok", ascii(p)))
print("DONE %d" % (len(sys.argv) - 1))
'
scan() { python3 -c "$FM_PY" "$@"; }   # 파일마다 「판정<TAB>경로」, 마지막 줄 「DONE <파일 수>」

fail=0
bad() { echo "FAIL: $1" >&2; fail=1; }

# 먼저 판정이 살아 있는지 본다 — 깨진 네 가지는 저마다의 사유로, 멀쩡한 하나는 ok 로 나와야 한다.
T="$(mktemp -d "${TMPDIR:-/tmp}/agent-fm.XXXXXX")" || { echo "FAIL: 임시 폴더를 만들지 못했다" >&2; exit 1; }
trap 'rm -rf "$T"' EXIT
printf -- '---\nname: a\n---\nbody\n' > "$T/ok.md"
printf -- '---\nname: a\ndescription: "unclosed\n---\nbody\n' > "$T/unclosed.md"
printf -- '---\nname: a\nname: b\n---\nbody\n' > "$T/dup.md"
printf -- '---\njust text\n---\nbody\n' > "$T/text.md"
printf -- '---\nname: a\nbody\n' > "$T/noclose.md"
got="$(scan "$T/ok.md" "$T/unclosed.md" "$T/dup.md" "$T/text.md" "$T/noclose.md" | cut -f1 | tr '\n' ' ')"
want="ok load_error:ScannerError duplicate_key:'name' not_mapping no_frontmatter DONE 5 "
[ "$got" = "$want" ] || bad "판정 확인용 다섯 파일의 결과가 기대와 다르다: '$got'"

shopt -s nullglob
set -- plugins/*/agents/*.md
[ "$#" -ge 1 ] || { echo "FAIL: 스캔된 agent 파일 0개 (cwd=$(pwd))" >&2; exit 1; }
out="$(scan "$@")" || bad "파서(python3 + PyYAML)가 오류로 끝났다"
[ "$(tail -n 1 <<<"$out")" = "DONE $#" ] || bad "파서가 agent $# 개를 끝까지 읽지 않았다"
broken="$(grep -v '^ok	\|^DONE ' <<<"$out")"
[ -z "$broken" ] || bad "frontmatter 를 YAML 로 읽지 못하는 agent: $broken"

[ "$fail" -eq 0 ] || exit 1
echo "PASS: agent $# 개의 frontmatter 가 YAML 로 읽히고 중복 키가 없다"

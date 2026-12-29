#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/codex-review.md plugins/quality-gates/references/e2e.md
#
# quality-pipeline 의 본문과 단계 파일이 하나로 이어지는가.
#
# 막는 실패: 단계 파일이 되붙인 글에서 빠져 「이 글이 없다」 를 보는 테스트가 빈 곳을 본다 · 압축돼 앞 20,000자만 남은
# 본문에 할 일 · 안전 규칙 · 끄기 변수 · Read 줄 · 정리가 없다 · 끄기 변수를 보기 전에 단계 파일을 읽는다 · 단계 파일 하나만
# 다시 읽어서는 무엇을 들고 어디서 이을지 모른다 · 링크가 다른 파일의 제목을 가리킨다.
#
# 케이스: all_parts_in · part_added · part_removed · read_line_removed · read_line_added · read_line_in_part ·
#   front_part · switch_before_read · part_heads · anchors
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
REPO="$(cd -- "$PLUGIN_ROOT/../.." && pwd)"
. "$REPO/shared/tests/assert.sh"
. "$SCRIPT_DIR/lib/reconstruct-skill.sh"
SKILL="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  printf 'plugins/quality-gates/%s\n' skills/quality-pipeline/SKILL.md "${RECONSTRUCT_PARTS[@]}"
  exit 0
fi

T="$(mktemp -d "${TMPDIR:-/tmp}/qg-parts-test.XXXXXX")" && T="$(cd "$T" && pwd -P)" && [ -n "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
export TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1

# look.py <보는 것> … — 본 것마다 「이름<탭>ok」 나 「이름<탭>NO <까닭>」 한 줄을 낸다.
cat > "$T/look.py" <<'PY'
import re
import sys

what, args = sys.argv[1], sys.argv[2:]
E2E, CODEX = "references/e2e.md", "references/codex-review.md"


def lines_of(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().rstrip("\n").split("\n")


def outside_fences(lines):
    fenced = False
    for i, line in enumerate(lines):
        if re.match(r"\s*```", line):
            fenced = not fenced
        elif not fenced:
            yield i, line


def heads(lines):
    return [(i, l) for i, l in outside_fences(lines) if re.match(r"#{2,6} ", l)]


def say(name, bad):
    print(name, "NO " + bad if bad else "ok", sep="\t")


def parts(whole, root, *rels):
    seen, last = [h for _, h in heads(lines_of(whole))], -1
    for rel in rels:
        first = heads(lines_of(f"{root}/{rel}"))[0][1]
        first = "#" + first if rel == E2E else first
        at = [i for i, h in enumerate(seen) if h == first]
        say(rel, "" if len(at) == 1 and at[0] > last else f"「{first}」 자리 {at}, 앞 파일의 자리 {last}")
        last = at[0] if at else last


def front(skill):
    text = "\n".join(lines_of(skill))
    text = text[text.index("\n---\n", 4) + 5:].replace("${CLAUDE_PLUGIN_ROOT}", "/" + "p" * 99)
    text = re.sub(r"(?m)^!`.*`$", "[devbrew-entry] ok " + "e" * 400, text, count=1)
    text = text.replace("$ARGUMENTS", "range " + "a" * 40 + ".." + "b" * 40 + " --suite-lock /" + "l" * 150)
    lines = text.split("\n")
    start = [0]
    for line in lines:
        start.append(start[-1] + len(line) + 1)
    tops = [(i, l) for i, l in heads(lines) if l.startswith("## ")]
    ends = {l: start[tops[k + 1][0]] if k + 1 < len(tops) else len(text) for k, (_, l) in enumerate(tops)}
    reads = [start[i + 1] for i, l in enumerate(lines) if re.fullmatch(r"\s*Read \S+\.md", l)]
    ends["마지막 Read 줄"] = max(reads) if reads else None
    for name in ("## 압축된 뒤에 할 일", "## 안전 규칙", "## kill switch", "마지막 Read 줄", "## 멈출 때의 정리"):
        at = ends.get(name)
        say(f"{name} 의 끝 {at}", "없거나 앞 20,000자 밖이다" if at is None or at > 20000 else "")


def switches(skill):
    lines = lines_of(skill)
    for title, read, *needles in (
        ("## Differential test", "skills/quality-pipeline/references/differential-test.md",
         "**Kill switch — `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1`.**", "--emit-args --reason kill-switch"),
        ("## e2e", E2E, "trivia 실행", "걸러진 diff 가 빈 실행", "범위 모드는 질문 없이",
         "> [quality-gates] 범위 모드라 앱을 걷지 않는다"),
    ):
        i = lines.index(title) if title in lines else len(lines)
        w = []
        for line in lines[i + 1:]:
            if line.startswith("## "):
                break
            w.append(line)
        r = w.index("Read ${CLAUDE_PLUGIN_ROOT}/" + read) if "Read ${CLAUDE_PLUGIN_ROOT}/" + read in w else -1
        for n in needles:
            at = [k for k, l in enumerate(w) if n in l]
            say(f"{title} {n}", "" if at and max(at) < r else f"자리 {at}, Read 줄 {r}")


def part_heads(root, *rels):
    for rel in rels:
        if rel == CODEX:   # 단계 파일이 아니라 세 단계가 함께 읽는 절차다
            continue
        lines = lines_of(f"{root}/{rel}")
        hs = heads(lines)
        head = lines[:hs[0][0]]
        bad = [k + " 없음" for k in ("시작에 필요한 것", "끝나는 조건", "다음 단계")
               if not any(re.match(r"- \*\*" + k + r"[^*]*\*\* \S", l) for l in head)]
        toc = [i for i, l in enumerate(head) if l.startswith("**차례**")]
        if toc and [l[2:] for l in head[toc[0] + 1:] if l.startswith("- ")] != [re.sub("^#+ ", "", h) for _, h in hs]:
            bad.append("차례가 제목과 다르다")
        if len(lines) > 300 and not toc:
            bad.append(f"{len(lines)}줄인데 차례가 없다")
        say(rel, " · ".join(bad))


def anchors(*paths):
    n = 0
    for path in paths:
        slugs, links = set(), []
        for _, line in outside_fences(lines_of(path)):
            m = re.match(r"#{1,6} (.*)", line)
            if m:
                slugs.add(re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-"))
            links += re.findall(r"\]\(#([^)]+)\)", line)
        n += len(links)
        for l in links:
            say(path.rsplit("/", 1)[1] + " #" + l, "" if l in slugs else "같은 파일에 그 제목이 없다")


{"parts": parts, "front": front, "switches": switches, "heads": part_heads, "anchors": anchors}[what](*args)
PY
look() { GOT="$(python3 -I -X utf8 "$T/look.py" "$@" 2>&1)"; }
# all_ok <몇> <말> — 본 것이 그 수만큼이고 모두 ok 다.
all_ok() {
  local n; n="$(printf '%s\n' "$GOT" | grep -c "$(printf '\tok$')")"
  assert_eq "$n/$(printf '%s\n' "$GOT" | wc -l | tr -d ' ')" "$1/$1" "$2"
  printf '%s\n' "$GOT" | grep -v "$(printf '\tok$')" | sed 's/^/      /'
}

# fresh — 본문과 단계 파일의 사본 C 를 새로 만든다. 고치지 않은 사본은 되붙는다(케이스마다의 양성 대조).
fresh() {
  C="$T/copy"; rm -rf "$C"; mkdir -p "$C/skills/quality-pipeline" "$C/references"
  cp "$SKILL" "$C/skills/quality-pipeline/SKILL.md"
  cp -R "$PLUGIN_ROOT/skills/quality-pipeline/references" "$C/skills/quality-pipeline/references"
  cp "$PLUGIN_ROOT/references/codex-review.md" "$PLUGIN_ROOT/references/e2e.md" "$C/references/"
  CS="$C/skills/quality-pipeline/SKILL.md"; CP="$C/skills/quality-pipeline/references"
  reconstruct_skill_md "$CS" > /dev/null 2> "$T/err" || no "고치지 않은 사본이 되붙지 않는다: $(cat "$T/err")"
}
# refuses <이름> <케이스> — 고친 사본을 되붙이지 못하고 그 이름을 댄다.
refuses() {
  local out rc
  out="$(reconstruct_skill_md "$CS" 2> "$T/err")"; rc=$?
  assert_eq "$rc|$out" "1|" "$2: 되붙이기가 실패하고 경로를 내지 않는다"
  assert_contains "$(cat "$T/err")" "$1" "$2: 다른 파일의 이름을 댄다"
}
drop_read() { grep -v "^Read .*/$1\$" "$CS" > "$T/cut"; assert_eq "$(( $(wc -l < "$CS") - $(wc -l < "$T/cut") ))" "1" "Read 줄 하나를 지운 사본이다($1)"; cp "$T/cut" "$CS"; }

case_all_parts_in() {
  local out
  out="$(reconstruct_skill_md "$SKILL")" || { no "all_parts_in: 되붙이기가 실패했다"; return; }
  look parts "$out" "$PLUGIN_ROOT" "${RECONSTRUCT_PARTS[@]}"
  all_ok 7 "all_parts_in: 일곱 파일의 첫 절 제목이 저마다 한 번, 목록의 차례대로 있다"
}
case_part_added() { fresh; printf '# 새 단계\n' > "$CP/extra.md"; refuses extra.md part_added; }
case_part_removed() {
  fresh; rm "$CP/judgment.md"; refuses judgment.md part_removed
  fresh; rm "$C/references/codex-review.md"; refuses codex-review.md "part_removed(플러그인의 references)"
}
case_read_line_removed() {
  fresh; drop_read finish.md; refuses finish.md read_line_removed
  fresh; drop_read codex-review.md; refuses codex-review.md "read_line_removed(codex 절차)"
}
case_read_line_added() {
  fresh; printf '\nRead ${CLAUDE_PLUGIN_ROOT}/references/workspace-convention.md\n' >> "$CS"; refuses workspace-convention.md read_line_added
  fresh; printf '\nRead ${CLAUDE_PLUGIN_ROOT}/references/e2e.md\n' >> "$CS"; refuses e2e.md "read_line_added(같은 파일 두 번)"
}
case_read_line_in_part() {
  fresh; printf '\nRead ${CLAUDE_PLUGIN_ROOT}/references/e2e.md\n' >> "$CP/finish.md"; refuses finish.md read_line_in_part
}
case_front_part() {
  # 압축 뒤 다시 붙는 것은 모델에게 실린 글의 앞 20,000자다. 플러그인 경로 · 사전 검사의 출력 · 호출 인자를 채워 잰다.
  look front "$SKILL"; printf '%s\n' "$GOT" | sed 's/^/      /'
  all_ok 5 "front_part: 압축 뒤에도 필요한 것의 끝이 모두 앞 20,000자 안이다"
}
case_switch_before_read() {
  look switches "$SKILL"
  all_ok 6 "switch_before_read: 끄기 변수와 걷지 않는 실행의 조건이 그 파일의 Read 줄보다 앞이다"
}
case_part_heads() {
  look heads "$PLUGIN_ROOT" "${RECONSTRUCT_PARTS[@]}"
  all_ok 6 "part_heads: 여섯 단계 파일의 머리에 시작에 필요한 것 · 끝나는 조건 · 다음 단계가 있고, 긴 파일의 차례가 제목과 같다"
}
case_anchors() {
  local f files=("$SKILL")
  for f in "${RECONSTRUCT_PARTS[@]}"; do files+=("$PLUGIN_ROOT/$f"); done
  look anchors "${files[@]}"
  all_ok "$(cat "${files[@]}" | grep -o '](#[^)]*)' | wc -l | tr -d ' ')" "anchors: 본문과 단계 파일의 링크가 모두 같은 파일의 제목으로 풀린다"
  printf '# 제목\n\n[없음](#final-verdict)\n' > "$T/broken.md"; look anchors "$T/broken.md"
  assert_grep "$GOT" '^broken.md #final-verdict.NO ' "anchors: 다른 파일의 제목을 가리키는 링크를 잡는다(양성 대조)"
}

case_all_parts_in
case_part_added
case_part_removed
case_read_line_removed
case_read_line_added
case_read_line_in_part
case_front_part
case_switch_before_read
case_part_heads
case_anchors
finish

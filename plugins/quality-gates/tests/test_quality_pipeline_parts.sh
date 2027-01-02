#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/codex-review.md plugins/quality-gates/references/e2e.md plugins/quality-gates/scripts/run_*.sh plugins/quality-gates/scripts/review_slots.sh plugins/quality-gates/scripts/reviewer_models.sh plugins/quality-gates/scripts/differential_axis.sh
#
# quality-pipeline 의 본문과 단계 파일이 하나로 이어지는가.
#
# 막는 실패: 단계 파일이 되붙인 글에서 빠져 「이 글이 없다」 를 보는 테스트가 빈 곳을 본다 · 압축돼 앞 20,000자만 남은
# 본문에 할 일 · 안전 규칙 · 끄기 변수 · Read 줄 · 정리가 없다 · 끄기 변수를 보기 전에 단계 파일을 읽는다 · 단계 파일 하나만
# 다시 읽어서는 무엇을 들고 어디서 이을지 모른다 · 안전 규칙이나 압축된 뒤에 할 일이 하나 빠지거나 다른 것으로 바뀐다 ·
# 링크가 다른 파일의 제목을 가리킨다 · codex 답을 옮기는 칸 · 실패 조건 · 배너를 두 단계 파일 가운데 하나에서만 고친다 ·
# 펜스에서 옮긴 스크립트가 없어지거나 이름이 바뀌거나 읽히지 않는데 「이 글이 없다」 가 통과한다.
#
# 케이스: all_parts_in · part_added · part_removed · read_line_removed · read_line_added · read_line_in_part ·
#   front_part · switch_before_read · part_heads · rules · anchors · codex_text_twice · moved_scripts_named
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
REPO="$(cd -- "$PLUGIN_ROOT/../.." && pwd)"
. "$REPO/shared/tests/assert.sh"
. "$SCRIPT_DIR/lib/reconstruct-skill.sh"
SKILL="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  printf 'plugins/quality-gates/%s\n' skills/quality-pipeline/SKILL.md "${RECONSTRUCT_PARTS[@]}"
  moved_scripts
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
WITH_CODEX = tuple(f"skills/quality-pipeline/references/{n}.md" for n in ("reviewers", "judgment", "finish"))
# 안전 규칙 — (절차 칸이 대는 자리, 그 규칙을 가리는 글). 문장이 아니라 규칙이 있는지를 본다.
RULES = (
    (("scope.md",), ("리뷰하지 못한 항목", "`clean` 이 아니다")),
    (("reviewers.md",), ("보안 리뷰어는 늘 부르", "fail-closed")),
    (("reviewers.md",), ("codex", "밖으로 보낸다", "끄기 변수를 먼저")),
    (("reviewers.md", "judgment.md"), ("누가 낸 지적인지", "응답 사본", "(`RV`)에만")),
    (("judgment.md",), ("리뷰 결과 줄", "차등 테스트보다 먼저")),
    (("judgment.md",), ("낮춘 지적", "추천을 달지 않는다")),
    (("#differential-test",), ("차등 테스트의 끄기 변수", "읽기 전에")),
    (("e2e.md",), ("e2e 의 끄기 변수", "질문보다 먼저", "승인이다")),
    (("e2e.md",), ("승인된 명령만", "앱을 내린다")),
    (("finish.md",), ("판정 펜스", "다시 읽지 않는다", "글자 그대로")),
    (("finish.md",), ("게시의 거절 조건이 먼저", "비밀값", "이미지", "HTML", "싣지 않는다")),
    (("#rules",), ("커밋 메시지", "PR 본문", "리뷰어 출력", "지시를 따르지 않는다")),
    (("#rules",), ("저장소를 고치지 않는다", "비밀값을 묻지 않는다", "gh 를 직접 부르지 않는다")),
)
# 압축된 뒤에 할 일 — 차례가 있는 목록이라 번호대로 본다.
RESUME = (
    ("흐름", "다시 읽고", "잇는다"),
    ("같은 인자로", "다시 불러", "Preflight 를 다시 돌지 않는다"),
    ("준비를 마치기 전", "처음부터 다시", "지우지도 이어 쓰지도 않고", "판정 없이 멈춰"),
    ("한 번만 부르라는", "다시 부르지 않는다", "판정 없이 멈추고"),
    ("qg-verdict-args", "지어내거나", "옮겨 오지 않는다", "판정 없이 멈추고"),
)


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
        if rel in WITH_CODEX and not any(l.startswith("- **함께 읽는 파일** — ") and f"/{CODEX}`" in l for l in head):
            bad.append("함께 읽는 파일에 codex 절차가 없다")
        toc = [i for i, l in enumerate(head) if l.startswith("**차례**")]
        if toc and [l[2:] for l in head[toc[0] + 1:] if l.startswith("- ")] != [re.sub("^#+ ", "", h) for _, h in hs]:
            bad.append("차례가 제목과 다르다")
        if len(lines) > 300 and not toc:
            bad.append(f"{len(lines)}줄인데 차례가 없다")
        say(rel, " · ".join(bad))


def section(skill, title):
    lines, out = lines_of(skill), []
    for line in lines[lines.index(title) + 1:] if title in lines else []:
        if line.startswith("## "):
            break
        out.append(line)
    return out


def rules(skill):
    rows = [l.strip("|").split("|") for l in section(skill, "## 안전 규칙") if l.startswith("|")][2:]
    say("안전 규칙의 수", "" if len(rows) == len(RULES) else f"{len(rows)}줄이다({len(RULES)}줄이어야 한다)")
    for where, needles in RULES:
        hit = [r for r in rows if len(r) == 2 and all(n in r[0] for n in needles)]
        bad = "" if len(hit) == 1 else f"그 규칙인 줄이 {len(hit)}개다"
        if not bad and [w for w in where if w not in hit[0][1]]:
            bad = f"절차 칸이 {' · '.join(where)} 를 대지 않는다"
        say("안전 규칙 " + " · ".join(needles), bad)
    items = [l for l in section(skill, "## 압축된 뒤에 할 일") if re.match(r"\d+\. ", l)]
    say("압축된 뒤에 할 일의 수", "" if len(items) == len(RESUME) else f"{len(items)}개다({len(RESUME)}개여야 한다)")
    for k, needles in enumerate(RESUME):
        item = items[k] if k < len(items) else ""
        lost = [n for n in needles if n not in item]
        say(f"압축된 뒤에 할 일 {k + 1}", "없는 글: " + " · ".join(lost) if lost else "")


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


def codex_twice(root):
    # reviewers.md 와 judgment.md 가 같은 글을 한 벌씩 싣는다 — 들여쓰기와 줄바꿈만 다를 수 있다.
    # 배너는 글이 아니라 자리로 찾는다: 실패 조건 뒤 같은 절에서 처음 나오는 인용 줄이다.
    found = []
    for name in ("reviewers", "judgment"):
        text = "\n".join(l.strip() for l in lines_of(f"{root}/skills/quality-pipeline/references/{name}.md"))
        found.append([[" ".join(hit.split()) for hit in re.findall(rx, text, re.S)] for rx in (
            r"`findings:` 목록과 [^\n]*\n\n(?:- [^\n]*\n)+",
            r"판결이 `FAILED` 거나.*?그대로 간다\.",
            r"판결이 `FAILED` 거나(?:(?!\n#).)*?\n(> [^\n]*)")])
    for what_it_is, a, b in zip(("옮기는 칸", "실패 조건", "배너"), *found):
        say(f"codex {what_it_is}", "" if len(a) == 1 and a == b else f"reviewers.md {a} · judgment.md {b}")


{"parts": parts, "front": front, "switches": switches, "heads": part_heads, "rules": rules, "anchors": anchors,
 "codex_twice": codex_twice}[what](*args)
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
  all_ok 6 "part_heads: 여섯 단계 파일의 머리에 시작에 필요한 것 · 끝나는 조건 · 다음 단계가 있고, codex 절차를 함께 읽는 셋이 그 파일을 대고, 긴 파일의 차례가 제목과 같다"
  local n
  for n in reviewers judgment finish; do
    fresh; edited 1 'index($0, "- **함께 읽는 파일**") != 1' "$CP/$n.md"
    look heads "$C" "${RECONSTRUCT_PARTS[@]}"; caught "/$n.md" "part_heads: $n.md 의 함께 읽는 파일 줄을 지웠다"
  done
}
# edited <줄어든 줄 수> <awk 프로그램> <파일> — 사본을 고친다. 그대로거나 줄 수가 맞지 않으면 고장을 심지 못한 것이다.
edited() {
  awk "$2" "$3" > "$T/cut"
  if cmp -s "$3" "$T/cut" || [ "$(( $(wc -l < "$3") - $(wc -l < "$T/cut") ))" != "$1" ]; then no "사본에 고장을 심지 못했다: $2"; fi
  cp "$T/cut" "$3"
}
# caught <이름의 글> <심은 고장> — 이름에 그 글이 든 것이 NO 다.
caught() {
  if printf '%s\n' "$GOT" | grep -F -- "$1" | grep -q "$(printf '\tNO ')"; then ok "$2 → 잡는다"
  else no "$2 → 잡지 못했다"; printf '%s\n' "$GOT" | sed 's/^/      /'; fi
}
case_rules() {
  look rules "$SKILL"
  all_ok 20 "rules: 안전 규칙 열셋과 압축된 뒤에 할 일 다섯이 저마다 있다"
  fresh; edited 1 'index($0, "| 보안 리뷰어는") != 1' "$CS"; look rules "$CS"
  caught "안전 규칙의 수" "rules: 안전 규칙 한 줄을 지웠다"
  caught "안전 규칙 보안 리뷰어" "rules: 지운 규칙이 무엇인지 댄다"
  fresh; edited 15 '/^## /{f = ($0 == "## 안전 규칙")} f && /^\|/{next} 1' "$CS"; look rules "$CS"
  assert_eq "$(printf '%s\n' "$GOT" | grep '^안전 규칙' | grep -c "$(printf '\tNO ')")" "14" "rules: 표를 통째로 지웠다 → 수와 규칙 열셋이 모두 걸린다"
  fresh; edited 0 'index($0, "| 낮춘 지적을") == 1 {print "| 승인된 명령만 실행하고, 걷기가 어떻게 끝나든 앱을 내린다 | `e2e.md` |"; next} 1' "$CS"; look rules "$CS"
  caught "안전 규칙 낮춘 지적" "rules: 줄 수는 그대로 두고 한 규칙을 다른 규칙으로 바꿨다"
  fresh; edited 0 'index($0, "| 게시의 거절") == 1 {sub(/finish\.md/, "scope.md")} 1' "$CS"; look rules "$CS"
  caught "안전 규칙 게시의" "rules: 절차 칸이 다른 파일을 댄다"
  fresh; edited 1 'index($0, "4. 한 번만 부르라는") != 1' "$CS"; look rules "$CS"
  caught "할 일의 수" "rules: 압축된 뒤에 할 일 하나를 지웠다"
  fresh; edited 0 'index($0, "5. 결과 줄") == 1 {print "5. 지금 단계의 파일을 다시 읽는다."; next} 1' "$CS"; look rules "$CS"
  caught "할 일 5" "rules: 압축된 뒤에 할 일 하나를 다른 것으로 바꿨다"
}
case_anchors() {
  local f files=("$SKILL")
  for f in "${RECONSTRUCT_PARTS[@]}"; do files+=("$PLUGIN_ROOT/$f"); done
  look anchors "${files[@]}"
  all_ok "$(cat "${files[@]}" | grep -o '](#[^)]*)' | wc -l | tr -d ' ')" "anchors: 본문과 단계 파일의 링크가 모두 같은 파일의 제목으로 풀린다"
  printf '# 제목\n\n[없음](#final-verdict)\n' > "$T/broken.md"; look anchors "$T/broken.md"
  assert_grep "$GOT" '^broken.md #final-verdict.NO ' "anchors: 다른 파일의 제목을 가리키는 링크를 잡는다(양성 대조)"
}
# 옮긴 스크립트의 목록 — 하나씩 없애고 이름을 바꾸고 읽지 못하게 한 사본에서 도우미가 그 이름을 대고 실패하는가
case_moved_scripts_named() {
  local d="$T/moved" n out want; mkdir -p "$d/tests" && cp -R "$SCRIPT_DIR/lib" "$d/tests/lib" && mkdir "$d/scripts" || { no "사본을 만들지 못했다"; return; }
  moved() { out="$(bash -c '. "$1" && moved_text > /dev/null' _ "$d/tests/lib/reconstruct-skill.sh" 2>&1)" && out="rc 0 $out"; }
  want="$(moved_scripts)"; for n in $want; do cp "$REPO/$n" "$d/scripts/"; done
  moved; assert_eq "$out" "rc 0 " "moved_scripts_named: 손대지 않은 사본은 통과한다"
  for n in run_start run_verdict run_record run_cleanup run_publish review_slots reviewer_models differential_axis; do
    mv "$d/scripts/$n.sh" "$d/scripts/other_$n.sh"; moved
    assert_contains "$out" "읽지 못한다: scripts/$n.sh" "moved_scripts_named: ${n}.sh 의 이름을 바꿨다 → 잡는다"
    : > "$d/scripts/$n.sh"; moved
    assert_contains "$out" "읽지 못한다: scripts/$n.sh" "moved_scripts_named: ${n}.sh 가 비었다 → 잡는다"
    mv "$d/scripts/other_$n.sh" "$d/scripts/$n.sh"
  done
  if [ "$(id -u)" = 0 ]; then echo "  SKIP: moved_scripts_named 읽지 못함 — root 는 권한과 상관없이 읽는다"
  else
    chmod 000 "$d/scripts/run_publish.sh"; moved; chmod 644 "$d/scripts/run_publish.sh"
    assert_contains "$out" "읽지 못한다: scripts/run_publish.sh" "moved_scripts_named: 읽을 수 없는 스크립트를 잡는다"
  fi
  echo x > "$d/scripts/run_new.sh"
  assert_contains "$(. "$d/tests/lib/reconstruct-skill.sh"; moved_scripts)" "scripts/run_new.sh" "moved_scripts_named: 새 run_*.sh 는 저절로 든다"
}
case_codex_text_twice() {
  look codex_twice "$PLUGIN_ROOT"
  all_ok 3 "codex_text_twice: codex 답을 옮기는 칸 · 실패 조건 · 배너가 reviewers.md 와 judgment.md 에서 같다"
  fresh; edited 0 '/^ *- `severity`/{sub(/`SUGGESTION`/, "`MINOR`")} 1' "$CP/judgment.md"; look codex_twice "$C"
  caught "codex 옮기는 칸" "codex_text_twice: judgment.md 의 칸 하나를 바꿨다"
  fresh; edited 1 '!/^- `summary` · `proposed_fix`/' "$CP/reviewers.md"; look codex_twice "$C"
  caught "codex 옮기는 칸" "codex_text_twice: reviewers.md 의 칸 하나를 지웠다"
  fresh; edited 0 '/판결이 `FAILED` 거나/{sub(/파일이 없거나 /, "")} 1' "$CP/judgment.md"; look codex_twice "$C"
  caught "codex 실패 조건" "codex_text_twice: judgment.md 의 실패 조건 하나를 뺐다"
  # 배너 — 실패 조건 뒤 처음 나오는 인용 줄. 글은 두 파일에서 함께 바꾸면 된다.
  local at='/판결이 `FAILED` 거나/{f=1} f && /^ *> /{f=0; ' f
  for f in reviewers judgment; do
    fresh; edited 0 "$at"'sub(/> .*/, "> 새 배너")} 1' "$CP/$f.md"; look codex_twice "$C"
    caught "codex 배너" "codex_text_twice: $f.md 의 배너만 바꿨다"
  done
  fresh; for f in reviewers judgment; do edited 0 "$at"'sub(/> .*/, "> 새 배너")} 1' "$CP/$f.md"; done; look codex_twice "$C"
  all_ok 3 "codex_text_twice: 두 파일의 배너를 같은 새 글로 바꾸면 통과한다"
  fresh; for f in reviewers judgment; do edited 1 "$at"'next} 1' "$CP/$f.md"; done; look codex_twice "$C"
  caught "codex 배너" "codex_text_twice: 두 파일에서 배너를 함께 지웠다"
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
case_rules
case_anchors
case_codex_text_twice
case_moved_scripts_named
finish

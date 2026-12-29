#!/usr/bin/env bash
# reconstruct-skill.sh — quality-pipeline 의 본문(SKILL.md)과 단계 파일을 한 글로 되붙인다.
# `source` 해서 `reconstruct_skill_md` 를 쓴다.
#
#   . ".../tests/lib/reconstruct-skill.sh"
#   if ! SKILL="$(reconstruct_skill_md "$SKILL_REAL")"; then echo "FAIL: 되붙이기 실패"; exit 1; fi
#   trap 'rm -f "$SKILL"' EXIT
#
# 본문에서 홀로 선 `Read …/<파일>.md` 줄(맨 펜스 안이면 그 펜스째)을 그 파일의 글로 바꾼다. 「이 글이 있다 · 없다」 와
# 한 파일 안의 순서를 보는 테스트가 본문만 보면, 글이 단계 파일로 간 뒤 「없다」 가 빈 곳을 보며 통과한다.
# 자리가 뜻인 확인(끄기 변수가 Read 줄보다 앞인가)은 본문을 그대로 본다. 단계 사이의 실행 순서도 여기서 보지 않는다 —
# judgment.md 는 차등 테스트 앞뒤로 두 번 쓰지만 한 번만 붙으므로, 그 순서는 본문의 흐름 표에 있다.
#
# 목록은 아래 배열 하나이고 차례는 흐름 표에 처음 나오는 차례다. 배열 · 단계 파일의 폴더 · 본문의 Read 줄이 서로 다르면
# 다른 것의 이름을 stderr 에 내고 실패한다(rc 1, stdout 없음). 실패했을 때 본문만 읽고 가면 안 된다.
#
# 끼울 때 첫 줄의 `# ` 제목은 버린다. e2e.md 의 절은 한 칸 내린다 — `## e2e` 창이 다음 `## ` 앞까지 걷기 절차를 품는다.
RECONSTRUCT_PARTS=(
  skills/quality-pipeline/references/scope.md
  skills/quality-pipeline/references/reviewers.md
  references/codex-review.md
  skills/quality-pipeline/references/judgment.md
  skills/quality-pipeline/references/differential-test.md
  references/e2e.md
  skills/quality-pipeline/references/finish.md
)
# 되붙이지 않는 것: 실행 절차가 없는 자료 설명.
RECONSTRUCT_NOT_PARTS=(skills/quality-pipeline/references/state-file-format.md)

# reconstruct_sources — 되붙인 글이 읽는 파일의 레포 기준 경로. `# guards:` 를 둔 테스트의 --emit-scanned 가 쓴다.
reconstruct_sources() { printf 'plugins/quality-gates/%s\n' skills/quality-pipeline/SKILL.md "${RECONSTRUCT_PARTS[@]}"; }

# 펜스에서 옮긴 셸 스크립트. 펜스에 「없다」 를 보던 확인은 이 스크립트들도 본다.
MOVED_SCRIPTS=(run_start run_verdict run_record run_cleanup run_publish review_slots reviewer_models differential_axis)

# moved_scripts — 그 스크립트들의 레포 기준 경로. 배열에 없는 run_*.sh 가 폴더에 생기면 그것도 낸다.
# 하나라도 없거나 비었거나 읽지 못하면 그 이름을 stderr 에 내고 rc 1 이다 — 이름을 바꾼 스크립트는 배열도 고쳐야 한다.
moved_scripts() {
  local dir f n rc=0 names=" ${MOVED_SCRIPTS[*]} "
  dir="$(dirname "${BASH_SOURCE[0]}")/../../scripts"
  for f in "$dir"/run_*.sh; do
    n="$(basename "$f" .sh)"
    case "$names" in *" $n "*) ;; *) [ "$n" = 'run_*' ] || names="${names}${n} " ;; esac
  done
  for n in $names; do
    printf 'plugins/quality-gates/scripts/%s.sh\n' "$n"
    grep -q '[^[:space:]]' "$dir/$n.sh" 2>/dev/null || { echo "reconstruct-skill.sh: 옮긴 스크립트가 없거나 비었거나 읽지 못한다: scripts/${n}.sh" >&2; rc=1; }
  done
  return "$rc"
}

# moved_text — 그 스크립트들의 글을 이어서 낸다. moved_scripts 가 실패하면 아무 글도 내지 않고 rc 1 이다.
moved_text() {
  local list f
  list="$(moved_scripts)" || return 1
  for f in $list; do cat "$(dirname "${BASH_SOURCE[0]}")/../../scripts/${f##*/}" || return 1; done
}

# reconstruct_skill_md <SKILL.md 절대경로> [빼고 붙일 단계 파일의 이름] — 되붙인 글의 경로를 낸다.
# 둘째 인자는 그 파일을 따로 읽는 테스트가 쓴다. 그 파일의 자리에는 Read 줄이 그대로 남는다(목록은 똑같이 견준다).
reconstruct_skill_md() {
  local out
  out="$(mktemp "${TMPDIR:-/tmp}/reconstructed-skill.XXXXXX")" || return 1
  if python3 -I -X utf8 - "$1" "$out" "${2:-}" "${#RECONSTRUCT_PARTS[@]}" "${RECONSTRUCT_PARTS[@]}" "${RECONSTRUCT_NOT_PARTS[@]}" <<'PY'
import os
import re
import sys

skill, out, leave, n = *sys.argv[1:4], int(sys.argv[4])
parts, not_parts = sys.argv[5:5 + n], sys.argv[5 + n:]
root = os.path.normpath(os.path.join(os.path.dirname(skill), "..", ".."))
READ = re.compile(r"[ \t]*Read[ \t]+(\S*references/\S+\.md)[ \t]*")
FENCE = re.compile(r"[ \t]*```")
bad = []


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().split("\n")


def part_text(rel):
    lines = read(os.path.join(root, rel))
    if not "".join(lines).strip():
        bad.append(f"빈 단계 파일이다: {rel}")
    fenced, body = False, []
    for line in lines:
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            if READ.fullmatch(line):
                bad.append(f"단계 파일 {rel} 안에 Read 줄이 있다: {line.strip()}")
            if not body and line.startswith("# "):
                continue
            if rel == "references/e2e.md" and line.startswith("## "):
                line = "#" + line
        body.append(line)
    return body


here = "skills/quality-pipeline/references"
folder = os.path.join(root, here)
found = sorted(f"{here}/{name}" for name in os.listdir(folder)) if os.path.isdir(folder) else []
for rel in found:
    if rel not in parts + not_parts:
        bad.append(f"목록에 없는 파일이 폴더에 있다: {rel}")
for rel in parts + not_parts:
    if not os.path.isfile(os.path.join(root, rel)):
        bad.append(f"목록의 파일이 없다: {rel}")

body, reads = read(skill), []
for i, line in enumerate(body):
    m = READ.fullmatch(line)
    if m:
        reads.append((i, m.group(1).replace("${CLAUDE_PLUGIN_ROOT}/", "", 1)))
names = [rel for _, rel in reads]
for rel in parts:
    if names.count(rel) != 1:
        bad.append(f"본문의 Read 줄이 {names.count(rel)}개다(하나여야 한다): {rel}")
for rel in names:
    if rel not in parts:
        bad.append(f"목록에 없는 파일의 Read 줄이 본문에 있다: {rel}")
if not bad and names != parts:
    bad.append("본문의 Read 줄 차례가 목록과 다르다: " + " · ".join(names))
if leave and leave not in [os.path.basename(rel) for rel in parts]:
    bad.append(f"빼고 붙이라는 파일이 목록에 없다: {leave}")
if not bad:
    at = {i: rel for i, rel in reads if os.path.basename(rel) != leave}
    text, i = [], 0
    while i < len(body):
        if body[i].strip() == "```" and i + 2 < len(body) and i + 1 in at and body[i + 2].strip() == "```":
            text += part_text(at[i + 1])
            i += 3
        elif i in at:
            text += part_text(at[i])
            i += 1
        else:
            text.append(body[i])
            i += 1
if bad:
    for line in bad:
        print("reconstruct-skill.sh: " + line, file=sys.stderr)
    sys.exit(1)
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(text))
PY
  then printf '%s\n' "$out"; return 0; fi
  rm -f "$out"
  return 1
}

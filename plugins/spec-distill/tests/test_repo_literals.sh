#!/usr/bin/env bash
# R5 AC29 — 리더 skill · reference · 새 스크립트 · 통합 리뷰어에 레포 전용 리터럴(기본 브랜치 이름 · 브랜치 접두 ·
# 레포 구조 경로 · 모델 이름)이 없다. 외부 도구 기본 경로와 자기 상태 경로는 repo_defaults.py 상수에만 있다.
# 이빨은 변이로 잰다 — 표기 · 값 · 위치 · 부정문 네 축, 그리고 대상 하나하나가 실제로 읽히는지.
# 알려진 한계(리뷰가 본다): 문자열 이어 붙이기(`"ori" + "gin/main"`) · 쪼갠 경로 조각 · main/master 가 아닌 다른
# 원격 · 브랜치 이름 · 목록에 없는 모델 표기.
# 면제는 줄 꼴 하나 — 처분 앵커 줄(`**처분** — consumer=<경로>`, 앞의 `//` · `#` 허용)의 consumer 값만 지우고 나머지는
# 스캔한다. 그 값은 레포 기준 추적 경로여야 하고 그 꼴은 shared/tests/test_dispatch_disposition.sh 가 집행한다.
# 펜스 꼴 축(R8 AC4): 해결자 값을 받는 줄은 `<V>="$(… get …)" || <V>=""` 이고 다음 비지 않은 줄이 빈 값을 확인한다.
# `git add --` 로 경로를 정하는 펜스는 add 앞에서 add 의 경로 변수마다 해결자 판정(check-path · roadmap-check, `|| … exit`)을
# 거친다 — 판정 줄이 그 변수를 직접 받거나, 그 변수가 판정받은 변수에서 명령 치환 없는 대입으로만 나온다. 로드맵 판정
# (check-path roadmaps_dir · roadmap-check)을 하나라도 부르는 펜스는 둘 다 부른다(자리와 표지는 다른 검사다).
# 예외는 변수 `GUIDE`(사용자가 승인한 지시 파일) 하나다 — 레포마다 이름과 자리가 달라 해결자가 판정할 폴더가 없어서, 작업 트리 안이고
# 링크를 거치지 않는지 보는 `state_path.py path-inside --root "$top" …` 줄(`|| … exit`)이 그 변수를 받으면 판정으로 센다.
# `GUIDE` 에서 나온 변수는 판정된 것으로 세지 않는다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_repo_literals.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SD="$ROOT/plugins/spec-distill"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
# 스크립트는 리더 쪽 것을 싣는다 — 지휘 문서가 부르는 것, 그것들이 불러오는 이 폴더의 모듈, qg_review_* · lookout_*.
# 정본이 shared/ 에 있는 링크(reclaim.py 는 전부터 있어 둔다)와 single_roadmap.py · team_write.py 가 불러오는 결과물 쪽 모듈(check_brief.py · record_source.py 들)은 싣지 않는다. 리더 쪽인데 뺀 것 다섯은 걸리는 글자가 레포에 박은 값이 아니다:
#   conductor_state.py · job_guard.py — 이 플러그인 자신의 판을 읽는 `plugin.json` 경로(job_guard.py 는 설명의 `main..tip` 도)
#   check_bundle_coverage.py — 설명 글의 「git show 로 읽은 글과 main 트리」
#   roadmap_render.py — 머리 설명이 가리키는 설계문서 경로
#   user_words.py — 설명 글이 백틱으로 적은 함수 이름 `main`
TARGETS="skills/epic-conductor/SKILL.md references/conducting.md references/conducting-step-1.md references/conducting-step-2.md references/conducting-step-3.md references/conducting-step-4.md references/conducting-step-5.md references/conducting-step-6.md references/conducting-step-7.md references/conducting-resume.md references/conducting-team.md references/conducting-manual.md references/conductor-dispatch.md references/conductor-remote.md scripts/merge_check.py scripts/conductor_ledger.py agents/integration-reviewer.md skills/intent-sync/SKILL.md skills/context-build/SKILL.md skills/context-build/references/finishing.md skills/roadmap-draft/SKILL.md skills/roadmap-draft/references/pr-merge.md skills/context-build/references/state-file.md skills/spec-review/SKILL.md references/redecompose.md scripts/control_plane.py scripts/state_path.py scripts/roadmap_status.py scripts/walk_table.py scripts/conductor_branch.py scripts/conductor_status.py scripts/leader_seat.py references/conductor-state-branch.md skills/epic-conductor/references/qg-review.md skills/epic-conductor/references/merge-prep.md scripts/merged_pr_range.py scripts/conductor_sync.py scripts/conductor_toc.py scripts/conductor_note.py scripts/merge_prep.py scripts/reclaim.py scripts/single_roadmap.py scripts/roadmap_write.py scripts/team_write.py scripts/branch_tip.py scripts/deferral.py scripts/gc_common.py scripts/gh_repo.py scripts/gone_specs.py scripts/holder_history.py scripts/human_lines.py scripts/job_results.py scripts/ledger_lock.py scripts/ledger_marker.py scripts/owner_record.py scripts/resume_notice.py scripts/review_intents.py scripts/rules_copy.py scripts/session_record.py scripts/start_bundle.py scripts/team_check.py scripts/team_files.py scripts/team_rules.py scripts/team_status.py scripts/workflow_superpowers.py scripts/qg_review_state.py scripts/qg_review_file.py scripts/qg_review_archive.py scripts/lookout_collect.py scripts/lookout_doc.py scripts/lookout_epics.py scripts/lookout_github.py scripts/lookout_install.py scripts/lookout_sessions.py scripts/user_words_model.py"
if [ "${1:-}" = "--emit-scanned" ]; then  # test_conducting_lock_targets.sh 가 읽는다 — 대상 목록(레포 상대경로)
  for t in $TARGETS; do printf 'plugins/spec-distill/%s\n' "$t"; done
  exit 0
fi
scan() {  # scan <파일...> — 걸린 줄을 `<파일>:<줄>: <종류>` 로
  SCAN_DEPS="$SD/scripts" PYTHONIOENCODING=utf-8 python3 -I - "${SCAN_DEFS:-$SD/scripts}" "$@" <<'PY'
import os, re, sys
sys.path.insert(0, os.environ["SCAN_DEPS"])  # 사본 모듈이 import 하는 이웃 모듈(roadmap_model 등)
sys.path.insert(0, sys.argv[1])
import repo_defaults as R
consts = sorted(v for k, v in vars(R).items() if k.isupper() and isinstance(v, str) and "/" in v)
bare = sorted(v for k, v in vars(R).items() if k.isupper() and isinstance(v, str) and v and "/" not in v)
bare_rx = [(v, re.compile("[\"']" + re.escape(v) + "[\"']")) for v in bare]
const_rx = [(c, re.compile(r"(?<![\w/.-])" + re.escape(c)) if c.endswith("/") else re.compile(re.escape(c))) for c in consts]
git_rx = re.compile(r"(?<![\w/.-])(?:main|master)(?![\w/.-])")
if not consts:
    print("상수 없음 — 허용 목록이 비었다(락이 공허하다)")
rules = [
    ("기본 브랜치 이름", re.compile(r"origin/(?:main|master)(?![\w-])|refs/heads/(?:main|master)(?![\w-])|[\"'`](?:main|master)[\"'`]|(?<![\w/.-])(?:main|master)\.\.\.?")),
    ("브랜치 접두", re.compile(r"(?<![\w/.-])(?:feature|fix)/")),
    ("레포 구조 경로", re.compile(r"docs/superpowers|\.superpowers|plugins/spec-distill|\.claude/worktrees")),
    ("모델 이름", re.compile(r"(?i)(?<![a-z])(?:opus|sonnet|haiku|fable)(?![a-z])|gpt-")),
]
anchor_rx = re.compile(r"^(\s*(?:(?://|#)\s*)?\*\*처분\*\* — consumer=)\S+")
for path in sys.argv[2:]:
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = anchor_rx.sub(r"\1", line)
            for kind, rx in rules:
                if rx.search(line):
                    print("%s:%d: %s" % (path, n, kind))
            if "git " in line and git_rx.search(line):
                print("%s:%d: git 명령의 기본 브랜치 이름" % (path, n))
            for v, brx in bare_rx:
                if brx.search(line):
                    print("%s:%d: 상수 %s" % (path, n, v))
            for c, crx in const_rx:
                if crx.search(line):
                    print("%s:%d: 상수 %s" % (path, n, c))
PY
}
files=()
for t in $TARGETS; do
  [ -f "$SD/$t" ] && ok "대상이 있다: $t" || no "대상이 없다: $t"
  files+=("$SD/$t")
done
main_out="$(scan "${files[@]}")"; main_rc=$?
assert_eq "${main_rc}:${main_out}" "0:" "대상 전부에 레포 전용 리터럴이 없다(스캔 종료 코드 0)"
# 양성 대조 · 변이 — 대상마다 사본에 한 줄을 넣으면 잡힌다(대상이 실제로 읽힌다)
mut() {  # mut <대상> <넣을 줄> — 사본에 줄을 넣고 그 사본만 스캔
  local c="$T/$(basename "$1").mut"
  cp "$SD/$1" "$c" && printf '\n%s\n' "$2" >> "$c" && scan "$c"
}
for t in $TARGETS; do
  [ -n "$(mut "$t" 'x origin/main y')" ] && ok "변이(대상 ${t}): 넣은 줄을 잡는다" || no "변이(대상 ${t}): 못 잡는다 — 이 대상은 스캔되지 않는다"
done
# 한 번의 전체 스캔이 모든 사본을 다 읽는다
mkdir "$T/six" && six=()
for t in $TARGETS; do
  d="$T/six/$(echo "$t" | tr '/' '_')"
  cp "$SD/$t" "$d" && printf '\n%s\n' 'x origin/main y' >> "$d" && six+=("$d")
done
six_out="$(scan "${six[@]}")"; six_rc=$?
assert_eq "$six_rc" "0" "전체 한 번 스캔의 종료 코드"
for d in "${six[@]}"; do
  case "$six_out" in *"$d:"*) ok "전체 한 번 스캔: $(basename "$d") 를 읽는다" ;; *) no "전체 한 번 스캔: $(basename "$d") 를 못 읽는다" ;; esac
done
# 상수 반복의 양성 대조 — 정규식 규칙과 겹치지 않는 가짜 상수를 심은 모듈로 잡힌다
mkdir "$T/shim" && cp "$SD/scripts/repo_defaults.py" "$T/shim/repo_defaults.py" && printf '\nZZ_PROBE = "zz-probe/dir/"\nZZ_BARE = "zz-bare"\n' >> "$T/shim/repo_defaults.py"
probe="$(SCAN_DEFS="$T/shim" mut skills/epic-conductor/SKILL.md 'see zz-probe/dir/x here')"
[ -n "$probe" ] && ok "변이: 가짜 상수(슬래시 있음)를 잡는다" || no "변이: 상수 반복에 이빨이 없다"
probe="$(SCAN_DEFS="$T/shim" mut skills/epic-conductor/SKILL.md 'x = "zz-bare"')"
[ -n "$probe" ] && ok "변이: 가짜 상수(슬래시 없음, 따옴표 꼴)를 잡는다" || no "변이: 슬래시 없는 상수 반복에 이빨이 없다"
probe="$(SCAN_DEFS="$T/shim" mut skills/epic-conductor/SKILL.md 'zz-bare prose')"
[ -z "$probe" ] && ok "음성 대조: 따옴표 없는 zz-bare 는 잡지 않는다" || no "음성 대조: 따옴표 없는 zz-bare 를 잘못 잡는다"
for line in 'git diff main...HEAD' 'git merge-base main HEAD' '"main...HEAD"' '.superpowers' 'docs/superpowers' 'x = "conductor"' "d = 'merge-check'" \
            'git diff origin/main...HEAD' 'refs/heads/master' 'branch == "main"' "base = 'master'" 'feature/epic-x' 'x = "feature/y"' 'fix/typo' \
            'docs/superpowers/specs/x.md' '.superpowers/sdd/p/progress.md' 'plugins/spec-distill/scripts' '.claude/worktrees/x' \
            'model: opus' 'Sonnet 으로' 'FABLE' 'haiku.' 'gpt-5' '# origin/main 을 쓰지 않는다' '```origin/master```'; do
  [ -n "$(mut skills/epic-conductor/SKILL.md "$line")" ] && ok "변이: 「${line}」 를 잡는다" || no "변이: 「${line}」 를 못 잡는다"
done
for line in 'def main(' 'if __name__ == "__main__":' 'sys.exit(main())' 'superpowers:brainstorming' 'conductor 는 지휘한다' 'git config user.name=merge-check' '"conductor_ledger.py"' 'opusculum' 'mainline' 'domain/main.py' 'prefix/feature/x'; do
  [ -z "$(mut skills/epic-conductor/SKILL.md "$line")" ] && ok "음성 대조: 「${line}」 는 잡지 않는다" || no "음성 대조: 「${line}」 를 잘못 잡는다"
done
# 허용 목록은 하나 — 상수 값 자체를 넣으면 잡힌다(상수 밖 같은 글자)
for c in $(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import repo_defaults as R
print(" ".join(sorted(v for k, v in vars(R).items() if k.isupper() and isinstance(v, str) and "/" in v)))' "$SD/scripts"); do
  [ -n "$(mut scripts/merge_check.py "X = \"$c\"")" ] && ok "변이: 상수 값 「${c}」 를 상수 밖에서 잡는다" || no "변이: 상수 값 「${c}」 를 못 잡는다"
done
# 처분 앵커 줄 — consumer 값만 면제다. 앵커 밖의 같은 경로 · 앵커 줄의 나머지는 잡는다.
anchor_path='plugins/spec-distill/scripts/docreview_route.py'
for line in "see ${anchor_path}" "**처분** — consumer=${anchor_path} · fail-open · disclosure=docs/superpowers/x" \
            "consumer=${anchor_path}" "- **처분** — consumer=${anchor_path} · fail-open"; do
  [ -n "$(mut skills/epic-conductor/SKILL.md "$line")" ] && ok "앵커 면제 밖: 「${line}」 를 잡는다" || no "앵커 면제 밖: 「${line}」 를 못 잡는다"
done
for line in "  // **처분** — consumer=${anchor_path} · fail-open · disclosure=x" "**처분** — consumer=${anchor_path} · fail-closed" \
            "# **처분** — consumer=${anchor_path} · fail-open"; do
  [ -z "$(mut skills/epic-conductor/SKILL.md "$line")" ] && ok "앵커 면제: 「${line}」 는 잡지 않는다" || no "앵커 면제: 「${line}」 를 잘못 잡는다"
done

# ── 펜스 꼴(R8 AC4) — 해결자 값의 rc · 빈 값 확인, git add 범위 펜스의 경로 판정 ─────────────
shape() {  # shape <파일...> — 어긋난 자리를 `<파일>:<줄>: <사유>` 로, 끝 줄은 `세었다: get <n> · add <m>`
  SHAPE_TESTS="$SD/tests" PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python3 -I - "$@" <<'PY'
import os, re, sys
sys.path.insert(0, os.environ["SHAPE_TESTS"])
from test_finishing_block_scope import bash_fences
GET = 'repo_defaults.py" get '
assign_rx = re.compile(r'^\s*([A-Za-z_][A-Za-z0-9_]*)="\$\(.*repo_defaults\.py" get [^)]*\)" \|\| \1=""\s*$')
add_rx = re.compile(r"git( -C \S+)? add --")
# 판정은 줄의 첫 명령이다 — 앞에 올 수 있는 것은 「그 변수가 비면 건너뛴다」 와 nosrc 뿐이라 한 줄로 적은 돌지 않는 갈래
# (`if false; then …`)의 판정은 세지 않는다. 여러 줄로 나눈 갈래 안의 판정은 가려내지 못한다
judge_rx = re.compile(r'^\s*(?:\[ -z "\$\w+" \] \|\| )?(?:nosrc )?python3 "[^"]*repo_defaults\.py" (?:check-path|roadmap-check) ')
judged_rx = re.compile(r'repo_defaults\.py" (check-path (\w+)|roadmap-check) "\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?"')
# 지시 파일(GUIDE)은 레포마다 이름과 자리가 달라 정해진 폴더가 없다 — 이 변수만 path-inside(작업 트리 안 · 링크 아님)를 판정으로 센다.
# 인자는 `"$V"` 나 `${V:+"$V"}` 꼴뿐이다 — `${DL:+"$GUIDE"}` 는 GUIDE 가 있어도 판정을 건너뛸 수 있어 세지 않는다
guide_rx = re.compile(r'^\s*python3 "[^"]*state_path\.py" path-inside --root "\$top"(?: (?:"\$\w+"|\$\{(\w+):\+"\$\1"\}))*? (?:"\$GUIDE"|\$\{GUIDE:\+"\$GUIDE"\}) ')
EXIT = r'\|\|.*\bexit\b'
# 스크립트는 멈추는 한 줄 함수를 둔다 — 이름이 아니라 본문이 `exit <0 이 아닌 수>` 로 끝나는지를 본다
stop_fn_rx = re.compile(r'^([a-z_]+)\(\) \{ (?:.*; )?exit [1-9][0-9]*; \}$')
use_rx = re.compile(r'\$\{?([A-Za-z_][A-Za-z0-9_]*)')


def assigns(line, name):
    return re.search(r'(?:^|[\s;)])' + name + '=', line) is not None


def refills(line, name):
    """빈 값이 아닌 대입 — 셸 단어 전체가 빈 따옴표뿐인 `X=""` 만 add 범위를 좁힐 뿐이라 다시 대입으로 치지 않는다.
    `X+=` · `${X:=…}` · `${X=…}` 는 늘 다시 대입이다."""
    if re.search(r'\b' + name + r'\+=', line) or re.search(r'\$\{' + name + r':?=', line):
        return True
    vals = re.findall(r'(?:^|[\s;)])' + name + r'=((?:"[^"]*"|\'[^\']*\'|[^\s;"\'])*)', line)
    return any(not re.fullmatch(r'(?:""|\'\')*', v) for v in vals)


def covered_vars(body, judged, barred=frozenset()):
    """판정받은 변수 + 명령 치환 없는 대입으로만 그것들에서 나온 변수(고정점). barred 는 덮지 않는다."""
    cov = set(judged)
    names = {m for l in body for m in re.findall(r'(?:^|[\s;)])([A-Za-z_][A-Za-z0-9_]*)=', l)}
    grew = True
    while grew:
        grew = False
        for v in names - cov - set(barred):
            lines = [l for l in body if assigns(l, v) and set(use_rx.findall(l)) - {v}]
            if lines and all("$(" not in l and "`" not in l and set(use_rx.findall(l)) - {v} <= cov for l in lines):
                cov.add(v)
                grew = True
    return cov
n_get = n_add = 0
for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    fns = {m.group(1) for m in map(stop_fn_rx.match, lines) if m}
    stop_rx = re.compile("|".join([EXIT] + [r'\|\| %s(?: |$)' % re.escape(n) for n in sorted(fns)]))
    # 스크립트(.sh)는 파일 전체가 펜스 하나다
    fences = [(1, len(lines), lines)] if path.endswith(".sh") else bash_fences("\n".join(lines))
    for i, line in enumerate(lines):
        if GET not in line:
            continue
        n_get += 1
        m = assign_rx.match(line)
        if not m:
            print("%s:%d: 해결자 값 줄이 rc 확인 꼴이 아니다" % (path, i + 1))
            continue
        v = m.group(1)
        nxt = next((l for l in lines[i + 1:] if l.strip()), "")
        if ('[ -n "$%s" ]' % v) not in nxt and ('[ -n "${%s}" ]' % v) not in nxt:
            print("%s:%d: 해결자 값 뒤 첫 줄이 빈 값을 확인하지 않는다" % (path, i + 1))
        elif not stop_rx.search(nxt):
            print("%s:%d: 해결자 값이 비면 셸을 멈추지 않는다(|| … exit 없음)" % (path, i + 1))
    for start, _end, body in fences:
        if not any(add_rx.search(l) for l in body):
            continue
        n_add += 1
        first_add = next(i for i, l in enumerate(body) if add_rx.search(l))
        judges = [l for l in body if judge_rx.match(l)]
        if not judges:
            print("%s:%d: git add 로 경로를 정하는 펜스가 check-path · roadmap-check 를 부르지 않는다" % (path, start))
            continue
        if not all(stop_rx.search(l) for l in judges):
            print("%s:%d: git add 로 경로를 정하는 펜스의 경로 판정이 거부되어도 셸을 멈추지 않는다(|| … exit 없음)" % (path, start))
        kinds, judged = set(), {}
        for i, l in enumerate(body[:first_add]):
            if judge_rx.match(l) and stop_rx.search(l):
                for m in judged_rx.finditer(l):
                    kinds.add(m.group(2) or "roadmap-check")
                    judged.setdefault(m.group(3), i)
        for i, l in enumerate(body[:first_add]):
            if guide_rx.match(l) and stop_rx.search(l):
                judged.setdefault("GUIDE", i)
        reassigned = {v for v, i in judged.items() if any(refills(l, v) for l in body[i + 1:first_add])}
        if kinds & {"roadmaps_dir", "roadmap-check"} and not {"roadmaps_dir", "roadmap-check"} <= kinds:
            print("%s:%d: 로드맵 폴더를 더하는 펜스가 check-path roadmaps_dir 와 roadmap-check 를 함께 부르지 않는다" % (path, start))
        ok_vars = set(judged) - reassigned   # GUIDE 는 자기만 덮는다 — 레포 어디든 될 수 있어 거기서 나온 경로(윗폴더 등)는 판정된 것이 아니다
        cov = covered_vars(body, ok_vars - {"GUIDE"}, reassigned | {"GUIDE"}) | (ok_vars & {"GUIDE"})
        added = {v for l in body if add_rx.search(l) for v in use_rx.findall(l.split(" add --", 1)[1])}
        for v in sorted(added - cov):
            if v in reassigned:
                print("%s:%d: git add 경로 $%s 를 판정 뒤 다시 대입한다" % (path, start, v))
            else:
                print("%s:%d: git add 경로 $%s 를 add 앞에서 판정하지 않는다" % (path, start, v))
print("세었다: get %d · add %d" % (n_get, n_add))
PY
}
shape_out="$(shape "${files[@]}")"
assert_eq "$(printf '%s\n' "$shape_out" | grep -v '^세었다: ')" "" "펜스 꼴: 해결자 값은 rc · 빈 값을 확인하고, git add 범위 펜스는 경로를 판정한다"
get_n="$(printf '%s\n' "$shape_out" | sed -n 's/^세었다: get \([0-9]*\) · add [0-9]*$/\1/p')"
add_n="$(printf '%s\n' "$shape_out" | sed -n 's/^세었다: get [0-9]* · add \([0-9]*\)$/\1/p')"
[ "${get_n:-0}" -ge 1 ] && ok "펜스 꼴(양의 짝): 해결자 값 줄 ${get_n}개를 읽었다" || no "펜스 꼴(양의 짝): 해결자 값 줄이 없다 — 위 단언이 공허하다"
[ "${add_n:-0}" -ge 2 ] && ok "펜스 꼴(양의 짝): git add 범위 펜스 ${add_n}개를 읽었다" || no "펜스 꼴(양의 짝): git add 범위 펜스가 ${add_n:-0}개 — 위 단언이 공허하다"
shape_mut() {  # shape_mut <대상> <sed 식> <기대 사유> <라벨> [nocheck] — 사본을 바꿔 그 사유가 나오는지
  local c="$T/shape-$(basename "$1")"
  sed "$2" "$SD/$1" > "$c"
  if [ "${5:-}" != nocheck ] && cmp -s "$SD/$1" "$c"; then no "변이(${4}): 사본이 그대로다 — 판정이 공허하다"; return; fi
  case "$(shape "$c")" in *"$3"*) ok "변이(${4}): 잡는다" ;; *) no "변이(${4}): 못 잡는다" ;; esac
}
RF_T=skills/intent-sync/SKILL.md
shape_mut "$RF_T" 's/ || IDIR=""$//' "rc 확인 꼴이 아니다" "rc 확인 지움"
shape_mut "$RF_T" '/^\[ -n "\$IDIR" \]/d' "빈 값을 확인하지 않는다" "빈 값 확인 지움"
shape_mut "$RF_T" 's/^\[ -n "\$IDIR" \] || .*$/[ -n "$IDIR" ] || true/' "비면 셸을 멈추지 않는다" "빈 값 확인을 || true 로"
# 걸음 5 의 기록 커밋 스크립트 — 판정은 `check-path intent_dir "$record"` 한 줄, add 는 `$record` 한 경로
RC_T=scripts/intent_record_commit.sh
# 고치지 않은 글과 스크립트는 걸리지 않고, 값 줄과 add 를 실제로 읽는다(아래 변이의 짝)
assert_eq "$(shape "$SD/$RF_T" "$SD/scripts/intent_worktree_check.sh" "$SD/$RC_T")" "세었다: get 2 · add 1" "펜스 꼴(의도 맞추기): 글과 스크립트 둘에 어긋난 자리가 없다"
CP='python3 "\$here\/repo_defaults\.py" check-path intent_dir "\$record"'
shape_mut "$RC_T" "s/^\\(${CP}\\) || .*\$/\\1/" "거부되어도 셸을 멈추지 않는다" "기록 커밋 check-path 의 rc 처리 지움"
shape_mut "$RC_T" "s/^\\(${CP}\\) || .*\$/\\1 || true/" "거부되어도 셸을 멈추지 않는다" "기록 커밋 check-path 를 || true 로"
shape_mut "$RC_T" "s/^\\(${CP}\\) || /\\1 \\&\\& /" "거부되어도 셸을 멈추지 않는다" "기록 커밋 check-path 의 || 를 && 로"
shape_mut "$RC_T" '/^stop() /s/; exit 1; }/; }/' "거부되어도 셸을 멈추지 않는다" "기록 커밋의 stop 함수에서 exit 지움"
shape_mut "$RC_T" '/^stop() /s/exit 1/exit 0/' "거부되어도 셸을 멈추지 않는다" "기록 커밋의 stop 함수를 exit 0 으로"
shape_mut "$RC_T" "/^${CP}/d" "check-path · roadmap-check 를 부르지 않는다" "기록 커밋의 record 판정 지움"
shape_mut "$RC_T" "s/^${CP}/# &/" "check-path · roadmap-check 를 부르지 않는다" "기록 커밋의 record 판정을 주석으로"
shape_mut "$RC_T" "s/^\\(${CP}\\)/if false; then \\1/" "check-path · roadmap-check 를 부르지 않는다" "기록 커밋의 record 판정을 돌지 않는 갈래로"
shape_mut "$RC_T" '/^git add -- "\$record"/{h;s/.*/record="$name"/;G;}' "git add 경로 \$record 를 판정 뒤 다시 대입한다" "기록 커밋의 판정과 add 사이 record 재대입"
shape_mut "$RC_T" '/^git add -- "\$record"/{h;s/.*/record="$(printf %s x)"/;G;}' "git add 경로 \$record 를 판정 뒤 다시 대입한다" "기록 커밋의 판정과 add 사이 record 명령 치환 재대입"
shape_mut "$RC_T" 's/^git add -- "\$record"/git add -- "$top"/' "git add 경로 \$top 를 add 앞에서 판정하지 않는다" "기록 커밋의 add 를 판정하지 않은 경로로"
rf_pre="$T/shape-pre-$(basename "$RC_T")"
sed "/^${CP}/{h;s/.*/record=\"\$name\"/;G;}" "$SD/$RC_T" > "$rf_pre"
if cmp -s "$SD/$RC_T" "$rf_pre"; then no "음성 대조(판정 앞 대입): 사본이 그대로다 — 판정이 공허하다"
else
  case "$(shape "$rf_pre")" in *"다시 대입한다"*|*"판정하지 않는다"*) no "음성 대조(판정 앞 대입): 판정 앞의 대입을 잘못 잡는다" ;;
    *) ok "음성 대조(판정 앞 대입): 판정 앞의 대입은 잡지 않는다" ;; esac
fi
FIN_T=skills/context-build/references/finishing.md
shape_mut "$FIN_T" '/repo_defaults\.py" check-path /d' "check-path · roadmap-check 를 부르지 않는다" "끝내기 커밋 펜스의 판정 줄 지움"
shape_mut "$FIN_T" '/repo_defaults\.py" check-path intent_dir "\$BRIEF"/d' "경로 \$BRIEF 를 add 앞에서 판정하지 않는다" "끝내기 커밋 펜스의 인터뷰 폴더 판정 지움"
shape_mut "$FIN_T" 's/^AUDIT_F="\${stem}\.audit\.md"$/AUDIT_F="$(printf %s "${stem}").audit.md"/' "경로 \$AUDIT_F 를 add 앞에서 판정하지 않는다" "끝내기 커밋 펜스의 audit 경로를 명령 치환으로"
shape_mut "$FIN_T" '/check-path intent_dir "\$BRIEF"/{h;d;};/ add -- "\$BRIEF"/G' "경로 \$BRIEF 를 add 앞에서 판정하지 않는다" "끝내기 커밋 펜스의 인터뷰 폴더 판정을 add 뒤로"
RD_T=skills/roadmap-draft/SKILL.md
shape_mut "$RD_T" '/repo_defaults\.py" roadmap-check "\$r7"/d' "함께 부르지 않는다" "로드맵 잡기 커밋 펜스의 roadmap-check 지움"
shape_mut "$RD_T" '/repo_defaults\.py" check-path intent_dir "\$BRIEF"/d' "경로 \$STATE_F 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 결과물 폴더 판정 지움"
# 로드맵 폴더 판정은 로드맵 잡기의 커밋 펜스에만 있다(끝내기 커밋 펜스에서 옮겨 온 변이 자리)
shape_mut "$RD_T" '/repo_defaults\.py" check-path roadmaps_dir "\$RDIR"/d' "함께 부르지 않는다" "로드맵 잡기 커밋 펜스의 로드맵 폴더 판정 지움"
shape_mut "$RD_T" '/repo_defaults\.py" check-path roadmaps_dir /d;/repo_defaults\.py" roadmap-check /d' "경로 \$RDIR 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 로드맵 판정 둘 다 지움"
shape_mut "$RD_T" 's/^\(python3 .*repo_defaults\.py" check-path roadmaps_dir "\$RDIR".*\) || {.*$/\1 || true/' "거부되어도 셸을 멈추지 않는다" "로드맵 잡기 커밋 펜스의 로드맵 폴더 판정을 || true 로"
# 판정과 add 사이에 빈 값이 아닌 값을 넣으면 잡는다 — 대입 꼴 다섯(=, 빈 따옴표 덧붙임 둘, :=, +=)
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/RDIR="$r7"/;G;}' "git add 경로 \$RDIR 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 다른 경로 대입"
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/RDIR=""$r7/;G;}' "git add 경로 \$RDIR 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 빈 따옴표에 값을 덧붙임"
shape_mut "$RD_T" "/^git -C \"\\\$top\" add -- \"\\\$RDIR\"/{h;s/.*/RDIR=''\"\$r7\"/;G;}" "git add 경로 \$RDIR 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 빈 홑따옴표에 값을 덧붙임"
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/: "${RDIR:=$r7}"/;G;}' "git add 경로 \$RDIR 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 기본값 대입(:=)"
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/RDIR+="$r7"/;G;}' "git add 경로 \$RDIR 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 덧붙임 대입(+=)"
GI='state_path\.py" path-inside --root "\$top" "\$RDIR"'
shape_mut "$RD_T" "/${GI}/s/ \\\${GUIDE:+\"\\\$GUIDE\"}//" "경로 \$GUIDE 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 path-inside 에서 지시 파일 지움"
shape_mut "$RD_T" "/${GI}/s/ || {.*\$/ || true/" "경로 \$GUIDE 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 지시 파일 판정을 || true 로"
shape_mut "$RD_T" "/${GI}/s/ || {/ \\&\\& {/" "경로 \$GUIDE 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 지시 파일 판정의 || 를 && 로"
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/GUIDE="$r7"/;G;}' "git add 경로 \$GUIDE 를 판정 뒤 다시 대입한다" "로드맵 잡기 커밋 펜스의 판정 뒤 지시 파일 다시 대입"
# 예외는 GUIDE 자신에 그친다 — GUIDE 에서 나온 변수는 판정된 것이 아니고(지시 파일이 맨 위에 있으면 그 폴더는 레포 전체다), GUIDE 를 늘 받는 판정만 센다
shape_mut "$RD_T" '/^git -C "\$top" add -- "\$RDIR"/{s/ add -- / add -- "$X" /;h;s/.*/X="${GUIDE%\/*}"/;G;}' "git add 경로 \$X 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 add 에 지시 파일의 폴더를 더함"
shape_mut "$RD_T" "/${GI}/{h;s/.*/X=\"\$GUIDE\/..\"/;G;};s/^git -C \"\\\$top\" add -- /&\"\$X\" /" "git add 경로 \$X 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 판정 앞에서 지시 파일의 윗자리를 얻어 add 에 더함"
shape_mut "$RD_T" "/${GI}/s/\\\${GUIDE:+\"\\\$GUIDE\"}/\${DL:+\"\$GUIDE\"}/" "git add 경로 \$GUIDE 를 add 앞에서 판정하지 않는다" "로드맵 잡기 커밋 펜스의 지시 파일 판정을 다른 변수가 있을 때만으로"
# 음성 대조 — 판정 뒤 `RDIR=""`(범위를 좁힘)는 다시 대입이 아니다
rd_empty="$T/shape-empty-$(basename "$RD_T")"
sed '/^git -C "\$top" add -- "\$RDIR"/{h;s/.*/RDIR=""/;G;}' "$SD/$RD_T" > "$rd_empty"
if cmp -s "$SD/$RD_T" "$rd_empty"; then no "음성 대조(빈 값 대입): 사본이 그대로다 — 판정이 공허하다"
else
  case "$(shape "$rd_empty")" in *"다시 대입한다"*) no "음성 대조(빈 값 대입): 범위를 좁히는 빈 값 대입을 잘못 잡는다" ;;
    *) ok "음성 대조(빈 값 대입): 범위를 좁히는 빈 값 대입은 잡지 않는다" ;; esac
fi
finish

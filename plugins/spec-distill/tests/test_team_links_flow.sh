#!/usr/bin/env bash
# 커밋에 든 링크인 과제 파일 — 기본 브랜치와 작업 트리에서 읽은 까닭 · 종료 코드를 견주고, 까닭을 가르는 자리와
# 글을 옮겨 싣는 자리를 본다(AC11). 문서마다 다섯 모양을 재는 표는 test_team_links.sh 에 있다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_team_links_flow.sh
# guards: plugins/spec-distill/scripts/roadmap_status.py
# guards: plugins/spec-distill/scripts/human_lines.py
# guards: plugins/spec-distill/scripts/job_results.py
# guards: plugins/spec-distill/scripts/job_guard.py
# guards: plugins/spec-distill/scripts/start_bundle.py
# guards: plugins/spec-distill/scripts/team_rules.py
# guards: plugins/spec-distill/scripts/review_intents.py
# guards: plugins/spec-distill/scripts/lookout_epics.py
# guards: plugins/spec-distill/scripts/user_words.py
set -u
[ "${1:-}" = "--emit-scanned" ] && exit 0   # 스크립트를 돌려 보는 테스트라 훑는 파일이 없다 — 위 선언은 테스트 고르기에 쓴다
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T0="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T0" ] && [ -d "$T0" ] || exit 1
trap 'rm -rf "$T0"' EXIT
T="$T0"
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
repo_copy "$T0/a" new && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; finish; exit 1; }
. "$ROOT/plugins/spec-distill/tests/fixtures/team_links.sh"
MAIN="$(g rev-parse HEAD)"
said() { js "$1" "' | '.join([n for b in r['blocks'] if b['id']=='$2' for n in [str(b['reason'])] + b['warnings'] + b['notes']] + r['format_errors'] + r['unknown_reasons'])"; }

# ── 기본 브랜치 — 커밋에서 읽은 것과 작업 트리(--roadmap-file)에서 읽은 것. 작업 트리는 링크를 열어 본다 ──
both() {  # both <문서> <모양> <커밋 rc> <작업 트리 rc> <작업 트리의 까닭>
  local rc=0
  lnk "$E3/$1" "$2"; step "E3 $1 $2"
  assert_eq "$(status "$T/s.json")" "$3" "기본 브랜치 $1 · $2: 커밋에서 읽은 종료 코드"
  assert_contains "$(said "$T/s.json" E3)" "$(why_of "$2")" "기본 브랜치 $1 · $2: 커밋에서 읽은 까닭"
  (cd "$W" && python3 "$RS" --roadmap-file "$RM" --json) > "$T/w.json" 2>/dev/null || rc=$?
  assert_eq "$rc" "$4" "기본 브랜치 $1 · $2: 작업 트리에서 읽은 종료 코드"
  if [ -n "$5" ]; then
    assert_contains "$(said "$T/w.json" E3)" "$5" "기본 브랜치 $1 · $2: 작업 트리에서 읽은 까닭"
  else
    assert_not_contains "$(said "$T/w.json" E3)" "링크" "기본 브랜치 $1 · $2: 작업 트리에서는 가리키는 글을 읽는다"
  fi
  back "$MAIN"
}
for pair in "INTENT.md 0" "sources.md 3"; do
  doc="${pair% *}"; bad="${pair#* }"   # 작업 트리에서 가리키는 글을 읽지 못했을 때의 코드
  both "$doc" ok 3 0 ""
  both "$doc" dang "$bad" "$bad" "가리키는 파일이 없는 링크"
  both "$doc" loop 3 "$bad" "Too many levels of symbolic links"
  both "$doc" flat 3 "$bad" "Not a directory"
  both "$doc" away 3 "$bad" "가리키는 파일이 없는 링크"
done

# ── 기준 커밋의 역할 문서 · 번호 파일 — 시작 묶음이 싣지 않고 멈춘다 ──
ROLE="${RD}leader/CLAUDE.md"
for doc in "$ROLE" "$E1/sources.md"; do
  for shape in ok dang loop away; do
    lnk "$doc" "$shape"; step "$doc $shape"
    check 3 "묶음: $(basename "$doc") · $shape" --job E1 --stage design
    assert_contains "$(cat "$T/b.err")" "$(why_of "$shape")" "묶음: $(basename "$doc") · $shape — 까닭을 말한다"
    back "$MAIN"
  done
done

# ── 까닭을 가르는 자리 — 끊어졌다고 확실히 아는 것만 그렇게 말한다 ──
mkdir -p "$W/$E1/folder"; echo "글" > "$W/$E1/real.md"; echo "글" > "$W/$E1/folder/in.md"
ln -s folder "$W/$E1/way"; ln -s ./gone "$W/$E1/hop"; ln -s "$(printf './real.md\nx')" "$W/$E1/line.md"
for pair in "plain:nowhere.md" "up:../nowhere.md" "dot:./real.md" "back:way/../real.md" "chain:hop" "through:way/none.md" "tofolder:folder" "root:../../../../../../.." "out:../../../../../../../../x"; do
  ln -s "${pair#*:}" "$W/$E1/${pair%%:*}.md"
done
python3 -c 'import os, sys; os.symlink("real.md\n", sys.argv[1])' "$W/$E1/tail.md"   # $( ) 는 끝의 줄바꿈을 뗀다
step "여러 모양의 링크"
assert_eq "$(cd "$W" && python3 - "$S" "$E1" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import roadmap_status as RS
git, job = RS.Git("."), sys.argv[2] + "/"
view = git.without_links()
for name in "plain up dot back chain through tofolder root out line tail".split() + ["way/in", "way/none"]:
    path = job + name + ".md"
    word = {RS.DANGLING: "없음", RS.LINKED: "링크", "": "까닭 없음"}[view.why("HEAD", path)]
    print(name, word, view.blob("HEAD", path), view.absent("HEAD", path))
print("real", view.why("HEAD", job + "real.md") or "-", view.blob("HEAD", job + "real.md").strip())
print("nofile", view.why("HEAD", job + "nofile.md") or "-", view.absent("HEAD", job + "nofile.md"))
print("옛 형식", git.blob("HEAD", job + "plain.md"), git.absent("HEAD", job + "way/in.md"), view.failures)
PY
)" "plain 없음 None False
up 없음 None False
dot 링크 None False
back 링크 None False
chain 링크 None False
through 링크 None False
tofolder 링크 None False
root 링크 None False
out 링크 None False
line 링크 None False
tail 없음 None False
way/in 링크 None False
way/none 링크 None False
real - 글
nofile - True
옛 형식 nowhere.md True []" "링크: 모양마다 까닭 · 글 · 없음의 답"
back "$MAIN"

# ── 과제 폴더가 링크 ──
mv "$W/$E3" "$W/$TM/jobs/real-E3"; ln -s real-E3 "$W/$E3"; step "과제 폴더가 링크"
assert_eq "$(status "$T/s.json")" "3" "과제 폴더가 링크: 확인하지 못한 것이다"
assert_contains "$(said "$T/s.json" E3)" "$E3/sources.md — $(why_of ok)" "과제 폴더가 링크: 까닭을 말한다"
back "$MAIN"

# ── 기본 브랜치 쪽만 링크 ──
mv "$W/$E1" "$W/$TM/jobs/real-E1"; ln -s real-E1 "$W/$E1"; step "기본 브랜치의 과제 폴더가 링크"
assert_eq "$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1])
import conductor_branch, roadmap_status, user_words
print(user_words._team_approval(roadmap_status.Git("."), "main", {"id": "E1"}, conductor_branch.team_of(".", sys.argv[2]))[2])' "$S" "$RM" 2>&1)" \
  "['$E1/INTENT.md 를 읽지 못했다 — $(why_of ok)']" "설계 상태: 과제 폴더가 링크면 승인이 없다고 하지 않고 까닭을 말한다"
back "$MAIN"
g checkout -q main; lnk "$E1/INTENT.md" ok; step "기본 브랜치의 INTENT.md 가 링크"
g checkout -q -b feature/tm-e1; unlink "$W/$E1/INTENT.md"; mv "$W/$E1/real-INTENT.md" "$W/$E1/INTENT.md"; step "브랜치에서 파일로 바꿈"
rcheck --job E1 --result "$R1" > /dev/null
assert_contains "$(cat "$T/c.txt" "$T/c.err" 2>/dev/null)" "$E1/INTENT.md — $(why_of ok)" "지킬 파일: 견줄 판이 링크면 까닭을 말한다"
g push -q origin --delete feature/tm-e1; g checkout -q main; back "$MAIN"; g branch -q -D feature/tm-e1

# ── 다른 브랜치의 로드맵 사본이 링크 — 과제 파일이 아니라 전처럼 깨진 사본으로 센다 ──
g checkout -q -b feature/other main; lnk "$RM" ok; step "로드맵 사본이 링크"; g checkout -q main
assert_eq "$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1])
import roadmap_status as RS
git = RS.Git(".")
print([RS.extra_branches(g, "main", sys.argv[2], []) for g in (git, git.without_links())])' "$S" "$RM")" "[({}, 1), ({}, 1)]" "로드맵 사본이 링크: 깨진 사본으로 센다"
g push -q origin --delete feature/other; g branch -q -D feature/other

received_e1
TIP="$(g rev-parse HEAD)"

# ── 막힘 파일 ──
BLK="$E1/results/BLOCKED.md"
put "$BLK" "$(printf -- '---\ntype: job-blocked\nstage: implement\nplan: 1\nattempt: 1\nhead: %s\n---\n\n## 무엇에 막혔나\n\n픽스처가 막혔다.\n\n## 풀려면 무엇이 필요한가\n\n리더의 답 하나.' "$TIP")"
step "막힘 파일"; HELD="$(g rev-parse HEAD)"
status "$T/s.json" > /dev/null
BLOCK_SAID="$(said "$T/s.json" E1 | grep -o '막힘: [^|]*')"
[ -n "$BLOCK_SAID" ] && ok "막힘 파일: 바탕 — 링크가 아니면 막힘을 알린다" || no "막힘 파일: 바탕 — 막힘 알림이 없다: $(said "$T/s.json" E1)"
for shape in ok dang loop flat away; do
  lnk "$BLK" "$shape"; step "막힘 파일 $shape"; status "$T/s.json" > /dev/null
  assert_contains "$(said "$T/s.json" E1)" "막힘 파일을 읽지 못했다: $BLK — $(why_of "$shape")" "막힘 파일 · $shape: 까닭을 말한다"
  back "$HELD"
done
back "$TIP"
lnk "$E1/results" ok; step "막힘 파일 없는 결과 폴더가 링크"; status "$T/s.json" > /dev/null
assert_not_contains "$(said "$T/s.json" E1)" "막힘 파일" "결과 폴더가 링크: 있는지 모르는 막힘 파일을 말하지 않는다"
back "$TIP"

# ── 판정 줄을 읽는 결과 파일 · 결과 폴더 — 끊어진 링크는 종료 코드를 바꾸지 않고 까닭만 말한다. 판정은 0건이 아니라 셀 수 없음이다 ──
judged() { js "$T/s.json" "[(b['rulings_archived'], [n.split('(')[0] for k in ('warnings', 'notes') for n in b[k] if n.startswith('판정 읽기 불가')]) for b in r['blocks'] if b['id']=='E1'][0]"; }
for pair in "dang 0" "ok 3"; do
  shape="${pair% *}"; rc="${pair#* }"
  put "$E1/results/design-1.md" "글"; lnk "$E1/results/design-1.md" "$shape"; step "받음과 상관없는 결과 파일이 링크 $shape"
  assert_eq "$(status "$T/s.json") $(js "$T/s.json" "[b['stage'] for b in r['blocks'] if b['id']=='E1'][0]")" "$rc 구현 끝" "다른 단계의 결과 파일 · $shape: 종료 코드 · 단계"
  assert_eq "$(judged)" "(None, ['판정 읽기 불가'])" "다른 단계의 결과 파일 · $shape: 판정을 셀 수 없다고 한 번 말한다"
  assert_contains "$(said "$T/s.json" E1)" "$E1/results/design-1.md 를 읽지 못했다 — $(why_of "$shape")" "다른 단계의 결과 파일 · $shape: 까닭을 말한다"
  back "$TIP"
done
put "$E1/results/design-1.md" "글"; put "$E1/results/review-1.md" "글"; lnk "$E1/results/design-1.md" dang; lnk "$E1/results/review-1.md" ok; step "끊어진 링크 뒤에 멀쩡한 링크"
assert_eq "$(status "$T/s.json")" "3" "끊어진 링크 뒤에 멀쩡한 링크: 뒤의 것을 읽지 않은 것도 센다"
assert_contains "$(said "$T/s.json" E1)" "$E1/results/review-1.md 를 읽지 못했다 — $(why_of ok)" "끊어진 링크 뒤에 멀쩡한 링크: 뒤의 까닭을 말한다"
back "$TIP"
lnk "$E1/results" dang; step "결과 폴더가 끊어진 링크"; status "$T/s.json" > /dev/null
assert_eq "$(judged)" "(None, ['판정 읽기 불가'])" "결과 폴더가 끊어진 링크: 판정을 셀 수 없다고 한 번 말한다"
back "$TIP"

# ── 설계문서 · 계획의 글을 옮겨 싣는 자리 ──
pack() { led review-pack --roadmap "$RM" --epic E3 --branch main --out "$T/pack$1" > /dev/null; cat "$T/pack$1/intents.md"; }
plan_seen() {  # Lookout 이 그 계획에서 센 Task 수와 읽지 못한 까닭
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1])
import control_plane as cp, lookout_epics as le
bad = []
got = le._plan(".", cp.Deadline(30), sys.argv[2], sys.argv[3], "E1", bad, True)
print(len(got["tasks"]), bad)' "$S" "$(g rev-parse HEAD)" "$E1/plan-1.md")
}
for shape in ok dang; do
  lnk "$E1/design.md" "$shape"; lnk "$E1/plan-1.md" "$shape"; step "설계 · 계획이 링크 $shape"
  assert_contains "$(pack "$shape")" "읽지 못함 — $(why_of "$shape")" "통합 리뷰 묶음 · $shape: 까닭을 말한다"
  assert_contains "$(plan_seen)" "0 [('epic', 'E1', '계획을 읽지 못했다: $E1/plan-1.md — $(why_of "$shape")')]" "Lookout · $shape: 까닭을 말한다"
  back "$TIP"
done
rm "$W/$E1/design.md"; mkdir "$W/$E1/design.md"; echo x > "$W/$E1/design.md/x"; step "설계 자리가 폴더"
assert_contains "$(pack folder)" "읽지 못함 — 파일이 아닌 경로다" "통합 리뷰 묶음 · 폴더: 까닭을 말한다"
back "$TIP"
finish

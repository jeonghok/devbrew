#!/usr/bin/env bash
# 커밋에 든 링크인 과제 파일 — 기본 브랜치와 작업 트리에서 읽은 까닭 · 종료 코드를 견주고, 가리키는 파일이 바뀐 것을 판 견주기와
# 받은 뒤 변경이 알아보는지 본다(AC11). 문서마다 다섯 모양을 재는 표는 test_team_links.sh 에 있다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_team_links_flow.sh
# guards: plugins/spec-distill/scripts/roadmap_status.py
# guards: plugins/spec-distill/scripts/human_lines.py
# guards: plugins/spec-distill/scripts/job_results.py
# guards: plugins/spec-distill/scripts/job_guard.py
# guards: plugins/spec-distill/scripts/start_bundle.py
# guards: plugins/spec-distill/scripts/team_rules.py
# guards: plugins/spec-distill/scripts/review_intents.py
# guards: plugins/spec-distill/scripts/lookout_epics.py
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
stage() { js "$T/s.json" "[b['stage'] for b in r['blocks'] if b['id']=='E1'][0]"; }
now() { echo "$(status "$T/s.json") · $(stage)"; }   # 종료 코드 · E1 의 단계

# ── 기본 브랜치 — 커밋에서 읽은 것과 작업 트리(--roadmap-file)에서 읽은 것 ──
both() {  # both <문서> <모양> <커밋 rc> <작업 트리 rc>
  local why here rc=0
  lnk "$E3/$1" "$2"; step "E3 $1 $2"
  why="$(why_of "$2")"; here="$why"; [ "$2" != "away" ] || here="$(why_of dang)"   # 작업 트리는 레포 밖도 열어 본다
  assert_eq "$(status "$T/s.json")" "$3" "기본 브랜치 $1 · $2: 커밋에서 읽은 종료 코드"
  (cd "$W" && python3 "$RS" --roadmap-file "$RM" --json) > "$T/w.json" 2>/dev/null || rc=$?
  assert_eq "$rc" "$4" "기본 브랜치 $1 · $2: 작업 트리에서 읽은 종료 코드"
  if [ -n "$why" ]; then
    assert_contains "$(said "$T/s.json" E3)" "$why" "기본 브랜치 $1 · $2: 커밋에서 읽은 까닭"
    assert_contains "$(said "$T/w.json" E3)" "$here" "기본 브랜치 $1 · $2: 작업 트리에서 읽은 까닭"
  else
    assert_eq "$(said "$T/s.json" E3)" "$(said "$T/w.json" E3)" "기본 브랜치 $1 · $2: 두 쪽이 같은 말을 한다"
  fi
  back "$MAIN"
}
both INTENT.md ok 0 0
for shape in dang loop flat; do both INTENT.md "$shape" 0 0; done
both INTENT.md away 3 0   # 레포 밖에 파일이 있는지는 커밋만으로 모른다
both sources.md ok 0 0
for shape in dang loop flat away; do both sources.md "$shape" 3 3; done

# ── 기준 커밋의 역할 문서 · 번호 파일을 시작 묶음이 싣는다 ──
ROLE="${RD}leader/CLAUDE.md"; ROLE_LINE="링크 너머의 역할 글"
lnk "$ROLE" ok; printf '%s\n' "$ROLE_LINE" >> "$W/${RD}leader/real-CLAUDE.md"; lnk "$E1/sources.md" ok; step "역할 문서 · 번호 파일이 링크"
check 0 "묶음: 멀쩡한 링크" --job E1 --stage design
assert_contains "$(cat "$T/b.txt")" "$ROLE_LINE" "묶음: 역할 문서 링크가 가리키는 글을 싣는다"
assert_contains "$(cat "$T/b.txt")" "$(g rev-parse HEAD):$E1/real-sources.md" "묶음: 커밋에서 열 수 있는 번호 파일 경로를 적는다"
back "$MAIN"
for doc in "$ROLE" "$E1/sources.md"; do
  for shape in dang away; do
    lnk "$doc" "$shape"; step "$doc $shape"
    check 3 "묶음: $(basename "$doc") · $shape" --job E1 --stage design
    assert_contains "$(cat "$T/b.err")" "$(why_of "$shape")" "묶음: $(basename "$doc") · $shape — 까닭을 말한다"
    back "$MAIN"
  done
done

# ── 판 견주기 — 링크인 설계문서가 가리키는 파일을 고친다 ──
received_e1
TIP="$(g rev-parse HEAD)"
lnk "$E1/design.md" ok; step "설계가 링크"
LINKED="$(g rev-parse HEAD)"
swap "$E1/real-design.md" "| 넘길 일 | 이유 |" "| 넘길 일 | 고친 이유 |"; step "가리키는 파일의 미룸만"
assert_eq "$(now)" "0 · 구현 끝" "판: 가리키는 파일의 미룸 절만 바뀌면 받은 그대로다"
swap "$E1/real-design.md" "읽는다." "고쳐 읽는다."; step "가리키는 파일의 본문"
assert_eq "$(now)" "0 · 설계 중" "판: 가리키는 파일의 본문이 바뀌면 승인이 낡는다"
assert_contains "$(said "$T/s.json" E1)" "design.md 의 본문이 승인한 판" "판: 낡은 까닭"
check 1 "판: 낡은 승인으로는 묶음이 나가지 않는다" --job E1 --stage plan --plan 1
approved "spec 승인" E1 - - 2026-11-23 && push_br feature/tm-e1 || fail_step "다시 승인"
check 0 "판: 다시 승인하면 묶음이 나간다" --job E1 --stage plan --plan 1
assert_eq "$(led human-check --roadmap "$RM" --job E1)" "0" "판: 다시 승인하면 human-check 0"
assert_eq "$(now)" "0 · 구현 중" "받은 뒤 변경: 다시 승인해도 받음은 낡았다"
assert_contains "$(said "$T/s.json" E1)" "받은 뒤 바뀜: $R1 — $E1/design.md" "받은 뒤 변경: 가리키는 파일의 본문을 설계문서의 변경으로 센다"
back "$LINKED"
cp "$W/$E1/real-design.md" "$W/$E1/other.md"; swap "$E1/other.md" "읽는다." "다르게 읽는다."
ln -sfn other.md "$W/$E1/design.md"; step "링크가 다른 파일을 가리킨다"
assert_eq "$(now)" "0 · 설계 중" "판: 링크의 대상이 바뀌면 승인이 낡는다"
back "$TIP"
lnk "$E1/plan-1.md" ok; step "계획이 링크"
swap "$E1/real-plan-1.md" "AC1 을 만든다." "AC1 을 다르게 만든다."; step "가리키는 계획의 본문"
assert_eq "$(now)" "0 · 구현 중" "받은 뒤 변경: 가리키는 계획 파일이 바뀌면 받음이 낡는다"
assert_contains "$(said "$T/s.json" E1)" "받은 뒤 바뀜: $R1 — $E1/plan-1.md" "받은 뒤 변경: 가리키는 계획 파일의 변경을 센다"
back "$TIP"

# ── 막힘 파일 ──
BLK="$E1/results/BLOCKED.md"
put "$BLK" "$(printf -- '---\ntype: job-blocked\nstage: implement\nplan: 1\nattempt: 1\nhead: %s\n---\n\n## 무엇에 막혔나\n\n픽스처가 막혔다.\n\n## 풀려면 무엇이 필요한가\n\n리더의 답 하나.' "$TIP")"
step "막힘 파일"; HELD="$(g rev-parse HEAD)"
status "$T/s.json" > /dev/null
BLOCK_SAID="$(said "$T/s.json" E1 | grep -o '막힘: [^|]*')"
[ -n "$BLOCK_SAID" ] && ok "막힘 파일: 바탕 — 링크가 아니면 막힘을 알린다" || no "막힘 파일: 바탕 — 막힘 알림이 없다: $(said "$T/s.json" E1)"
for shape in ok dang loop flat away; do
  lnk "$BLK" "$shape"; step "막힘 파일 $shape"; status "$T/s.json" > /dev/null
  if [ "$shape" = "ok" ]; then
    assert_contains "$(said "$T/s.json" E1)" "$BLOCK_SAID" "막힘 파일 · ok: 가리키는 파일의 막힘을 알린다"
  else
    assert_contains "$(said "$T/s.json" E1)" "막힘 파일을 읽지 못했다: $BLK — $(why_of "$shape")" "막힘 파일 · $shape: 까닭을 말한다"
  fi
  back "$HELD"
done
back "$TIP"

# ── 지킬 과제 파일 — INTENT.md 가 가리키는 파일을 고쳐도 과제 파일을 고친 것이다 ──
lnk "$E1/INTENT.md" ok; step "INTENT.md 가 링크"
swap "$E1/real-INTENT.md" $'## 하지 않을 것\n' $'## 하지 않을 것\n\n더한 줄\n'; step "가리키는 과제 파일의 칸"
assert_eq "$(rcheck --job E1 --result "$R1")" "1" "지킬 파일: 가리키는 과제 파일의 칸을 고치면 거절한다"
assert_contains "$(reasons)" "$(g rev-parse --short=8 HEAD)" "지킬 파일: 고친 커밋을 댄다"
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
lnk "$E1/design.md" ok; lnk "$E1/plan-1.md" ok; step "설계 · 계획이 링크"
assert_contains "$(pack ok)" "# 링크 픽스처 설계" "통합 리뷰 묶음: 가리키는 설계문서의 글을 싣는다"
assert_eq "$(plan_seen)" "1 []" "Lookout: 가리키는 계획의 Task 를 센다"
back "$TIP"
lnk "$E1/design.md" dang; lnk "$E1/plan-1.md" dang; step "설계 · 계획이 끊어진 링크"
assert_contains "$(pack dang)" "읽지 못함 — $(why_of dang)" "통합 리뷰 묶음: 끊어진 링크라고 말한다"
assert_contains "$(plan_seen)" "$(why_of dang)" "Lookout: 끊어진 링크라고 말한다"
back "$TIP"

# ── 링크 폴더를 지난 뒤 `..` 로 나가는 링크 — git 처럼 가리키는 폴더의 위로 간다 ──
mkdir -p "$W/$E1/deep/in" && echo "글" > "$W/$E1/deep/in/keep.md" && mv "$W/$E1/design.md" "$W/$E1/deep/real.md" && ln -s deep/in "$W/$E1/far" && ln -s far/../real.md "$W/$E1/design.md"
step "폴더 링크 너머의 설계"
assert_eq "$(now)" "0 · 구현 끝" "\`..\`: 폴더 링크를 지나는 링크의 글을 읽는다"
swap "$E1/deep/real.md" "읽는다." "고쳐 읽는다."; step "폴더 링크 너머의 본문"
assert_eq "$(now)" "0 · 설계 중" "\`..\`: 그 글이 바뀌면 승인이 낡는다"
back "$TIP"

# ── 지킬 다른 파일 — 다른 과제 파일 · 규칙 파일이 가리키는 파일을 과제 브랜치에서 고친다 ──
repo_copy "$T0/guard" new || no "지킬 파일 레포를 세우지 못했다"
mkdir -p "$W/keep/folder"
lnk "$E3/INTENT.md" ok; mv "$W/$E3/real-INTENT.md" "$W/keep/intent.md"; ln -sfn "$(printf '%s' "$E3" | sed 's#[^/]*#..#g')/keep/intent.md" "$W/$E3/INTENT.md"
[ -e "$W/$TM/RULES.md" ] || put "$TM/RULES.md" "# 규칙"
mv "$W/$TM/RULES.md" "$W/keep/rules.md"; ln -s "$(printf '%s' "$TM" | sed 's#[^/]*#..#g')/keep/rules.md" "$W/$TM/RULES.md"
mv "$W/$E3/results" "$W/$E3/results-old"; echo "예" > "$W/keep/folder/note.md"
ln -s "$(printf '%s' "$E3" | sed 's#[^/]*#..#g')/keep/folder" "$W/$E3/results"
echo "글" > "$W/keep/free.md"; ln -s "$(printf '%s' "$E3" | sed 's#[^/]*#..#g')/keep/free.md" "$W/$E3/memo.md"
echo "글" > "$W/keep/up.md"; ln -s results/../up.md "$W/$E3/plan-9.md"   # 폴더 링크를 따라간 뒤 그 위로 — keep/up.md
echo "글" > "$W/keep/inner.md"; ln -s ../inner.md "$W/keep/folder/implement-plan-9-1.md"   # 가리키는 폴더 안의 링크
echo "글" > "$W/keep/colon.md"; ln -s keep/colon.md "$W/:colon.md"   # git 이 경로 꼴로 읽을 이름의 링크를 거친다
ln -s "$(printf '%s' "$E3" | sed 's#[^/]*#..#g')/:colon.md" "$W/$E3/plan-8.md"
step "지킬 파일이 링크"
received_e1
KEPT="$(g rev-parse HEAD)"
for f in keep/intent.md keep/rules.md keep/folder/note.md keep/up.md keep/inner.md keep/colon.md; do
  echo "더한 줄" >> "$W/$f"; step "링크 너머 $f 고침"
  assert_eq "$(rcheck --job E1 --result "$R1")" "1" "지킬 파일: 링크가 가리키는 $f 를 과제 브랜치에서 고치면 거절한다"
  assert_contains "$(reasons)" "$f" "지킬 파일: 고친 $f 를 댄다"
  back "$KEPT"
done
echo "더한 줄" >> "$W/keep/free.md"; step "과제 파일이 아닌 링크 너머"
assert_eq "$(rcheck --job E1 --result "$R1")" "0" "지킬 파일: 과제 파일이 아닌 링크가 가리키는 파일은 막지 않는다"

# ── 과제 폴더들의 자리가 링크 — 자기 과제의 변경은 그대로 받고 다른 과제의 것은 거절한다 ──
repo_copy "$T0/jobs" new || no "과제 폴더 레포를 세우지 못했다"
mv "$W/$TM/jobs" "$W/$TM/real-jobs"; ln -s real-jobs "$W/$TM/jobs"; step "과제 폴더들이 링크"
kept() {  # kept — 지금 끝에서 E1 의 지킬 파일 셋 대조가 낸 문제와 읽지 못한 것
  python3 - "$S" "$W" "$RD" "$(basename "$TM")" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import job_guard, roadmap_status, team_layout
git = roadmap_status.Git(sys.argv[2]).following()
got = job_guard.guard(git, git.commit("origin/main"), git.commit("HEAD"), team_layout.Team(sys.argv[3], sys.argv[4]), "E1")
print(" | ".join(got.problems + got.unknown) or "없음")
PY
}
g checkout -q -b feature/tm-e1
echo "글" > "$W/$TM/real-jobs/E1/note.md"; step "자기 과제의 파일"
assert_eq "$(kept)" "없음" "과제 폴더들이 링크: 자기 과제의 변경은 막지 않는다"
echo "더한 줄" >> "$W/$TM/real-jobs/E3/INTENT.md"; step "링크 너머 다른 과제"
assert_contains "$(kept)" "다른 과제 폴더의 $E3/INTENT.md(링크가 가리키는 $TM/real-jobs/E3/INTENT.md)" "과제 폴더들이 링크: 다른 과제의 변경은 거절한다"

# ── 링크가 받음보다 먼저 있다 — 링크 자체는 그대로고 가리키는 파일만 바뀐다 ──
repo_copy "$T0/first" new || no "먼저 있는 링크 레포를 세우지 못했다"
mkdir -p "$W/shared"; echo "글" > "$W/shared/keep.md"
ln -s "$(printf '%s' "$E1" | sed 's#[^/]*#..#g')/shared" "$W/$E1/alias"; ln -s alias/design.md "$W/$E1/design.md"; ln -s alias/plan.md "$W/$E1/plan-1.md"
step "문서 자리가 링크"
put() { mkdir -p "$(dirname "$W/$1")"; printf '%s\n' "$2" > "$W/$1"; g add -A; }   # 링크 너머의 파일도 함께 더한다
received_e1
assert_eq "$(now)" "0 · 구현 끝" "먼저 있는 링크: 받았다"
FIRST="$(g rev-parse HEAD)"
echo "글" > "$W/shared/memo.md"; step "가리키는 폴더의 다른 파일"
assert_eq "$(now)" "0 · 구현 끝" "먼저 있는 링크: 지나는 폴더의 다른 파일은 받은 뒤의 변경이 아니다"
back "$FIRST"
for pair in "plan.md|AC1 을 만든다.|plan-1.md" "design.md|읽는다.|design.md"; do
  f="${pair%%|*}"; old="${pair#*|}"; old="${old%|*}"
  swap "shared/$f" "$old" "다르게 $old"; step "가리키는 $f"; now > /dev/null
  assert_contains "$(said "$T/s.json" E1)" "받은 뒤 바뀜: $R1 — $E1/${pair##*|}" "먼저 있는 링크: 가리키는 $f 의 변경을 ${pair##*|} 의 변경으로 센다"
  back "$FIRST"
done

# ── 과제 파일이 중간에만 링크였던 이력 — 갈래 둘이 가리키는 파일의 같은 칸을 똑같이 고친다 ──
GOAL="$(awk '/^## 목표/{on=1;next} on&&NF{print;exit}' "$W/$E1/INTENT.md")"
lnk "$E1/INTENT.md" ok; step "잠깐 링크"; g branch side
swap "$E1/real-INTENT.md" "$GOAL" "바꾼 목표."; step "갈래 하나"
g checkout -q side; swap "$E1/real-INTENT.md" "$GOAL" "바꾼 목표."; g commit -qam "갈래 둘" || fail_step "갈래 둘"
g checkout -q feature/tm-e1; g merge -q --no-edit side || fail_step "갈래 합치기"
unlink "$W/$E1/INTENT.md"; mv "$W/$E1/real-INTENT.md" "$W/$E1/INTENT.md"; step "링크를 푼다"
assert_eq "$(rcheck --job E1 --result "$R1")" "1" "중간 링크: 가리키는 파일에서 고친 칸을 거절한다"
assert_not_contains "$(cat "$T/c.txt")" "내부 오류" "중간 링크: 예외로 끝나지 않는다"
back "$FIRST"

# ── `./` 로 적은 링크 — git 의 --follow-symlinks 는 `.` 을 풀지 못해 끊어졌다고 답한다 ──
for doc in INTENT.md design.md plan-1.md results; do
  [ ! -L "$W/$E1/$doc" ] || unlink "$W/$E1/$doc"
  case "$doc" in design.md) mv "$W/shared/design.md" "$W/$E1/real-$doc" ;; plan-1.md) mv "$W/shared/plan.md" "$W/$E1/real-$doc" ;; *) mv "$W/$E1/$doc" "$W/$E1/real-$doc" ;; esac
  ln -s "./real-$doc" "$W/$E1/$doc"; step "./ 링크 $doc"
  assert_eq "$(now)" "0 · 구현 끝" "./ 링크 $doc: 가리키는 글을 읽는다"
  assert_not_contains "$(said "$T/s.json" E1)" "링크" "./ 링크 $doc: 끊어졌다고 하지 않는다"
  back "$FIRST"
done
for pair in "./nowhere.md|dang" "./design.md|loop" "./../../../../../../../../../x.md|away" "./INTENT.md/x|flat" "nofolder/../real.md|dang"; do
  unlink "$W/$E1/design.md"; cp "$W/shared/design.md" "$W/$E1/real.md"; ln -s "${pair%%|*}" "$W/$E1/design.md"; step "./ 깨진 링크 ${pair##*|}"; now > /dev/null
  assert_contains "$(said "$T/s.json" E1)" "$(why_of "${pair##*|}")" "./ 깨진 링크 ${pair##*|}: 까닭을 가려 말한다"
  back "$FIRST"
done

unlink "$W/$E1/design.md"; cp "$W/shared/design.md" "$W/$E1/real.md"; ln -s "$(printf './real.md\nx')" "$W/$E1/design.md"; step "대상 이름에 줄바꿈"; now > /dev/null
assert_contains "$(said "$T/s.json" E1)" "$(why_of dang)" "./ 링크: 대상 이름의 줄바꿈 앞만 읽어 다른 파일을 읽지 않는다"
back "$FIRST"

# ── 폴더를 가리키는 링크 — 글을 읽는 자리에서만 폴더라는 것이 까닭이다 ──
unlink "$W/$E1/design.md"; ln -s results "$W/$E1/design.md"; mv "$W/$E1/results" "$W/$E1/real-results"; ln -s real-results "$W/$E1/results"; step "폴더를 가리키는 링크"; now > /dev/null
assert_contains "$(said "$T/s.json" E1)" "design.md 를 읽지 못했다 — Is a directory" "폴더 링크: 글을 읽는 자리면 폴더라고 말한다"
assert_eq "$(cd "$W" && python3 -c "
import sys; sys.path.insert(0, sys.argv[1]); import roadmap_status as RS
print(RS.Git('.').following().unread('HEAD', sys.argv[2], folder=True))" "$S" "$E1/results" 2>&1 | tail -1)" "$E1/results 를 읽지 못했다" "폴더 링크: 폴더를 읽는 자리면 폴더라는 것을 까닭으로 대지 않는다"
back "$FIRST"
unlink "$W/$E1/design.md"; mv "$W/shared/design.md" "$W/loop"; ln -s ./../../../../../../loop "$W/$E1/design.md"; step "이름이 loop 인 파일"
assert_eq "$(now)" "0 · 구현 끝" "./ 링크: 뿌리의 파일 이름이 까닭 이름과 같아도 그 글을 읽는다"
back "$FIRST"

# ── 링크가 끊어진 것과 그 아래에 파일이 없는 것 ──
lnk "$E1/results" ok; step "결과 폴더가 링크"
assert_eq "$(now)" "0 · 구현 끝" "없는 파일: 멀쩡한 결과 폴더 링크"
assert_not_contains "$(said "$T/s.json" E1)" "막힘 파일을 읽지 못했다" "없는 파일: 결과 폴더 링크 아래에 막힘 파일이 없는 것을 읽지 못했다고 하지 않는다"
repo_copy "$T0/none" new || no "없는 파일 레포를 세우지 못했다"
echo "안내" > "$W/$TM/jobs/README.md"; mkdir -p "$W/real"; mv "$W/$E1" "$W/real/E1"
ln -s "$(printf '%s' "$TM/jobs" | sed 's#[^/]*#..#g')/real/E1" "$W/$E1"; step "과제 폴더가 링크"
g checkout -q -b feature/tm-e1; g commit -q --allow-empty -m "설계 시작"; push_br feature/tm-e1; now > /dev/null
assert_contains "$(said "$T/s.json" E1)" "design.md 없음" "없는 파일: 설계문서가 없다고 말한다"
assert_not_contains "$(said "$T/s.json" E1)" "링크" "없는 파일: 멀쩡한 폴더 링크 아래의 없는 파일을 끊어진 링크라고 하지 않는다"
assert_not_contains "$(cat "$T/s.json")" "과제 README.md" "없는 파일: 과제 폴더들 자리의 보통 파일을 과제로 세지 않는다"
finish

#!/usr/bin/env bash
# Tests for scripts/state_path.py — state_root() helper.
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
HELPER="$REPO_ROOT/plugins/spec-distill/scripts/state_path.py"
WORK=$(mktemp -d "${TMPDIR:-/tmp}/specdistill-statepath.XXXXXX") || exit 1
# Resolve symlinks (macOS /var/folders → /private/var/folders) so that
# expected paths match Python's Path.resolve() output.
WORK=$(cd "$WORK" && pwd -P) || exit 1
trap 'rm -rf "$WORK"' EXIT

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# Setup: a git repo with a worktree
cd "$WORK"
git init -q main-repo
cd main-repo
git config user.email t@t.t; git config user.name t
echo "x" > a.txt; git add a.txt; git commit -qm "init"
git worktree add -q ../wt-foo 2>/dev/null || git worktree add -q ../wt-foo HEAD

# Case 1: AC11 — called from worktree returns main repo root
got=$(cd "$WORK/wt-foo" && python3 "$HELPER" state-root)
want="$WORK/main-repo/.claude/spec-distill"
[[ "$got" == "$want" ]] \
  && ok "state-root from worktree → main repo .claude/spec-distill" \
  || no "got='$got' want='$want'"

# Case 2: AC11 — called from main repo returns main repo root
got=$(cd "$WORK/main-repo" && python3 "$HELPER" state-root)
want="$WORK/main-repo/.claude/spec-distill"
[[ "$got" == "$want" ]] \
  && ok "state-root from main repo → main repo .claude/spec-distill" \
  || no "got='$got' want='$want'"

# Case 3: AC13 — non-git directory → cwd fallback + loud stderr
mkdir -p "$WORK/non-git"
out=$(cd "$WORK/non-git" && python3 "$HELPER" state-root 2>&1 >/dev/null)
got=$(cd "$WORK/non-git" && python3 "$HELPER" state-root 2>/dev/null)
[[ "$got" == "$WORK/non-git/.claude/spec-distill" ]] \
  && grep -q "state root fallback: cwd" <<< "$out" \
  && ok "non-git → cwd fallback + loud stderr" \
  || no "got='$got' stderr='$out'"

# ── context-state (R7 §1-2 · AC1) ─────────────────────────────────────────
IV="$WORK/iv-repo"; mkdir -p "$IV" && git -C "$IV" init -q
mkdir -p "$IV/docs/superpowers/intent"
got=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$IV" 2>/dev/null); rc=$?
assert_eq "$got" "$IV/docs/superpowers/intent/2026-10-15-t-context.state.md" "AC1: context-state 가 작업 트리 루트 아래 상태 경로를 낸다"
assert_eq "$rc" "0" "AC1: rc 0"
for bad in T t_x 한글 "t x" "-t" "t-" ""; do
  python3 "$HELPER" context-state --topic "$bad" --date 2026-10-15 --cwd "$IV" >/dev/null 2>&1; rc=$?
  assert_eq "$rc" "2" "AC1: kebab 아닌 topic '${bad}' 은 exit 2"
done
python3 "$HELPER" context-state --topic t --date 2026-1-5 --cwd "$IV" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "AC1: 날짜 꼴이 아니면 exit 2"
# 같은 날 seed · seed audit 와의 겹침 — 세 자리 각각
put_type() { printf -- '---\ntype: %s\n---\nbody\n' "$2" > "$1"; }
D="$IV/docs/superpowers/intent"
put_type "$D/2026-10-15-t-context.md" intent-seed
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$IV" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "AC1: brief 자리에 seed 가 있으면 exit 2"
assert_contains "$out" "type: intent-seed" "AC1: 거부 사유가 그 파일의 type 을 댄다"
got=$(python3 "$HELPER" context-state --topic t-brief --date 2026-10-15 --cwd "$IV" 2>/dev/null); rc=$?
assert_eq "$got" "$D/2026-10-15-t-brief-context.state.md" "AC1: --topic t-brief 는 seed 와 겹치지 않는 경로를 낸다"
rm -f "$D/2026-10-15-t-context.md"
put_type "$D/2026-10-15-t-context.audit.md" intent-seed-audit
python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$IV" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "AC1: audit 자리에 seed audit 가 있으면 exit 2"
rm -f "$D/2026-10-15-t-context.audit.md"
printf 'no frontmatter\n' > "$D/2026-10-15-t-context.state.md"
python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$IV" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "AC1: 상태 자리에 type 없는 파일이 있으면 exit 2"
# AC27 — 같은 날 같은 주제의 끝난 인터뷰(brief 자리에 context-brief) → <주제>-<HHMM> 자리 + 알림, 끝난 파일은 그대로
put_type "$D/2026-10-15-t-context.state.md" context-state
put_type "$D/2026-10-15-t-context.md" context-brief
put_type "$D/2026-10-15-t-context.audit.md" context-audit
sum_before="$(cat "$D"/2026-10-15-t-context* | cksum)"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>"$WORK/err"); rc=$?
assert_eq "$rc:$out" "0:$D/2026-10-15-t-0930-context.state.md" "AC27: 끝난 인터뷰 자리면 <주제>-<HHMM> 자리를 낸다"
assert_contains "$(cat "$WORK/err")" "같은 날 같은 주제의 컨텍스트 쌓기가 이미 끝났다" "AC27: 그 사실을 한 줄 알린다"
assert_eq "$(cat "$D"/2026-10-15-t-context* | cksum)" "$sum_before" "AC27: 끝난 인터뷰의 파일은 바뀌지 않는다"
# 양의 짝 — 끝나지 않은 상태 파일만 있으면 같은 자리(이어 가기 판단은 진입 단계 몫)
rm -f "$D/2026-10-15-t-context.md" "$D/2026-10-15-t-context.audit.md"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>/dev/null); rc=$?
assert_eq "$rc:$out" "0:$D/2026-10-15-t-context.state.md" "AC27 양의 짝: 끝나지 않은 상태 파일이면 같은 자리"
# 같은 분에 또 끝난 인터뷰 → 멈춘다
put_type "$D/2026-10-15-t-context.md" context-brief
put_type "$D/2026-10-15-t-0930-context.md" context-brief
err=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "AC27: 새 자리도 끝난 인터뷰면 exit 2"
assert_contains "$err" "에도 끝난 컨텍스트 쌓기가 있다" "AC27: 새 자리가 끝난 컨텍스트 쌓기면 그 사유를 낸다"
for tm in 2360 2400 930 09a0; do
  err=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time "$tm" --cwd "$IV" 2>&1 >/dev/null); rc=$?
  assert_eq "$rc" "2" "AC27: --time '${tm}' 은 exit 2"
  assert_contains "$err" "HHMM 이 아니다" "AC27: --time '${tm}' 의 사유를 낸다"
done
rm -f "$D/2026-10-15-t-0930-context.md"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 2359 --cwd "$IV" 2>/dev/null); rc=$?
assert_eq "$rc:$out" "0:$D/2026-10-15-t-2359-context.state.md" "AC27: --time 2359 는 통과한다(양성 대조)"
# 새 자리에 남의 파일(seed audit)이 있어도 멈춘다
put_type "$D/2026-10-15-t-0930-context.audit.md" intent-seed-audit
err=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "AC27: 새 자리에 남의 파일이 있으면 exit 2"
assert_contains "$err" "다른 종류의 파일이 있다" "AC27: 새 자리의 남의 파일 사유를 낸다"
rm -f "$D/2026-10-15-t-0930-context.audit.md"
# 새 자리가 작업 트리 밖으로 가는 링크이면(유효한 type 이어도) 멈춘다
put_type "$WORK/ac27-out.md" context-state
ln -s "$WORK/ac27-out.md" "$D/2026-10-15-t-0930-context.state.md"
err=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "AC27: 새 자리가 링크이면 exit 2"
assert_contains "$err" "링크를 거친다" "AC27: 새 자리 링크의 사유를 낸다"
rm -f "$D/2026-10-15-t-0930-context.state.md"
rm -f "$D"/2026-10-15-t-*context*
# AC4 — 그 자리가 끝났는지는 상태 파일 머리의 finished 칸이 먼저 정한다. 칸이 없으면(위 AC27) 결과 문서로 본다
put_fin() { printf -- '---\ntype: context-state\nseed: 없음\nfinished: %s\n---\nbody\n' "$2" > "$1"; }
slot() { rc=0; out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --time 0930 --cwd "$IV" 2>"$WORK/err") || rc=$?; }
put_fin "$D/2026-10-15-t-context.state.md" no; put_type "$D/2026-10-15-t-context.md" context-brief; slot
assert_eq "$rc:$out" "0:$D/2026-10-15-t-context.state.md" "AC4: finished: no 면 결과 문서가 있어도 그 자리를 낸다"
assert_eq "$(cat "$WORK/err")" "" "AC4: finished: no 면 이미 끝났다고 알리지 않는다"
put_fin "$D/2026-10-15-t-context.state.md" yes; slot
assert_eq "$rc:$out" "0:$D/2026-10-15-t-0930-context.state.md" "AC4: finished: yes 면 <주제>-<HHMM> 자리를 낸다"
rm -f "$D/2026-10-15-t-context.md"; slot
assert_eq "$rc:$out" "0:$D/2026-10-15-t-0930-context.state.md" "AC4: finished: yes 면 결과 문서가 없어도 <주제>-<HHMM> 자리다"
assert_contains "$(cat "$WORK/err")" "이미 끝났다($D/2026-10-15-t-context.state.md)" "AC4: 결과 문서가 없으면 없는 파일이 아니라 상태 파일을 댄다"
put_fin "$D/2026-10-15-t-0930-context.state.md" yes; slot
assert_eq "$rc:$out" "2:" "AC4: 새 자리도 finished: yes 면 멈춘다"
rm -f "$D"/2026-10-15-t-*context*
# git 이 아니면 --cwd 기준 + stderr 한 줄
NG="$WORK/iv-nogit"; mkdir -p "$NG"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$NG" 2>&1 >/dev/null)
got=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$NG" 2>/dev/null)
assert_eq "$got" "$NG/docs/superpowers/intent/2026-10-15-t-context.state.md" "§1-2: git 이 아니면 --cwd 기준 경로"
assert_contains "$out" "git 저장소가 아니다" "§1-2: git 이 아니면 그 사실을 stderr 로 낸다"
# git 이 다른 이유로 거부한 폴더(모르는 저장소 판 · 연결이 깨진 워크트리) — 저장소가 아니라고 하지 않고 git 의 말을 싣는다
REJ="$WORK/rejected-repo"; git init -q "$REJ" && git -C "$REJ" config core.repositoryformatversion 99
BWT="$WORK/broken-wt"; git -C "$WORK/main-repo" worktree add -q --detach "$BWT"
[ -f "$BWT/.git" ] && ok "전제: 끊을 워크트리가 실제로 만들어졌다" || no "전제: git worktree add 가 워크트리를 만들지 못했다 — 아래 깨진 워크트리 칸이 없는 폴더를 잰다"
rm -rf "$WORK/main-repo/.git/worktrees/broken-wt"
for d in "$REJ" "$BWT"; do
  out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$d" 2>&1 >/dev/null)
  got=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$d" 2>/dev/null); rc=$?
  assert_contains     "$out" "작업 트리를 확인하지 못했다" "git 거부(${d}): 확인하지 못했다고 한다"
  assert_contains     "$out" "fatal:" "git 거부(${d}): git 의 말을 싣는다"
  assert_not_contains "$out" "git 저장소가 아니다" "git 거부(${d}): 저장소가 아니라고 하지 않는다"
  assert_eq "$rc" "0" "git 거부(${d}): 종료 코드는 그대로다"
  assert_eq "$got" "$d/docs/superpowers/intent/2026-10-15-t-context.state.md" "git 거부(${d}): 경로는 그대로다"
done
# 옛 종류 글자는 새 줄기 자리에서도 그 자리의 종류다 — 끝난 일로 보고 남의 파일로 막지 않는다
put_type "$D/2026-10-16-o-context.md" interview-brief
out=$(python3 "$HELPER" context-state --topic o --date 2026-10-16 --time 0930 --cwd "$IV" 2>/dev/null); rc=$?
assert_eq "$rc:$out" "0:$D/2026-10-16-o-0930-context.state.md" "옛 type: interview-brief 도 끝난 일로 본다(새 줄기)"
rm -f "$D/2026-10-16-o-context.md"
# 하위 명령 이름 — 옛 이름 interview-state 는 받지 않는다(모르는 하위 명령, rc 2)
new_out=$(python3 "$HELPER" context-state --topic alias --date 2026-10-15 --cwd "$IV" 2>/dev/null); new_rc=$?
old_out=$(python3 "$HELPER" interview-state --topic alias --date 2026-10-15 --cwd "$IV" 2>"$WORK/old.err"); old_rc=$?
assert_eq "$old_rc|$old_out" "2|" "AC1: 옛 하위 명령 interview-state 는 rc 2 로 끝나고 경로를 내지 않는다"
assert_contains "$(cat "$WORK/old.err")" "unknown subcommand: interview-state" "옛 하위 명령은 모르는 하위 명령으로 거절된다(사유가 보인다)"
assert_eq "$new_out" "$IV/docs/superpowers/intent/2026-10-15-alias-context.state.md" "양의 짝: 새 이름은 새 폴더 · 새 꼴 경로다"
assert_eq "$new_rc" "0" "전제: 새 이름 호출이 rc 0 으로 경로를 낸다"
usage_out="$(python3 "$HELPER" 2>&1)"   # 인자 없이 부르면 rc 2 — 파이프로 넘기면 pipefail 이 그 rc 를 「없음」 으로 읽는다
assert_contains "$usage_out" "context-state" "양의 짝: usage 줄에 새 하위 명령이 있다"
assert_not_contains "$usage_out" "interview-state" "usage 줄에 옛 하위 명령이 없다"
# ── path-inside · 링크 거부 ───────────────────────────────────────────────
OUTD="$WORK/outside"; mkdir -p "$OUTD"
PI="$WORK/pi-repo"; mkdir -p "$PI/docs/real" && echo x > "$PI/docs/real/f.md"
python3 "$HELPER" path-inside --root "$PI" "$PI/docs/real/f.md" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "0" "path-inside 양성 대조: 안쪽 일반 파일 rc 0"
ln -s "$OUTD" "$PI/docs/lnk"
out=$(python3 "$HELPER" path-inside --root "$PI" "$PI/docs/lnk/f.md" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "path-inside: 링크 성분은 rc 2"
assert_contains "$out" "링크를 거친다" "path-inside: 사유가 stderr 에 나온다"
# 링크 사유의 괄호 안은 기준 폴더에서 본 경로다 — 절대경로(작업 폴더 이름)를 싣지 않는다
why="${out##*: }"
case "$why" in *"$WORK"*) no "path-inside: 링크 사유에 절대경로가 실렸다 — $why" ;; *) ok "path-inside: 링크 사유에 절대경로가 없다" ;; esac
assert_eq "$why" "링크를 거친다 (docs/lnk)" "path-inside: 깊은 성분이 링크면 사유가 기준 폴더에서 본 경로다"
ln -s "$OUTD" "$PI/toplnk"
out=$(python3 "$HELPER" path-inside --root "$PI" "$PI/toplnk/f.md" 2>&1 >/dev/null)
why="${out##*: }"
case "$why" in *"$WORK"*) no "path-inside: 첫 성분 링크 사유에 절대경로가 실렸다 — $why" ;; *) ok "path-inside: 첫 성분 링크 사유에 절대경로가 없다" ;; esac
assert_eq "$why" "링크를 거친다 (toplnk)" "path-inside: 첫 성분이 링크면 사유가 그 이름이다"
out=$(python3 "$HELPER" path-inside --root "$PI/" "$PI/docs/lnk/f.md" 2>&1 >/dev/null)
assert_eq "${out##*: }" "링크를 거친다 (docs/lnk)" "path-inside: 기준 폴더 끝의 / 는 사유를 바꾸지 않는다"
mkdir -p "$PI/한글 폴더"; ln -s "$OUTD" "$PI/한글 폴더/새 링크"
out=$(python3 "$HELPER" path-inside --root "$PI" "$PI/한글 폴더/새 링크/f.md" 2>&1 >/dev/null)
assert_eq "${out##*: }" "링크를 거친다 (한글 폴더/새 링크)" "path-inside: 한글 · 빈칸 이름이 사유에 그대로 실린다"
python3 "$HELPER" path-inside --root "$PI" "$PI/docs/../../x" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "path-inside: .. 탈출은 rc 2"
python3 "$HELPER" path-inside --root "$PI" "$PI/docs/lnk/../x" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "path-inside: 링크 뒤 .. (한 단계)는 rc 2"
python3 "$HELPER" path-inside --root "$PI" "$PI/docs/lnk/../../x" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "path-inside: 링크 뒤 .. (두 단계)는 rc 2"
python3 "$HELPER" path-inside --root "$PI" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "path-inside: 경로 인자가 없으면 rc 2"
# 논리 cwd(링크로 들어온 자리 · $PWD)의 접두만 물리 경로로 읽는다 — git 이 내는 물리 루트와 맞춰 잰다.
# cwd 가 아닌 링크 접두는 풀지 않는다(그 링크가 레포 안에 심긴 것일 수 있다). 그 아래 링크는 그대로 거부.
LC="$WORK/pi-logical"; ln -s "$PI" "$LC"
rc=0; ( cd "$LC" && PWD="$LC" python3 "$HELPER" path-inside --root "$PI" "$LC/docs/real/f.md" >/dev/null 2>&1 ) || rc=$?
assert_eq "$rc" "0" "path-inside: 논리 cwd 접두의 경로는 물리 루트 안으로 읽힌다(양성 대조)"
rc=0; ( cd "$LC" && PWD="$LC" python3 "$HELPER" path-inside --root "$LC" "$PI/docs/real/f.md" >/dev/null 2>&1 ) || rc=$?
assert_eq "$rc" "0" "path-inside: 논리 cwd 표기의 루트도 물리로 읽힌다(양성 대조)"
rc=0; ( cd "$LC" && PWD="$LC" python3 "$HELPER" path-inside --root "$PI" "$LC/docs/lnk/f.md" >/dev/null 2>&1 ) || rc=$?
assert_eq "$rc" "2" "path-inside: 논리 cwd 접두라도 그 아래 링크 성분은 rc 2"
out=$( cd "$LC" && PWD="$LC" python3 "$HELPER" path-inside --root "$PI" "$LC/docs/lnk/f.md" 2>&1 >/dev/null )
assert_eq "${out##*: }" "링크를 거친다 (docs/lnk)" "path-inside: 논리 cwd 에서도 사유는 물리 기준 폴더에서 본 경로다"
rc=0; python3 "$HELPER" path-inside --root "$PI" "$LC/docs/real/f.md" >/dev/null 2>&1 || rc=$?
assert_eq "$rc" "2" "path-inside: cwd 가 아닌 링크 접두는 물리로 읽지 않는다(rc 2)"
# 다른 저장소의 루트를 가리키는 링크 — 그 링크로 도출한 루트에 대어도 안으로 읽지 않는다
OR="$WORK/other-root"; mkdir -p "$OR"; mkdir -p "$PI/docs/sp"; ln -s "$OR" "$PI/docs/sp/iv"
rc=0; python3 "$HELPER" path-inside --root "$OR" "$PI/docs/sp/iv/x.md" >/dev/null 2>&1 || rc=$?
assert_eq "$rc" "2" "path-inside: 다른 루트를 가리키는 레포 안 링크를 거친 경로는 그 루트 기준으로도 rc 2"
# ── payload-root · 쓰기 관문의 루트 ─────────────────────────────────────────
PRR="$WORK/pr-repo"; mkdir -p "$PRR/docs/real" "$WORK/pr-out" && git -C "$PRR" init -q
got=$(python3 "$HELPER" payload-root "$PRR/docs/real/x-interview.md" 2>/dev/null); rc=$?
assert_eq "$rc:$got" "0:$PRR" "payload-root: 저장소 안이면 git 최상위(양성 대조)"
ln -s "$WORK/pr-out" "$PRR/docs/iv"
out=$(python3 "$HELPER" payload-root "$PRR/docs/iv/x-interview.md" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "payload-root: 인터뷰 폴더가 저장소 밖(git 아님) 폴더로 가는 링크면 rc 2"
assert_contains "$out" "링크를 거친다" "payload-root: 그 사유를 stderr 로 낸다"
ln -s "$WORK/pr-nowhere" "$PRR/docs/dg"
python3 "$HELPER" payload-root "$PRR/docs/dg/x-interview.md" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "payload-root: 인터뷰 폴더가 끊긴 링크면 rc 2"
PNG="$WORK/pr-nongit/sub"; mkdir -p "$PNG"
got=$(python3 "$HELPER" payload-root "$PNG/x-interview.md" 2>/dev/null); rc=$?
assert_eq "$rc:$got" "0:$PNG" "payload-root: 저장소가 아니면 payload 의 폴더(양성 대조)"
mkdir -p "$REJ/docs"
pout=$(python3 "$HELPER" payload-root "$REJ/docs/x-interview.md" 2>&1 >/dev/null); rc=$?
assert_contains     "$pout" "작업 트리를 확인하지 못했다" "payload-root(거부): 확인하지 못했다고 한다"
assert_contains     "$pout" "fatal:" "payload-root(거부): git 의 말을 싣는다"
assert_contains     "$pout" "$REJ/docs" "payload-root(거부): 확인하지 못한 폴더를 댄다"
assert_not_contains "$pout" "링크를 거친다" "payload-root(거부): 링크를 까닭으로 대지 않는다"
assert_eq "$rc" "2" "payload-root(거부): 멈추는 종료 코드는 그대로다"
# 거부된 레포를 레포 밖의 링크로 가리킨다. 「소유」 는 git 의 시험용 변수로 남의 레포처럼 보게 한다 — git 의 말에 링크 너머의
# 실제 경로가 든다. 폴더로 간 링크는 위에 .git 이 보이지 않아 그 폴더가 루트이고, 레포로 간 링크는 .git 이 보여 멈춘다
OWN="$WORK/owned-repo"; mkdir -p "$OWN/docs" && git init -q "$OWN"; ln -s "$OWN/docs" "$WORK/lnk-docs"; ln -s "$OWN" "$WORK/lnk-repo"
owned() { GIT_TEST_ASSUME_DIFFERENT_OWNER=1 "$@"; }
assert_contains "$(owned git -C "$WORK/lnk-docs" rev-parse --show-toplevel 2>&1)" "$OWN" "전제: git 이 거부하며 링크 너머의 경로를 댄다"
for row in "lnk-docs|0|$WORK/lnk-docs" "lnk-repo|2|"; do
  l="${row%%|*}"; want="${row#*|}"
  pout=$(owned python3 "$HELPER" payload-root "$WORK/$l/x-interview.md" 2>&1 >/dev/null)
  got=$(owned python3 "$HELPER" payload-root "$WORK/$l/x-interview.md" 2>/dev/null); rc=$?
  assert_eq "$rc|$got" "$want" "payload-root(${l} · 거부): 경로와 종료 코드는 그대로다"
  assert_contains     "$pout" "작업 트리를 확인하지 못했다" "payload-root(${l} · 거부): 확인하지 못했다고 한다"
  assert_not_contains "$pout" "작업 트리 밖" "payload-root(${l} · 거부): 작업 트리 밖이라 하지 않는다"
  assert_not_contains "$pout" "$OWN" "payload-root(${l} · 거부): 링크 너머의 경로를 싣지 않는다"
  assert_eq "$(printf '%s\n' "$pout" | wc -l | tr -d ' ')" "1" "payload-root(${l} · 거부): 한 줄이다"
done
# 짝 — 링크 너머가 진짜로 저장소가 아니면 확인한 것이라 말이 없다
ln -s "$PNG" "$WORK/lnk-plain"
pout=$(python3 "$HELPER" payload-root "$WORK/lnk-plain/x-interview.md" 2>&1); rc=$?
assert_eq "$rc:$pout" "0:$WORK/lnk-plain" "payload-root(링크 너머 저장소 아님): 경로만 낸다"
python3 "$HELPER" payload-root >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "payload-root: 인자가 없으면 rc 2"
# 글자표가 UTF-8 이 아닌 로캘에서도 한글이 든 경로를 바이트 그대로 낸다 — 깨지면: brief 리뷰와 컨텍스트 쌓기가 멀쩡한 레포에서 멈춘다
PKO="$WORK/한글 레포"; mkdir -p "$PKO/docs" "$WORK/한글 폴더" && git -C "$PKO" init -q
PKS="$PKO/.claude/spec-distill"
# 연결된 워크트리에서는 git 이 공용 폴더를 절대경로로 답한다(본 레포의 하위 폴더에서는 `../.git` 이라 한글이 없다)
git -C "$PKO" -c user.name=t -c user.email=t@e.invalid commit -q --allow-empty -m init; git -C "$PKO" worktree add -q --detach "$WORK/한글 곁가지"
for loc in en_US.ISO8859-1 ko_KR.eucKR C; do
  inloc() { (cd "$PKO/docs" && env -u LANG -u LC_CTYPE -u PYTHONIOENCODING LC_ALL="$loc" PYTHONUTF8=0 PYTHONCOERCECLOCALE=0 python3 "$@"); }
  # 맥의 파이썬은 로캘과 상관없이 경로를 UTF-8 로 다루고, 리눅스의 파이썬은 그 로캘의 글자표로 다룬다
  [ "$(inloc -c 'import sys; print(sys.getfilesystemencoding())')" = utf-8 ] || { echo "  SKIP: 한글 경로(${loc}) — 이 파이썬은 이 로캘에서 경로를 UTF-8 로 다루지 않는다"; continue; }
  cs=$(inloc -c 'import codecs, locale; print(codecs.lookup(locale.getpreferredencoding(False)).name)')
  case "$loc" in en_US.ISO8859-1) want=iso8859-1 ;; ko_KR.eucKR) want=euc_kr ;; C) want=ascii ;; esac
  assert_eq "$cs" "$want" "한글 경로(${loc}): 그 로캘의 글자표로 돈다(로캘이 없으면 여기서 실패한다)"
  got=$(inloc "$HELPER" payload-root "$PKO/docs/x.md" 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$PKO" "payload-root(${loc}): 한글 경로의 루트를 그대로 낸다"
  got=$(inloc "$HELPER" payload-root "$WORK/한글 폴더/x.md" 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$WORK/한글 폴더" "payload-root(${loc}): 저장소가 아닌 한글 폴더를 그대로 낸다"
  got=$(inloc "$HELPER" state-root 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$PKS" "state-root(${loc}): 한글 경로를 그대로 낸다"
  got=$(inloc "$HELPER" state-root "$WORK/한글 곁가지" 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$PKS" "state-root(${loc}): 연결된 워크트리에서도 본 레포의 한글 경로를 낸다"
  got=$(inloc -c 'import os, sys; sys.path.insert(0, sys.argv[1]); import state_path
top, common, kind, _said = state_path.git_places(sys.argv[2]); sys.stdout.buffer.write(os.fsencode("%s:%s:%s" % (kind, top, common)))' "$(dirname "$HELPER")" "$WORK/한글 곁가지" 2>/dev/null)
  assert_eq "$got" "ok:$WORK/한글 곁가지:$PKO/.git" "git_places(${loc}): 한글 경로 둘을 그대로 낸다"
  got=$(inloc "$HELPER" state-root-for "$PKO/docs/x.md" --ensure 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$PKS" "state-root-for --ensure(${loc}): 한글 경로를 그대로 낸다"
  got=$(inloc "$HELPER" context-state --topic t --date 2026-10-15 2>/dev/null); rc=$?
  assert_eq "$rc:$got" "0:$PKO/docs/superpowers/intent/2026-10-15-t-context.state.md" "context-state(${loc}): 한글 경로를 그대로 낸다"
done
# ── git_places · 작업 트리 루트와 공용 폴더를 한 번에 ─────────────────────────
# <폴더>마다 「종류|루트|공용 폴더|말이 있는가」 한 줄. 이름 속 개행은 repr 로 보인다
places() { python3 -c '
import sys
sys.path.insert(0, sys.argv[1])
import state_path
for d in sys.argv[2:]:
    top, common, kind, said = state_path.git_places(d)
    print("|".join([kind, repr(top), repr(None if common is None else str(common)), str(bool(said))]))
' "$(dirname "$HELPER")" "$@"; }
MR="$WORK/main-repo"; mkdir -p "$MR/s/t"
git init -q --separate-git-dir "$WORK/gf.git" "$WORK/gf"; git init -q --bare "$WORK/bare.git"
assert_eq "$(places "$MR")" "ok|'$MR'|'$MR/.git'|False" "git_places: 레포 맨 위 — 상대로 나온 공용 폴더를 푼다"
assert_eq "$(places "$MR/s/t")" "ok|'$MR'|'$MR/.git'|False" "git_places: 하위 폴더"
assert_eq "$(places "$WORK/wt-foo")" "ok|'$WORK/wt-foo'|'$MR/.git'|False" "git_places: 연결된 작업 트리는 제 루트와 본 레포의 공용 폴더다"
assert_eq "$(places "$WORK/gf")" "ok|'$WORK/gf'|'$WORK/gf.git'|False" "git_places: .git 이 파일인 작업 트리"
assert_eq "$(places "$WORK/bare.git" "$WORK/bare.git/refs")" "unknown|None|'$WORK/bare.git'|True
unknown|None|'$WORK/bare.git'|True" "git_places: 작업 트리가 없는 저장소는 공용 폴더만 낸다"
assert_eq "$(places "$WORK/non-git")" "not_repo|None|None|False" "git_places: 저장소가 아니다"
assert_eq "$(places "$REJ")" "unknown|None|None|True" "git_places: git 이 거부한 레포는 git 의 말을 낸다"
NL="$WORK/$(printf 'new\nline')"; git init -q "$NL"; mkdir "$NL/s"
git -C "$NL" -c user.name=t -c user.email=t@e.invalid commit -q --allow-empty -m i; git -C "$NL" worktree add -q --detach "$WORK/wt-nl"
assert_eq "$(places "$NL/s")" "ok|'$WORK/new\\nline'|'$WORK/new\\nline/.git'|False" "git_places: 루트 이름에 개행이 있어도 둘을 바로 가른다"
assert_eq "$(places "$WORK/wt-nl")" "ok|'$WORK/wt-nl'|'$WORK/new\\nline/.git'|False" "git_places: 공용 폴더 이름에 개행이 있어도 둘을 바로 가른다"
# 이미 있는 상태 파일을 읽지 못하면 「type 이 없다」 고 하지 않는다. 짝은 읽었는데 칸이 없는 파일이다
UR="$WORK/iv-unread"; mkdir -p "$UR/docs/superpowers/intent" && git -C "$UR" init -q
URF="$UR/docs/superpowers/intent/2026-10-15-t-context.state.md"
printf '\377\376bad' > "$URF"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$UR" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "context-state: 읽지 못하는 상태 파일이 있으면 rc 2"
assert_contains "$out" "(type: 읽지 못함)" "context-state: 읽지 못했다고 한다"
printf -- '---\nseed: 없음\n---\n' > "$URF"
out=$(python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$UR" 2>&1 >/dev/null)
assert_contains "$out" "(type: 없음)" "context-state: 읽었는데 칸이 없으면 없다고 한다"
LV="$WORK/iv-link"; mkdir -p "$LV/docs/superpowers" && git -C "$LV" init -q
ln -s "$OUTD" "$LV/docs/superpowers/intent"
python3 "$HELPER" context-state --topic t --date 2026-10-15 --cwd "$LV" >/dev/null 2>&1; rc=$?
assert_eq "$rc" "2" "context-state: 링크된 의도 폴더는 rc 2"
finish

#!/usr/bin/env bash
# 리더 자리의 끝에서 끝 — 상태 브랜치의 규칙 사본 → 시작 묶음의 규칙 · 맞추는 명령의 --rules-at → job sync 의 rules_at →
# 상태 계산의 「묶음 낡음」(R3 AC15) · 남의 고침은 묶음 알림으로 닫는다(AC21) · sync 가 같아진 사본을 지우고 갈라짐을 알린다(AC17).
# 대기 줄 — 상태 브랜치의 pending.md 에 쌓고 flush 가 확인된 줄만 옮긴다 · 사람 줄은 건너뛰어 센다(AC16 · AC21 · M15 · M16).
# 끝에서 끝 ①–④(걸음 22–25) — 두 rules-add 사이의 묶음 낡음 · 둘째 클론의 남의 고침과 confirm · rules-branch 머지 뒤 sync · 꺼진 설정의 R1 출력(AC14 · AC20).
# 규칙 PR 머지 뒤 사본 맞추기(걸음 24a · 24b · 24c) — 갈라진 쪽은 rules-reset 뒤 남길 고침만 다시(승격 24a · 보통 24c), 갈라지지 않은 승격 쪽은 rules-drop(24b).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_leader_seat_e2e.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
T0="$T"
trap 'rm -rf "$T0"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
repo_copy "$T0/a" new && ok "팀 레포를 세우고 지휘 표지를 쥐었다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }

for k in "user.name t" "user.email t@example.invalid" "commit.gpgsign false"; do git -C "$W" config $k; done   # 상태 브랜치 쓰기는 스크립트가 커밋한다
printf '.claude/\n' >> "$W/.git/info/exclude"
cb() { (cd "$W" && python3 "$S/conductor_branch.py" --root "$W" "$@") > "$T/cb.txt" 2>&1; echo $?; }
copy() {  # copy <레포> <세션> <규칙 사본 글> — 상태 브랜치에 규칙 사본 글을 통째로 쓰고 그 커밋을 낸다(걸음 6 · 10 — 10 은 다른 클론의 남의 고침이라 rules-add 가 거절한다)
  python3 - "$S" "$1" "$RM" "$2" "$RULES" "$3" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import conductor_branch as CB
root, roadmap, session, path, text = sys.argv[2:7]
print(CB.write(root, roadmap, session, lambda base: {path: text}, "규칙 사본").commit)
PY
}
stale_notes() {  # stale_notes — 마지막 상태 계산($T/s.json)의 E1 알림 가운데 「묶음 낡음」 으로 시작하는 것들
  js "$T/s.json" "[n for b in r['blocks'] if b['id']=='E1' for n in b['notes'] if n.startswith('묶음 낡음')]"
}
sync_cmd() { grep '^맞추는 명령: ' "$T/b.txt"; }
run_sync() {  # run_sync — 마지막 묶음의 맞추는 명령 줄 그대로 돌린다. rc 를 echo
  local cmd rc=0
  cmd="$(sync_cmd)"
  (cd "$W" && bash -c "${cmd#맞추는 명령: }") > "$T/out.txt" 2>&1 || rc=$?
  echo "$rc"
}
up() { g add -- "$TM/jobs/E1" && g commit -qm "$1" && push_br feature/tm-e1; }

RULES="$TM/RULES.md"; E1="$TM/jobs/E1"
B="$(g rev-parse origin/main)"
BASE_RULES="$(g show "$B:$RULES" 2>/dev/null)"
assert_eq "$([ -n "$BASE_RULES" ] && echo yes)" "yes" "준비: 기본 브랜치에 팀 규칙 파일이 있다"
g checkout -q -b feature/tm-e1 main
put "$E1/design.md" "E1 설계 한 줄" && put "$E1/plan-1.md" "E1 계획 한 줄" && g commit -qm "E1 설계 · 계획" && push_br feature/tm-e1
approved "spec 승인" E1 - - 2026-11-20 && approved "계획 검토" E1 1 - 2026-11-21 && push_br feature/tm-e1
assert_eq "$?" "0" "준비: 과제 브랜치에 설계 · 계획 · 관문 줄을 올렸다"

note "# 1 — ensure"
assert_eq "$(cb ensure --roadmap "$RM" --session "$SID")" "0" "1 ensure rc 0 — $(cat "$T/cb.txt")"
STATE="$(g for-each-ref --format='%(refname:short)' refs/heads/conductor/)"
assert_eq "$([ -n "$STATE" ] && echo yes)" "yes" "1 상태 브랜치가 섰다(${STATE})"

note "# 2 — 사본이 없으면 규칙은 기본 브랜치 · 맞추는 명령에 --rules-at 이 없다(H1 (가))"
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "2 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep -c "^규칙 (${B}):\$" "$T/b.txt")" "1" "2 규칙 머리는 기준 커밋 하나"
assert_not_contains "$(sync_cmd)" "--rules-at" "2 맞추는 명령에 --rules-at 이 없다"
assert_eq "$(sync_cmd | awk '{print $NF}')" "$(g rev-parse feature/tm-e1)" "2 맞추는 명령의 끝 낱말은 --job-at 의 커밋(양성 대조 — 줄을 읽었다)"

note "# 3 — 상태 브랜치에 규칙 사본"
NEW1="- [사본] 사본에서 더한 첫 줄 · 조건: 역할=worker · 출처: a · 확인: b"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$NEW1")" "0" "3 rules-add rc 0 — $(cat "$T/cb.txt")"
TIP1="$(g rev-parse "$STATE")"
assert_eq "$(g show "$TIP1:$RULES")" "$(printf '%s\n%s' "$BASE_RULES" "$NEW1")" "3 사본은 기본 브랜치의 규칙 글 뒤에 새 줄"
assert_eq "$(g show "$TIP1:$TM/rules-base.md")" "기본 브랜치 커밋: ${B}" "3 사본이 출발한 기본 브랜치 커밋을 적었다"

note "# 4 — 다시 묶음: 규칙은 사본의 끝 · 맞추는 명령 끝에 --rules-at <상태 끝>"
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "4 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep -c "^규칙 (${B} · 팀 규칙은 ${TIP1}):\$" "$T/b.txt")" "1" "4 규칙 머리에 상태 끝"
assert_contains "$(cat "$T/b.txt")" "$NEW1" "4 사본의 새 줄이 실린다"
assert_eq "$(sync_cmd | awk '{print $(NF-1), $NF}')" "--rules-at ${TIP1}" "4 맞추는 명령 끝이 --rules-at <상태 끝>"
assert_not_contains "$(grep '^알림: ' "$T/b.txt")" "남의 고침" "4 남의 고침 알림이 없다"

note "# 5 — 그 줄 그대로 job sync → 결과 파일 머리에 rules_at"
R1="$W/$E1/results/implement-plan-1-1.md"
assert_eq "$(run_sync)" "0" "5 맞추는 명령 rc 0 — $(cat "$T/out.txt")"
assert_eq "$(grep -c "^rules_at: ${TIP1}\$" "$R1") $(grep -A1 '^bundle_at:' "$R1" | tail -n 1)" "1 rules_at: ${TIP1}" "5 머리의 bundle_at 바로 뒤에 rules_at"
up "E1 결과 1"
g checkout -q main
assert_eq "$(status "$T/s.json" >/dev/null; stale_notes)" "[]" "5 규칙 사본 그대로면 묶음 낡음이 없다"

note "# 6 — 사본에 줄을 더하면 묶음 낡음(양성 대조)"
NEW2="- [사본] 사본에서 더한 둘째 줄 · 조건: 역할=worker · 출처: a · 확인: b"
TIP2="$(copy "$W" "$SID" "$(printf '%s\n%s\n%s\n' "$BASE_RULES" "$NEW1" "$NEW2")")"
assert_eq "$([ -n "$TIP2" ] && [ "$TIP2" != "$TIP1" ] && echo moved)" "moved" "6 상태 끝이 옮겨 갔다"
status "$T/s.json" >/dev/null
assert_eq "$(stale_notes)" "['묶음 낡음: implement-plan-1-1.md — 묶은 커밋 ${B:0:8} 뒤에 바뀜: ${RULES}']" "6 규칙 고침 뒤의 결과 파일은 묶음 낡음"

note "# 7 — 고친 뒤에 받은 묶음의 결과에는 묶음 낡음이 없다(AC15 끝 문장)"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "7 이어 쓰는 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep '^쓸 것: ' "$T/b.txt")" "쓸 것: ${E1}/results/implement-plan-1-1.md" "7 끝 줄이 없는 시도 1 을 잇는다"
assert_eq "$(sync_cmd | awk '{print $(NF-1), $NF}')" "--rules-at ${TIP2}" "7 맞추는 명령의 --rules-at 이 새 끝"
assert_eq "$(run_sync)" "0" "7 이어 쓰는 맞추는 명령 rc 0 — $(cat "$T/out.txt")"
assert_eq "$(grep -c '^rules_at:' "$R1") $(grep -A1 '^bundle_at:' "$R1" | tail -n 1)" "1 rules_at: ${TIP2}" "7 이어 쓰는 파일의 rules_at 이 그 자리에서 새 끝"
up "E1 결과 1 이어 씀"
g checkout -q main
assert_eq "$(status "$T/s.json" >/dev/null; stale_notes)" "[]" "7 이어 쓴 묶음의 결과에는 묶음 낡음이 없다"
g checkout -q feature/tm-e1
assert_eq "$(sync E1 implement-plan-1-1.md --end "$(g rev-parse HEAD)")" "0" "7 시도 1 에 끝 줄"
up "E1 결과 1 끝"
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "7 새 시도 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep '^쓸 것: ' "$T/b.txt")" "쓸 것: ${E1}/results/implement-plan-1-2.md" "7 끝난 시도 뒤의 묶음은 시도 2"
assert_eq "$(sync_cmd | awk '{print $(NF-1), $NF}')" "--rules-at ${TIP2}" "7 새 시도의 --rules-at 도 새 끝"
assert_eq "$(run_sync)" "0" "7 새 결과 파일을 만든다 — $(cat "$T/out.txt")"
assert_eq "$(grep -c "^rules_at: ${TIP2}\$" "$W/$E1/results/implement-plan-1-2.md")" "1" "7 새 결과 파일 머리에 새 끝"
up "E1 결과 2"
g checkout -q main
status "$T/s.json" >/dev/null
assert_eq "$(stale_notes)" "[]" "7 새 시도의 결과에는 묶음 낡음이 없다"

note "# 8 — rules_at 없는 결과 파일(끝 줄 없음)은 bundle_at 에서 견준다"
g checkout -q feature/tm-e1
assert_eq "$(sync E1 plan-plan-1-1.md --role worker --bundle-at "$B" --job-at "$(g rev-parse HEAD)")" "0" "8 인자 넷의 맞추는 명령으로 만든 결과 파일"
assert_eq "$(grep -c '^rules_at:' "$W/$E1/results/plan-plan-1-1.md"):$(grep -c '^끝 — ' "$W/$E1/results/plan-plan-1-1.md")" "0:0" "8 rules_at 도 끝 줄도 없다(양성 대조)"
up "E1 계획 결과 1"
g checkout -q main
status "$T/s.json" >/dev/null
assert_eq "$(stale_notes)" "['묶음 낡음: plan-plan-1-1.md — 묶은 커밋 ${B:0:8} 뒤에 바뀜: ${RULES}']" "8 사본이 있는 동안 bundle_at 의 규칙과 견줘 묶음 낡음"

note "# 9 — 이 클론에 없는 rules_at 은 재지 못했다"
GHOST="0123456789abcdef0123456789abcdef01234567"
g checkout -q feature/tm-e1
assert_eq "$(sync E1 design-1.md --role leader --bundle-at "$B" --job-at "$(g rev-parse HEAD)" --rules-at "$GHOST")" "0" "9 다른 클론이 쓴 rules_at 의 결과 파일(끝 줄 없음)"
up "E1 설계 결과 1"
g checkout -q main
status "$T/s.json" >/dev/null
assert_contains "$(stale_notes)" "묶음 낡음을 재지 못했다: design-1.md — 규칙을 읽은 커밋 ${GHOST:0:8} 가 이 레포에 없다" "9 재지 못했다고 알린다"
assert_not_contains "$(stale_notes)" "묶음 낡음: design-1.md" "9 「바뀜」 을 지어내지 않는다"

note "# 10 — 남의 고침이 있으면 묶음은 알림을 싣고 규칙은 기본 브랜치 · --rules-at 이 없다"
O2="$T/other"
git clone -q "$T/origin.git" "$O2" 2>/dev/null
for k in "user.name other" "user.email other@example.invalid" "commit.gpgsign false"; do git -C "$O2" config $k; done
printf '.claude/\n' >> "$O2/.git/info/exclude"
git -C "$O2" update-ref "refs/heads/$STATE" "refs/remotes/origin/$STATE"
assert_eq "$( (cd "$O2" && python3 "$CL" claim --roadmap "$RM" --session "$SID2") >/dev/null 2>&1; echo $?)" "0" "10 다른 클론이 자기 표지를 쥔다"
NEW3="- [남] 다른 클론이 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
FOREIGN_TIP="$(copy "$O2" "$SID2" "$(printf '%s\n%s\n%s\n%s\n' "$BASE_RULES" "$NEW1" "$NEW2" "$NEW3")")"
g fetch -q origin
assert_eq "$(g rev-parse "refs/remotes/origin/$STATE")" "$FOREIGN_TIP" "10 남의 고침을 받아 왔다(양성 대조)"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "10 묶음 rc 0 — $(cat "$T/b.err")"
assert_contains "$(grep '^알림: ' "$T/b.txt")" "알림: 확인되지 않은 남의 고침 1 — 규칙은 기본 브랜치의 글을 읽는다" "10 남의 고침 알림이 묶음에 실린다"
assert_eq "$(grep -c "^규칙 (${B}):\$" "$T/b.txt")" "1" "10 규칙 머리는 기준 커밋 하나"
assert_not_contains "$(cat "$T/b.txt")" "$NEW3" "10 남이 더한 줄을 싣지 않는다"
assert_not_contains "$(cat "$T/b.txt")" "$NEW1" "10 사본의 줄도 싣지 않는다 — 기본 브랜치의 글"
assert_not_contains "$(sync_cmd)" "--rules-at" "10 맞추는 명령에 --rules-at 이 없다"
g checkout -q main

note "# 11 — 남의 고침 동안 기본 브랜치 규칙으로 이어 쓰면 옛 rules_at 을 지우고 bundle_at 에서 견준다"
R2="$W/$E1/results/implement-plan-1-2.md"
status "$T/s.json" >/dev/null
assert_contains "$(stale_notes)" "묶음 낡음: implement-plan-1-2.md — 묶은 커밋 ${B:0:8} 뒤에 바뀜: ${RULES}" "11 이어 쓰기 전에는 옛 rules_at(TIP2)과 기본 브랜치를 견줘 낡음(양성 대조)"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "11 이어 쓰는 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep '^쓸 것: ' "$T/b.txt")" "쓸 것: ${E1}/results/implement-plan-1-2.md" "11 끝 줄이 없는 시도 2 를 잇는다"
assert_not_contains "$(sync_cmd)" "--rules-at" "11 맞추는 명령에 --rules-at 이 없다"
assert_eq "$(run_sync)" "0" "11 이어 쓰는 맞추는 명령 rc 0 — $(cat "$T/out.txt")"
assert_eq "$(grep -c '^rules_at:' "$R2")" "0" "11 옛 rules_at 줄이 지워졌다"
up "E1 결과 2 이어 씀"
g checkout -q main
status "$T/s.json" >/dev/null
assert_not_contains "$(stale_notes)" "implement-plan-1-2.md" "11 이어 쓴 결과에는 묶음 낡음이 없다"

note "# 12 — 새 레포: sync 가 같아진 사본을 지운다 · 올릴 것은 남긴다 · 갈라짐을 알린다 · 남의 고침이면 지우지 않는다(AC17)"
repo_copy "$T0/b" new && ok "둘째 팀 레포를 세우고 지휘 표지를 쥐었다" || { no "둘째 팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
for k in "user.name t" "user.email t@example.invalid" "commit.gpgsign false"; do git -C "$W" config $k; done
printf '.claude/\n' >> "$W/.git/info/exclude"
csync() { (cd "$W" && python3 "$S/conductor_status.py" --root "$W" sync --roadmap "$RM" --session "$SID") > "$T/cs.txt" 2>&1; echo $?; }
stip() { g rev-parse "refs/heads/$STATE"; }
on_tip() { if g cat-file -e "$(stip):$1" 2>/dev/null; then echo 있다; else echo 없다; fi; }   # on_tip <경로> — 상태 브랜치 끝에 그 파일이 있는가
gap() { g show "$(stip):$TM/STATUS.md" | grep -A1 '^## 안 올린 규칙 고침$' | tail -n 1; }
merge_rules() {  # merge_rules — 상태 브랜치의 사본 글을 그대로 기본 브랜치에 커밋해 올린다(규칙 PR 머지 흉내)
  g show "$(stip):$RULES" > "$W/$RULES" && g add -- "$RULES" && g commit -qm "규칙 고침 머지 흉내" && push_main
}
assert_eq "$(cb ensure --roadmap "$RM" --session "$SID")" "0" "12 ensure rc 0 — $(cat "$T/cb.txt")"
STATE="$(g for-each-ref --format='%(refname:short)' refs/heads/conductor/)"
assert_eq "$(csync)" "0" "12 첫 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(gap)" "- 0줄" "12 사본이 없으면 0줄"

note "# 13 — 올릴 것이면 남긴다"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$NEW1")" "0" "13 rules-add rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(csync)" "0" "13 sync rc 0 — $(cat "$T/cs.txt")"
assert_not_contains "$(cat "$T/cs.txt")" "다른 곳에서 이 브랜치에 썼다" "13 남이 쓰지 않았으면 알리지 않는다(아래 17 의 짝)"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "있다 있다" "13 올릴 사본은 남는다"
assert_eq "$(gap)" "- 1줄" "13 STATUS 가 1줄"

note "# 14 — 같아지면 지운다"
merge_rules && ok "14 사본 글을 기본 브랜치에 머지했다(흉내)" || no "14 머지 흉내 실패"
assert_eq "$(csync)" "0" "14 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "없다 없다" "14 같아진 사본과 rules-base.md 를 지웠다"
assert_eq "$(gap)" "- 0줄" "14 STATUS 가 0줄"

note "# 15 — STATUS 가 같아도 지운다(S5)"
assert_eq "$(csync)" "0" "15 한 번 더 sync rc 0 — $(cat "$T/cs.txt")"
assert_contains "$(cat "$T/cs.txt")" "달라진 것이 없다" "15 같은 STATUS 면 조기 반환한다(양성 대조)"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$NEW2")" "0" "15 rules-add rc 0 — $(cat "$T/cb.txt")"
merge_rules && ok "15 사본 글을 기본 브랜치에 머지했다(흉내)" || no "15 머지 흉내 실패"
assert_eq "$(gap) $(on_tip "$RULES")" "- 0줄 있다" "15 STATUS 는 이미 0줄이고 사본은 있다(양성 대조)"
assert_eq "$(csync)" "0" "15 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "없다 없다" "15 STATUS 가 같아도 사본을 지웠다"
assert_not_contains "$(cat "$T/cs.txt")" "달라진 것이 없다" "15 조기 반환을 타지 않았다"

note "# 16 — 갈라지면 알린다"
NEW3="- [사본] 둘째 레포에서 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
NEW4="- [다른] 다른 손이 기본 브랜치에 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$NEW3")" "0" "16 rules-add rc 0 — $(cat "$T/cb.txt")"
printf '%s\n' "$NEW4" >> "$W/$RULES" && g add -- "$RULES" && g commit -qm "다른 손의 규칙 고침" && push_main
assert_eq "$(csync)" "0" "16 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(grep -c '^\[spec-distill\] 규칙 사본이 기본 브랜치와 갈라졌다' "$T/cs.txt")" "1" "16 갈라짐을 알리는 줄 — $(cat "$T/cs.txt")"
assert_eq "$(on_tip "$RULES")" "있다" "16 갈라진 사본은 남는다"
assert_eq "$(cb rules-branch --roadmap "$RM" --session "$SID" --branch chore/tm-rules)" "1" "16 rules-branch 는 만들지 않는다(1)"
assert_contains "$(cat "$T/cb.txt")" "│ -${NEW4}" "16 rules-branch 가 차이를 낸다"
assert_eq "$(g for-each-ref --format=x refs/heads/chore/tm-rules)" "" "16 브랜치가 없다"

note "# 17 — 남의 고침이면 지우지 않는다(S6)"
O3="$T/other"
git clone -q "$T/origin.git" "$O3" 2>/dev/null
for k in "user.name other" "user.email other@example.invalid" "commit.gpgsign false"; do git -C "$O3" config $k; done
printf '.claude/\n' >> "$O3/.git/info/exclude"
git -C "$O3" update-ref "refs/heads/$STATE" "refs/remotes/origin/$STATE"
assert_eq "$( (cd "$O3" && python3 "$CL" claim --roadmap "$RM" --session "$SID2") >/dev/null 2>&1; echo $?)" "0" "17 다른 클론이 자기 표지를 쥔다"
MAIN_RULES="$(g show "origin/main:$RULES")"
FOREIGN_TIP="$(copy "$O3" "$SID2" "${MAIN_RULES}"$'\n')"   # 끝 줄바꿈은 $( ) 밖에서 붙인다 — 안에서 붙이면 깎인다
g fetch -q origin
assert_eq "$(g rev-parse "refs/remotes/origin/$STATE")" "$FOREIGN_TIP" "17 남이 사본을 기본 브랜치 글과 같게 고친 끝을 받아 왔다(양성 대조)"
assert_eq "$(csync)" "0" "17 sync rc 0 — $(cat "$T/cs.txt")"
assert_contains "$(cat "$T/cs.txt")" "[spec-distill] 다른 곳에서 이 브랜치에 썼다 — ${FOREIGN_TIP:0:8} · " "17 받아 온 남의 끝 위로 앞당겼으면 알린다(AC3)"
assert_eq "$(g merge-base --is-ancestor "$FOREIGN_TIP" "$(stip)" && echo 위)" "위" "17 sync 가 남의 끝 위에 썼다(양성 대조)"
assert_eq "$(g rev-parse "$(stip):$RULES")" "$(g rev-parse "origin/main:$RULES")" "17 사본은 기본 브랜치 글과 바이트까지 같다(양성 대조 — 남의 고침만이 지우지 않는 까닭)"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "있다 있다" "17 확인되지 않은 남의 고침이면 지우지 않는다"
assert_eq "$(grep -c '^\[spec-distill\] 확인되지 않은 남의 고침 1 — conductor_branch.py confirm' "$T/cs.txt")" "1" "17 sync 가 확인되지 않은 남의 고침을 알린다(AC21) — $(cat "$T/cs.txt")"

note "# 18 — confirm 으로 확인하면 알림이 사라지고 그 끝의 내용을 쓴다(AC21)"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID")" "1" "18 확인 표시 없는 confirm 은 보고하고 1 — $(cat "$T/cb.txt")"
assert_contains "$(cat "$T/cb.txt")" "${FOREIGN_TIP:0:8} · " "18 보고에 남의 커밋이 있다"
CTIP="$(sed -n '$s/^확인할 끝: //p' "$T/cb.txt")"
assert_eq "$CTIP" "$(stip)" "18 마지막 줄이 확인할 끝(40자)"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID" --confirmed "${CTIP:0:8}")" "2" "18 앞 8자는 받지 않는다(I4)"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID" --confirmed "$CTIP")" "0" "18 그 끝으로 확인 rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(csync)" "0" "18 sync rc 0 — $(cat "$T/cs.txt")"
assert_not_contains "$(cat "$T/cs.txt")" "확인되지 않은 남의 고침" "18 확인한 뒤에는 알리지 않는다"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "없다 없다" "18 확인한 뒤에는 같아진 사본을 지운다"

note "# 19 — 대기 줄: 상태 브랜치 자리의 같은 줄 둘 → flush 가 결정 기록에 하나 · pending.md 에서 둘 다 뺀다(AC16 · 다중집합)"
repo_copy "$T0/c" new && ok "셋째 팀 레포를 세우고 지휘 표지를 쥐었다" || { no "셋째 팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
for k in "user.name t" "user.email t@example.invalid" "commit.gpgsign false"; do git -C "$W" config $k; done
printf '.claude/\n' >> "$W/.git/info/exclude"
PEND="$TM/pending.md"; INTENT="$TM/jobs/E1/INTENT.md"
pend() { led add --roadmap "$RM" --session "$SID" --section "쌓인 기록" --cells "E1 · 지휘 기록 · $1"; }   # pend <글> — rc 를 echo, 출력은 $T/led.txt
flush() { led flush --roadmap "$RM" --session "$SID" --epic E1 --spec "$W/$TM/jobs/E1/design.md"; }   # 과제 폴더 안 경로 — 지금 레포의 것
seen_pend() {  # seen_pend — 읽을 끝(로컬과 원격 추적 가운데 앞선 쪽)의 pending.md
  local tip
  tip="$(python3 - "$S" "$W" "$(basename "$TM")" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import conductor_branch as CB
print(CB.seen_tip(sys.argv[2], sys.argv[3])[0])
PY
)"
  g show "${tip}:${PEND}" 2>/dev/null
}
decided() { grep -c -F -x -- "- $1" "$W/$INTENT"; }   # decided <글> — INTENT.md 에 그 줄이 몇 번
assert_eq "$([ -f "$W/$INTENT" ] && echo yes)" "yes" "19 준비: 과제 E1 의 INTENT.md 가 있다"
assert_eq "$(cb ensure --roadmap "$RM" --session "$SID")" "0" "19 ensure rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(pend "결정 · 2026-11-20 · 같은 결정")" "0" "19 첫 add rc 0 — $(cat "$T/led.txt")"
assert_eq "$(pend "결정 · 2026-11-20 · 같은 결정")" "0" "19 같은 줄 둘째 add rc 0 — $(cat "$T/led.txt")"
assert_eq "$(seen_pend | grep -c -F -x -- "- E1 · 지휘 기록 · 결정 · 2026-11-20 · 같은 결정")" "2" "19 pending.md 에 같은 줄 둘(양성 대조)"
assert_eq "$(flush)" "0" "19 flush rc 0 — $(cat "$T/led.txt")"
assert_eq "$(decided "결정 · 2026-11-20 · 같은 결정")" "1" "19 결정 기록에 그 줄이 하나"
assert_eq "$(seen_pend | grep -c '^- E1 · 지휘 기록 · ')" "0" "19 pending.md 의 E1 지휘 기록 줄이 모두 빠졌다"

note "# 20 — 브랜치 전 기계 상태의 사람 줄 · 보통 줄 + 남이 심은 사람 줄 · 보통 줄 → flush 는 보통 줄(기계 상태)만 옮긴다(M15 · M16 · I6)"
repo_copy "$T0/d" new && ok "넷째 팀 레포를 세우고 지휘 표지를 쥐었다" || { no "넷째 팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
for k in "user.name t" "user.email t@example.invalid" "commit.gpgsign false"; do git -C "$W" config $k; done
printf '.claude/\n' >> "$W/.git/info/exclude"
assert_eq "$(pend "spec 승인 · 2026-11-20 · 기계 사람 줄")" "0" "20 브랜치 전 사람 줄은 기계 상태로 rc 0 — $(cat "$T/led.txt")"
assert_contains "$(cat "$T/led.txt")" "[spec-distill] 상태 브랜치가 없어 기계 상태에 쌓았다 — ensure 뒤의 줄부터 상태 브랜치에 쌓는다" "20 브랜치가 없다고 알린다"
assert_eq "$(pend "결정 · 2026-11-20 · 기계 보통 줄")" "0" "20 브랜치 전 보통 줄 rc 0 — $(cat "$T/led.txt")"
assert_eq "$(cb ensure --roadmap "$RM" --session "$SID")" "0" "20 ensure rc 0 — $(cat "$T/cb.txt")"
STATE="$(g for-each-ref --format='%(refname:short)' refs/heads/conductor/)"
O4="$T/other"
git clone -q "$T/origin.git" "$O4" 2>/dev/null
for k in "user.name other" "user.email other@example.invalid" "commit.gpgsign false"; do git -C "$O4" config $k; done
printf '.claude/\n' >> "$O4/.git/info/exclude"
git -C "$O4" update-ref "refs/heads/$STATE" "refs/remotes/origin/$STATE"
assert_eq "$( (cd "$O4" && python3 "$CL" claim --roadmap "$RM" --session "$SID2") >/dev/null 2>&1; echo $?)" "0" "20 다른 클론이 자기 표지를 쥔다"
PLANTED="$(python3 - "$S" "$O4" "$RM" "$SID2" "$PEND" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import conductor_branch as CB
root, roadmap, session, path = sys.argv[2:6]
lines = "- E1 · 지휘 기록 · spec 승인 · 2026-11-20 · 남의 사람 줄\n- E1 · 지휘 기록 · 결정 · 2026-11-20 · 남의 보통 줄\n"
print(CB.write(root, roadmap, session, lambda base: {path: (base.read(path) or "") + lines}, "남의 대기 줄").commit)
PY
)"
g fetch -q origin
assert_eq "$(g rev-parse "refs/remotes/origin/$STATE")" "$PLANTED" "20 남이 심은 대기 줄을 받아 왔다(양성 대조)"
assert_eq "$(led pending --roadmap "$RM" --epic E1)" "0" "20 pending rc 0"
assert_eq "$(cat "$T/led.txt")" "$(printf '%s\n' "- spec 승인 · 2026-11-20 · 기계 사람 줄" "- 결정 · 2026-11-20 · 기계 보통 줄" "- spec 승인 · 2026-11-20 · 남의 사람 줄   (확인되지 않은 남의 고침)" "- 결정 · 2026-11-20 · 남의 보통 줄   (확인되지 않은 남의 고침)")" "20 두 자리를 기계 상태 먼저 · 남의 줄에 표시"
assert_eq "$(flush)" "0" "20 flush rc 0 — $(cat "$T/led.txt")"
assert_contains "$(cat "$T/led.txt")" "[spec-distill] 사람 줄이라 옮기지 않은 대기 줄 2 — record --human 으로 적고 drop 으로 지운다" "20 사람 줄 둘을 건너뛰어 센다"
assert_contains "$(cat "$T/led.txt")" "[spec-distill] 확인되지 않은 남의 고침이 더한 대기 줄 1 — 옮기지 않았다" "20 남의 보통 줄 하나를 세고 옮기지 않는다"
assert_eq "$(decided "결정 · 2026-11-20 · 기계 보통 줄"):$(decided "결정 · 2026-11-20 · 남의 보통 줄"):$(grep -c '사람 줄' "$W/$INTENT")" "1:0:0" "20 결정 기록에 기계 상태의 보통 줄만"
assert_eq "$(led pending --roadmap "$RM" --epic E1)" "0" "20 flush 뒤 pending rc 0"
assert_eq "$(cat "$T/led.txt")" "$(printf '%s\n' "- spec 승인 · 2026-11-20 · 기계 사람 줄" "- spec 승인 · 2026-11-20 · 남의 사람 줄   (확인되지 않은 남의 고침)" "- 결정 · 2026-11-20 · 남의 보통 줄   (확인되지 않은 남의 고침)")" "20 기계 상태의 사람 줄은 남고(I6) 보통 줄만 빠졌다 · pending.md 의 사람 줄 · 남의 보통 줄이 남았다"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID")" "1" "20 확인 표시 없는 confirm 은 보고하고 1 — $(cat "$T/cb.txt")"
CTIP="$(sed -n '$s/^확인할 끝: //p' "$T/cb.txt")"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID" --confirmed "$CTIP")" "0" "20 그 끝으로 확인 rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(flush)" "0" "20 confirm 뒤 flush rc 0 — $(cat "$T/led.txt")"
assert_contains "$(cat "$T/led.txt")" "쌓인 기록 1줄을 옮겼고 0줄은 이미 있어 건너뛰었다(커밋은 리더가)" "20 확인한 남의 보통 줄을 옮겼다"
assert_not_contains "$(cat "$T/led.txt")" "확인되지 않은 남의 고침이 더한 대기 줄" "20 확인한 뒤에는 남의 줄로 세지 않는다"
assert_eq "$(decided "결정 · 2026-11-20 · 남의 보통 줄")" "1" "20 결정 기록에 남의 보통 줄이 하나"
assert_eq "$(seen_pend)" "- E1 · 지휘 기록 · spec 승인 · 2026-11-20 · 남의 사람 줄" "20 pending.md 에는 남의 사람 줄만 남았다"

note "# 21 — 꺼진 설정: 같은 걸음은 R1 의 출력 그대로(사람 줄이 섞이면 2 로 멈춘다 · AC20)"
printf -- '---\nstate_branch: 끔\n---\n' > "$W/.devbrew.md" && g add -- .devbrew.md && g commit -qm "상태 브랜치 끔" && push_main
assert_eq "$(pend "결정 · 2026-11-20 · 꺼진 뒤 줄")" "0" "21 꺼진 설정의 add rc 0 — $(cat "$T/led.txt")"
assert_eq "$(cat "$T/led.txt")" "적었다 — 쌓인 기록: E1 · 지휘 기록 · 결정 · 2026-11-20 · 꺼진 뒤 줄" "21 add 의 출력은 R1 의 글 그대로(알림 없음)"
BEFORE="$(cksum < "$W/$INTENT")"
assert_eq "$(flush)" "2" "21 사람 줄이 섞인 flush 는 2 — $(cat "$T/led.txt")"
assert_eq "$(cat "$T/led.txt")" "[spec-distill] 사람 줄(spec 승인)은 record --human 으로만 적는다 — 고른 글을 인자로 받지 않는다" "21 R1 의 멈춤 글 그대로"
assert_eq "$(cksum < "$W/$INTENT")" "$BEFORE" "21 결정 기록은 그대로"

note "# 22 — 끝에서 끝 ①: rules-add → 묶음 → job sync → rules-add → 묶음 낡음은 앞 결과에만(AC15)"
repo_copy "$T0/e" new && ok "다섯째 팀 레포를 세우고 지휘 표지를 쥐었다" || { no "다섯째 팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
for k in "user.name t" "user.email t@example.invalid" "commit.gpgsign false"; do git -C "$W" config $k; done
printf '.claude/\n' >> "$W/.git/info/exclude"
B="$(g rev-parse origin/main)"
BASE_RULES="$(g show "$B:$RULES" 2>/dev/null)"
g checkout -q -b feature/tm-e1 main
put "$E1/design.md" "E1 설계 한 줄" && put "$E1/plan-1.md" "E1 계획 한 줄" && g commit -qm "E1 설계 · 계획" && push_br feature/tm-e1
approved "spec 승인" E1 - - 2026-11-20 && approved "계획 검토" E1 1 - 2026-11-21 && push_br feature/tm-e1
assert_eq "$?" "0" "22 준비: 과제 브랜치에 설계 · 계획 · 관문 줄을 올렸다"
assert_eq "$(cb ensure --roadmap "$RM" --session "$SID")" "0" "22 ensure rc 0 — $(cat "$T/cb.txt")"
STATE="$(g for-each-ref --format='%(refname:short)' refs/heads/conductor/)"
L1="- [사본] 끝에서 끝 첫 줄 · 조건: 역할=worker · 출처: a · 확인: b"
L2="- [사본] 끝에서 끝 둘째 줄 · 조건: 역할=worker · 출처: a · 확인: b"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$L1")" "0" "22 첫 rules-add rc 0 — $(cat "$T/cb.txt")"
TA="$(stip)"
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "22 첫 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep -c "^규칙 (${B} · 팀 규칙은 ${TA}):\$" "$T/b.txt") $(sync_cmd | awk '{print $(NF-1), $NF}')" "1 --rules-at ${TA}" "22 규칙 머리와 맞추는 명령이 첫 사본 끝"
assert_eq "$(run_sync)" "0" "22 첫 job sync rc 0 — $(cat "$T/out.txt")"
up "E1 결과 1"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$L2")" "0" "22 둘째 rules-add rc 0 — $(cat "$T/cb.txt")"
TB="$(stip)"
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "0" "22 둘째 묶음(계획 단계) rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep '^쓸 것: ' "$T/b.txt") $(sync_cmd | awk '{print $(NF-1), $NF}')" "쓸 것: ${E1}/results/plan-plan-1-1.md --rules-at ${TB}" "22 둘째 묶음은 둘째 사본 끝"
assert_eq "$(run_sync)" "0" "22 둘째 job sync rc 0 — $(cat "$T/out.txt")"
up "E1 계획 결과 1"
g checkout -q main
status "$T/s.json" >/dev/null
assert_eq "$(stale_notes)" "['묶음 낡음: implement-plan-1-1.md — 묶은 커밋 ${B:0:8} 뒤에 바뀜: ${RULES}']" "22 묶음 낡음은 둘째 rules-add 앞의 결과에만(뒤에 받은 plan-plan-1-1.md 에는 없다)"

note "# 23 — 끝에서 끝 ②: 둘째 클론의 규칙 사본 · pending.md 고침 → 알림 · 기본 브랜치 규칙 · flush 가 옮기지 않음 → confirm → 사본을 싣고 옮긴다(AC21)"
O5="$T/other"
git clone -q "file://$T/origin.git" "$O5" 2>/dev/null
for k in "user.name other" "user.email other@example.invalid" "commit.gpgsign false"; do git -C "$O5" config $k; done
printf '.claude/\n' >> "$O5/.git/info/exclude"
git -C "$O5" update-ref "refs/heads/$STATE" "refs/remotes/origin/$STATE"
assert_eq "$( (cd "$O5" && python3 "$CL" claim --roadmap "$RM" --session "$SID2") >/dev/null 2>&1; echo $?)" "0" "23 둘째 클론이 자기 표지를 쥔다"
LF="- [남] 둘째 클론이 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
F1="$(copy "$O5" "$SID2" "$(printf '%s\n%s\n%s\n%s\n' "$BASE_RULES" "$L1" "$L2" "$LF")")"
F2="$(python3 - "$S" "$O5" "$RM" "$SID2" "$PEND" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import conductor_branch as CB
root, roadmap, session, path = sys.argv[2:6]
line = "- E1 · 지휘 기록 · 결정 · 2026-11-21 · 둘째 클론의 결정\n"
print(CB.write(root, roadmap, session, lambda base: {path: (base.read(path) or "") + line}, "남의 대기 줄").commit)
PY
)"
g fetch -q origin
assert_eq "$(g rev-parse "refs/remotes/origin/$STATE")" "$F2" "23 둘째 클론의 두 커밋을 받아 왔다(양성 대조)"
assert_eq "$(g rev-list --count "$TB..$F2")" "2" "23 남의 커밋이 둘(규칙 사본 · pending.md)"
assert_eq "$(csync)" "0" "23 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(grep -c '^\[spec-distill\] 확인되지 않은 남의 고침 2 — conductor_branch.py confirm' "$T/cs.txt")" "1" "23 sync 가 두 쪽 남의 고침 2 를 알린다 — $(cat "$T/cs.txt")"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "23 남의 고침 뒤 묶음 rc 0 — $(cat "$T/b.err")"
assert_contains "$(grep '^알림: ' "$T/b.txt")" "알림: 확인되지 않은 남의 고침 1 — 규칙은 기본 브랜치의 글을 읽는다" "23 묶음은 규칙 쪽 남의 고침 1 을 알린다"
assert_eq "$(grep -c "^규칙 (${B}):\$" "$T/b.txt")" "1" "23 규칙 머리는 기본 브랜치 커밋"
assert_not_contains "$(cat "$T/b.txt")" "$LF" "23 남이 더한 줄을 싣지 않는다"
assert_not_contains "$(sync_cmd)" "--rules-at" "23 맞추는 명령에 --rules-at 이 없다"
g checkout -q main
assert_eq "$(flush)" "0" "23 확인 전 flush rc 0 — $(cat "$T/led.txt")"
assert_contains "$(cat "$T/led.txt")" "[spec-distill] 확인되지 않은 남의 고침이 더한 대기 줄 1 — 옮기지 않았다" "23 flush 가 남의 대기 줄을 세고 옮기지 않는다"
assert_eq "$(decided "결정 · 2026-11-21 · 둘째 클론의 결정")" "0" "23 결정 기록에 남의 줄이 없다"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID")" "1" "23 확인 표시 없는 confirm 은 보고하고 1 — $(cat "$T/cb.txt")"
assert_contains "$(cat "$T/cb.txt")" "${F1:0:8} · " "23 보고에 규칙 사본을 고친 남의 커밋"
assert_contains "$(cat "$T/cb.txt")" "${F2:0:8} · " "23 보고에 pending.md 를 고친 남의 커밋"
CTIP="$(sed -n '$s/^확인할 끝: //p' "$T/cb.txt")"
assert_eq "$CTIP" "$(stip)" "23 마지막 줄이 확인할 끝(40자)"
assert_eq "$(cb confirm --roadmap "$RM" --session "$SID" --confirmed "$CTIP")" "0" "23 그 끝으로 확인 rc 0 — $(cat "$T/cb.txt")"
TC="$(stip)"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "23 확인 뒤 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep -c "^규칙 (${B} · 팀 규칙은 ${TC}):\$" "$T/b.txt")" "1" "23 확인 뒤 규칙 머리는 상태 끝"
assert_contains "$(cat "$T/b.txt")" "$LF" "23 확인 뒤 묶음이 사본(남이 더한 줄)을 싣는다"
assert_not_contains "$(grep '^알림: ' "$T/b.txt")" "남의 고침" "23 확인 뒤 남의 고침 알림이 없다"
assert_eq "$(sync_cmd | awk '{print $(NF-1), $NF}')" "--rules-at ${TC}" "23 확인 뒤 맞추는 명령에 --rules-at"
g checkout -q main
assert_eq "$(flush)" "0" "23 확인 뒤 flush rc 0 — $(cat "$T/led.txt")"
assert_not_contains "$(cat "$T/led.txt")" "확인되지 않은 남의 고침이 더한 대기 줄" "23 확인 뒤에는 남의 줄로 세지 않는다"
assert_eq "$(decided "결정 · 2026-11-21 · 둘째 클론의 결정")" "1" "23 확인 뒤 flush 가 남의 줄을 옮겼다"
g checkout -q -- "$INTENT"

note "# 24 — 끝에서 끝 ③: rules-branch → 기본 브랜치에 머지 → sync 가 사본을 지우고 STATUS 가 0줄(AC17)"
assert_eq "$(cb rules-branch --roadmap "$RM" --session "$SID" --branch chore/tm-rules)" "0" "24 rules-branch rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(g show "chore/tm-rules:$RULES")" "$(g show "$(stip):$RULES")" "24 규칙 브랜치의 규칙 파일이 사본 글"
g merge -q --no-edit chore/tm-rules && push_main
assert_eq "$(g rev-parse "origin/main:$RULES")" "$(g rev-parse "$(stip):$RULES")" "24 기본 브랜치의 규칙이 사본과 같다(양성 대조)"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "있다 있다" "24 머지 직후에는 사본이 남아 있다(양성 대조)"
assert_eq "$(csync)" "0" "24 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "없다 없다" "24 머지된 사본과 rules-base.md 를 지웠다"
assert_eq "$(gap)" "- 0줄" "24 STATUS 가 0줄"

note "# 24a — 승격 머지 뒤: 기본 브랜치에 있던 줄을 올렸으면 갈라지고, rules-reset 뒤 다시 더한 줄만 사본에 남는다"
HB="${RD}HANDBOOK.md"
promote() {  # promote <줄> — 지금 브랜치의 한 커밋에서 그 줄을 팀 규칙에서 빼고 공통 규칙에 더한다(승격 커밋 흉내)
  grep -vxF -- "$1" "$W/$RULES" > "$T/rules.new"
  cp "$T/rules.new" "$W/$RULES" && printf '%s · 반례 확인: 2026-11-21 찾아봤다\n' "$1" >> "$W/$HB" && g add -- "$RULES" "$HB" && g commit -qm "승격 흉내"
}
KEEP="- [사본] 승격 PR 을 연 뒤 사본에 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
g checkout -q -b chore/tm-up1 main && promote "$L1" && g checkout -q main && ok "24a 기본 브랜치에 있던 줄의 승격 브랜치를 만들었다" || no "24a 승격 브랜치를 만들지 못했다"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$KEEP")" "0" "24a PR 을 연 뒤 rules-add rc 0 — $(cat "$T/cb.txt")"
g merge -q --no-edit chore/tm-up1 && push_main && ok "24a 승격 PR 을 머지했다(흉내)" || no "24a 머지 흉내 실패"
assert_eq "$(csync)" "0" "24a sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(grep -c '갈라졌다' "$T/cs.txt")" "1" "24a 갈라졌다고 알린다 — $(cat "$T/cs.txt")"
assert_eq "$(cb rules-branch --roadmap "$RM" --session "$SID" --branch chore/tm-up2)" "1" "24a rules-branch 는 만들지 않는다(1)"
assert_contains "$(cat "$T/cb.txt")" "│ +${KEEP}" "24a 그 차이에 남길 줄이 보인다"
assert_eq "$(cb rules-reset --roadmap "$RM" --session "$SID")" "0" "24a rules-reset rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$KEEP")" "0" "24a 남길 줄 rules-add rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(g show "$(stip):$RULES")" "$(printf '%s\n%s' "$(g show "origin/main:$RULES")" "$KEEP")" "24a 사본은 기본 브랜치의 글과 다시 더한 줄뿐이다"
assert_eq "$(g show "$(stip):$RULES" | grep -c -xF -- "$L1")" "0" "24a 올린 줄이 사본으로 되돌아오지 않는다"

note "# 24b — 승격 머지 뒤: 사본에만 있던 줄을 올렸으면 갈라지지 않고, rules-drop 뒤 sync 가 사본을 지운다"
assert_eq "$(cb rules-branch --roadmap "$RM" --session "$SID" --branch chore/tm-up2)" "0" "24b rules-branch rc 0 — $(cat "$T/cb.txt")"
g checkout -q chore/tm-up2 && promote "$KEEP" && g checkout -q main && g merge -q --no-edit chore/tm-up2 && push_main && ok "24b 승격 PR 을 머지했다(흉내)" || no "24b 머지 흉내 실패"
assert_eq "$(csync)" "0" "24b sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(grep -c '갈라졌다' "$T/cs.txt") $(on_tip "$RULES")" "0 있다" "24b 갈라졌다고 하지 않고 사본은 남아 있다 — $(cat "$T/cs.txt")"
assert_eq "$(cb rules-drop --roadmap "$RM" --session "$SID" --line "$KEEP")" "0" "24b rules-drop rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(csync)" "0" "24b 뺀 뒤 sync rc 0 — $(cat "$T/cs.txt")"
assert_eq "$(on_tip "$RULES") $(on_tip "$TM/rules-base.md")" "없다 없다" "24b 기본 브랜치와 같아진 사본을 지웠다"

note "# 24c — 보통 규칙 PR 머지 뒤: PR 이 열린 동안 고친 것이 있으면 갈라지고, rules-reset 뒤 그 고침만 다시 하면 기본 브랜치의 글에 얹힌다"
PR1="- [사본] 보통 규칙 PR 에 실은 줄 · 조건: 역할=worker · 출처: a · 확인: b"
PR2="- [사본] 보통 규칙 PR 에 실은 줄 · 조건: 역할=worker · 출처: a | c · 확인: b"
LATE="- [사본] 그 PR 이 열린 동안 더한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
rl() { local s="$1"; shift; cb "$s" --roadmap "$RM" --session "$SID" "$@"; }   # rl <명령> [인자…]
late() { printf '%s' "$(rl rules-drop --line "$PR1")" "$(rl rules-add --line "$PR2")" "$(rl rules-add --line "$LATE")"; }   # PR 에 실은 줄을 고치고 새 줄을 더한다
assert_eq "$(rl rules-add --line "$PR1")$(rl rules-branch --branch chore/tm-rules2)" "00" "24c 규칙 PR 의 브랜치를 만들었다 — $(cat "$T/cb.txt")"
assert_eq "$(late)" "000" "24c PR 이 열린 동안 고쳤다"
g merge -q --no-edit chore/tm-rules2 && push_main && ok "24c 규칙 PR 을 머지했다(흉내)" || no "24c 머지 흉내 실패"
assert_eq "$(csync) $(grep -c '갈라졌다' "$T/cs.txt")" "0 1" "24c sync 가 갈라졌다고 알린다 — $(cat "$T/cs.txt")"
assert_eq "$(rl rules-branch --branch chore/tm-rules3)" "1" "24c rules-branch 는 만들지 않는다(1)"
assert_contains "$(cat "$T/cb.txt")" "│ -${PR1}" "24c 그 차이에 고치기 전 줄이 보인다"
assert_contains "$(cat "$T/cb.txt")" "│ +${LATE}" "24c 그 차이에 나중에 더한 줄이 보인다"
assert_eq "$(rl rules-reset)$(late)" "0000" "24c 되돌린 뒤 나중 고침만 다시 했다 — $(cat "$T/cb.txt")"
assert_eq "$(g show "$(stip):$RULES")" "$(g show "origin/main:$RULES" | grep -vxF -- "$PR1"; printf '%s\n%s' "$PR2" "$LATE")" "24c 사본은 기본 브랜치의 글에 나중 고침만 얹은 것이다"
assert_eq "$(rl rules-reset) $(csync)" "0 0" "24c 다음 걸음을 위해 사본을 비웠다"
assert_eq "$(on_tip "$RULES")" "없다" "24c 사본이 없다"
BACK="- [사본] PR 에 실은 뒤 사본에서 도로 뺀 줄 · 조건: 역할=worker · 출처: a · 확인: b"
assert_eq "$(rl rules-add --line "$BACK")$(rl rules-branch --branch chore/tm-rules4)$(rl rules-drop --line "$BACK")$(csync) $(on_tip "$RULES")" "0000 없다" "24c 실은 고침을 모두 되돌린 사본은 머지 전에 sync 가 지운다 — $(cat "$T/cb.txt")"
g merge -q --no-edit chore/tm-rules4 && push_main && ok "24c 그 규칙 PR 을 머지했다(흉내)" || no "24c 둘째 머지 흉내 실패"
assert_eq "$(csync) $(grep -c '갈라졌다' "$T/cs.txt") $(g show "origin/main:$RULES" | grep -cxF -- "$BACK")" "0 0 1" "24c 갈라졌다는 알림 없이 그 줄이 기본 브랜치에 들어왔다"
assert_contains "$(g log -p --format= "$STATE" -- "$RULES")" "-${BACK}" "24c 되돌린 것이 상태 브랜치의 커밋 이력에 보인다"
assert_eq "$(rl rules-drop --line "$BACK") $(g show "$(stip):$RULES")" "0 $(g show "origin/main:$RULES" | grep -vxF -- "$BACK")" "24c 다시 빼면 사본은 그 줄만 없는 기본 브랜치의 글이다 — $(cat "$T/cb.txt")"
assert_eq "$(rl rules-reset) $(csync) $(on_tip "$RULES")" "0 0 없다" "24c 다음 걸음을 위해 사본을 다시 비웠다"

note "# 25 — 끝에서 끝 ④: state_branch 끔 — 묶음의 규칙 머리가 기본 브랜치 · 맞추는 명령이 R1 글 · add · pending · flush 가 기계 상태(AC14 · AC20)"
L3="- [사본] 끄기 전 셋째 줄 · 조건: 역할=worker · 출처: a · 확인: b"
assert_eq "$(cb rules-add --roadmap "$RM" --session "$SID" --line "$L3")" "0" "25 끄기 전 rules-add rc 0 — $(cat "$T/cb.txt")"
assert_eq "$(pend "결정 · 2026-11-21 · 켜진 동안 줄")" "0" "25 끄기 전 add 는 pending.md 로 rc 0 — $(cat "$T/led.txt")"
assert_eq "$(seen_pend | grep -c -F -x -- "- E1 · 지휘 기록 · 결정 · 2026-11-21 · 켜진 동안 줄")" "1" "25 pending.md 에 켜진 동안 줄(양성 대조)"
printf -- '---\nstate_branch: 끔\n---\n' > "$W/.devbrew.md" && g add -- .devbrew.md && g commit -qm "상태 브랜치 끔" && push_main
B2="$(g rev-parse origin/main)"
assert_eq "$(on_tip "$RULES")" "있다" "25 상태 브랜치에 규칙 사본이 있다(양성 대조 — 꺼짐만이 사본을 읽지 않는 까닭)"
g checkout -q feature/tm-e1
assert_eq "$(bundle --job E1 --stage implement --plan 1)" "0" "25 꺼진 뒤 묶음 rc 0 — $(cat "$T/b.err")"
assert_eq "$(grep -c "^규칙 (${B2}):\$" "$T/b.txt")" "1" "25 규칙 머리는 기본 브랜치 커밋 하나(AC14)"
assert_not_contains "$(cat "$T/b.txt")" "$L3" "25 사본의 줄을 싣지 않는다"
assert_not_contains "$(grep '^알림: ' "$T/b.txt")" "남의 고침" "25 꺼진 설정은 남의 고침을 재지 않는다 — 「재지 못했다」 로 닫혀 기본 브랜치를 읽은 것이 아니다(변이 5 의 이빨)"
assert_eq "$(sync_cmd | sed 's/^.* job sync //')" "--result ${E1}/results/implement-plan-1-1.md --role worker --bundle-at ${B2} --job-at $(g rev-parse feature/tm-e1)" "25 맞추는 명령이 R1 글 그대로(--rules-at 없음)"
g checkout -q main
assert_eq "$(pend "결정 · 2026-11-21 · 꺼진 뒤 줄")" "0" "25 꺼진 뒤 add rc 0 — $(cat "$T/led.txt")"
assert_eq "$(cat "$T/led.txt")" "적었다 — 쌓인 기록: E1 · 지휘 기록 · 결정 · 2026-11-21 · 꺼진 뒤 줄" "25 add 의 출력은 R1 글 그대로"
assert_eq "$(led pending --roadmap "$RM" --epic E1)" "0" "25 꺼진 뒤 pending rc 0"
assert_eq "$(cat "$T/led.txt")" "- 결정 · 2026-11-21 · 꺼진 뒤 줄" "25 pending 은 기계 상태의 줄만 R1 글로(pending.md 를 읽지 않는다)"
assert_eq "$(flush)" "0" "25 꺼진 뒤 flush rc 0 — $(cat "$T/led.txt")"
assert_eq "$(wc -l < "$T/led.txt" | tr -d ' ') $(sed "s| — .*/${INTENT} 의 결정 기록\$||" "$T/led.txt")" "1 쌓인 기록 1줄을 옮겼고 0줄은 이미 있어 건너뛰었다(커밋은 리더가)" "25 flush 의 출력은 R1 글 한 줄(알림 없음)"
assert_eq "$(decided "결정 · 2026-11-21 · 꺼진 뒤 줄"):$(decided "결정 · 2026-11-21 · 켜진 동안 줄")" "1:0" "25 flush 는 기계 상태의 줄만 옮겼다"
assert_eq "$(led pending --roadmap "$RM" --epic E1; cat "$T/led.txt")" "0
쌓인 기록 없음" "25 flush 뒤 기계 상태가 비었다(R1)"
assert_eq "$(seen_pend | grep -c -F -x -- "- E1 · 지휘 기록 · 결정 · 2026-11-21 · 켜진 동안 줄")" "1" "25 pending.md 는 그대로"
g checkout -q -- "$INTENT"

finish

#!/usr/bin/env bash
# start_bundle.py — 리더 묶음(AC21 · AC22 · AC31)과 과제 묶음(AC21 · AC24)의 끝에서 끝. 걸음마다 main 을 바꿨으면 되돌려 올리고 B 를 다시 읽는다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_start_bundle.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
SBP="$S/start_bundle.py"
team_repo && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }

lead() { (cd "$W" && python3 "$SBP" --roadmap "$RM" --role leader) > "$T/lead.txt" 2> "$T/lead.err"; echo $?; }
show() { g show "$B:$1"; }
publish() { g push -q origin main && g fetch -q origin; B="$(g rev-parse origin/main)"; }   # main 의 지금을 올리고 B 를 다시 읽는다

# 준비: 공통 문서를 올리고 팀 규칙 파일에 조건이 서로 다른 규칙 줄 셋을 더한다
{
  printf '# RULES\n'
  printf '%s\n' '- [하나] 역할 한정 · 조건: 역할=leader · 출처: a · 확인: b' \
    '- [둘] 단계 한정 · 조건: 단계=review · 출처: a · 확인: b' \
    '- [셋] 경로 한정 · 조건: 경로=nowhere/** · 출처: a · 확인: b'
} > "$W/$TM/RULES.md"
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" "$TM/RULES.md" && g commit -qm "공통 문서 · 규칙" && publish
claim && ok "지휘 표지를 쥐었다(사람 줄을 적으려면 있어야 한다)" || no "지휘 표지를 쥐지 못했다 — $(cat "$T/led.txt")"

assert_eq "$(lead)" "0" "리더: 종료 코드 0"
printf '기준 커밋: %s\n역할 문서 (%s):\n%s\n규칙 (%s):\n%s\n%s\n' "$B" "$B" "$(show "${RD}leader/CLAUDE.md")" "$B" \
  "$(show "$TM/RULES.md")" "$(show "${RD}HANDBOOK.md")" > "$T/lead.want"
cmp -s "$T/lead.txt" "$T/lead.want" && ok "리더: 기준 커밋 · 리더 역할 문서 · 규칙뿐이고 글은 기준 커밋의 것이다" || no "리더: 묶음이 기대와 다르다"
assert_eq "$(grep -c '^- \[' "$T/lead.txt")" "3" "AC22: 조건이 맞지 않는 줄도 전부 실린다"
cp "$T/lead.txt" "$T/lead.first"
printf '\n- 작업 폴더에서만 고친 줄\n' >> "$W/${RD}leader/CLAUDE.md"; printf 'x\n' >> "$W/$TM/RULES.md"; printf 'x\n' >> "$W/${RD}HANDBOOK.md"
lead > /dev/null; cmp -s "$T/lead.txt" "$T/lead.first" && ok "AC21: 작업 폴더의 사본을 고쳐도 출력이 같다" || no "AC21: 작업 폴더의 사본이 묶음에 샜다"
g checkout -q -- "$RD"

# ① 예산 — 알림 한 줄이 더해지고 종료 코드는 0 이다
OLDB="$B"
printf '%s\n' '---' 'rules_budget: 40' '---' > "$W/.devbrew.md"
g add -- .devbrew.md && g commit -qm "예산 40" && publish
assert_eq "$(lead)" "0" "예산: 넘어도 종료 코드 0"
assert_eq "$(sed -n 2p "$T/lead.txt" | cut -c1-4)" "알림: " "예산: 둘째 줄이 알림이다"
assert_contains "$(sed -n 2p "$T/lead.txt")" "예산 초과" "예산: 알림에 예산 초과"
assert_contains "$(sed -n 2p "$T/lead.txt")" "$TM/RULES.md" "예산: 알림에 팀 규칙 파일 경로"
sed "s/$OLDB/$B/g" "$T/lead.first" > "$T/lead.rebased"
sed 2d "$T/lead.txt" > "$T/lead.rest"
cmp -s "$T/lead.rest" "$T/lead.rebased" && ok "예산: 알림 한 줄을 뺀 나머지는 같다(기준 커밋 글자만 새것)" || no "예산: 알림 밖이 달라졌다"
g revert --no-edit HEAD >/dev/null && publish
assert_eq "$(lead)" "0" "예산: 되돌린 뒤 0"
assert_eq "$(grep -c '^알림: ' "$T/lead.txt")" "0" "예산: 되돌린 뒤 알림 없음"

# ② 팀 규칙 파일이 main 에 없다 — 멈추지 않고 알림
g rm -q -- "$TM/RULES.md" && g commit -qm "규칙 파일 삭제" && publish
assert_eq "$(lead)" "0" "규칙 없음: 종료 코드 0"
assert_contains "$(grep '^알림: ' "$T/lead.txt")" "$TM/RULES.md 가 기준 커밋에 없다" "규칙 없음: 알림에 경로와 사유"
g revert --no-edit HEAD >/dev/null && publish

# ③ 리더 역할 문서가 main 에 없다 — 멈춘다
g rm -q -- "${RD}leader/CLAUDE.md" && g commit -qm "역할 문서 삭제" && publish
assert_eq "$(lead)" "1" "역할 문서 없음: 종료 코드 1"
assert_eq "$(wc -c < "$T/lead.txt" | tr -d ' ')" "0" "역할 문서 없음: 표준 출력이 비었다"
assert_contains "$(cat "$T/lead.err")" "${RD}leader/CLAUDE.md" "역할 문서 없음: 표준 오류에 경로"
g revert --no-edit HEAD >/dev/null && publish

# ④ 기본 브랜치를 모른다
g remote set-head origin -d
assert_eq "$(lead)" "3" "기본 브랜치 모름: 검사 불가 3"
assert_eq "$(wc -c < "$T/lead.txt" | tr -d ' ')" "0" "기본 브랜치 모름: 표준 출력이 비었다"
assert_contains "$(cat "$T/lead.err")" "origin/HEAD 가 없다" "기본 브랜치 모름: 사유는 기본 브랜치를 모른다는 것(뒤의 다른 지킴이 낸 3 이 아니다)"
g remote set-head origin main
assert_eq "$(lead)" "0" "기본 브랜치 되돌림: 0"

# ⑤ 끝 줄바꿈 없는 역할 문서
printf '%s' '- 끝 줄바꿈 없는 마지막 줄' > "$W/${RD}leader/CLAUDE.md"
g add -- "${RD}leader/CLAUDE.md" && g commit -qm "끝 줄바꿈 없는 역할 문서" && publish
assert_eq "$(lead)" "0" "끝 줄바꿈: 종료 코드 0"
assert_eq "$(grep -A1 -F -- '- 끝 줄바꿈 없는 마지막 줄' "$T/lead.txt" | sed -n 2p | cut -c1-4)" "규칙 (" "끝 줄바꿈: 다음 줄이 규칙 머리다"
g revert --no-edit HEAD >/dev/null && publish

# ⑥ 사용법
run() { (cd "$W" && python3 "$SBP" "$@") > "$T/out.txt" 2> "$T/err.txt"; echo $?; }
assert_eq "$(run --roadmap "$RM" --role worker)" "2" "사용법: --role worker 만 주면 2"
assert_eq "$(run --roadmap "$RM" --role boss)" "2" "사용법: 없는 역할은 2"
assert_eq "$(run --roadmap "/$RM" --role leader)" "2" "사용법: 절대 경로 --roadmap 은 2"
assert_eq "$(wc -c < "$T/out.txt" | tr -d ' ')" "0" "사용법: 표준 출력이 비었다"

# ⑧ 로컬 main 의 올리지 않은 커밋은 묶음에 없다
echo "로컬만의 규칙 고침 LOCALMARK" >> "$W/$TM/RULES.md"
g add -- "$TM/RULES.md" && g commit -qm "올리지 않은 고침"
assert_eq "$(lead)" "0" "로컬 앞섬: 종료 코드 0"
assert_eq "$(sed -n 1p "$T/lead.txt")" "기준 커밋: $B" "로컬 앞섬: 첫 줄은 origin/main 의 커밋"
assert_eq "$(grep -c LOCALMARK "$T/lead.txt")" "0" "로컬 앞섬: 묶음에 그 고침이 없다"
g revert --no-edit HEAD >/dev/null

# ⑦ AC31 — 팀 규칙 파일만 leader_ref 의 커밋에서 읽는다
g checkout -q -b leader-state "$B"
printf 'LSMARK\n' >> "$W/$TM/RULES.md"; printf 'LSMARK\n' >> "$W/${RD}HANDBOOK.md"; printf 'LSMARK\n' >> "$W/${RD}leader/CLAUDE.md"
g add -- "$TM/RULES.md" "${RD}HANDBOOK.md" "${RD}leader/CLAUDE.md" && g commit -qm "leader-state"
LS="$(g rev-parse leader-state)"
g checkout -q main
assert_eq "$(lead)" "0" "ref 함수: 바꾸지 않고 부른다"
assert_eq "$(grep -c LSMARK "$T/lead.txt")" "0" "ref 함수: 바꾸지 않은 묶음에는 leader-state 의 글이 없다"
PRC=0
(cd "$W" && python3 - "$S" "$RM" > "$T/patched.txt" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import team_layout
team_layout.leader_ref = lambda ref, tip=None: "refs/heads/leader-state"
import start_bundle
sys.exit(start_bundle.main(["--roadmap", sys.argv[2], "--role", "leader"]))
PY
) || PRC=$?
assert_eq "$PRC" "0" "ref 함수: 바꾼 부름 종료 코드 0"
assert_eq "$(grep -F "규칙 (" "$T/patched.txt")" "규칙 (${B} · 팀 규칙은 ${LS}):" "U18: 두 커밋이 다르면 머리 줄에 둘 다"
g show "$LS:$TM/RULES.md" > "$T/ls.rules"
printf '기준 커밋: %s\n역할 문서 (%s):\n%s\n규칙 (%s · 팀 규칙은 %s):\n%s\n%s\n' "$B" "$B" "$(show "${RD}leader/CLAUDE.md")" "$B" "$LS" \
  "$(cat "$T/ls.rules")" "$(show "${RD}HANDBOOK.md")" > "$T/patched.want"
cmp -s "$T/patched.txt" "$T/patched.want" && ok "AC31: 팀 규칙은 leader-state 의 글, 공통 규칙 · 역할 문서는 기준 커밋의 글" || no "AC31: 읽은 커밋이 기대와 다르다"
assert_eq "$(grep -c LSMARK "$T/patched.txt")" "1" "AC31: leader-state 의 글은 팀 규칙 파일의 한 줄뿐"
# I2 — start_bundle 을 먼저 import 한 뒤에 바꿔 끼워도 그 값이 닿는다(부를 때마다 모듈에서 찾는다)
PRC=0
(cd "$W" && python3 - "$S" "$RM" > "$T/patched2.txt" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import start_bundle
import team_layout
team_layout.leader_ref = lambda ref, tip=None: "refs/heads/leader-state"
sys.exit(start_bundle.main(["--roadmap", sys.argv[2], "--role", "leader"]))
PY
) || PRC=$?
assert_eq "$PRC" "0" "I2: import 뒤에 바꾼 부름 종료 코드 0"
cmp -s "$T/patched2.txt" "$T/patched.want" && ok "I2: import 뒤에 바꿔 끼워도 팀 규칙은 leader-state 의 글" || no "I2: import 뒤에 바꾼 ref 함수가 묶음에 닿지 않았다"

# ── 과제 묶음(AC21 · AC24) ── main 을 바꾼 걸음은 되돌려 올리고, 과제 브랜치는 jpush 로 올려 J 를 다시 읽는다
publish   # ⑧ 의 고침과 되돌림(합치면 바뀐 것 없음)을 올려 로컬 main 과 origin/main 을 맞춘다
job() { (cd "$W" && python3 "$SBP" --roadmap "$RM" "$@") > "$T/job.txt" 2> "$T/job.err"; echo $?; }
line() { sed -n "${1}p" "$T/job.txt"; }
jpush() { g push -q origin feature/tm-e1 && g fetch -q origin; J="$(g rev-parse feature/tm-e1)"; }
doc_lines() { g show "$B:${RD}$1/CLAUDE.md" | wc -l | tr -d ' '; }
E1="$TM/jobs/E1"
g checkout -q -b feature/tm-e1 main
put "$E1/design.md" "E1 설계 한 줄"
put "$E1/plan-1.md" "E1 계획 한 줄"
g commit -qm "E1 설계 · 계획" && jpush
approved "spec 승인" E1 - - 2026-11-20 && approved "계획 검토" E1 1 - 2026-11-21 && jpush   # 관문 — 승인 줄이 있어야 plan · implement · review 묶음이 나간다
g checkout -q main

assert_eq "$(job --job E1 --stage implement --plan 1)" "0" "과제: implement 묶음"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 ${J}" "과제: 첫 줄의 두 커밋"
assert_eq "$(line 2)" "과제: ${E1}/INTENT.md" "과제: INTENT.md 경로"
assert_eq "$(line 3)" "원자료: ${B}:${TM}/intent/original.md 2–4행" "과제: 원자료는 커밋 · 경로 · 줄 범위"
assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md" "과제: 읽을 것"
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-1.md" "과제: 쓸 것은 시도 1"
assert_eq "$(line 6)" "맞추는 명령: python3 ${S}/roadmap_write.py job sync --result ${E1}/results/implement-plan-1-1.md --role worker --bundle-at ${B} --job-at ${J}" "과제: 맞추는 명령(U8)"
assert_eq "$(line 7)" "쓸 때: 결과 파일의 글 줄은 기계 줄 머리로 시작하지 않는다(들여 쓴 목록의 수용 기준 줄도 기계 줄로 읽힌다) · 글은 「끝」 줄 앞에 쓴다 · \`본 실패:\` · \`미리 받은 답:\` 은 줄 맨 앞에서 시작하고, 없으면 쓰지 않는다" "c7a: 쓸 것 아래 기계 줄 머리 줄"
TF="$ROOT/plugins/spec-distill/references/team-files.md"
assert_eq "$(line 8)" "막히면: 막힘 파일 ${E1}/results/BLOCKED.md 을 형식 정본(${TF} 의 \`## §5 결과 파일\` 안 「막힘 파일」 문단)의 꼴로 쓰고 과제 브랜치에 커밋 · push 한다" "c7b: 쓸 것 아래 막힘 파일 줄"
BF="$(line 8 | sed -n 's/.*형식 정본(\(.*\) 의 `## §5 결과 파일`.*/\1/p')"
[ -f "$BF" ] && ok "c7b: 줄에 적힌 정본 경로가 실제 파일이다" || no "c7b: 줄에 적힌 정본 경로가 실제 파일이 아니다 — 「${BF}」"
assert_eq "$(awk '/^## §5 결과 파일$/{f=1;next} /^## /{f=0} f' "$BF" 2>/dev/null | grep -c '^\*\*막힘 파일\.\*\*')" "1" "c7b: 그 파일의 「## §5 결과 파일」 안에 막힘 파일 문단이 있다"
assert_eq "$(awk '/^## §5 결과 파일$/{f=1;next} /^## /{f=0} f' "$BF" 2>/dev/null | grep -c '^ *type: job-blocked$')" "1" "c7b: 같은 절 안에 막힘 파일의 꼴(머리의 \`type: job-blocked\` 줄)이 있다"
assert_eq "$(line 9)" "역할 문서 (${B}):" "과제: implement 의 기본 역할은 worker"
assert_eq "$(sed -n '10,$p' "$T/job.txt" | head -n "$(g show "$B:${RD}worker/CLAUDE.md" | wc -l | tr -d ' ')")" "$(g show "$B:${RD}worker/CLAUDE.md")" "과제: 역할 문서의 글"
assert_eq "$(grep -c "^규칙 (${B}):$" "$T/job.txt")" "1" "과제: 규칙 머리"
assert_eq "$(grep -c 'sources.md' "$T/job.txt")" "0" "AC21: design 밖의 단계에는 번호 파일이 없다"
assert_eq "$(grep -c '^쓸 자리: ' "$T/job.txt")" "0" "과제: implement 에는 쓸 자리 줄이 없다"
cp "$T/job.txt" "$T/job.first"; (cd "$W/docs" && python3 "$SBP" --roadmap "$RM" --job E1 --stage implement --plan 1) > "$T/job.second"
cmp -s "$T/job.first" "$T/job.second" && ok "AC24: 두 번 실행의 바이트가 같다(선 폴더가 달라도)" || no "AC24: 두 번 실행이 다르다"

# plan — 쓸 자리 문장
assert_eq "$(job --job E1 --stage plan --plan 1)" "0" "과제: plan 묶음"
assert_eq "$(grep -c -e '^쓸 때: ' -e '^막히면: ' "$T/job.txt")" "0" "c7: plan 묶음에는 두 줄이 없다"
assert_eq "$(line 3)" "원자료: ${B}:${TM}/intent/original.md 2–4행" "과제: plan 의 원자료에 범위가 있다"
assert_eq "$(line 5)" "쓸 것: ${E1}/results/plan-plan-1-1.md" "과제: plan 의 쓸 것"
assert_eq "$(line 6)" "맞추는 명령: python3 ${S}/roadmap_write.py job sync --result ${E1}/results/plan-plan-1-1.md --role worker --bundle-at ${B} --job-at ${J}" "과제: plan 의 기본 역할은 worker"
assert_eq "$(line 7)" "쓸 자리: 계획은 기본 자리 대신 ${E1}/plan-1.md 에 쓴다." "과제: plan 의 쓸 자리"
assert_eq "$(line 8)" "역할 문서 (${B}):" "과제: plan 의 역할 문서 머리"
assert_eq "$(sed -n '9,$p' "$T/job.txt" | head -n "$(doc_lines worker)")" "$(g show "$B:${RD}worker/CLAUDE.md")" "과제: plan 의 역할 문서는 worker 의 것"
# 하신 말 파일 — 과제 브랜치 끝에 있을 때만 plan · implement · review 의 읽을 것에 싣는다(이 파일의 읽을 것 등호 단언들이 없을 때의 짝)
g checkout -q feature/tm-e1 && put "$E1/said.md" "# E1 의 사용자 말" && put "$E1/said-table.md" "# E1 의 쓴 자리 표"   # 작업 폴더 · 인덱스에만 있다
assert_eq "$(job --job E1 --stage plan --plan 1)" "0" "하신 말: 커밋되지 않은 파일이 있는 plan 묶음"
assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md" "하신 말: 커밋되지 않은 파일은 싣지 않는다"
g commit -qm "E1 하신 말" && jpush
for st in plan implement review; do
  assert_eq "$(job --job E1 --stage "$st" --plan 1)" "0" "하신 말: ${st} 묶음이 나간다"
  assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/said.md · ${E1}/plan-1.md" "하신 말: ${st} 묶음은 설계 뒤 · 계획 앞에 싣는다"
done
assert_eq "$(job --job E1 --stage design)" "0" "하신 말: design 묶음이 나간다"
assert_eq "$(grep '^읽을 것: ' "$T/job.txt")" "읽을 것: ${B}:${E1}/sources.md · ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md" "하신 말: design 묶음에는 싣지 않는다"
g revert --no-edit HEAD > /dev/null && jpush && g checkout -q main || no "하신 말: 되돌리지 못했다"
# 둘째 브랜치도 설계 파일이 있어야 spec 승인 줄을 대조한다 — 첫 브랜치의 끝에서 갈라 계획 2 를 더해 올린다
g checkout -q -b feature/tm-e1b feature/tm-e1 && put "$E1/plan-2.md" "E1 계획 둘" && g commit -qm "E1 계획 2" && g push -q origin feature/tm-e1b && g fetch -q origin
E1B="$(g rev-parse feature/tm-e1b)"; g checkout -q main
assert_eq "$(job --job E1 --stage plan --plan 2)" "0" "과제: 계획 2 의 plan 묶음(I12 — 블록 브랜치의 둘째)"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 ${E1B}" "과제: 계획 2 는 둘째 브랜치를 본다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E1}/results/plan-plan-2-1.md" "과제: 계획 2 의 쓸 것"
assert_eq "$(grep '^쓸 자리: ' "$T/job.txt")" "쓸 자리: 계획은 기본 자리 대신 ${E1}/plan-2.md 에 쓴다." "과제: 쓸 자리 문장의 번호는 --plan"

# design — 과제 브랜치가 아직 없다(U4) · 원자료 전체 · 번호 파일(I5)
E3="$TM/jobs/E3"
assert_eq "$(job --job E3 --stage design)" "0" "과제: 브랜치 없는 design 묶음(U4)"
assert_eq "$(grep -c -e '^쓸 때: ' -e '^막히면: ' "$T/job.txt")" "0" "c7: design 묶음에는 두 줄이 없다"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 ${B}" "과제: 브랜치가 없으면 둘째 커밋은 기준 커밋"
assert_eq "$(line 2)" "알림: 과제 브랜치 feature/tm-e3 가 아직 없다 — 과제 폴더를 기준 커밋에서 읽었다" "과제: 브랜치 없음 알림"
assert_eq "$(line 3)" "과제: ${E3}/INTENT.md" "과제: E3 의 INTENT.md"
assert_eq "$(line 4)" "원자료: ${B}:${TM}/intent/original.md" "과제: design 의 원자료는 범위 없이 전체"
assert_eq "$(line 5)" "읽을 것: ${B}:${E3}/sources.md · ${E3}/INTENT.md" "AC21: design 은 번호 파일을 기준 커밋으로 맨 앞에"
assert_eq "$(line 6)" "쓸 것: ${E3}/results/design-1.md" "과제: design 의 쓸 것"
assert_eq "$(line 7)" "맞추는 명령: python3 ${S}/roadmap_write.py job sync --result ${E3}/results/design-1.md --role leader --bundle-at ${B} --job-at ${B}" "과제: design 의 맞추는 명령"
assert_eq "$(line 8)" "쓸 자리: 설계문서는 기본 자리 대신 ${E3}/design.md 에 쓴다." "과제: design 의 쓸 자리"
assert_eq "$(line 9)" "역할 문서 (${B}):" "과제: design 의 역할 문서 머리"
assert_eq "$(job --job E3 --stage design --role leader)" "0" "AC15: design 과제 묶음은 --role leader 를 받는다"
LONLY="$(show "${RD}leader/CLAUDE.md" | grep -m1 '설계 걸음')"   # leader 틀에만 있는 줄 — 첫 줄은 worker 틀과 같아 가르지 못한다
if [ -n "$LONLY" ]; then assert_contains "$(cat "$T/job.txt")" "$LONLY" "AC15: design 묶음의 역할 문서는 leader 것이다"
else no "AC15: design 묶음의 역할 문서는 leader 것이다 — 기준 커밋의 leader 문서에 「설계 걸음」 줄이 없어 견줄 글이 비었다"; fi
assert_eq "$(show "${RD}worker/CLAUDE.md" | grep -c -F -x -- "$LONLY")" "0" "AC15: 그 줄은 worker 틀에 없다(양성 대조)"
assert_eq "$(job --job E3 --stage design --role worker)" "0" "AC15: design 에 다른 역할을 주면 그 역할이다"
assert_contains "$(grep '^맞추는 명령: ' "$T/job.txt")" "--role worker " "AC15: 준 역할이 맞추는 명령에 실린다"
WONLY="$(show "${RD}worker/CLAUDE.md" | grep -m1 '계획 걸음')"   # worker 틀에만 있는 줄 — 첫 줄은 leader 틀과 같아 가르지 못한다
if [ -n "$WONLY" ]; then assert_contains "$(cat "$T/job.txt")" "$WONLY" "AC15: 준 역할의 역할 문서가 실린다"
else no "AC15: 준 역할의 역할 문서가 실린다 — 기준 커밋의 worker 문서에 「계획 걸음」 줄이 없어 견줄 글이 비었다"; fi
assert_not_contains "$(cat "$T/job.txt")" "$(show "${RD}leader/CLAUDE.md" | grep -m1 '설계 걸음')" "AC15: 기본 역할(leader)의 줄은 없다"
# b11 — 도는 중인 시도의 역할이 다르면 다음 시도 번호다(역할을 고를 수 있는 단계는 design 뿐이다)
g checkout -q -b feature/tm-e3 main && [ "$(sync E3 design-1.md --role leader --bundle-at "$B" --job-at "$B")" = "0" ] \
  && g add -- "$E3/results" && g commit -qm "E3 설계 결과 파일(도는 중)" && push_br feature/tm-e3 && g checkout -q main && ok "b11: 준비 — 도는 중인 leader 시도" || no "b11: 준비 — $(cat "$T/out.txt")"
assert_eq "$(job --job E3 --stage design)" "0" "b11: 같은 역할(기본 leader)로 다시 청한다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E3}/results/design-1.md" "b11: 같은 역할이면 그 시도를 잇는다(양성 대조)"
assert_eq "$(job --job E3 --stage design --role worker)" "0" "b11: 다른 역할로 청한다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E3}/results/design-2.md" "b11: 도는 중인 시도의 역할이 다르면 다음 시도 번호다"
g push -q origin --delete feature/tm-e3 && g branch -q -D feature/tm-e3 && g fetch -q -p origin || no "b11: 정리 — E3 브랜치를 걷지 못했다"
for gone in designer writer; do
  assert_eq "$(job --job E1 --stage implement --plan 1 --role "$gone")" "2" "AC38: 걷은 역할 --role ${gone} 은 사용법 2"
done
assert_eq "$(job --job E1 --stage plan --plan 1 --role leader)" "2" "AC15: plan 과제 묶음에 --role leader 는 2"
assert_eq "$(job --job E1 --stage implement --plan 1 --role leader)" "2" "AC15: implement 과제 묶음에 --role leader 는 2"

# review — 역할 문서가 없고 검수 결과 파일의 쓸 것 · 맞추는 명령(c2d)과 규칙 · 검수 기준이 끝에 온다
assert_eq "$(job --job E1 --stage review --plan 1)" "0" "과제: review 묶음"
assert_eq "$(grep -c '^역할 문서 (' "$T/job.txt")" "0" "과제: review 에는 역할 문서가 없다"
assert_eq "$(grep -c "^쓸 것: ${E1}/results/review-plan-1-1.md\$" "$T/job.txt")" "1" "c2d: 검수 묶음이 검수 결과 파일의 쓸 것을 낸다"
assert_eq "$(grep -c "^맞추는 명령: .* job sync --result ${E1}/results/review-plan-1-1.md --role leader " "$T/job.txt")" "1" "c2d: 검수 묶음의 맞추는 명령은 그 파일과 leader 역할이다"
assert_eq "$(grep -c "^규칙 (${B}):$" "$T/job.txt")" "1" "과제: review 에도 규칙"
assert_eq "$(tail -n 1 "$T/job.txt")" "검수 기준: 없음 — REVIEW.md 가 없다" "과제: 검수 기준 파일이 없으면 한 줄"
printf '%s\n' '- 반려 하나' '- 반려 둘' > "$W/REVIEW.md"
g add -- REVIEW.md && g commit -qm "검수 기준" && publish
assert_eq "$(job --job E1 --stage review --plan 1)" "0" "과제: 검수 기준이 있는 review 묶음"
assert_eq "$(tail -n 3 "$T/job.txt")" "$(printf '검수 기준 (%s):\n- 반려 하나\n- 반려 둘' "$B")" "과제: 검수 기준의 글이 끝에 온다"
g revert --no-edit HEAD >/dev/null && publish

# E2 — 산출물 칸이 있는 블록(설계 없는 흐름, U1)
g checkout -q -b feature/tm-e2 main && approved "흐름 승인" E2 - - 2026-11-22 && g push -q origin feature/tm-e2 && g fetch -q origin && g checkout -q main
assert_eq "$(job --job E2 --stage implement)" "0" "과제: 설계 없는 흐름의 implement"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 $(g rev-parse feature/tm-e2)" "과제: E2 의 둘째 커밋은 그 브랜치 끝"
assert_eq "$(line 3)" "원자료: ${B}:${TM}/intent/original.md 5–7행" "과제: 설계 없는 흐름의 블록도 원자료 범위가 있다"
assert_eq "$(line 5)" "쓸 것: ${TM}/jobs/E2/results/implement-1.md" "과제: 설계 없는 흐름은 번호 없는 이름(U1)"
assert_eq "$(job --job E2 --stage implement --plan 1)" "2" "사용법: 설계 없는 흐름의 implement 에 --plan"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "사용법: 설계 없는 흐름의 --plan — 표준 출력이 비었다"
assert_contains "$(cat "$T/job.err")" "설계 없는 흐름의 결과 파일에는 계획 번호가 붙지 않는다" "사용법: 설계 없는 흐름의 --plan 사유"
assert_eq "$(job --job E2 --stage plan --plan 2)" "1" "과제: 설계 없는 흐름의 plan 도 블록 브랜치의 그 번째를 쓴다(브랜치 하나)"
assert_eq "$(job --job E2 --stage plan --plan 1)" "0" "과제: 설계 없는 흐름의 plan 은 --plan 을 받는다"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${TM}/jobs/E2/results/plan-1.md" "과제: 설계 없는 흐름의 plan 결과 이름에는 번호가 없다"
assert_eq "$(grep '^쓸 자리: ' "$T/job.txt")" "쓸 자리: 계획은 기본 자리 대신 ${TM}/jobs/E2/plan-1.md 에 쓴다." "과제: 쓸 자리 문장의 번호는 --plan"

# 단순 작업(I8 · U5)
g checkout -q -b chore/tm-fix main
printf '오타를 고친다\n' | (cd "$W" && python3 "$RW" job new --roadmap "$RM" --name fix-typo --branch chore/tm-fix --paths docs/tv/ --goal "오타 고치기") > "$T/out.txt" 2>&1
g add -- "$TM/jobs/fix-typo" && g commit -qm "단순 작업"
approved "흐름 승인" fix-typo - - 2026-11-23 && g push -q origin chore/tm-fix && g fetch -q origin
FIX="$(g rev-parse chore/tm-fix)"
g checkout -q main
assert_eq "$(job --job fix-typo --stage implement)" "0" "과제: 단순 작업 묶음"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 ${FIX}" "과제: 단순 작업의 둘째 커밋은 머리 branch 의 끝"
assert_eq "$(line 2)" "과제: ${TM}/jobs/fix-typo/INTENT.md" "과제: 단순 작업의 INTENT.md"
assert_eq "$(grep -c '^원자료:' "$T/job.txt")" "0" "과제: 단순 작업에는 원자료 줄이 없다(U5)"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${TM}/jobs/fix-typo/results/implement-1.md" "과제: 단순 작업의 쓸 것"
assert_eq "$(job --job no-such --stage implement)" "1" "과제: 블록도 로드맵 밖 과제도 아닌 이름은 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 없는 과제 — 표준 출력이 비었다"

# 쓸 것: — 시도 번호(U2 · U3 · C6)
attempt() { g checkout -q feature/tm-e1 && "$@" && g add -- "$E1/results" && g commit -qm "결과 파일" && jpush; g checkout -q main; }
head_of() {  # head_of <attempt> <bundle_at> — implement · 계획 1 결과 파일의 머리 글(끝 줄 없음)
  printf -- '---\ntype: job-result\nstage: implement\nplan: 1\nattempt: %s\nrole: worker\nhead: %s\nbundle_at: %s\njob_at: %s\n---\n\n' "$1" "$J" "$2" "$J"
}
attempt sync E1 implement-plan-1-1.md --role worker --bundle-at "$B" --job-at "$J" > "$T/rc.txt"; assert_eq "$(cat "$T/rc.txt")" "0" "준비: 시도 1 의 머리를 만든다(job sync 0)"
assert_eq "$(job --job E1 --stage implement --plan 1)" "0" "쓸 것: 끝 줄 없는 시도"
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-1.md" "쓸 것: 끝 줄 없는 가장 새 시도는 잇는다(U2)"
assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md" "쓸 것: 잇는 시도 1 에는 앞 시도가 없다"
attempt sync E1 implement-plan-1-1.md --end "$J" > "$T/rc.txt"; assert_eq "$(cat "$T/rc.txt")" "0" "준비: 시도 1 에 끝 줄(job sync 0)"
assert_eq "$(job --job E1 --stage implement --plan 1)" "0" "쓸 것: 끝난 시도"
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-2.md" "쓸 것: 끝 줄이 있으면 다음 번호"
assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md · ${E1}/results/implement-plan-1-1.md" "쓸 것: 앞 시도가 읽을 것 끝에(U3)"
attempt sync E1 review-plan-1-1.md --role leader --bundle-at "$B" --job-at "$J" > "$T/rc.txt"; assert_eq "$(cat "$T/rc.txt")" "0" "준비: 검수 결과 파일(job sync 0)"
assert_eq "$(job --job E1 --stage review --plan 1)" "0" "c2d: 도는 중인 검수 시도가 있는 review 묶음"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E1}/results/review-plan-1-1.md" "c2d: 도는 중인 검수 시도를 잇는다"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 4)" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md · ${E1}/results/implement-plan-1-1.md · ${E1}/results/review-plan-1-1.md" "쓸 것: 가장 새 검수 결과도 읽을 것 끝에(U3)"
attempt sync E1 review-plan-1-1.md --end "$J" > "$T/rc.txt"; assert_eq "$(cat "$T/rc.txt")" "0" "준비: 검수 시도 1 에 끝 줄(job sync 0)"
attempt sync E1 review-plan-1-2.md --role leader --bundle-at "$B" --job-at "$J" > "$T/rc.txt"; assert_eq "$(cat "$T/rc.txt")" "0" "준비: 도는 중인 검수 시도 2(job sync 0)"
assert_eq "$(job --job E1 --stage review --plan 1)" "0" "c2d: 도는 중인 검수 시도 2 가 있는 review 묶음"
assert_eq "$(grep '^쓸 것: ' "$T/job.txt")" "쓸 것: ${E1}/results/review-plan-1-2.md" "c2d: 도는 중인 검수 시도 2 를 잇는다"
assert_eq "$(grep '^읽을 것: ' "$T/job.txt")" "읽을 것: ${E1}/INTENT.md · ${E1}/design.md · ${E1}/plan-1.md · ${E1}/results/review-plan-1-2.md" "c2d: 검수 묶음의 읽을 것은 가장 새 검수 결과 하나뿐이다(앞 검수 시도를 더하지 않는다)"
attempt put "$E1/results/plan-plan-1-1.md" "x"
attempt put "$E1/results/implement-plan-2-4.md" "x"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-2.md" "쓸 것: 다른 단계 · 다른 계획의 파일은 시도 번호를 바꾸지 않는다"
attempt put "$E1/results/implement-plan-1-2.md" "$(head_of 2 "$B")"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-2.md" "쓸 것: 머리가 온전하고 끝 줄 없는 시도 2 는 잇는다(양성 대조)"
assert_contains "$(line 4)" "plan-1.md · ${E1}/results/implement-plan-1-1.md · " "쓸 것: 시도 2 를 이으면 앞 시도는 시도 1"
attempt put "$E1/results/implement-plan-1-2.md" "$(head_of 2 "$B"; printf '본 실패:\n미리 받은 답: 자리만\n')"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-2.md" "AC44: 꼴이 틀린 본 실패 · 미리 받은 답 줄이 있는 끝나지 않은 시도는 잇는다"
attempt put "$E1/results/implement-plan-1-2.md" "$(head_of 2 nothere)"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-3.md" "쓸 것: bundle_at 이 커밋 꼴이 아닌 시도는 읽지 못함 — 다음 번호(C6)"
attempt put "$E1/results/implement-plan-1-2.md" "$(printf -- '---\ntype: job-result\nstage: implement')"
job --job E1 --stage implement --plan 1 > /dev/null
assert_eq "$(line 5)" "쓸 것: ${E1}/results/implement-plan-1-3.md" "쓸 것: 머리가 깨진 시도 다음 번호"

# 사용법:
usage() { assert_eq "$(job "$@")" "2" "사용법: $*"; assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "사용법: $* — 표준 출력이 비었다"; }
usage --job E1
usage --stage implement
usage --job E1 --stage implement --role leader
usage --job E1 --stage design --plan 1
usage --job E1 --stage implement
usage --job E1 --stage review --plan 1 --role worker
usage --job ../x --stage design
usage --job worker --stage design
usage --role leader --plan 1
assert_eq "$(run --roadmap "/${RM}" --role leader)" "2" "사용법: 절대 경로 --roadmap(리더)"
assert_eq "$(run --roadmap "/${RM}" --job E1 --stage design)" "2" "사용법: 절대 경로 --roadmap(과제)"
assert_eq "$(wc -c < "$T/out.txt" | tr -d ' ')" "0" "사용법: 절대 경로 --roadmap — 표준 출력이 비었다"
assert_eq "$(job --job E1 --stage implement --plan 3)" "1" "과제: 블록 브랜치 칸에 그 계획 번째가 없으면 1"
assert_contains "$(cat "$T/job.err")" "블록 E1 의 브랜치 칸에 3 번째 브랜치가 없다(브랜치 2개) — 계획 3 의 브랜치를 기본 브랜치의 로드맵 블록 \`브랜치:\` 칸에 먼저 올린 뒤 다시 부른다" "b10: 멈춤 문구가 할 일을 말한다"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 그 계획의 브랜치 없음 — 표준 출력이 비었다"

# 과제 브랜치의 INTENT.md 머리 job 이 인자와 다르다 — 거절(1), 되돌려 올려 뒤 걸음에 흘리지 않는다
g checkout -q feature/tm-e1
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); assert "\njob: E1\n" in s; open(p, "w", encoding="utf-8", newline="").write(s.replace("\njob: E1\n", "\njob: E9\n", 1))' "$W/$E1/INTENT.md"
g add -- "$E1/INTENT.md" && g commit -qm "머리 job 을 바꿈" && jpush
g checkout -q main
assert_eq "$(job --job E1 --stage implement --plan 1)" "1" "과제: 브랜치 INTENT.md 머리의 job 이 다른 이름이면 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 머리 job 이 다름 — 표준 출력이 비었다"
g checkout -q feature/tm-e1 && g revert --no-edit HEAD >/dev/null && jpush
g checkout -q main
assert_eq "$(job --job E1 --stage implement --plan 1)" "0" "과제: 머리 job 을 되돌리면 다시 0(양성 대조)"

# INTENT.md 머리말이 닫히지 않았다 — 로드맵 블록의 과제는 1(멈춤)이다(K22. 로드맵 밖 과제는 위 「깨진 머리」 가 3 으로 잰다 — 짝)
g checkout -q feature/tm-e1 && put "$E1/INTENT.md" "$(printf -- '---\ntype: job\nkind: epic')" && g commit -qm "머리말을 닫지 않음" && jpush
g checkout -q main
assert_eq "$(job --job E1 --stage design)" "1" "과제: 로드맵 블록 과제의 INTENT.md 머리말이 닫히지 않았으면 1(멈춤)"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 닫히지 않은 머리 — 표준 출력이 비었다"
assert_contains "$(cat "$T/job.err")" "멈춤 — " "과제: 닫히지 않은 머리 — 멈춤 머리"
assert_contains "$(cat "$T/job.err")" "머리를 읽지 못했다" "과제: 닫히지 않은 머리 — 사유"
g checkout -q feature/tm-e1 && g revert --no-edit HEAD >/dev/null && jpush
g checkout -q main
assert_eq "$(job --job E1 --stage design)" "0" "과제: 머리말을 되돌리면 다시 0(양성 대조)"

# 로컬이 앞선 과제 브랜치 · 갈라진 과제 브랜치
g checkout -q feature/tm-e1 && put "$E1/local.md" "올리지 않은 고침" && g commit -qm "올리지 않음"
LOCAL="$(g rev-parse feature/tm-e1)"
g checkout -q main
assert_eq "$(job --job E1 --stage implement --plan 1)" "0" "과제: 로컬이 앞선 과제 브랜치"
assert_eq "$(line 1)" "기준 커밋: ${B} · 과제 브랜치 ${LOCAL}" "과제: 로컬이 앞서면 둘째 커밋은 로컬 끝"
assert_eq "$(grep -c '^알림: 아직 안 올라옴' "$T/job.txt")" "1" "과제: 올리지 않은 커밋 알림"
g checkout -q feature/tm-e1 && g push -q origin feature/tm-e1 && g commit --amend -qm "갈라짐" && g checkout -q main
assert_eq "$(job --job E1 --stage implement --plan 1)" "3" "과제: 갈라진 과제 브랜치는 검사 불가 3"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 갈라짐 — 표준 출력이 비었다"

# 이미 기본 브랜치에 머지된 단순 작업 — 묶음을 내지 않고 1(브랜치를 지웠든 남겼든 같다)
merged_task() {   # merged_task <이름> <브랜치> <머지 뒤 브랜치를 지우는가: yes|no>
  g checkout -q -b "$2" main
  printf '머지될 일\n' | (cd "$W" && python3 "$RW" job new --roadmap "$RM" --name "$1" --branch "$2" --paths docs/tv/ --goal "머지된 작업") > "$T/out.txt" 2>&1
  assert_eq "$?" "0" "과제: 머지될 단순 작업($1)을 만들었다"
  g add -- "$TM/jobs/$1" && g commit -qm "단순 작업 $1"
  g checkout -q main && g merge -q --no-ff "$2" -m "머지 $1" && publish
  if [ "$3" = yes ]; then g branch -q -D "$2"; fi
}
merged_task gone-task chore/tm-gone yes
assert_eq "$(job --job gone-task --stage implement)" "1" "과제: 머지 뒤 브랜치를 지운 단순 작업은 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 머지된 단순 작업(브랜치 없음) — 표준 출력이 비었다"
assert_contains "$(cat "$T/job.err")" "gone-task 는 이미 기본 브랜치에 머지됐다" "과제: 머지된 단순 작업(브랜치 없음) — 사유"
merged_task kept-task chore/tm-kept no
assert_eq "$(job --job kept-task --stage implement)" "1" "과제: 머지만 하고 브랜치를 남긴 단순 작업도 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 머지된 단순 작업(브랜치 남음) — 표준 출력이 비었다"
assert_contains "$(cat "$T/job.err")" "kept-task 는 이미 기본 브랜치에 머지됐다" "과제: 머지된 단순 작업(브랜치 남음) — 사유"
assert_eq "$(job --job fix-typo --stage implement)" "0" "과제: 머지되지 않은 단순 작업은 그대로 0(양성 대조)"

# 설계 흐름 블록의 브랜치 칸이 비었다 — 멈춘다(1) · 표준 출력은 비고 사유가 블록 번호와 함께 표준 오류로 간다
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); old="- 브랜치: feature/tm-e3\n"; assert s.count(old) == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "- 브랜치:\n"))' "$W/$TM/roadmap.md"
g add -- "$TM/roadmap.md" && g commit -qm "E3 브랜치 칸 비움" && publish
assert_eq "$(job --job E3 --stage design)" "1" "과제: 블록의 브랜치 칸이 비면 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "과제: 브랜치 칸 빔 — 표준 출력이 비었다"
assert_contains "$(cat "$T/job.err")" "블록 E3 의 브랜치 칸에 브랜치가 없다" "과제: 브랜치 칸 빔 — 사유에 블록 번호"
g revert --no-edit HEAD >/dev/null && publish
assert_eq "$(job --job E3 --stage design)" "0" "과제: 칸을 되돌리면 다시 0(양성 대조)"

# 멈춤 다섯과 그 짝(검사 불가) — 종료 코드와 표준 오류의 사유 글. 로드맵 밖 과제는 team_status 의 알림 글로 1 과 3 을 가른다
e2push() { g push -q origin feature/tm-e2 && g fetch -q origin; }
# ⓐ 읽을 커밋에 INTENT.md 가 없다
g checkout -q feature/tm-e2 && g rm -q -- "$TM/jobs/E2/INTENT.md" && g commit -qm "E2 INTENT.md 지움" && e2push
E2T="$(g rev-parse feature/tm-e2)"; g checkout -q main
assert_eq "$(job --job E2 --stage implement)" "1" "멈춤: 과제 브랜치에 INTENT.md 가 없으면 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "멈춤: INTENT.md 없음 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 멈춤 — $TM/jobs/E2/INTENT.md 가 ${E2T} 에 없다" "멈춤: INTENT.md 없음 — 사유는 경로와 읽은 커밋"
g checkout -q feature/tm-e2 && g revert --no-edit HEAD > /dev/null && e2push && g checkout -q main
assert_eq "$(job --job E2 --stage implement)" "0" "멈춤: INTENT.md 를 되돌리면 다시 0(양성 대조)"
# ⓑ 에픽 INTENT.md 의 지시 원문에 줄 범위가 없다(implement)
g checkout -q feature/tm-e2
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read().split("\n"); k=[l for l in s if not l.startswith("- 범위: intent/original.md ")]; assert len(k) == len(s) - 1; open(p, "w", encoding="utf-8", newline="").write("\n".join(k))' "$W/$TM/jobs/E2/INTENT.md"
g add -- "$TM/jobs/E2/INTENT.md" && g commit -qm "E2 범위 줄 지움"
approved "흐름 승인" E2 - - 2026-11-24 && e2push && g checkout -q main   # 본문이 바뀌었으니 관문을 다시 지나게 승인부터 다시 받는다
assert_eq "$(job --job E2 --stage implement)" "1" "멈춤: 에픽 INTENT.md 에 줄 범위가 없으면 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "멈춤: 범위 없음 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 멈춤 — $TM/jobs/E2/INTENT.md 의 지시 원문에 $TM/intent/original.md 의 줄 범위가 없다" "멈춤: 범위 없음 — 사유"
g checkout -q feature/tm-e2 && g revert --no-edit HEAD~1 > /dev/null && e2push && g checkout -q main
assert_eq "$(job --job E2 --stage implement)" "0" "멈춤: 범위 줄을 되돌리면 다시 0(양성 대조)"
# ⓒ 결정 블록은 과제가 아니다
assert_eq "$(job --job P1 --stage implement)" "1" "멈춤: 결정 블록 이름은 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "멈춤: 결정 블록 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 멈춤 — P1 는 로드맵의 과제 블록도 로드맵 밖 과제도 아니다" "멈춤: 결정 블록 — 사유(조사 앞 빈칸 없음)"
# 로드맵 밖 과제의 브랜치를 세우고 올린다 — task_branch <브랜치> <이름> <머리 branch>
task_branch() {
  g checkout -q -b "$1" main
  printf '로드맵 밖 일\n' | (cd "$W" && python3 "$RW" job new --roadmap "$RM" --name "$2" --branch "$1" --paths docs/tv/ --goal "로드맵 밖 일") > "$T/out.txt" 2>&1; local nrc=$?   # job new 는 --branch 의 브랜치에서 돈다
  [ "$nrc" = 0 ] && { [ "$1" = "$3" ] || python3 -c 'import sys; p, a, b = sys.argv[1:4]; t = open(p, encoding="utf-8").read(); assert "\nbranch: %s\n" % a in t; open(p, "w", encoding="utf-8").write(t.replace("\nbranch: %s\n" % a, "\nbranch: %s\n" % b, 1))' "$W/$TM/jobs/$2/INTENT.md" "$1" "$3"; }   # 머리 branch 를 일부러 다르게 한 과제는 만든 뒤 머리를 고친다
  assert_eq "$?" "0" "준비: 로드맵 밖 과제 $2 ($1)"
  g add -- "$TM/jobs/$2" && g commit -qm "과제 $2" && g push -q origin "$1" && g fetch -q origin
  g checkout -q main
}
drop_branches() { g push -q origin --delete "$@" && g branch -q -D "$@" && g fetch -q --prune origin; }
# ⓓ 같은 이름의 로드맵 밖 과제 둘
task_branch chore/tm-dup-a dup chore/tm-dup-a
task_branch chore/tm-dup-b dup chore/tm-dup-b
assert_eq "$(job --job dup --stage implement)" "1" "멈춤: 같은 이름의 로드맵 밖 과제 둘은 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "멈춤: 같은 이름 둘 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 멈춤 — 같은 이름의 로드맵 밖 과제가 둘이다: dup — chore/tm-dup-a · chore/tm-dup-b" "멈춤: 같은 이름 둘 — 사유에 두 브랜치(조사 앞 빈칸 없음)"
drop_branches chore/tm-dup-a chore/tm-dup-b
# ⓔ 머리 branch 가 그 폴더가 있는 브랜치가 아니다 — team_status 가 「세지 않았다」 로 알린 것은 멈춤(1)
task_branch chore/tm-wb wrongbr chore/tm-elsewhere
assert_eq "$(job --job wrongbr --stage implement)" "1" "멈춤: 머리 branch 가 다른 과제는 1"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "멈춤: 머리 branch 다름 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 멈춤 — 로드맵 밖 과제 wrongbr 을 세지 않았다 — 머리의 branch(chore/tm-elsewhere) 와 이름이 맞는 브랜치에 이 과제 폴더가 없다" "멈춤: 머리 branch 다름 — 사유는 team_status 의 알림 글 그대로"
drop_branches chore/tm-wb
# ⓔ 의 짝 — team_status 가 「세지 못했다」 로 알린 것(머리가 깨진 INTENT.md)은 검사 불가(3)
g checkout -q -b chore/tm-hb main
put "$TM/jobs/hb/INTENT.md" "$(printf -- '---\ntype: job\nkind: task')"
g commit -qm "깨진 머리" && g push -q origin chore/tm-hb && g fetch -q origin && g checkout -q main
assert_eq "$(job --job hb --stage implement)" "3" "검사 불가: 머리가 깨진 로드맵 밖 과제는 3"
assert_eq "$(wc -c < "$T/job.txt" | tr -d ' ')" "0" "검사 불가: 깨진 머리 — 표준 출력이 비었다"
assert_eq "$(cat "$T/job.err")" "[spec-distill] 검사 불가 — 로드맵 밖 과제 hb 을 세지 못했다 — $TM/jobs/hb/INTENT.md 머리를 읽지 못했다 — INTENT 머리말이 닫히지 않았다" "검사 불가: 깨진 머리 — 사유는 team_status 의 알림 글 그대로"
drop_branches chore/tm-hb
assert_eq "$(job --job fix-typo --stage implement)" "0" "멈춤 픽스처를 치운 뒤 단순 작업은 그대로 0(양성 대조)"

# AC16 · J13 — 맞추는 명령의 낱말마다 셸에 그대로 붙여도 되게 감싼다(공백 · 작은따옴표가 든 경로도 한 낱말이다)
SYNC_Q="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import start_bundle as B; print(B.sync_line("my dir/it'"'"'s.md", "worker", "abc", "def"))' "$S")"
assert_contains "$SYNC_Q" "--result 'my dir/it'\\''s.md' --role worker --bundle-at abc --job-at def" "AC16: 쓸 것의 경로가 낱말 하나로 감싸인다"
assert_eq "$(bash -c "set -- ${SYNC_Q#*job sync }; echo \$#:\$2")" "8:my dir/it's.md" "AC16: 줄을 셸에 붙이면 낱말 여덟이고 경로는 한 낱말이다"
SYNC_R="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import start_bundle as B; print(B.sync_line("my dir/it'"'"'s.md", "worker", "abc", "def", "ghi"))' "$S")"
assert_eq "$(bash -c "set -- ${SYNC_R#*job sync }; echo \$#:\$2:\${9}:\${10}")" "10:my dir/it's.md:--rules-at:ghi" "R3 AC15: 규칙 커밋을 주면 낱말 열이고 끝 두 낱말이 --rules-at 과 그 커밋이다"

# ── 끝에서 끝 — 새 레포: create --layout team → 공통 문서 → job new → 시작 묶음 → 맞추는 명령 → 끝 줄 → 결과 대조 → 받음 줄 → 결과 받음.
#    걸음마다 앞 걸음의 출력을 다음 걸음이 받는다 ──
T1="$T"; T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T1" "$T"' EXIT
W="$T/repo"; CLAUDE_CONFIG_DIR="$T/claude"; export CLAUDE_CONFIG_DIR
team_repo && ok "끝에서 끝: 새 팀 레포를 세웠다(${TM})" || { no "끝에서 끝: 새 팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm "공통 문서" && publish && claim
assert_eq "$?" "0" "끝에서 끝: 공통 문서를 기본 브랜치에 올리고 지휘 표지를 쥐었다"
EJ="$TM/jobs/e2e-job"
g checkout -q -b chore/e2e main
NEW_RC=0; printf '문서 하나를 고친다\n' > "$T/said.txt"
(cd "$W" && python3 "$RW" job new --roadmap "$RM" --name e2e-job --branch chore/e2e --paths docs/tv/ --goal "문서 하나 고치기" < "$T/said.txt") > "$T/out.txt" 2>&1 || NEW_RC=$?
assert_eq "$NEW_RC" "0" "끝에서 끝: job new 0"
g add -- "$EJ" && g commit -qm "과제 폴더 e2e-job"
approved "흐름 승인" e2e-job - - 2026-11-30 && g push -q origin chore/e2e && g fetch -q origin
assert_eq "$?" "0" "끝에서 끝: 과제 폴더를 커밋해 올렸다"
EJT="$(g rev-parse chore/e2e)"
E_RC=0; (cd "$W" && python3 "$SBP" --roadmap "$RM" --job e2e-job --stage implement) > "$T/e2e.txt" 2> "$T/e2e.err" || E_RC=$?
assert_eq "$E_RC" "0" "끝에서 끝: 시작 묶음 0"
assert_eq "$(sed -n 1p "$T/e2e.txt")" "기준 커밋: ${B} · 과제 브랜치 ${EJT}" "끝에서 끝: 묶음 첫 줄은 기준 커밋과 과제 브랜치 끝"
CMD="$(grep '^맞추는 명령: ' "$T/e2e.txt")"
assert_eq "$(printf '%s' "$CMD" | cut -d' ' -f1-3)" "맞추는 명령: python3" "AC16: 맞추는 명령 줄이 해석기부터 적혀 있다"
S_RC=0; (cd "$W" && bash -c "${CMD#맞추는 명령: }") > "$T/out.txt" 2>&1 || S_RC=$?
assert_eq "${S_RC} · $(cat "$T/out.txt")" "0 · [spec-distill] 결과 파일을 맞췄다: ${EJ}/results/implement-1.md — 머리 만듦" "AC16: 맞추는 명령을 그대로 돌리면 결과 파일의 머리를 만든다"
ER="$W/$EJ/results/implement-1.md"
assert_eq "$(grep '^bundle_at: ' "$ER") · $(grep '^job_at: ' "$ER")" "bundle_at: ${B} · job_at: ${EJT}" "끝에서 끝: 결과 파일 머리의 bundle_at · job_at 이 묶음 첫 줄의 두 커밋"
put docs/tv/fixed.md "끝에서 끝으로 고친 문서" && g commit -qm "고친 문서" && ECODE="$(g rev-parse HEAD)"
printf '산출물: docs/tv/fixed.md\n' >> "$ER"
assert_eq "$(sync e2e-job implement-1.md --end "$ECODE")" "0" "끝에서 끝: job sync --end 0"
g add -- "$EJ" && g commit -qm "결과 파일" && g push -q origin chore/e2e && g fetch -q origin
assert_eq "$?" "0" "끝에서 끝: 결과 파일을 커밋해 올렸다"
echeck() { local rc=0; (cd "$W" && python3 "$S/job_results.py" check --roadmap "$RM" --job e2e-job --result implement-1.md --branch chore/e2e --date 2026-11-30) > "$T/check.txt" 2>&1 || rc=$?; echo "$rc"; }
assert_eq "$(echeck)" "0" "끝에서 끝: 결과 대조 0"
ELINE="$(grep '^- 결과 받음 · ' "$T/check.txt")"
assert_eq "$ELINE" "- 결과 받음 · 2026-11-30 · 「implement-1.md · ${ECODE} · $(head -n 1 "$T/check.txt")」" "끝에서 끝: 결과 대조가 받음 줄을 낸다"
decide e2e-job "$ELINE" && g add -- "$EJ" && g commit -qm "받음 줄" && g push -q origin chore/e2e && g fetch -q origin
assert_eq "$?" "0" "끝에서 끝: 받음 줄을 INTENT.md 에 적어 올렸다"
assert_eq "$(status "$T/s.json")" "0" "끝에서 끝: 단계 계산 0"
assert_eq "$(js "$T/s.json" "[j['stage'] for j in r['jobs'] if j['id']=='e2e-job']")" "['결과 받음']" "끝에서 끝: 그 과제가 결과 받음"
# AC24 — bundle_at 을 이 레포에 없는 커밋으로 바꿔 올리면 결과 대조가 거절(1)하고 사유에 bundle_at
python3 -c 'import sys; p, old, new = sys.argv[1:4]; s=open(p, encoding="utf-8", newline="").read(); assert s.count(old) == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new))' \
  "$ER" "bundle_at: ${B}" "bundle_at: 0123456789abcdef0123456789abcdef01234567"
g add -- "$EJ" && g commit -qm "bundle_at 을 없는 커밋으로" && g push -q origin chore/e2e && g fetch -q origin
assert_eq "$(echeck)" "1" "끝에서 끝: AC24 — bundle_at 이 없는 커밋이면 거절 1"
assert_contains "$(grep '^거절 사유: ' "$T/check.txt")" "bundle_at" "끝에서 끝: AC24 — 거절 사유에 bundle_at"


# ── 대조 판정 자리의 표지 세션 이력(AC14) · 버리던 끝의 알림(AC16) — 새 레포. 다른 표지 세션의 뒤 「수정 필요」 · 기록 없는 세션 · 갈라진 둘째 브랜치 · 읽지 못한 끝 ──
KT="$T"   # repo_copy 가 T 를 옮긴다 — 끝에서 되돌려 EXIT trap 이 이 임시 폴더를 지우게
repo_copy "$T1/k" new && ok "k: 새 팀 레포를 세웠다" || { no "k: 새 팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; T="$KT"; finish; exit 1; }
KE1="$TM/jobs/E1"
g checkout -q -b feature/tm-e1 main && put "$KE1/design.md" "E1 설계 한 줄" && g commit -qm "E1 설계" && push_br feature/tm-e1
approved "spec 승인" E1 - - 2026-11-20 && push_br feature/tm-e1 && g checkout -q main || no "k: 준비 — spec 승인 줄"
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "0" "AC14 · 시작 묶음: 다른 세션의 뒤 답이 없으면 0(양성 대조)"
take_back "$(spec_head E1 feature/tm-e1)" || no "k: 준비 — SID3 의 「수정 필요」"
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "1" "AC14 · 시작 묶음: 다른 표지 세션의 뒤 「수정 필요」 로 멈춘다"
assert_contains "$(cat "$T/b.err")" "그 머리로 더 뒤에 고른 답이 있다" "AC14 · 시작 묶음: 사유"
REC3="$CLAUDE_CONFIG_DIR/projects/fixture/${SID3}.jsonl"
mv "$REC3" "$T/sid3.away"
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "0" "AC14 · 시작 묶음: 기록 없는 세션은 멈추지 않는다"
assert_contains "$(cat "$T/b.txt")" "알림: 이 세션의 기록이 없어 보지 못했다" "AC14 · 시작 묶음: 기록 없음 알림"
assert_eq "$(grep -c '^알림: 이 세션의 기록이 없어' "$T/b.txt")" "1" "AC14 · 시작 묶음: 기록 없음 알림은 출력에 한 줄"
# 둘째 브랜치가 로컬과 origin 으로 갈라졌다(서로 조상이 아니다)
g checkout -q -b feature/tm-e1b feature/tm-e1 && put "$KE1/side.md" "둘째 브랜치 글" && g commit -qm "둘째 브랜치" && push_br feature/tm-e1b
g commit --amend -qm "갈라짐" && g checkout -q main
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "0" "AC16 · 시작 묶음: 둘째 브랜치가 갈라져도 첫째 계획 묶음은 0"
assert_contains "$(cat "$T/b.txt")" "알림: feature/tm-e1b 의 줄을 읽지 않았다 — 갈라짐" "AC16 · 시작 묶음"
mv "$T/sid3.away" "$REC3"
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "1" "AC16 · 시작 묶음: 관문이 멈춘다(다른 세션의 뒤 답)"
assert_contains "$(cat "$T/b.err")" "알림: feature/tm-e1b 의 줄을 읽지 않았다 — 갈라짐" "AC16 · 시작 묶음: 멈출 때도 멈춤 글 뒤에 알림"
case "$(head -n 1 "$T/b.err")" in "[spec-distill] 멈춤 — "*) ok "AC16 · 시작 묶음: 멈춤 글이 먼저다" ;; *) no "AC16 · 시작 묶음: 멈춤 글이 먼저가 아니다 — $(head -n 1 "$T/b.err")" ;; esac
mv "$REC3" "$T/sid3.away"
# 읽지 못한 끝 — 둘째 브랜치를 올려 갈라짐을 풀고 그 INTENT.md 의 결정 기록 절 제목을 깬다
g checkout -q feature/tm-e1b && g push -q -f origin feature/tm-e1b && g fetch -q origin
python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); assert s.count("\n## 결정 기록\n") == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace("\n## 결정 기록\n", "\n## 결정 메모\n"))' "$W/$KE1/INTENT.md"
g add -- "$KE1/INTENT.md" && g commit -qm "결정 기록 절 제목을 깸" && push_br feature/tm-e1b && g checkout -q main
assert_eq "$(bundle --job E1 --stage plan --plan 1)" "0" "AC16 · 시작 묶음: 둘째 브랜치의 결정 기록을 읽지 못해도 0"
assert_contains "$(cat "$T/b.txt")" "알림: feature/tm-e1b($(g rev-parse feature/tm-e1b | cut -c1-8)) 의 결정 기록을 읽지 못했다" "AC16 · AC43 · 시작 묶음: 읽지 못한 끝의 알림에 브랜치 이름이 나온다"
mv "$T/sid3.away" "$REC3"
T="$KT"

finish

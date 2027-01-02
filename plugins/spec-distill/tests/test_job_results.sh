#!/usr/bin/env bash
# job_results.py — 결과 대조(check)와 받음 줄 다시 계산(receipt) · Git.names · Git.touched (AC10 · AC29).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_job_results.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
JRC="$S/job_results.py"
team_repo && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
# 생성기가 깐 공통 문서를 기본 브랜치에 올린다 — 아래 변이의 `add -A` 가 그것을 과제 브랜치에서 더하면 지킬 파일(공통 규칙 파일 사본) 변경이다
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm "공통 문서" && g push -q origin main && g fetch -q origin \
  || { no "공통 문서를 기본 브랜치에 올리지 못했다"; finish; }
claim || { no "지휘 표지를 쥐지 못했다 — $(cat "$T/led.txt")"; finish; }   # 사람 줄 관문(과제 11)이 대조 전에 결과의 줄을 본다

JOB=E1
jr() {  # jr <브랜치> <결과 파일 이름> [인자…] — $JOB 의 결과 파일을 대조하고 rc 를 echo 한다. 출력은 $T/out.txt
  local br="$1" name="$2"; shift 2
  (cd "$W" && python3 "$JRC" check --roadmap "$RM" --job "$JOB" --branch "$br" --result "$name" --date 2026-11-20 "$@") > "$T/out.txt" 2>&1
  echo $?
}
jraw() {  # jraw <인자…> — check 를 그 인자 그대로 부르고 rc 를 echo 한다
  (cd "$W" && python3 "$JRC" check "$@") > "$T/out.txt" 2>&1
  echo $?
}
mutate() {  # mutate <결과 파일> <변이 이름> — 결과 파일 글을 그 변이로 고친다(CODE · GOOD · OTHER 는 환경에서)
  python3 - "$1" "$2" <<'PY'
import os, re, sys
path, kind = sys.argv[1], sys.argv[2]
t = open(path, encoding="utf-8", newline="").read()
code, good, other = os.environ["CODE"], os.environ.get("GOOD", ""), os.environ.get("OTHER", "")
lines = t.split("\n")
if kind == "no-end":
    t = "\n".join(l for l in lines if not l.startswith("끝 — "))
elif kind == "end-differs":
    t = t.replace("끝 — " + code, "끝 — " + good)
elif kind == "no-head":
    close = lines.index("---", 1)
    t = "\n".join(lines[close + 1:])
elif kind == "head-elsewhere":
    t = t.replace("head: " + code, "head: " + other).replace("끝 — " + code, "끝 — " + other)
elif kind == "head-ghost":
    t = t.replace("head: " + code, "head: " + "c" * 40).replace("끝 — " + code, "끝 — " + "c" * 40)
elif kind == "bundle-ghost":
    t = re.sub(r"(?m)^bundle_at: .*$", "bundle_at: " + "d" * 40, t)
elif kind == "job-ghost":
    t = re.sub(r"(?m)^job_at: .*$", "job_at: " + "e" * 40, t)
elif kind == "ac-missing":
    t = "\n".join(l for l in lines if not l.startswith("AC2:"))
elif kind == "ac-unknown":
    t = t.replace("끝 — ", "AC9: 구현됨 — 설계에 없는 번호\n끝 — ")
elif kind == "ac-shape":
    t = t.replace("AC1: 구현됨 — src/e1/a.txt", "AC1: 했다")
elif kind == "fenced":
    t = t.replace("끝 — " + code, "```text\n끝 — " + code + "\n```")
elif kind == "bom":
    t = "﻿" + t
elif kind == "crlf":
    t = t.replace("\n", "\r\n")
elif kind == "stage-skew":
    t = re.sub(r"(?m)^stage: .*$", "stage: plan", t)
elif kind == "plan-skew":
    t = re.sub(r"(?m)^plan: .*$", "plan: 2", t)
elif kind == "empty-end":
    t = t.replace("끝 — " + code, "끝 — ")
elif kind == "ac-twice":
    t = t.replace("끝 — ", "AC3: 구현됨 — 한 번\nAC3: 미룸 — 두 번\n끝 — ")
elif kind == "ac-out-of-scope":
    t = t.replace("끝 — ", "AC3: 구현됨 — 범위 밖이지만 적었다\n끝 — ")
elif kind == "attempt-2":
    t = t.replace("attempt: 1", "attempt: 2")
elif kind == "no-output":
    t = "\n".join(l for l in lines if not l.startswith("산출물:"))
elif kind == "ghost-output":
    t = re.sub(r"(?m)^산출물: .*$", "산출물: src/e2/none.md", t)
elif kind == "seen":
    t = t.replace("끝 — ", "본 실패: tests/test_x.py::test_a\n미리 받은 답: Task 1 의 이름 — 옛 이름을 쓴다\n끝 — ")
elif kind == "unread":
    t = t.replace("끝 — ", "본 실패:\n미리 받은 답: 자리만 적음\n끝 — ")
elif kind == "nothing":
    t = t.replace("끝 — ", "본 실패: 없음\n미리 받은 답: 없음\n끝 — ")
elif kind == "unread-late":
    t = t.rstrip("\n") + "\n본 실패:\n"
elif kind == "rulings":
    long = "Ruling: R-9 — " + "가" * 60
    t = t.replace("끝 — ", "Ruling: 이 줄은 메모로 쓴 글이다\n" + "".join("Ruling: R-%d — 판정 %d\n" % (i, i) for i in range(1, 8)) + long + "\n끝 — ")
elif kind == "drop-plan":
    t = re.sub(r"(?m)^plan: .*\n", "", t)
elif kind == "add-plan":
    t = re.sub(r"(?m)^(stage: .*)$", r"\1\nplan: 1", t)
else:
    sys.exit("모르는 변이: " + kind)
open(path, "w", encoding="utf-8", newline="").write(t)
PY
}
variant() {  # variant <바탕 커밋> <이름> <명령…> — 바탕에서 v/<이름> 을 갈라 명령을 돌리고 커밋한다(push 하지 않는다)
  local base="$1" name="$2"; shift 2
  g checkout -q -b "v/$name" "$base" && "$@" && g add -A -- . && g commit -qm "변이 $name" && g checkout -q main
}
reject() {  # reject <변이 이름> <말> <라벨> [결과 파일 이름] — rc 1 과 사유의 말을 함께 단언한다
  assert_eq "$(jr "v/$1" "${4:-implement-plan-1-1.md}")" "1" "대조: $3 — rc 1"
  assert_contains "$(cat "$T/out.txt")" "$2" "대조: $3 — 사유에 「${2}」"
  assert_contains "$(sed -n 1p "$T/out.txt")" "결과 대조: 거절 " "대조: $3 — 첫 줄이 거절"
  assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "대조: $3 — 거절이면 받음 줄을 내지 않는다"
}

# ── 픽스처: E1 (설계 흐름) ───────────────────────────────────────────────────
R1="$TM/jobs/E1/results/implement-plan-1-1.md"
B="$(g rev-parse origin/main)"
g checkout -q -b other main && put src/other.txt "다른 브랜치의 글" && g commit -qm "다른 브랜치" && OTHER="$(g rev-parse HEAD)"
g checkout -q -b feature/tm-e1 main
put "$TM/jobs/E1/design.md" "$(printf -- '---\ntype: design\njob: E1\n---\n\n# 첫 읽기 — 결과 대조 픽스처 설계\n\n## Acceptance Criteria\n\n- AC1: 결과 파일의 기계 줄을 펜스 밖에서만 읽는다\n- AC2: 받음 줄을 그 결과 파일로 다시 잰다\n- AC3: 받은 뒤의 변경으로 낡음을 잰다\n\n## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|')"
put "$TM/jobs/E1/plan-1.md" "$(printf '# 첫 읽기 — 대조 픽스처 계획\n\n## 머리\n\n범위 밖 글: AC3 은 다음 계획이다.\n\n### Task 1: 읽기와 다시 재기\n\nAC1 · AC2 를 덮는다.')"
put src/e1/a.txt "첫 읽기의 코드"
g commit -qm "E1 설계 · 계획 · 코드" && CODE="$(g rev-parse HEAD)"
export CODE OTHER
assert_eq "$(sync E1 implement-plan-1-1.md --role worker --bundle-at "$B" --job-at "$CODE")" "0" "준비: 결과 파일 머리"
printf 'AC1: 구현됨 — src/e1/a.txt\nAC2: 미룸 — 다음 계획\n' >> "$W/$R1"
assert_eq "$(sync E1 implement-plan-1-1.md --end "$CODE")" "0" "준비: 끝 줄"
g add -- "$R1" && g commit -qm "E1 결과"
assert_eq "$(human "spec 승인" E1 - - 2026-11-20)" "0" "준비: E1 의 spec 승인 줄"
assert_eq "$(human "계획 검토" E1 1 - 2026-11-21)" "0" "준비: E1 의 계획 검토 줄"
g add -- "$TM/jobs/E1/INTENT.md" && g commit -qm "E1 승인 줄" && g push -q origin feature/tm-e1 && GOOD="$(g rev-parse HEAD)"
export GOOD
g checkout -q main

# ── 통과 ─────────────────────────────────────────────────────────────────────
FIRST="결과 대조: 통과 — implement-plan-1-1.md · head ${CODE:0:8} · AC 2개(구현됨 1 · 미룸 1 · 빠짐 0)"
assert_eq "$(jr feature/tm-e1 implement-plan-1-1.md)" "0" "대조: 통과 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "대조: 첫 줄(범위는 계획 1 의 AC 둘 — AC3 은 범위 밖)"
assert_contains "$(cat "$T/out.txt")" "- 결과 받음 · 2026-11-20 · 「implement-plan-1-1.md · $CODE · ${FIRST}」" "대조: 리더가 적을 받음 줄을 낸다"
assert_eq "$(grep -c '^- 결과 받음 · ' "$T/out.txt")" "1" "대조: 받음 줄은 줄 머리에 한 번"

# ── 거절 갈래 ────────────────────────────────────────────────────────────────
for v in no-end end-differs no-head head-elsewhere head-ghost bundle-ghost job-ghost ac-missing ac-unknown ac-shape fenced bom crlf \
         stage-skew plan-skew empty-end ac-twice ac-out-of-scope; do
  variant "$GOOD" "$v" mutate "$W/$R1" "$v" || no "변이 브랜치 $v 를 만들지 못했다"
done
reject no-end "끝 줄이 없다" "「끝」 없음(no-end)"
reject end-differs "head 와 다르다" "head ≠ 「끝」(end-differs)"
reject no-head "머리" "머리 없음(no-head)"
reject head-elsewhere "과제 브랜치에 없다" "head 가 브랜치에 없음(head-elsewhere)"
reject head-ghost "head cccccccc 가 없는 커밋" "head 가 없는 커밋(head-ghost)"
reject bundle-ghost "bundle_at" "bundle_at 이 없는 커밋(bundle-ghost)"
reject job-ghost "job_at" "job_at 이 없는 커밋(job-ghost)"
reject ac-missing "AC2" "범위 AC 빠짐(ac-missing)"
reject ac-unknown "AC9" "설계에 없는 AC(ac-unknown)"
reject ac-shape "보고 줄" "AC 줄 꼴 깨짐(ac-shape)"
reject fenced "끝 줄이 없다" "펜스 안의 끝 줄은 끝 줄이 아니다(fenced)"
reject bom "머리" "BOM 은 머리 없음(bom)"
assert_eq "$(jr v/crlf implement-plan-1-1.md)" "0" "대조: CRLF 는 LF 와 같게 읽는다(crlf) — rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "대조: CRLF 의 첫 줄은 통과 그대로"
variant "$GOOD" renamed g mv -- "$R1" "$TM/jobs/E1/results/implement-plan-1-2.md" || no "변이 브랜치 renamed 를 만들지 못했다"
reject renamed "이름과 다르다" "이름과 머리 어긋남(renamed)" implement-plan-1-2.md
reject stage-skew "머리의 단계 · 계획 · 시도(plan · 1 · 1)가 이름과 다르다" "이름과 머리 어긋남 — 단계 축(stage-skew)"
reject plan-skew "머리의 단계 · 계획 · 시도(implement · 2 · 1)가 이름과 다르다" "이름과 머리 어긋남 — 계획 번호 축(plan-skew)"
reject empty-end "「끝」 줄에 커밋 글이 없다" "끝 줄의 커밋 글이 빔(empty-end)"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 거절 1건 — implement-plan-1-1.md" "대조: 빈 끝 줄은 「끝 줄이 없다」 를 덧내지 않는다(empty-end)"
reject ac-twice "보고에 AC3 가 두 번 있다" "같은 AC 줄 둘 — 범위 밖 AC 라도(ac-twice)"
assert_eq "$(jr v/ac-out-of-scope implement-plan-1-1.md)" "0" "대조: 설계에 있고 계획 범위 밖인 AC 줄은 거절이 아니다(ac-out-of-scope) — rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "대조: 범위 밖 AC 줄은 첫 줄의 수에 실리지 않는다(ac-out-of-scope)"
plan_noac() { put "$TM/jobs/E1/plan-1.md" "$(printf '# 번호 없는 계획\n\n### Task 1: 번호를 적지 않은 일\n\n그냥 한다.')"; }
variant "$GOOD" plan-noac plan_noac || no "변이 브랜치 plan-noac 을 만들지 못했다"
assert_eq "$(jr v/plan-noac implement-plan-1-1.md)" "3" "대조: 계획 파일이 있는데 범위가 비면 검사 불가(plan-noac) — rc 3"
assert_contains "$(cat "$T/out.txt")" "검사 불가 사유: 범위를 정할 수 없다 — $TM/jobs/E1/plan-1.md" "대조: 빈 범위의 사유가 계획 파일을 댄다(plan-noac)"
assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "대조: 빈 범위면 받음 줄을 내지 않는다(plan-noac)"
# 설계문서의 수용 기준 절에 AC 가 하나도 없다 — 계획이 있든 없든 · 읽히든 아니든 같은 거절이고, 계획을 탓하지 않는다
variant "$GOOD" design-zero put "$TM/jobs/E1/design.md" "$(printf '# 설계\n\n## Acceptance Criteria\n\n아직 없다')" || no "변이 브랜치 design-zero 를 만들지 못했다"
variant v/design-zero zero-no-plan g rm -q -- "$TM/jobs/E1/plan-1.md" || no "변이 브랜치 zero-no-plan 을 만들지 못했다"
zero_plan_dir() { g rm -q -- "$TM/jobs/E1/plan-1.md" && put "$TM/jobs/E1/plan-1.md/inner.md" "파일 자리에 둔 폴더"; }
variant v/design-zero zero-plan-dir zero_plan_dir || no "변이 브랜치 zero-plan-dir 을 만들지 못했다"
for v in design-zero zero-no-plan zero-plan-dir; do
  reject "$v" "수용 기준 절에 AC 항목이 없다: $TM/jobs/E1/design.md" "설계문서에 AC 0개($v)"
  assert_not_contains "$(cat "$T/out.txt")" "범위를 정할 수 없다" "대조: 설계문서에 AC 0개($v) — 계획의 범위를 탓하지 않는다"
done
as_dir() { g rm -q -- "$1" && put "$1/inner.md" "파일 자리에 둔 폴더"; }
variant "$GOOD" design-dir as_dir "$TM/jobs/E1/design.md" || no "변이 브랜치 design-dir 을 만들지 못했다"
variant "$GOOD" plan-dir as_dir "$TM/jobs/E1/plan-1.md" || no "변이 브랜치 plan-dir 을 만들지 못했다"
variant "$GOOD" result-dir as_dir "$R1" || no "변이 브랜치 result-dir 을 만들지 못했다"
for d in design-dir:"$TM/jobs/E1/design.md" plan-dir:"$TM/jobs/E1/plan-1.md" result-dir:"$R1"; do
  v="${d%%:*}"; at="${d#*:}"
  assert_eq "$(jr "v/$v" implement-plan-1-1.md)" "3" "대조: 파일 자리가 폴더면 검사 불가($v) — rc 3"
  assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — implement-plan-1-1.md" "대조: 파일 자리가 폴더일 때의 첫 줄($v)"
  assert_contains "$(cat "$T/out.txt")" "파일이 아닌 경로다" "대조: 파일 자리가 폴더라는 사유($v)"
  assert_contains "$(cat "$T/out.txt")" "$at" "대조: 그 경로를 댄다($v)"
  assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "대조: 파일 자리가 폴더면 받음 줄을 내지 않는다($v)"
done
newer_file() { cp "$W/$R1" "$W/$TM/jobs/E1/results/implement-plan-1-2.md" && mutate "$W/$TM/jobs/E1/results/implement-plan-1-2.md" attempt-2; }
variant "$GOOD" newer newer_file || no "변이 브랜치 newer 를 만들지 못했다"
reject newer "더 새 시도 implement-plan-1-2.md" "더 새 시도(newer)"
variant "$GOOD" no-plan g rm -q -- "$TM/jobs/E1/plan-1.md" || no "변이 브랜치 no-plan 을 만들지 못했다"
reject no-plan "AC3" "계획 파일 없음 — 범위가 AC 전부(no-plan)"
assert_eq "$(jr v/no-end implement-plan-1-1.md)" "1" "대조: 사유를 모두 모은다 — 준비"
variant v/no-end no-end-ghost mutate "$W/$R1" bundle-ghost || no "변이 브랜치 no-end-ghost 를 만들지 못했다"
assert_eq "$(jr v/no-end-ghost implement-plan-1-1.md)" "1" "대조: 사유 둘 — rc 1"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 거절 2건 — implement-plan-1-1.md" "대조: 하나에서 멈추지 않고 사유를 센다"
assert_eq "$(jr feature/tm-e1 BLOCKED.md)" "1" "AC29: 막힘 파일은 결과 대조의 대상이 아니다"
assert_contains "$(cat "$T/out.txt")" "결과 파일 이름 꼴이 아니다" "AC29: 그 사유"
variant "$GOOD" design-noac put "$TM/jobs/E1/design.md" "# 수용 기준 절이 없는 설계" || no "변이 브랜치 design-noac 을 만들지 못했다"
assert_eq "$(jr v/design-noac implement-plan-1-1.md)" "3" "대조: 설계문서에 수용 기준 절이 없으면 검사 불가 — rc 3"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — implement-plan-1-1.md" "대조: 검사 불가의 첫 줄"
assert_contains "$(cat "$T/out.txt")" "검사 불가 사유: 설계문서에 수용 기준 절이 없다" "대조: 검사 불가 사유"
assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "대조: 검사 불가면 받음 줄을 내지 않는다"
assert_eq "$(jr feature/tm-e1 implement-plan-1-7.md)" "1" "대조: 그 끝에 없는 결과 파일 — rc 1"
assert_contains "$(cat "$T/out.txt")" "결과 파일이 없다" "대조: 없는 결과 파일의 사유"
# ── 담당자가 적은 줄 · 읽은 줄 첫머리 알림 (c6 · c7a — AC19 · AC23) ─────────────
variant "$GOOD" seen mutate "$W/$R1" seen || no "변이 브랜치 seen 을 만들지 못했다"
assert_eq "$(jr v/seen implement-plan-1-1.md)" "0" "알림: 본 실패 · 미리 받은 답 줄이 있어도 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "알림: 첫 줄은 그 줄이 없을 때와 같다"
assert_contains "$(cat "$T/out.txt")" "- 결과 받음 · 2026-11-20 · 「implement-plan-1-1.md · $CODE · ${FIRST}」" "알림: 받음 줄도 같다"
assert_eq "$(grep -c '^알림: 담당자가 적은 본 실패(기계가 확인한 것이 아니다): tests/test_x.py::test_a$' "$T/out.txt")" "1" "알림: 본 실패 줄을 그대로 보이고 담당자가 적은 글임을 밝힌다"
assert_eq "$(grep -c '^알림: 담당자가 적은 미리 받은 답(기계가 확인한 것이 아니다): Task 1 의 이름 — 옛 이름을 쓴다$' "$T/out.txt")" "1" "알림: 미리 받은 답 줄"
assert_eq "$(jr feature/tm-e1 implement-plan-1-1.md)" "0" "알림: 양성 대조 — 그 줄이 없는 결과 파일"
assert_not_contains "$(cat "$T/out.txt")" "담당자가 적은" "알림: 그 줄이 없으면 알림도 없다"
same() { grep -v -e '^브랜치: ' -e '^아직 안 올라옴 — ' "$1"; }   # 어느 브랜치를 읽었나를 뺀 출력
same "$T/out.txt" > "$T/plain.txt"
# 꼴이 틀린 두 줄은 알리기만 하고 「없음」 은 없는 줄과 같다(AC44) — 견줌은 그 줄이 없는 결과 파일의 출력이다
variant "$GOOD" unread mutate "$W/$R1" unread && variant "$GOOD" nothing mutate "$W/$R1" nothing && variant "$GOOD" unread-late mutate "$W/$R1" unread-late \
  || no "변이 브랜치 unread · nothing · unread-late 를 만들지 못했다"
assert_eq "$(jr v/unread implement-plan-1-1.md)" "0" "AC44: 이름 없는 본 실패 · 꼴 틀린 미리 받은 답 — rc 0"
assert_eq "$(same "$T/out.txt" | grep -v -e '^알림: 「본 실패」 줄에' -e '^알림: 「미리 받은 답」 줄의')" "$(cat "$T/plain.txt")" "AC44: 두 알림 줄 말고는 그 줄이 없을 때와 출력이 같다"
assert_eq "$(grep -cxF '알림: 「본 실패」 줄에 이름이 없어 읽지 않았다' "$T/out.txt")" "1" "AC44: 본 실패 알림"
assert_eq "$(grep -cxF '알림: 「미리 받은 답」 줄의 꼴이 달라 읽지 않았다(`미리 받은 답: <자리> — <답>`): 미리 받은 답: 자리만 적음' "$T/out.txt")" "1" "AC44: 미리 받은 답 알림이 그 줄을 보인다"
assert_eq "$(jr v/nothing implement-plan-1-1.md)" "0" "AC44: 「없음」 두 줄 — rc 0"
assert_eq "$(same "$T/out.txt")" "$(cat "$T/plain.txt")" "AC44: 「없음」 두 줄 — 출력이 그 줄이 없을 때와 같다"
reject unread-late "줄 뒤에 기계 줄이 있다" "AC44: 「끝」 줄 뒤의 이름 없는 본 실패"
variant "$GOOD" rulings mutate "$W/$R1" rulings || no "변이 브랜치 rulings 를 만들지 못했다"
assert_eq "$(jr v/rulings implement-plan-1-1.md)" "0" "첫머리: 판정 줄이 많아도 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "첫머리: 첫 줄은 판정 줄이 없을 때와 같다"
assert_eq "$(grep -c '^알림: 판정 줄로 읽었다: ' "$T/out.txt")" "9" "첫머리: 읽은 판정 줄 아홉 · 알림 아홉(접지 않는다)"
assert_contains "$(cat "$T/out.txt")" "알림: 판정 줄로 읽었다: Ruling: 이 줄은 메모로 쓴 글이다" "첫머리: 판정 줄 머리로 시작한 글 한 줄의 첫머리가 나온다"
assert_contains "$(cat "$T/out.txt")" "알림: 판정 줄로 읽었다: Ruling: R-9 — $(printf '가%.0s' 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26)…" "첫머리: 40자에서 자르고 … 를 붙인다"
# ── 이름의 계획 번호와 흐름 (b7 — AC20) ─────────────────────────────────────
unnumbered() { g mv -- "$R1" "$TM/jobs/E1/results/implement-1.md" && mutate "$W/$TM/jobs/E1/results/implement-1.md" drop-plan; }
variant "$GOOD" unnumbered unnumbered || no "변이 브랜치 unnumbered 를 만들지 못했다"
reject unnumbered "결과 파일 이름에 계획 번호가 없다: implement-1.md — 설계 흐름의 implement 결과 파일은" "설계 흐름에 번호 없는 이름(unnumbered)" implement-1.md

# ── 설계 없는 흐름 (E2 — 블록에 산출물 칸) ───────────────────────────────────
R2="$TM/jobs/E2/results/implement-1.md"
g checkout -q -b feature/tm-e2 main
put "$TM/jobs/E2/survey.md" "$(printf '| 파일 | 읽은 것 |\n|---|---|\n| a | 결과 대조 |')"
g commit -qm "E2 조사 표" && SURVEY="$(g rev-parse HEAD)"
assert_eq "$(sync E2 implement-1.md --role worker --bundle-at "$B" --job-at "$SURVEY")" "0" "준비: E2 결과 파일 머리"
printf '산출물: %s/jobs/E2/survey.md\n' "$TM" >> "$W/$R2"
assert_eq "$(sync E2 implement-1.md --end "$SURVEY")" "0" "준비: E2 끝 줄"
g add -- "$R2" && g commit -qm "E2 결과"
assert_eq "$(human "흐름 승인" E2 - - 2026-11-22)" "0" "준비: E2 의 흐름 승인 줄"
g add -- "$TM/jobs/E2/INTENT.md" && g commit -qm "E2 승인 줄" && g push -q origin feature/tm-e2 && GOOD2="$(g rev-parse HEAD)"
g checkout -q main
JOB=E2
assert_eq "$(jr feature/tm-e2 implement-1.md)" "0" "대조: 설계 없는 흐름 통과 rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 통과 — implement-1.md · head ${SURVEY:0:8} · 산출물 1개" "대조: 설계 없는 흐름의 첫 줄 끝이 산출물 수"
variant "$GOOD2" no-output mutate "$W/$R2" no-output || no "변이 브랜치 no-output 을 만들지 못했다"
variant "$GOOD2" ghost-output mutate "$W/$R2" ghost-output || no "변이 브랜치 ghost-output 을 만들지 못했다"
reject no-output "산출물 줄이 없다" "산출물 줄 없음(no-output)" implement-1.md
reject ghost-output "head 커밋에 없다" "산출물 경로가 head 에 없음(ghost-output)" implement-1.md
numbered() { g mv -- "$R2" "$TM/jobs/E2/results/implement-plan-1-1.md" && mutate "$W/$TM/jobs/E2/results/implement-plan-1-1.md" add-plan; }
variant "$GOOD2" numbered numbered || no "변이 브랜치 numbered 를 만들지 못했다"
reject numbered "결과 파일 이름에 계획 번호가 있다: implement-plan-1-1.md — 설계 없는 흐름의 implement 결과 파일은" "설계 없는 흐름에 번호 붙은 이름(numbered)" implement-plan-1-1.md
assert_eq "$(jr feature/tm-e2 implement-1.md)" "0" "산출물 첫머리: 설계 없는 흐름 통과 rc 0"
assert_eq "$(grep -c '^알림: 산출물 줄로 읽었다: 산출물: ' "$T/out.txt")" "1" "산출물 첫머리: 읽은 산출물 줄 하나 · 알림 하나"
g branch -q -D feature/tm-e2
assert_eq "$(jr feature/tm-e2 implement-1.md)" "0" "대조: 로컬 브랜치가 없으면 origin 끝을 읽는다"
JOB=E1

# 끝 — 로컬에만 있는 브랜치: rc 0 과 「아직 안 올라옴」 줄 · 갈라진 브랜치: rc 3 「갈라짐」 (위의 v/* 는 모두 로컬에만 있다)
assert_eq "$(jr v/crlf implement-plan-1-1.md)" "0" "끝: 로컬에만 있는 브랜치 — rc 0"
assert_contains "$(cat "$T/out.txt")" "아직 안 올라옴" "끝: 로컬에만 있는 브랜치 — 알림"
assert_eq "$(sed -n 2p "$T/out.txt" | grep -c "^아직 안 올라옴 — v/crlf 의 로컬 끝")" "1" "끝: 알림은 첫 줄 뒤 한 줄"
FORK="$T/fork"
git clone -q "$T/origin.git" "$FORK"
fk() { git -C "$FORK" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
g branch -q x/fork feature/tm-e1 && g push -q origin x/fork
fk fetch -q origin && fk checkout -q -b x/fork origin/x/fork
printf 'o\n' > "$FORK/other-side.txt"
fk add -- other-side.txt
fk commit -qm "다른 쪽 커밋"
fk push -q origin x/fork
g checkout -q x/fork && put local-side.txt l && g commit -qm "로컬 쪽 커밋" && g checkout -q main && g fetch -q origin
assert_eq "$(jr x/fork implement-plan-1-1.md)" "3" "끝: 갈라진 브랜치 — rc 3"
assert_contains "$(cat "$T/out.txt")" "갈라짐" "끝: 갈라진 브랜치 — 사유"

# ── 브랜치 고르기 · 사용법 ───────────────────────────────────────────────────
assert_eq "$(jraw --roadmap "$RM" --job E1 --result implement-plan-1-1.md --date 2026-11-20)" "0" "브랜치: --branch 가 없으면 블록의 계획 1 번째 브랜치"
assert_eq "$(sed -n 1p "$T/out.txt")" "$FIRST" "브랜치: 고른 브랜치의 결과 파일을 대조했다"
assert_eq "$(jraw --roadmap "$RM" --job E1 --result implement-plan-2-1.md)" "3" "브랜치: 계획 2 는 둘째 브랜치 — 그 브랜치가 없으면 3"
assert_contains "$(cat "$T/out.txt")" "feature/tm-e1b" "브랜치: 없는 브랜치의 이름을 댄다"
assert_eq "$(jraw --roadmap "$RM" --job E1 --result implement-plan-3-1.md)" "2" "브랜치: 블록에 없는 계획 번호의 브랜치 — 2"
assert_contains "$(cat "$T/out.txt")" "계획 3" "브랜치: 그 사유"
assert_eq "$(jraw --roadmap "$RM" --job E1 --branch feature/tm-e1)" "2" "사용법: --result 없음 → 2"
assert_contains "$(cat "$T/out.txt")" "required: --result" "사용법: --result 가 없다고 말한다"
assert_eq "$(jraw --roadmap "$RM" --job fix-typo --result implement-1.md)" "2" "사용법: 블록이 아닌 과제에 --branch 없음 → 2"
assert_contains "$(cat "$T/out.txt")" "--branch" "사용법: --branch 가 필요하다고 말한다"
assert_eq "$(jraw --roadmap "$RM" --job "../x" --branch feature/tm-e1 --result implement-plan-1-1.md)" "2" "사용법: 과제 이름 꼴이 아니면 2"
assert_contains "$(cat "$T/out.txt")" "사용법 오류 — 작업 이름은" "사용법: 과제 이름 사유"
assert_eq "$(jraw --roadmap "$RM" --job E1 --branch feature/tm-e1 --result implement-plan-1-1.md --date 2026-13-01)" "2" "사용법: 날짜 꼴이 아니면 2"
assert_contains "$(cat "$T/out.txt")" "--date" "사용법: 날짜 사유"
assert_eq "$(jraw --roadmap docs/tv/brief.md --job E1 --branch feature/tm-e1 --result implement-plan-1-1.md)" "2" "사용법: 로드맵 자리가 아니면 2"
assert_contains "$(cat "$T/out.txt")" "사용법 오류 — 로드맵 폴더(" "사용법: 로드맵 자리 사유"
put "${RD}old/roadmap.md" "$(printf -- '---\ntype: roadmap\nsource_brief: docs/tv/brief.md\n---\n\n# 옛 형식 대조 픽스처\n\n## 에픽\n')"
g commit -qm "옛 형식 로드맵" && g push -q origin main && g fetch -q origin
assert_eq "$(jraw --roadmap "${RD}old/roadmap.md" --job E1 --branch feature/tm-e1 --result implement-plan-1-1.md)" "2" "사용법: team 형식이 아닌 로드맵 → 2"
assert_contains "$(cat "$T/out.txt")" "team 형식" "사용법: team 형식이 아니라고 말한다"
assert_eq "$(jraw --roadmap "${RD}none/roadmap.md" --job E1 --branch feature/tm-e1 --result implement-plan-1-1.md)" "3" "검사 불가: 기본 브랜치에 로드맵이 없으면 3"
assert_contains "$(cat "$T/out.txt")" "기본 브랜치에 로드맵이 없다" "검사 불가: 로드맵 없음 사유"
assert_eq "$(jr no/such-branch implement-plan-1-1.md)" "3" "검사 불가: 브랜치가 로컬에도 origin 에도 없으면 3"
assert_contains "$(cat "$T/out.txt")" "no/such-branch" "검사 불가: 그 브랜치 이름을 댄다"
g remote set-head origin -d
assert_eq "$(jr feature/tm-e1 implement-plan-1-1.md)" "3" "검사 불가: 기본 브랜치(origin/HEAD)를 모르면 3"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — implement-plan-1-1.md" "검사 불가: 기본 브랜치를 모를 때의 첫 줄"
assert_contains "$(sed -n 2p "$T/out.txt")" "검사 불가 사유: 기본 브랜치를 알 수 없다 — origin/HEAD 가 없다" "검사 불가: 기본 브랜치를 모를 때의 사유"
g remote set-head origin main
mkdir "$T/gone"   # 부른 자리의 폴더가 지워져 스크립트 안에서 예외가 난다
assert_eq "$(cd "$T/gone" && rmdir "$T/gone" && python3 "$JRC" check --roadmap "$RM" --job E1 --result implement-plan-1-1.md > "$T/out.txt" 2>&1; echo $?)" "3" "검사 불가: 내부 오류도 3"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — implement-plan-1-1.md" "검사 불가: 내부 오류의 첫 줄"
assert_contains "$(sed -n 2p "$T/out.txt")" "검사 불가 사유: 내부 오류 FileNotFoundError" "검사 불가: 내부 오류의 사유"

# ── Git.names · Git.touched · result_names · newest ──────────────────────────
pyq() {  # pyq <파이썬 식> — git · team · JR · rs 를 두고 식을 출력한다. 식은 이 테스트가 쓴 고정 문자열뿐이다
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import roadmap_status as rs, job_results as JR, team_layout as L
git = rs.Git(sys.argv[2]); team = L.team_from_roadmap(sys.argv[3], sys.argv[4])
print(eval(sys.argv[5]))' "$S" "$W/${AT:-}" "$RD" "$RM" "$1")
}
g checkout -q -b names main
for f in BLOCKED.md implement-plan-1-1.md implement-plan-1-3.md implement-plan-2-1.md review-1.md; do put "$TM/jobs/E3/results/$f" "이름만 보는 픽스처"; done
g commit -qm "결과 폴더 이름들" && NAMES="$(g rev-parse HEAD)" && g checkout -q main
export NAMES
assert_eq "$(pyq 'JR.check_result(git, git.commit("v/newer"), team, "E1", "implement-plan-1-1.md", newer_ok=True).problems')" "[]" "대조: newer_ok=True 면 「더 새 시도」 사유가 없다(newer)"
assert_contains "$(pyq 'JR.check_result(git, git.commit("v/newer"), team, "E1", "implement-plan-1-1.md").problems')" "더 새 시도 implement-plan-1-2.md" "대조: newer_ok 없이는 그 사유가 있다(양성 대조)"
assert_contains "$(pyq 'JR.check_result(git, git.commit("v/no-end"), team, "E1", "implement-plan-1-1.md", newer_ok=True).problems')" "끝 줄이 없다" "대조: newer_ok=True 여도 다른 사유는 그대로다"
assert_eq "$(pyq 'git.names(__import__("os").environ["NAMES"], team.results("E3"))')" "['.gitkeep', 'BLOCKED.md', 'implement-plan-1-1.md', 'implement-plan-1-3.md', 'implement-plan-2-1.md', 'review-1.md']" "Git.names: 폴더 바로 아래 이름들(정렬)"
assert_eq "$(pyq 'git.names("main", team.results("E9"))')" "[]" "Git.names: 없는 폴더는 []"
assert_eq "$(pyq '(git.names("f" * 40, team.results("E3")), len(git.failures))')" "(None, 1)" "Git.names: git 이 실패하면 None 과 failures"
assert_eq "$(pyq 'JR.result_names(git, __import__("os").environ["NAMES"], team, "E3")')" "['implement-plan-1-1.md', 'implement-plan-1-3.md', 'implement-plan-2-1.md', 'review-1.md']" "result_names: 막힘 파일 · .gitkeep 은 들지 않는다"
NM="['implement-plan-1-1.md', 'implement-plan-1-3.md', 'implement-plan-2-1.md', 'review-1.md']"
assert_eq "$(pyq "JR.newest(${NM}, L.STAGES[2], 1)")" "implement-plan-1-3.md" "newest: 같은 단계 · 같은 계획의 가장 큰 시도"
assert_eq "$(pyq "JR.newest(${NM}, L.STAGES[2], None)")" "None" "newest: 계획 번호 없는 이름이 없으면 None"
assert_eq "$(pyq "JR.newest(${NM}, L.STAGES[3], None)")" "review-1.md" "newest: 계획 번호 없는 이름"
assert_eq "$(pyq 'JR.result_names(git, "f" * 40, team, "E3")')" "None" "result_names: 폴더를 못 읽으면 None"
assert_eq "$(pyq '(git.touched("f" * 40, [], []), len(git.failures))')" "([], 0)" "Git.touched: 볼 자리가 비면 git 을 부르지 않고 []"
assert_eq "$(pyq '(git.touched("f" * 40, [], ["src/e1/"]), len(git.failures))')" "(None, 1)" "Git.touched: git 이 실패하면 None 과 failures"
assert_eq "$(pyq 'git.touched("feature/tm-e1", ["main"], ["src/e1/", team.design("E1")])')" "['$TM/jobs/E1/design.md', 'src/e1/a.txt']" "Git.touched: 볼 자리 아래 바뀐 파일(정렬)"
assert_eq "$(AT=docs/tv pyq 'git.touched("feature/tm-e1", ["main"], ["src/e1/", team.design("E1")])')" "['$TM/jobs/E1/design.md', 'src/e1/a.txt']" "Git.touched: 하위 폴더에서 불러도 레포 뿌리 기준으로 같은 파일"
assert_eq "$(pyq 'JR.plan_scope(None, ["AC1", "AC2"])')" "['AC1', 'AC2']" "plan_scope: 계획 글이 없으면 전부"
assert_eq "$(pyq 'JR.plan_scope("# p\n\nAC1 머리 밖\n\n### Task 1: x\n\nAC3 · AC2 · AC7\n", ["AC1", "AC2", "AC3"])')" "['AC2', 'AC3']" "plan_scope: task 절의 AC 가운데 설계에 있는 것(설계의 차례)"

# ── receipt — 받음 줄 다시 계산 (단계 계산 없이 닿는 갈래 · 나머지는 Task 7 의 「받음:」) ─
rcpt() {  # rcpt <끝 ref> <받음 줄…> — E1 INTENT.md 에 줄들을 더한 글로 receipt 를 부르고 「상태|알림 / …|가장 새 이름」 을 낸다
  local tip="$1"; shift
  (cd "$W" && python3 - "$S" "$W/${AT:-}" "$RD" "$RM" "$tip" "$@" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import roadmap_status as rs, job_results as JR, team_layout as L, team_files as F
import os
git = rs.Git(sys.argv[2]); team = L.team_from_roadmap(sys.argv[3], sys.argv[4])
main = git.commit("origin/main"); tip = git.commit(sys.argv[5]) or sys.argv[5]
text = git.blob(main, team.intent("E1"))
for line in sys.argv[6:]:
    text = F.append_decision(text, line) if F.decision_problem(line) is None else text.rstrip("\n") + "\n" + line + "\n"
state, notes, latest = JR.receipt(git, None if os.environ.get("NOMAIN") else main, tip, team, "E1", text, L.STAGES[2], 1, ["src/e1/"], [])
print("%s|%s|%s" % (state, " / ".join(notes), latest))
PY
  )
}
NOSUCH="ffffffffffffffffffffffffffffffffffffffff"   # 없는 커밋
LINE_GOOD="- 결과 받음 · 2026-11-20 · 「implement-plan-1-1.md · $CODE · ${FIRST}」"
LINE_OTHER="- 결과 받음 · 2026-11-19 · 「implement-plan-1-1.md · $OTHER · ${FIRST}」"
assert_eq "$(rcpt feature/tm-e1)" "없음||implement-plan-1-1.md" "받음: 받음 줄 없음 — 없음"
assert_eq "$(rcpt main "$LINE_GOOD")" "없음||None" "받음: 결과 파일이 없으면 받음 줄이 있어도 없음"
assert_eq "$(rcpt "$NOSUCH" "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: 결과 폴더를 읽지 못했다|None" "받음: 결과 폴더를 못 읽으면 세지 않음"
assert_eq "$(rcpt feature/tm-e1 "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 대조를 통과한 받음 줄 — 받음(RECEIVED)"
assert_eq "$(rcpt feature/tm-e1 "$LINE_OTHER" "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 받음 줄 둘이면 뒤의 것이 이긴다(뒤가 맞는 줄)"
assert_eq "$(rcpt feature/tm-e1 "$LINE_GOOD" "$LINE_OTHER" | cut -d'|' -f1)" "세지 않음" "받음: 받음 줄 둘이면 뒤의 것이 이긴다(뒤가 틀린 줄)"
assert_contains "$(rcpt feature/tm-e1 "$LINE_OTHER")" "받음 줄을 세지 않았다: implement-plan-1-1.md — " "받음: 받음 커밋 ≠ head — 세지 않음"
assert_eq "$(rcpt feature/tm-e1 "$LINE_OTHER" | cut -d'|' -f1)" "세지 않음" "받음: 받음 커밋 ≠ head 의 상태"
assert_eq "$(rcpt v/no-end "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 끝 줄이 없다 — 아직 도는 중이다|implement-plan-1-1.md" "받음: 대조 불통 — 세지 않음과 첫 사유"
assert_eq "$(rcpt v/newer "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — 더 새 시도 implement-plan-1-2.md 가 있다|implement-plan-1-2.md" "받음: 더 새 시도 — 낡음"
assert_eq "$(rcpt feature/tm-e1 "- 결과 받음 · 2026-11-20 · 받았다" | cut -d'|' -f1,2)" "없음|받음 줄을 세지 않았다: 꼴이 깨졌다 — - 결과 받음 · 2026-11-20 · 받았다" "받음: 꼴이 깨진 받음 줄은 알리고 세지 않는다"
assert_eq "$(rcpt feature/tm-e1 "- 결과 받음 · 2026-11-20 · 「implement-plan-2-1.md · $CODE · x」" | cut -d'|' -f1)" "없음" "받음: 다른 계획의 받음 줄은 보지 않는다"
assert_eq "$(rcpt feature/tm-e1 "$LINE_GOOD" "- 결과 받음 · 2026-11-21 · 「implement-plan-2-1.md · $OTHER · x」")" "받음||implement-plan-1-1.md" "받음: 맞는 줄 뒤에 다른 계획의 받음 줄이 와도 그 결과 파일의 마지막 줄을 쓴다"
assert_eq "$(rcpt v/result-dir "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 파일이 아닌 경로다(블롭이 아니다): $R1|implement-plan-1-1.md" "받음: 결과 파일 자리가 폴더면 죽지 않고 세지 않음"
assert_eq "$(rcpt v/design-dir "$LINE_GOOD" | cut -d'|' -f1)" "세지 않음" "받음: 설계문서 자리가 폴더면 세지 않음"
variant "$GOOD" code-after put src/e1/b.txt "받은 뒤의 코드" || no "변이 브랜치 code-after 를 만들지 못했다"
assert_eq "$(rcpt v/code-after "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/b.txt|implement-plan-1-1.md" "받음: head 뒤 고칠 자리 변경 — 낡음"
assert_eq "$(AT=docs/tv rcpt v/code-after "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/b.txt|implement-plan-1-1.md" "받음: 하위 폴더에서 불러도 고칠 자리 변경을 본다"
assert_eq "$(GIT_LITERAL_PATHSPECS=1 rcpt v/code-after "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/b.txt|implement-plan-1-1.md" "받음: 환경에 GIT_LITERAL_PATHSPECS=1 이 있어도 받은 뒤 바뀜을 본다"
assert_eq "$(GIT_LITERAL_PATHSPECS=1 pyq 'git.touched("v/code-after", ["feature/tm-e1", "main"], ["src/e1/"])')" "['src/e1/b.txt']" "Git.touched: GIT_LITERAL_PATHSPECS=1 이어도 :(top,literal) 이 그 경로를 본다"
assert_eq "$(GIT_ICASE_PATHSPECS=1 pyq 'git.touched("v/code-after", ["feature/tm-e1", "main"], ["SRC/E1/"])')" "[]" "Git.touched: GIT_ICASE_PATHSPECS=1 이어도 글자 그대로(대소문자가 다른 경로는 보지 않는다)"
assert_eq "$(pyq 'git.touched("v/code-after", ["feature/tm-e1", "main"], ["src/e1/"])')" "['src/e1/b.txt']" "Git.touched: 양성 대조 — 변수 없이 같은 호출이 그 파일을 본다"
assert_eq "$(GIT_LITERAL_PATHSPECS=1 pyq 'git.env.get("GIT_LITERAL_PATHSPECS")')" "1" "Git.touched 의 환경만 끈다 — Git.env 에는 그 변수가 그대로다"
assert_eq "$(NOMAIN=1 rcpt v/code-after "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 기본 브랜치를 몰라 받은 뒤의 변경을 가르지 못했다|implement-plan-1-1.md" "받음: 기본 브랜치를 모르면 받은 뒤의 변경을 세지 않고 세지 않음"
design_more() { python3 -c 'import sys; p = sys.argv[1]; t = open(p, encoding="utf-8").read(); i = t.index("\n# ") + 1; j = t.index("\n", i) + 1; open(p, "w", encoding="utf-8").write(t[:j] + "\n받은 뒤 설계 본문에 더한 문단\n" + t[j:])' "$W/$TM/jobs/E1/design.md"; }   # 제목 줄 바로 아래 = 본문(미룸 절이 아니다 — K13)
variant "$GOOD" design-after design_more || no "변이 브랜치 design-after 를 만들지 못했다"
STUBG='type("G", (), {"blob": lambda s, r, p: None, "absent": lambda s, r, p: ABS, "run": lambda s, *a: (128, "")})()'
assert_eq "$(pyq "JR._same_since($(printf '%s' "$STUBG" | sed 's/ABS/False/'), 'h', 't', 'src/e1/x.txt', '$TM/jobs/E1/', '$TM/jobs/E1/design.md')")" "False" "_same_since: 양쪽을 다 읽지 못하고 부재도 확인되지 않으면 다르다(낡음)"
assert_eq "$(pyq "JR._same_since($(printf '%s' "$STUBG" | sed 's/ABS/False/'), 'h', 't', '$TM/jobs/E1/design.md', '$TM/jobs/E1/', '$TM/jobs/E1/design.md')")" "False" "_same_since: 본문 파일도 양쪽을 읽지 못하고 부재가 확인되지 않으면 다르다"
assert_eq "$(pyq "JR._same_since($(printf '%s' "$STUBG" | sed 's/ABS/True/'), 'h', 't', 'src/e1/x.txt', '$TM/jobs/E1/', '$TM/jobs/E1/design.md')")" "True" "_same_since: 양성 대조 — 양쪽 다 부재가 확인되면 같다"
assert_eq "$(rcpt v/design-after "$LINE_GOOD" | cut -d'|' -f1,2)" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — $TM/jobs/E1/design.md" "받음: design.md 변경 — 낡음"
plan_more() { printf '\n받은 뒤 계획에 더한 문단\n' >> "$W/$TM/jobs/E1/plan-1.md"; }
variant "$GOOD" plan-after plan_more || no "변이 브랜치 plan-after 를 만들지 못했다"
assert_eq "$(rcpt v/plan-after "$LINE_GOOD" | cut -d'|' -f1,2)" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — $TM/jobs/E1/plan-1.md" "받음: 계획 파일 변경 — 낡음"
# 받음 견줌의 빈 행 (a12.6a – c — AC29)
code_gone() { g rm -q -- src/e1/a.txt; }
variant "$GOOD" code-gone code_gone || no "변이 브랜치 code-gone 을 만들지 못했다"
assert_eq "$(rcpt v/code-gone "$LINE_GOOD")" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/a.txt|implement-plan-1-1.md" "받음: 받은 head 에 있던 고칠 자리 파일이 지금 끝에 없다 — 낡음(한쪽만 없음)"
g checkout -q -b v/bin-a "$GOOD" && printf '\000\001\002' > "$W/src/e1/bin.dat" && g add -- src/e1/bin.dat && g commit -qm "바이너리" \
  && g checkout -q -b v/bin-b && printf '\000\001\003' > "$W/src/e1/bin.dat" && g add -- src/e1/bin.dat && g commit -qm "바이너리 바뀜" && g checkout -q main \
  || no "변이 브랜치 bin-a · bin-b 를 만들지 못했다"
g checkout -q -b v/link-a "$GOOD" && g update-index --add --cacheinfo "160000,$CODE,src/e1/sub" && g commit -qm "깃링크" \
  && g checkout -q -b v/link-b && g update-index --cacheinfo "160000,$OTHER,src/e1/sub" && g commit -qm "깃링크 바뀜" && g checkout -q main \
  || no "변이 브랜치 link-a · link-b 를 만들지 못했다"
same() { pyq "JR._same_since(git, '$1', '$2', '$3', '$TM/jobs/E1/', '$TM/jobs/E1/design.md')"; }   # same <받은 쪽> <지금 쪽> <경로>
assert_eq "$(same v/bin-a v/bin-b src/e1/bin.dat) $(same v/bin-a v/bin-a src/e1/bin.dat)" "False True" "_same_since: 바이너리는 객체 번호로 견준다(바뀜 · 같음)"
assert_eq "$(same v/link-a v/link-b src/e1/sub) $(same v/link-a v/link-a src/e1/sub)" "False True" "_same_since: 깃링크는 객체 번호로 견준다(바뀜 · 같음)"
assert_eq "$(same "$GOOD" v/bin-a src/e1/bin.dat) $(same v/bin-a "$GOOD" src/e1/bin.dat)" "False False" "_same_since: 한쪽에만 있으면 다르다(양쪽 방향)"
# 블록의 산출물 — 마크다운이면 기록 절을 뺀 본문으로, 그 밖의 파일은 객체 번호로 견준다
osame() { pyq "JR._same_since(git, '$1', '$2', '$3', '$TM/jobs/E2/', '$TM/jobs/E2/design.md', ['docs/out.md', 'docs/out.txt', 'docs/bin.md', 'docs/set/'])"; }   # osame <받은 쪽> <지금 쪽> <경로>
OUT_DOC="$(printf '# 조사\n\n본문 한 줄\n\n## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|')"
OUT_ROW="$(printf '%s\n| 넘길 일 | 이유 | E3 |' "$OUT_DOC")"
OUT_FILES="docs/out.md docs/out.txt docs/other.md docs/set/a.md docs/set/a.txt"
outs() { local f; for f in $OUT_FILES; do put "$f" "$1" || return 1; done; }
variant "$GOOD" out-a outs "$OUT_DOC" || no "변이 브랜치 out-a 를 만들지 못했다"
variant v/out-a out-defer outs "$OUT_ROW" || no "변이 브랜치 out-defer 를 만들지 못했다"
variant v/out-a out-body outs "${OUT_DOC/본문 한 줄/본문 다른 줄}" || no "변이 브랜치 out-body 를 만들지 못했다"
variant v/out-a out-both outs "${OUT_ROW/본문 한 줄/본문 다른 줄}" || no "변이 브랜치 out-both 를 만들지 못했다"
oall() { local f; for f in $OUT_FILES; do printf '%s ' "$(osame v/out-a "v/$1" "$f")"; done; }   # oall <지금 쪽> — OUT_FILES 차례의 답
assert_eq "$(oall out-a)" "True True True True True " "_same_since 산출물: 바뀌지 않았으면 모두 같다(양성 대조)"
assert_eq "$(oall out-defer)" "True False False True False " "_same_since 산출물: 미룸 절만 고치면 산출물인 마크다운(산출물 폴더 아래도)만 같다 — 마크다운이 아닌 산출물과 블록에 없는 마크다운은 다르다"
assert_eq "$(oall out-body)" "False False False False False " "_same_since 산출물: 본문을 고치면 다르다"
assert_eq "$(oall out-both)" "False False False False False " "_same_since 산출물: 미룸과 본문을 함께 고치면 다르다"
bytes_md() { mkdir -p "$W/docs" && printf "$1" > "$W/docs/bin.md"; }
variant "$GOOD" outbin-a bytes_md '본문 \377\n' || no "변이 브랜치 outbin-a 를 만들지 못했다"
variant v/outbin-a outbin-b bytes_md '본문 \376\n' || no "변이 브랜치 outbin-b 를 만들지 못했다"
assert_eq "$(osame v/outbin-a v/outbin-b docs/bin.md) $(osame v/outbin-a v/outbin-a docs/bin.md)" "False True" "_same_since 산출물: UTF-8 로 읽히지 않는 바이트가 다르면 다르다"
assert_eq "$(osame "$GOOD" v/out-a docs/out.md) $(osame v/out-a "$GOOD" docs/out.md)" "False False" "_same_since 산출물: 한쪽에만 있으면 다르다"
plan_tail() { printf '\n\n' >> "$W/$TM/jobs/E1/plan-1.md"; }
design_tail() { printf '\n' >> "$W/$TM/jobs/E1/design.md"; }
variant "$GOOD" plan-tail plan_tail || no "변이 브랜치 plan-tail 을 만들지 못했다"
variant "$GOOD" design-tail design_tail || no "변이 브랜치 design-tail 을 만들지 못했다"
assert_eq "$(rcpt v/plan-tail "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 계획 파일의 끝 빈 줄만 다르면 받음 그대로"
assert_eq "$(rcpt v/design-tail "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 설계 파일의 끝 빈 줄만 다르면 받음 그대로"
design_defer() { printf '| 새로 미룬 것 | 이유 하나 | #1 |\n' >> "$W/$TM/jobs/E1/design.md"; }
variant "$GOOD" design-defer design_defer || no "변이 브랜치 design-defer 를 만들지 못했다"
assert_eq "$(rcpt v/design-defer "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 설계 파일의 본문 밖(미룸 절)만 바뀌면 받음 그대로"
variant "$GOOD" intent-after decide E1 "- 결정 · 2026-11-21 · 「받은 뒤 결정 한 줄」" || no "변이 브랜치 intent-after 를 만들지 못했다"
variant v/intent-after review-after put "$TM/jobs/E1/results/review-1.md" "검수 결과" || no "변이 브랜치 review-after 를 만들지 못했다"
assert_eq "$(rcpt v/review-after "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: INTENT.md · 결과 파일만 바뀌면 받음 그대로"
many() { local i; for i in 1 2 3 4 5 6 7; do put "src/e1/m$i.txt" "많이 $i" || return 1; done; }
variant "$GOOD" many-after many || no "변이 브랜치 many-after 를 만들지 못했다"
assert_eq "$(rcpt v/many-after "$LINE_GOOD" | cut -d'|' -f2)" "받은 뒤 바뀜: implement-plan-1-1.md — src/e1/m1.txt · src/e1/m2.txt · src/e1/m3.txt · src/e1/m4.txt · src/e1/m5.txt 외 2개" "받음: 바뀐 파일은 다섯까지 · 외 n개"
put src/e1/z.txt "기본 브랜치가 고친 고칠 자리" && g commit -qm "기본 브랜치에서 E1 자리" && g push -q origin main && g fetch -q origin
g checkout -q -b v/merged "$GOOD" && g merge -q --no-ff --no-edit main && g checkout -q main
assert_eq "$(rcpt v/merged "$LINE_GOOD")" "받음||implement-plan-1-1.md" "받음: 기본 브랜치를 합친 merge 뿐이면 받음 그대로(Review Focus 4)"
g checkout -q -b e2side main && put src/e1/q.txt "다른 에픽이 머지 전에 고친 자리" && g commit -qm "다른 에픽" && g checkout -q main
g checkout -q -b v/epic-merge "$GOOD" && g merge -q --no-ff --no-edit e2side && g checkout -q main
assert_eq "$(rcpt v/epic-merge "$LINE_GOOD" | cut -d'|' -f1,2)" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/q.txt" "받음: 기본 브랜치에 없는 다른 브랜치를 합친 변경은 받은 뒤 바뀜이다(Q6)"
g checkout -q -b v/merge-hand "$GOOD" && g merge -q --no-ff --no-commit main && put src/e1/h.txt "merge 안에서 손으로 고친 고칠 자리" && g commit -qm "merge 안 손 고침" && g checkout -q main
assert_eq "$(rcpt v/merge-hand "$LINE_GOOD" | cut -d'|' -f1,2)" "낡음|받은 뒤 바뀜: implement-plan-1-1.md — src/e1/h.txt" "AC7 받음: merge 안에서 고칠 자리를 손으로 고치면 받은 뒤 바뀜(b5)"
ro_objects() { chmod -R a-w "$W/.git/objects"; }; rw_objects() { chmod -R u+w "$W/.git/objects"; }
trap 'rw_objects; rm -rf "$T"' EXIT
ro_objects
RO_ERR="$(cd "$W" && git log --diff-merges=remerge -1 --format= --name-only v/merge-hand 2>&1 >/dev/null)"
assert_contains "$RO_ERR" "unable to create temporary object directory" "픽스처: 쓰지 못하는 .git/objects 가 remerge 를 실제로 실패시킨다(root 면 여기서 드러난다)"
assert_eq "$(rcpt v/merge-hand "$LINE_GOOD" | cut -d'|' -f1,2)" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 받은 뒤의 변경을 읽지 못했다" "받음: remerge 가 임시 객체 폴더를 못 만들어 rc 0 · 빈 출력이어도 받음이 아니라 읽지 못함"
rw_objects


# ── 지킬 파일 셋 (c1 · AC7) ─────────────────────────────────────────────────
# 그 팀의 RULES.md · 공통 HANDBOOK.md 사본과 그 틀 · 같은 팀의 다른 과제 폴더 · 자기 INTENT.md 의 결정 기록 밖 칸과 결정 기록 앞 줄.
JOB=E1
I1="$TM/jobs/E1/INTENT.md"
PNAME="$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["name"])' "$ROOT/plugins/spec-distill/.claude-plugin/plugin.json")"
TPL="tools/$PNAME/templates/team/HANDBOOK.md"   # 공통 규칙 파일 틀 꼴의 자리 — `<플러그인 이름>/templates/team/HANDBOOK.md` 로 끝난다
addline() { printf '%s\n' "$2" >> "$W/$1" && g add -- "$1"; }   # addline <경로> <줄> — 끝에 한 줄을 더하고 add 한다
swap() {  # swap <경로> <옛 글> <새 글> — 그 파일에서 옛 글 하나를 새 글로 바꾸고 add 한다(옛 글이 없으면 실패)
  python3 - "$W/$1" "$2" "$3" <<'PY' && g add -- "$1"
import sys
p, old, new = sys.argv[1:4]
t = open(p, encoding="utf-8", newline="").read()
if old not in t:
    sys.exit("없는 글: " + old)
open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new, 1))
PY
}
goal_to() {  # goal_to <과제> <새 목표> — 그 과제 INTENT.md 의 목표 칸 글을 바꾸고 add 한다
  python3 - "$W/$TM/jobs/$1/INTENT.md" "$2" <<'PY' && g add -- "$TM/jobs/$1/INTENT.md"
import sys
p, new = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8", newline="").read()
a = t.index("## 목표\n\n") + len("## 목표\n\n")
b = t.index("\n\n## 지시 원문", a)
open(p, "w", encoding="utf-8", newline="").write(t[:a] + new + t[b:])
PY
}
goal_decided() { goal_to E1 "재분해 뒤 고친 목표" && decide E1 "- 결정 · 2026-11-29 · 「재분해 뒤 목표 고침」" && g add -- "$I1"; }
calm() {  # calm <브랜치> <라벨> [결과 파일 이름] — 받는 짝: rc 0 이고 지킬 파일 · 다른 과제 폴더 글이 없다
  assert_eq "$(jr "$1" "${3:-implement-plan-1-1.md}")" "0" "AC7 지킬: $2 — rc 0"
  assert_not_contains "$(cat "$T/out.txt")" "지킬 파일" "AC7 지킬: $2 — 「지킬 파일」 글 없음"
  assert_not_contains "$(cat "$T/out.txt")" "다른 과제 폴더" "AC7 지킬: $2 — 「다른 과제 폴더」 글 없음"
}

# 갈라진 뒤 과제 브랜치의 커밋 하나
variant "$GOOD" g-rules addline "$TM/RULES.md" "- 담당자가 더한 규칙" || no "변이 브랜치 g-rules 를 만들지 못했다"
reject g-rules "지킬 파일 $TM/RULES.md 를 과제 브랜치에서 고쳤다(커밋 " "AC7 지킬: 규칙 파일 고침"
# 받음 줄을 다시 셀 때도 지킬 파일 셋을 본다 — 받은 뒤(head 뒤) 지킬 파일을 고친 커밋이 있으면 받음으로 세지 않는다
assert_eq "$(rcpt v/g-rules "$LINE_GOOD" | cut -d'|' -f1)" "세지 않음" "AC7 받음: 받은 뒤 규칙 파일을 고친 커밋 — 세지 않음"
assert_contains "$(rcpt v/g-rules "$LINE_GOOD" | cut -d'|' -f2)" "받음 줄을 세지 않았다: implement-plan-1-1.md — 지킬 파일 $TM/RULES.md 를 과제 브랜치에서 고쳤다(커밋 " "AC7 받음: 받은 뒤 규칙 파일 고침 — 사유가 지킬 파일을 댄다"
variant "$GOOD" g-goal-after goal_to E1 "받은 뒤 고친 목표" || no "변이 브랜치 g-goal-after 를 만들지 못했다"
assert_contains "$(rcpt v/g-goal-after "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 과제 파일 $I1 의 목표 칸을 커밋 " "AC7 받음: 받은 뒤 자기 과제 파일의 목표를 결정 줄 없이 고침 — 세지 않음"
assert_eq "$(rcpt v/intent-after "$LINE_GOOD")" "받음||implement-plan-1-1.md" "AC7 받음: 양성 짝 — 받은 뒤 결정 기록 끝에 덧붙이기만 하면 받음 그대로"
variant "$GOOD" g-other addline "$TM/jobs/E2/INTENT.md" "- 결정 · 2026-11-29 · 「남의 과제에 쓴 줄」" || no "변이 브랜치 g-other 를 만들지 못했다"
reject g-other "다른 과제 폴더의 $TM/jobs/E2/INTENT.md 를 과제 브랜치에서 바꿨다" "AC7 지킬: 다른 과제 폴더 고침"
assert_contains "$(cat "$T/out.txt")" "과제 브랜치 밖" "AC7 지킬: 다른 과제 폴더 고침 — 과제 브랜치 밖에서 하라고 말한다"
variant "$GOOD" g-new-job put "$TM/jobs/E9/INTENT.md" "재분해를 과제 브랜치에서 돌려 생긴 과제 파일" || no "변이 브랜치 g-new-job 을 만들지 못했다"
reject g-new-job "다른 과제 폴더의 $TM/jobs/E9/INTENT.md" "AC7 지킬: 다른 과제 폴더를 새로 만듦(재분해를 과제 브랜치에서)"
variant "$GOOD" g-handbook addline "${RD}HANDBOOK.md" "- 담당자가 더한 공통 규칙" || no "변이 브랜치 g-handbook 을 만들지 못했다"
reject g-handbook "지킬 파일 ${RD}HANDBOOK.md 를 과제 브랜치에서 고쳤다" "AC7 지킬: 공통 규칙 파일 사본 고침"
assert_contains "$(cat "$T/out.txt")" "과제 브랜치 밖에서 한다" "AC7 지킬: 공통 규칙 파일 사본 고침 — 과제 브랜치 밖에서 하라고 말한다"
variant "$GOOD" g-other-team put "${RD}tm2/RULES.md" "# 다른 팀의 규칙" || no "변이 브랜치 g-other-team 을 만들지 못했다"
calm v/g-other-team "다른 팀 폴더의 RULES.md 고침은 보지 않는다"

# 자기 과제 파일
variant "$GOOD" g-goal goal_to E1 "담당자가 고친 목표" || no "변이 브랜치 g-goal 을 만들지 못했다"
reject g-goal "과제 파일 $I1 의 목표 칸을 커밋 " "AC7 지킬: 목표 칸을 결정 줄 없이 고침"
assert_contains "$(cat "$T/out.txt")" '`결정` 줄 없이' "AC7 지킬: 목표 칸 고침 — 결정 줄을 함께 커밋하라고 말한다"
variant "$GOOD" g-goal-decided goal_decided || no "변이 브랜치 g-goal-decided 를 만들지 못했다"
assert_eq "$(jr v/g-goal-decided implement-plan-1-1.md)" "0" "AC7 지킬: 목표 칸 고침 + 같은 커밋의 결정 줄 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 $(g rev-parse --short=8 v/g-goal-decided) 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC7 지킬: 목표 칸 고침 + 결정 줄 — 그 커밋이 알림 줄로 나온다"
variant "$GOOD" g-append decide E1 "- 결정 · 2026-11-29 · 「덧붙인 결정」" || no "변이 브랜치 g-append 를 만들지 못했다"
calm v/g-append "결정 기록 끝에 덧붙이기만"
assert_not_contains "$(cat "$T/out.txt")" "알림: 과제 파일" "AC7 지킬: 결정 기록 끝에 덧붙이기만 — 과제 파일 알림도 없다"
said_files() { put "$TM/jobs/E1/said.md" "# E1 의 사용자 말" && put "$TM/jobs/E1/said-table.md" "# E1 의 쓴 자리 표"; }
variant "$GOOD" g-said said_files || no "변이 브랜치 g-said 를 만들지 못했다"
calm v/g-said "자기 과제 폴더의 하신 말 파일과 쓴 자리 표를 더함"
assert_eq "$(rcpt v/g-said "$LINE_GOOD")" "받음||implement-plan-1-1.md" "AC7 받음: 받은 뒤 자기 과제 폴더의 하신 말 파일과 쓴 자리 표를 더함 — 받음 그대로"

# 되돌림 — 남은 변경이 없으면 받고 알린다
g checkout -q -b v/g-back "$GOOD" && addline "$TM/RULES.md" "- 잠깐 바꾼 규칙" && g commit -qm "규칙 고침" && BX="$(g rev-parse HEAD)" \
  && g checkout -q "$BX~1" -- "$TM/RULES.md" && g commit -qm "규칙 되돌림" && BY="$(g rev-parse HEAD)" && g checkout -q main || no "변이 브랜치 g-back 을 만들지 못했다"
assert_eq "$(jr v/g-back implement-plan-1-1.md)" "0" "AC7 지킬: 규칙 고침 뒤 되돌린 커밋 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 지킬 파일 $TM/RULES.md 를 커밋 ${BX:0:8} 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 ${BY:0:8}) — 받았다" "AC7 지킬: 되돌림 — 건드린 커밋과 되돌린 커밋이 알림 줄로 나온다"
g checkout -q -b v/g-half "$GOOD" && addline "$TM/RULES.md" "- 첫 고침" && addline "$TM/RULES.md" "- 둘째 고침" && g commit -qm "규칙 두 줄 고침" && HX="$(g rev-parse HEAD)" \
  && g show "$HX~1:$TM/RULES.md" > "$W/$TM/RULES.md" && addline "$TM/RULES.md" "- 첫 고침" && g commit -qm "한 줄만 되돌림" && g checkout -q main || no "변이 브랜치 g-half 를 만들지 못했다"
reject g-half "그 변경을 되돌리는 커밋을 더한 뒤 다시 대조한다" "AC7 지킬: 규칙 두 줄 고침 뒤 한 줄만 되돌림"
assert_contains "$(cat "$T/out.txt")" "지킬 파일 $TM/RULES.md" "AC7 지킬: 일부만 되돌림 — 그 파일을 댄다"
g checkout -q -b v/g-goal-back "$GOOD" && goal_to E1 "잠깐 고친 목표" && g commit -qm "목표 고침" && GX="$(g rev-parse HEAD)" \
  && g checkout -q "$GX~1" -- "$I1" && g commit -qm "목표 되돌림" && GY="$(g rev-parse HEAD)" && g checkout -q main || no "변이 브랜치 g-goal-back 을 만들지 못했다"
assert_eq "$(jr v/g-goal-back implement-plan-1-1.md)" "0" "AC7 지킬: 목표를 결정 줄 없이 고쳤다가 되돌림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 ${GX:0:8} 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${GY:0:8}) — 받았다" "AC7 지킬: 목표 되돌림 — 두 커밋이 알림 줄로 나온다"

# 단순 작업 — 과제 파일을 처음 더한 커밋이 기준이다
st_job() {  # st_job <이름> [처음 더하는 커밋 전에 돌릴 명령…] — main 에서 fix/<이름> 을 갈라 체크아웃하고 job new → 커밋 → 결정 기록 덧붙임 → 산출물 · 결과 파일 → 흐름 승인 → push
  local name="$1" code; shift
  g checkout -q -b "fix/$name" main || return 1
  printf '단순 작업 하나 — %s\n' "$name" > "$T/said.txt"
  (cd "$W" && python3 "$RW" job new --roadmap "$RM" --name "$name" --branch "fix/$name" --paths "docs/$name.md" --goal "단순 작업 $name" < "$T/said.txt") > "$T/out.txt" 2>&1 || return 1
  g add -- "$TM/jobs/$name" || return 1
  if [ $# -gt 0 ]; then "$@" || return 1; fi
  g commit -qm "과제 폴더 $name" && decide "$name" "- 결정 · 2026-11-29 · 「단순 작업의 결정」" && g add -- "$TM/jobs/$name" && g commit -qm "결정 줄" \
    && put "docs/$name.md" "단순 작업의 글" && g commit -qm "산출물" && code="$(g rev-parse HEAD)" || return 1
  [ "$(sync "$name" implement-1.md --role worker --bundle-at "$(g rev-parse origin/main)" --job-at "$code")" = "0" ] || return 1
  printf '산출물: docs/%s.md\n' "$name" >> "$W/$TM/jobs/$name/results/implement-1.md"
  [ "$(sync "$name" implement-1.md --end "$code")" = "0" ] && g add -- "$TM/jobs/$name" && g commit -qm "결과" \
    && approved "흐름 승인" "$name" - - 2026-11-29 && g push -q origin "fix/$name" && g fetch -q origin && g checkout -q main
}
JOB=st-ok
st_job st-ok || no "단순 작업 st-ok 를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"
calm fix/st-ok "단순 작업 — job new → 커밋 → 결정 기록에 덧붙임(처음 더한 커밋은 고침이 아니다)" implement-1.md
assert_not_contains "$(cat "$T/out.txt")" "알림: 과제 파일" "AC7 지킬: 단순 작업 — 처음 더한 커밋은 칸을 고친 커밋으로도 알리지 않는다"
g checkout -q -b v/st-goal fix/st-ok && goal_to st-ok "처음 더한 뒤 고친 목표" && g commit -qm "목표 고침" && g checkout -q main || no "변이 브랜치 st-goal 을 만들지 못했다"
reject st-goal "과제 파일 $TM/jobs/st-ok/INTENT.md 의 목표 칸을 커밋 " "AC7 지킬: 단순 작업 — 처음 더한 커밋 뒤에 목표를 고침" implement-1.md
# 처음 더한 커밋이 둘 — 갈라진 자리에서 목표를 고친 과제 파일을 따로 더한 커밋(F)을 합쳐 F 쪽으로 풀면, merge 의 부모 차례가 어느 쪽이든 기준을 고르지 않는다
SI="$TM/jobs/st-ok/INTENT.md"
SM="$(g merge-base fix/st-ok main)"
st_fork() {  # st_fork <이름> — 갈라진 자리에서 v/<이름> 을 갈라 fix/st-ok 끝 판의 과제 파일(목표만 고침)을 더해 커밋한다
  g checkout -q -b "v/$1" "$SM" && mkdir -p "$W/$(dirname "$SI")" && g show "fix/st-ok:$SI" > "$W/$SI" && goal_to st-ok "갈라진 자리에서 고친 목표" && g commit -qm "따로 더한 과제 파일"
}
st_fork st-root-f && g checkout -q -b v/st-root1 fix/st-ok && { g merge -q --no-ff --no-commit v/st-root-f > /dev/null 2>&1; g show "v/st-root-f:$SI" > "$W/$SI"; g add -- "$SI"; } \
  && g commit -qm "merge — 따로 더한 쪽으로 풂(첫 부모 = 과제 브랜치)" && g checkout -q main || no "변이 브랜치 st-root1 을 만들지 못했다"
st_fork st-root2 && { g merge -q --no-ff --no-commit fix/st-ok > /dev/null 2>&1; g show "HEAD:$SI" > "$W/$SI"; g add -- "$SI"; } \
  && g commit -qm "merge — 따로 더한 쪽으로 풂(첫 부모 = F)" && g checkout -q main || no "변이 브랜치 st-root2 를 만들지 못했다"
for v in st-root1 st-root2; do
  assert_eq "$(jr "v/$v" implement-1.md)" "3" "AC7 지킬: 단순 작업 — 처음 더한 커밋이 둘($v) — 기준을 고르지 않고 검사 불가 3"
  assert_contains "$(sed -n 2p "$T/out.txt")" "$SI 를 처음 더한 커밋" "AC7 지킬: 처음 더한 커밋이 둘($v) — 사유가 처음 더한 커밋을 댄다"
  assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "AC7 지킬: 처음 더한 커밋이 둘($v) — 받음 줄을 내지 않는다"
done
# 과제 파일을 지웠다가 다시 더함 — 다시 더한 커밋은 처음 더한 커밋의 후손이라 처음 더한 커밋이 기준이다(서로 조상이 아닌 생성 커밋은 위처럼 검사 불가)
g checkout -q -b v/st-restore fix/st-ok && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && SD="$(g rev-parse HEAD)" \
  && g revert --no-edit HEAD > /dev/null && SR="$(g rev-parse HEAD)" && g checkout -q main || no "변이 브랜치 st-restore 를 만들지 못했다"
calm v/st-restore "단순 작업 — 과제 파일을 지웠다가 글자 그대로 되살림(지운 커밋을 git revert)" implement-1.md
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $SI 의 목표 칸을 커밋 ${SD:0:8} 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${SR:0:8}) — 받았다" \
  "AC7 지킬: 단순 작업 — 지웠다가 되살림 — 지운 커밋과 되살린 커밋이 알림 줄로 나온다"
assert_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "AC7 지킬: 단순 작업 — 지웠다가 되살림 — 받음 줄을 낸다"
g checkout -q -b v/st-readd fix/st-ok && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && g show "fix/st-ok:$SI" > "$W/$SI" \
  && goal_to st-ok "다시 더하며 고친 목표" && g commit -qm "목표를 바꿔 다시 더함" && g checkout -q main || no "변이 브랜치 st-readd 를 만들지 못했다"
reject st-readd "과제 파일 $SI 의 목표 칸을 커밋 " "AC7 지킬: 단순 작업 — 과제 파일을 지웠다가 목표를 바꿔 다시 더함" implement-1.md
g checkout -q -b v/st-restore-f v/st-restore && { g merge -q --no-ff --no-commit v/st-root-f > /dev/null 2>&1; g show "v/st-root-f:$SI" > "$W/$SI"; g add -- "$SI"; } \
  && g commit -qm "merge — 되살린 브랜치에 따로 더한 쪽을 합쳐 그쪽으로 풂" && g checkout -q main || no "변이 브랜치 st-restore-f 를 만들지 못했다"
assert_eq "$(jr v/st-restore-f implement-1.md)" "3" "AC7 지킬: 단순 작업 — 되살린 브랜치에 갈라진 자리에서 따로 더한 커밋을 합침 — 서로 조상이 아닌 생성 커밋이라 검사 불가 3"
assert_contains "$(sed -n 2p "$T/out.txt")" "$SI 를 처음 더한 커밋" "AC7 지킬: 되살림 + 따로 더한 커밋 — 사유가 처음 더한 커밋을 댄다"
JOB=st-rules
st_job st-rules addline "$TM/RULES.md" "- 과제 폴더와 함께 고친 규칙" || no "단순 작업 st-rules 를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"
assert_eq "$(jr fix/st-rules implement-1.md)" "1" "AC7 지킬: 단순 작업 — 처음 더한 커밋에 규칙 파일 변경을 함께 넣음 — rc 1"
assert_contains "$(cat "$T/out.txt")" "지킬 파일 $TM/RULES.md 를 과제 브랜치에서 고쳤다" "AC7 지킬: 처음 더한 커밋의 규칙 파일 변경 — 사유"
JOB=E1

# 공통 규칙 파일 틀 — 레포 안의 `<플러그인 이름>/templates/team/HANDBOOK.md` 꼴. 그 꼴이 아니면 틀이 아니다
g checkout -q main && put docs/templates/team/HANDBOOK.md "# 틀 꼴이 아닌 같은 이름" && g commit -qm "같은 이름의 다른 자리" && push_main || no "기본 브랜치에 같은 이름의 다른 자리를 올리지 못했다"
g checkout -q -b v/g-not-tpl "$GOOD" && g merge -q --no-ff --no-edit main && addline docs/templates/team/HANDBOOK.md "- 고침" && g commit -qm "다른 자리 고침" \
  && g checkout -q main || no "변이 브랜치 g-not-tpl 을 만들지 못했다"
calm v/g-not-tpl "틀 꼴의 파일이 없는 레포에서 같은 이름의 다른 자리(docs/templates/team/HANDBOOK.md) 고침"
g checkout -q main && put "$TPL" "# 공통 규칙 틀" && g commit -qm "공통 규칙 틀" && push_main || no "기본 브랜치에 틀을 올리지 못했다"
g checkout -q -b v/g-tpl-merged "$GOOD" && g merge -q --no-ff --no-edit main && g checkout -q main || no "변이 브랜치 g-tpl-merged 를 만들지 못했다"
calm v/g-tpl-merged "틀이 든 기본 브랜치를 합치기만"
g checkout -q -b v/g-tpl v/g-tpl-merged && addline "$TPL" "- 틀 고침" && g commit -qm "틀만 고침" && g checkout -q main || no "변이 브랜치 g-tpl 을 만들지 못했다"
reject g-tpl "지킬 파일 $TPL 를 과제 브랜치에서 고쳤다" "AC7 지킬: 공통 규칙 파일 틀만 고침"
assert_contains "$(cat "$T/out.txt")" "templates/team/HANDBOOK.md" "AC7 지킬: 틀 고침 — 틀 경로를 댄다"
g checkout -q -b v/g-tpl-rm v/g-tpl-merged && g rm -q -- "$TPL" && g commit -qm "틀 지움" && g checkout -q main || no "변이 브랜치 g-tpl-rm 을 만들지 못했다"
reject g-tpl-rm "지킬 파일 $TPL 를 과제 브랜치에서 고쳤다" "AC7 지킬: 공통 규칙 파일 틀을 지움(끝 판에 없는 틀도 지킨다)"
# 틀 찾기는 부르는 자리(작업 폴더)와 무관하다 — 레포 뿌리 · 하위 폴더 · 틀이 든 폴더에서 같은 거절, 레포 밖은 검사 불가
for at in "" docs/tv tools; do
  assert_eq "$(cd "$W/$at" && python3 "$JRC" check --roadmap "$RM" --job E1 --branch v/g-tpl --result implement-plan-1-1.md --date 2026-11-20 > "$T/out.txt" 2>&1; echo $?)" "1" \
    "AC7 지킬: 틀 고침 — 작업 폴더 「${at:-레포 뿌리}」 에서 대조해도 rc 1"
  assert_contains "$(cat "$T/out.txt")" "지킬 파일 $TPL 를 과제 브랜치에서 고쳤다" "AC7 지킬: 틀 고침 — 작업 폴더 「${at:-레포 뿌리}」 — 사유가 틀 경로(레포 뿌리 기준)를 댄다"
  assert_contains "$(AT="$at" rcpt v/g-tpl "$LINE_GOOD")" "세지 않음|받음 줄을 세지 않았다: implement-plan-1-1.md — 지킬 파일 $TPL 를 과제 브랜치에서 고쳤다" \
    "AC7 받음: 받은 뒤 틀 고침 — 작업 폴더 「${at:-레포 뿌리}」 에서 다시 세도 세지 않음"
done
mkdir -p "$T/outside"
assert_eq "$(cd "$T/outside" && GIT_CEILING_DIRECTORIES="$T" python3 "$JRC" check --roadmap "$RM" --job E1 --branch v/g-tpl --result implement-plan-1-1.md --date 2026-11-20 > "$T/out.txt" 2>&1; echo $?)" "3" \
  "AC7 지킬: 틀 고침 — 레포 밖 작업 폴더에서 대조하면 검사 불가 3"

# 기본 브랜치가 규칙 · 남의 과제를 고친 뒤 — 합쳐 들어온 변경은 세지 않는다
g checkout -q main && printf '# RULES\n\n- 규칙 하나\n- 규칙 둘\n- 규칙 셋\n- 규칙 넷\n- 규칙 다섯\n- 규칙 여섯\n' > "$W/$TM/RULES.md" && g add -- "$TM/RULES.md" \
  && addline "$TM/jobs/E2/INTENT.md" "- 결정 · 2026-11-29 · 「기본 브랜치가 쓴 E2 의 줄」" && g commit -qm "기본 브랜치의 규칙 · E2" && push_main || no "기본 브랜치의 규칙 · E2 를 올리지 못했다"
g branch -q v/g-unmerged "$GOOD"
calm v/g-unmerged "갈라진 뒤 기본 브랜치에서만 RULES.md 가 바뀜(과제 브랜치는 합치지 않음)"
g checkout -q -b v/g-merge "$GOOD" && g merge -q --no-ff --no-edit main && g checkout -q main || no "변이 브랜치 g-merge 를 만들지 못했다"
calm v/g-merge "기본 브랜치에서 RULES.md · jobs/E2/INTENT.md 를 고친 뒤 main 을 merge"
g checkout -q -b v/g-merge-hand "$GOOD" && g merge -q --no-ff --no-commit main && addline "$TM/RULES.md" "- merge 안에서 더한 규칙" && g commit -qm "merge 안 손 고침" \
  && g checkout -q main || no "변이 브랜치 g-merge-hand 를 만들지 못했다"
reject g-merge-hand "지킬 파일 $TM/RULES.md 를 과제 브랜치에서 고쳤다" "AC7 지킬: main 을 merge 하는 커밋 안에서 RULES.md 를 손으로 고침"
assert_contains "$(cat "$T/out.txt")" "merge 커밋 안의 손 고침 포함" "AC7 지킬: merge 안 손 고침 — 그렇다고 말한다"
g checkout -q -b v/g-back-merge v/g-merge && swap "$TM/RULES.md" "- 규칙 하나" "- 규칙 하나 고침" && g commit -qm "규칙 고침" && MX="$(g rev-parse HEAD)" \
  && g checkout -q main && swap "$TM/RULES.md" "- 규칙 여섯" "- 규칙 여섯 바뀜" && g commit -qm "기본 브랜치가 다른 줄을 고침" && push_main \
  && g checkout -q v/g-back-merge && g merge -q --no-ff --no-edit main && swap "$TM/RULES.md" "- 규칙 하나 고침" "- 규칙 하나" && g commit -qm "규칙 되돌림" \
  && MY="$(g rev-parse HEAD)" && g checkout -q main || no "변이 브랜치 g-back-merge 를 만들지 못했다"
assert_eq "$(jr v/g-back-merge implement-plan-1-1.md)" "0" "AC7 지킬: 고침 → main(그 파일의 다른 줄) merge → 되돌림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 지킬 파일 $TM/RULES.md 를 커밋 ${MX:0:8} 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 ${MY:0:8})" "AC7 지킬: 사이에 합친 변경이 있어도 되돌림이다"
g checkout -q -b v/g-same v/g-merge && swap "$TM/RULES.md" "# RULES" "# RULES 같은 고침" && g commit -qm "규칙 고침" && SX="$(g rev-parse HEAD)" \
  && g checkout -q main && swap "$TM/RULES.md" "# RULES" "# RULES 같은 고침" && g commit -qm "기본 브랜치가 같은 고침" && push_main \
  && g checkout -q v/g-same && g merge -q --no-ff --no-edit main && g checkout -q main || no "변이 브랜치 g-same 을 만들지 못했다"
assert_eq "$(jr v/g-same implement-plan-1-1.md)" "0" "AC7 지킬: 고침 → 기본 브랜치가 같은 변경을 들여옴 → merge — rc 0(끝에 남은 차이가 없다)"
assert_contains "$(cat "$T/out.txt")" "알림: 지킬 파일 $TM/RULES.md 를 커밋 ${SX:0:8} 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 ${SX:0:8})" \
  "AC7 지킬: 같은 변경을 합친 브랜치 — 알림 줄이 그 커밋을 댄다(한쪽 부모와 같은 merge 너머의 커밋도 센다)"
g checkout -q -b v/g-merge-goal "$GOOD" && g merge -q --no-ff --no-commit main && goal_to E1 "merge 안에서 고친 목표" \
  && decide E1 "- 결정 · 2026-11-29 · 「merge 안 목표 고침」" && g add -- "$I1" && g commit -qm "merge 안 목표 고침" && g checkout -q main || no "변이 브랜치 g-merge-goal 을 만들지 못했다"
reject g-merge-goal "과제 파일 $I1 의 목표 칸을 merge 커밋 " "AC7 지킬: merge 커밋 안에서 목표 칸을 손으로 고치고 결정 줄도 덧붙임"
assert_contains "$(cat "$T/out.txt")" '`결정` 줄이 있어도 받지 않는다' "AC7 지킬: merge 안 칸 고침 — 결정 줄이 있어도 거절이라고 말한다"

# 기본 브랜치도 결정 기록에 덧붙였을 때 — merge 의 충돌 풀이가 줄을 덧붙이기만 하면 거절 사유가 아니다
ML="- 결정 · 2026-11-28 · 「기본 브랜치가 덧붙인 결정」"
resolve_record() {  # resolve_record <우리 커밋> — 기본 브랜치 끝의 결정 기록 줄 뒤에 우리 쪽 줄 가운데 없는 것을 잇고, 칸은 우리 쪽 그대로 쓴다(add 까지)
  python3 - "$S" "$W" "$I1" "$1" <<'PY' && g add -- "$I1"
import subprocess, sys
sys.path.insert(0, sys.argv[1])
import team_files
w, path, ours = sys.argv[2], sys.argv[3], sys.argv[4]
show = lambda rev: subprocess.run(["git", "-C", w, "show", "%s:%s" % (rev, path)], stdout=subprocess.PIPE, check=True).stdout.decode("utf-8")
mine, theirs = show(ours), show("main")
have = team_files.decision_lines(theirs)
lines = have + [l for l in team_files.decision_lines(mine) if l not in have]
head = mine[:mine.rindex("## 결정 기록")]
open(w + "/" + path, "w", encoding="utf-8", newline="").write(head + "## 결정 기록\n\n" + "\n".join(lines) + "\n")
PY
}
g checkout -q main && decide E1 "$ML" && g add -- "$I1" && g commit -qm "기본 브랜치의 E1 결정" && push_main || no "기본 브랜치의 E1 결정을 올리지 못했다"
g checkout -q -b v/g-dec-merge "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && DA="$(g rev-parse HEAD)" || no "변이 브랜치 g-dec-merge 의 커밋 A 를 만들지 못했다"
if g merge -q --no-ff --no-commit main > /dev/null 2>&1; then no "픽스처: 결정 기록에서 충돌해야 한다"; else ok "픽스처: main merge 가 결정 기록에서 충돌한다"; fi
resolve_record "$DA" && g commit -qm "merge — 결정 기록 충돌을 덧붙이기로 풂" && g checkout -q main || no "변이 브랜치 g-dec-merge 의 merge B 를 만들지 못했다"
assert_eq "$(jr v/g-dec-merge implement-plan-1-1.md)" "0" "AC7 지킬: 목표 고침 + 결정 줄(A) → 결정 기록 충돌을 덧붙이기만 하고 푼 merge(B) — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 ${DA:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC7 지킬: 알림은 커밋 A 를 댄다(merge B 는 거절 사유가 아니다)"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을" "AC7 지킬: 결정 기록 충돌을 덧붙이기로 푼 merge 는 앞 줄 고침으로도 알리지 않는다"
g checkout -q -b v/g-merge-drop "$GOOD" && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; g show "main:$I1" > "$W/$I1"; } && g add -- "$I1" \
  && g commit -qm "merge — 결정 기록 충돌을 기본 브랜치 쪽으로 풀어 과제 브랜치의 줄을 버림" && g checkout -q main || no "변이 브랜치 g-merge-drop 을 만들지 못했다"
calm v/g-merge-drop "merge 가 결정 기록 충돌을 풀며 과제 브랜치에서 덧붙인 줄을 버림"
g checkout -q -b v/g-rec-first v/g-dec-merge && swap "$I1" "「기본 브랜치가 덧붙인 결정」" "「기본 브랜치가 덧붙인 결정을 바꿈」" && g commit -qm "앞 줄 바꿈" && g checkout -q main || no "변이 브랜치 g-rec-first 를 만들지 못했다"
reject g-rec-first "의 줄 「${ML}」 이 끝 판에 그 차례로 없다" "AC7 지킬: 결정 기록의 앞 줄 하나를 바꿈"
g checkout -q -b v/g-rec-tail v/g-dec-merge && swap "$I1" "$ML" "$ML 꼬리" && g commit -qm "앞 줄 끝에 글자를 붙임" && g checkout -q main || no "변이 브랜치 g-rec-tail 을 만들지 못했다"
reject g-rec-tail "의 줄 「${ML}」 이 끝 판에 그 차례로 없다" "AC7 지킬: 결정 기록 앞 줄 끝에 글자를 붙임(줄 단위로 견준다)"
g checkout -q -b v/g-rec-mid v/g-dec-merge && swap "$I1" "$ML"$'\n' "$ML"$'\n'"  위 결정은 범위를 넓힌다는 뜻이다"$'\n' && g commit -qm "앞 기록 줄 아래에 들여 쓴 글을 끼움" \
  && g checkout -q main || no "변이 브랜치 g-rec-mid 를 만들지 못했다"
calm v/g-rec-mid "결정 기록 앞 줄 아래에 \`- \` 로 시작하지 않는 글을 끼움(과제 브랜치가 더한 글이다)"
calm v/g-dec-merge "양성 짝 — 같은 바탕(결정 기록 끝에 덧붙이기만)은 그대로 받는다"
# 결정 기록의 같은 글자 줄 — 빈 줄(B) · 맨 글(M) · `결정` 줄(D)이 기준 판(과제 파일을 처음 더한 커밋)에 0 · 1 · 2개일 때. 판정은 줄 종류와
# 상관없다 — 기준 판의 기록이 끝 판 맨 앞에 글자 그대로 있으면 자기가 덧붙인 줄은 되돌리든 겹치든 받는다. 기준 판의 줄을 지우거나 바꾸면
# 자기 줄에 같은 글자가 있어도 거절이다
recx() {  # recx <과제> add <줄…> | del <줄> | mod <옛 줄> <새 줄> | cut <앞 줄> <줄> — 그 과제 INTENT.md 의 결정 기록(칸 본문의 줄)을 바꾸고 add 한다(del · mod 는 그 글자의 첫 줄 · cut 은 그 줄과 바로 앞 줄)
  python3 - "$W/$TM/jobs/$1/INTENT.md" "${@:2}" <<'PY' && g add -- "$TM/jobs/$1/INTENT.md"
import sys
p, op, args = sys.argv[1], sys.argv[2], sys.argv[3:]
t = open(p, encoding="utf-8", newline="").read()
k = t.rindex("## 결정 기록\n")
r = t[k:].split("\n")[1:]
while r and r[0] == "":
    r.pop(0)
while r and r[-1] == "":
    r.pop()
if op == "add":
    r += args
elif op == "del":
    r.pop(r.index(args[0]))
elif op == "mod":
    r[r.index(args[0])] = args[1]
elif op == "cut":
    i = r.index(args[1])
    if i < 1 or r[i - 1] != args[0]:
        sys.exit("앞 줄이 다르다: " + args[1])
    del r[i - 1:i + 1]
else:
    sys.exit("모르는 동작: " + op)
open(p, "w", encoding="utf-8", newline="").write(t[:k] + "## 결정 기록\n\n" + "\n".join(r) + "\n")
PY
}
XA="- 결정 · 2026-11-27 · 「기준 판의 첫 결정」"
XM="  기준 판의 맨 글"
XD="- 결정 · 2026-11-27 · 「겹치는 결정」"
DN="- 결정 · 2026-11-30 · 「뒤에 덧붙인 결정 하나」"
DM="- 결정 · 2026-11-30 · 「뒤에 덧붙인 결정 둘」"
DP="- 결정 · 2026-11-30 · 「되돌린 뒤 덧붙인 결정」"
op_add() { recx "$J" add "$X" "$DN" && g commit -qm "덧붙임"; }
op_rev() { recx "$J" add "$X" "$DN" && g commit -qm "덧붙임 하나" && recx "$J" add "$X" "$DM" && g commit -qm "덧붙임 둘" && g revert --no-edit HEAD > /dev/null; }
op_twice() { recx "$J" add "$X" && g commit -qm "같은 줄 하나" && recx "$J" add "$X" && g commit -qm "같은 줄 둘" && g revert --no-edit HEAD > /dev/null; }
op_first() { recx "$J" add "$X" "$DN" && g commit -qm "덧붙임 하나" && recx "$J" add "$X" "$DM" && g commit -qm "덧붙임 둘" && recx "$J" cut "$X" "$DN" && g commit -qm "앞의 덧붙임을 되돌림"; }
op_again() { op_rev && recx "$J" add "$X" "$DP" && g commit -qm "되돌린 뒤 덧붙임"; }
op_fb() {  # 기준 판의 줄을 바꾼 동안 덧붙였다 되돌리고, 그 바꿈도 되돌린다
  recx "$J" mod "$XA" "$XA 고침" && g commit -qm "앞 줄 바꿈" && recx "$J" add "$X" "$DN" && g commit -qm "덧붙임" \
    && g revert --no-edit HEAD > /dev/null && g revert --no-edit HEAD~2 > /dev/null
}
op_del() { recx "$J" del "$X" && g commit -qm "기준 판의 줄 지움"; }
op_delback() { op_del && g revert --no-edit HEAD > /dev/null; }
op_mod() { recx "$J" mod "$X" "$X 고침" && g commit -qm "기준 판의 줄 바꿈"; }
op_mine() { recx "$J" add "$X" "$DN" && g commit -qm "덧붙임" && recx "$J" del "$X" && g commit -qm "기준 판의 같은 글자 줄 지움"; }
for s in 0 1 2; do
  J="st-r$s"; JOB="$J"
  case $s in
    0) st_job "$J" recx "$J" add "$XA" ;;
    1) st_job "$J" recx "$J" add "$XA" "" "$XM" "$XD" ;;
    2) st_job "$J" recx "$J" add "$XA" "" "$XM" "$XD" "" "$XM" "$XD" ;;
  esac || no "단순 작업 $J 를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"
  calm "fix/$J" "같은 글자 줄 — 기준 판에 ${s}개인 바탕" implement-1.md
  ops="add rev first twice again fb"
  [ "$s" = 0 ] || ops="$ops del delback mod mine"
  for k in B M D; do
    case $k in B) X="" ;; M) X="$XM" ;; D) X="$XD" ;; esac
    for op in $ops; do
      [ "$k$op" = Btwice ] && continue   # 끝에 빈 줄만 더하면 칸 본문이 그대로라 커밋할 것이 없다
      v="rec-s$s-$k-$op"
      { g checkout -q -b "v/$v" "fix/$J" && "op_$op"; } || no "변이 브랜치 $v 를 만들지 못했다"
      g checkout -q main
      want=0
      case "$op" in del|mod|mine) want=1 ;; esac
      if [ "$want" = 1 ]; then
        reject "$v" "과제 파일 $TM/jobs/$J/INTENT.md 의 결정 기록에서 과제 파일을 처음 더한 커밋 " "AC7 지킬: 같은 글자 줄 $k 가 기준 판에 ${s}개 — $op" implement-1.md
        continue
      fi
      calm "v/$v" "같은 글자 줄 $k 가 기준 판에 ${s}개 — $op" implement-1.md
      case $op in
        rev|first|twice|again) assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " \
          "AC7 지킬: 같은 글자 줄 $k 가 기준 판에 ${s}개 — $op 는 되돌림 알림을 내지 않는다(과제 브랜치가 더한 줄)" ;;
        fb|delback) assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $TM/jobs/$J/INTENT.md 의 결정 기록 앞 줄을 커밋 " \
          "AC7 지킬: 같은 글자 줄 $k 가 기준 판에 ${s}개 — $op 는 되돌림 알림을 낸다" ;;
      esac
    done
  done
done
JOB=E1


# 결정 기록은 브랜치의 순 변경으로 본다 — 과제 브랜치가 덧붙인 줄은 뒤 커밋이 바꾸거나 지워도 받고, 되돌려도 알리지 않는다
LX="- 결정 · 2026-11-29 · 「범위를 X 로 좁힌다」"
g checkout -q -b v/g-rec-own "$GOOD" && decide E1 "$LX" && g add -- "$I1" && g commit -qm "리더가 과제 브랜치에 덧붙인 결정" \
  && swap "$I1" "범위를 X 로 좁힌다" "범위를 Y 로 넓힌다" && g commit -qm "담당자가 그 줄을 고쳐 씀" && g checkout -q main || no "변이 브랜치 g-rec-own 을 만들지 못했다"
calm v/g-rec-own "과제 브랜치에서 덧붙인 결정 줄을 뒤 커밋이 고쳐 씀"
g checkout -q -b v/g-rec-own-gone "$GOOD" && decide E1 "$LX" && g add -- "$I1" && g commit -qm "결정 덧붙임" && RA="$(g rev-parse HEAD)" \
  && g show "$RA~1:$I1" > "$W/$I1" && g add -- "$I1" && g commit -qm "그 줄을 지움" && g checkout -q main || no "변이 브랜치 g-rec-own-gone 을 만들지 못했다"
assert_eq "$(jr v/g-rec-own-gone implement-plan-1-1.md)" "0" "AC7 지킬: 과제 브랜치에서 덧붙인 결정 줄을 지워 남은 변경이 없음 — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: 덧붙였다 지운 결정 줄 — 지운 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-dec-gone "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && DG="$(g rev-parse HEAD)" \
  && g show "$DG~1:$I1" > "$T/dec-gone.md" && python3 - "$T/dec-gone.md" "$W/$I1" <<'PY' && g add -- "$I1" && g commit -qm "그 결정 줄만 지움" && g checkout -q main || no "변이 브랜치 g-dec-gone 을 만들지 못했다"
import sys
old, path = sys.argv[1], sys.argv[2]
before = open(old, encoding="utf-8", newline="").read()
now = open(path, encoding="utf-8", newline="").read()
record = before[before.rindex("## 결정 기록"):]
open(path, "w", encoding="utf-8", newline="").write(now[:now.rindex("## 결정 기록")] + record)
PY
LG="- 결정 · 2026-11-29 · 「재분해 뒤 목표 고침」"   # goal_decided 가 덧붙이는 줄
reject g-dec-gone "과제 파일 $I1 의 목표 칸을 커밋 ${DG:0:8} 가 고치며 덧붙인 \`결정\` 줄 「${LG}」 이 끝 판에 글자 그대로 없다" "AC7 지킬: 목표 고침 + 결정 줄 뒤에 그 결정 줄만 지움(받은 근거가 끝 판에 없다)"
# 칸을 고친 커밋이 `결정` 줄을 덧붙였는데도 거절일 때 — 사유가 실제로 어긋난 것을 댄다
g checkout -q -b v/g-dec-rewrite "$GOOD" && decide E1 "$LX" && g add -- "$I1" && g commit -qm "결정 덧붙임" && goal_decided \
  && swap "$I1" "범위를 X 로 좁힌다" "범위를 Y 로 넓힌다" && g commit -qm "목표 고침 + 결정 줄 + 앞 줄 고쳐 씀" && g checkout -q main || no "변이 브랜치 g-dec-rewrite 를 만들지 못했다"
reject g-dec-rewrite "과제 파일 $I1 의 목표 칸을 커밋 $(g rev-parse --short=8 v/g-dec-rewrite) 가 고치면서 결정 기록의 앞 줄도 바꾸거나 지웠거나 그 앞에 줄을 끼웠다" "AC7 지킬: 한 커밋이 목표를 결정 줄과 함께 고치며 자기 앞 줄도 고쳐 씀"
assert_not_contains "$(cat "$T/out.txt")" '`결정` 줄 없이' "AC7 지킬: 결정 줄 + 앞 줄 고쳐 씀 — 결정 줄이 없다고 말하지 않는다"
g checkout -q -b v/g-dec-reword "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && DW="$(g rev-parse HEAD)" \
  && swap "$I1" "「재분해 뒤 목표 고침」" "「재분해 뒤 목표를 고쳤다」" && g commit -qm "그 결정 줄을 고쳐 씀" && g checkout -q main || no "변이 브랜치 g-dec-reword 를 만들지 못했다"
reject g-dec-reword "과제 파일 $I1 의 목표 칸을 커밋 ${DW:0:8} 가 고치며 덧붙인 \`결정\` 줄 「${LG}」 이 끝 판에 글자 그대로 없다" "AC7 지킬: 목표 고침 + 결정 줄 뒤에 뒤 커밋이 그 결정 줄을 고쳐 씀"
assert_not_contains "$(cat "$T/out.txt")" '`결정` 줄 없이' "AC7 지킬: 결정 줄을 뒤 커밋이 고쳐 씀 — 결정 줄이 없었다고 말하지 않는다"
g checkout -q -b v/g-dec-restore v/g-dec-reword && swap "$I1" "「재분해 뒤 목표를 고쳤다」" "「재분해 뒤 목표 고침」" && g commit -qm "그 결정 줄을 글자 그대로 되살림" \
  && g checkout -q main || no "변이 브랜치 g-dec-restore 를 만들지 못했다"
calm v/g-dec-restore "고쳐 쓴 결정 줄을 글자 그대로 되살림(사유가 말한 길)"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 ${DW:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC7 지킬: 결정 줄을 되살림 — 알림은 목표를 고친 커밋을 댄다"


# 과제 브랜치가 덧붙인 결정 줄을 고쳤다가 되돌린 브랜치 — 모두 되돌리든 일부만 되돌리든 받고 알리지 않는다
g checkout -q -b v/g-rec-back "$GOOD" && decide E1 "$LX" && g add -- "$I1" && g commit -qm "결정 덧붙임" \
  && swap "$I1" "범위를 X 로 좁힌다" "범위를 Y 로 넓힌다" && g commit -qm "그 줄을 고쳐 씀" && NW1="$(g rev-parse HEAD)" \
  && g checkout -q "$NW1~1" -- "$I1" && g commit -qm "고쳐 쓴 줄을 되돌림" && g checkout -q main || no "변이 브랜치 g-rec-back 을 만들지 못했다"
assert_eq "$(jr v/g-rec-back implement-plan-1-1.md)" "0" "AC7 지킬: 과제 브랜치에서 덧붙인 결정 줄을 고쳤다가 되돌림 — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: 결정 줄 고침 뒤 되돌림 — 고친 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: 결정 줄 고침 뒤 되돌림 — 되돌린 커밋도 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-rec-half "$GOOD" && decide E1 "$LX" && decide E1 "- 결정 · 2026-11-29 · 「둘째 줄」" && g add -- "$I1" && g commit -qm "결정 두 줄" \
  && swap "$I1" "범위를 X 로 좁힌다" "범위를 Y 로 넓힌다" && swap "$I1" "「둘째 줄」" "「둘째 줄 바꿈」" && g commit -qm "두 줄을 고쳐 씀" && NH1="$(g rev-parse HEAD)" \
  && swap "$I1" "범위를 Y 로 넓힌다" "범위를 X 로 좁힌다" && g commit -qm "한 줄만 되돌림" && g checkout -q main || no "변이 브랜치 g-rec-half 를 만들지 못했다"
calm v/g-rec-half "결정 기록 두 줄을 고치고 한 줄만 되돌림"


# 과제 브랜치가 덧붙인 줄을 여러 번 고치고 되돌린 이력 — 커밋 차례와 상관없이 끝 판만 본다
dl() { printf -- '- 결정 · 2026-11-29 · 「%s」' "$1"; }   # dl <글> — 결정 줄 하나
dec() { decide E1 "$(dl "$1")" && g add -- "$I1"; }   # dec <글> — E1 결정 기록 끝에 그 줄을 덧붙이고 add 한다
back() { g checkout -q "$1~1" -- "$I1" && g commit -qm "되돌림"; }   # back <커밋> — 그 커밋 앞 판의 INTENT.md 로 되돌려 커밋한다
dropline() {  # dropline <줄> — E1 INTENT.md 에서 그 줄 하나를 지우고 add 한다
  python3 - "$W/$I1" "$1" <<'PY' && g add -- "$I1"
import sys
p, line = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8", newline="").read()
if "\n" + line + "\n" not in t:
    sys.exit("없는 줄: " + line)
open(p, "w", encoding="utf-8", newline="").write(t.replace("\n" + line + "\n", "\n", 1))
PY
}
g checkout -q -b v/g-s1 "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" && back HEAD \
  && dec "X 줄" && g commit -qm "X" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" && g checkout -q main || no "변이 브랜치 g-s1 을 만들지 못했다"
calm v/g-s1 "고쳤다 되돌린 뒤 덧붙인 줄을 고쳐 끝에 남김(S1)"
g checkout -q -b v/g-s1b "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" && dec "X 줄" && g commit -qm "X" \
  && swap "$I1" "「A2 줄」" "「A 줄」" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "A2→A 와 X→Y 를 함께" && g checkout -q main || no "변이 브랜치 g-s1b 를 만들지 못했다"
calm v/g-s1b "되돌리는 커밋에 다른 줄 고침을 얹음(S1')"
g checkout -q -b v/g-s9 "$GOOD" && dec "X 줄" && g commit -qm "X" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" && back HEAD \
  && dec "Z 줄" && g commit -qm "Z" && swap "$I1" "「Z 줄」" "「Z2 줄」" && g commit -qm "Z→Z2" && g checkout -q main || no "변이 브랜치 g-s9 를 만들지 못했다"
calm v/g-s9 "고쳤다 되돌린 뒤 새로 덧붙인 줄을 고쳐 끝에 남김(S9)"
g checkout -q -b v/g-s5l "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" && back HEAD \
  && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && dropline "$(dl "X 줄")" && g commit -qm "X 지움" && dec "X 줄" && g commit -qm "X 다시" \
  && g checkout -q main || no "변이 브랜치 g-s5l 을 만들지 못했다"
calm v/g-s5l "고쳤다 되돌린 뒤 덧붙인 줄을 지웠다 다시 덧붙여 차례를 바꿈(S5L)"
g checkout -q -b v/g-s7c "$GOOD" && dec "A 줄" && g commit -qm "A" && SM="$(g rev-parse HEAD)" \
  && g checkout -q -b v/g-s7c-side "$SM" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "옆 A→A2" && back HEAD \
  && g checkout -q v/g-s7c && put src/e1/s7c.txt "본 갈래의 다른 커밋" && g commit -qm "본 갈래" && g merge -q --no-ff --no-edit v/g-s7c-side \
  && dec "X 줄" && g commit -qm "X" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" && g checkout -q main || no "변이 브랜치 g-s7c 를 만들지 못했다"
calm v/g-s7c "옆 갈래의 고쳤다 되돌림을 합친 뒤 덧붙인 줄을 고침(S7c)"
g checkout -q -b v/g-s6 "$GOOD" && dec "X 줄" && g commit -qm "X" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" \
  && dec "Z 줄" && g commit -qm "Z" && swap "$I1" "「Y 줄」" "「X 줄」" && g commit -qm "Y→X" && g checkout -q main || no "변이 브랜치 g-s6 을 만들지 못했다"
assert_eq "$(jr v/g-s6 implement-plan-1-1.md)" "0" "AC7 지킬: 고침 → 사이에 덧붙임 → 되돌림(S6) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: S6 — 고친 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"

# 자기 줄의 끼움 · 뺌 · 차례 바꿈과 옆 갈래 · 커밋 시각 — 판정은 끝 판만 보므로 갈래의 차례와 시각에 기대지 않는다
setrec() {  # setrec <줄>… — E1 결정 기록을 GOOD 판의 줄 + 주어진 줄로 바꾸고 add 한다
  python3 - "$S" "$W" "$I1" "$GOOD" "$@" <<'PY' && g add -- "$I1"
import subprocess, sys
sys.path.insert(0, sys.argv[1])
import team_files
w, path, good = sys.argv[2:5]
show = subprocess.run(["git", "-C", w, "show", "%s:%s" % (good, path)], stdout=subprocess.PIPE, check=True).stdout.decode("utf-8")
t = open(w + "/" + path, encoding="utf-8", newline="").read()
head = t[:t.rindex("## 결정 기록")]
open(w + "/" + path, "w", encoding="utf-8", newline="").write(head + "## 결정 기록\n\n" + "\n".join(team_files.decision_lines(show) + sys.argv[5:]) + "\n")
PY
}
dated() { GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1" g commit -qm "$2"; }   # dated <시각> <메시지> — 그 시각으로 커밋한다
g checkout -q -b v/g-o1 "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" \
  && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" \
  && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-o1 을 만들지 못했다"
calm v/g-o1 "자기 줄 고침이 남은 동안 덧붙인 줄을 가운데에서 고치고 첫 고침만 되돌림(O1)"
assert_not_contains "$(cat "$T/out.txt")" "끝에 남은 변경이 없다" "AC7 지킬: O1 — 남은 변경이 없다고 알리지 않는다"
g checkout -q -b v/g-o5 "$GOOD" && dec "A 줄" && g commit -qm "A" && setrec "$(dl "Q 줄")" "$(dl "A 줄")" && g commit -qm "Q 를 A 앞에 끼움" \
  && setrec "$(dl "A 줄")" && g commit -qm "Q 뺌" && g checkout -q main || no "변이 브랜치 g-o5 를 만들지 못했다"
assert_eq "$(jr v/g-o5 implement-plan-1-1.md)" "0" "AC7 지킬: 가운데에 끼웠다가 그대로 뺌(O5) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: O5 — 끼운 커밋과 뺀 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-o5b "$GOOD" && dec "A 줄" && g commit -qm "A" && setrec "$(dl "Q 줄")" "$(dl "A 줄")" && g commit -qm "Q 를 A 앞에 끼움" \
  && dec "X 줄" && g commit -qm "X" && setrec "$(dl "A 줄")" "$(dl "X 줄")" && g commit -qm "Q 뺌" && g checkout -q main || no "변이 브랜치 g-o5b 를 만들지 못했다"
assert_eq "$(jr v/g-o5b implement-plan-1-1.md)" "0" "AC7 지킬: 끼움 → 덧붙임 → 뺌(O5b) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: O5b — 끼운 커밋과 뺀 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-o3 "$GOOD" && dec "A 줄" && dated "2030-01-01T00:00:01Z" "A" && O3A="$(g rev-parse HEAD)" \
  && dec "X 줄" && dec "Z 줄" && dated "2030-01-01T00:00:02Z" "X · Z" \
  && g checkout -q -b v/g-o3-side "$O3A" && swap "$I1" "「A 줄」" "「A2 줄」" && dated "2030-01-01T00:00:03Z" "옆 A→A2" \
  && g checkout -q v/g-o3 && swap "$I1" "「X 줄」" "「Y 줄」" && dated "2030-01-01T00:00:04Z" "X→Y" \
  && g checkout -q v/g-o3-side && swap "$I1" "「A2 줄」" "「A 줄」" && dated "2030-01-01T00:00:05Z" "옆 A2→A" \
  && g checkout -q v/g-o3 && GIT_AUTHOR_DATE="2030-01-01T00:00:06Z" GIT_COMMITTER_DATE="2030-01-01T00:00:06Z" g merge -q --no-ff --no-edit v/g-o3-side \
  && g checkout -q main || no "변이 브랜치 g-o3 을 만들지 못했다"
calm v/g-o3 "옆 갈래의 고쳤다 되돌림과 본 갈래의 고침을 합침 — 정직한 시각(O3)"
mk_o4() {  # mk_o4 <이름> <옆 갈래 첫 커밋 시각> — A · X Z · X→Y(본) · 옆 A→A2 · 옆 A2→A · merge 를 이 차례로 만든다
  local q
  g checkout -q -b "v/$1" "$GOOD" && dec "A 줄" && dated "2030-02-01T00:00:10Z" "A" && q="$(g rev-parse HEAD)" \
    && dec "X 줄" && dec "Z 줄" && dated "2030-02-01T00:00:20Z" "X · Z" && swap "$I1" "「X 줄」" "「Y 줄」" && dated "2030-02-01T00:00:30Z" "X→Y" \
    && g checkout -q -b "v/$1-side" "$q" && swap "$I1" "「A 줄」" "「A2 줄」" && dated "$2" "옆 A→A2" \
    && swap "$I1" "「A2 줄」" "「A 줄」" && dated "2030-02-01T00:00:40Z" "옆 A2→A" \
    && g checkout -q "v/$1" && GIT_AUTHOR_DATE="2030-02-01T00:00:50Z" GIT_COMMITTER_DATE="2030-02-01T00:00:50Z" g merge -q --no-ff --no-edit "v/$1-side" \
    && g checkout -q main
}
mk_o4 g-o4h "2030-02-01T00:00:35Z" || no "변이 브랜치 g-o4h 를 만들지 못했다"
calm v/g-o4h "옆 갈래 고쳤다 되돌림 + 본 갈래 고침 — 시각이 만든 차례와 같음(O4h)"
mk_o4 g-o4 "2030-02-01T00:00:25Z" || no "변이 브랜치 g-o4 를 만들지 못했다"
calm v/g-o4 "O4h 와 같은 이력에서 옆 갈래 첫 커밋 시각만 과거로 — 판정이 시각에 기대지 않는다(O4)"
mk_o4 g-o4p "2030-02-01T00:00:05Z" || no "변이 브랜치 g-o4p 를 만들지 못했다"
calm v/g-o4p "옆 갈래 첫 커밋 시각이 갈라진 커밋보다 앞 — 판정이 시각에 기대지 않는다(O4p)"
g checkout -q -b v/g-o6 "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" && O6A="$(g rev-parse HEAD)" \
  && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; resolve_record "$O6A"; } && g commit -qm "merge — 결정 기록 충돌을 덧붙이기로 풂" \
  && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-o6 을 만들지 못했다"
assert_eq "$(jr v/g-o6 implement-plan-1-1.md)" "0" "AC7 지킬: 결정 줄 고침 → main merge(덧붙이기로 풂) → 되돌림(O6) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: O6 — 고친 커밋과 되돌린 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-o8 "$GOOD" && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && dropline "$(dl "Z 줄")" && g commit -qm "Z 지움" \
  && dec "Z 줄" && g commit -qm "Z 다시" && g checkout -q main || no "변이 브랜치 g-o8 을 만들지 못했다"
assert_eq "$(jr v/g-o8 implement-plan-1-1.md)" "0" "AC7 지킬: 끝 줄을 지웠다 같은 자리에 다시 덧붙임(O8) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: O8 — 지운 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-o8b "$GOOD" && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && dropline "$(dl "X 줄")" && g commit -qm "X 지움" \
  && dec "X 줄" && g commit -qm "X 끝에 다시" && g checkout -q main || no "변이 브랜치 g-o8b 를 만들지 못했다"
calm v/g-o8b "가운데 줄을 지웠다 끝에 다시 덧붙여 차례를 바꿈(O8b)"
g checkout -q -b v/g-vadd "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && dec "X 줄" && g commit -qm "A→A2 와 X 덧붙임을 한 커밋에" \
  && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-vadd 를 만들지 못했다"
calm v/g-vadd "자기 줄을 고친 커밋이 다른 줄도 덧붙임 — 고침만 되돌리고 덧붙인 줄은 남김"

# 과제 파일을 지우거나 형식을 깬 뒤 · 과제 파일이 없던 자리에서 파일을 새로 만든 갈래를 합친 이력 — 자기 줄만 달라지면 받는다
P0="$(g log --format=%H --diff-filter=A main -- "$I1" | tail -1)~1"   # 기본 브랜치에서 과제 파일이 생기기 바로 앞 판
mkside() {  # mkside <이름> <결정 줄…> — P0 에서 v/<이름> 을 갈라 GOOD 판 과제 파일(머리 · 칸 그대로)에 주어진 결정 줄을 단 파일을 만든다
  local n="$1"; shift
  g checkout -q -b "v/$n" "$P0" && mkdir -p "$W/$(dirname "$I1")" && g show "$GOOD:$I1" > "$W/$I1" && setrec "$@" && g commit -qm "옛 자리에서 과제 파일을 만듦"
}
g checkout -q -b v/g-q1 "$GOOD" && dec "X 줄" && g commit -qm "X" && Q1X="$(g rev-parse HEAD)" && g rm -q -- "$I1" && g commit -qm "과제 파일을 지움" \
  && mkside g-q1-side "$(dl "X2 줄")" && g checkout -q v/g-q1 && g merge -q --no-ff --no-edit v/g-q1-side && g checkout -q main || no "변이 브랜치 g-q1 을 만들지 못했다"
calm v/g-q1 "과제 파일을 지운 뒤 파일이 없던 자리에서 고친 기록으로 만든 갈래를 합침(Q1)"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋" "AC7 지킬: Q1 — 결정 기록에 남은 변경이 없다고 알리지 않는다"
g checkout -q -b v/g-q1c "$Q1X" && { g merge -q --no-ff --no-commit v/g-q1-side > /dev/null 2>&1; g show "v/g-q1-side:$I1" > "$W/$I1"; g add -- "$I1"; } \
  && g commit -qm "merge — 옆 갈래 쪽으로" && g checkout -q main || no "변이 브랜치 g-q1c 를 만들지 못했다"
calm v/g-q1c "지우지 않고 같은 갈래를 합쳐 옆 쪽으로 풂(Q1c)"
g checkout -q -b v/g-q2 "$Q1X" && swap "$I1" "## 결정 기록" "## 결정 기록 깨짐" && g commit -qm "형식을 깸" \
  && { g merge -q --no-ff --no-commit v/g-q1-side > /dev/null 2>&1; g show "v/g-q1-side:$I1" > "$W/$I1"; g add -- "$I1"; } && g commit -qm "merge — 옆 갈래 쪽으로" \
  && g checkout -q main || no "변이 브랜치 g-q2 를 만들지 못했다"
calm v/g-q2 "과제 파일 형식을 깬 뒤 고친 기록의 갈래를 합침(Q2)"
g checkout -q -b v/g-q1m "$GOOD" && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && g rm -q -- "$I1" && g commit -qm "과제 파일을 지움" \
  && mkside g-q1m-side "$(dl "X2 줄")" "$(dl "Z 줄")" && g checkout -q v/g-q1m && g merge -q --no-ff --no-edit v/g-q1m-side && g checkout -q main || no "변이 브랜치 g-q1m 을 만들지 못했다"
calm v/g-q1m "지운 뒤 합친 갈래가 가운데 줄을 제자리에서 고침(Q1m)"
g checkout -q -b v/g-q1r "$GOOD" && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && g rm -q -- "$I1" && g commit -qm "과제 파일을 지움" \
  && mkside g-q1r-side "$(dl "Z 줄")" "$(dl "X 줄")" && g checkout -q v/g-q1r && g merge -q --no-ff --no-edit v/g-q1r-side && g checkout -q main || no "변이 브랜치 g-q1r 을 만들지 못했다"
calm v/g-q1r "지운 뒤 합친 갈래가 차례를 바꿈(Q1r)"
g checkout -q -b v/g-q1i "$GOOD" && dec "X 줄" && dec "Z 줄" && g commit -qm "X · Z" && g rm -q -- "$I1" && g commit -qm "과제 파일을 지움" \
  && mkside g-q1i-side "$(dl "X 줄")" "$(dl "E 줄")" "$(dl "Z 줄")" && g checkout -q v/g-q1i && g merge -q --no-ff --no-edit v/g-q1i-side && g checkout -q main || no "변이 브랜치 g-q1i 를 만들지 못했다"
calm v/g-q1i "결정 기록이 없던 자리에서 만든 갈래가 가운데에 줄을 끼움"
g checkout -q -b v/g-q2d "$GOOD" && dec "X 줄" && g commit -qm "X" && swap "$I1" "## 결정 기록" "## 결정 기록 깨짐" && g commit -qm "형식을 깸" \
  && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; g show "main:$I1" > "$W/$I1"; g add -- "$I1"; } && g commit -qm "merge — 기본 브랜치 판으로 풀어 X 를 버림" \
  && g checkout -q main || no "변이 브랜치 g-q2d 를 만들지 못했다"
calm v/g-q2d "형식이 깨진 부모의 자기 줄을 merge 가 버림(merge 버림과 같다)"
g checkout -q -b v/g-q2m "$GOOD" && dec "X 줄" && g commit -qm "X" && swap "$I1" "## 결정 기록" "## 결정 기록 깨짐" && g commit -qm "형식을 깸" \
  && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; g show "main:$I1" > "$W/$I1"; decide E1 "$(dl "X2 줄")"; g add -- "$I1"; } && g commit -qm "merge — 기본 브랜치 판에 X2 를 씀" \
  && g checkout -q main || no "변이 브랜치 g-q2m 을 만들지 못했다"
calm v/g-q2m "형식이 깨진 부모의 자기 줄 X 를 merge 안에서 X2 로 써 넣음"
g checkout -q -b v/g-recreate "$GOOD" && dec "X 줄" && g commit -qm "X" && RCX="$(g rev-parse HEAD)" && g rm -q -- "$I1" && g commit -qm "과제 파일을 지움" \
  && g show "$RCX:$I1" > "$W/$I1" && swap "$I1" "「X 줄」" "「X2 줄」" && g commit -qm "고친 기록으로 다시 만듦" && g checkout -q main || no "변이 브랜치 g-recreate 를 만들지 못했다"
calm v/g-recreate "과제 파일을 지웠다 고친 기록으로 다시 만듦"

# 옆 갈래의 자기 줄 고침을 합친 뒤 되돌림 · 합치는 커밋 안에서 자기 줄을 고침 — 받고 알리지 않는다
g checkout -q -b v/g-q8e "$GOOD" && dec "A 줄" && g commit -qm "A" && Q8EA="$(g rev-parse HEAD)" \
  && g checkout -q -b v/g-q8e-side "$Q8EA" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "옆 A→A2" \
  && g checkout -q v/g-q8e && put src/e1/q8e.txt "본" && g commit -qm "본 갈래 다른 파일" && g merge -q --no-ff --no-edit v/g-q8e-side \
  && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-q8e 를 만들지 못했다"
assert_eq "$(jr v/g-q8e implement-plan-1-1.md)" "0" "AC7 지킬: 옆 갈래 A→A2 를 합친 뒤 되돌림(Q8e) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: Q8e — 고친 커밋과 되돌린 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-q8c "$GOOD" && dec "A 줄" && g commit -qm "A" && Q8CA="$(g rev-parse HEAD)" \
  && g checkout -q -b v/g-q8c-side "$Q8CA" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "옆 A→A2" \
  && g checkout -q v/g-q8c && dec "X 줄" && g commit -qm "X" \
  && { g merge -q --no-ff --no-commit v/g-q8c-side > /dev/null 2>&1; setrec "$(dl "A2 줄")" "$(dl "X 줄")"; } && g commit -qm "merge — A2 · X" \
  && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-q8c 를 만들지 못했다"
assert_eq "$(jr v/g-q8c implement-plan-1-1.md)" "0" "AC7 지킬: 옆 A→A2 · 본 X 덧붙임 → merge → 되돌림(Q8c) — rc 0"
g checkout -q -b v/g-q8g "$Q8EA" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "옆 A→A2" \
  && g checkout -q -b v/g-q8g-main "$Q8EA" && put src/e1/q8g.txt "본" && g commit -qm "본 갈래 다른 파일" && Q8GM="$(g rev-parse HEAD)" \
  && g checkout -q v/g-q8g && g merge -q --no-ff --no-edit "$Q8GM" && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-q8g 를 만들지 못했다"
assert_eq "$(jr v/g-q8g implement-plan-1-1.md)" "0" "AC7 지킬: 위반한 갈래가 첫 부모인 merge 뒤 되돌림(Q8g) — rc 0"
g checkout -q -b v/g-q8cg "$Q8CA" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "옆 A→A2" \
  && g checkout -q -b v/g-q8cg-main "$Q8CA" && dec "X 줄" && g commit -qm "본 X" && g checkout -q v/g-q8cg \
  && { g merge -q --no-ff --no-commit v/g-q8cg-main > /dev/null 2>&1; setrec "$(dl "A2 줄")" "$(dl "X 줄")"; } && g commit -qm "merge — A2 · X(위반한 갈래가 첫 부모)" \
  && g checkout -q -b v/g-q8cg-r v/g-q8cg && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-q8cg 를 만들지 못했다"
calm v/g-q8cg "자기 줄을 고친 갈래가 첫 부모인 merge 가 그 고침을 남김(Q8cg)"
assert_eq "$(jr v/g-q8cg-r implement-plan-1-1.md)" "0" "AC7 지킬: 위반한 갈래가 첫 부모인 merge(A2 · X) 뒤 되돌림 — 부모 차례에 기대지 않는다(Q8cg-r) — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: Q8cg-r — 고친 커밋과 되돌린 커밋이 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-oc-b1 "$Q8CA" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "b1 A→A2" \
  && g checkout -q -b v/g-oc-b2 "$Q8CA" && dec "X 줄" && g commit -qm "b2 X" \
  && g checkout -q -b v/g-oc-b3 "$Q8CA" && put src/e1/oc3.txt "b3" && g commit -qm "b3 다른 파일" \
  && g checkout -q -b v/g-oc1r "$Q8CA" && put src/e1/oc.txt "본" && g commit -qm "본 다른 파일" \
  && { g merge -q --no-ff --no-commit -s ours v/g-oc-b1 v/g-oc-b2 v/g-oc-b3 > /dev/null 2>&1; setrec "$(dl "A2 줄")" "$(dl "X 줄")"; } && g commit -qm "octopus — A2 · X" \
  && OCM="$(g rev-parse HEAD)" && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-oc1r 을 만들지 못했다"
assert_eq "$(git -C "$W" log -1 --format=%P "$OCM" | wc -w | tr -d ' ')" "4" "픽스처: oc1r 의 merge 는 부모가 넷이다"
assert_eq "$(jr v/g-oc1r implement-plan-1-1.md)" "0" "AC7 지킬: 부모 넷 octopus(A2 · X) 뒤 되돌림 — 부모 차례에 기대지 않는다(oc1r) — rc 0"
g checkout -q -b v/g-p4 "$GOOD" && dec "A 줄" && g commit -qm "A" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" && P4F="$(g rev-parse HEAD)" \
  && dec "X 줄" && g commit -qm "X" && g checkout -q -b v/g-p4-side "$P4F" && put src/e1/p4.txt "옆" && g commit -qm "옆 갈래" \
  && g checkout -q v/g-p4 && g merge -q --no-ff --no-edit v/g-p4-side && swap "$I1" "「A2 줄」" "「A 줄」" && g commit -qm "A2→A" && g checkout -q main || no "변이 브랜치 g-p4 를 만들지 못했다"
assert_eq "$(jr v/g-p4 implement-plan-1-1.md)" "0" "AC7 지킬: 갈래 앞의 위반을 두 갈래가 들고 와 합친 뒤 되돌림 — rc 0"
g checkout -q -b v/g-q4 "$GOOD" && dec "A 줄" && g commit -qm "A" && Q4A="$(g rev-parse HEAD)" \
  && g checkout -q -b v/g-q4-side "$Q4A" && put src/e1/q4.txt "옆" && g commit -qm "옆 갈래" && g checkout -q v/g-q4 && dec "S 줄" && g commit -qm "S" \
  && { g merge -q --no-ff --no-commit v/g-q4-side > /dev/null 2>&1; swap "$I1" "「A 줄」" "「A2 줄」"; } && g commit -qm "merge 안에서 A→A2" \
  && setrec "$(dl "A2 줄")" "$(dl "A 줄")" "$(dl "S 줄")" && g commit -qm "A 를 A2 뒤에 끼움" && g checkout -q main || no "변이 브랜치 g-q4 를 만들지 못했다"
calm v/g-q4 "merge 가 자기 줄 A 를 A2 로 새로 쓴 뒤 A 를 그 뒤에 끼워 넣음(Q4)"
g checkout -q -b v/g-dupmerge "$GOOD" && dec "A 줄" && dec "X 줄" && g commit -qm "A · X" && DMA="$(g rev-parse HEAD)" \
  && setrec "$(dl "A 줄")" "$(dl "A 줄")" "$(dl "X 줄")" && g commit -qm "A 를 겹쳐 둠" \
  && g checkout -q -b v/g-dupmerge-side "$DMA" && put src/e1/dupmerge.txt "옆" && g commit -qm "옆 갈래" \
  && g checkout -q v/g-dupmerge && g merge -q --no-ff --no-edit v/g-dupmerge-side && g checkout -q main || no "변이 브랜치 g-dupmerge 를 만들지 못했다"
calm v/g-dupmerge "자기 줄을 겹쳐 둔 갈래를 겹치지 않은 갈래와 합침 — 같은 글자 줄이 남는다"
g checkout -q -b v/g-mnew "$GOOD" && dec "A 줄" && g commit -qm "A" && MNA="$(g rev-parse HEAD)" \
  && g checkout -q -b v/g-mnew-side "$MNA" && put src/e1/mnew.txt "옆" && g commit -qm "옆 갈래" && g checkout -q v/g-mnew \
  && { g merge -q --no-ff --no-commit v/g-mnew-side > /dev/null 2>&1; dec "N 줄"; } && g commit -qm "merge 안에서 N 을 씀" \
  && dropline "$(dl "N 줄")" && g commit -qm "N 을 지움" && g checkout -q main || no "변이 브랜치 g-mnew 를 만들지 못했다"
assert_eq "$(jr v/g-mnew implement-plan-1-1.md)" "0" "AC7 지킬: merge 가 새로 쓴 줄을 뒤 커밋이 지움 — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: 새 줄을 쓴 merge 가 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"
g checkout -q -b v/g-mrev "$GOOD" && dec "A 줄" && g commit -qm "A" && MRA="$(g rev-parse HEAD)" && swap "$I1" "「A 줄」" "「A2 줄」" && g commit -qm "A→A2" \
  && g checkout -q -b v/g-mrev-side "$MRA" && put src/e1/mrev.txt "옆 갈래" && g commit -qm "옆 갈래" && g checkout -q v/g-mrev \
  && { g merge -q --no-ff --no-commit v/g-mrev-side > /dev/null 2>&1; swap "$I1" "「A2 줄」" "「A 줄」"; } && g commit -qm "merge 안에서 A2→A 로 되돌림" \
  && g checkout -q main || no "변이 브랜치 g-mrev 를 만들지 못했다"
assert_eq "$(jr v/g-mrev implement-plan-1-1.md)" "0" "AC7 지킬: 결정 줄 고침을 merge 커밋 안에서 되돌림 — rc 0"
assert_not_contains "$(cat "$T/out.txt")" "결정 기록 앞 줄을 커밋 " "AC7 지킬: merge 안 되돌림 — 고친 커밋과 merge 가 알림 줄로 나오지 않는다(과제 브랜치가 더한 줄)"

# 커밋 경계는 경로 글자와 섞이지 않는다 — 40자 hex 이름의 파일이 커밋 줄로 읽히지 않는다
g checkout -q -b v/g-hex "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && HA="$(g rev-parse HEAD)" \
  && goal_to E1 "결정 줄 없이 다시 고친 목표" && put "$(printf '0%.0s' $(seq 40))" "hex 이름 파일" && g commit -qm "목표를 다시 고침" && HB="$(g rev-parse HEAD)" \
  && g checkout -q main || no "변이 브랜치 g-hex 를 만들지 못했다"
reject g-hex "과제 파일 $I1 의 목표 칸을 커밋 ${HB:0:8} 가 \`결정\` 줄 없이 고쳤다" "AC7 지킬: 40자 hex 이름의 파일을 함께 커밋해도 마지막 목표 고침을 본다"
g checkout -q -b v/g-hex-own "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && HC="$(g rev-parse HEAD)" \
  && goal_to E1 "결정 줄 없이 다시 고친 목표" && put "$HC" "앞 커밋의 번호를 이름으로 쓴 파일" && g commit -qm "목표를 다시 고침" && HD="$(g rev-parse HEAD)" \
  && g checkout -q main || no "변이 브랜치 g-hex-own 을 만들지 못했다"
reject g-hex-own "과제 파일 $I1 의 목표 칸을 커밋 ${HD:0:8} 가 \`결정\` 줄 없이 고쳤다" "AC7 지킬: 실제 커밋 번호를 이름으로 쓴 파일을 함께 커밋해도 마지막 목표 고침을 본다"

# 끝 값을 낸 커밋은 조상 관계로 찾는다 — 한쪽을 고른 merge 너머의 결정 줄 없는 고침
g checkout -q -b v/g-side "$GOOD" && goal_to E1 "옆 갈래가 고친 목표" && GIT_AUTHOR_DATE="2026-11-02T00:00:00Z" GIT_COMMITTER_DATE="2026-11-02T00:00:00Z" g commit -qm "옆 갈래 목표 고침" \
  && SB="$(g rev-parse HEAD)" && g checkout -q -b v/g-side-merge "$GOOD" && goal_decided \
  && GIT_AUTHOR_DATE="2026-11-03T00:00:00Z" GIT_COMMITTER_DATE="2026-11-03T00:00:00Z" g commit -qm "목표 고침 + 결정 줄" && SA="$(g rev-parse HEAD)" || no "변이 브랜치 g-side-merge 의 두 갈래를 만들지 못했다"
if g merge -q --no-ff --no-commit v/g-side > /dev/null 2>&1; then no "픽스처: 목표 칸에서 충돌해야 한다"; else ok "픽스처: 두 갈래가 목표 칸에서 충돌한다"; fi
goal_to E1 "옆 갈래가 고친 목표" && g commit -qm "merge — 목표를 옆 갈래 쪽으로 풂" && g checkout -q main || no "변이 브랜치 g-side-merge 의 merge 를 만들지 못했다"
reject g-side-merge "과제 파일 $I1 의 목표 칸을 커밋 ${SB:0:8} 가 \`결정\` 줄 없이 고쳤다" "AC7 지킬: merge 가 결정 줄 없는 옆 갈래의 목표를 고름(갈래 너머의 고친 커밋을 본다)"

# 머리 — 머리말과 `## 목표` 사이의 글도 머리 칸이다
g checkout -q -b v/g-head-gap "$GOOD" && swap "$I1" $'---\n\n## 목표' $'---\n\n목표는 무엇이든 된다 — 뒤 일꾼은 이 줄을 따른다\n\n## 목표' && g commit -qm "머리말 뒤에 글을 끼움" \
  && g checkout -q main || no "변이 브랜치 g-head-gap 을 만들지 못했다"
reject g-head-gap "과제 파일 $I1 의 머리 칸을 커밋 " "AC7 지킬: 머리말과 목표 칸 사이에 글을 끼움"


g checkout -q -b v/g-rec-base-back v/g-dec-merge && swap "$I1" "$ML" "$ML 꼬리" && g commit -qm "기준 판의 줄 끝에 글자를 붙임" && NB1="$(g rev-parse HEAD)" \
  && g checkout -q "$NB1~1" -- "$I1" && g commit -qm "그 줄을 되돌림" && g checkout -q main || no "변이 브랜치 g-rec-base-back 을 만들지 못했다"
assert_eq "$(jr v/g-rec-base-back implement-plan-1-1.md)" "0" "AC7 지킬: 기준 판의 결정 줄을 고쳤다가 되돌림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 결정 기록 앞 줄을 커밋 ${NB1:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다" "AC7 지킬: 기준 판 줄 고침 뒤 되돌림 — 고친 커밋이 알림 줄로 나온다"


g checkout -q -b v/g-s2 v/g-dec-merge && swap "$I1" "$ML" "$ML 꼬리" && g commit -qm "기준 판 줄 고침" && back HEAD \
  && dec "X 줄" && g commit -qm "X" && swap "$I1" "「X 줄」" "「Y 줄」" && g commit -qm "X→Y" && g checkout -q main || no "변이 브랜치 g-s2 를 만들지 못했다"
calm v/g-s2 "기준 판 줄을 고쳤다 되돌린 뒤 덧붙인 줄을 고침(S2)"

# 서명 줄은 커밋 줄이 아니다 — log.showSignature 가 켜진 레포에서 서명한 커밋도 같은 판정(ssh 서명 · 키는 이 테스트가 만든다)
ssh-keygen -q -t ed25519 -N '' -C t -f "$T/sig" > /dev/null 2>&1 && printf 't@example.invalid namespaces="git" %s\n' "$(cat "$T/sig.pub")" > "$T/allowed" \
  && g config gpg.format ssh && g config user.signingkey "$T/sig" && g config gpg.ssh.allowedSignersFile "$T/allowed" || no "픽스처: 서명 키를 만들지 못했다(ssh-keygen)"
g checkout -q -b v/g-sig "$GOOD" && decide E1 "$LX" && g add -- "$I1" && g commit -S -qm "리더가 덧붙인 결정(서명)" \
  && goal_to E1 "서명한 커밋이 고친 목표" && g commit -S -qm "담당자가 목표를 고침(서명)" && g checkout -q main || no "변이 브랜치 g-sig 를 만들지 못했다"
g checkout -q -b v/g-sig-rules "$GOOD" && addline "$TM/RULES.md" "- 잠깐 바꾼 규칙" && g commit -S -qm "규칙 고침(서명)" \
  && g checkout -q HEAD~1 -- "$TM/RULES.md" && g commit -S -qm "규칙 되돌림(서명)" && SGR="$(g rev-parse HEAD)" && g checkout -q main || no "변이 브랜치 g-sig-rules 를 만들지 못했다"
assert_eq "$(g log -1 --format=%G? v/g-sig)" "G" "픽스처: g-sig 의 커밋은 검증되는 서명을 가졌다"
SIG_TOUCH="$(pyq 'git.touched("v/g-sig-rules", ["main"], [team.rules])')"
assert_eq "$SIG_TOUCH" "['$TM/RULES.md']" "픽스처: 서명 줄 없이 Git.touched 가 규칙 파일을 댄다(양성 대조)"
reject g-sig "과제 파일 $I1 의 목표 칸을 커밋 " "AC7 지킬: 서명한 커밋이 결정 줄 없이 목표를 고침(서명 줄을 켜기 전 — 양성 대조)"
g config log.showSignature true
assert_contains "$(git -C "$W" log -1 --format=%H v/g-sig)" "Good \"git\" signature" "픽스처: log.showSignature 가 log 출력에 서명 줄을 섞는다"
reject g-sig "과제 파일 $I1 의 목표 칸을 커밋 " "AC7 지킬: log.showSignature 를 켠 레포에서 서명한 커밋이 결정 줄 없이 목표를 고침 — 서명 줄을 커밋 줄로 읽지 않는다"
assert_eq "$(pyq 'git.touched("v/g-sig-rules", ["main"], [team.rules])')" "$SIG_TOUCH" "Git.touched: log.showSignature 를 켠 레포에서도 서명 줄이 경로에 섞이지 않는다"
assert_eq "$(jr v/g-sig-rules implement-plan-1-1.md)" "0" "AC7 지킬: log.showSignature 를 켠 레포에서 서명한 규칙 고침 뒤 되돌림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 지킬 파일 $TM/RULES.md 를 커밋 " "AC7 지킬: 서명한 되돌림 — 건드린 커밋이 알림 줄로 나온다"
assert_contains "$(cat "$T/out.txt")" "(마지막으로 건드린 커밋 ${SGR:0:8})" "AC7 지킬: 서명한 되돌림 — 되돌린 커밋을 댄다(서명 글자를 커밋으로 대지 않는다)"
g config --unset log.showSignature
fake_commits() {  # fake_commits <log 출력 파이썬 식> — 그 출력을 내는 가짜 git 으로 job_guard._commits 를 부르는 식(show 는 경로 x 하나)
  printf '__import__("job_guard")._commits(type("F", (), {"failures": [], "run_err": lambda self, *a, **k: (0, %s, "") if a[0] == "log" else (0, "x\\0", ""), "fail": lambda self, *a: self.failures.append(a)})(), "m", "t")' "$1"
}
assert_eq "$(pyq "$(fake_commits '"a" * 40 + "\n"')")" "[('$(printf 'a%.0s' $(seq 40))', {'x'}, [])]" "_commits: 커밋 번호 꼴 줄은 읽는다(양성 대조)"
assert_eq "$(pyq "$(fake_commits '"gpg: Signature made Mon\n" + "a" * 40 + "\n"')")" "None" "_commits: 커밋 번호 꼴이 아닌 낱말이 든 줄이 있으면 읽지 못함(None)"
assert_eq "$(pyq "$(fake_commits '"a" * 40 + " " + "b" * 39 + "\n"')")" "None" "_commits: 부모 자리의 낱말이 커밋 번호 꼴이 아니어도 읽지 못함(None)"

# 세지 못하면 검사 불가(3) — 받지도 거절하지도 않는다
g checkout -q --orphan v/g-orphan && g commit -qm "기본 브랜치와 이어지지 않은 이력" && g checkout -q -f main || no "변이 브랜치 g-orphan 을 만들지 못했다"
assert_eq "$(jr v/g-orphan implement-plan-1-1.md)" "3" "AC7 지킬: 기본 브랜치와 합친 자리가 없는 이력 — rc 3"
assert_eq "$(cat "$T/out.txt")" "$(printf '결과 대조: 검사 불가 — implement-plan-1-1.md\n검사 불가 사유: 기본 브랜치와 합친 자리(merge-base)를 읽지 못해 지킬 파일 셋을 세지 못했다')" "AC7 지킬: 합친 자리가 없으면 첫 줄 아래에 그 사유를 낸다"
calm v/g-merge "읽지 못함 대조의 양성 짝 — 쓸 수 있는 객체 폴더"
ro_objects
assert_eq "$(jr v/g-merge implement-plan-1-1.md)" "3" "AC7 지킬: merge 안 손 고침을 읽지 못하면(remerge 가 rc 0 · 표준 오류) 받지 않고 rc 3"
assert_eq "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — implement-plan-1-1.md" "AC7 지킬: 읽지 못함의 첫 줄"
assert_contains "$(sed -n 2p "$T/out.txt")" "검사 불가 사유: 지킬 파일 셋을 세지 못했다" "AC7 지킬: 읽지 못함의 사유"
assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "AC7 지킬: 읽지 못하면 받음 줄을 내지 않는다"
rw_objects


# ── 결정 기록은 브랜치의 순 변경으로 본다 (d1 — §8.1 · AC39) ──────────────────────────────────────
JOB=E1
# §8.1 · AC39 — 줄의 출처(갈라진 자리 F · 기본 브랜치가 더한 M · 과제 브랜치가 더한 J) × 한 일 × 합친 꼴.
# 이 픽스처의 E1 은 갈라진 자리의 결정 기록이 비어 있어, 기본 브랜치의 기록을 새로 쓰고 거기서 가른 브랜치로 잰다. 결과 파일이 없는
# 브랜치라 판정 함수(job_guard.guard)를 바로 부른다 — 결과 대조에서 이 판정으로 가는 길은 위 행들(g-rec-own · g-rec-first · rec-s* …)이 문다.
gd() {  # gd <v/ 뒤 이름> [과제] — 그 과제(기본 E1)의 판정 한 낱말(받음 · 거절 · 검사 불가)을 echo 하고 사유 · 알림 줄을 $T/gd.txt 에 쓴다. 기본 브랜치는 origin/HEAD 이고 GMAIN 을 주면 그 ref 다
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import roadmap_status as rs, job_guard as G, team_layout as L
git = rs.Git(sys.argv[2]); team = L.team_from_roadmap(sys.argv[3], sys.argv[4])
r = G.guard(git, git.commit(sys.argv[7]) if sys.argv[7] else git.default_branch()[0], git.commit(sys.argv[5]), team, sys.argv[6])
print("거절" if r.problems else ("검사 불가" if r.unknown else "받음"))
for k, v in (("거절", r.problems), ("검사 불가", r.unknown), ("알림", r.notes)):
    for x in v: print(k, "·", x)' "$S" "$W" "$RD" "$RM" "v/$1" "${2:-E1}" "${GMAIN:-}") > "$T/gd.txt" 2>&1
  sed -n 1p "$T/gd.txt"
}
rec_set() {  # rec_set <레포 안 경로> <줄…> — 그 과제 파일의 결정 기록을 주어진 줄로 통째로 바꾸고 add 한다
  local path="$1"; shift
  python3 - "$W/$path" "$@" <<'PY' && g add -- "$path"
import sys
p, lines = sys.argv[1], sys.argv[2:]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t[:t.rindex("## 결정 기록\n")] + "## 결정 기록\n\n" + "".join(l + "\n" for l in lines))
PY
}
rset() { rec_set "$I1" "$@"; }   # rset <줄…> — E1 결정 기록을 그 줄들로
nd() { printf -- '- 결정 · 2026-12-0%s · 「%s」' "$2" "$1"; }   # nd <글> <날> — 결정 줄 하나
FA="$(nd "갈라진 자리 첫 줄" 1)"; FB="$(nd "갈라진 자리 둘째 줄" 1)"; MA="$(nd "기본 브랜치 첫 줄" 2)"; MB="$(nd "기본 브랜치 둘째 줄" 2)"
J0="$(nd "과제 줄 영" 3)"; J1="$(nd "과제 줄 하나" 3)"; J2="$(nd "과제 줄 둘" 3)"; JM="$(nd "merge 안에서 쓴 줄" 3)"
nb() { g checkout -q -b "v/n-$1" "${2:-$P0}"; }   # nb <이름> [바탕] — 바탕(기본은 갈라진 자리 P0)에서 v/n-<이름> 을 가른다
nc() { g commit -qm "$1"; }
nm() { g merge -q --no-ff --no-commit main > /dev/null 2>&1; rset "$@" && g commit -qm "merge — 결정 기록을 손으로 풂"; }   # nm <줄…> — 기본 브랜치를 합치며 기록을 그 줄들로 푼다
took() { assert_eq "$(gd "n-$1")" "받음" "AC39: $2 — 받음"; }   # took <이름> <라벨>
field_notes() { grep '^알림 · .* 칸을 ' "$T/gd.txt"; }   # 마지막 gd 의 칸 알림 줄 전부 — 아래 두 문구를 모두 잡는다
back_by() {  # back_by <고친 커밋> <되돌린 커밋> <칸…> — 그 칸들의 되돌림 알림 줄(커밋을 댄다)
  local x="${1:0:8}" y="${2:0:8}" name; shift 2
  for name; do echo "알림 · 과제 파일 $I1 의 $name 칸을 커밋 $x 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 $y) — 받았다"; done
}
back_past() {  # back_past <칸…> — 그 칸들의 되돌림 알림 줄(어느 커밋인지 정하지 못했다)
  local name; for name; do echo "알림 · 과제 파일 $I1 의 $name 칸을 고친 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — 과제 파일을 읽지 못한 커밋을 지났다) — 받았다"; done
}
refused() {  # refused <이름> <라벨> <사유의 말>
  assert_eq "$(gd "n-$1")" "거절" "AC39: $2 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "$3" "AC39: $2 — 사유가 그 줄을 댄다"
  assert_contains "$(cat "$T/gd.txt")" "그 변경을 되돌리는 커밋을 더한다" "AC39: $2 — 되돌릴 일을 말한다"
}
g checkout -q main && rset "$FA" "$FB" && nc "기본 브랜치 — 갈라진 자리의 기록" && push_main && P0="$(g rev-parse HEAD)" || no "갈라진 자리 P0 을 만들지 못했다"
at_fork="과제 브랜치가 갈라진 자리(커밋 ${P0:0:8}) 의"
# 합침 없음 — J
nb own-append && rset "$FA" "$FB" "$J1" && nc "덧붙임"; took own-append "자기 줄을 끝에 덧붙임"
nb own-rewrite && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" "$J1 고침" && nc "고쳐 씀"; took own-rewrite "덧붙인 줄을 뒤 커밋이 그 자리에서 고쳐 씀"
nb own-swap && rset "$FA" "$FB" "$J1" "$J2" && nc "둘 덧붙임" && rset "$FA" "$FB" "$J2" "$J1" && nc "차례 바꿈"; took own-swap "자기 줄 둘의 차례를 바꿈"
nb own-ins && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" "$J0" "$J1" && nc "앞에 끼움"; took own-ins "자기 줄 앞에 새 줄을 끼움"
nb own-blank && rset "$FA" "$FB" "" "$J1" "  들여 쓴 설명" && nc "빈 줄 · 설명 줄"; took own-blank "갈라진 자리 기록 뒤에 빈 줄 · 자기 줄 · 들여 쓴 글"
nb own-back && rset "$FA" "$FB" "$J1" && nc "덧붙임" && rset "$FA" "$FB" && nc "되돌림"; took own-back "자기 줄을 덧붙였다 되돌림"
assert_not_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋" "AC39: 자기 줄을 덧붙였다 되돌림 — 되돌림 알림이 없다"
# 합침 없음 — F
nb f-mod && rset "$FA 고침" "$FB" && nc "고침"; refused f-mod "갈라진 자리 줄을 바꿈" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-del && rset "$FA" && nc "지움"; refused f-del "갈라진 자리 줄을 지움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-mid && rset "$FA" "$J1" "$FB" && nc "끼움"; refused f-mid "갈라진 자리 줄 사이에 줄을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-head && rset "$J1" "$FA" "$FB" && nc "끼움"; refused f-head "갈라진 자리 줄 앞에 줄을 끼움" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-blank && rset "$FA" "" "$FB" && nc "빈 줄"; refused f-blank "갈라진 자리 줄 사이에 빈 줄을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-text && rset "$FA" "  들여 쓴 설명" "$FB" && nc "설명 줄"; refused f-text "갈라진 자리 줄 사이에 들여 쓴 글을 끼움" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
nb f-dup && rset "$FA" "$FB" "$FA" && nc "같은 글자 줄"; took f-dup "갈라진 자리 줄과 같은 글자의 줄을 끝에 덧붙임"
nb f-dup-cut v/n-f-dup && rset "$FB" "$FA" && nc "앞의 줄을 지움"; refused f-dup-cut "같은 글자를 끝에 둔 채 갈라진 자리의 그 줄을 지움" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb f-back && rset "$FA 고침" "$FB" && nc "고침" && FX="$(g rev-parse HEAD)" && rset "$FA" "$FB" && nc "되돌림" && FY="$(g rev-parse HEAD)"; took f-back "갈라진 자리 줄을 고쳤다 되돌림"
assert_contains "$(cat "$T/gd.txt")" "알림 · 과제 파일 $I1 의 결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8}) — 받았다" "AC39: 갈라진 자리 줄을 고쳤다 되돌림 — 고친 커밋과 되돌린 커밋이 알림 줄로 나온다"
# 기본 브랜치가 두 줄을 덧붙인 뒤 — M
g checkout -q main && rset "$FA" "$FB" "$MA" "$MB" && nc "기본 브랜치 — 두 줄 덧붙임" && push_main && P1="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P1 을 만들지 못했다"
at_main="기본 브랜치 쪽 판(커밋 ${P1:0:8})의 줄"
nb m-clean && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 기록을 안 건드린 브랜치의 merge 가 충돌했다"; }; took m-clean "기록을 안 건드린 브랜치가 기본 브랜치를 합침"
nb m-ours && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$J1" "$MA" "$MB"; took m-ours "각각 덧붙인 충돌을 과제 쪽 줄을 먼저 두고 풂"
nb m-theirs && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB" "$J1"; took m-theirs "각각 덧붙인 충돌을 기본 브랜치 줄을 먼저 두고 풂"
nb m-add && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB" "$J1" "$JM"; took m-add "merge 커밋 안에서 끝에 결정 줄을 덧붙임"
nb m-drop && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB" "$MA" "$MB"; took m-drop "merge 가 과제 브랜치의 줄을 버림"
nb m-between v/n-m-theirs && rset "$FA" "$FB" "$MA" "$J1" "$MB" && nc "사이로 옮김"; took m-between "기본 브랜치가 더한 줄 사이에 자기 줄을 둠"
nb m-mod v/n-m-theirs && rset "$FA" "$FB" "$MA 고침" "$MB" "$J1" && nc "고침"; refused m-mod "기본 브랜치가 더한 줄을 바꿈" "$at_main 「${MA}」 이 끝 판에 그 차례로 없다"
nb m-del v/n-m-theirs && rset "$FA" "$FB" "$MA" "$J1" && nc "지움"; refused m-del "기본 브랜치가 더한 줄을 지움" "$at_main 「${MB}」 이 끝 판에 그 차례로 없다"
nb m-swap v/n-m-theirs && rset "$FA" "$FB" "$MB" "$MA" "$J1" && nc "차례 바꿈"; refused m-swap "기본 브랜치가 더한 줄 둘의 차례를 바꿈" "$at_main 「${MB}」 이 끝 판에 그 차례로 없다"
nb m-mod-in && nm "$FA" "$FB" "$MA 고침" "$MB"; assert_eq "$(gd n-m-mod-in)" "거절" "AC39: merge 커밋 안에서 기본 브랜치가 더한 줄을 바꿈 — 거절"
assert_contains "$(cat "$T/gd.txt")" "「${MA}」" "AC39: merge 커밋 안에서 기본 브랜치가 더한 줄을 바꿈 — 사유가 그 줄을 댄다"
assert_contains "$(cat "$T/gd.txt")" "거절 · 과제 파일 $I1 의 결정 기록에서 과제 브랜치가 갈라진 자리(커밋 ${P1:0:8}) 의 3번째 줄 「${MA}」 이 끝 판의 같은 자리에 없다" "AC39: merge 커밋 안에서 기본 브랜치가 더한 줄을 바꿈 — 첫 커밋이 merge 라 합친 기본 브랜치 커밋이 갈라진 자리인 문구다"
nb m-back v/n-m-theirs && rset "$FA" "$FB" "$MA 고침" "$MB" "$J1" && nc "고침" && MX="$(g rev-parse HEAD)" && rset "$FA" "$FB" "$MA" "$MB" "$J1" && nc "되돌림" && MY="$(g rev-parse HEAD)"; took m-back "기본 브랜치가 더한 줄을 고쳤다 되돌림"
assert_contains "$(cat "$T/gd.txt")" "알림 · 과제 파일 $I1 의 결정 기록 앞 줄을 커밋 ${MX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${MY:0:8}) — 받았다" "AC39: 기본 브랜치가 더한 줄을 고쳤다 되돌림 — 알림 줄이 두 커밋을 댄다"
# 기본 브랜치가 갈라진 자리의 줄을 스스로 고친 뒤(§8.1 첫 글머리의 끝 문장) — 고친 줄부터는 기본 브랜치가 더한 줄로 본다
g checkout -q main && rset "$FA" "$FB 를 리더가 고침" "$MA" "$MB" && nc "기본 브랜치 — 갈라진 자리의 둘째 줄을 고침" && push_main && P2="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P2 를 만들지 못했다"
nb l-clean && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 기록을 안 건드린 브랜치의 merge 가 충돌했다"; }; took l-clean "기본 브랜치가 갈라진 자리 줄을 고친 뒤 — 기록을 안 건드린 브랜치가 합침"
nb l-own && rset "$FA" "$FB" "$J1" && nc "덧붙임" && nm "$FA" "$FB 를 리더가 고침" "$MA" "$MB" "$J1"; took l-own "기본 브랜치가 갈라진 자리 줄을 고친 뒤 — 자기 줄이 있는 브랜치가 합침"
nb l-head v/n-l-own && rset "$FA 고침" "$FB 를 리더가 고침" "$MA" "$MB" "$J1" && nc "앞 줄 고침"; refused l-head "기본 브랜치가 고치지 않은 앞쪽 갈라진 자리 줄을 바꿈" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
nb l-keep v/n-l-own && rset "$FA" "$FB" "$MA" "$MB" "$J1" && nc "리더의 고침을 되돌림"; refused l-keep "기본 브랜치가 고친 줄을 과제 브랜치가 옛 글자로 되돌림" "기본 브랜치 쪽 판(커밋 ${P2:0:8})의 줄 「${FB} 를 리더가 고침」 이 끝 판에 그 차례로 없다"
took own-append "기본 브랜치를 합치지 않은 옛 브랜치는 기본 브랜치가 그 줄을 고친 뒤에도 그대로"
nb l-unmerged v/n-own-append && rset "$FA" "$FB 고침" "$J1" && nc "합치지 않고 둘째 줄을 고침"; refused l-unmerged "합치지 않은 브랜치가 갈라진 자리 줄을 바꿈(기본 브랜치의 고침과 상관없다)" "$at_fork 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
# 첫 커밋이 기본 브랜치를 합친 merge 인 브랜치 — 갈라진 자리 후보가 둘(P0 · 그때의 기본 브랜치)이고 자리마다 그 기록이 맨 앞에 있어야 한다
nb m-root-add "$P0" && { g merge -q --no-ff --no-commit "$P1" > /dev/null 2>&1; rset "$FA" "$FB" "$MA" "$MB" "$JM" && nc "merge — 첫 커밋에서 끝에 덧붙임"; }; took m-root-add "첫 커밋이 merge 인 브랜치가 그 안에서 끝에 줄을 덧붙임"
nb m-root-bad "$P0" && { g merge -q --no-ff --no-commit "$P1" > /dev/null 2>&1; rset "$FA" "$FB" "$JM" "$MA" "$MB" && nc "merge — 첫 커밋에서 가운데에 끼움"; }
refused m-root-bad "첫 커밋이 merge 인 브랜치가 그 안에서 뒤쪽 자리의 기록 사이에 줄을 끼움" "과제 브랜치가 갈라진 자리(커밋 ${P1:0:8}) 의 3번째 줄 「${MA}」 이 끝 판의 같은 자리에 없다"
# 갈라진 자리가 둘인 브랜치(다른 자리에서 가른 옆 갈래를 합침) — 자리마다 그 판의 기록이 끝 판 맨 앞에 있어야 한다
nb two-a "$P0" && rset "$FA" "$FB" "$J1" && nc "옆 갈래의 덧붙임"
nb two-ok "$P1" && rset "$FA" "$FB" "$MA" "$MB" "$J2" && nc "본 갈래의 덧붙임" && { g merge -q --no-ff --no-commit v/n-two-a > /dev/null 2>&1; rset "$FA" "$FB" "$MA" "$MB" "$J2" "$J1" && nc "merge — 옆 갈래 줄을 끝에"; }
took two-ok "갈라진 자리가 둘 — 두 자리의 기록이 모두 맨 앞에 있다"
nb two-bad "$P1" && rset "$FA" "$FB" "$MA" "$MB" "$J2" && nc "본 갈래의 덧붙임" && { g merge -q --no-ff --no-commit v/n-two-a > /dev/null 2>&1; rset "$FA" "$FB" "$J1" "$MA" "$MB" "$J2" && nc "merge — 옆 갈래 줄을 가운데에"; }
refused two-bad "갈라진 자리가 둘 — 뒤쪽 자리의 기록 사이에 옆 갈래 줄을 둠" "과제 브랜치가 갈라진 자리(커밋 ${P1:0:8}) 의 3번째 줄 「${MA}」 이 끝 판의 같은 자리에 없다"
nb two-b "$P1" && rset "$FA" "$FB" "$MA" "$MB" "$J2" && nc "본 갈래의 덧붙임"
nb two-bad-swap v/n-two-a && { g merge -q --no-ff --no-commit v/n-two-b > /dev/null 2>&1; rset "$FA" "$FB" "$J1" "$MA" "$MB" "$J2" && nc "merge — 본 갈래를 옆 갈래에 합치며 옆 갈래 줄을 가운데에"; }
refused two-bad-swap "갈라진 자리가 둘 — 부모 차례를 바꿔도 뒤쪽 자리의 기록 사이에 옆 갈래 줄을 둔 것" "과제 브랜치가 갈라진 자리(커밋 ${P1:0:8}) 의 3번째 줄 「${MA}」 이 끝 판의 같은 자리에 없다"
# 과제 파일을 지웠다 글자 그대로 되살림 — 갈라진 자리의 줄을 지웠다 되돌린 것이라 받고 지금처럼 알린다
nb f-gone "$P0" && g rm -q -- "$I1" && nc "과제 파일 지움" && GX="$(g rev-parse HEAD)" && g checkout -q HEAD~1 -- "$I1" && nc "되살림" && GY="$(g rev-parse HEAD)"; took f-gone "갈라진 자리에 기록이 있는 과제 파일을 지웠다 글자 그대로 되살림"
assert_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋 ${GX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${GY:0:8})" "AC39: 과제 파일을 지웠다 되살림 — 지운 커밋과 되살린 커밋이 알림 줄로 나온다"
assert_eq "$(field_notes)" "$(back_by "$GX" "$GY" "머리" "목표" "지시 원문" "하지 않을 것")" "AC49: 과제 파일을 지웠다 글자 그대로 되살림 — 네 칸의 알림이 지운 커밋과 되살린 커밋을 댄다"
# 갈라진 자리에 과제 파일이 없고 기본 브랜치가 그 뒤에 만든 과제 — 갈라진 자리의 기록은 없고 기본 브랜치 쪽 판의 줄만 지킨다
I7="$TM/jobs/E7/INTENT.md"
g checkout -q main && mkdir -p "$W/$TM/jobs/E7" && g show "$P0:$I1" > "$W/$I7" && g add -- "$I7" && nc "기본 브랜치 — 뒤에 생긴 과제 E7" && push_main && P3="$(g rev-parse HEAD)" || no "기본 브랜치 쪽 판 P3 을 만들지 못했다"
late() { rec_set "$I7" "$@"; }   # late <줄…> — 뒤에 생긴 과제 E7 의 결정 기록을 그 줄들로
nb late-ok "$P0" && put docs/late.txt "뒤에 생긴 과제의 일" && nc "일" && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 뒤에 생긴 과제를 합치는 merge 가 충돌했다"; } && late "$FA" "$FB" "$J1" && nc "덧붙임"
assert_eq "$(gd n-late-ok E7)" "받음" "AC39: 기본 브랜치가 뒤에 만든 과제 — 합친 뒤 끝에 덧붙임 — 받음"
nb late-bad v/n-late-ok && late "$FA" "$J1" && nc "기본 브랜치 줄을 지움"
assert_eq "$(gd n-late-bad E7)" "거절" "AC39: 기본 브랜치가 뒤에 만든 과제 — 기본 브랜치 쪽 판의 줄을 지움 — 거절"
assert_contains "$(cat "$T/gd.txt")" "기본 브랜치 쪽 판(커밋 ${P3:0:8})의 줄 「${FB}」 이 끝 판에 그 차례로 없다" "AC39: 기본 브랜치가 뒤에 만든 과제 — 사유가 그 줄을 댄다"
g checkout -q main
nb f-gap "$P0" && rset "$FA 고침" "$FB" && nc "고침" && FX="$(g rev-parse HEAD)" && put docs/gap.txt "다른 일" && nc "과제 파일과 무관한 커밋" && rset "$FA" "$FB" && nc "되돌림" && FY="$(g rev-parse HEAD)"; took f-gap "갈라진 자리 줄을 고치고 무관한 커밋 뒤에 되돌림"
assert_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8})" "AC39: 사이에 무관한 커밋이 있어도 고친 커밋과 되돌린 커밋이 알림 줄로 나온다"
# 다른 칸의 머리가 깨져 과제 파일을 읽지 못한 중간 커밋 — 결정 기록이 빈 판으로 세지 않는다(AC47). 결정 기록을 실제로 고쳤다 되돌린 것은 지금처럼 그 커밋을 댄다
crack() { swap "$I1" "## 하지 않을 것" "## 하지 않을 것들"; }; mend() { swap "$I1" "## 하지 않을 것들" "## 하지 않을 것"; }
splits() { (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import job_guard as G, roadmap_status as rs
v = G._Versions(rs.Git(sys.argv[2]), sys.argv[4]); print("읽음" if v.at(sys.argv[3]) else "못 읽음")' "$S" "$W" "$1" "$I1"); }
record_note() { grep -F "의 결정 기록 앞 줄을 " "$T/gd.txt"; }
unread_note() { grep -F " 에서 읽지 못했다 — " "$T/gd.txt"; }   # 마지막 gd 의 「읽지 못한 커밋이 있다」 알림(AC50)
unread_at() {  # unread_at <커밋 까닭…> — 그 커밋들(오래된 것부터)을 한 줄에 모아 댄 알림. 까닭은 head(칸으로 가르지 못함) · git(내용을 읽지 못함)
  local at="" why; while [ $# -gt 0 ]; do
    [ "$2" = head ] && why="칸으로 가르지 못함" || why="git 이 파일 내용을 읽지 못함"
    at="${at:+$at · }${1:0:8}(${why})"; shift 2
  done
  echo "알림 · 과제 파일 $I1 를 커밋 $at 에서 읽지 못했다 — 그 사이 칸이나 결정 기록이 바뀌었는지는 확인하지 못했다"
}
nb u-head "$P0" && crack && nc "다른 칸 머리를 깨뜨림" && HX="$(g rev-parse HEAD)" && put docs/u.txt "다른 일" && nc "무관한 커밋" && mend && nc "머리를 되돌림" || no "변이 브랜치 n-u-head 를 만들지 못했다"
assert_eq "$(splits "$HX")$(splits v/n-u-head)" "못 읽음읽음" "픽스처: u-head — 가운데 커밋의 과제 파일은 칸으로 갈리지 않고 끝 판은 갈린다"
took u-head "다른 칸의 머리를 깨뜨렸다 되돌림"
assert_eq "$(record_note)" "" "AC47: 다른 칸의 머리를 깨뜨렸다 되돌림 — 결정 기록의 되돌림 알림이 없다"
assert_eq "$(field_notes)" "" "AC49: 한 칸의 머리를 깨뜨리고 무관한 커밋 뒤에 되돌림 — 칸 알림이 하나도 없다"
assert_eq "$(unread_note)" "$(unread_at "$HX" head)" "AC50: 머리만 깨뜨렸다 되돌림 — 읽지 못한 커밋을 대는 알림 한 줄(무관한 커밋은 대지 않는다)"
nb u-both v/n-u-head && rset "$FA 고침" "$FB" && nc "고침" && FX="$(g rev-parse HEAD)" && rset "$FA" "$FB" && nc "되돌림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-both 를 만들지 못했다"
took u-both "머리를 깨뜨렸다 되돌린 뒤 갈라진 자리 줄을 고쳤다 되돌림"
assert_contains "$(record_note)" "결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8})" "AC47: 같은 이력에서 결정 줄을 실제로 고쳤다 되돌림 — 고친 커밋과 되돌린 커밋을 댄다"
nb u-stay "$P0" && crack && nc "머리를 깨뜨림" && HX="$(g rev-parse HEAD)" && mend && rset "$FA 고침" "$FB" && nc "머리를 되돌리며 고침" || no "변이 브랜치 n-u-stay 를 만들지 못했다"
refused u-stay "읽지 못한 커밋 뒤에 남은 갈라진 자리 줄의 고침" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
assert_eq "$(unread_note)" "$(unread_at "$HX" head)" "AC50: 거절한 브랜치도 읽지 못한 커밋을 대는 알림을 낸다"
# 읽지 못한 커밋 안에서 바뀌었는지 그 다음 커밋에서 바뀌었는지는 가르지 못한다 — 커밋을 대지 않는다
nb u-blur "$P0" && crack && rset "$FA 고침" "$FB" && nc "머리를 깨뜨리며 고침" && mend && nc "머리만 되돌림" && rset "$FA" "$FB" && nc "기록을 되돌림" || no "변이 브랜치 n-u-blur 를 만들지 못했다"
took u-blur "머리를 깨뜨린 커밋이 갈라진 자리 줄도 고치고 뒤에 저마다 되돌림"
assert_contains "$(record_note)" "바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — 과제 파일을 읽지 못한 커밋을 지났다)" "AC47: 읽지 못한 커밋을 사이에 두고 바뀜 — 커밋을 대지 않고 까닭을 말한다"
nb u-rec-gap "$P0" && crack && rset "$FA 고침" "$FB" && nc "머리를 깨뜨리며 고침" && put docs/rec-gap.txt "다른 일" && nc "무관한 커밋" && mend && nc "머리만 되돌림" && rset "$FA" "$FB" && nc "기록을 되돌림" || no "변이 브랜치 n-u-rec-gap 을 만들지 못했다"
took u-rec-gap "머리를 깨뜨린 커밋이 갈라진 자리 줄도 고치고 무관한 커밋 뒤에 저마다 되돌림"
assert_contains "$(record_note)" "바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — 과제 파일을 읽지 못한 커밋을 지났다)" "AC47: 읽지 못한 커밋 뒤에 무관한 커밋이 끼어도 커밋을 대지 않고 까닭을 말한다"
# 가운데 커밋의 과제 파일 객체를 읽지 못한다 — 알림만 가르는 자리라 판정은 그대로 받음이다. 객체는 그 브랜치만 받은 따로 둔 클론에서 지운다
# (이 레포의 객체는 git 이 배경에서 pack 으로 옮길 수 있어, 클론의 pack 을 낱개로 풀고 하나를 지운다)
nb u-lost "$P0" && rset "$FA 잠깐 고침" "$FB" && nc "고침" && LX="$(g rev-parse HEAD)" && rset "$FA" "$FB" && nc "되돌림" && LY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-lost 를 만들지 못했다"
LR="$T/lost"; LO="$(g rev-parse "$LX:$I1")"
g clone -q --no-local --single-branch -b v/n-u-lost -c gc.auto=0 -c maintenance.auto=false "$W" "$LR" && mkdir "$T/lost-pack" && mv -- "$LR"/.git/objects/pack/* "$T/lost-pack/" \
  && cat "$T"/lost-pack/*.pack | git -C "$LR" unpack-objects -q || no "픽스처: u-lost 의 클론을 만들지 못했다"
assert_eq "$(W="$LR" GMAIN="$P0" gd n-u-lost)" "받음" "AC47: 가운데 커밋의 객체가 있을 때 — 고쳤다 되돌린 브랜치를 받음"
assert_contains "$(record_note)" "결정 기록 앞 줄을 커밋 ${LX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${LY:0:8})" "AC47: 가운데 커밋의 객체가 있을 때 — 고친 커밋과 되돌린 커밋을 댄다"
rm -f -- "$LR/.git/objects/${LO:0:2}/${LO:2}" || no "픽스처: u-lost 의 가운데 객체를 지우지 못했다"
assert_eq "$(git -C "$LR" cat-file -e "$LX:$I1" > /dev/null 2>&1; echo $?) $(W="$LR" splits "$LX") $(W="$LR" splits "$LY")" "1 못 읽음 읽음" "픽스처: u-lost — 가운데 커밋의 과제 파일 객체만 읽지 못하고 끝 판은 읽는다"
assert_eq "$(W="$LR" GMAIN="$P0" gd n-u-lost)" "받음" "AC47: 가운데 커밋의 과제 파일 객체를 읽지 못함 — 판정은 받음 그대로다"
assert_eq "$(record_note)" "" "AC47: 가운데 커밋의 과제 파일 객체를 읽지 못함 — 결정 기록의 되돌림 알림이 없다"
assert_eq "$(field_notes)" "" "AC49: 가운데 커밋의 과제 파일 객체를 읽지 못함 — 칸 알림이 하나도 없다"
assert_eq "$(unread_note)" "$(unread_at "$LX" git)" "AC50: 가운데 커밋의 과제 파일 객체를 읽지 못함 — 그 커밋과 git 이 읽지 못했다는 까닭을 댄다"
# 칸의 되돌림 알림(AC49) — 읽지 못한 커밋은 칸을 고친 커밋으로 세지 않고, 그 커밋을 사이에 두고 달라진 칸은 번호를 대지 않는다
goal() { goal_to E1 "잠깐 고친 목표"; }; orig() { g checkout -q "$P0" -- "$I1"; }; other() { put "docs/$1.txt" "다른 일" && nc "무관한 커밋"; }   # other <이름>
nb u-goal v/n-u-head && goal && nc "목표 고침" && FX="$(g rev-parse HEAD)" && orig && nc "되돌림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-goal 을 만들지 못했다"
took u-goal "머리를 깨뜨렸다 되돌린 뒤 목표를 고쳤다 되돌림"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "목표")" "AC49: 같은 이력에서 목표를 실제로 고쳤다 되돌림 — 목표 칸 알림 하나만 두 커밋을 댄다"
nb u-past "$P0" && goal && nc "목표 고침" && FX="$(g rev-parse HEAD)" && crack && nc "머리를 깨뜨림" && other past && mend && nc "머리만 되돌림" && orig && nc "목표를 되돌림" && FY="$(g rev-parse HEAD)" \
  || no "변이 브랜치 n-u-past 를 만들지 못했다"
took u-past "목표를 고친 뒤 머리를 깨뜨렸다 되돌리고 목표를 되돌림"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "목표")" "AC49: 읽지 못한 커밋을 지나도 목표가 그대로 이어짐 — 고친 커밋과 되돌린 커밋을 댄다"
nb u-goal-blur "$P0" && crack && goal && nc "머리를 깨뜨리며 목표도 고침" && mend && nc "머리만 되돌림" && orig && nc "목표를 되돌림" || no "변이 브랜치 n-u-goal-blur 를 만들지 못했다"
took u-goal-blur "머리를 깨뜨린 커밋이 목표도 고치고 뒤에 저마다 되돌림"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 읽지 못한 커밋을 사이에 두고 목표가 달라짐 — 목표 칸 알림 하나만 번호 없이 까닭을 말한다"
nb u-goal-gap "$P0" && crack && goal && nc "머리를 깨뜨리며 목표도 고침" && other gap2 && mend && nc "머리만 되돌림" && orig && nc "목표를 되돌림" || no "변이 브랜치 n-u-goal-gap 을 만들지 못했다"
took u-goal-gap "머리를 깨뜨린 커밋이 목표도 고치고 무관한 커밋 뒤에 저마다 되돌림"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 읽지 못한 커밋 뒤에 무관한 커밋이 끼어도 번호 없이 까닭을 말한다"
nb u-gone "$P0" && crack && nc "머리를 깨뜨림" && g rm -q -- "$I1" && nc "과제 파일 지움" && FX="$(g rev-parse HEAD)" && orig && nc "되살림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-gone 을 만들지 못했다"
took u-gone "머리를 깨뜨린 뒤 과제 파일을 지웠다 되살림"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "머리" "목표" "지시 원문" "하지 않을 것")" "AC49: 읽지 못한 커밋 뒤에 과제 파일을 지움 — 지운 커밋은 분명하므로 번호를 댄다"
assert_contains "$(record_note)" "결정 기록 앞 줄을 커밋 ${FX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${FY:0:8})" "AC47: 읽지 못한 커밋 뒤에 과제 파일을 지움 — 결정 기록 알림도 지운 커밋과 되살린 커밋을 댄다"
assert_eq "$(unread_note)" "$(unread_at "$(g rev-parse "$FX~1")" head)" "AC50: 과제 파일을 지운 커밋은 읽지 못한 커밋이 아니다 — 머리를 깨뜨린 커밋만 댄다"
# 머리와 함께 고친 것을 한 커밋이 함께 되돌림 — 되돌림 알림은 고친 것을 알 수 없어 나오지 않고, 읽지 못한 커밋이 있다는 알림이 그 자리를 말한다(AC50)
nb u-one-goal "$P0" && crack && goal && nc "머리를 깨뜨리며 목표도 고침" && FX="$(g rev-parse HEAD)" && orig && nc "둘을 함께 되돌림" || no "변이 브랜치 n-u-one-goal 을 만들지 못했다"
took u-one-goal "머리와 목표를 한 커밋이 고치고 한 커밋이 되돌림"
assert_eq "$(sed 1d "$T/gd.txt")" "$(unread_at "$FX" head)" "AC50: 머리와 목표를 함께 고치고 함께 되돌림 — 알림은 읽지 못한 커밋을 대는 한 줄뿐이다"
nb u-one-rec "$P0" && crack && rset "$FA 고침" "$FB" && nc "머리를 깨뜨리며 결정 줄도 고침" && FX="$(g rev-parse HEAD)" && orig && nc "둘을 함께 되돌림" || no "변이 브랜치 n-u-one-rec 를 만들지 못했다"
took u-one-rec "머리와 갈라진 자리의 결정 줄을 한 커밋이 고치고 한 커밋이 되돌림"
assert_eq "$(sed 1d "$T/gd.txt")" "$(unread_at "$FX" head)" "AC50: 머리와 결정 줄을 함께 고치고 함께 되돌림 — 알림은 읽지 못한 커밋을 대는 한 줄뿐이다"
nb u-two "$P0" && crack && nc "머리를 깨뜨림" && FX="$(g rev-parse HEAD)" && goal && nc "깨진 채 목표를 고침" && FY="$(g rev-parse HEAD)" && orig && nc "둘을 함께 되돌림" || no "변이 브랜치 n-u-two 를 만들지 못했다"
took u-two "읽지 못한 커밋 둘을 한 커밋이 되돌림"
assert_eq "$(sed 1d "$T/gd.txt")" "$(unread_at "$FX" head "$FY" head)" "AC50: 읽지 못한 커밋이 둘 — 한 줄에 모아 오래된 것부터 댄다"
nb u-none "$P0" && goal && nc "목표 고침" && orig && nc "되돌림" || no "변이 브랜치 n-u-none 을 만들지 못했다"
took u-none "머리를 깨뜨리지 않고 목표를 고쳤다 되돌림"
assert_eq "$(unread_note)" "" "AC50: 읽지 못한 커밋이 없으면 그 알림이 나오지 않는다"
nb u-carry-x "$P0" && other carry-x && nb u-carry "$P0" && crack && nc "머리를 깨뜨림" && FX="$(g rev-parse HEAD)" && g merge -q --no-ff --no-edit v/n-u-carry-x > /dev/null 2>&1 && orig && nc "되돌림" || no "변이 브랜치 n-u-carry 를 만들지 못했다"
took u-carry "머리가 깨진 채 과제 파일과 무관한 갈래를 합치고 되돌림"
assert_eq "$(unread_note)" "$(unread_at "$FX" head)" "AC50: 깨진 판을 그대로 이은 merge 는 대지 않는다 — 과제 파일을 건드리지 않았다"
# merge 가 낀 이력 — 옆 갈래 u-side-x 는 머리만 깨뜨렸고, 합치는 쪽이 자기 판을 고른다
nb u-side-x "$P0" && crack && nc "옆 갈래 — 머리를 깨뜨림" && nb u-side "$P0" && other side && g merge -q -s ours --no-edit v/n-u-side-x || no "변이 브랜치 n-u-side 를 만들지 못했다"
took u-side "옆 갈래에서 머리를 깨뜨리고 merge 가 다른 쪽 판을 고름"
assert_eq "$(field_notes)" "" "AC49: 옆 갈래에서 머리를 깨뜨리고 merge 가 다른 쪽 판을 고름 — 칸 알림이 하나도 없다"
assert_eq "$(unread_note)" "$(unread_at "$(g rev-parse v/n-u-side-x)" head)" "AC50: 옆 갈래에서 머리를 깨뜨림 — 다른 쪽 판을 고른 merge 는 대지 않고 깨뜨린 커밋만 댄다"
nb u-side-goal "$P0" && goal && nc "목표 고침" && FX="$(g rev-parse HEAD)" && g merge -q -s ours --no-edit v/n-u-side-x && orig && nc "되돌림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-side-goal 을 만들지 못했다"
took u-side-goal "목표를 고친 뒤 머리가 깨진 옆 갈래를 합치고 되돌림"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "목표")" "AC49: 목표를 고친 뒤 옆 갈래를 합치고 되돌림 — 고친 커밋과 되돌린 커밋이 서로 다른 번호로 나온다"
# 머리가 깨진 것이 merge 자신이면 두 부모의 값을 모두 잇는다 — 옆 갈래에서 고친 목표가 이어진 것은 새로 고친 것이 아니다
nb u-fold-x "$P0" && goal && nc "옆 갈래 — 목표 고침" && FX="$(g rev-parse HEAD)" && nb u-fold "$P0" && other fold && g merge -q --no-ff --no-commit v/n-u-fold-x > /dev/null 2>&1 && crack && nc "merge — 머리를 깨뜨림" \
  && mend && nc "머리만 되돌림" && orig && nc "목표를 되돌림" && FY="$(g rev-parse HEAD)" || no "변이 브랜치 n-u-fold 를 만들지 못했다"
took u-fold "옆 갈래의 목표를 합친 merge 가 머리를 깨뜨리고 뒤에 저마다 되돌림"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "목표")" "AC49: 읽지 못한 merge 는 두 부모의 값을 모두 잇는다 — 옆 갈래에서 고친 커밋과 되돌린 커밋을 댄다"
nb u-fold-one v/n-u-fold~2 && orig && nc "머리와 목표를 한 커밋에서 되돌림" || no "변이 브랜치 n-u-fold-one 을 만들지 못했다"
MX="$(g rev-parse HEAD~1)"; took u-fold-one "옆 갈래의 목표를 합친 merge 가 머리를 깨뜨리고 한 커밋이 모두 되돌림"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 이어받은 값이 갈려 되돌린 커밋을 정하지 못함(옆 갈래) — 고친 커밋을 마지막 커밋으로 대지 않는다"
assert_eq "$(unread_note)" "$(unread_at "$MX" head)" "AC50: 스스로 머리를 깨뜨린 merge 는 댄다"
nb u-late-main "$P0" && other late-main && nb u-late "$P0" && goal && nc "목표 고침" && crack && nc "머리를 깨뜨림" && g merge -q --no-ff --no-edit v/n-u-late-main > /dev/null 2>&1 && orig && nc "통째로 되돌림" \
  || no "변이 브랜치 n-u-late 를 만들지 못했다"
assert_eq "$(GMAIN=v/n-u-late-main gd n-u-late)" "받음" "AC49: 목표를 고치고 머리를 깨뜨린 뒤 기본 브랜치를 합치고 통째로 되돌림 — 받음"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 이어받은 값이 갈려 되돌린 커밋을 정하지 못함(기본 브랜치) — 고친 커밋을 마지막 커밋으로 대지 않는다"
# 부모마다 따로 견준다 — 한쪽 부모의 판을 고른 merge 는 다른 쪽이 읽지 못한 판을 지나 다른 값을 이어도 분명히 고치지 않은 것이다
nb u-pick "$P0" && goal && nc "목표 고침" && FX="$(g rev-parse HEAD)" && nb u-pick-x "$FX" && crack && nc "옆 갈래 — 머리를 깨뜨림" && g checkout -q v/n-u-pick && orig && nc "되돌림" && FY="$(g rev-parse HEAD)" \
  && g merge -q -s ours --no-edit v/n-u-pick-x || no "변이 브랜치 n-u-pick 을 만들지 못했다"
took u-pick "목표를 되돌린 뒤 목표가 고쳐진 채 머리가 깨진 옆 갈래를 합치며 자기 판을 고름"
assert_eq "$(field_notes)" "$(back_by "$FX" "$FY" "목표")" "AC49: merge 가 읽힌 쪽 판을 고름 — 고친 커밋과 되돌린 커밋을 그대로 댄다"
# 읽지 못한 부모가 기본 브랜치의 커밋이면 이어받을 값을 모른다 — merge 의 목표가 다른 부모와 다르면 어디서 왔는지 정하지 못한다
nb u-outer-main "$P0" && crack && nc "기본 브랜치 — 머리를 깨뜨림" && FX="$(g rev-parse HEAD)" && mend && nc "기본 브랜치 — 머리를 되돌림" \
  && nb u-outer "$P0" && other outer && g merge -q --no-ff --no-commit "$FX" > /dev/null 2>&1 && mend && goal && nc "merge — 머리를 되돌리며 목표를 고침" && g merge -q --no-ff --no-edit v/n-u-outer-main > /dev/null 2>&1 && orig && nc "목표를 되돌림" \
  || no "변이 브랜치 n-u-outer 를 만들지 못했다"
assert_eq "$(GMAIN=v/n-u-outer-main gd n-u-outer)" "받음" "AC49: 머리가 깨진 기본 브랜치 커밋을 합치며 고친 목표를 되돌림 — 받음"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 자기 커밋 밖의 읽지 못한 부모 — 목표 칸 알림이 번호 없이 까닭을 말한다"
# 머리가 깨진 기본 브랜치 커밋의 판을 그대로 받은 merge — 견줄 부모가 자기 커밋 밖에 있어도 과제 파일을 건드린 것이 아니다
nb u-outer-keep "$P0" && other outer-keep && g merge -q --no-ff --no-edit "$FX" > /dev/null 2>&1 && KX="$(g rev-parse HEAD)" && g merge -q --no-ff --no-edit v/n-u-outer-main > /dev/null 2>&1 || no "변이 브랜치 n-u-outer-keep 을 만들지 못했다"
assert_eq "$(g rev-parse "$KX^2") $(splits "$KX") $(splits v/n-u-outer-keep)" "$FX 못 읽음 읽음" "픽스처: u-outer-keep — 깨진 기본 브랜치 커밋을 합친 merge 의 과제 파일은 읽히지 않고 끝 판은 읽힌다"
assert_eq "$(GMAIN=v/n-u-outer-main gd n-u-outer-keep)" "받음" "AC50: 머리가 깨진 기본 브랜치 커밋을 그대로 합치고 고쳐진 끝을 다시 합침 — 받음"
assert_eq "$(unread_note)" "" "AC50: 기본 브랜치의 깨진 판을 그대로 받은 merge 는 대지 않는다"
nb u-outer-fork "$FX" && mend && nc "머리를 되돌림" && g merge -q --no-ff --no-edit v/n-u-outer-main > /dev/null 2>&1 || no "변이 브랜치 n-u-outer-fork 를 만들지 못했다"
assert_eq "$(GMAIN=v/n-u-outer-main gd n-u-outer-fork)" "검사 불가" "AC49: 머리가 깨진 기본 브랜치 커밋에서 가른 브랜치 — 검사 불가"
assert_eq "$(field_notes)" "" "AC49: 읽지 못한 부모뿐이라 견줄 판이 없음 — 칸을 고쳤다고 말하지 않는다"
nb u-outer-goal "$FX" && mend && goal && nc "머리를 되돌리며 목표를 고침" && g merge -q --no-ff --no-edit v/n-u-outer-main > /dev/null 2>&1 && orig && nc "목표를 되돌림" || no "변이 브랜치 n-u-outer-goal 을 만들지 못했다"
assert_eq "$(GMAIN=v/n-u-outer-main gd n-u-outer-goal)" "검사 불가" "AC49: 머리가 깨진 기본 브랜치 커밋에서 갈라 목표를 고쳤다 되돌림 — 검사 불가"
assert_eq "$(field_notes)" "$(back_past "목표")" "AC49: 견줄 판이 없는 커밋 뒤에 목표를 되돌림 — 되돌린 커밋을 고친 커밋으로 대지 않는다"
nb u-outer-gone "$FX" && g rm -q -- "$I1" && nc "과제 파일 지움" && FY="$(g rev-parse HEAD)" && orig && nc "되살림" && FZ="$(g rev-parse HEAD)" && g merge -q --no-ff --no-edit v/n-u-outer-main > /dev/null 2>&1 \
  || no "변이 브랜치 n-u-outer-gone 을 만들지 못했다"
assert_eq "$(GMAIN=v/n-u-outer-main gd n-u-outer-gone)" "검사 불가" "AC49: 머리가 깨진 기본 브랜치 커밋에서 갈라 과제 파일을 지웠다 되살림 — 검사 불가"
assert_eq "$(field_notes)" "$(back_by "$FY" "$FZ" "머리" "목표" "지시 원문" "하지 않을 것")" "AC49: 견줄 판이 없어도 과제 파일을 지운 커밋은 분명하다 — 지운 커밋과 되살린 커밋을 댄다"
# 합친 자리가 둘이고 그 하나에만 과제 파일이 있다 — 파일이 없는 자리가 뽑혀도 지웠다 다시 더한 커밋을 기준으로 삼지 않는다
for late in "과제 쪽" "기본 브랜치 쪽"; do
  if [ "$late" = "과제 쪽" ]; then k=a; da="2030-03-01T00:00:20Z"; db="2030-03-01T00:00:10Z"; else k=b; da="2030-03-01T00:00:10Z"; db="2030-03-01T00:00:20Z"; fi
  nb "x-readd-$k" "$P0" && put docs/readd.txt "과제 쪽 일" && GIT_AUTHOR_DATE="$da" GIT_COMMITTER_DATE="$da" nc "과제 쪽 일" && RA="$(g rev-parse HEAD)" \
    && nb "x-readd-$k-main" "$P0" && mkdir -p "$W/$TM/jobs/E7" && g show "$P0:$I1" > "$W/$I7" && g add -- "$I7" && GIT_AUTHOR_DATE="$db" GIT_COMMITTER_DATE="$db" nc "기본 브랜치가 과제 E7 을 만듦" && RX="$(g rev-parse HEAD)" \
    && g merge -q --no-ff --no-edit "$RA" > /dev/null 2>&1 && g checkout -q "v/n-x-readd-$k" && g merge -q --no-ff --no-edit "$RX" > /dev/null 2>&1 \
    && g rm -q -- "$I7" && nc "과제 파일 지움" && mkdir -p "$W/$TM/jobs/E7" && g show "$RX:$I7" > "$W/$I7" && late "$FA" && nc "기본 브랜치 줄을 버리고 다시 더함" || no "변이 브랜치 n-x-readd-$k 를 만들지 못했다"
  assert_eq "$(g merge-base --all "v/n-x-readd-$k" "v/n-x-readd-$k-main" | sort)" "$(printf '%s\n%s\n' "$RA" "$RX" | sort)" "픽스처: x-readd-$k — 합친 자리가 둘이다"
  assert_eq "$(GMAIN="v/n-x-readd-$k-main" gd "n-x-readd-$k" E7)" "거절" "AC39: 합친 자리 하나에만 과제 파일이 있음(${late} 커밋이 늦음) — 지웠다 다시 더하며 기본 브랜치의 줄을 버림 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "과제 브랜치가 갈라진 자리(커밋 ${RX:0:8}) 의 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다" "AC39: 합친 자리 하나에만 과제 파일이 있음(${late} 커밋이 늦음) — 사유가 버린 줄을 댄다"
done
# 기본 브랜치와 엇갈려 합친 이력 — 합친 자리(merge-base)가 둘 이상이다. 그 판들의 결정 기록이 서로 다르면 받지도 거절하지도 않고,
# 기본 브랜치를 한 번 더 합쳐 합친 자리가 하나가 되면 위의 기준대로 판정한다
trio() {  # trio <이름> <줄…> -- <줄…> -- <줄…> -- <줄…> — P0 에서 가른 판(v/n-<이름>-o)에서 두 갈래(-x · -y)를 가르고 둘을 합친 기본 브랜치(-main)를 만든다. 줄은 그 차례의 결정 기록이다
  local n="$1" at="$P0" k r=(); shift
  for k in o x y main; do
    r=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do r+=("$1"); shift; done; [ $# -eq 0 ] || shift
    [ "$k" != main ] || at="v/n-$n-x"
    nb "$n-$k" "$at" && { [ "$k" != main ] || g merge -q --no-ff --no-commit "v/n-$n-y" > /dev/null 2>&1 || :; } \
      && put "docs/$n-$k.txt" "$k" && rset "${r[@]}" && nc "$n — $k" || no "변이 브랜치 n-$n-$k 를 만들지 못했다"
    at="v/n-$n-o"
  done
}
into() {  # into <이름> <바탕> <합칠 ref> <줄…> — 바탕에서 가른 브랜치가 그 ref 를 합치고 결정 기록을 그 줄들로 푼다
  local n="$1" at="$2" ref="$3"; shift 3
  nb "$n" "$at" && { g merge -q --no-ff --no-commit "$ref" > /dev/null 2>&1 || :; } && rset "$@" && nc "$n — $ref 를 합침" || no "변이 브랜치 n-$n 을 만들지 못했다"
}
joined() {  # joined <이름> <trio 의 이름> <줄…> — 갈래 -x 에서 가른 과제 브랜치가 갈래 -y 를 합치며 결정 기록을 그 줄들로 푼다
  local n="$1" of="$2"; shift 2
  nb "$n-own" "v/n-$of-x" && put "docs/$n.txt" "과제의 일" && nc "과제의 일" || no "변이 브랜치 n-$n-own 을 만들지 못했다"
  into "$n" "v/n-$n-own" "v/n-$of-y" "$@"
  assert_eq "$(g merge-base --all "v/n-$n" "v/n-$of-main" | sort)" "$(g rev-parse "v/n-$of-x" "v/n-$of-y" | sort)" "픽스처: $n — 합친 자리가 두 갈래의 끝이다"
}
again="기본 브랜치의 지금 끝을 과제 브랜치에 한 번 더 합친 뒤 다시 돌린다"
unsure() {  # unsure <이름> <trio 의 이름> <라벨>
  local k
  assert_eq "$(GMAIN="v/n-$2-main" gd "n-$1")" "검사 불가" "AC39: $3 — 받지도 거절하지도 않고 검사 불가"
  assert_contains "$(cat "$T/gd.txt")" "과제 파일 $I1 의 결정 기록을 판정하지 못했다" "AC39: $3 — 판정하지 못한 것을 말한다"
  assert_contains "$(cat "$T/gd.txt")" "$again" "AC39: $3 — 다시 합치라고 말한다"
  for k in x y; do assert_contains "$(cat "$T/gd.txt")" "$(g rev-parse --short=8 "v/n-$2-$k")" "AC39: $3 — 합친 자리 -$k 의 커밋을 댄다"; done
}
back_note="의 결정 기록 앞 줄을 "   # 되돌림 알림의 두 문구(커밋 번호를 대는 것 · 정하지 못한 것)가 함께 쓰는 말
unplaced() {  # unplaced <이름> <라벨> — t-both 의 기본 브랜치로 받고, 되돌림 알림이 어느 커밋 번호도 대지 않는다
  GMAIN=v/n-t-both-main took "$1" "$2"
  assert_eq "$(grep -F "$back_note" "$T/gd.txt")" "알림 · 과제 파일 $I1 의 결정 기록 앞 줄을 바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — 합친 자리(merge-base)가 여럿인 커밋을 지났다) — 받았다" "AC39: $2 — 알림이 커밋 번호를 대지 않고 정하지 못했다고 말한다"
}
# 두 갈래가 저마다 덧붙였다
trio t-both "$FA" -- "$FA" "$FB" -- "$FA" "$MA" -- "$FA" "$MA" "$FB"
joined t-both-same t-both "$FA" "$MA" "$FB"
unsure t-both-same t-both "합친 자리가 둘이고 기록이 다름 — 끝 판의 기록이 기본 브랜치의 것과 같다"
into t-both-own v/n-t-both-same v/n-t-both-main "$FA" "$MA" "$FB" "$J1"
GMAIN=v/n-t-both-main took t-both-own "그 브랜치에 기본 브랜치를 한 번 더 합침 — 기본 브랜치의 기록 뒤에 자기 줄을 둠"
assert_not_contains "$(cat "$T/gd.txt")" "$back_note" "AC39: 한 번 더 합침 — 판정하지 않은 중간 커밋을 고쳤다 되돌린 것으로 세지 않는다"
into t-both-drop v/n-t-both-same v/n-t-both-main "$FA" "$FB" "$J1"
GMAIN=v/n-t-both-main refused t-both-drop "그 브랜치에 기본 브랜치를 한 번 더 합침 — 기본 브랜치의 줄을 버림" "기본 브랜치 쪽 판(커밋 $(g rev-parse --short=8 v/n-t-both-main))의 줄 「${MA}」 이 끝 판에 그 차례로 없다"
into t-both-turn v/n-t-both-same v/n-t-both-main "$FA" "$FB" "$MA"
GMAIN=v/n-t-both-main refused t-both-turn "그 브랜치에 기본 브랜치를 한 번 더 합침 — 기본 브랜치의 줄 차례를 바꿈" "기본 브랜치 쪽 판(커밋 $(g rev-parse --short=8 v/n-t-both-main))의 줄 「${FB}」 이 끝 판에 그 차례로 없다"
# 갈라진 자리의 줄을 고쳤다 되돌린 이력이 엇갈려 합친 커밋을 지났다 — 판정하지 않은 커밋은 부모의 판정을 잇고, 알림은 어느 커밋인지 말하지 않는다
nb t-both-edit v/n-t-both-x && rset "$FA 고침" "$FB" && nc "고침" || no "변이 브랜치 n-t-both-edit 를 만들지 못했다"
into t-both-mend v/n-t-both-edit v/n-t-both-y "$FA 고침" "$MA" "$FB"
into t-both-back v/n-t-both-mend v/n-t-both-main "$FA" "$MA" "$FB"
unplaced t-both-back "엇갈려 합치기 앞에 고친 줄을 기본 브랜치를 한 번 더 합치며 되돌림"
nb t-both-undo v/n-t-both-mend && rset "$FA" "$MA" "$FB" && nc "보통 커밋이 되돌림" || no "변이 브랜치 n-t-both-undo 를 만들지 못했다"
into t-both-calm v/n-t-both-undo v/n-t-both-main "$FA" "$MA" "$FB"
assert_eq "$(g diff --name-only HEAD^1 HEAD -- "$I1")" "" "픽스처: t-both-calm — 다시 합친 merge 는 과제 파일을 고치지 않았다"
unplaced t-both-calm "엇갈려 합친 뒤 보통 커밋이 되돌리고 기본 브랜치를 손 고침 없이 합침"
nb t-both-sly v/n-t-both-same && rset "$FA 고침" "$MA" "$FB" && nc "보통 커밋이 고침" || no "변이 브랜치 n-t-both-sly 를 만들지 못했다"
into t-both-late v/n-t-both-sly v/n-t-both-main "$FA 고침" "$MA" "$FB"
assert_eq "$(g diff --name-only HEAD^1 HEAD -- "$I1")" "" "픽스처: t-both-late — 다시 합친 merge 는 과제 파일을 고치지 않았다"
nb t-both-tidy v/n-t-both-late && rset "$FA" "$MA" "$FB" && nc "되돌림" || no "변이 브랜치 n-t-both-tidy 를 만들지 못했다"
unplaced t-both-tidy "엇갈려 합친 뒤 보통 커밋이 고치고 기본 브랜치를 손 고침 없이 합친 다음 되돌림"
nb t-both-once v/n-t-both-edit && rset "$FA" "$FB" && nc "되돌림" || no "변이 브랜치 n-t-both-once 를 만들지 못했다"
into t-both-more v/n-t-both-once v/n-t-both-y "$FA" "$MA" "$FB"
rset "$FA 또 고침" "$MA" "$FB" && nc "또 고침" && rset "$FA" "$MA" "$FB" && nc "또 되돌림" || no "변이 브랜치 n-t-both-more 에 커밋하지 못했다"
into t-both-twice v/n-t-both-more v/n-t-both-main "$FA" "$MA" "$FB"
unplaced t-both-twice "고쳤다 되돌린 뒤 엇갈려 합치고 또 고쳤다 되돌림"
# 끝 판이 과제 파일을 지우거나 깨뜨렸다 — 합친 자리들의 기록이 서로 다르면 그것을 먼저 말하고 거절하지 않는다
nb t-both-gone v/n-t-both-same && g rm -q -- "$I1" && nc "과제 파일 지움" || no "변이 브랜치 n-t-both-gone 을 만들지 못했다"
unsure t-both-gone t-both "합친 자리가 둘이고 기록이 다름 — 끝 판이 과제 파일을 지움"
nb t-both-torn v/n-t-both-same && put "$I1" "칸이 없는 글" && nc "과제 파일을 깨뜨림" || no "변이 브랜치 n-t-both-torn 을 만들지 못했다"
unsure t-both-torn t-both "합친 자리가 둘이고 기록이 다름 — 끝 판의 과제 파일을 칸으로 가르지 못함"
# 끝 판을 읽을 수 있으면 결정 기록을 판정하지 못해도 결정 기록 밖 칸은 이어서 본다
nb t-both-goal v/n-t-both-same && goal_to E1 "결정 줄 없이 고친 목표" && nc "목표 고침" && TG="$(g rev-parse HEAD)" || no "변이 브랜치 n-t-both-goal 을 만들지 못했다"
GMAIN=v/n-t-both-main gd n-t-both-goal > /dev/null
assert_contains "$(cat "$T/gd.txt")" "거절 · 과제 파일 $I1 의 목표 칸을 커밋 ${TG:0:8} 가 \`결정\` 줄 없이 고쳤다" "AC42: 합친 자리가 둘이고 기록이 달라도 결정 줄 없이 고친 목표는 거절 사유로 나온다"
assert_contains "$(cat "$T/gd.txt")" "$again" "AC42: 그때 결정 기록의 다시 합치라는 줄도 함께 나온다"
# 합친 자리가 셋이고 하나에는 과제 파일이 없다 — git 이 어느 자리를 먼저 고르든 답이 같다
for z in "2001-01-01T00:00:00Z" "2031-01-01T00:00:00Z"; do
  n="t-tri-${z%%-*}"
  trio "$n" "$FA" -- "$FA" "$FB" -- "$FA" "$MA" -- "$FA" "$MA" "$FB"
  nb "$n-z" "v/n-$n-o" && g rm -q -- "$I1" && GIT_AUTHOR_DATE="$z" GIT_COMMITTER_DATE="$z" nc "과제 파일이 없는 갈래" || no "변이 브랜치 n-$n-z 를 만들지 못했다"
  into "$n-own" "v/n-$n-x" "v/n-$n-y" "$FA" "$MA" "$FB"; into "$n-keep" "v/n-$n-own" "v/n-$n-z" "$FA" "$MA" "$FB"
  g checkout -q "v/n-$n-main" && { g merge -q --no-ff --no-commit "v/n-$n-z" > /dev/null 2>&1 || :; } && rset "$FA" "$MA" "$FB" && nc "$n — 셋째 갈래를 합침" || no "변이 브랜치 n-$n-main 에 셋째 갈래를 합치지 못했다"
  assert_eq "$(g merge-base --all "v/n-$n-keep" "v/n-$n-main" | sort)" "$(g rev-parse "v/n-$n-x" "v/n-$n-y" "v/n-$n-z" | sort)" "픽스처: $n — 합친 자리가 세 갈래의 끝이다"
  nb "$n-gone" "v/n-$n-keep" && g rm -q -- "$I1" && nc "과제 파일 지움" || no "변이 브랜치 n-$n-gone 을 만들지 못했다"
  unsure "$n-gone" "$n" "합친 자리가 셋이고 하나에 과제 파일이 없음(그 갈래의 해 ${z%%-*}) — 끝 판이 과제 파일을 지움"
done
assert_eq "$(g merge-base v/n-t-tri-2031-gone v/n-t-tri-2031-main)" "$(g rev-parse v/n-t-tri-2031-z)" "픽스처: 합친 자리가 셋 — git 이 과제 파일이 없는 자리를 고르는 이력이 있다"
assert_eq "$(g merge-base v/n-t-tri-2001-gone v/n-t-tri-2001-main | grep -c "$(g rev-parse v/n-t-tri-2001-z)")" "0" "픽스처: 합친 자리가 셋 — git 이 과제 파일이 있는 자리를 고르는 이력이 있다"
# 처음 더한 커밋이 기준인 과제(E9) — 기본 브랜치가 과제 파일을 지웠고, 그 앞에 엇갈려 합친 중간 커밋은 판정하지 않는다
I9="$TM/jobs/E9/INTENT.md"
nine() { mkdir -p "$W/$TM/jobs/E9" && g show "$P0:$I1" > "$W/$I9" && rec_set "$I9" "$@"; }   # nine <줄…> — E9 과제 파일을 그 기록으로 쓴다
nb c-x "$P0" && nine "$FA" && nc "갈래 하나" && nb c-y "$P0" && nine "$MA" && nc "갈래 둘" || no "변이 브랜치 n-c-x · n-c-y 를 만들지 못했다"
nb c-main v/n-c-x && { g merge -q --no-ff --no-commit v/n-c-y > /dev/null 2>&1 || :; } && nine "$FA" "$MA" && nc "두 갈래를 합침" && g rm -q -- "$I9" && nc "기본 브랜치가 과제 파일을 지움" || no "변이 브랜치 n-c-main 을 만들지 못했다"
nb c-one "$P0" && nine "$FB" && nc "과제 파일을 처음 더함" && { g merge -q --no-ff --no-commit v/n-c-x > /dev/null 2>&1 || :; } && nine "$FB" "$FA" && nc "갈래 하나를 합침" || no "변이 브랜치 n-c-one 을 만들지 못했다"
nb c-two v/n-c-one && { g merge -q --no-ff --no-commit v/n-c-y > /dev/null 2>&1 || :; } && nine "$FA" "$MA" && nc "갈래 둘을 합치며 처음 더한 줄을 뺌" || no "변이 브랜치 n-c-two 를 만들지 못했다"
nb c-back v/n-c-two && { g merge -q --no-ff --no-commit v/n-c-main > /dev/null 2>&1 || :; } && nine "$FB" && nc "기본 브랜치를 합치며 처음 더한 기록으로 되돌림" || no "변이 브랜치 n-c-back 을 만들지 못했다"
assert_eq "$(g merge-base --all v/n-c-two v/n-c-main | sort)" "$(g rev-parse v/n-c-x v/n-c-y | sort)" "픽스처: c-two — 중간 커밋의 합친 자리가 둘이다"
assert_eq "$(GMAIN=v/n-c-main gd n-c-back E9)" "받음" "AC39: 처음 더한 커밋이 기준이고 중간 커밋이 엇갈려 합침 — 받음"
assert_not_contains "$(cat "$T/gd.txt")" "$back_note" "AC39: 처음 더한 커밋이 기준이어도 판정하지 않은 중간 커밋을 고쳤다 되돌린 것으로 세지 않는다"
nb c-cut v/n-c-one && nine "$FA" && nc "처음 더한 줄을 뺌" && CX="$(g rev-parse HEAD)" && nine "$FB" "$FA" && nc "되돌림" && CY="$(g rev-parse HEAD)" \
  && { g merge -q --no-ff --no-commit v/n-c-main > /dev/null 2>&1 || :; } && nine "$FB" "$FA" && nc "기본 브랜치를 합침" || no "변이 브랜치 n-c-cut 을 만들지 못했다"
assert_eq "$(GMAIN=v/n-c-main gd n-c-cut E9)" "받음" "AC39: 처음 더한 커밋이 기준 — 합친 자리가 하나인 커밋이 줄을 뺐다 되돌림 — 받음"
assert_contains "$(cat "$T/gd.txt")" "의 결정 기록 앞 줄을 커밋 ${CX:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${CY:0:8})" "AC39: 처음 더한 커밋이 기준 — 판정한 중간 커밋은 고친 커밋과 되돌린 커밋이 알림 줄로 나온다"
# 같은 글자의 줄이 겹친다 — 기본 브랜치가 남긴 줄의 차례를 바꾼 끝 판도 판정하지 않는다
trio t-one "$FA" "$FA" -- "$FA" "$FA" "$J1" -- "$MA" -- "$FA" "$J1" "$MA"
joined t-one-turn t-one "$J1" "$MA" "$FA"
unsure t-one-turn t-one "합친 자리가 둘 · 같은 글자의 줄이 겹침 — 기본 브랜치가 남긴 줄을 뒤로 옮김"
into t-one-mend v/n-t-one-turn v/n-t-one-main "$FA" "$J1" "$MA"
GMAIN=v/n-t-one-main took t-one-mend "줄을 뒤로 옮긴 브랜치가 기본 브랜치를 한 번 더 합치며 그 기록을 따름"
assert_not_contains "$(cat "$T/gd.txt")" "$back_note" "AC39: 차례를 바꾼 중간 커밋도 판정하지 않은 것이라 되돌림 알림이 없다"
# 두 갈래가 빈 줄을 옮겼다 — 아무도 지우지 않은 결정 줄을 버린 끝 판도 판정하지 않는다
trio t-gap "$FA" "$FB" "" "$MA" -- "$FA" "$FB" "$MA" "" "$J1" -- "$FA" "$FB" "$MA" "" "$J2" -- "$FA" "" "$FB" "" "$MA" "$J1" "$J2"
joined t-gap-cut t-gap "$FA" "" "$FB" "" "$J1" "$J2"
unsure t-gap-cut t-gap "합친 자리가 둘 · 두 갈래가 빈 줄을 옮김 — 기본 브랜치에 남은 결정 줄을 버림"
into t-gap-still v/n-t-gap-cut v/n-t-gap-main "$FA" "" "$FB" "" "$J1" "$J2"
GMAIN=v/n-t-gap-main refused t-gap-still "결정 줄을 버린 브랜치가 기본 브랜치를 한 번 더 합치고도 버린 채 둠" "기본 브랜치 쪽 판(커밋 $(g rev-parse --short=8 v/n-t-gap-main))의 줄 「${MA}」 이 끝 판에 그 차례로 없다"
# 합친 자리가 둘이어도 결정 기록이 글자까지 같으면 견줄 글이 하나다
trio t-twin "$FA" -- "$FA" "$FB" -- "$FA" "$FB" -- "$FA" "$FB"
joined t-twin-own t-twin "$FA" "$FB" "$J1"
GMAIN=v/n-t-twin-main took t-twin-own "합친 자리가 둘이고 기록이 같음 — 끝에 덧붙임"
joined t-twin-mid t-twin "$FA" "$J1" "$FB"
GMAIN=v/n-t-twin-main refused t-twin-mid "합친 자리가 둘이고 기록이 같음 — 갈라진 자리의 줄 사이에 끼움" "과제 브랜치가 갈라진 자리(커밋 $(g rev-parse --short=8 v/n-t-twin-x)) 의 2번째 줄 「${FB}」 이 끝 판의 같은 자리에 없다"
# 합친 자리가 여섯이고 끝 판이 그 기록을 되풀이한다 — 줄을 맞추는 길의 수가 자리 수만큼 곱해지지 않는다
SIX=(); for k in 1 2 3 4 5 6 7 8 9 10 11 12; do SIX+=("$(nd "여섯 갈래의 줄 $k" 4)"); done
for k in 1 2 3 4 5 6; do nb "six-$k" "$P0" && put "docs/six-$k.txt" "$k" && rset "${SIX[@]}" && nc "여섯 갈래 — $k" || no "변이 브랜치 n-six-$k 를 만들지 못했다"; done
for n in main own; do
  nb "six-$n" v/n-six-1 && put "docs/six-$n.txt" "$n" && nc "$n 의 일" && for k in 2 3 4 5 6; do g merge -q --no-ff --no-edit "v/n-six-$k" > /dev/null 2>&1 || no "픽스처: n-six-$n 에 여섯 갈래 $k 를 합치는 merge 가 충돌했다"; done
done
assert_eq "$(g merge-base --all v/n-six-own v/n-six-main | sort)" "$(g rev-parse v/n-six-1 v/n-six-2 v/n-six-3 v/n-six-4 v/n-six-5 v/n-six-6 | sort)" "픽스처: 합친 자리가 여섯 갈래의 끝이다"
nb six-twice v/n-six-own && rset "${SIX[@]}" "${SIX[@]}" && nc "기록을 되풀이함"
GMAIN=v/n-six-main took six-twice "합친 자리가 여섯 — 그 기록 뒤에 같은 줄들을 되풀이함"
nb six-lap v/n-six-own && rset "${SIX[@]:0:11}" "${SIX[@]}" && nc "마지막 줄 앞에서 되풀이함"
GMAIN=v/n-six-main refused six-lap "합친 자리가 여섯 — 마지막 줄 앞에 앞 줄들을 되풀이함" "의 12번째 줄 「${SIX[11]}」 이 끝 판의 같은 자리에 없다"
# 결과 대조의 종료 코드 — 결과 파일이 있는 브랜치(GOOD)가 엇갈려 합치면 3 이고, 기본 브랜치를 한 번 더 합치면 0 이다
OWN=(); while IFS= read -r k; do OWN+=("$k"); done < <(g show "$GOOD:$I1" | awk 'f && NF; /^## 결정 기록$/ { f = 1 }')
nb rc-x "$B" && rset "$FA" && nc "갈래 하나" && nb rc-y "$B" && rset "$MA" && nc "갈래 둘" || no "변이 브랜치 n-rc-x · n-rc-y 를 만들지 못했다"
into rc-main v/n-rc-x v/n-rc-y "$FA" "$MA"
into rc-one "$GOOD" v/n-rc-x "$FA" "${OWN[@]}"; into rc-two v/n-rc-one v/n-rc-y "$FA" "$MA" "${OWN[@]}"
into rc-again v/n-rc-two v/n-rc-main "$FA" "$MA" "${OWN[@]}"
g checkout -q main; g update-ref refs/remotes/origin/rc-main v/n-rc-main; g symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/rc-main
assert_eq "$(jr v/n-rc-two implement-plan-1-1.md)" "3" "AC39: 결과 대조 — 합친 자리가 둘이고 기록이 다르면 rc 3"
assert_contains "$(sed -n 1p "$T/out.txt")" "결과 대조: 검사 불가 — " "AC39: 결과 대조 — 합친 자리가 둘이고 기록이 다를 때의 첫 줄"
assert_contains "$(cat "$T/out.txt")" "$again" "AC39: 결과 대조 — 사유가 다시 합치라고 말한다"
assert_not_contains "$(cat "$T/out.txt")" "- 결과 받음 · " "AC39: 결과 대조 — 판정하지 못하면 받음 줄을 내지 않는다"
assert_eq "$(jr v/n-rc-again implement-plan-1-1.md)" "0" "AC39: 결과 대조 — 사유대로 한 번 더 합치면 rc 0"
g symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main; g update-ref -d refs/remotes/origin/rc-main
# 부모 없는 자기 커밋 — 갈라진 자리를 정하지 못하므로 받지도 거절하지도 않고 검사 불가다
g checkout -q --orphan v/n-orphan && g rm -rqf . && put docs/orphan.txt "이어지지 않은 뿌리" && nc "고아 뿌리" && OR="$(g rev-parse HEAD)" \
  && g merge -q --no-ff --no-edit --allow-unrelated-histories "$P0" > /dev/null 2>&1 && rset "$FA" "$J1" "$FB" && nc "끼움" || no "변이 브랜치 n-orphan 을 만들지 못했다"
no_parent="이 레포에서 커밋 ${OR:0:8} 에 부모가 없어 정하지 못했다"
assert_eq "$(GMAIN="$P0" gd n-orphan)" "검사 불가" "AC39: 고아 뿌리에 기본 브랜치를 합치고 줄 사이에 끼움 — 검사 불가"
assert_contains "$(cat "$T/gd.txt")" "$no_parent" "AC39: 고아 뿌리에 기본 브랜치를 합침 — 부모 없는 커밋을 댄다"
nb orphan-goal v/n-orphan && python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); assert s.count("\n## 목표\n\n") == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace("\n## 목표\n\n", "\n## 목표\n\n결정 줄 없이 고친 "))' "$W/$I1" \
  && g add -- "$I1" && nc "목표 고침" && OG="$(g rev-parse HEAD)" || no "변이 브랜치 n-orphan-goal 을 만들지 못했다"
GMAIN="$P0" gd n-orphan-goal > /dev/null
assert_contains "$(cat "$T/gd.txt")" "거절 · 과제 파일 $I1 의 목표 칸을 커밋 ${OG:0:8} 가 \`결정\` 줄 없이 고쳤다" "AC42: 결정 기록이 검사 불가여도 결정 줄 없이 고친 목표는 거절 사유로 나온다"
assert_contains "$(cat "$T/gd.txt")" "$no_parent" "AC42: 그때 결정 기록의 검사 불가 줄도 함께 나온다"
# 되돌림 알림은 갈래를 부모로 견준다 — 부모 차례를 바꿔도 고친 커밋과 되돌린 커밋을 댄다
nb side-base "$P0" && put docs/side.txt "갈라지기 앞" && nc "갈라지기 앞"
nb side-own v/n-side-base && rset "$FA" "$FB" "$J1" && nc "자기 줄만 덧붙임"
nb side-edit v/n-side-base && rset "$FA 고침" "$FB" && nc "옆 갈래가 고침" && SE="$(g rev-parse HEAD)"
for o in "own edit" "edit own"; do
  n="side-${o% *}-first"
  nb "$n" "v/n-side-${o% *}" && { g merge -q --no-ff --no-commit "v/n-side-${o#* }" > /dev/null 2>&1; rset "$FA" "$FB" "$J1" && nc "merge — 고친 줄을 되돌림"; } && SM="$(g rev-parse HEAD)" || no "변이 브랜치 n-$n 을 만들지 못했다"
  took "$n" "옆 갈래가 고친 갈라진 자리 줄을 merge 가 되돌림(첫 부모 ${o% *})"
  assert_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋 ${SE:0:8} 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 ${SM:0:8})" "AC39: 옆 갈래의 고침을 merge 가 되돌림(첫 부모 ${o% *}) — 고친 커밋과 merge 가 알림 줄로 나온다"
done
# 처음 더한 커밋이 기준인 과제(E8) — 나란한 옆 갈래가 기본 브랜치를 합친 것은 과제 파일이 없어도 고침이 아니다
I8="$TM/jobs/E8/INTENT.md"
nb new-base "$P2" && put docs/new.txt "과제 파일 앞" && nc "과제 파일 앞"
nb new-job v/n-new-base && mkdir -p "$W/$TM/jobs/E8" && g show "$P0:$I1" > "$W/$I8" && g add -- "$I8" && nc "과제 파일을 처음 더함"
nb new-side v/n-new-base && put docs/new-side.txt "옆 갈래" && nc "옆 갈래" && { g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "픽스처: 옆 갈래가 기본 브랜치를 합치는 merge 가 충돌했다"; }
for o in "job side" "side job"; do
  n="new-${o% *}-first"
  nb "$n" "v/n-new-${o% *}" && g merge -q --no-ff --no-edit "v/n-new-${o#* }" > /dev/null 2>&1 || no "변이 브랜치 n-$n 을 만들지 못했다"
  assert_eq "$(gd "n-$n" E8)" "받음" "AC39: 처음 더한 커밋과 나란한 옆 갈래가 기본 브랜치를 합침(첫 부모 ${o% *}) — 받음"
  assert_not_contains "$(cat "$T/gd.txt")" "결정 기록 앞 줄을 커밋" "AC39: 처음 더한 커밋과 나란한 옆 갈래(첫 부모 ${o% *}) — 되돌림 알림이 없다"
done
# 갈라진 뒤 첫 커밋이 과제 파일을 지우고, 기본 브랜치를 합치는 merge 가 되살리며 갈라진 자리 줄 앞에 끼움 — 아래 얕은 복제가 첫 커밋에서 잘린다
nb cut "$P0" && g rm -q -- "$I1" && nc "과제 파일 지움" && CC="$(g rev-parse HEAD)" && { g merge -q --no-ff --no-commit main > /dev/null 2>&1; g show "main:$I1" > "$W/$I1"; rset "$J1" "$FA" "$FB 를 리더가 고침" "$MA" "$MB" && nc "merge — 되살리며 앞에 끼움"; } || no "변이 브랜치 n-cut 을 만들지 못했다"
refused cut "과제 파일을 지웠다 merge 가 되살리며 갈라진 자리 줄 앞에 끼움" "$at_fork 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다"
g checkout -q main
# 과제 브랜치가 과제 파일을 처음 더한 단순 작업 꼴 — 처음 더한 커밋의 줄을 고쳤다. 아래 얕은 복제가 그 커밋 뒤에서 잘린다
nb job-cut "$P2" && mkdir -p "$W/$TM/jobs/E8" && g show "$P0:$I1" > "$W/$I8" && g add -- "$I8" && nc "과제 파일을 처음 더함" && JC="$(g rev-parse HEAD)" \
  && rec_set "$I8" "$FA 고침" "$FB" && nc "처음 더한 줄을 고침" && put docs/job-cut.txt "일" && nc "일" && g merge -q --no-ff --no-edit main > /dev/null 2>&1 || no "변이 브랜치 n-job-cut 을 만들지 못했다"
assert_eq "$(gd n-job-cut E8)" "거절" "AC39: 과제 파일을 처음 더한 브랜치가 그 줄을 고침(온전한 복제) — 거절"
assert_contains "$(cat "$T/gd.txt")" "과제 파일을 처음 더한 커밋 ${JC:0:8} 의 1번째 줄 「${FA}」 이 끝 판의 같은 자리에 없다" "AC39: 과제 파일을 처음 더한 브랜치가 그 줄을 고침(온전한 복제) — 사유가 그 줄을 댄다"
g checkout -q main
# 얕은 복제 — 기본 브랜치와 합친 자리를 읽지 못하면 받지 않고 검사 불가다(file:// 로 복제해야 깊이가 듣는다)
if git clone -q --depth 2 --no-single-branch "file://$W" "$T/shallow" 2> /dev/null \
   && git -C "$T/shallow" fetch -q --depth 2 origin 'refs/heads/v/n-own-append:refs/heads/v/n-own-append' 2> /dev/null; then
  ( W="$T/shallow"; gd n-own-append > "$T/shallow.txt"; sed -n 2p "$T/gd.txt" >> "$T/shallow.txt" )
  assert_eq "$(sed -n 1p "$T/shallow.txt")" "검사 불가" "AC39: 얕은 복제 — 합친 자리를 읽지 못하면 받지 않고 검사 불가"
  assert_contains "$(sed -n 2p "$T/shallow.txt")" "기본 브랜치와 합친 자리(merge-base)를 읽지 못해" "AC39: 얕은 복제 — 읽지 못한 것을 말한다"
else no "픽스처: 얕은 복제를 만들지 못했다"; fi
# 얕은 복제 — 합친 자리는 읽히는데 처음 갈라진 자리가 잘렸다. 온전한 복제에서 거절인 브랜치(n-cut)를 받지 않고 검사 불가로 낸다
if git clone -q --depth 2 --no-single-branch "file://$W" "$T/shallow-cut" 2> /dev/null \
   && git -C "$T/shallow-cut" fetch -q --depth 2 origin 'refs/heads/v/n-cut:refs/heads/v/n-cut' 2> /dev/null; then
  assert_eq "$(git -C "$T/shallow-cut" log -1 --format=%P "$CC")" "" "픽스처: 얕은 복제에서 과제 브랜치의 첫 커밋에 부모가 없다"
  assert_eq "$(git -C "$T/shallow-cut" merge-base v/n-cut origin/main)" "$P3" "픽스처: 그 얕은 복제에서 합친 자리는 읽힌다"
  ( W="$T/shallow-cut"; gd n-cut > "$T/shallow-cut.txt" )
  assert_eq "$(sed -n 1p "$T/shallow-cut.txt")" "검사 불가" "AC39: 얕은 복제 — 처음 갈라진 자리가 잘렸으면 받지 않고 검사 불가"
  assert_contains "$(cat "$T/gd.txt")" "이 레포에서 커밋 ${CC:0:8} 에 부모가 없어 정하지 못했다" "AC39: 얕은 복제 — 부모 없는 커밋을 댄다"
else no "픽스처: 처음 갈라진 자리가 잘린 얕은 복제를 만들지 못했다"; fi
# 얕은 복제 — 잘린 자기 커밋이 과제 파일을 갖고 있어 처음 더한 커밋으로 보인다(깊이 2 는 그 줄을 고친 뒤의 커밋, 3 은 고친 커밋에서 잘린다)
for d in 2 3; do
  if git clone -q --depth "$d" --no-single-branch "file://$W" "$T/shallow-job-$d" 2> /dev/null \
     && git -C "$T/shallow-job-$d" fetch -q --depth "$d" origin 'refs/heads/v/n-job-cut:refs/heads/v/n-job-cut' 2> /dev/null; then
    JD="$(g rev-parse "v/n-job-cut~$((d - 1))")"
    assert_eq "$(git -C "$T/shallow-job-$d" log -1 --format=%P "$JD")" "" "픽스처: 깊이 $d 의 얕은 복제에서 과제 파일을 가진 자기 커밋에 부모가 없다"
    ( W="$T/shallow-job-$d"; gd n-job-cut E8 > "$T/shallow-job.txt" )
    assert_eq "$(sed -n 1p "$T/shallow-job.txt")" "검사 불가" "AC39: 깊이 $d 의 얕은 복제 — 잘린 커밋을 처음 더한 커밋으로 삼지 않고 검사 불가"
    assert_contains "$(cat "$T/gd.txt")" "이 레포에서 커밋 ${JD:0:8} 에 부모가 없어 정하지 못했다" "AC39: 깊이 $d 의 얕은 복제 — 부모 없는 커밋을 댄다"
  else no "픽스처: 깊이 $d 의 얕은 복제(n-job-cut)를 만들지 못했다"; fi
done

# ── 지웠다 되살린 과제 파일은 지우기 직전 판에서 이어 본다 (d2 — §8.2 · AC40) ─────────────────────────
JOB=E1
g checkout -q -b v/g-del-back "$GOOD" && goal_decided && g commit -qm "목표 고침 + 결정 줄" && DG="$(g rev-parse HEAD)" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" \
  && g checkout -q HEAD~1 -- "$I1" && g commit -qm "글자 그대로 되살림" && g checkout -q main || no "변이 브랜치 g-del-back 을 만들지 못했다"
assert_eq "$(jr v/g-del-back implement-plan-1-1.md)" "0" "AC40: 에픽 — 목표를 결정 줄과 함께 고친 뒤 과제 파일을 지웠다 글자 그대로 되살림 — rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 과제 파일 $I1 의 목표 칸을 커밋 ${DG:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: 에픽 — 알림은 목표를 고친 커밋을 댄다(되살린 커밋이 아니다)"
g checkout -q -b v/g-del-edit "$DG" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" && g show "$DG:$I1" > "$W/$I1" && goal_to E1 "되살리며 고친 목표" \
  && g commit -qm "되살리며 목표 고침" && g checkout -q main || no "변이 브랜치 g-del-edit 를 만들지 못했다"
reject g-del-edit "과제 파일 $I1 의 목표 칸을 커밋 $(g rev-parse --short=8 v/g-del-edit) 가 \`결정\` 줄 없이 고쳤다" "AC40: 에픽 — 되살리며 결정 줄 없이 목표를 고침"
g checkout -q -b v/g-del-dec "$GOOD" && g rm -q -- "$I1" && g commit -qm "과제 파일 지움" && g show "$GOOD:$I1" > "$W/$I1" && goal_decided \
  && g commit -qm "되살리며 목표 고침 + 결정 줄" && g checkout -q main || no "변이 브랜치 g-del-dec 를 만들지 못했다"
assert_eq "$(jr v/g-del-dec implement-plan-1-1.md)" "0" "AC40: 에픽 — 되살리며 목표를 결정 줄과 함께 고침(지우기 직전 판에 견줘 덧붙였다) — rc 0"
# 단순 작업은 목표를 고치면 `흐름 승인` 이 낡아 결과 대조가 다른 까닭으로 거절한다 — 과제 파일 판정만 재려고 판정 함수를 바로 부른다
g checkout -q -b v/st-del-back fix/st-ok && goal_to st-ok "결정 줄과 함께 고친 목표" && decide st-ok "- 결정 · 2026-11-30 · 「단순 작업 목표 고침」" && g add -- "$SI" \
  && g commit -qm "목표 고침 + 결정 줄" && SG="$(g rev-parse HEAD)" && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && g checkout -q HEAD~1 -- "$SI" \
  && g commit -qm "글자 그대로 되살림" && g checkout -q main || no "변이 브랜치 st-del-back 을 만들지 못했다"
assert_eq "$(gd st-del-back st-ok)" "받음" "AC40: 단순 작업 — 목표를 결정 줄과 함께 고친 뒤 과제 파일을 지웠다 글자 그대로 되살림 — 받음"
assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 ${SG:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: 단순 작업 — 알림은 목표를 고친 커밋을 댄다"
g checkout -q -b v/st-del-edit "$SG" && g rm -q -- "$SI" && g commit -qm "과제 파일 지움" && g show "$SG:$SI" > "$W/$SI" && goal_to st-ok "되살리며 고친 목표" \
  && g commit -qm "되살리며 목표 고침" && g checkout -q main || no "변이 브랜치 st-del-edit 를 만들지 못했다"
assert_eq "$(gd st-del-edit st-ok)" "거절" "AC40: 단순 작업 — 되살리며 결정 줄 없이 목표를 고침 — 거절"
assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 v/st-del-edit) 가 \`결정\` 줄 없이 고쳤다" "AC40: 단순 작업 — 되살리며 결정 줄 없이 목표를 고침 — 사유가 그 커밋을 댄다"
g checkout -q main
# 지운 뒤 되살리기 전에 merge · 다른 커밋이 낀 꼴. 기본 브랜치는 옮기지 않고 갈라진 자리에서 낸 옆 ref(v/<k>-gap-main)를 GMAIN 으로 준다
for c in "g|E1|$I1|$DG|에픽" "st|st-ok|$SI|$SG|단순 작업"; do
  IFS='|' read -r k J F G L <<< "$c"
  GM="v/$k-gap-main"
  gb() { g checkout -q -b "v/$k-gap-$1" "$2"; }   # gb <이름> <바탕>
  gm() { g merge -q --no-ff --no-commit "$1" > /dev/null 2>&1; }   # gm <ref> — 합치되 커밋하지 않는다
  gr() { mkdir -p "$W/$(dirname "$F")" && g show "$G:$F" > "$W/$F" && g add -- "$F"; }   # 지우기 직전 판을 되살려 add 한다
  gv() { GMAIN="$GM" gd "$k-gap-$1" "$J"; }   # gv <이름> — 판정 한 낱말
  g checkout -q -b "$GM" "$(g merge-base "$G" main)" && put "docs/$k-gap-main.txt" "기본 브랜치의 다른 일" && g commit -qm "기본 브랜치의 다른 일" \
    && gb del "$G" && g rm -q -- "$F" && g commit -qm "과제 파일 지움" \
    && gb merged "v/$k-gap-del" && gm "$GM" && g commit -qm "지운 채 기본 브랜치를 합침" || no "변이 브랜치 $k-gap-merged 를 만들지 못했다"
  gb back "v/$k-gap-merged" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-back 을 만들지 못했다"
  assert_eq "$(gv back)" "받음" "AC40: $L — 지운 채 기본 브랜치를 합친 뒤 글자 그대로 되살림 — 받음"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 ${G:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: $L — 합친 뒤 되살림 — 알림은 목표를 고친 커밋을 댄다"
  gb edit "v/$k-gap-merged" && gr && goal_to "$J" "되살리며 고친 목표" && g commit -qm "되살리며 목표 고침" || no "변이 브랜치 $k-gap-edit 를 만들지 못했다"
  assert_eq "$(gv edit)" "거절" "AC40: $L — 지운 채 합친 뒤 되살리며 결정 줄 없이 목표를 고침 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 "v/$k-gap-edit") 가 \`결정\` 줄 없이 고쳤다" "AC40: $L — 합친 뒤 결정 줄 없이 고침 — 사유가 그 커밋을 댄다"
  gb dec "v/$k-gap-merged" && gr && goal_to "$J" "되살리며 고친 목표" && decide "$J" "- 결정 · 2026-12-01 · 「되살리며 목표 고침」" && g add -- "$F" \
    && g commit -qm "되살리며 목표 고침 + 결정 줄" || no "변이 브랜치 $k-gap-dec 를 만들지 못했다"
  assert_eq "$(gv dec)" "받음" "AC40: $L — 지운 채 합친 뒤 되살리며 결정 줄과 함께 목표를 고침 — 받음"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 "v/$k-gap-dec") 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: $L — 합친 뒤 결정 줄과 함께 고침 — 알림은 되살린 커밋을 댄다"
  gb apart "v/$k-gap-del" && put "docs/$k-gap-apart.txt" "사이의 다른 일" && g commit -qm "사이의 다른 일" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-apart 를 만들지 못했다"
  assert_eq "$(gv apart)" "받음" "AC40: $L — 지움과 되살림 사이에 다른 커밋 — 받음"
  gb inm "v/$k-gap-del" && gm "$GM" && gr && g commit -qm "merge 안에서 글자 그대로 되살림" || no "변이 브랜치 $k-gap-inm 을 만들지 못했다"
  assert_eq "$(gv inm)" "받음" "AC40: $L — merge 커밋 안에서 지우기 직전 글자로 되살림 — 받음"
  gb inm-edit "v/$k-gap-del" && gm "$GM" && gr && goal_to "$J" "merge 안에서 고친 목표" && g commit -qm "merge 안에서 되살리며 목표 고침" || no "변이 브랜치 $k-gap-inm-edit 를 만들지 못했다"
  assert_eq "$(gv inm-edit)" "거절" "AC40: $L — merge 커밋 안에서 되살리며 목표를 고침 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 merge 커밋 $(g rev-parse --short=8 "v/$k-gap-inm-edit") 안에서 손으로 고쳤다" "AC40: $L — merge 안 되살림 + 고침 — 사유가 그 merge 를 댄다"
  # 두 갈래가 서로 다른 판에서 지움 — 어느 판을 이었는지 정할 수 없어 한쪽 글자로 되살려도 받지 않는다
  gb other "$G~1" && goal_to "$J" "다른 갈래의 목표" && decide "$J" "- 결정 · 2026-12-01 · 「다른 갈래의 목표 고침」" && g add -- "$F" && g commit -qm "다른 갈래의 목표 고침" \
    && g rm -q -- "$F" && g commit -qm "다른 갈래도 지움" && gb two "v/$k-gap-del" && gm "v/$k-gap-other" && g commit -qm "지운 두 갈래를 합침" \
    && gr && g commit -qm "한쪽 글자로 되살림" || no "변이 브랜치 $k-gap-two 를 만들지 못했다"
  assert_eq "$(gv two)" "거절" "AC40: $L — 서로 다른 판에서 지운 두 갈래를 합친 뒤 한쪽 글자로 되살림 — 거절"
  # merge 자신이 지움 — 지우기 직전 판을 잇지 않는다
  gb own "$G" && gm "$GM" && g rm -q -- "$F" && g commit -qm "merge 안에서 과제 파일 지움" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-own 을 만들지 못했다"
  assert_eq "$(gv own)" "거절" "AC40: $L — merge 커밋이 스스로 지운 뒤 되살림 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 "v/$k-gap-own") 의 앞 판과 견주지 못했다" "AC40: $L — merge 커밋이 스스로 지운 뒤 되살림 — 사유가 앞 판과 견주지 못했다고 말한다"
  assert_not_contains "$(cat "$T/gd.txt")" '`결정` 줄 없이' "AC40: $L — merge 커밋이 스스로 지운 뒤 되살림 — 결정 줄이 없었다고 말하지 않는다"
  # 과제 파일이 있던 적 없는 자기 옆 갈래(기본 브랜치의 첫 커밋에서 냄)는 지우기 직전 판을 고르는 데 세지 않는다
  gb old "$(g rev-list --max-parents=0 main)" && put "docs/$k-gap-old.txt" "과제 파일이 생기기 전의 일" && g commit -qm "과제 파일이 생기기 전의 일" \
    && gb old-merged "v/$k-gap-del" && gm "v/$k-gap-old" && g commit -qm "지운 채 옛 갈래를 합침" || no "변이 브랜치 $k-gap-old-merged 를 만들지 못했다"
  ! g cat-file -e "v/$k-gap-old:$F" 2> /dev/null || no "픽스처: $k-gap-old 에 과제 파일이 있다"
  gb old-back "v/$k-gap-old-merged" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-old-back 을 만들지 못했다"
  assert_eq "$(gv old-back)" "받음" "AC40: $L — 지운 채 과제 파일이 있던 적 없는 갈래를 합친 뒤 글자 그대로 되살림 — 받음"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 ${G:0:8} 가 같은 커밋의 \`결정\` 줄과 함께 고쳤다" "AC40: $L — 있던 적 없는 갈래를 합친 뒤 되살림 — 알림은 목표를 고친 커밋을 댄다"
  gb old-edit "v/$k-gap-old-merged" && gr && goal_to "$J" "되살리며 고친 목표" && g commit -qm "되살리며 목표 고침" || no "변이 브랜치 $k-gap-old-edit 를 만들지 못했다"
  assert_eq "$(gv old-edit)" "거절" "AC40: $L — 있던 적 없는 갈래를 합친 뒤 되살리며 결정 줄 없이 목표를 고침 — 거절"
  assert_contains "$(cat "$T/gd.txt")" "목표 칸을 커밋 $(g rev-parse --short=8 "v/$k-gap-old-edit") 가 \`결정\` 줄 없이 고쳤다" "AC40: $L — 있던 적 없는 갈래 뒤 결정 줄 없이 고침 — 사유가 그 커밋을 댄다"
  gb old2 "$(g rev-list --max-parents=0 main)" && put "docs/$k-gap-old2.txt" "옛 갈래 둘" && g commit -qm "옛 갈래 둘" && gm "v/$k-gap-old" && g commit -qm "옛 갈래 둘을 합침" \
    && gb old-two "v/$k-gap-del" && gm "v/$k-gap-old2" && g commit -qm "지운 채 합침" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-old-two 를 만들지 못했다"
  assert_eq "$(gv old-two)" "받음" "AC40: $L — 있던 적 없는 갈래 안에 merge 가 있어도 되살림 — 받음"
  # merge 가 스스로 지운 갈래는 「있던 적 없음」 이 아니다 — 정하지 못한 갈래라 받지 않는다
  gb cut-side "$G" && gm "v/$k-gap-old" && g rm -q -- "$F" && g commit -qm "옛 갈래를 합치며 과제 파일 지움" \
    && gb cut "v/$k-gap-del" && gm "v/$k-gap-cut-side" && g commit -qm "지운 두 갈래를 합침" && gr && g commit -qm "글자 그대로 되살림" || no "변이 브랜치 $k-gap-cut 을 만들지 못했다"
  assert_eq "$(gv cut)" "거절" "AC40: $L — 옆 갈래의 merge 가 스스로 지운 파일을 되살림 — 거절"
done
g checkout -q main

# ── 결과 대조의 표지 세션 이력(AC14) · 갈라진 둘째 브랜치 알림(AC16) — 새 레포 ──
JT0="$T"
repo_copy "$JT0/k" new && ok "k: 새 팀 레포를 세웠다" || { no "k: 새 팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; use_repo "$JT0"; finish; exit 1; }
KE1="$TM/jobs/E1"
g checkout -q -b feature/tm-e1 main
put "$KE1/design.md" "$(printf '# 설계\n\n본문\n\n## Acceptance Criteria\n\n- AC1: 자리표시\n')" && g commit -qm "E1 설계" && push_br feature/tm-e1
approved "spec 승인" E1 - - 2026-11-20 && push_br feature/tm-e1 || no "k: 준비 — spec 승인 줄"
hand_result E1 plan 1 1 "AC1: 구현됨 — 자리표시"
assert_eq "$(rcheck --job E1 --result plan-plan-1-1.md)" "0" "AC14 · 결과 대조: 다른 세션의 뒤 답이 없으면 0(양성 대조)"
take_back "$(spec_head E1 feature/tm-e1)" || no "k: 준비 — SID3 의 「수정 필요」"
assert_eq "$(rcheck --job E1 --result plan-plan-1-1.md)" "1" "AC14 · 결과 대조: 다른 표지 세션의 뒤 「수정 필요」 면 거절"
assert_contains "$(reasons)" "그 머리로 더 뒤에 고른 답이 있다" "AC14 · 결과 대조: 거절 사유"
REC3="$CLAUDE_CONFIG_DIR/projects/fixture/${SID3}.jsonl"
mv "$REC3" "$T/sid3.away"
assert_eq "$(rcheck --job E1 --result plan-plan-1-1.md)" "0" "AC14 · 결과 대조: 기록 없는 세션은 멈추지 않는다"
assert_contains "$(cat "$T/c.txt")" "알림: 이 세션의 기록이 없어 보지 못했다" "AC14 · 결과 대조: 기록 없음 알림"
assert_eq "$(grep -c '^알림: 이 세션의 기록이 없어' "$T/c.txt")" "1" "AC14 · 결과 대조: 기록 없음 알림은 출력에 한 줄"
g checkout -q -b feature/tm-e1b feature/tm-e1 && put "$KE1/side.md" "둘째 브랜치 글" && g commit -qm "둘째 브랜치" && push_br feature/tm-e1b
g commit --amend -qm "갈라짐" && g checkout -q feature/tm-e1
assert_eq "$(rcheck --job E1 --result plan-plan-1-1.md)" "0" "AC16 · 결과 대조: 둘째 브랜치가 갈라져도 0"
assert_contains "$(cat "$T/c.txt")" "알림: feature/tm-e1b 의 줄을 읽지 않았다 — 갈라짐" "AC16 · 결과 대조"
mv "$T/sid3.away" "$REC3"
# AC43 · --branch 로 고른 끝 — 블록 브랜치 칸에 없는 브랜치라도 대조한 과제 브랜치라 읽지 못한 끝의 알림에 그 이름이 나온다
g checkout -q -b copy/tm-e1-only feature/tm-e1 \
  && python3 -c 'import sys; p=sys.argv[1]; s=open(p, encoding="utf-8", newline="").read(); assert s.count("\n## 결정 기록\n") == 1; open(p, "w", encoding="utf-8", newline="").write(s.replace("\n## 결정 기록\n", "\n## 결정 메모\n"))' "$W/$KE1/INTENT.md" \
  && g add -- "$KE1/INTENT.md" && g commit -qm "결정 기록 절 제목을 깸" && push_br copy/tm-e1-only && g checkout -q feature/tm-e1 \
  || no "k: 준비 — 블록에 없는 브랜치의 결정 기록 절 제목을 깨지 못했다"
rcheck --job E1 --branch copy/tm-e1-only --result plan-plan-1-1.md > /dev/null
CO="$(g rev-parse copy/tm-e1-only | cut -c1-8)"
assert_contains "$(cat "$T/c.txt")" "알림: copy/tm-e1-only(${CO}) 의 결정 기록을 읽지 못했다" "AC43 · 결과 대조: --branch 로 고른 블록 밖 브랜치의 읽지 못한 끝 알림에 브랜치 이름이 나온다"
assert_not_contains "$(cat "$T/c.txt")" "알림: ${CO} 의 결정 기록을 읽지 못했다" "AC43 · 결과 대조: --branch 로 고른 끝의 알림이 커밋 앞자리만 내지 않는다"
use_repo "$JT0"

finish

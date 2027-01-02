#!/usr/bin/env bash
# spec-review 진입(AC16) — spec_review_bundle.py 가 과제 파일(INTENT.md, 머리 type: job)을 --bundle 로 받는다.
# 진입 번호 대조는 같은 폴더의 번호 파일로 · 단순 작업은 건너뜀 · neighbors 는 머리의 job · roadmap.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_team_review_entry.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T0="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T0" ] && [ -d "$T0" ] || exit 1
T="$(cd "$T0" && pwd -P)"   # PROCEED 줄은 realpath 다 — 임시 폴더의 링크(/var → /private/var)를 먼저 푼다
trap 'chmod -R u+rwx "$T" 2>/dev/null; rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
team_repo && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }

SRB="$S/spec_review_bundle.py"
ent() { python3 "$SRB" entry --spec "$1" --bundle "$2" --root "$W" > "$T/out.txt"; echo $?; }
nb() { python3 "$SRB" neighbors --bundle "$1" --root "$W" > "$T/out.txt"; echo $?; }
ORIGIN_TABLE="$(printf '## 원문 대조\n\n| 원문 요소 | 설계 요소 | 그대로/바꿈 | 근거 |\n|---|---|---|---|\n| 결과를 파일로 받아 읽자 | 리뷰 진입이 과제 파일을 받는다 | 바꿈 | 작성자 제안 |')"
design_at() {  # design_at <레포 상대 설계문서> <source_interview> <번호 대조 행들> — 과제 파일 리뷰 진입 픽스처
  printf -- '---\ntype: design\nsource_interview: %s\n---\n\n# 리뷰 진입 — 과제 파일 픽스처\n\n### §1 진입\n\n과제 파일을 정답 출처로 받는다.\n\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n%s\n\n%s\n\n## Acceptance Criteria\n\n- AC1: 과제 파일을 받는다\n' \
    "$2" "$3" "$ORIGIN_TABLE" > "$W/$1"
}
design_with_source() { design_at "$TM/jobs/E1/design.md" "$1" '| C1 · S1 | 반영 | §1 |'; }

# ── AC16: INTENT.md 를 --bundle 로 ──────────────────────────────────────────
I="$TM/jobs/E1/INTENT.md"
design_with_source "$I"          # 작업 폴더의 E1 design.md — 머리 source_interview: $I · 번호 대조 표 · 원문 대조 표
assert_eq "$(ent "$TM/jobs/E1/design.md" "$I")" "0" "AC16: INTENT.md 를 --bundle 로"
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: PROCEED $W/$I" "AC16: PROCEED 와 INTENT.md 의 절대경로"
assert_eq "$(tail -n 2 "$T/out.txt" | head -n 1)" "번호 대조 경고 0개" "AC16: PROCEED 바로 앞 줄은 지금 계약 그대로"
assert_not_contains "$(cat "$T/out.txt")" "정답으로 읽지 못한다" "AC31: 정답으로 읽지 못한다는 알림이 없다"
assert_contains "$(sed -n 1p "$T/out.txt")" "번호 대조: 빠진 번호 없음 (번호 파일 번호" "AC16: 진입 번호 대조는 옆 번호 파일로 한다"
assert_eq "$(tail -n 3 "$T/out.txt" | grep -c "^\[spec-distill\] ")" "0" "AC31: 경고 수 앞에 알림이 끼지 않는다"
assert_not_contains "$(cat "$T/out.txt")" "질문 줄:" "AC16: 경고가 0 이면 「질문 줄:」 을 내지 않는다"

# 번호 하나를 표에서 뺀 설계문서 — 경고 1개 · PROCEED 그대로
design_at "$TM/jobs/E1/design.md" "$I" '| S1 | 반영 | §1 |'
assert_eq "$(ent "$TM/jobs/E1/design.md" "$I")" "0" "빠진 번호: rc 0"
assert_eq "$(tail -n 2 "$T/out.txt" | head -n 1)" "번호 대조 경고 1개" "빠진 번호: 번호 대조 경고 1개"
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: PROCEED $W/$I" "빠진 번호: PROCEED 그대로"
assert_contains "$(cat "$T/out.txt")" "빠진 번호 1개 — C1" "빠진 번호: 번호 파일의 C1 이 빠졌다고 말한다"
assert_eq "$(grep -c '^질문 줄: 번호 대조 경고 1개: 빠진 번호 1$' "$T/out.txt")" "1" "빠진 번호: 질문의 경고 줄에 이을 「질문 줄:」 을 옛 형식과 같은 꼴로 낸다"
assert_eq "$(tail -n 3 "$T/out.txt" | head -n 1)" "질문 줄: 번호 대조 경고 1개: 빠진 번호 1" "빠진 번호: 경고 수 바로 앞 줄은 질문 줄이다"

# source_interview 가 다른 과제의 INTENT.md — 거절
design_at "$TM/jobs/E1/design.md" "$TM/jobs/E3/INTENT.md" '| C1 · S1 | 반영 | §1 |'
ent "$TM/jobs/E1/design.md" "$I" >/dev/null
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: REFUSE" "다른 과제의 INTENT.md 를 가리키는 source_interview: REFUSE"
assert_contains "$(cat "$T/out.txt")" "와 다른 파일이다" "다른 과제: 사유는 지금 글 그대로"
assert_not_contains "$(cat "$T/out.txt")" "team 형식 — " "거절에는 알림을 싣지 않는다"

# 번호 파일을 --bundle 로 — 지금처럼 거절(정답 출처는 INTENT.md 다)
design_at "$TM/jobs/E1/design.md" "$TM/jobs/E1/sources.md" '| C1 · S1 | 반영 | §1 |'
ent "$TM/jobs/E1/design.md" "$TM/jobs/E1/sources.md" >/dev/null
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: REFUSE" "번호 파일을 --bundle 로: REFUSE"
assert_contains "$(cat "$T/out.txt")" "type 이 epic-bundle · context-brief 가 아니다(job-sources)" "번호 파일: 사유는 지금 글 그대로"

# 번호 파일이 없어진 에픽 과제 — 「단순 작업」 으로 건너뛰지 않고 검사 불가(경고 1)
design_with_source "$I"
mv "$W/$TM/jobs/E1/sources.md" "$T/e1-sources.held"
ent "$TM/jobs/E1/design.md" "$I" >/dev/null
assert_contains "$(sed -n 1p "$T/out.txt")" "번호 대조 검사 불가 — kind: epic 과제인데 번호 파일이 없다" "번호 파일 없는 에픽: 검사 불가 줄"
assert_not_contains "$(cat "$T/out.txt")" "단순 작업" "번호 파일 없는 에픽: 단순 작업이라 말하지 않는다"
assert_eq "$(tail -n 2 "$T/out.txt" | head -n 1)" "번호 대조 경고 1개" "번호 파일 없는 에픽: 경고 1개(셀 수 없음은 0 이 아니다)"
assert_eq "$(grep -c '^질문 줄: 번호 대조 경고 1개: 검사 불가$' "$T/out.txt")" "1" "번호 파일 없는 에픽: 「질문 줄:」 이 검사 불가를 말한다"
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: PROCEED $W/$I" "번호 파일 없는 에픽: PROCEED"
mv "$T/e1-sources.held" "$W/$TM/jobs/E1/sources.md"

# 옛 형식 정답 출처(brief) — 알림이 없다
design_at "docs/tv/old-design.md" "docs/tv/brief.md" '| C1 | 반영 | §1 |'
ent "docs/tv/old-design.md" "docs/tv/brief.md" >/dev/null
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: PROCEED $W/docs/tv/brief.md" "옛 형식 brief: PROCEED"
assert_not_contains "$(cat "$T/out.txt")" "team 형식 — " "옛 형식 brief: 알림 줄이 없다"

# ── neighbors — 머리의 job · roadmap 으로 ────────────────────────────────────
assert_eq "$(nb "$I")" "0" "neighbors --bundle INTENT.md: rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "로드맵 속 위치 — $RM" "neighbors: 첫 줄은 INTENT.md 머리의 roadmap"
assert_contains "$(sed -n 2p "$T/out.txt")" "  E1 첫 읽기 — " "neighbors: 둘째 줄은 머리의 job(E1) 블록"
assert_eq "$(grep -c '^  이 에픽에 의존: E3 ' "$T/out.txt")" "1" "neighbors: 「이 에픽에 의존: E3」 줄"
J3I="$TM/jobs/E3/INTENT.md"
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정\n  E3 — 결정 줄 없음 — %s' "$J3I")" \
  "neighbors: 설계 전(준비)인 team 이웃도 과제 파일의 결정 기록을 읽는다(기본 브랜치)"

# INTENT.md 머리 roadmap 이 레포 밖으로 나가는 경로 — 그 자리에 진짜 team 로드맵이 있어도 열지 않는다
mkdir -p "$W/out-neighbors/a" "$W/out-neighbors/outside"
cp "$W/$RM" "$W/out-neighbors/outside/roadmap.md"
printf -- '---\ntype: job\njob: E1\nroadmap: ../../outside/roadmap.md\n---\n\n## 목표\n' > "$W/out-neighbors/a/INTENT.md"
assert_eq "$(nb "out-neighbors/a/INTENT.md")" "0" "neighbors: 머리 roadmap 이 .. 경로여도 rc 0(종료 코드는 그대로)"
assert_not_contains "$(cat "$T/out.txt")" "로드맵 속 위치 — " "neighbors: 머리 roadmap 이 .. 경로면 그 자리의 로드맵을 열지 않는다"
assert_contains "$(cat "$T/out.txt")" "레포 상대 경로가 아니다" "neighbors: 머리 roadmap 이 .. 경로면 사유를 댄다"
rm -rf "$W/out-neighbors"

# ── neighbors — team 이웃의 결정은 그 과제 INTENT.md 의 결정 기록에서 읽는다 ─────────────
g checkout -q -b feature/tm-e3 main
put "$TM/jobs/E3/design.md" "$(printf -- '---\ntype: design\n---\n\n# 이어 읽기 — 이웃 결정 픽스처\n')"
g commit -qm "E3 설계 시작" && g push -q origin feature/tm-e3 && g fetch -q origin
assert_eq "$(nb "$I")" "0" "이웃 결정 없음: rc 0"
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정\n  E3 — 결정 줄 없음 — %s' "$J3I")" "이웃 결정 없음(브랜치 끝): 「결정 줄 없음」 과 INTENT.md 경로"
decide E3 '- 결정 · 2026-11-15 · 「이웃은 결과 파일만 읽는다」'
decide E3 '- 넘김 확인 · E1 · 0123abcd · E1 의 읽기를 받는다'
g add -- "$J3I" && g commit -qm "E3 결정 둘" && g push -q origin feature/tm-e3 && g fetch -q origin
nb "$I" >/dev/null
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정\n  E3 — %s\n    - 결정 · 2026-11-15 · 「이웃은 결과 파일만 읽는다」\n    - 넘김 확인 · E1 · 0123abcd · E1 의 읽기를 받는다' "$J3I")" \
  "이웃 결정: INTENT.md 결정 기록의 줄을 그대로(날짜 없는 넘김 확인 포함)"
# 위험 번호표만 brief §5 와 달라도(형식 문제) 찾은 team 이웃의 결정은 그대로 낸다
printf -- '- K1 — 위험 — 지어낸 줄\n' >> "$W/$RM"
nb "$I" >/dev/null
g checkout -q -- "$RM"
assert_contains "$(cat "$T/out.txt")" "위험 번호표가 brief §5 위험 줄과 다르다" "양성 대조: team 로드맵에 위험 번호표가 다른 형식 문제가 있다"
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정\n  E3 — %s\n    - 결정 · 2026-11-15 · 「이웃은 결과 파일만 읽는다」\n    - 넘김 확인 · E1 · 0123abcd · E1 의 읽기를 받는다' "$J3I")" \
  "AC5(team): 형식 문제가 있어도 찾은 이웃의 결정은 낸다"
# 이웃의 단계를 알 수 없으면(로컬 · origin 이 갈라짐 · 리더의 기계 상태 파일이 깨짐) 기본 브랜치의 옛 과제 파일로 「결정 줄 없음」 이라 하지 않는다
nbr_block() { nb "$I" >/dev/null; sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt"; }
split_e3() { g checkout -q --detach feature/tm-e3~1 && g commit -q --allow-empty -m "E3 다른 곳에서" && g branch -q -f feature/tm-e3 HEAD && g checkout -q feature/tm-e3; }
join_e3() { g checkout -q -B feature/tm-e3 origin/feature/tm-e3; }
MACHINE="$W/.claude/spec-distill/conductor/tm/machine.md"
unknown_e3="  E3 — 셀 수 없음: 단계를 알 수 없어 어느 사본의 결정이 지금 것인지 모른다 — $J3I"
split_e3; got="$(nbr_block)"; join_e3
assert_contains "$got" "이웃 에픽의 결정 — 셀 수 없음: E3 단계 알 수 없음 — 갈라짐 — " "갈라진 이웃 하나: 머리 줄이 그 에픽과 사유를 댄다"
assert_eq "$(printf '%s\n' "$got" | tail -n +2)" "$unknown_e3" "갈라진 이웃 하나: 「결정 줄 없음」 이 아니라 어느 사본인지 모른다고 한다"
mkdir -p "${MACHINE%/*}" && printf '깨진 파일\n' > "$MACHINE"; got="$(nbr_block)"; rm -f "$MACHINE"
assert_contains "$got" "E3 단계 알 수 없음 — 머지 판정 보류" "기계 상태 파일이 깨짐, 이웃 하나: 머리 줄이 그 에픽과 사유를 댄다"
assert_eq "$(printf '%s\n' "$got" | tail -n +2)" "$unknown_e3" "기계 상태 파일이 깨짐, 이웃 하나: 「결정 줄 없음」 이 아니다"
# origin 끝의 참조는 있는데 커밋을 읽지 못하면 브랜치가 없는 것이 아니다 — 로컬이 있을 때와 없을 때(기본 브랜치의 옛 과제 파일을 읽는다)
TIP3="$(g rev-parse origin/feature/tm-e3)"; TIP3_FILE="$W/.git/objects/${TIP3%"${TIP3#??}"}/${TIP3#??}"
tip3_bad="이웃 에픽의 결정 — 셀 수 없음: E3 origin/feature/tm-e3 의 커밋을 읽지 못했다"
g commit -q --allow-empty -m "E3 아직 올리지 않음"
assert_eq "$(nbr_block | head -n 1)" "이웃 에픽의 결정" "로컬이 origin 보다 앞선 team 이웃: 머리 줄에 아무것도 붙지 않는다"
mv "$TIP3_FILE" "$T/tip-e3"; got="$(nbr_block)"
assert_contains "$got" "$tip3_bad" "team 이웃의 origin 끝만 손상: 머리 줄이 그 에픽과 끝을 댄다"
assert_contains "$got" "    - 결정 · 2026-11-15 · 「이웃은 결과 파일만 읽는다」" "team 이웃의 origin 끝만 손상: 로컬 끝에서 읽은 결정은 그대로 보인다"
mv "$T/tip-e3" "$TIP3_FILE"; g checkout -q main; g branch -q -D feature/tm-e3
assert_eq "$(nbr_block | head -n 1)" "이웃 에픽의 결정" "로컬이 없고 origin 끝이 온전한 team 이웃: 머리 줄에 아무것도 붙지 않는다"
mv "$TIP3_FILE" "$T/tip-e3"; got="$(nbr_block)"; mv "$T/tip-e3" "$TIP3_FILE"
assert_contains "$got" "$tip3_bad" "로컬이 없고 origin 끝이 손상된 team 이웃: 「결정 줄 없음」 으로 끝나지 않는다"
join_e3
# 있는데 못 읽음 — 브랜치 끝의 INTENT.md 객체(느슨한 파일)를 치운다: cat-file -e 가 「경로 없음」 이 아닌 실패를 낸다
BLOB="$(g rev-parse "feature/tm-e3:$J3I")"
BLOB_FILE="$W/.git/objects/$(printf '%s' "$BLOB" | cut -c1-2)/$(printf '%s' "$BLOB" | cut -c3-)"
[ -f "$BLOB_FILE" ] && mv "$BLOB_FILE" "$T/blob-e3" && ok "픽스처: 이웃 E3 의 INTENT.md 객체를 치웠다" || no "픽스처: 느슨한 객체 파일이 없다(${BLOB_FILE})"
nb "$I" >/dev/null
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정 — 셀 수 없음: E3 과제 파일을 읽지 못했다 — %s\n  E3 — 셀 수 없음: 과제 파일을 읽지 못했다 — %s' "$J3I" "$J3I")" \
  "INTENT.md 를 읽지 못한 이웃: 셀 수 없음 · 읽지 못했다(「없다」 · 「결정 줄 없음」 이 아니다)"
# 하나만 실패 — 함께 진행 중인 E2 의 결정은 읽힌다(브랜치를 옮기는 동안 객체를 되돌려 둔다)
mv "$T/blob-e3" "$BLOB_FILE"
J2I="$TM/jobs/E2/INTENT.md"
g checkout -q -b feature/tm-e2 main
put "$TM/jobs/E2/survey.md" "조사 표"
decide E2 '- 결정 · 2026-11-16 · 「표는 하나로 둔다」'
g add -- "$J2I" && g commit -qm "E2 조사" && g push -q origin feature/tm-e2 && g fetch -q origin; g checkout -q feature/tm-e3
split_e3; got="$(nbr_block)"; join_e3
assert_contains "$got" "이웃 에픽의 결정 — 셀 수 없음: E3 단계 알 수 없음 — 갈라짐 — " "이웃 둘 가운데 하나가 갈라짐: 머리 줄이 그 에픽만 댄다"
assert_contains "$got" "    - 결정 · 2026-11-16 · 「표는 하나로 둔다」" "이웃 둘 가운데 하나가 갈라짐: 읽은 이웃의 결정은 그대로 보인다"
assert_contains "$got" "$unknown_e3" "이웃 둘 가운데 하나가 갈라짐: 그 이웃은 어느 사본인지 모른다고 한다"
printf '깨진 파일\n' > "$MACHINE"; got="$(nbr_block)"; rm -f "$MACHINE"
assert_contains "$got" "E2 · E3 단계 알 수 없음 — 머지 판정 보류" "기계 상태 파일이 깨짐, 이웃 둘: 둘 다 머리 줄에 나온다"
assert_not_contains "$got" "결정 줄 없음" "기계 상태 파일이 깨짐, 이웃 둘: 「결정 줄 없음」 이 아니다"
mv "$BLOB_FILE" "$T/blob-e3"
nb "$I" >/dev/null
assert_contains "$(cat "$T/out.txt")" "이웃 에픽의 결정 — 셀 수 없음: E3 과제 파일을 읽지 못했다 — $J3I" "team 하나만 못 읽음: 머리 줄이 그 에픽을 대며 셀 수 없다고 한다"
assert_contains "$(cat "$T/out.txt")" "    - 결정 · 2026-11-16 · 「표는 하나로 둔다」" "team 하나만 못 읽음: 읽은 이웃의 결정은 그대로 보인다"
g symbolic-ref -d refs/remotes/origin/HEAD
nb "$I" >/dev/null
g remote set-head origin main
assert_contains "$(grep '^이웃 에픽의 결정' "$T/out.txt")" "이웃 에픽의 결정 — 셀 수 없음: E2 · E3 기본 브랜치를 알 수 없다" "team 기본 브랜치를 모름: 머리 줄이 그 사유를 댄다"
assert_contains "$(cat "$T/out.txt")" "  E3 — 셀 수 없음: 과제 파일을 읽지 못했다 — $J3I" "team 기본 브랜치를 모름: 이웃별 줄은 그대로 나온다"
# 과제 폴더의 트리를 읽지 못하면 파일이 없다고 하지 않는다
mv "$T/blob-e3" "$BLOB_FILE"
DIR="$(g rev-parse "feature/tm-e3:${J3I%/*}")"; DIR_FILE="$W/.git/objects/${DIR%"${DIR#??}"}/${DIR#??}"
mv "$DIR_FILE" "$T/tree-e3"
nb "$I" >/dev/null
mv "$T/tree-e3" "$DIR_FILE"
assert_contains "$(grep '^이웃 에픽의 결정' "$T/out.txt")" "E3 과제 파일을 읽지 못했다 — $J3I" "과제 폴더의 트리를 읽지 못함: 읽지 못했다고 한다"
assert_not_contains "$(cat "$T/out.txt")" "과제 파일이 없다" "과제 폴더의 트리를 읽지 못함: 없다고 하지 않는다"
python3 - "$W/$J3I" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
open(p, "w", encoding="utf-8").write(t.replace("\n## 결정 기록\n", "\n## 결정 메모\n"))
PY
g add -- "$J3I" && g commit -qm "E3 결정 칸 이름을 망가뜨림" && g push -q origin feature/tm-e3 && g fetch -q origin
nb "$I" >/dev/null
assert_contains "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "  E3 — 셀 수 없음: 결정 기록 칸을 읽지 못했다(" "결정 칸이 깨진 이웃: 셀 수 없음 줄"
assert_contains "$(grep '^이웃 에픽의 결정' "$T/out.txt")" "이웃 에픽의 결정 — 셀 수 없음: E3 결정 기록 칸을 읽지 못했다(" "결정 칸이 깨진 이웃: 머리 줄도 셀 수 없다고 한다"
assert_contains "$(cat "$T/out.txt")" "    - 결정 · 2026-11-16 · 「표는 하나로 둔다」" "결정 칸이 깨진 이웃: 읽은 이웃의 결정은 그대로 보인다"
assert_not_contains "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "결정 줄 없음" "결정 칸이 깨진 이웃: 「결정 줄 없음」 이 아니다"
g rm -q -- "$J3I" && g commit -qm "E3 INTENT.md 지움" && g push -q origin feature/tm-e3 && g fetch -q origin
nb "$I" >/dev/null
assert_contains "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "  E3 — 셀 수 없음: 그 에픽의 브랜치 끝에 과제 파일이 없다 — $J3I" "INTENT.md 가 없는 이웃: 셀 수 없음 · 없다"
assert_contains "$(grep '^이웃 에픽의 결정' "$T/out.txt")" "이웃 에픽의 결정 — 셀 수 없음: E3 그 에픽의 브랜치 끝에 과제 파일이 없다 — $J3I" "진행 중인 이웃에 INTENT.md 가 없음: 머리 줄도 셀 수 없다고 한다"
assert_not_contains "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "결정 줄 없음" "INTENT.md 가 없는 이웃: 「결정 줄 없음」 이 아니다"
g checkout -q main
python3 - "$W/$RM" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
assert "\nlayout: team\n" in t
open(p, "w", encoding="utf-8").write(t.replace("\nlayout: team\n", "\nlayout: crew\n", 1))
PY
nb "$I" >/dev/null
assert_eq "$(tail -n 1 "$T/out.txt")" "이웃 에픽의 결정 — 셀 수 없음: 모르는 형식 — $RM 머리말 layout: crew (아는 값: team)" "모르는 layout: 결정을 옛 형식으로 읽지 않고 모르는 형식으로 멈춘다"
g checkout -q -- "$RM"
for b in feature/tm-e2 feature/tm-e3; do g push -q origin --delete "$b" && g branch -q -D "$b"; done; g fetch -q --prune origin   # 뒤 픽스처는 E2 · E3 가 준비인 레포에서
nb "$I" >/dev/null
assert_eq "$(sed -n '/^이웃 에픽의 결정/,$p' "$T/out.txt")" "$(printf '이웃 에픽의 결정\n  E3 — 결정 줄 없음 — %s' "$J3I")" "시작하지 않은 team 이웃: 기본 브랜치의 과제 파일을 읽고 머리 줄에 아무것도 붙지 않는다"
g checkout -q --detach main && g rm -q -- "$J3I" && g commit -qm "E3 과제 파일이 기본 브랜치에 없다" && g update-ref refs/remotes/origin/main HEAD
got="$(nbr_block)"; g fetch -q origin; g checkout -q main
assert_eq "$got" "$(printf '이웃 에픽의 결정 — 셀 수 없음: E3 기본 브랜치에 과제 파일이 없다 — %s\n  E3 — 셀 수 없음: 기본 브랜치에 과제 파일이 없다 — %s' "$J3I" "$J3I")" "시작하지 않은 이웃의 과제 파일이 없음: 기본 브랜치에 없다고 한다"
# 커밋에 든 링크는 읽지 않고 까닭을 말한다 — 파일이 링크든 과제 폴더가 링크든 「없다」 가 아니다
linked_nbr() {  # linked_nbr <레포 상대 경로> <링크 글> — 기본 브랜치에서 그 경로가 링크인 레포의 이웃 결정. 레포는 되돌린다
  g checkout -q --detach main && mv "$W/$1" "$W/$1-real" && ln -s "$2" "$W/$1" && g add -- "$1" "$1-real" && g commit -qm "링크: $1" && g update-ref refs/remotes/origin/main HEAD
  nbr_block; g fetch -q origin; g checkout -q main
}
got="$(linked_nbr "$J3I" nowhere.md)"
assert_eq "$got" "$(printf '이웃 에픽의 결정 — 셀 수 없음: E3 과제 파일을 읽지 못했다(가리키는 파일이 없는 링크) — %s\n  E3 — 셀 수 없음: 과제 파일을 읽지 못했다(가리키는 파일이 없는 링크) — %s' "$J3I" "$J3I")" "이웃의 과제 파일이 링크: 읽지 못한 까닭을 댄다"
got="$(linked_nbr "$TM/jobs/E3" E3-real)"
assert_eq "$got" "$(printf '이웃 에픽의 결정 — 셀 수 없음: E3 과제 파일을 읽지 못했다(심볼릭 링크라서 읽지 않았다) — %s\n  E3 — 셀 수 없음: 과제 파일을 읽지 못했다(심볼릭 링크라서 읽지 않았다) — %s' "$J3I" "$J3I")" "이웃의 과제 폴더가 링크: 과제 파일이 없다고 하지 않는다"
# 함께 갈 수 있기만 한 E2 가 squash 로 머지되고 브랜치가 지워짐 — 산출물은 기본 브랜치에 있는데 단계는 준비다. 결정은 과제 파일에서 읽는다
g checkout -q --detach main && put "$TM/jobs/E2/survey.md" "조사 표" && g commit -qm "E2 합쳐서 머지" && g update-ref refs/remotes/origin/main HEAD
assert_eq "$(nbr_block)" "$(printf '이웃 에픽의 결정\n  E3 — 결정 줄 없음 — %s' "$J3I")" "함께 갈 수 있기만 한 team 에픽에 결정 줄이 없음: 머리 줄에도 이웃별 줄에도 나오지 않는다"
decide E2 '- 결정 · 2026-11-16 · 「표는 하나로 둔다」'
g add -- "$J2I" && g commit -qm "E2 결정" && g update-ref refs/remotes/origin/main HEAD
got="$(nbr_block)"; g fetch -q origin; g checkout -q main
assert_eq "$(printf '%s\n' "$got" | head -n 1)" "이웃 에픽의 결정" "squash 로 머지된 team 에픽: 머리 줄에 아무것도 붙지 않는다"
assert_contains "$got" "$(printf '  E2 — %s — 단계는 준비인데 기본 브랜치에 산출물이 있다(끝난 에픽인지 확인하지 못했다)\n    - 결정 · 2026-11-16 · 「표는 하나로 둔다」' "$J2I")" "squash 로 머지된 team 에픽: 결정을 보이고 끝난 에픽인지 모른다는 말은 그 줄에 적는다"
g checkout -q --detach main && ln -s nowhere.md "$W/$TM/jobs/E2/survey.md" && g add -- "$TM/jobs/E2/survey.md" && g commit -qm "E2 산출물이 링크" && g update-ref refs/remotes/origin/main HEAD
got="$(nbr_block)"; g fetch -q origin; g checkout -q main
assert_eq "$(printf '%s\n' "$got" | head -n 1)" "이웃 에픽의 결정 — 셀 수 없음: E2 산출물을 읽지 못했다(가리키는 파일이 없는 링크) — $TM/jobs/E2/survey.md" "함께 갈 수 있기만 한 team 에픽의 산출물이 링크: 있는 산출물로 세지 않고 까닭을 댄다"
# 의존도 겹침도 없는 E2 의 첫 계획만 머지됨 — 뒤 계획의 로드맵 사본을 읽지 못하면 「머지됨」 이 되어 이웃에서 빠진다
g checkout -q -b feature/tm-e2 main && put "$TM/jobs/E2/survey.md" "조사 표" && g commit -qm "E2 첫 계획"
g checkout -q --detach main && g merge -q --no-ff feature/tm-e2 -m "Merge pull request #2 from o/feature/tm-e2" && g update-ref refs/remotes/origin/main HEAD
assert_eq "$(nbr_block)" "$(printf '이웃 에픽의 결정\n  E3 — 결정 줄 없음 — %s' "$J3I")" "의존 · 겹침이 없는 머지된 team 에픽: 머리 줄에 아무것도 붙지 않는다"
g checkout -q -b feature/tm-e2b && sed 's#^- 브랜치: feature/tm-e2$#- 브랜치: feature/tm-e2, feature/tm-e2b#' "$W/$RM" > "$T/later.md" && cp "$T/later.md" "$W/$RM"
decide E2 '- 결정 · 2026-11-17 · 「둘째 계획의 결정」'
g add -- "$RM" "$J2I" && g commit -qm "E2 둘째 계획"; g checkout -q --detach origin/main
got="$(nbr_block)"
assert_eq "$(printf '%s\n' "$got" | head -n 1)" "이웃 에픽의 결정" "의존 · 겹침이 없는 team 에픽의 뒤 계획: 읽히면 머리 줄에 아무것도 붙지 않는다"
assert_contains "$got" "    - 결정 · 2026-11-17 · 「둘째 계획의 결정」" "의존 · 겹침이 없는 team 에픽의 뒤 계획: 읽히면 그 결정을 보인다"
COPY="$(g rev-parse "feature/tm-e2b:$RM")"; COPY_FILE="$W/.git/objects/${COPY%"${COPY#??}"}/${COPY#??}"
mv "$COPY_FILE" "$T/copy-e2"; got="$(nbr_block)"; mv "$T/copy-e2" "$COPY_FILE"
assert_eq "$(printf '%s\n' "$got" | head -n 1)" "이웃 에픽의 결정 — 셀 수 없음: E2 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳 — $(g rev-parse feature/tm-e2b | cut -c1-8))" "의존 · 겹침이 없는 team 에픽의 뒤 계획: 로드맵 사본을 읽지 못하면 머리 줄이 그 에픽을 댄다"
g fetch -q origin; g checkout -q main; g branch -q -D feature/tm-e2 feature/tm-e2b

# ── 단순 작업 — 번호 파일이 없는 과제 ───────────────────────────────────────
printf '오타 하나를 고친다\n' > "$T/said.txt"
g checkout -q -b fix/entry   # job new 는 --branch 의 브랜치에서 돈다
(cd "$W" && python3 "$RW" job new --roadmap "$RM" --name fix-entry --branch fix/entry --paths a.py --goal "오타를 고친다" < "$T/said.txt") > "$T/out.txt" 2>&1 \
  && ok "픽스처: 단순 작업 과제 fix-entry" || no "픽스처: job new 실패 — $(cat "$T/out.txt")"
IT="$TM/jobs/fix-entry/INTENT.md"
design_at "$TM/jobs/fix-entry/design.md" "$IT" '| C1 | 반영 | §1 |'
assert_eq "$(ent "$TM/jobs/fix-entry/design.md" "$IT")" "0" "단순 작업: rc 0"
assert_eq "$(sed -n 1p "$T/out.txt")" "번호 대조 건너뜀 — 번호 파일이 없는 과제다(단순 작업)." "단순 작업: 건너뜀 한 줄"
assert_not_contains "$(cat "$T/out.txt")" "정답으로 읽지 못한다" "단순 작업: 정답으로 읽지 못한다는 알림이 없다"
assert_eq "$(tail -n 2 "$T/out.txt" | head -n 1)" "번호 대조 경고 0개" "단순 작업: 경고 0개"
assert_not_contains "$(cat "$T/out.txt")" "질문 줄:" "단순 작업: 경고가 없으면 「질문 줄:」 을 내지 않는다"
assert_eq "$(tail -n 1 "$T/out.txt")" "bundle-entry: PROCEED $W/$IT" "단순 작업: PROCEED"
assert_eq "$(nb "$IT") · $(wc -c < "$T/out.txt" | tr -d ' ')" "0 · 0" "neighbors: 로드맵에 블록이 없는 단순 작업은 아무것도 내지 않는다"
finish

#!/usr/bin/env bash
# R3 AC11 · AC12 · AC14 — spec-review 의 --bundle 확인 · 진입 번호 대조 · 승인 때 로드맵 위치와 이웃 결정.
# 스크립트(spec_review_bundle.py)를 픽스처 git 저장소에서 돌린다. SKILL 펜스 배선은 아래 절이 잰다(Task 7).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_spec_review_bundle.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
S="$ROOT/plugins/spec-distill/scripts"
SRB="$S/spec_review_bundle.py"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
W="$T/work"
g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false \
        -c init.defaultBranch=main "$@"; }
put() { mkdir -p "$(dirname "$W/$1")" && printf '%b' "$2" > "$W/$1"; }   # put <경로> <내용(%b)>

git init -q --bare -b main "$T/origin.git"
git clone -q "$T/origin.git" "$W" 2>/dev/null
put docs/nb/brief.md '---\ntype: interview-brief\nuser_sourced_items:\n  - id: C1\n    statement: "이웃 확정"\n---\n\n# 이웃 brief\n\n## 0. 한눈에\n\n- OQ1 [열림] — 이웃 물음\n\n## 4. External Landscape\n\n- 이웃 사례 «nb» — 참고\n\n## 5. 기각 · Blind Spots\n\n- 위험 — 숨은 가정: 이웃이 안 보인다 — 없음 [RC1]\n\n## 6. 사용자 원문\n\n- **S1** 🗣 요청:\n  > 이웃 결정을 보여 줘\n\n## 7. Next Action\n\n없음.\n'
put docs/nb/brief.audit.md '# audit\n\n## 6. 사용자 원문\n\n- **S2** 🗣 발화:\n  > 둘째 요청\n\n## 7. 확산 원자료\n\n- 없음\n'
nb_bundle() {  # nb_bundle <에픽> <ids>
  put "docs/rm/$1.md" "---\ntype: epic-bundle\nepic: $1\nroadmap: docs/rm/roadmap.md\nsource_brief: docs/nb/brief.md\nids: [$2]\n---\n\n# $1 이웃 묶음\n"
}
nb_bundle R1 "C1, OQ1"; nb_bundle R3 "C1, S1"; nb_bundle R4 "RC1"; nb_bundle R5 "«nb», K1"; nb_bundle R6 "S2"
nb_block() {  # nb_block <id> <의존> <경로 예약>
  printf '### %s — 이웃 %s\n- 의도: %s\n- 범위: %s\n- 의존: %s\n- 브랜치: feature/%s\n- 묶음: %s.md\n- 경로 예약: %s\n\n' "$1" "$1" "$1" "$1" "$2" "$(printf '%s' "$1" | tr 'A-Z' 'a-z')" "$1" "$3"
}
{ printf -- '---\ntype: roadmap\nsource_brief: docs/nb/brief.md\n---\n\n# 이웃 로드맵\n\n## 에픽\n\n'
  nb_block R1 없음 없음; nb_block R3 R1 "src/shared.txt"; nb_block R4 없음 "src/shared.txt"
  nb_block R5 R3 없음; nb_block R6 R5 없음
  printf '## 결정 기록\n\n## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 이웃이 안 보인다 — 없음 [RC1]\n'
} > "$W/docs/rm/roadmap.md"
g add -- docs && g commit -qm "이웃 로드맵" && g push -q origin main
g remote set-head origin main
spec_with() {  # spec_with <경로> <source_interview> <결정 기록 본문(%b)>
  put "$1" "---\nsource_interview: $2\n---\n\n# 설계\n\n### §1 절\n\n1. 하나\n\n## 결정 기록\n\n$3\n\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n| C1 | 반영 | §1 |\n| S1 | 반영 | 없는 자리만 말한다 |\n"
}
g checkout -q -b feature/r1 main
spec_with docs/superpowers/specs/r1-design.md docs/rm/R1.md '- B1 · 결정 · 2026-10-15 · 첫 결정 — 「그대로 (권장)」\n- 판정 · 2026-10-15 · 보이지 않는 줄'
g add -- docs && g commit -qm "r1 spec"; g checkout -q main
g merge -q --no-ff feature/r1 -m "Merge pull request #1 from o/feature/r1"; g push -q origin main
g checkout -q -b feature/r4 main
spec_with docs/superpowers/specs/r4-design.md docs/rm/R4.md '- 없음'
g add -- docs && g commit -qm "r4 spec"; g checkout -q main
g checkout -q -b feature/r6 main
spec_with docs/superpowers/specs/r6-design.md docs/rm/R6.md '- B9 · 결정 · 2026-10-15 · 무관한 이웃 — 「보이면 안 된다」'
g add -- docs && g commit -qm "r6 spec"; g checkout -q main
g checkout -q -b feature/r3 main
spec_with docs/superpowers/specs/r3-design.md docs/rm/R3.md '- 없음'
spec_with docs/superpowers/specs/q-design.md '"docs/rm/R3.md"' '- 없음'
spec_with docs/superpowers/specs/b-design.md docs/nb/brief.md '- 없음'
put docs/superpowers/specs/none-design.md '---\nname: x\n---\n\n# 출처 없음\n'
g add -- docs && g commit -qm "r3 spec"
g fetch -q origin
SPEC="$W/docs/superpowers/specs/r3-design.md"
entry() { (cd "$T" && python3 "$SRB" entry --spec "$1" ${2+--bundle "$2"} --root "$W"); }
last() { printf '%s\n' "$1" | tail -n 1; }

# 1. AC11 — 같은 파일은 표기가 달라도 통과(양성 짝)
for v in docs/rm/R3.md @docs/rm/R3.md ./docs/rm/../rm/R3.md "$W/docs/rm/R3.md"; do
  out="$(entry "$SPEC" "$v")"
  assert_eq "$(last "$out")" "bundle-entry: PROCEED $(cd "$W" && pwd -P)/docs/rm/R3.md" "AC11: --bundle '$v' 은 source_interview 와 같은 파일이라 통과한다"
done
out="$(entry "$W/docs/superpowers/specs/q-design.md" docs/rm/R3.md)"
assert_contains "$(last "$out")" "bundle-entry: PROCEED " "AC11: 따옴표 친 source_interview 도 같은 파일로 읽는다"
# 2. AC11 — 거부 넷
out="$(entry "$SPEC" docs/rm/없음.md)"
assert_eq "$(last "$out")" "bundle-entry: REFUSE" "AC11: 없는 파일 → 거부"
assert_contains "$out" "[spec-distill] --bundle 'docs/rm/없음.md' 을 정답 출처로 쓸 수 없다 — 파일이 없다." "AC11: 거부 사유 문면"
out="$(entry "$SPEC" docs/rm/roadmap.md)"
assert_contains "$out" "frontmatter type 이 epic-bundle · context-brief 가 아니다(roadmap)" "AC11: 틀린 type → 거부"
assert_contains "$out" "epic-bundle · context-brief · job" "AC6: 거절 글이 받는 종류를 모두 댄다"
assert_eq "$(last "$out")" "bundle-entry: REFUSE" "AC11: 틀린 type → 거부 종료 줄"
out="$(entry "$SPEC" docs/rm/R4.md)"
assert_contains "$out" "설계문서 source_intent(docs/rm/R3.md) 와 다른 파일이다" "AC11: 다른 묶음 → 거부"
assert_eq "$(last "$out")" "bundle-entry: REFUSE" "AC11: 다른 묶음 → 거부 종료 줄"
out="$(entry "$W/docs/superpowers/specs/none-design.md" docs/rm/R3.md)"
assert_contains "$out" "설계문서 frontmatter 에 source_intent 가 없다" "AC11: source_interview 없는 설계문서 → 거부"
assert_eq "$(last "$out")" "bundle-entry: REFUSE" "AC11: source_interview 없음 → 거부 종료 줄"
# 3. AC11 — --bundle 없는 호출은 검사를 건너뛴다
out="$(entry "$SPEC")"
assert_eq "$(last "$out")" "bundle-entry: PROCEED -" "AC11: --bundle 없으면 건너뛴다"
assert_contains "$out" "번호 대조 건너뜀" "건너뜀을 말한다"
# 4. AC12 — 진입 대조 출력과 경고 수(얕은 행 하나)
out="$(entry "$SPEC" docs/rm/R3.md)"
assert_contains "$out" "번호 대조: 빠진 번호 0개 · 얕은 답 1개 · 받드는 에픽 없는 발화 0개" "AC12: §2 출력 첫 줄을 그대로 보인다"
assert_eq "$(printf '%s\n' "$out" | tail -n 2 | head -n 1)" "번호 대조 경고 1개" "AC12: PROCEED 앞 줄이 경고 수"
out="$(entry "$W/docs/superpowers/specs/b-design.md" docs/nb/brief.md)"
assert_contains "$out" "번호 대조: 빠진 번호 " "AC12: brief 로 불려도 대조한다(brief 모드)"
assert_contains "$(last "$out")" "bundle-entry: PROCEED " "brief --bundle 은 통과"
lc="$(cd "$T" && LC_ALL=C LANG=C PYTHONIOENCODING= python3 "$SRB" entry --spec "$SPEC" --bundle docs/rm/R3.md --root "$W" 2>&1)"
assert_contains "$lc" "번호 대조 경고 1개" "비UTF-8 로캘에서도 한국어 출력이 깨지지 않는다"

# 5. AC14 — 에픽 묶음이면 로드맵 위치와 이웃 결정
nbr_head() { printf '%s\n' "$nbr" | grep '^이웃 에픽의 결정'; }
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
assert_contains "$nbr" "로드맵 속 위치 — docs/rm/roadmap.md" "AC14: 위치 머리"
assert_grep "$nbr" '^  R3 이웃 R3 — 설계 중 · ' "AC14: 이 에픽 한 줄(roadmap_status 줄 모양)"
assert_grep "$nbr" '^  의존: R1 이웃 R1 — 머지됨 · ' "AC14: 의존 에픽 한 줄"
assert_grep "$nbr" '^  이 에픽에 의존: R5 이웃 R5 — ' "AC14: 이 에픽에 의존하는 에픽 한 줄"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "정상 로드맵(결정 있음 · 결정 줄 없음 · 설계문서 없는 대기): 머리 줄에 아무것도 붙지 않는다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정 — 「그대로 (권장)」" "AC14: 의존 이웃의 사용자 결정 줄을 그대로"
assert_contains "$nbr" "  R4 — 결정 줄 없음 — docs/superpowers/specs/r4-design.md" "AC14: 경로 예약이 겹치는 이웃(결정 줄 없음)"
assert_not_contains "$nbr" "보이지 않는 줄" "AC14: 결정 줄(B<n> · 결정)이 아닌 줄은 내지 않는다"
assert_not_contains "$nbr" "무관한 이웃" "AC14: 의존도 겹침도 병렬도 아닌 R6(R5 에 의존) 은 내지 않는다"
g show feature/r6:docs/superpowers/specs/r6-design.md | grep -q 'B9 · 결정' && ok "양성 대조: R6 설계문서에는 결정 줄이 있다 — 위 부재가 공허하지 않다" || no "양성 대조: R6 설계문서에 결정 줄이 없다 — 위 부재 단언이 공허하다"
# 이웃의 결정 절이 깨져 읽지 못하면 「결정 줄 없음」 이 아니라 셀 수 없음이다
g checkout -q feature/r4
printf '\n## 결정 기록\n\n- B2 · 결정 · 2026-10-15 · 둘째 절\n' >> "$W/docs/superpowers/specs/r4-design.md"
g add -- docs && g commit -qm "r4 결정 절 둘"; g checkout -q feature/r3
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
assert_not_contains "$nbr" "R4 — 결정 줄 없음" "AC14: 결정 절이 깨진 이웃을 「결정 줄 없음」 으로 내지 않는다"
assert_contains "$nbr" "  R4 — 셀 수 없음: 결정 기록 절을 읽지 못했다" "AC14: 결정 절이 깨진 이웃은 셀 수 없음으로 낸다"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R4 결정 기록 절을 읽지 못했다" "결정 절 하나만 깨짐: 머리 줄이 그 에픽을 대며 셀 수 없다고 한다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "결정 절 하나만 깨짐: 읽은 이웃의 결정은 그대로 보인다"
r4_head="$(nbr_head)"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/nb/brief.md --root "$W")"
assert_eq "$nbr" "" "AC14: brief 로 불리면 내지 않는다"
put docs/rm/R9.md '---\ntype: epic-bundle\nepic: R9\nroadmap: docs/rm/roadmap.md\nsource_brief: docs/nb/brief.md\nids: [C1]\n---\n'
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R9.md --root "$W")"
assert_eq "$nbr" "" "AC14: 로드맵 밖 에픽이면 내지 않는다"
# 셀 수 없음은 형식 문제일 때다 — 다른 검사 불가(brief 의 audit 을 못 읽음)면 이웃의 결정은 그대로 낸다.
mv "$W/docs/nb/brief.audit.md" "$T/brief.audit.held"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
mv "$T/brief.audit.held" "$W/docs/nb/brief.audit.md"
assert_contains "$nbr" "번호 전체 집합을 셀 수 없다" "양성 대조: 형식 문제가 아닌 검사 불가가 있는 로드맵이다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "AC5: 형식 문제가 아닌 검사 불가에서는 이웃의 결정을 지우지 않는다"
# 위험 번호표만 brief §5 와 달라도 형식 문제지만 의존은 계산된다 — 찾은 이웃의 결정은 전처럼 낸다.
cp "$W/docs/rm/roadmap.md" "$T/rm.held"
sed 's/^- K1 — /- K9 — /' "$T/rm.held" > "$W/docs/rm/roadmap.md"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
cp "$T/rm.held" "$W/docs/rm/roadmap.md"
assert_contains "$nbr" "위험 번호표가 brief §5 위험 줄과 다르다" "양성 대조: 위험 번호표가 다른 형식 문제가 있는 로드맵이다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "AC5: 형식 문제가 있어도 찾은 이웃의 결정은 낸다"
assert_eq "$(nbr_head)" "$r4_head" "AC5: 의존을 바꾸지 않는 형식 문제는 이웃을 세지 못한 까닭이 아니다"
# AC5 — 의존 칸이 깨진 로드맵은 이웃을 알 수 없다. 「이웃 에픽 없음」 이 아니라 사유를 댄 셀 수 없음이다(두 형식 모두).
bad_block() {  # bad_block <id> <의존> <묶음 값>
  printf '### %s — 이웃 %s\n- 의도: %s\n- 범위: %s\n- 의존: %s\n- 브랜치: feature/bad-%s\n- 묶음: %s\n- 경로 예약: 없음\n\n' "$1" "$1" "$1" "$1" "$2" "$1" "$3"
}
bad_roadmap() {  # bad_roadmap <경로> <머리에 더할 줄(%b)> <R1 묶음> <R3 묶음>
  { printf -- '---\ntype: roadmap\nsource_brief: docs/nb/brief.md\n%b---\n\n# 깨진 로드맵\n\n## 에픽\n\n' "$2"
    bad_block R1 없음 "$3"; bad_block R3 "R1, R99" "$4"
    printf '## 결정 기록\n\n## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 이웃이 안 보인다 — 없음 [RC1]\n'
  } > "$W/$1"
}
put docs/rmbad/R3.md '---\ntype: epic-bundle\nepic: R3\nroadmap: docs/rmbad/roadmap.md\n---\n'
bad_roadmap docs/rmbad/roadmap.md '' R1.md R3.md
TB=docs/superpowers/roadmaps/tbad
put "$TB/jobs/R3/INTENT.md" "---\ntype: job\njob: R3\nroadmap: $TB/roadmap.md\n---\n"
bad_roadmap "$TB/roadmap.md" 'layout: team\n' jobs/R1/sources.md jobs/R3/sources.md
for c in "한 파일:docs/rmbad/R3.md" "team:$TB/jobs/R3/INTENT.md"; do
  layout="${c%%:*}"
  nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle "${c#*:}" --root "$W")"; rc=$?
  assert_eq "$rc" "0" "AC5(${layout}): 형식이 깨져도 종료 코드는 0"
  assert_contains "$nbr" "이웃 에픽의 결정 — 셀 수 없음: R3: 의존 'R99' 가 로드맵의 다른 블록이 아니다" "AC5(${layout}): 형식이 깨지면 사유와 함께 셀 수 없다고 한다"
  assert_not_contains "$nbr" "이웃 에픽 없음" "AC5(${layout}): 이웃이 없다고 하지 않는다"
done
# 형식 문제가 있어도 상태 계산이 끝까지 갔으면 이웃이 없는 것은 확인한 사실이다 — 의존도 겹침도 없는 에픽 + 위험 번호표만 다름.
for e in R1 R3; do
  put "docs/rmiso/$e.md" "$(sed 's#docs/rm/roadmap.md#docs/rmiso/roadmap.md#' "$W/docs/rm/$e.md")\n"
done
{ printf -- '---\ntype: roadmap\nsource_brief: docs/nb/brief.md\n---\n\n# 이웃 없는 로드맵\n\n## 에픽\n\n'
  bad_block R1 없음 R1.md; bad_block R3 없음 R3.md
  printf '## 결정 기록\n\n## 위험 번호표\n\n- K9 — 위험 — 숨은 가정: 이웃이 안 보인다 — 없음 [RC1]\n'
} > "$W/docs/rmiso/roadmap.md"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmiso/R3.md --root "$W")"
assert_contains "$nbr" "위험 번호표가 brief §5 위험 줄과 다르다" "양성 대조: 이웃 없는 로드맵에도 위험 번호표가 다른 형식 문제가 있다"
assert_eq "$(last "$nbr")" "이웃 에픽의 결정 — 설계문서가 있는 이웃 에픽 없음" "이웃이 없으면 위험 번호표가 달라도 없다고 한다"
# 이웃을 세지 못했으면 「없음」 이 아니다 — 기본 브랜치를 모름 · git 읽기 실패. 두 경우 모두 이웃(R1 · R4)의 설계문서가 있다.
g symbolic-ref -d refs/remotes/origin/HEAD
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
g remote set-head origin main
assert_contains "$(last "$nbr")" "이웃 에픽의 결정 — 셀 수 없음: R1 · R4 · R5 기본 브랜치를 알 수 없다" "기본 브랜치를 모르면 사유와 함께 셀 수 없다고 한다"
objs=""
for b in main feature/r4; do
  o="$(g rev-parse "$b:docs/superpowers/specs")"; o="${o%"${o#??}"}/${o#??}"; objs="$objs $o"
  mkdir -p "$T/held/${o%/*}" && mv "$W/.git/objects/$o" "$T/held/$o"
done
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
for o in $objs; do mv "$T/held/$o" "$W/.git/objects/$o"; done
assert_contains "$(last "$nbr")" "이웃 에픽의 결정 — 셀 수 없음: R1 · R5 git 읽기 실패 — git grep 실패" "git 이 설계문서 폴더를 읽지 못하면 사유와 함께 셀 수 없다고 한다"
# git 실패 없이도 이웃의 단계를 알 수 없으면 설계문서를 찾지 않는다 — 기계 상태 파일(리더의 PR 번호 기록)이 깨짐.
machine="$W/.claude/spec-distill/conductor/rm/machine.md"
mkdir -p "${machine%/*}" && printf '깨진 파일\n' > "$machine"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
rm -f "$machine"
assert_contains "$(last "$nbr")" "이웃 에픽의 결정 — 셀 수 없음: R1 · R4 · R5 단계 알 수 없음 — 머지 판정 보류" "이웃의 단계를 알 수 없으면 셀 수 없다고 하고 같은 사유는 한 번만 낸다"
# 이웃을 찾는 길 밖의 실패는 사유가 아니다 — 이웃이 있을 수 없는 로드맵 · 이웃이 아닌 에픽(R4)의 폴더 · 이 에픽 자신(R3)의 얕은 이력.
none_line="이웃 에픽의 결정 — 설계문서가 있는 이웃 에픽 없음"
small_roadmap() {  # small_roadmap <폴더> — 표준 입력이 에픽 블록들이다
  mkdir -p "$W/docs/$1"
  { printf -- '---\ntype: roadmap\nsource_brief: docs/nb/brief.md\n---\n\n# 작은 로드맵\n\n## 에픽\n\n'; cat
    printf '## 결정 기록\n\n## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 이웃이 안 보인다 — 없음 [RC1]\n'; } > "$W/docs/$1/roadmap.md"
  for e in R1 R3 R4 R5; do sed "s#docs/rm/roadmap.md#docs/$1/roadmap.md#" "$W/docs/rm/$e.md" > "$W/docs/$1/$e.md"; done
}
nb_block R3 없음 없음 | small_roadmap rmone
g symbolic-ref -d refs/remotes/origin/HEAD
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmone/R3.md --root "$W")"
g remote set-head origin main
assert_contains "$nbr" "기본 브랜치를 알 수 없다" "양성 대조: 에픽 하나인 로드맵에서도 기본 브랜치를 모른다고 알린다"
assert_eq "$(last "$nbr")" "$none_line" "에픽이 하나뿐이면 기본 브랜치를 몰라도 이웃이 없다고 한다"
{ nb_block R3 없음 없음; nb_block R5 R3 없음; nb_block R4 R5 없음; } | small_roadmap rmfar
g checkout -q feature/r4 && put docs/superpowers/specs/far-design.md '---\nsource_interview: docs/rmfar/R4.md\n---\n' && g add -- docs/superpowers && g commit -qm "멀리 있는 에픽"; g checkout -q feature/r3
o="$(g rev-parse "feature/r4:docs/superpowers/specs")"; o="${o%"${o#??}"}/${o#??}"
mkdir -p "$T/held/${o%/*}" && mv "$W/.git/objects/$o" "$T/held/$o"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmfar/R3.md --root "$W")"
mv "$T/held/$o" "$W/.git/objects/$o"
assert_contains "$nbr" "git 읽기 실패 — git grep 실패" "양성 대조: 이웃이 아닌 에픽의 설계문서 폴더를 읽지 못했다"
assert_eq "$(last "$nbr")" "$none_line" "이웃이 아닌 에픽을 읽지 못한 것은 이웃을 세지 못한 까닭이 아니다"
{ nb_block R3 없음 없음; nb_block R5 R3 없음; } | small_roadmap rmshallow
git clone -q --depth 1 --no-single-branch -b feature/r3 "file://$W" "$T/shallow" 2>/dev/null
git -C "$T/shallow" remote set-head origin main; cp -R "$W/docs/rmshallow" "$T/shallow/docs/"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmshallow/R3.md --root "$T/shallow")"
assert_contains "$nbr" "git 읽기 실패 — git diff 실패" "양성 대조: 얕은 클론에서 이 에픽의 바뀐 파일을 읽지 못했다"
assert_eq "$(last "$nbr")" "$none_line" "이 에픽 자신을 읽지 못한 것은 이웃을 세지 못한 까닭이 아니다"
# 로드맵이 산출물 칸에 경로로 적은 이웃의 문서를 git 이 읽지 못하면 없는 것이 아니다.
{ nb_block R1 없음 없음 | sed 's#^- 경로 예약:.*#&\
- 산출물: docs/superpowers/specs/r1-design.md#'; nb_block R3 R1 없음; } | small_roadmap rmout
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmout/R3.md --root "$W")"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "양성 대조: 읽을 수 있으면 산출물의 결정을 낸다"
o="$(g rev-parse "main:docs/superpowers/specs/r1-design.md")"; o="${o%"${o#??}"}/${o#??}"
mkdir -p "$T/held/${o%/*}" && mv "$W/.git/objects/$o" "$T/held/$o"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmout/R3.md --root "$W")"
mv "$T/held/$o" "$W/.git/objects/$o"
assert_contains "$(last "$nbr")" "이웃 에픽의 결정 — 셀 수 없음: R1 산출물을 읽지 못했다 — docs/superpowers/specs/r1-design.md" "산출물로 적은 문서를 읽지 못하면 사유와 함께 셀 수 없다고 한다"
# 상태 계산이 머지를 못 본 이웃 — 얕은 클론의 머지 · squash 머지, 둘 다 브랜치가 지워짐. 설계문서는 기본 브랜치에 있다.
cp -R "$W/docs/rmout" "$T/shallow/docs/" && git -C "$T/shallow" update-ref -d refs/remotes/origin/feature/r1
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmout/R3.md --root "$T/shallow")"
unsure="(끝난 에픽인지 확인하지 못했다)"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "얕은 클론에서 머지를 못 본 이웃: 문서를 읽었으니 머리 줄에 아무것도 붙지 않는다"
assert_contains "$nbr" "$(printf '  R1 — docs/superpowers/specs/r1-design.md — 단계는 준비인데 기본 브랜치에 산출물이 있다%s\n    - B1 · 결정 · 2026-10-15 · 첫 결정' "$unsure")" "얕은 클론에서 머지를 못 본 이웃: 결정을 보이고 끝난 에픽인지 모른다는 말은 그 줄에 적는다"
{ nb_block R8 없음 없음; nb_block R3 R8 없음; } | small_roadmap rmsquash
sed 's#docs/rm/roadmap.md#docs/rmsquash/roadmap.md#; s/R1/R8/' "$W/docs/rm/R1.md" > "$W/docs/rmsquash/R8.md"
g checkout -q main && spec_with docs/superpowers/specs/r8-design.md docs/rmsquash/R8.md '- B8 · 결정 · 2026-10-15 · 합쳐서 머지됨' && g add -- docs/superpowers && g commit -qm "r8 (#8)" && g push -q origin main; g checkout -q feature/r3
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmsquash/R3.md --root "$W")"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "squash 로 머지되고 브랜치가 지워진 이웃: 머리 줄에 아무것도 붙지 않는다"
assert_contains "$nbr" "$(printf '  R8 — docs/superpowers/specs/r8-design.md — 단계는 준비인데 기본 브랜치에 설계문서가 있다%s\n    - B8 · 결정 · 2026-10-15 · 합쳐서 머지됨' "$unsure")" "squash 로 머지되고 브랜치가 지워진 이웃: 결정을 보이고 끝난 에픽인지 모른다는 말은 그 줄에 적는다"
# 읽지 못한 이웃은 찾은 결정이 있어도 머리 줄에 나온다 — 하나만 실패 · 모두 실패. R1(머지됨)과 R4(설계 중)가 이웃이다.
hide() { hid="$(g rev-parse "$1")"; hid="${hid%"${hid#??}"}/${hid#??}"; mkdir -p "$T/held/${hid%/*}"; mv "$W/.git/objects/$hid" "$T/held/$hid"; }
unhide() { mv "$T/held/$hid" "$W/.git/objects/$hid"; }
near_without() {  # near_without <묶음> [<치울 객체>…] — 그 객체들을 치운 채 neighbors 를 돌려 nbr 에 담고 되돌린다
  local bundle="$1" gone="" o; shift
  for o in "$@"; do hide "$o"; gone="$gone $hid"; done
  nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle "$bundle" --root "$W")"
  for hid in $gone; do unhide; done
}
outputs() { sed "s#^- 경로 예약:.*#&\\
- 산출물: $1#"; }   # outputs <경로들> — 산출물 칸을 더한다
r1doc=docs/superpowers/specs/r1-design.md r4doc=docs/superpowers/specs/r4-design.md
{ nb_block R1 없음 없음 | outputs "$r1doc"; nb_block R4 없음 없음 | outputs "$r4doc"; nb_block R3 "R1, R4" 없음; } | small_roadmap rmtwo
hide "main:$r1doc"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
unhide
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R4 결정 기록 절을 읽지 못했다" "모두 실패: 결정 절을 읽지 못한 이웃을 댄다"
assert_contains "$(nbr_head)" "R1 · R5 git 읽기 실패 — git grep 실패" "모두 실패: 설계문서를 찾지 못한 이웃도 함께 댄다"
hide "feature/r4:$r4doc"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmtwo/R3.md --root "$W")"
unhide
assert_eq "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R4 산출물을 읽지 못했다 — $r4doc" "설계문서 하나만 못 읽음: 말없이 빠지지 않고 머리 줄에 나온다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "설계문서 하나만 못 읽음: 읽은 이웃의 결정은 그대로 보인다"
{ nb_block R4 없음 없음 | outputs "$r4doc"; nb_block R3 R4 없음; } | small_roadmap rmbroken
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbroken/R3.md --root "$W")"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R4 결정 기록 절을 읽지 못했다" "하나뿐인 이웃의 결정 절이 깨짐: 머리 줄이 셀 수 없다고 한다"
# 객체 파일이 손상되면 git 은 문서가 있다고 하면서 읽지는 못한다 — 이웃별 줄에 나오고 머리 줄에도 나온다
hide "feature/r4:$r4doc"; printf 'garbage' > "$W/.git/objects/$hid"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmtwo/R3.md --root "$W" 2>/dev/null)"
nbr_all="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbroken/R3.md --root "$W" 2>/dev/null)"
rm -f "$W/.git/objects/$hid"; unhide
assert_contains "$nbr" "  R4 — 산출물을 읽지 못했다: $r4doc" "양성 대조: 손상된 산출물은 이웃별 줄에 나온다"
assert_eq "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R4 산출물을 읽지 못했다 — $r4doc" "손상된 설계문서 하나: 머리 줄이 그 에픽을 대며 셀 수 없다고 한다"
assert_contains "$nbr" "    - B1 · 결정 · 2026-10-15 · 첫 결정" "손상된 설계문서 하나: 읽은 이웃의 결정은 그대로 보인다"
assert_contains "$nbr_all" "이웃 에픽의 결정 — 셀 수 없음: R4 산출물을 읽지 못했다 — $r4doc" "하나뿐인 이웃의 설계문서가 손상됨: 머리 줄이 셀 수 없다고 한다"
# 상태 계산은 로컬 끝을 먼저 읽는다 — origin 끝에만 있는 결정을 보지 못했으면 「결정 줄 없음」 으로 끝내지 않는다(뒤처짐 · 갈라짐)
{ nb_block R12 없음 없음; nb_block R3 R12 없음; } | small_roadmap rmbehind
sed 's#docs/rm/roadmap.md#docs/rmbehind/roadmap.md#; s/R1/R12/' "$W/docs/rm/R1.md" > "$W/docs/rmbehind/R12.md"
g checkout -q -b feature/r12 main && spec_with docs/superpowers/specs/r12-design.md docs/rmbehind/R12.md '' && g add -- docs/superpowers && g commit -qm "r12 설계"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbehind/R3.md --root "$W")"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "올리지 않은 이웃 브랜치: 로컬 끝을 읽고 머리 줄에 아무것도 붙지 않는다"
spec_with docs/superpowers/specs/r12-design.md docs/rmbehind/R12.md '- B12 · 결정 · 2026-10-15 · origin 에만 있다' && g add -- docs/superpowers && g commit -qm "r12 결정" && g push -q origin feature/r12
g checkout -q feature/r3 && g branch -q -f feature/r12 feature/r12~1
for how in 뒤처짐 갈라짐; do
  [ "$how" = 뒤처짐 ] || { g checkout -q feature/r12 && g commit -q --allow-empty -m "r12 로컬에만" && g checkout -q feature/r3; }
  nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbehind/R3.md --root "$W")"
  assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R12 feature/r12 의 로컬 끝을 읽었다" "로컬이 origin 과 ${how}: 머리 줄이 그 에픽을 댄다"
done
g branch -q -f feature/r12 origin/feature/r12
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbehind/R3.md --root "$W")"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "로컬과 origin 이 같으면 머리 줄에 아무것도 붙지 않는다"
g checkout -q feature/r12 && g commit -q --allow-empty -m "r12 아직 올리지 않음" && g checkout -q feature/r3
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmbehind/R3.md --root "$W")"
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "로컬이 origin 보다 앞서기만 하면 머리 줄에 아무것도 붙지 않는다"
# 브랜치 끝의 참조는 있는데 그 커밋을 읽지 못하면 그 끝이 없는 것이 아니다
g branch -q r12-ahead feature/r12 && g branch -q -f feature/r12 origin/feature/r12
near_without docs/rmbehind/R3.md "feature/r12"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R12 로컬 feature/r12 · origin/feature/r12 의 커밋을 읽지 못했다" "로컬과 origin 이 같은 손상된 커밋: 두 끝을 한 사유로 댄다"
g branch -q -f feature/r12 r12-ahead && g branch -q -D r12-ahead
r12_run() { near_without docs/rmbehind/R3.md "$@"; }
r12_run "origin/feature/r12"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R12 origin/feature/r12 의 커밋을 읽지 못했다" "origin 끝만 손상(로컬이 앞섬): 로컬만 읽고 끝내지 않는다"
assert_contains "$nbr" "    - B12 · 결정" "origin 끝만 손상: 로컬 끝에서 읽은 결정은 그대로 보인다"
r12_run "feature/r12"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R12 로컬 feature/r12 의 커밋을 읽지 못했다" "로컬 끝만 손상: origin 만 읽고 끝내지 않는다"
r12_ref="$W/.git/refs/remotes/origin/feature/r12"; cp "$r12_ref" "$T/r12.ref"; printf '깨진 참조\n' > "$r12_ref"
r12_run; cp "$T/r12.ref" "$r12_ref"
assert_contains "$(nbr_head)" "R12 origin/feature/r12 가 있는지 확인하지 못했다" "origin 참조 파일이 깨짐: 참조가 없다고 하지 않는다"
r12_tip="$(g rev-parse feature/r12)"; g branch -q -D feature/r12
r12_run
assert_eq "$(nbr_head)" "이웃 에픽의 결정" "로컬이 없고 origin 끝이 온전함: 머리 줄에 아무것도 붙지 않는다"
r12_run "origin/feature/r12"
assert_contains "$(nbr_head)" "이웃 에픽의 결정 — 셀 수 없음: R12 origin/feature/r12 의 커밋을 읽지 못했다" "로컬이 없고 origin 끝이 손상: 아직 시작하지 않은 이웃으로 읽지 않는다"
g branch -q feature/r12 "$r12_tip"
# 옛 형식 이웃의 문서를 찾는 길 × 문서 수 × 읽힘 × 묶음을 언급하는 다른 문서. git grep 은 다른 문서가 맞으면 못 읽은 문서가 있어도 종료 코드가 0 이다.
cell_docs() {  # cell_docs <번호> <문서 수> [언급] — feature/r<번호> 에 R<번호> 의 설계문서들과, 그 묶음을 본문에서 언급하기만 하는 문서
  local i=0
  g checkout -q -b "feature/r$1" main
  while [ "$i" -lt "$2" ]; do i=$((i + 1)); spec_with "$SD/r$1-$i.md" "docs/rmcell/R$1.md" "- B$1$i · 결정 · 2026-10-15 · 문서 $i"; done
  [ -z "${3:-}" ] || put "$SD/r$1-note.md" "---\nsource_intent: docs/nb/brief.md\n---\n\n# docs/rmcell/R$1.md 를 언급한다\n"
  g add -- docs/superpowers && g commit -q --allow-empty -m "r$1"; g checkout -q feature/r3
}
cell_map() {  # cell_map <번호> — 표준 입력이 R<번호> 블록이고 R3 이 거기에 의존한다
  { cat; nb_block R3 "R$1" 없음; } | small_roadmap rmcell
  sed "s#docs/rm/roadmap.md#docs/rmcell/roadmap.md#; s/R1/R$1/" "$W/docs/rm/R1.md" > "$W/docs/rmcell/R$1.md"
}
cell() {  # cell <이름> <머리 줄(글자 그대로) | ~<머리 줄에 든 글>> <보일 결정 수> [치울 객체…]
  local name="$1" want="$2" n="$3"; shift 3
  near_without docs/rmcell/R3.md "$@"
  case "$want" in
    "~"*) assert_contains "$(nbr_head)" "${want#"~"}" "$name: 머리 줄" ;;
    *) assert_eq "$(nbr_head)" "$want" "$name: 머리 줄" ;;
  esac
  assert_eq "$(printf '%s\n' "$nbr" | grep -c '^    - B')" "$n" "$name: 읽은 결정 ${n}개를 보인다"
}
SD=docs/superpowers/specs clean="이웃 에픽의 결정" uncounted="이웃 에픽의 결정 — 셀 수 없음: "
cell_docs 41 1; cell_docs 42 1 언급; cell_docs 43 2; cell_docs 44 2 언급; cell_docs 45 0 언급
unread() { printf '~%sR%s git 읽기 실패 — git grep 실패' "$uncounted" "$1"; }
nb_block R41 없음 없음 | cell_map 41
cell "묶음 · 문서 하나 · 읽힘" "$clean" 1
cell "묶음 · 문서 하나 · 못 읽음" "$(unread 41)" 0 "feature/r41:$SD/r41-1.md"
nb_block R42 없음 없음 | cell_map 42
cell "묶음 · 문서 하나 · 언급 있음 · 읽힘" "$clean" 1
cell "묶음 · 문서 하나 · 언급 있음 · 못 읽음" "$(unread 42)" 0 "feature/r42:$SD/r42-1.md"
assert_contains "$(nbr_head)" "$SD/r42-1.md" "묶음 · 못 읽은 문서가 어느 것인지 git 의 말을 싣는다"
cell "묶음 · 언급하는 문서만 못 읽음(이웃의 문서인지 모른다)" "$(unread 42)" 1 "feature/r42:$SD/r42-note.md"
# 온전한 레포에서 git 이 표준 오류로 내는 다른 말(.gitattributes 의 문법 경고 · 추적 출력)은 읽지 못한 것이 아니다
printf '!*.md text\n' > "$W/.gitattributes"
assert_contains "$(g grep -l -F -e docs/rmcell/R42.md feature/r42 -- "$SD" 2>&1 >/dev/null)" "Negative patterns" "양성 대조: git grep 이 .gitattributes 경고를 낸다"
cell "묶음 · .gitattributes 경고 · 읽힘" "$clean" 1
nb_block R49 없음 없음 | cell_map 49
cell "묶음 · .gitattributes 경고 · 맞는 문서 없음" "$none_line" 0
rm -f "$W/.gitattributes"
nb_block R42 없음 없음 | cell_map 42
GIT_TRACE=1 cell "묶음 · 추적 출력을 켬 · origin 에 없는 브랜치" "$clean" 1
nb_block R43 없음 없음 | cell_map 43
cell "묶음 · 문서 둘 · 읽힘" "$clean" 2
cell "묶음 · 문서 둘 · 하나만 못 읽음" "$(unread 43)" 1 "feature/r43:$SD/r43-2.md"
cell "묶음 · 문서 둘 · 둘 다 못 읽음" "$(unread 43)" 0 "feature/r43:$SD/r43-1.md" "feature/r43:$SD/r43-2.md"
nb_block R44 없음 없음 | cell_map 44
cell "묶음 · 문서 둘 · 언급 있음 · 읽힘" "$clean" 2
cell "묶음 · 문서 둘 · 언급 있음 · 하나만 못 읽음" "$(unread 44)" 1 "feature/r44:$SD/r44-2.md"
cell "묶음 · 문서 둘 · 언급 있음 · 둘 다 못 읽음" "$(unread 44)" 0 "feature/r44:$SD/r44-1.md" "feature/r44:$SD/r44-2.md"
hide "feature/r44:$SD/r44-2.md"; printf 'garbage' > "$W/.git/objects/$hid"
nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmcell/R3.md --root "$W" 2>/dev/null)"
rm -f "$W/.git/objects/$hid"; unhide
assert_contains "$(nbr_head)" "${uncounted}R44 git 읽기 실패 — git grep 실패(rc 128)" "묶음 · 문서 둘 · 하나가 손상됨(git grep 이 도중에 멈춘다): 머리 줄"
assert_not_contains "$(nbr_head)" "단계는" "묶음 · 문서 둘 · 하나가 손상됨: 멈추기 전에 나온 문서로 단계가 어긋났다고 하지 않는다"
nb_block R45 없음 없음 | cell_map 45
cell "묶음 · 설계문서 없음 · 언급만 있음" "$none_line" 0
nb_block R44 없음 없음 | outputs "$SD/r44-1.md, $SD/r44-2.md" | cell_map 44
cell "산출물 둘 · 읽힘" "$clean" 2
cell "산출물 둘 · 하나만 못 읽음" "${uncounted}R44 산출물을 읽지 못했다 — $SD/r44-2.md" 1 "feature/r44:$SD/r44-2.md"
cell "산출물 둘 · 둘 다 못 읽음" "${uncounted}R44 산출물을 읽지 못했다 — $SD/r44-1.md · R44 산출물을 읽지 못했다 — $SD/r44-2.md" 0 "feature/r44:$SD/r44-1.md" "feature/r44:$SD/r44-2.md"
cell "산출물 둘 · 읽힘 · 폴더의 상관없는 문서만 못 읽음" "$clean" 2 "feature/r44:$SD/r44-note.md"
cell "산출물 둘 · 폴더의 트리를 못 읽음" "~${uncounted}R44 산출물이 있는지 확인하지 못했다(git ls-tree 실패" 0 "feature/r44:$SD"
assert_contains "$(nbr_head)" "— $SD/r44-2.md" "산출물 둘 · 폴더의 트리를 못 읽음: 확인하지 못한 경로를 댄다"
nb_block R44 없음 없음 | outputs "$SD/r44-1.md, $SD/아직-없음.md" | cell_map 44
cell "산출물 둘 · 하나는 아직 만들지 않음" "$clean" 1
nb_block R41 없음 없음 | outputs 없음 | cell_map 41
cell "산출물 칸이 「없음」 · 묶음을 드는 문서가 있음(상태 계산처럼 칸을 따른다)" "$none_line" 0
nb_block R1 없음 없음 | outputs "$r1doc, $SD/r8-design.md" | cell_map 1
cell "머지된 이웃 · 산출물 둘 · 하나만 못 읽음" "${uncounted}R1 산출물을 읽지 못했다 — $SD/r8-design.md" 1 "main:$SD/r8-design.md"
spec_field() { sed "s#^- 묶음:.*#- 묶음: 없음#; s#^- 경로 예약:.*#&\\
- spec: $1\\
- 발화: S1\\
- 항목: C1#"; }   # spec_field <경로> — 묶음 없이 spec 칸으로 적은 블록
nb_block R42 없음 없음 | spec_field "$SD/r42-1.md" | cell_map 42
cell "spec 칸 · 읽힘" "$clean" 1
cell "spec 칸 · 못 읽음" "${uncounted}R42 설계문서를 읽지 못했다 — $SD/r42-1.md" 0 "feature/r42:$SD/r42-1.md"
cell "spec 칸 · 읽힘 · 폴더의 상관없는 문서만 못 읽음" "$clean" 1 "feature/r42:$SD/r42-note.md"
nb_block R42 없음 없음 | spec_field "$SD/아직-없음.md" | cell_map 42
cell "spec 칸 · 아직 만들지 않음" "$none_line" 0
# 시작하지 않은 에픽이 산출물 칸에 이미 있던 파일을 적음 — squash 로 머지된 것과 git 으로 가를 수 없어 같은 꼴로 나온다. 브랜치 r46 은 없다.
late46="— 단계는 준비인데 기본 브랜치에 산출물이 있다$unsure"
nb_block R46 없음 없음 | outputs "docs/nb/brief.md, $SD/r8-design.md, $SD/아직-없음.md" | cell_map 46
cell "시작하지 않은 이웃 · 이미 있던 파일 · 읽힘" "$clean" 1
assert_contains "$nbr" "  R46 — 결정 줄 없음 — docs/nb/brief.md $late46" "시작하지 않은 이웃 · 이미 있던 파일에 결정 줄이 없음: 없다고 하지 않고 그 줄에서 알린다"
assert_contains "$nbr" "  R46 — $SD/r8-design.md $late46" "시작하지 않은 이웃 · 이미 있던 파일에 결정 줄이 있음: 결정과 함께 그 줄에서 알린다"
cell "시작하지 않은 이웃 · 이미 있던 파일 둘 · 하나만 못 읽음" "${uncounted}R46 산출물을 읽지 못했다 — docs/nb/brief.md" 1 "main:docs/nb/brief.md"
# 의존도 겹침도 없이 함께 갈 수 있기만 한 에픽 — 결정 줄이 있거나 산출물이 폴더일 때만 보인다
{ nb_block R46 없음 없음 | outputs "docs/nb/brief.md, $SD/r8-design.md"; nb_block R3 없음 없음; } | small_roadmap rmcell
cell "함께 갈 수 있기만 한 에픽 · 읽힘" "$clean" 1
assert_contains "$nbr" "  R46 — $SD/r8-design.md $late46" "함께 갈 수 있기만 한 에픽: 결정과 함께 그 줄에서 알린다"
assert_not_contains "$nbr" "결정 줄 없음" "함께 갈 수 있기만 한 에픽: 결정 줄이 없는 파일은 말하지 않는다"
{ nb_block R46 없음 없음 | outputs docs/nb/brief.md; nb_block R3 없음 없음; } | small_roadmap rmcell
cell "함께 갈 수 있기만 한 에픽 · 결정 줄 없는 파일만 있음" "이웃 에픽의 결정 — 결정 줄이 있는 이웃 에픽 없음" 0
assert_eq "$(last "$nbr")" "$(nbr_head)" "함께 갈 수 있기만 한 에픽 · 결정 줄 없는 파일만 있음: 이웃별 줄이 없다"
cell "함께 갈 수 있기만 한 에픽 · 못 읽음" "${uncounted}R46 산출물을 읽지 못했다 — docs/nb/brief.md" 0 "main:docs/nb/brief.md"
{ nb_block R45 없음 없음; nb_block R46 R45 없음 | outputs "$SD/r8-design.md"; } | cell_map 46
cell "대기 중인 이웃 · 이미 있던 파일 · 읽힘" "$clean" 1
assert_contains "$nbr" "  R46 — $SD/r8-design.md — 단계는 대기인데 기본 브랜치에 산출물이 있다$unsure" "대기 중인 이웃 · 이미 있던 파일: 준비일 때와 같은 꼴로 그 줄에서 알린다"
{ nb_block R46 없음 없음 | outputs docs/nb; nb_block R3 없음 없음; } | small_roadmap rmcell
cell "함께 갈 수 있기만 한 에픽 · 산출물이 폴더" "$clean" 0
assert_contains "$nbr" "  R46 — 산출물이 폴더라 결정을 찾아보지 않았다 — docs/nb" "함께 갈 수 있기만 한 에픽 · 산출물이 폴더: 찾아보지 않은 것을 결정 줄이 없다고 하지 않는다"
# 산출물 칸이 폴더 — 읽지 못한 것이 아니다(시작하지 않은 이웃 · 머지된 이웃)
nb_block R46 없음 없음 | outputs "docs/nb/" | cell_map 46
cell "산출물이 폴더 · 시작하지 않은 이웃" "$clean" 0
assert_contains "$nbr" "  R46 — 산출물이 폴더라 결정을 찾아보지 않았다 — docs/nb/" "산출물이 폴더: 찾아보지 않았다고 그 줄에 적는다"
nb_block R1 없음 없음 | outputs "$r1doc, docs/nb" | cell_map 1
cell "산출물 하나가 폴더 · 머지된 이웃" "$clean" 1
# 머지된 이웃도 참조는 있는데 커밋을 읽지 못한 끝은 댄다
g checkout -q --detach feature/r1 && g commit -q --allow-empty -m "r1 머지 뒤" && g push -q origin HEAD:refs/heads/feature/r1; g checkout -q feature/r3
near_without docs/rm/R3.md "origin/feature/r1"
assert_contains "$(nbr_head)" "R1 origin/feature/r1 의 커밋을 읽지 못했다" "머지된 이웃 · origin 끝이 손상: 그 끝을 댄다"
assert_contains "$nbr" "    - B1 · 결정" "머지된 이웃 · origin 끝이 손상: 기본 브랜치에서 읽은 결정은 그대로 보인다"
g push -q -f origin feature/r1
# PR 캐시로 머지됨이라 아는 squash 머지 — 남은 로컬이 기본 브랜치에 없는 커밋을 가져도 온전한 레포다. 머리 줄에 아무것도 붙지 않는다
g checkout -q -b feature/r47 main && spec_with "$SD/r47-1.md" docs/rmcell/R47.md '- B47 · 결정 · 2026-10-15 · squash' && g add -- docs/superpowers && g commit -qm "r47" && g commit -q --allow-empty -m "r47 둘째" && g push -q origin feature/r47
g checkout -q main && g merge -q --squash feature/r47 && g commit -qm "r47 (#47)" && g push -q origin main; g checkout -q feature/r3
nb_block R47 없음 없음 | cell_map 47
mkdir -p "$W/.claude/spec-distill/conductor/rmcell"
python3 - "$S" "$W/.claude/spec-distill/conductor/rmcell/machine.md" "$(g rev-parse feature/r47)" "$(g rev-parse main)" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import conductor_state as cs
data = cs.empty()
data["PR"].append({"브랜치": "feature/r47", "번호": "#47", "상태": "머지됨", "확인한 때": "2026-10-20 10:00", "headRefOid": sys.argv[3],
                   "교차 레포": "아니오", "baseRefName": "main", "mergeCommit": sys.argv[4], "쓴 세션": "session-aaaa1111"})
data[cs.EPIC_PR].append({"에픽": "R47", "브랜치": "feature/r47", "번호": "#47", "적은 때": "2026-10-20 10:00", "쓴 세션": "session-aaaa1111"})
open(sys.argv[2], "w", encoding="utf-8").write(cs.render_machine("docs/rmcell/roadmap.md", data))
PY
merged47='^  의존: R47 이웃 R47 — 머지됨 · '
g branch -q -f feature/r47 origin/feature/r47~1
cell "squash 로 머지된 이웃 · 로컬이 PR 의 끝보다 뒤처짐" "$clean" 1
assert_grep "$nbr" "$merged47" "양성 대조: 로컬이 뒤처져도 PR 캐시로 머지됨이다"
g checkout -q -B feature/r47 origin/feature/r47 && g merge -q --no-ff -m "기본 브랜치를 합친다" main; g checkout -q feature/r3
cell "squash 로 머지된 이웃 · 남은 로컬에 기본 브랜치를 합침" "$clean" 1
assert_grep "$nbr" "$merged47" "양성 대조: 기본 브랜치를 합쳐도 PR 캐시로 머지됨이다"
# 의존도 겹침도 없는 머지된 에픽 둘(R1 은 머지 커밋, R47 은 squash 뒤 브랜치가 지워짐) — 남은 다른 브랜치에는 이 로드맵 파일이 없다
g branch -q -D feature/r47; g update-ref -d refs/remotes/origin/feature/r47
{ nb_block R1 없음 없음; nb_block R47 없음 없음; nb_block R3 없음 없음; } | small_roadmap rmcell
cell "의존 · 겹침이 없는 머지된 에픽 둘 · 온전한 레포" "$none_line" 0
cell "의존 · 겹침이 없는 머지된 에픽 둘 · 상관없는 브랜치 끝이 손상됨" "~${uncounted}R1 · R47 뒤 계획의 브랜치가 있는지 확인하지 못했다(git log 실패" 0 "feature/r42"
# log.showSignature 를 켜면 git log 가 서명한 커밋의 번호 줄 앞에 서명 확인 줄을 섞는다 — 가짜 git 이 r42 앞에 그 줄만 섞는다
mkdir -p "$T/sig" && cat > "$T/sig/git" <<SH && chmod +x "$T/sig/git"
#!/bin/sh
case " \$* " in *" --simplify-by-decoration "*) ;; *) exec "$(command -v git)" "\$@" ;; esac
out="\$("$(command -v git)" "\$@")" || exit \$?
printf '%s\n' "\$out" | awk '\$0 == "$(g rev-parse feature/r42)" { print "Good \\"git\\" signature for t@example.com with ED25519 key SHA256:abc" } { print }'
SH
assert_contains "$(PATH="$T/sig:$PATH" g log --simplify-by-decoration --format=%H --branches)" "$(printf 'Good "git" signature for t@example.com with ED25519 key SHA256:abc\n%s' "$(g rev-parse feature/r42)")" "양성 대조: git log 에 서명 확인 줄이 섞인다"
PATH="$T/sig:$PATH" cell "의존 · 겹침이 없는 머지된 에픽 둘 · 서명 확인 줄이 섞임" "$none_line" 0
# 다른 브랜치에서 로드맵 경로가 폴더다 — 읽지 못한 사본이 아니다
idx() { GIT_INDEX_FILE="$T/dir.index" g "$@"; }
idx read-tree main && idx update-index --add --cacheinfo "100644,$(g rev-parse main:docs/nb/brief.md),docs/rmcell/roadmap.md/x" && g branch -q r-dir "$(g commit-tree "$(idx write-tree)" -p main -m "로드맵 경로가 폴더")"
assert_eq "$(g cat-file -t r-dir:docs/rmcell/roadmap.md)" "tree" "양성 대조: 그 브랜치에서 로드맵 경로는 폴더다"
cell "의존 · 겹침이 없는 머지된 에픽 둘 · 다른 브랜치의 로드맵 경로가 폴더" "$none_line" 0
g branch -q -D r-dir
rm -rf "$W/.claude/spec-distill/conductor/rmcell"
# 머지된 이웃의 뒤 계획 브랜치는 자기 로드맵 사본에만 적혀 있다 — 사본을 읽지 못하면 그 브랜치가 없는 것이 아니다
nb_block R1 없음 없음 | cell_map 1; g checkout -q -b feature/r1b main
sed 's#^- 브랜치: feature/r1$#- 브랜치: feature/r1, feature/r1b#' "$W/docs/rmcell/roadmap.md" > "$T/later.md"
cell "머지된 이웃 · 뒤 계획의 브랜치 없음" "$none_line" 0
sed 's#docs/rm/R1.md#docs/rmcell/R1.md#; s#첫 결정#둘째 계획의 결정#' "$W/$r1doc" > "$W/$SD/r1b.md"
mkdir -p "$T/rmcell.held" && cp "$W/docs/rmcell/"* "$T/rmcell.held/" && cp "$T/later.md" "$W/docs/rmcell/roadmap.md"
g add -- docs/superpowers docs/rmcell/roadmap.md && g commit -qm "r1 의 둘째 계획"; g checkout -q feature/r3; mkdir -p "$W/docs/rmcell" && cp "$T/rmcell.held/"* "$W/docs/rmcell/"
cell "머지된 이웃 · 뒤 계획의 브랜치 있음" "$clean" 1
assert_grep "$nbr" '^  의존: R1 이웃 R1 — 일부 머지 1/2 · ' "양성 대조: 로드맵 사본을 읽으면 뒤 계획의 브랜치를 찾는다"
cell "머지된 이웃 · 뒤 계획의 로드맵 사본을 못 읽음" "${uncounted}R1 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳 — $(g rev-parse feature/r1b | cut -c1-8))" 0 "feature/r1b:docs/rmcell/roadmap.md"
cell "머지된 이웃 · 상관없는 브랜치 끝이 손상됨(git log 가 멈춘다)" "~${uncounted}R1 뒤 계획의 브랜치가 있는지 확인하지 못했다(git log 실패" 0 "feature/r42"
# 의존도 겹침도 없으면, 사본을 읽지 못해 「머지됨」 이 된 에픽은 함께 진행 중인 에픽에서도 빠진다
{ nb_block R1 없음 없음; nb_block R3 없음 없음; } | small_roadmap rmcell
cell "의존 · 겹침이 없는 에픽 · 뒤 계획의 브랜치 있음" "$clean" 1
cell "의존 · 겹침이 없는 에픽 · 뒤 계획의 로드맵 사본을 못 읽음" "${uncounted}R1 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳 — $(g rev-parse feature/r1b | cut -c1-8))" 0 "feature/r1b:docs/rmcell/roadmap.md"
PATH="$T/sig:$PATH" cell "의존 · 겹침이 없는 에픽 · 서명 확인 줄이 섞임 · 로드맵 사본을 못 읽음" "${uncounted}R1 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳 — $(g rev-parse feature/r1b | cut -c1-8))" 0 "feature/r1b:docs/rmcell/roadmap.md"
# 머지를 알아보지 못한 이웃(R8 — squash 로 머지되고 브랜치가 지워짐)의 뒤 계획 — 상태 계산은 이 이웃의 로드맵 사본을 찾아보지 않는다
nb_block R8 없음 없음 | outputs "$SD/r8-design.md, $SD/r8b.md" | cell_map 8
sed 's#^- 브랜치: feature/r8$#- 브랜치: feature/r8, feature/r8b#' "$W/docs/rmcell/roadmap.md" > "$T/later.md"
cp "$W/docs/rmcell/"* "$T/rmcell.held/"; g checkout -q -b feature/r8b main && mkdir -p "$W/docs/rmcell" && cp "$T/later.md" "$W/docs/rmcell/roadmap.md"
spec_with "$SD/r8b.md" docs/rmcell/R8.md '- B8 · 결정 · 2026-10-15 · 둘째 계획의 결정'; g add -- docs/superpowers docs/rmcell/roadmap.md && g commit -qm "r8 의 둘째 계획"; g checkout -q feature/r3; mkdir -p "$W/docs/rmcell" && cp "$T/rmcell.held/"* "$W/docs/rmcell/"
later8="${uncounted}R8 단계는 준비인데 기본 브랜치에 문서가 있고, 뒤 계획의 브랜치 feature/r8b 이 남아 있다(그 결정까지 읽었는지 확인하지 못했다)"
cell "머지를 알아보지 못한 이웃 · 뒤 계획의 브랜치 있음" "$later8" 1
cell "머지를 알아보지 못한 이웃 · 뒤 계획의 로드맵 사본을 못 읽음" "${uncounted}R8 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳 — $(g rev-parse feature/r8b | cut -c1-8))" 1 "feature/r8b:docs/rmcell/roadmap.md"
g branch -q -m feature/r8b r8-copy
cell "머지를 알아보지 못한 이웃 · 뒤 계획의 이름만 남고 브랜치는 지워짐" "$clean" 1
g update-ref refs/remotes/origin/feature/r8b r8-copy
cell "머지를 알아보지 못한 이웃 · 뒤 계획의 브랜치가 origin 에만 있음" "$later8" 1
g update-ref -d refs/remotes/origin/feature/r8b; g branch -q -m r8-copy feature/r8b
# 뒤 계획도 기본 브랜치에 들어갔는데 브랜치가 남았고, 이 작업 트리의 로드맵은 뒤처져 있다 — 그 결정은 읽혔다
onto_main() { g commit-tree "feature/r8b^{tree}" -p "$main8" "$@"; }   # r8b 는 main 에서 갈라져 트리가 합친 것과 같다
main8="$(g rev-parse origin/main)"; g update-ref refs/remotes/origin/main "$(onto_main -m "r8b (#9)")"
cell "뒤 계획이 squash 로 머지되고 브랜치가 남음 · 작업 트리가 뒤처짐(읽지 않았다고 단정하지 않는다)" "$later8" 2
g update-ref refs/remotes/origin/main "$(onto_main -p feature/r8b -m "r8b 를 합친다")"
g branch -q r8-open "$(g commit-tree "feature/r8b^{tree}" -p origin/main -m "main 에서 갈라진 다른 브랜치")"   # 이 끝의 사본이 r8b 를 이름으로 든다
cell "뒤 계획이 머지 커밋으로 들어가고 브랜치가 남음 · 작업 트리가 뒤처짐" "$clean" 2
g update-ref refs/remotes/origin/main "$main8"; g branch -q -D r8-open feature/r8b
# 객체를 치우지 않은 부분 클론 — 다른 브랜치의 문서는 아직 받지 않았고 스크립트는 받아 오지 않는다. 묶음을 언급하는 문서는
# 체크아웃한 브랜치에도 같은 내용으로 있어 받아진다 — 그래야 git grep 이 종료 코드 0 으로 끝난다(git 2.54. 2.43 은 128 이라 숫자는 견주지 않는다)
nb_block R42 없음 없음 | cell_map 42
g show "feature/r42:$SD/r42-note.md" > "$W/$SD/r42-note.md" && g add -- "$SD/r42-note.md" && g commit -qm "r42 를 언급하는 문서"
g config uploadpack.allowFilter true
git clone -q --filter=blob:none -b feature/r3 "file://$W" "$T/partial" 2>/dev/null
git -C "$T/partial" remote set-head origin main; cp -R "$W/docs/rmcell" "$T/partial/docs/"
missing="$(git -C "$T/partial" rev-list --objects --all --missing=print)"
assert_contains "$missing" "?$(g rev-parse "feature/r42:$SD/r42-1.md")" "양성 대조: 부분 클론에 이웃의 설계문서 객체가 없다"
assert_not_contains "$missing" "?$(g rev-parse "feature/r42:$SD/r42-note.md")" "양성 대조: 부분 클론에 묶음을 언급하는 문서의 객체는 있다"
partial() { nbr="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rmcell/R3.md --root "$T/partial")"; }
partial
assert_contains "$(nbr_head)" "${uncounted}R42 git 읽기 실패 — git grep 실패(rc " "부분 클론: 받지 않은 이웃의 설계문서를 없다고 하지 않는다"
nb_block R1 없음 없음 | cell_map 1; cp "$W/docs/rmcell/"* "$T/partial/docs/rmcell/"
partial
assert_grep "$nbr" '^  의존: R1 이웃 R1 — 머지됨 · ' "양성 대조: 부분 클론에서는 뒤 계획의 브랜치를 찾지 못한다"
assert_contains "$(nbr_head)" "R1 뒤 계획의 브랜치가 있는지 확인하지 못했다(로드맵 사본을 읽지 못한 브랜치 끝 1곳" "부분 클론 · 머지된 이웃: 받지 않은 로드맵 사본을 읽은 것으로 치지 않는다"
(cd "$T" && python3 "$SRB" >/dev/null 2>&1); rc=$?
assert_eq "$rc" "2" "하위 명령 없음 → rc 2"
# ── 6. SKILL 배선(Task 7) — 펜스를 실제로 돌린다 ───────────────────────────────
SKILL="$ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"
fence() {  # fence <표지 이름> — 표지 사이 bash 펜스 본문
  awk -v b="<!-- $1:begin -->" -v e="<!-- $1:end -->" 'index($0,b){f=1;next} index($0,e){f=0} f' "$SKILL" | sed -e '/^```/d'
}
EF="$(fence bundle-entry)"; NF_="$(fence roadmap-position)"
[ -n "$EF" ] && ok "진입 펜스(bundle-entry)가 있다" || no "진입 펜스(bundle-entry)가 없다"
[ -n "$NF_" ] && ok "위치 펜스(roadmap-position)가 있다" || no "위치 펜스(roadmap-position)가 없다"
run_fence() {  # run_fence <펜스 본문> <플러그인 루트> <앞에 붙일 대입들>
  printf '%s\n%s\n' "$3" "$1" > "$T/fence.sh"
  (cd "$W" && CLAUDE_PLUGIN_ROOT="$2" bash "$T/fence.sh" 2>&1)
}
SDROOT="$ROOT/plugins/spec-distill"
out="$(run_fence "$EF" "$SDROOT" "spec_path='$SPEC' bundle_arg='docs/rm/R4.md' repo_root='$W'")"
assert_contains "$out" "bundle-entry: REFUSE" "AC11: 펜스가 다른 묶음을 거부한다"
assert_contains "$out" "[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에" "AC11: 거부에 복귀 문장이 붙는다"
out="$(run_fence "$EF" "$SDROOT" "spec_path='$SPEC' bundle_arg='docs/rm/R3.md' repo_root='$W'")"
assert_contains "$(last "$out")" "bundle-entry: PROCEED " "AC12: 펜스가 통과 줄로 끝난다"
assert_contains "$out" "번호 대조 경고 1개" "AC12: 펜스가 경고 수를 보인다"
mkdir -p "$T/emptyroot"
out="$(run_fence "$EF" "$T/emptyroot" "spec_path='$SPEC' bundle_arg='docs/rm/R3.md' repo_root='$W'")"
assert_eq "$(last "$out")" "bundle-entry: PROCEED -" "스크립트가 없으면 대조 없이 리뷰한다고 말하고 통과한다(경고 1)"
assert_contains "$out" "번호 대조 진입 검사가 실패했다" "실패를 말한다"
out="$(run_fence "$NF_" "$SDROOT" "bundle_path='$W/docs/rm/R3.md' repo_root='$W'")"
assert_contains "$out" "로드맵 속 위치 — docs/rm/roadmap.md" "AC14: 위치 펜스가 위치를 낸다"
out="$(run_fence "$NF_" "$SDROOT" "bundle_path='-' repo_root='$W'")"
assert_eq "$out" "" "위치 펜스: 경로가 - 면 아무것도 내지 않는다"
INPUT_SEC="$(awk '/^## 입력$/{f=1;next} f&&/^## /{exit} f' "$SKILL")"
assert_contains "$INPUT_SEC" "--bundle" "AC11: ## 입력 이 --bundle 을 받는다"
assert_contains "$INPUT_SEC" "source_intent" "AC11: ## 입력 이 source_intent 대조를 말한다"
assert_contains "$INPUT_SEC" "옛 문서는 \`source_interview\`" "AC11: ## 입력 이 옛 머리 키도 읽는다고 말한다"
GATE_SEC="$(awk '/^## 게이트$/{f=1;next} f&&/^## /{exit} f' "$SKILL")"
assert_contains "$GATE_SEC" "진입 펜스가 낸 \`질문 줄:\` 뒤의 글을 질문에서 그대로 알리고, 번호 대조 줄 전체를 \`channel_lines\` 에 넣는다" "AC12: 게이트가 번호 대조 줄을 질문에서 알리게 한다"
assert_file_grep "$SKILL" '^argument-hint: .*--bundle' "argument-hint 에 --bundle"
DEG_SEC="$(awk '/^## degrade 채널$/{f=1;next} f&&/^## /{exit} f' "$SKILL")"
assert_contains "$DEG_SEC" "진입 펜스의 \`질문 줄:\` 뒤의 글을 질문에서 그대로 알리고" "AC12: degrade 채널이 번호 대조의 짧은 줄을 질문에서 알리게 한다"
assert_contains "$DEG_SEC" "번호 대조 경고가 있으면 셋이 비었어도 「이상 없음」·「경고 없음」은 쓰지 않는다" "AC12: degrade 채널의 「이상 없음」 조건이 번호 대조 경고 0 을 요구한다"
POS_PARA="$(awk 'index($0,"**로드맵 속 위치와 이웃 결정 — 2단계 질문 바로 앞.**"){print; exit}' "$SKILL")"
assert_contains "$POS_PARA" "로드맵 속 위치를 보일 수 없다" "AC17: 위치 문단이 그 줄을 다룬다"
assert_contains "$POS_PARA" "그 뒤의 글을 질문에서 그대로 알린다" "AC17: 그 줄을 질문에서 알리게 한다"
assert_contains "$POS_PARA" "channel_lines" "AC17: 그 줄을 channel_lines 에 넣는다"
assert_contains "$DEG_SEC" "「로드맵 속 위치를 보일 수 없다」 줄이 있어도 같다" "AC17: degrade 채널의 「이상 없음」 조건"
assert_contains "$POS_PARA" "이웃 에픽의 결정 — 셀 수 없음" "위치 문단이 이웃을 세지 못한 줄도 다룬다"
assert_contains "$DEG_SEC" "「이웃 에픽의 결정 — 셀 수 없음」" "degrade 채널의 「이상 없음」 조건이 이웃을 세지 못한 줄도 본다"
# ── R5 AC6 — 이웃 읽기가 산출물을 읽는다 ─────────────────────────────────────
g checkout -q main
nb_bundle R7 "C1"
R7_BLOCK="$(printf '### R7 — 이웃 조사\n- 의도: R7\n- 범위: R7\n- 의존: R3\n- 브랜치: feature/r7\n- 묶음: R7.md\n- 경로 예약: 없음\n- 크기: 작음\n- 순서 이유: R2a 뒤\n- 산출물: docs/research/r7.md\n')"
R7_BLOCK="$R7_BLOCK" awk 'index($0, "## 결정 기록") == 1 { print ENVIRON["R7_BLOCK"]; print "" } { print }' \
  "$W/docs/rm/roadmap.md" > "$T/rm.r7" && cp "$T/rm.r7" "$W/docs/rm/roadmap.md"
g add -- docs && g commit -qm "R7 이웃" && g push -q origin main
g checkout -q -b feature/r7 main
put docs/research/r7.md '---\nsource_interview: docs/rm/R7.md\n---\n\n# 조사\n\n## 결정 기록\n\n- B7 · 결정 · 2026-10-17 · 조사 결론 — 「가」\n'
g add -- docs && g commit -qm "r7 산출물"; g checkout -q main; g fetch -q origin
nbr7="$(cd "$T" && python3 "$SRB" neighbors --bundle docs/rm/R3.md --root "$W")"
assert_contains "$nbr7" "R7 — docs/research/r7.md" "AC6: 이웃 결정에 산출물 경로"
assert_contains "$nbr7" "- B7 · 결정 · 2026-10-17 · 조사 결론" "AC6: 이웃 읽기가 산출물의 결정 줄을 읽는다"
assert_contains "$nbr7" "크기 작음" "§6: 이웃 줄에 크기를 보인다"
assert_contains "$nbr7" "순서 이유 R2a 뒤" "§6: 이웃 줄에 순서 이유를 보인다"

# ── R5 계획 2 AC34(N18) — 승인 게이트의 기각 번호 ──────────────────────────────
RJ="$T/rj"; mkdir -p "$RJ"
rj_spec() {  # rj_spec <파일 이름> <번호 대조 절 본문(%b)>
  printf '%b' "---\nsource_interview: docs/rm/R3.md\n---\n\n# 설계\n\n### §1 절\n\n본문\n\n$2" > "$RJ/$1"
}
rj() { (cd "$T" && python3 "$SRB" rejected --spec "$1" --root "$RJ"); }
RJ_TBL='## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n'
RJ_HEAD='이 설계가 받지 않기로 한 번호(번호 대조의 기각)'
rj_spec two.md "${RJ_TBL}| C1 | 반영 | §1 |\n| S1 · S2 | 기각 | R4 로 넘김 |\n| OQ1 | 기각 — R4 | 범위 밖 |\n"
out="$(rj two.md)"; rc=$?
assert_eq "$rc" "0" "AC34: rejected 는 종료 코드 0"
assert_eq "$(printf '%s\n' "$out" | head -n 1)" "$RJ_HEAD 3개 — 반영으로 되돌릴 번호가 있으면 「수정 필요」를 고르고 이어지는 질문의 기타 칸에 그 번호를 적는다." "AC34: 기각 수는 행이 아니라 번호로 센다"
assert_contains "$out" "- S1 · S2 — R4 로 넘김" "AC34: 기각 목록에 번호와 이유"
assert_contains "$out" "- OQ1 — 범위 밖" "AC34: 기각 목록 둘째 행"
assert_not_contains "$out" "C1" "AC34: 반영 행은 싣지 않는다"
rj_spec none.md "${RJ_TBL}| C1 | 반영 | §1 |\n"
assert_eq "$(rj none.md)" "$RJ_HEAD 없음" "AC34: 기각이 없으면 「없음」 한 줄 — 침묵과 다르다"
rj_spec notable.md ""
assert_eq "$(rj notable.md)" "" "AC34: 번호 대조 절이 없는 설계문서면 아무것도 내지 않는다"
rj_spec broken.md "## 번호 대조\n\n| 번호 | 처리 |\n|---|---|\n| C1 | 기각 |\n"
assert_contains "$(rj broken.md)" "$RJ_HEAD — 셀 수 없음:" "Review Focus 1: 깨진 표는 「없음」이 아니라 「셀 수 없음」"
rj_spec dup.md "${RJ_TBL}| C1 | 기각 | 범위 밖 |\n\n${RJ_TBL}| S1 | 기각 | 범위 밖 |\n"
assert_contains "$(rj dup.md)" "$RJ_HEAD — 셀 수 없음:" "Review Focus 1: 번호 대조 절이 둘이면 「셀 수 없음」"
assert_eq "$(rj absent.md)" "$RJ_HEAD — 셀 수 없음: 설계문서를 읽지 못했다(absent.md)" "AC34: 없는 설계문서는 「셀 수 없음」"
(cd "$T" && python3 "$SRB" rejected --spec two.md >/dev/null 2>&1); rc=$?
assert_eq "$rc" "2" "AC34: --root 없음 → 사용법 오류 2"
# SKILL 배선 — 펜스를 실제로 돌리고 자리를 잰다
RF="$(fence rejected-numbers)"
[ -n "$RF" ] && ok "기각 펜스(rejected-numbers)가 있다" || no "기각 펜스(rejected-numbers)가 없다"
out="$(run_fence "$RF" "$SDROOT" "spec_path='$RJ/two.md' repo_root='$RJ'")"
assert_contains "$out" "$RJ_HEAD 3개" "AC34: 펜스가 기각 번호를 낸다"
out="$(run_fence "$RF" "$T/emptyroot" "spec_path='$RJ/two.md' repo_root='$RJ'")"
assert_contains "$out" "[spec-distill] 이 설계가 받지 않기로 한 번호를 셀 수 없다 — 스크립트가 실패했다." "AC34: 스크립트가 없으면 셀 수 없다고 말한다"
pos_of() { awk -v m="$1" 'index($0,m){print NR; exit}' "$SKILL"; }
pa="$(pos_of '<!-- advice-display:begin -->')"; pb="$(pos_of '<!-- rejected-numbers:begin -->')"; pc="$(pos_of '<!-- roadmap-position:begin -->')"
{ [ -n "$pa" ] && [ -n "$pb" ] && [ -n "$pc" ] && [ "$pa" -lt "$pb" ] && [ "$pb" -lt "$pc" ]; } \
  && ok "AC34: 기각 펜스는 참고 목록 뒤 · 로드맵 위치 앞" || no "AC34: 펜스 순서가 다르다(${pa} · ${pb} · ${pc})"
GATE_RJ="$(awk '/^## 게이트$/{f=1;next} f&&/^## /{exit} f' "$SKILL")"
assert_contains "$GATE_RJ" "이 수는 경고로 알리지 않는다" "AC34: 기각 수는 경고가 아니다"
assert_contains "$GATE_RJ" "**기각한 번호 — 2단계 질문 앞(N18).**" "AC34: 게이트 절에 기각 문단 머리"

# AC30 — `--bundle` 을 설명하는 세 자리(머리 설명 · 인자 힌트 · 본문)가 모두 과제 파일을 말한다
BUNDLE_SAYS="$(grep -oE -- '--bundle <[^>]*brief[^>]*>' "$SKILL")"
assert_eq "$(printf '%s\n' "$BUNDLE_SAYS" | grep -c .) $(printf '%s\n' "$BUNDLE_SAYS" | grep -cE '과제 파일|job file')" "3 3" "AC30: --bundle 설명 세 자리가 과제 파일을 말한다"

finish

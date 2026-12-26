#!/usr/bin/env bash
# 바로 설계한 일을 새 형식(`layout: team`)의 하나짜리 로드맵으로 넘기는 길 — `references/single-roadmap.md` 의 차례 그대로
# 짧은 brief · `make --layout team` · 설계문서 옮기기 · 승인을 지나 계획 걸음의 시작 묶음이 나올 때까지 걷는다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_single_roadmap_team.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
team_repo && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt")"; finish; }
# 공통 문서는 이 로드맵이 처음 까는 것이 되게 한다 — 픽스처가 커밋하지 않고 남긴 것을 치운다.
rm -rf "$W/${RD}leader" "$W/${RD}worker" "$W/${RD}HANDBOOK.md"

WT="$T/roadmap-small"                                   # 로드맵 worktree
WORK="feature/small"                                    # 작업 브랜치 — 에픽 브랜치가 된다
OLD_SPEC="docs/superpowers/specs/2026-01-05-small-design.md"
sr() { python3 "$S/single_roadmap.py" "$@" > "$T/sr.txt" 2> "$T/sr.err"; echo $?; }
first() { head -n 1 "$T/sr.txt"; }
done0() { if [ "$1" = "0" ]; then ok "$2"; else no "$2 — $(cat "$T/sr.txt" "$T/sr.err")"; fi; }   # done0 <rc> <메시지>
w() { git -C "$WT" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }

g checkout -q -b "$WORK"
put "$OLD_SPEC" "$(printf '# 글자 수 세기\n\n### §1 세는 명령\n\n글자 수를 세는 명령 하나를 둔다.\n\n## Acceptance Criteria\n\n- AC1: 글자 수를 낸다')"
g commit -qm "설계"
printf '글자 수를 세는 명령을 만들어 줘\n' > "$T/origin.txt"

g worktree add -q "$WT" -b feature/roadmap-small origin/main
done0 "$(sr --root "$WT" short-brief --spec "$W/$OLD_SPEC" --from "$WORK" --origin "$T/origin.txt")" "짧은 brief 를 만든다"
BRIEF="$(sed -n 's/^short-brief: CREATED //p' "$T/sr.txt")"
make_team() {
  sr --root "$WT" make --brief "$BRIEF" --spec "$OLD_SPEC" --branch "$WORK" --name "글자 수 세기" --intent "글자 수를 센다" \
    --scope "한다 세는 명령 하나 / 안 한다 저장 꼴 바꾸기" --approval "승인 — 이어서 리더" --date 2026-01-05 --layout team
}
assert_eq "$(make_team)" "1" "커밋하지 않은 brief 로는 만들지 않는다"
w add -- "$BRIEF" "${BRIEF%.md}.audit.md" "${BRIEF%.md}.state.md" && w commit -qm "짧은 brief"

done0 "$(sr --root "$WT" path --brief "$BRIEF")" "로드맵 경로를 얻는다"
RM="$(sed -n 's/^roadmap-path: NAMED //p' "$T/sr.txt")"
TM="${RM%/roadmap.md}"
done0 "$(sr --root "$W" link-spec --spec "$W/$OLD_SPEC" --roadmap "$RM")" "설계문서에 로드맵을 적는다"
g commit -qm "roadmap 줄" -- "$OLD_SPEC"

done0 "$(make_team)" "새 형식으로 만든다"
assert_eq "$(first)" "single-roadmap: CREATED ${RM}" "첫 줄은 로드맵 경로다"
w add -- docs && w commit -qm "로드맵" && w push -q origin feature/roadmap-small:main && g fetch -q origin \
  && ok "로드맵이 기본 브랜치에 있다" || no "로드맵을 기본 브랜치에 합치지 못했다"

# 옮기기 — 작업 브랜치에서
J="$TM/jobs/E1"
g merge -q --no-edit origin/main && [ -f "$W/$J/sources.md" ] && [ -f "$W/${RD}HANDBOOK.md" ] \
  && ok "작업 브랜치에 과제 폴더와 공통 문서가 들어왔다" || no "작업 브랜치에 과제 폴더나 공통 문서가 없다"
g mv "$OLD_SPEC" "$J/design.md"
python3 - "$W/$J/design.md" "$J/INTENT.md" <<'PY'
import sys
path, intent = sys.argv[1:]
text = open(path, encoding="utf-8").read()
head, body = text.split("\n---\n", 1)
rows = "## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n| C1 · S1 | 반영 | §1 |\n"
open(path, "w", encoding="utf-8").write(head + "\nsource_intent: " + intent + "\n---\n" + body.rstrip("\n") + "\n\n" + rows)
PY
rc=0; (cd "$W" && python3 "$S/check_bundle_coverage.py" "$J/sources.md" "$J/design.md") > "$T/cov.txt" 2>&1 || rc=$?
[ "$rc" = "0" ] && ok "번호 파일의 번호가 옮긴 설계문서에 모두 있다" || no "번호 대조 rc ${rc} — $(cat "$T/cov.txt")"
g add -- "$J/design.md" && g commit -qm "설계문서를 과제 폴더로 옮긴다" -- "$OLD_SPEC" "$J/design.md"
assert_eq "$(g status --porcelain)" "" "옮긴 커밋에 빠진 것이 없다"

# 승인 — 옮긴 문서로
claim && ok "지휘 표지를 쥔다" || no "지휘 표지를 쥐지 못했다 — $(cat "$T/led.txt")"
check 1 "승인 전에는 계획 묶음이 나오지 않는다" --job E1 --stage plan --plan 1
assert_contains "$(cat "$T/b.err")" "spec 승인" "멈춘 까닭은 승인이다"
approved "spec 승인" E1 && ok "옮긴 문서로 승인받는다" || no "승인 줄을 적지 못했다 — $(cat "$T/led.txt")"
check 0 "승인 뒤 계획 묶음이 나온다" --job E1 --stage plan --plan 1
assert_contains "$(sed -n '/읽을 것/,/^쓸 것/p' "$T/b.txt")" "$J/design.md" "읽을 것에 옮긴 설계문서가 있다"
finish

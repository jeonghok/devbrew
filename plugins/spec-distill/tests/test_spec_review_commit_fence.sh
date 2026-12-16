#!/usr/bin/env bash
# spec 리뷰의 이어 가는 게이트 — 승인 뒤 설계문서 하나만 커밋하는 펜스(spec-commit)를 실제 git 저장소에서 돌린다.
# 마지막 줄 판결: CLEAN · COMMITTED <짧은 해시> · REFUSED <사유>. 기본 브랜치 · detached · git 밖 · 빈 입력은 거절한다.
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT
SR="$SD/skills/spec-review/SKILL.md"

fence() {   # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
BODY="$(fence "$SR" spec-commit)"
[ -n "$BODY" ] && ok "양성: spec-commit 펜스를 뽑았다" || { no "SKILL.md 에 spec-commit 펜스가 없다 — 아래 단언이 공허하다"; finish; exit $?; }

assert_contains "$(cat "$SR")" '문서가 바뀌므로 진행 직전의 미커밋 확인이 그 변경을 알리고, 이어 가는 게이트의 승인이면 커밋 펜스가 커밋한다' "spec-review: 참고 목록 박제 뒤 커밋 시점이 이어 가는 게이트와 맞는다"
assert_not_contains "$(cat "$SR")" '①/② 의 미커밋 확인이 그 변경을' "spec-review: 옛 「①/② 의 미커밋 확인이 그 변경을」 이 없다(양성 짝: 위 단언)"

g() { git -c user.name=t -c user.email=t@t -c init.defaultBranch=main "$@"; }
mkrepo() {   # mkrepo <이름> → origin(bare) 의 main 을 기본으로 둔 작업 저장소, feat 브랜치 위
  local r="$T/$1"
  g init -q --bare "$r.origin.git"
  g init -q -b main "$r"; mkdir -p "$r/docs/specs"
  printf '# A\n' > "$r/docs/specs/a-design.md"; printf 'x\n' > "$r/other.txt"
  g -C "$r" add -A; g -C "$r" commit -q -m init
  g -C "$r" remote add origin "$r.origin.git"; g -C "$r" push -q origin main 2>/dev/null
  g -C "$r" remote set-head origin main
  g -C "$r" checkout -q -b feat
  printf '%s' "$r"
}
run() {   # run <spec_path 값> [<cwd>] → 펜스 출력
  ( cd "${2:-$T}" && CLAUDE_PLUGIN_ROOT="$SD" GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t \
      bash -c "IFS= read -r spec_path <<'DEVBREW_PATH_EOF'
$1
DEVBREW_PATH_EOF
$BODY" 2>&1 )
}
last() { printf '%s\n' "$1" | tail -n 1; }

# test_clean
r="$(mkrepo clean)"; out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_clean: 커밋된 그대로면 CLEAN"

# test_commits_only_spec
r="$(mkrepo only)"; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; printf 'y\n' > "$r/other.txt"; g -C "$r" add other.txt
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: COMMITTED "?*) ok "test_commits_only_spec: COMMITTED 판결" ;; *) no "test_commits_only_spec: COMMITTED 가 아니다 — $(last "$out")" ;; esac
assert_eq "$(g -C "$r" show --name-only --pretty=format: HEAD | grep -c .)" "1" "test_commits_only_spec: 커밋에 파일 하나"
assert_eq "$(g -C "$r" show --name-only --pretty=format: HEAD | grep .)" "docs/specs/a-design.md" "test_commits_only_spec: 그 하나가 설계문서"
assert_eq "$(g -C "$r" diff --cached --name-only)" "other.txt" "test_commits_only_spec: stage 해 둔 다른 파일은 그대로 남는다"
assert_contains "$(g -C "$r" log -1 --pretty=%s)" "docs(spec): a-design 리뷰 결과" "test_commits_only_spec: 커밋 메시지"

# test_refuses_default_branch
r="$(mkrepo onmain)"; g -C "$r" checkout -q main; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_refuses_default_branch: REFUSED" ;; *) no "test_refuses_default_branch: REFUSED 가 아니다 — $(last "$out")" ;; esac
assert_contains "$out" "직접 커밋하라: $r/docs/specs/a-design.md" "test_refuses_default_branch: 손으로 커밋할 경로를 보인다"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_default_branch: HEAD 그대로"

# test_refuses_detached
r="$(mkrepo detached)"; g -C "$r" checkout -q --detach; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_refuses_detached: REFUSED" ;; *) no "test_refuses_detached: REFUSED 가 아니다 — $(last "$out")" ;; esac
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_detached: HEAD 그대로"

# test_refuses_outside_git
mkdir -p "$T/plain"; printf '# A\n' > "$T/plain/a-design.md"
out="$(run "$T/plain/a-design.md" "$T/plain")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_refuses_outside_git: REFUSED" ;; *) no "test_refuses_outside_git: REFUSED 가 아니다 — $(last "$out")" ;; esac

# test_refuses_untracked — git add 를 하지 않는다: 추적하지 않는 문서는 커밋하지 않고 손 커밋을 보인다
r="$(mkrepo untracked)"; printf '# N\n' > "$r/docs/specs/n-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/n-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 추적하지 않는 문서" "test_refuses_untracked: REFUSED 추적하지 않는 문서"
assert_contains "$out" "직접 커밋하라: $r/docs/specs/n-design.md" "test_refuses_untracked: 손으로 커밋할 경로를 보인다"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_untracked: HEAD 그대로"
assert_eq "$(g -C "$r" diff --cached --name-only)" "" "test_refuses_untracked: stage 에 아무것도 올리지 않는다"
assert_not_contains "$BODY" "git -C \"\$top\" add" "펜스 본문에 git add 가 없다(양성 짝: test_commits_only_spec 의 COMMITTED)"

# test_refuses_ignored — git 이 무시하는 미추적 문서를 CLEAN 으로 읽지 않는다
r="$(mkrepo ignored)"; printf 'docs/specs/i-design.md\n' > "$r/.gitignore"; g -C "$r" add .gitignore; g -C "$r" commit -q -m ignore
printf '# I\n' > "$r/docs/specs/i-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/i-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 추적하지 않는 문서" "test_refuses_ignored: 무시되는 문서는 CLEAN 이 아니라 REFUSED"
assert_contains "$out" "직접 커밋하라: $r/docs/specs/i-design.md" "test_refuses_ignored: 손으로 커밋할 경로를 보인다"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_ignored: HEAD 그대로"

# test_refuses_status_failure — git status 가 실패하면 CLEAN 이 아니라 REFUSED
r="$(mkrepo statusfail)"; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; printf 'garbage' > "$r/.git/index"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: REFUSED 상태 확인 실패 rc "?*) ok "test_refuses_status_failure: REFUSED 상태 확인 실패" ;; *) no "test_refuses_status_failure: REFUSED 상태 확인 실패가 아니다 — $(last "$out")" ;; esac
assert_contains "$out" "직접 커밋하라: $r/docs/specs/a-design.md" "test_refuses_status_failure: 손으로 커밋할 경로를 보인다"

# test_refuses_untracked_status_uno — status.showUntrackedFiles=no 여도 추적 안 된 문서는 CLEAN 이 아니라 REFUSED
r="$(mkrepo uno)"; g -C "$r" config status.showUntrackedFiles no; printf '# N\n' > "$r/docs/specs/n-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/n-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 추적하지 않는 문서" "test_refuses_untracked_status_uno: 설정이 미추적을 숨겨도 REFUSED"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_untracked_status_uno: HEAD 그대로"

# test_refuses_commit_failure — git commit 이 실패하면 COMMITTED 가 아니라 REFUSED
r="$(mkrepo commitfail)"; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; printf '#!/bin/sh\nexit 1\n' > "$r/.git/hooks/pre-commit"; chmod +x "$r/.git/hooks/pre-commit"; h0="$(g -C "$r" rev-parse HEAD)"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 커밋 실패 rc 1" "test_refuses_commit_failure: 커밋이 실패하면 REFUSED"
assert_contains "$out" "직접 커밋하라: $r/docs/specs/a-design.md" "test_refuses_commit_failure: 손으로 커밋할 경로를 보인다"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_commit_failure: HEAD 그대로"

# test_refuses_empty_input
out="$(run "" "$T")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_refuses_empty_input: REFUSED" ;; *) no "test_refuses_empty_input: REFUSED 가 아니다 — $(last "$out")" ;; esac

# ── 승인 줄 펜스(roadmap-approval) — 지휘자 없이 승인한 로드맵 에픽(#382) ──────────────────────────────
# 승인 줄을 설계문서 `## 지휘 기록` 에 적어, 커밋 펜스가 그 줄째 커밋하고 지휘자가 그 줄로 spec 승인을 센다.
# 마지막 줄 판결: WRITTEN · SKIPPED <사유> · FAILED rc <n> · FAILED 읽히지 않음. 어느 판결이든 펜스는 rc 0 이다.
ABODY="$(fence "$SR" roadmap-approval)"
if [ -z "$ABODY" ]; then no "SKILL.md 에 roadmap-approval 펜스가 없다 — 아래 단언이 공허하다"; finish; exit $?; fi
ok "양성: roadmap-approval 펜스를 뽑았다"
run_approval() {   # run_approval <spec_path> <choice> <cwd> → 경로 대입 줄 두 개 + 승인 줄 펜스의 출력(rc 는 펜스의 것)
  ( cd "$3" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "IFS= read -r spec_path <<'DEVBREW_PATH_EOF'
$1
DEVBREW_PATH_EOF
IFS= read -r approval_choice <<'DEVBREW_PATH_EOF'
$2
DEVBREW_PATH_EOF
$ABODY" 2>&1 )
}
appr_date() { g -C "$1" show "HEAD:$2" | PYTHONPATH="$SD/scripts" python3 -c 'import sys, roadmap_model as m; print(m.approval_date(sys.stdin.read()))'; }
rmdoc() {   # rmdoc <repo> [<본문 덧붙임>] → feat 위에 roadmap: frontmatter 를 가진 설계문서를 커밋
  printf -- '---\nroadmap: docs/r/roadmap.md\n---\n\n# A\n%s' "${2:-}" > "$1/docs/specs/a-design.md"
  g -C "$1" add -A; g -C "$1" commit -q -m roadmap-doc
}
TODAY="$(date +%F)"

# test_approval_then_commit — 승인 줄을 적고, 커밋 펜스가 그 줄째 커밋하고, 지휘자가 읽는 함수가 오늘 날짜로 읽는다(AC1)
r="$(mkrepo appr)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_then_commit: WRITTEN"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: COMMITTED "?*) ok "test_approval_then_commit: 커밋 펜스가 COMMITTED" ;; *) no "test_approval_then_commit: COMMITTED 가 아니다 — $(last "$out")" ;; esac
assert_eq "$(appr_date "$r" docs/specs/a-design.md)" "$TODAY" "test_approval_then_commit: 커밋된 설계문서의 spec 승인 날짜가 오늘"
assert_contains "$(g -C "$r" show HEAD:docs/specs/a-design.md)" "- spec 승인 · ${TODAY} · 「승인 — 이어서 지휘자」" "test_approval_then_commit: 고른 선택지 원문이 승인 줄에 든다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_then_commit: 커밋 뒤 남은 변경이 없다"
assert_eq "$(g -C "$r" show HEAD:docs/specs/a-design.md | grep -c '^- spec 승인 · ')" "1" "test_approval_then_commit: 승인 줄은 하나다"
r="$(mkrepo appr2)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"
assert_contains "$out" "커밋됐는지는 아래 커밋 펜스의 판결로 본다" "test_approval_then_commit: WRITTEN 글은 확인한 것(적었다)만 말하고 커밋은 커밋 펜스 판결에 맡긴다"
assert_not_contains "$out" "함께 커밋한다" "test_approval_then_commit: 아직 확인하지 않은 커밋을 단정하지 않는다(양성 짝: 위 단언)"

# test_approval_choice_literal — 기타 칸 글의 따옴표 · $ · 역따옴표가 셸로 새지 않고 글자 그대로 든다
r="$(mkrepo apprlit)"; rmdoc "$r"
CH="여기서 계속 \"\$HOME\" \`touch $T/pwned-a\` '\$(touch $T/pwned-b)'"
out="$(run_approval "$r/docs/specs/a-design.md" "$CH" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_choice_literal: WRITTEN"
assert_contains "$(cat "$r/docs/specs/a-design.md")" "「${CH}」" "test_approval_choice_literal: 글자 그대로 승인 줄에 든다"
assert_eq "$(ls "$T" | grep -c '^pwned-')" "0" "test_approval_choice_literal: 글 안의 명령이 돌지 않았다"

# test_approval_empty_choice — 고른 글이 비면(여러 줄인 기타 칸 글은 비워 넘긴다) 빈 「」 줄을 쓰지 않고 건너뛴다(#382 리뷰 4)
r="$(mkrepo apprempty)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_empty_choice: 펜스 rc 0 — 흐름을 막지 않는다"
assert_eq "$(last "$out")" "approval-line: SKIPPED 고른 글 없음" "test_approval_empty_choice: SKIPPED 고른 글 없음"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_empty_choice: 지휘자가 다시 물을 수 있다고 알린다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_empty_choice: 설계문서가 바뀌지 않는다"
assert_contains "$(cat "$SR")" '- `approval_choice` — 승인 게이트에서 고른 선택지 원문(기타 칸이면 사용자가 적은 글 그대로). 기타 칸 글이 여러 줄이면 이 변수만은 멈추지 않고 값 줄을 빈 줄로 둔다 — 승인 줄 펜스가 승인 줄만 건너뛰고 커밋 · 지휘자 부르기는 그대로 잇는다' "spec-review: approval_choice 정의 줄 — 여러 줄 글은 비워 넘겨 흐름을 잇는다(#382 리뷰 4 · 5)"

# test_approval_dash_choice — 「-」 로 시작하는 기타 칸 글도 옵션으로 읽히지 않고 승인 줄에 든다(#382 리뷰 1)
r="$(mkrepo apprdash)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "-승인" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_dash_choice: WRITTEN"
assert_contains "$(cat "$r/docs/specs/a-design.md")" "- spec 승인 · ${TODAY} · 「-승인」" "test_approval_dash_choice: 글자 그대로 승인 줄에 든다"

# test_approval_cwd_outside_repo — 작업 폴더가 레포 밖이어도 설계문서의 레포에 적는다(#382 리뷰 2)
r="$(mkrepo apprcwd)"; rmdoc "$r"; mkdir -p "$T/outside"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$T/outside")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_cwd_outside_repo: WRITTEN"
assert_contains "$(cat "$r/docs/specs/a-design.md")" "- spec 승인 · ${TODAY} · 「승인 — 이어서 지휘자」" "test_approval_cwd_outside_repo: 설계문서에 승인 줄이 든다"

# test_approval_on_default_branch — 기본 브랜치에서 깨끗한 문서를 승인하면 적지 않는다 — 커밋 펜스가 예전처럼 CLEAN(#382 리뷰 6)
r="$(mkrepo apprmain)"; g -C "$r" checkout -q main; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_on_default_branch: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 기본 브랜치" "test_approval_on_default_branch: SKIPPED 기본 브랜치"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_on_default_branch: 지휘자가 다시 물을 수 있다고 알린다"
assert_contains "$out" "아래 커밋 펜스도 기본 브랜치에서는 이 문서를 커밋하지 않는다" "test_approval_on_default_branch: 확인한 사실(커밋 펜스의 동작)을 말한다"
assert_not_contains "$out" "깨끗하던" "test_approval_on_default_branch: 확인하지 않은 문서 상태를 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_on_default_branch: 설계문서가 바뀌지 않는다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_approval_on_default_branch: 이어 도는 커밋 펜스가 CLEAN — 지휘자로 간다"

# test_approval_on_detached_head — detached HEAD 도 같다(#382 리뷰 6)
r="$(mkrepo apprdet)"; rmdoc "$r"; g -C "$r" checkout -q --detach
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED detached HEAD" "test_approval_on_detached_head: SKIPPED detached HEAD"
assert_contains "$out" "아래 커밋 펜스도 detached HEAD 에서는 이 문서를 커밋하지 않는다" "test_approval_on_detached_head: 확인한 사실을 말한다"
assert_not_contains "$out" "깨끗하던" "test_approval_on_detached_head: 문서 상태를 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_on_detached_head: 설계문서가 바뀌지 않는다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_approval_on_detached_head: 이어 도는 커밋 펜스가 CLEAN"

# test_approval_default_branch_unknown — 기본 브랜치를 판정하지 못하면 사유(repo_defaults 의 글)를 보이고 건너뛴다(qg 리뷰 B1 · S3)
r="$(mkrepo apprnohead)"; rmdoc "$r"; g -C "$r" remote remove origin
printf 'review edit\n' >> "$r/docs/specs/a-design.md"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_default_branch_unknown: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 기본 브랜치 판정 실패" "test_approval_default_branch_unknown: SKIPPED 기본 브랜치 판정 실패"
assert_contains "$out" "origin 원격이 없다" "test_approval_default_branch_unknown: 판정하지 못한 사유를 버리지 않고 보인다"
assert_contains "$out" "아래 커밋 펜스도 같은 이유로 이 문서를 커밋하지 않는다" "test_approval_default_branch_unknown: 확인한 사실을 말한다"
assert_not_contains "$out" "깨끗하던" "test_approval_default_branch_unknown: 리뷰 수정이 남은 문서를 「깨끗하던」 이라 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/specs/a-design.md")" "0" "test_approval_default_branch_unknown: 승인 줄을 적지 않았다"

# test_approval_symlink — 설계문서가 심볼릭 링크면 적지 않는다 — 링크를 보통 파일로 바꾸지 않고, 커밋 펜스는 그대로 거절한다(qg 리뷰 B2)
r="$(mkrepo apprlink)"; rmdoc "$r"; cp "$r/docs/specs/a-design.md" "$r/docs/real.md"; g -C "$r" add -A; g -C "$r" commit -q -m real
rm "$r/docs/specs/a-design.md"; ln -s ../real.md "$r/docs/specs/a-design.md"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_symlink: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 심볼릭 링크" "test_approval_symlink: SKIPPED 심볼릭 링크"
if [ -L "$r/docs/specs/a-design.md" ]; then ok "test_approval_symlink: 링크가 링크로 남았다"; else no "test_approval_symlink: 링크가 보통 파일로 바뀌었다"; fi
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/real.md")" "0" "test_approval_symlink: 링크 대상에도 적지 않았다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_approval_symlink: 커밋 펜스가 링크를 거절한다(동작을 맞춘 짝)" ;; *) no "test_approval_symlink: 커밋 펜스가 거절하지 않았다 — $(last "$out")" ;; esac

# test_approval_unreadable_after_write — 적은 줄을 지휘자가 읽는 함수로 다시 읽어, 날짜가 안 읽히면 WRITTEN 이 아니다(#382 리뷰 7)
# 이 픽스처는 중첩 코드 블록 판별의 결함(#468)으로 승인 줄이 안 읽히게 만든다 — #468 을 고치면 이 테스트가 붉어진다.
# 그때는 다시 읽기 갈래를 다른 방법으로 일으키도록 이 픽스처를 바꾼다.
r="$(mkrepo apprfence)"; rmdoc "$r" "$(printf '\n````md\n```bash\necho hi\n````\n')"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_unreadable_after_write: 펜스 rc 0 — 흐름을 막지 않는다"
assert_eq "$(last "$out")" "approval-line: FAILED 읽히지 않음" "test_approval_unreadable_after_write: FAILED 읽히지 않음"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_unreadable_after_write: 지휘자가 다시 물을 수 있다고 알린다"

# test_approval_record_fails — 깨진 지휘 기록(머리 둘)이면 FAILED 로 알리고 펜스는 rc 0, 커밋 펜스는 평소대로(AC4)
r="$(mkrepo apprbad)"; rmdoc "$r" "$(printf '\n## 지휘 기록\n\n- a\n\n## 지휘 기록\n\n- b\n')"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_record_fails: 펜스 rc 0 — 흐름을 막지 않는다"
assert_eq "$(last "$out")" "approval-line: FAILED rc 3" "test_approval_record_fails: FAILED rc 3"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_record_fails: 지휘자가 다시 물을 수 있다고 알린다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_approval_record_fails: 이어 도는 커밋 펜스가 평소대로"

mk_intent() {   # mk_intent <INTENT.md 경로> <로드맵 상대 경로> — 과제 틀을 채운 INTENT.md(record 가 결정 기록 칸에 쓸 수 있는 꼴)
  PYTHONPATH="$SD/scripts" python3 - "$1" "$2" <<'PY_INTENT'
import sys, team_files as TF, team_layout as TL
tmpl = (TF.TEMPLATES / TL.INTENT_FILE).read_text(encoding="utf-8")
open(sys.argv[1], "w", encoding="utf-8").write(TF.render_intent(tmpl, "E1", TF.KIND_EPIC, sys.argv[2], "목표 한 줄", "원문 한 줄", "- 없음"))
PY_INTENT
}
# test_approval_team_skips — layout: team 로드맵의 과제 폴더 안 설계문서면(하위 폴더 · human_gate 끔이어도) 적지 않는다(AC3 · #382 리뷰 3)
r="$(mkrepo apprteam)"; J=docs/superpowers/roadmaps/tq; g -C "$r" checkout -q main; mkdir -p "$r/$J/jobs/E1/draft"
printf -- '---\ntype: roadmap\nsource_brief: b.md\nlayout: team\n---\n\n# tq\n' > "$r/$J/roadmap.md"
mk_intent "$r/$J/jobs/E1/INTENT.md" "$J/roadmap.md"; printf -- '---\nhuman_gate: 끔\n---\n' > "$r/.devbrew.md"
printf -- '---\nroadmap: %s/roadmap.md\n---\n\n# A\n' "$J" > "$r/$J/jobs/E1/draft/design.md"
g -C "$r" add -A; g -C "$r" commit -q -m team; g -C "$r" push -q origin main 2>/dev/null; g -C "$r" checkout -q feat; g -C "$r" merge -q --ff-only main
out="$(run_approval "$r/$J/jobs/E1/draft/design.md" "승인 — 이어서 지휘자" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED team" "test_approval_team_skips: SKIPPED team"
assert_contains "$out" "layout: team 로드맵의 과제 폴더 안이다" "test_approval_team_skips: 지휘자와 같은 판별로 확인한 사실을 말한다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_team_skips: INTENT.md · 설계문서가 바뀌지 않는다"

# test_approval_stderr_noise — 파이썬이 진단 글을 표준 오류에 내도 team 판별 · 다시 읽기 판정이 바뀌지 않는다(qg 리뷰 B3)
NOISE="$T/noise"; mkdir -p "$NOISE"; printf 'import sys\nprint("warning: noise", file=sys.stderr)\n' > "$NOISE/sitecustomize.py"
out="$(PYTHONPATH="$NOISE" run_approval "$r/$J/jobs/E1/draft/design.md" "승인 — 이어서 지휘자" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED team" "test_approval_stderr_noise: 진단 글이 섞여도 team 으로 판별한다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_stderr_noise: INTENT.md 에 쓰지 않았다"
r2="$(mkrepo apprnoise)"; rmdoc "$r2"
out="$(PYTHONPATH="$NOISE" run_approval "$r2/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r2")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_stderr_noise: 진단 글이 섞여도 다시 읽은 날짜로 WRITTEN"

# test_approval_intent_beside_classic — team 로드맵이 아니면 옆에 INTENT.md 가 있어도 짐작으로 건너뛰지 않는다(양성 짝: 위 단언)
r="$(mkrepo apprbeside)"; printf '# intent\n' > "$r/docs/specs/INTENT.md"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_intent_beside_classic: WRITTEN"

# test_approval_pairs_with_commit_fence — 두 펜스의 「커밋할 수 있나」 가 맞물린다(#382 리뷰 6 · 짝 테스트):
# 승인 줄 펜스가 브랜치 때문에 건너뛰는 자리 ⇔ 커밋 펜스가 바뀐 문서를 거절하는 자리. 한쪽 검사만 바뀌면 여기서 깨진다.
pair_case() {   # pair_case <이름> <준비: main | detached | nohead | feat>
  local ra rc_ va vc
  ra="$(mkrepo "pa-$1")"; rc_="$(mkrepo "pc-$1")"
  for x in "$ra" "$rc_"; do
    case "$2" in
      main) g -C "$x" checkout -q main; rmdoc "$x" ;;
      detached) rmdoc "$x"; g -C "$x" checkout -q --detach ;;
      nohead) rmdoc "$x"; g -C "$x" remote remove origin ;;
      feat) rmdoc "$x" ;;
    esac
  done
  va="$(last "$(run_approval "$ra/docs/specs/a-design.md" "승인 — 이어서 지휘자" "$ra")")"
  printf 'more\n' >> "$rc_/docs/specs/a-design.md"
  vc="$(last "$(run "$rc_/docs/specs/a-design.md" "$rc_")")"
  case "$va" in "approval-line: SKIPPED 기본 브랜치"*|"approval-line: SKIPPED detached HEAD") a=skip ;; "approval-line: WRITTEN") a=write ;; *) a="?($va)" ;; esac
  case "$vc" in "spec-commit: REFUSED "*) c=refuse ;; "spec-commit: COMMITTED "*) c=commit ;; *) c="?($vc)" ;; esac
  if { [ "$a" = skip ] && [ "$c" = refuse ]; } || { [ "$a" = write ] && [ "$c" = commit ]; }; then
    ok "test_approval_pairs_with_commit_fence[$1]: 승인 줄 ${a} ⇔ 커밋 ${c}"
  else
    no "test_approval_pairs_with_commit_fence[$1]: 어긋남 — 승인 줄 「${va}」 · 커밋 「${vc}」"
  fi
}
pair_case main main; pair_case detached detached; pair_case nohead nohead; pair_case feat feat

# test_approval_empty_spec_path
out="$(run_approval "" "승인 — 이어서 지휘자" "$T")"
assert_eq "$(last "$out")" "approval-line: SKIPPED 입력 없음" "test_approval_empty_spec_path: SKIPPED 입력 없음"

finish

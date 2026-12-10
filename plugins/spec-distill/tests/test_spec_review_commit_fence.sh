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

finish

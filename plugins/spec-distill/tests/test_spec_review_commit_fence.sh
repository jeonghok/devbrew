#!/usr/bin/env bash
# spec 리뷰의 이어 가는 게이트 — 승인 뒤 설계문서 하나만 커밋하는 펜스(spec-commit)를 실제 git 저장소에서 돌린다.
# 마지막 줄 판결: CLEAN · COMMITTED <짧은 해시> · REFUSED <사유>. 기본 브랜치 · detached · git 밖 · 빈 입력은 거절한다.
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1   # 이 컴퓨터의 git 설정(커밋 서명 등)을 타지 않는다
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT
SR="$SD/skills/spec-review/SKILL.md"
unset GIT_CONFIG_COUNT   # 부른 쪽이 환경 변수로 준 git 설정(url.insteadOf 따위)이 가짜 ssh 를 비껴가게 하지 않는다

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

# test_design_on_the_default_branch — 깨지면: 기본 브랜치에서 설계를 승인한 사용자가 리더 선택지를 고른 뒤에 막힌다.
# 게이트 앞의 판결 펜스(leader-usable)는 NO 이고, 그 갈래의 커밋 펜스는 커밋된 문서에 CLEAN 을 낸다(이어서 writing-plans).
GATE="$(fence "$SR" leader-usable)"
[ -n "$GATE" ] && ok "양성: leader-usable 펜스를 뽑았다" || no "SKILL.md 에 leader-usable 펜스가 없다"
r="$(mkrepo gate)"; g -C "$r" config remote.origin.url https://github.com/o/r.git
mkdir -p "$T/gh"; printf '#!/bin/sh\nexit 1\n' > "$T/gh/gh"; chmod +x "$T/gh/gh"
gate() { BODY="$GATE" PATH="$T/gh:$PATH" run "$r/docs/specs/a-design.md" "$r" | head -n 1; }
assert_eq "$(gate)" "leader-usable: YES" "test_design_on_the_default_branch: 작업 브랜치면 YES"
g -C "$r" checkout -q main
case "$(gate)" in "leader-usable: NO "*main*) ok "test_design_on_the_default_branch: 기본 브랜치면 NO 와 이유" ;; *) no "test_design_on_the_default_branch: NO 가 아니다 — $(gate)" ;; esac
assert_eq "$(last "$(run "$r/docs/specs/a-design.md" "$r")")" "spec-commit: CLEAN" "test_design_on_the_default_branch: 옛 갈래의 커밋 펜스는 CLEAN"

# test_unknown_default_branch — `git init` 뒤 push 만 한 레포에는 origin/HEAD 가 없다. 게이트의 판결은 NO 이고, 글의 펜스가
# 원격에 물어 origin/HEAD 를 만들면 다시 돌린 판결이 갈린다. 원격은 가짜 ssh 가 여는 로컬 저장소다.
ASK="$(fence "$SR" ask-default-branch)"
[ -n "$ASK" ] && ok "양성: ask-default-branch 펜스를 뽑았다" || no "SKILL.md 에 ask-default-branch 펜스가 없다"
printf '#!/bin/sh\n[ -e "%s/down" ] && exit 255\nexec git upload-pack "%s"\n' "$T" "$r.origin.git" > "$T/ssh"; chmod +x "$T/ssh"
g -C "$r" config remote.origin.url git@github.com:o/r.git; g -C "$r" config core.sshCommand "$T/ssh"
ask() { BODY="$ASK" run "$r/docs/specs/a-design.md" "$T" >/dev/null; }
g -C "$r" remote set-head origin --delete
case "$(gate)" in "leader-usable: NO "*) ok "test_unknown_default_branch: 모르면 NO" ;; *) no "test_unknown_default_branch: NO 가 아니다 — $(gate)" ;; esac
: > "$T/down"; ask
case "$(gate)" in "leader-usable: NO "*) ok "test_unknown_default_branch: 원격에 닿지 못하면 그대로 NO" ;; *) no "test_unknown_default_branch: NO 가 아니다 — $(gate)" ;; esac
assert_eq "$(last "$(run "$r/docs/specs/a-design.md" "$r")")" "spec-commit: CLEAN" "test_unknown_default_branch: 옛 갈래의 커밋 펜스는 CLEAN"
rm -f "$T/down"; ask
case "$(gate)" in "leader-usable: NO "*"기본 브랜치 main 위다"*) ok "test_unknown_default_branch: 알아낸 뒤 기본 브랜치면 NO" ;; *) no "test_unknown_default_branch: NO 가 아니다 — $(gate)" ;; esac
g -C "$r" remote set-head origin --delete; g -C "$r" checkout -q feat; ask
assert_eq "$(gate)" "leader-usable: YES" "test_unknown_default_branch: 알아낸 뒤 작업 브랜치면 YES"
# 깨지면: 경로를 대입하지 않은 펜스가 지금 폴더에 있는 레포의 origin/HEAD 를 바꾼다
g -C "$r" remote set-head origin --delete
for sh_bin in bash zsh; do
  command -v "$sh_bin" >/dev/null 2>&1 || { echo "  SKIP: test_ask_without_a_path(${sh_bin}) — ${sh_bin} 가 없다"; continue; }
  ( cd "$r" && unset spec_path && "$sh_bin" -c "$ASK" >/dev/null 2>&1 ) && no "test_ask_without_a_path(${sh_bin}): 종료 코드가 0 이다" || ok "test_ask_without_a_path(${sh_bin}): 실패로 끝난다"
  g -C "$r" symbolic-ref -q refs/remotes/origin/HEAD >/dev/null && no "test_ask_without_a_path(${sh_bin}): 지금 폴더의 origin/HEAD 를 바꿨다" || ok "test_ask_without_a_path(${sh_bin}): 지금 폴더의 레포를 건드리지 않는다"
done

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

# test_refuses_unread_branch — 브랜치를 읽는 git 이 실패하면 detached HEAD 라 하지 않는다(git 이 모르는 column.branch 값이면 `git branch` 만 실패한다)
r="$(mkrepo unreadbranch)"; g -C "$r" config column.branch bogus; printf '# A\nmore\n' > "$r/docs/specs/a-design.md"; h0="$(g -C "$r" rev-parse HEAD)"
g -C "$r" branch --show-current >/dev/null 2>&1 && no "전제(브랜치 읽기): 실패하지 않는다" || ok "전제(브랜치 읽기): 실패한다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 브랜치 확인 실패" "test_refuses_unread_branch: 마지막 줄이 읽지 못했다는 판결이다"
assert_contains "$out" "fatal:" "test_refuses_unread_branch: git 의 말을 보인다"
assert_not_contains "$out" "detached HEAD" "test_refuses_unread_branch: detached HEAD 라 하지 않는다(양성 짝: test_refuses_detached)"
assert_contains "$out" "직접 커밋하라: $r/docs/specs/a-design.md" "test_refuses_unread_branch: 손으로 커밋할 경로를 보인다"
assert_eq "$(g -C "$r" rev-parse HEAD)" "$h0" "test_refuses_unread_branch: HEAD 그대로"

# test_refuses_outside_git
mkdir -p "$T/plain"; printf '# A\n' > "$T/plain/a-design.md"
out="$(run "$T/plain/a-design.md" "$T/plain")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_refuses_outside_git: REFUSED" ;; *) no "test_refuses_outside_git: REFUSED 가 아니다 — $(last "$out")" ;; esac
assert_eq "$(last "$out")" "spec-commit: REFUSED git 저장소가 아니다" "test_refuses_outside_git: 저장소를 찾지 못한 폴더는 저장소가 아니라고 한다"

# test_refuses_rejected_repo — 깨지면: git 이 거부한 저장소의 사용자가 「git 저장소가 아니다」 라는 틀린 까닭을 받는다.
# 「소유」 는 git 의 시험용 변수로 남의 레포처럼 보게 한다. 그때 git 의 말은 여러 줄인데, 판결은 그래도 마지막 한 줄이다.
for kind in 판99 소유 깨진워크트리; do
  r="$(mkrepo "rej-$kind")"; owner=0; said=""
  case "$kind" in
    판99) g -C "$r" config core.repositoryformatversion 99; said="found 99" ;;
    소유) owner=1; said="safe.directory" ;;
    깨진워크트리) rm -rf "$r/.git"; printf 'gitdir: %s/없는폴더\n' "$T" > "$r/.git"; said="not a git repository: " ;;
  esac
  git_says="$(cd "$r" && LC_ALL=C GIT_TEST_ASSUME_DIFFERENT_OWNER="$owner" git rev-parse --show-toplevel 2>&1)" && no "전제(${kind}): git 이 거부하지 않는다" || assert_contains "$git_says" "$said" "전제(${kind}): git 이 거부하고 까닭을 댄다"
  [ "$kind" != 소유 ] || { [ "$(printf '%s\n' "$git_says" | wc -l | tr -d ' ')" -gt 1 ] && ok "전제(소유): git 의 말이 여러 줄이다" || no "전제(소유): git 의 말이 한 줄이다"; }
  out="$(GIT_TEST_ASSUME_DIFFERENT_OWNER="$owner" run "$r/docs/specs/a-design.md" "$T")"
  case "$(last "$out")" in "spec-commit: REFUSED 작업 트리를 확인하지 못했다"*"$said"*) ok "test_refuses_rejected_repo(${kind}): 마지막 줄이 확인하지 못했다는 것과 git 의 말이다" ;; *) no "test_refuses_rejected_repo(${kind}): 마지막 줄이 다르다 — $(last "$out")" ;; esac
  assert_not_contains "$out" "git 저장소가 아니다" "test_refuses_rejected_repo(${kind}): 저장소가 아니라고 하지 않는다"
  assert_contains "$out" "직접 커밋하라: $r/docs/specs/a-design.md" "test_refuses_rejected_repo(${kind}): 손으로 커밋할 경로를 보인다"
done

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

# ── 승인 줄 펜스(roadmap-approval) — 리더 없이 승인한 로드맵 에픽(#382) ──────────────────────────────
# 승인 줄을 설계문서 `## 지휘 기록` 에 적어, 커밋 펜스가 그 줄째 커밋하고 리더가 그 줄로 spec 승인을 센다.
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
DAY0="$(date +%F)"
# 자정을 넘겨 돌아도 붉어지지 않게 — 펜스가 적는 날짜는 이 파일이 시작한 날이거나 지금 날이다(qg 4차 #8)
days() { printf '%s\n' "$DAY0"; [ "$(date +%F)" = "$DAY0" ] || date +%F; }
assert_day() {   # assert_day <받은 값> <이름> — 받은 값이 days 의 날짜 하나와 같으면 통과
  if [ -n "$1" ] && days | grep -qxF -- "$1"; then ok "$2"; else no "$2 — 받은 값: 「$1」 · 기대: $(days | paste -sd ' ' -)"; fi; }
assert_day_in() {   # assert_day_in <글> <앞> <뒤> <이름> — 글에 「<앞><날짜><뒤>」 가 days 의 날짜 하나로 든다
  local d; for d in $(days); do case "$1" in *"$2$d$3"*) ok "$4"; return 0 ;; esac; done; no "$4 — 「$2<날짜>$3」 이 없다"; }

# test_approval_then_commit — 승인 줄을 적고, 커밋 펜스가 그 줄째 커밋하고, 리더가 읽는 함수가 오늘 날짜로 읽는다(AC1)
r="$(mkrepo appr)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_then_commit: WRITTEN"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: COMMITTED "?*) ok "test_approval_then_commit: 커밋 펜스가 COMMITTED" ;; *) no "test_approval_then_commit: COMMITTED 가 아니다 — $(last "$out")" ;; esac
assert_day "$(appr_date "$r" docs/specs/a-design.md)" "test_approval_then_commit: 커밋된 설계문서의 spec 승인 날짜가 오늘"
assert_day_in "$(g -C "$r" show HEAD:docs/specs/a-design.md)" "- spec 승인 · " " · 「승인 — 이어서 리더」" "test_approval_then_commit: 고른 선택지 원문이 승인 줄에 든다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_then_commit: 커밋 뒤 남은 변경이 없다"
assert_eq "$(g -C "$r" show HEAD:docs/specs/a-design.md | grep -c '^- spec 승인 · ')" "1" "test_approval_then_commit: 승인 줄은 하나다"
r="$(mkrepo appr2)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"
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
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_empty_choice: 리더가 다시 물을 수 있다고 알린다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_empty_choice: 설계문서가 바뀌지 않는다"
assert_contains "$(cat "$SR")" '- `approval_choice` — 승인 게이트에서 고른 선택지 원문(기타 칸이면 사용자가 적은 글. token · key · credential 로 보이는 값은 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다. 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾸고, 그 밖의 글자는 그대로 둔다). `single-roadmap.md` 를 따르는 일은 그 파일이 정한 고른 글을 넣는다. 그 밖에 기타 칸 글이 여러 줄이면 이 변수만은 멈추지 않고 값 줄을 빈 줄로 둔다 — 승인 줄 펜스가 승인 줄만 건너뛰고 커밋 · 리더 부르기는 그대로 잇는다' "spec-review: approval_choice 정의 줄 — 여러 줄 글은 비워 넘겨 흐름을 잇는다(#382 리뷰 4 · 5)"

# test_approval_dash_choice — 「-」 로 시작하는 기타 칸 글도 옵션으로 읽히지 않고 승인 줄에 든다(#382 리뷰 1)
r="$(mkrepo apprdash)"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "-승인" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_dash_choice: WRITTEN"
assert_day_in "$(cat "$r/docs/specs/a-design.md")" "- spec 승인 · " " · 「-승인」" "test_approval_dash_choice: 글자 그대로 승인 줄에 든다"

# test_approval_cwd_outside_repo — 작업 폴더가 레포 밖이어도 설계문서의 레포에 적는다(#382 리뷰 2)
r="$(mkrepo apprcwd)"; rmdoc "$r"; mkdir -p "$T/outside"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$T/outside")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_cwd_outside_repo: WRITTEN"
assert_day_in "$(cat "$r/docs/specs/a-design.md")" "- spec 승인 · " " · 「승인 — 이어서 리더」" "test_approval_cwd_outside_repo: 설계문서에 승인 줄이 든다"

# test_approval_on_default_branch — 기본 브랜치에서 깨끗한 문서를 승인하면 적지 않는다 — 커밋 펜스가 예전처럼 CLEAN(#382 리뷰 6)
r="$(mkrepo apprmain)"; g -C "$r" checkout -q main; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_on_default_branch: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 기본 브랜치" "test_approval_on_default_branch: SKIPPED 기본 브랜치"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_on_default_branch: 리더가 다시 물을 수 있다고 알린다"
assert_contains "$out" "아래 커밋 펜스도 기본 브랜치에서는 이 문서를 커밋하지 않는다" "test_approval_on_default_branch: 확인한 사실(커밋 펜스의 동작)을 말한다"
assert_not_contains "$out" "깨끗하던" "test_approval_on_default_branch: 확인하지 않은 문서 상태를 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_on_default_branch: 설계문서가 바뀌지 않는다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_approval_on_default_branch: 이어 도는 커밋 펜스가 CLEAN — 리더로 간다"

# test_approval_on_detached_head — detached HEAD 도 같다(#382 리뷰 6)
r="$(mkrepo apprdet)"; rmdoc "$r"; g -C "$r" checkout -q --detach
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED detached HEAD" "test_approval_on_detached_head: SKIPPED detached HEAD"
assert_contains "$out" "아래 커밋 펜스도 detached HEAD 에서는 이 문서를 커밋하지 않는다" "test_approval_on_detached_head: 확인한 사실을 말한다"
assert_not_contains "$out" "깨끗하던" "test_approval_on_detached_head: 문서 상태를 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_on_detached_head: 설계문서가 바뀌지 않는다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: CLEAN" "test_approval_on_detached_head: 이어 도는 커밋 펜스가 CLEAN"

# test_approval_default_branch_unknown — 기본 브랜치를 판정하지 못하면 사유(repo_defaults 의 글)를 보이고 건너뛴다(qg 리뷰 B1 · S3)
r="$(mkrepo apprnohead)"; rmdoc "$r"; g -C "$r" remote remove origin
printf 'review edit\n' >> "$r/docs/specs/a-design.md"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_default_branch_unknown: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 기본 브랜치 판정 실패" "test_approval_default_branch_unknown: SKIPPED 기본 브랜치 판정 실패"
assert_contains "$out" "origin 원격이 없다" "test_approval_default_branch_unknown: 판정하지 못한 사유를 버리지 않고 보인다"
assert_contains "$out" "커밋 여부는 아래 커밋 펜스의 판결로 본다" "test_approval_default_branch_unknown: 확인한 사실만 말한다(qg 4차 #6)"
assert_not_contains "$out" "같은 이유로" "test_approval_default_branch_unknown: 확인하지 않은 「같은 이유로」 를 말하지 않는다(양성 짝: 위 단언)"
assert_not_contains "$out" "깨끗하던" "test_approval_default_branch_unknown: 리뷰 수정이 남은 문서를 「깨끗하던」 이라 단정하지 않는다(양성 짝: 위 단언)"
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/specs/a-design.md")" "0" "test_approval_default_branch_unknown: 승인 줄을 적지 않았다"

# test_approval_default_branch_noise — 기본 브랜치 판별의 표준 출력에 다른 줄이 섞이면 브랜치 이름으로 쓰지 않고 건너뛴다(qg 4차 L1)
RPY="$(command -v python3)"; DNOISE="$T/dnoise"; mkdir -p "$DNOISE"
printf '#!/bin/sh\ncase "$*" in *repo_defaults.py*) echo "noise" ;; esac\nexec "%s" "$@"\n' "$RPY" > "$DNOISE/python3"; chmod +x "$DNOISE/python3"
r="$(mkrepo apprdefnoise)"; g -C "$r" checkout -q main; rmdoc "$r"
out="$(PATH="$DNOISE:$PATH" run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_default_branch_noise: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 기본 브랜치 판정 실패" "test_approval_default_branch_noise: 브랜치 이름 한 줄이 아니면 SKIPPED 기본 브랜치 판정 실패"
assert_contains "$out" "noise" "test_approval_default_branch_noise: 받은 글을 그대로 보인다"
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/specs/a-design.md")" "0" "test_approval_default_branch_noise: 기본 브랜치에서 승인 줄을 적지 않았다"

# test_approval_dir_swapped_before_write — 경로를 확인한 뒤 폴더가 링크로 바뀌면 적기 직전 다시 확인해 적지 않는다(qg 4차 L2)
r="$(mkrepo apprrace)"; rmdoc "$r"; RACE="$T/race"; mkdir -p "$RACE"
printf '#!/bin/sh\ncase "$*" in *team_intent*) mv "%s/docs/specs" "%s/docs/real" && ln -s real "%s/docs/specs" ;; esac\nexec "%s" "$@"\n' "$r" "$r" "$r" "$RPY" > "$RACE/python3"; chmod +x "$RACE/python3"
out="$(PATH="$RACE:$PATH" run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
if [ -L "$r/docs/specs" ]; then ok "양성: test_approval_dir_swapped_before_write 의 폴더 바꿔치기가 일어났다"; else no "test_approval_dir_swapped_before_write: 폴더가 링크로 바뀌지 않았다 — 아래 단언이 공허하다"; fi
assert_eq "$rc" "0" "test_approval_dir_swapped_before_write: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 작업 트리 밖" "test_approval_dir_swapped_before_write: 적기 직전 확인이 링크를 잡는다"
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/real/a-design.md")" "0" "test_approval_dir_swapped_before_write: 링크 너머 파일에 적지 않았다"

# test_approval_choice_unset — approval_choice 를 대입하지 않으면(경로 대입 줄 빠뜨림) 의도한 건너뜀이 아니라 FAILED(qg 4차 #3)
r="$(mkrepo apprunset)"; rmdoc "$r"
out="$( cd "$r" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "IFS= read -r spec_path <<'DEVBREW_PATH_EOF'
$r/docs/specs/a-design.md
DEVBREW_PATH_EOF
$ABODY" 2>&1 )"; rc=$?
assert_eq "$rc" "0" "test_approval_choice_unset: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: FAILED 입력 없음" "test_approval_choice_unset: FAILED 입력 없음"
assert_contains "$out" "approval_choice 를 대입하지 않았다" "test_approval_choice_unset: 대입을 빠뜨렸다고 말한다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_choice_unset: 설계문서가 바뀌지 않는다"

# test_approval_path_check_crash — 경로 판정 스크립트가 무너지면(rc 1) 「작업 트리 밖」 이라 하지 않는다(qg 4차 #4)
PCRASH="$T/pcrash"; mkdir -p "$PCRASH"
printf '#!/bin/sh\ncase "$*" in *state_path.py*) echo "boom" >&2; exit 1 ;; esac\nexec "%s" "$@"\n' "$RPY" > "$PCRASH/python3"; chmod +x "$PCRASH/python3"
r="$(mkrepo apprpcrash)"; rmdoc "$r"
out="$(PATH="$PCRASH:$PATH" run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_path_check_crash: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 경로 판정 실패 rc 1" "test_approval_path_check_crash: SKIPPED 경로 판정 실패 rc 1"
assert_contains "$out" "boom" "test_approval_path_check_crash: 사유를 버리지 않고 보인다"
assert_not_contains "$out" "작업 트리 밖이거나" "test_approval_path_check_crash: 확인하지 않은 「작업 트리 밖」 을 말하지 않는다(양성 짝: test_approval_symlink_dir)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_path_check_crash: 설계문서가 바뀌지 않는다"

# test_approval_branch_read_fails — 현재 브랜치를 읽는 git 이 실패하면 detached HEAD 라 하지 않고 사유를 보이며 건너뛴다(qg 3차 C)
RGIT="$(command -v git)"; FG="$T/fakegit"; mkdir -p "$FG"
printf '#!/bin/sh\ncase "$*" in *"branch --show-current"*) echo "fatal: branch boom" >&2; exit 128 ;; esac\nexec "%s" "$@"\n' "$RGIT" > "$FG/git"; chmod +x "$FG/git"
r="$(mkrepo apprbranchfail)"; rmdoc "$r"
out="$(PATH="$FG:$PATH" run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_branch_read_fails: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 브랜치 확인 실패" "test_approval_branch_read_fails: SKIPPED 브랜치 확인 실패"
assert_contains "$out" "fatal: branch boom" "test_approval_branch_read_fails: git 의 사유를 버리지 않고 보인다"
assert_not_contains "$out" "detached HEAD" "test_approval_branch_read_fails: 확인하지 않은 detached HEAD 를 말하지 않는다(양성 짝: test_approval_on_detached_head)"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_branch_read_fails: 설계문서가 바뀌지 않는다"

# test_approval_outside_git — git 저장소 밖 설계문서면 건너뛴다(qg 3차 제안)
mkdir -p "$T/plain2"; printf '# A\n' > "$T/plain2/a-design.md"
out="$(run_approval "$T/plain2/a-design.md" "승인 — 이어서 리더" "$T/plain2")"; rc=$?
assert_eq "$rc" "0" "test_approval_outside_git: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED git 저장소 확인 실패" "test_approval_outside_git: SKIPPED git 저장소 확인 실패(qg 4차 #4)"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_outside_git: 리더가 다시 물을 수 있다고 알린다"
assert_eq "$(cat "$T/plain2/a-design.md")" "# A" "test_approval_outside_git: 문서가 바뀌지 않는다"

# test_approval_symlink — 설계문서가 심볼릭 링크면 적지 않는다 — 링크를 보통 파일로 바꾸지 않고, 커밋 펜스는 그대로 거절한다(qg 리뷰 B2 · 3차 A)
r="$(mkrepo apprlink)"; rmdoc "$r"; cp "$r/docs/specs/a-design.md" "$r/docs/real.md"; g -C "$r" add -A; g -C "$r" commit -q -m real
rm "$r/docs/specs/a-design.md"; ln -s ../real.md "$r/docs/specs/a-design.md"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_symlink: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 작업 트리 밖" "test_approval_symlink: SKIPPED 작업 트리 밖(커밋 펜스와 같은 판정)"
if [ -L "$r/docs/specs/a-design.md" ]; then ok "test_approval_symlink: 링크가 링크로 남았다"; else no "test_approval_symlink: 링크가 보통 파일로 바뀌었다"; fi
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/real.md")" "0" "test_approval_symlink: 링크 대상에도 적지 않았다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
case "$(last "$out")" in "spec-commit: REFUSED "?*) ok "test_approval_symlink: 커밋 펜스가 링크를 거절한다(동작을 맞춘 짝)" ;; *) no "test_approval_symlink: 커밋 펜스가 거절하지 않았다 — $(last "$out")" ;; esac

# test_approval_symlink_dir — 설계문서가 든 폴더가 링크여도 적지 않는다 — 링크 너머 파일이 그대로고 커밋 펜스는 거절한다(qg 3차 A)
r="$(mkrepo apprdirlink)"; rmdoc "$r"; g -C "$r" mv docs/specs docs/real; g -C "$r" commit -q -m real; ln -s real "$r/docs/specs"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_symlink_dir: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: SKIPPED 작업 트리 밖" "test_approval_symlink_dir: SKIPPED 작업 트리 밖"
assert_contains "$out" "링크를 거친다" "test_approval_symlink_dir: 판정 사유(state_path 의 글)를 보인다"
assert_eq "$(grep -c '^- spec 승인 · ' "$r/docs/real/a-design.md")" "0" "test_approval_symlink_dir: 링크 너머 파일에 적지 않았다"
assert_eq "$(g -C "$r" status --porcelain -- docs/real)" "" "test_approval_symlink_dir: 링크 너머 파일이 바뀌지 않았다"
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_eq "$(last "$out")" "spec-commit: REFUSED 작업 트리 밖" "test_approval_symlink_dir: 커밋 펜스도 같은 이유로 거절한다(짝)"

# test_repo_reached_through_link — 작업 저장소로 가는 링크 안에서 일해도 커밋한다. 링크가 저장소 밖(위쪽)에 있으면 문서는
# 링크를 거치지 않는다. 거절하는 짝: test_approval_symlink · test_approval_symlink_dir(저장소 안의 링크).
r="$(mkrepo vialink)"; ln -s "$r" "$T/link-to-repo"; printf 'fixed\n' >> "$r/docs/specs/a-design.md"; printf 'y\n' >> "$r/other.txt"
out="$(run "$T/link-to-repo/docs/specs/a-design.md" "$T/link-to-repo")"
assert_eq "$(last "$out")" "spec-commit: COMMITTED $(g -C "$r" rev-parse --short HEAD)" "test_repo_reached_through_link: 커밋한다"
assert_eq "$(g -C "$r" log --format=%s main..HEAD | grep -c '')" "1" "test_repo_reached_through_link: 새 커밋이 하나"
assert_eq "$(g -C "$r" show --name-only --format= HEAD)" "docs/specs/a-design.md" "test_repo_reached_through_link: 설계문서 하나만 커밋했다"

# test_approval_unreadable_after_write — 적은 줄을 리더가 읽는 함수로 다시 읽어, 날짜가 안 읽히면 WRITTEN 이 아니다(#382 리뷰 7)
# 이 픽스처는 중첩 코드 블록 판별의 결함(#468)으로 승인 줄이 안 읽히게 만든다 — #468 을 고치면 이 테스트가 붉어진다.
# 그때는 다시 읽기 갈래를 다른 방법으로 일으키도록 이 픽스처를 바꾼다.
r="$(mkrepo apprfence)"; rmdoc "$r" "$(printf '\n````md\n```bash\necho hi\n````\n')"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_unreadable_after_write: 펜스 rc 0 — 흐름을 막지 않는다"
assert_eq "$(last "$out")" "approval-line: FAILED 읽히지 않음" "test_approval_unreadable_after_write: FAILED 읽히지 않음"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_unreadable_after_write: 리더가 다시 물을 수 있다고 알린다"

# test_approval_record_fails — 깨진 지휘 기록(머리 둘)이면 FAILED 로 알리고 펜스는 rc 0, 커밋 펜스는 평소대로(AC4)
r="$(mkrepo apprbad)"; rmdoc "$r" "$(printf '\n## 지휘 기록\n\n- a\n\n## 지휘 기록\n\n- b\n')"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_record_fails: 펜스 rc 0 — 흐름을 막지 않는다"
assert_eq "$(last "$out")" "approval-line: FAILED rc 3" "test_approval_record_fails: FAILED rc 3"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_record_fails: 리더가 다시 물을 수 있다고 알린다"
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
out="$(run_approval "$r/$J/jobs/E1/draft/design.md" "승인 — 이어서 리더" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED team" "test_approval_team_skips: SKIPPED team"
assert_contains "$out" "layout: team 로드맵의 과제 폴더 안이다" "test_approval_team_skips: 리더와 같은 판별로 확인한 사실을 말한다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_team_skips: INTENT.md · 설계문서가 바뀌지 않는다"

# test_approval_stderr_noise — 파이썬이 진단 글을 표준 오류에 내도 team 판별 · 다시 읽기 판정이 바뀌지 않는다(qg 리뷰 B3)
# 잡음은 PATH 앞의 가짜 python3 가 넣는다 — 펜스의 python 은 -I 라 PYTHONPATH(sitecustomize)로는 닿지 않는다(qg 3차 B).
RPY="$(command -v python3)"; NOISE="$T/noise"; mkdir -p "$NOISE"
printf '#!/bin/sh\necho "warning: noise" >&2\nexec "%s" "$@"\n' "$RPY" > "$NOISE/python3"; chmod +x "$NOISE/python3"
out="$(PATH="$NOISE:$PATH" run_approval "$r/$J/jobs/E1/draft/design.md" "승인 — 이어서 리더" "$r")"
assert_eq "$(last "$out")" "approval-line: SKIPPED team" "test_approval_stderr_noise: 진단 글이 섞여도 team 으로 판별한다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_stderr_noise: INTENT.md 에 쓰지 않았다"
r2="$(mkrepo apprnoise)"; rmdoc "$r2"
assert_contains "$out" "warning: noise" "test_approval_stderr_noise: 양성 — 가짜 python3 의 잡음이 실제로 났다"
out="$(PATH="$NOISE:$PATH" run_approval "$r2/docs/specs/a-design.md" "승인 — 이어서 리더" "$r2")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_stderr_noise: 진단 글이 섞여도 다시 읽은 날짜로 WRITTEN"

# test_approval_stdout_noise — team 판별의 표준 출력에 다른 글이 섞이면 classic 으로 읽지 않고 FAILED — team 과제에 쓰지 않는다(qg 3차 D)
SNOISE="$T/snoise"; mkdir -p "$SNOISE"
printf '#!/bin/sh\ncase "$*" in *team_intent*) echo "noise" ;; esac\nexec "%s" "$@"\n' "$RPY" > "$SNOISE/python3"; chmod +x "$SNOISE/python3"
out="$(PATH="$SNOISE:$PATH" run_approval "$r/$J/jobs/E1/draft/design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_stdout_noise: 펜스 rc 0"
case "$(last "$out")" in "approval-line: FAILED "?*) ok "test_approval_stdout_noise: FAILED" ;; *) no "test_approval_stdout_noise: FAILED 가 아니다 — $(last "$out")" ;; esac
assert_contains "$out" "noise" "test_approval_stdout_noise: 읽지 못한 판별 결과를 그대로 보인다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_stdout_noise: INTENT.md · 설계문서가 바뀌지 않는다"

# test_approval_cwd_module_shadow — 작업 폴더의 표준 라이브러리 이름 파일(argparse.py · hashlib.py)을 펜스의 python 이 불러오지 않는다(qg 3차 B)
SH="$T/shadow"; mkdir -p "$SH"
for m in argparse hashlib; do printf 'open("%s/shadowed-%s", "w").write("x")\nraise ImportError("shadow")\n' "$T" "$m" > "$SH/$m.py"; done
r2="$(mkrepo apprshadow)"; rmdoc "$r2"
out="$(run_approval "$r2/docs/specs/a-design.md" "승인 — 이어서 리더" "$SH")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_cwd_module_shadow: WRITTEN"
assert_eq "$(ls "$T" | grep -c '^shadowed-')" "0" "test_approval_cwd_module_shadow: 작업 폴더의 파일을 불러오지 않았다"

# test_approval_intent_beside_classic — team 로드맵이 아니면 옆에 INTENT.md 가 있어도 짐작으로 건너뛰지 않는다(양성 짝: 위 단언)
r="$(mkrepo apprbeside)"; printf '# intent\n' > "$r/docs/specs/INTENT.md"; rmdoc "$r"
out="$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")"
assert_eq "$(last "$out")" "approval-line: WRITTEN" "test_approval_intent_beside_classic: WRITTEN"

# test_approval_pairs_with_commit_fence — 두 펜스의 「커밋할 수 있나」 가 맞물린다(#382 리뷰 6 · 짝 테스트):
# 승인 줄 펜스가 브랜치 때문에 건너뛰는 자리 ⇔ 커밋 펜스가 바뀐 문서를 거절하는 자리. 한쪽 검사만 바뀌면 여기서 깨진다.
pair_case() {   # pair_case <이름> <준비: main | detached | nohead | dirlink | feat>
  local ra rc_ va vc a c
  ra="$(mkrepo "pa-$1")"; rc_="$(mkrepo "pc-$1")"
  for x in "$ra" "$rc_"; do
    case "$2" in
      main) g -C "$x" checkout -q main; rmdoc "$x" ;;
      detached) rmdoc "$x"; g -C "$x" checkout -q --detach ;;
      nohead) rmdoc "$x"; g -C "$x" remote remove origin ;;
      dirlink) rmdoc "$x"; g -C "$x" mv docs/specs docs/real; g -C "$x" commit -q -m real; ln -s real "$x/docs/specs" ;;
      feat) rmdoc "$x" ;;
    esac
  done
  va="$(last "$(run_approval "$ra/docs/specs/a-design.md" "승인 — 이어서 리더" "$ra")")"
  printf 'more\n' >> "$rc_/docs/specs/a-design.md"
  vc="$(last "$(run "$rc_/docs/specs/a-design.md" "$rc_")")"
  case "$va" in "approval-line: SKIPPED 기본 브랜치"*|"approval-line: SKIPPED detached HEAD"|"approval-line: SKIPPED 작업 트리 밖") a=skip ;; "approval-line: WRITTEN") a=write ;; *) a="?($va)" ;; esac
  case "$vc" in "spec-commit: REFUSED "*) c=refuse ;; "spec-commit: COMMITTED "*) c=commit ;; *) c="?($vc)" ;; esac
  if { [ "$a" = skip ] && [ "$c" = refuse ]; } || { [ "$a" = write ] && [ "$c" = commit ]; }; then
    ok "test_approval_pairs_with_commit_fence[$1]: 승인 줄 ${a} ⇔ 커밋 ${c}"
  else
    no "test_approval_pairs_with_commit_fence[$1]: 어긋남 — 승인 줄 「${va}」 · 커밋 「${vc}」"
  fi
}
pair_case main main; pair_case detached detached; pair_case nohead nohead; pair_case dirlink dirlink; pair_case feat feat

# test_approval_team_detect_fails — team 과제 폴더 꼴인데 로드맵 파일이 없으면 판별 실패(FAILED rc 3)로 알리고 흐름을 잇는다(qg 3차 제안)
r="$(mkrepo apprteamfail)"; J2=docs/superpowers/roadmaps/tz; mkdir -p "$r/$J2/jobs/E1/draft"
printf -- '---\nroadmap: %s/roadmap.md\n---\n\n# A\n' "$J2" > "$r/$J2/jobs/E1/draft/design.md"; g -C "$r" add -A; g -C "$r" commit -q -m nofile
out="$(run_approval "$r/$J2/jobs/E1/draft/design.md" "승인 — 이어서 리더" "$r")"; rc=$?
assert_eq "$rc" "0" "test_approval_team_detect_fails: 펜스 rc 0"
assert_eq "$(last "$out")" "approval-line: FAILED rc 3" "test_approval_team_detect_fails: FAILED rc 3"
assert_contains "$out" "team 형식인지 판별하지 못했다" "test_approval_team_detect_fails: 판별하지 못했다고 말한다"
assert_contains "$out" "spec 승인을 다시 물을 수 있다" "test_approval_team_detect_fails: 리더가 다시 물을 수 있다고 알린다"
assert_eq "$(g -C "$r" status --porcelain)" "" "test_approval_team_detect_fails: 설계문서가 바뀌지 않는다"

# test_approval_twice — 같은 문서에 두 번 돌아도 둘 다 WRITTEN 이고 리더는 오늘 날짜로 읽는다 — 줄 수는 요구가 아니라 하한만 본다(qg 3차 제안 · 4차 #10)
r="$(mkrepo apprtwice)"; rmdoc "$r"
v1="$(last "$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")")"
v2="$(last "$(run_approval "$r/docs/specs/a-design.md" "승인 — 이어서 리더" "$r")")"
assert_eq "$v1 / $v2" "approval-line: WRITTEN / approval-line: WRITTEN" "test_approval_twice: 두 번 다 WRITTEN"
n_appr="$(grep -c '^- spec 승인 · ' "$r/docs/specs/a-design.md")"
if [ "$n_appr" -ge 1 ]; then ok "test_approval_twice: 승인 줄이 하나 이상이다($n_appr)"; else no "test_approval_twice: 승인 줄이 없다"; fi
out="$(run "$r/docs/specs/a-design.md" "$r")"
assert_day "$(appr_date "$r" docs/specs/a-design.md)" "test_approval_twice: 커밋된 문서의 spec 승인 날짜는 오늘 하나로 읽힌다"

# test_approval_roadmap_status — 리더 현황(roadmap_status)이 그 에픽을 「spec 승인됨(오늘) · 계획 없음」 으로 센다(AC1 끝에서 끝 · qg 3차 제안)
FX="$SD/tests/fixtures/conductor-e2e"; RW="$T/rsw"
g init -q --bare -b trunk "$T/rso.git"; g clone -q "$T/rso.git" "$RW" 2>/dev/null; g -C "$RW" checkout -q -B trunk
mkdir -p "$RW/plan/rm" "$RW/plan/br" "$RW/plan/specs"
cp "$FX/roadmap.md" "$FX/E1.md" "$FX/E2.md" "$RW/plan/rm/"; cp "$FX/b.md" "$FX/b.audit.md" "$RW/plan/br/"
g -C "$RW" add -A; g -C "$RW" commit -q -m base; g -C "$RW" push -q origin trunk 2>/dev/null; g -C "$RW" remote set-head origin --auto >/dev/null
g -C "$RW" checkout -q -b work/e1
printf -- '---\nsource_interview: plan/rm/E1.md\nroadmap: plan/rm/roadmap.md\n---\n\n# E1 설계\n' > "$RW/plan/specs/e1-design.md"
g -C "$RW" add -A; g -C "$RW" commit -q -m spec
rs_reason() { (cd "$RW" && python3 "$SD/scripts/roadmap_status.py" --json plan/rm/roadmap.md) | python3 -I -c 'import json,sys; r=json.load(sys.stdin); print(next(b["reason"] for b in r["blocks"] if b["id"]=="E1"))'; }
assert_eq "$(rs_reason)" "spec 있음" "test_approval_roadmap_status: 양성 — 승인 전에는 「spec 있음」"
assert_eq "$(last "$(run_approval "$RW/plan/specs/e1-design.md" "승인 — 이어서 리더" "$RW")")" "approval-line: WRITTEN" "test_approval_roadmap_status: WRITTEN"
case "$(last "$(run "$RW/plan/specs/e1-design.md" "$RW")")" in "spec-commit: COMMITTED "?*) ok "test_approval_roadmap_status: 커밋 펜스가 COMMITTED" ;; *) no "test_approval_roadmap_status: COMMITTED 가 아니다" ;; esac
assert_day "$(rs_reason | sed -n 's/^spec 승인됨(\(.*\)) · 계획 없음$/\1/p')" "test_approval_roadmap_status: 리더 현황이 spec 승인됨(오늘) · 계획 없음"

# test_approval_empty_spec_path
out="$(run_approval "" "승인 — 이어서 리더" "$T")"
assert_eq "$(last "$out")" "approval-line: SKIPPED 입력 없음" "test_approval_empty_spec_path: SKIPPED 입력 없음"

finish

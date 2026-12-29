#!/usr/bin/env bash
# test_publish_comment_sink.sh — 게시 sink `scripts/publish-comment.sh` 의 행동(spec §5 · P1~P7 · AC12~AC14).
#
# gh 는 PATH 앞에 둔 스텁이다. 스텁은 모든 호출을 GH_LOG 에 한 줄씩 남기고, 동작은 환경 변수로 정한다.
# 「네트워크 호출 0」은 「gh 호출 0」으로 잰다 — sink 가 쓰는 다른 명령(git · python3)은 로컬이다.
# (qg v10 ③ plan 이 쓴 테스트 코드다 — 리뷰는 이 파일도 검사 대상으로 본다.)
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
ROOT="$(cd -- "$SCRIPT_DIR/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
SINK="$PLUGIN_ROOT/scripts/publish-comment.sh"
unset DEVBREW_QUALITY_GATES_DISABLE_PUBLISH DEVBREW_QUALITY_GATES_DISABLE

T="$(mktemp -d "${TMPDIR:-/tmp}/qg-sink-test.XXXXXX")" || { echo "mktemp 실패"; exit 1; }
trap 'rm -rf "$T"' EXIT

# ── gh 스텁 ────────────────────────────────────────────────────────────────
mkdir -p "$T/bin"
cat > "$T/bin/gh" <<'EOF'
#!/usr/bin/env bash
printf '%s\n' "$*" >> "$GH_LOG"
case "$1 ${2:-}" in
  "auth status")
    # GH_OTHER_ACCOUNT_BROKEN=1 — 활성 계정 밖(다른 호스트·두 번째 계정)이 깨졌다. `--active` 없이 물으면 gh 는 1 을 낸다.
    if [ "${GH_OTHER_ACCOUNT_BROKEN:-0}" = 1 ] && [ "${3:-}" != "--active" ]; then exit 1; fi
    # GH_OTHER_HOST_BROKEN=1 — 다른 호스트(GHE 등)의 활성 계정이 깨졌다. `--hostname` 없이 물으면 gh 는 1 을 낸다.
    if [ "${GH_OTHER_HOST_BROKEN:-0}" = 1 ] && [ "${4:-}" != "--hostname" ]; then echo 'X Failed to log in to ghe.other.example' >&2; exit 1; fi
    [ "${GH_AUTH_RC:-0}" = 0 ] || echo 'X Failed to log in to github.com account octo (stub-auth-detail)' >&2
    exit "${GH_AUTH_RC:-0}" ;;
  "pr view")
    case "${GH_PR:-none}" in
      none) echo 'no pull requests found for branch "feat"' >&2; exit 1 ;;
      error) echo 'HTTP 502: Bad Gateway' >&2; exit 1 ;;
      norepo) echo "GraphQL: Could not resolve to a Repository with the name 'o/r'. (repository)" >&2; exit 1 ;;
      # `@HEAD@` 은 sink 가 도는 리포의 지금 HEAD 로 바꾼다 — PR head 가 checkout 과 같은 정상 경우.
      *) pr_line="$(printf '%b' "$GH_PR")"; h="$(git rev-parse HEAD 2>/dev/null)"
         printf '%s\n' "${pr_line//@HEAD@/$h}"; exit 0 ;;
    esac ;;
  "pr comment")
    while [ $# -gt 0 ]; do
      if [ "$1" = "--body-file" ]; then cp "$2" "$GH_BODY_COPY"; fi
      shift
    done
    [ "${GH_COMMENT_RC:-0}" = 0 ] || { echo 'HTTP 403' >&2; exit "$GH_COMMENT_RC"; }
    echo 'https://github.com/o/r/pull/7#issuecomment-1'; exit 0 ;;
  "api --hostname")
    # 확인 갈래의 읽기 둘. GH_LOGIN(기본 me) · GH_USER_RC — `user --jq .login`.
    # GH_COMMENTS — `login<TAB>본문` 줄의 파일(본문은 printf %b 꼴: \n · \r · \\). 가짜가 본문을 base64 로 바꿔
    # `login<TAB>base64` 로 낸다(sink 가 넘긴 --jq 의 결과 꼴). GH_COMMENTS_RAW — 그 파일을 그대로 낸다(깨진 줄 흉내).
    # 댓글 목록은 주소의 per_page(없으면 GitHub 기본값 30)줄씩 쪽으로 나눈다 — --paginate 가 없으면 첫 쪽만 낸다.
    # 낸 쪽 수는 GH_PAGES 에 적는다.
    # GH_COMMENTS_RC — 목록 호출이 그 rc 로 실패. GH_COMMENTS_PAGE_FAIL=1 — 첫 쪽(첫 줄)을 낸 뒤 둘째 쪽에서 rc 1.
    case " $* " in
      *" user --jq .login "*)
        [ "${GH_USER_RC:-0}" = 0 ] || { echo 'HTTP 401: Bad credentials' >&2; exit "$GH_USER_RC"; }
        printf '%s\n' "${GH_LOGIN-me}"; exit 0 ;;
      *" repos/"*"/issues/"*"/comments --jq "*|*" repos/"*"/issues/"*"/comments?"*" --jq "*)
        [ "${GH_COMMENTS_RC:-0}" = 0 ] || { echo 'HTTP 502: Bad Gateway' >&2; exit "$GH_COMMENTS_RC"; }
        if [ -n "${GH_COMMENTS_RAW:-}" ]; then cat "$GH_COMMENTS_RAW"; exit 0; fi
        n=0; tab="$(printf '\t')"; per=30; all=0
        case " $* " in *" --paginate "*) all=1 ;; esac
        case "$*" in *"per_page="*) per="$*"; per="${per#*per_page=}"; per="${per%%[!0-9]*}" ;; esac
        [ "$per" -le 100 ] || per=100   # GitHub 의 한 쪽 상한
        if [ -n "${GH_COMMENTS:-}" ]; then
          while IFS= read -r line || [ -n "$line" ]; do
            n=$((n + 1))
            if [ "${GH_COMMENTS_PAGE_FAIL:-0}" = 1 ] && [ "$n" -gt 1 ]; then break; fi
            if [ "$all" = 0 ] && [ "$n" -gt "$per" ]; then n="$per"; break; fi
            printf '%s\t%s\n' "${line%%"$tab"*}" "$(printf '%b' "${line#*"$tab"}" | base64 | tr -d '\n')"
          done < "$GH_COMMENTS"
        fi
        pages=$(((n + per - 1) / per)); [ "$pages" -gt 0 ] || pages=1
        echo "$pages" > "$GH_PAGES"
        [ "${GH_COMMENTS_PAGE_FAIL:-0}" = 1 ] && { echo 'HTTP 502: Bad Gateway (page 2)' >&2; exit 1; }
        exit 0 ;;
    esac
    echo "gh stub: 모르는 api 호출: $*" >&2; exit 1 ;;
esac
exit 0
EOF
chmod +x "$T/bin/gh"
# ssh 스텁: SSH 꼴 origin 의 호스트를 그대로 푼다(gh-repo.sh 가 `ssh -G` 로 별칭을 푼다 — 사용자의 ~/.ssh/config 와 무관하게).
cat > "$T/bin/ssh" <<'EOF'
#!/bin/sh
for a in "$@"; do h="$a"; done
printf 'hostname %s\n' "$h"
EOF
chmod +x "$T/bin/ssh"
export GH_LOG="$T/gh.log" GH_BODY_COPY="$T/body.sent" GH_PAGES="$T/pages"

# gh 가 없는 PATH — sink 가 gh 를 찾을 때까지 쓰는 도구만 링크로 둔다(리눅스는 gh 가 /usr/bin 에 있다).
NOGH_PATH="$T/nogh"; mkdir -p "$NOGH_PATH"
for c in bash git python3 cat dirname mktemp rm; do ln -s "$(command -v "$c")" "$NOGH_PATH/$c"; done

OPEN_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t@HEAD@\tfalse'
# 확인 갈래의 gh 호출 두 줄(가짜 gh 기록 꼴 — 인자를 빈칸 하나로 잇는다).
API_USER='api --hostname github.com user --jq .login'
API_LIST='api --hostname github.com --paginate repos/o/r/issues/7/comments?per_page=100 --jq .[] | [.user.login, (.body|@base64)] | @tsv'
POSTED='posted: https://github.com/o/r/pull/7#issuecomment-1'
notice() { printf '> [quality-gates] 이미 단 댓글을 확인하지 못했다(%s) — 게시한다(같은 판정이 두 번 달릴 수 있다).' "$1"; }

# ── 픽스처 리포: main 위에 feat 브랜치 커밋 하나 ─────────────────────────────
REPO="$T/repo"
git init -q -b main "$REPO"
git -C "$REPO" remote add origin https://github.com/o/r
g() { git -C "$REPO" -c core.hooksPath=/dev/null -c user.name=t -c user.email=t@t "$@"; }
echo base > "$REPO/a.txt"; g add a.txt; g commit -q -m base
g checkout -q -b feat
echo change > "$REPO/b.txt"; g add b.txt; g commit -q -m 'feat: change'

BODY="$T/body.md"
printf '## 이 변경을 한 줄로\n무엇이 바뀌나.\n\n---\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · abc1234\n' > "$BODY"

# run_sink <PATH> [sink args…] — 결과는 RC · OUT · LAST · GHCALLS 에 둔다. 매번 로그를 비운다.
run_sink() {
  local p="$1"; shift
  : > "$GH_LOG"; rm -f "$GH_BODY_COPY" "$GH_PAGES"
  OUT="$(cd "${SINK_CWD:-$REPO}" && PATH="$p" bash "$SINK" "$@" 2>"$T/err" </dev/null)"; RC=$?
  LAST="$(printf '%s\n' "$OUT" | tail -n 1)"
  GHCALLS="$(cat "$GH_LOG")"
}
WITH_GH="$T/bin:$PATH"

# P6 — 결과 줄은 stdout 마지막 줄 하나뿐이다.
p6_single_result_line() {   # <case 이름>
  local n
  n="$(printf '%s\n' "$OUT" | grep -cE '^(posted|skipped|failed): ')"
  assert_eq "$n" "1" "P6 $1: 결과 줄이 정확히 하나"
  assert_eq "$(printf '%s\n' "$OUT" | wc -l | tr -d ' ')" "1" "P6 $1: stdout 이 통틀어 한 줄"
}
no_comment_call() {  # <case 이름>
  if printf '%s\n' "$GHCALLS" | grep -q '^pr comment'; then no "$1: gh pr comment 가 불렸다"; else ok "$1: gh pr comment 호출 0"; fi
}

# ── AC12 — 정상 실행은 새 코멘트 정확히 하나 ─────────────────────────────────
case_AC12_posts_one_new_comment() {
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC" "0" "AC12: rc 0"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "AC12: 마지막 줄 posted: <url>"
  p6_single_result_line AC12
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep -c '^pr comment')" "1" "AC12: gh pr comment 정확히 한 번"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep -cE -- '--edit-last|^pr edit')" "0" "AC12: 기존 코멘트 수정 경로(--edit-last · pr edit) 0"
  # api 호출은 확인 갈래의 읽기 둘뿐이다(R7 §2) — 쓰기 꼴(-X · --method · -f · -F · --field · --raw-field · --input)이 없다.
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep '^api')" "$API_USER
$API_LIST" "AC12: api 호출은 확인 갈래의 읽기 둘(계정 · 댓글 목록) 그대로"
  if cmp -s "$BODY" "$GH_BODY_COPY"; then ok "P4: gh 가 받은 본문이 파일 바이트 그대로"; else no "P4: gh 가 받은 본문이 다르다"; fi
  printf '%s\n' "$GHCALLS" | grep -q '^pr comment 7 --body-file ' \
    && ok "P4: 본문은 --body-file 로만 넘긴다" || no "P4: --body-file 이 아닌 경로로 넘겼다 ($GHCALLS)"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep '^pr comment')" "pr comment 7 --body-file $BODY -R github.com/o/r" \
    "AC16: pr comment 는 -R origin(github.com/o/r)을 밝힌다"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep '^pr view')" \
    "pr view feat -R github.com/o/r --json number,state,url,baseRefName,headRefOid,isCrossRepository --jq [.number,.state,.url,.baseRefName,.headRefOid,.isCrossRepository]|@tsv" \
    "AC16: pr view 는 지금 브랜치(feat)와 -R origin 을 밝힌다"
  # upstream 원격이 있는 fork 에서도 origin 이다.
  g remote add upstream https://github.com/up/r
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "fork: upstream 이 있어도 게시"
  assert_not_contains "$GHCALLS" "up/r" "fork: upstream 레포를 넘기지 않는다"
  assert_contains "$GHCALLS" "pr comment 7 --body-file $BODY -R github.com/o/r" "fork: 코멘트는 origin 의 PR 에"
  g remote remove upstream
}

# ── 브랜치 이름으로 찾은 PR 이 이 checkout 의 PR 이 아니면 달지 않는다(같은 이름의 fork PR · 옛 PR) ──
case_pr_mismatch_not_posted() {
  local head; head="$(git -C "$REPO" rev-parse HEAD)"
  GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t@HEAD@\ttrue' run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "0:skipped: pr-mismatch" "fork PR(isCrossRepository true): skipped: pr-mismatch"
  no_comment_call "fork PR"; p6_single_result_line fork-pr
  grep -qF '다른 레포(fork)에서 온 PR' "$T/err" && ok "fork PR: stderr 가 이유를 밝힌다" || no "fork PR: stderr 에 이유가 없다 — $(head -n 3 "$T/err")"
  GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t0123456789abcdef0123456789abcdef01234567\tfalse' run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "0:skipped: pr-mismatch" "head 가 다른 PR(옛 PR · 푸시 안 함): skipped: pr-mismatch"
  no_comment_call "head 다름"
  grep -qF "지금 HEAD(${head:0:12})" "$T/err" && ok "head 다름: stderr 가 두 sha 를 밝힌다" || no "head 다름: stderr 에 HEAD 가 없다 — $(head -n 3 "$T/err")"
  GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t\tfalse' run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: pr-mismatch" "head 칸이 비면 달지 않는다(fail-closed)"
  no_comment_call "head 칸 빔"
  GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t@HEAD@' run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: pr-mismatch" "isCrossRepository 칸이 없으면 달지 않는다(fail-closed)"
  # 양성 짝: 같은 레포 · head 가 지금 HEAD 면 단다.
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "같은 레포 · head = HEAD 면 게시(양성 짝)"
}

# ── AC13 — 건너뛰는 여섯 경우 ────────────────────────────────────────────────
case_AC13_no_pr() {
  GH_PR=none run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: no-pr" "AC13 no-pr: 마지막 줄"; assert_eq "$RC" "0" "AC13 no-pr: rc 0"
  p6_single_result_line no-pr; no_comment_call "AC13 no-pr"
}
case_AC13_pr_closed() {
  local st
  for st in MERGED CLOSED; do
    GH_PR="7\t${st}\thttps://github.com/o/r/pull/7\tmain\t@HEAD@\tfalse" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$LAST" "skipped: pr-closed" "AC13 pr-closed(${st}): 마지막 줄"
    p6_single_result_line "pr-closed(${st})"; no_comment_call "AC13 pr-closed(${st})"
  done
}
case_AC13_kill_switch_AC14_zero_network() {
  DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: kill-switch" "AC13 kill-switch: 마지막 줄"
  assert_eq "$GHCALLS" "" "AC14: DISABLE_PUBLISH=1 이면 gh 호출이 0"
  # 은퇴한 통째 끄기는 더 듣지 않는다 — 켜도 sink 가 게시한다(짝: 위 DISABLE_PUBLISH=1 은 gh 호출 0).
  DEVBREW_QUALITY_GATES_DISABLE=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "은퇴한 전역 DISABLE=1 은 sink 를 끄지 않는다"
  # 전체 토큰 일치(E5) — 「1」 밖의 값은 스위치가 아니다.
  DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=10 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "E5: DISABLE_PUBLISH=10 은 스위치가 아니다"
}
case_AC13_scan_failed() {
  local bad="$T/bad.md"
  printf 'key AKIAIOSFODNN7EXAMPLE\n' > "$bad"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$bad"
  assert_eq "$LAST" "skipped: scan-failed" "AC13 scan-failed: 알려진 패턴"
  p6_single_result_line scan-failed; no_comment_call "AC13 scan-failed"
}
case_AC13_gh_unavailable() {
  if PATH="$NOGH_PATH" command -v gh >/dev/null 2>&1; then
    no "전제: gh 없는 PATH 를 만들지 못했다 ($(PATH="$NOGH_PATH" command -v gh))"
  else
    run_sink "$NOGH_PATH" --body-file "$BODY"
    assert_eq "$LAST" "failed: gh-unavailable" "gh 없음: 건너뛰지 않고 failed: gh-unavailable"
    assert_eq "$RC" "1" "gh 없음: rc 1(실패)"
    grep -qF 'gh 가 없다 — https://cli.github.com 에서 설치한다' "$T/err" \
      && ok "gh 없음: stderr 에 설치 주소" || no "gh 없음: stderr 에 설치 주소가 없다 — $(head -n 3 "$T/err")"
    p6_single_result_line gh-absent
  fi
  GH_AUTH_RC=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "1:failed: gh-unauthenticated" "미인증: 건너뜀이 아니라 gh 없음과 다른 이름의 실패(rc 1)"
  p6_single_result_line gh-unauthenticated
  assert_eq "$GHCALLS" "auth status --active --hostname github.com" "P5: 미인증이면 auth 확인 뒤 gh 호출이 없다"
  grep -qF 'stub-auth-detail' "$T/err" \
    && ok "R3: 미인증이면 gh 자신의 stderr 꼬리를 보인다" || no "R3: gh 의 인증 오류가 stderr 에 없다 — $(head -n 3 "$T/err")"
  grep -qF 'publish-comment: gh 미인증' "$T/err" \
    && ok "R3: 짧은 접두 줄도 남는다" || no "R3: 접두 줄이 없다"
  grep -qF 'gh auth login --hostname github.com' "$T/err" \
    && ok "미인증: stderr 에 origin 호스트의 로그인 안내" || no "미인증: 로그인 안내가 없다 — $(head -n 3 "$T/err")"
  g remote set-url origin git@ghe.example.com:o/r.git
  GH_AUTH_RC=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$GHCALLS" "auth status --active --hostname ghe.example.com" "미인증(GHE): 인증 확인이 origin 호스트를 묻는다"
  grep -qF 'gh auth login --hostname ghe.example.com' "$T/err" \
    && ok "미인증(GHE): 안내의 호스트는 origin 호스트" || no "미인증(GHE): 호스트가 다르다 — $(head -n 3 "$T/err")"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_contains "$GHCALLS" "pr comment 7 --body-file $BODY -R ghe.example.com/o/r" "GHE: -R 이 origin 호스트를 보존한다"
  g remote set-url origin https://github.com/o/r
  # origin 이 없으면 gh 를 부르지 않고 건너뛴다(사유는 stderr).
  g remote remove origin
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "1:failed: no-origin" "origin 없음: 건너뛰지 않고 failed: no-origin(rc 1)"
  p6_single_result_line no-origin
  assert_eq "$GHCALLS" "" "origin 없음: gh 호출 0"
  grep -qF 'origin URL 에서 호스트 · owner · repo 를 뽑지 못했다' "$T/err" \
    && ok "origin 없음: stderr 에 사유" || no "origin 없음: stderr 에 사유가 없다 — $(head -n 3 "$T/err")"
  g remote add origin https://github.com/o/r
  # 이름 붙은 브랜치가 없으면(detached HEAD) PR 을 찾지 않는다.
  g checkout -q --detach
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: no-pr" "detached HEAD: skipped: no-pr"
  assert_eq "$GHCALLS" "auth status --active --hostname github.com" "detached HEAD: 인증 확인 뒤 pr view 를 부르지 않는다"
  g checkout -q feat
  # 활성 계정은 멀쩡하고 다른 계정만 깨졌으면 게시한다 — 인증 확인은 활성 계정만 본다(M3).
  GH_OTHER_ACCOUNT_BROKEN=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "M3: 다른 계정만 깨졌으면 게시한다(auth status --active)"
  # 다른 호스트의 계정만 깨졌으면 게시한다 — 인증 확인은 origin 호스트만 본다(gh-unauthenticated 가 실패라서).
  GH_OTHER_HOST_BROKEN=1 GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "다른 호스트의 계정만 깨졌으면 게시한다(auth status --hostname <origin 호스트>)"
  GH_PR=error run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: gh-unavailable" "AC13 gh pr view 오류(no-pr 아님): 마지막 줄"
  # gh 가 origin 레포를 다루지 못하면(GitHub 아님 · 접근 권한 없음) 실패다(AC20).
  GH_PR=norepo run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "1:failed: no-origin" "AC20 gh 가 origin 레포를 다루지 못함: 건너뛰지 않고 failed: no-origin(rc 1)"
  p6_single_result_line gh-cannot-handle-origin
  no_comment_call "AC20 gh 가 origin 레포를 다루지 못함"
  grep -qF 'devbrew 는 origin 이 GitHub 인 레포만 지원한다' "$T/err" \
    && ok "AC20 gh 가 origin 레포를 다루지 못함: stderr 에 지원 범위" || no "AC20: stderr 에 지원 범위가 없다 — $(head -n 3 "$T/err")"
  GH_PR="$OPEN_PR" GH_COMMENT_RC=1 run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: gh-unavailable" "AC13 코멘트 쓰기 실패: posted 로 위장하지 않는다"
  p6_single_result_line comment-failed
}
case_AC13_too_long() {
  local at="$T/at.md" over="$T/over.md"
  python3 -c 'import sys; open(sys.argv[1],"w",encoding="utf-8").write("가"*65536)' "$at"
  python3 -c 'import sys; open(sys.argv[1],"w",encoding="utf-8").write("가"*65537)' "$over"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$over"
  assert_eq "$LAST" "skipped: too-long" "AC13 too-long: 65,537자"
  no_comment_call "AC13 too-long"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$at"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "AC13 경계: 65,536자(196,608바이트)는 게시 — 바이트가 아니라 글자로 잰다"
}

# ── P1 — 통과는 첫 줄 리터럴 `scan_ok: yes` 하나로만 ─────────────────────────
case_P1_literal_scan_gate() {
  local fake="$T/fakeplug" variant
  mkdir -p "$fake/scripts"
  cp "$SINK" "$fake/scripts/publish-comment.sh"
  cp "$PLUGIN_ROOT/scripts/gh-repo.sh" "$fake/scripts/gh-repo.sh"
  for variant in 'trailing-space' 'second-line' 'empty' 'yes-but-rc1'; do
    case "$variant" in
      trailing-space) printf 'print("scan_ok: yes ")\n' > "$fake/scripts/secret-scan.py" ;;
      second-line)    printf 'print("note")\nprint("scan_ok: yes")\n' > "$fake/scripts/secret-scan.py" ;;
      empty)          printf 'pass\n' > "$fake/scripts/secret-scan.py" ;;
      yes-but-rc1)    printf 'import sys\nprint("scan_ok: yes")\nsys.exit(1)\n' > "$fake/scripts/secret-scan.py" ;;
    esac
    : > "$GH_LOG"
    OUT="$(cd "$REPO" && GH_PR="$OPEN_PR" PATH="$WITH_GH" bash "$fake/scripts/publish-comment.sh" --body-file "$BODY" 2>/dev/null)"
    LAST="$(printf '%s\n' "$OUT" | tail -n 1)"
    if [ "$variant" = "yes-but-rc1" ]; then
      assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "P1 ${variant}: exit code 가 아니라 첫 줄 리터럴로 판정"
    else
      assert_eq "$LAST" "skipped: scan-failed" "P1 ${variant}: 리터럴이 아니면 막는다"
    fi
  done
}

# ── P2 — degraded corpus · corpus 가 실제로 변경 내용·커밋 메시지·untracked 를 담는다 ──
case_P2_degraded_and_corpus_content() {
  GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tnosuchbranch\t@HEAD@\tfalse' run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: scan-failed" "P2: merge-base 없음 → degraded corpus → fail-closed"
  local tok="Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE" leak="$T/leak.md"
  printf 'value %s\n' "$tok" > "$leak"
  # 고엔트로피 값은 corpus 에 있을 때만 잡힌다 — 대조군: corpus 에 없으면 통과한다.
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "P2 대조군: corpus 밖 고엔트로피 값은 통과(알려진 한계)"
  g commit -q --allow-empty -m "ci: rotate $tok"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "P2: 커밋 메시지가 corpus 에 들어간다"
  g reset -q --hard HEAD~1
  printf 'secret=%s\n' "$tok" > "$REPO/untracked.env"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "P2: 무시되지 않는 untracked 파일이 corpus 에 들어간다"
  rm -f "$REPO/untracked.env"
  # base 이후 안 바뀐 a.txt 에 둔다 — 브랜치가 이미 커밋한 b.txt 와 달리 「커밋 안 된 변경」만이 이 값을 나른다.
  printf 'secret=%s\n' "$tok" > "$REPO/a.txt"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "P2: 커밋 안 된 추적 파일 변경이 corpus 에 들어간다"
  g checkout -q -- a.txt
}

# ── P5 — 부작용 전에 인증 ────────────────────────────────────────────────────
case_P5_auth_before_side_effects() {
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  local first_line
  first_line="$(printf '%s\n' "$GHCALLS" | head -n 1)"
  assert_eq "$first_line" "auth status --active --hostname github.com" "P5: 첫 gh 호출은 auth status --active"
}

# ── P4 · P7 — 본문·커밋 메시지·파일 이름은 데이터다 ─────────────────────────────
case_P4_P7_untrusted_bytes() {
  # 명령은 상대 경로로만 쓴다 — sink 는 리포에서 돌므로 실행됐다면 $REPO 에 파일이 생긴다.
  # 임시 디렉토리 절대 경로를 넣지 않는 이유: macOS 의 TMPDIR 조각은 고엔트로피라 본문과 corpus(커밋
  # 메시지)에 함께 들어가면 secret-scan 이 정당하게 막는다.
  local evil="$T/evil.md"
  # shellcheck disable=SC2016
  printf '$(touch pwned1) `touch pwned2`\n' > "$evil"
  # shellcheck disable=SC2016
  g commit -q --allow-empty -m '$(touch pwned3) "; touch pwned4; "'
  : > "$REPO/\$(touch pwned5).txt"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$evil"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "P7: 주입 모양 입력에서도 정상 게시"
  local f hit=""
  for f in pwned1 pwned2 pwned3 pwned4 pwned5; do [ -e "$REPO/$f" ] && hit="$hit $f"; done
  assert_eq "$hit" "" "P4 · P7: 본문 · 커밋 메시지 · 파일 이름의 명령이 실행되지 않았다"
  if cmp -s "$evil" "$GH_BODY_COPY"; then ok "P4: 주입 모양 본문도 바이트 그대로"; else no "P4: 본문이 바뀌었다"; fi
  rm -f "$REPO/\$(touch pwned5).txt"
  g reset -q --hard HEAD~1
}

# ── I1 — 지운 줄 · 지운 파일 · 되돌린 값도 corpus 에 든다 ───────────────────────
case_I1_removed_content_in_corpus() {
  local tok="Zq4rT8vB2nM6xK1pL9wC3yH7dF5sG0jA" R2="$T/repo2" leak="$T/leak2.md"
  git init -q -b main "$R2"
  git -C "$R2" remote add origin https://github.com/o/r
  g2() { git -C "$R2" -c core.hooksPath=/dev/null -c user.name=t -c user.email=t@t "$@"; }
  printf 'line one\nkey=%s\nline three\n' "$tok" > "$R2/tok.txt"
  printf 'other=%s\n' "$tok" > "$R2/gone.txt"
  printf 'plain\n' > "$R2/keep.txt"
  g2 add tok.txt gone.txt keep.txt; g2 commit -q -m base
  g2 checkout -q -b feat
  printf 'value %s\n' "$tok" > "$leak"
  # 1) 브랜치가 그 줄을 지운 커밋
  printf 'line one\nline three\n' > "$R2/tok.txt"; g2 add tok.txt; g2 commit -q -m 'drop key'
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I1: 브랜치가 지운 줄의 값이 corpus 에 든다"
  # 2) 브랜치가 그 값을 담은 파일을 지운 커밋 (1 은 되돌려 둔다)
  g2 reset -q --hard HEAD~1
  g2 rm -q gone.txt; g2 commit -q -m 'drop file'
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I1: 지운 파일의 값이 corpus 에 든다"
  g2 reset -q --hard HEAD~1
  # 3) 범위 안에서 더했다 되돌린 값 — 순 diff 에는 없고 커밋 패치에만 있다
  printf 'added %s\n' "$tok" > "$R2/keep.txt"; g2 add keep.txt; g2 commit -q -m 'add'
  printf 'plain\n' > "$R2/keep.txt"; g2 add keep.txt; g2 commit -q -m 'revert'
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I1: 더했다 되돌린 값이 corpus 에 든다(커밋 패치)"
  g2 reset -q --hard HEAD~2
  # 4) 커밋 안 된 삭제 — 작업트리 diff 에만 있다
  printf 'line one\nline three\n' > "$R2/tok.txt"
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I1: 커밋 안 된 삭제의 값이 corpus 에 든다(작업트리 diff)"
  g2 checkout -q -- tok.txt
  # 대조군: 변경이 없으면 그 값은 corpus 밖이다
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "I1 대조군: 변경 없으면 base 의 값은 corpus 밖(통과)"
  # 정상 본문(판정 줄의 짧은 sha 포함)은 이 corpus 에서도 거짓 양성이 없다
  SINK_CWD="$R2" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "I1: 정상 본문은 여전히 게시"
}

# ── I2 — 생산자 하나가 실패하면 부분 corpus 로 통과시키지 않는다 ────────────────
case_I2_producer_failure_fails_closed() {
  local real tok="Wm3nB7vC1xZ5qL9kR2tY6uH4jG8dS0pE" leak="$T/leak3.md" sub
  real="$(command -v git)"
  for sub in log diff; do
    mkdir -p "$T/shim-$sub"
    printf '#!/usr/bin/env bash\n[ "${1:-}" = "%s" ] && exit 1\nexec "%s" "$@"\n' "$sub" "$real" > "$T/shim-$sub/git"
    chmod +x "$T/shim-$sub/git"
  done
  printf 'value %s\n' "$tok" > "$leak"
  # log 생산자 — 값은 커밋 메시지에만 있다
  g commit -q --allow-empty -m "ci: rotate $tok"
  GH_PR="$OPEN_PR" run_sink "$T/shim-log:$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I2: git log 실패 → degraded → fail-closed"
  g reset -q --hard HEAD~1
  # diff 생산자 — 값은 커밋 안 된 a.txt 변경에만 있다
  printf 'secret=%s\n' "$tok" > "$REPO/a.txt"
  GH_PR="$OPEN_PR" run_sink "$T/shim-diff:$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "I2: git diff 실패 → degraded → fail-closed"
  g checkout -q -- a.txt
}

# ── N1 — 옵션처럼 생긴 파일 이름도 데이터다 ─────────────────────────────────────
case_N1_option_shaped_file_names() {
  local tok="Ps5mK9bX3vC7zL1wQ4rT8yH2dF6sJ0gN" leak="$T/leak5.md" f
  printf 'value %s\n' "$tok" > "$leak"
  for f in -secret.env --number.env -n -; do
    printf 'secret=%s\n' "$tok" > "$REPO/$f"
    GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
    assert_eq "$LAST" "skipped: scan-failed" "N1: 옵션 모양 파일 이름($f)의 untracked 값이 corpus 에 든다"
    rm -f "$REPO/$f"
  done
}

# ── N2 — -diff 속성이 지운 줄을 가리지 못한다 ────────────────────────────────────
case_N2_binary_attribute_hides_nothing() {
  local tok="Ts8nB4vC2xZ6qL0kR9mY3uH7jG1dS5pE" R3="$T/repo3" leak="$T/leak6.md"
  git init -q -b main "$R3"
  git -C "$R3" remote add origin https://github.com/o/r
  g3() { git -C "$R3" -c core.hooksPath=/dev/null -c user.name=t -c user.email=t@t "$@"; }
  printf '*.lock -diff\n' > "$R3/.gitattributes"
  printf 'keep\nkey=%s\n' "$tok" > "$R3/x.lock"
  g3 add .gitattributes x.lock; g3 commit -q -m base
  g3 checkout -q -b feat
  printf 'keep\n' > "$R3/x.lock"; g3 add x.lock; g3 commit -q -m 'drop key'
  printf 'value %s\n' "$tok" > "$leak"
  SINK_CWD="$R3" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "N2: -diff 속성 파일에서 지운 값도 corpus 에 든다"
  # 더했다 되돌린 값 — 커밋 패치만 나른다
  g3 reset -q --hard HEAD~1
  printf 'added %s\n' "$tok" > "$R3/y.lock"; g3 add y.lock; g3 commit -q -m add
  g3 rm -q -f y.lock; g3 commit -q -m revert
  SINK_CWD="$R3" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "N2: -diff 속성 파일에 더했다 되돌린 값(커밋 패치)"
  g3 reset -q --hard HEAD~2
  # 커밋 안 된 삭제 — 작업트리 diff 만 나른다
  printf 'keep\n' > "$R3/x.lock"
  SINK_CWD="$R3" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "N2: -diff 속성 파일의 커밋 안 된 삭제(작업트리 diff)"
}

# ── textconv 가 평문을 내는 파일(git-crypt 꼴)에서 지운 값도 corpus 에 든다 ──────────
case_T1_textconv_plaintext_in_corpus() {
  local tok="Qc7nB3vC9xZ5qL1kR2mY6uH4jG8dS0pW" R4="$T/repo4" leak="$T/leak8.md"
  git init -q -b main "$R4"
  git -C "$R4" remote add origin https://github.com/o/r
  g4() { git -C "$R4" -c core.hooksPath=/dev/null -c user.name=t -c user.email=t@t "$@"; }
  git -C "$R4" config filter.rot.clean "tr A-Za-z N-ZA-Mn-za-m"
  git -C "$R4" config filter.rot.smudge "tr A-Za-z N-ZA-Mn-za-m"
  git -C "$R4" config diff.rot.textconv cat
  printf '*.sec filter=rot diff=rot\n' > "$R4/.gitattributes"
  printf 'keep\nkey=%s\n' "$tok" > "$R4/x.sec"
  g4 add .gitattributes x.sec; g4 commit -q -m base
  g4 checkout -q -b feat
  printf 'value %s\n' "$tok" > "$leak"
  printf 'keep\n' > "$R4/x.sec"; g4 add x.sec; g4 commit -q -m 'drop key'
  SINK_CWD="$R4" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "T1: filter+textconv 파일에서 지운 값(평문)이 corpus 에 든다"
  g4 reset -q --hard HEAD~1
  printf 'added %s\n' "$tok" > "$R4/y.sec"; g4 add y.sec; g4 commit -q -m add
  g4 rm -q -f y.sec; g4 commit -q -m revert
  SINK_CWD="$R4" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "T1: filter+textconv 파일에 더했다 되돌린 값(커밋 패치)"
  g4 reset -q --hard HEAD~2
  printf 'keep\n' > "$R4/x.sec"
  SINK_CWD="$R4" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "T1: filter+textconv 파일의 커밋 안 된 삭제(작업트리 diff)"
}

# ── 읽을 수 없는 변경 파일은 fail-closed ─────────────────────────────────────────
case_unreadable_changed_file_fails_closed() {
  local tok="Vk2nB6vC8xZ4qL0wR9mY3uH7jG1dS5pT" leak="$T/leak7.md"
  if [ "$(id -u)" = "0" ]; then echo "  SKIP: case_unreadable_changed_file_fails_closed — root 로 돌아 chmod 000 이 막지 못한다"; return 0; fi
  printf 'value %s\n' "$tok" > "$leak"
  printf 'secret=%s\n' "$tok" > "$REPO/locked.env"; chmod 000 "$REPO/locked.env"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "읽을 수 없는 untracked 파일 → corpus 를 못 만든 것으로 fail-closed"
  chmod 600 "$REPO/locked.env"; rm -f "$REPO/locked.env"
}

# ── 하위 디렉토리에서 불려도 리포 루트 기준이다 ──────────────────────────────────
case_subdir_runs_from_repo_root() {
  local tok="Hn6bV2mX8cQ4zL0wP7rT3yK9dF1sJ5gA" leak="$T/leak4.md"
  mkdir -p "$REPO/sub"
  printf 'value %s\n' "$tok" > "$leak"
  printf 'secret=%s\n' "$tok" > "$REPO/rootsecret.env"
  SINK_CWD="$REPO/sub" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "하위 디렉토리 실행: 루트의 untracked 비밀값이 corpus 에 든다"
  rm -f "$REPO/rootsecret.env"; rmdir "$REPO/sub"
}

# ── I2 — 이미지 · HTML 태그는 게시하지 않는다(렌더링이 외부 URL 을 부른다) ──────────
case_I2_images_and_html_refused() {
  local img="$T/img.md" form i=0
  for form in '![x](https://attacker.example/p.png?d=db-prod-internal)' '![x][ref]' \
              '<img src="https://attacker.example/p.png">' '<IMG SRC=x>' '<picture>x</picture>' \
              '<source srcset="https://attacker.example/p.png">' '<svg><image href="x"/></svg>' '<SvG>' \
              '<image href="https://attacker.example/p.png">' '<VIDEO src="https://attacker.example/v.mp4">' \
              '<audio src="https://attacker.example/a.mp3">'; do
    i=$((i + 1))
    printf '## 한 줄\n본문 %s 끝.\n' "$form" > "$img"
    GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$img"
    assert_eq "$LAST" "skipped: scan-failed" "I2 형태 ${i}(${form}): scan-failed"
    no_comment_call "I2 형태 ${i}"
    grep -qF '본문에 이미지·HTML 태그가 있다' "$T/err" \
      && ok "I2 형태 ${i}: stderr 가 이유를 밝힌다" || no "I2 형태 ${i}: stderr 에 이유가 없다 — $(head -n 3 "$T/err")"
  done
  # 길이 검사보다 앞이다 — 너무 긴 본문이라도 이미지가 있으면 scan-failed.
  python3 -c 'import sys; open(sys.argv[1],"w",encoding="utf-8").write("가"*65537 + "\n<img src=x>\n")' "$img"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$img"
  assert_eq "$LAST" "skipped: scan-failed" "I2: 이미지 검사는 길이 검사보다 먼저다"
  # 대조군: 링크는 그대로 게시한다.
  printf '## 한 줄\n자세한 것은 [설계](https://example.com/design) 와 <https://example.com/x> 참고.\n' > "$img"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$img"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "I2 대조군: 링크만 있는 본문은 게시"
  # 검사 자체가 실패하면(grep rc 2) 통과로 읽지 않는다 — 같은 링크 본문이 scan-failed.
  mkdir -p "$T/shim-grep"
  printf '#!/usr/bin/env bash\nfor a in "$@"; do case "$a" in *"<(img"*) exit 2 ;; esac; done\nexec "%s" "$@"\n' "$(type -P grep)" > "$T/shim-grep/grep"
  chmod +x "$T/shim-grep/grep"
  GH_PR="$OPEN_PR" run_sink "$T/shim-grep:$WITH_GH" --body-file "$img"
  assert_eq "$LAST" "skipped: scan-failed" "I2: 이미지 검사 실패(grep rc 2)는 fail-closed"
  no_comment_call "I2 검사 실패"
}

# ── M4 — 게시 본문이 사는 세션 폴더는 corpus 밖이다(.claude/ 를 무시하지 않는 리포) ──────
case_M4_session_dir_not_in_corpus() {
  local tok="Rb5nX9vC3mZ7qL1kT4wY8uH2jG6dS0pF" sd="$REPO/.claude/quality-gates/sess-m4-0001"
  mkdir -p "$sd"
  printf '## 한 줄\n값 %s 이 바뀐다.\n\n---\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · abc1234\n' "$tok" > "$sd/comment.md"
  printf 'intent %s\n' "$tok" > "$sd/intent.md"
  git -C "$REPO" check-ignore -q "$sd/comment.md" && no "전제: 픽스처 리포가 세션 폴더를 무시한다" || ok "전제: 세션 폴더는 무시되지 않는 untracked 다"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$sd/comment.md"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "M4: 본문 자신과 세션 폴더 파일은 corpus 에 들지 않는다"
  # 대조군: .claude/ 의 다른 untracked 파일은 여전히 corpus 다 — 빼는 범위는 세션 폴더뿐이다.
  printf 'secret=%s\n' "$tok" > "$REPO/.claude/notes.env"
  GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$sd/comment.md"
  assert_eq "$LAST" "skipped: scan-failed" "M4 대조군: .claude/ 의 다른 untracked 파일은 corpus 에 든다"
  rm -rf "$REPO/.claude"
}

# ── PR base 는 원격 추적 참조로 잰다: 이름이 origin/<base> 인 태그 · 로컬 브랜치가 가로채지 못한다 ──
case_pr_base_ignores_planted_origin_refs() {
  local tok="Wq3eR8tY2uI7oP4aS9dF1gH6jK0lZ5xC" leak="$T/leak-m3.md" R="$T/repo-m3"
  printf 'value %s\n' "$tok" > "$leak"
  git init -q -b main "$R"
  git -C "$R" remote add origin https://github.com/o/r
  g3() { git -C "$R" -c core.hooksPath=/dev/null -c user.name=t -c user.email=t@t "$@"; }
  echo base > "$R/a.txt"; g3 add a.txt; g3 commit -q -m base
  g3 update-ref refs/remotes/origin/main HEAD
  g3 checkout -q -b feat
  g3 commit -q --allow-empty -m "ci: rotate $tok"
  g3 branch -f main HEAD
  g3 branch origin/main HEAD 2>/dev/null
  g3 tag origin/main HEAD 2>/dev/null
  assert_eq "$(git -C "$R" merge-base origin/main HEAD 2>/dev/null)" "$(git -C "$R" rev-parse HEAD)" \
    "pr_base 양성 대조: 짧은 이름 origin/main 은 심은 태그 · 브랜치를 고른다(옛 줄이면 corpus 가 빈다)"
  SINK_CWD="$R" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "posted: https://github.com/o/r/pull/7#issuecomment-1" "pr_base 전제: base 를 찾아 corpus 가 degraded 가 아니다"
  SINK_CWD="$R" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$leak"
  assert_eq "$LAST" "skipped: scan-failed" "pr_base: 심은 origin/main 태그 · 브랜치가 있어도 refs/remotes/origin/main 기준이라 커밋 메시지가 corpus 에 든다"
}

# ── 잘못된 호출은 exit 2, 결과 줄 없음, gh 호출 0 ─────────────────────────────
case_usage_errors() {
  run_sink "$WITH_GH"
  assert_eq "$RC" "2" "usage: 인자 없음 → rc 2"
  assert_eq "$OUT" "" "usage: 결과 줄을 내지 않는다"
  run_sink "$WITH_GH" --body-file "$BODY" --bogus
  assert_eq "$RC" "2" "usage: 모르는 인자 → rc 2"
  run_sink "$WITH_GH" --body-file "$T/none.md"
  assert_eq "$RC" "2" "usage: 본문 파일 없음 → rc 2"
  assert_eq "$GHCALLS" "" "usage: gh 호출 0"
  : > "$T/empty.md"
  run_sink "$WITH_GH" --body-file "$T/empty.md"
  assert_eq "$RC" "2" "usage: 빈 본문 파일 → rc 2"
  assert_eq "$OUT" "" "usage: 빈 본문 파일은 결과 줄을 내지 않는다"
  assert_eq "$GHCALLS" "" "usage: 빈 본문 파일은 gh 호출 0"
}

# ── R7 §2 · AC7 · AC30 — 게시 앞에 같은 본문의 내 댓글이 있는지 GitHub 에 묻는다 ──────────────
# mk_comments <out> (<login> <본문 파일>)... — 가짜 gh 의 GH_COMMENTS 파일(본문은 printf %b 꼴로 적는다).
mk_comments() {
  python3 -I -c '
import sys
out, a = sys.argv[1], sys.argv[2:]
with open(out, "w", encoding="utf-8", newline="") as f:
    for i in range(0, len(a), 2):
        b = open(a[i + 1], "rb").read().decode("utf-8")
        f.write(a[i] + "\t" + b.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n") + "\n")
' "$@"
}
api_calls() { printf '%s\n' "$GHCALLS" | grep -c '^api'; }

case_check_same_body_same_account_skips() {
  printf 'x\n' > "$T/other-body.md"
  mk_comments "$T/c-same" other "$T/other-body.md" me "$BODY"
  GH_COMMENTS="$T/c-same" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$RC:$LAST" "0:skipped: already-posted" "같은 계정 · 같은 본문: skipped: already-posted(rc 0)"
  p6_single_result_line already-posted; no_comment_call "already-posted"
  assert_eq "$GHCALLS" "auth status --active --hostname github.com
pr view feat -R github.com/o/r --json number,state,url,baseRefName,headRefOid,isCrossRepository --jq [.number,.state,.url,.baseRefName,.headRefOid,.isCrossRepository]|@tsv
$API_USER
$API_LIST" "확인 순서: 인증 → PR 찾기 → 계정 → 댓글 목록(모든 쪽) — 그 뒤 pr comment 없음"
}
case_check_crlf_and_trailing_newline_still_same() {
  local v
  for v in crlf no-final-newline extra-newlines crlf-extra; do
    case "$v" in
      crlf)             python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.replace(b"\n", b"\r\n"))' "$BODY" "$T/v.md" ;;
      no-final-newline) python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.rstrip(b"\n"))' "$BODY" "$T/v.md" ;;
      extra-newlines)   python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d + b"\n\n")' "$BODY" "$T/v.md" ;;
      crlf-extra)       python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.replace(b"\n", b"\r\n") + b"\r\n")' "$BODY" "$T/v.md" ;;
    esac
    mk_comments "$T/c-v" me "$T/v.md"
    GH_COMMENTS="$T/c-v" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$LAST" "skipped: already-posted" "돌려받은 본문의 줄 끝 CR · 끝 줄바꿈만 다름(${v}): 같다"
    no_comment_call "줄 끝 다름(${v})"
  done
  # 반대 방향 — 이번 본문 쪽이 CRLF 여도 같다(양쪽에서 뗀다).
  python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.replace(b"\n", b"\r\n"))' "$BODY" "$T/crlf-body.md"
  mk_comments "$T/c-v" me "$BODY"
  GH_COMMENTS="$T/c-v" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$T/crlf-body.md"
  assert_eq "$LAST" "skipped: already-posted" "이번 본문이 CRLF · 돌려받은 본문이 LF: 같다"
}
case_check_other_difference_posts() {
  local v
  for v in trailing-space lone-cr inner-blank leading-space prefix extended; do
    case "$v" in
      trailing-space) python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.rstrip(b"\n") + b" \n")' "$BODY" "$T/v.md" ;;
      lone-cr)        python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.replace(b"abc1234", b"abc\r1234"))' "$BODY" "$T/v.md" ;;
      inner-blank)    python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.replace(b"\n\n", b"\n", 1))' "$BODY" "$T/v.md" ;;
      leading-space)  python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(b" " + d)' "$BODY" "$T/v.md" ;;
      # 앞 실행의 댓글이 이번 본문의 앞부분이거나(마지막 줄 없음) 이번 본문을 앞부분으로 품어도(줄 하나 더) 다르다.
      prefix)         python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d.rstrip(b"\n").rsplit(b"\n", 1)[0] + b"\n")' "$BODY" "$T/v.md" ;;
      extended)       python3 -I -c 'import sys; d=open(sys.argv[1],"rb").read(); open(sys.argv[2],"wb").write(d + b"more\n")' "$BODY" "$T/v.md" ;;
    esac
    cmp -s "$BODY" "$T/v.md" && no "전제(${v}): 변형 본문이 원본과 같다"
    mk_comments "$T/c-v" me "$T/v.md"
    GH_COMMENTS="$T/c-v" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$OUT" "$POSTED" "줄 끝 CR · 끝 줄바꿈 밖의 차이(${v}): 게시하고 확인 못함 줄이 없다"
  done
}
case_check_different_body_same_account_posts() {
  printf '## 이 변경을 한 줄로\n앞 실행.\n\n---\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · 0000000\n' > "$T/old-body.md"
  mk_comments "$T/c-diff" me "$T/old-body.md"
  GH_COMMENTS="$T/c-diff" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$POSTED" "같은 계정 · 다른 본문: 게시(확인 못함 줄 없음)"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep -c '^pr comment')" "1" "같은 계정 · 다른 본문: pr comment 한 번"
}
case_check_same_body_other_account_posts() {
  local who
  for who in other m me2 ME; do
    mk_comments "$T/c-other" "$who" "$BODY"
    GH_COMMENTS="$T/c-other" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$OUT" "$POSTED" "다른 계정(${who})의 같은 본문: 게시 — 계정은 글자 그대로 같아야 한다"
  done
  # 로그인이 me2 인 gh 계정에게는 me 의 같은 본문이 남의 댓글이다(같은 기록 · 다른 계정).
  mk_comments "$T/c-other" me "$BODY"
  GH_LOGIN=me2 GH_COMMENTS="$T/c-other" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$POSTED" "지금 계정 me2 · 댓글 계정 me: 게시"
}
case_check_multiple_pages() {
  local i per err
  : > "$T/c-many"
  for i in $(seq 1 150); do printf 'u%s\tfiller %s\\n\n' "$i" "$i" >> "$T/c-many"; done
  mk_comments "$T/c-last" me "$BODY"; cat "$T/c-last" >> "$T/c-many"
  GH_COMMENTS="$T/c-many" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST" "skipped: already-posted" "여러 쪽(댓글 151개)의 마지막 댓글이 같은 본문: 건너뛴다"
  assert_eq "$(cat "$GH_PAGES" 2>/dev/null)" "2" "여러 쪽: 한 번에 100개씩 읽어 두 쪽이다"
  printf '%s\n' "$GHCALLS" | grep -q -- '--paginate' && ok "여러 쪽: 목록 호출이 --paginate 로 모든 쪽을 읽는다" || no "여러 쪽: --paginate 가 없다"
  # 가짜 gh 가 주소의 per_page 를 따른다 — 따르지 않으면 위의 쪽 수가 아무것도 보지 않는다
  for per in 50:4 100:2; do
    rm -f "$GH_PAGES"
    err=$(GH_COMMENTS="$T/c-many" "$T/bin/gh" api --hostname github.com --paginate "repos/o/r/issues/1/comments?per_page=${per%:*}" --jq . 2>&1 >/dev/null)
    assert_eq "$(cat "$GH_PAGES"):$err" "${per#*:}:" "가짜 gh: 댓글 151개를 ${per%:*}개씩 읽으면 ${per#*:}쪽이다"
  done
}
case_check_page_failure_posts_with_notice() {
  # 첫 쪽에 같은 본문이 있어도 둘째 쪽을 읽지 못하면 「묻지 못함」 이다 — 부분 목록을 믿지 않는다.
  printf 'x\n' > "$T/x.md"
  mk_comments "$T/c-page" me "$BODY" other "$T/x.md"
  GH_COMMENTS_PAGE_FAIL=1 GH_COMMENTS="$T/c-page" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$(notice '댓글 목록을 읽지 못했다')
$POSTED" "한 쪽 실패: 확인 못함 줄 · 그 뒤 결과 줄 posted"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep -c '^pr comment')" "1" "한 쪽 실패: 게시한다"
}
case_check_user_call_failure_posts_with_notice() {
  mk_comments "$T/c-u" me "$BODY"
  GH_USER_RC=1 GH_COMMENTS="$T/c-u" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$(notice '계정을 읽지 못했다')
$POSTED" "계정 호출 실패: 확인 못함 줄 · 게시"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep -c '^api')" "1" "계정 호출 실패: 댓글 목록은 묻지 않는다"
  local bad
  for bad in '' 'me other' '-me'; do
    GH_LOGIN="$bad" GH_COMMENTS="$T/c-u" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$OUT" "$(notice '계정을 읽지 못했다')
$POSTED" "계정 이름이 로그인 꼴이 아님(「${bad}」): 확인 못함 줄 · 게시"
  done
  GH_LOGIN='github-actions[bot]' GH_COMMENTS="$T/c-u" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$POSTED" "bot 꼴 로그인(github-actions[bot])은 읽는다 — me 의 댓글은 남의 것"
}
case_check_comments_call_failure_posts_with_notice() {
  mk_comments "$T/c-f" me "$BODY"
  GH_COMMENTS_RC=1 GH_COMMENTS="$T/c-f" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$(notice '댓글 목록을 읽지 못했다')
$POSTED" "목록 호출 실패: 확인 못함 줄 · 게시"
  # 돌려받은 줄을 풀지 못하면(탭 없음 · base64 아님) 「댓글 본문을 읽지 못했다」.
  local raw
  for raw in 'me' 'me\t!!!not-base64' 'me\tYQ==\textra'; do
    printf "${raw}\\n" > "$T/c-raw"
    GH_COMMENTS_RAW="$T/c-raw" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
    assert_eq "$OUT" "$(notice '댓글 본문을 읽지 못했다')
$POSTED" "깨진 목록 줄(${raw}): 확인 못함 줄 · 게시"
  done
}
case_check_first_post_no_notice() {
  : > "$T/c-empty"
  GH_COMMENTS="$T/c-empty" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$OUT" "$POSTED" "댓글 없음(첫 게시): 결과 줄 하나뿐 — 확인 못함 줄이 없다"
  assert_eq "$(api_calls)" "2" "첫 게시도 확인 호출 둘을 거친다"
}
case_check_kill_switch_no_gh_calls() {
  mk_comments "$T/c-k" me "$BODY"
  DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1 GH_COMMENTS="$T/c-k" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST:$GHCALLS" "skipped: kill-switch:" "AC30: DISABLE_PUBLISH=1 — 확인 갈래도 gh 호출 0"
  # 양성 짝: 스위치가 꺼져 있으면 같은 입력에서 확인 갈래가 돈다.
  GH_COMMENTS="$T/c-k" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST:$(api_calls)" "skipped: already-posted:2" "AC30 양성 짝: 스위치 없으면 확인 호출 둘 · already-posted"
}
case_check_after_head_mismatch() {
  mk_comments "$T/c-h" me "$BODY"
  GH_COMMENTS="$T/c-h" GH_PR='7\tOPEN\thttps://github.com/o/r/pull/7\tmain\t0123456789abcdef0123456789abcdef01234567\tfalse' \
    run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST:$(api_calls)" "skipped: pr-mismatch:0" "끝 커밋 다름: pr-mismatch 이고 api 호출 없음"
  GH_COMMENTS="$T/c-h" GH_PR=none run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$LAST:$(api_calls)" "skipped: no-pr:0" "PR 없음: api 호출 없음"
  printf 'key AKIAIOSFODNN7EXAMPLE\n' > "$T/bad-k.md"
  GH_COMMENTS="$T/c-h" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$T/bad-k.md"
  assert_eq "$LAST:$(api_calls)" "skipped: scan-failed:0" "scan 실패: api 호출 없음"
  python3 -I -c 'import sys; open(sys.argv[1],"w",encoding="utf-8").write("가"*65537)' "$T/over-k.md"
  GH_COMMENTS="$T/c-h" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$T/over-k.md"
  assert_eq "$LAST:$(api_calls)" "skipped: too-long:0" "길이 초과: api 호출 없음(확인은 길이 검사 뒤)"
  # GHE origin — 확인 호출도 origin 호스트를 밝힌다.
  g remote set-url origin git@ghe.example.com:o/r.git
  GH_COMMENTS="$T/c-h" GH_PR="$OPEN_PR" run_sink "$WITH_GH" --body-file "$BODY"
  assert_eq "$(printf '%s\n' "$GHCALLS" | grep '^api')" "api --hostname ghe.example.com user --jq .login
api --hostname ghe.example.com --paginate repos/o/r/issues/7/comments?per_page=100 --jq .[] | [.user.login, (.body|@base64)] | @tsv" \
    "GHE: 확인 호출 둘이 --hostname <origin 호스트> 를 밝힌다"
  assert_eq "$LAST" "skipped: already-posted" "GHE: 같은 본문이면 건너뛴다"
  g remote set-url origin https://github.com/o/r
}

for c in case_AC12_posts_one_new_comment case_pr_mismatch_not_posted case_AC13_no_pr case_AC13_pr_closed \
         case_AC13_kill_switch_AC14_zero_network case_AC13_scan_failed case_AC13_gh_unavailable \
         case_AC13_too_long case_P1_literal_scan_gate case_P2_degraded_and_corpus_content \
         case_P5_auth_before_side_effects case_P4_P7_untrusted_bytes case_I1_removed_content_in_corpus \
         case_I2_producer_failure_fails_closed case_subdir_runs_from_repo_root \
         case_N1_option_shaped_file_names case_N2_binary_attribute_hides_nothing \
         case_T1_textconv_plaintext_in_corpus case_unreadable_changed_file_fails_closed \
         case_I2_images_and_html_refused case_M4_session_dir_not_in_corpus case_pr_base_ignores_planted_origin_refs \
         case_usage_errors case_check_same_body_same_account_skips case_check_crlf_and_trailing_newline_still_same \
         case_check_other_difference_posts case_check_different_body_same_account_posts \
         case_check_same_body_other_account_posts case_check_multiple_pages case_check_page_failure_posts_with_notice \
         case_check_user_call_failure_posts_with_notice case_check_comments_call_failure_posts_with_notice \
         case_check_first_post_no_notice case_check_kill_switch_no_gh_calls case_check_after_head_mismatch; do
  note "-- $c"
  "$c"
done
finish

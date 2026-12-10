#!/usr/bin/env bash
# codex 러너 셋은 끝날 때 자기 작업 폴더(SCRATCH)를 지운다 — 정상 · codex 실패 · 중단 어느 경로든 (#392).
#
# 막는 실패: 러너 둘(run_codex_reviewer.sh · run_artifact_codex_reviewer.sh)이 작업 폴더를 만들고 지우지
# 않아, 스위트 한 번에 러너 폴더 1,096개(924개는 안이 찬 채)가 시스템 임시 폴더에 남았다(2026-12-09 측정).
# 결과는 --output 파일로 나가므로 작업 폴더는 끝나면 쓸모가 없다.
#
# 양성 대조: 「끝난 뒤 TMPDIR 가 비었다」 만 재면, 러너가 TMPDIR 를 무시하고 다른 곳(macOS `mktemp -t` 는
# _CS_DARWIN_USER_TEMP_DIR 을 먼저 쓴다)에 만들어도 통과한다. 그래서 codex 가 불린 순간의 TMPDIR 를
# 적어 두고, 그때 작업 폴더가 TMPDIR 안에 있었는지 함께 본다.
set -u -o pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
QG="$ROOT/plugins/quality-gates"
. "$ROOT/shared/tests/assert.sh"
. "$ROOT/shared/tests/abort_trigger.sh"

tmp="$(mktemp -d "${TMPDIR:-/tmp}/qg-scratch-test.XXXXXX")" || exit 1
# 잠근 경우는 일부러 지울 수 없는 폴더를 남긴다 — 쓰기 권한을 되돌린 뒤 지운다.
trap 'chmod -R u+w "$tmp" 2>/dev/null; rm -rf "$tmp"' EXIT

# 작업 폴더 안에 지울 수 없는 하위 폴더를 만드는 셸 조각 — LOCK_SCRATCH=1 일 때만.
# 러너의 끝 트랩에서 `rm -rf` 가 실패하는 경우를 만든다(권한 · 다른 프로세스가 쥔 파일과 같은 계열).
LOCK='if [ "${LOCK_SCRATCH:-}" = 1 ]; then for d in "$TMPDIR"/qg-codex-rev.* "$TMPDIR"/qg-art-codex.* "$TMPDIR"/docreview-codex.*; do [ -d "$d" ] || continue; mkdir "$d/locked" && : > "$d/locked/f" && chmod 500 "$d/locked"; done; fi'

# 가짜 codex — 불린 순간의 TMPDIR 내용을 SEEN 에 적고, CODEX_FAKE_RC 로 끝난다(--version 은 probe 답).
mkdir -p "$tmp/bin" "$tmp/binabort" "$tmp/binlock"
cat > "$tmp/bin/codex" <<SH
#!/bin/sh
if [ "\${1:-}" = "--version" ]; then echo "codex-cli 0.145.0"; exit 0; fi
cat > /dev/null
$LOCK
ls -A "\$TMPDIR" > "\$SEEN"
printf '%s\n' '{"type":"agent_message","text":"none"}'
exit "\${CODEX_FAKE_RC:-0}"
SH
chmod +x "$tmp/bin/codex"
cp "$QG/tests/mocks/bin-stubs/"* "$tmp/bin/" 2>/dev/null || true
abort_trigger_sleeping_codex "$tmp/binabort"
cp "$QG/tests/mocks/bin-stubs/"* "$tmp/binabort/" 2>/dev/null || true
# 잠그고 잠드는 가짜 codex — 지울 수 없는 폴더를 남긴 채 중단되는 경우.
cat > "$tmp/binlock/codex" <<SH
#!/bin/sh
if [ "\${1:-}" = "--version" ]; then echo "codex-cli 0.145.0"; exit 0; fi
$LOCK
ls -A "\$TMPDIR" > "\$SEEN"
sleep 30
SH
chmod +x "$tmp/binlock/codex"
cp "$QG/tests/mocks/bin-stubs/"* "$tmp/binlock/" 2>/dev/null || true

printf 'diff --git a/x b/x\n+hello\n' > "$tmp/in.diff"
printf '아티팩트 fixture\n' > "$tmp/in.md"
{
  printf -- '---\n'
  printf 'ground_truth: "scratch cleanup fixture"\n'
  printf 'layer_rubric:\n  layer1: [observation]\n  layer2: []\n'
  printf 'allowed_dispositions: [decide, ask]\n'
  printf 'web: false\n'
  printf -- '---\n'
  printf 'scratch cleanup profile\n'
} > "$tmp/profile.md"

# args <러너> <out> — 러너마다 인자 꼴이 다르다.
args() {
  case "$1" in
    run_codex_reviewer.sh) printf '%s\n' "$tmp/in.diff" "$ROOT" "$2" ;;
    run_artifact_codex_reviewer.sh) printf '%s\n' "$tmp/in.md" "$ROOT" "$2" ;;
    run_docreview_codex_reviewer.sh) printf '%s\n' "$tmp/profile.md" "$tmp/in.md" "$ROOT" "$2" ;;
  esac
}

# run_case <러너> <경우 이름> <rc|abort>
run_case() {
  local r="$1" name="$2" mode="$3" td="$tmp/td-$1-$2" out="$tmp/out-$1-$2.yaml" seen="$tmp/seen-$1-$2"
  local a=() line
  mkdir -p "$td"; : > "$seen"
  while IFS= read -r line; do a+=("$line"); done < <(args "$r" "$out")
  if [ "$mode" = abort ]; then
    TMPDIR="$td" SEEN="$seen" CODEX_API_KEY=t CLAUDE_PLUGIN_ROOT="$QG" \
      run_until_aborted "$tmp/binabort" "$QG/scripts/$r" "${a[@]}" \
      || { no "$r $name: timeout 바이너리가 없어 중단 경로를 못 돌렸다"; return; }
  else
    TMPDIR="$td" SEEN="$seen" CODEX_FAKE_RC="$mode" CODEX_API_KEY=t CLAUDE_PLUGIN_ROOT="$QG" PATH="$tmp/bin:$PATH" \
      bash "$QG/scripts/$r" "${a[@]}" >/dev/null 2>"$tmp/err-$r-$name"
    if [ -s "$seen" ]; then
      ok "$r $name: 양성 대조 — codex 가 불린 순간 작업 폴더가 TMPDIR 안에 있었다"
    else
      no "$r $name: 양성 대조 — codex 가 불린 순간 TMPDIR 가 비었다(작업 폴더가 TMPDIR 밖이거나 codex 에 닿지 못했다)"
      sed 's/^/      /' "$tmp/err-$r-$name" | head -5
    fi
  fi
  if [ -z "$(ls -A "$td")" ]; then
    ok "$r $name: 작업 폴더가 남지 않는다"
  else
    no "$r $name: 작업 폴더가 남았다 — $(ls -A "$td" | tr '\n' ' ')"
  fi
  [ -s "$out" ] && ok "$r $name: 산출물이 0바이트가 아니다" || no "$r $name: 산출물이 비었다"
}

# run_locked_case <러너> <ok|abort> — 작업 폴더를 지우지 못해도 끝 트랩이 할 일을 다 한다.
# 막는 실패: 트랩이 `rm -rf …; _degrade_if_empty …` 순서면 `set -e` 아래에서 rm 실패가 트랩을 멈춰
# 중단 때 「codex 실패」 기록이 빠지고(0바이트 산출물 = 「성공, 지적 0건」으로 읽힌다), 정상 끝도 rc 가 1 이 된다.
run_locked_case() {
  local r="$1" mode="$2" td="$tmp/td-$1-locked-$2" out="$tmp/out-$1-locked-$2.yaml" seen="$tmp/seen-$1-locked-$2"
  local a=() line rc=0
  mkdir -p "$td"; : > "$seen"
  while IFS= read -r line; do a+=("$line"); done < <(args "$r" "$out")
  if [ "$mode" = abort ]; then
    TMPDIR="$td" SEEN="$seen" LOCK_SCRATCH=1 CODEX_API_KEY=t CLAUDE_PLUGIN_ROOT="$QG" \
      run_until_aborted "$tmp/binlock" "$QG/scripts/$r" "${a[@]}" \
      || { no "$r locked-$mode: timeout 바이너리가 없어 중단 경로를 못 돌렸다"; return; }
  else
    TMPDIR="$td" SEEN="$seen" LOCK_SCRATCH=1 CODEX_FAKE_RC=0 CODEX_API_KEY=t CLAUDE_PLUGIN_ROOT="$QG" PATH="$tmp/bin:$PATH" \
      bash "$QG/scripts/$r" "${a[@]}" >/dev/null 2>"$tmp/err-$r-locked-$mode" || rc=$?
  fi
  # 양성 대조 — 잠근 폴더가 실제로 생겼어야 rm 실패 경로를 밟은 것이다.
  if ls -d "$td"/*/locked >/dev/null 2>&1; then
    ok "$r locked-$mode: 양성 대조 — 작업 폴더 안에 지울 수 없는 폴더가 생겼다"
  else
    no "$r locked-$mode: 양성 대조 — 잠근 폴더가 없다(가짜 codex 가 작업 폴더에 닿지 못했다)"
  fi
  if [ "$mode" = abort ]; then
    if grep -q 'aborted_before_completion' "$out" 2>/dev/null; then
      ok "$r locked-abort: 작업 폴더를 못 지워도 중단 기록(aborted_before_completion)이 남는다"
    else
      no "$r locked-abort: 중단 기록이 없다 — 산출물 $(wc -c < "$out" 2>/dev/null | tr -d ' ')바이트(빈 산출물은 「지적 0건」으로 읽힌다)"
    fi
  else
    assert_eq "$rc" "0" "$r locked-ok: 작업 폴더를 못 지워도 정상 끝의 rc 는 0 이다"
  fi
  chmod -R u+w "$td" 2>/dev/null
}

for r in run_codex_reviewer.sh run_artifact_codex_reviewer.sh run_docreview_codex_reviewer.sh; do
  run_case "$r" ok 0
  run_case "$r" codexfail 1
  run_case "$r" abort abort
  run_locked_case "$r" ok
  run_locked_case "$r" abort
done

# artifact 러너의 프롬프트 생성이 실패하는 경로 — 작업 폴더를 지워도 생성기의 오류 줄은 남는다.
# 막는 실패: 생성기 stderr 를 작업 폴더 안 파일로만 돌리면 끝의 지우기가 유일한 진단을 함께 지운다.
td="$tmp/td-promptfail"; mkdir -p "$td"
TMPDIR="$td" CODEX_API_KEY=t CLAUDE_PLUGIN_ROOT="$QG" PATH="$tmp/bin:$PATH" \
  bash "$QG/scripts/run_artifact_codex_reviewer.sh" "$tmp/no-such-artifact.md" "$ROOT" "$tmp/out-promptfail.yaml" >/dev/null 2>"$tmp/err-promptfail"
assert_file_grep "$tmp/out-promptfail.yaml" 'prompt_build_failed' "run_artifact_codex_reviewer.sh 프롬프트 생성 실패: 산출물에 사유가 적힌다"
assert_file_grep "$tmp/err-promptfail" 'artifact not found' "run_artifact_codex_reviewer.sh 프롬프트 생성 실패: 생성기의 오류 줄이 stderr 에 보인다"
assert_eq "$(ls -A "$td" | wc -l | tr -d ' ')" "0" "run_artifact_codex_reviewer.sh 프롬프트 생성 실패: 작업 폴더가 남지 않는다"

finish

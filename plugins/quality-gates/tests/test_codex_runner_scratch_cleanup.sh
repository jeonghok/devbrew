#!/usr/bin/env bash
# codex 리뷰어 두 스크립트(run_codex_reviewer.sh · run_artifact_codex_reviewer.sh)가 끝날 때
# 자기 작업 폴더를 지우는가 (#392 관찰 1).
#
# 왜: 두 스크립트는 `$TMPDIR` 에 작업 폴더를 만들고 그 안에 프롬프트(diff · 코드)와 codex 출력을
# 둔다. EXIT trap 이 degrade 기록만 하고 폴더를 지우지 않아, 실행마다 하나씩 영구히 남았다
# (2026-12-09 실측 6,005개 — 대부분 가짜 codex 를 쓰는 테스트 몫).
#
# 재는 법: 러너 · 종료 경로마다 새 빈 폴더를 TMPDIR 으로 주고 돌린 뒤, 그 폴더에 러너의 작업
# 폴더가 남았는지 본다. 「남지 않았다」 의 양성 짝 — codex 스텁이 도는 순간 TMPDIR 을 적어 두어,
# 작업 폴더가 그 TMPDIR 에 실제로 만들어졌음을 보인다(만들어지지 않아서 남지 않은 것이 아니다).
set -u -o pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
QG="$ROOT/plugins/quality-gates"
. "$ROOT/shared/tests/assert.sh"
. "$ROOT/shared/tests/abort_trigger.sh"

tmp="$(mktemp -d "${TMPDIR:-/tmp}/qg-scratch-test.XXXXXX")" || exit 1
trap 'rm -rf "$tmp"' EXIT

# codex 스텁 둘 — 네트워크 · 모델을 쓰지 않는다.
#   ok:   돌 때 TMPDIR 을 $tmp/seen-<러너> 에 적고, 에이전트 메시지 한 줄을 내고 0 으로 끝난다.
#   fail: 아무것도 내지 않고 1 로 끝난다(degrade 경로).
mkdir -p "$tmp/bin-ok" "$tmp/bin-fail"
cat > "$tmp/bin-ok/codex" <<'EOF'
#!/bin/sh
ls "$TMPDIR" > "$SEEN_LOG" 2>/dev/null
printf '%s\n' '{"type":"agent_message","text":"none"}'
exit 0
EOF
printf '#!/bin/sh\nexit 1\n' > "$tmp/bin-fail/codex"
#   rmout: 돌 때 TMPDIR 을 적고, 산출물 폴더($RMOUT_DIR)를 지운 뒤 1 로 끝난다(산출물을 쓸 수 없는 경로).
mkdir -p "$tmp/bin-rmout"
printf '#!/bin/sh\nls "$TMPDIR" > "$SEEN_LOG" 2>/dev/null\nrm -rf "$RMOUT_DIR"\nexit 1\n' > "$tmp/bin-rmout/codex"
chmod +x "$tmp/bin-ok/codex" "$tmp/bin-fail/codex" "$tmp/bin-rmout/codex"
abort_trigger_sleeping_codex "$tmp/bin-abort"

printf 'diff --git a/x b/x\n' > "$tmp/tiny.diff"
printf '아티팩트 fixture\n' > "$tmp/artifact.md"

# leftovers <tmpdir> <접두> — 그 TMPDIR 에 남은 러너 작업 폴더 수
leftovers() { find "$1" -mindepth 1 -maxdepth 1 -name "$2*" 2>/dev/null | wc -l | tr -d ' '; }

# args_of <러너 이름> <산출물> — 러너의 인자(산출물 경로까지)
args_of() {
  case "$1" in
    run_codex_reviewer.sh)          printf '%s\n' "$tmp/tiny.diff" "$ROOT" "$2" ;;
    run_artifact_codex_reviewer.sh) printf '%s\n' "$tmp/artifact.md" "$ROOT" "$2" ;;
  esac
}

for pair in "run_codex_reviewer.sh:qg-codex-rev" "run_artifact_codex_reviewer.sh:qg-art-codex"; do
  r="${pair%%:*}"; pre="${pair#*:}"
  note "── ${r}"
  args=()
  while IFS= read -r a; do args+=("$a"); done <<EOF
$(args_of "$r" "$tmp/$r.out.yaml")
EOF

  # 1) 성공 경로 — codex 가 메시지를 내고 0 으로 끝난다
  T="$tmp/t-ok-$r"; mkdir -p "$T"
  TMPDIR="$T" SEEN_LOG="$tmp/seen-$r" PATH="$tmp/bin-ok:$PATH" bash "$QG/scripts/$r" "${args[@]}" >/dev/null 2>&1
  assert_file_grep "$tmp/seen-$r" "^${pre}\." "${r} 성공: 작업 폴더가 그 TMPDIR 에 「${pre}.」 이름으로 만들어진다(양성 짝)"
  assert_file_absent "$tmp/seen-$r" 'XXXXXX' "${r} 성공: 작업 폴더 이름에 XXXXXX 가 글자 그대로 남지 않는다"
  assert_eq "$(leftovers "$T" "$pre")" "0" "${r} 성공: 끝난 뒤 작업 폴더가 남지 않는다"

  # 2) degrade 경로 — codex 가 실패한다
  T="$tmp/t-fail-$r"; mkdir -p "$T"
  TMPDIR="$T" PATH="$tmp/bin-fail:$PATH" bash "$QG/scripts/$r" "${args[@]}" >/dev/null 2>&1
  assert_file_grep "$tmp/$r.out.yaml" 'codex_failed"?: *true' "${r} degrade: 산출물은 실패 표시다"
  assert_eq "$(leftovers "$T" "$pre")" "0" "${r} degrade: 끝난 뒤 작업 폴더가 남지 않는다"

  # 3) 중단 경로 — codex 가 잠든 사이 SIGTERM
  T="$tmp/t-abort-$r"; mkdir -p "$T"
  if TMPDIR="$T" run_until_aborted "$tmp/bin-abort" "$QG/scripts/$r" "${args[@]}"; then
    assert_file_grep "$tmp/$r.out.yaml" 'reason"?: *"?aborted_before_completion' "${r} 중단: 중단이 abort 로 표시된다(degrade 먼저)"
    assert_eq "$(leftovers "$T" "$pre")" "0" "${r} 중단: 끝난 뒤 작업 폴더가 남지 않는다"
  else
    no "${r} 중단: timeout 바이너리가 없어 재지 못했다 — 이 검사는 건너뛴 것이 아니라 실패로 센다"
  fi

  # 4) 작업 폴더를 만들기 전에 끝나는 경로 — PROJECT_DIR 이 없다
  T="$tmp/t-early-$r"; mkdir -p "$T"
  eargs=("${args[@]}"); eargs[1]="$tmp/no-such-project"
  TMPDIR="$T" PATH="$tmp/bin-ok:$PATH" bash "$QG/scripts/$r" "${eargs[@]}" >/dev/null 2>"$tmp/early-$r.err"; erc=$?
  assert_eq "$erc" "0" "${r} 만들기 전 종료: 종료 코드는 지금과 같다(0)"
  assert_file_absent "$tmp/early-$r.err" 'unbound variable' "${r} 만들기 전 종료: trap 이 빈 작업 폴더 변수로 죽지 않는다"

  # 5) 호출한 쪽 환경의 SCRATCH 는 이 러너의 것이 아니다 — 만들기 전에 끝나도 그 폴더를 지우지 않는다
  V="$tmp/victim-$r"; mkdir -p "$V"; : > "$V/keep"
  assert_eq "$([ -f "$V/keep" ] && echo yes)" "yes" "${r} 물려받은 SCRATCH 전제: 지킬 폴더가 돌기 전에 있다"
  TMPDIR="$T" SCRATCH="$V" PATH="$tmp/bin-ok:$PATH" bash "$QG/scripts/$r" "${eargs[@]}" >/dev/null 2>&1
  assert_eq "$([ -f "$V/keep" ] && echo yes || echo no)" "yes" "${r} 물려받은 SCRATCH: 만들기 전에 끝나도 호출한 쪽의 폴더는 남는다"

  # 6) 작업 폴더를 만들지 못하는 경로 — TMPDIR 이 없는 폴더다
  TMPDIR="$tmp/no-such-tmp" PATH="$tmp/bin-ok:$PATH" bash "$QG/scripts/$r" "${args[@]}" >/dev/null 2>&1; erc=$?
  assert_eq "$erc" "0" "${r} 작업 폴더 생성 실패: 종료 코드는 0 이다(fail-open)"
  assert_file_grep "$tmp/$r.out.yaml" 'scratch(_dir)?_uncreatable' "${r} 작업 폴더 생성 실패: 산출물에 사유가 적힌다"

  # 7) degrade 기록도 쓰지 못하는 경로 — codex 가 도는 사이 산출물 폴더가 사라진다(디스크가 찬 경우와 같은 쓰기 실패).
  #    러너는 그래도 작업 폴더를 지운다. run_codex_reviewer.sh 는 runner_common.sh `_degrade_if_empty` 의
  #    「쓰지 못하면 exit 3」 계약도 지킨다 — artifact 러너의 trap 은 이 변경 전부터 종료 코드를 바꾸지 않아 종료 코드는 보지 않는다.
  T="$tmp/t-nowrite-$r"; mkdir -p "$T"; OD="$tmp/outdir-$r"; mkdir -p "$OD"
  nargs=("${args[@]}"); nargs[2]="$OD/out.yaml"
  TMPDIR="$T" SEEN_LOG="$tmp/seen-nowrite-$r" RMOUT_DIR="$OD" PATH="$tmp/bin-rmout:$PATH" bash "$QG/scripts/$r" "${nargs[@]}" >/dev/null 2>&1; erc=$?
  assert_file_grep "$tmp/seen-nowrite-$r" "^${pre}\." "${r} 산출물 못 씀: 작업 폴더가 만들어진 뒤에 산출물 폴더가 사라졌다(양성 짝)"
  assert_eq "$([ -d "$OD" ] && echo yes || echo no)" "no" "${r} 산출물 못 씀 전제: 산출물 폴더가 없다"
  assert_eq "$(leftovers "$T" "$pre")" "0" "${r} 산출물 못 씀: 끝난 뒤 작업 폴더가 남지 않는다"
  if [ "$r" = run_codex_reviewer.sh ]; then
    assert_eq "$erc" "3" "${r} 산출물 못 씀: 종료 코드는 3 이다(산출물이 없다는 것을 숨기지 않는다)"
  fi
done

# 8) artifact 러너의 프롬프트 생성이 실패하는 경로 — 작업 폴더를 지워도 생성기의 오류 줄은 남는다.
#    생성기 stderr 를 작업 폴더 안 파일로만 돌리면 지우기가 유일한 진단을 함께 지운다.
r=run_artifact_codex_reviewer.sh; pre=qg-art-codex
T="$tmp/t-promptfail"; mkdir -p "$T"
TMPDIR="$T" PATH="$tmp/bin-ok:$PATH" bash "$QG/scripts/$r" "$tmp/no-such-artifact.md" "$ROOT" "$tmp/promptfail.out.yaml" >/dev/null 2>"$tmp/promptfail.err"
assert_file_grep "$tmp/promptfail.out.yaml" 'prompt_build_failed' "${r} 프롬프트 생성 실패: 산출물에 사유가 적힌다"
assert_file_grep "$tmp/promptfail.err" 'artifact not found' "${r} 프롬프트 생성 실패: 생성기의 오류 줄이 stderr 에 보인다"
assert_eq "$(leftovers "$T" "$pre")" "0" "${r} 프롬프트 생성 실패: 끝난 뒤 작업 폴더가 남지 않는다"

finish

#!/usr/bin/env bash
# guards: plugins/quality-gates/scripts/run_codex_reviewer.sh plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh shared/docreview/scripts/run_docreview_codex_reviewer.sh
# codex 러너 셋은 사람이 `codex_profile` 을 적었을 때만 `codex exec` 에 `-p <이름>` 을 넘긴다.
# 안 적었으면 지금 인자 목록 그대로고, 어느 경우에도 추론 강도(-c model_reasoning_effort) 인자는 없다.
# codex 는 PATH 앞의 스텁이다(받은 인자를 한 줄씩 적고 빈 JSONL 로 끝난다 — 과금 · 네트워크 없음).
# Run (리포 루트에서): bash plugins/quality-gates/tests/test_codex_profile_arg.sh
set -u
[ "${1:-}" = "--emit-scanned" ] && { printf '%s\n' \
  plugins/quality-gates/scripts/run_codex_reviewer.sh \
  plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh \
  shared/docreview/scripts/run_docreview_codex_reviewer.sh; exit 0; }
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
QG="$ROOT/plugins/quality-gates"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT

# 이 머신의 실제 ~/.claude/devbrew.md 가 새지 않게 설정 폴더를 빈 폴더로 고정한다.
mkdir -p "$T/cfg-empty" "$T/cfg-deep" "$T/cfg-bad" "$T/bin" "$T/proj"
printf -- '---\ncodex_profile: deep\n---\n' > "$T/cfg-deep/devbrew.md"
printf -- '---\ncodex_profile: "unterminated\n---\n' > "$T/cfg-bad/devbrew.md"
export CLAUDE_CONFIG_DIR="$T/cfg-empty"
unset CLAUDE_PLUGIN_ROOT

cat > "$T/bin/codex" <<'STUB'
#!/usr/bin/env bash
cat >/dev/null
: > "$CODEX_ARGS_FILE"
for a in "$@"; do printf '%s\n' "$a" >> "$CODEX_ARGS_FILE"; done
exit 0
STUB
chmod +x "$T/bin/codex"

printf 'diff --git a/x b/x\n' > "$T/tiny.diff"
printf '아티팩트 fixture\n' > "$T/artifact.md"
PROFILE_MD="$QG/references/docreview-profiles/generic.md"

# run_runner <이름> <설정 폴더> — 러너를 돌려 $T/args.<이름> 에 codex 인자를, $T/err.<이름> 에 stderr 를 남긴다.
run_runner() {
  local name="$1" cfg="$2"
  rm -f "$T/args.$name"
  case "$name" in
    code)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$T/proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
    artifact)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$T/proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
    docreview)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_docreview_codex_reviewer.sh" "$PROFILE_MD" "$T/artifact.md" "$T/proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
  esac
  return 0
}

count_p() {  # count_p <파일> — 줄이 정확히 `-p` 인 개수
  grep -c -x -e '-p' "$1" 2>/dev/null || true
}

for name in code artifact docreview; do
  run_runner "$name" "$T/cfg-empty"
  [ -f "$T/args.$name" ] && ok "$name: 설정 없음 — codex 까지 닿았다(양성 짝)" || no "$name: codex 에 닿지 못했다 ($(head -c 300 "$T/err.$name"))"
  [ -f "$T/args.$name" ] || continue
  assert_eq "$(count_p "$T/args.$name")" "0" "$name: 설정 없음 — -p 가 없다"
  assert_file_absent "$T/args.$name" "model_reasoning_effort" "$name: 설정 없음 — 강도 인자가 없다"
  # model_tier.py 자신의 출처 안내(git 레포 밖 등)는 따로 나올 수 있다 — 러너의 사유 줄만 본다.
  assert_file_absent "$T/err.$name" "-p 없이 돈다" "$name: 설정 없음(rc 1) — 러너가 사유 줄을 내지 않는다(조용하다)"
  cp "$T/args.$name" "$T/base.$name"

  run_runner "$name" "$T/cfg-deep"
  [ -f "$T/args.$name" ] && ok "$name: codex_profile — codex 까지 닿았다(양성 짝)" || no "$name: codex 에 닿지 못했다"
  [ -f "$T/args.$name" ] || continue
  assert_eq "$(count_p "$T/args.$name")" "1" "$name: codex_profile: deep — -p 가 한 번"
  assert_eq "$(grep -x -A1 -e '-p' "$T/args.$name" | sed -n 2p)" "deep" "$name: -p 다음 인자가 deep"
  assert_file_absent "$T/args.$name" "model_reasoning_effort" "$name: codex_profile — 강도 인자가 없다"
  # -p deep 한 쌍을 빼면 설정 없을 때의 인자 목록과 같다.
  grep -v -x -e '-p' -e 'deep' "$T/args.$name" > "$T/stripped.$name"
  assert_eq "$(cat "$T/stripped.$name")" "$(cat "$T/base.$name")" "$name: -p deep 을 빼면 설정 없을 때와 같은 인자 목록"

  run_runner "$name" "$T/cfg-bad"
  [ -f "$T/args.$name" ] && ok "$name: 설정 읽기 실패 — codex 를 막지 않는다" || no "$name: 설정 읽기 실패가 codex 실행을 막았다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "0" "$name: 설정 읽기 실패 — -p 없이 돈다"
  # 바늘은 러너만 내는 글자다 — model_tier.py 의 오류 줄도 `codex_profile` 을 담아, 글자 하나로는 러너 줄이 없어도 통과한다.
  assert_file_grep "$T/err.$name" 'codex_profile 을 읽지 못해 -p 없이 돈다 \(3\)' "$name: 설정 읽기 실패 — 러너의 사유 줄(rc 3)이 stderr 에 있다"
done

# 정본 자리(shared/docreview/scripts/)에서 CLAUDE_PLUGIN_ROOT 없이 직접 돌면 model_tier.py 가 없다 —
# 그래도 -p 없이 돈다. 정본 자리엔 preamble 도 없어 codex 앞에서 멈출 수 있으니, 둘 다를 받는다.
rm -f "$T/args.canon"
PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.canon" CLAUDE_CONFIG_DIR="$T/cfg-deep" \
  /bin/bash "$ROOT/shared/docreview/scripts/run_docreview_codex_reviewer.sh" "$PROFILE_MD" "$T/artifact.md" "$T/proj" "$T/out.canon" >/dev/null 2>"$T/err.canon" || true
if [ -f "$T/args.canon" ]; then
  assert_eq "$(count_p "$T/args.canon")" "0" "정본 자리: 직접 돌면 -p 없이 돈다"
else
  ok "정본 자리: codex 앞에서 멈췄다(정본 자리엔 preamble 이 없다) — -p 를 넘길 길이 없다"
fi

# 모듈이 없는 설치본 모양(model_tier.py 를 뺀 사본) — 사유 한 줄 + codex 는 -p 없이 돈다.
mkdir -p "$T/proot"
cp -RL "$QG/scripts" "$T/proot/" && cp -RL "$QG/references" "$T/proot/" || exit 1
rm -f "$T/proot/scripts/model_tier.py"
printf '#!/usr/bin/env bash\nexit 0\n' > "$T/proot/scripts/discover-spec.sh"
for name in code artifact docreview; do
  rm -f "$T/args.nomod"
  case "$name" in
    code) set -- "$T/proot/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$T/proj" "$T/out.nomod" ;;
    artifact) set -- "$T/proot/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$T/proj" "$T/out.nomod" ;;
    docreview) set -- "$T/proot/scripts/run_docreview_codex_reviewer.sh" "$T/proot/references/docreview-profiles/generic.md" "$T/artifact.md" "$T/proj" "$T/out.nomod" ;;
  esac
  PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.nomod" CLAUDE_CONFIG_DIR="$T/cfg-deep" CLAUDE_PLUGIN_ROOT="$T/proot" \
    /bin/bash "$@" >/dev/null 2>"$T/err.nomod" || true
  [ -f "$T/args.nomod" ] && ok "$name: model_tier.py 없음 — codex 까지 닿았다(양성 짝)" || no "$name: model_tier.py 없음이 codex 를 막았다"
  [ -f "$T/args.nomod" ] && assert_eq "$(count_p "$T/args.nomod")" "0" "$name: model_tier.py 없음 — -p 없이 돈다"
  assert_file_grep "$T/err.nomod" 'codex_profile 을 읽지 못해 -p 없이 돈다 \(absent\)' "$name: model_tier.py 없음 — 러너의 사유 줄(absent)이 stderr 에 있다"
done

# model_tier.py 는 있는데 그 형제(해결자)가 빠진 사본 — 깨짐은 rc 3 이라 러너가 사유를 낸다.
# rc 1(값 없음)로 떨어지면 러너는 말없이 -p 를 뺀다(qg PR #411 리뷰).
mkdir -p "$T/sroot"
cp -RL "$QG/scripts" "$T/sroot/" && cp -RL "$QG/references" "$T/sroot/" || exit 1
rm -f "$T/sroot/scripts/repo_defaults.py"
printf '#!/usr/bin/env bash\nexit 0\n' > "$T/sroot/scripts/discover-spec.sh"
for name in code artifact docreview; do
  rm -f "$T/args.nosib"
  case "$name" in
    code) set -- "$T/sroot/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$T/proj" "$T/out.nosib" ;;
    artifact) set -- "$T/sroot/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$T/proj" "$T/out.nosib" ;;
    docreview) set -- "$T/sroot/scripts/run_docreview_codex_reviewer.sh" "$T/sroot/references/docreview-profiles/generic.md" "$T/artifact.md" "$T/proj" "$T/out.nosib" ;;
  esac
  PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.nosib" CLAUDE_CONFIG_DIR="$T/cfg-deep" CLAUDE_PLUGIN_ROOT="$T/sroot" \
    /bin/bash "$@" >/dev/null 2>"$T/err.nosib" || true
  [ -f "$T/args.nosib" ] && ok "$name: 해결자 없음 — codex 까지 닿았다(양성 짝)" || no "$name: 해결자 없음이 codex 를 막았다"
  [ -f "$T/args.nosib" ] && assert_eq "$(count_p "$T/args.nosib")" "0" "$name: 해결자 없음 — -p 없이 돈다"
  assert_file_grep "$T/err.nosib" 'codex_profile 을 읽지 못해 -p 없이 돈다 \(3\)' "$name: 해결자 없음 — 러너의 사유 줄(rc 3)이 stderr 에 있다"
done

finish

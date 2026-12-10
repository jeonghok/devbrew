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
mkdir -p "$T/cfg-empty" "$T/cfg-deep" "$T/cfg-bad" "$T/cfg-bad2" "$T/bin" "$T/proj" "$T/proj-nohead" "$T/proj-warn" "$T/ch-ok" "$T/proj-outside"
# proj-outside 가 git 레포 안이면(TMPDIR 가 레포 안 등) 아래 「레포 밖」 경우가 레포 안 경우를 잰다.
if git -C "$T/proj-outside" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  no "전제: proj-outside 가 git 레포 안이다 — 레포 밖 경우를 잴 수 없다 ($T)"
else
  ok "전제: proj-outside 는 git 레포 밖이다"
fi
# 실제 ~/.codex 가 새지 않게 codex 설정 폴더도 고정한다. 새 자리(<이름>.config.toml)가 있는 폴더가 기본이다.
export CODEX_HOME="$T/ch-ok"
: > "$T/ch-ok/deep.config.toml"
GIT_ID="-c user.name=t -c user.email=t@t -c commit.gpgsign=false"
# proj: 기본 브랜치(origin/HEAD)가 있는 레포. proj-nohead: 없는 레포.
git -C "$T/proj" init -q && git -C "$T/proj" $GIT_ID commit -q --allow-empty -m init || exit 1
git -C "$T/proj" update-ref refs/remotes/origin/main HEAD || exit 1
git -C "$T/proj" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main || exit 1
git -C "$T/proj-nohead" init -q && git -C "$T/proj-nohead" $GIT_ID commit -q --allow-empty -m init || exit 1
# proj-warn: 기본 브랜치에 레포 설정 파일이 있고(읽었다) codex_profile 과 상관없는 경고(parallel_default)만 낸다.
git -C "$T/proj-warn" init -q || exit 1
printf -- '---\nparallel_default: x\n---\n' > "$T/proj-warn/.devbrew.md"
git -C "$T/proj-warn" add .devbrew.md && git -C "$T/proj-warn" $GIT_ID commit -q -m init || exit 1
git -C "$T/proj-warn" update-ref refs/remotes/origin/main HEAD || exit 1
git -C "$T/proj-warn" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main || exit 1
printf -- '---\ncodex_profile: deep\n---\n' > "$T/cfg-deep/devbrew.md"
printf -- '---\ncodex_profile: "unterminated\n---\n' > "$T/cfg-bad/devbrew.md"
printf -- '---\nmodel_top: zz\neffort_top: qq\n---\n' > "$T/cfg-bad2/devbrew.md"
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

# run_runner <이름> <설정 폴더> [프로젝트 폴더] — 러너를 돌려 $T/args.<이름> 에 codex 인자를, $T/err.<이름> 에 stderr 를 남긴다.
run_runner() {
  local name="$1" cfg="$2" proj="${3:-$T/proj}"
  rm -f "$T/args.$name"
  case "$name" in
    code)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
    artifact)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
    docreview)
      PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.$name" CLAUDE_CONFIG_DIR="$cfg" \
        /bin/bash "$QG/scripts/run_docreview_codex_reviewer.sh" "$PROFILE_MD" "$T/artifact.md" "$proj" "$T/out.$name" >/dev/null 2>"$T/err.$name" || true ;;
  esac
  return 0
}

count_p() {  # count_p <파일> — 줄이 정확히 `-p` 인 개수
  grep -c -x -e '-p' "$1" 2>/dev/null || true
}

tag_of() { case "$1" in code) echo 'quality-gates' ;; artifact) echo 'quality-gates artifact' ;; docreview) echo 'docreview' ;; esac; }
for name in code artifact docreview; do
  tag="$(tag_of "$name")"
  run_runner "$name" "$T/cfg-empty"
  [ -f "$T/args.$name" ] && ok "$name: 설정 없음 — codex 까지 닿았다(양성 짝)" || no "$name: codex 에 닿지 못했다 ($(head -c 300 "$T/err.$name"))"
  [ -f "$T/args.$name" ] || continue
  assert_eq "$(count_p "$T/args.$name")" "0" "$name: 설정 없음 — -p 가 없다"
  assert_file_absent "$T/args.$name" "model_reasoning_effort" "$name: 설정 없음 — 강도 인자가 없다"
  # model_tier.py 자신의 출처 안내(git 레포 밖 등)는 따로 나올 수 있다 — 러너의 사유 줄만 본다.
  assert_file_absent "$T/err.$name" "-p 없이 돈다" "$name: 설정 없음(rc 1) — 러너가 사유 줄을 내지 않는다(조용하다)"
  assert_file_absent "$T/err.$name" "codex_profile" "$name: 설정 없음 — stderr 에 codex_profile 이 없다"
  assert_file_absent "$T/err.$name" "값의 출처" "$name: 설정 없음 — 해결자의 출처 줄이 새지 않는다"
  cp "$T/args.$name" "$T/base.$name"

  run_runner "$name" "$T/cfg-deep"
  [ -f "$T/args.$name" ] && ok "$name: codex_profile — codex 까지 닿았다(양성 짝)" || no "$name: codex 에 닿지 못했다"
  [ -f "$T/args.$name" ] || continue
  assert_eq "$(count_p "$T/args.$name")" "1" "$name: codex_profile: deep — -p 가 한 번"
  assert_eq "$(grep -x -A1 -e '-p' "$T/args.$name" | sed -n 2p)" "deep" "$name: -p 다음 인자가 deep"
  assert_file_absent "$T/err.$name" "codex_profile" "$name: codex_profile 이 먹으면 조용하다(codex_profile 줄 없음)"
  assert_file_absent "$T/err.$name" "값의 출처" "$name: codex_profile 이 먹으면 조용하다(출처 줄 없음)"
  assert_file_absent "$T/args.$name" "model_reasoning_effort" "$name: codex_profile — 강도 인자가 없다"
  # -p deep 한 쌍을 빼면 설정 없을 때의 인자 목록과 같다.
  grep -v -x -e '-p' -e 'deep' "$T/args.$name" > "$T/stripped.$name"
  assert_eq "$(cat "$T/stripped.$name")" "$(cat "$T/base.$name")" "$name: -p deep 을 빼면 설정 없을 때와 같은 인자 목록"

  run_runner "$name" "$T/cfg-bad"
  [ -f "$T/args.$name" ] && ok "$name: 설정 읽기 실패 — codex 를 막지 않는다" || no "$name: 설정 읽기 실패가 codex 실행을 막았다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "0" "$name: 설정 읽기 실패 — -p 없이 돈다"
  assert_eq "$(grep -c codex_profile "$T/err.$name")" "1" "$name: 설정 읽기 실패 — codex_profile 줄이 정확히 한 줄(해결자 줄이 따로 새지 않는다)"
  assert_eq "$(grep codex_profile "$T/err.$name" | grep -c -e "^\[$tag\] codex_profile 을 읽지 못해 -p 없이 돈다 — .*따옴표가 닫히지 않았다")" "1" "$name: 설정 읽기 실패 — 러너의 사유 줄이 해결자의 사유를 담는다"

  run_runner "$name" "$T/cfg-bad2"
  assert_eq "$(grep -c codex_profile "$T/err.$name")" "1" "$name: 값 오류 둘 — codex_profile 줄이 정확히 한 줄"
  assert_eq "$(grep codex_profile "$T/err.$name" | grep -c -e 'model_top.* · .*effort_top\|effort_top.* · .*model_top')" "1" "$name: 값 오류 둘 — 한 줄에 둘 다 · ' · ' 로 이어진다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "0" "$name: 값 오류 둘 — -p 가 없다"

  run_runner "$name" "$T/cfg-empty" "$T/proj-nohead"
  assert_eq "$(grep -c codex_profile "$T/err.$name")" "1" "$name: 기본 브랜치 없음 — codex_profile 줄이 한 줄(D1.1)"
  assert_eq "$(grep codex_profile "$T/err.$name" | grep -c -e "^\[$tag\] codex_profile 을 레포 설정에서 읽지 못했을 수 있어 -p 없이 돈다 — .*기본 브랜치를 알 수 없어")" "1" "$name: 기본 브랜치 없음 — 해결자 알림 줄"
  assert_file_absent "$T/err.$name" "값의 출처" "$name: 기본 브랜치 없음 — 출처 줄은 뗀다"

  # 레포 설정 파일을 읽었고 codex_profile 과 상관없는 경고만 있으면 「레포 설정에서 읽지 못했을 수 있어」 는 거짓이다.
  run_runner "$name" "$T/cfg-empty" "$T/proj-warn"
  [ -f "$T/args.$name" ] && ok "$name: 상관없는 경고 — codex 까지 닿았다(양성 짝)" || no "$name: 상관없는 경고 — codex 에 닿지 못했다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "0" "$name: 상관없는 경고 — -p 가 없다"
  assert_eq "$(grep -c codex_profile "$T/err.$name")" "0" "$name: 상관없는 경고 — codex_profile 줄이 없다(레포 설정 파일은 읽었다)"

  # 레포 밖에는 놓칠 레포 설정이 없다 — 적지 않았으면 「레포 설정에서 읽지 못했을 수 있어」 줄을 내지 않는다.
  run_runner "$name" "$T/cfg-empty" "$T/proj-outside"
  [ -f "$T/args.$name" ] && ok "$name: 레포 밖 · 설정 없음 — codex 까지 닿았다(양성 짝)" || no "$name: 레포 밖 · 설정 없음 — codex 에 닿지 못했다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "0" "$name: 레포 밖 · 설정 없음 — -p 가 없다"
  assert_eq "$(grep -c codex_profile "$T/err.$name")" "0" "$name: 레포 밖 · 설정 없음 — codex_profile 줄이 없다(놓칠 레포 설정이 없다)"
  run_runner "$name" "$T/cfg-deep" "$T/proj-outside"
  [ -f "$T/args.$name" ] && ok "$name: 레포 밖 · 사용자 설정 codex_profile — codex 까지 닿았다(양성 짝)" || no "$name: 레포 밖 · 사용자 설정 codex_profile — codex 에 닿지 못했다"
  [ -f "$T/args.$name" ] && assert_eq "$(count_p "$T/args.$name")" "1" "$name: 레포 밖 · 사용자 설정 codex_profile — -p 가 한 번(사용자 층은 레포 밖에서도 먹는다)"
  [ -f "$T/args.$name" ] && assert_eq "$(grep -x -A1 -e '-p' "$T/args.$name" | sed -n 2p)" "deep" "$name: 레포 밖 · 사용자 설정 codex_profile — -p 다음 인자가 deep"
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
  assert_file_grep "$T/err.nomod" 'codex_profile 을 읽지 못해 -p 없이 돈다 — model_tier.py 없음' "$name: model_tier.py 없음 — 러너의 사유 줄이 stderr 에 있다"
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
  assert_file_grep "$T/err.nosib" 'codex_profile 을 읽지 못해 -p 없이 돈다 — .*플러그인을 다시 설치하면 고쳐진다' "$name: 해결자 없음 — 러너의 사유 줄이 고치는 길을 담는다"
done
# 양성 짝: 같은 sroot 에 해결자를 되돌리면 -p deep 이 돌아온다.
cp -L "$QG/scripts/repo_defaults.py" "$T/sroot/scripts/" || exit 1
rm -f "$T/args.nosib"
PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.nosib" CLAUDE_CONFIG_DIR="$T/cfg-deep" CLAUDE_PLUGIN_ROOT="$T/sroot" \
  /bin/bash "$T/sroot/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$T/proj" "$T/out.nosib" >/dev/null 2>"$T/err.nosib" || true
assert_eq "$(count_p "$T/args.nosib")" "1" "해결자 되돌림 — -p 가 한 번(양성 짝)"
assert_eq "$(grep -x -A1 -e '-p' "$T/args.nosib" | sed -n 2p)" "deep" "해결자 되돌림 — -p 다음 인자가 deep"

# runner_common.sh 가 빠진 사본 — 문서 비평 러너가 사유 한 줄을 내고 -p 없이 돈다.
mkdir -p "$T/aroot"
cp -RL "$QG/scripts" "$T/aroot/" && cp -RL "$QG/references" "$T/aroot/" || exit 1
rm -f "$T/aroot/scripts/runner_common.sh"
printf '#!/usr/bin/env bash\nexit 0\n' > "$T/aroot/scripts/discover-spec.sh"
rm -f "$T/args.norc"
PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.norc" CLAUDE_CONFIG_DIR="$T/cfg-deep" CLAUDE_PLUGIN_ROOT="$T/aroot" \
  /bin/bash "$T/aroot/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$T/proj" "$T/out.norc" >/dev/null 2>"$T/err.norc" || true
[ -f "$T/args.norc" ] && ok "artifact: runner_common 없음 — codex 까지 닿았다(양성 짝)" || no "artifact: runner_common 없음이 codex 를 막았다"
[ -f "$T/args.norc" ] && assert_eq "$(count_p "$T/args.norc")" "0" "artifact: runner_common 없음 — -p 없이 돈다"
assert_file_grep "$T/err.norc" '^\[quality-gates artifact\] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음$' "artifact: runner_common 없음 — 사유 줄이 stderr 에 한 줄로 있다"
assert_eq "$(grep -c codex_profile "$T/err.norc")" "1" "artifact: runner_common 없음 — codex_profile 줄이 정확히 한 줄"
# runner_common.sh 가 있어도 싣지 못하면(문법 오류) 같은 사유 한 줄을 내고 -p 없이 돈다.
printf 'codex_profile_name() { echo deep; }\nif then fi\n' > "$T/aroot/scripts/runner_common.sh"
rm -f "$T/args.norc"
PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.norc" CLAUDE_CONFIG_DIR="$T/cfg-deep" CLAUDE_PLUGIN_ROOT="$T/aroot" \
  /bin/bash "$T/aroot/scripts/run_artifact_codex_reviewer.sh" "$T/artifact.md" "$T/proj" "$T/out.norc" >/dev/null 2>"$T/err.norc" || true
[ -f "$T/args.norc" ] && ok "artifact: runner_common 문법 오류 — codex 까지 닿았다(양성 짝)" || no "artifact: runner_common 문법 오류가 codex 를 막았다"
[ -f "$T/args.norc" ] && assert_eq "$(count_p "$T/args.norc")" "0" "artifact: runner_common 문법 오류 — -p 없이 돈다"
assert_eq "$(grep -c -x -e '\[quality-gates artifact\] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음' "$T/err.norc")" "1" "artifact: runner_common 문법 오류 — 같은 사유 줄이 한 번"
assert_eq "$(grep -c codex_profile "$T/err.norc")" "1" "artifact: runner_common 문법 오류 — codex_profile 줄이 정확히 한 줄"

# 프로필 자리(code 러너 하나, codex_profile: deep) — 폴더마다 -p 와 stderr 의 codex_profile 줄이 달라진다.
# run_ch <표시 이름> <env 인자...> — env 인자(CODEX_HOME · HOME 등)를 얹어 code 러너를 돈다.
mk_ch() { mkdir -p "$T/$1"; }
mk_ch ch-legacy; printf '[profiles.deep]\nmodel = "x"\n' > "$T/ch-legacy/config.toml"; : > "$T/ch-legacy/deep.config.toml"
mk_ch ch-quoted; printf '  [profiles."deep"]  # c\n' > "$T/ch-quoted/config.toml"
mk_ch ch-missing
mk_ch ch-other; printf '[profiles.other]\n[profiles.deeper]\n[profiles.deep.x]\n' > "$T/ch-other/config.toml"; : > "$T/ch-other/deep.config.toml"
mk_ch ch-top; printf 'profile = "deep"\n' > "$T/ch-top/config.toml"; : > "$T/ch-top/deep.config.toml"
mk_ch home/.codex; : > "$T/home/.codex/deep.config.toml"
run_ch() {  # run_ch <표시 이름> <env 인자...> — code 러너를 cfg-deep 으로
  local label="$1"; shift
  rm -f "$T/args.code"
  env "$@" PATH="$T/bin:$PATH" CODEX_ARGS_FILE="$T/args.code" CLAUDE_CONFIG_DIR="$T/cfg-deep" \
    /bin/bash "$QG/scripts/run_codex_reviewer.sh" "$T/tiny.diff" "$T/proj" "$T/out.code" >/dev/null 2>"$T/err.code" || true
  [ -f "$T/args.code" ] && ok "$label: codex 까지 닿았다" || no "$label: codex 에 닿지 못했다"
}
LEG='codex_profile deep 이 config.toml 의 옛 칸에 있어 -p 없이 돈다 — codex 를 deep.config.toml 을 읽는 판\(0\.172 이상\)으로 올리고, 설정을 '
run_ch ch-legacy CODEX_HOME="$T/ch-legacy"
assert_eq "$(count_p "$T/args.code")" "0" "ch-legacy: 옛 표 — -p 없음"
assert_file_grep "$T/err.code" "^\[quality-gates\] ${LEG}$T/ch-legacy/deep.config.toml 로 옮긴 뒤 옛 칸을 지운다\$" "ch-legacy: 옛 표 글 그대로"
assert_eq "$(grep -c codex_profile "$T/err.code")" "1" "ch-legacy: codex_profile 줄 한 줄"
run_ch ch-quoted CODEX_HOME="$T/ch-quoted"
assert_eq "$(count_p "$T/args.code")" "0" "ch-quoted: 따옴표 · 들여쓰기 · 주석이 붙은 옛 표 — -p 없음"
assert_file_grep "$T/err.code" "^\[quality-gates\] ${LEG}$T/ch-quoted/deep.config.toml 로 옮긴 뒤 옛 칸을 지운다\$" "ch-quoted: 옛 표 글"
run_ch ch-missing CODEX_HOME="$T/ch-missing"
assert_eq "$(count_p "$T/args.code")" "1" "ch-missing: 새 자리 파일이 없어도 -p 는 간다"
assert_file_grep "$T/err.code" "^\[quality-gates\] codex_profile deep 이 codex 설정에 없어 codex 기본 설정으로 돈다 — $T/ch-missing/deep.config.toml 을 만든다\$" "ch-missing: 새 자리 없음 글 그대로"
run_ch ch-ok CODEX_HOME="$T/ch-ok"
assert_eq "$(count_p "$T/args.code")" "1" "ch-ok: -p 한 번"
assert_file_absent "$T/err.code" "codex_profile" "ch-ok: 조용하다"
run_ch ch-other CODEX_HOME="$T/ch-other"
assert_eq "$(count_p "$T/args.code")" "1" "ch-other: 다른 이름의 옛 표는 상관없다 — -p 한 번"
assert_file_absent "$T/err.code" "codex_profile" "ch-other: 조용하다"
run_ch ch-top CODEX_HOME="$T/ch-top"
assert_eq "$(count_p "$T/args.code")" "1" "ch-top: 맨 위 profile = 줄은 보지 않는다(D12) — -p 한 번"
assert_file_absent "$T/err.code" "codex_profile" "ch-top: 조용하다"
run_ch ch-env1 CODEX_HOME="" HOME="$T/home"
assert_eq "$(count_p "$T/args.code")" "1" "ch-env ①: CODEX_HOME 이 비면 \$HOME/.codex — -p 한 번"
assert_file_absent "$T/err.code" "codex_profile" "ch-env ①: 조용하다"
mkdir -p "$T/home2/.codex"
run_ch ch-env1b CODEX_HOME="" HOME="$T/home2"
assert_eq "$(count_p "$T/args.code")" "1" "ch-env ①짝: CODEX_HOME 이 비고 \$HOME/.codex 에 파일이 없어도 -p 한 번"
assert_file_grep "$T/err.code" "^\[quality-gates\] codex_profile deep 이 codex 설정에 없어 codex 기본 설정으로 돈다 — $T/home2/.codex/deep.config.toml 을 만든다\$" "ch-env ①짝: \$HOME/.codex 를 확인한다 — 새 자리 없음 글"
run_ch ch-env2 -u CODEX_HOME -u HOME
assert_eq "$(count_p "$T/args.code")" "1" "ch-env ②: 폴더를 못 정하면 확인 없이 -p 한 번"
assert_file_absent "$T/err.code" "codex_profile" "ch-env ②: 조용하다"

finish

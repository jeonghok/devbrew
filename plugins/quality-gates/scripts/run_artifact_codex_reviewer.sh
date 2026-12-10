#!/usr/bin/env bash
# run_artifact_codex_reviewer.sh — independent codex artifact-review subprocess.
#
# **처분** — consumer=plugins/quality-gates/scripts/synthesize_artifact_findings.py · fail-open · disclosure=banner
#
# fail-open 인 이유: 산출물(`codex.yaml`)은 artifact-critique/SKILL.md 가
# `synthesize_artifact_findings.py --findings critic.yaml [--findings codex.yaml]`로
# 직접 넘긴다(같은 플러그인 .py). codex가 죽으면(`codex_failed: true`) codex.yaml은
# 병합에서 **제외**되고 등급 모듈로 모델을 고르는(센 바닥) critic 단독으로 계속된다 — "degraded,
# codex 없이 비평자만으로 비평" 배너로 공시할 뿐 이 축의 주 판정자(critic)를 막지 않는다.
#
# Mirrors run_codex_reviewer.sh: build prompt (file-path only) -> codex exec -
# -s read-only --json < "$PROMPT" (stdin) -> extract fenced findings YAML. Any failure
# writes a `codex_failed: true` degrade meta to OUT (graceful, C7). No writes to
# the working tree (Layer-3 read-only sandbox).
#
# Contract (리뷰 라운드 2, A1): exit 0 on success and on every failure above —
# with ONE exception. If OUT itself cannot be written (missing directory,
# permissions, RO mount), no degrade meta is possible either; the script prints
# a loud stderr diagnostic and exits **3** instead. On rc == 3 the CALLER MUST
# delete OUT before reading it — a prior round's stale YAML (possibly carrying
# a false-positive `codex_failed: false`) would otherwise sit untouched and be
# read as this round's codex verdict. Same contract as the shared document-review
# runner (`run_docreview_codex_reviewer.sh`); artifact-critique/SKILL.md documents
# the caller-side rc==3 → rm -f obligation for this runner.
#
# Usage: run_artifact_codex_reviewer.sh <artifact_path> <project_dir> <output_yaml_path>
set -u

ARTIFACT="${1:-}"
PROJECT_DIR="${2:-}"
OUT="${3:-}"

# CLAUDE_PLUGIN_ROOT는 훅 실행에만 주입된다 — 스킬의 bash 블록에는 오지 않는다.
# fallback 없이 참조하면 `set -u` 아래에서 codex에 **도달하기 전에** 즉사하고,
# 산출물은 `aborted_before_completion` 이 되어 모델 다양성이 매번 0이 된다.
# 형제 `run_docreview_codex_reviewer.sh`와 같은 철자를 쓴다(세 번째 철자 발명 금지).
PLUGIN_ROOT="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"

# ── B2 (qg 2026-08-13 whole-branch 리뷰): 인자 검사를 두 축으로 가른다 ─────────
# 이전 코드는 PROJECT_DIR·OUT 을 한 조건으로 묶고 `emit_fail` 이 `${OUT:-/dev/stdout}`
# 로 썼다. 그 분기는 아래 guarded truncate 보다 **앞**이라 exit 3 계약 밖이었고,
# `set -u` 만 걸린 이 스크립트에서는 리다이렉트 실패가 종료 상태조차 바꾸지 않아
# **exit 0 + 이전 라운드 YAML 잔존**이 됐다 — `codex_failed: false` 를 단 stale 이
# 이번 라운드의 clean 판정으로 읽힌다(indeterminate ≠ clean 위반).
#
# 두 축은 성질이 다르다. OUT 이 없으면 degrade 를 쓸 곳 **자체가 없으므로** 형제
# 러너처럼 usage(exit 2)로 죽고, PROJECT_DIR 부재는 seed 뒤로 내린다(아래).
if [ -z "$OUT" ]; then
  echo "[quality-gates] usage: run_artifact_codex_reviewer.sh <artifact> <project_dir> <output>" >&2
  exit 2
fi

emit_fail() { # <reason> — 리다이렉트 실패를 삼키지 않는다 (형제 write_failclosed 와 동형)
  { printf 'codex_failed: true\n'; printf 'reason: %s\n' "$1"; } > "$OUT" || {
    echo "[quality-gates] fail-closed 기록 실패: $OUT ($1)" >&2
    return 1
  }
}

# ── R1 (Task 20b 리뷰 라운드 1): 절대화는 cd 전에 ────────────────────────────
# 상대 경로를 호출 cwd 기준으로 절대화한다 — 아래 `cd "$PROJECT_DIR"` 이후에는
# project_dir 기준으로 조용히 재해석된다. 이전 순서는 truncate가 cd *이전* cwd로
# OUT을 열고, EXIT 트랩의 `-s` 검사는 (트랩이 cd 이후에 발동하면) 같은 상대경로를
# cd *이후* cwd로 다시 해석해 **서로 다른 파일**을 본다 — 가드가 호출자가 보는
# 파일이 아닌 엉뚱한 곳을 지키는 셈이라 사실상 아무것도 지키지 못했다(리뷰 R1).
# 형제 러너 run_docreview_codex_reviewer.sh 는 cd 전에 이 절대화를
# 한다 — 이 러너에는 없었다.
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT" ;; esac
case "$ARTIFACT" in /*) ;; *) ARTIFACT="$PWD/$ARTIFACT" ;; esac

# ── stale 재사용 봉쇄 (Task 20b, 리뷰 R2로 강화) ─────────────────────────────
# 형제 러너(run_codex_reviewer.sh)가 가진 계약이 이 러너에는 백포트되지 않았다.
# 아래의 명시적 emit_fail 분기들은 각자 자기 실패를 정확히 기록하지만, 그 분기
# *자체*에 도달하지 못하고 죽는 경로(예: `CLAUDE_PLUGIN_ROOT` 미설정으로 인한
# `set -u` abort)는 아무것도 잡지 못했다. 그 경로에서는 이전 라운드의 YAML이
# **양성 `codex_failed: false` 표식과 함께 그대로** 남아 이번 라운드의 clean
# 판정으로 읽혔다(indeterminate ≠ clean 위반. 부재가 아니라 stale이 이번 결과로
# 제시되는 형태). 종료 코드로 판정하지 않는다: 이 스크립트의 계약은 (헤더의
# exit 3 예외를 뺀 나머지 모든 경로에서) "항상 exit 0 + 항상 YAML"이고, bash
# 3.2.57은 `set -u` abort 시 EXIT 트랩에 `$?`를 0으로 넘긴다. 신호는 산출물뿐이다.
# 그래서 시작 시 truncate하고, 비어 있으면 degrade로 채운다.
#
# **R2 (리뷰 라운드 1)**: truncate 자체가 실패할 수 있다(산출물 경로가 읽기전용
# 등) — 이전 코드(`[ -n "$OUT" ] && : > "$OUT"`)는 그 실패를 확인하지 않았다.
# truncate가 조용히 실패하면 이후 모든 쓰기 시도(emit_fail·추출기 리다이렉트)도
# 같은 이유로 실패해, 결국 이전 라운드의 stale YAML — 양성 `codex_failed: false`
# 포함 — 이 그대로 남는다(컨트롤러 재현: 읽기전용 기존 산출물 → stderr에 Permission
# denied, 파일 불변). 그래서 truncate조차 못 하면 degrade도 쓸 수 없다는 뜻이므로,
# loud stderr + exit 3으로 죽는다(exit 0으로 조용히 "성공"한 척하지 않는다).
: > "$OUT" 2>/dev/null || {
  echo "[quality-gates] 산출물 경로에 쓸 수 없다: $OUT" >&2
  exit 3
}
_degrade_if_empty() {
  [ -n "$OUT" ] && [ ! -s "$OUT" ] || return 0
  emit_fail "aborted_before_completion"
  echo "[quality-gates] codex 아티팩트 리뷰가 완료 전에 중단됨 — degrade 기록(stale 재사용 방지)" >&2
}
trap '_degrade_if_empty' EXIT

# B2: PROJECT_DIR 판정은 위 seed(guarded truncate) **뒤**다 — 이 지점부터는 어떤
# 조기 종료도 fail-closed 산출물을 남기고, 쓰기 실패는 exit 3 으로 올라간다.
if [ -z "$PROJECT_DIR" ]; then
  emit_fail "missing_args" || exit 3
  exit 0
fi

cd "$PROJECT_DIR" 2>/dev/null || { emit_fail "project_dir_unreachable" || exit 3; exit 0; }

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/qg-art-codex.XXXXXX")" || { emit_fail "scratch_uncreatable" || exit 3; exit 0; }
# 작업 폴더를 만든 뒤에 트랩을 다시 건다 — 끝날 때 지운다(#392). 대입보다 먼저 걸면 mktemp 실패 때 `rm -rf ""` 가 돈다.
trap '_degrade_if_empty; rm -rf -- "$SCRATCH" || echo "[quality-gates] 작업 폴더를 지우지 못했다: $SCRATCH" >&2' EXIT
PROMPT="$SCRATCH/prompt.md"
JSONL="$SCRATCH/codex.jsonl"
ERR="$SCRATCH/codex.stderr"

# 생성기 stderr 는 돌리지 않는다 — 작업 폴더 안 파일로 돌리면 끝의 지우기가 유일한 진단을 함께 지운다.
if ! python3 "${PLUGIN_ROOT}/scripts/build_artifact_codex_prompt.py" "$ARTIFACT" > "$PROMPT"; then
  emit_fail "prompt_build_failed"
  exit 0
fi

# codex_profile — 사람이 설정에 적었을 때만 `-p <이름>` 으로 넘긴다(정본: runner_common.sh 의 codex_profile_name).
# 이 러너는 자기 `_degrade_if_empty` 가 있어 runner_common.sh 를 서브셸에서만 싣는다 — 이름 충돌 없음.
# 못 싣거나 못 읽으면 -p 없이 돈다(codex 실행을 막지 않는다).
# 파일이 없거나, 있어도 싣지 못하면(문법 오류 · 못 읽음) 같은 사유 한 줄을 낸다.
# `2>/dev/null` 은 `.` 에만 둬서 codex_profile_name 의 사유 줄은 그대로 새어 나온다.
_NO_RUNNER_COMMON="[quality-gates artifact] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음"
profile_args=()
_PROFILE_NAME=""
if [ -f "$PLUGIN_ROOT/scripts/runner_common.sh" ]; then
  _PROFILE_NAME="$( . "$PLUGIN_ROOT/scripts/runner_common.sh" 2>/dev/null || { printf '%s\n' "$_NO_RUNNER_COMMON" >&2; exit 1; }
                    codex_profile_name "quality-gates artifact" "$PLUGIN_ROOT" "$PROJECT_DIR" )" || _PROFILE_NAME=""
else
  printf '%s\n' "$_NO_RUNNER_COMMON" >&2
fi
if [ -n "$_PROFILE_NAME" ]; then
  profile_args=(-p "$_PROFILE_NAME")
fi

# 추론 강도는 핀하지 않는다 — 사용자 codex 설정이 지배한다. 하니스가 medium을 박으면
# high/xhigh 사용자가 조용히 하향되고, 그 하향이 별-모델 적발력을 정확히 깎는다.
# 샌드박스(-s read-only)·작업디렉토리 핀(-C)·파싱 계약(--json)은 load-bearing이라 유지.
#
# 웹 posture를 **명시한다.** 미지정은 codex 기본값(`web_search = "cached"`)에 맡기는
# 것이라 "이 호출부는 웹을 쓰지 않는다"가 어디에도 적혀 있지 않게 된다. 산출물 비평은
# 외부 근거가 필요 없고, 외부 조회가 결과를 비결정적으로 만든다. kill switch가 없는
# 이유: 이미 OFF라 끌 것이 없다(죽은 스위치를 만들지 않는다, AC21).
EXIT_CODE=0
codex exec - \
    -C "$PROJECT_DIR" \
    -s read-only \
    ${profile_args[@]+"${profile_args[@]}"} \
    -c 'project_doc_max_bytes=0' \
    -c 'tools.web_search=false' \
    -c 'web_search="disabled"' \
    --json \
    < "$PROMPT" \
    > "$JSONL" \
    2>"$ERR" || EXIT_CODE=$?

REASON=""
[ "$EXIT_CODE" -ne 0 ] && REASON=exit_nonzero

if ! python3 "${PLUGIN_ROOT}/scripts/extract_codex_artifact_yaml.py" \
    --stderr-file "$ERR" \
    --meta-override-exit-code "$EXIT_CODE" \
    --meta-override-reason "$REASON" \
    < "$JSONL" > "$OUT" || [ ! -s "$OUT" ]; then
  # F-D: the terminal extract was the one step not guarded like the
  # `build_artifact_codex_prompt.py` prompt build above.
  # extract_codex_artifact_yaml.py normally exits 0 with either findings
  # or `codex_failed: true`, but an UNHANDLED crash (python3 unavailable, plugin-root
  # issue) truncates OUT to empty via `> "$OUT"`, which the SKILL would read as
  # codex-succeeded-with-no-findings -> a silently dropped reviewer (no C7 degrade,
  # no sources_failed++). Force codex_failed so the loss is loud + counted.
  emit_fail "extract_failed"
fi
exit 0

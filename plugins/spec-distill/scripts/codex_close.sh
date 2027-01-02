#!/usr/bin/env bash
# codex_close.sh [--now] <PAYLOAD 절대경로> — 이 세션이 brief 리뷰에 띄운 codex 창을 닫는다. --now 는 답을 기다리지 않는다.
# 닫기의 판결(`codex-review: …`)과 `codex rc=<n>` 은 표준 출력에 나오고, 닫지 못했어도 0 으로 끝난다.
# 실행 폴더를 찾지 못하면 1, 인자가 틀리면 2 로 끝난다. 환경에 harness_sid · ROOT · STATE_DIR 이 있으면 그 값을 먼저 쓴다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
now=""
case "$#:${1:-}" in 1:--now) set -- ;; 2:--now) now=--now; shift ;; esac
[ "$#" -eq 1 ] || { echo "[spec-distill] codex 창 닫기 인자 오류 — codex_close.sh [--now] <PAYLOAD 절대경로> 로 다시 불러라." >&2; exit 2; }
PAYLOAD="$1"
harness_sid="${harness_sid:-$(python3 "$SD/scripts/state_path.py" session-id || true)}"
DOC_DIR="$(dirname "${PAYLOAD:-}")"
while [ ! -d "$DOC_DIR" ]; do DOC_DIR="$(dirname "$DOC_DIR")"; done   # 문서의 폴더가 지워졌으면 남아 있는 위 폴더의 레포에서 찾는다
ROOT="${ROOT:-$(PAYLOAD="$DOC_DIR/x"; python3 "$SD/scripts/state_path.py" state-root-for "$PAYLOAD" || true)}"
STATE_DIR="${STATE_DIR:-$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${PAYLOAD:-}" || true)}"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$STATE_DIR" ] || { echo "[spec-distill] codex 의 실행 폴더를 찾지 못했다 — PAYLOAD='${PAYLOAD:-}'" >&2; exit 1; }
[ -d "$(dirname "$PAYLOAD")" ] || [ -d "$STATE_DIR/codex" ] || { echo "[spec-distill] 문서의 폴더가 지워졌고 codex 의 실행 폴더도 찾지 못했다 — 이 리뷰의 창(codex-review-…)이 남아 있을 수 있다. 문서가 살던 레포에서 다시 돌린다" >&2; exit 1; }
TOP="$(git -C "$DOC_DIR" rev-parse --show-toplevel 2>/dev/null)" || TOP="$DOC_DIR"
( cd "$TOP" && python3 -I -X utf8 "$SD/scripts/codex_review.py" close ${now:+--now} --run-dir "$STATE_DIR/codex" --session "$harness_sid" ) || echo "codex rc=$?"

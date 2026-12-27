#!/usr/bin/env bash
# artifact_round.sh — 문서 비평(skills/artifact-critique/SKILL.md)의 라운드에서 쓰는 셸.
#
#   open         --session <id> --target <T>
#   codex-start  --session <id> --target <T> --round <R>    표준 입력: 첫 줄은 리뷰할 문서의 경로, 그 뒤는 첫 글의 나머지
#   codex-wait   --session <id> --target <T> --round <R>
#   merge        --session <id> --target <T> --round <R> --critics <k> [--codex]
#   response     --session <id> --target <T> --round <R>    표준 입력: 반박자 응답 전체
#   verdicts     --session <id> --target <T> --round <R>    표준 입력: 응답 안의 YAML 블록 본문
#   synth        --session <id> --target <T> --round <R>
#   codex-close  --session <id> [--now]
#   finish       --session <id>                             끝 표시 artifact-critique/finished (UTC 시각 한 줄)
#
# 어디서 불러도 작업 트리 루트의 .claude/quality-gates/<id>/ 를 쓴다.
# 종료 코드: 2 사용법(숫자가 아닌 번호 포함) · 1 리포나 몫 폴더가 없음, finish 가 쓰지 못함 · merge 와 synth 는 부른 명령의 것.
#           codex-* 는 codex_review.py 를 불렀으면 0 이고, 그 종료 코드는 `codex rc=<n>` 줄에 있다.
set -u

# 링크를 풀지 않는다 — codex_review.py 가 부른 자리에서 형제 파일을 찾는다.
S="$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)" || exit 1

usage() {
  echo "[quality-gates] artifact_round.sh: $1" >&2
  sed -n '/^#   open /,/^#   finish /s/^# *//p' "$0" >&2
  exit 2
}
no_folder() { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다$1" >&2; exit 1; }

CMD="${1:-}"
[ $# -gt 0 ] && shift
SID=""; T=""; R=""; CRITICS=""; CODEX=""; NOW=""; GOT=" "
while [ $# -gt 0 ]; do
  case "$1" in
    --session|--target|--round|--critics)
      [ $# -ge 2 ] || usage "$1 에 값이 없다"
      case "$1" in
        --session) SID="$2" ;;
        --target) T="$2" ;;
        --round) R="$2" ;;
        --critics) CRITICS="$2" ;;
      esac
      GOT="$GOT$1 "; shift 2 ;;
    --codex|--now)
      if [ "$1" = --codex ]; then CODEX=1; else NOW=1; fi
      GOT="$GOT$1 "; shift ;;
    *) usage "모르는 인자: $1" ;;
  esac
done
case "$CMD" in
  open) NEED="--session --target"; MAY="" ;;
  codex-start|codex-wait|response|verdicts|synth) NEED="--session --target --round"; MAY="" ;;
  merge) NEED="--session --target --round --critics"; MAY="--codex" ;;
  codex-close) NEED="--session"; MAY="--now" ;;
  finish) NEED="--session"; MAY="" ;;
  *) usage "모르는 갈래: ${CMD:-(없음)}" ;;
esac
for a in $NEED; do case "$GOT" in *" $a "*) ;; *) usage "$CMD 에 $a 가 없다" ;; esac; done
for a in $GOT; do case " $NEED $MAY " in *" $a "*) ;; *) usage "$CMD 는 $a 를 받지 않는다" ;; esac; done
[ -n "$SID" ] || usage "--session 이 비었다"

not_finished() { echo "[quality-gates] 끝 표시를 쓰지 못했다 — $1" >&2; exit 1; }
if [ "$CMD" = finish ]; then
  # 이 갈래만 git 의 까닭을 한 줄에 싣는다.
  why="$(git rev-parse --show-toplevel 2>&1 >/dev/null </dev/null)" \
    || not_finished "artifact-critique/finished 를 둘 작업 트리 루트를 git 에서 얻지 못했다: ${why%%$'\n'*}"
fi
if ! TOP="$(git rev-parse --show-toplevel </dev/null)"; then
  [ "$CMD" = open ] && no_folder ""
  echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1
fi
RD="$TOP/.claude/quality-gates/$SID"; AC="$RD/artifact-critique"

# 번호는 파일 이름에 들어간다.
round_numbers() {
  case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
  case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
}
round_folder() {
  round_numbers
  [ -d "$AC" ] || no_folder "(몫 폴더 없음 — 0 의 펜스를 먼저 돈다)"
}
codex_review() { ( cd "$TOP" && python3 -I -X utf8 "$S/codex_review.py" "$@" ); }

open_folder() {
  "$S/setup-qg.sh" --ensure --session-id "$SID" >/dev/null || no_folder ""
  if [ "$T" = 1 ]; then
    rm -rf -- "$AC"
    if [ -d "$RD/codex" ] && [ ! -L "$RD/codex" ]; then
      codex_review close --now --run-dir "$RD/codex"; echo "앞 실행의 codex 닫기 rc=$?"
      find "$RD/codex" \( -type f -o -type l \) \( -name 'prompt-t*' -o -name 'findings-t*' \) -exec rm -f {} +
    fi
  fi
  mkdir -p "$AC" || no_folder ""
  echo "artifact-critique-dir: $AC"
}

codex_start() {
  local doc commit rel at first here="$PWD"
  round_numbers
  if [ -L "$RD/codex" ]; then
    echo "[quality-gates] $RD/codex 가 링크다 — 링크 너머에 쓰지 않으려고 codex 를 띄우지 않는다" >&2
    echo "codex-review: FAILED run_dir_is_link"; exit 1
  fi
  mkdir -p "$RD/codex"
  # 표준 입력에 첫 글의 나머지가 남아 있다 — 그것을 쓰기 전에 부르는 명령에는 물려주지 않는다.
  IFS= read -r doc
  [ -f "$doc" ] || {
    echo "[quality-gates] 리뷰할 문서가 없다: '$doc' — 문서 경로 자리를 채워 다시 돌린다" >&2
    echo "codex-review: FAILED doc_missing"; exit 1
  }
  commit="$("$S/seal-worktree.sh" seal "$SID" </dev/null)"
  rel="${doc#"$TOP"/}"
  case "/$(printf '%s' "$rel" | tr '[:upper:]' '[:lower:]')/" in
    */.agents/*|*/.codex/*) at="" ;;   # 복사본에서 빠진다
    */.env/*|*/.env.*) at=HEAD ;;      # 커밋한 것만 복사본에 있다
    *) at="$commit" ;;
  esac
  if [ -n "$at" ] && git -C "$TOP" cat-file -e "$at:$rel" </dev/null 2>/dev/null; then
    doc="$rel (이 폴더 기준)"
  elif [ "$at" = HEAD ]; then
    echo "[quality-gates] '$rel' 은 커밋하지 않은 .env 파일이라 복사본에 없고, 원본은 codex 가 읽지 못하게 막는다" >&2
    echo "codex-review: FAILED doc_not_readable"; exit 1
  fi
  first="$RD/codex/prompt-t${T}-r${R}.md"
  # 쓰지 못했으면 남아 있던 글을 보내지 않고 start 가 실패로 끝낸다
  { printf '리뷰할 문서: %s\n\n' "$doc"; cat; } | python3 -I "$S/nofollow_write.py" run --out "$first" -- cat || first=""
  codex_review start --commit "$commit" --prompt "$first" --run-dir "$RD/codex" \
    --out "$RD/codex/findings-t${T}-r${R}.yaml" --session "$SID" --session-dir "$here"; echo "codex rc=$?"
}

codex_wait() {
  round_numbers
  [ -f "$RD/codex/prompt-t${T}-r${R}.md" ] || {
    echo "[quality-gates] 이번 라운드의 codex 를 아직 띄우지 않았다 — 남아 있는 답은 앞 실행의 것이라 받지 않는다" >&2
    echo "codex-review: FAILED not_started"; exit 1
  }
  codex_review wait --run-dir "$RD/codex" --prompt "$RD/codex/prompt-t${T}-r${R}.md"; echo "codex rc=$?"
}

merge_failed() {
  echo "[quality-gates] 지적을 병합하지 못했다(rc=$1) — 이 라운드의 반박자와 합성을 돌리지 않고 4 의 판정 실패 질문으로 간다" >&2
  exit "$1"
}
merge() {
  local i=1 m="$AC/merged-t${T}-r${R}.yaml"
  [ "$CRITICS" -ge 1 ] 2>/dev/null || usage "--critics 는 1 이상의 정수다"
  round_folder
  # 없는 비평자 파일도 싣는다 — 합성기가 잃은 것으로 센다.
  set --
  while [ "$i" -le "$CRITICS" ]; do
    set -- "$@" --findings "$AC/critic-${i}-t${T}-r${R}.yaml"; i=$((i + 1))
  done
  [ -z "$CODEX" ] || set -- "$@" --findings "$RD/codex/findings-t${T}-r${R}.yaml"
  python3 "$S/synthesize_artifact_findings.py" --phase key "$@" > "$m" || merge_failed "$?"
  python3 -I "$S/qg_nonce.py" attach "$m" "$AC/merged-t${T}-r${R}-slot.txt" || merge_failed "$?"
}

# 몫 폴더가 없으면 만들지 않는다. 링크인 세션 폴더 · 몫 폴더 · 표시 자리 너머에는 쓰지 않는다.
mark_finished() {
  local now why
  [ ! -L "$RD" ] || not_finished "세션 폴더가 링크다: $RD"
  [ -d "$AC" ] && [ ! -L "$AC" ] || not_finished "몫 폴더가 없거나 링크다: $AC"
  # 훅은 파일이 있는지만 본다 — 시각을 얻은 뒤에만 파일을 놓는다.
  now="$(date -u +%Y-%m-%dT%H:%M:%SZ 2>&1)" || not_finished "시각을 얻지 못했다($now): $AC/finished"
  why="$(python3 -I "$S/nofollow_write.py" run --out "$AC/finished" -- echo "$now" 2>&1)" || not_finished "$why"
}

case "$CMD" in
  open) open_folder ;;
  codex-start) codex_start ;;
  codex-wait) codex_wait ;;
  merge) merge ;;
  response) round_folder; cat > "$AC/adversarial-t${T}-r${R}.txt" ;;
  verdicts) round_folder; cat > "$AC/verdicts-t${T}-r${R}.yaml" ;;
  synth)
    round_folder
    python3 "$S/synthesize_artifact_findings.py" --phase synth --findings "$AC/merged-t${T}-r${R}.yaml" --adversarial "$AC/verdicts-t${T}-r${R}.yaml" --adversarial-response "$AC/adversarial-t${T}-r${R}.txt" --slot "$AC/merged-t${T}-r${R}-slot.txt" ;;
  codex-close)
    codex_review close ${NOW:+--now} --run-dir "$RD/codex"; echo "codex rc=$?" ;;
  finish) mark_finished ;;
esac

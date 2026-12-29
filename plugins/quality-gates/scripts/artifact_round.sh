#!/usr/bin/env bash
# artifact_round.sh — 문서 비평(skills/artifact-critique/SKILL.md)의 라운드에서 쓰는 셸.
#
#   open         --session <id> --target <T>
#   codex-start  --session <id> --target <T> --round <R>    표준 입력: 첫 줄은 리뷰할 문서의 경로, 그 뒤는 첫 글의 나머지
#   codex-wait   --session <id> --target <T> --round <R>
#   merge        --session <id> --target <T> --round <R> --critics <k> [--codex]
#   restart      --session <id> --target <T> --round <R> --critics <k>    라운드를 비평자부터 다시 돌기 전에 앞 답을 비운다
#   response     --session <id> --target <T> --round <R>    표준 입력: 반박자 응답 전체
#   verdicts     --session <id> --target <T> --round <R>    표준 입력: 응답 안의 YAML 블록 본문
#   synth        --session <id> --target <T> --round <R>
#   codex-close  --session <id> [--now]
#   finish       --session <id>                             끝 표시 artifact-critique/finished (UTC 시각 한 줄)
#
# 어디서 불러도 작업 트리 루트의 .claude/quality-gates/<id>/ 를 쓴다.
# 종료 코드: 2 사용법(숫자가 아닌 번호 포함) · 1 리포나 몫 폴더가 없음, open · restart 가 앞 파일을 지우지 못함, 뒤 대상의 open 이 믿을 수 있는 열림 표시를 찾지 못함, finish 가 쓰지 못함 · merge 와 synth 는 부른 명령의 것.
#           codex-* 는 codex_review.py 를 불렀으면 0 이고, 그 종료 코드는 `codex rc=<n>` 줄에 있다.
#           부르지 않고 판결을 냈으면 그 판결의 것이다(FAILED 1 · UNAVAILABLE 3).
set -u

# 링크를 풀지 않는다 — codex_review.py 가 부른 자리에서 형제 파일을 찾는다.
S="$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)" || exit 1

usage() {
  echo "[quality-gates] artifact_round.sh: $1" >&2
  sed -n '/^#   open /,/^#   finish /s/^# *//p' "$0" >&2
  exit 2
}
no_folder() {
  local stop="이 대상의 비평을 멈춘다"
  [ "$CMD $T" != "open 1" ] || stop="비평 전체를 끝낸다"
  echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — $stop$1" >&2; exit 1
}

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
  restart) NEED="--session --target --round --critics"; MAY="" ;;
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
  echo "[quality-gates] git 이 이 폴더의 레포를 열지 못했다 — 이 대상의 비평을 멈춘다." >&2; exit 1
fi
RD="$TOP/.claude/quality-gates/$SID"; AC="$RD/artifact-critique"

# 번호는 파일 이름에 들어간다.
target_number() { case "$T" in ''|0*|*[!0-9]*) echo "[quality-gates] 대상 번호는 1 이상의 정수다: '$T'" >&2; exit 2 ;; esac; }
round_numbers() {
  target_number
  case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
}
round_folder() {
  round_numbers
  [ -d "$AC" ] || no_folder "(몫 폴더 없음 — 0 의 펜스를 먼저 돈다)"
}
codex_review() { ( cd "$TOP" && python3 -I -X utf8 "$S/codex_review.py" "$@" ); }

# 열림 표시 artifact-critique/opened: 첫 대상의 open 이 앞 비평의 파일을 다 지우고 둔다. 어느 비평의 것인지는 담지 않는다.
# 첫 대상의 open 이 지우기 전에 실패하면 끊긴 앞 비평의 표시가 그대로 남는다. 그때 뒤 대상을 막는 것은 본문이다 — 첫 대상이 실패하면 전체를 끝낸다.
# 여기서는 권한 때문에 지우지 못한 것만 막는다: 일부만 지웠으면 표시도 지워져 있고, 하나도 지우지 못했으면 읽거나 쓸 수 없는 자리에 있다.
open_folder() {
  target_number
  "$S/setup-qg.sh" --ensure --session-id "$SID" >/dev/null || no_folder ""
  if [ "$T" = 1 ]; then
    # 창은 파일을 지우기 전에 닫는다 — 지우지 못해 끝나도 창이 남지 않는다.
    if [ -d "$RD/codex" ] && [ ! -L "$RD/codex" ]; then
      codex_review close --now --run-dir "$RD/codex"; echo "앞 실행의 codex 닫기 rc=$?"
    fi
    # 표시가 든 폴더를 codex 파일보다 먼저 지운다 — 뒤의 지우기가 실패해도 앞 비평의 표시가 남아 뒤 대상을 여는 일이 없다.
    rm -rf -- "$AC" || no_folder "(앞 비평의 파일을 지우지 못했다: $AC)"
    if [ -d "$RD/codex" ] && [ ! -L "$RD/codex" ]; then
      find "$RD/codex" \( -type f -o -type l \) \( -name 'prompt-t*' -o -name 'findings-t*' \) -exec rm -f {} + \
        || no_folder "(앞 비평의 codex 파일을 지우지 못했다: $RD/codex)"
    fi
    mkdir "$AC" && : > "$AC/opened" || no_folder "(몫 폴더를 새로 만들지 못했다: $AC)"
  elif [ ! -f "$AC/opened" ] || [ ! -w "$AC/opened" ] || [ ! -r "$AC" ] || [ ! -w "$AC" ] || [ -e "$AC/finished" ]; then
    no_folder "(첫 대상의 open 이 둔 열림 표시가 없거나 믿을 수 없다: $AC/opened)"
  fi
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

# 이번 라운드의 첫 글로 띄운 실행이나 어느 라운드의 것인지 읽지 못한 실행이 있으면 `run`, 없으면 이미 난 판결. 첫 글은 `start` 가 앞 창을 기다리다 띄우지 않고
# 끝나도(PENDING close) 남는다. `start` 가 실패하면 실행을 닫고 목록 자리에 사유만 남긴다(codex_review.py 의 write_failure).
codex_standing() {   # codex_standing <첫 글> <목록>
  python3 -I -X utf8 -c '
import json, os, re, stat, sys
prompt, out = sys.argv[1:]

def text(path):
    if not stat.S_ISREG(os.lstat(path).st_mode):   # 레포가 심은 링크나 파이프는 열지 않는다
        raise ValueError(path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()

# 읽지 못해 난 오류는 잡지 않는다 — 까닭 한 줄로 끝나고 부른 쪽이 run_unknown 으로 답한다. 첫 글이 없을 때만 띄우지 않은 것이다.
sys.excepthook = lambda kind, exc, _: print("[quality-gates] %s: %s" % (kind.__name__, exc), file=sys.stderr)
try:
    first = os.stat(prompt)
except (FileNotFoundError, NotADirectoryError):
    first = None
if first is None or not stat.S_ISREG(first.st_mode):
    print("FAILED not_started")
    sys.exit()
runs = []
for name in os.listdir(os.path.dirname(prompt)):
    path = os.path.join(os.path.dirname(prompt), name)
    if not re.fullmatch(r"run-[0-9a-f]{8}\.json", name) or os.path.islink(path):
        continue   # codex_review.py 도 실행으로 세지 않는다
    try:
        run = json.loads(text(path))
    except (OSError, ValueError, RecursionError):
        run = None
    runs.append(run if isinstance(run, dict) else {})   # 읽지 못한 실행은 닫혔다고 보지 않는다
written = first.st_mtime
known = [r for r in runs if isinstance(r.get("prompt"), str) and isinstance(r.get("started_at"), (int, float))]
mine = [r for r in known if r["prompt"] == prompt and r["started_at"] >= written]
unknown = [r for r in runs if r not in known and r.get("closed") is not True]   # 이번 라운드의 것일 수도 있다
try:
    told = re.fullmatch(r"meta:\n  codex_failed: true\n  reason: \"([A-Za-z0-9_]+)\"\n", text(out))
except (FileNotFoundError, ValueError):
    told = None
except OSError:
    if not mine and not unknown:
        raise   # start 가 사유를 남겼을 수 있다
    told = None
if told and all(r.get("closed") is True for r in mine):
    reason = told.group(1)
    absent = re.fullmatch(r"not_installed|auth_missing|killswitch_config_[a-z]+|kill_switch|inside_codex_sandbox", reason)
    # hc 가 없어도 남은 창이 없으면 codex 를 쓰지 않는 환경이고, 있으면 그 창을 닫지 못한 실패다
    absent = absent or reason == "hc_missing" and all(r.get("closed") is True for r in runs)
    print("UNAVAILABLE" if absent else "FAILED", reason)
else:
    print("run" if mine or unknown else "FAILED not_started")   # 읽지 못한 까닭과 경로는 wait 가 말한다
' "$1" "$2"
}
codex_wait() {
  local prompt="$RD/codex/prompt-t${T}-r${R}.md" told
  round_numbers
  told="$(codex_standing "$prompt" "$RD/codex/findings-t${T}-r${R}.yaml")" || told="FAILED run_unknown"
  case "$told" in
    run) codex_review wait --run-dir "$RD/codex" --prompt "$prompt"; echo "codex rc=$?"; return ;;
    "FAILED not_started")
      echo "[quality-gates] 이번 라운드의 codex 를 아직 띄우지 않았다 — 남아 있는 답은 앞 실행의 것이라 받지 않는다" >&2 ;;
    "FAILED run_unknown") echo "[quality-gates] 이번 라운드의 codex 를 띄웠는지 알아내지 못했다: $prompt" >&2 ;;
    *) echo "[quality-gates] 이번 라운드의 start 가 남긴 사유다: $RD/codex/findings-t${T}-r${R}.yaml" >&2 ;;
  esac
  echo "codex-review: $told"
  case "$told" in UNAVAILABLE*) exit 3 ;; *) exit 1 ;; esac
}

merge_failed() {
  echo "[quality-gates] 지적을 병합하지 못했다(rc=$1) — 이 라운드의 반박자와 합성을 돌리지 않고 4 의 판정 실패 질문으로 간다" >&2
  exit "$1"
}
critic_count() { [ "$CRITICS" -ge 1 ] 2>/dev/null || usage "--critics 는 1 이상의 정수다"; }
merge() {
  local i=1 m="$AC/merged-t${T}-r${R}.yaml"
  critic_count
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

not_restarted() { echo "[quality-gates] 이번 라운드의 앞 답을 비우지 못했다 — 이 대상의 비평을 멈춘다: $1" >&2; exit 1; }
restart_round() {
  local i=1 why
  critic_count
  round_folder
  # 비평자 파일은 지우지 않고 비운다 — 합성기가 빈 것을 잃은 것으로 세고, 라운드 번호를 파일 이름에서 알아볼 수 있다.
  while [ "$i" -le "$CRITICS" ]; do
    why="$(python3 -I "$S/nofollow_write.py" empty --out "$AC/critic-${i}-t${T}-r${R}.yaml" 2>&1)" || not_restarted "$why"
    i=$((i + 1))
  done
  why="$(rm -f -- "$AC/merged-t${T}-r${R}.yaml" "$AC/merged-t${T}-r${R}-slot.txt" "$AC/adversarial-t${T}-r${R}.txt" "$AC/verdicts-t${T}-r${R}.yaml" 2>&1)" \
    || not_restarted "$why"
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
  restart) restart_round ;;
  response) round_folder; cat > "$AC/adversarial-t${T}-r${R}.txt" ;;
  verdicts) round_folder; cat > "$AC/verdicts-t${T}-r${R}.yaml" ;;
  synth)
    round_folder
    python3 "$S/synthesize_artifact_findings.py" --phase synth --findings "$AC/merged-t${T}-r${R}.yaml" --adversarial "$AC/verdicts-t${T}-r${R}.yaml" --adversarial-response "$AC/adversarial-t${T}-r${R}.txt" --slot "$AC/merged-t${T}-r${R}-slot.txt" ;;
  codex-close)
    codex_review close ${NOW:+--now} --run-dir "$RD/codex"; echo "codex rc=$?" ;;
  finish) mark_finished ;;
esac

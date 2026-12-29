#!/bin/bash

# Quality Gates — 진입 setup. 하는 일: 인자 거부 · 세션 폴더 만들기(SID 가드) · `--suite-lock` 의 잠금 자리 적기 ·
# 앞 실행이 남긴 e2e 앱 내리기와 codex 닫기 · 오래된 세션 폴더 정리(`qg-gc.py`).
# 파일 I/O 는 여기(bash)에서 한다 — SKILL 의 Write 도구를 거치지 않아 권한 질문이 뜨지 않는다.

set -euo pipefail

# --- 문서 비평은 이 파이프라인의 인자가 아니다 — 새 진입 이름을 안내하고 실행하지 않는다.
critique_notice() {
  echo "> [quality-gates] 문서 비평은 이제 /quality-gates:artifact-critique <경로> 로 부른다 — 파이프라인은 실행하지 않는다."
  exit 2
}

# --- 인자 ---
REMOVED_ARGS=""   # v9 에서 없앤 게이트 인자 — 공지 후 진행
GONE_ARGS=""      # 없앤 인자 — 공지 후 실행하지 않음
ENSURE_MODE="false"
SESSION_ID=""
SCOPE_ARGS=0      # 범위 인자(branch · --paths · range) 개수
RANGE_SEEN=0      # range 인자 개수 — range 는 다른 범위 인자와 함께 줄 수 없다(branch + --paths 조합은 v9 부터 허용)
SUITE_LOCK=""     # --suite-lock 의 잠금 폴더 절대경로 — 끝나기 직전에 잠금 자리 파일로 남긴다

gone() {   # gone <인자 표기> <안내>
  GONE_ARGS="${GONE_ARGS}> [quality-gates] \`${1}\` 인자는 없어졌다 — ${2}. 실행하지 않는다."$'\n'
}

while [[ $# -gt 0 ]]; do
  case $1 in
    review|runtime|both|--skip-runtime)
      REMOVED_ARGS="$REMOVED_ARGS $1"
      shift
      ;;
    --paths)
      # 범위 override 는 SKILL 이 $ARGUMENTS 에서 직접 읽는다 — 여기서는 소비만 한다.
      # 글롭 0개 조건은 아래 while 이 한 번도 안 돌 조건과 같아야 한다.
      shift
      SCOPE_ARGS=$((SCOPE_ARGS + 1))
      if [[ "${1:-}" == "critique" ]]; then
        critique_notice
      fi
      if [[ $# -eq 0 ]] || [[ "$1" =~ ^-- ]] || [[ "$1" =~ ^(review|runtime|both|branch|range)$ ]]; then
        echo "❌ --paths 뒤에 glob 이 하나도 없다(--paths requires at least one glob)." >&2
        exit 1
      fi
      while [[ $# -gt 0 ]] && [[ ! "$1" =~ ^-- ]] && [[ ! "$1" =~ ^(review|runtime|both|branch|range|critique)$ ]]; do
        shift
      done
      ;;
    branch)
      # 맨 `branch` 는 범위 override 다(SKILL 이 읽는다). 뒤에 이름이 오면 v9 의 worktree 모드다.
      shift
      SCOPE_ARGS=$((SCOPE_ARGS + 1))
      if [[ $# -gt 0 ]] && [[ ! "$1" =~ ^- ]] && [[ ! "$1" =~ ^(review|runtime|both|range|critique)$ ]]; then
        gone "branch <name>" "다른 브랜치는 체크아웃하거나 그 브랜치의 git worktree 안에서 /quality-gates:quality-pipeline 을 돌린다"
        shift
      fi
      ;;
    range)
      # 값 하나를 소비한다 — 모양만 본다(커밋 해석은 resolve-range.sh 가 한다).
      shift
      SCOPE_ARGS=$((SCOPE_ARGS + 1))
      RANGE_SEEN=$((RANGE_SEEN + 1))
      if [[ $# -eq 0 ]]; then
        echo "❌ range 뒤에 시작 커밋이 없다(range requires <시작>[..<끝>])." >&2
        exit 1
      fi
      if [[ "$1" == "critique" ]]; then
        critique_notice
      fi
      if [[ "$1" =~ ^- ]]; then
        echo "❌ range 의 값이 - 로 시작한다 — 커밋 이름이 아니다." >&2
        exit 1
      fi
      shift
      ;;
    --suite-lock)
      # 공유 스위트 잠금 폴더 — 범위 인자가 아니다. 값 하나를 소비한다. 잠금 스크립트는 없는 부모 폴더를 만들어 버리므로
      # 오타 난 경로가 아무도 보지 않는 잠금이 되지 않게 부모 폴더가 있는지도 본다.
      shift
      if [[ $# -eq 0 ]] || [[ "$1" =~ ^- ]]; then
        echo "❌ --suite-lock 뒤에 잠금 폴더 경로가 없다." >&2
        exit 1
      fi
      if [[ "$1" != /* ]]; then
        echo "❌ --suite-lock 은 절대경로여야 한다: $1" >&2
        exit 1
      fi
      if [[ ! -d "$(dirname -- "$1")" ]]; then
        echo "❌ --suite-lock 의 부모 폴더가 없다: $(dirname -- "$1")" >&2
        exit 1
      fi
      SUITE_LOCK="$1"
      shift
      ;;
    --reset)
      gone "--reset" "/quality-gates:quality-pipeline 을 시작할 때 앞 실행이 끝났으면 세션 폴더를 새로 만들고, 끝나지 않았으면 폴더를 두고 앞 실행의 파일만 지운다"
      shift
      ;;
    --gc)
      gone "--gc" "TTL GC 는 세션 폴더를 새로 만들 때 자동으로 돈다"
      shift
      ;;
    --pr-url)
      gone "--pr-url" "이 값을 읽는 곳이 없었다"
      shift
      if [[ $# -gt 0 ]] && [[ ! "$1" =~ ^- ]]; then shift; fi
      ;;
    --plan)
      gone "--plan" "리뷰 기준은 Spec: 트레일러 · 커밋 메시지 · PR 본문에서 읽는다"
      shift
      if [[ $# -gt 0 ]] && [[ ! "$1" =~ ^- ]]; then shift; fi
      ;;
    --ensure)
      ENSURE_MODE="true"
      shift
      ;;
    critique)
      # 실제 호출은 `--ensure $ARGUMENTS` 라 첫 인자가 아니다 — 위치와 무관하게 안내한다(아무것도 쓰기 전).
      critique_notice
      ;;
    --session-id)
      if [[ -z "${2:-}" ]]; then
        echo "❌ --session-id 뒤에 값이 없다(--session-id requires an argument)." >&2
        exit 1
      fi
      SESSION_ID="$2"
      shift 2
      ;;
    -h|--help)
      cat << 'HELP_EOF'
Quality Gates Pipeline Setup

USAGE:
  /quality-gates:quality-pipeline [branch] [--paths <glob>...] | range <시작>[..<끝>]

ARGUMENTS:
  (none)               Review git-derived changes (branch + worktree) or the Spec: topic
  branch               Review the full branch diff against base
  range <시작>[..<끝>]  Review the commits from <시작> to <끝>; <끝> defaults to origin/HEAD

OPTIONS:
  --paths <glob>...    Scope override — review only the matched paths
  --suite-lock <path>  Shared suite lock folder (absolute path) — each differential test command holds it
  --session-id <id>    Session ID when CLAUDE_CODE_SESSION_ID is unset (if it is set, must equal it)
  --ensure             Keep this session's files, except the suite lock path, if its result.md already exists (skill preflight)
  -h, --help           Show this help message

REMOVED:       branch <name> · --reset · --gc · --pr-url · --plan — one notice line each, then exit 2.
REMOVED:       critique (→ /quality-gates:artifact-critique) — one notice line, then exit 2.
REMOVED (v9):  review · runtime · both · --skip-runtime — one notice line each, the run proceeds.
HELP_EOF
      exit 0
      ;;
    *)
      echo "❌ 모르는 인자다(Unknown argument): $1" >&2
      echo "   쓰는 법은 --help 로 본다." >&2
      exit 1
      ;;
  esac
done

if [[ $RANGE_SEEN -gt 0 && $SCOPE_ARGS -gt 1 ]]; then
  echo "❌ range 는 다른 범위 인자(branch · --paths)와 함께 줄 수 없다 — 범위 인자는 하나만 준다." >&2
  exit 1
fi

if [[ -n "$GONE_ARGS" ]]; then
  printf '%s' "$GONE_ARGS"
  exit 2
fi

# --- 세션 ID (E1) ---
ENV_SESSION_ID="${CLAUDE_CODE_SESSION_ID:-}"
if [[ -z "$SESSION_ID" ]]; then
  SESSION_ID="$ENV_SESSION_ID"
fi
if [[ -z "$SESSION_ID" ]]; then
  cat >&2 <<EOF
❌ Quality Gates: 세션 ID(session ID)가 비어 있어 상태 폴더를 만들 수 없다.
   --session-id <id> 인자도 CLAUDE_CODE_SESSION_ID 환경 변수도 없다.
   Claude Code 안에서 /quality-gates:quality-pipeline 을 다시 돌리거나 --session-id 를 직접 준다.
EOF
  exit 1
fi
# 전체 일치 — qg-gc.py 의 SESSION_PATTERN 과 같은 문법. 아래에서 이 값으로 폴더를 지우므로
# 패턴 밖 값(빈 값 · `..` · `/` · 개행)은 거부한다.
if [[ ! "$SESSION_ID" =~ ^[A-Za-z0-9_-]{8,}$ ]]; then
  echo "❌ Quality Gates: 세션 ID '${SESSION_ID}' 가 허용 모양([A-Za-z0-9_-]{8,})이 아니다(fails pattern guard)." >&2
  exit 1
fi

# 이 세션의 ID 가 있으면 다른 세션의 폴더를 받지 않는다 — 살아 있는 다른 세션의 폴더를 지울 수 있다.
# 자기 세션(OWN_SESSION)의 폴더는 마커 없이도 지우고 다시 만든다 — 게시 펜스가 마커가 아닌 파일(comment.md 등)을 같은 폴더에 쓴다.
OWN_SESSION="false"
if [[ -n "$ENV_SESSION_ID" ]]; then
  if [[ "$SESSION_ID" != "$ENV_SESSION_ID" ]]; then
    # 줄 끝의 `이 세션의 id: <값>` 은 SKILL P2 가 읽어 이 실행의 세션 id 로 삼는다 — 꼴을 바꾸지 않는다(한 줄 · 끝).
    echo "[quality-gates] --session-id '${SESSION_ID}' 가 이 세션의 id 와 다르다 — 다른 세션의 폴더는 지우지 않는다. 아무것도 쓰지 않았다. 이 세션의 id: ${ENV_SESSION_ID}" >&2
    exit 1
  fi
  OWN_SESSION="true"
fi

# 세션 폴더는 리포 최상위에 둔다 — SKILL 의 RD(`git rev-parse --show-toplevel`)와 같은 자리다.
# 하위 디렉토리에서 시작해도 최상위로 옮겨 일한다. git 밖이면 cwd 그대로 둔다.
if TOP="$(git rev-parse --show-toplevel 2>/dev/null)" && [[ -n "$TOP" ]]; then
  cd "$TOP" || { echo "[quality-gates] 리포 최상위로 갈 수 없다: ${TOP} — 아무것도 쓰지 않는다." >&2; exit 1; }
fi

STATE_ROOT=".claude/quality-gates"

# state root 아래의 비-세션 형제 폴더(옛 버전이 남긴 baseline-cache)는 SID 로 받지 않는다.
if [[ "$SESSION_ID" == "baseline-cache" ]]; then
  echo "[quality-gates] session ID '$SESSION_ID' 는 state root 의 예약 폴더 이름이다 — 지우지 않는다. 아무것도 쓰지 않는다." >&2
  exit 1
fi
STATE_DIR="$STATE_ROOT/$SESSION_ID"
STATE_FILE="$STATE_DIR/result.md"

# 잠금 자리 파일 — 시작마다 지우고 --suite-lock 이 있으면 다시 쓴다. 끊긴 앞 실행의 자리가 이 실행에 쓰이지 않는다.
write_suite_lock_path() {
  rm -f -- "$STATE_DIR/suite-lock-path.txt"
  if [[ -n "$SUITE_LOCK" ]]; then
    printf '%s\n' "$SUITE_LOCK" > "$STATE_DIR/suite-lock-path.txt"
  fi
}

# --- 자기 세션 폴더를 지우고 다시 만든다 (E1 · E4) ---
# `.claude` 나 state root 가 제자리의 실제 디렉토리로 풀리지 않으면(링크면 리포 안을 가리켜도) 지우지
# 않는다 — 링크 너머를 지울 수 있다(qg-gc.py 의 root_escapes 와 같은 판단). 자기 폴더 자신이 링크여도
# 지우지 않는다. 이 가드들은 마커 · 자기 세션 여부와 무관하게 삭제보다 먼저 돈다.
root_escapes() {
  local here rel got
  here="$(pwd -P)"
  for rel in ".claude" ".claude/quality-gates"; do
    if [[ -L "$rel" ]] || [[ -e "$rel" ]]; then
      got="$(cd -P "$rel" 2>/dev/null && pwd -P)" || return 0
      [[ "$got" == "$here/$rel" ]] || return 0
    fi
  done
  return 1
}
# 세션 마커 목록은 qg-gc.py 정본에서 읽는다 — 여기에 적지 않는다. 플러그인 루트는 BASH_SOURCE 에서 도출한다(cwd 아님).
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SESSION_MARKERS=()
has_session_marker() {
  local m
  for m in "${SESSION_MARKERS[@]}"; do
    [[ -f "$STATE_DIR/$m" ]] && return 0
  done
  return 1
}
refuse() {
  echo "[quality-gates] $1 — 지우지 않는다. 아무것도 쓰지 않는다." >&2
  exit 1
}
# 링크 가드 — 세션 폴더 위 자리나 세션 폴더 자신이 링크로 풀리면 지우거나 쓰기 전에 거부한다.
guard_links() {
  if root_escapes; then
    refuse "'.claude' 나 state root '$STATE_ROOT' 가 제자리의 실제 디렉토리가 아니다(심볼릭 링크 등 — 실제 디렉토리로 바꿔야 /quality-gates:quality-pipeline 이 돈다)"
  elif [[ -L "$STATE_DIR" ]]; then
    refuse "세션 폴더 '$STATE_DIR' 자신이 링크다"
  fi
}

removed_args_notice() {
  local a
  for a in $REMOVED_ARGS; do
    echo "> [quality-gates] \`${a}\` 인자는 제거됐다 — 이제 한 파이프라인이라 게이트 범위를 고르지 않는다. 그대로 진행한다."
  done
}

# --ensure: 이 세션의 `result.md` 가 이미 있으면 링크 가드 뒤 잠금 자리 파일 말고는 아무것도 쓰지 않는다.
# 앞 실행이 끝났으면(`## 판정`) SKILL P2 가 --ensure 없이 다시 부르고 없어진 인자는 그 호출이 알린다 — 여기서는 끝나지 않았을 때만 알린다.
if [[ "$ENSURE_MODE" == "true" ]] && [[ -f "$STATE_FILE" ]]; then
  guard_links
  write_suite_lock_path
  if ! grep -q '^## 판정$' "$STATE_FILE" 2>/dev/null; then
    removed_args_notice
  fi
  exit 0
fi

load_markers() {
  local out m
  out="$(python3 -I -X utf8 -c 'import importlib.util as u, sys
s = u.spec_from_file_location("qg_gc", sys.argv[1] + "/qg-gc.py")
m = u.module_from_spec(s)
s.loader.exec_module(m)
print("\n".join(m.SESSION_MARKERS + m.LEGACY_SESSION_MARKERS))' "$SCRIPT_DIR" 2>/dev/null)" || return 1
  while IFS= read -r m; do
    [[ -n "$m" ]] && SESSION_MARKERS+=("$m")
  done <<EOF2
$out
EOF2
  [[ ${#SESSION_MARKERS[@]} -gt 0 ]]
}
if ! load_markers; then
  refuse "qg-gc.py 에서 세션 마커 목록을 읽지 못했다"
fi
guard_links
if [[ -e "$STATE_DIR" ]] && [[ ! -d "$STATE_DIR" ]]; then
  refuse "'$STATE_DIR' 가 폴더가 아니다"
elif [[ -d "$STATE_DIR" ]]; then
  # 자기 세션 폴더는 그대로 지운다. 그 밖에는 비어 있거나 세션 마커가 있는 폴더만 이전 실행의 것으로 보고 지운다.
  if [[ "$OWN_SESSION" != "true" ]] && [[ -n "$(ls -A "$STATE_DIR" 2>/dev/null)" ]] && ! has_session_marker; then
    refuse "'$STATE_DIR' 는 세션 마커가 없는 비어 있지 않은 폴더라 이전 실행의 것이 아니다"
  fi
  # 앞 실행이 걷기 도중 끊겨 남긴 e2e 앱이 있으면 폴더(그 pgid 기록)를 지우기 전에 내린다(X4).
  if ! E2E_STOP_OUT=$(bash "$SCRIPT_DIR/e2e-state.sh" stop --dir "$STATE_DIR" 2>&1); then
    echo "[quality-gates] 앞 실행의 e2e 앱을 내리지 못했다 — ${E2E_STOP_OUT}" >&2
  fi
  # 앞 실행의 codex 창이 남아 있으면 폴더(창과 복사본의 자리가 적힌 상태 파일)를 지우기 전에 닫는다.
  # 닫지 못하면 codex/ 만 남긴다 — 다음 codex 리뷰가 거기서 다시 닫는다. 복사본은 이 리포 안에서만 지워지므로 cwd 가 최상위여야 한다.
  CODEX_CLOSE_RC=0
  if [[ -d "$STATE_DIR/codex" && ! -L "$STATE_DIR/codex" ]] && compgen -G "$STATE_DIR/codex/run-*.json" >/dev/null; then
    CODEX_CLOSE_OUT=$(python3 -I -X utf8 "$SCRIPT_DIR/codex_review.py" close --now --run-dir "$STATE_DIR/codex" 2>/dev/null) || CODEX_CLOSE_RC=$?
  fi
  if [[ "$CODEX_CLOSE_RC" -ne 0 ]]; then
    # 표준 출력만 옮긴다 — 표준 오류에는 레포가 심었을 수 있는 글이 섞이고, 이 줄은 Claude 가 읽는다
    CODEX_CLOSE_OUT=${CODEX_CLOSE_OUT:-판결 없이 끝났다(rc=${CODEX_CLOSE_RC})}
    # 상대 경로로 알리면 다른 폴더에서 돌렸을 때 없는 폴더라 「닫았다」 로 나온다
    CODEX_CLOSE_CMD=$(python3 -I -X utf8 -c 'import shlex, sys
print("( cd %s && python3 %s close --now --run-dir %s )" % tuple(map(shlex.quote, sys.argv[1:])))' \
      "$PWD" "$SCRIPT_DIR/codex_review.py" "$PWD/$STATE_DIR/codex")
    echo "[quality-gates] 앞 실행의 codex 를 닫지 못해 '$STATE_DIR/codex' 를 남겼다 — ${CODEX_CLOSE_OUT//$'\n'/ · } · 까닭은 이 명령이 보인다: ${CODEX_CLOSE_CMD}" >&2
    find "./.claude/quality-gates/${SESSION_ID:?}" -mindepth 1 -maxdepth 1 ! -name codex -exec rm -rf -- {} +
  else
    rm -rf -- "./.claude/quality-gates/${SESSION_ID:?}"
  fi
fi

# --- TTL GC (best-effort; setup 을 막지 않는다) ---
python3 "$SCRIPT_DIR/qg-gc.py" --session-id "$SESSION_ID" || true

mkdir -p "$STATE_DIR"

TEMP_FILE="${STATE_FILE}.tmp.$$"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)
cat > "$TEMP_FILE" << EOF
---
session_id: "$SESSION_ID"
started_at: "$TIMESTAMP"
---

# qg result
EOF
mv "$TEMP_FILE" "$STATE_FILE"
write_suite_lock_path

echo "🔄 Quality Gates 를 시작한다 — 이 턴 안에서 끝까지 돈다."
removed_args_notice

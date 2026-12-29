#!/usr/bin/env bash
# qg-worktree.sh — 차등 테스트 두 축(기준선 · HEAD)과 codex 리뷰의 일회용 git worktree.
#
# 이 폴더의 두 스크립트가 정본이고 플러그인의 scripts/ 는 링크다. 형제는 부른 플러그인의 scripts/ 에서 찾는다 —
# topic-head.sh 는 quality-gates 에만 있어 create-head --topic 은 거기서만 된다.
#
# Subcommands:
#   memo-init <project-dir>      -> 리포 밖 실행 안 메모 디렉토리의 절대 경로 (표지 .qg-memo). 리포 안이면 exit 2
#   memo-drop <memo-dir>         -> 표지가 있는 메모만 지운다. 없는 경로는 exit 0, 표지 없으면 exit 2
#   remove <abs-path>            -> 자기 사본(<top>/.claude/worktrees/ 의 qg-(base|head)-<sid8> · qg-codex-<sid8>-<실행 id>)만
#                                   best-effort 로 지운다. 브랜치를 쥔 worktree(옮겨 온 것도) · 링크 대상은 건드리지 않는다.
#                                   다른 저장소의 것이거나 이 저장소의 사본인지 확인하지 못한 폴더는 까닭을 내고 남긴다(exit 2)
#   own-paths <session-id>       -> 이 세션의 등록된 사본의 레포 기준 상대 경로 한 줄씩 (없으면 빈 출력)
#   create-baseline <merge-base-sha> <session-id>
#                                -> echoes absolute worktree path; detached at merge_base,
#                                   NO working-tree overlay (baseline must not inherit
#                                   HEAD's uncommitted changes)
#   create-head <sealed-sha> <session-id> [--topic <topic-key> | --range <range-scope-file>]
#                                -> echoes absolute worktree path; detached at the given
#                                   commit. Without a flag: re-seals the working tree
#                                   (seal-worktree.sh) and asserts the trees match. With
#                                   --topic: re-derives the combined topic tree
#                                   (topic-head.sh --topic) and asserts the trees match.
#                                   With --range: reads the file resolve-range.sh froze at
#                                   run start and requires status ok, start != end, and the
#                                   given commit == its end (no re-derivation from refs).
#                                   Every way the sha is not a declared free variable
#                                   (§6.4.1). No sandbox required.
#   create-codex <commit> <session-id> <run-id> [--link <레포 기준 경로>]...
#                                -> codex 가 고쳐 봐도 되는 복사본의 절대 경로. run-id 는 소문자 16진수 8자.
#                                   받은 커밋을 작업 폴더와 견주지 않고, sparse checkout 이어도 모두 담는다. git 훅은
#                                   돌리지 않는다. .codex · .agents 와 아직 커밋하지 않은 .env · .env.* 는 빼고,
#                                   무시되는 의존성 폴더와 --link 경로는 링크로 잇는다

set -u

die() { echo "qg-worktree: $*" >&2; exit 2; }

# 복사본에 하는 git 은 이것으로 부른다. `git -C` 는 부른 쪽이 내보낸 GIT_DIR · GIT_WORK_TREE · GIT_INDEX_FILE 을 이기지
# 못해, 그대로 부르면 사용자의 레포에 닿는다(dotfiles 레포 · git 의 `!` 별칭과 훅). 원래 레포에 하는 git 은 그 변수를 그대로 쓴다.
without_repo_env() (   # <명령...>
  vars=$(git rev-parse --local-env-vars) && [[ -n "$vars" ]] || die "git 의 환경 변수 이름을 묻지 못했다"
  unset $vars
  "$@"
)

# 경로의 물리 경로 — 마지막 성분은 풀지 않는다(링크는 링크로 남는다). 부모가 없으면 받은 그대로.
phys_path() {   # <path>
  local d b
  d=$(dirname "$1"); b=$(basename "$1")
  if [[ -d "$d" ]]; then d=$(cd "$d" && pwd -P) && printf '%s/%s\n' "$d" "$b" && return 0; fi
  printf '%s\n' "$1"
}

# 등록 판정의 단일 읽기 — `git worktree list --porcelain` 의 블록에서 같은 worktree 를 찾는다.
# 글자가 아니라 신원(물리 경로 · 같은 inode)으로 견준다 — 대소문자를 구분하지 않는 파일시스템에서
# 이름이 대소문자만 다른 사용자 worktree 도 같은 것으로 잡는다.
# 등록돼 있으면 그 브랜치 이름(브랜치를 쥐지 않았으면 `-`)을 내고 rc 0, 등록돼 있지 않으면 rc 1,
# 목록을 읽지 못했으면 rc 2(등록 여부를 모른다).
wt_registered_branch() {   # <abs-path>
  local want line p="" br="-" list
  want=$(phys_path "$1")
  list=$(git worktree list --porcelain 2>/dev/null) || return 2
  while IFS= read -r line; do
    case "$line" in
      "worktree "*) p=$(phys_path "${line#worktree }"); br="-" ;;
      "branch "*) br="${line#branch }" ;;
      "") if [[ -n "$p" ]] && { [[ "$p" == "$want" ]] || [[ "$p" -ef "$1" ]]; }; then printf '%s\n' "$br"; return 0; fi; p="" ;;
    esac
  done < <(printf '%s\n' "$list"; echo)
  return 1
}

holds_branch() {   # <abs-path> — 등록된 worktree 가 브랜치를 쥐고 있으면 참. 목록을 읽지 못하면 지우지 않고 멈춘다
  local br rc=0
  br=$(wt_registered_branch "$1") || rc=$?
  [[ "$rc" -ne 2 ]] || die "등록된 worktree 목록을 읽지 못했다(git worktree list) — 브랜치를 쥐었는지 몰라 지우지 않는다: $1"
  [[ "$rc" -eq 0 ]] || return 1
  [[ "$br" != "-" ]]
}

# 폴더가 없다고 확인했으면 참. `-e` 는 들어갈 수 없는 자리에 있는 것도 거짓이라, 오류의 까닭으로 가른다.
confirmed_gone() {   # <dir>
  case "$(LC_ALL=C ls -d -- "$1/." 2>&1)" in *"No such file or directory"|*"Not a directory") return 0 ;; esac
  return 1
}

# 사본 자리에 있지만 지우면 안 되는 폴더면 까닭 한 줄을 내고 rc 0, 지워도 되면 rc 1.
# 자기 사본은 `.git` 이 이 저장소의 `<공통 git 폴더>/worktrees/` 를 가리킨다. git 이 관리 폴더나 `worktrees/` 까지 없앴을 수 있어
# 그 위의 공통 폴더로 견준다. 관리 폴더가 있으면 브랜치를 쥐었는지 묻는다 — 사본은 브랜치를 쥐지 않으니, 쥐었으면 사용자가 옮겨 둔
# worktree 다(등록된 경로가 달라 holds_branch 는 모른다). HEAD 파일은 읽지 않는다 — reftable 이면 늘 `ref: refs/heads/.invalid` 다.
# 폴더를 열 수 없거나, `.git` 파일이 깨졌거나 없는 곳을 가리키면 이 저장소의 등록으로 가른다.
# `.git` 은 글로만 읽고 그 폴더에 git 을 부르지 않는다. 남이 쓴 글이라 까닭에 옮기지 않는다.
foreign_copy_reason() {   # <path>
  local dot="$1/.git" link="" admin common unsure rc=0
  if [[ -d "$1" ]] && ! [[ -r "$1" && -x "$1" ]]; then
    unsure="폴더를 열 수 없"
  else
    [[ -e "$dot" || -L "$dot" ]] || return 1
    [[ -f "$dot" && ! -L "$dot" ]] || { echo "폴더의 .git 이 보통 파일이 아니다(따로 된 저장소일 수 있다)"; return 0; }
    [[ -r "$dot" ]] || { echo "폴더의 .git 을 읽을 수 없어 이 저장소의 사본인지 모른다"; return 0; }
    link=$(cat -- "$dot" 2>/dev/null) || { echo "폴더의 .git 을 읽지 못해 이 저장소의 사본인지 모른다"; return 0; }
    while :; do
      while [[ "$link" == *[$'\r\n'] ]]; do link="${link%?}"; done   # git 처럼 끝의 CR · LF 를 뗀다
      # 여러 줄이면 줄바꿈이 든 경로거나, 줄이 덧붙어 깨진 것이다. 가리키는 곳이 없으면 끝줄을 떼고 다시 본다
      [[ "$link" == *$'\n'* ]] || break
      admin="${link#gitdir: }"; [[ "$admin" == /* ]] || admin="$1/$admin"
      confirmed_gone "$admin" || break
      link="${link%$'\n'*}"
    done
    admin="${link#gitdir: }"
    if [[ -z "$admin" || "$admin" == "$link" ]]; then
      unsure="폴더의 .git 파일이 worktree 의 꼴이 아니"
    else
      [[ "$admin" == /* ]] || admin="$1/$admin"
      common=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) && [[ -d "$common" ]] \
        || { echo "이 저장소의 git 폴더를 찾지 못해 이 저장소의 사본인지 모른다"; return 0; }
      if [[ "$(basename "$(dirname "$admin")")" == worktrees && "$(dirname "$(dirname "$admin")")" -ef "$common" ]]; then
        if [[ ! -e "$admin" ]]; then
          confirmed_gone "$admin" && return 1
          echo "이 저장소의 worktree 인데 관리 폴더가 남아 있는지 알 수 없어 브랜치를 쥐었는지 확인하지 못했다"; return 0
        fi
        without_repo_env git --git-dir="$admin" symbolic-ref -q HEAD >/dev/null 2>&1 || rc=$?   # 0 브랜치 · 1 브랜치 없음 · 그 밖은 모름
        case "$rc" in
          0) echo "이 저장소의 브랜치를 쥔 worktree 다" ;;
          1) return 1 ;;
          *) echo "이 저장소의 worktree 인데 HEAD 를 읽지 못해 브랜치를 쥐었는지 확인하지 못했다" ;;
        esac
        return 0
      fi
      [[ ! -e "$admin" ]] || { echo "폴더의 .git 이 이 저장소의 worktree 가 아닌 곳을 가리킨다"; return 0; }
      confirmed_gone "$admin" || { echo "폴더의 .git 이 가리키는 곳이 있는지 알 수 없어 누구의 것인지 모른다"; return 0; }
      unsure="폴더의 .git 이 가리키는 곳을 찾을 수 없"
    fi
  fi
  wt_registered_branch "$1" >/dev/null || rc=$?
  case "$rc" in
    0) return 1 ;;
    1) echo "${unsure}고 이 저장소에 등록돼 있지도 않아 누구의 것인지 모른다" ;;
    *) echo "${unsure}고 등록된 worktree 목록도 읽지 못해 누구의 것인지 모른다" ;;
  esac
}

# 폴더 안에 그 이름이 글자 그대로 있나 — 대소문자를 구분하지 않는 파일시스템에서 `qg-base-x` 가
# `QG-Base-x` 를 열어 주는 것을 자기 것으로 착각하지 않기 위함.
has_exact_entry() {   # <dir> <name>
  [[ -n "$(find "$1" -mindepth 1 -maxdepth 1 -name "$2" -print 2>/dev/null)" ]]
}

# 세션 id 앞 8자를 검증해 낸다.
sid_short_of() {   # <session-id>
  local s="${1:0:8}"
  [[ -n "$s" ]] || die "empty session-id"
  case "$s" in
    *[!A-Za-z0-9_-]*) die "bad session-id (A-Z a-z 0-9 _ - 만 허용): $1" ;;
  esac
  printf '%s\n' "$s"
}

# 작업 자리 약속(shared/workspace/workspace-convention.md) — 만든 사본의 주인을 레포 설정에 적고, 지우면 그 기록도 지운다.
# 기록은 덤이다: 실패해도 이 스크립트의 rc · 표준 출력을 바꾸지 않고 경고 한 줄만 표준 오류로 낸다.
# workspace.py 의 성공 줄(devbrew.worktree.<이름>)은 표준 출력이 만든 경로여야 하므로 버린다.
# 지울 때는 지우기 전에 ws_admin_name 으로 잡아 둔 관리 이름을 준다(disown --name). 이름이 없거나
# 레포를 못 찾으면(폴더가 이미 없다 · 링크된 worktree 의 맨 위가 아니다 · 지금 폴더에서 레포를 못 찾았다)
# 경로로 짐작하는 disown --worktree 로 떨어진다.
# 경고에는 표준 오류의 마지막 빈 줄 아닌 줄을 싣는다 — traceback · argparse 오류는 사유가 끝 줄에 있다. 그런 줄이 없으면 종료 코드를 싣는다.
ws_record() {   # own <worktree> <purpose 글> | disown <worktree> [<관리 이름>]
  local verb="$1" wt="$2" extra="${3:-}" err top why rc=0
  local -a args run=(python3 -I -X utf8 "$(dirname "${BASH_SOURCE[0]}")/workspace.py")
  if [[ "$verb" == own ]]; then
    args=(own --worktree "$wt" --purpose "$extra"); run=(without_repo_env "${run[@]}")
  else
    top=$(git rev-parse --show-toplevel 2>/dev/null) || top=""   # 지운 뒤에도 레포를 찾게 레포를 준다
    if [[ -n "$extra" && -n "$top" ]]; then
      args=(disown --name "$extra" --repo "$top")
    else
      args=(disown --worktree "$wt")
      [[ -n "$top" ]] && args+=(--repo "$top")
    fi
  fi
  err=$("${run[@]}" "${args[@]}" 2>&1 >/dev/null) || rc=$?
  [[ "$rc" -ne 0 ]] || return 0
  why=$(printf '%s\n' "$err" | sed '/^[[:space:]]*$/d' | tail -1)
  echo "qg-worktree: 주인 기록을 $([[ "$verb" == own ]] && echo 남기지 || echo 지우지) 못했다 — 계속한다: ${why:-종료 코드 $rc}" >&2
  return 0
}

# 링크된 worktree 의 맨 위면 git 관리 이름(`<공통 git 폴더>/worktrees/<이름>` 의 <이름>)을 낸다. 아니면 rc 1 —
# .git 파일이 깨진 사본은 바깥 worktree 로 풀리므로 맨 위인지 함께 본다(바깥 것의 이름을 잡지 않게).
ws_admin_name() {   # <worktree>
  local want out gd cm top
  want=$(cd "$1" 2>/dev/null && pwd -P) || return 1
  out=$(without_repo_env git -C "$want" rev-parse --path-format=absolute --git-dir --git-common-dir --show-toplevel 2>/dev/null) \
    || return 1
  { IFS= read -r gd; IFS= read -r cm; IFS= read -r top; } <<<"$out"
  gd=$(cd "$gd" 2>/dev/null && pwd -P) || return 1
  cm=$(cd "$cm" 2>/dev/null && pwd -P) || return 1
  top=$(cd "$top" 2>/dev/null && pwd -P) || return 1
  [[ "$top" == "$want" && "$gd" != "$cm" && "$(dirname "$gd")" == "$cm/worktrees" ]] || return 1
  basename "$gd"
}

# 폴더가 없어진 사본의 등록과 주인 기록을 지운다. 등록이 없으면 할 일이 없다. `git worktree prune` 은 쓰지 않는다 — 잠시
# 보이지 않는(외장 디스크) 다른 worktree 의 등록과 index 까지 지운다.
drop_registration() {   # <path>
  local rc=0 err
  wt_registered_branch "$1" >/dev/null || rc=$?
  [[ "$rc" -ne 1 ]] || return 0
  [[ "$rc" -eq 0 ]] || die "등록된 worktree 목록을 읽지 못해 등록이 남았는지 모른다: $1 — $(git worktree list --porcelain 2>&1 >/dev/null | tail -1)"
  holds_branch "$1" && die "자기 이름의 등록이 브랜치를 쥐고 있다(폴더는 없다) — 지우지 않는다: $1"
  ws_record disown "$1"   # 등록이 있어야 관리 이름을 찾는다
  err=$(git worktree remove --force --force "$1" 2>&1 >/dev/null) || die "worktree 등록을 지우지 못했다: $1 — $(printf '%s\n' "$err" | tail -1)"
}

# 앞 실행이나 실패한 만들기가 남긴 같은 이름의 사본을 치운다. 부모 폴더가 아예 없으면 할 일이 없다. 부모를 끝까지 풀었을 때
# 기대한 자리가 아니면(링크로 리포 안 다른 곳 · 밖을 가리킨다) 지우지 않고 멈춘다.
# 링크는 링크만 지운다 · 브랜치를 쥔 등록된 worktree 와 foreign_copy_reason 이 까닭을 낸 폴더는 지우지 않고 멈춘다 · 그 밖은 지운다.
clear_stale_copy() {   # <path> <expected-parent>
  local wt="$1" want_parent="$2" real_parent name why
  real_parent=$(cd "$(dirname "$wt")" 2>/dev/null && pwd -P) || return 0
  [[ "$real_parent" == "$want_parent" ]] \
    || die "일회용 트리 자리가 기대한 곳이 아니다(링크?) — 지우지 않는다: $(dirname "$wt") -> $real_parent"
  if [[ -L "$wt" || -e "$wt" ]]; then
    has_exact_entry "$real_parent" "$(basename "$wt")" \
      || die "이름이 대소문자만 다른 항목이다 — 지우지 않는다: $wt"
  fi
  if [[ -L "$wt" ]]; then
    rm -f -- "$wt" || die "앞 실행이 남긴 링크를 지우지 못했다: $wt"
  elif [[ -e "$wt" ]]; then
    holds_branch "$wt" && die "자기 이름의 사본이 브랜치를 쥐고 있다 — 지우지 않는다: $wt"
    why=$(foreign_copy_reason "$wt") && die "${why} — 지우지 않는다: $wt"
    name=$(ws_admin_name "$wt") || name=""
    # 테스트나 모듈 캐시가 남긴 읽기 전용 폴더의 권한을 푼다(링크는 따라가지 않는다). 맨 위를 열 수 없으면 .git 을 읽지 못해
    # 옛 등록만 보고 넘어온 남의 폴더일 수 있다 — 그때는 풀지 않는다
    [[ ! -r "$wt" || ! -x "$wt" ]] || find "$wt" -type d -user "$(id -u)" ! -perm -700 -exec chmod u+rwx {} \; 2>/dev/null
    git worktree remove --force --force "$wt" >/dev/null 2>&1 || rm -rf -- "$wt" \
      || die "일회용 트리를 지우지 못했다: $wt"
    ws_record disown "$wt" "$name"
  fi
  drop_registration "$wt"
}

# `git worktree add` — codex 용 복사본은 훅 없이, sparse checkout 이어도 모두 담는다. 훅이 만든 추적되지 않는 .env 는
# 빼지도 막지도 못하고, sparse 면 커밋에 있는 파일이 빠진다. 설정 파일은 바꾸지 않고 이 명령들에만 준다.
# 설정에 적은 훅(`hook.<이름>.command`)은 core.hooksPath 를 따르지 않아, post-checkout 을 부르지 않는 reset 으로 채운다.
add_worktree() {   # <path> <sha> <prefix>
  if [[ "$3" != codex ]]; then env -u GIT_INDEX_FILE git worktree add --detach "$1" "$2"; return; fi   # 켜져 있으면 사용자의 index 에 쓴다
  local -a plain=(-c core.hooksPath=/dev/null -c core.sparseCheckout=false)
  local top
  git "${plain[@]}" worktree add --detach --no-checkout "$1" "$2" || return 1
  # 복사본은 사용자의 레포 안에 있어, .git 파일이 없으면 git 이 그 레포로 푼다. 되돌리기 전에 복사본을 가리키는지 본다
  top=$(without_repo_env git -C "$1" rev-parse --show-toplevel) || return 1
  [[ "$top" -ef "$1" ]] || { echo "git 이 복사본이 아니라 다른 폴더를 가리킨다: $top" >&2; return 1; }
  without_repo_env git -C "$1" "${plain[@]}" reset --hard --no-recurse-submodules
}

# 주어진 커밋에 detached 된 일회용 워크트리를 `<top>/.claude/worktrees/qg-<prefix>-<sid8>[-<실행 id>]` 에 만든다.
# 그 폴더는 사용자 · 리더의 worktree 와 함께 쓰므로 자기 이름 꼴만 다룬다.
# 세 소비자가 공유한다: `create-baseline`(기준선 축 = merge_base, 선언 경로는 경계) 과
# `create-head`(HEAD 축 = seal-worktree.sh 가 봉인한 커밋, 선언 경로(`--topic`)는
# topic-head.sh 가 합친 커밋), `create-codex`(codex 가 일할 복사본 = 부른 쪽이 준 커밋).
# `create-codex` 는 실행 id 를 넷째 인자로 줘 이름 끝에 붙인다 — 다른 실행의 복사본을 지우지 않는다.
#
# **working-tree 오버레이를 하지 않는다** — 차등의 두 축은 커밋
# 상태 그대로여야 의미가 산다. 기준선이 HEAD 의 미커밋 변경을 물면 차등이
# 사라진다.
make_detached_worktree() {   # <sha> <session-id> <prefix> [<실행 id>] → 워크트리 절대경로 emit
  local sha="$1" sid="$2" prefix="$3" run="${4:-}"
  local sid_short main_root parent wt p_anc err why
  why="$(git rev-parse --show-toplevel 2>&1 >/dev/null)" || die "git 이 이 폴더의 레포를 열지 못했다: ${why%%$'\n'*}"
  git rev-parse --verify --quiet "$sha^{commit}" >/dev/null 2>&1 \
    || die "not a commit: $sha"
  sid_short=$(sid_short_of "$sid") || exit 2
  main_root=$(git rev-parse --show-toplevel) || die "작업 트리 맨 위를 다시 읽지 못했다"
  main_root=$(cd "$main_root" && pwd -P) || die "cd failed: $main_root"
  parent="$main_root/.claude/worktrees"
  # 리뷰 대상 리포가 커밋한 `.claude` 심볼릭 링크가 리포 밖을 가리키면 아래 강제 삭제가 리포 밖에서 일어난다.
  # 만들기 전에 가장 깊은 기존 조상을, 만든 뒤에 parent 를 정규화해 main_root 아래인지 본다.
  p_anc="$parent"
  while [[ -n "$p_anc" && "$p_anc" != "/" && ! -d "$p_anc" ]]; do p_anc=$(dirname "$p_anc"); done
  p_anc=$(cd "$p_anc" && pwd -P) || die "cd failed: $p_anc"
  case "$p_anc/" in
    "$main_root"/*) ;;
    *) die "일회용 트리 자리가 리포 밖을 가리킨다 — 만들지 않는다: $parent -> $p_anc" ;;
  esac
  mkdir -p "$parent" || die "cannot create $parent"
  parent=$(cd "$parent" && pwd -P) || die "cd failed: $parent"
  [[ "$parent" == "$main_root/.claude/worktrees" ]] \
    || die "일회용 트리 자리가 기대한 곳이 아니다(링크?) — 만들지 않는다: $parent"
  wt="$parent/qg-${prefix}-${sid_short}${run:+-$run}"

  # 새 자리의 같은 이름은 일회용이다. 앞 실행이 남긴 것은 지우고 다시 만든다 —
  # 남겨 두면 그 세션은 다음 차등에서 트리를 못 만든다(R23).
  clear_stale_copy "$wt" "$parent"
  err=$(mktemp "${TMPDIR:-/tmp}/qg-worktree-err.XXXXXX") || die "임시 파일을 만들지 못했다"   # 파이프로 받으면, 훅이 남긴 배경 프로세스가 끝날 때까지 멈춘다
  # 열자마자 이름을 지운다 — 부른 쪽이 제한 시간에 SIGKILL 로 끊으면 뒤의 지우는 줄도 trap 도 돌지 못한다
  exec 8>"$err" 9<"$err" || { rm -f -- "$err"; die "임시 파일을 열지 못했다"; }
  rm -f -- "$err"
  if ! add_worktree "$wt" "$sha" "$prefix" >/dev/null 2>&8 8>&- 9<&-; then
    # git 과 훅이 쓴 글이라 끝 한 줄만 따옴표로 묶어 옮긴다
    echo "qg-worktree: git worktree add failed (${prefix}: $wt) — $(python3 -I -X utf8 -c '
import sys
lines = [l for l in sys.stdin.buffer.read().decode("utf-8", "replace").splitlines() if l.strip()]
print(repr(lines[-1].strip()[:300] if lines else ""))' <&9)" >&2
    # post-checkout 훅이 실패하면 git 은 실패를 내면서도 worktree 를 남긴다. 치우지 못하면 clear_stale_copy 가 알리고 끝낸다
    clear_stale_copy "$wt" "$parent"
    exit 2
  fi
  exec 8>&- 9<&-
  ws_record own "$wt" "qg-${prefix}"
  printf '%s\n' "$wt"
}

# codex 용 복사본에서 뺄 것을 빼고 이을 것을 잇는다. 실패하면 사유를 표준 오류로 내고 rc 0 이 아니다.
#   뺀다 — 이름 한 마디가 .codex · .agents 인 경로와, 봉인이 담은 아직 커밋하지 않은 .env · .env.*(폴더면 그 안까지).
#          봉인이 아닌 커밋(브랜치 · 범위 리뷰)에 든 것은 커밋한 것이라 남긴다.
#          이름은 casefold 로 견준다(대소문자를 구분하지 않는 파일시스템은 `.Codex` 도 `.codex` 로 연다). index 에 skip-worktree 로
#          표시하고 지워서 git 상태는 깨끗하고 `git show` 로는 읽힌다.
#   잇는다 — git 이 무시하는 의존성 폴더와 --link 경로. 복사본에 이미 있는 자리는 건드리지 않는다.
# 커밋이 폴더 자리에 링크를 심었을 수 있다 — 링크를 거치는 자리에서는 지우지도 만들지도 않는다.
trim_and_link_codex_copy() {   # <레포 맨 위> <복사본> <커밋> [<--link 경로>...]
  python3 -I -X utf8 - "$@" <<'PY'
import os, shutil, subprocess, sys

ROOT, COPY, COMMIT = sys.argv[1:4]
ASKED = sys.argv[4:]
DEPS = ("node_modules", ".venv", "venv", "vendor")


def fail(msg):
    print(f"qg-worktree: create-codex — {msg}", file=sys.stderr)
    sys.exit(2)


def git(cwd, *args, stdin=b""):
    env = {k: v for k, v in os.environ.items() if cwd != COPY or k not in REPO_VARS}   # 까닭은 without_repo_env 에
    r = subprocess.run(["git", "-C", cwd, "-c", "core.hooksPath=/dev/null", *args], input=stdin, capture_output=True, env=env)
    if r.returncode != 0:
        fail(f"git {args[0]} 실패(rc={r.returncode}): {r.stderr.decode('utf-8', 'replace').strip()}")
    return [os.fsdecode(p) for p in r.stdout.split(b"\0") if p]


REPO_VARS = subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True).stdout.split()
if not REPO_VARS:
    fail("git 의 환경 변수 이름을 묻지 못했다")


def planted(path):
    """.codex · .agents 마디까지의 앞부분. 없으면 None."""
    parts = path.split("/")
    for i, part in enumerate(parts):
        if part.casefold() in (".codex", ".agents"):
            return "/".join(parts[: i + 1])
    return None


def is_env(path):
    return any(part == ".env" or part.startswith(".env.") for part in path.casefold().split("/"))


def parent_is_plain(rel):
    """복사본에서 rel 의 부모가 모두 진짜 폴더이거나 아직 없으면 참."""
    cur = COPY
    for part in rel.split("/")[:-1]:
        cur = os.path.join(cur, part)
        if os.path.lexists(cur) and (os.path.islink(cur) or not os.path.isdir(cur)):
            return False
    return True


def sealed(commit):
    """이 커밋에 담긴 봉인들의 (봉인, 부모). seal-worktree.sh 는 늘 이 메시지로 적고, combine-tips.sh 는 봉인을 부모로 품는다.
    남이 같은 메시지로 적은 커밋이면 덜 담을 뿐이다."""
    head, _, message = b"\0".join(map(os.fsencode, git(ROOT, "cat-file", "commit", commit))).partition(b"\n\n")
    parents = [line[7:].decode() for line in head.split(b"\n") if line.startswith(b"parent ")]
    if message == b"qg: sealed\n":
        return [(commit, parent) for parent in parents[:1]]
    return [found for p in parents for found in sealed(p)] if message.startswith(b"qg: combine step ") else []


def uncommitted_env():
    """봉인이 담은, 아직 커밋하지 않은 .env · .env.*. 봉인한 뒤에 작업 폴더에서 바뀌었을 수 있어 봉인과 지금 상태를 함께 본다."""
    seals = sealed(COMMIT)
    if not seals:
        return set()
    names = [p for seal, parent in seals for p in git(ROOT, "diff-tree", "-r", "-z", "--no-renames", "--name-only", "--diff-filter=A", parent, seal)]
    # 꼴은 「XY 경로」 다. 추적하지 않으면 ??, 더하기만 하고 커밋하지 않았으면 한 칸이 A 다
    status = git(ROOT, "--no-optional-locks", "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all", "--ignore-submodules=all")
    names += [s[3:] for s in status if s[:2] == "??" or "A" in s[:2]]
    return {name for name in names if is_env(name)}


def trim():
    new_env = uncommitted_env()
    drop = [p for p in git(COPY, "ls-files", "-z") if planted(p) or p in new_env]
    if not drop:
        return
    git(COPY, "update-index", "--skip-worktree", "-z", "--stdin",
        stdin=b"".join(os.fsencode(p) + b"\0" for p in drop))
    for rel in sorted({planted(p) or p for p in drop}):
        dst = os.path.join(COPY, rel)
        if not parent_is_plain(rel) or not os.path.lexists(dst):
            continue
        if os.path.isdir(dst) and not os.path.islink(dst):
            shutil.rmtree(dst)
        else:
            os.unlink(dst)
        folder = os.path.dirname(rel)
        while is_env(folder) and not os.listdir(os.path.join(COPY, folder)):   # 빼고 나서 빈 .env 폴더
            os.rmdir(os.path.join(COPY, folder))
            folder = os.path.dirname(folder)


def link(rel):
    """복사본에 이미 있는 자리면 잇지 않고 거짓을 낸다."""
    dst = os.path.join(COPY, rel)
    if os.path.lexists(dst):
        return False
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    os.symlink(os.path.join(ROOT, rel), dst)
    return True


def asked_rel(path):
    rel = os.path.normpath(path)
    src = os.path.join(ROOT, rel)
    if not os.path.lexists(src):
        fail(f"--link 경로가 없다: {path}")
    real_root = os.path.realpath(ROOT)
    if os.path.isabs(rel) or rel.split("/")[0] in (".", "..") \
            or not os.path.realpath(src).startswith(real_root + "/"):
        fail(f"--link 가 레포 밖이거나 레포 맨 위다: {path}")
    if planted(rel) or (is_env(rel) and not os.path.isdir(src)):
        fail(f"--link 가 복사본에서 빼는 이름이다: {path}")
    if not parent_is_plain(rel):
        fail(f"--link 자리의 부모가 복사본에서 폴더가 아니다: {path}")
    return rel


try:
    trim()
    for asked in ASKED:
        if not link(asked_rel(asked)):
            print(f"qg-worktree: --link 를 잇지 않았다 — 복사본에 이미 있는 경로다: {asked}", file=sys.stderr)
    for entry in git(ROOT, "ls-files", "--others", "--ignored", "--exclude-standard", "--directory", "-z"):
        found = entry.rstrip("/")
        if found.rsplit("/", 1)[-1] in DEPS and os.path.isdir(os.path.join(ROOT, found)) \
                and not planted(found) and parent_is_plain(found):
            link(found)
except OSError as exc:
    fail(f"복사본을 다듬지 못했다: {exc}")
PY
}

case "${1:-}" in
  create-baseline)
    # 기준선 축(merge_base). 같은 worktrees/ 네임스페이스에 만들어 remove 가드를
    # 그대로 받는다. 본문은 `make_detached_worktree` 가 `create-head` 와 공유한다.
    [[ $# -eq 3 ]] || die "usage: create-baseline <merge-base-sha> <session-id>"
    make_detached_worktree "$2" "$3" base
    ;;
  create-head)
    # HEAD 축(봉인 커밋). **봉인 확인 (assert-equality)** — 인자가 선언된 자유 변수가
    # 되면 형제 `create-baseline "$merge_base" <sid>` 와 인자 모양이 같아, `$merge_base`
    # 를 넘기는 실수 하나로 HEAD 축이 기준선의 바이트 복사본이 되고 전 unit 이 STILL_GREEN
    # 으로 접힌다. 그래서 지금 봉인을 **다시 떠서** 트리를 대조한다 — 기대 OID 를
    # 오케스트레이터가 따로 옮겨 적지 않으므로 대조 양쪽이 같은 전사에서 나오지 않는다.
    # 대조는 거부만 할 수 있고 선택은 못 한다: 값의 출처는 여전히 호출자다.
    # 선언 경로(--topic)의 HEAD 축은 봉인이 아니라 «봉인 + 구성원 끝점»을 합친 트리다.
    # 같은 규율 — 기대 트리를 지금 다시 도출해 대조한다(topic-head.sh 가 봉인부터 다시 뜬다).
    # 범위 경로(--range)의 HEAD 축은 resolve-range.sh 가 실행 시작에 얼린 끝 커밋이다.
    # 지금 작업 트리 · ref 를 다시 뜨지 않는다 — 실행 중 fetch 로 ref 가 움직여도 얼린 값만 받는다.
    ch_topic="" ch_range="" ch_sha="$2"
    if [[ $# -eq 5 && "$4" == "--topic" && -n "$5" ]]; then
      ch_topic="$5"
    elif [[ $# -eq 5 && "$4" == "--range" && -n "$5" ]]; then
      ch_range="$5"
    elif [[ $# -ne 3 ]]; then
      die "usage: create-head <sealed-sha> <session-id> [--topic <topic-key> | --range <range-scope-file>]"
    fi
    why="$(git rev-parse --show-toplevel 2>&1 >/dev/null)" || die "git 이 이 폴더의 레포를 열지 못했다: ${why%%$'\n'*}"
    git rev-parse --verify --quiet "$2^{commit}" >/dev/null \
      || die "not a commit: $2"
    if [[ -n "$ch_range" ]]; then
      [[ -f "$ch_range" ]] \
        || die "range scope not ok: 범위 파일이 없다 — $ch_range"
      ch_r_mode=$(sed -n 's/^mode: //p' "$ch_range" | head -1)
      ch_r_status=$(sed -n 's/^status: //p' "$ch_range" | head -1)
      ch_r_start=$(sed -n 's/^start: //p' "$ch_range" | head -1)
      ch_r_end=$(sed -n 's/^end: //p' "$ch_range" | head -1)
      [[ "$ch_r_mode" == "range" && "$ch_r_status" == "ok" ]] \
        || die "range scope not ok (mode: ${ch_r_mode:-?}, status: ${ch_r_status:-?}) — 풀린 범위가 없어 HEAD 축을 만들지 않는다"
      [[ -n "$ch_r_start" && "$ch_r_start" != "-" && -n "$ch_r_end" && "$ch_r_end" != "-" \
         && "$ch_r_start" != "$ch_r_end" ]] \
        || die "range scope not ok (start: ${ch_r_start:-?}, end: ${ch_r_end:-?}) — 시작 · 끝이 둘 다 있고 달라야 한다"
      [[ "$(git rev-parse --verify --quiet "$2^{commit}")" == "$ch_r_end" ]] \
        || die "range end mismatch: '$2' is not the frozen end commit ($ch_r_end) — the HEAD axis must be built from the range file's end, not from the start, a moved ref, or a stale value"
      # 확인한 값으로 만든다 — 인자가 ref 이름이면 확인과 만들기 사이에 움직일 수 있다.
      ch_sha="$ch_r_end"
    elif [[ -z "$ch_topic" ]]; then
      ch_expected=$(bash "$(dirname "${BASH_SOURCE[0]}")/seal-worktree.sh" seal "$3") \
        || die "cannot re-seal the working tree to verify the HEAD axis"
      [[ "$(git rev-parse "$2^{tree}")" == "$(git rev-parse "$ch_expected^{tree}")" ]] \
        || die "sealed-sha mismatch: tree of '$2' is not the tree of the working tree sealed now — the HEAD axis must be built from the seal, not from merge_base or a stale seal"
    else
      ch_out=$(bash "$(dirname "${BASH_SOURCE[0]}")/topic-head.sh" "$3" --topic "$ch_topic") \
        || die "cannot re-derive the topic HEAD axis"
      ch_status=$(printf '%s\n' "$ch_out" | sed -n 's/^status: //p' | head -1)
      ch_reason=$(printf '%s\n' "$ch_out" | sed -n 's/^reason: //p' | head -1)
      [[ "$ch_status" == "ok" ]] \
        || die "topic HEAD axis is not derivable now (status: ${ch_status:-?} — ${ch_reason:--}) — no combined tree to verify against"
      ch_tree=$(printf '%s\n' "$ch_out" | sed -n 's/^tree: //p' | head -1)
      [[ "$(git rev-parse "$2^{tree}")" == "$ch_tree" ]] \
        || die "head-commit mismatch: tree of '$2' is not the combined topic tree derived now — the topic HEAD axis must be built from topic-head.sh's head_commit, not from the seal alone, the boundary, or a stale value"
    fi

    make_detached_worktree "$ch_sha" "$3" head
    ;;
  create-codex)
    cx_usage="usage: create-codex <commit> <session-id> <run-id> [--link <레포 기준 경로>]..."
    [[ $# -ge 4 ]] || die "$cx_usage"
    cx_sha="$2" cx_sid="$3" cx_run="$4" cx_links=()
    [[ "$cx_run" =~ ^[0-9a-f]{8}$ ]] || die "bad run-id (소문자 16진수 8자): $cx_run"
    shift 4
    while [[ $# -gt 0 ]]; do
      [[ "$1" == "--link" && -n "${2:-}" ]] || die "$cx_usage"
      cx_links+=("$2"); shift 2
    done
    cx_wt=$(make_detached_worktree "$cx_sha" "$cx_sid" codex "$cx_run") || exit 2
    cx_top="${cx_wt%/.claude/worktrees/*}"
    if ! trim_and_link_codex_copy "$cx_top" "$cx_wt" "$cx_sha" ${cx_links[@]+"${cx_links[@]}"}; then
      clear_stale_copy "$cx_wt" "$cx_top/.claude/worktrees"
      die "codex 용 복사본을 만들지 못했다"
    fi
    printf '%s\n' "$cx_wt"
    ;;
  remove)
    [[ $# -eq 2 ]] || die "usage: remove <abs-path>"
    target="$2"
    # 받는 것: <repo>/.claude/worktrees/ 의 qg-(base|head)-<1~8자> · qg-codex-<1~8자>-<실행 id 8자> 뿐.
    # 그 폴더는 사용자 worktree 와 함께 쓴다 — 이름이 자기 꼴이 아니면 거부한다.
    repo_root=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
    # Canonicalize repo_root to resolve symlinks (macOS /var → /private/var)
    repo_root=$(cd "$repo_root" && pwd -P) || die "cd failed: $repo_root"
    # 마지막 성분은 풀지 않는다(링크는 링크로 본다). 부모는 가장 깊은 실재 조상을 풀어 붙인다.
    t_name=$(basename "$target")
    t_path=$(dirname "$target") t_suffix=""
    while [[ -n "$t_path" && ! -d "$t_path" && "$t_path" != "/" && "$t_path" != "." ]]; do
      t_suffix="/$(basename "$t_path")$t_suffix"
      t_path=$(dirname "$t_path")
    done
    if [[ -d "$t_path" ]]; then
      t_path=$(cd "$t_path" && pwd -P) || die "cd failed: $t_path"
    fi
    t_parent="$t_path$t_suffix"
    target_real="$t_parent/$t_name"
    scope_ok=0
    case "$t_parent" in
      "$repo_root/.claude/worktrees")
        [[ "$t_name" =~ ^qg-((base|head)-[A-Za-z0-9_-]{1,8}|codex-[A-Za-z0-9_-]{1,8}-[0-9a-f]{8})$ ]] && scope_ok=1 ;;
    esac
    [[ "$scope_ok" -eq 1 ]] || die "refuse to remove outside namespace: $target"
    if [[ -L "$target_real" || -e "$target_real" ]]; then
      has_exact_entry "$t_parent" "$t_name" \
        || die "이름이 대소문자만 다른 항목이다 — 지우지 않는다: $target"
    fi
    if [[ -L "$target_real" ]]; then
      rm -f -- "$target_real" || die "링크를 지우지 못했다: $target"   # 링크만 지운다 — 가리키는 곳은 건드리지 않는다
    fi
    if [[ ! -d "$target_real" ]]; then   # 이미 없어도 rc 0 이다
      [[ -e "$target_real" ]] || drop_registration "$target_real"
      exit 0
    fi
    holds_branch "$target_real" && die "브랜치를 쥔 worktree 라 지우지 않는다: $target"
    t_why=$(foreign_copy_reason "$target_real") && die "${t_why} — 지우지 않는다: $target"
    # 들어갈 수 없는 폴더는 git 도 아래의 find 도 열지 못한다. 위에서 링크가 아니고 이 저장소에 등록된 자리인 것을 봤다.
    # 꺼져 있던 소유자 권한(읽기 · 들어가기)만 켠다 — 남의 폴더로 드러나면 그것을 도로 끈다
    t_mode=$(ls -ld "$target_real") t_opened=""
    [[ "${t_mode:1:1}" == r ]] || t_opened=r
    [[ "${t_mode:3:1}" == [xs] ]] || t_opened+=x
    [[ -z "$t_opened" ]] || chmod "u+$t_opened" "$target_real" 2>/dev/null || t_opened=""
    # 한 번 더 부른다 — 열 수 없던 폴더는 등록만 보고 넘어왔고, 옛 등록이 남은 자리의 남의 폴더일 수 있다. 이제는 .git 을 읽는다
    if t_why=$(foreign_copy_reason "$target_real"); then
      [[ -z "$t_opened" ]] || chmod "u-$t_opened" "$target_real"
      die "${t_why} — 지우지 않는다: $target"
    fi
    t_admin=$(ws_admin_name "$target_real") || t_admin=""   # 지우기 전에 관리 이름을 잡아 둔다
    # 테스트나 모듈 캐시가 남긴 읽기 전용 폴더는 그대로는 지워지지 않는다. find 는 링크를 따라가지 않으므로 이은 폴더는 건드리지 않는다
    find "$target_real" -type d -user "$(id -u)" ! -perm -700 -exec chmod u+rwx {} \; 2>/dev/null
    git worktree remove --force --force "$target_real" 2>/dev/null \
      || rm -rf -- "$target_real" \
      || die "rm -rf fallback also failed: $target"  # fallback when git lost track
    ws_record disown "$target_real" "$t_admin"
    drop_registration "$target_real"
    ;;
  own-paths)
    # 이 세션의 등록된 사본의 레포 기준 상대 경로를 한 줄씩 낸다(없으면 빈 출력). 봉인 · 리뷰 범위 · 지문이 쓴다.
    [[ $# -eq 2 ]] || die "usage: own-paths <session-id>"
    op_sid=$(sid_short_of "$2") || exit 2
    op_why="$(git rev-parse --show-toplevel 2>&1 >/dev/null)" || die "git 이 이 폴더의 레포를 열지 못했다: ${op_why%%$'\n'*}"
    op_top=$(git rev-parse --show-toplevel) || die "작업 트리 맨 위를 다시 읽지 못했다"
    op_top=$(cd "$op_top" && pwd -P) || die "cd failed: $op_top"
    op_names=("qg-base-$op_sid" "qg-head-$op_sid")
    for op_p in "$op_top/.claude/worktrees/qg-codex-$op_sid-"*; do   # codex 복사본은 실행마다 하나라 여럿일 수 있다
      [[ "${op_p##*/}" =~ ^qg-codex-"$op_sid"-[0-9a-f]{8}$ ]] && op_names+=("${op_p##*/}")
    done
    for op_name in "${op_names[@]}"; do
      op_rel=".claude/worktrees/$op_name"
      [[ -d "$op_top/$op_rel" && ! -L "$op_top/$op_rel" ]] || continue
      has_exact_entry "$op_top/.claude/worktrees" "$op_name" || continue   # 대소문자만 다른 사용자 worktree 는 자기 것이 아니다
      op_br=$(wt_registered_branch "$op_top/$op_rel") || continue
      [[ "$op_br" == "-" ]] && printf '%s\n' "$op_rel"
    done
    exit 0
    ;;
  memo-init)
    # 실행 안 메모 — 한 번의 /quality-gates:quality-pipeline 동안 기준선 행 · 배정 · 대조 산출을 담는다. 검사 대상 트리
    # 밖이어야 봉인(HEAD 축)에 섞이지 않는다(R6).
    [[ $# -eq 2 ]] || die "usage: memo-init <project-dir>"
    why="$(git -C "$2" rev-parse --show-toplevel 2>&1 >/dev/null)" || die "git 이 이 폴더의 레포를 열지 못했다: $2 — ${why%%$'\n'*}"
    root=$(git -C "$2" rev-parse --show-toplevel) || die "작업 트리 맨 위를 다시 읽지 못했다"
    root=$(cd "$root" && pwd -P) || die "cd failed: $root"
    memo=$(mktemp -d "${TMPDIR:-/tmp}/qg-memo.XXXXXX") || die "메모 디렉토리를 만들지 못했다"
    memo_p=$(cd "$memo" && pwd -P) || { rmdir "$memo"; die "메모 디렉토리를 해소하지 못했다: $memo"; }
    case "$memo_p/" in
      "$root"/*) rmdir "$memo"; die "메모가 검사 대상 트리 안에 생긴다($memo_p) — TMPDIR 을 $root 밖으로 두고 다시 실행하라" ;;
    esac
    : > "$memo_p/.qg-memo" || { rmdir "$memo"; die "메모 표지를 쓰지 못했다: $memo_p"; }
    printf '%s\n' "$memo_p"
    ;;
  memo-drop)
    [[ $# -eq 2 ]] || die "usage: memo-drop <memo-dir>"
    [[ -e "$2" ]] || exit 0
    # 표지는 리뷰 대상 리포도 심을 수 있다. memo-init 이 만든 모양(자리·이름·일반 파일 표지)만 지운다.
    md="${2%/}"
    case "$md" in
      */qg-memo.??????) ;;
      *) die "qg 메모 이름이 아니다 — 지우지 않는다: $2" ;;
    esac
    [[ -d "$md" && ! -L "$md" ]] || die "qg 메모가 아니다 — 지우지 않는다: $2"
    [[ -f "$md/.qg-memo" && ! -L "$md/.qg-memo" ]] || die "qg 메모가 아니다(표지 없음 또는 링크) — 지우지 않는다: $2"
    md_parent=$(cd "$(dirname "$md")" && pwd -P) || die "cd failed: $md"
    md_tmp=$(cd "${TMPDIR:-/tmp}" && pwd -P) || die "TMPDIR 을 해소하지 못했다: ${TMPDIR:-/tmp}"
    [[ "$md_parent" == "$md_tmp" ]] || die "qg 메모가 만들어지는 자리가 아니다 — 지우지 않는다: $2"
    rm -rf -- "$2" || die "메모를 지우지 못했다: $2"
    ;;
  *)
    die "unknown subcommand: ${1:-}"
    ;;
esac

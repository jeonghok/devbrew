#!/usr/bin/env bash
# resolve-topic.sh — 선언(`Spec:` 커밋 트레일러) → 커밋 집합 → 경계 · 끝점.
#   (설계 2026-09-21 §6.2, AC3·AC4·AC5·AC15·AC16)
#
# Subcommands:
#   detect                -> key: value 4줄 (topic_key · status · reason · base_ref) — 현재 브랜치의 토픽 키
#   resolve <topic-key> [--seal <commit>]
#                         -> key: value 요약 11줄. `--seal` 은 워킹트리를 봉인한 커밋이다 — 끝점 후보에 넣는다
#   commits <topic-key> [--seal <commit>]
#                         -> T 의 커밋 SHA (topo-order), 한 줄에 하나. 봉인 커밋은 넣지 않는다
#
# **사실만 낸다 — 판정하지 않는다.** `resolve-baseline.sh` 와 같은 계약이다:
# 고정 키 집합 · 없는 값은 `-`. `resolve` 는 정상 경로에서 언제나 exit 0(판정은 `status:`
# 값으로 낸다) — `commits` 는 다르다, status != ok 이면 fail-closed 로 exit 3 이다(emit() 첫머리).
# `not-certified` 같은 판정 어휘는 이 층에 없다 — `topic-head.sh` 를 거쳐
# `scope_tuple.py` 가 `status:` 를 판정 사유로 옮긴다.
#
#   status: ok                  선언 경로로 진행
#   status: no-declaration      선언 0 · 또는 선언이 전부 base_ref 에 있다 — 기존 세 모드로 fallback (판정 아님)
#   status: declaration-invalid 선언이 깨졌다 (경로 부재 · 한 브랜치에 여러 키)
#   status: base-unresolved     base_ref 미해결 — 기준선 축을 세울 수 없다
#
#   in_base: 선언 커밋 중 이미 base_ref 의 조상인 수 — 판정 대상이 아니라 기준선이다(AC4 · §6.2.2)
#
# **토픽 키는 트레일러 값 «전체»다 — 조각(`#pr1`)까지 포함한다.** 조각을 무시하는
# 질의를 쓰면 여러 PR 이 한 토픽으로 합쳐진다(설계 §6.2.1 · §16).
#
# **`tips:` 는 콤마-구분이다.** `combine-tips.sh` 에 그대로 넘기지 않는다 — 그쪽은
# 공백-구분 인자를 받는다. 호출부가 변환한다(예: `tr ',' ' '`).
#
# bash 3.2 호환: 배열 대신 공백 구분 문자열을 쓴다.
set -u

die() { echo "resolve-topic: $*" >&2; exit 2; }

SUB="${1:-}"; TOPIC="${2:-}"
case "$SUB" in
  detect)
    [ $# -eq 1 ] || die "usage: resolve-topic.sh detect" ;;
  resolve|commits)
    [ -n "$TOPIC" ] || die "empty topic key" ;;
  *) die "usage: resolve-topic.sh {detect | resolve <topic-key> [--seal <commit>] | commits <topic-key> [--seal <commit>]}" ;;
esac

SEAL=""
if [ "${3:-}" = "--seal" ]; then
  SEAL="${4:-}"
  [ -n "$SEAL" ] || die "--seal needs a commit"
elif [ -n "${3:-}" ]; then
  die "unknown option: $3"
fi

SCRIPT_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"

DECLARED="-"; BRANCHES="-"; BOUNDARY="-"; TIPS="-"; NCOMMITS="-"; BASE_REF="-"
SEAL_ON_TOPIC="-"; IN_BASE="-"
REFUSED="git 이 이 폴더의 레포를 열지 못했다"   # 뒤에 git 의 첫 줄을 붙인다 — reason 은 한 줄이다

emit() {   # <status> <reason>
  # `commits` 는 fail-closed 다 — status != ok 이면 stdout 에 «아무것도» 내지 않는다.
  # 이 검사는 echo 들보다 «앞» 이어야 한다. 뒤에 두면 11줄이 이미 나간 뒤라
  # 소비자가 `$(… commits …)` 로 받을 때 SHA 아닌 11줄을 순회한다.
  if [ "$SUB" = "commits" ] && [ "$1" != "ok" ]; then
    echo "resolve-topic: status=$1 (${2:--}) — no commit set" >&2
    exit 3
  fi
  echo "topic_key: $TOPIC"
  echo "status: $1"
  echo "reason: ${2:--}"
  echo "declared: $DECLARED"
  echo "in_base: $IN_BASE"
  echo "branches: $BRANCHES"
  echo "boundary: $BOUNDARY"
  echo "tips: $TIPS"
  echo "commits: $NCOMMITS"
  echo "base_ref: $BASE_REF"
  echo "seal_on_topic: $SEAL_ON_TOPIC"
  exit 0
}

# ── detect: 현재 브랜치가 선언한 토픽 키 ─────────────────────────────────────────
# 범위는 `base_ref..HEAD` — 현재 브랜치가 base 위에 얹은 커밋만 본다. base 에 이미 든
# 앞 토픽의 트레일러까지 세면 머지된 모든 토픽이 현재 브랜치의 선언이 된다.
# 추출은 아래 nkeys 와 같은 원시-메시지 계열(`%B` + `^Spec: `)이다 — 트레일러 atom 은
# 소문자 `spec:` 까지 세고, squash-merge 본문의 `Spec:` 줄을 못 센다.
# status: ok(키 하나) · no-declaration(0) · declaration-invalid(2+) · base-unresolved(base 미해결)
if [ "$SUB" = "detect" ]; then
  d_emit() {   # <topic_key> <status> <reason>
    echo "topic_key: $1"
    echo "status: $2"
    echo "reason: ${3:--}"
    echo "base_ref: $BASE_REF"
    exit 0
  }
  why="$(git rev-parse --is-inside-work-tree 2>&1 >/dev/null)" || d_emit - base-unresolved "$REFUSED: ${why%%$'\n'*}"
  RB=$(bash "$SCRIPT_DIR/resolve-baseline.sh")
  BASE_REF=$(printf '%s\n' "$RB" | awk -F': ' '/^base_ref:/{print $2}')
  [ -n "$BASE_REF" ] && [ "$BASE_REF" != "-" ] || { BASE_REF="-"; d_emit - base-unresolved "resolve-baseline.sh degraded ($(printf '%s\n' "$RB" | awk -F': ' '/^degraded_reason:/{print $2}'))"; }
  # `grep .` 로 빈 값(예: `--cleanup=verbatim` 이 보존한 `Spec: `)을 세는 집합에서
  # 먼저 뺀다 — 안 그러면 sort -u 가 빈 문자열을 진짜 키보다 앞에 두어, 아래 `$keys`
  # 를 그대로 내는 ok 경로에서 topic_key 값에 개행이 섞여 4줄 계약이 깨진다.
  keys=$(git log --format='%B' "$BASE_REF..HEAD" 2>/dev/null | grep -E '^Spec: ' | sed -E 's/^Spec: //' | grep . | sort -u)
  n=$(printf '%s\n' "$keys" | grep -c .)
  [ "$n" -eq 0 ] && d_emit - no-declaration "no Spec trailer on $BASE_REF..HEAD"
  [ "$n" -gt 1 ] && d_emit - declaration-invalid "current branch carries $n distinct Spec keys"
  d_emit "$keys" ok "-"
fi

why="$(git rev-parse --is-inside-work-tree 2>&1 >/dev/null)" || emit base-unresolved "$REFUSED: ${why%%$'\n'*}"
[ -z "$SEAL" ] || git rev-parse --verify --quiet "$SEAL^{commit}" >/dev/null 2>&1 || die "not a commit: $SEAL"

# base_ref 는 기존 모듈이 푼다 — 후보 체인을 두 벌 두지 않는다.
RB=$(bash "$SCRIPT_DIR/resolve-baseline.sh")
BASE_REF=$(printf '%s\n' "$RB" | awk -F': ' '/^base_ref:/{print $2}')
[ -n "$BASE_REF" ] && [ "$BASE_REF" != "-" ] || { BASE_REF="-"; emit base-unresolved "resolve-baseline.sh degraded ($(printf '%s\n' "$RB" | awk -F': ' '/^degraded_reason:/{print $2}'))"; }

# ── C = 선언 커밋 ──────────────────────────────────────────────────────────
# git 의 `--grep` 은 기본이 BRE 다. 토픽 키에 `.` 가 흔하므로 메타문자를 이스케이프한다.
# 이스케이프를 빼면 `x-design.md` 의 `.` 가 임의 문자가 되어 다른 토픽을 삼킨다.
esc=$(printf '%s' "$TOPIC" | sed 's/[][\.*^$\\]/\\&/g')
C=$(git log --all --grep="^Spec: ${esc}\$" --format='%H' 2>/dev/null)
DECLARED=$(printf '%s\n' "$C" | grep -c . )
[ "$DECLARED" -gt 0 ] || { DECLARED=0; IN_BASE=0; emit no-declaration "no commit carries this topic key"; }

# ── C_live = 아직 base_ref 에 안 든 선언 커밋 (§6.2.2 · 2026-09-27 재결정) ──
# base_ref 에 이미 든 선언은 판정 대상이 아니라 기준선이다(AC4). 그것을 구성원 근거로
# 쓰면 그 뒤 base 에서 딴 모든 브랜치가 구성원이 된다. 그 수는 in_base 로 공시한다.
# 조상 검사가 실패(rc 128)하면 «살아 있음» 쪽으로 센다 — 구성원을 넓히는 방향이다.
C_LIVE=""; IN_BASE=0
for c in $C; do
  if git merge-base --is-ancestor "$c" "$BASE_REF" 2>/dev/null; then
    IN_BASE=$((IN_BASE + 1))
  else
    C_LIVE="$C_LIVE $c"
  fi
done

# ── 선언이 가리키는 경로가 실재하는가 (AC16) ────────────────────────────────
# 토픽 키에서 조각(`#…`)을 떼면 리포-상대 경로다. working tree 기준으로 본다 —
# 선언은 «지금» 무엇을 가리키는가의 문제다.
#
# 존재 검사는 리포-루트 상대다 — cwd 상대(`[ -e "$path" ]`)는 하위 디렉터리에서
# 부른 호출자에게 거짓 declaration-invalid 를 낸다(설계 §6.2.1: 트레일러 값은
# 리포-상대 경로).
path="${TOPIC%%#*}"
why="$(git rev-parse --show-toplevel 2>&1 >/dev/null)" || emit base-unresolved "$REFUSED: ${why%%$'\n'*}"
repo_root=$(git rev-parse --show-toplevel) || emit base-unresolved "$REFUSED"
[ -e "$repo_root/$path" ] || emit declaration-invalid "declared path does not exist: $path"
[ -n "$C_LIVE" ] || emit no-declaration "all declared commits are already in base_ref"

# ── B_t 1단계: 살아 있는 ref ───────────────────────────────────────────────
# `git branch --contains` 를 쓰지 않는다 — 머지된 커밋에 대해 main 과 후손 전부를
# 돌려줘 끝점을 식별할 수 없다(설계 §7-C).
#
# refs/heads **와** refs/remotes 를 함께 스캔한다(§6.2.2 D2 재결정, §8). 선언 발견(C)은
# 이미 `git log --all` 로 원격-추적 ref 까지 보므로, `refs/heads` 만 보면 비대칭이 생겨
# 머지 안 된 원격-전용 구성원이 1단계를 통과하지 못해
# 고아(declaration-invalid)로 떨어진다 — `git clone` 은 로컬에 `main` 만 만드므로 이것이
# 신선한 clone·CI 체크아웃의 기본 상태다.
#
# 정렬을 `--sort=refname`(전체 refname 사전순)으로 못 박는다 — `refs/heads/*` 가 항상
# `refs/remotes/*` 보다 먼저 나와(`h` < `r`) 로컬 브랜치가 먼저 처리되고, 아래 tip-SHA
# 중복 제거가 로컬·원격-추적이 같은 커밋을 가리킬 때 로컬 이름을 남긴다. 기본 정렬에
# 맡기면 그 보장이 git 의 기본값에 달린다.
# base 원격 ref · `origin/HEAD`(`origin` 으로 찍힌다) · 뒤처진 로컬 base 는 base_ref 의
# 조상-또는-같음이라 아래 첫 검사가 빼낸다(test_topic_boundary.sh
# case_base_remote_ref_never_member).
BR_NAMES=""; BR_TIPS=""
for ref in $(git for-each-ref --sort=refname --format='%(refname:short)' refs/heads refs/remotes 2>/dev/null); do
  tip=$(git rev-parse "$ref" 2>/dev/null) || continue
  # base_ref 의 조상인 ref(= main 자신 · 이미 머지돼 tip 이 안 움직인 브랜치)는 뺀다.
  git merge-base --is-ancestor "$tip" "$BASE_REF" 2>/dev/null && continue
  # 같은 커밋을 가리키는 중복 ref(로컬+원격-추적) — 이미 담았으면 건너뛴다.
  case " $BR_TIPS " in *" $tip "*) continue ;; esac
  for c in $C_LIVE; do
    if git merge-base --is-ancestor "$c" "$tip" 2>/dev/null; then
      BR_NAMES="$BR_NAMES $ref"; BR_TIPS="$BR_TIPS $tip"; break
    fi
  done
done

# ── 고아 — C_live 원소가 1단계의 어느 ref 에도 없다 (§6.2.2 3단계) ──────────────
# 머지된 구성원(옛 2단계)은 없다 — base 에 든 선언은 기준선이다(2026-09-27 재결정).
ORPHANS=""
for c in $C_LIVE; do
  in_bt=no
  for tip in $BR_TIPS; do
    git merge-base --is-ancestor "$c" "$tip" 2>/dev/null && { in_bt=yes; break; }
  done
  [ "$in_bt" = yes ] || ORPHANS="$ORPHANS $c"
done

if [ -n "$ORPHANS" ]; then
  first=$(printf '%s' "$ORPHANS" | awk '{print $1}')
  emit declaration-invalid "orphan declaration commit (no containing branch): ${first:0:8}"
fi

BRANCHES=$(printf '%s\n' $BR_NAMES | sort -u | paste -sd, -)
[ -n "$BRANCHES" ] || BRANCHES="-"

# ── 봉인이 토픽 위에 있는가 (D1 disclosure) ─────────────────────────────────
# 봉인은 끝점이지만(§6.2.4) `B_t` 의 원소가 아니다 — 그 부모가 `B_t` 어느 구성원에도
# 안 담기면 봉인은 토픽 밖 브랜치에서 갈라진 것이다. 이것은 판정을 막지 않는다
# (`status:` 는 여전히 `ok`) — 드러낼 뿐이다. `scope_tuple.py` 가 이 값을 `scope:` 블록에 싣는다.
if [ -n "$SEAL" ]; then
  SEAL_PARENT=$(git rev-parse "$SEAL^1" 2>/dev/null)
  SEAL_ON_TOPIC=no
  if [ -n "$SEAL_PARENT" ]; then
    for tip in $BR_TIPS; do
      git merge-base --is-ancestor "$SEAL_PARENT" "$tip" 2>/dev/null && { SEAL_ON_TOPIC=yes; break; }
    done
  fi
fi

# ── 경계 = fork 들의 merge-base (§6.2.3 · AC5) ─────────────────────────────
# 구성원은 전부 base_ref 의 조상이 아닌 살아 있는 ref 다 — fork(b) = merge-base(base_ref, b).
# 머지된 구성원의 fork 보정은 없다(2026-09-27 재결정 — 옛 분기점이 경계가 되면 그 뒤
# base 이력이 리뷰 대상에 흡수된다).
FORKS=""
for tip in $BR_TIPS; do
  f=$(git merge-base "$BASE_REF" "$tip" 2>/dev/null)
  [ -n "$f" ] || emit base-unresolved "cannot compute fork for ${tip}"
  FORKS="$FORKS $f"
done
FORKS=$(printf '%s\n' $FORKS | sort -u | tr '\n' ' ')
set -- $FORKS
BOUNDARY="$1"; shift
for f in "$@"; do
  BOUNDARY=$(git merge-base "$BOUNDARY" "$f" 2>/dev/null) \
    || emit base-unresolved "merge-base of forks failed"
done
[ -n "$BOUNDARY" ] || emit base-unresolved "empty boundary"

# ── 끝점 = (tips ∪ {봉인}) 의 극대원소 (§6.2.4 · AC6) ──────────────────────
# 「치환」이 아니라 «먼저 넣고 계산»이다. 스택에서 현재 브랜치가 다른 구성원의
# 조상이면 치환할 자리가 없어 미커밋 변경이 조용히 사라진다〔실측 10〕.
CANDS=$(printf '%s\n' $BR_TIPS $SEAL | grep -v '^$' | sort -u)
MAXIMAL=""
for a in $CANDS; do
  is_anc=no
  for b in $CANDS; do
    [ "$a" = "$b" ] && continue
    git merge-base --is-ancestor "$a" "$b" 2>/dev/null && { is_anc=yes; break; }
  done
  [ "$is_anc" = no ] && MAXIMAL="$MAXIMAL $a"
done
[ -n "$MAXIMAL" ] || emit base-unresolved "no maximal endpoint"

# 순서 결정론 — **두 단계다.** `rev-list --topo-order --no-walk` 의 출력은 인자
# 순서에 의존하므로〔실측 8〕, 먼저 집합을 사전순으로 정규화한 뒤 topo-order 를
# 건다. 한 단계로 줄이면 발견 순서가 결과에 새어 들어가 결정론이 조용히 사라진다.
MAXIMAL=$(printf '%s\n' $MAXIMAL | sort -u | tr '\n' ' ')
TIPS=$(git rev-list --topo-order --no-walk $MAXIMAL 2>/dev/null | paste -sd, -)
[ -n "$TIPS" ] || TIPS="-"

# ── T = B_t 각 구성원에서 경계를 뺀 합집합 (§6.2.2 정의 그대로) ─────────────
# `$MAXIMAL` 이 아니라 `$BR_TIPS` 에서 뽑는다 — `$MAXIMAL` 은 «끝점»(tips) 집합이고
# 봉인이 후보에 들어 있으면(§6.2.4) 봉인의 부모 축(다른 브랜치일 수 있다)까지 그대로
# 딸려 온다. `$BR_TIPS` 는 브랜치 집합 그 자체라 봉인이 어디서 갈라졌든 흔들리지 않는다.
# (이전 수정이 `grep -v -x -F "$SEAL"` 로 봉인 SHA 하나만 사후에 걷어냈었다 — 그 봉인의
# 부모 브랜치가 토픽 밖이면 그 조상들은 여전히 남아 있었다. `$BR_TIPS` 에서 뽑으면 애초에
# 안 들어오므로 그 후처리가 필요 없다 — 규칙 하나에 메커니즘 하나.)
TSET=$(git rev-list --topo-order $BR_TIPS "^$BOUNDARY" 2>/dev/null)
NCOMMITS=$(printf '%s\n' "$TSET" | grep -c .)

# ── AC16 나머지 절반: T 가 서로 다른 토픽 키를 함께 담는가 ──────────────────
# `T` 와 같은 범위(`$BR_TIPS`)에서 센다 — `$MAXIMAL` 로 세면 위와 같은 이유로 봉인이
# 토픽 밖에서 끌고 온 커밋의 Spec 키까지 세어 거짓 declaration-invalid 를 낼 수 있다.
# 조상 전체가 아니라 **T 위에서** 센다 — 조상을 훑으면 main 에 이미 머지된 앞
# 토픽의 키까지 세어 거짓 양성이 난다.
#
# 트레일러 atom(`%(trailers:key=Spec,valueonly)`) 대신 C 와 같은 --grep 계열
# 원시-메시지 추출을 쓴다(설계 §6.2.2 는 C 커맨드를 리터럴로 고정 — 반대쪽을 맞춘다).
# 이 둘은 실제로 갈린다: atom 은 키를 대소문자 무시로 매치해 `spec:` 소문자 트레일러까지
# 세어 거짓 declaration-invalid 를 내고, 거꾸로 GitHub squash-merge 가 흔히 만드는
# 본문(body)의 `Spec: ` 줄(트레일러 블록 밖)은 트레일러가 아니라서 못 세어 C 가 이미 잡은
# 커밋을 놓친다. `--grep` 과 같은 원시-텍스트 매치는 둘 다 피한다.
nkeys=$(git log --format='%B' $BR_TIPS "^$BOUNDARY" 2>/dev/null \
        | grep -E '^Spec: ' | sed -E 's/^Spec: //' | sort -u | grep -c .)
if [ "$nkeys" -gt 1 ]; then
  emit declaration-invalid "topic commit set carries $nkeys distinct Spec keys"
fi

# ── commits 서브커맨드 ─────────────────────────────────────────────────────
if [ "$SUB" = "commits" ]; then
  printf '%s\n' "$TSET"
  exit 0
fi
emit ok "-"

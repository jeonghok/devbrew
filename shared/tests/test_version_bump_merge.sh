#!/usr/bin/env bash
# guards: plugins/*/.claude-plugin/plugin.json plugins/*/CHANGELOG.md
#
# 같은 판 번호로 합쳐진 플러그인 변경을 잡는다(AC27).
#
# 한 플러그인이 아래 셋을 모두 만족하면 낸다:
#  (1) 이 브랜치에 그 `plugin.json` 을 고친 커밋이 있고(기준..HEAD)
#  (2) 기준과 HEAD 의 `version` 이 같고
#  (3) 기준과 HEAD 사이 `plugins/<X>/` 의 바뀐 파일이 있다
#      (바로 아래 `tests/` · `CHANGELOG.md` · `README.md` 는 뺀다)
#      또는 그 플러그인이 링크로 싣는 `shared/` 파일(`tests/` 아래 링크는 뺀다)의 바뀐 것이 있다
# 기준은 `git merge-base HEAD <기본 브랜치>` 다. (1) 은 `--full-history --no-merges` 로 센다 —
# `--full-history` 가 없으면 합친 쪽과 글자가 같은 plugin.json 을 올린 feature 커밋이 합침 커밋의
# 이력 단순화로 사라지고, `--no-merges` 가 없으면 트렁크를 합쳐 들인 병합 커밋 자체가 센다.
# `version` 키가 없거나 기준에 없는 플러그인은 보지 않는다.
# HEAD 의 `plugins/<X>/CHANGELOG.md` 첫 `## [` 헤딩이 `## [Unreleased]` 인 플러그인도 내지 않는다 —
# 아직 판을 고르지 않은 브랜치다. 판을 올렸다가 `tools/release/merge_pr.py --sync` 로
# 되돌린 브랜치는 위 셋을 모두 만족한다.
#
# 판정은 함수 `check_repo <레포> <기준 커밋>` 하나다. 이 레포 HEAD 와, 이 파일이
# 스스로 세우는 준비물 레포의 양성 · 음성 짝에 같은 함수를 쓴다.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"

# `--emit-scanned` — 이 락이 실제로 여는 파일(HEAD 의 모든 plugin.json 과 CHANGELOG.md)만 낸다.
if [ "${1:-}" = "--emit-scanned" ]; then
  git -C "$ROOT" ls-files -- 'plugins/*/.claude-plugin/plugin.json' 'plugins/*/CHANGELOG.md'
  exit 0
fi

. "$ROOT/shared/tests/assert.sh"

_ver() {  # _ver <레포> <rev> <plugin.json 경로> — 판 문자열, 없으면 빈 값
  git -C "$1" show "$2:$3" 2>/dev/null \
    | python3 -I -c 'import json,sys
try:
    v = json.load(sys.stdin).get("version", "")
except Exception:
    v = ""
print(v if isinstance(v, str) else "")' 2>/dev/null
}

check_repo() {  # check_repo <레포> <기준 커밋> — 걸린 플러그인마다 한 줄
  local repo="$1" base="$2" pj p bv hv log top files l t more
  for pj in $(git -C "$repo" ls-tree -r --name-only HEAD | grep -E '^plugins/[^/]+/\.claude-plugin/plugin\.json$'); do
    p="${pj#plugins/}"; p="${p%%/*}"
    bv="$(_ver "$repo" "$base" "$pj")"
    hv="$(_ver "$repo" HEAD "$pj")"
    [ -n "$bv" ] && [ -n "$hv" ] || continue
    [ "$bv" = "$hv" ] || continue
    log="$(git -C "$repo" log --full-history --no-merges --format=%H "$base"..HEAD -- "$pj")"
    [ -n "$log" ] || continue
    top="$(git -C "$repo" show "HEAD:plugins/$p/CHANGELOG.md" 2>/dev/null | grep -m1 '^## \[')"
    [ "$top" != '## [Unreleased]' ] || continue
    files="$(git -C "$repo" diff --name-only "$base" HEAD -- "plugins/$p/" \
      ":!plugins/$p/tests/" ":!plugins/$p/CHANGELOG.md" ":!plugins/$p/README.md" | paste -sd, - | sed 's/,/, /g')"
    for l in $(git -C "$repo" ls-tree -r HEAD -- "plugins/$p/" | awk '$1 == "120000" { print $4 }' | grep -v "^plugins/$p/tests/"); do
      t="$(python3 -I -c 'import os, sys; print(os.path.normpath(os.path.join(os.path.dirname(sys.argv[1]), sys.argv[2])))' \
        "$l" "$(git -C "$repo" cat-file -p "HEAD:$l")")"
      case "$t" in shared/*) ;; *) continue ;; esac
      more="$(git -C "$repo" diff --name-only "$base" HEAD -- "$t" | paste -sd, - | sed 's/,/, /g')"
      [ -n "$more" ] && files="${files:+$files, }$more"
    done
    [ -n "$files" ] || continue
    printf '같은 판으로 합쳐졌다: %s (판 %s · 바뀐 파일 %s)\n' "$p" "$hv" "$files"
  done
}

# ── 준비물 레포 ──────────────────────────────────────────────────────────────
WORK="$(mktemp -d "${TMPDIR:-/tmp}/version-bump.XXXXXX")" || exit 1
if [ -z "$WORK" ] || [ ! -d "$WORK" ]; then
  echo "mktemp 가 폴더를 못 만들었다 — 멈춤" >&2; exit 1
fi
trap 'rm -rf "$WORK"' EXIT

PJ=plugins/p/.claude-plugin/plugin.json
g() { git -C "$R" -c user.name=t -c user.email=t@t -c commit.gpgsign=false "$@"; }
setver() { mkdir -p "$R/plugins/p/.claude-plugin"; printf '{"name":"p","version":"%s"}\n' "$1" > "$R/$PJ"; }
edit() { mkdir -p "$(dirname "$R/$1")"; printf '%s\n' "$2" >> "$R/$1"; }
commit() { g add -A && g commit -q -m "$1"; }
newrepo() {  # newrepo <이름> — 기준 커밋이 선 trunk 와 갈라진 feature
  R="$WORK/$1"; mkdir -p "$R"
  git -C "$R" init -q && git -C "$R" symbolic-ref HEAD refs/heads/trunk
  setver 1.0.0; edit plugins/p/a.md a; edit plugins/p/tests/t.sh t; edit plugins/p/README.md r
  edit shared/s.py s; edit shared/o.py o; edit shared/t.py t
  ln -s ../../shared/s.py "$R/plugins/p/s.py"; ln -s ../../../shared/t.py "$R/plugins/p/tests/t.py"
  commit base
  g checkout -q -b feature
}

note "준비물 레포 — 내지 않아야 하는 것"
newrepo ga; edit plugins/p/a.md x; commit "a.md 만"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "가: 판 번호 파일을 안 고친 변경은 내지 않는다"

newrepo na; edit plugins/p/a.md x; setver 1.1.0; commit "올림"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "나: 판을 올린 변경은 내지 않는다"

newrepo da; setver 1.1.0; commit up; setver 1.0.0; commit down
edit plugins/p/tests/t.sh y; edit plugins/p/README.md y; commit docs
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "다: 올렸다 되돌리고 tests · README 만 고친 것은 내지 않는다"

newrepo ma; printf '{"name":"p"}\n' > "$R/$PJ"; commit nover
edit plugins/p/a.md x; printf '{"name":"p2"}\n' > "$R/$PJ"; commit touch
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "마: version 키가 없는 plugin.json 은 보지 않는다"

newrepo ua; setver 1.1.0; commit up; setver 1.0.0; commit down
edit plugins/p/CHANGELOG.md '## [Unreleased]'; edit plugins/p/a.md x; commit "a.md"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "자: 맨 위가 Unreleased 면 아직 판을 고르지 않은 것이라 내지 않는다"

note "준비물 레포 — 내야 하는 것"
newrepo ba; setver 1.1.0; commit up; setver 1.0.0; commit down; edit plugins/p/a.md x; commit "a.md"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" \
  "같은 판으로 합쳐졌다: p (판 1.0.0 · 바뀐 파일 plugins/p/a.md)" "바: 올렸다 되돌리고 a.md 를 고치면 낸다"

newrepo sa; setver 1.1.0; commit up; setver 1.0.0; commit down; edit shared/s.py x; commit "링크로 싣는 shared 만"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" \
  "같은 판으로 합쳐졌다: p (판 1.0.0 · 바뀐 파일 shared/s.py)" "사: 올렸다 되돌리고 링크로 싣는 shared 파일만 고치면 낸다"

newrepo ub; setver 1.1.0; commit up; setver 1.0.0; commit down
edit plugins/p/CHANGELOG.md '## [1.0.0] — 2026-01-01'; edit plugins/p/CHANGELOG.md '## [Unreleased]'
edit plugins/p/a.md x; commit "a.md"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" \
  "같은 판으로 합쳐졌다: p (판 1.0.0 · 바뀐 파일 plugins/p/a.md)" "차: 맨 위가 판 번호면 그대로 낸다"

note "준비물 레포 — 싣지 않는 shared 파일"
newrepo aa; setver 1.1.0; commit up; setver 1.0.0; commit down; edit shared/o.py x; edit shared/t.py x; commit "싣지 않는 shared"
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "아: 링크가 없거나 tests 아래 링크로만 닿는 shared 파일은 세지 않는다"

# 라 · 라': trunk 가 1.1.0 으로 올린 뒤 feature 도 1.1.0 으로 올리고 a.md 를 고친다
newrepo ra
g checkout -q trunk; setver 1.1.0; commit "trunk 올림"
g checkout -q feature; setver 1.1.0; edit plugins/p/a.md x; commit "feature 올림"
PRE="$(check_repo "$R" "$(g merge-base feature trunk)")"
assert_eq "$PRE" "" "라' 앞: 합치기 전 feature 끝(기준 = 갈라진 자리, 1.0.0 → 1.1.0)은 내지 않는다"
g checkout -q -b trunk-merged trunk; g merge -q --no-ff -m "합침" feature
WANT="같은 판으로 합쳐졌다: p (판 1.1.0 · 바뀐 파일 plugins/p/a.md)"
assert_eq "$(check_repo "$R" "$(g rev-parse trunk)")" "$WANT" "라: trunk 끝에 feature 를 합친 사본에서 낸다"
g checkout -q feature; g merge -q --no-ff -m "trunk 합침" trunk
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "$WANT" "라': feature 에 trunk 를 합친 기능 브랜치에서 낸다"

# 케이스 T: feature 는 a.md 만 고치고 트렁크만 판을 올렸다 — 합쳐 들여도(병합 커밋이 plugin.json 을 바꾼 것으로 보여도) 내지 않는다
note "준비물 레포 — 트렁크만 판을 올린 합침"
newrepo ta
g checkout -q trunk; setver 1.1.0; commit "trunk 올림"
g checkout -q feature; edit plugins/p/a.md x; commit "a.md 만"
g merge -q --no-ff -m "trunk 합침" trunk
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "T: 트렁크만 판을 올려 합쳐 들인 feature 는 내지 않는다"
g checkout -q trunk; edit plugins/p/b.md b; commit "trunk 더 나아감"
g checkout -q feature
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "T': 트렁크가 그 뒤 더 나아가도 내지 않는다"

# ── 이 레포 HEAD ─────────────────────────────────────────────────────────────
note "이 레포 HEAD"
DEF="$(git -C "$ROOT" symbolic-ref -q --short refs/remotes/origin/HEAD)"
if [ -z "$DEF" ]; then
  echo "  SKIP: 이 레포 HEAD — 기본 브랜치를 모른다(origin/HEAD 없음)"
else
  BASE="$(git -C "$ROOT" merge-base HEAD "$DEF")"
  if [ -z "$BASE" ]; then
    no "기준 커밋을 못 구했다(merge-base HEAD $DEF) (얕은 복제?)"
  else
    OUT="$(check_repo "$ROOT" "$BASE")"
    if [ -z "$OUT" ]; then ok "이 레포 HEAD: 같은 판으로 합쳐진 플러그인 변경이 없다"
    else no "이 레포 HEAD"; printf '%s\n' "$OUT" | sed 's/^/      /'; fi
  fi
fi

finish

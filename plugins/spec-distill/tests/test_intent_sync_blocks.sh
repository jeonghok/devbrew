#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/scripts/intent_record_commit.sh plugins/spec-distill/scripts/interview_state.py plugins/spec-distill/scripts/record_source.py plugins/spec-distill/scripts/repo_defaults.py shared/settings/repo_defaults.py
# 의도 맞추기 다시 짜기 AC4 · AC5 · AC7 — 의도 맞추기 글의 기록 경로 블록을 표지로 뽑아, 넘기기 전 커밋은
# 글이 부르는 intent_record_commit.sh 로 임시 git 레포에서 실제로 돌린다. 경로는 의도 폴더 안의 `<오늘>-<주제>-intent.md` 이고 진입 판정이 그 이름에서 주제를 뗀다 ·
# 있는 기록은 덮어쓰지 않는다 · 커밋은 그 기록 하나만 넣고 기본 브랜치 · detached HEAD 에서는 하지 않는다(#467). 부르는 순서는 재지 못한다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_intent_sync_blocks.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/scripts/intent_record_commit.sh plugins/spec-distill/scripts/interview_state.py \
    plugins/spec-distill/scripts/record_source.py plugins/spec-distill/scripts/repo_defaults.py shared/settings/repo_defaults.py
  exit 0
fi
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
T="$(mktemp -d "${TMPDIR:-/tmp}/is-blocks.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; [ -n "$T" ] && [ "$T" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
trap 'rm -rf "$T"' EXIT

S="$SD/skills/intent-sync/SKILL.md"
fence() {   # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
[ -n "$(fence "$S" record-path)" ] && ok "블록(양성 대조): record-path 블록을 뽑았다" || no "블록: record-path 표지 사이에 bash 블록이 없다 — 아래 단언이 공허하다"
COMMIT="$SD/scripts/intent_record_commit.sh"
grep -qxF 'bash "${CLAUDE_PLUGIN_ROOT}/scripts/intent_record_commit.sh" '"'<기록 절대경로>'" "$S" && [ -x "$COMMIT" ] \
  && ok "커밋(양성 대조): 글이 부르는 스크립트가 있다" || no "커밋: 글이 intent_record_commit.sh 를 부르지 않거나 스크립트가 없다 — 아래 단언이 공허하다"
run_commit() { ( cd "$1" && bash "$COMMIT" "$2" 2>&1 ); }   # run_commit <cwd> <기록 절대경로>

# with_origin <레포> — 기본 브랜치 main 을 origin(맨 레포)으로 정한다. 커밋 스크립트는 기본 브랜치 · detached HEAD 에서
# 커밋하지 않으므로(#467) 커밋하는 칸은 기능 브랜치에서 돈다 — 기능 브랜치로 옮기는 것은 부르는 쪽이 한다.
with_origin() {
  git -C "$1" branch -M main; git init -q --bare -b main "$1.git"; git -C "$1" remote add origin "$1.git"
  git -C "$1" push -q origin main; git -C "$1" remote set-head origin --auto >/dev/null
}
repo="$T/repo"; mkdir -p "$repo" && git -C "$repo" init -q
git -C "$repo" config user.email t@t.t; git -C "$repo" config user.name t
git -C "$repo" commit -q --allow-empty -m init
with_origin "$repo"; git -C "$repo" checkout -q -b fix/t
run_block() { ( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$1
$(fence "$S" "$2")" 2>&1 ); }   # run_block <앞에 붙일 대입 줄> <표지 이름>
o="$(run_block "TOPIC_ARG='doc-search'" record-path)"; rc=$?
# 날짜는 블록이 낸 줄에서 읽는다(자정을 넘겨도 흔들리지 않게) — 아래 기대 이름은 모두 이 날짜로 짓는다.
today="$(printf '%s\n' "$o" | tail -n 1 | sed -nE 's#^record-path: .*/([0-9]{4}-[0-9]{2}-[0-9]{2})-doc-search-intent\.md$#\1#p')"
[ -n "$today" ] && ok "경로(전제): 낸 이름에서 날짜를 읽었다" || no "경로(전제): 낸 이름에서 날짜를 읽지 못했다: $o"
rec="${repo}/docs/superpowers/intent/${today}-doc-search-intent.md"
assert_eq "$rc" "0" "경로: rc 0"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "record-path: ${rec}" "경로: 의도 폴더 안의 오늘 날짜 · 주제 이름"
[ ! -e "$rec" ] && ok "경로: 블록은 파일을 만들지 않는다" || no "경로: 블록이 파일을 만들었다"
mkdir -p "$repo/docs/superpowers/intent" && printf -- '---\ntype: intent-record\n---\n' > "$rec"
# 받는 쪽 — 진입 판정이 그 이름에서 주제를 떼어 기록으로 시작하는 판결을 낸다
ent="$(cd "$repo" && python3 "$SD/scripts/interview_state.py" entry --arg "$rec" --session t10-blocks 2>/dev/null | tail -n 1)"
assert_eq "$ent" "context-state: NEW-RECORD doc-search-brief record=docs/superpowers/intent/${today}-doc-search-intent.md" "경로: 진입 판정이 기록 이름에서 주제를 뗀다"
o="$(run_block "TOPIC_ARG='doc-search'" record-path)"; rc=$?
assert_eq "$rc" "3" "경로: 같은 날 같은 주제면 rc 3"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "record-path: EXISTS ${rec}" "경로: 있는 기록을 덮어쓰지 않는다"
# 끊긴 링크도 있는 이름이다 — 없다고 보면 기록을 쓸 때 링크 너머에 파일이 생긴다
lnk="$(run_block "TOPIC_ARG='linked'" record-path | sed -n 's/^record-path: //p')"
ln -s "$T/none" "$lnk"; [ -L "$lnk" ] && [ ! -e "$lnk" ] || no "경로(전제): 끊긴 링크를 만들지 못했다: $lnk"
o="$(run_block "TOPIC_ARG='linked'" record-path)"; rc=$?
assert_eq "$rc:$(printf '%s\n' "$o" | tail -n 1)" "3:record-path: EXISTS ${lnk}" "경로: 그 이름이 끊긴 링크여도 있는 것으로 본다"
for bad in '../x' 'a b' 'A' '' '-x' 'x-' 'a--b'; do
  o="$(run_block "TOPIC_ARG='${bad}'" record-path 2>&1)"; rc=$?
  { [ "$rc" -eq 2 ] && ! printf '%s\n' "$o" | grep -q '^record-path: /' && printf '%s\n' "$o" | grep -qF "주제 '${bad}' 를 받지 않는다 — 소문자 · 숫자 · '-' 로만 짓는다"; } \
    && ok "경로: 주제 「${bad}」 를 받지 않는다(rc 2 · 그 사유)" || no "경로: 주제 「${bad}」 를 받았거나 rc · 사유가 다르다(rc=${rc}): $o"
done
o="$(run_block "TOPIC_ARG='doc-search-2'" record-path)"; rc=$?
day2="$(printf '%s\n' "$o" | tail -n 1 | sed -nE 's#^record-path: .*/([0-9]{4}-[0-9]{2}-[0-9]{2})-[^/]*$#\1#p')"
[ -n "$day2" ] || no "경로(전제): -2 를 붙인 이름에서 날짜를 읽지 못했다: $o"
assert_eq "$rc:$(printf '%s\n' "$o" | tail -n 1)" "0:record-path: ${repo}/docs/superpowers/intent/${day2}-doc-search-2-intent.md" "경로: 주제 뒤에 -2 를 붙이면 새 이름을 낸다"

# 커밋 — 기록 말고 다른 것이 딸려 가지 않는다
printf 'x\n' > "$repo/other.txt"; printf 'y\n' > "$repo/staged.txt"; git -C "$repo" add staged.txt
o="$(run_commit "$repo" "$rec")"
printf '%s\n' "$o" | tail -n 1 | grep -q '^record-commit: COMMITTED [0-9a-f]\{7,\}$' && ok "커밋: 커밋했다는 줄" || no "커밋: 마지막 줄이 다르다: $o"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "record-commit: COMMITTED $(git -C "$repo" rev-parse --short HEAD)" "커밋: 줄의 해시가 새 HEAD 다"
assert_eq "$(git -C "$repo" show --name-only --format= HEAD)" "docs/superpowers/intent/${today}-doc-search-intent.md" "커밋: 그 파일 하나만 들어갔다"
assert_eq "$(git -C "$repo" log -1 --format=%s)" "docs(intent): doc-search 의도 맞추기 기록" "커밋: 메시지에 기록 이름의 주제가 들어간다"
assert_eq "$(git -C "$repo" diff --cached --name-only)" "staged.txt" "커밋: 미리 올려 둔 다른 파일은 그대로 남았다"
# 다시 돌기 — 이미 커밋돼 있고 바뀌지 않은 기록(「수정 필요」 뒤 고치지 않고 다시 「이어서」)은 새 커밋 없이 그 기록의 마지막 커밋을 댄다
h1="$(git -C "$repo" rev-parse HEAD)"; h1s="$(git -C "$repo" rev-parse --short HEAD)"
# 다른 파일의 커밋을 하나 끼워 HEAD 를 옮긴다 — 「그 기록의 마지막 커밋」 과 HEAD 를 가르려고(경로 지정이라 staged.txt 는 그대로 남는다)
printf 'b\n' > "$repo/between.txt"; git -C "$repo" add between.txt; git -C "$repo" commit -q -m between -- between.txt
hb="$(git -C "$repo" rev-parse HEAD)"; hbs="$(git -C "$repo" rev-parse --short HEAD)"
[ "$hb" != "$h1" ] && ok "다시 돌기(바뀌지 않음): 끼운 커밋으로 HEAD 가 기록의 마지막 커밋과 달라졌다(양성 대조)" \
  || no "다시 돌기(바뀌지 않음): 끼운 커밋 뒤에도 HEAD 가 기록의 마지막 커밋이다 — 아래 단언이 둘을 가르지 못한다"
o="$(run_commit "$repo" "$rec")"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED ${h1s}" "다시 돌기(바뀌지 않음): rc 0 · 그 기록의 마지막 커밋을 댄다"
[ "$(printf '%s\n' "$o" | tail -n 1)" != "record-commit: COMMITTED ${hbs}" ] && ok "다시 돌기(바뀌지 않음): 낸 해시가 HEAD 가 아니다" \
  || no "다시 돌기(바뀌지 않음): 낸 해시가 HEAD 다(기록의 마지막 커밋이 아니다): $o"
assert_eq "$(git -C "$repo" rev-parse HEAD)" "$hb" "다시 돌기(바뀌지 않음): 새 커밋이 없다(HEAD 그대로)"
printf -- 'more\n' >> "$rec"
o="$(run_commit "$repo" "$rec")"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED $(git -C "$repo" rev-parse --short HEAD)" "다시 돌기(바뀜): 새 커밋을 한다"
[ "$(git -C "$repo" rev-parse HEAD)" != "$hb" ] && ok "다시 돌기(바뀜): HEAD 가 움직였다" || no "다시 돌기(바뀜): HEAD 가 그대로다"
before="$(git -C "$repo" rev-parse HEAD)"; printf 'z\n' > "$repo/outside.md"
o="$(run_commit "$repo" "${repo}/outside.md")"; rc=$?
assert_eq "$(git -C "$repo" rev-parse HEAD)" "$before" "커밋: 의도 폴더 밖의 경로는 커밋하지 않는다"
# 다른 까닭(루트 변수 · 설정 예외 · 문법 오류 · git add 실패)으로 죽어도 통과하지 않게 rc 와 사유를 함께 문다
assert_eq "$rc" "1" "커밋: 의도 폴더 밖이면 rc 1 로 멈춘다"
assert_contains "$o" "미커밋 — 위 사유를 고친 뒤 다시 돌린다" "커밋: 의도 폴더 밖이면 check-path 거절 뒤의 미커밋 줄을 낸다"
assert_contains "$o" "부모 폴더가 다르다" "커밋: 거절 사유가 check-path 의 폴더 판정이다"
assert_eq "$(git -C "$repo" diff --cached --name-only)" "staged.txt" "커밋: 거부되면 아무것도 새로 올리지 않는다"

# 커밋 기준(#467) — 기본 브랜치 · detached HEAD 위면 커밋하지 않는다(기본 브랜치면 이미 커밋돼 있어도) · git add 가 실패해도 미커밋.
# 거절 칸은 rc · 사유 · HEAD · stage 를 함께 문다(다른 까닭으로 죽어도 통과하지 않게). 한 레포를 옮겨 가며 쓴다.
drepo="$T/drepo"; mkdir -p "$drepo/docs/superpowers/intent" && git -C "$drepo" init -q
git -C "$drepo" config user.email t@t.t; git -C "$drepo" config user.name t
git -C "$drepo" commit -q --allow-empty -m init
with_origin "$drepo"
drec="${drepo}/docs/superpowers/intent/${today}-dflt-intent.md"; printf -- '---\ntype: intent-record\n---\n' > "$drec"
refused() {   # refused <라벨> <기록 절대경로> <사유> [<레포>] — 레포를 주지 않으면 drepo
  local before o rc r="${4:-$drepo}"; before="$(git -C "$r" rev-parse HEAD)"
  o="$(run_commit "$r" "$2")"; rc=$?
  assert_eq "$rc" "1" "${1}: rc 1"
  assert_contains "$o" "$3" "${1}: 사유 「${3}」"
  assert_not_contains "$o" "record-commit: COMMITTED" "${1}: 커밋했다는 줄을 내지 않는다"
  assert_eq "$(git -C "$r" rev-parse HEAD)" "$before" "${1}: 커밋이 생기지 않는다(HEAD 그대로)"
  assert_eq "$(git -C "$r" diff --cached --name-only)" "" "${1}: 아무것도 stage 하지 않는다"
}
refused "기준: 기본 브랜치" "$drec" "[spec-distill] 미커밋 — 기본 브랜치(main)에 있다"
git -C "$drepo" add -- "$drec"; git -C "$drepo" commit -q -m manual
dman="$(git -C "$drepo" rev-parse --short HEAD)"
refused "기준: 기본 브랜치(이미 커밋돼 있음)" "$drec" "[spec-distill] 미커밋 — 기본 브랜치(main)에 있다"
git -C "$drepo" checkout -q --detach
refused "기준: detached HEAD" "$drec" "[spec-distill] 미커밋 — 브랜치 위가 아니다(detached HEAD)"
git -C "$drepo" checkout -q -b fix/d
# 브랜치를 읽는 git 이 실패하면 detached HEAD 라 하지 않는다(git 이 모르는 column.branch 값이면 `git branch` 만 실패한다)
git -C "$drepo" config column.branch bogus
git -C "$drepo" branch --show-current >/dev/null 2>&1 && no "기준(전제): 브랜치 읽기가 실패하지 않는다" || ok "기준(전제): 브랜치 읽기가 실패한다"
refused "기준: 브랜치를 읽지 못함" "$drec" "[spec-distill] 미커밋 — 현재 브랜치를 읽지 못했다"
o="$(run_commit "$drepo" "$drec")"
assert_contains "$o" "fatal:" "기준: 브랜치를 읽지 못함: git 의 말을 보인다"
assert_not_contains "$o" "detached HEAD" "기준: 브랜치를 읽지 못함: detached HEAD 라 하지 않는다(양성 짝: 위 칸)"
git -C "$drepo" config --unset column.branch
# 양성 짝 — 같은 기록을 기능 브랜치에서 돌리면 이미 커밋된 것으로 본다(위 거절이 기록 때문이 아니라 브랜치 때문이다)
o="$(run_commit "$drepo" "$drec")"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED ${dman}" "기준(양성 짝): 기능 브랜치에서는 이미 커밋된 기록을 커밋한 것으로 본다"
printf '*-ign-intent.md\n' > "$drepo/.gitignore"
irec="${drepo}/docs/superpowers/intent/${today}-ign-intent.md"; printf -- '---\ntype: intent-record\n---\n' > "$irec"
refused "기준: git add 실패(무시 목록에 든 기록)" "$irec" "[spec-distill] 미커밋 — git add 가 실패했다"
# origin 없음 · 훅이 커밋을 거절함 · 기본 브랜치가 main 이 아님
# case_repo <dir> [<기본 브랜치>] — 기본 브랜치(없으면 main)를 origin 으로 정한 레포 + 의도 폴더의 기록(커밋 전). 기록 경로는 crec 에 둔다
case_repo() {
  local b="${2:-main}"
  git init -q --bare -b "$b" "$1.git"; git init -q -b "$b" "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  [ -z "${3:-}" ] || { printf -- '---\nintent_dir: %s\n---\n' "$3" > "$1/.devbrew.md"; git -C "$1" add -- .devbrew.md; }
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin "$b"; git -C "$1" remote set-head origin --auto >/dev/null
  mkdir -p "$1/docs/superpowers/intent"; crec="$1/docs/superpowers/intent/2026-10-15-t-intent.md"; printf 'r\n' > "$crec"
}
case_repo "$T/b4"; git -C "$T/b4" remote remove origin; git -C "$T/b4" checkout -q -b fix/t
refused "B4 origin 없음" "$crec" "미커밋 — 기본 브랜치를 판정하지 못했다" "$T/b4"
case_repo "$T/b6"; git -C "$T/b6" checkout -q -b fix/t
printf '#!/bin/sh\nexit 1\n' > "$T/b6/.git/hooks/pre-commit"; chmod +x "$T/b6/.git/hooks/pre-commit"
b6_before="$(git -C "$T/b6" rev-parse HEAD)"; o="$(run_commit "$T/b6" "$crec")"; rc=$?
assert_eq "$rc" "1" "B6: 커밋이 실패하면 rc 1"
assert_contains "$o" "미커밋 — git commit 이 실패했다" "B6: 커밋이 실패하면 «미커밋 — git commit 이 실패했다» 를 낸다"
assert_not_contains "$o" "record-commit: COMMITTED" "B6: 커밋했다는 줄을 내지 않는다"
assert_eq "$(git -C "$T/b6" rev-parse HEAD)" "$b6_before" "B6: 커밋이 생기지 않는다"
case_repo "$T/b7" trunk
refused "B7 기본 브랜치 trunk" "$crec" "미커밋 — 기본 브랜치(trunk)에 있다" "$T/b7"
git -C "$T/b7" checkout -q -b main; run_commit "$T/b7" "$crec" >/dev/null
assert_eq "$?" "0" "B7: 기본 브랜치가 trunk 인 레포의 main 에서는 커밋한다(이름 main 을 박지 않는다)"
# 보안 — 기본 브랜치의 레포 설정이 다른 의도 폴더를 정하면 check-path 가 거부하고, 거부하면 그 뒤의 git 명령은 하나도 돌지 않는다.
# 기능 브랜치 위에서 잰다 — 기본 브랜치 위면 경로 판정이 없어도 브랜치 판정이 대신 멈춘다.
case_repo "$T/r8" trunk notes/; git -C "$T/r8" checkout -q -b fix/t
refused "R8 다른 의도 폴더" "$crec" "미커밋 — 위 사유를 고친 뒤 다시 돌린다" "$T/r8"
mkdir -p "$T/r8/notes"; printf 'r\n' > "$T/r8/notes/2026-10-15-t-intent.md"; run_commit "$T/r8" "$T/r8/notes/2026-10-15-t-intent.md" >/dev/null
assert_eq "$?|$(git -C "$T/r8" show --name-only --format= HEAD)" "0|notes/2026-10-15-t-intent.md" "R8(양성 짝): 설정이 정한 의도 폴더의 기록은 커밋한다"

# 하위 폴더에서 연 세션 — 경로 블록과 커밋 스크립트를 레포의 하위 폴더(cwd)에서 돌려도 기록은 레포 꼭대기의 의도 폴더에 있고 꼭대기 기준으로 커밋된다.
# 날짜는 블록이 낸 줄에서 읽는다(자정을 넘겨도 흔들리지 않게).
srepo="$T/srepo"; ssub="$srepo/pkg/deep"; mkdir -p "$ssub" && git init -q "$srepo"
# 전제 — 임시 폴더가 레포 꼭대기여야 아래 git -C 가 바깥 레포(TMPDIR 이 든 작업 트리)에 쓰지 않는다.
if [ "$(git -C "$srepo" rev-parse --show-toplevel 2>/dev/null)" = "$srepo" ]; then
  ok "하위 폴더(전제): 임시 폴더가 그 레포의 꼭대기다"
  git -C "$srepo" config user.email t@t.t; git -C "$srepo" config user.name t
  git -C "$srepo" commit -q --allow-empty -m init
  with_origin "$srepo"; git -C "$srepo" checkout -q -b fix/sub
  run_sub() { ( cd "$ssub" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$1
$(fence "$S" "$2")" 2>&1 ); }   # run_sub <앞에 붙일 대입 줄> <표지 이름> — cwd 는 하위 폴더
  o="$(run_sub "TOPIC_ARG='sub-probe'" record-path)"; rc=$?
  line="$(printf '%s\n' "$o" | tail -n 1)"
  sname="$(basename -- "${line#record-path: }")"
  sday="$(printf '%s\n' "$sname" | sed -nE 's/^([0-9]{4}-[0-9]{2}-[0-9]{2})-sub-probe-intent\.md$/\1/p')"
  srel="docs/superpowers/intent/${sday}-sub-probe-intent.md"
  assert_eq "$rc|$line" "0|record-path: ${srepo}/${srel}" "하위 폴더: 경로 블록이 레포 꼭대기의 의도 폴더 절대경로를 낸다"
  [ -n "$sday" ] && ok "하위 폴더(전제): 낸 이름에서 날짜를 읽었다" || no "하위 폴더(전제): 낸 이름에서 날짜를 읽지 못했다: ${line}"
  [ ! -e "$ssub/docs" ] && ok "하위 폴더: 하위 폴더 아래에 의도 폴더가 생기지 않았다" || no "하위 폴더: 하위 폴더 아래에 의도 폴더가 생겼다"
  srec="${srepo}/${srel}"
  mkdir -p "$(dirname -- "$srec")" && printf -- '---\ntype: intent-record\n---\n' > "$srec"
  o="$(run_commit "$ssub" "$srec")"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED $(git -C "$srepo" rev-parse --short HEAD)" "하위 폴더: 커밋 스크립트가 커밋하고 새 HEAD 를 댄다"
  assert_eq "$(git -C "$srepo" show --name-only --format= HEAD)" "$srel" "하위 폴더: 커밋된 파일이 꼭대기 기준 의도 폴더의 그 기록 하나다"
  sh1="$(git -C "$srepo" rev-parse --short HEAD)"
  o="$(run_commit "$ssub" "$srec")"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)|$(git -C "$srepo" rev-parse --short HEAD)" "0|record-commit: COMMITTED ${sh1}|${sh1}" "하위 폴더: 바뀌지 않은 기록을 다시 돌리면 새 커밋 없이 그 기록의 마지막 커밋을 댄다"
  # 받는 쪽 — 하위 폴더 cwd 의 진입 판정이 꼭대기 기준 상대경로로 기록을 받는다
  ent="$(cd "$ssub" && python3 "$SD/scripts/interview_state.py" entry --arg "$srec" --session t14m-sub 2>/dev/null | tail -n 1)"
  assert_eq "$ent" "context-state: NEW-RECORD sub-probe-brief record=${srel}" "하위 폴더: 진입 판정이 꼭대기 기준 상대경로로 기록을 받는다"
else
  no "하위 폴더(전제): 임시 폴더가 레포 꼭대기가 아니다 — 바깥 레포에 쓰지 않으려고 아래 단언을 건너뛴다"
fi

# git 이 아닌 폴더에서 연 세션 — 기록 경로 블록이 쓰는 의도 폴더(repo_defaults.py get intent_dir)와 진입 판정이 받는
# 의도 폴더(state_path.intent_dirs)는 따로 정해진다. 블록이 낸 자리에 둔 기록을 같은 cwd 의 진입 판정이 받고, 진입이 낸
# record= 값으로 기록 검사(record_source.py check)가 같은 기록을 찾는지 끝에서 끝으로 본다(결정 기록 B13).
ng="$T/ng"; mkdir -p "$ng"
if ! git -C "$ng" rev-parse --show-toplevel >/dev/null 2>&1; then
  ok "git 아님(전제): 임시 폴더가 git 이 아니다"
  run_ng() { ( cd "$ng" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$1
$(fence "$S" "$2")" 2>&1 ); }   # run_ng <앞에 붙일 대입 줄> <표지 이름> — cwd 는 git 이 아닌 폴더
  o="$(run_ng "TOPIC_ARG='ng-probe'" record-path)"; rc=$?
  line="$(printf '%s\n' "$o" | tail -n 1)"
  nrec="${line#record-path: }"
  nname="$(basename -- "$nrec")"
  nday="$(printf '%s\n' "$nname" | sed -nE 's/^([0-9]{4}-[0-9]{2}-[0-9]{2})-ng-probe-intent\.md$/\1/p')"
  [ -n "$nday" ] && ok "git 아님(전제): 낸 이름에서 날짜를 읽었다" || no "git 아님(전제): 낸 이름에서 날짜를 읽지 못했다: ${line}"
  assert_eq "$rc|$line" "0|record-path: ${ng}/docs/superpowers/intent/${nday}-ng-probe-intent.md" "git 아님: 경로 블록이 작업 폴더 아래 의도 폴더의 경로를 낸다"
  mkdir -p "$(dirname -- "$nrec")" && printf -- '---\ntype: intent-record\n---\n\n## 원문\n~~~\n찾기\n~~~\n' > "$nrec"
  ent="$(cd "$ng" && python3 "$SD/scripts/interview_state.py" entry --arg "$nrec" --session t14f2-ng 2>/dev/null | tail -n 1)"
  assert_eq "$ent" "context-state: NEW-RECORD ng-probe-brief record=${nname}" "git 아님: 진입 판정이 블록이 낸 자리의 기록을 받는다"
  o="$(cd "$ng" && python3 "$SD/scripts/record_source.py" check --record "${ent##*record=}" 2>&1)"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-source: LOADABLE" "git 아님: 진입이 낸 record= 값으로 기록 검사가 같은 기록을 찾는다"
  # 커밋 — git 저장소가 아니면 그 사유로 멈춘다(다른 다음 단계는 이 사유일 때 부른다 — #467)
  o="$(run_commit "$ng" "$nrec")"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "1|[spec-distill] 미커밋 — git 저장소가 아니다" "git 아님: 커밋 스크립트가 rc 1 · 「git 저장소가 아니다」 로 멈춘다"
else
  no "git 아님(전제): 임시 폴더가 git 안에 있다 — 아래 단언을 건너뛴다"
fi

# git 이 다른 이유로 거부한 폴더(모르는 저장소 판 · 연결이 깨진 워크트리) — 저장소가 아니라고 하지 않고 git 의 말을 싣는다
git init -q "$T/rej" && git -C "$T/rej" config core.repositoryformatversion 99
git -C "$repo" worktree add -q --detach "$T/bwt"
[ -f "$T/bwt/.git" ] && ok "git 거부(전제): 끊을 워크트리가 만들어졌다" || no "git 거부(전제): git worktree add 가 워크트리를 만들지 못했다"
rm -rf "$repo/.git/worktrees/bwt"
for d in "$T/rej" "$T/bwt"; do
  why="$(cd "$d" && LC_ALL=C git rev-parse --show-toplevel 2>&1)" && why=""
  case "$why" in
    *"not a git repository (or any "*) no "git 거부(전제 ${d##*/}): git 이 저장소가 아니라고 답한다 — 거부를 내는 준비물이 아니다: ${why}" ;;
    *fatal:*) ok "git 거부(전제 ${d##*/}): git 이 다른 이유로 거부한다" ;;
    *) no "git 거부(전제 ${d##*/}): git 이 거부하지 않는다: ${why}" ;;
  esac
  rc=0; o="$(run_commit "$d" "${d}/r.md")" || rc=$?
  assert_eq "$rc" "1" "git 거부(${d##*/}): 커밋 스크립트가 rc 1 로 멈춘다"
  assert_contains "$o" "미커밋 — 작업 트리를 확인하지 못했다 — " "git 거부(${d##*/}): 확인하지 못했다고 한다"
  assert_contains "$o" "fatal:" "git 거부(${d##*/}): git 의 말을 싣는다"
  assert_not_contains "$o" "git 저장소가 아니다" "git 거부(${d##*/}): 저장소가 아니라고 하지 않는다"
done

finish

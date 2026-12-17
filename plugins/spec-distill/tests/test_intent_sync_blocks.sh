#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/scripts/interview_state.py plugins/spec-distill/scripts/repo_defaults.py
# 의도 맞추기 다시 짜기 AC4 · AC5 · AC7 — 의도 맞추기 글의 실행 블록 둘(기록 경로 · 넘기기 전 커밋)을 표지로 뽑아
# 임시 git 레포에서 실제로 돌린다. 경로는 의도 폴더 안의 `<오늘>-<주제>-intent.md` 이고 진입 판정이 그 이름에서 주제를 뗀다 ·
# 있는 기록은 덮어쓰지 않는다 · 커밋은 그 기록 하나만 넣는다. 블록을 부르는 순서는 재지 못한다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_intent_sync_blocks.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/scripts/interview_state.py \
    plugins/spec-distill/scripts/repo_defaults.py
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
for m in record-path record-commit; do
  [ -n "$(fence "$S" "$m")" ] && ok "블록(양성 대조): ${m} 블록을 뽑았다" || no "블록: ${m} 표지 사이에 bash 블록이 없다 — 아래 단언이 공허하다"
done

repo="$T/repo"; mkdir -p "$repo" && git -C "$repo" init -q
git -C "$repo" config user.email t@t.t; git -C "$repo" config user.name t
git -C "$repo" commit -q --allow-empty -m init
run_block() { ( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$1
$(fence "$S" "$2")" 2>&1 ); }   # run_block <앞에 붙일 대입 줄> <표지 이름>
today="$(date +%F)"
rec="${repo}/docs/superpowers/intent/${today}-doc-search-intent.md"

o="$(run_block "TOPIC_ARG='doc-search'" record-path)"; rc=$?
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
for bad in '../x' 'a b' 'A' '' '-x' 'x-' 'a--b'; do
  o="$(run_block "TOPIC_ARG='${bad}'" record-path 2>&1)"; rc=$?
  { [ "$rc" -eq 2 ] && ! printf '%s\n' "$o" | grep -q '^record-path: /' && printf '%s\n' "$o" | grep -qF "주제 '${bad}' 를 받지 않는다 — 소문자 · 숫자 · '-' 로만 짓는다"; } \
    && ok "경로: 주제 「${bad}」 를 받지 않는다(rc 2 · 그 사유)" || no "경로: 주제 「${bad}」 를 받았거나 rc · 사유가 다르다(rc=${rc}): $o"
done
o="$(run_block "TOPIC_ARG='doc-search-2'" record-path)"; rc=$?
assert_eq "$rc:$(printf '%s\n' "$o" | tail -n 1)" "0:record-path: ${repo}/docs/superpowers/intent/${today}-doc-search-2-intent.md" "경로: 주제 뒤에 -2 를 붙이면 새 이름을 낸다"

# 커밋 — 기록 말고 다른 것이 딸려 가지 않는다
printf 'x\n' > "$repo/other.txt"; printf 'y\n' > "$repo/staged.txt"; git -C "$repo" add staged.txt
o="$(run_block "RECORD='${rec}'" record-commit)"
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
o="$(run_block "RECORD='${rec}'" record-commit 2>&1)"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED ${h1s}" "다시 돌기(바뀌지 않음): rc 0 · 그 기록의 마지막 커밋을 댄다"
[ "$(printf '%s\n' "$o" | tail -n 1)" != "record-commit: COMMITTED ${hbs}" ] && ok "다시 돌기(바뀌지 않음): 낸 해시가 HEAD 가 아니다" \
  || no "다시 돌기(바뀌지 않음): 낸 해시가 HEAD 다(기록의 마지막 커밋이 아니다): $o"
assert_eq "$(git -C "$repo" rev-parse HEAD)" "$hb" "다시 돌기(바뀌지 않음): 새 커밋이 없다(HEAD 그대로)"
printf -- 'more\n' >> "$rec"
o="$(run_block "RECORD='${rec}'" record-commit 2>&1)"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED $(git -C "$repo" rev-parse --short HEAD)" "다시 돌기(바뀜): 새 커밋을 한다"
[ "$(git -C "$repo" rev-parse HEAD)" != "$hb" ] && ok "다시 돌기(바뀜): HEAD 가 움직였다" || no "다시 돌기(바뀜): HEAD 가 그대로다"
before="$(git -C "$repo" rev-parse HEAD)"; printf 'z\n' > "$repo/outside.md"
run_block "RECORD='${repo}/outside.md'" record-commit >/dev/null; rc=$?
assert_eq "$(git -C "$repo" rev-parse HEAD)" "$before" "커밋: 의도 폴더 밖의 경로는 커밋하지 않는다"
[ "$rc" -ne 0 ] && ok "커밋: 의도 폴더 밖이면 0 이 아닌 코드로 멈춘다" || no "커밋: 의도 폴더 밖인데 rc 0"
assert_eq "$(git -C "$repo" diff --cached --name-only)" "staged.txt" "커밋: 거부되면 아무것도 새로 올리지 않는다"

# 하위 폴더에서 연 세션 — 두 블록을 레포의 하위 폴더(cwd)에서 돌려도 기록은 레포 꼭대기의 의도 폴더에 있고 꼭대기 기준으로 커밋된다.
# 날짜는 블록이 낸 줄에서 읽는다(자정을 넘겨도 흔들리지 않게).
srepo="$T/srepo"; ssub="$srepo/pkg/deep"; mkdir -p "$ssub" && git init -q "$srepo"
# 전제 — 임시 폴더가 레포 꼭대기여야 아래 git -C 가 바깥 레포(TMPDIR 이 든 작업 트리)에 쓰지 않는다.
if [ "$(git -C "$srepo" rev-parse --show-toplevel 2>/dev/null)" = "$srepo" ]; then
  ok "하위 폴더(전제): 임시 폴더가 그 레포의 꼭대기다"
  git -C "$srepo" config user.email t@t.t; git -C "$srepo" config user.name t
  git -C "$srepo" commit -q --allow-empty -m init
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
  o="$(run_sub "RECORD='${srec}'" record-commit)"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)" "0|record-commit: COMMITTED $(git -C "$srepo" rev-parse --short HEAD)" "하위 폴더: 커밋 블록이 커밋하고 새 HEAD 를 댄다"
  assert_eq "$(git -C "$srepo" show --name-only --format= HEAD)" "$srel" "하위 폴더: 커밋된 파일이 꼭대기 기준 의도 폴더의 그 기록 하나다"
  sh1="$(git -C "$srepo" rev-parse --short HEAD)"
  o="$(run_sub "RECORD='${srec}'" record-commit)"; rc=$?
  assert_eq "$rc|$(printf '%s\n' "$o" | tail -n 1)|$(git -C "$srepo" rev-parse --short HEAD)" "0|record-commit: COMMITTED ${sh1}|${sh1}" "하위 폴더: 바뀌지 않은 기록을 다시 돌리면 새 커밋 없이 그 기록의 마지막 커밋을 댄다"
  # 받는 쪽 — 하위 폴더 cwd 의 진입 판정이 꼭대기 기준 상대경로로 기록을 받는다
  ent="$(cd "$ssub" && python3 "$SD/scripts/interview_state.py" entry --arg "$srec" --session t14m-sub 2>/dev/null | tail -n 1)"
  assert_eq "$ent" "context-state: NEW-RECORD sub-probe-brief record=${srel}" "하위 폴더: 진입 판정이 꼭대기 기준 상대경로로 기록을 받는다"
else
  no "하위 폴더(전제): 임시 폴더가 레포 꼭대기가 아니다 — 바깥 레포에 쓰지 않으려고 아래 단언을 건너뛴다"
fi

finish

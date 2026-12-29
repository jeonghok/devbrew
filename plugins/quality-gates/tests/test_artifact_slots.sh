#!/usr/bin/env bash
# 문서 비평 — 세션 폴더 · 병합된 지적 칸 사본 · 반박자 끝 값 대조(R7 §1 · AC1 · AC2 · AC4 · AC25 · AC33).
# 본문 펜스는 tests/lib/skill_fence.py 로 표지로 뽑아 임시 리포에서 돌린다 — 손으로 옮긴 사본이 아니다.
#   session_fence          세션 폴더 펜스: 시작 줄 없음 · 마커(result.md)가 선 폴더 · artifact-critique/ 몫 폴더
#   setup_refusal_stops    세션 id 꼴 밖이면 rc ≠ 0 · 멈춤 줄 · 몫 폴더 없음(옛 길로 돌아가지 않는다)
#   merged_written_under_session  2.5 펜스가 병합 원본과 끝 값 사본을 몫 폴더에 쓰고 작업 폴더에 merged.yaml 이 없다
#   merge_takes_every_critic  비평자 수만큼의 파일을 모두 싣고, codex 의 목록은 --codex 일 때만 싣는다
#   merge_failure_stops    병합이나 끝 값 사본을 쓰지 못하면 0 이 아닌 종료 코드와 안내 줄을 낸다
#   restart_drops_answers  라운드를 비평자부터 다시 돌 때 앞 답을 비운다 — 새 답이 없는 비평자는 잃은 것으로 센다
#   round_commit_excludes_merged  라운드 커밋 · 변경 신호가 몫 폴더의 파일과 무관하다
#   codex_link_refused     레포가 심은 codex 링크 너머에 첫 글을 쓰지 않는다
#   codex_first_message_whole  첫 글이 여러 줄이면 끝 줄까지 남는다 — 앞서 도는 git 이 표준 입력을 먹지 않는다
#   dispatch_path_tag      반박자 dispatch 는 경로 칸만 싣는다
#   fences_end_to_end      2.5 → 응답 쓰기 → 4 합성 펜스: 끝 값을 적은 응답은 판정이 쓰이고, 빠진 응답은 degraded
#   response_is_literal    응답 안의 명령 · 백틱 · 역슬래시 · 끝 표지와 비슷한 줄이 글자 그대로 남는다
#   called_from_subfolder  하위 폴더에서 불러도 작업 트리 루트의 세션 폴더를 쓴다
#   usage                  모르는 갈래 · 빠진 인자 · 숫자가 아닌 번호는 2
#   finish_mark            끝 표시: UTC 시각 한 줄 · 새 비평의 첫 대상이 지운다 · 몫 폴더가 없거나, 그 폴더나 세션 폴더가 링크거나,
#                          리포 밖이거나, 시각을 얻지 못하면 쓰지 않고 실패한다
#   open_clears_or_fails   첫 대상의 open 이 앞 비평의 파일을 지우다 실패하면 뒤 대상도 열지 않는다 — 앞 비평이 끝났든 끊겼든, 일부만 지워졌든.
#                          지우기 전에 실패한 것은 여기서 보지 않는다 — 본문이 뒤 대상을 부르지 않는다(test_artifact_critique_skill.sh)
#   open_target_number     대상 번호가 1 이상의 정수가 아니면 2 — 앞 비평의 끝 표시를 둔 채 시작하지 않는다
#   targets_rounds_kept    대상 둘 · 라운드 둘: 산출물 이름이 서로 다르고 뒤의 것이 앞의 것을 바꾸지 않는다 · 세션 폴더 밖에 파일이 없다
#   synth_*                합성기 대조 — 값 없음 · 읽지 못함 · 인용 · 일부 · 블록 안의 값 줄 · 원본 그대로 · 사용법
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
. "$REPO_ROOT/shared/tests/assert.sh"

S="$PLUGIN_ROOT/skills/artifact-critique/SKILL.md"
ROUND="$PLUGIN_ROOT/scripts/artifact_round.sh"
SYN="$PLUGIN_ROOT/scripts/synthesize_artifact_findings.py"
NONCE="$PLUGIN_ROOT/scripts/qg_nonce.py"
FENCE="$PLUGIN_ROOT/tests/lib/skill_fence.py"
STOP_LINE="[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다"
STOP_ALL="[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 비평 전체를 끝낸다"   # 첫 대상
SID=artslots0001

TMP="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"
[ -n "${TMP}" ] && [ -d "${TMP}" ] || { echo "mktemp -d 실패"; exit 1; }
trap 'rm -rf "${TMP}"' EXIT
TMP="$(cd "$TMP" && pwd -P)" || exit 1   # TMPDIR 이 / 로 끝나면 // 가 남아 스크립트가 낸 경로와 글자가 다르다

mkrepo() {   # mkrepo <폴더> — 추적되는 doc.md 하나
  mkdir -p "$1" && git -C "$1" init -q -b main && git -C "$1" config user.name t \
    && git -C "$1" config user.email t@example.com && git -C "$1" config commit.gpgsign false || return 1
  printf '# 문서\n본문\n' > "$1/doc.md"
  git -C "$1" add doc.md && git -C "$1" commit -q -m init
}
fence() {   # fence <표지> <출력 파일> [--sub 옛 새]... — 본문 펜스를 뽑는다
  local marker="$1" out="$2"
  shift 2
  python3 "$FENCE" "$S" "$marker" "$@" > "$out"
}
run_fence() {   # run_fence <리포> <펜스 파일> — 세션 id 환경 변수 없이 리포에서 돈다
  ( cd "$1" && env -u CLAUDE_CODE_SESSION_ID CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" PYTHONDONTWRITEBYTECODE=1 bash "$2" )
}
endval() { tail -n 1 "$1" | sed -n 's/^qg-slot-end: \([0-9a-f]\{16\}\)$/\1/p'; }
SETUP_MARK='artifact_round.sh" open'
START_MARK='artifact_round.sh" codex-start'
KEY_MARK='artifact_round.sh" merge'
RESP_MARK='artifact_round.sh" response'
SYNTH_MARK='artifact_round.sh" synth'
FINISH_MARK='artifact_round.sh" finish'
ONE_CRITIC=(--sub '"<비평자 수>" [--codex]' 1)
COMMON_SUBS=(--sub '<session-id>' "$SID" --sub '<대상 번호>' 1 --sub '<라운드 번호>' 1)

note "── session_fence"
R="$TMP/r1"; mkrepo "$R"
fence "$SETUP_MARK" "$TMP/setup.sh" --sub '<session-id>' "$SID" --sub '<대상 번호>' 1; assert_eq "$?" 0 "세션 폴더 펜스가 본문에 하나"
out="$(run_fence "$R" "$TMP/setup.sh" 2>"$TMP/setup.err")"; rc=$?
assert_eq "$rc" 0 "세션 폴더 펜스 rc 0"
assert_not_contains "$out$(cat "$TMP/setup.err")" "Quality Gates 를 시작한다" "no_start_line: qg 시작 줄을 내지 않는다"
AC="$R/.claude/quality-gates/$SID/artifact-critique"
[ -d "$AC" ]; assert_eq "$?" 0 "몫 폴더 artifact-critique/ 가 세션 폴더 아래에 있다"
[ -f "$R/.claude/quality-gates/$SID/result.md" ]; assert_eq "$?" 0 "세션 폴더에 마커 result.md 가 선다"
printf 'keep\n' > "$AC/keep.txt"
fence "$SETUP_MARK" "$TMP/setup2.sh" --sub '<session-id>' "$SID" --sub '<대상 번호>' 2; run_fence "$R" "$TMP/setup2.sh" >/dev/null 2>&1
[ -f "$AC/keep.txt" ]; assert_eq "$?" 0 "두 번째 대상의 펜스는 몫 폴더를 지우지 않는다(--ensure)"
run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1
[ -d "$AC" ] && [ ! -e "$AC/keep.txt" ]; assert_eq "$?" 0 "첫 대상의 펜스는 앞 비평의 파일을 지운다 — 비평자가 죽은 라운드에 앞 비평의 지적이 실리지 않는다"

note "── setup_refusal_stops"
R="$TMP/r2"; mkrepo "$R"
fence "$SETUP_MARK" "$TMP/setup-bad.sh" --sub '<session-id>' 'bad id!' --sub '<대상 번호>' 1
run_fence "$R" "$TMP/setup-bad.sh" >"$TMP/bad.out" 2>"$TMP/bad.err"; rc=$?
[ "$rc" -ne 0 ]; assert_eq "$?" 0 "세션 id 꼴 밖이면 rc ≠ 0 (rc=${rc})"
assert_contains "$(cat "$TMP/bad.err")" "$STOP_ALL" "멈춤 줄: 첫 대상이면 전체를 끝낸다"
assert_contains "$(cat "$TMP/bad.err")" "허용 모양" "setup-qg.sh 의 사유를 그대로 보인다"
[ ! -e "$R/.claude" ]; assert_eq "$?" 0 "몫 폴더 · 세션 폴더를 만들지 않는다"
fence "$SETUP_MARK" "$TMP/setup-env.sh" --sub '<session-id>' "$SID" --sub '<대상 번호>' 1
( cd "$R" && CLAUDE_CODE_SESSION_ID=othersess0002 CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash "$TMP/setup-env.sh" ) >/dev/null 2>"$TMP/env.err"; rc=$?
[ "$rc" -ne 0 ] && grep -q -F "$STOP_ALL" "$TMP/env.err"; assert_eq "$?" 0 "다른 세션 id 를 거절하면 멈춘다"
[ ! -e "$R/.claude/quality-gates/$SID/artifact-critique" ]; assert_eq "$?" 0 "거절된 세션에 몫 폴더가 없다"

note "── merged_written_under_session"
R="$TMP/r3"; mkrepo "$R"
run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1
printf 'findings:\n  - {agent: artifact-critic, category: logic, target_anchor: "#s1", severity: CRITICAL, summary: "gap A", proposed_fix: "fix A"}\n' > "$R/.claude/quality-gates/$SID/artifact-critique/critic-1-t1-r1.yaml"
fence "$KEY_MARK" "$TMP/key.sh" "${COMMON_SUBS[@]}" "${ONE_CRITIC[@]}"
assert_eq "$?" 0 "2.5 펜스가 본문에 하나이고 자리표가 있다"
run_fence "$R" "$TMP/key.sh" >"$TMP/key.out" 2>"$TMP/key.err"; assert_eq "$?" 0 "2.5 펜스 rc 0"
AC="$R/.claude/quality-gates/$SID/artifact-critique"
M="$AC/merged-t1-r1.yaml"; MS="$AC/merged-t1-r1-slot.txt"
grep -q 'dedup_key' "$M" 2>/dev/null; assert_eq "$?" 0 "병합 원본 merged-t1-r1.yaml 이 몫 폴더에 있다"
[ -n "$(endval "$MS")" ]; assert_eq "$?" 0 "끝 값 사본 merged-t1-r1-slot.txt 의 끝 줄"
[ "$(sed '$d' "$MS")" = "$(cat "$M")" ]; assert_eq "$?" 0 "사본 = 원본 + 끝 줄"
assert_eq "$(grep -c 'qg-slot-end' "$M")" 0 "원본에는 끝 줄이 붙지 않는다(AC25)"
( cd "$R" && python3 "$SYN" --phase key --findings "$AC/critic-1-t1-r1.yaml" 2>/dev/null ) > "$TMP/key-direct.yaml"
cmp -s "$M" "$TMP/key-direct.yaml"; assert_eq "$?" 0 "merged_original_unchanged: 펜스가 쓴 병합 원본이 합성 첫째 걸음의 출력 그대로다 — 사본만 끝 줄을 갖는다(AC25)"
assert_eq "$(find "$R" -name 'merged*.yaml' ! -path '*/.claude/*' | wc -l | tr -d ' ')" 0 "작업 폴더에 merged*.yaml 이 없다(AC2)"

note "── merge_takes_every_critic"
mkdir -p "$AC/../codex"
for f in artifact-critique/critic-2-t1-r2 artifact-critique/critic-1-t1-r2 codex/findings-t1-r2; do
  printf 'findings:\n  - {agent: a, category: logic, target_anchor: "#s", severity: CRITICAL, summary: "%s", proposed_fix: "fix"}\n' "${f##*/}" > "$AC/../$f.yaml"
done
merged_from() { ( cd "$R" && "$ROUND" merge --session "$SID" --target 1 --round 2 "$@" ) >/dev/null 2>&1; grep -oE '(critic-[0-9]+|findings)-t1-r2' "$AC/merged-t1-r2.yaml" | sort -u | tr '\n' ' '; }
assert_eq "$(merged_from --critics 2)" "critic-1-t1-r2 critic-2-t1-r2 " "비평자 둘의 지적을 모두 싣고 codex 의 목록은 싣지 않는다"
assert_eq "$(merged_from --critics 2 --codex)" "critic-1-t1-r2 critic-2-t1-r2 findings-t1-r2 " "--codex 면 이번 라운드의 codex 목록도 싣는다"
merged_from --critics 3 >/dev/null
assert_contains "$(cat "$AC/merged-t1-r2.yaml")" "sources_failed: 1" "없는 비평자 파일은 잃은 것으로 센다"

note "── merge_failure_stops"
cp "$AC/critic-1-t1-r2.yaml" "$AC/critic-1-t1-r3.yaml"
for blocked in merged-t1-r3.yaml merged-t1-r3-slot.txt; do
  if [ "$blocked" = merged-t1-r3.yaml ]; then   # 덮어쓸 수 없는 옛 원본 — 실패를 놓치면 옛 지적으로 사본이 생긴다
    cp "$AC/merged-t1-r2.yaml" "$AC/$blocked"; chmod a-w "$AC/$blocked"
  else
    mkdir "$AC/$blocked"
  fi
  ( cd "$R" && "$ROUND" merge --session "$SID" --target 1 --round 3 --critics 1 ) >/dev/null 2>"$TMP/merge.err"; rc=$?
  [ "$rc" -ne 0 ]; assert_eq "$?" 0 "$blocked 을 쓰지 못하면 0 이 아니다 (rc=${rc})"
  assert_contains "$(cat "$TMP/merge.err")" "지적을 병합하지 못했다" "안내 줄: $blocked"
  [ ! -f "$AC/merged-t1-r3-slot.txt" ]; assert_eq "$?" 0 "반박자에게 줄 사본이 생기지 않는다: $blocked"
  rm -rf "$AC/merged-t1-r3.yaml" "$AC/merged-t1-r3-slot.txt"
done

note "── restart_drops_answers"
answer() { printf 'findings:\n  - {agent: a, category: logic, target_anchor: "#s", severity: CRITICAL, summary: "%s", proposed_fix: "fix"}\n' "$2" > "$AC/$1.yaml"; }
round() { ( cd "$R" && "$ROUND" "$1" --session "$SID" --target 1 --round 4 "${@:2}" ); }
answer critic-1-t1-r4 "옛 답 하나"; answer critic-2-t1-r4 "옛 답 둘"; answer critic-1-t1-r3 "앞 라운드"
round merge --critics 2 2>/dev/null; echo "옛 응답" | round response; echo "verdicts: []" | round verdicts
round restart --critics 2 >/dev/null 2>&1; assert_eq "$?" 0 "restart rc 0"
assert_eq "$(cd "$AC" && ls -d *-t1-r4* | tr '\n' ' ')" "critic-1-t1-r4.yaml critic-2-t1-r4.yaml " "라운드 번호를 알아볼 비평자 파일만 남는다"
answer critic-1-t1-r4 "새 답"   # 둘째 비평자는 답하지 않았다
round merge --critics 2 2>/dev/null; m="$(cat "$AC/merged-t1-r4.yaml")"
assert_contains "$m" "새 답" "새 답은 실린다(양의 짝)"
assert_not_contains "$m" "옛 답" "앞 경로를 읽은 답이 실리지 않는다"
assert_contains "$m" "sources_failed: 1" "새 답을 얻지 못한 비평자는 잃은 것으로 센다"
grep -q "앞 라운드" "$AC/critic-1-t1-r3.yaml"; assert_eq "$?" 0 "다른 라운드의 답은 그대로다"
rm -f "$AC/merged-t1-r4.yaml"; mkdir "$AC/merged-t1-r4.yaml"
round restart --critics 2 >/dev/null 2>"$TMP/restart.err"; assert_eq "$?" 1 "비우지 못하면 1"
assert_contains "$(cat "$TMP/restart.err")" "merged-t1-r4.yaml" "무엇을 비우지 못했는지 말한다"
rm -rf "$AC/merged-t1-r4.yaml"

note "── round_commit_excludes_merged"
sig_before="$(cd "$R" && bash "$PLUGIN_ROOT/scripts/artifact_change_signal.sh" doc.md)"
printf '# 문서\n고친 본문\n' > "$R/doc.md"
sig="$(cd "$R" && bash "$PLUGIN_ROOT/scripts/artifact_change_signal.sh" doc.md)"
assert_contains "$sig" "changed: true" "변경 신호는 대상 파일의 변경을 본다"
printf 'x\n' >> "$MS"
assert_eq "$(cd "$R" && bash "$PLUGIN_ROOT/scripts/artifact_change_signal.sh" doc.md)" "$sig" "몫 폴더의 파일이 바뀌어도 변경 신호는 같다"
assert_contains "$sig_before" "changed: false" "고치기 전 변경 신호(양의 짝)"
( cd "$R" && bash "$PLUGIN_ROOT/scripts/artifact_commit.sh" doc.md "critique(round 1): t" ) >/dev/null 2>&1
assert_eq "$(git -C "$R" show --name-only --format= HEAD)" "doc.md" "라운드 커밋 파일은 대상 하나 — 몫 폴더의 파일이 없다"

note "── codex_link_refused"
L="$TMP/r4"; mkrepo "$L"; run_fence "$L" "$TMP/setup.sh" >/dev/null 2>&1
CX="$L/.claude/quality-gates/$SID/codex"
fence "$START_MARK" "$TMP/start.sh" "${COMMON_SUBS[@]}" --sub '<8 hex>' 0a1b2c3d --sub '<canonical>' "$L/doc.md"
assert_eq "$?" 0 "띄우기 펜스가 본문에 하나"
mkdir "$TMP/linked"; echo mine > "$TMP/linked/prompt-t1-r1.md"; ln -s "$TMP/linked" "$CX"
assert_contains "$(DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 run_fence "$L" "$TMP/start.sh" 2>/dev/null)" "codex-review: FAILED run_dir_is_link" "링크면 실패로 멈춘다"
assert_eq "$(cat "$TMP/linked/prompt-t1-r1.md")" "mine" "링크 너머의 파일이 그대로다"
rm -f "$CX"
DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 run_fence "$L" "$TMP/start.sh" >/dev/null 2>&1
[ -s "$CX/prompt-t1-r1.md" ]; assert_eq "$?" 0 "링크가 아니면 첫 글을 쓴다(양의 짝)"

note "── codex_first_message_whole"
# 레포나 사용자의 git 설정(fsmonitor 훅 등)은 표준 입력을 읽을 수 있다 — 물려받은 입력을 모두 읽는 git 을 앞에 둔다.
mkdir "$TMP/greedy"
printf '#!/bin/sh\ncat >/dev/null\nexec "%s" "$@"\n' "$(command -v git)" > "$TMP/greedy/git"; chmod +x "$TMP/greedy/git"
fence "$START_MARK" "$TMP/start-long.sh" "${COMMON_SUBS[@]}" --sub '<8 hex>' 0a1b2c3d --sub '<canonical>' "$L/doc.md" \
  --sub '<첫 글의 나머지>' "가운데 줄 "'$(id) `id` \n'"

끝 줄"
PATH="$TMP/greedy:$PATH" DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 run_fence "$L" "$TMP/start-long.sh" >/dev/null 2>&1
assert_contains "$(head -n 1 "$CX/prompt-t1-r1.md")" "리뷰할 문서: doc.md (이 폴더 기준)" "첫 줄은 문서 경로"
assert_eq "$(sed -n 3p "$CX/prompt-t1-r1.md")" '가운데 줄 $(id) `id` \n' "첫 글의 가운데 줄이 글자 그대로다"
assert_eq "$(tail -n 1 "$CX/prompt-t1-r1.md")" "끝 줄" "첫 글의 끝 줄"

note "── dispatch_path_tag"
SF="$(cat "$S")"
assert_contains "$SF" '<merged_findings_file>${MERGED_FINDINGS_FILE}</merged_findings_file>' "반박자 dispatch 는 경로 칸"
for f in "$S" "$ROUND"; do
  g="$(cat "$f")"
  assert_eq "$(grep -oE '\$\{?MERGED_FINDINGS[A-Z_]*' <<< "$g" | grep -vxF '${MERGED_FINDINGS_FILE')" "" "지적 내용의 값을 어디에도 싣지 않는다: ${f##*/}"
  assert_not_contains "$g" '그대로 inline' "병합 내용을 프롬프트에 inline 하던 글이 없다: ${f##*/}"
  # 다르게 적은 글 칸도 잡는다 — 지적을 싣는 칸은 경로 칸 하나뿐이다
  assert_eq "$(grep -oE '<merged_findings[^>]*>[^<]*' <<< "$g" | grep -vxF '<merged_findings_file>${MERGED_FINDINGS_FILE}')" "" "지적을 싣는 칸은 경로 칸뿐이다: ${f##*/}"
done
assert_not_contains "$SF" 'merged.yaml' "작업 폴더의 merged.yaml 이 본문에 없다"
assert_contains "$SF" 'QG_INPUT_UNREADABLE: <읽지 못한 경로>' "읽지 못함 한 줄 글자"
RSH="$(cat "$ROUND" 2>/dev/null)"
assert_contains "$RSH" '--adversarial-response "$AC/adversarial-t${T}-r${R}.txt" --slot "$AC/merged-t${T}-r${R}-slot.txt"' "4 합성이 응답 전체와 칸 사본으로 대조한다"
assert_contains "$RSH" '--phase synth --findings "$AC/merged-t${T}-r${R}.yaml"' "4 합성은 병합 원본을 읽는다"
assert_contains "$SF" '`끝 값 없음` · `읽지 못함` 이면 그 값도 알린다' "판정 실패 질문이 끝 값 대조의 결과를 알린다"
assert_contains "$SF" '`verdicts-t<T>-r<R>.yaml` 에는 응답 안의 YAML 블록만 쓴다' "verdicts 는 블록만(판정 C-4)"

note "── fences_end_to_end"
fence "$RESP_MARK" "$TMP/resp-tpl.sh" "${COMMON_SUBS[@]}" --sub '<8 hex>' 0a1b2c3d >/dev/null
assert_eq "$?" 0 "응답 쓰기 펜스가 본문에 하나"
fence "$SYNTH_MARK" "$TMP/synth.sh" "${COMMON_SUBS[@]}"; assert_eq "$?" 0 "4 합성 펜스가 본문에 하나"
K="$(python3 -c 'import sys,yaml; print(yaml.safe_load(open(sys.argv[1],encoding="utf-8"))["findings"][0]["dedup_key"])' "$M")"
v="$(endval "$AC/merged-t1-r1-slot.txt")"
# 위 round 시험이 사본 끝에 줄을 더했다 — 2.5 를 다시 돌려 새 사본을 만든다(재시도와 같은 길)
run_fence "$R" "$TMP/key.sh" >/dev/null 2>&1
v="$(endval "$MS")"
BLOCK="verdicts:
  - {finding_key: \"$K\", verdict: reject, evidence: \"근거 있음\"}"
resp_fence() {   # resp_fence <응답 전체> <블록 본문> — 응답 쓰기 펜스를 그 글로 채워 돈다
  python3 "$FENCE" "$S" "$RESP_MARK" "${COMMON_SUBS[@]}" --sub '<8 hex>' 0a1b2c3d \
    --sub '<반박자 응답 전체 — 글자 그대로. 응답이 없으면 빈 줄>' "$1" \
    --sub '<응답 안의 YAML 블록 본문만 — 블록 밖 글(qg-slot-end: 줄 포함)과 펜스 줄은 넣지 않는다. 블록이 없으면 빈 줄>' "$2" > "$TMP/resp.sh" \
    && run_fence "$R" "$TMP/resp.sh"
}
resp_fence "qg-slot-end: $v
\`\`\`yaml
$BLOCK
\`\`\`" "$BLOCK"; assert_eq "$?" 0 "응답 쓰기 펜스 rc 0"
[ -f "$AC/adversarial-t1-r1.txt" ] && grep -q "qg-slot-end: $v" "$AC/adversarial-t1-r1.txt"; assert_eq "$?" 0 "응답 전체가 adversarial-t1-r1.txt 에"
assert_eq "$(grep -c 'qg-slot-end' "$AC/verdicts-t1-r1.yaml")" 0 "verdicts 에는 블록만(값 줄 없음)"
assert_eq "$(git -C "$R" status --porcelain --untracked-files=all | grep -v '^?? \.claude/')" "" "펜스들이 작업 폴더에 파일을 남기지 않는다 — 다음 라운드의 codex 가 변경으로 읽는다"
out="$(run_fence "$R" "$TMP/synth.sh" 2>/dev/null)"
assert_contains "$out" "degraded: false" "끝 값을 적은 응답 — 판정이 쓰인다"
assert_contains "$out" "adversarial_slot: ok" "대조 ok"
assert_contains "$out" "kept_critical: 0" "reject 가 반영됐다(양의 짝)"
resp_fence "$(printf '```yaml\n%s\n```' "$BLOCK")" "$BLOCK" >/dev/null 2>&1
out="$(run_fence "$R" "$TMP/synth.sh" 2>/dev/null)"
assert_contains "$out" "degraded_reason: adversarial" "값이 빠진 응답 — 판정 실패 길"
assert_contains "$out" "adversarial_slot: 끝 값 없음" "사유 끝 값 없음"
assert_contains "$out" "unadjudicated: 1" "값이 빠진 응답의 reject 는 쓰이지 않는다"

note "── response_is_literal"
TRICKY='$(touch pwned) `touch pwned` $HOME \n \\
QG_ADV_RESP_ 로 시작하는 줄
QG_ADV_RESP_ffffffff
끝 줄'
resp_fence "$TRICKY" "verdicts: []  # \$(touch pwned)" >/dev/null 2>&1
assert_eq "$(cat "$AC/adversarial-t1-r1.txt")" "$TRICKY" "응답이 글자 그대로다"
assert_eq "$(cat "$AC/verdicts-t1-r1.yaml")" 'verdicts: []  # $(touch pwned)' "판정 블록이 글자 그대로다"
[ ! -e "$R/pwned" ]; assert_eq "$?" 0 "응답 안의 명령이 돌지 않는다"

note "── called_from_subfolder"
R="$TMP/r6"; mkrepo "$R"; mkdir "$R/sub"
run_fence "$R/sub" "$TMP/setup.sh" >/dev/null 2>&1; assert_eq "$?" 0 "하위 폴더에서 open"
[ -d "$R/.claude/quality-gates/$SID/artifact-critique" ]; assert_eq "$?" 0 "몫 폴더는 작업 트리 루트에 있다"
assert_eq "$(find "$R/sub" -name .claude | wc -l | tr -d ' ')" 0 "하위 폴더에 세션 폴더를 만들지 않는다"

note "── usage"
rc_of() { ( cd "$R" && env -u CLAUDE_CODE_SESSION_ID "$ROUND" "$@" ) </dev/null >/dev/null 2>&1; printf '%s' "$?"; }
at=(--session "$SID" --target 1)
rc_unknown="$(rc_of nope "${at[@]}" --round 1)"; rc_no_round="$(rc_of synth "${at[@]}")"
rc_zero_critics="$(rc_of merge "${at[@]}" --round 1 --critics 0)"
assert_eq "$rc_unknown $rc_no_round $rc_zero_critics" "2 2 2" "사용법 오류는 2"
assert_eq "$(rc_of response "${at[@]}" --round 1/../../x) $(rc_of response "${at[@]}" --round 1)" "2 0" "숫자가 아닌 라운드 번호는 2 — 파일 이름에 넣지 않는다"
assert_eq "$(rc_of response --session "$SID" --target 1/../../x --round 1)" 2 "숫자가 아닌 대상 번호도 2"
err="$(cd "$R" && env LC_ALL=C GIT_CONFIG_GLOBAL=/dev/null GIT_TEST_ASSUME_DIFFERENT_OWNER=1 "$ROUND" synth "${at[@]}" --round 1 2>&1 >/dev/null </dev/null)"; rc=$?
assert_eq "$rc $(printf '%s' "$err" | grep -c 'dubious ownership') $(printf '%s' "$err" | grep -c '리포 밖')" "1 1 0" "git 이 거부한 레포를 리포 밖이라고 하지 않는다"

note "── finish_mark"
R="$TMP/r7"; mkrepo "$R"; AC="$R/.claude/quality-gates/$SID/artifact-critique"
run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1
fence "$FINISH_MARK" "$TMP/finish.sh" --sub '<session-id>' "$SID"; assert_eq "$?" 0 "끝 표시 펜스가 본문에 하나"
t0="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
out="$(TZ=XXX-09 run_fence "$R" "$TMP/finish.sh" 2>"$TMP/finish.err")"; rc=$?
t1="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
assert_eq "$rc [$out] [$(cat "$TMP/finish.err")]" "0 [] []" "성공은 0 이고 아무것도 내지 않는다"
stamp="$(cat "$AC/finished")"
assert_grep "$stamp" '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z$' "끝난 시각 한 줄"
assert_eq "$(wc -l < "$AC/finished" | tr -d ' ')" 1 "표시 파일은 한 줄"
[[ ! "$stamp" < "$t0" && ! "$stamp" > "$t1" ]]; assert_eq "$?" 0 "지역 시간대와 상관없이 UTC (${t0} ≤ ${stamp} ≤ ${t1})"
mark() { [ -e "$AC/finished" ] && echo 있음 || echo 없음; }
run_fence "$R" "$TMP/setup2.sh" >/dev/null 2>&1; after_second="$? $(mark)"
run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1; after_first="$(mark)"
assert_eq "$after_second $after_first" "1 있음 없음" "새 비평의 첫 대상만 앞 표시를 지우고, 그 전에는 뒤 대상을 열지 않는다"
R2="$TMP/r8"; mkrepo "$R2"; before="$(ls -A "$R2")"
run_fence "$R2" "$TMP/finish.sh" >/dev/null 2>"$TMP/finish.err"; rc_no_folder=$?
assert_eq "$rc_no_folder $(ls -A "$R2")" "1 $before" "몫 폴더가 없으면 만들지 않고 실패한다"
assert_eq "$(grep -c . "$TMP/finish.err")" 1 "몫 폴더 없음 — 표준 오류 한 줄"
R3="$TMP/r9"; mkrepo "$R3"; run_fence "$R3" "$TMP/setup.sh" >/dev/null 2>&1
AC="$R3/.claude/quality-gates/$SID/artifact-critique"
rm -rf "$AC"; mkdir "$TMP/target"; ln -s "$TMP/target" "$AC"
run_fence "$R3" "$TMP/finish.sh" >/dev/null 2>&1; rc_folder_link=$?
assert_eq "$rc_folder_link $(ls -A "$TMP/target")" "1 " "몫 폴더가 링크면 너머에 쓰지 않는다"
rm "$AC"; mv "$R3/.claude/quality-gates/$SID" "$TMP/moved"; mkdir "$TMP/moved/artifact-critique"; ln -s "$TMP/moved" "$R3/.claude/quality-gates/$SID"
run_fence "$R3" "$TMP/finish.sh" >/dev/null 2>&1; rc_session_link=$?
assert_eq "$rc_session_link $(ls -A "$TMP/moved/artifact-critique")" "1 " "세션 폴더가 링크여도 너머에 쓰지 않는다"
rm "$R3/.claude/quality-gates/$SID"; mv "$TMP/moved" "$R3/.claude/quality-gates/$SID"
printf '남의 글\n' > "$TMP/mine"; ln -s "$TMP/mine" "$AC/finished"
run_fence "$R3" "$TMP/finish.sh" >/dev/null 2>&1
assert_eq "$(cat "$TMP/mine")" "남의 글" "finished 자리가 링크여도 그 너머의 파일은 그대로다"
[ -f "$AC/finished" ] && [ ! -L "$AC/finished" ]; assert_eq "$?" 0 "링크 자리에 표시 파일이 놓인다"
rm "$AC/finished"; mkdir "$AC/finished"
run_fence "$R3" "$TMP/finish.sh" >/dev/null 2>"$TMP/finish.err"; rc=$?
assert_eq "$rc $(grep -c . "$TMP/finish.err")" "1 1" "쓰지 못하면 1 과 표준 오류 한 줄"
assert_contains "$(cat "$TMP/finish.err")" "$AC/finished" "무엇을 쓰지 못했는지 말한다"
assert_contains "$(cat "$TMP/finish.err")" "Is a directory" "왜 쓰지 못했는지 말한다"
rmdir "$AC/finished"; mkdir "$TMP/noclock"; printf '#!/bin/sh\necho no-clock >&2\nexit 1\n' > "$TMP/noclock/date"; chmod +x "$TMP/noclock/date"
PATH="$TMP/noclock:$PATH" run_fence "$R3" "$TMP/finish.sh" >/dev/null 2>"$TMP/finish.err"; rc=$?
assert_eq "$rc $(ls -A "$AC")" "1 " "시각을 얻지 못하면 빈 표시를 남기지 않는다"
assert_eq "$(grep -c . "$TMP/finish.err") $(grep -cF "$AC/finished" "$TMP/finish.err") $(grep -c no-clock "$TMP/finish.err")" "1 1 1" "시각 실패 — 한 줄에 쓰지 못한 자리와 까닭"
mkdir "$TMP/no-repo"
GIT_CEILING_DIRECTORIES="$TMP" LC_ALL=C run_fence "$TMP/no-repo" "$TMP/finish.sh" >/dev/null 2>"$TMP/finish.err"; rc=$?
assert_eq "$rc $(grep -c . "$TMP/finish.err") $(ls -A "$TMP/no-repo")" "1 1 " "리포 밖 — 1 과 표준 오류 한 줄"
assert_contains "$(cat "$TMP/finish.err")" "artifact-critique/finished" "리포 밖 — 무엇을 쓰지 못했는지 말한다"
assert_contains "$(cat "$TMP/finish.err")" "not a git repository" "리포 밖 — git 이 댄 까닭을 싣는다"
assert_eq "$(rc_of finish) $(rc_of finish "${at[@]}")" "2 2" "finish 는 --session 만 받는다"

note "── open_clears_or_fails"
R="$TMP/r10"; mkrepo "$R"; RD="$R/.claude/quality-gates/$SID"; AC="$RD/artifact-critique"
for before in 끝난 끊긴; do
  for case in a-w:artifact-critique a-r:artifact-critique a-w:artifact-critique/held a-w:codex; do   # 하나도 못 지움 · 목록을 못 봐 못 지움 · 나머지만 지워짐 · codex 의 첫 글만 남음
    held="${case#*:}"
    run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1
    [ "$before" = 끊긴 ] || run_fence "$R" "$TMP/finish.sh"
    mkdir -p "$RD/$held" "$RD/codex"; echo "앞 비평" > "$RD/$held/prompt-t1-r2.md"; chmod "${case%%:*}" "$RD/$held"
    for n in "" 2; do   # 본문은 첫 대상이 실패하면 끝낸다 — 그래도 뒤 대상을 부른 경우
      stop="$STOP_ALL"; [ -z "$n" ] || stop="$STOP_LINE"
      out="$(run_fence "$R" "$TMP/setup$n.sh" 2>"$TMP/open.err")"; rc=$?
      assert_eq "$rc $(grep -c artifact-critique-dir <<< "$out")" "1 0" "$before 비평의 파일을 지우지 못하면 열지 않는다: $case · 대상 ${n:-1}"
      assert_contains "$(cat "$TMP/open.err")" "$stop" "멈춤 줄: $before 비평 · $case · 대상 ${n:-1}"
      [ -n "$n" ] || assert_contains "$out" "앞 실행의 codex 닫기 rc=" "파일을 지우지 못해도 앞 codex 창은 닫는다: $before 비평 · $case"
    done
    chmod u+rw "$RD/$held"
    run_fence "$R" "$TMP/setup.sh" >/dev/null 2>&1; rc=$?; run_fence "$R" "$TMP/setup2.sh" >/dev/null 2>&1
    assert_eq "$rc $? $(find "$RD" -name 'prompt-t*')" "0 0 " "지울 수 있으면 지우고 둘 다 연다(양의 짝): $before 비평 · $case"
  done
done
run_fence "$R" "$TMP/finish.sh"

note "── open_target_number"
for bad in 01 0 "" "<대상 번호>" "1 " t1; do
  assert_eq "$(rc_of open --session "$SID" --target "$bad") $(mark)" "2 있음" "대상 번호 [$bad] 는 사용법 오류다"
done
assert_eq "$(rc_of open --session "$SID" --target 1) $(mark)" "0 없음" "지울 수 있으면 첫 대상이 지우고 연다(양의 짝)"
assert_eq "$(rc_of open --session "$SID" --target 10)" 0 "두 자리 대상 번호도 연다"

note "── targets_rounds_kept"
R="$TMP/r5"; mkrepo "$R"; RD="$R/.claude/quality-gates/$SID"
rounds() { ( cd "$RD" && find . -type f -name '*-t[0-9]*-r[0-9]*' -exec "$@" {} + | sort ); }   # 라운드 산출물에 명령을 돌린다
step() {   # step <표지> [--sub 옛 새]... — 이번 대상 · 라운드의 펜스를 뽑아 돌리고, 실패하면 적어 둔다
  local marker="$1"
  shift
  fence "$marker" "$TMP/step.sh" --sub '<session-id>' "$SID" --sub '<대상 번호>' "$t" "$@" \
    && DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 run_fence "$R" "$TMP/step.sh" >/dev/null 2>&1 || failed="$failed [t$t-r$r $marker]"
}
failed=""; touched=""; want=""; before=""
for t in 1 2; do
  r=0; step "$SETUP_MARK"
  for r in 1 2; do
    k="t$t-r$r"; N=(--sub '<라운드 번호>' "$r"); H=(--sub '<8 hex>' 0a1b2c3d)
    step "$START_MARK" "${N[@]}" "${H[@]}" --sub '<canonical>' "$R/doc.md" --sub '<첫 글의 나머지>' "first $k"
    printf 'findings:\n  - {agent: artifact-critic, category: logic, target_anchor: "#s", severity: CRITICAL, summary: "gap %s", proposed_fix: "fix"}\n' "$k" > "$RD/artifact-critique/critic-1-$k.yaml"
    step "$KEY_MARK" "${N[@]}" "${ONE_CRITIC[@]}"
    step "$RESP_MARK" "${N[@]}" "${H[@]}" --sub '<반박자 응답 전체 — 글자 그대로. 응답이 없으면 빈 줄>' "response $k" \
      --sub '<응답 안의 YAML 블록 본문만 — 블록 밖 글(qg-slot-end: 줄 포함)과 펜스 줄은 넣지 않는다. 블록이 없으면 빈 줄>' "verdicts: []  # $k"
    step "$SYNTH_MARK" "${N[@]}"
    now="$(rounds cksum)"
    touched="$touched$(comm -23 <(printf '%s\n' "$before") <(printf '%s\n' "$now") | grep .)"; before="$now"
    want="$want
./artifact-critique/adversarial-$k.txt
./artifact-critique/critic-1-$k.yaml
./artifact-critique/merged-$k-slot.txt
./artifact-critique/merged-$k.yaml
./artifact-critique/verdicts-$k.yaml
./codex/findings-$k.yaml
./codex/prompt-$k.md"
  done
done
assert_eq "$failed" "" "대상 둘 · 라운드 둘의 펜스가 모두 rc 0"
assert_eq "$(rounds printf '%s\n')" "$(printf '%s\n' "$want" | grep . | sort)" "산출물 이름이 대상 · 라운드마다 다르고 끝까지 남는다"
assert_eq "$touched" "" "뒤 대상 · 라운드가 앞의 산출물을 바꾸지 않는다"
assert_eq "$(git -C "$R" status --porcelain --untracked-files=all | sed 's|\(\.claude/quality-gates/\).*|\1|' | sort -u)" "?? .claude/quality-gates/" "펜스를 끝까지 돌려도 세션 폴더 밖에 파일이 없다"

note "── synth (합성기 대조)"
D="$TMP/syn"; mkdir -p "$D"
printf 'findings:\n  - {agent: artifact-critic, category: logic, target_anchor: "#a", severity: CRITICAL, summary: "gap A", proposed_fix: "fix"}\n  - {agent: artifact-critic, category: logic, target_anchor: "#b", severity: IMPORTANT, summary: "gap B", proposed_fix: "fix"}\n' > "$D/critic.yaml"
python3 "$SYN" --phase key --findings "$D/critic.yaml" > "$D/merged.yaml" 2>/dev/null
cp "$D/merged.yaml" "$D/merged.orig"
python3 "$NONCE" attach "$D/merged.yaml" "$D/slot1.txt" >/dev/null
printf 'other slot\n' > "$D/other.src"; python3 "$NONCE" attach "$D/other.src" "$D/slot2.txt" >/dev/null
V1="$(endval "$D/slot1.txt")"; V2="$(endval "$D/slot2.txt")"
cmp -s "$D/merged.yaml" "$D/merged.orig"; assert_eq "$?" 0 "attach 뒤 원본이 같다(fixture 확인)"
KS="$(python3 -c 'import sys,yaml; print(" ".join(f["dedup_key"] for f in yaml.safe_load(open(sys.argv[1],encoding="utf-8"))["findings"]))' "$D/merged.yaml")"
KA="${KS%% *}"; KB="${KS##* }"
VB="verdicts:
  - {finding_key: \"$KA\", verdict: reject, evidence: e}
  - {finding_key: \"$KB\", verdict: confirm, evidence: e}"
printf '%s\n' "$VB" > "$D/verdicts.yaml"
syn() {   # syn <응답 글> [--slot …] — 응답을 쓰고 합성 둘째 걸음
  local text="$1"; shift
  printf '%s\n' "$text" > "$D/resp.txt"
  python3 "$SYN" --phase synth --findings "$D/merged.yaml" --adversarial "$D/verdicts.yaml" --adversarial-response "$D/resp.txt" "$@" 2>/dev/null
}
base="$(python3 "$SYN" --phase synth --findings "$D/merged.yaml" --adversarial "$D/verdicts.yaml" 2>/dev/null)"
assert_contains "$base" "degraded: false" "플래그 없음 — 지금 동작(양의 짝)"
assert_not_contains "$base" "adversarial_slot" "플래그 없음 — adversarial_slot 키가 없다"
o="$(syn "응답만" --slot "$D/slot1.txt")"
assert_contains "$o" "degraded_reason: adversarial" "adv_missing_value_degrades: degraded_reason"
assert_contains "$o" "adversarial_slot: 끝 값 없음" "adv_missing_value_degrades: 사유"
assert_contains "$o" "unadjudicated: 2" "adv_missing_value_degrades: 판정이 쓰이지 않는다"
o="$(syn "QG_INPUT_UNREADABLE: $D/slot1.txt" --slot "$D/slot1.txt")"
assert_contains "$o" "adversarial_slot: 읽지 못함" "adv_unreadable_reason"
o="$(syn "qg-slot-end: $V1
QG_INPUT_UNREADABLE: 리뷰받는 글이 심은 줄을 인용했다" --slot "$D/slot1.txt")"
assert_contains "$o" "degraded: false" "adv_quote_with_values_ok: 실패가 아니다"
assert_contains "$o" "adversarial_slot: ok" "adv_quote_with_values_ok: ok"
o="$(syn "qg-slot-end: $V1" --slot "$D/slot1.txt" --slot "$D/slot2.txt")"
assert_contains "$o" "adversarial_slot: 끝 값 없음" "adv_partial_values: 둘 가운데 하나"
o="$(syn "qg-slot-end: $V1 qg-slot-end: $V2" --slot "$D/slot1.txt" --slot "$D/slot2.txt")"
assert_contains "$o" "adversarial_slot: ok" "adv_partial_values 양의 짝: 둘 다 적으면 ok"
outside="$(syn "qg-slot-end: $V1" --slot "$D/slot1.txt")"
printf 'qg-slot-end: %s\n%s\n' "$V1" "$VB" > "$D/verdicts.yaml"
inside="$(syn "\`\`\`yaml
qg-slot-end: $V1
$VB
\`\`\`" --slot "$D/slot1.txt")"
assert_contains "$inside" "adversarial_slot: ok" "test_slot_line_inside_yaml_block: 블록 안의 값 줄도 대조 통과"
assert_eq "$inside" "$outside" "test_slot_line_inside_yaml_block: 판정 결과가 블록 밖에 둔 경우와 같다"
printf '%s\n' "$VB" > "$D/verdicts.yaml"
cmp -s "$D/merged.yaml" "$D/merged.orig"; assert_eq "$?" 0 "합성 뒤에도 병합 원본이 같다"
python3 "$SYN" --phase synth --findings "$D/merged.yaml" --adversarial "$D/verdicts.yaml" --slot "$D/slot1.txt" >/dev/null 2>&1
assert_eq "$?" 2 "--adversarial-response 없는 --slot 은 사용법 오류"
python3 "$SYN" --phase synth --findings "$D/merged.yaml" --adversarial "$D/verdicts.yaml" --adversarial-response "$D/resp.txt" --slot "" >/dev/null 2>&1
assert_eq "$?" 2 "빈 --slot 은 사용법 오류"
o="$(python3 "$SYN" --phase synth --findings "$D/merged.yaml" --adversarial "$D/verdicts.yaml" --adversarial-response "$D/none.txt" --slot "$D/slot1.txt" 2>/dev/null)"
assert_contains "$o" "adversarial_slot: 응답 없음" "응답 파일이 없으면 응답 없음 — 끝 값 괄호가 아니다"
assert_contains "$o" "degraded_reason: adversarial" "응답 파일이 없어도 판정 실패 길(fail-closed)"
for body in "" "  	"; do
  o="$(syn "$body" --slot "$D/slot1.txt")"
  assert_contains "$o" "adversarial_slot: 응답 없음" "빈 응답(펜스의 빈 줄) — 응답 없음 [${#body}]"
  assert_not_contains "$o" "adversarial_slot: 끝 값 없음" "빈 응답 — 끝 값 없음이 아니다 [${#body}]"
  assert_contains "$o" "degraded_reason: adversarial" "빈 응답 — 판정 실패 길 [${#body}]"
  assert_contains "$o" "unadjudicated: 2" "빈 응답 — 판정이 쓰이지 않는다 [${#body}]"
done

note "── QG_NAMES"
assert_eq "$(grep -c -F -- "|merged-t[0-9]+-r[0-9]+(\\.yaml|-slot\\.txt)|adversarial-t[0-9]+-r[0-9]+\\.txt|" "$PLUGIN_ROOT/scripts/review-diff.sh")" 1 "QG_NAMES: artifact-critique 몫 폴더 꼴"
assert_contains "$(cat "$PLUGIN_ROOT/skills/quality-pipeline/references/state-file-format.md")" '`artifact-critique/`' "상태 문서: 몫 폴더"

finish

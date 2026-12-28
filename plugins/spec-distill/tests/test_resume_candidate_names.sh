#!/usr/bin/env bash
# guards: plugins/spec-distill/scripts/interview_state.py plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/context-build/references/state-file.md
# 이어 갈 후보 이름이 셸 리터럴(`ARG_PATH='<후보 경로>'`)에 붙기 전에 허용 글자로 걸러진다 — 심은 이름이 명령을 돌리지 못한다.
# 재현은 임시 레포에서만 돈다.
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/scripts/interview_state.py"
  echo "plugins/spec-distill/skills/context-build/SKILL.md"
  echo "plugins/spec-distill/skills/context-build/references/state-file.md"
  exit 0
fi
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
unset DEVBREW_SPEC_DISTILL_DISABLE DEVBREW_SKIP_HOOKS DEVBREW_SPEC_DISTILL_TTL_HOURS
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT

fence() {   # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
ENTRY="$(fence "$SD/skills/context-build/SKILL.md" context-state-entry)"
[ -n "$ENTRY" ] && ok "전제: 진입 펜스를 뽑았다" || no "전제: 진입 펜스가 비었다 — 아래 칸이 공허하다"
in_sess() {   # in_sess <저장소> <스크립트>
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-candname1 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-candname1 bash -c "$2" 2>&1 )
}

R="$T/repo"; mkdir -p "$R"; git -C "$R" init -q -b main
git -C "$R" config user.email t@t.t; git -C "$R" config user.name t
D="$R/docs/superpowers/interview"; mkdir -p "$D"
REC="$D/2026-10-25-cand-interview.md"
printf -- '---\ntype: intent-record\n---\n\n## 요청\n\n후보 이름.\n' > "$REC"
st='---\ntype: interview-state\nseed: 없음\nintent_record: docs/superpowers/interview/2026-10-25-cand-interview.md\n---\n\n## R1\n\n- 기록.\n'
BAD="$D/x';touch PWNED;'-interview.state.md"
GOOD="$D/2026-10-25-cand-brief-interview.state.md"
printf -- "$st" > "$BAD"; printf -- "$st" > "$GOOD"
git -C "$R" add -- docs; git -C "$R" commit -q -m record

o="$(in_sess "$R" "ARG_PATH='$REC'
$ENTRY")"
cands="$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "context-state: ASK" "1: 끝나지 않은 상태 파일이 있으면 ASK"
assert_eq "$cands" "$GOOD" "1: 허용 글자 밖 이름(작은따옴표 · 세미콜론)은 후보로 내지 않는다"
assert_contains "$o" "허용 글자" "1: 뺀 후보와 그 사유를 알린다"

# 상태 파일 문서의 지시대로 후보마다 펜스를 다시 돈다 — 무엇이 후보로 나와도 명령이 돌지 않아야 한다.
# 아래 재현이 따르는 그 지시가 문서에 있는지 먼저 확인한다(지시가 바뀌면 재현이 엉뚱한 길을 잰다).
ASKS="$(awk '/^### 이어 갈 때/{f=1;next} /^### /{f=0} f' "$SD/skills/context-build/references/state-file.md" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$ASKS" "이어 감이면 고른 후보로 3.6 펜스를 \`ARG_PATH='<후보 경로>'\` 로 다시 돌리고" "2: 상태 파일 문서가 고른 후보로 3.6 펜스를 다시 돌리라고 한다"
assert_contains "$ASKS" "후보 경로는 \`candidate:\` 줄의 글자 그대로만 붙인다" "2: 상태 파일 문서가 후보 경로를 candidate 줄 글자 그대로만 붙이라고 한다"
printf '%s\n' "$cands" | while IFS= read -r c; do
  [ -n "$c" ] || continue
  in_sess "$R" "ARG_PATH='$c'
$ENTRY" >/dev/null
done
[ ! -e "$R/PWNED" ] && ok "2: 후보로 다시 돌아도 심은 명령이 돌지 않는다" || no "2: 심은 이름이 셸 명령을 돌렸다(PWNED 생김)"

# 직접 넘긴 상태 파일 경로도 같은 글자 규칙으로 판정한다(이름 검사가 후보 목록에만 있지 않다).
o="$(cd "$R" && CLAUDE_PLUGIN_ROOT="$SD" python3 "$SD/scripts/interview_state.py" entry --arg "$BAD" --session sess-candname1 2>&1)"
assert_contains "$(printf '%s\n' "$o" | tail -n 1)" "context-state: REJECT" "3: 허용 글자 밖 상태 파일 경로를 직접 넘기면 REJECT"

# 5: 작업 트리 루트 경로에 받지 않는 글자(작은따옴표 · 줄바꿈 · 탭 같은 제어 글자 · DEL)가 들면 이름이 멀쩡한 후보도 내지 않는다 — 루트의 글자는
# 상대 경로 검사에 보이지 않는다. 펜스(셸 리터럴)를 거치지 않고 스크립트를 직접 부른다: 이 경로는 리터럴에 붙이는 순간 리터럴을 깬다.
entry_at() {   # entry_at <저장소> <--arg 값>
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" python3 "$SD/scripts/interview_state.py" entry --arg "$2" --session sess-candname1 2>&1 )
}
bad_root() {   # bad_root <라벨> <루트 경로> — 이름이 멀쩡한 기록과 상태 파일을 그 루트의 저장소에 두고 부른다
  local QR="$2" QD QREC QGOOD o
  mkdir -p "$QR"; git -C "$QR" init -q -b main
  git -C "$QR" config user.email t@t.t; git -C "$QR" config user.name t
  QD="$QR/docs/superpowers/interview"; mkdir -p "$QD"
  QREC="$QD/2026-10-25-cand-interview.md"; QGOOD="$QD/2026-10-25-cand-brief-interview.state.md"
  printf -- '---\ntype: intent-record\n---\n\n## 요청\n\n후보 이름.\n' > "$QREC"; printf -- "$st" > "$QGOOD"
  git -C "$QR" add -- docs; git -C "$QR" commit -q -m record
  o="$(entry_at "$QR" "$QREC")"
  assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "" "5($1): 루트 경로에 받지 않는 글자가 들면 이름이 멀쩡한 후보도 내지 않는다"
  assert_contains "$o" "허용 글자" "5($1): 뺀 후보와 그 사유를 알린다"
  o="$(entry_at "$QR" "$QGOOD")"
  assert_contains "$(printf '%s\n' "$o" | tail -n 1)" "context-state: REJECT" "5($1): 그 루트의 상태 파일 경로를 직접 넘기면 REJECT"
}
bad_root "작은따옴표" "$T/ro'ot"
bad_root "탭" "$T/ro"$'\t'"ot"
bad_root "DEL" "$T/ro"$'\177'"ot"
bad_root "줄바꿈" "$T/ro"$'\n'"ot"
# 양성 짝 — 같은 꼴의 저장소라도 루트 경로가 멀쩡하면 그 후보를 낸다(위 칸들이 다른 까닭으로 비지 않았다)
o="$(entry_at "$R" "$REC")"
assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "$GOOD" "5(양성 짝): 루트 경로가 멀쩡하면 직접 불러도 후보를 낸다"

# 6: 이름에 줄바꿈이 든 후보는 내지 않는다 — candidate 줄은 한 줄에 경로 하나다.
NL="$D/2026-10-25-nl"$'\n'"x-interview.state.md"
printf -- "$st" > "$NL"
o="$(entry_at "$R" "$REC")"
assert_eq "$(printf '%s\n' "$o" | sed -n 's/^candidate: //p')" "$GOOD" "6: 이름에 줄바꿈이 든 후보는 내지 않는다"
assert_eq "$(printf '%s\n' "$o" | grep -c '^x-interview\.state\.md$')" "0" "6: 줄바꿈 뒤 조각이 제 줄로 새어 나오지 않는다"
rm -f -- "$NL"

# 사용자가 @ 로 직접 넘긴 경로는 스크립트가 보기 전에 셸 리터럴이 된다 — 3.6 절이 셸에 붙이기 전의 글자 확인을 지시한다.
S36="$(awk '/^### 3\.6 /{f=1;next} /^### /{f=0} f' "$SD/skills/context-build/SKILL.md" | tr '\n' ' ')"
assert_contains "$S36" "그 경로에 작은따옴표 · 줄바꿈 · 제어 글자가 있으면 셸에 붙이지 말고 그 사유를 보이고 멈춘다" "4: 3.6 절이 직접 넘긴 경로를 셸에 붙이기 전에 글자로 확인한다"
assert_contains "$S36" "「이어 감」 의 후보 경로도 같은 확인을 거친다" "4: 이어 감의 후보 경로도 같은 확인을 거친다"
# 3.6 확인은 리터럴을 깨는 글자로만 좁다 — 레포 루트의 ~ · 괄호 · + 같은 정상 경로를 막지 않는다(스크립트의 루트 규칙과 같다)
assert_not_contains "$S36" "백틱 · 줄바꿈 등" "4: 3.6 확인이 셸을 깨지 않는 글자까지 막지 않는다"

finish

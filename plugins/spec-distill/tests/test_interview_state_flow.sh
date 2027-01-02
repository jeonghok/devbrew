#!/usr/bin/env bash
# R7 §1 — 인터뷰 상태 파일: 진입 판결 · 끝내기 커밋 · 옛 자리 이월 · reviewing-brief 의 degrade 원장 (AC2 · AC3 · AC4 · AC5 · AC12).
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
unset DEVBREW_SPEC_DISTILL_TTL_HOURS
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT

fence() {   # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
nob() { no "$1"; printf '      출력: %s\n' "$2"; }   # 실패 이름은 고정 — 출력은 따로 보인다
SK="$SD/skills/context-build/SKILL.md"; SF="$SD/skills/context-build/references/state-file.md"
FIN="$SD/skills/context-build/references/finishing.md"; FIN_R="$SD/skills/context-build/references/finishing-review.md"; FIN_C="$SD/skills/context-build/references/finishing-close.md"; RB="$SD/skills/reviewing-brief/SKILL.md"

# AC2 — production 표면의 state.local.md 는 §1-7 이월 문면과 정리 코드에만
hits="$(cd "$ROOT_REPO" && git grep --untracked -lF 'state.local.md' -- plugins/spec-distill/skills plugins/spec-distill/references plugins/spec-distill/scripts plugins/spec-distill/templates | sort)"
want="$(printf '%s\n' plugins/spec-distill/scripts/interview_state.py plugins/spec-distill/scripts/ledger_sweep.py plugins/spec-distill/skills/context-build/references/state-file.md | sort)"
assert_eq "$hits" "$want" "AC2: state.local.md 는 이월 문면(state-file.md) · interview_state.py · ledger_sweep.py 에만"
grep -cF 'state.local.md' "$SF" | grep -qx 1 && ok "AC2: state-file.md 의 옛 이름은 §1-7 이월 문단 하나에만" || no "AC2: state-file.md 의 옛 이름 횟수"
# 같은 개념의 다른 이름(세션 폴더 · Bash 전용 쓰기 · 세션 종료 정리)도 인터뷰 표면에서 사라졌다
for tok in 'PN1' 'per-session' 'Bash 로만' 'SessionEnd' 'Bash write contract'; do
  grep -qF -- "$tok" "$SK" "$SD"/skills/context-build/references/*.md \
    && no "AC2(별칭): 인터뷰 표면에 「${tok}」 이 남았다" || ok "AC2(별칭): 인터뷰 표면에 「${tok}」 없음"
done

# 경로 적기 — 커밋되는 상태 파일에 이 컴퓨터의 홈 경로가 남지 않게 한다. 조사 agent 가 돌려준 글도 같다.
# 깨지면: 공개 레포에 올린 상태 파일에 사용자의 홈 폴더 이름이 실린다.
# 조건과 동사까지 문다 — 「적지 않는다」 로 뒤집거나 두 조건을 맞바꾼 글이 지나가지 않게
paths="$(awk '/^\*\*경로 적기\*\*/{f=1} f&&/^$/{exit} f' "$SK")"
for w in '작업 트리 안이면 레포 루트 기준 상대경로로, 그 밖의 홈 폴더 아래면 `~/` 로 시작하게 적는다.' '조사 agent 가 돌려준 글도 경로만 이렇게 바꾸고' '바꾸고 나머지는 글자 그대로 옮긴다.'; do
  case "$paths" in *"$w"*) ok "경로 적기: 「${w}」 가 있다" ;; *) no "경로 적기: 「${w}」 가 없다" ;; esac
done
# 깨지면: 사용자의 말에 든 홈 폴더 경로가 커밋되거나, 경로 말고 다른 글자까지 고친다.
# 두 조각 모두 동사까지 문다 — 「전체 경로만 바꾸지 않는다」 처럼 뒤집은 글이 지나가지 않게
for w in 'user_statements' '풀린 입력'; do
  case "$(grep -F '전체 경로만 이렇게 바꾸고' <<<"$paths" | grep -F '나머지 글자는 바꾸지 않는다')" in *"$w"*) ok "경로 적기: ${w} 는 전체 경로만 바꾼다" ;; *) no "경로 적기: ${w} 는 전체 경로만 바꾼다는 말이 없다" ;; esac
done
# 깨지면: 조사 원문을 옮기는 걸음이 경로까지 글자 그대로 옮기라고 해, 위 규칙과 부딪친다
copies="$(cat "$SK" "$SD"/skills/context-build/references/*.md | grep -E 'verbatim 으로 남기|아래 verbatim')"; n="$(grep -c . <<<"$copies")"; m="$(grep -c '경로 적기' <<<"$copies")"
{ [ "$n" -gt 0 ] && [ "$n" = "$m" ]; } && ok "경로 적기: 조사 원문을 옮기는 자리마다 가리킨다(${m}/${n})" || no "경로 적기: 가리키지 않는 자리가 있다(${m}/${n})"

# AC3 — 진입 펜스 판결 · 상태 파일 첫 키
iv="$T/iv"; mkdir -p "$iv/docs/superpowers/interview" && git -C "$iv" init -q
D="$iv/docs/superpowers/interview"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n## R1\n' > "$D/2026-10-15-t-interview.state.md"
ent() { ( cd "$iv" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-iv000001 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-iv000001 \
          bash -c "ARG_PATH='$1'
$(fence "$SK" context-state-entry)" 2>/dev/null | tail -n 1 ); }
[ -n "$(fence "$SK" context-state-entry)" ] && ok "AC3: SKILL 에 진입 펜스(context-state-entry)가 있다" || no "AC3: 진입 펜스가 없다"
assert_eq "$(ent "$D/2026-10-15-t-interview.state.md")" "context-state: RESUME $D/2026-10-15-t-interview.state.md" "AC3: @<…>.state.md 는 이어 가는 분기"
# 판결 표는 SKILL 줄 상한(test_conducting_interview_stage.sh SKILL_LINE_CAP) 때문에 state-file.md 「### 진입 판결」 에 산다.
# REJECT 는 SKILL 이 멈추는 판결이라 SKILL 에 남는다. SKILL 은 판결마다의 동작이 state-file.md 에 있다는 줄을 갖는다.
SF_VERDICT="$(python3 -I -c '
import sys
t = open(sys.argv[1], encoding="utf-8").read()
i = t.find("### 진입 판결")
print(t[i:t.find("\n### ", i + 1)] if i >= 0 else "")' "$SF")"
printf '%s\n' "$SF_VERDICT" | grep -qF '`context-state: RESUME <경로>`' && ok "AC3: state-file.md 판결 표에 RESUME 행" || no "AC3: state-file.md 판결 표에 RESUME 행이 없다"
for v in 'context-state: ASK`' 'context-state: LEGACY <경로>`' 'context-state: NEW`'; do
  printf '%s\n' "$SF_VERDICT" | grep -qF -- "$v" && ok "AC3: state-file.md 판결 표에 「${v}」" || no "AC3: state-file.md 판결 표에 「${v}」 이 없다"
done
grep -qF 'context-state: REJECT …' "$SK" && ok "AC3: SKILL 이 REJECT 에서 멈춘다" || no "AC3: SKILL 에 REJECT 판결이 없다"
grep -qF '그 밖의 판결이면 `references/state-file.md` 를 읽는다(`Read` 줄은 `## 흐름과 읽을 파일`) — 판결마다 할 일과' "$SK" && ok "AC3: SKILL 이 판결 표를 state-file.md 로 가리킨다" || no "AC3: SKILL 에 판결 표 가리킴이 없다"
# 진입 스크립트가 죽으면(마지막 줄이 판결이 아니다) 판결 표의 어느 행에도 들지 않는다 — 3.6 본문이 멈춤을 정한다.
S36="$(python3 -I -c '
import sys
t = open(sys.argv[1], encoding="utf-8").read()
i = t.find("### 3.6")
print(t[i:t.find("\n### ", i + 1)] if i >= 0 else "")' "$SK")"
printf '%s\n' "$S36" | grep -qF '마지막 줄이 `context-state:` 판결이 아니면 그 출력을 보이고 멈춘다' \
  && ok "AC3: 3.6 — 판결 줄이 아니면 출력을 보이고 멈춘다" || no "AC3: 3.6 에 판결 아닌 마지막 줄의 행이 없다"
# 끝난 인터뷰(짝 brief 가 있다)와 짝 brief · audit 의 링크는 진입 펜스에서 REJECT 다
D2="$iv/docs/superpowers/interview"; OUTSIDE="$T/outside"; mkdir -p "$OUTSIDE"; printf '원본\n' > "$OUTSIDE/keys"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n## R1\n' > "$D2/2026-10-15-f-interview.state.md"
printf -- '---\ntype: interview-brief\n---\n' > "$D2/2026-10-15-f-interview.md"
assert_eq "$(ent "$D2/2026-10-15-f-interview.state.md")" "context-state: REJECT $D2/2026-10-15-f-interview.state.md (끝난 컨텍스트 쌓기로 본다 — 상태 파일 머리에서 finished 를 yes 나 no 하나로 읽지 못했고 brief 가 있다. 끝나지 않은 일이면 머리의 finished 를 no 한 줄로 두고 다시 부른다)" "AC3: 끝난 컨텍스트 쌓기의 상태 파일은 REJECT"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n## R1\n' > "$D2/2026-10-15-l-interview.state.md"
ln -s "$OUTSIDE/keys" "$D2/2026-10-15-l-interview.audit.md"
case "$(ent "$D2/2026-10-15-l-interview.state.md")" in
  "context-state: REJECT $D2/2026-10-15-l-interview.state.md (2026-10-15-l-interview.audit.md: 링크를 거친다"*) ok "AC3: 짝 audit 가 링크면 REJECT" ;;
  *) no "AC3: 짝 audit 링크를 이어 가기가 받아들였다" ;;
esac
assert_eq "$(cat "$OUTSIDE/keys")" "원본" "AC3: 링크 너머 파일은 그대로"
rm -f "$D2/2026-10-15-l-interview.audit.md" "$D2/2026-10-15-l-interview.state.md" "$D2/2026-10-15-f-interview.state.md" "$D2/2026-10-15-f-interview.md"
# AC4 — 끝났는지는 머리의 finished 칸이 먼저 정한다(칸이 없는 파일은 바로 위 REJECT 단언이다). 상태 파일로 부를 때와 기록으로 부를 때 둘 다
REC="docs/superpowers/interview/2026-10-15-g-intent.md"; G="$D/2026-10-15-g-interview"
printf -- '---\ntype: intent-record\n---\n\n## 요청\n\nx\n' > "$iv/$REC"
gput() { printf -- '---\ntype: interview-state\nseed: 없음\nintent_record: %s\nfinished: %s\n---\n## R1\n' "$REC" "$1" > "$G.state.md"; }
ent_all() { ( cd "$iv" && python3 "$SD/scripts/interview_state.py" entry --arg "$1" --session sess-iv000001 2>&1 ); }
gput no; printf -- '---\ntype: interview-brief\n---\n' > "$G.md"
assert_eq "$(ent "$G.state.md")" "context-state: RESUME $G.state.md" "AC4: finished: no 면 결과 문서가 있어도 상태 파일로 이어 간다"
assert_eq "$(ent_all "$iv/$REC")" "candidate: $G.state.md
context-state: ASK" "AC4: finished: no 면 결과 문서가 있어도 기록으로 부를 때 후보로 나온다"
gput yes
for have in 있음 없음; do
  [ "$have" = 있음 ] || rm -f "$G.md"
  v="$(ent "$G.state.md")"
  case "$v" in "context-state: REJECT $G.state.md ("*"finished: yes"*) ok "AC4: finished: yes 면 REJECT 이고 그 칸을 댄다(결과 문서 ${have})" ;; *) nob "AC4: finished: yes 가 REJECT 가 아니거나 까닭이 칸이 아니다(결과 문서 ${have})" "$v" ;; esac
  assert_contains "$v" "커밋" "AC4: finished: yes 의 REJECT 가 커밋이 남았을 수 있다는 것을 말한다(결과 문서 ${have})"
  assert_not_contains "$(ent_all "$iv/$REC")" "candidate: " "AC4: finished: yes 면 후보로 나오지 않는다(결과 문서 ${have}, 양성 짝: 위 ASK)"
done
rm -f "$iv/$REC" "$G.state.md"
# 이어받기 — 판결 앞 줄: 결과 문서가 있으면 brief:, 상태 파일의 세션 번호가 지금과 다르면 session-changed:. 판결은 늘 마지막 줄이다
# 깨지면: 마무리 도중에 끊긴 일을 라운드로 돌리거나, 상태 파일의 번호가 앞 세션의 것으로 남아 압축 알림이 새 세션에 나오지 않는다
sput() { printf -- '---\ntype: context-state\n%sseed: 없음\nfinished: no\n---\n## R1\n' "$1" > "$G.state.md"; }
RES="context-state: RESUME $G.state.md"
sput $'session_id: sess-iv000001\n'; assert_eq "$(ent_all "$G.state.md")" "$RES" "이어받기: 번호가 같고 결과 문서가 없으면 판결 줄뿐이다"
while IFS='|' read -r field want name; do
  sput "$(printf '%b' "$field")"$'\n'
  assert_eq "$(ent_all "$G.state.md")" "session-changed: $want -> sess-iv000001
$RES" "이어받기: ${name}"
done <<'CASES'
session_id: sess-old00001|sess-old00001|번호가 다르면 옛 번호와 지금 번호를 낸다
title: x|없음|번호 칸이 없으면 없음
session_id:|없음|번호 칸이 비면 없음
session_id: <uuid>|읽지 못함|번호가 꼴이 아니면 그 글자를 내지 않는다
session_id: a b; rm -rf x|읽지 못함|번호 자리에 다른 글이 있으면 그 글자를 내지 않는다
CASES
printf -- '---\ntype: context-brief\n---\n' > "$G.md"; sput $'session_id: sess-old00001\n'
assert_eq "$(ent_all "$G.state.md")" "brief: $G.md
session-changed: sess-old00001 -> sess-iv000001
$RES" "이어받기: 결과 문서가 있으면 그 절대경로를 낸다"
for now in "" "짧다"; do
  o="$(cd "$iv" && python3 "$SD/scripts/interview_state.py" entry --arg "$G.state.md" --session "$now" 2>"$T/ent.err")"
  assert_eq "$o" "brief: $G.md
$RES" "이어받기: 지금 번호를 모르면(「${now}」) 바뀌었다고 하지 않는다"
  assert_contains "$(cat "$T/ent.err")" "견주지 못했다" "이어받기: 지금 번호를 모르면(「${now}」) 견주지 못했다고 알린다"
done
rm -f "$G.md" "$G.state.md"
printf -- '---\ntype: interview-seed\n---\n' > "$D/2026-10-15-s-interview.md"
printf -- '---\ntype: interview-seed-audit\n---\n' > "$D/2026-10-15-s-interview.audit.md"
v="$(ent "$D/2026-10-15-s-interview.md")"
assert_eq "$v" "context-state: REJECT $D/2026-10-15-s-interview.md (옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. 이미 시작한 일이면 그 상태 파일의 경로로 부른다)" "AC3: 옛 seed 로는 시작하지 않는다"
p="$(cd "$iv" && python3 "$SD/scripts/state_path.py" context-state --topic s-brief --date 2026-10-15)"
case "$p" in "$iv/docs/superpowers/intent/2026-10-15-s-brief-context.state.md") ok "AC3: 옛 폴더에 같은 날짜의 파일이 있어도 새 폴더 · 새 꼴 경로";; *) no "AC3: 경로 $p";; esac
grep -qF 'type: context-state' "$SF" && grep -qF 'seed: <' "$SF" && ok "AC3: state-file.md 가 첫 두 키를 정한다" || no "AC3: 첫 두 키 문면"
grep -qF 'state_path.py" context-state --topic' "$SF" && grep -qF '그 출력 경로에만' "$SF" \
  && ok "AC3: 상태 파일은 스크립트가 낸 경로에만 만든다(문면)" || no "AC3: 상태 파일 자리를 스크립트 출력으로 묶지 않았다"

# AC4 — 이어 감/새로 시작 질문 문면 · 새로 시작은 지우지 않는다
grep -qF '「이어 감」' "$SF" && grep -qF '「새로 시작」' "$SF" && grep -qF '기존 파일은 지우지 않는다' "$SF" \
  && ok "AC4: 질문 문면과 보존 문장" || no "AC4: 질문 문면"

# AC5 — 커밋은 B-3 확정 뒤 한 번(문면 순서) · Step A/A.5 · 「확정 목록 수정」 에 커밋 없음
python3 -I - "$FIN" "$FIN_R" "$FIN_C" <<'PY' && ok "AC5: 커밋 펜스 자리(문면 순서)" || no "AC5: 커밋 펜스 자리"
import sys
t = "\n".join(open(p, encoding="utf-8").read() for p in sys.argv[1:])   # 마무리 세 파일을 도는 차례대로 잇는다
a, a5, b3 = t.find("### Step A —"), t.find("### Step A.5"), t.find("#### B-3")
c = t.find("<!-- context-commit:begin -->")
gate = t.find("`check_brief.py gate` 재실행(통과 확인)", b3)
three = t.find("- **확정 목록 수정**", b3); four = t.find("- **brief만 종료**", b3)
nocommit = lambda s: "git commit" not in s and "context-commit" not in s and "context_commit.sh" not in s and "커밋 펜스" not in s
b1, b2 = t.find("#### B-1"), t.find("#### B-2")
# Step A 의 비밀값 문단은 B-3 의 펜스를 가리키기만 한다(그 자리에서 커밋하지 않는다) — 가리키는 문장만 뺀다.
# 옛 포인터는 한 번 있어야 한다. 「그대로 싣는다」 갈래의 문장은 있으면 빼고 볼 뿐 있기를 요구하지 않는다
# (skill 글의 새 문장을 무는 확인은 두지 않는다 — 설계 §7).
ptr = "가린 파일은 `finishing-close.md` B-3 의 커밋 펜스가 결과물과 같은 커밋에 넣는다."
asis = "결과물과 그 사본에 실려 `finishing-close.md` B-3 의 커밋 펜스로 git 이력에 남는다."
sa = t[a:b1]
ok = (0 <= a < a5 < b1 < b2 < b3 < gate < c) and sa.count(ptr) == 1
ok = ok and nocommit(sa.replace(ptr, "").replace(asis, ""))
ok = ok and nocommit(t[b2:b3]) and nocommit(t[three:four])
# B-1 은 묻기만 하고, 그 답을 처리하는 B-3 의 불릿이 커밋 펜스를 한 번 부른다(「확정하고 끝낸다」) — 펜스 자체는 B-3 에만 있다
one = t.find("- **superpowers 가 없을 때의 끝 질문**", b3); split1 = t.find("- **나눈 일 ① 확정하고 이어서 로드맵 잡기**", one)
ok = ok and nocommit(t[b1:b2]) and 0 <= one < split1
ok = ok and t[one:split1].count("context-commit") == 1 and "git commit" not in t[one:split1]
ok = ok and t.count('bash "$SD/scripts/context_commit.sh"') == 1 and t.find('bash "$SD/scripts/context_commit.sh"') > c
ok = ok and "context-commit" in t[four:one]
sys.exit(0 if ok else 1)
PY
SF_END="$(awk '/^### 끝낼 때/{f=1;next} /^### /{f=0} f' "$SF")"
assert_contains "$SF_END" '그 절의 「끝내기 커밋」 이 정한다' "AC5: state-file.md 「끝낼 때」 가 finishing-close.md 의 끝내기 커밋 문단을 가리킨다"
FIN_END="$(grep -F -- '**끝내기 커밋 — ' "$FIN_C")"
assert_contains "$FIN_END" 'B-1 끝 질문의 「확정하고 끝낸다」 는 확정 반영 · 게이트 재실행 통과 뒤' "AC5: 끝내기 커밋 문단이 B-1 「확정하고 끝낸다」 의 커밋 때를 말한다"
assert_contains "$FIN_END" 'B-1 의 「brief만 종료」 는 (나눈 일이면 위험 번호 검사 통과 뒤) 종료 안내 직전' "AC5: 끝내기 커밋 문단이 B-1 「brief만 종료」 의 커밋 때를 말한다"
case "${SF_END}${FIN_END}" in *'(①/② 의 확정 반영'*) no "AC5: 「끝낼 때」 나 끝내기 커밋 문단에 ①/② 만 적는 옛 구절이 남았다";; *) ok "AC5: 「끝낼 때」 와 끝내기 커밋 문단에 ①/② 만 적는 옛 구절이 없다(양성 짝: 위 세 단언)";; esac

cf="$(fence "$FIN_C" context-commit)"
[ -n "$cf" ] && ok "AC5: 커밋 펜스(context-commit)가 있다" || no "AC5: 커밋 펜스가 없다"
mk() {   # mk <이름> → origin 을 가진 클론, docs 에 세 파일
  local o="$T/$1-origin.git" c="$T/$1"
  git init -q --bare -b main "$o"; git clone -q "$o" "$c" 2>/dev/null
  git -C "$c" config user.email t@t.t; git -C "$c" config user.name t
  git -C "$c" commit -q --allow-empty -m init; git -C "$c" push -q origin main 2>/dev/null
  git -C "$c" remote set-head origin main >/dev/null 2>&1
  mkdir -p "$c/docs/superpowers/interview"
  for s in .md .audit.md; do printf 'x\n' > "$c/docs/superpowers/interview/2026-10-15-t-interview$s"; done
  printf -- '---\ntype: interview-state\n---\nx\n' > "$c/docs/superpowers/interview/2026-10-15-t-interview.state.md"
  printf '%s' "$c"
}
PH='<Step A.5 의 PAYLOAD 절대경로>'
grep -qF "BRIEF=\"$PH\"" <<<"$cf" && ok "AC5: 커밋 펜스가 BRIEF 를 자기 안에서 대입한다(자리표)" || no "AC5: 커밋 펜스에 BRIEF 자리표 줄이 없다"
runc() {   # runc <클론> → 자리표를 그 클론의 brief 절대경로로 바꿔 돈 출력
  local brief="$1/docs/superpowers/interview/2026-10-15-t-interview.md"
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${cf//"$PH"/$brief}" 2>&1 )
}
c2="$(mk on-feature)"; git -C "$c2" switch -q -c feature/x
printf 'y\n' > "$c2/other.txt"; git -C "$c2" add other.txt
o="$(runc "$c2")"
assert_eq "$(git -C "$c2" show --name-only --pretty=format: HEAD | sed '/^$/d' | sort | tr '\n' ' ')" \
  "docs/superpowers/interview/2026-10-15-t-interview.audit.md docs/superpowers/interview/2026-10-15-t-interview.md docs/superpowers/interview/2026-10-15-t-interview.state.md " \
  "AC5: 기능 브랜치 — 세 경로만 한 커밋으로"
assert_eq "$(git -C "$c2" log -1 --pretty=%s)" "docs(context): 2026-10-15-t-interview brief · audit · 상태 기록" "R-h: 끝내기 커밋 메시지 꼴"
printf '%s\n' "$o" | grep -qF 'brief · audit · 상태 파일을 커밋했다' && ok "AC5: 커밋한 사실을 보인다" || no "AC5: 커밋 출력: $o"
# 이미 커밋된 세 파일로 다시 돌면 실패가 아니다(qg 8차) — 손으로 커밋한 뒤 「이어서」 를 다시 고른 길. 다음 단계를 부르는 「커밋했다」 줄을 낸다
c2_head="$(git -C "$c2" rev-parse HEAD)"
o="$(runc "$c2")"
assert_eq "$(git -C "$c2" rev-parse HEAD)" "$c2_head" "qg 8차: 이미 커밋된 세 파일이면 새 커밋을 만들지 않는다"
assert_contains "$o" "[spec-distill] brief · audit · 상태 파일을 커밋했다 — 새로 커밋할 변경이 없다(이미 커밋돼 있다)" "qg 8차: 이미 커밋된 세 파일이면 「커밋했다」 줄로 끝난다"
assert_not_contains "$o" "커밋이 실패했다" "qg 8차: 그때 「커밋이 실패했다」 를 내지 않는다(양성 짝: 위 단언)"
# 짝 ① — 정말 실패한 커밋(훅 거절)은 그대로 실패다
printf 'z\n' >> "$c2/docs/superpowers/interview/2026-10-15-t-interview.md"
printf '#!/bin/sh\nexit 1\n' > "$c2/.git/hooks/pre-commit"; chmod +x "$c2/.git/hooks/pre-commit"
o="$(runc "$c2")"
assert_contains "$o" "커밋이 실패했다" "qg 8차 짝: 변경이 있는데 훅이 거절하면 「커밋이 실패했다」 다"
assert_not_contains "$o" "상태 파일을 커밋했다" "qg 8차 짝: 그때 「커밋했다」 줄이 없다"
# 짝 ② — 깨끗해도 기본 브랜치 위면 거절한다(다음 단계가 설계문서를 main 에 커밋하는 길)
c2m="$(mk clean-main)"; python3 "$SD/scripts/interview_state.py" finish --state "$c2m/docs/superpowers/interview/2026-10-15-t-interview.state.md"; git -C "$c2m" add docs; git -C "$c2m" commit -q -m manual
o="$(runc "$c2m")"
assert_contains "$o" "커밋하지 않았다 — 지금 기본 브랜치(main)에 있다" "qg 8차 짝: 이미 커밋돼 있어도 기본 브랜치 위면 거절한다"
assert_not_contains "$o" "상태 파일을 커밋했다" "qg 8차 짝: 그때 「커밋했다」 줄이 없다"
# 짝 ③ — 무시 목록에 든 파일은 「이미 커밋돼 있다」 가 아니다
c2i="$(mk ignored-state)"; git -C "$c2i" switch -q -c feature/i; printf '*.state.md\n' > "$c2i/.gitignore"
o="$(runc "$c2i")"
assert_contains "$o" "커밋이 실패했다" "qg 8차 짝: 무시된 상태 파일을 깨끗하다고 읽지 않는다"
# 나머지 둘이 이미 커밋돼 있어 stage 에 바뀐 것이 없어도, 커밋된 적 없는 무시된 상태 파일이 남아 있으면 실패다
git -C "$c2i" reset -q; git -C "$c2i" add -- "docs/superpowers/interview/2026-10-15-t-interview.md" "docs/superpowers/interview/2026-10-15-t-interview.audit.md"; git -C "$c2i" commit -q -m manual
o="$(runc "$c2i")"
assert_contains "$o" "커밋이 실패했다" "qg 8차 짝: 무시된 상태 파일만 남았으면 「이미 커밋돼 있다」 가 아니라 실패다"
assert_not_contains "$o" "상태 파일을 커밋했다" "qg 8차 짝: 그때 「커밋했다」 줄이 없다(무시된 파일)"
# 폴더 이름에 `<` 가 든 경로는 채우지 않은 자리표가 아니다(qg 8차 — 판정 펜스 C14 의 짝)
c2l="$(mk 'lt<dir')"; git -C "$c2l" switch -q -c feature/lt
o="$(runc "$c2l")"
assert_contains "$o" "brief · audit · 상태 파일을 커밋했다 — " "qg 8차: 경로에 < 가 있어도 커밋한다"
git -C "$c2" diff --cached --name-only | grep -qx other.txt && ok "Review Focus: staged_other_stays_staged" || no "staged 다른 파일이 사라졌다"
c3="$(mk no-head)"; git -C "$c3" switch -q -c feature/y; git -C "$c3" remote set-head origin -d >/dev/null 2>&1
o="$(cd "$c3" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$cf" 2>&1)"
printf '%s\n' "$o" | grep -qF '커밋 입력 부재' && ok "AC5: BRIEF 가 비면 커밋하지 않고 사유를 보인다" || no "AC5: BRIEF 부재 출력: $o"

# 보안 보충 — 링크인 상태 파일은 커밋하지 않고 링크 너머를 건드리지 않는다
c4="$(mk link-state)"; git -C "$c4" switch -q -c feature/z
printf 'outside\n' > "$T/outside.txt"
rm -f "$c4/docs/superpowers/interview/2026-10-15-t-interview.state.md"
ln -s "$T/outside.txt" "$c4/docs/superpowers/interview/2026-10-15-t-interview.state.md"
o="$(runc "$c4")"
assert_eq "$(git -C "$c4" rev-list --count HEAD)" "1" "보안: 상태 파일이 링크면 커밋하지 않는다"
assert_eq "$(git -C "$c4" diff --cached --name-only)" "" "보안: 링크면 아무것도 stage 하지 않는다"
assert_eq "$(cat "$T/outside.txt")" "outside" "보안: 링크 너머 파일은 그대로다"
printf '%s\n' "$o" | grep -qF '링크' && printf '%s\n' "$o" | grep -qF '2026-10-15-t-interview.audit.md' \
  && ok "보안: 거부 사유와 세 경로를 보인다" || no "보안: 링크 거부 출력: $o"
grep -qF 'path-inside --root "$top" "$BRIEF" "$AUDIT_F" "$STATE_F"' "$SD/scripts/context_commit.sh" && ok "보안: 커밋 스크립트가 세 경로를 path-inside 로 잰다" || no "보안: path-inside 관문이 없다"
# 양성 대조 — cwd 를 링크로 들어왔어도(논리 경로 BRIEF) 커밋한다. 이 칸의 경로는 pwd -P 로 풀지 않는다.
c5="$(mk via-link)"; git -C "$c5" switch -q -c feature/l
ln -s "$c5" "$T/lk-c5"
o="$(runc "$T/lk-c5")"
assert_eq "$(git -C "$c5" rev-list --count HEAD)" "2" "보안 양성 대조: 링크 cwd 로 들어와도 세 파일을 커밋한다 ($o)"
# 인터뷰 폴더가 다른 git 저장소로 가는 링크 — 어느 쪽에도 커밋하지 않는다
c6="$(mk host)"; git -C "$c6" switch -q -c feature/h
c7="$(mk sibling)"; git -C "$c7" switch -q -c feature/s
rm -rf "$c6/docs/superpowers/interview"; ln -s "$c7/docs/superpowers/interview" "$c6/docs/superpowers/interview"
o="$(runc "$c6")"
assert_eq "$(git -C "$c6" rev-list --count HEAD) $(git -C "$c7" rev-list --count HEAD)" "1 1" "보안: 인터뷰 폴더가 다른 저장소로 가는 링크면 어느 쪽에도 커밋하지 않는다"
assert_eq "$(git -C "$c6" diff --cached --name-only)$(git -C "$c7" diff --cached --name-only)" "" "보안: 그때 어느 쪽에도 stage 하지 않는다"
printf '%s\n' "$o" | grep -qF '커밋하지 않았다' && ok "보안: 그 사유를 보인다" || no "보안: 다른 저장소 링크 출력: $o"
# detached HEAD — 브랜치 위가 아니면 커밋하지 않는다
c8="$(mk detached)"; git -C "$c8" switch -q --detach
o="$(runc "$c8")"
assert_eq "$(git -C "$c8" rev-list --count HEAD)" "1" "AC5: detached HEAD 면 커밋하지 않는다"
printf '%s\n' "$o" | grep -qF 'detached HEAD' && ok "AC5: detached HEAD 사유를 보인다" || no "AC5: detached 출력: $o"
# 원자료를 찾은 인터뷰 — framing 기록 파일 · seed 파일에 커밋되지 않은 변경(커밋된 적 없는 파일 포함)이 있으면 결과물과 같은 커밋에 든다
RAW_NOTE='framing 기록 쪽의 커밋되지 않은 변경을 같은 커밋에 넣는다'
IVR="docs/superpowers/interview"
mkraw() {   # mkraw <이름> <committed|fresh> → 상태 파일 seed: 가 seed 를 가리키는 기능 브랜치 클론(seed 옆에 framing 기록)
  local c; c="$(mk "$1")"; git -C "$c" switch -q -c feature/raw
  printf -- '---\ntype: interview-state\nseed: %s/2026-10-15-s-interview.md\n---\n## R1\n' "$IVR" > "$c/$IVR/2026-10-15-t-interview.state.md"
  printf -- '---\ntype: interview-seed\n---\n줄인 요청 한 줄\n' > "$c/$IVR/2026-10-15-s-interview.md"
  printf -- '---\ntype: interview-seed-audit\n---\n## 1. 원문\n\n원문 한 줄 가릴 값\n' > "$c/$IVR/2026-10-15-s-interview.audit.md"
  if [ "$2" = committed ]; then
    git -C "$c" add -- "$IVR/2026-10-15-s-interview.md" "$IVR/2026-10-15-s-interview.audit.md"
    git -C "$c" commit -q -m framing
  fi
  printf '%s' "$c"
}
head_files() { git -C "$1" show --name-only --pretty=format: HEAD | sed '/^$/d' | sort | tr '\n' ' '; }
THREE="$IVR/2026-10-15-t-interview.audit.md $IVR/2026-10-15-t-interview.md $IVR/2026-10-15-t-interview.state.md "
# ① 커밋돼 있던 기록 파일만 고쳤다(가림) → 그 변경이 brief 와 같은 커밋에 든다
r1="$(mkraw raw-dirty committed)"
printf -- '---\ntype: interview-seed-audit\n---\n## 1. 원문\n\n원문 한 줄 <REDACTED>\n' > "$r1/$IVR/2026-10-15-s-interview.audit.md"
o="$(runc "$r1")"
assert_eq "$(head_files "$r1")" "$IVR/2026-10-15-s-interview.audit.md $THREE" "B9 ①: 고친 framing 기록 파일이 brief 와 같은 커밋에 든다"
assert_eq "$(git -C "$r1" status --porcelain -- "$IVR")" "" "B9 ①: 커밋 뒤 인터뷰 폴더에 남은 변경이 없다"
grep -qxF "[spec-distill] ${RAW_NOTE}: $r1/$IVR/2026-10-15-s-interview.audit.md" <<<"$o" && ok "B9 ①: 같은 커밋에 넣은 기록 파일을 한 줄로 알린다(끝 공백 없음)" || nob "B9 ①: 알림 줄" "$o"
# ② 기록 파일에 변경이 없다 → 커밋의 파일은 전과 같은 셋이고 알림 줄이 없다
r2="$(mkraw raw-clean committed)"
o="$(runc "$r2")"
assert_eq "$(head_files "$r2")" "$THREE" "B9 ②: 변경 없는 framing 기록 · seed 는 커밋에 들지 않는다"
assert_not_contains "$o" "$RAW_NOTE" "B9 ②: 그때 알림 줄이 없다"
printf '%s\n' "$o" | grep -qF 'brief · audit · 상태 파일을 커밋했다' && ok "B9 ②: 세 파일 커밋 줄은 그대로다" || no "B9 ②: 커밋 출력: $o"
# ③ 커밋된 적 없는 기록 파일 · seed → 둘 다 결과물과 같은 커밋에 들고 알림 줄이 두 파일을 적는다
r3="$(mkraw raw-fresh fresh)"
o="$(runc "$r3")"
assert_eq "$(head_files "$r3")" "$IVR/2026-10-15-s-interview.audit.md $IVR/2026-10-15-s-interview.md $THREE" "B9 ③: 커밋된 적 없는 framing 기록 · seed 가 brief 와 같은 커밋에 든다"
grep -qxF "[spec-distill] ${RAW_NOTE}: $r3/$IVR/2026-10-15-s-interview.audit.md · $r3/$IVR/2026-10-15-s-interview.md" <<<"$o" && ok "B9 ③: 알림 줄이 두 파일을 적는다" || nob "B9 ③: 알림 줄" "$o"
# ④ seed · 기록이 정해진 인터뷰 폴더 밖(커밋된 적 없음) → 어느 것도 커밋하지 않고 사유와 경로를 보인다(git add 경로는 해결자가 판정한다)
r4="$(mkraw raw-elsewhere fresh)"; mkdir -p "$r4/docs/elsewhere"
mv -- "$r4/$IVR/2026-10-15-s-interview.md" "$r4/$IVR/2026-10-15-s-interview.audit.md" "$r4/docs/elsewhere/"
printf -- '---\ntype: interview-state\nseed: docs/elsewhere/2026-10-15-s-interview.md\n---\n## R1\n' > "$r4/$IVR/2026-10-15-t-interview.state.md"
o="$(runc "$r4")"
assert_eq "$(git -C "$r4" rev-list --count HEAD)" "1" "B9 ④: 인터뷰 폴더 밖의 framing 기록 · seed 면 커밋하지 않는다"
assert_eq "$(git -C "$r4" diff --cached --name-only)" "" "B9 ④: 그때 아무것도 stage 하지 않는다"
assert_contains "$o" "커밋하지 않았다 — framing 기록 파일이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다" "B9 ④: 그 사유를 보인다"
assert_contains "$o" "$r4/docs/elsewhere/2026-10-15-s-interview.audit.md" "B9 ④: 사유 줄에 기록 파일 경로가 있다"
# ⑤ 같은 폴더 밖에서 기록은 깨끗하고 seed 만 고쳤다 → seed 쪽 판정이 커밋을 막는다
r5="$(mkraw raw-elsewhere-seed fresh)"; mkdir -p "$r5/docs/elsewhere"
mv -- "$r5/$IVR/2026-10-15-s-interview.md" "$r5/$IVR/2026-10-15-s-interview.audit.md" "$r5/docs/elsewhere/"
git -C "$r5" add -- docs/elsewhere; git -C "$r5" commit -q -m framing-elsewhere
printf -- '---\ntype: interview-state\nseed: docs/elsewhere/2026-10-15-s-interview.md\n---\n## R1\n' > "$r5/$IVR/2026-10-15-t-interview.state.md"
printf -- '---\ntype: interview-seed\n---\n<REDACTED>\n' > "$r5/docs/elsewhere/2026-10-15-s-interview.md"
o="$(runc "$r5")"
assert_eq "$(git -C "$r5" rev-list --count HEAD)" "2" "B9 ⑤: 인터뷰 폴더 밖의 seed 만 고쳤어도 커밋하지 않는다"
assert_contains "$o" "커밋하지 않았다 — seed 파일이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다" "B9 ⑤: seed 쪽 사유를 보인다"
# ⑥ 기본 브랜치 위에서 기록 · seed 가 커밋된 적 없다 → 커밋하지 않고, 넣는다는 알림 없이 「브랜치에서 커밋하라」 목록에 두 파일이 든다
r6="$(mkraw raw-main fresh)"; git -C "$r6" switch -q main
o="$(runc "$r6")"
assert_eq "$(git -C "$r6" rev-list --count HEAD)" "1" "B9 ⑥: 기본 브랜치면 커밋하지 않는다"
assert_not_contains "$o" "$RAW_NOTE" "B9 ⑥: 거절 전에 넣는다고 알리지 않는다"
grep -qxF "[spec-distill] 커밋하지 않았다 — 지금 기본 브랜치(main)에 있다. 브랜치에서 커밋하라: $r6/$IVR/2026-10-15-t-interview.md · $r6/$IVR/2026-10-15-t-interview.audit.md · $r6/$IVR/2026-10-15-t-interview.state.md · $r6/$IVR/2026-10-15-s-interview.audit.md · $r6/$IVR/2026-10-15-s-interview.md" <<<"$o" \
  && ok "B9 ⑥: 거절 줄의 목록에 framing 기록 · seed 가 든다" || nob "B9 ⑥: 거절 줄" "$o"
# ⑦ 기본 브랜치 위에서 기록만 고쳤다 → 거절 줄의 목록 끝은 기록 파일이다(seed 없음 · 남는 「 · 」 없음)
r7="$(mkraw raw-main-rec fresh)"; git -C "$r7" switch -q main
git -C "$r7" add -- "$IVR/2026-10-15-s-interview.md" "$IVR/2026-10-15-s-interview.audit.md"; git -C "$r7" commit -q -m framing
printf -- '---\ntype: interview-seed-audit\n---\n## 1. 원문\n\n원문 한 줄 <REDACTED>\n' > "$r7/$IVR/2026-10-15-s-interview.audit.md"
o="$(runc "$r7")"
grep -qxF "[spec-distill] 커밋하지 않았다 — 지금 기본 브랜치(main)에 있다. 브랜치에서 커밋하라: $r7/$IVR/2026-10-15-t-interview.md · $r7/$IVR/2026-10-15-t-interview.audit.md · $r7/$IVR/2026-10-15-t-interview.state.md · $r7/$IVR/2026-10-15-s-interview.audit.md" <<<"$o" \
  && ok "B9 ⑦: 바뀐 기록 파일만 거절 줄 목록 끝에 든다" || nob "B9 ⑦: 거절 줄" "$o"
grep -qF '갈래는 「확정하고 끝낸다」' "$FIN_R" && grep -qF '「확정하고 끝낸다」 는 PR 을 열지 않는다.' "$FIN_C" && ok "B-1: superpowers 가 없는 끝 질문의 「확정하고 끝낸다」 가 커밋한다고 말한다" || no "B-1: 끝 질문의 커밋 설명이 없다"
cat "$FIN" "$FIN_R" "$FIN_C" | grep -qF '브랜치에서 직접 커밋하라' && no "B-1: 옛 미커밋 안내가 남았다" || ok "B-1: 옛 미커밋 안내가 없다(양성 짝: 위 단언)"
# 이어 갈 때의 「풀린 입력」 — 상태 파일 전문이 아니라 그 안의 블록
python3 -I - "$SK" <<'PY' && ok "fix1: SKILL 3 · 3.5 가 context-state 도 건너뛴다" || no "fix1: SKILL 3 · 3.5 가 context-state 를 모른다"
import sys
t = open(sys.argv[1], encoding="utf-8").read()
s3 = t[t.index("### 3. trivia"):t.index("### 3.5")]
s35 = t[t.index("### 3.5"):t.index("### 3.6")]
sys.exit(0 if "type: context-state" in s3 and "type: context-state" in s35 else 1)
PY
grep -qF '본문 맨 앞에는 `## 풀린 입력` 블록을 두고' "$SF" && grep -qF 'NEW 면 받은 요청' "$SF" \
  && ok "fix1: 만들 때 「풀린 입력」을 블록에 남긴다(문면)" || no "fix1: 풀린 입력 블록 문면 없음"
python3 -I - "$SF" <<'PY' && ok "fix2: 풀린 입력 블록은 비밀값을 가림표로 바꾼 글이고 치환 뒤에만 고치지 않는다(블록 지시 문장 안)" || no "fix2: 풀린 입력 블록 지시에 비밀값 치환이 없다 — 비밀이 그대로 커밋된다"
import sys
t = " ".join(open(sys.argv[1], encoding="utf-8").read().split())
i = t.find("본문 맨 앞에는 `## 풀린 입력` 블록을 두고")
s = t[i:t.find("- 판결이", i)] if i >= 0 else ""
want = ("본문 맨 앞에는 `## 풀린 입력` 블록을 두고 「풀린 입력」(진입 단계 2 의 결과 — 기록으로 시작했으면 Read 한 기록 전문, "
        "NEW 면 받은 요청 그대로)에 비밀값을 가림표로 바꾸는 치환을 적용한 뒤 그대로 적는다 — token · key · credential 꼴은 "
        "SKILL 의 치환 토큰(`<REDACTED>` · `<REDACTED:라벨>` 등)으로, 전체 경로는 SKILL 의 「경로 적기」 대로 바꾼다. "
        "framing 없이 시작한 컨텍스트 쌓기와")   # 다음 문장의 첫머리까지 — 사이에 예외를 끼우면 실패한다
sys.exit(0 if s.startswith(want) and "치환 뒤에는 이 블록을 고치지 않는다" in s else 1)
PY
grep -qF "ARG_PATH='<후보 경로>'" "$SF" && grep -qF '판결이 RESUME 일 때만' "$SF" \
  && ok "fix2: 이어 감을 고르면 그 후보로 진입 펜스를 다시 돌려 RESUME 일 때만 간다(문면)" || no "fix2: ASK 이어 감의 재판정 문면 없음"
grep -qF '상태 파일 전문이 아니다' "$SF" && grep -qF '`S1` 없음' "$SF" && grep -qF '사용자에게 한 번 알린다' "$SF" \
  && ok "fix1: 이어 갈 때 「풀린 입력」은 블록 · 없으면 알린다(문면)" || no "fix1: 이어 갈 때 풀린 입력 문면 없음"

# AC12 — 옛 state.local.md 이월(펜스 + 스크립트)
mkdir -p "$iv/.claude/spec-distill/sess-iv000001"
printf -- '---\nsession_id: x\n---\n## R1\n' > "$iv/.claude/spec-distill/sess-iv000001/state.local.md"
assert_eq "$(ent "")" "context-state: LEGACY $iv/.claude/spec-distill/sess-iv000001/state.local.md" "AC12: 옛 진행 기록이 있으면 LEGACY"
o="$(cd "$iv" && CLAUDE_CODE_SESSION_ID=sess-iv000001 python3 "$SD/scripts/interview_state.py" migrate-legacy --session sess-iv000001 --topic old --date 2026-10-15)"
printf '%s\n' "$o" | grep -qF "옛 위치의 진행 기록을 docs 로 옮겼다 — $iv/docs/superpowers/intent/2026-10-15-old-context.state.md" \
  && ok "AC12: 옮기고 그 사실을 보인다" || no "AC12: $o"
grep -qF 'interview_state.py" migrate-legacy' "$SF" && ok "AC12: state-file.md 가 LEGACY 에서 이월을 부른다" || no "AC12: 이월 호출 문면 없음"

# §1-6 · §2-5 — reviewing-brief 의 degrade 원장은 그 인터뷰의 상태 파일, 두 번째 채널은 원장 자리 안. 세션 폴더를 만들지 않는다.
grep -qF '$ROOT/$harness_sid' "$RB" && no "§2-5: reviewing-brief 에 세션 폴더 경로(\$ROOT/\$harness_sid)가 남았다" || ok "§2-5: reviewing-brief 에 세션 폴더 경로 없음"
python3 -I - "$RB" "$T/rbh" >/dev/null <<'PY'
import os, re, sys
t = open(sys.argv[1], encoding="utf-8").read()
os.makedirs(sys.argv[2], exist_ok=True)
n = 0
for b in re.findall(r"```bash\n(.*?)\n```", t, re.S):
    lines = b.split("\n")
    if not any(l.startswith("DEGRADE_FALLBACK_FILE=") for l in lines):
        continue
    end = next(i for i, l in enumerate(lines) if l.startswith('python3 "$PR/scripts/nofollow_write.py" append --out "${DEGRADE_FALLBACK_FILE'))
    with open(os.path.join(sys.argv[2], "h{0}.sh".format(n)), "w", encoding="utf-8") as f:
        f.write("\n".join(lines[:end + 1]) + "\n")
    n += 1
print(n)
PY
n_heads="$(ls "$T/rbh" 2>/dev/null | wc -l | tr -d ' ')"
n_state="$(grep -c '^STATE="${PAYLOAD:+${PAYLOAD%.md}.state.md}"' "$RB")"
[ "$n_heads" -ge 1 ] && [ "$n_heads" = "$n_state" ] && ok "§1-6: 머리 ${n_heads}개가 모두 STATE 를 상태 파일로 도출한다" || no "§1-6: 머리 ${n_heads}개 · 상태 파일 STATE ${n_state}줄"
grep -qF 'brief_review_state.py" degrade-append "$STATE"' "$RB" && ok "§1-6 양의 짝: degrade 기록이 \$STATE 로 간다" || no "§1-6: degrade-append 호출이 없다"
rbr="$T/rb"; mkdir -p "$rbr/docs/superpowers/interview" && git -C "$rbr" init -q
RBD="$rbr/docs/superpowers/interview"
printf -- '---\ntype: interview-brief\n---\n' > "$RBD/2026-10-15-t-interview.md"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$RBD/2026-10-15-t-interview.state.md"
runh() {   # runh <repo> <머리 파일> → __STATE · __DIR · __FB 줄
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-rb000001 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-rb000001 TMPDIR="$T/tmpd" \
      bash -c "PAYLOAD='docs/superpowers/interview/2026-10-15-t-interview.md'; AUDIT='docs/superpowers/interview/2026-10-15-t-interview.audit.md'
$(cat "$2")
echo \"__STATE=\$STATE\"; echo \"__DIR=\$STATE_DIR\"; echo \"__FB=\$DEGRADE_FALLBACK_FILE\"" 2>/dev/null )
}
mkdir -p "$T/tmpd"
RBKEY="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$rbr/.claude/spec-distill" --doc "$RBD/2026-10-15-t-interview.md")"
# 원장 열기 전 — 머리는 원장 자리를 만들지 않고 두 번째 채널을 임시 폴더로 보낸다
for h in "$T"/rbh/h*.sh; do
  [ -f "$h" ] || continue
  o="$(runh "$rbr" "$h")"
  st="$(printf '%s\n' "$o" | sed -n 's/^__STATE=//p')"; dir="$(printf '%s\n' "$o" | sed -n 's/^__DIR=//p')"; fb="$(printf '%s\n' "$o" | sed -n 's/^__FB=//p')"
  assert_eq "$st" "$RBD/2026-10-15-t-interview.state.md" "§1-6: $(basename "$h") — STATE 는 그 인터뷰의 상태 파일"
  assert_eq "$dir" "$RBKEY" "§1-6: $(basename "$h") — 원장 자리는 .docreview 아래 그 문서의 자리"
  assert_eq "$fb" "$T/tmpd/brief-degrade-fallback.sess-rb000001.txt" "§1-6: $(basename "$h") — 원장 열기 전이면 두 번째 채널은 임시 폴더"
  [ -e "$RBKEY" ] && no "A1: $(basename "$h") — 원장 열기 전에 원장 자리를 만들었다" || ok "A1: $(basename "$h") — 원장 열기 전에 원장 자리를 만들지 않는다"
  [ -e "$rbr/.claude/spec-distill/sess-rb000001" ] && no "§2-5: $(basename "$h") — 세션 폴더를 만들었다" || ok "§2-5: $(basename "$h") — 세션 폴더를 만들지 않는다"
done
# 원장 열기 전의 record(BRIEF_REVIEW skip 꼴) — 원장 자리를 만들지 않는다
python3 -I - "$RB" "$T/rec.sh" >/dev/null <<'PY'
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
b = next(x for x in re.findall(r"```bash\n(.*?)\n```", t, re.S) if 'degrade-append "$STATE" --component "<a>"' in x)
b = b.replace("<a>", "pipeline").replace("<b>", "all").replace("<c>", "skipped").replace("<r>", "rec-probe-1")
open(sys.argv[2], "w", encoding="utf-8").write(b + "\n")
PY
runh "$rbr" "$T/rec.sh" >/dev/null
[ -e "$RBKEY" ] && no "A1: 원장 열기 전 record 가 원장 자리를 만들었다" || ok "A1: 원장 열기 전 record 는 원장 자리를 만들지 않는다"
grep -qF 'rec-probe-1' "$RBD/2026-10-15-t-interview.state.md" "$T/tmpd/brief-degrade-fallback.sess-rb000001.txt" 2>/dev/null \
  && ok "A1: 그 record 는 상태 파일이나 임시 두 번째 채널에 닿는다" || no "A1: 원장 열기 전 record 가 사라졌다"
# 원장 열기 뒤 — 두 번째 채널은 원장 자리 안
o="$(cd "$rbr" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-rb000001 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-rb000001 \
      bash -c "PAYLOAD='docs/superpowers/interview/2026-10-15-t-interview.md'
$(fence "$RB" ledger-open)" 2>&1 | tail -n 1)"
assert_eq "$o" "ledger-open: HELD" "A1: 원장 열기가 표지를 잡는다(전제)"
for h in "$T"/rbh/h*.sh; do
  [ -f "$h" ] || continue
  fb="$(runh "$rbr" "$h" | sed -n 's/^__FB=//p')"
  assert_eq "$fb" "$RBKEY/brief-degrade-fallback.txt" "§1-6: $(basename "$h") — 원장 열기 뒤 두 번째 채널은 원장 자리 안"
done
# 링크인 .docreview(링크 너머에 그 문서의 자리까지 있다) — 두 번째 채널은 임시 폴더로, 링크 너머는 비어 있다
lrb="$T/lrb"; mkdir -p "$lrb/docs/superpowers/interview" "$lrb/.claude/spec-distill" "$T/outdir" && git -C "$lrb" init -q
cp "$RBD"/2026-10-15-t-interview.md "$RBD"/2026-10-15-t-interview.state.md "$lrb/docs/superpowers/interview/"
ln -s "$T/outdir" "$lrb/.claude/spec-distill/.docreview"
LKEY="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$lrb/.claude/spec-distill" --doc "$lrb/docs/superpowers/interview/2026-10-15-t-interview.md")"
mkdir -p "$LKEY"
o="$(runh "$lrb" "$T/rbh/h0.sh")"
fb="$(printf '%s\n' "$o" | sed -n 's/^__FB=//p')"
assert_eq "$fb" "$T/tmpd/brief-degrade-fallback.sess-rb000001.txt" "보안: 원장 자리가 링크면 두 번째 채널은 임시 폴더"
assert_eq "$(ls -A "$LKEY")" "" "보안: 링크 너머 그 문서의 자리에 아무것도 만들지 않는다"
[ -e "$lrb/.claude/spec-distill/sess-rb000001" ] && no "§2-5: 링크 칸 — 세션 폴더를 만들었다" || ok "§2-5: 링크 칸 — 세션 폴더를 만들지 않는다"

# 보안 — payload 짝 audit · 상태 파일이 링크(끊긴 것 포함)면 머리가 쓰기 전에 멈춘다(degrade 원장 init · append 가 링크를 따라가지 않는다)
RB_IN="$(python3 -I -c '
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
print(next(x for x in re.findall(r"```bash\n(.*?)\n```", t, re.S) if "init_rc=0; python3" in x))' "$RB")"
srb="$T/srb"; SRD="$srb/docs/superpowers/interview"; mkdir -p "$SRD" "$T/svict" && git -C "$srb" init -q
printf -- '---\ntype: interview-brief\n---\n' > "$SRD/2026-10-15-t-interview.md"
runin() {   # runin → `## 입력` 머리를 돈 출력(rc 는 호출의 rc)
  ( cd "$srb" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-rb000001 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-rb000001 TMPDIR="$T/tmpd" \
      bash -c "PAYLOAD='$SRD/2026-10-15-t-interview.md'; AUDIT='$SRD/2026-10-15-t-interview.audit.md'
$RB_IN
echo __HEAD_DONE" 2>&1 )
}
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$SRD/2026-10-15-t-interview.state.md"
o="$(runin)"; rc=$?
{ [ "$rc" -eq 0 ] && grep -q '^brief_review_degradations:' "$SRD/2026-10-15-t-interview.state.md"; } \
  && ok "보안 양성 대조: 보통 파일이면 머리가 degrade 원장을 연다" || nob "보안 양성 대조: 보통 파일인데 머리가 멈췄다(rc $rc)" "$o"
rm -f "$SRD/2026-10-15-t-interview.state.md"
printf 'victim\n' > "$T/svict/keys"
ln -s "$T/svict/keys" "$SRD/2026-10-15-t-interview.state.md"
o="$(runin)"; rc=$?
assert_eq "$(cat "$T/svict/keys")" "victim" "보안: 상태 파일이 링크면 머리가 링크 너머를 쓰지 않는다"
{ [ "$rc" -ne 0 ] && printf '%s\n' "$o" | grep -qF '그 경로들에 쓰지 않고 멈춘다' && ! printf '%s\n' "$o" | grep -qF '__HEAD_DONE'; } \
  && ok "보안: 상태 파일 링크 — 머리가 사유를 보이고 멈춘다" || nob "보안: 상태 파일 링크인데 머리가 멈추지 않았다(rc $rc)" "$o"
rm -f "$SRD/2026-10-15-t-interview.state.md"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$SRD/2026-10-15-t-interview.state.md"
ln -s "$T/svict/not-yet.md" "$SRD/2026-10-15-t-interview.audit.md"
o="$(runin)"; rc=$?
{ [ "$rc" -ne 0 ] && printf '%s\n' "$o" | grep -qF '그 경로들에 쓰지 않고 멈춘다'; } \
  && ok "보안: audit 가 끊긴 링크여도 머리가 멈춘다" || nob "보안: audit 끊긴 링크인데 머리가 멈추지 않았다(rc $rc)" "$o"
[ -e "$T/svict/not-yet.md" ] && no "보안: 끊긴 링크 너머에 파일이 생겼다" || ok "보안: 끊긴 링크 너머에 파일이 생기지 않았다"
grep -q '^brief_review_degradations:' "$SRD/2026-10-15-t-interview.state.md" \
  && no "보안: audit 링크인데 머리가 degrade 원장을 열었다" || ok "보안: audit 링크면 degrade 원장도 쓰지 않는다"
rm -f "$SRD/2026-10-15-t-interview.audit.md"
# 보안 — 인터뷰 폴더 자체가 저장소 밖(git 아님) 폴더 · 끊긴 자리로 가는 링크면 머리가 멈춘다(payload-root 가 루트를 내지 않는다)
runin_at() {   # runin_at <저장소> <인터뷰 폴더> → `## 입력` 머리를 돈 출력(rc 는 호출의 rc)
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-rb000001 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-rb000001 TMPDIR="$T/tmpd" \
      bash -c "PAYLOAD='$2/2026-10-15-t-interview.md'; AUDIT='$2/2026-10-15-t-interview.audit.md'
$RB_IN
echo __HEAD_DONE" 2>&1 )
}
drb="$T/drb"; mkdir -p "$drb/docs/superpowers" "$T/dout" && git -C "$drb" init -q
printf -- '---\ntype: interview-brief\n---\n' > "$T/dout/2026-10-15-t-interview.md"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$T/dout/2026-10-15-t-interview.state.md"
dbefore="$(cksum < "$T/dout/2026-10-15-t-interview.state.md")"
ln -s "$T/dout" "$drb/docs/superpowers/interview"
o="$(runin_at "$drb" "$drb/docs/superpowers/interview")"; rc=$?
{ [ "$rc" -ne 0 ] && printf '%s\n' "$o" | grep -qF '그 경로들에 쓰지 않고 멈춘다' && ! printf '%s\n' "$o" | grep -qF '__HEAD_DONE'; } \
  && ok "보안: 인터뷰 폴더가 git 아닌 밖 폴더로 가는 링크면 머리가 멈춘다" || nob "보안: 폴더 링크인데 머리가 멈추지 않았다(rc $rc)" "$o"
assert_eq "$(cksum < "$T/dout/2026-10-15-t-interview.state.md")" "$dbefore" "보안: 폴더 링크 — 링크 너머 상태 파일이 그대로다"
rm -f "$drb/docs/superpowers/interview"; ln -s "$T/dnowhere" "$drb/docs/superpowers/interview"
o="$(runin_at "$drb" "$drb/docs/superpowers/interview")"; rc=$?
{ [ "$rc" -ne 0 ] && printf '%s\n' "$o" | grep -qF '그 경로들에 쓰지 않고 멈춘다'; } \
  && ok "보안: 인터뷰 폴더가 끊긴 링크면 머리가 멈춘다" || nob "보안: 끊긴 폴더 링크인데 머리가 멈추지 않았다(rc $rc)" "$o"
[ -e "$T/dnowhere" ] && no "보안: 끊긴 폴더 링크 너머에 무언가 생겼다" || ok "보안: 끊긴 폴더 링크 너머에 아무것도 생기지 않았다"
# 양성 대조 — 저장소가 아닌 곳(git 없음)의 보통 파일은 머리가 연다
ngr="$T/ngr/docs"; mkdir -p "$ngr"
printf -- '---\ntype: interview-brief\n---\n' > "$ngr/2026-10-15-t-interview.md"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$ngr/2026-10-15-t-interview.state.md"
o="$(runin_at "$T/ngr" "$ngr")"; rc=$?
{ [ "$rc" -eq 0 ] && grep -q '^brief_review_degradations:' "$ngr/2026-10-15-t-interview.state.md"; } \
  && ok "보안 양성 대조: 저장소가 아닌 곳의 보통 파일이면 머리가 degrade 원장을 연다" || nob "보안 양성 대조: 저장소 밖 보통 파일인데 머리가 멈췄다(rc $rc)" "$o"

finish

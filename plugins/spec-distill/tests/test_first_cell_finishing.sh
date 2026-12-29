#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/context-build/references/finishing-review.md plugins/spec-distill/skills/context-build/references/finishing-close.md plugins/spec-distill/scripts/context_commit.sh plugins/spec-distill/scripts/raw_source_check.sh plugins/spec-distill/templates/interview-brief-template.md
#
# 끝맺음의 첫 칸 규약과 비밀값 멈춤(원자료 정본 사슬 AC8 · AC23).
#   finishing.md Step A 절(줄 이음한 글) — seed 로 시작한 인터뷰의 S1 은 seed 가 아니라 원자료이고,
#   `raw_source.py place` 가 싣는다. 그대로 싣지 못함 · 찾지 못함 갈래의 앵커 라벨은 raw_source 모듈의
#   상수와 글자가 같다. 싣기 전에 비밀값으로 보이는 값에서 멈추고 묻는다 — 기록부터 가리고 첫 칸에서만
#   가리는 길은 없다. 가린 기록 파일은 커밋 펜스가 부르는 context_commit.sh 가 결과물과 같은 커밋에 넣는다.
#   brief 템플릿 §6 안내가 같은 규약을 가리킨다.
#   Step A.5 — 리뷰가 첫 칸 · 표시로 멈추면 이 끝맺음 안(커밋 전)에서만 고치고, 세션을 넘긴 리뷰는 고치지 않는다.
#   변이 — 각 단언을 하나씩 깨 그 이름이 실패로 나오는지 본다(변이 자리가 없으면 그것도 실패다).
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/context-build/references/finishing.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-review.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-close.md"
  echo "plugins/spec-distill/scripts/context_commit.sh"
  echo "plugins/spec-distill/scripts/raw_source_check.sh"
  echo "plugins/spec-distill/templates/interview-brief-template.md"; exit 0
fi
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
. "$REPO_ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
FIN="$SD/skills/context-build/references/finishing.md"
FIN_R="$SD/skills/context-build/references/finishing-review.md"   # Step A.5 — 리뷰가 멈췄을 때의 갈래
FIN_C="$SD/skills/context-build/references/finishing-close.md"    # B-3 — 커밋 펜스
TPL="$SD/templates/interview-brief-template.md"
CC="$SD/scripts/context_commit.sh"
RSC="$SD/scripts/raw_source_check.sh"   # Step A 의 원자료 판결 펜스가 부르는 스크립트
W="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$W" ] && [ -d "$W" ] || { echo "mktemp 실패"; exit 1; }
trap 'rm -rf "$W"' EXIT

# finishing_fails <finishing.md> <brief 템플릿> <context_commit.sh> <raw_source_check.sh> <finishing-review.md> <finishing-close.md> → 실패한 단언 이름을 한 줄씩(통과면 빈 출력)
finishing_fails() {
  python3 -I -B - "$1" "$2" "$3" "$4" "$SD/scripts" "$5" "$6" <<'FIRST_CELL_PY'
import re
import sys

fin_path, tpl_path, commit_path, check_path, scripts, review_path, close_path = sys.argv[1:8]
sys.path.insert(0, scripts)
import raw_source as rs  # noqa: E402


def joined(text):
    return re.sub(r"\n[ \t]*", " ", text)


fin = open(fin_path, encoding="utf-8").read()
review = open(review_path, encoding="utf-8").read()
close = open(close_path, encoding="utf-8").read()
tpl = open(tpl_path, encoding="utf-8").read()
check = open(check_path, encoding="utf-8").read()
a0 = fin.find("### Step A — brief 작성")
A = joined(fin[a0:]) if a0 >= 0 else ""   # Step A 는 finishing.md 의 마지막 절이다
c0 = close.find("<!-- context-commit:begin -->")
c1 = close.find("<!-- context-commit:end -->", c0 + 1)
fence = close[c0:c1] if 0 <= c0 < c1 else ""
commit_lines = open(commit_path, encoding="utf-8").read().split("\n")
t0 = tpl.find("\n## 6.")
t1 = tpl.find("\n## ", t0 + 1)
T6 = joined(tpl[t0:t1]) if 0 <= t0 < t1 else ""
a1 = review.find("### Step A.5")
b1 = review.find("### Step B", a1 + 1) if a1 >= 0 else -1
A5 = joined(review[a1:b1]) if 0 <= a1 < b1 else ""


def has(*needles):
    return bool(A) and all(n in A for n in needles)


def in_order(text, start, *needles):
    pos = start
    for n in needles:
        pos = text.find(n, pos)
        if pos < 0:
            return False
        pos += len(n)
    return True


def line_has(marker, token):
    rows = [ln for ln in commit_lines if marker in ln]
    return bool(rows) and all(token in ln for ln in rows)


checks = []
checks.append(("s1_not_seed", has("**seed 로 시작한 컨텍스트 쌓기의 `S1` 은 seed 가 아니라 원자료다.**",
                                  "본문을 손으로 옮겨 치지 않는다")))
checks.append(("labels", has(rs.anchor_line(rs.LABEL_UNLOADABLE), rs.anchor_line(rs.LABEL_LOST),
                             "「" + rs.LABEL_RAW + "」")))
checks.append(("place_cmd", has('`bash "$SD/scripts/raw_source_check.sh" "$PAYLOAD_P" place`', 'bash "$SD/scripts/raw_source_check.sh" "$PAYLOAD_P" ```')
               and 'set -- locate --interview "$PAYLOAD_P" --absolute' in check and 'set -- place --interview "$PAYLOAD_P"' in check))
checks.append(("unloadable_notice", has("결과물 문법이 받지 않는 줄이 있어 원자료를 그대로 싣지 못했다는 것", "그런 줄의 수와 첫 줄의 자리",
                                        "원문의 글자를 고쳐 싣지 않는다", "한 절만 싣지도 않는다")))
checks.append(("secret_stop", has("**싣지 않고 멈춘다**", "값 자체는 보이지 않고",
                                  "그대로 싣지 못하는 갈래로 갈 글이어도 이 확인이 먼저다")))
anchor = A.find("**비밀값 확인 — 싣기 전에, 갈래를 가르기 전에.**")
opts = ("「기록부터 가린다」", "「비밀값이 아니다 — 그대로 싣는다」", "「멈춘다」")
checks.append(("secret_options", anchor >= 0 and in_order(A, anchor, *opts)
               and "「기록부터 가린다」 · 「비밀값이 아니다 — 그대로 싣는다」 · 「멈춘다」. 「기록부터 가린다」를 권한다." in A
               and "「비밀값이 아니다 — 그대로 싣는다」를 권한다" not in A and "「멈춘다」를 권한다" not in A))
checks.append(("secret_order", in_order(A, 0, "framing 기록 파일의 그 값을 먼저",
                                        "같은 값이 seed 파일이나 상태 파일의 `## 풀린 입력` 블록에 있으면 같은 표시로 함께 가린 뒤",
                                        "그 뒤에 `place` 를 돌린다")))
checks.append(("secret_same_commit", has("결과물과 같은 커밋에 넣는다")
               and 'bash "$SD/scripts/context_commit.sh" "$BRIEF"' in fence
               and line_has('git -C "$top" add', "RAW_A") and line_has("commit -q --only", "RAW_A")))
checks.append(("no_verdict_stop", has("판결 줄 없이 끝나면(종료 코드 2 의 `[raw_source] …` 줄, 또는 스크립트가 예외로 죽어 0 · 3 · 4 가 아닌 종료 코드) 끝맺음을 멈추고 펜스 출력을 그대로 보인다",
                                      "빈 앵커 줄로 나아가지 않는다")))
checks.append(("secret_history", has("이 값은 git 이력의 옛 커밋에 남아 있다 — 값을 폐기하고 바꾸는 것이 먼저다")))
checks.append(("no_first_cell_only", has("첫 칸에서만 가리는 길은 없다") and "첫 칸에서만 가린다" not in A))
checks.append(("old_rule_gone", has("**최초 요청 원문은 `S1`이다.**")
               and "그때도 같은 규칙이 그대로 적용됩니다" not in joined(fin + review + close)))
checks.append(("review_stop_exception", bool(A5) and in_order(
    A5, 0, "`reviewing-brief` 가 진입 게이트에서 `first_cell` · `source_mismatch` 로 멈추면",
    "그 skill 의 `vc_rc` 표 그 행대로 간다",
    "이 끝맺음 안(커밋 전)에서만 첫 칸은 `finishing.md` Step A 3 의 갈래를 다시 타고",
    "표시는 상태 파일의 `source` 에 맞춘다",
    "세션을 넘겨 따로 부른 리뷰는 끝난 결과물이라 고치지 않는다",
    "**닫은 답의 출처로 멈추면 — 되묻기 갈래.**")))
checks.append(("template", bool(T6) and "손으로 옮겨 치지 않는다" in T6 and "앵커 라벨로 밝힌다" in T6))
for name, passed in checks:
    if not passed:
        print(name)
FIRST_CELL_PY
}

got="$(finishing_fails "$FIN" "$TPL" "$CC" "$RSC" "$FIN_R" "$FIN_C")"
for n in s1_not_seed labels place_cmd unloadable_notice secret_stop secret_options secret_order \
         secret_same_commit no_verdict_stop secret_history no_first_cell_only old_rule_gone review_stop_exception \
         template; do
  if grep -qx -- "$n" <<<"$got"; then no "끝맺음 첫 칸 — ${n}"; else ok "끝맺음 첫 칸 — ${n}"; fi
done
[ -z "$got" ] || printf '      실패 이름: %s\n' "$(tr '\n' ' ' <<<"$got")"

# 변이 — 사본 하나의 첫 자리를 바꿔(new 가 비면 지운다) 단언 하나가 이름으로 실패하는지 본다.
# breaks <깰 이름> <fin|finr|finc|tpl|cc|rsc> <old> <new>
breaks() {
  local want="$1" which="$2" mf="$W/fin.md" mt="$W/tpl.md" mc="$W/cc.sh" mr="$W/rsc.sh" mfr="$W/finr.md" mfc="$W/finc.md" out
  cp "$FIN" "$mf"; cp "$TPL" "$mt"; cp "$CC" "$mc"; cp "$RSC" "$mr"; cp "$FIN_R" "$mfr"; cp "$FIN_C" "$mfc"
  local target="$mf"; [ "$which" = tpl ] && target="$mt"; [ "$which" = cc ] && target="$mc"; [ "$which" = rsc ] && target="$mr"
  [ "$which" = finr ] && target="$mfr"; [ "$which" = finc ] && target="$mfc"
  if ! python3 -I -B -c '
import sys
p, old, new = sys.argv[1:4]
s = open(p, encoding="utf-8").read()
if old not in s:
    sys.exit(1)
open(p, "w", encoding="utf-8").write(s.replace(old, new, 1))' "$target" "$3" "$4"; then
    no "변이 자리 없음 — ${want}: 「${3}」"; return
  fi
  out="$(finishing_fails "$mf" "$mt" "$mc" "$mr" "$mfr" "$mfc")"
  if grep -qx -- "$want" <<<"$out"; then ok "변이가 ${want} 를 깬다"; else no "변이가 ${want} 를 깨지 못했다 (실패: $(tr '\n' ' ' <<<"$out"))"; fi
}
breaks secret_stop fin '**싣지 않고 멈춘다**' '**싣고 알린다**'
breaks secret_options fin ' · 「멈춘다」. 「기록부터 가린다」를 권한다.' '. 「기록부터 가린다」를 권한다.'
breaks secret_options fin '「기록부터 가린다」를 권한다.' '「기록부터 가린다」를 권한다. 「멈춘다」를 권한다.'
breaks secret_options fin '「기록부터 가린다」를 권한다.' '「비밀값이 아니다 — 그대로 싣는다」를 권한다.'
breaks secret_options fin ' · 「비밀값이 아니다 — 그대로 싣는다」 · 「멈춘다」. ' ' · 「멈춘다」 · 「비밀값이 아니다 — 그대로 싣는다」. '
breaks secret_order fin '그 값을 먼저' '그 값을'
breaks secret_same_commit cc '상태 기록" -- "$BRIEF" "$AUDIT_F" "$STATE_F" ${RAW_A:+"$RAW_A"}' '상태 기록" -- "$BRIEF" "$AUDIT_F" "$STATE_F"'
breaks secret_same_commit finc 'bash "$SD/scripts/context_commit.sh" "$BRIEF"' ':'
breaks secret_same_commit cc 'add -- "$BRIEF" "$AUDIT_F" "$STATE_F" ${RAW_A:+"$RAW_A"}' 'add -- "$BRIEF" "$AUDIT_F" "$STATE_F"'
breaks place_cmd fin 'bash "$SD/scripts/raw_source_check.sh" "$PAYLOAD_P"' ':'
breaks place_cmd fin '"$PAYLOAD_P" place`' '"$PAYLOAD_P"`'
breaks place_cmd rsc '"$PAYLOAD_P" --absolute' '"$PAYLOAD_P"'
breaks labels fin '원자료를 찾지 못함 — 모델이 줄인 글' '원자료를 찾지 못함 — 사용자 원문'
breaks old_rule_gone fin '그대로다(첫 입력이 곧 원자료다):' '그대로다. 그때도 같은 규칙이 그대로 적용됩니다:'
breaks old_rule_gone finc '**확정 반영 절차' '그때도 같은 규칙이 그대로 적용됩니다. **확정 반영 절차'
breaks no_first_cell_only fin '첫 칸에서만 가리는 길은 없다' '첫 칸에서만 가린다'
breaks no_verdict_stop fin '   - 판결 줄 없이 끝나면(종료 코드 2 의 `[raw_source] …` 줄, 또는 스크립트가 예외로 죽어 0 · 3 · 4 가 아닌 종료 코드) 끝맺음을 멈추고 펜스 출력을 그대로 보인다 — 빈 앵커 줄로 나아가지 않는다.' ''
breaks no_verdict_stop fin '또는 스크립트가 예외로 죽어 0 · 3 · 4 가 아닌 종료 코드' '또는 그 밖의 종료 코드면 판결 줄대로 간다'
breaks no_verdict_stop fin '빈 앵커 줄로 나아가지 않는다' '빈 앵커 줄로 나아간다'
breaks template tpl '앵커 라벨로 밝힌다' '라벨로 적는다'
breaks review_stop_exception finr '`reviewing-brief` 가 진입 게이트에서 `first_cell` · `source_mismatch` 로 멈추면 그 skill 의 `vc_rc` 표 그 행대로 간다 — 이 끝맺음 안(커밋 전)에서만 첫 칸은 `finishing.md` Step A 3 의 갈래를 다시 타고 표시는 상태 파일의 `source` 에 맞춘다. 세션을 넘겨 따로 부른 리뷰는 끝난 결과물이라 고치지 않는다.' ''
breaks review_stop_exception finr '끝난 결과물이라 고치지 않는다' '끝난 결과물이라 고친다'

# 행동 — Step A 의 locate 펜스를 떠서 종료 코드만 내는 가짜 raw_source.py 로 돌린다. 펜스가 부르는 raw_source_check.sh 는 진짜 것의 사본이다.
# 종료 코드 2(판결 줄 없음)는 멈춘다고 말하고 「멈추지 않는다」 를 말하지 않는다 · 3(LOST)은 판결 줄대로 간다 · 0 은 말이 없다.
STUB="$W/stub"; mkdir -p "$STUB/scripts"
cat > "$STUB/scripts/raw_source.py" <<'STUB_PY'
import os
import sys

code = int(os.environ["RS_STUB_RC"])
if code == 2:
    sys.stderr.write("[raw_source] 가짜 — 판결 줄 없음\n")
elif code in (0, 3, 4):
    print({3: "raw-source: LOST 가짜", 4: "raw-source: UNLOADABLE 1줄 — 가짜"}.get(code, "raw-source: NO-FRAMING"))
else:   # 예외로 죽은 실행 — 판결 줄도 [raw_source] 줄도 없다
    sys.stderr.write("Traceback (most recent call last):\nPermissionError: [Errno 13] 가짜\n")
sys.exit(code)
STUB_PY
cp "$RSC" "$STUB/scripts/raw_source_check.sh"
locate_fence() {   # locate_fence <finishing.md> → Step A 「seed 로 시작한」 문단 다음 첫 bash 펜스 본문(세 칸 들여쓰기를 뗀다)
  python3 -I -B - "$1" <<'LOCATE_PY'
import sys
t = open(sys.argv[1], encoding="utf-8").read()
i = t.find("**seed 로 시작한 컨텍스트 쌓기의 `S1` 은 seed 가 아니라 원자료다.**")
lines = t[i:].split("\n") if i >= 0 else []
body, inside = [], False
for ln in lines:
    if ln.strip() == "```bash":
        inside = True
        continue
    if inside and ln.strip() == "```":
        break
    if inside:
        body.append(ln[3:] if ln.startswith("   ") else ln)
print("\n".join(body))
LOCATE_PY
}
# verdict_says <플러그인 루트> <셸> <종료 코드> → 펜스의 stderr 중 [spec-distill] 줄. 펜스의 종료 코드는 $W/verdict.rc 에 남긴다
# 펜스의 payload 자리표는 $W/p.md 로 바꾼다 — 상태 파일 $W/p.state.md 가 있어야 판결로 간다(AC17).
verdict_says() {
  local body; body="$(locate_fence "$FIN")"; body="${body//'<Step A 2 의 payload 경로>'/$W/p.md}"
  : > "$W/p.state.md"
  ( cd "$W" && CLAUDE_PLUGIN_ROOT="$1" RS_STUB_RC="$3" "$2" -c "$body" 2>&1 >/dev/null; echo "$?" > "$W/verdict.rc" ) | grep -F '[spec-distill]'
}
# no_state_run <플러그인 루트> <셸> → 상태 파일이 없는 payload 로 돌린 펜스의 「stdout|stderr|rc」
no_state_run() {
  local body out err rc; body="$(locate_fence "$FIN")"; body="${body//'<Step A 2 의 payload 경로>'/$W/nostate.md}"
  rm -f "$W/nostate.state.md"
  out="$( cd "$W" && CLAUDE_PLUGIN_ROOT="$1" RS_STUB_RC=0 "$2" -c "$body" 2>"$W/ns.err" )"; rc=$?
  printf '%s|%s|%s' "$out" "$(grep -F '[spec-distill]' "$W/ns.err")" "$rc"
}
RC2_LINE='[spec-distill] 원자료 판결 종료 코드 2 — 판결 줄이 없다. 아래 마지막 갈래대로 멈춘다'
RC3_LINE='[spec-distill] 원자료 판결 종료 코드 3 — 위 판결 줄대로 간다(멈추지 않는다)'
RC4_LINE='[spec-distill] 원자료 판결 종료 코드 4 — 위 판결 줄대로 간다(멈추지 않는다)'
RC1_LINE='[spec-distill] 원자료 판결 종료 코드 1 — 판결 줄이 없다. 아래 마지막 갈래대로 멈춘다'
SHELLS="bash"
if [ -x /bin/zsh ]; then SHELLS="bash /bin/zsh"; else echo "  SKIP: 원자료 판결 펜스(zsh) — /bin/zsh 가 없다"; fi
for sh in $SHELLS; do
  rcs=""
  o0="$(verdict_says "$STUB" "$sh" 0)"; rcs="$rcs $(cat "$W/verdict.rc")"
  o1="$(verdict_says "$STUB" "$sh" 1)"; rcs="$rcs $(cat "$W/verdict.rc")"
  o2="$(verdict_says "$STUB" "$sh" 2)"; rcs="$rcs $(cat "$W/verdict.rc")"
  o3="$(verdict_says "$STUB" "$sh" 3)"; rcs="$rcs $(cat "$W/verdict.rc")"
  o4="$(verdict_says "$STUB" "$sh" 4)"; rcs="$rcs $(cat "$W/verdict.rc")"
  assert_eq "$rcs" " 0 0 0 0 0" "locate 펜스(${sh}) — 판결 종료 코드가 무엇이든 까닭을 내고 0 으로 끝난다"
  assert_eq "$o2" "$RC2_LINE" "locate 펜스(${sh}) — 종료 코드 2 는 판결 줄이 없어 멈춘다고 말한다"
  assert_not_contains "$o2" "멈추지 않는다" "locate 펜스(${sh}) — 종료 코드 2 에 「멈추지 않는다」 가 없다"
  assert_eq "$o3" "$RC3_LINE" "locate 펜스(${sh}) — 종료 코드 3(LOST)은 판결 줄대로 간다"
  assert_eq "$o0" "" "locate 펜스(${sh}) — 종료 코드 0 은 말이 없다"
  assert_eq "$o4" "$RC4_LINE" "locate 펜스(${sh}) — 판결 종료 코드가 4 여도 판결 줄대로 간다고 말한다"
  assert_eq "$o1" "$RC1_LINE" "locate 펜스(${sh}) — 스크립트가 예외로 죽어 판결 줄 없이 끝나면(종료 코드 1) 멈춘다고 말한다"
  assert_not_contains "$o1" "멈추지 않는다" "locate 펜스(${sh}) — 종료 코드 1 에 「멈추지 않는다」 가 없다"
done
# AC17 — 상태 파일이 없으면 싣기 전에 멈춘다: 판결 줄(stdout)이 없고, 사유 줄 하나, rc 2. 상태 파일이 있으면(위 칸들) 판결로 간다.
NOSTATE_LINE="[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: $W/nostate.state.md"
for sh in $SHELLS; do
  assert_eq "$(no_state_run "$STUB" "$sh")" "|${NOSTATE_LINE}|2" "locate 펜스(${sh}) — 상태 파일이 없으면 판결 없이 사유 줄을 내고 rc 2 로 멈춘다(AC17)"
done
# 행동 — FOUND 갈래의 글이 시킨 대로 진짜 raw_source.py 로 싣는다. 판결과 싣기 사이에 상태 파일이 없어져도 싣지 않고 멈춘다.
# 판결 줄이 있으면(LOST · UNLOADABLE) 알리고 0 이다 — 멈출 일이 아닌데 도구에 실패로 보이지 않는다.
place_body() {   # place_body <finishing.md> → 판결 펜스의 앞 두 줄 + FOUND 갈래가 인라인 코드로 적은 셸 줄들
  locate_fence "$1" | head -n 2
  python3 -I -B - "$1" <<'PLACE_PY'
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
at = text.index("\n   - `raw-source: FOUND <경로>`") + 1
block = text[at:text.index("\n   - `", at)]
for span in re.findall(r"`([^`]+)`", block):
    if span.startswith(("[ -e ", "python3 ", "bash ")):
        print(span)
PLACE_PY
}
PG="$W/pl a'b"; mkdir -p "$PG/docs"; git init -q "$PG"
printf -- '---\ntype: interview-seed\naudit_file: s.audit.md\n---\n\n한 줄.\n' > "$PG/docs/s.md"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n찾기를 고친다.\n\n## 2. 질문 전체\n\n없음.\n' > "$PG/docs/s.audit.md"
printf -- '---\ntype: interview-seed\naudit_file: u.audit.md\n---\n\n한 줄.\n' > "$PG/docs/u.md"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n찾기\342\200\250고친다.\n\n## 2. 질문 전체\n\n없음.\n' > "$PG/docs/u.audit.md"   # 줄 나눔 글자(U+2028) — 결과물 문법이 받지 않는다
# place_run <플러그인 루트> <셸> <seed 칸 — 비면 상태 파일이 없다> [link] → 「stdout|[spec-distill] 줄|rc|payload 그대로 · 바뀜」. link 면 payload 가 링크다
place_run() {
  local body out rc before now=바뀜
  body="$(place_body "$FIN")"; body="${body//'<Step A 2 의 payload 경로>'/\$PLACE_P}"
  rm -f "$PG/docs/b.md" "$PG/docs/b.state.md"
  printf -- '---\ntype: context-brief\n---\n\n## 6. 사용자 원문\n\n- **S1** 🗣 최초 요청:\n\n## 7. Next Action\n' > "$PG/docs/b0.md"
  if [ "${4:-}" = link ]; then ln -s b0.md "$PG/docs/b.md"; else cp "$PG/docs/b0.md" "$PG/docs/b.md"; fi
  [ -z "$3" ] || printf -- '---\ntype: context-state\nseed: %s\n---\n\nx\n' "$3" > "$PG/docs/b.state.md"
  before="$(cksum < "$PG/docs/b.md")"
  out="$( cd "$PG" && PLACE_P="$PG/docs/b.md" CLAUDE_PLUGIN_ROOT="$1" "$2" -c "$body" 2>"$W/pl.err" )"; rc=$?
  [ "$(cksum < "$PG/docs/b.md")" = "$before" ] && now=그대로
  printf '%s|%s|%s|%s' "$out" "$(grep -F '[spec-distill]' "$W/pl.err")" "$rc" "$now"
}
PL_NOSTATE="|[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: $PG/docs/b.state.md|2|그대로"
for sh in $SHELLS; do
  assert_eq "$(place_run "$SD" "$sh" "")" "$PL_NOSTATE" "싣기(${sh}) — 상태 파일이 없으면 사유 줄을 내고 rc 2 로 멈추며 payload 를 고치지 않는다"
  assert_eq "$(place_run "$SD" "$sh" docs/s.md)" "raw-source: PLACED $PG/docs/b.md||0|바뀜" "싣기(${sh}) — 상태 파일이 있으면 원자료를 싣는다"
  assert_eq "$(place_run "$SD" "$sh" docs/gone.md)" "raw-source: LOST seed 파일이 없다 — docs/gone.md|${RC3_LINE}|0|그대로" "싣기(${sh}) — LOST 는 알리고 0 으로 끝난다"
  assert_eq "$(place_run "$SD" "$sh" docs/u.md)" "raw-source: UNLOADABLE 1줄 — 첫 줄 원문 절 3째 줄(line_separator)|${RC4_LINE}|0|그대로" "싣기(${sh}) — UNLOADABLE 은 알리고 0 으로 끝난다"
  assert_eq "$(place_run "$SD" "$sh" docs/s.md link)" "|${RC2_LINE}|0|그대로" "싣기(${sh}) — 판결 줄 없이 끝나면 멈춘다고 말한다"
done
RM="$W/real"; mkdir -p "$RM"; cp -RL "$SD/scripts" "$RM/scripts"   # 상태 파일 확인을 지운 사본
sed 's/^\[ -e "\$STATE_P" \] || {.*$//' "$RSC" > "$RM/scripts/raw_source_check.sh"
cmp -s "$RSC" "$RM/scripts/raw_source_check.sh" && no "변이 자리 없음 — 싣기의 상태 파일 확인"
assert_eq "$(place_run "$RM" bash "")" "raw-source: NO-FRAMING||0|그대로" "변이(상태 파일 확인 지우기)가 싣기의 상태 파일이 없는 칸을 깬다"
# 인자가 하나도 없거나 셋이거나, 둘째 인자가 place 가 아니면 판결 없이 2 로 끝난다
args_run() { ( cd "$W" && RS_STUB_RC=0 bash "$STUB/scripts/raw_source_check.sh" "$@" 2>"$W/args.err" ); printf '|%s' "$?"; }
assert_eq "$(args_run "$W/p.md")" "$(printf 'raw-source: NO-FRAMING\n|0')" "raw_source_check(양성 대조) — 인자가 하나면 판결을 낸다"
assert_eq "$(args_run "$W/p.md" place)" "$(printf 'raw-source: NO-FRAMING\n|0')" "raw_source_check(양성 대조) — 둘째 인자 place 를 받는다"
for n in none other empty three; do
  case "$n" in
    none) got="$(args_run)" ;;
    other) got="$(args_run "$W/p.md" locate)" ;;
    empty) got="$(args_run "$W/p.md" "")" ;;
    three) got="$(args_run "$W/p.md" place place)" ;;
  esac
  assert_eq "$got" "|2" "raw_source_check — 인자가 틀리면(${n}) 판결 없이 2 로 끝난다"
  assert_eq "$(grep -c '^\[spec-distill\] 원자료 판결 인자 오류' "$W/args.err")" "1" "raw_source_check — 인자가 틀리면(${n}) 까닭을 한 줄 낸다"
done
# 변이 — 확인을 뒤집으면(있으면 멈춤) 상태 파일이 있는 칸이 깨지고, 확인을 지우면 없는 칸이 깨진다. 종료 코드 2 를 0 으로 바꿔도 없는 칸이 깨진다
mut_root() {   # mut_root <이름> <old> <new> → MR = 스크립트 한 자리를 바꾼 가짜 플러그인 루트
  MR="$W/$1"
  mkdir -p "$W/$1/scripts"; cp "$STUB/scripts/"* "$W/$1/scripts/"
  python3 -I -B - "$W/$1/scripts/raw_source_check.sh" "$2" "$3" <<'RSC_MUT_PY' || no "변이 자리 없음 — ${1}: 「${2}」"
import sys
path, old, new = sys.argv[1:4]
s = open(path, encoding="utf-8").read()
if s.count(old) != 1:
    sys.exit(1)
open(path, "w", encoding="utf-8").write(s.replace(old, new))
RSC_MUT_PY
}
mut_root inv '[ -e "$STATE_P" ] || {' '[ ! -e "$STATE_P" ] || {'; m_inv="$(verdict_says "$MR" bash 3)"
[ "$m_inv" != "$RC3_LINE" ] && ok "변이(상태 파일 확인 뒤집기)가 상태 파일이 있는 칸을 깬다" || no "변이(상태 파일 확인 뒤집기)가 상태 파일이 있는 칸을 깨지 못했다"
mut_root del '[ -e "$STATE_P" ] || {' 'true || {'; m_del="$(no_state_run "$MR" bash)"
[ "$m_del" != "|${NOSTATE_LINE}|2" ] && ok "변이(상태 파일 확인 지우기)가 상태 파일이 없는 칸을 깬다" || no "변이(상태 파일 확인 지우기)가 상태 파일이 없는 칸을 깨지 못했다"
mut_root rc0 '없다: ${STATE_P}" >&2; exit 2; }' '없다: ${STATE_P}" >&2; exit 0; }'; m_rc="$(no_state_run "$MR" bash)"
assert_eq "$m_rc" "|${NOSTATE_LINE}|0" "변이(종료 코드 2 를 0 으로)가 상태 파일이 없는 칸을 깬다"
# 변이 — 옛 꼴(종료 코드와 상관없이 「멈추지 않는다」)로 되돌리면 종료 코드 2 칸이 실패한다
mut_root old '"${rc}" -eq 4 ]; then' '"${rc}" -ne 0 ]; then'; m2="$(verdict_says "$MR" bash 2)"
case "$m2" in
  *"멈추지 않는다"*) ok "변이(옛 echo)가 종료 코드 2 칸을 깬다" ;;
  *) no "변이(옛 echo)가 종료 코드 2 칸을 깨지 못했다 (출력: ${m2})" ;;
esac
finish

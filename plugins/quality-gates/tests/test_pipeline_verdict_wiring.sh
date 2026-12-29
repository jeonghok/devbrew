#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/e2e.md plugins/quality-gates/references/codex-review.md plugins/quality-gates/scripts/synthesize_findings.py plugins/quality-gates/scripts/verdict.py plugins/quality-gates/scripts/angles.py plugins/quality-gates/tests/lib/recritic_fixture.sh plugins/quality-gates/scripts/diff-test-results.py plugins/quality-gates/scripts/run_*.sh plugins/quality-gates/scripts/review_slots.sh plugins/quality-gates/scripts/reviewer_models.sh plugins/quality-gates/scripts/differential_axis.sh
# test_pipeline_verdict_wiring.sh — 판정 상시 배선.
#
# 합성기 쪽 총 함수는 test_verdict_vocabulary.sh · test_angle_coverage.sh 가 잰다. 이 락은
# 오케스트레이터가 그것을 «실제로 부르는가»를 잰다 — 부르지 않으면 두 락의 GREEN 은 락
# 안에서만 참이다.
#
# 잴 수 없는 것: 모델이 각도 파일을 «참되게» 쓰는가. 이 락은 모양과 합성기의
# 행동만 잰다.
set -u
. "$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)/lib/reconstruct-skill.sh"
[ "${1:-}" = "--emit-scanned" ] && { reconstruct_sources; printf '%s\n' \
  plugins/quality-gates/scripts/synthesize_findings.py plugins/quality-gates/scripts/verdict.py \
  plugins/quality-gates/scripts/angles.py \
  plugins/quality-gates/tests/lib/recritic_fixture.sh \
  plugins/quality-gates/scripts/diff-test-results.py; moved_scripts; exit 0; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
. "$(cd "$SCRIPT_DIR/../../.." && pwd)/shared/tests/assert.sh"
. "$SCRIPT_DIR/lib/recritic_fixture.sh"
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
SKILL="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED="$(moved_scripts)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
MOVED_F=(); for f in $MOVED; do MOVED_F+=("$PLUGIN_ROOT/scripts/${f##*/}"); done
REF="$PLUGIN_ROOT/skills/quality-pipeline/references/differential-test.md"
V="$PLUGIN_ROOT/scripts/verdict.py"
RVS="$PLUGIN_ROOT/scripts/run_verdict.sh"
export PYTHONDONTWRITEBYTECODE=1

case_every_synth_call_emits_verdict_and_angles() {
  # «호출» 단위로 잰다 — 모든 펜스 언어를 보고, `#` 주석을 지운 뒤 `\` 로 이어지는 논리 줄로
  # 쪼개 그 호출 자신의 줄에서만 플래그를 찾는다(펜스 단위면 한 호출만 실어도 · 플래그가
  # 주석에만 있어도 통과한다). trivia 판정은 두 자리로 잰다 — 펜스는 판정 스크립트의
  # trivia 갈래를 부르는 논리 줄이 있고, 그 스크립트는 trivia 갈래에 --reason trivia 를 고르는 논리 줄이 있다. 어느 쪽이든
  # echo 로 바꾸거나 주석에만 남기면 RED.
  # 펜스에서 옮긴 스크립트에 있는 호출도 BAD 에 센다. CALLS 는 문서의 호출만 센다 — 스크립트의 호출이 양성 짝을 채우지 못하게.
  local got
  got=$(python3 - "$RVS" "$SKILL" "$REF" -- "${MOVED_F[@]}" <<'PY'
import re, sys

def strip_hash_comment(line):
    # bash 처럼 «단어 시작 위치» 의 `#` 만 주석으로 지운다.
    # 단어는 줄 시작 · 공백 뒤 · `;` `|` `&` `(` 뒤(공백 없이 붙어도)에서 시작한다 —
    # 공백 없이 붙은 `;#comment` 도 주석이다. 따옴표 안의 `#` 는 «단어 시작」이라도 절대 안 지운다(그
    # 뒤에 이어지는 `\` continuation 을 삼키면 다음 논리 줄이 통째로 잘못 붙는다).
    quote = None
    at_word_start = True
    i, n = 0, len(line)
    while i < n:
        c = line[i]
        if quote:
            if c == quote:
                quote = None
            elif quote == '"' and c == '\\' and i + 1 < n:
                i += 1
            at_word_start = False
            i += 1
            continue
        if c.isspace():
            at_word_start = True
            i += 1
            continue
        if c in ';|&(':
            at_word_start = True
            i += 1
            continue
        if c == '#' and at_word_start:
            return line[:i]
        if c in ("'", '"'):
            quote = c
            at_word_start = False
            i += 1
            continue
        if c == '\\' and i + 1 < n:
            i += 2
            at_word_start = False
            continue
        at_word_start = False
        i += 1
    return line

def strip_comments(line):
    # `//` — Agent({...}) 의사-JS 펜스의 처분 주석(`  // **처분** —
    # consumer=...synthesize_findings.py...`)은 줄 전체가 주석이다 — 그 안의
    # `synthesize_findings.py` 언급을 호출로 오인하면 안 된다. 줄 «전체»가 `//`
    # 로 시작할 때만 지운다 — `sed -n 's/^x: //p'` 처럼 줄 중간의 `//` 는 셸
    # 문법(빈 치환)이라 건드리지 않는다.
    line = strip_hash_comment(line)
    if line.lstrip().startswith('//'):
        return ''
    return line

def logical_lines(body):
    out, buf = [], ""
    for raw in body.split("\n"):
        line = strip_comments(raw)
        if line.rstrip().endswith("\\"):
            buf += line.rstrip()[:-1] + " "
        else:
            buf += line
            out.append(buf)
            buf = ""
    if buf:
        out.append(buf)
    return out

def synth_call(ll):
    return "synthesize_findings.py" in ll and "synthesize_findings.py\" prepare" not in ll

def bare(ll):
    return "--emit-verdict" not in ll or "--angles" not in ll

cut = sys.argv.index("--")
calls = bad = trivia = 0
for path in sys.argv[2:cut]:
    text = open(path, encoding="utf-8").read()
    for body in re.findall(r"^[ \t]*```[a-zA-Z]*\n(.*?)^[ \t]*```[ \t]*$", text, re.M | re.S):
        for ll in logical_lines(body):
            if synth_call(ll):
                calls += 1
                bad += bare(ll)
            if ll.startswith('"$QG/scripts/run_verdict.sh" trivia --session '):
                trivia += 1
for path in sys.argv[cut + 1:]:
    bad += sum(1 for ll in logical_lines(open(path, encoding="utf-8").read()) if synth_call(ll) and bare(ll))
why = sum(1 for ll in logical_lines(open(sys.argv[1], encoding="utf-8").read())
          if re.match(r'\s*case "\$MODE" in trivia\) WHY=\(--reason trivia\) ;;', ll))
print(f"CALLS:{calls}")
print(f"BAD:{bad}")
print(f"TRIVIA:{trivia}")
print(f"TRIVIA_WHY:{why}")
PY
)
  assert_grep "$got" '^CALLS:[1-9]' "합성기를 부르는 호출이 하나 이상 있다(0 이면 아래가 공허하다)"
  assert_grep "$got" '^BAD:0$'      "합성기를 부르는 호출 ∀(펜스 언어 무관 · 옮긴 스크립트 포함 · 호출 단위) 가 --emit-verdict 와 --angles 를 싣는다"
  assert_grep "$got" '^TRIVIA:1$' "trivia 펜스는 판정 스크립트의 trivia 갈래를 부른다(주석만으로는 안 된다)"
  assert_grep "$got" '^TRIVIA_WHY:1$' "판정 스크립트는 trivia 갈래에서 --reason trivia 를 고른다(주석만으로는 안 된다)"
}

case_blocking_angle_dispatches_are_fail_closed() {
  # 보안 · 판정 각도 디스패치는 fail-closed. 처분 줄은 dispatch 블록 바로 안에 있다.
  local got
  got=$(python3 - "$SKILL" <<'PY'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
for agent in ("quality-gates:security-reviewer", "quality-gates:code-recritic"):
    m = re.search(r'subagent_type:\s*"' + re.escape(agent)
                  + r'",?\s*\n\s*//\s*\*\*처분\*\*\s*—\s*consumer=\S+\s*·\s*fail-(open|closed)', text)
    print(f"{agent}:{m.group(1) if m else 'MISSING'}")
PY
)
  assert_grep "$got" '^quality-gates:security-reviewer:closed$' "보안 각도 디스패치는 fail-closed"
  assert_grep "$got" '^quality-gates:code-recritic:closed$'     "판정 각도 디스패치는 fail-closed"
}

case_reason_literals_are_closed_and_pinned() {
  # SKILL · 레퍼런스와 펜스에서 옮긴 스크립트 모두가 싣는 `--reason <사유>` 리터럴 ∀ ⊆ verdict.REASONS, 그리고 그 집합은
  # 파일 밖 핀과 같다 — 재도출만 하면 오타(`killswitch`)가 새 이름으로 샌다.
  local got
  got=$(python3 - "$PLUGIN_ROOT/scripts" "$SKILL" "$REF" "${MOVED_F[@]}" <<'PY'
import re, sys
sys.path.insert(0, sys.argv[1]); import verdict
found = set()
for path in sys.argv[2:]:
    found |= set(re.findall(r"--reason ([a-z][a-z-]*)", open(path, encoding="utf-8").read()))
print("OUTSIDE:" + ",".join(sorted(found - set(verdict.REASONS))))
print("SET:" + " ".join(sorted(found)))
PY
)
  assert_grep "$got" '^OUTSIDE:$' "SKILL 과 옮긴 스크립트가 싣는 사유는 전부 닫힌 열거 안이다"
  assert_grep "$got" '^SET:error-axis kill-switch scope-empty trivia$' \
    "SKILL 과 옮긴 스크립트가 싣는 사유 집합(핀) — declaration-invalid · merge-conflict 는 합성기가 --scope 파일에서, silent-drop 은 차등 파일의 degrade_causes 에서 낸다(SKILL 이 옮겨 적지 않는다)"
}

case_angle_template_is_total() {
  # SKILL 의 각도 파일 견본이 angles.parse 를 통과한다. 견본이 셋 중 하나를 빠뜨리거나 문법
  # 밖 상태를 적으면 모델이 그대로 베껴 쓰는 파일이 exit 4 가 된다.
  local got
  got=$(python3 - "$SKILL" "$PLUGIN_ROOT/scripts" <<'PY' 2>/dev/null
import re, sys
sys.path.insert(0, sys.argv[2]); import angles
text = open(sys.argv[1], encoding="utf-8").read()
blocks = re.findall(r"^[ \t]*```text\n(.*?)^[ \t]*```[ \t]*$", text, re.M | re.S)
cands = [b for b in blocks if re.search(r"^\s*security:", b, re.M)]
print(f"N:{len(cands)}")
for b in cands:
    angles.parse("\n".join(l.strip() for l in b.splitlines()))
print("PARSED")
PY
) || true
  assert_grep "$got" '^N:1$'    "각도 파일 견본이 정확히 하나 있다"
  assert_grep "$got" '^PARSED$' "견본이 angles.parse 를 통과한다(세 각도 · 문법 안)"
}

case_differential_runs_once_before_verdict() {
  # ② 는 한 실행에 한 번, ① 리뷰 뒤 · Final verdict 앞에서 돈다(반복 고리가 없다).
  local flow body r d fin
  flow=$(awk '/^## Flow$/{f=1;next} f&&/^## /{exit} f' "$SKILL")
  body=$(printf '%s\n' "$flow" | grep '^|')
  r=$(printf '%s\n' "$body" | grep -n '^| ① 리뷰어 ' | head -1 | cut -d: -f1)
  d=$(printf '%s\n' "$body" | grep -n '^| ② 차등 테스트 ' | head -1 | cut -d: -f1)
  # 리뷰 결과 줄(①')은 저장소의 코드가 도는 ② 보다 먼저 나온다.
  local axis syn
  axis=$(printf '%s\n' "$body" | grep -n "^| ①' 판단 앞 .*리뷰 결과 줄을 냈다" | head -1 | cut -d: -f1)
  syn=$(printf '%s\n' "$body" | grep -n '^| ③ 판단 뒤 ' | head -1 | cut -d: -f1)
  fin=$(printf '%s\n' "$body" | grep -n '^| 마무리 | `finish\.md`' | head -1 | cut -d: -f1)
  assert_file_grep "$PLUGIN_ROOT/skills/quality-pipeline/references/finish.md" '^## Final verdict$' "마무리 파일에 Final verdict 가 있다"
  local inside=0
  if [ -n "$r" ] && [ -n "$axis" ] && [ -n "$d" ] && [ -n "$syn" ] && [ -n "$fin" ] \
     && [ "$r" -lt "$axis" ] && [ "$axis" -lt "$d" ] && [ "$d" -lt "$syn" ] && [ "$syn" -lt "$fin" ]; then inside=1; fi
  assert_eq "$inside" "1" "흐름 표: ① 리뷰 → ①' 리뷰 결과 줄 → ② 차등 → ③ 합성 → 마무리(Final verdict)"
  assert_eq "$(printf '%s\n' "$body" | grep -c '② 차등 테스트')" "1" "Flow 에 ② 줄은 하나다"
  assert_not_grep "$flow" 'iteration' "Flow 에 반복 고리(iteration)가 없다(위 양성 짝)"
}

case_security_switch_is_not_certified_even_with_zero_findings() {
  # 보안 각도 부재는 탐지 0 이어도 not-certified 다.
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  printf '[]\n' > "$T/findings.yaml"
  rf_prep "$T"
  rf_reply "$T" 'verdicts: []
added: []'
  printf 'security: absent\nadjudication: filled\ndifferent-premise: filled\n' > "$T/angles.txt"
  local out; out=$(rf_synth "$T" --emit-verdict --angles "$T/angles.txt")
  assert_grep "$out" '^verdict: not-certified$' "보안 각도 부재는 탐지 0 이어도 clean 이 아니다"
  assert_grep "$out" '^reason: angle-absent$'   "사유는 angle-absent"
  printf 'security: filled\nadjudication: filled\ndifferent-premise: filled\n' > "$T/angles.txt"
  out=$(rf_synth "$T" --emit-verdict --angles "$T/angles.txt")
  assert_grep "$out" '^verdict: clean$' "같은 실행에서 보안 각도가 채워지면 clean(양의 짝)"
  rm -rf "$T"
}

case_different_premise_absent_is_disclosed_not_blocked() {
  # 다른 전제(codex) 부재는 공시만 한다.
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  printf '[]\n' > "$T/findings.yaml"
  rf_prep "$T"
  rf_reply "$T" 'verdicts: []
added: []'
  printf 'security: filled\nadjudication: filled\ndifferent-premise: absent(not-installed)\n' > "$T/angles.txt"
  local out; out=$(rf_synth "$T" --emit-verdict --angles "$T/angles.txt")
  assert_grep "$out" '^verdict: clean$'                                 "다른 전제 부재는 막지 않는다"
  assert_grep "$out" '^  different-premise: absent\(not-installed\)$'  "부재가 각도 블록에 공시된다"
  rm -rf "$T"
}

case_caller_reasons_reach_the_verdict() {
  # 호출자 사유가 판정에 닿는다. 탐지 0 · 각도 전부 filled 인 «깨끗한» 실행에
  # 사유 하나씩을 얹는다.
  local T r out; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  printf '[]\n' > "$T/findings.yaml"
  rf_prep "$T"
  rf_reply "$T" 'verdicts: []
added: []'
  printf 'security: filled\nadjudication: filled\ndifferent-premise: filled\n' > "$T/angles.txt"
  for r in kill-switch scope-empty silent-drop error-axis; do
    out=$(rf_synth "$T" --emit-verdict --angles "$T/angles.txt" --reason "$r")
    assert_grep "$out" '^verdict: not-certified$' "--reason $r → not-certified"
    assert_grep "$out" "^reason: $r\$"            "사유는 $r"
  done
  out=$(python3 "$V" --reason trivia)
  assert_grep "$out" '^reason: trivia$' "trivia 는 verdict.py 가 직접 낸다"
  rm -rf "$T"
}





case_differential_kill_switch_env_name_is_pinned() {
  # 끄기 변수의 정확한 이름을 이 락 «안에서» 한 번 핀하고, ② 를 건너뛴다는 문단과 kill-switch
  # 색인 둘 다 그 철자를 쓰는지 잰다 — SKILL 의 세 자리를 함께 오탈자로 바꿔 보안 컨트롤을
  # 무력화하면 RED.
  local KS_ENV='DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST'
  local got
  got=$(python3 - "$SKILL" "$KS_ENV" <<'PY'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
env = sys.argv[2]
m = re.search(r'\*\*Kill switch —[^\n]*' + re.escape(env) + r'=1.*?(?=\n\s*\n)', text, re.S)
para = m.group(0) if m else ""
print(f"PARA_ENV:{1 if env in para else 0}")
print(f"PARA_SKIP:{1 if ('②' in para and ('건너뛴다' in para)) else 0}")
print(f"PARA_REASON:{1 if '--reason kill-switch' in para else 0}")
idx_lines = [l for l in text.splitlines() if l.lstrip().startswith('-') and env in l]
print(f"IDX_ROWS:{len(idx_lines)}")
PY
)
  assert_grep "$got" '^PARA_ENV:1$'    "Kill-switch 문단이 정확한 env 이름을 싣는다(오탈자면 RED)"
  assert_grep "$got" '^PARA_SKIP:1$'   "그 문단이 ② 를 건너뛴다고 적는다"
  assert_grep "$got" '^PARA_REASON:1$' "그 문단이 --reason kill-switch 를 싣는다"
  assert_grep "$got" '^IDX_ROWS:1$'    "kill-switch 색인에도 같은 정확한 철자의 행이 하나 있다"
}

case_differential_defect_goes_to_fix_list() {
  # 각 사실을 **그 사실이 실제로 적힌 좁은 구간**(정규식으로 앵커 사이만 자르고 공백을 접어
  # 한 "논리 줄"로 만든 것)에서 잰다 — 넓은 창 전체에서 토큰의 존재만 보면 라우팅 목적지
  # 바꿔치기 · verbatim/그대로 지시 삭제 · STILL_GREEN 선택 반전이 창 안의 다른 토큰으로 통과한다.
  local got
  got=$(python3 - "$SKILL" "$PLUGIN_ROOT/scripts/diff-test-results.py" <<'PY'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
dtr = open(sys.argv[2], encoding="utf-8").read()

def norm(s):
    return re.sub(r'\s+', ' ', s)

def seg(pattern):
    m = re.search(pattern, text, re.S)
    return norm(m.group(0)) if m else None

# --- resolution_disclosure 공시 줄 — 「verbatim/그대로」 지시가 같은 좁은 구간에 있다 ---
d = seg(r'`resolution_disclosure:`.{0,80}')
print(f"DISCLOSURE_FOUND:{1 if d is not None else 0}")
print(f"DISCLOSURE_VERBATIM:{1 if (d and re.search(r'verbatim|그대로', d)) else 0}")

# --- non-green 선택 — STILL_GREEN 바로 뒤에 「아닌」 부정이 있고, 예시로
#     NEW_REGRESSION 이 있으며, "STILL_GREEN 만/인 것만"(선택 반전) 은 없다 ---
a = seg(r'.{0,20}STILL_GREEN.{0,160}')
print(f"ATTR_FOUND:{1 if a is not None else 0}")
# 이 정규식은 backtick 을 담는다 — f-string 중괄호 «안» 에 직접 넣지 않는다
# (bash 가 $(...) 의 짝을 heredoc 본문까지 통틀어 backtick 짝수로 찾다가, 홀수
# backtick 하나로 이 스크립트 자체의 문법을 깬다).
attr_negated = bool(a and re.search(r'STILL_GREEN`?\s*이?\s*\*{0,2}아닌', a))
print(f"ATTR_NEGATED:{1 if attr_negated else 0}")
print(f"ATTR_EXAMPLE:{1 if (a and 'NEW_REGRESSION' in a) else 0}")
print(f"ATTR_FLIPPED_TO_ONLY_GREEN:{1 if (a and re.search(r'STILL_GREEN[^가-힣]{0,6}(만|인 것만)', a)) else 0}")

# --- 차등 결함 — 고칠 목록의 `### 차등 회귀` 불릿 한 구간에서 잰다.
#     조건(차등 · confirmed_product_defect: true) · 고를 unit(차등 판정기의 결함 집합 DEFECTS 와 같은 값만) ·
#     고칠 방법을 오케스트레이터가 쓴다는 것이 같은 구간에 있다. 막는 지적이 있어도 싣는다(blocking 조건 없음).
r = seg(r'- `### 차등 회귀` — .*?한 줄로 쓴다\.')
dm = re.search(r'^DEFECTS = \{(.*?)\}', dtr, re.M)
defects = sorted(re.findall(r'"([A-Z_]+)"', dm.group(1))) if dm else []
print(f"DEFECTS_READ:{len(defects)}")
bq = chr(96)
pick = bq + "verdict:" + bq + " 가 " + " 이나 ".join(bq + d + bq for d in defects) + " 인 unit 마다 한 줄"
print(f"ROUTE_PICKS_DEFECTS_ONLY:{1 if (r and defects and pick in r) else 0}")
print(f"ROUTE_NOT_NON_GREEN:{1 if (r and ('STILL_GREEN' + bq + ' 이 아닌') not in r) else 0}")
print(f"ROUTE_NO_BLOCKING_GATE:{1 if (r and 'blocking: 0' not in r and '막는 지적이 함께 있어도 싣는다' in r) else 0}")
print(f"ROUTE_FOUND:{1 if r is not None else 0}")
print(f"ROUTE_HAS_DIFFERENTIAL:{1 if (r and '차등' in r) else 0}")
print(f"ROUTE_HAS_DEFECT_FLAG:{1 if (r and 'confirmed_product_defect: true' in r) else 0}")
print(f"ROUTE_HAS_FIX_LINE:{1 if (r and '고칠 방법은 네가 그 unit 범위 안에서 한 줄로 쓴다' in r) else 0}")
print(f"ROUTE_NO_ASK:{1 if (r and 'AskUserQuestion' not in r and 'decision' not in r) else 0}")
PY
)
  assert_grep "$got" '^DISCLOSURE_FOUND:1$'    "resolution_disclosure 앵커를 찾았다"
  assert_grep "$got" '^DISCLOSURE_VERBATIM:1$' "그 줄 자신이 verbatim/그대로 지시를 담는다(그 지시를 지우면 RED)"
  assert_grep "$got" '^ATTR_FOUND:1$'          "STILL_GREEN 앵커를 찾았다"
  assert_grep "$got" '^ATTR_NEGATED:1$'        "STILL_GREEN 바로 뒤에 「아닌」 부정이 있다(「인 것만」으로 뒤집으면 RED)"
  assert_grep "$got" '^ATTR_EXAMPLE:1$'        "non-green 예시로 NEW_REGRESSION 이 같은 구간에 있다"
  assert_grep "$got" '^ATTR_FLIPPED_TO_ONLY_GREEN:0$' "「STILL_GREEN 만/인 것만」(선택 반전)이 없다"
  assert_grep "$got" '^ROUTE_FOUND:1$'                "차등 결함의 고칠 목록 구간을 찾았다"
  assert_grep "$got" '^DEFECTS_READ:2$'               "전제: 차등 판정기의 결함 집합(DEFECTS)을 읽었다"
  assert_grep "$got" '^ROUTE_PICKS_DEFECTS_ONLY:1$'   "그 구간이 결함 집합(NEW_REGRESSION · NEW_TEST_RED)의 unit 만 싣는다"
  assert_grep "$got" '^ROUTE_NOT_NON_GREEN:1$'        "그 구간이 STILL_GREEN 이 아닌 unit 전부를 싣지 않는다(FIXED · NEW_TEST_GREEN 등은 결함이 아니다 — 위 양성 짝)"
  assert_grep "$got" '^ROUTE_NO_BLOCKING_GATE:1$'     "그 구간이 막는 지적이 있어도 차등 결함을 싣는다(blocking: 0 조건 없음)"
  assert_grep "$got" '^ROUTE_HAS_DIFFERENTIAL:1$'     "그 구간이 차등 테스트 기원임을 말한다"
  assert_grep "$got" '^ROUTE_HAS_DEFECT_FLAG:1$'      "그 구간이 confirmed_product_defect: true 를 싣는다"
  assert_grep "$got" '^ROUTE_HAS_FIX_LINE:1$'         "그 구간이 회귀 unit 마다 오케스트레이터가 고칠 방법 한 줄을 쓰라고 한다"
  assert_grep "$got" '^ROUTE_NO_ASK:1$'               "그 구간이 결정 도구로 새지 않는다"
  # 끝의 안내는 막는 지적 · 차등 결함이 있을 때만 — 두 절이 비면(clean · 제안만) 알리지 않는다
  local fv
  fv="$(awk '/^## Final verdict$/{f=1;next} f&&/^## /{exit} f' "$SKILL" | tr '\n' ' ')"
  assert_contains "$fv" '막는 지적이나 차등 defect 가 있으면' "Final verdict 의 끝의 안내는 막는 지적 · 차등 결함이 있을 때 한다"
  assert_contains "$fv" '고친 뒤 qg 를 다시 부른다는 것을 알린다 — 묻지 않는다.' "있으면 끝의 안내를 하고 묻지 않는다"
  assert_grep "$fv" '두 절이 모두 `\(없음\)` 이면[^.:]*알리지 않는다' "두 절이 모두 비면 Final verdict 의 끝의 안내를 하지 않는다"
}

case_one_pass_routing_has_no_cap() {
  # Step 4.5 의 「그다음」 은 판정이 무엇이든 e2e 로 가고 묻지 않는다. 상한(CAP) · 고정 상한 글자 ·
  # 결정 도구로 가는 라우팅이 없다.
  local got
  got=$(python3 - "$SKILL" "${MOVED_F[@]}" <<'PY'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
s45 = re.search(r'^### Step 4\.5 .*?(?=^##)', text, re.M | re.S)
lead_lines = [l for l in (s45.group(0) if s45 else "").splitlines() if "판정이 무엇이든" in l]
lead = any(re.search(r'판정이 무엇이든 본문의 .## e2e. 로 간다\.', l) and "묻지 않는다" in l
           for l in lead_lines)
print(f"LEAD_ONE_PASS:{1 if lead else 0}")
# 옛 고정 상한 글자(N=5 · N = 5 · N < 5 · N <5 · N <= 5 · N ≤ 5)와 상한 라우팅 글자가 본문 · 단계 파일 · 옮긴 스크립트에 남지 않는다 — 위 LEAD(본문만 본다)가 짝이다.
text = "\n".join(open(path, encoding="utf-8").read() for path in sys.argv[1:])
old_n5 = re.findall(r'(?<![A-Za-z_])N\s*(?:=|<=|<|≤)\s*5(?![0-9])', text)
print(f"OLD_N5_LITERAL:{len(old_n5)}")
cap_route = re.findall(r'N\s*(?:<|=)\s*CAP', text)
print(f"CAP_ROUTE:{len(cap_route)}")
PY
)
  assert_grep "$got" '^LEAD_ONE_PASS:1$'  "Step 4.5 절 안 한 줄이 판정이 무엇이든 e2e 로 가고 묻지 않는다고 말한다"
  assert_grep "$got" '^OLD_N5_LITERAL:0$' "고정 상한 글자(N=5 · N < 5)가 SKILL 과 옮긴 스크립트에 남지 않는다"
  assert_grep "$got" '^CAP_ROUTE:0$'      "상한 라우팅 글자(N < CAP · N = CAP)가 SKILL 과 옮긴 스크립트에 남지 않는다"
}


case_recritic_findings_stamp_agent_and_drop_confidence() {
  # findings.yaml 을 쓰는 자리(Step 3.5-1)가 agent 를 직접 찍고 confidence 를 옮기지 않는다고
  # 말한다. 합성기는 confidence 를 읽지 않으므로 옮겨도 판정은 안 바뀌지만, 옮기라는 옛 지시가
  # 남으면 모델이 리뷰어의 결론(점수)을 재비판자 쪽으로 흘린다.
  local body
  body="$(awk '/^### Step 3\.5 /{f=1;next} f&&/^### /{exit} f' "$SKILL")"
  assert_grep "$body" 'never trust an `agent:` a reviewer wrote' "Step 3.5 가 agent 를 직접 찍으라고 말한다"
  assert_grep "$body" 'Do not copy a `confidence:` field' "Step 3.5 가 confidence 를 옮기지 말라고 말한다"
  assert_not_grep "$(cat "$SKILL")"$'\n'"$MOVED_TEXT" '리뷰어가 낸 값을 그대로 옮긴다' "옛 confidence 보존 지시가 없다"
}


for c in case_every_synth_call_emits_verdict_and_angles case_blocking_angle_dispatches_are_fail_closed \
         case_reason_literals_are_closed_and_pinned case_angle_template_is_total \
         case_differential_runs_once_before_verdict \
         case_security_switch_is_not_certified_even_with_zero_findings \
         case_different_premise_absent_is_disclosed_not_blocked case_caller_reasons_reach_the_verdict \
         case_differential_kill_switch_env_name_is_pinned \
         case_differential_defect_goes_to_fix_list \
         case_one_pass_routing_has_no_cap \
         case_recritic_findings_stamp_agent_and_drop_confidence \
; do
  "$c"
done
finish

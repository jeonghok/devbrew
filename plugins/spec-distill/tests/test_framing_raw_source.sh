#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/templates/interview-seed-audit-template.md plugins/spec-distill/skills/context-build/references/seed-input.md plugins/spec-distill/skills/context-build/SKILL.md
#
# 원문이 받은 글자 그대로 남는 규약(raw-source canon)의 문면 락 — 옛 seed 길의 audit 템플릿의 `## 1` ·
# `## 2` 설명, seed 입력 규약의 «seed 는 모델이 줄인 글» 문장, 의도 맞추기 기록의 비밀값 가리기(걸음 2).
# `framing_fails` 는 실패한 항목 이름을 한 줄씩 낸다(빈 출력 = 통과). 항목마다 한 검사다.
# 변이 검사는 임시 사본을 같은 함수에 먹여 그 이름으로 실패하는지 본다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SK="$ROOT/plugins/spec-distill/skills/intent-sync/SKILL.md"
AT="$ROOT/plugins/spec-distill/templates/interview-seed-audit-template.md"
SI="$ROOT/plugins/spec-distill/skills/context-build/references/seed-input.md"
SCRIPTS="$ROOT/plugins/spec-distill/scripts"
if [ "${1:-}" = "--emit-scanned" ]; then
  for f in plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/templates/interview-seed-audit-template.md \
           plugins/spec-distill/skills/context-build/references/seed-input.md plugins/spec-distill/skills/context-build/SKILL.md; do
    echo "$f"
  done
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1

# 절 추출 — 시작 제목 줄부터 다음 `## ` 제목 앞까지.
sec() { awk -v h="$2" 'index($0,h)==1{f=1; next} /^## /{f=0} f' "$1"; }
has() { printf '%s\n' "$1" | grep -qF -- "$2"; }
# 줄 이음 — 줄바꿈과 뒤따르는 들여쓰기를 공백 하나로 바꾼다(문구가 줄에 걸쳐 감겨도 맞추려고).
join() { python3 -I -c 'import re,sys; sys.stdout.write(re.sub(r"\n[ \t]*", " ", sys.stdin.read()))'; }
# 소절 추출 — 시작 제목 줄부터 다음 `#` 제목 앞까지(제목 줄은 뺀다).
subsec() { awk -v h="$2" 'index($0,h)==1{f=1; next} /^#+ /{f=0} f' "$1"; }
# 문단 추출 — 그 글자가 든 첫 줄부터 다음 빈 줄 앞까지.
para() { awk -v h="$2" '!f&&index($0,h){f=1} f&&/^$/{exit} f' "$1"; }
# 펜스를 아는 절 추출 — 코드 펜스 안의 `## `(기록 꼴 예시의 `## 원문` 등)는 경계로 보지 않는다.
fsec() { awk -v h="$2" '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,h)==1)f=1} f' "$1"; }
# 추출 — 부른 쪽 함수의 local 에 담는다. 실제 파일은 아래 cache_real 이 한 번만 부른다.
# extract_at <감사 템플릿> → s1 · s2 · ld3(`## 3` 이은 글)
extract_at() {
  s1="$(sec "$1" '## 1. 원문')"; s2="$(sec "$1" '## 2. 질문 전체')"
  ld3="$(sec "$1" '## 3. 긴 초안' | join)"
}
# extract_si <seed-input> → sij(줄 이은 전문)
extract_si() { sij="$(join < "$1")"; }
# extract_sk <SKILL> → sec_s · sj · tok_rc(토큰 모양 집합 검사가 통과하면 0) · s2j(`## 걸음 2` 이은 글)
extract_sk() {
  local T0; T0="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"
  sec_s="$(subsec "$1" '### 비밀값 가리기 — 사용자의 말을 쓰기 전에')"
  sj="$(printf '%s\n' "$sec_s" | join)"
  # 토큰 모양 집합 — 새 절 == 인터뷰 본문 「Secret 기록 금지」 문단, 각 토큰이 호스트의 P21 정규식에 맞는다.
  printf '%s\n' "$sec_s" > "$T0/sec.txt"
  para "$ROOT/plugins/spec-distill/skills/context-build/SKILL.md" '**Secret 기록 금지**' > "$T0/iv.txt"
  python3 -I -c '
import re, sys
sys.path.insert(0, sys.argv[1])
import brief_body
pat = re.compile(r"<[A-Z]{2,}(:[^>]*)?>")
def toks(path):
    return set(m.group(0) for m in pat.finditer(open(path, encoding="utf-8").read()))
a, b = toks(sys.argv[2]), toks(sys.argv[3])
ok = bool(a) and a == b and all(brief_body.P21_PLACEHOLDER_RE.fullmatch(x.replace("...", "x")) for x in a)
sys.exit(0 if ok else 1)
' "$SCRIPTS" "$T0/sec.txt" "$T0/iv.txt" 2>/dev/null
  tok_rc=$?
  rm -rf "$T0"
  s2j="$(fsec "$1" '## 걸음 2 — 원문 남기기' | join)"
}

# framing_fails <SKILL> <감사 템플릿> <seed-input> — 실패한 항목 이름을 한 줄씩.
# 받은 경로가 실제 경로(SK · AT · SI)와 글자로 같으면 cache_real 의 값을 쓰고, 다르면(사본) 그 자리에서 뽑는다.
framing_fails() {
  local skill="$1" at="$2" si="$3" s1 s2
  local ld3 sij
  if [ "$at" = "$AT" ]; then
    s1="$R_s1"; s2="$R_s2"; ld3="$R_ld3"
  else
    extract_at "$at"
  fi
  has "$s1" 'token · key · credential 로 보이는 값은 쓰기 전에 가림 표시' || echo tpl_redaction
  has "$(printf '%s\n' "$s1" | join)" '라벨은 공백 없이 글자 · 숫자 · `.` · `_` · `-` 로 64자까지' || echo tpl_label_form
  {
    has "$s1" '`### 받은 글 — <갈래> · <준 이> · <날짜>[ · 라운드 <n> 의 답]`' &&
    has "$s1" '설명 문장을 따로 두지 않는다' &&
    has "$s1" '그 밖의 줄은 전부 받은 글자 그대로다' &&
    has "$s1" '`### ` 로 시작하는 줄은 저자가 쓴 구분 줄이라 읽되 사용자의 말이 아니다'
  } || echo tpl_separator
  has "$s1" '구분 줄과 받은 글 사이에는 빈 줄 하나를 둔다' || echo tpl_separator_blank
  # Ruling: 옛 문장 그대로 — 「  - 」(질문 아래 들여쓴 항목 자리) 와 닫는 「>」 를 다른 테스트가 물지 않는다
  {
    has "$s2" '  - 당신이 답한 것 (<라벨 | 적음 | 라벨 · 적음>): <고른 라벨 또는 적은 말 — one-line 을 거친 그대로, 답이 없으면 표시 없이 «(답 없음)»>' &&
    has "$s2" '`(라벨)`' && has "$s2" '`(적음)`' && has "$s2" '`(라벨 · 적음)`' &&
    has "$s2" '  - 내가 읽은 것: 「<풀이 문장>」 — <고름 | 고르지 않음>'
  } || echo tpl_answer_mark
  if [ "$si" = "$SI" ]; then sij="$R_sij"; else extract_si "$si"; fi
  # 아래 si1 변이는 seed_role 이 seed 입력 규약 쪽 문장을 무는지 보는 양성 대조다
  # Ruling: 옛 문장 그대로 — 「다음 단계에 넘기는」(seed 입력 규약 쪽 넘기는 곳) 을 다른 테스트가 물지 않는다
  {
    has "$(cat "$si")" '다음 단계에 넘기는, 모델이 줄인 글**이다. 사용자의 말은 seed 옆 기록 파일(audit)의 원자료다.' &&
    ! has "$sij" '사용자가 확정한 메시지' &&
    ! has "$sij" '그것이 이 세션의 최초 사용자 발화다'
  } || echo seed_role

  # --- intent-sync SKILL — 걸음 2 의 비밀값 가리기와 받은 답 블록 ---
  local sec_s sj p tok_rc s2j
  if [ "$skill" = "$SK" ]; then
    sec_s="$R_sec_s"; sj="$R_sj"; tok_rc="$R_tok_rc"; s2j="$R_s2j"
  else
    extract_sk "$skill"
  fi
  [ -n "$sec_s" ] || echo secret_section
  # 사용자의 말이 기록에 들어가는 길 — 문장과 두 자리. 한 자리를 지우면 그 자리의 항목이 실패한다.
  for p in '사용자의 말이 기록에 들어가는 길은 둘이다' '`## 원문` 절' '`받은 답:` 블록'; do
    has "$sj" "$p" || echo "secret_path:$p"
  done
  has "$sj" '어느 길이든 쓰기 **전에**' || echo secret_before_write
  has "$sj" '가린 값 자체는 보이지 않는다' || echo secret_value_hidden
  has "$sj" '`:` 뒤의 라벨은 공백 없이 글자 · 숫자 · `.` · `_` · `-` 로 64자까지다' || echo secret_label_form
  has "$sj" '가린 곳이 있으면 다음 글에서 몇 곳을 어떤 라벨로 가렸는지 알린다' || echo secret_report_line
  [ "$tok_rc" -eq 0 ] || echo secret_tokens
  has "$sj" '모델이 쓰는 줄(질문 · 추천 · 넘김 · 메모)에 사용자의 말을 옮길 때도 가린 글로 옮긴다' || echo secret_author_lines
  has "$ld3" '사용자의 말을 옮길 때는 가린 글로 옮긴다(`## 1. 원문` 과 같은 가림 표시).' || echo tpl_long_draft_redaction
  # 받은 답 블록 — 그 라운드에 사용자가 적은 글 전체를 질문별로 자르지 않고 싣는다(걸음 2 범위)
  { has "$s2j" '`받은 답:` 블록에는 그 라운드에 사용자가 적은 글 전체를 싣는다' && has "$s2j" '질문별로 잘라 옮기지 않는다'; } || echo typed_append
}

# 실제 파일 셋(AT · SI · SK)의 추출값 — 첫 framing_fails 앞에서 한 번 뽑아 R_* 전역에 둔다.
cache_real() {
  local s1 s2 ld3 sij sec_s sj tok_rc s2j
  extract_at "$AT"; extract_si "$SI"; extract_sk "$SK"
  R_s1="$s1"; R_s2="$s2"; R_ld3="$ld3"; R_sij="$sij"
  R_sec_s="$sec_s"; R_sj="$sj"; R_tok_rc="$tok_rc"; R_s2j="$s2j"
}
cache_real

# 실제 파일 — 빈 출력이면 통과.
FF="$(framing_fails "$SK" "$AT" "$SI")"
[ -z "$FF" ] && ok "framing_fails: 실제 파일 전 항목 통과" || no "framing_fails 실패 항목: $(printf '%s' "$FF" | tr '\n' ' ')"

# 변이 — 임시 사본에서 첫 출현만 바꿔 그 이름으로 실패하는지 본다(통과가 정답인 락의 이빨).
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; trap 'rm -rf "$T"' EXIT
mutate() { # <원본> <사본> <옛> <새> — 첫 출현만(새가 비면 삭제). 안 바뀌면 rc 1.
  python3 -I - "$1" "$2" "$3" "$4" <<'PY'
import sys
src, dst, old, new = sys.argv[1:5]
t = open(src, encoding="utf-8").read()
if old not in t:
    sys.exit(1)
open(dst, "w", encoding="utf-8").write(t.replace(old, new, 1))
PY
}
expect_fail() { # <항목> <at> <si>
  local want="$1" out; shift
  out="$(framing_fails "$SK" "$1" "$2")"
  if printf '%s\n' "$out" | grep -qxF "$want"; then ok "변이 → $want 로 실패"; else no "변이가 $want 로 실패하지 않았다(출력: $(printf '%s' "$out" | tr '\n' ' '))"; fi
}
mutate "$AT" "$T/at1.md" '쓰기 전에 가림 표시' '쓴 뒤 가림 표시' && expect_fail tpl_redaction "$T/at1.md" "$SI" || no "변이 준비 실패: tpl_redaction"
mutate "$AT" "$T/at2.md" '### 받은 글 — ' '### 받은글 — ' && expect_fail tpl_separator "$T/at2.md" "$SI" || no "변이 준비 실패: tpl_separator"
mutate "$AT" "$T/at6.md" '구분 줄과 받은 글 사이에는 빈 줄 하나를 둔다' '구분 줄 바로 다음 줄에 받은 글을 쓴다' && expect_fail tpl_separator_blank "$T/at6.md" "$SI" || no "변이 준비 실패: tpl_separator_blank"
mutate "$AT" "$T/at3.md" '`(라벨 · 적음)`' '' && expect_fail tpl_answer_mark "$T/at3.md" "$SI" || no "변이 준비 실패: tpl_answer_mark"
mutate "$SI" "$T/si1.md" '다음 단계에 넘기는, 모델이 줄인 글' '**Phase 0 에서 사용자가 확정한 메시지' && expect_fail seed_role "$AT" "$T/si1.md" || no "변이 준비 실패: seed_role"

# 옛 문구를 줄 둘에 걸쳐 되살리면 seed_role 이 잡아야 한다(줄 이음 — 줄 나눔으로 빠져나가지 못한다).
cp "$SI" "$T/si2.md" && printf '\n그것이 이 세션의\n최초 사용자 발화다\n' >> "$T/si2.md" && expect_fail seed_role "$AT" "$T/si2.md"

# SKILL 변이 — 사본을 SKILL 자리에 먹인다.
expect_fail_sk() { # <항목> <SKILL 사본>
  local want="$1" out
  out="$(framing_fails "$2" "$AT" "$SI")"
  if printf '%s\n' "$out" | grep -qxF "$want"; then ok "변이 → $want 로 실패"; else no "변이가 $want 로 실패하지 않았다(출력: $(printf '%s' "$out" | tr '\n' ' '))"; fi
}
mutate "$SK" "$T/sk2.md" '`<KEY:...>`' '`<KEYS:...>`' && expect_fail_sk secret_tokens "$T/sk2.md" || no "변이 준비 실패: secret_tokens"
mutate "$AT" "$T/at4.md" '라벨은 공백 없이 글자 · 숫자 · `.` · `_` · `-` 로 64자까지' '라벨은 아무 글자나' && expect_fail tpl_label_form "$T/at4.md" "$SI" || no "변이 준비 실패: tpl_label_form"
mutate "$SK" "$T/sk7.md" '`:` 뒤의 라벨은 공백 없이' '`:` 뒤의 라벨은 공백도 넣어' && expect_fail_sk secret_label_form "$T/sk7.md" || no "변이 준비 실패: secret_label_form"
mutate "$SK" "$T/sk10.md" '어느 길이든 쓰기 **전에**' '어느 길이든 쓴 **뒤에**' && expect_fail_sk secret_before_write "$T/sk10.md" || no "변이 준비 실패: secret_before_write"
mutate "$SK" "$T/sk11.md" '가린 값 자체는 보이지 않는다' '가린 값도 함께 보인다' && expect_fail_sk secret_value_hidden "$T/sk11.md" || no "변이 준비 실패: secret_value_hidden"
mutate "$AT" "$T/at5.md" '사용자의 말을 옮길 때는 가린 글로 옮긴다' '' && expect_fail tpl_long_draft_redaction "$T/at5.md" "$SI" || no "변이 준비 실패: tpl_long_draft_redaction"
# 새 글(걸음 2)에 맞춘 항목 — 그 글자를 바꾼 사본은 그 항목으로 실패한다
mutate "$SK" "$T/sk3.md" '기록에 들어가는 길은 둘이다' '기록에 들어가는 길은 하나다' && expect_fail_sk 'secret_path:사용자의 말이 기록에 들어가는 길은 둘이다' "$T/sk3.md" || no "변이 준비 실패: secret_path(문장)"
mutate "$SK" "$T/sk8.md" '`받은 답:` 블록. 어느 길이든' '어느 길이든' && expect_fail_sk 'secret_path:`받은 답:` 블록' "$T/sk8.md" || no "변이 준비 실패: secret_path(받은 답)"
mutate "$SK" "$T/sk9.md" '몇 곳을 어떤 라벨로 가렸는지 알린다' '가렸다고 알린다' && expect_fail_sk secret_report_line "$T/sk9.md" || no "변이 준비 실패: secret_report_line"
mutate "$SK" "$T/sk15.md" '모델이 쓰는 줄(질문 · 추천 · 넘김 · 메모)에' '모델이 쓰는 줄에' && expect_fail_sk secret_author_lines "$T/sk15.md" || no "변이 준비 실패: secret_author_lines"
mutate "$SK" "$T/sk4.md" ' 질문별로 잘라 옮기지 않는다.' '' && expect_fail_sk typed_append "$T/sk4.md" || no "변이 준비 실패: typed_append"
# 범위 대조 — 받은 답 문장을 걸음 2 밖(걸음 4 머리)으로 옮기면 파일에는 있어도 typed_append 로 실패한다
# (옮길 제목을 못 찾거나 사본을 못 만들면 삭제만 한 변이(sk4)와 같아지므로 「변이 준비 실패」 로 낸다)
python3 -I - "$SK" "$T/sk5.md" <<'PYEOF' && expect_fail_sk typed_append "$T/sk5.md" || no "변이 준비 실패: typed_append(범위)"
import sys
src, dst = sys.argv[1:3]
t = open(src, encoding="utf-8").read()
s = " 질문별로 잘라 옮기지 않는다."
h = "## 걸음 4 — 질문 라운드\n"
assert t.count(s) == 1
assert t.count(h) == 1
t = t.replace(s, "", 1).replace(h, h + "\n질문별로 잘라 옮기지 않는다.\n", 1)
assert t.count("질문별로 잘라 옮기지 않는다") == 1   # 양성 대조 — 사본에 옮긴 문장이 한 번 남는다
open(dst, "w", encoding="utf-8").write(t)
PYEOF

# 새로 쓰는 종류 글자(AC20) — seed audit 템플릿의 머리 type 은 새 글자다(템플릿 파일 이름은 그대로)
assert_eq "$(awk 'NR==1&&$0=="---"{f=1;next} f&&$0=="---"{exit} f&&/^type:/{print}' "$AT")" "type: intent-seed-audit" "seed audit 템플릿 머리: type: intent-seed-audit"

finish

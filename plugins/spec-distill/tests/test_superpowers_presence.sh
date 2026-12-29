#!/usr/bin/env bash
# superpowers 가 없을 때 · quality-gates 가 없을 때의 문면(AC22 · AC23).
#  · 리더 진입(`### 1.5 의존 확인`) — superpowers 가 없으면 알리고 멈춘다
#  · 인터뷰 끝(finishing-review.md B-1, 답은 finishing-close.md B-3) — superpowers 없음 갈래(brief 까지 만들고 알린 뒤 멈춤)가 그대로 · 있으면 B-2 로 간다
#  · 손 절차 머리 — superpowers 없으면 멈춤 · 걸음 5 — quality-gates 없음 문장
#  · spec-distill plugin.json 에 `dependencies` 키가 없다(음) — 양의 짝: dependencies.md 의 superpowers 행
#  · skill · reference · README · 의존 목록이 check_deps.py 의 하위 명령으로 entry 하나만 부른다(음) — 양의 짝: entry 호출
# 정적 락이다 — 모델이 skill 목록으로 superpowers 를 실제로 가려내는지는 재지 못한다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_superpowers_presence.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd -P)"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
SD="$ROOT/plugins/spec-distill"
EC="$SD/skills/epic-conductor/SKILL.md"
FIN="$SD/skills/context-build/references/finishing.md"
FIN_R="$SD/skills/context-build/references/finishing-review.md"; FIN_C="$SD/skills/context-build/references/finishing-close.md"
CD="$SD/references/conducting.md"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
README="$SD/README.md"

TMP="$(mktemp -d "${TMPDIR:-/tmp}/sppresence.XXXXXX")" || exit 1
[ -n "$TMP" ] && [ -d "$TMP" ] || exit 1
TMP="$(cd "$TMP" && pwd -P)" || exit 1
case "$TMP" in /*/sppresence.*) ;; *) echo "임시 폴더 경로가 이상하다: $TMP" >&2; exit 1 ;; esac
trap 'rm -rf "$TMP"' EXIT

NEED='superpowers 가 필요하다는 것'
QG_ABSENT='품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다'
QG_POINT='품질 게이트가 설치돼 있지 않을 때는 `qg-review.md` 의 `## 호출 줄` 대로 한다'

# section <파일> <제목 줄 ERE> <끝 줄 ERE> — 제목 줄부터 끝 줄 앞까지(제목 포함, 끝 제외)
section() {
  awk -v s="$2" -v e="$3" 'f && $0 ~ e {exit} $0 ~ s {f=1} f' "$1"
}

for f in "$EC" "$FIN" "$FIN_R" "$FIN_C" "$CD" "$README"; do
  [ -f "$f" ] && ok "읽는다: ${f#$ROOT/}" || no "없다: ${f#$ROOT/}"
done

# ── 1. 리더 진입 — superpowers 가 없으면 멈춘다 ─────────────────
E15="$(section "$EC" '^### 1\.5 의존 확인$' '^##+ ')"
[ -n "$E15" ] && ok "epic-conductor: 「### 1.5 의존 확인」 절을 읽었다" || no "epic-conductor: 「### 1.5 의존 확인」 절이 없다"
stopline="$(printf '%s\n' "$E15" | grep -F -- "$NEED" | head -1)"
assert_contains "$stopline" "$NEED" "epic-conductor 1.5: superpowers 가 없으면 필요하다는 것을 알린다"
# Ruling: 「`/plugin` 에서」 — 사용자가 설치하는 자리
assert_contains "$stopline" '`/plugin` 에서 설치한 뒤 다시 부르라는 것' "epic-conductor 1.5: /plugin 에서 설치한 뒤 다시 부르라고 알린다"
assert_contains "$stopline" "알리고 멈춘다" "epic-conductor 1.5: 알리고 멈춘다"
assert_contains "$stopline" "skill 목록" "epic-conductor 1.5: 있는지는 skill 목록으로 가린다"
assert_not_contains "$(cat "$EC")" "[devbrew-deps] 멈춤 — superpowers" "epic-conductor: superpowers 멈춤을 스크립트 머리로 쓰는 줄이 없다"
okrow="$(printf '%s\n' "$E15" | grep -E '^\| rc 0 ' | head -1)"
assert_contains "$okrow" "superpowers" "epic-conductor 1.5: 의존 확인 rc 0 다음이 superpowers 확인이다(바로 2 로 가지 않는다)"

# ── 2. 인터뷰 끝 — superpowers 없음 갈래(B-1)는 그대로 · 있으면 B-2 로 간다 ──────
B1="$(section "$FIN_R" '^#### B-1 — superpowers 가용성 분기$' '^#### B-2 ')"
[ -n "$B1" ] && ok "finishing-review.md: B-1 절을 읽었다" || no "finishing-review.md: B-1 절이 없다"
# 그 질문의 답을 처리하는 글은 finishing-close.md 의 한 불릿이다 — 묻는 글과 이어 읽는다
B1A="$(section "$FIN_C" '^- [*][*]superpowers 가 없을 때의 끝 질문[*][*]' '^- [*][*]나눈 일 ①')"
[ -n "$B1A" ] && ok "finishing-close.md: B-1 의 답을 처리하는 불릿을 읽었다" || no "finishing-close.md: B-1 의 답을 처리하는 불릿이 없다"
B1="$B1
$B1A"
absent="$(printf '%s\n' "$B1" | grep -F -- '- **superpowers 부재 시**' | head -1)"
assert_contains "$absent" "**선택지 셋의 따로 된 끝 질문**을 띄운다" "F4 AC10: superpowers 가 없으면 끝 질문을 띄운다"
assert_contains "$absent" "공통 계약(\`proceed-gate.md\` Step B)의 질문이 아니다" "F4 AC10: 그 질문은 공통 계약의 질문이 아니다"
assert_contains "$absent" "crash·spec-mode fallback **금지**" "finishing-review.md B-1: crash · spec-mode fallback 금지는 그대로다"
# Ruling: 「B-S」 는 옛 문장 그대로 — 조건 「건너뛴 것을 하라는 말이면」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「「확정 목록 수정」 은 (두 번 고친 뒤의 주어)」 · 「하나짜리 일은 끝에」 · 「고친 뒤에는」 · 「기타 칸에 「여기서 계속」 이 적히면 하나짜리 일은」 · 「나눈 일의 기타 칸은」 을 다른 테스트가 물지 않는다
# Ruling: 「나눈 일은 이 선택지 대신」 뒤의 「「확정하고 이어서 로드맵 잡기」 를 띄운다」 는 test_decompose_surface.sh 의 「B-1(AC5)」 단언이 문다
for lit in '갈래는 「확정하고 끝낸다」 · 「확정 목록 수정」 · 「brief만 종료」 셋이고' \
           '「확정하고 끝낸다」 는 PR 을 열지 않는다. 「확정 목록 수정」 은 두 번 고친 뒤에는 계속할지 묻는다(B-0 의 재제시 상한).' \
           '(리뷰 게이트 결과 · 남은 항목 · 경고 · 건너뛴 것)을 같은 규칙으로 알린다' \
           '질문에서는 경고와 전문 파일의 경로(쓰지 못했으면 그 사유)를 B-2 의 본문 규칙대로 알린다' \
           '경고(경고도 건너뛴 것도 없으면 「경고 없음」 이나 「이상 없음」) · 건너뛴 것이 있으면 그 수 · 전문 파일의 경로(쓰지 못했으면 그 사유) · superpowers 가 없어 다음 단계로 넘기지 않는다는 것' \
           '커밋 펜스(`context-commit`) → 여기서 멈춘다. 하나짜리 일은 끝에' \
           'superpowers 가 없어 다음 단계를 열지 못했다는 것과 설치한 뒤 새 세션에서 brief 줄로 잇는다는 것을 알리고' \
           '나눈 일은 이 선택지 대신' \
           '고친 뒤에는 B-2 가 아니라 이 끝 질문을 다시 띄운다' \
           '기타 칸에 「여기서 계속」 이 적히면 하나짜리 일은 superpowers 가 없어 이어 갈 다음 단계가 없다는 것을 알리고 같은 질문을 다시 띄운다.' \
           '나눈 일의 기타 칸은 아래 「나눈 일 — 기타 칸」 을 따른다' \
           '건너뛴 것을 하라는 말이면 `finishing-review.md` 의 B-S 로 간다.'; do
  assert_contains "$B1" "$lit" "F4 AC10: B-1 «${lit}»"
done
# 나눈 일의 superpowers 없는 끝 질문 — 함께 알리는 것과 갈래 이름이 맞고, 정본 넘김 표의 이어 가는 게이트로 센다
assert_contains "$B1" '이때는 다음 단계로 넘기지 않는다는 것 대신, superpowers 가 없어도 로드맵 잡기는 이어 간다는 것을 알린다' "나눈 일: superpowers 없는 끝 질문이 로드맵 잡기는 이어 간다고 알린다"
assert_contains "$absent" '나눈 일이면 「확정하고 끝낸다」 대신 「확정하고 이어서 로드맵 잡기」 를 두어 정본 넘김 표의 이어 가는 게이트(나눈 일 행)다' "나눈 일: superpowers 없는 끝 질문은 정본 넘김 표의 이어 가는 게이트다"
DEPS_SP="$(grep -E '^\| superpowers \|' "$SD/dependencies.md")"
assert_contains "$DEPS_SP" '나눈 일이면 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다' "dependencies.md 없을 때 칸: 나눈 일은 같은 턴에 로드맵 잡기"
assert_not_contains "$DEPS_SP" '나눈 일이면 로드맵 잡기 줄을 낸다' "dependencies.md 없을 때 칸: 옛 「로드맵 잡기 줄을 낸다」 가 없다(양성 짝: 위 단언)"
assert_not_contains "$(cat "$FIN" "$FIN_R" "$FIN_C")" 'superpowers 가 없어 여기서 멈춘다' "F4 AC10: 옛 멈춤 안내가 없다(양성 짝: 위 단언)"
avail_line="$(printf '%s\n' "$B1" | grep -F -- '- **superpowers 가용 시**' | head -1)"
assert_eq "$avail_line" "- **superpowers 가용 시**: B-2 proceed 게이트 제시." "finishing-review.md B-1: superpowers 가 있으면 B-2 게이트로 간다"

# ── 3. 손 절차 머리 · 걸음 5 ─────────────────────────────────────────────────
MAN_HEAD="$(section "$(cd_manual_file)" '^## 손으로 따르는 절차$' '^1\. \*\*')"
[ -n "$MAN_HEAD" ] && ok "conducting.md: 손 절차 머리를 읽었다" || no "conducting.md: 손 절차 머리가 없다"
mline="$(printf '%s\n' "$MAN_HEAD" | grep -F -- "$NEED" | head -1)"
assert_contains "$mline" "$NEED" "conducting.md 손 절차 머리: superpowers 가 없으면 필요하다는 것을 알린다"
# Ruling: 「`/plugin` 에서」 — 사용자가 설치하는 자리
assert_contains "$mline" '`/plugin` 에서 설치한 뒤 다시 부르라는 것' "conducting.md 손 절차 머리: /plugin 에서 설치한 뒤 다시 부르라고 알린다"
assert_contains "$mline" "알리고 멈춘다" "conducting.md 손 절차 머리: 알리고 멈춘다"
S5="$(section <(cd_loop) '^### 5\. 머지 전 확인$' '^##+ ')"
[ -n "$S5" ] && ok "conducting.md: 걸음 5 를 읽었다" || no "conducting.md: 걸음 5 가 없다"
qline="$(printf '%s\n' "$S5" | grep -F -- "$QG_POINT" | head -1)"
assert_contains "$qline" "$QG_POINT" "conducting.md 걸음 5: quality-gates 가 없을 때는 qg-review.md 의 호출 줄을 가리킨다"
assert_not_contains "$(cd_all)" "$QG_ABSENT" "conducting.md 음성: 설치 안 됨 규칙을 따로 두지 않는다(양성 짝: 호출 줄 가리킴 · qg-review.md 의 그 문장)"
QR="$SD/skills/epic-conductor/references/qg-review.md"
QCALL="$(section "$QR" '^## 호출 줄$' '^## 자리$')"
[ -n "$QCALL" ] && ok "qg-review.md: 호출 줄 절을 읽었다" || no "qg-review.md: 호출 줄 절이 없다 — 아래 단언이 공허하다"
rline="$(printf '%s\n' "$QCALL" | grep -F -- "$QG_ABSENT" | head -1)"
assert_contains "$rline" "$QG_ABSENT" "qg-review.md 호출 줄: quality-gates 가 없을 때 알릴 문장"
assert_contains "$rline" "건너뛴다" "qg-review.md 호출 줄: 알리고 건너뛴다"
assert_not_contains "$rline" "멈춘다" "qg-review.md 호출 줄: quality-gates 가 없다고 멈추지 않는다"

# ── 4. README Prerequisites ─────────────────────────────────────────────────
PRE="$(section "$README" '^## Prerequisites$' '^## ')"
spl="$(printf '%s\n' "$PRE" | grep -F -- '- **superpowers**' | head -1)"
assert_contains "$spl" "리더" "README Prerequisites: superpowers 줄이 리더 흐름을 말한다"
assert_contains "$spl" "진입에서 멈춘다" "README Prerequisites: superpowers 가 없으면 리더 흐름은 진입에서 멈춘다"
qgl="$(printf '%s\n' "$PRE" | grep -F -- '- **quality-gates**' | head -1)"
assert_contains "$qgl" "$QG_ABSENT" "README Prerequisites: quality-gates 가 없을 때의 문장"

# ── 5. plugin.json 에 dependencies 키가 없다(음) · dependencies.md 에 superpowers 행(양) ──
pj="$(python3 -I -c 'import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
print(d.get("name", ""))
print("has-dependencies" if "dependencies" in d else "no-dependencies")' "$SD/.claude-plugin/plugin.json" 2>&1)"
assert_eq "$(printf '%s\n' "$pj" | sed -n 1p)" "spec-distill" "plugin.json 을 읽었다(이름 spec-distill)"
assert_eq "$(printf '%s\n' "$pj" | sed -n 2p)" "no-dependencies" "plugin.json 에 dependencies 키가 없다 — 없으면 플러그인 전체가 꺼진다"
sprow="$(grep -E '^\| superpowers \|' "$SD/dependencies.md")"
assert_contains "$sprow" "진입에서 멈춘다" "dependencies.md: superpowers 행의 없을 때 칸이 리더 흐름의 멈춤을 말한다"

# ── 6. check_deps.py 하위 명령은 entry 하나만 부른다(음) · entry 호출(양) ──
CORPUS="$TMP/corpus.txt"
{ find "$SD/skills" "$SD/references" "$SD/agents" -name '*.md' -type f; printf '%s\n' "$README" "$SD/dependencies.md"; } | sort > "$CORPUS"
assert_contains "$(cat "$CORPUS")" "$EC" "코퍼스가 epic-conductor SKILL.md 를 담는다"
assert_contains "$(cat "$CORPUS")" "$SD/agents/" "코퍼스가 agent 문서를 담는다"
calls="$(while IFS= read -r f; do grep -ohE 'check_deps\.py"? [a-z-]+' "$f"; done < "$CORPUS" | sed -E 's/^check_deps\.py"? //' | sort -u | tr '\n' ' ')"
assert_eq "$calls" "entry " "skill · reference · agent · README · 의존 목록이 부르는 check_deps.py 하위 명령은 entry 하나다"
assert_contains "$(grep -F 'check_deps.py" entry' "$EC")" '--need python,git,gh' "epic-conductor 1.5: entry 호출이 있다(양의 짝)"


finish

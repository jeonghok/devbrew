#!/usr/bin/env bash
# guards: plugins/*/scripts/*.py tools/adjudication/check_wiring.py tools/adjudication/cite.py shared/tests/fixtures/adjudication/run_wiring_scan.py shared/tests/fixtures/adjudication/run_wiring_probe.py shared/tests/fixtures/adjudication/run_wiring_absorb.py
#
# 판정기 자신(`tools/adjudication/check_wiring.py`)과 그것을 «부르는» 러너
# `fixtures/adjudication/run_wiring_scan.py`·`run_wiring_probe.py` 도 이 락의
# `# guards:` 에 든다 — 없으면 판정기나 러너를 약화시켜도 그 사실을 잡는 락이
# 선택되지 않는다. 도출은 열거가 아니라 import · 실행이다: 이 락이 실행하는 두
# 러너가 `from check_wiring import ...` 를 쓰고, 다른 락은 이 러너를 안 부르므로
# 여기가 유일한 소비자다.
#
# 버리는 분기가 자기 처분을 부르는지 검사한다.
#
# 대상은 «파일의 모든 for 문»이다. 「처분 호출이 있는 함수」로 좁히면 전혀
# 배선되지 않은 버리기가 영원히 안 보인다 — 모집단이 피검자 손에 들어간다.
#
# 컴프리헨션은 요구 대상이 아니다(표현식에 문장을 못 넣는다). 대신 개수를
# baseline 으로 못 박는다 — 버리기를 그 형태로 옮기는 우회가 조용하지 않게.
#
# 이 락은 처분의 «유무»를 재고 «종류」는 재지 않는다. reject 를 accept 로
# 바꾸면 통과한다 — 종류의 정합은 소비자마다 자기 처분 행렬 테스트가 잰다:
# `quality-gates/tests/test_synthesize_disposition.sh`(synthesize_findings.py) ·
# `quality-gates/tests/test_synthesize_artifact_findings.sh` ·
# `shared/tests/test_docreview_route.sh`(docreview_route.py).
# 단일 락을 지목하면 그 하나가 덮지 않는 나머지 소비자가 조용해진다.
#
# **모집단의 범위 — 「모든 자리」가 아니다.** 이 락(과 L2)이 겨누는 것은
# `Ledger` 를 import 하는 `.py` 소비자와 `consumer=<.py 경로>` 앵커뿐이다.
# 실측: `plugins/*/{skills,commands,agents}/**.md` 의 처분 앵커 17 개 중
# `consumer=` 가 `.py` 경로인 것은 **6**, 나머지 11 은 `human` 6 · `orchestrator`
# 5 로 이 락 «밖»이다(65%). 그 11 에 대한 집행은 `test_dispatch_disposition.sh`
# 축 C 의 `disclosure=` 리터럴 실재뿐이고, 그 축은 채널 «이름»의 실재까지만
# 재고 그 채널이 실제로 읽히는지는 못 잰다(CLAUDE.md 가 그 한계를 규정한다).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
. "$HERE/assert.sh"
REPO_ROOT="$(cd "$HERE/../.." && pwd)"

TMPD="$(mktemp -d "${TMPDIR:-/tmp}/adjwire.XXXXXX")" || exit 1
trap 'rm -rf "$TMPD"' EXIT

# 모집단(㉮) 계산을 먼저 한다 — probe 절보다 앞이다. `--emit-scanned` 가
# probe(판정기 자기 검증용 fixture, 실제 코퍼스와 무관)까지 돌 필요가 없게
# 하기 위해서다. `$SCAN` 은 여기서 «한 번» 계산되고, emit 경로와 본 검사
# 경로가 이 같은 변수를 그대로 재사용한다 — 두 번 계산하면 낸 것과 읽은
# 것이 갈린다.
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/fixtures/adjudication/run_wiring_scan.py" \
  "$REPO_ROOT" > "$TMPD/scan.txt" 2>&1
SCAN="$(cat "$TMPD/scan.txt")"

# `--emit-scanned` — test_guards_coverage_bidirectional.sh 가 읽는다. 진단
# note 를 찍기 «전에» 끊는다 — 안 그러면 그 노이즈 줄까지 "스캔된 경로"로
# 오인돼 커버리지 판정이 오염된다.
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' "$SCAN" | sed -n 's/^  CONSUMER //p'
  printf '%s\n' "tools/adjudication/check_wiring.py"
  printf '%s\n' "tools/adjudication/cite.py"
  printf '%s\n' "shared/tests/fixtures/adjudication/run_wiring_scan.py"
  printf '%s\n' "shared/tests/fixtures/adjudication/run_wiring_probe.py"
  printf '%s\n' "shared/tests/fixtures/adjudication/run_wiring_absorb.py"
  exit 0
fi

note "── 판정기 자체 (fixture) — 락이 죽었나와 판정기가 죽었나를 가른다"
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/fixtures/adjudication/run_wiring_probe.py" \
  "$REPO_ROOT" > "$TMPD/probe.txt" 2>&1
PROBE="$(cat "$TMPD/probe.txt")"
assert_contains "$PROBE" "bad=1"      "무방비 continue 를 잡는다"
assert_contains "$PROBE" "good=0"     "같은 분기의 처분 호출을 통과시킨다"
assert_contains "$PROBE" "farguard=1" "다른 분기의 처분 호출로 만족되지 않는다 (fail-open 회귀)"
assert_contains "$PROBE" "nested_if=1" \
  "바깥 분기의 처분 호출로 만족되지 않는다 — 안쪽을 «길이»가 아니라 포함 관계로 고른다"
assert_contains "$PROBE" "nested_loop_rows=1" \
  "중첩 루프 안의 한 문장을 한 번만 센다 (이중 계상 회귀 — M8 의 면제 크기를 부풀린다)"
assert_contains "$PROBE" "except_guard=0" \
  "같은 except 본문의 처분 호출을 통과시킨다 — 분기 컨테이너는 If 뿐 아니라 Try/except 다"
assert_contains "$PROBE" "while_boundary_rows=0" \
  "while 안의 버리는 분기를 바깥 for 의 인구로 잘못 귀속하지 않는다 (while 경계 회귀)"
# 이름으로 부르는 처분 호출 — 원장으로 넘기는 이름만 처분이다. 줄 전체로 센다(`=1` 이 `=10` 을 받지 않게).
assert_eq "$(printf '%s\n' "$PROBE" | grep -cx 'name_forwarder=0')" "1" \
  "양성: 원장으로 넘기는 이름(ev)의 처분 호출은 같은 분기를 처분으로 만족시킨다"
assert_eq "$(printf '%s\n' "$PROBE" | grep -cx 'name_other=1')" "1" \
  "음성: print(\"hold\", x) 처럼 처분 이름 글자만 넘긴 무관한 함수는 처분이 아니다"
assert_eq "$(printf '%s\n' "$PROBE" | grep -cx 'name_other2=1')" "1" \
  "음성: 전달자 목록 밖 이름(note(\"absorbed\", x))도 처분이 아니다 — print 하나만 막는 거부 목록이 아니다"

note "── 모집단 도출 (㉮) — 두 경로를 따로 기록한다"
note "$SCAN"

n_union="$(printf '%s\n' "$SCAN"  | sed -n 's/^union=//p')"

# 0 은 통과가 아니라 실패다 — 도출이 깨지면 이 락 전체가 vacuous 해진다.
if [ "${n_union:-0}" -gt 0 ] 2>/dev/null; then
  ok "㉮ 도출 $n_union 개 (0 이 아니다 — 락이 vacuous 하지 않다)"
else
  no "㉮ 도출이 0 이다 — glob 이나 앵커 스캔이 깨졌다. 이 락의 모든 단언이 공허하다"
fi
# 개수만 비교하면 대리지표다 — 한 파일이 import 에서 빠지고 «무관한» 다른
# 파일이 anchor 에 들어오면 개수는 같아 그대로 통과한다(이 브랜치가 계속
# 잡아낸 결함 모양). 집합으로 비교한다. `_missing_from A B` = A 의 원소 중
# B 에 없는 것들, 줄 단위(공백 항목은 버린다).
_missing_from() {
  comm -23 <(printf '%s\n' "$1" | sed '/^$/d' | sort -u) \
           <(printf '%s\n' "$2" | sed '/^$/d' | sort -u)
}

IMPORT_LIST="$(printf '%s\n' "$SCAN" | sed -n 's/^  IMPORT //p')"
ANCHOR_LIST="$(printf '%s\n' "$SCAN" | sed -n 's/^  ANCHOR //p')"
TERMINAL_LIST="$(printf '%s\n' "$SCAN" | sed -n 's/^  TERMINAL //p')"

# 단언 1 — ANCHOR ⊆ IMPORT, 예외 없음. dispatch 자리가 「이 파일이
# 회계한다」고 consumer= 로 선언했는데 그 파일이 원장을 import 조차 안 하면
# 그건 거짓 선언이다.
anchor_orphans="$(_missing_from "$ANCHOR_LIST" "$IMPORT_LIST")"
if [ -z "$anchor_orphans" ]; then
  ok "ANCHOR ⊆ IMPORT — consumer= 로 불린 파일은 전부 실제로 원장을 import 한다"
else
  no "ANCHOR ⊆ IMPORT 위반 — consumer= 로 불렸으나 import 하지 않는(거짓 선언) 경로가 있다"
  printf '%s\n' "$anchor_orphans" | while IFS= read -r l; do
    note "      거짓 선언: $l"
  done
fi

# 단언 2 — (IMPORT \ ANCHOR) ⊆ TERMINAL_CONSUMERS. import 하는데 앵커가
# 없는 파일은 전부 check_wiring.TERMINAL_CONSUMERS 에 사유와 함께 등재돼
# 있어야 한다 — 등재되지 않은 것은 「왜 앵커가 없는지 아무도 설명하지
# 않은 소비자」다.
import_minus_anchor="$(_missing_from "$IMPORT_LIST" "$ANCHOR_LIST")"
unlisted_terminal="$(_missing_from "$import_minus_anchor" "$TERMINAL_LIST")"
if [ -z "$unlisted_terminal" ]; then
  ok "(IMPORT \\ ANCHOR) ⊆ TERMINAL_CONSUMERS — 앵커 없는 import 전부가 종단 소비자로 등재돼 있다"
else
  no "(IMPORT \\ ANCHOR) ⊆ TERMINAL_CONSUMERS 위반 — 앵커도 없고 종단 소비자로도 등재 안 된 경로가 있다"
  printf '%s\n' "$unlisted_terminal" | while IFS= read -r l; do
    note "      미등재: $l"
  done
fi

note "── TERMINAL_CONSUMERS — 각 항목이 사유를 갖는다"
term_uncited="$(printf '%s\n' "$SCAN" | sed -n 's/^terminal_uncited=//p')"
term_n="$(printf '%s\n' "$SCAN" | sed -n 's/^terminal_total=//p')"
assert_eq "$term_uncited" "0" "사유 없는 TERMINAL_CONSUMERS 항목 0 (사유 없는 등재는 그냥 구멍이다)"
note "      TERMINAL_CONSUMERS 크기: $term_n"

note "── 배선 — 미배선 자리 0"
unwired="$(printf '%s\n' "$SCAN" | sed -n 's/^unwired=//p')"
assert_eq "$unwired" "0" "버리는 분기 전부가 같은 분기에 처분 호출을 갖는다"
printf '%s\n' "$SCAN" | sed -n 's/^  UNWIRED //p' | while IFS= read -r l; do
  note "      미배선: $l"
done

note "── 면제 — 각 항목이 C6 조건 «번호»와 최소 분량을 갖는다"
uncited="$(printf '%s\n' "$SCAN" | sed -n 's/^exempt_uncited=//p')"
exempt_n="$(printf '%s\n' "$SCAN" | sed -n 's/^exempt_total=//p')"
exempt_base="$(printf '%s\n' "$SCAN" | sed -n 's/^exempt_baseline=//p')"
assert_eq "$uncited" "0" "실질 없는 면제 사유 0 (C6(1)/C6(2) 번호 + 본문 40자 — 리터럴 \"C6\" 두 글자로는 만족되지 않는다)"

# 면제 «크기»의 기계 축. 이전엔 note 로만 냈다 — 컴프리헨션에는 하드 baseline
# 이 있는데 면제에는 없어서, 배선을 면제로 갈아 끼우는 우회가 조용했다.
if [ "${exempt_n:-0}" -le "${exempt_base:-0}" ] 2>/dev/null; then
  ok "면제 목록 $exempt_n <= baseline $exempt_base"
else
  no "면제 목록이 $exempt_n 로 늘었다 (baseline $exempt_base) — 배선이 면제로 옮겨갔을 수 있다. 늘린 커밋이 check_wiring.EXEMPT_BASELINE 을 올리고 이유를 적어라"
fi

note "── 면제 키의 신선도 — 키가 «자기가 면제한 그 분기»를 가리키는가"
# 키는 (경로, 정체) 다. 정체 = kind·func·guard(분기 조건 원문)·둘러싼 for 의 글자.
# 줄 번호가 없어 위에 코드가 늘어도 키가 그대로고, 조건만 바뀌면 여기서 어긋난다.
exempt_stale="$(printf '%s\n' "$SCAN" | sed -n 's/^exempt_stale=//p')"
assert_eq "$exempt_stale" "0" "모든 면제 키가 현재 트리의 «같은 정체»의 버리는 분기를 가리킨다"
printf '%s\n' "$SCAN" | sed -n 's/^  STALE_EXEMPT //p' | while IFS= read -r l; do
  note "      낡은 면제: $l"
done
# 정체가 겹치는 두 행은 키가 자리를 가르지 못한다 — 면제 여부와 무관하게 RED.
dup_n="$(printf '%s\n' "$SCAN" | sed -n 's/^duplicate_identity=//p')"
assert_eq "$dup_n" "0" "정체가 겹치는 버리는 분기 0 (모든 행이 서로 다른 키를 갖는다)"
printf '%s\n' "$SCAN" | sed -n 's/^  DUPLICATE_IDENTITY //p' | while IFS= read -r l; do
  note "      겹친 정체: $l"
done

note "── 면제 키 — 사본 레포에서 피검자를 고쳐 본다 (AC25)"
# 사본은 커밋된 트리다 — 작업 트리에서 HEAD 와 다른 추적 파일을 덮어써 지금 트리를 잰다.
# 피검자는 심볼릭 링크로 배포된다 — 쓰기는 `>`·open() 으로 링크를 따라 대상에 한다.
_kv() { printf '%s\n' "$1" | sed -n "s/^$2=//p"; }
CLONE="$TMPD/clone"
SUBJECT_REL="plugins/quality-gates/scripts/docreview_route.py"
clone_ok=0
if git clone -q --no-local --depth 1 "$REPO_ROOT" "$CLONE" > "$TMPD/clone.err" 2>&1; then
  git -C "$REPO_ROOT" diff --name-only HEAD > "$TMPD/dirty.txt"
  while IFS= read -r p; do
    [ -n "$p" ] && [ -f "$REPO_ROOT/$p" ] && [ -e "$CLONE/$p" ] \
      && cat "$REPO_ROOT/$p" > "$CLONE/$p"
  done < "$TMPD/dirty.txt"
  cat "$CLONE/$SUBJECT_REL" > "$TMPD/subject.orig" && clone_ok=1
fi

_subject_reset() { cat "$TMPD/subject.orig" > "$CLONE/$SUBJECT_REL"; }
_clone_scan() {
  PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/fixtures/adjudication/run_wiring_scan.py" \
    "$CLONE" > "$TMPD/cscan.txt" 2>&1
  cat "$TMPD/cscan.txt"
}
# _edit_subject <insert|guard|dup> — 사본의 피검자를 한 가지 방식으로 고친다.
_edit_subject() {
  PYTHONDONTWRITEBYTECODE=1 python3 -I - "$CLONE/$SUBJECT_REL" "$1" <<'PY'
import ast
import sys

path, mode = sys.argv[1], sys.argv[2]
with open(path, encoding="utf-8") as fh:
    src = fh.read()
lines = src.splitlines(True)
if mode == "insert":
    i = next(k for k, line in enumerate(lines) if line.startswith("import "))
    lines[i + 1:i + 1] = ["# inserted %d\n" % k for k in range(10)]
elif mode == "guard":
    old = "        if not live:\n"
    if src.count(old) != 1:
        sys.exit("guard text count %d" % src.count(old))
    lines = src.replace(old, "        if not live or False:\n").splitlines(True)
elif mode == "dup":
    fn = next(n for n in ast.walk(ast.parse(src))
              if isinstance(n, ast.FunctionDef) and n.name == "_permit_covers")
    loop = next(n for n in fn.body if isinstance(n, ast.For))
    lines[loop.end_lineno:loop.end_lineno] = lines[loop.lineno - 1:loop.end_lineno]
else:
    sys.exit("unknown mode " + mode)
with open(path, "w", encoding="utf-8") as fh:
    fh.write("".join(lines))
PY
}

case_clone_baseline() {
  local out
  _subject_reset
  out="$(_clone_scan)"
  # 양성 대조 — 고치기 전 사본이 GREEN 이어야 아래 RED 가 고친 탓이다.
  assert_eq "$(_kv "$out" exempt_stale)" "0" "사본 양성 대조 — 고치기 전 exempt_stale=0"
  assert_eq "$(_kv "$out" unwired)" "0" "사본 양성 대조 — 고치기 전 unwired=0"
  assert_eq "$(_kv "$out" duplicate_identity)" "0" "사본 양성 대조 — 고치기 전 duplicate_identity=0"
}

case_exempt_survives_insertion() {
  local before after out
  _subject_reset
  before="$(wc -l < "$CLONE/$SUBJECT_REL")"
  if ! _edit_subject insert; then no "사본 편집 실패 (insert)"; return; fi
  after="$(wc -l < "$CLONE/$SUBJECT_REL")"
  assert_eq "$((after - before))" "10" "양성 대조 — 면제한 분기들 위에 줄 열 개가 실제로 들어갔다"
  out="$(_clone_scan)"
  assert_eq "$(_kv "$out" exempt_stale)" "0" "면제한 분기 위에 줄을 더해도 면제 키가 낡지 않는다 (줄 번호 없는 키)"
  assert_eq "$(_kv "$out" unwired)" "0" "면제한 분기 위에 줄을 더해도 미배선이 생기지 않는다"
}

case_exempt_guard_change_red() {
  local out
  _subject_reset
  if ! _edit_subject guard; then no "사본 편집 실패 (guard)"; return; fi
  out="$(_clone_scan)"
  assert_eq "$(_kv "$out" exempt_stale)" "1" "가드 글자를 바꾸면 그 면제 키 하나가 낡는다"
  assert_contains "$out" "STALE_EXEMPT ${SUBJECT_REL} continue in _absorb_same_as @ if not live ~ for " \
    "낡은 키를 줄 번호 없이 정체로 이름 댄다"
  assert_eq "$(_kv "$out" unwired)" "1" "가드를 바꾼 같은 행이 미배선으로 다시 나온다 (면제를 상속하지 못한다)"
  assert_contains "$out" "_absorb_same_as @ if not live or False" "미배선 행이 바뀐 가드를 가리킨다"
}

case_duplicate_identity_red() {
  local esc rer out
  # 정적 — 면제 키 꼴과 형제(escalated · reraise 예약) 짝.
  assert_eq "$(_kv "$SCAN" exempt_key_bad_shape)" "0" \
    "EXEMPT 키가 모두 (경로, 정체) 2-튜플이고 정체에 ' ~ for ' 가 든다"
  esc="$(_kv "$SCAN" exempt_sibling_escalated)"
  rer="$(_kv "$SCAN" exempt_sibling_reraise)"
  assert_contains "$esc" "st.get('escalated')" "escalated 사유의 키가 escalated 예약 순회를 가리킨다"
  assert_contains "$rer" "st.get('reraise')" "reraise 사유의 키가 reraise 예약 순회를 가리킨다"
  if [ -n "$esc" ] && [ "$esc" != "$rer" ]; then
    ok "escalated · reraise 두 면제 키의 정체가 서로 다르다"
  else
    no "escalated · reraise 두 면제 키의 정체가 같다 (또는 비었다)"
  fi
  assert_eq "$(_kv "$SCAN" sibling_live_keys)" "2" \
    "현재 트리의 두 형제 행(_auto_decides @ if not f0)이 서로 다른 키를 낸다"
  # 동적 — 한 함수에 같은 for · 같은 가드의 버리는 분기를 하나 더 만든다.
  _subject_reset
  if ! _edit_subject dup; then no "사본 편집 실패 (dup)"; return; fi
  out="$(_clone_scan)"
  assert_eq "$(_kv "$out" duplicate_identity)" "1" "정체가 겹치는 두 행을 duplicate_identity 로 잡는다"
  assert_contains "$out" "DUPLICATE_IDENTITY ${SUBJECT_REL} return in _permit_covers @ " \
    "겹친 정체를 이름 댄다"
  assert_eq "$(_kv "$out" unwired)" "0" "두 행이 다 면제 키에 맞아도(미배선 0) RED 다 — 면제 여부와 무관"
}

if [ "$clone_ok" = 1 ]; then
  case_clone_baseline
  case_exempt_survives_insertion
  case_exempt_guard_change_red
  case_duplicate_identity_red
else
  no "사본 레포를 만들지 못했다 — 면제 키 케이스 넷이 돌지 않았다"
  note "$(cat "$TMPD/clone.err" 2>/dev/null)"
fi

# TERMINAL_CONSUMERS 의 신선도 — 파일이 지워지거나 앵커가 새로 생겨도(호스트 wiring)
# 등재가 영원히 남지 않게 `stale_terminal()` 로 EXEMPT 와 같은 축을 잰다(크기
# baseline 은 두지 않는다 — TERMINAL_CONSUMERS 는 몇 건뿐이라(크기는 위
# `TERMINAL_CONSUMERS 크기` note 가 매 실행 낸다) EXEMPT 급 성장 위험이 없다).
terminal_stale="$(printf '%s\n' "$SCAN" | sed -n 's/^terminal_stale=//p')"
assert_eq "$terminal_stale" "0" "TERMINAL_CONSUMERS 항목이 전부 여전히 유효하다 (파일이 아직 IMPORT + 아직 ANCHOR 없음)"
printf '%s\n' "$SCAN" | sed -n 's/^  STALE_TERMINAL //p' | while IFS= read -r l; do
  note "      낡은 TERMINAL_CONSUMERS: $l"
done

note "── 흡수 분기 — 라우터의 두 흡수 분기가 처분 호출을 갖고, 그 호출을 지우면 락이 RED 다"
mkdir -p "$TMPD/absorb"
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/fixtures/adjudication/run_wiring_absorb.py" \
  "$REPO_ROOT" "$TMPD/absorb" > "$TMPD/absorb.txt" 2>&1
ABSORB="$(cat "$TMPD/absorb.txt")"
note "$ABSORB"
_absorb_line() { printf '%s\n' "$ABSORB" | grep -cx -- "$1"; }   # 줄 전체가 같을 때만 센다 — `=1` 이 `=10` 을 받지 않는다
assert_eq "$(_absorb_line 'merge_continue_rows=3')" "1" "merge_list_blocks 의 continue 행은 셋이다(흡수 하나 · 같은 번호 보류 둘) — 모집단에 든다"
assert_eq "$(_absorb_line 'merge_continue_unguarded=0')" "1" "merge_list_blocks 의 continue 는 전부 같은 분기에 처분 호출을 갖는다"
assert_eq "$(_absorb_line 'prepare_first_rows=1')" "1" "cmd_prepare 의 흡수 분기(가드에 first 가 든 행)는 하나다"
assert_eq "$(_absorb_line 'prepare_first_guarded=1')" "1" "cmd_prepare 의 흡수 분기는 처분 호출을 갖는다"
assert_eq "$(_absorb_line 'mutant_merge_removed=1')" "1" "변이 대조(merge_list_blocks): 흡수 호출 한 줄을 실제로 지웠다"
assert_eq "$(_absorb_line 'mutant_merge_unwired=1')" "1" "변이 — merge_list_blocks 의 흡수 호출을 지우면 미배선 행이 하나 나온다(원본은 0)"
assert_eq "$(_absorb_line 'mutant_prepare_removed=1')" "1" "변이 대조(cmd_prepare): 흡수 호출 한 줄을 실제로 지웠다"
assert_eq "$(_absorb_line 'mutant_prepare_unwired=1')" "1" "변이 — cmd_prepare 의 흡수 호출을 지우면 미배선 행이 하나 나온다(원본은 0)"

note "── 컴프리헨션 회귀 축 — 요구가 아니라 baseline"
comp="$(printf '%s\n' "$SCAN" | sed -n 's/^comprehensions=//p')"
# 컴프리헨션 수가 baseline 을 넘으면 버리기가 for 문 밖으로 옮겨갔을 수 있다 — 늘린 커밋이 이유를 적고 baseline 을 올린다.
COMP_BASELINE=40
if [ "${comp:-0}" -le "$COMP_BASELINE" ] 2>/dev/null; then
  ok "컴프리헨션 내포 $comp <= baseline $COMP_BASELINE"
else
  no "컴프리헨션 내포가 $comp 로 늘었다 (baseline $COMP_BASELINE) — 버리기가 for 문 밖으로 옮겨갔을 수 있다. 늘린 커밋이 이유를 적고 baseline 을 올려라"
fi

finish

#!/usr/bin/env bash
# R5 AC18 — merge_check.py: 합친 사본 · 잠금 · 단위 짝짓기 · 이름 대조 · 테스트 명령 · 강등.
# 버릴 레포(기본 브랜치 trunk)마다 원격(bare) · 로드맵 frontmatter · 에픽 브랜치를 만든다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_merge_check.sh
set -u
# 실제 남은 디스크 여유에 기대지 않는다 — 이미 준 값(빈 값 포함)은 그대로 둔다
export SPEC_DISTILL_MERGE_CHECK_FREE_BYTES="${SPEC_DISTILL_MERGE_CHECK_FREE_BYTES-1000000000000000}"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
MC="$ROOT/plugins/spec-distill/scripts/merge_check.py"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
Tn="$(printf '%s' "$T" | sed 's#//*#/#g')"   # TMPDIR 끝 `/` 로 생긴 `//` 를 Python 경로처럼 하나로 본다
CT=""   # 장면 18 이 /tmp 아래에 만드는 호출한 쪽 임시 폴더 — trap 이 함께 지운다
NG=""   # 장면 19 가 /tmp 아래에 만드는 후보 폴더 — trap 이 함께 지운다
trap 'chmod -R u+rwX "$T" 2>/dev/null; rm -rf "$T"; [ -n "$CT" ] && rm -rf "$CT"; [ -n "$NG" ] && rm -rf "$NG"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 PYTHONDONTWRITEBYTECODE=1
RM="plan/rm/roadmap.md"

for n in run-test-selection.sh diff-test-results.py compute-test-scope-candidates.sh compute-test-scope-candidates.py resolve-baseline.sh; do
  assert_eq "$(git -C "$ROOT" ls-files -s -- "plugins/spec-distill/scripts/$n" | awk '{print $1}')" "120000" "${n} 는 링크다"
  assert_eq "$(readlink "$ROOT/plugins/spec-distill/scripts/$n")" "../../../shared/test-selection/$n" "${n} 는 공유본으로 가는 상대 링크다"
done

g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
mkrepo() {  # mkrepo <이름> [frontmatter 추가 줄] — 원격 trunk · 로드맵 · 첫 커밋. W 를 그 클론으로.
  local o="$T/$1.git"
  git init -q --bare -b trunk "$o"
  W="$T/$1"; git clone -q "$o" "$W" 2>/dev/null
  g checkout -q -b trunk 2>/dev/null || true
  mkdir -p "$W/plan/rm"
  printf -- '---\ntype: roadmap\n%b---\n\n# r\n' "${2:-}" > "$W/$RM"
}
put() { mkdir -p "$(dirname "$W/$1")"; printf '%s\n' "$2" > "$W/$1"; }
push_base() { g add -A && g commit -qm base && g push -q origin trunk && g remote set-head origin --auto >/dev/null; }
branch_with() {  # branch_with <브랜치> — 지금 작업 트리 변경을 그 브랜치에 커밋하고 trunk 로 돌아온다
  g checkout -q -b "$1" && g add -A && g commit -qm "$1" && g checkout -q trunk
}
mc() { (cd "$W" && python3 "$MC" run --roadmap "$RM" --no-fetch "$@" 2>&1); }
fodir() { printf '%s' "$W/.claude/spec-distill/conductor/rm/merge-check/failed-output"; }   # 실패 출력 폴더 — 로드맵 폴더 이름이 rm
fo_lines() {  # fo_lines <출력> <쪽 이름 글자> — 「- 실패 출력 — <쪽>: 」 로 시작하는 줄 수
  printf '%s\n' "$1" | grep -c "^- 실패 출력 — $2: "
}
fo_path() {  # fo_path <출력> <쪽 이름 글자> — 그 줄이 가리키는 경로
  printf '%s\n' "$1" | sed -n "s/^- 실패 출력 — $2: //p" | head -1
}
headline() {  # headline <출력> <브랜치> <꼬리 정규식> — 세 칸(브랜치 · 기본 브랜치 · 합친 사본 커밋)이 그대로이고 꼬리가 그것인 머리 줄 수
  printf '%s\n' "$1" | grep -cE "^\[spec-distill\] 스위트 대조 — $2\([0-9a-f]{8}\) 를 기본 브랜치 trunk\([0-9a-f]{8}\) 에 합친 사본\([0-9a-f]{8}\)$3\$"
}

# 1 — pytest: 양쪽 다 빨간 파일 안의 새 실패를 이름으로 가른다
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo py; put pytest.ini '[pytest]'
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True'
  push_base
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True\n\ndef test_c():\n    assert 0'
  branch_with feature/py
  out="$(mc --branch feature/py)"; rc=$?
  assert_eq "$rc" "1" "pytest: 양쪽 빨간 파일 안의 새 실패 → rc 1"
  assert_contains "$out" "tests/test_x.py::test_c" "pytest: 새 실패 이름"
  assert_contains "$out" "양쪽 다 있는 실패 1개: tests/test_x.py: tests/test_x.py::test_a" "pytest: 원래 있던 실패는 양쪽 다 있는 실패다"
  assert_eq "$(git -C "$W" worktree list | wc -l | tr -d ' ')" "1" "pytest: 일회용 사본을 지웠다"
else
  no "pytest 가 없어 1번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 1b — 구현 결과 파일을 주면 담당자가 본 실패 가운데 대조의 실패 항목과 글자가 같지 않은 이름을 알린다(c6c — AC19)
resfile() {  # resfile <레포 상대 경로> <본문 줄…> — 머리가 읽히는 결과 파일을 쓴다
  local p="$1"; shift
  mkdir -p "$(dirname "$W/$p")"
  { printf -- '---\ntype: job-result\nstage: implement\nattempt: 1\nrole: worker\nhead: %040d\nbundle_at: %040d\njob_at: %040d\n---\n\n' 0 0 0; printf '%s\n' "$@"; } > "$W/$p"
}
core() { printf '%s\n' "$1" | grep -e '^판정: ' -e '^- 이 브랜치에만 있는 실패' -e '^- 기본 브랜치에만 있는 실패' -e '^- 양쪽 다 있는 실패' -e '^- 이름 대조 불가'; }   # 대조의 실패 줄과 판정 줄
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo sn; put pytest.ini '[pytest]'
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True'
  push_base
  put tests/test_x.py $'def test_a():\n    assert 1 == 2\n\ndef test_b():\n    assert True\n\ndef test_c():\n    assert 0'
  resfile jobs/J1/results/implement-1.md "본 실패: tests/test_x.py::test_c" "본 실패: tests/test_x.py::test_gone" "글 한 줄"
  resfile jobs/J1/results/implement-2.md "본 실패: 없음" "글뿐"
  resfile jobs/J1/results/implement-3.md "본 실패:" "글뿐"
  resfile jobs/J1/results/implement-4.md "본 실패:" "본 실패: tests/test_x.py::test_gone"
  put jobs/J1/results/broken.md "머리가 없는 글"
  ln -s implement-1.md "$W/jobs/J1/results/linked.md"; ln -s nowhere.md "$W/jobs/J1/results/dangling.md"; ln -s /nonexistent-devbrew/x "$W/jobs/J1/results/away.md"
  branch_with feature/sn
  plain="$(mc --branch feature/sn)"; plain_rc=$?
  assert_eq "$plain_rc $(core "$plain" | wc -l | tr -d ' ')" "1 4" "본 실패: 바탕 — 결과 파일 없이 rc 1 · 실패 줄 셋과 판정 줄"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-1.md)"; rc=$?
  SEEN_LINE="- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조의 실패 항목과 글자가 같지 않은 이름 1개: tests/test_x.py::test_gone — 담당자가 적은 글이고, 기계는 글자만 견줬다(줄여 적은 이름은 위 실패 줄에 있어도 여기 든다)"
  assert_eq "$rc" "$plain_rc" "본 실패: 종료 코드는 결과 파일을 주지 않았을 때와 같다"
  assert_eq "$(printf '%s\n' "$out" | grep -c -F -x -- "$SEEN_LINE")" "1" "본 실패: 대조의 실패 항목과 글자가 같지 않은 이름만 한 줄로 알린다(test_c 는 대조에 나왔다)"
  assert_eq "$(core "$out")" "$(core "$plain")" "본 실패: 실패 줄과 판정 줄은 결과 파일을 주지 않았을 때와 같다"
  assert_eq "$(printf '%s\n' "$out" | grep -n -F -x -- "$SEEN_LINE" | cut -d: -f1)" "$(( $(printf '%s\n' "$out" | grep -n '^판정: ' | cut -d: -f1) - 1 ))" "본 실패: 알림 줄은 판정 줄 바로 앞이다"
  assert_not_contains "$out" "경합" "본 실패: 알림에 「경합」 이 없다"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-2.md)"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -c '^- 알림: 담당자가 결과 파일에 적은 실패')" "$plain_rc 0" "본 실패: 적은 실패가 없거나 「없음」 이면 알림 줄이 없다"
  NAMELESS="- 알림: 「본 실패」 줄에 이름이 없어 읽지 않았다 — 그 줄은 이 대조와 견주지 못했다"
  assert_not_contains "$out" "$NAMELESS" "본 실패: 「없음」 은 이름이 없는 줄이 아니다"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-3.md)"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -c -F -x -- "$NAMELESS")" "$plain_rc 1" "본 실패: 이름이 없는 줄이 있으면 견주지 못했다고 한 줄로 알리고 종료 코드는 같다"
  assert_eq "$(core "$out")" "$(core "$plain")" "본 실패: 이름이 없는 줄이 있어도 실패 줄과 판정 줄은 같다"
  out="$(mc --branch feature/sn --result jobs/J1/results/implement-4.md)"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -F -x -e "$SEEN_LINE" -e "$NAMELESS")" "$plain_rc $(printf '%s\n' "$SEEN_LINE" "$NAMELESS")" "본 실패: 이름이 없는 줄과 나오지 않은 이름이 함께면 둘 다 알린다"
  out="$(mc --branch feature/sn --result jobs/J1/results/linked.md)"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -c -F -x -- "$SEEN_LINE")" "$plain_rc 0" "본 실패: 결과 파일이 커밋된 링크면 가리키는 파일을 읽지 않는다"
  for pair in "linked.md|심볼릭 링크라서 읽지 않았다" "dangling.md|가리키는 파일이 없는 링크" "away.md|심볼릭 링크라서 읽지 않았다"; do
    out="$(mc --branch feature/sn --result "jobs/J1/results/${pair%%|*}")"; rc=$?
    assert_eq "$rc $(printf '%s\n' "$out" | grep '견주지 못했다: ' | grep -c -F -- "${pair#*|}")" "$plain_rc 1" "본 실패: 읽지 못하는 링크의 까닭을 말한다(${pair%%|*})"
  done
  for bad in jobs/J1/results/none.md jobs/J1/results/broken.md; do
    out="$(mc --branch feature/sn --result "$bad")"; rc=$?
    assert_eq "$rc" "$plain_rc" "본 실패: 읽지 못해도 종료 코드는 같다(${bad})"
    assert_contains "$out" "- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: ${bad} — " "본 실패: 견주지 못했다고 사유와 함께 알린다(${bad})"
    why="$(printf '%s\n' "$out" | sed -n "s|^- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: ${bad} — ||p")"
    assert_grep "$why" '[^[:space:]]' "본 실패: 견주지 못한 사유가 비어 있지 않다(${bad})"
    assert_eq "$(core "$out")" "$(core "$plain")" "본 실패: 읽지 못해도 실패 줄과 판정 줄은 같다(${bad})"
  done
else
  no "pytest 가 없어 1b 번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 1c — 본 실패 이름은 대조 항목이 가리키는 이름과 글자가 같을 때만 나온 것이다(탐지 경로 — 항목은 `<단위>: <이름>` · 단위만).
#   앞머리가 같은 다른 테스트(test_a · test_ab) · 매개변수를 뗀 이름 · 짧은 이름 · 이름이 있는 항목의 단위는 가를 수 없어 알린다.
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo sx; put pytest.ini '[pytest]'
  put tests/test_x.py $'def test_b():\n    assert True'
  put tests/test_y.py $'def test_y():\n    assert 0'
  put tests/t.sh $'#!/usr/bin/env bash\nexit 0'; chmod +x "$W/tests/t.sh"
  push_base
  put tests/test_x.py $'import pytest\n\ndef test_b():\n    assert True\n\ndef test_ab():\n    assert 0\n\n@pytest.mark.parametrize("v", [1])\ndef test_p(v):\n    assert v == 0'
  put tests/test_y.py $'def test_y():\n    assert True'
  put tests/t.sh $'#!/usr/bin/env bash\nexit 1'
  resfile jobs/J1/results/implement-1.md "본 실패: tests/test_x.py::test_a" "본 실패: tests/test_x.py::test_ab" \
    "본 실패: tests/test_x.py: tests/test_x.py::test_ab" "본 실패: tests/test_x.py::test_p" "본 실패: tests/test_x.py::test_p[1]" \
    "본 실패: test_ab" "본 실패: tests/test_y.py" "본 실패: tests/test_x.py" "본 실패: tests/t.sh"
  branch_with feature/sx
  plain="$(mc --branch feature/sx)"; plain_rc=$?
  assert_contains "$plain" "이 브랜치에만 있는 실패 3개: tests/test_x.py: tests/test_x.py::test_ab · tests/test_x.py: tests/test_x.py::test_p[1]" "이름 견주기: 바탕 — 새 실패 둘이 <단위>: <이름> 꼴이다"
  assert_contains "$plain" "기본 브랜치에만 있는 실패(고쳐짐) 1개: tests/test_y.py" "이름 견주기: 바탕 — 고쳐진 단위는 단위만 나온다"
  assert_contains "$plain" " · tests/t.sh — 이름 대조 불가 — 단위 수준만" "이름 견주기: 바탕 — 이름을 뽑지 못한 셸 단위는 <단위> — <사유> 꼴이다"
  out="$(mc --branch feature/sx --result jobs/J1/results/implement-1.md)"; rc=$?
  assert_eq "$(printf '%s\n' "$out" | grep '^- 알림: 담당자가 결과 파일에 적은 실패')" \
    "- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조의 실패 항목과 글자가 같지 않은 이름 4개: tests/test_x.py::test_a · tests/test_x.py::test_p · test_ab · tests/test_x.py — 담당자가 적은 글이고, 기계는 글자만 견줬다(줄여 적은 이름은 위 실패 줄에 있어도 여기 든다)" \
    "이름 견주기: test_ab 만 실패하면 test_a 를 알리고, 단위를 뗀 이름 · 항목 글자 · 매개변수 붙은 이름 · 이름 없는 항목의 단위는 나온 것으로 센다"
  assert_eq "$rc $(core "$out")" "$plain_rc $(core "$plain")" "이름 견주기: 판정 · 종료 코드 · 실패 줄은 결과 파일을 주지 않았을 때와 같다"
else
  no "pytest 가 없어 1c 번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 1d — pytest: 이름에 빈칸이 든 새 실패를, 첫 빈칸까지 글자가 같은 옛 실패로 세지 않는다. 짝: 사유만 달라진 옛 실패는 새 실패가 아니다
if python3 -m pytest --version >/dev/null 2>&1; then
  params() {  # params <실패할 값 목록> <사유 글> — 매개변수 이름에 빈칸과 ` - ` 가 든 테스트 파일
    printf 'import pytest\n\n@pytest.mark.parametrize("v", ["a b", "a c", "a - b", "a - c"])\ndef test_p(v):\n    assert v not in %s, "%s"' "$1" "$2"
  }
  FAIL_D=$'def test_d():\n    assert 0'
  mkrepo ps; put pytest.ini '[pytest]'; put tests/test_x.py "$(params '["a c", "a - c"]' 'old - [x]')"
  put "my dir/test_d.py" "$FAIL_D"; push_base
  put tests/test_x.py "$(params '["a c", "a - c", "a b", "a - b"]' 'old - [x]')"; branch_with feature/ps-new
  put tests/test_x.py "$(params '["a c", "a - c"]' 'other [y] - z')"; branch_with feature/ps-same
  put "my dir/test_e.py" "$FAIL_D"; branch_with feature/ps-dir
  PYT="python3 -m pytest -q -p no:cacheprovider"
  for how in "테스트 명령" "탐지 경로"; do
    cmd=(); [ "$how" = "테스트 명령" ] && cmd=(--test-command "$PYT")
    out="$(mc --branch feature/ps-new ${cmd[@]+"${cmd[@]}"})"; rc=$?
    assert_eq "$rc" "1" "pytest 이름의 빈칸(${how}): 새 실패 → rc 1"
    assert_grep "$out" '^- 이 브랜치에만 있는 실패 2개: .*tests/test_x\.py::test_p\[a - b\] · .*tests/test_x\.py::test_p\[a b\]$' "pytest 이름의 빈칸(${how}): 새 실패의 이름 전체"
    out="$(mc --branch feature/ps-same ${cmd[@]+"${cmd[@]}"})"; rc=$?
    assert_eq "$rc" "0" "pytest 이름의 빈칸(${how} · 짝): 사유만 달라진 옛 실패 → rc 0"
  done
  out="$(mc --branch feature/ps-dir --test-command "$PYT")"; rc=$?
  assert_eq "$rc" "1" "pytest 경로의 빈칸: 새 파일의 실패 → rc 1"
  assert_contains "$out" "이 브랜치에만 있는 실패 1개: my dir/test_e.py::test_d" "pytest 경로의 빈칸: 새 실패의 이름 전체"
else
  no "pytest 가 없어 1d 번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 1a — pytest: 영어가 아닌 글자가 든 폴더의 테스트도 단위로 짝지어 돈다(git 의 core.quotePath 기본값은
# 그런 경로를 따옴표 · 8진 이스케이프로 감싸 낸다 — 그 글자 그대로 넘기면 단위가 빠져 새 실패가 사라진다)
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo pk; put pytest.ini '[pytest]'
  put "tests/한글/test_k.py" $'def test_a():\n    assert True'
  push_base
  put "tests/한글/test_k.py" $'def test_a():\n    assert True\n\ndef test_c():\n    assert 0'
  branch_with feature/pk
  out="$(mc --branch feature/pk)"; rc=$?
  assert_eq "$rc" "1" "pytest: 영어가 아닌 글자가 든 폴더의 새 실패 → rc 1"
  assert_contains "$out" "tests/한글/test_k.py::test_c" "pytest: 영어가 아닌 글자가 든 폴더의 새 실패 이름"
else
  no "pytest 가 없어 1a 번 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 1b — pytest: 양쪽 빨간 파일 안에서 fixture 가 터지는 새 테스트(ERROR 줄)도 새 실패다
if python3 -m pytest --version >/dev/null 2>&1; then
  mkrepo pe; put pytest.ini '[pytest]'
  put tests/test_x.py $'def test_a():\n    assert 1 == 2'
  push_base
  put tests/test_x.py $'import pytest\n\n@pytest.fixture\ndef boom():\n    raise RuntimeError("setup broke")\n\ndef test_a():\n    assert 1 == 2\n\ndef test_c(boom):\n    pass'
  branch_with feature/pe
  out="$(mc --branch feature/pe)"; rc=$?
  assert_eq "$rc" "1" "pytest: fixture 오류로 터지는 새 테스트 → rc 1"
  assert_contains "$out" "tests/test_x.py::test_c" "pytest: ERROR 줄의 새 이름"
else
  no "pytest 가 없어 1b 장면을 돌리지 못했다 — 이 기계에 pytest 를 깔고 다시 돈다"
fi

# 2 — unittest: 초록이던 테스트가 빨개진다(단위 수준 새 실패) · 이름도 낸다
mkrepo ut; put tests/__init__.py ''
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 1)'
push_base
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 2)'
branch_with feature/ut
out="$(mc --branch feature/ut)"; rc=$?
assert_eq "$rc" "1" "unittest: 새 실패 → rc 1"
assert_contains "$out" "test_a" "unittest: 새 실패 이름"
assert_eq "$(headline "$out" feature/ut "과 기본 브랜치 사본을 돌렸다")" "1" "탐지 경로: 머리 줄 꼬리는 두 사본을 돌렸다 그대로다"
assert_eq "$(fo_lines "$out" "합친 사본")" "1" "unittest: 합친 사본만 빨가면 합친 사본의 실패 출력 줄이 하나다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "0" "unittest: 합친 사본만 빨가면 기본 브랜치 사본의 실패 출력 줄은 없다"
assert_contains "$(cat "$(fo_path "$out" "합친 사본")" 2>&1)" "AssertionError" "unittest: 합친 사본 파일에 그 단위의 traceback 이 있다"

# 2b — unittest: 빨갛던 테스트가 초록이 된다(고쳐짐만) — 기본 브랜치 사본의 출력만 남는다
mkrepo uf; put tests/__init__.py ''
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 2)'
push_base
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 1)'
branch_with feature/uf
out="$(mc --branch feature/uf)"; rc=$?
assert_eq "$rc" "0" "고쳐짐만: rc 0"
assert_eq "$(fo_lines "$out" "합친 사본")" "0" "고쳐짐만: 합친 사본의 실패 출력 줄은 없다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "1" "고쳐짐만: 기본 브랜치 사본의 실패 출력 줄이 하나다"
assert_contains "$(cat "$(fo_path "$out" "기본 브랜치 사본")" 2>&1)" "AssertionError" "고쳐짐만: 기본 브랜치 사본 파일에 그 단위의 traceback 이 있다"

# 2e — unittest: 함수 안에서 만든 클래스의 새 실패(이름에 `<locals>` 가 든다)도 이미 있던 실패 옆에서 새 실패다
mkrepo ul; put tests/__init__.py ''
OLD_T=$'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.fail("old")'
put tests/test_y.py "$OLD_T"; push_base
put tests/test_y.py "$OLD_T"$'\ndef mk():\n    class L(unittest.TestCase):\n        def test_l(self):\n            self.fail("new")\n    return L\nL = mk()'
branch_with feature/ul
out="$(mc --branch feature/ul)"; rc=$?
assert_eq "$rc" "1" "unittest <locals>: 이미 있던 실패 옆의 새 실패 → rc 1"
assert_grep "$out" '^- 이 브랜치에만 있는 실패 1개: tests[^ ]*: test_l \(.*<locals>' "unittest <locals>: 새 실패로 이름이 나온다"
assert_grep "$out" '^- 양쪽 다 있는 실패 1개: .*test_a ' "unittest <locals>: 원래 있던 실패는 양쪽 다 있는 실패다"

# 2c — 돌지 못한 단위(rc 127 → unrun): 합친 사본에서 못 돈 단위(SILENT_DROP)는 합친 사본 쪽, 기본 브랜치에서
#      못 돈 단위(BASELINE_UNRUNNABLE)는 기본 브랜치 쪽에 그 출력을 남긴다 — 이름으로 가르지 못해도 왜 못 돌았는지 보인다
mkrepo un
put tests/test_drop.sh $'#!/usr/bin/env bash\nexit 0'; chmod +x "$W/tests/test_drop.sh"
put tests/test_base.sh $'#!/usr/bin/env bash\necho "기준-도구-없음" >&2\nexit 127'; chmod +x "$W/tests/test_base.sh"
push_base
put tests/test_drop.sh $'#!/usr/bin/env bash\necho "합친-도구-없음" >&2\nexit 127'; chmod +x "$W/tests/test_drop.sh"
put tests/test_base.sh $'#!/usr/bin/env bash\nexit 0'; chmod +x "$W/tests/test_base.sh"
branch_with feature/un
out="$(mc --branch feature/un)"; rc=$?
assert_eq "$rc" "4" "돌지 못한 단위: 이름으로 가르지 못해 rc 4"
assert_contains "$out" "tests/test_drop.sh — SILENT_DROP" "돌지 못한 단위: 합친 사본에서 못 돈 단위는 SILENT_DROP"
assert_contains "$out" "tests/test_base.sh — BASELINE_UNRUNNABLE" "돌지 못한 단위: 기본 브랜치에서 못 돈 단위는 BASELINE_UNRUNNABLE"
assert_eq "$(fo_lines "$out" "합친 사본")" "1" "돌지 못한 단위: 합친 사본의 실패 출력 줄이 하나다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "1" "돌지 못한 단위: 기본 브랜치 사본의 실패 출력 줄이 하나다"
assert_contains "$(cat "$(fo_path "$out" "합친 사본")" 2>&1)" "합친-도구-없음" "돌지 못한 단위: 합친 사본 파일에 못 돈 단위의 출력이 있다"
assert_not_contains "$(cat "$(fo_path "$out" "합친 사본")" 2>&1)" "기준-도구-없음" "돌지 못한 단위: 합친 사본 파일에 기본 브랜치 쪽 출력은 없다"
assert_contains "$(cat "$(fo_path "$out" "기본 브랜치 사본")" 2>&1)" "기준-도구-없음" "돌지 못한 단위: 기본 브랜치 사본 파일에 못 돈 단위의 출력이 있다"

# 2d — 한쪽은 못 돌고 다른 쪽은 돌아 실패했다: (못 돎, 실패) 는 BASELINE_UNRUNNABLE, (실패, 못 돎) 은 SILENT_DROP 이다.
#      판정 이름이 아니라 출력이 있는 쪽을 모두 남긴다 — 실제로 실패한 쪽의 출력이 버려지지 않는다
mkrepo uf2
put tests/test_bu.sh $'#!/usr/bin/env bash\necho "기준-못-돎" >&2\nexit 127'; chmod +x "$W/tests/test_bu.sh"
put tests/test_sd.sh $'#!/usr/bin/env bash\necho "  ✗ 기준-실패"\nexit 1'; chmod +x "$W/tests/test_sd.sh"
push_base
put tests/test_bu.sh $'#!/usr/bin/env bash\necho "  ✗ 합친-실패"\nexit 1'; chmod +x "$W/tests/test_bu.sh"
put tests/test_sd.sh $'#!/usr/bin/env bash\necho "합친-못-돎" >&2\nexit 127'; chmod +x "$W/tests/test_sd.sh"
branch_with feature/uf2
out="$(mc --branch feature/uf2)"; rc=$?
assert_eq "$rc" "4" "한쪽만 실패: 이름으로 가르지 못해 rc 4"
assert_contains "$out" "tests/test_bu.sh — BASELINE_UNRUNNABLE" "한쪽만 실패: (못 돎, 실패) 는 BASELINE_UNRUNNABLE"
assert_contains "$out" "tests/test_sd.sh — SILENT_DROP" "한쪽만 실패: (실패, 못 돎) 은 SILENT_DROP"
m_file="$(cat "$(fo_path "$out" "합친 사본")" 2>&1)"; b_file="$(cat "$(fo_path "$out" "기본 브랜치 사본")" 2>&1)"
assert_contains "$m_file" "합친-실패" "한쪽만 실패: 합친 사본 파일에 BASELINE_UNRUNNABLE 단위의 실패 출력이 있다"
assert_contains "$m_file" "합친-못-돎" "한쪽만 실패: 합친 사본 파일에 SILENT_DROP 단위의 못 돈 출력이 있다"
assert_contains "$b_file" "기준-실패" "한쪽만 실패: 기본 브랜치 사본 파일에 SILENT_DROP 단위의 실패 출력이 있다"
assert_contains "$b_file" "기준-못-돎" "한쪽만 실패: 기본 브랜치 사본 파일에 BASELINE_UNRUNNABLE 단위의 못 돈 출력이 있다"
assert_not_contains "$m_file" "기준-" "한쪽만 실패: 합친 사본 파일에 기본 브랜치 쪽 출력은 없다"
assert_not_contains "$b_file" "합친-" "한쪽만 실패: 기본 브랜치 사본 파일에 합친 사본 쪽 출력은 없다"

# 3 — 실행 비트 셸: 양쪽 빨강 · ✗ 줄로 이름 대조 · 탐지 경로는 고쳐짐도 이름으로 보인다
mkrepo sh
put tests/t.sh $'#!/usr/bin/env bash\necho "  ✗ 하나"\necho "  ✗ 셋"\nexit 1'; chmod +x "$W/tests/t.sh"
push_base
put tests/t.sh $'#!/usr/bin/env bash\necho "  ✗ 하나"\necho "  ✗ 둘"\nexit 1'; chmod +x "$W/tests/t.sh"
branch_with feature/sh
out="$(mc --branch feature/sh)"; rc=$?
assert_eq "$rc" "1" "셸: 양쪽 빨간 단위 안의 새 실패 → rc 1"
assert_contains "$out" "둘" "셸: 새 실패 이름(✗ 줄)"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) 1개: tests/t.sh: 셋" "셸: 탐지 경로는 기본 브랜치에만 있는 실패(고쳐짐)를 이름으로 보인다"
assert_contains "$out" "양쪽 다 있는 실패 1개: tests/t.sh: 하나" "셸: 원래 있던 실패는 양쪽 다 있는 실패다"
assert_eq "$(fo_lines "$out" "합친 사본")" "1" "셸: 탐지 경로 — 합친 사본의 실패 출력 줄이 하나다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "1" "셸: 탐지 경로 — 기본 브랜치 사본의 실패 출력 줄이 하나다(양쪽 빨강)"
assert_contains "$(cat "$(fo_path "$out" "합친 사본")" 2>&1)" "✗ 둘" "셸: 탐지 경로 — 합친 사본 파일에 그 셸 단위의 ✗ 줄이 있다"
assert_contains "$(cat "$(fo_path "$out" "기본 브랜치 사본")" 2>&1)" "✗ 셋" "셸: 탐지 경로 — 기본 브랜치 사본 파일에 그 셸 단위의 ✗ 줄이 있다"
assert_eq "$(printf '%s\n' "$out" | awk '/^- 실패 출력 — /{f=NR} /^판정:/{j=NR} END{print (f && f<j) ? "ok" : "bad"}')" "ok" "셸: 실패 출력 줄은 판정 줄 위에 있다"
assert_eq "$(cat "$W/.claude/spec-distill/.gitignore" 2>/dev/null)" "*" "상태 루트: 스위트 대조가 상태 루트를 보장한다(.gitignore)"
assert_eq "$(git -C "$W" status --porcelain)" "" "상태 루트: 스위트 대조 뒤 git status 가 비었다"
mkrepo trk; put README.md r; push_base; put x.txt x; branch_with feature/trk
mkdir -p "$W/.claude/spec-distill"; echo t > "$W/.claude/spec-distill/kept.md"; g add -f .claude/spec-distill/kept.md
out="$(mc --branch feature/trk)"; rc=$?
assert_eq "$rc" "3" "상태 루트: 추적 파일 레포에서 스위트 대조가 rc 3"
assert_contains "$out" "상태 폴더 아래 파일이 이미 추적된다" "상태 루트: 고치는 법을 보인다"
[ ! -e "$W/.claude/spec-distill/conductor" ] && ok "상태 루트: 잠금 · 사본 폴더를 만들지 않았다" || no "상태 루트: 추적 파일 레포에 기계 상태 폴더가 생겼다"
assert_not_contains "$out" "환경 변수" "상태 루트(양의 짝): 변수 없이 멈추면 환경 변수 알림이 없다"
out="$(cd "$W" && GIT_DIR="$W/.git" python3 "$MC" run --roadmap "$RM" --no-fetch --branch feature/trk 2>&1)"; rc=$?
assert_eq "$rc" "3" "상태 루트: GIT_DIR 을 물려받아도 추적 파일 레포에서 rc 3"
assert_contains "$out" "상태 폴더 아래 파일이 이미 추적된다" "상태 루트: GIT_DIR 을 물려받아도 같은 사유로 멈춘다"
assert_contains "$out" "환경 변수 GIT_DIR 가 설정된 채로 돈다" "상태 루트: 멈출 때도 GIT_DIR 알림을 보인다"

# 3b — 셸 단위의 `ERROR:` 진단 줄이 이름 집합을 가로채지 않는다(러너별 모양)
mkrepo se
put tests/t.sh $'#!/usr/bin/env bash\necho "ERROR: could not reach cache"\necho "  ✗ a"\nexit 1'; chmod +x "$W/tests/t.sh"
push_base
put tests/t.sh $'#!/usr/bin/env bash\necho "ERROR: could not reach cache"\necho "  ✗ a"\necho "  ✗ b"\nexit 1'; chmod +x "$W/tests/t.sh"
branch_with feature/se
out="$(mc --branch feature/se)"; rc=$?
assert_eq "$rc" "1" "셸: ERROR: 진단 줄이 있어도 양쪽 빨간 단위 안의 새 ✗ 실패 → rc 1"
assert_contains "$out" "tests/t.sh: b" "셸: 새 실패 이름 b"
assert_not_contains "$out" "could not reach cache" "셸: ERROR: 진단 줄은 실패 이름이 아니다"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) 0개" "셸: 모든 단위를 이름으로 견줬으면 고쳐짐 0 을 수로 보인다"

# 3c — 탐지 경로: 이름으로 견주지 못한 단위가 있고 센 고쳐짐이 없으면 0 이라고 하지 않는다. 다른 단위에서 센 고쳐짐은 그대로 보인다
mkrepo dn
put tests/t.sh $'#!/usr/bin/env bash\necho "  ✗ old"\nexit 1'; put tests/u.sh $'#!/usr/bin/env bash\nexit 1'; chmod +x "$W"/tests/*.sh
push_base
put tests/t.sh $'#!/usr/bin/env bash\nexit 1'
branch_with feature/dn
put tests/t.sh $'#!/usr/bin/env bash\nexit 1'; put tests/u.sh $'#!/usr/bin/env bash\nexit 0'
resfile jobs/J1/results/implement-1.md "본 실패: tests/u.sh"
branch_with feature/dn2
out="$(mc --branch feature/dn)"; rc=$?
assert_eq "$rc" "4" "탐지 경로 · 이름 없음: rc 4"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "탐지 경로 · 이름 없음: 고쳐진 수를 0 으로 적지 않는다"
out="$(mc --branch feature/dn2 --result jobs/J1/results/implement-1.md)"; rc=$?
assert_eq "$rc" "4" "탐지 경로 · 다른 단위의 고쳐짐: rc 4"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) 1개: tests/u.sh" "탐지 경로 · 다른 단위의 고쳐짐: 센 것은 수와 이름으로 보인다"
assert_contains "$out" "이름 대조 불가 — 단위 수준만 1개: tests/t.sh" "탐지 경로 · 다른 단위의 고쳐짐: 견주지 못한 단위도 보인다"
assert_not_contains "$out" "- 알림: 담당자가 결과 파일에 적은 실패" "탐지 경로 · 다른 단위의 고쳐짐: 보인 항목은 본 실패 알림에 들지 않는다"

# 3d — 이름으로 읽지 못한 `FAIL:` · `ERROR:` 줄이 합친 사본에만 있으면 이름이 읽힌 옛 실패 옆에서도 드러난다(rc 4, 새 실패로 세지 않는다)
NEWLINE='- 이름 대조 불가 — 단위 수준만 1개: .*'
mkrepo us; put run.sh $'echo "  ✗ old"\necho "ERROR: cannot open $PWD/a b"\nexit 1'; push_base
put run.sh $'echo "  ✗ old"\necho "ERROR: cannot open $PWD/a b"\necho "FAIL: test_new"\nexit 1'
resfile jobs/J1/results/implement-1.md "본 실패: test_new"; branch_with feature/us
put x.txt x; branch_with feature/us-same
put run.sh $'echo "  ✗ old"\necho "ERROR: log line"'; branch_with feature/us-pass
put run.sh $'echo "ERROR: log line"'; branch_with feature/us-clean
out="$(mc --branch feature/us --test-command "bash run.sh" --result jobs/J1/results/implement-1.md)"; rc=$?
assert_eq "$rc" "4" "읽지 못한 줄(셸): 옛 실패 옆의 새 FAIL: 줄 → rc 4"
assert_grep "$out" "^${NEWLINE}FAIL: test_new\$" "읽지 못한 줄(셸): 그 줄만 보인다 — 양쪽에 다 있는 줄은 경로가 달라도 들지 않는다"
assert_contains "$out" "이 브랜치에만 있는 실패 0개" "읽지 못한 줄(셸): 새 실패로 세지 않는다"
assert_not_contains "$out" "- 알림: 담당자가 결과 파일에 적은 실패" "읽지 못한 줄(셸): 보인 줄의 이름은 본 실패 알림에 들지 않는다"
out="$(mc --branch feature/us --test-command "bash run.sh" --test-failure-pattern '^  ✗ (.+)$')"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -c '이름 대조 불가')" "0 0" "읽지 못한 줄(양의 짝): 실패 이름 정규식을 정했으면 그대로다"
out="$(mc --branch feature/us-same --test-command "bash run.sh")"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -c '이름 대조 불가')" "0 0" "읽지 못한 줄(양의 짝): 같은 줄이 양쪽에 있으면 알리지 않는다"
for b in us-pass us-clean; do
  out="$(mc --branch "feature/$b" --test-command "bash run.sh")"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$out" | grep -c '이름 대조 불가')" "0 0" "읽지 못한 줄(양의 짝): 합친 사본이 통과했으면 ERROR: 줄은 알리지 않는다(${b})"
done
g checkout -q -b feature/us-blank; put run.sh $'echo "  ✗ old"\necho "  ✗ brandnew"\necho "ERROR:  "\nexit 1'; g add -A; g commit -qm blank; g checkout -q trunk
out="$(mc --branch feature/us-blank --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "1" "머리 뒤가 빈칸뿐인 줄: 옆의 새 실패가 rc 1 그대로다"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: brandnew" "머리 뒤가 빈칸뿐인 줄: 새 실패의 이름이 나온다"
ODD="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m; from pathlib import Path
a, b = (Path("/w/base"), Path("/t/b")), (Path("/w/merged"), Path("/t/m"))
for t in ("ERROR:", "ERROR: ", "FAIL: \t ", "ERROR: \r", "ERROR: \u3000", "ERROR: \x0c", "ERROR: x\r", "ERROR:  x y", "ERROR: /w/merged", "FAIL: /t/m "):
    res = {"unit_only": []}
    m.add_unread(res, "u", m.unread_lines((t, *b), ("", *a))); print(len(res["unit_only"]), sorted(res.get("names", {}).values()))' "$ROOT/plugins/spec-distill/scripts" 2>&1)"
assert_eq "$ODD" "$(printf '%s\n' "0 []" "0 []" "0 []" "0 []" "0 []" "0 []" "1 ['x']" "1 ['x y']" "1 ['<tree>']" "1 ['<tmp>']")" "읽지 못한 줄: 글이 없는 줄은 버리고, 캐리지 리턴 · 빈칸 · 경로만 있는 줄도 읽는다"
mkrepo uy; put tests/__init__.py ''; put "tests/test-y.py" 'import unittest'
SPACED=$'\nsetattr(T, "test_b(1, 2)", lambda self: self.fail("spaced"))'
put tests/test_x.py "$OLD_T"; push_base
put "tests/test-y.py" $'import unittest\nclass T(unittest.TestCase):\n    def test_b(self):\n        self.fail("new")'; branch_with feature/uy-dash
put tests/test_x.py "$OLD_T$SPACED"; branch_with feature/uy-space
out="$(mc --branch feature/uy-dash --test-command "python3 -m unittest tests.test_x tests.test-y")"; rc=$?
assert_eq "$rc" "1" "unittest: 하이픈이 든 모듈의 새 실패가 옛 실패 옆에 있어도 rc 1"
assert_grep "$out" '^- 이 브랜치에만 있는 실패 1개: test_b \(tests\.test-y\.T' "unittest: 하이픈이 든 모듈의 새 실패 이름"
out="$(mc --branch feature/uy-space --test-command "python3 -m unittest tests.test_x")"; rc=$?
assert_eq "$rc" "4" "읽지 못한 줄(unittest): 이름에 빈칸이 든 새 실패가 옛 실패 옆에 있으면 rc 4"
assert_grep "$out" "^${NEWLINE}FAIL: test_b\(1, 2\) " "읽지 못한 줄(unittest): 그 줄을 보인다"
out="$(mc --branch feature/uy-space)"; rc=$?
assert_eq "$rc" "4" "읽지 못한 줄(탐지 경로): 이름에 빈칸이 든 새 실패가 옛 실패 옆에 있으면 rc 4"
assert_grep "$out" "^${NEWLINE}FAIL: test_b\(1, 2\) " "읽지 못한 줄(탐지 경로): 그 줄을 보인다"
mkrepo uz; put tests/__init__.py ''; put tests/test_x.py "$OLD_T$SPACED"; push_base
put tests/test_x.py "$OLD_T"; branch_with feature/uz
out="$(mc --branch feature/uz)"; rc=$?
assert_eq "$rc" "0" "읽지 못한 줄(탐지 경로): 기준 사본에만 있으면 rc 0"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "읽지 못한 줄(탐지 경로): 기준 사본에만 있으면 고쳐진 수를 0 으로 적지 않는다"
mkrepo ub; put tests/__init__.py ''; put tests/test_x.py "$OLD_T"
OK_Z=$'import sys, unittest\nclass T(unittest.TestCase):\n    def test_z(self):\n        self.assertEqual(1, 1)'
put tests/test_z.py "$OK_Z"$'\nsys.stderr.write("ERROR: log line\\n")'; push_base
put tests/test_x.py "$OLD_T"$'\n    def test_c(self):\n        self.fail("new")\nimport sys\nsys.stderr.write("ERROR:  \\n")'; branch_with feature/ub
put tests/test_z.py $'import unittest\nclass T(unittest.TestCase):\n    def test_z(self):\n        self.assertEqual(1, 2)'; branch_with feature/ub-log
out="$(mc --branch feature/ub)"; rc=$?
assert_eq "$rc" "1" "머리 뒤가 빈칸뿐인 줄(탐지 경로): 옆의 새 실패가 rc 1 그대로다"
assert_grep "$out" '^- 이 브랜치에만 있는 실패 1개: .*: test_c ' "머리 뒤가 빈칸뿐인 줄(탐지 경로): 새 실패의 이름이 나온다"
out="$(mc --branch feature/ub-log)"; rc=$?
assert_eq "$rc" "1" "통과한 기준 단위의 ERROR: 줄: rc 1"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) 0개" "통과한 기준 단위의 ERROR: 줄: 고쳐진 실패가 있을 수 없으니 수를 그대로 보인다"

# 4 — test_command(node --test tap) · 목록을 건넨 대조는 고쳐짐을 재지 않았다고 말한다(이름 붙은 고쳐짐은 3 이 잰다)
mkrepo nd 'test_command: node --test --test-reporter=tap tests/a.test.js\n'
put tests/a.test.js $'const t = require("node:test"); const a = require("node:assert");\nt("one", () => a.equal(1, 2));\nt("two", () => a.equal(1, 1));'
push_base
put tests/a.test.js $'const t = require("node:test"); const a = require("node:assert");\nt("one", () => a.equal(1, 1));\nt("two", () => a.equal(1, 2));'
branch_with feature/nd
out="$(mc --branch feature/nd)"; rc=$?
assert_eq "$rc" "1" "test_command: 새 실패 → rc 1"
assert_contains "$out" "two" "test_command: 새 실패 이름(tap not ok)"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "test_command: 목록을 건넨 대조는 고쳐짐을 재지 않았다고 말한다"

# 5 — 이름을 못 뽑는 명령: 양쪽 다 빨강이면 빈 집합끼리 같다고 하지 않는다
mkrepo nn 'test_command: bash -c "exit 1"\n'; put a.txt a; push_base; put b.txt b; branch_with feature/nn
out="$(mc --branch feature/nn)"; rc=$?
assert_eq "$rc" "4" "이름 없는 명령 · 양쪽 빨강 → rc 4"
assert_contains "$out" "이름 대조 불가 — 단위 수준만" "이름 없는 명령: 단위 수준 공시"

# 5a — 기준 사본의 실패를 이름으로 읽지 못해도 합친 사본에서 읽은 새 실패는 버리지 않는다(정규식 없음)
OLDPAGE='echo "FAIL: login page renders"'; OLDERR='echo "ERROR: old thing"'
both_red() {  # both_red <이름> <기준의 본문> <합친 쪽의 본문> [테스트 명령 뒤의 인자…] — out · rc 를 낸다
  local n="$1" b="$2" m="$3"; shift 3
  mkrepo "$n"; put run.sh "$b"$'\nexit 1'; push_base
  put run.sh "$m"$'\nexit 1'; branch_with "feature/$n"
  out="$(mc --branch "feature/$n" --test-command "bash run.sh" "$@")"; rc=$?
}
both_red br-a "$OLDPAGE" "$OLDPAGE"$'\necho "FAIL: test_a (mod.Case.test_a)"'
assert_eq "$rc" "1" "기준 이름을 못 읽음(unittest): 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: test_a (mod.Case.test_a)" "기준 이름을 못 읽음(unittest): 새 실패의 이름"
assert_grep "$out" '^- 이름 대조 불가 — 단위 수준만 1개: \(test_command\)' "기준 이름을 못 읽음(unittest): 읽지 못한 기준 쪽 실패도 보인다"
both_red br-b "$OLDERR" "$OLDERR"$'\necho "FAILED tests/x.py::test_new - boom"'
assert_eq "$rc" "1" "기준 이름을 못 읽음(pytest): 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: tests/x.py::test_new" "기준 이름을 못 읽음(pytest): 새 실패의 이름"
both_red br-seen $'echo "FAIL: tests/x.py::test_old broke"' $'echo "FAIL: tests/x.py::test_old broke"\necho "FAILED tests/x.py::test_old - boom"'
assert_eq "$rc" "4" "기준 이름을 못 읽음(짝): 기준 출력에 같은 이름이 실패했다는 줄이 있으면 새 실패로 세지 않는다 → rc 4"
assert_contains "$out" "이 브랜치에만 있는 실패 0개" "기준 이름을 못 읽음(짝): 새 실패 0개"
assert_grep "$out" '^- 이름 대조 불가.*tests/x\.py::test_old( |$)' "기준 이름을 못 읽음(짝): 읽은 이름을 버리지 않고 보인다"
both_red br-longer $'echo "FAIL: tests/x.py::test_new_page"' $'echo "FAIL: tests/x.py::test_new_page"\necho "FAILED tests/x.py::test_new - boom"'
assert_eq "$rc" "1" "기준 이름을 못 읽음: 더 긴 다른 이름이 든 줄은 같은 이름이 아니다 → rc 1"
i=0
for okline in "test_a (mod.Case.test_a) ... ok" "ok 3 - test_a (mod.Case.test_a)" "  ✓ test_a (mod.Case.test_a)" \
  "test_a (mod.Case.test_a)" "test_a (mod.Case.test_a) ... skipped" "PASS: test_a (mod.Case.test_a)" \
  "test_a (mod.Case.test_a) ... ERROR:root:retrying"; do
  i=$((i + 1))
  both_red "br-ok$i" "echo '$okline'"$'\n'"$OLDPAGE" "$OLDPAGE"$'\necho "FAIL: test_a (mod.Case.test_a)"'
  assert_eq "$rc" "1" "기준 이름을 못 읽음: 기준에서 실패했다는 줄이 아니면 이름이 있어도 새 실패다 → rc 1(${okline})"
done
for okline in "tests/x.py::test_new PASSED [ 50%]" "PASSED tests/x.py::test_new" "[gw0] [ 50%] PASSED tests/x.py::test_new" \
  "ERROR: not found: /w/tests/x.py::test_new" "ERROR: file or directory not found: tests/x.py::test_new" \
  "tests/x.py::test_new ERROR retrying" "ERROR: found no collectors for /w/tests/x.py::test_new" "ERROR: no such test: tests/x.py::test_new" \
  "ERROR: tests/x.py::test_new not found" "tests/x.py::test_new PASSED, 0 FAILED" \
  "FAIL: tests/x.py::test_new[a]" "FAIL: tests/x.py::test_new-2" "tests/x.py::test_new[a] FAILED"; do
  i=$((i + 1))
  both_red "br-ok$i" "echo '$okline'"$'\n'"$OLDPAGE" "$OLDPAGE"$'\necho "FAILED tests/x.py::test_new - boom"'
  assert_eq "$rc" "1" "기준 이름을 못 읽음: 기준에서 실패했다는 줄이 아니면 이름이 있어도 새 실패다 → rc 1(${okline})"
done
for badline in "tests/x.py::test_new FAILED [ 50%]" "[gw0] [ 50%] FAILED tests/x.py::test_new" "tests/x.py::test_new ... ERROR" \
  "ERROR: tests/x.py::test_new"; do
  i=$((i + 1))
  both_red "br-bad$i" "echo '$badline'"$'\n'"$OLDPAGE" "$OLDPAGE"$'\necho "FAILED tests/x.py::test_new - boom"'
  assert_eq "$rc" "4" "기준 이름을 못 읽음(짝): 결과 자리에 실패 낱말이 있으면 새 실패로 세지 않는다 → rc 4(${badline})"
done
both_red br-page $'echo "  FAIL: login page"' $'echo "  FAIL: login page"\necho "  ✗ login"'
assert_eq "$rc" "1" "기준 이름을 못 읽음: 빈칸으로 이어지는 더 긴 이름은 같은 이름이 아니다 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: login" "빈칸으로 이어지는 더 긴 이름: 새 실패의 이름"
both_red br-notest 'echo "ERROR: no such test: tests/new.sh"' 'echo "FAILED tests/new.sh"' --test-failure-pattern '^FAILED (.+)$'
assert_eq "$rc" "1" "정규식을 정했을 때: 기준에 그 테스트가 없다는 줄은 실패했다는 줄이 아니다 → rc 1"
both_red br-indent 'echo "  ✗ a"' $'echo "  ✗ a"\necho "  FAIL: b"'
assert_eq "$rc" "4" "양쪽 다 실패: 합친 쪽에만 있는 들여쓴 FAIL: 줄 → rc 4"
assert_grep "$out" '^- 이름 대조 불가.*FAIL: b$' "양쪽 다 실패: 들여쓴 FAIL: 줄을 보인다"
both_red br-tally $'echo "  ✗ a"\necho "FAIL: 1"' $'echo "  ✗ a"\necho "FAIL: 2"'
assert_eq "$rc" "4" "양쪽 다 실패: 늘어난 집계는 버리지 않는다 → rc 4"
both_red br-line "$OLDPAGE" "$OLDPAGE"$'\necho "FAIL: other page renders"'
assert_eq "$rc" "4" "양쪽 다 이름을 못 읽음: rc 4"
assert_grep "$out" '^- 이름 대조 불가.*FAIL: other page renders$' "양쪽 다 이름을 못 읽음: 합친 사본에만 있는 줄을 보인다"
both_red br-mless $'echo "FAILED tests/x.py::test_old - boom"' 'echo crashed'
assert_eq "$rc" "4" "합친 쪽만 이름을 못 읽음: rc 4"
assert_grep "$out" '^- 이름 대조 불가.*tests/x\.py::test_old' "합친 쪽만 이름을 못 읽음: 기준에서 읽은 이름을 버리지 않는다"
both_red br-pat 'echo crashed' 'echo "BAD: beta"' --test-failure-pattern '^BAD: (.+)$'
assert_eq "$rc" "1" "정규식을 정했을 때도 기준 이름을 못 읽었다고 새 실패를 버리지 않는다 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: beta" "정규식을 정했을 때: 새 실패의 이름"
mkrepo br-pass; put run.sh "$OLDPAGE"$'\nexit 1'; push_base; put run.sh 'echo "FAILED tests/x.py::test_new - boom"'; branch_with feature/br-pass
out="$(mc --branch feature/br-pass --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "1" "합친 사본이 종료 코드 0 이어도 읽은 실패 이름은 버리지 않는다 → rc 1"
mkrepo br-odd; put run.sh 'echo "FAIL: 0"'; push_base
put run.sh $'echo "FAIL: 0"\necho "ERROR: log line"\necho "FAIL: test_new"'; branch_with feature/br-odd
put run.sh $'echo "FAIL: 0"\necho "ERROR: log line"'; branch_with feature/br-odd-same
out="$(mc --branch feature/br-odd --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "4" "합친 사본이 종료 코드 0 인데 새 FAIL: 줄을 냈으면 rc 4"
assert_grep "$out" '^- 이름 대조 불가 — 단위 수준만 1개: .*FAIL: test_new$' "종료 코드 0 의 새 FAIL: 줄: 그 줄만 보인다(ERROR: 로그 줄은 아니다)"
out="$(mc --branch feature/br-odd-same --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "0" "종료 코드 0 의 FAIL: 줄(짝): 기준 사본에도 있는 줄이면 rc 0"
mkrepo br-in; put run.sh 'exit 0'; push_base; put run.sh 'echo "  FAIL: b"'; branch_with feature/br-in
out="$(mc --branch feature/br-in --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "4" "종료 코드 0 의 들여쓴 FAIL: 줄 → rc 4"
assert_grep "$out" '^- 이름 대조 불가 — 단위 수준만 1개: .*FAIL: b$' "종료 코드 0 의 들여쓴 FAIL: 줄을 보인다"
mkrepo br-zero; put run.sh $'echo "FAIL: 1"\nexit 1'; push_base
put run.sh 'echo "FAIL: 0"'; branch_with feature/br-zero; put run.sh 'echo "FAIL: 0 / 12"'; branch_with feature/br-zero-of
put run.sh 'echo "FAIL:   0"'; branch_with feature/br-zero-pad
put run.sh 'echo "FAIL: 0 pages rendered"'; branch_with feature/br-zero-name
for b in br-zero br-zero-of br-zero-pad; do
  out="$(mc --branch "feature/$b" --test-command "bash run.sh")"; rc=$?
  assert_eq "$rc" "0" "종료 코드 0 의 실패 0 집계는 실패 줄이 아니다 → rc 0($b)"
  [ "$b" = br-zero-of ] && assert_eq "$(printf '%s\n' "$out" | sed '/^판정: /,$d' | grep -c 'FAIL: 0 / 12')" "1" "실패 0 집계: 뺀 줄을 판정 줄 위에 한 번 보인다"
done
out="$(mc --branch feature/br-zero-name --test-command "bash run.sh")"; rc=$?
assert_eq "$rc" "4" "실패 0 집계(짝): 0 으로 시작하는 실패 글은 버리지 않는다 → rc 4"
both_red br-zero-red $'echo "  ✗ a"\necho "FAIL: 3/12"' $'echo "  ✗ a"\necho "FAIL: 0/12"'
assert_eq "$rc $(printf '%s\n' "$out" | grep -c 'FAIL: 0/12')" "0 1" "양쪽 다 실패: 합친 쪽에만 있는 실패 0 집계는 판정에 쓰지 않고 보인다"
both_red br-zero-both $'echo "  ✗ a"\necho "FAIL: 0/12"' $'echo "  ✗ a"\necho "FAIL: 0/12"'
assert_eq "$rc $(printf '%s\n' "$out" | grep -c 'FAIL: 0/12')" "0 0" "양쪽 다 실패(짝): 두 사본에 같은 집계는 보이지 않는다"
mkrepo bz; put tests/__init__.py ''; ZERO_T=$'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        print("FAIL: %s/12")\n        self.fail("old")'
put tests/test_x.py "$(printf "$ZERO_T" 3)"; push_base; put tests/test_x.py "$(printf "$ZERO_T" 0)"; branch_with feature/bz
out="$(mc --branch feature/bz)"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -c 'FAIL: 0/12')" "0 1" "탐지 경로: 합친 쪽에만 있는 실패 0 집계는 판정에 쓰지 않고 보인다"
# 5b — 탐지 경로도 같다: 기준 단위의 실패를 이름으로 읽지 못했을 때
mkrepo bu; put tests/__init__.py ''
SPACED_ONLY=$'import unittest\nclass T(unittest.TestCase):\n    pass\nsetattr(T, "test_b(1, 2)", lambda self: self.fail("spaced"))'
put tests/test_x.py "$SPACED_ONLY"; push_base
put tests/test_x.py "$SPACED_ONLY"$'\nsetattr(T, "test_c", lambda self: self.fail("new"))'; branch_with feature/bu
out="$(mc --branch feature/bu)"; rc=$?
assert_eq "$rc" "1" "탐지 경로 · 기준 이름을 못 읽음: 새 실패 → rc 1"
assert_grep "$out" '^- 이 브랜치에만 있는 실패 1개: .*: test_c ' "탐지 경로 · 기준 이름을 못 읽음: 새 실패의 이름"
mkrepo bs; put tests/t.sh $'#!/usr/bin/env bash\necho "case a FAILED"\nexit 1'; chmod +x "$W/tests/t.sh"; push_base
put tests/t.sh $'#!/usr/bin/env bash\necho "  ✗ a"\necho "  ✗ b"\nexit 1'; branch_with feature/bs
out="$(mc --branch feature/bs)"; rc=$?
assert_eq "$rc" "1" "탐지 경로(셸) · 기준 이름을 못 읽음: 새 실패 → rc 1"
assert_grep "$out" '^- 이 브랜치에만 있는 실패 1개: tests/t\.sh: b$' "탐지 경로(셸): 기준에서도 실패했다는 이름은 세지 않는다"
assert_grep "$out" '^- 이름 대조 불가.*tests/t\.sh.*: a( |$)' "탐지 경로(셸): 세지 않은 이름도 보인다"

mkrepo bn; put tests/t.sh $'#!/usr/bin/env bash\nexit 127'; chmod +x "$W/tests/t.sh"; push_base
put tests/t.sh $'#!/usr/bin/env bash\necho "  ✗ brandnew"\nexit 1'; branch_with feature/bn
out="$(mc --branch feature/bn)"; rc=$?
assert_eq "$rc" "4" "탐지 경로 · 기준 단위가 못 돌았다: rc 4"
assert_grep "$out" '^- 이름 대조 불가.*tests/t\.sh.*brandnew' "탐지 경로 · 기준 단위가 못 돌았다: 합친 쪽에서 읽은 이름을 보인다"

# 6 — test_failure_pattern 이 이긴다
mkrepo pt 'test_command: bash run.sh\ntest_failure_pattern: "^BAD: (.+)$"\n'
put run.sh $'echo "BAD: alpha"\nexit 1'; push_base
put run.sh $'echo "BAD: alpha"\necho "BAD: beta"\nexit 1'; branch_with feature/pt
out="$(mc --branch feature/pt)"; rc=$?
assert_eq "$rc" "1" "test_failure_pattern: 새 이름 → rc 1"
assert_contains "$out" "beta" "test_failure_pattern: 새 이름 beta"
assert_contains "$out" "무엇을 돌렸나: test_command(\`bash run.sh\`) — 출처 로드맵" "로드맵 값이면 출처가 로드맵이다"
assert_not_contains "$out" "레포 설정 파일(.devbrew.md)에 올린다" "로드맵 값이면 올리자는 줄이 없다"

# 6a — test_command · 정규식 없음: 이미 있던 pytest 실패 옆의 새 ✗ 실패도 센다(알려진 꼴을 전부 센다 — 첫 꼴만이 아니다)
mkrepo mx 'test_command: bash run.sh\n'
put run.sh $'echo "FAILED a.py::old - x"\nexit 1'; push_base
put run.sh $'echo "FAILED a.py::old - x"\necho "  ✗ 새 셸 실패"\nexit 1'; branch_with feature/mx
out="$(mc --branch feature/mx)"; rc=$?
assert_eq "$rc" "1" "섞인 꼴: 이미 있던 pytest 실패 옆의 새 ✗ 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: 새 셸 실패" "섞인 꼴: 새 이름은 ✗ 줄의 것"
assert_contains "$out" "양쪽 다 있는 실패 1개: a.py::old" "섞인 꼴: 이미 있던 pytest 실패는 양쪽 다 있는 실패다"
assert_not_contains "$out" "예전 판이 적은 테스트 명령 줄" "기계 상태에 옛 레포 설정 줄이 없으면 알리지 않는다"

# 6b — AC4: 기계 상태 `## 레포 설정` 에 적은 값은 읽지 않는다 — 검사받는 하위 agent 도 쓸 수 있는 파일이다.
#       늘 통과하는 명령을 적어 두어도 탐지한 러너가 돌아 새 실패를 잡는다(이 장면은 그 명령이 이기면 rc 0 이 된다).
machine() {  # machine <글> — 이 레포 로드맵의 기계 상태 파일을 그 글로 쓴다
  (cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import conductor_state as cs, state_path as s
p = cs.machine_path(s.state_root(), sys.argv[2]); p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(sys.argv[3], encoding="utf-8")' "$ROOT/plugins/spec-distill/scripts" "$RM" "$1")
}
mkrepo mt; put tests/__init__.py ''
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 1)'
push_base
put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertEqual(1, 2)'
branch_with feature/mt
machine "$(printf -- '---\ntype: conductor-machine\nroadmap: %s\n---\n\n## 레포 설정\n\n- test_command · bash -c "exit 0"\n- test_failure_pattern · ^NOPE: (.+)$\n' "$RM")"
out="$(mc --branch feature/mt)"; rc=$?
assert_eq "$rc" "1" "기계 상태의 test_command(늘 통과)를 돌리지 않는다 — 탐지한 러너가 새 실패를 잡는다 → rc 1"
assert_contains "$out" "무엇을 돌렸나: 탐지한 러너" "기계 상태 값이 아니라 탐지 경로가 돈다"
assert_not_contains "$out" "exit 0" "기계 상태의 명령 글이 출력 어디에도 없다"
assert_not_contains "$out" "기계 상태(임시)" "기계 상태 출처 표기가 없다"
assert_contains "$out" "예전 판이 적은 테스트 명령 줄" "옛 레포 설정 줄을 조용히 버리지 않고 읽지 않는다고 알린다"
assert_contains "$out" "사용자에게 다시 물어 --test-command 로 넘기거나" "옛 줄 알림: 답은 다시 물어 인자로 넘긴다"
assert_contains "$out" "(\`## 레포 설정\`)이 남아 있다" "옛 줄 알림: 스위트 대조는 쓰지 않으므로 줄이 남아 있다고 말한다"
assert_not_contains "$out" "을 지웠다" "옛 줄 알림: 스위트 대조는 지웠다고 말하지 않는다"
machine "$(printf -- '---\ntype: conductor-machine\nroadmap: %s\n---\n\n## 레포 설정\n\n- 깨진 줄\n' "$RM")"
out="$(mc --branch feature/mt)"; rc=$?
assert_eq "$rc" "1" "기계 상태의 레포 설정 절이 깨져 있어도 읽지 않으므로 대조가 돈다 → rc 1"
mkrepo bp 'test_command: bash run.sh\ntest_failure_pattern: "["\n'
put run.sh $'echo "not ok 1 - alpha"\nexit 1'; push_base; put b.txt b; branch_with feature/bp
out="$(mc --branch feature/bp)"; rc=$?
assert_eq "$rc" "3" "컴파일되지 않는 test_failure_pattern → rc 3"
assert_contains "$out" "test_failure_pattern 정규식이 깨졌다 — 출처 로드맵: " "깨진 정규식 사유 문구와 출처(run 이 pattern_error 를 부른다 — 내부 오류 rc 3 과 가른다)"
mkrepo rp 'test_command: bash run.sh\n'
put .devbrew.md $'---\ntest_failure_pattern: "^BAD: (.+)$"\n---'
put run.sh $'echo "BAD: alpha"\nexit 1'; push_base
put run.sh $'echo "BAD: alpha"\necho "BAD: beta"\nexit 1'; branch_with feature/rp
out="$(mc --branch feature/rp)"; rc=$?
at="$(g rev-parse origin/HEAD | cut -c1-8)"
assert_eq "$rc" "1" "로드맵에 없고 레포 설정 파일에 있는 정규식으로 새 이름을 가른다 → rc 1"
assert_contains "$out" "beta" "레포 설정 파일의 정규식: 새 이름 beta"
assert_contains "$out" "실패 이름 정규식: test_failure_pattern(\`^BAD: (.+)$\`) — 출처 레포 설정@${at}" "정규식 출처가 레포 설정@<기본 브랜치 커밋 8자>다"

# 7 — 테스트 없음 → 7 · 러너 없는 테스트 파일 → 6
mkrepo none; put README.md r; push_base; put x.txt x; branch_with feature/none
out="$(mc --branch feature/none)"; rc=$?
assert_eq "$rc" "7" "테스트 없음 → rc 7"
assert_contains "$out" "스위트 대조 없음" "테스트 없음 공시"
mkrepo ask; put tests/t.sh $'#!/usr/bin/env bash\nexit 0'; push_base; put x.txt x; branch_with feature/ask
out="$(mc --branch feature/ask)"; rc=$?
assert_eq "$rc" "6" "실행 비트 없는 셸 테스트만 → rc 6(묻는 자리)"
assert_contains "$out" "test_command" "묻는 자리: 로드맵 frontmatter 키를 말한다"
assert_contains "$out" "레포 설정 파일(.devbrew.md)에 올린다" "묻는 자리: 정한 값은 레포 설정 파일에 올린다"

# 7a — 종료 코드 6 의 답: 리더가 사용자 답을 이 호출의 인자로만 넘긴다(기계 상태에 적지 않는다)
mkrepo an; put tests/t.sh $'echo "not ok 1 - alpha"\nexit 1'; push_base
put tests/t.sh $'echo "not ok 1 - alpha"\necho "not ok 2 - gamma"\nexit 1'; branch_with feature/an
out="$(mc --branch feature/an)"; rc=$?
assert_eq "$rc" "6" "인자 없음: 러너 없는 테스트 파일 → rc 6(전제)"
out="$(mc --branch feature/an --test-command "bash tests/t.sh")"; rc=$?
assert_eq "$rc" "1" "--test-command: 사용자 답의 명령을 돌려 새 실패 → rc 1"
assert_contains "$out" "gamma" "--test-command: 새 이름 gamma"
assert_contains "$out" "무엇을 돌렸나: test_command(\`bash tests/t.sh\`) — 출처 이 호출의 인자(사용자 답)" "--test-command: 무엇을 돌렸나에 출처가 이 호출의 인자다"
assert_contains "$out" "test_command 를 이 호출의 인자(사용자 답)에서 읽었다 — 이 값을 레포 설정 파일(.devbrew.md)에 올린다" "--test-command: 레포 설정 파일에 올리자고 알린다"
out="$(mc --branch feature/an)"; rc=$?
assert_eq "$rc" "6" "--test-command 는 그 호출에만 쓴다 — 인자 없이 다시 돌면 rc 6"
out="$(mc --branch feature/an --test-command "bash tests/t.sh" --test-failure-pattern '^not ok [0-9]+ - ([a-z]+)$')"; rc=$?
assert_eq "$rc" "1" "--test-failure-pattern: 정규식으로 가른 새 이름 → rc 1"
assert_contains "$out" "실패 이름 정규식: test_failure_pattern(\`^not ok [0-9]+ - ([a-z]+)\$\`) — 출처 이 호출의 인자(사용자 답)" "--test-failure-pattern: 출처가 이 호출의 인자다"
out="$(mc --branch feature/an --test-failure-pattern '^x$')"; rc=$?
assert_eq "$rc" "3" "--test-failure-pattern 만(돌릴 명령 없음) → rc 3"
assert_contains "$out" "테스트 명령과 함께만" "정규식만 준 사유"
assert_not_contains "$out" "레포 설정 파일(.devbrew.md)에 올린다" "정규식만: 쓰지 못할 값을 올리자고 먼저 알리지 않는다"
out="$(mc --branch feature/an --test-command "bash tests/t.sh" --test-failure-pattern '[')"; rc=$?
assert_not_contains "$out" "레포 설정 파일(.devbrew.md)에 올린다" "깨진 정규식: 거부하기 전에 올리자고 알리지 않는다"
out="$(mc --branch feature/an --test-command "bash tests/t.sh" --test-failure-pattern '')"; rc=$?
assert_eq "$rc" "3" "빈 --test-failure-pattern → rc 3"
assert_not_contains "$out" "레포 설정 파일(.devbrew.md)에 올린다" "빈 정규식: 명령 값도 올리자고 먼저 알리지 않는다"
# 7b — 두 사본의 경로 글자(끝에서 끝): 같은 실패는 갈리지 않고, 경로를 기대하는 사용자 정규식은 원래 출력에 맞춘다
mkrepo pp; put run.sh $'echo "  ✗ broken at $PWD/x"\necho "  ✗ tmp $TMPDIR/y"\necho "FAIL: test_old"\nexit 1'; push_base
put run.sh $'echo "  ✗ broken at $PWD/x"\necho "  ✗ tmp $TMPDIR/y"\necho "FAIL: test_old"\necho "FAIL: $PWD/tests/test_new"\nexit 1'; branch_with feature/pp
out="$(mc --branch feature/pp --test-command "bash run.sh" --test-failure-pattern '^  ✗ (.+)$')"; rc=$?
assert_eq "$rc" "0" "사본 · 임시 폴더 경로가 든 같은 실패는 새 실패가 아니다 → rc 0"
assert_contains "$out" "이 브랜치에만 있는 실패 0개" "경로만 다른 같은 실패를 새 실패로 세지 않는다"
out="$(mc --branch feature/pp --test-command "bash run.sh" --test-failure-pattern '^FAIL: (?:/\S+/)?(test_\w+)$')"; rc=$?
assert_eq "$rc" "1" "절대 경로를 기대하는 정규식: 원래 출력에서 이름을 뽑아 새 실패를 잡는다 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: test_new" "경로가 붙은 새 실패의 이름"
out="$(mc --branch feature/an --test-command "")"; rc=$?
assert_eq "$rc" "3" "빈 --test-command → rc 3"
assert_contains "$out" "--test-command 값이 비었다" "빈 인자 사유"
out="$(mc --branch feature/an --test-command "bash tests/t.sh" --test-failure-pattern '[')"; rc=$?
assert_eq "$rc" "3" "깨진 --test-failure-pattern → rc 3"
assert_contains "$out" "test_failure_pattern 정규식이 깨졌다 — 출처 이 호출의 인자(사용자 답): " "깨진 인자 정규식 사유와 출처"
W="$T/pt"; out="$(mc --branch feature/pt --test-command "bash -c 'exit 0'")"; rc=$?
assert_eq "$rc" "0" "인자가 로드맵 값보다 앞선다(그 호출만)"
assert_contains "$out" "로드맵의 test_command(\`bash run.sh\`) 대신 이 호출의 인자를 쓴다" "인자가 설정 값을 대신하면 그 값과 출처를 알린다"

# 7b — 테스트 파일 수를 못 세면 「스위트 대조 없음」 이 아니라 검사 불가(rc 3)
mkrepo cn; put README.md r; push_base; put x.txt x; branch_with feature/cn
out="$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
m.test_file_count = lambda tree: None
sys.exit(m.main(["run", "--roadmap", sys.argv[2], "--no-fetch", "--branch", "feature/cn"]))' "$ROOT/plugins/spec-distill/scripts" "$RM" 2>&1)"; rc=$?
assert_eq "$rc" "3" "파일 수를 못 셈 → rc 3(0 으로 접지 않는다)"
assert_contains "$out" "테스트 파일 수를 세지 못했다" "파일 수 못 셈 사유"

# 7c — 예상 못 한 예외는 rc 3 + 내부 오류 줄(파이썬 기본 rc 1 은 「새 실패 있음」)
out="$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
def boom(*a, **k): raise ValueError("x")
m.compare_detected = boom
sys.exit(m.main(["run", "--roadmap", sys.argv[2], "--no-fetch", "--branch", "feature/cn"]))' "$ROOT/plugins/spec-distill/scripts" "$RM" 2>&1)"; rc=$?
assert_eq "$rc" "3" "내부 오류 → rc 3"
assert_contains "$out" "내부 오류: ValueError: x" "내부 오류 줄"

# 8 — 잠금: 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트와 같은 공유 스위트 잠금(리더 수리 2). 살아 있는 주인이면 5, 죽은 주인이면 풀고 간다
LOCKD="$(cd "$T/ut" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import conductor_state as cs, suite_lock as sl, state_path as s; print(sl.lock_path(cs.machine_dir(s.state_root(), sys.argv[2])))' "$ROOT/plugins/spec-distill/scripts" "$RM")"
LEDGER_LOCK="$(cd "$T/ut" && python3 "$ROOT/plugins/spec-distill/scripts/conductor_ledger.py" suite-lock --roadmap "$RM" | head -1)"
assert_eq "$LEDGER_LOCK" "$LOCKD" "스위트 대조와 담당자에게 싣는 경로(ledger suite-lock)가 같은 잠금이다"
case "$LOCKD" in */files/suite-lock) ok "잠금은 기계 상태 자원 폴더 아래에서 도출한다" ;; *) no "잠금 경로가 기계 상태 자원 폴더 아래가 아니다: $LOCKD" ;; esac
mkdir -p "$LOCKD"; printf '%s x\n' "$$" > "$LOCKD/owner"
W="$T/ut"; out="$(mc --branch feature/ut)"; rc=$?
assert_eq "$rc" "5" "살아 있는 잠금 → rc 5"
assert_contains "$out" "잡은 시각" "바쁜 잠금은 주인 · 잡은 시각을 보인다(잠금 대기는 줄)"
printf 'r2a-plan2-impl 2026-10-19 08:07\n' > "$LOCKD/owner"; touch -t 202610190807 "$LOCKD"
out="$(mc --branch feature/ut)"; rc=$?
assert_eq "$rc" "5" "프로세스 번호 없는 주인(사람 · 다른 도구가 쓴 잠금)은 오래돼도 훔치지 않는다 → rc 5"
assert_contains "$out" "r2a-plan2-impl" "그 주인을 보인다"
assert_eq "$(cat "$LOCKD/owner")" "r2a-plan2-impl 2026-10-19 08:07" "남의 잠금을 그대로 둔다"
assert_not_contains "$out" "다른 스위트가 도는 중" "주인이 살았는지 모르는 잠금을 도는 중이라고 하지 않는다(번호 없는 주인)"
printf '\377\376 x\n' > "$LOCKD/owner"; touch -t 202610190807 "$LOCKD"
out="$(mc --branch feature/ut)"; rc=$?
assert_eq "$rc" "5" "읽지 못한 주인 기록 → rc 5"
assert_not_contains "$out" "다른 스위트가 도는 중" "읽지 못한 주인 기록: 다른 스위트가 도는 중이라고 하지 않는다"
assert_contains "$out" "UnicodeDecodeError" "읽지 못한 주인 기록: 까닭을 보인다"
assert_contains "$out" "$LOCKD" "읽지 못한 주인 기록: 사람이 볼 잠금 폴더를 댄다"
printf '%s x\n' "$$" > "$LOCKD/owner"
out="$(mc --branch feature/ut)"
assert_contains "$out" "다른 스위트가 도는 중" "양의 짝: 산 주인이면 도는 중이라고 한다"
out="$(cd "$W" && python3 "$MC" run --roadmap "$RM" --no-fetch --branch feature/ut --wait 1 2>&1)"; rc=$?
assert_eq "$rc" "5" "--wait 안에 못 잡으면 rc 5"
assert_contains "$out" "기다린다(줄)" "--wait 는 줄을 선다고 알린다"
printf '999999 x\n' > "$LOCKD/owner"
chmod 555 "$(dirname "$LOCKD")"
out="$(mc --branch feature/ut)"; rc=$?
chmod 755 "$(dirname "$LOCKD")"
assert_eq "$rc" "3" "죽은 주인의 잠금을 옮기지 못하면(부모 권한) rc 3 — 「다른 스위트가 도는 중」(5)이 아니다"
assert_contains "$out" "주인 없는 잠금을 옮기지 못했다" "옮기지 못한 사유를 보인다"
assert_not_contains "$out" "다른 스위트가 도는 중" "기다려도 풀리지 않는 잠금을 바쁘다고 하지 않는다"
out="$(mc --branch feature/ut)"; rc=$?
assert_contains "$out" "주인 없는 잠금을 풀었다" "죽은 주인의 잠금은 알리고 푼다"
assert_eq "$rc" "1" "잠금을 푼 뒤 대조가 돈다"
[ -d "$LOCKD" ] && no "대조가 끝난 뒤 잠금이 남았다" || ok "대조가 끝나면 잠금을 푼다"

# 9 — 합칠 수 없음 · 기본 브랜치 모름 · 사본 남기기
mkrepo cf; put a.txt one; push_base
g checkout -q -b feature/cf; put a.txt two; g add -A; g commit -qm cf; g checkout -q trunk
put a.txt three; g add -A; g commit -qm main3; g push -q origin trunk
out="$(mc --branch feature/cf)"; rc=$?
assert_eq "$rc" "3" "충돌 → rc 3"
assert_contains "$out" "합칠 수 없다 — 충돌 파일: a.txt" "충돌 파일을 보인다"
W="$T/ut"; out="$(mc --branch feature/ut --keep-merged)"; rc=$?
kept="$(printf '%s\n' "$out" | sed -n 's/^남긴 사본: //p')"
[ -n "$kept" ] && [ -d "$kept" ] && ok "사본 남기기: 경로가 있다" || no "사본 남기기: 남긴 사본이 없다"
assert_eq "$(git -C "$W" worktree list | wc -l | tr -d ' ')" "2" "사본 남기기: 합친 사본 하나만 남는다"
assert_eq "$(ls -A "$(dirname "$kept")" | tr '\n' ' ')" "merged " "사본 남기기: 실행 폴더에는 합친 사본만 남는다(임시 폴더 · 결과 파일은 지운다)"
# 9b — 주인 기록: 일회용 사본을 만들 때 적고 지울 때 지운다(AC4a). 남긴 사본은 기록이 남고 base 쪽은 없다.
owner_keys() { git -C "$W" config --local --name-only --get-regexp '^devbrew\.worktree\.' 2>/dev/null; }
assert_contains "$(owner_keys)" "merged.purpose" "주인 기록: 남긴 합친 사본의 키가 있다"
assert_eq "$(git -C "$W" config --local --get devbrew.worktree.merged.purpose)" "merge-check" "주인 기록: 목적이 merge-check 다"
assert_eq "$(owner_keys | grep -c '^devbrew\.worktree\.base\.')" "0" "주인 기록: 지운 base 사본의 키는 없다"
# 숫자 꼬리 고아 키(merged1)가 있어도 지우기 전에 잡아 둔 관리 이름으로 그 기록만 지운다
git -C "$W" config devbrew.worktree.merged1.purpose orphan
err="$(python3 -c 'import sys, pathlib; sys.path.insert(0, sys.argv[1]); import merge_check as m
k = pathlib.Path(sys.argv[3]); m.drop_copy(pathlib.Path(sys.argv[2]), k, k.parent)' "$ROOT/plugins/spec-distill/scripts" "$W" "$kept" 2>&1 >/dev/null)"
assert_eq "$err" "" "주인 기록: 관리 이름을 잡아 지우면 후보가 여럿이라는 경고가 없다"
assert_eq "$(owner_keys)" "devbrew.worktree.merged1.purpose" "주인 기록: drop_copy 로 지운 쪽은 키가 없고 고아 키는 그대로다"
git -C "$W" config --unset devbrew.worktree.merged1.purpose
# 만든 적 없는 사본(일찍 멈춘 실행)을 지우려 할 때는 남은 고아 키를 짐작으로 지우지 않는다
git -C "$W" config devbrew.worktree.merged.purpose orphan
err="$(python3 -c 'import sys, pathlib; sys.path.insert(0, sys.argv[1]); import merge_check as m
w = pathlib.Path(sys.argv[3]); m.drop_copy(pathlib.Path(sys.argv[2]), w / "merged", w)' "$ROOT/plugins/spec-distill/scripts" "$W" "$T/never-made" 2>&1 >/dev/null)"
assert_eq "$err" "" "주인 기록: 만든 적 없는 사본을 지울 때 경고가 없다"
assert_eq "$(owner_keys)" "devbrew.worktree.merged.purpose" "주인 기록: 만든 적 없는 사본을 지울 때 고아 키는 그대로다"
git -C "$W" config --unset devbrew.worktree.merged.purpose
# 9c — 주인 기록을 남기지 못해도(own 이 rc 4) 사본 둘은 만들어지고 경고만 한 줄씩 낸다(AC5)
out="$(python3 -c 'import sys, pathlib; from unittest import mock; sys.path.insert(0, sys.argv[1]); import merge_check as m, workspace
root, work = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
with mock.patch.object(workspace, "own", return_value=(4, "잠금")):
    base, merged = m.make_copies(root, work, "feature/ut")[:2]
print("copies", base.is_dir(), merged.is_dir())
for d in (base, merged):
    m.drop_copy(root, d, work)' "$ROOT/plugins/spec-distill/scripts" "$W" "$T/own-fails" 2>"$T/own-fails.err")"; rc=$?
assert_eq "$rc" "0" "주인 기록 실패: 사본 만들기가 끝까지 간다"
assert_contains "$out" "copies True True" "주인 기록 실패: 사본 둘이 만들어진다"
assert_eq "$(grep -c '잠금' "$T/own-fails.err")" "2" "주인 기록 실패: 사본마다 경고 한 줄"
assert_eq "$(wc -l < "$T/own-fails.err" | tr -d ' ')" "2" "주인 기록 실패: 경고 밖의 표준 오류는 없다"
# 9d — git 이 지우지 못한 사본: 폴더가 남았으면 경로를 대고 prune 을 권하지 않는다. 폴더를 지웠으면 prune 을 안내한다(양의 짝)
drop_broken() {  # drop_broken <실행 폴더> <shut|nogit> — 사본을 만들어 망가뜨리고 drop_copy 를 부른다. 권한은 어느 경우든 되돌린다
  python3 -c 'import pathlib, sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
root, work = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
d = work / "merged"; shut = d / "shut"
rc, _o, err = m.git(root, "worktree", "add", "--detach", str(d), "HEAD")
assert rc == 0, err
m.owner_record.record("own", d, purpose="merge-check")
if sys.argv[4] == "nogit":
    (d / ".git").write_text("gitdir: /no-such-dir\n", encoding="utf-8")
    m.drop_copy(root, d, work)
else:
    shut.mkdir(); (shut / "f").write_text("x", encoding="utf-8"); shut.chmod(0)
    try:
        m.drop_copy(root, d, work)
    finally:
        shut.chmod(0o755)' "$ROOT/plugins/spec-distill/scripts" "$W" "$1" "$2"
}
if [ "$(id -u)" != 0 ]; then
  out="$(drop_broken "$T/stuck" shut 2>&1)"; rc=$?
  assert_eq "$rc $([ -d "$T/stuck/merged" ] && echo 남음)" "0 남음" "지우지 못한 사본: 준비 — 폴더가 남았다"
  assert_contains "$out" "$Tn/stuck/merged" "지우지 못한 사본: 남은 경로를 댄다"
  assert_not_contains "$out" "prune" "지우지 못한 사본: prune 을 권하지 않는다"
  assert_eq "$(git -C "$W" config --local --get devbrew.worktree.merged.purpose)" "merge-check" "지우지 못한 사본: 폴더가 남았으면 주인 기록도 남긴다"
  rm -rf "$T/stuck"; git -C "$W" worktree prune
  git -C "$W" config --remove-section devbrew.worktree.merged
else
  echo "  - 건너뜀(root): 지울 수 없는 폴더를 만들지 못한다"
fi
out="$(drop_broken "$T/nogit" nogit 2>"$T/nogit.err")"; rc=$?
assert_eq "$rc $([ -e "$T/nogit/merged" ] || echo 없음)" "0 없음" "폴더만 지운 사본: 준비 — 폴더가 없다"
assert_contains "$out" "git worktree prune" "폴더만 지운 사본: 남은 등록을 지우는 명령을 안내한다"
assert_contains "$(cat "$T/nogit.err")" "fatal: not a git repository" "관리 이름을 읽지 못함: git 의 사유를 보인다"
assert_not_contains "$(cat "$T/nogit.err")" "지우지 못했다" "관리 이름을 읽지 못함: 주인 기록을 지우지 못했다고 하지 않는다"
assert_eq "$(owner_keys)" "" "관리 이름을 읽지 못함: 주인 기록은 경로로 찾아 지웠다"
git -C "$W" worktree prune
g remote set-head origin -d
out="$(mc --branch feature/ut)"; rc=$?
assert_eq "$rc" "3" "origin/HEAD 없음 → rc 3"
assert_contains "$out" "origin/HEAD 가 없다" "기본 브랜치 모름 사유"

# 9d — 이미 합쳐 둔 커밋(--tested): 여러 브랜치를 차례로 합친 커밋을 새로 합치지 않고 그대로 시험한다
mkrepo st 'test_command: test -f s1.txt && test -f s2.txt\n'; put README.md r; push_base
for n in s1 s2 s3; do put "$n.txt" "$n"; branch_with "feature/$n"; done
g checkout -q --detach trunk; for n in s1 s2; do g merge -q --no-ff --no-edit "feature/$n"; done
TOP="$(g rev-parse HEAD)"; g update-ref refs/sim/top "$TOP"; g checkout -q trunk
out="$(mc --branch feature/s2)"; rc=$?
[ "$rc" -ne 0 ] && ok "쌓은 커밋: 바탕 — s2 만 합치면 통과하지 못한다" || no "쌓은 커밋: 바탕 — s2 만 합쳐도 통과한다"
out="$(mc --branch feature/s2 --tested "$TOP")"; rc=$?
assert_eq "$rc" "0" "쌓은 커밋: 그 커밋을 그대로 시험한다"
assert_eq "$(headline "$out" feature/s2 '.*')" "1" "쌓은 커밋: 머리 줄의 꼴이 그대로다"
assert_contains "$out" "합친 사본(${TOP:0:8})" "쌓은 커밋: 머리 줄이 그 커밋을 가리킨다"
assert_eq "$(printf '%s\n' "$out" | grep -c "^- 시험한 커밋: $TOP")" "1" "쌓은 커밋: 합쳐 둔 커밋을 시험한 출력이라고 남긴다"
assert_eq "$(mc --branch feature/s1 | grep -c '^- 시험한 커밋: ')" "0" "쌓은 커밋: 새로 합친 실행에는 그 줄이 없다"
out="$(mc --branch feature/s2 --tested "$TOP" --keep-merged)"; kept="$(printf '%s\n' "$out" | sed -n 's/^남긴 사본: //p')"
assert_eq "$(git -C "$kept" rev-parse HEAD 2>/dev/null)" "$TOP" "쌓은 커밋: 남긴 사본이 그 커밋이다"
[ -z "$kept" ] || g worktree remove --force "$kept"
out="$(mc --branch feature/s3 --tested "$TOP")"; rc=$?
assert_eq "$rc" "3" "쌓은 커밋: 브랜치 끝이 들어 있지 않으면 멈춘다"
assert_contains "$out" "$(g rev-parse feature/s3 | cut -c1-8)" "쌓은 커밋: 들어 있지 않은 브랜치 끝을 보인다"
g tag -a -m t st-tag "$TOP"
for v in "" "${TOP:0:8}" feature/s2 "$(printf '%040d' 0)" "$(g rev-parse st-tag)"; do
  out="$(mc --branch feature/s2 --tested "$v")"; rc=$?
  assert_eq "$rc $(headline "$out" feature/s2 '.*')" "3 0" "쌓은 커밋: 쓸 수 없는 값 「${v}」 이면 시험하지 않는다"
done
printf '%s\n' "$TOP" > "$W/.git/shallow"   # 이력이 잘린 클론 — 조상이 아니라는 git 의 답을 믿을 수 없다
out="$(mc --branch feature/s2 --tested "$TOP")"; rc=$?; rm -f "$W/.git/shallow"
assert_eq "$rc" "3" "쌓은 커밋: 얕은 클론이면 멈춘다"
assert_contains "$out" "확인하지 못했다" "쌓은 커밋: 얕은 클론이면 확인하지 못했다고 한다"
assert_not_contains "$out" "들어 있지 않다" "쌓은 커밋: 얕은 클론이면 들어 있지 않다고 하지 않는다"
put more.txt more; g add -A; g commit -qm more; g push -q origin trunk
out="$(mc --branch feature/s2 --tested "$TOP")"; rc=$?
assert_eq "$rc" "3" "쌓은 커밋: 지금 기본 브랜치 끝이 들어 있지 않으면 멈춘다"
assert_contains "$out" "$(g rev-parse trunk | cut -c1-8)" "쌓은 커밋: 들어 있지 않은 기본 브랜치 끝을 보인다"
# 잠금을 기다리는 동안 남이 기본 브랜치를 옮긴다 — 시작할 때 받은 것이 아니라 잠금을 잡은 뒤의 끝과 견준다
g checkout -q --detach trunk; for n in s1 s2; do g merge -q --no-ff --no-edit "feature/$n"; done
TOP="$(g rev-parse HEAD)"; g update-ref refs/sim/top "$TOP"; g checkout -q trunk
live() { (cd "$W" && python3 "$MC" run --roadmap "$RM" --branch feature/s2 --tested "$TOP" "$@" 2>&1); }   # 원격을 받는 실행
out="$(live)"; rc=$?
assert_eq "$rc" "0" "쌓은 커밋: 원격을 받아도 그대로면 시험한다"
race() {  # race <명령…> — 남이 잠금을 쥔 동안 실행(더할 인자는 RACE_ARG)을 기다리게 하고, 명령을 돌린 뒤 잠금을 푼다. 종료 코드는 rc, 출력은 st-out
  rm -f "$T/st-held" "$T/st-go" "$T/st-out"   # 앞 장면의 출력이 남으면 아직 기다리지 않는 실행을 기다린다고 읽는다
  (cd "$W" && exec python3 - "$ROOT/plugins/spec-distill/scripts" "$RM" "$T/st-held" "$T/st-go" <<'PY'
import os, sys, time
sys.path.insert(0, sys.argv[1])
import conductor_state as cs, suite_lock as sl, state_path as sp
lock = sl.lock_path(cs.machine_dir(sp.state_root(), sys.argv[2]))
sl.take(lock, "other", 0)
open(sys.argv[3], "w").close()
end = time.time() + 120
while not os.path.exists(sys.argv[4]) and time.time() < end:
    time.sleep(0.1)
sl.drop(lock)
PY
  ) & holder=$!
  i=0; while [ ! -e "$T/st-held" ] && [ "$i" -lt 300 ]; do sleep 0.1; i=$((i+1)); done
  PYTHONUNBUFFERED=1 live --wait 120 ${RACE_ARG:-} > "$T/st-out" & waiter=$!   # 기다린다는 줄을 바로 읽는다
  i=0; while ! grep -q '기다린다(줄)' "$T/st-out" && [ "$i" -lt 300 ]; do sleep 0.1; i=$((i+1)); done
  assert_contains "$(cat "$T/st-out")" "기다린다(줄)" "쌓은 커밋: 바탕 — 잠금을 기다리는 중이다"
  "$@"; : > "$T/st-go"
  wait "$waiter"; rc=$?; wait "$holder"
}
git -C "$T/st.git" branch release trunk
race git -C "$T/st.git" symbolic-ref HEAD refs/heads/release
git -C "$T/st.git" symbolic-ref HEAD refs/heads/trunk
assert_eq "$rc" "3" "쌓은 커밋: 기다리는 동안 원격의 기본 브랜치가 다른 브랜치로 바뀌었으면 멈춘다"
assert_contains "$(cat "$T/st-out")" "release" "쌓은 커밋: 바뀐 기본 브랜치의 이름을 보인다"
FRONT="$(g rev-parse "$TOP^")"   # 앞 PR 까지 합친 커밋 — 시험할 커밋에 이미 들어 있어 포함 관계로는 걸리지 않는다
RACE_ARG=--no-fetch race g update-ref refs/remotes/origin/trunk "$FRONT"   # 같은 레포의 다른 작업 폴더가 원격을 받았다
g update-ref refs/remotes/origin/trunk "$(g rev-parse trunk)"
assert_eq "$rc" "3" "쌓은 커밋: 원격을 받지 않는 실행도 기다리는 동안 기본 브랜치가 움직였으면 멈춘다"
assert_contains "$(cat "$T/st-out")" "${FRONT:0:8}" "쌓은 커밋: 원격을 받지 않는 실행도 움직인 끝을 보인다"
race git -C "$T/st.git" symbolic-ref HEAD refs/heads/gone
assert_eq "$rc" "3" "쌓은 커밋: 기다린 뒤 원격의 기본 브랜치를 확인하지 못하면 멈춘다"
assert_not_contains "$(cat "$T/st-out")" "브랜치 trunk 을 썼다" "쌓은 커밋: 멈췄으면 로컬 기본 브랜치를 썼다고 하지 않는다"
out="$(live)"; rc=$?; git -C "$T/st.git" symbolic-ref HEAD refs/heads/trunk
assert_eq "$rc" "3" "쌓은 커밋: 시작할 때 원격의 기본 브랜치를 확인하지 못해도 멈춘다"
assert_contains "$out" "시험하지 않았다" "쌓은 커밋: 시험하지 않았다고 한다"
assert_not_contains "$out" "브랜치 trunk 을 썼다" "쌓은 커밋: 시작할 때도 썼다고 하지 않는다"
g config remote.origin.fetch '+refs/heads/feature/*:refs/remotes/origin/feature/*'   # 기본 브랜치를 받지 않는 클론
race git -C "$T/st.git" fetch -q "$W" "$FRONT:refs/heads/trunk"
assert_eq "$rc" "3" "쌓은 커밋: 기다리는 동안 앞 PR 이 머지됐으면 멈춘다 — 테스트 명령을 옛 기본 브랜치에서 읽었다"
assert_contains "$(cat "$T/st-out")" "${FRONT:0:8}" "쌓은 커밋: 움직인 기본 브랜치 끝을 보인다"
out="$(live)"; rc=$?
assert_eq "$rc" "0" "쌓은 커밋: 다시 부르면 움직인 기본 브랜치로 시험한다"
g config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'
g remote set-url origin "$T/st-gone.git"; out="$(live)"; rc=$?; g remote set-url origin "$T/st.git"
assert_eq "$rc" "3" "쌓은 커밋: 원격을 받지 못하면 멈춘다"
assert_contains "$out" "원격을 받지 못해" "쌓은 커밋: 원격을 받지 못했다고 한다"
assert_eq "$(git -C "$W" worktree list | wc -l | tr -d ' ')" "1" "쌓은 커밋: 멈춘 뒤에도 사본이 남지 않는다"
mkrepo sd; put tests/__init__.py ''; put tests/test_y.py $'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        pass'; push_base
put s1.txt s1; branch_with feature/s1
out="$(mc --branch feature/s1 --tested "$(g rev-parse feature/s1)")"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -c "^- 시험한 커밋: ")" "0 1" "쌓은 커밋: 테스트 명령이 없는 레포에서도 합쳐 둔 커밋을 시험했다고 남긴다"

# 10 — names_in: 알려진 모양 · 모양 없음
NAMES="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
for t in ("FAILED a.py::t1 - x", "FAIL: t2 (m.C)", "not ok 3 - t3", "  ✗ t4", "ERROR x.py::t5 - e", "nothing here",
          "ERROR: 설정을 읽지 못했다", "ERROR: test_a (mod.Case)", "FAIL: test_b (mod.Case.test_b)",
          "FAIL: test_l (mod.mk.<locals>.L)", "FAIL: dm ()", "FAIL: test_c (tests.test-y.T)"):
    print(sorted(m.names_in(t, None)[0]), m.names_in(t, None)[1])' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$NAMES" "$(printf "%s\n" "['a.py::t1'] pytest" "['t2 (m.C)'] unittest" "['t3'] tap" "['t4'] ✗ 표시" "['x.py::t5'] pytest" "[] None" \
  "[] None" "['test_a (mod.Case)'] unittest" "['test_b (mod.Case.test_b)'] unittest" \
  "['test_l (mod.mk.<locals>.L)'] unittest" "['dm ()'] unittest" "['test_c (tests.test-y.T)'] unittest")" "names_in: 알려진 모양 넷과 모양 없음 · unittest 의 꼴이 아닌 ERROR: 줄은 이름이 아니다"
MIXED="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
n, s = m.names_in("FAILED a.py::t1 - x\nnot ok 3 - t3\n  ✗ t4", None); print(sorted(n), s)' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$MIXED" "['a.py::t1', 't3', 't4'] pytest · tap · ✗ 표시" "names_in: 한 출력에 섞인 알려진 꼴을 전부 센다"
# 10a — pytest 이름은 대괄호 밖의 첫 ` - ` 까지다. pytest 이름의 꼴이 아닌 줄은 첫 낱말만 읽는다 — 시각이 든 로그가 실행마다 다른 이름이 되지 않는다
NODES="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
for t in ("FAILED t.py::p[a b] - assert [1] == [2]", "FAILED t.py::p[a - b] - x", "FAILED t.py::p[x]y z]", "FAILED t.py::K::m[a b]  ",
          "FAILED t.py::p - d[a - b]", "ERROR my dir/t.py", "ERROR my dir/t.py - boom", "FAILED my - dir/t.py::q - boom",
          "ERROR 2026-12-28 12:00:01,123 - retry", "ERROR retry at 12:01", "ERROR std::bad_alloc at 12:01", "ERROR    root:t.py:5 x", "FAILED (failures=1)"):
    print(sorted(m.names_in(t, shapes=m.RUNNER_SHAPES["pytest"])[0]))' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$NODES" "$(printf "%s\n" "['t.py::p[a b]']" "['t.py::p[a - b]']" "['t.py::p[x]y z]']" "['t.py::K::m[a b]']" \
  "['t.py::p']" "['my dir/t.py']" "['my dir/t.py']" "['my - dir/t.py::q']" \
  "['2026-12-28']" "['retry']" "['std::bad_alloc']" "[]" "[]")" "names_in: pytest 이름의 끝"
# 10b — 러너별 모양: 셸은 ✗ · FAIL: · tap 만, 모르는 러너는 이름을 뽑지 않는다
SHAPED="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
t = "ERROR: diag\n  ✗ a\nFAIL: b (m.C)\nnot ok 1 - c\nFAILED x.py::d - e"
for r in ("shell", "pytest", "unittest", "jest"):
    print(r, sorted(m.names_in(t, shapes=m.RUNNER_SHAPES.get(r, ()))[0]))' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$SHAPED" "$(printf "%s\n" "shell ['a', 'b (m.C)', 'c']" "pytest ['x.py::d']" "unittest ['b (m.C)']" "jest []")" "names_in: 러너별 모양만 쓴다"
# 10c — 두 사본의 경로 글자: 같은 실패가 사본 · 임시 폴더 경로 때문에 새 실패로 갈리지 않는다(양성 짝: 자리표시 없이는 갈린다)
NEUT="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m; from pathlib import Path
w = Path("/w/run-1")
def side(s):
    return "FAILED a.py::t - x\nERROR: test_f (m.C) [%s/%s/f]\n  ✗ tmp %s/tmp-%s/x" % (w, s, w, s)
raw = sorted(m.names_in(side("merged"), None)[0] - m.names_in(side("base"), None)[0])
neu = sorted(m.names_in(m.neutral(side("merged"), w / "merged", w / "tmp-merged"), None)[0]
             - m.names_in(m.neutral(side("base"), w / "base", w / "tmp-base"), None)[0])
print(len(raw), neu)' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$NEUT" "2 []" "names_in: 사본 · 임시 폴더 경로를 자리표시로 바꾸면 같은 실패가 새 실패로 갈리지 않는다"

# 11 — 브랜치 끝: 로컬과 origin 이 다르면 앞선 쪽 · 갈라지면 rc 3. 낡은 로컬은 origin 이 이미 푼 충돌을 다시 낸다
mkrepo tip; put a.txt one; push_base
g checkout -q -b feature/tip; put a.txt two; g add -A; g commit -qm t1; g checkout -q trunk
put a.txt three; g add -A; g commit -qm main3; g push -q origin trunk
g checkout -q feature/tip; g merge -q trunk >/dev/null 2>&1; put a.txt merged; g add -A; g commit -qm t2
g push -q origin feature/tip; g checkout -q trunk
STALE="$(g rev-parse feature/tip~1)"; ORIG="$(g rev-parse feature/tip)"
g update-ref refs/heads/feature/tip "$STALE"
out="$(mc --branch feature/tip)"; rc=$?
assert_not_contains "$out" "합칠 수 없다" "낡은 로컬: 낡은 커밋으로 대조하지 않는다"
assert_contains "$out" "로컬 브랜치 feature/tip 가 origin 보다 뒤라 origin/feature/tip(${ORIG:0:8}) 를 썼다" "낡은 로컬: origin 끝을 쓰고 알린다"
assert_contains "$out" "스위트 대조 — feature/tip(${ORIG:0:8})" "낡은 로컬: 대조한 끝이 origin 끝이다"
assert_contains "$out" "(로컬 끝 ${STALE:0:8} · 원격 끝 ${ORIG:0:8})" "낡은 로컬: 알림 줄에 두 끝 8자가 다 보인다"
g checkout -q feature/tip; g reset -q --hard "$ORIG"; put b.txt b; g add -A; g commit -qm t3; g checkout -q trunk
AHEAD="$(g rev-parse feature/tip)"
out="$(mc --branch feature/tip)"; rc=$?
assert_contains "$out" "origin/feature/tip 가 로컬보다 뒤라(push 하지 않았거나 받아 오지 않은 커밋) 로컬 feature/tip(${AHEAD:0:8}) 를 썼다" "앞선 로컬: 로컬 끝을 쓰고 알린다"
assert_contains "$out" "스위트 대조 — feature/tip(${AHEAD:0:8})" "앞선 로컬: 대조한 끝이 로컬 끝이다"
assert_contains "$out" "(로컬 끝 ${AHEAD:0:8} · 원격 끝 ${ORIG:0:8})" "앞선 로컬: 알림 줄에 두 끝 8자가 다 보인다"
g checkout -q feature/tip; g reset -q --hard "$STALE"; put c.txt c; g add -A; g commit -qm t4; g checkout -q trunk
out="$(mc --branch feature/tip)"; rc=$?
assert_eq "$rc" "3" "갈라짐 → rc 3"
assert_contains "$out" "로컬 브랜치 feature/tip($(g rev-parse --short=8 feature/tip)) 와 origin/feature/tip(${ORIG:0:8}) 가 갈라졌다" "갈라짐: 두 끝을 보인다"
g branch -q -D feature/tip
out="$(mc --branch feature/tip)"; rc=$?
assert_contains "$out" "스위트 대조 — feature/tip(${ORIG:0:8})" "origin 만: origin 끝을 쓴다"
assert_not_contains "$out" "를 썼다" "origin 만: 알릴 것이 없다"
out="$(mc --branch origin/feature/tip)"; rc=$?
assert_contains "$out" "스위트 대조 — origin/feature/tip(${ORIG:0:8})" "origin/<브랜치> 를 직접 주면 그 끝을 쓴다"
g checkout -q -b feature/solo; put d.txt d; g add -A; g commit -qm solo; g checkout -q trunk
out="$(mc --branch feature/solo)"; rc=$?
assert_contains "$out" "스위트 대조 — feature/solo($(g rev-parse --short=8 feature/solo))" "로컬만: 로컬 끝을 쓴다"
assert_not_contains "$out" "를 썼다" "로컬만: 알릴 것이 없다"
ANC="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import branch_tip as b
try:
    b._is_ancestor(sys.argv[2], "0" * 40, "0" * 40); print("no error")
except b.TipError as e:
    print(e)' "$ROOT/plugins/spec-distill/scripts" "$W")"
assert_contains "$ANC" "조상 관계를 잴 수 없다" "조상 관계 재기가 실패하면(rc 1 이 아닌 0 아닌 값) 「조상 아님」 으로 접지 않는다"
# 옛 git(2.43)을 본뜬 git — 조상 검사가 실패하면 오류를 적고 종료 코드 1 로 끝난다. 오류의 머리는 LC_ALL=C 일 때만 영어다
mkrepo og; put README.md r; push_base; g checkout -q -b feature/og
OG=(); for n in 1 2 3 4; do put "og$n.txt" "$n"; g add -A; g commit -qm "og$n"; OG+=("$(g rev-parse HEAD)"); done
g checkout -q trunk; g update-ref refs/heads/feature/og "${OG[0]}"; g update-ref refs/remotes/origin/feature/og "${OG[3]}"
rm -f "$W/.git/objects/${OG[2]:0:2}/${OG[2]:2}"
mkdir -p "$T/oldgit" && printf '#!/bin/bash\n"%s" "$@"; rc=$?\ncase " $* " in *" --is-ancestor "*) [ "$rc" = 128 ] && { [ "${LC_ALL:-}" = C ] && head=error || head=오류; echo "$head: Could not read %s" >&2; exit 1; } ;; esac\nexit "$rc"\n' "$(command -v git)" "${OG[2]}" > "$T/oldgit/git" && chmod +x "$T/oldgit/git"
PATH="$T/oldgit:$PATH" git -C "$W" merge-base --is-ancestor "${OG[0]}" "${OG[3]}" 2> /dev/null; assert_eq "$?" "1" "픽스처: 옛 git 을 본뜬 git 은 깨진 이력에 1 로 끝난다"
OLD="$(PATH="$T/oldgit:$PATH" LC_ALL= python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import branch_tip as b, merge_check as m
print("answer", [b.ancestor_answer(*a) for a in ((0, ""), (1, ""), (1, "warning: x"), (1, "error: Could not read x"), (128, "fatal: x"))])
try:
    print("tip", b.tip(sys.argv[2], "feature/og"))
except b.TipError as e:
    print("tip", type(e).__name__, e)
try:
    print("tested", m.check_tested(sys.argv[2], sys.argv[4], (("브랜치 끝", sys.argv[3]),)))
except m.Stop as e:
    print("tested", e)' "$ROOT/plugins/spec-distill/scripts" "$W" "${OG[0]}" "${OG[3]}" 2>&1)"
assert_contains "$OLD" "answer [True, False, False, None, None]" "조상 검사의 답: 오류 글이 있는 1 과 0 · 1 밖은 확인하지 못한 것이다"
assert_contains "$OLD" "tip Unmeasured 조상 관계를 잴 수 없다" "옛 git: 이력을 읽지 못하면 갈라졌다고 하지 않는다"
assert_contains "$OLD" "들어 있는지 확인하지 못했다: error: Could not read" "옛 git: --tested 커밋에 들어 있지 않다고 하지 않고 오류 글을 보인다"
GA="$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import branch_tip as b
try:
    b._git(sys.argv[2], "fetch"); print("no error")
except ValueError as e:
    print(e)' "$ROOT/plugins/spec-distill/scripts" "$W")"
assert_contains "$GA" "허용하지 않는 git 명령: fetch" "branch_tip._git 은 GIT_ALLOWED 밖의 명령(fetch)을 부르지 않고 거절한다"

# 12–17 — 대조는 한 바퀴: 합친 사본을 먼저 돌고, 깨끗하면 기준 사본을 돌지 않고, 실패 이름은 목록으로 건네 기준 사본에서 다시 돈다.
# 테스트 명령은 어느 사본에서 무엇을 받고 돌았는지 MC_LOG 에 한 줄 남긴다(첫 칸 끝 /base · /merged 로 사본을 가른다).
LOGLINE='printf '"'"'%s\t%s\n'"'"' "$PWD" "${SUITE_ONLY_FAILED_FILE:-}" >> "$MC_LOG"'
logn() {  # logn <로그> <base|merged> — 그 사본의 줄 수
  [ -f "$1" ] || { echo 0; return; }
  awk -F'\t' -v s="/$2" '{ if (substr($1, length($1) - length(s) + 1) == s) c++ } END { print c + 0 }' "$1"
}
logcol2() {  # logcol2 <로그> <base|merged> — 그 사본 줄들의 둘째 칸
  [ -f "$1" ] || return 0
  awk -F'\t' -v s="/$2" '{ if (substr($1, length($1) - length(s) + 1) == s) print $2 }' "$1"
}
with_runner() { mkdir -p "$W/tools/suite"; cp "$ROOT"/tools/suite/{run-all.sh,run_one.sh,suite_lib.sh,run_unittest_dir.py,suite_peers.py} "$W/tools/suite/"; }
# 호출한 쪽의 낡은 목록 — 합친 사본의 실패에 없는 대상(test_seen.sh)을 가리킨다. 기준 사본에 새면 /base 가 한 줄 생긴다
printf 'shared/tests/test_seen.sh: x\n' > "$T/stale-list"

# 12 — AC14: 합친 사본이 깨끗하면 기준 사본을 돌지 않는다
mkrepo cl 'test_command: bash run.sh\n'
put run.sh "$LOGLINE"$'\necho "  ✓ fine"'; push_base; put x.txt x; branch_with feature/cl
out="$(MC_LOG="$T/cl.log" mc --branch feature/cl)"; rc=$?
assert_eq "$rc" "0" "깨끗한 합친 사본 → rc 0"
assert_contains "$out" "판정: 새 실패 없음" "깨끗한 합친 사본: 새 실패 없음"
assert_contains "$out" "기준 사본은 돌리지 않았다" "깨끗한 합친 사본: 기준 사본을 돌리지 않았다고 알린다"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "깨끗한 합친 사본: 고쳐짐은 재지 않았다"
assert_eq "$(logn "$T/cl.log" base)" "0" "깨끗한 합친 사본: 기준 사본에서 테스트 명령을 돌리지 않았다"
assert_eq "$(logn "$T/cl.log" merged)" "1" "깨끗한 합친 사본: 합친 사본에서 한 번 돌았다"
assert_eq "$(headline "$out" feature/cl "을 돌렸다 — 기본 브랜치 사본은 돌리지 않았다")" "1" "깨끗한 합친 사본: 머리 줄이 기본 브랜치 사본을 돌리지 않았다고 말한다"
assert_not_contains "$out" "실패 출력" "깨끗한 합친 사본: 실패 출력 줄이 없다"
[ ! -e "$(fodir)" ] && ok "깨끗한 합친 사본: 실패 출력 폴더를 만들지 않았다" || no "깨끗한 합친 사본: 실패 출력 폴더가 생겼다"

# 13 — AC15 · AC19 · AC24(없는 대상) · AC30: 실제 러너 · 원래 실패 하나 + 새 실패 하나 · 호출한 쪽에 살아 있는 목록
mkrepo ra 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
with_runner
put shared/tests/test_old.sh $'echo "  ✗ old"\nexit 1'
put shared/tests/test_seen.sh "$LOGLINE"
push_base
put shared/tests/test_new.sh $'echo "  ✗ new"\nexit 1'; branch_with feature/ra
out="$(SUITE_ONLY_FAILED_FILE="$T/stale-list" MC_LOG="$T/ra.log" mc --branch feature/ra)"; rc=$?
assert_eq "$rc" "1" "실제 러너: 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: shared/tests/test_new.sh: new" "실제 러너: 새 실패는 기준 사본에 없는 대상의 것"
assert_contains "$out" "양쪽 다 있는 실패 1개: shared/tests/test_old.sh: old" "실제 러너: 원래 실패는 양쪽 다 있는 실패다"
assert_contains "$out" "목록(SUITE_ONLY_FAILED_FILE)으로 건네 돌렸다" "실제 러너: 기준 사본에 목록을 건넸다고 알린다"
assert_eq "$(logn "$T/ra.log" merged)" "1" "실제 러너: 합친 사본은 호출한 쪽 목록을 무시하고 전부 돌았다"
assert_eq "$(logn "$T/ra.log" base)" "0" "실제 러너: 기준 사본은 목록의 대상(test_old.sh)만 돌았다"
assert_eq "$(headline "$out" feature/ra "을 돌렸고 기본 브랜치 사본은 합친 사본의 실패 목록\(SUITE_ONLY_FAILED_FILE\)을 건네 돌렸다")" "1" "실제 러너: 머리 줄이 기본 브랜치 사본에 실패 목록을 건넸다고 말한다"
assert_eq "$(fo_lines "$out" "합친 사본")" "1" "실제 러너: 합친 사본의 실패 출력 줄이 하나다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "1" "실제 러너: 기본 브랜치 사본의 실패 출력 줄이 하나다"
assert_contains "$(cat "$(fo_path "$out" "합친 사본")" 2>&1)" "    |   ✗ new" "실제 러너: 합친 사본 파일에 실패한 대상의 출력이 접두를 붙여 있다"
assert_contains "$(cat "$(fo_path "$out" "기본 브랜치 사본")" 2>&1)" "    |   ✗ old" "실제 러너: 기본 브랜치 사본 파일에 원래 실패의 출력이 있다"
assert_eq "$(cd "$(dirname "$(fo_path "$out" "합친 사본")")" && pwd -P)" "$(cd "$(fodir)" && pwd -P)" "실제 러너: 파일은 작업 폴더 밖 failed-output 에 있다"

# 13b — 접두가 붙은 출력의 `FAILED (failures=1)` 은 실패 이름이 아니다(양의 짝: 접두 없이 그 줄만 내는 명령은 이름으로 센다)
mkrepo rc 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
with_runner
put shared/tests/test_old.sh $'echo "  ✗ old"\nexit 1'
push_base
put shared/tests/test_new.sh $'echo "  ✗ new"\necho "FAILED (failures=1)"\nexit 1'; branch_with feature/rc
out="$(mc --branch feature/rc)"; rc=$?
assert_eq "$rc" "1" "접두 출력: 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: shared/tests/test_new.sh: new" "접두 출력: 새 실패는 그 대상의 이름 하나뿐이다"
assert_not_contains "$out" "(failures=1)" "접두 출력: 출력 안의 FAILED (failures=1) 줄이 실패 이름으로 나오지 않는다"
mkrepo rd 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
put run.sh $'echo "ok"'; push_base
put run.sh $'echo "FAILED (failures=1)"\nexit 1'; branch_with feature/rd
out="$(mc --branch feature/rd)"; rc=$?
assert_eq "$rc" "1" "접두 없는 출력(양의 짝): rc 1"
assert_contains "$out" "(failures=1)" "접두 없는 출력(양의 짝): 접두 없는 FAILED 줄은 새 실패 이름으로 나온다"
assert_eq "$(fo_lines "$out" "합친 사본")" "1" "테스트 명령: 합친 사본만 실패하면 합친 사본의 실패 출력 줄이 하나다"
assert_eq "$(fo_lines "$out" "기본 브랜치 사본")" "0" "테스트 명령: 기본 브랜치 사본이 깨끗하면(rc 0 · 이름 없음) 그 쪽 실패 출력 줄은 없다"

# 13c — 정리: 실행 이름으로 묶어 최근 5번 몫만 둔다 · 다른 파일은 건드리지 않는다
mkrepo re 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
with_runner
put shared/tests/test_old.sh $'echo "  ✗ old"\nexit 1'
push_base
put shared/tests/test_new.sh $'echo "  ✗ new"\nexit 1'; branch_with feature/re
mkdir -p "$(fodir)"
for i in 1 2 3 4 5 6; do echo old > "$(fodir)/run-2000010100000${i}-1-merged.txt"; done
echo keep > "$(fodir)/note.md"
out="$(mc --branch feature/re)"; rc=$?
assert_eq "$rc" "1" "정리: 새 실패 → rc 1"
assert_eq "$(ls "$(fodir)" | grep '^run-' | sed -E 's/-(merged|base)\.txt$//' | sort -u | wc -l | tr -d ' ')" "5" "정리: run-* 파일의 실행 이름이 다섯이다"
[ ! -e "$(fodir)/run-20000101000001-1-merged.txt" ] && [ ! -e "$(fodir)/run-20000101000002-1-merged.txt" ] && ok "정리: 가장 오래된 두 실행의 파일이 없다" || no "정리: 오래된 실행의 파일이 남았다"
assert_eq "$(ls "$(fodir)" | grep -c '^run-2000010100000[3-6]-1-merged\.txt$')" "4" "정리: 최근의 옛 실행 넷은 남았다"
[ -f "$(fo_path "$out" "합친 사본")" ] && ok "정리: 이번 실행의 파일이 있다" || no "정리: 이번 실행의 파일이 없다"
assert_eq "$(cat "$(fodir)/note.md")" "keep" "정리: run-* 꼴이 아닌 파일(note.md)은 건드리지 않았다"
# 13c-2 — 시계가 뒤로 가 이번 실행 이름이 옛 실행 다섯보다 앞서도 이번 실행의 파일은 지우지 않는다
for i in 1 2 3 4 5; do echo future > "$(fodir)/run-9999010100000${i}-1-merged.txt"; done
out="$(mc --branch feature/re)"; rc=$?
[ -f "$(fo_path "$out" "합친 사본")" ] && ok "정리: 이름이 더 뒤인 실행이 다섯이어도 이번 실행의 파일은 남는다" || no "정리: 이번 실행의 파일이 지워졌다"

# 13d — 출력 폴더 자리에 일반 파일이 있어 쓰지 못해도 판정은 그대로다
mkrepo rf 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
with_runner
put shared/tests/test_old.sh $'echo "  ✗ old"\nexit 1'
push_base
put shared/tests/test_new.sh $'echo "  ✗ new"\nexit 1'; branch_with feature/rf
ref_out="$(mc --branch feature/rf)"; ref_rc=$?
mkdir -p "$(dirname "$(fodir)")"; rm -rf "$(fodir)"; echo blocker > "$(fodir)"
out="$(mc --branch feature/rf)"; rc=$?
assert_eq "$rc" "$ref_rc" "쓰기 실패: 종료 코드가 정상 실행과 같다"
assert_eq "$(printf '%s\n' "$out" | grep '^판정:')" "$(printf '%s\n' "$ref_out" | grep '^판정:')" "쓰기 실패: 판정 줄이 정상 실행과 같다"
assert_contains "$out" "실패 출력을 남기지 못했다" "쓰기 실패: 남기지 못했다고 알린다"
assert_eq "$(printf '%s\n' "$out" | grep -c '^- 실패 출력 — ')" "0" "쓰기 실패: 경로 줄은 없다"

# 14 — AC16: 목록을 모르는 명령 — 기준 사본은 목록을 받고도 전부 돈다
mkrepo nl 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
put run.sh "$LOGLINE"$'\necho "FAILED a.sh: old"\nexit 1'; push_base
put run.sh "$LOGLINE"$'\necho "FAILED a.sh: old"\necho "FAILED b.sh: new"\nexit 1'; branch_with feature/nl
out="$(MC_LOG="$T/nl.log" mc --branch feature/nl)"; rc=$?
assert_eq "$rc" "1" "목록을 모르는 명령: 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: b.sh: new" "목록을 모르는 명령: 새 실패 이름"
assert_contains "$out" "양쪽 다 있는 실패 1개: a.sh: old" "목록을 모르는 명령: 원래 실패는 양쪽 다 있는 실패다"
assert_eq "$(logcol2 "$T/nl.log" base | grep -c .)" "1" "목록을 모르는 명령: 기준 사본은 목록을 받고 돌았다"
out="$(SUITE_ONLY_FAILED_FILE="$T/stale-list" MC_LOG="$T/nl2.log" mc --branch feature/nl)"; rc=$?
assert_eq "$(logcol2 "$T/nl2.log" base | grep -c '/only-failed\.txt$')" "1" "목록을 모르는 명령: 호출한 쪽 목록이 있어도 기준 사본은 대조가 만든 목록(only-failed.txt)을 받았다"
# 14b — 합친 사본 뒤 Stop 아닌 예외(목록 파일을 쓰지 못함)에도 머리 줄을 그때까지의 꼴로 낸다
out="$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
m.ONLY_FAILED_FILE = "base"   # 실행 폴더의 기준 사본 폴더 — write_text 가 IsADirectoryError 로 실패한다
sys.exit(m.main(["run", "--roadmap", sys.argv[2], "--no-fetch", "--branch", "feature/nl"]))' "$ROOT/plugins/spec-distill/scripts" "$RM" 2>&1)"; rc=$?
assert_eq "$rc" "3" "목록 파일을 쓰지 못함 → 내부 오류 rc 3"
assert_contains "$out" "내부 오류: IsADirectoryError" "목록 파일을 쓰지 못함: 내부 오류 줄"
assert_eq "$(headline "$out" feature/nl "을 돌렸다 — 기본 브랜치 사본은 돌리지 않았다")" "1" "목록 파일을 쓰지 못함: 머리 줄을 내고 기본 브랜치 사본은 돌리지 않았다고 말한다"
# 14c — 목록을 받고도 전부 도는 명령: 기준 사본에만 있는 실패는 「재지 않았다」 로 가려지므로 본 실패를 견주는 데서도 뺀다.
#   테스트 명령 경로의 항목은 이름 그대로다 — 앞머리가 같은 다른 이름(b.sh: new · b.sh: newer)은 나온 것이 아니다
mkrepo fu 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
put run.sh $'echo "FAILED a.sh: old"\necho "FAILED c.sh: gone"\nexit 1'; push_base
put run.sh $'echo "FAILED a.sh: old"\necho "FAILED b.sh: newer"\nexit 1'
resfile jobs/J1/results/implement-1.md "본 실패: c.sh: gone" "본 실패: b.sh: new" "본 실패: b.sh: newer" "본 실패: a.sh: old"
resfile jobs/J1/results/huge.md "본 실패: c.sh: gone"
sed -i.bak "s/^attempt: 1\$/attempt: $(printf '9%.0s' $(seq 1 5000))/" "$W/jobs/J1/results/huge.md" && rm -f "$W/jobs/J1/results/huge.md.bak"
branch_with feature/fu
plain="$(mc --branch feature/fu)"; plain_rc=$?
assert_contains "$plain" "- 기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다(기준 사본에 실패 목록을 건네 돌렸다)" "가린 고쳐짐: 바탕 — 고쳐짐 줄은 재지 않았다로 가려진다"
out="$(mc --branch feature/fu --result jobs/J1/results/implement-1.md)"; rc=$?
assert_eq "$(printf '%s\n' "$out" | grep '^- 알림: 담당자가 결과 파일에 적은 실패')" \
  "- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조의 실패 항목과 글자가 같지 않은 이름 2개: c.sh: gone · b.sh: new — 담당자가 적은 글이고, 기계는 글자만 견줬다(줄여 적은 이름은 위 실패 줄에 있어도 여기 든다)" \
  "가린 고쳐짐: 보고에 없는 기준 사본의 실패와 앞머리만 같은 이름을 알린다(b.sh: newer · a.sh: old 는 나왔다)"
assert_eq "$rc $(core "$out")" "$plain_rc $(core "$plain")" "가린 고쳐짐: 판정 · 종료 코드 · 실패 줄은 결과 파일을 주지 않았을 때와 같다"
# 14d — 결과 파일을 풀다 예외가 나도(3.11 부터 4300 자리 넘는 수는 int 가 ValueError) 판정 줄 · 종료 코드는 그대로이고 견주지 못했다고 알린다
assert_eq "$(g show feature/fu:jobs/J1/results/huge.md | sed -n 's/^attempt: //p' | wc -c | tr -d ' ')" "5001" "큰 수: 준비 — attempt 가 5000 자리다"
PY_DIGITS=""
for py in python3 python3.13 python3.12 python3.11; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c 'import sys; sys.exit(0 if hasattr(sys, "get_int_max_str_digits") else 1)' 2>/dev/null; then PY_DIGITS="$py"; break; fi
done
if [ -n "$PY_DIGITS" ]; then
  out="$(cd "$W" && "$PY_DIGITS" "$MC" run --roadmap "$RM" --no-fetch --branch feature/fu --result jobs/J1/results/huge.md 2>&1)"; rc=$?
  assert_eq "$rc $(core "$out")" "$plain_rc $(core "$plain")" "큰 수(${PY_DIGITS}): 판정 · 종료 코드 · 실패 줄은 결과 파일을 주지 않았을 때와 같다"
  assert_contains "$out" "- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: jobs/J1/results/huge.md — " "큰 수(${PY_DIGITS}): 견주지 못했다고 알린다"
  assert_contains "$out" "ValueError" "큰 수(${PY_DIGITS}): 사유에 멈춘 예외의 종류가 있다"
  assert_not_contains "$out" "내부 오류" "큰 수(${PY_DIGITS}): 내부 오류로 멈추지 않는다"
else
  no "수 글자 길이 제한이 있는 python(3.11 이상)이 없어 14d 장면을 돌리지 못했다 — 그런 python 을 깔고 다시 돈다"
fi

# 15 — AC17 · AC30: 합친 사본이 이름 없이 실패 → 기준 사본을 목록 변수 없이 전부 돈다
mkrepo nf 'test_command: bash run.sh\n'
put run.sh "$LOGLINE"; push_base
put run.sh "$LOGLINE"$'\nexit 1'; branch_with feature/nf
out="$(SUITE_ONLY_FAILED_FILE="$T/stale-list" MC_LOG="$T/nf.log" mc --branch feature/nf)"; rc=$?
assert_eq "$rc" "1" "이름 없는 실패: rc 1"
assert_contains "$out" "(test_command) 전체 — 이름 대조 불가 — 단위 수준만" "이름 없는 실패: 단위 수준 새 실패"
assert_contains "$out" "기준 사본은 전부 돌렸다" "이름 없는 실패: 기준 사본을 전부 돌렸다고 알린다"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "이름 없는 실패: 합친 사본의 이름을 모르면 고쳐진 수를 0 으로 적지 않는다"
assert_eq "$(logn "$T/nf.log" base)" "1" "이름 없는 실패: 기준 사본에서 한 번 돌았다"
assert_eq "$(logn "$T/nf.log" merged)" "1" "이름 없는 실패: 합친 사본에서 한 번 돌았다"
assert_eq "$(logcol2 "$T/nf.log" base)" "" "이름 없는 실패: 기준 사본을 전부 돌 때도 호출한 쪽 목록 변수를 빼고 돈다"
assert_eq "$(logcol2 "$T/nf.log" merged)" "" "이름 없는 실패: 합친 사본도 호출한 쪽 목록 변수를 빼고 돈다"
assert_eq "$(headline "$out" feature/nf "과 기본 브랜치 사본을 돌렸다 — 기본 브랜치 사본은 목록 없이 전부 돌렸다")" "1" "이름 없는 실패: 머리 줄이 기본 브랜치 사본을 전부 돌렸다고 말한다"
# 15b — 기준 사본에는 이름이 있는데 합친 사본의 이름을 읽지 못했다(두 쪽 다 이름이 있을 때 수가 나오는 짝은 3 이다)
mkrepo nh 'test_command: bash run.sh\n'
put run.sh $'echo "  ✗ old"\nexit 1'; push_base
put run.sh 'exit 1'; branch_with feature/nh
out="$(mc --branch feature/nh)"; rc=$?
assert_eq "$rc" "4" "한쪽만 이름 없음: rc 4"
assert_contains "$out" "기본 브랜치에만 있는 실패(고쳐짐) — 재지 않았다" "한쪽만 이름 없음: 고쳐진 수를 0 으로 적지 않는다"

# 16 — AC24: 대상 경로를 뺀 이름 — 러너가 목록을 버리고 기준 사본을 전부 돈다
mkrepo rb 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED [^:]+: (.+)$"\n'
with_runner
put shared/tests/test_old.sh $'echo "  ✗ old"\nexit 1'
put shared/tests/test_seen.sh "$LOGLINE"
push_base
put shared/tests/test_new.sh $'echo "  ✗ new"\nexit 1'; branch_with feature/rb
out="$(MC_LOG="$T/rb.log" mc --branch feature/rb)"; rc=$?
assert_eq "$rc" "1" "대상 없는 이름: 새 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: new" "대상 없는 이름: 새 실패 이름"
assert_contains "$out" "양쪽 다 있는 실패 1개: old" "대상 없는 이름: 원래 실패는 양쪽 다 있는 실패다"
assert_eq "$(logn "$T/rb.log" base)" "1" "대상 없는 이름: 러너가 목록을 버리고 기준 사본을 전부 돌았다"

# 17 — 합친 사본에서 테스트 명령을 실행하지 못하면 검사 불가
mkrepo nc 'test_command: no-such-cmd-e1p2\n'; put a.txt a; push_base; put b.txt b; branch_with feature/nc
out="$(mc --branch feature/nc)"; rc=$?
assert_eq "$rc" "3" "실행하지 못한 테스트 명령 → rc 3"
assert_contains "$out" "테스트 명령을 실행하지 못했다(rc 127)" "실행하지 못한 테스트 명령 사유"
assert_eq "$(headline "$out" feature/nc "을 돌렸다 — 기본 브랜치 사본은 돌리지 않았다")" "1" "합친 사본에서 멈춰도 머리 줄을 내고 기본 브랜치 사본은 돌리지 않았다고 말한다"

# 17b — 기준 사본만 테스트 명령을 실행하지 못한다(rc 127, 명령 스크립트가 브랜치에만 있다) → rc 3 · 머리 줄은 목록을 건네 돌렸다고 말한다
mkrepo nb 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'; put a.txt a; push_base
put run.sh $'echo "FAILED x: only-branch"\nexit 1'; branch_with feature/nb
out="$(mc --branch feature/nb)"; rc=$?
assert_eq "$rc" "3" "기준 사본만 명령을 실행하지 못함(rc 127) → rc 3"
assert_contains "$out" "테스트 명령을 실행하지 못했다(rc 127)" "기준 사본만 명령을 실행하지 못함: 사유"
assert_eq "$(headline "$out" feature/nb "을 돌렸고 기본 브랜치 사본은 합친 사본의 실패 목록\(SUITE_ONLY_FAILED_FILE\)을 건네 돌렸다")" "1" "기준 사본에서 멈춰도 머리 줄은 목록을 건네 돌렸다고 말한다"

# 17b — git 이 거부한 레포를 레포 밖이라고 하지 않는다 — git 이 낸 첫 줄을 댄다. 둘 다 검사 불가(3)
mkrepo owner
out="$(export GIT_TEST_ASSUME_DIFFERENT_OWNER=1; mc --branch feature/x)"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | wc -l | tr -d ' ')" "3 1" "소유자가 다른 레포 → rc 3 · 한 줄"
assert_contains "$out" "fatal: detected dubious ownership" "소유자가 다른 레포: git 의 첫 줄을 댄다"
mkdir -p "$T/plain"
out="$(W="$T/plain"; mc --branch feature/x)"; rc=$?
assert_eq "$rc $out" "3 [spec-distill] 스위트 대조 — git 레포 안이 아니다" "레포 밖 → rc 3 · 레포 밖이라고 한다"

# 18 — 대조가 테스트에 주는 임시 폴더는 git 작업 트리 밖이다(호출한 쪽 TMPDIR 이 git 안이어도) · 링크를 푼 경로다.
#   대조가 주는 임시 폴더는 사본마다 따로이고 · 대조가 끝나면 지워지고 · 경로 자리표시는 <tmp> 다.
#   자리표시는 7b · 10c 가 잰다. 테스트 명령은 받은 TMPDIR · 그 풀린 경로를 MC_LOG 에 남기고, TMPDIR 이 git 안이면 실패 이름을 낸다.
mkrepo tg 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
cat > "$W/run.sh" <<'EOF'
printf '%s\t%s\t%s\n' "$PWD" "$TMPDIR" "$(cd "$TMPDIR" && pwd -P)" >> "${MC_LOG:-/dev/null}"
if git -C "$TMPDIR" rev-parse --is-inside-work-tree >/dev/null 2>&1; then echo "FAILED tmp: inside-git"; exit 1; fi
if [ -f fail.txt ]; then echo "FAILED x: only-branch"; exit 1; fi
echo ok
EOF
push_base
put b.txt b; branch_with feature/tg
put fail.txt f; branch_with feature/tg2   # 합친 사본에만 실패 — 기준 사본도 돌아 두 사본의 TMPDIR 을 견준다
mkdir -p "$W/tmpin"; echo tmpin >> "$W/.git/info/exclude"
out="$(MC_LOG="$T/tg.log" TMPDIR="$W/tmpin" mc --branch feature/tg)"; rc=$?
assert_eq "$rc" "0" "호출한 쪽 TMPDIR 이 git 안이어도 대조가 주는 임시 폴더는 git 밖이다"
assert_not_contains "$out" "inside-git" "호출한 쪽 TMPDIR 이 git 안이어도 테스트가 받은 TMPDIR 은 git 밖이다(실패 이름이 없다)"
out="$(MC_LOG="$T/tg2.log" TMPDIR="$W/tmpin" mc --branch feature/tg2)"; rc=$?
assert_eq "$rc" "1" "두 사본을 다 도는 대조: 합친 사본에만 있는 실패 → rc 1"
assert_contains "$out" "이 브랜치에만 있는 실패 1개: x: only-branch" "두 사본을 다 도는 대조: 새 실패는 브랜치의 것 하나뿐이다"
assert_not_contains "$out" "inside-git" "두 사본 모두 git 밖 임시 폴더를 받았다"
assert_eq "$(logn "$T/tg2.log" base) $(logn "$T/tg2.log" merged)" "1 1" "두 사본을 한 번씩 돌았다(전제)"
assert_eq "$(awk -F'\t' '$2 != $3' "$T/tg.log" "$T/tg2.log" | wc -l | tr -d ' ')" "0" "대조가 준 TMPDIR 이 자기 realpath 와 같다(/tmp → /private/tmp 링크를 푼 경로)"
assert_eq "$(cut -f2 "$T/tg2.log" | sort -u | wc -l | tr -d ' ')" "2" "사본마다 따로 — 두 사본의 TMPDIR 이 다르다"
assert_eq "$(awk -F'\t' '{ n = split($1, a, "/"); m = split($2, b, "/"); if (index(b[m], "merge-check-" a[n] "-") != 1) c++ } END { print c + 0 }' "$T/tg2.log")" "0" "사본마다 따로 — 각 사본의 TMPDIR 은 그 사본 이름의 merge-check-<사본>- 폴더다"
CT="$(mktemp -d /tmp/mc-ct.XXXXXX)" || CT=""
if [ -n "$CT" ] && ! git -C "$CT" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  CTR="$(cd "$CT" && pwd -P)"
  out="$(MC_LOG="$T/ct.log" TMPDIR="$CT" mc --branch feature/tg2)"; rc=$?
  assert_eq "$rc" "1" "호출한 쪽 TMPDIR 이 git 밖이면 그 아래에서 대조가 돈다 → rc 1"
  assert_eq "$(ls -A "$CT")" "" "대조가 끝나면 만든 임시 폴더를 지운다"
  out="$(MC_LOG="$T/ct.log" TMPDIR="$CT" mc --branch feature/tg2 --keep-merged)"; rc=$?
  assert_contains "$out" "남긴 사본: " "--keep-merged: 합친 사본을 남겼다(전제)"
  assert_eq "$(ls -A "$CT")" "" "--keep-merged 여도 임시 폴더는 지운다"
  out="$(cd "$W" && MC_LOG="$T/ct.log" TMPDIR="$CT" python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
def boom(*a, **k): raise ValueError("after-compare")
m.report = boom
sys.exit(m.main(["run", "--roadmap", sys.argv[2], "--no-fetch", "--branch", "feature/tg2"]))' "$ROOT/plugins/spec-distill/scripts" "$RM" 2>&1)"; rc=$?
  assert_eq "$rc" "3" "대조 뒤 예외 → 내부 오류 rc 3(전제)"
  assert_eq "$(ls -A "$CT")" "" "예외로 멈춰도 임시 폴더는 지운다"
  assert_eq "$(cut -f2 "$T/ct.log" | grep -c "^${CTR}/merge-check-")" "6" "세 번 · 두 사본 모두 호출한 쪽 TMPDIR(풀린 경로) 아래에 만든 폴더를 받았다(양성 짝 — 지울 것이 있었다)"
else
  no "전제: /tmp 아래에 git 작업 트리 밖 폴더를 만들지 못했다 — 장면 18 의 지움 단언을 돌리지 못했다"
fi
# 대체 길: 후보를 git 안 하나로 갈아 끼우면 알리고 실행 폴더 안을 쓴다 — 그때 run.sh 가 git 안을 잡는다(양성 짝)
out="$(cd "$W" && python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import merge_check as m
m.tmp_candidates = lambda: [sys.argv[3]]
sys.exit(m.main(["run", "--roadmap", sys.argv[2], "--no-fetch", "--branch", "feature/tg"]))' "$ROOT/plugins/spec-distill/scripts" "$RM" "$W" 2>&1)"; rc=$?
assert_contains "$out" "git 작업 트리 밖 임시 폴더를 찾지 못해 실행 폴더 안을 쓴다" "후보가 모두 git 안이면 알리고 실행 폴더 안을 쓴다"
assert_contains "$out" "tmp: inside-git" "대체 길: 실행 폴더 안 TMPDIR 은 git 안이다(양성 짝 — run.sh 의 검사가 이를 잡는다)"
assert_eq "$(ls -A "$W/tmpin")" "" "호출한 쪽 TMPDIR(git 안)에는 아무것도 남기지 않는다"
# 18b — 탐지 경로(test_command 없음)의 단위 실행도 같은 자리를 받는다: 실행 비트 셸 단위가 받은 TMPDIR 을 남긴다
mkrepo td; mkdir -p "$W/tests"
cat > "$W/tests/t.sh" <<'EOF'
#!/usr/bin/env bash
if git -C "$TMPDIR" rev-parse --is-inside-work-tree >/dev/null 2>&1; then w=in; else w=out; fi
if [ -d "$TMPDIR" ]; then e=yes; else e=no; fi
printf '%s\t%s\t%s\t%s\t%s\n' "$PWD" "$TMPDIR" "$w" "$e" "${SUITE_ONLY_FAILED_FILE:-}" >> "${MC_LOG:-/dev/null}"
exit 0
EOF
chmod +x "$W/tests/t.sh"; push_base; put x.txt x; branch_with feature/td
mkdir -p "$W/tmpin"; echo tmpin >> "$W/.git/info/exclude"
out="$(MC_LOG="$T/td.log" TMPDIR="$W/tmpin" SUITE_ONLY_FAILED_FILE="$T/stale-list" mc --branch feature/td)"; rc=$?
assert_eq "$rc" "0" "탐지 경로: 깨끗한 셸 단위 → rc 0(전제)"
assert_contains "$out" "무엇을 돌렸나: 탐지한 러너 shell" "탐지 경로가 돌았다(전제)"
assert_eq "$(logn "$T/td.log" base) $(logn "$T/td.log" merged)" "1 1" "탐지 경로: 두 사본의 단위를 한 번씩 돌았다(전제)"
assert_eq "$(awk -F'\t' '$3 != "out"' "$T/td.log" | wc -l | tr -d ' ')" "0" "탐지 경로: 단위가 받은 TMPDIR 은 git 작업 트리 밖이다(호출한 쪽 TMPDIR 이 git 안이어도)"
assert_eq "$(awk -F'\t' '$4 != "yes"' "$T/td.log" | wc -l | tr -d ' ')" "0" "탐지 경로: 단위가 받은 TMPDIR 폴더가 실제로 있었다(git 밖 단언이 공허하지 않다)"
assert_eq "$(awk -F'\t' '$5 != ""' "$T/td.log" | wc -l | tr -d ' ')" "0" "탐지 경로: 호출한 쪽 목록 변수를 단위에 건네지 않는다"
assert_eq "$(awk -F'\t' '{ n = split($1, a, "/"); m = split($2, b, "/"); if (index(b[m], "merge-check-" a[n] "-") != 1) c++ } END { print c + 0 }' "$T/td.log")" "0" "탐지 경로: 각 사본의 단위는 그 사본의 merge-check-<사본>- 폴더를 TMPDIR 로 받는다"

# 19 — 임시 자리 고르기(tmp_candidates · outside_git · side_tmps)의 갈래를 함수 단위로 잰다. 후보 폴더는 /tmp 아래 git 밖(NG).
#   side.py <경우> 는 「<경우> note=<알림 또는 ->」 · 「<경우> <사본>=<폴더>」 줄을 내고 만든 폴더를 지운다(죽으면 「<경우> raised=<예외>」).
NG="$(mktemp -d /tmp/mc-ng.XXXXXX)" || NG=""
if [ -n "$NG" ] && ! git -C "$NG" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  NG="$(cd "$NG" && pwd -P)"
  mkrepo st; put a.txt a; push_base; WR="$(cd "$W" && pwd -P)"   # git 안 후보
  mkdir -p "$NG/a" "$NG/b" "$NG/fakegit" "$NG/fakegit-boundary" "$NG/fakegit-hint" "$NG/fakegit-nofatal" "$NG/fakegit-empty"; : > "$NG/file"
  printf '#!/bin/sh\necho "fatal: boom-e1r" >&2\nexit 1\n' > "$NG/fakegit/git"
  # 파일시스템 경계의 「레포 아님」 — git 이 두 줄을 내고 끝 줄에는 그 글자가 없다(git 2.54.0 · LC_ALL=C · cwd /dev 실측 글)
  printf '#!/bin/sh\necho "fatal: not a git repository (or any parent up to mount point /)" >&2\necho "Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set)." >&2\n: > "%s/boundary-ran"\nexit 128\n' "$NG" > "$NG/fakegit-boundary/git"
  # 다른 까닭의 실패 뒤에 힌트 줄이 붙는다
  printf '#!/bin/sh\necho "fatal: boom-hint" >&2\necho "hint: try something else" >&2\nexit 128\n' > "$NG/fakegit-hint/git"
  # fatal: 줄 없이 두 줄을 내고 실패한다(까닭은 끝 줄) · 아무것도 내지 않고 실패한다
  printf '#!/bin/sh\necho "warning: first-nofatal" >&2\necho "error: boom-nofatal" >&2\nexit 1\n' > "$NG/fakegit-nofatal/git"
  printf '#!/bin/sh\nexit 1\n' > "$NG/fakegit-empty/git"
  chmod +x "$NG/fakegit/git" "$NG/fakegit-boundary/git" "$NG/fakegit-hint/git" "$NG/fakegit-nofatal/git" "$NG/fakegit-empty/git"
  cat > "$T/side.py" <<'EOF'
import os
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import merge_check as m
ng, repo, case = Path(sys.argv[2]), sys.argv[3], sys.argv[4]
work = ng / ("work-" + case)
work.mkdir()
real_mkdtemp, real_cands = m.tempfile.mkdtemp, m.tmp_candidates
if case.startswith("gettempdir"):
    def boom():
        raise FileNotFoundError(2, "No usable temporary directory found")
    m.tempfile.gettempdir = boom
if case == "gettempdir-why":   # 기본 자리의 까닭만 남기고 나머지 후보는 쓸 수 없는 것으로 바꾼다
    m.tmp_candidates = lambda: [c for c in real_cands() if not isinstance(c, str)] + [str(ng / "file")]
elif case != "gettempdir":
    cands = {"mkdtemp": [ng / "a", ng / "b"], "half": [ng / "a", ng / "b"], "dotgit": [Path(repo) / ".git", ng / "b"],
             "dotgit-why": [Path(repo) / ".git"], "gitenv": [ng / "b"], "unknown": [ng / "b"],
             "boundary": [ng / "b"], "hint": [ng / "b"], "nofatal": [ng / "b"], "empty": [ng / "b"],
             "why": [ng / "file", Path(repo), ng / "a"]}[case]
    m.tmp_candidates = lambda: [str(c) for c in cands]
if case in ("mkdtemp", "why", "half"):   # 후보 a 에서만 폴더 만들기가 실패한다(half 는 둘째 사본 폴더에서만)
    def flaky(*a, **k):
        if os.path.realpath(str(k.get("dir", ""))) == str(ng / "a") and (
                case != "half" or k.get("prefix", "").startswith("merge-check-%s-" % m.SIDES[-1])):
            raise PermissionError(13, "Permission denied")
        return real_mkdtemp(*a, **k)
    m.tempfile.mkdtemp = flaky
if case == "gitenv":   # 호출한 쪽이 다른 레포의 GIT_DIR · GIT_WORK_TREE 를 물려준다
    os.environ["GIT_DIR"] = str(Path(repo) / ".git")
    os.environ["GIT_WORK_TREE"] = repo
FAKE = {"unknown": "fakegit", "boundary": "fakegit-boundary", "hint": "fakegit-hint",
        "nofatal": "fakegit-nofatal", "empty": "fakegit-empty"}
if case in FAKE:   # git 이 가짜다 — 「레포 아님」 이 아닌 까닭 · 경계에서 두 줄 · 힌트 줄이 붙은 실패 · fatal: 줄 없음 · 빈 오류
    os.environ["PATH"] = str(ng / FAKE[case]) + os.pathsep + os.environ["PATH"]
try:
    tmps, note = m.side_tmps(work)
except BaseException as exc:
    print("%s raised=%s" % (case, type(exc).__name__))
    sys.exit(0)
print("%s note=%s" % (case, note or "-"))
for side in m.SIDES:
    print("%s %s=%s" % (case, side, tmps[side]))
m.drop_tmps(tmps)
EOF
  side() { python3 "$T/side.py" "$ROOT/plugins/spec-distill/scripts" "$NG" "$W" "$1" 2>&1; }
  TR="$(cd /tmp && pwd -P)"
  o="$(side gettempdir)"
  assert_not_contains "$o" "raised=" "기본 임시 자리를 정하지 못해도(gettempdir 실패) 내부 오류로 멈추지 않는다"
  assert_contains "$o" "gettempdir merged=$TR/merge-check-merged-" "기본 임시 자리를 정하지 못하면 다음 후보(/tmp)로 간다"
  o="$(side gettempdir-why)"
  assert_contains "$o" "git 작업 트리 밖 임시 폴더를 찾지 못해 실행 폴더 안을 쓴다" "후보가 모두 떨어지면 대체 길(실행 폴더 안)로 간다"
  assert_contains "$o" "기본 임시 자리를 정하지 못했다(FileNotFoundError: No usable temporary directory found)" "대체 길 알림이 기본 임시 자리를 못 정한 까닭을 싣는다"
  o="$(side mkdtemp)"
  assert_contains "$o" "mkdtemp note=-" "첫 후보에서 폴더를 만들지 못해도 다음 후보가 되면 알리지 않는다"
  assert_contains "$o" "mkdtemp merged=$NG/b/merge-check-merged-" "첫 후보에서 폴더를 만들지 못하면(OSError) 다음 후보로 간다"
  assert_eq "$(ls -A "$NG/a")" "" "폴더를 만들지 못한 후보에는 아무것도 남기지 않는다"
  o="$(side dotgit)"
  assert_contains "$o" "dotgit merged=$NG/b/merge-check-merged-" "레포의 .git 폴더 안(git 이 「작업 트리 안 아님」 이라 답한다)은 git 밖으로 치지 않는다"
  o="$(side dotgit-why)"
  assert_contains "$o" "$WR/.git: git 작업 트리 안이다" "레포의 .git 폴더 안은 「안」 으로 판정한다(가리지 못함이 아니다)"
  o="$(side half)"
  assert_contains "$o" "half merged=$NG/b/merge-check-merged-" "한 사본 폴더를 만든 뒤 다른 사본 폴더에서 실패하면 다음 후보로 간다"
  assert_eq "$(ls -A "$NG/a")" "" "반쯤 만든 후보에서 앞서 만든 사본 폴더를 되돌려 아무것도 남기지 않는다"
  o="$(side gitenv)"
  assert_contains "$o" "gitenv note=-" "호출한 쪽 GIT_DIR · GIT_WORK_TREE 가 있어도 git 밖 후보를 git 밖으로 잰다(알림 없음)"
  assert_contains "$o" "gitenv merged=$NG/b/merge-check-merged-" "호출한 쪽 GIT_DIR · GIT_WORK_TREE 를 빼고 재어 git 밖 후보를 쓴다"
  o="$(side unknown)"
  assert_contains "$o" "unknown merged=$NG/work-unknown/tmp-merged" "git 이 다른 까닭으로 실패하면 git 밖으로 치지 않고 대체 길로 간다"
  assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(fatal: boom-e1r)" "git 밖인지 가리지 못한 까닭을 알림에 싣는다"
  rm -f "$NG/boundary-ran"
  o="$(side boundary)"
  assert_contains "$o" "boundary note=-" "파일시스템 경계의 「레포 아님」(두 줄 · 끝 줄에 그 글자 없음)도 git 밖이다(알림 없음)"
  assert_contains "$o" "boundary merged=$NG/b/merge-check-merged-" "파일시스템 경계의 「레포 아님」 후보를 git 밖으로 쓴다"
  [ -e "$NG/boundary-ran" ] && ok "파일시스템 경계 경우에 가짜 git 이 돌았다(위 두 단언이 진짜 git 의 「레포 아님」 으로 공허하게 통과하지 않는다)" || no "파일시스템 경계 경우에 가짜 git 이 돌지 않았다(위 두 단언이 진짜 git 의 「레포 아님」 으로 공허하게 통과했을 수 있다)"
  o="$(side hint)"
  assert_contains "$o" "hint merged=$NG/work-hint/tmp-merged" "힌트 줄이 붙은 다른 까닭의 실패는 git 밖으로 치지 않는다(전제)"
  assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(fatal: boom-hint)" "까닭 글은 힌트 줄이 아니라 fatal: 줄이다"
  o="$(side nofatal)"
  assert_contains "$o" "nofatal merged=$NG/work-nofatal/tmp-merged" "fatal: 줄이 없는 실패도 git 밖으로 치지 않는다(전제)"
  assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(error: boom-nofatal)" "fatal: 줄이 없으면 까닭은 마지막 줄이다"
  o="$(side empty)"
  assert_contains "$o" "empty merged=$NG/work-empty/tmp-merged" "빈 오류의 실패도 git 밖으로 치지 않는다(전제)"
  assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(git rc 1)" "오류 글이 비면 까닭은 종료 코드다"
  o="$(side why)"
  assert_contains "$o" "why merged=$NG/work-why/tmp-merged" "후보가 모두 떨어지면 실행 폴더 안을 쓴다(전제)"
  assert_contains "$o" "$NG/file: 쓸 수 있는 폴더가 아니다" "대체 길 알림: 폴더가 아닌 후보의 까닭"
  assert_contains "$o" "$WR: git 작업 트리 안이다" "대체 길 알림: git 안 후보의 까닭"
  assert_contains "$o" "$NG/a: 폴더를 만들지 못했다(PermissionError: Permission denied)" "대체 길 알림: 폴더를 만들지 못한 까닭을 버리지 않는다"
else
  no "전제: /tmp 아래에 git 작업 트리 밖 폴더를 만들지 못했다 — 장면 19 를 돌리지 못했다"
fi

# 19b — 멈춘 예외에 기준 사본 실행 꼴을 싣지 못하면 그 사실을 다른 [spec-distill] 알림과 같은 표준 출력에 한 줄로 남기고
#   원래 예외를 그대로 올린다
cat > "$T/sticky.py" <<'EOF'
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import merge_check as m
class Sticky(Exception):
    def __setattr__(self, key, value):
        raise AttributeError("read-only")
def stub(cmd, pattern, base, merged, work, tmps, res):
    res["base_run"] = "listed"
    raise Sticky("x")
m._compare_command = stub
try:
    m.compare_command("true", None, Path("."), Path("."), Path("."), {})
except Sticky:
    print("reraised Sticky")
EOF
o="$(python3 "$T/sticky.py" "$ROOT/plugins/spec-distill/scripts" 2>"$T/sticky.err")"
assert_contains "$o" "reraised Sticky" "실행 꼴을 싣지 못해도 원래 예외를 그대로 올린다"
assert_contains "$o" "[spec-distill] 멈춘 예외(Sticky)에 기준 사본을 어떻게 돌렸는지(listed)를 싣지 못했다(AttributeError) — 머리 줄 꼬리가 실제와 다를 수 있다" "실행 꼴을 싣지 못하면 표준 출력에 한 줄로 알린다"
{ printf '%s' "$o" | grep -qF 'reraised Sticky' && printf '%s' "$o" | grep -qF '싣지 못했다(AttributeError)'; } || printf '      sticky 표준 오류: %s\n' "$(cat "$T/sticky.err")"


# 20 — fallback_ignores_support: 테스트 명령 설정이 없는 레포의 대체 경로는 배정의 support 행(지원 파일)을 러너로 돌리지 않는다
#   (AC18 · qg 설계 2026-11-24 §5). 지원 파일(tests/data.txt)이 바뀌어도 그 폴더의 셸 단위만 두 사본에서 한 번씩 돈다.
mkrepo fs; mkdir -p "$W/tests"
cat > "$W/tests/t.sh" <<'EOF'
#!/usr/bin/env bash
printf '%s\n' "$PWD" >> "${MC_LOG:-/dev/null}"
exit 0
EOF
chmod +x "$W/tests/t.sh"; put tests/data.txt a; push_base; put tests/data.txt b; branch_with feature/fs
out="$(MC_LOG="$T/fs.log" mc --branch feature/fs)"; rc=$?
assert_eq "$rc" "0" "fallback_ignores_support: 지원 파일이 바뀐 대조가 끝난다 → rc 0"
assert_contains "$out" "무엇을 돌렸나: 탐지한 러너 shell" "fallback_ignores_support: 돌린 러너는 shell 하나다"
assert_not_contains "$out" "support" "fallback_ignores_support: support 를 러너로 돌리거나 이름으로 싣지 않는다"
assert_eq "$(wc -l < "$T/fs.log" | tr -d ' ')" "2" "fallback_ignores_support: 그 폴더의 셸 단위가 두 사본에서 한 번씩 돌았다"


# #392 — 테스트 명령 · 탐지 경로가 만드는 바이트코드 캐시는 사본별 임시 폴더(대조가 끝나면 지운다) 아래로 간다.
#   사용자가 비어 있지 않은 값을 정했으면 덮지 않고, 빈 값은 정하지 않은 것으로 본다.
pyc_probe() {   # pyc_probe <PYTHONPYCACHEPREFIX 처리: unset|empty|<값>> — run_command 가 테스트 명령에 준 값
  ( mode="$1"
    case "$mode" in unset) unset PYTHONPYCACHEPREFIX ;; empty) export PYTHONPYCACHEPREFIX= ;; *) export PYTHONPYCACHEPREFIX="$mode" ;; esac
    python3 -I -c 'import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import merge_check as m
rc, out = m.run_command("printf \"<%s>\" \"$PYTHONPYCACHEPREFIX\"", Path(sys.argv[2]), Path(sys.argv[2]) / "side-tmp")
print(out.split("\n")[0])' "$ROOT/plugins/spec-distill/scripts" "$T" )
}
assert_eq "$(pyc_probe unset)" "<$Tn/side-tmp/pycache>" "pycache: 테스트 명령의 캐시 자리는 사본 임시 폴더 아래다"
assert_eq "$(pyc_probe empty)" "<$Tn/side-tmp/pycache>" "pycache: 빈 값은 정하지 않은 것으로 본다"
assert_eq "$(pyc_probe /x/mine)" "</x/mine>" "pycache: 사용자가 정한 값은 그대로다"

# 남은 공간 점검 — 사본을 만들기 전에 본다(환경 변수는 시험용으로 남은 바이트를 갈아 끼운다)
mkrepo sp 'test_command: true\n'; put README.md r; push_base; put x.txt x; branch_with feature/sp
sp_runs() { find "$W/.claude/spec-distill/conductor" -path '*merge-check/run-*' 2>/dev/null | wc -l | tr -d ' '; }
sp_head() { printf '%s\n' "$1" | grep -c '^\[spec-distill\] 스위트 대조 — feature/sp('; }
sp_lock() { find "$W/.claude/spec-distill/conductor" -name 'suite-lock*' 2>/dev/null | wc -l | tr -d ' '; }
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=1 mc --branch feature/sp)"; rc=$?
assert_eq "$rc" "3" "공간: 남은 공간이 모자라면 rc 3"
assert_eq "$(sp_runs)" "0" "공간: 모자라면 실행 폴더를 만들지 않았다"
assert_eq "$(sp_lock)" "0" "공간: 모자라면 잠금을 잡지 않았다"
assert_eq "$(sp_head "$out")" "0" "공간: 모자라면 머리 줄이 없다"
assert_eq "$(git -C "$W" worktree list | wc -l | tr -d ' ')" "1" "공간: 모자라면 사본이 없다"
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=1000000000000000 mc --branch feature/sp)"; rc=$?
assert_eq "$rc" "0" "공간(양의 짝): 넉넉하면 rc 0"
assert_eq "$(sp_head "$out")" "1" "공간(양의 짝): 넉넉하면 머리 줄이 난다"
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=abc mc --branch feature/sp)"; rc=$?
assert_eq "$rc" "0" "공간(점검 불가): 환경 변수가 정수가 아니면 막지 않고 rc 0"
assert_eq "$(sp_head "$out")" "1" "공간(점검 불가): 막지 않으면 머리 줄이 난다"
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES= mc --branch feature/sp)"; rc=$?
assert_eq "$rc" "0" "공간(빈 값): 빈 값은 정하지 않은 것으로 본다"

# 공간 — 어림은 대조할 브랜치 끝 커밋의 크기로 한다(기본 브랜치 크기가 아니다). 브랜치에만 큰 추적 파일을 더한다
mkrepo sb 'test_command: true\n'; put README.md r; push_base
python3 -c 'import sys; sys.stdout.buffer.write(b"x" * 3000000)' > "$W/big.bin"; branch_with feature/sb
sb_need() {  # sb_need <rev> — need_bytes 가 그 rev 에 내는 값
  ( cd "$W" && python3 -I -c 'import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import merge_check as m
rev = m.DEFAULT_REF if sys.argv[2] == "@base" else sys.argv[2]
print(m.need_bytes(Path("."), rev))' "$ROOT/plugins/spec-distill/scripts" "$1" 2>/dev/null | tail -1 )
}
sb_base="$(sb_need @base)"; sb_tip="$(sb_need feature/sb)"
assert_eq "$([ "${sb_base:-0}" -lt "${sb_tip:-0}" ] && echo yes || echo no)" "yes" "공간(브랜치): 픽스처 — 브랜치 어림이 기본 브랜치 어림보다 크다"
sb_free=$(( (sb_base + sb_tip) / 2 ))
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=$sb_free mc --branch feature/sb)"; rc=$?
assert_eq "$rc" "3" "공간(브랜치): 남은 공간이 기본 브랜치 어림엔 넉넉하나 브랜치 어림엔 모자라면 rc 3"
assert_eq "$(sp_runs)" "0" "공간(브랜치): 모자라면 실행 폴더를 만들지 않았다"
assert_eq "$(sp_lock)" "0" "공간(브랜치): 모자라면 잠금을 잡지 않았다"
out="$(SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=$(( sb_tip + 1000000 )) mc --branch feature/sb)"; rc=$?
assert_neq_3() { [ "$1" != "3" ] && echo yes || echo no; }
assert_eq "$(assert_neq_3 "$rc")" "yes" "공간(브랜치, 양의 짝): 남은 공간이 브랜치 어림보다 크면 공간 때문에 멈추지 않는다"

sp_probe() {  # sp_probe <rev> <남은 바이트> — check_space 가 멈추면 STOP<rc>, 그냥 돌아오면 RETURNED
  ( cd "$W" && SPEC_DISTILL_MERGE_CHECK_FREE_BYTES="$2" python3 -I -c 'import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import merge_check as m
try:
    m.check_space(Path("."), sys.argv[2], Path("."))
    print("RETURNED")
except m.Stop as e:
    print("STOP%d" % e.rc)' "$ROOT/plugins/spec-distill/scripts" "$1" 2>/dev/null | tail -1 )
}
assert_eq "$(sp_probe HEAD 1)" "STOP3" "공간(직접): 모자라면 Stop 3"
assert_eq "$(sp_probe HEAD 1000000000000000)" "RETURNED" "공간(직접, 양의 짝): 넉넉하면 돌아온다"
assert_eq "$(sp_probe no-such-rev 1)" "RETURNED" "공간(직접): git 이 크기를 못 주면 어림값을 지어내 막지 않고 돌아온다"

# 테스트 명령의 「알림: 」 줄 — 어느 사본의 것인지와 함께 판정 줄 위로 옮기고, 판정과 종료 코드에는 쓰지 않는다
mkrepo al 'test_command: bash run.sh\n'
put run.sh $'echo "중간 알림: y"\necho "알림: x" >&2'; push_base; put x.txt x; branch_with feature/al
out="$(mc --branch feature/al)"; rc=$?
assert_eq "$rc" "0" "알림(통과): 종료 코드 0"
assert_contains "$out" "판정: 새 실패 없음" "알림(통과): 판정은 그대로다"
assert_eq "$(printf '%s\n' "$out" | grep -c '^- 알림(합친 사본): x$')" "1" "알림(통과): 합친 사본의 알림이 한 번 나온다"
assert_eq "$(printf '%s\n' "$out" | awk '/^- 알림\(/{f=NR} /^판정:/{j=NR} END{print (f && f<j) ? "ok" : "bad"}')" "ok" "알림(통과): 알림 줄은 판정 줄 위에 있다"
assert_eq "$(printf '%s\n' "$out" | grep -c '^- 알림(')" "1" "알림(통과): 줄 머리가 아닌 「알림: 」 은 옮기지 않는다"
al_path="$(printf '%s\n' "$out" | sed -n 's/^- 테스트 출력 — 합친 사본: //p')"
assert_contains "$(cat "$al_path" 2>/dev/null)" "알림: x" "알림(통과): 그 실행의 출력을 남기고 경로를 알린다"
assert_not_contains "$out" "실패 출력" "알림(통과): 통과한 출력을 실패 출력이라고 하지 않는다"

for v in al2 al0; do   # al0 은 같은 명령에서 알림만 뺀 짝이다
  [ "$v" = al2 ] && note='echo "알림: $(cat side)"' || note=:
  mkrepo $v 'test_command: bash run.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
  put run.sh "$note"$'\necho "FAILED t: old"\nexit 1'; put side base-note; push_base
  put side merged-note; branch_with feature/$v
  out="$(mc --branch feature/$v)"; eval "rc_$v=$?"; eval "out_$v=\$out"
done
assert_contains "$out_al2" "- 알림(합친 사본): merged-note" "알림(양쪽 실패): 합친 사본의 알림"
assert_contains "$out_al2" "- 알림(기본 브랜치 사본): base-note" "알림(양쪽 실패): 기본 브랜치 사본의 알림"
assert_contains "$out_al2" "양쪽 다 있는 실패 1개: t: old" "알림(양쪽 실패): 알림은 실패 이름이 아니다"
assert_eq "$rc_al2 $(printf '%s\n' "$out_al2" | grep '^판정:')" "$rc_al0 $(printf '%s\n' "$out_al0" | grep '^판정:')" "알림(양쪽 실패): 판정과 종료 코드가 알림을 뺀 짝과 같다"
assert_not_contains "$out_al0" "- 알림(" "알림 없음: 알림 줄이 없다"

mkrepo al3 'test_command: bash run.sh\ntest_failure_pattern: "FAILED (.+)$"\n'   # 줄 머리를 못박지 않은 정규식
put run.sh 'cat side'; put side ok; push_base; put side "알림: FAILED sample"; branch_with feature/al3
out="$(mc --branch feature/al3)"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -c '^- 알림(합친 사본): FAILED sample$')" "0 1" "알림(느슨한 정규식): 알림 글을 실패 이름으로 읽지 않는다"
mkrepo al4 'test_command: bash run.sh\ntest_failure_pattern: "FAILED (.+)$"\n'
put run.sh 'cat side; ! grep -q "^FAILED" side'; put side "알림: FAILED sample"; push_base; put side "FAILED sample"; branch_with feature/al4
out="$(mc --branch feature/al4)"; rc=$?
assert_eq "$rc $(printf '%s\n' "$out" | grep -cxE -- '- (이 브랜치에만 있는 실패 1개: sample|양쪽 다 있는 실패 0개)')" "1 2" "알림(기준 쪽 · 느슨한 정규식): 기준 쪽 알림 글을 있던 실패로 읽어 새 실패를 놓치지 않는다"
# 실제 실행기의 알림이 대조를 거쳐 머지 준비 확인이 읽는 꼴로 나온다
mkrepo al5 'test_command: bash tools/suite/run-all.sh\ntest_failure_pattern: "^FAILED (.+)$"\n'
with_runner
put shared/tests/test_ok.sh "exit 0"; push_base
put shared/tests/test_once.sh "[ -e '$T/al5-ran' ] || { touch '$T/al5-ran'; echo '  ✗ once'; exit 1; }"; branch_with feature/al5
out="$(mc --branch feature/al5)"; rc=$?
got="$(printf '%s\n' "$out" | python3 -c '
import sys
sys.path.insert(0, sys.argv[1])
import merge_prep
for m in map(merge_prep._ALARM_RE.fullmatch, sys.stdin.read().split("\n")):
    if m: print(m[2])' "$ROOT/plugins/spec-distill/scripts")"
assert_eq "$rc $(printf '%s\n' "$got" | grep -c 'shared/tests/test_once.sh: once$')" "0 1" "알림(실제 러너): 실행기의 알림을 머지 준비 확인까지 읽는다"

# 멈춤 — Ctrl-C 를 받은 테스트 명령이 띄운 것을 치울 시간을 준다(치우는 데 1초). 기다리는 사이에 한 번 더 눌러도 같다
mkrepo ci 'test_command: bash run.sh\n'
put run.sh "trap 'sleep 1; touch \"$T/ci-clean\"; exit 130' INT; touch '$T/ci-up'; while :; do sleep 0.1; done"; push_base; put x.txt x; branch_with feature/ci
(cd "$W" && exec python3 -c '
import os, signal, subprocess, sys, time
p = subprocess.Popen(sys.argv[3:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
                     preexec_fn=lambda: signal.signal(signal.SIGINT, signal.default_int_handler))
end = time.time() + 60
while not os.path.exists(sys.argv[1]) and time.time() < end: time.sleep(0.05)
os.killpg(p.pid, signal.SIGINT)
time.sleep(0.5)
os.kill(p.pid, signal.SIGINT)
p.wait(timeout=30)' "$T/ci-up" - python3 "$MC" run --roadmap "$RM" --no-fetch --branch feature/ci)
[ -e "$T/ci-clean" ] && ok "멈춤: 테스트 명령이 스스로 치우고 끝난다" || no "멈춤: 테스트 명령을 치우기 전에 강제로 끝냈다"

finish

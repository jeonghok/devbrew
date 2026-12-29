#!/usr/bin/env bash
# compute-test-scope-candidates.sh — 차등 테스트 후보의 바닥(R17). 오케스트레이터는 여기에 더하기만 한다.
#
#   compute-test-scope-candidates.sh                          변경 = 기준선(merge_base) 대비 작업트리 + 무시되지 않는 untracked
#   compute-test-scope-candidates.sh --topic <boundary> <tree>  변경 = <boundary>..<tree> (토픽 스코프)
#   compute-test-scope-candidates.sh --emit-guards            `# guards:` 선언이 변경에 걸린 테스트만
#   compute-test-scope-candidates.sh --total [--tree <tree>]  테스트 파일 수 (계획 줄의 분모)
#
# 끝 쪽 = 토픽 트리, 또는 작업 트리(디스크에 있는 파일 — 스테이지 안 한 삭제 · 부분 체크아웃으로 빠진 파일은 없다).
# 끝 쪽에 없는 파일은 어느 갈래로도 후보가 아니다. 작업 트리에서 위 폴더(링크면 그 대상)에 들어가지 못해 있는지
# 확인하지 못한 후보, 읽지 못한 tests/ 아래 .sh · .py(`# guards:` 를 확인하지 못했다)는 exit 4 다. 대상 없는 링크에는
# 읽을 선언이 없다(토픽 모드도 링크 글만 읽는다). 토픽 모드에서 락의 내용을 git 에서 읽지 못해도 exit 4 다.
# 이름은 git 에서 NUL 로 끊어 받아 글자 그대로 다룬다 — 큰따옴표 · 역슬래시 · 제어 글자 · 비ASCII 가 든 이름도 같다.
# 후보는 한 줄에 하나로 낸다 — 다음 단계(결과 짝짓기)가 배정 파일을 UTF-8 로 읽어 splitlines() 로 줄을, 탭으로 칸을
# 나누므로 끝 쪽에 남은 후보의 이름이 그 규칙으로 한 줄 한 칸이 되지 않으면(줄바꿈 · CR · 세로 탭 · 탭 · UTF-8 아님 …)
# exit 4 다. 후보가 아닌 이름은 막지 않는다. 링크를 끝까지 따라가지 못한 후보(ELOOP)도 있는지 확인하지 못한 것이다.
# `# guards:` 글롭은 bash 의 `case` 로 맞춘다(커버리지 검사와 같은 뜻).
# 후보 = 끝 쪽에 있는 바뀐 테스트 파일 ∪ 바뀐 소스와 이름이 맞는 테스트(test_<b>.py · <b>_test.py · <b>.test|spec.[jt]sx?)
#        ∪ 머리 30줄의 `# guards: <글롭>...` 이 바뀐 파일에 걸리는 tests/ 아래 .sh · .py
#        ∪ 바뀐 지원 파일(tests · test 폴더 아래 이름이 테스트 꼴이 아닌 파일)의 길 위 폴더에 바로 든 테스트 꼴 파일.
# 테스트 꼴 이름: 마지막 성분이 `test_` 로 시작하거나 `_test.<확장자>` · `.test.<확장자>` · `.spec.<확장자>` 로 끝난다.
# 출력: 리포 상대 경로 한 줄에 하나, 바이트 순 정렬 · 중복 제거. 빈 출력은 「후보가 없다」이다.
# Exit: 0 = 성공 · 1 = git 이 이 폴더의 레포를 열지 못했다 · 4 = 범위나 분모를 확정하지 못했다(빈 결과가 아니다 — R17).
#
# 계산은 옆 파일 compute-test-scope-candidates.py 가 한다 — 파일 이름을 bash 의 글줄로 다루면 NUL 을 담지 못해 다른
# 글자로 바꿔 담아야 하고, 셸 검사로는 「없다」와 「들어가지 못한다」를 가를 수 없다(이슈 #460).
set -u

why="$(git rev-parse --git-dir 2>&1 >/dev/null)" \
  || { echo "compute-test-scope-candidates: git 이 이 폴더의 레포를 열지 못했다: ${why%%$'\n'*}" >&2; exit 1; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# 하위 디렉토리에서 불려도 같은 답이 나오게 한다 — git diff 는 루트 상대, ls-files 는 cwd 상대다.
top=$(git rev-parse --show-toplevel 2>/dev/null) && [ -n "$top" ] && cd -- "$top" \
  || { echo "compute-test-scope-candidates: 작업트리 루트를 알 수 없다" >&2; exit 4; }
PY_PART="$SCRIPT_DIR/compute-test-scope-candidates.py"
[ -f "$PY_PART" ] || { echo "compute-test-scope-candidates: 계산 부분 $PY_PART 가 없다 — 범위를 확정하지 못했다" >&2; exit 4; }
command -v python3 >/dev/null 2>&1 || { echo "compute-test-scope-candidates: python3 이 없다 — 범위를 확정하지 못했다" >&2; exit 4; }
# -I: PYTHONPATH · 사용자 site 를 보지 않는다 — 검사 대상 레포에 둔 re.py 같은 파일이 불리지 않는다.
python3 -I "$PY_PART" "$SCRIPT_DIR" "$@"
rc=$?
# 계산 부분이 낼 수 있는 값은 0 · 4 다. 그 밖(읽지 못하는 파일의 2 · 잡히지 않은 예외의 1 · 신호)은 약속한 4 로 바꾼다 —
# 1 은 「git 이 이 폴더의 레포를 열지 못했다」라 그대로 두면 다른 뜻이 된다.
case "$rc" in 0|4) exit "$rc" ;; esac
echo "compute-test-scope-candidates: 계산 부분이 종료 코드 $rc 로 끝났다 — 범위를 확정하지 못했다" >&2
exit 4

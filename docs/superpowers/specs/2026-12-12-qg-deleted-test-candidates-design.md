# qg 차등 테스트 — 지운 테스트 파일을 후보에서 뺀다 (이슈 #460)

## 무엇을 왜

- 테스트 파일을 지우는 변경을 qg 로 리뷰하면 판정이 `not-certified (silent-drop)` 로 끝난다. 리뷰어 · 차등 테스트가 모두 깨끗해도 그렇다.
- 지휘자 경유 리뷰에서는 이것이 「지적 목록을 얻지 못함」 으로 가려져, 리뷰가 돌았는데도 PR 기록에 「qg 리뷰 없이 감」 으로 남는다.
- 테스트 지우기는 드물지 않다(`docs/removed-tests.md`).

## 원인 (확인함)

- `shared/test-selection/compute-test-scope-candidates.sh` 의 후보 네 갈래 가운데 「바뀐 테스트 파일」(`changed_tests`)만 끝 쪽 파일 목록(`universe`)을 보지 않고 `git diff --name-only` 를 그대로 쓴다. 이름 일치 · 지원 파일 · `# guards:` 는 `universe` 안에서만 고른다.
- 임시 레포에서 `tests/test_a.sh` · `tests/test_b.py` 를 지우는 커밋을 `--topic HEAD~1 HEAD` 로 돌리면 두 파일이 후보로 나온다.
- 지운 파일은 러너 종류와 무관하게 silent-drop 이 된다 — 셸 · unittest 는 끝 트리에서 맡을 수 없어 `unclaimed`, pytest · jest 는 이름으로 맡지만 (기준 통과, 끝 없음) = `SILENT_DROP`(`diff-test-results.py` 판정 표).

## 목표 · 비목표

- 목표: 끝 쪽에 없는 테스트 파일은 후보가 되지 않는다. 그 결과 테스트를 지우는 변경도 다른 조건이 깨끗하면 인증받는다.
- 목표: 끝 쪽에 **있는데** 맡는 러너가 없는 후보는 지금처럼 `unclaimed` → silent-drop 으로 인증을 막는다.
- 비목표: 지운 테스트가 지키던 것이 사라지는지 판단하기 — `docs/testing.md` 의 지우기 승인과 `docs/removed-tests.md` 기록이 맡는다.
- 비목표: 판정 표(`ATTR`)의 (P, A) = `SILENT_DROP` 을 바꾸기. 후보에 든 파일이 끝에서 사라진 것은 여전히 계약 위반이다.
- 반목표: 지운 파일을 걸러 내는 김에 진짜 `unclaimed` 까지 가려지는 것.

## 접근 (사용자가 1 을 고름)

1. **끝 쪽에 없는 후보를 후보 계산에서 뺀다 — 고름.** 고칠 곳이 한 자리이고 모든 러너에 같게 맞는다.
2. 지운 테스트를 기준 쪽에서만 돌려 「사라진 확인 n개」 로 보인다 — 판정 표에 새 분류, 배정 · 실행 · 결과 파일까지 손대야 한다. 얻는 정보(「지우기 전엔 통과했다」)가 변경 판단에 거의 보탬이 안 된다.
3. 지휘자의 가르는 쪽(`qg_review_state.py back`)만 고친다 — qg 를 혼자 쓸 때는 그대로 막히고, 판정을 바깥에서 덮는다.

## 정한 것

- `changed_tests` 를 끝 쪽에 있는 경로로 거른다.
  - `--topic <boundary> <tree>`: `<tree>` 의 파일 목록(`universe`)에 있는 것만.
  - 작업 트리 모드: 작업 트리에 실제로 있는 것만 — `git ls-files` 는 스테이지하지 않은 삭제를 여전히 싣으므로 `universe` 소속만으로는 모자란다. (내 판단)
    - 있는지는 후보마다 디스크에서 본다. git 의 삭제 목록(`ls-files --deleted`)은 권한 때문에 읽지 못한 파일도 지운 것으로 싣고, 부분 체크아웃(skip-worktree)으로 빠진 파일은 싣지 않아 쓰지 않는다. 「있다」는 파일이나 링크뿐이다(같은 이름의 폴더만 남았으면 없다). 위 폴더(링크면 그 대상)에 들어가지 못해 있는지 확인하지 못한 후보는 exit 4 다(R17). 이름은 git 에서 NUL 로 끊어 받아(`-z`) 디스크의 이름 그대로 다루고, 줄바꿈이 든 후보만 exit 4 다. (qg 리뷰 뒤 고침)
- 지운 테스트 수를 따로 알리지 않는다 — 본 사람이 할 일이 없다. 지운 사실은 리뷰어가 보는 diff 에 있다. (내 판단, 사용자에게 밝힘)
- 스크립트 머리말의 후보 정의(`:9`)에 「끝 쪽에 있는」 을 적는다.

## 판 올림

`compute-test-scope-candidates.sh` 는 quality-gates · spec-distill 둘 다 심볼릭 링크로 싣는다 — 두 플러그인 모두 patch 판을 올리고 CHANGELOG 에 적는다. spec-distill 은 이 스크립트를 분모(`--total`)에만 쓰므로 동작은 바뀌지 않는다.

## 만드는 사람에게 남긴 것

- 거르는 방식(awk 조인 · `[ -e ]` 등)과 테스트 위치 — 기존 `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` 에 케이스를 더하는 것이 자연스럽다. 케이스: 지운 셸 · 지운 `.py` 테스트(토픽 모드), 스테이지 안 한 삭제(작업 트리 모드), 끝에 있는 테스트는 그대로 후보, 지운 파일과 있는 파일이 섞인 경우.
- `differential-test.md` · README 의 후보 설명에 손댈지는 글자가 실제로 틀려지는지 보고 정한다.

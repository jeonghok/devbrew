# `shared/suite-lock/` — 공유 스위트 잠금

`suite_lock.py` 의 정본이다. 전체 스위트처럼 무거운 테스트 실행이 같은 시각에 겹치지 않게 잠금 폴더 하나를 쥐고 명령을 돌린다.

## 누가 쓰나

- spec-distill — 리더의 스위트 대조(`merge_check.py`)와 하위 agent 의 전체 스위트. 리더 스크립트(`conductor_ledger.py` · `control_plane.py` · `conductor_status.py`)는 잠금 상태를 읽는다.
- quality-gates — 차등 테스트의 테스트 명령마다.

## 링크 꼴

- 두 플러그인은 자기 `scripts/` 에 같은 이름의 상대 심볼릭 링크를 둔다 — `ln -s ../../../shared/suite-lock/suite_lock.py plugins/<플러그인>/scripts/suite_lock.py`. 설치할 때 링크가 어떻게 되는지는 `shared/README.md` 에 있다.
- 링크가 정본을 가리키는지는 `shared/tests/test_copy_of_contract.sh` 가 잰다.

## 바꿀 때

- 명령줄(`show` · `run`)과 종료 코드 값(show 0 · run 은 명령의 종료 코드 · 75 바쁨 · 3 쓸 수 없음 · 2 사용법)은 두 플러그인이 기대는 계약이다.
- `run` 이 표준 출력에 내는 글도 계약이다 — `[suite-lock] 잡았다 — ` · `[suite-lock] 풀었다 — ` · `[suite-lock] 잠금을 잡지 못했다 — ` 줄 머리와, 못 잡은 줄 끝의 `describe` 꼴 ` — 주인 <주인> · 잡은 시각 <시각>`. quality-gates 의 잠금 감싸개(`plugins/quality-gates/scripts/with-suite-lock.sh`)가 이 글자로 명령의 출력을 가르고 겹침 줄의 주인 · 잡은 시각을 읽는다 — 바꾸면 겹침 줄의 주인 칸이 「잠금을 쓸 수 없었다」 로 떨어진다. 바꿀 때는 `plugins/quality-gates/tests/test_with_suite_lock.sh` 도 돌린다.
- 잠금 자리에 잠금 꼴이 아닌 것(폴더가 아닌 것 · `owner` 파일 말고 다른 것이 든 폴더)이 있으면 치우지도 옮기지도 않고 기다리지 않은 채 3 으로 끝난다. Finder 가 남긴 `.DS_Store` · `._*`(AppleDouble) 파일이 든 남은 잠금도 같다 — 사람이 그 잠금 폴더를 지울 때까지 3 이다.
- 잠금 꼴이 아니어도 `owner` 가 있으면 상태 줄(`show` · 못 잡은 까닭)은 주인과 살았는지를 먼저 말하고, 다른 것이 섞였다는 말은 ` — 주인 ` 앞에 붙인다. `owner` 가 있는데 읽지 못한 잠금(권한 · 깨진 UTF-8)은 나이와 무관하게 잡힌 것으로 본다 — 주인 자리는 `(읽지 못함)` 이고, 기다려도 못 잡으면 75 다. 이 잠금과 프로세스 번호가 없는 주인의 잠금은 `state()` 와 `Busy` 의 `unsure` 가 참이다 — 읽는 쪽은 그때 스위트가 돈다거나 기다리면 풀린다고 말하지 않는다.
- 이 파일의 동작을 바꾸는 변경은 공유본 변경이다 — 링크한 두 플러그인의 스위트로 잰다(시험은 `plugins/spec-distill/tests/test_suite_lock.py`). 판 올림은 `CLAUDE.md` 의 판 올림 규칙을 따른다.

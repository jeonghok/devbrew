# E7 발견 처분표 — 지휘 문서와 스크립트

기준은 2026-12-25 의 `main`(`e42e27c1c`)이다. 2026-12-24 에 `3376aaa88` 에서 모든 행을 다시 대조했고, 그 뒤 머지된 #524 · #525 · #527 · #531 · #532 와 겹치는 행을 다시 열어 자리와 처분을 맞췄다. 설계는 `docs/superpowers/specs/2026-12-24-conducting-cleanup-design.md` 다. 조사 발견 214건에 재확인 때 더한 여섯(새-1 · 새-2 · E7-RUL · E7-E1A · E7-E1B · E7-P23)과 설계 리뷰 때 더한 하나(E7-PI)를 보탠 221건이고, 뿌리가 같은 발견은 한 행에 묶었다. 경로 앞의 `SD/` 는 `plugins/spec-distill/` 다.

- 처분: 고침 126 · 지움 33 · 닫음 58 · 넘김 4. 넘김은 끝난 것이 아니다. 받는 로드맵에서 고침 · 지움 · 이유를 적고 닫음 가운데 하나로 끝날 때까지 E9 의 집계에서 「미완료」 로 따로 센다(사용자 2026-12-25).
- PR 마다: PR 1 에서 13 · PR 2 에서 146. PR 2 는 앞부분(버그) 29 와 뒷부분(글과 정리) 117(고침 84 · 지움 33)이다. 54-RC4 의 아홉 행은 수로는 PR 1 에 한 번 셌다.
- 2026-12-24 에 다시 대조했을 때 220건 가운데 209건이 전부나 일부 남아 있었고, 9건은 이미 고쳐졌고, 2건은 확인하지 못했다. 남은 것 가운데 42건은 돌려 보고 167건은 그 자리에서 읽었다.
- 고치기 직전에 자리를 다시 본다. PR 2 의 줄 번호는 그 파일을 고치는 열린 PR 들이 머지된 뒤 한꺼번에 다시 맞춘다. 처분이 달라지면 이 표를 같은 PR 에서 고친다.
- 「어느 PR」 칸이 `넘김` 이나 `닫음` 이 아닌 행은 고친 뒤 그 칸에 PR 번호를 적는다. 이 표가 E9 에 넘기는 처분 기록이다.
- 테스트를 지우거나 합치거나 줄이는 행은 방향만 정해졌다. 줄 단위 표를 따로 승인받은 뒤에 고친다(설계의 「지우거나 줄이는 테스트」).

## 가. 상태 브랜치와 새 형식

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 54-RC4 (9건 ①) | 올리기가 실패한 뒤 남이 먼저 올리면, 다음 쓰기에서 이 기계가 만든 커밋까지 「남의 고침을 재지 못했다」 로 닫힌다. 올리지 못한 커밋이 STATUS 뿐일 때만 난다. 임시 레포에서 재현했다 | SD/scripts/leader_seat.py:634 `settle` · 100 `confirm_at`(595 `confirm` 과 235 `_reset` 이 부른다) | 고침 | 확인한 끝을 원격에 실제로 올라간 끝까지만 옮기고, 그 뒤에 이 기계가 쓴 커밋의 「씀」 줄은 남긴다. 끝을 적는 세 명령(`settle` · `confirm --confirmed` · `rules-reset`)에 모두 적용한다. origin 이 없는 레포는 지금처럼 로컬 끝을 적는다. 이미 적힌 끝이 더 앞서 있으면 뒤로 옮기지 않되, 원격이 되돌려져 그 끝이 지금 확인한 끝의 이력에 없으면 올라간 끝을 적는다(사용자 2026-12-25, 물음 2). origin 은 있는데 원격 추적 ref 가 없거나 로컬과 갈라져 올라간 끝을 모르면 옮기지 않고 그렇다고 알리며, `confirm --confirmed` 는 1 로 끝난다(할 일은 `conducting-step-5.md` 12행에도 적는다). 기록 줄은 실제로 적은 끝을 보인다. `sync` 는 현황이 그대로여도 올리지 못한 커밋을 올린다. 앞선 고침이 만든 회귀라, 그 고침의 테스트를 함께 돌린다. #538 이 `settle` 과 `confirm_at` 의 같은 줄을 잠금으로 감싼다. 뜻은 부딪히지 않고, 뒤에 머지하는 쪽이 두 고침을 합친다 | PR #566 |
| 54-RC4 (9건 ②) | 올리지 못한 규칙 줄과 남이 올린 같은 줄이 만나면 두 줄이 되고 「갈라짐」 으로 남는다 | SD/scripts/conductor_branch.py:680 `_line_edit` · 707 `_replay` | 고침 | 규칙 사본을 다시 얹을 때, 얹을 자리에 이미 있는 줄은 더하지 않는다. `rules-base.md` 는 한 줄만 남긴다 — 한쪽 커밋이 다른 쪽의 조상이면 더 오래된 쪽이다. 조상이 아니거나 알 수 없으면 합치지 않고 지금처럼 「갈라짐」 으로 멈추며 두 커밋을 보인다. 사본을 처음 만든 커밋은 그 커밋이 적은 기본 브랜치의 규칙 글과 견준다. `sync` 가 사본을 지운 커밋을 다시 얹을 때는 저쪽이 그 사이 고친 사본을 남기고, 규칙 사본을 읽지 못하면 다시 얹지 않고 3 으로 멈춘다(둘 다 구현 때 더함). 있던 사본을 고친 커밋에도 같은 출발 기록 규칙을 쓴다. 얹을 자리의 사본이 없어졌으면 이쪽 줄을 모두 두고 「갈라짐」 으로 한다. `sync` 는 쓴 뒤의 끝에서 갈라짐을 본다(셋 다 머지 앞 리뷰 때 더함). 대기 줄은 같은 글이 두 사건일 수 있어 지금대로 둔다 | PR #566 |
| 54-RC4 (9건 ③) | 동시에 두 번 부르면 종료 코드 2 인데 로컬 커밋이 남을 수 있다 | SD/scripts/conductor_branch.py:791 `_undo_write` | 고침 | 되돌리지 못했으면 거절 글에 「로컬 커밋이 남았다」 를 적는다. 다시 얹다가 멈춘 거절도 남은 커밋을 적는다. 되돌리기는 그 사이 끼어든 다른 쓰기의 커밋을 빼지 않는다(둘 다 리뷰 때 더함). 디스크 오류처럼 거절이 아닌 실패에서도 남은 커밋을 적는다(머지 앞 리뷰 때 더함). 잠금은 만들지 않는다 | PR #566 |
| 54-RC4 (9건 ④) | 기본 브랜치에 규칙 파일이 없으면 첫 규칙 고침이 바로 「갈라짐」 이 된다 | SD/scripts/leader_seat.py:274 `_rules_state` | 고침 | 출발 커밋에도 지금 기본 브랜치에도 파일이 없다고 확인했을 때만 「올릴 것」 으로 판정한다. 읽기 실패는 없는 것과 가른다(`git ls-tree --full-tree`). 기본 브랜치의 규칙을 읽지 못하면 `rules-branch` 는 빈 글과 견준 차이 대신 까닭을 낸다. 고칠 규칙 글을 읽지 못하면 `rules-add` · `rules-drop` 은 쓰지 않고 3 으로 끝난다(둘 다 리뷰 때 더함) | PR #566 |
| 54-RC4 (9건 ⑤) | `confirm` 의 보고와 `pending` 출력에 크기 한도가 없다. 규칙 3,000줄을 넣으니 1,277,363바이트가 나왔다 | SD/scripts/leader_seat.py `_foreign_report` · `_unwritten_report` | 고침 | 남의 고침과 이 기계가 쓴 고침 목록을 더해 한도를 넘으면 전문을 지금과 같은 꼴로 그 로드맵의 지휘 자료 폴더(`files/report/`) 안 파일에 쓰고, 경로 · 「끝까지 읽은 뒤 확인한다」 · 「확인할 끝:」 줄을 낸다. 종료 코드는 지금과 같다. 파일을 쓰지 못한 때만 3 으로 멈춘다. `pending` 도 같다 | PR #566 |
| 54-RC4 (9건 ⑥) | 확인을 받은 뒤에는 꼴이 틀린 대기 줄이 파일에 남아 있어도 0개로 센다 | SD/scripts/leader_seat.py:430 `pending_rows` · SD/scripts/conductor_ledger.py `_flush_seat` · `c_pending` | 고침 | 꼴이 틀린 줄의 총수를 세는 작은 함수를 따로 두고 「꼴이 틀려 읽지 못한 대기 줄 n」 으로 알린다. `pending_rows` 가 돌려주는 꼴은 바꾸지 않는다(#538 의 `user_words.py` 가 부른다). 지금 세는 값에 합치면 확인받은 줄까지 「확인되지 않은 남의 고침」 이라고 하게 된다(테스트가 막는다) | PR #566 |
| 54-RC4 (9건 ⑦) | 갈라진 상태 브랜치에서 대기 줄 쓰기가 종료 코드 1 로 끝난다. 새 클론에서는 원격에 브랜치가 있어도 대기 줄이 기계 상태로 간다 | SD/scripts/leader_seat.py:374 `pending_on_branch` | 고침 | `pending_on_branch` 는 받아 둔 원격 추적 ref 도 보되 네트워크는 쓰지 않고, 돌려주는 꼴(참 · 거짓)도 그대로다. 로컬 상태 브랜치 없이 대기 줄을 더하거나 지우거나 옮길 때만, 어느 파일도 바꾸기 전에 `ensure` 의 받아 오기 길로 한 번 받아 본다. 결과마다의 동작은 설계의 「새로 받은 레포」 표에 있다. 갈라졌을 때 멈추는 것은 두고, 거절 글에 먼저 맞추라는 명령을 적는다. `sync` 는 쓴 뒤에도 갈라져 있을 때만 갈라졌다고 알리고, `flush` 는 자기가 읽어 옮긴 줄만 빼 그 사이 더해진 줄을 남긴다(둘 다 리뷰 때 더함). origin 을 읽지 못해도 추적 ref 가 있으면 `drop` · `flush` 는 멈춘다. 쓰다가 실패하면 상태 브랜치에 남은 줄을 다시 세어 적는다(둘 다 머지 앞 리뷰 때 더함) | PR #566 |
| 54-RC4 (9건 ⑧) | `rules-branch` 가 git 이 받는 이름(`+` · `@` · 한글)을 거절한다 | SD/scripts/leader_seat.py `_SEGMENT` · `_check_branch_name` | 고침 | 닫힌 글자 목록을 빼고 `git check-ref-format refs/heads/<이름>` 의 답을 쓴다. 그 명령을 `conductor_branch.py` 의 허용 목록 `GIT_ALLOWED` 에 더한다. `HEAD` · `@` · `-` 나 `+` 로 시작하는 이름 · 상태 브랜치 접두는 따로 거절한다(`@` 와 앞의 `+` 는 사용자 2026-12-25, 물음 3). 작은따옴표가 든 이름과, `visible()` 이 `\x..` · `\u....` 로 보이는 글자(제어 · 서식 글자 등)가 든 이름도 거절한다. git 이 이름을 확인하지 못하면 3 이다. `conductor-state-branch.md` 46행의 `--ref` 값과 48행의 `--branch` 값에 작은따옴표를 치고 50행의 제한 문장을 고친다 | PR #566 |
| 54-RC4 (9건 ⑨) | 세션 꼬리의 멈춤 문장이 시작 묶음 명령을 돌리지 않는 다른 서버 담당자에게도 간다 | SD/references/conductor-dispatch.md:129 · 197 | 고침 | 세션 꼬리의 멈춤 문장(129행)에 「시작 묶음 명령을 받았으면」 이라는 조건을 붙인다. 재현된 것은 이 문장뿐이다. 197행(#526 뒤 203행)은 재현되지 않아 고치지 않는다 — 다른 서버로 보낼 때는 그 줄이 통째로 다른 글로 바뀐다(`conductor-remote.md`). #526 이 머지돼 PR 1 에 넣는다. 지휘 맥락 경제 E5 가 이것도 기다린다(사용자 2026-12-25) | PR #566 |
| E7-PI | 정비 E3 이 project-init 을 지운 뒤에도 지휘 스크립트와 문서가 그 훅을 근거로 든다. 훅과 견주는 테스트는 늘 건너뛰게 된다(설계 리뷰 때 더함, E3 이 넘김) | SD/scripts/conductor_branch.py:318 · SD/scripts/leader_seat.py:307 · SD/references/conductor-state-branch.md:50 · SD/tests/test_leader_seat.py:488 · SD/tests/test_conductor_branch.py:202 | 고침 | 훅 이야기를 브랜치 규칙 자체의 설명으로 바꾼다. `test_same_verdict_as_the_project_init_hook` 은 삭제 표의 승인을 받은 뒤 PR 2 에서 지운다 | PR #566(테스트 지우기는 PR 2 뒷부분) |
| 12-RC1 | 상태 브랜치 지우기의 거절 글 둘이 없어진 명령 `send` · `ack` 를 권한다 | SD/scripts/conductor_branch.py:1023 · 1024 | 고침 | 두 글에서 `send` · `ack` 를 빼고 `sync` · `waiting` 만 남긴다 | PR #566 |
| 54-RC11 | 원격에 올라가는 현황판이 `-` · `;` · `>` 등 바로 뒤의 절대경로를 가리지 않는다 | SD/scripts/conductor_branch.py:226 `redact` | 고침 | 앞 글자 목록에 `- ; > < @ *` · 세로 막대 · 줄표 · 가운뎃점과 여는 괄호 · 여는 따옴표 전부(유니코드 분류 Ps · Pi — 머지 앞 리뷰 때 넓힘)를 더한다. 한글 낱말 사이의 `/` 를 가리지 않는 지금 동작은 테스트로 지킨다(앞선 설계가 일부러 좁힌 까닭이다). `a-/b/c` 같은 글도 가리게 되지만, 더 가리는 쪽이라 받아들인다 | PR #566 |
| 54-RC9 | 상태 브랜치 목록을 읽지 못해도 꼴이 틀린 브랜치가 0개라고 낸다 | SD/scripts/conductor_branch.py:400 `_state_tails` | 고침 | 읽지 못했으면 None 을 돌려주고 `show` 가 「세지 못했다」 를 낸다 | PR #566 |
| 54-RC10 | 하위 폴더에서 부르면 판 번호 겹침을 보지 못한다 | SD/scripts/conductor_status.py:525 | 고침 | `ls-tree` 에 `--full-tree` 를 더한다 | PR #566 |
| 54-RC12 | 로드맵 밖 과제 둘이 같은 종류의 질문을 걸면 한 줄로 합쳐지고, 하나에 답하면 둘 다 내려간다 | SD/scripts/conductor_status.py:360 · 371 `waiting_add` · 388 `waiting_clear` · 685 · SD/scripts/conductor_state.py:191 | 고침 | 에픽 칸에 「로드맵 밖(<과제 이름>)」 을 적어 열쇠를 가른다. 에픽 칸의 꼴을 보는 세 자리가 이 꼴도 받게 한다. 칸 수는 바꾸지 않아 옛 줄도 읽힌다. `waiting clear --epic "로드맵 밖"` 은 이름 없는 옛 줄만 내리고, 이름 붙은 줄은 그 이름으로 내린다. `conductor-state-branch.md` 24행 둘레에 거는 법과 내리는 법을 더한다. 과제 이름이 원격에 올라가고, 옛 판의 리더는 이 줄을 「읽지 못한 기다리는 질문 줄」 로 센다. 이름에 든 기계 이름은 `<기계>` 로 올라가고 읽는 쪽이 받는다(머지 앞 리뷰 때 더함). 같은 컴퓨터에서 앞 판으로 시작한 세션은 이 줄이 있는 동안 그 로드맵의 기계 상태를 통째로 읽지 못한다 | PR #566 |
| 36-RC8 | 확인한 끝이 레포에 없으면 「이 기계가 쓴 고침」 이 목록과 보고에서 사라진다 | SD/scripts/leader_seat.py:551 | 고침 | 재지 못한 갈래에서도 「씀」 줄의 커밋을 싣고, 재지 못한 까닭을 확인된 것만 한 줄로 적는다. 지금 동작을 적은 `conductor-state-branch.md` 62행의 문장과 그 글자를 확인하는 테스트를 함께 고친다 | PR #566 |
| 42-RC4 | 줄 나눔 글자(U+2028)가 든 판정 줄이 중간에서 잘리고 뒤가 알림 없이 빠진다 | SD/scripts/conductor_state.py:447 `ledger_rulings` · SD/scripts/workflow_superpowers.py `ledger_lines` · SD/scripts/conductor_ledger.py:1847 | 고침 | 원장을 읽는 앞의 두 자리를 `split("\n")` 으로 바꾸고, 줄 안에 남은 줄 구분 글자를 보이는 표기로 바꾼다. `ledger rulings` 와 `job sync --ledger` 는 원장을 열 때 줄바꿈을 바꾸지 않는다 — 줄 안의 `\r` 도 같은 자리에서 잘렸다(구현 때 더함). 그러면 판정을 적는 `write-sections` 와 다시 읽는 `section_lines` 는 고칠 것이 없다(설계의 「줄 구분 글자」) | PR #566 |
| E7-RUL | 판정 줄을 세는 명령이 「Ruling 3: …」 처럼 번호가 붙은 꼴을 세지 않는다(재확인 때 더함) | SD/scripts/workflow_superpowers.py:86 `ruling_said` | 고침 | `Ruling` 과 콜론 사이에 숫자가 든 한 낱말(글자 · 숫자 · `-` · `_`)이 오는 꼴과, 그 뒤에 괄호 하나가 더 오는 꼴까지 센다(`Ruling 3:` · `Ruling R-T1a:` · `Ruling F1 (T5/T6):`). 「Ruling out:」 과 콜론이 없는 「Ruling 3 — 가」 는 세지 않는다. 별표 둘은 콜론 바로 뒤에 붙은 것만 뗀다 — 지금은 `**Ruling:** 가` 가 `Ruling: ** 가` 로 옮겨진다. `**Ruling: 라**` 는 지금 테스트의 기대(`라**`)대로 둔다. 실제 원장 44개에서 세는 줄이 850 에서 979 로 129 늘었고, 빠지거나 글이 바뀐 줄은 없다(2026-12-25) | PR #566 |
| 새-2 | 새 형식의 담당자는 막힘 파일을 「형식 정본의 꼴로」 쓰라는 말만 받는다. 정본이 `team-files.md` 라는 것도, 어디 있는지도, 그 꼴도 받지 못한다. 그래서 짐작해 쓰면 리더에게 「막힘 파일을 읽지 못했다」 로 뜬다(재확인 때 더함) | SD/scripts/start_bundle.py:53 `BLOCKED_LINE` · 404 · SD/templates/team/role-worker.md:17(#526 에서는 18) | 고침 | `BLOCKED_LINE` 에 정본의 절대경로와 그 안의 자리를 넣는다: 「…을 형식 정본(<SD>/references/team-files.md 의 `## §5 결과 파일` 안 「막힘 파일」 문단)의 꼴로 쓰고 …」. 「막힘 파일」 은 절이 아니라 `## §5 결과 파일` 안의 굵은 글씨 문단이다(339행). 경로는 스크립트가 있는 자리에서 구한다(바로 위 `맞추는 명령` 줄과 같은 법). 역할 틀은 고치지 않는다 — 이미 만든 로드맵은 틀의 사본을 쓰므로 닿지 않는다. 다른 서버에 묶음을 나를 때는 이 경로도 그 서버의 플러그인 폴더로 바꾸라고 `conductor-remote.md` 에 적는다. #526 이 머지돼 54-RC4 의 ⑨ 와 함께 PR 1 에 넣는다. 지휘 맥락 경제 E5 가 이것도 기다린다(사용자 2026-12-25) | PR #566 |
| 12-RC6 · 26-RC14 | 머리말이 이미 있는 `delete` 를 앞으로 더할 일로 적고, 가져오는 모듈 하나를 빠뜨렸다 | SD/scripts/conductor_branch.py:7 · 11 | 고침 | 7행을 지우고 가져오는 모듈 설명에 `conductor_status` 를 더한다. `conductor_ledger.py:19` 의 같은 꼴은 12-RC5 에서 함께 고친다 | PR #566 |

## 나. 판정 · git · 자원

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 31-RC3 · 34-RC9 · 38-RC6 | 작업 폴더를 지우기 전 확인이 `.env` 처럼 git 이 무시하는 파일을 보이지 않고 「깨끗하다」 고 한다 | SD/scripts/conductor_ledger.py:236 `dirty_lines` | 고침 | 무시된 파일을 폴더로 묶어(`git status --untracked-files=normal --ignored`) 지우기 전에 따로 된 줄로 보인다. `dirty_lines` 의 줄에 섞으면 지우기가 막히므로 섞지 않는다. 종료 코드는 0 그대로이고 「깨끗하다」 라고는 하지 않는다. `conducting-step-6.md` 4행에 한 문장을 더한다 — 무시된 파일 가운데 다시 만들 수 없는 것(`.env` 같은 것)이 있으면 지우기 전에 사용자에게 묻는다. `conducting-step-4.md` 7행도 지우기 전에 `cleanup-check` 를 돌리고 같은 때 묻게 한다. PR 이 아직 없는 feature/conductor-resource-use 가 이 함수를 `shared/workspace/reclaim.py` 로 옮겼으므로 그 PR 뒤에 옮긴 자리에서 고친다 | PR 2 앞부분 |
| 31-RC64 | 정리 명령의 다섯 가지: ① 생존 확인이 예외를 내면 아무 말이 없다 ② 잠금을 푼 뒤 지우기가 실패하면 풀린 채 남는다 ③ 뜻밖의 오류에 자취가 없다 ④ 일회용 대상에 준 `--unlock` 을 말없이 무시한다 ⑤ 뒤의 실패가 첫 원인을 가린다 | SD/scripts/conductor_ledger.py `_note_outer_live_lock` · `c_cleanup` · `c_cleanup_epic` · `_report_done` | 고침 | ① 확인하지 못했다고 알린다 ② 잠금이 풀린 채 남았다고 알린다(다시 걸지 않는다) ③ 표준 오류에 traceback 을 낸다 ④ 종료 코드 2 로 알린다 ⑤ 두 원인을 다 낸다. 재현한 것은 ① · ② 이고 나머지는 코드로 봤다 | PR 2 앞부분 |
| 31-RC8 · 34-RC11 | `drop --where 글=…` 이 다른 에픽의 같은 글 줄까지 지운다 | SD/scripts/conductor_ledger.py:1015 `c_drop` | 고침 | 고른 줄이 여러 에픽에 걸치면 지우지 않고 그 줄들을 보이며 종료 코드 2 로 멈춘다. 좁힐 수 있게 `--where` 를 두 번까지 받는다. `conducting-step-6.md` 13행과 `conductor-state-branch.md` 86행의 명령에 에픽 조건을 더한다. 34-RC11 의 나머지는 31-RC4 · 31-RC5 · 31-RC10 · 31-RC1 · 31-RC9 행에 있다 | PR 2 앞부분 |
| 26-RC7 | 로드맵 상태 계산이 git 오류를 「조상 아님」 으로 읽고 실패 목록에도 남기지 않는다 | SD/scripts/roadmap_status.py:157 `Git.is_ancestor` | 고침 | 종료 코드가 0 · 1 밖이면 그 커밋이 로컬에 있는지 본다(`git cat-file -e <커밋>` 이 1 이면 없음). 없으면 지금처럼 「머지됨(받기 전)」 이고, 있는데도 실패했을 때만 `failures` 에 적어 화면의 「git 읽기 실패」 로 드러나게 한다. 모두 적으면 받지 않은 머지가 있을 때마다 종료 코드가 1 에서 3 으로 바뀐다(`test_roadmap_status.sh` 1833행). 부르는 열 자리의 참 · 거짓은 그대로 둔다. `team_check.py` 쪽은 `bd1f9d917` 이 이미 고쳤다 | PR 2 앞부분 |
| 45-RC4 | 끊긴 링크를 「없다고 확인됨」 으로 읽는다. 권한 없는 폴더 안의 파일을 물으면 예외로 죽는다(재확인 때 새로 봄) | SD/scripts/roadmap_status.py:347 `absent` | 고침 | `os.lstat` 으로 묻는다. 「없다」 는 오류(`FileNotFoundError` · `NotADirectoryError`)일 때만 참이고, 끊긴 링크와 권한 오류는 거짓(확인하지 못함)이다. `os.path.lexists` 는 권한 없는 폴더에서 예외 없이 거짓을 내 「없다고 확인됨」 이 되므로 쓰지 않는다 | PR 2 앞부분 |
| 34-RC4 | 드문 틈 둘: origin 주인도 PR 캐시도 못 읽으면 머지된 에픽이 「준비」 가 된다 · 설계를 먼저 커밋하고 squash 하면 `intents.md` 에서 빠진다 | SD/scripts/roadmap_status.py:544 · SD/scripts/review_intents.py `_by_docs` | 닫음 | 앞의 것은 캐시를 채우면 풀리고 화면이 「PR 상태 미확인」 을 낸다. 뒤의 것은 이 레포가 merge commit 만 쓴다 | 닫음 |
| 34-RC1 | 통합 리뷰 묶음이 설계 흐름이 아닌 「끝남」 에픽을 「열림」 으로 보인다 | SD/scripts/review_intents.py:156 | 고침 | 「머지됨」 과 「끝남」 을 함께 끝난 것으로 보인다 | PR 2 앞부분 |
| 34-RC3 | 설계문서의 이름이 바뀌면 바꾼 커밋을 기준 커밋으로 잡는다 | SD/scripts/review_intents.py:34 | 고침 | 이름 바꿈을 따라가 처음 더한 커밋을 찾는다. `first_added` 만 다시 쓰고, 읽는 이력은 지금처럼 리뷰하는 브랜치의 끝이다 | PR 2 앞부분 |
| 34-RC2 | `show --tasks` 가 설정 파일 경고를 내지 않는다 | SD/scripts/control_plane.py:483 `tasks_output` | 고침 | 설정 경고를 표준 오류로 낸다. 작업 줄의 꼴은 그대로다 | PR 2 앞부분 |
| 43-RC4 | 대소문자만 다른 설정 값이면 같은 의도 폴더를 두 번 센다 | SD/scripts/control_plane.py:815 `interview_files` | 고침 | `os.path.samefile` 로 같은 폴더면 한 번만 읽는다. 사용자가 고치기로 정했다 | PR 2 앞부분 |
| 46-RC5 | 자식을 띄우고 목록에 올리기 전에 종료 신호가 오면 그 자식이 남을 수 있다 | SD/scripts/control_plane.py:563 | 닫음 | 몇 줄 사이의 짧은 틈이고 재현하지 못했다. 신호를 막는 코드가 더 무겁다 | 닫음 |
| 12-RC17 · 20-RC8 | 같은 플러그인 안의 파일 글자를 보고 기능 지원을 가른다. 늘 참이고, 못 읽을 때는 틀린 까닭을 말한다 | SD/scripts/control_plane.py:807 · 196 · 209 | 지움 | `supported` 갈래와 그 갈래만 도는 `sp_off` 케이스를 함께 지운다(케이스는 삭제 표) | PR 2 뒷부분 |
| 37-RC7 | 비교 사본을 지우지 못해도 「폴더만 지웠다」 고 말한다 | SD/scripts/merge_check.py:266 `drop_copy` | 고침 | 지운 뒤 폴더가 남았는지 보고, 남았으면 경로와 함께 알린다. `prune` 안내는 폴더를 실제로 지웠을 때만 낸다. 설명 글의 「prune」 도 사실에 맞춘다(함수는 prune 을 하지 않는다). #534 의 미룸 표가 이슈 #519 로 넘긴 것과 같다 — #534 머지 뒤 다시 확인 | PR 2 앞부분 |
| 36-RC1 | 실패 이름을 뽑지 못한 길에서 재지 않은 것을 「고쳐짐 0개」 로 낸다 | SD/scripts/merge_check.py:480 | 고침 | 그 길에서도 `fixed_unmeasured` 에 까닭을 넣는다 | PR 2 앞부분 |
| 46-RC1 | 테스트가 찍은 `ERROR: <진단 글>` 을 실패한 테스트 이름으로 센다 | SD/scripts/merge_check.py:66 | 고침 | unittest 꼴은 `이름 (모듈.클래스…)` 까지 맞을 때만 이름으로 센다. 507행의 기대값도 고친다 | PR 2 앞부분 |
| 36-RC2 | 강제로 죽은 대조가 남긴 `merge-check-*` 임시 폴더를 찾거나 치우는 길이 없다 | SD/scripts/conductor_ledger.py:1277 | 닫음 | 새 기능이다. 임시 자리라 시스템이 치우고, 임시 폴더를 장부에 적는 일은 feature/conductor-resource-use 가 하고 있다 | 닫음 |
| 45-RC2 | 설계문서에 수용 기준이 하나도 없는데 계획의 task 절이 틀렸다고 말한다. 같은 원인이 계획이 없으면 다른 판정이 된다 | SD/scripts/job_results.py:144 | 고침 | 계획을 읽기 전에 「설계문서의 수용 기준 절에 AC 항목이 없다」 로 거절한다. 두 길의 판정을 같게 한다 | PR 2 앞부분 |
| 45-RC3 | 경로가 폴더일 때 「git 읽기 실패」 라고 말한다 | SD/scripts/job_results.py:102 | 고침 | 파일이 아닌 경로는 「git 읽기 실패」 머리 없이 그대로 알린다 | PR 2 앞부분 |
| 37-RC6 | 아직 지우지도 않았는데 「주인 기록을 지우지 못했다」 고 말한다 | SD/scripts/owner_record.py:30 | 고침 | 「관리 이름을 읽지 못해 경로로 찾는다」 로 바꾸고 git 의 사유를 싣는다. feature/conductor-resource-use 가 이 파일을 크게 고쳐, 그 PR 뒤에 남았는지 먼저 본다. git 이 읽지 못한 것과 「맨 위 폴더가 아님」 을 가르는 일은 `shared/workspace/workspace.py` 의 `admin_name` 이라 E5 의 파일이다. 이슈 #519 — #534 머지 뒤 다시 확인 | PR 2 앞부분 |
| 26-RC5 | origin 에서 레포 이름을 얻는 구현 둘이 `https://www.github.com/…` 를 다르게 읽는다 | SD/scripts/gh_repo.py:131 · plugins/quality-gates/scripts/gh-repo.sh:69 | 고침 | 파이썬 쪽이 https 에서도 `*.github.com` 을 `github.com` 으로 읽게 하고, 설명 글의 「같다」 를 사실에 맞춘다. 두 구현을 합치지는 않는다 | PR 2 앞부분 |
| 44-RC1 · 46-RC3 | 정당한 U+FFFD 글자가 든 규칙 파일을 커밋에서 읽을 때만 「UTF-8 아님」 이라고 한다 | SD/scripts/team_rules.py:264 | 고침 | 커밋에서도 바이트로 받아 작업 폴더와 같은 함수로 판정한다 | PR 2 앞부분 |
| 15-RC15 · 26-RC8 | 실행 비트가 붙은 설정 파일을 「링크가 아닌 일반 파일로 커밋하라」 며 거절한다. 같은 꼴의 로드맵은 목록에는 뜨고 설정 읽기에서 멈춘다 | shared/settings/repo_defaults.py:532 `_read_blob` | 고침 | 로드맵을 읽는 쪽처럼 100755 도 받는다. #495 가 이 파일을 고친다 | PR 2 앞부분 |
| 31-RC10 | git 에 개체가 없는 것도 「짧게 읽음」 이라고 한다 | shared/settings/roadmap_model.py:206 | 고침 | 「개체가 없다」 를 따로 말한다 | PR 2 앞부분 |
| 31-RC5 | 승인 줄에서 「승인됐다」 를 승인으로 읽지 않는다. 날짜 식은 전각 숫자도 받는다 | shared/settings/roadmap_model.py `APPROVAL_YES` · 298 | 고침 | 「승인됐」 을 더하고 날짜 식을 ASCII 숫자로 좁힌다. 「승인됐는지」 · 「승인됐으면」 같은 질문과 조건은 세지 않는다(사용자 2026-12-25, 설계의 「승인으로 읽는 글」) | PR 2 앞부분 |
| 31-RC67 | 코드 블록 안팎을 백틱 셋마다 뒤집어 읽는다. 네 백틱 블록 뒤의 승인 줄 · 지휘 기록 · task 가 안 읽힌다(#468) | shared/settings/roadmap_model.py:239 · 714 · 766 · SD/scripts/conductor_ledger.py:332 · SD/scripts/merge_prep.py:98 · 378 · 402 · 538 · SD/scripts/workflow_superpowers.py:35 · 46 · SD/scripts/check_bundle_coverage.py:225 | 고침 | 이미 있는 `section6.fence_spans_in` 을 쓴다(`team_files.py` 가 쓰는 꼴). 새 판독기는 만들지 않는다. `seed_body.py:141` 과 `check_invocation_surface.py:247` 은 목적이 달라 둔다(설계의 표) | PR 2 앞부분 |
| 12-RC21 | 같은 판별이 Lookout 수집기에도 있다(#468 의 목록 밖) | SD/scripts/lookout_epics.py:170 `interface_items` | 고침 | 31-RC67 과 같은 함수를 쓴다. #495 가 머지된 뒤에 고친다 | PR 2 앞부분 |
| 새-1 | 설계문서의 마지막 절이 `## 미룸` 이면 리뷰 엔진이 붙인 참고 표까지 미룸 표로 읽는다. 칸 수가 다르면 상태 계산이 「검사 불가」 가 된다 | SD/scripts/check_bundle_coverage.py `deferred_rows` | 고침 | 첫 `### ` 앞까지만 읽는다. E5 가 읽는 쪽을 고치라고 넘겼다. #534 가 이 파일을 고친다 | PR 2 앞부분 |
| 54-RC1 | 미룸 표의 받는 곳은 같은 로드맵의 에픽 번호나 이슈 번호만 인정된다 | shared/settings/roadmap_model.py:754 `receiver_ok` | 닫음 | #507 뒤로 옛 형식의 미룸 표는 답 줄이 있는 「버림」 과 「새 에픽」 도 받는다. 다른 로드맵으로 넘긴 일은 이슈 번호로 적으라고 `SD/references/deferrals.md` 에 적혀 있다. 로드맵 이름을 받게 하는 것은 새 기능이다. 2026-12-25 에 지금 코드로 다시 봤다 | 닫음 — #507 |
| 26-RC29 | 기계 상태의 PR 절에만 시각에 시간대가 없다 | SD/scripts/conductor_ledger.py:105 `now` | 닫음 | 읽는 쪽과 맞아 깨지는 곳이 없다. 기계 상태 파일은 기계 안에만 있고 상태 브랜치에는 현황판만 올라간다 | 닫음 |
| 31-RC4 | squash 로 머지한 브랜치를 열린 에픽으로 본다 | SD/scripts/conductor_ledger.py:2327 | 닫음 | 이 레포는 merge commit 만 쓴다. E8 이 #265 의 4번을 「하지 않음」 으로 적었다 | 닫음 |
| 31-RC66 | 실제 지휘에서 `cleanup` 이 도는 것을 본 기록이 없다 | SD/scripts/conductor_ledger.py | 닫음 | 고칠 결함이 아니라 관찰이다. #457 에 그대로 남긴다 | 닫음 |
| 01-RC19 | 결정 블록이 아닌 블록에 「결정」 줄이 있으면 로드맵 전체가 「알 수 없음」 이 된다 | shared/settings/roadmap_model.py:500 | 닫음 | 형식 오류를 형식 오류로 내는 것이다. 틀린 말을 하지 않는다 | 닫음 |

## 다. 지휘 문서와 skill 글

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| E7-E1A | 머지 전 확인 지시서가 판 번호를 상태 도구의 줄을 보고 정하라고 한다. 이제 판은 머지 명령이 적는다(E1 이 넘김) | SD/references/conducting-step-5.md:4 끝 문장 · 15 · SD/references/conducting-manual.md:26 | 고침 | 이미 고쳐짐(PR #525): `conductor-state-branch.md` 19 · 48행은 「레포가 판을 머지 때 고르면 이 줄로 판을 정하지 않는다」 를 얻었다. 남은 세 자리를 같은 말로 맞춘다 — 레포가 판을 머지 때 고르면 그 레포의 절차를 따르고, 아니면 지금처럼 정한다. 이 레포만의 도구 이름은 적지 않는다 | PR 2 뒷부분 |
| E7-E1B | team 형식의 보내는 글 설명이 「판 번호」 를 결정 기록의 예로 든다(E1 이 넘김) | SD/references/conductor-dispatch.md:193 | 고침 | 이미 고쳐짐(PR #525): 43행(「늘 싣는 것」 10번)은 레포가 판을 머지 때 고르면 목표 판을 적어 주지 않는다고 한다. 193행의 예만 다른 것으로 바꾼다 | PR 2 뒷부분 |
| 11-RC1 · 11-RC2 | 새 형식의 검수 묶음을 보낼 조건이 실제 걸음과 맞지 않고, 통합 리뷰어를 띄우는 쪽이 둘로 적혀 있다 | SD/references/conducting-team.md:32 · 33 | 넘김 | 두 문장 모두 승인된 설계의 글자이고 설계 안에서 서로 어긋난다(`2026-11-24-leader-step-guides-restart-design.md` 141 대 232 · 244 · 250). 지휘 맥락 경제 E5 의 범위에 「새 형식 지시서의 검수 묶음 줄」 이 있다 | 넘김 — 지휘 맥락 경제 E5 |
| 11-RC3 · 11-RC5 | 새 형식에서 PR 을 언제 여는지 적은 곳이 없고, 스위트 대조가 두 걸음에 적혀 있다 | SD/references/conducting-team.md:3 · 29 · 33 | 고침 | 「qg → 관문 → 머지 준비 담당자 → 검수 결과 파일 → PR 열기」 차례 한 줄을 적는다. 넘기는 11-RC1 · 11-RC2 와 같은 자리라, E5 가 먼저 고치면 그 글에 맞춘다 | PR 2 뒷부분 |
| 11-RC4 · 11-RC6 · 41-RC10 | 새 형식에서 하지 않는 일과 여전히 지킬 일이 빠져 있다: 아무것도 쓰지 않는 명령 · 담당자를 보내지 않는 걸음 · 막힌 에픽 규칙 | SD/references/conducting-step-4.md:6 · SD/references/conducting-team.md:5 | 고침 | 세 구절을 더한다: 그 명령은 team 이면 건너뛴다 · 「누가」 칸이 worker 일 때만 보낸다 · 막힌 에픽은 늘 건너뛴다 | PR 2 뒷부분 |
| 11-RC7 | 걸음 6 의 새 형식 갈래가 넘김 확인을 과제의 결정 기록이 아닌 자리에 적게 한다 | SD/references/conducting-step-6.md:3 · 12 | 넘김 | #507 이 갈래를 만들었고, 이슈 #499 가 새 형식의 넘김 확인을 다룬다. 지휘 맥락 경제 E5 의 범위에 #499 가 있다(그 로드맵 100행) | 넘김 — 지휘 맥락 경제 E5(#499) |
| 12-RC2 · 11-RC11 · 27-RC17 · 52-RC3 | 넘김 확인 줄의 키를 만드는 명령이 없었고, 이미 머지된 에픽의 확인을 계산이 읽지 못하는 자리에 적게 했다 | SD/references/conducting-step-6.md:8 · 11 · 12 | 고침 | 이미 고쳐짐(PR #507): 옛 형식은 `ledger handoff-confirm` 이 키를 만들어 받는 에픽의 설계문서에 적고, 계산이 거기서 읽는다. 이미 머지된 에픽은 로드맵 수정 PR 에서 같은 절에 적는다. 남은 것은 12행의 새 형식 문장이다. 파이썬 함수를 가리키므로 「새 형식의 확인 줄은 아직 명령이 없다」 고 사실대로 적는다. 명령은 #499 의 몫이다. 2026-12-25 에 지금 글과 명령으로 다시 봤다 | PR 2 뒷부분 |
| 11-RC8 | 재분해 절차가 옛 형식의 열한 칸 표만 안다 | SD/references/redecompose.md:46 · 85 | 고침 | 칸 수를 빼고 「`extract` 가 낸 표 그대로」 로 쓴다. 새 형식의 칸과 종료 코드 4 는 지휘 맥락 경제 E5 의 범위라 건드리지 않는다 | PR 2 뒷부분 |
| 42-RC7 | 재분해를 그만둘 때 먼저 만든 브랜치와 작업 폴더를 어떻게 할지, 검사할 묶음이 어느 사본인지 적지 않았다 | SD/references/redecompose.md:24 · 116 · 117 | 고침 | 그만두면 24행에서 만든 빈 브랜치와 작업 폴더를 치운다는 구절, 묶음은 그 작업 폴더의 것이라는 구절을 더한다 | PR 2 뒷부분 |
| E7-P23 | 원칙 번호 P23 이 지시 글에, Law 2 가 agent 소개에 남았다(원칙 번호 걷기) | SD/references/redecompose.md:3 · SD/agents/integration-reviewer.md:8 | 고침 | 「사용자 동의가 있어야 확정 항목을 뒤집는다」 · 「읽기만 한다」 로 풀어 쓴다. 읽기 전용이라는 뜻과 도구 목록은 그대로 둔다. `test_epic_conductor_skill.sh:110` 의 주석과 `test_conductor_state_branch_docs.py:114` 의 주석도 함께 고친다 | PR 2 뒷부분 |
| 11-RC10 | 걸음 2 의 명령은 「지금 묻는 질문」 에 쓰는데 글 다섯 자리는 「기다리는 질문」 이라고 부른다 | SD/references/conducting-step-2.md:3 · 9 · SD/references/conducting-step-1.md:5 · SD/skills/epic-conductor/references/qg-review.md:88 · SD/references/roadmap-ontology.md:39 | 고침 | 글만 「지금 묻는 질문」 으로 맞춘다. 옛 절을 읽는 코드와 그 테스트는 승인된 AC 라 둔다 | PR 2 뒷부분 |
| 11-RC12 | 온톨로지가 「쌓인 기록만은 다시 만들 수 없다」 고 한다. 에픽 PR 절도 그렇다 | SD/references/roadmap-ontology.md:39 | 고침 | 「쌓인 기록과 에픽 PR」 로 고치고 속성에 에픽 PR 을 더한다 | PR 2 뒷부분 |
| 11-RC16 | 감사를 돌릴 세 때가 걸음 2 에만 있고, 그 때를 맡는 걸음 1 · 3 · 5 에는 없다 | SD/references/conducting-step-2.md:5 | 고침 | 세 걸음에 「감사는 걸음 2 의 판단 칸대로」 를 한 구절씩 더한다 | PR 2 뒷부분 |
| 11-RC17 | 「모델이 읽는 파일의 글 고침도 동작을 바꾸는 고침이다」 가 담당자 글에 없다 | SD/skills/epic-conductor/references/merge-prep.md:45 | 고침 | 그 구절을 더한다. #526 이 이 파일을 고친다 | PR 2 뒷부분 |
| 11-RC18 | 리더가 서는 자리가 걸음 3 과 손 절차에서 다른데, 일부러 다른지 적지 않았다 | SD/references/conducting-step-3.md:14 · SD/references/conducting-manual.md:12 | 고침 | 손 절차에 「리더 skill 과 서는 자리가 다르다」 를 한 구절로 밝힌다 | PR 2 뒷부분 |
| 11-RC21 | 종료 코드의 뜻 하나를 보려고 손 절차 전체를 읽게 한다 | SD/references/conducting-step-1.md:4 | 고침 | 3 · 4 의 뜻을 걸음 1 에 적는다 | PR 2 뒷부분 |
| 11-RC22 | 걸음마다 다섯 칸이라고 하지만 지시서는 일곱 칸이다 | SD/references/conducting.md:5 | 고침 | 칸 수를 뺀다 | PR 2 뒷부분 |
| 11-RC27 | 걸음 1 이 명령이 이미 하는 일을 다시 시키고, 담당자 확인 규칙이 걸음 3 과 겹친다 | SD/references/conducting-step-1.md:5 | 고침 | 판 차이를 알리던 부분은 #506 이 없앴다. 명령이 낸 것을 보이라고만 적고, 확인 규칙은 걸음 3 을 가리킨다 | PR 2 뒷부분 |
| 37-RC2 · 54-RC15 | 다른 서버의 담당자가 목록에 뜨지 않으면 살아 있는 담당자의 줄을 지우게 된다 | SD/references/conducting-step-1.md:8 | 고침 | 작업 폴더 칸이 `<서버>:` 로 시작하는 줄은 지우지 않고 그 서버에서 확인한다고 적는다. 정말 뜨지 않는지는 재지 않았다 | PR 2 뒷부분 |
| 37-RC10 | 막힘 줄이 걸음 6 에서만 지워져, 의존이 풀려도 에픽을 계속 건너뛸 수 있다 | SD/references/conducting-step-3.md:5 · 13 | 고침 | 의존이 모두 머지됐는데 막힘 줄이 남았으면 알린다 · 「준비된 다음 에픽」 에서 막힌 에픽을 뺀다. 두 구절이다 | PR 2 뒷부분 |
| 30-RC4 | 격리된 agent 가 다른 작업 폴더로 갈 수 있는지를 두 자리가 다르게 적는다 | SD/references/conducting-step-3.md:8 · 14 | 고침 | 서로 다른 때에 잰 값이다. 고치기 전에 지금 판에서 한 번 재고 날짜와 함께 하나로 적는다 | PR 2 뒷부분 |
| 31-RC63 | 걸음 3 과 4 가 같은 정리를 다른 명령으로 말하고, 걸음 6 에 「지우는 작업 폴더 안에 서 있지 않는다」 가 없다(#457) | SD/references/conducting-step-3.md:14 · SD/references/conducting-step-6.md:4 | 고침 | 두 걸음이 걸음 4 의 줄을 가리킨다 | PR 2 뒷부분 |
| 30-RC5 | 바탕 브랜치를 지우면 위 PR 이 닫힌다고 조건 없이 적었다 | SD/references/conducting-step-5.md:11 · SD/references/conducting-manual.md:23 | 고침 | 지우기 전에 바탕을 바꾸라는 지시는 두고, 까닭만 「이 레포에서 닫힌 적이 있다」 로 낮춘다 | PR 2 뒷부분 |
| 36-RC9 | 남의 고침이 없으면 확인할 끝이 나오지 않는데 늘 있는 것처럼 적었다 | SD/references/conducting-step-5.md:12 | 고침 | 「그 출력에 확인할 끝이 있으면」 을 넣는다 | PR 2 뒷부분 |
| 31-RC69 | 하나 머지할 때마다 남은 것을 다시 대조한다(#479) | SD/references/conducting-step-5.md:13 | 닫음 | 정한 동작이다. 줄이는 일은 이슈 #479 와 feature/leader-merge-coordination 의 몫이다 | 닫음 |
| 36-RC13 · 54-RC17 · 26-RC31 | 손 절차가 걸음 지시서와 같은 규칙을 거의 같은 문장으로 두 벌 갖는다 | SD/references/conducting-manual.md:7 · 18 · 23 | 고침 | 손 절차를 남기고 다른 점만 적게 줄인다. 나머지는 걸음 지시서를 가리킨다. 사용자가 2026-12-25 에 골랐다 | PR 2 뒷부분 |
| 36-RC3 | 손 절차가 두 사본을 다 도는 것처럼 읽힌다 | SD/references/conducting-manual.md:20 | 고침 | 36-RC13 을 줄일 때 걸음 5 를 가리켜 없앤다 | PR 2 뒷부분 |
| 42-RC6 | 인계 절을 찾는 명령만 레포를 대지 않는다 | SD/references/conducting-manual.md:21 | 고침 | 15행처럼 `-R` 을 붙인다. 이미 있는 `ledger pr-handoffs` 가 같은 일을 하는지 보고, 하면 그 명령을 가리킨다 | PR 2 뒷부분 |
| 31-RC88 | 지휘 세션끼리의 알림 지침 세 칸이 애매하다(#492) | SD/references/conducting.md:21 · 24 · 25 | 고침 | 「끝났다」 뒤의 다음 걸음 · 주소를 몰라 보내지 못한 갈래 · 묻는 조건을 18행과 같게. 뜻은 승인된 설계 97 · 100 · 101행과 같게 둔다 | PR 2 뒷부분 |
| 41-RC1 | 리더 모델 이름에 따옴표를 치라는 말이 없다. `Opus 5.6` 을 그대로 붙이면 명령이 실패하고 모델 등급이 빠진다 | SD/references/conductor-dispatch.md:164 · 181 · 208 · SD/references/epic-handoff.md:7 · 24 · SD/references/brief-handoff.md:20 · SD/skills/spec-review/SKILL.md:772 | 고침 | 일곱 자리의 값에 따옴표를 친다. 마지막 자리는 조사에 없던 것이다. `brief-handoff.md` 와 spec-review 는 E6 의 예약이라 그 리더에게 알리고 함께 고친다 | PR 2 뒷부분 |
| 41-RC2 | 하위 agent 에게도 「사용자에게 묻는다」 고 시킨다. 같은 파일의 규칙은 「멈춰 돌려보낸다」 다 | SD/references/conductor-dispatch.md:164 · 181 · 208 | 고침 | 세 틀의 끝 문장을 「멈추고 리더에게 돌려보낸다」 로 바꾼다 | PR 2 뒷부분 |
| 30-RC12 · 41-RC3 | 하위 agent 의 모델이 리더 모델이라고 단정하고, 「늘 싣는 것」 목록에 리더 모델 줄이 없다 | SD/references/conductor-dispatch.md:23 · 32 | 고침 | 「agent 정의의 모델, 없으면 하위 agent 기본 모델 설정이나 리더의 모델」 로 고치고, 목록에 리더 모델 줄을 더한다 | PR 2 뒷부분 |
| 31-RC11 | 병렬이 많아도 담당자마다 전체 테스트를 돌리게 한다(#265 의 18번) | SD/references/conductor-dispatch.md:38 · 42 · 163 · 176 · 179 · 206 | 고침 | 사용자가 정했다: 담당자는 고친 파일에 닿는 테스트만 돌리고 전체는 머지 전 대조에서 한 번 돈다. 「skill 안의 테스트 실행도 그대로 둔다」 는 문장과 어긋나지 않게 함께 고친다 | PR 2 뒷부분 |
| 11-RC14 | 리더 skill 의 소개와 보내는 글의 표에 머지 준비 담당자가 없다 | SD/skills/epic-conductor/SKILL.md:6 · SD/references/conductor-dispatch.md:3 | 고침 | 소개를 「계획 · 구현 · 머지 준비는 담당자 세션」 으로 고치고 표에 한 행을 더한다 | PR 2 뒷부분 |
| 11-RC13 | 사용자에게 보이는 agent 수에 머지 준비 담당자가 빠졌다 | SD/skills/epic-conductor/SKILL.md:108 · SD/scripts/conductor_sync.py:72 | 고침 | 8 을 9 로 올리고 SKILL · 주석 · `test_epic_conductor_skill.sh:219` 의 기대값을 함께 고친다 | PR 2 뒷부분 |
| 31-RC19 | 남은 로드맵이 「검사 불가」 하나일 때 어떻게 할지 적지 않았다(#266 의 12번) | SD/skills/epic-conductor/SKILL.md:65 | 닫음 | 사유를 함께 보이라고 이미 적혀 있어 모델이 판단할 수 있다 | 닫음 |
| 31-RC12 | #265 의 여섯 항목이 이미 고쳐졌다는 기록 | 이슈 #265 | 닫음 | E8 이 2026-12-24 에 이슈에 적었다(#448 · #395 · #433 · #367 · `4ff932bcf` · `e9bc4060b`) | 닫음 |
| 31-RC13 | #265 의 10 · 11 · 16 · 20 | SD/references/conducting.md:50 · SD/skills/intent-sync/SKILL.md:160 · SD/skills/context-build/references/worktree-entry.md:85 · SD/tests/ | 닫음 | 10: 다른 작업 폴더에서 도는 하위 agent 가 메인 체크아웃의 `.claude` 파일을 읽을 수 있음을 확인했다. 11: 「보고 있으면 보내지 않는다」 는 문장은 없어졌고, 도구가 없을 때 할 일이 적혀 있다. 16: 테스트의 작은 보강이고 틀린 동작이 나온 적이 없다. 20: 자리 둘을 찾았다. 이름으로 새 작업 폴더를 만드는 걸음이고, 실패하면 멈추라고 이미 적혀 있다. 까닭을 이슈에 적고 닫는다 | 닫음 |
| 11-RC19 | 지시서가 나뉜 뒤에도 `conducting.md` 걸음 N 을 가리킨다. 281행의 「같은 길」 은 이제 같지 않다 | SD/skills/epic-conductor/references/qg-review.md:95 · 281 · SD/references/conductor-dispatch.md:143 | 고침 | 파일 이름을 `conducting-step-<n>.md` 로 고치고 「같은 길」 절을 뺀다. feature/conductor-resource-use 가 `qg-review.md` 를 고친다 | PR 2 뒷부분 |
| 11-RC20 | 번호는 같아도 내용이 다른 걸음을 「번호가 같다」 고 한다 | SD/skills/epic-conductor/references/qg-review.md:7 | 고침 | 이 파일이 실제로 부르는 걸음의 대응만 적는다 | PR 2 뒷부분 |
| 31-RC33 | #267 의 14 · 16 은 전제가 사라졌다 | SD/skills/epic-conductor/references/qg-review.md:66 | 닫음 | E8 이 2026-12-24 에 이슈 #267 에 둘 다 「하지 않음」 으로 적었다 | 닫음 |
| 31-RC44 | 경로에 작은따옴표가 든 경우를 말하지 않는다(#377) | SD/skills/epic-conductor/references/qg-review.md:17 | 닫음 | E8 이 이슈에 「드물다」 는 까닭으로 하지 않는다고 적었다 | 닫음 |
| 31-RC45 | #377 의 R9 미룸 다섯 | docs/superpowers/specs/2026-11-24-conductor-qg-review-edges-design.md `## 미룸` · SD/scripts/qg_review_state.py:298 · 996 | 닫음 | 다섯을 모두 찾았다. 둘은 끝난 설계문서의 글과 질문 글을 맞추는 일이다. 하나는 설명 글이 겹칠 수 있는 것인데, 폴더 이름에 `-2` 가 붙어 자료는 갈린다. 나머지 둘(「리뷰 없이 감」 뒤에 제안을 고르는 길 · 닫힌 뒤 올라온 커밋이 관문을 여는 것)은 새 동작이라 이 에픽에서 정하지 않는다. #377 에 그렇게 적는다 | 닫음 |
| 31-RC46 | 잠금 주인이 품질 게이트일 때를 가르지 않는다. `scope-empty` 이름이 맞는지 묻는다(#377) | SD/skills/epic-conductor/references/qg-review.md:80 · 273 | 닫음 | 누가 쥐었든 풀릴 때까지 기다리는 것은 같다. `scope-empty` 는 `verdict.py:31` 에 실제로 있다 | 닫음 |
| 37-RC1 · 54-RC16 | 다른 서버 길에 미룬 빈칸이 남았다: 둘째 물음 파일을 찾는 명령 · 거둔 뒤 남는 파일과 브랜치 | SD/references/conductor-remote.md:3 · 30 | 고침 | 두 문장을 더한다: 물음 파일은 폴더에서 모두 찾는다 · 거둔 뒤 남는 것의 목록. 재 보지 않은 것은 재 보지 않았다고 적는다. 받는 곳은 E8 이 이 에픽으로 바꿨다 | PR 2 뒷부분 |
| 37-RC3 | 그 서버에 같은 이름의 낡은 브랜치가 있으면 확인한 끝이 아닌 커밋에서 시작한다 | SD/references/conductor-remote.md:30 | 고침 | 작업 폴더를 만든 뒤 HEAD 가 확인한 커밋인지 한 번 보고, 다르면 멈춰 알린다 | PR 2 뒷부분 |
| 37-RC8 | 서버에 접속하지 못한 것도 「레포가 없다」 로 읽고 받아 올지 묻는다 | SD/references/conductor-remote.md:24 | 고침 | 접속이 실패했으면 사유를 알리고 멈춘다. 폴더나 레포가 없는 때는 사용자가 정한 대로 묻는다. 그때 나오는 글은 재지 못했다. #534 의 미룸 표가 이슈 #519 로 넘긴 것과 같다 — #534 머지 뒤 다시 확인 | PR 2 뒷부분 |
| 01-RC7 | 상태 브랜치를 일반 브랜치 정리로 지우면 확인을 건너뛴다 | SD/references/conductor-state-branch.md:151 | 닫음 | 결함이 아니라 정리할 때의 주의다. 지우는 길은 이미 적혀 있다 | 닫음 |
| 34-RC14 | 새 형식의 넘김 줄이 AC 보고를 결과 대조가 읽지 않는 파일에 적게 한다 | SD/references/epic-handoff.md:24 | 닫음 | #526 이 고침. 머지된 뒤 그 줄을 한 번 확인하고 행을 닫는다 | 닫음 — #526 |
| 30-RC1 | 로컬 `/code-review` 가 REVIEW.md 를 읽지 않는다고 단정한다 | SD/references/team-files.md:554 | 고침 | 공식 문서(2026-12-24 확인)는 「v2.1.333 부터 레포 맨 위의 REVIEW.md 도 따른다」 고 한다. 그 말과 날짜로 바꾼다 | PR 2 뒷부분 |
| 11-RC23 · 25-RC14 · 34-RC13 | 형식 정본이 지난 로드맵의 에픽 번호 R1 로 지금 코드를 가리키고, 절 번호 11 – 14 가 빈다 | SD/references/team-files.md:810 | 고침 | 「단계 계산(`team_status.py`)」 으로 바꾼다. 절 번호는 가리키는 곳이 많아 둔다 | PR 2 뒷부분 |
| 42-RC8 | 문서의 사유 목록에 「머리를 읽지 못했다」 가 빠졌다 | SD/references/team-files.md:717 · 723 | 고침 | 사유를 더하고 implement 자리도 잰다고 코드에 맞춘다 | PR 2 뒷부분 |
| 08-RC16 | 통합 리뷰어를 리더가 부른다고 적었다. 지금은 머지 준비 담당자가 부른다 | SD/agents/integration-reviewer.md:10 | 고침 | 예시의 부르는 쪽을 바꾼다 | PR 2 뒷부분 |
| 11-RC15 · 31-RC7 · 34-RC7 | 옮긴 질문을 대조하는 걸음이 지시서에 없다 | SD/skills/epic-conductor/SKILL.md:128 | 닫음 | #506 이 대조 agent 와 그 글을 없앴다. `옮김 대조` · `relay-checker` 는 지난 판 기록(`CHANGELOG.md`)에만 남아 있다 | 닫음 — #506 |
| 31-RC2 · 34-RC8 | 질문 원문과 옮긴 기록이 같은 이름 틀(`relay-<번호>.md`)을 써서 섞인다 | SD/references/conducting-step-2.md:3 · 5 · SD/references/conducting-step-4.md:3 · SD/references/conductor-dispatch.md:61 · 63 | 고침 | 이름을 한꺼번에 읽던 대조는 #506 이 없앴다. 번호가 겹칠 수는 있어, 원문 쪽 이름을 `ask-<순번>.md` 로 바꾼다. E8 은 #265 의 2번을 「대상이 사라짐」 으로 적었으니 이 고침은 이슈와 상관없는 글 정리다 | PR 2 뒷부분 |

## 라. 안 쓰는 코드 · 낡은 머리말 · 겹친 코드

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 12-RC5 | 명령 목록에 구현 계획의 자리표가 남고, 있는 명령 열다섯이 빠졌다 | SD/scripts/conductor_ledger.py:19 | 고침 | 목록과 자리표를 지우고 `--help` 를 가리킨다 | PR 2 뒷부분 |
| 12-RC4 | 머리말이 새 형식의 인자를 빠뜨렸다 | SD/scripts/merge_prep.py:9 | 고침 | 사용법 두 줄에 `--job J --plan n` 을 더한다. feature/leader-merge-coordination 이 이 파일을 고친다 | PR 2 뒷부분 |
| 12-RC7 | 머리말 두 문장이 새 형식이 생기기 전 사실이다 | SD/scripts/roadmap_status.py:17 | 고침 | 두 문장을 형식별로 갈라 적는다 | PR 2 뒷부분 |
| 12-RC8 | 머리말이 실제로 부르지 않는 함수를 댄다 | SD/scripts/roadmap_status.py:796 · 626 | 고침 | 설명만 `_judge_pr` 로 고친다. `merged_by_pr` 는 `test_merged_by_pr.py` 가 서른 번쯤 부르는 얇은 껍데기라 둔다 | PR 2 뒷부분 |
| 12-RC11 | 모듈 설명의 이름 둘이 틀렸다 | SD/scripts/team_write.py:5 · SD/scripts/job_results.py:6 | 고침 | 두 이름을 고친다. #526 이 두 파일을 고친다 | PR 2 뒷부분 |
| 13-RC20 | 부르는 곳이 없는 함수가 있다. `table_ids` 와 `--json` 은 테스트만 쓴다 | SD/scripts/check_bundle_coverage.py:476 `origin_rows` | 지움 | `origin_rows` 만 지운다. `--json` 은 드러난 옵션이라 둔다 | PR 2 뒷부분 |
| 12-RC12 | 부르는 곳이 없는 이름 둘과 닿지 않는 갈래 하나 | SD/scripts/merge_check.py:114 `stamp` · SD/scripts/qg_review_file.py:57 `HANDLINGS` · SD/scripts/qg_review_state.py `c_unbuilt` | 지움 | 셋을 지운다. `c_unbuilt` 는 `qg_review_state.py` 1681행의 기본값이라 그 줄도 함께 고친다. `merge_check.py` 는 #526 뒤에 한다 | PR 2 뒷부분 |
| 12-RC13 · 36-RC11 | 테스트만 부르는 함수와 상수 아홉: `failed_streak` · `version_gap` · `slug_from_url` · `listing` · `own_commits` · `check_files` · `head_of` · `find` · `RECOMMENDED` | SD/scripts/job_results.py:346 · conductor_ledger.py:562 · gh_repo.py:170 · control_plane.py:713 · team_status.py:172 · team_rules.py:63 · 210 · session_record.py:309 · human_lines.py:29 | 지움 | 함수를 지우고, 테스트는 운영이 부르는 함수로 옮긴다(옮기지 못하는 케이스는 삭제 표). 열린 PR 과 진행 중인 브랜치 일곱에서도 부르는 곳이 없었다. 지우기 직전에 다시 찾는다 | PR 2 뒷부분 |
| 15-RC14 | 부르는 곳이 없는 함수와 테스트만 읽는 상수 | shared/settings/repo_defaults.py:546 `read_repo_file` · 32 – 34 · shared/settings/legacy_names.py:55 `head_keys` | 지움 | `read_repo_file` 을 지운다. `DIR_KEYS` · `TEXT_KEYS` · `COUNT_KEYS` · `head_keys` 는 다른 확인의 재료다(`test_roadmap_ontology.py` 22 · 64 – 65행, `test_model_routing_docs.py` 182행의 `TEXT_KEYS`). 그 두 테스트의 재료를 먼저 바꾼 뒤 지운다. #495 뒤에 한다 | PR 2 뒷부분 |
| 20-RC9 | 편지 기능이 없어진 뒤 테스트만 부르는 함수 | shared/settings/team_layout.py:240 `inbox` | 지움 | 함수를 지우고 테스트는 `INBOX_DIR` 로 경로를 짓는다. `INBOX_DIR` 은 `conductor_branch.py` 206행이 쓰므로 남긴다. #495 에는 같은 낱말의 다른 것(받은 일 화면)이 있어 이름만으로 찾지 않는다 | PR 2 뒷부분 |
| 19-RC6 | 한 번 쓰고 끝난 스크립트가 남았다 | SD/tests/fixtures/sweep_anchor_fixtures.py | 지움 | 파일을 지운다. 부르는 코드가 없고 기록 문서에만 이름이 있다 | PR 2 뒷부분 |
| 14-RC3 | 옮긴 이름을 옛 자리에서 다시 내보낸다 | SD/scripts/conductor_state.py:28 | 고침 | 테스트를 `roadmap_model` 로 돌리고 다시 내보내기를 지운다 | PR 2 뒷부분 |
| 14-RC13 · 14-RC14 · 14-RC15 · 12-RC27 | 2026-10 – 12 의 옛 판이 쓴 기계 상태와 현황판을 읽는 갈래가 남았다 | SD/scripts/conductor_state.py:67 · 74 · SD/scripts/conductor_status.py:39 | 지움 | 이 기계의 기계 상태 11개에 옛 두 절이 없고, 상태 브랜치 여덟의 현황판에 편지 절이 없다. 다른 레포는 확인할 수 없다. 사용자가 2026-12-25 에 「걷고, 오류에 안내 한 줄」 을 골랐다. 안내를 붙일 자리와 자료마다의 안내는 설계에 있다. 「레포 설정」 절을 걷을 때 `has_old_repo_settings` 와 알림 글 둘, 그것을 쓰는 여섯 자리도 함께 지운다(설계의 「PR 2 뒷부분」) | PR 2 뒷부분 |
| 14-RC20 | 상태 파일이 생기기 전에 연 PR 을 위한 길이 남았다 | SD/scripts/qg_review_state.py:54 · SD/skills/epic-conductor/references/qg-review.md:132 | 지움 | 옵션 `--legacy-trace` · `legacy_folders` · 글 · 테스트를 함께 지운다(사용자 2026-12-25). 상태 파일 없는 PR 은 처음부터 리뷰하고, 옛 지적과 답은 다시 보이지 않는다. 지우기 직전에 그런 열린 PR 이 있는지 본다 | PR 2 뒷부분 |
| 14-RC9 | 레포 설정의 옛 키 `interview_dir` 를 읽는다 | shared/settings/repo_defaults.py:380 | 닫음 | 옛 키를 쓰는 다른 레포에 알림을 주는 길이다. 걷으면 그 레포의 기록 폴더가 말없이 바뀔 수 있다 | 닫음 |
| 14-RC24 | 옛 재분해 이력 줄과 번호 없는 위험 줄을 읽는다 | shared/settings/roadmap_model.py:283 | 지움 | 옛 재분해 이력 한 줄을 읽는 갈래를 걷는다(사용자 2026-12-25). 이 레포의 로드맵에 그런 줄이 없고, 읽은 값을 쓰는 운영 코드도 없다. 번호 없는 위험 줄은 지금 상태 파일도 쓰는 꼴이라 남긴다 | PR 2 뒷부분 |
| 14-RC16 | 지금 쓰는 형식을 코드와 글이 「옛 형식」 이라 부른다 | SD/scripts/merge_prep.py:341 외 | 닫음 | 새 형식을 기본으로 켜는 일이 지휘 맥락 경제 E5 에 잡혀 있어, 이름을 바꾸면 곧 다시 바꾼다. 「옛 형식」 갈래를 걷을 대상으로 세지 않는다 | 닫음 |
| 12-RC14 · 11-RC24 | 어느 지시서도 부르지 않는 명령이 있다: `ledger pr-handoffs` · `roadmap_write.py migrate` · `conductor_state.py path/show` · `conductor_toc.py files/step` | SD/scripts/conductor_ledger.py:2536 외 | 닫음 | `pr-handoffs` 는 42-RC6 에서 쓸지 본다. `migrate` 는 옛 로드맵을 옮길 R5 가 쓸 수 있다. 나머지는 사람이 상태를 볼 때 쓰는 명령이고 틀린 말을 하지 않는다 | 닫음 |
| 11-RC26 | `--merge` · `--head` 는 테스트만 쓴다 | SD/scripts/merged_pr_range.py | 닫음 | 손으로 범위를 볼 때 쓰는 옵션이다. 해가 없다 | 닫음 |
| 12-RC16 | Lookout 수집기 다섯을 부르는 곳이 `main` 에 없다 | SD/scripts/lookout_collect.py 외 | 닫음 | #495 의 화면이 부른다. 지우지 않는다 | 닫음 |
| 12-RC24 · 26-RC30 | 끝난 단계 낱말 쌍이 여러 파일에 따로 적혀 있다 | SD/scripts/roadmap_status.py:79 · conductor_ledger.py:74 · conductor_branch.py:49 · control_plane.py:54 · roadmap_write.py:374 · deferral.py:133(글) · shared/settings/roadmap_model.py:743 | 고침 | `roadmap_model` 의 이름 하나를 가져다 쓴다. 시각 꼴과 작업 폴더 목록 해석은 그대로 둔다 | PR 2 뒷부분 |
| 12-RC22 | 있는 함수를 두고 같은 비교를 다시 적었다 | SD/scripts/conductor_ledger.py:2145 · 1262 · 1862 | 고침 | `gh_repo.same_repo` 와 `need_holder` 를 부른다 | PR 2 뒷부분 |
| 45-RC5 | 「모르는 형식」 글이 네 곳에 따로 있다 | SD/scripts/check_bundle_coverage.py:68 | 닫음 | 글이 지금은 같고 틀린 말이 없다 | 닫음 |
| 12-RC18 · 12-RC19 · 12-RC20 · 12-RC25 · 12-RC26 · 26-RC20 · 26-RC25 · 26-RC26 · 26-RC28 | 같은 일을 하는 코드가 여러 벌이다: 로드맵 열기 · 상태 계산 부르기 · 목록 얻기 · 커밋 번호 꼴 · 과제 찾기 · 머리말 읽기 · 원자 쓰기 · git 부르기 · 세션 표지 | SD/scripts/ 의 15개쯤 · shared/settings/roadmap_model.py:61 | 닫음 | 시간 한도 · 예외 · 권한 처리가 자리마다 달라, 한꺼번에 합치면 동작이 바뀐다. 이 재확인에서 갈라져서 틀린 결과가 난 것은 26-RC5 · 26-RC8 · 44-RC1 셋이고 그것은 따로 고친다 | 닫음 |
| 12-RC23 | 작업 폴더 목록을 읽는 코드가 다섯 자리이고, 경로에 줄바꿈이나 줄 구분 글자가 들면 줄로 나누는 세 자리가 잘린 경로를 낸다 | SD/scripts/conductor_ledger.py:173 · 277 · conductor_sync.py:144 · lookout_collect.py:106 · lookout_doc.py:58 | 닫음 | 재현은 되지만 그런 글자가 든 작업 폴더를 이 스크립트들이 만들지 않는다. `conductor_ledger.py` 쪽은 feature/conductor-resource-use 가 `shared/workspace/reclaim.py` 로 옮겼다 | 닫음 |

## 마. 테스트

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 22-RC3 | 변이 사본이 시작하자마자 죽어 그 단언이 늘 통과했다 | SD/tests/test_roadmap_status.sh:1114 | 닫음 | `fd09c0e36`(2026-12-23)이 사본 목록에 빠진 파일을 더하고 사본이 정상으로 돈다는 짝도 더했다 | 닫음 |
| 31-RC65 | #457 의 테스트 다섯: 같은 도우미가 두 번 정의됨 · 경로 횟수를 셈 · 태그와 원격 브랜치 · `free_bytes` · 에픽 정리가 작업 폴더를 두는지 | SD/tests/test_conductor_ledger.py:634 · 675 · 805 · 3732 | 고침 | 둘째 정의를 지우고, 횟수를 상태 확인으로 바꾸고, 빠진 세 경우를 있는 테스트 안에 더한다. feature/conductor-resource-use 가 이 파일을 고친다 | PR 2 앞부분 |
| 20-RC21 | 같은 준비와 단언이 한 파일 안이나 두 파일에 겹친다 | SD/tests/test_conductor_branch.py:272 외 | 고침 | 뒤쪽 것을 합친다. `_listed` 는 31-RC65 에서 한다 | PR 2 뒷부분 |
| 31-RC20 | 표지를 푼 뒤의 상태를 보지 않는다(#266 의 19번) | SD/tests/test_conductor_ledger.py:285 | 고침 | 푼 뒤의 표지 상태를 한 줄로 확인한다 | PR 2 뒷부분 |
| 31-RC1 | 살아 있는 agent 행의 칸 순서를 재지 않는다(#265 의 1번) | SD/tests/test_conducting_loop.sh:240 | 닫음 | 칸 수는 `conductor_ledger.py add` 가 본다. 옮김 거르기는 #506 이 없앴다 | 닫음 |
| 46-RC14 | 관문 문장을 글자로만 확인해 뒤에 푸는 문장이 붙어도 통과한다 | SD/tests/test_conducting_loop.sh:373 | 닫음 | 글자 확인이 원래 못 잡는 것이다. 문장을 통째로 고정하면 글을 고칠 때마다 깨진다 | 닫음 |
| 20-RC2 | 머리 주석과 라벨이 파일을 나누기 전의 이름을 댄다 | SD/tests/test_conducting_loop.sh:2 · SD/tests/test_conducting_reference.sh:2 · 28 | 고침 | 지금 파일 이름으로 바꾼다 | PR 2 뒷부분 |
| 20-RC19 | 걸음 5 의 차례와 `/compact` 부재를 두 파일이 거의 똑같이 잰다 | SD/tests/test_conducting_reference.sh:240 · 124 | 지움 | 차례는 loop 쪽, 부재는 reference 쪽 하나로 남긴다(삭제 표). 차례의 첫 조각(`ledger pr-refresh … --epic <에픽>` 명령)은 reference 쪽에만 있어, loop 쪽 목록으로 옮긴 뒤 지운다 | PR 2 뒷부분 |
| 28-RC14 · 20-RC23 | 지금 쓰는 지시서가 끝난 설계문서의 글과 글자까지 같아야 통과한다 | SD/tests/test_conductor_dispatch_reference.sh:151 – 155 | 고침 | 설계문서와의 대조를 끊고, 꼬리가 지킬 행동 문장만 글자로 확인한다(줄이기 표) | PR 2 뒷부분 |
| 54-RC13 · 22-RC19 | 옛 커밋의 글과 바이트로 견주면서 고칠 때마다 치환을 덧댄다. 얕은 클론에서는 건너뛴다 | SD/tests/test_walk_docs.py:25 · 99 | 고침 | 커밋 대조를 걷고 옛 틀에 꼭 있어야 할 줄만 확인한다(줄이기 표). #526 이 이 파일을 고친다 | PR 2 뒷부분 |
| 28-RC15 · 22-RC15 · 22-RC20 | 끝난 로드맵의 실제 파일을 입력으로 읽어, 그 기록을 옮기면 깨진다. 라벨의 「묶음 10개」 도 틀렸다(15개) | SD/tests/test_roadmap_status.sh:1146 – 1260 외 | 고침 | 읽는 파일만 작은 견본으로 `tests/fixtures/` 에 복사하고 라벨의 수를 뺀다. 조사가 든 열 파일 가운데 `test_research_claims_contract.sh` 와 `test_stage_words.sh` 는 경로 글자만 확인하고 기록을 읽지 않아 뺀다. 합성 재료로 이미 재는 것은 삭제 표에 올린다 | PR 2 뒷부분 |
| 21-RC20 · 37-RC14 | 걷은 설정 키의 부재를 레포 전체에서 재고, 끝난 로드맵의 값까지 확인한다. 양성 대조는 자기가 넣은 글을 보아 늘 참이다 | SD/tests/test_model_routing_docs.py:113 · 145 · 206 | 지움 | 해결자가 옛 키를 거절하는 시험만 남긴다(삭제 표) | PR 2 뒷부분 |
| 21-RC25 | 옛 문장 부재와 README 글자를 많이 확인하고, 줄 번호 하나를 고정한다 | SD/tests/test_qg_review_reference.sh:604 – 611 · 827 – 830(README) · 620(줄 번호) 외 | 지움 | 옛 문장 부재 · README 단언 · 줄 번호 고정만 지운다(삭제 표). `# Ruling: 옛 문장 그대로` 가 붙은 긴 단언은 사용자 답(2026-12-05)이라 그대로 둔다. feature/conductor-resource-use 가 이 파일을 고친다 | PR 2 뒷부분 |
| 21-RC24 | 1,400자 문단 전체를 등호로 고정하면서 조각도 또 확인한다 | SD/tests/test_review_handoff_order.sh:279 · 241 – 278 | 지움 | 문단 등호는 설계가 정한 자리라 두고, 겹치는 조각을 줄인다(줄이기 표). 게이트 절 전체를 훑는 확인은 남긴다. #534 가 이 파일을 고친다 | PR 2 뒷부분 |
| 46-RC16 | 불릿이 아닌 지시 줄을 세지 못한다. 배포 글이 부르지 않는 하위 명령이 있다(#291) | SD/tests/test_review_handoff_order.sh:77 | 고침 | 절 전체의 빈 줄 아닌 줄을 센다. `check_brief.py` 의 하위 명령은 E6 의 파일이라 그쪽에 넘긴다 | PR 2 뒷부분 |
| 20-RC10 | 없어진 편지 기능의 낱말이 없다는 단언이 여러 파일에 남았다 | SD/tests/test_conductor_state_branch_docs.py:100 외 | 지움 | 부재 단언을 지운다(삭제 표). 옛 현황판의 편지 절을 읽고 버리는지 보는 테스트는 그 갈래와 함께 지운다 | PR 2 뒷부분 |
| 20-RC11 · 20-RC14 | 없앤 개념과 옛 문장이 없다는 단언이 쌓였다 | SD/tests/test_epic_conductor_skill.sh:52 · 217 · 226 · 230 · SD/tests/test_end_gates.sh:39 – 40 외 | 지움 | 되돌아올 길이 없는 것만 지운다(삭제 표). 끄는 스위치 · 비밀 · 리뷰어 규칙의 단언은 뺀다. 파일별 목록은 #534 가 머지된 뒤의 글로 뽑는다 | PR 2 뒷부분 |
| 22-RC31 | README 문장을 글자로 확인한다 | SD/tests/test_roadmap_status.sh:358 – 360 외 | 지움 | README 문장 단언을 지운다(삭제 표). 이름 목록처럼 어긋남을 잡는 것은 남긴다 | PR 2 뒷부분 |
| 22-RC5 | 판의 바닥과 옛 CHANGELOG 절의 글자를 확인해 늘 통과한다 | SD/tests/test_team_docs.py:427 – 464 | 지움 | 두 단언을 지운다(삭제 표). 판과 CHANGELOG 의 짝은 `shared/tests/test_changelog_integrity.sh` 가 본다 | PR 2 뒷부분 |
| 22-RC8 | 끝난 임시 판의 글이 없다는 단언 둘 | SD/tests/test_team_status_stub.sh:115 · 164 | 지움 | 두 단언만 지운다(삭제 표). 파일 이름은 둔다 | PR 2 뒷부분 |
| 22-RC26 | 같은 확인을 두 번 하는 테스트 두 쌍 | SD/tests/test_session_fixture.py:68 · 83 · SD/tests/test_session_record.py:62 · 68 | 지움 | 쌍마다 하나로 합치고 두 단언을 다 남긴다(합치기 표) | PR 2 뒷부분 |
| 20-RC12 | 없앤 명령이 거절되는지만 잰다. 없는 이름이면 무엇이든 통과한다 | SD/tests/test_conductor_ledger.py:272 | 지움 | 케이스를 지운다(삭제 표) | PR 2 뒷부분 |
| 20-RC15 | 은퇴한 스위치를 재는 단언이 README 의 은퇴 표로 통과한다 | SD/tests/test_control_plane.sh:671 | 지움 | `spec-distill:statusline` 한 낱말만 목록에서 뺀다(줄이기 표) | PR 2 뒷부분 |
| 20-RC18 | 바로 아래 테스트가 더 넓게 재는 것을 글자로 또 잰다 | SD/tests/test_human_judge.py:754 – 756 | 지움 | 세 줄을 지운다(삭제 표) | PR 2 뒷부분 |
| 20-RC13 | 「멈춘다」 가 0번이라는 단언의 까닭이 바뀌었다 | SD/tests/test_end_gates.sh:97 | 지움 | 그 단언만 지운다(삭제 표). 턴을 끝내는 두 갈래의 확인은 남는다 | PR 2 뒷부분 |
| 20-RC17 | 끝에서 끝 테스트가 다른 테스트의 칸을 다시 돈다 | SD/tests/test_human_gate_e2e.sh:76 | 닫음 | 상태 계산과 사람 관문이 함께 바뀌는지는 여기서만 잰다 | 닫음 |
| 21-RC17 | 끝난 정리가 빠짐없었는지 재던 테스트가 남았다. 찌꺼기를 치우면 오히려 실패한다 | SD/tests/test_probe_sweep_residue.sh:37 | 지움 | 테스트 파일을 지운다(삭제 표). 이름을 적은 주석 둘(`test_brief_no_statement_cap.sh` 51행 · `test_saturation_reference.sh` 161행)과 목록 하나(`test_review_hook_removed.py` 102행)도 고친다. 19-RC6 과 함께 한다 | PR 2 뒷부분 |
| 21-RC6 | 금지 낱말의 부재만 재고, 식이 깨져도 통과한다 | SD/tests/test_no_wall_clock.sh:42 | 고침 | 금지 낱말을 심은 글에서 같은 식이 잡는지 보는 줄 하나를 더한다 | PR 2 뒷부분 |
| 21-RC14 | 라벨이 옛 줄 번호를 댄다 | SD/tests/test_parallel_recommend_docs.sh:74 | 고침 | 라벨에서 줄 번호만 뺀다. 74행은 지금 있는 규칙을 지키는 단언이라 지우지 않는다. 옛 글이 없는지 보는 단언(같은 파일 38 · 51 · 141 · 142행)은 20-RC14 의 표에 넣는다. 77 · 78행은 같은 글의 사본이 생기지 않는지 보는 것이라 남긴다 | PR 2 뒷부분 |
| 36-RC18 | 읽지 않는 파일을 지킨다고 적었다 | SD/tests/test_handover_repairs.sh:2 · 15 | 고침 | 두 자리에서 `build_brief_bundle.py` 를 뺀다 | PR 2 뒷부분 |
| 36-RC16 | 약한 자리 넷: 상한 없이 기다림 · 실패를 삼키는 쓰기 · 남는 임시 폴더 · 둘째 낱말만 봄 | SD/tests/test_control_plane.sh:481 · SD/tests/test_team_status.sh:888 · plugins/quality-gates/tests/test_agent_color.sh:16 | 고침 | 시간 상한을 주고, 임시 폴더를 처음 trap 이 지우게 하고, 색 줄은 전체를 견준다. 실패를 삼키는 쓰기는 44-RC2 와 함께 본다. 마지막 파일은 E4 의 영역이라 그 리더에게 알린다 | PR 2 뒷부분 |
| 41-RC13 | 종류 이름 단언이 사용법 줄로도 통과한다. 준비 중 실패하면 임시 폴더가 남는다 | SD/tests/test_qg_review_state.py:1823 · SD/tests/test_walk_table.py:271 | 고침 | 거절 문장을 확인하고, 폴더는 `addClassCleanup` 으로 지운다. feature/conductor-resource-use 가 앞 파일을 고친다 | PR 2 뒷부분 |
| 43-RC15 | root 로 돌면 실패한다 | SD/tests/test_team_coverage.sh:161 · plugins/quality-gates/tests/test_detector_failure_e2e.sh:190 | 고침 | 다른 테스트에 있는 `id -u` 확인을 옮겨 쓴다 | PR 2 뒷부분 |
| 44-RC2 | 파일을 쓰지 않는지 보는 검출기가 네 가지 쓰기 꼴을 놓친다 | SD/tests/test_team_rules.py:129 `side_effects` | 고침 | 검출기를 넓히지 않고, 놓치는 꼴을 주석에 적는다. 막는 장치가 아니라 실수를 잡는 테스트다 | PR 2 뒷부분 |
| 21-RC26 | 뒤에 생긴 스크립트가 손으로 적은 목록에서 빠졌다 | SD/tests/test_repo_literals.sh:21 | 고침 | 리더 쪽에서 빠진 25개 가운데 23개를 목록에 더한다. 지금 걸리는 글자가 없다. `conductor_state.py` 와 `job_guard.py` 는 `plugin.json` 과 기본 브랜치 이름이 걸려 빼고, 뺀 까닭을 옆에 적는다. feature/conductor-resource-use 가 이 파일을 고친다 | PR 2 뒷부분 |
| 22-RC32 | 형식 정본의 긴 문장을 글자 그대로 확인하고 지운 문장의 부재도 많이 잰다 | SD/tests/test_team_docs.py:237 외 | 지움 | 지운 문장의 부재 단언만 지운다(삭제 표). 모델이 읽는 형식 정본이라 긴 문장은 둔다 | PR 2 뒷부분 |
| 22-RC29 | 걷은 역할 이름의 거절을 여러 테스트가 잰다 | SD/tests/test_start_bundle.sh:215 외 | 닫음 | 재는 층(명령 · 형식 · 문서)이 다르다. 짧고 해가 없다 | 닫음 |
| 35-RC10 | 같은 구절의 사본이 테스트 셋에 있다 | SD/tests/test_end_gates.sh:126 | 닫음 | 따로 고칠 값이 작다. 그 테스트를 다음에 고칠 때 함께 본다 | 닫음 |
| 31-RC47 | 흔들린 테스트가 풀렸는지 모른다(#377) | SD/tests/test_leader_seat.py:176 | 닫음 | 지금 `main` 의 사본에서 파일을 통째로 돌려 71개가 모두 통과했다. 그 테스트의 몸은 상수를 견줄 뿐이라, 흔들렸다면 앞의 임시 레포 준비일 수 있다(짐작이다). 다시 흔들리면 그때 연다고 이슈에 적는다 | 닫음 |
| 46-RC8 | 테스트가 클래스마다 레포를 새로 만들어 약 200초가 든다 | SD/tests/test_conductor_sync.py:88 | 닫음 | 속도의 일이라 이슈 #405 에 둔다. 틀린 결과는 없다 | 닫음 |
| 31-RC9 | 읽기 전용 확인에 `__dict__` 우회 갈래가 없다(#265 의 14번) | SD/tests/test_roadmap_status.sh:544 | 닫음 | E8 이 이슈에 「실제로 일어날 위험을 찾지 못했다」 로 적었다 | 닫음 |
| 36-RC10 · 37-RC15 · 46-RC12 · 46-RC13 · 46-RC18 · 46-RC21 | 빠진 시험 여섯: 기준을 모를 때의 글 · 설정 자리에 폴더가 있을 때 · 탐지 길의 경로 지우기 · 셸 글자가 든 인자 · 꼴 틀린 계획 검토 줄 · 확인 명령의 세 경우 | SD/tests/ 의 test_repo_defaults.py · test_merge_check.sh · evals/roadmap-status-arg-reject · test_leader_seat.py 외 | 닫음 | 그 코드에서 틀린 동작이 나온 적이 없다. `leader_seat.py` 는 PR 1 이, `merge_check.py` 는 PR 2 가 고치므로, 고치는 자리에 닿는 경우는 그때 함께 확인한다 | 닫음 |

## 바. 끝난 설계문서의 미룸 행

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 54-RC2 | 받는 곳이 E2 로 적힌 재측정 행 | docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md:538 | 닫음 | 지금 받는 곳은 R5 이고 2026-12-24 의 사용자 답이 이유 칸에 있다 | 닫음 — #520 |
| 54-RC5 · 54-RC6 | 다른 로드맵이 맡은 세 행과 이미 끝난 한 행 | 같은 문서:529 · 530 · 532 · 533 | 닫음 | 네 행의 이유 칸에 2026-12-24 의 처분이 적혔다 | 닫음 — #520 |
| 54-RC3 | R5 가 받기로 한 행의 받는 곳이 바뀌었다 | docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md:548 | 닫음 | 지휘 맥락 경제 로드맵의 R5 범위와 재분해 기록(323행)이 「작은 수리는 정비 E7 이 받는다」 고 적는다. 끝난 결정 줄은 고치지 않는다. PR 1 이 고친 행은 그 표에서 PR 번호를 적는다 | 닫음 |
| 54-RC7 | 받는 곳이 R5 인 여덟 행은 할 일이 없다 | docs/superpowers/specs/2026-11-14-team-file-contract-design.md:663 · 714 · 717 · 2026-11-19-conductor-state-branch-design.md:423 · 424 · 431 · 432 · token-baseline.md:350 | 닫음 | 여섯 행은 이유 칸에 「만들지 않기로 한 것으로 적는다」 가 이미 있다. R5 가 그 번호를 「하지 않기로 한 것」 으로 적는다고 로드맵에 있다. 431행은 `CLAUDE.md` 에 그 절이 없어져 대상이 없다 | 닫음 |
| 54-RC8 | 옛 인터뷰 기록을 옮기는 일이 어느 표에도 없다 | docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:445 | 넘김 | 옛 기록을 옮기는 일은 지휘 맥락 경제 R5 의 몫이다. R5 범위에 아직 없으므로 한 줄을 더해 달라고 그 리더에게 알리고, 더해지면 그 자리를 여기 적는다 | 넘김 — 지휘 맥락 경제 R5 — PR #549 |

## 사. PR 1 의 시험 고침

설계를 쓰면서 임시 사본에 고침을 넣고 돌린 기록이다. 사전 조사이고, 고치기 직전에 다시 재현한다.

- 돌린 것: `test_conductor_state.py` · `test_workflow_superpowers.py` · `test_conductor_state_branch_docs.py` · `test_team_results.py` · `test_leader_seat.py` · `test_conductor_branch.py` · `test_conductor_status.py` · `test_conductor_cross.py` · `test_control_plane.py` · `test_conductor_sync.py` · `test_team_sync.sh` · `test_team_status.sh` · `test_leader_seat_e2e.sh`. `test_conductor_ledger.py` 는 대기 줄 · 판정 시험 27개만 돌렸다. 고치기 전의 사본에서는 `test_leader_seat.py` · `test_conductor_state.py` · `test_conductor_status.py` 가 통과하는 것을 따로 봤다.
- 2026-12-25 에 바꾼 ① · ② 와 판정 줄을 넣은 사본에서 `test_leader_seat.py`(71개) · `test_conductor_branch.py`(118개) · `test_workflow_superpowers.py` · `test_conductor_state.py` 가 모두 통과했다. ① · ② 의 새 경우를 임시 테스트 10개로 만들었다. 고친 사본에서는 모두 통과하고, 고치기 전의 사본에서는 일곱이 실패했다. 통과한 셋은 바뀌지 않아야 하는 경우다(조상이 아님 · 모르는 커밋 · origin 이 없음).
- 2026-12-24 의 시험에서는 새 경우 가운데 ① – ⑧ 과 54-RC9 · 54-RC10 · 54-RC12 · 36-RC8 을 임시 테스트 11개로 만들었다. 고치기 전의 사본에서는 모두 실패하고, 고친 사본에서는 모두 통과했다. 54-RC11 · 42-RC4 · E7-RUL 은 함수를 직접 불러 앞뒤를 견줬다.
- 새-2 도 #526 의 사본에서 해 봤다. `test_start_bundle.sh` 는 `c7b` 한 줄만 깨졌고, `test_team_docs.py` 와 `test_team_files.py` 는 통과했다. PR 2 의 고침은 돌려 보지 않았다.
- 시험 고침은 임시 폴더에만 있었고 지웠다. 만드는 사람은 이 설계의 표를 보고 다시 쓴다.

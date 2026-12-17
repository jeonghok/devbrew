---
name: drop-version-floors
type: design
created_at: 2026-12-09
source_intent: docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E6.md
roadmap: docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 판 제약 걷어내기 · Design

> devbrew 가 기대는 도구에 「이 판 이상이어야 한다」 를 두지 않는다. 판을 재고 견주는 장치를 지우고, 없으면 설치하라고 알리는 것만 남긴다. 이 생각을 플러그인 작성 문서에 원칙으로 적는다.

## Context / Why

devbrew 는 기대는 도구마다 「최소 판」 을 적어 두고, skill 을 시작할 때 깔린 판이 그보다 낮으면 멈추거나 알린다. 그런데 그 숫자는 「이 아래에서는 안 돈다」 를 확인한 값이 아니다.

- 의존 표(`plugins/*/dependencies.md`)의 「최소 판」 은 개발할 때 개발 컴퓨터에 깔려 있던 판을 명령(`check_deps.py measure`)이 재서 적은 값이다. 그런데 skill 은 그 값으로 「필요 2.88.1 이상」 이라고 알리고 낮으면 멈춘다.
- 훅이 쓰는 Python 의 바닥(3.12)도 「개발 당시 훅이 실제로 쓴 해석기 판」 을 잰 값이다. 그보다 낮은 Python 만 있으면 훅이 돌지 않는다. 알림도 없다 — 알림이 나가는 세션 시작 훅 자리가 지금 devbrew 에 없다.
- codex 감지기는 판을 읽어 세 가지로 codex 리뷰를 건너뛴다(판을 못 읽음 · 고장 난 것으로 알려진 0.120.0–0.120.2 · 0.118.0 미만). 판을 읽다 멈출까 봐 `timeout` 명령도 요구해서, 그 명령이 없는 컴퓨터는 codex 리뷰를 아예 못 쓴다.

사용자는 2026-12-09 설계 대화에서 이렇게 정했다.

- 「판을 꼭 둬야해?」 → 「설치하라는거만 두면 안되나」 → 「아니 판 제약을 두지 말라고 그냥 지워」
- 「안되면 모델이 알아서 대처 할거야 모든걸 다 대비하지 않아도 돼」
- 「오히려 잘못된 정보를 주고 있는 거야 이거는 원칙으로 나중에서 devbrew에서 이어질 수 있게 해줘」
- 훅의 Python 3.12 도 함께 지울지 묻자 「지워」

확인한 적 없는 숫자를 「필요 판」 으로 알리는 것은 틀린 정보이고, 멀쩡히 도는 판을 쓰는 사람을 막는다. 판이 낮아 정말 안 되면 그 도구의 오류가 보이고, 그때 모델이나 사용자가 대처하면 된다.

## Goals

- G1. skill 을 시작할 때의 의존 확인은 「깔려 있는가」 만 본다. 판을 읽지도 견주지도 않는다.
- G2. 의존 표에서 판에 관한 칸(최소 판 · 잰 날짜 · 강도)과 판을 재는 명령을 지운다.
- G3. codex 감지기는 판을 읽지 않는다. 판 때문에 codex 리뷰를 건너뛰는 일이 없다.
- G4. 훅은 찾은 Python 으로 돈다. 판이 낮다는 이유로 꺼지지 않는다.
- G5. 문서와 안내 글에서 도구의 「필요 판」 을 말하는 문장을 지운다.
- G6. 「모든 실패에 대비하지 않는다」 를 플러그인 작성 문서의 규칙으로 적어, 뒤의 작업이 같은 장치를 다시 만들지 않게 한다.

## Non-goals

- 없을 때 설치하라고 알리는 것을 없애지 않는다(로드맵 E6 「안 한다」).
- devbrew 가 자기 파일끼리 판을 견주는 곳은 건드리지 않는다 — 지휘 기계 상태를 더 새 판이 썼는지 보는 확인(`conductor_state.py`), 설치본과 레포 사본의 판 차이 알림(`conductor_ledger.py version`), 두 브랜치가 같은 판 번호를 잡았는지 보는 확인(`conductor_status.py`). 도구에 거는 제약이 아니다.
- 옛 quality-gates 가 `--suite-lock` 을 모를 때 그 인자를 빼고 다시 부르는 길(`references/qg-review.md`)은 건드리지 않는다. 판을 견주는 것이 아니라 실패한 뒤 다시 부르는 길이다. 이 길을 의존 표에서 판 숫자로 설명하던 문장만 지운다.
- 레포 자신의 개발 환경(`pyproject.toml` 의 `requires-python` · `.python-version` · `uv.lock`)의 값은 건드리지 않는다. devbrew 를 쓰는 사람에게 거는 제약이 아니라 이 레포의 테스트를 돌리는 환경이다. 그 옆에서 지운 바닥을 가리키는 주석과 문장만 고친다(§5).
- 「확인한 판」 처럼 잰 사실을 적어 둔 기록(spec-distill 의존 표의 「세션 기록」 절 · `docs/plugin-authoring.md` 의 실측 주석 등)은 지우지 않는다. 요구가 아니라 기록이다. 그 안에서 지운 칸이나 재는 명령을 가리키는 문장만 고친다(§2).
- 지난 설계문서 · 계획 · 로드맵(`docs/superpowers/` · `docs/archive/`)과 CHANGELOG 의 옛 항목은 고치지 않는다.

## Anti-goals

- 판 제약이 다른 꼴로 되살아나는 것 — 멈춤을 「알림」 이나 「권장 판」 문장으로 바꿔 남기는 것.
- 없을 때 알림까지 사라져, 도구가 없는 컴퓨터에서 skill 이 한참 가다가 뜻 모를 오류로 끝나는 것.
- 판 검사를 지우면서 보안 성격의 동작을 함께 지우는 것 — 훅 해석기가 PATH 의 상대 경로 · 빈 항목을 따르지 않는 것, codex 감지기의 끄기 설정 · 인증 · 샌드박스 확인.
- 지운 동작의 테스트를 지우면서 남는 동작의 테스트까지 지우는 것.

## Constraints

- 🗣 C1 — qg 를 다시 보는 이유는 유지 부담, 가장자리 사고, 시간과 비용, 리뷰 품질 넷 모두다.
- 🗣 C5 — 네 불편이 서로 부딪치면 유지 부담 줄이기가 먼저다.
- 사용자 결정(2026-12-09, 위 Context 의 원문) — 판 제약은 두지 않는다 · 모든 실패에 대비하지 않는다 · 원칙으로 남긴다 · 훅의 Python 3.12 도 지운다.
- 다른 로드맵의 방향(2026-12-09 사용자 결정) — 화면에 내는 글의 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다. 이 에픽은 있는 문구를 줄이기만 한다.
- 레포 규칙 — 테스트를 지울 때는 `docs/testing.md` 의 「지우기 · 합치기 · 줄이기의 승인과 기록」 을 따른다(표를 사용자에게 보여 승인받은 뒤 지우는 커밋을 만들고, 사라지는 확인은 `docs/removed-tests.md` 에 한 줄씩 남긴다). 설치본이 바뀌는 플러그인은 판을 한 번 올린다.

## Approaches

접근은 하나다 — 판을 읽는 걸음 자체를 지운다.

- 고른 길: 판을 재는 명령, 판을 견주는 분기, 판을 읽는 호출을 지우고 「깔려 있는가」 만 남긴다. skill 이 부르는 명령 줄(`check_deps.py entry --plugin-root … --need …`)은 그대로 둔다. skill 열 곳을 거의 고치지 않아도 되고, 지금 다른 세션이 skill 의 화면 글을 걷어내고 있어 같은 파일에서 부딪힐 일이 준다.
- 버린 길 — 멈춤을 알림으로 낮춘다: 틀린 숫자가 그대로 남아 사용자가 정한 것과 어긋난다.
- 버린 길 — 의존 확인을 통째로 지운다: 없을 때 설치하라고 알리는 것은 남기기로 했다.
- 버린 길 — 필요한 판을 실제로 확인해 맞는 숫자로 바꾼다: 도구마다 판마다 돌려 봐야 하고 그 확인을 계속 유지해야 한다. 「모든 실패에 대비하지 않는다」 와 반대다.

## 설계

### §1 의존 확인

`shared/deps/check_deps.py`(세 플러그인의 `scripts/check_deps.py` 가 심볼릭 링크로 가리킨다).

- `entry --plugin-root <R> --need <이름,…>` 만 남긴다. 명령 줄 꼴은 그대로다.
  - 지금 부르는 쪽이 넘기는 이름은 `python` · `git` · `gh` 셋이다. `git` · `gh` 는 PATH 에 있는지만 본다. `python` 은 PATH 에서 찾지 않는다 — 이 스크립트가 `python3` 로 돌고 있다는 것이 곧 있다는 뜻이다(지금도 `python` 은 스크립트를 돌린 해석기에게 묻는다. 기본 macOS 에는 `python` 이라는 이름의 프로그램이 없다).
  - 모두 있으면 `[devbrew-deps] ok — …` 한 줄과 rc 0.
  - 없는 것이 있으면 `[devbrew-deps] 멈춤 — <이름> 없음 · <설치 안내>` 줄과 rc 3. 「필요 … 이상」 과 「판 못 읽음」 은 없다.
  - 사용법 오류는 지금처럼 rc 2.
  - `--plugin-root` 는 지금처럼 꼭 넘겨야 하는 인자로 받되 값은 쓰지 않는다. 의존 표를 읽지 않는다 — 설치 안내는 스크립트 안에 있다.
- `measure` 를 지운다. 부르는 코드가 없다(글과 테스트에만 나온다).
- 판을 읽던 것을 모두 지운다 — `git --version` · `gh --version` · `claude --version` · `hc --version` 호출, 훅 해석기로 Python 판을 묻는 호출, PyYAML · superpowers · quality-gates 의 판 읽기, 판 비교, 표 읽기 · 표 쓰기.
- 설치 안내의 글에서 「이 판 이상이어야 한다」 · 「업데이트한다」 를 뺀다.

skill 쪽은 열 곳 모두 명령 줄을 그대로 둔다. 결과 표의 「그 밖」 줄에 있는 「필요한 프로그램의 판을 확인하지 못했다」 에서 「의 판」 만 뺀다.

### §2 의존 표

`plugins/{project-init,quality-gates,spec-distill}/dependencies.md`.

- 표의 칸은 `이름` · `없을 때` 둘이다. 「최소 판」 · 「잰 날짜」 · 「강도」 칸과 그 칸을 설명하던 머리 문장(재는 명령 · 강도의 뜻)을 지운다.
- 판을 적어 두기만 하던 행(Claude Code)은 행째 지운다.
- 「없을 때」 칸에서 판을 말하는 문장을 지운다. 판과 상관없는 내용은 남긴다 — gh 의 인증 확인과 SSH 별칭 풀이, PyYAML 이 없을 때 리뷰 상태를 옮기는 길, superpowers 가 없을 때 어디까지 도는지, 외부 리뷰어 플러그인이 없으면 건너뛰는 것, herdr-core 가 없으면 하위 agent 길로 도는 것.
- spec-distill 표의 quality-gates 행은 「없을 때」 만 남기고 「19.0.0 보다 낮으면 …」 · 「18.1.0 이상으로 올리면 …」 을 지운다.
- project-init 표의 훅 Python 행은 §4 의 새 동작으로 고쳐 쓴다(Python 을 찾지 못하면 훅이 알림 없이 건너뛴다).
- spec-distill 표의 「세션 기록」 · 「권장 도구」 절은 그대로 둔다. 「세션 기록」 절에서 표의 판 칸과 재는 명령을 가리키는 문장 하나(「이 절의 칸은 표의 판 칸과 달리 …」)만 고친다.

이 표는 이제 스크립트가 읽지 않는 문서다.

### §3 codex 감지기

`shared/codex/detect_codex.sh`(두 플러그인에 심볼릭 링크).

- 지우는 걸음: `timeout` · `gtimeout` 찾기, `codex --version` 읽기, 고장 난 판 검사, 최소 판 검사.
- 그래서 사라지는 건너뜀 사유 넷: `timeout_binary_missing` · `version_unreadable` · `known_bad_version` · `version_below_floor`. 함께 나오던 `detected_version:` · `required_version:` 줄도 사라진다(읽는 곳이 없다).
- 통과할 때 내던 `codex_version:` 줄도 뺀다. 감지기 밖에서 읽는 곳이 없다.
- 남는 것: 끄기 설정 확인, 끄기 변수, codex 샌드박스 안인지, 깔려 있는지, 인증이 있는지. 통과하면 `codex_available: true` 와 `codex_path:` 를 낸다.

`timeout` 은 codex 를 돌리는 데는 쓰이지 않는다(러너 · 리뷰어 스크립트에 그 명령을 부르는 곳이 없다). 판을 읽는 걸음을 지키려고 둔 것이라 함께 지운다.

건너뜀 사유를 사람에게 풀어 주는 표 둘(quality-pipeline · artifact-critique 의 SKILL.md)에서 위 네 사유의 줄을 지운다. 건너뜀 사유를 값과 상관없이 읽어 옮기는 곳(spec-distill 의 세 skill)은 고치지 않는다.

`shared/codex/runner_common.sh` 와 두 플러그인의 사본 — codex 프로필이 옛 자리에 있을 때 내는 안내에서 판 숫자 「(0.172 이상)」 을 뺀다. 그 검사는 판을 견주지 않으니 동작은 그대로다.

### §4 훅의 Python

`shared/python/devbrew-python.sh` 와 그 사본 `plugins/project-init/scripts/devbrew-python.sh`.

- 바닥(`FLOOR_MAJOR` · `FLOOR_MINOR`)과 바닥을 견주는 판단을 지운다.
- 찾는 차례는 그대로다 — `$DEVBREW_PYTHON` → PATH 의 절대 경로 항목에서 처음 나오는 `python3` → PATH 의 `python3.*`. 차례대로 물어 처음으로 답하는(돌아가는) Python 으로 훅을 돌린다. 판은 따지지 않는다.
- `$DEVBREW_PYTHON` 은 실행할 수 없을 때만 무시한다.
- 돌아가는 Python 을 하나도 찾지 못하면 훅은 돌지 않는다. 해석기에 있는 세션 시작 알림 글은 「Python 을 찾지 못했다」 와 고치는 법만 말하게 고치고 판 숫자를 뺀다. 그 알림은 세션 시작 이벤트로 불렸을 때만 나가는데, 지금 project-init 은 그 이벤트에 훅을 걸지 않는다(도구를 쓴 뒤 이벤트 하나뿐이다) — 그래서 실제로는 알림 없이 건너뛴다. 세션 시작 훅을 새로 걸지 않는다.
- 남기는 것: PATH 의 상대 경로 · 빈 항목을 따르지 않는 것, 후보에게 훅의 입력을 물려주지 않는 것(`</dev/null`), 알림 글에 사용자 경로를 섞지 않는 것, 못 찾아도 훅이 세션을 막지 않는 것.
- 머리 주석의 「출하 바닥 도출 규칙」 을 지우고 새 동작으로 고쳐 쓴다.

옛 Python 에서 훅 코드가 정말 돌지 않으면 이제 조용히 건너뛰는 대신 훅 오류가 보인다. 사용자가 받아들인 대가다. 설계 점검 때 지금 훅(`post-tool-use.py`)을 Python 3.9.6 으로 단순한 입력에 돌려 보니 정상으로 끝났다.

### §5 문서와 원칙

`docs/plugin-authoring.md`.

- 「devbrew 를 고칠 때의 규칙」 목록에 한 줄을 더한다.

  > 모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다. 확인하지 않은 조건(필요 판 같은 것)을 검사나 안내로 만들지 않는다. 틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다.

  앞의 세 문장은 사용자의 말을 옮긴 것이고 마지막 문장은 설계자가 붙였다(이 원칙을 근거로 보안 확인까지 걷어내는 일을 막으려는 것 — 첫 메시지에서 보였고 사용자는 고치지 않았다).
- 디렉터리 트리의 `dependencies.md` 주석을 새 꼴(이름 · 없을 때)로 고치고 「판 칸은 … measure 가 잰다」 를 뺀다.

그 밖의 문서.

- 루트 `README.md` 의 Python 절 — 「훅은 Python 3.12 이상을 요구합니다」 와 바닥 도출 규칙, 의존 표의 `python` · `python-hook` 행을 가리키는 문장을 지우고 「훅은 PATH 의 Python 3 로 돈다」 로 줄인다. 「바닥 미만이면 안내 없이 건너뛴다」 는 「Python 을 찾지 못하면 안내 없이 건너뛴다」 로 고친다(세션 시작 훅 자리가 없다는 설명은 사실이라 남긴다). 개발 환경(uv · 3.12) 문장은 두되 「출하 바닥과 같은 숫자지만 …」 비교는 뺀다.
- `pyproject.toml` — `requires-python` 위의 주석에서 훅 해석기의 바닥을 가리키는 말을 뺀다. 값은 그대로다.
- 세 플러그인 `README.md` — 「P8 (이식성) — 의존 판」 항목을 지운다. Prerequisites 의 「최소 판 · 잰 날짜 … 없거나 낮으면 멈춘다」 문장을 「없으면 멈추고 설치하라고 알린다」 로 줄인다. project-init 의 「Python 3.12+」 항목과 다른 두 README 의 「출하 Python 바닥」 언급을 새 동작으로 고친다. 의존 표의 지운 칸 · 행을 가리키는 문장(herdr-core 의 「판은 … 행이 기록한다」 등)을 지운다. quality-gates README 의 codex 감지기 설명에서 판 · timeout 을 뺀다.
- `shared/README.md` — `deps/` 줄의 「판 측정」 과 `python/` 줄의 「출하 바닥의 정본」 을 새 동작으로 고친다.

### §6 테스트

- 지운 동작만 확인하던 테스트와 그 가짜 codex(고장 난 판 · 낮은 판 · 못 읽는 판을 답하는 것)는 지운다.
- 남는 동작을 확인하면서 지운 것을 언급하던 테스트는 고친다.
- 새 동작의 확인은 있는 테스트를 고쳐서 얻는다 — 의존 확인(있으면 통과 · 없으면 멈춤 · 낮은 판을 답하는 가짜 도구로도 통과), codex 감지기(판을 묻지 않고 통과), 훅 해석기(옛 판의 Python 으로도 훅을 돌림 · 못 찾으면 알림). 화면 글의 글자를 확인하는 테스트는 새로 더하지 않는다.
- 지우기 전에 `docs/testing.md` 의 표(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)를 만들어 사용자 승인을 받는다. 표는 계획 담당자가 만들어 계획 확인 때 함께 올린다.

## 있는 것 검토

찾은 곳(2026-12-09):

- 레포 안 — 조사 담당자가 판을 재거나 견주는 자리, 그것을 읽는 곳, 깨질 테스트, 문서를 전부 훑었고(지난 설계문서 · CHANGELOG 제외), 설계자가 핵심 자리를 직접 읽었다: skill 열 곳의 호출 줄, `measure` 를 부르는 코드가 없는 것, `detect_codex.sh` 의 판 걸음, 러너가 `timeout` 을 쓰지 않는 것, `codex_version` 을 읽는 곳이 없는 것, `devbrew-python.sh` 전체, `docs/plugin-authoring.md` 의 규칙 절.
- 플랫폼 · 바깥 — 찾지 않았다. 이 에픽은 지우는 일이고 새로 들이는 것이 없다.

| 있는 것 | 쓰는가 | 꼴 | 맞는 곳 · 안 맞는 곳 |
|---|---|---|---|
| `check_deps.py entry` 의 명령 줄과 `[devbrew-deps] ok` · `멈춤` 줄, rc 0 · 3 | 쓴다 | 레포 안 — 그대로 두고 안만 줄인다 | G1. skill 열 곳의 결과 표가 이 rc 와 머리를 읽는다 |
| Python 표준 라이브러리의 PATH 찾기(`shutil.which`) | 쓴다 | 플랫폼 기본 기능 | G1. 지금은 `git` · `gh` 에 `--version` 을 돌려 보고 실패하면 「없음」 으로 친다 — 판을 읽지 않으니 찾기만 하면 된다 |
| 훅 해석기의 찾는 차례와 PATH 불신 | 쓴다 | 레포 안 — 그대로 | G4. 바닥 비교만 뺀다 |
| codex 감지기의 끄기 설정 · 인증 · 샌드박스 확인 | 쓴다 | 레포 안 — 그대로 | G3 |

결론: 새로 만드는 것도 새 의존도 없다.

## 상류 · 하류 연계

- **받는 곳.** 에픽 묶음 `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E6.md` — 받는 것 없음.
- **넘기는 곳.** E5(탐지 교체) — 의존 표와 의존 확인 스크립트의 새 꼴. E5 가 그 두 파일을 고칠 때 이 위에서 한다.
- **겹치는 경로.**
  - `plugins/quality-gates/skills/quality-pipeline/SKILL.md` — E1 도 고친다(리뷰 입력 · 결과 파일 자리). E6 이 고치는 자리는 의존 확인 결과 표의 한 줄과 codex 건너뜀 사유 표의 줄들이다.
  - quality-gates 의 `plugin.json` · `CHANGELOG.md` — E1 도 판을 올린다. 뒤에 머지되는 쪽이 기본 브랜치의 판에서 다시 올린다.
  - `shared/deps/check_deps.py` · `plugins/quality-gates/dependencies.md` — E5 도 예약했다. E5 는 E4 뒤라 E6 이 먼저 머지된다.
  - `docs/plugin-authoring.md` · `plugins/spec-distill/dependencies.md` — 다른 로드맵이 예약했다. skill 의 SKILL.md 열 곳도 그 로드맵(화면 글 걷어내기)이 고치는 중이다. 구현을 시작할 때 지휘자가 그 로드맵의 지휘 세션에 알린다.
- **경로 예약에 없던 것.** SKILL.md 열 곳(한 줄씩) · 두 SKILL.md 의 건너뜀 사유 표 · README 다섯(루트 · 세 플러그인 · `shared/`) · 러너 공통 파일의 플러그인 사본 둘 · 테스트와 가짜 codex · `docs/removed-tests.md` · 세 플러그인의 판 파일과 CHANGELOG.

## Acceptance Criteria

- AC1. `check_deps.py entry --plugin-root <R> --need python,git,gh` 는 `git` · `gh` 가 PATH 에 있으면 rc 0 이다(`python` 은 PATH 에서 찾지 않고 스크립트를 돌린 해석기로 친다). `git` · `gh` 가 아주 낮은 판을 답하거나 판을 답하지 못해도 rc 0 이다.
- AC2. `--need` 의 프로그램이 PATH 에 없으면 rc 3 이고, 출력에 그 이름과 설치 안내가 있으며 판 숫자는 없다.
- AC3. `check_deps.py` 는 어떤 프로그램에도 `--version` 을 묻지 않고 의존 표를 읽지 않는다. `measure` 는 사용법 오류(rc 2)다.
- AC4. 세 의존 표의 표 머리는 `이름` · `없을 때` 둘이다. 「최소 판」 · 「잰 날짜」 · 「강도」 칸과 Claude Code 행이 없고, 「없을 때」 칸에 「N 이상」 꼴의 요구가 없다.
- AC5. `detect_codex.sh` 는 codex 가 깔려 있고 인증이 있으면(끄기 설정 · 샌드박스에 걸리지 않으면) `codex --version` 이 무엇을 답하든 — 0.117.0, 0.120.1, 숫자 없는 글 — `codex_available: true` 를 낸다. `codex --version` 을 부르지 않는다.
- AC6. `timeout` · `gtimeout` 이 PATH 에 없어도 `detect_codex.sh` 의 결과가 같다.
- AC7. `detect_codex.sh` 와 두 SKILL.md 의 건너뜀 사유 표에 `timeout_binary_missing` · `version_unreadable` · `known_bad_version` · `version_below_floor` 가 없다. 나머지 건너뜀 사유(끄기 설정 셋 · 끄기 변수 · 샌드박스 · 미설치 · 인증 없음)의 동작은 그대로다.
- AC8. 훅 해석기는 PATH 에 Python 3.9 만 있어도 그것으로 훅을 돌린다. `$DEVBREW_PYTHON` 이 가리키는 Python 은 판과 상관없이 쓴다.
- AC9. 돌아가는 Python 이 하나도 없으면 훅은 돌지 않고 해석기가 rc 0 으로 끝난다. 세션 시작 이벤트로 불렸을 때만 알림을 내고 그 알림에 판 숫자가 없다. 문서(루트 README · project-init README · 의존 표)는 「지금은 알림 없이 건너뛴다」 고 적는다.
- AC10. 훅 해석기는 지금처럼 PATH 의 빈 항목 · `.` · 상대 경로에 있는 `python3` 를 실행하지 않는다. `shared/` 의 정본과 project-init 의 사본은 사본 표시 줄 말고 같다.
- AC11. `docs/plugin-authoring.md` 의 「devbrew 를 고칠 때의 규칙」 에 §5 의 문장이 있다.
- AC12. 루트 README · 세 플러그인 README · `shared/README.md` · `docs/plugin-authoring.md` 에 도구의 「N 이상」 요구, 「최소 판」 · 판을 재는 명령 · 「출하 바닥」 을 말하는 문장이 없다. `pyproject.toml` 의 주석도 같다. 레포 개발 환경이 Python 3.12 를 쓴다는 문장과 「확인한 판」 기록은 남는다.
- AC13. 러너 공통 파일 셋의 프로필 안내에 판 숫자가 없고 그 검사의 동작은 그대로다.
- AC14. 지운 테스트는 사용자가 승인한 표에 있는 것뿐이고, 옮겨지지 않고 사라진 확인마다 `docs/removed-tests.md` 에 한 줄이 있다.
- AC15. 머지 전 전체 테스트 대조에서 기본 브랜치에 없던 새 실패가 없다.
- AC16. project-init · quality-gates · spec-distill 의 판이 각각 한 번 올랐고 CHANGELOG 에 항목이 있다.

## Files to Modify

| 파일 | 하는 일 |
|---|---|
| `shared/deps/check_deps.py` | §1 — `entry` 를 있는지 확인으로 줄이고 `measure` 와 판 읽기 · 표 읽기를 지운다 |
| `plugins/{project-init,quality-gates,spec-distill}/dependencies.md` | §2 |
| `shared/codex/detect_codex.sh` | §3 — 판 걸음과 `timeout` 찾기를 지운다 |
| `shared/codex/runner_common.sh` · `plugins/{quality-gates,spec-distill}/scripts/runner_common.sh` | §3 — 안내의 판 숫자 |
| `shared/python/devbrew-python.sh` · `plugins/project-init/scripts/devbrew-python.sh` | §4 |
| `plugins/*/skills/*/SKILL.md` 열 곳 | §1 — 의존 확인 결과 표의 「그 밖」 줄에서 「의 판」 |
| `plugins/quality-gates/skills/{quality-pipeline,artifact-critique}/SKILL.md` | §3 — 건너뜀 사유 표 |
| `docs/plugin-authoring.md` | §5 — 규칙 한 줄 · 트리 주석 |
| `README.md` · `plugins/*/README.md` · `shared/README.md` | §5 |
| `pyproject.toml` | §5 — 주석만 |
| `shared/tests/` · `plugins/*/tests/` · 가짜 codex | §6 |
| `docs/removed-tests.md` | §6 — 사라진 확인의 기록 |
| 세 플러그인의 `.claude-plugin/plugin.json` · `CHANGELOG.md` | 판 올림 |

## Verification Plan

- 의존 확인 — PATH 를 임시 폴더로 좁혀 가짜 `git` · `gh` 를 두거나 빼고 돌린다(AC1–AC3). 가짜 도구가 불렸는지 기록하게 해 `--version` 을 묻지 않는 것을 본다.
- codex 감지기 — 있는 가짜 codex 틀로 AC5–AC7 을 본다. `--version` 에 실패하거나 멈추는 가짜로도 통과하는지 본다.
- 훅 해석기 — 있는 해석기 테스트에서 바닥을 전제한 경우를 새 동작으로 바꾼다(AC8–AC10). PATH 불신 경우는 그대로 통과해야 한다.
- 문서(AC4 · AC11 · AC12) — 고친 파일을 읽어 확인한다. 글자를 무는 테스트를 새로 쓰지 않는다. 그 문서를 읽는 있는 테스트는 돌린다.
- 구현 중에는 고친 파일의 테스트만 돌린다. 전체 스위트는 머지 전 대조에서 한 번 돈다(AC15).

## Rejected Alternatives

- Approaches 의 버린 길 셋.
- codex 의 고장 난 판(0.120.0–0.120.2) 검사만 남기기 — 실제로 확인된 고장이지만 지금 판(0.174.0)에서 한참 지난 판이다. 사용자가 판 검사를 통째로 지우라고 했다(「아니 판 제약을 두지 말라고 그냥 지워」).
- 훅의 Python 바닥은 따로 보기 — 같은 종류의 잰 값이라 함께 지운다(「지워」).
- 의존 표 파일을 통째로 지우기 — 「없을 때 무슨 일이 생기는가」 는 판과 상관없이 쓸모 있는 설명이라 남긴다.
- skill 열 곳에서 `--plugin-root` 인자를 빼기 — 쓰지 않는 인자지만 열 파일을 더 고치게 되고 다른 로드맵과 부딪힌다. 받되 쓰지 않는 쪽이 싸다.

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C1 | 반영 | Context · Constraints — 유지 부담(판을 재서 적는 명령과 그 테스트)과 가장자리 사고(멀쩡한 판에서 멈춤 · 꺼짐)를 던다 |
| C5 | 반영 | Constraints · Approaches — 필요한 판을 확인해 맞는 숫자로 바꾸는 길을 버린 이유 |
| OQ22 | 반영 | Context · G2 · G3 — 답: 올리지 않는다. 최소 판 자체를 지운다 |
| RC55 | 반영 | §2 — 의존 표의 gh 행에서 판 칸을 지운다 |
| RC60 | 반영 | §3 — 감지기의 codex 최소 판을 지운다 |
| S1 | 반영 | Context — qg 를 근본적으로 다시 보는 일의 한 갈래(직접 만든 방어 장치를 던다) |
| S16 | 반영 | Context · §2 · §3 — 그 선택이 더한 열린 질문의 앞 절반(최소 판을 올리는가)에 「올리지 않고 지운다」 로 답한다. 뒤 절반(결과 파일의 도구 판 칸)은 로드맵이 E3 을 하지 않기로 닫았다 |
| «레포» | 반영 | §2 — 의존 표의 Claude Code 행(판을 기록만 함)을 지운다 |

## Handoff Context

계획이 정할 것:

- 지우고 고칠 테스트의 정확한 목록과 `docs/testing.md` 의 표. 조사 담당자가 낸 목록에서 시작하되 파일을 열어 다시 확인한다. 그 목록은 레포 밖 지휘 기록 자리에 있다 — `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-07-qg-rethink-brief/files/relay/E6/investigation.md`. 지휘가 끝나 정리되면 사라지는 자리다. 없으면 §6 과 아래 함정 절에서 시작해 `check_deps` · `dependencies.md` · `detect_codex` · `devbrew-python` · `FLOOR_` · 지우는 건너뜀 사유 넷을 읽는 테스트를 다시 찾는다.
- `check_deps.py` 에 남길 코드의 꼴(모르는 이름을 `--need` 로 받았을 때 포함) · 설치 안내의 글자.
- 훅 해석기에서 「돌아가는 Python 인가」 를 묻는 방법(지금의 판 묻기를 그대로 두고 답만 안 견줄지, 더 줄일지).
- 의존 표의 훅 Python 행을 `python` 행에 합칠지 따로 둘지.
- 판을 얼마나 올릴지 — 머지할 때의 기본 브랜치 판에서.

알아 둘 함정:

- 가짜 codex 폴더를 지우면 두 플러그인의 가짜 codex 가 같은지 보는 테스트(`test_codex_copies_agree.sh`)의 「같은 것이 여덟 이상」 하한이 깨진다. 그 수를 함께 맞춘다.
- `test_gh_single_door.sh` 는 `gh --version` 을 부르는 곳이 `check_deps.py` 에 정확히 하나라는 예외를 확인한다. 그 호출이 없어지면 예외 확인과 그 픽스처를 지운다.
- `test_inline_python_isolated.sh` 의 예외 목록이 세 의존 표의 줄을 글자로 가리킨다. 줄이 바뀌면 「줄이 사라지면 그 예외도 지운다」 규칙에 걸린다.
- `test_governance_no_capability_caps.sh` 가 `docs/plugin-authoring.md` 의 트리에서 `dependencies.md` 줄을 읽는다. 주석만 고치고 줄은 남긴다.
- 훅 해석기의 정본과 사본이 같은지 보는 테스트(`test_copy_of_contract.sh`)가 있다. 둘을 함께 고친다.
- 훅 해석기 테스트(`test_python_floor.sh`)는 대부분 PATH 불신 같은 남는 동작을 확인한다. 통째로 지우지 않는다. 바닥을 전제한 축은 지우거나 뒤집는다 — 개발 바닥과 출하 바닥을 견주는 축, 의존 표의 훅 Python 행과 바닥을 견주는 축, 「`/usr/bin` 의 3.9 로는 실제 훅이 돌지 않는다」 를 확인하는 축(결과가 뒤집힌다), `FLOOR_MAJOR=` 줄을 읽는 축.
- `test_codex_profile_arg.sh` 가 러너 안내의 「(0.172 이상)」 글자를 확인한다. 안내를 고치면 그 확인도 함께 고친다.
- `plugins/quality-gates/tests/test_skill_codex_skip_prose.sh` 가 quality-pipeline SKILL.md 의 건너뜀 사유 글을 글자로 확인한다. 지우는 사유의 줄을 빼면 그 확인도 함께 고친다.
- 다른 세션이 SKILL.md 와 화면 글 테스트를 걷어내는 중이다. 구현 전에 기본 브랜치를 합쳐 그 변경 위에서 한다.

설계자가 정한 것(사용자가 고르지 않았다 — 읽으며 확인):

- 원칙 문장의 마지막 문장(보안 경계와 사람이 승인하는 자리는 대상이 아니다).
- Non-goals 의 넷 — devbrew 자기 파일끼리의 판 비교 · 옛 qg 에 다시 부르는 길 · 레포 개발 환경 · 「확인한 판」 기록은 두는 것.
- `timeout` 찾기와 `codex_version:` 줄도 함께 지우는 것.
- 러너 안내의 판 숫자를 지우는 것.
- 의존 표를 스크립트가 읽지 않는 문서로 두는 것 · 「강도」 칸을 지우는 것 · Claude Code 행을 지우는 것.
- skill 의 명령 줄을 그대로 두는 것.
- 세션 시작 훅을 새로 걸지 않는 것 — Python 이 없으면 지금처럼 알림 없이 건너뛴다.
- 두기로 한 자리(개발 환경 · 기록)에서도 지운 것을 가리키는 주석 · 문장은 고치는 것.

## 결정 기록

- B1 · 결정 · 2026-12-09 · 도구에 판 제약을 두지 않는다. 최소 판을 보안 권고에 맞춰 올릴지 묻자 — 「판을 꼭 둬야해?」 → 「설치하라는거만 두면 안되나」 → 「아니 판 제약을 두지 말라고 그냥 지워」
- B2 · 결정 · 2026-12-09 · gh · codex 만이 아니라 전부 지운다(선택지 「2 — 전부 지웁니다. 의존 표에는 이름 · 없을 때만 남고 판을 재는 명령도 없앱니다」). 「2」
- B3 · 결정 · 2026-12-09 · 원칙으로 남긴다. 「안되면 모델이 알아서 대처 할거야 모든걸 다 대비하지 않아도 돼」 · 「오히려 잘못된 정보를 주고 있는 거야 이거는 원칙으로 나중에서 devbrew에서 이어질 수 있게 해줘」
- B4 · 결정 · 2026-12-09 · 훅이 쓰는 Python 의 바닥(3.12)도 이 에픽에서 함께 지운다. 대가(옛 Python 에서 훅 코드가 안 돌면 조용히 꺼지는 대신 오류가 보인다 · 에픽이 훅 해석기와 그 테스트까지 넓어진다)를 적어 보였다. 「지워」
- B5 · 기록 · 2026-12-09 · 첫 메시지에서 원칙 문장 초안(마지막 문장은 설계자가 붙였다고 밝힘)과 「devbrew 가 자기 파일끼리 판을 견주는 곳은 둔다」 를 보였다. 사용자는 고치지 않고 B4 에만 답했다.
- docreview 계수 — spec-distill-59ec298a/2026-12-09-drop-version-floors-design-02e86778ca35a5bd r1: advice_new=2 · advice_repeat=0 · mc_preexisting_new=0

## 지휘 기록

- 흐름 · 2026-12-09 · 설계 흐름(로드맵 E6 에 흐름 칸 없음).
- 조사 · 2026-12-09 · 로드맵 수정 브랜치(기본 브랜치 + 로드맵 문서)에서 조사 담당자(sonnet)가 판 제약을 전부 훑었고 설계자가 핵심 자리를 직접 읽었다. 묶음의 RC55 · RC60 · RC124 가 지금도 맞다.
- 범위 · 2026-12-09 · 훅의 Python 바닥이 로드맵의 경로 예약 밖이라 사용자에게 물었고(B4), 로드맵의 E6 범위와 경로 예약을 넓혔다(로드맵 재분해 이력).
- 자리 · 2026-12-09 · 에픽 worktree 를 지휘 세션 worktree 안쪽에, 로드맵 수정 브랜치 끝에서 만들었다. 로드맵 수정 PR 이 아직 머지 전이라 묶음 파일이 그 브랜치에만 있다.
- 설계 점검 · 2026-12-09 · 계획을 짤 사람의 눈으로 읽은 검토자(opus)가 질문 둘과 코드와 어긋나는 문장 다섯을 냈다. 사용자에게 물은 것은 없다 — 둘 다 설계자가 정했다.
  - 세션 시작 알림: project-init 에 세션 시작 훅이 없어 그 알림은 실제로 나가지 않는다. 훅을 새로 걸지 않고 문서를 사실대로(알림 없이 건너뜀) 적는다(§2 · §4 · §5 · AC9).
  - 두기로 한 자리에 남는 문장: `pyproject.toml` 주석 · 루트 README 의 개발 환경 문장 · spec-distill 의존 표 「세션 기록」 절의 한 문장이 지운 것을 가리킨다. 값은 두고 그 문장만 고친다(Non-goals · §2 · §5 · AC12).
  - 그 밖에 고친 것: `python` 은 PATH 에서 찾지 않는다(§1) · 있는 것 검토 표의 한 줄 · 함정 둘(Handoff Context).
- 리뷰 반영 · 2026-12-09 · 문서 리뷰 1라운드가 참고로 낸 둘(수용 기준 1 이 본문과 어긋남 · 조사 목록의 자리를 문서만으로 못 찾음)과 번호 대조의 경고 하나(S16 행이 자리를 가리키지 않음)를 승인 질문 전에 설계자가 고쳤다. 리뷰 엔진을 거치지 않은 편집이고 다시 리뷰하지 않았다 — 승인 질문에서 그렇게 알렸다.

### Deferred to plan

| # | 항목 |
|---|---|
| fccf272b#r1.1 | 참고(ambiguity) #acceptance-criteria — 수용 기준 1 · 3 의 명령과 조건이 설계 본문과 어긋나 두 가지로 읽힙니다. python 은 PATH 에서 찾지 않는다고 했는데 기준은 「셋이 PATH 에 있으면」 이라고 하고, 명령에는 본문이 그대로 둔다고 한 --plugin-root 가 빠져 있습니다. — 고치면: AC1 을 「`check_deps.py entry --plugin-root <R> --need python,git,gh` 는 `git` · `gh` 가 PATH 에 있으면 rc 0 이다(python 은 스크립트를 돌린 해석기로 친다)」 로 고칩니다. --plugin-root 가 계속 필수 인자인지 본문 §1 에 한 마디 적습니다. |
| e1b5b3be#r1.1 | 참고(handoff_incomplete) #handoff-context — 계획이 출발점으로 삼으라는 조사 목록의 자리가 「지휘 자원 폴더」 라는 이 문서 밖의 말로만 적혀 있습니다. 이 문서만 읽어서는 그 파일을 찾을 수 없습니다. — 고치면: 그 파일의 절대 경로나 레포 기준 경로를 적습니다. 지휘 세션이 끝나면 사라지는 자리라면 그렇다고 밝히고, 없을 때는 §6 · 알아 둘 함정 절에서 다시 도출한다고 적습니다. |
- spec 승인 · 2026-12-09 · 「승인 — 계획 담당자에게 (권장)」
- 병렬 답 · 2026-12-09 · 22:51 · 「병렬 (권장)」 · 준비 에픽 E6
- 미룸 표 · 2026-12-09 · 「Deferred to plan」 의 두 줄(fccf272b#r1.1 · e1b5b3be#r1.1)은 승인 전에 설계에 반영됐다(위 「리뷰 반영」 줄) — 계획이 다시 다루지 않는다.
- 계획 확인 · 2026-12-09 · 「이대로 좋다 (권장)」(지휘자가 만든 질문) · 실행 방식 「Subagent-driven (권장)」(writing-plans 의 권장)
- 테스트 지우기 승인 · 2026-12-09 · 「승인 — 표대로 지운다 (권장)」 · 계획의 「지울 · 줄일 확인의 표」 R1–R16(docs/testing.md 가 요구하는 승인)

## 판정

### docs/superpowers/plans/2026-12-09-drop-version-floors.md

- Ruling 1: T2 걸음 7 에서 test_python_floor.sh 의 R6 단언(F · G · J 등 표에 있는 것)이 T2 의 표 고침 때문에 붉으면 그 R6 단언을 T2 에서 미리 지워도 된다(R6 승인 범위 안). R6 밖 단언이 붉으면 멈춰 보고 — 표 밖 지우기 금지 — 틀리면 T4 와 경계만 어긋남(되돌릴 수 있음).
- Ruling 2: 리더 지시 「과제 경계마다 바꾼 파일을 코퍼스로 읽는 락까지 넓게 돈다」 — 구현자에게 바꾼 파일 이름을 tests 에서 grep 해 걸리는 테스트를 함께 돌리게 한다 — 계획의 「돌릴 테스트」 보다 넓다(리더 지시 우선) — 틀리면 시간만 든다.
- Ruling 3: T6 걸음 3(PR 본문의 표)은 PR 을 지휘자가 열므로 하지 않고, 결과 파일에 「PR 본문에 R1–R16 표를 실을 것 · 표와 달라진 것」 을 적는다 — 리더 지시(PR 은 지휘자) — 틀리면 지휘자가 PR 본문을 따로 채움.
- Ruling 4: T7 보고 파일은 리더가 준 `.../report/E6/ac-report.md` 에 쓴다(계획의 `impl-ac-report.md` 대신) — 리더 덧붙임 우선 — 틀리면 이름만 다름.
- Ruling 5: removed-tests.md 의 PR 번호는 `PR #<번호>` 자리표로 둔다(두 번째 커밋 없음) — 리더 지시 — 지휘자가 채움.
- Ruling 6: 테스트 실행은 TMPDIR 을 풀고(시스템 기본) 돌린다; 스크립트 · 보고 · 임시 파일만 지휘 tmp 폴더에 둔다 — 지휘 tmp 가 레포(.claude/) 안이라 git 밖 픽스처가 깨짐(거짓 RED) — 틀리면 시스템 tmp 에 테스트 잔재가 남을 뿐. 결과 파일에도 알린다.
- Ruling 7: plugins/spec-distill/README.md 의 P8 줄 삭제가 Task 2 커밋에 들어갔다(test_superpowers_presence.sh §6 이 그 README 를 읽어 강제) — Task 5 는 그 줄이 이미 없음을 확인만 — 같은 결과, 순서만 다름.
- Ruling 8: docs/removed-tests.md 244 줄(2026-12-05 항목의 「지금 지키는 것: … Case 1–8 · AC7」)은 고치지 않는다 — 기록은 덧붙이기만 하는 꼴이고, Task 6 의 R7 새 줄이 Case 6–8 · AC7 이 사라졌음을 남긴다(Task 6 에게 R7 줄에 그 옛 항목을 가리키게 함) — 틀리면 옛 줄의 가리킴이 낡은 채 남음.
- Ruling 9: (Task 4 Minor — A9 뒷 절반의 「실행할 수 없거나」 글자 단언) 남긴다 — 계획 A9 가 정했고 화면 글이 아니라 훅 자식 환경 변수(DEVBREW_PYTHON_IGNORED) 의 사유이며 옛 A9 의 사유 단언을 대신한 것 — 틀리면 글자 락 하나가 남음(최종 리뷰가 다시 봄)
- Ruling 10: 설계 AC12 · §2 가 정본 — 그 두 문장(「깔린 판이 19.0.0 보다 낮으면 qg 가 … 그대로 돌린다. 지휘자는 그 결과를 읽지 않으므로 비용만 든다 — quality-gates 를 19.0.0 이상으로 올린다.」)만 지운다. 같은 줄의 `--suite-lock` 다시 부르기(Non-goal) · 「두 플러그인을 함께 올린다 …」 는 둔다 — 계획이 빠뜨린 자리를 설계대로 메움 — 틀리면 README 한 줄 되살리기. 그 숫자를 무는 테스트 없음(R15 로 지움, git grep 0).
- Ruling 11: Task 6 판 올림은 origin/main(c87b0da71) 판에서 minor 한 번 — project-init 6.2.0→6.3.0 · quality-gates 19.5.0→19.6.0 · spec-distill 12.14.0→12.15.0. 이 브랜치엔 main 의 중간 CHANGELOG 항목이 없다 — 구현자는 main 을 합치지 않는다(Global Constraint). test_changelog_integrity 가 그 빈 판 때문에만 붉으면 「지휘자가 main 을 합치면 풀리는 것」 으로 보고하고, 다른 이유면 고친다 — 틀리면 지휘자 합치기 때 판을 다시 맞춤(계획도 머지 직전 재확인을 요구).
- Ruling 12: 최종 리뷰 Minor 1 · 2(removed-tests.md:343 R3 줄에 herdr-core 단언 넷 · :350 R11 줄 따옴표가 라벨 아님)는 고치는 agent 한 번으로 지금 고친다; Minor 3–8 은 그대로 둔다(리뷰어 처리표: 「그대로 둬도 됨」 · 기록만 · 계획이 「코드는 그대로」) — 기록 파일은 머지 뒤 다시 볼 계기가 없고 값이 싸다; 나머지는 동작 무관 · 방어 장치 더하기 금지 — 틀리면 정리 거리 몇 줄이 남음.
- Ruling 13: (최종 수정 재리뷰 Minor — removed-tests.md R3 줄의 「강도 칸」) 그대로 둔다 — 지운 테스트 기록은 지울 때의 사실(그때 있던 칸)을 적는 것이고 그 칸을 이 에픽이 지웠음이 같은 줄에 드러난다 — 틀리면 기록 한 구절이 낡아 보임.

## 구현 대조 — docs/superpowers/plans/2026-12-09-drop-version-floors.md

- 구현 대조: 경고 없음 (AC 16개 · 구현됨 16개 · 미룸 0개)
- 보고: AC 16개 중 구현됨 16 · 미룸 0 · 빠짐 0

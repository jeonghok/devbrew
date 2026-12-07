---
type: design
issues: [416, 417, 418]
follows: docs/superpowers/specs/2026-12-06-model-routing-design.md
---

# 모델 라우팅 후속 — 알림 없이 안 먹는 설정 · 출처 표시 · qg 오류 두 건

## 목차

- [의도와 이유](#의도와-이유) · [Goals](#goals) · [Non-goals](#non-goals) · [Anti-goals](#anti-goals) · [Constraints](#constraints)
- [Approaches](#approaches) · [설계](#설계) · [테스트할 자리](#테스트할-자리) · [Acceptance Criteria](#acceptance-criteria)
- [Files to Modify](#files-to-modify) · [빌더에게 남긴 것](#빌더에게-남긴-것) · [결정 기록](#결정-기록)

## 의도와 이유

PR #411(모델 라우팅)이 남긴 후속 이슈 셋(#416 · #417 · #418, 19 항목)을 닫는다. 정본은 그 설계문서의 `## 미룸` 표와 qg 2차 실행의 제안이다.

- **공통 결함**: 사용자가 적은 설정(등급 · `codex_profile`)이 알림 없이 안 먹거나, 출처 표시가 거짓을 말한다.
- **qg 쪽**: 차등 테스트가 맡아야 할 테스트를 순서에 따라 놓치고(#418-2), 링크로 실린 명령이 traceback 으로 죽는다(#418-1).
- **왜 지금**: 대시보드가 출처 라벨을 그대로 보일 예정이라(모델 라우팅 설계 §9) 거짓 라벨이 곧 화면에 드러난다. 차등 테스트의 맡지 않음은 회귀를 기준선 대조 없이 통과시킨다.

## Goals

1. 적은 설정이 안 먹는 모든 경우가 **지금의 규칙** 안으로 들어온다 (사용자 결정 D1):
   - 등급 키가 깨지면 멈춘다(rc 3).
   - `codex_profile` 이 깨지거나 안 먹으면 사유를 알리고 codex 는 막지 않는다.
2. 출처 라벨 · 출력 머리가 사실을 말한다.
3. 등급 모듈의 실패가 「값 없음」(rc 1)으로 새지 않는다 — 판이 어긋난 설치본 · 오타 · 홈 없음 포함.
4. qg 차등 테스트가 같은 폴더의 다른 테스트 순서와 상관없이 같은 판정을 낸다.
5. 이슈의 테스트 보강 항목을 양성 대조와 함께 둔다.

## Non-goals

- 모델 라우팅 설계의 다른 미룸 행(락의 틈 · 사용자 설정 파일을 열 수 없을 때의 테스트) — `docs/testing.md` 절차의 후속 테스트 정리 몫이다.
- `session_record.config_dir` · `conductor_status.private_roots` 의 홈 폴더 처리 — 둘 다 `user_settings_path` 를 거치지 않고 `Path.home()` 을 바로 부른다. 이슈 원문(「해결자 · 상태줄」) 밖이다(사용자 결정 D1.2).
- codex 프로필 파일의 **내용** 검사 — 있는지만 본다.
- `team_check` 를 shared 로 옮겨 qg 에서도 `check` 가 돌게 하는 일 — qg 에는 부르는 곳이 없다.

## Anti-goals

- 알림이 codex 실행이나 다른 키의 값 해결을 **막게** 되면 실패다(D1 은 막지 않는 쪽을 유지한다).
- 옛 codex 판(`config.toml` 의 `[profiles.<이름>]`)을 쓰는 사용자에게 「프로필이 없다」 는 거짓 경고가 가면 실패다.
- 부르는 쪽(skill · 러너 수십 자리)을 고쳐야만 출력 머리가 맞게 되면 실패다(D3).

## Constraints

- 공유 정본은 `shared/settings/` · `shared/test-selection/` · `shared/docreview/scripts/` 에 있고 두 플러그인 `scripts/` 에 심볼릭 링크로 실린다. 링크를 **풀지 않은** 경로가 플러그인을 가리킨다.
- `runner_common.sh` 는 `shared/codex/runner_common.sh` 의 사본이 두 플러그인에 있다(`# copy-of:` 머리). 세 벌을 함께 고친다.
- 판 올림: 두 PR 모두 qg 와 spec-distill 의 설치본을 바꾼다 — PR 마다 두 플러그인을 한 번씩 올리고 `CHANGELOG.md` 에 적는다. PR 2 는 PR 1 이 머지된 뒤 main 의 판에서 올린다(같은 판으로 올리면 조용히 합쳐진다).
- 사람에게 보이는 글은 `shared/style/plain-language.md` 를 따른다.
- 테스트는 `docs/testing.md` 를 따른다 — 새 단언은 망가뜨려 보기(양성 대조)를 함께 둔다.

## Approaches

### `codex_profile` 경고를 사람에게 보이는 길 (#417-2)

| | 방법 | 얻는 것 | 잃는 것 |
|---|---|---|---|
| **A (고름)** | 러너를 부르는 자리의 지침에 「러너 stderr 의 `codex_profile` 이 든 줄을 그대로 사용자에게 보인다」 한 줄. 문서 리뷰 세 자리는 공유 정본 `reviewing-document.md` 한 곳 | 고칠 곳이 적다. 있는 「사유 줄을 보인다」 규칙과 같은 꼴 | 모델이 지침을 빠뜨리면 알림이 사라진다 |
| B | 러너가 `codex.yaml` 의 `meta` 에 싣고 판정 · 게이트가 첫 줄에 보인다 | 기계적으로 보장된다 | 판정 · 게이트 코드 둘과 락을 더 고친다 |

A 를 골랐다(사용자 승인 D2) — 막지 않는 알림이라 장치를 들일 무게가 아니다.

### 출력 머리의 플러그인 이름 (#416-1)

| | 방법 | 얻는 것 | 잃는 것 |
|---|---|---|---|
| **A (고름)** | 실행한 스크립트 경로(풀지 않음)의 `scripts/` 위 폴더에서 `.claude-plugin/plugin.json` 의 `name` 을 읽는다. 못 읽으면 `[devbrew]` | 부르는 쪽 무수정. `team_layout.py` 가 형제를 찾는 방식과 같다 | 플러그인 루트 모양에 기댄다 |
| B | 출력 머리를 인자로 받는다 | 명시적이다 | 부르는 자리 전부를 고친다 |

A 를 골랐다(사용자 승인 D3).

### 차등 테스트의 불러 보기 (#418-2)

- **고름 — 어댑터가 `sys.path` 를 통째로 되돌리지 않고, 스스로 넣은 경로 한 줄만 뺀다.** 지금은 `sys.path` 를 통째로 되돌려, 앞 파일이 실은 공유 준비물의 부수효과(`scripts/` 를 경로에 넣음)가 사라진 채 캐시만 남는다. 실제 실행(`unittest discover`)은 모듈 캐시도 경로의 부수효과도 그대로 두므로 같은 문제가 없다 — 어댑터 쪽이 원인이고, 어댑터를 실제 실행과 같은 꼴로 맞춘다.
- 버림 — 파일마다 새로 생긴 모듈을 `sys.modules` 에서 지우기(처음 고른 길): 불러올 때 바깥 패키지에 한 번만 등록하는 모듈(예: prometheus Counter)을 둘째 파일이 다시 불러오다 실패해, 전엔 배정되던 파일이 「배정 안 됨」 이 된다(PR #425 의 qg 가 찾음 · 사용자 2026-12-08 「방식을 바꾼다」).
- 버림 — 테스트 쪽(준비물을 쓰는 6개 파일)에서 `scripts/` 를 각자 넣기: 어댑터가 다른 테스트에서 같은 일을 또 겪는다.
- 버림 — 파일마다 프로세스 하나: 느려지고, 되돌리기로 충분하다.

### qg 사본의 `team_layout.py check` (#418-1)

- **고름(내 판단)** — `team_check` 를 찾지 못하면 traceback 대신 사유 한 줄과 rc 3. 
- 버림 — `team_check` 를 qg 에도 싣기: 그 모듈의 의존(spec-distill 전용 모듈 여럿)이 함께 끌려온다.
- 버림 — qg 사본에서 하위 명령을 빼기: 링크 사본이라 플러그인마다 다르게 둘 수 없다.

## 있는 것 검토

찾아본 곳은 이 레포의 해결자 · 등급 모듈 · 러너 공용 함수 · 테스트 준비물과 파이썬 표준 라이브러리다. 바깥 도구는 찾지 않았다 — 고칠 것이 전부 이 레포의 글 · 종료 코드 · 갈래라서 바깥 후보가 맡을 자리가 없다.

| 후보 | 이 문서의 요구에 비춘 판정 | 쓰는가 |
|---|---|---|
| 해결자의 사용자 층 오류 채널(`_user_layer` → `user_errors` → `_say_or_stop`) | 머리말 없음 · 홈 없음(AC4 · AC7)을 「등급 키는 멈춤, 다른 키는 경고」 로 보내는 규칙이 이미 여기 있다 | 쓴다 — 새 오류는 이 채널로만 보낸다 |
| `team_layout.main` 의 「실행한 링크의 폴더(풀지 않음)」 길 | 출력 머리의 플러그인 이름(AC3)에 같은 길을 쓴다 | 쓴다 — 같은 길로 `scripts/` 위 폴더를 찾는다 |
| `runner_common.sh` 의 `codex_profile_name` | 러너 셋이 이미 함께 부르는 자리라 사유 줄(AC3)과 프로필 자리 확인(AC14)을 한 곳에 넣을 수 있다 | 쓴다 — 새 함수를 만들지 않고 이 함수를 넓힌다 |
| `test_codex_profile_arg.sh` 의 해결자를 뺀 설치본 사본 | 러너 셋 테스트 보강(AC11 · AC12)의 바탕 | 쓴다 — 같은 사본에 양성 짝을 더한다 |
| 표준 라이브러리 `tomllib` | 옛 프로필 칸 찾기(AC14)에 맞지만 파이썬 3.11 부터다. 이 기계의 python3 는 3.9.6 이라 없다(2026-12-07 확인) | 쓰지 않는다 — 줄 맞춤으로 찾는다 |

## 설계

### PR 나누기

- **PR 1 — #418 두 건** (`fix/qg-probe-team-check`): 보이는 동작은 `team_layout.py check` 의 사유 줄 하나뿐이다.
- **PR 2 — #416 + #417** (`fix/model-routing-followups`): 이 설계문서를 싣는다.

### §1 출력 머리와 rc 1 의 새는 출처 줄 (#416-1)

- `repo_defaults._say` 의 머리는 `[<플러그인 이름>]` 이다. 이름은 §설계 Approaches A 대로 한 번 구해 둔다.
- 등급 모듈은 같은 `_say` 를 쓰므로 함께 맞는다.
- `codex_profile_name`(runner_common.sh 세 벌)은 등급 모듈의 stderr 를 받아 두고, **문제가 있을 때만 한 줄**을 낸다(사용자 결정 D10):
  - rc 0(적었고 읽음) → 아무것도 내지 않는다. 출처 줄도 버린다.
  - rc 1(적지 않음) → 받아 둔 줄에서 출처 줄(`값의 출처:` 로 시작)을 뺀다. 남은 줄이 없으면 아무것도 내지 않는다. 남은 줄이 있으면(해결자가 레포 설정 파일을 읽지 못했다고 알렸다 — 기본 브랜치 없음 · 레포 설정 파일이 아직 기본 브랜치에 없음) 「`[<tag>] codex_profile 을 레포 설정에서 읽지 못했을 수 있어 -p 없이 돈다 — <남은 줄>`」 한 줄을 낸다(사용자 결정 D1.1).
  - 그 밖 → 「`[<tag>] codex_profile 을 읽지 못해 -p 없이 돈다 — <사유>`」 한 줄. 사유는 받아 둔 줄에서 머리(`[…] `)를 떼고 이은 것이다(여러 줄이면 ` · ` 로). 받아 둔 줄이 없으면 사유 자리에 rc 를 적는다.
  - 그래서 사람에게 보일 줄은 모두 `codex_profile` 낱말을 싣는다(§6). 머리(`[…] `)를 떼는 규칙은 위 둘째 · 셋째 갈래에 같다.

### §2 사용자 설정 파일 (#416-2 · #416-5)

- **머리말 없음** (#416-2): 사용자 층도 레포 층처럼 `머리말이 없다` 오류를 낸다. 단, **빈 파일**은 「파일 없음」 과 같이 본다(내 판단 — 만들어만 둔 파일에 오류를 내지 않는다). 빈 파일은 내용이 공백 문자(빈 줄 · 스페이스 · 탭)뿐인 파일이다 — 0바이트와 줄바꿈 하나뿐인 파일이 모두 든다. 그 오류는 사용자 층의 다른 오류와 같은 규칙을 탄다 — 등급 키 · `codex_profile` 을 물으면 멈추고, 다른 키를 물으면 경고 줄.
- **홈 없음** (#416-5): `user_settings_path` 가 홈을 찾지 못하면(`Path.home()` 의 `RuntimeError` · `KeyError`) `SettingsError(where="user")` 를 던진다 — 글: 「홈 폴더를 찾지 못해 사용자 설정 파일을 읽지 못했다 — `CLAUDE_CONFIG_DIR` 을 정한다」. `read_user_file` 은 이를 그대로 올리고 `_user_layer` 가 사용자 층 오류로 받는다. 같은 규칙을 탄다.
- `user_settings_path` 를 부르는 다른 자리도 이 예외를 받는다(이슈 원문 「해결자 · 상태줄」 — D11):
  - 상태줄(`plugins/spec-distill/scripts/control_plane.py` 의 `user_settings_stamp`): `SettingsError` 를 잡아 「파일 없음」 과 같은 표지를 돌려준다. 상태줄의 나머지는 정상으로 그린다.
  - `user_settings_path` 를 부르는 자리는 해결자와 상태줄 둘뿐이다(2026-12-07 `git grep user_settings_path` 로 확인). 빌더가 그 밖의 호출을 찾으면 같은 꼴(`SettingsError` 를 잡아 「파일 없음」 표지)로 고친다.
  - `Path.home()` 을 바로 부르는 자리(`session_record.config_dir` · `conductor_status.private_roots`)는 고치지 않는다 — Non-goals(사용자 결정 D1.2).

### §3 출처 라벨 (#416-3)

- 레포 밖에서 기본값의 출처 라벨은 `기본값(git 레포 밖)` 이다.
- 레포 안 · 기본 브랜치 없음의 라벨 `기본값(기본 브랜치 없음 — 설정 파일 못 읽음)` 은 그대로다.

### §4 등급 모듈 정리 (#416-4 · 6 · 7 · 8 · 9)

- **중복 제거** (#416-4): 레포 안팎을 가르는 해결 함수를 `repo_defaults` 에 공개 이름으로 하나 두고, `repo_defaults.main` 의 `get` 과 `model_tier` 가 함께 쓴다. `tier_values` 가 내는 `SettingsError` 의 `where` 는 실제 층을 따른다(레포 · 로드맵 오류가 있으면 `repo`, 사용자 층 오류뿐이면 `user`). 동작(값 · rc · 줄)은 바꾸지 않는다.
- **파서도 rc 3 안으로** (#416-6): 파서 만들기를 rc 3 갈래 안에 넣는다. argparse 의 사용법 오류(`SystemExit(2)`)는 그대로 2 다.
- **이름을 바로 가져온다** (#416-6 · 7, 내 판단 D9): 등급 모듈이 쓰는 해결자의 이름(`TIER_NAMES` · `CODEX_PROFILE_KEY` · 레포 안팎 해결 함수 · `_say` 등)을 `from repo_defaults import …` 로 불러올 때 가져온다. 이름이 빠진 옛 판 해결자는 `AttributeError` 가 아니라 `ImportError` 가 되어 「다시 설치」 갈래로 간다. 해결자 코드의 오타(`SyntaxError` · `NameError` 등)는 「내부 오류」 갈래다.
- **싣기 실패의 글** (#416-7 · 9):
  - 해결자 파일이 없거나 이름을 못 가져올 때(`ModuleNotFoundError` · `ImportError`): 「모델 설정을 읽는 파일이 설치본에 없다(<예외>) — 플러그인을 다시 설치하면 고쳐진다」.
  - 그 밖: 「내부 오류로 판정하지 못했다(<예외>) — 이 줄을 그대로 알린다」.
  - rc 는 둘 다 3. 머리는 §1 의 플러그인 이름.
  - 그 이름을 구하는 함수는 해결자 밖에 둔다 — 해결자를 싣지 못한 바로 이 갈래에서도 써야 하기 때문이다. 자리는 표준 라이브러리만 쓰는 새 모듈 `shared/settings/plugin_tag.py`(두 플러그인 `scripts/` 에 링크)다. 해결자 · 등급 모듈 · `team_layout` 이 함께 쓴다. 「빌더에게 남긴 것」 의 「해결자 모듈 안이 기본」 은 이 문장이 대신한다.
- **모듈로 불러 쓸 때** (#416-8): 해결자 실패는 그대로 올라간다 — 테스트로 묶는다.

### §5 codex 러너 (#417-1 · 3 · 4)

- **문서 비평 러너** (#417-1): `run_artifact_codex_reviewer.sh` 가 `runner_common.sh` 를 싣지 못하면 「`[quality-gates artifact] codex_profile 을 읽지 못해 -p 없이 돈다 — runner_common 없음`」 을 낸다. 꼴은 §1 의 사유 줄과 같다.
- **프로필 자리 확인** (#417-3, 사용자 결정 D8 — 새 자리만 인정): `codex_profile_name` 이 이름을 읽은 뒤 codex 설정 폴더(`CODEX_HOME`, 없으면 홈의 `.codex`)를 본다. 차례대로 첫째로 맞는 갈래 하나만 탄다.
  1. **같은 이름의 옛 표가 있다** — `<폴더>/config.toml` 에 `[profiles.<이름>]` 표가 있다. 지금 codex(0.174 재현)는 이때 `-p <이름>` 을 거부하고 실행 자체가 실패한다. `-p` 를 빼면 돈다. 그래서 **`-p` 를 빼고**(codex 는 돈다) 알린다: 「`[<tag>] codex_profile <이름> 이 config.toml 의 옛 칸에 있어 -p 없이 돈다 — codex 를 <이름>.config.toml 을 읽는 판(0.172 이상)으로 올리고, 설정을 <폴더>/<이름>.config.toml 로 옮긴 뒤 옛 칸을 지운다`」. 판 조건을 함께 적는 것은 옛 판 codex 사용자가 옮기기만 하면 프로필이 아예 안 먹기 때문이다.
  2. **새 자리 파일이 없다** — `<폴더>/<이름>.config.toml` 이 없다. codex 는 알림 없이 기본 설정으로 돈다(실측 rc 0). **`-p` 는 넘기고** 알린다: 「`[<tag>] codex_profile <이름> 이 codex 설정에 없어 codex 기본 설정으로 돈다 — <폴더>/<이름>.config.toml 을 만든다`」.
  3. 그 밖 — 알림 없이 `-p` 를 넘긴다.
  - 옛 codex 판(새 자리를 모르는 판)을 쓰는 사용자는 1 에서 프로필이 빠지지만 알림을 본다 — 받아들인 비용이다(D8).
  - 맨 위 `profile = "<아무 이름>"` 줄은 갈래 1 로 보지 않는다(사용자 결정 D12). codex 0.174 는 `-p` 가 있든 없든 그 줄을 거부하고, 고칠 방법을 자기 오류에 적는다 — `-p` 를 빼도 살릴 수 없으므로 「-p 없이 돈다」 알림은 거짓이 된다. 러너는 이 줄을 보지 않고 2 · 3 의 규칙대로 간다.
  - 다른 이름의 옛 표(`[profiles.<다른 이름>]`)는 영향이 없다 — codex 0.174 는 `-p <이름>` 을 받아 돈다(2026-12-07 실측).
  - 폴더를 정하지 못하면(홈도 `CODEX_HOME` 도 없음) 확인을 건너뛰고 `-p` 를 넘긴다.
  - 옛 칸을 찾는 정밀도(TOML 을 파싱할지 줄 맞춤으로 볼지)는 빌더 몫이다. 이름은 값 검사로 영문 · 숫자 · `-` · `_` 만이라 정규식에 그대로 넣어도 안전하다.
- **값 검사** (#417-4): `codex_profile` 의 첫 글자는 영문 글자 · 숫자다(`[A-Za-z0-9][A-Za-z0-9_-]{0,63}`). 거절 사유 글에 「첫 글자는 영문 글자 · 숫자」 를 더한다. 모델 라우팅 설계 §3 의 값 검사 문장과 두 README 의 `codex_profile` 행을 함께 고친다.

### §6 경고를 보이는 지침 (#417-2)

- 러너 stderr 의 `codex_profile` 이 든 줄(§1 · §5 의 줄이 모두 이 낱말을 싣고, 정상일 때는 그런 줄이 없다)을 그대로 사용자에게 보인다는 문장을 둔다:
  - `plugins/quality-gates/skills/quality-pipeline/SKILL.md` 의 codex 걸음
  - `plugins/quality-gates/skills/artifact-critique/SKILL.md` 의 codex 걸음
  - `shared/docreview/references/reviewing-document.md` 의 4단계(문서 리뷰 세 자리가 이 정본을 따른다 — 세 SKILL 의 펜스가 이 정본을 가리키는지 빌더가 확인한다)

### §7 qg 오류 두 건 (#418)

- **불러 보기** (#418-2): `UT_PROBE` 가 파일을 불러 본 뒤 `sys.path` 를 통째로 되돌리지 않고, 스스로 앞에 넣은 경로 한 줄만 뺀다. 불러온 모듈이 넣은 경로와 모듈 캐시는 그대로 둔다.
- **`team_layout.py check`** (#418-1): `team_check` 를 가져오다 `ModuleNotFoundError`(이름이 `team_check`)면 「`[<플러그인 이름>] 이 플러그인에는 check 명령이 없다 — spec-distill 의 scripts/team_layout.py check 로 부른다`」 와 rc 3. 다른 import 오류는 지금처럼 올라간다.
  - 플러그인 이름은 §4 의 `plugin_tag.py` 에서 얻는다. 그 모듈은 **PR 1 이 만든다**(두 플러그인 링크 포함) — PR 2 의 §1 · §4 는 그것을 쓴다. `team_layout` 은 `plugin_tag` 를 맨 위에서 가져오되 없으면 `None` 으로 두고(`try` · `except ImportError`), 그때 사유 줄의 이름 자리는 `devbrew` 다 — 레포의 설치본 대역 검사(`test_copy_of_contract.sh`)는 모듈을 불러 보기만 하고 `main` 을 돌리지 않으므로, `main` 안의 import 는 그 검사에 보이지 않는다(PR #425 qg 고침). `plugin_tag` 는 레포의 다른 모듈을 가져오지 않으므로 import 가 돌지 않는다.

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `run-test-selection.sh` 배정 | 공유 준비물을 쓰는 두 파일을 한 폴더에서 함께 배정하면 둘 다 unittest 가 맡는다 · 양성 대조: 되돌리기를 빼면 둘째가 맡지 않음 | 캐시 부수효과 소실을 잡는다 · 준비물 아닌 다른 전역 상태 누수는 못 잡는다 | `plugins/quality-gates/tests/test_run_test_selection.sh` |
| qg 사본 `team_layout.py check` | rc 3 · 사유 줄 · traceback 없음 · spec-distill 사본은 지금처럼 검사로 간다 | 사본 차이로 인한 죽음을 잡는다 | `plugins/spec-distill/tests/test_team_layout.py` 또는 qg 셸 테스트(빌더 판단) |
| `repo_defaults.py get` · `model_tier.py` 출력 머리 | qg 링크로 돌리면 `[quality-gates]`, spec-distill 링크면 `[spec-distill]`, 정본 자리면 `[devbrew]` | 박아 둔 이름을 잡는다 | `test_repo_defaults.py` · `test_model_tier.py` |
| `codex_profile_name` | 적지 않음(알림 없음) · 적었고 정상이면 stderr 가 비었다 · 적지 않음 + 기본 브랜치 없음이면 `codex_profile` 과 그 알림이 **한 줄**에 있고 출처 줄은 없다 · 깨졌으면 `codex_profile` 과 사유(예: 「머리말이 없다」)가 **한 줄**에 있다 | 새는 줄 · 빠지는 사유 · 묻히는 레포 설정 알림을 잡는다 | `test_codex_profile_arg.sh` |
| 사용자 설정 머리말 없음 · 빈 파일 · 홈 없음 | 등급 키 rc 3 + 사유 · 다른 키는 값 + 경고 · 빈 파일은 오류 없음 | 소리 없는 기본값을 잡는다 | `test_repo_defaults.py` · `test_model_tier.py` |
| 레포 밖 출처 라벨 | `기본값(git 레포 밖)` | 거짓 라벨을 잡는다 | `test_repo_defaults.py` |
| 등급 모듈 싣기 실패 (#416-6 · 7 · 10 · 11) | 복사한 설치본 셋 — 해결자 없음 → 「다시 설치」 rc 3 · 이름 빠진 옛 판 해결자 → rc 3 · 해결자가 내부 오류 → 「내부 오류」 rc 3 · 양성 짝: 형제를 다 갖춘 같은 복사본은 rc 1 | 비공개 이름에 묶이지 않는다(복사본의 형제 파일을 바꾼다) | `test_model_tier.py` |
| 모듈로 불러 쓸 때 (#416-8) | 해결자 실패가 그대로 올라간다 | | `test_model_tier.py` |
| qg 리뷰어 모델 알림 줄 (#416-12) | 설치가 깨진 복사본에서 알림 줄에 「다시 설치」 사유가 실린다 · 양성 짝: 형제를 다 갖춘 같은 복사본의 알림 줄에는 모델 이름이 있고 「다시 설치」 가 없다 | 깨진 설치가 알림 줄에서 사라지는 것을 잡는다 | `shared/tests/test_model_tier_sites.sh` |
| 러너 셋 (#416-13 · #417-1) | 해결자만 뺀 사본 — 양성 짝(같은 사본에 해결자가 있으면 `-p` 가 실린다)과 「다시 설치」 안내가 러너 stderr 까지 온다 · 문서 비평 러너는 runner_common 없음 사유를 낸다 | | `test_codex_profile_arg.sh` |
| 프로필 자리 | 같은 이름의 옛 표(`[profiles.<이름>]`) 있음 → 알림 + `-p` 없음(새 자리 파일이 함께 있어도) · 새 자리 파일 없음 → 알림 + `-p` 유지 · 새 자리 파일만 → 알림 없음 + `-p` · 다른 이름의 옛 표 → 영향 없음 · 맨 위 `profile = "<이름>"` 줄 + 새 자리 파일 → 알림 없음 + `-p`(갈래 1 이 아니다) | 실행 실패를 부르는 `-p` 를 잡는다 · codex 의 실제 거부는 못 잡는다(가짜 codex) | `test_codex_profile_arg.sh` |
| 홈 없음 — 상태줄 | `user_settings_stamp` 가 예외 없이 표지를 돌려준다 | | `control_plane` 테스트(빌더가 고른다) |
| 값 검사 | `-c` · `_x` 거절, `a-b_1` 받음 | | `test_repo_defaults.py` |
| 지침 문장 (#417-2) | 세 자리에 「`codex_profile` 이 든 줄을 그대로 보인다」 의 뜻 낱말 | 글이 지워지면 잡는다 · 모델이 따르는지는 못 잡는다 | 빌더가 있는 문서 락 파일에 더한다 |

## Acceptance Criteria

- **AC1** — 같은 폴더의 공유 준비물 사용 테스트 둘을 한 번에 배정하면 둘 다 unittest 가 맡는다 (#418-2).
- **AC2** — qg 사본의 `team_layout.py check` 는 traceback 없이 사유 한 줄과 rc 3 으로 끝난다 (#418-1).
- **AC3** — 해결자 · 등급 모듈의 출력 머리는 실행한 플러그인 이름이다. `codex_profile_name` 은 적었고 읽었거나, 적지 않았고 해결자의 알림도 없으면 stderr 에 아무것도 내지 않는다. 적지 않음(rc 1)인데 해결자가 레포 설정 파일을 읽지 못했다고 알렸거나, 설정을 못 읽으면 사유를 실은 한 줄을 낸다 (#416-1 · D10 · D1.1).
- **AC4** — 머리말 없는 사용자 설정 파일은 등급 키 · `codex_profile` 을 물으면 rc 3 과 사유, 다른 키는 값과 경고. 빈 파일은 오류가 아니다 (#416-2).
- **AC5** — 레포 밖 기본값의 출처 라벨은 `기본값(git 레포 밖)` 이다 (#416-3).
- **AC6** — 등급 모듈의 레포 밖 갈래가 해결자의 공개 함수 하나를 쓰고, `tier_values` 예외의 `where` 가 실제 층을 따른다. 기존 테스트의 값 · rc · 줄은 그대로다 (#416-4).
- **AC7** — 홈도 `CLAUDE_CONFIG_DIR` 도 없으면 해결자는 사용자 층 오류로 알리고 예외로 죽지 않는다. 상태줄은 정상 줄을 그린다 (#416-5 · D1.2).
- **AC8** — 이름이 빠진 옛 판 해결자 옆의 등급 모듈은 rc 3 과 「다시 설치」 글을 낸다 (#416-6 · D9).
- **AC9** — 해결자를 싣지 못할 때의 글은 §4 대로 두 갈래다 (#416-7 · 9).
- **AC10** — 모듈로 불러 쓸 때 해결자 실패가 올라간다는 테스트가 있다 (#416-8).
- **AC11** — 테스트 보강 넷(#416-10 · 11 · 12 · 13)이 §테스트할 자리 대로 있고 각각 양성 대조를 가진다.
- **AC12** — 문서 비평 러너가 runner_common 을 싣지 못하면 사유 줄을 낸다 (#417-1).
- **AC13** — 세 자리 지침에 러너의 `codex_profile` 줄을 그대로 보인다는 문장이 있다 (#417-2).
- **AC14** — `config.toml` 에 그 이름의 옛 표(`[profiles.<이름>]`)가 있으면 알림과 함께 `-p` 를 빼고, 새 자리 파일이 없으면 알림과 함께 `-p` 를 넘기고, 새 자리 파일만 있으면 알림 없이 `-p` 를 넘긴다 (#417-3 · D8 · D12).
- **AC15** — `-` 로 시작하는 `codex_profile` 은 거절된다. 설계 §3 · 두 README 의 값 설명이 첫 글자 규칙을 싣는다 (#417-4).
- **AC16** — 두 PR 모두 qg · spec-distill 판을 올리고 `CHANGELOG.md` 에 적는다.

## Files to Modify

- PR 1: `shared/test-selection/run-test-selection.sh` · `shared/settings/team_layout.py` · 새 `shared/settings/plugin_tag.py` 와 두 플러그인 `scripts/plugin_tag.py` 링크 · `plugins/spec-distill/scripts/control_plane.py` 의 `CODE_STAMP_FILES`(상태 계산이 싣는 모듈 목록 — `team_layout` 이 `plugin_tag` 를 싣는다) · `plugins/quality-gates/tests/test_run_test_selection.sh` · team_layout 테스트 · 두 `plugin.json` · 두 `CHANGELOG.md`
- PR 2:
  - `shared/settings/repo_defaults.py` · `shared/settings/model_tier.py`
  - `shared/codex/runner_common.sh` + 두 플러그인 사본
  - `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh`
  - `plugins/spec-distill/scripts/control_plane.py`
  - 지침 세 자리(§6)
  - `docs/superpowers/specs/2026-12-06-model-routing-design.md` §3 · 두 README
  - 테스트(§테스트할 자리) · 두 `plugin.json` · 두 `CHANGELOG.md`
  - 이 설계문서 · 모델 라우팅 설계 `## 미룸` 표의 해당 행 「받는 곳」 칸

## 빌더에게 남긴 것

- 레포 안팎 해결 함수의 이름과 `tier_values` 를 남길지 · 지울지(테스트만 쓴다).
- 기존 테스트 가운데 `[spec-distill] ` 머리를 qg 실행에서 기대하던 단언의 갱신.
- 지침 문장을 무는 락의 자리.

## 결정 기록

| # | 결정 | 누가 |
|---|---|---|
| D1 | 적은 설정이 안 먹을 때: 등급 키는 멈춤, `codex_profile` 은 알리고 진행 — 알림 없던 경우를 이 규칙에 넣는다 | 사용자 (2026-12-07) |
| D2 | #417-2 는 지침 한 줄(A) | 사용자 (2026-12-07) |
| D3 | 출력 머리는 실행 경로에서 플러그인 이름을 읽는다(A) | 사용자 (2026-12-07) |
| D4 | PR 둘로 나눈다(#418 · #416+#417) | 사용자 (2026-12-07, 첫 제안에 이의 없음) |
| D5 | §2 의 빈 사용자 설정 파일은 오류가 아니다 | 내 판단 |
| D6 | #418-1 은 사유 줄 + rc 3 | 내 판단 |
| D7 | #418-2 는 어댑터가 스스로 넣은 경로만 빼기(모듈 캐시 · 다른 경로는 둔다) | 내 판단(재현으로 원인 확정) → 처음의 「`sys.modules` 되돌리기」 를 qg 지적으로 바꿈: 사용자 (2026-12-08) |
| D8 | #417-3 은 새 자리만 인정 — 옛 칸이 있으면 알리고 `-p` 를 뺀다, 새 자리 파일이 없으면 알리고 `-p` 를 넘긴다. (처음 제시한 「둘 다 없을 때만 알림」 은 빌더 점검이 codex 0.174 의 옛 칸 거부를 찾아 다시 물었다) | 사용자 (2026-12-07) |
| D9 | 등급 모듈은 해결자의 이름을 불러올 때 가져온다 — 옛 판은 「다시 설치」, 오타는 「내부 오류」 | 내 판단 |
| D10 | 러너는 문제가 있을 때만 사유를 실은 한 줄을 내고, 정상일 때는 출처 줄도 내지 않는다 | 사용자 (2026-12-07) |
| D11 | 홈 없음은 상태줄(`control_plane.py`)까지 범위에 넣는다 — 이슈 원문이 「해결자 · 상태줄」 | 내 판단 |
| D12 | §5 갈래 1 은 같은 이름의 옛 표만 — 맨 위 `profile =` 줄은 codex 가 `-p` 와 상관없이 거부하므로 codex 오류에 맡긴다(계획 작성 중 codex 0.174 실측) | 사용자 (2026-12-07) |
- D1.1 · r1 · adopt · 24eed274#r1.1 · "고친다(채택) — 설정 못 읽음 알림은 살림" — codex 러너가 '설정 없음' 결과(종료 코드 1)일 때 해결자의 줄을 모두 버리기로 해서, 사용자가 codex_profile 을 적었는데도 레포 설정 파일을 못 읽은 경우가 알림 없이 묻힌다.
- D1.2 · r1 · adopt · ac0d7bfd#r1.1 · "고친다(채택) — 지휘자 상태도 뺌" — 홈 폴더를 못 찾는 경우를 고칠 범위가 고르지 않다. 이슈에도 결정 기록에도 없는 지휘자 상태(conductor_status)는 넣고, 같은 홈 폴더 처리를 하는 session_record 는 '이슈 범위 밖'이라며 뺐다.
- docreview 계수 — spec-distill-59ec298a/2026-12-07-model-routing-followups-desig-4bbeb70ac81abc10 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-07-model-routing-followups-desig-4bbeb70ac81abc10 r2: advice_new=3 · advice_repeat=1 · mc_preexisting_new=0

### Deferred to plan

| 6963cc41#r1.1 | 다른 이름의 옛 프로필 칸이 config.toml 에 있을 때 codex 가 -p 를 그대로 받아 주는지는 문서에 근거가 없다. 그런데 테스트 표는 '영향 없음'을 기대 동작으로 잡고 있다. |
- D2.3 · r2 · adopt · 5b2b32f2#r2.1 · "현재 변경 유지(채택) — 있는 것 검토 절 둠" — finding 없이 바뀜: 있는 것 검토 (added)

| # | 항목 |
|---|---|
| 1cdda836#r2.1 | 참고(handoff_incomplete) #files-to-modify — PR 1 이 플러그인 이름 모듈을 새로 만든다고 해 놓고 파일 목록에는 그 모듈도, 두 플러그인 링크도, 상태줄 코드 지문 목록 수정도 없습니다. 이대로면 PR 1 에서 기존 지문 락이 깨집니다. — 고치면: PR 1 줄에 `shared/settings/plugin_tag.py` 와 두 플러그인 `scripts/plugin_tag.py` 링크, `plugins/spec-distill/scripts/control_plane.py` 의 CODE_STAMP_FILES 에 plugin_tag.py 를 더하는 일을 적는다. |
| 3bef992b#r2.1 | 참고(ambiguity) #빌더에게-남긴-것 — 빌더에게 남긴 목록이 아직 「플러그인 이름 함수의 자리는 해결자 모듈 안이 기본」이라고 하는데, 설계 본문은 이미 새 모듈로 정했습니다. 두 문장이 서로 반대입니다. — 고치면: 그 줄을 지운다. 남길 게 있다면 c2 의 「해결자가 plugin_tag 를 가져오는 꼴(맨 위 + 복사 목록 갱신, 또는 실패 시 `[devbrew]`)」 같은 실제로 열린 결정으로 바꾼다. |
| d1e88bad#r2.1 | 참고(testing) #테스트할-자리 — 수용 기준은 테스트 보강 넷이 각각 양성 대조를 가진다고 하는데, qg 리뷰어 모델 알림 줄 행(#416-12)에는 양성 대조가 적혀 있지 않습니다. — 고치면: 그 행의 확인할 동작에 양성 짝을 더한다. 예: 형제를 다 갖춘 같은 복사본에서는 알림 줄에 「다시 설치」가 없다. 잡는 것 칸도 채운다. |

---
name: artifact-critique
description: >
  Critique → revise → re-critique loop for one or more NON-CODE artifacts
  (doc / spec / plan / config / prose). Called as `/quality-gates:artifact-critique <path>` (more paths
  allowed, `--findings-only` for read-only) or on a natural-language critique intent ("이 설계문서 비평해줘").
  Critics (model picked by the tier module, strong floor; count chosen by the user, default 1) + adversarial (+ optional codex
  co-reviewer, which can write only in a throwaway copy) review; the orchestrator fixes and commits each round, or a read-only
  findings-only pass reports findings without editing. Bounded by max-rounds (the user opens more
  rounds at the cap) + stagnation. Not a code gate — code targets route to
  /quality-gates:quality-pipeline (one pipeline, one verdict).
metadata:
  cost_class: variable
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" quality-gates artifact-critique)
---

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" quality-gates artifact-critique`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽는다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — quality-gates 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 아래 의존 확인 펜스로 간다 |
| `[devbrew-entry] error …` | `[quality-gates] artifact-critique 사전 검사 실패 — <reason= 값>.` 을 내고 멈춘다 |
| `[shell command execution disabled by policy]` | `[quality-gates] artifact-critique 사전 검사 불가(정책) — disableSkillShellExecution 이 사전 검사를 막았다.` 를 내고 멈춘다 |
| 감시줄 없음 · 그 밖 | `[quality-gates] artifact-critique 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패 · 출력 소실).` 을 내고 멈춘다 |

의존 확인 — 아래 펜스를 Bash 로 한 번 돌린다.

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$QG/scripts/check_deps.py" entry --plugin-root "$QG" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 아래 절차로 간다 — `project_dir` 는 E2 가 정한다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다 |
| 그 밖 | `[quality-gates] artifact-critique 의존 확인 실패 — 필요한 프로그램을 확인하지 못했다(rc <값>).` 와 펜스 출력을 내고 멈춘다 |

# Artifact Critique (`/quality-gates:artifact-critique`)

비-코드 산출물 하나 이상을 대상으로 **비평 → 수정 → 재비평**을 자율 반복한다(「고치며 돌기」). 판정은
산문이 아니라 결정론 헬퍼(§10 스키마 위 순수 함수)가 내리고, 리뷰어는 산출물을 고치지 못한다
— 비평자와 반박자는 read-only 이고 codex 는 버릴 복사본에서만 쓴다. 수정·커밋은 이 오케스트레이터(writer)만 한다 (Law 2). 라운드마다 git 커밋으로 버저닝.
「지적만 받기」(`--findings-only`)는 대상마다 한 라운드 비평만 받아 보고하고 편집 · 커밋을 하지 않는다.

## kill switch

**보안 컨트롤** — 아래 스위치는 취향 설정이 아니다; 약화하는 PR은 보안 리뷰 대상이다.

- `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` — codex 만 부르지 않는다(`codex_review.py start` 가 읽는다). 등급 모듈로 모델을 고르는(센 바닥) 비평자만으로 비평한다.
- `DEVBREW_QUALITY_GATES_DISABLE_WEB=1` — codex 의 웹 검색만 끈다. `codex_review.py` 가 읽는다.
- `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` — codex 의 첫 글이 바뀐다. 테스트와 재현 코드를 돌리지 말라고 알리고 쓸 자리를 주지 않을 뿐, 실행은 막지 못한다.

## 진입 게이트 (파일 손대기 전)

모든 스크립트는 `${CLAUDE_PLUGIN_ROOT}/scripts/` 하위다 — 아래에 이름만 적힌 스크립트는 이 경로의 것을
실행한다. 이 경로가 절대 경로로 보이지 않으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고한다. 아래 단계를
**순서대로** 실행한다.

### E1 — 대상 해석 + 코드/비-코드 분류 + 모드

이 skill 의 인자로 받은 경로가 대상이다. 경로가 여럿이면(대상이 여럿) 전부 대상이다. NL 진입이면
대화/컨텍스트에서 대상 경로를 해석한다. 대상마다:

```
classify_artifact_target.py <path>
```

- `classification: code` → 그 대상만 빼고 알린다(남은 대상이 0 이면 **종료**). 비-코드 전용 skill 이라 코드는 자율 커밋 루프에 넣지 않는다:
  `> [quality-gates] '<path>'는 코드 파일로 보여 대상에서 뺐다 — 코드 리뷰는 /quality-gates:quality-pipeline 으로 실행하세요.`
- `classification: non_code` → 진행.
- `classification: ambiguous` → E3 *이전에* `AskUserQuestion`으로 확인: *"이 파일(`<path>`)을 산출물로 비평할까요? (코드라면 /quality-gates:quality-pipeline 을 쓰세요.)"* — **예** 확인 없이 자율 루프 진입 금지. "아니오"면 그 대상을 뺀다(남은 대상이 0 이면 종료).

모드를 정한다 — 모드는 실행 전체에 하나다. 인자에 `--findings-only` 가 있거나 요청이 고치지 말고 지적만 원하면
「지적만 받기」(대상마다 한 라운드 비평만 받아 보고하고 편집 · 커밋을 하지 않는다), 아니면 「고치며 돌기」(라운드마다
고치고 커밋한다). `--findings-only` 는 대상 경로가 아니다. 같은 파일을 두 번 적었으면(`a.md` · `./a.md` · 절대 경로)
E2c 가 `canonical` 로 하나로 합친다. 경로 어디에든 symlink 가 있는 대상은 E2c 가 거절한다 — 링크가 가리키는 원본 경로를 적는다.

### E2 — 브랜치 안전 (project_dir 좌표 freeze)

```
artifact_branch_guard.sh
```

출력의 `project_dir:`를 이번 파이프라인의 **frozen 좌표**로 삼는다(이후 재계산 금지).
「지적만 받기」는 E2 의 `project_dir:` 만 쓰고 `branch_ok` · E2b 를 요구하지 않는다(커밋하지 않는다) — 곧장 E2c 로 간다.
「고치며 돌기」에서 `branch_ok: false`면 아래 안내 줄을 내고 멈춘다(E2b 끝의 「멈출 때의 선택」):
- `reason: detached_head` → `> [quality-gates] detached HEAD — 커밋 대상 브랜치가 없습니다. 브랜치를 체크아웃한 뒤 재실행하세요.`
- `reason: on_default_or_protected_branch` → `> [quality-gates] 현재 '<branch>'는 기본/보호 브랜치입니다. 자율 커밋을 막습니다 — feature/fix 브랜치에서 재실행하세요.`

`branch_ok: true`이고 출력에 `warn: default_branch_unverified`가 있으면(origin/HEAD 미설정 —
repo의 default를 authoritative하게 결정 못 함) 진행하되 loud advisory를 표시한다: `> [quality-gates]
origin/HEAD 미설정 — '<branch>'가 보호 기본 브랜치가 아님을 확인하세요(heuristic 통과·미검증).`

### E2b — 대상 HEAD-tracked + clean 전제

「고치며 돌기」에서만, 대상마다:

```
artifact_change_signal.sh <path>
```

`tracked:`와 `changed:` 두 줄을 **모두** 읽는다(순서대로 판정):
- `tracked: false` → 안내 줄을 내고 **멈춘다**: `> [quality-gates] '<path>'가 아직 커밋되지 않은(untracked) 파일입니다. 먼저 git add+커밋한 뒤 재실행하세요(라운드별 커밋은 HEAD-tracked 기준선 대비 diff을 커밋합니다).` (`git diff --quiet HEAD`는 untracked 경로를 보지 못해 `changed: false`로 오독될 수 있으므로 — E2b는 `tracked:`를 먼저 판정해 이 오독을 구조적으로 차단한다.)
- `tracked: true` AND `changed: true`(HEAD 대비 uncommitted 변경 존재) → 안내 줄을 내고 **멈춘다**: `> [quality-gates] '<path>'에 커밋되지 않은 변경이 있습니다. 먼저 커밋/stash 후 재실행하세요(라운드별 커밋 무결성 — pre-existing 변경이 라운드-1 커밋에 섞이지 않도록).`
- `tracked: true` AND `changed: false` → 진행.

**멈출 때의 선택** — E2 와 모든 대상의 E2b 를 먼저 끝까지 돌려 멈춘 이유를 모은 뒤(안내 줄은 대상마다 낸다), 질문은
한 번만 한다. 멈춘 대상이 여럿이어도 질문은 하나이고, 질문 글에 멈춘 대상과 이유를 대상마다 나열한다. `AskUserQuestion`:
*"고치며 돌 수 없다 — <멈춘 대상과 이유 목록>. 어떻게 할까요?"* — 옵션:
**지적만 받기로 진행**(실행 전체를 「지적만 받기」로 바꾼다 — 모드는 실행에 하나라 모든 대상이 편집 · 커밋 없이 한 라운드
지적만 받는다. 모드를 바꾸고 E2c 로 간다) /
**그 대상만 빼고 진행**(E2b 에서 멈춘 대상만 빼고 나머지는 「고치며 돌기」로 E2c 로 간다 — E2 에서 멈췄거나 빼면 남는
대상이 0 이면 이 선택지를 내지 않는다) /
**멈추기**(여기서 끝낸다).

### E2c — 대상 경로 인가 (canonical freeze; 리뷰어 read 前)

산출물을 **읽기 전에** 대상 경로를 인가하고 canonical을 freeze한다 — critic/codex가
symlink을 따라 project_dir 밖 파일을 읽어(codex는 외부 프로세스로 유출) 커밋 없이
종료(수렴)하는 경로를 봉쇄한다(인가가 편집 직전 step 6에만 있고 수렴 시 skip되면
리뷰어 read가 인가보다 앞서는 순서 버그). 두 모드 모두, 대상마다:

```
artifact_path_auth.py <project_dir> <path>
```

- `auth: reject` → **종료**. 안내 줄은 `reason:` 으로 고른다 —
  `reason: symlink_target` 이면 `> [quality-gates] '<path>'는 링크(symlink)라 비평하지 않습니다(경로 어디에든 링크가 있으면 거부) — 링크가 가리키는 원본 경로를 적어 다시 부르세요.`,
  `reason: escapes_project_dir` 이면 `> [quality-gates] '<path>'가 project_dir 밖을 가리킵니다(traversal escape) — 대상 거부.`,
  그 밖의 사유면 `> [quality-gates] '<path>' 경로 인가 거부(<reason>) — 대상 거부.`
- `auth: ok` → 반환된 `canonical:`을 그 대상의 이후 **모든** 단계(critic·codex·adversarial read, 편집)의
  **frozen 대상 경로**로 삼는다. **세 리뷰어 모두**의 read와 편집은 raw `<path>`가 아니라
  `canonical`을 쓴다(git 커밋/change-signal은 E2b가 검증한 tracked `<path>` 그대로).
- 인가가 끝나면 `canonical` 이 같은 대상(같은 파일을 두 번 적은 것 — 링크는 위에서 이미 거부됐다)은 먼저 적은 하나만 남기고 알린다:
  `> [quality-gates] '<path>'는 '<먼저 적은 path>'와 같은 파일이라(<canonical>) 한 번만 비평한다.`

> **알려진 한계 (TOCTOU):** E2c는 경로 *문자열*을 freeze하지 캐노니컬 *inode*를 freeze하지
> 않는다 — 인가와 read 사이 동시 로컬 프로세스가 파일을 교체하면 reviewer가 교체된 대상을
> 읽을 수 있다. dev 도구의 위협 모델(자기 repo에서 자기 문서 비평)에선 비현실적이라
> 스냅샷-복사까지 하지 않는다. static escape(committed symlink이 project_dir 밖을 가리킴)는
> E2c가 read 前에 차단하고, step 6는 편집 직전 canonical 불변을 재검증한다.

### E3 — 범위 고르기 · 규모 공시

먼저 한도를 계산한다:

```
artifact_max_rounds.sh
```

`effective_max_rounds:` 값을 읽어(= env clamp, 기본 5) **고지 문구와 루프 한도로 동일하게
사용**한다(고지 범위 = 실행 범위; disclosure-integrity). 상한을 넘는 라운드는 상한에서 사용자가 연 것만 돈다(9).
`AskUserQuestion` 한 번에 두 질문을 싣는다:

(1) 대상 목록 · 모드 · 상한:
> *"대상 `<대상 목록>` 을 「<모드>」로 돌릴까요? (고치며 돌기: 대상마다 최대 `<effective_max_rounds>`라운드 · 브랜치 `<branch>` 에
> 라운드마다 커밋 / 지적만 받기: 대상마다 한 라운드 · 편집 · 커밋 없음). codex 를 쓸 수 있으면 codex(바깥
> 프로그램)가 대상 파일만이 아니라 레포 전체의 복사본에서 일한다. 레포의 모든 파일을 커밋하지 않은 것까지 읽을 수 있고, 읽은
> 내용은 바깥으로 넘어간다. `~/.ssh` · codex 로그인 파일 · git 이 무시하는 `.env` · `.env.*` 는 읽지 못하게 막는다. 레포 밖의 다른 파일은
> 막지 않는다."* — 옵션: **실행** / **대상 변경**(→ E1 재진입) /
> **지적만 받기로 바꾸기**(지금 고치며 돌기일 때 — 편집 · 커밋 없이 한 라운드 지적만) 또는 **고치며 돌기로 바꾸기**(지금 지적만
> 받기일 때 — 고르면 E2 의 `branch_ok` 검사와 E2b 를 다시 돈다 — `project_dir` 는 E2 에서 얼린 값 그대로) / **취소**. 「취소」면 아무것도 하지 않고 끝낸다.
>
> 「실행」의 설명에는 codex 를 쓸 수 있으면 레포 전체의 내용이 바깥 프로그램에 넘어갈 수 있다는 사실을 싣는다.

(2) 비평자 수:
> *"라운드마다 비평자를 몇 명 부를까요? (기본 1명 — 늘리면 지적을 더 넓게 찾지만 라운드마다 그만큼 더 부른다. 라운드마다
> 부르는 수는 비평자 수 + 2(반박자 1 · codex 1), codex 를 못 쓰면 + 1 — 1명이면 3)"* —
> 옵션: 「1명」 · 「2명」 · 「3명」, 기타 칸에 다른 수. 기타 칸의 글이 1 이상의 정수가 아니면 다시 묻는다.
> 고른 수를 `<k>` 로 기록해 루프의 모든 라운드에 쓴다.

이 게이트는 N을 되묻지 않는다(값은 고지). 이 질문은 범위를 고르는 질문이다 — 라운드마다 띄울 수와 상한은 본문에 공시한다. 지출 승인을 묻지 않는다.

## 루프 (대상마다 · 라운드 N = 1..effective_max_rounds — 상한에서 사용자가 더 연다)

대상이 여럿이면 대상마다 이 루프를 차례로 돈다(대상마다 라운드 · 커밋 · 상한 — 한 대상의 루프가 끝나야 다음
대상으로 간다). 「지적만 받기」는 대상마다 한 라운드(1~4)만 돈다.

라운드당 디스패치는 기본 3(비평자 1 · codex 가용 시 1 · 반박자 1)이다 — 비평자 수는 E3 에서 정했다. 비평자를
`<k>` 명으로 정했으면 라운드당 `<k>`+2 이하이고, 동시 실행은 비평자 `<k>` 명 ∥ codex(adversarial 은 병합 후 순차)다.
규모는 E3 에서 사용자가 정하고 아래 줄로 라운드마다 공시하며 라운드끼리는 순차라 subagent spray 아님.

**0. 세션 폴더 (대상마다 첫 라운드 앞에 한 번)** — 병합된 지적 · 그 끝 값 사본 · 반박자 응답은 작업 폴더가 아니라
qg 세션 폴더 아래 이 skill 몫 폴더(`artifact-critique/`)에 쓴다 — 라운드 커밋 · 변경 신호에 들지 않는다. 세션 폴더는
qg 와 같은 시작 스크립트가 `--ensure` 로 얻는다(세션 마커 `result.md` 가 없으면 마커가 든 뼈대로 만들고, 있으면 그대로
둔다 — 그래서 정리 · 다음 qg 시작과 수명이 같다). 시작 줄은 버리고 오류만 보인다. `<session-id>` 에는 이 세션의 id 를
넣는다(아래 라운드 펜스들도 같다). `T` 는 대상 번호(대상 목록의 차례, 1부터)다. 첫 대상이면 앞 실행이 남긴 codex 창을 닫고 앞 비평의 파일을
지운다 — 그때 나오는 앞 실행의 답은 이 문서의 지적이 아니다. 닫지 못했으면 출력을 보이고 잇는다. 첫 대상의 라운드를 시작한 뒤에는 첫 대상으로 다시 돌리지 않는다 — 도는 codex 를 닫고 이 비평의 목록을 지운다. Bash 제한 시간을 600초(`timeout: 600000`)로 준다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다" >&2; exit 1; }
SID="<session-id>"; T=<대상 번호>
"$QG/scripts/setup-qg.sh" --ensure --session-id "$SID" >/dev/null || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다" >&2; exit 1; }
RD="$TOP/.claude/quality-gates/$SID"; AC="$RD/artifact-critique"
if [ "$T" = 1 ]; then
  rm -rf -- "$AC"
  if [ -d "$RD/codex" ] && [ ! -L "$RD/codex" ]; then
    ( cd "$TOP" && python3 -I -X utf8 "$QG/scripts/codex_review.py" close --now --run-dir "$RD/codex" ); echo "앞 실행의 codex 닫기 rc=$?"
    find "$RD/codex" -type f \( -name 'prompt-t*' -o -name 'findings-t*' \) -exec rm -f {} +
  fi
fi
mkdir -p "$AC" || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다" >&2; exit 1; }
echo "artifact-critique-dir: $AC"
```

| 결과 | 동작 |
|---|---|
| `artifact-critique-dir: <경로>` | 라운드로 간다 |
| rc ≠ 0 | stderr(시작 스크립트의 사유와 멈춤 줄)를 그대로 보이고 그 대상의 비평을 멈춘다 — 리뷰받는 글을 프롬프트에 끼워 넣는 옛 길로 돌아가지 않는다. 종료 요약의 그 대상 종료 사유에 멈춤 줄을 그대로 싣고 다음 대상으로 간다 |

**라운드 시작** — 2 의 띄우기 펜스를 먼저 돌리고, 비평자를 부르기 전에 이 줄을 낸다. `STARTED` 면 「부름」이다:

`> [quality-gates] 라운드 <N> (<대상>) — 비평자 <k>명(기본 1명) · codex <부름 | 안 부름(<사유>)> · 반박자 1명`

`<사유>` 는 2 의 판결 줄에 있는 사유다.

**1. critic** — `artifact-critic` 을 비평자 `<k>` 명(E3 에서 정한 수, 기본 1)만큼 나란히 디스패치(read-only). 각
   프롬프트에 frozen `project_dir` + 그 대상의 E2c 인가 `canonical` 경로(raw `<path>` 아님 — symlink escape 봉쇄)
   스레딩. i 번째 비평자의 `findings:` YAML을 `$AC/critic-<i>-t<T>-r<R>.yaml` 에 저장(i = 1..`<k>`, `$AC` 는 0 이 낸 폴더,
   `R` 은 라운드 번호) — 작업 폴더에 두면 다음 라운드의 codex 가 리뷰할 변경으로 읽는다.

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$QG/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({
  subagent_type: "quality-gates:artifact-critic",
  // **처분** — consumer=plugins/quality-gates/scripts/synthesize_artifact_findings.py · fail-closed
  // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `[모델 등급] artifact-critic: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
  // 센 아래로 고르지 않는다. 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
  model: "<tier_line 의 첫 낱말>",
  effort: "<tier_line 의 둘째 낱말>",
  description: "Artifact critique round N critic i",
  prompt: "project_dir: <project_dir>${PROJECT_DIR}</project_dir>\nartifact_path: <artifact_path>${CANONICAL_PATH}</artifact_path>\n그 경로의 지금 산출물을 비평하고 §10 Finding YAML을 emit하라."
})
```

**2. codex co-reviewer (쓸 수 있으면 부른다)** — `${CLAUDE_PLUGIN_ROOT}/references/codex-review.md` 를 읽고 그 절차를 따른다
(도중에 맥락을 잃었으면 다시 읽는다). 라운드마다 `start` 를 부르고 비평자와 나란히 돌린다. 절차에 줄 것:

- `<run-dir>` 은 `$RD/codex` 하나이고, `<목록>` 은 라운드마다 다른 `$RD/codex/findings-t<T>-r<R>.yaml` 이다. 이번 라운드에 `start` 를
  불렀으면 `prompt-t<T>-r<R>.md` 가 있다. 없으면 `wait` 펜스가 `FAILED not_started` 를 낸다 — 띄우기 펜스를
  아직 돌리지 않았으면 돌리고, 돌렸는데 실패했으면 그 사유로 codex 없이 잇는다.
- 담을 커밋은 펜스가 지금의 작업 폴더를 담아 만든다. 견줄 커밋은 없다.
- 첫 글의 문서 경로는 펜스가 적는다 — 복사본에 있으면 그 안의 경로, 없으면(git 이 무시하는 파일, `.agents` · `.codex` 아래) 원본의 절대
  경로다. 커밋하지 않은 `.env` · `.env.*` 는 codex 가 어디서도 읽지 못해 띄우지 않는다(`FAILED doc_not_readable`).
  나머지 글만 `<첫 글의 나머지>` 에 쓴다. 앞 라운드의 지적이나 결론은 적지 않는다.

값 받기 — `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/qg_nonce.py" hex` 를 먼저 돌려 나온 8자를 아래 `<8 hex>` 네 자리에 넣는다.
`<canonical>` 은 이 대상의 E2c 인가 경로다(raw `<path>` 아님). `start` · `wait` · `close` 펜스는 모두 Bash 제한 시간 600초(`timeout: 600000`)로 돌린다.

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
RD="$TOP/.claude/quality-gates/<session-id>"
T=<대상 번호>; R=<라운드 번호>
case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
if [ -L "$RD/codex" ]; then echo "[quality-gates] $RD/codex 가 링크다 — 링크 너머에 쓰지 않으려고 codex 를 띄우지 않는다" >&2; echo "codex-review: FAILED run_dir_is_link"; exit 1; fi
mkdir -p "$RD/codex"
IFS= read -r DOC <<'QG_CODEX_DOC_<8 hex>'
<canonical>
QG_CODEX_DOC_<8 hex>
[ -f "$DOC" ] || { echo "[quality-gates] 리뷰할 문서가 없다: '$DOC' — 문서 경로 자리를 채워 다시 돌린다" >&2; echo "codex-review: FAILED doc_missing"; exit 1; }
COMMIT="$("$QG/scripts/seal-worktree.sh" seal "<session-id>")"
REL="${DOC#"$TOP"/}"
case "/$(printf '%s' "$REL" | tr '[:upper:]' '[:lower:]')/" in
  */.agents/*|*/.codex/*) AT="" ;;   # 복사본에서 빠진다
  */.env/*|*/.env.*) AT=HEAD ;;      # 커밋한 것만 복사본에 있다
  *) AT="$COMMIT" ;;
esac
if [ -n "$AT" ] && git -C "$TOP" cat-file -e "$AT:$REL" 2>/dev/null; then DOC="$REL (이 폴더 기준)"
elif [ "$AT" = HEAD ]; then echo "[quality-gates] '$REL' 은 커밋하지 않은 .env 파일이라 codex 가 읽을 수 없다" >&2; echo "codex-review: FAILED doc_not_readable"; exit 1; fi
{ printf '리뷰할 문서: %s\n\n' "$DOC"; cat <<'QG_CODEX_PROMPT_<8 hex>'
<첫 글의 나머지>
QG_CODEX_PROMPT_<8 hex>
} > "$RD/codex/prompt-t${T}-r${R}.md"
( cd "$TOP" && python3 -I -X utf8 "$QG/scripts/codex_review.py" start --commit "$COMMIT" --prompt "$RD/codex/prompt-t${T}-r${R}.md" \
  --run-dir "$RD/codex" --out "$RD/codex/findings-t${T}-r${R}.yaml" --session "<session-id>" ); echo "codex rc=$?"
```

`start` 를 불렀으면 판결이 무엇이든 그 대상이 끝날 때 「codex 창 닫기」 펜스를 돌린다. `STARTED` 면 비평자를 부르고, 아래 펜스를 배경으로 돌린다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
RD="$TOP/.claude/quality-gates/<session-id>"
T=<대상 번호>; R=<라운드 번호>
case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
[ -f "$RD/codex/prompt-t${T}-r${R}.md" ] || { echo "[quality-gates] 이번 라운드의 codex 를 아직 띄우지 않았다 — 남아 있는 답은 앞 실행의 것이라 받지 않는다" >&2; echo "codex-review: FAILED not_started"; exit 1; }
( cd "$TOP" && python3 -I -X utf8 "$QG/scripts/codex_review.py" wait --run-dir "$RD/codex" --prompt "$RD/codex/prompt-t${T}-r${R}.md" ); echo "codex rc=$?"
```

`DONE` 이면 지적을 이번 라운드의 `<목록>` 에 옮긴다 — `findings:` 목록과 `meta:` 를 두고, `meta:` 에는 `raw: "<DONE 이 댄 원문 파일>"` 도 적는다. 항목의 칸과 값은 비평자와 같고
(`${CLAUDE_PLUGIN_ROOT}/agents/artifact-critic.md` 의 출력 꼴) `agent:` 는 `codex-reviewer` 다.

codex 의 지적을 쓰지 못하는 경우는 둘이고, 서로 다른 줄로 알린다. 둘 다 비평자만으로 라운드를 잇는다:

- `UNAVAILABLE <사유>` — 이 환경에서 codex 를 쓰지 않는다. 실패가 아니다. 판결 줄을 잃었으면 `<목록>` 의 `reason` 이 `not_installed` ·
  `auth_missing` · `hc_missing` · `killswitch_config_…` · `kill_switch` · `inside_codex_sandbox` 인지로 안다(`hc_missing` 은 `run-*.json` 에
  `"closed": false` 가 있으면 실패다): `> [quality-gates] codex 미가용(<사유>) — codex 없이 비평자만으로 비평.`
- 그 밖에 판결이 `FAILED` 거나, 목록 파일이 없거나 0바이트거나, `codex_failed: true` 거나, 그 키를 읽을 수 없다 — 실패다. 「지적 없음」으로 읽지 않는다:
  `> [quality-gates] codex 리뷰 실패(<사유>) — degraded, codex 없이 비평자만으로 비평.`

**2.5 merge + key** — 이번 라운드의 codex 가 `STARTED` 였고 `FAILED` 로 끝나지 않았으면, 합치기 바로 앞에서 `wait` 펜스를 한 번 더 돌려 늘어난 답이
있는지 본다(`codex-review.md` 의 「흐름」 4). 그다음 비평자 `<k>` 명(+가용·성공 시 codex)의 findings를 dedup하고 dedup_key를 주입해 몫 폴더의
병합 원본 `merged-t<T>-r<R>.yaml` 에 쓰고(`T` 는 대상 번호 — 대상 목록의 차례, `R` 은 라운드 번호), 반박자 칸에 실을
끝 값 사본 `merged-t<T>-r<R>-slot.txt` 를 붙인다(원본 끝에 `qg-slot-end: <값>` 한 줄 — 호출마다 새 값). 원본은
4 의 합성 둘째 걸음이 읽으므로 끝 줄을 붙이지 않는다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
SID="<session-id>"; AC="$TOP/.claude/quality-gates/$SID/artifact-critique"
T=<대상 번호>; R=<라운드 번호>
case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
[ -d "$AC" ] || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다(몫 폴더 없음 — 0 의 펜스를 먼저 돈다)" >&2; exit 1; }
M="$AC/merged-t${T}-r${R}.yaml"
python3 "$QG/scripts/synthesize_artifact_findings.py" --phase key <--findings "$AC/critic-1-t${T}-r${R}.yaml" … --findings "$AC/critic-k-t${T}-r${R}.yaml" [--findings "$TOP/.claude/quality-gates/$SID/codex/findings-t${T}-r${R}.yaml"]> > "$M" || exit
python3 -I "$QG/scripts/qg_nonce.py" attach "$M" "$AC/merged-t${T}-r${R}-slot.txt" || exit
```

자리표는 비평자마다 `--findings` 하나씩이고, 대괄호 안(codex 의 목록)은 이번 라운드의 마지막 판결이 `DONE` 이고 그 파일이 `codex_failed: false` 일 때만 싣는다. 병합 원본의 각 finding은 `dedup_key`를 갖는다(다음 단계 adversarial가 echo). 펜스가 0 이 아니면 그 라운드의 반박자를
부르지 않고 4 의 합성도 돌리지 않는다 — 출력을 보이고 4 의 판정 실패 질문으로 간다. 그때 질문의 `<degraded_reason>` 자리는
`findings_load` 이고 `<사유 괄호>` 는 비운다(병합 단계가 실패했다).

**3. adversarial** — `artifact-adversarial`(반박자) 디스패치(read-only). 2.5 의 끝 값 사본 경로
   (`MERGED_FINDINGS_FILE` = `$AC/merged-t<T>-r<R>-slot.txt`)를 칸에 싣는다 — 내용을 싣지 않는다. 반박자는 그 파일을
   끝까지 읽고 끝 값을 응답 맨 앞에 적은 뒤 §10 verdict를 낸다(`finding_key`=각 finding의 `dedup_key`). 파일을 읽지
   못한 반박자는 `QG_INPUT_UNREADABLE: <읽지 못한 경로>` 한 줄만 답한다.
   `project_dir` + E2c 가 인가한 `canonical`(raw `<path>` 아님)을 스레딩한다. adversarial 은 egress 도구가 없다(`tools: Read, Grep, Glob`)
   — 그래도 산출물을 read 하므로 E2c 가 인가한 그 경로로 읽게 critic · codex 와 같은 canonical 을 넘긴다.
   **병합 사본 경로(각 finding의 `dedup_key` 가 그 파일에 있다)를 칸에 싣는 것이 빠지면** adversarial이
   `finding_key`를 echo할 수 없어 모든 finding이 미판정(unadjudicated) 처리된다(§10 fail-closed
   경로, Issue 1의 false-convergence 가드가 막아주는 케이스와 직결):

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$QG/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({
  subagent_type: "quality-gates:artifact-adversarial",
  // **처분** — consumer=plugins/quality-gates/scripts/synthesize_artifact_findings.py · fail-closed
  // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `[모델 등급] artifact-adversarial: 센 → <고른 등급> — <이유>` 한 줄을 알린다.
  // 센 아래로 고르지 않는다. 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
  model: "<tier_line 의 첫 낱말>",
  effort: "<tier_line 의 둘째 낱말>",
  description: "Artifact adversarial review round N",
  prompt: "project_dir: <project_dir>${PROJECT_DIR}</project_dir>\nartifact_path: <artifact_path>${CANONICAL_PATH}</artifact_path>\n병합된 keyed findings 는 아래 경로의 파일이다 — 끝까지 읽고, 각 finding의 dedup_key를 finding_key로 echo하며 §10 verdict(confirm/downgrade/reject)를 매겨라:\n<merged_findings_file>${MERGED_FINDINGS_FILE}</merged_findings_file>"
})
```

**응답 쓰기.** 반박자 응답 전체를 글자 그대로 몫 폴더의 `adversarial-t<T>-r<R>.txt` 에 쓴다 — 4 의 합성기가 그 글에서
끝 값을 찾는다. 같은 폴더의 `verdicts-t<T>-r<R>.yaml` 에는 응답 안의 YAML 블록만 쓴다 — 블록 밖 글(`qg-slot-end:` 줄 포함)과 펜스 줄은 넣지
않는다(합성기가 그 파일 전체를 YAML 로 읽는다). 값 받기 — `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/qg_nonce.py" hex` 를
먼저 돌려 나온 8자를 아래 `<8 hex>` 네 자리에 넣는다. 반박자가 죽어 응답이 없으면 두 몸을 빈 줄로 둔다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
SID="<session-id>"; AC="$TOP/.claude/quality-gates/$SID/artifact-critique"
T=<대상 번호>; R=<라운드 번호>
case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
[ -d "$AC" ] || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다(몫 폴더 없음 — 0 의 펜스를 먼저 돈다)" >&2; exit 1; }
cat > "$AC/adversarial-t${T}-r${R}.txt" <<'QG_ADV_RESP_<8 hex>'
<반박자 응답 전체 — 글자 그대로. 응답이 없으면 빈 줄>
QG_ADV_RESP_<8 hex>
cat > "$AC/verdicts-t${T}-r${R}.yaml" <<'QG_ADV_VERDICTS_<8 hex>'
<응답 안의 YAML 블록 본문만 — 블록 밖 글(qg-slot-end: 줄 포함)과 펜스 줄은 넣지 않는다. 블록이 없으면 빈 줄>
QG_ADV_VERDICTS_<8 hex>
```

**4. synthesize (결정론)** — 병합 원본을 읽고, 반박자 응답 전체를 끝 값 사본과 먼저 견준다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
SID="<session-id>"; AC="$TOP/.claude/quality-gates/$SID/artifact-critique"
T=<대상 번호>; R=<라운드 번호>
case "$T" in ''|*[!0-9]*) echo "[quality-gates] 대상 번호는 숫자다" >&2; exit 2 ;; esac
case "$R" in ''|*[!0-9]*) echo "[quality-gates] 라운드 번호는 숫자다" >&2; exit 2 ;; esac
[ -d "$AC" ] || { echo "[quality-gates] 문서 비평의 세션 폴더를 얻지 못했다 — 이 대상의 비평을 멈춘다(몫 폴더 없음 — 0 의 펜스를 먼저 돈다)" >&2; exit 1; }
python3 "$QG/scripts/synthesize_artifact_findings.py" --phase synth --findings "$AC/merged-t${T}-r${R}.yaml" --adversarial "$AC/verdicts-t${T}-r${R}.yaml" --adversarial-response "$AC/adversarial-t${T}-r${R}.txt" --slot "$AC/merged-t${T}-r${R}-slot.txt"
```

출력에서 `converged` / `degraded` / `degraded_reason` / `unadjudicated` / `kept_*` /
`stagnation_keys` / `kept:` / `adversarial_slot` 을 읽는다. 응답에 칸 사본의 끝 값이 없으면 합성기가 그 판정을 쓰지 않고
`degraded: true` · `degraded_reason: adversarial` · `adversarial_slot: 끝 값 없음`(응답에 `QG_INPUT_UNREADABLE:` 로
시작하는 줄이 있으면 `읽지 못함`)을 낸다 — 끝 값이 맞으면 `adversarial_slot: ok` 다. 응답이 비었으면(반박자가 죽어 빈 줄을
쓴 경우) `adversarial_slot: 응답 없음` 이다 — 판정 실패 길은 같고 사유 괄호는 붙지 않는다.
- `unadjudicated > 0` → loud log(모드마다 다르다):
  - 「고치며 돌기」: `> [quality-gates] adversarial 미판정 <N>건 — 이번 라운드 편집 제외(fail-closed).`
  - 「지적만 받기」: `> [quality-gates] 반박자가 판정 못 한 지적 <N>건 — 고친 것도 버린 것도 아니다, 보고에 「판정 못 함」으로 따로 싣는다.`
- `degraded: true` → adversarial가 0-verdict/파싱불가(findings는 있었음), 또는 findings-side
  로드 실패, 또는 손실 있는 phase-key 병합(`degraded_reason: adversarial|findings_load|sources_failed`).
  kept-empty를 수렴으로 읽지 **않는다** → **NEEDS_RESOLUTION**: `AskUserQuestion`으로
  *"이번 라운드 adversarial 판정 실패(사유: `<degraded_reason>`<사유 괄호>) — 재시도 / 중단?"*
  (false-convergence fail-open 봉쇄). `degraded_reason`을 사용자에게 노출해 원인(adversarial
  실패인지 findings 로드 실패인지 소스 유실인지)을 알린다. `<사유 괄호>` 는 `adversarial_slot` 이 `끝 값 없음` ·
  `읽지 못함` 일 때만 `(<그 값>)` 이다 — 예: 「이번 라운드 adversarial 판정 실패(사유: `adversarial`(끝 값 없음)) — 재시도 / 중단?」.
  재시도는 2.5 펜스부터 다시 돈다 — 반박자를 다시 부르는 호출도 새 끝 값의 사본을 받는다.

**4b. 지적만 받기면 여기서 끝** — 「지적만 받기」 모드면 남은 `kept` 를(SUGGESTION 포함) 보고하고 그 대상을 끝낸다 —
   5~9 와 편집 · 커밋을 하지 않는다(종료 사유 `findings_only`). `degraded: true` 면 위 NEEDS_RESOLUTION 게이트가 먼저다.
   `unadjudicated > 0` 이면 보고에 `판정 못 한 지적 <N>건` 을 따로 한 줄로 쓰고, 그 아래 `unadjudicated_items` 를 하나씩
   「판정 못 함」 라벨을 붙여 보인다(`plain:` 이 있으면 먼저, `summary` 는 괄호에).

**5. 수렴 체크** — `converged: true`(kept CRITICAL/IMPORTANT == 0, degraded 아님)면 **수렴,
   루프 종료**. SUGGESTION만 남으면 수렴으로 간주(목록만 surface, 수정 안 함). 수렴 판정은
   독립 kept 집합이 결정(오케스트레이터 자기판단 아님 — Law 2).

**6. 수정 적용** — 미수렴이면, 편집 *직전* 대상 경로를 다시 인가한다(E2c가 read 前
primary 인가를 했고, 이 재확인은 라운드 간 symlink swap을 잡는 TOCTOU 재검증):

```
artifact_path_auth.py <project_dir> <path>
```

`auth: reject`면 종료(symlink/traversal escape). `auth: ok`이고 반환된 `canonical:`이
**E2c에서 freeze한 canonical과 정확히 동일**할 때만 그 경로를 곧바로(check와 write 사이
다른 도구 호출 없이 — TOCTOU 방지) 대상으로 kept의 CRITICAL/IMPORTANT finding을 해소하도록
`Edit`/`Write`. 재확인 canonical이 E2c freeze 값과 **다르면**(라운드 중 symlink이 다른
in-tree 파일로 swap됨) 종료: `> [quality-gates] 대상 경로가 인가 후 변경됨(canonical mismatch) — 중단.` Finding에는 path 필드가 없고
`proposed_fix` 자유 텍스트에서 경로를 추출하지 않는다(라운드마다 대상 하나 불변 — 지금 대상의 canonical 만 편집한다).

**6b. 변경 신호 (커밋 *전* — 반드시 여기서 캡처)** —

```
artifact_change_signal.sh <path>
```

`changed:` 값을 기록한다. `changed: false`(편집이 no-op — 모델이 진전 못 냄)면 커밋을
skip한다. *커밋 후엔 워킹트리가 항상 clean이라 이 신호가 무의미해지므로 반드시 커밋 전에
캡처한다*(라운드-2 리뷰가 잡은 block 버그의 fix).

**7. 커밋** (`changed: true`일 때만) —

```
artifact_commit.sh <path> "critique(round N): <해소한 finding 요약>"
```

`committed_sha:`를 라운드 히스토리에 기록. `no_op: true`면 이번 라운드는 커밋 없음으로
기록(SHA 미기재; step 6b가 이미 걸렀어야 하나 방어적 재확인 경로). `error:`면 loud surface
후 루프 중단.

**8. stagnation 체크** —

```
artifact_stagnation.py --this "<이번 stagnation_keys>" --prev "<직전 stagnation_keys>" --changed "<6b changed>"
```

`stagnant: true`면 루프 종료(reason 기록). `--changed`는 반드시 step 6b의 커밋-전 신호를
쓴다.

**9. N+1로 반복** (종료 조건 미충족 시). 방금 끝난 라운드가 `effective_max_rounds`(또는 사용자가 연 마지막 라운드)이고
수렴하지 않았으면 바로 끝내지 않고 `AskUserQuestion`:
> *"<대상> 비평을 `<N>`라운드 돌았다(상한 `<effective_max_rounds>`) — 남은 지적 `<kept 수>`개. 한 라운드 더 돌까요?"* — 옵션:
> **한 번 더 돌기**(라운드 하나를 더 연다 — 그 끝에 다시 묻는다) / **여기서 끝내기**(종료 사유 max_rounds).

기타 칸의 글이 더 여는 뜻이면 「한 번 더 돌기」와 같은 길이고, 뜻이 분명하지 않으면 다시 묻는다. 연 승인은 라운드
히스토리에 이 줄로 남긴다 — 선택지를 골랐으면 `label` 과 선택지 이름, 기타 칸에 썼으면 `typed` 와 그 글 그대로:
`추가 라운드 승인: <label | typed> · <원문>`

## 종료 & 최종 요약 (AC11)

**codex 창 닫기.** 그 대상에서 `start` 를 불렀으면 루프가 어느 경로로 끝나든(수렴 · 상한 · 지적만 받기 · 인가 거부나 커밋 실패 같은 중간 멈춤) 요약을
쓰기 전에 이 펜스를 돈다. 중간 멈춤이면 `close` 에 `--now` 를 붙인다. 판결은 `codex-review.md` 대로 읽는다. 반박자에게 넘긴 뒤에 나온 답의
지적은(다음 라운드의 `start` 가 앞 창을 닫으며 알린 것도) 반박자를 거치지 않았다고 밝혀 요약에 따로 싣는다:

```bash
QG="${CLAUDE_PLUGIN_ROOT}"; [ -n "$QG" ] || { echo "[quality-gates] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — 이 대상의 비평을 멈춘다." >&2; exit 1; }
RD="$TOP/.claude/quality-gates/<session-id>"
( cd "$TOP" && python3 -I -X utf8 "$QG/scripts/codex_review.py" close --run-dir "$RD/codex" ); echo "codex rc=$?"
```

보고의 첫 줄은 끝났는지와 결과 한 문장이다(예: 「비평을 3라운드 돌고 수렴했다 — 남은 지적 없음.」 · 「상한 5라운드에 닿았다 — 남은 지적 2개.」 · 「지적만 받기로 한 라운드 돌았다 — 지적 3개, 고치지 않음.」). 잔여 `kept` 항목에 `plain:` 이 있으면 그것을 먼저 쓰고 원래 `summary` 는 뒤 괄호에 둔다. 맨 끝에 사용자가 할 일을 쓴다 — 기본 하나, 여럿이거나 함께(병렬로) 할 수 있으면 그렇다고 밝히고 함께 쓴다.
판정 못 한 지적이 있으면(`unadjudicated > 0`) 첫 줄에 「판정 못 한 지적 <N>건」을 함께 쓰고, 첫 줄을 「남은 지적 없음」 ·
「이상 없음」처럼 깨끗하게 읽히게 쓰지 않는다.

종료(수렴 / max-rounds / stagnation / 지적만 받기 / NEEDS_RESOLUTION-중단 / 세션 폴더를 얻지 못해 멈춤) 시 반드시 출력 — 대상이 여럿이면 대상마다:
- **라운드 히스토리**: 라운드별 비평자 수 · kept 요약 + 각 커밋 SHA(지적만 받기는 커밋 없음) + 추가 라운드 승인 줄 + codex 의 원문 파일 경로와
  옮긴 지적 수(그 라운드의 `<목록>` 에 있다) 또는 돌지 못한 사유.
- **종료 사유**: converged / max_rounds(N) / stagnant(reason) / findings_only / needs_resolution. 세션 폴더를 얻지 못해 멈춘 대상(루프 0)은 새 사유 값을 만들지 않고 그 멈춤 줄을 그대로 싣는다.
- **잔여 kept 집합**(중단 · 지적만 받기 시): 마지막 라운드의 미해소 CRITICAL/IMPORTANT(지적만 받기는 SUGGESTION 도).
- **판정 못 한 지적**(`unadjudicated > 0` 일 때, 모드 무관): `판정 못 한 지적 <N>건` 한 줄과 마지막 라운드의
  `unadjudicated_items` 를 하나씩 「판정 못 함」 라벨로.

## Law 2 보증

critic·adversarial 은 read-only 다(`tools:` allowlist). codex 는 버릴 복사본과 자기 임시 폴더에만 쓸 수 있고, 거기서 고친 것은
원래 레포에 오지 않는다. 산출물의 수정·커밋은 이 오케스트레이터만. **매 라운드 독립 critic이 게이트**: 라운드 N의 수정을 라운드 N+1의
*독립* critic이 재검토하며, 최종 "수렴"은 마지막 독립 critic 패스의 kept 집합이 결정 —
자기 편집을 자기 판단으로 승인하는 경로가 구조적으로 없다.

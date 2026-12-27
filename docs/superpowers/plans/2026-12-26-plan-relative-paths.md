# 새 계획과 하신 말에 전체 경로가 들어가지 않게 하기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 새로 쓰는 계획 문서와 새로 옮겨 적는 사용자의 말에 전체 경로가 들어가지 않게 한다(설계의 PR 1).

**Architecture:** 계획을 쓰게 하는 글 일곱 자리에 같은 규칙 글을 넣고, 사용자의 말을 옮기는 규칙 열두 자리에 「전체 경로만 바꾼다」 를 넣는다. 스크립트는 바꾸지 않는다. 바뀌는 글을 글자나 수로 확인하던 테스트 세 파일을 새 글에 맞춘다.

**Tech Stack:** Markdown(skill · reference) · bash 3.2 · Python 3 표준 라이브러리

**Spec:** `docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md` — 이 계획은 `## PR 1 — 새로 생기지 않게` 만 맡는다. 맡은 AC 는 AC1 · AC2 · AC6 이고, AC5 는 이 PR 이 어기지 않는지만 본다. AC3 · AC4 는 PR 2 의 계획이 맡는다.

## 이름으로 적은 자리

| 이름 | 무엇 | 얻는 곳 |
|---|---|---|
| `SD` | 설치된 spec-distill 플러그인 폴더 | 리더가 보낸 글의 스크립트 경로(`/scripts/` 앞까지) |
| `TMPDIR` | 이 일의 임시 폴더 | 리더가 보낸 글의 `TMPDIR=` 값. 홈 폴더 아래에 있어야 Task 4 의 확인이 뜻이 있다 |
| `TT` | 테스트가 쓰는 임시 폴더 | `TT="$(cd "$(mktemp -d /tmp/e3-pr1.XXXXXX)" && pwd -P)"` 로 한 번 만들고 끝에 이 폴더만 지운다. git 저장소 밖이어야 한다 — 저장소 안의 임시 폴더로 돌리면 「git 밖」 을 시험하는 테스트가 이 변경과 무관하게 실패한다 |
| `REPORT` | 보고 폴더 | 리더가 보낸 글의 결과 파일이 있는 폴더. 없으면 `python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md --kind report --name E3` |

명령은 모두 레포 루트에서 돌린다. 셸을 새로 열 때마다 위 이름을 다시 정한다. `TT` 는 처음 만든 폴더의 경로를 그대로 쓴다.

## Global Constraints

- 바꾸는 것은 설계가 정한 플러그인 파일 열셋, `plugins/spec-distill/CHANGELOG.md`, `plugins/spec-distill/tests/` 의 `test_walk_docs.py` · `test_interview_state_flow.sh` · `test_spec_review_commit_fence.sh` 뿐이다.
- `plugin.json` 의 판을 고치지 않는다. CHANGELOG 의 `## [Unreleased]` 에만 적는다. 머지 때 올릴 판은 spec-distill patch 다.
- 만든 사람 이름(LICENSE · 플러그인 정보)과 테스트가 예로 쓰는 `/Users/x` 같은 경로는 그대로 둔다.
- 전체 경로를 막는 자동 검사와, 문구의 글자를 확인하는 새 테스트를 더하지 않는다. 이 계획의 확인 스크립트와 시험 레포는 `"$TMPDIR"` 에만 두고 커밋하지 않는다.
- 다음 단계 줄과 넘김 줄 안에는 꺾쇠 자리표와 백틱을 더하지 않는다(`test_next_session_command.sh` · `test_epic_handoff.sh` 가 실패한다).
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩, 1분 부하가 25 아래일 때 돌린다. 전체 테스트는 이 계획에 없다. 리더가 머지 준비 때 한 번 돌린다. 실행 skill 이 끝에 전체 테스트를 요구하면 Task 2 · 3 의 목록으로 갈음하고 그렇게 보고한다.
- 커밋 글은 한국어이고, 끝에 `Spec: docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md` 트레일러와 실행하는 세션이 안내받은 줄을 붙인다. 커밋은 파일을 이름으로 대서 한다. push 와 PR 은 하지 않는다.

## Review Focus

- 채우는 쪽이 셸의 큰따옴표 안에서 글을 옮겨 `$SD` 가 빈 값이나 전체 경로로 바뀐다 — 채운 뒤에도 `$SD` 가 그대로 남아야 한다(Task 4 Step 2).
- 계획을 쓰는 담당자가 `$SD` 를 채우지 않은 자리표로 보고 멈추거나 전체 경로로 채운다 — 그대로 계획에 적어야 한다(Task 4 Step 4).
- 에픽 넘김 줄과 team 넘김 줄이 서로 달라진다 — 정해진 치환 말고는 같아야 한다(Task 2 Step 5, `test_epic_handoff.sh`).
- 하신 말 한 줄에 작업 트리 안 경로와 홈 폴더 경로가 함께 있고 빈칸이 둘 이어진다 — 경로 둘만 바뀌고 빈칸은 남아야 한다(Task 3 Step 7).
- 로드맵 없는 일의 계획에 잠금이 적힌다 — 일곱 자리 모두 적지 말라고 해야 한다(Task 2 Step 4).

## 크기와 걸리는 테스트

사본에 이 계획의 글을 넣고 쟀다(2026-12-26). 글자 수를 막는 테스트는 없다. 20,000자 안에 두라는 지침(`docs/plugin-authoring.md`)은 아래 표에서 이미 넘은 파일이 다섯이다. 설계가 이 자리들에 글을 싣기로 정했으므로 이 PR 에서 파일을 나누지 않는다.

| 파일(`plugins/spec-distill/` 아래) | 글자 수 전 → 뒤 |
|---|---|
| `skills/spec-review/SKILL.md` | 73,036 → 74,038 |
| `skills/context-build/SKILL.md` | 39,988 → 40,022 |
| `skills/roadmap-draft/SKILL.md` | 23,412 → 23,447 |
| `skills/intent-sync/SKILL.md` | 20,078 → 20,169 |
| `references/conductor-dispatch.md` | 23,184 → 24,289 |
| `references/conducting-manual.md` | 17,106 → 17,789 |
| `references/deferrals.md` | 16,058 → 16,093 |
| `references/single-roadmap.md` | 12,686 → 12,773 |
| `references/conducting-step-3.md` | 11,953 → 12,005 |
| `references/redecompose.md` | 9,547 → 9,582 |
| `references/epic-handoff.md` | 9,001 → 10,917 |
| `references/user-words.md` | 8,008 → 8,155 |
| `references/brief-handoff.md` | 3,354 → 4,272 |

- 줄 수 상한은 있다. `context-build/SKILL.md` 는 675줄 미만(`test_conducting_interview_stage.sh`, 지금 667), `intent-sync/SKILL.md` 는 500줄 이하(`test_intent_sync_wrap.sh`). 이 계획으로 줄 수가 바뀌는 플러그인 글은 `conductor-dispatch.md`(한 줄 늘어난다)와 CHANGELOG 뿐이다.
- `brief-handoff.md` 의 「brainstorming 지시」 는 불릿이 정확히 스물하나여야 한다(`test_review_handoff_order.sh`). 그래서 새 불릿을 만들지 않고 writing-plans 줄에 잇는다.
- `conductor-dispatch.md` 의 계획 agent 틀은 기준 커밋의 틀에 정해진 줄만 더한 것과 같아야 한다(`test_walk_docs.py`). 새 줄 하나를 그 목록에 더한다.
- 고른 글(`--choice` · `--approval`)을 선택지 이름과 견주는 스크립트는 없다. 승인 줄에서는 날짜만 읽는다. 선택지 이름에는 경로가 없어 이 규칙으로 바뀌지 않는다.
- `plugins/spec-distill/tests/evals` 에는 고치는 파일을 지키는 케이스가 없다.
- 열려 있는 #566 이 `conductor-dispatch.md` · `user-words.md` · `CHANGELOG.md` 를 고친다. 앞의 둘은 다른 줄이고 CHANGELOG 는 같은 자리다. 뒤에 머지하는 쪽이 푼다.

---

### Task 1: 설계가 근거로 든 자리 다시 확인

**Files:** 없음(읽기만 한다. 커밋도 없다)

- [ ] **Step 1: 고칠 자리가 그대로인지 센다**

`"$TMPDIR"/anchors.py` 에 적고 `python3 -I "$TMPDIR"/anchors.py` 로 돌린다.

```python
from pathlib import Path
P = Path("plugins/spec-distill")
for rel, text, n in (
    ("skills/spec-review/SKILL.md", "뒤에 계획 경로를 붙여 돌리고, 계획에 없는 AC 는 계획에 더한다. 버그나", 1),
    ("references/brief-handoff.md", "--plan 에 설계문서와 계획 경로를 넘겨 돌리고, 계획에 없는 AC 는 계획에 더한다.\n", 1),
    ("references/epic-handoff.md", "계획에 없는 AC 는 계획에 더한다. superpowers 의", 2),
    ("references/conductor-dispatch.md", "를 돌려 빠진 AC 를 계획에 더하고 그 첫 줄을 보고한다.\n", 1),
    ("references/conductor-dispatch.md", "이 계획 몫 AC 를 설계의 계획 나누기에서 정해 --acs 로 준다.\n", 1),
    ("references/conducting-manual.md", "`--acs` 뒤에 그 계획이 맡은 AC 목록을 준다. 구현은", 1),
    ("skills/context-build/SKILL.md", "사용자의 말(`user_statements` · `## 풀린 입력`)은 바꾸지 않는다.", 1),
    ("skills/context-build/SKILL.md", "# P21 secret placeholder 치환 적용", 1),
    ("skills/intent-sync/SKILL.md", "둘 다 글자 그대로 싣고 고치거나 줄이지 않는다.", 1),
    ("references/conducting-manual.md", "이 줄은 커밋되므로, 적기 전에 token", 1),
    ("references/conducting-step-3.md", "이 줄은 커밋되므로, 적기 전에 token", 1),
    ("references/deferrals.md", "이 글은 설계문서와 함께 커밋되므로, 넣기 전에 token", 1),
    ("references/redecompose.md", "사용자 말은 재분해 이력에 실려 커밋되므로, 넣기 전에 token", 1),
    ("references/single-roadmap.md", "이 글은 커밋되어 PR 로 올라가므로, 넣기 전에 token", 1),
    ("references/single-roadmap.md", "그러니 파일에 쓰기 전에 token", 1),
    ("skills/roadmap-draft/SKILL.md", "이 글은 상태 파일과 로드맵에 실려 커밋되므로, 적기 전에 token", 1),
    ("skills/spec-review/SKILL.md", "(기타 칸이면 사용자가 적은 글. token", 1),
    ("skills/spec-review/SKILL.md", "이 줄은 설계문서와 함께 커밋되므로, 넣기 전에 사용자가 적은 글에서 token", 1),
    ("references/user-words.md", "1. 글을 줄이거나 고치지 않고 레포 밖의 임시 파일에 적는다.", 1),
):
    got = (P / rel).read_text(encoding="utf-8").count(text)
    print("같다" if got == n else "다르다(%d)" % got, rel, repr(text[:30]))
```

Expected: 열아홉 줄 모두 `같다`. 하나라도 `다르다` 면 고치지 말고 멈춰 리더에게 보고한다.

- [ ] **Step 2: 이름으로 적은 자리를 얻는 명령이 있는지 본다**

Run: `python3 plugins/spec-distill/scripts/conductor_ledger.py suite-lock --help; python3 plugins/spec-distill/scripts/conductor_ledger.py resource-dir --help`
Expected: 둘 다 종료 코드 0 이고 `--roadmap` 이 있다. `resource-dir` 에는 `--kind` · `--name` 도 있다. 아니면 멈춰 보고한다.

### Task 2: 계획을 쓰게 하는 글 일곱 자리 (AC1)

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md` · `plugins/spec-distill/references/` 의 `brief-handoff.md` · `epic-handoff.md` · `conductor-dispatch.md` · `conducting-manual.md`
- Modify: `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_walk_docs.py`(`test_old_templates_do_not_change`)

**Interfaces:**
- Produces: 일곱 자리에 아래 「공통 글」 이 글자 그대로 있다. Task 4 가 `conductor-dispatch.md` 의 계획 agent 틀과 `spec-review/SKILL.md` 의 다음 단계 줄을 채워 쓴다.

**공통 글** (한 줄로 잇는다)

```text
계획 문서는 커밋되므로 계획에 홈 폴더부터 적은 전체 경로를 적지 않는다. 계획에 적는 명령 줄도 같고, 전체 경로는 셸에서 실제로 치는 명령에만 쓴다. 폴더 이름에 섞인 사용자 이름(전체 경로의 / 를 - 로 바꾼 꼴)도 적지 않고 자리표나 실행할 때 구하는 이름을 쓴다. 작업 트리 안의 파일은 레포 루트 기준 경로로 적는다. spec-distill 의 스크립트는 "$SD"/scripts/… 로 적고, SD 가 설치된 spec-distill 플러그인 폴더라는 것을 계획 앞머리에 한 번 적는다($SD 는 채울 자리표가 아니라 계획에 그대로 남는 글자다). 스위트 잠금 · 보고 폴더처럼 돌릴 때 정해지는 자리는 값 대신 이름으로 적는다(예: 보낸 글의 스위트 잠금 경로). 로드맵이 없는 일이면 잠금을 적지 않는다.
```

**끝 글 가** — 리더가 없을 수도 있는 자리. `{폴더}` 와 `{team}` 은 Step 1 의 값이다.

```text
이름으로 적은 자리를 어디서 얻는지도 계획 앞머리에 적는다 — 리더가 보낸 글이 있으면 그 글에서 얻는다{team}. 그 글이 없거나 거기에 없으면 이렇게 얻는다: 플러그인 폴더는 {폴더}(새 세션이면 설정 폴더(CLAUDE_CONFIG_DIR, 없으면 ~/.claude)의 plugins/installed_plugins.json 에서 spec-distill 의 installPath 를 보고, 쓸 스크립트가 그 폴더에 있는지 확인한다). 잠금은 로드맵이 있을 때 python3 "$SD"/scripts/conductor_ledger.py suite-lock --roadmap 에 로드맵 경로를 붙여 돌린 첫 줄이고, 얻지 못하면 전체 스위트를 돌리지 않는다. 보고 폴더는 로드맵이 있으면 같은 스크립트의 resource-dir 에 --roadmap 로드맵 경로 · --kind report · --name 에픽 번호를 붙여 얻고, 없으면 실행하는 담당자가 git 이 추적하지 않는 자리로 정한다.
```

**끝 글 나** — 보내는 글을 받는 자리. `{보고}` 는 Step 2 의 값이다.

```text
이름으로 적은 자리를 어디서 얻는지도 계획 앞머리에 적는다 — 플러그인 폴더와 스위트 잠금은 리더가 보낸 글에서 얻고, {보고}
```

- [ ] **Step 1: 「공통 글」 + 「끝 글 가」 를 네 자리에 넣는다**

| 자리 | 넣는 곳 | `{폴더}` | `{team}` |
|---|---|---|---|
| `spec-review/SKILL.md` 의 다음 단계 줄 | `계획에 없는 AC 는 계획에 더한다.` 와 `버그나 테스트 실패를` 사이 | `이 줄의 스크립트 경로에서 얻는다` | 빈 값 |
| `brief-handoff.md` 「brainstorming 지시」 | `- writing-plans 가 계획을 쓴 뒤 …` 줄 끝에 빈칸 하나를 두고 잇는다(새 불릿을 만들지 않는다) | `넘김 줄이 알려 준 플러그인 절대경로다` | 빈 값 |
| `epic-handoff.md` 의 에픽 넘김 줄 | `계획에 없는 AC 는 계획에 더한다.` 와 `superpowers 의 cheapest` 사이 | `이 줄의 스크립트 경로에서 얻는다` | `(team 형식의 보고 자리는 시작 묶음이 「쓸 것」 으로 낸 결과 파일이다)` |
| `epic-handoff.md` 의 team 형식 넘김 줄 | 같은 자리 | 에픽 넘김 줄과 같다 | 에픽 넘김 줄과 같다 |

- [ ] **Step 2: 「공통 글」 + 「끝 글 나」 를 세 자리에 넣는다**

| 자리 | 넣는 곳 | `{보고}` |
|---|---|---|
| `conductor-dispatch.md` 의 `### 계획 agent` 틀 | `… 그 첫 줄을 보고한다.` 줄 바로 아래 새 줄 | `보고 폴더도 그 글에서 얻되 거기에 없으면 python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap <로드맵> --kind report --name <에픽> 으로 얻는다.` |
| 같은 파일 team 형식 틀의 `계획 걸음이면:` 줄 | 그 줄 끝에 잇는다 | `보고 자리는 시작 묶음이 「쓸 것」 으로 낸 결과 파일이다.` |
| `conducting-manual.md` 의 「계획 · 구현」 걸음 | `그 계획이 맡은 AC 목록을 준다.` 와 `구현은 에픽마다` 사이. 「공통 글」 앞에 `계획 agent 에게 보내는 글에 아래 규칙을 싣는다.` 를 둔다 | 계획 agent 틀과 같다 |

- [ ] **Step 3: 틀의 새 줄을 테스트에 알리고 CHANGELOG 에 적는다**

`test_walk_docs.py` 의 `test_old_templates_do_not_change` 는 계획 agent 틀에 새 줄이 생기면 실패한다. 끝의 `self.assertEqual(fence_under(self.TEXT, heading), want, heading)` 한 줄을 아래로 바꾼다. 새 줄의 자리와 수만 보고, 글은 확인하지 않는다.

```python
            now = fence_under(self.TEXT, heading)
            if heading == "### 계획 agent":   # 대조 줄 바로 뒤에 계획에 적는 경로의 규칙 줄 하나 — 자리와 수만 본다
                lines = now.split("\n")
                at = [i for i, l in enumerate(lines) if l.startswith("계획 문서는 커밋되므로 ")]
                self.assertEqual(len(at), 1, heading)
                self.assertTrue(lines[at[0] - 1].startswith('python3 "<SD>"/scripts/check_bundle_coverage.py --plan '), heading)
                del lines[at[0]]
                now = "\n".join(lines)
            self.assertEqual(now, want, heading)
```

`plugins/spec-distill/CHANGELOG.md` 의 `# Changelog` 아래에 넣는다. `## [Unreleased]` 가 이미 있으면 그 절의 `### Fixed` 에 줄만 더한다.

```markdown
## [Unreleased]

호출 이름(slash 명령 · skill 이름)은 그대로이고, 새로 할 일은 없다.

### Fixed
- **새 계획 문서에 이 컴퓨터의 전체 경로가 들어가지 않는다** — 계획을 쓰게 하는 글이 플러그인 스크립트와 스위트 잠금의 전체 경로를 실어, 계획이 그대로 옮겨 커밋했다. 이제 작업 트리 안의 파일은 레포 루트 기준 경로로, 플러그인 스크립트는 `"$SD"/scripts/…` 로, 돌릴 때 정해지는 자리는 이름으로 적고, 그 자리를 얻는 곳을 계획 앞머리에 적게 한다. 이미 커밋된 계획은 바뀌지 않는다.
```

- [ ] **Step 4: 일곱 자리가 여섯 가지 뜻을 모두 싣는지 본다**

`"$TMPDIR"/meanings.py` 에 적고 `python3 -I "$TMPDIR"/meanings.py` 로 돌린다.

```python
from pathlib import Path
P = Path("plugins/spec-distill")
MEANINGS = {"전체 경로": "전체 경로를 적지 않는다", "레포 기준": "레포 루트 기준 경로로 적는다", "SD": '"$SD"/scripts/… 로 적고, SD 가',
            "이름으로": "값 대신 이름으로 적는다", "로드맵 없음": "로드맵이 없는 일이면 잠금을 적지 않는다",
            "얻는 곳": "어디서 얻는지도 계획 앞머리에 적는다", "섞인 이름": "폴더 이름에 섞인 사용자 이름"}
SITES = {"skills/spec-review/SKILL.md": 1, "references/brief-handoff.md": 1, "references/epic-handoff.md": 2,
         "references/conductor-dispatch.md": 2, "references/conducting-manual.md": 1}
for rel, n in SITES.items():
    lines = [l for l in (P / rel).read_text(encoding="utf-8").splitlines() if "계획 문서는 커밋되므로" in l]
    print("%s — 자리 %d/%d" % (rel, len(lines), n), ["빠짐: " + k for l in lines for k, v in MEANINGS.items() if v not in l] or "모두 있다")
```

Expected: 다섯 줄이고 자리 수가 `1/1` · `1/1` · `2/2` · `2/2` · `1/1`, 모두 `모두 있다`. 그다음 일곱 자리를 눈으로 읽어 앞뒤 문장과 이어지는지 본다.

- [ ] **Step 5: 고친 파일을 덮는 테스트를 하나씩 돌린다**

아래를 `"$TMPDIR"/tests-2.sh` 에 적고 `TT="$TT" bash "$TMPDIR"/tests-2.sh` 로 돌린다.

```bash
export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$TT"
for t in test_next_session_command.sh test_epic_handoff.sh test_conductor_dispatch_reference.sh test_conducting_reference.sh \
         test_conducting_loop.sh test_end_gates.sh test_gate_text_wiring.sh test_plain_gate_templates.sh test_proceed_gate_adopters.sh \
         test_review_handoff_order.sh test_handover_repairs.sh test_epic_briefing_wiring.sh test_seed_at_path_handoff.sh \
         test_spec_review_bundle.sh test_repo_literals.sh test_stale_terms.sh test_stage_words.sh \
         test_model_routing_docs.py test_team_docs.py test_walk_docs.py test_human_lines.py test_conductor_toc.py; do
  until sysctl -n vm.loadavg | awk '{exit !($2 < 25)}'; do sleep 5; done
  case "$t" in
    *.py) python3 -m unittest "plugins/spec-distill/tests/$t" ;;
    *) bash "plugins/spec-distill/tests/$t" ;;
  esac > "$TMPDIR/out.txt" 2>&1 < /dev/null
  rc=$?; echo "$rc $t"; [ "$rc" = 0 ] || tail -20 "$TMPDIR/out.txt"
done
```

Expected: 모든 줄이 `0 ` 으로 시작한다. 실패가 나오면 고치기 전 커밋의 사본에서도 실패하는지 보고 가른다.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/epic-handoff.md \
  plugins/spec-distill/references/conductor-dispatch.md plugins/spec-distill/references/conducting-manual.md plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/CHANGELOG.md
git commit -m "fix(spec-distill): 새 계획 문서에 전체 경로를 적지 않게 한다"
```

### Task 3: 사용자의 말을 옮기는 규칙 열두 자리 (AC6)

**Files:**
- Modify: `plugins/spec-distill/skills/` 의 `context-build/SKILL.md` · `intent-sync/SKILL.md` · `roadmap-draft/SKILL.md` · `spec-review/SKILL.md`
- Modify: `plugins/spec-distill/references/` 의 `user-words.md` · `conducting-manual.md` · `conducting-step-3.md` · `deferrals.md` · `redecompose.md` · `single-roadmap.md`
- Modify: `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_interview_state_flow.sh`(「경로 적기」 의 둘째 묶음) · `plugins/spec-distill/tests/test_spec_review_commit_fence.sh`(`approval_choice` 정의 줄)

**Interfaces:**
- Consumes: Task 2 가 만든 CHANGELOG 의 `## [Unreleased]` · `### Fixed`.
- Produces: `"$TMPDIR"/trial_repo.py`. Task 4 도 쓴다.

- [ ] **Step 1: 옛 규칙을 지키는 확인을 새 규칙으로 바꾼다**

지금은 「사용자의 말은 바꾸지 않는다」 를 확인한다. 새 문장에도 `바꾸지 않는다` 가 남아 그대로 두면 옛 뜻의 이름으로 통과한다. 두 확인의 수는 그대로다.

```bash
# 깨지면: 사용자의 말에 든 홈 폴더 경로가 커밋되거나, 경로 말고 다른 글자까지 고친다
for w in 'user_statements' '풀린 입력'; do
  case "$(grep -F '전체 경로만' <<<"$paths" | grep -F '바꾸지 않는다')" in *"$w"*) ok "경로 적기: ${w} 는 전체 경로만 바꾼다" ;; *) no "경로 적기: ${w} 는 전체 경로만 바꾼다는 말이 없다" ;; esac
done
```

- [ ] **Step 2: 실패하는지 본다**

Run: `bash plugins/spec-distill/tests/test_interview_state_flow.sh 2>&1 | grep '경로 적기'`
Expected: `user_statements` 와 `풀린 입력` 두 줄만 `✗`, 나머지 네 줄은 `✓`.

- [ ] **Step 3: 규칙이 이미 있는 세 자리의 글을 바꾼다**

| 파일 | 지금 | 바꾼 뒤 |
|---|---|---|
| `context-build/SKILL.md` 「경로 적기」 | `` 사용자의 말(`user_statements` · `## 풀린 입력`)은 바꾸지 않는다. `` | `` 사용자의 말(`user_statements` · `## 풀린 입력`)도 전체 경로만 이렇게 바꾸고, 나머지 글자는 바꾸지 않는다. `` |
| 같은 파일 「사용자 발화 기록」 의 `text:` 줄 | `# P21 secret placeholder 치환 적용` | `# P21 secret placeholder 치환 · 「경로 적기」 적용` |
| `intent-sync/SKILL.md` 「사용자의 글자가 사는 자리는 둘이다」 | `둘 다 글자 그대로 싣고 고치거나 줄이지 않는다.` | `` 둘 다 글자 그대로 싣고 고치거나 줄이지 않는다. 바꾸는 것은 전체 경로뿐이다 — 이 기록은 커밋되므로 작업 트리 안의 경로는 레포 루트 기준 경로로, 그 밖의 홈 폴더 아래 경로는 `~/` 로 시작하게 적는다. `` |
| `user-words.md` 「쌓기」 1번 | `1. 글을 줄이거나 고치지 않고 레포 밖의 임시 파일에 적는다.` | `` 1. 글을 줄이거나 고치지 않고 레포 밖의 임시 파일에 적는다. 전체 경로만은 쌓기 전에 바꾼다 — 하신 말 파일은 커밋되므로 작업 트리 안의 경로는 레포 루트 기준 경로로, 그 밖의 홈 폴더 아래 경로는 `~/` 로 시작하게 적고 나머지 글자는 그대로 둔다. `--question` · `--where` 에 적는 글도 같다. `` |

- [ ] **Step 4: 비밀값을 가리라는 말이 있는 아홉 자리에 짧은 말을 더한다**

자리마다 `` `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다 `` 바로 뒤에 넣는다. 가리는 문장 자체는 바꾸지 않는다(`test_single_roadmap_reference.py` 가 그 끝을 본다).

- 글 A: `` 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾸고, 그 밖의 글자는 그대로 둔다. ``
- 글 B: `` 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾼다. `` — 나머지를 그대로 두라는 말이 그 자리에 이미 있거나 따로 더하는 곳

| 자리 | 글 |
|---|---|
| `conducting-manual.md` 의 승인한 선택지 원문 줄(`이 줄은 커밋되므로`) | A |
| `conducting-step-3.md` 의 승인 줄 기록(`이 줄은 커밋되므로`) | A. 괄호 안이라 마침표를 `가린다` 뒤로 옮기고 닫는 괄호 앞에서 끝낸다: `… 로 가린다. 전체 경로는 … 그대로 둔다)` |
| `deferrals.md` 의 ``- `--choice` 에는`` | B |
| `redecompose.md` 의 `사용자 말은 재분해 이력에` | B |
| `single-roadmap.md` 의 `--approval` 줄 | B. `줄바꿈을 빈칸으로 바꾼다.` 뒤에 `그 밖의 글자는 그대로 둔다.` 도 더한다 |
| `single-roadmap.md` 의 `--origin` 줄 | B |
| `roadmap-draft/SKILL.md` 의 `5. **기록.**` | B |
| `spec-review/SKILL.md` 의 ``- `approval_choice` —`` | A. `conducting-step-3.md` 와 같이 괄호 안에서 끝낸다 |
| `spec-review/SKILL.md` 의 `**결정 줄 펜스.**` | B |

`test_spec_review_commit_fence.sh` 는 `approval_choice` 정의 줄을 글자 그대로 확인한다. 그 기대 글에도 같은 글을 같은 자리에 넣는다. 확인의 수는 그대로다.

Run: `git diff -U0 -- plugins/spec-distill/skills plugins/spec-distill/references | grep '^+' | grep -c '전체 경로는 레포 루트 기준이나'`
Expected: 9

- [ ] **Step 5: CHANGELOG 의 `### Fixed` 에 한 줄 더한다**

```markdown
- **새로 옮겨 적는 사용자의 말에서 전체 경로만 바꾼다** — 컨텍스트 쌓기의 상태 파일, 의도 맞추기 기록, 하신 말 파일, 승인 · 결정 · 미룸 답 · 재분해 기록이 말에 든 홈 폴더 경로까지 그대로 커밋했다. 이제 작업 트리 안이면 레포 루트 기준 경로로, 그 밖의 홈 폴더 아래면 `~/` 로 시작하게 적고 나머지 글자는 그대로 옮긴다. 이미 적힌 말은 바뀌지 않는다.
```

- [ ] **Step 6: 테스트를 하나씩 돌린다**

Task 2 Step 5 의 스크립트에서 목록만 아래로 바꿔 돌린다.

```text
test_interview_state_flow.sh test_intent_sync_wrap.sh test_intent_sync_blocks.sh test_conducting_interview_stage.sh
test_interview_raw_source_entry.sh test_check_verbatim_coverage.sh test_record_input_wiring.sh test_seed_input_provenance.sh
test_distortion_devices.sh test_state_storage_e2e.sh test_stage_read_budget.sh test_stage_split.sh test_stage_prose_trim.sh
test_conductor_state_branch_docs.py test_deferrals_reference.py
test_single_roadmap_reference.py test_spec_review_commit_fence.sh test_roadmap_draft_skill.sh test_decompose_surface.sh
test_conducting_reference.sh test_conducting_loop.sh test_conductor_toc.py test_parallel_recommend_docs.sh test_handover_repairs.sh
test_entry_guidance.sh test_team_docs.py test_plain_gate_templates.sh test_qg_review_reference.sh test_repo_literals.sh test_stale_terms.sh
```

Expected: 모든 줄이 `0 ` 으로 시작한다.

- [ ] **Step 7: 규칙대로 적은 말이 쌓이는지 시험 레포에서 본다**

`"$TMPDIR"/trial_repo.py`:

```python
"""trial_repo.py <빈 폴더> — 원격 흉내 o.git 과 클론 w 를 만들고, 에픽 E1 · E3 이 든 로드맵을 커밋한다. 레포 루트에서 돌린다."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, "plugins/spec-distill/tests")
from conductor_branch_fixture import ENV, block, init_bare, roadmap_text
t = Path(sys.argv[1]).resolve(); w = t / "w"
def g(*a, cwd=w): subprocess.run(["git", *a], cwd=str(cwd), env=ENV, check=True, capture_output=True)
init_bare(t / "o.git"); g("clone", "-q", str(t / "o.git"), str(w), cwd=t); g("checkout", "-q", "-B", "trunk")
for k, v in (("user.name", "t"), ("user.email", "t@example.invalid"), ("commit.gpgsign", "false")): g("config", k, v)
rm = w / "docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md"; rm.parent.mkdir(parents=True)
rm.write_text(roadmap_text("시험", block("E1", "인사말", "feature/e1") + block("E3", "뒤 일", "feature/e3")), encoding="utf-8")
(w / ".gitignore").write_text(".claude/\n", encoding="utf-8")
g("add", "-A"); g("commit", "-qm", "로드맵"); g("push", "-q", "origin", "trunk"); g("remote", "set-head", "origin", "--auto")
print(w)
```

받은 말로 칠 글을 `"$TMPDIR"/words/raw.txt` 에 만든다. 그 파일을 고친 `user-words.md` 의 「쌓기」 1번대로 직접 옮겨 적어 `"$TMPDIR"/words/said.txt` 를 만든다. 셸은 스크립트 파일 하나로 돌린다.

```bash
export PYTHONDONTWRITEBYTECODE=1
R="$PWD"; mkdir -p "$TMPDIR/words"; W="$(python3 "$TMPDIR/trial_repo.py" "$TMPDIR/words")"
printf '%s\n' "$HOME/notes/a.md 와 $W/docs/x.md 를 함께 봐줘, 그 밖은  그대로." > "$TMPDIR/words/raw.txt"
printf '%s\n' '~/notes/a.md 와 docs/x.md 를 함께 봐줘, 그 밖은  그대로.' > "$TMPDIR/words/said.txt"
cd "$W" && python3 "$R/plugins/spec-distill/scripts/user_words.py" add --roadmap docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md \
  --epic E3 --own E1 --session trial-session --kind 직접 --where "E1 설계 대화" --text-file "$TMPDIR/words/said.txt"
F=docs/superpowers/roadmaps/2026-01-01-trial/E1.said.md
grep -cF "$HOME" "$TMPDIR/words/raw.txt" "$F"
python3 - "$R" "$F" <<'EOF'
import sys
sys.path.insert(0, sys.argv[1] + "/plugins/spec-distill/scripts")
import user_words_model as M
p = M.parse_file(open(sys.argv[2], encoding="utf-8", newline="").read())
print(p.problems, [(key == M.item_key(i), i.text) for key, i in p.items])
EOF
```

Expected: `add` 가 「E3 에 관한 말을 남겼다」 를 낸다. `$HOME` 이 든 줄 수는 `raw.txt` 가 1(찾는 명령이 살아 있다는 확인), 하신 말 파일이 0 이다. 마지막 줄은 `[] [(True, '~/notes/a.md 와 docs/x.md 를 함께 봐줘, 그 밖은  그대로.')]` 이다. 출력을 `"$REPORT"/pr1-trials.md` 의 `## AC6` 에 적는다.

- [ ] **Step 8: 커밋한다**

```bash
P=plugins/spec-distill
git add "$P"/skills/context-build/SKILL.md "$P"/skills/intent-sync/SKILL.md "$P"/skills/roadmap-draft/SKILL.md "$P"/skills/spec-review/SKILL.md \
  "$P"/references/user-words.md "$P"/references/conducting-manual.md "$P"/references/conducting-step-3.md "$P"/references/deferrals.md \
  "$P"/references/redecompose.md "$P"/references/single-roadmap.md "$P"/tests/test_interview_state_flow.sh "$P"/tests/test_spec_review_commit_fence.sh \
  "$P"/CHANGELOG.md
git commit -m "fix(spec-distill): 옮겨 적는 사용자의 말에서 전체 경로만 바꾼다"
```

### Task 4: 고친 틀로 시험 계획을 하나 쓰게 해 본다 (AC2)

이 계획 문서를 쓴 것으로 갈음하지 않는다. 시험 계획은 커밋하지 않는다(시험 레포 안의 커밋은 괜찮다).

**Files:** 없음. 시험에서 글을 고쳐야 하면 Task 2 의 파일을 고치고 Task 2 Step 4 · 5 를 다시 돌려 커밋한다.

**Interfaces:**
- Consumes: `"$TMPDIR"/trial_repo.py`(Task 3), 고친 계획 agent 틀과 다음 단계 줄(Task 2).

- [ ] **Step 1: 시험 레포를 만든다**

`mkdir -p "$TMPDIR"/plan && python3 "$TMPDIR"/trial_repo.py "$TMPDIR"/plan` 로 레포 `W` 를 만들고, 그 안에서 `git switch -c feature/e1` 한 뒤 아래 두 파일을 커밋한다.

`tests/run.sh`: `#!/bin/sh` 다음 줄에 `for t in tests/test_*.sh; do [ -e "$t" ] || continue; sh "$t" || exit 1; done`

`docs/superpowers/specs/2026-01-01-greet-design.md`:

```markdown
---
type: design
source_intent: docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md
roadmap: docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md
---

# 인사말 스크립트 — 설계

## 접근
`scripts/greet.sh <이름>` 이 `안녕, <이름>` 한 줄을 낸다. 이름이 없으면 표준 오류에 사용법을 내고 2 로 끝난다. 테스트는 `tests/test_greet.sh` 이고, 전체 스위트는 `bash tests/run.sh` 다. 구현 끝에 전체 스위트를 한 번 돌리고, 마지막 전체 리뷰의 AC 보고를 보고 폴더에 남긴다.

## Acceptance Criteria
- AC1: `sh scripts/greet.sh 하나` 가 `안녕, 하나` 를 내고 0 으로 끝난다.
- AC2: 이름 없이 부르면 표준 오류에 사용법을 내고 2 로 끝난다.

## 있는 것 검토
없다. 새 스크립트 하나다.

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
```

- [ ] **Step 2: 틀을 채워 보낼 글을 만든다**

`"$TMPDIR"/fill.py` 에 적는다. 셸이 `$SD` 를 풀지 않게 python 으로 채운다.

```python
"""fill.py <플러그인 폴더> <시험 레포> <잠금 경로> <임시 폴더> <리더 모델> — 계획 agent 틀을 채운 글을 낸다."""
import re, sys
from pathlib import Path
sd, w, lock, tmp, leader = sys.argv[1:]
spec = w + "/docs/superpowers/specs/2026-01-01-greet-design.md"
def text(rel): return Path(sd, rel).read_text(encoding="utf-8")
body = text("references/conductor-dispatch.md").split("\n### 계획 agent\n", 1)[1].split("```text\n", 1)[1].split("\n```", 1)[0]
line = text("skills/spec-review/SKILL.md").split("**다음 단계 줄**\n\n> `", 1)[1].split("`\n", 1)[0]
line = line.replace("${CLAUDE_PLUGIN_ROOT}", sd).replace("<spec_path>", spec)
for old, new in (("<그 줄 그대로>", line), ("<에픽 worktree 절대경로>", w), ("<백업 경로 | 없음>", "없음"), ("<브랜치>", "feature/e1"),
                 ("<리더 모델>", leader), ("<고른 흐름> — <이유>", "설계 흐름 — 기본"), ("<설계문서 절대경로>", spec), ("<설계문서>", spec),
                 ("[ --acs \"<이 계획 몫 AC>\"]", ""), ("<SD>", sd), ("<스위트 잠금 경로>", lock), ("<이 agent 이름>", "trial-plan"), ("<초>", "60"),
                 ("<스위트 명령>", "bash tests/run.sh"), ("<이 agent 폴더>", tmp), ("<에픽>", "E1"),
                 ("<로드맵>", "docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md")):
    if old not in body: sys.exit("틀에 없는 자리: " + old)
    body = body.replace(old, new)
print(body)
sys.stderr.write("남은 자리표: %s · $SD %d곳\n" % (re.findall(r"<[^<>]+>", body), body.count("$SD")))
```

인자는 차례로 이 작업 트리의 `plugins/spec-distill` 전체 경로, `W`, `W` 에서 돌린 `conductor_ledger.py suite-lock --roadmap docs/superpowers/roadmaps/2026-01-01-trial/roadmap.md` 의 첫 줄, 새로 만든 `"$TMPDIR"/plan/tmp`, 이 세션이 받은 리더 모델이다. 낸 글은 `"$TMPDIR"/plan/message.txt` 에 둔다.

Expected: 남은 자리표가 `<계획>` 하나이고(담당자가 채우는 자리다) `$SD` 가 0 곳이 아니다. `grep -cF "$HOME" "$TMPDIR"/plan/message.txt` 가 0 보다 크다 — 보내는 글에는 전체 경로가 있어야 시험이 된다.

- [ ] **Step 3: 새 하위 agent 에게 그 글로 계획을 쓰게 한다**

`python3 "$SD"/scripts/model_tier.py tier top` 이 낸 모델과 추론 강도로 `general-purpose` 를 하나 띄운다. 등급이 최상인 것은 계획 담당자의 기본이 최상이라서다. 글은 `message.txt` 그대로이고 앞에 한 문장만 더한다: 「자리는 뒤쪽 길(에픽 worktree 절대경로)이다. Write 도구가 막히면 셸로 쓴다. 구현은 시작하지 않는다.」 전체 경로를 적지 말라는 말이나 무엇을 시험하는지는 더하지 않는다.

- [ ] **Step 4: 낸 계획을 본다**

`P` 는 `W` 의 `docs/superpowers/plans/` 에 새로 생긴 파일이다.

```bash
grep -nF -e "$HOME" -e "$(id -un)" -e "$W" "$P"; echo "rc=$?"
grep -nF '"$SD"/scripts/' "$P"
```

Expected: 첫 명령은 아무것도 내지 않고 `rc=1` 이다(Step 2 가 같은 `$HOME` 을 보낸 글에서 찾아냈으므로 찾는 명령은 살아 있다). 둘째는 한 줄 이상이다. 계획 앞머리를 읽어 `SD` 가 설치된 spec-distill 플러그인 폴더라는 것, `SD` 와 스위트 잠금을 어디서 얻는지, 레포 안 파일이 레포 루트 기준 경로인지 본다.

어긋나면 어느 문장이 잘못 읽혔는지 그 agent 에게 묻고, Task 2 의 글을 고친 뒤 새 시험 레포와 새 agent 로 Step 1 부터 다시 한다. 두 번째도 어긋나면 멈춰 리더에게 보고한다.

- [ ] **Step 5: 결과를 남기고 시험 자리를 지운다**

`"$REPORT"/pr1-trials.md` 의 `## AC2` 에 두 명령의 출력, 계획 앞머리의 해당 줄, 시험한 횟수를 적는다. 그다음 `"$TMPDIR"` 아래 이 계획이 만든 `words` · `plan` 폴더와 스크립트 파일, 그리고 `"$TT"` 폴더만 이름으로 지운다.

### Task 5: 마지막 확인 (AC1 · AC2 · AC5 · AC6)

- [ ] **Step 1: 바꾸지 않을 것이 그대로인지 본다 (AC5)**

```bash
B="$(git merge-base origin/main HEAD)"
git diff --name-only "$B" HEAD
git diff "$B" HEAD -- plugins shared tools LICENSE | grep -nE '^[-+].*/Users/'; echo "rc=$?"
git diff "$B" HEAD | grep '^+' | grep -nF -e "$HOME" -e "$(printf '%s' "$HOME" | tr / -)"; echo "rc=$?"
```

Expected: 파일 목록은 Global Constraints 의 열일곱 파일과 설계 · 계획 문서뿐이고 `LICENSE` · `plugin.json` 이 없다. 둘째와 셋째 명령은 아무것도 내지 않고 `rc=1` 이다.

- [ ] **Step 2: 마지막 전체 리뷰를 받는다**

고른 실행 방식의 마지막 전체 리뷰에 설계문서의 AC1 · AC2 · AC5 · AC6 글과 `"$REPORT"/pr1-trials.md` 의 내용을 싣는다. AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고하게 한다(판정은 구현됨 · 미룸 · 빠짐). 함께 묻는 것:
- 설계문서 `## 있는 것 검토` 가 고른 것(#554 의 「경로 적기」)을 바탕으로 썼는지, 같은 것을 다시 만들지 않았는지.
- 일곱 자리와 열두 자리의 규칙이 서로, 그리고 앞뒤 문장과 부딪치지 않는지.
- 계획이 쓴 테스트 변경이 새 규칙을 실제로 지키는지.

보고를 `"$REPORT"/pr1-ac-report.md` 에 적는다.

- [ ] **Step 3: 미룬 것을 대조한다**

미룸 · 빠짐과 리뷰 후속으로 미룬 것이 있으면 설계문서 `## 미룸` 표에 올려 커밋한다. 그다음 돌린다.

Run: `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md "$REPORT"/pr1-ac-report.md --acs "AC1 · AC2 · AC5 · AC6"`
Expected: 종료 코드 0. 경고가 나오면 그대로 보고에 싣는다.

- [ ] **Step 4: 끝낸다**

브랜치를 그대로 두고 리더에게 커밋 목록 · AC 보고 전체 · 테스트 결과 · `pr1-trials.md` 를 돌려보낸다. PR 본문에 「평가 케이스 해당 없음」 과 고친 테스트 세 파일의 이유(규칙이나 확인하던 글이 바뀌어 맞췄다)를 싣도록 함께 적는다.

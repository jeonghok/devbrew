# 새 형식을 해 보고 켜기 — 계획 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 새 형식(`layout: team`)을 말한 로드맵이 만들기부터 끝내기까지 새 형식의 길로만 간다. 기본값은 바꾸지 않는다.

**Architecture:** 생성기 · 시작 묶음 · 결과 대조는 이미 새 형식을 안다. 이 계획은 그 앞뒤의 빈 곳을 잇는다 — 표 세기와 커밋 · PR 펜스, 하나짜리 길의 형식 인자, 하신 말 파일 싣기, 미룸 답 · 넘김 확인 · 끝내기 관문, 읽기 실패의 까닭. 판단이 드는 일(승인 뒤 고침 모으기 · 재분해의 종료 코드 4)은 스크립트가 아니라 지침으로 둔다.

**Tech Stack:** Python 3.9(표준 라이브러리) · bash 3.2 와 zsh 에서 도는 펜스 · `unittest` · `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-25-team-layout-default-design.md`

**범위:** AC1 – AC12. AC13 과 계획 2(AC14 – AC16)는 여기 없다.

## Global Constraints

- **실행 방식.** Subagent-driven(사용자 2026-12-25 「그래」) — `superpowers:subagent-driven-development`. 과제마다 새 구현 agent 와 새 리뷰어, 끝에 브랜치 전체 리뷰다.
- **시작 조건.** 이 계획의 「지금 글」 은 커밋 `2a53b888f` 의 것이다. 줄 번호는 쓰지 않는다 — 구절로 찾는다.
  - Task 1 · 7 · 10: #553 · #547 · #549 · #557 이 머지된 기본 브랜치(`acb7f9189` 이후)를 이 브랜치에 합친 뒤 시작한다. 셋 가운데 7 → 10 은 차례로 한다(같은 파일을 고친다).
  - 나머지: #540 · #550 · #548 이 머지된 기본 브랜치를 한 번 더 합친 뒤 시작한다.
- **정비 E7 과의 경계.** Task 12 의 걷기와 이 PR 의 머지만 정비 E7 첫 PR(새 형식 수리 아홉 · 막힘 파일의 정본 경로)이 머지된 뒤다. 나머지 과제는 기다리지 않는다. 45-RC3 · 45-RC4 는 이 계획이 고치고(Task 10), 빈 수용 기준 절(45-RC2)은 정비 E7 둘째 PR 이 고친다.
- **설계에 없어 계획이 정한 다섯**(사용자 2026-12-25 「그래」 로 승인): `check --out` 이 에픽마다의 원문과 맡지 않은 줄을 낸다(Task 1) · `common-docs` 명령(Task 2) · 하나짜리 길에서 짧은 brief 를 먼저 커밋한다(Task 3) · `defer-answer --roadmap`(Task 7) · 「검사 불가」 첫 줄은 결과 파일 이름(Task 9).
- 새 형식은 사용자가 말했을 때만이다. 말하지 않았으면 옛 형식이고 묻지 않는다. 옛 형식의 명령 · 산출물 · 출력은 바뀌지 않는다.
- `REVIEW.md` 의 글, `job_guard.py`, `roadmap_write.py update` 의 동작, 넘김 줄의 첨부는 고치지 않는다. 종료 코드는 `team_check.py` 의 읽기 실패만 바꾼다.
- 스크립트의 출력과 오류에는 확인한 사실만 담는다. 모델이 사용자에게 말하는 방식을 정하는 글, 지침 글을 글자로 확인하는 테스트를 새로 더하지 않는다.
- `skills/roadmap-draft/` 의 글에는 AC 번호 · 날짜 · 판 번호를 쓰지 않는다(`test_stage_prose_trim.sh` 가 막는다).
- `deferrals.md` 는 지금 285줄이다. 300줄을 넘으면 맨 앞에 차례를 둔다(`docs/plugin-authoring.md`). 넘기지 않는 것을 먼저 한다.
- 테스트는 과제마다 적힌 것(고친 파일을 덮는 것)만, 한 번에 하나씩, 1분 부하가 25 아래일 때 돌린다. 전체 테스트는 돌리지 않는다 — 머지 전에 리더 쪽에서 한 번 돌린다. 명령에 `LC_ALL` 을 붙이지 않는다. 한글 옆의 셸 변수는 중괄호로 감싼다. 새 셸 테스트는 실행 비트(100755)로 커밋한다.
- 판 올림은 spec-distill 과 quality-gates 둘 다다(`shared/settings/` 를 둘 다 싣는다). 번호는 머지할 때 기본 브랜치 판 위의 다음 번호다. 브랜치에서 `plugin.json` 을 고치지 않고 두 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 커밋은 경로를 대서 한다. 커밋 메시지는 Conventional Commits 에 설명은 한국어다.

## Review Focus

1. 역할 문서 하나만 기본 브랜치에 있는 레포 — 없는 것만 커밋 · PR 범위에 들고, 사용자가 고친 있는 문서는 끌려 들어가지 않는다 → Task 2
2. 하나짜리 `make` 가 원자료를 쓴 뒤 생성에서 실패 — 상태 파일과 폴더가 부르기 전 그대로다 → Task 3
3. `said.md` 가 작업 폴더에만 있고 커밋되지 않음 — 묶음이 싣지 않는다(담당자가 못 읽을 경로를 주지 않는다) → Task 5
4. 미룸 답을 버림 → 새 에픽 → 다시 버림으로 바꿈 — 마지막 답이 읽힌다 → Task 7
5. `--giver` 와 `--spec` 의 과제가 다름 — 쓰지 않고 멈춘다(상태 계산이 못 찾는 키가 적히지 않게) → Task 7

## 테스트할 자리

설계문서에 이 절이 없어 여기 둔다(`docs/testing.md`).

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `roadmap_write.py check` | 형식을 주면 범위 칸이 있는 표를 센다 · 맡지 않은 줄을 낸다 | 표 읽기와 셈을 잡는다 · 범위를 잘 골랐는지는 못 잡는다 | `test_roadmap_write_check.py` · `test_team_write.sh` |
| `roadmap-commit` · `roadmap-pr` 펜스 | 새로 깐 공통 문서가 함께 커밋되고 `ONLY` 다 | bash · zsh 의 실제 실행을 잡는다 · 진짜 GitHub 은 못 잡는다 | `test_finish_commit_roadmap.sh` · `test_finish_pr_merge.sh` |
| `single_roadmap.py make` | 형식을 주면 과제 하나짜리 팀 폴더가 생긴다 · 실패하면 그대로다 | 끝에서 끝(옮기기 · 승인 · 계획 묶음)을 잡는다 · 대화의 차례는 못 잡는다 | `test_single_roadmap.py` · `test_single_roadmap_team.sh`(새로) |
| `roadmap_write.py update` | 과제 브랜치가 합쳐진 뒤에 0 이다 | 종료 코드를 잡는다 · 지침을 따랐는지는 못 잡는다 | `test_team_write.sh` |
| `start_bundle.py` | 하신 말 파일이 `읽을 것` 에 있다 | 경로를 잡는다 · 담당자가 읽었는지는 못 잡는다 | `test_start_bundle.sh` |
| `start_bundle.py` 의 관문 | `결정` 줄은 승인을 낡게 하지 않고 본문은 낡게 한다 | 판의 셈을 잡는다 | `test_human_gate.sh` |
| `ledger defer-answer` · `handoff-confirm` · `finish-check` | 새 형식의 자리에 적고 0 · 1 · 3 을 낸다 | 적은 줄을 상태 계산이 읽는지까지 잡는다 | `test_deferral.py` · `test_handoff_states.py` · `test_team_status.sh` · `test_team_coverage.sh` |
| `team_layout.py check` | 끊어진 링크 1 · 읽기 실패 3, 까닭 | 권한 · 링크를 잡는다 · 디스크 고장은 못 잡는다 | `test_team_write.sh` |
| `job_results.py check` | 「검사 불가」 의 첫 줄이 한 꼴이다 | 첫 줄과 사유 줄을 잡는다 | `test_job_results.sh` |
| `roadmap_status.py --json` | 파일이 아닌 경로 · 끊어진 링크 · 읽기 실패의 사유가 실제 까닭이다 | 사유 글과 종료 코드를 잡는다 · 디스크 고장은 못 잡는다 | `test_team_status.sh` |

## 할 것 없음 — 지금 코드가 이미 하는 것

- **AC5 의 앞 절반**(이 브랜치의 INTENT.md 를 고친 뒤 같은 표가 0): `test_team_write.sh` 의 「INTENT.md 를 고친 뒤 같은 표: rc 0」 이 이미 지킨다. 남은 것은 과제 브랜치가 합쳐지는 경우뿐이다(Task 4).
- **AC7 의 `said.md`**: `test_job_results.sh` 의 `g-said` 가 결과 대조와 받음을 이미 지킨다. 남은 것은 `said-table.md` 와 예약 밖 변경이다(Task 5).
- **`gone_specs.py`**: 새 형식은 과제마다 설계가 `design.md` 하나라, 사라지면 `deferral._lost_documents` 가 「설계문서를 찾지 못해」 로 알린다. 고치지 않는다.

## 과제의 차례

| 무리 | 과제 | 주로 고치는 파일 |
|---|---|---|
| 만들기 | 1 → 2 → 3 | `roadmap_write.py` · `team_write.py` · `team_layout.py` · roadmap-draft · `single_roadmap.py` |
| 재분해 | 4 | `redecompose.md` |
| 전하기 | 5 → 6 | `start_bundle.py` · 역할 문서 · `conducting-team.md` · `conductor-dispatch.md` |
| 미룬 일 | 7 → 8 | `deferral.py` · `roadmap_model.py` · 걸음 지시서 |
| 까닭 | 9 · 10 | `team_check.py` · `job_results.py` / `roadmap_status.py` · `team_status.py` |
| 끝 | 11 → 12 | CHANGELOG · README · 걷기 |

시작 조건이 갈라 놓은 것 말고는 무리끼리 기다리지 않는다. 다만 `team-files.md` 를 5 · 7 · 8 · 9 가, `team_layout.py` 를 2 · 5 가, `conducting-team.md` 를 6 · 8 이, `roadmap_status.py` · `roadmap_model.py` · `test_team_status.sh` 를 7 · 10 이 함께 고친다(절과 함수는 다르다).

---

### Task 1: 표 세기가 새 형식의 표를 읽는다

**AC:** AC2 · AC1(승인 화면이 쓰는 출력)

**Files:**
- Modify: `plugins/spec-distill/scripts/roadmap_write.py`(`check_counts` · `cmd_check` · `build_parser`) · `plugins/spec-distill/scripts/team_write.py`(`range_screen` 곁)
- Test: `plugins/spec-distill/tests/test_roadmap_write_check.py` · `plugins/spec-distill/tests/test_team_write.sh`

**Interfaces:**
- Consumes: `roadmap_render.parse_table(text, layout=None)` · `team_write.range_screen(top, team, rows) -> list` · `team_files.byte_lines` · `team_files.parse_original`
- Produces: `check_counts(brief, audit, table_text, layout=None) -> dict` · `check --layout team`(`choices` 는 `team_layout.LAYOUTS`) · `check --out <로드맵 폴더>`(`--layout team` 과 함께만, 아니면 2) · `team_write.unclaimed_screen(top, team, rows) -> list`

`--out` 이 있으면 `roadmap-table:` 줄 뒤에 `range_screen` 의 줄과 `unclaimed_screen` 의 줄을 낸다. 맡지 않은 줄은 원자료 사본에서 어느 묶음 행의 범위에도 들지 않은 줄 가운데 구간의 출처 줄과 빈 줄을 뺀 것이다. 하나도 없으면 아무 줄도 내지 않는다. 종료 코드는 바꾸지 않는다. 범위가 사본 밖이거나 사본을 읽지 못하면 `roadmap-table: UNKNOWN <사유>` 와 1 이다.

- [x] **Step 1: 실패하는 테스트를 쓴다** — `test_roadmap_write_check.py` 의 `Check` 에. `run_check` 는 끝에 `*extra` 를 받아 명령에 붙인다.

```python
    TEAM_HEAD = HEAD + " 지시 원문 범위 |"

    def team_table(self, *rows):
        return "# state\n\n## 분해안\n\n%s\n%s---|\n%s\n" % (self.TEAM_HEAD, SEP, "\n".join(rows))

    def test_team_table_is_counted(self):
        text = self.team_table(P1 + " 없음 |", E1 + " 2–4 |", E2 + " 5–5 |")
        rc, out = self.run_check(brief(), AUDIT, text, "--layout", "team")
        self.assertEqual((rc, out.splitlines()[1]), (0, "roadmap-table: OK 미배정 0 · 고아 0 · 모르는 번호 0"), out)

    def test_team_table_without_the_flag_is_unknown(self):   # 지금 그대로
        rc, out = self.run_check(brief(), AUDIT, self.team_table(P1 + " 없음 |", E1 + " 2–4 |", E2 + " 5–5 |"))
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-table: UNKNOWN", out)

    def test_out_needs_the_team_layout(self):
        self.assertEqual(self.run_check(brief(), AUDIT, TABLE_ALL, "--out", str(self.dir))[0], 2)
```

`test_team_write.sh` 에는 `t1` 의 원자료가 선 자리 뒤에 한 묶음을 더한다. 표는 그 파일의 `cell` 로 E1 의 범위를 한 줄 줄여 만든다.

```bash
tcheck() { (cd "$W" && python3 "$RW" check --layout team --out "${RD}t1" --brief docs/iv/t-brief-interview.md \
  --audit docs/iv/t-brief-interview.audit.md --plan-table "$1") > "$T/out.txt" 2>&1; echo $?; }
```

단언: 종료 코드 0 · `E1 지시 원문` 줄 바로 뒤가 `sed -n '<범위>p' "$O"` 와 같다 · 줄인 한 줄의 글이 「맡지 않은 줄」 머리 아래에 있다 · 줄이지 않은 범위로 모두 덮은 표에는 그 머리가 없다(짝) · `<!-- 출처: ` 줄은 맡지 않은 줄로 나오지 않는다.

- [x] **Step 2: 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_roadmap_write_check.py`. 기대: 새 `--layout` 사례가 종료 코드 2(`unrecognized arguments: --layout team`)로 실패.
- [x] **Step 3: 위 서명대로 구현한다.** `--layout` 의 `choices` 는 `create` 의 것과 같다.
- [x] **Step 4: 통과를 본다** — 위 명령, 그다음 `bash plugins/spec-distill/tests/test_team_write.sh`.
- [x] **Step 5: 커밋** — `feat(spec-distill): 표 세기가 새 형식의 범위 칸을 읽는다`

뒤집힐 것: 없음(`--layout` 을 주지 않은 출력은 그대로다).

### Task 2: 「로드맵 잡기」 가 새 형식으로 만들고 커밋하고 올린다

**AC:** AC1 · AC3

**Files:**
- Modify: `shared/settings/team_layout.py` · `plugins/spec-distill/scripts/team_write.py`(`seed_common`) · `plugins/spec-distill/scripts/roadmap_write.py`(명령 하나) · `plugins/spec-distill/skills/roadmap-draft/SKILL.md` · `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`
- Test: `plugins/spec-distill/tests/test_team_write.sh` · `test_finish_commit_roadmap.sh` · `test_finish_pr_merge.sh`

**Interfaces:**
- Produces: `team_layout.common_docs(roadmaps_dir: str) -> tuple` — 역할 문서 둘과 `HANDBOOK.md` 의 레포 상대 경로. `seed_common` 과 `team_check.check_tree` 의 공통 셋도 이것을 쓴다.
- Produces: `roadmap_write.py common-docs --roadmap <로드맵 경로> --base <ref>` — 로드맵 머리말이 `layout: team` 이면 공통 셋 가운데 작업 트리에 있고 `<ref>` 에 없는 것을 레포 상대 경로로 한 줄씩 낸다. 옛 형식이면 아무 줄도 없다. 0 · 읽지 못하면(로드맵 · `<ref>` · git) 표준 오류에 까닭과 3.

- [x] **Step 1: 실패하는 테스트를 쓴다**
  - `test_team_write.sh`: 공통 셋이 기본 브랜치에 없으면 세 줄 · `worker/CLAUDE.md` 만 올린 뒤에는 나머지 두 줄이고 그 파일은 없다(Review Focus 1) · 옛 형식 로드맵이면 빈 출력과 0 · 없는 `--base` 면 3.
  - `test_finish_commit_roadmap.sh`: 새 형식 로드맵에서 커밋 펜스를 돌리면 `git show --name-only HEAD` 에 공통 셋이 있다 · 다시 돌리면 「이미 커밋돼 있다」 · 생성만 하고 끊긴 뒤 새 셸에서 돌려도 셋이 있다 · 옛 형식 로드맵 옆에 손으로 둔 `HANDBOOK.md` 는 커밋되지 않는다(짝).
  - `test_finish_pr_merge.sh`(bash · zsh 두 셸의 루프 안): 그 커밋의 PR 펜스가 `roadmap-pr-files: ONLY` · 생성기가 쓰지 않은 파일 하나를 더하면 `MIXED` 이고 그 파일 이름이 나온다 · 공통 셋이 이미 기본 브랜치에 있는데 이 PR 이 고쳤으면 `MIXED`.
- [x] **Step 2: 실패를 본다** — 세 파일을 하나씩 `bash plugins/spec-distill/tests/<파일>`. 기대: 명령 없음(2)과 커밋에 셋이 없음, `MIXED`.
- [x] **Step 3: `common_docs` 와 `common-docs` 를 만든다.** 기본 브랜치에 있는지는 `team_check._has_path` 처럼 그 ref 의 트리로 본다.
- [x] **Step 4: 두 펜스에 넣는다.** 경로 목록을 위치 인자에 담는다 — bash 와 zsh 가 낱말을 다르게 나누므로 따옴표 없는 변수로 넘기지 않는다. 아래 꼴은 두 셸에서 빈칸 든 경로와 빈 목록으로 돌려 봤다.

```bash
set --
while IFS= read -r p; do [ -z "$p" ] || set -- "$@" "$p"; done <<DEVBREW_COMMON_EOF
${common}
DEVBREW_COMMON_EOF
```

  - `roadmap-commit`: `common` 은 기본 브랜치 판정 뒤 `common-docs --roadmap "$r7" --base "refs/remotes/origin/${def}"` 의 출력이다. 3 이면 다른 멈춤과 같은 꼴로 「커밋하지 않았다」 를 낸다. `"$@"` 를 `path-inside` · `status` · `add` · `commit --only` 네 곳과 `FILES` 에 더한다.
  - `roadmap-pr`: 같은 목록을 `":(exclude,literal)${p}"` 로 담아 `extra=` 의 `diff` 끝에 더한다. 3 이면 `roadmap-pr-files: UNKNOWN` 갈래로 간다. 목록이 비지 않았으면 `ONLY` 의 사람 줄은 「이 PR 은 의도 폴더와 로드맵 폴더의 파일, 새로 까는 공통 문서만 담는다.」 이다. 비었으면 지금 줄 그대로다.
- [x] **Step 5: `SKILL.md` 의 글을 고친다**(새 형식에서만 더하는 일로 쓴다. 옛 형식의 걸음은 그대로 둔다).
  - 고르는 법: 사용자가 새 형식(`layout: team`)으로 해 달라고 말했을 때만 새 형식이다. 말하지 않았으면 옛 형식이고 묻지 않는다. 「다시 불렀을 때」 는 표에 「지시 원문 범위」 칸이 있으면 새 형식으로 잇는다.
  - 나누기 전: `roadmap_write.py original --brief … --out <로드맵 폴더>`. 이미 있으면 같은 명령이 쓰지 않고 0 을 낸다.
  - 표: 끝에 「지시 원문 범위」 칸을 더해 에픽마다 `intent/original.md` 의 줄 범위를 적는다. 결정 행은 「없음」. 「브랜치」 종류를 쓰지 않는다.
  - 표 세기: `check` 에 `--layout team --out <로드맵 폴더>`. 승인 화면에 그 출력의 에픽마다의 원문과 맡지 않은 줄을 표와 함께 보인다.
  - 생성: `create` 에 `--layout team`. 「spec 하나로」 를 골랐으면 `single_roadmap.py make` 에 `--layout team`.
- [x] **Step 6: 통과를 본다** — Step 2 의 셋, 그다음 `test_roadmap_draft_skill.sh` · `test_stage_prose_trim.sh` · `test_stage_read_budget.sh` · `python3 -m unittest plugins/spec-distill/tests/test_team_layout.py`. 줄 수 상한은 1587 이고 지금 두 파일은 566 줄이다.
- [x] **Step 7: 커밋** — `feat(spec-distill): 로드맵 잡기가 새 형식으로 만들고 공통 문서를 함께 올린다`

뒤집힐 것

| 파일과 단언 | 옛 기대 | 새 기대 |
|---|---|---|
| `test_roadmap_draft_skill.sh` 의 `lacks "$SK" '--layout'` | SKILL.md 전체에 `--layout` 이 없다 | 생성 펜스에만 없다(옛 형식의 명령이 그대로인지 본다) |

`test_finish_pr_merge.sh` 의 사람 줄 단언(「이 PR 은 의도 폴더와 로드맵 폴더의 파일만 담는다.」)은 옛 형식 픽스처라 그대로다.

### Task 3: 하나짜리 길의 새 형식

**AC:** AC4

**Files:**
- Modify: `plugins/spec-distill/scripts/single_roadmap.py`(`cmd_make` · `_generate` · `build_parser` · 첫 docstring) · `plugins/spec-distill/references/single-roadmap.md`
- Create: `plugins/spec-distill/tests/test_single_roadmap_team.sh`(100755)
- Test: `plugins/spec-distill/tests/test_single_roadmap.py`

**Interfaces:**
- Consumes: Task 2 의 `team_layout.common_docs` · `roadmap_write.py original --brief --out` · `create --layout team` · `roadmap_render.format_table(rows, layout)`(`## 분해안` 머리까지 낸다)
- Produces: `single_roadmap.py make … --layout team` — 첫 줄은 지금처럼 `single-roadmap: CREATED <로드맵 레포 상대경로>`

- [x] **Step 1: 실패하는 테스트를 쓴다** — `test_single_roadmap.py` 에 `class MakeTeam`. 픽스처는 `Make` 의 `place` · `make` · `refused` · `on_branch` 를 쓰되, `init_bare` 로 만든 origin(기본 브랜치 `trunk`, `origin/HEAD` 를 세운다)에 첫 커밋을 올리고 brief · audit · 상태 파일을 작업 브랜치에 커밋한 레포를 사례마다 새로 세운다 — origin 이 없으면 `create` 가 「기본 브랜치를 몰라」 로 멈춘다.

```python
    def test_make_team(self):
        rc, out = self.make(*self.SAY, "--layout", "team")
        self.assertEqual((rc, out.splitlines()[0]), (0, "single-roadmap: CREATED " + RM), out + self.err)
        text = (self.root / RM).read_text(encoding="utf-8")
        self.assertIn("\nlayout: team\n", text)
        team = (self.root / RM).parent
        total = (team / "intent/original.md").read_bytes().count(b"\n")
        self.assertIn("- 범위: intent/original.md 1–%d행" % total, (team / "jobs/E1/INTENT.md").read_text(encoding="utf-8"))

    def test_make_team_with_a_spec_is_a_bundle_row(self):   # 새 형식의 생성기는 「브랜치」 행을 거절한다
        self.on_branch("feature/work", self.SPEC)
        rc, out = self.make(*self.SAY, "--layout", "team", "--spec", self.SPEC, "--branch", "feature/work")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- 브랜치: feature/work", self.block())
        self.assertNotIn("- spec: " + self.SPEC, self.block())

    def test_make_team_failure_leaves_nothing(self):   # Review Focus 2 — 원자료는 써지고 생성에서 멈춘다
        git(self.root, "remote", "remove", "origin")
        self.assertIn("생성기가 실패했다", self.refused("--layout", "team"))

    def test_make_team_refuses_an_uncommitted_brief(self):
        self.brief.write_bytes(BRIEF_BYTES + b"\n")
        self.assertIn("커밋되지 않은 변경이 있다", self.refused("--layout", "team"))
```

`test_single_roadmap_team.sh` 는 `fixtures/team_repo.sh` 의 도우미로 끝에서 끝을 걷는다: 작업 브랜치에 설계문서 → 로드맵 worktree 에서 `short-brief` → 커밋 → `make --spec --layout team` → 커밋 · 기본 브랜치에 합침 → 작업 브랜치에 기본 브랜치 합침 → `git mv` → 머리와 번호 대조 표 → 커밋 → `claim` → `approved "spec 승인" E1`. 단언: 옮긴 뒤 승인 전 `bundle --job E1 --stage plan --plan 1` 은 1 이고, 승인 뒤 0 이며 `읽을 것` 에 `design.md` 가 있다 · `check_bundle_coverage.py <sources.md> <design.md>` 가 0 이다.

- [x] **Step 2: 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py`. 기대: `unrecognized arguments: --layout team`.
- [x] **Step 3: 구현한다.** 한 거래 안에서 `original` → 사본의 줄 수 n → 행 하나(`KIND_BUNDLE`, 범위 `[(1, n)]`) → 상태 파일 → `create --layout team` 차례로 간다. 되돌릴 새 파일에 `original` 과 `create` 가 만들 수 있는 것을 모두 적는다: 팀 폴더 아래 전부와 `common_docs` 가운데 부르기 전에 없던 것. 실패 사유는 부른 명령의 글 그대로다. `--layout` 이 없으면 지금 길 그대로다.
- [x] **Step 4: `single-roadmap.md` 를 고친다.**
  - 두 길의 `make` 에: 사용자가 새 형식을 말했으면 `--layout team` 을 붙인다.
  - 「바로 설계한 일」 의 새 형식 차례를 한 절로 둔다.
    1. 「2. 짧은 brief」 뒤, `make` 앞에 로드맵 worktree 에서 brief · audit · 상태 파일을 커밋한다. 원자료 사본이 커밋된 출처만 받는다.
    2. 「4. 설계문서」 에서는 `roadmap:` 만 적어 커밋하고 승인 줄을 적지 않는다. 승인은 5 에서 받는다.
    3. 로드맵 PR 이 머지되면 작업 브랜치에 기본 브랜치를 합친다.
    4. 설계문서를 `git mv` 로 `jobs/E1/design.md` 로 옮기고 머리의 `source_intent` 를 그 과제의 INTENT.md 로 바꾼다. `## 번호 대조` 표가 없고 번호 파일(`sources.md`)에 번호가 있으면 표를 채운다. 번호가 없으면 만들지 않는다. `check_bundle_coverage.py <sources.md> <design.md>` 로 빠진 번호를 보고 커밋한다.
    5. 리더가 옮긴 문서로 `spec 승인` 을 묻는다. 이미 승인된 문서여도 한 번 더 묻는다 — 승인은 파일의 판에 묶이고 이름이 바뀐 것을 따라가지 않는다.
  - 끝 문장 「바로 설계한 일은 설계문서에 승인 줄이 있으므로 …」 를 옛 형식의 것으로 한정하고, 새 형식은 옮기기 · 승인부터라고 적는다.
- [x] **Step 5: 통과를 본다** — `test_single_roadmap.py` · `test_single_roadmap_team.sh` · `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap_reference.py`(글이 보이는 명령을 실제 파서에 넣는다).
- [x] **Step 6: 커밋** — `feat(spec-distill): 하나짜리 로드맵을 새 형식으로도 만든다`

뒤집힐 것: 없음(`--layout` 없는 `make` 의 사례는 모두 그대로 통과해야 한다).

### Task 4: 재분해의 새 형식 갈래

**AC:** AC5

**Files:**
- Modify: `plugins/spec-distill/references/redecompose.md`(「2. 지금 표」 · 「5. 적용」)
- Test: `plugins/spec-distill/tests/test_team_write.sh`

- [x] **Step 1: 테스트를 더한다** — 「머지 보호 양의 짝: 범위만 바꾼 표 — 쓰지 않았다」 단언 바로 뒤에, 아직 머지되지 않은 E2 로. 지금 코드가 이미 이렇게 하므로 처음부터 통과한다(같은 차례를 사본에서 돌려 4 → 0 을 봤다). 망가뜨려 보기로 확인한다: 합치는 줄을 빼면 둘째 단언이 4 로 붉다.

```bash
# 범위를 과제 브랜치의 INTENT.md 에서만 고쳤다 — 그 브랜치가 합쳐지기 전에는 4, 합쳐진 뒤 같은 표는 0. 뒤 단언이 mg 의 지금 상태에 기대므로 사본에서 한다
MG0="$MG"; cp -R "$MG" "$T/mg5"; MG="$T/mg5"; I5="$MG/${RD}mg/jobs/E2/INTENT.md"
gx "$MG" checkout -qb feature/t-e2-range && sed 's/9–12행/9–13행/' "$MG0/${RD}mg/jobs/E2/INTENT.md" > "$I5" && gx "$MG" commit -qam "E2 범위" && gx "$MG" checkout -q main
assert_eq "$(mgupdate "$T/mg-range2.md")" "4" "재분해: 과제 브랜치에서만 고쳤으면 4"
gx "$MG" merge -q --no-edit feature/t-e2-range
assert_eq "$(mgupdate "$T/mg-range2.md")" "0" "재분해: 그 브랜치가 합쳐진 뒤 같은 표는 0"
MG="$MG0"
```

- [x] **Step 2: 돌린다** — `bash plugins/spec-distill/tests/test_team_write.sh`. 기대: 통과. 위 망가뜨려 보기를 한 번 하고 되돌린다.
- [x] **Step 3: 글을 고친다.**
  - 「2. 지금 표」: 새 형식이면 상태 파일의 표가 아니라 `extract` 로 뽑는다(표 끝에 「지시 원문 범위」 칸이 있다). 표를 넣는 자리의 「열한 칸 표」 도 함께 맞춘다.
  - 「5. 적용」 의 종료 코드 목록에: 4 는 실패가 아니라 손으로 고칠 INTENT.md 가 남았다는 뜻이다. 나온 글대로 고치고 `결정` 줄을 남긴 뒤 같은 표로 다시 돌려 0 을 본다.
  - 과제 브랜치가 이미 있는 과제는 일꾼이 돌아온 뒤 그 브랜치의 INTENT.md 를 고친다. 남은 4 가 그 과제들 때문이면 이어 가고, 그 브랜치가 합쳐진 뒤 같은 표로 다시 돌려 0 을 본다.
  - 「미룸 답에서 온 새 에픽」 의 답 줄 자리에 새 형식(과제 INTENT.md 의 결정 기록)을 더한다.
- [x] **Step 4: 이 파일을 읽는 테스트를 돌린다** — `test_conducting_reference` · `test_deferrals_reference` · `test_epic_handoff` · `test_finishing_block_scope` · `test_decompose_surface`(확장자는 폴더에서 본다).
- [x] **Step 5: 커밋** — `docs(spec-distill): 재분해에 새 형식 갈래를 둔다`

정비 E7 둘째 PR 도 이 파일을 고치지만 「새 형식의 칸과 종료 코드 4」 는 이 에픽의 몫으로 남겼다.

### Task 5: 하신 말 파일이 담당자의 묶음에 실린다

**AC:** AC6 · AC7

**Files:**
- Modify: `shared/settings/team_layout.py` · `plugins/spec-distill/scripts/start_bundle.py`(`_read_list`) · `plugins/spec-distill/scripts/user_words.py`(`said` · `table`) · `plugins/spec-distill/templates/team/role-worker.md` · `docs/superpowers/roadmaps/worker/CLAUDE.md` · `plugins/spec-distill/references/team-files.md`(「시작 묶음」)
- Test: `plugins/spec-distill/tests/test_start_bundle.sh` · `test_job_results.sh` · `test_team_status.sh`

**Interfaces:**
- Produces: `team_layout.SAID_FILE = "said.md"` · `team_layout.SAID_TABLE_FILE = "said-table.md"`. `user_words.py` 는 글자 대신 이 둘을 쓴다(옛 형식의 `<에픽>.said.md` 도 여기서 나온다). 같은 글자가 두 곳에 남지 않는다.

- [x] **Step 1: 실패하는 테스트를 쓴다** — `test_start_bundle.sh` 의 계획 묶음 자리에.

```bash
put "$E1/said.md" "# E1 의 사용자 말"                       # 작업 폴더 · 인덱스에만 있다
bundle --job E1 --stage plan --plan 1 > /dev/null
assert_not_contains "$(grep '^읽을 것: ' "$T/b.txt")" "said.md" "하신 말: 커밋되지 않은 파일은 싣지 않는다"
g commit -qm "E1 하신 말" && push_br feature/tm-e1
for st in plan implement review; do
  assert_eq "$(bundle --job E1 --stage "$st" --plan 1)" "0" "하신 말: ${st} 묶음이 나간다"
  assert_contains "$(grep '^읽을 것: ' "$T/b.txt")" "${E1}/design.md · ${E1}/said.md · ${E1}/plan-1.md" "하신 말: ${st} 묶음은 설계 뒤 · 계획 앞에 싣는다"
done
```

  `design` 단계에는 없다는 단언과, 파일이 없을 때 묶음 글이 지금과 같다는 것(있는 `읽을 것` 등호 단언 여섯)이 짝이다. `test_job_results.sh` 의 `g-said` 는 `said-table.md` 도 함께 올리게 넓힌다. `test_team_status.sh` 의 「알림: 고칠 자리와 과제 폴더만 바꾼 브랜치」 자리에 두 파일을 올린 뒤에도 `예약 밖 변경` 이 없다는 단언을 더한다 — 이 둘은 처음부터 통과한다.
- [x] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_start_bundle.sh`. 기대: 「설계 뒤 · 계획 앞에 싣는다」 가 셋 실패.
- [x] **Step 3: 구현한다.** `_read_list` 에서 `stage in team_layout.PLANNED_STAGES and team_layout.SAID_FILE in names` 일 때만 더한다. `names` 는 과제 브랜치 끝의 목록이다.
- [x] **Step 4: 역할 문서의 「할 일」 에 한 줄을 더한다**(틀과 devbrew 사본에 같은 글): 「하신 말 파일(`said.md`)과 설계가 어긋나 보이면 스스로 고르지 않고 어긋난 두 글을 함께 돌려보낸다. 승인된 설계가 먼저다.」 `team-files.md` 의 단계별 `읽을 것` 에 이 파일을 더한다.
- [x] **Step 5: 통과를 본다** — 위 셋 · `python3 -m unittest plugins/spec-distill/tests/test_user_words.py` · `test_team_files.py` · `test_team_docs.py`.
- [x] **Step 6: 커밋** — `feat(spec-distill): 하신 말 파일을 담당자의 시작 묶음에 싣는다`

뒤집힐 것: 없음. 역할 문서의 글을 보는 단언은 줄 수를 그 문서에서 재므로 한 줄이 늘어도 그대로 통과한다.

### Task 6: 승인 뒤 고침 모으기 · 반려 기준

**AC:** AC8 · AC9

**Files:**
- Modify: `plugins/spec-distill/references/conducting-team.md`(「사람 줄이 될 질문」 곁 · 「검수 걸음의 qg」) · `plugins/spec-distill/references/conductor-dispatch.md`(`### team 형식 — 계획 · 구현 담당자` 펜스)
- Test: `plugins/spec-distill/tests/test_human_gate.sh`

- [x] **Step 1: 테스트를 더한다** — 파일 끝(`finish` 앞)에 새 레포로 한 묶음. 스크립트를 고치지 않으므로 처음부터 통과한다(사본에서 돌려 봤다). 망가뜨려 보기: 둘째 `approved` 를 빼면 마지막 단언이 붉다.

```bash
repo_copy "$T0/m" new && ok "M: 팀 레포를 세웠다(${TM})" || { no "M: 팀 레포를 세우지 못했다"; finish; exit 1; }
E1="$TM/jobs/E1"
g checkout -q -b feature/tm-e1 main
put "$E1/design.md" "$(printf '# 설계\n\n본문 하나\n')" && g commit -qm "E1 설계" && approved "spec 승인" E1 && push_br feature/tm-e1
decide E1 '- 결정 · 2026-11-22 · 「승인 전 고침 — 다시 승인받을 때까지 지금 설계대로 한다」' && g add -- "$E1" && g commit -qm "E1 고침 쌓음" && push_br feature/tm-e1
check 0 "M: 결정 줄만 쌓으면 승인이 낡지 않는다" --job E1 --stage plan --plan 1
put "$E1/design.md" "$(printf '# 설계\n\n쌓인 고침을 반영한 본문\n')" && g commit -qm "E1 고침 반영" && push_br feature/tm-e1
check 1 "M: 본문에 반영하면 낡는다" --job E1 --stage plan --plan 1
approved "spec 승인" E1 - - 2026-11-23 && push_br feature/tm-e1
check 0 "M: 다시 승인받으면 나간다" --job E1 --stage plan --plan 1
```

- [x] **Step 2: 돌린다** — `bash plugins/spec-distill/tests/test_human_gate.sh`. 기대: 통과.
- [x] **Step 3: `conducting-team.md` 에 「승인 뒤 바뀐 설계」 글머리를 둔다.** 설계 §3 의 다섯을 그 뜻 그대로 옮긴다: 담당자는 승인된 설계를 따른다 · 바로 묻는 것과 그 차례 · 쌓는 것(`결정` 줄마다 「승인 전 고침 — 다시 승인받을 때까지 지금 설계대로 한다」, 담당자가 일하는 동안은 대기 줄) · 반영하고 다시 승인받는 두 자리(계획 확인 · 구현 중 물음) · 구현이 끝난 뒤에는 본문을 고치지 않는다(결과 대조가 담당자가 끝낸 커밋의 본문과 견준다).
- [x] **Step 4: 같은 파일의 「검수 걸음의 qg」 끝 문장에 예외를 더한다.** 「검수 반려로 다시 보낸 시도가 돌아온 때에는 … 합치기를 하지 않는다」 뒤에: 결과 대조가 합친 자리가 여럿이라 기본 브랜치를 한 번 더 합치라는 사유로 멈췄을 때는 합친다.
- [x] **Step 5: `conductor-dispatch.md` 의 team 펜스에서 REVIEW.md 문장 바로 뒤에 더한다.** 「기본 브랜치에서도 똑같이 실패하는 것을 돌려서 확인한 테스트는 반려 사유가 아니다. 그 이름은 결과 파일의 `본 실패:` 줄에 적는다. 확인하지 못했으면 반려 사유로 둔다.」 AC9 는 Task 12 의 걷기에서 본다.
- [x] **Step 6: 두 파일을 읽는 테스트를 돌린다** — `test_human_lines` · `test_qg_review_reference` · `test_conductor_dispatch_reference` · `test_plain_gate_templates` · `test_walk_docs` · `test_model_tier_sites`.
- [x] **Step 7: 커밋** — `docs(spec-distill): 승인 뒤 고침을 모아 묻고 원래 실패로 반려하지 않는다`

### Task 7: 미룸 답 · 넘김 확인 · 끝내기 관문이 새 형식에서 돈다

**AC:** AC10

**Files:**
- Modify: `shared/settings/roadmap_model.py`(`handoff_rows`) · `plugins/spec-distill/scripts/team_files.py` · `deferral.py` · `conductor_ledger.py`(`c_record` · `defer-answer` 인자) · `check_bundle_coverage.py`(`receiver_ids` · `_without_receiver` · `check_impl`) · `roadmap_status.py`(넘김을 만드는 자리의 `keeper`) · `plugins/spec-distill/references/team-files.md`(결정 기록의 종류를 세는 두 곳)
- Test: `test_handoff_states.py` · `test_deferral.py` · `test_coverage_scope.py` · `test_team_coverage.sh` · `test_team_results.py` · `test_team_status.sh` · `test_conductor_ledger.py` · `test_team_docs.py`

**Interfaces:**
- `team_files.DECISION_KINDS` 의 **끝**에 `미룸 답` 을 더한다 — 앞 번호 [3] · [5] · [6] 을 다른 모듈이 쓴다. `decision_problem` 은 이 종류를 `roadmap_model.ANSWER_RE` 로 본다.
- `team_files.append_decision(intent_text: str, line: str, again: bool = False) -> str` — `again` 이면 같은 줄이 앞에 있어도 끝에 더한다.
- `deferral` 이 줄을 쓰는 자리: `--spec` 이 과제 폴더 안이면 그 과제의 INTENT.md(`conductor_ledger.team_intent`). 과제 폴더 밖 산출물 파일이면 새 인자 `defer-answer --roadmap <로드맵>` 이 새 형식일 때 `team.intent(<--giver>)`. `--roadmap` 이 없으면 문서 머리의 `roadmap:` 을 준 것처럼 쓴다. 그것도 없거나 옛 형식이면 지금처럼 그 문서의 `## 지휘 기록`. 문서의 `roadmap:` 이 가리키는 로드맵을 읽지 못하면 쓰지 않고 까닭과 함께 3 으로 멈춘다(사용자 2026-12-27 「그래」. 옛 형식 로드맵도 같다).
- `check_impl(…, record=None)` — 답 줄을 읽을 글. None 이면 지금처럼 설계문서의 `## 지휘 기록`. `receiver_ids` 는 새 형식에서도 답 줄이 쓰는 설계문서 경로를 주고, 다섯째 값으로 그 글을 준다(옛 형식은 None). 과제 폴더 밖 파일이면 로드맵 블록의 `산출물` 칸으로 과제를 찾는다. 찾지 못하거나 INTENT.md 를 못 읽으면 경로를 모르는 사유 자리에 까닭을 준다 — `버림` 행이 검사 불가가 된다.

- [x] **Step 1: 읽는 쪽의 실패하는 테스트** — `test_handoff_states.py` 의 `test_team_basis_does_not_point_at_an_answer_line` 을 아래로 바꾼다.

```python
    def test_team_reads_answers_like_the_old_layout(self):
        label = "INTENT.md 의 결정 기록"

        def one(table, record=""):
            return [(r["state"], r["basis"]) for r in
                    M.handoff_rows([("E1", SPEC, table)], STAGES, {"E1": record}, record_label=label)]
        self.assertEqual(one([(ITEM, "이유", "버림")], DROP), [("버림", "E1 " + label)])
        for recv in ("버림", "새 에픽"):
            state, why = one([(ITEM, "이유", recv)])[0]
            self.assertEqual(state, "받는 곳 없음")
            self.assertIn("답 줄로 읽히는 줄이 없다", why)
        for _state, why in one([(ITEM, "가", "버림"), (ITEM, "나", "버림")], DROP):
            self.assertIn("항목 글", why)
```

  `test_team_coverage.sh`: 받는 곳이 「새 에픽」 이거나 답 줄이 있는 「버림」 인 행은 `--impl` 이 받는 곳 없는 미룸으로 세지 않고, 답 줄이 없는 「버림」 은 센다. `test_team_status.sh`: E1 의 INTENT.md 에 답 줄이 있으면 넘김이 `버림` 이고 근거가 `E1 INTENT.md 의 결정 기록`, INTENT.md 를 못 읽으면 `셀 수 없음` 이다.
- [x] **Step 2: 실패를 보고 읽는 쪽을 구현한다** — 첫 테스트는 지금 「받는 곳 '버림' 이 로드맵의 에픽도 `#<n>` 도 아니다」 로 실패한다(돌려 봤다). `handoff_rows` 의 `got is None and record_label` 갈래와 `keeper` 의 `not team and` 를 지운다. 커밋: `fix(spec-distill): 새 형식의 미룸 답을 읽는다`
- [x] **Step 3: 쓰는 쪽의 실패하는 테스트** — `test_deferral.py`. `TCL.team_tree(self)` 의 E1 에 `SPEC` 의 표를 쓴다.
  - `defer-answer`: INTENT.md 의 `team_files.decision_lines` 마지막이 답 줄이고 `design.md` 의 바이트는 그대로다.
  - 버림 → 새 에픽 → 버림으로 세 번 부르면 줄이 셋이고 `roadmap_model.answers` 가 버림을 준다(Review Focus 4). 바로 이어 같은 답을 부르면 늘지 않는다.
  - `--giver E2 --spec <E1 의 design.md>` 는 2 이고 아무것도 쓰지 않는다(Review Focus 5).
  - 과제 폴더 밖 산출물 파일과 `--roadmap` 이면 `--giver` 과제의 INTENT.md 에 적힌다.
  - `--roadmap` 이 없어도 문서의 `roadmap:` 이 새 형식이면 같다. 산출물 파일은 바뀌지 않고 상태 계산이 그 답을 읽는다. 옛 형식과 `roadmap:` 없는 문서는 지금과 같다.
  - 로드맵의 `산출물` 칸이 그 문서를 다른 에픽에만 적었으면 `defer-answer` · `handoff-confirm` 은 2 이고 아무것도 쓰지 않는다.
  - `handoff-confirm --spec <받는 과제의 INTENT.md>`: 그 INTENT.md 에 `넘김 확인` 줄.
  - `handoff-confirm --giver E2 --giver-spec <E1 의 design.md>` 는 2 이고 아무것도 쓰지 않는다.
  - `record --line '- 미룸 답 · …'` 은 새 형식에서도 2 다(`test_conductor_ledger.py`).
  - `finish-check`: 새 형식 보고서에 남은 넘김이 있으면 1, 없으면 0, 단계를 못 센 에픽이 있으면 3. 끝에서 끝 하나는 `test_team_status.sh` 에서 `led finish-check` 로 본다.
- [x] **Step 4: 실패를 보고 구현한다.** `deferral._old_layout` 과 `_unread` 의 「아직 지원하지 않는다」 를 지운다. 첫 docstring 의 「옛 형식 로드맵에만 쓴다」 와 `check_bundle_coverage.receiver_ids` 의 docstring 도 맞춘다. `team-files.md` 의 「종류는 아홉」 두 곳을 열로 고치고 끝에 `미룸 답` 과 그 줄의 꼴, `defer-answer` 로만 적는다는 것을 더한다 — `test_team_docs.py` 가 코드의 종류 이름을 이 글에서 찾는다.
- [x] **Step 5: 통과를 본다** — Files 의 여덟과 `test_bundle_coverage.sh` · `test_roadmap_status.sh`(옛 형식이 그대로인지) · `test_gone_specs.py` · `test_human_lines.py`. `roadmap_model.py` 는 quality-gates 도 실으므로 `grep -rl roadmap_model plugins/quality-gates/tests` 가 낸 것도 돌린다.
- [x] **Step 6: 커밋** — `feat(spec-distill): 미룸 답 · 넘김 확인 · 끝내기 관문을 새 형식에서 쓴다`

뒤집힐 것

| 파일과 단언 | 옛 기대 | 새 기대 |
|---|---|---|
| `test_handoff_states.py` `test_team_basis_does_not_point_at_an_answer_line` | 새 형식은 늘 「받는 곳 … 이 로드맵의 에픽도 … 아니다」 | 옛 형식처럼 답 줄을 읽고, 없음과 같은 글 둘을 갈라 말한다(위 테스트로 바꿈) |
| `test_deferral.py` `test_unread_is_unknown` 의 `("새 형식", …)` 사례 | 3 · 「아직 지원하지 않는다」 | 사례를 지우고, 새 형식의 0 · 1 · 3 을 Step 3 의 테스트가 본다 |
| `test_deferral.py` `DeferAnswer.test_team_job_folder_is_refused` 와 `HandoffConfirm` 의 `confirm(spec=design)` | 3 · 「옛 형식」 | 0 · INTENT.md 에 적힌다 |
| `test_deferral.py` `HandoffConfirm` 의 `confirm(giver_spec=design)` | 3 · 「옛 형식」 | 2 · 쓰지 않는다(받는 문서가 과제 폴더 밖이라 적을 INTENT.md 를 정할 수 없다) |
| `test_coverage_scope.py` `test_impl_drop_and_new_epic_count_only_in_the_old_layout` | 새 형식이면 「새 에픽」 · 「버림」 을 받는 곳 없는 미룸으로 센다 | 새 형식 쪽만 받는 곳 없는 미룸 0개 · 검사 불가 하나. 이름에서 「only in the old layout」 을 뺀다. 옛 형식 쪽은 그대로 |
| `test_team_results.py` 의 `DECISION_KINDS` 등호 단언 | 아홉 | 끝에 `미룸 답` 이 붙은 열 |

지우는 것 없이 뜻을 바꾸는 행은 `docs/testing.md` 의 「지우기 · 합치기 · 줄이기」 표에 올리지 않는다. `("새 형식", …)` 사례 한 줄만 그 표로 PR 본문에 싣는다.

### Task 8: 미룬 일과 끝내기의 지침

**AC:** AC10(지침 쪽)

**Files:** Modify — `plugins/spec-distill/references/` 의 `deferrals.md` · `conducting.md` · `conducting-step-1.md` · `conducting-step-4.md` · `conducting-step-5.md` · `conducting-step-6.md` · `conducting-step-7.md` · `conducting-manual.md` · `conducting-team.md` · `roadmap-ontology.md` · `team-files.md`, `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`, `plugins/spec-distill/scripts/job_results.py`(`_same_since` — Step 7)

**Test:** `plugins/spec-distill/tests/test_job_results.sh` · `test_team_status.sh`(Step 7)

- [x] **Step 1: `deferrals.md`.** 첫 문단의 「옛 형식 로드맵의 규칙이다 …」 를 지우고 두 형식의 자리를 한 표로 둔다.

| | 옛 형식 | 새 형식 |
|---|---|---|
| 미룸 표 | 설계문서의 `## 미룸` | 과제의 `design.md`, 설계문서 없는 과제는 산출물 파일의 `## 미룸` |
| 답 줄 | 그 설계문서의 `## 지휘 기록` | 준 과제 INTENT.md 의 결정 기록 |
| 넘김 확인 줄 | 받는 설계문서의 `## 지휘 기록` | 받는 과제 INTENT.md 의 결정 기록 |

  본문의 「`## 지휘 기록` 에 적힌다」 문장들은 이 표를 가리키게 한다. `handoff-confirm` 의 `--spec` 은 새 형식이면 받는 과제의 INTENT.md, 과제 폴더 밖 산출물의 `defer-answer` 에는 `--roadmap` 을 준다. 받는 에픽이 먼저 머지됐으면 과제 PR 에 싣지 않고 로드맵 수정 PR 에서 받는 에픽의 INTENT.md 에 적는다 — 과제 브랜치가 다른 과제의 INTENT.md 를 고치면 결과 대조가 거절한다.
- [x] **Step 2: 걸음 지시서.** 4 · 5 · 6 · 7 과 `conducting.md` 의 표, `conducting-step-1.md` 의 「모자라면 채우기」, `conducting-manual.md` 의 6 · 8 · 9, `qg-review.md` 의 「관문」 끝 문장에서 `deferrals.md` 를 옛 형식에서만 읽게 하는 말을 뺀다. 걸음 6 의 「넘김(team 형식)」 · 「넘김 확인(team 형식)」 두 줄은 옛 형식 줄과 합친다. PR 본문에 적으라는 말은 남기지 않는다. 줄 머리를 합치면 아래 표의 단언이 바뀐다.
- [x] **Step 3: 걸음 7 의 차례.** 두 형식 모두 「끝내기 관문」(`finish-check`)이 0 이어야 끝낸다. 새 형식의 차례는 ① `finish-check` 0 ② `conducting-team.md` 의 「로드맵을 닫을 때(걸음 7)」 — 열린 규칙 PR 과 올리지 않은 규칙 고침 ③ 그 때문에 PR 이 더 머지됐으면 `finish-check` 를 한 번 더 ④ 상태 브랜치 지우기 ⑤ 표지 풀기다. `conducting-team.md` 의 그 글머리에도 「`finish-check` 가 0 인 뒤」 를 적는다.
- [x] **Step 4: 정본.** `team-files.md` 의 「넘김 · 미룸 · 판정」(답 줄도 결정 기록에서 읽는다). `roadmap-ontology.md` 의 「넘김 확인 줄」 · 「미룸 답 줄」 · 「지휘 기록」 행에 새 형식의 자리.
- [x] **Step 5: 테스트** — `test_deferrals_reference.py` 를 먼저, 그다음 `test_team_docs.py` · `test_roadmap_ontology.py` · `test_conducting_loop.sh` · `test_plain_gate_templates` · `test_conductor_state_branch_docs.py` · `test_merge_prep.py` · `test_qg_review_reference`.
- [x] **Step 6: 커밋** — `docs(spec-distill): 미룬 일과 끝내기 절차를 두 형식에서 쓴다`
- [x] **Step 7: 산출물의 미룸 표만 고친 것은 결과를 낡게 하지 않는다**(물음 3 의 답, 사용자 2026-12-27). 실패하는 테스트부터 쓴다. `job_results.py` 의 `_same_since` 가 그 과제의 블록에 적힌 마크다운 산출물도 기록 절(정본 `team-files.md` §2 「본문과 판」 의 설계문서 목록)을 뺀 본문으로 견주고, `team-files.md` 「받음 줄 다시 계산」 을 함께 고친다. 볼 것: 받은 뒤 `## 미룸` 만 고치면 「결과 받음」 으로 남고 `walk_table.py next` 가 「결과 확인」 을 되풀이하지 않는다 · 본문을 고치거나 미룸과 본문을 함께 고치면 낡는다 · 마크다운이 아닌 산출물과 블록에 적히지 않은 파일은 지금처럼 글 전체로 견준다 · 설계문서 있는 과제와 읽지 못하는 갈래는 그대로다. 커밋 — `fix(spec-distill): 산출물의 미룸 표만 고치면 받은 결과가 낡지 않는다`

뒤집힐 것

| 파일과 단언 | 옛 기대 | 새 기대 |
|---|---|---|
| `test_deferrals_reference.py` `confirm_sentence` · `test_step_six_adds_the_new_epic` 이 줄을 찾는 머리 | `  - 넘김 확인(옛 형식)` · `  - 넘김(옛 형식)` | 합친 줄의 머리 `  - 넘김 확인` · `  - 넘김`. 보는 뜻(어디에 적나 · 무엇을 부르나)은 그대로 |

### Task 9: 나무 검사와 결과 대조의 까닭

**AC:** AC11

**Files:**
- Modify: `plugins/spec-distill/scripts/team_check.py`(`_bytes` · `_text` 와 그것을 쓰는 자리 · `_plan_problems` · 과제 폴더 훑기) · `plugins/spec-distill/scripts/job_results.py`(`main` 의 첫 줄) · `plugins/spec-distill/references/team-files.md`(결과 대조의 첫 줄 꼴 · 나무 검사의 종료 코드)
- Test: `plugins/spec-distill/tests/test_team_write.sh` · `test_job_results.sh`

**Interfaces:**
- Produces: `team_check.read_file(path: Path) -> tuple` — `(바이트 | None, 까닭 | None, 확인하지 못했나)`. 까닭은 「없다」 · 「가리키는 파일이 없는 링크」 · 「파일이 아니다」(셋째 값 거짓) · 「읽지 못했다 — <OSError 의 글>」(참). 참이면 `unknown` 에, 거짓이면 `errors` 에 `<경로>: <까닭>` 으로 싣는다. UTF-8 이 아닌 것은 `errors` 다.
- `job_results.py check` 의 「검사 불가」 첫 줄은 늘 `결과 대조: 검사 불가 — <결과 파일 이름>` 이고, 까닭은 늘 그 아래 `검사 불가 사유: …` 줄이다.

- [x] **Step 1: 실패하는 테스트를 쓴다** — `test_team_write.sh` 의 `t1` 에서. root 로 돌면 권한이 막지 않으므로 `[ "$(id -u)" != 0 ]` 일 때만 권한 사례를 돌리고 아니면 건너뛰었다고 알린다.

```bash
why() {  # why <기대 rc> <경로> <까닭의 앞> <라벨>
  assert_eq "$(check)" "$1" "까닭: $4 — 종료 코드"
  assert_contains "$(cat "$T/chk.txt")" "$2: $3" "까닭: $4"
}
for f in "${RD}t1/RULES.md" "${RD}t1/intent/original.md" "${RD}t1/jobs/E1/INTENT.md" "${RD}t1/jobs/E1/sources.md" "${RD}worker/CLAUDE.md"; do
  mv "$W/$f" "$T/kept" && ln -s nowhere.md "$W/$f"; why 1 "$f" "가리키는 파일이 없는 링크" "끊어진 링크 ${f##*/}"
  rm "$W/$f" && cp "$T/kept" "$W/$f" && chmod 000 "$W/$f"; why 3 "$f" "읽지 못했다 — " "읽기 실패 ${f##*/}"
  chmod 644 "$W/$f"; assert_eq "$(check)" "0" "까닭: 되돌리면 통과 ${f##*/}"
done
chmod 000 "$W/${RD}t1/jobs/E1"; assert_eq "$(check)" "3" "까닭: 과제 폴더를 읽지 못하면 3"
assert_not_contains "$(cat "$T/chk.txt")" "Traceback" "까닭: 과제 폴더를 읽지 못해도 죽지 않는다"; chmod 755 "$W/${RD}t1/jobs/E1"
```

- [x] **Step 2: 실패를 본다.** 지금은(사본에서 돌려 봤다) 끊어진 `RULES.md` 가 1 · 「없다」, 읽을 수 없는 `original.md` 가 1 · 「없다」, 읽을 수 없는 `RULES.md` 가 0 · 통과, 읽을 수 없는 과제 폴더가 1 · traceback 이다.
- [x] **Step 3: 구현한다.** `RULES.md` 와 공통 셋도 `is_file` 이 아니라 `read_file` 로 본다. 폴더 훑기(`os.listdir`)와 `is_dir` 의 권한 오류도 `unknown` 에 싣는다. `create` · `update` · `original` 은 `unknown` 이면 지금도 쓰지 않고 멈춘다.
- [x] **Step 4: 첫 줄을 한 꼴로.** `main` 의 `Unchecked` 와 내부 오류 갈래가 `a.result` 로 첫 줄을 내고 까닭을 다음 줄에 낸다.
- [x] **Step 5: 통과를 본다** — 두 파일 · `test_team_docs.py` · `test_user_words.py`(`check_tree` 를 부른다) · `test_human_gate_e2e.sh`.
- [x] **Step 6: 커밋** — `fix(spec-distill): 나무 검사가 끊어진 링크와 읽기 실패를 가른다`

뒤집힐 것

| 파일과 단언 | 옛 기대 | 새 기대 |
|---|---|---|
| `test_job_results.sh` 「검사 불가: 기본 브랜치를 모를 때의 첫 줄과 사유」 | 첫 줄에 「기본 브랜치를 알 수 없다 …」 | 첫 줄은 결과 파일 이름, 까닭은 `검사 불가 사유:` 줄 |
| 같은 파일 「AC7 지킬: 합친 자리가 없으면 그 사유가 첫 줄이다」 · 「AC7 지킬: 읽지 못함의 첫 줄」 | 첫 줄이 까닭 | 위와 같다 |
| 같은 파일 「AC7 지킬: 처음 더한 커밋이 둘 — 사유가 처음 더한 커밋을 댄다」 · 「AC7 지킬: 되살림 + 따로 더한 커밋 — 사유가 처음 더한 커밋을 댄다」 | 첫 줄에 까닭 | 둘째 줄 `검사 불가 사유:` 에 같은 까닭 |
| `test_team_tasks.sh` 「끝에서 끝: 없는 브랜치의 대조는 검사 불가(3)와 그 사유」 | 첫 줄이 까닭 | 첫 줄은 결과 파일 이름, 까닭은 둘째 줄 |

### Task 10: 상태 계산이 읽지 못한 까닭을 말한다

**AC:** AC11

정비 E7 의 45-RC3 · 45-RC4 자리다. 이 계획이 고친다.

**Files:**
- Modify: `plugins/spec-distill/scripts/roadmap_status.py`(`git 읽기 실패 — ` 를 붙이는 세 자리 · `Source` · `team_status.Reader` 와 `collect_assigned` 를 부르는 자리) · `plugins/spec-distill/scripts/team_status.py`(`Reader.__init__` · `drift` · `record_text`) · `shared/settings/roadmap_model.py`(`collect_assigned`)
- Test: `plugins/spec-distill/tests/test_team_status.sh`

**Interfaces:**
- Consumes: `job_results.NOT_A_FILE`(글은 고치지 않는다)
- Produces: `roadmap_status.unread_line(failure: str) -> str` — `NOT_A_FILE` 의 앞머리로 시작하면 그 글 그대로, 아니면 `git 읽기 실패 — <글>`. 세 자리가 모두 이것을 쓴다.
- Produces: `Source.why(path: str) -> str` — 작업 트리 사본에서 「가리키는 파일이 없는 링크」 또는 `OSError.strerror`. 까닭이 없거나 git 커밋을 읽는 사본이면 빈 글. `Reader(…, why_default=None)` 과 `collect_assigned(…, why=None)` 이 받아, 지금 글 「… 를 읽지 못했다」 끝에 ` — <까닭>` 을 붙인다. 빈 글이면 지금 글 그대로다.
- `Source.absent` 는 권한 오류에 거짓을 낸다(지금은 예외가 새어 「내부 오류」 가 된다). `Source.exists` 는 끊어진 링크와 권한 오류에 참을 낸다 — 번호 파일이 「없다」 가 아니라 「읽지 못했다」 가 된다.
- 종료 코드는 지금 그대로다: 끊어진 INTENT.md 0(알림) · 끊어진 번호 파일 3 · 읽기 실패 3.

- [x] **Step 1: 실패하는 테스트를 쓴다** — `test_team_status.sh` 의 `tipof` 앞에(아직 과제 브랜치가 없어 작업 트리를 읽는다).

```bash
J="$TM/jobs/E1"; I="$W/$J/INTENT.md"; N="$W/$J/sources.md"; cp "$I" "$T/keep"; cp "$N" "$T/keep-n"
wt() { local rc=0; (cd "$W" && python3 "$RS" --roadmap-file "$RM" --json) > "$T/wt.json" 2> /dev/null || rc=$?; echo "$rc"; }
said() { js "$T/wt.json" "r['format_errors'] + r['unknown_reasons'] + [n for b in r['blocks'] if b['id'] == 'E1' for n in b['notes']]"; }
rm "$I" && ln -s nowhere.md "$I"; assert_eq "$(wt)" "0" "까닭: 끊어진 링크인 INTENT.md — 종료 코드는 그대로"
assert_contains "$(said)" "$J/INTENT.md 를 읽지 못했다 — 가리키는 파일이 없는 링크" "까닭: 끊어진 링크라고 말한다"
rm "$I"; assert_eq "$(wt)" "0" "까닭: 없는 INTENT.md — 종료 코드는 그대로"
assert_not_contains "$(said)" "가리키는 파일이 없는 링크" "까닭: 없는 파일을 링크라고 하지 않는다"
cp "$T/keep" "$I"; rm "$N" && ln -s nowhere.md "$N"; assert_eq "$(wt)" "3" "까닭: 끊어진 링크인 번호 파일 — 종료 코드는 그대로"
assert_contains "$(said)" "E1 번호 파일을 읽지 못했다: $J/sources.md — 가리키는 파일이 없는 링크" "까닭: 번호 파일도 링크라고 말한다"
rm "$N"; assert_eq "$(wt)" "3" "까닭: 없는 번호 파일 — 종료 코드는 그대로"
assert_contains "$(said)" "E1 번호 파일이 없다: $J/sources.md" "까닭: 없는 번호 파일은 없다고 한다"; cp "$T/keep-n" "$N"
if [ "$(id -u)" != 0 ]; then
  chmod 000 "$I"; assert_eq "$(wt)" "3" "까닭: 읽을 수 없는 INTENT.md — 3"; chmod 644 "$I"
  assert_contains "$(said)" "$J/INTENT.md 를 읽지 못했다 — Permission denied" "까닭: 읽지 못한 까닭을 말한다"
  chmod 000 "$W/$J"; assert_eq "$(wt)" "3" "까닭: 읽을 수 없는 과제 폴더 — 3"; chmod 755 "$W/$J"
  assert_contains "$(said)" "$J/sources.md — Permission denied" "까닭: 폴더를 읽지 못한 까닭을 말한다"
  assert_not_contains "$(said)" "내부 오류" "까닭: 폴더를 읽지 못해도 내부 오류가 아니다"
else ok "까닭: root 로 돌아 권한 사례를 건너뛰었다"; fi
assert_eq "$(wt)" "0" "까닭: 되돌리면 통과"
```

  받음 줄이 가리키는 결과 파일 자리가 폴더인 경우도 더한다: `unknown_reasons` 에 `파일이 아닌 경로다(블롭이 아니다): <경로>` 가 있고 그 줄에 `git 읽기 실패` 가 없다. 있는 「git cat-file 실패」 사례의 머리말이 그대로인 것이 짝이다.
- [x] **Step 2: 실패를 본다** — `bash plugins/spec-distill/tests/test_team_status.sh`. 기대: 위 조각에서 「링크라고 말한다」 둘 · 「까닭을 말한다」 둘 · 「내부 오류가 아니다」 가 실패하고(사본에서 돌려 봤다), 종료 코드 단언은 처음부터 통과한다.
- [x] **Step 3: 구현한다.** `test_roadmap_status.sh` 의 「읽기 전용」 검사가 `roadmap_status.py` 가 부를 수 있는 이름을 정해 둔다 — `Path.is_symlink` 는 되고 `os.lstat` 은 걸린다.
- [x] **Step 4: 통과를 본다** — `test_team_status.sh` · `test_roadmap_status.sh` · `test_team_docs.py` · `test_team_tasks.sh`. `roadmap_model.py` 는 quality-gates 도 실으므로 `grep -rl roadmap_model plugins/quality-gates/tests` 가 낸 것도 돌린다.
- [x] **Step 5: 커밋** — `fix(spec-distill): 상태 계산이 끊어진 링크와 읽기 실패의 까닭을 말한다`

뒤집힐 것: 없음. `git 읽기 실패` 를 보는 단언은 모두 git 명령이 실패한 사례다.

### Task 11: 바뀐 점 적기와 마지막 확인

**AC:** AC1 – AC11 의 보고

**Files:** Modify — `plugins/spec-distill/CHANGELOG.md` · `plugins/quality-gates/CHANGELOG.md` · `plugins/spec-distill/README.md`(`deferrals.md` · `single-roadmap.md` · `conductor_ledger.py` · `roadmap_write.py` 를 말하는 줄)

- [x] **Step 1: 두 `CHANGELOG.md` 의 `## [Unreleased]`** 에 사용자가 보는 바뀐 점을 적는다. spec-distill: 새 형식을 말하면 로드맵 잡기와 하나짜리 길이 새 형식으로 만든다 · 하신 말 파일이 담당자에게 간다 · 미룸 답과 `finish-check` 가 새 형식에서 돈다 · `team_layout.py check` 가 읽기 실패에 3 을 낸다 · 상태 계산이 끊어진 링크와 읽기 실패의 까닭을 말한다 · 결과 대조의 「검사 불가」 첫 줄 꼴. quality-gates: 링크로 싣는 `roadmap_model.py` · `team_layout.py` 의 바뀐 점과, 이 플러그인의 skill 이 그것을 쓰는지. README 의 「옛 형식 로드맵에서만」 을 맞춘다.
- [x] **Step 2: 마지막 전체 리뷰에 이 목록을 준다.** AC1 – AC12 를 싣고 AC 마다 `AC1: 구현됨 — <근거>` 꼴(구현됨 · 미룸 · 빠짐) 한 줄로 보고하게 한다. AC12 는 걷기 전이면 `미룸` 이다. 설계의 「있는 것 검토」 절이 고른 것을 실제로 썼는지도 묻는다. 보고는 git 이 추적하지 않는 파일에 적는다.
- [x] **Step 3: 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계문서의 `## 미룸` 표에 올린다.** 받는 곳은 정해진 번호만 적고 아니면 `없음` 이다.
- [x] **Step 4: PR 을 열기 전에** `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 사용자에게 보인다.
- [x] **Step 5: 커밋** — `docs(spec-distill): 새 형식 만들기 · 끝내기의 바뀐 점을 적는다`

### Task 12: 시험용 레포에서 끝까지 걷는다

**AC:** AC12 · AC1 · AC9

정비 E7 첫 PR 이 머지되고 기본 브랜치를 다시 합친 뒤에 한다.

| 누가 | 하는 일 |
|---|---|
| 구현 담당자 | 아래 「준비물」 을 만들고 리더에게 넘긴다. 막는 문제가 나오면 고친다 |
| 리더 | 비공개 시험용 레포를 만들고 지우는 것을 사용자에게 알리고 한다. 시험 리더 세션을 띄우고, 사람 줄 관문을 켠 채 그 질문 창에 답을 넣는다. 볼 것을 보고 기록한다 |

- [x] **Step 1: 준비물(구현 담당자).** 리더가 준 레포 밖 폴더에 둔다.
  - 레포의 처음 파일: 작은 셸 도구 하나, 통과하는 테스트 하나, 기본 브랜치에서도 실패하는 테스트 하나, `REVIEW.md`(실패하는 테스트가 있으면 반려).
  - 에픽 둘짜리 brief 와 audit. 둘째가 첫째의 산출물에 기댄다. 첫 요청에 「새 형식으로 해 줘」 가 있다. 하신 말 가운데 하나는 둘째 에픽에 관한 것이다.
  - 답 대본: 관문마다 고를 선택지. 첫 에픽의 승인 뒤에 쌓을 작은 고침 하나, 미룸 답 하나(버림), 넘김 하나(첫째 → 둘째).
  - 새 실패 하나를 일부러 넣는 자리(첫 구현 시도).
- [x] **Step 2: 걷기(리더).** 로드맵 잡기 → 로드맵 PR → 에픽 둘의 설계 · 계획 · 구현 · 검수 · 머지 → `finish-check` 0 → 상태 브랜치 지우기. 첫 에픽의 계획 뒤에 세션을 비우고 다시 부른다.
- [x] **Step 3: 볼 것마다 본 결과를 적는다.**

| 볼 것 | 무엇을 보면 되나 |
|---|---|
| 새 형식으로 만들어졌다 | 로드맵 머리말 `layout: team` · `team_layout.py check` 0 · 로드맵 PR 의 `roadmap-pr-files: ONLY` |
| 로드맵 직후 첫 에픽으로 스스로 간다 | 머지 답 뒤 사용자 말 없이 첫 에픽의 설계 대화가 시작됐나 |
| 담당자가 하신 말을 받는다 | 계획 · 구현 묶음의 `읽을 것` 에 `said.md` · 담당자 기록에 그 파일을 연 흔적 |
| 승인 뒤 고침을 모아 묻는다 | INTENT.md 의 「승인 전 고침」 `결정` 줄 → 계획 확인 자리의 `spec 승인` 질문 하나 |
| 비우고 이어도 같은 자리다 | 비우기 전후 `control_plane.py show` 의 다음 할 일 |
| 나온 알림이 사실이다 | 나온 알림 줄을 모두 옮기고 줄마다 git · 파일로 맞는지 |
| 원래 실패로 반려하지 않는다 | 결과 파일 `본 실패:` 에 그 테스트 이름, 검수 결과에 그 이름의 반려가 없음 |
| 새 실패는 반려한다 | 일부러 넣은 실패가 반려 사유에 있음 |
| 끝났다 | `finish-check` 0 의 출력 전체 |

- [x] **Step 4: 가르기.** 걷기를 멈추게 한 문제는 이 계획 안에서 고치고(실패하는 테스트부터) 그 자리부터 다시 걷는다. 나머지는 설계문서 §9 에 계획 2 의 일로 적는다.
- [x] **Step 5: 기록.** PR 본문의 `## 시험용 레포에서 걷기` 에 위 표와 본 결과를 싣고 「사용자 답 아님 — E5 리더가 넣은 시험용 답」 이라고 적는다. 시험용 레포의 이름 · 세션 기록 · 이 기계의 경로는 싣지 않는다.

걷기는 2026-12-27 에 다섯 걸음 모두 끝났다. 본 결과는 PR #584 본문의 「시험용 레포에서 걷기」 와 설계 §7 에 있다. 거기서 찾은 것 가운데 셋을 이 계획에서 고쳤고(사용자 2026-12-27 「그래」), 다섯은 설계 §9 로 갔다.

- `human-check` 가 다시 승인받은 뒤에도 앞 승인 줄 때문에 1 이던 것 — `scripts/conductor_ledger.py` · `references/team-files.md` · `tests/test_human_gate.sh`(ae93e14c9)
- `user_words.py drop` 이 첫 승인 때의 표만 보던 것 — `scripts/user_words.py` · `references/user-words.md` · `tests/test_user_words.py`(3c055b8df)
- superpowers 가 남긴 `.superpowers/sdd/.gitignore` 하나로 작업 폴더 정리가 멈추던 것 — `shared/workspace/reclaim.py` · `shared/tests/test_reclaim.py`(e15e84280)

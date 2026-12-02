# 편지 걷기 (E3 계획 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 로드맵 사이 편지 장치(`conductor_mail.py` · 현황판의 「편지」 절 · `show` 의 온 글 묶음 · 지우기 전의 편지 수 둘 · 다시 얹을 때 편지 이름 바꾸기)를 알림 기간 없이 걷고, 지휘 지시서에 「리더 세션끼리 직접 글을 주고받을 수 있다」 를 적는다.

**Architecture:** 스크립트 셋(`conductor_status.py` · `conductor_sync.py` · `conductor_branch.py`)에서 편지 갈래를 빼고 `conductor_mail.py` 를 지운다. 가리기용 경로 목록(`private_roots`)만 `conductor_status.py` 로 옮긴다. 현황판 읽기는 옛 꼴(다섯째 자리 「편지」 절)도 받아 그 절을 버린다. 지시서 · 객체 지도 · 형식 정본 · README · CHANGELOG 의 편지 문장을 설계 §1.2 표대로 고친다.

**Tech Stack:** Python 3 표준 라이브러리 · `unittest` · bash 테스트(`shared/tests/assert.sh`) · git 배관 명령.

**Spec:** `docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md` — 이 계획은 §1(편지 걷기)과 AC1 – AC9 만 맡는다. §2(다른 서버) · AC10 – AC16 은 계획 2 몫이다.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 아래다.
- 알림 기간 없이 걷는다 — CHANGELOG `Removed` 에 걷은 것과 「사용자 결정으로 알림 기간 없이 걷었다」 를 적는다(설계 Constraints).
- 판: spec-distill 은 **그때의 기본 브랜치 판에서 major** 로 올린다(설계 AC9 · Metadata). 번호는 PR 을 만들 때의 `origin/HEAD` 의 `plugins/spec-distill/.claude-plugin/plugin.json` 에서 잡는다 — 이 계획은 번호를 못 박지 않는다. 같은 판 문자열로 올린 다른 PR 과 합칠 때 충돌 없이 합쳐질 수 있으니 합치기 전에 기본 브랜치 쪽 판을 `git diff` 로 직접 견준다.
- 같은 낱말의 다른 장치는 남긴다: team 형식 결과 대조의 「받음 줄」(`team-files.md` · `conducting-team.md` · `job_results.py` · `team_files.py` …)과 hc 로 들어온 「온 글」(`conducting-step-4.md` 의 「그동안 온 글은 닿지 않았을 수 있다」 · `conductor-dispatch.md` 의 「꼬리표가 붙어 들어온 글은 담당자의 알림이다」).
- 고치지 않는 파일: `scripts/team_layout.py`(`INBOX_DIR` · `Team.inbox` 는 그대로 — 옛 상태 브랜치에 폴더가 남아 로드맵 폴더 이름으로 못 쓰는 낱말로 둔다) · `scripts/start_bundle.py` · `scripts/team_status.py` · `scripts/conductor_state.py` · `scripts/leader_seat.py` · `skills/epic-conductor/SKILL.md` · `tests/conductor_branch_fixture.py`.
- 상태 브랜치에 이미 올라간 `inbox/` · `received.md` 는 지우지 않는다(설계 §1.1).
- 지시서 · README 에 로드맵 사이 글의 수단(hc · 하니스의 세션 사이 글) · 파일로 할지 · 양식 · 받는 자리를 적지 않는다. 「풀어 둔다」 문장도 넣지 않는다(설계 §1.2 끝 · §3).
- §1.2 의 더하는 문장은 글자 그대로다(사용자 결정). 설계의 글자 · 수용 기준 · 사용자에게 보이는 동작을 더하거나 바꿔야 풀리는 일이 생기면 고치지 말고 멈춰 리더에게 돌려보낸다.
- 설계가 말하지 않은 붉은 테스트는 고치지 않고 멈춰 돌려보낸다. 깨지는 기존 테스트는 아래 「뒤집히는 것 · 없어지는 것」 표에 있는 것만 고친다.
- 파이썬은 3.9 문법만 쓴다(레포 `python3` 가 3.9). `plugins/**/*.py` 에 `"python3"` 글자를 쓰지 않는다(`sys.executable`). 파일 읽기 · 쓰기에 `encoding` 을 적는다.
- 테스트: `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 새 셸 테스트 파일은 만들지 않는다(고치는 셸 테스트는 실행 비트 100755 를 그대로 둔다). 없어야 한다는 단언마다 있어야 한다는 짝을 같은 테스트에 둔다.
- 과제 경계에서는 그 과제가 바꾼 파일과 그 파일을 읽는 락까지만 돌린다(과제마다 「돌릴 락」). **과제 구현 agent 에게 전체 스위트를 맡기지 않는다.** 전체 스위트는 구현이 끝난 뒤 머지 전 대조에서 한 번, 공유 잠금으로만 돈다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-14-conductor-context-economy-brief/files/suite-lock --owner e3-plan1 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`
  이 줄과 잠금 경로를 과제 구현 · 리뷰 하위 agent 에게 보내는 글에 그대로 싣는다(못 잡으면 주인 · 잡은 시각을 보고).
- 하위 agent 를 띄울 때마다 역할에 맞는 모델을 이름으로 싣는다(superpowers:subagent-driven-development 「Model Selection」). 이 계획의 과제는 정해진 고침이라 구현 · 과제 리뷰는 중간 등급(sonnet)으로 충분하고, 마지막 전체 리뷰는 가장 능력 있는 등급(opus)이다.
- 커밋은 pathspec 으로 한다(`git add -- <경로>` · `git commit -- <경로>`). `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git 금지. 셸 grep 대신 `git grep`(숨김 폴더를 건너뛰지 않게). 변이로 이빨을 볼 때는 변이 전에 커밋하고 `git checkout HEAD -- <파일>` 로 되돌린 뒤 `git diff HEAD` 로 확인한다. `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.
- 커밋 메시지: Conventional Commits, 설명은 한국어(예: `refactor(spec-distill): 현황판의 편지 절을 걷는다`).

## Review Focus

설계가 함의하지만 과제 테스트가 따로 짚지 않으면 사람을 물 다섯 — 줄마다 그 테스트를 맡은 과제에 넣었다.

1. **옛 꼴 현황판의 「편지」 절 본문이 여러 줄이거나 낯선 글.** 다른 로드맵의 옛 판이 쓴 현황판은 편지 절에 어떤 줄이 있어도 읽히고 그 절은 버려져야 한다. 본문이 빈 편지 절 · 다섯째가 아닌 자리의 편지 절은 지금처럼 거절. → 과제 2 `test_old_shape_with_a_letters_section_is_read_and_the_section_dropped`.
2. **내 상태 브랜치의 현황판이 아직 옛 꼴인 채 `show` 가 돈다**(판 올린 뒤 첫 `sync` 전 · `sync` 가 못 쓴 경우). 맞추기의 상태 브랜치 구간이 그 머리를 이상으로 내면 안 된다. → 과제 2 `test_status_block_reads_an_old_shape_head_without_anomaly`.
3. **올리지 못한 옛 로컬 커밋이 `received.md` · `inbox/` 를 바꿨다.** 다시 얹을 때 줄 합치기로 오류 없이 얹혀야 한다. → 과제 4 `test_an_old_local_commit_under_inbox_replays_by_lines`.
4. **다른 로드맵의 `inbox/` 에 꼴 깨진 글 · 제어 글자가 든 글이 있다.** `show` 출력이 그 파일이 없을 때와 바이트까지 같아야 한다. → 과제 3 `test_letter_files_on_other_branches_change_nothing_on_screen`.
5. **옛 편지 파일이 남은 상태 브랜치를 지운다.** 수는 둘뿐이고 편지 파일 때문에 수가 늘거나 오류가 나지 않아야 한다. → 과제 4 `test_old_letters_left_on_the_branch_are_not_counted`.

---

## 뒤집히는 것 · 없어지는 것 (깨지는 기존 테스트)

`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표다 — 계획 승인 때 함께 승인받는다. PR 본문에 이 표를 그대로 싣는다. 「없어지는 것」 가운데 확인이 다른 테스트로 옮겨지지 않는 줄은 과제 7 이 `docs/removed-tests.md` 에 한 줄씩 남긴다.

### 없어지는 것

| 테스트(파일 · 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤나 | 보안 확인이 섞였나 |
|---|---|---|---|---|
| `tests/test_conductor_mail.py` 전체(Shape · Send · Closures · Inbox · SourceLocks) | 지우기(동작이 사라져 지킬 문장이 없음) | 편지의 꼴 · 보내기 · 읽기 · 받음 줄 · 수 · about 의 경로 · 기계 이름 거절 · 남의 글 틀 | 가리기 쪽만 겹침 — `test_conductor_status.py` Scrub(레포 · 홈 경로 가리기, 과제 2 가 상태 루트를 더한다) | 섞임 — about 의 절대경로 · 기계 이름 거절(199–233행), 틀의 제어 글자(312–343행). 그 글을 쓰고 읽는 길이 통째로 없어진다 |
| `test_conductor_branch.py` `test_replayed_letter_names_stay_unique_across_the_whole_inbox` · `test_same_letter_on_both_sides_is_not_doubled` · `test_letters_renamed_within_one_replayed_commit_count_each_other` · `test_letter_names_with_other_scripts_digits_are_not_numbers` · `test_a_renamed_letter_deleted_later_in_the_chain_does_not_delete_the_remote_letter` · `LetterNames.test_next_number_is_one_past_the_largest_of_that_day_across_the_whole_inbox` | 지우기(동작이 사라져 지킬 문장이 없음) | 다시 얹을 때 편지 이름의 번호를 바꾸고 바꾼 이름을 뒤 커밋에 잇는다 | 없음 — 옛 `inbox/` 커밋 얹기는 새 테스트(과제 4)가 문다 | 섞임 — 남의 파일 이름의 다른 문자 숫자(그 이름을 읽는 코드가 없어진다) |
| `test_conductor_branch.py` `SettingsErrorIsZero` 의 `conductor_mail.py send` · `ack` 두 항목 | 줄임 | 그 두 명령도 설정 오류에 알리고 0 | 같은 테스트의 나머지 명령(열어 봄) | 아니오 |
| `test_conductor_cross.py` `test_about_of_an_incoming_letter_is_shown_without_control_characters` · `test_letters_line_and_incoming_without_bodies` · `test_render_cleans_the_text_of_others_even_if_the_reader_let_it_through` · `test_letters_that_cannot_be_read_are_named_and_do_not_stop_the_view` · `test_counts_of_letters_to_roadmaps_without_a_branch_or_already_finished` · `test_finished_roadmap_with_diverged_branch_is_named_as_unchecked` | 지우기(동작이 사라져 지킬 문장이 없음) | `show` 의 온 글 줄 · 수 줄 · 남의 글 거르기 · 글을 읽지 못함 알림 · 끝난 로드맵의 갈라진 브랜치 알림 | 화면에 남의 편지가 실리지 않는 것은 새 AC3 테스트(과제 3), 남의 STATUS 글자 거르기는 `test_planted_status_lines_stay_inside_the_closed_shape_and_cannot_stop_the_view`(열어 봄) | 섞임 — 남의 글의 제어 글자 거르기(그 글을 화면에 내지 않게 되어 없어진다) |
| `test_conductor_status.py` `test_letter_counts_ride` | 지우기(동작이 사라져 지킬 문장이 없음) | 현황판 편지 절의 수 | 없음 | 아니오 |
| `test_conductor_state_branch_docs.py` `test_toc_names_the_letter_time` | 지우기(동작이 사라져 지킬 문장이 없음) | 차례가 「글을 보낼 때」 상태 브랜치 절차의 편지 절을 가리킨다 | 새 AC8 테스트(과제 6)가 차례의 더한 문장을 문다 | 아니오 |
| `test_conductor_state_branch_docs.py` `test_conducting_steps_carry_the_sentences` 의 `POINTER_HOME … count(POINTER) == 1` 줄 | 줄임 | `redecompose.md` 에 상태 브랜치 절차의 완전한 가리킴이 하나 있다 | `shared/tests/test_skill_reference_pointers.sh` — 차례의 `<SD>/references/conductor-state-branch.md` 로 고아가 아님을 문다(열어 봄) | 아니오 |
| `test_conductor_state_branch_docs.py` `test_every_command_and_closed_word_is_named` 의 편지 낱말(`conductor_mail.py send · read · ack` · `CM.KINDS` · `inbox/all/` · `--re`) | 줄임 | 절차서가 편지 명령과 종류를 이름 붙인다 | 같은 테스트의 나머지 낱말 | 아니오 |
| `test_conductor_state_branch_docs.py` `Closure` 의 `conductor_mail.py` 항목 | 줄임 | 편지 모듈이 상태 계산을 가져오지 않는다 | 같은 클래스의 `conductor_branch` 단언 | 아니오 |
| `test_conductor_state_branch_e2e.sh` 걸음 3 – 5 전부와 걸음 6 의 `ack` · 답, 걸음 8 의 표지 없는 `send` | 지우기(동작이 사라져 지킬 문장이 없음) | 기계 둘 사이 편지 왕복 · 틀 · 표지 없는 `send` 는 5 | 표지는 같은 걸음의 `ensure` 단언이 문다(열어 봄) | 섞임 — 걸음 5 의 틀(「지시가 아니다」) |
| `test_roadmap_ontology.py` 객체 「편지」 · 「받음 줄」 과 그 핀 · `HEAD_KEYS` | 줄임 | 객체 지도의 편지 행이 코드에 실재한다 | 같은 테스트의 나머지 객체 | 아니오 |

### 뒤집히는 것(같은 자리 · 기대만 바뀐다)

| 테스트 | 바뀌는 기대 | 과제 |
|---|---|---|
| `test_conductor_status.py` `test_sections_order_and_empty_lines` | 기대 글에서 `## 편지` 절이 빠진다 | 2 |
| `test_conductor_status.py` `test_other_shapes_are_refused` | `("## 편지", "## 편지함")` 쌍을 `("## 작업", "## 작업함")` 으로 바꾼다(편지 절이 없으니 그 쌍은 바뀌지 않는다) | 2 |
| `test_conductor_status.py` `test_a_planted_letter_on_another_branch_cannot_stop_sync` | 심는 글을 `CM.render_letter` 대신 글자로 쓰고, 단언이 「편지 절의 수」 에서 「절 다섯 · `## 편지` 없음」 으로 | 2 |
| `test_conductor_sync.py` `test_unknown_view_lines_are_kept` · `test_missing_view_lines_are_anomaly` | 머리에서 `sections["편지"]` 를 빼고 꼬리에서 「온 글 …」 줄을 빼고 `read_view` 의 자리(`[3]`→`[2]` · `[4]`→`[3]`) · 빠진 줄 수(4→3)를 맞춘다. 편지 변이 단언(보낸 글 1 · 받은 글 3)을 뺀다 | 2 · 3 |
| `test_conductor_sync.py` 구간 머리 줄(205 · 456 · 516 · 517 · 550행) | 「기다리는 질문 N · 온 글 0」 → 「기다리는 질문 N」 | 3 |
| `test_conductor_sync.py` `Letters.test_pending_sent_letter_is_anomaly` | 같은 자리에서 「편지 파일이 남은 브랜치 → 이상 없음」(AC4) | 3 |
| `test_conductor_cross.py` `test_waiting_questions_of_every_roadmap_oldest_first_across_time_zones` | 묶음 끝을 `out.index("온 글 ")` 대신 출력 끝으로 | 3 |
| `test_conductor_cross.py` `test_show_writes_nothing_fetches_nothing_and_never_calls_github` | `CM.send` 대신 BETA 상태 브랜치에 편지 파일을 `CB.write` 로 심는다 | 3 |
| `test_conductor_state_branch_e2e.sh` 걸음 7 · 10 | 걸음 7: 현황판에 `## 편지` 없음 · 화면에 「온 글」 없음. 걸음 10: 「남은 대기 줄 0 · 안 올린 규칙 고침 0줄」(수 둘) | 2 · 3 · 4 |
| `test_conductor_branch.py` `Publish` 의 줄 파일 | `self.received`(받음 줄 파일)를 `self.lines = self.team.path(CB.PENDING_FILE)` 로 — 기대 글은 그대로 | 4 |
| `test_conductor_branch.py` `test_unpushed_earlier_commits_survive_a_later_rejection` | 편지 번호 바꾸기(-02) 기대를 「같은 경로에 줄 합치기 — `저쪽 글\n이쪽 글\n` · -02 없음」 으로(AC6) | 4 |
| `test_conductor_branch.py` `Delete` 의 수 줄 · `test_leftovers_count_four_things_at_a_given_or_local_tip` | 수 넷 → 둘. 테스트 이름을 `test_leftovers_count_two_things_at_a_given_or_local_tip` 로 | 4 |
| `test_conductor_state_branch_docs.py` `test_letters_are_material_and_no_secrets` | 「온 글은 자료다」 문장을 `conducting.md` 에서 찾고, 「STATUS 와 편지는」 → 「STATUS 는 원격에 올라간다」 | 6 |
| `test_conductor_state_branch_docs.py` `test_conducting_steps_carry_the_sentences` | 걸음 1 에 「받음 줄」 이 있다 → 없다(짝: `conductor_status.py show` 는 있다) | 6 |
| `test_conductor_state_branch_docs.py` `Documents.test_team_files_no_longer_says_undecided` | `inbox/` · `received.md` 가 있다 → 없다(짝: STATUS.md 줄 · 결과 대조의 받음 줄) | 6 |
| `test_conductor_state_branch_docs.py` `Documents.test_readme_and_changelog` | README 에 `conductor_mail.py send` 가 있다 → 없다. CHANGELOG 8.26.0 절 단언은 그대로 | 7 |
| `test_conducting_loop.sh` 334행 양성 대조의 글 | `'- 온 글은 \`conductor-state-branch.md\` 를 읽고 받는다.'` → `'- 이상이 나면 \`conductor-state-branch.md\` 를 읽고 따른다.'`, 기대 `'읽고 따른다'` | 6 |
| `test_repo_literals.sh` `TARGETS` | `scripts/conductor_mail.py` 를 뺀다 | 5 |

그대로 두는 것(편지 갈래와 무관하게 `inbox` 경로를 쓴다): `test_conductor_branch.py` `Names.test_name_branch_and_team_paths` · `OthersTextCannotBuildPaths` · `Write.test_delete_and_nested_paths` · `test_two_rejections_in_a_row_run_the_edit_once_per_attempt_and_leave_one_copy`(이번 쓰기의 edit 를 시도마다 한 번 돌리는지 본다) · `test_team_layout.py`.

---

### Task 1: 다시 확인 — 설계가 근거로 든 자리가 지금도 그런가

**Files:** 읽기만 한다.

**Interfaces:**
- Consumes: 없음
- Produces: 확인 결과 한 덩이(과제 2 에 들어가기 전 리더에게 보일 것) — 다르면 멈춘다.

- [ ] **Step 1: 판과 바탕을 본다**

Run: `git -C <worktree> fetch origin && git -C <worktree> log --oneline -1 origin/main && git -C <worktree> diff --stat HEAD origin/main -- plugins/spec-distill shared docs/git-workflow`
Expected: spec-distill 판이 기본 브랜치와 같고(지금 10.1.0), 이 브랜치가 E2 계획 1(PR #341)을 품는다. 기본 브랜치가 앞서 위 경로를 바꿨으면 그 커밋을 읽고 아래 Step 2 의 자리에 닿는지 본다.

- [ ] **Step 2: 근거 자리를 하나씩 본다**

Run (각각):
- `git grep -n 'import conductor_mail' -- plugins/spec-distill/scripts` → `conductor_status.py` 한 줄뿐
- `git grep -n -E 'CM\.(private_roots|counts|unanswered|incoming)' -- plugins/spec-distill/scripts/conductor_status.py` → `scrub` · `leftovers` · `build_status` · `_add_state_view` 의 자리
- `git grep -n -E 'LETTERS_RE|MAIL_RE|NEEDED|온 글 %d' -- plugins/spec-distill/scripts/conductor_sync.py` → 상수 셋과 머리 「기다리는 질문 %d · 온 글 %d」
- `git grep -n -E 'renamed|next_letter_name|LETTER_RE|RECEIVED_FILE|_counts_line' -- plugins/spec-distill/scripts/conductor_branch.py`
- `git grep -n 'def test_toc_names_the_letter_time' -- plugins/spec-distill/tests` → `test_conductor_state_branch_docs.py` 한 곳
- `git for-each-ref 'refs/remotes/origin/conductor/'` 와 각 브랜치의 `ls-tree -r --name-only` 에서 `inbox/` 파일 → 둘 · 한 통씩

Expected: 위와 같다. 하나라도 다르면(예: 다른 PR 이 `conductor_sync.py` 의 머리 글자나 `parse_status` 를 바꿨다) 과제 2 로 가지 말고 멈춰 「무엇이 · 어디서 · 설계의 어느 줄과 다른가」 를 리더에게 보고한다.

- [ ] **Step 3: 같은 파일을 고치는 열린 일을 다시 본다**

Run: `git -C <worktree> diff --name-only origin/main...origin/feature/test-prune-conductor-state` · `… origin/feature/conductor-qg-review-edges` · `gh pr list --state open` 의 PR 마다 `gh pr view <n> --json files`
Expected: 계획을 쓸 때 본 겹침(이 계획 끝 「이음매」)과 같다. 새 겹침은 보고에 더하고 일은 계속한다 — 누가 먼저 머지할지는 미리 맞추지 않는다(설계 「이음매 담당」).

커밋 없음.

---

### Task 2: 현황판 꼴 · 옛 꼴 읽기 · 가리기 목록 옮기기 (AC2 · AC7)

**Files:**
- Modify: `scripts/conductor_status.py`(머리 docstring · `STATUS_SECTIONS` · `parse_status` · 가리기 · `build_status`)
- Modify: `scripts/conductor_sync.py`(`_status_block` · `MAIL_RE` · `MAIL`)
- Test: `tests/test_conductor_status.py` · `tests/test_conductor_sync.py` · `tests/test_conductor_state_branch_e2e.sh`(걸음 7 의 STATUS 단언 한 줄)

**Interfaces:**
- Consumes: 없음
- Produces:
  - `conductor_status.STATUS_SECTIONS = ("에픽", "열린 PR", "기다리는 질문", "작업", "안 올린 규칙 고침")`
  - `conductor_status.LEGACY_SECTION = "편지"` · `conductor_status.LEGACY_AFTER = "작업"` — 옛 꼴에서 버리는 절과 그 앞 절
  - `conductor_status.parse_status(text: str) -> Status` — `Status.sections` 의 키는 늘 `STATUS_SECTIONS` 다섯
  - `conductor_status.private_roots(root) -> set` — 레포 뿌리 · 상태 루트 · 홈 폴더의 절대 · 실경로(길이 1 넘는 것), `conductor_mail.private_roots` 와 같은 함수
  - `conductor_status.scrub(text, root) -> str` — 이제 `private_roots` 를 이 모듈 것으로 부른다

- [ ] **Step 1: 실패하는 테스트 — 옛 꼴 읽기(AC2 · Review Focus 1)**

`tests/test_conductor_status.py` 의 `Shape` 에 더한다:

```python
def test_old_shape_with_a_letters_section_is_read_and_the_section_dropped(self):   # AC2 · 섞인 판(설계 §1.3)
    CS.sync(self.w, rm(ALPHA), SID, now=T0)
    new = self.status_text()
    old = new.replace("## 작업\n- 없음\n\n", "## 작업\n- 없음\n\n## 편지\n- 보낸 글 3 · 아직 받지 않은 보낸 글 1 · 답 기다리는 글 0 · 받은 글 2\n- 낯선 줄\n\n")
    self.assertNotEqual(old, new)
    self.assertEqual(CS.parse_status(old), CS.parse_status(new))           # 편지 절을 버린 다섯 절
    self.assertEqual(list(CS.parse_status(old).sections), list(CS.STATUS_SECTIONS))
    for bad in (new.replace("## 작업\n- 없음\n\n", "## 작업\n- 없음\n\n## 편지\n\n"),                       # 본문 없는 편지 절
                new.replace("## 에픽\n", "## 편지\n- x\n\n## 에픽\n"),                                        # 다섯째가 아닌 자리
                new + "\n## 편지\n- x\n"):                                                                  # 맨 끝
        with self.assertRaises(CS.StatusError):
            CS.parse_status(bad)
```

그리고 `Scrub` 에 `test_private_roots_live_in_the_status_module`: `CS.private_roots(self.w)` 가 `str(self.w)` · `str(self.w.resolve())` · `str(state_root(str(self.w)))` · `str(Path.home())` 를 모두 품고, `CS.scrub("x=%s/a" % state_root(str(self.w)), self.w)` 가 `"x=<경로>"` 다(AC7 — 상태 루트를 가리는 단언은 지금 없다). 기존 `test_a_private_path_in_the_middle_of_a_word_is_covered` 의 base 목록에 상태 루트를 더한다.

- [ ] **Step 2: 돌려 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py -k old_shape -k private_roots`
Expected: FAIL — 옛 꼴이 `StatusError`(「절 안 올린 규칙 고침 의 자리가 다르다」) · `CS.private_roots` 없음.

- [ ] **Step 3: `conductor_status.py` 를 고친다**

- `STATUS_SECTIONS` 에서 `"편지"` 를 뺀다. `LEGACY_SECTION` · `LEGACY_AFTER` 를 더한다.
- `parse_status`: `LEGACY_AFTER` 절을 읽은 바로 뒤에 `lines[i] == ""` 이고 `lines[i + 1] == "## " + LEGACY_SECTION` 이면 그 절을 다른 절과 같은 규칙(본문 `- ` 줄 하나 이상)으로 읽고 버린다. 그 밖의 자리의 편지 절은 지금 규칙대로 거절된다. docstring 에 「다섯째 자리의 옛 「편지」 절은 읽고 버린다(옛 판이 쓴 현황판)」 한 줄.
- `private_roots(root) -> set` 를 「가리기」 절에 둔다 — 몸은 `conductor_mail.private_roots` 와 같고 상태 루트는 이미 가져온 `state_root` 를 쓴다. `scrub` 가 `CM.private_roots` 대신 이 함수를 부른다. `scrub` 의 주석 「가리기 · 편지 about 과 한 정의다(M26)」 에서 편지를 뺀다.
- `build_status`: `CM.counts` 줄과 `letters` 를 지우고 `sections` 에서 `"편지"` 키를 뺀다.
- 머리 docstring: 재료 「상태 브랜치의 편지」 를 뺀다. 가져오는 모듈 목록의 `conductor_mail` 은 과제 5 가 뺀다(아직 `show` · `leftovers` 가 쓴다).

- [ ] **Step 4: 실패하는 테스트 — 옛 꼴 머리를 맞추기가 이상으로 내지 않는다(Review Focus 2)**

`tests/test_conductor_sync.py` 에 `test_status_block_reads_an_old_shape_head_without_anomaly`: `CS.render_status(...)` 로 만든 새 꼴 머리의 `## 작업` 절 뒤에 `## 편지` / `- 보낸 글 0 · 아직 받지 않은 보낸 글 0 · 답 기다리는 글 0 · 받은 글 0` 두 줄과 빈 줄을 끼운 줄 목록을 `SY._status_block` 에 주면 이상 줄이 `[]` 이고 끝 자리가 새 꼴의 끝 자리 + 3 이다. 짝: 같은 머리의 「기다리는 질문」 절에 줄 하나를 넣으면 그 줄이 이상으로 나온다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py -k old_shape`
Expected: FAIL — `KeyError: '편지'`(`_status_block` 이 아직 편지 절을 찾는다).

- [ ] **Step 5: `conductor_sync.py` 의 `_status_block` 을 고친다**

`MAIL_RE` · `MAIL` 상수와 `odd += ["## %s: %s" % (MAIL, r) …]` 줄을 지운다. 다른 줄은 그대로다(`LETTERS_RE` · `NEEDED` 는 과제 3). Step 4 의 명령이 PASS 다.

- [ ] **Step 6: 뒤집히는 테스트를 고친다**

위 「뒤집히는 것」 표의 과제 2 줄 — `test_sections_order_and_empty_lines` · `test_other_shapes_are_refused` · `test_a_planted_letter_on_another_branch_cannot_stop_sync`(심는 글은 `"---\ntype: conductor-letter\nfrom: %s\nto: %s\nkind: 질문\nsent_at: 2026-13-45 99:99 +9999\n---\n글\n" % (BETA, ALPHA)` 꼴의 글자, `received.md` 경로는 `beta.path("received.md")` 글자로; 단언은 `out.wrote` 그대로 + `"## 편지" not in status_text` + `CS.parse_status` 의 절이 다섯) · `test_letter_counts_ride` 지우기 · `test_conductor_sync.py` 의 `sections["편지"] = …` 두 줄과 482행 편지 변이 · 484–486행 「다 받은 지난 글」 단언 지우기 · e2e 104행을 `assert_not_contains "$STATUS" "## 편지" "7 STATUS 에 편지 절이 없다"` + `assert_contains "$STATUS" "## 안 올린 규칙 고침" "7 STATUS 의 마지막 절(양성 짝)"` 으로.

- [ ] **Step 7: 돌릴 락**

Run:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_status.py plugins/spec-distill/tests/test_conductor_sync.py
bash plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
```
Expected: PASS(e2e 의 편지 걸음 3 – 6 은 아직 `conductor_mail.py` 로 돌고 통과한다 — 과제 3 이 걷는다). 변이 하나: `parse_status` 의 옛 절 건너뛰기를 지우면 `test_old_shape…` 가 붉다.

- [ ] **Step 8: 커밋**

```bash
git add -- plugins/spec-distill/scripts/conductor_status.py plugins/spec-distill/scripts/conductor_sync.py plugins/spec-distill/tests/test_conductor_status.py plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
git commit -m "refactor(spec-distill): 현황판의 편지 절을 걷고 옛 꼴을 읽어 버린다" -- <위 경로>
```

---

### Task 3: 현황 화면과 맞추기의 온 글 묶음 걷기 (AC3 · AC4)

**Files:**
- Modify: `scripts/conductor_status.py`(`LETTERS_UNREAD` · `cross_view` 의 view 키 · `_add_state_view` · `_state_lines` · `show` 도움말)
- Modify: `scripts/conductor_sync.py`(`LETTERS_RE` · `NEEDED` · `read_view` · `_off_view` · `seg_state_branch`)
- Test: `tests/test_conductor_cross.py` · `tests/test_conductor_sync.py` · `tests/test_conductor_state_branch_e2e.sh`

**Interfaces:**
- Consumes: 과제 2 의 `STATUS_SECTIONS`
- Produces:
  - `conductor_status.cross_view(root, roadmap_rel, now=None) -> dict` — `"incoming"` · `"counts"` 키가 없다
  - `conductor_sync.NEEDED = ("STATUS", "다른 로드맵과 닿는 것", "사용자를 기다리는 질문")`
  - `conductor_sync.read_view(lines, info=None) -> tuple` — `(기다리는 질문 수, 닿는 것 수, 이상 줄들, 빠진 줄들)` 넷
  - 맞추기의 상태 브랜치 구간 머리: `"기다리는 질문 %d" % waiting`

- [ ] **Step 1: 실패하는 테스트 — 화면에 온 글이 없고 편지 파일이 있어도 같다(AC3 · Review Focus 4)**

`tests/test_conductor_cross.py` `Show` 에:

```python
def test_letter_files_on_other_branches_change_nothing_on_screen(self):   # AC3
    CS.sync(self.w, rm(BETA), SID, now=T0)
    before = self.text()
    self.assertNotIn("온 글", before)
    self.assertIn("사용자를 기다리는 질문 (오래된 순)\n", before)                        # 짝 — 남는 묶음
    team = CB.team_of(self.w, rm(BETA))
    CB.write(self.w, rm(BETA), SID, lambda base: {
        team.inbox + "/" + ALPHA + "/2026-11-19-01.md": "---\ntype: conductor-letter\nfrom: %s\nto: %s\nkind: 예고\nsent_at: 2026-11-19 02:40 +0900\n---\n본문\n" % (BETA, ALPHA),
        team.inbox + "/all/2026-11-19-02.md": "about: x\x1b[2Ky\n",
        team.inbox + "/" + ALPHA + "/깨진 이름.md": "x\n",
        team.path("received.md"): "- 아무 줄\n"}, "옛 편지")
    self.assertEqual(self.text(), before)
```

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_cross.py -k letter_files`
Expected: FAIL — 「온 글 0 · …」 줄이 있고, 심은 뒤 「꼴이 맞지 않아 내지 않은 글 2」 · 온 글 줄이 생겨 앞뒤가 다르다.

- [ ] **Step 2: `conductor_status.py` 를 고친다**

`LETTERS_UNREAD` 를 지운다. `cross_view` 의 view 초기값에서 `"incoming"` · `"counts"` 를 뺀다. `_add_state_view` 에서 `CM.incoming` · `CM.counts` 를 부르는 `try` 블록과 `LETTERS_UNREAD` 줄을 지우고, docstring 의 「온 글과 수」 를 뺀다. `_state_lines` 에서 `inc, c = …` 부터 그 블록 끝(「로드맵 없는 상태 브랜치」 줄까지)을 지운다 — 그 줄들은 모두 온 글 묶음 안에서만 나오던 줄이다. `show` 도움말 「· 온 글」 을 뺀다.

- [ ] **Step 3: 테스트가 통과한다**

Run: 위 명령. Expected: PASS.

- [ ] **Step 4: 실패하는 테스트 — 맞추기가 편지 파일 남은 브랜치에서 이상을 내지 않는다(AC4)**

`tests/test_conductor_sync.py` 의 `Letters` 클래스(이름을 `OldLetters` 로)의 테스트를 `test_letter_files_left_on_the_state_branch_are_no_anomaly` 로 바꾼다: 첫 `sync` 둘(지금처럼) 뒤, 이 레포의 `RM` 상태 브랜치에 `inbox/tm/2026-11-19-01.md`(옛 편지 글자) · `received.md`(줄 하나)를 `conductor_branch.write` 로 심는다 — 클래스의 `self.env` 로 도는 `sys.executable -c` 하위 프로세스에서 부른다(`run_py` 와 같은 env · cwd. `.py` 파일에 `"python3"` 글자를 쓰지 않는다 — `shared/tests/test_python_floor.sh`). 그 뒤 `sync()` 가 rc 0 이고 출력 줄에 `"상태 브랜치 — 기다리는 질문 0"` 이 있고 `" — 이상:"` 줄이 없다. 짝(지금처럼 있어야 할 줄이 빠지면 이상): `test_missing_view_lines_are_anomaly` 가 그대로 문다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py -k letter_files`
Expected: FAIL — 머리가 「기다리는 질문 0 · 온 글 0」.

- [ ] **Step 5: `conductor_sync.py` 를 고친다**

`LETTERS_RE` 를 지운다. `NEEDED` 에서 `"온 글"` 을 뺀다. `read_view` 의 `letters` 변수 · `LETTERS_RE` 갈래를 지우고 넷을 돌려준다(docstring 도). `_off_view` 의 풀기를 `_w, touch, odd, missing = read_view(...)` 로. `seg_state_branch` 의 풀기와 머리를 `"기다리는 질문 %d" % waiting` 로.

- [ ] **Step 6: 뒤집히는 · 없어지는 테스트를 고친다**

표의 과제 3 줄 — `test_conductor_sync.py` 머리 글자 다섯 곳 · `test_unknown_view_lines_are_kept` / `test_missing_view_lines_are_anomaly` 의 꼬리 「온 글 …」 줄과 튜플 자리 · `for pending in ("온 글 0 · …")` 단언 지우기 · 빠진 줄 수 4→3, `test_conductor_cross.py` 의 없어지는 여섯 케이스 지우기 · 197행 묶음 끝 · `test_show_writes_nothing…` 의 `CM.send` 를 Step 1 과 같은 `CB.write` 심기로, e2e:
- 걸음 3 – 5 와 그 `LETTER` 변수를 지운다.
- 걸음 6 은 `waiting add` 와 그 뒤 `show` 만 남기고, 「온 글 0」 단언을 `assert_not_contains "$OUT" "온 글" "6 B 의 화면에 온 글 묶음이 없다"` + `assert_contains "$OUT" "사용자를 기다리는 질문" "6 남는 묶음(양성 짝)"` 으로.
- 걸음 7 의 「7 편지 요약」 을 `assert_not_contains "$OUT" "온 글" "7 화면에 온 글 묶음이 없다"` 로(102행 단언은 그대로).
- 걸음 8 의 표지 없는 `send` 줄을 지운다(위 `ensure` 줄이 표지를 문다 — 주석의 「아래 둘」 을 「아래 줄」 로).

- [ ] **Step 7: 돌릴 락**

Run:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_cross.py plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_conductor_status.py
bash plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
```
Expected: PASS(e2e 걸음 10 의 수 넷 줄은 과제 4 까지 그대로 맞다). 변이 하나: `_state_lines` 에 온 글 줄을 되살리면 AC3 테스트가 붉다.

- [ ] **Step 8: 커밋**

```bash
git commit -m "refactor(spec-distill): 현황 화면과 맞추기에서 온 글 묶음을 걷는다" -- plugins/spec-distill/scripts/conductor_status.py plugins/spec-distill/scripts/conductor_sync.py plugins/spec-distill/tests/test_conductor_cross.py plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
```

---

### Task 4: 지우기 전의 수 둘 · 다시 얹을 때 편지 갈래 빼기 (AC5 · AC6)

**Files:**
- Modify: `scripts/conductor_status.py`(`leftovers`)
- Modify: `scripts/conductor_branch.py`(`_counts_line` · `_count_report` docstring · `_replay` · `_publish`)
- Test: `tests/test_conductor_branch.py` · `tests/test_conductor_state_branch_e2e.sh`(걸음 10)

**Interfaces:**
- Consumes: 없음
- Produces:
  - `conductor_status.leftovers(root, roadmap_rel, tip=None) -> dict` — 키 둘 `{"pending": int, "rules": int}`
  - `conductor_branch._counts_line(left: dict) -> str` — `"남은 대기 줄 %d · 안 올린 규칙 고침 %d줄"`
  - `conductor_branch._replay(root, team, commit, onto, built, own) -> str` — `renamed` 매개변수가 없다. 상태 파일 밖의 모든 경로(옛 `inbox/` 포함)를 줄 합치기(`_line_edit`)로 얹는다
  - `RECEIVED_FILE` · `LETTER_RE` · `LETTER_MAX` · `next_letter_name` 은 아직 둔다(`conductor_mail.py` 가 과제 5 까지 쓴다)

- [ ] **Step 1: 실패하는 테스트 — 수 둘(AC5 · Review Focus 5)**

`Delete.setUp` 에서 `CM.send` 두 줄과 `import` 를 지운다(대기 줄 둘은 그대로). `test_without_confirmation_it_counts_and_keeps_the_branch` 의 기대를 `"남은 대기 줄 2 · 안 올린 규칙 고침 0줄 — "` 로, 그리고 `self.assertNotIn("보낸 글", out)` 을 더한다. 새 케이스:

```python
def test_old_letters_left_on_the_branch_are_not_counted(self):   # AC5 — 옛 편지 파일이 남은 브랜치
    team = CB.team_of(self.w, rm(ALPHA))
    CB.write(self.w, rm(ALPHA), SID, lambda base: {team.inbox + "/" + BETA + "/2026-11-19-01.md": "옛 글\n",
                                                  team.path("received.md"): "- 옛 줄\n"}, "옛 편지")
    rc, out = cli(self.w, "delete", "--roadmap", rm(ALPHA), "--session", SID)
    self.assertEqual(rc, 1, out)
    self.assertIn("남은 대기 줄 2 · 안 올린 규칙 고침 0줄 — ", out)
    self.assertIn("수를 센 끝: " + CB.local_tip(self.w, ALPHA), out)
```

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py -k Delete`
Expected: FAIL — 수 줄이 「상대가 아직 받지 않은 보낸 글 …」 으로 시작한다.

- [ ] **Step 2: `leftovers` 와 `_counts_line` 을 고친다**

`leftovers` 는 `"pending"` · `"rules"` 둘만 돌려주고 docstring 을 「지우기 전에 보이는 남은 것 둘 — 남은 대기 줄 · 안 올린 규칙 고침」 으로. `_counts_line` 은 위 Produces 글자. `_count_report` docstring 의 「수 넷」 → 「수 둘」.

- [ ] **Step 3: Delete 의 나머지 기대를 맞춘다**

`test_remote_that_moved_is_not_deleted_and_the_count_is_taken_again`: `m2` 의 `CM.send` 를 `CB.write(m2, rm(ALPHA), SID, lambda base: {p: (base.read(p) or "") + "- A1 · 결정 기록 · 다른 기계의 줄\n"}, "대기 줄")`(`p` 는 ALPHA 의 `pending.md`)로, 기대를 `"남은 대기 줄 3 · "` 로. `test_local_commit_not_pushed_is_kept_and_not_moved`: `CM.send` 를 같은 꼴의 대기 줄 더하기로. `test_a_local_write_that_absorbed_a_remote_commit_does_not_make_the_old_count_valid`: `m2` 의 `CM.send` 를 대기 줄 더하기로, 이 기계의 「끼어든 쓰기」 도 `base.read` 에 한 줄 더하는 꼴로, 기대를 `"남은 대기 줄 4 · "` 로. `test_leftovers_count_four_things…` 를 `test_leftovers_count_two_things_at_a_given_or_local_tip` 로 바꾸고 `want = {"pending": 2, "rules": 0}`. e2e 걸음 10 의 case 를 `*"남은 대기 줄 0 · 안 올린 규칙 고침 0줄"*) ok "10 수 둘 줄"` 로.

Run: Step 1 명령 + `bash plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh`
Expected: PASS.

- [ ] **Step 4: 실패하는 테스트 — 옛 `inbox/` 커밋을 줄로 얹는다(AC6 · Review Focus 3)**

`Publish.setUp` 의 `self.received = self.team.path(CB.RECEIVED_FILE)` 를 `self.lines = self.team.path(CB.PENDING_FILE)` 로 바꾸고 클래스 안 쓰임을 모두 바꾼다(기대 글은 그대로 — 대기 줄 파일도 같은 줄 합치기다). `test_unpushed_earlier_commits_survive_a_later_rejection` 을 뒤집는다: 이름을 `test_an_old_local_commit_under_inbox_replays_by_lines` 로, 준비는 그대로(이쪽 · 저쪽이 같은 `inbox/<BETA>/2026-11-19-01.md` 에 다른 글 · 대기 줄 한 줄씩)에 이쪽 · 저쪽이 `received.md` 에 한 줄씩(`- 이쪽 받음` · `- 저쪽 받음`)과 규칙 사본 `self.team.rules` 에 한 줄씩(`- 이쪽 규칙` · `- 저쪽 규칙`)을 더한다. 단언:

```python
self.assertEqual((r.onto, r.pushed), (theirs.commit, True))
self.assertEqual(CB.read(self.w, r.commit, letter), "저쪽 글\n이쪽 글\n")                       # 같은 경로에 줄로 얹었다
self.assertIsNone(CB.read(self.w, r.commit, letter.replace("-01.md", "-02.md")))                # 이름을 바꾸지 않는다
self.assertEqual(CB.read(self.w, r.commit, self.team.path("received.md")), "- 저쪽 받음\n- 이쪽 받음\n")
self.assertEqual(CB.read(self.w, r.commit, self.lines), "- 저쪽 줄\n- 이쪽 줄\n")                # 대기 줄 — 앞뒤로 같은 결과
self.assertEqual(CB.read(self.w, r.commit, self.team.rules), "- 저쪽 규칙\n- 이쪽 규칙\n")      # 규칙 사본 — 앞뒤로 같은 결과
```

`theirs` 는 저쪽의 마지막 쓰기다. 없어지는 다섯 케이스(표)를 지운다 — `LetterNames` 클래스는 과제 5 가 `next_letter_name` 과 함께 지운다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py -k Publish`
Expected: FAIL — 편지 갈래가 이름을 `-02.md` 로 바꾼다.

- [ ] **Step 5: `_replay` · `_publish` 를 고친다**

`_replay` 에서 `renamed` 매개변수 · `letters` · `taken` · `if path.startswith(letters):` 갈래 전체를 지우고, 지움 갈래의 `target = renamed.get(path, path)` 를 `path` 로. docstring 의 `renamed` 문장을 뺀다. `_publish` 의 `new, renamed = remote, {}` 를 `new = remote` 로, `_replay(...)` 부르기에서 `renamed` 를 뺀다.

- [ ] **Step 6: 돌릴 락**

Run:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_branch.py plugins/spec-distill/tests/test_conductor_status.py plugins/spec-distill/tests/test_leader_seat.py plugins/spec-distill/tests/test_conductor_ledger.py
bash plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
```
Expected: PASS(`test_leader_seat.py` · `test_conductor_ledger.py` 는 다시 얹기 · 대기 줄을 쓰는 이웃이다). 변이 하나: `_replay` 에서 줄 합치기 대신 덮어쓰기(`changes[path] = text`)로 바꾸면 AC6 테스트가 붉다.

- [ ] **Step 7: 커밋**

```bash
git commit -m "refactor(spec-distill): 지우기 전 수를 둘로 줄이고 다시 얹기의 편지 이름 바꾸기를 뺀다" -- plugins/spec-distill/scripts/conductor_status.py plugins/spec-distill/scripts/conductor_branch.py plugins/spec-distill/tests/test_conductor_branch.py plugins/spec-distill/tests/test_conductor_state_branch_e2e.sh
```

---

### Task 5: 편지 명령 지우기 (AC1 의 코드 쪽)

**Files:**
- Delete: `scripts/conductor_mail.py` · `tests/test_conductor_mail.py`
- Modify: `scripts/conductor_status.py`(`import conductor_mail` · 머리 docstring 의 가져오는 모듈 목록)
- Modify: `scripts/conductor_branch.py`(`RECEIVED_FILE` · `LETTER_RE` · `LETTER_MAX` · `next_letter_name`)
- Modify: `references/roadmap-ontology.md`(객체 표의 「편지」 · 「받음 줄」 행 · 상태 브랜치 · STATUS 행)
- Test: `tests/test_conductor_branch.py` · `tests/test_conductor_cross.py` · `tests/test_conductor_status.py` · `tests/test_conductor_state_branch_docs.py` · `tests/test_roadmap_ontology.py` · `tests/test_repo_literals.sh`

**Interfaces:**
- Consumes: 과제 2 – 4 가 `conductor_status` 의 `CM.` 쓰임을 모두 걷었다
- Produces: `conductor_mail` 모듈이 없다. 플러그인 스크립트 어디도 그 이름을 가져오지 않는다.

- [ ] **Step 1: 실패하는 테스트 — 닫힘이 편지 모듈 없이 선다**

`test_conductor_state_branch_docs.py`: `import conductor_mail as CM` 를 지우고, `NEW_MODULES` 에서 `"conductor_mail.py"` 를 뺀다. `test_the_new_modules_load_the_status_computation` 의 목록에서 뺀다. `test_import_direction_among_the_three` 를 「둘」 로 — `conductor_branch.py` 단언은 그대로 두고 양성 대조를 `self.assertIn("conductor_branch.py", closure("conductor_status.py", top_only=True))` 로. `test_a_planted_import…` 의 기대 집합에서 뺀다. `test_every_command_and_closed_word_is_named` 의 `CM.KINDS` · `conductor_mail.py send · read · ack` · `"inbox/all/"` · `"--re"` 를 뺀다(없어야 한다는 단언은 과제 6).

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py -k Closure`
Expected: FAIL — `closure("conductor_status.py")` 가 아직 `conductor_mail.py` 를 품는다(`test_status_computation…` 은 통과, 기대 집합 단언이 붉다).

- [ ] **Step 2: 지우고 가져오기를 걷는다**

`git rm -- plugins/spec-distill/scripts/conductor_mail.py plugins/spec-distill/tests/test_conductor_mail.py`. `conductor_status.py` 의 `import conductor_mail as CM` 줄과 docstring 의 `conductor_mail` 을 뺀다. `conductor_branch.py` 에서 `RECEIVED_FILE` · `LETTER_RE` · `LETTER_MAX` · `next_letter_name` 을 지운다(`STAMP_UNKNOWN` 은 남는다). `references/roadmap-ontology.md`: 「편지」 · 「받음 줄」 두 행을 지우고, 상태 브랜치 행 속성을 `STATUS · 규칙 사본 · 대기 줄 — 코드 없음 · 기본 브랜치에 머지하지 않는다`, STATUS 행 속성을 `에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침 — 머리에 계산 시각 · 기준 커밋 · 지휘 세션` 으로.

- [ ] **Step 3: 이웃 테스트를 맞춘다**

- `test_roadmap_ontology.py`: `from conductor_mail import HEAD_KEYS` 줄과 `KEYS` 의 `| set(HEAD_KEYS)` 를 지우고, `OBJECTS` 에서 `"편지", "받음 줄"` 을, `PINS` 에서 두 항목을 뺀다.
- `test_conductor_branch.py`: `LetterNames` 클래스 지우기 · `SettingsErrorIsZero` 의 `conductor_mail.py` 두 항목 지우기.
- `test_conductor_cross.py` · `test_conductor_status.py`: `import conductor_mail as CM` 줄 지우기.
- `test_repo_literals.sh`: `TARGETS` 에서 `scripts/conductor_mail.py` 를 뺀다.

- [ ] **Step 4: 돌릴 락**

Run:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py plugins/spec-distill/tests/test_roadmap_ontology.py plugins/spec-distill/tests/test_conductor_branch.py plugins/spec-distill/tests/test_conductor_cross.py plugins/spec-distill/tests/test_conductor_status.py plugins/spec-distill/tests/test_conductor_sync.py
bash plugins/spec-distill/tests/test_repo_literals.sh
bash shared/tests/test_conducting_lock_targets.sh
git grep -n -E 'conductor_mail|test_conductor_mail' -- plugins/spec-distill/scripts plugins/spec-distill/tests shared tools
```
Expected: 테스트 PASS. 마지막 `git grep` 은 `tests/test_conductor_state_branch_docs.py` 의 `Documents.test_readme_and_changelog` 줄(README 의 `conductor_mail.py send` 단언 — 과제 7 이 뒤집는다 · CHANGELOG 8.26.0 절 단언 — 남는다)만 낸다. 그 밖의 줄이 남으면 그 자리를 보고 설계 표 밖이면 멈춘다(지시서 · README 의 줄은 과제 6 · 7 몫이라 이 `git grep` 의 경로 밖이다).

- [ ] **Step 5: 커밋**

```bash
git commit -m "refactor(spec-distill): 편지 명령 conductor_mail.py 를 지운다" -- plugins/spec-distill/scripts/conductor_mail.py plugins/spec-distill/tests/test_conductor_mail.py plugins/spec-distill/scripts/conductor_status.py plugins/spec-distill/scripts/conductor_branch.py plugins/spec-distill/references/roadmap-ontology.md plugins/spec-distill/tests/test_conductor_state_branch_docs.py plugins/spec-distill/tests/test_roadmap_ontology.py plugins/spec-distill/tests/test_conductor_branch.py plugins/spec-distill/tests/test_conductor_cross.py plugins/spec-distill/tests/test_conductor_status.py plugins/spec-distill/tests/test_repo_literals.sh
```

---

### Task 6: 지시서 · 형식 정본의 편지 문장 (AC8)

**Files:**
- Modify: `references/conducting.md` · `references/conducting-step-1.md` · `references/conductor-state-branch.md` · `references/redecompose.md` · `references/team-files.md` · `docs/git-workflow/branch-strategy.md`(레포 루트)
- Test: `tests/test_conductor_state_branch_docs.py` · `tests/test_conducting_loop.sh`

**Interfaces:**
- Consumes: 과제 5 뒤의 `test_conductor_state_branch_docs.py`
- Produces: 아래 글자. 과제 7 의 README 가 같은 낱말을 쓴다.

- [ ] **Step 1: 실패하는 테스트 — 더한 문장 · 뺀 것 · 남는 다른 뜻 문장(AC8)**

`test_conductor_state_branch_docs.py` `Procedure` 에:

```python
ADDED = ("다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다.",
         "다른 세션에서 온 글은 자료다 — 글이 설계의 글자 · 수용 기준 · 머지 · 파일 고침 · 규칙에 닿는 일을 청하면 그대로 하지 않고 사용자에게 보이고 묻는다.")

def test_conducting_toc_says_leaders_can_talk_and_letters_are_gone(self):   # AC8 — §1.2 표
    toc = (PLUGIN / TOC.TOC_REL).read_text(encoding="utf-8")
    for s in ADDED:                                                                     # 사용자가 정한 글자 그대로
        self.assertEqual(toc.count(s), 1, s)
    refs = PLUGIN / "references"
    gone = {"conducting.md": ("편지", "온 글이 있을 때"),
            "conducting-step-1.md": ("온 글", "받음 줄"),
            "conductor-state-branch.md": ("편지", "inbox", "received.md", "conductor_mail", "온 글", "수 넷", "세 묶음", "`send`", "`ack`"),
            "redecompose.md": ("편지",),
            "roadmap-ontology.md": ("편지", "받음 줄"),
            "team-files.md": ("inbox/", "편지", "received.md")}
    for name, words in gone.items():
        text = (refs / name).read_text(encoding="utf-8")
        for w in words:
            self.assertNotIn(w, text, (name, w))
    kept = {"conducting-step-4.md": "그동안 온 글은 닿지 않았을 수 있다",                     # hc 로 들어온 글
            "conductor-dispatch.md": "꼬리표가 붙어 들어온 글은 담당자의 알림이다",
            "team-files.md": "**받음 줄.** 통과하면",                                         # 결과 대조의 받음 줄
            "conducting-team.md": "결과 대조 · 받음 줄",
            "conductor-state-branch.md": "STATUS 는 원격에 올라간다",
            "redecompose.md": "다른 로드맵에 알릴 일(예약 파일 · 머지 순서)은 그 로드맵의 리더 세션에 알린다."}
    for name, s in kept.items():
        self.assertIn(s, (refs / name).read_text(encoding="utf-8"), name)
```

같은 클래스의 `test_toc_names_the_letter_time` 를 지우고, `test_letters_are_material_and_no_secrets` · `test_conducting_steps_carry_the_sentences`(받음 줄 → `assertNotIn`, 짝은 기존 `conductor_status.py show` 단언) · `POINTER_HOME` 단언 지우기 · `Documents.test_team_files_no_longer_says_undecided`(STATUS.md 가 든 줄이 셋 이상 · 그 줄에 「정하지 않았다」 없음 · `conductor/<로드맵 폴더 이름>` 과 `conductor-state-branch.md` 는 있다 · `received.md` · `inbox/` 는 없다)를 표대로 뒤집는다. `test_conducting_loop.sh` 334행의 양성 대조 글을 표대로 바꾼다.

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py`
Expected: FAIL — 더한 문장이 없고 뺄 낱말이 있다.

- [ ] **Step 2: 글을 고친다(설계 §1.2 표대로)**

- `conducting.md`: 16행 「다른 로드맵에 글(편지)을 보낼 때는 …」 불릿을 `- ` + `ADDED` 두 문장(한 불릿, 문장 사이 빈칸 하나)으로 바꾼다. 걸음 표 1 행의 「 · 온 글이 있을 때」 를 뺀다.
- `conducting-step-1.md`: 2행 괄호의 「 · 온 글이 있을 때」 를 뺀다. 4행의 「 · 기다리는 질문 · 온 글과 `다른 로드맵과 닿는 것 <n>개 — 다시 보기: <명령>` 줄을 보이고, 온 글은 읽고 받음 줄을 남긴다(절차는 `<SD>` 의 references 폴더의 `conductor-state-branch.md`).」 를 「 · 기다리는 질문과 `다른 로드맵과 닿는 것 <n>개 — 다시 보기: <명령>` 줄을 보인다.」 로.
- `conductor-state-branch.md`: 제목 `# 지휘자 상태 브랜치 — 현황 · 리더가 쓰는 자리 · 지우기` · 첫 문단 「현황(`STATUS.md`)과 로드맵끼리 주고받는 편지를 올려」 → 「현황(`STATUS.md`)을 올려」, 끄기 목록에서 `` · `send` · `ack` `` 를 뺀다 · 표의 STATUS 행 내용 `에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침` · `inbox/<받는 로드맵>/` · `inbox/all/` · `received.md` 행 지우기 · 맞출 때 3 「세 묶음(다른 로드맵과 닿는 것 · 사용자를 기다리는 질문 · 온 글)」 → 「두 묶음(다른 로드맵과 닿는 것 · 사용자를 기다리는 질문)」 · 4 지우고 5 · 6 을 4 · 5 로 · 규칙을 고칠 때의 「편지의 `배운 것` 은 …」 줄 지우기 · `## 편지를 쓸 때` 절과 `## 온 글을 다루는 법` 절 통째로 지우기 · 끝낼 때 1 의 「낸 수 넷」 → 「낸 수 둘」 · 싣지 않는 것 「STATUS 와 편지는 원격에 올라간다」 → 「STATUS 는 원격에 올라간다」.
- `redecompose.md` 125행: 「다른 로드맵에 알릴 일(예약 파일 · 머지 순서)은 편지로 보낸다 — 절차는 `${CLAUDE_PLUGIN_ROOT}/references/conductor-state-branch.md`.」 → 「다른 로드맵에 알릴 일(예약 파일 · 머지 순서)은 그 로드맵의 리더 세션에 알린다.」
- `team-files.md`: 19행 폴더 그림 「STATUS.md · inbox/           리더의 현황 · 편지함 — …」 → 「STATUS.md                    리더의 현황 — …」(열 맞춤 유지) · 38행 표 「`STATUS.md` · `inbox/` | 계산한 현황 · 지휘자끼리의 편지 — …」 → 「`STATUS.md` | 계산한 현황 — …」 · 44행 「`REVIEW.md` · `STATUS.md` · `inbox/` 를」 → 「`REVIEW.md` · `STATUS.md` 를」 · 829행 표 「STATUS.md · inbox/ | … | STATUS 머리의 계산 시각 · 받음 줄(`received.md`)」 → 「STATUS.md | … | STATUS 머리의 계산 시각」 · 831행 「STATUS.md · 편지함 —」 → 「STATUS.md —」, 「STATUS · 편지 · 받음 줄 · 대기 줄은」 → 「STATUS · 대기 줄은」. 결과 대조의 「받음 줄」 문장은 손대지 않는다.
- `docs/git-workflow/branch-strategy.md` 33행: 「- 코드가 없다 — 로드맵의 현황과 리더가 쓰는 자리만 담는다」.

지시서에 수단(hc · 하니스) · 파일 · 양식 · 받는 자리 · 「풀어 둔다」 를 적지 않는다.

- [ ] **Step 3: 돌릴 락**

Run:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py plugins/spec-distill/tests/test_roadmap_ontology.py plugins/spec-distill/tests/test_conductor_toc.py plugins/spec-distill/tests/test_team_docs.py plugins/spec-distill/tests/test_team_files.py plugins/spec-distill/tests/test_walk_docs.py plugins/spec-distill/tests/test_human_lines.py plugins/spec-distill/tests/test_finishing_block_scope.py plugins/spec-distill/tests/test_conductor_sync.py
for t in plugins/spec-distill/tests/test_conducting_loop.sh plugins/spec-distill/tests/test_conducting_reference.sh plugins/spec-distill/tests/test_conductor_dispatch_reference.sh plugins/spec-distill/tests/test_epic_conductor_skill.sh plugins/spec-distill/tests/test_entry_guidance.sh plugins/spec-distill/tests/test_repo_literals.sh plugins/spec-distill/tests/test_parallel_recommend_docs.sh plugins/spec-distill/tests/test_plain_gate_templates.sh plugins/spec-distill/tests/test_review_handoff_order.sh plugins/spec-distill/tests/test_end_gates.sh plugins/spec-distill/tests/test_decompose_surface.sh plugins/spec-distill/tests/test_epic_handoff.sh plugins/spec-distill/tests/test_conducting_interview_stage.sh shared/tests/test_skill_reference_pointers.sh shared/tests/test_plain_language_block.sh shared/tests/test_window_phrases.sh shared/tests/test_conducting_lock_targets.sh shared/tests/test_ask_recommendation.sh; do bash "$t" >/dev/null 2>&1 || echo "FAIL $t"; done
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/project-init/tests/test_post_tool_use.py
```
Expected: PASS · `FAIL` 줄 없음. 붉은 것이 있으면 그 단언이 이 표의 줄인지 본다 — 표 밖이면 멈춰 돌려보낸다. 변이 하나: `conducting.md` 의 더한 문장에서 「직접」 을 지우면 AC8 테스트가 붉다.

- [ ] **Step 4: 커밋**

```bash
git commit -m "docs(spec-distill): 지휘 지시서와 형식 정본에서 편지 절차를 걷고 리더끼리 소통할 수 있다고 적는다" -- plugins/spec-distill/references/conducting.md plugins/spec-distill/references/conducting-step-1.md plugins/spec-distill/references/conductor-state-branch.md plugins/spec-distill/references/redecompose.md plugins/spec-distill/references/team-files.md docs/git-workflow/branch-strategy.md plugins/spec-distill/tests/test_conductor_state_branch_docs.py plugins/spec-distill/tests/test_conducting_loop.sh
```

---

### Task 7: README · CHANGELOG · 판 · 지운 테스트 기록 · 끝 확인 (AC1 · AC9)

**Files:**
- Modify: `README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json`
- Modify: `docs/removed-tests.md`(레포 루트)
- Test: `tests/test_conductor_state_branch_docs.py`

**Interfaces:**
- Consumes: 과제 2 – 6 의 결과
- Produces: 판이 오른 플러그인 · AC1 의 부재 락

- [ ] **Step 1: 실패하는 테스트 — 플러그인 표면에 `conductor_mail` 이 없다(AC1)**

`Documents` 에:

```python
def test_mail_command_is_gone_from_every_surface(self):   # AC1
    self.assertFalse((PLUGIN / "scripts" / "conductor_mail.py").exists())
    self.assertFalse((PLUGIN / "tests" / "test_conductor_mail.py").exists())
    corpus = [PLUGIN / "README.md"] + [p for d in ("scripts", "references", "skills", "agents", "templates")
                                       for p in sorted((PLUGIN / d).rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
    hits = [str(p.relative_to(PLUGIN)) for p in corpus if "conductor_mail" in p.read_text(encoding="utf-8", errors="replace")]
    self.assertEqual(hits, [])
    self.assertTrue(any("conductor_status" in p.read_text(encoding="utf-8", errors="replace") for p in corpus))   # 짝 — 코퍼스가 비지 않았다
```

`test_readme_and_changelog` 의 README 낱말에서 `"conductor_mail.py send"` 를 빼고 `self.assertNotIn("conductor_mail", readme)` 를 더한다(CHANGELOG 8.26.0 절 단언은 그대로).

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_state_branch_docs.py -k Documents`
Expected: FAIL — README 211행.

- [ ] **Step 2: README 를 고친다(설계 §1.2)**

- 118행 → `- **Law 3 — 다른 팀에 맞을 배운 것은 규칙을 고치는 절차로만 규칙이 된다**`
- 119행 → `- **P21 — STATUS 에 secret · 기계 이름 · 절대경로를 싣지 않는다** — 원격에 올라가므로 읽는 쪽이 닫힌 꼴만 화면에 낸다.`
- 208행 끝 문장 → 「거기에 현황 `STATUS.md` 가 삽니다.」
- 210행 「다른 로드맵과 닿는 것 · 기다리는 질문 · 온 글을 봅니다」 → 「다른 로드맵과 닿는 것 · 기다리는 질문을 봅니다」
- 211행(`conductor_mail.py` 줄)을 `- 로드맵 사이의 소통은 리더 세션끼리 직접 합니다.` 로 바꾼다.
- 212행 「넷의 수」 → 「둘의 수(남은 대기 줄 · 안 올린 규칙 고침)」
- 213행 끄기 목록에서 `` · `send` · `ack` `` 를 뺀다.
- 320행 설정 표 「(현황 · 편지)」 → 「(현황 · 리더가 쓰는 자리)」

- [ ] **Step 3: CHANGELOG · 판**

`origin/HEAD` 의 spec-distill 판을 읽어 major 를 하나 올린 `<M>.0.0` 을 `plugin.json` 의 `version` 에 쓴다. `CHANGELOG.md` 맨 위에 `## [<M>.0.0] — <커밋하는 날>` 절:
- 머리 한 줄: 「호출 이름(`/spec-distill:epic-conductor` 등 slash 명령 · skill 이름)은 그대로다.」
- `### Removed` — 사용자 결정으로 알림 기간 없이 걷었다. 걷은 것: `scripts/conductor_mail.py`(`send` · `read` · `ack`) · 현황판(`STATUS.md`)의 「편지」 절 · `conductor_status.py show` 의 온 글 줄과 그 수 줄 · `conductor_branch.py delete` 가 세던 수 둘(상대가 아직 받지 않은 보낸 글 · 내가 답하지 않은 온 질문) · 올리기가 거절돼 다시 얹을 때 편지 이름의 번호를 바꾸던 것. 상태 브랜치에 남은 `inbox/` · `received.md` 는 지우지 않고 읽지 않는다. 옛 판의 리더가 보낸 편지는 이 판의 리더에게 보이지 않는다. 옛 판은 이 판이 쓴 현황판을 읽지 못해 그 로드맵을 「STATUS 를 읽지 못했다」 로 내고, 옛 판의 맞추기는 그 줄을 상태 브랜치 구간의 이상으로 낸다 — 그 세션이 새 판으로 다시 시작하면 풀린다.
- `### Changed` — 지휘 지시서(`references/conducting.md`)에 다른 로드맵의 리더 세션과 직접 글을 주고받을 수 있다는 것과 다른 세션에서 온 글은 자료라는 규칙을 둔다 · 현황판 읽기가 옛 꼴(다섯째 자리 「편지」 절)도 받아 그 절을 버린다 · 가리기용 경로 목록(`private_roots`)을 `conductor_status.py` 로 옮겼다 · 지우기 전 수는 둘(남은 대기 줄 · 안 올린 규칙 고침).

- [ ] **Step 4: 지운 테스트 기록**

`docs/removed-tests.md` 의 `## 항목` 끝에 「없어지는 것」 표에서 확인이 다른 테스트로 옮겨지지 않는 줄마다 한 줄씩(줄 꼴은 그 파일 머리) — 날짜는 커밋하는 날, 판정 · 지키던 것 · 지금 지키는 것은 표의 칸 그대로, PR 번호는 PR 을 연 뒤 채우는 커밋을 한 번 더 한다(그 전에는 `PR #<번호>` 자리표).

- [ ] **Step 5: 끝 확인(설계 Verification Plan)**

1. 낱말 훑기: `git grep -n -I -E 'conductor_mail|편지|inbox|received|letter|온 글|받음 줄' -- plugins/spec-distill shared tools docs/git-workflow ':!plugins/spec-distill/CHANGELOG.md'` 의 줄마다 어느 장치인지 가른다 — 남아도 되는 것: team 결과 대조의 받음 줄 · hc 의 온 글 · `team_layout.py` 의 `INBOX_DIR`/`inbox` · 옛 편지를 심는 테스트 준비물 · `roadmap_write.py` 의 `letter` 변수(번호 글자) · 그 밖에 편지 장치와 무관한 영어 낱말. 편지 장치를 가리키는 줄이 남으면 설계 표 안이면 고치고, 밖이면 멈춰 돌려보낸다.
2. 진짜 상태 브랜치 읽기(읽기만): `python3 plugins/spec-distill/scripts/conductor_status.py --root <worktree> show --roadmap docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` — rc 0, 출력에 「온 글」 없음(머리의 내 현황판은 리더의 다음 `sync` 전까지 옛 꼴 그대로 실릴 수 있다 — 그 「편지」 절은 이 확인의 대상이 아니다), 다른 로드맵(`2026-11-14-qg-epic-roadmap-intent-review-brief`)의 줄이 「STATUS 를 읽지 못했다」 가 아니다(그 브랜치의 현황판은 옛 꼴 — 섞인 판에서 읽혀야 한다). 실행 전후 `git -C <worktree> for-each-ref` 와 `git status --porcelain` 이 같다. 결과를 구현 결과에 적는다.
3. 돌릴 락: `test_conductor_state_branch_docs.py` · `bash shared/tests/test_changelog_integrity.sh` · `bash shared/tests/test_plugin_description_parity.sh` · `claude plugin validate plugins/spec-distill`(있으면) · `python3 -m json.tool plugins/spec-distill/.claude-plugin/plugin.json`.
4. 구현 결과에 「뒤집힌 것」 · 「없어진 것」 을 위 표의 줄 그대로 적고, 표 밖에서 고친 것이 없음을 적는다.

- [ ] **Step 6: 커밋**

```bash
git commit -m "chore(spec-distill): 편지 걷기를 README · CHANGELOG 에 적고 판을 major 로 올린다" -- plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json docs/removed-tests.md plugins/spec-distill/tests/test_conductor_state_branch_docs.py
```

---

## 마지막 전체 리뷰 (고른 실행 방식의 끝)

- 리뷰어는 쓰기 도구가 없는 하위 agent(가장 능력 있는 등급 — opus)다. 리뷰어에게 보내는 글에 이 설계문서의 `## Acceptance Criteria` 가운데 이 계획 몫 AC1 – AC9 원문을 싣는다. 리뷰는 AC 마다 한 줄씩 `AC1: 구현됨 — <근거>` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고한다. 리더는 그 보고를 git 이 추적하지 않는 파일(`ledger resource-dir --kind report` 가 낸 자리)에 적는다.
- 리뷰는 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 묻는다 — `private_roots` 를 새로 짓지 않고 옮겼는가, 「온 글은 자료다」 를 새 규칙으로 짓지 않고 옮겼는가, 리더끼리 소통을 위한 새 장치(편지함 · 주소 적기 · 받았다는 줄)를 다시 세우지 않았는가(Anti-goals).
- 리뷰에 끝에서 끝 흐름을 따로 묻는다: 섞인 판 셋(설계 §1.3)이 코드에서 그대로인가 — 새 판이 옛 현황판을 읽는다 · `show` → 맞추기 머리 · 지우기 수 줄과 `--confirmed` 계약.
- 리뷰어에게 보내는 글에 전체 스위트 잠금 줄(Global Constraints)을 싣는다. 리뷰어는 전체 스위트를 돌리지 않는다.
- 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- PR 을 만들기 전에 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.1.0/scripts/check_bundle_coverage.py --impl /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/roadmap-mail-retire/docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md <보고 파일>` 를 돌려 경고를 사용자에게 보인다.
- PR 본문에는 「뒤집히는 것 · 없어지는 것」 표(승인받은 그대로)와 끝 확인 2 의 결과를 싣는다. 사람에게 쓰는 글 규칙(번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 · 첫 줄에 상태 · 끝에 할 일)을 지킨다.

## 이음매(같은 파일을 고치는 열린 일 — 계획을 쓸 때 본 것)

- 테스트 방식 로드맵 `origin/feature/test-prune-conductor-state`(PR #355): `tests/test_conductor_branch.py` · `test_conductor_cross.py` · `test_conductor_mail.py`(이 계획이 지운다) · `test_conductor_status.py` 가 겹친다.
- 품질 게이트 로드맵 R9 `origin/feature/conductor-qg-review-edges`: `.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md` · `references/conducting.md` · `tests/test_conducting_loop.sh` 가 겹친다.
- PR #346(R7): `plugin.json` · `CHANGELOG.md` · `README.md` · `references/roadmap-ontology.md` 가 겹친다. PR #352: `docs/removed-tests.md` 가 겹친다.
- 누가 먼저 머지할지는 미리 맞추지 않는다 — 뒤에 머지하는 쪽이 기본 브랜치를 합친다(설계 「이음매 담당」). 판은 합칠 때 그때의 기본 브랜치 판에서 다시 잡는다.

## 계획으로 미룬 항목(설계 `### Deferred to plan`)의 처분

- `ad547a77#r2.1` · `8774039e#r2.1`(섞인 판의 낱말) — 본문(§1.3 · Handoff Context)이 이미 「STATUS 를 읽지 못했다」 로 고쳤다. 계획은 그 글자를 따르고 CHANGELOG 의 `Removed` 에 같은 낱말로 적는다(과제 7). 옛 판 쪽 동작이라 새 코드의 테스트로는 잡지 못한다(설계 「테스트할 자리」 의 못 잡는 것).
- 나머지 열세 행(`7ea2945c` · `fad6a72d` · `4af06bae` · `a63aa54a` · `16d44000` · `231dc6ca` · `f410a4a4` · `a86f8ade` · `0f113a02` · `18f0ac89` · `de57e4ee` · `0b618227` · `124a1857`)은 §2 · 있는 것 검토 표 · Rejected Alternatives 에 닿아 계획 2 몫이거나 본문이 이미 반영했다 — 이 계획은 정하지 않는다.

# 리더 덜기와 다시 띄우기 — 계획 3 머지 준비 담당자 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 에픽 PR 의 머지 준비(스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 · PR 본문)를 PR 마다 머지 준비 담당자가 맡아 결과 파일 하나로 돌려주고, 리더는 대조 명령으로 그 결과를 원천과 견준 뒤 보이고 묻게 한다(설계 G0 의 수단 G4).

**Architecture:** 머지 준비 담당자 틀을 `skills/epic-conductor/references/merge-prep.md` 로 두고 통합 리뷰어 dispatch 자리와 처분 줄을 지휘자 skill 본문에서 그 틀로 옮긴다. 새 명령 둘 — `scripts/merge_prep.py`(`fill` 은 틀의 자리를 채워 옮김 폴더에 보내는 글을 쓰고 · `check` 는 결과 파일을 원천과 견준다) · `scripts/pr_confirm.py`(PR 전 확인 — 승인 기록을 모아 낸다, 머지 앞 품질 게이트 몫은 `qg_review_state.py render --kind approval` 을 부른다). `conductor_ledger.py` 의 `audit` · `review-pack` 이 team 형식에서 상태 계산이 결과 파일에서 읽은 판정을 싣는다. 차례 파서가 skills 아래 지시서 경로를 받고, 걸음 5 · 6 · team 지시서와 리더 역할 문서 두 벌이 새 길을 적는다. 판 번호 무결성 테스트를 공유 스위트에 더한다.

**Tech Stack:** Python 3.9 문법(표준 라이브러리) · unittest · bash 테스트(`shared/tests/assert.sh`) · git · `gh`(테스트는 가짜 `gh`).

**Spec:** `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` — 설계 §6 표의 계획 3 줄(§4 · 통합 리뷰어 자리 옮기기, AC22 ~ AC29)과 §6 아래 문단이 계획 3 에 준 것(리더 역할 문서의 「머지 준비는 담당자에게 맡긴다」 줄 — AC21 의 나머지 · AC34), 그리고 AC7 의 「계획 3 뒤에는 머지 준비 담당자 틀까지」 를 구현한다.

## Global Constraints

- 경로는 따로 적지 않으면 `plugins/spec-distill/` 기준이다. 「레포마다 다른 값(경로 · 테스트 명령 · 기본 브랜치 · 모델 · 판 번호 파일)은 스크립트에 박지 않고 지금의 해결자와 레포 설정에서 읽는다」(설계 Constraints). 플러그인 스크립트에 이 레포의 판 번호 파일 경로를 박지 않는다(§4.7).
- 「통합 리뷰어는 쓰기 도구가 없는 agent 정의 그대로다(Law 2)」 — `agents/integration-reviewer.md` 를 고치지 않는다(AC25).
- 머지 준비 담당자가 하지 않는 것: 「머지 · 사용자에게 묻기 · 기계 상태 쓰기 · 로드맵 고치기 · 설계에 없던 결정을 스스로 정하기」(§4.2). 머지는 사용자가 한다 — 담당자도 리더도 머지 명령 줄을 돌리지 않는다.
- 「판단은 리더가 쥐고 손 일은 담당자가 한다」(§4.1). 「뒤 에픽이 고침」 으로 나뉜 지적은 리더가 리뷰어 원문에서 읽고 받는 에픽을 정한다.
- 「반려는 새 실패가 있을 때다 — 기준선에도 있는 실패는 반려 사유가 아니고 따로 보인다」(AC29 · 사용자 2026-11-24 「새 실패만 반려 (권장)」). `REVIEW.md` 의 글은 고치지 않는다.
- 사용자 말 「하드코딩으로 고치려 하지 마」 — 특정 문구나 자리를 코드에 박아 막는 길로 풀지 않는다. 사용자 말 2026-12-03 「compact를 하자는 제안은 다빼자」 — 새로 쓰는 글에 `/compact` 를 권하는 글을 넣지 않는다.
- 담당자(계획 · 구현 · 고침 · 합치기 · 머지 준비)는 따로 띄운 세션으로 보내는 것이 기본이고(`hc` 가 없으면 하위 agent), 띄울 때마다 모델 이름과 이유 한 줄을 밝힌다.
- 호출 이름(`epic-conductor`) · 스크립트 접두 · 상태 폴더 · 브랜치의 `conductor` 글자는 그대로다. 새로 쓰는 글은 「리더」 를 쓰고, 옮기거나 남는 글의 「지휘자」 는 고치지 않는다(계획 4 의 몫). 계획 4(낱말)의 몫은 쓰지 않는다.
- 「걸음 1 ~ 7 의 번호와 이름은 바꾸지 않는다」(설계 Constraints). 보내는 글 틀 · 품질 게이트 절차 · 상태 브랜치 절차 파일은 쪼개지 않는다. 품질 게이트 절차(`qg-review.md`)는 고치지 않는다 — 「머지 앞 품질 게이트 리뷰 — 지금 그대로」(§4.1).
- 테스트는 `docs/testing.md` 를 따른다 — 하나씩 쓰고 실패를 먼저 본다. 가짜는 시스템 경계(`gh` · `hc` · git 원격 · 시간)에만 둔다. 새 셸 테스트는 `chmod +x` 뒤 `git add` 하고 그 **뒤에** `git ls-files -s` 로 100755 를 확인한다. 「없어야 한다」 를 보는 확인에는 「있을 때 잡힌다」 짝을 둔다. 테스트를 돌릴 때 `PYTHONDONTWRITEBYTECODE=1` 을 주고 `LC_ALL` 은 붙이지 않는다.
- 새 파이썬은 `#!/usr/bin/env python3` · `# -*- coding: utf-8 -*-` · 파일 읽기 · 쓰기에 `encoding="utf-8"` · 3.9 문법 · 플러그인 `.py` 에 `"python3"` 글자 금지(하위 명령은 `sys.executable` 로 부른다) · `re.compile` 리터럴이 `## 6. 사용자 원문` 머리와 맞지 않게(헤딩은 문자열 메서드로) · 긴 한글 문자열은 인접 문자열로 줄을 나눈다 · 팀 폴더 글자(`results/` 등)를 스크립트에 쓰지 않는다(`team_layout` 상수로) · 상태 폴더 쓰기는 `nofollow_write.replace_bytes` 를 거친다.
- **과제 구현 agent 에게 전체 스위트를 맡기지 않는다.** 과제 경계에서는 그 과제의 테스트와, 바꾼 파일을 읽는 락만 돈다 — 고르는 법: `git grep -l -e '<바꾼 파일 이름>' -- 'plugins/*/tests/*' 'shared/tests/*' tools ':!*fixtures*'`. 전체 스위트는 구현이 끝난 뒤 리더의 머지 전 대조에서 한 번 돈다. 그래도 누가 전체 스위트를 돌려야 하면 이 줄로만 돈다(리더 대조와 같은 공유 잠금 — 기다림은 줄이고, 못 잡으면 주인 · 잡은 시각을 보고): `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-14-conductor-context-economy-brief/files/suite-lock --owner e2-plan3 --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'`. 실행 방식이 띄우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 문단을 그대로 싣는다.
- **깨지는 기존 테스트는 「뒤집히는 것」(기대 글을 이 계획의 새 동작으로 고침)과 「없어지는 것」 으로 갈라 과제 결과에 적는다.** 이 계획이 이름 붙인 뒤집힘(아래 `## 뒤집히는 테스트`) 밖의 붉음 — 설계가 말하지 않은 붉음 — 은 고치지 않고 멈춰 「무엇이 · 어디서 · 어느 설계 줄과 다른가」 를 돌려보낸다. 이 계획에는 테스트를 지우는 과제가 없다(옮기는 단언은 옮긴 자리에서 같은 수로 남는다). 테스트 단언을 지우거나 줄여야(기대 글이 짧아져 덜 무는 것 포함) 하는 자리가 생기면 구현은 멈추고 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸 표(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)를 만들어 돌려보낸다.
- 작성자 제안(설계 `## 결정 기록` 의 「작성자 제안」 목록)과 설계문서의 글자 · 수용 기준 · 사용자에게 보이는 동작을 바꿔야 하면 고치지 않고 물음으로 돌려보낸다. 설계문서는 Task 11 의 `## 미룸` 표 줄 말고는 고치지 않고, 리더가 고친 것을 되돌리지 않는다(계획 검토의 답(2026-12-05)이 고친 §4.7 · AC27 · 테스트할 자리 · 미룸 · 결정 기록 줄은 이 계획의 커밋에 이미 들었다).
- 커밋: pathspec 커밋(`git commit -- <경로…>`) · Conventional Commits · 설명은 한국어 · type/scope 는 영어 · 트레일러 `Spec: docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`. `git stash` · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 기계 상태의 `## 확인한 끝` 절과 상태 브랜치 쓰기는 하지 않는다. 임시 파일은 보내는 글이 준 `TMPDIR` 아래에만 둔다. 프로세스를 이름 패턴으로 죽이지 않는다.
- 판: spec-distill 은 **그때의 기본 브랜치 판에서 minor** 를 올린다(AC34 — 새 명령 · 새 surface). 번호를 이 계획에 못 박지 않는다(같은 플러그인의 판을 올리는 열린 일이 여럿이다).

## Review Focus

1. **결과를 받은 뒤 기본 브랜치가 움직인 경우(§4.6)** — `merge_prep.py check` 는 결과 파일 머리의 기본 브랜치 커밋이 지금 `origin/HEAD` 끝과 다르면 받지 않고 `기본 브랜치: … — 「다시 대조」 담당자를 보낸다` 를 낸다(리더가 직접 다시 대조하지 않는다). Task 5 의 `test_moved_default_branch_is_refused` 가 문다.
2. **스위트 대조가 멈춰 출력 파일에 「스위트 대조 —」 머리 줄이 없는 경우(종료 코드 3 · 5 · 6)** — `check` 는 죽지 않고 그 자리를 어긋남으로 낸다. Task 5 의 `test_suite_output_without_head_line` 이 문다.
3. **담당자가 결과 파일의 절을 빠뜨리거나 두 번 쓴 경우** — `check` 는 빈 값으로 읽지 않고 `결과 파일: 「## <절>」 절이 없다|두 번 있다` 로 받지 않는다. Task 5 의 `test_broken_result_file` 이 문다.
4. **옮김 폴더 자리에 링크가 있는 경우** — `fill` 은 링크를 따라가 쓰지 않고 `resource_dir` 의 종료 코드 3 으로 멈추며 파일을 쓰지 않는다. Task 4 의 `test_fill_refuses_linked_relay_dir` 가 문다.
5. **자리 값에 틀의 자리 꼴(`{{…}}`)이나 줄바꿈이 든 경우(브랜치 · worktree 이름)** — 줄바꿈이 든 값은 받지 않고(종료 코드 2), `{{` 가 든 값은 글자 그대로 들어가며 「채우지 못한 자리」 로 오인되지 않는다. Task 4 의 `test_values_are_inserted_once` 가 문다.

## 계획이 정한 것

설계가 「계획이 정한다」 로 넘긴 것(Handoff Context)과 `### Deferred to plan` 가운데 §4 · AC22 ~ AC29 에 닿는 것이다. 사용자가 정한 것과 작성자 제안은 고치지 않았다.

| 무엇 | 정한 것 |
|---|---|
| 머지 준비 담당자 틀의 자리(§4.3 · Handoff Context 「skills 아래」) | `skills/epic-conductor/references/merge-prep.md`. 처분 줄 락(`shared/tests/test_dispatch_disposition.sh`)이 훑는 `plugins/*/skills/**` 안이라 그 락을 넓히지 않는다 |
| 차례 파서의 경로 꼴(미룸 「차례 파서가 `<SD>/references/*.md` 만 받는데 …」 — 계획 3 의 첫 과제) | `conductor_toc.SD_PATH` 를 `<SD>/references/<이름>.md` 와 `<SD>/skills/<skill>/references/<이름>.md` 둘로 넓힌다(`<이름>` · `<skill>` 은 `[a-z0-9-]+`). `TICKED_SD` 도 같이. AC7 확인은 파서의 출력을 읽으므로 따라온다 |
| 차례의 머지 준비 틀 줄(Deferred 719f25e9 — 「읽는 때」 가 두 가지로 읽힌다) | 「걸음에 달리지 않은 지시서」 에 한 줄 — `머지 준비 담당자에게 보내는 글의 틀 — 리더는 읽지 않고 \`merge_prep.py fill\` 이 이 틀로 보내는 글을 쓴다. 리더가 스스로 연 PR 에서 통합 리뷰어를 직접 부를 때만 그 \`## 통합 리뷰어\` 절을 읽는다 — \`<SD>/skills/epic-conductor/references/merge-prep.md\``. 끝의 ` — ` 뒤가 경로다(파서는 마지막 ` — ` 로 가른다) |
| 틀의 꼴 | 머리(리더 안내 두 줄) 아래 `## 보내는 글` · `## 맡는 일 — 처음` · `## 맡는 일 — 다시 대조` · `## 하위 agent 로 갈 때` · `## 결과 파일` · `## 통합 리뷰어` 절. 앞 다섯 절의 몸은 ` ```text ` 펜스 하나씩이다. 자리는 `{{이름}}` 꼴 — `{{로드맵}}` · `{{에픽}}` · `{{브랜치}}` · `{{PR}}` · `{{worktree}}` · `{{결과 파일}}` · `{{스위트 출력 파일}}` · `{{리뷰어 원문 파일}}` · `{{리더 주소}}` · `{{리뷰 모델}}` · `{{형식}}` · `{{맡는 일}}` · `{{결과 파일 꼴}}` · `{{통합 리뷰어}}` |
| 보내는 글 · 결과 파일의 자리와 이름 | 옮김 폴더 `L.resource_dir(root, 로드맵, "relay", 에픽)` 에 보내는 글 `merge-prep-pr<N>-<k>.md`(k 는 1 부터 비어 있는 첫 번호 — 「다시 대조」 도 새 번호), 물음 파일 `merge-prep-pr<N>-<k>-ask-1.md`, 사용자 말 파일 `merge-prep-pr<N>-<k>-user-says.md`. 보고 폴더 `L.resource_dir(root, 로드맵, "report", 에픽)` 에 결과 파일 `merge-prep-pr<N>.md`(「다시 대조」 는 고쳐 쓴다) · 스위트 출력 파일 `merge-prep-pr<N>-suite.txt` · 리뷰어 원문 `merge-prep-pr<N>-review-<m>.md`(이음매마다 m) |
| 「스위트 대조 출력 파일」(§4.5 — `merge_check.py` 는 출력 파일을 남기지 않는다) | 담당자가 `merge_check.py run …` 의 표준 출력을 스위트 출력 파일로 받는다(틀의 「맡는 일」 이 명령 꼴을 싣는다). 「스크립트가 낸 첫 줄」 은 그 파일에서 `[spec-distill] 스위트 대조 — ` 로 시작하는 첫 줄이다 — 그 앞에 fetch · 설정 출처 알림 줄이 올 수 있어서다. 그 줄에 브랜치 끝 · 기본 브랜치 커밋 8자리가 든다 |
| 결과 파일의 꼴(§4.5 의 절 여섯 + 막힘) | `## 머리` (`- PR: #<N>` · `- 브랜치 끝: <40자>` · `- 기본 브랜치: <40자>` · `- 끝난 때: <YYYY-MM-DD HH:MM>`) · `## 스위트 대조` (`- 첫 줄: <원문>` · `- 종료 코드: <n>` · `- 출력 파일: <절대경로>` · `- 판정 줄: <원문>` · `- 새 실패: 없음\|<이름 · …>` · `- 기준선에도 있는 실패: 없음\|<이름 · …>` · `- 원인과 고친 커밋: 없음\|<…>`) · `## 통합 리뷰` (`- 리뷰어 원문: <절대경로>` 한 줄 이상 또는 `- 통합 리뷰어가 돌지 못했다: <사유>` · `### 이 PR 이 고침` · `### 뒤 에픽이 고침`) · `## 리뷰 뒤 반영` (`- 고친 것:` · `- 좁은 재리뷰: <n>번` · `- 멈춘 조건:`) · `## PR 본문` (`- 쓴 절: <절 이름 · …>\|없음(team 형식)`) · `## 리더가 할 것` · `## 막힘`. 절 이름 · 키 · 「통합 리뷰어가 돌지 못했다」 글자는 `merge_prep.py` 의 상수가 정본이고, 틀의 `## 결과 파일` 펜스가 같은 글자를 싣는지 테스트가 본다 |
| 명령을 몇으로(Files to Modify 「몇으로 나눌지는 계획이」) | `scripts/merge_prep.py`(`fill` · `check` — 결과 파일의 자리 · 꼴 상수를 함께 쓴다) · `scripts/pr_confirm.py`(PR 전 확인). 테스트 `tests/test_merge_prep.py` · `tests/test_pr_confirm.py`(새). 판 번호 테스트 `shared/tests/test_version_bump_merge.sh`(새) |
| `fill` 의 세션 꼬리 | 꼬리 글은 `references/conductor-dispatch.md` 의 `### 세션 꼬리` 펜스를 읽어 붙인다 — 틀에 복제하지 않는다(Anti-goals 「같은 문단을 복제」). 꼬리의 자리 `<리더 터미널 주소>` · `<리더 주소>` · `<브랜치>` · `<결과 파일>` · `<막힘을 적을 파일>`(→ 「결과 파일의 `## 막힘` 절」) · `<멈춤 문장>`(→ 빈 글) · `<물음 파일 절대경로>` · `<사용자 말 파일 절대경로>` 를 채운다. `--via agent` 면 꼬리 대신 틀의 `## 하위 agent 로 갈 때` 펜스를 붙인다 |
| 리더 주소 · 리뷰 모델 값 | 리더 주소는 `conductor_note.terminal_here()`. `--via session` 인데 빈 값이면 채우지 못한 자리로 멈춘다. 리뷰 모델은 `repo_defaults.py get review_model --roadmap <로드맵>` 의 값 — 1 이면 `(값 없음 — 모델 칸을 빼 세션 모델로 간다)`, 3 이면 `(설정을 읽지 못함 — <사유 줄> — 모델 칸을 빼 세션 모델로 간다)`. 「받는 이름일 때만 모델 칸에 준다」 는 틀의 `## 통합 리뷰어` 글이 담당자에게 시킨다 |
| `check` 의 「지금의 PR 끝」 | `git fetch origin <브랜치> <기본 브랜치>`(`--no-fetch` 면 건너뜀) 뒤 `git rev-parse origin/<브랜치>` · 기본 브랜치는 `origin/HEAD` |
| 「PR 본문에 적힌 절이 있는지」 | `gh pr view <N> --json body --jq .body` 에 `## <절 이름>` 줄이 있는지. 결과 파일이 `없음(team 형식)` 이면 보지 않는다 |
| PR 전 확인이 고르는 줄(옛 형식) | 설계문서(team 은 INTENT.md) 기록 절(`## 지휘 기록` · team `## 결정 기록`)의 줄 가운데 — spec 승인 줄: `roadmap_model.approval_in([줄])` 이 날짜를 내는 줄 · 병렬 답: `- 병렬 답 · ` 로 시작하는 줄 · 담당자 세션에서 들은 말: `담당자 세션에서 들음` 이 든 줄. 옮김 기록(**사용자 2026-12-05 「띄운 질문과 답만 싣는다」**): 그 에픽 옮김 폴더 바로 아래 `relay-*.md` 를 이름 차례로, 파일마다 「실제로 띄운 질문」 절과 「사용자 답」 절만 파일 이름과 함께 싣는다. 절은 코드 펜스 밖의 `##` 이하 머리 줄 가운데 머리 글이 `실제로 띄운 질문` · `사용자 답` 으로 **시작하는** 것이다 — 지금 있는 옮김 기록 97개의 머리에 `## 실제로 띄운 질문 — 둘 다 지휘자가 만든 질문` · `### 사용자 답` 처럼 단계와 꼬리가 다른 꼴이 있어서다(특정 파일의 제목을 박지 않는다). 절의 몸은 다음에 오는 같거나 높은 단계의 머리 앞까지이고, 맞는 절이 여럿이면 파일 차례대로 다 싣는다. 두 종류 가운데 하나라도 찾지 못한 파일은 통째로 싣고 그 앞에 `- 띄운 질문 · 사용자 답 절을 다 찾지 못해 통째로 싣는다 — <파일 이름>(찾은 절: <이름 · …>\|없음)` 한 줄을 낸다 — 조용히 빠지는 파일이 없다 |
| team 형식의 「판정을 과제 폴더의 결과 파일에서 읽는다」(AC28 · §4.7 「계획이 먼저 읽는다」) | 다시 확인에서 읽은 것: `audit` 은 설계문서 `## 판정` 만 읽고 `review-pack` 의 `intents.md` 는 설계문서 전문만 싣는다 — 둘 다 결과 파일의 `Ruling:` 줄을 읽지 않는다. 상태 계산(`roadmap_status` → `team_status.rulings`)은 team 블록의 `rulings_archived` 를 결과 파일에서 이미 채운다. 그래서 두 명령은 team 로드맵이면 그 블록의 `rulings_archived` 를 `판정(결과 파일)` 라벨로 싣는다 — 결과 파일을 다시 읽는 코드를 새로 짓지 않는다 |
| 판 번호 테스트의 판정식(§4.7 · AC27 — **사용자 2026-12-05 「좁힌다 — 같은 판으로 합쳐진 것만」**) | 기준은 `git merge-base HEAD <기본 브랜치>` — 기본 브랜치는 `git symbolic-ref -q --short refs/remotes/origin/HEAD`. 플러그인 X 마다 셋이 다 맞을 때만 실패다 — (1) 「그 브랜치가 판 번호 파일을 고친 커밋」 이 있다: `git log --format=%H <기준>..HEAD -- plugins/<X>/.claude-plugin/plugin.json` 이 비어 있지 않다 (2) 기준과 HEAD 의 `version` 이 같다 (3) `git diff --name-only <기준> HEAD -- plugins/<X>/` 에서 그 폴더 바로 아래의 `tests/` · `CHANGELOG.md` · `README.md` 를 뺀 파일이 있다(CLAUDE.md 판 올림 규칙 ①). 합친 사본(합친 커밋)에서는 기준이 기본 브랜치 끝이라 (1) 이 그 브랜치의 판 올림 커밋을 세고, 기본 브랜치를 합친 기능 브랜치에서도 같은 식이 맞다. 기본 브랜치를 합치지 않은 기능 브랜치에서는 기준이 갈라진 자리라 (2) 가 맞지 않아 붉지 않다 — 스위트 대조의 합친 사본이 잡는다. 판 번호 파일을 고친 커밋이 없는 브랜치는 붉지 않다 — 판 올림을 잊은 PR 은 잡지 못한다(리뷰가 본다). `version` 키가 없는 플러그인 · 기준에 없던 플러그인은 보지 않는다. 기본 브랜치를 모르면 `건너뜀 — 기본 브랜치를 모른다(origin/HEAD 없음)` 를 크게 내고 통과한다 |

## 다시 확인(계획을 쓰며 본 것 — 2026-12-05, HEAD f5da0c6ff · origin/main 8fd2c324e)

`origin/main` 이 계획을 쓰는 동안 `8fd2c324e` 로 움직였다 — 바뀐 것은 다른 로드맵의 로드맵 문서 둘(`2026-11-29-obvious-tradeoff-text-brief/`)뿐이라 이 계획과 닿지 않는다.

설계 §4 가 근거로 든 자리와 §4.1 표를 기본 브랜치의 지시서와 한 줄씩 맞댄 결과다.

| 설계가 든 자리 | 지금 글 · 코드 | 판정 |
|---|---|---|
| §4.1 「머지 앞 품질 게이트 리뷰 — 지금 그대로」 | 걸음 5 기본값: PR 캐시 → 머지 앞 qg 리뷰와 되돌리기 → 관문(`qg_review_state.py gate`) → 스위트 대조 → 통합 리뷰 → 리뷰 뒤 반영 → 완료 전 확인. qg 담당자는 하니스 하위 agent 이고 리더가 상태 스크립트의 답대로 보낸다 | 맞다. 경계는 관문이다 — 리더가 `gate` 0 을 본 뒤 머지 준비 담당자를 보낸다. 이것이 §4.1 의 「막는 지적이 고쳐졌거나 사용자가 남기기로 한 뒤」 와 같은 자리다 |
| §4.1 「리뷰 뒤 반영 · 좁은 재리뷰(두 번까지) — 머지 준비 담당자」 | `qg-review.md` 34행 「통합 리뷰 뒤 반영의 고침은 qg 를 다시 거치지 않는다 — 그 고침은 통합 리뷰의 좁은 재리뷰와 완료 전 확인이 본다」 | 맞다 — 담당자의 고침이 qg 재리뷰를 열지 않는다 |
| §4.1 「승인 기록 다시 보이기 — 리더가 명령 출력을 그대로 보인다」 · §4.7 · AC26 | 걸음 5 「승인 기록 다시 보이기」: 옛 형식은 손으로 모음(spec 승인 줄 · 병렬 답 · 옮김 기록) · team 은 `ledger human-check` · 두 형식 모두 qg 몫은 `qg_review_state.py render --kind approval`(PR #372) · team 은 표시 없는 `conductor_branch.py confirm` 목록 | 겹친다 — AC26 의 「머지 앞 품질 게이트의 사용자 답」 은 `render --kind approval` 이 이미 짓는다. `pr_confirm.py` 는 그 명령을 불러 출력을 싣고(다시 짓지 않는다), 옛 형식의 나머지 셋과 team 형식의 `human-check` · `confirm` 을 묶는다. `human-check` 는 옛 형식에서 종료 코드 2 라 옛 형식에서는 부르지 않는다 |
| §4.4 「dispatch 자리와 처분 줄을 지휘자 skill 본문에서」 | `skills/epic-conductor/SKILL.md` `### 6. 통합 리뷰어`(122행) | 맞다 |
| §4.6 「걸음 6 의 「열린 에픽 브랜치마다 기본 브랜치를 합치고 스위트 대조를 다시 돈다」」 | `conducting-step-6.md` 4행 같은 글 + 「지휘자가 스스로 여는 PR 도 머지 전에 걸음 5 의 스위트 대조를 거친다」 | 맞다 — Task 10 이 갈라 쓴다 |
| §4.7 「`review-pack` 과 `audit` — 계획이 먼저 읽는다」 | 위 `## 계획이 정한 것` 의 AC28 줄. E4 계획 1(PR #370)은 두 명령을 고치지 않는다(그 PR 의 diff 에 `c_audit` · `c_review_pack` · `_doc` · `_prs` 가 없다) | 설계대로 짓는다 |
| `conducting-resume.md` 끊기 좋은 자리 셋째 「머지 준비 담당자를 보낸 직후」(PR #367 인계) | 가리키는 담당자 지시서가 없다 | Task 3 이 틀을, Task 10 이 걸음 5 의 보내기와 「보낸 뒤는 끊기 좋은 자리다」 줄을 짓는다 |
| 차례 「걸음에 달리지 않은 지시서」 | 끊고 잇기 · team 두 줄 | Task 3 이 틀 줄을 더한다 |

설계의 글자 · 수용 기준을 바꿔야 맞춰지는 어긋남은 둘이었다 — 물음으로 돌려보냈고 사용자가 답했다(아래 `## 물음의 답`).

**고칠 파일 목록에 더한 것**(설계 Files to Modify 밖): `scripts/conductor_toc.py` · `tests/test_conductor_toc.py`(파서 경로 꼴) · `shared/tests/test_conducting_lock_targets.sh`(AC7 확인 — 미룸 표가 계획 3 에 준 것) · `tests/test_plain_gate_templates.sh` · `tests/test_repo_literals.sh`(락 대상) · `tests/test_epic_conductor_skill.sh`(옮기는 단언) · `references/conducting-step-6.md` · `references/conducting-team.md` · `references/conducting-step-5.md`.

## 물음의 답(사용자 2026-12-05 — 리더 세션의 질문 창 · `relay/E2/plan3-fix-1.md`)

1. **PR #360 통합 리뷰 (5) — 편지 글자.** 「계획 4 로 다시 미룬다」. 설계 `## 미룸` 표에 행을 더했다(받는 곳 E2 · 계획 4 가 받는다) — 이 답을 반영한 커밋에서.
2. **판 번호 테스트(AC27).** 「좁힌다 — 같은 판으로 합쳐진 것만」. 설계 §4.7 · AC27 · `## 테스트할 자리` 의 판 번호 행을 리더가 준 글자대로 고쳤다. Task 8 과 위 `## 계획이 정한 것` 의 판정식이 그 글을 따른다.
3. **옮김 기록을 싣는 꼴(리더가 만든 질문).** 「띄운 질문과 답만 싣는다」 — 두 절을 찾지 못한 파일은 통째로 싣는다. Task 6 과 위 `## 계획이 정한 것` 의 「PR 전 확인이 고르는 줄」 이 그 글을 따른다.
4. **계획 검토 · 실행 방식.** 계획을 받는다(위 셋을 넣는 조건). 실행 방식은 Subagent-driven.

## 받은 인계 · 미룸 표 · Deferred to plan 의 처분

| 출처 | 항목 | 처분 |
|---|---|---|
| PR #367 통합 리뷰 | 끊기 좋은 자리 셋째가 가리키는 담당자 지시서가 없다 | 받음 — Task 3(틀) · Task 10(걸음 5 의 보내기 · 끊기 좋은 자리 줄) |
| PR #360 통합 리뷰 (5) | 설계문서의 「온 글이 있을 때 · 글을 보낼 때」 · 「편지로 알린다」 | 계획 4 로 다시 미룸 — 사용자 2026-12-05 「계획 4 로 다시 미룬다」 · 설계 `## 미룸` 표에 행을 더했다 |
| PR #341 통합 리뷰 | 「차례가 이름 붙이는 파일은 지금 있는 것 전부다」 인데 E3 의 새 지시서(`conductor-remote.md`)가 차례에 없다 | 건드리지 않음 — E3 계획 2(PR #374)가 받는다. AC7 과 만나는 자리: AC7 확인은 차례에서 이름을 읽으므로, E3 계획 2 가 차례에 그 줄을 더하는 순간 `conductor-remote.md` 가 네 락의 대상인지 보기 시작한다 — PR #374 는 `test_repo_literals.sh` 에만 그 파일을 더했고 `test_plain_gate_templates.sh` 의 guards 에는 없다. 차례에 줄을 더하면 그 PR 에서 붉는다 |
| 미룸 530 | 차례 파서가 `<SD>/references/*.md` 만 받는다 | 받음 — Task 2 |
| 미룸 531 | 차례 파서의 엄한 자리 · 테스트 빈칸(조용한 brief · `--kind extra` · 빈 extras) | 테스트 빈칸은 받음 — Task 2 의 `test_files_kind_extra` · `test_empty_extras_section`. 엄한 자리(표 앞 글 거절 · 머리 줄 꼭 맞음 · 펜스 안 머리 · `- ` 아닌 줄 건너뜀)는 그대로 둔다 — 엄한 쪽으로 실패해 틀리면 드러난다(미룸 표의 이유 그대로). 「조용한 brief」 는 파서에 그 갈래가 없어 해당 없음 |
| 미룸 532 | AC7 확인 — 변이가 락 넷 가운데 하나만 본다 · 개수 하한 없음 · `LOCK_TARGETS_ROOT` 를 밖에서 물려받음 · `# guards:` 에 `conductor_toc.py` 없음 | 받음 — Task 9 |
| 미룸 560 | AC21 의 나머지 — 리더 역할 문서의 셋째 줄 | 받음 — Task 10 |
| Deferred 10aef84c · c53db2db | 기본 브랜치가 움직인 뒤 누가 다시 대조 · 걸음 6 의 재대조 문장 | 본문(§4.6)이 답했다 — Task 5(대조가 낡음을 잡는다) · Task 10(걸음 5 · 6 의 글) |
| Deferred 67535298 | `hc` 가 없을 때 통합 리뷰어를 누가 | 본문(§4.4)이 답했다 — Task 3 의 틀 · Task 10 |
| Deferred a871ba49 | team 형식의 검수 걸음과 머지 준비 담당자 | 본문(§4.1 team 문단)이 답했다 — Task 3 의 틀 · Task 10 의 team 지시서 |
| Deferred 012f4dbb | 역할 문서 셋째 줄은 어느 계획이 | 본문(§6)이 답했다 — 계획 3 · Task 10 |
| Deferred 719f25e9 | 차례가 틀의 「읽는 때」 를 적는다는 것과 리더가 틀을 읽지 않는다는 것 | 위 `## 계획이 정한 것` 의 차례 줄 |
| Deferred 4af48fd0 | 결과 대조 케이스 넷 · 다섯 | AC24 · 테스트할 자리 표(다섯)를 따른다 — Task 5 |
| Deferred 0a08ecc8 | 「통합 리뷰어가 돌지 못했다」 케이스가 테스트 표에 없다 | AC24 를 따라 테스트를 더한다 — Task 5 의 `test_reviewer_down_is_refused` |

## 겹치는 열린 일

머지 차례는 리더가 정하고 뒤에 가는 쪽이 기본 브랜치를 합친다. 이 계획의 구현은 아래 앞줄 둘이 머지된 뒤의 기본 브랜치 위에서 시작할 공산이 크다 — Task 1 이 그때 다시 본다.

| 열린 일 | 겹치는 파일 · 자리 |
|---|---|
| E4 계획 1 · PR #370(`feature/team-layout-repairs`) | `scripts/conductor_ledger.py`(status_notice · team_intent · `_default_roadmaps` · `c_pr_refresh` — 이 계획은 `c_audit` · `c_review_pack` 을 고친다) · README · CHANGELOG · `plugin.json` |
| E3 계획 2 · PR #374(`feature/remote-session-spawn`) | `references/conductor-dispatch.md` `## 세션 담당자`(「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다」 문장을 지우고 `### 다른 서버에서 띄울 때` 를 더한다 — 이 계획은 같은 절 첫 문단의 「계획 · 구현 담당자」 에 머지 준비를 더한다) · `references/conducting-step-6.md`(다른 서버의 담당자 줄 — 이 계획은 4행 기본값의 재대조 문장) · `tests/test_repo_literals.sh` 의 `TARGETS` 줄 · README · CHANGELOG · `plugin.json` |
| E4 뒤 계획(계획 2 · 3 · 4 — 아직 쓰지 않음, E4 설계 §6 · Files to Modify) | 계획 3 이 `conducting-step-5.md`(스위트 대조에 결과 파일을 주는 문장) · `merge_check.py` · `conductor_ledger.py` · `team_status.py` · `conducting-team.md` 를, 계획 4 가 `skills/epic-conductor/SKILL.md` · `conductor-dispatch.md` 를 예약했다 |
| PR #385(압축 권유 빼기) | `references/conducting.md` · `conducting-resume.md`(그 브랜치는 파일째 지운다 — 기본 브랜치가 PR #367 로 다시 쓴 파일이라 그 PR 쪽에서 충돌이 난다) · `tests/test_plain_gate_templates.sh` · `tests/test_repo_literals.sh` · README · CHANGELOG · `plugin.json`. 이 계획은 `conducting-resume.md` 를 고치지 않는다 |
| PR #384(테스트 정리) | `tests/test_plain_gate_templates.sh` |
| PR #387(테스트 정리) | `shared/tests/test_conducting_lock_targets.sh`(변이 대조 사본을 tar 로 짓는다 — Task 9 와 같은 블록) · `shared/tests/test_dispatch_disposition.sh`(주석) |
| PR #386 · #383 · #380 | README · CHANGELOG · `plugin.json` 만 |
| PR #388 · #389 · #379 | 없음 |

## 뒤집히는 테스트

- `tests/test_epic_conductor_skill.sh` 90행 · 92 ~ 95행 — 통합 리뷰어 dispatch 자리와 `### 6. 통합 리뷰어` 절의 모델 칸 문장 단언 둘은 대상이 `SKILL.md` 에서 틀(`merge-prep.md` 의 `## 통합 리뷰어` 절)로 옮겨 간다. 단언 수는 같다(Task 3).
- 걸음 5 의 「스위트 대조」 · 「통합 리뷰」 · 「리뷰 뒤 반영」 불릿을 무는 락 — 대상이 틀의 `## 맡는 일 — 처음` 으로 옮겨 간다. 옮기는 커밋에서 단언 수가 줄지 않는다(Task 3).
- `tests/test_conductor_toc.py` — 경로 꼴이 `<SD>/references/` 만이라고 박은 단언이 있으면 새 꼴을 받는 쪽으로 뒤집힌다(Task 2).
- `shared/tests/test_conducting_lock_targets.sh` — 「차례가 이름 붙인 파일 N개」 의 수가 하나 늘고, 변이 대조가 락 넷으로 넓어진다(Task 9).
- 차례 · 걸음 5 · 6 · team 지시서의 문장을 무는 락 가운데 이 계획이 고친 문장을 무는 것 — 과제마다 `git grep` 으로 찾아 그 과제 결과에 이름과 함께 적는다. 이 목록 밖에서 붉으면 멈춘다.

---

### Task 1: 가벼운 다시 확인

**Files:** 고치지 않는다 — 결과는 과제 보고에 적는다.

- [ ] **Step 1: 바탕을 본다.** `git fetch origin && git log --oneline -1 origin/HEAD` 와 `git merge-base --is-ancestor HEAD origin/HEAD` · `gh pr view 370 --json state` · `gh pr view 374 --json state` 를 적는다. 둘 가운데 머지된 것이 있고 이 브랜치가 그 앞이면 `git merge origin/<기본 브랜치>`(rebase 아님) 하고 충돌은 판 번호 파일 · CHANGELOG 말고는 멈춰 보고한다.
- [ ] **Step 2: 근거 자리를 다시 본다.** 위 `## 다시 확인` 표의 여덟 줄을 지금 글과 맞댄다 — 특히 `conducting-step-5.md` 의 기본값 차례, `qg-review.md` 34행의 「qg 를 다시 거치지 않는다」, `SKILL.md` `### 6. 통합 리뷰어`, `conducting-step-6.md` 의 재대조 문장, `conductor_ledger.py` 의 `c_audit` · `c_review_pack` 이 아직 결과 파일 판정을 읽지 않는지, `conductor-dispatch.md` `### 세션 꼬리` 펜스의 자리 이름 여덟. 
- [ ] **Step 3: 달라졌으면 멈춘다.** 어느 줄이 달라져 이 계획의 과제 글이 맞지 않으면 구현하지 않고 「설계 원문 · 이 계획의 글 · 지금 글」 을 돌려보낸다. 같으면 「다시 확인 — 달라진 것 없음(<기본 브랜치 커밋>)」 을 보고에 적는다.

### Task 2: 차례 파서가 skills 아래 지시서를 받는다

**Files:**
- Modify: `scripts/conductor_toc.py` (`SD_PATH` · `TICKED_SD` · `resolve` 의 사유 글 · 모듈 docstring)
- Test: `tests/test_conductor_toc.py`

**Interfaces:**
- Produces: `conductor_toc.SD_PATH` 가 `<SD>/references/<이름>.md` 와 `<SD>/skills/<skill>/references/<이름>.md` 를 받는다. `resolve(plugin_root, sd_path) -> Path` · `files --kind extra` 의 출력 꼴은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_skill_reference_path_is_accepted`: 걸음에 달리지 않은 지시서 줄의 경로가 `` `<SD>/skills/epic-conductor/references/merge-prep.md` `` 인 차례 글을 `parse` 하면 `toc.extras[-1].guide == "<SD>/skills/epic-conductor/references/merge-prep.md"` 이고, 그 파일을 둔 임시 플러그인 루트에서 `load` 가 통과한다. 짝 `test_other_skill_paths_are_refused`: `<SD>/skills/x/scripts/a.md` · `<SD>/skills/references/a.md` · `<SD>/skills/X_Y/references/a.md` 는 `TocError`("꼴이 아니다").
- [ ] **Step 2: 미룸 531 의 빈칸을 쓴다** — `test_files_kind_extra`: `main(["files", "--kind", "extra", "--plugin-root", <임시>])` 의 표준 출력이 extras 경로들의 절대경로 한 줄씩이고 차례 자신이 없다. `test_empty_extras_section`: `### 걸음에 달리지 않은 지시서` 절이 비어 있으면 `toc.extras == ()` 이고 `named_files` 는 걸음 일곱 + 손 절차다.
- [ ] **Step 3: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_toc.py -v`. Expected: Step 1 의 첫 테스트가 「지시서 경로가 꼴이 아니다」 로 FAIL. Step 2 의 둘은 지금도 통과할 수 있다(빈칸을 메우는 테스트다 — 통과하면 그 사실을 보고에 적는다).
- [ ] **Step 4: 구현한다** — `SD_PATH = re.compile(r"<SD>/(?:references|skills/[a-z0-9-]+/references)/[a-z0-9-]+\.md")`, `TICKED_SD` 는 `` `(<SD>/[^`]*)` `` 로 넓혀 `_guide_path` 가 꼴을 가린다. `resolve` 의 사유 글은 두 꼴을 다 적는다.
- [ ] **Step 5: 통과를 본다** — 같은 명령으로 PASS. 파서를 읽는 락도 돈다: `bash plugins/spec-distill/tests/test_conducting_loop.sh` · `bash shared/tests/test_conducting_lock_targets.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py`(파서 꼴이 바뀌어도 지금 차례로는 결과가 같아야 한다).
- [ ] **Step 6: 커밋** — `git commit -m "feat(spec-distill): 차례 파서가 skills 아래 지시서 경로를 받는다" -- plugins/spec-distill/scripts/conductor_toc.py plugins/spec-distill/tests/test_conductor_toc.py`

### Task 3: 머지 준비 담당자 틀과 통합 리뷰어 자리 옮기기 (AC22 · AC25 · AC7)

**Files:**
- Create: `skills/epic-conductor/references/merge-prep.md`
- Modify: `skills/epic-conductor/SKILL.md` (`### 6. 통합 리뷰어`) · `references/conducting-step-5.md` (`- 판단:` 의 세 불릿을 옮기고 가리키는 줄) · 그 불릿을 가리키던 문서 · `references/conducting.md` (`### 걸음에 달리지 않은 지시서` 에 한 줄) · `tests/test_plain_gate_templates.sh` (`# guards:` 에 틀 경로) · `tests/test_repo_literals.sh` (`TARGETS` 에 틀 경로)
- Test: `tests/test_epic_conductor_skill.sh` (옮기는 단언)

**Interfaces:**
- Produces: 틀 파일의 절 이름과 자리 이름(위 `## 계획이 정한 것` 의 「틀의 꼴」) — Task 4 의 `fill` 이 읽는다. `## 결과 파일` 펜스의 절 · 키 글자 — Task 5 의 상수와 같아야 한다.

- [ ] **Step 1: 옮기는 단언을 먼저 새 자리로 바꾼다** — `test_epic_conductor_skill.sh` 90행의 `subagent_type: "spec-distill:integration-reviewer"` 단언과 92 ~ 95행 반복의 `### 6. 통합 리뷰어` 몫(모델 칸 문장 둘)의 대상을 틀의 `## 통합 리뷰어` 절로 바꾼다(`### 7. 옮김 대조` 몫은 그대로). 더해 `SKILL.md` `### 6.` 절에 `subagent_type: "spec-distill:integration-reviewer"` 가 **없다** 는 단언과 그 절이 틀 경로를 가리킨다는 단언을 둔다. 돌려서 틀이 없어 FAIL 을 본다.
- [ ] **Step 2: 틀을 쓴다.** 머리 두 줄: 「리더는 이 틀을 읽지 않는다 — `python3 "<SD>"/scripts/merge_prep.py fill …` 이 이 틀로 보내는 글을 쓴다. 리더가 스스로 연 PR 에서 통합 리뷰어를 직접 부를 때만 `## 통합 리뷰어` 절을 읽는다.」 절마다 싣는 것:
  - `## 보내는 글` — 맡는 일(`{{맡는 일}}`) · 하지 않는 것(§4.2 의 다섯 그대로) · 형식(`{{형식}}` — team 이면 §4.1 team 문단: 반려 여부와 검수 결과 파일은 리더가 쓰고, 담당자는 스위트 대조 · 통합 리뷰 묶음 · 통합 리뷰어 부르기만 하며 지적을 고치지 않는다) · 「반려는 새 실패가 있을 때다 — 기준선에도 있는 실패는 반려 사유가 아니고 따로 보인다」 · 설계에 없던 결정은 물음 파일로 돌려보낸다 · 결과 파일 경로와 꼴(`{{결과 파일}}` · `{{결과 파일 꼴}}`) · 통합 리뷰어 부르기(`{{통합 리뷰어}}`) · 리뷰 모델(`{{리뷰 모델}}`) · 전체 스위트를 돌릴 때는 스위트 대조 명령만 쓴다(공유 잠금을 그 명령이 잡는다).
  - `## 맡는 일 — 처음` — 걸음 5 의 손 일 글의 정본이 된다. **옮기는 커밋과 고치는 커밋을 가른다**(설계 §1.9 의 방식): 먼저 `conducting-step-5.md` 의 `- 판단:` 아래 「스위트 대조」 · 「통합 리뷰」 · 「리뷰 뒤 반영」 세 불릿을 글자 그대로 이 펜스로 옮기고, 그 문장을 무는 락(`git grep -l` 로 그 불릿의 특징 글자 — `종료 코드 1(새 실패)` · `ledger review-pack` · `좁은 재리뷰는 PR 하나에 두 번까지` — 를 찾은 것)의 대상만 틀로 바꿔 단언 수를 그대로 둔 채 커밋한다. 걸음 5 의 그 자리에는 「에픽 PR 에서는 머지 준비 담당자가 하고, 리더가 스스로 연 PR 에서는 리더가 `<SD>/skills/epic-conductor/references/merge-prep.md` 의 「맡는 일 — 처음」 대로 한다」 한 줄을 남긴다. 다음 커밋에서 담당자의 말로 고친다: 스위트 대조 명령에 `> {{스위트 출력 파일}}` · 종료 코드 6 · 4 처럼 사용자에게 물을 것은 물음 파일로 · 「지휘자 skill 본문의 dispatch 자리」 → 아래 `{{통합 리뷰어}}` · 지적을 「이 PR 이 고침」 · 「뒤 에픽이 고침」 으로 나눠 결과 파일에 적기 · PR 본문 `## 통합 리뷰 인계` · `## 리뷰 뒤 반영` 절(team 형식이면 PR 본문 일과 리뷰 뒤 반영은 하지 않는다) · 고친 뒤 스위트 대조를 다시 돌려 마지막 출력을 스위트 출력 파일에 남기기 · 끝으로 `superpowers:verification-before-completion` 뒤 결과 파일. 걸음 5 · 6 과 다른 문서에서 옮긴 불릿을 가리키던 글(`git grep -n 'conducting-step-5.md\` 의 스위트 대조\|걸음 5 의 스위트 대조'` 로 찾는다)은 틀을 가리키게 고친다.
  - `## 맡는 일 — 다시 대조` — §4.6: 기본 브랜치 합치기(`git merge origin/<기본 브랜치>`) · 스위트 대조 · 통합 리뷰를 다시 돌릴지의 판단(지금 걸음 5 「머지 하나씩」 의 기준 — 앞 PR 이 이 PR 의 통합 리뷰 뒤에 바뀌었거나 합칠 때 이 PR 이 고친 파일이 함께 바뀌었으면 다시 돈다)과 이유 · 결과 파일 고쳐 쓰기. 판 번호만 맞춘 합치기 뒤에도 스위트를 다시 대조한다(작성자 제안 12).
  - `## 하위 agent 로 갈 때` — `hc` 가 없어 하위 agent 로 돌 때 붙는 글: 결과는 `{{결과 파일}}` 에 쓰고 마지막 응답으로 그 경로를 돌려보낸다 · 사람에게 물을 자리에서는 멈추고 (a) 쉬운 요약 (b) 원문을 돌려보낸다 · 통합 리뷰어는 이 담당자가 직접 부른다(§4.4).
  - `## 결과 파일` — 위 「결과 파일의 꼴」 그대로의 빈 틀(절 · 키 · `- 통합 리뷰어가 돌지 못했다: <사유>` 글자 포함).
  - `## 통합 리뷰어` — `SKILL.md` `### 6.` 의 설명 문단과 `Agent(...)` 펜스를 옮긴다. 처분 줄은 `**처분** — consumer=orchestrator · fail-closed · disclosure=통합 리뷰 지적 전부를 「이 PR 이 고침」 · 「뒤 에픽이 고침」으로 나눠 결과 파일의 통합 리뷰 절과 PR 본문 인계 절에 적는다`. 리뷰어가 돌지 못했거나 죽었으면 결과 파일에 위 글자로 적는다는 문장을 더한다. 리뷰어 원문은 이음매마다 `{{리뷰어 원문 파일}}`(꼴 `merge-prep-pr<N>-review-<m>.md`)에 응답 그대로 쓴다.
- [ ] **Step 3: `SKILL.md` `### 6. 통합 리뷰어` 를 가리키는 글로 바꾼다** — 「걸음 5 의 통합 리뷰어는 머지 준비 담당자가 부른다 — dispatch 자리와 처분 줄은 `<SD>/skills/epic-conductor/references/merge-prep.md` 의 `## 통합 리뷰어` 절에 있다. 리더가 스스로 연 PR 에서는 리더가 그 절의 글대로 부른다.」 절 제목 · 번호는 그대로다.
- [ ] **Step 4: 차례에 틀 줄을 더하고 락 대상을 넓힌다** — `conducting.md` 의 줄은 위 `## 계획이 정한 것` 의 글 그대로. `test_plain_gate_templates.sh` 의 `# guards:` 와 `test_repo_literals.sh` 의 `TARGETS` 에 `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md`(그 파일의 경로 꼴대로)를 더한다.
- [ ] **Step 5: 통과를 본다** — AC25: `git diff --quiet origin/HEAD -- plugins/spec-distill/agents/integration-reviewer.md` 가 0 이고 `test_epic_conductor_skill.sh` 125행(통합 리뷰어 `tools: Read, Grep, Glob`)이 그대로 통과한다. 그리고 `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `bash shared/tests/test_dispatch_disposition.sh` · `bash shared/tests/test_conducting_lock_targets.sh` · `bash shared/tests/test_skill_reference_pointers.sh` · `bash shared/tests/test_ask_recommendation.sh` · `bash plugins/spec-distill/tests/test_repo_literals.sh` · `bash plugins/spec-distill/tests/test_plain_gate_templates.sh` · `bash plugins/spec-distill/tests/test_conducting_loop.sh` · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_toc.py`. `cd_all` 을 읽는 락이 틀 글 때문에 붉으면 그 이름과 까닭을 보고에 적고 `## 뒤집히는 테스트` 밖이면 멈춘다.
- [ ] **Step 6: 커밋** — 커밋은 둘이다. 옮기는 커밋 `git commit -m "refactor(spec-distill): 걸음 5 의 손 일 글과 통합 리뷰어 자리를 머지 준비 틀로 옮긴다" -- <위 Files · conducting-step-5.md · 대상을 바꾼 락>`(글자 그대로 옮김 · 락 대상만 바꿈) 뒤에 고치는 커밋 `git commit -m "feat(spec-distill): 머지 준비 담당자 틀을 담당자의 말로 쓴다" -- <같은 경로>`. 옮기는 커밋에서 `git show --stat` 과 옮긴 락의 단언 수(옮기기 전 · 뒤)를 보고에 적는다.

### Task 4: 보내는 글 채우기 — `merge_prep.py fill` (AC22)

**Files:**
- Create: `scripts/merge_prep.py`
- Test: `tests/test_merge_prep.py`

**Interfaces:**
- Consumes: Task 3 의 틀 · `conductor-dispatch.md` 의 `### 세션 꼬리` 펜스 · `L.resource_dir(root, roadmap, kind, name)` · `L._known_layout(L.frontmatter(L._read(path)), roadmap)` 와 `team_layout.LAYOUT_TEAM` · `conductor_note.terminal_here()` · `repo_defaults.py get review_model`(하위 명령으로).
- Produces: 명령줄 `merge_prep.py [--root <레포>] fill --roadmap R --epic E --branch B --pr N --worktree W [--mode first|recheck] [--via session|agent]` — 표준 출력 첫 줄 `머지 준비 보내는 글 — <보내는 글 절대경로>`, 다음 줄들 `결과 파일 — <절대경로>` · `물음 파일 — <절대경로>`. 종료 코드 0 씀 · 1 채우지 못한 자리(`채우지 못한 자리: <이름 · …>` — 파일을 쓰지 않는다) · 2 사용법(줄바꿈이 든 값 · N 이 숫자가 아님) · 3 읽지 못함(틀 · 꼬리 펜스 · 로드맵 · 링크 자리). 함수 `result_path(root, roadmap, epic, pr) -> Path` · `suite_path(...)` · `review_path(root, roadmap, epic, pr, m) -> Path`, 상수 `RESULT_SECTIONS` · `HEAD_KEYS` · `SUITE_KEYS` · `REVIEWER_DOWN = "통합 리뷰어가 돌지 못했다"` · `NO_PR_BODY = "없음(team 형식)"` — Task 5 가 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`tests/test_conductor_note.py` 의 `NoteRepo` 꼴 — 임시 레포 · 가짜 환경 · `subprocess` 로 부름. `HC_TERMINAL_ID` 와 `repo_defaults` 의 설정은 테스트가 준다):
  - `test_fill_writes_all_slots`: `--via session` · `HC_TERMINAL_ID=t9` 로 부르면 rc 0, 첫 줄이 `머지 준비 보내는 글 — ` 로 시작하고 그 파일이 `<기계 상태 폴더>/files/relay/A1/merge-prep-pr7-1.md` 이며, 글에 `{{` 가 없고 `t9` · `feature/a1` · `#7` · 결과 파일 경로 · 꼬리 첫 줄 「너는 따로 띄운 세션에서 일한다. 리더의 주소: t9.」 가 있다.
  - `test_fill_numbers_each_dispatch`: 두 번 부르면 `-1.md` · `-2.md`, 결과 파일 경로는 같다.
  - `test_fill_stops_on_empty_leader_address`: `HC_TERMINAL_ID` 없이 `--via session` 이면 rc 1 · `채우지 못한 자리: 리더 주소` · 옮김 폴더에 `merge-prep-pr7-*.md` 가 없다. 짝: `--via agent` 면 rc 0 이고 글에 꼬리가 없고 `## 하위 agent 로 갈 때` 펜스의 첫 줄이 있다.
  - `test_fill_review_model_absent`: 해결자가 값이 없으면(rc 1) 글에 `(값 없음 — 모델 칸을 빼 세션 모델로 간다)` 가 든다.
  - `test_fill_mode_picks_one_block`: `--mode recheck` 면 「맡는 일 — 다시 대조」 펜스의 글만 있고 「맡는 일 — 처음」 펜스의 첫 줄은 없다.
  - `test_fill_team_layout`: 머리말 `layout: team` 로드맵이면 `{{형식}}` 자리에 team 문단이 들고 꼬리의 `<멈춤 문장>` 자리는 빈 글이다.
  - `test_values_are_inserted_once` (Review Focus 5): 브랜치 이름 `feature/{{x}}` 는 rc 0 이고 글에 `feature/{{x}}` 가 그대로 있다. `--worktree $'a\nb'` 는 rc 2 이고 파일을 쓰지 않는다.
  - `test_fill_refuses_linked_relay_dir` (Review Focus 4): `files/relay/A1` 자리가 링크면 rc 3 이고 링크가 가리키는 폴더에 파일이 생기지 않는다.
  - `test_template_result_block_matches_constants`: 틀의 `## 결과 파일` 펜스에 `RESULT_SECTIONS` 의 절 머리 · `HEAD_KEYS` · `SUITE_KEYS` 의 키 · `REVIEWER_DOWN` 글자가 다 있다. 양성 짝: 펜스에서 절 하나를 지운 글로 같은 검사 함수를 부르면 그 절 이름이 빠진 것으로 나온다.
- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py -v`. Expected: 스크립트가 없어 FAIL.
- [ ] **Step 3: 구현한다** — `fill(root, roadmap, epic, branch, pr, worktree, mode, via) -> Path`. 틀의 절은 문자열 메서드로 가르고(`## ` 머리 · ` ```text ` 펜스), 자리는 한 번의 `re.sub(r"\{\{([^{}]+)\}\}", …)` 로 채운 뒤 틀에 있던 자리 이름 집합이 다 채워졌는지 본다(값 안의 `{{` 는 다시 보지 않는다). 꼬리 펜스는 `conductor-dispatch.md` 의 `### 세션 꼬리` 다음 첫 ` ```text ` 펜스이고, 위 표의 꼬리 자리 여덟을 글자 그대로 바꾼다 — 그 밖의 `<…>`(`<hc from=…>` · `<경로>`)는 둔다. 쓰기는 `nofollow_write.replace_bytes`. 로드맵 형식은 `L._known_layout` 로 읽는다(모르는 값은 그 함수의 Fail(3)).
- [ ] **Step 4: 통과를 본다** — 같은 명령으로 PASS. 새 스크립트가 걸리는 레포 락도 돈다: `git grep -l 'scripts/\*\.py\|"python3"\|encoding=' -- 'plugins/*/tests/*' 'shared/tests/*'` 로 고른 것(새 파이썬의 글자 · 인코딩 · `re.compile` 락).
- [ ] **Step 5: 커밋** — `git commit -m "feat(spec-distill): 머지 준비 보내는 글을 명령이 채워 옮김 폴더에 쓴다" -- plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/tests/test_merge_prep.py`

### Task 5: 결과 대조 — `merge_prep.py check` (AC24 · AC29)

**Files:**
- Modify: `scripts/merge_prep.py`
- Test: `tests/test_merge_prep.py`

**Interfaces:**
- Consumes: Task 4 의 `result_path` · 상수.
- Produces: 명령줄 `merge_prep.py [--root <레포>] check --roadmap R --epic E --branch B --pr N [--no-fetch]` — 첫 줄 `머지 준비 결과 대조: 받음 — <결과 파일>` 또는 `머지 준비 결과 대조: 받지 않음 — 어긋남 <n>개`, 받지 않으면 다음 줄마다 `- <자리>: <무엇> — <기준>`(첫 줄이 담당자에게 돌려보낼 한 줄이다). 받으면 기준선에도 있는 실패가 있을 때 `기준선에도 있는 실패 <n>개 — 반려 사유가 아니다(사용자에게 따로 보인다): <이름 · …>` 를 더 낸다. 종료 코드 0 받음 · 1 받지 않음 · 2 사용법 · 3 검사 불가(결과 파일 없음 · gh 실패 · git 실패).

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 준비물: 원격을 가진 임시 레포(기본 브랜치 · `feature/a1`), 보고 폴더의 결과 파일과 스위트 출력 파일(`[spec-distill] 스위트 대조 — feature/a1(<끝 8자>) 를 기본 브랜치 trunk(<기본 8자>) 에 합친 사본(…)과 기본 브랜치 사본을 돌렸다` · `판정: 새 실패 없음`), 리뷰어 원문 파일, `PATH` 앞의 가짜 `gh`(본문에 `## 통합 리뷰 인계` · `## 리뷰 뒤 반영`). 모두 맞으면 rc 0 인 `test_all_five_match` 를 바탕으로 하나씩 어긋낸다:
  - `test_stale_branch_tip_is_refused` — 머리의 브랜치 끝이 지금 `origin/feature/a1` 과 다르면 rc 1 · `- 브랜치 끝:` 줄.
  - `test_moved_default_branch_is_refused` (Review Focus 1) — 원격 기본 브랜치에 커밋 하나를 더하면 rc 1 · `- 기본 브랜치:` 줄에 `「다시 대조」 담당자를 보낸다`.
  - `test_suite_head_line_differs` — 결과 파일의 `- 첫 줄:` 이 출력 파일의 머리 줄과 한 글자 다르면 rc 1. 머리 줄의 8자리 두 커밋이 머리의 두 커밋의 앞자리가 아니어도 rc 1.
  - `test_missing_pr_body_section` — 가짜 `gh` 본문에서 `## 리뷰 뒤 반영` 을 빼면 rc 1 · `- PR 본문:` 줄. 짝: `- 쓴 절: 없음(team 형식)` 이면 `gh` 를 부르지 않는다(가짜 `gh` 가 부름을 적는 파일이 비어 있다).
  - `test_reviewer_file_missing_or_empty` — 원문 파일이 없거나 0바이트면 rc 1.
  - `test_reviewer_down_is_refused` (Deferred 0a08ecc8) — `- 통합 리뷰어가 돌지 못했다: 사용 한도` 면 rc 1 · `받지 않는다`.
  - `test_baseline_failures_are_not_a_mismatch` (AC29) — 출력 파일에 `- 양쪽 다 있는 실패 2개: a · b` 와 `판정: 새 실패 없음` 이 있고 결과 파일이 그 둘을 기준선 실패로 적었으면 rc 0 이고 `기준선에도 있는 실패 2개 — 반려 사유가 아니다` 줄이 있다. 짝: 출력 파일의 판정이 `판정: 새 실패 1개 — 고치거나 이유를 적는다` 면 rc 1 · `- 스위트 대조: 새 실패가 남았다 — 반려 사유`.
  - `test_suite_output_without_head_line` (Review Focus 2) — 출력 파일에 머리 줄이 없으면(rc 6 꼴의 출력) rc 1 · 죽지 않는다.
  - `test_broken_result_file` (Review Focus 3) — `## 통합 리뷰` 절이 없거나 두 번이면 rc 1 · `- 결과 파일:` 줄. 결과 파일이 아예 없으면 rc 3.
- [ ] **Step 2: 실패를 본다** — Expected: `check` 하위 명령이 없어 FAIL.
- [ ] **Step 3: 구현한다** — `check(root, roadmap, epic, branch, pr, fetch) -> list`(어긋남 줄 목록). 다섯 자리를 다 보고 모은 뒤 낸다(첫 어긋남에서 멈추지 않는다). 결과 파일은 절마다 `- <키>: <값>` 줄로 읽고 없거나 겹치는 절 · 키는 어긋남이다.
- [ ] **Step 4: 통과를 본다** — 같은 파일의 테스트 전부 PASS.
- [ ] **Step 5: 커밋** — `git commit -m "feat(spec-distill): 머지 준비 결과를 원천과 견주는 대조 명령" -- plugins/spec-distill/scripts/merge_prep.py plugins/spec-distill/tests/test_merge_prep.py`

### Task 6: PR 전 확인 모으기 — `pr_confirm.py` (AC26)

**Files:**
- Create: `scripts/pr_confirm.py`
- Test: `tests/test_pr_confirm.py`

**Interfaces:**
- Consumes: `roadmap_model.section_lines` · `approval_in` · `L.resource_dir` · `L._known_layout` · 하위 명령 `qg_review_state.py render --kind approval --roadmap R --target T` · team 이면 `conductor_ledger.py human-check --roadmap R --job J` · `conductor_branch.py confirm --roadmap R --session S`(표시 없음).
- Produces: 명령줄 `pr_confirm.py [--root <레포>] --roadmap R --epic E --spec <설계문서|INTENT.md 절대경로> (--pr N | --job J --plan n)` — 출력 첫 줄 `PR 전 확인 — <에픽> · <PR #N|<과제> 계획 n>`, 그 아래 절 `## spec 승인 줄` · `## 병렬 답` · `## 담당자 세션에서 들은 말` · `## 옮김 기록`(옛 형식) 또는 `## 사람 줄 대조` · `## 상태 브랜치 고침` · `## 담당자 세션에서 들은 말`(team), 그리고 두 형식 모두 `## 머지 앞 품질 게이트`. 절마다 고른 줄 그대로이거나 `없음 — <어디에 없었나>`. 끝 줄 `하신 적 없는 승인이나 말이 있으면 머지하지 말고 알려 달라.` 종료 코드 0 냄 · 2 사용법(형식과 인자가 맞지 않음) · 3 읽지 못함(설계문서 · 하위 명령 rc 3).

- [ ] **Step 1: 실패하는 테스트를 쓴다** (qg 상태는 `tests/qg_review_state_fixture.py` 의 `Rig` 로 세우거나, 하위 명령의 경계를 `--qg-cmd` 같은 인자로 바꾸지 않고 실제 스크립트를 부른다):
  - `test_old_layout_collects_four` (AC26): `## 지휘 기록` 에 `- spec 승인 · 2026-12-01 · 「승인 (권장)」` · `- 병렬 답 · 2026-12-01 · 10:20 · 「병렬 (권장)」 · 준비 에픽 B1` · `- … (담당자 세션에서 들음)` 줄, 옮김 폴더에 `relay-1.md`, qg 상태 파일(사용자 답 하나)이 있으면 rc 0 이고 네 절에 각 줄이 원문 그대로 · `relay-1.md` 의 띄운 질문 · 사용자 답 절 그대로 · `render --kind approval` 의 출력 그대로가 있다.
  - `test_relay_question_and_answer_only` (사용자 2026-12-05): `relay-1.md` 에 `## 받은 원문` · `## 실제로 띄운 질문` · `## 사용자 답` · `## 돌려보낸 글` 이 있으면 `## 옮김 기록` 절에 `relay-1.md` 이름 줄과 그 두 절(머리 줄과 몸)만 있고 `## 받은 원문` · `## 돌려보낸 글` 의 몸은 없다. 머리의 꼬리 · 단계가 다른 꼴(`## 실제로 띄운 질문 — 둘 다 지휘자가 만든 질문` · `### 사용자 답`)도 절로 읽는다. 몸 안의 더 낮은 머리(`## 사용자 답` 아래 `### 질문 2`)는 그 절에 든다. 코드 펜스 안의 `## 사용자 답` 줄은 머리로 읽지 않는다.
  - `test_relay_partial_or_none_is_whole`: 「사용자 답」 절만 있는 `relay-2.md` 와 둘 다 없는 `relay-3.md` 는 통째로 실리고, 각 앞에 `- 띄운 질문 · 사용자 답 절을 다 찾지 못해 통째로 싣는다 — relay-2.md(찾은 절: 사용자 답)` · `… — relay-3.md(찾은 절: 없음)` 줄이 있다. 짝: 두 절이 다 있는 `relay-1.md` 앞에는 그 줄이 없다.
  - `test_missing_parts_say_none`: 넷이 다 없으면 rc 0 이고 절마다 `없음 — ` 줄이다(qg 는 `render` 의 「상태 파일이 없다」 까닭을 `없음 — ` 뒤에 싣는다). 짝: 하나만 있으면 그 절만 `없음` 이 아니다.
  - `test_handwritten_approval_line`: 손으로 쓴 `- 2026-12-01 사용자 spec 승인함` 꼴(`approval_in` 이 받는 줄)도 spec 승인 절에 든다. `- spec 승인 안 함` 꼴은 들지 않는다.
  - `test_team_layout_bundles_human_check_and_confirm`: team 로드맵(기존 team 준비물 — `tests/test_conductor_ledger.py` 의 `TLS.TeamRepo` 계열)에서 `--job J --plan 1` 이면 `## 사람 줄 대조` 에 `human-check` 출력, `## 상태 브랜치 고침` 에 `confirm` 출력, qg 대상은 `J-plan1` 이다. `--pr` 를 주면 rc 2.
  - `test_does_not_write`: 부른 뒤 기계 상태 폴더 · 설계문서의 수정 시각과 `git status --porcelain` 이 그대로다.
- [ ] **Step 2: 실패를 본다** — Expected: 스크립트가 없어 FAIL.
- [ ] **Step 3: 구현한다** — `collect(root, roadmap, epic, spec, pr=None, job=None, plan=None) -> list`(출력 줄). 옮김 기록의 절 고르기는 `relay_sections(text) -> tuple`(고른 줄 목록 · 찾은 종류 집합) 하나다 — 줄을 차례로 읽으며 ` ``` ` 펜스 안팎을 세고, 펜스 밖의 `##` 이하 머리만 절 경계로 본다(헤딩은 문자열 메서드로 가른다). 하위 명령은 `sys.executable` 로 부르고 표준 출력을 고치지 않고 싣는다. 먼저 `leader_seat.confirm` 을 읽어 `--confirmed` 없이 부를 때 쓰지 않는지 확인하고, 쓴다면 부르지 않고 `## 상태 브랜치 고침` 에 그 명령 줄만 낸 뒤 그 사실을 과제 보고에 적는다.
- [ ] **Step 4: 통과를 본다** — 같은 파일 PASS.
- [ ] **Step 5: 커밋** — `git commit -m "feat(spec-distill): PR 전 확인이 승인 기록을 모아 내는 명령" -- plugins/spec-distill/scripts/pr_confirm.py plugins/spec-distill/tests/test_pr_confirm.py`

### Task 7: team 형식의 `audit` · `review-pack` 이 결과 파일의 판정을 싣는다 (AC28)

**Files:**
- Modify: `scripts/conductor_ledger.py` (`c_audit` · `c_review_pack`) · `scripts/review_intents.py` (`_section` 이 판정 줄을 싣는 자리)
- Test: `tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: 상태 계산 블록의 `rulings_archived`(team 이면 `team_status.rulings` 가 결과 파일의 `Ruling:` 줄에서 채운다)와 보고의 `layout`.
- Produces: team 로드맵에서 `audit` 출력에 `판정(결과 파일) <n>개` 묶음 · `review-pack` 의 `intents.md` 에서 그 에픽 절 끝에 `#### 판정(결과 파일)` 과 줄들. 옛 형식 출력은 그대로다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_team_audit_reads_rulings_from_result_files`: team 준비물(`Ruling:` 줄이 든 결과 파일이 있는 과제 — `git grep -l 'Ruling:' plugins/spec-distill/tests` 의 team 준비물을 쓴다)에서 `audit` 출력에 `판정(결과 파일) 1개` 와 그 판정 글이 있다. `test_team_review_pack_intents_carry_rulings`: 같은 준비물에서 `review-pack` 의 `intents.md` 에 `#### 판정(결과 파일)` 과 그 글이 있다. 짝 `test_old_layout_audit_unchanged`: 옛 형식에서 `판정(<설계문서>)` 묶음이 전과 같고 `판정(결과 파일)` 은 없다.
- [ ] **Step 2: 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py -k team_audit -k team_review_pack -k old_layout_audit -v`. Expected: 앞 둘 FAIL.
- [ ] **Step 3: 구현한다** — `c_audit` 은 보고의 `layout` 이 team 이면 설계문서 `## 판정` 대신 블록의 `rulings_archived` 를 `판정(결과 파일)` 로 싣는다(`None` 이면 `판정(결과 파일) — 셀 수 없음`). `review_intents._section` 은 team 블록이면 같은 줄을 절 끝에 싣는다. 결과 파일을 직접 읽는 코드를 더하지 않는다.
- [ ] **Step 4: 통과를 본다** — 같은 명령 PASS, 그리고 `test_conductor_ledger.py` 전체 · `bash plugins/spec-distill/tests/test_conductor_e2e.sh`.
- [ ] **Step 5: 커밋** — `git commit -m "feat(spec-distill): team 형식의 감사와 통합 리뷰 묶음이 결과 파일의 판정을 싣는다" -- plugins/spec-distill/scripts/conductor_ledger.py plugins/spec-distill/scripts/review_intents.py plugins/spec-distill/tests/test_conductor_ledger.py`

### Task 8: 같은 판 번호를 올린 합침을 잡는 테스트 (AC27)

**Files:**
- Create: `shared/tests/test_version_bump_merge.sh` (100755)

**Interfaces:**
- Produces: `bash shared/tests/test_version_bump_merge.sh` — 이 레포 HEAD 를 보고, 자기 안의 준비물 레포로 양성 · 음성 짝을 본다. 판정식은 함수 `check_repo <레포> <기준 커밋>` 하나 — 위 `## 계획이 정한 것` 의 「판 번호 테스트의 판정식」 셋(사용자 2026-12-05 「좁힌다」).

- [ ] **Step 1: 준비물 짝을 먼저 쓴다** — `mktemp -d "${TMPDIR:-/tmp}/version-bump.XXXXXX"` 아래(빈 값 · 폴더 아님이면 멈춤 — `cd ""` 함정) 레포를 세운다: 기준 커밋(`plugins/p/.claude-plugin/plugin.json` `"version": "1.0.0"` · `plugins/p/a.md` · `plugins/p/tests/t.sh` · `plugins/p/README.md`). 기준 쪽 브랜치를 `trunk`, 갈라진 브랜치를 `feature` 로 둔다.
  - 가(판을 안 올린 변경): `feature` 에서 `a.md` 만 고침 → `check_repo` 가 내지 않는다(판 번호 파일을 고친 커밋이 없다 — 주석 · 오탈자 PR 이 붉지 않다).
  - 나(판을 올린 변경): `feature` 에서 `a.md` 를 고치고 `1.1.0` 으로 → 내지 않는다.
  - 다(빼는 파일): `feature` 에서 `1.1.0` 으로 올렸다 `1.0.0` 으로 되돌린 커밋 둘과 `tests/t.sh` · `README.md` 고침만 → 내지 않는다(판정식 (1) · (2) 는 맞고 (3) 에서 빠진다 — 아래 바 와 짝).
  - 라(조용한 합침 — 합친 사본): `trunk` 에서 `1.1.0` 으로 올린 커밋, `feature` 에서도 `1.1.0` 으로 올리고 `a.md` 를 고친 커밋을 두고, `trunk` 끝에 `feature` 를 합친 커밋을 HEAD 로 · 기준을 `trunk` 끝으로 → `check_repo` 가 `p` 를 「같은 판으로 합쳐졌다: p (판 1.1.0 · 바뀐 파일 plugins/p/a.md)」 로 낸다.
  - 라'(같은 식이 기능 브랜치에서): 라 의 `feature` 에 `trunk` 를 합친 커밋을 HEAD 로 · 기준을 `git merge-base HEAD trunk` 로 → 낸다. 합치기 전의 `feature` 끝(기준 = 갈라진 자리 · 판 1.0.0 → 1.1.0)에서는 내지 않는다.
  - 바(올렸다 되돌림): `feature` 에서 `1.1.0` 으로 올린 커밋 뒤 `1.0.0` 으로 되돌린 커밋과 `a.md` 고침 → 낸다(고친 커밋이 있고 판이 같다 — 판정식 그대로).
  - 마: `version` 키가 없는 `plugin.json` → 보지 않는다.
- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_version_bump_merge.sh`. Expected: `check_repo` 가 없어 FAIL.
- [ ] **Step 3: 구현한다** — 기본 브랜치는 `git symbolic-ref -q --short refs/remotes/origin/HEAD`(없으면 `ok "건너뜀 — 기본 브랜치를 모른다(origin/HEAD 없음)"` 를 내고 이 레포 몫만 건너뛴다 — 준비물 짝은 돈다), 기준은 `git merge-base HEAD <그 값>`. `check_repo` 는 HEAD 의 `plugins/*/.claude-plugin/plugin.json` 마다 (1) `git log --format=%H <기준>..HEAD -- <그 파일>` 이 비어 있지 않고 (2) 기준과 HEAD 의 판(`python3 -I -c 'import json,sys; …'` 로 읽음)이 같고 (3) `git diff --name-only <기준> HEAD -- plugins/<X>/ ':!plugins/<X>/tests/' ':!plugins/<X>/CHANGELOG.md' ':!plugins/<X>/README.md'` 가 비어 있지 않을 때만 낸다. 이 레포 HEAD 에서 낸 줄은 `no`, 없으면 `ok`. `# guards:` 머리는 `plugins/*/.claude-plugin/plugin.json`.
- [ ] **Step 4: 통과를 본다** — 같은 명령 PASS(Task 11 전에는 이 브랜치에 판 번호 파일을 고친 커밋이 없어 이 레포 몫도 붉지 않다). `chmod +x` → `git add` → `git ls-files -s shared/tests/test_version_bump_merge.sh` 가 100755. `bash shared/tests/test_guards_coverage_bidirectional.sh` 도 돈다.
- [ ] **Step 5: 커밋** — `git commit -m "test(shared): 같은 판 번호로 합쳐진 플러그인 변경을 잡는다" -- shared/tests/test_version_bump_merge.sh`

### Task 9: AC7 확인을 단단히 — 락 넷 변이 · 개수 하한 · 밖의 변수 (AC7)

**Files:**
- Modify: `shared/tests/test_conducting_lock_targets.sh`

**Interfaces:**
- Consumes: Task 2 의 파서 · Task 3 의 차례 줄과 락 대상.
- Produces: `--emit-scanned` 출력 꼴은 그대로다(`test_guards_coverage_bidirectional.sh` 가 읽는다).

- [ ] **Step 1: 실패하는 단언을 쓴다** — (가) 개수 하한: 차례가 이름 붙인 파일이 12개 이상(차례 · 걸음 일곱 · 끊고 잇기 · team · 머지 준비 틀 · 손 절차)이라는 `assert` — 지금 머지 준비 틀이 들었는지도 `skills/epic-conductor/references/merge-prep.md` 줄로 본다. (나) 변이를 락 넷 모두로: emit 락 셋은 각 목록에서 `conducting-step-4.md` 를 빼고, guards 락(`test_skill_reference_pointers.sh`)은 `# guards:` 에서 `plugins/*/skills/*/references/*.md` 글롭을 빼서 각각 「대상에 없다」 줄이 정확히 하나이고 그 줄이 그 락 이름을 가진다. (다) 사본 루트는 환경 변수가 아니라 인자 `--copy-root <폴더>` 로만 받는다 — `LOCK_TARGETS_ROOT=/nonexistent bash …` 로 불러도 이 레포를 본다는 단언. (라) `# guards:` 에 `plugins/spec-distill/scripts/conductor_toc.py` 와 `plugins/spec-distill/skills/*/references/*.md` 를 더한다.
- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_conducting_lock_targets.sh`. Expected: (나) 의 셋 · (다) 가 FAIL.
- [ ] **Step 3: 구현한다** — 변이 대조를 락마다 도는 함수 하나로(사본은 한 번 짓고 락마다 그 사본의 복사에서 변이). 사본 짓기는 지금의 `git ls-files` 복사를 쓴다(PR #387 이 같은 블록을 tar 로 바꾼다 — 뒤에 가는 쪽이 합친다).
- [ ] **Step 4: 통과를 본다** — 같은 명령 PASS · `bash shared/tests/test_guards_coverage_bidirectional.sh`.
- [ ] **Step 5: 커밋** — `git commit -m "test(shared): 차례 락 대상 확인이 락 넷을 모두 변이로 보고 개수 하한을 둔다" -- shared/tests/test_conducting_lock_targets.sh`

### Task 10: 지시서 — 걸음 5 · 6 · team · 보내는 글 틀 · 리더 역할 문서 (AC21 · AC23 · AC26 · AC29)

**Files:**
- Modify: `references/conducting-step-5.md` · `references/conducting-step-6.md` · `references/conducting-team.md` · `references/conductor-dispatch.md`(`## 세션 담당자` 첫 문단) · `templates/team/role-leader.md` · `../../docs/superpowers/roadmaps/leader/CLAUDE.md`
- Test: 바꾼 파일을 읽는 락(`git grep -l -e 'conducting-step-5\|conducting-step-6\|conducting-team\|conductor-dispatch\|role-leader\|leader/CLAUDE' -- 'plugins/*/tests/*' 'shared/tests/*' tools ':!*fixtures*'`) · `tests/test_team_files.py`

- [ ] **Step 1: 글을 무는 확인을 먼저 쓴다**(`docs/testing.md` 「글을 무는 확인」 — 지우면 리더가 하는 일이 달라지는 문장만, 가장 짧은 낱말로). 자리는 `tests/test_merge_prep.py` 의 `DocLocks` 클래스:
  - `test_step5_rejects_only_new_failures` — 걸음 5 와 틀에 「반려는 새 실패가 있을 때다」 가 있다(AC29).
  - `test_step5_sends_merge_prep_worker` — 걸음 5 에 `merge_prep.py fill` · `merge_prep.py check` · `pr_confirm.py` 가 있다(AC22 · AC24 · AC26).
  - `test_step5_later_epic_findings_read_by_leader` — 걸음 5 에 「리뷰어 원문에서」 가 있다(§4.1).
  - `test_step6_recheck_is_split` — 걸음 6 에 「다시 대조」 가 있고 「열린 에픽 브랜치마다 기본 브랜치를 merge 하고 스위트 대조를 다시 돈다」 가 없다(AC23). 양성 짝: 옛 문장을 넣은 글로 같은 검사가 잡는다.
  - `test_role_docs_have_merge_prep_line` — 두 역할 문서의 `## 할 일` 에 `- 머지 준비는 담당자에게 맡기고 결과 파일을 산출물과 대조한 뒤 보인다.` 가 있다(AC21). `test_team_files.py` 의 「할 일 끝에서 둘째 줄이 규칙 검사 줄」 단언은 그대로 통과해야 한다(새 줄은 「지난 시간」 줄 바로 다음 · 규칙 줄들 앞).
  돌려서 FAIL 을 본다.
- [ ] **Step 2: 걸음 5 를 고쳐 쓴다**(AC23 · AC26 · AC29). 기본값의 차례: PR 캐시 → 머지 앞 qg 리뷰와 되돌리기 → 관문(`gate`) → (에픽 PR) 머지 준비 담당자 보내기 · (리더가 스스로 연 PR) 지금처럼 리더가 스위트 대조와 통합 리뷰 → 결과 대조 → 승인 기록 다시 보이기 → 머지 큐 · 보호 규칙 → 완료 전 확인 → 머지 명령 줄. 담을 문장:
  - 보내는 때: 에픽 PR 마다 하나, 관문이 0 일 때(머지 앞 qg 의 막는 지적이 고쳐졌거나 사용자가 남기기로 한 뒤) — 구현 담당자의 되돌리기와 같은 브랜치에 함께 커밋하지 않는다.
  - 보내기: `python3 "<SD>"/scripts/merge_prep.py fill --roadmap <로드맵> --epic <에픽> --branch <브랜치> --pr <번호> --worktree <에픽 worktree> [--mode recheck] [--via agent]` 가 낸 경로만 넘긴다 — `hc` 가 있으면 에픽 worktree 에서 세션으로(`conductor-dispatch.md` `## 세션 담당자`), 없으면 같은 글로 하위 agent 로(`--via agent`) — 그때도 담당자가 통합 리뷰어를 직접 부른다(§4.4). 큰 작업으로 세어 권장 병렬 수에 든다. 모델은 보낼 때마다 이름으로 고른다. 기계 상태 `## 살아 있는 agent` · `## 작업` 에 적는 것은 지금 보내기와 같다. 보낸 직후는 끊기 좋은 자리다 — `<SD>/references/conducting-resume.md`.
  - 리더가 스스로 연 PR(로드맵 수정 · 리더 수리 · 기록만 담은 PR)에는 기본으로 보내지 않는다 — 코드를 크게 고치면 리더가 판단해 보내고 이유를 지휘 기록에 적는다. 그때 통합 리뷰어는 틀의 `## 통합 리뷰어` 절대로 부른다.
  - 결과 대조: 돌아오면 `python3 "<SD>"/scripts/merge_prep.py check --roadmap <로드맵> --epic <에픽> --branch <브랜치> --pr <번호>` — 1 이면 첫 어긋남 줄 하나를 담당자에게 돌려보낸다(담당자는 리더가 받은 뒤 닫는다). 0 이면 스크립트가 낸 줄은 원문 그대로, 담당자가 적은 것은 담당자가 적은 것이라고 밝혀 보인다. 「반려는 새 실패가 있을 때다 — 기준선에도 있는 실패는 반려 사유가 아니고 따로 보인다」. 「뒤 에픽이 고침」 지적은 보이기 전에 리더가 리뷰어 원문에서 읽고 받는 에픽을 정한다.
  - 결과를 받은 뒤 기본 브랜치가 움직이면(대조가 「다시 대조」 를 내면) 리더가 직접 다시 대조하지 않고 새 담당자를 `--mode recheck` 로 보낸다.
  - 승인 기록 다시 보이기: `python3 "<SD>"/scripts/pr_confirm.py …` 의 출력을 그대로 보인다(옛 형식 `--spec <설계문서> --pr <번호>` · team 형식 `--spec <INTENT.md> --job <과제> --plan <n>`). team 형식의 `confirm --confirmed` 기록과 리더가 쓰지 않은 고침이 있을 때 멈추는 문장은 지금 글 그대로 둔다.
  - 「스위트 대조」 · 「통합 리뷰」 · 「리뷰 뒤 반영」 의 손 일 글은 Task 3 이 틀로 옮겼다 — 걸음 5 는 Task 3 이 남긴 가리키는 줄만 둔다(같은 글을 두 곳에 두지 않는다).
  - 부를 skill · 기록 · 기계 상태 칸을 새 차례에 맞춘다(`## 자원` 의 합친 사본 · 리뷰 묶음은 담당자가 만들고 리더가 받은 뒤 `ledger cleanup` 으로 지운다).
- [ ] **Step 3: 걸음 6 의 재대조 문장을 가른다**(§4.6) — 「머지를 확인하면 열린 에픽 브랜치마다 기본 브랜치를 합치고 스위트 대조를 다시 돈다」 를: 결과를 받은 PR 은 새 머지 준비 담당자를 「다시 대조」(`--mode recheck`)로 보내고 · 머지 준비 중인 PR 은 그 담당자가 · 아직 구현 중인 브랜치는 그 구현 담당자가 한다 · 리더가 스위트 대조를 직접 돌리는 것은 리더가 스스로 연 PR 뿐이다. 「머지 앞 리뷰를 보낸 뒤 그 PR 의 되돌리기가 끝나지 않은 브랜치는 끝난 뒤로 미룬다」 는 그대로.
- [ ] **Step 4: team 지시서에 §4.1 team 문단을 더한다**(AC23) — 「검수 걸음(누가 leader)은 그대로다. 반려 여부와 검수 결과 파일은 리더가 쓰고, 그 걸음의 손 일(스위트 대조 · 통합 리뷰 묶음 · 통합 리뷰어 부르기)만 머지 준비 담당자가 한다(`merge_prep.py fill` 은 team 로드맵에서 그 몫만 싣는다). 지적을 고치는 일은 걸음표대로 다음 시도의 구현 걸음으로 돌아간다 — team 형식에서는 담당자가 고치지 않는다.」 「PR 전 확인」 불릿에 `pr_confirm.py` 출력을 보인다는 말을 더한다.
- [ ] **Step 5: 보내는 글 틀 · 역할 문서** — `conductor-dispatch.md` `## 세션 담당자` 첫 문단의 「계획 · 구현 담당자를」 을 「계획 · 구현 · 머지 준비 담당자를」 로, 「지휘 순환 걸음 3 의 보내기가 이 절을 따른다」 뒤에 「걸음 5 의 머지 준비 담당자도 같다 — 보낸 글 파일은 `merge_prep.py fill` 이 쓴다」 를 더한다. 역할 문서 두 벌에 Step 1 의 줄을 넣는다. CHANGELOG 의 이 판 항목에 「이미 깐 레포의 `role-leader.md` 는 손으로 더한다」 를 Task 11 이 적는다.
- [ ] **Step 6: 통과를 본다** — Step 1 의 테스트 · 고른 락 · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_team_files.py`. 붉은 락은 이름 · 까닭을 보고에 적고 `## 뒤집히는 테스트` 의 넷째 줄에 드는 것만 기대 글을 이 과제의 새 글로 바꾼다.
- [ ] **Step 7: 커밋** — `git commit -m "docs(spec-distill): 걸음 5 · 6 · team 지시서와 역할 문서가 머지 준비 담당자를 적는다" -- <위 Files 와 바꾼 테스트>`

### Task 11: 판 · CHANGELOG · README · 미룸 표 (AC34)

**Files:**
- Modify: `.claude-plugin/plugin.json` · `CHANGELOG.md` · `README.md` · `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`(`## 미룸` 표 줄만)

- [ ] **Step 1: 판을 올린다** — `git fetch origin && git show origin/HEAD:plugins/spec-distill/.claude-plugin/plugin.json` 의 판에서 minor 를 올린다(합치기 전 기본 브랜치 쪽 판을 `git diff` 로 직접 견준다 — 같은 판으로 올린 열린 PR 이 조용히 합쳐지지 않게). `python3 plugins/spec-distill/scripts/check_deps.py measure` 가 판 칸을 바꾸면 그대로 둔다.
- [ ] **Step 2: CHANGELOG · README** — CHANGELOG 새 판 항목: Added(머지 준비 담당자 틀 · `merge_prep.py fill` · `check` · `pr_confirm.py` · 판 번호 합침 테스트) · Changed(통합 리뷰어 dispatch 자리가 틀로 · 걸음 5 · 6 · team 지시서 · `audit` · `review-pack` 의 team 판정 · 차례 파서 경로 꼴 · 「이미 깐 레포의 `role-leader.md` 에는 「머지 준비는 담당자에게 맡기고 …」 줄을 손으로 더한다」). README: 스크립트 목록 · Principles Instantiated 에 「Law 2 — 머지 준비 담당자는 통합 리뷰어를 부르기만 하고 리뷰어는 쓰지 못한다」 · 「Anti-goal — 리더가 직접 보지 않은 결과를 본 것처럼 보이지 않는다(결과 대조)」 한 줄씩.
- [ ] **Step 3: 미룸 표** — 이 계획이 받은 미룸 530 · 531(빈칸) · 532 · 560 의 이유 칸 끝에 「· 2026-12-?? 계획 3 — 받았다(Task <n>)」 를, 531 의 엄한 자리는 「그대로 둔다 — 엄한 쪽으로 실패한다」 를 덧붙인다. 마지막 리뷰가 미룸 · 빠짐으로 낸 것은 행으로 더한다(항목 · 이유 · 받는 곳).
- [ ] **Step 4: 통과를 본다** — `bash shared/tests/test_version_bump_merge.sh`(판을 올린 커밋이 생겨 판정식 (1) 이 맞지만 판이 기본 브랜치와 달라 (2) 에서 갈린다 — GREEN) · CHANGELOG 연속성 락(`git grep -l CHANGELOG -- 'shared/tests/*' 'plugins/spec-distill/tests/*'` 로 고른 것).
- [ ] **Step 5: 커밋** — `git commit -m "chore(spec-distill): 머지 준비 담당자 판 올림과 기록" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`

## 마지막 전체 리뷰에 싣는 것

고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC 목록을 싣고, 리뷰가 AC 마다 한 줄씩 `AC22: 구현됨 — <근거>` 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 해 그 보고를 git 이 추적하지 않는 파일에 적는다. 이 계획 몫은 AC7(머지 준비 틀 몫) · AC21(셋째 줄) · AC22 ~ AC29 · AC34 이고, 나머지 AC 는 「이 계획 몫 아님」 으로 적는다. 그 리뷰는 설계문서 `## 있는 것 검토` 가 고른 것(스위트 대조 · 통합 리뷰 묶음 스크립트 · 세션 담당자 틀 · 세션 꼬리 · 물음 파일 · `human-check` · 그리고 이 계획이 더 쓴 `render --kind approval` · 상태 계산의 `rulings_archived`)을 실제로 썼는지 — 같은 것을 다시 만들지 않았는지 — 도 묻는다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 Task 11 Step 3 대로 `## 미룸` 표에 올리고, PR 을 만들기 전에 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl <설계문서> <보고 파일>` 을 돌려 경고를 사용자에게 보인다. 리뷰어에게는 Task 4 · 5 · 6 · 8 · 9 의 테스트 코드가 계획이 정한 것(plan-mandated)이라는 표시를 함께 싣는다.

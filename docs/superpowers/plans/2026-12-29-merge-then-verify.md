# 머지한 뒤 main 에서 확인하기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `cloud-build` 가 깔린 곳에서, 겹치지 않는 PR 은 전체 테스트를 다시 돌지 않고 머지하고 합쳐진 기본 브랜치를 클라우드에서 확인하게 한다.

**Architecture:** 새 규칙은 `merge-cloud.md` 한 곳에 둔다. `merge-order.md` 의 세 절은 머리에 가리키는 한 줄만 받는다. 스크립트는 만들지 않는다. 클라우드 준비 스크립트에 zsh 를 더해 맥에서 다시 도는 파일을 줄인다.

**Tech Stack:** Markdown 지시서, bash(`tools/cloud-env/setup.sh`), 있는 테스트(`test_merge_prep.py` · `test_parallel_recommend_docs.sh`).

**Spec:** `docs/superpowers/specs/2026-12-29-merge-then-verify-design.md`

## Global Constraints

- `cloud-build` 가 없거나 테스트 명령이 `SUITE_ONLY_FAILED_FILE` 을 모르는 곳에서는 읽는 규칙이 지금과 같다.
- 머지는 PR 마다 사용자가 승인한다.
- 새 스크립트 · 훅 · 설정 · 글자 확인 테스트를 더하지 않는다.
- `merge-order.md` 의 절 이름을 바꾸거나 지우지 않는다. 다른 지시서가 이름으로 가리킨다.
- `conducting-*.md` 와 `merge_prep.py` 는 고치지 않는다(#584 가 고치는 중).
- `merge-cloud.md` 의 bash 블록은 둘 그대로 둔다. `test_cloud_file_commands` 가 둘을 꺼내 돌린다. 새 블록은 `text` 로 쓴다.
- 레포 문서는 한국어. 브랜치에서는 판을 고치지 않고 `## [Unreleased]` 에만 적는다.

## Review Focus

새 테스트를 더하지 않으므로, Task 1 Step 4 에서 글이 아래마다 답을 하나만 주는지 읽어 확인한다.

- 클라우드가 도는 사이 기본 브랜치가 움직였다 — 맥의 대조는 새 커밋을 쓰고 클라우드는 옛 커밋을 썼다. 「들어온 변경」 은 클라우드가 쓴 커밋부터 세어야 한다.
- 두 PR 이 거의 같이 머지됐다 — 확인이 겹쳐 돌지 않고, 마지막 끝이 확인 없이 남지 않는다.
- 확인하던 세션이 닫혔다 — `확인 중` 줄이 남아 확인이 영영 멈추지 않는다.
- 미리 승인받은 뒤 PR 의 내용이 바뀌었다 — 머지하지 않고 다시 묻는다.
- `main: 새 실패` 줄이 있는데 고침과 상관없는 PR 이 준비됐다 — 기다린다.

---

### Task 1: 머지 규칙

**Files:**
- Modify: `plugins/spec-distill/references/merge-cloud.md`
- Modify: `plugins/spec-distill/references/merge-order.md`
- Modify: `docs/git-workflow/pr-process.md:53`
- Modify: `plugins/spec-distill/README.md:182`
- Modify: `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_merge_prep.py` · `plugins/spec-distill/tests/test_parallel_recommend_docs.sh`(있는 것)

- [ ] **Step 1: `merge-cloud.md` 에 규칙을 더한다**

파일 머리에, 이 파일이 `merge-order.md` 의 「앞지르기」 · 「건너뛰기 기준」 · 「머지 뒤 확인」 의 1 · 2 를 대신한다고 적는다. 「머지 뒤 확인」 의 3(줄 지우기 · 다음 세션에 알리기)과 「승인과 머지」 는 그대로 따른다. 지금의 걸음 1–7 은 「전체 테스트 맡기기」 절로 묶고, 아래 절 넷을 그 뒤에 둔다. 내용은 설계의 같은 이름 절을 따른다.

- `## 승인을 먼저 묻기`
- `## 머지해도 되는지` — 표 셋과 그 아래 네 줄. 「마지막 전체 테스트」 의 기본 브랜치 커밋은 걸음 1 에서 적은 클라우드의 것이라고 밝힌다.
- `## 머지한 뒤 확인` — `main:` 줄 둘은 `text` 블록. 쓰는 법은 `merge-order.md` 의 「읽고 쓰기」 를 가리킨다.
- `## 새 실패가 나오면`

걸음 셋을 고친다.

- 3 — 기본 브랜치가 움직였으면 다시 하지 않는다. 「머지해도 되는지」 의 표로 정한다.
- 6 — 브랜치 끝은 같아야 한다. 기본 브랜치가 다르면, 들어온 변경과 겹치는 파일이 없을 때만 그 대조를 쓴다.
- 7 — 클라우드가 쓴 두 커밋을 함께 적는다. 리더는 그 기본 브랜치 커밋으로 표를 본다.

클라우드에서 결과를 받지 못한 때도 적는다. 머지하기 전이면 `merge-order.md` 의 규칙대로 맥에서 전부 돌고, 머지한 뒤면 기본 브랜치의 전체 테스트를 맥에서 한 번 돈다.

- [ ] **Step 2: `merge-order.md` 를 잇는다**

- 「앞지르기」 · 「건너뛰기 기준」 · 「머지 뒤 확인」 의 첫 줄에 각각: skill 목록에 `cloud-build:cloud-build` 가 있고 `<SD>/references/merge-cloud.md` 를 따를 수 있으면 이 절 대신 그 파일의 해당 절을 따른다. 「머지 뒤 확인」 은 1 · 2 만이다.
- 「순서 목록」 에 한 항목: 표 위의 `main:` 줄은 `merge-cloud.md` 의 「머지한 뒤 확인」 이 쓴다. `새 실패` 줄이 있으면 클라우드를 쓰지 않는 세션도 고침 말고는 머지하지 않는다.

- [ ] **Step 3: 나머지 글**

- `pr-process.md` 3 — 다시 돌릴지는 `cloud-build` 가 있으면 `merge-cloud.md` 의 「머지해도 되는지」, 없으면 지금처럼 「건너뛰기 기준」.
- `README.md` 의 `merge-cloud.md` 줄 — 겹치지 않는 PR 을 먼저 머지하고 기본 브랜치에서 확인하는 절차도 담는다고 적는다.
- `CHANGELOG.md` 맨 위에 `## [Unreleased]` · `### Changed` 절을 하나 만들고 바뀐 것을 적는다.

- [ ] **Step 4: 읽어 본다**

설계의 절마다 답하는 문장이 있는지, 위 Review Focus 다섯에 답이 하나씩인지, 두 파일이 서로 어긋나지 않는지 본다. 어긋나면 고친다.

- [ ] **Step 5: 관련 테스트**

Run: `python3 -m pytest -q plugins/spec-distill/tests/test_merge_prep.py -k DocLocks` 와 `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh` 를 동시에.
Expected: 둘 다 종료 코드 0.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill docs/git-workflow/pr-process.md
git commit -m "feat(spec-distill): 겹치지 않는 PR 은 먼저 머지하고 main 에서 확인한다"
```

### Task 2: 클라우드 준비와 결과 받기

**Files:**
- Modify: `tools/cloud-env/setup.sh`
- Modify: `tools/cloud-env/README.md`(시킬 말의 4번)
- Modify: `plugins/cloud-build/skills/cloud-build/SKILL.md`(4 의 뽑는 줄)
- Modify: `plugins/cloud-build/CHANGELOG.md`

- [ ] **Step 1: zsh**

`has_zsh() { [ -x /bin/zsh ]; }` · `add_zsh() { apt-get install -y -q zsh; }` · `need "zsh" zsh`. 테스트가 `zsh` 와 `/bin/zsh` 를 모두 찾는다.

- [ ] **Step 2: 나눠 내기**

시킬 말의 4번을 바꾼다. 결과 줄을 `/home/suite/lines.txt` 에 쓰고, 줄 수를 낸 뒤, `sed -n '1,30p'` · `'31,60p'` … 을 끝까지 하나씩 따로 Bash 호출로 돌린다. 마지막에 `tail -n 1` 과 `LIST` 명령을 돌린다. 답에 옮겨 적지 말라고 한다. 「일부만 돌릴 때」 에도 그대로 맞는지 본다.

- [ ] **Step 3: 겹친 줄**

`SKILL.md` 4 의 「잘린 줄과 …」 뒤에 더한다: 같은 줄이 두 번 나와도 지우지 않는다. 같은 까닭으로 두 번 건너뛰는 테스트가 있다. 다만 같은 출력을 두 번 읽었으면 한 번만 쓴다.

- [ ] **Step 4: 확인하고 커밋**

Run: `bash -n tools/cloud-env/setup.sh && claude plugin validate . && bash shared/tests/test_changelog_integrity.sh`
Expected: 종료 코드 0.

```bash
git add tools/cloud-env plugins/cloud-build
git commit -m "feat(cloud-env): 클라우드에 zsh 를 깔고 결과 줄을 나눠 받는다"
```

### Task 3: 실제로 해 보기

- [ ] **Step 1: 리뷰** — `quality-gates:quality-pipeline` 을 한 번 돌리고 막는 지적을 고친다. 고친 뒤에는 다시 돌리지 않고, 남은 것과 함께 사용자에게 보인다.
- [ ] **Step 2: PR** — `merge_pr.py --sync` 뒤 올리고 PR 을 연다. 순서 목록에 더한다.
- [ ] **Step 3: 전체 테스트를 고친 시킬 말로 클라우드에 맡긴다.** 띄울 때 사용자에게 알리고, 도는 동안 머지를 묻는다.
  Expected: `못 갖춤: zsh` 가 없다. `zsh 가 없다` 는 `SKIPPED` 줄이 0 이다. 체크섬이 맞는다. 맥에서 다시 돌 파일이 17개 안팎이다. zsh 로 새로 도는 테스트가 실패하면 까닭을 보고 고친다.
- [ ] **Step 4: 새 규칙대로 머지한다.** 들어온 변경을 표로 보고, 걸린 갈래와 머지한 뒤 확인의 결과를 PR 에 적는다.
- [ ] **Step 5: 떠 있는 devbrew 세션에 바뀐 것을 알린다.**

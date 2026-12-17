# Lookout 수집기 Implementation Plan (E1 계획 1 / 3)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 폴더 목록을 받아 레포마다 로드맵 · 에픽 · 세션 · GitHub 현황을 JSON 한 덩어리로 내고, 문서 하나의 본문을 경로 울타리 안에서 내주는 읽기 전용 수집기를 spec-distill 에 더한다.

**Architecture:** 컨트롤 플레인에 캐시를 건드리지 않는 읽기 길(`atlas`)을 더해 끝난 로드맵까지의 지도를 받고, 수집기는 그 지도에 로드맵 문서 · 묶음 · git 기록 · 지휘 표지 · 세션 기록 · GitHub 질의 하나를 얹는다. 책임마다 모듈 하나(`lookout_github` · `lookout_sessions` · `lookout_epics` · `lookout_doc`)이고 `lookout_collect.py` 가 명령줄과 조립만 맡는다. 단계는 다시 계산하지 않는다.

**Tech Stack:** Python 3.9+(표준 라이브러리만) · git · `gh api graphql` · `claude agents --json` · unittest.

**Spec:** `docs/superpowers/specs/2026-12-10-lookout-status-board-design.md`

## 계획 나누기

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

설계문서 `## Handoff Context` 가 PR 수와 순서를 계획에 맡겼다. 셋으로 나눈다 — 계획 하나가 PR 하나다.

| 계획 | 내용 | 이 계획이 맡는 AC |
|---|---|---|
| 1 (이 문서) | 수집기와 테스트 | AC1 · AC2 · AC3 · AC5 전부, AC4 · AC20 · AC21 · AC23 · AC24 · AC25 · AC26 의 수집기 몫, AC19 의 세션 기록 칸 · 판 · CHANGELOG |
| 2 | mod 틀 · 넣고 여는 skill · 홈 · 세션 · 보드 · GitHub 칸 | AC6 – AC9 · AC15 – AC18 · AC22, 걸친 AC 의 화면 몫, AC19 의 herdr 앱 |
| 3 | 로드맵 · 에픽 화면(방향 · 간트 · 구조 그림 · 문서 보기) | AC10 – AC14, AC20 · AC24 · AC25 의 화면 몫 |

- 대조: `check_bundle_coverage.py --plan <설계문서> <이 계획> --acs "AC1~AC5 · AC19~AC21 · AC23~AC26"`.
- 걸친 AC 는 이 계획의 구현 보고에서 「구현됨 — 수집기 몫(화면 몫은 계획 2 · 3)」 으로 적는다.
- 설계문서 `## Files to Modify` 의 `README.md` 와 `dependencies.md` 의 herdr 앱 줄은 계획 2 가 고친다(사용자가 부르는 skill 이 그때 생긴다).
- 계획 2 가 받는 값: GitHub 조회를 건너뛰는 인자는 `--no-github` 이다. 화면은 GitHub 조회를 5분에 한 번 넣고 그 사이의 수집에는 `--no-github` 를 주어 앞서 받은 `github` 칸을 다시 쓴다.

## Global Constraints

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

- 수집기는 읽기만 한다 — git 과 파일을 바꾸지 않고, 원격을 받아 오지(fetch) 않는다. 바깥에 나가는 것은 `gh` 의 조회뿐이다(§3 · §11).
- 읽지 못한 부분이 있어도 종료 코드는 0 이고 사유를 `problems` 에 싣는다. 인자가 틀렸을 때만 0 이 아니다(2).
- 단계는 컨트롤 플레인이 낸 낱말 그대로 싣는다. 수집기가 단계를 다시 계산하지 않는다.
- 경로 · 기본 브랜치 · 브랜치 이름 · 모델 이름을 코드에 박지 않는다. 예외는 비용 값의 표(자료 파일) 하나다.
- 세션 기록에서 옮기는 글은 둘뿐이다: 길이를 자른 마지막 답의 첫 줄, 지금 열려 있는 질문 창의 선택지 이름과 설명. 질문 글 · 지난 질문 · 나머지 대화는 싣지 않는다.
- `gh` 는 `gh_repo.py` 를 거쳐서만 부른다. 파이썬은 `sys.executable` 로 부르고, 파일을 열 때 `encoding="utf-8"` 를 적는다.
- 판 올림: `plugins/spec-distill/.claude-plugin/plugin.json` 의 판을 그때 기본 브랜치의 판보다 minor 하나 위로 올리고 `CHANGELOG.md` 머리에 적는다(이 브랜치는 기본 브랜치보다 뒤처져 있다 — 구현을 시작하기 전에 기본 브랜치를 합친다).
- 테스트는 과제마다 그 과제의 테스트 파일만 돌린다. 전체 스위트는 과제에 넣지 않는다 — 머지 전에 지휘자가 한 번 돌린다. 하위 agent 에게 보내는 글에 아래 줄을 그대로 싣는다:
  「전체 스위트는 `python3 <spec-distill 설치본>/scripts/suite_lock.py run --lock <지휘자가 준 suite-lock 경로> --owner <이름> --wait 3600 -- bash -c 'bash tools/suite/run-all.sh'` 으로만 돌린다. 과제 안에서는 돌리지 않는다.」
- 구현 커밋마다 `Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md` 트레일러를 단다. 커밋 설명은 한국어, `type` · `scope` 는 영어다.
- 새 테스트는 작업 트리 · `~/.claude` · 고정 `/tmp` 경로를 건드리지 않는다. 세션 기록 픽스처는 테스트가 임시 폴더에 지어 쓴다(`tests/fixtures/session-record/` 에 `.jsonl` 을 더하지 않는다).
- 「계획이 정한 테스트」 로 표시한 테스트 코드는 이 계획이 적은 것이다. 리뷰어에게 그 표시를 함께 넘긴다 — 구현만큼 의심해서 본다.

## Review Focus

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

1. 로드맵 블록의 브랜치 이름에 따옴표 · 중괄호 · 줄바꿈이 들어 있다 → 질의 글에 섞이지 않고 변수로만 간다(Task 3).
2. 세션 기록이 수십 MB 이고 깨진 줄(쓰는 도중의 마지막 줄)이 섞여 있다 → 깨진 줄만 건너뛰고 나머지 칸은 채워진다(Task 4).
3. 같은 레포의 폴더가 링크 경로와 실제 경로로 섞여 온다(`/tmp/…` 와 `/private/tmp/…`) → 한 레포로 묶인다(Task 7).
4. 표에 없는 모델이나 빠른 모드 응답이 서브에이전트 기록에만 섞여 있다 → 그 세션의 비용 칸이 비고 사유가 실린다(Task 4).
5. 기본 브랜치를 알 수 없는 레포(`origin/HEAD` 없음) → 종료 코드 0, 로드맵이 비고 사유가 `problems` 에, PR 은 어느 에픽에도 귀속하지 않는다(Task 7).

## 출력 꼴 (`schema` 1)

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

`lookout_collect.py status` 의 stdout:

```json
{"schema": 1, "collected_at": "<UTC ISO 8601>", "skipped": ["<git 레포가 아닌 폴더>"],
 "repos": [{"name": "", "top": "", "common": "", "github_url": null, "folders": [""],
            "default_branch": null, "default_commit": null,
            "roadmaps": [], "sessions": [], "github": null, "github_state": "ok|skipped|failed"}],
 "problems": [{"repo": "<top · 받은 폴더 · null>", "part": "roadmap|epic|sessions|session|github", "ref": "", "reason": ""}]}
```

- `roadmaps[]` — `key`(로드맵 폴더 이름) · `title` · `path` · `layout`(상태 계산 보고서의 값 그대로 — team 형식이면 `team`, 보고서에 없으면 null) · `source_brief` · `conductor_session` · `issues`(`[{number,title,state,url}]`) · `epics`.
- `epics[]` — `id` · `title` · `stage` · `reason` · `deps` · `branches`(`[{branch, tip}]`) · `spec`(`{path, first_commit_at, approved_at}` 또는 null) · `plans`(`[{path, first_commit_at, tasks:[{n,title}]}]`) · `bundle` · `intent` · `does` · `does_not` · `receives` · `gives` · `prs`(`[{number, state, opened_at, merged_at, url, branch}]`, `state` 는 `open|merged|closed|unknown`) · `merged` · `total`.
- `sessions[]` — `pid` · `session_id` · `cwd` · `kind` · `model` · `effort` · `context_tokens` · `cost_usd` · `last_line` · `last_activity_at` · `question`(`{asked_at, questions:[{multi_select, options:[{label, description}]}]}` 또는 null). 읽지 못한 칸은 null 이다.
- `github` — `login` · `open_issues` · `prs` · `prs_more`. PR 마다 `number` · `title` · `url` · `author` · `draft` · `branch` · `base` · `cross_repo` · `additions` · `deletions` · `updated_at` · `ci` · `merge_state` · `mergeable` · `review_decision` · `review_requests`(사람의 로그인 이름) · `review_request_teams`(팀 이름) · `auto_merge` · `queue_position` · `threads_unresolved` · `threads_more` · `closes` · `labels`. GitHub 이 준 낱말(`CLEAN` · `APPROVED` …)은 그대로 싣는다.
- `problems[]` — `repo` 는 `top` — 모르면 받은 폴더, 특정 레포의 문제가 아니면 null.
- `merged` 는 귀속한 PR 가운데 머지된 수, `total` 은 그 에픽 블록의 브랜치 수다.

`lookout_collect.py doc` 의 stdout: `{"schema": 1, "ok": true, "text": "", "source": {"kind": "worktree", "path": ""}}` · `{"kind": "commit", "commit": ""}` · 거절이면 `{"schema": 1, "ok": false, "reason": ""}`.

---

### Task 1: 가벼운 다시 확인

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

설계문서가 근거로 든 자리가 지금 코드에서도 그런지 본다. 코드를 바꾸지 않는다. 하나라도 다르면 멈추고 무엇이 다른지 보고한다.

**Files:** 없음(결과는 git 이 추적하지 않는 보고 파일에 적는다).

- [ ] **Step 1: 기본 브랜치를 합쳤는지 확인**

Run: `git fetch origin` 뒤 `git rev-list --count HEAD..origin/HEAD`
Expected: `0`. 아니면 멈추고 지휘자에게 알린다.

- [ ] **Step 2: 컨트롤 플레인**

Run: `grep -n -e "def gather" -e "if unfinished(r)" -e "save_cache(path, kept, last)" -e "def overlay" -e "def run_status" plugins/spec-distill/scripts/control_plane.py`
Expected: 다섯 줄이 모두 나온다. `python3 plugins/spec-distill/scripts/control_plane.py show --json` 은 사용법 오류(2)다 — JSON 출력이 아직 없다.

- [ ] **Step 3: 세션 목록과 세션 기록의 칸**

- `claude agents --json` 의 항목에 `pid` · `sessionId` · `cwd` · `kind` 가 있다(값은 찍지 않고 칸 이름만 본다).
- 지금 세션의 기록 파일에서 칸 이름만 본다: `assistant` 항목의 `message.id` · `message.model` · `message.usage.{input_tokens, output_tokens, cache_creation_input_tokens, cache_read_input_tokens, cache_creation.{ephemeral_5m_input_tokens, ephemeral_1h_input_tokens}, speed}` · `isSidechain` · `timestamp`, `api-request` 항목의 `params.output_config.effort`, `tool_use` 블록(`name` 이 `AskUserQuestion`)의 `id` · `input.questions[].{multiSelect, options[].{label, description}}`, 그 결과인 `user` 항목 `tool_result` 블록의 `tool_use_id`, 서브에이전트 기록 자리 `<세션 기록 폴더>/<세션 번호>/subagents/*.jsonl`.

Expected: 모두 있다. 없는 칸이 있으면 멈추고 보고한다.

- [ ] **Step 4: `gh` 와 그 밖의 시그니처**

- `gh api --help` 에 `--hostname` · `-f, --raw-field` · `-F, --field` 가 있다.
- `grep -n -e "^def gh_out" -e "^def gh_slug" -e "^def gh_env" -e "^class GhStop" plugins/spec-distill/scripts/gh_repo.py` 가 네 줄을 낸다.
- `grep -n -e "^def holder" -e "^def machine_dir" -e "^def recorded_number" -e "^EPIC_PR" plugins/spec-distill/scripts/conductor_state.py` 가 네 줄을 낸다.
- `grep -n -e "^def locate" -e "^def config_dir" -e "^SESSION_PATTERN" plugins/spec-distill/scripts/session_record.py` 가 세 줄을 낸다.
- `grep -n -e "^def approval_in" -e "^def section_lines" -e "^RECORD_HEADING" -e "^def parse_roadmap" plugins/spec-distill/scripts/roadmap_model.py` 가 네 줄을 낸다.

- [ ] **Step 5: 결과를 보고 파일에 적는다** — 확인한 것마다 한 줄. 커밋하지 않는다.

---

### Task 2: 컨트롤 플레인의 읽기 길 — `atlas` 와 `show --json`

**AC:** AC2, AC3 의 컨트롤 플레인 몫.

**Files:**
- Modify: `plugins/spec-distill/scripts/control_plane.py`(`gather` 아래에 함수 하나 · `show` 하위 명령에 `--json`)
- Test: `plugins/spec-distill/tests/test_control_plane_atlas.py`(새로)

**Interfaces:**
- Consumes: `open_repo` · `default_ref` · `listing_full` · `candidates` · `run_status` · `failed_report` · `unreadable_report` · `machine_reader` · `overlay` · `fetch_stamp` · `Deadline` · `SHOW_BUDGET`(모두 같은 파일).
- Produces: `atlas(cwd: str, deadline: Deadline) -> dict` — `{"top": str|None, "default_branch": str|None, "default_commit": str|None, "no_default": str|None, "fetched_at": str|None, "select_error": str|None, "items": [[로드맵 경로, 보고서], …]}`. 보고서는 `run_status` 의 것에 `overlay(…, detail=False, …)` 를 얹은 값이다 — 블록의 `stage` · `reason` · `pr` 와 보고서의 `machine`(PR 캐시 줄 · 에픽 PR 줄) · `machine_error` 가 들어 있다. git 레포가 아니면 `top` 이 None 이고 `items` 가 빈 목록이다.
- Produces: 명령줄 `control_plane.py show --json` — 지금 폴더의 `atlas` 를 `json.dumps(…, ensure_ascii=False)` 로 낸다. 종료 코드 0. `--tasks` · 로드맵 · 에픽 인자와 함께 쓰면 사용법 오류 2.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`conductor_branch_fixture.StateRepo` 를 쓴다. `cp` 는 `control_plane`, `rm` · `ALPHA` · `BETA` · `SID` 는 픽스처의 것이다.

```python
class Atlas(StateRepo):
    def atlas(self):
        return cp.atlas(str(self.w), cp.Deadline(cp.SHOW_BUDGET))

    def gathered(self):
        return cp.gather(str(self.w), None, cp.Deadline(cp.SHOW_BUDGET), {}, detail=False)["items"]

    def stages(self, items):
        return {p: [(b["id"], b["stage"], b["reason"]) for b in r["blocks"]] for p, r in items}

    def test_finished_roadmap_is_listed(self):          # 사용자 결정 D2.8
        for name in ("feature/a1", "feature/a2"):
            self.epic_branch(name, {name.replace("/", "-") + ".txt": "x"})
            self.merge_epic(name)
        self.assertNotIn(rm(ALPHA), [p for p, _r in self.gathered()])     # 양성 대조: 옛 길은 거른다
        self.assertEqual(sorted(p for p, _r in self.atlas()["items"]), [rm(ALPHA), rm(BETA)])

    def test_stages_equal_the_show_path(self):          # AC2
        got, want = self.stages(self.atlas()["items"]), self.stages(self.gathered())
        self.assertTrue(want)
        for path in want:
            self.assertEqual(got[path], want[path])

    def test_cache_is_neither_created_nor_changed(self):
        repo = cp.open_repo(str(self.w), cp.Deadline(cp.SHOW_BUDGET))
        cache = Path(cp.cache_file(repo))
        self.atlas()
        self.assertFalse(cache.exists())
        self.gathered()                                  # 옛 길이 캐시를 만든다
        before = (cache.read_bytes(), cache.stat().st_mtime_ns)
        self.atlas()
        self.assertEqual((cache.read_bytes(), cache.stat().st_mtime_ns), before)

    def test_repo_is_untouched(self):                    # AC3
        before = (self.snap(), self.refs())
        self.atlas()
        self.assertEqual((self.snap(), self.refs()), before)
```

여기에 둘을 더한다.
- `test_open_pr_in_cache_becomes_pr_stage`: `self.claim(BETA)` 뒤 기계 상태에 `feature/b1` 의 「열림」 PR 줄을 `cs.save` 로 적고, `cp.run_status` 를 「구현 끝」 블록(브랜치 `feature/b1`) 하나를 내는 보고서로 바꿔 끼운 채(`test_control_plane.py` 의 `impl_done_block` · `report` 꼴) `atlas` 와 `gather` 를 부른다. 두 길 모두 그 블록의 `stage` 가 `"PR"` 이다.
- `test_show_json_cli`: `[sys.executable, control_plane.py, "show", "--json"]` 을 `self.w` 에서 돌리면 rc 0 이고 stdout 이 `items` 를 가진 JSON 이다. `show --json --tasks` 는 rc 2 다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_control_plane_atlas.py`
Expected: FAIL — `module 'control_plane' has no attribute 'atlas'`.

- [ ] **Step 3: `atlas(cwd: str, deadline: Deadline) -> dict` 와 `show --json` 을 구현한다**

`gather` 의 인자 없는 길과 같은 차례(`open_repo` → `default_ref` → `listing_full` → `candidates` → 경로마다 `run_status` 또는 `failed_report` · `unreadable_report`)를 밟되 셋이 다르다: `unfinished` 로 거르지 않는다 · `load_cache` · `save_cache` 를 부르지 않는다 · `overlay` 를 `detail=False` 로 부른다(원장 · 판정 · 스위트 잠금을 읽지 않는다). `gather` 와 20줄 넘게 같은 줄이 생기면 공통 부분을 함수로 뽑는다. 파일 머리말의 명령줄 설명에 `show --json` 한 줄을 더한다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_control_plane_atlas.py plugins/spec-distill/tests/test_control_plane.py` 와 `bash plugins/spec-distill/tests/test_repo_literals.sh`
Expected: 모두 PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/control_plane.py plugins/spec-distill/tests/test_control_plane_atlas.py
git commit -m "feat(spec-distill): 컨트롤 플레인 지도를 JSON 으로도 낸다 — 끝난 로드맵 포함 · 캐시를 건드리지 않음" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 3: GitHub 질의 하나 — `gh_graphql` 과 `lookout_github.py`

**AC:** AC21 · AC25 · AC26 의 수집기 몫, AC5 의 `gh` 실패.

**Files:**
- Modify: `plugins/spec-distill/scripts/gh_repo.py`(`gh_json` 아래에 함수 하나 · 머리말 한 줄)
- Create: `plugins/spec-distill/scripts/lookout_github.py`
- Test: `plugins/spec-distill/tests/test_lookout_github.py`

**Interfaces:**
- Produces: `gh_repo.gh_graphql(cwd: str, query: str, variables: dict, timeout: float = 20.0) -> dict` — `gh api graphql --hostname <host> -f query=<query> -f owner=<owner> -f name=<repo>` 에 변수마다 문자열은 `-f k=v`, 정수는 `-F k=v` 를 붙여 부르고 응답의 `data` 를 돌려준다. `-R` 을 붙이지 않는다. 실패(종료 코드 · 시간 초과 · JSON 아님 · `data` 없음)는 `GhStop`.
- Produces: `lookout_github.build_query(branches: list, numbers: list, issues: list) -> tuple` — `(질의 글, 변수 dict)`.
- Produces: `lookout_github.read(cwd: str, branches: list, numbers: list, issues: list, timeout: float = 20.0) -> dict` — `{"login", "open_issues", "prs", "prs_more", "by_branch": {브랜치: [에픽 PR]}, "by_number": {번호(int): 에픽 PR 또는 None}, "issues": {번호(int): {number, title, state, url}}}`. 에픽 PR 은 `{number, state("open"|"merged"|"closed"), opened_at, merged_at, url, branch, base, cross_repo}`. `prs` 의 PR 꼴은 위 「출력 꼴」 대로다. 실패는 `GhStop` 을 그대로 올린다.
- Produces: 상수 `PR_PAGE = 50` · `THREAD_PAGE = 50` · `ALIAS_MAX = 60`(브랜치 · 번호 · 이슈 별칭을 합친 수의 위 한도 — 넘는 것은 묻지 않고 `read` 결과의 `cut` 에 수를 싣는다).

질의 꼴: `viewer{login}` 과 `repository(owner:$owner, name:$name)` 아래에 `issues(states:OPEN){totalCount}`, `pullRequests(states:OPEN, first:50, orderBy:{field:UPDATED_AT, direction:DESC}){pageInfo{hasNextPage} nodes{…}}`, 브랜치마다 별칭 `b<i>: pullRequests(headRefName:$b<i>, first:10, states:[OPEN,MERGED,CLOSED]){nodes{…}}`, 번호마다 `n<i>: pullRequest(number:$n<i>){…}`, 이슈마다 `i<i>: issueOrPullRequest(number:$i<i>){__typename … on Issue{number title state url}}`. 열린 PR 의 칸은 조사 기록의 질의(`number isDraft reviewDecision mergeStateStatus mergeable updatedAt additions deletions autoMergeRequest{enabledAt} mergeQueueEntry{position state} reviewThreads(first:50){pageInfo{hasNextPage} nodes{isResolved}} commits(last:1){nodes{commit{statusCheckRollup{state}}}}`)에 `title url author{login} headRefName baseRefName isCrossRepository reviewRequests(first:10){nodes{requestedReviewer{... on User{login} ... on Team{name}}}} closingIssuesReferences(first:10){nodes{number}} labels(first:10){nodes{name}}` 를 더한 것이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

가짜 `gh` 는 시스템 경계다 — 임시 폴더의 `bin/` 에 실행 파일을 두고 `PATH` 앞에 끼운다(있는 `gh_repo` 테스트의 가짜 꼴을 따른다). 가짜는 받은 인자를 한 줄에 하나씩 파일에 적고 준비된 JSON 을 낸다. 레포는 `origin` 주소가 `https://github.com/o/r.git` 인 임시 git 레포다.

- `test_branch_goes_as_variable_not_text`(Review Focus 1): 브랜치 이름 `feat/"x"}){viewer` 를 주면 `build_query` 의 질의 글에 그 글자가 없고 변수 dict 의 값에 그대로 있다. `read` 가 부른 가짜 `gh` 의 인자에 `-f` 다음 `b0=feat/"x"}){viewer` 가 있고 `-R` 이 없으며 `--hostname` 다음이 `github.com` 이다.
- `test_number_goes_typed`: 번호 12 는 인자 `-F` 다음 `n0=12` 로 간다.
- `test_open_pr_fields`: 준비된 응답의 PR 하나가 「출력 꼴」 의 칸으로 옮겨진다 — `ci == "FAILURE"` · `merge_state == "DIRTY"` · `review_decision == "CHANGES_REQUESTED"` · `review_requests == ["kim"]` · `review_request_teams == ["core"]`(처음 글은 `review_requests == ["kim", "core"]` — 사용자 답 3 으로 가름(2026-12-17)) · `auto_merge is True` · `queue_position == 2` · `threads_unresolved == 3` · `closes == [41]` · `labels == ["bug"]` · `updated_at` 은 응답의 글자 그대로.
- `test_more_flags`(AC26): `pullRequests.pageInfo.hasNextPage` 가 참이면 `prs_more is True`, 한 PR 의 `reviewThreads.pageInfo.hasNextPage` 가 참이면 그 PR 의 `threads_more is True`. 둘 다 거짓인 응답에서는 둘 다 `False` 다(짝).
- `test_epic_pr_times`(AC25): `b0` 의 PR 이 `state: MERGED` · `createdAt` · `mergedAt` 을 가지면 `by_branch[브랜치][0]` 이 `state == "merged"` 와 두 시각을 글자 그대로 싣는다. `mergedAt` 이 null 이면 `merged_at is None`.
- `test_issue_alias_keeps_only_issues`: `i0` 의 `__typename` 이 `PullRequest` 면 `issues` 에 들지 않는다.
- `test_failure_is_ghstop`: 가짜 `gh` 가 1 로 끝나면 `read` 가 `GhStop` 을 올린다. 응답에 `data` 가 없고 `errors` 만 있어도 `GhStop` 이다.
- `test_null_repository`: `data.repository` 가 null 이면 `GhStop` 이다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_github.py`
Expected: FAIL — `No module named 'lookout_github'`.

- [ ] **Step 3: `gh_graphql` · `build_query` · `read` 를 구현한다**

`gh_graphql` 은 `gh_out` 과 같은 환경(`gh_env()`) · 같은 실패 문장(`stop_for`)을 쓴다. 호스트와 owner · repo 는 `gh_slug(cwd)` 에서 받는다.

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_github.py` 와 `bash plugins/spec-distill/tests/test_gh_single_door.sh`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/gh_repo.py plugins/spec-distill/scripts/lookout_github.py plugins/spec-distill/tests/test_lookout_github.py
git commit -m "feat(spec-distill): 레포마다 GraphQL 질의 하나로 열린 PR 과 에픽 PR 을 읽는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 4: 세션 — 목록 · 세션 기록 · 비용

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

**AC:** AC4 · AC23 의 수집기 몫.

**Files:**
- Create: `plugins/spec-distill/scripts/lookout_sessions.py`
- Create: `plugins/spec-distill/data/model-prices.json`
- Test: `plugins/spec-distill/tests/test_lookout_sessions.py`

**Interfaces:**
- Consumes: `session_record.locate(session, environ=None) -> Path` · `session_record.config_dir(environ=None)` · `session_record.SESSION_PATTERN`. `session_record.py` 는 고치지 않는다(다른 에픽의 경로 예약).
- Produces: `class SessionsStop(RuntimeError)` — 메시지가 사유 한 줄.
- Produces: `list_sessions(timeout: float = 10.0) -> list` — `claude agents --json` 을 불러 `[{"pid": int, "session_id": str, "cwd": str, "kind": str}]`. `claude` 가 없거나 실패하거나 출력이 JSON 배열이 아니면 `SessionsStop`. `pid` 가 정수가 아니거나 `sessionId` 가 `SESSION_PATTERN` 에 `fullmatch` 하지 않는 항목은 뺀다.
- Produces: `load_prices(path=None) -> dict` — 자료 파일의 `models`. 못 읽으면 빈 dict.
- Produces: `read_record(session_id: str, prices: dict, environ=None) -> tuple` — `(칸 dict, [(칸 이름, 사유)])`. 칸은 `model` · `effort` · `context_tokens` · `cost_usd` · `last_line` · `last_activity_at` · `question`.
- Produces: 상수 `LAST_LINE_MAX = 200`.

읽는 규칙(주 대화는 `isSidechain` 이 참이 아닌 항목):
- `model` — 가장 최근 주 대화 `assistant` 항목의 `message.model`.
- `effort` — 기록 파일에서 가장 최근 `api-request` 항목의 `params.output_config.effort`.
- `context_tokens` — 가장 최근 주 대화 `assistant` 항목의 `usage` 에서 `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`.
- `last_line` — 가장 최근 주 대화 `assistant` 항목의 `text` 블록 글에서 비지 않은 첫 줄. 제어 문자를 지우고 `LAST_LINE_MAX` 글자로 자른다(잘랐으면 끝에 `…`).
- `last_activity_at` — `timestamp` 가 있는 마지막 항목의 값.
- `question` — 결과(`tool_result` 블록의 `tool_use_id` 가 같은 것)가 아직 없는 마지막 `AskUserQuestion` 호출. 싣는 것은 그 항목의 `timestamp`(`asked_at`)와 질문마다 `multiSelect` · 선택지의 `label` · `description` 뿐이다. 질문 글(`question` · `header`)은 싣지 않는다.
- `cost_usd` — 주 기록과 `<기록 폴더>/<세션 번호>/subagents/*.jsonl` 의 `assistant` 항목을 `message.id` 로 한 번씩만 세어(같은 번호는 마지막 것), 응답마다 `input_tokens × input + output_tokens × output + cache_read_input_tokens × cache_read + 5분 캐시 쓰기 × cache_write_5m + 1시간 캐시 쓰기 × cache_write_1h` 를 더하고 백만으로 나눈다. `cache_creation` 의 두 칸이 없으면 `cache_creation_input_tokens` 전부를 5분 값으로 센다. 응답의 모델이 표에 없거나 `usage.speed` 가 있고 `"standard"` 가 아니면 `cost_usd` 는 None 이고 사유에 그 모델 이름(또는 「빠른 모드 응답」)을 적는다.
- 기록 파일이 없거나 열지 못하면 일곱 칸이 모두 None 이고 사유가 하나다. 한 줄이 JSON 이 아니면 그 줄만 건너뛴다.

자료 파일의 꼴: `{"source": "<가격 문서 주소>", "read_on": "<YYYY-MM-DD>", "unit": "USD per 1M tokens", "models": {"<모델 이름>": {"input": 0, "output": 0, "cache_write_5m": 0, "cache_write_1h": 0, "cache_read": 0}}}`. 값은 구현할 때 Anthropic 의 가격 문서에서 읽어 적는다 — 이 기기의 세션 기록에 보이는 모델 이름을 모두 싣고, 문서에서 찾지 못한 모델은 싣지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

테스트는 임시 폴더를 `CLAUDE_CONFIG_DIR` 로 주는 환경 dict 를 만들고(`test_session_record.py` 의 꼴) 그 아래 `projects/<아무 이름>/<세션 번호>.jsonl` 을 지어 쓴다. 값의 표는 테스트가 준다: `PRICES = {"m-a": {"input": 1.0, "output": 10.0, "cache_write_5m": 2.0, "cache_write_1h": 4.0, "cache_read": 0.5}}`. 가짜 `claude` 는 임시 `bin/` 의 실행 파일이다.

```python
def test_cost_counts_each_response_once(self):           # AC23
    use = {"input_tokens": 1_000_000, "output_tokens": 100_000, "cache_read_input_tokens": 2_000_000,
           "cache_creation_input_tokens": 300_000,
           "cache_creation": {"ephemeral_5m_input_tokens": 100_000, "ephemeral_1h_input_tokens": 200_000}}
    self.write(SID, [assistant("msg_1", "m-a", use, text="가"), assistant("msg_1", "m-a", use, text="가")])
    got, why = ls.read_record(SID, PRICES, self.env)
    self.assertEqual(why, [])
    self.assertAlmostEqual(got["cost_usd"], 1.0 + 1.0 + 1.0 + 0.2 + 0.8)   # 입력 · 출력 · 캐시 읽기 · 5분 쓰기 · 1시간 쓰기
```

그 밖의 테스트(이름과 단언):
- `test_subagent_responses_are_added`: `<SID>/subagents/a.jsonl` 에 `msg_2`(입력 1,000,000)를 두면 비용이 1.0 는다.
- `test_unknown_model_blanks_cost_only`(Review Focus 4): 서브에이전트 기록에만 `m-zz` 응답이 있으면 `cost_usd is None`, 사유가 `("cost_usd", …)` 하나이고 그 글에 `m-zz` 가 있으며, `model` · `context_tokens` 는 채워져 있다.
- `test_fast_response_blanks_cost`: `usage.speed == "fast"` 인 응답이 있으면 `cost_usd is None`. `speed == "standard"` 면 계산된다(짝).
- `test_latest_values`: 주 대화 응답 둘(`m-a` 뒤 `m-b`)과 `api-request` 둘(`low` 뒤 `high`)이면 `model == "m-b"` · `effort == "high"` · `context_tokens` 는 둘째 응답의 세 값의 합.
- `test_sidechain_is_not_the_main_answer`: `isSidechain: true` 인 더 늦은 응답은 `model` · `last_line` 을 바꾸지 않는다.
- `test_last_line_is_first_line_cut`: 글이 `"\n첫 줄\n둘째 줄"` 이면 `last_line == "첫 줄"`. 300 글자 한 줄이면 길이가 `LAST_LINE_MAX + 1` 이고 `…` 로 끝난다. 둘째 줄의 글자는 결과 dict 어디에도 없다.
- `test_open_question_only`: 답이 달린 호출 뒤에 답이 없는 호출이 있으면 `question["questions"][0]["options"] == [{"label": "가", "description": "나"}]` · `multi_select is False`. `json.dumps(got)` 에 질문 글(「무엇을 고를까요」)과 지난 질문의 선택지 이름이 없다. 모든 호출에 답이 달렸으면 `question is None`(짝).
- `test_broken_line_is_skipped`(Review Focus 2): 마지막 줄이 잘린 JSON 이어도 앞 항목의 칸이 채워지고 사유가 없다.
- `test_missing_record`: 기록 파일이 없으면 일곱 칸이 모두 None 이고 사유가 하나다.
- `test_list_sessions`: 가짜 `claude` 가 `[{"pid": 7, "sessionId": SID, "cwd": "/x", "kind": "interactive", "name": "n", "status": "busy", "startedAt": 1}]` 을 내면 `[{"pid": 7, "session_id": SID, "cwd": "/x", "kind": "interactive"}]`. `pid` 가 글자인 항목과 `sessionId` 가 `"a b"` 인 항목은 빠진다. 가짜가 1 로 끝나면 `SessionsStop`.
- `test_shipped_price_table_shape`: 실린 자료 파일을 `load_prices()` 로 읽으면 모델이 하나 이상이고 모델마다 다섯 값이 0 보다 큰 수다. 파일에 `source` · `read_on` 이 있다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_sessions.py`
Expected: FAIL — `No module named 'lookout_sessions'`.

- [ ] **Step 3: `lookout_sessions.py` 와 자료 파일을 만든다**

기록은 한 줄씩 읽고, 필요한 종류의 줄만 JSON 으로 푼다(큰 기록을 통째로 메모리에 올리지 않는다).

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_sessions.py plugins/spec-distill/tests/test_session_fixture.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_sessions.py plugins/spec-distill/data/model-prices.json plugins/spec-distill/tests/test_lookout_sessions.py
git commit -m "feat(spec-distill): 세션의 모델 · effort · 컨텍스트 · 비용 · 마지막 답 첫 줄 · 열린 질문을 읽는다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 5: 로드맵과 에픽에 얹는 것 — `lookout_epics.py`

**AC:** AC1 의 로드맵 · 에픽 칸, AC25.

**Files:**
- Create: `plugins/spec-distill/scripts/lookout_epics.py`
- Modify: `plugins/spec-distill/scripts/workflow_superpowers.py`(`task_total` 아래에 함수 하나)
- Test: `plugins/spec-distill/tests/test_lookout_epics.py`, `plugins/spec-distill/tests/test_workflow_superpowers.py`(케이스 추가)

**Interfaces:**
- Consumes: Task 2 의 보고서(`blocks[].{id, title, stage, reason, deps, branches, branch_states[{branch, tip}], tip, specs, plans, bundle}` · `machine`), Task 3 의 `read` 결과(없으면 None), `roadmap_model.parse_roadmap(text) -> (meta, blocks, records, risk_rows, errors)`(블록은 `{"id", "title", "fields": {"의도", "범위", …}, …}`) · `roadmap_model.section_lines` · `roadmap_model.approval_in` · `roadmap_model.RECORD_HEADING`, `conductor_state.holder(d)` · `machine_dir(root, rel)` · `recorded_number(epic_rows, epic, branch)` · `EPIC_PR`, `control_plane.run_bounded`.
- Produces: `workflow_superpowers.task_heads(plan_text: str) -> list` — 펜스 밖 task 절 머리마다 `(번호 int 또는 None, 제목 str)`. `### Task 3: 가 나` 는 `(3, "가 나")`.
- Produces: `lookout_epics.wanted(reports: list) -> tuple` — `(브랜치 목록, 적힌 PR 번호 목록(int), 이슈 번호 목록(int))`. GitHub 질의에 넘길 것을 보고서들과 로드맵 문서에서 모은다. 이슈 번호는 로드맵 문서 글의 `#<숫자>` 와 그 레포의 이슈 주소에서 읽는다.
- Produces: `lookout_epics.roadmap_entry(cwd: str, rel: str, report: dict, atlas: dict, state_root, gh, deadline) -> tuple` — `(「출력 꼴」 의 roadmaps[] 항목, [(part, ref, reason)])`.

규칙:
- 로드맵 문서 · 묶음은 `atlas["default_commit"]` 에서 읽는다(`git show <커밋>:<경로>`). 스펙 · 계획은 그 블록의 `tip`(없으면 기본 브랜치 커밋)에서 읽는다.
- `intent` · `does` · `does_not` 은 로드맵 블록의 `의도` · `범위` 에서, `receives` · `gives` 는 묶음에서 제목에 「인터페이스」 가 든 절의 `- 받는 것:` · `- 넘기는 것:` 줄에서 읽는다(값이 「없음」 이면 빈 목록, 아래에 들여 쓴 목록 줄이 있으면 줄마다 하나). 줄을 찾지 못하면 빈 목록이다.
- `spec.first_commit_at` · `plans[].first_commit_at` — `git log --diff-filter=A --format=%cI <커밋> -- <경로>` 의 마지막 줄. 없으면 None.
- `spec.approved_at` — `## 지휘 기록` 줄 가운데 `approval_in([줄])` 이 날짜를 내는 줄을 찾고(여럿이면 날짜가 가장 늦은 줄), `git log --reverse --format=%cI -S<그 줄> <커밋> -- <경로>` 의 첫 줄. 승인 줄이 없으면 None.
- `conductor_session` — `conductor_state.holder(conductor_state.machine_dir(state_root, rel))`.
- `prs` — 블록의 브랜치마다: `recorded_number(machine[EPIC_PR], 에픽, 브랜치)` 가 번호를 내면 그 PR 하나(GitHub 결과 `by_number`, 없으면 기계 상태의 PR 캐시 줄). 번호가 없으면 같은 레포에서(교차 레포 아님) 그 브랜치로 기본 브랜치에 연 PR 전부(GitHub 결과 `by_branch`, 없으면 PR 캐시 줄). 기본 브랜치를 모르면 귀속하지 않는다. GitHub 결과가 없을 때 `opened_at` · `merged_at` 은 None 이고 `state` 는 캐시의 상태 낱말을 `conductor_state` 의 상수로 견줘 `open|merged|closed|unknown` 으로 옮긴다.
- `recorded_number` 는 `#7` 꼴의 글자를 낸다 — 숫자로 바꿔 `by_number`(열쇠가 int)를 찾고, 출력의 `number` 도 int 다.
- `merged` — `prs` 가운데 `state == "merged"` 의 수. `total` — 블록의 브랜치 수.
- 보고서가 검사 불가(`exit` 3 · 4)면 읽힌 칸만 싣고 사유를 `("roadmap", rel, 이유)` 로 돌려준다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`StateRepo` 위에서 돈다. BETA 로드맵에 묶음 `B1.md`(절 `## 7. 인터페이스` 에 `- 받는 것: 없음` · `- 넘기는 것: 현황 자료`)를 올리고, 브랜치 `feature/b1` 에 스펙(지휘 기록에 `- spec 승인 · 2026-01-05 · 승인` 줄을 **둘째 커밋**으로 더한다)과 계획(`**Spec:**` 줄 · `### Task 1: 가` · `### Task 2: 나` · 펜스 안의 `### Task 9: 가짜`)을 커밋한다. 커밋 시각은 `GIT_COMMITTER_DATE` 로 정한다.

- `test_task_heads`(`test_workflow_superpowers.py`): 위 계획 글에서 `[(1, "가"), (2, "나")]`.
- `test_epic_fields`: `intent == "가"` · `does == ["x"]` · `does_not == ["y"]` · `receives == []` · `gives == ["현황 자료"]` · `plans[0]["tasks"] == [{"n": 1, "title": "가"}, {"n": 2, "title": "나"}]` · `stage` 와 `reason` 이 보고서 블록의 것과 같다.
- `test_times_come_from_git`: `spec.first_commit_at` 이 첫 커밋의 시각, `spec.approved_at` 이 둘째 커밋의 시각이다(두 값이 다르다). 승인 줄이 없는 스펙이면 `approved_at is None`.
- `test_conductor_session`: `self.claim(BETA)` 뒤 `conductor_session == SID`, 잡지 않은 ALPHA 는 None.
- `test_recorded_number_wins`(AC25): 에픽 PR 절에 `(B1, feature/b1, #7)` 이 적혀 있고 GitHub 결과의 `by_branch` 에 같은 브랜치의 `#3`(머지됨)이 있어도 `prs` 는 `#7` 하나다.
- `test_branch_rule_filters_fork_and_other_base`(AC25): 적힌 번호가 없을 때 `by_branch` 의 PR 셋(기본 브랜치로 연 것 · 교차 레포 · 다른 base) 가운데 첫째만 `prs` 에 들고 `merged` 는 그 하나의 상태로만 센다.
- `test_without_github_uses_cache_rows`: `gh` 가 None 이면 PR 캐시의 「머지됨」 줄에서 `state == "merged"` · `opened_at is None` · `merged_at is None`.
- `test_unknown_default_branch_attributes_nothing`: `atlas["default_branch"]` 가 None 이면 `prs == []` · `merged == 0`.
- `test_wanted`: 로드맵 문서에 `#337` 과 `https://github.com/o/r/issues/41` 이 있으면 이슈 번호가 `[41, 337]` 이고 브랜치 목록에 `feature/b1` 이 있다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_epics.py plugins/spec-distill/tests/test_workflow_superpowers.py`
Expected: FAIL — `No module named 'lookout_epics'` 와 `task_heads` 없음.

- [ ] **Step 3: `task_heads` · `wanted` · `roadmap_entry` 를 구현한다**

task 절 머리의 글자는 `workflow_superpowers.TASK_HEAD` 만 쓴다(다른 파일에 다시 적지 않는다).

- [ ] **Step 4: 통과를 확인한다**

Run: Step 2 의 명령.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_epics.py plugins/spec-distill/scripts/workflow_superpowers.py plugins/spec-distill/tests/test_lookout_epics.py plugins/spec-distill/tests/test_workflow_superpowers.py
git commit -m "feat(spec-distill): 에픽의 방향 재료 · 문서 시각 · 태스크 · 귀속한 PR 을 모은다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 6: 문서 본문과 경로 울타리 — `lookout_doc.py`

**AC:** AC20 · AC24 의 수집기 몫.

**Files:**
- Create: `plugins/spec-distill/scripts/lookout_doc.py`
- Test: `plugins/spec-distill/tests/test_lookout_doc.py`

**Interfaces:**
- Consumes: `control_plane.run_bounded` · `control_plane.Deadline`.
- Produces: `read_doc(folder: str, branch: str, rel: str, commit, deadline) -> dict` — `{"ok": True, "text": str, "source": {"kind": "worktree", "path": 절대경로}}` · `{"ok": True, "text": str, "source": {"kind": "commit", "commit": 커밋}}` · `{"ok": False, "reason": str}`.

규칙(차례대로):
1. `rel` 이 비었거나, 절대경로이거나, 조각 가운데 `..` 가 있거나, NUL · 줄바꿈이 들어 있으면 거절한다.
2. `git worktree list --porcelain` 에서 `branch refs/heads/<branch>` 인 worktree 를 찾는다. 있으면 그 맨 위 폴더 아래 `rel` 의 실제 경로(`os.path.realpath`)가 그 맨 위 폴더의 실제 경로 안일 때만 읽는다 — 밖으로 풀리면 거절한다. 일반 파일이 아니면 거절한다.
3. 그런 worktree 가 없으면 `commit` 으로 읽는다. `commit` 은 16진수 40자 또는 64자에 `fullmatch` 해야 하고 그 레포에 있는 커밋이어야 한다. `git ls-tree <commit> -- <rel>` 의 항목이 일반 파일(mode `100644` · `100755`)일 때만 `git cat-file blob` 으로 읽는다 — 링크(`120000`) · 폴더 · 없음은 거절한다. `commit` 이 없으면 「그 브랜치의 worktree 가 없고 읽을 커밋을 받지 못했다」 로 거절한다.
4. 본문이 UTF-8 이 아니면 거절한다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`StateRepo` 위에서 돈다. `feature/b1` 에 `docs/s.md`(본문 `가\n`)를 커밋해 두고, 그 브랜치를 체크아웃한 worktree `self.t / "wt"` 를 `git worktree add` 로 만든 뒤 그 작업 폴더의 `docs/s.md` 를 `나\n` 로 고친다(커밋하지 않는다).

- `test_worktree_copy_wins`(AC24): `read_doc(w, "feature/b1", "docs/s.md", tip, d)` 가 `text == "나\n"` · `source == {"kind": "worktree", "path": <wt 의 실제 경로>/docs/s.md}`.
- `test_commit_when_no_worktree`(AC24): worktree 를 만들지 않은 레포에서 같은 호출이 `text == "가\n"` · `source == {"kind": "commit", "commit": tip}`.
- `test_rejects_absolute_and_parent`(AC20): `rel` 이 `/etc/hosts` · `../x` · `docs/../../x` · `""` · `"a\nb"` 일 때마다 `ok is False` 이고 `text` 칸이 없다.
- `test_rejects_link_leaving_the_repo`(AC20): worktree 의 `docs/out.md` 가 레포 밖 파일을 가리키는 링크면 거절한다. 레포 **안** 파일을 가리키는 링크 `docs/in.md` 는 읽힌다(짝).
- `test_rejects_link_in_commit`(AC20): 커밋에 링크로 든 경로(mode 120000)는 worktree 가 없을 때 거절한다.
- `test_rejects_bad_commit`: `commit` 이 `"HEAD"` · `"--help"` · 없는 40자 16진수일 때 거절한다. `commit` 이 None 이고 worktree 도 없으면 거절한다.
- `test_missing_file`: 없는 경로는 두 길 모두 거절이고 `reason` 이 빈 글이 아니다.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_doc.py`
Expected: FAIL — `No module named 'lookout_doc'`.

- [ ] **Step 3: `read_doc` 을 구현한다**

- [ ] **Step 4: 통과를 확인한다**

Run: Step 2 의 명령.
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_doc.py plugins/spec-distill/tests/test_lookout_doc.py
git commit -m "feat(spec-distill): 문서 본문을 경로 울타리 안에서 내준다 — 작업 폴더 또는 커밋" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

- [ ] **Step 6: 울타리의 이빨을 변이로 확인한다(커밋한 뒤에)**

경로 울타리는 보안 갈래다(`docs/testing.md`). 아래 넷을 하나씩 `lookout_doc.py` 에 넣고 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_lookout_doc.py` 가 RED 인지 본 뒤 `git checkout HEAD -- plugins/spec-distill/scripts/lookout_doc.py` 로 되돌리고 `git diff HEAD --stat` 이 비었는지 확인한다.

| 변이 | 넣는 것 | RED 여야 하는 테스트 |
|---|---|---|
| 삭제 | `..` 조각 검사를 지운다 | `test_rejects_absolute_and_parent` |
| 추가 | 실제 경로 검사 앞에 「링크면 그대로 읽는다」 를 더한다 | `test_rejects_link_leaving_the_repo` |
| 반전 | 「안일 때만」 을 「밖일 때만」 으로 뒤집는다 | `test_worktree_copy_wins` |
| 형태 | 실제 경로 비교를 글자 앞부분 비교(`startswith`, 구분자 없이)로 바꾸고, 테스트에 맨 위 폴더와 이름 앞부분이 같은 옆 폴더를 가리키는 링크 케이스를 더한다 | 그 새 케이스 |

GREEN 으로 남는 변이가 있으면 테스트를 고치고 다시 커밋한다. 결과 넷을 보고 파일에 적는다.

---

### Task 7: 명령줄과 조립 — `lookout_collect.py`

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

**AC:** AC1 · AC3 · AC5, AC2 의 끝에서 끝, AC4 의 「그 레포 안인 세션」.

**Files:**
- Create: `plugins/spec-distill/scripts/lookout_collect.py`
- Test: `plugins/spec-distill/tests/test_lookout_collect.py`

**Interfaces:**
- Consumes: `control_plane.atlas`(Task 2) · `lookout_github.read`(Task 3) · `lookout_sessions.list_sessions` · `read_record` · `load_prices`(Task 4) · `lookout_epics.wanted` · `roadmap_entry`(Task 5) · `lookout_doc.read_doc`(Task 6) · `gh_repo.origin_slug` · `gh_repo.GhStop` · `state_path.state_root_for_common`.
- Produces: `SCHEMA = 1`.
- Produces: 명령줄 `lookout_collect.py status [--no-github] <폴더>…` — 「출력 꼴」 의 JSON 을 stdout 에 낸다. 폴더가 하나도 없으면 사용법 오류 2, 그 밖에는 0.
- Produces: 명령줄 `lookout_collect.py doc --folder <폴더> --branch <브랜치> --path <레포 상대경로> [--commit <커밋>]` — `read_doc` 결과에 `schema` 를 더해 낸다. 거절이어도 0, 인자가 빠지면 2.
- Produces: `collect(folders: list, github: bool = True) -> dict` — `status` 가 내는 dict.

규칙:
- 폴더마다 `git rev-parse --path-format=absolute --git-common-dir` 를 물어 그 실제 경로로 레포를 묶는다. git 레포가 아니거나 없는 폴더는 `skipped` 에 넣는다(`problems` 가 아니다).
- 레포마다: `top` 은 `git worktree list --porcelain` 의 첫 worktree, `name` 은 그 폴더 이름, `github_url` 은 `origin_slug` 에서 지은 `https://<host>/<owner>/<repo>`(못 읽으면 None), `folders` 는 받은 폴더 가운데 이 레포의 것(받은 글자 그대로).
- `atlas` 는 그 레포의 받은 첫 폴더에서 한 번 부른다. `select_error` · `no_default` 는 `problems` 에 `part: "roadmap"` 으로 싣는다.
- GitHub: `--no-github` 면 부르지 않고 `github: null` · `github_state: "skipped"`. 부른 뒤 `GhStop` 이면 `github: null` · `github_state: "failed"` 와 `problems` 한 줄. 성공이면 `github` 에 `login` · `open_issues` · `prs` · `prs_more` 를 싣고 로드맵마다 `issues` 를 채운다.
- 세션: `list_sessions` 는 실행 한 번에 한 번만 부른다. `cwd` 의 실제 경로가 그 레포의 worktree 가운데 하나의 안인 세션을 그 레포에 싣는다. `SessionsStop` 이면 모든 레포의 `sessions` 가 빈 목록이고 `problems` 에 `part: "sessions"` 한 줄(`repo` 는 null). 세션의 못 읽은 칸은 `part: "session"` · `ref: <세션 번호> <칸>` 으로 싣는다.
- 한 레포를 읽다가 예외가 나면 그 레포의 읽힌 칸은 두고 사유를 `problems` 에 싣는다 — 다른 레포의 자료는 그대로 낸다.

- [ ] **Step 1: 실패하는 테스트를 쓴다(계획이 정한 테스트)**

`StateRepo` 를 쓴다. 가짜 `claude` · 가짜 `gh` 는 임시 `bin/` 에 두고, 수집기를 하위 프로세스(`[sys.executable, lookout_collect.py, …]`)로 부를 때 `PATH` 앞에 끼우며 `CLAUDE_CONFIG_DIR` 를 임시 폴더로 준다. `out(*args)` 는 `(종료 코드, json.loads(stdout))` 을 돌려주는 도우미다.

- `test_groups_worktrees_and_skips_non_git`(AC1): `self.w`, 그 레포의 worktree 폴더, 둘째 레포(`git init` 한 빈 레포), git 이 아닌 폴더 넷을 주면 `schema == 1`, `repos` 가 둘, 첫 레포의 `folders` 가 앞의 두 폴더, `skipped` 가 넷째 폴더다.
- `test_same_repo_through_a_link`(Review Focus 3): `self.w` 를 가리키는 링크 폴더와 `self.w` 를 함께 주면 `repos` 가 하나다.
- `test_stages_equal_control_plane`(AC2): 첫 레포의 로드맵마다 `[(e["id"], e["stage"]) …]` 가 같은 레포에서 부른 `cp.gather(…, detail=False)` 의 블록과 같다. 로드맵 둘이 모두 실려 있다.
- `test_repo_untouched`(AC3): 앞뒤로 `self.snap()` · `self.refs()` 가 같고, `cp.cache_file(…)` 이 가리키는 파일이 생기지 않는다.
- `test_broken_roadmap_does_not_empty_the_rest`(AC5): ALPHA 의 `roadmap.md` 를 블록 형식이 깨진 글로 올린 뒤 rc 0, BETA 의 에픽이 실려 있고, `problems` 에 `part == "roadmap"` 이고 `ref` 가 ALPHA 경로인 줄이 있다.
- `test_gh_failure_keeps_the_rest`(AC5): 가짜 `gh` 가 1 로 끝나면 rc 0, `github is None` · `github_state == "failed"`, `problems` 에 `part == "github"` 한 줄, `roadmaps` 는 그대로다.
- `test_no_github_flag_does_not_call_gh`: `--no-github` 면 가짜 `gh` 의 인자 기록 파일이 비어 있고 `github_state == "skipped"` 이며 `problems` 에 `github` 줄이 없다. 인자 없이 부르면 기록 파일에 `graphql` 이 있다(짝).
- `test_sessions_are_filtered_by_repo`(AC4): 가짜 `claude` 가 `cwd` 가 `self.w` 아래인 세션과 다른 폴더의 세션을 내면 첫 레포의 `sessions` 에 앞의 것만 있고 `pid` 가 가짜가 낸 수다. 가짜 `claude` 가 1 로 끝나면 rc 0, `sessions == []`, `problems` 에 `part == "sessions"` 한 줄.
- `test_unknown_default_branch`(Review Focus 5): `origin/HEAD` 를 지운 레포(`git remote set-head origin --delete`)에서 rc 0 이고 `problems` 에 `part == "roadmap"` 줄이 있으며 모든 에픽의 `prs == []` 다.
- `test_usage`: 폴더 없이 `status` 만 주면 rc 2. `doc` 에 `--path` 가 없으면 rc 2.
- `test_doc_cli`: `doc --folder <w> --branch trunk --path docs/superpowers/roadmaps/2026-01-01-alpha/roadmap.md` 가 rc 0 · `ok is True` · `schema == 1`. `--path ../x` 는 rc 0 · `ok is False`.

- [ ] **Step 2: 실패를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_collect.py`
Expected: FAIL — 수집기 파일이 없어 하위 프로세스가 2 로 끝난다.

- [ ] **Step 3: `lookout_collect.py` 를 구현한다**

파일 머리말에 명령 둘 · 종료 코드 · 「읽기만 한다」 를 적는다. stdout 은 UTF-8 로 맞춘다(`sys.stdout.reconfigure(encoding="utf-8")`).

- [ ] **Step 4: 통과를 확인한다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_lookout_collect.py`
Expected: PASS.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/scripts/lookout_collect.py plugins/spec-distill/tests/test_lookout_collect.py
git commit -m "feat(spec-distill): Lookout 수집기 — 폴더 목록에서 레포마다의 현황을 JSON 으로" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

### Task 8: 의존 문서 · 판 · 이 레포에서 돌려 보기

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

**AC:** AC19 의 이 계획 몫, AC1 – AC5 의 실제 레포 확인(Verification Plan 1).

**Files:**
- Modify: `plugins/spec-distill/dependencies.md`(「세션 기록」 절)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(판)
- Modify: `plugins/spec-distill/CHANGELOG.md`(머리에 새 판)

- [ ] **Step 1: `dependencies.md` 의 「세션 기록」 절을 고친다**

- 첫 문단의 「읽기만 하고 대화 내용은 옮기지 않는다」 를 「읽기만 하고, 마지막 답의 첫 줄과 열려 있는 질문 창의 선택지 말고는 대화 내용을 옮기지 않는다」 로 바꾼다.
- 목록에 두 줄을 더한다: Lookout 수집기가 기대는 칸(Task 4 의 「읽는 규칙」 에 나온 칸 이름 · 서브에이전트 기록 자리 · 확인한 Claude Code 판 — Task 1 에서 본 판)과, Claude Code 의 세션 목록 명령 `claude agents --json` 에서 읽는 칸(`pid` · `sessionId` · `cwd` · `kind`).
- 표에는 줄을 더하지 않는다(herdr 앱 줄은 계획 2 가 더한다).

- [ ] **Step 2: 판을 올리고 CHANGELOG 에 적는다**

판은 지금 기본 브랜치의 `plugin.json` 판보다 minor 하나 위다. CHANGELOG 머리에 `## [<새 판>] — <PR 날짜>` 절을 더하고 수집기 명령 둘 · `control_plane.py show --json` · 세션 기록의 새로 기대는 칸을 적는다.

- [ ] **Step 3: 걸리는 락 테스트만 돌린다**

Run:
```bash
bash plugins/spec-distill/tests/test_repo_literals.sh
bash plugins/spec-distill/tests/test_gh_single_door.sh
bash plugins/spec-distill/tests/test_stale_terms.sh
bash shared/tests/test_python_floor.sh
bash shared/tests/test_no_new_duplication.sh
bash shared/tests/test_changelog_integrity.sh
bash shared/tests/test_check_deps.sh
python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py
```
Expected: 모두 PASS. 이 계획이 건드리지 않은 자리의 실패는 고치지 않고 보고 파일에 적는다.

- [ ] **Step 4: 이 레포에서 돌려 견준다(Verification Plan 1)**

Run: `python3 plugins/spec-distill/scripts/lookout_collect.py status "$PWD" > <보고 폴더>/collect.json` 과 `python3 plugins/spec-distill/scripts/control_plane.py show`
Expected:
- 종료 코드 0, `schema` 가 1.
- `show` 가 보인 로드맵마다 에픽의 단계 낱말이 `collect.json` 의 `stage` 와 같다.
- 앞뒤로 `git status --porcelain` 이 같다.
- 걸린 시간을 `time` 으로 재어 보고 파일에 적는다. 30초(herdr 명령 실행의 기본 제한)를 넘으면 멈추고 보고한다.
- `collect.json` 에 세션 기록의 글이 마지막 답의 첫 줄과 열린 질문의 선택지 말고는 없는지 눈으로 본다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/dependencies.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(spec-distill): 세션 기록의 새로 기대는 칸을 적고 판을 올린다" -m "Spec: docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
```

---

## 마지막 전체 리뷰에 싣는 것

> B27 로 걷어 냄(2026-12-17): 이 절에서 세션 비용(`cost_usd` · 값의 표 · 서브에이전트 기록 · AC23)을 다루는 자리는 걷었다. 원래 글은 그대로 둔다.

고른 실행 방식의 마지막 전체 리뷰에 아래를 그대로 싣는다.

- 설계문서 `## Acceptance Criteria` 가운데 이 계획 몫(AC1 – AC5 · AC19 – AC21 · AC23 – AC26)의 원문. 리뷰는 AC 마다 한 줄 `AC1: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐)로 보고하고, 그 보고를 git 이 추적하지 않는 파일(지휘자가 준 보고 폴더의 `ac-report-plan1.md`)에 적는다. 걸친 AC 는 「구현됨 — 수집기 몫(화면 몫은 계획 2 · 3)」 으로 적는다.
- 설계문서 `## 있는 것 검토` 가 「쓴다」 로 고른 것을 실제로 썼는가 — 상태 계산과 컨트롤 플레인(단계를 다시 계산하지 않았는가) · 지휘 표지 · `session_record.py` 의 기록 찾기 · `gh_repo.py` · `claude agents --json`. 같은 것을 다시 만든 자리가 있으면 적는다.
- 과제 사이 이음매: Task 2 의 `atlas` 가 낸 보고서 칸을 Task 5 · 7 이 같은 이름으로 읽는가 · Task 3 의 `by_number` 열쇠(int)와 Task 5 가 찾는 열쇠가 같은가 · 종료 코드를 읽는 쪽이 있는가 · `--no-github` 일 때 Task 5 가 PR 캐시로 내려가는가.
- 「계획이 정한 테스트」 표시가 붙은 테스트가 구현을 따라 쓴 것이 아니라 설계문서의 값을 단언하는가.
- 미룸 · 빠짐과 리뷰 후속은 설계문서 `## 미룸` 표에 올리고, PR 전에 `check_bundle_coverage.py --impl <설계문서> <보고 파일> --acs "AC1~AC5 · AC19~AC21 · AC23~AC26"` 의 경고를 사용자에게 보인다.

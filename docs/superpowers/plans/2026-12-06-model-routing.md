# 모델 고르기 한 곳 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** devbrew 가 모델 · 추론 강도를 싣는 모든 자리가 사람이 고치는 설정 한 곳(사용자 설정 폴더 `devbrew.md` + 레포 `.devbrew.md`)의 등급 표를 읽게 한다.

**Architecture:** 해결자 `repo_defaults.py` 와 그 의존 다섯을 `shared/settings/` 정본으로 옮겨 spec-distill · quality-gates 가 심볼릭 링크로 싣는다(사용자 2026-12-06 「해결자 묶음을 shared 로 (권장)」). 해결자에 사용자 층 · 등급 키 · `codex_profile` 을 더하고, 새 모듈 `model_tier.py` 가 등급 이름 → 모델 · 추론 강도 · 출처를 낸다. dispatch 자리 스물한 곳 · qg 외부 리뷰어 · 담당자 세션 줄 · codex 러너가 그 출력을 원래 받는 칸(`model` · `effort` · `--model` · `--effort` · `-p`)에 싣는다.

**Tech Stack:** Python 3.9 표준 라이브러리 · bash 3.2 호환 셸 · unittest · 셸 락 테스트.

**Spec:** `docs/superpowers/specs/2026-12-06-model-routing-design.md`

## Global Constraints

- 모델 값은 계열 이름 넷(`haiku` · `sonnet` · `opus` · `fable`)만 — 버전을 적지 않는다.
- 추론 강도 값은 `low` · `medium` · `high` · `xhigh` · `max` 가운데 하나.
- 등급 키 이름에 `fast` 를 쓰지 않는다. 키는 `model_top` · `effort_top` · `model_strong` · `effort_strong` · `model_standard` · `effort_standard` · `model_light` · `effort_light` · `codex_profile` 아홉.
- 내장 기본값: top fable · strong opus · standard sonnet · light haiku · effort 모두 high · `codex_profile` 없음.
- 사용자 층 파일: `$CLAUDE_CONFIG_DIR/devbrew.md`(변수가 비었거나 없으면 `~/.claude/devbrew.md`). 작업 트리 파일을 바로 읽는다.
- 층 순서: 로드맵 > 레포 `.devbrew.md`(기본 브랜치 판) > 사용자 층 > 내장 기본값. 등급 키 · `codex_profile` 은 로드맵 층이 받지 않는다. 사용자 층은 그 아홉만 받는다.
- `codex_profile` 은 `[A-Za-z0-9_-]{1,64}` 전체 일치(`fullmatch`)만.
- 설정을 읽지 못하면(rc 3) 칸을 싣지 않고 지금처럼 띄우며 사유 줄을 보인다. 다른 층을 누르는 수단(`CLAUDE_CODE_EFFORT_LEVEL` · `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` · `modelSettings`)은 쓰지 않는다.
- agent frontmatter 에 `model` 키를 두지 않는다. codex 실행 인자에 모델 · 추론 강도를 박지 않는다.
- 문서 · 지침에는 등급 이름(최상 · 센 · 표준 · 가벼운)만 쓰고 모델 이름은 해결자 기본값과 설정에만 둔다.
- `review_model` 을 지우고 옛 이름을 읽는 이행 기간을 두지 않는다.
- 새 Python 파일은 `encoding="utf-8"` 를 명시하고 `python3` 리터럴로 부른다. 새 셸 테스트는 `chmod +x`(100755)로 커밋한다. 테스트 · 스위트 명령에 `LC_ALL=en_US.UTF-8` 를 붙이지 않는다.
- 판: spec-distill 12.4.0 → 12.5.0 · quality-gates 19.0.1 → 19.1.0, CHANGELOG 둘에 항목.

## Review Focus

1. 사용자 층 파일에 오타(받지 않는 키 · 틀린 값 · 깨진 머리말)가 있어도 `get specs_dir` · `get branch_prefix` 는 값을 내고 경고 줄만 보인다. 등급 키를 물을 때만 rc 3(D3.4). — Task 3 `UserLayerErrorScope`.
2. `CLAUDE_CONFIG_DIR` 이 빈 문자열이거나 없는 폴더를 가리키면 파일 없음으로 읽어 내장 기본값을 낸다(오류 아님). — Task 3 `UserLayerPath`.
3. 레포 `.devbrew.md` 에 `model_strong: Opus` · `opus-5.5` · `effort_top: HIGH` 를 적으면 조용히 기본값으로 가지 않고 rc 3 사유 줄. — Task 3 `TierValueCheck`.
4. `codex_profile` 이 없을 때 bash 3.2 `set -u` 에서 빈 배열 펼치기로 러너가 죽지 않는다(`${arr[@]+"${arr[@]}"}`). — Task 5 테스트를 `/bin/bash` 로 돈다.
5. 개발자 홈에 진짜 `devbrew.md` 가 있어도 기존 해결자 테스트 결과가 바뀌지 않는다 — 해결자 테스트는 `CLAUDE_CONFIG_DIR` 을 빈 임시 폴더로 고정한다. — Task 3 Step 1.

## 설계의 「Deferred to plan」 처리

| 항목 | 이 계획의 처리 |
|---|---|
| 610572c4 넘김 글이 모델 · 추론 강도 두 칸을 실으라고 하지 않음 | Task 9 — 넘김 줄 둘과 담당자 틀에 「하위 agent 를 띄울 때마다 등급 모듈을 읽어 `model` · `effort` 칸에 싣는다」 문장 |
| 34430b74 qg 가 해결자에 닿는 길 | Task 2 — `shared/settings/` 로 옮기고 두 플러그인이 링크(사용자 결정) |
| b2f304ff 종료 코드 1 · `codex_profile` 출력 꼴 | Task 4 — `tier` 는 0/3, `codex-profile` 만 0/1/3 |
| a231cc98 codex 러너 실제 파일 셋 | Task 5 의 Files |
| 3d3c6e90 요약 줄과 §4 의 어긋남 | Task 10 — 설계문서 맨 위 줄 · §4 를 D3.4 에 맞춤 |
| b2c5c807 사용자 파일로 판정 바닥이 뚫림 | 받아들이고 적는다(내 판단 — 새 장치 없음). qg 리뷰어 모델 줄은 늘 찍힌다(Task 6b). README 와 `docs/plugin-authoring.md` 에 한 줄(Task 7 · 10) |
| b354e737 레포 층 오타 키가 층을 통째로 버림 | Task 4 — 레포 · 로드맵 층 오류가 하나라도 있으면 rc 3(D3.4 의 「레포 · 로드맵 층의 오류는 지금처럼 어느 키를 묻든 멈춘다」). §4 의 「무관한 키 오류는 막지 않는다」 는 사용자 층에만 남는다 |
| 0b618227 그 규칙의 통과 조건 | Task 4 `ErrorPolicy` 테스트 |
| 00f4602b 제약 절 어긋남 | 리뷰 3라운드에서 이미 고침 |

---

### Task 1: 격리 설치 실측 (AC13 — 관문)

이 과제가 다른 모든 과제보다 먼저다. 결과가 문서와 다르면 Task 2 로 가지 않고 사용자에게 돌아온다.

**Files:**
- Create: `.superpowers/sdd/model-routing/ac13-measure.md`(git 이 추적하지 않는다)

- [ ] **Step 1: 빈 설정 폴더를 만들고 격리를 증명한다**

```bash
M="$(mktemp -d)"; [ -n "$M" ] && [ -d "$M" ] || exit 1
CLAUDE_CONFIG_DIR="$M" claude plugin list
```
Expected: 설치된 플러그인 0개. 사용자 플러그인이 보이면 멈춘다(격리 실패).

- [ ] **Step 2: 사용자에게 `! CLAUDE_CONFIG_DIR=<M> claude auth login` 을 치게 한다** — 로그인은 사람만 한다.

- [ ] **Step 3: 실제 값이 보이는 자리를 먼저 찾는다**

`CLAUDE_CONFIG_DIR="$M" claude -p --model opus --effort high --output-format stream-json --verbose "say ok"` 의 첫 init 이벤트와 그 세션의 transcript JSONL 에서 실제 모델 · 추론 강도 필드를 찾는다. 추론 강도 필드가 어디에도 없으면 멈추고 사용자에게 「실제 강도를 볼 자리가 없다」고 알린다(설정값을 실제 값으로 적지 않는다).

- [ ] **Step 4: (1) 세션 `--effort` 가 모델별 settings 보다 앞서는지**

`$M/settings.json` 에 opus 의 모델별 추론 강도를 `low` 로 적고(공식 문서의 키 이름을 그대로), `--effort high` 로 띄운 세션의 실제 강도를 Step 3 의 자리에서 읽는다. Expected: high.

- [ ] **Step 5: (2) Agent 호출의 `effort` 인자가 다른 모델로 뜬 하위 agent 에 닿는지**

`--model sonnet --effort low` 세션에서 `Agent({subagent_type:"general-purpose", model:"opus", effort:"high", prompt:"say ok"})` 를 부르게 하고, 하위 agent transcript 의 실제 모델 · 강도를 읽는다. Expected: opus · high.

- [ ] **Step 6: 결과를 `ac13-measure.md` 에 적는다** — 명령 · 판 · 읽은 필드 원문 · 판정. 둘 다 Expected 면 Task 2 로. 아니면 멈추고 사용자에게 설계 §5 · §11 의 싣는 칸을 다시 정하자고 묻는다. 끝나면 `rm -rf -- "$M"`(앞에서 `$M` 이 비지 않았음을 확인했다).

---

### Task 2: 해결자 묶음을 `shared/settings/` 로 옮긴다 (동작 변화 없음)

**Files:**
- Move: `plugins/spec-distill/scripts/{repo_defaults,legacy_names,roadmap_model,team_layout,section6,brief_body}.py` → `shared/settings/`
- Create(링크): 같은 이름 여섯 개를 `plugins/spec-distill/scripts/` 와 `plugins/quality-gates/scripts/` 에 `../../../shared/settings/<이름>.py` 상대 링크로
- Modify: `shared/README.md` 디렉토리 표에 `settings/` 행

**Interfaces:**
- Produces: 두 플러그인의 `scripts/` 에서 `import repo_defaults` 가 같은 정본을 싣는다.

- [ ] **Step 1: 옮기기 전 기준선** — `python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py` 와 `bash shared/tests/test_copy_of_contract.sh` 를 돌려 결과를 적어 둔다.
- [ ] **Step 2: `git mv` 로 여섯 파일을 옮기고 링크 열둘을 만든다** — 실행 비트는 원본 그대로. `git ls-files -s` 로 링크가 mode 120000 인지 본다.
- [ ] **Step 3: 검사 셋을 돈다** — Step 1 의 둘 + `bash shared/tests/test_no_new_duplication.sh` + `bash plugins/spec-distill/tests/test_repo_defaults_git.sh`. Expected: Step 1 과 같은 결과, copy-of 계약의 import 형제 사본 검사 통과.
- [ ] **Step 4: 이 파일들을 경로로 훑는 락을 찾는다** — `git grep -n "scripts/\(repo_defaults\|legacy_names\|roadmap_model\|team_layout\|section6\|brief_body\)"` 와 `git grep -ln "section6" -- 'plugins/*/tests/*'`. Grep · Glob 은 링크를 건너뛰므로, 파일 목록을 Glob 으로 모으는 락은 `git ls-files` 로 바꿔야 한다. 걸린 락을 고쳐 Step 3 을 다시 돈다.
- [ ] **Step 5: 링크로 돌 때 깨지는 늦은 import 를 고친다** — 링크로 실행하면 `sys.path[0]` 이 `shared/settings` 가 된다. `team_layout.main` 의 `import team_check`(262–264행, team_check 는 spec-distill 에 남는다)가 죽으므로, 그 import 앞에서 실행한 링크의 폴더(`Path(sys.argv[0]).absolute().parent` — resolve 하지 않는다)를 `sys.path` 앞에 넣는다. 옮긴 여섯 파일에서 함수 안 `import` 를 모두 찾아 같은 문제가 있는지 본다. 확인: `bash plugins/spec-distill/tests/test_team_write.sh`.
- [ ] **Step 6: 옮긴 뒤 조용히 범위를 잃는 장치를 고친다**
  - 테스트 선택의 `# guards:` 글롭이 `plugins/spec-distill/scripts/<옮긴 파일>` 을 적은 테스트(`test_legacy_literals.sh` · `test_grammar_vs_markdown_it.sh` · `test_end_gates.sh` · `test_brief_codex_axes.sh` · `test_seed_codex_axes.sh` 등 — `git grep -n "# guards:.*scripts/"` 로 전수)에 `shared/settings/<파일>` 을 더한다.
  - `find -type f` · `grep -r` 로 스크립트를 훑는 락(`test_python_floor.sh` E/AC10 · `test_stale_terms.sh` · `test_brief_review_ng3.sh`)이 `shared/settings/` 도 보게 한다. 각 락에 그 폴더 파일을 심은 양성 대조로 확인한다.
  - `test_brief_review_no_external_precondition.sh` 가 플러그인 폴더만 복사해 링크가 끊긴 채 도는지 돌려 본다.
  - `shared/README.md` 새 행에 「spec-distill · quality-gates 에 심볼릭 링크」 와 그 판 올림을 적는다.
- [ ] **Step 7: 커밋** — `refactor(settings): 해결자 묶음을 shared 정본으로 옮긴다`

---

### Task 3: 해결자에 사용자 층 · 등급 키 · `codex_profile` (AC1 · AC2 · AC3 · AC5 일부)

**Files:**
- Modify: `shared/settings/repo_defaults.py`
- Test: `plugins/spec-distill/tests/test_repo_defaults.py`

**Interfaces:**
- Produces:
  - 상수 `TIER_NAMES = ("top", "strong", "standard", "light")` · `TIER_KEYS`(여덟, `model_<t>` · `effort_<t>` 순) · `MODEL_NAMES` · `EFFORT_NAMES` · `CODEX_PROFILE_KEY = "codex_profile"` · `USER_LAYER_KEYS = TIER_KEYS + (CODEX_PROFILE_KEY,)` · `USER_SETTINGS_FILE = "devbrew.md"`.
  - `user_settings_path() -> str` — 변수가 비면 `~/.claude/devbrew.md`.
  - `read_user_file() -> tuple[dict | None, str]` — (머리말 또는 파일 없으면 None, 라벨 「사용자 설정(<경로>)」). 깨진 머리말은 `SettingsError(where="user")`.
  - `merge_layers(roadmap, repo, repo_label, notices, default_label="기본값", roadmap_path=None, user=None, user_label=None)` — 반환 dict 에 `user_errors: list` 를 더한다. 사용자 층의 층 오류 · 값 오류는 `errors` 가 아니라 `user_errors` 로 간다.
  - `resolve(cwd, roadmap=None, roadmap_text=None, run=None)` — 사용자 층을 읽어 넘긴다. `read_user_file` 의 `SettingsError` 는 `user_errors` 로 담는다(멈추지 않는다).
  - `user_errors` 의 각 줄은 「사용자 설정 경고: <원문>」 로 `warnings` 에도 들어간다 — `resolve()` 를 부르는 스크립트 열다섯 남짓(check-path · roadmap-check · `check_bundle_coverage` · 지휘 스크립트들)이 이미 `warnings` 를 보이므로 고칠 필요 없이 사람에게 닿는다.
  - 경로 함수는 `session_record.config_dir()`(spec-distill 에 남는다)와 같은 규칙이다. shared 정본이 spec-distill 모듈을 가져올 수 없으므로 따로 둔다(20줄 미만).
  - CLI `get <key>`: key 가 `USER_LAYER_KEYS` 면 `errors + user_errors` 가 있으면 rc 3. 아니면 `user_errors` 는 경고 줄로만 보이고 `errors` 만으로 판정한다. 레포 밖 분기도 사용자 층을 넘긴다.

- [ ] **Step 1: 테스트 고정 장치** — 이 파일의 모든 테스트가 `setUpModule` 에서 `os.environ["CLAUDE_CONFIG_DIR"]` 을 빈 임시 폴더로 두고 `tearDownModule` 에서 되돌린다. 개발자 홈의 진짜 `devbrew.md` 가 새지 않게 `tools/suite/run-all.sh` 도 `CLAUDE_CONFIG_DIR` 을 빈 임시 폴더로 export 하고, 따로 돌기도 하는 `test_repo_defaults_git.sh`(288 · 319행이 빈 stderr 를 단언) · `test_workspace_invariance.sh` · codex 러너 테스트도 각자 고정한다.

- [ ] **Step 2: 실패하는 테스트를 쓴다**

```python
class TierDefaults(unittest.TestCase):          # AC3
    def test_no_settings_gives_builtin_tiers(self):
        out = rd.merge_layers(None, None, None, [])
        self.assertEqual([out["values"][k] for k in rd.TIER_KEYS],
                         ["fable", "high", "opus", "high", "sonnet", "high", "haiku", "high"])
        self.assertIsNone(out["values"]["codex_profile"])
        self.assertTrue(all(out["sources"][k] == "기본값" for k in rd.TIER_KEYS))

class TierLayers(unittest.TestCase):            # AC1 · AC2
    def test_repo_over_user_over_default(self):
        out = rd.merge_layers(None, {"model_strong": "sonnet"}, "레포 설정@x", [],
                              user={"model_strong": "fable", "effort_top": "max"}, user_label="사용자 설정")
        self.assertEqual(out["values"]["model_strong"], "sonnet")
        self.assertEqual(out["values"]["effort_top"], "max")
        self.assertEqual(out["sources"]["effort_top"], "사용자 설정")
    def test_roadmap_layer_rejects_tier_key(self):
        out = rd.merge_layers({"model_top": "opus"}, None, None, [])
        self.assertTrue(any("layer_key" in e or "받지 않는다" in e for e in out["errors"]))
    def test_user_layer_rejects_repo_only_key(self):
        out = rd.merge_layers(None, None, None, [], user={"specs_dir": "x/"})
        self.assertEqual(out["errors"], [])
        self.assertTrue(out["user_errors"])
    def test_fable_accepted_anywhere(self):
        out = rd.merge_layers(None, {"model_light": "fable"}, "r", [])
        self.assertEqual((out["values"]["model_light"], out["errors"]), ("fable", []))

class TierValueCheck(unittest.TestCase):        # Review Focus 3
    def test_bad_values_are_errors_not_defaults(self):
        for meta in ({"model_strong": "Opus"}, {"model_strong": "opus-5.5"}, {"effort_top": "HIGH"}):
            out = rd.merge_layers(None, meta, "r", [])
            self.assertTrue(out["errors"], meta)
            self.assertIsNone(out["values"][next(iter(meta))])
    def test_codex_profile_shape(self):
        for bad in ("../x", "a/b", "a.b", "", "x" * 65):
            self.assertTrue(rd.merge_layers(None, {"codex_profile": bad}, "r", [])["errors"], bad)
        self.assertEqual(rd.merge_layers(None, {"codex_profile": "deep_1"}, "r", [])["values"]["codex_profile"], "deep_1")

class UserLayerPath(unittest.TestCase):         # Review Focus 2
    def test_empty_or_missing_dir_means_no_file(self): ...   # CLAUDE_CONFIG_DIR="" → ~/.claude/devbrew.md 경로, 없는 폴더 → (None, 라벨)

class UserLayerErrorScope(unittest.TestCase):   # D3.4 · Review Focus 1
    def test_typo_in_user_file_blocks_only_tier_keys(self): ...
        # 임시 git 레포(test_repo_defaults_git.sh 의 픽스처 꼴) + 사용자 파일 "specs_dir: x/" →
        # main(["get","specs_dir","--root",repo]) == 0 이고 stderr 에 그 오류가 경고로, main(["get","model_top",...]) == 3

class ReviewModelGone(unittest.TestCase):       # AC5 일부
    def test_review_model_removed(self):
        self.assertNotIn("review_model", rd.KEYS + rd.ROADMAP_LAYER_KEYS + tuple(rd._DEFAULTS))
```

- [ ] **Step 3: 돌려서 실패를 본다** — `python3 -m unittest plugins/spec-distill/tests/test_repo_defaults.py -v` · Expected: 새 클래스 FAIL(`AttributeError: TIER_KEYS` 등).

- [ ] **Step 4: 구현** — 위 Interfaces 대로. `check_layer` 에 `layer == "user"` 갈래(허용 = `USER_LAYER_KEYS`), `_places` 에 `user`. `merge_layers` 의 층 차례는 로드맵 · 레포 · 사용자. 등급 키 값 검사는 `elif key in TIER_KEYS` 갈래, `codex_profile` 은 `re.fullmatch`. 사용자 층에서 난 값 오류는 `user_errors` 로. `review_model` 을 `TEXT_KEYS` · `KEYS` · `ROADMAP_LAYER_KEYS` · `_DEFAULTS` 에서 뺀다.

- [ ] **Step 5: 키 수 · 키 목록을 핀한 락을 고친다** — `test_repo_defaults.py` 172 · 325행(`len(rd.KEYS)==15` → 23) · 194행(값 순서) · 526행(`KEYS[-1]`) · 459–466행 ReadmeTable(README 에 키마다 행 — 새 키 아홉 행과 `review_model` 행 삭제를 `plugins/spec-distill/README.md` 설정 표에) · 169 · 211–217행 `review_model` 사례. `test_workspace_invariance.sh:30` 키 목록 · NFILES · 175–201행의 로드맵 층 시험 키를 `review_model` 에서 `test_failure_pattern` 으로. `roadmap-ontology.md:24` 와 README 327행의 「열다섯」 → 「스물셋」(`test_parallel_recommend_docs.sh:132`). `roadmap-ontology.md:18` 의 `review_model` 삭제(`test_roadmap_ontology.py`).
- [ ] **Step 6: 상태줄 캐시가 사용자 파일을 본다** — `control_plane.py` 639–667 · 852–854행을 읽고, 캐시 도장에 사용자 설정 파일(있으면 mtime · 크기)을 더한다. 시간 예산 안에서 파일 하나 `stat` 만 더한다. 확인: 상태줄 테스트(`git grep -ln "_resolved_settings\|CODE_STAMP" -- 'plugins/*/tests/*'`).
- [ ] **Step 7: 해결자 테스트 전부를 돈다** — 위 명령 + `bash plugins/spec-distill/tests/test_repo_defaults_git.sh` + `bash plugins/spec-distill/tests/test_workspace_invariance.sh` + `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh` + `python3 -m unittest plugins/spec-distill/tests/test_roadmap_ontology.py`. Expected: 전부 PASS.

- [ ] **Step 8: 커밋** — `feat(settings): 사용자 설정 층과 등급 키를 해결자에 더한다`

---

### Task 4: 등급 모듈 `model_tier.py` (AC4)

**Files:**
- Create: `shared/settings/model_tier.py`, 링크 `plugins/spec-distill/scripts/model_tier.py` · `plugins/quality-gates/scripts/model_tier.py`
- Test: `plugins/spec-distill/tests/test_model_tier.py`

**Interfaces:**
- Consumes: `repo_defaults.resolve` · `merge_layers` · `_outside_repo` · `TIER_NAMES` · `USER_LAYER_KEYS`.
- Produces(CLI — 모든 dispatch 자리 · 러너가 이 꼴만 쓴다):
  - `python3 model_tier.py tier <top|strong|standard|light> [--root DIR]` → stdout 한 줄 `<모델> <강도>` · stderr `값의 출처: <층>(model_<t>) · <층>(effort_<t>)` · rc 0. 설정을 읽지 못하면 stdout 없음 · stderr 사유 줄 · rc 3. 등급 이름이 틀리면 argparse rc 2.
  - `python3 model_tier.py codex-profile [--root DIR]` → 있으면 stdout 이름 · rc 0, 없으면 rc 1, 못 읽으면 rc 3.
  - 함수 `tier_values(cwd: str, tier: str) -> tuple[str, str, str]`(모델, 강도, 출처 줄) — 못 읽으면 `repo_defaults.SettingsError`.
- 오류 정책: `errors`(레포 · 로드맵 층) 하나라도 있으면 3. `user_errors` 가 있으면 3(이 모듈은 늘 등급 키를 묻는다). 레포 밖이면 레포 층 없이 사용자 층 + 기본값.

- [ ] **Step 1: 실패하는 테스트**

```python
class TierCli(unittest.TestCase):
    def test_default_strong(self):          # 빈 CLAUDE_CONFIG_DIR · 레포 밖 임시 폴더
        rc, out, err = run_cli("tier", "strong", "--root", tmp_outside)
        self.assertEqual((rc, out), (0, "opus high\n"))
        self.assertIn("값의 출처", err)
    def test_bad_tier_name_rc2(self): ...   # "tier", "fast" → 2
class CodexProfileCli(unittest.TestCase):
    def test_unset_rc1_set_rc0(self): ...   # 사용자 파일 없음 → 1 · "codex_profile: deep" → (0, "deep\n")
class ErrorPolicy(unittest.TestCase):       # 0b618227 · b354e737
    def test_repo_unknown_key_rc3(self): ...        # 레포 .devbrew.md(기본 브랜치)에 "walk_tabel: x" → tier strong rc 3
    def test_user_typo_rc3(self): ...               # 사용자 파일 "test_command: x" → rc 3, stderr 에 그 사유
    def test_user_file_absent_is_not_error(self): ...  # → rc 0, 기본값
```

- [ ] **Step 2: FAIL 확인** — `python3 -m unittest plugins/spec-distill/tests/test_model_tier.py -v`
- [ ] **Step 3: 구현** — 위 Interfaces 그대로. 사유 줄은 해결자의 `errors` · `user_errors` 원문.
- [ ] **Step 4: PASS 확인** + `bash shared/tests/test_copy_of_contract.sh`
- [ ] **Step 5: 커밋** — `feat(settings): 등급 이름을 모델 · 추론 강도로 내는 모듈`

---

### Task 5: codex 러너 — `codex_profile` 이 있을 때만 `-p` (AC10)

**Files:**
- Modify: `plugins/quality-gates/scripts/run_codex_reviewer.sh` · `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh` · `shared/docreview/scripts/run_docreview_codex_reviewer.sh`(spec-distill · qg 의 두 `run_docreview_codex_reviewer.sh` 는 이 정본의 링크 — 링크를 고치지 않는다)
- Test: `plugins/quality-gates/tests/test_codex_profile_arg.sh`(새 파일, 100755)

**Interfaces:**
- Consumes: `model_tier.py codex-profile --root "$PROJECT_DIR"`(러너가 형제 스크립트를 찾는 기존 방식으로 경로를 얻는다).

- [ ] **Step 1: 실패하는 테스트** — PATH 앞에 가짜 `codex`(받은 인자를 파일에 적고 빈 JSONL 로 끝난다)를 두고 세 러너를 `/bin/bash` 로 돈다. 단언 둘: (가) 사용자 파일 없음 → 기록된 인자에 `-p` 가 없고 지금 인자 목록과 같다 (나) `codex_profile: deep` → 인자에 `-p deep` 이 한 번. 그리고 `-c model_reasoning_effort` 같은 강도 인자가 두 경우 모두 없다.
- [ ] **Step 2: FAIL 확인** — `bash plugins/quality-gates/tests/test_codex_profile_arg.sh`
- [ ] **Step 3: 구현** — `codex exec -` 바로 위에서 `profile_args=()`, rc 0 이면 `profile_args=(-p "$name")`. rc 1 은 조용히 비운 채, 그 밖의 rc(3 · argparse 2 · 그 밖)나 `model_tier.py` 가 없으면(shared 정본 자리에서 직접 돌 때) 사유 줄을 stderr 에 내고 비운 채 — 어느 경우도 codex 실행을 막지 않는다. 호출에는 `${profile_args[@]+"${profile_args[@]}"}`(bash 3.2 `set -u` 빈 배열). 단언에 「정본 자리(`shared/docreview/scripts/`)에서 돌면 `-p` 없이 돈다」 를 더한다. codex 판 바닥은 올리지 않는다(사람이 `codex_profile` 을 적었을 때만 닿는다) — README 에 「`-p` 의 `<이름>.config.toml` 꼴은 codex 0.172 기준」 을 적는다(Task 10).
- [ ] **Step 4: PASS 확인** + `bash plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh` + 러너 기존 테스트(`test_artifact_codex_reviewer.sh` 등 `git ls-files 'plugins/*/tests/*codex*'`)
- [ ] **Step 5: 커밋** — `feat(codex): codex_profile 을 적었을 때만 -p 로 넘긴다`

---

### Task 6: dispatch 자리에 모델 · 추론 강도 칸 (AC7 · AC11 일부)

모든 자리가 같은 꼴을 쓴다. Agent 펜스 바로 앞의 bash 줄과 펜스 안 두 칸:

```bash
tier_line="$(python3 "$SD/scripts/model_tier.py" tier <등급>)" || tier_line=""
[ -n "$tier_line" ] && echo "등급 <등급>: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({
  ...,
  // 등급: <기본 등급>. 일의 모양이 다르면 모델이 판단해 옮기고 `[모델 등급] <자리>: <기본> → <고른 등급> — <이유>` 한 줄을 알린다.
  // (판정 agent 만) 센 아래로 고르지 않는다. 설정을 읽지 못했으면 두 칸을 뺀다.
  model: "<tier_line 의 첫 낱말>",
  effort: "<tier_line 의 둘째 낱말>",
  ...
})
```

`$SD` 는 그 skill 이 이미 쓰는 플러그인 루트 변수 이름으로 바꾼다. reference 파일(`saturation.md` · `steelman.md` · `qg-review.md` · `conductor-dispatch.md`)의 펜스는 첫 줄에 루트 가드 `SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { …; exit 1; }` 를 둔다(`shared/tests/test_plugin_root_no_cwd_fallback.sh` 축 2). 펜스 안 예시에 실제 모델 이름을 쓰지 않는다(`test_repo_literals.sh`). 기본 등급은 설계 §5 표 그대로다.

#### Task 6a: spec-distill 자리 열여섯

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/SKILL.md`(repo-researcher 센 — 레포에서 하나만 찾는 조회면 표준 · open-researcher · coverage-mapper · blind-spot-prober 센) · `skills/context-build/references/saturation.md`(saturation-judge 센 바닥) · `references/steelman.md`(steelman-builder 센) · `skills/epic-conductor/SKILL.md`(integration-reviewer · relay-checker 센 바닥) · `skills/epic-conductor/references/qg-review.md`(qg 담당자 `general-purpose` 센, 위험이 크면 최상) · `skills/intent-sync/SKILL.md`(doc-critic · doc-recritic) · `skills/reviewing-brief/SKILL.md`(doc-critic-web · doc-critic · doc-recritic) · `skills/spec-review/SKILL.md`(doc-critic · doc-recritic) — 문서 리뷰 엔진 다섯 자리 센 바닥
- 고치기 전에: 각 파일과 `shared/docreview/references/reviewing-document.md` 의 `copy-of:` 표지를 찾아, 사본 계약이 있는 펜스는 정본을 고친다.
- Test: `shared/tests/test_model_tier_sites.sh`(새 파일, 100755) + `shared/tests/model-tier-sites.tsv`(기대값 — `파일<TAB>subagent_type<TAB>기본 등급<TAB>판정 여부`, 스물한 줄 + 외부 리뷰어 줄)

- [ ] **Step 1: 실패하는 락** — tsv 의 각 행에 대해 그 파일의 해당 `subagent_type` 펜스 안에 `model:` · `effort:` 두 칸과 「등급: <기본 등급>」 이 있다. 판정 행은 「센 아래로 고르지 않는다」 가 있다. 그리고 tsv 에 없는 `subagent_type` 펜스가 `plugins/spec-distill` · `plugins/quality-gates` 의 skills · references 에 있으면 RED(`git ls-files` 로 모은다 — Grep 은 링크를 건너뛴다). 행 수는 tsv 줄 수와 등호. 양성 대조: 한 펜스에서 `effort:` 를 지운 사본으로 RED 가 나는지 테스트 안에서 본다.
- [ ] **Step 2: FAIL 확인** — `bash shared/tests/test_model_tier_sites.sh`
- [ ] **Step 3: 열여섯 자리에 꼴을 넣는다**
- [ ] **Step 4: 이 펜스들을 사본 · 글자로 재는 기존 락을 돈다** — `bash shared/tests/test_copy_of_contract.sh` · `bash shared/tests/test_docreview_agents.sh` · `git grep -ln "subagent_type" -- 'plugins/spec-distill/tests/*' 'shared/tests/*'` 에 걸린 테스트. Expected: PASS(아직 qg 자리 때문에 새 락은 RED 일 수 있다 — 6b 에서 GREEN)
- [ ] **Step 5: 커밋** — `feat(spec-distill): dispatch 자리에 등급 모델 · 추론 강도를 싣는다`

#### Task 6b: quality-gates 자리 넷 + 외부 리뷰어 + 알림 줄 (AC9)

**Files:**
- Modify: `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(security-reviewer · code-recritic 센 바닥 · pr-review-toolkit 외부 리뷰어 호출 센 바닥 · 346행 알림 줄 · 402행 문장) · `plugins/quality-gates/skills/artifact-critique/SKILL.md`(artifact-critic · artifact-adversarial 센 바닥) · `plugins/quality-gates/README.md`(136–149행)

- [ ] **Step 1: 실패하는 락을 더한다** — `test_model_tier_sites.sh` 에 단언 셋: 346행 자리의 알림 줄이 `CLAUDE_CODE_SUBAGENT_MODEL` 을 읽지 않고 `model_tier.py tier` 출력을 보인다 · 「Do not thread a `model:` override」 가 없고 「외부 리뷰어에도 등급 모듈의 모델 · 추론 강도를 싣는다」 가 있다 · README 에 `CLAUDE_CODE_SUBAGENT_MODEL` 권고가 없고 `devbrew.md` 설정 안내가 있다.
- [ ] **Step 2: FAIL 확인**
- [ ] **Step 3: 구현** — 알림 줄은 늘 찍는다: `> [quality-gates] 리뷰어 모델: <모델> · 추론 강도 <강도>(등급 <등급> · <출처 줄>)`, 못 읽으면 `> [quality-gates] 리뷰어 모델: 세션 모델(설정을 읽지 못함 — <사유>)`. 402행은 「외부 리뷰어에도 등급 모듈의 모델 · 추론 강도를 싣는다 — 그 플러그인 정의의 `model:` 을 호출 인자가 덮는다」. README 는 설정 파일 두 자리 · 키 · 기본값과 「사용자 설정 파일은 agent 도 고칠 수 있다 — 실제 리뷰어 모델은 위 알림 줄과 대시보드로 본다」 한 줄(b2c5c807).
- [ ] **Step 3b: 이 변경으로 틀린 말이 되는 글과 핀을 고친다**
  - 「tier-unpinned」 문구 — `artifact-critique/SKILL.md` 7 · 55 · 238 · 239 · 257행, `README.md` 37 · 77 · 78행, `agents/artifact-critic.md:3` · `agents/artifact-adversarial.md:3`, `run_artifact_codex_reviewer.sh` 9–10행 → 「등급 모듈로 모델을 고르는(센 바닥)」.
  - quality-pipeline 463행 「any reviewer added with a stated reason」 — 덧붙인 리뷰어도 센 바닥 꼴을 쓴다는 한 줄.
  - 락: `test_review_scope_composition.sh:51`(Step 3 에 `model:` 없음)을 「Step 3 의 `model:` 은 `model_tier.py` 출력에서 온다」 로, `test_skill_run_contract.sh` 219–223행의 알림 줄 핀을 새 줄로.
- [ ] **Step 4: PASS 확인** — `bash shared/tests/test_model_tier_sites.sh` GREEN + `bash plugins/quality-gates/tests/test_review_scope_composition.sh` + `bash plugins/quality-gates/tests/test_skill_run_contract.sh` + qg 의 `git ls-files 'plugins/quality-gates/tests/*'` 가운데 SKILL 글자를 재는 락(`test_agent_model_*` · `test_*external*` · 알림 줄 락 RC3/K22 를 `git grep -ln "리뷰어 모델" -- 'plugins/quality-gates/tests/*'` 로 찾는다)
- [ ] **Step 5: 커밋** — `feat(qg): 리뷰어 · 외부 리뷰어에 등급 모델 · 추론 강도를 싣는다`

---

### Task 7: 판정 agent 규칙 (AC8)

**Files:**
- Modify: `docs/plugin-authoring.md:27-29`
- Test: 그 문장을 인용하는 락(`git grep -ln "게이트 판정" -- 'plugins/*/tests/*' 'shared/tests/*'`)

- [ ] **Step 1: 락을 새 문장으로 고친다(먼저 RED)** — 옛 문장 「게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다」 부재 + 새 문장 「판정에 들어가는 agent 도 모델이 diff 크기 · 위험에 맞춰 등급을 고르되 센 등급 아래로는 고르지 않는다」 존재(짝). 26행 「agent frontmatter 에 `model` 키를 두지 않는다」 존재 단언은 그대로.
- [ ] **Step 2: FAIL 확인**
- [ ] **Step 3: 27행 문단을 바꾼다** — 새 규칙 · 기본(센)에서 옮겼으면 고른 등급과 이유를 판정 줄이나 리뷰어 모델 알림 줄에 보인다 · 이유(쓴 쪽이 리뷰어를 약하게 고르지 못하게) · 「사용자 설정 파일을 agent 가 고쳐 바닥을 낮출 수 있다는 위험은 받아들인다 — 실제 모델은 알림 줄과 대시보드로 보인다」. `doc-recritic` 예시 문장은 「frontmatter 에 `model` 키가 없다」 만 남기고 dispatch 인자 부재 문장은 지운다.
- [ ] **Step 4: PASS 확인** — 고친 락 + `bash shared/tests/test_docreview_agents.sh`
- [ ] **Step 5: 커밋** — `docs(authoring): 판정 agent 도 등급을 고르되 센 아래로는 고르지 않는다`

---

### Task 8: 지휘 지침과 `review_model` 삭제 (AC5 · AC6 · AC11 일부)

**Files:**
- Modify: `plugins/spec-distill/references/conductor-dispatch.md`(23–26행 「모델 고르기」 · 90–91행 띄우는 줄 · hc 없을 때의 담당자 틀) · `plugins/spec-distill/skills/epic-conductor/SKILL.md`(124 · 131 · 143 · 150행 갈래) · `plugins/spec-distill/references/{conducting,conducting-manual,conducting-step-5,roadmap-ontology}.md` · `plugins/spec-distill/README.md` 설정 표 · `docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md` 머리말 `review_model:` 줄
- Test: `plugins/spec-distill/tests/test_model_routing_docs.py`(새 파일)

- [ ] **Step 1: 실패하는 락(부재 + 존재 짝)**
  - 부재: `review_model` 이 해결자 · 위 지휘 문서 · epic-conductor SKILL · README · `plugins/*/tests/`(이 테스트 파일 제외) · 그 로드맵 머리말에 없다(CHANGELOG · `docs/superpowers/` 의 지난 기록 제외). conductor-dispatch 에 「모델 이름은 문서에 박지 않는다」 · 「생각 깊이는 다루지 않고」 · 「역할에 맞는 모델을 이름으로」 가 없다.
  - 존재: conductor-dispatch 에 「등급 모듈을 읽어 모델과 추론 강도를 싣는다」 · 「계획 담당자는 최상」 · 「구현 담당자는 센」 · 「기본 등급에서 옮겼을 때만 고른 등급과 이유를 한 줄 알린다」 · 「가벼운 등급은 사람이 명시한 일에만 쓴다」 · 「한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다」. 띄우는 줄에 `claude --model <모델> --effort <강도>`.
  - 코퍼스는 `git ls-files` 로 모은다(링크 포함).
- [ ] **Step 2: FAIL 확인** — `python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py -v`
- [ ] **Step 3: 고친다** — 「모델 고르기」 절을 설계 §11 의 새 문장으로. 판정 agent 문장은 「센 바닥 — `docs/plugin-authoring.md`」 로 가리킨다. epic-conductor 의 `review_model` 갈래는 Task 6 의 꼴(센 바닥)로 바뀌었으므로 남은 언급만 지운다. 옛 로드맵 머리말 줄을 지운다.
- [ ] **Step 3b: 옛 문장을 요구하는 락을 새 문장으로** — `test_conductor_dispatch_reference.sh` 111–113행(「등급은 넷이다」 · 「Model Selection」 · 「모델 이름은 문서에 박지 않는다」 · `review_model` 요구)과 120행(모델 이름 금지 — 그대로 둔다), `test_conducting_loop.sh:49` · `test_conducting_reference.sh:55` · `test_epic_conductor_skill.sh` 93 · 96행의 `repo_defaults.py get review_model` 요구, `test_conducting_reference.sh` 405 · 407행의 `review_model:` 글자. 띄우는 줄은 `claude --model <모델> --effort <강도> "…"` 꼴을 지켜 96행의 `claude -p` 금지(`test_conductor_dispatch_reference.sh` 121–123행)와 부딪치지 않게 한다.
- [ ] **Step 4: PASS 확인** + 위 락 다섯 + `python3 plugins/spec-distill/scripts/repo_defaults.py roadmap-check docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md` rc 0 + `git grep -ln "review_model\|모델 고르기" -- 'plugins/*/tests/*'` 에 걸린 기존 락
- [ ] **Step 5: 커밋** — `feat(conductor): 담당자 · 하위 agent 가 등급 모듈을 읽는다 · review_model 삭제`

---

### Task 9: 넘김 글의 superpowers 낱말 읽기 (AC11 · AC12 · 610572c4)

**Files:**
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md`(「다음 세션 줄」 · 이어 가는 게이트가 그 줄을 따르는 문단) · `plugins/spec-distill/references/brief-handoff.md` · `plugins/spec-distill/references/epic-handoff.md`(에픽 넘김 줄 — 「마지막 전체 리뷰」 문장을 싣는 넷째 자리) · `plugins/spec-distill/references/conductor-dispatch.md`(담당자에게 보내는 틀)
- Test: `plugins/spec-distill/tests/test_model_routing_docs.py` 에 클래스 하나

- [ ] **Step 1: 실패하는 락** — 네 자리 모두에 같은 문장 셋이 있다:
  1. 「superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센, most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다」
  2. 「하위 agent 를 띄울 때마다 `model_tier.py tier <등급>` 을 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 `model` · `effort` 칸에 함께 싣는다(읽지 못하면 두 칸을 뺀다)」
  3. 「가벼운 등급은 사람이 명시한 일에만 쓴다」
  · 그리고 superpowers 설치본(`~/.claude/plugins/cache/claude-plugins-official/superpowers/`)은 이 레포가 고치지 않는다 — 레포 안에 superpowers 파일 사본이 없음을 단언한다.
- [ ] **Step 2: FAIL 확인**
- [ ] **Step 3: 세 자리에 문장을 넣는다** — spec-review 의 다음 세션 줄은 한 줄 글이므로 문장 1 · 2 를 그 줄 끝에 이어 붙인다. 플러그인 루트는 그 줄이 이미 쓰는 `${CLAUDE_PLUGIN_ROOT}` 꼴.
- [ ] **Step 4: 글자 · 개수를 핀한 락을 고친다** — `test_review_handoff_order.sh` 80–127행(brief-handoff `## brainstorming 지시` 가 정확히 열다섯 문장 · 등호 · 순서 — 기대 목록과 118행의 개수를 새 문장까지 고친다)과 같은 글을 짝으로 재는 `test_end_gates.sh` 76–90행.
- [ ] **Step 5: PASS 확인** + 위 둘 + spec-review SKILL 의 다음 세션 줄을 재는 기존 락(`git grep -ln "다음 세션 줄" -- 'plugins/spec-distill/tests/*'`)
- [ ] **Step 6: 커밋** — `feat(spec-distill): 넘김 글이 superpowers 낱말을 등급으로 읽고 두 칸을 싣게 한다`

---

### Task 10: 문서 · 판 · 마무리 (AC14 · AC15)

**Files:**
- Modify: `plugins/spec-distill/README.md` · `plugins/quality-gates/README.md`(설정 절 — 파일 두 자리 · 키 아홉 · 기본값 · 레포 쪽은 머지 뒤 반영) · 두 `plugin.json`(12.5.0 · 19.1.0) · 두 `CHANGELOG.md` · `docs/superpowers/specs/2026-12-06-model-routing-design.md`(맨 위 요약 줄 → 「등급 모듈이 설정을 읽지 못함(종료 코드 3)을 내면 지금 동작 그대로」 · §4 오류 문단 → 사용자 층 오류만 키에 묶고 레포 · 로드맵 층 오류는 3 · §4 의 모듈 자리 → `shared/settings/model_tier.py` · Files to Modify 의 codex 행 → 실제 경로 셋)

- [ ] **Step 1: README · 판 · CHANGELOG 를 고친다** — CHANGELOG 는 기존 꼴 그대로 연속 항목(CHANGELOG 연속 락).
- [ ] **Step 2: 판 · CHANGELOG 락을 돈다** — `bash shared/tests/test_changelog_integrity.sh` + `git ls-files 'plugins/*/tests/*' | grep -i "version\|changelog"` 에 걸린 테스트.
- [ ] **Step 3: 설계문서 정합 편집 후 번호 대조 확인** — `python3 plugins/spec-distill/scripts/check_bundle_coverage.py docs/superpowers/intent/2026-12-06-model-routing-brief-context.md docs/superpowers/specs/2026-12-06-model-routing-design.md` Expected: 빠진 번호 없음.
- [ ] **Step 4: 커밋** — `docs(model-routing): README · 판 · 설계 정합`
- [ ] **Step 5: 머지 전 스위트 대조(AC15)** — 레포의 머지 전 대조 절차(`docs/testing.md`)로 한 번. worktree 전용 기존 실패(`TestCrossResolverAdvisory`)는 기준선과 견준다. Expected: 새 실패 0.
- [ ] **Step 6: 마지막 전체 리뷰(최상 등급)** — 리뷰 요청에 설계 `## Acceptance Criteria` AC1–AC15 목록을 싣고, AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐)로 보고하게 한다. 그리고 「설계 `## 있는 것 검토` 가 고른 것(해결자 · Agent `model`/`effort` 인자 · 세션 `--model`/`--effort` · codex `-p` · superpowers 낱말 읽기)을 실제로 썼는가, 같은 것을 다시 만들지 않았는가」 를 묻는다. 보고를 `.superpowers/sdd/model-routing/ac-report.md`(추적 안 함)에 적는다. 끝에서 끝 흐름(설정 파일 → 해결자 → 등급 모듈 → 펜스 · 러너 · 세션 줄)과 rc 소비(3 이면 칸을 뺀다)를 명시해 묻는다.
- [ ] **Step 7: 미룸 처리와 `--impl` 검사** — 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올리고, `python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-06-model-routing-design.md .superpowers/sdd/model-routing/ac-report.md` 를 돌려 경고를 사용자에게 보인다. Task 1 의 실측 결과를 PR 본문 초안에 옮긴다.

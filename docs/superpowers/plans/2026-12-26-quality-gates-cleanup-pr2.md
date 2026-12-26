# 품질 게이트 정비 PR 2(글 · 안 쓰는 코드 · 테스트) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 새로 찾은 버그 둘(남의 작업 폴더 삭제 · 비밀값 검사의 멈춤)을 고치고, quality-gates 에 남은 낡은 글 · 부르는 곳 없는 코드 · 아무것도 지키지 않는 테스트를 정리한다.

**Architecture:** 있는 파일을 그 자리에서 고친다. 새 스크립트 · 검사 · 훅 · 설정은 없다. 차례는 버그 → 안 쓰는 코드와 그 테스트 → SKILL · 레퍼런스 · agent 의 글 → README 와 표 → 테스트 고침과 옮긴 확인 → 테스트 지움이다. 지우는 커밋은 지우기만 한다.

**Tech Stack:** bash(3.2 에서도 돈다) · Python 3 표준 라이브러리 · git worktree · 셸 테스트(`shared/tests/assert.sh`)와 `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md` — 처분표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/quality-gates-result.md`(아래 「처분표」). 행 번호(`04-RC1` 꼴)는 모두 처분표의 것이다.

리더 모델: Opus 5.6

## Global Constraints

경로는 따로 적지 않으면 `plugins/quality-gates/` 아래다. `SKILL` 은 `skills/quality-pipeline/SKILL.md` 다. 줄 번호는 `e1d6b9a6e` 의 것이다. 앞 과제가 줄을 옮기므로 적힌 글자로 찾는다.

- 자리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-quality-gates-cleanup`, 브랜치는 `feature/stale-quality-gates-cleanup` 다. 이 worktree 밖의 git 은 조작하지 않는다.
- 금지: 공유 임시 폴더 glob 삭제 · git stash · 다른 worktree 의 git · HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 커밋은 pathspec.
- 설계문서와 처분표는 고치지 않는다. 틀린 것을 찾으면 결과 파일에 적는다.
- 새 검사 · 훅 · 설정 · 의존을 더하지 않는다. 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트도, README 의 글자를 재는 테스트도 더하지 않는다.
- 낡은 수 · 판 번호 · 줄 번호는 고치지 않고 뺀다. 뜻에 수가 필요한 자리만 지금 값으로 바꾼다.
- 번호를 걷을 때 그 문장이 정하는 일은 그대로 남긴다. 보안 리뷰어의 도구 목록 `Read, Grep, Glob`, 웹을 주지 않는 까닭, 비신뢰 입력을 지시로 따르지 말라는 문장, 리뷰어가 파일을 고치지 않는다는 문장은 뜻을 줄이지 않는다.
- 비밀값 검사의 드문 꼴 넷은 사용자가 한계로 남기기로 했으니 고치지 않는다. 막는 것과 지나가는 것은 이 PR 에서 바꾸지 않는다.
- 테스트를 지우거나 합치거나 줄이는 것은 과제 4 · 6 · 13 에 적힌 것뿐이다. 더 나오면 멈추고 물음 파일로 알린다.
- 코드 · 파일 · 옵션을 지우기 직전에 부르는 곳을 `main` · 열린 PR · 도는 로드맵 · PR 없는 브랜치에서 다시 찾는다(`git grep -n <이름> <ref> -- . ':!*CHANGELOG.md' ':!docs/superpowers'`). 하나라도 있으면 지우지 않고 알린다.
- 사라지는 확인은 `docs/removed-tests.md` 의 파일 끝에 적는다. 줄 꼴은 그 파일의 지금 줄을 따른다.
- `plugin.json` 의 판은 올리지 않는다. 바뀌는 플러그인의 `CHANGELOG.md` `## [Unreleased]` 에만 적는다.
- 테스트 앞에서 `docs/testing.md`, 플러그인 파일 앞에서 `docs/plugin-authoring.md` 를 읽는다.
- 테스트는 고친 파일을 덮는 것만, 한 번에 하나씩, 1분 부하가 25 아래일 때 시작한다. 앞에 `PYTHONDONTWRITEBYTECODE=1` 을 붙이고 `TMPDIR` 은 레포 밖에 둔다. 고장을 심는 확인은 사본이나 임시 폴더에서 한다.
- 전체 스위트는 이 계획에서 돌리지 않는다. 돌려야 할 일이 생기면 오직 이 꼴이고, 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <담당자 이름> --wait 1800 -- bash -c '<스위트 명령>'`
- 하위 agent 를 띄울 때마다 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/model_tier.py tier <top|strong|standard|light> --leader <리더 모델>` 로 모델과 추론 강도를 읽어 Agent 호출의 `model` · `effort` 에 싣는다. superpowers 의 cheapest/fast 는 표준, standard/mid-tier 는 센(strong), most capable 은 최상이고, 한 칸 위는 표준 → 센 → 최상이다. 못 읽으면 두 칸을 빼고 사유 줄을 보인다. 가벼운(light)은 사람이 명시한 일에만, 리더 모델보다 높은 모델은 사용자가 말한 일에만 쓴다.
- 커밋 설명은 한국어, Conventional Commits 다. 본문 끝에 두 줄을 둔다: `Spec: docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md` · `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.
- push · PR 열기 · 로드맵 · 이슈 · 머지는 리더와 사용자 몫이다.

## Review Focus

1. `.git` 파일의 앞부분만 읽히고 읽기가 실패한 폴더 — 읽힌 조각이 「없는 곳을 가리키는 자기 사본」 으로 보인다. 지우지 않고 까닭을 알려야 한다(과제 2).
2. 조각이 64개를 넘는 표시 섞인 긴 줄에 진짜 비밀값이 든 것 — 빨라지면서 놓치면 안 된다. 고치기 전과 같은 판정이어야 한다(과제 3).
3. trivia 실행이 범위 모드일 때 — 줄인 펜스가 범위 결과 줄을 받아 끝 커밋을 판정 줄에 싣고, 꼴이 틀린 줄이면 판정 없이 멈춰야 한다(과제 6).
4. `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS` 가 `00` 이나 `000` 인 것 — 0 과 같이 1 이어야 한다. 앞자리 0 을 떼는 갈래가 따로 있다(과제 5).
5. 파일 이름에 빈칸이 있거나 이름이 바뀐 파일의 diff 조각 — `split` 을 지운 뒤에도 `select_chunks` 가 맞는 조각을 고르는지 재야 한다(과제 4).

## 과제의 차례

| 과제 | 주로 고치는 파일 | 겹침 |
|---|---|---|
| 1 다시 확인 | 없음 | — |
| 2 버그: 남의 폴더 | `shared/worktree/qg-worktree.sh` · 그 테스트 | 겹치지 않는다 |
| 3 버그: 검사 시간 | `secret-scan.py` · `test_secret_scan.py` | 겹치지 않는다 |
| 4 안 쓰는 코드 | 스크립트 넷 · 그 테스트 | 5 와 `publish-comment.sh` 가 겹친다 → 4 다음 5 |
| 5 스크립트의 글 · 라운드 상한 | 스크립트 열 · `test_artifact_bounds.sh` | 9 와 README 한 줄 |
| 6 · 7 SKILL 의 펜스 · 글 | `SKILL` 과 짝 테스트 | 같은 파일이라 차례로 |
| 8 레퍼런스 · artifact-critique · agent | 그 파일들과 짝 테스트 | 6 · 7 과 겹치지 않는다 |
| 9 README · 표 · 소개 글 | README 둘 · `dependencies.md` · 소개 글 | 5 다음 |
| 10 지나치던 테스트 | 테스트 | 11 과 두 파일이 겹친다 → 10 다음 11 |
| 11 빠진 케이스 · 옮기기 | 테스트 | 12 와 겹친다 → 11 다음 12 |
| 12 설명만 낡은 테스트 | 테스트 | 13 앞 |
| 13 지움 | 테스트 · `docs/removed-tests.md` | 3 · 10 · 11 · 12 다음 |
| 14 마지막 확인 | CHANGELOG | 끝 |

2 · 3 · 4 는 서로, 8 은 6 · 7 과 파일이 겹치지 않는다. CHANGELOG 는 과제 14 에서 한 번에 적는다. 과제 2 만 그 자리에서 적는다.

### PR 없이 또는 열린 PR 에서 같은 파일을 고치는 브랜치

읽기만 한다. 뒤에 머지하는 쪽이 `main` 을 합친 뒤 자기 줄을 다시 본다.

| 브랜치 | 이 PR 과 겹치는 파일 | 조심할 것 |
|---|---|---|
| `fix/codex-root-checks`(#573) | qg · spec-distill CHANGELOG · `scripts/synthesize_artifact_findings.py` · `tests/test_qg_gc.py` · `tests/test_synthesize_artifact_findings.sh` | 고치는 줄이 다르다 |
| `feature/false-failing-tests-e1`(#574) | `tests/test_compute_test_scope_candidates.sh`(`mkrepo`) | 과제 11 이 케이스를 더한다. `mkrepo` 는 건드리지 않는다 |
| `feature/remove-project-init`(#575) | 루트 `README.md` · `.claude-plugin/marketplace.json` · `docs/removed-tests.md` · `shared/tests/` 여럿 | 소개 글 줄은 다르다. `removed-tests.md` 는 둘 다 끝에 더해 충돌하면 두 쪽을 다 남긴다 |
| `feature/stale-shared-engine-text`(정비 E5 둘째 PR) | qg CHANGELOG · `docs/removed-tests.md` · `tests/test_detect_codex.sh` · `shared/tests/test_plugin_root_no_cwd_fallback.sh` | 하한을 40 · 158 로 올린다. 과제 6 이 펜스 하나를 지우므로 뒤에 머지하는 쪽이 실제 수로 맞춘다 |
| `feature/stale-conducting-cleanup`(정비 E7) | 아직 없음 | `test_agent_color.sh` 의 36-RC16 몫은 이 PR 이 고친다(과제 12). E7 의 처분표도 그 파일을 E4 의 영역으로 적었다 |
| `feature/quality-pipeline-compaction` · `feature/small-skill-compaction` | 설계문서만 있다 | 두 SKILL 의 글이 끝나면 리더가 알린다 |
| `feature/standard-terms-output` | 없음(`docs/superpowers` 와 project-init) | — |

### 이미 끝나 닫는 행

지금 코드에서 대상이 없거나 이미 고쳐진 것이다. 구현하지 않는다.

| 행 | 까닭 |
|---|---|
| 04-RC14 · 05-RC9 · 07-RC2 · 07-RC3 의 러너 쪽 · 07-RC7 · 17-RC13 · 17-RC14 · 17-RC15 · 17-RC16 · 17-RC29 · 17-RC33 의 codex 프롬프트 테스트 쪽 · 46-RC10 | 대상 파일이 #547 · #557 로 없어졌다 |
| 17-RC7 · 18-RC9 · 26-RC22 | 가짜 codex 여덟이 #557 로 없어졌고 하한도 이미 2 다 |
| 17-RC28(31-RC77 의 한 자리) | 게이트 이름 갈래가 #557 로 없어졌다. E6 에는 이미 끝났다고 알린다 |
| 05-RC23 | 안내가 `codex login` 과 `codex login --with-api-key` 로 바뀌었다(#547 · #557). `OPENAI_API_KEY` 를 더하면 오히려 틀린다 — 환경 변수만으로는 안 된다고 README 가 적는다 |
| 05-RC27 | 진행 상태 글이 #547 로 없어졌다 |

### 설계 밖에서 넘어온 것(`plan2-input.md`)

| # | 가름 | 자리 |
|---|---|---|
| 1 `qg-worktree.sh` 의 `cat` 실패 | 받음 | 과제 2 |
| 2 `secret-scan.py` 의 느림 | 받음 | 과제 3 |
| 3 04-RC19 에 루트 README | 받음 | 과제 9 |
| 4 AC9 – AC12 | 받음 | 과제 14 의 표 |
| 5 PR 1 이 미룬 P2b · 「지금 브랜치」 | 받음 | 과제 6 · 7 |
| 6 `test_assert_behavior.sh:20` · `diff-test-results.py:9` | 다른 곳 몫 — 정비 E5 둘째 PR 이 이미 고치고 있다 | — |
| 7 비밀값 · worktree 테스트의 빈틈 | 받음 | 과제 2 · 3 |
| 8 `test_a_mark_made_while_closing_stays` 의 흔들림 | 다른 곳 몫 — #573 이 그 파일(`shared/tests/test_codex_review.py`)을, #574 가 헛실패를 고친다. 다만 두 PR 의 diff 에 이 이름은 없다. 누가 받을지 리더가 정한다 | — |
| 9 펜스 하한 | 받음 | 과제 6 |
| 10 `test_agent_color.sh` 의 36-RC16 | 받음 | 과제 12 |

---

### Task 1: 다시 확인

**Files:** 없음(읽기만)

- [ ] **Step 1: `main` 이 움직였는지 본다.** `git fetch origin && git log --oneline HEAD..origin/main`. 비어 있지 않으면 `git diff --stat HEAD...origin/main -- plugins/quality-gates shared README.md .claude-plugin` 로 겹치는 파일을 보고 리더에게 알린 뒤, 합치라는 답이 오면 합친다.
- [ ] **Step 2: 근거 자리를 본다.** 하나라도 다르면 고치지 말고 멈춰 보고한다.

| 자리 | 있어야 하는 것 |
|---|---|
| `shared/worktree/qg-worktree.sh` `foreign_copy_reason` | `link=$(cat -- "$dot")` — 실패를 보지 않는다 |
| `scripts/secret-scan.py` `_high_entropy_in_corpus` | 조각마다 이어 붙인 글을 매번 처음부터 corpus 에서 찾는 두 겹 `for` |
| `scripts/verdict.py` | `--prior` 와 `prior_of` · `--excluded` / `--iter` 를 이름으로 거절하는 `for tok in rest:` |
| `scripts/qg_nonce.py` | `split` 명령과 `split()` · 따로 있는 `select_chunks()` |
| `SKILL` 의 `<!-- trivia-verdict:begin -->` · `<!-- scope-empty-verdict:begin -->` | 두 펜스 모두 `for AX in R D S` |
| `SKILL` 의 `<!-- publish-fence:begin -->` | `OUTCOME=` 과 `case "$OUTCOME" in` |
| `tests/` | 과제 13 의 표에 적힌 파일과 케이스 |

- [ ] **Step 3: 결과 파일에 한 줄 적는다.** 「다시 확인 — 모두 그대로」 또는 달라진 자리. 커밋은 없다.

### Task 2: 버그 — 읽지 못한 `.git` 을 자기 사본으로 보고 지운다 (AC3 를 지킨다)

**Files:**
- Modify: `shared/worktree/qg-worktree.sh`(`foreign_copy_reason`) · `CHANGELOG.md` · `plugins/spec-distill/CHANGELOG.md`
- Test: `tests/test_qg_worktree_helper.sh`

두 플러그인이 이 파일을 심볼릭 링크로 싣는다. 그래서 CHANGELOG 도 둘 다 적는다. 설계의 「PR 2 는 quality-gates 설치본만 바꾼다」 와 다른 점이다.

**Interfaces:**
- Produces: `foreign_copy_reason <path>` 의 꼴은 그대로다(남의 것이거나 모르면 까닭을 내고 0, 자기 것이면 1).

- [ ] **Step 1: 재현을 테스트로 적는다.** 등록이 남은 자기 사본 자리에 B 의 worktree 와 커밋 안 한 파일 `precious` 를 두고, `PATH` 앞에 가짜 `cat` 을 둔다. 있는 도우미 `own_copy` · `run_in` · `kept` 를 쓴다.

```bash
FAKECAT="$ISO_HOME/fakecat"; mkdir -p "$FAKECAT"
for how in "아무것도 못 읽음|exit 1" "앞부분만 읽음|printf 'gitdir: /no'; exit 1"; do
  printf '#!/bin/bash\n%s\n' "${how#*|}" > "$FAKECAT/cat"; chmod +x "$FAKECAT/cat"
  own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"
  run_in "$A" "PATH=$FAKECAT:$PATH" "$WT" remove "$HEAD_SLOT"
  kept "남의 worktree · .git 읽기 실패(${how%%|*})" "$HEAD_SLOT"
  assert_contains "$(cat "$ISO_HOME/err")" "읽지 못해" "[.git 읽기 실패(${how%%|*})] 까닭을 댄다"
done
```

- [ ] **Step 2: 실패를 본다.** Run: `bash plugins/quality-gates/tests/test_qg_worktree_helper.sh` · Expected: 두 꼴 모두 rc 0 이고 `precious` 가 없어 FAIL. (이 계획을 쓸 때 임시 레포에서 같은 결과를 봤다.)
- [ ] **Step 3: 고친다.**

```bash
    link=$(cat -- "$dot" 2>/dev/null) || { echo "폴더의 .git 을 읽지 못해 이 저장소의 사본인지 모른다"; return 0; }
```

- [ ] **Step 4: 빈틈 둘을 메운다.**
  - `own_copy` 가 사본을 만들었는지 본다(설계 `## 미룸`): 함수 끝에서 `[ -f "$1/.git" ]` 가 아니면 `no "준비: own_copy 가 사본을 만들지 못했다: $1"`.
  - CR 과 덧붙은 줄이 겹친 꼴: 572행의 케이스를 본떠 `.git` 을 `printf '%s\r\n# 메모\r\n' "$(cat "$HEAD_SLOT/.git")"` 로 만들고 `remove` 가 `kept` 인지 본다. 사본에서 `link="${link%$'\n'*}"` 를 `link="${link%%$'\n'*}"` 로 바꿔 이 케이스나 저장소 경로에 줄바꿈이 든 케이스가 실패하는지 본다.
- [ ] **Step 5: 18-RC24 를 함께 한다.** 부르는 곳 없는 `head_rel` 과 288행 근처의 곧바로 덮어쓰는 줄을 지운다. `grep -n head_rel` 이 0건이다.
- [ ] **Step 6: 통과를 보고 커밋한다.** Run: 같은 테스트 · Expected: `Fail: 0`. 두 CHANGELOG 에 「사본 자리의 `.git` 을 읽지 못하면 지우지 않고 까닭을 알린다」 한 줄. 커밋 — `fix(shared): .git 을 읽지 못한 폴더를 자기 사본으로 보고 지우지 않는다`

### Task 3: 버그 — 표시가 많은 한 줄에서 비밀값 검사가 멈춘 듯 느리다 (AC4 를 지킨다)

**Files:**
- Modify: `scripts/secret-scan.py`(`import functools` 를 더한다)
- Test: `tests/test_secret_scan.py`

- [ ] **Step 1: 느린 입력을 테스트로 적는다.** `run` 도우미에 `timeout=None` 인자를 더해 `subprocess.run` 에 넘긴다. 넘으면 `TimeoutExpired` 로 실패한다.

```python
def test_long_lines_with_many_marks_finish(self):
    big = "word_1 " * 150_000
    cases = {
        "many bold underscores": ("abcdefghijklmnop0__" + "a1__" * 600 + " AIza", ""),
        "the same, large corpus": ("abcdefghijklmnop0__" + "a1__" * 300 + " AIza", big),
        "many dots before a url": ("a." * 60_000 + "://u:", ""),
    }
    for name, (payload, corpus) in cases.items():
        with self.subTest(name):
            self.assertIn("scan_ok:", run(payload, corpus, timeout=10))
```

- [ ] **Step 2: 실패를 본다.** Run: `cd plugins/quality-gates/tests && python3 -m unittest test_secret_scan` · Expected: 셋 모두 시간 초과로 ERROR(계획을 쓸 때 셋 다 10초를 넘겼고, 아래 고친 꼴은 1초 안에 끝났다).
- [ ] **Step 3: 판정을 바꾸지 않고 줄인다.** 되풀이가 두 곳이다.
  - `credential-url` 은 줄의 글자마다 다시 시작한다. 낱말이 이어지는 동안의 시작점은 모두 같은 자리에서 끝나므로 첫 시작점 하나만 본다. 조건은 `KNOWN_PATTERNS` 의 앞 접두에만 둔다. 규칙 안에 넣으면 `KNOWN_AFTER_LANGUAGE` 가 깨진다.
  - `_high_entropy_in_corpus` 는 조각 묶음마다 이어 붙인 글을 corpus 에서 찾는다. 처음으로 조건에 맞는 이어 붙임이 corpus 에 없으면 더 긴 것도 없으므로 거기서 멈추고, 같은 묶음은 한 번만 본다.

```python
URL_START = r"(?<![a-zA-Z0-9+.\-])(?=(?P<b>[a-zA-Z0-9+.\-]*?(?a:\b)(?=[a-zA-Z])))(?P=b)"
STARTS = {"pem-private-key": "", "credential-url": URL_START}
KNOWN_PATTERNS = [(name, re.compile(STARTS.get(name, r"(?a:\b)") + rule, flags))
                  for name, rule, flags in KNOWN_RULES]

@functools.lru_cache(maxsize=None)
def _joined_in_corpus(pieces: tuple, corpus: str) -> bool:
    tok, seen = "", set()
    for piece in pieces:
        tok += piece
        seen.update(piece)
        if len(seen) >= 2 ** ENTROPY_THRESHOLD and _opaque(tok):
            return tok in corpus          # nothing longer is in the corpus either
    return False
```

  `_high_entropy_in_corpus` 의 안쪽 `for` 는 `if _joined_in_corpus(tuple(pieces[i:i + MAX_PIECES]), corpus): return "high-entropy-in-corpus"` 가 된다.
- [ ] **Step 4: 옛 판과 견준다.** `git show e1d6b9a6e:plugins/quality-gates/scripts/secret-scan.py` 를 임시 폴더에 두고, 키 조각 · 표시(`**` · `__` · 백틱 · 주석 · 엔티티 · 역슬래시) · 한글 · 주소를 무작위로 이어 붙인 입력을 1분 동안 두 판의 `scan` 에 넣는다. 걸린 것과 안 걸린 것이 모두 수천 건 넘게 나오고 판정 차이가 0 이어야 한다. 하나라도 다르면 멈춰 보고한다. (계획을 쓸 때 시제품으로 34만여 입력에서 차이 0 을 봤다.) 수를 커밋 본문에 적는다.
- [ ] **Step 5: 테스트의 빈틈을 메운다.** 아래 케이스를 더하고, 사본에 그 고장을 심어 실패를 본다. 「지금」 은 계획을 쓸 때 `test_secret_scan.py` 전체를 그 고장에 돌린 결과다. 케이스의 글은 고장을 가르는 것을 확인했다.

| 심을 고장(`secret-scan.py`) | 지금 | 더할 케이스(`redis` 와 `://` 는 테스트의 다른 케이스처럼 나눠 적는다) |
|---|---|---|
| `pem-private-key` 규칙이 표시를 받지 않음 | 못 잡음 | `-----BEGIN RSA **PRI**VATE KEY-----` 와 `**` 대신 주석으로 쪼갠 것은 막는다 |
| `NEEDS["credential-url"]` 을 `://` 로 | 못 잡음 | `redis:**//user:p1w@h` 와 `**` 대신 주석인 것은 막는다 |
| `credential-url` 의 `(?![*_~]*…@)` 에서 끝의 `[*_~…]*@` 를 뺌 | 재지 않음 | `redis://user:<!-- x -->*p1w@cache` · `redis://user:<!-- x -->~~p1w@cache` 는 막는다 |
| 그 `(?!…)` 를 통째로 뺌 | 잡음(별표 · 밑줄 꼴만) | `redis://user:~~<!-- x -->~~@cache` 는 지나간다. 있는 `cases` 에 한 줄 |
| `rendered_views` 가 `[text]` 만 냄 | 잡음 | 더하지 않는다 |

  `test_url_password_with_a_mark_anywhere_blocks` 의 24칸은 원문만 봐도 걸린다. 그 고장은 쪼갠 키 케이스들이 이미 잡으므로 그대로 둔다. 443행 근처의 주석은 지금 재는 것만 말하게 고친다.
- [ ] **Step 6: 형 이름 케이스 셋을 옮긴다(18-RC28).** `test_secret_scan_fp.py` 의 46 · 49 · 62행(`token: string` · `token: RequestHandler` 는 지나가고 `value_shaped("RequestHandler", …)` 는 False)을 `test_secret_scan.py` 로 옮긴다. 옮긴 뒤 `value_shaped` 가 늘 참을 내게 사본을 고쳐 셋이 실패하는지 본다. 파일은 과제 13 에서 지운다.
- [ ] **Step 7: 머리 글을 고친다(07-RC15).** 검사 줄로 거르는 주어를 `publish-comment.sh` 로 바꾼다.
- [ ] **Step 8: 통과를 보고 커밋 둘로 나눈다.** `test_secret_scan` 과 `bash tests/test_publish_comment_sink.sh` 가 통과한다. `fix(qg): 표시가 많은 긴 줄에서 비밀값 검사가 오래 걸리지 않게 한다`(Step 1–4 · 7) · `test(qg): 비밀값 검사가 표시를 푸는 코드를 재게 한다`(Step 5–6)

### Task 4: 부르는 곳 없는 코드와 그 테스트 (AC11)

**Files:**
- Modify: `scripts/publish-comment.sh` · `scripts/qg_nonce.py` · `scripts/scope_tuple.py` · `scripts/verdict.py`
- Test: `tests/test_qg_nonce.py` · `tests/test_e2e_verdict.sh` · `tests/test_v1_verdict_line.sh` · `--base` 를 쓰는 게시 테스트(`git grep -n -- '--base' tests/` 로 찾는다)

**Interfaces:**
- Produces: `select_chunks` · `verdict.py` 의 나머지 인자는 그대로다. 과제 6 의 펜스가 `--line` · `--emit-args` 를 계속 부른다.

- [ ] **Step 1: 부르는 곳을 찾는다.** Global Constraints 의 명령으로 `--base`(게시) · `qg_nonce.py split` · `scope_tuple.py` 의 명령줄 · `--prior` · `prior_of` 를 찾는다. 테스트 밖에 있으면 그 행은 멈춘다.
- [ ] **Step 2: 조각 케이스를 `select_chunks` 로 옮긴다.** `test_qg_nonce.py` 의 `test_split_rename_and_space` 와 `test_split_cr_in_content_does_not_start_chunk` 의 입력을 그대로 두고 `select_chunks` 를 직접 부르게 바꾼다. 이름은 `test_select_chunks_rename_and_space` · `test_select_chunks_cr_in_content`. 사본에서 `for p, c in found if p in wanted` 를 `for p, c in found` 로 바꿔 실패를 본다.
- [ ] **Step 3: 코드와 그것만 재던 확인을 지운다.**

| 행 | 지우는 코드 | 함께 지우는 확인(승인된 표) |
|---|---|---|
| 04-RC25 · 05-RC16 · 07-RC21 | `publish-comment.sh` 의 `--base` 와 사용법 줄 | `--base` 를 넘기던 테스트는 넘기지 않게 고친다 |
| 05-RC14 · 07-RC23 · 18-RC2 | `qg_nonce.py` 의 `split()` · 명령 갈래 · 머리의 한 줄 | `test_split_picks_listed_files_only` · `test_split_unknown_path_fails` · `test_split_unreadable_diff_reason` |
| 07-RC24 | `scope_tuple.py` 의 `main` 과 `if __name__` | 없음 |
| 04-RC24 · 05-RC13 · 07-RC19 · 14-RC2 · 17-RC23 | `verdict.py` 의 `--prior` · `prior_of` · 관련 주석 | `test_e2e_verdict.sh` 의 97–110행과 `case_V8_unreadable_prior_is_fail_closed` · `test_v1_verdict_line.sh:130` 의 `"--prior $T/regress.yaml"` 항목 |
| 07-RC20 | `verdict.py` 의 `for tok in rest:` 갈래 | `case_removed_args_are_usage_errors` 와 그 호출 |

  `test_e2e_verdict.sh` 의 93 · 95 · 99행은 `--prior "$T/clean"` 만 빼고 남긴다. 빼지 않으면 모르는 인자라서 2 가 나와 무엇이든 통과한다.
- [ ] **Step 4: 남긴 셋이 아직 잡는지 본다.** 사본의 `verdict.py` 에서 `--e2e` 값 검사를 없애 93행이 실패하는지 본다. `python3 scripts/verdict.py --excluded 1` 이 rc 2 인지 손으로 한 번 본다.
- [ ] **Step 5: 통과를 보고 커밋한다.** `test_qg_nonce` · `test_e2e_verdict.sh` · `test_v1_verdict_line.sh` · `test_verdict_vocabulary.sh` · `test_slot_files.sh` · `test_publish_comment_sink.sh` · `test_publish_pipeline_wiring.sh`. 커밋 — `refactor(qg): 부르는 곳 없는 옵션과 함수를 지운다`

### Task 5: 스크립트의 글과 라운드 상한 (AC9)

**Files:** 표의 스크립트 · Test `tests/test_artifact_bounds.sh` · `README.md`(조절 값 목록 한 줄)

- [ ] **Step 1: 0 의 기대값을 바꾼다.** `test_artifact_bounds.sh:24` 의 0 케이스를 `effective_max_rounds: 1` 로 바꾸고 `00` · `000` 도 1 인 케이스를 더한다. 나머지 경계(1 · 10 · 11 · `010` · 빈 값 · 글자)는 그대로다. Run: `bash plugins/quality-gates/tests/test_artifact_bounds.sh` · Expected: 새 칸이 FAIL.
- [ ] **Step 2: 고친다(04-RC6 · 29-RC3).** `artifact_max_rounds.sh` 의 앞자리 0 떼기 뒤 빈 값을 `0` 대신 `1` 로 둔다. 머리 글의 범위는 1–10. README 의 조절 값 목록에 `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS` · 기본 5 · 범위 1–10 한 줄을 더한다.
- [ ] **Step 3: 스크립트의 글을 고친다.** 코드는 바꾸지 않는다.

| 행 | 파일 | 고칠 것 |
|---|---|---|
| 07-RC22 | `discover-spec.sh` | 머리에 `--base` 는 테스트용이라고 적는다 |
| 07-RC24 | `angles.py` | 명령줄 진입점은 테스트용이라고 적는다 |
| 04-RC20 · 07-RC10 | `setup-qg.sh:148` · `:3` | `--plan` 안내에서 판 번호를 뗀다 · 머리에 잠금 자리 적기 · 앞 앱 내리기 · 오래된 폴더 정리를 더한다 |
| 05-RC28 · 07-RC12 | `synthesize_findings.py` 머리 | 옵션 목록에 `--recritic-slot` 한 줄 |
| 07-RC8 | `check-review-scope.sh:7 · 10 · 53` | Step 1b · Step 4 로 |
| 07-RC11 | `resolve-topic.sh:13 · 39 · 199` 근처 | 소비자를 `scope_tuple.py` 로 적고 사용법에 `--seal` 을 더한다 |
| 07-RC13 | `artifact_path_auth.py:5` | SKILL 의 가드를 본떴다는 문장을 빼고 규칙만 남긴다 |
| 07-RC14 | `artifact_max_rounds.sh:3` | 「동의 문구」 를 「알림」 으로 |
| 07-RC17 | `synthesize_artifact_findings.py:32` | 이름 없는 계획을 가리키는 줄을 지운다 |
| 새-2 | `angles.py:193 · 201` · `artifact_branch_guard.sh:44` · `artifact_max_rounds.sh:13` · `resolve-topic.sh:121 · 178 · 212` · `publish-comment.sh` 의 (P1)–(P6) | 번호를 빼고 뜻을 짧게. `angles.py` 의 오류 글은 「…자기 finding 자기 판정은 허용하지 않는다」 로 맺는다. 준비 단계 `P2` · `P2b` 와 주석의 「§」 · `AC` · `C` 번호는 둔다 |

- [ ] **Step 4: 남은 번호가 없는지 본다.** `grep -nwE 'Law [0-9]|(AP|P|LD|G)[0-9]+' scripts/*.py scripts/*.sh` 의 남은 줄이 모두 준비 단계 이름(P0–P6 · P2b)인지 읽는다. 링크(`shared/`)는 뺀다.
- [ ] **Step 5: 통과를 보고 커밋한다.** 고친 스크립트마다 `grep -l <스크립트 이름> tests/*` 로 찾은 테스트를 돌린다. 커밋 둘 — `fix(qg): 문서 비평의 라운드 상한 0 을 1 로 올린다` · `docs(qg): 스크립트의 낡은 설명과 뜻을 알 수 없는 번호를 고친다`

### Task 6: quality-pipeline 펜스 (AC2 를 지킨다 · AC6 의 남은 몫 · AC11)

**Files:**
- Modify: `SKILL`
- Test: `tests/test_e2e_docs.sh` · `test_review_scope_composition.sh` · `test_range_wiring.sh` · `test_verdict_no_reread.sh` · `test_publish_pipeline_wiring.sh` · `test_plain_qg_templates.sh` · `test_plugin_root_no_cwd_fallback.sh`(루트 `shared/tests/`, 하한이 어긋날 때만)

- [ ] **Step 1: 두 판정 펜스의 테스트를 먼저 바꾼다(05-RC11).**
  - `test_verdict_no_reread.sh` · `test_review_scope_composition.sh` 가 trivia · scope-empty 펜스에 넣던 `QG_ARGS_R=` · `QG_ARGS_D=` · `QG_ARGS_E=` 를 뺀다. 셋 다 빈 줄만 넣고 있었다.
  - 빈 범위 줄 · `--sha abc1234` · 위조 줄 케이스는 trivia 에 이미 있다. scope-empty 에도 `--sha abc1234` 와 위조 줄을 넣는다.
  - 두 펜스 모두 `qg-verdict-args: --defect` 와 `--sha 0123 --defect` 면 0 이 아닌 값으로 끝나고 `verdict.out` 이 없다.
  - `test_e2e_docs.sh` 의 `case_final_verdict_goes_through_verdict_py_with_e2e` 는 세 펜스에 같은 단언을 건다. 두 펜스에서는 R · D · E 자리의 단언과, 모양 · e2e 칸 검사의 글자를 재는 단언 둘이 대상을 잃는다. 본 판정 펜스에만 건다. 절 전체에서 `E_ARGS=(--e2e '안 함')` 을 찾는 단언은 새 펜스의 글자 `--e2e '안 함'` 으로 고친다. 세션 폴더를 다시 읽지 않는다는 단언은 세 펜스 모두에 남긴다. 이 줄임은 물음 파일의 표에서 사용자가 답한 뒤에 한다.

  Expected: `--defect` 케이스가 FAIL 하지 않을 수 있다(지금도 S 자리는 `--sha` 만 받는다). 그러면 실패를 보는 것은 R · D · E 를 뺀 `run_verdict` 다 — 지금 펜스에는 채우지 않은 자리가 남는다.
- [ ] **Step 2: 펜스를 고친다.** 두 펜스에서 R · D · E 의 here-doc 과 갈래를 지우고, 판정 명령은 `--blocking 0 --optional 0 --new-failures unmeasured` · `S_ARGS` · `--e2e '안 함'` 을 바로 넘긴다. 범위 줄은 `grep -Eqx 'qg-verdict-args: --sha [0-9a-f]+'` 하나로 본다. here-doc 이 하나가 되니 펜스 앞의 「값 하나를 모든 자리에 함께 써도 된다」 를 뺀다. 본 판정 펜스(`final-verdict`)는 건드리지 않는다.
- [ ] **Step 3: 되풀이해 지우는 펜스를 지운다(18-RC16).** scope-empty 앞의 `rm -f "$RD/differential.yaml" …` 펜스와 「같은 이유로 … 옮긴다」 글을 지운다. 준비 단계 P2 가 실행마다 두 파일을 지운다(사본에서 P2 의 그 줄을 빼면 `test_skill_run_contract.sh` 가 실패하는 것을 봤다). `test_review_scope_composition.sh` 의 그 펜스 확인(승인된 표)을 지우고, 뒤의 기록 펜스 확인은 앞 기록 없이 돌게 고쳐 남긴다. 같은 절과 테스트의 「N>1」 · 「앞 반복」 은 「앞 실행」 으로 고친다.
- [ ] **Step 4: 게시 펜스의 `OUTCOME` 을 지운다(05-RC10).** 자리 · `case` 갈래 · 설명을 지운다. 확인은 승인된 표대로 `test_publish_pipeline_wiring.sh:118–122 · 349–352`, `test_plain_qg_templates.sh:71–75`, `test_range_wiring.sh:221–223` 을 지운다. 마지막 것은 「범위 모드의 거절이 `publish-comment.sh` 를 부르는 줄보다 앞이다」 로 바꿔 남긴다. 칸을 채우던 도우미 줄과 320행 근처의 설명은 고친다.
- [ ] **Step 5: 리뷰 트리의 기록 실패가 사실만 말하게 한다(PR 1 의 미룸).** P2b 의 리뷰 트리 펜스는 `remove` 의 결과를 보지 않고 「트리를 지우고 멈춘다」 고 한다. 지웠으면 그렇게, `remove` 가 실패하면 지우지 못했다는 것과 그 경로를 말하고 둘 다 exit 6 으로 멈춘다. `test_range_wiring.sh` 의 리뷰 트리 케이스 곁에 `review-tree.txt` 자리를 폴더로 만들어 쓰기를 막은 케이스를 둔다: 트리가 지워진 때와, `.git` 을 남의 것으로 바꿔 `remove` 가 거절한 때. 뒤의 것에서 표준 오류에 그 경로가 있고 「지우고 멈춘다」 가 없다.
- [ ] **Step 6: 겹침 기록의 깨진 첫 줄(설계 `## 미룸`).** 기록 펜스가 첫 칸이 `busy` 도 `unusable` 도 아니면 「확인하지 못했다(겹침 기록을 읽지 못했다)」 로 적게 한다. 기록 펜스를 돌리는 `test_differential_procedure.sh` 의 케이스 곁에 첫 줄이 빈 것과 `bus` 로 끊긴 것을 더한다.
- [ ] **Step 7: 펜스 하한을 본다.** `bash shared/tests/test_plugin_root_no_cwd_fallback.sh`. 하한 미달로 실패하면 이 커밋에서 실제 수로 맞춘다.
- [ ] **Step 8: 통과를 보고 커밋 셋으로 나눈다.** `refactor(qg): trivia · 빈 범위 판정 펜스가 범위 줄만 받는다`(Step 1–3) · `refactor(qg): 게시 펜스의 늘 같은 칸을 지운다`(Step 4) · `fix(qg): 지우지 못한 리뷰 트리와 깨진 겹침 기록을 사실대로 알린다`(Step 5–6)

### Task 7: quality-pipeline 의 글 (AC9)

**Files:** Modify `SKILL` · Test `tests/test_v_requirements.sh:79–85 · 145`

- [ ] **Step 1: 테스트의 글자를 먼저 바꾼다.** V9 색인 행의 `Law 2` 를 규칙의 이름으로, R1 을 찾는 `^\*\*R1 \(Law 2\):\*\*` 를 새 제목으로, `(AC9)` 를 빼고. 문장 「You do not edit working-tree files in this run, and you do not write to the repository.」 를 재는 단언은 그대로 둔다. Expected: FAIL.
- [ ] **Step 2: 글을 고친다.**

| 행 | 고칠 것 |
|---|---|
| 05-RC21 · 04-RC21 · 26-RC11 | 45행 제목에서 `(v19.0.0)` 을 뺀다 |
| 05-RC5 · 02-RC9 · 25-RC7 · 53-RC9 | 51 · 187 · 225 · 321 · 925 · 1505 · 1508 · 1518 · 1659–1660 의 원칙 번호와 없는 조항 인용을 빼고 까닭을 짧게 |
| 25-RC5 · 25-RC6 · 25-RC19 · 05-RC24 | `## Rules` 의 R1–R6 을 이름만으로 부르고, 색인의 E1–E3 · P1–P7 · 「Rules R6」 과 62 · 1665행의 괄호를 같은 이름으로. 색인이 가리키는 자리가 실제 제목인지 하나씩 본다 |
| 25-RC10 · 28-RC12 | 149 · 209 의 `(C1)`, 174 의 `(AC9)`, 1504 · 1519 의 「spec §…」, 1505 · 1695 의 `(AC15)` 를 빼거나 한 줄로 푼다 |
| 05-RC20 | 들고 있으라는 값 여섯 가운데 뒤에서 쓰는 셋만 남긴다. 어느 셋인지는 `grep -n` 으로 이름마다 뒤의 쓰임을 세어 정한다 |
| 26-RC32 | 진입 표 넷째 행의 알릴 내용에 정책 설정과는 무관하다는 사실을 더한다 |
| PR 1 의 미룸 | 「지금 브랜치」 를 `branch` 로 보내는 문장 뒤에, 커밋 안 된 변경이 있으면 그것이 빠진다는 사실을 함께 알린다고 더한다 |

- [ ] **Step 3: 남은 번호를 읽는다.** `grep -nE 'Law [0-9]|\((AC|C|P|E)[0-9]+|§|\bR[1-6]\b' SKILL`. 남아도 되는 것은 준비 단계 P0–P6 · P2b, e2e 걸음 E0–E6, 차등 절차 D0–D8, 색인이 뜻을 적은 V · X · K · R24, 같은 문서 절을 가리키는 `references/e2e.md §6` 이다.
- [ ] **Step 4: 통과를 보고 커밋한다.** `test_v_requirements.sh` · `test_pipeline_verdict_wiring.sh` · `test_one_pipeline_surface.sh` · `shared/tests/test_invocation_surface.sh` · 줄 상한을 보는 테스트(`git grep -ln 'quality-pipeline/SKILL.md' -- '*tests*'` 로 찾는다). 커밋 — `docs(qg): quality-pipeline 의 낡은 번호와 인용을 걷는다`

### Task 8: 레퍼런스 · artifact-critique · agent 의 글 (AC9)

**Files:** `skills/quality-pipeline/references/{differential-test,state-file-format}.md` · `references/e2e.md` · `skills/artifact-critique/SKILL.md` · `agents/*.md` · Test `test_gate_era_prose_absent.sh` · `test_security_reviewer_persona.sh:151` · `test_code_recritic_frontmatter.sh:83`

- [ ] **Step 1: 짝 테스트를 먼저 고친다.**
  - `test_gate_era_prose_absent.sh:42–45` — 「Phase 1」 대신 새 문장. 「always-run code-level security review」 는 계속 문다.
  - `test_security_reviewer_persona.sh:151` — `(P21)` 만 뺀다. 빼돌리는 길이 된다는 까닭은 계속 문다.
  - `test_code_recritic_frontmatter.sh:83` — `(Law 2)` 만 뺀다. 「파일을 고치지 않는다」 는 계속 문다.

  Expected: 셋 모두 FAIL.
- [ ] **Step 2: 글을 고친다.**

| 행 | 자리 | 고칠 것 |
|---|---|---|
| 04-RC15 · 05-RC25 · 18-RC4 · 25-RC2 · 47-RC8 | `security-reviewer.md:3 · 25 · 66 · 67 · 120` | 「보안 각도」 · 「쓰기 도구가 없다」. 번호만 뺀다 |
| 25-RC9 · 04-RC28 | `artifact-critique/SKILL.md:47 · 242 · 342 · 347 · 365 · 480` · `artifact-critic.md:3 · 45` · `artifact-adversarial.md:55` | 「§10」 을 실제 제목(Output)으로, `(AC11)` 을 뺀다 |
| 새 표시 | `artifact-critique/SKILL.md:48 · 426 · 505` · `artifact-critic.md:27` · `code-recritic.md:10` | `Law 2` 를 빼고 뜻을 남긴다. 제목은 「리뷰어는 읽기만 한다」 |
| 26-RC32 | `artifact-critique/SKILL.md` 진입 표 넷째 행 | 과제 7 과 같은 사실 |
| 05-RC12 | `differential-test.md` 의 메모 · 재실행 설명(「실행이 끝날 때까지 같은 메모를 쓴다」 근처) | 한 실행이 여러 번 돌던 때의 말을 「이 실행」 으로 |
| 05-RC19 | 같은 파일 D7 표 머리 · D8 첫 줄 | 표 머리를 「합성기에」 로, 「Stop ·」 을 뺀다 |
| 설계 `## 미룸` | 같은 파일 D6 | `remove` 가 거절한 줄이 있으면 그 줄을 사용자에게 보인다고 한 문장 더한다 |
| 05-RC6 | `state-file-format.md` 생명주기 1 · 3 과 머리 | 「끝난 실행이면 새로 만들고, 아니면 두고 실행 파일만 지운다」 로 |
| 05-RC7 · 04-RC16 | 같은 파일 `## 게시` | 올 수 있는 줄에 `failed: <사유>` 를 더한다 |
| 04-RC31 | `references/e2e.md:48` | 「위」 를 「아래」 로 |

- [ ] **Step 3: evals 를 본다.** `git grep -lE 'security-reviewer|code-recritic|artifact-critic|artifact-critique' tests/evals` 에 걸리면 `docs/plugin-authoring.md` 대로 한다. 계획을 쓸 때는 0건이었다.
- [ ] **Step 4: 통과를 보고 커밋한다.** 위 테스트 셋 · `test_artifact_critic_frontmatter.sh` · `test_artifact_adversarial_frontmatter.sh` · `test_critiquing_artifacts_skill.sh` · `test_differential_procedure.sh` · `shared/tests/test_agent_input_slots.sh`. 사본에서 보안 리뷰어의 tools 에 `Bash` 를 더해 `test_security_reviewer_persona.sh` 가 실패하는지 다시 본다. 커밋 — `docs(qg): 레퍼런스와 agent 의 낡은 번호와 단계 이름을 걷는다`

### Task 9: README · 의존 표 · 소개 글 (AC9 · AC12)

**Files:** `README.md` · `dependencies.md` · `.claude-plugin/plugin.json`(소개 글만) · 레포 루트의 `README.md` · `.claude-plugin/marketplace.json` · `shared/tests/test_charter_citations.sh`

- [ ] **Step 1: 소개 글을 바꾼다(04-RC19).** `test_charter_citations.sh` 의 `QG_DESC` 를 먼저 고친다. 바꿀 글은 「runs the tests whose behavior changed」 → 「runs the tests your change affects」 하나다. Run → FAIL. `plugin.json` · `marketplace.json` · 루트 README 의 표를 같은 글자로, qg README 3행의 「동작이 바뀐 테스트」 는 「변경에 영향받는 테스트」 로. Run → PASS.
- [ ] **Step 2: 원칙 절을 다시 쓴다.** 제목 `## Principles Instantiated` 는 둔다. 본문은 「지키는 규칙과 지키는 장치」 목록이다. 한 줄에 규칙 하나, 그것을 지키는 스크립트 · agent · 테스트. 아래는 뜻을 줄이지 않고 반드시 남긴다.
  - 리뷰어는 쓰기 도구가 없고 qg 는 코드를 고치지 않는다. codex 는 버릴 복사본에만 쓴다.
  - 리뷰받는 글은 데이터이고 지시로 따르지 않는다. 칸에는 경로로 싣고 끝 값을 견준다.
  - 비밀값은 묻지 않고, 게시는 한 스크립트가 모든 통제를 쥔다(통제의 차례와 이미지 · HTML 태그를 막는 까닭 포함).
  - 확인하지 못한 것은 `not-certified` 로 드러난다. 판정 인자는 기계가 낸 줄 그대로다.
  - 게시마다 묻지 않으며 끄는 길은 `DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1` 이다. 알려진 꼴만 잡는다는 남는 위험.

  함께 끝나는 행: 04-RC1 · 25-RC11 · 04-RC2 · 25-RC12 · 34-RC12 · 31-RC22 · 47-RC5 · 04-RC12 · 04-RC13 · 04-RC29 · 04-RC30. 과제 13 이 지울 테스트를 이름으로 부르지 않는다. 옛 절의 줄마다 새 자리 또는 뺀 까닭을 결과 파일에 표로 적는다.
- [ ] **Step 3: 나머지 행을 고친다.**

| 행 | 고칠 것 |
|---|---|
| 04-RC10 · 04-RC11 · 15-RC10 | 파일 트리를 폴더마다 한 줄로. codex 변환기의 출력 이름 괄호도 함께 없어진다 |
| 04-RC3 | 세션 폴더 글 넷(127 · 373 · 581 · 604 근처)을 05-RC6 과 같은 말로 |
| 04-RC5 · 07-RC9 · 29-RC1 | 정리 진단은 stdout 으로 |
| 04-RC7 · 29-RC13 | 「source-of-truth 인벤토리」 대신 변수마다 자세한 동작이라고 적고 정본 `switches.md` 를 가리킨다 |
| 29-RC2 · 30-RC6 · 47-RC2 · 51-RC2 | 470행과 517행을 잰 범위(헤드리스 실행 · 2.1.303)를 적은 한 문장으로 맞춘다 |
| 04-RC22 | 142행을 한국어로, 「리뷰할 diff 가 있는 실행마다」 로 |
| 04-RC23 | 리더가 Opus 이고 표가 Fable 인 경우로 좁힌다 |
| 30-RC2 | 오케스트레이션이 skill 에 있는 까닭을 「리더 세션이 차례와 판정을 쥔다」 로 |
| 07-RC22 | `discover-spec.sh` 의 `--base` 는 테스트용 |
| 36-RC7 의 README 몫 | `review-i<N>` 을 `review-i1` 로 |
| 남은 번호 | 110 · 184 · 192 · 242 · 580 · 605 · 608행의 판 · 원칙 · 요구 번호 |

- [ ] **Step 4: 의존 표(04-RC17 · 04-RC18).** `dependencies.md` 에 codex · curl · pgrep/ps · 브라우저 MCP 의 선택 의존 행을 더한다. 없을 때의 동작은 그 도구를 쓰는 스크립트에서 읽어 적는다. python 행은 사전 검사가 먼저 끊는다고 README 와 같은 말로.
- [ ] **Step 5: 통과를 보고 커밋 둘로 나눈다.** `git grep -l 'quality-gates/README.md\|dependencies.md\|marketplace.json' -- '*tests*'` 로 찾은 테스트. 소개 글은 `docs: quality-gates 소개 글이 실제로 돌리는 테스트를 말한다`, 나머지는 `docs(qg): README 를 지금 동작에 맞춘다`

### Task 10: 지나치던 테스트가 잡게 한다 (AC10)

**Files:** Test 만. 저마다 고장을 사본에 심어 고치기 전에는 통과하고 고친 뒤에는 실패하는 것을 보고, 결과 파일에 한 줄씩 적는다(PR 본문에 싣는다).

| 행 | 테스트 | 고침 | 심을 고장 |
|---|---|---|---|
| 17-RC1 | `test_plain_readme.sh` · `test_plain_field_path.sh` · `test_plain_qg_templates.sh` · `test_plain_synth_output.sh` | `--emit-scanned` 가 본문의 경로 변수에서 목록을 낸다. 경로 변수를 한 배열로 모으고 본문과 이 갈래가 같은 배열을 쓴다. `test_plain_readme.sh` 의 선언에 `plugins/quality-gates/scripts/review-diff.sh` 를 더한다 | 배열에 선언에 없는 파일을 더하면 선언을 견주는 락이 실패한다 |
| 17-RC2 | `test_no_secret_prompts.py` | 대상에 `agents/*.md` 와 `skills/*/SKILL.md`. 없는 파일은 실패. 한국어 꼴(비밀값 낱말 뒤 60자 안에 「입력」 · 「붙여」 · 「알려 달라」 · 「적어 달라」)과 부정(「묻지 않는다」 · 「받지 않는다」)을 더한다 | SKILL 에 「API_KEY 를 입력해 달라고 묻는다」, agent 에 「ask the user for the API_KEY」. 심은 글을 잡는 케이스도 파일 안에 둔다 |
| 18-RC11 | `test_skill_codex_skip_prose.sh:31` | `[^\n]*` 를 `.*` 로. 심은 문장을 잡는 케이스를 둔다 | 「Codex skipped: running in kill_switch」 |
| 18-RC13 | `test_runner_adapters.sh` 의 `case_adapter_count_claims_match` | 파일마다 줄바꿈을 빈칸으로 펴서 견준다 | `differential-test.md:180–181` 의 10 을 9 로 |
| 17-RC21 | `test_a20_tool_agnostic_scope.py:298` | `commands` 를 `references` 로. `hooks` 는 둔다 | 그 테스트가 금지하는 낱말을 `references/e2e.md` 에 |
| 31-RC42 | `test_heredoc_nonce.sh:88` · `test_slot_files.sh:624` | 끝 표지를 글자 그대로 견준다(`lines[k] == word`) · 정규식이 `\$RD/` 와 `\$\{RD\}/` 를 다 본다 | 끝 표지 앞에 빈칸 · 본문에 `${RD}/findings.yaml` |
| 46-RC11 | `test_runner_adapters.sh` · `test_run_test_selection.sh` 의 `_OWN_TMP` | trap 이 지우기 전에, 대상 스크립트가 만드는 이름(`mktemp` 틀을 스크립트에서 읽는다)이 남았는지 보고 있으면 이름을 내고 실패로 끝낸다 | 대상 스크립트의 정리 줄을 뺀다 |
| 17-RC19 | `tests/lib/codex_observation.sh:13` | `OBS_REPO` 의 기본값에 한 칸을 더하고 개수와 줄 번호를 뺀다 | 값을 넣지 않고 불러 `$OBS_REPO/plugins` 가 있는지 본다 |

- [ ] **Step 1: 행마다 고장을 심어 지금 통과하는 것을 본다.** 이미 실패하는 행은 결과 파일에 적고 고치지 않는다.
- [ ] **Step 2: 고치고, 같은 고장에서 실패하고 고장이 없으면 통과하는 것을 본다.** 17-RC2 를 고친 뒤 지금 글에서 걸리는 자리가 있으면 글이 정말 비밀값을 묻는지 읽는다. 묻는 글이면 멈춰 보고한다.
- [ ] **Step 3: 커밋한다.** `test(qg): 고장을 지나치던 테스트가 잡게 한다`

### Task 11: 빠진 케이스와 옮길 확인 (AC10 · AC11)

**Files:** Test 만.

- [ ] **Step 1: 빠진 케이스를 더한다.** 저마다 고장을 심어 실패를 본다.

| 행 | 자리 | 케이스 | 심을 고장 |
|---|---|---|---|
| 41-RC7 | `test_compute_test_scope_candidates.sh` | `foo_test.py` 가 `foo.py` 에, `bar.spec.ts` 가 `bar.ts` 에 이어지고, 선언이 31행에 있으면 이어지지 않는다 | 스크립트의 이름 규칙 하나씩 · 머리 30줄 제한을 없앤다 |
| 46-RC9 | `test_run_test_selection.sh` | 가짜 러너가 받은 `TMPDIR` 을 적게 하고, 준비 단계의 임시 폴더가 아니라 부른 쪽의 값인지 본다 | 준비 단계의 `TMPDIR` 을 러너로 넘긴다 |
| 46-RC17 | `test_entry_safety_e1_e6.sh` 의 E6 | 브랜치 둘을 합치는 `topic-head` 에서도 심은 훅이 하나도 돌지 않는다. 뒤에 git 을 직접 불러 훅이 도는 양의 짝 | 합치는 명령에서 훅 끄기를 뺀다 |

- [ ] **Step 2: 지울 테스트의 고유한 확인을 옮긴다.** 옮긴 뒤 같은 고장을 옮긴 자리가 잡는지 한 번 본다.

| 옮기는 것 | 받는 곳 | 심을 고장 |
|---|---|---|
| `test_guards_declaration_mapping.sh` 의 확장자 넷(`.py` · `.sh` · `agents/*.md` · `SKILL.md`)과 탭으로 나눈 선언 | `test_compute_test_scope_candidates.sh` | 선언을 빈칸으로만 나누게 한다 |
| `test_discover_spec_keys.sh` 의 칸 집합(`intent_file` · `intent_note` · `intent_source` · `specs`)과 `spec_path` 부재 | `test_discover_spec.sh` | 스크립트가 `spec_path:` 줄을 더 낸다 |
| `case_detached` 의 `merge_base: -` · `degraded: yes` | `test_resolve_baseline.sh` 의 `case_reasons` | 떨어진 HEAD 에서 `degraded: no` 를 낸다 |

- [ ] **Step 3: 커밋한다.** `test(qg): 빠진 케이스를 더하고 지울 테스트의 확인을 옮긴다`

### Task 12: 설명만 낡은 테스트 (AC9 의 뜻 · AC12)

**Files:** Test 만. 재는 것은 바꾸지 않는다. 다른 것은 표에 적은 셋(17-RC27 · 17-RC31 · 36-RC16)뿐이다.

| 행 | 자리 | 고칠 것 |
|---|---|---|
| 07-RC3 의 테스트 쪽 · 17-RC9 | `test_codex_dispatch_invariant.sh:2` · `harness/test_skill_orchestration_behavior.sh:315` | 없는 Tier · 「Review gate」 대신 지금 단계 이름 |
| 17-RC8 | `test_codex_result_banner.sh:28` | 지금 제목으로 |
| 17-RC10 | `test_gate_era_prose_absent.sh:8` · `test_one_pipeline_surface.sh:48` | 경계의 까닭으로 든 없는 줄을 뺀다. 낱말은 한쪽에 모으지 않는다 — 소문자 `runtime gate` 를 SKILL 에 심으면 뒤의 파일만 잡는다 |
| 17-RC20 | `lib/reconstruct-skill.sh:95` | 실측값과 예를 빼고 규칙만 |
| 17-RC22 | `test_agent_frontmatter_keys.sh:453` · `test_agent_tools_lock_mutation.sh:94 · 162 · 192` | agent 수와 「도구 목록이 빈 agent」 를 뺀다 |
| 17-RC27 | `test_critiquing_artifacts_skill.sh` | `git mv` 로 `test_artifact_critique_skill.sh`. 이 이름을 부르는 곳도 |
| 17-RC31 | `test_agent_color.sh` · `test_artifact_adversarial_frontmatter.sh` · `test_artifact_critic_frontmatter.sh` · `test_artifact_path_auth.sh` · `test_classify_artifact_target.sh` · `test_artifact_critique_skill.sh` · `test_skill_codex_skip_prose.sh` · `test_synthesize_promoted_findings.sh` | 머리에 `cd "$(dirname "$0")/../../.."` 를 두고 실패하면 멈춘다. `cd / && bash <절대 경로>` 가 통과하는지 본다. 지금은 여덟 모두 실패한다 |
| 36-RC16 | `test_agent_color.sh` | 색을 `awk '{print $2}'` 둘째 낱말이 아니라 줄 전체로 견준다. `color: red blue` 를 심어 실패를 본다 |
| 17-RC30 | `test_agent_color.sh` 머리 | 지난 작업 번호를 뺀다 |
| 17-RC33 | `test_e2e_docs.sh:77` 근처 | 없는 갈래(「리뷰·테스트부터 다시 · Retry」)를 뺀다 |
| 18-RC5 | `test_synthesize_disposition.sh:98` | 출력 자리는 하나 |
| 18-RC6 | `test_synthesize_recritic.sh:8 · 636` | 지금 쓰는 길로 |
| 18-RC17 | `test_verdict_vocabulary.sh:51 · 83` | 몇 줄로 줄이고 개인 컴퓨터의 경로를 뺀다 |
| 18-RC18 | `test_qg_gc.py:125` | 지금 보호하는 것 |
| 18-RC20 | `test_skill_drop_notice_consumed.sh` 머리 | 본문과 같은 말로 |
| 18-RC25 | `test_synthesize_promoted_findings.sh:2` | 머리를 다시 쓰고 빈 케이스 설명 셋을 지운다 |
| 18-RC26 | `test_synthesize_artifact_findings.sh:357` · `test_synthesize_findings_adjudication.py:49 · 61` | 줄 번호 대신 함수 이름 |
| 18-RC27 | `test_recritic_code_profile.sh:4` | 120여 줄을 무엇을 재는지 몇 줄로 |
| 18-RC30 | `test_v_requirements.sh:2` | V3 · V8 이 사는 파일을 적는다 |
| 18-RC32 | `test_publish_surface_removed.sh:6` · `test_review_scope_composition.sh:279` | `commands` 층을 전제하는 말과 경로를 뺀다. `test_worktree.sh` 에는 이미 없다 |
| 26-RC6 | `test_gh_repo.sh:3` | 「만」 을 빼고 짝을 가리킨다 |
| 41-RC12 | `test_detect_codex.sh:19` | 제목에서 「safe version」 을 뺀다. 이 줄만 고친다(E5 가 다른 케이스를 고친다) |
| 17-RC11 · 02-RC22 · 알림-1 | `test_law2_prose.sh:6 · 75` | 없는 폴더를 근거로 든 머리를 고친다 |
| 18-RC15 | `test_setup_qg.sh` · `test_removed_plan_arg.sh` 머리 | 지울 케이스를 말하지 않게 |
| 새-1 | `test_plain_qg_templates.sh:4 · 44` | 범위 알림은 알릴 내용이라고 |

- [ ] **Step 1: 고치고 고친 테스트를 하나씩 돌린다.** Expected: 모두 rc 0, `Total` 은 고치기 전과 같다.
- [ ] **Step 2: 커밋한다.** `test(qg): 테스트의 낡은 설명을 고치고 레포 루트 밖에서도 돌게 한다`

### Task 13: 아무것도 지키지 않는 테스트를 지운다 (AC11)

**Files:** 아래 표 · `docs/removed-tests.md` · `README.md:447`

표는 설계의 「지우고 합치는 테스트」 이고 2026-12-25 에 승인받았다. 그 뒤 달라진 것은 사용자의 답을 받은 뒤에 지운다. 과제 4 · 6 에서 코드와 함께 없어진 확인도 이 과제가 기록한다.

- [ ] **Step 1: 부르는 곳을 찾는다.** 파일 이름마다 Global Constraints 의 명령. `# guards:` 선언과 README · 주석도 본다.
- [ ] **Step 2: 파일을 지운다.** README 447행에서 `test_discover_spec_keys.sh` 를 뺀다.

| 행 | 지우는 파일 |
|---|---|
| 18-RC12 | `test_skill_bash_allowlist_narrow.sh` |
| 18-RC3 | `test_qg_false_clean_floor.sh` |
| 18-RC14 | `test_readme_scope_reconcile.sh` |
| 17-RC30 | `test_precheck_retired.sh` |
| 17-RC18 | `test_codex_backward_compat.sh` · `codex-blessed-red.txt` |
| 17-RC24 | `test_guards_declaration_mapping.sh`(과제 11 이 옮긴 뒤) |
| 17-RC25 | `test_discover_spec_keys.sh`(과제 11 이 옮긴 뒤) |
| 18-RC28 | `test_secret_scan_fp.py`(과제 3 이 옮긴 뒤) |
| 17-RC5 · 18-RC8 | `fixtures/baseline_capture_README.md` |
| 17-RC6 · 18-RC10 | `fixtures/security-reviewer/` |
| 07-RC33 · 17-RC3 · 17-RC4 · 18-RC7 · 30-RC14 · 47-RC1 · 51-RC1 | `e2e-scenarios.md` |

- [ ] **Step 3: 케이스를 지운다.**

| 행 | 파일 | 지우는 것 |
|---|---|---|
| 17-RC6 · 18-RC10 | `test_security_reviewer_behavior.py` | `test_v10_fixture_schema_has_no_confidence` |
| 17-RC17 | `harness/test_skill_orchestration_behavior.sh` | 없앤 이름 여덟의 부재만 보는 단언(「removed routing surface absent」 · 「removed variable/switch absent」 등 353 · 364 · 400 · 433행 자리) |
| 17-RC11 · 02-RC22 · 알림-1 | `test_law2_prose.sh` | CLAUDE.md 를 보는 AC1 |
| 18-RC15 | `test_setup_qg.sh` | 34–36 · 41행과 Case 3 |
| 18-RC15 | `test_removed_plan_arg.sh` | 24 · 25행(「Plan file:」 · 「계획 파일」). 26행은 남긴다 |
| 18-RC23 | `test_seal_no_side_effects.sh` | `case_no_index_in_tree` 와 그 호출 · 주석의 이름 |
| 18-RC29 | `test_resolve_baseline.sh` | `case_detached` · `case_no_base` · `case_total` |
| 18-RC19 | `test_qg_gc.py` | `test_lock_contention_silent_exit` |
| 18-RC22 | `test_verdict_vocabulary.sh` | `case_synth_ac4_suggestion_only_is_clean` · `case_synth_ac5_one_important_is_defect` · `case_synth_lost_findings_is_not_certified` |
| 18-RC21 | `test_security_reviewer_persona.sh` | 62 · 140행. 54 · 63 · 141행은 남긴다 |
| 18-RC20 | `test_skill_drop_notice_consumed.sh` | b1 · d3. c · d5 는 남긴다 |

- [ ] **Step 4: 기록한다.** 지운 것마다 `docs/removed-tests.md` 끝에 한 줄. 과제 4 · 6 의 것도 넣는다. 「지금 지키는 것」 은 물음 파일의 표에 적은 것이다. PR 번호는 비워 두지 않고 `PR #<번호>` 로 두었다가 리더가 PR 을 열 때 채운다.
- [ ] **Step 5: 남은 것을 돌린다.** 줄인 파일 전부 · `shared/tests/test_guards_coverage*`(`git grep -l '# guards:' shared/tests` 로 찾는다) · `shared/tests/test_shell_tests_executable.sh`. 사본에서 `scripts/gc_common.py` 의 잠금 줄을 `None` 으로 바꿔 `test_e_root_dir_lock_held_elsewhere_gc_yields_silently` 가 실패하는지 한 번 더 본다.
- [ ] **Step 6: 커밋한다.** `test(qg): 아무것도 지키지 않거나 겹치는 테스트를 지운다` — 지우기와 기록만 든 커밋이다.

### Task 14: 마지막 확인 (AC9 – AC12)

**Files:** `CHANGELOG.md`

- [ ] **Step 1: CHANGELOG 를 적는다.** quality-gates `Unreleased` 에 쓰는 사람에게 달라지는 것만: 표시 많은 긴 줄에서 게시 전 검사가 오래 걸리지 않음 · 라운드 상한 0 은 1 · 지우지 못한 리뷰 트리와 깨진 겹침 기록을 사실대로 알림 · 「지금 브랜치」 로 말하면 커밋 안 된 변경이 빠진다는 알림. 지운 옵션(`publish-comment.sh --base` 등)은 한 줄로. 커밋 — `docs(changelog): 품질 게이트 정비 둘째 PR 의 변화를 적는다`
- [ ] **Step 2: AC9 를 기계로 본다.** 두 SKILL · 레퍼런스 · agent · README 에 과제 5 와 7 의 검색을 돌려 남은 줄을 하나씩 읽는다. 공용 파일의 링크는 뺀다. 「두는 것」 이 남아 있는지도 본다.
- [ ] **Step 3: PR 1 의 것을 되돌리지 않았는지 돌려 본다.** 앞 과제에서 마지막 고침 뒤에 이미 돌린 것은 다시 돌리지 않는다. AC1 `test_plain_qg_templates.sh` · AC2 `test_v1_verdict_line.sh` 와 `test_verdict_no_reread.sh` · AC3 `test_qg_worktree_helper.sh` · AC4 `test_secret_scan.py` · AC5 `test_run_tmp_cleanup.sh` · AC6 `test_setup_qg.sh` 와 `test_e2e_state.sh` 와 `test_with_suite_lock.sh` · AC7 `shared/tests/test_switch_tables.sh` · AC8 `test_artifact_slots.sh`. Expected: 모두 rc 0.
- [ ] **Step 4: AC12 를 적는다.** 처분표에서 끝 칸이 `PR 2` 인 행을 모두 뽑아 결과 파일에 「행 — 커밋 해시」 또는 「행 — 닫음(까닭)」 으로 한 줄씩 적는다. 빠진 행이 없어야 한다. 처분표는 리더가 고친다.
- [ ] **Step 5: 마지막 전체 리뷰를 받는다.** 리뷰어에게 설계문서의 AC 목록을 함께 싣고 아래를 물어, git 이 추적하지 않는 파일에 보고를 받는다.
  - AC 마다 한 줄, `AC1: 구현됨 — 근거` 꼴(구현됨 · 미룸 · 빠짐). AC1–AC8 은 PR 1(#567)에서 끝났으므로 이 PR 이 되돌리지 않았는지를 본다.
  - 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는가.
  - 과제 사이: 지운 테스트의 확인이 적힌 자리에 정말 있는가 · 과제 4 가 지운 인자를 과제 6 의 펜스가 부르지 않는가 · 글에서 번호를 빼며 규칙이 약해진 문장이 없는가.
- [ ] **Step 6: 미룸을 올린다.** 미룸 · 빠짐 · 리뷰 후속은 설계문서의 `## 미룸` 표에 올릴 글로 리더에게 보낸다. 담당자가 설계문서를 직접 고치지 않는다.
- [ ] **Step 7: 구현 대조를 돌린다.** PR 을 만들기 전에 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md <Step 5 의 보고 파일>` 을 돌리고, 경고를 그대로 리더에게 보내 사용자에게 보이게 한다.
- [ ] **Step 8: 넘긴다.** 전체 테스트 · qg 리뷰 · PR 은 리더가 한다. 보고에 적는다: 판을 올릴 플러그인은 둘(quality-gates · spec-distill)이다 · PR 본문에 승인받은 지움 표와 과제 10 · 11 의 고장 목록을 싣는다 · 알릴 곳은 E6(31-RC77 의 한 자리는 #557 로 이미 끝났다)과 skill 크기 줄이기 로드맵(두 SKILL 의 글이 끝났다)이다.

## AC 와 과제

| AC | 이 PR 에서 |
|---|---|
| AC1 | PR 1(#567)에서 끝났다. 과제 7 이 같은 문단의 번호를 걷고 「지금 브랜치」 알림을 더하므로 범위 알림의 뜻이 그대로인지 본다 |
| AC2 | PR 1 에서 끝났다. 과제 4 · 6 이 `verdict.py` 와 판정 펜스를 다시 만지므로 「안 잼」 이 그대로인지 테스트로 본다 |
| AC3 | PR 1 에서 끝났고, 과제 2 가 남은 구멍(읽기 실패)을 막는다 |
| AC4 | PR 1 에서 끝났다. 과제 3 이 판정을 바꾸지 않는 것을 옛 판과 견줘 본다 |
| AC5 | PR 1 에서 끝났다. 이 PR 은 메모와 실행 임시 폴더의 코드를 고치지 않는다. 확인은 과제 14 Step 3 |
| AC6 | PR 1 에서 끝났다. 과제 6 Step 6 이 겹침 기록의 깨진 첫 줄을 더한다 |
| AC7 | PR 1 에서 끝났다. 이 PR 은 `switches.md` 의 은퇴 행을 고치지 않는다 |
| AC8 | PR 1 에서 끝났다. 과제 8 은 문서 비평 SKILL 의 글만 고친다 |
| AC9 | 과제 5 · 7 · 8 · 9, 확인은 과제 14 Step 2 |
| AC10 | 과제 10 · 11 과 각 과제의 고장 심기 |
| AC11 | 과제 4 · 6 · 13 |
| AC12 | 「이미 끝나 닫는 행」 표와 과제 14 Step 4 |

# E3 발견 처분표 — project-init 제거

기준은 2026-12-26 의 `main`(`ca0f1c943`)이다. 조사 발견 46건과, 재확인 때 새로 본 4건(새-1 · 새-2 · 새-3 · 새-4)을 싣는다. 뿌리가 같은 발견은 한 행에 묶었다. 설계는 `docs/superpowers/specs/2026-12-24-remove-project-init-design.md` 다.

- 처분(46건): 지움 24 · 고침 13 · 이유 적고 닫음 9 · 넘김 0. 닫은 9건 가운데 3건은 이미 고쳐졌다(#515 가 둘 · #527 이 하나). 새로 본 4건은 고침 3 · 넘김 1 이다.
- PR 은 하나다(사용자 2026-12-25). 「PR 1」 은 그 PR 이고, 연 뒤에 이 칸을 PR 번호로 바꾼다. 이 표가 E9 에 넘기는 처분 기록이다.
- 고치기 직전에 자리를 다시 본다. 줄 번호는 위 커밋의 것이다. 처분이 달라지면 이 표를 같은 PR 에서 고친다.
- `P` 는 `plugins/project-init` 이다.

## 가. 플러그인 안 — 24건

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 03-RC1 | 훅이 권하는 새 브랜치 이름도 규칙에 어긋난다 | P/hooks/post-tool-use.py:543 | 지움 | 플러그인과 함께 없어진다. 앞선 RC13 도 이것으로 닫는다 | PR 1 |
| 03-RC2 | 커밋 알림을 모델에게 보내지 않는 이유가 사실이 아니다 | P/hooks/post-tool-use.py:589 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC3 | `git commit -m` 꼴이 아니면 커밋 글을 보지 않는다 | P/hooks/post-tool-use.py:53 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC4 | release 브랜치 이름을 묻고 답을 쓰지 않는다 | P/skills/project-init/SKILL.md:128 | 지움 | 플러그인과 함께 없어진다. 질문을 남기기로 한 앞선 결정(49-RC2)도 대상이 사라진다 | PR 1 |
| 53-RC7 | 제목 번호를 걷으면 이 테스트가 깨진다 | P/tests/test_command_contract.py:337 · 470 · 497 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 30-RC9 | 훅이 실패한 호출 뒤에도 도는 것처럼 적었다 | P/README.md:113 언저리 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC12 | 레포에 없는 Law 1 · 3 에 기대 설명한다 | P/README.md 「Principles Instantiated」 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC13 | 진입 skill 의 사실이 훅 설명 아래에 있다 | P/README.md:117 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC7 | 폴더 그림에 네 항목이 빠졌다 | P/README.md | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC8 · 30-RC8 | 다른 플러그인이 하지 않는 일을 한다고 적었다 | P/README.md:106 | 지움 | 플러그인과 함께 없어진다. `docs/git-workflow/pr-process.md:95` 는 같은 말을 하지 않아 고칠 것이 없다 | PR 1 |
| 30-RC15 | 훅을 모두 끄는 설정의 예외를 적지 않았다 | P/README.md:98 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 30-RC10 | 훅 명령의 경로에 따옴표가 없다 | P/hooks/hooks.json(두 곳) | 지움 | 플러그인과 함께 없어진다. 봐주던 예외는 새-4 | PR 1 |
| 02-RC26 | 주석의 줄 번호가 틀렸다(33 → 53) | P/hooks/post-tool-use.py:588 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC15 | `get_branch_pattern` 을 테스트만 부른다 | P/hooks/post-tool-use.py:306 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC11 · 25-RC8 | 없어진 훅의 규칙과 옛 설계 번호를 가리킨다 | P/skills/project-init/SKILL.md:78–285 의 15곳 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC18 | 첫 문장이 기본 결과물(AGENTS.md)을 말하지 않는다 | P/skills/project-init/SKILL.md:41 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC9 | 훅이 `Bash` 에서만 돈다고 보고한다 | P/skills/project-init/SKILL.md:304 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 30-RC13 | 지금 Claude Code 에 필요 없는 이유로 파일을 만든다 | P/skills/project-init/SKILL.md:200 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC19 | 같은 줄이 「하이픈만」 과 「dot 도」 를 함께 말한다 | P/templates/git-flow/branch-strategy.md:35 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC17 | 「이 플러그인」 이 무엇인지 알 수 없다 | P/templates/shared/pr-process.md:61 · docs/git-workflow/pr-process.md:81 | 지움 | 틀은 플러그인과 함께 없어진다. 이 레포 문서의 문단은 고친다 — 막는 훅이 없고 강제는 GitHub 설정에서 한다. merge commit 을 막는 권장 줄은 E2 가 이미 뺐다(#539) | PR 1 |
| 03-RC10 | 훅의 검사 수를 이제 없는 이름 꼴로 센다 | P/tests/test_command_contract.py:215 | 지움 | 플러그인과 함께 없어진다 | PR 1 |
| 03-RC16 | spec-distill 의 더 센 테스트와 겹친다 | P/tests/test_no_write_matcher_hooks.sh | 지움 | 플러그인과 함께 없어진다. 레포 전체를 보는 테스트가 남는다 | PR 1 |

## 나. 공용 파일 — 22건

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 28-RC9 | 옛 설계의 절을 기준으로 든다 | shared/entry/check_invocation_surface.py:2 · 339 | 고침 | 기준은 이 파일의 상수이고 설계는 유래라고 적는다 | PR 1 |
| 24-RC6 | `claude plugin validate --strict` 를 quality-gates 에 돌리지 않는다 | shared/tests/test_invocation_surface.sh:502 | 고침 | 목록을 spec-distill · quality-gates 로 바꾼다 | PR 1 |
| 02-RC21 · 15-RC13 · 25-RC25 · 28-RC10 · 31-RC23 · 53-RC11 · 01-RC13 | 없는 폴더 `docs/philosophy/` 를 검사 대상에 두고 테스트가 그것을 지킨다 | shared/entry/check_invocation_surface.py:79 · shared/tests/test_invocation_surface.sh:171–172 | 고침 | 접두를 빼고 그 케이스를 지운다. `docs/testing.md` 를 검사 대상에 더하지 않는다(새 검사). E5 의 둘째 PR 도 같은 두 곳을 지운다 — 먼저 머지되면 그 PR 번호를 적는다 | PR 1 |
| 18-RC31 | 훅을 돌린다고 적었지만 `verdict.py` 를 돌린다 | plugins/quality-gates/tests/test_utf8_explicit.py:31 · 37 · 105 · 115 | 고침 | 설명을 `verdict.py` 기준으로 고친다. `import json` 과 project-init 경로를 뺀다 | PR 1 |
| 21-RC8 | 없는 CLAUDE.md 문구를 인용하고, CHANGELOG 의 낱말이 있어야 통과한다 | plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh:42 · 130 | 고침 | 인용을 빼고 이유만 남긴다. CHANGELOG 확인은 지운다 | PR 1 |
| 23-RC16 | 없는 훅을 지금 있는 것처럼 적었다 | shared/tests/fixtures/seamprobe/MEASUREMENT.md:24 · hookprobe/MEASUREMENT.md:4 | 고침 | 「측정 당시」 를 붙인다 | PR 1 |
| 24-RC27 | 예로 든 줄 번호가 밀렸다(`review-diff.sh:388`) | shared/tests/test_python_floor.sh:121 | 고침 | 줄 번호를 뺀다 | PR 1 |
| 02-RC6 · 03-RC14 | Python 이 없다는 안내가 나갈 자리가 없다 | shared/python/devbrew-python.sh:109–121 | 닫음 | 이미 고쳐짐(#515) — 두 플러그인에 `SessionStart` 훅이 생겼다. `DEVBREW_PYTHON_IGNORED` 는 다음 행과 같다 | 없음 |
| 15-RC16 · 29-RC11 | `DEVBREW_PYTHON_IGNORED` 를 읽는 코드가 없다 | shared/python/devbrew-python.sh:48 · 59 · 60 | 닫음 | 승인된 설계(2026-12-09, Ruling 9)가 그 확인을 남기기로 했고 주석이 사실대로 적는다. 알림을 더하는 것은 새 기능이다 | 없음 |
| 23-RC17 | hookprobe · seamprobe 를 돌리는 테스트가 없다 | shared/tests/fixtures/hookprobe/ · seamprobe/ | 닫음 | 손으로 재는 도구다. 쓰기 도구 테스트가 두 파일을 읽는다 | 없음 |
| 24-RC30 | 진입 skill 목록을 네 테스트가 따로 적는다 | shared/tests/test_entry_dep_needs.sh 등 넷 | 닫음 | 표마다 기대값이 다르다. 한곳에서 뽑으면 틀린 값을 함께 따라간다 | 없음 |
| 29-RC14 | 코드가 새로 읽는 `DEVBREW_*` 를 문서와 견주지 않는다 | shared/tests/test_switch_tables.sh | 닫음 | 새 검사는 만들지 않기로 했다 | 없음 |
| 50-RC11 | 끄기 변수 표에 행을 더하면 이 테스트의 기대값도 고쳐야 한다 | shared/tests/test_switch_tables.sh:103 언저리 | 닫음 | 결함이 아니라 29-RC6 을 고칠 때의 주의다. E6 에 알린다 | 없음 |
| 16-RC7 | 맞는 틀이 0개라 단언이 한 번도 돌지 않는다 | tools/plain-language/test_measure_output.py | 닫음 | 이미 고쳐짐(#527) — 그 케이스를 지웠다. 이 에픽은 `tools/plain-language/` 를 고치지 않는다 | #527 |

## 다. 새로 본 것 — 4건

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 새-1 | 플러그인을 지우고 이 줄을 남기면 `test_charter_citations.sh` 가 깨진다 | CLAUDE.md:18 | 고침 | 줄을 지운다 | PR 1 |
| 새-2 | 훅이 없으면 조용히 건너뛰는 테스트가 있어, 제거 뒤에는 늘 건너뛴다 | plugins/spec-distill/tests/test_conductor_branch.py:202 | 넘김 | E7 이 지운다 | E7 |
| 새-3 | project-init 의 테스트 둘이 이 레포의 브랜치 규칙 문서도 지킨다 | P/tests/test_branch_strategy_rebase_clause.sh 끝 · test_post_tool_use.py:770–838 | 고침 | rebase 금지 문장의 확인만 `test_governance_no_capability_caps.sh` 로 옮긴다. 사본에서 옮겨 통과와 실패를 모두 봤다. 나머지는 받아들임 | PR 1 |
| 새-4 | 따옴표 없는 훅 경로를 봐주는 예외 둘이 이유를 잃는다 | shared/tests/test_invocation_surface.sh:414–419 · test_python_floor.sh:533 | 고침 | 예외를 걷는다. 「설명 없는 실패」 의 조건과 그 글을 기대하는 단언(436행)도 맞춘다. 사본에서 두 테스트가 통과했고, 따옴표를 뺀 사본에서는 둘 다 실패했다 | PR 1 |

## 라. 다른 에픽의 표에 있고 project-init 에 걸린 것

위 수에는 들지 않는다. 처분은 그 에픽의 표가 적는다.

| 번호 | 있는 표 | 여기서 되는 것 |
|---|---|---|
| 02-RC24 | E2 | 저술 가이드의 project-init 본보기 줄을 통째로 지워 끝난다 |
| 02-RC14 · 01-RC11 | E2 | 「이 플러그인」 문단은 여기서 고친다. CI 줄은 E2 가 이미 뺐다(#539) |
| 26-RC18 | E5 | `PI` 를 쓰는 곳은 project-init 뿐이라 목록에 더하지 않는다. E5 의 표도 그렇게 적었다 |
| 08-RC7 · 54-RC14 | E6 | spec-distill 의 의존 표에 project-init 행을 더하지 않는다 |

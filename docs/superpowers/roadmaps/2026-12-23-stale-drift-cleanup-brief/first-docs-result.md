# E2 발견 처분표 — 첫 문서와 레포 규칙

기준은 2026-12-24 의 `main`(`24f58c524`)이다. 조사 발견 65건에 재확인 때 찾은 3건(새-1 · 새-2 · 새-3)을 더한 68건이고, 뿌리와 고칠 자리가 같은 발견은 한 행에 묶었다. 설계는 `docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md` 다.

- 처리: 고침 48 · 지움 3 · 이유 적고 닫음 13 · 다른 에픽으로 4.
- 고치기 직전에 자리를 다시 본다. 줄 번호는 위 커밋의 것이다(「L」 은 그 파일의 줄). 처리가 달라지면 이 표를 같은 PR 에서 고친다.
- 「어디서」 의 「#… 뒤」 는 그 PR 이 머지된 뒤에 고친다는 뜻이다. 고친 뒤 그 칸 전체를 고친 PR 의 번호로 바꾼다. 이 표가 E9 에 넘기는 처분 기록이다.

| 번호 | 무엇이 틀렸나 | 자리 | 처리 | 어디서 |
|---|---|---|---|---|
| 02-RC2 · 01-RC12 | 설치 주소가 옛 이름 `Jeongho-K/devbrew`. 지금은 GitHub 이 새 주소로 넘겨 주어(301) 「첫 설치가 실패한다」 는 재현되지 않음 | README.md:15 · 24 | 고침 — 두 자리를 `jeonghok/devbrew` 로 | PR #539 |
| 02-RC1 · 03-RC20 · 29-RC17 | 플러그인 표에 spec-distill 이 없고, 있는 두 행의 설명도 지금 소개 문구와 다름 | README.md:31–34 | 고침 — spec-distill 행을 더하고 qg 설명을 marketplace.json 문구에 맞춤. project-init 행은 E3 몫 | PR #539 |
| 30-RC7 | 등록 길을 Discover 탭으로 안내함. 공식 문서의 길은 `/plugin marketplace add <주소>` 이고 Discover 는 등록된 것을 고르는 탭 | README.md:24 · 27 · 31–34 · 59 | 고침 — L24 를 `/plugin marketplace add jeonghok/devbrew` 로, L27 은 「등록하면 Discover 탭에서 골라 설치한다」 로 | PR #539 |
| 02-RC3 | 없는 폴더 `/external_plugins` 를 들고, 있는 shared · tools · docs 는 빠짐 | README.md:58–59 | 고침 — 그 줄을 지우고 세 폴더를 적음 | PR #539 |
| 02-RC4 | 테스트 명령이 파이썬 모듈 하나짜리뿐. uv 가 없을 때도 「기존 명령으로 바꿔 돈다」 고 하지만, uv 가 필요한 확인(test_grammar_vs_markdown_it.sh 등)은 돌지 못해 전체 테스트에서 실패로 나옴 | README.md:47–54 | 고침 — `bash tools/suite/run-all.sh` 를 먼저 적고 unittest 는 한 모듈용이라고 밝힘. L54 에 「uv 가 필요한 확인은 돌지 못하고 실패로 나온다」 | PR #539 |
| 02-RC5 | 「스킬·커맨드가」 라고 쓰지만 commands/ 폴더가 없음 | README.md:44 | 고침 — 「스킬이」 | PR #539 |
| 31-RC68 | 열린 PR 끼리 판 번호가 겹침(#470) | CLAUDE.md:24 | 다른 에픽으로 — E1 — PR #525 가 이 줄을 바꿔 푼다 | 넘김 |
| 31-RC59 | 원칙이 일꾼에게 내려가는 길이 없음(#445) | CLAUDE.md:7–10 | 다른 에픽으로 — conductor-context-economy 로드맵의 E6 이 맡음 | 넘김 |
| 02-RC10 · 03-RC5 | CLAUDE.md 는 설명을 한국어로 쓰라는데 상세 문서는 영어 명령형을 요구하고 예시도 영어. 실제 커밋은 300개 가운데 299개가 한국어 | docs/git-workflow/commit-conventions.md:17 · 25–35 · 46–48 · 76 · 89–91 · 97–100, pr-process.md:21 · 36 · 37 | 고침 — 규칙을 「한국어, 마침표 없음」 으로, 예시를 한국어로 바꾸고, pr-process 에 제목 · 본문도 한국어라고 적음 | PR #539 |
| 02-RC11 | scope 를 제품 화면(login · checkout)으로 설명하지만 실제로는 플러그인 · 문서 종류 이름을 씀. PR 제목 꼴에는 scope 가 없음(실제 60개 중 57개가 씀) | docs/git-workflow/commit-conventions.md:39, pr-process.md:21 · 36 | 고침 — 실제 쓰는 이름(spec-distill · qg · spec · plan · roadmap)으로 설명하고, 제목 꼴을 `<type>(<scope>): <설명>` 으로 | PR #539 |
| 02-RC12 | 제목 상한 50자인데 300개 가운데 145개가 넘고(최대 93자) 훅도 길이를 보지 않음 | docs/git-workflow/commit-conventions.md:17 | 고침 — 상한과 그 이유 문장을 빼고 「짧게」 만 남김. PR 제목 70자는 거의 지켜지므로(60개 중 2개 넘음) 둠 | PR #539 |
| 02-RC17 | 나쁜 예의 고친 꼴이 다른 내용(add password reset) | docs/git-workflow/commit-conventions.md:99 | 고침 — 예시를 한국어로 바꿀 때 같은 내용으로 맞춤 | PR #539 |
| 02-RC13 | 기본은 merge commit 인데 squash · rebase 표와 merge commit 을 금지하는 설정을 함께 권함 | docs/git-workflow/pr-process.md:43–47 · 67(#525 뒤 43–47 · 89) | 고침 — 표와 linear history 줄을 지우고 「merge commit 으로 합친다」 만 남김 | PR #539 |
| 02-RC15 | PR 본문 틀에 docs/testing.md 가 요구하는 것(테스트할 자리 표 · 평가 요약 줄 · 승인받은 삭제 표)이 없음 | docs/git-workflow/pr-process.md:5–12 · 22–28 | 고침 — 틀 아래 한 줄: 「테스트를 더하거나 고치거나 지웠으면 docs/testing.md 가 요구하는 표와 줄을 싣는다」 | PR #539 |
| 02-RC14 · 01-RC11 | 「이 플러그인의 hook」 이 무엇인지 알 수 없고, CI 통과를 권하지만 `.github/` 가 없음 | docs/git-workflow/pr-process.md:61 · 66(#525 뒤 83 · 88) | 고침 — E2 는 CI 줄만 뺌. L61 은 project-init 이야기라 E3 몫 | PR #539 |
| 02-RC16 · 03-RC6 · 31-RC18 | main 에서 멈출 때 worktree 로 시작하는 길이 없음(틀에는 있음). L39 가 가리키는 force-push 금지 문장도 이 문서에 없음 | docs/git-workflow/branch-strategy.md:89 · 39 | 고침 — L89 를 「브랜치를 먼저 생성하거나 worktree 를 만든다(위)」 로. L39 는 「rebase 와 force-push 를 하지 않는다」 로 | PR #539 |
| 34-RC18 | main 에서 멈출 때의 줄(02-RC16 과 같은 줄)과 다른 두 자리(epic-conductor SKILL · test_cost_disclosure 의 검사 범위) | docs/git-workflow/branch-strategy.md:89 | 고침 — 이 문서 몫만 02-RC16 과 함께. 나머지 둘은 epic-conductor SKILL 이 E7(31-RC19), test_cost_disclosure 가 E5(31-RC21) | PR #539 |
| 01-RC10 | 레포 문서의 rebase 전면 금지가 project-init 틀보다 엄격함 | docs/git-workflow/branch-strategy.md:91 | 이유 적고 닫음 — 일부러 둔 것 — 사용자가 밝힌 선호이고 테스트가 원문을 지킴 | 닫음 |
| 02-RC7 | doc-recritic 을 띄우는 자리로 intent-sync 를 들지만 거기서는 띄우지 않음 | docs/plugin-authoring.md:27 | 고침 — 괄호에서 `intent-sync` 를 뺌 | #536 뒤 |
| 02-RC8 · 25-RC22 · 28-RC4 · 01-RC21 | 정의가 사라진 원칙 번호(P8 · Laws 1–2 · Law 3)로 규칙을 말하고, README 의 「Principles Instantiated」 절에 무엇을 적을지 알 수 없음 | docs/plugin-authoring.md:11 · 25 · 33 · 34, docs/testing.md:147, shared/README.md:30, .gitignore:216 | 고침 — 설계의 「원칙 번호」 표대로 | PR #539 · `docs/plugin-authoring.md` 몫은 #536 뒤 |
| 53-RC12 | 「Principles Instantiated」 절을 필수로 요구함 | docs/plugin-authoring.md:11 | 고침 — 절은 남기고(앞선 결정) 「지키는 규칙과 지키는 장치를 말로 적는다」 를 붙임 | #536 뒤 |
| 02-RC24 | project-init 이 싣는 폴더 목록에 scripts/ 가 빠짐 | docs/plugin-authoring.md:34 | 다른 에픽으로 — E3 — 그 줄을 통째로 지움 | 넘김 |
| 01-RC6 | 잠금 시각을 잘못 읽은 실례가 적혀 있음 | docs/plugin-authoring.md:60 | 이유 적고 닫음 — 맞는 기록이고 고칠 것이 없음 | 닫음 |
| 16-RC1 | 「지금 지키는 것」 이 뒤에 지워진 테스트를 가리킴 | docs/removed-tests.md:27 · 46–52 · 54 · 55 · 138 · 190 · 221–226 · 228 · 282 | 고침 — 줄마다 고치지 않고 머리에 두 문장: 그 칸은 적은 때의 사실이고, 뒤에 지워졌으면 그 이름으로 이 파일을 다시 찾는다 | #524 · #527 뒤 |
| 16-RC2 | 가리킨 파일은 있으나 그 단언이 없음. 열한 줄은 뒤 기록이 있고, 306 · 307행이 가리키는 `pre_write_stop_action` · `pre_write_stop_resume` 은 사라진 기록이 없음 | docs/removed-tests.md:32 · 38 · 41 · 58 · 141 · 191 · 192 · 217 · 227 · 285 · 305 · 306 · 307 | 고침 — 16-RC1 의 머리 문장으로 풀고, 빠진 기록 한 줄만 더함(73375805f · PR #475) | #524 · #527 뒤 |
| 16-RC3 | 인용한 단언 이름의 「지휘자」 가 지금은 「리더」 | docs/removed-tests.md:231 · 356 | 고침 — 두 인용을 지금 글자로 | #524 · #527 뒤 |
| 16-RC4 · 31-RC84 | 줄이 날짜 차례가 아님 | docs/removed-tests.md:185 · 281 · 290 · 375 | 고침 — 순서를 바꾸지 않고 머리에 「합쳐진 차례로 쌓인다」 한 문장 | #524 · #527 뒤 |
| 55-RC11 | 다른 에픽이 지울 후보 테스트에 기대는 줄 | docs/removed-tests.md:212 · 236 · 375 · 386 · 387 | 다른 에픽으로 — E6 — 다섯 줄이 가리키는 옛 seed 테스트를 E6 의 첫 PR 이 지우고, 그 PR 이 다섯 줄의 「지금 지키는 것」 을 고친다 | 넘김 |
| 02-RC23 | 이유 문장이 이미 지운 도우미를 떠올리게 함 | docs/testing.md:80 | 이유 적고 닫음 — 규칙은 지금도 맞고, 지난 일을 이유로 든 것 | 닫음 |
| 16-RC5 | 전체 테스트를 여러 번 말하면서 명령을 적지 않음 | docs/testing.md(「스위트」 가 처음 나오는 곳) | 고침 — 「명령은 `.devbrew.md` 의 `test_command`(`bash tools/suite/run-all.sh`)」 한 줄 | PR #539 |
| 38-RC14 | 테스트 삭제는 표로 승인받는다는 규칙 | docs/testing.md:186 언저리 | 이유 적고 닫음 — 규칙을 옮겨 적은 것이라 고칠 것이 없음 | 닫음 |
| 02-RC25 | 두 락이 「차등 테스트가 고를 때만 돈다」 고 하지만 전체 테스트도 돌림. docreview 의 수도 틀림 | shared/README.md:23 · 38 | 고침 — L23 을 「전체 테스트에서 돌고, 차등 테스트가 고르면 거기서도 돈다」 로(C16 도 뺌). L38 은 수를 뺌 | PR #539 |
| 24-RC11 · 26-RC9 | 두 락이 「차등 테스트가 고를 때만 돈다」 고 함(02-RC25 와 같은 줄) | shared/README.md:23 | 고침 — 02-RC25 와 같은 고침 | PR #539 |
| 06-RC17 · 15-RC2 · 26-RC10 | docreview 「agent 둘 · 스크립트 넷」 — 실제는 셋 · 여덟 | shared/README.md:38 | 고침 — 수를 뺌 | PR #539 |
| 24-RC12 | docreview 의 수와 test-selection 「스크립트 넷」(실제 다섯) | shared/README.md:33 · 38 | 고침 — 수를 뺌 | PR #539 |
| 15-RC1 | test-selection 「스크립트 넷」(실제 다섯)이고 쓰는 쪽에 spec-distill 이 빠짐. spec-distill 도 다섯을 모두 링크로 실음(조사의 「둘」 은 틀림) | shared/README.md:33 | 고침 — 수를 빼고 「spec-distill · quality-gates 에 심볼릭 링크」 | PR #539 |
| 30-RC11 | 설치할 때 링크가 내용으로 바뀐다고 조건 없이 적음. 공식 문서로는 로컬 폴더로 등록하면 파일을 그 자리에서 바로 읽음 | shared/README.md:12 | 고침 — 「깃으로 받은 마켓플레이스에서는」 을 붙임 | PR #539 |
| 01-RC8 · 38-RC10 | shared/settings 를 고치면 두 플러그인 판을 함께 올려야 함 | shared/README.md:35 | 이유 적고 닫음 — 맞는 규칙이고, 판 번호가 겹치는 문제는 #525 가 풂 | 닫음 |
| 31-RC35 | quality-gates 리뷰어가 REVIEW.md 를 읽지 않음(#277) | REVIEW.md | 이유 적고 닫음 — 새 기능이라 이슈 #277 에 그대로 둠 | 닫음 |
| 02-RC19 | 쓰는 곳이 없는 줄들. `lib/` 와 `reference/` 는 플러그인 안 폴더까지 무시함(재현됨) | .gitignore:17–21 · 215–222 · 225 · 228 | 고침 — `/lib/` · `/reference/` 로 레포 뿌리에만 걸고, 필요 없어진 L19–21 과 L215–220 을 지움. `.worktrees/`(superpowers 의 기본 자리)와 `.omx` · `.understand-anything/`(도구를 다시 돌리면 만들어진 파일이 커밋될 수 있음)는 둠 | PR #539 |
| 01-RC4 · 38-RC5 | `.claude/` 아래 기록이 git status 에 안 보임 | .gitignore:214–220 | 이유 적고 닫음 — 실행 기록이라 일부러 무시함 | 닫음 |
| 53-RC2 | spec-distill README 의 「Law 1」 줄을 글자로 찾음 — 번호를 걷으면 깨짐(재현됨) | plugins/quality-gates/tests/test_governance_no_capability_caps.sh:144 | 고침 — README 전체에서 그 사실 문장을 찾게 바꿈 | #536 뒤 |
| 17-RC12 | CLAUDE.md 에 옛 문구가 없다는 단언들과 없는 `docs/handoff/**` 가 남음 | plugins/quality-gates/tests/test_governance_no_capability_caps.sh:90 · 105–108 · 148 · 163 과 머리 | 지움 — 부재 단언과 죽은 경로를 지움(PR 에서 표로 승인). 파일은 나누지 않음 | #524 · #527 · #536 뒤 |
| 31-RC14 | 사라진 철학 문서에 걸린 이슈 #266 항목들 | plugins/quality-gates/tests/test_governance_no_capability_caps.sh | 이유 적고 닫음 — 대상이 없음 | 닫음 |
| 24-RC18 | 빈 면제 목록에 딸린 단언이 늘 통과함 | shared/tests/test_charter_citations.sh:102–107 · 152–154 · 170–180 | 지움 — 목록과 딸린 단언을 지움(표로 승인) | #524 · #527 뒤 |
| 24-RC19 | 옛 낱말 금지 검사가 다른 단언과 겹치고, `mk_desc` 는 비교에 쓰이지 않음 | shared/tests/test_charter_citations.sh:236–264 | 지움 — 비교에 쓰지 않는 `mk_desc` 와 딸린 단언을 지움(표로 승인). 낱말 검사는 남김: 「2-gate」 꼴을 CLAUDE.md 에서 찾는 테스트가 이것뿐임 | #524 · #527 뒤 |
| 01-RC14 | 경로가 실제로 있는지 보는 검사의 대상이 CLAUDE.md 하나뿐임 | shared/tests/test_charter_citations.sh | 이유 적고 닫음 — 새 검사를 만들지 않는다는 규칙에 걸림 | 닫음 |
| 01-RC9 | qg 소개 문구를 바꾸려면 세 자리를 함께 바꿔야 함 | shared/tests/test_charter_citations.sh(`QG_DESC`) | 이유 적고 닫음 — E2 는 그 문구를 바꾸지 않음 | 닫음 |
| 35-RC11 | description 이 없는 플러그인을 실패로 봄(가이드는 필수 키가 name 하나라고 함) | shared/tests/test_plugin_description_parity.sh:48 | 이유 적고 닫음 — 마켓플레이스 소개가 필요한 이 레포에서는 맞는 검사이고, 해당하는 플러그인도 없음 | 닫음 |
| 새-1 | 커밋 종류와 판 올림의 짝을 Conventional Commits 「§1」 이 정한다고 적음. 그 짝은 요약과 FAQ 에 있음 | docs/git-workflow/commit-conventions.md:53 | 고침 — 「§1」 을 뺌 | PR #539 |
| 새-2 | CHANGELOG 를 v1.0.0 부터 필수라고 함. #525 의 머지 명령은 판과 상관없이 새 절이 없으면 멈춤 | docs/plugin-authoring.md:14 | 고침 — 1.0.0 기준은 두고, 낮은 판도 판을 올려 머지하려면 새 절이 있어야 한다고 덧붙임 | #536 뒤 |
| 새-3 | `# guards:` 선언이 없어, 지키는 문서만 바뀌면 차등 테스트가 고르지 못함(조사 RC23 의 이 에픽 몫) | plugins/quality-gates/tests/test_governance_no_capability_caps.sh | 고침 — 읽는 문서와 `plugins/**` 를 선언에 적고 `--emit-scanned` 갈래를 더함 | #536 뒤 |

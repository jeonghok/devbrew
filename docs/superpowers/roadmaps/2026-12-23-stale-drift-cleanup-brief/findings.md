# 발견 목록 — 에픽별

2026-12-23 조사에서 나온 발견을 고칠 파일의 에픽에 나눈 것이다. 같은 것을 두 번 적은 것이 섞여 있고, 조사 뒤 머지된 PR 이 이미 고친 것도 있다. 고치기 직전에 다시 확인한다.

- 번호는 「조사 번호-RC 번호」 다. 전문과 고치는 법은 `docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md` 의 그 조사 블록에 있다. 이 RC 번호는 결과물의 RC 번호와 다르다.
- Claude 메모리를 다룬 발견은 싣지 않았다. E8 이 레포 밖의 목록으로 다룬다.
- 에픽은 처분(고침 · 지움 · 이유 적고 닫음)을 자기 설계문서나 PR 에 이 번호로 적는다. E9 가 빠진 번호를 센다.

## E2 — 65건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 31-RC68 | `CLAUDE.md` | #470 — 그대로이고 지금도 일어난다. 열린 #504 · #506 · #507 이 모두 spec-distill 13.6.0 이고, #504 · #507 은 모두 quality-gates 19.12.0 이다. |
| 높음 | 02-RC2 | `README.md` | 마켓플레이스 추가 주소(L15 · L24)가 Jeongho-K/devbrew 인데 이 레포의 원격은 jeonghok/devbrew 다. GitHub 이 옛 이름을 새 이름으로 넘겨 주는지는 확인하지 못했다. 넘겨 주지 않으면 첫 설치 명령이 실패한다. |
| 높음 | 02-RC10 | `docs/git-workflow/commit-conventions.md` | CLAUDE.md 는 커밋 설명과 PR 본문을 한국어로 쓰라 하는데, 「상세」 로 가리킨 문서는 영어 명령형을 요구하고 예시(L25–35, L87–100)도 모두 영어다. pr-process.md L37 도 같다. docs/git-workflow/ 어디에도 한국어 규칙이 없고, PR 제 |
| 중간 | 02-RC1 | `README.md` | 플러그인 표에 quality-gates · project-init 둘만 있고 spec-distill 이 없다. 두 행의 설명도 지금 소개 문구와 다르다(qg 에 e2e · 게시 없음, project-init 에 헌장 없음). |
| 중간 | 02-RC4 | `README.md` | 개발 절의 테스트 명령은 파이썬 모듈 하나를 돌리는 것뿐이다. 테스트 다수는 .sh 이고 전체 스위트 명령은 .devbrew.md 의 bash tools/suite/run-all.sh 인데 README 에 없다. L54 의 「uv 없으면 degrade」 도 test_grammar_vs_ |
| 중간 | 03-RC20 | `README.md` | (구역 밖에서 본 것) 레포 README 의 플러그인 표에 spec-distill 이 없다. 구조 절이 말하는 `external_plugins` 폴더도 이 트리에 없다. |
| 중간 | 29-RC17 | `README.md` | 루트 README 의 플러그인 표에 quality-gates · project-init 만 있고 spec-distill 이 없다. 구역 밖이지만 읽다가 보였다. |
| 중간 | 30-RC7 | `README.md` | 등록 길을 Discover 탭으로 안내한다. 플러그인 표(31-34행)에 spec-distill 이 없고, 59행의 external_plugins 폴더도 없다. |
| 중간 | 31-RC35 | `REVIEW.md` | #277 할 일 둘 — 그대로. 레포 맨 위에 REVIEW.md 가 있고 spec-distill 은 싣지만 quality-gates 리뷰어는 읽지 않는다. 하위 폴더 것도 정해지지 않았다. |
| 중간 | 03-RC5 | `docs/git-workflow/commit-conventions.md` | 이 레포에 설치된 커밋 규칙은 영어 명령형 동사와 `login` · `checkout` 같은 제품 화면 scope 를 가르친다. CLAUDE.md 는 설명을 한국어로 쓰라고 하고 실제 커밋 scope 는 플러그인 · 문서 종류 이름이다. pr-process.md 의 PR 제목 규칙도 영 |
| 중간 | 02-RC13 | `docs/git-workflow/pr-process.md` | 기본은 merge commit(L41, CLAUDE.md L16)인데 같은 문서가 squash · rebase 표(L45–47)와 merge commit 을 금지하는 linear history 설정(L67, 선택)을 함께 싣는다. branch-strategy.md L91 은 rebase |
| 중간 | 02-RC15 | `docs/git-workflow/pr-process.md` | PR 본문 틀에 docs/testing.md 가 PR 본문에 요구하는 것이 없다. testing.md 는 테스트할 자리 표(L44), 평가 요약 줄 또는 「돌리지 못했다 — 이유」(L45 · L116–117), 승인받은 표(L186)를 요구한다. |
| 중간 | 02-RC7 | `docs/plugin-authoring.md` | doc-recritic 을 띄우는 자리로 intent-sync 를 들지만 그 skill 에는 recritic · subagent_type · docreview 가 0건이다. 실제 자리는 spec-review 와 reviewing-brief 둘이다. |
| 중간 | 02-RC8 | `docs/plugin-authoring.md` | Law 1–3 과 P 번호로 규칙을 말하지만 그 정의 문서(docs/philosophy/)가 레포에 없고 CLAUDE.md 에는 원칙이 한 줄뿐이다. README 의 「Principles Instantiated」 절은 필수인데 새 저자가 무엇을 채울지 볼 곳이 없다. 같은 번호를 doc |
| 중간 | 25-RC22 | `docs/plugin-authoring.md` | 플러그인을 만드는 사람이 읽는 안내가 Laws 1–2(:33) · Law 3(:34)로 본보기를 설명한다. docs/testing.md:147 에도 Law 가 있다. 셋 다 정의로 가는 길이 없다. |
| 중간 | 28-RC4 | `docs/plugin-authoring.md` | 플러그인을 만들 때 읽으라는 지침이 없는 P8 을 금지 근거로 들고(25), 정의가 사라진 「Laws 1–2를 embody」 · 「Law 3를 embody」(33–34)와 README 의 「Principles Instantiated」 절(11)을 요구한다. 새 플러그인 작성자는 이 요구 |
| 중간 | 16-RC1 | `docs/removed-tests.md` | 「지금 지키는 것」 이 이미 지워진 테스트 파일을 가리키는 줄이 있고, 그 줄에 정정이 없다. 자리: 46–52 · 54 · 55행(quality-gates 의 test_intent_critic_wiring.sh · test_intent_return.py · test_intent_cri |
| 중간 | 16-RC2 | `docs/removed-tests.md` | 가리킨 테스트 파일은 있으나 적힌 단언이 그 안에 없는 줄이 있다. 자리별 내용은 YAML 아래 「RC2 자리」 표에 있다. |
| 중간 | 53-RC2 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | QG 테스트가 SD README 의 `**Law 1 (Clarity Before Code)**` 줄을 문다 |
| 낮음 | 02-RC19 | `.gitignore` | L215–220 의 .claude/agents/ 예외는 폴더도 참조도 없다. .omx(L222) · .worktrees/(L225) · .understand-anything/(L228) · reference/(L221)는 .gitignore 밖 참조가 0건이다. L17–21 의 lib/ |
| 낮음 | 31-RC59 | `CLAUDE.md` | #445 — 진행 중. 지휘 맥락 경제 로드맵 E6(원칙 길)이 받았고 설계 PR #493 이 있다. |
| 낮음 | 02-RC3 | `README.md` | 구조 절이 없는 폴더 /external_plugins 를 든다. 실제로 있는 shared/ · tools/ · docs/ 는 빠져 있다. |
| 낮음 | 02-RC5 | `README.md` | 「스킬·커맨드」 라고 쓰지만 이 레포에는 커맨드 층이 없고, 진입 표면 검사의 축 H 가 commands/ 를 금지한다. |
| 낮음 | 02-RC16 | `docs/git-workflow/branch-strategy.md` | 틀의 새 판을 따라가지 못했다. 틀 L78 은 「생성하거나 worktree 를 만든다」 인데 이 문서에는 worktree 길이 없고, 틀 L70 의 훅 설명도 없다. L39 의 「force-push 금지는 다른 브랜치와 같다」 가 가리키는 다른 브랜치의 금지 문장도 이 문서에서 못 찾았 |
| 낮음 | 03-RC6 | `docs/git-workflow/branch-strategy.md` | 설치 뒤 바뀐 github-flow 틀의 두 자리가 이 레포 사본에 없다. main 에서 멈출 때 「하거나 worktree 를 만든다(위)」 가리킴과, 훅이 실행 뒤 무엇을 확인하는지 적은 문장이다. rebase 금지 문장의 차이와 `conductor/` 갈래는 의도한 차이라 세지 않았 |
| 낮음 | 31-RC18 | `docs/git-workflow/branch-strategy.md` | #266 10 — 그대로. 이 줄이 worktree 로 시작하는 길을 가리키지 않는다. |
| 낮음 | 34-RC18 | `docs/git-workflow/branch-strategy.md` | #266 에 남은 작은 셋. 이 줄이 :68 worktree 절을 가리키지 않음 · epic-conductor/SKILL.md:65 「하나면 그것」 이 혼자인 「검사 불가」 로드맵을 고를지 안 적음 · test_cost_disclosure.sh:13 코퍼스가 SKILL.md 만 봄. |
| 낮음 | 02-RC11 | `docs/git-workflow/commit-conventions.md` | scope 를 feature 영역(login · checkout)으로 설명하지만 CLAUDE.md 예시와 실제 커밋은 플러그인 · 문서 이름(qg · spec-distill · roadmap · intent)을 쓴다. pr-process.md L21 · L36 의 제목 꼴에는 scope |
| 낮음 | 02-RC12 | `docs/git-workflow/commit-conventions.md` | 제목 50자 상한을 적지만 넘는 커밋이 있고(e1966699a 의 로드맵 커밋) 훅은 길이를 보지 않는다. |
| 낮음 | 02-RC17 | `docs/git-workflow/commit-conventions.md` | 나쁜 예 「FEAT: Add login」 의 고친 꼴이 feat(login): add password reset 이라 내용이 달라진다. 틀은 add login page 다. |
| 낮음 | 02-RC14 | `docs/git-workflow/pr-process.md` | 틀에서 그대로 옮긴 글이라 「이 플러그인」 이 무엇인지 이 문서에서 알 수 없다(훅은 project-init 의 것). L66 은 CI 의 lint · test · build 통과를 말하지만 .github/ 가 없다. 틀의 같은 줄도 같은 글이라 깔린 레포마다 모호한 지칭이 간다. |
| 낮음 | 02-RC24 | `docs/plugin-authoring.md` | project-init 이 싣는 폴더로 skill · hooks · templates 만 들고 「skill 하나 + hooks-and-templates」 형태라 하지만 scripts/ 도 있다(devbrew-python.sh · entry_preflight.py). |
| 낮음 | 53-RC12 | `docs/plugin-authoring.md` | 새 플러그인 README 에 이 절을 필수로 요구한다. 번호만 걷고 절을 남기면 이 줄과 제목 테스트들은 그대로 통과한다 |
| 낮음 | 16-RC3 | `docs/removed-tests.md` | 231행과 356행이 인용한 단언 이름은 지금 「지휘자」 가 「리더」 로 바뀌어 글자로 찾으면 나오지 않는다. 단언 자체는 살아 있다. |
| 낮음 | 16-RC4 | `docs/removed-tests.md` | 표의 줄이 날짜 순서대로가 아니다(185행의 11-29 가 11-30 뒤, 281행 뒤, 362 · 375행 언저리). |
| 낮음 | 31-RC84 | `docs/removed-tests.md` | #488 기록 순서 — 그대로. 12-12 줄(359-374)이 12-10 줄(375-411)보다 앞에 있다. |
| 낮음 | 55-RC11 | `docs/removed-tests.md` | 212 · 236 · 375 · 386 · 387행의 「지금 지키는 것」 이 이번에 지울 후보 테스트를 가리키거나 그 케이스에 기댄다. 지우면 그 칸이 낡는다. |
| 낮음 | 02-RC23 | `docs/testing.md` | 이유 문장이 떠올리는 가짜 응답 도우미(agent_stub.py)는 #352 에서 지워졌다. 규칙 자체는 유효하고 이유만 옛 것일 수 있다. |
| 낮음 | 16-RC5 | `docs/testing.md` | 스위트를 여러 번 언급하면서 돌리는 명령을 적지 않는다. docs 의 살아 있는 문서(archive · superpowers 제외) 어디에도 run-all 언급이 없다. |
| 낮음 | 17-RC12 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | 이름과 머리는 「능력 상한 부재」 인데 본문은 레포 문서 전반의 문구 락 묶음이다(가이드 트리 주석, shared/README 링크 수, 커밋 규칙, intent-sync 문장, 판 올림 규칙). CLAUDE.md 쪽 부재 단언(지출 승인 게이트 · 이름 붙인 예외 · skill 먼저  |
| 낮음 | 31-RC14 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | #266 1 · 2 · 3 · 6 · 7 · 13 — 대상 소멸. 철학 문서 폴더와 P13 · 목차 · AC5 · U6 단언이 없다(PR #390). |
| 낮음 | 02-RC25 | `shared/README.md` | (구역 밖에서 본 것) 락이 차등 테스트가 고를 때만 돈다고 하지만 전체 스위트가 shared/tests/test_*.sh 를 모두 돌린다. L38 의 docreview 「agent 둘 · 스크립트 넷」 도 다르다. agent 는 셋(doc-critic · doc-critic-web · |
| 낮음 | 06-RC17 | `shared/README.md` | docreview 폴더 소개의 수가 실제와 다르다. agent 는 셋, 스크립트는 여덟(파이썬 일곱 · 셸 하나)이다. |
| 낮음 | 15-RC1 | `shared/README.md` | test-selection 폴더의 스크립트를 넷이라 하고 소비자를 qg 로만 적는다. 실제 스크립트는 다섯이고 spec-distill 도 그 가운데 둘을 싣는다. |
| 낮음 | 15-RC2 | `shared/README.md` | docreview 폴더를 agent 둘 · 스크립트 넷이라 적었지만 실제는 agent 셋 · 스크립트 여덟이다. reference 하나는 맞다. |
| 낮음 | 24-RC11 | `shared/README.md` | test_copy_of_contract · test_no_new_duplication 의 실행 자리가 하나뿐이라고 적지만, 지휘 쪽 머지 전 대조(merge_check.py)도 전체 스위트를 돌린다. test_copy_of_contract.sh:25 의 「하나다」 와 같은 뿌리다. |
| 낮음 | 24-RC12 | `shared/README.md` | docreview 구성 수가 옛것이다. 지금은 agent 셋, python 스크립트 일곱과 codex 러너 하나다. 33행 test-selection 「스크립트 넷」 도 파일로는 다섯이다(.sh 와 .py 짝을 하나로 셌을 수 있다). |
| 낮음 | 26-RC10 | `shared/README.md` | 개수가 틀렸다. 지금은 agent 셋(doc-critic · doc-critic-web · doc-recritic), 스크립트 여덟이다. |
| 낮음 | 26-RC9 | `shared/README.md` | 지금은 `tools/suite/run-all.sh` 가 shared/tests 의 test_*.sh 를 모두 돌리므로 「고를 때만」 이 아니다. |
| 낮음 | 30-RC11 | `shared/README.md` | 조건 없이 적혀 있다(suite-lock/README.md:12 · test-selection/README.md:3 도). GitHub 로 등록한 마켓플레이스에서는 맞고, 로컬 경로 설치는 문서상 다르다. |
| 낮음 | 24-RC18 | `shared/tests/test_charter_citations.sh` | 면제 목록이 비어 있어 거기 딸린 건너뜀 · 낡음 · 중복 · 「이름 목록과 정확히 같다(0개)」 단언(102-107 · 151-154 · 170-180행)이 늘 통과한다. |
| 낮음 | 24-RC19 | `shared/tests/test_charter_citations.sh` | AC20 의 금지 낱말 검사는 다른 단언과 겹치고(CLAUDE.md 는 갈래 2, 설명 글은 description 같음 검사) 금지 낱말의 양성 대조가 없다. marketplace 에서 읽은 mk_desc 는 비교에 쓰이지 않는다. |
| 낮음 | 35-RC11 | `shared/tests/test_plugin_description_parity.sh` | 저술 가이드는 plugin.json 의 필수 키가 name 하나라고 하는데 이 락은 description 이 없는 플러그인을 따로 가른다. 지금 그런 플러그인은 없어 드러나지 않는다. |
| 못 읽음 | 01-RC4 | `.gitignore` | 레포 루트 `.claude/` 아래는 `agents/` 만 빼고 무시된다. 워크트리의 그 안 기록은 보통의 git status 에 안 나온다. 실례로 `qg-remove-intent-critic`(merged · dirty=0) 워크트리에 `.claude/qg-remove-intent- |
| 못 읽음 | 38-RC5 | `.gitignore` | 레포 루트의 .claude/ 아래는 agents/ 만 빼고 무시된다. 안쪽 워크트리, 실행 기록, 이번 조사 원문과 메모리 사본이 모두 여기 있어 보통의 git status 에 나오지 않는다. 직접 읽음. |
| 못 읽음 | 01-RC12 | `README.md` | README 15행과 24행이 옛 주소로 설치하라고 안내한다. archive · superpowers 를 뺀 추적 파일에서 옛 주소가 나오는 곳은 이 둘뿐이라 두 줄 수리다. |
| 못 읽음 | 01-RC10 | `docs/git-workflow/branch-strategy.md` | 이 레포는 rebase 를 전면 금지한다. project-init 의 `templates/github-flow/branch-strategy.md` 80행은 「공유된 브랜치는 rebase하지 않는다」 로 좁고, 공유 전 로컬 브랜치는 각자 판단에 맡긴다. 의도한 차이인지는 확인하지 못했다 |
| 못 읽음 | 01-RC11 | `docs/git-workflow/pr-process.md` | 이 레포 문서가 CI 통과 강제를 권장 설정으로 싣지만 레포에 `.github` 폴더가 없다. 61행의 「이 플러그인의 hook」 도 틀의 글 그대로라 이 문서에서는 가리키는 플러그인이 없다. |
| 못 읽음 | 01-RC21 | `docs/plugin-authoring.md` | 저술 가이드가 P8 을 근거로 들고 11행에서 README 에 「Principles Instantiated」 절을 필수로 요구하지만, 번호를 정의하던 `docs/philosophy/` 는 지금 없다. 번호를 걷을지 정의를 되살릴지는 문구 수리가 아니라 사용자 결정이다. 진행 중인 `co |
| 못 읽음 | 01-RC6 | `docs/plugin-authoring.md` | 잠금 사유의 시작 시각(UTC)을 지역 시각의 ps 출력과 견줘 살아 있는 세션을 끝났다고 잘못 읽은 일이 기록돼 있다. 잠금 판정에 같은 실수를 되풀이할 수 있다. |
| 못 읽음 | 38-RC14 | `docs/testing.md` | 테스트를 지우거나 합치거나 줄이려면 다섯 칸 표를 먼저 만들어 사용자 승인을 받은 뒤 커밋하고, 옮겨지지 않고 사라진 확인은 removed-tests.md 에 남긴다. 겹침은 상대 테스트를 열어 본 것만 인정한다. 직접 읽음. |
| 못 읽음 | 01-RC8 | `shared/README.md` | `shared/settings/` 의 파일을 고치면 spec-distill 과 quality-gates 의 판을 함께 올려야 한다. 구역별로 PR 을 나누면 같은 판 파일을 여러 PR 이 고친다. |
| 못 읽음 | 38-RC10 | `shared/README.md` | shared/settings 의 파일 하나를 고치는 PR 은 spec-distill 과 quality-gates 두 판을 올린다. 열린 PR 끼리 판이 겹치는 문제는 이슈 #470 에 열려 있다. 직접 읽음. |
| 못 읽음 | 01-RC14 | `shared/tests/test_charter_citations.sh` | 백틱 경로와 링크 대상이 실재하는지 보는 검사가 이미 있지만 대상 문서는 CLAUDE.md 하나다. skill 의 references 포인터는 test_skill_reference_pointers.sh 가 따로 본다. README · plugin-authoring 의 경로는 이 둘의 대 |
| 못 읽음 | 01-RC9 | `shared/tests/test_charter_citations.sh` | quality-gates 소개 문구는 plugin.json · marketplace.json · 이 테스트의 QG_DESC 세 자리를 함께 바꿔야 통과한다(앞 둘의 같음은 test_plugin_description_parity.sh 가 본다). 글 수리도 테스트 수리를 끌고 온다. |

## E3 — 46건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 03-RC1 | `plugins/project-init/hooks/post-tool-use.py` | 훅이 모델에게 주는 이름 바꾸기 명령은 접두만 붙이고 나머지 이름은 그대로 둔다. 대문자 · `_` · `+` 때문에 어긋난 이름이면 권한 새 이름도 같은 규칙에 어긋난다. `Bad` 에는 `git branch -m Bad feature/Bad` 를 권하고, 그대로 따르면 다음 검사에서 |
| 중간 | 30-RC9 | `plugins/project-init/README.md` | 훅 문서가 모든 호출 뒤라고 적는다고 옮겼다. 112행도 「모든 Bash · EnterWorktree invocation 뒤에 발화해야 한다」 로 적는다. 문서대로면 `git checkout -b X && 실패하는 명령` 처럼 실패로 끝난 호출은 이 훅이 보지 못한다. |
| 중간 | 03-RC2 | `plugins/project-init/hooks/post-tool-use.py` | 커밋 경고를 모델에게 보내지 않는 이유로 「고친 메시지로 다시 커밋하면 끝없이 다시 걸린다」를 드는데 사실이 아니다. 제안대로 `feat: <첫 줄>` 로 고치면 COMMIT_MSG_RE 에 맞아도 바로 다음 Conventional Commits 검사를 통과해 알림이 나지 않는다. 가리 |
| 중간 | 03-RC3 | `plugins/project-init/hooks/post-tool-use.py` | 커밋 메시지 검사는 `git commit … -m '…'` 꼴만 본다. `git -C <dir> commit` · `-am` · `--message` · `-F` 는 조용히 지나가고, 같은 명령에 `git merge --no-edit` 이 있으면 검사 전체를 건너뛴다. README 와  |
| 중간 | 03-RC4 | `plugins/project-init/skills/project-init/SKILL.md` | Git Flow 를 고르면 release 브랜치 이름 꼴을 묻지만 답이 쓰이는 곳이 없다. 4b 치환 표에 그 자리가 없고 틀은 `release/<version>` · `release/v<version>` 을 고정해 둔다. 「커스텀 포맷」을 골라도 만들어지는 문서는 같다. |
| 중간 | 53-RC7 | `plugins/project-init/tests/test_command_contract.py` | 제목의 번호를 걷으면 이 표지를 쓰는 세 자리가 예외로 깨지고, 489행 부재 단언은 공허해진다 |
| 중간 | 28-RC9 | `shared/entry/check_invocation_surface.py` | 진입 표면 검사가 옛 설계 §4 를 기준으로 들지만 값은 나중 결정으로 바뀌었다. §4 는 사용자 전용 = {plugin-audit, project-init} · `cost_class` 를 허용 키에 넣음 · 새 이름 다섯인데, 코드는 USER_ONLY = {project-init} · |
| 중간 | 24-RC6 | `shared/tests/test_invocation_surface.sh` | 4부 manifest 실측(claude plugin validate --strict)이 quality-gates 를 돌지 않는다. 같은 파일 233행은 「qg 도 예외가 없다 — 보고 모드 폐지」 라고 적고, 빠진 이유는 파일에 없다. |
| 낮음 | 03-RC12 | `plugins/project-init/README.md` | Law 1 · Law 3 를 설명하는 곳이 지금 레포에 없다. `docs/philosophy/` 가 없고 CLAUDE.md 에도 Law 가 없는데, README 와 SKILL(「Law 1 게이트」)은 그 이름에 기대 말한다. quality-gates · spec-distill READM |
| 낮음 | 03-RC13 | `plugins/project-init/README.md` | 진입 skill 의 사실이 훅 설명의 하위 항목으로 들어가 있어 훅 이야기로 읽힌다. 훅은 `entry_preflight.py` 가 없어도 돌고 Python 이 없으면 끊기지 않고 건너뛴다. |
| 낮음 | 03-RC7 | `plugins/project-init/README.md` | 트리에 `scripts/` 폴더 전체(devbrew-python.sh · check_deps.py · entry_preflight.py)와 `dependencies.md` · `switches.md` · `tests/test_plain_init_text.py` 가 빠져 있다. |
| 낮음 | 03-RC8 | `plugins/project-init/README.md` | 다른 플러그인이 하지 않는 일을 한다고 적었다. superpowers `using-git-worktrees` 는 `docs/` 의 브랜치 이름 규칙을 읽지 않고, commit-commands 의 `/commit` · `/commit-push-pr` 에는 CLAUDE.md 를 읽으라는 말 |
| 낮음 | 30-RC15 | `plugins/project-init/README.md` | 예외를 적지 않는다. 조직 관리 설정의 훅은 이 키로 꺼지지 않고, 이 키는 사용자 상태줄도 함께 끈다. |
| 낮음 | 30-RC8 | `plugins/project-init/README.md` | `/commit` · `/commit-push-pr` 이 CLAUDE.md 규칙을 읽어 메시지 꼴에 적용하고, using-git-worktrees 가 docs/ 의 브랜치 이름 규칙을 따른다고 적는다. docs/git-workflow/pr-process.md:77 과 틀 template |
| 낮음 | 30-RC10 | `plugins/project-init/hooks/hooks.json` | 셸 꼴 명령에 따옴표 없는 `${CLAUDE_PLUGIN_ROOT}` 가 둘 있다. shared/tests/test_invocation_surface.sh:312-313 은 이 경고를 「선재」 로 면제한다. |
| 낮음 | 02-RC26 | `plugins/project-init/hooks/post-tool-use.py` | (구역 밖에서 본 것) 주석이 COMMIT_MSG_RE 를 33줄로 가리키지만 실제는 53줄이다. |
| 낮음 | 03-RC15 | `plugins/project-init/hooks/post-tool-use.py` | 훅 본체는 `read_branch_rule` 만 쓰고 `get_branch_pattern` 은 부르지 않는다. 부르는 곳은 테스트 둘뿐이다. |
| 낮음 | 03-RC11 | `plugins/project-init/skills/project-init/SKILL.md` | SKILL 이 이미 지운 docs-lint 훅의 규칙(R-pointer · R1 size)을 있는 것처럼 가리킨다. 설치본에 실리지 않는 옛 설계의 번호(NG7 · AC2 · AC3 · AC7 · AC10 · AC14 · AC16 · AC22 · C5 · C6 · C7 · C9 · §6 |
| 낮음 | 03-RC18 | `plugins/project-init/skills/project-init/SKILL.md` | 첫 문장은 CLAUDE.md 를 만든다고만 하는데, 본문의 기본 길은 AGENTS.md 에 내용을 쓰고 CLAUDE.md 는 한 줄로 그것을 가리키게 한다. |
| 낮음 | 03-RC9 | `plugins/project-init/skills/project-init/SKILL.md` | 보고 글은 훅이 `Bash` 호출에서만 돈다고 말하지만 훅은 `EnterWorktree` 뒤에도 돌아 브랜치 이름을 본다. 테스트 설명 글에도 같은 옛 사실이 남아 있다. |
| 낮음 | 25-RC8 | `plugins/project-init/skills/project-init/SKILL.md` | 지난 설계의 번호가 뜻 없이 남아 있다: §6(:78 · :250 · :274, 표는 4e 자신) · AC2 :152 · AC3 :164 · AC7 :171 · AC10/C9 :180 · AC14 :252,:269 · AC16 :236 · AC22 :231 · NG7 :136 · C6  |
| 낮음 | 30-RC13 | `plugins/project-init/skills/project-init/SKILL.md` | Claude Code 가 AGENTS.md 를 읽게 하려고 한 줄짜리 CLAUDE.md 를 만든다(295행 · README:54-55 도). v2.1.277 부터는 없어도 읽는다. 「16+ 벤더」 는 agents.md 가 이름을 든 도구 23개(요약)와 모순되지 않는다. |
| 낮음 | 03-RC19 | `plugins/project-init/templates/git-flow/branch-strategy.md` | 같은 줄이 「하이픈만 허용」이라 하고 바로 뒤에 dot 도 된다고 한다. 정규식은 dot 을 받고, 다른 두 틀은 「+ dot만 허용」으로 적혀 있다. |
| 낮음 | 03-RC17 | `plugins/project-init/templates/shared/pr-process.md` | 사용자 레포에 깔리는 문서가 이름 없이 「이 플러그인」이라고 해 무엇을 가리키는지 알 수 없다. 기본 합치기가 merge commit 이어도 「merge commit 금지」 설정을 (선택) 권장 목록에 그대로 싣는다. 이 레포 설치본도 같다. |
| 낮음 | 03-RC10 | `plugins/project-init/tests/test_command_contract.py` | 「보고 글이 훅의 검사 수보다 많이 약속하지 않는다」는 확인이 `validate_*` 함수 수를 센다. 브랜치 검사가 `validate_branch` 를 버리고 `observe_branches` · `check_branch_name` 으로 옮겨 이 수는 이제 1인데 훅은 둘을 검사한다. |
| 낮음 | 03-RC16 | `plugins/project-init/tests/test_no_write_matcher_hooks.sh` | 쓰기 도구에 훅이 걸리지 않는지를 두 테스트가 잰다. spec-distill 쪽은 레포 전체를 허용 목록으로 보고, 이쪽은 금지 목록이라 `.*` · `Edit.*` 같은 꼴을 놓쳐 더 약하다. A3 은 지운 파일이 없는지만 보는데, 등록되지 않은 파일은 훅으로 돌지 않는다. |
| 낮음 | 18-RC31 | `plugins/quality-gates/tests/test_utf8_explicit.py` | 훅을 돌린다고 적었지만 돌리는 것은 verdict.py 다. 147-162행의 긴 설명도 훅이 stdin 으로 payload 를 받는 상황을 이유로 든다. json import 는 코드에서 쓰지 않는다. |
| 낮음 | 21-RC8 | `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh` | CLAUDE.md 의 규칙이라며 인용한 문구가 지금 CLAUDE.md 에도 docs 에도 없다. :130-132 의 양성 대조는 CHANGELOG 에 `spec-write-validator` 가 남아 있어야 통과한다. |
| 낮음 | 02-RC21 | `shared/entry/check_invocation_surface.py` | 없는 docs/philosophy/ 를 살아 있는 글 자리로 훑고, test_invocation_surface.sh L170–171 이 그 자리의 변이를 시험한다. test_governance_no_capability_caps.sh L10 과 test_law2_prose.sh L8 의  |
| 낮음 | 15-RC13 | `shared/entry/check_invocation_surface.py` | 검사 대상에 든 docs/philosophy/ 폴더가 레포에 없다. 테스트의 해당 사례는 지어낸 파일로만 돈다. |
| 낮음 | 25-RC25 | `shared/entry/check_invocation_surface.py` | 산 글 목록(LIVE_PREFIX)에 없는 폴더 docs/philosophy/ 가 남아 있고, test_invocation_surface.sh:170–171 이 그 폴더를 꾸며 이 줄만 시험한다. |
| 낮음 | 28-RC10 | `shared/entry/check_invocation_surface.py` | 검사 대상 접두사에 없는 폴더 docs/philosophy/ 가 남아 있다. shared/tests/test_invocation_surface.sh:170–171 도 그 폴더에 옛 이름을 심는 변이를 돌린다. |
| 낮음 | 31-RC23 | `shared/entry/check_invocation_surface.py` | #266 24 와 같은 뿌리 — 검사 대상 목록에 없는 폴더 docs/philosophy/ 가 남아 있고 테스트가 그것을 잠근다. |
| 낮음 | 53-RC11 | `shared/entry/check_invocation_surface.py` | 없는 폴더 docs/philosophy/ 를 산 자리로 훑는다 |
| 낮음 | 02-RC6 | `shared/python/devbrew-python.sh` | SessionStart 안내를 위한 4단계 갈래(L110–121)와 DEVBREW_PYTHON_IGNORED 를 읽는 훅이 없다(스크립트 주석도 그렇게 적는다). SessionStart 훅은 하나도 없고, README L40–43 과 project-init README L82–83 이  |
| 낮음 | 03-RC14 | `shared/python/devbrew-python.sh` | Python 을 못 찾았다는 안내는 `SessionStart` 훅에서만 나가는데 그런 플러그인 훅이 없어 닿지 않는 갈래다. 무시한 경로를 담는 `DEVBREW_PYTHON_IGNORED` 를 읽는 곳도 테스트뿐이다. 파일과 README 둘이 그 사실을 스스로 밝히고, test_pyth |
| 낮음 | 15-RC16 | `shared/python/devbrew-python.sh` | $DEVBREW_PYTHON 을 무시한 사실을 환경 변수로만 내보내는데 그것을 읽는 코드가 없다. 다른 Python 이 잡혀 훅이 돌면 사용자는 자기 지정이 무시된 것을 알 수 없다(Python 이 하나도 없을 때의 안내에는 사유가 실린다). |
| 낮음 | 29-RC11 | `shared/python/devbrew-python.sh` | 내보내기만 하고 읽는 훅이 없다. 같은 파일 48 · 59 의 주석도 그렇게 말한다. |
| 낮음 | 23-RC17 | `shared/tests/fixtures/hookprobe/hooks/hooks.json` | hookprobe · seamprobe 를 실행하는 테스트는 없다. 손으로 재현하는 실측 도구이고, 테스트 하나가 두 hooks.json 을 면제 대상과 검사 하한 채우기로만 읽는다. 지우면 그 테스트가 깨진다. |
| 낮음 | 23-RC16 | `shared/tests/fixtures/seamprobe/MEASUREMENT.md` | 실측 기록이 지금 없는 훅을 현재형으로 말한다. hookprobe/MEASUREMENT.md 4행도 세 플러그인의 hooks.json 과 Write\|Edit\|MultiEdit matcher 를 현재형으로 적지만, 그쪽은 날짜가 붙은 리포트다. |
| 낮음 | 24-RC30 | `shared/tests/test_entry_dep_needs.sh` | 진입 skill 목록이나 수를 테스트 넷이 따로 적는다: test_entry_dep_needs.sh(10행) · test_skill_cost_class_place.sh(10행) · test_switch_tables.sh E · E2(9 · 8) · test_invocation_surfa |
| 낮음 | 24-RC27 | `shared/tests/test_python_floor.sh` | 같은 관용구의 예로 든 줄번호가 밀렸다. 388행은 링크 이름 검사이고 `\|\| [ -n \"$line\" ]` 는 405행에 있다. |
| 낮음 | 29-RC14 | `shared/tests/test_switch_tables.sh` | 표에 있는 이름만 코드와 견주므로, 코드가 새로 읽는 `DEVBREW_*` 가 문서에 없어도 잡지 않는다. RC3 · RC4 · RC5 가 그렇게 남았다. |
| 낮음 | 16-RC7 | `tools/plain-language/test_measure_output.py` | quality-pipeline SKILL 에서 틀을 뽑아 재는 반복문인데 맞는 틀이 0개라 단언이 한 번도 돌지 않는다. 테스트 주석은 0개일 수 있다고 스스로 적고 있다. |
| 못 읽음 | 01-RC13 | `shared/entry/check_invocation_surface.py` | 호출 표면 검사가 훑는 자리에 `docs/philosophy/` 가 있지만 그 폴더는 지금 없다. shared/tests/test_invocation_surface.sh 170행은 합성 트리로 그 자리를 시험하므로 통과한다. LIVE_TOP 과 LIVE_PREFIX 에 docs/test |
| 못 읽음 | 50-RC11 | `shared/tests/test_switch_tables.sh` | 29-RC6 과 부딪힌다. switches.md 에 행을 더하면 기대값 표를 함께 고쳐야 하고, 은퇴 행 이름이 코드에 남아도 실패한다. 고치는 법의 테스트 목록에 빠져 있다. |

## E4 — 210건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 42-RC1 | `plugins/quality-gates/scripts/qg-worktree.sh` | 사본 폴더를 치울 때 이 레포의 `git worktree list` 만 본다. 다른 저장소의 worktree 가 `.claude/worktrees/qg-(base\|head)-<sid8>` 자리에 있으면 등록 안 된 폴더로 보고, 브랜치를 쥐고 있어도 `rm -rf` 까지 간다. |
| 높음 | 05-RC1 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 기본(session) 범위로 돌 때 사용자에게 내는 줄이 범위를 거꾸로 알린다. 「이번 세션에서 바뀐 파일」 만 봤고 `branch` 가 더 넓다고 읽힌다. plugins/quality-gates/README.md:351 도 「이번 세션에서 바뀐 파일 N개」 라고 적는다. |
| 중간 | 04-RC1 | `plugins/quality-gates/README.md` | README 9 · 25행과 살아 있는 코드 · skill 이 CLAUDE.md 에 더는 없는 조항을 근거로 든다. 지금 CLAUDE.md 는 28줄이고 절이 원칙 · Git Workflow · 플러그인 · 글 넷뿐이다. |
| 중간 | 04-RC2 | `plugins/quality-gates/README.md` | 9–65행이 Law 1/2/3 · P2/P4/P5/P8/P12/P14/P17/P18/P21/P22/P23 · AP5/AP9 · LD3/LD5/LD7 · C4/C6/C66 · G3 를 정의된 원칙처럼 부르지만, 이 번호를 정의하는 살아 있는 문서를 찾지 못했다. 저술 가이드는 여전히 이  |
| 중간 | 04-RC3 | `plugins/quality-gates/README.md` | 이 말은 늘 맞지 않는다. 앞 실행이 판정 전에 끊겼거나 문서 비평이 먼저 폴더를 만들었으면, setup 이 `--ensure` 길로 폴더를 그대로 두고 끝나며 TTL GC 도 돌리지 않는다. 545행은 「`result.md` 를 빼고 … 지운다」 고 적어 551행과도 어긋난다. |
| 중간 | 04-RC6 | `plugins/quality-gates/README.md` | 문서 비평의 라운드 상한 변수 `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS`(기본 5)가 목록에 없다. README 는 상한이 있다고만 하고(15 · 165행) 변수 이름은 적지 않는다. |
| 중간 | 04-RC7 | `plugins/quality-gates/README.md` | 끄기 변수 목록이 둘이고 내용이 다르다. 사전 검사가 실제로 읽는 표는 `switches.md` 이고 「끄는 길」 표가 그 사본인데, 정본이라고 적힌 쪽은 은퇴 변수 여섯이 빠진 다른 표다. |
| 중간 | 25-RC11 | `plugins/quality-gates/README.md` | CLAUDE.md 에 없는 것을 가리킨다: :9 「CLAUDE.md 축 C 한계」, :25 「CLAUDE.md 상태 글머리 ②」. 테스트 글도 같다: spec-distill/tests/test_handoff_kill_switch.sh:11 「(CLAUDE.md, P21)」, qualit |
| 중간 | 29-RC2 | `plugins/quality-gates/README.md` | 끄기 변수 안내는 설정 `env` 칸의 값이 스크립트에 닿는지 재지 않았다고 한다. 같은 README 465 는 `env` 가 세션 환경 변수로 실린다고 실측 기록을 댄다. 같은 문장이 spec-distill README:362 와 project-init README:90 에도 있다. |
| 중간 | 30-RC2 | `plugins/quality-gates/README.md` | 「Claude Code는 skill만 `Agent()`의 `subagent_type`을 쓸 수 있다」 를 구조의 이유로 든다. |
| 중간 | 31-RC22 | `plugins/quality-gates/README.md` | #266 24 — 그대로이고 뿌리가 더 크다. 정의하던 철학 문서가 없는데 원칙 번호(P#, Law N) 인용이 plugins 의 테스트 · CHANGELOG 밖 53파일 264줄에 남아 있다. |
| 중간 | 34-RC12 | `plugins/quality-gates/README.md` | Law · P22 · P23 번호(:10-14 · :22-27 · :36 · :58-64 · :224)와 「CLAUDE.md 상태 글머리 ②」(:25)를 정의 없이 인용한다. 정의하던 철학 문서와 CLAUDE.md 절은 없다. |
| 중간 | 31-RC54 | `plugins/quality-gates/agents/security-reviewer.md` | #430 — 그대로. agent 15개(QG 4 · SD 11) 모두 tools 를 좁혀 둔다. #506 이 relay-checker 를 지우면 14개다. 이 수는 이슈 글과 지금 맞다. |
| 중간 | 06-RC13 | `plugins/quality-gates/references/docreview-profiles/generic.md` | quality-gates 는 generic 프로필과 run_docreview_codex_reviewer.sh 를 싣지만 이를 쓰는 skill 이 없다. artifact-critique 는 자기 러너(run_artifact_codex_reviewer.sh)를 쓴다. |
| 중간 | 29-RC3 | `plugins/quality-gates/scripts/artifact_max_rounds.sh` | 문서 비평의 라운드 상한(기본 5, 0~10)을 바꾸는 변수인데 README 「Tuning knobs」 · switches.md · SKILL 어디에도 이름이 없다. artifact-critique SKILL:149-156 은 「env clamp, 기본 5」 라고만 한다. |
| 중간 | 31-RC32 | `plugins/quality-gates/scripts/doc_paths.py` | #267 12 — 그대로. 끝난 설계 · 계획 문서가 기본으로 리뷰 diff 에 든다. |
| 중간 | 04-RC14 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 그런 허용 목록은 없다. quality-pipeline SKILL 의 `allowed-tools` 는 `entry_preflight.py` 한 줄뿐이다. 없는 보안 장치를 있다고 적은 주석이다. |
| 중간 | 05-RC8 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 실패 갈래 넷(L159 missing_project_dir · L163 project_dir_unreachable · L168 scratch_dir_uncreatable · L216 prompt_build_failed)이 `codex_failed` 와 `reason` 을 `meta` 아 |
| 중간 | 05-RC9 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 격리 첫 층이 SKILL 의 Bash 허용 목록(이 스크립트만)이라고 적지만 그런 허용 목록은 없다. |
| 중간 | 07-RC1 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 이른 실패 네 갈래(159 missing_project_dir · 163 project_dir_unreachable · 168 scratch_dir_uncreatable · 216 prompt_build_failed)는 최상위에 codex_failed 를 둔 평면 JSON 을 쓴다. 같 |
| 중간 | 07-RC2 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 격리 1층을 SKILL 의 좁은 Bash 허용 목록이 맡는다고 적었지만, SKILL 의 allowed-tools 에는 entry_preflight.py 한 줄뿐이고 이 러너는 없다. 바로 위의 「Replaces agent dispatch (agents/codex-reviewer.md)」 |
| 중간 | 26-RC3 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 실패 넷(missing_project_dir 159 · project_dir_unreachable 163 · scratch_dir_uncreatable 168 · prompt_build_failed 216)은 맨 위 칸 JSON 으로 쓰고, 나머지 실패는 `findings: []` +  |
| 중간 | 42-RC11 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | codex 리뷰는 AGENTS.md 를 끄지만, 신뢰된 프로젝트의 `.codex/config.toml` 이 리뷰 설정에 닿는지는 재지 않았고 그 사실을 알리는 곳도 없다. 실제로 닿는지는 모른다. |
| 중간 | 42-RC5 | `plugins/quality-gates/scripts/secret-scan.py` | 게시 전 비밀값 검사가 코드 펜스와 백틱만 걷고 원문 글자를 본다. HTML 주석 · 굵게 표시 · HTML 엔티티로 쪼갠 키는 검사를 지나가지만 렌더되면 이어져 보인다. |
| 중간 | 42-RC3 | `plugins/quality-gates/scripts/verdict.py` | 차등 테스트를 재지 않은 실행(kill switch · error-axis)도 판정 줄에 「차등 새 실패 0」 으로 나온다. 판정이 `defect` 면 머리에 사유가 붙지 않아, PR 코멘트의 한 줄만으로는 재지 않았다는 사실을 알 수 없다. |
| 중간 | 02-RC9 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 지금 CLAUDE.md 에 없는 조항을 근거로 인용하는 자리가 여럿이다. 실리는 skill(qg SKILL L220 「trivia escape」), qg README L9 · L25, spec-distill README L82 · L154 · L161, 그리고 검사와 테스트 주석 · 실 |
| 중간 | 05-RC2 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | trivia 실행과 걸러진 diff 가 빈 실행도 E6 을 돈다고 적는다. 같은 절의 E6 문단은 그 두 실행만 E6 을 돌지 않는다고 적는다. |
| 중간 | 05-RC3 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | `$resolved_scope_file_count` 의 정의가 Step 4.5 에 있다고 가리키지만 Step 4.5 에는 그 제목이 없다. check-review-scope.sh:7 · :53-54 도 같은 옛 자리를 가리키고, 정직-verdict floor 도 Step 4.5 에 있다 |
| 중간 | 05-RC4 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 기준선을 풀지 못한 실행의 알림 조건이 파일 수 0 을 요구한다. 그 실행의 `files:` 는 `-` 이고 SKILL 은 이를 0 으로 읽지 말라고 하므로, 글자대로면 알림이 거의 뜨지 않는다. |
| 중간 | 05-RC5 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 살아 있지 않은 문서를 근거로 든다. L603-604 는 P11 과 「철학」 문서를, L220 은 「CLAUDE.md trivia escape」 를 가리킨다. 이 파일의 P7 · P8 · P17 · P21 · Law 2 (L51 · 182 · 316 · 920 · 1479 · 1489  |
| 중간 | 25-RC6 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 한 SKILL 안에서 P 가 셋을 뜻한다: 준비 단계 P0–P3(:58–148), 게시 요구 P1–P7(:1476 「P3 · AC15」, :1668), 옛 철학 P11 · P17 · P21(:603 · :1479 · :1634). P3 은 의도 찾기이면서 게시 sink 다. |
| 중간 | 25-RC7 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 사라진 철학 문서를 지금 있는 것처럼 근거로 드는 글이다. 같은 꼴이 spec-distill README:69 「이 플러그인이 instantiate하는 devbrew 철학」 · :79 「철학 P13」 · :129 「philosophy P2」, trivia-escape.md:3,10 「p |
| 중간 | 28-RC12 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 모델이 실행 중 읽는 skill 이 문서 이름 없이 「spec §5」(1475) · 「spec §알려진 한계」(1490)를 가리킨다. 어느 설계인지 알 수 없고 설치본에는 설계 폴더도 없다. |
| 중간 | 53-RC9 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 「철학이 집행 파일로 run_codex_reviewer.sh 를 명시한다」 고 하지만 그 철학 문서가 레포에 없다 |
| 중간 | 05-RC6 | `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md` | 세션 폴더가 매 실행 새로 만들어지고 다음 qg 시작에 지워진다고 적는다(L83 · L90 · L116 끝). 실제로는 `--ensure` 가 있던 폴더를 두고, `## 판정` 이 있을 때만 다시 만든다. |
| 중간 | 07-RC33 | `plugins/quality-gates/tests/e2e-scenarios.md` | 사라진 단계와 agent 이름으로 손 확인 시나리오를 적는다(47 · 56 · 86–131행). 스크립트 43개에는 이런 옛 Phase · 옛 agent 이름이 RC2 의 codex-reviewer.md 말고는 없다. |
| 중간 | 17-RC3 | `plugins/quality-gates/tests/e2e-scenarios.md` | 손 검증 시나리오 문서가 대부분 없는 동작을 기대값으로 적는다. A/A2 의 `outcome: trivia-skipped` · `trivia_kind`, A3 의 「Gate 1 · Quick depth」, E 의 `NEEDS_RESTART` · `gate2_user_choice`, F  |
| 중간 | 18-RC7 | `plugins/quality-gates/tests/e2e-scenarios.md` | 없어진 구조를 설명하는 손 확인 문서다. 머리의 「역사 기록」 표시는 B–F · I 에만 걸려 있어, A · A2 · A3 · H 와 Setup 은 지금 사실처럼 읽힌다. 그대로 따라 하면 다른 결과를 본다. |
| 중간 | 17-RC21 | `plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py` | `commands` 와 `hooks` 는 quality-gates 에 없는 폴더라 아무것도 보지 않는다. 반대로 모델이 읽는 플러그인 레벨 `references/` 는 빠져 있어, 거기에 은퇴한 산출물 이름이 돌아와도 잡지 못한다. |
| 중간 | 17-RC16 | `plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh` | 이름은 frontmatter 인데 그 agent 는 없어졌다. 머리(:3-4)와 PASS 줄은 read-only 샌드박스를 지킨다고 말하지만 본문은 이제 재지 않는다. 남은 것은 없앤 agent 파일의 부재, 러너의 실행 비트, SKILL 어딘가의 kill switch 글자뿐이다. |
| 중간 | 17-RC2 | `plugins/quality-gates/tests/test_no_secret_prompts.py` | docstring 은 「SKILL.md and other persona/agent files」 를 훑는다고 하지만 `agents/*.md` 와 `skills/artifact-critique/SKILL.md` 는 대상에 없다. 패턴도 영어 동사(ask\|prompt\|input\|ente |
| 중간 | 17-RC1 | `plugins/quality-gates/tests/test_plain_readme.sh` | `--emit-scanned` 가 읽은 경로가 아니라 자기 `# guards:` 선언을 그대로 되뱉는다. 그래서 선언과 실제를 견주는 락이 이 파일에는 늘 통과한다. 실제로 선언은 README.md 하나인데 본문은 `scripts/review-diff.sh` 의 출력 칸 수(17)와 머 |
| 중간 | 18-RC3 | `plugins/quality-gates/tests/test_qg_false_clean_floor.sh` | 빈 범위 판정을 테스트 안의 함수로 다시 짜서 그 함수를 잰다. 실제 판정(SKILL Step 4 표와 verdict.py)이 바뀌어도 통과한다. 주석의 「Step 4.5 §5.3」 · 「개수는 모델이 말하는 값」도 지금과 다르다. |
| 중간 | 18-RC13 | `plugins/quality-gates/tests/test_runner_adapters.sh` | 문서의 어댑터 개수를 실제 수와 견주는 검사가, 모델이 읽는 유일한 자리를 보지 못한다. 검색은 한 줄 단위인데 그 문장은 줄이 갈라져 있다. 실제로 견주는 것은 README 두 줄뿐이다. |
| 중간 | 18-RC12 | `plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh` | frontmatter 의 허용 목록을 잰다고 하지만 SKILL 전체를 뒤진다. 본문 언급만으로 양성 검사가 통과하고, 부재 검사는 글자 그대로의 Bash(*) 만 잡는다. |
| 중간 | 18-RC11 | `plugins/quality-gates/tests/test_skill_codex_skip_prose.sh` | grep -E 의 [^\\n] 은 「줄바꿈이 아님」이 아니라 「역슬래시도 글자 n 도 아님」이다. 사유 앞에 n 이 하나라도 든 안내 문장은 이 부재 검사를 빠져나간다. 이 검사에는 「있을 때 잡힌다」는 짝도 없다. |
| 낮음 | 04-RC19 | `plugins/quality-gates/.claude-plugin/plugin.json` | 차등 테스트가 돌리는 것은 「동작이 바뀐 테스트」 가 아니라 「변경에 영향받는 테스트」 다. 동작이 바뀌었는지는 돌린 뒤에야 안다. |
| 낮음 | 04-RC10 | `plugins/quality-gates/README.md` | 트리가 있는 파일을 많이 빠뜨린다. 판정을 내는 `verdict.py`, 합성기, codex 러너, e2e 스크립트처럼 본문이 여러 번 부르는 파일도 없다. |
| 낮음 | 04-RC11 | `plugins/quality-gates/README.md` | 값이 하나 더 있다. 지금은 `default` · `design` · `docreview` 셋이다. |
| 낮음 | 04-RC12 | `plugins/quality-gates/README.md` | GC 는 `result.md` 의 시각만 보지 않는다. 폴더 자신과 그 아래 모든 항목 가운데 가장 새 mtime 을 쓴다. 마커라는 말은 맞다. |
| 낮음 | 04-RC13 | `plugins/quality-gates/README.md` | 금지는 frontmatter 가 아니라 agent 본문의 `## Forbidden` 절에 있다. 본문 지시라서 기계가 막는 장치도 아니다. |
| 낮음 | 04-RC22 | `plugins/quality-gates/README.md` | trivia 가 아니어도 codex 를 부르지 않는 길이 있다. 문서를 뺀 리뷰 diff 가 비면 리뷰어를 하나도 부르지 않는다고 같은 README 336행이 적는다. |
| 낮음 | 04-RC23 | `plugins/quality-gates/README.md` | 첫 문장은 일반 규칙인데 같은 문단이 「리더가 Sonnet · Haiku 면 표 그대로 띄운다」 고 한다. 구현이 낮추는 경우는 리더 Opus · 표 Fable 하나뿐이다. |
| 낮음 | 04-RC29 | `plugins/quality-gates/README.md` | 27-31 · 132 · 139-140행이 영어 문장이라 「레포 문서는 한국어로 쓴다」 규칙과 어긋난다. |
| 낮음 | 04-RC30 | `plugins/quality-gates/README.md` | 리뷰어 표가 SKILL 의 표를 다시 적는다. 원칙 절도 `security-reviewer` 의 `tools:` 허용 목록을 11행과 22행에 두 번 적고, 18 · 59행은 지난 판의 경위를 CHANGELOG 처럼 길게 푼다. |
| 낮음 | 04-RC4 | `plugins/quality-gates/README.md` | RC3 의 `--ensure` 길에서는 공지가 나오지 않는다. 공지 코드가 그 조기 종료 뒤에 있다. |
| 낮음 | 04-RC5 | `plugins/quality-gates/README.md` | 실제로는 GC 요약이 stdout 으로 나온다. |
| 낮음 | 04-RC9 | `plugins/quality-gates/README.md` | 같은 README 의 120행 「없음」(설치된 Hook)과 407행 「이 플러그인에는 훅이 없어」 와 어긋난다. |
| 낮음 | 07-RC9 | `plugins/quality-gates/README.md` | README 는 GC 진단이 stderr 로 간다고 하지만 qg-gc.py 는 stdout 에 쓰고, 그 머리 주석도 stdout 이라 한다. |
| 낮음 | 15-RC10 | `plugins/quality-gates/README.md` | 실제로 쓰는 docreview 값이 빠지고 아무도 안 쓰는 design 이 적혀 있다. |
| 낮음 | 25-RC12 | `plugins/quality-gates/README.md` | 사라진 철학 번호(P2 · P4 · P5 · P8 · P12 · P14 · P17 · P18 · P21 · P22 · P23, former AP5/AP9, C66)와 지난 설계 번호(LD3 :37 · LD5 :41 · LD7 :49,:65 · C4 :61 · G3 :60 · §6.4.3 |
| 낮음 | 29-RC1 | `plugins/quality-gates/README.md` | GC 진단이 stderr 로 나간다고 적혀 있지만 코드는 stdout 에 쓴다. |
| 낮음 | 29-RC13 | `plugins/quality-gates/README.md` | 이 절이 끄기 변수의 정본이라고 하지만, 도구가 읽고 테스트가 README 표와 맞춰 보는 정본은 switches.md 다. 이 절에는 표의 은퇴 행이 없고, 표에 없는 SPEC_CONFORMANCE 가 있다. |
| 낮음 | 29-RC8 | `plugins/quality-gates/README.md` | qg 와 spec-distill(README:360)은 훅이 없는데 「skill 과 훅이 함께 꺼진다」 고 적는다. |
| 낮음 | 30-RC6 | `plugins/quality-gates/README.md` | 재지 않았다고 하는데 같은 파일 464-465 는 `env` 가 세션 환경 변수로 실린다는 실측(2.1.303 · 헤드리스)을 댄다. 같은 문장이 spec-distill README:362 · project-init README:90 에도 있다. |
| 낮음 | 04-RC28 | `plugins/quality-gates/agents/artifact-critic.md` | 문서 이름 없이 절 번호만 적어 어느 문서인지 알 수 없다. 옛 설계문서의 절로 보인다. |
| 낮음 | 04-RC15 | `plugins/quality-gates/agents/security-reviewer.md` | 파이프라인에 Phase 가 없다. 지금 이름은 Step 3 의 보안 각도다. 3행과 25행 둘 다 그렇고, qg 의 agents · references · scripts · skills 에서 `Phase <숫자>` 는 이 둘뿐이다. |
| 낮음 | 05-RC25 | `plugins/quality-gates/agents/security-reviewer.md` | 지금 파이프라인에 없는 「Phase 1」 을 자기 자리로 적는다(L3 · L25). L121 은 쓰기 도구가 frontmatter 에서 금지됐다고 적는데, 실제로는 허용 목록에 없을 뿐이다. |
| 낮음 | 18-RC4 | `plugins/quality-gates/agents/security-reviewer.md` | agent 설명과 역할 문장이 「Phase 1」을 이름 붙이지만 지금 파이프라인에는 Phase 번호가 없다(Step 이름을 쓴다). test_gate_era_prose_absent.sh:42-45 가 이 옛 낱말을 줄째 고정한다. |
| 낮음 | 25-RC2 | `plugins/quality-gates/agents/security-reviewer.md` | 설명 칸(:3)과 본문 첫 줄(:25)이 자기를 「Phase 1」이라 하지만 지금 파이프라인은 Step 으로 나뉘고 Phase 가 없다. |
| 낮음 | 04-RC17 | `plugins/quality-gates/dependencies.md` | README 402행은 의존마다 없을 때의 동작이 이 문서에 있다고 하지만, README 409행이 드는 `curl` · `pgrep`/`ps` · 브라우저 MCP 와 선택 의존인 codex 의 행이 없다. codex 는 README 「사전 요건」 에도 없다. |
| 낮음 | 04-RC18 | `plugins/quality-gates/dependencies.md` | `python3` 가 없으면 의존 확인까지 가지 못한다. 그 앞의 사전 검사 줄이 `python3` 로 돌아 플랫폼이 호출을 끊는다고 README 421행이 적는다. |
| 낮음 | 04-RC26 | `plugins/quality-gates/references/docreview-profiles/generic.md` | 설치본에 실리지만 실행 중 읽는 곳이 없다. qg 의 skill · 스크립트에서 이 경로를 부르는 자리가 0건이고, README 도 테스트만 읽는다고 적는다. |
| 낮음 | 04-RC31 | `plugins/quality-gates/references/e2e.md` | 가리키는 규칙은 위가 아니라 바로 아래 50행에 있다. |
| 낮음 | 05-RC15 | `plugins/quality-gates/scripts/angles.py` | 각도 상태 `folded_into:<수행자>` 와 자기 판정 검사(`check_self_adjudication`)는 SKILL 이 쓰는 값에서는 걸릴 수 없다. 합성기는 검사를 부르지만 판정 각도는 늘 `filled` 다. angles.py · scope_tuple.py 의 명령줄 진입 |
| 낮음 | 07-RC14 | `plugins/quality-gates/scripts/artifact_max_rounds.sh` | E3 이 라운드 상한을 동의 문구에 싣는다고 하지만, 지금 E3 은 규모를 알리기만 하고 지출 승인을 묻지 않는다. |
| 낮음 | 07-RC13 | `plugins/quality-gates/scripts/artifact_path_auth.py` | 코드 파이프라인 SKILL 의 realpath 가드를 본떴다고 하지만 그 SKILL 에는 realpath 가드가 없다. 파이프라인은 이제 코드를 고치지 않는다. |
| 낮음 | 07-RC7 | `plugins/quality-gates/scripts/build_codex_prompt.py` | docstring 두 자리(5–6행 · 16–19행)가 str.replace 로 바꿔 넣는다고 하지만, 코드는 한 번에 도는 re.sub 이고 코드 주석이 그 까닭까지 적는다. |
| 낮음 | 07-RC8 | `plugins/quality-gates/scripts/check-review-scope.sh` | 정직 판정 바닥(floor)과 「Resolved-scope file count」 정의가 SKILL Step 4.5 에 있다고 세 자리(7 · 10 · 53–54행)에서 말한다. 지금 정의는 Step 1b, 바닥은 Step 4 표의 `--reason scope-empty` 행이고, Ste |
| 낮음 | 07-RC22 | `plugins/quality-gates/scripts/discover-spec.sh` | `--base` 는 테스트만 쓴다. SKILL 과 codex 러너는 인자 없이 부르거나 `--range` 만 넘긴다. |
| 낮음 | 07-RC29 | `plugins/quality-gates/scripts/extract_codex_artifact_yaml.py` | docstring 스스로 실제 codex 출력에 없는 꼴이라 한 대체 갈래가 남아 있다. extract_text 는 codex_jsonl.extract_last_agent_message 와 같은 일을 하는데, codex_jsonl.py docstring 이 이미 아는 예외로 적어 두었다 |
| 낮음 | 04-RC25 | `plugins/quality-gates/scripts/publish-comment.sh` | `--base` 를 주는 호출자를 찾지 못했다. 게시 펜스는 `--body-file` 만 넘기고, qg 폴더 검색에서 쓰는 테스트도 없었다. |
| 낮음 | 05-RC16 | `plugins/quality-gates/scripts/publish-comment.sh` | `--base` 를 넘기는 곳을 찾지 못했다. discover-spec.sh:16 의 `--base` 도 테스트만 쓴다(README.md:371 에는 사용법으로 적혀 있다). |
| 낮음 | 07-RC21 | `plugins/quality-gates/scripts/publish-comment.sh` | `--base` 를 넘기는 곳이 없다. SKILL 은 `--body-file` 만 넘기고, 이름에 publish 가 든 테스트에도 없다. |
| 낮음 | 07-RC31 | `plugins/quality-gates/scripts/publish-comment.sh` | gh 실패 글을 가르는 정규식과 안내가 discover-spec.sh 와 이 파일에 따로 있다. gh 글이 바뀌면 한쪽만 고쳐질 수 있다. |
| 낮음 | 31-RC38 | `plugins/quality-gates/scripts/publish-comment.sh` | #361 둘째 — 그대로. 게시 쪽 요구를 다룬 변경을 찾지 못했다. |
| 낮음 | 31-RC43 | `plugins/quality-gates/scripts/publish-comment.sh` | #377 여섯의 6 — 그대로지만 쪽을 다 읽어 결과는 맞다. |
| 낮음 | 07-RC27 | `plugins/quality-gates/scripts/qg-gc.py` | 4.x · 9.x 가 남긴 폴더를 치우는 표지다. 주석은 「4.x 잔여가 전부 TTL 을 지나간 뒤 지운다」 고 했고 기본 TTL 은 24시간이다. 다만 그 뒤로 qg 를 한 번도 안 돌린 저장소에는 폴더가 남아 있을 수 있다. |
| 낮음 | 14-RC21 | `plugins/quality-gates/scripts/qg-gc.py` | 옛 qg 가 남긴 세션 폴더를 알아보고 치우려고 옛 표지 파일 이름 넷(`files.md` · `publish-eligible.md` · `pipeline.md` · `runtime-evidence.md`)을 계속 센다. 주석이 걷는 조건을 「4.x 잔여가 전부 TTL 을 지나간 뒤」  |
| 낮음 | 42-RC9 | `plugins/quality-gates/scripts/qg-worktree.sh` | qg 실행이 끝나기 전에 죽으면 `${TMPDIR:-/tmp}/qg-memo.XXXXXX` 폴더가 남고, 다음 실행의 시작 정리가 이것을 치우지 않는다. |
| 낮음 | 05-RC14 | `plugins/quality-gates/scripts/qg_nonce.py` | 묶음 사본을 만드는 `split` 하위 명령을 테스트만 부른다. 이 일은 `gen_files.py slot --paths-file` 이 한다. |
| 낮음 | 07-RC23 | `plugins/quality-gates/scripts/qg_nonce.py` | `split` 하위 명령은 테스트만 부른다. 칸 사본 나누기는 `gen_files.py slot --paths-file` 이 맡고, 그쪽은 select_chunks 를 바로 쓴다. |
| 낮음 | 18-RC2 | `plugins/quality-gates/scripts/qg_nonce.py` | split 하위 명령을 부르는 곳이 테스트뿐이다. test_qg_nonce.py 의 98–193행 · 219–225행은 아무도 쓰지 않는 길을 잰다. |
| 낮음 | 07-RC11 | `plugins/quality-gates/scripts/resolve-topic.sh` | 이미 있는 소비자를 앞으로 올 PR4 로 말한다(13 · 199행). 받는 옵션 `--seal <commit>` 은 머리 Subcommands 와 usage 줄(39행)에 없다. |
| 낮음 | 07-RC25 | `plugins/quality-gates/scripts/review-diff.sh` | 반복 번호 옵션인데 파이프라인은 늘 `--iter 1` 이다. 파일 이름 `review-i1.*` 과 qg_nonce.py 의 `review-i1` 고정도 같은 자취다. |
| 낮음 | 07-RC30 | `plugins/quality-gates/scripts/review-diff.sh` | 등록된 git worktree 인지 보는 코드가 둘이고 규칙이 다르다. 여기는 pwd -P 글자 비교뿐이고 목록을 못 얻으면 「등록 안 됨」 이다. qg-worktree.sh 는 같은 파일 비교(-ef)도 하고, 목록 실패를 rc 2 로 가른다. |
| 낮음 | 46-RC19 | `plugins/quality-gates/scripts/review-diff.sh` | 경로 중간에 심볼릭 링크가 있는 worktree 를 등록된 것으로 알아보는 처리에 테스트가 없다. |
| 낮음 | 07-RC28 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 13.0.0 에서 없앤 스위치의 알림이 러너 안에 따로 있고, 은퇴 스위치를 모으는 switches.md 표에는 이 이름이 없다. 은퇴 스위치를 알리는 길이 둘로 갈렸다. |
| 낮음 | 07-RC3 | `plugins/quality-gates/scripts/run_codex_reviewer.sh` | 사라진 Tier A/B 구조를 SKILL 의 인용처럼 싣는다. 지금 SKILL 에는 Tier 낱말이 없고, codex 는 different-premise 각도다. |
| 낮음 | 07-RC24 | `plugins/quality-gates/scripts/scope_tuple.py` | 명령줄 진입점을 부르는 곳이 테스트에도 없다. 합성기와 테스트는 모듈로 불러온다. angles.py 의 명령줄(`--angles`)은 테스트만 부른다. |
| 낮음 | 07-RC15 | `plugins/quality-gates/scripts/secret-scan.py` | 오케스트레이터가 이 줄로 거른다고 하지만, 거르는 것은 게시 스크립트다. |
| 낮음 | 04-RC20 | `plugins/quality-gates/scripts/setup-qg.sh` | `--plan` 이 없어진 판이 갈린다. 도움말과 16행 주석은 v10, README 330행은 13.0.0 이라 적는다. |
| 낮음 | 05-RC26 | `plugins/quality-gates/scripts/setup-qg.sh` | 없어진 인자마다 한 줄을 알린다고 도움말이 말하지만, `--ensure` 가 있던 폴더를 발견하면 그 줄을 내기 전에 0 으로 끝난다. 끝나지 않은 앞 실행이 있는 세션에서는 알림이 빠진다. |
| 낮음 | 07-RC10 | `plugins/quality-gates/scripts/setup-qg.sh` | 머리 글이 두 가지만 한다고 하지만 잠금 자리 파일(suite-lock-path.txt)도 쓰고, 앞 실행의 e2e 앱도 내리고, TTL GC 도 돌린다. |
| 낮음 | 07-RC26 | `plugins/quality-gates/scripts/setup-qg.sh` | v9 · v10 에서 없앤 인자(review · runtime · both · --skip-runtime / branch <name> · --reset · --gc · --pr-url · --plan)의 안내 갈래와 옛 폴더 baseline-cache 예약이 v19 에도 남아 있다. 지 |
| 낮음 | 07-RC17 | `plugins/quality-gates/scripts/synthesize_artifact_findings.py` | 스키마의 출처로 이름 없는 계획 문서를 가리켜 따라갈 수 없다. |
| 낮음 | 05-RC28 | `plugins/quality-gates/scripts/synthesize_findings.py` | 머리의 옵션 목록에 `--recritic-slot` 이 없다. SKILL 은 이 옵션을 합성 펜스마다 네 번 넘긴다. |
| 낮음 | 07-RC12 | `plugins/quality-gates/scripts/synthesize_findings.py` | docstring 의 입력 목록에 `--recritic-slot` 이 빠졌다. SKILL 의 두 합성 펜스가 이 옵션을 네 번씩 넘기고, 재비판자를 죽은 것으로 셀지 이 값이 정한다. |
| 낮음 | 07-RC32 | `plugins/quality-gates/scripts/synthesize_findings.py` | 작은 중복 셋이다. _has_plain 이 두 합성기에, 세션 id 문법이 setup-qg.sh:187 과 qg-gc.py:26 에, root_escapes 가 셸(setup-qg.sh:232)과 파이썬(gc_common.py:64)에 있다. 뒤의 둘은 주석이 서로를 가리킨다. |
| 낮음 | 04-RC24 | `plugins/quality-gates/scripts/verdict.py` | `--prior` 와 `prior_of` 를 부르는 곳은 테스트뿐이다. 코드가 스스로 옛 길이라고 적는다. |
| 낮음 | 05-RC13 | `plugins/quality-gates/scripts/verdict.py` | 앞 iteration 의 판정을 잇는 `--prior` 를 부르는 곳이 없다. 스크립트 자신도 SKILL 이 더 부르지 않는다고 적는다. |
| 낮음 | 07-RC19 | `plugins/quality-gates/scripts/verdict.py` | `--prior` 와 prior_of() 는 테스트만 쓴다. docstring 도 「SKILL 은 더 부르지 않는다」 라 적었다. 설명의 「마지막 iteration」 은 없어진 반복 구조의 말이다. |
| 낮음 | 07-RC20 | `plugins/quality-gates/scripts/verdict.py` | 없앤 옵션 둘의 이름을 짚어 거절하는 갈래다. 부르는 글이 이 옵션을 더 넘기지 않아 테스트만 지나간다. 지워도 일반 오류로 같은 rc 2 가 난다. |
| 낮음 | 14-RC2 | `plugins/quality-gates/scripts/verdict.py` | 합성기 출력에서 판정을 잇던 옛 호출 길이다(:299 · :322 · :333-338). 자기 주석이 skill 은 부르지 않는다고 적는다. 들어온 판은 확인하지 못했다. |
| 낮음 | 17-RC23 | `plugins/quality-gates/scripts/verdict.py` | 부르는 skill · 스크립트가 없는 CLI 인자를 테스트만 살려 둔다. test_e2e_verdict.sh:93-120 이 이 인자의 오류 갈래를 십여 개 재고, 구역 밖 test_v1_verdict_line.sh:100 도 쓴다. |
| 낮음 | 31-RC40 | `plugins/quality-gates/scripts/with-suite-lock.sh` | #377 여섯의 2 · 3 — 그대로. 겹침 기록 쓰기 실패와 옛 지적 목록 지우기 실패를 알리지 않는다. |
| 낮음 | 04-RC33 | `plugins/quality-gates/skills/artifact-critique/SKILL.md` | 구역 밖 관찰이다. 산출물을 작업 폴더에 두지 않는다고 적으면서 335행 등은 이 파일들을 상대 경로로 쓴다. |
| 낮음 | 25-RC9 | `plugins/quality-gates/skills/artifact-critique/SKILL.md` | 지적 꼴을 「§10」으로 부르는데 이 플러그인 어디에도 10절이 없다. 자리는 이 SKILL :47,231,292,297,315(둘은 dispatch 프롬프트 안), artifact-critic.md:3,45, artifact-adversarial.md:55, qg README:36 이 |
| 낮음 | 04-RC21 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 제목의 판 번호가 지금 판(19.11.1)과 다르다. |
| 낮음 | 04-RC27 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 파이프라인이 한 번 보고 끝나는 흐름이 된 뒤 이 값은 늘 1 이다. 되풀이하던 때의 흔적이고, README 338 · 342행도 `review-i<N>` 으로 적는다. |
| 낮음 | 05-RC10 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 게시 펜스의 `OUTCOME` 은 늘 `finished` 다. 그래서 L1566-1573 의 「게시 안 함 — OUTCOME 이 형식 밖이다」 는 모델이 잘못 옮겨 적었을 때만 닿는다. 결과가 여럿이던 때의 흔적으로 보인다. |
| 낮음 | 05-RC11 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 결과 줄을 검사하는 약 40줄이 세 펜스(L1194-1250 · L1278-1314 · L1351-1387)에 거의 그대로 되풀이된다. 뒤의 두 펜스는 리뷰 · 차등 · e2e 줄도 받아 검사하지만, 두 실행에는 범위 줄만 온다고 같은 파일이 적어 그 갈래들은 쓰이지 않는다. L1156 |
| 낮음 | 05-RC20 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 실행 내내 들고 있으라는 값 가운데 `$branch_ahead_count` · `$worktree_dirty` · `$base` 는 뒤에서 쓰이지 않는다. |
| 낮음 | 05-RC21 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 제목의 판이 설치본의 판과 다르다. 판을 올릴 때마다 어긋난다. |
| 낮음 | 05-RC22 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | `boot rc=5` 갈래가 찾으라는 `stop-failed:` 줄은 나올 수 없다. boot 가 부르는 정리가 출력을 버린다. |
| 낮음 | 05-RC23 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 감지기가 받는 인증 길 셋 가운데 `OPENAI_API_KEY` 를 안내하지 않는다. |
| 낮음 | 05-RC24 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 요구 번호가 테스트 이름에도 있다고 적지만 대부분 그렇지 않다. L1668 의 게시 요구 번호 P1–P7 은 같은 파일의 Preflight P0–P3(L58-148)과 원칙 번호 P3 · P7(L182 · L1476)과 이름이 겹쳐, 「P3」 가 세 가지를 뜻한다. |
| 낮음 | 05-RC27 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 지난 작업의 진행 상태(「이 사이클 범위 밖」)가 실행 지침에 남아 있다. 실행하는 모델이 할 일은 없다. |
| 낮음 | 18-RC16 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 한 실행은 한 번 지나는데 여러 번 돌던 때의 장치와 말이 남았다. 이 지우기 펜스는 P2 가 이미 지운 두 파일을 다시 지운다. test_review_scope_composition.sh:166-195(「N>1 의 빈 diff 반복」 · stale-from-iter-1), test_t |
| 낮음 | 25-RC10 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 「spec §5」(:1475) · 「spec §알려진 한계」(:1490)가 어느 문서인지 경로를 대지 않는다. AC9 :169 · C1 :144,:204 도 풀 곳이 없고, AC15(:1476 · :1642 · :1670)는 색인 줄이 뜻을 준다. |
| 낮음 | 25-RC19 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | qg 안에서 R 과 E 가 겹친다. R1–R6 은 SKILL 의 규칙이면서 differential-test.md 의 R1–R24 이기도 하고(R4 가 한쪽은 비밀값, 한쪽은 종료 코드), E1–E3 은 요구(:97 · :1640 · :1665–1667)이면서 e2e 걸음 E0–E6(:1 |
| 낮음 | 25-RC5 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 요구 색인이 P1–P7 의 자리로 publish-comment.sh 와 secret-scan.py 를 대지만, 앞의 것에는 P2 · P7 이 없고 뒤의 것에는 하나도 없다. 본문이 규칙으로 인용하는 P7(:182 · :920 · :1489 · :1635)의 뜻은 「데이터로 다룬다」는 그 |
| 낮음 | 26-RC11 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 제목의 판이 설치 판과 다르다. SKILL.md 가운데 판을 적은 곳은 여기뿐이고, plugins · shared · tools 의 py · sh 에서 이 글자를 재는 곳은 찾지 못했다. |
| 낮음 | 26-RC32 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 감시줄 표 넷째 행의 「정책 설정과는 무관하다.」 가 여섯 SKILL.md 에는 있고 quality-pipeline 30 · artifact-critique 29 · epic-conductor 31 에는 없다. 진입 단계 블록에서 찾은 유일한 갈라짐이다. |
| 낮음 | 31-RC27 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | #267 3 · 8 · 15 — 할 일 아님. 3 은 plugin-audit 삭제(#403), 15 는 고치기 반복 삭제로 대상이 없고, 8 은 「나누지 않는다」 로 정해졌다. |
| 낮음 | 31-RC28 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | #267 5 · 6 — 그대로. 동시 agent 대기열도, 큰 실행 전 범위를 고르는 질문도 없다. 묶음(#452)이 생겨 필요는 줄었다. |
| 낮음 | 31-RC30 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | #267 10 — 꼴은 그대로지만 부딪히는 답을 다루는 규칙(:893, :895)이 생겨 문제는 거의 풀렸다. #361 첫째와 겹친다. |
| 낮음 | 31-RC37 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | #361 첫째 — 그대로. 낮춘 지적 질문 글은 말투 걷기 로드맵 E11 의 범위에 든다. |
| 낮음 | 36-RC7 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 반복이 사라진 뒤에도 qg 는 늘 1 인 번호를 나른다. review-diff.sh 의 --iter 와 diff-test-results.py 의 --iter, 파일 이름 i<N> 이고 SKILL.md 에만 review-i1 이 수십 번 나온다. 2026-11-24 에 받지 않기로 정한  |
| 낮음 | 41-RC4 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` | 실행 임시 폴더를 지우지 못해도 그 경로 기록은 지워, 남은 폴더를 다시 찾을 수 없다. 383행은 기록을 새 경로로 덮어써, 한 실행에서 펜스가 두 번 돌면 첫 폴더를 잊는다. 같은 뿌리: 1450행. |
| 낮음 | 05-RC12 | `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md` | 한 실행이 여러 번 돌던 때의 장치가 남아 있다. 메모는 실행마다 새로 만들어지고 기준선은 한 번만 돌아서, D4 의 `pending` 은 늘 모든 unit 을 낸다. `--iter 1` · `*-i1.*` 이름과 diff-test-results.py:9-10 의 「iteration 사 |
| 낮음 | 05-RC19 | `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md` | 없어진 「Stop」 선택지를 종료 경로로 적는다. 같은 파일 D7 표(L309)의 머리는 「`verdict.py` 에」 인데 바로 위 글과 SKILL 은 합성기에 싣는다고 한다. |
| 낮음 | 04-RC16 | `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md` | `failed: <사유>` 줄이 목록에 없다. 게시 펜스는 `failed:` 줄도 result.md 에 적는다. |
| 낮음 | 05-RC7 | `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md` | `## 게시` 절에 올 수 있는 줄 목록에 `failed: <사유>` 가 빠져 있다. |
| 낮음 | 31-RC31 | `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md` | #267 11 — 그대로. 판정 보고서에 요약 절이 없다. 지휘 쪽 qg-review.md 「결과 글」 이 일부를 대신한다. |
| 낮음 | 04-RC8 | `plugins/quality-gates/switches.md` | README 512행은 이 변수를 제거된 끄기 변수로 싣지만 `switches.md` 와 「끄는 길」 표에는 없다. 그래서 켜 두어도 다른 은퇴 변수와 달리 진입 첫머리에 「더 듣지 않는다」 줄이 나오지 않고, codex 러너의 stderr 한 줄로만 알려진다. |
| 낮음 | 14-RC17 | `plugins/quality-gates/switches.md` | 은퇴한 끄기 변수를 알리는 자리가 둘로 갈라졌다. 대부분은 switches.md 표를 진입 검사가 읽어 알리는데, `DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE`(qg 13.0.0, 2026-10-11 에 제거)는 표에 없고 codex 러너가 따로 |
| 낮음 | 17-RC4 | `plugins/quality-gates/tests/e2e-scenarios.md` | 자동 end-to-end 도구가 없다고 하지만 레포에 플러그인 eval 실행기가 있다. |
| 낮음 | 30-RC14 | `plugins/quality-gates/tests/e2e-scenarios.md` | qg 가 부르지 않는 feature-dev 설치를 요구하고, 옛 브랜치 · 「23 tests pass」 · v1.5.0 시나리오를 따라 하라고 한다. 머리말은 B–F · I 의 scout 서술만 역사라고 밝힌다. |
| 낮음 | 17-RC5 | `plugins/quality-gates/tests/fixtures/baseline_capture_README.md` | 끝내 만들지 않은 기준 fixture 의 미룸 메모다. 가리키는 fixture 도 읽는 테스트도 없고, 없는 `/qg` · scout · `phase1_agents` 로 절차를 적는다. e2e-scenarios.md 에서 따왔다는 인용문도 지금 원문과 다르다. |
| 낮음 | 18-RC8 | `plugins/quality-gates/tests/fixtures/baseline_capture_README.md` | 찍지 않은 기준선을 왜 미뤘는지 적은 글이다. 가리키는 곳은 CHANGELOG 의 옛 항목뿐이고, 쓰는 테스트가 없다. scout · phase1_agents · /qg 처럼 없어진 것을 근거로 든다. |
| 낮음 | 17-RC6 | `plugins/quality-gates/tests/fixtures/security-reviewer/` | 두 diff.patch 는 읽는 곳이 없다. 옆의 `expected/sql-concat.schema.yaml` 은 test_security_reviewer_behavior.py 가 열지만, 그 파일에 confidence 키가 없는지만 본다 — 어떤 리뷰 출력과도 견주지 않아 고정 파일이 |
| 낮음 | 17-RC17 | `plugins/quality-gates/tests/harness/test_skill_orchestration_behavior.sh` | 오래전에 걷은 표면의 이름 여덟(:353 셋 · :364 셋 · :400 · :433)이 SKILL 에 없는지만 재는 단언이 양의 짝 없이 남아 있다. :437 의 실패 글 「verifier 가 Write 보유」 는 없는 agent 를 현재형으로 말한다. |
| 낮음 | 17-RC19 | `plugins/quality-gates/tests/lib/codex_observation.sh` | 기본값이 레포 루트가 아니라 plugins/ 로 풀린다(tests/lib 에서는 `..` 가 넷 필요하다). 지금은 쓰는 다섯 곳이 모두 OBS_REPO 를 먼저 넣어 드러나지 않는다. 주석 「호출자(4개 소비자)」(:54)는 지금 다섯이고, spike 가 fixture 를 쓴다는 「: |
| 낮음 | 17-RC20 | `plugins/quality-gates/tests/lib/reconstruct-skill.sh` | 주석의 실측값이 낡았다. SKILL.md 는 1,600줄이 넘고, 예로 든 `state-file-format.md#history` 링크는 없으며, 「실측 4곳」(:107)인 Read references 줄은 지금 스무 곳 안팎이다. |
| 낮음 | 17-RC7 | `plugins/quality-gates/tests/mocks/mock-codex-hang.sh` | 어디에서도 부르지 않는다. `mock-codex-auth-stderr.sh` · `mock-codex-bad-json.sh` · `mock-codex-exit1.sh` 도 mock 으로 쓰는 테스트가 없고, test_codex_copies_agree.sh 가 spec-distill 의  |
| 낮음 | 18-RC9 | `plugins/quality-gates/tests/mocks/mock-codex-hang.sh` | 가짜 codex 넷을 실제 시험 재료로 쓰는 테스트가 없다. hang 은 어디서도 부르지 않는다. 나머지 셋은 test_codex_copies_agree.sh 가 spec-distill 쪽 사본과 출력이 같은지 견줄 때만 쓰인다. |
| 낮음 | 26-RC22 | `plugins/quality-gates/tests/mocks/mock-codex-hang.sh` | 가짜 codex 파일 여덟 개를 codex 대신 쓰는 테스트가 없다. auth-stderr · bad-json · exit1 세 쌍은 두 플러그인의 내용이 같은데, 이것을 읽는 곳은 두 사본이 같은지 재는 락뿐이다. qg 의 hang 과 spec-distill 의 valid-json 은 |
| 낮음 | 17-RC29 | `plugins/quality-gates/tests/spike/test_codex_json_extraction.sh` | 지금 CLAUDE.md 에 없는 문구를 인용한다. :195 의 「Halt before Task 4.」 는 끝난 계획의 단계 번호라 읽는 사람이 무엇을 멈출지 알 수 없다. |
| 낮음 | 17-RC31 | `plugins/quality-gates/tests/test_agent_color.sh` | 레포 루트로 옮기지 않고 상대 경로를 써서 다른 폴더에서 돌리면 실패한다. test_artifact_adversarial_frontmatter · test_artifact_critic_frontmatter · test_artifact_path_auth · test_classify_art |
| 낮음 | 17-RC22 | `plugins/quality-gates/tests/test_agent_frontmatter_keys.sh` | agent 수가 낡았다 — 지금 15개다(quality-gates 4 · spec-distill 11). :417, test_agent_tools_lock_mutation.sh:94 · :162 도 17개라 한다. 같은 mutation 파일 :192 의 「실 agent 2개 모두 `[] |
| 낮음 | 17-RC32 | `plugins/quality-gates/tests/test_agent_model_mutation.sh` | 변이 대상 agent 파일을 바꾸는 일이 이미 열린 PR 에 있다. 새로 다룰 것은 없다. |
| 낮음 | 17-RC26 | `plugins/quality-gates/tests/test_artifact_critic_frontmatter.sh` | 읽기 전용 `tools:` 와 model 키 부재를 레포 전체 락과 겹쳐 잰다. test_artifact_critique_truths.sh 는 adversarial 의 tools 를, harness/test_skill_orchestration_behavior.sh 는 code-recri |
| 낮음 | 17-RC18 | `plugins/quality-gates/tests/test_codex_backward_compat.sh` | 원장이 0건이라 셋째 확인은 아무 테스트도 다시 돌리지 않고, 넷째 확인은 이 장치 자신을 가짜 원장으로 시험한다. 장치 전체(약 180줄)가 빈 목록을 위해 돈다. 파일 이름 「backward_compat」 은 하는 일과 맞지 않고, 확인 번호가 3 · 4 부터 시작한다. :29 가  |
| 낮음 | 17-RC9 | `plugins/quality-gates/tests/test_codex_dispatch_invariant.sh` | SKILL 에서 사라진 말 「Tier B」 로 불변식을 부른다. scripts/run_codex_reviewer.sh:9 의 「Tier B」 주석과 harness/test_skill_orchestration_behavior.sh:315 의 「the Review gate」 도 같은 잔재다 |
| 낮음 | 17-RC28 | `plugins/quality-gates/tests/test_codex_gate_observation.sh` | 같은 파일 :75-76 이 intent-sync 의 codex 게이트를 걷었다고 적는데 라벨 갈래는 남아 닿지 않는다. |
| 낮음 | 17-RC33 | `plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh` | brief 빌더가 없어진 뒤 늘 빈 값만 받는 `axis` 인자가 남아 있다. test_e2e_docs.sh:73 의 주석도 같은 파일이 없다고 단언하는 옛 「리뷰·테스트부터 다시 · Retry」 걷기를 말한다. |
| 낮음 | 17-RC8 | `plugins/quality-gates/tests/test_codex_result_banner.sh` | 머리와 창 추출기 주석이 `## Review gate` 번호 목록 · `**Tier C` · `**Step 4.5` 를 지금 SKILL 의 구조로 설명하지만 셋 다 없다. 창의 둘째 종료 후보(`^ \\*\\*`)를 둔 이유도 그 구조에서 왔다. 재는 절 `#### codex 결과 판정 |
| 낮음 | 17-RC13 | `plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh` | 「트리거는 러너마다 다르다」 설명이 같은 파일의 다른 자리와 어긋난다. 두 러너는 이제 `:-` 대체값을 갖고(:383 이 그것을 단언), 중단 트리거는 셋 다 SIGTERM(run_until_aborted)이다. docreview 러너를 빈 추출기로 바꿔치기한다는 설명도 실제 C 절과 |
| 낮음 | 17-RC14 | `plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh` | 큰따옴표 안의 백틱이 명령 치환으로 돌아, 실패할 때 메시지의 `set -u` 글자가 사라진다(하위 셸에서 돌아 테스트 자체에는 영향이 없다). test_artifact_codex_reviewer.sh:181 도 같다. 두 파일의 `\"\"$tmp/fbbin\"\"` 꼴(:368 이하  |
| 낮음 | 17-RC15 | `plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh` | 두 테스트가 백스톱이 못 된다는 설명이 낡았다. test_sandbox_enforced.sh 는 mock codex 의 실제 인자를 관측하고, test_codex_reviewer_frontmatter.sh 는 샌드박스 글자를 더 재지 않는다. :108 의 「위 61행」 도 밀린 줄번호다 |
| 낮음 | 46-RC10 | `plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh` | #437 의 빈칸 셋이다. (가) 중단 칸이 중단 사유를 확인하지 않아 다른 까닭으로 끝나도 통과한다. (나) 임시 폴더 정리 테스트에 RV 기록 쓰기 실패 칸이 없다. (다) 같은 테스트에 P2 줄의 `qg-run.` 가드 칸이 없다. |
| 낮음 | 41-RC7 | `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` | 바뀐 소스에서 `foo_test.py` · `bar.spec.ts` 이름의 테스트를 찾는 규칙과, `# guards:` 를 머리 30줄에서만 읽는 규칙을 직접 확인하는 케이스를 찾지 못했다. |
| 낮음 | 17-RC27 | `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` | 파일 이름이 옛 skill 이름(critiquing-artifacts)이다. 지금 skill 은 artifact-critique 다. |
| 낮음 | 41-RC12 | `plugins/quality-gates/tests/test_detect_codex.sh` | 최소 판 검사는 #453 이 걷어냈는데 제목이 아직 「safe version」 을 조건으로 말한다. |
| 낮음 | 17-RC25 | `plugins/quality-gates/tests/test_discover_spec_keys.sh` | discover-spec.sh 의 출력 칸을 test_discover_spec.sh 와 겹쳐 잰다. 따로 있는 것은 칸 집합 전체 일치와 `spec_path` 부재뿐이다. |
| 낮음 | 46-RC17 | `plugins/quality-gates/tests/test_entry_safety_e1_e6.sh` | 리뷰 중 남의 레포 훅을 돌리지 않는지를 브랜치 하나로만 잰다. 형제 브랜치를 합치는 길에서도 훅이 꺼지는지는 재지 않는다. |
| 낮음 | 17-RC10 | `plugins/quality-gates/tests/test_gate_era_prose_absent.sh` | 대소문자를 가르는 이유로 든 SKILL 의 `hard-review gate` 줄이 이제 없다. test_one_pipeline_surface.sh:48-50 도 같은 줄(과 CLAUDE.md 의 합의 게이트)을 정규식 경계의 이유로 든다. 두 파일은 SKILL 에 Review gate  |
| 낮음 | 26-RC6 | `plugins/quality-gates/tests/test_gh_repo.sh` | 지금은 spec-distill 의 `gh_repo.resolve_ssh_host` 도 SSH 별칭을 풀고 글자를 검사한다. |
| 낮음 | 17-RC24 | `plugins/quality-gates/tests/test_guards_declaration_mapping.sh` | 같은 스크립트(compute-test-scope-candidates.sh)의 `# guards:` 고르기를 test_compute_test_scope_candidates.sh 의 케이스들과 나눠 잰다. 글롭이 걸림 · 글롭 밖은 안 걸림 · --emit-guards 출력은 양쪽에 있고, |
| 낮음 | 31-RC42 | `plugins/quality-gates/tests/test_heredoc_nonce.sh` | #377 여섯의 5 — 그대로. here-doc 끝 줄 비교가 strip 이고 test_slot_files.sh:623 은 $RD/ 표기만 본다. |
| 낮음 | 02-RC22 | `plugins/quality-gates/tests/test_law2_prose.sh` | CLAUDE.md 에 옛 문장이 없는지 보는 단언들이 대상 절이 통째로 사라진 뒤에도 남아 늘 통과한다. test_governance_no_capability_caps.sh L105–108 · L148 · L163 도 같은 꼴이다. 옛 문장이 되돌아오는 것을 막는 값은 남아 있어, 지울 |
| 낮음 | 17-RC11 | `plugins/quality-gates/tests/test_law2_prose.sh` | 머리와 주석의 근거가 낡았다. README:30 의 그 산문은 없고, 「CLAUDE.md의 denylist 단독 금지 같은 정당한 언급」(:75)도 지금 CLAUDE.md 에 없다. 「범위 밖」 으로 든 docs/handoff/ 는 폴더가 없고, 예로 든 runtime-gate.md 도 |
| 낮음 | 17-RC30 | `plugins/quality-gates/tests/test_precheck_retired.sh` | 오래전에 지운 pre-pipeline-check.sh 가 돌아오지 않는지만 지키는 파일이다. 「양의 짝」 이라 부른 단언 하나는 실제로는 부재 단언이다. test_agent_color.sh:3-4 의 머리(「T3-1/2/3 refactor 로 scout 등을 지워도 산다」)도 끝난 일을 |
| 낮음 | 18-RC32 | `plugins/quality-gates/tests/test_publish_surface_removed.sh` | 작은 옛 말 모음이다. 이 머리말은 없어진 commands 층을 전제하고, test_review_scope_composition.sh:271 은 없는 commands 폴더를 2>/dev/null 로 훑고, test_worktree.sh 머리말은 legacy fallback 때문에 HOM |
| 낮음 | 18-RC18 | `plugins/quality-gates/tests/test_qg_gc.py` | 주석은 「수정 전에 빨개져야 한다 … 현재 코드에서 삭제된다」고 하지만 코드는 이미 고쳐졌다. 이름으로 든 _within_grace · _folder_mtime_ns 는 gc_common.py 의 within_grace · folder_mtime_ns 로 옮겨졌다. |
| 낮음 | 18-RC19 | `plugins/quality-gates/tests/test_qg_gc.py` | 이름만 다른 겹침이 있다. 락 경합 때 조용히 끝나는지를 test_lock_contention_silent_exit 와 test_e_root_dir_lock_held_elsewhere_gc_yields_silently(487)가 둘 다 잰다. 옛 pipeline.md 만 있는 폴더를 걷 |
| 낮음 | 18-RC24 | `plugins/quality-gates/tests/test_qg_worktree_helper.sh` | 정의만 있고 부르는 곳이 없는 도우미 함수다. 288행이 쓴 range.txt 도 290행이 곧바로 덮어쓴다. |
| 낮음 | 18-RC14 | `plugins/quality-gates/tests/test_readme_scope_reconcile.sh` | README 에서 오래전에 사라진 문구가 없는지 재는 부재 단언이다. 양성 짝이 없어 늘 통과한다. |
| 낮음 | 18-RC27 | `plugins/quality-gates/tests/test_recritic_code_profile.sh` | 70줄 넘는 머리 주석이 수리 이력이고 지금 파일과 어긋난다. assert_fixed 는 열 개가 넘고, E 관문이 더해졌고, assert_not_grep 이라 적은 자리는 assert_not_fixed 를 쓴다. |
| 낮음 | 18-RC29 | `plugins/quality-gates/tests/test_resolve_baseline.sh` | case_detached 는 case_reasons 의 detached 부분과, case_no_base 는 case_no_fallback 과 같은 것을 잰다. case_total 은 이 파일의 대상이 아니라 compute-test-scope-candidates 의 --total 을 잰다 |
| 낮음 | 46-RC9 | `plugins/quality-gates/tests/test_run_test_selection.sh` | #443 이 남긴 빈틈 셋이다. (가) 준비 단계의 TMPDIR 이 러너로 새지 않는지 재지 않는다. (나) 캐시 부재 단언은 macOS 시스템 Python 에서만 실패할 수 있다. (다) merge_check.py 의 select() 가 캐시 환경을 넘기는 줄을 지워도 잡는 테스트가  |
| 낮음 | 46-RC11 | `plugins/quality-gates/tests/test_runner_adapters.sh` | 테스트 셋이 자기 TMPDIR 을 만들고 끝에 통째로 지운다. 대상 스크립트가 임시 파일을 남겨도 run-all.sh 의 남긴 것 검사가 보지 못한다. |
| 낮음 | 18-RC23 | `plugins/quality-gates/tests/test_seal_no_side_effects.sh` | 스스로 늘 참이라고 적은 단언이다. 실제 가드는 같은 파일의 case_authoritative_guard_dies_when_index_reachable 이 잰다. |
| 낮음 | 18-RC28 | `plugins/quality-gates/tests/test_secret_scan_fp.py` | test_secret_scan.py 와 도우미 셋이 같고 두 케이스가 겹친다(test_real_value_still_blocks 와 test_github_token_blocks, test_function_and_path_pass 와 test_identifier_and_path_pass) |
| 낮음 | 18-RC10 | `plugins/quality-gates/tests/test_security_reviewer_behavior.py` | fixture 파일의 키를 테스트 안의 상수와 견줄 뿐이라 agent 나 스크립트가 바뀌어도 통과한다. docstring 은 이것을 integration fixture 라 부르지만 그 재료로 agent 를 돌리는 테스트가 없다. 같은 폴더의 clean/diff.patch · sql-co |
| 낮음 | 18-RC21 | `plugins/quality-gates/tests/test_security_reviewer_persona.sh` | 같은 줄을 세 번(51 · 59 · 138) 재고, 68-75행의 부분 글자 락은 78-83행의 줄 전체 락이 모두 덮는다. 145행의 SKILL 문장 확인은 test_skill_run_contract.sh M3(217행)과 겹친다. 옛 문구(Confidence calibration · |
| 낮음 | 18-RC15 | `plugins/quality-gates/tests/test_setup_qg.sh` | 머리 주석은 v1.32.1 상태 스키마를 잰다고 말하지만 지금 기록 파일은 result.md 다. 오래전에 없어진 키와 환경 변수가 흔적이 없는지 재는 단언이라 대상째 사라져 통과한다. test_removed_plan_arg.sh 의 옛 배너(Plan file: · 계획 파일) 부재 확 |
| 낮음 | 31-RC49 | `plugins/quality-gates/tests/test_setup_qg.sh` | #377 R8 둘 — mktemp 뒤 cd 가드는 고쳐짐(PR #443 으로 추정). unclaimed 관찰은 확인 못 함. |
| 낮음 | 18-RC20 | `plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh` | 머리 주석은 SKILL 에 분기가 있어야 한다고 하고, 같은 파일의 뒤 주석(64-69 · 90-93 · 135-137)은 그 분기를 걷었고 지금은 줄을 보이기만 한다고 한다. b1 · c · d3 · d5 는 같은 불릿을 거듭 잰다. |
| 낮음 | 18-RC26 | `plugins/quality-gates/tests/test_synthesize_artifact_findings.sh` | 테스트 주석이 스크립트의 줄 번호로 근거를 대는데 번호가 어긋났다. test_synthesize_findings_adjudication.py 의 「synthesize_artifact_findings.py:199 에는 L.hold」 · 「:271-277」도 같다. |
| 낮음 | 18-RC5 | `plugins/quality-gates/tests/test_synthesize_disposition.sh` | 주석은 지적이 없을 때와 있을 때 두 자리에서 처분 줄을 렌더한다고 말하고, 뒤 케이스들의 이유도 거기에 기댄다. 지금은 호출이 한 자리다. 주석이 이름 붙인 「No high-confidence findings」 글도 스크립트에 없다. |
| 낮음 | 18-RC25 | `plugins/quality-gates/tests/test_synthesize_promoted_findings.sh` | 머리 주석이 없어진 agent(adversarial)와 없어진 입력(new_findings 문서)을 대상으로 적는다. 실제로는 재비판자 code-recritic 의 added 를 잰다. 10c · 13 · 15 는 실행 코드 없이 「대상 소멸」 설명만 남은 자리다. |
| 낮음 | 18-RC6 | `plugins/quality-gates/tests/test_synthesize_recritic.sh` | 머리 주석은 --emit-verdict 를 아직 켜지 않은 경로라 말하고, 본 보고서만 보는 케이스가 「오늘 오케스트레이터가 부르는 모양」이라 한다. 지금 SKILL 의 합성 펜스는 --emit-verdict 를 켠다. |
| 낮음 | 18-RC30 | `plugins/quality-gates/tests/test_v_requirements.sh` | 머리말은 V1 부터 V12 까지 잰다고 하지만 V3 · V8 케이스가 없다. 이 파일을 색인으로 읽으면 두 요구가 빠진 것으로 보인다. |
| 낮음 | 18-RC17 | `plugins/quality-gates/tests/test_verdict_vocabulary.sh` | 주석이 낡고 레포 밖을 가리킨다. 「11 값」 · 「12번째 값을 추가하고」 · 「88개 단언」은 지금 단언(N:12)과 다르고, 83행은 한 사람 컴퓨터의 작업 폴더 절대 경로를 증거로 든다. 사유 없는 not-certified 확인은 두 케이스가 똑같이 한다. |
| 낮음 | 18-RC22 | `plugins/quality-gates/tests/test_verdict_vocabulary.sh` | 합성기 테스트끼리 같은 입력 · 같은 기대를 되풀이한다. AC4 · AC5 · 항목 소실은 test_synthesize_findings.sh 73-94행과 같다. 모르는 동사 downgrade 는 이 파일의 case_synth_secondary_degrade_does_not_block, |
| 못 읽음 | 01-RC17 | `plugins/quality-gates/CHANGELOG.md` | 추적되는 `docs/qg-intent-answers/` 의 파일 10개는 만들고 읽던 기능이 걷혔고 변경 기록이 지워도 된다고 적는다. |
| 못 읽음 | 47-RC8 | `plugins/quality-gates/tests/test_security_reviewer_persona.sh` | 웹 금지의 근거 문장까지 문다. :59 는 tools 줄을 문다. 31-RC54 와 05-RC5 를 하면 붉어진다. |
| 못 읽음 | 47-RC10 | `plugins/quality-gates/tests/test_v1_verdict_line.sh` | 판정 줄의 「차등 새 실패 <수>」 를 글자로 문다. test_verdict_no_reread.sh 와 test_review_scope_composition.sh:163 도 같다. 42-RC3 과 함께 고쳐야 한다. |

## E5 — 161건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 31-RC6 | `tools/suite/run-all.sh` | #265 6 — 그대로. 전체 실행이 찾은 테스트 수를 내지 않아, 찾기가 0건이어도 통과로 끝날 수 있다. |
| 중간 | 07-RC4 | `plugins/quality-gates/scripts/runner_common.sh` | 이 파일을 source 하는 러너는 둘이고 run_artifact_codex_reviewer.sh 는 source 하지 않는다고 적었다. 실제로는 그 러너도 codex_profile_name 을 쓰려고 서브셸에서 source 한다. 스키마가 다르다는 뒤쪽 설명은 맞다. |
| 중간 | 31-RC25 | `shared/codex/codex_findings_to_yaml.py` | #267 1 — 그대로. AuthenticationError · unauthorized_client · token_expired 는 인증 실패로 판정되는데 사유는 other 로 나온다. :192 주석 「모두 받는다」 도 틀렸다. |
| 중간 | 15-RC11 | `shared/codex/detect_codex.sh` | 인증 확인은 $HOME/.codex 만 보고 CODEX_HOME 을 읽지 않는다. 같은 폴더의 러너 조각은 CODEX_HOME 을 먼저 본다. CODEX_HOME 에만 로그인해 둔 사용자는 API 키가 없으면 auth_missing 이 되어 codex 리뷰가 빠진다. |
| 중간 | 15-RC4 | `shared/codex/detect_codex.sh` | 지금 CLAUDE.md 에 없는 줄 · 절 · 문구를 근거로 인용하는 주석이 여럿이다. CLAUDE.md 는 28줄이고 kill switch · 「컴포넌트 격리」 · 「Loud logging …」 이 없다. 자리: detect_codex.sh 31 · 49, shared/entry/ch |
| 중간 | 29-RC9 | `shared/codex/detect_codex.sh` | 로그인 확인은 `$HOME/.codex/auth.json` 만 보는데 러너의 프로필 확인은 `CODEX_HOME` 을 먼저 본다. API 키 변수 없이 `CODEX_HOME` 을 옮겨 쓰면 auth_missing 으로 codex 리뷰가 빠진다. |
| 중간 | 30-RC3 | `shared/codex/detect_codex.sh` | 변수 둘이 없고 `$HOME/.codex/auth.json` 이 없으면 auth_missing 으로 codex 를 뺀다. 자격을 OS 저장소에 두거나 CODEX_HOME 을 옮긴 사용자는 로그인돼 있어도 리뷰가 빠진다. OPENAI_API_KEY 만으로 통과시키는 것도 exec 문서로는 |
| 중간 | 15-RC12 | `shared/codex/runner_common.sh` | 두 플러그인이 같이 쓰는 코드가 오류 머리에 한쪽 플러그인 이름을 박았다. write_failclosed 는 quality-gates 의 문서 리뷰에서도 [spec-distill] 로, run_docreview_codex_reviewer.sh 92행의 정리 실패 줄은 spec-disti |
| 중간 | 06-RC5 | `shared/docreview/agents/doc-critic.md` | 탐지 agent 의 description 이 seed 를 검토 대상으로 광고한다. 배포 사본 plugins/spec-distill/agents/doc-critic.md L5 도 같다. generic doc 도 적혀 있지만 이 agent 를 generic 프로필로 부르는 skill 은 없 |
| 중간 | 06-RC1 | `shared/docreview/references/reviewing-document.md` | 공유 절차서가 없어진 seed 자리를 지금 자리처럼 말한다. 참고 목록을 부르는 자리로 seed 를 세고(L73), advisory 축이 빈 프로필의 예로 seed 를 들고(L67), 「형제 intent-sync 도 -eq 3 이다」(L23)라고 한다. |
| 중간 | 10-RC4 | `shared/docreview/references/reviewing-document.md` | 절차서는 질문마다 재료 한 묶음이 있고 수정 행도 같다고 한다(31 · 44줄). 두 SKILL 의 펜스는 --fix-rows · --ask-rows 를 넘기지 않으므로, 승인 게이트 1단계에 남은 수정 행과 막지 않는 ask 행에는 묶음이 나오지 않는다. |
| 중간 | 31-RC77 | `shared/docreview/references/reviewing-document.md` | #487 낡은 글 — 넷은 그대로: 이 줄 · seed_review_log.py:2 머리말 · test_reviewing_spec_residue.sh:10 이 없는 test_seed_gate_wiring.sh 를 가리킴 · QG/tests/test_codex_gate_observatio |
| 중간 | 06-RC7 | `shared/docreview/scripts/docreview_state.py` | 모듈 docstring 이 끝난 계획 문서를 전이 규칙의 정본으로 가리키는데, 그 계획의 명세는 코드와 다르다. 계획은 fix --event intent-pass 가 intent_passed 로 옮긴다고 적고, 코드는 그 사건을 언제나 거부한다. |
| 중간 | 26-RC1 | `shared/docreview/scripts/docreview_state.py` | 문서에 줄을 써넣는 쪽(`append_under_heading` · `engine_append`)과 절 본문을 읽는 `section_body` 는 코드 펜스를 보지 않고 제목을 찾는다. 펜스 안의 `# 주석` 줄에서 절이 끝난 것으로 보거나 펜스 안의 같은 제목을 절로 잡아, 엔진 줄이 |
| 중간 | 28-RC8 | `shared/docreview/scripts/docreview_state.py` | 문서 리뷰 엔진의 머리말이 옛 계획의 D13 표를 정본이라 하지만, 지금 규칙은 같은 파일의 「상태 축의 정본」(1135) · 「선택지 축의 정본」(1190)에 있고 D13 과 다르다. D13 T39 의 승인 조건은 셋인데 GATE_ROWS 는 blocked_expired · escal |
| 중간 | 31-RC36 | `shared/suite-lock/suite_lock.py` | #321 — 그대로. 잠금 자리가 로드맵마다 달라 두 로드맵이 같은 기계에서 스위트를 겹쳐 돌릴 수 있다. |
| 중간 | 31-RC39 | `shared/suite-lock/suite_lock.py` | #377 여섯의 1 — 그대로. 잠금 자리에 .DS_Store 같은 것이 있으면 describe 가 가르지 않고, 보내기 전 확인은 안 잡힌 것으로 읽는다. |
| 중간 | 05-RC17 | `shared/test-selection/resolve-baseline.sh` | 없어진 Runtime 게이트 · Review 게이트를 소비자로 적고, 출력 키 `same_as_head` 가 판정을 막는다고 한다. 지금 이 키를 읽는 곳은 테스트뿐이다. 스크립트가 막는다고 적은 기준선 변조 보호도 이 키로는 돌지 않는다. |
| 중간 | 18-RC1 | `shared/test-selection/resolve-baseline.sh` | 주석은 Runtime 게이트가 same_as_head 를 읽어 PASS 를 막는다고 말하지만, 그 값을 읽는 스크립트 · skill 이 없다. test_resolve_baseline.sh 의 case_same_as_head_x_worktree_dirty 는 이 없는 규칙의 입력을 지키고 |
| 중간 | 36-RC19 | `shared/tests/test_docreview_codex.sh` | 가짜 codex 자리를 만드는 mkdir · ln 이 실패해도 멈추지 않는다(set -e 없음). 실패하면 뒤 실행이 PATH 의 실제 codex 를 부를 수 있다. 머리 주석은 실제 codex 를 절대 부르지 않는다고 약속한다. 설계는 이 파일을 고칠 때 가장 먼저 하라고 적었다. |
| 중간 | 24-RC7 | `shared/tests/test_docreview_mutations.sh` | 이 두 케이스는 변이 매트릭스(296 · 415행)에서만 불리고 어느 동작 락에도 등록돼 있지 않다. 실제로 깨지면 결함이 아니라 「양성대조 실패(계측기 고장)」 로 보고된다. |
| 중간 | 24-RC3 | `shared/tests/test_nofollow_write.sh` | `# guards:` 가 없는 셸 테스트 일곱은 대상만 고친 변경에서 차등 테스트의 후보가 되지 않는다: test_check_deps · test_codex_runner_scratch_trap_order · test_entry_dep_needs · test_inline_python_is |
| 중간 | 24-RC4 | `shared/tests/test_plugin_root_no_cwd_fallback.sh` | 「오늘의 수로 핀한 하한」이라 하지만 정본 가드 줄은 지금 약 143개(글자 grep)이고 하한은 44 다. 가드가 백 개 가까이 사라지거나 알아볼 수 없는 꼴로 바뀌어도 통과한다. 축 2 하한도 19 인데 reference 가드 줄은 약 38개다. |
| 중간 | 26-RC19 | `shared/tests/test_plugin_root_no_cwd_fallback.sh` | 「오늘의 수로 핀한 하한」 이라는데 지금 루트 가드 줄은 143곳이다(SKILL.md 105 · reference 38). 100곳 가까이가 다른 꼴로 바뀌어 다른 축의 눈에서 빠져도 이 하한은 통과한다. |
| 중간 | 24-RC1 | `shared/tests/test_runner_disposition.sh` | 공유 docreview codex 러너에 호출자가 없어 살아 있는 취약점이 아니라고 적는다. 지금은 skill 둘이 그 러너를 직접 실행한다. |
| 중간 | 24-RC2 | `shared/tests/test_runner_disposition.sh` | 이 락은 심볼릭 링크로 배포된 docreview 러너도 모집단에 든다고 하지만, 선언 글롭은 정본 자리(shared/docreview/scripts/)에 맞지 않는다. 정본만 고치면 qg 차등 테스트가 이 락을 고르지 않는다. |
| 중간 | 37-RC5 | `shared/workspace/workspace-convention.md` | `get_root` 는 git 설정 값을 확인도 풀이도 하지 않고 그대로 낸다. 손으로 적은 `~/workspace` 나 상대경로면 절대경로가 아닌 값이 나오고, 목록은 「뿌리 폴더가 없다」 로 읽는다. |
| 중간 | 23-RC4 | `tools/adjudication/check_wiring.py` | 지금 CLAUDE.md 에 없는 규정을 CLAUDE.md 의 것으로 인용한다. 구역 안 자리: check_wiring.py 92·121·218·553행, test_adjudication_wiring.sh 32행(「CLAUDE.md 가 그 한계를 규정한다」), shared/adjudica |
| 중간 | 23-RC5 | `tools/adjudication/check_wiring.py` | 면제 사유가 없는 파일 reviewing-spec/SKILL.md 를 현재형으로 가리킨다(228 · 236행). 면제 자체는 아직 유효하고 사유 글자만 틀렸다. 테스트는 C6 인용 유무만 봐서 못 잡는다. shared/tests/fixtures/docreview/cases.sh 2393 |
| 중간 | 16-RC16 | `tools/suite/run-all.sh` | 찾은 테스트 수를 남기지 않고 종료 코드는 실패 줄이 있는지로만 정한다. 그래서 테스트를 하나도 찾지 못해도 0 으로 끝난다(코드로 읽은 것). |
| 중간 | 31-RC48 | `tools/suite/run-all.sh` | #377 로케일 — 그대로. LC_ALL=en_US.UTF-8 이면 한글 절 머리를 awk 로 뽑는 락이 거짓으로 실패한다고 이슈가 적었고, 러너도 테스트도 로케일을 고정하지 않는다. |
| 중간 | 34-RC10 | `tools/suite/run-all.sh` | 전체 실행이 찾은 테스트 수를 남기지 않아, 찾기가 실패하면 아무것도 돌리지 않고 「새 실패 없음」 이 될 수 있다. |
| 낮음 | 07-RC16 | `plugins/quality-gates/scripts/codex_prompt_common.py` | 소비자를 찾는 명령으로 적은 grep 에 `-r` 이 없어, 적힌 대로 폴더에 돌리면 파일을 찾지 못한다. runner_common.sh:7 도 같다. build_artifact_codex_prompt.py:17–18 의 「네 빌더」 는 지금 quality-gates 에 둘이다. |
| 낮음 | 07-RC18 | `plugins/quality-gates/scripts/runner_common.sh` | 부르는 곳이 없는 함수다. 파일 스스로 「지금 이 함수를 부르는 러너는 없다 … 지우는 것은 별도 PR」 이라 적어 두었고, 같은 함수가 세 벌 있다. |
| 낮음 | 07-RC5 | `plugins/quality-gates/scripts/runner_common.sh` | 주석의 줄번호 인용 넷이 모두 어긋났다. 지금 자리는 `_is_findings_doc` 96행, `yaml_emit` 113행이다. synthesize_findings.py 37–42행은 import 줄이고, run_codex_reviewer.sh 92행은 경로 절대화 줄이다. |
| 낮음 | 07-RC6 | `plugins/quality-gates/scripts/runner_common.sh` | 두 플러그인이 같이 싣는 write_failclosed 가 오류 줄에 [spec-distill] 을 박아 둔다. quality-gates 에 실린 docreview 러너가 실패해도 spec-distill 의 오류로 보인다. |
| 낮음 | 25-RC21 | `plugins/spec-distill/agents/doc-critic.md` | agent 13개가 「Law 2」 꼬리표를 단다. spec-distill 은 blind-spot-prober:20 · coverage-mapper:32,49 · doc-critic:8 · doc-critic-web:10 · doc-recritic:10 · integration-revie |
| 낮음 | 15-RC8 | `plugins/spec-distill/scripts/codex_prompt_common.py` | spec-distill 에 실린 이 물리 사본을 import 하는 코드가 spec-distill 에 없다. 쓰던 빌더(build_seed_codex_prompt.py)는 지워졌고, 정본 docstring 도 소비자를 quality-gates 의 빌더 둘로만 적는다. |
| 낮음 | 14-RC11 | `plugins/spec-distill/scripts/ledger_sweep.py` | 옛 `<세션 id>/docreview/` 원장을 `.docreview/<키>/` 로 옮기고 옛 세션 폴더를 치운다(6.0.0). `state.local.md` 가 있는 옛 폴더는 지우지 않고 리뷰 진입마다 「옮기지 않은 옛 인터뷰 기록」 을 알린다. 문서가 사라진 원장 정리(첫 갈래)는 |
| 낮음 | 19-RC29 | `plugins/spec-distill/tests/test_begin_round_snapshot.sh` | 플러그인이 더는 싣지 않는 seed 프로필의 사본으로 라운드 스냅샷을 잰다. |
| 낮음 | 21-RC18 | `plugins/spec-distill/tests/test_ledger_sweep.py` | 옛 커밋에 못박은 일회성 비교가 셋 있다. (1) 여기 :17 · :381-420 은 9b7a5e07 의 옛 GC 스크립트를 꺼내 그 옛 코드가 .docreview 를 안 지우는지 잰다. (2) test_ledger_root.sh:243-263 은 d433cd3b 의 state_path |
| 낮음 | 21-RC4 | `plugins/spec-distill/tests/test_reviewing_brief_residue.sh` | 「degrade 원장」 이라며 옛 자리 `.claude/spec-distill/<sid>/state.local.md` 를 심고 그대로인지 잰다. 지금 degrade 원장은 payload 옆 상태 파일이라, 라벨이 말하는 원장은 이 단언이 지키지 않는다. |
| 낮음 | 22-RC13 | `plugins/spec-distill/tests/test_reviewing_spec_residue.sh` | 형제 락으로 가리키는 테스트가 지워졌다. L12-16 의 「형제의 펜스는 …」 비교도 대상이 없다. |
| 낮음 | 31-RC83 | `plugins/spec-distill/tests/test_state_dir_writes.sh` | #488 테스트 — 확인한 넷은 그대로: 안 쓰는 sha_of 와 guards 선언 없음 · test_ask_material_wiring.sh:52,116 의 「(양의 짝)」 라벨 · test_intent_sync_blocks.sh:2 guards 에 record_source.py 없음 |
| 낮음 | 02-RC18 | `pyproject.toml` | 주석은 출하 요구사항이 Python 하나라고 하지만 플러그인 의존 표는 git, gh, superpowers, mattpocock-skills, PyYAML 을 든다. 함께 적힌 「Non-goal 6」 은 어느 문서의 것인지 알 수 없다. |
| 낮음 | 15-RC6 | `shared/codex/codex_findings_to_yaml.py` | 계약 자리로 든 43행은 계약 선언이 아니라, 지워진 run_brief_codex_reviewer.sh 의 옛 결함을 적은 주석 끝줄이다. 경로도 어느 플러그인의 tests/ 인지 적지 않았다. |
| 낮음 | 15-RC9 | `shared/codex/codex_findings_to_yaml.py` | design keyset 을 넘기는 실행 쪽 호출자가 없다. 테스트만 쓴다. 391행의 「두 소비 경로(qg-review 어휘, spec-distill design-doc 어휘)」 도 옛 구성이다. |
| 낮음 | 36-RC6 | `shared/codex/codex_findings_to_yaml.py` | codex 출력의 깨진 바이트를 대체 글자로 바꾸고 그 사실을 결과 meta 에 남기지 않는다. 지적 글이 바뀌어 읽혀도 부르는 쪽은 모른다. 설계는 형제 추출기 둘도 같다고 적었다(그 둘은 확인하지 않음). |
| 낮음 | 14-RC23 | `shared/codex/codex_jsonl.py` | 바깥 도구 codex 0.130 앞 판의 평평한 출력 꼴도 읽는다. 우리 옛 꼴이 아니라 사용자가 깐 codex 판에 달린 호환이다. runner_common.sh:111-141 이 옛 `[profiles.<이름>]` 설정을 알리는 것도 같은 종류다(12.11.0, 2026-12-09) |
| 낮음 | 53-RC10 | `shared/codex/codex_prompt_common.py` | 정본을 바꾸면 QG·SD 물리 사본 둘도 바꿔야 하고, 이름까지 바꾸면 QG 빌더 둘도 따라간다 |
| 낮음 | 04-RC32 | `shared/codex/detect_codex.sh` | 구역 밖이지만 qg 가 링크로 싣는 파일이다. 없다고 적은 `shared/tests/test_copy_of_contract.sh` 가 지금 있다. |
| 낮음 | 05-RC18 | `shared/codex/detect_codex.sh` | 이미 있는 테스트를 아직 없다고 적는다. L31 · L49 는 「CLAUDE.md:48」 을 근거로 드는데 지금 CLAUDE.md 에는 그 줄이 없다. |
| 낮음 | 10-RC15 | `shared/codex/detect_codex.sh` | 없다고 적은 `shared/tests/test_copy_of_contract.sh` 가 지금 있다. |
| 낮음 | 15-RC3 | `shared/codex/detect_codex.sh` | 배포 링크를 재는 락이 아직 없다고 적었지만 그 파일은 있다. 두 플러그인에 그대로 실리는 파일이다. |
| 낮음 | 26-RC12 | `shared/codex/detect_codex.sh` | CLAUDE.md 에 없는 문장을 근거로 인용한다. 자리: detect_codex.sh 31 · 49, shared/tests/test_copy_of_contract.sh 1164, shared/codex/runner_common.sh 65(사본 둘 포함)의 「Loud logging을  |
| 낮음 | 28-RC11 | `shared/codex/detect_codex.sh` | 산 코드의 주석이 지금 CLAUDE.md 에 없는 줄이나 절을 근거로 든다. 자리: detect_codex.sh:31 · 49 · shared/tests/test_copy_of_contract.sh:1164(CLAUDE.md:48) · docreview_route.py:764 · 876 |
| 낮음 | 29-RC15 | `shared/codex/detect_codex.sh` | 머리 주석이 `test_copy_of_contract.sh` 가 아직 없다고 하지만 있다. 31 · 49 줄과 `shared/tests/test_copy_of_contract.sh:1164` 의 `CLAUDE.md:48` 인용도 지금 루트 CLAUDE.md 와 맞지 않는다. |
| 낮음 | 25-RC17 | `shared/codex/prompt-preamble.md` | P21 이 자리마다 다른 것을 뜻한다: 신뢰하지 않는 입력(여기 · qg README:33,63), 비밀값을 옮기지 않기(context-build/SKILL.md:173 · quality-pipeline/SKILL.md:1634), kill switch 는 보안 장치(reviewing- |
| 낮음 | 06-RC20 | `shared/codex/runner_common.sh` | 이 함수는 부르는 러너가 없다. 주석이 스스로 「지금 이 함수를 부르는 러너는 없다」, 유일한 호출자 run_seed_codex_reviewer.sh 는 지워졌고 함수 제거는 별도 PR 이라고 적는다. |
| 낮음 | 15-RC5 | `shared/codex/runner_common.sh` | 줄 번호 인용 넷이 지금 다른 코드를 가리킨다(20 · 37 · 40 · 48행). 두 플러그인의 물리 사본에도 같은 글이 실린다. 26행의 extract_codex_artifact_yaml.py:76 은 맞다. |
| 낮음 | 15-RC7 | `shared/codex/runner_common.sh` | 부르는 곳이 없는 함수다. 주석 스스로 지금 부르는 러너가 없고 지우는 것은 별도 PR 이라고 적었다. 사본 둘(plugins/{quality-gates,spec-distill}/scripts/runner_common.sh)과 117행 · plugins/quality-gates/test |
| 낮음 | 25-RC15 | `shared/codex/runner_common.sh` | shared 코드가 「설계 §n」을 문서 경로 없이 인용한다. 자리는 codex_findings_to_yaml.py:38,64,69,290 · detect_codex.sh · runner_common.sh:14,24 · codex_prompt_common.py:38 · docreview |
| 낮음 | 26-RC13 | `shared/codex/runner_common.sh` | 주석의 줄 번호 인용 넷이 모두 다른 자리를 가리킨다. |
| 낮음 | 26-RC21 | `shared/codex/runner_common.sh` | 부르는 곳이 없다. 주석이 스스로 「지금 이 함수를 부르는 러너는 없다 … 지우는 것은 별도 PR 이다」 라고 적었다. 사본 둘에도 실려 배포된다. |
| 낮음 | 29-RC16 | `shared/codex/runner_common.sh` | 부르는 곳이 없는 함수가 두 플러그인에 링크로 실려 있다. 구역 밖이지만 읽다가 보였다. |
| 낮음 | 15-RC17 | `shared/deps/check_deps.py` | 필수 인자(required=True)인데 값을 쓰지 않는다. 진입 skill 열 곳이 뜻 없는 인자를 넘긴다. 코드가 스스로 밝힌 상태다. |
| 낮음 | 31-RC16 | `shared/deps/check_deps.py` | #266 14 · 17 · 21 · 22 — 대상 소멸. 판 재기는 PR #453 으로, plugin-audit 은 PR #403 으로 없어졌다. |
| 낮음 | 08-RC14 | `shared/docreview/agents/doc-critic.md` | seed 리뷰 프로필은 없어졌는데 description 과 엔진 절차가 아직 seed 를 리뷰 대상으로 든다. 자리: 이 정본과 그 사본 plugins/spec-distill/agents/doc-critic.md, shared/docreview/references/reviewing-do |
| 낮음 | 06-RC14 | `shared/docreview/agents/doc-recritic.md` | 재비판 agent 의 선택 입력 diff 와 「이 변경이 도입했는가」 축을 쓰는 호출자가 없다. spec-review L510-513 과 reviewing-brief L612-615 는 「싣는 것은 코드 경로뿐」이라 하지만, 코드 경로는 다른 agent 를 쓴다. |
| 낮음 | 06-RC15 | `shared/docreview/references/reviewing-document.md` | 재비판 입력 슬롯을 절차서는 셋에 related-changes 를 더한 것으로, 두 진입 skill 은 다섯(diff 포함)으로 적는다. agent 의 description 은 문서 · finding 목록 · 프로필만 읽는다고 한다(L8-9). |
| 낮음 | 06-RC16 | `shared/docreview/references/reviewing-document.md` | 절차서는 셸 절단으로 codex 산출물을 비우라 하지만 spec-review 의 펜스는 nofollow_write.py empty 로 비운다. 셸 절단은 링크를 따라가므로 글대로 하면 펜스가 피하는 동작이 된다. |
| 낮음 | 10-RC10 | `shared/docreview/references/reviewing-document.md` | codex 산출물을 비우는 법이 갈라졌다. 절차서는 링크를 따라가는 `: >` 를, 두 SKILL 의 실제 펜스는 링크를 따라가지 않는 `nofollow_write.py empty` 를 쓴다. 절차서대로 손으로 하면 링크가 가리키는 파일을 비울 수 있다. |
| 낮음 | 10-RC13 | `shared/docreview/references/reviewing-document.md` | 상한을 바꿀 수 있다고 하면서 「라운드 4 이상」을 고정으로 말한다. 자리: 절차서 5 · 16줄, spec-review:324, reviewing-brief:366, plugins/spec-distill/README.md:153. 같은 절차서 78줄의 「(≤10줄)」도 목록 줄 수 기 |
| 낮음 | 10-RC14 | `shared/docreview/references/reviewing-document.md` | 이 문서에 없는 절 번호를 가리킨다. 옛 설계문서의 절 번호가 남은 것으로 보인다. |
| 낮음 | 10-RC5 | `shared/docreview/references/reviewing-document.md` | 걷힌 intent-sync · seed 리뷰 자리를 지금 있는 것처럼 말한다. 같은 뿌리의 자리: 절차서 23 · 67 · 73줄, spec-review/SKILL.md:322 「네 자리가 같은 절차를 쓰기 때문에」, shared/docreview/agents/doc-critic.md: |
| 낮음 | 10-RC9 | `shared/docreview/references/reviewing-document.md` | 재비판 입력을 절차서는 셋(+있으면 related-changes)이라 하고, 두 SKILL 은 다섯(diff · related_changes 선택)이라 한다. SKILL 은 「diff 를 싣는 것은 코드 경로뿐」이라 하지만 doc-recritic 에 diff 를 싣는 호출자를 찾지 못했 |
| 낮음 | 13-RC23 | `shared/docreview/references/reviewing-document.md` | #487 이 「함께 고칠 것」 으로 든 자리 셋이 그대로 남아 있다: 이 줄, `plugins/spec-distill/tests/test_reviewing_spec_residue.sh:10-14`(없는 `test_seed_gate_wiring.sh` 를 가리킴), `plugins/qua |
| 낮음 | 06-RC22 | `shared/docreview/scripts/docreview_advice.py` | 기본값이 docreview_config.py 의 DEFAULTS(render_cap 8 · summary_width 60)와 겹친다. RENDER_CAP 은 정의만 있고 엔진 스크립트에서 쓰는 곳이 없다. SUMMARY_WIDTH 는 clip · render_lines 의 인자 기본값이 |
| 낮음 | 06-RC11 | `shared/docreview/scripts/docreview_anchor.py` | 테스트만 부르는 CLI 가 여럿이다: docreview_anchor.py 의 snapshot · diff · protected · refs, docreview_state.py 의 record-findings · exempt-anchors · observe-diff · gate-rows. |
| 낮음 | 06-RC23 | `shared/docreview/scripts/docreview_route.py` | finalize 가 내는 경고 두 가지에 맞는 쉬운 글이 docreview_state.py 의 WARN_GLOSS 에 없어, 게이트 첫 줄에 원문이 그대로 나온다. 버려지지는 않는다. |
| 낮음 | 34-RC17 | `shared/docreview/scripts/docreview_route.py` | 주석이 #390 이 지운 CLAUDE.md 규칙(「강제는 계수하되 소실이 아니다」 · 「흡수(dedup)…」)을 인용한다(:764 · :876 · :923). test_no_write_matcher_hooks_repo.sh:42 도 같다. check_invocation_surface.p |
| 낮음 | 06-RC12 | `shared/docreview/scripts/docreview_state.py` | ask-material 의 --fix-rows · --ask-rows 와 begin-round 의 --detectors 를 넘기는 skill 이 없다. 절차서 L44 는 --fix-rows 로만 나오는 「적용 / 적용하지 않음」 수정 행을 옵션 언급 없이 설명한다. |
| 낮음 | 06-RC2 | `shared/docreview/scripts/docreview_state.py` | seed 전용 category 넷(unfounded_addition · example_as_requirement · premature_closure · inference_as_decision)의 사람말이 남아 있고, 위 주석은 코퍼스를 「네 프로필(brief · design-doc ·  |
| 낮음 | 06-RC3 | `shared/docreview/scripts/docreview_state.py` | advisory 축이 빈 프로필(docstring 의 예가 seed)이면 참고 줄을 숨기는 갈래다. 배포 프로필로는 거짓이 되지 않는다. brief · design-doc 는 advisory 축을 남기고, generic 은 must_catch 가 없어 참고 계수 자체가 서지 않는다. |
| 낮음 | 06-RC8 | `shared/docreview/scripts/docreview_state.py` | docstring 의 하위 명령 목록에 실제 명령 여섯이 빠졌다: profile-check · record-findings · declare-related · related-changes · advice-list · gate-rows. |
| 낮음 | 06-RC9 | `shared/docreview/scripts/docreview_state.py` | fix 명령에 쓰이지 않는 표면이 남아 있다. intent-pass 는 고를 수 있지만 언제나 거부되고, --scope 는 받기만 하고 cmd_fix 가 읽지 않는다. unhold 사건은 절차 글과 테스트 어디에서도 부르지 않는다. |
| 낮음 | 10-RC16 | `shared/docreview/scripts/docreview_state.py` | 하위 명령 목록이 실제보다 적다. profile-check · record-findings · declare-related · related-changes · advice-list · gate-rows 가 빠졌다. plugins/spec-distill/scripts/state_path. |
| 낮음 | 10-RC3 | `shared/docreview/scripts/docreview_state.py` | 두 옵션을 부르는 skill 이 없다. 유일한 호출자였던 intent-sync 펜스가 PR #475 로 걷혔고, 남은 쓰임은 엔진 자체 테스트뿐이다. |
| 낮음 | 14-RC22 | `shared/docreview/scripts/docreview_state.py` | 줄 출처 기록이나 계수 기록이 없던 때의 리뷰 원장을 한 번 넘기고 게이트에 공시한다. docreview_config.py:91 은 config 없는 원장을 기본값으로 읽는다. 원장 확인값 관련 변경은 7.5.0(2026-10-19)이고 나머지 도입 판은 확인하지 못했다. |
| 낮음 | 25-RC16 | `shared/docreview/scripts/docreview_state.py` | shared 의 코드 · 테스트 주석에 작업 중에만 뜻이 있던 번호가 남아 있다(Park P1 · P3 · P10, D-U3, Ruling 26/29, Task 3c R42/R43, R54, R70, 계획 P6 · P9 · P11, C16, D16, D24). D13 은 계획 파일 이름 |
| 낮음 | 28-RC13 | `shared/docreview/scripts/docreview_state.py` | 많은 스크립트 주석이 어느 설계인지 밝히지 않고 「설계 §N」 만 적는다. 한 파일에 두세 설계의 절 번호가 섞인 곳도 있다(docreview_state.py 의 §6.4 · §8.2 와 §3-1 · §3-2, check_brief.py). 다른 자리: docreview_route.py |
| 낮음 | 06-RC4 | `shared/docreview/scripts/run_docreview_codex_reviewer.sh` | codex 러너 주석이 배포 프로필을 넷이라 하고(L24 · L271), 빈 layer2 를 허용하는 이유로 seed 를 든다(L397). 빈 layer2 일 때 넣는 「(none — skip layer 2)」 갈래를 타는 배포 프로필은 없다. |
| 낮음 | 10-RC22 | `shared/docreview/scripts/run_docreview_codex_reviewer.sh` | spec-distill 에서 도는 러너가 트랩 메시지에만 `[quality-gates]` 를 붙인다. 같은 파일의 다른 줄은 `[docreview]` 다. |
| 낮음 | 24-RC13 | `shared/docreview/scripts/run_docreview_codex_reviewer.sh` | 두 플러그인이 링크해 쓰는 공유 러너가 경고 꼬리표를 quality-gates 로 박아, spec-distill 리뷰 중 난 경고도 quality-gates 의 것으로 보인다. |
| 낮음 | 26-RC4 | `shared/docreview/scripts/run_docreview_codex_reviewer.sh` | 두 플러그인이 함께 싣는 스크립트가 한쪽 이름을 박아 경고한다. 문서 리뷰 러너는 spec-distill 에서 돌아도 `[quality-gates]` 라고 하고, `runner_common.sh` 98 의 `write_failclosed` 는 누가 부르든 `[spec-distill]`  |
| 낮음 | 06-RC21 | `shared/gc/gc_common.py` | docstring 이 엔진 원장의 옛 자리를 지금 자리로 적는다. 지금 원장은 세션과 무관한 <root>/.docreview/<이름표>-<해시>/ 에 있다. |
| 낮음 | 15-RC18 | `shared/test-selection/compute-test-scope-candidates.py` | 「지원 파일 폴더」 와 테스트 이름 꼴 규칙이 세 곳에 따로 구현돼 있다: 이 함수, diff-test-results.py 158행 support_tests_of, run-test-selection.sh 의 awk. 폴더 README 는 같은 규칙이라고 적는다. 셋을 맞대 보는 테스트는 |
| 낮음 | 13-RC24 | `shared/test-selection/compute-test-scope-candidates.sh` | `--emit-guards` 를 쓰는 실행 경로가 없다. 테스트 셋만 부른다. 진단용으로 만든 것이라 결함보다는 확인거리다. |
| 낮음 | 31-RC26 | `shared/test-selection/compute-test-scope-candidates.sh` | #267 2 · 4 · 7 · 13 — 고쳐짐. 2 는 #346(#474 · #500 보강), 4 는 #452 묶음과 #346 경로 전달, 7 은 #346 응답 사본 대조, 13 은 커밋 4a94603a. |
| 낮음 | 31-RC41 | `shared/test-selection/run-test-selection.sh` | #377 여섯의 4 — 그대로. 탐침에 시간 한도가 없고 적힌 한계가 남아 있다. |
| 낮음 | 31-RC62 | `shared/test-selection/run-test-selection.sh` | #457 1 — 그대로로 보인다. TMPDIR 을 준비 명령에만 바꾸고 러너의 uv run(:121)에는 주지 않는다. 잠금 파일이 실제로 남는지는 재지 못했다. |
| 낮음 | 23-RC15 | `shared/tests/assert.sh` | 모든 셸 테스트가 이 헬퍼를 쓰지는 않는다. ok()/no() 를 따로 정의한 테스트가 여덟이다. 같은 머리의 나머지 주장(.gitignore 17 · 20-21행, spec-distill 테스트 하나가 qg lib 를 source)은 지금도 참이다. |
| 낮음 | 23-RC11 | `shared/tests/docreview_fixture_corpus.sh` | 골든 재료의 개수가 여러 자리에서 낡았다: 이 파일 6-15행(「여섯 락」 「일곱」), test_docreview_golden.sh 5 · 14 · 18 · 25 · 30행(「케이스 셋」 「6파일」 「일곱」), test_docreview_mutations.sh 30행(「일곱」), fix |
| 낮음 | 23-RC1 | `shared/tests/fixtures/adjudication/block_disposition_good.py` | 아무도 쓰지 않는 재료다. plugins · shared · tools · docs(archive · superpowers 제외)에서 이 이름을 부르는 곳이 없다. |
| 낮음 | 23-RC14 | `shared/tests/fixtures/adjudication/consumed_partial.py` | 지금 프로덕션 소비자는 held 만 읽지 않는다. 락이 읽지 않은 필드 0을 요구한다. |
| 낮음 | 23-RC12 | `shared/tests/fixtures/docreview/capture_finalize_golden.sh` | 끝에 내는 captured: 개수가 fin.json 과 state.md 만 센다. gate.json · gate.txt 가 빠져 20개를 쓰고 10이라 알린다(코드로 읽음, 실행 안 함). |
| 낮음 | 23-RC13 | `shared/tests/fixtures/docreview/cases.sh` | 공용 재료 머리의 소비자 목록이 실제보다 적다. cases.sh 는 여섯을 적지만 advice · ask · gate_plain · writer_trust_notice · mutations 도 source 한다. 같은 꼴: presence_corpus.sh 43행 「세 락」(실제 5), |
| 낮음 | 23-RC2 | `shared/tests/test_adjudication_consumed.sh` | 원장 소비자를 여섯이라 적지만 지금은 경로 넷 · 물리 파일 셋이다. 같은 자리: 이 파일 32-42행, tools/adjudication/check_consumed.py 13-19행. shared/tests/fixtures/adjudication/run_consumed.py 49 ·  |
| 낮음 | 16-RC13 | `shared/tests/test_adjudication_wiring.sh` | 주석의 앵커 분포가 지금과 다르다. 지금 skills 의 앵커는 19개이고 .py 9 · orchestrator 10 · human 0 이다. |
| 낮음 | 23-RC3 | `shared/tests/test_adjudication_wiring.sh` | 이 락이 못 재는 범위를 옛 숫자로 적는다. 지금 plugins/*/{skills,commands,agents} 의 앵커는 19개이고 .py 9 · orchestrator 10 · human 0 이다. |
| 낮음 | 23-RC7 | `shared/tests/test_agent_input_slots.sh` | 14-21행이 commands/*.md 선언 꼴을 설명하지만 2행 # guards: 에 그 글롭이 없고 plugins/*/commands/ 도 없다. 같은 뿌리의 빈 글롭: check_slots.py _DISPATCH_GLOBS 둘째(126행), check_wiring.py derive |
| 낮음 | 23-RC8 | `shared/tests/test_agent_input_slots.sh` | unmeasured 가 생기는 이유로 Workflow JS dispatch 를 든다(85-94행, fixtures/adjudication/run_slots.py 32-36행도 같다). 그런 agent 는 이제 없다. |
| 낮음 | 24-RC21 | `shared/tests/test_assert_behavior.sh` | 끝난 계획의 과제 번호로 설명해 지금 무엇을 가리키는지 알 수 없는 주석이다. 여기서 지키는 ` ✗ ` 줄을 지금 읽는 것은 merge_check.py 다. test_model_tier_sites.sh:22-23 의 「그 자리는 과제 8 이 따로 잰다」 도 같다. |
| 낮음 | 24-RC20 | `shared/tests/test_codex_runner_scratch_trap_order.sh` | 러너를 모으는 pathspec 하나가 아무 파일에도 맞지 않는다. 러너는 plugins/quality-gates/scripts 와 shared/docreview/scripts 에 있다. |
| 낮음 | 24-RC22 | `shared/tests/test_copy_of_contract.sh` | scripts/ 가 hooks/ 를 import 경로에 얹는 쪽은 지금 없다. hooks → scripts 한 방향만 남았다. |
| 낮음 | 24-RC9 | `shared/tests/test_copy_of_contract.sh` | 지금 CLAUDE.md 에 없는 조항을 근거로 인용하는 자리들이다. CLAUDE.md 는 약 35줄이고 kill switch · 컴포넌트 격리 · 플러그인 간 도달 조항이 없다. 자리: test_copy_of_contract.sh:1164 · test_docreview_agents.sh |
| 낮음 | 46-RC15 | `shared/tests/test_copy_of_contract.sh` | 임포트를 찾는 술어의 세 갈래(`import a.b` · `from .<mod>` · `from . import <mod>`)를 재는 입력이 없다. PR #319 도 이 갈래를 쓰는 실제 파일이 없다고 적어, 갈래가 깨져도 통과한다. |
| 낮음 | 46-RC20 | `shared/tests/test_copy_of_contract.sh` | 공유 정본의 사본 파일 이름을 바꾸면 검사 후보가 줄기만 한다. 개수 하한이 1 이라 빠진 것을 잡지 못한다. |
| 낮음 | 31-RC21 | `shared/tests/test_cost_disclosure.sh` | #266 20 — 그대로. 지출 승인 재유입 락이 SKILL.md 만 보고 references 는 보지 않는다. |
| 낮음 | 24-RC14 | `shared/tests/test_dispatch_disposition.sh` | 주석의 인용이 여럿 낡았다. 맨 `adversarial` agent 가 없어 그 RED 는 지금 코퍼스에 사례가 없고(93 · 100 · 172행), CHANGELOG.md:1197-1198(102행)은 지금 `## [8.16.0]` 제목 자리이며, proceed-gate.md:34-4 |
| 낮음 | 24-RC15 | `shared/tests/test_dispatch_disposition.sh` | 처분 줄 검사의 코퍼스에 `plugins/*/references/` 가 없다. 등급 락 test_model_tier_sites.sh 는 같은 dispatch 를 references 까지 훑어 두 락의 범위가 다르다. 지금 거기에 subagent_type 펜스는 없어 실제 누락은 없지만, |
| 낮음 | 36-RC17 | `shared/tests/test_dispatch_disposition.sh` | 테스트 주석의 낡은 인용과 이력 꼬리표다. 줄 번호 인용이 틀린 곳: 이 파일 102(CHANGELOG 1197 은 지금 8.16.0 머리) · 172(artifact-critique/SKILL.md:194 는 지금 290 · 308 쪽) · 261(proceed-gate.md:34-4 |
| 낮음 | 24-RC17 | `shared/tests/test_dispatch_name_defined.sh` | 머리말이 선언 줄에 없는 `commands/*.md` 글롭을 설명하고(12-18행), 선언 수도 옛것이다. |
| 낮음 | 24-RC26 | `shared/tests/test_docreview_agent_fields.sh` | 코퍼스를 도출한다고 적지만 88-89 · 101-102행은 경로 여섯을 손으로 적어, 새 사본이 생겨도 검사되지 않는다. |
| 낮음 | 24-RC25 | `shared/tests/test_docreview_agents.sh` | 머리말은 재비판 agent 의 슬롯을 셋이라 하지만 단언은 「정확히 다섯」(36-38행)이다. 43행도 critic 슬롯을 셋이라 하는데 45행은 넷을 잰다. |
| 낮음 | 24-RC16 | `shared/tests/test_docreview_copy_set.sh` | commands/ 층을 훑는 글롭이 여러 락에 남았는데 그 폴더는 없고, 다른 락이 생기는 것 자체를 막는다. 자리: test_dispatch_disposition.sh:34,84 · test_docreview_copy_set.sh:23,93 · test_plugin_root_no_cw |
| 낮음 | 24-RC24 | `shared/tests/test_docreview_golden.sh` | 골든 수가 안 맞는다. 「대표 케이스 셋」 · 「그 일곱」 이라지만 케이스는 다섯이고 골든 파일은 스물이다. 같은 낡은 수: test_docreview_golden.sh:25,30 · docreview_fixture_corpus.sh:6(「여섯 락」),8,13 · test_docrevi |
| 낮음 | 24-RC23 | `shared/tests/test_docreview_layer1_wiring.sh` | 층 1 배선 자리를 넷(seed 포함)으로 적지만(4-6 · 14 · 95행) 배포되는 프로필은 셋이다. |
| 낮음 | 23-RC18 | `shared/tests/test_docreview_mutations.sh` | 이 두 케이스는 행동 락(state · route)이 부르지 않고 변이 테스트(296 · 415행)에서만 돈다. 변이 테스트가 깨끗한 사본의 통과도 요구하므로 재지기는 한다. |
| 낮음 | 24-RC28 | `shared/tests/test_no_new_duplication.sh` | 문턱을 다시 재라면서 가리키는 knee.py 가 레포에 파일로 없다. 「나머지 네 플러그인」(244-246행)도 지금 플러그인 수(셋)와 맞지 않는 옛 기록이다. |
| 낮음 | 26-RC23 | `shared/tests/test_no_new_duplication.sh` | `tools/` 가 코퍼스 밖이고 같은 파일 안의 되풀이를 보지 않는다. 20줄 미만이거나 한 글자라도 다르게 다시 짠 것도 못 본다. 아래 중복 항목이 모두 이 틈에 있다. 머리말 가까이 48줄은 「부록 A.4 의 knee.py」 를 쓰라고 하는데 어느 문서의 부록인지는 확인하지 못했 |
| 낮음 | 24-RC5 | `shared/tests/test_plugin_root_no_cwd_fallback.sh` | 실제로 쓰이는 루트 변수는 QG · SD · PI 다. PR · PA 대입은 없어서 「PR 이 장래 거짓 RED 의 1순위」 라는 경고가 빈 경고다. |
| 낮음 | 26-RC18 | `shared/tests/test_plugin_root_no_cwd_fallback.sh` | 목록이 낡았다. project-init SKILL.md 는 `PI` 를 쓰고, `PA` 를 대입하는 SKILL.md · reference 는 없다. 코퍼스 글롭 `plugins/*/commands/*.md` 도 맞는 파일이 0개다. |
| 낮음 | 24-RC8 | `shared/tests/test_presence_corpus_behavior.sh` | presence_corpus.sh 를 쓰는 테스트를 셋으로 적고 그 셋만 돌려 확인한다. 지금은 다섯이라 test_compression_adopters.sh · test_next_session_command.sh 가 헬퍼 호출을 잃어도 이 락이 모른다. 「세 락」 · 「세 소비자」 문구 |
| 낮음 | 24-RC10 | `shared/tests/test_skill_reference_pointers.sh` | 이 락의 존재 이유로 든 파일과 절이 없다. test_copy_of_contract.sh:25 의 「실행 지점은 … Runtime gate 하나다」 도 없어진 게이트 이름을 쓴다. |
| 낮음 | 24-RC29 | `shared/tests/test_skill_reference_pointers.sh` | entry_preflight.py 를 읽는 갈래를 지나는 파일이 없다고 스스로 적은 죽은 갈래다. |
| 낮음 | 37-RC17 | `shared/tests/test_workspace.py` | 이 시험은 이 기계에 떠 있는 모든 claude 를 함께 읽고 원천이 `ok` 이기를 바란다. 다른 claude 의 작업 폴더를 못 읽으면 코드와 상관없이 RED 가 된다. 이웃 시험은 `fake_ps_path` 로 좁힌다. 시험 빈 곳도 남았다 — `terminals` 목록이 없는 ` |
| 낮음 | 37-RC18 | `shared/workspace/workspace.py` | 주석과 약속 문서가 코드와 조금씩 어긋난 채 남았다. `_repos_under` docstring 은 뿌리 폴더가 없을 때의 `([], 사유)` 갈래를 말하지 않는다. `_dirty_cell` 에는 출처를 알 수 없는 「(리뷰 재현)」 이 있다. 약속 문서의 「빈 출력과 rc 0 으로  |
| 낮음 | 37-RC9 | `shared/workspace/workspace.py` | 뿌리가 없고 지금 폴더도 읽지 못하면 `collect` 가 까닭 없이 빈 목록을 낸다. 같은 뿌리의 틈이 `qg-worktree.sh` `ws_record` 에도 있다 — 하위 명령이 아무 글 없이 실패하면 경고의 사유가 비고 종료 코드도 실리지 않는다. |
| 낮음 | 16-RC12 | `tools/adjudication/check_consumed.py` | 원장 소비자 수 설명이 감사 플러그인 삭제 전 것이다. 지금 원장을 import 하는 것은 synthesize_findings.py · synthesize_artifact_findings.py · docreview_route.py(배포 링크 둘)뿐이고, 설명이 있는 세 파일끼리도 수가  |
| 낮음 | 16-RC14 | `tools/adjudication/check_names.py` | plugins/*/commands/ 는 하나도 없고 shared/entry/check_invocation_surface.py 가 그 층을 금지하는데, 다른 검사들은 계속 그 폴더를 훑고 설명한다. 자리: check_names.py 4 · 20 · 32 · 37 · 51행, check_w |
| 낮음 | 16-RC9 | `tools/adjudication/check_slots.py` | 주석의 수와 이름이 지금과 다르다. agent 는 15개(qg 4 · spec-distill 11), steelman-builder 슬롯은 7개이고, brief · draft 태그를 가진 agent 는 없으며, qg 에는 doc-recritic 이 아니라 code-recritic 이 있 |
| 낮음 | 23-RC10 | `tools/adjudication/check_slots.py` | 슬롯 면제에는 낡음 검사가 없다. agent 나 슬롯이 사라져도 면제가 남고 테스트는 개수 상한만 본다(test_agent_input_slots.sh 117행). 지금 세 항목은 모두 실재한다. |
| 낮음 | 23-RC9 | `tools/adjudication/check_slots.py` | 스윕 주석이 옛 상태다. 「20 개 agent」(실제 15), 「steelman-builder 선언 슬롯이 다섯」(실제 7), 「brief/document/draft/seed」 계열(지금 brief · draft 슬롯 없음), 48-54 · 82-83행의 quality-gates:doc |
| 낮음 | 16-RC11 | `tools/adjudication/check_wiring.py` | 옛 skill 경로 reviewing-spec 을 설명에 쓰고(29 · 228 · 235–236 · 537행), docreview_route 면제를 「아홉 자리」(27 · 35 · 357 · 540–546 · 566행)와 「열 자리」(155행)로 다르게 말한다. 실제는 10개다. TER |
| 낮음 | 23-RC6 | `tools/adjudication/check_wiring.py` | 같은 파일이 면제 자리를 「아홉」(27 · 34 · 541-546 · 566행, _dedup_by_realpath docstring 356-359행)과 「열 자리」(155행)로 다르게 적는다. |
| 낮음 | 16-RC8 | `tools/plain-language/README.md` | 두 측정 스크립트를 부르는 곳은 이 README 와 각자의 테스트뿐이다. 8행은 2026-11-15 재측정 기준을 그대로 두고 있고, 「(권장)」 집계는 추천 장치 삭제(#391) 뒤 쓸모가 줄었다. |
| 낮음 | 35-RC6 | `tools/plain-language/README.md` | 「리뷰 결정 질문의 전문 줄 비율 100%」 기준이 그대로다. 측정기는 상태어로 시작하는 라벨이 있으면 리뷰 결정으로 세므로 qg 의 다른 「그대로 둔다」 질문도 분모에 들 수 있고, 지금 엔진의 「적용 / 적용하지 않음」 질문은 세지 못한다. |
| 낮음 | 16-RC6 | `tools/plain-language/token_boundary.py` | 머리 설명과 도움말이 이미 지워진 쉬운말 규칙 「블록」 을 넣는 일을 전제로 쓰여 있다. 또 기준 커밋에 없던 SKILL.md 가 있으면 `git show` 가 check=True 라 예외로 끝난다(코드로 읽은 것, 실행 안 함). |
| 낮음 | 14-RC19 | `tools/plugin-evals/run_evals.py` | 평가 도구가 환경에서 옛 어순의 끄기 변수도 다룬다. 이 어순을 읽는 플러그인은 이제 없다. |
| 낮음 | 29-RC12 | `tools/plugin-evals/run_evals.py` | 평가 세션에 옛 통째 끄기 이름을 넘기지만 plugins · shared · tools 에 그 이름을 읽는 코드가 없다. |
| 낮음 | 41-RC14 | `tools/plugin-evals/run_evals.py` | 평가 실행기가 넘기는 공급자 변수에 Vertex 의 `GOOGLE_CLOUD_QUOTA_PROJECT` · `GCLOUD_PROJECT` 와 Foundry 의 `DEFAULT_IDENTITY_CLIENT_ID` 가 없다. 그 변수에 기대는 환경에서는 평가가 인증에 실패할 수 있다. |
| 낮음 | 16-RC15 | `tools/suite/run-all.sh` | node 테스트 갈래(3 · 125 · 143–145 · 165 · 180 · 265–272행)가 돌릴 파일이 없다. 레포에 .mjs · .js 가 0개라 이 갈래는 tools/suite/test_suite_{leftovers,only_failed,timing}.py 의 가짜 레포에서만 |
| 낮음 | 31-RC53 | `tools/suite/run-all.sh` | #405 — 그대로. 테스트를 하나씩 차례로 돌린다. |
| 낮음 | 36-RC4 | `tools/suite/run-all.sh` | 러너가 목록을 버릴 때 합친 쪽 실패 이름 줄을 알림에 그대로 싣는다. 줄 머리에 묶이지 않은 실패 패턴이면 기준 쪽 실패로 읽힐 수 있다(지금 설정에서는 닿지 않는다고 설계가 적음). merge_check.py 는 러너가 목록을 버리고 전부 돈 것을 모른 채 「목록으로 건네 돌렸다」  |
| 낮음 | 41-RC6 | `tools/suite/run-all.sh` | 테스트가 자기 임시 폴더를 지우거나 잠그면 남긴 것 0개로 세어 깨끗하다고 본다. 폴더 만들기 실패와 SIGTERM 정리 갈래에는 테스트가 없다고 PR 이 적었다. |
| 낮음 | 46-RC7 | `tools/suite/run-all.sh` | 해가 보이지 않는 손질 둘이다. (가) macOS chmod 는 `--` 를 파일 이름으로 읽어 rc 1 을 내지만 결과를 쓰지 않는다. (나) 원장의 실행 폴더 정리가 앞에서 링크를 거절한 경로를 한 번 더 resolve 한다. |
| 낮음 | 16-RC17 | `tools/suite/suite_peers.py` | run-all.sh 가 부르는 것은 --stamp 뿐이고, 그것도 SUITE_TIMING_FILE 을 켰을 때만이다. 나머지 호출 꼴은 tools/suite/test_suite_timing.py 만 부르고, SUITE_TIMING_FILE 을 켜라는 살아 있는 문서도 없다. |
| 낮음 | 41-RC5 | `tools/suite/test_mktemp_template.py` | 템플릿 없는 mktemp 를 막는 락이 네 꼴을 놓친다: `-td` · `-tx.XXX` 묶음 옵션, `/tmp` 를 박은 템플릿, 줄 이음 `mktemp \\`, 파이썬 목록 `[\"mktemp\", …]`. 한글이 든 경로의 파일도 말없이 건너뛴다. |
| 낮음 | 36-RC5 | `tools/suite/test_suite_timing.py` | tools/suite 시험이 실제 초의 위쪽 문턱(0.25 · 0.65초)에 기대, 기계가 바쁘면 새 실패로 뜰 수 있다. 미룸이 두 번 넘어와 지금은 받는 곳이 없다. |
| 못 읽음 | 50-RC13 | `tools/suite/test_suite_only_failed.py` | 31-RC6 · 34-RC10 과 부딪힌다. 목록 모드의 대상 0개를 종료 코드 0 으로 문다. |

## E6 — 273건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 53-RC4 | `plugins/spec-distill/references/docreview-profiles/brief.md` | 번호를 떼면 보호 대상이 사라지는 보안 문장이다(design-doc.md:91 도 같다) |
| 높음 | 55-RC8 | `plugins/spec-distill/scripts/check_verbatim_coverage.py` | 끝난 옛 brief 의 재리뷰는 framing 기록을 읽는다. 기록으로 시작한 brief 의 첫 칸 대조도 같은 함수 안에서 불려, 통째로 걷으면 새 길의 record_mismatch 확인도 사라진다. |
| 높음 | 55-RC1 | `plugins/spec-distill/scripts/interview_state.py` | 옛 seed 로 시작하는 판결은 이 갈래 하나에서 나온다. 갈래만 지우면 seed 진입이 244행의 NEW 로 떨어져, 모델이 줄인 글이 새 요청으로 다뤄진다. |
| 높음 | 55-RC2 | `plugins/spec-distill/scripts/record_source.py` | 새 기록 길이 raw_source 의 싣기 함수와 seed_review_log.separator_lines 를 쓴다. 두 파일은 통째로 지울 수 없다. |
| 높음 | 09-RC1 | `plugins/spec-distill/skills/context-build/SKILL.md` | 사용자가 일찍 끝낼 때 미충족 floor 를 닫는 근거 글에 S 번호가 없다. 이 글자대로 적으면 brief 구조 게이트가 그 행을 실패로 낸다. |
| 높음 | 31-RC79 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | #487 과 같은 뿌리(이슈에 없음) — 본문이 없는 절과 옛 이름(## 확산 · ## 상태 · audit · seed)을 말하고 대응 목록으로 푼다(:96-103, :173-179, :277). worktree-entry.md:36-38,45 는 더는 만들지 않는 audit 「## 5 |
| 높음 | 55-RC9 | `plugins/spec-distill/tests/test_interview_state.py` | 이어 갈 후보의 링크 거르기 확인이 seed 진입으로만 구동된다. seed 갈래를 걷으며 함께 지우면, 기록 길이 계속 쓰는 거르기의 확인이 없어진다. |
| 높음 | 53-RC1 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 앞단 파일에 원칙 번호가 하나도 없으면 실패한다 — 번호를 걷는 결정과 정면으로 부딪힌다 |
| 높음 | 55-RC6 | `shared/settings/legacy_names.py` | 옛 이름 대응은 끝난 옛 brief 와 상태 파일을 읽는 도구 대부분이 쓴다. 걷으면 docs/superpowers/interview/ 의 기존 파일을 알아보지 못한다. |
| 중간 | 08-RC2 | `plugins/spec-distill/README.md` | 지휘 절차는 이미 team 형식을 다룬다. 아직 사실인 것은 만들 때의 기본값이 옛 형식이라는 부분뿐이다. |
| 중간 | 08-RC3 | `plugins/spec-distill/README.md` | 82 · 154 · 161행이 지금 CLAUDE.md 에 없는 절을 출처로 든다. 뿌리가 같은 것으로, 69–162행의 「devbrew 철학」 과 Law · P · AP · C 번호(79행 「철학 P13」, 129행 「philosophy P2」, references/trivia-esca |
| 중간 | 28-RC1 | `plugins/spec-distill/README.md` | Law 1–3 · P<n> · AP<n> 의 정의 문서가 지워졌는데 산 글이 그 번호를 규칙의 근거로 든다. 이름만 남고 뜻을 찾을 자리가 없다. 자리: spec-distill README(69–138) · quality-gates README(16–64) · quality-pipeli |
| 중간 | 08-RC7 | `plugins/spec-distill/dependencies.md` | README 441행은 의존마다 없을 때의 동작이 이 문서에 있다고 하지만 codex CLI 와 project-init 이 없다. PyYAML 행도 「돌아옴」 만 적고 문서 리뷰 엔진과 원장 정리의 동작은 빠졌다. |
| 중간 | 09-RC9 | `plugins/spec-distill/references/compression.md` | 세 물음(:44-47)이 뺀 문장을 「표」 에 남기라고 하는데, 그 표는 옛 seed audit 템플릿에만 있다. 지금 brief 압축에는 적을 표가 없다. |
| 중간 | 52-RC14 | `plugins/spec-distill/references/compression.md` | 세 물음이 말하는 「표」 는 옛 seed 의 audit 표다. 지금 의도 맞추기는 seed 를 만들지 않아 그 표도 새로 생기지 않는다. |
| 중간 | 31-RC85 | `plugins/spec-distill/references/docreview-profiles/brief.md` | #488 글 — 넷은 그대로: 이 줄이 기록 첫 칸에 안 맞음 · 두 프로필에 「뒤 라운드의 답이 이긴다」 없음 · record-input.md:22 끝 말 · :30 「작업 트리 안에서」. README 의 「판을 대조해 멈춘다」 는 사라져 고쳐짐. |
| 중간 | 25-RC1 | `plugins/spec-distill/references/docreview-profiles/design-doc.md` | 문서 리뷰어에게 「Law 1·2·3」을 자르지 말라고 하지만 그 셋을 정의한 산 문서가 없다. brief.md:74 도 같은 문장이고, 이 프로필은 사용자의 다른 레포에서도 리뷰어에게 간다. |
| 중간 | 28-RC2 | `plugins/spec-distill/references/docreview-profiles/design-doc.md` | 리뷰어가 받는 프로필이 「Law 1·2·3」 을 잘라선 안 되는 것으로 지시하지만 그 셋이 무엇인지 프로필에도 레포에도 정의가 없다. 같은 문장이 docreview-profiles/brief.md:74 에도 있다. RC1 과 같은 뿌리지만 판정에 쓰이는 지시라 따로 적는다. |
| 중간 | 31-RC17 | `plugins/spec-distill/references/docreview-profiles/design-doc.md` | #266 9 — 그대로. 빠진 절은 fix/ask 라 하고(:119) 수용 기준 · 목표를 바꾸면 decide 라 해(:123), 그 절이 빠졌을 때의 처분이 갈린다. |
| 중간 | 35-RC7 | `plugins/spec-distill/references/existing-first.md` | 가져온 영어 절의 판정표가 「바로 설치해 쓴다」 고 말한다. 넘김 줄과 컨텍스트 쌓기는 레포 밖 것을 사용자 승인 뒤에만 쓰라고 한다. 짝 없이 남은 「Quick Mode」(105행)와 격리한 pip 확인(100행)도 그대로다. |
| 중간 | 09-RC7 | `plugins/spec-distill/references/trivia-escape.md` | 앞단 글이 정의가 없는 원칙 번호를 근거로 인용한다. trivia-escape:3,:10(philosophy P12) · compression:70(「철학 P23 — Decisions Stay Refutable」) · proceed-gate(P17 · P23 · AP2 · AC19) · |
| 중간 | 13-RC2 | `plugins/spec-distill/scripts/check_brief.py` | `audit_pairing_errors` docstring(331-344)이 같은 세션의 다른 audit 을 빌리는 구멍이 열려 있고 `payload:` 역참조는 「아무도 읽지 않는다」 · 「스코프 밖」 이라고 말한다. 코드는 두 방법을 모두 이미 집행한다. |
| 중간 | 31-RC57 | `plugins/spec-distill/scripts/interview_state.py` | #442 4 — 그대로. 경로에 + @ ( ~ 가 들면 이어 갈 후보에서 빠진다. stderr 로 알리지만 결과는 새로 시작이다. |
| 중간 | 31-RC82 | `plugins/spec-distill/scripts/interview_state.py` | #488 git 실패 사유 — 그대로. worktree_root 의 답만 믿어, git 이 답하지 못한 때도 「다른 작업 트리」 · 「git 이 아닌 폴더」 라고 단정할 수 있다. |
| 중간 | 29-RC6 | `plugins/spec-distill/scripts/review_entry.py` | 은퇴 이름을 알리는 길이 셋으로 갈려 있다. switches.md 와 entry_preflight 가 하나, 이 스크립트(토큰 여섯과 SKIP_AUTOREVIEW)가 둘, qg run_codex_reviewer.sh:182(SPEC_CONFORMANCE)가 셋이다. 뒤 둘의 이름은 sw |
| 중간 | 52-RC2 | `plugins/spec-distill/scripts/review_entry.py` | 이 스크립트는 은퇴 알림만 내고 끄는 판정이 없다. 실패를 끔으로 치는 이유였던 스위치가 사라졌는데 spec-review SKILL.md:109 와 README:154 는 여전히 끔으로 친다. |
| 중간 | 12-RC10 | `plugins/spec-distill/scripts/roadmap_render.py` | 형식의 정본으로 옛 설계문서를 가리키는데, 지금 표 형식의 선택 칸 여섯 · 「지시 원문 범위」 칸 · 범위 하위 항목은 그 문서에 없다. |
| 중간 | 28-RC7 | `plugins/spec-distill/scripts/roadmap_render.py` | 로드맵 형식의 정본으로 2026-10-11 설계 §3 을 들지만 그 절은 옛 형식이다. 설계문서 머리를 `source_interview:` 로 적고(지금은 `source_intent:`), 크기 · 병렬 · 순서 이유 · 근거 · 흐름 · 산출물 칸과 `layout: team` 이 없다 |
| 중간 | 12-RC3 | `plugins/spec-distill/scripts/roadmap_write.py` | 거절 머리를 `job sync` 만 따로 두어서 `job new`(과제 폴더) · `original`(원자료 사본) · `extract`(원래 쓰지 않음)의 거절도 모두 「로드맵을 쓰지 않았다」 로 나온다. 실제로 하지 못한 일과 다르다. |
| 중간 | 31-RC76 | `plugins/spec-distill/scripts/seed_body.py` | #487 걷을 것 — 그대로. seed_body.py · seed_provenance.py · seed_review_log.py · seed-input.md · interview-seed-audit-template.md 와 테스트가 모두 있다. 의도 맞추기는 더는 seed 를 만들지 않 |
| 중간 | 06-RC18 | `plugins/spec-distill/scripts/seed_review_log.py` | seed 리뷰 전용 CLI(user-quotes · check-drops · log · one-line · append-verbatim)를 부르는 skill · reference 가 없다. 모듈의 읽기 함수는 여러 스크립트가 import 하므로 파일 전체가 죽은 것은 아니다. |
| 중간 | 13-RC6 | `plugins/spec-distill/scripts/seed_review_log.py` | 하위 명령 다섯(`user-quotes` · `check-drops` · `log` · `one-line` · `append-verbatim`)을 부르는 skill · reference · 스크립트가 없다. 테스트만 부른다. docstring 은 없어진 seed 리뷰와 「이 skill」 |
| 중간 | 22-RC1 | `plugins/spec-distill/scripts/seed_review_log.py` | 의도 맞추기가 seed 를 만들지 않게 된 뒤(PR #475) seed_review_log.py 의 CLI 다섯과 seed_provenance.py 의 marks(--fix 포함)를 부르는 skill · reference 가 없다. seed_review_log.py docstring L |
| 중간 | 13-RC3 | `plugins/spec-distill/scripts/spec_review_bundle.py` | `--bundle` 거절 글이 받는 종류를 epic-bundle · context-brief 둘로 댄다. 실제로는 바로 윗줄 조건이 `job`(과제 파일)도 받는다. |
| 중간 | 45-RC1 | `plugins/spec-distill/scripts/spec_review_bundle.py` | 로드맵 형식이 깨지면 이웃을 셀 수 없는데도 「이웃 에픽의 결정 — … 이웃 에픽 없음」 이라고 확인하지 않은 부재를 단정한다. 상태 계산이 깨진 로드맵의 블록을 `deps: []` · `specs: []` 로 채우기 때문이다. |
| 중간 | 09-RC13 | `plugins/spec-distill/skills/context-build/SKILL.md` | seed 갈래가 기본값으로 남아 있다. coverage-mapper dispatch 문구가 seed 를 전제하고 기록 갈래는 :451 의 산문이 덮어쓴다. :576,:580 은 지금 단계를 「framing」 으로 부른다. seed 전용 글은 SKILL :60-64,:445,:500-50 |
| 중간 | 25-RC18 | `plugins/spec-distill/skills/context-build/SKILL.md` | R 이 13줄 사이에서 라운드 번호(:445 「R1 첫 질문」 · :447 「R2 전에」)와 의례 번호(:458 · :561–572)로 쓰인다. finishing.md 도 :10–12(의례)와 :297(라운드)이 갈린다. |
| 중간 | 46-RC2 | `plugins/spec-distill/skills/context-build/SKILL.md` | coverage-mapper 를 못 띄운 사유를 그 순간 audit §2 에 적으라고 하지만, 컨텍스트 쌓기 중에는 audit 파일이 없다. 상태 파일에도 사유를 둘 칸이 없어, 세션이 끊기면 사유가 사라지고 마무리가 기억으로 적게 된다. |
| 중간 | 09-RC4 | `plugins/spec-distill/skills/context-build/references/finishing.md` | 종료 조건을 「포화이거나 사용자 종료」 둘로만 적는다(:7, :12-13). 다른 자리는 「모델 판단으로 건너뜀」 도 받는다. |
| 중간 | 31-RC70 | `plugins/spec-distill/skills/context-build/references/finishing.md` | #480 1 · 2 · 3 — 그대로. 파일이 없을 때도 「자리표를 채워」 라 하고(:581, :589), 나눈 일 칸에는 다시 돈다는 말이 없고(:605), 커밋 없음 줄이 한 줄 안에서 부딪친다(:612, :677). |
| 중간 | 09-RC24 | `plugins/spec-distill/skills/context-build/references/saturation.md` | 여러 규칙이 두 곳 이상에 풀어 적혀 있다. (가) 건너뜀과 필수 자리 둘: SKILL :310-311,:419-421,:443,:525,:588 과 이 절. (나) 종료 조건: SKILL :8,:121,:622,:637 · 이 절 · finishing :7,:23 — 여기서 이미 갈라 |
| 중간 | 14-RC7 | `plugins/spec-distill/skills/context-build/references/seed-input.md` | 의도 맞추기가 만들던 seed 로 컨텍스트 쌓기를 시작하는 길이다. 13.0.0(2026-12-11)이 seed 를 기록 파일(`type: intent-record`)로 바꾸며 받는 쪽만 그대로 뒀다. 이 구역에서 가장 큰 갈래다. |
| 중간 | 25-RC3 | `plugins/spec-distill/skills/context-build/references/steelman.md` | Law 2 분리 리뷰가 「오직 design doc」에만 적용된다고 하지만, 같은 skill 의 끝맺음은 brief 도 분리 리뷰로 보낸다. |
| 중간 | 53-RC8 | `plugins/spec-distill/skills/context-build/references/steelman.md` | 분리 리뷰가 design doc 에만 적용된다고 적지만, finishing.md:224–226 은 brief 도 분리 리뷰로 넘긴다 |
| 중간 | 09-RC22 | `plugins/spec-distill/skills/context-build/references/worktree-entry.md` | 워크트리 펜스 둘(:51-77)이 intent-sync SKILL.md:113-129,:143-154 에도 있다. 앞 펜스는 거의 같은 글자이고, 뒤 펜스는 같은 판정을 `[[ =~ ]]` 와 `case` 로 따로 구현했다. |
| 중간 | 09-RC2 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | 워크트리 절(:94-185)을 옛 글자 그대로 두고 앞의 대응 목록(:84-92)으로 읽게 한다. 이 파일에 없는 `## 확산`(:96,:101) · `## 1. 원문`(:101) · `## 상태`(:174) · `## 확정 — proceed 게이트`(:175) · audit §5(:1 |
| 중간 | 26-RC16 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | 94–185 의 워크트리 절이 이 파일에 없는 절과 산출물(`## 확산` 1번 · `## 1. 원문` · `## 상태` · `## 확정 — proceed 게이트` · audit · seed)로 말하고, 84–92 의 번역표로 메운다. 같은 질문 절차가 context-build/refer |
| 중간 | 31-RC29 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | #267 9 + 코멘트 1 — 그대로. 격리 세션에서 묶인 펜스가 거부되는 문제를 푸는 러너가 없다. #400 과 같은 뿌리다. |
| 중간 | 31-RC72 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | #480 6 · 7 — 그대로. git 이 거부한 것까지 「git 저장소가 아니다」 · 「detached HEAD」 로 알린다(finishing.md:630, worktree-entry.md:27, intent-sync:338 도). |
| 중간 | 31-RC80 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | #488 셋째 실행 — 그대로. 없는 절을 가리킨다. RC79 의 한 조각이다. |
| 중간 | 10-RC1 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | first_cell 차단 행은 복구 길을 둘만 적는다 — 「찾음이면 place, 아니면 그 갈래의 앵커 줄로 고쳐 쓴다」. 구현은 의도 맞추기 기록으로 시작한 결과물의 불일치(record_mismatch)도 같은 사유로 막는데, 그 복구인 `record_source.py place` 가 |
| 중간 | 43-RC12 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 이 skill 에는 사전 검사 줄이 없어, 모델이 새 세션에서 brief 리뷰를 바로 돌리면 은퇴한 끄기 변수를 켜 둔 사용자에게 묻지 않고 codex(웹 검색 켜짐)로 내용을 보낸다. |
| 중간 | 11-RC9 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | team 형식 로드맵을 만드는 문이 skill 에 없고, 이 레포의 로드맵 11개 가운데 `layout:` 을 가진 것은 0개다. 그런데 conducting-team · step-2~5 · dispatch · qg-review · merge-prep · epic-handoff 가 모두  |
| 중간 | 13-RC1 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 기록(`intent_record:`)으로 시작한 결과물은 `seed:` 가 `없음` 이라 판결이 늘 NO-FRAMING 이다. 그래서 로드맵 잡기는 의도 맞추기 기록이 있어도 「원자료: 없음」 을 보인다. 같은 뿌리의 자리 둘: `scripts/roadmap_draft_entry.py: |
| 중간 | 43-RC1 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 끄기 변수 표를 읽지 못했을 때도 같은 질문이 떠서, 확인하지 못한 것을 「끄던 변수가 켜져 있다」 고 단정한다. 같은 문장이 진입 skill 여덟에 있다: spec-distill 의 context-build · epic-conductor · intent-sync · roadmap-dr |
| 중간 | 43-RC7 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 로드맵 폴더의 부모가 링크라서 거절돼도 결과물 탓으로 읽혀, 그 길로는 풀리지 않는 두 길(spec 하나로 · 새 컨텍스트 쌓기)을 권한다. 같은 칸 끝의 「길 둘은 결과물의 글 자체가 틀렸을 때만 보인다」 와도 어긋난다. 둘째 자리는 같은 파일 258행. |
| 중간 | 42-RC2 | `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | 머지 명령이 실패한 뒤 PR 을 다시 읽는 일까지 실패하면(`pr=\"\"`), 확인하지 못한 것을 「거절됐고 · 달라졌다」 로 단정하고 `roadmap-merge: NONE` 과 「머지하지 않았다」 를 낸다. 실제로는 머지됐을 수 있다. |
| 중간 | 43-RC14 | `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | 머지 명령이 실패한 뒤 PR 상태도 읽지 못하면, 확인하지 못한 것을 「거절됐고 달라졌다」 로 단정한다. 「읽은 것: 읽지 못함」 이 괄호에 붙지만 앞 문장은 단정이다. |
| 중간 | 06-RC10 | `plugins/spec-distill/skills/spec-review/SKILL.md` | spec-review 와 reviewing-brief(L355)가 record-findings · observe-diff 를 「절차서의 원장 쓰기 명령」으로 꼽지만 절차서에는 두 명령이 없다. 지금은 finalize 가 안에서 기록과 관측을 함께 한다. |
| 중간 | 10-RC2 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 이 펜스가 부르는 review_entry.py 는 은퇴한 스위치를 알릴 뿐이고 정상이면 늘 진행이다. 그런데 스크립트가 깨지면 `DISABLED:entry_check_failed` 로 리뷰 전체를 멈춘다. `DISABLED:<사유>` 는 이제 사유가 하나뿐이다. |
| 중간 | 10-RC6 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 두 SKILL 과 절차서에 같은 블록이 되풀이된다. STATE_DIR 도출 묶음은 spec-review 약 9곳 · reviewing-brief 약 8곳, 표지 확인 긴 줄은 spec-review 4곳(334 · 577 · 640 · 763) · reviewing-brief 2곳 · f |
| 중간 | 43-RC11 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 끄기 변수 질문에서 멈추는 갈래에만 복귀 문장(「리뷰 없이 끝났다 — … 사용자에게 검토를 요청하라」)이 없다. 화면 없는 실행에서 멈추면 brainstorming 이 리뷰 요청 없이 나아갈 수 있다. |
| 중간 | 08-RC1 | `plugins/spec-distill/templates/roadmap-template.md` | team 형식으로 만든 로드맵에도 이 옛 규칙이 그대로 실린다. 17행의 「계획의 설계에 없던 결정」 도 같다. 생성기는 team 일 때 layout 줄을 더하고 8행의 넘김 문장만 바꾼다. |
| 중간 | 19-RC1 | `plugins/spec-distill/tests/grammar_vs_markdown_it_check.py` | 실제 문서로 문법을 교차 확인하는 검사가 `docs/superpowers/interview/*.md` 와 옛 type `interview-brief` · `interview-seed` 만 고른다. 지금 만드는 `context-brief` 문서는 모두 빠지고, `assertGreater( |
| 중간 | 19-RC2 | `plugins/spec-distill/tests/test_brief_review_state.py` | `--ledger-key framing_degradations` 와 `suppression` 축을 재는 테스트들(171–180 · 184–250 · 319–378행)이 있지만, 그 갈래를 부르는 제품 코드가 없다. 스크립트 docstring 의 「intent-sync 는 `--ledge |
| 중간 | 20-RC5 | `plugins/spec-distill/tests/test_distortion_devices.sh` | 정의 자리가 없는 원칙 번호를 모델이 읽는 두 프로필에 글자 그대로 남아 있게 잠근다. 번호만 고치면 이 테스트가 실패한다. 이 구역의 같은 뿌리: test_decompose_surface.sh:225 「재결정 규약 (P23)」, test_interview_state_flow.sh:29 |
| 중간 | 21-RC15 | `plugins/spec-distill/tests/test_r2_bypass_residue.py` | 부르는 곳이 없는 하위 명령을 시험한다: `seed_provenance.py marks`, `seed_review_log.py` 의 `log` · `append-verbatim` · `one-line` · `user-quotes` · `check-drops`. 테스트 · CHANGELO |
| 중간 | 21-RC1 | `plugins/spec-distill/tests/test_request_framing_entry.sh` | 라벨은 `/intent-sync` 명령 파일이 없다는 것인데 재는 파일은 옛 이름 `commands/request-framing.md` 다. `commands/intent-sync.md` 를 새로 만들어도 통과한다. 같은 부재를 test_stale_terms.sh:290 이 이미 잰다. |
| 중간 | 21-RC16 | `plugins/spec-distill/tests/test_request_framing_entry.sh` | 지금 의도 맞추기가 만들지 않는 seed · audit 의 이름과 절차를 문다(:63-67, :73, :91, :132-133). test_request_framing_open.sh:47-49 · :54 는 채우는 단계가 없는 interview-seed-audit-template.md  |
| 중간 | 22-RC9 | `plugins/spec-distill/tests/test_reviewing_brief_skill.sh` | 지금 CLAUDE.md 에 없는 규칙을 「(CLAUDE.md)」 로 인용한다. L75 는 실패 메시지라 테스트가 붉어지면 모델이 읽는다. 구역 밖 같은 꼴: T/test_handoff_kill_switch.sh:11 · T/test_check_brief.sh:369 · T/test_co |
| 중간 | 55-RC10 | `plugins/spec-distill/tests/test_seed_at_path_handoff.sh` | 이름은 seed 지만 대부분 의도 맞추기의 넘김과 proceed-gate.md 정본을 잰다. 통째로 지울 후보가 아니다. |
| 중간 | 25-RC23 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 이 테스트는 앞단 글에 P17 · P21 · P23 중 하나가 **남아 있어야** 통과한다(:85–86). 철학 번호를 모두 걷으면 빨개지므로 걷는 PR 이 이 단언을 함께 바꿔야 한다. 옛 번호 금지 검사(:46–50)는 다섯 파일과 roadmap-draft 만 봐서 agent · p |
| 중간 | 31-RC56 | `shared/settings/brief_body.py` | #442 2 = #489 — 그대로이고 두 이슈가 같은 문제다. 펜스 안 줄도 ANCHOR_LINE_RE 에 맞으면 앵커로 센다. |
| 중간 | 26-RC2 | `shared/settings/section6.py` | 펜스 판별이 여러 벌이고 규칙이 다르다. (1) 정본은 CommonMark 규칙이다. (2) `strip().startswith('```')` 토글: merge_prep `unfenced`(393) · `_review_places`(527), workflow_superpowers `ta |
| 중간 | 31-RC55 | `shared/settings/section6.py` | #442 1 — 그대로. 펜스 안 「## 제목」 줄이 있으면 관대 · 엄격 종결이 갈려 §6 이 모호로 막힌다. |
| 낮음 | 55-RC7 | `docs/superpowers/intent/` | seed 로 시작한 상태 파일 14개(intent 8 · interview 6)에 모두 짝 brief 가 있다. 이 레포에 seed 로 시작해 진행 중인 일은 없다. |
| 낮음 | 55-RC14 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 설계의 AC12 는 옛 seed 진입이 지금과 같게 돈다고 적는다. OQ12 는 이 기준을 뒤집는다. |
| 낮음 | 08-RC10 | `plugins/spec-distill/README.md` | 이 플러그인에는 훅이 없다. |
| 낮음 | 08-RC11 | `plugins/spec-distill/README.md` | 쓰기 도구 없는 agent 목록이 여덟만 든다. steelman-builder · integration-reviewer · relay-checker 도 쓰기 도구 없는 `tools:` 목록을 갖는다. |
| 낮음 | 08-RC12 | `plugins/spec-distill/README.md` | 조사 주장 계약을 받는 agent 는 다섯이라 「네 자리」 와 맞지 않는다. skill 의 자리 나열도 open-researcher 를 빠뜨렸다. |
| 낮음 | 08-RC13 | `plugins/spec-distill/README.md` | 기본 걸음표의 검수 도구 칸에는 통합 리뷰어 말고 `quality-gates:quality-pipeline` 도 있다. 이것은 agent 정의가 아니라 skill 이다. |
| 낮음 | 08-RC15 | `plugins/spec-distill/README.md` | README 에 Lookout 수집기(`scripts/lookout_*.py` 다섯)가 한 번도 나오지 않는다. 의존 문서는 이 수집기를 설명한다. |
| 낮음 | 08-RC6 | `plugins/spec-distill/README.md` | 「스크립트 넷 · 리더 스크립트 둘」 셈과 네트워크 설명이 낡았다. 네트워크를 쓰는 스크립트가 여기 적힌 둘보다 많다. 209행 「종료 코드는 둘 다」 의 「둘」 도 가리키는 대상이 사라졌다. |
| 낮음 | 08-RC8 | `plugins/spec-distill/README.md` | agent 는 열이 아니라 열하나이고(151행은 11종이라고 적는다), 면제 목록에 오른 이 플러그인의 칸은 하나가 아니라 둘이다. |
| 낮음 | 08-RC9 | `plugins/spec-distill/README.md` | 이 정본을 함께 쓰는 게이트는 둘이 아니라 셋이다. 의도 맞추기의 끝 질문이 빠졌다. |
| 낮음 | 16-RC10 | `plugins/spec-distill/README.md` | agent 가 「열」 이라 하나 지금 11개다. 면제는 blind-spot-prober.framing 「그 하나」 라 하나 spec-distill:steelman-builder.premises 도 면제에 올라 있다. |
| 낮음 | 22-RC33 | `plugins/spec-distill/README.md` | P21 이라는 원칙 번호를 L98 · 119 · 136 · 156 에서 저마다 다른 뜻으로 풀어 쓴다(집행 없는 스위치 이름 / STATUS 의 secret / secret 기록과 untrusted input / 링크를 따라 쓰지 않기). T/test_web_kill_switch.sh  |
| 낮음 | 27-RC21 | `plugins/spec-distill/README.md` | README 가 지금 CLAUDE.md 에 없는 절을 근거로 인용한다. |
| 낮음 | 29-RC7 | `plugins/spec-distill/README.md` | 「읽는 곳이 없다」 고 하지만 review_entry.py:48 이 알림을 내려고 읽는다. 그 알림 글(50) 도 「읽는 곳이 없어」 라고 한다. 아무것도 끄지 않는다는 뜻은 맞다. |
| 낮음 | 46-RC4 | `plugins/spec-distill/README.md` | 상태줄 예시가 설치 기록의 첫 installPath 만 쓴다. 한 플러그인이 여러 범위(사용자 · 프로젝트)에 깔려 있으면 지금 세션이 쓰지 않는 판을 부를 수 있다. |
| 낮음 | 25-RC13 | `plugins/spec-distill/agents/blind-spot-prober.md` | spec-distill 의 지침 글에 풀 수 없는 번호가 남아 있다. blind-spot-prober 는 R6(:42 · :97, 의례는 R1–R5 뿐) · AC4 :92 · C5 :95, proceed-gate.md 는 AC19 :119, interview-audit-template. |
| 낮음 | 25-RC20 | `plugins/spec-distill/agents/steelman-builder.md` | 전제 번호 P1..Pn(:66 · :92 · :102)과 사라진 철학 번호 P17(:51) · P12(:140)가 한 agent 글에 같은 꼴로 있다. 출력의 touches 칸이 전제 P<n> 을 받으므로 P17 이 전제 번호로 읽힐 여지가 있다. blind-spot-prober.md: |
| 낮음 | 54-RC14 | `plugins/spec-distill/dependencies.md` | project-init 이 의존 표에 없다. README 는 선택 의존으로 적어 둘이 갈린다. 미룬 까닭이던 「판 칸」 은 표에서 사라져 지금 더할 수 있다. |
| 낮음 | 09-RC10 | `plugins/spec-distill/references/compression.md` | 제목과 본문 첫 문장이 같은 문장이다. finishing.md:5 는 같은 내용을 「오늘부터 context-brief 도 …」 라는 지난 시점 말로 되풀이한다. |
| 낮음 | 09-RC8 | `plugins/spec-distill/references/compression.md` | 두 절(:15-23, :54-66)이 지금은 없는 seed 만들기 단계를 설명한다. 이 파일을 읽는 지금 단계는 context-build 의 brief 압축(finishing.md:3)뿐이다. |
| 낮음 | 43-RC10 | `plugins/spec-distill/references/docreview-profiles/brief.md` | 사용자가 원문에 `\\u2028` 같은 여섯 글자를 직접 쳤어도 리뷰어에게 「친 것이 아니다」 라고 단정한다. 번들은 둘을 구별하지 않는다. |
| 낮음 | 09-RC5 | `plugins/spec-distill/references/proceed-gate.md` | 실례로 든 「C4 재결정 프로토콜」 이 finishing.md 에 없다. |
| 낮음 | 09-RC6 | `plugins/spec-distill/references/proceed-gate.md` | 세 번째 채택자를 앞으로 올 일로 말하지만 채택자는 이미 셋이다. |
| 낮음 | 21-RC11 | `plugins/spec-distill/references/proceed-gate.md` | 정본(:150-174)은 채택자에게 재는 항목을 넷이라 적는데, 테스트는 다섯째(정본을 읽으라는 Read 줄)도 요구한다. 「세 번째 skill 이 채택하면」 도 이미 일어난 일이다. |
| 낮음 | 25-RC4 | `plugins/spec-distill/references/proceed-gate.md` | finishing.md 에 「C4 재결정 프로토콜」이라는 글이 있다고 실례로 들지만 그 글은 이제 없다. finishing.md 는 「재결정 규약」 · 「재결정 자체는 사용자 동의로만 한다(P23)」으로 적는다. |
| 낮음 | 10-RC18 | `plugins/spec-distill/scripts/brief_review_state.py` | 허용 값에 남은 direction_reviewer 와 suppression(옛 seed 억제 축)을 기록하라고 하는 글이 없다. |
| 낮음 | 13-RC13 | `plugins/spec-distill/scripts/brief_review_state.py` | 의도 맞추기는 이 원장을 더는 쓰지 않는다. `--ledger-key`(네 하위 명령), `LEDGER_KEYS` 의 `framing_degradations`(45), 139-145줄의 덧붙이는 갈래는 테스트만 쓴다. 253줄 주석 「훅과 state_path.py 소비자가 읽는 파일」  |
| 낮음 | 13-RC14 | `plugins/spec-distill/scripts/brief_review_state.py` | 닫힌 열거의 `direction_reviewer`(와 176줄의 「방향 리뷰어」)와 축 `suppression` 을 적는 호출을 찾지 못했다. 지금 방향성은 탐지 리뷰어의 층 1 이다. |
| 낮음 | 52-RC13 | `plugins/spec-distill/scripts/brief_review_state.py` | framing 원장 인자를 쓰는 곳은 플러그인 안에서 이 스크립트와 자기 테스트뿐이다. |
| 낮음 | 13-RC12 | `plugins/spec-distill/scripts/build_brief_bundle.py` | docstring 이 대는 함수를 코드가 부르지 않는다. 코드는 `state_of` 와 `locate_from_state` 를 부른다. `locate_from_interview`(raw_source.py:198)는 테스트만 쓴다. |
| 낮음 | 31-RC78 | `plugins/spec-distill/scripts/build_brief_bundle.py` | #487 낡은 글 나머지 셋 — build_brief_bundle.py 의 「형제」 주석은 고쳐짐. 옛 type 이름(interview-state) 픽스처는 많이 남아 있으나 일부러 옛 꼴을 재는 것과 가르지 못했다. seed 칸과 기록 칸이 함께 있을 때의 대조는 확인 못 함. |
| 낮음 | 13-RC15 | `plugins/spec-distill/scripts/check_brief.py` | skill 이 부르는 것은 `gate` 하나다. `skepticism` · `coverage` · `items` 는 테스트만 부른다. `sections` · `landscape-keys` · `tried-discarded` · `frontmatter` 는 테스트에서도 찾지 못했다. 43 |
| 낮음 | 13-RC16 | `plugins/spec-distill/scripts/check_brief.py` | 모든 AC 번호가 2026-07-25 설계 하나를 가리킨다고 하지만 파일 안에 다른 설계의 AC 번호가 섞여 있다(228 · 976 · 1401 · 1499줄 부근). 62줄의 「세 소비자」 도 지금보다 적다. |
| 낮음 | 13-RC4 | `plugins/spec-distill/scripts/check_brief.py` | §7 「분해됨」 판독의 기준을 「끝내기 커밋 펜스의 awk」 라고 댄다. 끝내기 커밋 펜스는 이제 로드맵 폴더를 도출하지 않는다. 같은 말이 있는 자리: `scripts/roadmap_draft_entry.py:67` · `:110`, `tests/test_check_brief.sh:3 |
| 낮음 | 26-RC17 | `plugins/spec-distill/scripts/check_brief.py` | 같은 플러그인에 머리말을 따로 읽는 곳이 여럿이다. 「이 스크립트 안에서」 라는 뜻이면 맞지만 글은 범위를 적지 않았다. |
| 낮음 | 13-RC21 | `plugins/spec-distill/scripts/hook_common.py` | 훅이 없는데 이름이 hook_common 이고, 담은 것은 함수 하나(`_yaml_scalar`), 소비자도 하나(`brief_review_state.py`)다. docstring 의 근거(`merge_review` · 「두 merge 스크립트」)는 지워진 파일이다. 「사본이 아니다 … |
| 낮음 | 09-RC14 | `plugins/spec-distill/scripts/interview_state.py` | 하위 명령 `seed-audit-for-session`(구현 :295-323, docstring :8)을 부르는 skill · agent · 훅 · reference 가 없다. 남은 것은 단위 테스트뿐이다. |
| 낮음 | 13-RC9 | `plugins/spec-distill/scripts/interview_state.py` | 하위 명령 `seed-audit-for-session` 을 부르는 곳이 없다. 여기서만 쓰는 `shared/settings/legacy_names.py:72#seed_audit_topic` 도 함께 죽었다. |
| 낮음 | 14-RC1 | `plugins/spec-distill/scripts/interview_state.py` | 의도 맞추기가 자기 seed audit 이름을 되찾던 명령이다(6.0.0, 2026-10-15). 13.0.0(2026-12-11)이 seed 를 없앤 뒤 부르는 skill 이 없다. shared/settings/legacy_names.py 의 seed_audit_topic(:72)도  |
| 낮음 | 14-RC10 | `plugins/spec-distill/scripts/interview_state.py` | 5.x 의 `.claude/spec-distill/<세션 id>/state.local.md` 를 docs 로 옮기는 길이다(6.0.0, 2026-10-15). 같은 세션 id 로 다시 들어올 때만 발동한다. 만드는 쪽은 없다. |
| 낮음 | 31-RC58 | `plugins/spec-distill/scripts/interview_state.py` | #442 8 — 전제가 사라졌다. rc 1 겹침은 코드에 남았지만 이 하위 명령을 부르는 skill 이 없고 테스트만 부른다. |
| 낮음 | 55-RC12 | `plugins/spec-distill/scripts/interview_state.py` | seed-audit-for-session 을 부르는 스킬이 없다. 걷으면 이슈 #442 의 항목 8 도 함께 없어진다. |
| 낮음 | 13-RC11 | `plugins/spec-distill/scripts/raw_source.py` | 하위 명령 `first-cell` 과 `review-block [--with-sections]` 를 부르는 곳이 없다. skill 이 쓰는 것은 `locate` 와 `place` 뿐이다. 함수 `first_cell_item` · `review_block` 은 살아 있다. |
| 낮음 | 43-RC3 | `plugins/spec-distill/scripts/raw_source.py` | 머리 글의 「작업 트리 밖인 기록 파일을 옆 생성기는 따라 읽는다」 가 틀렸다. 옆 생성기도 트리 밖이면 멈춘다. 다른 것은 트리 안을 가리키는 링크뿐이다. |
| 낮음 | 43-RC8 | `plugins/spec-distill/scripts/raw_source.py` | `is_file()` 이 권한 없음 · 너무 긴 이름에서 OSError 를 내면 잡지 못해, 약속한 `[raw_source] …` 한 줄 대신 traceback 으로 끝난다. is_file 자리: 120 · 129 · 181 · 436 · 469행. |
| 낮음 | 31-RC81 | `plugins/spec-distill/scripts/record_source.py` | #488 스크립트 — 셋은 그대로: argparse 오류가 [record_source] 꼴이 아님(:312-315) · 상태 파일 경로 식이 team_write.py:223,259 두 곳 · framing_notice 머리말 「표지는 그대로 적되」(team_write.py:266). w |
| 낮음 | 13-RC5 | `plugins/spec-distill/scripts/roadmap_draft_entry.py` | brief §7 의 `분해됨 — <경로>` 줄을 읽는 구현이 넷이다: `check_brief.payload_is_split`, `roadmap_draft_entry.roadmap_path`, roadmap-draft SKILL 의 sed, pr-merge 의 awk. 서로 같다는 약속은 |
| 낮음 | 42-RC10 | `plugins/spec-distill/scripts/roadmap_render.py` | RC · ST 로 끌어온 원문 줄과 `- K<n> — …` 줄은 글자가 달라 `dict.fromkeys` 가 합치지 못해, 같은 위험이 묶음에 두 번 실린다. `_section4_index`(311행)는 §4 본문 들여쓰기를 공백 두 칸으로 다시 써 원문 바이트가 남지 않는다. |
| 낮음 | 11-RC25 | `plugins/spec-distill/scripts/roadmap_write.py` | 옛 로드맵을 옮기는 일회성 명령으로 보이며, 부르는 skill · reference 가 없다. 이름은 README · 테스트(test_roadmap_migrate.py) · CHANGELOG 에만 있다. |
| 낮음 | 12-RC15 | `plugins/spec-distill/scripts/roadmap_write.py` | `migrated_text` 의 둘째 인자는 쓰이지 않는데 유일한 운영 호출자 `cmd_migrate`(585행)가 파일을 읽는 lambda 를 만들어 넘긴다. 맞춰 줄 옛 호출자는 없다. |
| 낮음 | 12-RC9 | `plugins/spec-distill/scripts/roadmap_write.py` | docstring 명령줄에 `check --brief --audit [--plan-table]` 이 통째로 없고, create · update · original · job new 가 받는 `--base` 도 없다. |
| 낮음 | 14-RC6 | `plugins/spec-distill/scripts/roadmap_write.py` | 한 줄 `- 범위: 한다 … / 안 한다 …` 를 하위 항목 꼴로 바꾸는 일회용 명령이다(7.1.0, 2026-10-17). 부르는 skill · reference 가 보이지 않는다. `read_bundle` 인자는 「옛 호출 꼴과 맞추려고 받을 뿐 쓰지 않는다」. |
| 낮음 | 22-RC2 | `plugins/spec-distill/scripts/roadmap_write.py` | migrate 하위 명령(L15 · 535 · 585 · 679 · 713)을 부르는 skill · reference · 도구가 없다. README 와 T/test_roadmap_migrate.py(249줄)만 함께 산다. |
| 낮음 | 41-RC8 | `plugins/spec-distill/scripts/roadmap_write.py` | 옛 team 형식을 깐 레포에 `designer/CLAUDE.md` 가 남은 채 `designer` 라는 팀을 만들면 거절하지 않는 것으로 읽힌다. 그러면 옛 역할 문서가 새 팀 폴더의 CLAUDE.md 로 남는다. |
| 낮음 | 13-RC22 | `plugins/spec-distill/scripts/seed_body.py` | 문법의 근거로 지워진 seed 템플릿의 예시를 든다(21 · 27 · 51 · 215줄). 2줄은 읽는 곳을 `seed_provenance.py` marks/classify 라고 하는데 `marks` 는 죽었다(RC8). |
| 낮음 | 13-RC8 | `plugins/spec-distill/scripts/seed_provenance.py` | `marks [--fix]` 를 부르는 곳이 없다. 살아 있는 것은 `classify` 하나다. docstring 대부분은 `marks` 의 규칙이다. |
| 낮음 | 14-RC5 | `plugins/spec-distill/scripts/seed_provenance.py` | 앞 판의 의도 맞추기가 seed 문장 표시를 대조하던 명령이다. 지금 부르는 skill 이 없고 `classify` 만 산다. seed_review_log.py 의 CLI(`one-line` · `append-verbatim` · `log`)도 만드는 skill 이 없는 템플릿 글에서만 |
| 낮음 | 55-RC3 | `plugins/spec-distill/scripts/seed_provenance.py` | classify 를 부르는 곳은 seed-input.md 52행 하나이고 marks 를 부르는 스킬은 없다. seed_body.py 의 소비자도 이 파일뿐이라 둘은 파일째 걷힌다. |
| 낮음 | 08-RC5 | `plugins/spec-distill/scripts/seed_review_log.py` | 하위 명령(user-quotes · check-drops · log · one-line · append-verbatim)을 부르는 살아 있는 절차가 없다. scripts/seed_provenance.py 의 marks 도 같다. 부르는 것은 테스트와, 명령 둘을 적은 RC4 의 틀뿐이다 |
| 낮음 | 09-RC15 | `plugins/spec-distill/scripts/seed_review_log.py` | 이 CLI 를 부르는 단계가 없다. `seed_provenance.py marks` 와 `raw_source.py first-cell` 도 하위 명령을 부르는 단계가 없다. 세 파일의 다른 함수 · 명령은 살아 있어 파일째 지울 수는 없다. |
| 낮음 | 55-RC4 | `plugins/spec-distill/scripts/seed_review_log.py` | CLI 다섯은 지금 어느 스킬도 부르지 않는다. 다만 ENGINE_LINE_RE · COUNT_LINE_RE 는 shared/tests/fixtures/docreview/ac15_*.py 가 import 한다. |
| 낮음 | 09-RC26 | `plugins/spec-distill/scripts/state_path.py` | usage 가 앞단 펜스들이 부르는 하위 명령 `state-root-for` · `payload-root` · `path-inside` 를 빠뜨린다(구역 밖 파일). |
| 낮음 | 13-RC17 | `plugins/spec-distill/scripts/state_path.py` | 사용법 줄이 여섯 하위 명령 가운데 셋만 댄다. `path-inside` · `payload-root` · `state-root-for` 가 빠졌고 셋 다 쓰이는 명령이다. |
| 낮음 | 13-RC18 | `plugins/spec-distill/scripts/state_path.py` | `interview_dir()` 를 부르는 코드가 없다. docstring 은 부르는 쪽이 둘이라 하고, 344줄 docstring 도 의도 폴더가 `interview_dir()` 라고 하지만 코드는 361줄에서 `intent_dirs` 를 직접 부른다. |
| 낮음 | 13-RC19 | `plugins/spec-distill/scripts/state_path.py` | `payload` 인자는 훅 입력을 받던 자리다. 실제 호출 둘은 모두 `None` 을 넘긴다. 실패 글 「env+payload empty — state write skipped」 도 훅 시절 말이다. 지금 `session-id` 명령은 쓰기를 건너뛰는 것이 아니라 exit 1 로 끝난 |
| 낮음 | 31-RC52 | `plugins/spec-distill/skills` | #400 — 결정하지 않은 물음이다. 의도 맞추기 몫은 PR #475 가 다시 지으며 줄였고, 나머지는 skill 크기 로드맵 E3–E5 와 말투 E9–E11 에 닿는다. |
| 낮음 | 09-RC12 | `plugins/spec-distill/skills/context-build/SKILL.md` | 허용하지 않는 꼴로 비밀값을 가리면 Step B 에서 사용자가 판정한다고 적었는데, 원문 대조 위반(rc 1)은 그보다 앞선 brief 리뷰 진입 게이트에서 차단된다. |
| 낮음 | 09-RC17 | `plugins/spec-distill/skills/context-build/SKILL.md` | SKILL 은 steelman trigger 를 셋으로 닫아 적고, reference 는 셋이 기본이며 다른 이유도 된다고 적는다. |
| 낮음 | 09-RC19 | `plugins/spec-distill/skills/context-build/SKILL.md` | 스위치 설명이 landscape 만 끈다고 하지만 같은 스위치가 open-researcher · coverage-mapper · 맹점 조사 · steelman 의 웹에도 걸린다. |
| 낮음 | 09-RC23 | `plugins/spec-distill/skills/context-build/SKILL.md` | 같은 문단이 이 파일에 아홉 번(:95,:112,:322,:337,:438,:604,:617,:644,:655), intent-sync 에 한 번(:299), roadmap-draft 에 두 번, spec-review 에 한 번 나온다. |
| 낮음 | 41-RC9 | `plugins/spec-distill/skills/context-build/SKILL.md` | 잰 결과를 레포 주장으로 실을 때 경로는 「돌린 파일」 이라고만 한다. gh 나 claude 처럼 레포 밖 도구를 쟀을 때 무엇을 경로로 적을지 없다. |
| 낮음 | 09-RC21 | `plugins/spec-distill/skills/context-build/references/finishing.md` | bash 펜스(:324-326) 안에 주석만 있어 돌릴 것이 없다. |
| 낮음 | 37-RC11 | `plugins/spec-distill/skills/context-build/references/finishing.md` | 나눈 일에서는 B-1 의 첫 선택지가 「확정하고 이어서 로드맵 잡기」 로 바뀌어 「확정하고 끝낸다」 가 뜨지 않는다. 그래서 이 구절의 「나눈 일이면」 조건은 설 일이 없다. |
| 낮음 | 46-RC6 | `plugins/spec-distill/skills/context-build/references/saturation.md` | 상한 환경 변수에 20자리 안팎의 수를 넣으면 셸 정수가 넘친다. 엉뚱한 큰 수로 돌거나, 「양의 정수가 아니다」 라는 틀린 까닭으로 60이 된다. |
| 낮음 | 09-RC20 | `plugins/spec-distill/skills/context-build/references/state-file.md` | 본문 절을 전부 적었다고 하지만 `### 조사 <n> — …` 원문 블록이 목록에 없다. |
| 낮음 | 09-RC16 | `plugins/spec-distill/skills/context-build/references/state-migration.md` | `trivia_escape_armed` 는 스키마(SKILL.md:158)에 있지만 읽거나 바꾸는 코드가 없고, `web_*` 필드는 이 문장 말고는 없다. :5-6 의 「이 릴리스」 · 「직전 릴리스」 도 어느 판인지 알 수 없는 낡은 말이다. |
| 낮음 | 14-RC12 | `plugins/spec-distill/skills/context-build/references/state-migration.md` | 0.x – 7.x 가 쓴 상태 파일의 옛 키(`coverage_mapper_dispatches` · `blind_spot_dispatches` · `non_user_streak` · `rereview_count` · `interview_round` 등)를 이어 갈 때 옮기는 규칙이다.  |
| 낮음 | 09-RC11 | `plugins/spec-distill/skills/context-build/references/steelman.md` | 분리 리뷰어가 설계문서에만 붙는다고 하지만 brief 도 분리 리뷰를 받는다. |
| 낮음 | 09-RC18 | `plugins/spec-distill/skills/context-build/references/steelman.md` | 라운드 규약에 추천 접미사가 있는 것처럼 말하지만, 라운드 규약은 화면의 질문에 추천 표시를 두지 않는다. |
| 낮음 | 09-RC25 | `plugins/spec-distill/skills/context-build/references/worktree-entry.md` | 이미 이슈가 쥔 결함이 그대로 남아 있다. 표의 겹치는 행과 「이미 워크트리를 물었다」 의 거짓 경우(#488), :98 의 baseRef=head 근거 · :100 문장 · :38 의 정확 일치 판독이 seed audit 템플릿 :74-75 의 `«워크트리 없음 — <이유>»` 와 어 |
| 낮음 | 31-RC71 | `plugins/spec-distill/skills/context-build/references/worktree-entry.md` | #480 4 — 그대로. worktree.baseRef=head 설정이면 틀린 근거다. 5 는 고쳐진 것으로 보인다(:100). |
| 낮음 | 31-RC86 | `plugins/spec-distill/skills/context-build/references/worktree-entry.md` | #488 main 합친 뒤 리뷰 — 「언제」 표의 겹친 두 행은 그대로(:9-12). 같은 절의 나머지와 경로 절 넷 · 품질 게이트 테스트 제안은 개별 대조 못 함. |
| 낮음 | 09-RC3 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | 이름 조회 펜스의 표지가 `framing-web` 이고, 출력(:277)은 이 skill 에 없는 「audit ### 이름 조회」 에 적으라고 한다. 바로 위 :272 가 그 말을 `## 모델의 메모` 로 풀어 읽으라고 덧붙인다. |
| 낮음 | 26-RC27 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | 기본 브랜치를 한 파일 안에서 두 방법으로 찾는다. intent-sync 114 와 worktree-entry.md 67 은 맨 `git symbolic-ref`, 같은 파일의 337 과 30 은 `repo_defaults.py default-branch --check-remote` 다 |
| 낮음 | 31-RC34 | `plugins/spec-distill/skills/intent-sync/SKILL.md` | #267 코멘트 2 — 그대로. 하니스의 worktree-<이름> 브랜치에 훅과 skill 이 다른 이름을 권한다. |
| 낮음 | 10-RC11 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 사실이 아니다. 여러 블록이 머리 전체를 싣지 않는다 — ledger-open(106)은 degrade 원장 · payload 경로 검사 줄이 없고, 표지 확인(361)은 한 줄뿐이며, codex 펜스(373)는 PR 대신 SD 를 쓴다. 넘겨받기(161) · check_deps(200 |
| 낮음 | 10-RC19 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | brief 프로필은 결정 기록이 문서 절이 아니라 audit 절이라, 이 자리에서 log-decision 은 늘 profile_decision_log_not_doc_section 으로 거부된다. 목록만 보면 부를 수 있는 명령처럼 읽힌다. |
| 낮음 | 10-RC20 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 순서 서술이 어긋난다. 100–101줄은 원장 열기 펜스를 선결(mkdir · init)과 같은 Bash 호출 앞에 붙이라 하고, 판결 표(154–158)는 HELD 면 진입 게이트로 간다고 한다. 진입 게이트와 번들은 따로 도는 단계다. |
| 낮음 | 26-RC15 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 사실이 아니다. 의존 확인(201) · 프로필(273) · ledger-guard(361) · codex(374, `SD=` 로 시작) 펜스는 그 머리로 시작하지 않는다. 루트 변수도 한 파일에서 `PR` 과 `SD` 둘이다. |
| 낮음 | 26-RC24 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 경로 절대화 · 세션 · ROOT · STATE_DIR · DEGRADE_FALLBACK_FILE 로 된 12줄 안팎의 머리가 펜스마다 되풀이된다(40 · 83 · 212 · 287 · 480 · 521, 일부만은 107 · 162 · 387 · 684). `drop_bundle()`  |
| 낮음 | 29-RC4 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 검사 하나를 건너뛰는 변수(audit 에 증거 줄이 함께 있어야 한다)인데 README 「스위치 목록」 과 switches.md 에 없다. |
| 낮음 | 29-RC5 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | SKILL 은 이 변수로 세션 id 를 주라고 안내하는데 코드 주석은 test override 라고 부르고, README 에는 이름이 없다. |
| 낮음 | 43-RC9 | `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 구조 게이트는 건너뜀 줄이 적혀 있을 때만 막는다. 나눈 일에서 codex 를 이유만 적어 건너뛰고 줄을 남기지 않으면 펜스도 게이트도 잡지 않는다. |
| 낮음 | 45-RC6 | `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 생성이 실패했을 때 커밋하지 않는 것은 지금도 글로만 지킨다. 커밋 펜스는 로드맵 폴더 · 형식 · 브랜치만 보고 직전 생성의 성공 여부는 보지 않는다. 그래서 미리 있던 로드맵이 새 분해안과 어긋난 채 커밋될 수 있다. |
| 낮음 | 06-RC6 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 절차서를 쓰는 자리를 넷이라 하지만 지금은 둘(spec-review · reviewing-brief)이다. docreview_state.py cmd_advice docstring 의 「부르는 자리는 진입 skill 셋이다」(L2795)도 틀렸다. advice 를 부르는 곳은 spec-r |
| 낮음 | 08-RC18 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 문서 리뷰 엔진을 쓰는 자리 수가 낡은 것으로 보인다. README 는 이 플러그인의 자리를 둘(design doc · brief)로 적고 seed 자리는 없어졌다. |
| 낮음 | 10-RC12 | `plugins/spec-distill/skills/spec-review/SKILL.md` | `--bundle` 이 받는 것을 둘로만 적는다(7 · 13 · 132줄). 스크립트는 team 형식 과제 파일(INTENT.md, `type: job`)도 받고 전용 안내를 낸다. |
| 낮음 | 10-RC17 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 두 SKILL 의 원장 쓰기 명령 목록(spec-review 326–328 · reviewing-brief 354–356)에 어느 절차도 부르지 않는 record-findings · observe-diff 가 있다. 엔진의 exempt-anchors · gate-rows 와 docrev |
| 낮음 | 10-RC21 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 지금은 두 SKILL 의 모델 등급 펜스가 같다. 열린 PR #508 이 spec-review 와 model_tier.py 만 고치고 reviewing-brief 는 파일 목록에 없어, 머지 뒤 두 skill 의 안내가 갈라질 수 있다. |
| 낮음 | 10-RC7 | `plugins/spec-distill/skills/spec-review/SKILL.md` | `## 입력` 의 상태 디렉토리 펜스(179–192)는 바로 다음 ledger-open 펜스(226–272)가 같은 도출 · 같은 종료 안내를 다시 하므로 따로 하는 일이 거의 없다(리졸버 파일 부재 안내만 고유). 이 펜스의 181 · 182줄과 profile-content 펜스의 4 |
| 낮음 | 10-RC8 | `plugins/spec-distill/skills/spec-review/SKILL.md` | `## 프로필` 펜스(309–312)는 PROFILE 변수만 대입하고 끝난다. Bash 호출마다 새 셸이라 값이 남지 않고, 쓰는 두 펜스(347 · 466)가 각자 다시 대입한다. 따로 돌리면 하는 일이 없다. |
| 낮음 | 26-RC33 | `plugins/spec-distill/skills/spec-review/SKILL.md` | 대부분의 가드에 붙은 복귀 문장이 165 · 489 · 517 · 735 · 829 · 889 에는 없다. 리뷰 없이 끝나는 출구에 붙인다는 규칙이라 의도일 수 있다. |
| 낮음 | 37-RC13 | `plugins/spec-distill/templates/interview-audit-template.md` | 꼬리표 `N1a` · `N1b` · `N2` 를 화면 글에서 걷은 뒤에도 템플릿 주석에 `N2` 가 남았다. 지금 읽는 쪽은 무엇을 가리키는지 알 수 없다. |
| 낮음 | 43-RC2 | `plugins/spec-distill/templates/interview-audit-template.md` | 거부 말에서 걷은 꼬리표 N2 가 템플릿 주석에 남아, 읽는 쪽이 풀 곳이 없다. |
| 낮음 | 43-RC5 | `plugins/spec-distill/templates/interview-audit-template.md` | 예시 이름이 새 꼴(-context)로 고정돼, 옛 꼴(-interview) 상태 파일에서 이어 쓰면 틀린 이름을 베끼게 된다. 자리: audit 템플릿 3 · 17행, interview-brief-template.md 10행. |
| 낮음 | 06-RC19 | `plugins/spec-distill/templates/interview-seed-audit-template.md` | seed audit 템플릿이 걷힌 리뷰 라운드를 지금 절차처럼 적는다. 머리는 source: spec-distill intent-sync 이고, 엔진 산출물을 옮기고 「이 skill 이」 처분을 적는다고 한다. |
| 낮음 | 08-RC4 | `plugins/spec-distill/templates/interview-seed-audit-template.md` | 이 틀로 문서를 만드는 단계가 없다. 의도 맞추기는 seed 와 seed audit 을 만들지 않는데 틀은 작성 지시를 그대로 싣는다(33행 one-line, 57–60행 지워진 「seed 템플릿」, 67–69행 리뷰 라운드와 append-verbatim, 73행 Phase 0, 79– |
| 낮음 | 13-RC7 | `plugins/spec-distill/templates/interview-seed-audit-template.md` | 새로 만들지 않는 seed audit 의 틀인데, 아무도 부르지 않는 명령을 쓰라고 적는다(33 · 69줄). 머리의 `source: spec-distill intent-sync` 와 77-81줄 「이 skill 이 … 적는다」 도 지금 의도 맞추기와 맞지 않는다. 남은 쓰임은 옛 기록 |
| 낮음 | 20-RC7 | `plugins/spec-distill/templates/interview-seed-audit-template.md` | 이 틀을 새로 채워 쓰는 단계가 없다. 의도 맞추기는 이제 seed 와 audit 을 만들지 않는다. 그런데 test_framing_raw_source.sh 의 tpl_* 항목 일곱(197행 type 줄 포함)과 그 변이는 이 틀의 「쓰는 법」 설명을 계속 잠근다. |
| 낮음 | 08-RC17 | `plugins/spec-distill/templates/roadmap-template.md` | 가리킨 절에는 절차가 없고 conducting-manual.md 를 가리키는 줄만 있어 한 번 더 건너간다. 이 문장은 새 로드맵마다 복사된다. |
| 낮음 | 19-RC5 | `plugins/spec-distill/tests/fixtures/reviewer-output-mixed.md` | 쓰는 테스트가 없는 fixture 다섯: `2026-05-17-test-design-bad.md` · `locked-decisions-spec.md` · `reviewer-output-mixed.md` · `v0.1.x-spec-no-locked.md` · `state-legacy-in |
| 낮음 | 19-RC4 | `plugins/spec-distill/tests/mocks/mock-codex-valid-json.sh` | 이 mock 을 쓰는 테스트가 없다. 이웃 `mock-codex-{auth-stderr,bad-json,exit1}.sh` 도 mock 으로 쓰는 테스트는 없고, qg 의 같은 이름 사본과 출력이 같은지 대조하는 곳만 있다. |
| 낮음 | 19-RC28 | `plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh` | agent frontmatter 의 model 키 부재를 이 파일, `test_brief_agents.sh`, 형제 frontmatter 테스트가 각자 잰다. |
| 낮음 | 19-RC7 | `plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh` | 가리키는 줄 번호가 틀렸다. 지금 E10 은 261–268행이고 194행은 M 블록이다. |
| 낮음 | 19-RC10 | `plugins/spec-distill/tests/test_brief_agents.sh` | 레포에 없는 작업 기록 파일을 근거로 가리킨다. `test_brief_review_state.py` 237행의 `§task-9-context.md ③` 도 같다. |
| 낮음 | 19-RC25 | `plugins/spec-distill/tests/test_brief_no_length_cap.sh` | 같은 옛 함수 이름의 부재를 층 3(74행)과 층 4(83행)에서 두 번 잰다. |
| 낮음 | 19-RC26 | `plugins/spec-distill/tests/test_brief_no_statement_cap.sh` | 이 파일과 `test_brief_bundle.sh` 는 공용 `shared/tests/assert.sh` 대신 ok()/no() 를 스스로 정의한다. 65행은 템플릿 주석 한 줄 전체가 글자까지 같은지 잰다. |
| 낮음 | 19-RC19 | `plugins/spec-distill/tests/test_brief_review_entry.sh` | `test_reviewing_brief_skill.sh` 의 `scoped_window()` · `fence()` 를 재사용한다고 네 곳(4 · 28 · 49 · 130행)에 적었지만 그 파일에는 두 함수가 없다. |
| 낮음 | 19-RC20 | `plugins/spec-distill/tests/test_brief_review_entry.sh` | 지워진 옛 리뷰 파이프라인의 이름이 없는지를 여기(181–185 · 189 · 248행)서도 잰다. 그 파일들의 부재는 형제 테스트 둘이 이미 잰다. |
| 낮음 | 19-RC21 | `plugins/spec-distill/tests/test_brief_review_entry.sh` | B-2 선택지 셋(218–219행), 「B-2 에 AskUserQuestion」(217행), 옛 이름 cross-compact 부재(285행)를 `test_conducting_interview_stage.sh` 도 잰다. |
| 낮음 | 19-RC11 | `plugins/spec-distill/tests/test_brief_review_meta.sh` | 주석은 SKILL.md 359행이 「리뷰 라운드 기록」 을 이름으로 기각한다고 하지만 그 문구는 제품에 없다. 그래서 제외 필터(`넣지 않\|도입하지 않`)가 거를 것이 없고, 부재 단언은 대상 없이 통과한다. |
| 낮음 | 19-RC12 | `plugins/spec-distill/tests/test_brief_review_ng3.sh` | `test_check_verbatim_coverage.sh` 의 check_brief_invariant 와 같은 불변식(`state_path` · `user_statements` 부재 + 불변식 문장)을 두 번 잰다. 이쪽은 옛 상태 파일 이름 `state.local.md` 만 찾아 지 |
| 낮음 | 19-RC13 | `plugins/spec-distill/tests/test_brief_review_ng3.sh` | 부재 스윕이 skills · agents · scripts · templates · shared/settings 만 훑고 `plugins/spec-distill/references/` 를 빠뜨린다. |
| 낮음 | 19-RC22 | `plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh` | 「docs/audits 가 없어도 도는가」 를 재는데 그 폴더가 이제 레포에 없어, 빼고 복사한 트리가 원본과 같다. 그 전제로 `test_brief_agents.sh` 를 통째로 다시 돌린다. |
| 낮음 | 19-RC27 | `plugins/spec-distill/tests/test_brief_verbatim_full.sh` | 세 사례가 `test_check_verbatim_coverage.sh` 의 U2-T4 · C5 와 같은 검사기 행동을 잰다. |
| 낮음 | 19-RC24 | `plugins/spec-distill/tests/test_check_brief.sh` | 주석은 기대 행 수가 8 이라 하지만 1089행 코드는 12(시작 4 + 종결 2, × 2)를 쓴다. |
| 낮음 | 19-RC30 | `plugins/spec-distill/tests/test_check_brief.sh` | 머리 주석은 audit 절을 다섯 + §6 으로 설명하지만 검사기의 AUDIT_SECTIONS 는 일곱이다. §7(확산 원자료) 제목을 뺐을 때의 사례는 읽은 범위에서 찾지 못했다. |
| 낮음 | 19-RC23 | `plugins/spec-distill/tests/test_check_brief_frontmatter.py` | import 줄은 지금 70행이고, 3–4행의 「interview-brief-*.md 74건」 도 지금은 payload 만 85개 안팎이다. |
| 낮음 | 19-RC3 | `plugins/spec-distill/tests/test_codex_findings_to_yaml.py` | 주석은 실제 배포가 design keyset 을 쓴다고 하지만 `--emit-keys design` 을 넘기는 제품 호출이 없다. `DESIGN_KEYS` 와 `codex_extract_or_fallback` 은 부르는 곳이 없는 코드이고, design keyset 은 이 테스트(30  |
| 낮음 | 19-RC8 | `plugins/spec-distill/tests/test_compression_adopters.sh` | 머리 주석이 `test_brief_agents.sh` 의 F3 락을 지금 있는 것처럼 가리키지만 그 블록은 지워졌다. |
| 낮음 | 19-RC9 | `plugins/spec-distill/tests/test_compression_adopters.sh` | 98–109행 루프는 채택자의 표면 파일이 0건인지만 보는데, 채택자 목록 자체를 SKILL.md · references 파일에서 뽑으므로 그 실패 갈래에 닿을 수 없다. 통과 줄도 내지 않는다. |
| 낮음 | 19-RC14 | `plugins/spec-distill/tests/test_conducting_interview_stage.sh` | 단언 범위를 좁힌 이유로 든 두 문구가 제품 어디에도 없다. |
| 낮음 | 19-RC15 | `plugins/spec-distill/tests/test_conducting_interview_stage.sh` | 417–420행 주석은 episode 필드를 비교하는 재파견 바운드가 있다고 하지만, 같은 파일 337–341행은 그 바운드를 쓰지 않는다며 필드의 부재를 잰다. 95–96행의 줄 번호 `:425` · `:502` 는 옛 위치이고, 108행 「옵션 라벨 4종」 과 달리 126행은 셋을  |
| 낮음 | 19-RC16 | `plugins/spec-distill/tests/test_conducting_interview_stage.sh` | 파일 이름과 머리말이 옛 skill 이름 conducting-interview 이고 재는 대상은 `skills/context-build` 다. 6행 `SKILL` 과 11행 `CMD` 는 같은 파일을 가리킨다. |
| 낮음 | 19-RC17 | `plugins/spec-distill/tests/test_conducting_interview_stage.sh` | 618–620행(AC3/C9)과 664행(G7)이 똑같은 SKILL 줄 상한 단언을 두 번 한다. |
| 낮음 | 19-RC18 | `plugins/spec-distill/tests/test_conducting_interview_stage.sh` | 오래전에 사라진 이름의 부재만 재는 단언이 많다: 291 `drafting-spec`, 311–313 옛 카운터, 339 정체 필드 셋, 345 `pending_locked_decisions`, 642–644 `teach-lite/heavy/beat` 등, 683–702, 753–766 |
| 낮음 | 20-RC6 | `plugins/spec-distill/tests/test_context_worktree_entry.sh` | 라벨은 의도 맞추기가 지금 audit §5 에 거절 기록을 적는다고 하지만, 지금 그 줄은 기록 파일의 「## 모델의 메모」 로 간다. 판정 펜스가 거절을 읽는 갈래(worktree-entry.md:34-40)와 그것을 재는 C5 · C6 · C8 · C9 · C11-C17 칸은 옛 s |
| 낮음 | 31-RC74 | `plugins/spec-distill/tests/test_context_worktree_entry.sh` | #480 11 · 13 · 14 — 그대로. 로컬 커밋 수 펜스를 실행하는 시험이 없고, 앞 루프 설정에 기대고(:131-133), 머리 주석(:2-3)에 잠그는 것이 다 적혀 있지 않다. |
| 낮음 | 20-RC16 | `plugins/spec-distill/tests/test_finish_commit_roadmap.sh` | 같은 끝내기 커밋 펜스(context-commit)를 test_interview_state_flow.sh 와 나란히 뽑아 같은 거절 갈래를 두 번 돈다. 짝: 기본 브랜치(136-139 ↔ flow 135-139), origin/HEAD 없음(154-158 ↔ flow 179-182), |
| 낮음 | 31-RC75 | `plugins/spec-distill/tests/test_finish_commit_roadmap.sh` | #480 10 · 12 · 끝 절 — 10 은 기록만 바뀐 경우가 생겨 일부 고쳐짐(seed 경우는 확인 못 함). 12 는 까닭 주석이 있어 풀린 것으로 보인다. 템플릿 문구는 사라졌고 9차 테스트 빈틈은 확인 못 함. |
| 낮음 | 20-RC1 | `plugins/spec-distill/tests/test_finish_pr_merge.sh` | 머리 주석이 PR · 머지 · 다시 확인 펜스를 roadmap-draft SKILL.md 에서 뽑는다고 적지만, 실제로는 references/pr-merge.md 에서 뽑는다. SKILL.md 에서 뽑는 것은 커밋 펜스 하나다. 같은 뿌리: 2행 「분해된 인터뷰 끝맺음의 PR 펜스」,  |
| 낮음 | 41-RC11 | `plugins/spec-distill/tests/test_finish_pr_merge.sh` | 일괄 치환이 `command -v mktemp` 에까지 템플릿을 붙였다. 둘째 인자는 뜻이 없고, PR 은 bash 에서 우연히 맞는다고 적었다. |
| 낮음 | 20-RC24 | `plugins/spec-distill/tests/test_finishing_block_scope.py` | 머리 설명이 지금 재는 범위보다 좁다. 이 파일은 redecompose.md · roadmap-draft SKILL · pr-merge.md 도 재고, finishing.md 의 bash 펜스는 열 개다. 같은 꼴: test_dispatch_profile_inline.sh 머리 목록에  |
| 낮음 | 20-RC22 | `plugins/spec-distill/tests/test_fresh_evidence.sh` | 만들고 쓰지 않는 변수(11행)와 임시 폴더(24-26행)가 있다. test_decompose_surface.sh:77 과 test_end_gates.sh:365 는 바로 윗줄과 글자가 같은 대체 추출이라 결과가 달라질 수 없다. |
| 낮음 | 20-RC20 | `plugins/spec-distill/tests/test_handoff_design_mode.sh` | 같은 글을 같은 기대값으로 두 파일이 재는 작은 겹침 묶음이다. (가) design-doc must_catch 전체: 이 파일 109-110 ↔ test_distortion_devices.sh:75. (나) 분해된 일의 리더 줄: test_decompose_surface.sh:124-1 |
| 낮음 | 20-RC4 | `plugins/spec-distill/tests/test_handoff_kill_switch.sh` | 머리 주석(4-21행)이 지금 CLAUDE.md 에 없는 P21 을 인용하고, 끝난 엔진 전환의 과제 번호(T7 · T8 「이 커밋에서」)를 지금 일처럼 적는다. 재는 것은 은퇴한 이름 DEVBREW_SPEC_DISTILL_SKIP_HANDOFF_CHECK 의 부재 하나다. |
| 낮음 | 20-RC3 | `plugins/spec-distill/tests/test_intent_layers_release.sh` | guards 줄과 --emit-scanned(8행)가 plugins/quality-gates/README.md 를 훑는다고 적지만 본문(26-31행)은 두 CHANGELOG 와 spec-distill README 만 읽는다. 이 파일이 재는 것은 이미 나간 판의 CHANGELOG 절 글 |
| 낮음 | 20-RC25 | `plugins/spec-distill/tests/test_intent_sync_blocks.sh` | 본문 182행이 scripts/record_source.py 를 실제로 돌리는데 guards 와 --emit-scanned(10-12행)에 그 파일이 없다. 그 스크립트만 바꾸면 이 테스트가 겨냥 대상으로 골라지지 않을 수 있다. |
| 낮음 | 21-RC9 | `plugins/spec-distill/tests/test_overdesign_rubric.sh` | 다른 파일의 줄번호 인용이 낡았다. :200 의 run_docreview_codex_reviewer.sh:434 는 지금 442 부근, :248 의 docreview_state.py:861 은 지금 울타리 계산 함수, :158 의 test_docreview_profiles.sh:47-5 |
| 낮음 | 21-RC22 | `plugins/spec-distill/tests/test_plain_gate_templates.sh` | 다음 단계 줄의 꺾쇠 자리표 규칙을 세 테스트가 잰다. 이 파일의 단락 번호는 ⑥ 다음이 ⑨ 다. |
| 낮음 | 21-RC23 | `plugins/spec-distill/tests/test_pm_interview_entry.sh` | 같은 부재를 test_stale_terms.sh:289 가 잰다. :23 은 라벨이 「re-entry 참조 보존」 인데 `context-build` 낱말이 있는지만 본다. 파일 이름도 옛 skill 이름이다. |
| 낮음 | 21-RC10 | `plugins/spec-distill/tests/test_proceed_gate_adopters.sh` | 머리가 인용하는 두 문장(spec-review AC19 「기계적 검증 앵커가 거기 산다」, 정본의 「각 skill 표면에 …」)이 지금 그 파일들에 없다. 「세 번째 채택자가 나와야」(:185-189)라 하지만 intent-sync 가 이미 셋째다. :31 · :171 의 「옵션 ①」  |
| 낮음 | 21-RC5 | `plugins/spec-distill/tests/test_r2_bypass_residue.py` | 끝난 설계문서의 `## 미룸` 행 글자를 문다(:30, :181-189, :253-256, :355-358, :397-401). 그 문서를 archive 로 옮기면 실패하지 않고 SkipTest 로 조용히 빠진다. |
| 낮음 | 25-RC24 | `plugins/spec-distill/tests/test_readme_sync.sh` | 번호를 글자로 재는 나머지 테스트다. AP2: test_end_gates.sh:104–106 · test_request_framing_entry.sh:154–156 · test_review_handoff_order.sh:357. README: 이 파일 :132(AP9) · :175(La |
| 낮음 | 21-RC2 | `plugins/spec-distill/tests/test_request_framing_entry.sh` | 의도 맞추기 절차를 1–5번 줄 다섯으로 센다. 실제 절차는 여섯이라, 6번이 빠지거나 더 늘어도 통과한다. |
| 낮음 | 21-RC21 | `plugins/spec-distill/tests/test_request_framing_entry.sh` | 의도 맞추기 기록 커밋 블록을 두 테스트가 따로 뽑아 돌린다. 겹치는 경우: 기록 하나만 커밋 · stage 된 다른 파일 보존 · 이미 커밋됨 · 기본 브랜치 거절 · detached HEAD 거절 · 의도 폴더 밖 거절. |
| 낮음 | 31-RC87 | `plugins/spec-distill/tests/test_request_framing_entry.sh` | #490 — 그대로. 절차는 여섯 걸음인데 다섯까지만 세어, 여섯째가 지워지거나 바뀌어도 통과한다. |
| 낮음 | 21-RC7 | `plugins/spec-distill/tests/test_rereview_cap_consistency.sh` | 머리는 상수의 자리를 docreview_state.py 라 하고 어떤 락도 대조하지 않는다고 적었다. 실제 단언(:35, :83)은 docreview_config.py 의 DEFAULTS 를 잰다. :107 · :119 의 `REREVIEW_CAP = [0-9]+` 는 맞는 자리가 없고 |
| 낮음 | 21-RC13 | `plugins/spec-distill/tests/test_research_agents_frontmatter.sh` | 지금 재는 agent 는 셋이다(repo-researcher · saturation-judge · open-researcher). |
| 낮음 | 21-RC12 | `plugins/spec-distill/tests/test_research_claims_contract.sh` | 머리는 네 곳, :10 은 2+1, :89 는 세 곳이라 적었는데 실제 단언은 SKILL.md 4 + steelman.md 1, 모두 다섯이다. |
| 낮음 | 21-RC19 | `plugins/spec-distill/tests/test_review_hook_removed.py` | 끝난 Stop 훅 제거의 잔존 스캔이다. `구조 검증` · `자동 dispatch` · `mandate` · `born` 같은 일반 낱말을 배포 파일 전체에서 계속 금지해, 무관한 글도 걸릴 수 있다. :255 주석은 면제 자리가 셋이라 하지만 docstring :23-25 는 넷이다. |
| 낮음 | 21-RC3 | `plugins/spec-distill/tests/test_review_hook_removed.py` | spec-distill 에 hooks/hooks.json 이 없어 바로 return 한다. 늘 통과한다. 파일 부재는 test_brief_review_meta.sh T18 이 이미 잰다. |
| 낮음 | 22-RC27 | `plugins/spec-distill/tests/test_reviewing_spec_design_only.sh` | drafting-spec 부재를 L65 와 L85 에서 두 번 잰다. L58-64 의 re-consensus · mode_b_violation · spec-mode 도 오래전 이름의 부재다. |
| 낮음 | 22-RC14 | `plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh` | 머리 주석은 이 은퇴한 전역 변수의 이름도 대는지 잰다고 하지만 본문에 그 단언이 없다. L7-9 의 「넷/셋」 개수도 여기 묶여 있다. |
| 낮음 | 22-RC22 | `plugins/spec-distill/tests/test_roadmap_draft_skill.sh` | guards 와 --emit-scanned 는 skills · references 만 선언하는데 본문은 README · CHANGELOG · plugin.json · scripts 도 읽는다. 그 파일들만 바뀌면 이 테스트가 후보에서 빠질 수 있다. |
| 낮음 | 22-RC28 | `plugins/spec-distill/tests/test_roadmap_draft_skill.sh` | 아무도 읽지 않는 은퇴 변수(일부는 DEVBREW_SPEC_DISTILL_DISABLE_BRIEF_REVIEW 도)를 테스트 머리에서 unset 한다. 구역 안: T/test_state_storage_e2e.sh:9 · T/test_status_split_brief_without_roa |
| 낮음 | 22-RC18 | `plugins/spec-distill/tests/test_roadmap_write.sh` | sha256 핀을 템플릿이 바뀔 때마다 갈아 왔다(「기준 값 갱신」 주석 네 번). 「변경 전과 같다」 는 더 참이 아니고, 지금은 템플릿이 바뀌었다는 것만 알린다. |
| 낮음 | 22-RC25 | `plugins/spec-distill/tests/test_roadmap_write_check.py` | 두 테스트가 같은 입력으로 같은 줄을 잰다. |
| 낮음 | 22-RC24 | `plugins/spec-distill/tests/test_saturation_reference.sh` | 네 옛말의 부재(L161-163)는 T/test_stale_terms.sh V13 · V8 · V7b 가 전역으로 잰다. |
| 낮음 | 44-RC3 | `plugins/spec-distill/tests/test_saturation_reference.sh` | PR #384 의 표가 이 테스트의 문장 핀 일부를 앞단 로드맵에 알리기 전까지 남긴다고 했다. 앞단 로드맵은 닫혔고, 레포의 plugins · shared · docs 에는 알렸다거나 처분했다는 글이 없다. |
| 낮음 | 22-RC23 | `plugins/spec-distill/tests/test_seed_at_path_handoff.sh` | 압축 꼴 부재(L99 · 100 · 135 · 136 · 137 · 151 · 153 · 181 · 185 · 229 · 233)를 T/test_stale_terms.sh V15(L403-423)가 전역으로 이미 잰다. L188-192 · 203-206 · 241-243 은 지운 긴 문 |
| 낮음 | 22-RC21 | `plugins/spec-distill/tests/test_seed_input_provenance.sh` | # guards: 와 --emit-scanned(L15)는 seed_review_log.py 를 읽는다고 하지만 본문은 읽지도 돌리지도 않는다. L11 CI · L12 IV 는 같은 context-build SKILL 을 가리키는 두 변수다. |
| 낮음 | 22-RC16 | `plugins/spec-distill/tests/test_seed_review_log.sh` | 감사 파일 제목이 여섯이라고 하지만(L29 · L36) 지금은 일곱이다. |
| 낮음 | 37-RC12 | `plugins/spec-distill/tests/test_spec_review_commit_fence.sh` | 논리 경로(링크로 들어온 cwd, macOS 의 /var)로 설계문서를 넘기는 경우를 도는 칸을 찾지 못했다. 같은 꼴의 context-commit 펜스에는 그 칸이 있다. |
| 낮음 | 28-RC3 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 정의가 사라진 번호가 산 글에 남아 있어야 통과하는 테스트가 있어 RC1 을 고치면 붉어진다. quality-gates/tests/test_plain_readme.sh:15 도 `## Principles Instantiated` 제목을 「레포 규칙 이름」 이라며 요구한다. |
| 낮음 | 22-RC4 | `plugins/spec-distill/tests/test_stage_read_budget.sh` | 단계별 읽기 줄 수 상한의 기준이 skill 을 가르기 전 값이다. 지금 값은 intent-sync 375줄, context-build 660+708=1368줄, roadmap-draft 258+243=501줄이라 의도 맞추기 · 로드맵 잡기 상한은 서너 배로 늘어야 붉어진다. |
| 낮음 | 22-RC6 | `plugins/spec-distill/tests/test_stage_split.sh` | 끝난 이름 바꾸기의 옛 표지 둘의 부재를 잰다(L49-57). 되돌아올 길이 없고, 같은 낱말은 T/test_stage_words.sh 의 STAGE 정규식이 이미 전역으로 잰다. |
| 낮음 | 22-RC11 | `plugins/spec-distill/tests/test_stale_terms.sh` | 지운 두 쓰기 훅의 책임을 Stop 훅이 받았다고 적었으나 이 플러그인에는 훅이 없다. L196 의 「README:50-62 가 이미 그 문체다(삭제 연혁)」 도 틀리다. |
| 낮음 | 22-RC30 | `plugins/spec-distill/tests/test_stale_terms.sh` | 지운 파일 39개의 부재를 개수 핀과 함께 재고(L241-306), V9 · V12 · V14 도 오래전 어휘의 부재다. 목록은 늘기만 하는 구조다. |
| 낮음 | 22-RC7 | `plugins/spec-distill/tests/test_state_path.sh` | 파일 이름이 context 로 바뀐 뒤 맞는 파일이 없는 정리 줄이다. |
| 낮음 | 22-RC10 | `plugins/spec-distill/tests/test_steelman_builder_scope.sh` | 옛 토큰 세 개의 부재 단언(L83-86)이 근거로 드는 회귀 경로가 더는 없다. L28 · 78 · 93 · 99 · 111 의 옛 어휘 부재도 같은 성격이다. |
| 낮음 | 22-RC17 | `plugins/spec-distill/tests/test_steelman_builder_scope.sh` | 가리킨 줄번호가 틀리다. T/test_blind_spot_prober_frontmatter.sh L37 도 같다. 두 파일의 E10 단언 둘(상한 표현 · 병렬 금지)은 같은 정규식의 사본이고 재는 agent 만 다르다. |
| 낮음 | 17-RC34 | `plugins/spec-distill/tests/test_web_kill_switch.sh` | (구역 밖) 이 구역의 lib 을 줄번호로 가리키는데 밀렸다. obs_known_candidates 는 209-259행, obs_call_count 는 270행 근처다. |
| 낮음 | 22-RC12 | `plugins/spec-distill/tests/test_web_kill_switch.sh` | docreview 프로필을 넷이라 하고 seed 를 넣지만 지금은 셋이다(L89-92). L146 의 「표에 이미 있는 여섯 곳」 도 지금 expected_posture 표는 네 이름이다. |
| 낮음 | 14-RC4 | `shared/settings/legacy_names.py` | 새 머리 키와 옛 머리 키(`source_intent` · `source_interview`) 쌍을 내는 함수인데 배포 코드가 부르지 않는다. |
| 낮음 | 14-RC8 | `shared/settings/legacy_names.py` | 9.3.0(2026-11-24)이 `interview-*` 를 `intent-*` · `context-*` 로 바꾸며 옛 종류 글자 · `source_interview` 머리 키 · `-interview` 이름 꼬리 · `docs/superpowers/interview/` 폴더를 계속  |
| 낮음 | 28-RC19 | `shared/settings/legacy_names.py` | interview 와 intent 가 둘 다 있는 것은 결함이 아니라 개명의 흔적이다. 새 기록은 docs/superpowers/intent/ 에 `-intent` · `-context` 이름으로 쓰고, 옛 docs/superpowers/interview/ 와 `-interview` 이 |
| 낮음 | 29-RC10 | `shared/settings/legacy_names.py` | 레포 설정의 옛 키 `interview_dir` 는 새 키가 없을 때 `intent_dir` 값이 되고 알림이 난다. 이 별칭과 같은 모듈의 옛 폴더 · 옛 이름 갈래를 언제 걷을지는 코드와 README:336 에서 찾지 못했다. |
| 낮음 | 43-RC6 | `shared/settings/legacy_names.py` | 새 키의 값이 `~` · `null` 처럼 YAML 로는 값 없음인 글자면 그 글자를 경로로 고르고 옛 키를 보지 않는다. |
| 낮음 | 24-RC31 | `shared/tests/test_docreview_profiles.sh` | 필수 필드만 세는 머리말이고, 선택 필드 must_catch 와 설정 키는 말하지 않는다. 스키마 위반 rc 2 는 test_docreview_profile_schema.sh 와 일부 겹치지만 재는 필드가 달라 결함으로 보지 않는다. |
| 낮음 | 31-RC15 | `shared/tests/test_docreview_profiles.sh` | #266 4 · 5 · 8 · 15 · 16 · 18 — 고쳐짐. 4 · 5 · 15 · 16 · 18 은 #337 로드맵 E7(PR #395 · #433)이 맡았다. 8 도 지금 코드에 chore/x 대조가 있다. |
| 못 읽음 | 01-RC20 | `plugins/spec-distill/README.md` | 살아 있는 문서의 경로는 대부분 마크다운 링크가 아니라 백틱이다. plugins 의 md 에서 CHANGELOG 와 tests 를 빼면 백틱 경로가 든 줄은 약 208줄이고(이 README 만 77줄), 상대 경로 마크다운 링크가 든 줄은 한 자릿수다. 끊긴 수가 아니라 후보의 크기다. |
| 못 읽음 | 01-RC15 | `plugins/spec-distill/references/research-claims.md` | 지난 조사에서 레포로 확인했다고 친 사실 4건 중 3건의 전제가 틀렸고, 경로는 모두 실재했다. 발견을 로드맵에 올리기 전에 반대쪽 사실을 다시 읽는 걸음이 필요하다. |
| 못 읽음 | 38-RC8 | `plugins/spec-distill/references/research-claims.md` | 지난 조사에서 레포로 확인했다고 친 사실 4건 중 3건의 전제가 틀렸고, 넷 다 실재하는 파일을 가리켰다. 받은 계약 전문에서 읽음. |
| 못 읽음 | 50-RC8 | `plugins/spec-distill/tests/test_context_worktree_entry.sh` | 26-RC16 · 31-RC79 와 부딪힌다. 옛 이름(audit §5)이 든 글을 문다. |
| 못 읽음 | 50-RC4 | `plugins/spec-distill/tests/test_raw_source_profiles.sh` | 25-RC1 · 28-RC2 와 부딪힌다. brief 프로필 본문에 이 문장 전체가 있어야 통과한다. |
| 못 읽음 | 38-RC11 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 번호가 하나도 없으면 실패하는 단언이다. test_brief_review_meta.sh:18 도 README 에 「Law 2」 가 있어야 통과한다. scripts/check_verbatim_coverage.py 는 P21 을 식별자(P21_PLACEHOLDER_RE)와 판정 글에 쓰고  |
| 못 읽음 | 47-RC6 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 앞단 다섯 파일과 roadmap-draft 폴더에서 P17 · P21 · P23 이 모두 사라지면 붉어진다. 31-RC22 와 함께 고쳐야 한다. |

## E7 — 214건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 12-RC2 | `plugins/spec-distill/references/conducting-step-6.md` | 지시서는 넘김 확인 줄의 키(해시 8자)를 파이썬 함수 `confirm_line` 이 만든다고 하는데, 그 함수를 부르는 명령줄이 없고 운영 코드에서 부르는 곳도 없다(테스트 넷뿐). 상태 계산의 넘김 줄에도 키 칸이 없어, 리더는 `python3 -c` 로 직접 부르거나 키를 지어내야 |
| 높음 | 11-RC1 | `plugins/spec-distill/references/conducting-team.md` | 이 조건은 실제 때와 어긋난다. 걸음 보기는 단계 「구현 중」 에서만 다음=검수 를 낸다. 앞 불릿(31행)대로 받음 줄을 적으면 「구현 끝」 이 되어 지금=검수 · PR 전 확인, 다음=머지로 바뀐다. 글대로 하면 검수 묶음을 보낼 때가 오지 않거나, 구현이 끝나기 전에 조건이 참이  |
| 높음 | 11-RC2 | `plugins/spec-distill/references/conducting-team.md` | team 검수에서 통합 리뷰어를 띄우는 쪽이 둘이다. 32행은 리더가 `start_bundle.py --stage review` 묶음으로 띄우고, 33행은 머지 준비 담당자가 부른다. 담당자 틀은 `ledger review-pack` 만 쓰고 시작 묶음을 말하지 않는다. 33행 길로 가 |
| 높음 | 11-RC3 | `plugins/spec-distill/references/conducting-team.md` | team 형식에서 PR 을 언제 여는지 적은 곳이 없다. 이 문장대로면 걸음 4 의 「구현 대조 → write-sections → gh pr create」 를 그대로 해서 검수 앞에 PR 을 연다. 그러나 22행 「PR 이 열리면 … 옮긴다」 와 qg-review.md 「PR 이 아직  |
| 높음 | 11-RC8 | `plugins/spec-distill/references/redecompose.md` | 재분해 절차가 옛 형식 열한 칸 표만 안다(43 · 102행, 새 묶음 파일 `<id>.md` 를 말하는 121행과 §7). 실제 표는 11칸 또는 선택 칸을 더한 17칸이고, team 이면 끝에 「지시 원문 범위」 가 붙는다. team 의 `update` 가 내는 종료 코드 4(손으로 |
| 높음 | 12-RC1 | `plugins/spec-distill/scripts/conductor_branch.py` | `delete` 가 거절될 때 내는 오류 글 둘(1023 · 1024행)이 다음 쓰기 명령으로 `send` · `ack` 를 든다. 그 명령은 편지(conductor_mail)와 함께 걷혀 지금 없다. |
| 높음 | 31-RC3 | `plugins/spec-distill/scripts/conductor_ledger.py` | #265 3 — 그대로. 작업 트리를 지우기 전 확인이 git 이 무시하는 파일(.env 등)을 보이지 않는다. |
| 높음 | 34-RC9 | `plugins/spec-distill/scripts/conductor_ledger.py` | worktree 를 지우기 전 확인이 git 이 무시하는 파일(.env · 로컬 메모)을 보이지 않는다. 따르면 알림 없이 잃는다. |
| 중간 | 54-RC7 | `docs/superpowers/specs/2026-11-14-team-file-contract-design.md` | 받는 곳이 R5 로 남은 행 가운데 여덟은 할 일이 없다. 사용자가 만들지 않기로 했거나 대상이 없어졌다. |
| 중간 | 54-RC8 | `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` | 옛 인터뷰 기록 옮기기는 본문에만 R5 몫으로 적혀 있고 미룸 표와 R5 범위 글에는 없다. 표만 훑으면 빠진다. |
| 중간 | 54-RC2 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | OQ11 의 대상 행은 받는 곳이 R5 가 아니라 E2 로 적혀 있다. 고치지 않으면 R5 리더가 자기 몫을 찾을 때 이 행이 나오지 않는다. |
| 중간 | 54-RC5 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 세 행은 이미 다른 로드맵의 범위에 있다. :530 은 artifact-dashboard E4, :532 는 skill-size-compaction E6, :533 은 같은 로드맵 E5 다. 정비 로드맵이 받으면 세 곳이 겹친다. |
| 중간 | 36-RC13 | `plugins/spec-distill/references/conducting-manual.md` | 손 절차가 걸음 지시서와 같은 규칙을 거의 같은 문장으로 두 벌 갖는다(머지 하나씩 · 머지 큐 · 쌓인 PR 등). 설계는 겹침을 17~28% 로 쟀고 줄이는 일을 R5 로 넘겼으나 R5 범위에 없다. |
| 중간 | 42-RC6 | `plugins/spec-distill/references/conducting-manual.md` | 앞 PR 의 인계 절을 찾는 이 명령만 레포를 명시하지 않는다. fork 나 원격이 여럿인 레포에서는 다른 레포를 읽어 인계 절을 놓칠 수 있다. |
| 중간 | 54-RC17 | `plugins/spec-distill/references/conducting-manual.md` | 손 절차와 걸음 5 지시서에 거의 같은 문단이 둘씩 있어 한쪽만 고치면 갈라진다. 손 절차를 남길지는 정해지지 않았다. |
| 중간 | 37-RC2 | `plugins/spec-distill/references/conducting-step-1.md` | 원천은 하니스 목록과 `hc ls` 의 내 자식 둘이다. 다른 서버 담당자가 `hc ls` 에 뜨지 않는다면 도는 담당자의 줄을 지우게 된다. 같은 불릿의 다른 서버 예외는 결과 파일을 가져오는 일만 말하고 줄 지우기는 말하지 않는다. |
| 중간 | 11-RC10 | `plugins/spec-distill/references/conducting-step-2.md` | 걸음 2 가 시키는 `conductor_status.py waiting add` 는 `## 지금 묻는 질문`(에픽 · 종류 · 건 길 · 언제부터 · 세션)에 쓴다. 글이 말하는 `## 기다리는 질문` 은 다른 절이고, 채우는 명령을 적은 글이 없다. 테스트는 그것을 「옛 절」 이라 부 |
| 중간 | 11-RC16 | `plugins/spec-distill/references/conducting-step-2.md` | 감사를 돌릴 세 때가 여기에만 적혀 있다. 그 때를 맡는 걸음 1 · 3 · 5 지시서에는 감사가 없다. 걸음마다 그 지시서만 읽는 규칙이라 질문이 없을 때는 빠지기 쉽다. |
| 중간 | 31-RC2 | `plugins/spec-distill/references/conducting-step-2.md` | #265 2 — 그대로. 질문 원문과 옮김 기록이 같은 이름 틀을 써서 대조 글롭에 섞인다(conducting-step-4.md:3 도 같다). |
| 중간 | 30-RC4 | `plugins/spec-distill/references/conducting-step-3.md` | 격리 agent 는 경로를 줘도 다른 worktree 로 못 옮긴다고 적는다(2026-10-15 · 10-18 실측). 8행과 conducting-manual.md:12 는 하니스 폴더 밖 worktree 로는 옮겨 갈 수 없는 것으로 적는다. |
| 중간 | 31-RC63 | `plugins/spec-distill/references/conducting-step-3.md` | #457 2 문서 셋 — 걸음 3 과 4 가 같은 정리를 다른 명령으로 말하고, 걸음 6 에 「지우는 worktree 안에 서 있지 않는다」 가 없다. 계획 문서 줄은 역사라 할 일이 아니다. |
| 중간 | 37-RC10 | `plugins/spec-distill/references/conducting-step-3.md` | 막힘 줄을 지우는 자리는 걸음 6 의 재평가 하나다. 거기서 빠지면 의존이 다 풀려도 줄이 남아 있는 한 그 에픽을 계속 건너뛴다. 또 「준비된 다음 에픽」 으로 비우기를 가르는 자리 둘은 막힌 에픽을 빼라고 하지 않는다. 걸음 1 의 채우기와 병렬 질문은 뺀다. |
| 중간 | 11-RC11 | `plugins/spec-distill/references/conducting-step-6.md` | 리더가 넘김 확인 줄의 키(해시 8자)를 얻을 명령이 없다. `confirm_line` 은 파이썬 함수이고 부르는 곳은 테스트뿐이며, `conductor_state.py` 의 명령은 `path` · `show` 둘이다. `control_plane.py show` 의 열린 넘김도 키를 보 |
| 중간 | 11-RC7 | `plugins/spec-distill/references/conducting-step-6.md` | 걸음 6 · 7 에 team 갈래가 없다. team 의 넘김 확인은 과제 INTENT.md 결정 기록에 사는데, 글은 옛 형식 자리만 말한다. conducting-team.md 도 걸음 2–5 만 다룬다. 온톨로지의 「넘김 확인 줄」 · 「지휘 기록」 행도 옛 형식만 적는다. |
| 중간 | 27-RC17 | `plugins/spec-distill/references/conducting-step-6.md` | 받는 에픽이 이미 머지된 넘김은 확인 줄을 PR 본문에 남기게 하는데, 상태 계산은 받는 쪽 설계문서의 확인 줄만 읽는다. 그래서 확인해도 「처리됨 — 확인 전」 에 머문다. 레포 설계문서 전체에서 넘김 확인 줄은 한 파일의 2건뿐이다. |
| 중간 | 11-RC5 | `plugins/spec-distill/references/conducting-team.md` | 스위트 대조가 29행에서는 「PR 전 확인」 걸음에, 33행에서는 「검수」 걸음의 손 일에 들어 있다. 관문을 부르는 자리가 검수 안인지 검수 뒤인지 갈린다. |
| 중간 | 31-RC88 | `plugins/spec-distill/references/conducting.md` | #492 글 넷 — 셋은 그대로(「끝났다」 :21 · 「보고」 :24 · 「받는 쪽」 :25). 낱말 맞춤은 「리더」 로 고쳐짐(#496). |
| 중간 | 41-RC1 | `plugins/spec-distill/references/conductor-dispatch.md` | 넘김 글이 `--leader` 값에 따옴표를 치라고 말하지 않는다. `Opus 5.6` 처럼 띄어 쓴 이름을 그대로 붙이면 인자 해석이 실패하고, 글의 「읽지 못하면 두 칸을 빼고」 를 따라 등급 모델과 추론 강도가 빠진 채 뜬다. 같은 뿌리: 같은 파일 181 · 207행, brief |
| 중간 | 41-RC2 | `plugins/spec-distill/references/conductor-dispatch.md` | 하위 agent 로도 보내는 계획 · 구현 · team 틀이 담당자에게 「사용자에게 묻는다」 고 시킨다. 같은 파일 26행의 규칙은 「담당자는 멈춰 돌려보낸다」 이고, 백그라운드 agent 에는 질문 도구가 없다. 같은 뿌리: 181 · 207행. |
| 중간 | 37-RC1 | `plugins/spec-distill/references/conductor-remote.md` | 다른 서버 길의 미룬 일 여섯을 설계가 R5 로 보냈다. R5 의 범위 글과 경로 예약은 이 일도 이 파일도 싣지 않는다. 남은 틈은 재 보지 않은 것, 둘째 이후 물음 파일을 찾는 명령 없음, 담당자가 쓴 파일 · 상태 루트 · 브랜치가 거둔 뒤 남음, 시작 묶음을 돌리지 않는 담당자 |
| 중간 | 37-RC3 | `plugins/spec-distill/references/conductor-remote.md` | 걸음 4 는 그 서버가 받아 온 브랜치 끝을 확인한다. 걸음 6 은 브랜치 이름으로 worktree 를 만들어, 그 서버에 같은 이름의 낡은 로컬 브랜치가 있으면 확인한 끝이 아닌 커밋에서 시작한다. |
| 중간 | 37-RC8 | `plugins/spec-distill/references/conductor-remote.md` | `hc exec … rev-parse` 가 실패하면 모두 「레포가 아니다」 로 읽고 clone 할지 묻는다. 서버 접속 실패도 같은 길로 가서 사용자에게 틀린 까닭으로 묻게 된다. |
| 중간 | 34-RC14 | `plugins/spec-distill/references/epic-handoff.md` | team 넘김 줄이 AC 보고를 git 이 추적하지 않는 파일에 적으라 한다. 이대로 하면 결과 대조가 AC 줄을 찾지 못해 거절한다. |
| 중간 | 11-RC12 | `plugins/spec-distill/references/roadmap-ontology.md` | `## 에픽 PR` 도 다시 만들 수 없다. 이 줄을 믿으면 에픽 PR 절을 비워도 된다고 읽힌다. 같은 행의 속성 목록에도 `에픽 PR` 이 빠졌다. |
| 중간 | 30-RC1 | `plugins/spec-distill/references/team-files.md` | 공식 문서(2026-11-14 확인)를 대며 로컬 `/code-review` 는 REVIEW.md 를 읽지 않는다고 단정한다. |
| 중간 | 54-RC11 | `plugins/spec-distill/scripts/conductor_branch.py` | `-` · `;` · `>` · 세로 막대 같은 글자 바로 뒤의 절대경로는 꼴로 가리지 않는다. 현황판은 원격에 올라간다. |
| 중간 | 54-RC9 | `plugins/spec-distill/scripts/conductor_branch.py` | 브랜치 목록을 읽지 못하면 빈 목록이 되어 「꼴 틀린 상태 브랜치 0」 으로 낸다. 못 읽은 것과 없는 것이 구별되지 않는다. |
| 중간 | 12-RC5 | `plugins/spec-distill/scripts/conductor_ledger.py` | 명령줄 목록에 구현 계획의 자리표가 남아 있다. 그래서 이미 있는 명령 열다섯(resources · cleanup-check · cleanup · orphans · rulings · write-sections · flush · pending · live-agent · pr-handoff |
| 중간 | 31-RC64 | `plugins/spec-distill/scripts/conductor_ledger.py` | #457 2 ledger 코드 다섯 — 그대로. 생존 확인 예외를 죽음으로 읽음(:1079-1082) · 잠금 푼 뒤 실패해도 되걸지 않음(:1109-1125) · traceback 없음(:1227) · 처분 대상에 준 --unlock 무시(:1268-1271) · finally 가 첫 |
| 중간 | 31-RC8 | `plugins/spec-distill/scripts/conductor_ledger.py` | #265 9 — 그대로. drop --where 글= 에 에픽 한정이 없어 다른 에픽의 같은 글 행까지 지운다. |
| 중간 | 34-RC11 | `plugins/spec-distill/scripts/conductor_ledger.py` | #265 에 남은 작은 동작 틈 묶음. drop --where 글= 이 다른 에픽의 같은 글 행까지 지움 · squash 머지 조상 판정(:2298) · 승인 줄 「승인됐」 미인식(roadmap_model.py#APPROVAL_YES) · 「짧게 읽음」 이 missing 도 덮음(roa |
| 중간 | 42-RC4 | `plugins/spec-distill/scripts/conductor_state.py` | `Ruling` 줄을 `splitlines()` 로 나눠, U+2028 같은 줄 나눔 글자가 든 판정 줄이 중간에서 잘린다. 뒤 조각은 `Ruling` 줄이 아니라서 알림 없이 빠진다. |
| 중간 | 54-RC12 | `plugins/spec-distill/scripts/conductor_status.py` | 로드맵 밖 과제 여럿이 같은 종류의 질문을 걸면 한 줄로 합쳐지고, 하나에 답하면 함께 내려간다. 옛 형식에서도 난다. |
| 중간 | 34-RC2 | `plugins/spec-distill/scripts/control_plane.py` | `show --tasks` 는 설정 경고(shared_files 가 깨져 기본 셋으로 셈)를 내지 않아, 작업 목록만 보는 리더는 겹침 계산이 기본값인 것을 모른다. |
| 중간 | 26-RC5 | `plugins/spec-distill/scripts/gh_repo.py` | origin 에서 gh 레포 이름을 얻는 구현이 둘이고 규칙이 다르다. gh-repo.sh 69 는 https 꼴에서도 `*.github.com` 을 `github.com` 으로 바꾸는데 gh_repo.py 는 SSH 꼴에서만 바꾼다. 호스트 글자 검사는 sh 가 모든 호스트에, py  |
| 중간 | 45-RC2 | `plugins/spec-distill/scripts/job_results.py` | 설계문서의 수용 기준 절은 있는데 AC 항목이 하나도 없으면, 계획이 있는 과제에는 원인이 계획의 task 절에 있다고 말한다. 같은 원인이 계획 없는 과제에서는 검사 불가가 아니라 거절로 갈린다. |
| 중간 | 36-RC1 | `plugins/spec-distill/scripts/merge_check.py` | 합친 사본이 실패했는데 실패 이름을 뽑지 못하면 기준 사본을 전부 돌지만 fixed_unmeasured 를 채우지 않는다. 그 길에서는 fixed 가 늘 비어 report 가 재지 않은 것을 「기본 브랜치에만 있는 실패(고쳐짐) 0개」 로 낸다. |
| 중간 | 37-RC7 | `plugins/spec-distill/scripts/merge_check.py` | `rmtree(ignore_errors=True)` 뒤 폴더가 남았는지 보지 않고 「폴더만 지웠다」 고 말하며 prune 을 안내한다. docstring 의 「rmtree 뒤 prune」 도 사실이 아니다 — 함수는 prune 을 하지 않는다. |
| 중간 | 46-RC1 | `plugins/spec-distill/scripts/merge_check.py` | 이름 규칙을 안 정한 test_command 길과 탐지 길의 unittest 러너에서, `ERROR: <진단 글>` 줄이 실패한 테스트 이름으로 세진다. 그런 줄이 합친 쪽 출력에만 있으면 없는 「새 실패」 가 나올 수 있다. |
| 중간 | 12-RC4 | `plugins/spec-distill/scripts/merge_prep.py` | docstring 의 `fill` · `check` 사용법이 `--pr N` 만 들고 team 형식의 `--job J --plan n` 을 빠뜨린다. 보내는 글 이름도 `merge-prep-pr<N>-<k>.md` 하나만 적는다. |
| 중간 | 14-RC16 | `plugins/spec-distill/scripts/merge_prep.py` | `layout: team` 이 없는 로드맵을 코드와 글이 「옛 형식」 이라 부르지만, 지금 실제로 쓰는 형식은 이것 하나다. team 형식 로드맵은 레포에 0개이고, 생성기는 `--layout` 을 주지 않으면 오늘도 이 형식을 만든다. |
| 중간 | 37-RC6 | `plugins/spec-distill/scripts/owner_record.py` | 이름을 못 잡았을 때의 경고가 「주인 기록을 지우지 못했다 — 계속한다: …경로로 짐작한다」 로 나온다. 아직 지우기를 해 보기 전이고 뒤의 짐작이 성공할 수 있어 틀린 말이 된다. git 읽기 실패와 「맨 위 아님」 은 둘 다 None 이라 갈리지 않는다. |
| 중간 | 34-RC1 | `plugins/spec-distill/scripts/review_intents.py` | 통합 리뷰 묶음 intents.md 가 MERGED 만 가려, 설계 흐름이 아닌 「끝남」 에픽을 「열림」 으로 보인다. |
| 중간 | 12-RC7 | `plugins/spec-distill/scripts/roadmap_status.py` | 모듈 docstring 의 두 문장이 team 형식이 더해지기 전 사실이다. ① 자기 `Git` 밖의 git 은 `repo_defaults` 의 resolve · default_branch 와 team 형식의 `branch_tip.tip` 도 부른다. ② 「구현 중 · 구현 끝은 계획  |
| 중간 | 26-RC7 | `plugins/spec-distill/scripts/roadmap_status.py` | 조상 판정에서 `rc == 0` 만 보아 git 오류를 「조상 아님」 으로 읽는다. `team_check.is_ancestor`(69)도 같다. |
| 중간 | 11-RC15 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | 걸음 6 지시서에는 옮김 대조가 없고 「부를 skill: 없음」 이다. 걸음표(walk-table.md 17행)는 「회고」 행에 둔다. 또 이미 머지된 설계문서 `## 지휘 기록` 에 어긋남을 적으라는데, 걸음 6 은 머지된 뒤면 쌓인 기록으로 보낸다. 질문 원문과 옮김 기록이 같은 ` |
| 중간 | 31-RC7 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | #265 7 — 그대로. SKILL 은 옮김 대조를 걸음 6 에 두는데 conducting-step-6.md · step-7.md 어디에도 그 걸음이 없다. |
| 중간 | 34-RC7 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | 옮김 대조를 「걸음 6」 에서 한다고 가리키지만 conducting-step-6 · step-7 어디에도 그 일이 없다. 지시서만 따르면 대조가 돌지 않는다. |
| 중간 | 11-RC17 | `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md` | 손 절차 8 에 있는 「모델이 읽는 파일의 문구 수정은 동작을 바꾸는 수정」 규칙이 담당자 틀에 빠졌다. 담당자가 skill · reference 문구 고침을 재리뷰 없이 넘길 수 있다. |
| 중간 | 28-RC14 | `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` | 산 지시서(conductor-dispatch.md)의 세션 꼬리가 끝난 설계(2026-11-22-session-workers §3)의 펜스와 글자까지 같아야 통과한다. 지시서를 고치려면 옛 설계를 고치거나 예외를 붙여야 하고, 실제로 열린 PR #506 이 기대값에서 낱말 하나를 떼는  |
| 중간 | 21-RC25 | `plugins/spec-distill/tests/test_qg_review_reference.sh` | 문장 전체를 무는 단언과 걷어낸 옛 문장의 부재 단언이 수십 개다. 예: :18, :43, :61, :109, :148, :228-248, :266-282, :370, :402-407, :524. README 도 문다(:546-555, :756-759). :562 는 `sed -n 7p |
| 중간 | 21-RC24 | `plugins/spec-distill/tests/test_review_handoff_order.sh` | 약 1,400자 문단 전체를 등호로 고정하면서 :243-280 이 같은 문단의 조각을 또 문다. :366-372 는 지운 옛 글자의 부재를 20여 개 잰다. 모델 등급 다섯 문장은 test_model_routing_docs.py · test_end_gates.sh 와 셋이 같은 글자를  |
| 중간 | 22-RC3 | `plugins/spec-distill/tests/test_roadmap_status.sh` | mut3 변이 사본 목록에 holder_history.py 가 없다. team_status.py 가 맨 위에서 import 하므로 사본은 import 에서 죽고, 「받는 곳 없는 미룸」 경고가 없다는 부재 단언(L1113-1120)은 변이와 무관하게 통과한다. |
| 중간 | 28-RC15 | `plugins/spec-distill/tests/test_roadmap_status.sh` | 테스트 여럿이 기록 폴더의 실제 파일을 입력이나 기대값으로 읽어, 그 기록을 옮기거나 지우면 붉어지거나 건너뛴다. 자리: test_roadmap_status.sh(1149–1260, 로드맵 · interview · spec) · test_bundle_coverage.sh:99 · tes |
| 중간 | 54-RC13 | `plugins/spec-distill/tests/test_walk_docs.py` | 옛 커밋의 글과 바이트로 견주는 테스트라, 틀을 고칠 때마다 치환 줄을 덧대야 한다. 얕은 클론에서는 건너뛴다. |
| 중간 | 31-RC67 | `shared/settings/roadmap_model.py` | #468 — 그대로이고 한 곳 늘었다. 펜스를 ``` 로 뒤집어 읽는 자리: roadmap_model.py:239,714,758 · conductor_ledger.py:328 · check_bundle_coverage.py:223 · lookout_epics.py:170(새로) · me |
| 중간 | 52-RC3 | `shared/settings/roadmap_model.py` | 넘김은 받는 에픽 설계문서의 지휘 기록에 확인 줄이 있을 때만 「확인됨」 이다. 걸음 6 이 이미 머지된 에픽의 확인을 PR 본문에 적게 해 계산이 읽지 못한다. |
| 중간 | 54-RC1 | `shared/settings/roadmap_model.py` | 미룸 표의 받는 곳은 같은 로드맵의 에픽 번호나 `#<숫자>` 만 인정된다. R5 를 이 정비 로드맵의 이름이나 에픽으로 바꿔 적으면 상태 계산이 「받는 곳 없음」 으로 낸다. |
| 낮음 | 54-RC3 | `docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md` | 상태 브랜치 행을 R5 가 받는 것은 사용자가 2026-11-21 에 받아들인 배치다. OQ10 은 이 답을 바꾸는 결정이다. |
| 낮음 | 54-RC6 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 이전 뒤에 하기로 한 일인데 이미 끝나 있다. 진입 검사는 skill 이름을 들지 않고 `superpowers:` 접두만 본다. |
| 낮음 | 08-RC16 | `plugins/spec-distill/agents/integration-reviewer.md` | 예시는 리더가 묶음을 만들어 부른다고 하지만 지금은 머지 준비 담당자가 부른다. |
| 낮음 | 26-RC31 | `plugins/spec-distill/references/conducting-manual.md` | 손으로 따르는 절차가 conducting.md 와 걸음 지시서의 규칙을 긴 문단으로 다시 적는다. 이 줄은 conducting.md 16 과 같은 문단인데 manual 에만 「없으면 superpowers 기본 폴더 … 레포 설정 파일에 올리자고 알린다」 가 더 있다. |
| 낮음 | 36-RC3 | `plugins/spec-distill/references/conducting-manual.md` | 손 절차의 스위트 대조 문장은 앞 구절이 두 사본을 다 돈다고 읽히고 뒤에서 실패가 있을 때만 기준을 돈다고 말한다. 그 절약이 테스트 명령 경로의 것이고 탐지 경로는 두 사본을 다 돈다는 구별도 없다. 옛 conducting.md 142행의 문제가 쪼갠 뒤 이 파일에 남았다. |
| 낮음 | 11-RC21 | `plugins/spec-distill/references/conducting-step-1.md` | conducting.md 54행은 손 절차를 「리더 skill 안에서는 따르지 않는다」 고 하는데, 걸음 1 과 redecompose.md 127행(§6)이 그 파일로 보낸다. 종료 코드 뜻 하나를 보려고 손 절차 전체를 읽게 된다. |
| 낮음 | 11-RC27 | `plugins/spec-distill/references/conducting-step-1.md` | 맞추기 명령이 이미 하는 일을 손으로 또 시킨다. 4행의 차례에도 「처음일 때만 주인 모를 worktree · 판 차이」 가 들어 있다. 같은 5행의 계획 agent `live-agent` 0 · 1 · 3 문장과 `ledger add` 줄은 conducting-step-3.md 13행 |
| 낮음 | 54-RC15 | `plugins/spec-distill/references/conducting-step-1.md` | 다른 서버 담당자가 `hc ls` 에 안 뜨면 이 문장대로 살아 있는 담당자의 줄을 지울 수 있다. 실제로 안 뜨는지는 재지 못했다. |
| 낮음 | 34-RC8 | `plugins/spec-distill/references/conducting-step-2.md` | 받은 질문 원문(relay-<순번>.md, step-2:3,5 · step-4:3)과 옮김 기록(relay-<번호>.md, conductor-dispatch.md:61,63)이 같은 이름 틀이라 섞이고 번호가 겹칠 수 있다. |
| 낮음 | 11-RC18 | `plugins/spec-distill/references/conducting-step-3.md` | 걸음 3(과 conductor-dispatch.md 34행)은 리더 자리를 기본 브랜치에 detached 라 하고, 손 절차 2 는 메인 체크아웃이라 한다. 두 절차가 일부러 다른지 적혀 있지 않다. |
| 낮음 | 11-RC4 | `plugins/spec-distill/references/conducting-step-4.md` | 이 명령은 team 과제에서는 아무것도 쓰지 않고 알림만 낸다. 걸음 4 는 끝에 「team 이면 conducting-team.md 를 따른다」 만 있고, 그 파일은 이 명령을 빼라고 하지 않는다. |
| 낮음 | 30-RC5 | `plugins/spec-distill/references/conducting-step-5.md` | 쌓인 PR 의 바탕 브랜치를 지우면 위 PR 이 닫힌다고 조건 없이 단정한다. conducting-manual.md:23 에도 같은 문장이 있다. |
| 낮음 | 31-RC69 | `plugins/spec-distill/references/conducting-step-5.md` | #479 — 그대로. 하나 머지할 때마다 남은 것을 다시 대조한다. 후보 4 는 #470 과 같다. |
| 낮음 | 36-RC9 | `plugins/spec-distill/references/conducting-step-5.md` | confirm 은 남의 고침도 목록도 없으면 「확인할 남의 고침이 없다」 만 내고 확인할 끝을 내지 않는다. 지시서는 그 끝이 늘 있는 것처럼 --confirmed 를 부르라고 한다. |
| 낮음 | 11-RC6 | `plugins/spec-distill/references/conducting-team.md` | 거꾸로는 참이 아니다. 설계 · 검수 걸음은 `보낼 인자:` 가 나오지만 「누가」 칸이 leader 라 담당자를 보내지 않는다. 인자가 있으면 보내도 된다고 읽힐 수 있다. |
| 낮음 | 41-RC10 | `plugins/spec-distill/references/conducting-team.md` | 막힌 에픽을 건너뛰는 규칙은 걸음 3 지시서에만 있어, 이 문장이 그 규칙까지 덮는다고 읽힐 수 있다. |
| 낮음 | 11-RC22 | `plugins/spec-distill/references/conducting.md` | 실제 지시서는 「읽을 것」 · 「남기는 것」 을 더해 일곱 칸이다. |
| 낮음 | 31-RC13 | `plugins/spec-distill/references/conducting.md` | #265 10 · 11 · 16 · 20 — 확인 못 함. 10 · 11 은 실측이 필요하고, 16 은 단언별 대조를 못 했고, 20 은 어느 호출 자리인지 특정되지 않는다. |
| 낮음 | 30-RC12 | `plugins/spec-distill/references/conductor-dispatch.md` | 하위 agent 기본 모델 설정을 빠뜨렸다. qg README:141 과 docs/plugin-authoring.md:25 는 그 설정이 세션 모델보다 앞이라고 바르게 적는다. |
| 낮음 | 31-RC11 | `plugins/spec-distill/references/conductor-dispatch.md` | #265 18 — 그대로. 병렬이 많아도 담당자마다 전체 스위트를 돌린다(:176, :205 도 같다). #405 · #479 와 같은 뿌리다. |
| 낮음 | 41-RC3 | `plugins/spec-distill/references/conductor-dispatch.md` | 보내는 글에 늘 싣는 열한 항목에 리더 모델이 없다. 26행은 「보내는 글마다 그 줄을 싣는다」 고 한다. 지금 틀에는 줄이 있으니, 틀 없이 글을 짜거나 새 틀을 만들 때만 빠진다. |
| 낮음 | 54-RC16 | `plugins/spec-distill/references/conductor-remote.md` | 빈칸 셋이 남아 있다. worktree 를 만들 때 낡은 로컬 브랜치를 보지 않고, 둘째 물음 파일을 찾는 명령이 없으며, 거둔 뒤 남는 담당자 파일 · 상태 루트 · 브랜치를 말하지 않는다. |
| 낮음 | 42-RC7 | `plugins/spec-distill/references/redecompose.md` | §2 가 먼저 로드맵 브랜치와 전용 worktree 를 만드는데, 「그만둔다」 갈래는 그것을 치우라는 말이 없다. §7 의 `check_bundle_coverage.py <묶음>` 도 어느 사본의 묶음인지 말하지 않는다. |
| 낮음 | 11-RC23 | `plugins/spec-distill/references/team-files.md` | 절 번호 11–14 가 비고 「시작 묶음」 · 「걸음표」 절에는 번호가 없어 「§N」 으로 가리킬 수 없다. 807행 「R1 의 단계 계산」 은 옛 로드맵의 에픽 번호라 읽는 쪽이 뜻을 알 수 없다. |
| 낮음 | 25-RC14 | `plugins/spec-distill/references/team-files.md` | 지난 로드맵의 에픽 번호 R1 로 지금 코드의 동작을 가리킨다. 이 문서의 절 번호는 §10 다음이 §15 로 건너뛰어 §11–§14 가 없다. |
| 낮음 | 34-RC13 | `plugins/spec-distill/references/team-files.md` | 형식 정본에 devbrew 로드맵의 에픽 번호가 남아, 다른 레포에서 읽으면 뜻이 없다. |
| 낮음 | 42-RC8 | `plugins/spec-distill/references/team-files.md` | 코드는 머리를 읽지 못한 결과 파일에 implement 자리에서도 「묶음 낡음을 재지 못했다 — 머리를 읽지 못했다」 를 낸다. 문서의 사유 목록에는 이 사유가 없고, 그런 implement 파일은 재지 않는다고 적혀 있다. |
| 낮음 | 13-RC20 | `plugins/spec-distill/scripts/check_bundle_coverage.py` | `origin_rows` 는 정의만 있고 코드와 테스트 어디에서도 부르지 않는다. `table_ids`(212)는 테스트만 부른다. docstring 6-8줄이 내세우는 `--json`(931)도 skill · reference 호출이 없고 테스트만 쓴다. |
| 낮음 | 45-RC5 | `plugins/spec-distill/scripts/check_bundle_coverage.py` | 「모르는 형식」 글이 네 곳에 따로 적혀 있다. 같은 파일의 `table_rows` 와 `_origin_lines` 도 표를 읽는 뼈대가 겹친다. 넘긴 글이 「세 벌」 이라 한 것이 지금은 넷이다. |
| 낮음 | 12-RC20 | `plugins/spec-distill/scripts/conductor_branch.py` | 기본 브랜치의 로드맵 목록 얻기(ls-tree → tree_entries → find_roadmaps)가 세 자리에 있고, `roadmaps_dir` 를 해결자에서 받아 오류를 바꾸는 코드는 아홉 자리에 있다. |
| 낮음 | 12-RC6 | `plugins/spec-distill/scripts/conductor_branch.py` | docstring 이 이미 있는 `delete` 를 앞으로 더할 것으로 적는다. 11 – 12행의 「가져오는 모듈은 … 뿐이다」 도 `delete()` 안의 `import conductor_status` 를 빠뜨린다. |
| 낮음 | 26-RC14 | `plugins/spec-distill/scripts/conductor_branch.py` | 이미 끝난 일을 앞으로 할 일로 적은 머리말이다. conductor_ledger.py 19 의 「(Task 5~7 이 자원 · 기록 절 · 감사 명령을 더한다)」 도 같다. |
| 낮음 | 11-RC24 | `plugins/spec-distill/scripts/conductor_ledger.py` | 지시서 어디에서도 부르라고 하지 않는 명령이다. 이름은 스크립트 자신 · 테스트 · README 166행 · CHANGELOG 에만 나온다. |
| 낮음 | 12-RC14 | `plugins/spec-distill/scripts/conductor_ledger.py` | 어떤 skill · reference 도 시키지 않는 하위 명령 넷이다. `ledger pr-handoffs`(README 는 gh 를 부르는 명령으로만 든다) · `conductor_state.py path\|show`(테스트만) · `conductor_toc.py files\|ste |
| 낮음 | 12-RC19 | `plugins/spec-distill/scripts/conductor_ledger.py` | `roadmap_status.py --json` 을 띄워 JSON 을 읽고 실패를 글로 바꾸는 코드가 다섯 자리에 따로 있다. 시간 한도와 오류 글도 제각각이다. |
| 낮음 | 12-RC22 | `plugins/spec-distill/scripts/conductor_ledger.py` | `pr-record` 가 레포 같음 비교를 직접 적는다. 같은 규칙의 `gh_repo.same_repo`(375행)가 있고 이 파일은 이미 gh_repo 를 가져온다. `c_flush`(1833행께)와 `c_cleanup`(1250행께)도 `need_holder`(136행)와 같은 검사 |
| 낮음 | 26-RC25 | `plugins/spec-distill/scripts/conductor_ledger.py` | 원자 쓰기가 따로 아홉 벌이고 지키는 것이 다르다. 모드 보존: conductor_ledger 441 · raw_source 396 · roadmap_write 115 · docreview_state 1365. 보존하지 않음: conductor_state `save` 420 · cont |
| 낮음 | 26-RC29 | `plugins/spec-distill/scripts/conductor_ledger.py` | 한 기계 상태 파일에 시각 꼴이 둘이다. PR 절의 「확인한 때」 는 시간대가 없고(`now()`, 2045 · 2144) 표지 이력 · 신뢰 · 질문 절은 `±HHMM` 이 있다. 읽는 쪽 꼴과는 맞아 지금 깨지는 곳은 없다. 다만 상태 브랜치로 다른 시간대의 기계와 나누면 PR 확인 |
| 낮음 | 26-RC30 | `plugins/spec-distill/scripts/conductor_ledger.py` | 작은 규칙과 상수도 따로 적혀 있다. 끝난 단계 묶음 네 벌(conductor_ledger 70 · conductor_branch 49 · roadmap_model 743 · roadmap_status 79). worktree 목록 해석 네 벌(conductor_ledger 168 ·  |
| 낮음 | 31-RC4 | `plugins/spec-distill/scripts/conductor_ledger.py` | #265 4 — 그대로. squash · rebase 로 머지한 브랜치를 조상 여부만으로 갈라 열린 에픽으로 본다. |
| 낮음 | 31-RC66 | `plugins/spec-distill/scripts/conductor_ledger.py` | #457 3 — 확인 못 함. 실제 지휘에서 cleanup 이 도는 것을 본 기록을 찾지 못했다. |
| 낮음 | 36-RC2 | `plugins/spec-distill/scripts/conductor_ledger.py` | 스위트 대조는 사본마다 임시 폴더 merge-check-<사본>-* 를 git 밖 임시 자리에 만들고 스스로 끝날 때만 지운다. 강제로 죽은 대조가 남긴 폴더를 찾거나 치우는 코드는 plugins/spec-distill/scripts 에 없다. orphans 는 git worktree  |
| 낮음 | 46-RC18 | `plugins/spec-distill/scripts/conductor_ledger.py` | 관문이 켜진 채 꼴을 못 읽은 계획 검토 줄이 있을 때의 갈래를 재는 테스트를 찾지 못했다. |
| 낮음 | 14-RC13 | `plugins/spec-distill/scripts/conductor_state.py` | 8.7.0(2026-10-22) 앞 판이 쓴 4칸 PR 캐시 줄을 만나면 멈추고 다시 채우기 절차로 보낸다. 지휘 skill 이 이 드문 경우에 절차 한 절을 쓴다. |
| 낮음 | 14-RC14 | `plugins/spec-distill/scripts/conductor_state.py` | 기계 상태의 옛 두 절(시작 승인은 8.10.0 2026-10-24, 레포 설정은 8.12.0 2026-10-26 에 은퇴)을 읽고 버리며 알림을 낸다. 그 알림 갈래가 다섯 스크립트에 되풀이된다. |
| 낮음 | 14-RC3 | `plugins/spec-distill/scripts/conductor_state.py` | roadmap_model 로 옮긴 이름을 옛 자리에서 다시 내보낸다. 이 파일이 스스로 쓰는 것은 EPIC_RE(:186)와 handoff_key(:453)뿐이고, 나머지는 배포 스크립트가 여기서 가져가지 않는다. |
| 낮음 | 26-RC28 | `plugins/spec-distill/scripts/conductor_state.py` | 세션 표지의 잡기 · 놓기 · 넘겨받기를 ledger_marker.py 의 `cmd_*`(47–97)와 거의 같은 논리로 다시 짰다. `_read_line` · `_atomic_write` 만 같은 것을 쓴다. |
| 낮음 | 12-RC27 | `plugins/spec-distill/scripts/conductor_status.py` | 옛 판이 남긴 꼴을 받는 갈래가 아직 여럿이다. 현황판의 「편지」 절 · conductor_state 의 OldPrRows 와 RETIRED_SECTIONS · ledger_sweep 의 옛 세션 폴더 · legacy_names 가 그렇다. 언제 걷을지 적은 곳은 읽은 범위에서 찾지 못 |
| 낮음 | 14-RC15 | `plugins/spec-distill/scripts/conductor_status.py` | 11.0.0(2026-12-01)이 편지를 걷으면서 옛 STATUS.md 의 「편지」 절을 읽고 버리게 뒀다(:93 · :123-124). 만드는 쪽은 없고, 현황판을 한 번 새로 쓰면 사라진다. |
| 낮음 | 54-RC10 | `plugins/spec-distill/scripts/conductor_status.py` | 하위 폴더에서 부르면 그 폴더의 판 파일만 보게 된다. 미룸 행이 든 세 스크립트 가운데 지금 문제로 남은 것은 이것 하나다. |
| 낮음 | 12-RC17 | `plugins/spec-distill/scripts/control_plane.py` | 컨텍스트 쌓기 상태를 지원하는지를 같은 플러그인의 state_path.py 에 글자 `context-state` 가 있는지로 정한다. 두 파일은 늘 함께 실리므로 언제나 참이고, 「이 플러그인 버전은 … 아직 남기지 않는다」 갈래(210행)는 state_path.py 를 읽지 못할 때만 |
| 낮음 | 20-RC8 | `plugins/spec-distill/scripts/control_plane.py` | 같은 플러그인 안 state_path.py 의 글에 \"context-state\" 가 있는지로 지원 여부를 가른다. 함께 배포되므로 늘 참이고, supported 가 거짓인 갈래(196 · 209 · 826-827 · 1274-1307행)는 테스트가 만든 가짜 설치에서만 돈다. |
| 낮음 | 26-RC26 | `plugins/spec-distill/scripts/control_plane.py` | git 실행 감싸개가 15벌 이상이고 시간 상한과 환경이 제각각이다. 상한: merge_prep 419 는 120초, roadmap_draft_entry 40 은 30초, branch_tip 38 · merged_pr_range 31 · team_check 32 · roadmap_sta |
| 낮음 | 43-RC4 | `plugins/spec-distill/scripts/control_plane.py` | 새 · 옛 의도 폴더의 겹침을 글자로만 견줘, 대소문자만 다른 설정 값이면 macOS 에서 같은 상태 파일을 두 번 센다. |
| 낮음 | 46-RC5 | `plugins/spec-distill/scripts/control_plane.py` | 자식을 띄운 뒤 목록에 올리기 전(563–571행)에 SIGTERM · SIGHUP 이 오면 _cancel 이 그 자식을 모른 채 끝난다. 새 세션으로 띄운 자식이라 혼자 남을 수 있다. |
| 낮음 | 12-RC13 | `plugins/spec-distill/scripts/job_results.py` | 테스트에서만 불리는 함수 · 상수 아홉이다. job_results.failed_streak(운영은 failed_attempts 를 쓴다) · conductor_ledger.version_gap(552행) · gh_repo.slug_from_url(170행) · control_plane. |
| 낮음 | 12-RC18 | `plugins/spec-distill/scripts/job_results.py` | 레포 · 설정 · 기본 브랜치 · 로드맵 · layout 을 여는 절차가 `team_rules.open_team`(267행)과 `job_results._check`(456 – 480행)에 거의 같은 글자로 두 벌이고, `Usage` · `Unchecked` 예외도 두 벌이다. 로드맵이  |
| 낮음 | 45-RC3 | `plugins/spec-distill/scripts/job_results.py` | 경로가 폴더나 서브모듈인 경우를 git 실패 목록에 넣어, 상태 계산이 「git 읽기 실패 — 파일이 아닌 경로다(블롭이 아니다): …」 로 보인다. git 은 실패하지 않았다. |
| 낮음 | 36-RC8 | `plugins/spec-distill/scripts/leader_seat.py` | 남의 고침을 재지 못하면 「이 기계가 쓴 것으로 적힌 고침」 목록이 빈 채로 나간다. 그 보고대로 confirm --confirmed 를 부르면 그 고침이 보이지 않은 채 접힌다. 설계가 후속 PR 로 넘겼으나 그런 PR 을 찾지 못했다. |
| 낮음 | 54-RC4 | `plugins/spec-distill/scripts/leader_seat.py` | 작은 수리 가운데 아홉(설계 :439 · :440 · :441 · :442 · :445 · :446 · :449 · :450 과 remote-spawn 설계 :334)은 새 형식에서만 난다. 새 형식 로드맵이 0개라 지금은 아무도 겪지 않는다. |
| 낮음 | 12-RC16 | `plugins/spec-distill/scripts/lookout_collect.py` | Lookout 수집기 다섯 파일(lookout_collect · doc · epics · github · sessions)은 지금 main 에서 부르는 skill · 명령 · 스크립트가 없다. 다섯끼리와 테스트만 부른다. 버려진 것이 아니라 화면이 아직 머지되지 않은 것이다. |
| 낮음 | 12-RC23 | `plugins/spec-distill/scripts/lookout_doc.py` | `git worktree list --porcelain` 을 부르고 읽는 코드가 이 구역에만 다섯 자리다. 줄바꿈으로 나누는 셋과 `-z` 를 쓰는 둘로 갈려 경로에 특수 글자가 있을 때 결과가 다를 수 있다. |
| 낮음 | 12-RC21 | `plugins/spec-distill/scripts/lookout_epics.py` | 백틱 세 개를 만날 때마다 안팎을 뒤집는 펜스 판별이 이슈 #468 의 목록(7개 파일 13곳) 밖에도 하나 더 있다. 그 뒤에 생긴 Lookout 수집기의 `interface_items` 이고, 중첩 펜스에서 받는 것 · 넘기는 것을 잘못 읽을 수 있다. |
| 낮음 | 12-RC12 | `plugins/spec-distill/scripts/merge_check.py` | 부르는 곳이 테스트에도 없는 이름 둘과 닿지 않는 갈래 하나다. `merge_check.stamp`, `qg_review_file.HANDLINGS`(57행), 그리고 명령 일곱이 모두 HANDLERS 에 있어 기본값으로 뽑힐 수 없는 `qg_review_state.c_unbuilt`( |
| 낮음 | 11-RC26 | `plugins/spec-distill/scripts/merged_pr_range.py` | 글이 부르는 꼴은 `--roadmap --pr` 하나(qg-review.md 69행)이고 `--merge` · `--head` 갈래는 테스트만 쓴다. 비슷한 것으로 `conductor_state.py path/show` · `conductor_toc.py files/step` 명령줄도  |
| 낮음 | 14-RC20 | `plugins/spec-distill/scripts/qg_review_state.py` | 리뷰 상태 파일이 생기기 전에 연 에픽 PR 을 위한 길이다. 옛 PR 본문이나 기록 줄의 흔적이 있으면 PR 전체를 처음부터 리뷰한다고 알린다. 상태 스크립트가 생긴 2026-11-30 무렵 들어온 것으로 보이나 정확한 판은 확인하지 못했다. |
| 낮음 | 34-RC3 | `plugins/spec-distill/scripts/review_intents.py` | 기준 커밋 찾기가 --diff-filter=A 만 써서 설계문서 이름 바꿈을 따라가지 않는다. 첫 줄 경고는 낸다. |
| 낮음 | 12-RC24 | `plugins/spec-distill/scripts/roadmap_status.py` | 끝난 단계 낱말 쌍이 여섯 파일에 따로 적혀 있다. 시각 꼴 `%Y-%m-%d %H:%M %z` 도 conductor_branch · conductor_ledger · conductor_note · conductor_state · holder_history 가 각자 둔다. |
| 낮음 | 12-RC8 | `plugins/spec-distill/scripts/roadmap_status.py` | `compute` docstring 은 PR 판정을 `merged_by_pr` 가 한다고 적지만 운영 코드는 `_judge_pr` 를 직접 부른다. `merged_by_pr`(614행)은 테스트만 부르는 껍데기다. |
| 낮음 | 34-RC4 | `plugins/spec-distill/scripts/roadmap_status.py` | 같은 부류의 드문 틈 둘. (가) origin 소유자를 못 읽고 PR 캐시가 없으면 브랜치를 지운 머지 에픽이 「준비」 가 된다. (나) 설계를 기본 브랜치에 먼저 커밋하고 squash 하면 intents.md 에서 빠진다(review_intents.py#_by_docs). |
| 낮음 | 45-RC4 | `plugins/spec-distill/scripts/roadmap_status.py` | docstring 은 「없다고 확인됐는가」 라고 하는데 작업 트리를 읽을 때는 `exists()` 의 반대일 뿐이다. 매달린 심볼릭 링크처럼 자리는 있는데 읽지 못하는 것도 「확인된 없음」 이 된다. |
| 낮음 | 36-RC10 | `plugins/spec-distill/scripts/team_check.py` | 출처 커밋이 기준 · HEAD 밖이고 기준도 모를 때의 문장(_SRC_FOREIGN[2])이 실제로 나오는지 재는 테스트가 없다. 문서와 글자가 같은지만 본다. |
| 낮음 | 44-RC1 | `plugins/spec-distill/scripts/team_rules.py` | 같은 규칙 파일을 작업 폴더에서 읽을 때와 커밋(`--ref` · 기본 브랜치)에서 읽을 때 판정이 다르다. 커밋 길은 U+FFFD 글자가 있기만 하면 깨진 글자로 치므로, 그 글자를 정당하게 담은 올바른 UTF-8 파일도 「UTF-8 아님」 어긋남이 된다. |
| 낮음 | 46-RC3 | `plugins/spec-distill/scripts/team_rules.py` | 커밋에서 읽는 길(`--ref` · 기본 브랜치)은 글에 U+FFFD 가 있기만 하면 UTF-8 이 아니라고 알린다. 그 글자가 정당하게 든 올바른 파일도 어긋남이 되고, 작업 폴더에서 읽을 때와 판정이 다르다. |
| 낮음 | 12-RC25 | `plugins/spec-distill/scripts/team_status.py` | 커밋 번호 꼴이 갈라져 있다. 어떤 파일은 40자만 받고 어떤 파일은 sha256 의 64자도 받는다. 같은 커밋이 team_check · gh_repo 는 지나고 기계 상태 · 확인한 끝 읽기에서는 걸릴 수 있다. |
| 낮음 | 36-RC11 | `plugins/spec-distill/scripts/team_status.py` | own_commits 는 테스트만 부른다. plugins · shared · tools 를 이름으로 찾아 부르는 곳이 test_leader_seat.py 두 줄뿐이다. 제품 코드는 split_edits 를 바로 쓴다. |
| 낮음 | 12-RC11 | `plugins/spec-distill/scripts/team_write.py` | 모듈 설명의 작은 어긋남 둘. team_write 는 `W.roadmap_layout` 도 쓴다(629 · 791행). job_results.py 6 – 7행은 순환을 피하는 import 가 `main()` 안에 있다고 하는데 실제는 `_check()` 안이다(449 – 451 · 48 |
| 낮음 | 12-RC26 | `plugins/spec-distill/scripts/walk_table.py` | 로드맵 밖 과제를 찾고 같은 이름이 둘이면 멈추는 코드와 글이 `start_bundle._task`(192행)와 따로 있다. git 을 부르는 작은 감싸개도 merge_check.git · team_check.git_bytes · roadmap_status.Git · roadmap_dr |
| 낮음 | 11-RC13 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | 셈에 머지 준비 담당자(에픽 PR 마다 하나, 다시 대조면 더)와 옮김 대조 agent 가 빠졌다. 사용자에게 보이는 규모가 실제보다 작다. 스크립트 상수와 주석도 같은 셈이다. |
| 낮음 | 11-RC14 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | description 이 옛 구조를 말한다. 지금 에픽 PR 의 머지 전 확인은 머지 준비 담당자(herdr-core 가 있으면 세션)가 맡는다. conductor-dispatch.md 의 머리말(3행)과 「무엇으로 돌리나」 표에도 머지 준비 담당자가 없다. |
| 낮음 | 31-RC12 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | #265 8 · 12 · 13 · 17 · 19 · 21 — 고쳐짐. 8 · 17 은 PR #448, 13 은 PR #395/#433, 12 는 커밋 4ff932bc, 19 는 e9bc4060, 21 은 PR #367(conducting-resume.md). |
| 낮음 | 31-RC19 | `plugins/spec-distill/skills/epic-conductor/SKILL.md` | #266 12 — 그대로. 남은 하나가 「검사 불가」 로드맵일 때 고를지 말하지 않는다. |
| 낮음 | 11-RC19 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | 본문이 conducting-step-N.md 로 쪼개진 뒤에도 `conducting.md 걸음 N` 을 가리킨다(95행 「걸음 1 의 원천 규칙」 · 311행 · conductor-dispatch.md 143행). 311행은 뜻도 낡았다. 에픽 PR 의 리뷰 뒤 반영은 이제 머지 준비  |
| 낮음 | 11-RC20 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | 손 절차 2 는 「에픽과 브랜치」, 걸음 2 는 「사람 몫 모으기」 라 번호는 같아도 내용이 다르다. |
| 낮음 | 31-RC33 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | #267 14 · 16 — 전제가 거의 사라졌다. 로드맵 전체 qg 가 없어졌고 고침 길은 「되돌리기」 절에 있다. 크기 라우팅 문장은 어디에도 없다. |
| 낮음 | 31-RC44 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | #377 호출 줄 인용 — 그대로. 경로에 작은따옴표가 든 경우를 말하지 않는다(:17 도 같다). |
| 낮음 | 31-RC45 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | #377 R9 미룸 다섯 — asked 자리 칸은 그대로(같은 이름이면 -2 를 붙인다). 나머지 넷은 개별 확인 못 함. |
| 낮음 | 31-RC46 | `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` | #377 통합 리뷰 인계 둘 — 잠금 주인이 quality-gates 인 경우를 가르지 않는 것은 그대로. scope-empty 이름이 실제와 다른지는 확인 못 함. |
| 낮음 | 46-RC13 | `plugins/spec-distill/tests/evals/roadmap-status-arg-reject/prompt.md` | 로드맵 인자 거절 평가가 토큰이 셋인 경우만 잰다. 셸 글자가 든 인자와 `-` 로 시작하는 인자의 케이스가 없다. |
| 낮음 | 19-RC6 | `plugins/spec-distill/tests/fixtures/sweep_anchor_fixtures.py` | 스스로 1회용이라 적은 스크립트가 fixture 폴더에 남아 있고 부르는 곳이 없다. |
| 낮음 | 20-RC2 | `plugins/spec-distill/tests/test_conducting_loop.sh` | 머리 주석이 파일을 쪼개기 전의 자리를 적는다. 같은 뿌리: test_conducting_reference.sh:2 · :28 과 「conducting.md: …」 단언 라벨. |
| 낮음 | 31-RC1 | `plugins/spec-distill/tests/test_conducting_loop.sh` | #265 1 — 그대로. 계획 agent 중복 방지 락이 문구만 보고, 살아 있는 agent 행의 칸 순서와 relay 거르기는 잠그지 않는다. |
| 낮음 | 46-RC14 | `plugins/spec-distill/tests/test_conducting_loop.sh` | 관문 문장을 부분 글자로만 확인한다. 그 앞뒤에 「급하면 그냥 간다」 같은 조건을 푸는 문장을 덧붙여도 통과한다. |
| 낮음 | 20-RC19 | `plugins/spec-distill/tests/test_conducting_reference.sh` | 걸음 5 의 차례(PR 새로 읽기 → qg → 관문 → 스위트 대조)를 두 파일이 같은 함수와 같은 목록으로 잰다. `/compact` 부재(124행)와 「압축을 권」(125행)도 test_conducting_loop.sh:169-170 · 173 · 175 · 249 · 256 을 품 |
| 낮음 | 20-RC21 | `plugins/spec-distill/tests/test_conductor_branch.py` | 한 파일 안이나 두 파일 사이에 같은 준비 · 단언 · 정의가 겹쳐 있다: 이 파일 272-273 ↔ 621-622, test_conductor_dispatch_reference.sh 13-15 ↔ 106-108 과 IMPL0(83)/IMPL(93) · SES(123 · 208), te |
| 낮음 | 20-RC23 | `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` | 모델이 쓰는 conductor-dispatch.md 의 세션 꼬리 펜스를 끝난 설계문서와 글자 그대로 대조한다. 살아 있는 글을 고칠 때마다 옛 기록이 기대값이 된다. |
| 낮음 | 20-RC12 | `plugins/spec-distill/tests/test_conductor_ledger.py` | 없앤 하위 명령이 argparse 의 invalid choice 로 거절되는 것만 잰다. 없는 이름이면 무엇이든 통과한다. |
| 낮음 | 31-RC20 | `plugins/spec-distill/tests/test_conductor_ledger.py` | #266 19 — 일부만. release 의 rc 와 출력 글만 보고 푼 뒤의 상태는 보지 않는다. |
| 낮음 | 31-RC65 | `plugins/spec-distill/tests/test_conductor_ledger.py` | #457 2 테스트 다섯 — 그대로. _listed 가 두 번 정의됨(:634, :805) · 경로 횟수를 셈(:675) · 태그와 원격 브랜치 시험 없음 · merge_check 의 free_bytes 시험 없음 · 에픽 정리가 작업 worktree 를 두는지 보는 시험 없음(Epic |
| 낮음 | 20-RC10 | `plugins/spec-distill/tests/test_conductor_state_branch_docs.py` | 걷힌 편지 기능의 화면 낱말과 파일이 없음만 재는 단언이 여러 파일에 남았다. 그 글을 낼 코드가 없어 늘 통과한다. 자리: 이 파일 86 · 100-109 · 180-181 · 185-186행, test_conductor_cross.py:252 · 307, test_conductor_ |
| 낮음 | 46-RC8 | `plugins/spec-distill/tests/test_conductor_sync.py` | 하위 클래스 약 15개가 저마다 원격 · 클론 · 커밋 · 머지를 새로 만든다. PR #367 은 이 파일이 약 200초, 부하 때 557초라고 적었다. |
| 낮음 | 20-RC15 | `plugins/spec-distill/tests/test_control_plane.sh` | 원래 「끄는 법」 안내를 재던 단언인데, 그 스위치는 은퇴했고 지금은 README 의 은퇴 표 행이 만족시킨다. |
| 낮음 | 36-RC16 | `plugins/spec-distill/tests/test_control_plane.sh` | 테스트의 약한 자리 넷이다. ① 파이프 상태 파일을 두고 show 를 시간 상한 없이 불러, 회귀가 나면 실패 대신 멈춘다. ② test_roadmap_status.sh 의 읽기 전용 행동 검사는 실패를 삼키는 쓰기를 못 잡는다. ③ test_team_status.sh:888 이 중간에 |
| 낮음 | 20-RC13 | `plugins/spec-distill/tests/test_end_gates.sh` | 「멈춘다」 0회 단언의 원래 이유(미커밋이어도 멈추지 않는다)가 바뀌어 지금은 낱말만 잰다. |
| 낮음 | 20-RC14 | `plugins/spec-distill/tests/test_end_gates.sh` | 옛 문장이 없음을 재는 단언이 쌓여 있다. 대부분 양성 짝이 있어 공허하지는 않지만, 걷은 문장마다 한 줄씩 는다. 자리: 이 파일 39-40 · 45-54 · 83-92 · 146-148 · 187 · 202 · 206 · 216 · 221 · 233 · 266 · 287-288 ·  |
| 낮음 | 35-RC10 | `plugins/spec-distill/tests/test_end_gates.sh` | 같은 구절의 사본이 테스트 셋에 따로 있어 한 글과 그 테스트만 함께 바꾸면 어긋남이 지나간다. 문단 · 항목 창을 뜨는 awk 둘은 끝 표지가 사라지면 창이 파일 끝까지 넓어지는데 그것을 무는 단언을 못 봤다. |
| 낮음 | 20-RC11 | `plugins/spec-distill/tests/test_epic_conductor_skill.sh` | 걷힌 개념 「이름 붙인 예외」 가 CLAUDE.md 와 모든 SKILL.md 에 없음을 잰다(269-279행, 55-58행에서 한 번 더). 257 · 266행 「옛 시작 승인」 과 122-127행의 옛 문장 십여 개도 같은 꼴이다. 289행 SKILL 은 7행 SK 와 같은 값이다. |
| 낮음 | 36-RC18 | `plugins/spec-distill/tests/test_handover_repairs.sh` | guards 선언(2행)과 FILES 가 build_brief_bundle.py 를 지킨다고 하나 본문은 그 파일을 읽지 않는다. 그 파일을 고친 사람이 이 테스트가 지킨다고 잘못 안다. |
| 낮음 | 20-RC17 | `plugins/spec-distill/tests/test_human_gate_e2e.sh` | 끝에서 끝 테스트의 13-16 칸이 test_human_gate.sh 의 칸을 다시 돈다: 설계 본문 고침 → 낡음 → 되돌림(13 ↔ 9 · 10), 미룸 절만 고침(14 ↔ 11), 흐름 승인 없음 · 있음(15 · 16 ↔ 48 · 49), 승인 줄 없음(3 · 6 ↔ 2 · 6) |
| 낮음 | 20-RC18 | `plugins/spec-distill/tests/test_human_judge.py` | human_lines.py 가 설정 · 걸음표 · 환경을 읽지 않는다는 것을 글자 부재로 재는데, 바로 아래 779행 테스트가 구문 나무로 같은 것을 더 넓게(양성 대조 포함) 잰다. |
| 낮음 | 31-RC47 | `plugins/spec-distill/tests/test_leader_seat.py` | #377 흔들린 테스트 둘 — plugin-audit 것은 소멸(#403). 이 테스트는 남아 있으나 흔들린 원인이 풀렸는지 확인 못 함. |
| 낮음 | 46-RC21 | `plugins/spec-distill/tests/test_leader_seat.py` | D5-3 의 단언 셋이 아직 없다. 낡은 끝을 명령줄로 불러 1 이 나는 것, 보고와 --confirmed 사이에 든 새 `씀`, 대기 줄에 남의 고침과 내 고침이 함께 있을 때의 rules-reset 이다. |
| 낮음 | 46-RC12 | `plugins/spec-distill/tests/test_merge_check.sh` | #260 의 테스트 빈틈 둘이다. (가) 실패 이름 속 사본 경로를 지우는 처리를 --test-command 길로만 재고 탐지 길은 재지 않는다. (나) 권한을 막아 실패를 만드는 테스트들은 root 로 돌면 막히지 않는데 가드가 없다. |
| 낮음 | 21-RC20 | `plugins/spec-distill/tests/test_model_routing_docs.py` | 걷어낸 키 `review_model` 의 부재를 레포 전체에서 재고(:113-183), 옛 로드맵 하나의 머리말과 `test_command` 값까지 문다(:28, :145-176). 그 로드맵을 옮기거나 지우면 깨진다. :204-208 의 양성 대조는 자기가 넣은 글이 들어 있는지만 봐 |
| 낮음 | 37-RC14 | `plugins/spec-distill/tests/test_model_routing_docs.py` | 글을 끼워 넣은 뒤 그 글이 있는지 보는 양성 대조라 구성상 늘 참이고, 판정기의 이빨을 재지 않는다. 설계가 「후속 테스트 정리」 로 보낸 락의 틈 여럿 가운데 하나이고, 받는 이슈나 에픽을 찾지 못했다. 나머지 틈(줄 중간 `model:` 키 등)은 이번에 하나씩 확인하지 않았다. |
| 낮음 | 21-RC6 | `plugins/spec-distill/tests/test_no_wall_clock.sh` | 부재만 재고 토큰의 양의 짝이 없다. 훑는 파일이 있다는 짝은 있지만, 토큰 식이 깨져 아무것도 못 찾게 돼도 통과한다. |
| 낮음 | 21-RC14 | `plugins/spec-distill/tests/test_parallel_recommend_docs.sh` | 실패 라벨이 proceed-gate.md 56행이라 하지만 그 문장은 지금 62행이다. :38 · :51 · :138-139 는 옮기는 일을 확인하던 일회성 부재 단언이다. |
| 낮음 | 21-RC17 | `plugins/spec-distill/tests/test_probe_sweep_residue.sh` | v0.38.0 에서 끝난 스윕이 빠짐없었는지 재던 테스트다. 머리의 「픽스처 61건」 은 지금 79건이고 「삭제 대상」 이라 적은 test_probe_budget.sh 는 이미 없다. 양성 대조는 픽스처와 CHANGELOG 에 죽은 `probe_count` 류가 남아 있어야 통과하므로, |
| 낮음 | 41-RC13 | `plugins/spec-distill/tests/test_qg_review_state.py` | 두 테스트의 작은 흠이다. 이 테스트의 종류 이름 단언은 거절 사유가 아니라 사용법 줄로도 통과한다. `test_walk_table.py:271` 의 `PrCacheReason.setUpClass` 는 준비 중 실패하면 임시 폴더를 남긴다. |
| 낮음 | 37-RC15 | `plugins/spec-distill/tests/test_repo_defaults.py` | 사용자 설정 자리에 폴더가 있거나 권한이 없을 때의 갈래(`read_user_file` 의 `except OSError`)를 도는 시험을 이 파일과 test_model_tier.py 에서 찾지 못했다. |
| 낮음 | 21-RC26 | `plugins/spec-distill/tests/test_repo_literals.sh` | 대상이 손으로 적은 목록이라 뒤에 생긴 리더 쪽 스크립트가 빠져 있다: qg_review_state/file/archive, lookout_*, conductor_state, job_guard, job_results, owner_record 등. 일부러 뺀 것인지는 파일에 적혀 있지 않 |
| 낮음 | 46-RC16 | `plugins/spec-distill/tests/test_review_handoff_order.sh` | #291 의 남은 둘이다. (가) 지시 파일 테스트가 `- ` 줄만 읽어, 불릿이 아닌 줄로 더해진 지시를 세지 못한다. (나) check_brief.py 의 coverage 하위 명령은 gate 가 하는 검사 일부를 내지 않는다. 배포 글은 이 명령을 부르지 않는다. |
| 낮음 | 22-RC15 | `plugins/spec-distill/tests/test_roadmap_status.sh` | 라벨은 「묶음 10개」 라 하지만 재는 로드맵 폴더의 R*.md 는 15개다. |
| 낮음 | 22-RC20 | `plugins/spec-distill/tests/test_roadmap_status.sh` | 끝난 것으로 보이는 로드맵 2026-10-11-persistent-explore-pm-decompose 를 산 문서로 잰다(L1146-1260). L1240 은 겹침 결과 전체를 글자로 박았고, 옛 skill 이름이 stale-terms 락에 걸리지 않게 문자열을 쪼개 적었다(pm-\" |
| 낮음 | 22-RC31 | `plugins/spec-distill/tests/test_roadmap_status.sh` | 사람만 읽는 README 문장을 글자로 문다(L358-360 · L2138-2152). 같은 꼴: T/test_stage_prose_trim.sh L164-165 · T/test_seed_at_path_handoff.sh L265-266 · 278 · T/test_superpowers_ |
| 낮음 | 31-RC9 | `plugins/spec-distill/tests/test_roadmap_status.sh` | #265 14 — 그대로. 읽기 전용 락에 __dict__ 우회 갈래가 없다. |
| 낮음 | 22-RC26 | `plugins/spec-distill/tests/test_session_fixture.py` | 픽스처가 깨끗하다는 같은 확인을 두 번 한다(L68-71 · L85-87). T/test_session_record.py 의 test_unlistable_projects_dir_is_not_missing(L62)과 test_unlistable_projects_dir(L68)도 겹친다. |
| 낮음 | 22-RC29 | `plugins/spec-distill/tests/test_start_bundle.sh` | 걷은 역할 이름의 거절을 여러 테스트가 되풀이 잰다: T/test_team_sync.sh L271-275 · T/test_team_layout.py L60-62 · T/test_team_rules.py L68 · T/test_team_docs.py L390. 비슷한 지운 이름의 부재:  |
| 낮음 | 43-RC15 | `plugins/spec-distill/tests/test_team_coverage.sh` | 268-10 이 고친 것과 같은 결함이 다른 시험에 있다. root 로 돌면 chmod 000 이 읽기를 막지 못해 실패한다. 둘째 자리: plugins/quality-gates/tests/test_detector_failure_e2e.sh:190. |
| 낮음 | 22-RC32 | `plugins/spec-distill/tests/test_team_docs.py` | references/team-files.md 의 긴 문장 여럿을 글자 그대로 물고(L237-274 등), 지운 문장의 부재도 많이 잰다(L98-100 · 174 · 178 · 185 · 191 · 233 · 241-244 · 390-392 · 406-407). 모델이 읽는 형식 정본이라 |
| 낮음 | 22-RC5 | `plugins/spec-distill/tests/test_team_docs.py` | 플러그인 판의 바닥을 재는데 지금 판이 13.5.1 이라 늘 통과하고, 고정된 옛 CHANGELOG 절의 글자도 함께 문다(L416-480). T/test_roadmap_draft_skill.sh L284-293(「판이 9.0.0 이상」 · CHANGELOG 9.0.0 절)도 같은 꼴이 |
| 낮음 | 44-RC2 | `plugins/spec-distill/tests/test_team_rules.py` | 두 스크립트가 파일을 쓰지 않는다고 지키는 검출기가 네 꼴을 놓친다. `from os import replace` 뒤 맨 이름 호출, `import os as o` 뒤 `o.replace`, `os.open`, 모드를 변수로 넘긴 `open` 이다. 이 꼴로 쓰기가 들어와도 테스트는 통 |
| 낮음 | 22-RC8 | `plugins/spec-distill/tests/test_team_status_stub.sh` | 단계를 세지 않던 임시 판의 멈춤 글이 없는지를 잰다(L115 · L164). 그 임시 판은 끝났고 파일 이름의 _stub 도 옛 뜻이다. |
| 낮음 | 22-RC19 | `plugins/spec-distill/tests/test_walk_docs.py` | 옛 커밋 3b4e582a 의 틀과 바이트로 견주지만, 틀을 고칠 때마다 replace 를 하나씩 얹어 맞춰 왔다. 이름과 달리 옛 틀은 바뀌어 왔고, 기준 커밋을 못 읽으면 건너뛴다. |
| 낮음 | 14-RC9 | `shared/settings/repo_defaults.py` | 레포 설정 `.devbrew.md` 의 옛 키 `interview_dir` 를 읽고 알림을 낸다(9.3.0). 옛 키가 없어도 옛 기본 폴더를 「옛 의도 폴더」 로 늘 돌려주고, check-path 가 거기의 옛 꼴 이름을 받는다(:696-702). |
| 낮음 | 15-RC14 | `shared/settings/repo_defaults.py` | read_repo_file(546행)은 부르는 곳이 없다. DIR_KEYS · TEXT_KEYS · COUNT_KEYS(32–34행)는 테스트만 읽고 모듈 안에서도 안 쓴다. 실제 폴더 키 목록은 _FOLDER_KEYS(넷)인데 DIR_KEYS 는 둘이라 뜻도 갈라졌다. shared/s |
| 낮음 | 15-RC15 | `shared/settings/repo_defaults.py` | 실행 비트가 붙은 .devbrew.md(100755)를 「일반 파일이 아니다 … 링크가 아닌 일반 파일로 커밋한다」 로 거절한다. 원인이 실행 비트라는 말이 없다. 같은 묶음의 로드맵 읽기는 100755 를 일반 파일로 받는다. |
| 낮음 | 26-RC8 | `shared/settings/repo_defaults.py` | 같은 로드맵 파일을 두 읽기가 다르게 받는다. `_read_blob` 은 모드 100644 만 받고 `roadmap_model.blob_reader`(197)는 100755 도 받는다. 실행 비트가 붙은 로드맵은 목록에는 뜨고 설정 해결에서 멈춘다. |
| 낮음 | 14-RC24 | `shared/settings/roadmap_model.py` | 옛 재분해 이력 한 줄(`- <날짜> · …`, 7.1.0 2026-10-17 앞)과 번호 없는 위험 줄(7.8.0 2026-10-20 앞)을 읽는다. 옛 결과물을 위한 비슷한 갈래가 check_brief.py:1187 · :1356 과 check_verbatim_coverage.py: |
| 낮음 | 26-RC20 | `shared/settings/roadmap_model.py` | 머리말 읽기가 여러 벌이고 규칙이 다르다. 본문을 본 것: roadmap_model `frontmatter`(같은 키는 첫 값, 안 닫히면 빈 값), repo_defaults `strict_frontmatter`(169, 중복 키 오류), check_brief `frontmatter_v |
| 낮음 | 31-RC10 | `shared/settings/roadmap_model.py` | #265 15 — 그대로. 「짧게 읽음」 이 개체 없음(<blob> missing)까지 덮어 원인이 틀리게 나온다. |
| 낮음 | 31-RC5 | `shared/settings/roadmap_model.py` | #265 5 — 그대로. 승인 줄 판독에 「승인됐」 축약이 없고 날짜 정규식(:298)의 \\d 는 전각 숫자도 받는다. |
| 낮음 | 20-RC9 | `shared/settings/team_layout.py` | 편지 기능이 걷힌 뒤 운영 코드에서 부르는 곳이 없고 테스트만 부른다. |
| 못 읽음 | 01-RC7 | `plugins/spec-distill/references/conductor-state-branch.md` | `conductor/…` 브랜치는 PR 로 머지하지 않는 리더 상태 브랜치다. 지울 때는 `conductor_branch.py delete` 가 센 수를 사용자에게 보이고 확인받게 돼 있다. 머지 안 된 로컬 목록에 7개가 있고, 일반 브랜치 정리로 지우면 이 확인을 건너뛴다. |
| 못 읽음 | 38-RC6 | `plugins/spec-distill/scripts/conductor_ledger.py` | 지우기 전 확인은 `status --porcelain --untracked-files=all` 로 보고 SDD 작업 폴더만 따로 알린다. 그 밖의 무시된 파일은 알리지 않는다. 원격 절차(plugins/spec-distill/references/conductor-remote.md:63) |
| 못 읽음 | 01-RC19 | `shared/settings/roadmap_model.py` | parse_roadmap 은 decision 블록이 아닌 블록의 「결정」 기록을 오류로 낸다. plugins/spec-distill/scripts/roadmap_status.py 1327행은 형식이 깨진 로드맵의 모든 블록을 「알 수 없음」 으로 낸다. |

## E8 — 130건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 높음 | 28-RC5 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 도는 로드맵의 E6 이 가리키는 설계문서가 이 트리(main 기준)에 없다. 머지되지 않은 feature/principles-flow 브랜치에만 있고 열린 PR 도 없다. 그 브랜치나 워크트리를 정리하면 에픽의 설계가 사라진다. |
| 높음 | 27-RC5 | `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md` | 이 로드맵만 읽으면 E4 가 머지됐으니 E5 를 지금 시작할 수 있다. 상대 로드맵은 E5 가 skill-size-compaction E5 뒤에 온다고 적는데 이 로드맵에는 그 말이 없다. |
| 높음 | 27-RC3 | `docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md` | E1 은 PR 둘로 나뉘는데 브랜치가 하나만 적혀 있다. 이대로 #507 이 머지되면 절반만 끝난 E1 이 머지됨으로 계산된다. |
| 높음 | 51-RC8 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 워크트리 절을 그대로 둔 것은 설계자 글이고, 사용자가 확인한 B6 은 흐름이다. 지금 skill 은 옛 이름을 읽는 대응 목록을 따로 싣는다. |
| 중간 | 28-RC18 | `docs/qg-intent-answers` | 이 폴더를 읽거나 쓰는 코드는 지금 plugins · shared · tools 에 없다. 다만 skill-size-compaction 로드맵의 묶음 여섯(E1.md:155 · E2:147 · E3:149 · E4:146 · E5:168 · E6:126)과 그 intent · conte |
| 중간 | 52-RC8 | `docs/superpowers/intent/2026-12-06-artifact-dashboard-brief-context.md` | 더 늦은 로드맵의 E4 도 품질 게이트 담당자를 범위에 넣었다. 사용자가 고른 S33 은 리뷰어에 대한 것이고 담당자까지 넓힌 것은 모델 메모다. |
| 중간 | 52-RC11 | `docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.md` | 다른 기계에 레포가 없으면 받아 올지 한 번 묻는 것은 사용자가 확정했다. 접속 실패를 같은 길로 보내라는 뜻은 없다. |
| 중간 | 35-RC4 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/R5.md` | R5 묶음이 현황 mod 와 편지함 감시를 확정된 결정으로 싣는다. 같은 파일의 범위 줄은 mod 를 「만들지 않는다」 고 하고 편지 장치는 #360 이 걷었다. |
| 중간 | 52-RC9 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-12-01-E2-premerge-pr367.md` | 사용자는 걸어 보기를 재기 전에 계획 2 를 머지해도 된다고 답했다. 재지 않기로 한 것은 아니다. |
| 중간 | 27-RC15 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 앞 에픽 설계 일곱이 R5 를 받는 곳으로 적은 미룸 행이 44개 이상인데 R5 의 범위는 그 행들을 받는다고 적지 않는다. 다른 서버 길 재기, 상태 브랜치 스크립트의 가장자리 수리 같은 것은 지금 범위로는 받기 어렵다. |
| 중간 | 27-RC4 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 이 범위는 single-spec-conductor E1(하나짜리 일의 지휘자 길)과 겹친다. |
| 중간 | 34-RC15 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | R5 가 새 기능을 안 한다고 적지만 여러 설계(상태 브랜치 · 편지 걷기 · E2 · E4 · 이 묶음의 708행)가 스크립트 동작 수리를 R5 로 넘겼다. R5 설계에서 받지 않으면 주인이 없어진다. |
| 중간 | 34-RC16 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | E5 가 받기로 한 일의 파일(roadmap-status/SKILL.md · control_plane.py · conductor_ledger.py · redecompose.md)이 E5 예약에 없다. 그 사이 roadmap-status/SKILL.md:61 은 막힘 · 받음 없음 같은  |
| 중간 | 35-RC1 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | conductor-state-branch 미룸 표가 R5 로 넘긴 작은 수리 열몇 행(J8 · J9 · J15–J25 · J27–J29)과 walk-gates 의 기준 커밋 핀(H38) · 진입 검사(H15)가 R5 범위 글에도 R5.md 에도 없다. 설계문서 표에만 있어 R5 설계가  |
| 중간 | 35-RC5 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | E4 계획 4 는 옮김 대조(relay-checker)가 물음 파일을 읽게 고칠 예정인데 열린 PR #506 이 그 agent 를 지운다. #506 이 머지되면 그 몫과 예약이 빈다. |
| 중간 | 36-RC12 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 끝난 설계 셋이 받는 곳을 R5 로 적은 다섯이 R5 범위에 없다. 로드맵 밖 과제 질문 합쳐짐 · 진입 검사의 skill 이름 걷기 · qg 담당자를 세션으로 · merge_prep check 가 담당자 파일을 믿는 것 · 다른 기계의 물러선 답이다. R5 는 「안 한다: 새 기능」  |
| 중간 | 52-RC6 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | R5 의 「새 기능」 제외에는 사용자 인용이 없다. 인용 「R4는 일단 빼자」 는 mod 에만 붙는다. |
| 중간 | 27-RC1 | `docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md` | 에픽 여덟이 모두 「로드맵 형식 깨짐」 으로 나오는 원인은 이 한 줄이다. 「결정」 줄은 결정 블록만 받는데 F5 는 `묶음: F5.md` 이고 `완료` 칸이 없는 묶음 블록이다. |
| 중간 | 27-RC2 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md` | 은퇴한 끄기 변수로 플러그인 전체가 꺼진다는 문장이 로드맵 여섯의 `## 지휘 절차` 에 남아 있다. 도는 로드맵은 이것과 지휘 맥락 경제(:149) 둘이고, 끝난 것은 2026-10-11(:233) · framing(:112) · qg-epic(:94) · test-method(:66 |
| 중간 | 27-RC6 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md` | E9 이 사용자가 정할 자리로 든 넷 가운데 「자기 편집 승인 질문」 은 이미 사라졌다. seed 검사는 `check_seed.py` 가 지워지고 옛 seed 를 읽는 함수만 남았다. 같은 글이 E9.md:22 에도 있다. |
| 중간 | 55-RC13 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md` | E9 가 context-build · templates · references · scripts · tests 를 경로 예약해 seed 걷기와 같은 자리를 바꾼다. skill-size 로드맵 E3 는 E9 · E10 뒤에야 시작한다. |
| 중간 | 27-RC7 | `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md` | 예약 여섯 파일에 E1 이 실제로 만들고 고치는 자리가 없다. `scripts/lookout_*.py`, 화면 폴더 `plugins/spec-distill/herdr/lookout/`, 여는 skill, `shared/settings/repo_defaults.py` 가 빠졌다. |
| 중간 | 27-RC9 | `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md` | 품질 게이트 담당자를 세션으로 옮기는 일을 두 로드맵이 받고 있다. 지휘 맥락 경제의 E2 설계는 같은 일을 R5 로 넘겼다. |
| 중간 | 37-RC4 | `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md` | E1 이 미룬 여섯 가운데 다섯은 E4 결과 문서가 E5 설계의 첫 걸음으로 넘겼지만 E5 범위 글에는 없다. 여섯째(재비판에 뺀 파일 목록 넘기기)는 그 다섯에도 들지 않는다. 지금도 재비판은 문서 경로를 뺀 diff 만 받는다. |
| 중간 | 27-RC20 | `docs/superpowers/roadmaps/worker/CLAUDE.md` | 이 줄은 두 줄을 줄 머리에 써야 한다는 것, 이름을 러너가 낸 글자 그대로 적어야 한다는 것, 적을 것이 없을 때의 꼴을 말하지 않는다. 글대로 `미리 받은 답: 없음` 을 쓰면 결과 파일이 거절된다. 틀 role-worker.md 도 같다. |
| 중간 | 51-RC10 | `docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md` | security-reviewer 에 웹 도구를 더하지 않는 것은 사용자 결정이다. 뒤에 제약을 다 풀자는 방향이 나와 #430 으로 넘어갔지만 이 결정을 뒤집은 기록은 없다. |
| 중간 | 52-RC1 | `docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md` | 진입 검사 실패를 끔으로 친 것은 오케스트레이터가 정하고 사용자에게 알린 항목이다. 든 이유는 끈 스위치를 무시할 위험이다. |
| 중간 | 51-RC13 | `docs/superpowers/specs/2026-10-08-qg-v10-rebuild-design.md` | 판정을 한 줄로 싣는 것은 사용자 결정 D24 이고 칸의 꼴은 설계자가 정했다. 재지 않았을 때 0 으로 적는다는 결정은 찾지 못했다. |
| 중간 | 51-RC5 | `docs/superpowers/specs/2026-11-16-raw-source-canon-design.md` | 보호 줄을 약하게 하지 않는다는 문장은 그 PR 의 편집 범위를 묶은 설계자 글이다. 번호를 뜻으로 풀어도 보호 범위가 같으면 어긋나지 않는다. |
| 중간 | 53-RC5 | `docs/superpowers/specs/2026-11-16-raw-source-canon-design.md` | 보호 문장을 글자로 인용해 약하게 하지 않기로 정했다 |
| 중간 | 35-RC8 | `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` | 이 일을 받은 로드맵 · 이슈가 없다. git 이 무시하는 기계 상태에만 있는 기록이라 그 폴더를 지우면 잃을 수 있다. |
| 중간 | 43-RC13 | `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` | 이슈를 닫으며 받는 곳을 정하지 않은 미룸 셋이 그대로다: 399 기계 상태에만 있는 기록 · 401 값 변수 21개를 공식 설정 길로(공식 길 대기) · 405 부분 문자열 단언. |
| 중간 | 51-RC2 | `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` | 설정의 env 값이 Bash 스크립트에 닿는지 재지 않았다고 적었지만, 앞선 계획이 Bash 로 재게 했고 레포 밖 기록에 「실린다」 가 남아 있다. |
| 중간 | 27-RC16 | `docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md` | R5 로 넘긴 행 가운데 대상이 사라진 것이 있다. :431 은 없는 절을 고치라 하고, :444 는 세 스크립트 중 하나가 없으며, :437 은 편지 부분이 없다. 묶음 R5.md:62 의 OQ46(편지함 발신 확인)도 「열림」 으로 남아 있다. |
| 중간 | 52-RC4 | `docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md` | 옛 「기다리는 질문」 절을 두는 것은 작성자 제안이고 사용자 결정이 아니다. 그 절은 미뤄 둔 질문의 본문을 싣는, 뜻이 다른 절이다. |
| 중간 | 52-RC5 | `docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md` | 새 미룸 행 열넷(R5 열하나)의 받는 곳과, 예약 밖 행은 그 에픽의 설계 전에 재분해로 넓힌다는 것을 사용자가 2026-11-21 「그래」 로 받아들였다. |
| 중간 | 51-RC3 | `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` | 번호를 남긴다는 말은 설계자의 괄호이고, 사용자가 고른 D5 는 옛 설계 번호를 걷는 것까지다. 2026-12-23 의 S4 가 이를 뒤집었다. |
| 중간 | 53-RC6 | `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` | 앞단 정리 설계가 원칙 번호를 남기기로 했다(371행 AC30 도 같다) |
| 중간 | 51-RC11 | `docs/superpowers/specs/2026-11-21-suite-time-cut-design.md` | 로드맵 사이 스위트 겹침 막기는 사용자가 지휘 로드맵으로 넘긴 일이다. 하지 않는다고 적은 쪽은 설계자의 범위 글이고, 받은 에픽이 없다. |
| 중간 | 51-RC15 | `docs/superpowers/specs/2026-11-21-suite-time-cut-design.md` | 이 문장은 시간 기록 변수에 부작용이 없다는 약속이고, 찾은 대상이 0개일 때를 정한 글이 아니다. |
| 중간 | 51-RC1 | `docs/superpowers/specs/2026-11-22-qg-review-only-design.md` | e2e-scenarios.md 를 그대로 둔다는 판정은 구현 원장의 줄이고 사용자 답 표시가 없다. 이유는 「읽는 자리가 없다」 이다. |
| 중간 | 27-RC10 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | R5 로 넘긴 두 행(:532 · :533)을 skill-size-compaction 이 새로 맡았다. 넘긴 쪽 표는 아직 R5 라 열린 넘김으로 남는다. |
| 중간 | 27-RC12 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 지휘 맥락 경제 E4 의 계획 4(`feature/team-layout-wording`, PR 없음)는 옮긴 질문의 글자를 지키라는 문장을 더하려 한다. 열린 PR #506 은 옮긴 질문을 대조하는 agent 를 지우고 지휘 문서의 화면 글 지시를 걷는다. 방향이 부딪힐 수 있다. |
| 중간 | 36-RC14 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | E2 의 목표였던 「비우고 이은 리더가 지휘를 장악하는가」 를 재는 걸어 보기(AC18 · AC20 · AC36)를 쟀다는 기록이 없다. 받는 곳 E2 의 계획 넷은 모두 머지됐다. AC35 도 결과를 찾지 못했다. |
| 중간 | 52-RC7 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 이 일은 사용자가 2026-11-24 「뒤로 넘긴다 (권장)」 로 미뤘고 표의 받는 곳은 R5 다. |
| 중간 | 51-RC12 | `docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md` | 잠금 보기의 글을 두게 한 AC16 은 그 PR 의 범위 약속이고, 고치는 일은 #377 로 미뤄 두었다. |
| 중간 | 51-RC14 | `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 줄이면 조건이나 규칙 절반을 잃는 긴 단언을 옛 글자로 남긴 것은 2026-12-05 사용자 답이다. 옛 문장 부재 · README 단언 · 줄번호 고정은 여기에 들지 않는다. |
| 중간 | 51-RC7 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 옛 seed 읽기를 남긴 것은 사용자가 고른 B5 의 범위다. 후속 #487 에서 걷는 것을 전제하므로 걷어도 뒤집기가 아니다. |
| 중간 | 52-RC12 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 새 꼴이 실제로 돈 뒤 seed 읽기를 걷는 이슈를 여는 것이 사용자 선택이다. #487 을 하는 것은 그 결정의 이행이고, 286행의 「둔다」 는 그때 범위의 설계자 목록이다. |
| 중간 | 27-RC13 | `docs/superpowers/specs/2026-12-08-qg-generated-files-design.md` | qg-rethink E1 이 E4 로 넘긴 다섯(접근 3 · codex 와 재비판 입력 나누기 · 크기 숫자 셋 · 해시 lock 파일 · 묶음 수 상한)은 정해지지 않았다. E4 가 머지돼 상태 계산은 「처리됨」 으로 낸다. |
| 낮음 | 31-RC51 | `docs/qg-intent-answers` | #377 과 인접(이슈에 없음) — 걷힌 의도 답 기록의 폴더가 남아 있다. |
| 낮음 | 02-RC20 | `docs/qg-intent-answers/` | qg 의 의도 점검 단계가 19.0.0(#372)에서 지워진 뒤 읽는 코드가 없는 기록이다. 이 이름은 test_stage_words.sh 의 금지 낱말과 qg CHANGELOG 에만 나온다. |
| 낮음 | 28-RC17 | `docs/superpowers/interview/2026-07-26-qg-impact-driven-qa-runtime-interview.md` | 같은 이름의 기록이 docs/archive/interview/ 와 docs/superpowers/interview/ 두 곳에 있다. 앞 25줄과 빈 줄 아닌 줄 수(148)가 같다. |
| 낮음 | 31-RC60 | `docs/superpowers/roadmaps` | #450 · #451 · #456 — 그대로. Lookout 후속 기능이고 시작 조건인 E1 이 아직 안 끝났다(#477 머지, #495 열림, 셋째 PR 남음). |
| 낮음 | 31-RC61 | `docs/superpowers/roadmaps` | #499 — 진행 중. E5 가 받는다(열린 PR #503 이 로드맵에 적는다). |
| 낮음 | 35-RC3 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/R5.md` | R5 묶음의 「받는 것」 에 E6 이 없다. 로드맵은 R5 의 의존에 E6 을 넣었다. |
| 낮음 | 27-RC11 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | skill-size-compaction E1 은 CLAUDE.md 에 원칙 한 줄을 더하고, 이 에픽은 그 원칙들을 HANDBOOK 으로 옮긴다. 둘 다 CLAUDE.md 와 docs/plugin-authoring.md 를 예약했는데 이 블록에는 상대 로드맵이 적혀 있지 않다. |
| 낮음 | 27-RC8 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 도는 에픽의 예약에 없어진 경로가 있다 — R5(:142)의 conductor_mail.py, E4(:93)의 designer/ · writer/. obvious-tradeoff-text E6(:58)의 `docs/philosophy/` 도 없다. |
| 낮음 | 35-RC2 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 아직 시작하지 않은 R5 의 경로 예약에 #360 이 지운 conductor_mail.py 가 남아 있다. 같은 줄의 CLAUDE.md · dependencies.md · shared/deps/check_deps.py 는 예약한 이유(런타임 상태 절 · 판 칸)가 사라졌다. |
| 낮음 | 54-RC18 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md` | 절차서를 쪼개는 일은 끝나 이 측정은 이전을 기다리지 않아도 된다. 다만 skill-size-compaction E6 이 지휘 참고 파일을 또 나누면 값이 바뀐다. |
| 낮음 | 31-RC50 | `docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/end-checks.md` | #377 손 확인 셋 — 했다는 기록을 찾지 못했다. R4 · R6 열 행은 이슈 스스로 할 일 없음이라 적었다. |
| 낮음 | 37-RC19 | `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md` | 설계는 「받는 것 · 넘기는 것을 화면이 읽기 좋은 꼴로」 를 E3 로 보내며 문서 약속 넷에 하나를 더 넘긴다고 적었다. E3 묶음은 아직 「약속 넷」 이라 이 다섯째가 보이지 않는다. |
| 낮음 | 28-RC6 | `docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md` | 이 로드맵의 E1 설계문서도 이 트리에 없다. 열린 PR #507 이 그 파일을 싣고 있어 머지되면 풀린다. |
| 낮음 | 27-RC19 | `docs/superpowers/roadmaps/leader/CLAUDE.md` | 세 파일을 싣는 것은 team 형식의 시작 묶음인데, 이 레포에는 `layout: team` 인 로드맵이 하나도 없다. 지금 devbrew 의 지휘에서는 묶음을 거쳐 읽히지 않는다. 버릴 것은 아니고 E5 가 켜기를 기다리는 상태다. |
| 낮음 | 28-RC16 | `docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md` | 끝난 기록을 docs/archive 로 옮긴다는 규칙은 이 끝난 설계의 §4.1 · §4.2 에만 있다. CLAUDE.md · docs/*.md · docs/git-workflow 에는 없다. 그 뒤로 지켜지지 않아 archive 의 가장 늦은 파일 날짜는 2026-08-09 이고, 2 |
| 낮음 | 51-RC9 | `docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md` | 은퇴 이름을 알리는 것은 사용자 결정 D3 · D9 이고, 2026-11-18 설계의 D3.5 에서 사용자가 알림을 남기기로 다시 골랐다. 걷을 조건은 찾지 못했다. |
| 낮음 | 31-RC24 | `docs/superpowers/specs/2026-10-23-rules-docs-cleanup-design.md` | #266 11 · 23 — 무엇을 가리키는지 특정되지 않는다(메모 위치 · CHANGELOG 짧은 줄). 둘 다 끝난 일의 기록이다. |
| 낮음 | 51-RC16 | `docs/superpowers/specs/2026-11-15-existing-framework-first-design.md` | 세 어긋남을 알고 미룬 것은 설계자다. 같은 설계가 고지 파일에 줄 단위로 적으면 제자리 수정을 허용하므로 고쳐도 뒤집기가 아니다. |
| 낮음 | 35-RC9 | `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` | 부분 문자열 단언은 뒤에 부정을 붙여도 통과한다는 관행 문제가 받는 곳 없이 남았다. rules-toward-official 미룸의 「부정 꼬리」 와 같은 일이다. |
| 낮음 | 51-RC4 | `docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md` | 사용자가 2026-11-24 에 정한 테스트 범위라, test_stage_prose_trim.sh 의 번호 단언을 바꾸려면 사용자 승인이 든다. |
| 낮음 | 27-RC14 | `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` | 받는 곳 칸이 다른 로드맵을 글로 가리켜 상태 계산은 「받는 곳 없음」 으로 낸다. 받는 E10 의 범위와 묶음에는 이 넘김이 이름으로 적혀 있지 않다. |
| 낮음 | 36-RC15 | `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 조건이 와야 문제가 되는 떠 있는 항목 여덟이다. 평가 흔들림 재기 · cases.sh:254 의 $$ · 복사본과 새 원장의 같음 확인 · removed-tests.md:83 구분자 · test_brief_line_readers.py:162 거르기 · cases_ask.sh:147 알 |
| 낮음 | 52-RC10 | `docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md` | 그 서버의 낡은 로컬 브랜치 문제를 R5 로 미룬 것은 리뷰 뒤 리더의 판단이고 사용자 줄에 없다. 뒤처진 브랜치는 담당자 글의 ff 로 맞춰지고, 갈라졌으면 담당자가 멈춘다. |
| 낮음 | 51-RC6 | `docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md` | Principles Instantiated 제목을 두는 근거가 plugin-authoring.md:11 의 규칙 하나이고, 그 줄이 고칠 대상이라 근거가 순환한다. |
| 낮음 | 37-RC16 | `docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md` | 레포를 workspace 뿌리로 옮기는 손일이 끝나지 않은 것으로 보인다. 지금 레포가 아직 Downloads 아래에 있다. 사용자가 하지 않기로 했는지는 기록을 찾지 못했다. |
| 낮음 | 31-RC73 | `docs/superpowers/specs/2026-12-15-branch-safe-handoff-design.md` | #480 8 · 9 — 할 일 아님 후보. 끝난 일의 설계 · 계획 문서다. |
| 낮음 | 31-RC89 | `docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md` | #492 실측 둘은 확인 못 함(재 본 기록 없음). 설계문서 보강 셋은 끝난 일의 문서라 할 일이 아닌 후보다. |
| 낮음 | 30-RC16 | `plugins/` | plugins 아래 md 에서 `[글](상대경로)` 꼴은 8개 파일 11줄(CHANGELOG 3줄 포함)이다. 백틱 안 경로(`/` 와 .md · .py · .sh · .json · .tsv 가 든 꼴)는 skills · references · README 만 세도 40개 파일 344줄 |
| 못 읽음 | 38-RC15 | `docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md` | 메모리 조사 둘의 원문은 상태 파일에서 뺐고 이 컴퓨터의 무시된 폴더에만 있다고 적는다. 직접 읽음. |
| 못 읽음 | 38-RC12 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 이 에픽은 CLAUDE.md 의 원칙을 HANDBOOK 으로 옮기기로 하고 CLAUDE.md · docs/plugin-authoring.md · HANDBOOK.md 를 예약했다. E4 가 다 머지된 뒤에 시작한다. 직접 읽음. |
| 못 읽음 | 38-RC3 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | E4 의 경로 예약(93행)에 conductor_ledger.py · conducting-team.md · spec-distill README 등이 있다. 조사에서 해가 높다고 나온 항목 일부가 이 파일들에 있다. 직접 읽음. |
| 못 읽음 | 48-RC9 | `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` | 34-RC15 · 35-RC1 · 36-RC12 · 37-RC1 — 승인된 R5 범위가 새 기능을 하지 않는다고 적는다. 동작 수리를 R5 에 올리려면 재분해와 사용자 승인으로 범위를 바꾼다. |
| 못 읽음 | 01-RC18 | `docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md` | F5 는 `완료:` 칸이 없고 `묶음: F5.md` 라 bundle 블록인데 「결정」 기록이 붙어 있다. 이 줄이 형식 깨짐의 원인이다. 사용자 결정의 원문이므로 지우지 말고 받는 자리로 옮기는 수리가 맞아 보인다. |
| 못 읽음 | 49-RC2 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/a5-qg.md` | 03-RC4 — 로드맵 재고표는 이 질문의 글을 줄이되 동작은 남긴다고 처분했다. 질문을 빼는 안과 부딪힌다. |
| 못 읽음 | 38-RC1 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md` | E6 의 경로 예약은 plugins/ · shared/ · tools/ · CLAUDE.md · docs/plugin-authoring.md · docs/philosophy/ · docs/testing.md · docs/git-workflow/ 이고, 의존은 E2 · E3 · E4 ·  |
| 못 읽음 | 38-RC2 | `docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md` | E2–E6 의 경로 예약이 모두 「없음」 인데, 범위는 artifact-critique · context-build · spec-review · reviewing-brief · quality-pipeline · team-files.md 등을 나누거나 옮기는 것이다. 직접 읽음. |
| 못 읽음 | 49-RC11 | `docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md` | 10-RC6 — 로드맵 E4 가 이 일을 맡고, 46행은 다른 로드맵의 E9 · E10 과 single-spec-conductor E1 머지 전에는 시작하지 않는다고 한다. |
| 못 읽음 | 49-RC12 | `docs/superpowers/specs/2026-08-23-request-framing-design.md` | 19-RC2 — `--ledger-key` · `framing_degradations` · `suppression` 은 이 설계가 더한 것이다. |
| 못 읽음 | 49-RC10 | `docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md` | 10-RC2 — 고치는 법의 「작게는 실패해도 진행」 안은 이 설계가 이름으로 기각한 안이다. |
| 못 읽음 | 49-RC9 | `docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md` | 10-RC2 — 스크립트 실패 때 리뷰를 멈추는 것은 승인된 동작이다. 적힌 이유는 끈 스위치를 무시할 수 있다는 것이다. |
| 못 읽음 | 50-RC10 | `docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md` | 29-RC6 과 부딪힌다. 알림째 걷으면 AC5 를 거스르고, 표로 옮기면 알림을 내는 자리가 바뀐다. |
| 못 읽음 | 49-RC1 | `docs/superpowers/specs/2026-10-08-plain-language-output-design.md` | 02-RC8 · 08-RC3 — 플러그인 README 의 Principles Instantiated 절과 형식을 유지하기로 했다. 번호를 걷는 안과 부딪힌다. |
| 못 읽음 | 47-RC9 | `docs/superpowers/specs/2026-10-08-qg-v10-rebuild-design.md` | 판정 줄의 꼴을 정한 자리다. 42-RC3 의 「안 잼」 은 숫자 칸에 글자를 넣어 이 꼴을 바꾼다. |
| 못 읽음 | 49-RC7 | `docs/superpowers/specs/2026-10-15-distill-distortion-devices-design.md` | 09-RC9 — 수용 기준이 그 글자를 요구한다. 빼거나 자리를 바꾸는 안과 부딪힌다. |
| 못 읽음 | 48-RC7 | `docs/superpowers/specs/2026-10-17-epic-conductor-design.md` | 27-RC17 — 확인을 PR 본문에 남기는 것이 승인된 설계다. 계산이 읽는 자리로 옮기면 이 문장을 바꾼다. |
| 못 읽음 | 47-RC7 | `docs/superpowers/specs/2026-10-17-shared-review-engine-devices-design.md` | 보안 리뷰어의 도구 목록과 웹 금지를 유지하기로 했다. :81 은 security-reviewer 웹 금지를 유지할 안전장치로 든다. 31-RC54 는 이 결정을 다시 묻는 일이다. |
| 못 읽음 | 50-RC14 | `docs/superpowers/specs/2026-11-15-existing-framework-first-design.md` | 35-RC7 과 부딪힌다. 판정표의 바로 설치 문구 · Quick Mode · 격리한 pip 확인을 알고 미뤘다. |
| 못 읽음 | 50-RC15 | `docs/superpowers/specs/2026-11-15-existing-framework-first-design.md` | RC14 와 반대쪽 근거다. 고지 파일에 적으면 제자리 수정을 더할 수 있어 35-RC7 이 허용되는 길이 있다. |
| 못 읽음 | 49-RC8 | `docs/superpowers/specs/2026-11-15-front-stage-exit-design.md` | 09-RC24 — 건너뜀 규칙은 세 글이 각각 적기로 했다. 한 자리만 정본으로 두고 나머지를 한 줄로 줄이는 안의 (가)와 부딪힌다. |
| 못 읽음 | 49-RC13 | `docs/superpowers/specs/2026-11-16-raw-source-canon-design.md` | 20-RC5 — 두 프로필의 이 줄은 약하게 하지 않기로 했다. 번호를 뜻으로 바꾸는 것이 약화인지는 이 문장만으로 정해지지 않는다. |
| 못 읽음 | 50-RC3 | `docs/superpowers/specs/2026-11-16-raw-source-canon-design.md` | 25-RC1 · 28-RC2 와 부딪힌다. 이 보호 줄은 약하게 하지 않는다고 정했다. 뜻으로 풀 때 보호 범위가 줄면 안 된다. |
| 못 읽음 | 47-RC2 | `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` | README 가 재지 않았다고 적고 확인하는 법을 함께 적기로 정했다. 29-RC2 가 문장을 실측 범위로 바꾸면 이 결정이 바뀐다. |
| 못 읽음 | 48-RC3 | `docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md` | 11-RC10 — AC6 이 옛 절을 그대로 두기로 했다. 글 맞춤은 괜찮고 옛 절을 걷는 쪽만 부딪힌다. |
| 못 읽음 | 47-RC5 | `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` | 앞단 글 줄이기에서 철학 번호를 남기기로 했고 AC30(:371)도 「철학 번호는 남는다」 다. 31-RC22 와 부딪힌다. 이 로드맵의 S4 「번호를 걷는다」 가 더 늦은 결정이다. |
| 못 읽음 | 50-RC5 | `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` | 25-RC23 · 28-RC1 과 부딪힌다. AC30 은 앞단 파일에 철학 번호가 남고 양의 짝 단언이 있을 것을 요구한다. |
| 못 읽음 | 50-RC12 | `docs/superpowers/specs/2026-11-21-suite-time-cut-design.md` | 31-RC6 · 34-RC10 을 모든 모드에 걸면 부딪힌다. 실패만 다시 돌리는 목록 모드에서는 대상 0개가 정상이다. |
| 못 읽음 | 47-RC1 | `docs/superpowers/specs/2026-11-22-qg-review-only-design.md` | e2e-scenarios.md 를 그대로 두기로 한 Ruling 이 있다(:573 에도). 07-RC33 · 17-RC3 · 18-RC7 의 「남길 것만 남기거나 파일째 지운다」 와 부딪힌다. |
| 못 읽음 | 48-RC1 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 11-RC1 — 바꾸려는 조건이 승인된 설계 §1.7 의 글자다. |
| 못 읽음 | 48-RC10 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 36-RC14 — 설계는 AC18 · AC20 · AC35 · AC36 을 재서 지휘 기록에 적기로 하고 받는 곳을 E2 로 적었다. R5 로 옮기거나 재지 않기로 하면 이 행과 수용 기준을 바꾼다. |
| 못 읽음 | 48-RC2 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 11-RC2 — 설계는 team 형식에서도 담당자가 통합 리뷰어를 부른다고 정했다. 리더 쪽을 고르면 어긋난다. 같은 설계 141행은 리더 지시서에 검수 묶음 보내기도 두라고 해, 32행을 지우는 것도 걸린다. |
| 못 읽음 | 48-RC5 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 27-RC2 — 커밋된 로드맵의 안내 줄을 고치지 않기로 했다(283행도 같다). 손 절차 가리킴과 낱말에 대한 결정이며 끄기 변수 문장을 직접 말하지는 않는다. |
| 못 읽음 | 48-RC6 | `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` | 27-RC9 — 사용자 2026-11-24 「뒤로 넘긴다 (권장)」 로 R5 가 받는다. artifact-dashboard 로드맵 45행도 같은 일을 범위에 넣어, 한쪽으로 정하면 승인된 글 하나를 바꾼다. |
| 못 읽음 | 47-RC3 | `docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md` | 로드맵 사이 겹침 막기를 이 설계가 하지 않는 것으로 두고 테스트 묶음을 맡은 쪽의 몫으로 넘겼다. 잠금 폴더도 로드맵마다 하나로 정했다(:301). 31-RC36 은 이 자리를 바꾼다. |
| 못 읽음 | 47-RC4 | `docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md` | describe · show 의 글을 바꾸지 않은 까닭이 AC16(:347)이고, 받는 곳을 #377 로 적었다. 31-RC39 는 그 미룸을 받는 일이라 승인을 얹어야 한다. |
| 못 읽음 | 50-RC6 | `docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md` | 25-RC23 과 부딪힌다. test_stage_prose_trim.sh 는 테스트 정리 대상에서 뺐다. |
| 못 읽음 | 48-RC4 | `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` | 11-RC15 · 31-RC2 · 31-RC7 · 34-RC7 · 35-RC5 — AC31(조각 c3a, 계획 4 의 몫)이 옮김 대조가 남아 있는 것을 전제한다. #506 이 그 agent 를 지우면 이 수용 기준과 247 · 381행도 고쳐야 한다. |
| 못 읽음 | 50-RC1 | `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 21-RC25 와 부딪힌다. 줄이면 조건이나 대상을 잃는 단언은 긴 글자로 남기는 것이 사용자가 받은 규칙이다. test_qg_review_reference.sh 의 Ruling 주석 자리들이 같은 꼴이다. |
| 못 읽음 | 48-RC11 | `docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md` | 37-RC3 — 낡은 로컬 브랜치 문제를 알고 R5 로 미뤘다. 지금 확인을 더하면 미룬 멈춤 조건을 넣는 일이다. |
| 못 읽음 | 50-RC9 | `docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md` | 28-RC4 의 11행 요구를 지우는 갈래와 부딪힌다. Principles Instantiated 절 단언을 남기기로 했다. |
| 못 읽음 | 49-RC3 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 06-RC18 · 13-RC6 · 21-RC15 · 21-RC16 — 두 스크립트와 기록 템플릿 · compression.md 를 두기로 했다. CLI · 템플릿을 걷는 안과 부딪힌다. |
| 못 읽음 | 49-RC4 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 06-RC18 · 13-RC6 · 14-RC7 · 19-RC2 · 21-RC15 · 21-RC16 · 09-RC13 — 이 걷기는 「새 꼴이 실제로 돈 뒤에 본다」 는 이유로 이슈 487 로 미뤄졌다. |
| 못 읽음 | 49-RC5 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 09-RC13 · 14-RC7 · 21-RC16 — 옛 seed 진입은 지금과 같게 돌고, 옛 seed 경로의 동작 단언은 고치지 않은 채 통과해야 한다. |
| 못 읽음 | 49-RC6 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 09-RC2 · 09-RC22 — 의도 맞추기의 워크트리 절을 그대로 두기로 했다. 고쳐 쓰거나 펜스를 스크립트로 옮기는 안과 부딪힌다. |
| 못 읽음 | 50-RC2 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 22-RC1 · 31-RC76 과 부딪힌다. seed 스크립트와 옛 seed 진입 단언(AC12, 482행)을 남기기로 했고, 걷는 일은 후속(#487)이다. |
| 못 읽음 | 50-RC7 | `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md` | 26-RC16 · 31-RC79 · 31-RC80 과 부딪힌다. 의도 맞추기의 워크트리 질문 절은 글자 그대로 두기로 했다. |
| 못 읽음 | 48-RC12 | `docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md` | 37-RC8 — 묻는 조건은 「그 자리에 레포가 없음」 이다. 「not a git repository」 로만 좁히면 폴더가 아예 없는 경우를 묻지 않고 멈출 수 있다. |
| 못 읽음 | 49-RC15 | `docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md` | 21-RC24 — brainstorming 지시 절의 문장 전수 · 차례 확인을 이 테스트에 두기로 했다. 핵심 낱말만 남기는 안과 부딪힌다. |
| 못 읽음 | 49-RC14 | `docs/superpowers/specs/2026-12-15-spec-review-roadmap-approval-line-design.md` | 21-RC24 — 로드맵 에픽 문단의 전문 핀과 순서 확인을 이 테스트의 몫으로 정했다. 문단 등호 고정을 빼는 안과 부딪힌다. |
| 못 읽음 | 01-RC1 | `docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md` | 이 설계의 미룸 표는 네 행을 이슈 #492 로 넘긴다. `## 미룸` 으로 시작하는 절이 있는 설계문서는 specs 폴더에 62개다(Grep). 나머지 61개의 행이 열렸는지는 보지 않았다. |
| 못 읽음 | 48-RC8 | `docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md` | 31-RC88 — 고치려는 세 줄(받음 · 보고 · 받는 쪽)이 승인된 글(97 · 100 · 101행)과 거의 같다. |

## E9 — 2건

| 피해 | 번호 | 자리 | 발견 |
|---|---|---|---|
| 중간 | 53-RC3 | `shared/tests/test_writer_trust_notice.sh` | shared 테스트가 SD README 한계 불릿 두 줄을 번호째 문다. 머리만 안 고치면 106행 부재 단언이 공허해진다 |
| 낮음 | 14-RC18 | `shared/entry/entry_preflight.py` | 켜진 은퇴 변수를 「더 듣지 않는다」 로 알리는 장치다. 옛 이름을 별칭으로 실제로 듣는 곳은 찾지 못했다. spec-distill 의 은퇴는 10.0.0(2026-11-26)부터다. 유예 상태 「은퇴 예정」 을 쓰는 행은 세 플러그인 표에 하나도 없다. |

# Quality Gates 플러그인

바뀐 코드를 내보내기 전에 확인한다. `/quality-gates:quality-pipeline` 한 번이 diff 를 여러 독립 각도에서 리뷰하고, 변경에 영향받는 테스트를 기준선과 지금 트리 양쪽에서 돌려, 판정 하나(`clean` · `defect` · `not-certified (<사유>)`)를 낸다. 원하면 판정 전에 사람이 승인한 명령으로 앱을 띄워 직접 걸어 본다(e2e 걷기). 브랜치에 열린 PR 이 있으면 판정 뒤 변경 설명과 판정 줄을 코멘트 하나로 단다(`DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1` 로 끈다).

## Principles Instantiated

이 플러그인이 지키는 규칙과, 그 규칙을 지키는 스크립트 · agent · 테스트다. `shared/` 는 레포 맨 위의 폴더이고, 나머지 경로는 이 플러그인 폴더 기준이다.

**고치는 쪽과 보는 쪽을 가른다**

- **리뷰어는 쓰기 도구가 없다.** qg 의 agent 넷(`security-reviewer` · `code-recritic` · `artifact-critic` · `artifact-adversarial`)은 frontmatter 에 `tools: Read, Grep, Glob` 만 적는다. 허용 목록이라 적지 않은 도구 — 쓰기 · 실행 · 다른 agent 부르기 · 웹, 나중에 새로 생길 도구 — 는 받지 못한다. 웹을 주지 않는 것은 소스를 읽는 리뷰어에게 웹이 있으면 그 내용이 밖으로 샐 수 있어서다. `tests/test_agent_frontmatter_keys.sh` 가 레포의 모든 플러그인 agent 에서 이 키의 꼴과 금지 도구를 보고, `tests/test_security_reviewer_persona.sh` · `tests/test_code_recritic_frontmatter.sh` · `tests/test_artifact_critic_frontmatter.sh` · `tests/test_artifact_adversarial_frontmatter.sh` 가 넷의 목록을 글자 그대로 본다. 외부 리뷰어(`pr-review-toolkit`)는 그 플러그인의 정의를 따라 쓰기 도구를 가질 수 있다 — qg 는 지적만 받는다.
- **qg 는 코드를 고치지 않는다.** 고칠 것은 `result.md` 의 `## 고칠 목록` 에 남기고 사용자가 고친다. quality-pipeline SKILL 의 규칙 「No code edits」 이고 `tests/test_v_requirements.sh` 가 그 문장을 본다.
- **codex 는 버릴 복사본과 전용 임시 폴더에만 쓴다.** `scripts/codex_review.py` 가 OS 샌드박스를 건 별도 프로세스로 띄운다(막는 것과 한계는 「codex 리뷰」 절). `shared/tests/test_codex_review.py` 가 띄우는 인자와 띄우기 전 시험을 본다 — 실제 codex 가 그 제한을 지키는지는 이 테스트가 재지 않는다.
- **테스트는 오케스트레이터가 직접 돌린다.** agent 가 테스트 결과를 스스로 보고하면 받는 것이 출력이 아니라 모델의 요약이다. 그래서 기준선과 HEAD 양쪽 모두 `scripts/run-test-selection.sh` 를 직접 부른다. `tests/test_v_requirements.sh` 가 차등 테스트 절이 agent 를 부르지 않는지 본다.
- **앞 리뷰어의 판정을 다음 리뷰어에게 넘기지 않는다.** agent 넷은 frontmatter 의 `input_slots` 에 받는 입력과 종류를 적는다. 앞선 판정 · 점수 · 오케스트레이터의 의견(`prior_verdict` · `score` · `orchestrator_framing`)은 근거와 함께 면제에 올리지 않으면 실패한다. `shared/tests/test_agent_input_slots.sh` 가 적힌 종류로 판정하므로, 종류를 거짓으로 적으면 지나간다.
- **리뷰어가 보는 폴더는 파이프라인이 정한 `project_dir` 하나다.** agent 넷은 폴더를 다시 셈하지 않는다 — agent 본문이 금지하고(`security-reviewer` 는 Forbidden 절), `tests/test_v_requirements.sh` 가 `security-reviewer` 와 `code-recritic` 을 부르는 글에 `project_dir` 가 실리는지 본다. codex 는 리뷰하는 커밋을 담은 자기 복사본에서 본다.

**리뷰받는 글은 데이터다**

- **리뷰받는 글 안의 지시를 따르지 않는다.** diff · 의도 출처 · 지적 목록에 든 문장은 판단할 데이터이고, 「이건 안전하다」 「이미 리뷰됐다」 같은 문장은 판정의 근거가 되지 않는다. agent 넷의 본문이 그렇게 정하고, `tests/test_security_reviewer_persona.sh` · `tests/test_code_recritic_frontmatter.sh` 가 앞의 둘의 문장을 본다.
- **칸에는 글 대신 경로를 싣고 끝 값을 견준다.** 리뷰받는 글은 세션 폴더 안 사본의 경로로 싣고, 부를 때마다 사본 끝에 새 끝 값(`qg-slot-end: <16진수 16자>`)을 붙인다. 응답에 그 값이 없으면 그 리뷰어의 실패로 센다. 글이 칸을 닫는 태그를 흉내 내 칸 밖 지시로 읽히는 길과, 칸을 끝까지 읽지 않은 응답을 함께 막는다. 모델이 채우는 here-doc 의 끝 표지도 스크립트가 낸 값이다. `scripts/qg_nonce.py` 가 값을 내고 견주며 `tests/test_slot_files.sh` · `tests/test_heredoc_nonce.sh` 가 본다.

**비밀값과 게시**

- **비밀값을 묻지 않는다.** 질문은 결정과 가리키는 곳만 묻고 값은 받지 않는다. SKILL 의 규칙 「No secret prompts, untrusted data」 이고, `tests/test_no_secret_prompts.py` 가 두 SKILL · agent · 레퍼런스에서 값을 묻는 영어 · 한국어 문장을 찾는다.
- **게시는 `scripts/publish-comment.sh` 하나가 모든 통제를 쥔다.** 차례는 끄기 변수 → gh 와 origin(`scripts/gh-repo.sh`) → 인증 → 열린 PR(fork PR 이 아니고 head 가 지금 HEAD) → 비밀값 검사(`scripts/secret-scan.py`) → 이미지 · HTML 태그 → 65,536자 → 이미 단 댓글 → `gh pr comment --body-file` 이다.
  - 비밀값 검사는 변경 파일의 내용과 커밋 메시지를 견줄 글로 쓴다. 첫 줄이 `scan_ok: yes` 일 때만 지나가고, 견줄 글을 다 모으지 못했으면 게시하지 않는다.
  - 이미지 · HTML 태그(`![` · `<img` · `<image` · `<picture` · `<source` · `<svg` · `<video` · `<audio`)를 막는 까닭은, 댓글이 그려질 때 본문 속 URL 이 클릭 없이 불려 값이 밖으로 샐 수 있어서다.
  - 이미 게시했는지는 결과 파일이 아니라 GitHub 에 같은 본문의 댓글이 있는지로 정한다.
  - gh 를 부르는 파일은 이것과 읽기 전용인 `scripts/discover-spec.sh` 둘뿐이다.
  - `tests/test_publish_comment_sink.sh` · `tests/test_publish_gh_two_files.sh` · `tests/test_gh_repo.sh` · `tests/test_secret_scan.py` 가 본다.
- **게시마다 묻지 않는다.** 열린 PR 이 있으면 `/quality-gates:quality-pipeline` 을 부른 것이 게시의 동의이고, 실행마다 새 댓글 하나(이해글 + 판정 줄)를 단다. 그래서 구독자 알림도 실행마다 간다. 게시만 끄는 길은 `DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1` 이다.
- **남는 위험** — 비밀값 검사는 견줄 글 밖의 값(오케스트레이터가 읽은 e2e 로그 · 환경 파일 등)을 알려진 꼴로만 잡는다. 처음 보는 꼴의 값은 지나갈 수 있다(「게시의 알려진 한계」).

**확인하지 못한 것을 드러낸다**

- **확인하지 못한 것은 `not-certified (<사유>)` 다.** 막는 것이 있으면 `defect` 가 먼저이고, 없어도 다음 가운데 하나면 `clean` 이 아니라 `not-certified` 다 — trivia 로 닫힌 실행, 리뷰하거나 견줄 것이 빈 실행, 차등 테스트를 껐거나(`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1`) 다 재지 못한 실행, 보안 리뷰나 재비판이 빠진 실행, 리뷰하지 못한 변경이나 잃은 지적이 있는 실행, `Spec:` 선언이 깨졌거나 브랜치를 합치지 못한 실행, e2e 걷기가 미확인이나 무효로 끝난 실행. codex 가 없거나 꺼졌거나 실패한 것은 판정을 바꾸지 않고 합성 출력의 `angles:` 에 남는다. 다른 끄기 변수도 판정을 바꾸지 않는다. 판정값과 사유는 `scripts/verdict.py` 한 곳의 닫힌 목록이다. `tests/test_verdict_vocabulary.sh` · `tests/test_pipeline_verdict_wiring.sh` 가 본다.
- **판정 인자는 기계가 낸 줄 그대로다.** 숫자를 만든 직후의 펜스가 결과 줄(`qg-verdict-args: …`)을 내고, 최종 판정은 그 줄을 글자 그대로 받는다. 모델이 숫자를 옮겨 적지 않고, 최종 판정은 세션 폴더를 다시 읽지 않는다. `tests/test_verdict_no_reread.sh` 가 보고, 차등 결과 줄을 짝짓기 직후의 펜스가 내는지는 `tests/test_differential_procedure.sh` 가 본다.
- **잘린 결과를 「테스트 없음」 으로 읽지 않는다.** 꼬리 줄이 없거나 행 수가 어긋난 행 파일이면 `scripts/diff-test-results.py` 가 exit 4 로 끝난다. 돌릴 테스트는 결과가 아니라 배정 파일에서 받는다 — 두 축의 결과끼리만 견주면 양쪽에서 함께 빠진 테스트를 못 잡는다. 맡을 러너가 없는 후보는 `silent-drop` 으로 세어 판정을 막고, 테스트 0개로 끝난 실행은 통과가 아니라 오류다. `tests/test_diff_test_results.py` · `tests/test_run_test_selection.sh` 가 본다.
- **차등 테스트는 레포에 있는 테스트 가운데 영향분을 실제로 돌린다.** 여러 언어가 섞인 레포에서도 감지한 러너를 모두 돌린다. 차등 테스트를 건너뛰는 것은 trivia 로 닫힌 실행, 리뷰할 diff 가 빈 실행, `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 을 준 실행이고, 어느 것도 `clean` 이 되지 않는다. 테스트마다 점수가 아니라 범주 여덟(`STILL_GREEN` · `NEW_REGRESSION` · `PRE_EXISTING` · `FIXED` · `NEW_TEST_GREEN` · `NEW_TEST_RED` · `SILENT_DROP` · `BASELINE_UNRUNNABLE`) 가운데 하나를 준다.
- **본 것이 없으면 `clean` 이 아니다.** 리뷰할 범위가 비었는데 변경이 있거나, 문서 경로를 빼고 나니 diff 가 비었거나, 차등 테스트가 고른 테스트가 0개면 `not-certified (scope-empty)` 다. 정말 바뀐 것이 없는 실행과 문서만 바뀐 실행도 그렇다. 변경이 있는지는 `scripts/check-review-scope.sh` 가 정한다. `tests/test_check_review_scope.sh` · `tests/test_review_scope_composition.sh` 가 본다.
- **지적을 버린 자리는 처분을 남긴다.** `scripts/synthesize_findings.py` 와 `scripts/synthesize_artifact_findings.py` 가 지적을 받아들임 · 기각 · 보류 · 합침 같은 처분으로 센다(`shared/adjudication/adjudication.py`). `shared/tests/test_adjudication_wiring.sh` · `shared/tests/test_adjudication_consumed.sh` 는 그 모듈을 쓰는 파이썬 파일만 보고, 사람이나 오케스트레이터가 받는 자리는 `shared/tests/test_dispatch_disposition.sh` 가 `disclosure=` 글자가 있는지까지만 본다.
- **앱의 실행 중 동작은 사람이 승인한 e2e 걷기로 본다.** 걷지 않은 실행은 판정 줄의 e2e 칸이 그 까닭을 보인다. 증거표에서 코드가 판정안을 내고(`scripts/e2e-state.sh propose`) 걷기 직후에 사람이 확정한다. 걷는 동안 코드가 바뀌면 그 걷기는 무효다. `tests/test_e2e_state.sh` · `tests/test_e2e_verdict.sh` · `tests/test_e2e_docs.sh` 가 본다.

**범위와 규모를 알린다**

- **규모를 두 번 알린다.** 리뷰어 상한 없이 부르되, 부르기 전에 계획한 수와 더한 수를, 모두 돌아온 뒤에 다시 부른 수와 실패를 알린다. 부르기 전에 허락을 묻지는 않는다(「Fan-out」).
- **무엇을 봤는지 밝힌다.** 범위를 적지 않은 실행은 어떤 변경을 보는지와 그 파일 수를 알린다. 자연어로 말한 범위는 모델이 해석하고, 정확히 고르려면 `branch` · `--paths` · `range` 를 적는다(「범위」).
- **모든 리뷰어가 같은 의도 출처를 받는다.** `scripts/discover-spec.sh` 가 `Spec:` 트레일러의 설계문서를, 없으면 커밋 메시지와 열린 PR 본문을 고른다(「의도 출처」). Claude 리뷰어는 같은 기준 블록(`references/review-criteria.md`)도 함께 받는다. `tests/test_discover_spec.sh` 가 고르는 차례를 본다.
- **한 문장으로 설명되는 변경에는 리뷰어를 부르지 않는다**(「Trivia escape」).
- **되풀이는 문서 비평에만 있고 상한이 있다.** 코드 파이프라인은 한 번 보고 끝난다. 문서 비평은 상한 라운드(`scripts/artifact_max_rounds.sh`)나 진전 없음(`scripts/artifact_stagnation.py`)에서 멈추고, 상한에 닿으면 사용자가 라운드를 하나씩 더 연다. 고친 것은 라운드마다 커밋한다(`scripts/artifact_commit.sh`). `tests/test_artifact_bounds.sh` · `tests/test_artifact_critique_skill.sh` · `tests/test_artifact_commit.sh` 가 본다.
- **다른 전체 테스트와 겹치면 알린다.** `--suite-lock` 으로 받은 잠금을 테스트 명령마다 쥐고, 겹쳐도 판정은 바꾸지 않는다. `scripts/with-suite-lock.sh` 가 쥐고 `tests/test_with_suite_lock.sh` 가 본다.

**파일을 두는 자리를 정한다**

- **실행의 기록은 대화가 아니라 파일에 남긴다.** 세션 폴더 `.claude/quality-gates/<session-id>/` 에 두어 대화가 압축돼도 읽을 수 있다. 이 폴더는 따로 무시되지 않는다(「파이프라인 state」).
- **플러그인이 만드는 일회용 worktree 는 작업 트리 맨 위의 `.claude/worktrees/` 에 둔다.** 이름에 플러그인이 드러난다(`qg-base-<세션 id 앞 8자>` · `qg-head-…` · `qg-codex-…`). `scripts/qg-worktree.sh` 가 만들고 `tests/test_qg_worktree_helper.sh` 가 앞의 둘의 자리를 본다.

**놓친 버그는 막을 자리를 고쳐 남긴다**

- 리뷰가 놓친 버그는 코드만 고치지 않고 잡았어야 할 agent 본문을 고친다. 테스트 · 스크립트 · skill 이 더 잘 잡으면 그것을 고친다.
- 언어 · 프레임워크마다 잦은 오탐은 찾는 자리(`security-reviewer`)와 다시 판정하는 자리(`references/recritic-code-profile.md`)에 적어 둔다. `tests/test_security_reviewer_persona.sh` · `tests/test_recritic_code_profile.sh` 가 본다.

## 구조

```
quality-gates/
├── .claude-plugin/   # 플러그인 메타데이터(plugin.json)
├── agents/           # 읽기 전용 리뷰 agent — 보안 리뷰 · 재비판 · 문서 비평 · 문서 비평의 반박
├── hooks/            # 압축 직후 알림 훅과 그 등록
├── references/       # 여러 자리가 함께 읽는 글 — 기준 블록 · 재비판 프로필 · codex 절차 · e2e 걷기
├── scripts/          # 범위 · 리뷰 diff · 차등 테스트 · 합성 · 판정 · 게시 스크립트. 일부는 레포 맨 위 shared/ 로 가는 링크다
├── skills/           # 진입 둘 — quality-pipeline(코드) · artifact-critique(문서). quality-pipeline 의 references/ 에 단계마다의 절차(범위 · 리뷰어 · 판단 · 차등 테스트 · 마무리)와 결과 파일 형식이 있다
├── tests/            # Bash · Python 테스트
├── CHANGELOG.md
├── README.md
├── dependencies.md   # 의존마다 없을 때의 동작
└── switches.md       # 끄기 변수 표의 정본
```

`references/docreview-profiles/generic.md` 는 공용 문서 리뷰 엔진(`shared/docreview/`)이 코드가 아닌 문서를 볼 때의 검토 항목이다. 지금 이 파일을 읽는 것은 그 엔진의 테스트뿐이다.

## 설치된 Hook

압축 직후 알림 하나다(`SessionStart` · `compact`, `hooks/session-progress-notice.py`). 대화가 압축되면 이 세션의 끝나지 않은
코드 리뷰와 문서 비평을 따로 찾아 그 경로를 모델에게 알리고, 없으면 아무것도 내지 않는다.

- 코드 리뷰: `result.md` 에 판정이 없거나, 판정은 있는데 게시 단계를 지난 기록(`publish-at.txt`)이 없으면 그 파일을 알린다. 문서 비평도 이 파일의 뼈대를 만들므로, 문서 비평을 돌린 세션에서는
  코드 리뷰만 쓰는 파일이 있을 때만 알린다.
- 문서 비평: `artifact-critique/` 에 끝 표시 `finished` 가 없으면 그 폴더를 알린다. 코드 리뷰의 판정과는 상관없다.

찾는 자리를 확인하지 못하면 이유와 함께 확인하지 못했다고 알린다.

파이프라인은 한 턴 안에서 끝난다. 세션 폴더는 `/quality-gates:quality-pipeline` 을 시작할 때 앞 실행이 끝났으면 새로 만들고,
끝나지 않았으면 폴더를 두고 앞 실행의 파일만 지운다. 오래된 폴더는 세션 폴더를 새로 만들 때 TTL GC 가 회수한다.

## Cost Class

`quality-pipeline` skill은 `cost_class: variable` — 리뷰어는 시작 구성(code-reviewer · security-reviewer · codex + 신호에 맞는 조건부 + 재비판)에 모델이 근거를 적어 더한 리뷰어가 얹히고 상한은 없으며, 비용은 diff 크기에 따라 달라진다 — 리뷰는 한 번 지나고 끝난다. trivia 로 닫힌 실행은 리뷰어를 부르지 않는다.

트리거 조건과 override flag는 아래 「쓰는 법」 · 「범위」 절 참고.

### Codex reviewer cost

codex 리뷰는 `cost_class: variable` 이다. codex 는 파일을 고치고 테스트도 돌려 전의 읽기 전용 방식보다 한도와 시간을 두 배쯤 쓴다 — 코드 리뷰를 창으로 옮기기 전에 같은 변경을 두 방식으로 한 번씩 돌려 잰 어림값으로, 5시간 한도의 약 15–18% 가 29–32% 로, 210초가 500초로 늘었다. 첫 답은 한 시간까지 기다린다. 한도에 걸리면 풀리기를 기다리지 않고 codex 없이 나머지 리뷰를 잇는다. 문서 비평의 codex 도 같은 방식으로 라운드마다 한 번 돈다. 얼마나 더 쓰는지는 재지 않았다.

codex 를 쓸 수 있으면 리뷰할 diff 가 있는 실행마다, 범위와 상관없이 사용자의 Codex CLI 구독이나 API 를 쓴다. trivia 로 닫혔거나 문서 경로를 빼고 나서 diff 가 빈 실행은 부르지 않는다. 모든 실행에서 끄려면 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` 을 준다.

### 리뷰어 모델

qg 의 리뷰 agent(`security-reviewer` · `code-recritic` · `artifact-critic` · `artifact-adversarial`)와 외부 리뷰어(`pr-review-toolkit` 의 리뷰어)는 띄울 때 등급 모듈(`scripts/model_tier.py`)이 낸 모델 · 추론 강도를 싣는다. 기본은 센 등급이고, diff 크기 · 위험에 따라 모델이 최상으로 옮길 수 있지만 센 아래로는 고르지 않는다. 외부 리뷰어는 그 플러그인 정의의 `model:` 을 호출 인자가 덮는다. 옮겼으면 그 자리에서 어느 agent 의 등급을 무엇에서 무엇으로 왜 옮겼는지 알린다.
파이프라인에서 지적을 모델이 다시 판정하는 자리는 `code-recritic` 하나다. 탐지 리뷰어가 지적을 내고 그 뒤의 합성은
스크립트이므로, 사용자가 보는 모든 지적은 재비판자의 판정을 거친다. 판정 관문 A–E 는
`references/recritic-code-profile.md` 에 있다. 실행마다 한 번 돌고, 끝 값이 맞지 않으면 한 번 다시 부른다. 파이프라인은 리뷰어를 부르기 전에 실행마다 알림 줄 하나로 어느 모델이 도는지 알린다 —
`리뷰어 모델: <모델> · 추론 강도 <강도>(등급 센(strong) · <값의 출처>)`, 설정을 읽지 못하면 `리뷰어 모델: agent 정의에 적힌 모델, 없으면 하위 agent 기본 모델 설정이나 세션 모델(설정을 읽지 못함 — <사유>)` 이고 그때는 모델 · 추론 강도 칸을 빼고 띄운다(리더가 Opus 면 아래처럼 Opus 로 띄운다) — 호출 인자가 없으면 agent 정의의 `model:`(외부 리뷰어는 그 플러그인이 적은 값), 그것도 없으면 Claude Code 의 하위 agent 기본 모델 설정이나 세션 모델이 정한다.

등급의 모델 · 추론 강도와 codex 프로필은 설정 파일 두 자리에 적는다(둘 다 없어도 된다 — 없으면 기본값):

- 모든 레포에 걸리는 사용자 설정 파일 — Claude Code 설정 폴더의 `devbrew.md`(`CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 홈의 `.claude` 폴더). 작업 트리의 그 파일을 바로 읽는다.
- 그 레포에만 걸리는 레포 설정 파일 — 레포 루트의 `.devbrew.md`(기본 브랜치에 머지된 판). 같은 키를 적으면 사용자 설정 파일을 덮는다.

| 키 | 뜻 | 기본 |
|---|---|---|
| `model_top` · `effort_top` | 최상 등급의 모델 · 추론 강도 | `fable` · `high` |
| `model_strong` · `effort_strong` | 센 등급 — qg 리뷰어의 기본 | `opus` · `high` |
| `model_standard` · `effort_standard` | 표준 등급 | `sonnet` · `high` |
| `model_light` · `effort_light` | 가벼운 등급 | `haiku` · `high` |
| `codex_profile` | codex 리뷰를 돌릴 codex 프로필 이름 — 적었을 때만 codex 에 `-p <이름>` 을 넘긴다. 이름은 영문 글자 · 숫자 · `-` · `_` 로 64자까지이고 첫 글자는 영문 글자 · 숫자 | 없음(`-p` 없이 codex 자기 설정으로 돈다) |

머리말 꼴과 값 검사(모델은 계열 이름 `fable` · `opus` · `sonnet` · `haiku`, 추론 강도는 `low` · `medium` · `high` · `xhigh` · `max`)는 spec-distill README 의 「레포 설정 파일(`.devbrew.md`)」 절과 같다. 값이 틀리면 qg 는 칸을 빼고 띄우며(모델은 위 대체 줄대로 정해진다 — 리더가 Opus 면 Opus 다) 위 알림 줄에 사유를 싣는다. `codex_profile` 이 틀렸거나 읽지 못하면 codex 리뷰는 `-p` 없이 돌고 그 사유를 보인다. 이름을 읽으면 러너는 codex 설정 폴더(`CODEX_HOME`, 없으면 홈의 `.codex`)도 본다 — 같은 이름이 아직 `config.toml` 의 옛 `[profiles.<이름>]` 칸에 있으면 `-p` 없이 돌고, `<이름>.config.toml` 이 없으면 그렇다고 알린다.

리더가 Opus 이고 등급의 모델이 Fable 이면 Opus 로 낮추고, 낮췄다는 줄을 보인다. 리더는 사용자가 직접 연 맨 위 세션이다. 사용자가 대화에서 쓰라고 말한 모델은 낮추지 않지만, 설정 파일에 적은 값은 낮춘다. 다른 조합은 표 그대로 띄운다. 추론 강도는 원래 등급의 값 그대로다. 리더 모델을 모르면 표대로 띄우고 비교하지 못했다고 알린다. 설정을 읽지 못했을 때 리더가 Opus 면 모델 칸을 비우지 않고 Opus 와 기본 추론 강도로 띄우고 그렇다고 알린다. 사용자가 리뷰에 쓰라고 말한 모델이 있으면 알림 줄은 `리뷰어 모델: <모델> · 추론 강도 <강도>(사용자가 말함 — <리뷰어 이름 또는 모든 리뷰어>)` 이고, 일부 리뷰어에만 말했으면 나머지는 `그 밖의 리뷰어 모델:` 줄에 따로 나온다.

사용자 설정 파일은 agent 도 고칠 수 있다 — 실제 리뷰어 모델은 위 알림 줄과 대시보드로 본다.

## 파이프라인

> **비-코드 산출물 비평 모드:** `/quality-gates:artifact-critique <path>` 또는 자연어 비평 의도로 문서·스펙·계획·설정·산문을 대상으로 비평-수정-재비평 루프를 돈다(라운드별 커밋; 코드 리뷰 아님 — 코드는 위 코드 파이프라인). 상세는 skill `artifact-critique`.
> 대상은 여럿 적을 수 있다(같은 파일을 두 번 적으면 하나로 합친다 · 경로에 링크가 있는 대상은 거절한다 · 코드 파일은 그 대상만 빼고 진행한다). `--findings-only` 면 「지적만 받기」 — 대상마다 한 라운드 비평만 받아 보고하고 고치거나 커밋하지 않는다(반박자가 판정하지 못한 지적은 「판정 못 한 지적」으로 따로 보인다). 범위를 고르는 질문에서 라운드마다 부를 비평자 수(기본 1명)를 정하고, 상한 라운드에 닿으면 「한 번 더 돌기」로 라운드를 하나씩 더 연다.

| 단계 | 주체 | 무엇 |
|---|---|---|
| ① 리뷰 | 시작 구성(`pr-review-toolkit:code-reviewer` · `security-reviewer` · codex + 신호에 맞는 조건부) + 근거를 적어 더한 리뷰어 → `code-recritic` | 범위(topic · session · `branch` · `--paths` · `range`)의 diff(문서 경로를 뺀 것)를 한 기준 블록과 의도 출처로 리뷰하고(codex 는 의도 출처만 받는다 · 문제를 고친다는 변경에 같은 원인의 실패가 남은 것도 그 입력이나 경로를 대면 막는다), 출처를 못 보는 재비판이 지적을 다시 판정한다(탐지 0 이어도 돈다) |
| ② 차등 테스트 | 오케스트레이터 + 결정론 스크립트 | 영향분 테스트를 기준선 축과 봉인된 HEAD 축에서 돌려 귀속(`skills/quality-pipeline/references/differential-test.md`) |
| ③ 합성 · 판정 | `synthesize_findings.py` → `verdict.py` | `clean` · `defect` · `not-certified (<사유>)` — 막는 지적(CRITICAL · IMPORTANT)이 1건 이상이면 `defect`. 재비판이 낮춘 지적은 「낮춘 지적」 절에 원래 심각도 · 이유와 함께 보이고, 사용자가 골라 원래 심각도로 되올릴 수 있다(표면화 뒤 · 고칠 목록 앞). 고칠 것은 `result.md` 의 `## 고칠 목록` 절에 남는다 |
| ④ e2e | 오케스트레이터 + `e2e-state.sh` | 사람이 고른 시나리오(여럿 고를 수 있다 — 번호 순으로 하나씩 걷고, e2e 칸은 가장 나쁜 결과)를 승인된 명령으로 띄운 앱에서 걷고, 증거표에서 코드가 판정안을 낸다 — 걷기 직후 게이트에서 사람이 확정한다 — 게이트 행은 `pass` · `fail` · `미확인` · `무효` 넷이고, 여럿을 걸으면 e2e 칸은 `fail` > `무효` > `미확인` > `pass` 순으로 가장 나쁜 결과다. 걷다 본 버그는 고치지 않고 증거표에 관측으로 적는다 — result.md 의 `## e2e` 절에 남고 고칠 목록에는 들지 않는다(`references/e2e.md`) |

**차등 테스트** — 차등 테스트는 영향 테스트를 기준선 트리와 HEAD 트리(작업트리 전체를 봉인한 일회용 트리)에서 각각 돌려 짝짓는다. 행은 `run-test-selection.sh` 가 꼬리 줄 달린 행 파일에 쓰고, `diff-test-results.py` 가 배정 파일과 두 축의 행 파일을 짝지어 판정 입력 한 파일을 낸다 — 그 직후 `verdict.py` 가 그 파일에서 차등 결과 줄(`qg-verdict-args: --new-failures K …`)을 내고, 최종 판정은 그 줄을 쓴다. 기준선 행은 한 번의 `/quality-gates:quality-pipeline` 동안만 사는 실행 안 메모(리포 밖)에 둔다. 세션을 넘는 캐시는 없다. 테스트 폴더(`tests/` · `test/`) 아래의 이름이 테스트 꼴이 아닌 파일(데이터 · 문서 · 도우미 — 실행 비트 없는 자유 이름 셸 파일과 `fixtures` · `spike` 폴더의 자유 이름 셸 파일도)은 「지원 파일」 이다 — 바뀌면 그 파일에서 테스트 폴더까지 올라가는 길 위 폴더들(경로에 `spike` · `fixtures` 성분이 든 폴더는 빼고)에 바로 든 테스트를 함께 돌리고, 계획을 알릴 때 테스트 아닌 파일이 몇 개 바뀌어 그 폴더의 테스트를 함께 돌린다는 것도 알린다(그 폴더들에 맡는 테스트가 없으면 `silent-drop`). 이름이 테스트 꼴인데 실행 비트가 없는 셸 테스트는 전처럼 맡지 못한다(`silent-drop`). unittest 는 파일을 불러 보아 맡고(불러 보기 앞에 준비가 돌고 시간 상한은 없다 — `shared/test-selection/README.md` 「unittest 맡기」), 테스트 0개로 끝난 실행은 오류로 센다. 절차와 지킬 요구는 `skills/quality-pipeline/references/differential-test.md` 에 있다. 원인을 찾으려고 그 절차 밖에서 테스트를 돌릴 수는 있지만, 그 실행은 돌리기 전에 조사용이고 판정에 쓰지 않는다고 알리며 판정에 들어가지 않는다(`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 그것도 돌리지 않는다).

**왜 오케스트레이션이 skill 에 있는가**: 리더 세션이 차례와 판정을 쥔다. 리뷰어를 부르고, 실패한 리뷰어를 다시 부르고,
사용자에게 묻고, 판정 펜스를 돌리는 일이 한 세션에서 이어지므로 절차가 skill 에 있다 — 준비 · 안전 규칙 · 끄기 변수 · 차례는 본문(`skills/quality-pipeline/SKILL.md`)에, 단계마다의 절차는 그때 읽는 파일 하나씩(`references/`)에 있다. 대화가 압축되면 본문은 앞부분만 다시 붙으므로, 그 앞부분과 지금 단계의 파일로 하던 실행을 잇는다.
테스트 실행은 어떤 agent 에도 위임하지 않는다 — 오케스트레이터가 `run-test-selection.sh` 를 직접 부른다. 그래야
테스트 결과가 모델의 주장과 따로 선다.

**게시** — 판정 뒤 파이프라인이 sink `scripts/publish-comment.sh` 를 한 번 부른다. PR 은 지금 브랜치의 것을 origin 에서 찾는다(gh 호출마다 `-R <host>/<owner>/<repo>` — upstream 원격이 있는 fork 에서도 origin 의 PR). 열린 PR 이 origin 안의 PR 이고(fork PR 이 아니고) 그 head 가 지금 HEAD 와 같으면 새 코멘트 하나(이해글 + 판정 줄)를 남기고, 없거나 · 닫혔거나 · fork PR 이거나 head 가 다르거나 · kill switch · scan 실패 · 65,536자 초과면 `skipped: <사유>` 한 줄로 알린다(판정은 그대로). 사유 리터럴은 `kill-switch` · `no-pr` · `pr-closed` · `pr-mismatch` · `already-posted` · `too-long` · `gh-unavailable` · `scan-failed` 이다. `skipped: already-posted` 는 이 PR 에 지금 gh 계정이 이번 본문과 같은 댓글을 이미 달았다는 뜻이다 — sink 가 게시 전에 GitHub 의 댓글 목록(모든 쪽)에 묻는다. 묻지 못하면 게시하고 `> [quality-gates] 이미 단 댓글을 확인하지 못했다(<사유>) — 게시한다(같은 판정이 두 번 달릴 수 있다).` 를 보인다. `skipped: gh-unavailable` 은 PR 조회 실패 · 코멘트 쓰기 실패를, `scan-failed` 는 비밀값 의심 · 이미지·HTML 태그 · merge-base 없음 · corpus 생성 실패 · 길이 측정 실패를 뜻한다. gh 가 없으면 `failed: gh-unavailable`, gh 가 origin 호스트에 로그인돼 있지 않으면(활성 계정 기준 — `gh auth status --active --hostname <origin 호스트>`) `failed: gh-unauthenticated`, origin 이 없거나 그 URL 에서 레포를 못 읽거나 gh 가 그 레포를 다루지 못하면(GitHub 이 아니거나 접근 권한이 없다) `failed: no-origin` 으로 건너뛰지 않고 실패를 알린다 — 설치 · 확인 안내는 sink 의 stderr 에 있고 파이프라인이 그대로 보인다. 게시는 판정 그대로 한다 — 막는 지적으로 끝난 직접 호출도 판정을 게시한다. 커밋 안 된 추적 변경이 있는 실행도 sink 를 부르지 않고 `게시 안 함 — 커밋 안 된 변경이 있다(판정이 PR 의 커밋과 다르다 — 커밋·푸시 뒤 다시 /quality-gates:quality-pipeline)` 를 낸다 — 판정이 본 코드가 PR 의 커밋에 없어서다(qg 세션 폴더 `.claude/quality-gates/` 와 untracked 파일은 보지 않는다). 같은 실행에서 게시 펜스를 다시 돌리면 거절하지 않고 처음과 같은 길을 다시 탄다 — 첫 번째가 코멘트를 달았으면 sink 가 `skipped: already-posted` 로 끝내고, 건너뛰었거나 실패했으면 다시 게시를 시도한다. result.md 의 `## 게시` 절은 하나뿐이고 마지막으로 돌린 실행의 줄로 바뀐다(펜스가 덧붙인 자리를 세션 파일 `publish-at.txt` 에 적어 두고 그 자리를 바꿔 쓴다). 「이미 게시함」 은 GitHub 이 정한다 — result.md 의 `## 게시` 줄이나 세션 폴더의 파일은 게시 여부를 정하지 않는다. 오케스트레이터는 gh 를 직접 부르지 않는다. 지적 목록 · SUGGESTION 은 로컬 결과(`.claude/quality-gates/<sid>/result.md`)에만 남는다.

**게시의 알려진 한계** — secret-scan 이 보는 글은 git 이 보여 주는 `merge-base..HEAD` 의 텍스트 변경(커밋 메시지 포함), 작업 트리의 변경, 그리고 바뀐 텍스트 파일의 현재 내용이다. 아래는 그 밖이라 보지 못한다. 알려진 패턴의 비밀값은 위 글에 없어도 막는다 — HTML 주석 · 굵게 표시(`**` · `__`) · 문자 엔티티 · 역슬래시로 쪼갠 키, 한글이 바로 붙은 키, 백틱에 붙거나 백틱으로 쪼갠 키, 같은 표시가 키를 쪼개면서 옆 글자와도 가르는 것(`is**AK**IA…**is`)도 그렇다. 그 밖의 표시(HTML 태그 · 기울임 · 취소선 · 폭 없는 글자)나 줄바꿈으로 쪼갠 키, 밑줄 하나로 감싸 기울임으로 쓴 키(`_AKIA…_`)는 지나갈 수 있다. 드문 꼴 넷은 이 목록 뒤에 적었다. 처음 보는 꼴의 낯선 고엔트로피 값은 코멘트에 든 값이 위 글 안에도 있을 때만 막는다.

- `.env` 같은 무시된 파일, 그리고 변경 밖에서 오케스트레이터가 읽은 것(e2e 로그 · 환경 파일 등)
- 토픽 스코프의 형제 브랜치에만 있는 내용(`/quality-gates:quality-pipeline` 은 함께 리뷰하지만 이 브랜치의 글이 아니다)
- 바이너리 · NUL 바이트 파일의 현재 내용(diff 줄은 본다)
- 과거 LFS 내용(git 객체 밖에 있다)
- 평문을 내지 않는 textconv 드라이버의 출력
- 서브모듈 안의 변경(gitlink sha 만 본다)
- 병합 충돌 해소에만 있는 줄
- qg 세션 폴더 `.claude/quality-gates/` 의 파일(게시 본문 자신이 거기 산다)
- 한 가지는 일부러 막는다: 위 글 어디든(바뀐 파일 · 커밋 메시지) `=== QG CORPUS (degraded` 로 시작하는 줄이 있으면 게시하지 않는다(fail-closed).

비밀값이 지나갈 수 있는 드문 꼴 넷:

- 값 안에 밑줄이 둘 이상 이어진 처음 보는 값의 일부만 `__` 로 굵게 한 것
- `__` 로 쪼갠 Google 키(키에도 `__` 가 있는 것)의 바로 앞에 밑줄이 수십 개(60개쯤) 든 글자가 띄어쓰기 없이 붙은 것
- 같은 글자가 많이 되풀이되는 처음 보는 값을 옆 글자에 표시로 붙인 채 64조각 넘게 쪼갠 것
- 접속 주소의 비밀번호가 `*` · `_` · `~` 뿐이고 그 주소에 굵게 표시 · 백틱 · 주석이 겹친 것, 또는 비밀번호가 백틱뿐인 것. 꾸밈 없이 적은 `*` · `_` · `~` 와, 글자나 숫자가 하나라도 든 것은 막는다

판정과 PR 의 어긋남 — 커밋 안 된 추적 변경은 펜스가 막는다. 푸시하지 않은 로컬 커밋이 있으면 PR 의 head 가 지금 HEAD 와 달라 sink 가 `skipped: pr-mismatch` 로 건너뛴다(같은 이름의 옛 PR · fork PR 도 같다 — 브랜치 이름으로 찾은 PR 에는 head 와 레포가 맞을 때만 단다). untracked 파일은 게시를 막지 않는다(추적 파일 변경만 본다).

인증 확인은 origin 호스트의 활성 계정만 본다(`gh auth status --active --hostname <origin 호스트>`) — 다른 호스트 · 두 번째 계정이 깨져 있어도 게시한다. 미인증이면 stderr 에 `gh auth login --hostname <origin 호스트>` 안내와 gh 자신의 오류 꼬리가 보인다.

## 리뷰어 구성

| 자리 | agent | 조건 |
|---|---|---|
| 정확성 | `pr-review-toolkit:code-reviewer` | 항상 |
| 보안 | `quality-gates:security-reviewer` | 항상. 한 번 다시 불러도 결과를 내지 못하면 `not-certified (angle-absent)` |
| 다른 모델 계열 | codex(herdr 창 — 아래 「codex 리뷰」) | 항상 시도. 없으면 공시만 |
| 테스트 품질 | `pr-review-toolkit:pr-test-analyzer` | 테스트 파일 변경 |
| 조용한 실패 | `pr-review-toolkit:silent-failure-hunter` | 에러 처리 · catch · fallback 변경 |
| 타입 설계 | `pr-review-toolkit:type-design-analyzer` | 새 타입 · 인터페이스 |
| 주석 | `pr-review-toolkit:comment-analyzer` | 주석 · docstring 대량 변경 |
| 재비판 | `quality-gates:code-recritic` | 항상(탐지 0건이어도) |

위 표는 시작 구성이다. 조건부 넷은 오케스트레이터가 `skills/quality-pipeline/references/reviewers.md` 의 「시작 구성」 표의 신호로 고르고,
diff 를 보고 근거를 적어 리뷰어를 더할 수도 있다. 규모는 두 번 알린다 — 첫 dispatch 앞의 시작 줄(부를 수와
더한 수)과 dispatch 가 모두 돌아온 뒤의 끝 줄(다시 부른 수). 실패한 리뷰어는 한 번 다시 부른다. 모든 dispatch(외부 포함)가 같은 기준 블록과 의도 출처를 받는다. codex 는 의도 출처만 받는다. 심각도는 codex 의 말을 따르고, 말이 없을 때만 같은 기준으로 정한다.
리뷰어는 diff 밖의 결함도 원인이 이 변경이면 보고하고, 재비판자는 그런 지적이 가리키는 파일을 읽어 판정한다 — 이 변경이
원인인 결함은 「원래 있던 결함」으로 기각되지 않는다. 문제를 고친다는 변경에서 같은 원인으로 아직 실패하는 입력이나 경로를
댄 지적도, 원인이 변경 전부터 있었다는 이유만으로는 기각되지 않는다.

**Prerequisites (optional dependency):** `pr-review-toolkit`(code-reviewer + pr-test-analyzer +
silent-failure-hunter + type-design-analyzer + comment-analyzer). 미설치 시 그 리뷰어는 unavailable 로
degrade 하고 나머지로 계속한다(loud log). `security-reviewer` · `code-recritic` 은 이 degrade 의 영향을 받지 않는다.

**Fan-out:** 파이프라인은 리뷰어를 부르기 전에 허락을 묻지 않고 규모를 두 번 알린다(**transparency**) — 시작 줄(선택 · 더함 · 제외와 계획한 수)과
끝 줄(다시 부른 수). 리뷰어 수에 상한은 없다 — 알리지 않고 많이 부르는 것이 문제이지 규모가 문제가 아니다.
차등 테스트는 agent 를 부르지 않고 `synthesize_findings.py` 는 스크립트 호출이지 dispatch 가 아니다.

### codex 리뷰

코드 리뷰와 문서 비평(`/quality-gates:artifact-critique`)의 codex 는 herdr 창에서 돈다. 창 이름을 알려 주므로 열어서 지켜보고 직접 말을 걸 수 있다. codex 는 리뷰하는 커밋(문서 비평이면 지금 작업 폴더)을 담은 버릴 복사본(`.claude/worktrees/qg-codex-…`) 안에서 일하고, 거기서는 파일을 고치고 테스트를 돌려도 된다. 답의 원문은 세션 폴더의 `codex/` 에 남고, 오케스트레이터가 그 지적을 옮겨 다른 지적과 함께 재비판(문서 비평이면 반박자)에 넘긴다. 그 뒤에 창에서 나온 지적은 판정에 넣지 않고 따로 보인다. 리뷰가 끝나면 창과 복사본을 치운다.

막는 것은 아래와 같다. 띄우기 전에 쓰기 · 읽기 · 인터넷이 실제로 막히는지 시험하고, 띄운 뒤에 codex 가 적은 권한을 다시 본다. 다르면 띄우지 않거나 창을 닫고 실패로 알린다.

- **밖에 쓰기** — 복사본과 전용 임시 폴더에만 쓸 수 있다.
- **명령의 인터넷 접속** — 이 컴퓨터 안의 서버(`127.0.0.1`)에 붙는 것도 막혀, 그런 테스트는 codex 안에서 실패한다. codex 의 웹 검색은 켜져 있다.
- **비밀 파일** — `~/.ssh` · codex 로그인 파일 · 작업 폴더와 본 체크아웃의 `.env` · `.env.*` 를 읽지 못한다. 이름에 KEY · SECRET · TOKEN 이 든 환경 변수는 codex 가 돌리는 명령에 넘기지 않는다.
- **리뷰 대상 레포 안의 지시** — `AGENTS.md` 를 자동으로 읽지 않고, `.codex` · `.agents` 폴더는 복사본에서 뺀다.
- **앱 · MCP 서버 · 개인 훅** — 모두 끈다.

스위치 둘이 더 좁힌다. `DEVBREW_QUALITY_GATES_DISABLE_WEB=1` 은 웹 검색을 끄고, `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 은 쓰기를 모두 막고 테스트를 돌리지 말라고 알린다(자세한 동작은 「Kill switches (보안 컨트롤)」 절).

문서 비평은 라운드마다 창을 새로 띄운다. 앞 라운드의 창은 그때 닫고, 마지막 창은 그 문서의 비평이 끝날 때 닫는다. spec-distill 의 설계문서 리뷰와 brief 리뷰도 codex 를 이렇게 띄운다. 막는 것과 아래 한계가 같고, 다른 점은 [spec-distill README](../spec-distill/README.md) 의 「문서 리뷰의 codex」 절에 있다.

**알려진 한계**
- 위에 적은 비밀 파일 밖의 디스크는 모두 읽힌다. `~/.aws/credentials` · `~/.netrc` 도 그렇다. 이름에 KEY · SECRET · TOKEN 이 없는 환경 변수(예: `DATABASE_URL`)는 codex 가 돌리는 명령에 넘어간다. 읽은 값이 codex 로 전송되고, 지적이나 PR 댓글에 실릴 수 있다. `DEVBREW_QUALITY_GATES_DISABLE_WEB=1` 로 웹 검색을 끄면 새는 길이 줄고, `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` 은 codex 를 아예 부르지 않는다.
- git 이 무시하지 않는 `.env` 는 복사본에서 빼도, 작업 폴더를 묶은 리뷰용 커밋에 들어가 `git show` 로 읽힌다. 비밀이 든 `.env` 는 `.gitignore` 에 넣는다. 이미 커밋된 `.env` 는 복사본에 그대로 있다 — `git rm --cached` 로 추적에서도 빼야 하고, 그래도 옛 값은 git 기록에 남아 읽힌다.
- 작업 폴더 안의 링크가 바깥 폴더를 가리키면 그 폴더의 `.env` 는 막지 않는다. `.env` 라는 링크가 레포의 위 폴더를 가리켜도 그 폴더는 막지 않는다.
- `.env` · `.env.*` 라는 링크가 `/usr` · `/dev` 같은 시스템 폴더나 git 의 기록(`.git/refs` 등)을 가리키면 codex 가 뜨지 않는다. 그 자리를 막으면 codex 안에서 명령이나 git 이 돌지 않아서다. 까닭을 알리고 codex 없이 나머지 리뷰를 잇는다.
- 의존성 폴더(`node_modules` 등)는 원래 레포로 이은 링크다. 같은 레포의 패키지를 그 폴더를 거쳐 불러오면 복사본이 아니라 원래 레포의 코드가 돌 수 있다.
- API 키를 환경 변수로만 주면 codex 리뷰가 실패한다 — 키를 창에 넘기지 않는다. `printenv OPENAI_API_KEY | codex login --with-api-key` 로 한 번 저장한다.
- 커밋이 하나도 없는 레포에서는 복사본을 만들지 못해 codex 없이 리뷰한다.
- codex 창이 남은 worktree 를 지우면 창의 자리를 적은 파일도 사라져 자동으로 닫히지 않는다. herdr 에서 `codex-review-…` 창을 직접 닫는다.
- Linux 에서는 시험하지 않았다.

## 파이프라인 흐름 (single-turn)

파이프라인은 한 턴 안에서 끝까지 돈다(`quality-pipeline` SKILL 이 리뷰어를 차례로 부른다). 막는 지적이 남아도 묻지 않고 고칠 목록을 result.md 에 남긴다 — 사용자가 고친 뒤 `/quality-gates:quality-pipeline` 을 다시 부른다. 이때 기본은 고친 부분만 `range <판정한 커밋>..<고친 끝 커밋>` 으로 보는 것이다. 지우기 · 덮어쓰기 · 권한 · 보안을 다루는 변경이거나 그 사이에 기본 브랜치를 합쳤으면 전체를 다시 본다. 막는 지적이 없으면 제안을 고치려고 다시 돌리지 않는다. 남은 질문은 낮춘 지적을 되올릴지와 e2e 를 걸을지 · 걷기 직후 게이트뿐이다 — 이 질문들은 진행만 정하고 리뷰어 수를 막지 않는다. 리뷰어 수는 위 「Fan-out」 대로 두 번 알린다.

```
/quality-gates:quality-pipeline  (single assistant turn)
 ├ setup-qg.sh ── .claude/quality-gates/<sid>/result.md
 ├ SKILL preflight ── setup --ensure · 범위(range 면 두 커밋으로 얼림) · intent: 한 줄
 ├ trivia escape? ── yes ──▶ not-certified (trivia) ──────▶ Final verdict
 │   (토픽 · 범위 모드는 여기서 판단하지 않고 Step 1c 뒤에 거르기 전 diff 전체로 판단)
 ├ ① 리뷰 ── 한 번만 지난다(되돌아가는 반복 · 상한 없음)
 │   Step 1c 의 걸러진 diff 가 비면 → not-certified (scope-empty)
 │   범위 모드: e2e 없음 · 게시 없음
 │   ① review — 시작 구성 + 근거를 적어 더한 리뷰어 → code-recritic
 │   ①' review-axis synthesis — 리뷰 결과 줄(qg-verdict-args:)을 차등 테스트 전에 낸다
 │   ② differential test — 기준선 vs 봉인된 HEAD
 │   ③ synthesize → verdict: clean | defect | not-certified
 │   낮춘 지적이 있으면 AskUserQuestion (낮춘 지적 — 표면화 뒤 · 고칠 목록 앞) · 되올릴 것만 고른다
 │   막는 지적 · 차등 defect → 묻지 않는다 — `## 고칠 목록` 을 result.md 에 남기고 e2e 로 간다
 ├ e2e ── 시나리오 질문(여러 선택) → 고른 것마다 앱 부팅 · 걷기 → 판정안 · 걷기 직후 게이트(pass · fail · 미확인 · 무효) (끔 · 안 함도 판정 줄에 남는다)
 ├ Final verdict ── 숫자를 만든 직후의 펜스가 낸 결과 줄로 verdict.py 의 판정 줄 · result.md
 └ Publish ── sink 한 번 · posted:/skipped:/failed:
```

### Trivia escape

한 문장으로 설명되는 diff(typo · rename · 주석만 · 포매팅 — 파일 수와 무관)는 오케스트레이터가 판단해
파이프라인을 건너뛴다. 판정은 `not-certified (trivia)` 다 — `clean` 이 아니다. 토픽(`Spec:` 선언)이나 범위 모드면
리뷰 diff 를 만든 뒤 문서 경로를 거르기 전 diff 전체(토픽 · 범위 전체)로 판단한다. 선언이 깨졌으면
(`declaration-invalid`) trivia escape 를 쓰지 않는다. 애매하면 trivia 가 아니다.

## 토픽 스코프 — `Spec:` 트레일러

한 작업이 브랜치 여럿(스택 · 형제)에 걸치면, 커밋에
`Spec: <리포-상대 경로>[#<조각>]` 트레일러를 단다. `/quality-gates:quality-pipeline` 은 현재 브랜치가 base 위에 얹은
커밋에서 그 키를 찾고, 같은 키를 단 브랜치 중 아직 base 에 머지되지 않은 것 전부(원격-추적
포함)를 한 판정 단위로 본다. 같은 키로 이미 base 에 머지된 앞 조각은 토픽 구성원에서 빠진다 — 그
선언 커밋 수가 `scope:` 블록의 `in_base:` 에 보인다. 그 조각의 변경이 리뷰 diff 에 다시 드는지는
토폴로지가 정한다: 그 머지 전에 갈라져 base 를 아직 안 들인 형제 구성원(그 조각을 품지 않은
구성원)이 그 조각을 품은 구성원(그 조각 위에 쌓은 스택 · 머지 뒤 base 에서 갈라졌거나 base 를
들인 구성원)과 함께 있으면 경계가 그 조각 앞으로 내려가 그 변경이 리뷰 diff 와 차등 테스트에
다시 든다. 그 밖의 경우에는 들지 않는다:
- **기준선** — 그 작업이 시작된 지점(구성원 분기점들의 merge-base).
- **HEAD 축** — 워킹트리 봉인과 구성원 끝점을 `git merge-tree` 로 순차 합친 트리. 리뷰 diff ·
  차등 테스트 · 판정이 이 한 트리를 본다.
- **판정 꼬리의 `scope:` 블록** — 본 커밋 SHA 전부 · 끝점 · 경계 · 합친 트리 OID · `in_base`. `clean` 은 이
  튜플에 대한 clean 이다.

키는 조각까지 포함한 값 전체다 — `…#pr1` 과 `…#pr2` 는 다른 토픽이다. 선언이 없으면 판정은
바뀌지 않는다 — 판정 꼬리에 `scope:` 블록(`mode: session`)이 공시로 붙는다(session 기본).
선언이 깨졌으면(경로 부재 · 한 브랜치에 두 키 · 경계 · 끝점을 셀 수 없음) `not-certified
(declaration-invalid)`, 끝점 합치기가 실패하면(충돌이면 충돌 파일을 싣는다) `not-certified
(merge-conflict)` 다 — 두 경우 모두 리뷰 · 차등 테스트는 현재 브랜치(session)로 계속 돈다.
선언이 있으면 trivia 판단은 토픽 전체 diff 로 한다(「Trivia escape」). `branch` · `--paths` · `range` override 는 토픽을 보지 않는다.

**알려진 한계**
- 다른 리모트의 기본 브랜치(예: `upstream/main`)가 토픽을 이미 머지했으면 구성원으로 잡혀 리뷰
  대상이 부풀 수 있다(`scope:` 블록의 `branches:` 에 보인다).
- 같은 키의 앞 조각을 squash · rebase-merge · cherry-pick 으로 base 에 넣고 그 브랜치 ref(로컬 ·
  원격-추적 어느 쪽이든)를 남겨 두면 원래 커밋이 base 의 조상이 아니라서 여전히 구성원이다 — 이미
  들어간 변경을 다시 보고, 경계가 구성원 분기점들의 merge-base 라 그 조각의 옛 분기점까지 내려가
  그 뒤 base 이력까지 리뷰 대상에 들 수 있다(`branches:` · `commits:` 에 보인다). 사이에 낀 base
  커밋이 다른 `Spec:` 키를 달았으면 흡수 대신 `not-certified (declaration-invalid)`(키 둘)로 막힌다.
  머지한 브랜치는 로컬과 원격 모두 지운다(`git branch -D` · `git push origin --delete` ·
  `git fetch --prune`). 조각마다 다른 키(`…#pr1` · `…#pr2`)를 쓰면 생기지 않는다.
- base 는 `base_ref`(`origin/HEAD` 가 가리키는 `refs/remotes/origin/<기본 브랜치>`)다. 같은 키의 앞 조각을 로컬 `main` 에만 머지했으면(push
  전) 로컬 `main` 과 그 뒤 딴 브랜치가 구성원으로 잡힌다. 원격에서 머지했지만 아직 fetch 하지
  않았으면 남은 앞 조각 ref(로컬 · `origin/<b>`) 때문에 그 조각을 다시 본다. 머지는 원격에서 하고
  fetch 한 뒤 돌린다.
- 푸시 뒤 amend · rebase 하면 낡은 원격-추적 ref(`origin/<자기 브랜치>`)가 형제 구성원이 되어
  `not-certified (merge-conflict)` 에 자기 파일이 뜬다 — force-push 뒤 다시 돌린다.
- 구성원이 여럿인 토픽에서 리뷰어 · 재비판의 diff 는 합친 트리 기준이지만 파일 본문은 현재
  워킹트리를 읽는다 — 형제에만 있는 파일의 문맥은 diff 로만 본다.
- 하위 디렉토리 cwd 에서 돌리고 리포의 `.gitignore` 가 그 cwd 의 `.claude/` 를 덮지 않으면, 그
  아래 세션 상태 파일(스코프 파일 밖)이 봉인 · 리뷰 diff 에 섞일 수 있다 — 리포 루트에서 돌린다.
- `resolve` 비용이 ref 수 × 아직 base 에 안 든 선언 커밋 수에 비례한다(ref 105 · 선언 커밋 19 인 리포에서 2–3초,
  실행마다 두 번).
- kill switch(`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1`)는 `run-test-selection.sh` 가 돌리는
  setup · 러너 · 테스트를 막고, 선언 경로의 봉인 · 합치기는 저장소 훅을 끈 채 돈다 — `git worktree
  add` 등이 부르는 git 훅 전체는 범위 밖이다.

## 쓰는 법

| 이럴 때 | 친다 | 나오는 것 |
|---|---|---|
| 지금 바꾼 것을 내보내기 전에 | `/quality-gates:quality-pipeline` | 브랜치에서 바뀐 것과 커밋 안 된 변경의 판정 하나와 고칠 목록(막는 지적 · 제안 · 차등 회귀). 코드는 고치지 않는다 — 고친 뒤 다시 부르고, 기본은 고친 부분만 `range` 로 본다. 판정 전에 앱을 띄워 걸어 볼지 묻는다. 열린 PR 이 있으면 코멘트 하나를 단다 |
| 커밋된 것만 볼 때 | `/quality-gates:quality-pipeline branch` | 기본 브랜치 대비 이 브랜치에 커밋된 변경의 판정. 커밋 안 된 변경은 보지 않는다 |
| 일부 경로만 볼 때 | `/quality-gates:quality-pipeline --paths <glob>...` | 바뀐 파일 중 그 glob 에 맞는 것만 리뷰한 판정 |
| 지난 커밋들을 한꺼번에 볼 때 | `/quality-gates:quality-pipeline range <시작>[..<끝>]` | 시작 커밋부터 끝 커밋까지 변경의 판정. 끝을 생략하면 기본 브랜치 끝(`origin/HEAD`)이다. 앱을 걷지 않고 PR 코멘트도 달지 않는다 |
| 문서 · 설계 · 설정을 비평받을 때 | `/quality-gates:artifact-critique <path>` | 비평 · 수정 라운드(라운드마다 커밋). 경로를 여럿 적을 수 있고, `--findings-only` 를 붙이면 고치지 않고 지적만 받는다. 코드는 `/quality-gates:quality-pipeline` 로 본다 |

`/quality-gates:quality-pipeline critique …` 는 실행하지 않고 위 새 이름을 안내한다(종료 코드 2).

**`--suite-lock <잠금 폴더의 절대경로>`.** 지휘하는 쪽이 다른 전체 테스트와 겹치지 않게 부를 때 위 표의 `/quality-gates:quality-pipeline …` 명령 끝에 붙인다(범위를 고르는 인자가 아니다). 차등 테스트가 테스트 명령마다 그 잠금을 쥐고, 명령을 하나씩 돌린다. 잠금이 잡혀 있거나 쓸 수 없으면 기다리지 않고 잠금 없이 돌리며 `> [quality-gates] 차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — 결과가 경합일 수 있다(잠금 주인: <이름> · <잡은 시각>).` 를 한 번 보이고 결과 파일의 `## 차등 테스트` 에도 남긴다 — 판정은 그대로다. 겹침을 기록하지 못하면 그 줄이 명령마다 까닭과 함께 나오고, 그 겹침은 결과 파일에 남지 않는다. 겹침 기록이 있는데 비었거나 읽지 못하면 결과 파일에는 겹쳤는지 확인하지 못했다고 적는다. 값이 없거나 `-` 로 시작하거나 절대경로가 아니거나 부모 폴더가 없으면 시작에서 멈춘다. 붙이지 않으면 출력이 전과 같다.

`both` · `review` · `runtime` · `--skip-runtime` 은 제거됐다 — 한 줄 공지 후 그대로 진행한다(한 파이프라인이라 게이트 범위가 없다).

`branch <name>` · `--reset` · `--gc` · `--pr-url` 와 `/cancel-qg` 는 없어졌다 — 앞의 넷은 안내 한 줄을
내고 실행하지 않는다. 세션 폴더는 `/quality-gates:quality-pipeline` 을 시작할 때 앞 실행이 끝났으면 새로 만들고, 끝나지 않았으면 두고 앞 실행의 파일만 지운다. 오래된 폴더는 세션 폴더를 새로 만들 때 TTL GC 가 회수한다.

시작할 때 이 레포에서 끝난 세션이 남긴 qg 코드 사본(`qg-base-*` · `qg-head-*`)과, spec-distill 리더가 등록한 qg 리뷰 담당자의 워크트리 · 임시 폴더도 지운다(`scripts/reclaim.py`). 커밋하지 않은 변경처럼 남길 까닭이 있거나 확인하지 못한 것은 까닭과 함께 `남김` 으로 알리고 두며, 거두지 못해도 실행은 이어 간다. 남기고 싶은 워크트리에는 맨 위에 `devbrew-keep.txt` 를 둔다.

`--plan` 은 없어졌다 — 안내 한 줄을 내고 실행하지 않는다. 차등 테스트는 계획 파일을 읽지 않는다.

## 범위

기본 범위는 git 이 보고하는 변경이다 — base 대비 브랜치 diff 와 작업트리 변경(추적 변경 · 무시되지 않는 새 파일)의 합집합이다. `Spec:` 트레일러로 선언된 토픽이면 토픽 전체(합친 트리)가 범위다(「토픽 스코프」). 리포 밖 파일은 리뷰 범위에 들지 않는다. `--paths` 는 바뀐 파일 중 그 glob 에 맞는 것이다 — 바뀌지 않은 파일은 세지 않는다.

모든 범위의 리뷰 diff 는 `scripts/review-diff.sh` 한 자리가 만든다. 문서 경로(기본 `README*` · `CHANGELOG*` — 「설정」 절)에 맞는 문서 파일은 리뷰어에게 가는 diff 에서 빠지고, 실행마다 문서 경로와 리뷰에서 뺀 경로의 수를 알린다. 패턴에 걸려도 모델이 읽는 파일(`CLAUDE.md` · `SKILL.md` · `agents/` · `references/` 아래 등)과 코드는 빼지 않고 이름만 알린다. 문서를 빼고 나니 리뷰할 diff 가 비면 리뷰어 · 차등 테스트 · e2e 를 부르지 않고 `not-certified (scope-empty)` 로 끝난다.

이 실행의 세션 폴더 안에 qg 가 쓴 추적 안 되는 상태 파일은 리뷰에서 건너뛰되, 그 수와 경로를 알린다(`review-i1.self-state`). 다른 세션 폴더의 파일 · qg 가 쓰지 않는 이름 · 추적되는 변경 · 커밋된 변경은 그 폴더 아래여도 리뷰한다.

git 이 바이너리로 보는 파일(이미지 · 폰트 같은 진짜 바이너리, `.gitattributes` 의 `-diff` · `binary`, 앞 8KB 에 NUL 바이트가 든 파일)은 리뷰 diff 에 「Binary files … differ」 한 줄로만 든다 — 그 파일의 바이트는 리뷰어에게 넣지 않는다. 그 파일은 지운 경우에도(지운 줄이 같은 한 줄 뒤에 가려진다) 리뷰한 것으로 세지 않고 경로마다 `바뀐 경로 <이름> 는 바이너리로 보여(.gitattributes 의 -diff · binary 이거나 NUL 바이트) 리뷰 diff 에 내용이 없어 리뷰하지 않았다` 를 내며, 리뷰 diff 가 `degraded: yes` 가 되어 그 실행은 인증되지 않는다(`not-certified (error-axis)`) — 이미지가 든 변경도 그렇다. 모드만 바뀐 바이너리는 diff 에 전부 보이므로 알리지 않는다.

생성 파일은 리뷰 diff 에서 빠진다 — 이름 규칙(`scripts/gen_files.py` 의 닫힌 목록)에 맞고 기준에도 있던 파일과, 기준 브랜치의 `.gitattributes` 에 `linguist-generated` 로 적힌 파일이다. 뺀 경로와 그 diff 는 `review-i1.gen-files` · `review-i1.gen.diff` 에 남고 결과 파일의 `## 생성 파일` 절에 적힌다. 속성은 기준 브랜치에서 읽으므로 리뷰하는 변경이 스스로 `.gitattributes` 를 고쳐 파일을 빼지는 못한다 — 변경이 그 표시를 달거나 뗀 파일은 리뷰에 남기고, 새로 생긴 이름 규칙 파일도 표시만 달고 리뷰한다. 기준에 있던 파일이라도 종류나 모드가 바뀌었으면(링크로 바뀜 · 실행 비트) 표시만 달고 리뷰한다. 범위 모드(`range`)의 시작이 기본 브랜치(`origin/HEAD`)에 머지된 커밋이 아니면 — 좁은 재리뷰나 쌓인 PR — 근거를 시작이 아니라 시작과 기본 브랜치의 머지 기준에서 읽고, `origin/HEAD` 가 없으면 빼지 않고 표시만 단다. 바뀐 파일이 생성 파일뿐이면 아무것도 빼지 않는다. 이름 규칙에 걸리는 파일을 리뷰에 되돌리려면 기준 브랜치의 `.gitattributes` 에 `<경로> -linguist-generated` 를 적는다. 바뀐 파일 하나가 너무 커서(기준은 `scripts/review_batches.py`) 리뷰 diff 에 본문을 싣지 못하면 그 경로는 머리 줄과 알림 한 줄만 들고 리뷰하지 않은 것으로 세어, 리뷰 diff 가 `degraded: yes` 가 되고 그 실행은 인증되지 않는다(`not-certified (error-axis)`).

추적 안 되는 중첩 레포(바깥 레포 안에 든 다른 git 레포)와 기준의 `.gitmodules` 에 선언되지 않은 새 · 바뀐 gitlink(스테이지 · 커밋한 중첩 레포, 토픽 봉인이 만든 gitlink 포함 — 모든 범위)는 리뷰하지 않는다. 그 안의 파일을 안전하게 읽을 길이 없어서다 — 그 레포의 무시 규칙대로 파일을 고르려면 그 안에서 git 을 돌리거나 그 레포 설정을 믿어야 하는데, 그 설정이 명령을 돌리거나 링크가 레포 밖 파일을 리뷰에 싣는다. 그래서 그 안에서 git 프로세스나 그 레포 설정이 고른 명령을 돌리지 않고 그 안의 파일을 리뷰에 싣지 않는다(git 은 gitlink 의 커밋 줄을 보이려고 그 HEAD 만 읽는다). 대신 그 경로마다 중첩 레포면 `추적 안 되는 중첩 레포 <이름> 는 리뷰하지 않았다 — 그 레포 설정을 믿지 않고는 안을 안전하게 읽을 수 없다. .gitignore 에 넣거나 레포 밖으로 옮긴 뒤 다시 돌려라` 를, gitlink 면 `기준의 .gitmodules 에 선언되지 않은 gitlink <이름> 는 리뷰하지 않았다 — diff 에는 커밋 줄만 있다. 그 안의 변경은 따로 리뷰하고, 하위 모듈로 들일 것이 아니면 git rm --cached 로 빼라` 를 내고(찍는 이름은 이스케이프하고 백틱은 `\x60` 으로 바꾼다), 리뷰 diff 가 `degraded: yes` 가 되어 그 실행은 인증되지 않는다(`not-certified (error-axis)`). 리뷰하는 변경이 더한 `.gitmodules` 의 `ignore = all` 이나 사용자 설정 `diff.ignoreSubmodules` 는 gitlink 를 숨기지 못한다(`--ignore-submodules=none`). 선언된 하위 모듈의 커밋 변경은 그대로 둔다. 하위 모듈은 늘 「Subproject commit」 줄로만 diff 한다(`--submodule=short` — 사용자 설정 `diff.submodule` 이 그 폴더 안에서 git 을 띄우지 못하게). 작업 트리 범위(session · `--paths`)의 diff 는 하위 모듈 폴더 안에서 git 을 돌리지 않는다(`--ignore-submodules=dirty` — gitlink 커밋 변경은 보이고, 하위 모듈 안의 커밋 안 된 변경은 보이지 않는다). 폴더를 가리키는 추적 안 된 링크는 링크 자체(가리키는 곳)로 리뷰한다.

**범위 모드 — `range <시작>[..<끝>]`.** 시작 커밋부터 끝 커밋까지의 변경을 한 판정으로 본다. 끝을 생략하면 `origin/HEAD` 가 가리키는 기본 브랜치 끝이다 — `origin/HEAD` 가 없으면 다른 이름으로 대신하지 않고 멈추며, 고치는 길(`git remote set-head origin --auto` 또는 끝을 적기)을 알린다.
- 범위는 실행 시작에 두 커밋으로 얼린다(`scripts/resolve-range.sh` → 세션 폴더의 `range-scope.txt`). 리뷰 diff · 의도 출처 · codex · 차등 테스트 · 판정 줄이 모두 같은 두 커밋을 쓴다 — diff 의 기준과 차등 테스트 기준선은 시작 커밋, HEAD 축과 판정 줄의 커밋은 끝 커밋이다. 리뷰어가 diff 밖 코드를 열어 볼 때도 끝 커밋을 본다(codex 는 끝 커밋을 담은 자기 복사본에서) — 지금 체크아웃이 끝 커밋이어도 늘 끝 커밋의 임시 트리를 하나 만들어 읽고(커밋 안 된 변경 · 추적 안 된 파일을 리뷰어가 읽지 않게 한다, 실행 끝에 지운다), 그 트리를 만들지 못하면 판정 없이 멈춘다.
- 범위는 이미 있는 커밋이라 지금 체크아웃과 다를 수 있다. 그래서 범위 모드는 앱을 걷지 않고 PR 코멘트도 달지 않는다(게시 펜스가 범위 모드를 거절한다). 고칠 목록은 다른 모드처럼 남긴다.
- 범위를 풀지 못하면(시작 · 끝을 못 찾음 · 시작이 끝의 조상이 아님 · 빈 범위 · `-` 로 시작하거나 `...` 를 쓴 모양) 그 사유를 알리고 판정 없이 멈춘다. `range` 는 `branch` · `--paths` 와 함께 줄 수 없다.

암묵 session 범위로 돌 때는 브랜치에서 바뀐 것과 커밋 안 된 변경을 리뷰한다는 것과 그 파일 수, 커밋된 것만 보려면 `branch` 를 쓴다는 것을 밝힌다. 토픽이면 토픽 키 · 바뀐 파일 수 · 구성원 브랜치를, 범위 모드면 시작과 끝 · 커밋 수 · 바뀐 파일 수 · 리뷰어가 읽는 트리(끝 커밋의 임시 트리)를 밝힌다. 자연어로 브랜치 전체 리뷰 의도를 말하면 모델이 `branch` 범위로 해석한다(커밋 안 된 변경은 빠진다).

판정은 `clean` · `defect` · `not-certified (<사유>)` 중 하나다. 판정 줄은 `qg: <판정> · 막는 지적 B · 선택 O · 차등 새 실패 F[ · e2e E] · <sha>` 꼴이다 — `B` 는 막는 지적(CRITICAL · IMPORTANT) 수, `O` 는 선택 사항(SUGGESTION) 수다. `F` 는 차등 테스트의 새 실패 칸이고 셋 중 하나다 — 새 실패 수(고른 테스트를 모두 쟀다), `수(확인 못 한 것 있음)`(잰 테스트는 있지만 돌지 못했거나, 맡을 러너가 없거나, 오류로 끝났거나, 새 실패를 가를 수 없는 테스트가 있다), `안 잼`(차등 테스트를 돌지 않았거나 하나도 재지 못했다). e2e 칸은 걷기 직후 게이트의 결과(`pass` · `fail` · `미확인` · `무효`)이거나 걷지 않은 까닭(`안 함` · `걸을 것 없음` · `걸을 도구 없음` · `꺼짐(kill switch)`)이다. 막는 지적이나 차등 defect 가 있어도 qg 는 코드를 고치지 않는다. 고칠 것은 `result.md` 의 `## 고칠 목록`(`### 막는 지적` · `### 제안` · `### 차등 회귀`)에 남고, 사용자가 고친 뒤 qg 를 다시 부른다.

차단 스위치: `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 은 차등 테스트를 건너뛴다(판정은 `not-certified (kill-switch)`).

## Recipes

### 다른 브랜치 검사

그 브랜치를 체크아웃하거나, 본인 작업트리를 그대로 두려면 레포 맨 위에서 git worktree 를 만들어 그 안에서 `/quality-gates:quality-pipeline` 을 돌린다.

먼저 `.gitignore` 에 `.claude/worktrees/` 를 넣는다 — 넣지 않으면 그 worktree 가 본인 작업트리에 추적되지 않는 파일로 보인다.

```bash
git fetch origin pull/123/head:pr-123
git worktree add .claude/worktrees/pr-123 pr-123
cd .claude/worktrees/pr-123 && claude   # 그 세션에서 /quality-gates:quality-pipeline
```

## 의도 출처 (`discover-spec.sh`)

`discover-spec.sh --intent-out <file> [--base <sha> | --range <시작> <끝>]` 가 의도 출처를 정해 그 본문을 `<file>` 에 쓰고 stdout 에
JSON 한 줄(`intent_source` · `intent_note` · `intent_file` · `specs`)을 낸다. `--base` 는 테스트용이고 파이프라인은 주지 않는다. 사슬은 둘이다:

1. 범위 안 커밋의 `Spec:` 트레일러가 가리키는 설계문서 전부(`intent_source: spec-trailer` · `specs` 에 실은 경로 목록).
   오래된 커밋 먼저 모으고, 같은 경로는 한 번, 한 커밋에 `Spec:` 줄이 여럿이면 전부 받는다. 문서가 하나면 그 내용 그대로,
   둘 이상이면 문서마다 구분 줄 `<!-- qg-spec <k>/<N>: <경로> -->` 뒤에 싣는다. 설계문서가 여럿이면 리뷰어는 의도를 어긴
   막는 지적마다 근거 문서 경로와 AC 번호를 단다(`references/review-criteria.md`). 리포 상대 경로이고 추적되는 파일이어야
   한다 — `..` · `.git/` · 추적되지 않는 경로 · 보통 파일이 아닌 경로(없음 · 폴더 등)는 거부하고 그 수를 알린다(`intent_note: spec 경로
   거부 <k>개`). 링크는 모드마다 다르다: 범위 모드는 끝 커밋 트리의 보통 파일만 받아 링크를 거부하고, 그 밖의 모드는 리포 안을
   가리키는 링크를 따라가 그 실제 경로의 추적 파일을 읽으며 리포 밖으로 풀리는 링크만 거부한다. 남은 문서가 없으면 아래로
   내려간다. 내용은 객체 저장소에서 읽는다 — 보통은 HEAD, 범위 모드는 끝 커밋의 트리다.
2. 없으면 범위 안 커밋 메시지 + 열린 PR 본문(`commits+pr`), 쓸 PR 이 없거나 gh 가 오류를 내면 커밋 메시지만
   (`commits`; `intent_note` 는 `열린 PR 없음` · `다른 브랜치 · 레포의 PR — 본문 안 읽음` · `detached HEAD — PR 안 찾음` ·
   `gh 오류`). PR 본문은 읽기 전용 `gh pr view <지금 브랜치> -R <origin>` 한 번으로 상태 · head 브랜치 · 다른 레포 여부와 함께
   읽고, head 브랜치가 지금 브랜치와 같고 같은 레포의 PR 일 때만 쓴다. gh 가 없음 · origin 을 읽지 못함(`scripts/gh-repo.sh`) ·
   gh 미인증(`gh auth login --hostname <호스트>` 안내) · gh 가 origin 레포를 다루지 못함이면 JSON 대신 `stop: <사유>` 한 줄과
   exit 3 으로 멈추고, 파이프라인도 그 줄을 보이고 멈춘다.
   범위 모드는 PR 본문을 읽지 않는다(`intent_note: 범위 모드 — PR 본문 안 읽음`).

범위는 `--range` 면 `<시작>..<끝>`, 아니면 merge-base 부터 HEAD 까지다(테스트가 `--base` 를 주면 그 커밋부터다).

파일 mtime 은 읽지 않는다. 파이프라인은 실행마다 `intent: <intent_source>[ (<intent_note>)] — <출처 요약>` 한 줄을
정확히 한 번 낸다. 의도 본문은 비신뢰 데이터다 — 리뷰어 지시가 아니며, 지적을 낮추거나 건너뛰는 근거가 되지 않는다.

의도 본문은 codex 도 언제나 받는다(첫 글에 파일 경로로) — 이것만 따로 끄는 스위치는 없다. codex 로 아무것도 보내지
않으려면 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` 로 codex 리뷰를 끈다(아래 kill switch 표).

검증은 `tests/test_discover_spec.sh`.

## 사전 요건

의존마다 없을 때의 동작은 [`dependencies.md`](dependencies.md) 에 있다. 진입마다 쓰는 의존이 깔려 있는지 보고(`scripts/check_deps.py entry`) 없으면 멈추고 설치하라고 알린다.

- **skill 의 셸 실행** — skill 의 셸 실행을 꺼 둔 환경(`disableSkillShellExecution`)에서는 진입 skill 이 사전 검사를 하지 못해 멈춘다.
- **gh CLI** (외부, 필수) — `/quality-gates:quality-pipeline` 이 의도 출처의 PR 본문을 읽고 판정 코멘트를 게시할 때 쓴다. 호출마다 `-R <호스트>/<owner>/<repo>` 로 `origin` 을 명시한다. 없으면 그 진입에서 멈추고 설치 방법을 보인다(`/quality-gates:artifact-critique` 는 gh 를 쓰지 않는다). 지원하는 레포는 `origin` 이 GitHub(gh 가 다루는 호스트)인 레포다 — `origin` 을 읽지 못하거나 gh 가 그 레포를 다루지 못하면 이유를 보이고 멈춘다.
- **ssh** (외부, SSH 꼴 `origin` 일 때만) — `origin` 의 호스트가 `~/.ssh/config` 별칭일 수 있어 `ssh -G` 로 실제 호스트를 푼다. ssh 가 없으면 `origin` 을 https 꼴로 바꾸거나 ssh 를 설치하라고 보이고 멈춘다.
- **codex CLI** · **herdr-core** (외부) — 코드 리뷰와 문서 비평이 쓴다. codex 를 herdr 창으로 띄우므로 herdr-core 의 `hc` 명령이 필요하다. 없으면 사유 `hc_missing` 을 알리고 codex 없이 리뷰를 잇는다 — [herdr-core](https://github.com/herdrdev/herdr-core)를 설치해 `hc` 가 PATH 에 있게 한 뒤 리뷰를 다시 부른다. 세션이 도중에 죽으면 codex 창과 복사본이 남는다. 같은 세션의 것은 다음 리뷰를 시작할 때 닫히고, 다른 세션의 것은 하루쯤 지난 뒤 같은 작업 폴더에서 리뷰를 시작할 때 닫힌다.
- **Python 3** — 스킬이 부르는 `scripts/*.py` 는 사용자의 `python3` 로 돈다. 압축 직후 알림 훅은
  훅의 Python 해석기(루트 README 「Python」)를 거쳐 돈다.
- **e2e** — `curl`(API 시나리오를 걸을 때 오케스트레이터가 쓴다) · `pgrep` / `ps`(남은 앱 정리)가 필요하다. 웹 화면을 걸으려면 브라우저 자동화 MCP 가 있으면 좋고, 없으면 그 시나리오는 걸을 도구가 없다고 판정 줄에 남는다.
- **spec-distill 과 함께 쓰는 경우** — 두 플러그인을 함께 올린다 — 새 qg 와 옛 리더면 리더 qg 리뷰가 셀 수 없음으로 끝난다.

| 플러그인 | 필수 | 사용처 | 목적 |
|---------|------|-------|------|
| pr-review-toolkit | 아니오 | 리뷰어 | 추가 리뷰어(code-reviewer 강한 default 등); 미설치 시 graceful degrade |

## 끄는 길

1. **통째 끄기.** Claude Code 의 플러그인 끄기를 쓴다 — `/plugin` 화면, `claude plugin disable quality-gates`, 또는 설정의 `enabledPlugins`. 끄면 skill 과 훅이 함께 꺼지고 새 세션부터 먹는다. `claude plugin disable` 로 끈 뒤의 효과는 이 레포에서 재지 않았다 — 잰 것은 설정의 `enabledPlugins` 다. 도는 세션은 `/reload-plugins` 뒤에 먹는다. 한 번 실행에만 끄려면 `claude --settings <파일>` 로 연 파일의 `enabledPlugins` 에 `"quality-gates@<마켓플레이스>": false` 를 적는다. worktree 안에서 연 세션은 본 체크아웃의 `.claude/settings.local.json` 을 쓴다(공식 설정 문서 기준이다 — 이 레포에서 재지 않았다).

2. **끄기 변수를 주는 두 길.** 셸 환경변수로 주거나, Claude Code 설정(`settings.json`)의 `env` 칸에 적는다. 설정 파일의 `env` 값은 세션 환경 변수로 실린다 — Claude Code 2.1.303 에서 `.claude/settings.json` 과 `.claude/settings.local.json` 에 하나씩 따로 두고 헤드리스로 한 번씩 돌려 쟀고, 대화형 세션은 재지 않았다. 확인하는 법: 적은 뒤 이 플러그인의 진입 skill 을 부르면 첫머리에 `[devbrew-switch] 꺼져 있다 — …` 줄이 보인다. 보이지 않으면 셸 환경변수로 준다. 이 줄은 사전 검사가 값을 본 것이다 — 같은 세션의 Bash 로 도는 스크립트가 같은 환경을 물려받는다는 전제에 선다. 실제로 건너뛰었는지는 그 단계의 건너뜀 알림으로 본다.
   사전 검사 스크립트(`scripts/entry_preflight.py`)나 `python3` 가 없으면 플랫폼이 호출을 끊는다(헤드리스에서는 출력 없이 끝난다).

3. **표.**

<!-- switches:begin -->
| 이름 | 끄는 것 | 상태 | 대신할 길 |
|---|---|---|---|
| `DEVBREW_QUALITY_GATES_DISABLE_CODEX` | codex 리뷰 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE_WEB` | 코드 리뷰와 문서 비평의 codex 웹 검색 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` | 리뷰 대상 저장소의 테스트 실행(차등 테스트 · e2e 부팅). codex 에게는 돌리지 말라고 알리고 쓸 자리를 주지 않을 뿐, 실행 자체는 막지 못한다 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE_PUBLISH` | 열린 PR 에 코멘트 달기 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE` | quality-gates 전체 | 은퇴 | Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`) — 새 세션부터 먹는다 |
| `DEVBREW_QUALITY_GATES_DISABLE_SECURITY_REVIEWER` | 보안 리뷰어 | 은퇴 | 없음 — 보안 리뷰는 늘 돈다 |
| `DEVBREW_QUALITY_GATES_DISABLE_CRITIQUE` | 문서 비평 | 은퇴 | `/quality-gates:artifact-critique` 를 부르지 않는다 |
| `DEVBREW_QUALITY_GATES_DISABLE_E2E` | e2e 걷기 | 은퇴 | e2e 질문에 「아니오」 로 답한다. 실행 자체를 막으려면 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` |
| `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` | 의도 점검 | 은퇴 | 없음 — 단계를 지웠다(19.0.0) |
| `DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE` | 의도 입력을 codex 에 싣는 것 | 은퇴 | 없음 — 의도는 늘 실린다. codex 를 끄려면 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` |
| `DEVBREW_SKIP_HOOKS=quality-gates:qg-gc` | 남의 세션 폴더 정리 | 은퇴 | 유예 시간 `DEVBREW_QUALITY_GATES_TTL_HOURS` 를 크게 준다 |
<!-- switches:end -->

은퇴 이름은 더 듣지 않는다 — 켜 두면 진입 skill 첫머리에 「더 듣지 않는다」 줄이 보인다. 「대신할 길」 칸을 쓴다. 통째 끄기 변수가 켜져 있거나 끄기 변수 표를 읽지 못했으면 진입 skill 이 계속할지 한 번 묻는다.

4. **자세한 동작.** 변수마다 자세한 동작은 아래 「Kill switches (보안 컨트롤)」 절에 있다.

## 설정

### Tuning knobs

- `DEVBREW_QUALITY_GATES_DOC_PATHS`: `README*,CHANGELOG*` (리뷰에서 뺄 문서 경로 — 아래 「문서 경로」)
- `DEVBREW_QUALITY_GATES_E2E_BOOT_TIMEOUT`: 90 (e2e 부팅의 준비 신호를 기다리는 초 — 넘으면 판정안이 「미확인(부팅 실패)」)
- `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS`: 5 (문서 비평이 대상마다 도는 라운드의 상한, 범위 1–10 — 0 은 1 로, 10 보다 크면 10 으로 맞춘다)
- `DEVBREW_QUALITY_GATES_TTL_HOURS`: 24 (sibling 세션 폴더 TTL; 더 오래된 폴더는 세션 폴더를 새로 만들 때 GC)
- `DEVBREW_QUALITY_GATES_GC_VERBOSE`: unset (`1`로 설정 시 GC 가 지운 것을 stdout 으로 알린다)

### 문서 경로 (`DEVBREW_QUALITY_GATES_DOC_PATHS`)

리뷰어에게 가는 diff 에서 뺄 문서 경로를 쉼표 목록으로 정한다. 규칙은 `scripts/doc_paths.py` 한 곳에 있고, 모든 범위에서
`review-diff.sh` 가 부른다.

- **값** — 없으면 기본 `README*,CHANGELOG*`. 빈 값(`""`)은 「아무것도 빼지 않음」이다.
- **패턴** — `/` 가 없는 패턴은 어느 깊이의 파일 이름에나 맞고(`README*` 는 `a/b/README.md` 에도 맞는다), `/` 가 있는
  패턴은 레포 루트 기준 경로 전체에 맞는다. 앞에 `/` 를 붙이면 루트에 묶인다(`/docs/*.md`). `/` 로 끝나는 패턴은 그
  폴더 아래 전부다(`docs/drafts/`). `**` 는 여러 마디, `*` · `?` 는 한 마디 안이다. 읽지 못한 패턴은 적용하지 않고 이름을 알린다.
- **빼는 것은 문서 파일뿐** — 확장자가 `.md` · `.markdown` · `.rst` · `.txt` · `.adoc` 이거나 이름이 `README` ·
  `CHANGELOG` 인 파일만 빠진다. `.mdx` 는 코드를 실행하므로 코드로 리뷰한다. 어떤 도구(예: Docusaurus)는 `.md` 도 MDX 로 읽어 실행하므로, 그런 레포에서는 패턴이 코드를 담은 `.md` 를 리뷰에서 뺄 수 있다 — 패턴을 그에 맞게 고른다. 그중 모델이 읽는 파일(`CLAUDE.md` · `AGENTS.md` · `SKILL.md`, 또는 경로에 `agents` · `skills` ·
  `commands` · `references` · `templates` · `hooks` · `.claude` · `.claude-plugin` 이 든 파일)과 코드는 패턴에 걸려도 남기고 이름을 알린다.
- **어디에 두나** — 셸 환경 변수로 두거나, `.claude/settings.json` · `.claude/settings.local.json` 의 `env` 에 둔다.
  설정 파일의 `env` 값은 세션 환경 변수로 실린다 — Claude Code 2.1.303 에서 `.claude/settings.json` 과 `.claude/settings.local.json` 에 하나씩 따로 두고 헤드리스로 한 번씩 돌려 쟀고, 대화형 세션은 재지 않았다.
- **리뷰 대상이 자기 범위를 못 정한다** — 리뷰하는 변경이 두 설정 파일 중 하나에서 이 키를 바꾸면 이 값을 쓰지 않고 기본 목록으로
  돌아가며, 공시 줄의 출처가 「기본 — 이 변경이 설정을 바꿨다」가 된다. git 이 무시하는 추적 안 된 `settings.local.json` 은
  변경에 들지 않으므로 그대로 쓴다.

**`.claude/quality-gates/baseline-cache/`** — 옛 판이 남긴 기준선 캐시 폴더다. 지금은 쓰지도 읽지도 않고 GC 도
지우지 않는다 — 남아 있으면 직접 지워도 된다.

### Kill switches (보안 컨트롤)

끄기 변수는 보안 컨트롤이다. 아래는 변수마다 자세한 동작이다. 이름 · 끄는 것 · 상태의 정본은 [`switches.md`](switches.md) 다.

**보안 — 기본값이 대상 저장소의 코드를 호스트 권한으로 실행한다.** ② 차등 테스트까지 간 실행은
기준선·HEAD 두 트리에서 어댑터의 `setup_cmd`(`npm ci` 등 install lifecycle 스크립트)와
테스트 스위트를 **기본으로, 별도 동의 질문 없이** 호스트 권한으로 돌린다. 그 실행(setup · 러너 · 테스트)을
끄는 스위치는 아래 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이다. e2e 는 사람이 고른 시나리오의 부팅
명령을 호스트 권한으로 실행한다 — 시나리오를 고르는 것이 그 실행의 승인이고, 같은 스위치가
그 실행을 막는다(`e2e-state.sh` — CLI 직접 걷기에서는 그 게이트가 명령마다의
코드가 아니라 오케스트레이터가 읽는 지문 rc 다). 선언 경로의
봉인 · 합치기(`topic-head.sh`)는 스위치와 무관하게 돌되 저장소 git 훅을 끈 채 돈다. **범위
밖(부채)** — 스위치도 훅 끄기도 qg 가 부르는 git 전체를 덮지 않는다: HEAD 축 · 기준선
트리를 만드는 `git worktree add`(`qg-worktree.sh`)는 저장소의 `post-checkout` 훅을 돌릴 수 있다. codex 복사본은 그 훅 없이 만든다.

**e2e 의 알려진 한계**
- e2e `stop` 은 승인된 명령이 띄운 프로세스 그룹을 내린다. 그 안에서 스스로 새 세션을 여는 데몬(`setsid` · `docker compose up -d` 류)은 그룹 밖이라 내리지 못한다 — 그런 명령은 시나리오의 부팅 명령으로 고르지 않는다.
- e2e 남은 앱: 걷다 끊긴 실행이 남긴 앱은 같은 세션의 다음 `/quality-gates:quality-pipeline` 만 내린다. 다른 세션의 `/quality-gates:quality-pipeline` 은 앞 세션의 폴더를 보지 않으므로, 세션이 끝날 때 걷다 끊긴 앱이나 TTL GC 로 폴더가 먼저 지워진 앱은 그대로 남는다. setup 이 폴더를 다시 만들 때 그 앱을 내리지 못하면 사유를 출력한 뒤 pgid 기록이 든 폴더를 지우므로, 그 앱도 그대로 남을 수 있다.
- e2e `stop` 의 생존 판정: `ps` 에 보이지 않는 리더는 끝난 것으로 본다. `ps` 가 잠깐 실패한 순간 pid 가 다른 프로세스에 재사용됐으면 그 그룹에 신호가 갈 수 있다.
- e2e 포트 확인: 부팅 전 포트 사용 확인과 `--ready-port` 준비 확인은 `127.0.0.1` 만 본다. IPv6 `::1` 에 다른 앱이 떠 있는 것은 보지 못하고, `::1` 에만 묶이는 서버(macOS 의 최근 Node · Vite 가 `localhost` 로 뜰 때 등)는 준비 신호가 오지 않아 「미확인(부팅 실패)」로 끝난다 — 승인할 명령에 `--host 127.0.0.1` 같은 인자를 쓴다.
- e2e 부팅 상한: `DEVBREW_QUALITY_GATES_E2E_BOOT_TIMEOUT` 을 약 540초보다 크게 두면 Bash 도구의 호출 상한 600초를 넘는다.
- e2e CLI 직접 걷기: 지문 rc 를 오케스트레이터가 지켜야 막힌다. 명령마다 코드가 막는 것은 아니다.
- e2e 지문: 추적 안 된 중첩 리포와 서브모듈 안의 변경은 지문을 바꾸지 않는다.
- e2e 증거 판독: 「증거 없음」으로 읽는 글자는 빈 칸 · `-` · `없음` · `n/a` · `N/A` 뿐이다. `—` · `none` 같은 글자는 증거로 읽혀 `충족` 이 그대로 남는다.
- e2e `stop` 과 다른 사용자의 프로세스: 승인된 명령이 다른 사용자 권한의 프로세스(`sudo` 류)를 그룹에 띄우면 그 프로세스는 내리지 못하고 `stop` 이 `stop-failed` 로 끝난다.
- e2e 부팅 정리 실패: 부팅이 실패한 뒤 boot 자신의 정리(stop)까지 실패하면 boot 는 `boot-failed:` 줄 없이 exit 5 로 끝나고 앱이 남을 수 있다 — 그 앱은 사람이 직접 내려야 한다.

**각도 · 리뷰어 단위 disable:**

| Env var | 효과 |
|---|---|
| `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` | 코드 리뷰와 문서 비평의 codex 를 완전 skip (model-family diversity layer off). `scripts/detect_codex.sh`가 우선 검사. |
| `DEVBREW_QUALITY_GATES_DISABLE_WEB=1` | 코드 리뷰와 문서 비평에서 codex 의 웹 검색을 끈다. 변수 이름은 `scripts/codex-killswitch.conf` 의 `WEB_KILL_SWITCH_VAR` 에 있다. |

**차등 테스트 · 스코프 단위 disable:**

| Env var | 효과 |
|---|---|
| `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` | ② 차등 테스트를 통째로 건너뛴다(리뷰 대상 저장소의 코드를 호스트 권한으로 돌리지 않는다). 판정은 `not-certified (kill-switch)` 다 — `clean` 도 실패도 아니다. `run-test-selection.sh` 도 집행한다(`run` 이 저장소 코드를 돌리지 않는다). 같은 약속으로 e2e 부팅도 막는다 — `e2e-state.sh` 가 지문 · 부팅을 거부하고 판정 줄의 e2e 칸이 `꺼짐(kill switch)` 이다. 코드 리뷰와 문서 비평, spec-distill 문서 리뷰의 codex 에게는 첫 글에 테스트와 재현 코드를 돌리지 말라고 적고 쓰기 자리를 주지 않지만, 명령 실행 자체는 막지 못한다. |

**게시 disable (판정에는 영향 없음):**

| Env var | 효과 |
|---|---|
| `DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1` | 게시만 끈다. 집행은 sink `publish-comment.sh` 의 첫 검사다 — gh 를 한 번도 부르지 않고 `skipped: kill-switch` 를 낸다. 판정 · 로컬 결과는 그대로다. |

## 한계

qg 는 최종 판정 수치를 레포 코드가 돌기 전 또는 만든 직후에 읽어 지킨다. 중간 단계와 레포 코드가 남긴 프로세스의 영향은 막지 않는다. 판정 뒤 게시 단계(게시를 시도할지는 `range-scope.txt` 유무로 정하고, 이미 게시했는지는 GitHub 에 같은 본문의 댓글이 있는지로 정한다 — result.md 의 `## 게시` 줄은 읽지 않는다)도 같다.

- 최종 판정 줄의 수치 · 축은 숫자를 만든 직후의 펜스가 낸 결과 줄(`qg-verdict-args: …`)에서 온다 — 리뷰 축은 차등 테스트 전, 차등 축은 차등 테스트 직후, 범위는 얼린 직후, e2e 칸은 `## e2e` 를 떠나 판정으로 가기 직전(걷지 않은 실행도 낸다)이다. 판정 펜스는 세션 폴더를 다시 읽지 않는다.
- 중간 단계 — 지적을 사용자에게 보이기, 「낮춘 지적」 게이트와 되올려 다시 합성하기, 고칠 목록 · `result.md` 기록 — 는 차등 테스트 뒤에 세션 폴더를 다시 읽는다. 되올려 다시 합성하기가 낸 리뷰 결과 줄은 차등 테스트 뒤의 세션 폴더에서 만들어진다 — 그래서 최종 판정 펜스는 그 줄이 차등 테스트 전의 리뷰 결과 줄보다 느슨하면(막는 지적 수가 적거나 결함 · 사유가 빠지면) 판정 없이 멈춘다.
- 재비판자 꼬리표를 붙인 diff(`qg_nonce.py`) · 묶음 배정(`review_batches.py`) · 합성 결과(`synthesize_findings.py`)와 문서 비평이 codex 에게 보내는 첫 글은 `scripts/nofollow_write.py` 로 써서 마지막 경로 성분의 링크를 따라가지 않는다. 실행 중 다시 심는 링크는 지키지 않는다.
- 판정 줄의 「선택 N」 칸은 합성기가 낸 인자를 묶지 않고 옮긴다 — 같은 세션이 낮춰 적을 수 있다. 판정값(통과 · 막음)은 이 칸에 기대지 않는다.

## 파이프라인 state

state는 Claude Code 세션마다 `.claude/quality-gates/<session-id>/`에 추적됩니다:

- `result.md` — 로컬 결과. setup 이 frontmatter(session_id · started_at)와 `# qg result` 제목을 쓰고, 파이프라인이 판정 · 지적 · 고칠 목록 · 차등 테스트 절을 덧붙인다([형식](skills/quality-pipeline/references/state-file-format.md)). 옛 판이 남긴 `pipeline.md` 폴더도 GC 가 회수한다.
- `findings-pre-merge.yaml` — 합성 때 재비판 처분을 반영한 뒤 · 같은 지적을 합치기 전의 지적 목록(`--pre-merge-out`). 판정 계산 뒤에 쓰고, 판정은 이 파일을 읽지 않는다.
- `review-i1-slot-<리뷰어>-b<B>-t<T>-<칸>.txt` — 리뷰어 칸에 경로로 싣는 사본. 끝 줄이 호출마다 새 끝 값(`qg-slot-end: …`)이다.
- `publish-at.txt` — 게시 펜스가 덧붙인 `## 게시` 절의 자리(`<시작 바이트> <길이 바이트>`). 같은 실행에서 다시 돌린 게시 펜스가 그 자리를 바꿔 쓴다.
- `suite-lock-path.txt` — `--suite-lock` 으로 받은 잠금 자리(한 줄). `setup-qg.sh` 가 시작마다 지우고 인자가 있으면 다시 쓴다.
- `suite-overlap.txt` — 차등 테스트가 잠금 없이 돈 명령마다 한 줄(`busy\t<주인 이름>\t<잡은 시각>` 또는 `unusable\t-\t-`). 화면의 겹침 줄과 결과 파일의 겹침 줄이 이것을 읽는다.
- `codex/` — 코드 리뷰와 문서 비평에서 codex 에게 준 첫 글 · 실행 기록 · 답의 원문 · 옮긴 지적 목록. 시작 때 남은 창을 닫고 지운다. 창을 닫지 못하면 실행 기록과 원문은 남기고 알린다.
- `artifact-critique/` — 문서 비평(`/quality-gates:artifact-critique`) 몫 폴더. 병합된 지적과 그 끝 값 사본 · 반박자 응답을 대상 · 라운드마다 둔다. 첫 대상이 앞 비평의 파일을 다 지우면 빈 표시 `opened` 를 두고, 뒤 대상은 그 표시가 있을 때만 시작한다. 비평이 끝나면 끝 표시 `finished`(끝난 UTC 시각 한 줄)를 쓰고, 같은 세션에서 새 비평이 이 폴더를 열 때 지운다. 압축 직후 알림이 이 표시를 본다.

`result.md` 는 세션 폴더와 수명이 같다. `artifact-critique/` 는 같은 세션에서 새 비평이 이 폴더를 열 때도 지운다. 나머지 파일은 `/quality-gates:quality-pipeline` 시작마다 지운다(`suite-lock-path.txt` 는 시작 스크립트가 다시 쓴다. 앞 실행이 끝나지 않았으면 e2e 앱의 기록 `e2e-app.pgid` · `e2e-app.log` 는 남을 수 있다).

Review scope 자체는 세션 state 로 추적되지 않는다 — `/quality-gates:quality-pipeline` 매 턴 git 에서 직접
도출된다(branch diff against base, worktree 자체 변경분과 union).

다른 세션의 폴더는 그 안의 가장 새 파일 시각이 `DEVBREW_QUALITY_GATES_TTL_HOURS`(기본 24시간)보다 오래되면,
세션 폴더를 새로 만들 때 지워진다. 자기 세션 폴더는 앞 실행이 끝났으면(`result.md` 에 `## 판정` 이 있으면)
`setup-qg.sh` 가 새로 만들고, 끝나지 않았으면 폴더와 `result.md` 를 두고 앞 실행의 파일만 지운다. 폴더를 지울 때는 세션 id 꼴
검사를 통과한 값만 쓴다. 게시 펜스가 그 폴더에 쓴 파일(`comment.md` 등)은 어느 쪽이든 지워진다. `CLAUDE_CODE_SESSION_ID` 가 있으면 그와 다른
`--session-id` 는 거부한다 — 다른 세션의 폴더를 지우지 않는다. 거부 글 끝에 이 세션의 id 를
적고, 파이프라인은 그 값으로 한 번 다시 시작한다.

**`.claude` 나 `.claude/quality-gates` 가 심볼릭 링크면 `/quality-gates:quality-pipeline` 은 돌지 않는다** — 링크가 리포 안을
가리켜도 setup 이 거부 줄 하나를 내고 exit 1 로 멈춘다(링크 너머를 지울 수 있어서다). 해법은 그 자리를
실제 디렉토리로 바꾸는 것이다.

이 파일들은 `*.local.md` 가 아니라 따로 무시되지 않는다. 리포의 `.gitignore` 가 `.claude/` 를 무시하지 않으면
세션 폴더가 untracked 로 보인다 — 커밋하지 말고 무시 줄(`.claude/quality-gates/`)을 더하라. 게시 sink 는 이
폴더를 secret-scan corpus 에서 뺀다(게시 본문 자신이 여기 산다).

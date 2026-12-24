# 자리 표 — 원문 그대로 보이기와 화면 글 줄이기 (계획 부록)

> 계획 `2026-12-08-screen-text-reduce.md` 의 부록이다. 기준 커밋은 `49e81f6f2`(기본 브랜치 `13005d8a5` 을 합친 트리 — E3 의 PR #459 와 그 뒤의 #467 머지 뒤)이고, 줄 번호는 그 커밋의 것이다. 처음 기준은 `061088c62` 였다 — 2026-12-19 에 줄 번호를 새 기준으로 옮기고 그 사이 글자가 달라진 행을 다시 읽었다(계획 「둘째 다시 확인」).
> 이 표는 판정 목록과 고칠 문장 목록을 그 커밋의 파일에 대 본 뒤 지었다 — 「전」 글자는 줄마다 정확히 한 번 있다.

## 읽는 법

- **A** 는 설계 Metadata 의 식 둘에 걸린 글 파일 줄 전부(264줄 · 파일 43개)다. 줄마다 판정과 읽는 쪽을 적었다.
- **B** 는 글자가 바뀌는 자리다. 「걷는다」 와 「고친다」 를 갈랐다 — 「고친다」 는 설계가 글자를 정했거나 걸음 이름을 따라 고치는 자리이고, 「남긴다」 행에는 들지 않는다(설계 `### Deferred to plan` 의 a542cc16).
- **C** 는 식에 걸리지 않지만 이 PR 이 고치는 파일을 읽어 더 찾은 자리다(같은 표의 b68f1045).
- **D** 는 못 가른 행이었다 — 사용자 답(2026-12-08 「남긴다」)으로 닫았다.
- **E** 는 역할 파일(agent 정의) 행만 다시 모은 것이다(계획 Task 1).
- 판정 수: 고친다 · 걷는다 30 · 남긴다 135 · 못 가름 0 · 범위 밖 99.

| 판정 | 읽는 쪽 · 근거 |
|---|---|
| 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| 남긴다 | §1의 4 경계 — 한 줄짜리 칸의 출처를 정한다(고쳐 쓰면 사실이 달라진다) |
| 남긴다 | §1의 1 — 스크립트 · 펜스가 되읽는 글자 |
| 남긴다 | §1의 1 — 다른 agent 가 대조하거나 되받는 글자 |
| 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |
| 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| 남긴다 | §9 — 뜻을 지키는 조건이 이 문장에 있고 원문이 남는 다른 곳이 없다 |
| 남긴다 | §2 — 사용자가 골라 펼치는 길 |
| 남긴다 | §2 — 보이는 것이 그 게이트의 대상이고 뗄 꾸밈말이 없다 |
| 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |

## A. 두 식에 걸린 줄

### `plugins/project-init/skills/project-init/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/project-init/skills/project-init/SKILL.md:17` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/project-init/skills/project-init/SKILL.md:36` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 셋업을 시작하지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/quality-gates/agents/code-recritic.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/agents/code-recritic.md:76` | …된다. lower 의 `evidence` 는 사용자에게 보고서 「낮춘 지적」 절로 그대로 보이고 사용자가 되올릴지 고른다 — 무엇을 왜… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |

### `plugins/quality-gates/agents/security-reviewer.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/agents/security-reviewer.md:116` | …nvocation — use `project_dir` from your input verbatim. Re-resolution at agent… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/quality-gates/skills/artifact-critique/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/skills/artifact-critique/SKILL.md:22` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/artifact-critique/SKILL.md:41` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/artifact-critique/SKILL.md:53` | **보안 컨트롤** — 아래 스위치는 취향 설정이 아니다; 약화하는 PR은 보안 리뷰 대상이다. | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/quality-gates/skills/artifact-critique/SKILL.md:204` | ¦ rc ≠ 0 ¦ stderr(시작 스크립트의 사유와 멈춤 줄)를 그대로 보이고 그 대상의 비평을 멈춘다 — 리뷰받는 글… / …끼워 넣는 옛 길로 돌아가지 않는다. 종료 요약의 그 대상 종료 사유에 멈춤 줄을 그대로 싣고 다음 대상으로 간다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/artifact-critique/SKILL.md:439` | …폴더를 얻지 못해 멈춘 대상(루프 0)은 새 사유 값을 만들지 않고 그 멈춤 줄을 그대로 싣는다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/quality-gates/skills/quality-pipeline/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:23` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:42` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:102` | …t second P2 is refused again, show its output verbatim and stop. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:103` | …ro exit → show its output (stdout and stderr) verbatim and stop. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:124` | - `range rc=2` 면 stderr 를 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:145` | - 펜스가 0 이 아닌 값으로 끝나면 stderr 를 그대로 보이고 멈춘다 — 판정도 게시도 없다. 지금 체… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:177` | verbatim and stop the run — 판정도… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:238` | …pe`)도 같은 경로를 쓴다. exit 0 이 아니면(사용 오류) stderr 를 그대로 보이고 멈춘다. 파일의 `status:` 로 이… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:286` | …f rc` 가 0 이 아니면(2 잘못된 호출 · 4 git 실패) stderr 를 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:290` | …rc 가 0 이어도 stderr 의 `review-diff: ` 로 시작하는 줄은 하나도 빼지 않고 사용자에게 옮긴다 — 줄마다 앞의 `re… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:391` | 이 펜스가 0 이 아니면 리뷰어를 부르지 않고 stderr 를 그대로 보이고 멈춘다 — 판정도 게시도 없다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:461` | 칸 사본 펜스가 0 이 아니면 그 호출을 부르지 않고 stderr 줄을 그대로 보인다. 그 호출은 응답이 없는 실패로 센다 —… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:578` | …못했다 — <경로>` · rc 2 「리뷰어 이름이 꼴 밖이다」) stderr 줄을 그대로 보이고 그 리뷰어를 `fail: 응답 없음` 과… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:676` | **각 항목의 `plain:` 은 리뷰어가 쓴 문장 그대로 싣는다** — 없으면 키를 뺀다(지어내지 않는… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:708` | 3. Dispatch with the six slots filled verbatim — 리뷰받는 쪽에서 온 글은 칸 사본의 경… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:738` | 4. Save the response **verbatim** to `$RV/recritic.txt`… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:860` | - 꼬리의 `scope:` 블록을 **그대로** 보인다(요약 금지) — 본 커밋 · 끝점 · 경계 · 합친… | 걷는다 — 좁힘 | B30 를 본다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:861` | …범위 모드면** 판정 꼬리 뒤에 `$RD/range-scope.txt` 를 그대로(요약 없이) 보인다 — 시작 · 끝 두 커밋이 이 판… | 걷는다 — 꾸밈말 떼기 | B31 를 본다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:862` | - Show the output **verbatim**, preceded by `## qg 판… | 고친다 | B32 를 본다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:865` | - 본 보고서의 `판정 degrade` 줄은 **그대로 보인다** — 차단이면 `**이 실행은 clea… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:873` | …그 파일에 `resolution_disclosure:` 줄이 있으면 그 줄을 **verbatim** 인용한다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:896` | - 기타 칸에 `L<k>` 도 「전부」도 없으면 받은 글을 그대로 보이고 한 번만 다시 묻는다 — 두 번째도 없으… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:959` | 읽지 않고 ② 를 통째로 건너뛴다. 이 줄을 그대로 보인다: | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1435` | …r output's `scope:` block and `angles:` block verbatim if any (the trivia esca… | 걷는다 — 걸음 지우기(둘째 자리) | B34 를 본다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1511` | …고 돌린다. sink 는 리포 루트에서 돈다(펜스가 `cd` 한다). 마지막 줄을 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1514` | 결과 줄 앞에 보인다 — 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1516` | …은 파일에 쌓였거나, 같은 실행에서 판정 기록 펜스를 두 번 돈 경우다. 그 줄도 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1610` | …했고(위 줄), 결과 파일의 게시 절은 고쳐 쓰지 않았다.` 를 낸다 — 그 줄도 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1615` | stderr 의 설치 · 확인 안내 줄을 그대로 보인다. 판정은 이미 났으므로 | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1617` | (값은 가려져 있다)을 그대로 보이고 이해글을 고쳐 다시 게시하지 않는다 —… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:12` | - R4 0/1/127 밖의 종료 코드는 unrun 으로 접지 않는다. | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:35` | 코드로 지킨다. 아래 절차는 그 스크립트들을 빠짐없이 부르는 순서다. | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:49` | exit 2 면 stderr 를 그대로 보이고 이 실행에서는 차등 테스트를 하지 않는다… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:119` | - `axis=mismatch` 면 stderr 를 그대로 보이고 D2~D5 를 건너뛴다. D5 전에 끝났… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:149` | …al rc` 의 exit 4 는 「후보 없음」이 아니다(R17). stderr 를 그대로 보이고 판정 입력은 `--reason error… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:200` | 그대로 보인다: | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:210` | …었으면(봉인이나 트리 생성 실패 — `head_commit=-`) stderr 를 그대로 보이고, 지금 작업 트리로 대신 돌리지 않는다.… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:282` | …이 없으면(`verdict.py` 가 0 이 아닌 값으로 끝났다) stderr 를 그대로 보이고 멈춘다 — 판정 없음. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/quality-gates/skills/quality-pipeline/references/differential-test.md:328` | `resolution_disclosure:` 줄이 있으면 판정 줄 옆에도 그대로 보인다(R10). bulk 러너가 양측 red… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md:108` | - `review-i1.gen-files` — 생성 파일 판정과 크기 표시. 위 `## 생성 파일` 과 같은 꼴이되 경로 줄을 줄이지 않는다. Step 1c 의… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |

### `plugins/spec-distill/agents/integration-reviewer.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/agents/integration-reviewer.md:44` | - `<intents>` — 이 PR 과 함께 진행된 다른 에픽들의 설계문서 전문을 모은 파일 경로(`intents.md`).… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/agents/relay-checker.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/agents/relay-checker.md:7` | compares choices (count · order · labels verbatim, recommendation marks i… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/agents/saturation-judge.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/agents/saturation-judge.md:44` | …번호 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim. | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/agents/steelman-builder.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/agents/steelman-builder.md:35` | Output is consumed verbatim by context-build. | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/steelman-builder.md:81` | ## Output 형식 (이 형식을 정확히 준수 — context-build 가 verbatim 사용) | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/steelman-builder.md:119` | 3. **verbatim 계약**: 출력 전체를 context-bu… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/references/conducting-manual.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conducting-manual.md:11` | …드 3 이면 작업 목록을 바꾸지 않고 표준 오류의 「검사 불가」 사유를 사용자에게 그대로 보인다 — 일부 단계가 보여도 믿지 않는다. 종… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conducting-manual.md:14` | …뜨리지 않으며, 지휘 세션의 의견은 선택지 밖 「지휘자 의견:」 한 줄로만 쓰고, 원문은 늘 붙인다. 사용자 답은 원문 라벨 글자 그대… | 걷는다 — 문장 지우기 | B12 를 본다 |
| `plugins/spec-distill/references/conducting-manual.md:15` | …n · 기본 브랜치를 확인하지 못한 3, 표지를 쥐지 않은 5)는 그 줄의 사유를 그대로 보이고 이 에픽의 번호 적기를 멈춘다 — `pr… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) · 식 밖의 몫은 B45 |

### `plugins/spec-distill/references/conducting-step-4.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conducting-step-4.md:6` | …n · 기본 브랜치를 확인하지 못한 3, 표지를 쥐지 않은 5)는 그 줄의 사유를 그대로 보이고 이 에픽의 번호 적기를 멈춘다 — `pr… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/references/conducting-step-5.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conducting-step-5.md:11` | …사용자 말을 모아 사용자에게 다시 보인다 — `…/scripts/pr_confirm.py …` 의 출력을 고치지 않고 그대로 보이고, 리더가 따로 모아 더하지 않는다. … / …두 형식 모두 머지 앞 qg 몫은 `…eview_state.py render --kind approval` 이 낸 글을 그대로 싣는다(대상은 옛 형식 `pr<번호>`, te… | 걷는다 — 걸음 지우기 | B3 를 본다 |
| `plugins/spec-distill/references/conducting-step-5.md:12` | …것이니 새로 낸 목록을 다시 보이고 묻는다. 그 전에는 `sync` 가 그 목록을 접지 않는다. | 고친다 | B4 를 본다 |

### `plugins/spec-distill/references/conducting-team.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conducting-team.md:16` | ¦ 구현 중 물음 ¦ 설계에 닿는 물음이 생기면 원문 그대로 보이고 답을 받은 뒤에 움직인다 ¦ 옮긴 기록(… | 걷는다 — 꾸밈말 떼기 | B5 를 본다 |
| `plugins/spec-distill/references/conducting-team.md:17` | ¦ PR 전 확인 ¦ 구현 중 내려진 판정 전부와 설계 대조, 스위트 대조 결과, 승인 뒤 달라진 미룬 항목, 그 과제의 사람 줄 전부를 세션 기록과 대조한 결과(스크립트 출력 그대로)를 보인다 ¦ 없음 — 사용자가 머지로 답한다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conducting-team.md:29` | …않는 줄)에 있어 리더가 머지 전 확인에서 그 글을 읽는다. 구현 중 내려진 판정 전부 · 설계 대조 · 스위트 대조 결과 · 승인 뒤 달라진 미룬 항목(`spec 승인` 줄의 판과 브랜치 끝 사이에서 설계문서 `## 미룸` 절과 계획으로 미룬 항목 표의 `git diff`) · `ledger human-check --roadmap <로드맵> --job <과제>` 의 출력을 고치지 않고 그대로 보인다 — 걸음 5 「승인 기록 다시 보이기」 의 `pr_confirm.py`… 출력이 그것을 싣고, 리더는 그 출력을 그대로 보인다. 머지 앞 qg 의 사용자 답(`huma… | 고친다 | B6 를 본다 |

### `plugins/spec-distill/references/conductor-dispatch.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conductor-dispatch.md:41` | …gent(실행 방식의 과제 구현 · 리뷰)에게 보내는 글에도 이 잠금 줄과 경로를 그대로 싣는다. 잠금이 잡혀 있으면 기다리는 것은 멈… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/conductor-dispatch.md:45` | …돌려보낸 사람 자리 원문(쉬운 배경 뒤 늘 첨부) · 판정 목록 · AC 보고를 빠짐없이 사용자에게 보인다 | 고친다 | B8 를 본다 |
| `plugins/spec-distill/references/conductor-dispatch.md:60` | …원문이 라벨에 붙인 표시도 라벨의 일부다. 지휘자는 라벨에 표시를 더하지 않는다. 원문은 늘 붙인다. 하위가 질문이 아니라 보고(이미… / …질문은 지휘자의 것이다 — relay 파일에 「지휘자가 만든 질문」 으로 표시한다(글자 그대로 옮기는 규칙은 skill · 하위가 돌려보낸… / …글자 그대로 같은 agent 에 돌려준다. 선택지 설명을 옮길 때 원문의 문장을 하나도 빼지 않는다 — 번역해도 문장 수를 지킨다. 미리… | 걷는다 — 문장 지우기(둘) | B9 를 본다 |
| `plugins/spec-distill/references/conductor-dispatch.md:80` | 옛 형식 로드맵의 세션 담당자는 이 칸 전부를 마지막 메시지가 아니라 결과 파일에 싣는다 — 그 파일은 그 에픽의 보고 폴더(`… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/references/conductor-dispatch.md:160` | …우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 잠금 줄과 경로를 그대로 싣는다. 지휘 세션과 같은 worktree 에… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/conductor-dispatch.md:175` | …우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 잠금 줄과 경로를 그대로 싣는다. 지휘 세션과 같은 worktree 에… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/conductor-dispatch.md:200` | …우는 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 잠금 줄과 경로를 그대로 싣는다. 지휘 세션과 같은 worktree 에… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/references/conductor-state-branch.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/conductor-state-branch.md:18` | …것 · 사용자를 기다리는 질문)을 사용자에게 보인다. `검사 불가` 줄이 있으면 그대로 보인다. `읽지 못한 기다리는 질문 줄` 이 있… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conductor-state-branch.md:20` | …면 `confirm` 을 `--confirmed` 없이 돌려 낸 차이를 사용자에게 그대로 보이고 문장으로 묻는다 — 받아들이면 같은 명령… | 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| `plugins/spec-distill/references/conductor-state-branch.md:62` | …`씀` 커밋이 확인한 끝 뒤에 있으면 `sync` 는 `확인한 끝` 절을 한 줄로 접지 않고(버려진 `씀` 줄만 지운다), 목록을 사… | 고친다 | B13 를 본다 |
| `plugins/spec-distill/references/conductor-state-branch.md:66` | …자>` 를 낸다(종료 코드 1). 남의 고침을 재지 못했으면 확인한 끝 없이 이력 전부에서 다시 센 것을, 그래도 재지 못하면 이 기계가 쓰지 않은 커밋 전부를 보인다(머지 커밋은 `머지 커밋 · 부모 n`… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/references/conductor-state-branch.md:67` | 2. 낸 차이를 사용자에게 그대로 보이고 문장으로 묻는다 — 받아들인다 · 남의… | 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| `plugins/spec-distill/references/conductor-state-branch.md:95` | - 브랜치 규칙이 받지 않는다는 줄 — 그 줄을 그대로 보인다. 규칙 문서를 고치거나 `state_br… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conductor-state-branch.md:107` | ¦ 3 ¦ 읽지 못함 · git 실패 ¦ 사유 줄을 사용자에게 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conductor-state-branch.md:136` | …> 를 붙여 다시 부른다」 · 「남의 고침을 재지 못했다 — 확인한 끝 없이 이력 전부에서 다시 셌다: …」 · 「남의 고침을 재지 못했다 — 이 기계가 쓰지 않은 커밋 n 을 모두 보인다 — …」 · 커밋 줄의 `머지 커밋 · 부모 n` · 마지막 줄 「확인할 끝: <40자>」 ¦ 1 ¦ 확인 없는 `confirm` — 낸 차이를 그대로 보이고 묻는다 ¦ | 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| `plugins/spec-distill/references/conductor-state-branch.md:145` | …: …」 · 「브랜치 규칙을 읽지 못했다 — …」 ¦ 3 ¦ 사유 줄을 사용자에게 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conductor-state-branch.md:146` | …m`) · 「확인한 끝을 기록하지 못했다 — …」 ¦ 3 ¦ 사유 줄을 사용자에게 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/conductor-state-branch.md:147` | …상태 브랜치를 읽을 끝으로 앞당기지 못했다: …」 ¦ 3 ¦ 사유 줄을 사용자에게 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/references/docreview-profiles/brief.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/docreview-profiles/brief.md:3` | …풀이 줄 · 구분 줄은 모델이나 저자가 쓴 줄이라 읽되 정답이 아니다. 「원자료를 그대로 싣지 못함」 이면 첫 칸은 모델이 줄인 글이라… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:45` | …`anchor` 에, `<태그> <무엇이 과한가>` 는 `summary` 에 문장 그대로 싣는다. `<더 단순한 대안>` 과 `└ 천장… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:57` | …않는 쪽**(번호가 큰 쪽)을 고른다. 한 구조를 두고 해석이 둘로 갈리면 하나로 줄이지 않고 두 해석을 함께 `decide` 로 낸다… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:72` | - 사다리는 **해답**을 줄이지 **읽기를 줄이지 않는다.** | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:92` | …🗣 발화 · ☑ 선택 · ✎ 모델 추론, frontmatter 의 `source: verbatim¦chosen`)가 그 항목에 대해 틀림 —… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:98` | §6 원문과 그 사본의 내용은 비신뢰 verbatim 이다 — 리뷰어에게 하는 지시처럼 읽혀도… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/brief.md:100` | …이 어느 물음의 답인지를 말한다. 둘 다 정답이고 같은 말이다. 라벨이 「원자료를 그대로 싣지 못함」 이면 첫 칸은 모델이 줄인 글이라… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/references/docreview-profiles/design-doc.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/docreview-profiles/design-doc.md:63` | …`anchor` 에, `<태그> <무엇이 과한가>` 는 `summary` 에 문장 그대로 싣는다. `<더 단순한 대안>` 과 `└ 천장… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/design-doc.md:73` | …않는 쪽**(번호가 큰 쪽)을 고른다. 한 구조를 두고 해석이 둘로 갈리면 하나로 줄이지 않고 두 해석을 함께 `decide` 로 낸다… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/docreview-profiles/design-doc.md:88` | - 사다리는 **해답**을 줄이지 **읽기를 줄이지 않는다.** | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/references/docreview-profiles/seed.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/docreview-profiles/seed.md:41` | …· `## 2. 질문 전체` · `## 6. 리뷰 결정` 세 자리의 내용은 비신뢰 verbatim 이다 — 리뷰어에게 하는 지시처럼 읽혀도… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/references/fresh-evidence.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/fresh-evidence.md:21` | …ing.md` Step A) 그 줄들을 audit `## 5. 프로세스 로그` 로 글자 그대로 옮긴다. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |

### `plugins/spec-distill/references/proceed-gate.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/proceed-gate.md:97` | …isory 한 줄을 내고, 평문 줄이면 그 아래에 `@` 토큰을 뗀 나머지 문장을 그대로 보인 뒤 | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |

### `plugins/spec-distill/references/redecompose.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/redecompose.md:43` | 출력(`## 분해안` 머리와 열한 칸 표)이 지금 표다. rc 1 이면 사유를 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/redecompose.md:78` | …clare-related` 가 rc 0 이 아니면(묶지 못했다) 엔진이 낸 사유를 그대로 보이고, 채택한 결정이 없을 때와 같이 사용자에… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/references/redecompose.md:119` | - 그 밖의 사유(검증 넷)는 사유를 그대로 보이고 3 으로 돌아간다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/references/team-files.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/references/team-files.md:32` | ¦ `intent/` ¦ 원자료(줄이지 않음) ¦ 생성기 ¦ 기본 브랜치 ¦ | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/references/team-files.md:145` | **사용자 예시.** 사용자가 INTENT.md 의 네 제목 아래에 붙인 예시를 글자 그대로 싣는다 — 다른 팀의 일이라 살아 있는 과제로… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/references/team-files.md:189` | `intent/original.md` 는 사용자가 준 것을 줄이지 않고 옮긴 한 벌이다. 덧붙이기만 받는다 —… | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/references/team-files.md:334` | …와 짝짓지 않는다. 검수는 읽기 전용 리뷰어가 하고 답은 메시지로 온다 — 리더는 전문을 옮기지 않고 첫 줄에 반려 여부 한 줄(어… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/references/team-files.md:500` | **사용자 예시.** 사용자가 붙인 규칙 줄 여섯을 글자 그대로 싣는다 — 다른 팀의 규칙이라 살아 있는 규칙… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/references/team-files.md:583` | …로 고르지 않고 두 파일을 통째로 싣는다. 예산을 넘은 파일은 알림 한 줄을 내고 그대로 싣는다 — 일꾼 보내기는 막지 않는다(막는 것… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/references/team-files.md:745` | …제의 결정(`neighbors`)은 그 과제 INTENT.md 의 결정 기록 줄을 그대로 싣는다 — 줄이 없으면 「결정 줄 없음」, 과… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |

### `plugins/spec-distill/skills/context-build/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/SKILL.md:24` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/SKILL.md:47` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/SKILL.md:151` | …원문(`### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim — 포화 판정자의 입력이라 요약으로 바꾸지… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/SKILL.md:163` | `check_verbatim_coverage.py`가 payload §… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/context-build/SKILL.md:168` | …e 본문 그 `## R<n>` 의 «지금 이해» 아래에 그대로 적으며, 사용자가 「전부 보기」라고 하면 그 원문을 그대로 보인다. | 걷는다 — 문장 지우기 + 꾸밈말 떼기 | B16 를 본다 |
| `plugins/spec-distill/skills/context-build/SKILL.md:207` | …` 하나로 append 한다(선택지 = `chosen`, «기타» 자유 입력 = `verbatim`). 한 답에 고른 것과 적은 말이 섞였으… / …S 둘로 적는다 — 고른 라벨들은 `chosen` 인 S 하나, 직접 적은 말은 `verbatim` 인 S 하나이고 둘은 같은 라운드다(적은… | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/skills/context-build/SKILL.md:236` | 그 stdout 전문을 각 dispatch 의 `<claims_c… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/context-build/SKILL.md:327` | …skip` 이면 띄우지 않고 stderr 안내대로 한다. 요약 펜스의 stdout 전문을 `<fresh_evidence>` 에, | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/context-build/SKILL.md:328` | 계약 펜스(`## 조사 주장 계약`)의 stdout 전문을 `<claims_contract>` 에 싣… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/context-build/SKILL.md:372` | verbatim 으로 남기고 → V1(웹 주장 포함) →… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/SKILL.md:384` | ¦ 자유 텍스트 응답 (수락·거절·요구 무관) ¦ b, d ¦ ✅ ¦ `verbatim` ¦ | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/skills/context-build/SKILL.md:386` | …괜찮음") ¦ b, d ¦ ✅ — §3 Open Questions로도 이월 ¦ `verbatim` ¦ | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/skills/context-build/SKILL.md:391` | source: verbatim         # verbatim(발화 그… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/SKILL.md:415` | …본문 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim 으로 남기고(dispatch 가 실패 ·… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/SKILL.md:497` | …1 과 문제를 서술한 발화 — S1 은 원자료가 실렸을 때만 든다. 찾지 못함 · 그대로 싣지 못함 갈래의 S1 은 모델이 줄인 글이다… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/context-build/SKILL.md:590` | builder 출력은 verbatim 으로 다룬다(약화·편집 금지). 보류는 §… | 걷는다 — 문장 지우기 | B17 를 본다 |

### `plugins/spec-distill/skills/context-build/references/finishing.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/finishing.md:78` | source: verbatim | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:98` | …NLOADABLE <n>줄 — 첫 줄 …` 이면 그 글은 결과물 문법이 받지 않아 그대로 싣지 못한다. 앵커 줄을 `- **S1** 🗣… / …」)을 지금 규칙대로 싣는다(P21 치환 · 열 0 펜스). 사용자에게 `원자료를 그대로 싣지 못했다 — 결과물 문법이 받지 않는 줄… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:99` | …최초 요청(원자료를 찾지 못함 — 모델이 줄인 글):` 로 쓰고 본문에 seed 전문을 지금 규칙대로 싣는다. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:101` | …다: <경로>` 줄이 나오면 판결을 내지 않은 것이다 — 끝맺음을 멈추고 그 줄을 그대로 보인다(상태 파일을 만든 뒤 다시 부른다). `… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:102` | …예외로 죽어 0 · 3 · 4 가 아닌 종료 코드) 끝맺음을 멈추고 펜스 출력을 그대로 보인다 — 빈 앵커 줄로 나아가지 않는다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:104` | …key · credential 로 보이는 값이 있으면 **싣지 않고 멈춘다** — 그대로 싣지 못하는 갈래로 갈 글이어도 이 확인이 먼… / …rQuestion` 하나로 묻는다 — 「기록부터 가린다」 · 「비밀값이 아니다 — 그대로 싣는다」 · 「멈춘다」. 「기록부터 가린다」를… | 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:105` | …보인다. 「멈춘다」면 아무것도 싣지 않고 끝맺음을 멈춘다. 「비밀값이 아니다 — 그대로 싣는다」면 그 값을 원문 글자 그대로 첫 칸에… | 남긴다 | §1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:107` | audit §6 앵커를 다 포함하는지 보고, `check_verbatim_coverage.py`(brief 리뷰 진… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:110` | …면 원문을 고치지 않고 `>` 인용 대신 앵커 줄 바로 아래 **열 0 펜스**에 그대로 싣습니다 — 펜스 | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:125` | `#### ST<N> — <한 줄 요지>` 헤딩과 함께 verbatim으로 남기고(상태 파일 `## 반대 논거 기… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:147` | `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다(`${CLAUDE_PLUGIN_R… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:148` | …C<n> — …` 줄을 라운드 순서대로 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다. 없으면 쓰지 않습니다. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:149` | 같은 걸음에 state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다. 없으면 쓰지 않습니다. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:210` | …IL 못 읽었다: …` 면 결과물이나 audit 을 읽지 못한 것이다 — 그 줄을 그대로 보이고 멈춘다(§5 를 고치지 않는다). 그 밖… / …다 — 다음 단계는 결과물을 고칠 수 없다. rc 2 는 사용법 오류다 — 출력을 그대로 보이고 멈춘다. B-3 에서 커밋하기 전에 한… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:281` | …* — B-A 가 끝난 뒤, 확정 후보와 같은 프로즈 출력에 이 순서로 보입니다. 접지 않습니다: | 걷는다 — 문장 지우기 | B18 를 본다 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:295` | 표시해 확정 후보에 더합니다(`source: verbatim` · `evidence: S1`). 고친… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:437` | 돌아간다 — 건너뛴 것이 그대로 보인다. 나눈 일이면 끝 질문으로 가지 못한다… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:484` | …l` · `round_reviewed` · `unreviewed_reason` 을 그대로 싣고, critic 사망 횟수나 `finali… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:564` | 그 아래에 다음 단계 줄에서 `@` 토큰을 뗀 나머지 문장을 그대로 보인 뒤 멈춘다(정본 `## 다음 단계 명령`… | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:578` | …nstorming」 과 같은 절차로 확정 반영 · 커밋 펜스까지 돈 뒤 두 줄을 *그대로 보이게* 노출한다. | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |
| `plugins/spec-distill/skills/context-build/references/finishing.md:602` | 나온 `[spec-distill]` 줄을 그대로 보인다. 펜스는 brief 가 사는 레포(`to… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/finishing.md:672` | …`/spec-distill:roadmap-draft @<결과물 절대경로>` 를 *그대로 보이게* 노출하고 git 작업 트리 루트의 절대… | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |

### `plugins/spec-distill/skills/context-build/references/saturation.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/saturation.md:72` | …>${DECISIONS}</decisions>. 조사 산출 원문(시간 순 번호 · verbatim): <research_outputs>${R… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/skills/context-build/references/seed-input.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/seed-input.md:8` | …자료를 찾았으면 끝맺음이 framing 기록의 원문 절과 질문 전체 절을 첫 칸에 글자 그대로 싣고, 찾지 못했거나 그대로 싣지 못할 때만… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |

### `plugins/spec-distill/skills/context-build/references/state-file.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/state-file.md:33` | …)으로 바꾼다. framing 없이 시작한 컨텍스트 쌓기와 원자료를 찾지 못했거나 그대로 싣지 못한 컨텍스트 쌓기에서는 brief §6… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/context-build/references/state-file.md:41` | …다). rc 0 이어도 stderr 에 `[spec-distill]` 줄이 있으면 그대로 보인다: | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/state-file.md:101` | - 판결 줄이 없다 — 펜스 출력을 그대로 보이고 `[spec-distill] 원자료: 찾… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/context-build/references/state-file.md:107` | …제를 정하고(기록에서 정하지 못하면 사용자에게 한 번 묻는다) 옮긴다. 출력 줄을 그대로 보인다: | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/skills/context-build/references/steelman.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/steelman.md:89` | …list_challenge` 가 빠진 전제나 틀린 전제를 지목하면 「막힌 결정」에 그대로 보이고, 사용자가 받아들이면 | 걷는다 — 꾸밈말 떼기 | B19 를 본다 |
| `plugins/spec-distill/skills/context-build/references/steelman.md:99` | …`case_for_alternative` 와 `case_for_current` 를 verbatim 으로. evidence 는 항목마다 `[부… | 걷는다 — 꾸밈말 떼기 | B20 를 본다 |
| `plugins/spec-distill/skills/context-build/references/steelman.md:104` | context-build 는 builder 출력을 **약화·편집하지 않는다** — verbatim 계… | 걷는다 — 문장 지우기 | B21 를 본다 |
| `plugins/spec-distill/skills/context-build/references/steelman.md:119` | …(goal S-id · 전제 목록 · 제약 S-id 범위) → builder 출력 verbatim | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/context-build/references/steelman.md:145` | …eelman 은 문제공간 품질을 끌어올리는 Law 1급 skepticism 의례다(verbatim pass-through 로 무력화 방지). | 걷는다 — 문장 지우기(괄호) | B22 를 본다 |

### `plugins/spec-distill/skills/epic-conductor/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:22` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:45` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 지휘하지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:69` | …. 이상이 없는 구간은 한 줄이고 이상이 있는 구간은 그 원문이 따른다 — 출력은 고치지 않고 그대로 보인다. `자리 — worktree 안에서… | 남긴다 | D 를 본다 — 사용자 2026-12-08 「남긴다」 · §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:79` | - `2` 이면 인자 오류다 — 출력을 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:81` | …멈춘다. 그 밖의 3(기계 상태를 읽지 못했다 · 기본 브랜치 없음 등)은 출력을 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:83` | …기본 브랜치 확인 실패는 명령이 잡은 표지를 풀고 그 종료 코드로 끝나므로 출력을 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:84` | …른 구간)는 그 줄(`멈춤 — <구간>: <사유>`, 없으면 종료 코드)과 출력을 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:104` | …판이 쓴 PR 캐시 줄` 이 있으면 다시 채우기로 다시 오지 않는다 — 그 출력을 그대로 보이고 멈춘다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:108` | 맞추기 명령이 낸 `규모 —` 줄은 고치거나 풀어 쓰지 않고 그대로 보인다. 그 줄의 꼴은 `남은 에픽 <n>(<번… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:128` | …않고 「옮긴 질문 없음」 한 줄을 그 에픽 이름과 함께 보인다. 옮김 대조 결과 전부(일치 · 어긋남 · 확인 못 함)를 그 에픽 이름과 함께 사용자에게 보인다 — 어긋남이 있으면 그 자리를 그 에픽… | 남긴다 | §9 — 뜻을 지키는 조건이 이 문장에 있고 원문이 남는 다른 곳이 없다 |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:140` | …hestrator · fail-closed · disclosure=옮김 대조 결과 전부(일치 · 어긋남 · 확인 못 함)를 그 에픽 이름과 함께 사용자에게 보인다 | 남긴다 | §9 — 뜻을 지키는 조건이 이 문장에 있고 원문이 남는 다른 곳이 없다 |

### `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md:36` | …`[spec-distill] 스위트 대조 — ` 로 시작하는 첫 줄을 결과 파일 `- 첫 줄:` 에 글자 그대로 옮기고, 종료 코드 · `판정:` 줄… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md:106` | …그 줄을 결과 파일의 `## 리더가 할 것` 에 글자 그대로 옮겨 적는다. … / …통합 리뷰 지적 전부를 「이 PR 이 고침」 · 「뒤 에픽이 고침」으로 나눠 결과 파일의 통합 리뷰 절과 PR 본문 인계 절에 적는다… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |

### `plugins/spec-distill/skills/epic-conductor/references/qg-review.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:84` | qg 의 차등 테스트가 다른 전체 테스트와 겹쳐 돌았으면 qg 가 낸 겹침 줄을 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:190` | …d` 의 「늘 싣는 것」 가운데 자리 · 임시 폴더 · 금지 · 스위트 잠금 줄을 그대로 싣고 아래 틀을 더한다. 자리 줄 가운데 에픽… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:229` | …「차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — …」)을 맥락 머리 바로 아래에 글자 그대로 보인다. 화면의 꼴은 아래 `### 결과 글`… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:243` | - **이 에픽이 하기로 한 것**은 로드맵 에픽 블록의 `- 의도:` 줄을 글자 그대로 옮긴다 — 줄이거나 다시 쓰지 않는다. | 남긴다 | §1의 4 경계 — 한 줄짜리 칸의 출처를 정한다(고쳐 쓰면 사실이 달라진다) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:247` | …담당자가 무엇이 빠지거나 줄어든 채 돌았다고 알리는 줄은 맥락 머리 바로 아래에 글자 그대로 보인다 — 위 `### 보내기` 아래 문단의… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:268` | …` 이고, 낮춘 이유 한 구절은 `lowered_reason` 의 첫 문장이다 — 줄이지 않는다. | 남긴다 | §1의 4 경계 — 한 줄짜리 칸의 출처를 정한다(고쳐 쓰면 사실이 달라진다) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:269` | …마지막 줄 바로 아래에 「낮춘 대로 뒀다 — 되올릴 것이 있으면 말한다」 한 줄을 글자 그대로 싣는다 — 담당자가 qg 의 「낮춘 지적」 질… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:302` | …ed` 이고 사유가 `trivia` · `scope-empty` 뿐이면 판정 줄을 그대로 보이고 끝낸다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:309` | …법 포함, 합쳐지기 전 지적 목록의 항목마다)을 보관 폴더의 파일에서 상태 파일로 글자 그대로 옮긴다. 돌려보내는 글의 목록은 `render… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:310` | …고, 지적마다의 처리는 그 세션의 결과 파일에서 읽는다. 보내는 글에 지적 목록을 글자 그대로 싣고(경로로 넘기지 않는다), 지적마다 처리… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:320` | …fix`)을 보관 폴더의 `findings-pre-merge.yaml` 에서 읽어 글자 그대로 싣는다 — 그 파일이 없으면 보관한 `resu… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:322` | …e-merge.yaml`(없으면 보관한 `result.md` 의 그 줄)에서 읽어 글자 그대로 싣는다 — 그 글을 `record` 의 `pi… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

### `plugins/spec-distill/skills/intent-sync/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/intent-sync/SKILL.md:24` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:47` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 회의를 시작하지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:83` | 제외합니다. brief §2 로 옮겨질 때 `source: verbatim`, ✎ 에 «Phase 0 확인». | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:108` | 원문이므로 `## 확산` 1번에서 `## 1. 원문` 의 **첫 항목**부터 요약 없이 옮긴다. | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:206` | 줄 나눔을 접지 않은 글자 그대로 `## 1` 끝(`## 2.… | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:603` | …stderr 로 낸 `[spec-distill]` 줄은 그 라운드 게이트 앞 글에 글자 그대로 싣고, 질문에는 `## degrade 채널`… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:771` | …thon3 "$SD/scripts/seed_review_log.py" append-verbatim "$AUDIT_ABS" --section… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:802` | …본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고, 선택지 설명 · 줄일 때의 규칙 넷 ·… | 걷는다 — 좁힘 | B24 를 본다 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1001` | …EED_BASE:-}) — 저자가 seed 를 고쳤는지 대조할 수 없다. seed 전문을 보이고 「이대로 둔다 / 멈춘다」를 물어라… | 남긴다 | §2 — 보이는 것이 그 게이트의 대상이고 뗄 꾸밈말이 없다 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1007` | - 공시 펜스가 낸 화면 글은 게이트 앞 글에 그대로 한 번 싣는다. 바뀐 문장은 하나도 빼지 않는다 — 화면 글을 줄이거나 고쳐 쓰지 않는… | 걷는다 — 꾸밈말 떼기 + 문장 지우기 | B27 를 본다 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1011` | …에 자기 평가를 더하지 않는다 — 근거는 이유 줄이다 — 화면 조립이 화면 글에는 전문을, 「그대로 둔다」 설명에는 질문 기준 길이… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1012` | …「되돌린다」 로 옮긴다 — 처분 펜스의 `PAIRS` 에 그 화면의 덩어리 번호를 하나도 빼지 않고 적는다. | 남긴다 | §1의 1 — 스크립트 · 펜스가 되읽는 글자 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1015` | …조립 실패 — 줄 전체를 보인다」 와 함께 덩어리의 줄 전체 꼴을 낸다 — 그것을 그대로 싣고, 그때 질문은 권장 없이 낸다(묶는 법과… | 걷는다 — 꾸밈말 떼기 | B28 를 본다 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1017` | …이 없으면(rc 3 — 원장이 정리됐다) 그 사실을 게이트 앞 글에 쓰고 seed 전문을 한 질문으로 | 남긴다 | §2 — 보이는 것이 그 게이트의 대상이고 뗄 꾸밈말이 없다 |

### `plugins/spec-distill/skills/reviewing-brief/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:6` | check_verbatim_coverage.py), assembles… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:208` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 이 라운드를 시작하지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:237` | vc_rc=0; python3 "$PR/scripts/check_verbatim_coverage.py" "$PAYLOAD"… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:240` | vc_want="- check_verbatim_coverage.py — exit ${vc… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:247` | *) echo "[spec-distill] 원문이 빠짐없이 옮겨졌는지 확인하지 못했다(check_ve… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:252` | …조 포함)를 건너뛰고 계속한다 — 사용자가 「검사 없이 계속」을 골랐다(check_verbatim_coverage rc ${vc_rc}).… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:255` | …고 멈춘다. 이때 `AskUserQuestion` 하나를 띄운다 — 질문 「원문이 빠짐없이 옮겨졌는지 확인하지 못했다. 어떻게 할까?… / …두 곳에 남긴다 — audit `## 4. 게이트 실행 기록` 에 `- check_verbatim_coverage.py — exit <rc>… / …날짜 YYYY-MM-DD>)` 줄을 더하고, degrade 원장에 record(`verbatim_coverage` / `completene… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:259` | …**단 `advisories` 가 비어 있지 않으면** 그 줄들을 record(`verbatim_coverage` / `completene… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:263` | …물 §6 의 표시(☑ · 🗣)가 상태 파일의 `source`(`chosen` · `verbatim`)와 다른 S 가 있다(첫 칸이 새 라벨인… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:267` | ¦ `4` ¦ 내부 오류 ¦ `3` 과 같다 + 오류 전문을 `--reason` 에 ¦ | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:339` | …다 — framing 리뷰 결정의 사용자 문구가 든 줄들이고, 첫 칸이 「원자료를 그대로 싣지 못함」 갈래면 원문 절과 질문 전체 절도… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:472` | …dispatch 직전에(재dispatch 포함) 아래 펜스를 돌려 그 stdout 전문을 탐지와 재비판의 | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:560` | 출력을 요약·전사 없이 verbatim 파일 `$STATE_DIR/critic-<… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:616` | 프레이밍을 흡수한다. 출력은 verbatim 파일(`recritic.txt`)로. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md:661` | …본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고, 선택지 설명 · 줄일 때의 규칙 넷 ·… | 걷는다 — 좁힘 | B26 를 본다 |

### `plugins/spec-distill/skills/roadmap-draft/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:20` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:43` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 로드맵을 잡지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:66` | ¦ 판결 줄 없음 · 그 밖 ¦ 출력을 그대로 보이고 멈춘다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:68` | …기록이 있다). `roadmap-entry: RESUME <무엇이 있는가>` 줄을 그대로 보이고 `AskUserQuestion` 하나로… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:154` | rc 0 이면 나온 `[spec-distill]` 줄을 그대로 보이고 `## 6. 커밋` 으로 간다. 생성기는… / …의 파일만 덮어쓴다(기록 밖의 파일은 건드리지 않는다). rc 1 이면 사유 줄을 그대로 보이고 사유로 가른다 — 생성기가 이번에 만든… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:156` | …그 줄을 읽지 못한 것이다(생성기의 빈틈) — 표를 고치지 않고 그 번호와 사유를 그대로 보이고 아래 「표로 고칠 수 없는 사유」 처럼… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:158` | …만들지 않은 파일의 덮어쓰기 거부 · 못 읽는 파일 — 상태 파일 포함)면 사유를 그대로 보이고 멈춘다. 표로 돌아가 반복하지 않는다.… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md:171` | …계 2 에서 푼 절대경로로 바꿔 돌리고, 나온 `[spec-distill]` 줄을 그대로 보인다. 넣는 것은 로드맵 폴더와 상태 파일(`… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:17` | …로로 바꿔 돌리고 나온 `[spec-distill]` 줄을(그 아래 파일 줄까지) 그대로 보인다. 펜스는 그 브랜치에서 기본 브랜치로 가… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:118` | …아직 보이지 않는다. 알림이 온 턴에 출력의 `[spec-distill]` 줄을 그대로 보이고 「머지 뒤」 대로 잇는다. 앞선 턴(먼저… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:200` | …드로 띄우지 않고 15초까지만 기다린다) 나온 `[spec-distill]` 줄을 그대로 보인 뒤 그 판결대로 잇는다. 펜스는 읽기만 한… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/skills/roadmap-status/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/roadmap-status/SKILL.md:16` | …ol_plane.py show` 가 만든다. 이 skill 은 그것을 한 번 돌려 그대로 보인다. | 걷는다 — 꾸밈말 떼기 | B35 를 본다 |
| `plugins/spec-distill/skills/roadmap-status/SKILL.md:22` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-status/SKILL.md:45` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다. 지도를 내지 않는다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/roadmap-status/SKILL.md:61` | 출력을 고치지 않고 그대로 보인다 — 첫 줄이 지금 상태다. 맨 끝에… | 남긴다 | B36 를 본다 — 사용자 2026-12-19 「되돌린다」 · §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/skills/spec-review/SKILL.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/spec-review/SKILL.md:27` | …evbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbre… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:46` | ¦ rc 3 (`[devbrew-deps] 멈춤 …`) ¦ 펜스 출력을 그대로 보이고 멈춘다 — 위 복귀 문장을 덧붙인다 ¦ | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:106` | 스위치 공시)이 있으면 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:158` | …ec-distill]` 줄들(읽은 트리 줄 · 쓸 수 없는 사유 · 복귀 문장)을 그대로 보이고 게이트 없이 끝낸다 — `### 대상 부… / …PROCEED` 면 그 앞 줄들(읽은 트리 줄 · 번호 대조 출력)을 사용자에게 그대로 보이고 리뷰를 시작한다 — 리뷰는 경로로 받은… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:174` | 후보가 없거나, 사용자가 고르지 않거나, 펜스가 멈추면(그 사유를 그대로 보인다) 아래 「대상 부재」로 끝낸다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:452` | …dispatch 직전에(재dispatch 포함) 아래 펜스를 돌려 그 stdout 전문을 탐지와 재비판의 | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:484` | 병렬). 리뷰어 i 의 출력을 요약·전사 없이 verbatim 파일 `$STATE_DIR/critic-<… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:514` | 프레이밍을 흡수한다. 출력은 verbatim 파일(`recritic.txt`)로. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:549` | …본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고, 선택지 설명 · 줄일 때의 규칙 넷 ·… | 걷는다 — 좁힘 | B25 를 본다 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:593` | …`label` 예산은 1–5 낱말이므로 압축은 필수다 — 렌더의 「고치면」 줄이 전문을 이미 내므로 라벨은 그 줄을 가리키는 손잡… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:606` | 출력을 그대로 보인다. 1단계가 있었으면 그것이 진행 쪽으로… | 걷는다 — 꾸밈말 떼기 | B37 를 본다 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:656` | …로 둔다」. 「접은 채로 둔다」면 접은 목록 그대로 2단계 게이트로 간다. 「참고 전부 보기」면 아래 펜스로 엔진 목록 전부를 요약 전문으로 보인다(박제된 표는 설계문서의 | 남긴다 | §2 — 사용자가 골라 펼치는 길 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:683` | …로 한 번호(`## 번호 대조` 표의 「기각」 행)의 수와 목록을 아래 펜스 출력 그대로 싣는다 — 로드맵 속 위치 줄들 바로 앞에.… | 걷는다 — 꾸밈말 떼기 | B38 를 본다 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:693` | …-` 가 아니면 아래 펜스를 돌려 출력을 게이트 앞 글의 맨 끝(질문 바로 앞)에 그대로 싣는다. 출력이 없으면(brief · 로드맵… | 걷는다 — 꾸밈말 떼기 | B39 를 본다 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:725` | …clare-related` 가 rc 0 이 아니면(묶지 못했다) 엔진이 낸 사유를 그대로 보이고, 채택한 결정이 없을 때와 같이 사용자에… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:776` | 그 아래에 다음 단계 줄에서 `@` 토큰을 뗀 나머지 문장을 그대로 보인 뒤 멈춘다(정본 `## 다음 단계 명령`… | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:779` | …력(지휘자가 넘긴다 — 지휘자 없이 이 세션에서 이어 갈 때만 친다)」 머리 아래 그대로 보인다 — 지휘자가 그 줄을 계획 agent 에… | 남긴다 | §1의 1 — 사용자가 그대로 칠 명령 줄 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:825` | …`approval_choice` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다. 판결이 무엇이든… | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:885` | …줄을 붙여 같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `plugins/spec-distill/skills/spec-review/SKILL.md:928` | 함께, 경고가 있으면 `경고 N개:` 뒤에 `advisory[]` 의 사실을 전부(쉬운 줄로, 사유 토큰은 괄호에) 싣는다. 남은 것은 있고 경고가 없으면 | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

### `plugins/spec-distill/templates/interview-audit-template.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/templates/interview-audit-template.md:66` | (steelman-builder 출력 verbatim. payload §5의 `verdict:`… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/templates/interview-audit-template.md:74` | > <builder 출력 verbatim — 다단락 가능> | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/templates/interview-audit-template.md:84` | > <builder 출력 verbatim — 다단락 가능> | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/templates/interview-audit-template.md:93` | - check_verbatim_coverage.py — <exit 0¦1… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `plugins/spec-distill/templates/interview-audit-template.md:126` | …1~Sn 전량을 갖고 이 절은 그 S2 이상의 같은 글자 사본이다 — `check_verbatim_coverage.py` 가 | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |

### `plugins/spec-distill/templates/interview-brief-template.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/templates/interview-brief-template.md:20` | source: verbatim          # verbatim(발화… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/spec-distill/templates/interview-brief-template.md:117` | …source.py place` 가 framing 기록의 원문 절과 질문 전체 절을 글자 그대로 싣고, 그 칸의 질문 문구 · 선택지 · 풀이… / …줄 · `### ` 구분 줄은 모델이나 저자가 쓴 줄이다. 원자료를 찾지 못했거나 그대로 싣지 못할 때만 seed 전문을 싣고 앵커 라… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |

### `plugins/spec-distill/templates/interview-seed-audit-template.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/templates/interview-seed-audit-template.md:17` | (사용자가 준 글 — 요청 · 생각 · 대화 로그 · 자료를 받은 글자 그대로 옮긴다. 질문 라운드에서 직접 적은 답도 | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/templates/interview-seed-audit-template.md:18` | 줄 나눔을 접지 않은 글자 그대로 이 절 끝에 덧붙인다(고른… | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `plugins/spec-distill/templates/interview-seed-audit-template.md:69` | `seed_review_log.py append-verbatim` 이 인용 블록으로 붙인다.) | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |

### `shared/docreview/references/reviewing-document.md`

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `shared/docreview/references/reviewing-document.md:18` | …의 출력은 문서별 상태 디렉토리의 `critic-<i>.txt`(i = 1…N)에 verbatim 으로 저장한다 — N 과 그 출처는 게이트… / …문에 함께 바뀐 절의 제목과 앵커만. 결정 이유는 싣지 않는다. 리뷰어마다 출력을 verbatim 파일로 저장한다. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `shared/docreview/references/reviewing-document.md:20` | …중화는 그 전제에 기대지 않는다). 제거를 가용성 분기 **안**에 두면 그 넷이 전부 우회한다 — 사용자가 끈 라운드가 「모델 다양성 정상」으로 보이는 것은 P21 위반이다(kill switc… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `shared/docreview/references/reviewing-document.md:26` | …그 외 아무것도 넣지 않는다(프레이밍 차단 — 결정 이유는 싣지 않는다). 출력을 verbatim 파일로. | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `shared/docreview/references/reviewing-document.md:31` | …코드로 끝나면(원장이 없다 · 기준 길이 값이 잘못됐다 등) 그 사유를 사용자에게 그대로 보이고, 질문은 `gate --render` 의… | 걷는다 — 좁힘 | B40 를 본다 |
| `shared/docreview/references/reviewing-document.md:42` | …`label` 예산은 1–5 낱말이므로 압축은 필수다 — 렌더의 「고치면」 줄이 전문을 이미 내므로 라벨은 그 줄을 가리키는 손잡… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `shared/docreview/references/reviewing-document.md:44` | …안이어야 한다. 칸의 표시가 「그대로」이고 완성된 설명도 기준 안이면 리뷰어 글을 그대로 싣고, 넘으면 줄인다. 줄이기 전 글은 「전문… | 남긴다 | §9 — 뜻을 지키는 조건이 이 문장에 있고 원문이 남는 다른 곳이 없다 |
| `shared/docreview/references/reviewing-document.md:48` | …타 칸에 「전문」(같은 뜻의 말 포함)을 쓰면 「전문」 줄이 가리키는 파일의 글을 그대로 보이고 같은 질문을 다시 띄운다. 다시 띄운 질… / …줄이 있다. 전문 파일을 쓰지 못한 라운드에는 `gate --render` 출력을 그대로 보인다. | 걷는다 — 꾸밈말 떼기(둘) | B42 를 본다 |
| `shared/docreview/references/reviewing-document.md:67` | …줄(참고 항목이 0 이면 `참고 항목은 없다 — 이번 라운드에 세어 봤다.` — 전부터 있던 절의 새 필수 지적이 있으면 그 수가 뒤에 붙는다)만 싣는다 — advisory 축이 공집합인 프로… | 범위 밖 | 낱말만 걸렸다 — 화면 지시가 아니다(이름 · 서술 · 다른 뜻) |
| `shared/docreview/references/reviewing-document.md:92` | …ope_refused`). 그 줄은 질문 재료의 「덧줄」로 나온다 — 질문 본문에 그대로 싣는다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |
| `shared/docreview/references/reviewing-document.md:94` | …엔진 결정 줄 · 목록 · 제목 표지로 시작하지 못한다(rc 2). 사용자 말은 그대로 싣되 한 줄로 접는다. 원장이 없으면(리뷰 전… | 남긴다 | §1의 2 — 사용자 말을 파일에 남기는 문장 |
| `shared/docreview/references/reviewing-document.md:101` | …쓴 것과 다르다)로 멈추면 거기서 멈춘다. 사용자에게 원장 경로와 복구 길 둘을 그대로 보이고, 원장을 손으로 고쳐 계속하지 않는다. | 남긴다 | §1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유) |

## B. 글자가 바뀌는 자리

「전」 · 「후」 는 ⟦ ⟧ 안의 글자다. 「후」 가 비어 있으면 그 글자를 지운다. 지운 자리에 다른 문장을 넣지 않는다.

### B1 · B2 — 뺐다(2026-12-19)

- `shared/style/plain-language.md` 는 E3(PR #459)이 지웠다 — 설계 §7 은 하지 않는다(승인 뒤 고침). 번호는 다시 쓰지 않는다.

### B3 · `plugins/spec-distill/references/conducting-step-5.md:11` — 걷는다 — 걸음 지우기

- 근거: 설계 §3 — 지금 이 줄은 `pr_confirm.py` 를 부르는 문장으로 바뀌어 있다(PR #396). 그 스크립트도 함께 없앤다(사용자 2026-12-19 · B49)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 설계문서 `## 지휘 기록` · 옮김 기록 파일(`relay-<번호>.md`) · PR 본문 `## qg 리뷰` 절 · team 형식의 INTENT.md 결정 기록
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦<줄 전체>⟧
  - 후: ⟦⟧

### B4 · `plugins/spec-distill/references/conducting-step-5.md:12` — 고친다

- 근거: 설계 §3 — 관문 문장은 남기고 제 불릿으로 세운다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 해당 없음 — 관문 문장은 글자 그대로 남는다
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다)
- 바꿈 1
  - 전: ⟦    team 형식이면 표시 없는⟧
  - 후: ⟦  - 남의 고침 확인: team 형식이면 표시 없는⟧
- 바꿈 2
  - 전: ⟦의 목록도 함께 싣는다 —⟧
  - 후: ⟦의 목록을 보인다 —⟧

### B5 · `plugins/spec-distill/references/conducting-team.md:16` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §4(같은 문장) · §2
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 옮김 기록 파일(`relay-<번호>.md`)
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦물음이 생기면 원문 그대로 보이고⟧
  - 후: ⟦물음이 생기면 보이고⟧

### B6 · `plugins/spec-distill/references/conducting-team.md:29` — 고친다

- 근거: 설계 §3 — 둘로 가른다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 설계문서 `## 판정` 절 · `## 구현 대조` 절 · 스위트 대조 결과 파일 · PR 본문 `## qg 리뷰` 절
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유))
- 바꿈 1
  - 전: ⟦`git diff`) · `ledger human-check⟧
  - 후: ⟦`git diff`)을 보이고, `ledger human-check⟧
- 바꿈 2
  - 전: ⟦의 출력을 고치지 않고 그대로 보인다 — 걸음 5 「승인 기록 다시 보이기」 의 `pr_confirm.py`(team 형식 `--spec <INTENT.md> --job <과제> --plan <n>`) 출력이 그것을 싣고, 리더는 그 출력을 그대로 보인다. 머지 앞 qg 의 사용자 답(`human-check` 은 사람 줄만 낸다)은 걸음 5 「승인 기록 다시 보이기」 의 두 형식 공통 문장대로 함께 보인다.⟧
  - 후: ⟦의 출력은 고치지 않고 그대로 보인다.⟧

### B7 · `plugins/spec-distill/references/conducting-team.md:34` — 고친다

- 근거: 설계 §3 — 불릿 이름
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦**승인 기록 다시 보이기.**⟧
  - 후: ⟦**남의 고침 확인.**⟧
- 바꿈 2
  - 전: ⟦의 「승인 기록 다시 보이기」 가 정한다⟧
  - 후: ⟦의 「남의 고침 확인」 이 정한다⟧

### B8 · `plugins/spec-distill/references/conductor-dispatch.md:45` — 고친다

- 근거: 설계 §4 — 처분 줄 글자를 설계가 정했다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 옮김 기록 파일 · 설계문서 `## 판정` 절 · AC 보고 파일
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦disclosure=하위가 돌려보낸 사람 자리 원문(쉬운 배경 뒤 늘 첨부) · 판정 목록 · AC 보고를 빠짐없이 사용자에게 보인다⟧
  - 후: ⟦disclosure=하위가 돌려보낸 사람 자리 · 판정 목록 · AC 보고를 사용자에게 보인다⟧

### B9 · `plugins/spec-distill/references/conductor-dispatch.md:60` — 걷는다 — 문장 지우기(둘)

- 근거: 설계 §4
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 옮김 기록 파일(`relay-<번호>.md`) — 받은 원문 · 띄운 질문 · 답 · 돌려보낸 글
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 1 — 다른 agent 가 대조하거나 되받는 글자)
- 바꿈 1
  - 전: ⟦ 원문은 늘 붙인다.⟧
  - 후: ⟦⟧
- 바꿈 2
  - 전: ⟦ 선택지 설명을 옮길 때 원문의 문장을 하나도 빼지 않는다 — 번역해도 문장 수를 지킨다.⟧
  - 후: ⟦⟧

### B10 · `plugins/spec-distill/references/conductor-dispatch.md:137` — 고친다

- 근거: 설계 §3 — 걸음을 가리키던 말
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦머지 전에 다시 보이기 앞에⟧
  - 후: ⟦머지 명령 줄을 내기 전에⟧

### B11 · `plugins/spec-distill/references/conductor-remote.md:39` — 고친다

- 근거: 설계 §3 과 같은 꼴 — 설계가 들지 않은 가리킴(달라진 자리)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦머지 전에 다시 보이기 앞에⟧
  - 후: ⟦머지 명령 줄을 내기 전에⟧

### B12 · `plugins/spec-distill/references/conducting-manual.md:14` — 걷는다 — 문장 지우기

- 근거: 설계 §4(같은 문장)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 옮김 기록 파일(`relay-<번호>.md`)
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦한 줄로만 쓰고, 원문은 늘 붙인다.⟧
  - 후: ⟦한 줄로만 쓴다.⟧

### B13 · `plugins/spec-distill/references/conductor-state-branch.md:62` — 고친다

- 근거: 설계 §3 — 걸음 이름
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 해당 없음
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 1 — 관문: 사용자가 받아들이는 대상이 그 출력이다)
- 바꿈 1
  - 전: ⟦머지 전 「승인 기록 다시 보이기」 가 그 목록을 싣는다⟧
  - 후: ⟦머지 전 「남의 고침 확인」 이 그 목록을 보인다⟧

### B14 · `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:177` — 고친다

- 근거: 설계 §3 — 앞 둘은 지운다
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: PR 본문 `## qg 리뷰` 절(`render --kind pr-body`)
- 바꿈 1
  - 전: ⟦ 승인 기록 다시 보이기의 qg 몫은 `render --kind approval` 이 상태 파일에서 짓는다.⟧
  - 후: ⟦⟧
- 바꿈 2
  - 전: ⟦ — 「qg 없음」 이고 상태 파일이 없으면 `approval` 만 짓는다⟧
  - 후: ⟦⟧

### B15 · `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:184` — 고친다

- 근거: 설계 §3 — 셋째는 「표시에 … 실린다」
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: PR 본문 `## qg 리뷰` 절
- 바꿈 1
  - 전: ⟦표시와 승인 기록 다시 보이기에 「qg 리뷰 없이 감⟧
  - 후: ⟦표시에 「qg 리뷰 없이 감⟧

### B16 · `plugins/spec-distill/skills/context-build/SKILL.md:168` — 걷는다 — 문장 지우기 + 꾸밈말 떼기

- 근거: 설계 §8(화면과 상태 파일이 같은 꼴) · §2
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: state 본문 `## R<n>` 의 «지금 이해» 아래
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§2 — 사용자가 골라 펼치는 길)
- 바꿈 1
  - 전: ⟦사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다 — 단 «추천: 없음⟧
  - 후: ⟦«추천: 없음⟧
- 바꿈 2
  - 전: ⟦그 원문을 그대로 보인다⟧
  - 후: ⟦그 원문을 보인다⟧

### B17 · `plugins/spec-distill/skills/context-build/SKILL.md:590` — 걷는다 — 문장 지우기

- 근거: 설계 §5
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: audit §3 `#### ST<N>` 블록(builder 출력 verbatim — `steelman.md` 119행)
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦builder 출력은 verbatim 으로 다룬다(약화·편집 금지). ⟧
  - 후: ⟦⟧

### B18 · `plugins/spec-distill/skills/context-build/references/finishing.md:281` — 걷는다 — 문장 지우기

- 근거: 설계 §8
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: brief §1 · 상태 파일 · audit(공시 줄이 읽는 파일)
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦이 순서로 보입니다. 접지 않습니다:⟧
  - 후: ⟦이 순서로 보입니다:⟧

### B19 · `plugins/spec-distill/skills/context-build/references/steelman.md:89` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §5
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: audit §3 `#### ST<N>` 블록
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦「막힌 결정」에 그대로 보이고⟧
  - 후: ⟦「막힌 결정」에 보이고⟧

### B20 · `plugins/spec-distill/skills/context-build/references/steelman.md:99` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §5 의 규칙(화면 쪽 꾸밈말) — 설계가 꼽지 않은 줄(달라진 자리)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: audit §3 `#### ST<N>` 블록
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦를 verbatim 으로.⟧
  - 후: ⟦를 보인다.⟧

### B21 · `plugins/spec-distill/skills/context-build/references/steelman.md:104` — 걷는다 — 문장 지우기

- 근거: 설계 §5
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: audit §3 `#### ST<N>` 블록
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦<줄 전체 + 뒤따르는 빈 줄 하나>⟧
  - 후: ⟦⟧

### B22 · `plugins/spec-distill/skills/context-build/references/steelman.md:145` — 걷는다 — 문장 지우기(괄호)

- 근거: 설계 §5
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: audit §3 `#### ST<N>` 블록
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦의례다(verbatim pass-through 로 무력화 방지).⟧
  - 후: ⟦의례다.⟧

### B23 · `plugins/spec-distill/skills/intent-sync/SKILL.md:225` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §8(분량에 상한이 없다는 문장)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음 — 분량 지시다
- 바꿈 1
  - 전: ⟦질문에도 라운드에도 분량에도 상한이⟧
  - 후: ⟦질문에도 라운드에도 상한이⟧

### B24 · `plugins/spec-distill/skills/intent-sync/SKILL.md:802` — 걷는다 — 좁힘

- 근거: 설계 §8(질문 재료) · §1 셋째 불릿 — 좁힌 글자는 계획이 정했다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 「전문」 줄이 가리키는 전문 파일 · 리뷰 원장
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦줄을 그대로 싣고, 선택지 설명⟧
  - 후: ⟦줄을 싣고(「상태」 · 「덧줄」 · 「전문」 줄은 글자 그대로), 선택지 설명⟧

### B25 · `plugins/spec-distill/skills/spec-review/SKILL.md:549` — 걷는다 — 좁힘

- 근거: B24 와 같은 문장
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 「전문」 줄이 가리키는 전문 파일 · 리뷰 원장
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦줄을 그대로 싣고, 선택지 설명⟧
  - 후: ⟦줄을 싣고(「상태」 · 「덧줄」 · 「전문」 줄은 글자 그대로), 선택지 설명⟧

### B26 · `plugins/spec-distill/skills/reviewing-brief/SKILL.md:661` — 걷는다 — 좁힘

- 근거: B24 와 같은 문장
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 「전문」 줄이 가리키는 전문 파일 · 리뷰 원장
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦줄을 그대로 싣고, 선택지 설명⟧
  - 후: ⟦줄을 싣고(「상태」 · 「덧줄」 · 「전문」 줄은 글자 그대로), 선택지 설명⟧

### B27 · `plugins/spec-distill/skills/intent-sync/SKILL.md:1007` — 걷는다 — 꾸밈말 떼기 + 문장 지우기

- 근거: 설계 §2 · §8
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$STATE_DIR/hunks.json` · 공시 기록(`.shown`) · seed 와 기준 사본
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦게이트 앞 글에 그대로 한 번 싣는다. 바뀐 문장은 하나도 빼지 않는다 — 화면 글을 줄이거나 고쳐 쓰지 않는다.⟧
  - 후: ⟦게이트 앞 글에 한 번 싣는다.⟧

### B28 · `plugins/spec-distill/skills/intent-sync/SKILL.md:1015` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §2
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$STATE_DIR/hunks.json` · seed 와 기준 사본
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦그것을 그대로 싣고⟧
  - 후: ⟦그것을 싣고⟧

### B29 · `plugins/spec-distill/skills/intent-sync/SKILL.md:1198` — 걷는다 — 걸음 지우기(둘째 자리)

- 근거: 설계 §8(같은 글 두 번 내기)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: audit `## seed 에서 덜어 낸 것` 표 · seed
- 바꿈 1
  - 전: ⟦두 줄류를 사용자에게 보이고, 같은 줄을 게이트 앞 글에도 다시 싣습니다.⟧
  - 후: ⟦두 줄류를 사용자에게 보입니다.⟧

### B30 · `plugins/quality-gates/skills/quality-pipeline/SKILL.md:860` — 걷는다 — 좁힘

- 근거: 설계 §6 — 알림 둘만 글자 그대로. 좁힌 글자는 계획이 정했다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$RV/synth.out` · `$RD/result.md`
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유))
- 바꿈 1
  - 전: ⟦블록을 **그대로** 보인다(요약 금지) — 본 커밋 · 끝점 · 경계 · 합친 트리가 이 판정의 대상이다.⟧
  - 후: ⟦블록을 보인다 — 본 커밋 · 끝점 · 경계 · 합친 트리가 이 판정의 대상이다. 범위 상태 줄(`status:`)과 `angles:` 블록의 빠진 리뷰어 줄(`absent(…)`)은 글자 그대로 보인다.⟧

### B31 · `plugins/quality-gates/skills/quality-pipeline/SKILL.md:861` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §6
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$RD/range-scope.txt`
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦를 그대로(요약 없이) 보인다⟧
  - 후: ⟦를 보인다⟧

### B32 · `plugins/quality-gates/skills/quality-pipeline/SKILL.md:862` — 고친다

- 근거: 설계 §6 — 여러 줄 본문만 모델이 정리한다. 영문 틀에 넣은 글자는 계획이 정했다(863행도 함께)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$RV/synth.out` · `$RD/result.md` · `$RD/differential.yaml`
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦- Show the output **verbatim**, preceded by⟧
  - 후: ⟦- Show the output, preceded by⟧
- 바꿈 2
  - 전: ⟦(863행) `## qg 판정 — not-certified (<reason>)`). If⟧
  - 후: ⟦(863행) `## qg 판정 — not-certified (<reason>)`): 여러 줄짜리 본문(지적 표 · 낮춘 지적 절 · 고칠 방법)은 정리해 보이고, 스크립트가 낸 그 밖의 줄 단위 출력은 글자 그대로 보인다. If⟧

### B33 · `plugins/quality-gates/skills/quality-pipeline/SKILL.md:877` — 걷는다 — 문장 지우기

- 근거: 설계 §6 — 통째 출력에 기댄 전제(877–878행)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: `$RD/result.md` 의 「낮춘 지적」 절 — 게이트가 전문 경로로 가리킨다
- 바꿈 1
  - 전: ⟦ 「낮춘 지적」 절은 위 원문 표면화로⟧
  - 후: ⟦⟧
- 바꿈 2
  - 전: ⟦(878행) 이미 보였다. `lowered: 0` 이면⟧
  - 후: ⟦(878행) `lowered: 0` 이면⟧

### B34 · `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1435` — 걷는다 — 걸음 지우기(둘째 자리)

- 근거: 설계 §6 · §8
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: `$RV/synth.out` · `$RD/result.md` — 같은 블록을 Step 4.5 가 먼저 보인다
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦<줄 전체>⟧
  - 후: ⟦⟧

### B35 · `plugins/spec-distill/skills/roadmap-status/SKILL.md:16` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §8(지도) · §2 의 본보기
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 로드맵 파일 · 기계 상태(지도는 `control_plane.py show` 로 다시 낸다)
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦한 번 돌려 그대로 보인다⟧
  - 후: ⟦한 번 돌려 보인다⟧

### B36 · `plugins/spec-distill/skills/roadmap-status/SKILL.md:61` — 남긴다(2026-12-19 에 되돌림)

- 처음 판정은 「걷는다 — 꾸밈말 떼기」 였다(⟦출력을 고치지 않고 그대로 보인다 — 첫 줄이⟧ → ⟦출력을 보인다 — 첫 줄이⟧). 근거는 「검사 불가」 · 경고 줄을 같은 문단의 할 일 줄과 공통 지침이 실어 나른다는 것이었다.
- 구현 담당자가 짚었다: 공통 지침은 E3 이 지웠고, 할 일 줄은 첫 「검사 불가」 사유와 첫 경고만 싣는다 — 경고가 여럿이면 둘째부터 실어 나르는 문장이 없다.
- 사용자 2026-12-19 「되돌린다 (권장)」: 이 문장은 원래 글자로 둔다. 부록 D(맞추기 출력 — 2026-12-08 「남긴다」)와 같은 처리다. 번호는 다시 쓰지 않는다.

### B37 · `plugins/spec-distill/skills/spec-review/SKILL.md:606` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §8(참고 목록)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 리뷰 원장(`advice-list`) · 설계문서 `### Deferred to plan`
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦출력을 그대로 보인다. 1단계가⟧
  - 후: ⟦출력을 보인다. 1단계가⟧

### B38 · `plugins/spec-distill/skills/spec-review/SKILL.md:683` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §8(목록)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 설계문서 `## 번호 대조` 표
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦아래 펜스 출력 그대로 싣는다⟧
  - 후: ⟦아래 펜스 출력으로 싣는다⟧

### B39 · `plugins/spec-distill/skills/spec-review/SKILL.md:693` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §8(지도)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 로드맵 파일 · 이웃 과제의 결정 기록
- PR 뒤: 이 줄은 두 식 모두에 더는 걸리지 않는다 — 같은 줄에 덧붙은 「…그 뒤의 글을 질문의 경고 줄에 그대로 잇는다」 의 「그대로 잇는다」 는 어느 식에도 없는 말이다(2026-12-19 구현 뒤 확인). 남는 몫은 남긴다(§1의 1 — 스크립트 · 펜스가 되읽는 글자: `channel_lines` 와 질문의 경고 줄)
- 바꿈 1
  - 전: ⟦(질문 바로 앞)에 그대로 싣는다⟧
  - 후: ⟦(질문 바로 앞)에 싣는다⟧

### B40 · `shared/docreview/references/reviewing-document.md:31` — 걷는다 — 좁힘

- 근거: 설계 §8(질문 재료) — 좁힌 글자는 계획이 정했다
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 「전문」 줄이 가리키는 전문 파일 · 리뷰 원장
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유))
- 바꿈 1
  - 전: ⟦이 순서로, 엔진이 낸 글자 그대로다 — 다시 쓰지 않는다.⟧
  - 후: ⟦이 순서로 싣는다 — 「상태」 · 「덧줄」 · 「전문」 줄은 엔진이 낸 글자 그대로다.⟧

### B41 · `shared/docreview/references/reviewing-document.md:46` — 고친다

- 근거: 공통 지침의 문장을 인용한 앞머리(Deferred 861ae671) — 인용한 원문은 E3(PR #459)이 지운 파일에 있었다. 글자는 계획이 정했다
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음 — 규칙 넷은 그대로 남는다
- 바꿈 1
  - 전: ⟦ 「스크립트·subagent 가 낸 원문은 고치지 않는다」의 예외는 이 자리의 두 칸(「고치면」 · 「그대로 두면」)뿐이다.⟧
  - 후: ⟦⟧

### B42 · `shared/docreview/references/reviewing-document.md:48` — 걷는다 — 꾸밈말 떼기(둘)

- 근거: 설계 §2 의 본보기(골라 펼치는 길은 남고 꾸밈말만 뗀다)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 전문 파일 · 리뷰 원장
- PR 뒤: 이 줄은 식에서 빠진다
- 바꿈 1
  - 전: ⟦파일의 글을 그대로 보이고⟧
  - 후: ⟦파일의 글을 보이고⟧
- 바꿈 2
  - 전: ⟦`gate --render` 출력을 그대로 보인다⟧
  - 후: ⟦`gate --render` 출력을 보인다⟧

### B43 · `plugins/spec-distill/README.md:435` — 고친다

- 근거: 설계 §3 — 사실대로 바꾼다(글 파일 식 밖)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: PR 본문 `## qg 리뷰` 절
- 바꿈 1
  - 전: ⟦마지막 확인은 머지 직전의 승인 기록 다시 보이기다 — 상태 파일의 사용자 답 · 「사용자가 남김」 처리 · 닫힘 사유가 거기 빠짐없이 다시 보여 꾸민 답이나 남김은 머지 명령 줄 앞에서 보이지만, 상태 파일에서 지워진 지적은 거기에도 보이지 못한다.⟧
  - 후: ⟦꾸민 답 · 남김 · 지워진 지적을 머지 앞 화면에서 드러내는 확인은 없다 — 사용자 답과 남긴 지적은 PR 본문 `## qg 리뷰` 절에 실린다.⟧

### B44 · `plugins/spec-distill/scripts/qg_review_file.py:134` — 고친다

- 근거: 설계 §3 — 걸음 이름을 든 주석(동작은 그대로)
- 읽는 쪽: 사용자(화면) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦ — 승인 기록 다시 보이기가 싣는다⟧
  - 후: ⟦ — `render` 의 답 줄이 싣는다⟧

### B45 · `plugins/spec-distill/references/conducting-manual.md:15` — 걷는다 — 꾸밈말 떼기

- 근거: 설계 §3 이 team 형식의 같은 문장(판정)을 「보인다」 로 꾸밈말만 떼게 했다 — 옛 형식의 같은 꼴(달라진 자리)
- 읽는 쪽: 사용자(화면)
- 원문이 남는 곳: 설계문서 `## 판정` 절
- PR 뒤: 이 줄은 식에 계속 걸린다 — 남는 몫은 남긴다(§1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유))
- 바꿈 1
  - 전: ⟦판정 목록은 멈추지 않고 그대로 사용자에게 보인다⟧
  - 후: ⟦판정 목록은 멈추지 않고 사용자에게 보인다⟧

- `plugins/quality-gates/skills/quality-pipeline/SKILL.md:863` 은 B32 로 식에 새로 걸린다 — 남는 몫은 남긴다(§1의 4 — 사용자가 읽는 줄 단위 알림(스크립트가 낸 판정 · 경고 · 멈춤 사유)).

### B46 · `plugins/spec-distill/references/conducting-step-5.md:4` — 고친다

- 근거: 설계 §3(승인 뒤 고침 2026-12-19) — 걸음 차례에서 지운 걸음의 이름을 뺀다
- 읽는 쪽: 지휘자 — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦ → 결과 대조 → 승인 기록 다시 보이기 → 머지 큐 · 보호 규칙⟧
  - 후: ⟦ → 결과 대조 → 머지 큐 · 보호 규칙⟧

### B47 · `plugins/spec-distill/README.md:185` — 걷는다 — 줄 지우기

- 근거: 설계 §3(승인 뒤 고침 2026-12-19) — 스크립트 목록에서 사라지는 스크립트의 줄
- 읽는 쪽: 사람(README) — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦<줄 전체 — `- \`scripts/pr_confirm.py …\`` 로 시작한다>⟧
  - 후: ⟦⟧

### B48 · `plugins/spec-distill/scripts/merge_prep.py:174` — 고친다(주석)

- 근거: 설계 §3(승인 뒤 고침 2026-12-19) — 사라지는 스크립트를 든 주석이다. 동작은 바뀌지 않는다
- 읽는 쪽: 코드를 읽는 사람 — 식에는 걸리지 않는다(C)
- 원문이 남는 곳: 해당 없음
- 바꿈 1
  - 전: ⟦(`pr_confirm.py` 가 qg 대상으로 쓰는 이름과 같다)⟧
  - 후: ⟦(머지 앞 qg 리뷰의 대상 이름과 같다)⟧

### B49 · `plugins/spec-distill/scripts/pr_confirm.py` — 지운다(파일)

- 근거: 설계 §3(승인 뒤 고침 2026-12-19 — 사용자 「스크립트까지 없앤다 (권장)」) — 걸음이 없어지면 부르는 글이 없다
- 읽는 쪽: 걸음 5 · team 지시서가 부르던 스크립트다
- 원문이 남는 곳: 이 스크립트가 모아 보이던 것은 그대로 파일에 있다 — 설계문서 `## 지휘 기록` · 옮김 기록 파일 · PR 본문 `## qg 리뷰` 절 · team 형식의 INTENT.md 결정 기록
- 테스트: `tests/test_pr_confirm.py` 를 함께 지운다(계획 T22). `tests/test_merge_prep.py` · `tests/test_repo_literals.sh` 의 닿는 줄은 계획 T23–T25 다

## C. 식 밖에서 더 찾은 자리

식 둘을 넓히지 않았다. 이 PR 이 고치는 파일을 읽어 같은 꼴을 더 찾았고, 글자가 바뀌는 것은 B 에 있다. 아래는 읽고 남기기로 한 것이다.

| 자리 | 글 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/spec-distill/skills/context-build/references/steelman.md:96` | 전제 목록 P1..Pn **그대로** → builder 의 `premise_list_challenge` | 남긴다 | §1의 1 — 같은 블록의 `[부착 P<n>]` 라벨이 그 전제 번호를 글자로 받는다 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:50` | 막는 지적은 원문까지 … 보관 폴더에서 다시 싣는다 | 남긴다 | 설계 §8 의 통로 여섯 — 대화 대신 보관 파일에서 읽는다 |
| `plugins/spec-distill/skills/epic-conductor/references/qg-review.md:266` | 쉬운 한 문장은 qg 지적의 `plain` 칸이고 … 지휘자가 다시 쓰지 않는다 | 남긴다 | §1의 4 경계 — 한 줄짜리 칸의 출처를 정한다 |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md:151` | 선택지를 원문 그대로(라벨에 표시를 더하지 않는다) 묻는다 | 남긴다 | §1의 1 — 옮김 대조가 라벨을 글자로 대조한다 |
| `plugins/spec-distill/skills/spec-review/SKILL.md:681` | 번호 대조 줄은 게이트 앞 글에 … 그대로 다시 싣고 | 남긴다 | 설계 §8 — 다른 턴의 다른 게이트(두 번 내기가 아니다) · `channel_lines` 가 받는다 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md:1008` | 펜스가 낸 「질문 묶음」 의 질문 · 선택지 라벨 · 설명 · 순서를 그대로 쓴다 | 남긴다 | §1의 1 — 처분 펜스가 고른 라벨을 받는다 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md:897` | 받은 글과 표의 번호를 보이고 한 번만 다시 묻는다 | 남긴다 | 설계 §8 의 통로 여섯 — `lowered-pick` 펜스 |

글자가 바뀌는 식 밖 자리: B7 · B10 · B11 · B14 · B15 · B23 · B29 · B33 · B41 · B43 · B44 · B46 · B47 · B48 · B49.

## D. 못 가름 — 닫음

판정: **남긴다** — 사용자 2026-12-08 「남긴다」(계획 검토). 아래는 물을 때의 글이다.

### `plugins/spec-distill/skills/epic-conductor/SKILL.md:69`

- 글: …실행 원장 · 지난 시간 · 자리 글을 차례로 돌고, 세션 번호는 스스로 읽는다. 이상이 없는 구간은 한 줄이고 이상이 있는 구간은 그 원문이 따른다 — 출력은 고치지 않고 그대로 보인다. `자리 — worktree 안에서…
- 왜 못 가르나: 맞추기 출력은 구간마다 한 줄인 상태 줄 묶음이면서(§1 의 4 — 줄 전부가 알림인 묶음) 스크립트가 지은 여러 줄짜리 글이기도 하다(§1 의 5 — 지도 · 목록). 설계 Files to Modify 는 이 파일에 「지도 꾸밈말」 을 들었지만 어느 줄인지 적지 않았다.
- 걷는 쪽이면: ⟦출력은 고치지 않고 그대로 보인다⟧ → ⟦출력을 보인다⟧. 멈춤 줄은 같은 절의 종료 코드 불릿(79–84행)이, 규모 줄은 108행이, 그 밖의 짧은 알림은 공통 지침의 「판정·개수·공시 줄은 … 그대로 쓰고」 가 실어 나른다(그 공통 지침은 2026-12-19 기준 없다 — E3 이 지웠다). 원문이 남는 곳은 기계 상태 · 실행 원장이다(명령을 다시 돌리면 같은 줄이 나온다).
- 남기는 쪽이면: 글자를 바꾸지 않는다. 종료 코드 0 인 실행에서 이상이 있는 구간의 원문(지울 줄 · 견줄 줄 같은 알림)을 글자 그대로 싣는 문장은 이것 하나다.
- 계획의 권고: 남긴다 — 종료 코드 0 인데 이상이 있는 구간의 알림을 글자로 실어 나르는 다른 문장이 없다.

## E. 역할 파일 행

| 자리 | 발췌 | 판정 | 읽는 쪽 · 근거 |
|---|---|---|---|
| `plugins/quality-gates/agents/code-recritic.md:76` | …된다. lower 의 `evidence` 는 사용자에게 보고서 「낮춘 지적」 절로 그대로 보이고 사용자가 되올릴지 고른다 — 무엇을 왜… | 범위 밖 | §1의 3 — 상태 · audit · 결과 파일에 쓰는 글 |
| `plugins/quality-gates/agents/security-reviewer.md:116` | …nvocation — use `project_dir` from your input verbatim. Re-resolution at agent… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/integration-reviewer.md:44` | - `<intents>` — 이 PR 과 함께 진행된 다른 에픽들의 설계문서 전문을 모은 파일 경로(`intents.md`).… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/relay-checker.md:7` | compares choices (count · order · labels verbatim, recommendation marks i… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/saturation-judge.md:44` | …번호 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim. | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/steelman-builder.md:35` | Output is consumed verbatim by context-build. | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/steelman-builder.md:81` | ## Output 형식 (이 형식을 정확히 준수 — context-build 가 verbatim 사용) | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |
| `plugins/spec-distill/agents/steelman-builder.md:119` | 3. **verbatim 계약**: 출력 전체를 context-bu… | 범위 밖 | §1의 3 — agent 에 보내는 글 · agent 정의 · 리뷰어 프로필 |

걷는 행이 없다 — 이 PR 은 역할 파일을 고치지 않는다.

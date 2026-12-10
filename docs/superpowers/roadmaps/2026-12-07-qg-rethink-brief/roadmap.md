---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-07-qg-rethink-brief-context.md
---

# qg 재검토 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 생성 파일 빼기
- 의도: 생성 파일이 리뷰 입력을 채워 리뷰가 얕아지는 일을, 설치한 레포가 따로 적지 않아도 qg 가 스스로 막는다
- 범위:
  - 한다: 기준 커밋 쪽 규칙으로 생성 파일을 알아봐 리뷰 입력에서 빼고 무엇을 뺐는지 결과에 남기기 · 변경이 스스로 붙인 표지로만 걸린 파일에는 표시만 달기 · 뺀 파일이 있을 때의 판정 정하기 · 생성 파일이 아닌 큰 diff 를 어떻게 다룰지 정하기
  - 안 한다: 탐지 리뷰어 교체 · 문서 비평 skill · 결과 파일의 도구 판 칸
- 의존: 없음
- 브랜치: feature/qg-generated-files
- 묶음: E1.md
- 경로 예약: plugins/quality-gates/scripts/doc_paths.py, plugins/quality-gates/scripts/review-diff.sh, plugins/quality-gates/scripts/verdict.py, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/tests/test_doc_paths.py, plugins/quality-gates/tests/test_review_diff.sh
- 크기: 중간
- 병렬: E2 와 병렬
- 순서 이유: 사용자가 정한 순서의 「확실한 수리」 — 재검토의 계기가 된 문제다

### E2 — 전송 끄기
- 의도: devbrew 가 부르는 codex · gh 의 사용 기록 전송을 끄는 일은 하지 않기로 한다
- 범위:
  - 한다: 하지 않기로 한 결정을 로드맵에 적기
  - 안 한다: codex · gh 호출에 끄는 설정 붙이기 · 끄는 법 안내 · superpowers 의 로고 불러오기 끄기 · codex 의 판 검사(E6)
- 의존: 없음
- 완료: 결정 기록
- 묶음: 없음
- 경로 예약: 없음
- 발화: S1 · S4 · S5 · S7 · S10 · S11 · S14 · S16 · S17 · S18 · S22
- 항목: C1 · C5 · C6 · C7 · D12 · D13 · D15 · D17 · D18 · D20 · D21 · D25 · OQ1 · OQ3 · OQ7 · OQ8 · OQ11 · OQ17 · OQ21 · OQ22 · OQ25 · RC6 · RC55 · RC58 · RC60 · RC85 · RC86 · RC87 · RC89 · K6 · K9 · «codex-config-advanced» · «codex-repo» · «gh-telemetry-docs» · «openai-cve-2026-19591» · «superpowers» · «레포»
- 크기: 작음
- 순서 이유: 사용자가 2026-12-09 E2 설계 대화에서 하지 않기로 정했다

### E3 — 결과 파일 기록 칸
- 의도: qg 결과 파일에 codex 가 돌았는지와 도구 판을 적는 칸은 더하지 않기로 한다
- 범위:
  - 한다: 하지 않기로 한 결정을 로드맵에 적기
  - 안 한다: 결과 파일에 codex 실행 여부 · 도구 판 칸 더하기 · PR 코멘트에 싣기
- 의존: 없음
- 완료: 결정 기록
- 묶음: 없음
- 경로 예약: 없음
- 발화: S1 · S5 · S7 · S11 · S16 · S17
- 항목: C1 · C5 · C6 · D13 · D15 · D18 · OQ1 · OQ7 · OQ9 · OQ11 · OQ23 · RC8 · RC46 · RC74 · RC116 · RC119 · RC127 · K15 · K17 · «레포»
- 크기: 작음
- 순서 이유: 사용자가 2026-12-09 에 하지 않기로 정했다 — 견주기 실행의 구성은 E4 가 자기 결과 문서에 적는다

### E4 — 과거 PR 로 재기
- 의도: 탐지 구성을 바꿀지 정할 근거를, 인상이 아니라 같은 과거 PR 에 두 구성을 돌린 결과로 만든다
- 범위:
  - 한다: 견줄 과거 PR 과 「더 낫다」 의 기준을 사용자와 정하기 · 지금 탐지 구성과 기본 리뷰의 로컬 단계를 같은 PR 에 돌려 견주기 · 보관된 실행 결과를 재료로 남기기 · 다른 모델 계열의 눈과 재비판의 효과를 잴 수 있는 만큼 재기 · 재현 입력 남기기
  - 안 한다: 잰 결과에 따른 교체 · 플러그인 코드 바꾸기
- 의존: E1
- 브랜치: feature/qg-replay-measure
- 묶음: E4.md
- 경로 예약: docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md
- 크기: 큼
- 순서 이유: 사용자가 정한 순서 「확실한 수리 먼저, 재기는 따로」 — 수리가 든 qg 로 재야 기준선이 흔들리지 않는다
- 흐름: 조사 — 견줄 과거 PR 과 정답 기준을 사용자와 정한 뒤 두 구성을 같은 PR 에 돌려 결과와 재현 입력을 남긴다
- 산출물: docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md

### E5 — 탐지 교체와 남은 기능의 처분
- 의도: 잰 결과로 탐지 자리를 그대로 둘지 바꿀지 정하고, 자체 보안 리뷰어와 앱 걷기를 남길지 덜어 낼지 정해 유지 부담을 줄인다
- 범위:
  - 한다: 탐지 리뷰어 구성 정하기(그대로 · 기본 리뷰 · 그 밖) · 「최근 활동」 잣대 정하기 · 자체 보안 리뷰어와 앱 걷기의 처분 · 기본 리뷰를 다시 볼 때 정하기 · 잰 결과가 낮을 때 남길 넷을 다시 열지 정하기
  - 안 한다: PR 코멘트 게시를 기본 리뷰로 옮기기 · 비밀값 스캔과 범위 모드 덜어 내기 · 문서 비평 skill · 기본 리뷰의 클라우드 단계
- 의존: E4
- 브랜치: feature/qg-detector-rework
- 묶음: E5.md
- 경로 예약: plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/agents/security-reviewer.md, plugins/quality-gates/dependencies.md, shared/deps/check_deps.py, plugins/spec-distill/skills/epic-conductor/references/qg-review.md
- 크기: 큼
- 순서 이유: 교체는 재기의 결과가 있어야 설계할 수 있다

### E6 — 판 제약 걷어내기
- 의도: devbrew 가 기대는 도구 · 플러그인에 판 제약을 두지 않는다 — 확인한 적 없는 「필요 판」 을 알리는 틀린 정보를 없애고, 없으면 설치하라고 알리는 것만 남긴다
- 범위:
  - 한다: 의존 표의 최소 판 · 잰 날짜 칸과 판을 견주는 진입 검사 지우기 · 판을 재는 명령 지우기 · codex 의 판 검사(최소 판 · 알려진 고장 판) 지우기 · 「모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다」 를 플러그인 작성 문서에 원칙으로 적기 · 훅이 쓰는 Python 의 최소 판(3.12) 지우기 · codex 를 올리라는 안내의 판 숫자 지우기
  - 안 한다: 없을 때 설치하라고 알리는 것 없애기 · 결과 파일의 도구 판 칸(E3)
- 의존: 없음
- 브랜치: feature/drop-version-floors
- 묶음: E6.md
- 경로 예약: shared/deps/check_deps.py, plugins/quality-gates/dependencies.md, plugins/spec-distill/dependencies.md, plugins/project-init/dependencies.md, docs/plugin-authoring.md, shared/codex/detect_codex.sh, shared/python/devbrew-python.sh, plugins/project-init/scripts/devbrew-python.sh, shared/codex/runner_common.sh
- 크기: 중간
- 병렬: E1 과 병렬
- 순서 이유: 사용자가 2026-12-09 설계 대화에서 정했다 — 판 제약은 틀린 정보를 준다

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 지휘자 없이 진행하려면 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

- E2 · 결정 · 2026-12-09 · 「텔레메트리를 끄는 에픽은 그냥 하지 말자」
- E3 · 결정 · 2026-12-09 · 「e3은 안할거야」

## 재분해 이력

### 2026-12-08 · 처음 로드맵
- 원문:
  - 「승인」

### 2026-12-09 · 판 제약 걷어내기를 새 에픽(E6)으로 더하고, E2 는 최소 판을 올릴지 정하는 대신 codex 의 판 검사를 지운다 — E2 설계 대화에서 사용자가 판 제약을 두지 말라고 정했다
- 바뀜: 바뀐 에픽 E2 · 새 에픽 E6 「판을 꼭 둬야해?」 · 「설치하라는거만 두면 안되나」 · 「아니 판 제약을 두지 말라고 그냥 지워」 · 「2」 · 「안되면 모델이 알아서 대처 할거야 모든걸 다 대비하지 않아도 돼」 · 「오히려 잘못된 정보를 주고 있는 거야 이거는 원칙으로 나중에서 devbrew에서 이어질 수 있게 해줘」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「판을 꼭 둬야해?」
  - 「설치하라는거만 두면 안되나」
  - 「아니 판 제약을 두지 말라고 그냥 지워」
  - 「2」
  - 「안되면 모델이 알아서 대처 할거야 모든걸 다 대비하지 않아도 돼」
  - 「오히려 잘못된 정보를 주고 있는 거야 이거는 원칙으로 나중에서 devbrew에서 이어질 수 있게 해줘」
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-09 · 전송 끄기(E2)는 하지 않기로 한다 — E2 를 결정으로 닫고, codex 의 판 검사 지우기는 E6 으로 옮기고, E4 는 E2 를 기다리지 않는다
- 바뀜: 바뀐 에픽 E2 · E4 · E6 「이거는 텔레메트리를 끄는 에픽인건가?」 · 「텔레메트리를 끄는 에픽은 그냥 하지 말자」
- 원문:
  - 「이거는 텔레메트리를 끄는 에픽인건가?」
  - 「텔레메트리를 끄는 에픽은 그냥 하지 말자」

### 2026-12-09 · 결과 파일 기록 칸(E3)은 하지 않기로 한다 — E3 을 결정으로 닫고 E4 는 E1 만 기다린다
- 바뀜: 바뀐 에픽 E3 · E4 · E6 「e3은 안할거야」
- 원문:
  - 「e3은 안할거야」

### 2026-12-09 · 훅이 쓰는 Python 의 최소 판(3.12)도 E6 에서 지운다 — E6 의 범위와 경로 예약을 넓힌다
- 바뀜: 바뀐 에픽 E6 「지워」
- 원문:
  - 「지워」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: (묶음 밖 — 생성 파일로 따로 물음) 생성 파일 문제가 기본 리뷰로 옮기면 사라진다고 본다. 기본 리뷰 문서에도 생성 파일 제외 · 크기 한도가 없고, 입력이 길어지면 성능이 떨어진다는 측정은 도구를 가리지 않는다. 교체 결정 안에서 이 문제가 답 없이 닫힐 수 있다 — «code-review-local» · «context-rot» · «arxiv-2510-05381»
- K2 — 위험 — 숨은 가정: (묶음 — 상류가 바뀐다) 기본 리뷰는 고정된 기능이라 맡기면 유지 부담이 준다고 본다. 본문이 디스크에 없어 판을 고정하거나 테스트할 수 없고, 2026년에 이름 · 스스로 시작하는 방식 · 보고 범위가 바뀌었다. 유지 부담이 「고정할 수 없는 상류를 따라가는 부담」 으로 바뀐다 — «code-review-local» · «cc-changelog»
- K3 — 위험 — 숨은 가정: (묶음 — 효과를 잰 적 없다) 남길 넷은 효과가 증명된 기능이라 형태만 옮기면 된다고 본다. 넷 모두 측정이 아니라 기능 목록으로 보존 대상이 됐고, 다른 계열 리뷰어와 출처 가리기의 효과는 바깥 연구가 엇갈린다 — «arxiv-2610-01471» · «copilot-review-blog» · «arxiv-2611-18616» · «arxiv-2512-05379»
- K4 — 위험 — 숨은 가정: (묶음 — 효과를 잰 적 없다) 리뷰 품질은 qg 와 바깥 후보를 나란히 읽으면 견줄 수 있다고 본다. 같은 데이터로 재지 않으면 「어느 쪽이 완성도가 높은가」 는 문서와 별 개수의 인상 비교가 된다 — «arxiv-2606-15689» · «martian-bench»
- K5 — 위험 — 숨은 가정: (묶음 — 멈춘 상류가 통과한다) 회사 소유면 관리되고 개인 소유면 위험하다고 본다. 조직 소유인 codex 플러그인은 다섯 달째 커밋이 없고 개인 계정인 superpowers 는 활발하다. 소유로 거르면 멈춘 상류가 회사 이름 뒤로 통과한다 — «codex-plugin-cc»
- K6 — 위험 — 숨은 가정: (묶음 밖 — 사용 기록 전송으로 따로 물음) 사용 기록 전송은 설정 하나로 끄면 꺼진 채로 남는다고 본다. gh 는 판이 오르며 기본값이 켜짐으로 바뀌었고 확장 기능은 끄는 변수 밖이다. 플러그인이 자기 하위 프로세스에서만 끄면 사용자가 직접 쓰는 gh · codex 는 그대로 보낸다 — «gh-telemetry-changelog» · «gh-telemetry-docs» · «codex-config-reference»
- K7 — 위험 — 숨은 가정: (묶음 — 상류가 바뀐다) 오늘 한 번 조사한 결론이 실행 기간 동안 유효하다고 본다. 기본 리뷰만 해도 몇 주 단위로 범위와 이름이 바뀐다. 다시 볼 때를 정하지 않은 교체 표는 금방 낡는다 — «code-review-local»
- K8 — 위험 — 숨은 가정: (묶음 밖 — 뒤 조사가 더함) 생성 파일 표지는 믿을 수 있다고 본다. 파일 안 표지와 `.gitattributes` 속성은 리뷰 대상 변경이 스스로 붙일 수 있어, 표지만 믿고 빼면 리뷰 대상이 자기 리뷰 범위를 정한다. 문서 경로 제외에는 이를 막는 장치가 이미 있다 — «phorge-changeset-engine» · plugins/quality-gates/scripts/doc_paths.py(RC91) [RC91 → OQ15]
- K9 — 위험 — 숨은 가정: (묶음 밖 — 뒤 조사가 더함) 호출에 끄는 설정 하나를 넘기면 codex 가 밖으로 내는 요청이 모두 꺼진다고 본다. 확인된 것은 지표와 분석 이벤트 둘이고, 시작할 때의 업데이트 확인 · 로그인한 작업공간의 관리 설정 받기 · 사용자 설정에 적힌 내보내기를 덮는지는 확인하지 못했다 — «codex-config-advanced» · «codex-updates-rs»
- K10 — 위험 — 숨은 가정: (묶음 밖 — 뒤 조사가 더함) 과거 PR 을 다시 돌리면 깨끗한 정답이 나온다고 본다. 고친 커밋의 주석 · 테스트가 답을 흘리고(레포의 첫 재생이 그랬다), 정답 목록에 없는 진짜 지적은 거짓 양성으로 세지며, 모델이 맞대면 판정 모델에 따라 점수가 달라진다 — docs/superpowers/specs/2026-10-09-qg-v10-c2-replay-record.md(RC122) · «martian-bench» · «fin-pr-approval» [RC122 → OQ13 · OQ18]
- K11 — 위험 — 실패 양식: (묶음 밖 — 반대 논거 절차에서 다룸) 잡종 파이프라인. 탐지는 기본 리뷰, 차등 테스트 · 재비판 · 판정 줄은 qg 에 남아 둘을 잇는 접착 코드(글로 나온 지적을 구조로 바꾸는 파서)가 새로 생기고 유지 부담이 오히려 는다 — «code-review-local»
- K12 — 위험 — 실패 양식: (묶음 — 상류가 바뀐다) 상류의 조용한 범위 축소. Claude Code 자동 업데이트 하나로 탐지 범주가 빠져도 레포 테스트는 계속 통과한다. 본문이 디스크에 없어 락이나 변이로 잡을 대상이 없다 — «cc-changelog»
- K13 — 위험 — 실패 양식: (묶음 — 옮기는 중에 깨진다) 차등 테스트를 단순 재실행이나 「기준에서도 깨지면 무시」 로 줄여 진짜 회귀를 놓친다. 반대로 지키면 가장 손이 많이 가는 부분이 집에 남는다 — «arxiv-2401-15788» · «deflaker»
- K14 — 위험 — 실패 양식: (묶음 — 옮기는 중에 깨진다) 교체 과정에서 재비판 단계가 떨어져 나가고 탐지 결과의 합집합만 남아 거짓 양성이 는다 — «arxiv-2509-01494» · «arxiv-2601-19072»
- K15 — 위험 — 실패 양식: (묶음 — 옮기는 중에 깨진다) qg 를 없애거나 결과 파일의 글자를 바꿨더니 에픽 지휘자의 머지 관문이 전부 닫힌다. 지휘자는 결과 파일의 판정 절이 없으면 「얻지 못함」 으로 읽는다 — plugins/spec-distill/scripts/qg_review_archive.py(RC74) · «hyrums-law» [RC74 → OQ9]
- K16 — 위험 — 실패 양식: (묶음 — 효과를 잰 적 없다) 다른 모델 계열의 눈이 구독 한도로 자주 꺼지는데 그 가동률이 보존 결정에 들어가지 않는다. 이번 의도 싱크에서도 codex 호출 3회가 모두 한도로 실패했다 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md(RC76) [RC76 → OQ18]
- K17 — 위험 — 실패 양식: (묶음 밖 — 뒤 조사가 더함) 재기 전에 재료가 사라진다. 보관된 qg 실행 결과 102건이 git 이 무시하는 정리 대상 폴더에만 있고, 결과 파일에는 codex 가 돌았는지 · 어느 도구 판이었는지 칸이 없어 남아 있어도 구성별로 가를 수 없다 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md(RC116) · plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md(RC119) [RC116 → OQ13 · OQ23]

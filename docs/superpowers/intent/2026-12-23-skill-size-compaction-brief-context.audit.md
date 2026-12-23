---
type: context-audit
payload: 2026-12-23-skill-size-compaction-brief-context.md
created_at: 2026-12-23
session_id: 33788a47-be7e-45da-996d-727422d3e3f1
source: spec-distill context-build
---

# skill 크기와 자동 압축 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 원문의 「크기가 너무 큼」 · 「auto compact 도 고려」 · 「업무 단위로 맥락이 잘되게」 (@S1 · @S20)
- floor:landscape — closed — 바깥 방식 넷을 가져오기로 처분 (@S22)
- floor:skepticism — closed — ST1 판정 보완 (@S13)
- floor:blind_spot — closed — 맹점 조사의 위험 넷을 설계가 다루기로 처분 (@S16)
- floor:open_questions — closed — 남은 셋을 열린 채 설계로 넘기기로 확인 (@S23)
- derived:internal_research — closed — 레포 주장이 처음 나왔다; (@S12 · @S14)
- derived:압축을 넘는 실행 상태 — closed — 글이 남아도 대화에만 있는 값이 사라지면 못 잇는다 (RC5 · RC6); (@S24 · @S18) (재개방 2회 — 리뷰어 agent 가 리뷰 단계에서 검사받는 레포의 코드를 돌린다)
- derived:옮긴 뒤 동작이 같다는 증명과 완료 확인 — closed — 동작 유지를 약속했고 테스트가 SKILL.md 의 펜스를 뽑아 돌린다 (RC12); (@S11 · @S16)
- derived:skill 사이 넘어감 — closed — 사용자가 S8 로 물었다; (@S12)

## 2. Budget

- 질문 라운드: 8 · agent dispatch: 11 · coverage-mapper 1 · codex 실호출: 4 (성공 3)
- 조사 호출 9/60 (장치별: 커버리지 1 · 맹점 2 · 반론 1 · 레포 조사 3 · 만든 조사 2 · 본체 직접 8)
- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S25) — 마지막 판정 아직

## 3. Steelman 원문

#### ST1 — 여덟을 모두 단계 파일로 나눌지, 한도를 넘는 둘만 나눌지
- dispatch 입력: goal S1 · 전제 P1 첫째 목적은 압축 뒤에도 끝까지 가는 것(S1) · P2 20,000자 한도는 다시 걸릴 수 있다(orchestrator 도출) · P3 단계 파일을 압축 뒤 다시 읽는다(orchestrator 도출) · P4 세 플러그인의 skill 전부가 대상(S2) · P5 동작은 그대로(의도 맞추기 Q4) · 제약 S1~S12
- builder 출력(verbatim):

```yaml
case_for_alternative:
  statement: "지금 60,000자 한도를 넘는 quality-pipeline 과 spec-review 만 나누고, 나머지 여섯은 본문 앞머리에 압축 뒤 할 일만 적고 단계 글을 본문에 둔다."
  strongest: >
    목표는 압축 뒤에도 끝까지 가는 것이다. 압축을 넘어 하니스가 다시 실어 주는 것은 skill 본문뿐이고, Read 로 읽은 파일은 경로만 남는다.
    이 기계의 2.1.347~2.1.354 에서 잘린 41건은 모두 60,000자였다. 그래서 여섯의 단계 글은 지금 통째로 돌아온다. 이 글을 파일로 옮기면
    «반드시 있는 글» 이 «모델이 다시 읽어야 있는 글» 로 바뀐다. 다시 읽기는 보장되지 않는다. 가장 잘된 선례인 지휘자도 126구간 중 10구간은
    읽지 않았고, superpowers #2481 의 두 보고에서는 본문이 잘린 뒤 모델이 스스로 다시 읽지 않아 한 작업이 수리 라운드를 18번 넘게 돌았다.
    넷(artifact-critique · roadmap-draft · intent-sync · project-init)은 20,000자를 약 360~3,800자만 넘는다. 이 정도에 단계 파일 구조를 들이면
    얻는 것보다 새로 생기는 실패가 크다. SkillJuror 에서도 나눈 배치의 평균 이득은 +4.1%p(±6.0)로 0 을 포함했고, 저자들은 제약이 많은 일에는
    한 파일이 나을 수 있다고 적는다. 고칠 파일 · 테스트 · 겹치는 브랜치도 여덟에서 둘로 준다.
case_for_current:
  strongest: >
    60,000자는 약속된 값이 아니다. 공식 문서는 지금도 skill 마다 앞 5,000토큰이라고 적는다. 공개 이슈 #117522 는 같은 판 · 같은 모델의 한 프로세스
    안에서 20,000자와 60,000자가 오갔고 무엇이 바꾸는지 모르며 Anthropic 답이 없다고 보고한다. 20,000자가 다시 걸리면 reviewing-brief 는 약 36,000자,
    context-build 는 약 20,000자를 잃는다. 대안은 이때 뒤 단계를 말없이 빠뜨리고, 원안은 본문이 통째로 남아 어느 파일을 읽을지 안다.
    잘린 본문의 실패는 추측이 아니다. superpowers #2481 에서 다섯 번 상한이 22,573자째에 있어 매번 잘려 나갔고, 모델은 그 사실을 몰랐다.
    그 저장소가 고른 수리도 원안과 같다(32,358자 → 19,391자, 상황별 글은 references/ 로). 레포 안 선례인 지휘자도 작은 본문 + 지시서로
    126구간 중 116구간에서 다시 읽었다. 공식 저술 안내는 500줄이 가까우면 나누고, 단계가 많으면 파일로 빼 그 일에 맞는 파일을 읽게 하라고 한다.
    다시 싣는 양도 준다. context-build · reviewing-brief · spec-review 를 부른 세션은 60,000자 한도에서 압축마다 약 156,000자를 다시 싣는데,
    셋을 20,000자 안으로 줄이면 60,000자 아래다. 사용자가 고른 S2 · S5 · S7 과도 맞는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  어느 전제도 반증되지 않았다. 다만 고쳐 쓸 전제 하나, 좁게 옮겨진 전제 하나, 빠진 전제 넷이 있다.

  1. P3 은 조건 없는 사실처럼 적혀 있다. 근거가 받치는 것은 「대개 다시 읽는다」 까지다.
     - 지휘 구간 126 중 10 은 지시서도 본문도 다시 읽지 않았다(상태 파일 RC36). 그 열이 읽을 필요가 있던 구간인지, 단계를 빠뜨렸는지는 재지 않아 반증으로 세지 않았다.
     - 116 은 「지시서나 본문」 을 읽은 수다. «하던 단계의 그 파일» 을 읽은 수가 아니다.
     - superpowers 의 10/10 은 짧고 깨끗한 맥락의 값이고, 저자가 긴 세션의 실패를 재현한 것이 아니라고 밝힌다.
     - 바꿔 쓸 문장: 「본문에 언제 어느 파일을 읽을지가 남아 있으면 대개 다시 읽는다. 단계 한가운데의 압축에서는 아직 재지 않았다.」
     - S11 의 「단계 한가운데 압축」 확인이 이 전제를 가르는 시험이다.

  2. P4 는 사용자가 수락한 범위보다 좁다. 의도 맞추기 Q3 은 「SKILL.md 만이 아니라 실행 중에 모델이 읽는 reference 까지」 였다. 기록의 어림값으로 team-files.md 는 41,752토큰, finishing.md 는 24,244토큰이다. 단계 파일의 크기 기준은 S2 에도 전제에도 없다.

  3. 빠진 전제 — 「20,000자」 는 파일이 아니라 실제로 실리는 글에 걸린다. 치환과 인자로 늘어난 몫이 roadmap-draft 2,260자(20,058 → 22,318), context-build 1,811자, intent-sync 682자였다(RC22 · RC29). 파일로 20,000자를 맞추면 실린 글은 넘는다. 늘어나는 몫은 설치 경로 길이에 따라 사용자마다 다르다.

  4. 빠진 전제 — 본문을 줄이는 것과 단계 글을 옮기는 것은 다른 일이다. 20,000자를 조금 넘는 넷은 갈래 글과 이미 지난 진입 글만 옮겨도 기준에 든다. trigger 가 말한 손해(지금 남는 단계 글이 사라짐)는 나누기 자체가 아니라 «무엇을 옮기나» 에 달렸다.

  5. 빠진 전제 — 본문이 다시 붙는다. 크기와 상관없이 안 붙는 경우가 있다. #94564 는 재개한 프로세스의 첫 압축에서 붙지 않는다고 여러 판에서 보고한다(원인 분석은 사용자들의 것이다). 이 기계는 2.1.345 부터 0/106 이다. 작은 한도의 합계는 약 100,000자라 20,000자짜리 다섯이면 찬다. 본문을 20,000자 바로 아래로 줄이는 것은 이 합계를 덜어 주지 않는다(추론).

  6. 빠진 전제 — 모델이 skill 을 다시 부를 수 있다. S9 는 「다시 부를 명령」 을 남긴다. project-init 은 `disable-model-invocation: true` 라 모델이 Skill 도구로 부를 수 없고 진행 파일도 없다. 이 skill 만은 사용자가 칠 명령이나 SKILL.md 를 Read 할 경로로 적어야 한다.

  대안은 S2(여덟을 고친다) · S5 · S7 을 다시 여는 길이다. S2 를 고를 때 사용자는 「어느 쪽일지는 미리 알 수 없습니다」 를 듣고 작은 쪽을 골랐다. 반면 60,000자 한도에서는 여섯의 단계 글이 지금 통째로 남는다는 점은 그 질문에 없었다. 아래 추천은 S2 · S7 을 그대로 두지만, 작은 넷에서 「단계의 글은 파일에」(S5)를 「들어가면 본문에 둔다」 로 읽는다. 이 읽기는 사용자에게 보여야 한다.
recommendation: refined
refined_takes: |
  - 여덟 모두 20,000자 안(S2), 여덟 모두 실제 압축 확인(S7), 글로만 되찾기(S9).
  - 옮길 글은 «압축될 때 아직 필요한가» 로 고른다. 먼저 옮길 것은 드물게 타는 갈래와 한 번 지나면 끝나는 진입 글이다. 여러 번 도는 순환과 지금 단계의 글은 본문에 남긴다.
  - 작은 넷은 이것만으로 기준에 든다(아래는 본문을 읽은 어림이고 글자 수를 재지 않았다).
    - intent-sync — 워크트리 절
    - roadmap-draft — 「되돌아가는 길」
    - artifact-critique — 진입 게이트 E1~E3 의 자세한 글과 codex 사유 풀이. 「## 루프」 는 본문에 남긴다.
    - project-init — 4c 의 S2 · S4 갈래와 헌장 갈래
  - 큰 넷(quality-pipeline · spec-review · reviewing-brief · context-build)은 단계 파일로 나눈다. 다시 읽기를 받치는 글은 이렇게 둔다.
    - 본문 맨 앞의 짧은 표에 «지금 단계 → 읽을 파일» 을 둔다.
    - 「압축 뒤에 읽는다」 만이 아니라 「이 단계나 라운드를 시작할 때마다 읽는다」 로 적는다. superpowers 가 고른 꼴이다.
    - 어겨서는 안 되는 규칙 · 상한 · 끄기 스위치는 본문에 남긴다.
    - 단계 파일은 SKILL.md 에서 한 번에 닿게 하고, 한 번의 Read 로 다 읽히는 크기로 둔다.
  - 크기는 치환이 끝난 글로 재고 여유를 둔다.
  - 순서(OQ4):
    1. spec-review 를 첫 덩어리로 한다. 지금 실제로 잘리고 라운드 원장이 이미 디스크에 있다. PR #496 이 머지된 뒤, 지휘 맥락 경제 E4 의 남은 계획과 시점을 맞춰 시작한다. 고치기 전 판과 견주고 단계 한가운데 압축을 여기서 먼저 잰다.
    2. quality-pipeline 은 #496 뒤에 한다. 글 나누기와 이어 가기(S6 · S10)를 다른 PR 로 가른다. qg-rethink E5 가 같은 파일을 예약했으니 어느 쪽이 먼저인지 그 로드맵과 정한다.
    3. reviewing-brief 와 context-build 는 1 의 결과를 본 뒤에 한다. 하던 단계의 파일을 다시 읽지 않는 일이 나오면 멈추고 S2 를 이 둘에 그대로 둘지 사용자에게 묻는다. 지금 한도에서 단계 글을 잃을 위험이 새로 생기는 것은 주로 이 둘이다.
    4. intent-sync · artifact-critique · project-init 은 두 로드맵의 경로 예약에도 #496 의 파일 목록에도 없어 1 과 나란히 갈 수 있다. roadmap-draft 는 #496 과 지휘 맥락 경제 E5 · E6 이 예약해 그 뒤로 맞춘다.
refined_drops: |
  - 「단계의 글은 모두 파일로」 를 여덟에 똑같이 적용하는 것. 작은 넷에서는 지금 남는 단계 글을 일부러 잃게 한다.
  - 파일 글자 수로 20,000자를 재는 것.
  - 여덟을 같은 방식으로 한꺼번에 고치고 압축 확인을 맨 끝에 몰아 하는 것.
  - 대안의 「여섯은 앞머리만 고친다」. 20,000자 한도가 다시 걸리면 reviewing-brief 와 context-build 가 뒤 단계를 잃는다.
evidence:
  - url: "https://github.com/anthropics/claude-code/issues/117522"
    supports: current
    claim: "열린 이슈(2026-12-15). skill 마다 20,000자 또는 60,000자, 합계 약 100,000자 또는 300,000자로 잘린다. 큰 쪽 한도는 같은 판 · 같은 모델의 한 프로세스 안에서 켜졌다 꺼졌다 했고, 2.1.346 의 두 세션이 다른 한도를 받았다. 조건은 찾지 못했고 Anthropic 답은 없다."
    touches: [P2]
    decides: []
    source_kind: secondary
    checked_at: "2026-12-23"
    version: "2.1.337~2.1.348"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "압축 뒤에는 skill 마다 앞 5,000토큰, 합계 25,000토큰까지 최근에 부른 것부터 다시 붙는다고 적는다. SKILL.md 는 500줄 아래로 두고 자세한 글은 파일로 옮기라고 한다. 압축 뒤 skill 을 안 따르면 다시 불러 전체 본문을 되찾고, 중요한 지시는 맨 앞에 두라고 한다."
    touches: [P2]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: alternative
    claim: "읽거나 고친 파일은 압축 뒤 최근에 고친 것부터 최대 다섯의 경로만 남는다(2.1.345 이상). 부른 skill 의 본문은 한도 안에서 다시 붙는다. 파일로 옮긴 글은 다시 읽어야 돌아온다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: "2.1.345 이상"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/issues/2481"
    supports: both
    claim: "32,358자 skill 이 압축마다 20,000자에서 잘려, 22,573자째의 「다섯 번 상한」 이 다시 붙은 글에 한 번도 없었다. 한 작업이 수리 라운드를 18번 넘게 돌았다. 두 보고 모두 모델이 잘린 뒤 skill 을 다시 읽지 않았다고 적는다. 잘린 본문의 해(원안)와 다시 읽기를 믿을 수 없다는 점(대안)을 함께 보인다. 둘째 보고에서는 벗어남이 압축 전에 시작됐다."
    touches: [P1, P2, P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: "Claude Code 2.1.285~2.1.299"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/pull/2565"
    supports: current
    claim: "같은 문제를 상황별 글을 references/ 로 옮기고 본문을 20,000바이트 아래로 줄여 고쳤다(머지 2026-10-21). 평가에서 단계 파일을 10/10 읽었다. 그러나 20,000자로 잘린 옛 본문과 온전한 옛 본문도 10/10 통과했다. 저자는 짧고 깨끗한 맥락이라 긴 세션의 실패를 재현한 것이 아니라고 적는다. 고치기 전과 견주지 않으면 확인이 아무것도 가르지 못한다."
    touches: [P3]
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2606.11543"
    supports: both
    claim: "과제 82개에서 한 파일 42.0%, 나눈 배치 46.1% 통과(차이 +4.1%p, 95% 구간 ±6.0). 23과제가 나아지고 15과제가 나빠졌다. 나눈 배치에서는 410번 중 364번 보조 파일을 읽었다. 저자들은 제약이 많은 일에는 한 파일이 나을 수 있고, 본문이 각 파일을 언제 · 왜 여는지 적어야 한다고 한다. GPT-5.4 · Codex 구성 하나의 결과이고 압축은 다루지 않는다."
    touches: [P3, P5]
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "단계가 많아 커진 작업 절차는 파일로 빼고 지금 일에 맞는 파일을 읽게 하라고 한다(원안). 같은 문서는 모델이 같은 파일을 거듭 읽으면 그 글을 SKILL.md 본문에 둘지 살피라고 한다(대안). 참조는 SKILL.md 에서 한 단계 깊이로 두라고 한다. 더 깊으면 일부만 읽을 수 있다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/94564"
    supports: both
    claim: "열린 이슈. 재개한 프로세스의 첫 압축에서는 크기와 상관없이 부른 skill 이 다시 붙지 않는다고 여러 판에서 보고한다. 두 방향 모두 이 경우를 고치지 못한다. 원인 분석은 사용자들의 것이고 Anthropic 확인은 없다."
    touches: [P1]
    decides: []
    source_kind: secondary
    checked_at: "2026-12-23"
    version: "2.1.219~2.1.346 보고"
    certainty: uncertain
repo_claims:
  - id: RC38
    path: "docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.state.md"
    anchor: "SKILL.md 만이 아니라 실행 중에 모델이 읽는 reference 까지"
    line: 80
    claim: "사용자가 수락한 범위에는 실행 중에 읽는 reference 도 들어 있다. 전제 P4 는 이 부분을 옮기지 않았다."
    touches: [P4]
    decides: [OQ4]
  - id: RC39
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "## 워크트리 — 진입 직후"
    line: 94
    claim: "94~185줄은 진입 직후 한 번만 도는 절이다. 실린 글이 20,000자를 넘는 몫은 519자(상태 파일 RC29)라, 이 절만 파일로 옮겨도 질문 라운드 규칙과 끝 절을 본문에 둘 수 있다. 절의 글자 수는 재지 않았다."
    touches: [P2]
    decides: [OQ4]
  - id: RC40
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "## 루프 (대상마다 · 라운드 N = 1..effective_max_rounds"
    line: 176
    claim: "라운드마다 다시 도는 루프가 176~429줄이고, 앞의 진입 게이트 E1~E3(57~174줄)은 실행에 한 번 돈다. 진입 쪽을 옮기면 압축 때 필요한 루프가 본문 앞쪽으로 온다."
    touches: []
    decides: [OQ4]
  - id: RC41
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "설명을 줄이거나 다른 파일로 옮기지 않고, 공시하고 미룬다"
    line: 367
    claim: "사용자는 2026-11-16 에 이 루프 절을 줄이거나 옮기지 않기로 했고, 다시 볼 때를 「그 skill 의 앞부분을 줄일 때」 로 적었다(439줄). 루프를 본문에 두고 앞부분을 옮기는 쪽이 그 결정과 맞는다. 원안대로 루프를 파일로 옮기면 그 결정을 뒤집는 것이다."
    touches: []
    decides: [OQ4]
  - id: RC42
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "## 되돌아가는 길"
    line: 238
    claim: "238~258줄은 「spec 하나로」 를 고르거나 결과물 쪽 결함이 났을 때만 타는 갈래다. 정상 실행은 지나지 않으므로 먼저 옮길 글이다. 실린 글이 넘는 몫은 2,318자(상태 파일 RC29)다. 이 절의 글자 수는 재지 않았다."
    touches: []
    decides: [OQ4]
  - id: RC43
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "disable-model-invocation: true"
    line: 8
    claim: "모델이 Skill 도구로 다시 부를 수 없는 skill 이다. 진행 파일도 없어(상태 파일 조사 7 의 RC33), 진행 파일에 다시 부를 명령을 남기는 S9 의 방식이 이 skill 에는 그대로 맞지 않는다."
    touches: [P1]
    decides: []
  - id: RC44
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "압축이나 비우기 뒤에는 읽은 것으로 치지 않는다"
    line: 11
    claim: "지휘자의 다시 읽기 규칙은 Read 로 읽는 이 파일에 있어 압축 뒤에는 규칙의 글도 사라진다. 본문에 남는 것은 「걸음에 들어설 때 그 걸음의 지시서를 읽는다」(epic-conductor/SKILL.md 120줄)이다. 116/126 은 이 두 문장이 함께 있던 구성의 값이라, 본문 맨 앞에 압축 규칙을 두는 새 구성의 값으로 그대로 옮길 수 없다."
    touches: [P3]
    decides: []
  - id: RC45
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "### E5 — 탐지 교체와 남은 기능의 처분"
    line: 67
    claim: "quality-pipeline/SKILL.md 와 qg-review.md 를 예약했고(75줄) 자체 보안 리뷰어와 앱 걷기를 덜어 낼지 정한다. 재기 에픽 E4 에 기댄다. 그 전에 그 절들을 나누면 버릴 글을 옮길 수 있다. 에픽이 지금 어느 단계인지는 확인하지 못했다."
    touches: []
    decides: [OQ4]
  - id: RC46
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E4 — 새 형식 켜기 전 수리"
    line: 87
    claim: "이 로드맵에서 E4 가 spec-review/SKILL.md(93줄)를, E5 가 roadmap-draft/ 와 finishing.md(104줄)를, E6 이 roadmap-draft/SKILL.md(116줄)를 예약했다. intent-sync · reviewing-brief · artifact-critique · project-init 의 SKILL.md 와 context-build 의 SKILL.md 본문은 이 로드맵과 qg-rethink 의 경로 예약에서 찾지 못했다. 다른 로드맵과 feature/single-spec-conductor 브랜치는 확인하지 못했다."
    touches: []
    decides: [OQ4]
```

- 게이트-전 확인: 전제 충돌 주장 0건. 웹 부착 8건 가운데 #117522 · 공식 문서 둘 · PR #2565 · #94564 는 본문을 직접 봤고, #2481 은 제목과 앞부분만 봤다. arXiv 2606.11543 과 저술 안내의 주장은 직접 확인하지 못했다. 리포 주장 9 중 확인 8 · 반증 1(RC42)
- 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건
- 추천: builder refined · orchestrator 보완 — 목적(끝까지 간다)과 20,000자 기준을 그대로 지키면서, 지금 남아 있는 단계 글을 일부러 잃는 일을 줄인다
- 사용자 선택: S13 — 보완(refined). 버림: 「단계의 글은 모두 파일로」 를 여덟에 똑같이 적용 · 파일 글자 수로 재기 · 여덟을 한꺼번에 고치고 확인을 끝에 몰기

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-23) — web: enabled
- check_verbatim_coverage.py — pass (2026-12-23 · 리뷰 라운드마다)

## 5. 프로세스 로그

- round 1: b — 크기 기준과 지키는 방법을 정하고 다른 플러그인을 더 보기로 했다
- round 2: b — 나누는 방식 · qg 도중 압축 · 완료 확인을 정했다. 사용자가 skill 사이 넘어감을 물었다
- round 3: a · b — 넘어감을 세션 기록으로 확인하고 되찾기 · qg 기록 · 확인 조건 · 끊기는 곳을 정했다
- round 4: b — 반대 논거를 거쳐 나누는 범위를 보완했다
- round 5: b — 순서 · 다룰 위험 · 짐작에 기댄 두 결정을 정했다
- round 6: a · b — 실제 압축을 돌려 보고 훅을 더하기로 했다. 참고 파일의 크기와 업무 단위를 정했다
- round 7: b — 큰 업무 단위 · 바깥 방식 · 설계로 넘길 것을 정했다
- round 8: a · b — 판정자가 짚은 빈 곳을 조사하고 qg 이어 가기를 다시 정한 뒤 조사를 마쳤다
- 대체됨: 압축 뒤 부른 skill 은 앞 5,000토큰만 다시 실린다 → 이 기계의 기록에서는 글자 수로 잘린다 — 2.1.329~2.1.340 은 20,000자, 2.1.346 에서 20,000자와 60,000자가 섞이고, 2.1.347 뒤로 잘린 것은 모두 60,000자다 (조사 4)
- 확인 RC1 — 확인 — docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md#락을 개수·크기 강제가 아닌 형태로 — 주장과 일치(기각 표의 「크기·개수 래칫」, §8 의 분할 기준 문장도 봤다)
- 확인 RC2 — 확인 — plugins/spec-distill/tests/test_conducting_interview_stage.sh#SKILL_LINE_CAP=668 — 주장과 일치
- 확인 RC3 — 확인 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh#kill switch 목록 절이 앞 5,000토큰 안에서 시작한다 — 주장과 일치. 재는 한도 5,000토큰은 RC21 의 실측과 다르다
- 확인 RC4 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Rules — kill switch · Rules 절이 끝에 있다. 경계를 60,000자로 다시 재도 둘 다 밖이다
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#글자 그대로 들고 있다가 — 주장과 일치
- 확인 RC6 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Every run then starts without the previous run's — 주장과 일치
- 확인 RC7 — 확인 — plugins/spec-distill/references/conducting-step-3.md#리뷰 도중 압축되면 같은 설계문서 경로로 다시 부른다 — ledger_marker.py 118줄의 다른 세션 조건도 봤다
- 확인 RC8 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#### 이어 갈 때 — 라운드 단위 재개가 있다. 끝맺음 진행 칸이 없다는 것은 검색에서 나오지 않았다는 뜻이다
- 확인 RC9 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#치환되지 않은 채로 온다 — 주장과 일치
- 확인 RC10 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md### Step B 로 돌아간다 — 728줄. 60,000자 한도면 지금은 안에 든다
- 확인 RC11 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/quality-gates/tests/test_verdict_no_reread.sh#펜스는 SKILL.md 에서 표지로 뽑아 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/tests/conducting_corpus.sh#_CD_TOC_PY — 주장과 일치
- 확인 RC14 — 확인 — docs/superpowers/specs/2026-11-30-guideline-single-source-design.md#설치본 손 확인(AC12) — 주장과 일치
- 확인 RC15 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#사용자 결정(2026-11-16) — 주장과 일치. 그 결정의 전제(5,000토큰 경계)는 RC21 의 실측과 다르다
- 확인 RC16 — 확인 — docs/superpowers/specs/2026-09-02-seam-channel-verification-design.md#SessionStart matcher=compact — 주장과 일치
- 확인 RC17 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#압축이 33번 — 주장과 일치
- 확인 RC18 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#플러그인 루트 미해석 — SKILL.md 열 개의 합 106 을 다시 셌다
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 탐지 교체와 남은 기능의 처분 — 경로 예약 글자를 봤다. 지금 단계는 보지 않았다
- 확인 RC20 — 확인 — docs/qg-intent-answers/20261201T133228Z-e824e363c691.md#의도다 — 주장과 일치
- 확인 RC21 — 확인 — tools/plain-language/token_boundary.py#LIMIT = 5000 — 이 도구는 앞 5,000토큰을 경계로 잡는데, 이 기계의 devbrew 세션 기록(~/.claude/projects 의 devbrew 폴더들, 겹침 뺀 압축 541번)에서 `invoked_skills` 첨부는 글자 수로 잘렸다. 잘린 본문 길이: 2.1.329~2.1.340 은 19,999~20,000자 · 2.1.346 은 20,000자 4건과 60,000자 21건 · 2.1.347~2.1.354 는 60,000자 41건. 잰 방법: 기록 줄마다 compact_boundary 뒤 40줄 안의 첨부를 파이썬으로 셈
- 확인 RC22 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Review — 머리(frontmatter)를 뺀 글자 수와 60,000자 안에 남는 몫: quality-pipeline 112,180자 53% · spec-review 68,505자 87% · reviewing-brief 54,850 · context-build 38,563 · artifact-critique 23,833 · project-init 20,363 · roadmap-draft 20,058 · intent-sync 19,837 · epic-conductor 9,111 · roadmap-status 2,902 는 전부 든다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-resume.md#다시 읽는다 — 같은 기록에서 압축 뒤 읽은 파일의 본문 첨부(`file`)는 2.1.337 까지 912건, 2.1.340 뒤로 0건이고 이름만 남는 첨부(`compact_file_reference`)는 계속 나온다. 다시 읽지 않으면 reference 의 글은 맥락에 없다
- 확인 RC24 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md### 게이트 — 본문이 잘린 압축 뒤 같은 구간에서 그 SKILL.md 를 다시 읽은 수: spec-review 38/217 · quality-pipeline 70/121 · reviewing-brief 11/93 · context-build 17/71. 이미 끝난 skill 도 분모에 있어 실제 필요 대비 비율은 이보다 높을 수 있다
- 확인 RC25 — 확인 — shared/tests/fixtures/seamprobe/MEASUREMENT.md#M3 | 압축 사슬 — PreCompact · SessionStart(compact) · PostCompact 의 stdout 이 모두 모델에 닿았다(2.1.252 실측). 지금 판에서는 다시 재지 않았다
- 확인 RC26 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — 레포의 훅은 이 하나뿐이다
- 확인 RC27 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#설치본에서 플러그인 캐시는 작업 디렉토리 밖이라 — 경로로 알려 준 reference 를 읽으면 권한 질문이 뜬다고 적혀 있다. 지금 판에서는 다시 확인하지 않았다
- 확인 RC28 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#49,491 → 19,221 토큰 — 수동 압축을 낀 한 세션에서 skill 규칙이 지켜졌다
- 확인 RC29 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#걸음 5 — 끝 — 대화에 실제로 실린 글자 수(플러그인 경로가 치환되고 머리 줄이 붙은 뒤, 세션 기록에서 셈): quality-pipeline 114,888 · spec-review 70,252 · reviewing-brief 56,181 · context-build 40,374 · roadmap-draft 22,318 · intent-sync 20,519 · epic-conductor 9,676. artifact-critique · project-init 는 기록이 없어 파일로만 쟀다(23,833 · 20,363)
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — 예약한 브랜치 feature/team-layout-default · feature/qg-detector-rework 는 아직 없고, 열린 PR #496(feature/leader-wording)이 quality-pipeline · spec-review · roadmap-draft · epic-conductor 의 SKILL.md 와 finishing.md · team-files.md · qg-review.md 를 고친다(2026-12-23 git · gh)
- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#분해 판단 — Step A 직전 — 세션 기록에서 brief 리뷰까지 간 세션 열하나 모두 「분해 판단」 질문이 떴다. 「나눈다」 다섯은 모두 지휘자가 불렸고, 「spec 하나로」 여섯은 모두 brainstorming · spec-review · writing-plans 로 가고 지휘자는 불리지 않았다
- 확인 RC32 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — 「스펙 하나여도 지휘자로 통일」 의 받는 쪽이 E5 에 있고 E5 는 E4 를 기다린다. feature/single-spec-conductor 가 그 조각을 꺼내 설계 초안까지 커밋했다(2026-12-23)
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/interview_state.py#이미 끝난 컨텍스트 쌓기다 — brief 파일이 생긴 뒤 상태 파일로 다시 부르면 REJECT 다. 마무리 도중 끊기면 skill 을 다시 불러 이을 수 없다
- 확인 RC34 — 확인 — shared/docreview/scripts/docreview_state.py#n = int(st["round"]) + 1 — begin-round 는 늘 다음 번호를 연다. reviewing-brief 의 「재진입이 그 라운드부터 잇는다」 와 어긋난다
- 확인 RC35 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#긴 대화에서 답이 요약으로 바뀌기 전에 글자를 남기려는 것이다 — 문답은 라운드마다 적지만 넘김 목록과 메모는 걸음 5 에서만 쓴다
- 확인 RC36 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 최근 12일 지휘 구간(압축에서 다음 압축까지) 126 중 116 에서 지시서나 지휘자 본문을 다시 읽었다. 읽지 않은 열 가운데 아홉은 도구를 20번 넘게 썼다. 그 구간이 단계를 빠뜨렸는지는 보지 않았다
- 확인 RC37 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#진입 단계 — 최근 12일 압축에서 부른 skill 이 하나라도 안 붙은 것은 2.1.344 까지 69/192, 2.1.345 부터 0/106. 그중 한 세션은 붙은 글의 합이 3,465자뿐이라 합계 한도로 설명되지 않는다
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-23-skill-size-compaction-intent.md#Q3 — 받아들인 범위에 실행 중 읽는 reference 도 든다. 단계 파일의 크기 기준은 아직 없다
- 확인 RC39 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#워크트리 — 진입 직후 — 이 절은 4,483자이고 실린 글이 넘는 몫은 519자다
- 확인 RC40 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#루프 (대상마다 — 루프는 14,981자, 앞의 E1~E3 은 합 5,345자다. 넘는 몫은 약 4,429자(75자 경로로 어림)
- 확인 RC41 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#설명을 줄이거나 다른 파일로 옮기지 않고, 공시하고 미룬다 — 사용자 결정 2026-11-16. 다시 볼 때는 「그 skill 의 앞부분을 줄일 때」
- 확인 RC42 — 반증 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#되돌아가는 길 — 이 절은 2,178자이고 넘는 몫은 2,318자라 이 절만으로는 기준에 들지 않는다. 약 140자를 더 옮겨야 한다
- 확인 RC43 — 확인 — plugins/project-init/skills/project-init/SKILL.md#disable-model-invocation: true — 모델이 이 skill 을 다시 부를 수 없다. 넘는 몫은 약 1,121자이고 헌장 절은 3,806자다
- 확인 RC44 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 규칙이 읽는 파일 안에 있다(RC11 과 같은 자리)
- 확인 RC45 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 탐지 교체와 남은 기능의 처분 — quality-pipeline 을 예약했고 앱 걷기와 보안 리뷰어의 처분을 정한다. 지금 준비 상태이고 브랜치가 없다
- 확인 RC46 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E4 — 새 형식 켜기 전 수리 — E4 는 spec-review, E5 는 roadmap-draft/ 와 finishing.md, E6 은 roadmap-draft 를 예약했다
- 확인 RC47 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#e2e — feature/leader-model-cap 이 여덟 중 다섯 SKILL.md 의 모델 지정 줄을 바꾼다(2~8줄씩, 2026-12-23 11:40 git diff). PR 은 아직 없다
- 확인 RC48 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E4 — 새 형식 켜기 전 수리 — E4 의 마지막 계획은 구현이 끝나 PR #497 로 열렸고 여덟 skill 의 SKILL.md 를 고치지 않는다
- 확인 RC49 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 시험용 skill 둘(70,000자 · 5,000자)로 실제 압축을 돌렸다(claude -p · stream-json 입력 · 2.1.356 · haiku). 같은 프로세스 2/2 에서 60,000자와 5,146자로 붙었고, --resume 한 프로세스 3/3 에서 하나도 안 붙었다. 재개 뒤 다시 부른 skill 은 붙었다 1/1. SessionStart(compact) 훅의 stdout 은 네 번 모두 모델이 보았다. 돌린 파일은 세션 임시 폴더의 ctest/drive.py · drive2.py
- 확인 RC50 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#분해 판단 — Step A 직전 — Read 는 한 번에 25,000토큰을 넘는 파일을 오류로 돌려준다(offset · limit 을 쓰라는 문장과 함께). 12.7.0 의 finishing.md 가 28,205토큰, 9.3.0 의 qg-review.md 가 28,542토큰으로 걸린 기록이 있다
- 확인 RC51 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#설치본에서 플러그인 캐시는 작업 디렉토리 밖이라 — 최근 9일 플러그인 폴더 Read 804번 가운데 권한 거부 0번. 하위 agent 도 30번 모두 읽었다. 「subagent 는 거부된다」 는 지금 이 기계에서는 보이지 않았다
- 확인 RC52 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#게이트 — 하위 절을 뺀 게이트 절이 26,604자다. quality-pipeline 의 Step 3 — reviewers 는 21,176자, Final verdict 는 20,381자다. 업무 단위 하나가 20,000자를 넘는 자리가 셋이다
- 확인 RC53 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 2.1.356 에서 --resume 뒤 /compact 는 haiku · sonnet · opus(-p) 와 haiku(대화형 화면) 4/4 에서 skill 이 하나도 안 붙었고, 같은 프로세스는 -p 1/1 · 대화형 1/1 에서 5,142~5,146자와 60,000자로 붙었다. 돌린 파일은 세션 임시 폴더의 ctest/drive3.py · interactive_probe.py
- 확인 RC54 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — SessionStart(compact) 훅이 단계 파일 경로를 알리자 여섯 번 모두 그 파일을 Read 하고 그 안의 낱말로 답했다. 훅 입력의 칸은 session_id · transcript_path · cwd · source · model · prompt_id · hook_event_name 이고 agent_id 는 없었다. 재개 전후와 압축 뒤의 session_id 는 같았다
- 확인 RC55 — 미확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 재개한 세션에서 저절로 일어난 압축은 일으키지 못해 재지 못했다. 하위 agent 의 압축에서 이 훅이 도는지도 재지 못했다. 이 기계의 실제 세션에서 2.1.345 이상의 저절로 일어난 압축은 115번, 손으로 한 압축은 6번이다
- 확인 RC56 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#게이트 — 치환한 글에서 되풀이되는 확인 줄을 빼면 quality-pipeline Step 3 은 약 18,976자, Final verdict 는 약 19,569자다. spec-review 게이트는 하위 절까지 36,230자(빼면 약 32,459자)로 남고, 그 안에 결정 줄 기록 4,390자 · 승인 줄 4,809자 · 커밋 3,163자 · 참고 목록 5,518자처럼 따로 하는 일이 들어 있다
- 확인 RC57 — 확인 — shared/test-selection/run-test-selection.sh#UT_PROBE — 검사받는 코드가 처음 도는 자리는 테스트 실행이 아니라 그 앞의 테스트 배정이다. unittest 후보가 있으면 준비 명령을 돌리고 테스트 모듈을 불러온다. 후보가 없으면 테스트 실행이 처음이다
- 확인 RC58 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#git worktree add --detach — 일회용 트리를 만들 때 저장소의 post-checkout 훅이 돌 수 있다(README 가 부채로 적었다). 범위 모드에서는 리뷰보다 앞이다
- 확인 RC59 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#tail -n 1 "$RV/synth-review.out" — 리뷰 결과 줄은 코드가 돌기 전에 만들어지고 이미 실행 임시 폴더의 파일에 있다. 그 폴더 경로는 세션 폴더의 run-tmp.txt 에 있다
- 확인 RC60 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#"$QG/scripts/setup-qg.sh" --ensure — 시작 절차가 실행 임시 폴더와 단계 산출물을 지운다. 압축 뒤 처음부터 부르면 이어 쓸 결과가 먼저 사라진다
- 확인 RC61 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#생명주기 — 지금 단계와 「검사받는 코드가 이미 돌았다」 를 적는 칸이나 파일이 없다. 이 문서의 「매 실행 새로 만든다」 는 --ensure 가 있으면 그대로 두는 구현과 다르다
- 확인 RC62 — 확인 — plugins/quality-gates/tests/test_verdict_no_reread.sh#tamper_session() — 판정이 파일을 다시 읽지 않는지 재는 테스트는 파일 넷만 변조한다. 새 기록 파일을 쓰면 이 목록에 더해야 한다. 결과 줄을 내는 펜스 셋은 글자나 마지막 줄이 고정돼 있다
- 확인 RC63 — 확인 — plugins/quality-gates/scripts/review-diff.sh#QG_NAMES= — 세션 폴더에 새 파일을 두려면 이 허용 목록 · 시작 때 지우는 목록 · 상태 파일 문서에 함께 올려야 한다
- 확인 RC64 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리포 밖에 남는 것은 이 값뿐이다 — e2e 앞 지문 해시는 변조를 드러내려고 일부러 대화에만 둔다
- 확인 RC65 — 미확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#a resumed session gets a new id — 이 문장은 재개하면 세션 id 가 바뀐다고 적는다. RC54 의 시험(claude --resume)에서는 바뀌지 않았다. 다른 재개 방식은 재지 못했다
- 확인 RC66 — 확인 — plugins/spec-distill/tests/test_stage_read_budget.sh#BASE_INTERVIEW=1587 — 컨텍스트 쌓기 본문과 finishing.md 의 줄 합 · 의도 맞추기 본문 · roadmap-draft 폴더 전체에 줄 수 상한이 이미 있다. 컨텍스트 쌓기의 다른 참고 파일은 세지 않는다
- 확인 RC67 — 확인 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh#앞 5,000토큰 안에서 시작한다 — artifact-critique 와 intent-sync 의 테스트가 「압축 뒤 앞 5,000토큰만 다시 붙는다」 는 옛 전제로 글의 자리를 묶고 있다. intent-sync 는 본문 500줄 이하도 본다
- 확인 RC68 — 확인 — plugins/spec-distill/tests/test_team_docs.py#self.assertEqual(heads — team-files.md 의 절 제목 11개를 글자와 차례까지 견준다. 이 파일을 나누면 고쳐야 한다. 이 파일은 절차가 아니라 형식 정본이고 일마다 다른 절을 찾아 읽는다
- 확인 RC69 — 확인 — plugins/quality-gates/tests/lib/reconstruct-skill.sh#되접히지 않은 조건부-로드 포인터 — quality-pipeline 에 단계 파일 포인터를 더하면 이 헬퍼가 실패한다. 지금은 두 절만 안다
- 확인 RC70 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#<!-- ledger-open:begin --> — spec-review 와 reviewing-brief 의 표지 · 원장 열기 블록은 문서 변수 · 루트 변수 · 실패 문장만 다르다
- 확인 RC71 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — 배포되는 훅은 project-init 의 이것 하나다. spec-distill 과 quality-gates 에는 훅이 없다
- 확인 RC72 — 확인 — plugins/spec-distill/scripts/ledger_marker.py#reviewing-by — 도는 문서 리뷰는 원장 폴더에 세션 id 를 남긴다. 컨텍스트 쌓기 상태 파일과 qg 결과 폴더에도 세션 id 가 있다. 의도 맞추기 기록에는 없고 project-init 에는 진행 파일이 없다
- 확인 RC73 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#**`next` 를 부르고 그 할 일대로 한다.** — 머지 앞 리뷰는 진행을 상태 파일에 두고 압축 뒤 next 한 번으로 할 일을 다시 받는다. 레포에 이미 있는 이어 가기 방식이다
- 확인 RC74 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#artifact_stagnation.py --this — 직전 라운드의 stagnation_keys 는 대화에서 채워 넣는 값이다
- 확인 RC80 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#S_ARGS=(--sha — 범위 모드가 아니면 판정 줄의 커밋은 판정할 때의 HEAD 다. 리뷰한 커밋과 견주지 않으므로 이어 가는 사이 커밋이 바뀌면 옛 리뷰가 새 커밋의 판정이 될 수 있다
- 확인 RC81 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#"$QG/scripts/setup-qg.sh" --ensure --session-id "$SID" — 문서 비평도 같은 세션 폴더를 만든다. 폴더와 result.md 의 꼴만으로는 어느 skill 이 도는지 갈리지 않는다
- 확인 RC82 — 확인 — plugins/quality-gates/README.md#레포 코드가 남긴 프로세스의 영향은 막지 않는다 — 지금 qg 의 약속은 만든 직후에 읽은 값까지다. 이어 가기는 파일에서 나중에 읽으므로 이 문장도 함께 고쳐야 한다
- 확인 RC83 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#if [ "${runs:-0}" -gt 1 ]; then — 판정이 두 번 적히면 게시하지 않는다
- 확인 RC84 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E9 — 화면 글 지시를 걷는 세 에픽이 여덟 skill 의 글을 모두 예약했다: E9(intent-sync · context-build · reviewing-brief), E10(spec-review · roadmap-draft), E11(quality-gates 의 skill 전부 · project-init). E9 는 2026-12-23 13:05 에 설계 리뷰 중이고 브랜치는 feature/front-stage-text-strip 이다. 앞 조사가 이 겹침을 놓쳤다 — 작은 셋부터 시작한다는 순서(S14)의 전제 「작은 셋은 겹치지 않는다」 가 맞지 않는다
- 확인 RC85 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E6 — 원칙이 내려가고 올라가는 길 — CLAUDE.md 의 원칙을 HANDBOOK 으로 옮기는 일이 범위에 있고 CLAUDE.md · docs/plugin-authoring.md · team-files.md 를 예약했다. 2026-12-23 13:06 의 origin/main 에서 원칙은 아직 CLAUDE.md 에 있다
- 확인 RC86 — 확인 — plugins/quality-gates/scripts/resolve-baseline.sh#merge_base=$(git merge-base "$full" HEAD — 리뷰와 차등 테스트가 각자 기준선을 새로 구한다(review-diff.sh 도 이 스크립트를 부른다). 임시 레포에서 재니 기본 브랜치에 새 커밋이 쌓여도 기준은 그대로였고, 브랜치의 앞 커밋이 기본 브랜치에 들어가자 HEAD 가 그대로인데 기준이 바뀌었다
- 확인 RC87 — 확인 — plugins/spec-distill/tests/test_brief_review_meta.sh#T18 — hooks/ 가 생기면 실패한다. quality-gates 에서는 test_no_write_matcher_hooks.sh(hooks/ 부재 · plugin.json 의 "hooks" 키 부재)와 test_runtime_contract_invariance.sh(hooks/ 부재)가 같은 것을 본다. 훅 폴더가 있는 플러그인은 project-init 하나다
- 확인 RC88 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E6 — 문서에 남은 레포 말투 걷기 — plugins/ · shared/ · tools/ · CLAUDE.md · docs/plugin-authoring.md 를 예약했고 E8 · E9 · E10 · E11 을 아직 기다린다. E8 은 epic-conductor 폴더와 plugins/spec-distill/references/ 를 예약했고 구현 중이다(2026-12-23 15:20 상태)
- 확인 RC89 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#커밋 메시지 + 열린 PR 본문 — 설계문서를 찾지 못하면 커밋 메시지와 열린 PR 본문을 의도 파일에 싣고, 그 파일이 리뷰어에게 간다. PR 본문은 커밋이 그대로여도 바뀔 수 있다
- 확인 RC90 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#### 보내는 글 — 지휘자가 qg 담당자에게 보내는 글은 호출을 한 번으로 묶는다. 둘째 호출이 첫 결과를 지우기 때문이고, 예외는 모르는 인자(--suite-lock)를 빼고 다시 부르는 경우 하나다
- 확인 RC91 — 확인 — shared/tests/test_python_floor.sh#호출 자리 1건을 셌다 — 레포 전체 hooks.json 의 훅 명령 수를 1 로 고정한다(두 자리). 훅을 더하면 이 테스트도 실패한다. 코드를 읽어 확인했고 돌려 보지는 않았다
- 확인 RC75 — 반증 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Step 3 — reviewers — RC57 은 검사받는 코드가 처음 도는 자리를 테스트 배정으로 적었으나 리뷰 단계가 더 앞이다. pr-review-toolkit 의 리뷰어 정의 여섯에는 도구 제한이 없다. 최근 20일 기록에서 레포의 테스트나 스크립트를 돌린 것이 code-reviewer 207번 중 87번, pr-test-analyzer 183번 중 90번, silent-failure-hunter 140번 중 27번이다(명령 글자로 센 어림). quality-gates 의 두 agent 는 0번이다
- 확인 RC76 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 2.1.356 에서 압축 창을 100,000토큰으로 낮춰 저절로 압축을 일으켰다(CLAUDE_CODE_AUTO_COMPACT_WINDOW · CLAUDE_AUTOCOMPACT_PCT_OVERRIDE). 재개한 세션은 skill 이 하나도 안 붙었고 훅이 가리킨 파일을 읽어 이어 갔다(1/1). 같은 프로세스에서는 70,000자 skill 이 20,000자로 붙었다(1/1). 창이 작을 때 20,000자로 잘리는 것으로 보이나 한 번 본 값이다
- 확인 RC77 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — SessionStart(compact) 훅은 하위 agent 가 압축될 때도 돈다(3/3). 그때는 훅 입력에 agent_id 가 있고 본체 압축에는 없다. 훅을 두 자리에 걸면 둘 다 돌고 두 글이 모두 모델에 닿았다
- 확인 RC78 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#Step B 로 돌아간다 — 최근 20일 압축 756번 중 devbrew skill 을 둘 이상 부른 뒤가 456번이다. 마지막으로 부른 것이 reviewing-brief 인 30번은 도는 일이 그것인지 그것을 부른 context-build 인지 부른 차례만으로는 갈리지 않는다. 87번은 devbrew skill 을 부르지 않은 세션이다
- 확인 RC79 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Step 3 — reviewers — 조사 15 의 단위를 치환한 글로 다시 재면 모두 20,000자 안이다. 가장 큰 것은 quality-pipeline 리뷰어 단계 17,589자, team-files §5 14,282자, reviewing-brief 의 dispatch 12,017자, finishing 의 끝 게이트 11,958자다. spec-review 게이트는 열 단위 안팎으로 갈라져 가장 큰 것이 6,270자다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 11건 · 열린 채 남은 항목 0건. 3라운드의 채택 1건과 문구 수정 3건은 반영했으나, 추가 라운드를 열지 않아(사용자 선택) 리뷰어가 고친 글을 다시 보지 않았다. 재비판이 기각한 지적 1건
- codex: 있음(세 라운드 모두) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: 없음. 엔진 밖에서 절차와 달랐던 것 — 2 · 3라운드의 리뷰어에게 넘긴 문서에서 겹치는 사본(앞머리 항목 · audit 사본)과 의도 맞추기 기록의 모델 메모를 줄였다(줄인 자리에 표시). 3라운드 재비판에는 검토 기준의 일부를 요약해 넘겼다. 3라운드 재비판자가 audit §8 의 결정 줄 하나를 보았고 기각한 지적 1건의 근거로만 썼다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (크기 기준):
  > "크기 기준 — 본문 20,000자 안 — 어느 한도가 걸려도 본문이 통째로 남는다. 여덟 skill을 고쳐야 한다"
- **S3** ☑ 선택 (지키는 방법):
  > "지키는 방법 — 안내만 — CLAUDE.md 원칙 한 줄과 플러그인 저술 가이드에 적는다. 넘어도 자동으로 드러나지는 않는다"
- **S4** 🗣 R1 답:
  > "맷폭콕과 pstack쪽도 봐봐"
- **S5** ☑ 선택 (나누는 방식):
  > "나누는 방식 — 단계 파일 + 필요할 때만 skill — 모든 실행이 쓰는 글은 본문에, 단계나 갈래의 글은 파일에 둔다. 따로 불릴 일만 별도 skill로 뗀다"
- **S6** ☑ 선택 (qg 도중 압축):
  > "qg 도중 압축 — 이어 간다 — 끝난 단계의 결과를 잃지 않고 다음 단계부터 간다. 결과를 남기는 동작이 새로 생기고, 검사받는 코드가 그 기록을 고치지 못하게 설계해야 한다"
- **S7** ☑ 선택 (완료 확인):
  > "완료 확인 — 여덟 모두 실제 압축 — 고친 skill을 모두 같은 방법으로 확인한다. 시간과 모델 비용이 더 든다"
- **S8** 🗣 R2 답:
  > "그리고 지휘로 잘 넘어가는지도 궁금해 스킬이 잘 서로 넘어가고 단계적으로 로드맵 만들어야하는거 잘되는지 아님 건너띄어지는지"
- **S9** ☑ 선택 (자리 되찾기):
  > "자리 되찾기 — 글로만 — 본문 맨 앞에 압축 뒤 할 일을 적고, 진행 파일에 지금 단계와 다시 부를 명령을 남긴다. 장치가 늘지 않지만, 본문이 통째로 빠지면 모델이 진행 파일을 스스로 찾아야 한다"
- **S10** ☑ 선택 (qg 기록):
  > "qg 기록 — 코드가 돌기 전까지만 — 리뷰까지의 결과는 파일에서 잇는다. 검사받는 코드가 돈 뒤에 압축되면 처음부터 다시 돈다. 판정은 안전하지만 뒤쪽에서 압축되면 시간이 더 든다"
- **S11** ☑ 선택 (확인 조건):
  > "확인 조건 — 대조와 어려운 경우 둘 — 고치기 전 판도 같은 방법으로 돌려 견주고, 단계 한가운데의 압축과 본문이 빠진 경우도 본다. 확인 횟수가 몇 배로 는다"
- **S12** ☑ 선택 (끊기는 곳):
  > "끊기는 곳 — 이번에 고친다 — 압축 뒤에도 끝까지 간다는 목적에 바로 닿는다. 글만 옮기는 것이 아니라 스크립트 동작도 바뀌므로 일이 커진다"
- **S13** ☑ 선택 (나누는 범위):
  > "나누는 범위 — 보완 — 큰 넷만 단계 파일로 나누고, 작은 넷은 드물게 쓰는 글만 옮긴다. 여덟을 한꺼번에 고치지 않고 하나씩 압축 확인을 거친다. skill마다 옮길 글을 따로 판단해야 한다"
- **S14** ☑ 선택 (시작 순서):
  > "시작 순서 — 작은 셋 먼저 — 원칙 문구와 작은 셋을 지금 시작하고, 큰 것은 겹치는 브랜치가 머지된 뒤 하나씩 고친다. 실제로 잘리는 skill이 늦게 고쳐진다"
- **S15** ☑ 선택 (qg 순서):
  > "qg 순서 — 나누기 먼저 — 지금 압축되면 절반 가까이 잃는 문제를 먼저 막는다. E5는 단계 파일 하나를 지우는 일이 되어 쉬워지지만, 곧 지울 글을 옮기게 될 수 있다"
- **S16** ☑ 선택 (다룰 위험):
  > "다룰 위험 — 테스트 겨냥 넓히기 · 설치본에서 읽기 · 큰 참고 파일도 나누기 · 합칠 때 규칙 지키기"
- **S17** ☑ 선택 (두 결정):
  > "두 결정 — 둘 다 그대로 — 원칙 한 줄은 CLAUDE.md에 두고, 걷어낼 절차는 따로 정한다. 이번에는 전체 글이 크게 줄지 않는다"
- **S18** ☑ 선택 (되찾기 다시):
  > "되찾기 다시 — 훅 더하기 — 글은 그대로 두고, 압축 직후 진행 중인 skill과 진행 파일 위치를 알리는 짧은 훅을 더한다. 관리할 장치가 하나 늘고, 진행 중인 일이 없을 때는 조용해야 한다"
- **S19** ☑ 선택 (참고 파일 크기):
  > "참고 파일 크기 — 본문과 같은 20,000자 — 기준이 하나다. 세 파일을 나눠야 하고 모두 다른 로드맵이 예약해 둔 파일이다"
- **S20** 🗣 R6 답:
  > "1, 스킬 크리에이터 스킬도 보고 업무 단위로 맥락이 잘되게 하는게 맞지 않나"
- **S21** ☑ 선택 (큰 업무 단위):
  > "큰 업무 단위 — 더 작은 일로 가르기 — 업무 단위를 먼저 보고, 20,000자를 넘으면 그 안의 더 작은 일로 다시 나눈다. 읽을 파일이 늘고 파일 사이를 잇는 글이 필요하다"
- **S22** ☑ 선택 (바깥 방식):
  > "바깥 방식 — 본문과 단계 파일 · 갈래 기준 · 큰 파일에 차례 · 전후 견주기"
- **S23** ☑ 선택 (설계로 넘길 것):
  > "설계로 넘길 것 — 이대로 넘기기 — 업무를 가르는 자리 · 훅이 진행 중인 skill을 알아내는 법 · quality-pipeline 단계 결과의 자리와 꼴을 열린 채로 설계에 넘긴다"
- **S24** ☑ 선택 (qg 이어 가기):
  > "qg 이어 가기 — 차등 테스트 전까지 — 커밋과 작업 트리가 그대로일 때만 끝난 리뷰 결과를 이어 쓰고, 테스트가 시작된 뒤 압축되면 처음부터 돈다. 리뷰어가 돌린 코드가 기록을 고쳤을 가능성은 남는다"
- **S25** ☑ 선택 (조사 마무리):
  > "조사 마무리 — 여기서 마치기 — 지금까지의 결과로 문서를 쓴다. 「충분하다」는 판정 없이 사용자가 끝냈다고 문서에 남긴다"
- **S26** ☑ 선택 (분해 판단):
  > "분해 판단 — 나눈다 — 확정 뒤 로드맵 잡기로 — 결과 문서를 확정한 뒤 에픽으로 나눈 로드맵을 만든다. 작은 것부터 따로 머지하고 겹치는 브랜치를 덩어리마다 기다릴 수 있지만, 에픽마다 설계와 승인을 거쳐 손이 더 간다"
- **S27** ☑ 선택 (시작 순서 다시):
  > "시작 순서 — 고친다 — 걷어 내기 뒤에 나누기 — 작은 셋도 겹치는 브랜치가 머지된 뒤 하나씩 고치고, 지금은 원칙 문구만 시작한다. 같은 글을 두 번 고치지 않지만 나누기가 그만큼 늦어진다"
- **S28** ☑ 선택 (원칙 자리):
  > "원칙 자리 — 고친다 — 지금 CLAUDE.md에 — 지금 넣고, E6이 이 줄도 함께 옮긴다고 문서에 적고 그쪽에 알린다. 원칙이 바로 쓰이지만 곧 자리가 한 번 바뀐다"
- **S29** ☑ 선택 (훅의 말):
  > "훅의 말 — 고친다 — 진행 파일만 알리기 — 이 세션의 끝나지 않은 진행 파일의 경로와 종류만 알리고, 무엇을 이을지는 모델이 읽고 정한다. 여럿이면 모두 보이고 가리지 못했다고 적는다"
- **S30** ☑ 선택 (qg 비교 기준):
  > "qg 비교 기준 — 고친다 — 비교 기준도 확인 — 커밋, 작업 트리, 리뷰 범위, 비교 기준이 모두 그대로일 때만 이어 쓴다. 하나라도 다르거나 확인할 수 없으면 처음부터 돌아 시간이 더 들 수 있다"
- **S31** ☑ 선택 (훅 순서):
  > "훅 순서 — 고친다 — skill 나누기보다 먼저 — 원칙 문구와 함께 먼저 만든다. 이미 진행 파일이 있는 skill은 나누기 전부터 도움을 받는다. 나눈 뒤에 훅을 조금 더 고쳐야 할 수 있다"
- **S32** ☑ 선택 (project-init):
  > "project-init — 고친다 — 이 경우만 빼기 — project-init은 본문이 빠진 경우의 되찾기와 확인에서 뺀다. 그때는 사용자가 다시 부르면 처음부터 돌고, 앞서 한 답을 다시 해야 할 수 있다"
- **S33** ☑ 선택 (훅을 둘 곳):
  > "훅을 둘 곳 — 고친다 — 두 플러그인에 — 「훅을 두지 않는다」는 앞 결정을 이 훅 하나에만 바꾸고 테스트 셋을 함께 고친다. 진행 파일만 알리고 없으면 조용해 기각 이유를 피한다. 없앴던 훅을 다시 관리하게 된다"
- **S34** ☑ 선택 (기다릴 범위):
  > "기다릴 범위 — 고친다 — 그 skill의 에픽까지만 — E9~E11 가운데 그 skill을 고치는 에픽이 머지되면 바로 나눈다. E6은 나뉜 파일 위에서 하도록 그쪽에 알린다. E6은 고칠 파일이 늘고 두 로드맵이 순서를 맞춰야 한다"
- **S35** ☑ 선택 (작아진 skill):
  > "작아진 skill — 고친다 — 다시 재서 정하기 — 머지 뒤 다시 재고, 기준 안이면 크기 때문에 나누지는 않는다. 되찾기 수리와 실제 압축 확인은 여덟 모두 그대로 한다. 기준에 겨우 맞는 skill은 조금만 늘어도 다시 넘을 수 있다"
- **S36** ☑ 선택 (qg 요구사항):
  > "qg 요구사항 — 고친다 — 요구사항도 확인 — 앞서 정한 네 조건에 리뷰어가 받은 요구사항을 더해, 모두 그대로일 때만 이어 쓴다. PR 본문의 오타만 고쳐도 처음부터 다시 돌 수 있다"
- **S37** ☑ 선택 (qg 담당자):
  > "qg 담당자 — 고친다 — 다시 부르기 허용 — 압축 뒤 이어 가기 위한 호출만 예외로 두고, 이어 쓸지는 일반 실행과 같은 조건으로 정한다. 담당자에게 보내는 글과 압축 확인에도 이 경우를 넣는다. 다른 로드맵이 예약한 qg-review.md를 고쳐야 한다"

## 7. 확산 원자료

- «cc-skills» — https://code.claude.com/docs/en/skills — 압축 뒤 다시 붙는 몫 · 다시 부르기
- «cc-context» — https://code.claude.com/docs/en/context-window — 읽은 파일은 경로만 남음
- «cc-hooks» — https://code.claude.com/docs/en/hooks — SessionStart 의 compact 출처와 출력
- «cc-117522» — https://github.com/anthropics/claude-code/issues/117522 — 20,000자와 60,000자
- «cc-94564» — https://github.com/anthropics/claude-code/issues/94564 — 재개한 프로세스의 압축
- «superpowers-2565» — https://github.com/obra/superpowers/pull/2565 — 본문 줄이기와 그 평가
- «superpowers-2481» — https://github.com/obra/superpowers/issues/2481 — 압축마다 잘린 skill 의 실패 보고
- «superpowers-size-test» — https://raw.githubusercontent.com/obra/superpowers/main/tests/skill-size/test-skill-size.sh — 크기 테스트
- «pstack» — 설치본 pstack 0.15.51 의 skills/poteto-mode — 본문과 플레이북 구조
- «mattpocock» — https://github.com/mattpocock/skills/tree/main/skills/engineering — 설치본 1.3.1 의 writing-for-agents 를 읽음
- «skill-creator» — https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/skill-creator/skills/skill-creator/SKILL.md — 본문 500줄 · 차례 · 갈래별 파일
- «skilljuror» — https://arxiv.org/html/2606.11543 — 나눈 배치와 한 파일의 비교

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 걷어 내기 뒤에 나누기" — 작은 skill 셋을 먼저 고치기로 한 것은 그 셋이 다른 브랜치와 거의 겹치지 않는다고 보았기 때문인데, 화면 글 지시를 걷는 다른 로드맵이 그 셋을 포함해 고칠 skill 여덟을 모두 예약해 두었고, 이 문서에는 그 사실이 없다.
- D1.2 · r1 · adopt · abf668a4#r1.4 · "고친다 — 지금 CLAUDE.md에" — 새 원칙 한 줄을 CLAUDE.md 의 원칙 절에 지금 넣기로 했는데, 이미 도는 다른 로드맵은 그 원칙 절을 HANDBOOK 파일로 옮기기로 하고 CLAUDE.md 와 플러그인 저술 가이드를 예약해 두었다.
- D1.3 · r1 · adopt · abf668a4#r1.2 · "고친다 — 진행 파일만 알리기" — 압축 직후 훅이 「진행 중인 skill」 을 이름으로 알리기로 했는데, 조사 결과로는 훅이 그것을 확실히 알아낼 수 없는 경우가 있어, 장치는 확인한 사실만 넘긴다는 레포의 첫 원칙과 부딪힌다.
- D1.4 · r1 · adopt · abf668a4#r1.3 · "고친다 — 비교 기준도 확인" — 현재 커밋과 작업 트리가 그대로여도 기본 브랜치가 갱신되면 리뷰와 차등 테스트의 비교 기준이 달라질 수 있다. 리뷰 결과를 이어 쓸 때 비교 기준도 같아야 하는가?
- D1.5 · r1 · adopt · abf668a4#r1.6 · "고친다 — skill 나누기보다 먼저" — 작은 skill 셋을 가장 먼저 고치며 본문이 통째로 빠진 압축까지 확인하기로 했는데, 그 경우를 되찾게 해 주는 압축 알림 훅은 시작 순서에 없어 첫 덩어리의 확인이 통과할 수단이 없다.
- D1.6 · r1 · adopt · abf668a4#r1.5 · "고친다 — 이 경우만 빼기" — project-init 은 모델이 다시 부를 수 없고 진행 파일도 없어서, 본문이 빠진 압축 뒤 이어 가게 한다는 목표와 확인 조건을 지금 정한 방법으로는 채울 수 없다.
- D2.7 · r2 · adopt · abf668a4#r2.1 · "고친다 — 두 플러그인에" — 압축 알림 훅을 가장 먼저 만들기로 했는데, 진행 파일을 가진 두 플러그인(spec-distill · quality-gates)은 앞선 재건에서 훅을 모두 없앴고, 훅 폴더가 다시 생기면 실패하는 테스트까지 두고 있다. 같은 종류의 압축 훅을 한 번 기각한 기록도 있는데, 이 문서에는 두 사실이 모두 없다.
- D2.8 · r2 · adopt · abf668a4#r2.2 · "고친다 — 그 skill의 에픽까지만" — skill 은 겹치는 브랜치가 머지된 뒤 고치기로 했는데, 어디까지 기다리는지가 갈린다. 화면 글 지시를 걷는 로드맵에는 문서가 적은 세 에픽 뒤에 플러그인 폴더 전체의 낱말과 말투를 바꾸는 에픽이 하나 더 있고, 이 문서에는 그 에픽이 없다.
- D2.9 · r2 · adopt · abf668a4#r2.3 · "고친다 — 다시 재서 정하기" — 겹치는 브랜치가 먼저 글을 줄여 크기 기준을 충족하면 이미 기준에 맞는 것은 건드리지 않는다는 방침과 여덟을 모두 고친다는 계획이 충돌한다. 머지 뒤 다시 잰 크기로 분할 대상을 정할까?
- D2.10 · r2 · adopt · abf668a4#r2.4 · "고친다 — 요구사항도 확인" — 코드와 비교 기준이 그대로여도 리뷰의 근거가 된 PR 본문은 바뀔 수 있다. 리뷰 결과를 이어 쓰기 전에 당시의 요구사항까지 같은지 확인할까?
- D3.11 · r3 · adopt · abf668a4#r3.1 · "고친다 — 다시 부르기 허용" — 지휘자가 보낸 품질 리뷰 담당자는 같은 명령을 다시 부를 수 없는데, 압축 뒤에는 진행 파일에 적힌 명령으로 다시 시작하도록 되어 있다. 담당자에게도 압축 복구를 위한 재호출을 허용할까?
- docreview 계수 — spec-distill-59ec298a/2026-12-23-skill-size-compaction-brief-c-1d6f3313a905935b r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-skill-size-compaction-brief-c-1d6f3313a905935b r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-skill-size-compaction-brief-c-1d6f3313a905935b r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0

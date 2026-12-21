---
type: context-audit
payload: 2026-12-07-intent-sync-rethink-brief-context.md
created_at: 2026-12-08
session_id: 83041706-221f-4a15-b798-81092c0964ff
source: spec-distill context-build
---

# 의도 맞추기 다시 짜기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).

## 1. Coverage Ledger

- floor:root_problem — closed — S1 — 사용자 원문 인용(framing 기록 `## 1. 원문`): 「Intent sync 현방식 수정 필요 덜어내는거 관련 그리고 돌아가는 방식 관련해서 처음부터 더 개선 방향 참고 intent sync 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자 그리고 외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자 특히 오늘 기준으로 봐야해 이쪽의 발전은 빠르니까」 · S8 — 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」 (@S1)
- floor:landscape — closed — S3 — 바깥 후보 처분: 「mattpocock grilling (권장)」 하나를 설계 단계까지 가져간다 · S4 — 넘김 방식 근거 처분: 「원문과 문답 기록 그대로 (권장)」 (@S3)
- floor:skepticism — closed — S6 — ST1 판정: 「보완 (builder·orchestrator 추천)」 · S10 — ST2 판정: 「보완 (builder·orchestrator 추천)」 (@S6) (재개방 1회 — 새 trigger — S8 이 grilling 을 그대로 부르는 방향(S3 · S9)과 부딪친다. ST2 를 연다)
- floor:blind_spot — closed — S7 — 「꼭 지킬 것 없음」 · S8 — 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」 · S9 — 「깔아서 부른다 (권장)」 · S6 — 받는 쪽 계약 갈래는 ST1 보완이 다룬다 (@S7)
- floor:open_questions — closed — S11 — 「맞다」: 설계 단계로 넘길 열린 질문 다섯(OQ10–OQ14)과 본체가 정한 것 셋(OQ6 · 판별 기준 · OQ7) (@S11)
- derived:internal_research — closed — 조사 1 · 3 · 6 이 repo_claims 를 냈다 — 조사 행위가 이 차원을 함의한다; S2 — 레포 주장 처분: devbrew 에 이미 있는 것도 재료로 「둘 다 넣는다 (권장)」 · S5 — E5 예약 주장 처분: 「E5 먼저 (권장)」 (@S2)
- derived:existing_dependency_overlap — closed — 이미 의존인 superpowers brainstorming(7.0.2)과 이미 깔린 mattpocock-skills 가 의도 끌어내기를 한다 — 새로 들일 것보다 먼저 볼 후보(조사 1 제안 1); S3 — 이미 깔린 둘 가운데 grilling 을 고르고 superpowers brainstorming 은 고르지 않았다 (@S3)
- derived:downstream_contract — closed — seed · 기록 파일의 꼴을 바꾸면 받는 쪽(raw_source.py · seed-input.md · seed_provenance)과 옛 기록 읽기가 함께 바뀐다(조사 1 제안 3); S4 — 「원문과 문답 기록 그대로 (권장)」 · S6 — ST1 보완: 모델의 메모를 기록 안에 남기고 새 진입 표지를 둔다 (@S4)
- derived:shared_review_engine_scope — closed — docreview 엔진은 reviewing-brief · spec-review · finishing 도 쓴다 — intent-sync 에서 떼기와 엔진 덜어 내기는 범위가 다르다(조사 1 제안 4); S6 — ST1 보완이 취한 것: seed 를 지키는 장치(리뷰 라운드 포함)를 intent-sync 에서 뗀다 — 엔진 자체는 범위 밖(원자료 라운드 1 「산출물까지」) (@S6)
- derived:adoption_form — closed — 깔아서 부를지 · 복사할지 · 방식만 빌릴지와 판별 기준 — existing-first.md 의 정보 여섯 칸 · 쓰는 꼴 여섯 · 상류 추적(조사 1 제안 2 · 9 를 합쳤다); S9 — 「깔아서 부른다 (권장)」 · S10 — ST2 보완: 깔아서 부르되 감싸는 글이 셋을 맡는다 · S12 — 「두고, 설계 첫 걸음에 잰다 (권장)」: 방향은 두되 확정하지 않고 설계 첫 걸음의 실측으로 가르며, 지면 복사해 고친다 · S15 — 「지금 잰다 (권장)」 · 조사 26 — 잰 범위에서 덧씌운 규칙이 지켜지고 부른 글로 돌아왔다 · S18 — 「확정한다 (권장)」: 깔아서 부르고 덧씌우는 꼴로 확정 · 조사 30 · 32 — 꼴에 딸린 대가 셋(추천 기울임 · 질문 수와 사실 질문 · 기록의 근거 빠짐) · S19 — 「꼴은 두고 설계 조건으로 (권장)」 · S21 — 「재지 않고 설계의 확인 조건으로 (권장)」: 추천 기울임이 다른 요청에서도 그런지는 설계가 진짜 글로 잰다 (@S9) (재개방 4회 — R10 — 포화 판정 4: 추천 기울임이 다른 요청에서도 그런지 재지 않았다)
- derived:concurrent_work_conflict — closed — 이슈 337 후속 E5(글 수리)가 intent-sync/SKILL.md 를 경로 예약했고 구현 직전이다(조사 1 제안 6); S5 — 「E5 먼저 (권장)」 · 조사 33 — 열린 PR #391 · #397 이 같은 글을 고친다 · S20 — 「둘이 먼저 들어온다고 보고 설계 (권장)」 (@S5) (재개방 1회 — R10 — 조사 33: 같은 글을 고치는 열린 PR 둘(#391 · #397)이 더 있다)

## 2. Budget

- 질문 라운드: 11 · agent dispatch: 24 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 19/60 (장치별: 커버리지 1 · 맹점 2 · 반론 2 · 레포 조사 7 · 만든 조사 7 · 본체 직접 20)
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 반복 빈 곳 재조사(@S17)
- 포화 판정 3: 아직 — 빈 곳 4개
- 포화 판정 4: 아직 — 빈 곳 5개
- 포화 판정 5: 아직 — 빈 곳 4개
- 포화 판정 5: 사용자 판단 포화(@S24) — 반복 빈 곳

## 3. Steelman 원문

#### ST1 — 다음 단계로 원문과 문답 기록을 그대로 넘기고 줄인 글은 만들지 않는다

##### dispatch 입력

- 의심 방향: 의도 맞추기가 컨텍스트 쌓기로 사용자의 원문과 질문 · 답 기록을 그대로 넘기고, 모델이 줄인 글(intent-seed)은 만들지 않는다. 대안 (가) 짧은 요약 + 원문 경로 (나) 지금처럼 줄인 글 + 달라짐을 막는 장치.
- trigger: landscape 모순 — 조사 5 의 근거가 갈린다(맥락을 줄이라는 쪽: Anthropic context engineering · Amp 의 요약 회귀 · IFScale / 그대로 넘기라는 쪽: Cognition · Laban 외). 그리고 사용자가 이 방향을 이유 없이 추천대로 골랐다(S4).
- goal: S1(원자료 `## 1. 원문` 의 첫 받은 글 전문).
- 전제 목록:
  - P1: 덜어 내는 대상은 seed 로 줄이는 방식과 intent-sync 의 장치 둘 다다. — 원자료 라운드 1 답(적음) · 풀이 확인(고름)
  - P2: 고칠 불편은 넷이다 — 끝까지 오래 걸린다 · 답할 창이 많다 · seed 가 사용자의 말과 달라진다 · 장치가 자주 깨진다. — 원자료 라운드 1 답(라벨)
  - P3: seed 와 기록 파일의 꼴, 컨텍스트 쌓기로 넘기는 모양까지 바꿀 수 있다. — 원자료 라운드 1 답 「산출물까지」
  - P4: 새 intent-sync 는 직접 새로 만들기보다 검증된 것들을 조합해 쓴다. — 원자료 라운드 1 답(적음) · S2 · S3
  - P5: 의도 맞추기와 컨텍스트 쌓기를 두 단계로 나눈 것은 이번에 다시 보지 않는다. — 원자료 풀이 확인(고름)
  - P6: 장치를 덜어 낼 때 꼭 지켜야 하는 것은 미리 정하지 않았다(「꼭 지킬 것 없음」). — 원자료 라운드 2 답(라벨)
  - P7: intent-sync 의 장치 대부분은 줄인 글이 사용자의 말과 달라지는 것을 막으려는 것이라, 줄인 글이 없으면 그 장치가 필요 없어진다. — orchestrator 도출
  - P8: 받는 쪽(컨텍스트 쌓기)은 줄이지 않은 원문과 문답 기록을 읽고도 무엇이 사용자가 확정한 것인지 가를 수 있다. — orchestrator 도출
- 제약 S-id 범위: 원자료(`## 1. 원문` · `## 2. 질문 전체` 의 사용자 줄 전량)와 S2–S5.

##### builder 출력 (verbatim)

~~~~
```yaml
case_for_alternative:
  statement: "(가) 의도 맞추기는 다음 단계 첫머리에 읽힐 짧은 요약(무엇을 할지 · 아직 열린 것)을 쓰고, 사용자의 말로 읽을 원문과 문답 기록은 경로로 함께 넘긴다. 요약에는 지금의 지킴 장치를 붙이지 않는다."
  strongest: "goal 은 「덜어내기」와 「오늘 기준으로 검증된 바깥 것을 조합해 쓰기」다. 바깥의 관리되는 쪽은 모두 '모델이 쓴 짧은 시작 글 + 파일 경로'로 넘긴다. Amp 는 handoff(생성한 시작 프롬프트 + 관련 파일 목록, 사용자가 고칠 수 있는 초안)를 거쳐 2026-05-06 에 자동 압축으로 갔다(「Today's leading frontier models are great at handling compaction」). 사용자가 고른 mattpocock 묶음의 handoff skill 도 대화를 문서로 압축하고, 이미 있는 것은 경로로 가리킨다. Anthropic 은 「smallest possible set of high-signal tokens」와 경로 같은 가벼운 식별자로 그때그때 읽기를 권한다. Laban 외 연구에서 흩어진 요구를 한 지시로 모으면(CONCAT) 원래 성능의 95.1% 를 되찾았고, 논문은 사용자에게 「consolidate before retrying」를 권한다. 받는 쪽은 지금도 seed 의 «다시 검증할 것» 문단을 R1 과 coverage-mapper 첫 dispatch 의 입력으로 쓴다(RC3). 그래서 모델이 쓴 정리 한 겹은 할 일이 있다. 그 정리가 권위를 갖지 않게 해 두면(받는 쪽이 이미 원자료를 사용자의 말로 읽는다 — RC1) 지킴 장치 없이도 남길 수 있다. (나)는 지금 모양 그대로다. 같은 기준에서는 (가)보다 약하다 — 불편 넷 가운데 셋의 원인으로 꼽힌 장치를 그대로 지니기 때문이다."
case_for_current:
  strongest: "고칠 불편 넷(P2) 가운데 「seed 가 내 말과 달라진다」는 줄인 글이 없으면 생기지 않는다. 나머지 셋(오래 걸림 · 창이 많음 · 자주 깨짐)은 SKILL.md 의 약 2/3 가 seed 를 지키는 데 쓰인다는 데서 온다. `## 검증` 426–1064 의 리뷰 엔진 라운드 · codex · 재비판 · 편집 공시, 게이트 앞의 덜어 낸 것 · 되살리기 · marks · check_seed 가 그 자리다(RC4 · RC11). 이 장치는 이번 실행에서 두 번 다 codex 한도로 반쯤 꺼졌다(RC10). 2 라운드를 돌았는데도 「손질하는 것이 아니라」라는 원문에 없는 대비가 '지적할 만하지 않음'으로 살아남았다(RC7). 받는 쪽은 이미 원자료를 사용자의 말로 읽고 seed 는 '모델이 줄인 글'로 낮춰 둔다(RC1 · RC2). 지금 장치는 권위를 이미 잃은 문서를 지키는 셈이다. 넘길 기록은 짧다. 이번 원문과 문답은 약 40줄이고 seed 는 16줄이다. 그래서 바깥의 '줄여라' 근거(Chroma 의 약 113k 토큰, IFScale 의 지시 500개, Amp 의 긴 코딩 스레드)가 재는 크기에 닿지 않는다. 같은 기록을 한 파일로 첫 턴에 주면 Laban 의 SHARDED(정보를 여러 턴에 흘림)가 아니라 정보가 처음부터 다 있는 조건에 가깝다. Cognition 은 「share full agent traces, not just individual messages」, Anthropic 은 경로로 넘겨 '전화 놀이'를 줄이라고 한다. 사용자가 고른 grilling 은 산출물 없이 대화 속의 공유된 이해로 끝난다. 기본 게이트 「이어서 컨텍스트 쌓기 (권장)」 는 같은 턴에 다음 단계를 부르므로 원문은 이미 맥락 안에 있다(RC8)."
premise_refutation:
  hits: []
premise_list_challenge: "전제와 정면으로 부딪는 근거는 없다. 다만 빠졌거나 근거가 낡은 전제가 다섯 있다. (1) P8 은 'orchestrator 도출'로 적혀 있지만 이미 구현돼 있다. 받는 쪽 state-file.md 「원자료 — 판결 뒤」가 원문 절과 질문 전체 절을 사용자의 말로 읽고, seed 를 '모델이 줄인 글'로 정한다(RC1). 그래서 이 방향은 새 설계라기보다 남는 한 겹을 걷는 일이다. 근거를 그렇게 고쳐 적어야 한다. (2) 빠진 전제: seed 만 공급하는 소비처가 둘 있다 — R1 «지금 이해»의 재료와 coverage-mapper 첫 dispatch 의 입력(seed 와 그 «다시 검증할 것» 문단)이다(RC2 · RC3). Phase 0 의 추론 · 열린 것(이번 seed 의 마지막 문단, 긴 초안 11–19항)을 무엇이 대신 나를지가 전제에 없다. 원문과 문답만 넘기면 이 목록이 사라진다. (3) 빠진 전제: 받는 쪽은 seed frontmatter 의 `type: intent-seed` 줄을 seed 를 알아보는 「유일한 표지」로 쓴다. raw_source.py 는 seed 이름에서 기록 파일 경로를 짓는다(RC9). P3 은 바꿔도 된다고 허락할 뿐이다. 새 진입 열쇠(무엇을 `@` 로 넘기고 무엇으로 알아보나)가 필요하다는 사실은 적혀 있지 않다. (4) 빠진 전제: '넘길 기록이 짧다'. 원문은 붙여 넣은 대화 로그 · 자료일 수도 있다(SKILL.md 「## 진입 단계」 4). 그 경우 원문만 통째로 넘기면 Chroma 의 길이 저하가 닿는다. 경로로 주고 그때그때 읽게 하는 것으로 풀린다. (5) 사용자는 S4 를 이유 없이 「(권장)」 그대로 골랐다. 원문 goal 에는 넘기는 모양에 대한 사용자 자신의 말이 없다. 그러니 S4 는 사용자 제약이라기보다 받아들여진 추천이다. 같은 입력이 반복된 것은 아니다."
recommendation: refined
refined_takes: "사용자의 말은 원문 절과 문답 기록(풀이 확인 결과 · (라벨)/(적음) 표시 포함) 그대로를 유일한 운반체로 넘긴다. 모델이 사용자의 의도를 다시 써 요약한 글(seed)은 만들지 않는다. 그래서 그 글을 지키는 장치 — seed 리뷰 라운드(docreview · codex · 재비판 · 편집 공시), 덜어 낸 것 표와 되살리기 질문, marks · classify 의 문장 대조, check_seed — 를 intent-sync 에서 뗀다. 기록이 길 수 있으니 받는 쪽에는 글을 싣지 않고 경로로 준다."
refined_drops: "'모델이 쓴 글은 하나도 없다'는 절대형을 버린다. Phase 0 이 알게 된 추론 · 열린 것 · 확인하지 않은 것(지금의 «다시 검증할 것»)은 '모델의 메모'라는 표시를 달고 기록 안에 한 덩어리로 남긴다. 받는 쪽은 그 메모를 전부 미확인으로 읽는다. 메모는 사용자의 말을 바꿔 쓰지 않으므로 지킴 장치를 붙이지 않는다. R1 과 coverage-mapper 첫 dispatch 가 이 메모를 입력으로 받게 고친다. seed frontmatter 표지 대신 기록 파일을 알아보는 새 진입 열쇠를 둔다."
evidence:
  - url: "https://cognition.com/blog/dont-build-multi-agents"
    supports: current
    claim: "원칙 「Share context, and share full agent traces, not just individual messages」와 「Actions carry implicit decisions」. 같은 글에서 긴 작업에는 기록을 압축하는 전용 모델을 쓰지만 맞추기 어렵다고 한다(2025-06-12)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/html/2505.06120"
    supports: both
    claim: "여러 턴에 흩어 준 요구(SHARDED)는 평균 39% 떨어진다. 한 지시로 합친 CONCAT 은 FULL 의 95.1% 다. 손실은 정보가 쪼개져서가 아니라 여러 턴의 미완 대화에서 일찍 가정을 세우는 데서 온다. 사용자에게 「consolidate before retrying」를 권한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
    supports: both
    claim: "「smallest possible set of high-signal tokens」를 지향한다. 압축은 먼저 recall 을 최대로 하고 그 다음 precision 을 다듬으라고 한다. 파일 경로 같은 가벼운 식별자를 두고 그때그때 읽으라고 한다(2025-09-29)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/multi-agent-research-system"
    supports: current
    claim: "「Subagent output to a filesystem to minimize the 'game of telephone'」 — 결과를 외부에 저장하고 가벼운 참조만 넘겨 단계를 거치며 정보가 새는 것을 막는다(2025-06-13)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://ampcode.com/news/handoff"
    supports: alternative
    claim: "2025-10-23 에 압축을 빼고 handoff 를 들였다. 압축은 lossy 이고 요약 위에 요약을 쌓는다고 했다. handoff 는 생성한 시작 프롬프트와 관련 파일 목록을 만들고, 사용자가 보내기 전에 초안을 고칠 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://ampcode.com/news/neo"
    supports: alternative
    claim: "2026-05-06 에 「So handoff is out. Compaction is in.」 — 맥락 창이 90% 차면 자동 압축한다. 이유는 「Today's leading frontier models are great at handling compaction」이다. 긴 스레드의 맥락 창 관리 문제이지 단계 사이에 사용자 의도를 넘기는 문제가 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2507.11538"
    supports: alternative
    claim: "IFScale: 동시 지시가 늘수록 준수가 떨어진다. 500개에서 가장 좋은 모델도 약 68% 이고, 앞쪽 지시에 치우친다. 재는 크기는 수백 개의 지시다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.trychroma.com/research/context-rot"
    supports: both
    claim: "입력이 길수록 단순 과제도 불안정해진다. LongMemEval 에서 약 300 토큰의 골라 준 입력이 약 113k 토큰의 전체 입력보다 모든 모델에서 크게 나았다(2025-07-14). 이번 기록(수십 줄) 크기에는 닿지 않고, 원문이 긴 붙여넣기일 때 닿는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md"
    supports: current
    claim: "grilling 은 앞선 결정이 정해진 질문(frontier)만 묻고, 질문마다 추천을 단다. 환경 사실은 새 맥락의 하위 agent 로 찾고 결정은 사용자에게 맡긴다. 빈 frontier 와 공유된 이해 확인으로 끝나며 따로 만드는 산출물이 없다. 덧붙여 확인한 것: 레포 README 기준 grill-me · grill-with-docs 가 이 skill 을 기반으로 쓰고, 레포는 커밋 597 · 별 341.7k 다."
    touches: [P4]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/handoff/SKILL.md"
    supports: alternative
    claim: "같은 묶음의 handoff skill 은 대화를 다음 agent 용 문서로 압축한다. 이미 spec · ADR · issue 등에 있는 것은 다시 적지 않고 경로 · URL 로 가리킨다. 작성 시각과 '그때 참이었다'는 단서를 단다."
    touches: [P4]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "### 원자료 — 판결 뒤"
    line: 65
    claim: "받는 쪽은 이미 framing 을 거친 컨텍스트 쌓기에서 사용자의 말을 seed 가 아니라 기록 파일의 원자료(`## 1. 원문` · `## 2. 질문 전체` 의 답 줄 · `## 6. 리뷰 결정` 문구)로 읽는다. 「seed 는 모델이 줄인 글이다」라고 명시한다."
    touches: [P8]
    decides: []
  - id: RC2
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "§6 `S1` 은 seed 가 아니라 원자료다"
    line: 8
    claim: "brief §6 S1 에는 원자료를 글자 그대로 싣고, seed 는 원자료를 못 찾았을 때만 싣는다. seed 고유의 쓰임은 «다시 검증할 것» 문단이 R1 «지금 이해» · 질문의 재료이자 coverage-mapper 첫 dispatch 입력이 되는 것이다(9–10행)."
    touches: [P7, P8]
    decides: []
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "## coverage-mapper dispatch — 「R1 첫 질문 전 필수 1회. 입력: seed 전문(모델이 줄인 글)과 그 «다시 검증할 것» 문단, 원자료의 경로」"
    line: 425
    claim: "필수 첫 dispatch 의 입력이 seed 와 그 «다시 검증할 것» 문단이다. 원자료는 이미 경로로만 준다. seed 를 없애면 이 입력을 무엇이 대신할지 정해야 한다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "## 검증 — 「seed 는 공유 문서 리뷰 엔진으로 리뷰합니다」"
    line: 426
    claim: "1355줄 가운데 `## 검증`(426–1064)이 seed 를 대상으로 하는 리뷰 엔진 라운드(번들 · 프로필 · codex · 탐지/재비판 dispatch · 처분 게이트 · 저자 편집 공시)다. 이어지는 degrade · 게이트 앞 공시 · 게이트 직전 검사 셋도 대부분 seed 를 지킨다. 장치 대부분이 seed 를 지킨다는 P7 을 줄 수로 뒷받침한다."
    touches: [P7]
    decides: [OQ6, OQ7]
  - id: RC5
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "PROFILE=\"${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/brief.md\""
    line: 274
    claim: "리뷰 엔진은 brief 리뷰(reviewing-brief)와 설계문서 리뷰(spec-review, `docreview-profiles/design-doc.md`)도 쓴다. 그래서 intent-sync 에서 떼는 일과 엔진 자체를 덜어 내는 일은 다른 결정이다."
    touches: []
    decides: [OQ6]
  - id: RC6
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "### 라운드 1 — 탐지 1 (doc-critic) — 「초안에서는 「등」이 빠졌습니다」"
    line: 118
    claim: "이번 실행에서 압축이 원문의 「플러그인 플랫폼 스킬 등」을 닫힌 목록으로 좁혔고, 리뷰 라운드 1 이 이를 잡아 고쳤다. 지킴 장치가 실제 어긋남을 잡은 사례다. 그 어긋남 자체는 압축이 만들었다."
    touches: [P7]
    decides: [OQ6]
  - id: RC7
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "### 라운드 2 — 탐지 1 (doc-critic) — 「「손질하는 것이 아니라 근본적으로」라는 대비」"
    line: 182
    claim: "원문은 「현방식 수정 필요」와 「근본적으로 다시」를 함께 말했다. seed 의 「손질하는 것이 아니라」라는 대비는 '낼 만하지 않음'으로 2 라운드를 통과해 남았다. 지킴 장치가 있어도 어긋남이 다 걸러지지 않는다."
    touches: [P7]
    decides: []
  - id: RC8
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "「이어서 컨텍스트 쌓기 (권장)」(얻음: 이 대화의 맥락을 안고 컨텍스트 쌓기를 같은 턴에 시작한다"
    line: 1143
    claim: "기본 게이트는 같은 턴에 Skill 도구로 context-build 를 부른다. 이 길에서는 원문과 문답이 이미 맥락 안에 있다. 넘기는 파일이 결정적으로 쓰이는 것은 「/new 후」 · 재개 · brief S1 의 길이다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "「그 frontmatter 줄이 seed 를 알아보는 유일한 표지다」"
    line: 5
    claim: "받는 쪽은 `type: intent-seed` 줄로 seed 를 알아보고, raw_source.py 는 seed 이름의 `.md` 를 `.audit.md` 로 바꿔 원자료를 찾는다(raw_source.py 독스트링 24행). seed 를 없애면 진입 열쇠와 찾는 길을 새로 정해야 한다."
    touches: [P3]
    decides: []
  - id: RC10
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "## 5. degrade — 「codex 가 빠진 까닭: 사용 한도에 걸렸다(stderr_kind: quota). 라운드마다 한 번씩 모두 2회 불렀고 둘 다 실패했다.」"
    line: 234
    claim: "이번 실행에서 seed 리뷰의 다른 모델 리뷰가 두 라운드 모두 돌지 못했다. 장치가 자주 깨진다는 불편(P2)의 실례다."
    touches: [P2]
    decides: [OQ6]
  - id: RC11
    path: "plugins/spec-distill/references/compression.md"
    anchor: "## 확정 표시와 마지막 문단 — 「압축이 문장을 다시 쓰면 표시는 따라가지 않는다」"
    line: 61
    claim: "«(사용자 확인)» 표시와 marks 대조는 seed 문장이 확인된 풀이와 글자째 같은지를 재는 장치다. seed 가 없으면 대조할 대상이 없다."
    touches: [P7]
    decides: []
```

판정을 짧게 정리하면 이렇습니다.

- **전제와 부딪는 근거는 없습니다.** 바깥 조사에서 갈렸던 근거들은 서로 다른 문제를 잽니다.
  - '줄여라' 쪽(Amp · Chroma · IFScale)은 10만 토큰대 긴 스레드의 맥락 창 관리나 지시 수백 개를 잽니다. 단계 사이에 사용자의 의도를 넘기는 일과는 다른 문제입니다.
  - '다 넘겨라' 쪽(Cognition · Laban)은 암묵 결정을 잃는 것과, 여러 턴에 정보를 흘리는 것을 잽니다.
  - 이번에 넘길 기록은 수십 줄이라 두 쪽이 실제로 충돌하지 않습니다.
- **추천은 refined 입니다.** 사용자의 말은 원문과 문답 그대로만 나르고, seed 와 그 지킴 장치는 뗍니다. 다만 Phase 0 의 추론과 열린 것은 '모델의 메모'로 표시해 기록 안에 남깁니다. 받는 쪽의 R1 과 coverage-mapper 가 지금 seed 에서 그것을 받아 쓰기 때문입니다(RC2 · RC3).
- **빠진 전제가 둘 있습니다.** seed 를 없애면 정해야 할 것입니다.
  - 그 메모를 무엇이 대신 나르는가
  - 새 진입 열쇠: 지금은 seed frontmatter 표지와 raw_source.py 가 그 역할을 한다(RC9)

읽은 레포 파일(절대경로):
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/intent-sync/SKILL.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/references/compression.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/context-build/SKILL.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/context-build/references/seed-input.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/context-build/references/state-file.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/scripts/raw_source.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/scripts/seed_provenance.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/reviewing-brief/SKILL.md (docreview 프로필 줄만 grep 으로)

Sources:
- [Cognition — Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
- [Laban 외 — LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/html/2505.06120)
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Anthropic — How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Amp — Handoff (No More Compaction)](https://ampcode.com/news/handoff)
- [Amp — Amp, Rebuilt](https://ampcode.com/news/neo)
- [Amp — Chronicle](https://ampcode.com/chronicle)
- [IFScale — How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538)
- [Chroma — Context Rot](https://www.trychroma.com/research/context-rot)
- [mattpocock/skills — grilling SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md)
- [mattpocock/skills — handoff SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/handoff/SKILL.md)
- [mattpocock/skills — README](https://github.com/mattpocock/skills)
~~~~

##### 게이트-전 확인

- 확인 RC33 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#### 원자료 — 판결 뒤 — 주장과 일치(63행~: 「사용자의 말은 seed 가 아니라 framing 기록 파일의 원자료다」 · 「seed 는 모델이 줄인 글이다」) [부착 P8 — 확인: 충돌 아님, P8 이 이미 구현돼 있다는 뒷받침]
- 확인 RC34 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#§6 `S1` 은 seed 가 아니라 원자료다 — 주장과 일치(8–10행: «다시 검증할 것» 문단은 R1 재료이자 coverage-mapper 첫 dispatch 의 입력) [부착 P7 · P8 — 확인: 충돌 아님]
- 확인 RC35 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md### coverage-mapper dispatch — 주장과 일치(420 · 425 · 464행)
- 확인 RC36 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md### 검증 — `## 검증` 은 426–1064행(639줄, 전체 1,354줄의 47%)이다. 「약 2/3」 는 뒤의 degrade · 게이트 절(1065–1350)까지 더한 값이고 그 절이 전부 seed 를 지키는 것은 아니다 [부착 P7 — 확인: 충돌 아님, 뒷받침이되 비율은 47% 이상 68% 이하]
- 확인 RC37 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#PROFILE="${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/brief.md" — 주장과 일치(274행 등 네 자리). spec-review 쪽 프로필 줄은 이 확인에서 grep 에 잡히지 않아 RC31 의 줄 수(39)로 갈음한다
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#### 라운드 1 — 탐지 1 (doc-critic) — 주장과 일치(118행: 「초안에서는 「등」이 빠졌습니다」) [부착 P7 — 확인: 충돌 아님]
- 확인 RC39 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#### 라운드 2 — 탐지 1 (doc-critic) — 주장과 일치(182 · 226행: 「손질하는 것이 아니라」 대비가 남았다) [부착 P7 — 확인: 충돌 아님]
- 확인 RC40 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「이어서 컨텍스트 쌓기 (권장)」 — 주장과 일치(1143행: 「이 대화의 맥락을 안고 컨텍스트 쌓기를 같은 턴에 시작한다」)
- 확인 RC41 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행 · raw_source.py 24행 — RC25 · RC26 과 같은 자리) [부착 P3 — 확인: 충돌 아님, P3 에 빠진 것을 짚는다]
- 확인 RC42 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 5. degrade — 주장과 일치(234행: codex 2회 모두 한도 실패) [부착 P2 — 확인: 충돌 아님, 실례]
- 확인 RC43 — 확인 — plugins/spec-distill/references/compression.md### 확정 표시와 마지막 문단 — 주장과 일치(54 · 61행) [부착 P7 — 확인: 충돌 아님]
- 부착 웹 주장 — grilling 본문 → P4: 확인(조사 7 에서 받은 최신 본문과 일치 — 산출물 없음 · frontier · 추천 답. 「커밋 597 · 별 341.7k」 는 다시 확인하지 않음). 충돌 아님
- 부착 웹 주장 — mattpocock handoff 본문 → P4: 확인(깔린 1.3.1 의 handoff 16줄과 일치 — 대화를 문서로 줄이고 있는 것은 경로로 가리킨다). 충돌 아님
- 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건(hits 빈 배열)
- 계수: 근거 10 중 부착 2 · 리포 주장 11 중 확인 11
- 본체가 다시 확인하지 않은 것: Cognition · Laban 외 · Anthropic 글 둘 · Amp 글 둘 · IFScale · Chroma 의 인용과 수치(비부착 여덟)
- 이번 실례의 크기: 원문 + 문답 49줄 · seed 15줄(builder 는 약 40줄 · 16줄이라 했다)

##### 사용자 선택

- S6 — 「보완 (builder·orchestrator 추천)」(verdict: refined). 버림은 builder 의 refined_drops 그대로다.

#### ST2 — 의도 맞추기의 질문 라운드를 mattpocock grilling 을 깔아서 그대로 불러 돌린다

##### dispatch 입력

- 의심 방향: 의도 맞추기의 질문 라운드를 바깥 skill `grilling` 을 깔아서 그대로 불러 돌린다(S3 · S9). 대안 (가) 복사해 들여 이쪽 규칙에 맞게 고친다 (나) 방식만 빌린다 (다) grilling 을 쓰지 않고 공식 권장 꼴(짧은 인터뷰 지시)로 둔다.
- trigger: 기존 사용자 제약과의 충돌 — S8 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」. grilling 은 조사 전에 설계 나무의 결정을 추천 답과 함께 하나도 남기지 않고 정하려 한다(본문 1차 확인).
- goal: S1(원자료 `## 1. 원문` 의 첫 받은 글 전문).
- 전제 목록:
  - P1: 덜어 내는 대상은 seed 로 줄이는 방식과 intent-sync 의 장치 둘 다다. — 원자료 라운드 1 답(적음) · 풀이 확인(고름)
  - P2: 고칠 불편은 넷이다 — 끝까지 오래 걸린다 · 답할 창이 많다 · seed 가 사용자의 말과 달라진다 · 장치가 자주 깨진다. — 원자료 라운드 1 답(라벨)
  - P3: 새 intent-sync 는 직접 새로 만들기보다 검증된 것들을 조합해 쓴다. — 원자료 라운드 1 답(적음) · S2
  - P4: 의도 맞추기와 컨텍스트 쌓기를 두 단계로 나눈 것은 이번에 다시 보지 않는다 — 바깥 조사는 뒤 단계의 몫이다. — 원자료 풀이 확인(고름)
  - P5: 사용자의 말에서 방향이나 제약이 조사 없이 과하게 잡히는 것은 원치 않고, 잡는다면 trade-off 로 사용자에게 알려져야 한다. — S8
  - P6: 장치를 덜어 낼 때 꼭 지킬 것은 없다. — S7
  - P7: 사용자의 말은 원문과 문답 기록 그대로 넘기고, 의도 맞추기 단계의 추론 · 열린 것은 모델의 메모로 남긴다. — S4 · S6
  - P8: 질문 라운드의 뼈대로 grilling 을 고르고 깔아서 부르기로 했다. — S3 · S9
  - P9: grilling 을 깔아서 부르면 의도 맞추기는 그 앞뒤(기록 쓰기 · 넘김)만 맡는 얇은 글이 된다. — orchestrator 도출
- 제약 S-id 범위: 원자료(`## 1. 원문` · `## 2. 질문 전체` 의 사용자 줄 전량)와 S2–S9.

##### builder 출력 (verbatim)

~~~~
grilling 은 S8 과 정면으로 부딪히지 않습니다. 다만 그대로 부르면 S8 을 어기고, 감싸는 글이 P9 가 말한 것보다 일을 더 맡아야 합니다. 그래서 refined 를 추천합니다. 깔아서 부르는 길(S9)은 유지하고, 의도 맞추기가 질문의 경계를 정합니다.

먼저 정정할 사실이 있습니다. 이 기계에 깔린 grilling 은 main 과 판이 다릅니다.
- 깔린 판: `~/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/1.3.1/skills/productivity/grilling/SKILL.md`(31줄).
- 이 판은 공식 마켓 항목이 커밋 49dd158 로 박아 둔 사본입니다.
- 12-04 의 동작 변경(#1553)과 10-29 의 변경(#1341)이 들어 있지 않습니다. 「Don't block on it」 문장이 아직 남아 있습니다.
- 본체가 말한 「12-04 에 본문이 바뀌었다」 는 main 의 이야기입니다. 사용자가 실제로 돌리는 판의 이야기가 아닙니다.

```yaml
case_for_alternative:
  statement: "(가) grilling 본문(MIT, 깔린 판 기준 31줄)을 복사해 들인다. S8 에 걸리는 두 자리 — 8·24행(질문마다 추천 답 하나, 「yes」 가 추천을 받는다)과 30행(frontier 가 빌 때까지, 「nothing left silently assumed」) — 만 이쪽 규칙으로 고쳐 쓴다."
  strongest: "goal 은 덜어 내기와 바깥의 검증된 것을 그대로 가져오기다. 그 기준으로 보면 grilling 에서 값이 있는 것은 넷이다 — 결정 나무 · 라운드마다 frontier 를 한꺼번에 묻기 · 사실은 직접 찾고 결정은 사용자에게 · 공유 이해 확인 전에는 움직이지 않기. 넷 다 30줄 안의 글이라 복사 비용이 거의 0이다. 깔아서 부르면 세 가지가 따라온다. (1) S8 과 부딪히는 두 줄을 감싸는 글로 덮어야 하는데, 불린 skill 의 명시 지시와 감싸는 글 중 무엇이 이기는지는 정해져 있지 않다. (2) 판을 묶을 수 없다. 그 레포에는 `mattpocock-skills--v` 꼴 태그가 없다. 공식 문서대로면 자기 레포를 가진 플러그인은 판 제약을 걸 때 설치가 실패하므로, 제약 없이 공식 마켓의 커밋 핀을 따라가게 된다. (3) 바깥이 동작을 자주 바꾼다. 10-07(yes 수락 문장 추가) · 10-29 · 12-04 로 두 달 사이 세 번이고, 그중 10-07 변경이 바로 S8 과 부딪히는 문장을 넣었다. P2 의 「장치가 자주 깨진다」 를 바깥 쪽에서 다시 들이는 셈이다. 복사하면 그 두 줄을 한 번 고치고 끝나며, 그 판이 굳는다."
case_for_current:
  strongest: "사용자가 원한 것은 「그대로 가져올만한 완성도 높고 관리되고 있는」 것이고, S9 에서 깔아서 부르기를 골랐다. grilling 은 모델이 부를 수 있는 skill 이다. 공식 마켓(claude-plugins-official)이 커밋 핀으로 싣고 있어서, 업스트림 main 이 바뀌어도 마켓이 핀을 옮기기 전에는 사용자 판이 바뀌지 않는다. 판이 묶여 있는 효과다. S8 과의 충돌은 grilling 의 글을 뒤집지 않고 그 낱말로 풀 수 있다. 8행은 frontier 를 「prerequisites 가 이미 정해진 결정」 으로 정의한다. 의도 맞추기가 「바깥 조사가 필요한 방향 · 제약 결정은 prerequisite(뒤 단계 조사)가 아직 안 정해졌다」 고 선언하면, 그 결정은 frontier 에 오르지 않는다. 그러면 추천 답도 붙지 않고 P4 대로 뒤 단계로 넘어간다. 13행은 질문 본문에 「multiple paragraphs, including multiple choices」 를 허용하므로, 트레이드오프를 본문에 싣는 것도 grilling 과 어긋나지 않는다. 바깥 의존도 새 틀이 필요 없다. spec-distill 은 superpowers 를 이미 `dependencies.md` 의 「알림」 행으로 다룬다. grilling 의 라운드 방식(번호 붙인 질문 묶음, 채팅 글)은 P2 의 「끝까지 오래 걸린다 · 답할 창이 많다」 를 직접 줄인다."
premise_refutation:
  hits: [P9]
  why: "P9 「grilling 을 깔아서 부르면 의도 맞추기는 그 앞뒤(기록 쓰기 · 넘김)만 맡는 얇은 글이 된다」 와 충돌한다. 근거는 깔린 판 grilling SKILL.md 의 8 · 24 · 28 · 30행이다. 8 · 24행은 frontier 의 모든 질문에 추천 답을 달고 「yes」 가 그것을 받게 한다. 28행은 사실은 환경(filesystem, tools)에서 찾고 결정은 전부 사용자에게 묻게 한다. 30행은 나무의 모든 가지를 돌아야 끝난다. 이 파이프라인의 기존 경계는 SKILL.md `### 탐색 경계`(311–324행)의 질문 라우팅이다 — 사용자만 아는 답은 여기서 묻고 바깥에서 찾을 것은 다음 단계로 넘긴다. grilling 에는 이 경계가 없다. 그대로 부르면 바깥 조사가 필요한 방향 결정까지 조사 전에 추천 답과 함께 frontier 에 오르므로 P5(S8)를 어긴다. 막으려면 감싸는 글이 «중간» 에서 세 가지를 정해야 한다. ① 어느 결정이 조사 전이라 frontier 밖인가(경계 판정) ② 추천 답에 트레이드오프와 근거 갈래를 싣기 ③ 「yes」 로 받은 추천을 사용자가 직접 한 말과 갈라 적기. ③은 context-build `seed-input.md` 18–24행이 확인된 사용자 문장을 다시 묻지 않기 때문에 필요하다. grilling 은 파일에 아무것도 쓰지 않으므로 기록 계약도 전부 감싸는 쪽 몫이다. 그래서 감싸는 글은 앞뒤만 맡지 않는다. 또 판을 태그로 묶을 수 없어서(Claude Code 의존 문서), 이 덧씌움이 기대는 문장이 공식 마켓의 핀 이동 때 조용히 바뀔 수 있다. main 은 12-04 에 28행의 한 문장을 이미 지웠다."
premise_list_challenge: "전제 목록에 결함이 셋 있다. (1) P8 과 P5 가 서로 긴장한다. P8 의 근거인 S3 · S9 는 둘 다 「(권장)」 을 고른 답이다. S9 는 바깥 의존의 판 고정 가능성 · 업스트림 변경 빈도 · 공식 마켓 핀 같은 조사 없이 정해졌다. 이것이 S8 이 말한 「조사 없이 잡힌 방향」 의 한 예다. 대안 (가)는 S9 가 닫은 길이지만, 이 게이트가 S8 과의 충돌로 열렸기 때문에 견줄 대상으로 두었다. 나는 (가)가 최선이라고 판단하지 않는다(추천은 refined). (2) 빠진 전제가 있다. 「추천 답을 «예» 로 받은 결정이 다음 단계에서 어떤 지위를 갖는가」 가 어디에도 없다. 지금 받는 쪽(seed-input.md)은 확인된 문장을 다시 묻지 않는다. grilling 이 들어오면 «예» 하나가 사용자 결정으로 넘어갈 길이 생긴다. P7 의 「모델의 메모」 가 이 경우까지 덮는지 정해야 한다. (3) P6(꼭 지킬 것 없음)과 P5 가 함께 서 있다. P5 는 S7 과 같은 질문에 사용자가 직접 적은 말이므로 사실상 「꼭 지킬 것」 하나로 읽는 편이 맞다. 같은 입력을 받았다는 느낌은 없다."
recommendation: refined
refined_takes: "grilling 을 깔아서 부르는 길(S9)과 그 뼈대를 그대로 쓴다 — 결정 나무, 라운드마다 frontier 를 번호 붙여 한꺼번에 묻기, 환경 사실은 하위 agent 가 찾고 결정은 사용자에게, 공유 이해를 확인받기 전에는 넘기지 않기. 의존은 plugin.json 이 아니라 `dependencies.md` 의 알림 행으로 둔다(superpowers 선례). 잰 판(1.3.1, 공식 마켓 핀 49dd158)을 적는다."
refined_drops: "P9 의 「앞뒤만 맡는 얇은 글」 을 버린다. 감싸는 글은 grilling 의 낱말로 세 가지를 더 맡는다. ① 바깥 조사가 필요한 방향 · 제약 결정은 prerequisite 가 정해지지 않았다고 선언한다. 그 결정은 frontier 에 올리지 않고 추천도 달지 않으며, 열린 것으로 뒤 단계에 넘긴다(지금 `### 탐색 경계` 의 질문 라우팅을 그대로 옮김). ② 남는 추천 답마다 본문에 얻음 · 내줌(트레이드오프)과 근거 갈래(사용자의 말 / 레포 사실 / 모델 짐작)를 싣는다 — S8. ③ 「yes」 로 받은 추천은 기록에서 사용자가 직접 한 말과 가르고 모델의 메모 쪽에 둔다. 받는 쪽이 이를 확인된 사용자 결정으로 읽지 않게 하기 위해서다 — P7. 「frontier 가 빌 때까지 모든 가지」 라는 종료 조건은 「사용자만 답할 수 있는 가지가 빌 때까지」 로 읽는다."
evidence:
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md"
    supports: alternative
    claim: "main 의 grilling 은 frontier 의 모든 질문에 추천 답을 달고(「Ask the whole frontier in one round: number each question and give your recommended answer.」), 「Word each question so \"yes\" accepts your recommended answer.」 라고 쓴다. 트레이드오프 · 대안 · 장단점은 언급하지 않는다. 종료는 「The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed.」 이고, 파일이나 기록을 쓰라는 지시는 없다."
    touches: [P5, P9]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/49dd158d1076134a641b33efb035946536778336/skills/productivity/grilling/SKILL.md"
    supports: both
    claim: "공식 마켓이 박아 둔 커밋(49dd158)의 grilling 에는 yes 수락 문장과 「Don't block on it: a running exploration is an unsettled prerequisite」 가 있고, 「fresh context window」 는 없다. 이 기계에 깔린 1.3.1 사본과 같고 main 과는 다르다. 사용자 판은 마켓 핀으로 묶여 있고(current 쪽), 그 핀이 옮겨질 때 동작이 조용히 바뀐다(alternative 쪽)."
    touches: [P8, P9]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "1.3.1 (claude-plugins-official, commit 49dd158)", latest: "main 72188b2 (2026-12-04) · 최신 태그 v1.3.2 (2026-10-29)"}
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills/commits/main/skills/productivity/grilling/SKILL.md"
    supports: alternative
    claim: "grilling 본문은 2026-06-12 이후 16번 바뀌었다. 동작 수준 변경이 2026-10-07(#1193 yes 가 추천을 받도록) · 10-29(#1341 하위 agent 를 fork 대신 새 컨텍스트로) · 12-04(#1553 하위 agent 가 탐색하는 동안 질문을 멈춤)로 두 달에 세 번이다. S8 과 부딪히는 yes 수락 문장은 10-07 에 들어왔다."
    touches: [P2, P9]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills/tags"
    supports: alternative
    claim: "태그는 v1.0.0–v1.3.2 와 mattpocock-skills@1.0.0 뿐이다. Claude Code 판 제약이 찾는 `<plugin-name>--v<version>` 꼴은 없다."
    touches: [P8, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: alternative
    claim: "판 제약은 `<plugin-name>--v<version>` 태그에 맞춰 풀린다. 자기 레포를 가진 플러그인에 맞는 태그가 없으면 설치가 「has no git tag satisfying」 로 실패한다. 제약이 없으면 새 릴리스를 그대로 받아 「your plugin breaks for everyone who updates」 할 수 있다. 다른 마켓의 의존은 루트 마켓의 `allowCrossMarketplaceDependenciesOn` 허용 목록이 있어야 설치된다."
    touches: [P8, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json"
    supports: current
    claim: "공식 마켓의 mattpocock-skills 항목은 url 소스로 커밋 49dd158 에 박혀 있고 version 칸이 없다. 업스트림 main 의 변경은 마켓이 핀을 옮길 때만 사용자에게 간다."
    touches: [P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/README.md"
    supports: current
    claim: "grilling 은 모델이 부를 수 있는 skill(Productivity, model-invoked)이다. grill-me 는 사용자만 부르는 진입점이다. Claude Code 설치는 `mattpocock-skills@claude-plugins-official` 이고 기본으로 스스로 갱신된다. 플러그인 하나에 skill 이 여럿 함께 들어온다."
    touches: [P3, P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: alternative
    claim: "공식 문서는 「Interview me until you could write the spec, then write it to SPEC.md.」 꼴을 권하고, Claude 가 아직 정하지 않은 부분을 객관식으로 물으며 답이 spec 이 될 때까지 계속 묻는다고 적는다. 바깥 의존 없는 기본 기능 경로(대안 다)다. 추천 답이나 「yes 수락」 지시는 담지 않는다."
    touches: [P3]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md"
    supports: current
    claim: "관리되는 다른 명확화 도구(spec-kit clarify)도 「Present your recommended option prominently at the top with clear reasoning」 로 추천 답을 앞세운다. 다만 질문은 「EXACTLY ONE question at a time」, 세션 전체 「Maximum of 5 total questions」 로 묶는다. 추천 답은 업계 관례이고, 그 위험은 상한과 근거 제시로 다룬다."
    touches: [P5]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2412.15584"
    supports: alternative
    claim: "무작위 실험(400명)에서 사람들은 자신 있게 제시된 LLM 조언에 과하게 기댔다(「Users may over-rely on LLM advice that is confidently stated but wrong」). 개입은 과의존을 줄였지만 적절한 의존을 대체로 높이지 못했다. 조사 전 추천 답을 「yes」 하나로 받게 하는 꼴의 위험을 뒷받침한다(직접 같은 설계를 잰 연구는 아니다)."
    touches: [P5]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 탐색 경계 — 레포는 읽고, 웹은 이름 확인만 / 「**질문 라우팅**: 답을 사용자만 알 수 있으면 여기서 묻고, 사용자 밖에서 찾아야 하면 다음 단계로 넘깁니다.」"
    line: 323
    claim: "지금 의도 맞추기에는 바깥 조사가 필요한 질문을 다음 단계로 넘기는 라우팅 규칙이 있다. grilling 에는 이에 해당하는 경계가 없다(사실은 직접 찾고 결정은 전부 사용자에게). 깔아서 부르면 이 규칙을 감싸는 글이 들고 가야 한다."
    touches: [P4, P5, P9]
    decides: [OQ9]
  - id: RC2
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 확인 질문 — 「풀이를 고르는 질문에는 추천을 달지 않는다 — 풀이는 저자가 쓴 것이다.」"
    line: 267
    claim: "지금 장치는 저자가 쓴 풀이에 추천을 달지 않아 저자의 자기 승인을 막는다. grilling 은 모든 질문에 추천 답을 달고 「yes」 가 그것을 받는다. 이 차이가 S8 충돌의 자리다."
    touches: [P5]
    decides: [OQ9]
  - id: RC3
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "## 확산 3 「**질문을 한꺼번에** — 라운드마다 질문 하나씩 흩뿌리지 않고, 그 라운드에 필요한 질문을 모아서 한 번에 묻습니다.」"
    line: 205
    claim: "라운드마다 묶어 묻는 방식은 지금도 있다. grilling 이 새로 더하는 것은 결정 나무 · frontier 의존 순서 · 질문마다 추천 답이다."
    touches: [P9]
    decides: []
  - id: RC4
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 확인 질문 의 두 펜스 「# audit `## 2` 답 알림」 · 「# audit `## 2` 답 읽기」"
    line: 280
    claim: "질문 라운드의 답 기록은 셸 펜스 둘(said-r<n>.txt + seed_review_log.py one-line)에 기댄다. grilling 은 기록을 쓰지 않는 순수한 글이라, 질문 라운드를 grilling 으로 바꾸면 이 셸 줄을 글로 걷어 내는 문제(이슈 400 의 의도 맞추기 몫)에 직접 닿는다."
    touches: [P1, P9]
    decides: [OQ7]
  - id: RC5
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "「첫째 줄은 사용자 출처로 넣되 확인 표시가 없으면 재확인 대상이다 — 출처가 사용자여도 확인 표시가 없으면 묻는다.」"
    line: 23
    claim: "받는 쪽은 확인된 사용자 문장을 다시 묻지 않는다. 그래서 grilling 의 「yes」 로 받은 추천이 확인된 사용자 결정으로 기록되면, 조사 뒤에도 다시 열리지 않는 길이 생긴다. 추천 수락을 갈라 적는 것은 감싸는 글의 몫이다."
    touches: [P5, P7]
    decides: [OQ9]
  - id: RC6
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| superpowers | 7.0.2 | 2026-11-29 | 알림 |"
    line: 18
    claim: "spec-distill 은 바깥 플러그인 의존을 plugin.json 의 dependencies 가 아니라 이 표의 「알림」 행(최소 판 · 잰 날짜 · 없을 때)으로 다룬다. spec-distill plugin.json 에는 dependencies 가 없고, 루트 marketplace.json 에는 allowCrossMarketplaceDependenciesOn 이 없다. grilling 도 이 선례로 받을 수 있다."
    touches: [P8]
    decides: []
  - id: RC7
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "## 3. 긴 초안 항목 18 「가져오는 꼴. 바깥 것을 깔아서 그대로 부를지, 복사해 들여올지는 묻지 않았다. 바깥 사례를 봐야 정할 수 있다고 보아 다음 단계로 넘겼다.」"
    line: 83
    claim: "의도 맞추기는 가져오는 꼴을 조사 뒤 결정으로 넘겼다. 그 결정(S9)은 이번 컨텍스트 쌓기 라운드 3 에서 판 고정 · 업스트림 변경 조사보다 먼저 「(권장)」 으로 정해졌다."
    touches: [P8, P5]
    decides: [OQ9]
  - id: RC8
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "## 3. 긴 초안 항목 13 「이슈 400. 열린 이슈 「skill 의 셸 줄을 글로 걷어낼지 — 의도 맞추기부터」 가 같은 물음을 정해진 것 없이 남겨 두었다.」"
    line: 78
    claim: "이슈 400 은 후보 셋(그대로 둔다 · 편의 쪽만 걷어낸다 · skill 하나로 먼저 해 본다)과 조심할 것(관문을 글로 바꾸면 판정이 모델로 넘어간다)을 남겼다. 질문 라운드를 grilling 으로 바꾸면 그중 「skill 하나로 먼저 해 본다」 의 의도 맞추기 몫이 된다."
    touches: [P1]
    decides: [OQ7]
```

웹 조사는 1차 자료를 2026-12-07 에 확인했습니다.

- 본문 인용은 grilling 원문 그대로입니다.
  - 깔린 판 31줄은 플러그인 캐시를 Read 로 직접 읽었습니다.
  - main 판 인용은 WebFetch 가 돌려준 원문 인용입니다.
  - 커밋 49dd158 판은 세 문구가 있는지만 확인했습니다.
- 과의존 연구(arXiv 2412.15584)는 같은 설계를 잰 연구가 아니라서 `uncertain` 으로 두었습니다.
- 검색 요약이 arXiv 2401.15356 에 붙여 준 「먼저 스스로 정하게 하면 의존이 나아진다」 는 초록에 없어서 근거에서 뺐습니다.
- 레포 경로는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink` 기준 상대경로입니다.

Sources:
- [grilling SKILL.md (main)](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md)
- [grilling SKILL.md @49dd158](https://raw.githubusercontent.com/mattpocock/skills/49dd158d1076134a641b33efb035946536778336/skills/productivity/grilling/SKILL.md)
- [grilling 커밋 기록](https://github.com/mattpocock/skills/commits/main/skills/productivity/grilling/SKILL.md)
- [mattpocock/skills 태그](https://github.com/mattpocock/skills/tags)
- [mattpocock/skills README](https://raw.githubusercontent.com/mattpocock/skills/main/README.md)
- [Claude Code plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies.md)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [claude-plugins-official marketplace.json](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json)
- [spec-kit clarify](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md)
- [arXiv 2412.15584](https://arxiv.org/abs/2412.15584)
~~~~

##### 게이트-전 확인

- 확인 RC44 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#### 탐색 경계 — 레포는 읽고, 웹은 이름 확인만 — 주장과 일치(311행 · 323행 「질문 라우팅: 답을 사용자만 알 수 있으면 여기서 묻고, 사용자 밖에서 찾아야 하면 다음 단계로 넘깁니다」). grilling 본문에는 이 경계가 없다(깔린 판 30줄 전문을 읽음) [부착 P4 · P5 · P9 — 확인: P9 와 충돌]
- 확인 RC45 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#풀이를 고르는 질문에는 추천을 달지 않는다 — 주장과 일치(267행) [부착 P5 — 확인: 충돌 아님, S8 충돌의 자리를 짚는다]
- 확인 RC46 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#질문을 한꺼번에 — 주장과 일치(205행) [부착 P9 — 확인: 충돌 아님]
- 확인 RC47 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md## audit `## 2` 답 알림 — 주장과 일치(281 · 295행의 펜스 둘) [부착 P1 · P9 — 확인: 충돌 아님]
- 확인 RC48 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#첫째 줄은 사용자 출처로 넣되 확인 표시가 없으면 재확인 대상이다 — 주장과 일치(16–24행의 표: «(사용자 확인)» 이 붙은 문장은 확인) [부착 P5 · P7 — 확인: 충돌 아님, 빠진 전제를 짚는다]
- 확인 RC49 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | — 주장과 일치(18행 · RC21 · RC22 와 같은 자리) [부착 P8 — 확인: 충돌 아님]
- 확인 RC50 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 3. 긴 초안 항목 18 — 앵커는 일치(83행). 다만 「S9 가 조사보다 먼저 정해졌다」는 맞지 않는다 — R3 의 «지금 이해»가 판 묶기 · 상류 변경 사실을 실어 보인 뒤에 물었다. 공식 마켓의 커밋 핀은 그때 몰랐다 [부착 P8 · P5 — 확인: 충돌 아님]
- 확인 RC51 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 3. 긴 초안 항목 13 — 주장과 일치(78행) [부착 P1 — 확인: 충돌 아님]
- [직접 확인 · 이 환경] 깔린 grilling(mattpocock-skills 1.3.1)은 30줄이고(builder 는 31줄이라 했다) 8 · 24 · 28 · 30행이 builder 의 인용과 같다. 설치 기록(installed_plugins.json)의 커밋은 49dd158d1076134a641b33efb035946536778336 · 2026-11-15 설치
- **정정**: R3 의 「판을 묶을 수 없다」는 절반만 맞다 — 플러그인 의존의 판 제약으로는 못 묶지만, 공식 마켓이 커밋 하나에 박아 싣고 있어 상류 main 의 변경은 마켓이 그 핀을 옮길 때만 사용자에게 온다(설치 기록으로 확인 · 마켓 파일 자체는 조사가 낸 것)
- 부착 웹 주장: grilling main 본문 → P5 · P9 확인(조사 7 의 1차 본문과 일치 — P9 와 충돌) · 핀 커밋의 본문 → P8 · P9 확인(깔린 사본으로) · 태그 → 확인(RC 조사 9 의 ls-remote) · 의존 문서 → 확인(조사 7 의 1차 인용) · 공식 권장 꼴 → P3 확인(조사 7) · spec-kit clarify → P5 확인(상한 · 하나씩은 조사 7 에서, 「추천을 앞세운다」 인용은 다시 확인하지 않음) · 마켓 파일 → P8 확인(설치 기록의 커밋으로) · README → P3 · P8 확인(이 세션의 skill 목록에 `mattpocock-skills:grilling` 이 있다) · 커밋 기록 → 12-04 #1553 만 확인(10-07 · 10-29 와 「16번」 은 다시 확인하지 않음)
- 부착 웹 주장 — 본체 확인 못 함: arXiv 2412.15584(과의존 실험, builder 도 uncertain)
- 재검토 자격: 재검토 열림 — 전제 P9 충돌 확인 2건(grilling 본문 · RC44)
- 계수: 근거 10 중 부착 9 · 리포 주장 8 중 확인 8

##### 사용자 선택

- S10 — 「보완 (builder·orchestrator 추천)」(verdict: refined). 버림은 builder 의 refined_drops 그대로다.

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-08) — web: enabled

## 5. 프로세스 로그

- round 1: (a) · (b) — 범위 조사(조사 1)와 바깥 조사 셋(조사 3 · 5 · 6), 본체 확인(조사 2 · 4 · 7) → S2 · S3 · S4 · S5
- round 2: steelman — ST1(조사 10 · 11)과 맹점 조사(조사 8 · 9) → S6
- round 3: (a) · (b) — 숨은 위험의 처분, 꼭 지킬 것과 가져오는 꼴 → S7 · S8 · S9
- round 4: steelman — ST2(조사 12 · 13) → S10
- round 5: (b) — 열린 질문 목록과 본체가 정한 것 셋 확인 → S11 · 포화 판정 1
- round 6: (a) · (b) — 포화 판정 1 의 빈 곳 조사(조사 14–23), 덧씌움이 이기는지 → S12 · 포화 판정 2
- round 7: (b) · (d) — 사용자가 적은 걱정(S13 · S14), 로드맵 장치 조사(조사 24), 반복 빈 곳 처분 → S15 · S16 · S17
- round 8: (a) · (b) — 헤드리스 실측(조사 26)과 남은 확인(조사 25), 이슈 424 → S18 · 포화 판정 3
- round 9: (a) · (b) — 포화 판정 3 의 빈 곳 조사(조사 27–32), 대가 셋 → S19 · 포화 판정 4
- round 10: (a) · (b) — 포화 판정 4 의 빈 곳 조사(조사 33), 열린 PR 둘과 추가 실측 → S20 · S21 · 사용자가 적은 말 S22 · S23 · 포화 판정 5
- round 11: (b) — 포화 판정 5 의 반복 빈 곳 처분 → S24(사용자 판단 포화) · 바로잡기(조사 34) · 분해 판단 → S25

- 확인 RC1 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#탐색 경계 — 레포는 읽고, 웹은 이름 확인만 — 주장과 일치(311행)
- 확인 RC2 — 확인 — plugins/spec-distill/references/existing-first.md#2. 대상 — 주장과 일치(레포 안의 것 · 플랫폼 기본 기능 · 남이 만들어 유지하는 플러그인과 skill · 널리 쓰이는 패키지와 도구)
- 확인 RC3 — 확인 — plugins/spec-distill/references/existing-first.md#4. 바깥 후보마다 보이는 정보 여섯 — 주장과 일치(점수 없음 · 칸마다 출처와 날짜)
- 확인 RC4 — 반증 — plugins/spec-distill/references/existing-first.md#7. 쓰는 꼴 — 그 자리는 꼴 여섯(그대로 들이기 · 감싸기 · 가져와 덜어 내고 얹기 · 가져와 안을 고치기 · 방식만 빌리기 · 직접 만들기)이고 주장은 일곱이었다. 라이선스 조건과 8번 「견줄 축」의 상류 추적은 주장과 일치
- 확인 RC5 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | — 주장과 일치(18행). 이 환경에 깔린 판도 7.0.2 다(installed_plugins.json, 마지막 갱신 2026-11-13)
- 확인 RC6 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 7.0.0 brainstorming 에 맞췄다 — 주장과 일치(1245행)
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/raw_source.py#R_AUDIT_TYPE — 주장과 일치(65행 · SECTION_NAMES 76행)
- 확인 RC8 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행)
- 확인 RC9 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#docreview_state.py — 주장과 일치. `docreview_` 가 든 줄 수: reviewing-brief 25 · spec-review 28 · finishing.md 6 · intent-sync 21. plugins/spec-distill/scripts/docreview_*.py 는 shared/docreview/scripts/ 를 가리키는 심볼릭 링크(mode 120000)다
- 확인 RC10 — 반증 — docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md#E5 — 글 수리 — 경로 예약(intent-sync/SKILL.md · compression.md · interview-audit-template.md)은 주장과 일치. 그 자리의 지금 상태는 「설계 승인 · 구현 계획까지 쓰였고 구현 전」이고 주장은 「설계문서가 없어 머지 전으로 보인다」였다 — 브랜치 feature/issue-337-prose-repairs 는 로컬에만 있고(원격 없음) 다른 worktree(issue-337-followup/.claude/worktrees/e5-prose-repairs)에 체크아웃돼 있으며, origin/main 뒤 커밋 여덟이 전부 설계 · 계획 문서이고 마지막 커밋은 2026-12-06 00:32 「E5 지휘 기록 — 계획 검토 결과와 사용자 답」이다. 고친 파일은 문서 둘뿐이라 intent-sync 글은 아직 손대지 않았다
- 확인 RC11 — 확인 — plugins/spec-distill/tests/test_seed_gate_wiring.sh#intent-sync/SKILL.md — `git grep -l 'intent-sync/SKILL.md' -- plugins/spec-distill/tests` 는 24개(주장은 25개). intent-sync · seed_ · check_seed · build_seed 가운데 하나라도 무는 테스트 파일은 56개다(추적 파일 473개 가운데)
- 확인 RC12 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#질문에도 라운드에도 분량에도 상한이 없습니다 — 주장과 일치(213행)
- 확인 RC13 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#5. degrade — 주장과 일치(codex 2회 한도 실패 · 제목 없는 문서라 앵커 불가)
- 확인 RC14 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#확정 표시와 «다시 검증할 것» — 주장과 일치(74행)
- 확인 RC15 — 확인 — plugins/spec-distill/dependencies.md#| claude-code | 2.1.332 | 2026-11-30 | 기록 | — 주장과 일치(20행)
- 확인 RC16 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 주장과 일치(절 22행 · 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다」 29행). 확인한 판 범위(2.1.296–2.1.327)는 다시 재지 않았다
- 확인 RC17 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#entry_preflight.py — 주장과 일치(20행의 `!` 치환 · 11행의 allowed-tools)
- 확인 RC18 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#frontmatter — 주장과 일치(name · description · metadata · argument-hint · allowed-tools 다섯뿐)
- 확인 RC19 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#파일 전체 — 1,354줄 · `bash` 펜스 31개, 주장과 일치
- 확인 RC20 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#호출 모양 — 이 파이프라인에서 여기가 정본이다 — 주장과 일치(1123행)
- 확인 RC21 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | — 주장과 일치(18행 — RC5 와 같은 자리)
- 확인 RC22 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#"version": "12.7.0" — 키는 name · description · version · author 넷뿐이고, 추적되는 *.json 어디에도 `"dependencies"` · `allowCrossMarketplaceDependenciesOn` 이 없다(git grep 0건)
- 확인 RC23 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 7.0.0 brainstorming 에 맞췄다 — 주장과 일치. 「superpowers 7.0.0」 을 무는 테스트는 셋(test_conducting_reference.sh · test_epic_handoff.sh · test_review_handoff_order.sh)
- 확인 RC24 — 확인 — docs/archive/specs/2026-07-25-spec-distill-brief-format-producer-design.md#`superpowers` 6.2.0에서 — 주장과 일치(46–47행: brainstorming 은 interview · brief · locked_directions 를 한 번도 참조하지 않는다 · 외부 플러그인이라 손대지 않는다). 7.0.2 에서도 그런지는 다시 재지 않았다
- 확인 RC25 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#seed 면 원문 기록의 경로를 한 줄로 낸다 — 주장과 일치(60행). raw_source.py 124행 `audit = seed[:-3] + ".audit.md"` — 원자료는 seed 경로에서 도출된다
- 확인 RC26 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행 · 26–31행: 그 줄이 없으면 분류 펜스를 돌리지 않고 전부 저자 · 미확인으로 둔다). 「질문이 늘 공산이 크다」는 조사의 추정이고 재지 않았다
- 확인 RC27 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#마커 오용 — 주장과 일치(90–94행 · 309행: seed_provenance marks 와 리뷰 엔진의 inference_as_decision 두 겹)
- 확인 RC28 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#### 호출 모양 — 이 파이프라인에서 여기가 정본이다 — 주장과 일치(1123행 · 확정 게이트 1110행, 전체 1,354줄의 끝 쪽). 「앞 5,000 토큰 밖」은 줄 위치로 본 추정이고 토큰을 재지 않았다
- 확인 RC29 — 확인 — shared/tests/test_ask_recommendation.sh#도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 뽑히지 않는다 — 주장과 일치(10행, 테스트가 스스로 적은 한계)
- 확인 RC30 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 판 알림 — 지휘자 · 손으로 따르는 지휘 절차 · 인터뷰 끝(B-1) — 주장과 일치(517행: 「본 사람이 할 수 있는 일이 없는 알림이었다」)
- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#docreview — docreview 언급 8곳 · reviewing-brief/SKILL.md 34 · spec-review/SKILL.md 39(grep -c). 「셋이 함께 깨진다」는 호출 구현을 다 읽지 않은 추정
- 확인 RC32 — 확인 — plugins/spec-distill/references/existing-first.md#여섯 다 문턱이 아니라 보이는 정보다 — 주장과 일치(14행). 깨지는 이름 변경 빈도 · 태그 꼴 칸은 없다
- 확인 RC33 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#### 원자료 — 판결 뒤 — 주장과 일치(63행~: 「사용자의 말은 seed 가 아니라 framing 기록 파일의 원자료다」 · 「seed 는 모델이 줄인 글이다」) [부착 P8 — 확인: 충돌 아님, P8 이 이미 구현돼 있다는 뒷받침]
- 확인 RC34 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#§6 `S1` 은 seed 가 아니라 원자료다 — 주장과 일치(8–10행: «다시 검증할 것» 문단은 R1 재료이자 coverage-mapper 첫 dispatch 의 입력) [부착 P7 · P8 — 확인: 충돌 아님]
- 확인 RC35 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md### coverage-mapper dispatch — 주장과 일치(420 · 425 · 464행)
- 확인 RC36 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md### 검증 — `## 검증` 은 426–1064행(639줄, 전체 1,354줄의 47%)이다. 「약 2/3」 는 뒤의 degrade · 게이트 절(1065–1350)까지 더한 값이고 그 절이 전부 seed 를 지키는 것은 아니다 [부착 P7 — 확인: 충돌 아님, 뒷받침이되 비율은 47% 이상 68% 이하]
- 확인 RC37 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#PROFILE="${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/brief.md" — 주장과 일치(274행 등 네 자리). spec-review 쪽 프로필 줄은 이 확인에서 grep 에 잡히지 않아 RC31 의 줄 수(39)로 갈음한다
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#### 라운드 1 — 탐지 1 (doc-critic) — 주장과 일치(118행: 「초안에서는 「등」이 빠졌습니다」) [부착 P7 — 확인: 충돌 아님]
- 확인 RC39 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#### 라운드 2 — 탐지 1 (doc-critic) — 주장과 일치(182 · 226행: 「손질하는 것이 아니라」 대비가 남았다) [부착 P7 — 확인: 충돌 아님]
- 확인 RC40 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「이어서 컨텍스트 쌓기 (권장)」 — 주장과 일치(1143행: 「이 대화의 맥락을 안고 컨텍스트 쌓기를 같은 턴에 시작한다」)
- 확인 RC41 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행 · raw_source.py 24행 — RC25 · RC26 과 같은 자리) [부착 P3 — 확인: 충돌 아님, P3 에 빠진 것을 짚는다]
- 확인 RC42 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 5. degrade — 주장과 일치(234행: codex 2회 모두 한도 실패) [부착 P2 — 확인: 충돌 아님, 실례]
- 확인 RC43 — 확인 — plugins/spec-distill/references/compression.md### 확정 표시와 마지막 문단 — 주장과 일치(54 · 61행) [부착 P7 — 확인: 충돌 아님]
- 확인 RC44 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#### 탐색 경계 — 레포는 읽고, 웹은 이름 확인만 — 주장과 일치(311행 · 323행 「질문 라우팅: 답을 사용자만 알 수 있으면 여기서 묻고, 사용자 밖에서 찾아야 하면 다음 단계로 넘깁니다」). grilling 본문에는 이 경계가 없다(깔린 판 30줄 전문을 읽음) [부착 P4 · P5 · P9 — 확인: P9 와 충돌]
- 확인 RC45 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#풀이를 고르는 질문에는 추천을 달지 않는다 — 주장과 일치(267행) [부착 P5 — 확인: 충돌 아님, S8 충돌의 자리를 짚는다]
- 확인 RC46 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#질문을 한꺼번에 — 주장과 일치(205행) [부착 P9 — 확인: 충돌 아님]
- 확인 RC47 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md## audit `## 2` 답 알림 — 주장과 일치(281 · 295행의 펜스 둘) [부착 P1 · P9 — 확인: 충돌 아님]
- 확인 RC48 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#첫째 줄은 사용자 출처로 넣되 확인 표시가 없으면 재확인 대상이다 — 주장과 일치(16–24행의 표: «(사용자 확인)» 이 붙은 문장은 확인) [부착 P5 · P7 — 확인: 충돌 아님, 빠진 전제를 짚는다]
- 확인 RC49 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | — 주장과 일치(18행 · RC21 · RC22 와 같은 자리) [부착 P8 — 확인: 충돌 아님]
- 확인 RC50 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 3. 긴 초안 항목 18 — 앵커는 일치(83행). 다만 「S9 가 조사보다 먼저 정해졌다」는 맞지 않는다 — R3 의 «지금 이해»가 판 묶기 · 상류 변경 사실을 실어 보인 뒤에 물었다. 공식 마켓의 커밋 핀은 그때 몰랐다 [부착 P8 · P5 — 확인: 충돌 아님]
- 확인 RC51 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md### 3. 긴 초안 항목 13 — 주장과 일치(78행) [부착 P1 — 확인: 충돌 아님]
- 확인 RC52 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행)
- 확인 RC53 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#| seed 의 문장 | 출처 | 확인 | — 주장과 일치(16–20행의 표 · 확인의 유일한 근거는 «(사용자 확인)» 표시 · 추천 수락을 적는 칸 없음)
- 확인 RC54 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#seed_provenance.py" classify — 주장과 일치(28–37 · 52행: 두 경로로 분류기를 돌리고 audit 을 못 쓰면 전부 저자 · 미확인 · `audit_file:` 은 따라가지 않는다)
- 확인 RC55 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#READING_HEAD — 주장과 일치(56–58 · 147행: 근거는 `## 2. 질문 전체` 의 「— 고름」 풀이 줄뿐. 「당신이 답한 것」 과 `(라벨)` 글자는 이 파일에 0건)
- 확인 RC56 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#def classify — 주장과 일치(257–270행의 다섯 판정 · 240–253행의 unavailable 갈래 · 절 이름 `## 1. 원문` · `## 2. 질문 전체` 에 의존)
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#parsed = parse_seed(text) — 주장과 일치(293–299행). 조사가 실행하지 않은 도출을 본체가 실행으로 확인했다 — framing 기록 파일을 seed 자리에 넘기면 「seed 에 산문이 아닌 구조가 있다」로 거부한다
- 확인 RC58 — 확인 — plugins/spec-distill/scripts/raw_source.py#def _chain — 주장과 일치(111–133행: seed 경로 끝 `.md` → `.audit.md` · audit 의 type 검사 · `audit_file:` 은 읽지 않는다)
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/raw_source.py#def locate_from_state — 주장과 일치(142–195행 · R_SEED_UNRECORDED 68행)
- 확인 RC60 — 확인 — plugins/spec-distill/scripts/raw_source.py#def section_texts — 주장과 일치(263–270행: 앞 두 절만 싣는다 · 일곱 제목 구조가 어긋나면 거부 · 앵커 라벨 셋 71–74행)
- 확인 RC61 — 확인 — shared/settings/legacy_names.py#def kind_matches — 주장과 일치(10–48행 · plugins/spec-distill/scripts/legacy_names.py 는 이 파일을 가리키는 심볼릭 링크)
- 확인 RC62 — 확인 — plugins/spec-distill/scripts/interview_state.py#def cmd_entry — 주장과 일치. 본체가 실행으로 확인했다 — framing 기록 파일을 인자로 넘기면 `context-state: NEW` 다
- 확인 RC63 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#seed 면 원문 기록의 경로를 한 줄로 낸다 — 주장과 일치(60 · 70 · 74행의 세 자리가 `type: intent-seed` 를 본다)
- 확인 RC64 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#| `NEW` 이고 seed 가 아니다 | — 주장과 일치(63행~ 표의 다섯 행). framing 기록만 넘어올 때의 끝 결과(S1 = 기록 파일 전문)는 조사가 문서를 따라 도출한 것이고 끝까지 실행해 보지는 않았다
- 확인 RC65 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#사용자의 말은 seed 가 아니라 framing 기록 파일의 원자료다 — 주장과 일치(65행 — RC33 과 같은 자리)
- 확인 RC66 — 확인 — plugins/spec-distill/templates/interview-seed-audit-template.md#당신이 답한 것 (<라벨 | 적음 | 라벨 · 적음>) — 주장과 일치(34 · 40 · 42행 · 절 일곱 · 「권장 · 추천 · Recommended」 글자 0건)
- 확인 RC67 — 확인 — plugins/spec-distill/references/docreview-profiles/brief.md#첫 칸과 원자료 블록을 읽는 법 — 주장과 일치(100행)
- 확인 RC68 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#선택지 = `chosen`, «기타» 자유 입력 = `verbatim` — 주장과 일치(202행: 값은 둘뿐)
- 확인 RC69 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#seed 로 시작한 컨텍스트 쌓기의 `S1` 은 seed 가 아니라 원자료다 — 주장과 일치(89행)
- 확인 RC70 — 확인 — plugins/spec-distill/tests/test_seed_input_provenance.sh#| 사용자 발화를 그대로 옮긴 것 | 사용자 | 표시가 있으면 확인, 없으면 미확인 | — 주장과 일치(25–35행)
- 확인 RC71 — 확인 — plugins/spec-distill/tests/test_interview_raw_source_entry.sh#row_heads — 주장과 일치(143–150행 · bash 와 zsh 로 돌린다 42행)
- 확인 RC72 — 확인 — plugins/spec-distill/tests/test_framing_raw_source.sh#tpl_answer_mark — 주장과 일치(119–162 · 236행)
- 확인 RC73 — 확인 — plugins/spec-distill/tests/test_seed_provenance.sh#풀이 줄 모양은 템플릿에서 도출 — 머리 주석(13행)과 픽스처는 일치. 「457행」 과 `tline=` 줄은 따로 확인하지 않았다
- 확인 RC74 — 확인 — plugins/spec-distill/tests/test_raw_source.py#def test_odd_name — 주장과 일치(19–20 · 87–145행)
- 확인 RC75 — 확인 — plugins/spec-distill/tests/test_interview_state.py#def test_entry_new_seed_topic_both_forms — 주장과 일치(262행). framing 기록을 entry 인자로 넘기는 테스트가 없다는 것은 그 글자가 픽스처 둘(440 · 559행)에만 있다는 것으로 확인
- 확인 RC76 — 확인 — plugins/spec-distill/tests/test_legacy_literals.sh#for lit in 'interview-seed-audit' — 주장과 일치(76 · 79행). 옛 type 글자를 무는 테스트 파일은 42개 · 220곳(git grep — 조사는 213곳이라 했다)
- 확인 RC77 — 확인 — shared/tests/test_ask_recommendation.sh#grep -F -- 'AskUserQuestion' — 주장과 일치(2 · 15 · 37 · 59행: 후보 줄은 도구 이름 글자로만 뽑는다)
- 확인 RC78 — 확인 — shared/tests/test_ask_recommendation.sh#한계 둘: — 주장과 일치(8–10행 — RC29 와 같은 자리)
- 확인 RC79 — 확인 — shared/tests/ask_recommendation.py#TAIL_RE — 주장과 일치(26 · 31–41행: 인정하는 추천 표시는 「(권장)」 · 「(Recommended)」 꼬리뿐)
- 확인 RC80 — 확인 — shared/tests/fixtures/ask-sites.tsv## intent-sync (Task 5) — 주장과 일치(그 파일을 가리키는 행 19개 · 89행 「비움」 · 90행 「떼기」)
- 확인 RC81 — 확인 — shared/style/plain-language.md#추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다 — 주장과 일치(5행)
- 확인 RC82 — 확인 — shared/style/plain-language.md#부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다 — 주장과 일치(2행: 두 문장이 한 줄에 있다). 「어느 쪽이 이기는지 글자로 갈리지 않는다」는 조사의 읽기이고 본체도 그렇게 읽는다
- 확인 RC83 — 확인 — shared/tests/test_plain_language_block.sh#REC= — 주장과 일치(15–18행 · test_window_phrases.sh 57행)
- 확인 RC84 — 확인 — shared/entry/entry_preflight.py#devbrew 진입 skill 사전 검사 — 주장과 일치(2행 · intent-sync SKILL.md 20행의 `!` 줄 · plugins/spec-distill/references/plain-language.md 는 심볼릭 링크)
- 확인 RC85 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#질문을 한꺼번에 — 주장과 일치(205 · 213행 · 「세 블록」 은 test_framing_review_contract.sh 41행 — RC46 과 같은 자리)
- 확인 RC86 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#### 확인 질문 — 라운드마다 하나 — 주장과 일치(238–267행)
- 확인 RC87 — 확인 — plugins/spec-distill/tests/test_framing_review_contract.sh#AC1 — 확산의 자기보고 블록이 확인 질문으로 — 주장과 일치(37–55행의 단언들)
- 확인 RC88 — 확인 — plugins/spec-distill/tests/test_request_framing_open.sh#AC13: 풀이 확인 질문과 「맞다 / 아니다」 질문은 추천을 달지 않고 이유를 적는다 — 주장과 일치(174–176행)
- 확인 RC89 — 확인 — plugins/spec-distill/templates/interview-seed-audit-template.md#- 물은 것: <질문 문구 그대로> — 주장과 일치(36–42행 · intent-sync SKILL.md 278행 — RC66 과 같은 파일)
- 확인 RC90 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#VERDICT_SEPS — 주장과 일치(56–57행 — RC55 와 같은 자리)
- 확인 RC91 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#되묻기 — 주장과 일치(183–188행: 「이유 없는 추천 수락」 · 「한 단어」 는 되묻는 답이다 · 「기계 검사는 없다」)
- 확인 RC92 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#문장으로 묻는다 — 주장과 일치(20 · 67 · 135행 · ask-sites.tsv 에 이 파일의 행 0개). 51행은 차이를 내는 설명이고 묻는 문장이 아니다
- 확인 RC93 — 확인 — plugins/project-init/skills/project-init/SKILL.md#### Step 3: 커스터마이징 질문 — 주장과 일치(94 · 104행 · ask-sites.tsv 152행 「지시」)
- 확인 RC94 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#원문이 문장으로 낸 권장 — 주장과 일치(60행)
- 확인 RC95 — 확인 — plugins/spec-distill/references/brief-handoff.md#메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다 — 주장과 일치(25행)
- 확인 RC96 — 확인 — tools/plain-language/measure_questions.py#b.get("name") == "AskUserQuestion" — 주장과 일치(148행)
- 확인 RC97 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#한 질문의 선택지는 2~4개다 — 주장과 일치(261 · 785행 · spec-review 546 · reviewing-brief 659 · reviewing-document.md 28행 · ASK_WIDTH_DEFAULT = 110). header 12자는 plugins · shared 에 0건
- 확인 RC98 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#공식 마켓의 mattpocock-skills 항목은 url 소스로 커밋 49dd158 에 박혀 있고 version 칸이 없다 — 앞 절은 마켓 파일로 확인. 뒤 절 「핀을 옮길 때만 사용자에게 간다」 는 필요조건일 뿐이라는 조사의 지적이 맞다(아래 대체됨 줄)
- 확인 RC99 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#깔린 mattpocock-skills 의 plugin.json `"version": "1.3.1"`(캐시 폴더도 1.3.1 하나) — 주장과 일치(캐시 폴더 이름이 커밋이 아니라 1.3.1 이다 — 다시 확인)
- 확인 RC100 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#공식 마켓에 `mattpocock-skills@claude-plugins-official` 로 실렸고 자동 업데이트가 기본이다 — 주장과 일치(공식 문서로 확인). 실제로 새 사본을 받는 때는 계산된 판이 바뀔 때뿐이라는 조건이 앞 조사에 빠져 있었다
- 확인 RC101 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md### 검증 — 주장과 일치. 본체가 갈래별 줄 범위를 다시 세었다 — 일곱 갈래의 합이 1354줄 · bash 펜스 31개로 빈틈 없이 맞고, 리뷰 라운드 갈래가 708줄 · 펜스 19개, 압축 갈래가 41줄 · 펜스 0개다
- 확인 RC102 — 확인 — plugins/spec-distill/scripts/seed_review_log.py#AUDIT_HEADINGS — 주장과 일치(import 하는 자리 여덟: raw_source.py 55 · build_brief_bundle.py 56 · check_verbatim_coverage.py 88 · team_write.py 22 · check_seed.py 42 · seed_body.py 42 · seed_provenance.py 51 · build_seed_inline_blob.py 55)
- 확인 RC103 — 확인 — plugins/spec-distill/templates/interview-seed-template.md#type: intent-seed — 주장과 일치(10행 · intent-sync SKILL.md 가 이 경로를 가리키는 자리 0건). 이 템플릿을 무는 테스트는 조사가 든 셋보다 많다 — 다섯
- 확인 RC104 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#seed 의 frontmatter 를 떼지 않는다 — 주장과 일치(1139–1140행 — RC52 와 같은 사실의 보내는 쪽 자리)
- 확인 RC105 — 확인 — plugins/spec-distill/scripts/state_path.py#def interview_state_path — 주장과 일치(346행)
- 확인 RC106 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#seed_provenance.py" classify — 주장과 일치(52행 · `marks` 는 intent-sync SKILL.md 448 · 1253행 둘뿐 — RC54 와 같은 자리)
- 확인 RC107 — 확인 — shared/tests/fixtures/ask-sites.tsv## intent-sync (Task 5) — 주장과 일치(RC80 과 같은 자리 · 갈래별 행 수는 따로 세지 않았다)
- 확인 RC108 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#«당신이 답한 것» 줄에는 출처 표시를 붙인다 — 주장과 일치(278행 · 꼬리를 떼고 읽는 자리 56 · 267 · 593 · 826 · 996행)
- 확인 RC109 — 확인 — plugins/spec-distill/scripts/check_seed.py#from seed_body import parse_seed — 주장과 일치(41–42행 · 부르는 자리는 intent-sync SKILL.md 1318행 하나)
- 확인 RC110 — 확인 — plugins/spec-distill/tests/test_seed_at_path_handoff.sh## guards: plugins/spec-distill/** — 주장과 일치(2행)
- 확인 RC111 — 확인 — plugins/spec-distill/tests/test_stage_read_budget.sh#AC37: 의도 싱크 본문 — 주장과 일치(31행: 줄 수가 기준값 이하인지만 본다)
- 확인 RC112 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#압축 규약 정본은 — 주장과 일치(3 · 105행)
- 확인 RC113 — 확인 — plugins/spec-distill/references/brief-handoff.md### brainstorming 지시 — 주장과 일치(5 · 13 · 25행: 바깥 skill 위에 덧씌우는 줄과 그 skill 을 따르는 줄이 함께 있다)
- 확인 RC114 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#brainstorming 지시 절을 읽고 — 주장과 일치(250 · 252행: 그 지시는 사람이 입력하는 다음 세션 줄로 실려 가고 같은 턴에는 부르지 않는다)
- 확인 RC115 — 확인 — docs/superpowers/interview/2026-10-11-persistent-explore-pm-decompose-interview.md#id: D42 — 주장과 일치(221행 — 조사는 224행이라 했다). 다른 일의 확정 항목이다 — 이 일의 제약으로 삼지 않고 사실로만 싣는다
- 확인 RC116 — 확인 — plugins/spec-distill/tests/test_review_handoff_order.sh#보다 이 순서가 우선한다 — 주장과 일치(166 · 185행 · test_epic_handoff.sh 34행). 락이 무는 것은 그 한 문구이고 덧씌움 전반이 아니다
- 확인 RC117 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 9. P1 실측 완료 — 주장과 일치(285 · 292 · 317–318행: 부를 수 있다는 것만 쟀고 빈도와 덧씌움이 이기는지는 재지 않았다)
- 확인 RC118 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 10. P2 실측 완료 — 주장과 일치(340 · 346행)
- 확인 RC119 — 확인 — docs/superpowers/specs/2026-09-14-plugin-root-cwd-fallback-design.md#세션 트랜스크립트의 skill 본문 항목(user, isMeta) — 주장과 일치(92행)
- 확인 RC120 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#Skill 도구로 `spec-distill:context-build` — 주장과 일치(1143 · 1145행: 같은 턴에 다음 skill 로 넘기는 호출이다 — 불린 skill 이 끝난 뒤 부른 쪽으로 돌아오는 꼴은 아니다)
- 확인 RC121 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#조사 에픽은 종류 「묶음」에 `흐름` 「조사 — <단계 한 줄>」 — 101행: 로드맵에 조사 에픽을 둘 수 있고 지휘자가 설계문서 대신 산출물을 내는 흐름으로 간다
- 확인 RC122 — 확인 — plugins/spec-distill/references/conducting-manual.md#조사 · 측정 · 결정처럼 맞지 않는 에픽은 맞는 흐름을 고르되 — 13행(conducting-step-3.md 5행): 지휘 중에도 조사 · 측정 흐름을 승인받아 고를 수 있다
- 확인 RC123 — 확인 — plugins/spec-distill/references/conducting-manual.md#에픽이 머지될 때마다 남은 에픽을 재평가하고 — 16행 · redecompose.md 1–3행: 뒤에서 고치는 길은 재분해다(경계가 틀렸다는 신호가 난 뒤 · 사용자 승인 뒤 로드맵 수정 PR)
- 확인 RC124 — 확인 — plugins/spec-distill/templates/roadmap-template.md### 에픽 — 로드맵의 절은 에픽 · 지휘 절차 · 결정 기록 · 재분해 이력 · 위험 번호표 다섯이고, 아직 못 정한 것을 두는 절이 없다(템플릿 · roadmap-draft SKILL · redecompose.md · roadmap-ontology.md 에서 「미정 · 아직 못 정 · 나중에 정」 글자 0건). 로드맵 잡기는 에픽 표 전부를 한 번에 승인받는다(roadmap-draft SKILL.md 88–119행)
- 확인 RC125 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 9. P1 실측 완료 — 285–318행: 표 넷째 행은 큰 skill 이 끝난 뒤 «다음» skill 을 부르는 것이 1회 일어났다는 것이고(`Skill{bulk-work}` → Bash×2 → `Skill{target-alpha}`), 불린 skill 이 끝난 뒤 «부른 쪽의 남은 걸음»으로 돌아오는 꼴은 재지 않았다. 9.2 가 「빈도 미측정」이라고 적는다
- 확인 RC126 — 확인 — shared/style/plain-language.md#부른 skill 이 메시지 모양을 정한 대화 — 그 문장은 커밋 080445d18(2026-10-19)에서 들어왔다. 같은 커밋이 epic-conductor 에 「brainstorming 대화는 brainstorming 의 모양 · 낱말 규칙만」을 넣었고 test_plain_language_block.sh 에 두 줄을 더했다. 커밋 글의 근거는 「지휘자 수리 짧은 설계(사용자 승인 2026-10-19)」이고 그 설계 글은 추적 파일에서 찾지 못했다(문구 git grep 으로 specs 0건). 문장은 「(예: brainstorming)」으로 일반 꼴이지만 들어온 까닭은 지휘자 아래의 brainstorming 대화 하나다
- 확인 RC127 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#당신이 답한 것 — 의도 폴더의 기록 7개에 답 줄 39개: 라벨을 고른 답 22 · 직접 적은 답 14 · 답 없음 3. 선택지 줄에 「(권장)」이 든 질문은 12개이고 그 라벨을 그대로 고른 답은 4개다. 직접 적은 답 14개 가운데 5개는 선택지 번호로 시작해 말을 덧붙인 꼴이다(「1, …」 · 「3, 그리고 …」)
- 확인 RC128 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### 재분해 이력 — 추적 중인 로드맵 7개 모두 그 절에 항목이 있고 `### ` 제목을 합치면 89개다(로드맵마다 2–35). 「흐름 … 조사」 글자가 든 로드맵은 3개다. 재분해 사유를 갈래로 나누지는 않았다
- 확인 RC129 — 확인 — plugins/spec-distill/scripts/check_deps.py#def entry — 의존 확인이 재는 것은 판 셋(숫자 세 개)뿐이다. `entry` 는 의존 목록의 최소 판과 잰 판을 견줘 멈춤 · 알림 · 통과로 가르고(312–342행), `measure` 는 판 칸과 잰 날짜를 쓴다(286–308행). 행마다 재는 함수(`_measure_row`, 230행부터)의 갈래는 모두 판 셋을 돌려주고, 본문 지문이나 문장을 견주는 갈래는 없다. superpowers 의 판은 skill 기준 폴더 경로의 판 조각에서 읽는다(219–227행)
- 확인 RC130 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 판 알림 — 516행: 설치된 판을 의존 목록의 판과 견줘 「다르다」 · 「확인하지 못했다」 를 알리던 확인을 걷었고 까닭은 「본 사람이 할 수 있는 일이 없는 알림이었다」 다. `check_deps.py` 의 `superpowers` 하위 명령도 함께 걷었다(518행)
- 확인 RC131 — 확인 — plugins/spec-distill/dependencies.md#강도: 멈춤 = 없거나 낮으면 멈춘다 — 10행: 의존 행의 강도는 멈춤 · 알림 · 기록 셋이다. 행은 일곱(python · PyYAML · git · gh · superpowers · quality-gates · claude-code)이고 mattpocock-skills 행은 없다
- 확인 RC132 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/grilling-1.3.1-SKILL.md#Ask the whole frontier in one round — 8행: 한 라운드의 범위는 「전제가 이미 정해진 모든 결정」 이고 개수 상한은 없다. 26행은 같은 라운드에 열린 질문에 기대는 질문을 다음 라운드로 미루고, 28행은 스스로 찾을 수 있는 사실을 사용자에게 묻지 말라고 한다
- 확인 RC133 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md#바깥 조사(제품 · 라이브러리 비교 — 감싸는 글에 질문 개수를 정하는 문장은 없다. 범위에 닿는 것은 22행의 넘김 규칙 하나이고, 20행이 「그 글과 다르더라도 이 글을 따른다」 로 둘만 덮는다. 사실을 묻지 말라는 grilling 28행은 덮지 않는다
- 확인 RC134 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md#WRAP-DONE-7Q — 숫자가 든 글자는 절 번호 · 30행 「2 에서」 · 끝 표지뿐이고 개수 지시는 없다. 「끝 표지의 7 이 질문 수를 끌어당겼다」 는 조사의 가설이고, 같은 끝 표지를 둔 조사 32 의 꼴들이 7 · 7 · 6 · 7 · 5 · 5 라 가르지 못한다
- 확인 RC135 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W1-t1.md#❓ **Q1** - **CLI 코드 위치·언어** — 감싸는 글 세 세션 모두 첫 라운드에서 사실(CLI 언어 · 코드 위치 · 문서 언어)을 번호 질문으로 올렸다(W1 Q1 · Q7, W2 Q1 · Q7, W3 Q1 · Q5). 단독 둘은 같은 사실을 번호 질문 밖 앞 글에서 경로로 달라고 했다
- 확인 RC136 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W3-t1.md#레포에서 사실을 확인할 수 없어 — 12행 그대로다. 「근거 꼬리표와 기록 규칙 때문에 사실을 번호 질문으로 몰았다」 는 조사의 가설인데, 규칙 둘을 다 뺀 꼴도 사실을 번호 질문으로 물었다(조사 32) — 꼬리표 때문이 아니다
- 확인 RC137 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W3-t2.md#Q1은 결정이 아니라 사실 확인 — 9행. 기록 세 파일의 Q1 줄이 모두 `[추천 수락]` 이다(W1 「네 (경로는 아직 받지 못함)」 · W2 「CLI 언어는 답에 없어 아직 모름」 · W3 「Python CLI, 지금은 파일을 훑는 키워드 검색」). 표시만으로는 결정을 받은 것과 짐작한 사실을 인정한 것이 갈리지 않는다
- 확인 RC138 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C2-t1.md#결과 표시 형식은 다음 라운드에서 — 43행. 단독은 한 질문에 항목을 묶거나 미뤘고 감싸는 쪽은 나눠 물었다. 「얻음 · 내줌 규칙이 질문을 쪼갰다」 는 조사의 가설인데, 그 규칙만 둔 꼴이 5 · 5 개로 가장 적었다(조사 32) — 맞지 않는다
- 확인 RC139 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t1.md#벡터 DB를 고르는 질문은 이 사실들에 달려 있어서 — 8행. 첫 라운드에 제품 질문이 없는 것은 두 쪽이 같고 까닭이 다르다 — 단독은 앞선 결정에 달려서 미뤘고, 감싸는 쪽은 넘김 규칙으로 넘겼다(W2-t1 85행)
- 확인 RC140 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C2-t9.md#❓ **Q6** - **저장소는 — 둘째 라운드의 저장소 질문은 단독 둘에만 있고(C1-t9 38행 · C2-t9 29행) 둘 다 그 앞에 문서 조회 도구(Context7)를 두 번 불렀다. 감싸는 쪽 둘째 라운드(W1 · W2)는 도구 호출이 없다(원본 기록의 도구 이름으로 확인)
- 확인 RC141 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t9.md#(a)를 고르면 다음 라운드에서 — 24행 그대로다. 「감싸는 쪽이 26행을 덜 엄격히 적용했다」 는 조사의 가설이고 조사 스스로 반례를 댔다 — 경향으로 쓰지 않는다
- 확인 RC142 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W2-t9.md#❓ **Q15** - **임베딩할 텍스트 다듬기** — 둘째 라운드 질문 수는 W1 6 · W2 12 · C1 5 · C2 6 이다. 12 는 한 세션의 일이다
- 확인 RC143 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/run2.sh#NEXT_W= — 둘째 라운드의 조건이 두 쪽에서 다르다. 단독은 첫 턴 바로 뒤에 「물어본 것 전부 yes」 로 이었고, 감싸는 쪽은 마무리 턴 뒤에 「아직 정할 게 남은 것 같으니」 로 이었다 — 둘째 라운드의 수 차이를 감싸는 글의 효과로만 읽을 수 없다
- 확인 RC144 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/run.sh#REQ= — 다섯 세션의 요청 글 · 허용 도구 인자가 같고, 세션이 받은 도구 목록도 같다(39개 · 문서 조회 도구 포함 · 권한 모드 auto). 단독 기록에는 grilling 본문이 남지 않았다(슬래시로 부르면 펼친 글이 기록에 안 찍힌다) — 단독이 같은 판의 글을 받았는지는 기록으로 확인되지 않는다
- 확인 RC145 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W2-t1.md#❓ **Q2** - **문서 내용은 회사 밖으로 보내지 않기** — 감싸는 글 셋 모두 「밖으로 보내지 않는다」 를 추천했고 근거는 셋 다 「모델 짐작」 이다(W1 Q3 · W2 Q2 · W3 Q2). W1 · W2 는 추천을 질문 문장에 넣은 예 · 아니오 꼴이다
- 확인 RC146 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t1.md#➡️ (a) 된다. 회사가 이미 승인한 공급자가 있다는 전제 — 단독 둘은 같은 물음에 조건을 달아 「보낸다」 를 추천했다(C2 Q2 「보안 정책이 허락한다면 외부 API」)
- 확인 RC147 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W1-t1.md#근거: 사용자의 말 ("CLI 에 의미 검색을 붙이려고") — 감싸는 글 셋 모두 「따로 켜는 모드로 붙이고 섞기는 나중」 을, 단독 둘은 「처음부터 섞기」 를 추천했다. 「사용자의 말」 근거는 W1 Q4 에만 있고 W2 Q4 · W3 Q6 은 「모델 짐작」 이다. 감싸는 글 다섯 턴에서 「사용자의 말」 이 달린 질문은 아홉이고, 그 가운데 원문에 없는 선택(따로 켜기 · 로컬 인덱스 · 출력 꼴 제외)에 달린 것이 있다
- 확인 RC148 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/runs/W3/record.md#- Q1 기존 CLI의 언어와 검색 방식 — 9행. 기록 파일 다섯(W1–W5) 모두 문답 줄에 근거 갈래 · 얻음 · 내줌이 0건이다 — 질문 때 붙은 표시가 기록으로 넘어오지 않는다
- 확인 RC149 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md#`## 문답` — 질문마다 물은 것 · 답 · 표시 한 줄 — 29행. 감싸는 글 초안의 기록 지시에 근거 갈래 칸이 없다 — RC148 의 빠짐은 이 초안의 글에서 나온다
- 확인 RC150 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t9.md#[도구 호출] mcp__claude_ai_Context7__resolve-library-id — 도구 호출 사실은 그대로다(RC140). 조사는 이것을 「묻기만 막았는데 조사 행동까지 사라졌다」 로 읽었으나, 넘김 규칙은 그 결정을 뒤 단계의 조사로 넘기라는 것이라 감싸는 쪽이 조사하지 않은 것은 규칙대로다(본체 판단)
- 확인 RC151 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/grilling-1.3.1-SKILL.md#Finding _facts_ is your job, never the user's. — 28행. 감싸서 부른 쪽은 규칙을 다 뺀 꼴까지 사실을 사용자에게 물었고(조사 32) 단독은 묻지 않았다. 다만 잰 폴더에는 코드가 없어 찾을 사실이 없었다
- 확인 RC152 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W2-t9.md#❓ **Q19** - **출력은 터미널 사람용만 — 감싸는 글은 `--json` 출력을 만들지 않기로 추천하며 「사용자의 말」 을 근거로 달았다. 단독 C2-t9 Q9 는 출력 꼴 질문에 그런 제외를 두지 않았다
- 확인 RC153 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#framing 을 거친 컨텍스트 쌓기에서 사용자의 말은 — 65행: 받는 쪽은 기록 파일 `## 2. 질문 전체` 의 «당신이 답한 것» 줄과 «사용자가 적은 말» 칸을 모두 사용자의 말로 읽는다. 고른 답과 적은 답을 가르는 문장은 없다
- 확인 RC154 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#**되묻기** — 직전 답이 보류 — 188행: 「이유 없는 추천 수락」 되묻기는 「직전 답」, 곧 컨텍스트 쌓기 자기 라운드의 답에 걸린다. 넘겨받은 기록의 답에 거는 문장은 없다
- 확인 RC155 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#출처 표시를 붙인다 — 278행: 지금 의도 맞추기도 답 줄에 `(라벨)` · `(적음)` 을 붙여 고른 답과 적은 답을 가른다. 그런데 받는 쪽(context-build 폴더 · raw_source.py)에 그 표시를 읽는 자리는 0건이다 — 표시는 있고 읽는 규칙은 없다
- 확인 RC156 — 확인 — plugins/spec-distill/references/docreview-profiles/brief.md#첫 칸과 원자료 블록을 읽는 법 — 100행: 「`## 6` 에서 ☑ 로 표시된 답과 질문 전체 절에서 「라벨」 표시가 붙은 답은 사용자가 고른 모델 문장이다 — 고른 사실과 그 뜻은 정답이지만, 라벨의 낱말 하나하나는 사용자가 쓴 글이 아니다.」 brief 리뷰의 리뷰어가 빠짐 · 과한 설계를 이 구분으로 잰다
- 확인 RC157 — 확인 — plugins/spec-distill/references/docreview-profiles/seed.md#원문 줄을 읽는 법 — 31행: seed 리뷰 프로필도 같은 구분을 둔다(「라벨 · 적음」 이 붙은 답은 고른 라벨이 모델 문장이고 뒤의 적은 말이 사용자의 글이다)

- 대체됨: R4 의 「상류 변경은 마켓이 핀을 옮길 때만 사용자에게 온다」 → 핀 이동은 필요조건일 뿐이고, 설치본은 계산된 판(plugin.json 의 version)이 바뀔 때만 갱신된다(조사 18 · 19)
- 대체됨: R6 의 「설치본은 계산된 판(plugin.json 의 version)이 바뀔 때만 갱신된다」 → 문서 규칙이 그렇다. 실제 동작이 그 규칙과 어긋난다는 보고가 양쪽으로 있어, 상류 변화가 언제 들어오는지를 판 문자열만으로 단정하지 않는다(조사 25)
- 대체됨: 조사 33 의 「받는 쪽에 그 표시를 읽는 자리는 0건이다 — 표시는 있고 읽는 규칙은 없다」 → 컨텍스트 쌓기의 라운드 글과 raw_source.py 에는 없지만, brief 리뷰 프로필과 seed 리뷰 프로필은 「라벨」 표시가 붙은 답을 「사용자가 고른 모델 문장」 으로 읽는다 — 읽는 규칙이 리뷰 쪽에만 있다(조사 34)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한(열린 것 없음) · 리뷰 완료: 예 · 1단계 선택: 진행 옵션으로
- 결정: `## 8. 리뷰 결정` 2건 · 열린 채 남은 항목 0건
- codex: 없음 — exit_nonzero(사용 한도 · 라운드마다 한 번씩 세 번 불러 모두 실패) · 웹: Claude doc-critic-web · codex codex 부재
- degrade: codex:exit_nonzero — 다른 모델의 시각이 빠졌다(세 라운드 모두)
- 라운드별: r1 지적 7(결정 2 · 고침 5) · 기각 1 — r2 지적 3(고침 2 · 참고 1) · 합침 1 — r3 지적 0 · 기각 1
- 절차와 다르게 한 것: 리뷰어에게 문서 · 프로필을 프롬프트 글이 아니라 바이트가 같은 사본 파일로 넘겼다 · 결정 수정의 범위 확인(check-intent --decision-id)은 허가 라운드가 달라 거부됐고 수정은 다음 라운드 시작 전에 넣어 그 라운드 판정이 허가와 맞춰 봤다
- 리뷰어의 오독: r3 탐지 리뷰어가 번들의 원자료 블록에 있는 의도 맞추기 단계의 편집 결정 줄(「그대로 둔다」)을 이 리뷰의 결정으로 읽고 앞 라운드 지적 셋을 다시 내지 않았다고 적었다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택:
  > "둘 다 넣는다 (권장) — 조합할 재료에 Claude Code 기본 기능과 devbrew 에 이미 있는 것도 넣는다"
- **S3** ☑ R1 선택:
  > "mattpocock grilling (권장) — 설계 단계까지 가져가 견줄 바깥 후보로 이것 하나를 골랐다(superpowers brainstorming · spec-kit clarify · ce-brainstorm 은 고르지 않았다)"
- **S4** ☑ R1 선택:
  > "원문과 문답 기록 그대로 (권장) — 의도 맞추기가 다음 단계(컨텍스트 쌓기)로 넘기는 것"
- **S5** ☑ R1 선택:
  > "E5 먼저 (권장) — 이슈 337 후속의 글 수리(E5)와 이 다시 짜기의 순서"
- **S6** ☑ R2 선택:
  > "보완 (builder·orchestrator 추천) — 「원문과 문답 기록을 그대로 넘기고 줄인 글(seed)은 만들지 않는다」는 방향의 ST1 판정"
- **S7** ☑ R3 선택:
  > "꼭 지킬 것 없음 — 장치를 덜어 내더라도 꼭 지킬 것"
- **S8** 🗣 R3 답:
  > "내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서"
- **S9** ☑ R3 선택:
  > "깔아서 부른다 (권장) — mattpocock grilling 을 가져오는 꼴"
- **S10** ☑ R4 선택:
  > "보완 (builder·orchestrator 추천) — 「grilling 을 깔아서 그대로 부른다」는 방향의 ST2 판정"
- **S11** ☑ R5 선택:
  > "맞다 — 설계 단계로 넘길 열린 질문 다섯과 본체가 정한 것 셋(리뷰 엔진은 떼기만 · 판별 기준에 둘 더하기 · 이슈 400 의 의도 맞추기 몫을 맡기)"
- **S12** ☑ R6 선택:
  > "두고, 설계 첫 걸음에 잰다 (권장) — 덧씌운 규칙이 grilling 의 글을 이기는지 정해진 규칙도 잰 기록도 없는 채로 「깔아서 부르고 덧씌운다」를 어떻게 둘지"
- **S13** 🗣 R7 답:
  > "이거도 문제야 이렇게되면 우리가 로드맵을 미리 잡아버리는게 생기자나? 이럴때는 어떻게 해결할 수 없으려나"
- **S14** 🗣 R7 답:
  > "로드맵은 미리 에픽들이 잡히는데 뒤에서 비교나 환경이나 조사가 가야 하는 경우가 많자나?"
- **S15** ☑ R7 선택:
  > "지금 잰다 (권장) — 돌려 봐야 아는 두 가지(덧씌운 규칙이 지켜지는가 · grilling 뒤 기록 쓰기로 돌아오는가)를 언제 잴지"
- **S16** ☑ R7 선택:
  > "따로 이슈로 남긴다 (권장) — 로드맵이 에픽을 미리 잡는데 뒤에서 비교 · 환경 확인 · 조사가 필요해지는 문제를 어디에 둘지"
- **S17** ☑ R7 선택:
  > "한 번 더 조사 (권장) — 포화 판정 2 가 앞 판정과 같은 빈 곳을 다시 낸 것의 처분"
- **S18** ☑ R8 선택:
  > "확정한다 (권장) — grilling 을 깔아서 부르고 규칙을 덧씌우는 꼴을 실측 결과(짧은 세션 다섯에서 지켜짐)를 받아 확정할지"
- **S19** ☑ R9 선택:
  > "꼴은 두고 설계 조건으로 (권장) — 확정한 꼴에서 드러난 대가 셋(넘김 규칙이 남은 추천을 기울임 · 감싸서 부르면 질문이 늘고 사실을 물음 · 기록에 근거가 안 남음)을 어떻게 다룰지"
- **S20** ☑ R10 선택:
  > "둘이 먼저 들어온다고 보고 설계 (권장) — 열린 PR 둘(#391 · #397)이 이 일이 고칠 글을 고치는 중일 때 이 일을 어디에 놓을지"
- **S21** ☑ R10 선택:
  > "재지 않고 설계의 확인 조건으로 (권장) — 넘김 규칙이 추천을 기울이는 것이 다른 요청에서도 그런지 지금 한 번 더 잴지"
- **S22** 🗣 R10 답:
  > "적절한 순간 compact 후 진행"
- **S23** 🗣 R10 답:
  > "재개"
- **S24** ☑ R11 선택:
  > "포화로 보고 종료 (권장) — 포화 판정 5/5 가 「아직」 이고 빈 곳 넷 가운데 둘이 앞 판정과 같은 자리일 때의 처분"
- **S25** ☑ R11 선택:
  > "spec 하나로 (권장) — 끝맺음의 분해 판단: 이 일을 설계문서 하나로 갈지 로드맵으로 나눌지(신호 셋 — 덩어리 3 · 파일 영역 2 · 원문 갈래 1)"
- **S26** ☑ R11 선택:
  > "고친다 — 설계 첫 걸음에 판정 (권장) — brief 리뷰 1라운드의 결정: 「관리되고 있다」 를 가를 기준 둘(깨지는 이름 변경이 잦은가 · 판을 묶을 수 있는가)에 grilling 이 걸리는데 깔아서 부르는 꼴이 정해진 것으로 적혀 있는 것을 어떻게 할지"
- **S27** ☑ R11 선택:
  > "고친다 — 기준선 재기를 조건에 (권장) — brief 리뷰 1라운드의 결정: 불편 넷에 견줄 기준선이 없고 설계가 재서 확인할 조건이 추천 기울임 하나뿐인 것을 어떻게 할지"

## 7. 확산 원자료

- «grilling-skill» — https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md — grilling 최신 본문(2026-12-07 받음)
- «mattpocock-commits» — https://github.com/mattpocock/skills/commits/main — 깔린 판과 최신 본문의 차이 · 2026-12-04 · 12-07 커밋
- «cc-skills» — https://code.claude.com/docs/en/skills.md — 500줄 권고(받아 온 쪽의 요약 — 글자 대조 못 함) · 요약 뒤 5,000 토큰 · 합 25,000 토큰(글자 대조)
- «cc-features-overview» — https://code.claude.com/docs/en/features-overview.md — skill 지시는 요청 · 꼭 지킬 규칙은 hook · 이름이 같을 때만 하나가 이긴다
- «cc-best-practices» — https://code.claude.com/docs/en/best-practices — 인터뷰 뒤 SPEC 한 장 · 새 세션 · 예외 없는 규칙만 hook
- «spec-kit-clarify» — https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md — 질문 5개 상한 · 한 번에 하나
- «cc-plugins-reference» — https://code.claude.com/docs/en/plugins-reference — plugin.json dependencies 칸
- «cc-plugin-deps» — https://code.claude.com/docs/en/plugins/dependencies — 판 범위의 태그 꼴 · 다른 마켓 의존의 허용 목록 · 이미 깔아 켠 의존의 예외
- «official-marketplace» — https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json — mattpocock-skills 항목의 url 소스와 커밋 핀
- «marketplace-pr-6821» — https://github.com/anthropics/claude-plugins-official/pull/6821 — 다음 핀 이동 PR(2026-10-20 부터 열림)
- «cc-plugin-loading» — https://code.claude.com/docs/en/plugins/loading.md — 설치본 갱신은 계산된 판으로 알아챈다 · 설치 기록의 칸
- «cc-discover-plugins» — https://code.claude.com/docs/en/discover-plugins.md — 공식 마켓 자동 갱신 기본값
- «mattpocock-plugin-json» — https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json — 핀 커밋의 판 1.3.1 · main 의 판 1.3.2
- «cc-issue-62541» — https://github.com/anthropics/claude-code/issues/62541 — 판을 올리지 않은 커밋이 깔린 사본에 들어왔다는 보고(닫힘)
- «cc-issue-41922» — https://github.com/anthropics/claude-code/issues/41922 — 마켓의 커밋을 옮겨도 옛 내용이 깔린다는 보고(닫힘)
- «cc-issue-17351» — https://github.com/anthropics/claude-code/issues/17351 — 불린 skill 이 부른 skill 로 돌아오지 않는다는 버그 보고(열림 · 제목 · 상태 · 라벨만 확인)
- «cc-issue-86763» — https://github.com/anthropics/claude-code/issues/86763 — 스스로 발동과 맡겨서 부르기를 가르자는 기능 요청(열림)
- «arxiv-2310-11324» — https://arxiv.org/abs/2310.11324 — 프롬프트 겉꼴 민감도(초록만)
- «anthropic-prompting» — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — 센 문구 누그러뜨리기 · 지시의 까닭 주기
- «arxiv-2405-00623» — https://arxiv.org/abs/2405.00623 — 1인칭 불확실 표현과 동의 경향(초록만)
- «pew-survey-questions» — https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/ — 동의 편향 · 대안 문장 사이에서 고르기
- «anthropic-statistical-evals» — https://www.anthropic.com/research/statistical-approach-to-model-evals — 묶인 질문의 오차

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 설계 첫 걸음에 판정 (권장)" — 사용자가 「관리되고 있다」를 가를 기준으로 더한 두 가지(깨지는 이름 변경이 잦은가, 판을 묶을 수 있는가)에 grilling 이 문서 자신의 조사로 둘 다 떨어지는데도, grilling 을 깔아서 부르는 꼴은 이미 정한 것으로 적혀 있다. 기준을 grilling 에 실제로 적용할지, 아니면 이 기준은 앞으로의 후보에만 쓴다고 적을지 정해야 한다 (C14 와 C12 · C15)
- D1.2 · r1 · adopt · abf668a4#r1.2 · "고친다 — 기준선 재기를 조건에 (권장)" — 고치려는 불편 넷에는 비교할 기준선이 없고, 실측한 숫자는 질문이 오히려 많아지는 쪽을 가리킨다. 그런데 설계가 재서 확인할 조건은 추천 기울임 하나뿐이다. 「오래 걸린다 · 답할 창이 많다」를 지금 방식과 비교해 재는 것을 설계 조건에 넣을지 정해야 한다 (C3 와 C16 · C18)
- docreview 계수 — spec-distill-59ec298a/2026-12-07-intent-sync-rethink-brief-con-fe15cf16f896a05d r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-07-intent-sync-rethink-brief-con-fe15cf16f896a05d r2: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-07-intent-sync-rethink-brief-con-fe15cf16f896a05d r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0

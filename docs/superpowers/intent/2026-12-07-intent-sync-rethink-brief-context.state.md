---
type: context-state
seed: docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.md
session_id: 83041706-221f-4a15-b798-81092c0964ff
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 — 사용자 원문 인용(framing 기록 `## 1. 원문`): 「Intent sync 현방식 수정 필요 덜어내는거 관련 그리고 돌아가는 방식 관련해서 처음부터 더 개선 방향 참고 intent sync 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자 그리고 외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자 특히 오늘 기준으로 봐야해 이쪽의 발전은 빠르니까」 · S8 — 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S3 — 바깥 후보 처분: 「mattpocock grilling (권장)」 하나를 설계 단계까지 가져간다 · S4 — 넘김 방식 근거 처분: 「원문과 문답 기록 그대로 (권장)」", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S6 — ST1 판정: 「보완 (builder·orchestrator 추천)」 · S10 — ST2 판정: 「보완 (builder·orchestrator 추천)」", reopened: 1, reopen_log: [{round: 3, reason: "새 trigger — S8 이 grilling 을 그대로 부르는 방향(S3 · S9)과 부딪친다. ST2 를 연다", conflicts_with: S6}]}
    blind_spot:     {status: closed, evidence: "S7 — 「꼭 지킬 것 없음」 · S8 — 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」 · S9 — 「깔아서 부른다 (권장)」 · S6 — 받는 쪽 계약 갈래는 ST1 보완이 다룬다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S11 — 「맞다」: 설계 단계로 넘길 열린 질문 다섯(OQ10–OQ14)과 본체가 정한 것 셋(OQ6 · 판별 기준 · OQ7)", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "조사 1 · 3 · 6 이 repo_claims 를 냈다 — 조사 행위가 이 차원을 함의한다", status: closed, evidence: "S2 — 레포 주장 처분: devbrew 에 이미 있는 것도 재료로 「둘 다 넣는다 (권장)」 · S5 — E5 예약 주장 처분: 「E5 먼저 (권장)」", reopened: 0, reopen_log: []}
    - {name: existing_dependency_overlap, rationale: "이미 의존인 superpowers brainstorming(7.0.2)과 이미 깔린 mattpocock-skills 가 의도 끌어내기를 한다 — 새로 들일 것보다 먼저 볼 후보(조사 1 제안 1)", status: closed, evidence: "S3 — 이미 깔린 둘 가운데 grilling 을 고르고 superpowers brainstorming 은 고르지 않았다", reopened: 0, reopen_log: []}
    - {name: downstream_contract, rationale: "seed · 기록 파일의 꼴을 바꾸면 받는 쪽(raw_source.py · seed-input.md · seed_provenance)과 옛 기록 읽기가 함께 바뀐다(조사 1 제안 3)", status: closed, evidence: "S4 — 「원문과 문답 기록 그대로 (권장)」 · S6 — ST1 보완: 모델의 메모를 기록 안에 남기고 새 진입 표지를 둔다", reopened: 0, reopen_log: []}
    - {name: shared_review_engine_scope, rationale: "docreview 엔진은 reviewing-brief · spec-review · finishing 도 쓴다 — intent-sync 에서 떼기와 엔진 덜어 내기는 범위가 다르다(조사 1 제안 4)", status: closed, evidence: "S6 — ST1 보완이 취한 것: seed 를 지키는 장치(리뷰 라운드 포함)를 intent-sync 에서 뗀다 — 엔진 자체는 범위 밖(원자료 라운드 1 「산출물까지」)", reopened: 0, reopen_log: []}
    - {name: adoption_form, rationale: "깔아서 부를지 · 복사할지 · 방식만 빌릴지와 판별 기준 — existing-first.md 의 정보 여섯 칸 · 쓰는 꼴 여섯 · 상류 추적(조사 1 제안 2 · 9 를 합쳤다)", status: closed, evidence: "S9 — 「깔아서 부른다 (권장)」 · S10 — ST2 보완: 깔아서 부르되 감싸는 글이 셋을 맡는다 · S12 — 「두고, 설계 첫 걸음에 잰다 (권장)」: 방향은 두되 확정하지 않고 설계 첫 걸음의 실측으로 가르며, 지면 복사해 고친다 · S15 — 「지금 잰다 (권장)」 · 조사 26 — 잰 범위에서 덧씌운 규칙이 지켜지고 부른 글로 돌아왔다 · S18 — 「확정한다 (권장)」: 깔아서 부르고 덧씌우는 꼴로 확정 · 조사 30 · 32 — 꼴에 딸린 대가 셋(추천 기울임 · 질문 수와 사실 질문 · 기록의 근거 빠짐) · S19 — 「꼴은 두고 설계 조건으로 (권장)」 · S21 — 「재지 않고 설계의 확인 조건으로 (권장)」: 추천 기울임이 다른 요청에서도 그런지는 설계가 진짜 글로 잰다", reopened: 4, reopen_log: ["R6 — 조사 22: 덧씌운 규칙이 불린 skill 의 글을 이기는지 정한 규칙도 잰 기록도 없다", "R7 — S13: 재 보기 전에 방향과 나누기가 먼저 잡힌다", "R9 — 조사 30 · 32: 확정한 꼴에 딸린 대가(추천 기울임 · 질문 수 · 기록의 근거 빠짐)가 드러났다", "R10 — 포화 판정 4: 추천 기울임이 다른 요청에서도 그런지 재지 않았다"]}
    - {name: concurrent_work_conflict, rationale: "이슈 337 후속 E5(글 수리)가 intent-sync/SKILL.md 를 경로 예약했고 구현 직전이다(조사 1 제안 6)", status: closed, evidence: "S5 — 「E5 먼저 (권장)」 · 조사 33 — 열린 PR #391 · #397 이 같은 글을 고친다 · S20 — 「둘이 먼저 들어온다고 보고 설계 (권장)」", reopened: 1, reopen_log: ["R10 — 조사 33: 같은 글을 고치는 열린 PR 둘(#391 · #397)이 더 있다"]}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 2, steelman_builder: 2, repo_researcher: 7, open_researcher: 7}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ4], summary: "파생 차원 아홉 제안 · 레포 주장 열넷 — 여섯 차원을 원장에 들였다(철거 비용 · 측정 기준선 · 플랫폼 바닥은 차원으로 들이지 않고 «지금 이해»의 사실로 싣는다)"}
    - {n: 2, device: orchestrator, round: 1, batch: 2, changed: [], opened: [OQ4], summary: "조사 1 의 레포 주장 RC1–RC14 확인(반증 둘: 쓰는 꼴은 여섯 · E5 는 설계 승인 뒤 구현 전) · 이슈 400 · 337 · 열린 PR · 깔린 플러그인과 grilling · handoff 본문"}
    - {n: 3, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ1, OQ3], summary: "주문 A — Claude Code 기본 기능: 최신 2.1.337 · 질문 도구 한도 · skill frontmatter · 500줄 권고 · 글과 집행 장치의 공식 기준 · 세션 기록 형식은 internal"}
    - {n: 4, device: orchestrator, round: 1, batch: 3, changed: [], opened: [], summary: "조사 3 의 레포 주장 RC15–RC20 확인 · 질문 도구 한도를 이 세션의 도구 정의로 확인"}
    - {n: 5, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ3], summary: "주문 C — 다른 플랫폼: 넘김 방식 다섯 갈래와 대가 · 질문 꼴(하나씩 · 묶음 · 상한) · 글 지시 대 집행 장치의 근거"}
    - {n: 6, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ2], summary: "주문 B — 바깥 후보 열둘의 정보 여섯 칸과 실제 하는 일 · 플러그인 의존 선언의 공식 길"}
    - {n: 7, device: orchestrator, round: 1, batch: 4, changed: [], opened: [OQ2], summary: "조사 6 의 레포 주장 RC21–RC24 확인 · 결정에 닿는 웹 주장 일곱을 1차 자료로 다시 확인(grilling 최신 본문이 깔린 1.3.1 과 다르다)"}
    - {n: 8, device: blind-spot-prober, round: 2, batch: 5, changed: [OQ5, OQ6, OQ7], opened: [], summary: "숨은 가정 일곱 · 실패 양식 다섯 — grilling 의 태그 사실 정정 · 판 제약이 풀리지 않는 태그 꼴 · 추천 수락이 결정으로 굳는 위험 · seed 에 묶인 진입 계약"}
    - {n: 9, device: orchestrator, round: 2, batch: 6, changed: [OQ5], opened: [], summary: "조사 8 의 레포 주장 RC25–RC32 확인 · 상류 태그 직접 확인(R1 의 「태그 없음」 정정)"}
    - {n: 10, device: steelman-builder, round: 2, batch: 5, changed: [], opened: [], summary: "ST1 — 전제 충돌 0건 · 추천 refined: 사용자의 말은 원문 · 문답 그대로, Phase 0 의 추론 · 열린 것은 모델의 메모로 남기고 새 진입 열쇠를 둔다"}
    - {n: 11, device: orchestrator, round: 2, batch: 7, changed: [], opened: [], summary: "ST1 게이트-전 확인 — 레포 주장 RC33–RC43 전부 확인 · 부착 2 확인 · 재검토 사유 없음"}
    - {n: 12, device: steelman-builder, round: 4, batch: 8, changed: [OQ9], opened: [], summary: "ST2 — 전제 P9(본체 도출) 충돌 · 추천 refined: 깔아서 부르는 길은 두고, 조사가 필요한 결정을 질문에서 빼기 · 추천에 대가 싣기 · 추천 수락 갈라 적기를 감싸는 글이 맡는다 · 공식 마켓의 커밋 핀"}
    - {n: 13, device: orchestrator, round: 4, batch: 9, changed: [OQ9], opened: [], summary: "ST2 게이트-전 확인 — 레포 주장 RC44–RC51 전부 확인 · 깔린 판과 설치 커밋 확인 · R3 의 「판을 묶을 수 없다」 정정"}
    - {n: 14, device: orchestrator, round: 6, batch: 10, changed: [], opened: [], summary: "포화 판정 1 의 첫 빈 곳 확인 — OQ9 의 해결 기록은 ST2 의 보완(버림 포함)을 반영한다"}
    - {n: 15, device: repo-researcher, round: 6, batch: 11, changed: [], opened: [], summary: "받는 쪽 계약 — 진입 표지 · 원자료 경로 도출 · 확인의 유일한 근거(「고름」 풀이 줄) · 추천 수락을 적는 칸 없음 · framing 기록만 넘기면 seed 아닌 입력으로 읽힌다"}
    - {n: 16, device: repo-researcher, round: 6, batch: 11, changed: [], opened: [], summary: "질문 꼴 — 추천 표시 검사는 도구 이름이 든 줄만 본다 · 정본 규칙은 질문 창을 전제한다 · 부른 skill 의 메시지 모양 예외 문장과 추천 표기 문장이 한 줄에 함께 있다 · 글로 묻는 선례 둘"}
    - {n: 17, device: orchestrator, round: 6, batch: 11, changed: [], opened: [], summary: "조사 15 · 16 의 레포 주장 RC52–RC97 확인 · 도출 둘을 실행으로 확인"}
    - {n: 18, device: open-researcher, round: 6, batch: 11, changed: [OQ12], opened: [], summary: "공식 마켓의 핀과 갱신 — 갱신은 계산된 판(plugin.json version)이 바뀔 때만 일어난다 · 핀은 10-16 뒤로 멈춰 있고 다음 이동 PR 이 열린 채다 · 설치 기록의 문서화된 칸은 scope · installPath · version 셋"}
    - {n: 19, device: orchestrator, round: 6, batch: 11, changed: [OQ12], opened: [], summary: "조사 18 의 핵심 주장을 1차 자료로 확인(마켓 파일 · 문서 글자 대조 · 두 커밋의 판 · PR 둘) · R4 의 「핀을 옮길 때만 온다」 정정"}
    - {n: 20, device: repo-researcher, round: 6, batch: 11, changed: [], opened: [], summary: "걷어 낼 범위 — intent-sync 본문 일곱 갈래의 줄 범위 · 갈래마다 딸린 파일과 테스트 · 리뷰 라운드 갈래 708줄 · 함께 쓰는 모듈(seed_review_log · compression.md · audit 템플릿 · raw_source) · seed 글자를 무는 파일 282"}
    - {n: 21, device: orchestrator, round: 6, batch: 11, changed: [], opened: [], summary: "조사 20 의 레포 주장 RC101–RC112 확인 · 갈래별 줄 수와 펜스 수 · 추적 파일 수 · 링크 수를 다시 세었다"}
    - {n: 22, device: open-researcher, round: 6, batch: 11, changed: [OQ12, OQ5, OQ9], opened: [OQ15], summary: "skill 이 다른 skill 을 부를 때 — 지시 충돌 규칙 없음 · skill 지시는 요청 · 덮는 장치 없음 · 덧씌움이 이긴 실측 없음 · 부른 skill 로 돌아오지 않는 열린 버그 보고 · 같은 저자의 덧씌움 실례 · 레포의 D42"}
    - {n: 23, device: orchestrator, round: 6, batch: 11, changed: [OQ12], opened: [OQ15], summary: "조사 22 의 레포 주장 RC113–RC120 확인 · 문서 두 쪽 글자 대조 · 이슈 셋 상태 · 깔린 grilling 과 감싸는 skill 셋 본문 · 보완 셋 가운데 정면 충돌은 하나라는 본체 판단"}
    - {n: 24, device: orchestrator, round: 7, batch: 12, changed: [OQ17], opened: [], summary: "로드맵의 있는 장치(조사 에픽 · 조사 흐름 · 머지 뒤 재평가와 재분해)와 없는 것(아직 못 정한 것을 둘 자리) RC121–RC124 · 깔린 wayfinder 의 덜 그린 지도"}
    - {n: 25, device: orchestrator, round: 7, batch: 13, changed: [OQ12], opened: [], summary: "포화 판정 2 의 남은 확인 넷 — 레포 실측은 부른 쪽으로 돌아옴을 재지 않았다 · 예외 문장은 지휘자 아래 brainstorming 때문에 들어왔다 · 추천 라벨을 그대로 고른 답은 12개 가운데 4개 · 플러그인 갱신 규칙은 문서와 어긋난다는 보고가 양쪽으로 있다 · 이슈 424"}
    - {n: 26, device: orchestrator, round: 7, batch: 14, changed: [OQ12], opened: [OQ18], summary: "헤드리스 실측 — 감싸는 글 3회 · grilling 단독 2회: 덧씌운 규칙 지켜짐(부딪치는 규칙 둘째 라운드 2/2 대 단독 0/2 · 더하는 규칙 전부) · 마무리 뒤 기록 쓰기로 돌아옴 3/3 · 질문 수는 줄지 않음. 한계: 짧은 세션 · 모델 하나"}
    - {n: 27, device: orchestrator, round: 9, batch: 15, changed: [OQ12], opened: [], summary: "설치본을 재는 자리 — 의존 확인은 판 셋만 잰다(RC129) · 판 알림은 「할 일이 없는 알림」 이라 걷었다(RC130) · 실측의 감싸는 글은 불린 글의 낱말에 기대지 않았다"}
    - {n: 28, device: orchestrator, round: 9, batch: 15, changed: [], opened: [], summary: "조건을 바꾼 실측 둘 — 마무리 전에 둘째 라운드가 끼어도 · 첫 라운드 뒤 요약(/compact)을 끼워도 덧씌운 규칙 둘과 기록 쓰기로 돌아옴이 지켜졌다. 직접 적은 답과 추천 수락이 기록에서 갈렸다. 대화형 · 저절로 일어나는 요약은 재지 못했다"}
    - {n: 29, device: repo-researcher, round: 9, batch: 15, changed: [OQ11, OQ12, OQ13], opened: [], summary: "질문 수 — 감싸는 쪽만 사실을 번호 질문으로 올렸고 단독은 묶거나 미뤘다. grilling 에 개수 상한이 없고 감싸는 글에도 없다. 둘째 라운드는 조건이 달라 견줄 수 없다"}
    - {n: 30, device: blind-spot-prober, round: 9, batch: 15, changed: [OQ11, OQ12, OQ13], opened: [OQ19], summary: "추천 방향 — 밖으로 보내기 · 키워드 검색과의 관계 둘이 감싸는 쪽과 단독에서 정반대로 갈렸다. 기록에 근거 갈래가 남지 않고 짐작한 사실이 추천 수락으로 적힌다"}
    - {n: 31, device: orchestrator, round: 9, batch: 15, changed: [], opened: [], summary: "조사 29 · 30 의 레포 주장 스물하나를 기록 원문과 대조(RC132–RC152 모두 확인 · 가설 셋은 조사 32 로 맞지 않음) · 웹 주장 다섯을 원문 인용으로 대조"}
    - {n: 32, device: orchestrator, round: 9, batch: 15, changed: [OQ12, OQ19], opened: [], summary: "규칙을 하나씩 뺀 실측 — 키워드 검색과의 관계 추천은 넘김 규칙을 따라 갈렸다(있음 7/7 따로 · 없음 6/6 섞기). 질문 수와 사실 질문은 덧씌운 규칙이 아니라 감싸서 부르는 꼴에서 나온다. 밖으로 보내기는 가르지 못했다"}
    - {n: 33, device: orchestrator, round: 10, batch: 16, changed: [OQ11, OQ13, OQ14], opened: [OQ20, OQ21], summary: "받는 쪽은 넘겨받은 답 줄을 고른 답이든 적은 답이든 사용자의 말로 읽고 표시를 읽는 자리가 없다(RC153–RC155) · 열린 PR #391 이 얻음 · 내줌 꼴과 추천 표시 규칙 · 전수 검사를 걷고 #397 이 seed 글과 테스트를 고친다 · 이슈 #337 후속 E5 는 구현 전이다"}
    - {n: 34, device: orchestrator, round: 11, batch: 17, changed: [OQ13], opened: [], summary: "바로잡기 — 답 줄의 (라벨) · (적음) 표시를 읽는 규칙은 brief 리뷰 · seed 리뷰 프로필에 있다(RC156 · RC157). 컨텍스트 쌓기의 라운드 글과 raw_source.py 에는 없다. 포화 판정 5 의 나머지 빈 곳은 조사하지 않았다"}
  saturation_log:
    - {k: 1, round: 5, verdict: not_saturated, basis: "최근 두 묶음(조사 12 · 13)이 모두 결정을 바꾸거나 열었다 — OQ9 를 바꾸고 OQ12 · OQ13 을 열었다", gaps: [{kind: confirm, may_change: [OQ9, OQ12, OQ13], device: orchestrator, look_at: "OQ9 의 해결 기록이 ST2 의 보완(버림 포함)을 반영하는가"}, {kind: confirm, may_change: [OQ12, OQ9], device: open-researcher, look_at: "skill 이 다른 skill 을 부를 때 부르는 쪽 지시와 불린 쪽 본문이 부딪치면 무엇이 이기는가"}, {kind: explore, may_change: [OQ12], device: open-researcher, look_at: "공식 마켓의 mattpocock-skills 핀이 얼마나 자주 옮겨졌고 설치본이 어떻게 갱신되며 무엇으로 알아채는가"}, {kind: explore, may_change: [OQ13, OQ10], device: repo-researcher, look_at: "받는 쪽이 사용자 확인을 가르는 글자에 yes 수락과 모델의 메모를 실을 자리 · 새 진입 표지와 옛 seed 기록 읽기"}, {kind: explore, may_change: [OQ11], device: repo-researcher, look_at: "번호 매긴 채팅 질문을 질문 창으로 옮길 수 있는가 · 글로 받을 때 추천 표시를 무엇이 잡는가"}, {kind: explore, may_change: [OQ14], device: repo-researcher, look_at: "걷어 낼 장치별로 그 글자를 무는 테스트와 seed 이름을 무는 파일의 갈래 표"}], user_choice: null}
    - {k: 2, round: 6, verdict: not_saturated, basis: "최근 두 묶음 가운데 묶음 11 이 결정 다섯을 바꾸고 둘을 열었다 · 묶음 표지 순서가 어긋난다", gaps: [{kind: confirm, may_change: [], device: orchestrator, look_at: "묶음 표지 순서 어긋남 — 본체 확인 블록에 따로 묶음 번호를 붙였다"}, {kind: confirm, may_change: [OQ12, OQ15], device: repo-researcher, look_at: "부른 skill 로 돌아오지 않는 버그와 압축 뒤 먼저 부른 글이 빠지는 것은 지시가 이기느냐와 다른 축이다 — 설계 첫 걸음의 실측이 이것도 재는가 · 레포 실측이 돌아옴을 쟀는가"}, {kind: confirm, may_change: [OQ12], device: open-researcher, look_at: "판 문자열이 그대로면 갱신이 안 온다는 것은 문서 규칙에서 끌어낸 추론이다 — 문서와 실제 동작이 어긋난다는 이슈 둘을 1차로 확인"}, {kind: confirm, may_change: [OQ11, OQ12], device: repo-researcher, look_at: "정본의 예외 문장(부른 skill 이 메시지 모양을 정한 대화)이 언제 왜 들어왔는가 — brainstorming 한정인가 바깥 skill 일반인가"}, {kind: confirm, may_change: [OQ13, OQ11], device: repo-researcher, look_at: "받는 쪽이 추천 수락을 되묻는 답으로 보므로 yes 답이 넘어오면 다시 묻게 되는가 — 지난 기록에서 권장 라벨을 그대로 고른 답의 비율"}], user_choice: S17}
    - {k: 3, round: 8, verdict: not_saturated, basis: "최근 두 묶음(13 · 14)이 모두 결정을 바꿨다 — 묶음 13 은 OQ12 를, 묶음 14 는 OQ18 을 바꾸고 질문 수 · 추천 방향이라는 새 결정을 열었다", gaps: [{kind: confirm, may_change: [OQ18, OQ12, OQ11], device: orchestrator, look_at: "실측의 빈 조건 — 긴 문답 · 자동 요약 뒤 · 둘째 라운드가 마무리 전에 끼는 꼴 · 질문 창이 있는 대화형. 같은 꼴을 늘리지 말고 조건을 바꿔 잰다", opens: "요약 뒤 덧씌움이 빠지면 핵심 덧씌움을 훅이나 SKILL 앞머리로 옮길지"}, {kind: confirm, may_change: [OQ12], device: repo-researcher, look_at: "판 문자열이나 마켓 sha 대신 쓰는 때 설치본 grilling 본문(덧씌움이 기대는 문장)이 그대로인지 확인할 수 있는가 — check_deps.py measure 와 dependencies.md 알림 행에 판 말고 다른 값을 잴 자리가 있는가 · 할 일 없는 알림 판단과 부딪치는가", opens: "판 문자열 대신 설치본 본문을 재서 알아챌지"}, {kind: explore, may_change: [OQ11, OQ18], device: repo-researcher, look_at: "실측 기록에서 덧씌우면 왜 한 라운드 질문 수가 느는가 · grilling 이나 감싸는 글에 라운드 크기를 묶는 자리가 있는가", opens: "덧씌움이 늘린 라운드당 질문 수를 받아들일지 · 상한을 둘지"}, {kind: explore, may_change: [OQ18, OQ13], device: blind-spot-prober, look_at: "같은 물음에 감싸는 글 3/3 과 단독 2/2 의 추천이 갈렸다 — 감싸는 글이 덧씌움 밖의 추천 방향까지 조사 없이 기울이는가", opens: "감싸는 글이 덧씌움 밖 추천을 기울이는 것을 기록에서 어떻게 드러낼지"}], user_choice: null}
    - {k: 4, round: 9, verdict: not_saturated, basis: "최근 두 묶음(14 · 15)이 모두 결정을 바꾸거나 열었다 — 묶음 14 는 OQ15 · OQ12 를 바꾸고 OQ18 을 열었고, 묶음 15 는 OQ12 · OQ13 · OQ11 을 바꾸고 OQ19 를 열었다", gaps: [{kind: confirm, may_change: [OQ19], device: orchestrator, look_at: "S19 를 묻기 전에 대가 셋의 근거 — 밖으로 보내기는 덧씌운 규칙 탓이 아니다 · 조사하지 않은 것은 규칙대로다 · 원인을 가르지 못한 한계 — 가 화면에 다 실렸는지 R9 기록과 대조한다", opens: "없음"}, {kind: confirm, may_change: [OQ13, OQ10], device: repo-researcher, look_at: "받는 쪽이 넘겨받은 기록의 추천 수락 답을 어떻게 읽는가 — state-file.md 의 «당신이 답한 것» 읽기와 context-build 의 「이유 없는 추천 수락」 되묻기 가운데 무엇이 걸리는가", opens: "넘겨받은 기록의 추천 수락 답을 받는 쪽이 되묻게 할 것인가"}, {kind: confirm, may_change: [OQ12, OQ19], device: orchestrator, look_at: "추천 방향이 넘김 규칙을 따라 갈린 것이 보안 뉘앙스가 없는 다른 요청에서도 그런가 — 넘김 규칙만 둔 꼴과 규칙 없는 꼴을 첫 라운드만 견준다. 미리 정한 멈춤이 있어 사용자 승인 없이는 돌리지 않는다", opens: "없음"}, {kind: explore, may_change: [OQ11, OQ13, OQ14], device: orchestrator, look_at: "열린 PR #391(박아 둔 선택지 설명과 추천 표시 걷기)과 #397(화면 글 지침)이 plain-language.md 의 추천 · 대가 문장 · ask-sites.tsv 의 intent-sync 행 · intent-sync/SKILL.md 를 어떻게 바꾸는가", opens: "추천 표시 규약이 바뀌는 중이면 grilling 의 추천 줄을 어느 규약에 맞출 것인가"}, {kind: explore, may_change: [OQ14, OQ4], device: orchestrator, look_at: "E5(feature/issue-337-prose-repairs)가 2026-12-06 뒤로 intent-sync/SKILL.md · compression.md · audit 템플릿을 고치기 시작했거나 머지됐는가", opens: "없음"}], user_choice: null}
    - {k: 5, round: 10, verdict: not_saturated, basis: "최근 두 묶음(15 · 16)이 모두 결정을 바꾸거나 열었다 — 묶음 15 는 OQ11 · OQ13 을 바꾸고 OQ19 를 열었고, 묶음 16 은 OQ11 · OQ13 · OQ14 를 바꾸고 OQ20 을 열었다", gaps: [{kind: confirm, may_change: [OQ13, OQ10], device: repo-researcher, look_at: "OQ13 근거 둘이 어긋난다 — 조사 33 의 RC155 는 받는 쪽에 (라벨) · (적음) 표시를 읽는 자리가 0건이라 했는데, 조사 17 의 RC67 에서는 brief 리뷰 프로필(docreview-profiles/brief.md 100행)이 「라벨」 표시를 읽는다. 기록 파일의 답 줄을 읽는 자리를 모두 찾아(리뷰 프로필 · finishing.md S1 · check_verbatim_coverage.py · build_brief_bundle.py) 표시를 어떻게 읽는지 확인한다", opens: "없음"}, {kind: confirm, may_change: [OQ11, OQ14], device: orchestrator, look_at: "PR #391 의 바뀐 파일 목록과 diff — ask-sites.tsv · ask_recommendation.py 를 지울 때 그 표를 읽는 다른 테스트도 함께 고치는지 · #391 뒤에도 질문 창을 전제로 남는 글자와 도구가 있는지 · intent-sync 행 수가 19 인지 20 인지", opens: "없음"}, {kind: confirm, may_change: [OQ12, OQ19], device: orchestrator, look_at: "#391 이 얻음 · 내줌 꼴을 걷고 넣는 새 문장 원문을 실측에 쓴 감싸는 글의 규칙(추천 답마다 얻음 · 내줌 한 줄과 근거 갈래)과 맞대어 본다 — S19 가 레포가 걷는 꼴에 기대는지 · 그 규칙만 둔 꼴의 실측 결과가 새 문장에서도 같은지", opens: "덧씌움 규칙 가운데 얻음 · 내줌 규칙을 #391 뒤의 정본 문장으로 다시 써야 하는가"}, {kind: confirm, may_change: [OQ14], device: orchestrator, look_at: "조사 20 의 갈래 표를 두 PR 이 먼저 들어온 뒤(S20) 기준으로 다시 놓는다 — #391 의 intent-sync/SKILL.md 고침이 어느 갈래 줄에 떨어지는지 · #397 이 더하는 seed 테스트와 픽스처가 어느 갈래의 걷어 낼 테스트로 더해지는지", opens: "없음"}], user_choice: S24}
  open_decisions:
    - {id: OQ1, text: "조합할 재료에 Claude Code 기본 기능과 devbrew 안에 이미 있는 것도 넣는가", dimension: internal_research, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "질문 라운드의 뼈대로 무엇을 가져오는가", dimension: landscape, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "다음 단계(컨텍스트 쌓기)로 무엇을 넘기는가", dimension: downstream_contract, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "이슈 337 후속의 글 수리(E5)와 이 다시 짜기를 어떻게 맞추는가", dimension: concurrent_work_conflict, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "고른 후보(grilling)를 어떤 꼴로 가져오는가 — 깔아서 부르기 · 복사 · 방식만 빌리기 — 와 「관리되고 있다」를 무엇으로 가르는가", dimension: adoption_form, status: resolved, resolved_by: S9}
    - {id: OQ6, text: "리뷰 엔진(docreview)을 의도 맞추기에서 떼기만 하는가, 엔진 자체도 덜어 내는가", dimension: shared_review_engine_scope, status: resolved, resolved_by: S11}
    - {id: OQ7, text: "이 일이 이슈 400(skill 의 셸 줄을 글로 걷어낼지 — 의도 맞추기부터)의 의도 맞추기 몫을 맡는가", dimension: open_questions, status: resolved, resolved_by: S11}
    - {id: OQ8, text: "장치를 덜어 내더라도 꼭 지킬 것은 무엇인가(답은 S7 과 S8 둘이다)", dimension: blind_spot, status: resolved, resolved_by: S7}
    - {id: OQ9, text: "grilling 을 그대로 부르는 것이 S8(조사 없이 방향 · 제약을 과하게 잡지 않는다 · 잡으면 trade-off 로 알린다)과 맞는가", dimension: skepticism, status: resolved, resolved_by: S10}
    - {id: OQ10, text: "받는 쪽(컨텍스트 쌓기)이 기록 파일을 무엇으로 알아보는가 — 새 진입 표지와 옛 seed 기록을 읽는 길", dimension: downstream_contract, status: open, resolved_by: null}
    - {id: OQ11, text: "질문을 번호 매긴 글로 받는가 질문 창으로 받는가 — 글로 받으면 추천 표시 전수 검사 밖이다", dimension: adoption_form, status: open, resolved_by: null}
    - {id: OQ12, text: "감싸는 글과 grilling 의 지시가 부딪칠 때 무엇이 이기게 하는가, 마켓이 핀을 옮긴 것을 어디서 알아채는가", dimension: adoption_form, status: open, resolved_by: null}
    - {id: OQ13, text: "추천을 「yes」 로 받은 답을 기록에 어떻게 적고 받는 쪽이 어떻게 읽는가", dimension: downstream_contract, status: open, resolved_by: null}
    - {id: OQ14, text: "의도 맞추기에서 걷어 낼 것의 범위 — 그 글자를 무는 테스트와 seed 이름을 무는 파일들을 어디까지 함께 고치는가", dimension: internal_research, status: open, resolved_by: null}
    - {id: OQ15, text: "덧씌운 규칙이 grilling 의 글을 이기는지 정해진 규칙도 잰 기록도 없는 채로 「깔아서 부르고 덧씌운다」(S9 · S10)를 어떻게 두는가", dimension: adoption_form, status: resolved, resolved_by: S12}
    - {id: OQ16, text: "「덧씌움이 이기는가 · 부른 글로 돌아오는가」를 결과물을 쓰기 전에 여기서 재는가, 갈림길로 넘기는가", dimension: adoption_form, status: resolved, resolved_by: S15}
    - {id: OQ17, text: "로드맵이 에픽을 미리 잡는데 뒤에서 비교 · 환경 확인 · 조사가 필요해지는 문제를 어디에 두는가 — 따로 이슈 · 이번 범위 · 남기지 않음", dimension: open_questions, status: resolved, resolved_by: S16}
    - {id: OQ18, text: "실측 결과(잰 범위에서 덧씌움이 지켜지고 부른 글로 돌아온다)를 받아 「깔아서 부르고 덧씌운다」 를 꼴로 확정하는가 — 확정 · 더 재고 정한다 · 복사해 고친다", dimension: adoption_form, status: resolved, resolved_by: S18}
    - {id: OQ19, text: "확정한 꼴에 딸린 대가 셋(넘김 규칙이 남은 추천을 조사가 덜 드는 쪽으로 기울임 · 감싸서 부르면 질문이 늘고 사실을 사용자에게 물음 · 기록에 근거 갈래가 남지 않음)을 어떻게 다루는가", dimension: adoption_form, status: resolved, resolved_by: S19}
    - {id: OQ20, text: "같은 글을 고치는 열린 PR 둘(#391 — 얻음 · 내줌 꼴과 추천 표시 규칙 · 전수 검사를 걷는다 · #397 — seed 의 다시 검증할 것 문단 꼴과 seed 테스트를 고친다)과 이 일의 순서", dimension: concurrent_work_conflict, status: resolved, resolved_by: S20}
    - {id: OQ21, text: "추천이 넘김 규칙을 따라 갈리는 것이 다른 요청에서도 그런지 지금 한 번 더 재는가", dimension: adoption_form, status: resolved, resolved_by: S21}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: |-
      둘 다 넣는다 (권장) — 조합할 재료에 Claude Code 기본 기능과 devbrew 에 이미 있는 것도 넣는다
  - id: S3
    source: chosen
    round: 1
    text: |-
      mattpocock grilling (권장) — 설계 단계까지 가져가 견줄 바깥 후보로 이것 하나를 골랐다(superpowers brainstorming · spec-kit clarify · ce-brainstorm 은 고르지 않았다)
  - id: S4
    source: chosen
    round: 1
    text: |-
      원문과 문답 기록 그대로 (권장) — 의도 맞추기가 다음 단계(컨텍스트 쌓기)로 넘기는 것
  - id: S5
    source: chosen
    round: 1
    text: |-
      E5 먼저 (권장) — 이슈 337 후속의 글 수리(E5)와 이 다시 짜기의 순서
  - id: S6
    source: chosen
    round: 2
    text: |-
      보완 (builder·orchestrator 추천) — 「원문과 문답 기록을 그대로 넘기고 줄인 글(seed)은 만들지 않는다」는 방향의 ST1 판정
  - id: S7
    source: chosen
    round: 3
    text: |-
      꼭 지킬 것 없음 — 장치를 덜어 내더라도 꼭 지킬 것
  - id: S8
    source: verbatim
    round: 3
    text: |-
      내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서
  - id: S9
    source: chosen
    round: 3
    text: |-
      깔아서 부른다 (권장) — mattpocock grilling 을 가져오는 꼴
  - id: S10
    source: chosen
    round: 4
    text: |-
      보완 (builder·orchestrator 추천) — 「grilling 을 깔아서 그대로 부른다」는 방향의 ST2 판정
  - id: S11
    source: chosen
    round: 5
    text: |-
      맞다 — 설계 단계로 넘길 열린 질문 다섯과 본체가 정한 것 셋(리뷰 엔진은 떼기만 · 판별 기준에 둘 더하기 · 이슈 400 의 의도 맞추기 몫을 맡기)
  - id: S12
    source: chosen
    round: 6
    text: |-
      두고, 설계 첫 걸음에 잰다 (권장) — 덧씌운 규칙이 grilling 의 글을 이기는지 정해진 규칙도 잰 기록도 없는 채로 「깔아서 부르고 덧씌운다」를 어떻게 둘지
  - id: S13
    source: verbatim
    round: 7
    text: |-
      이거도 문제야 이렇게되면 우리가 로드맵을 미리 잡아버리는게 생기자나? 이럴때는 어떻게 해결할 수 없으려나
  - id: S14
    source: verbatim
    round: 7
    text: |-
      로드맵은 미리 에픽들이 잡히는데 뒤에서 비교나 환경이나 조사가 가야 하는 경우가 많자나?
  - id: S15
    source: chosen
    round: 7
    text: |-
      지금 잰다 (권장) — 돌려 봐야 아는 두 가지(덧씌운 규칙이 지켜지는가 · grilling 뒤 기록 쓰기로 돌아오는가)를 언제 잴지
  - id: S16
    source: chosen
    round: 7
    text: |-
      따로 이슈로 남긴다 (권장) — 로드맵이 에픽을 미리 잡는데 뒤에서 비교 · 환경 확인 · 조사가 필요해지는 문제를 어디에 둘지
  - id: S17
    source: chosen
    round: 7
    text: |-
      한 번 더 조사 (권장) — 포화 판정 2 가 앞 판정과 같은 빈 곳을 다시 낸 것의 처분
  - id: S18
    source: chosen
    round: 8
    text: |-
      확정한다 (권장) — grilling 을 깔아서 부르고 규칙을 덧씌우는 꼴을 실측 결과(짧은 세션 다섯에서 지켜짐)를 받아 확정할지
  - id: S19
    source: chosen
    round: 9
    text: |-
      꼴은 두고 설계 조건으로 (권장) — 확정한 꼴에서 드러난 대가 셋(넘김 규칙이 남은 추천을 기울임 · 감싸서 부르면 질문이 늘고 사실을 물음 · 기록에 근거가 안 남음)을 어떻게 다룰지
  - id: S20
    source: chosen
    round: 10
    text: |-
      둘이 먼저 들어온다고 보고 설계 (권장) — 열린 PR 둘(#391 · #397)이 이 일이 고칠 글을 고치는 중일 때 이 일을 어디에 놓을지
  - id: S21
    source: chosen
    round: 10
    text: |-
      재지 않고 설계의 확인 조건으로 (권장) — 넘김 규칙이 추천을 기울이는 것이 다른 요청에서도 그런지 지금 한 번 더 잴지
  - id: S22
    source: verbatim
    round: 10
    text: |-
      적절한 순간 compact 후 진행
  - id: S23
    source: verbatim
    round: 10
    text: |-
      재개
  - id: S24
    source: chosen
    round: 11
    text: |-
      포화로 보고 종료 (권장) — 포화 판정 5/5 가 「아직」 이고 빈 곳 넷 가운데 둘이 앞 판정과 같은 자리일 때의 처분
  - id: S25
    source: chosen
    round: 11
    text: |-
      spec 하나로 (권장) — 끝맺음의 분해 판단: 이 일을 설계문서 하나로 갈지 로드맵으로 나눌지(신호 셋 — 덩어리 3 · 파일 영역 2 · 원문 갈래 1)
  - id: S26
    source: chosen
    round: 11
    text: |-
      고친다 — 설계 첫 걸음에 판정 (권장) — brief 리뷰 1라운드의 결정: 「관리되고 있다」 를 가를 기준 둘(깨지는 이름 변경이 잦은가 · 판을 묶을 수 있는가)에 grilling 이 걸리는데 깔아서 부르는 꼴이 정해진 것으로 적혀 있는 것을 어떻게 할지
  - id: S27
    source: chosen
    round: 11
    text: |-
      고친다 — 기준선 재기를 조건에 (권장) — brief 리뷰 1라운드의 결정: 불편 넷에 견줄 기준선이 없고 설계가 재서 확인할 조건이 추천 기울임 하나뿐인 것을 어떻게 할지
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-07-intent-sync-rethink-intent.audit.md
---

사용자는 intent-sync 의 지금 방식을 손질하는 것이 아니라 근본적으로 다시 보자고 했다. 지금 intent-sync 에는 사용자가 직접 만든 부분이 많다고 했고, 그것이 다시 보려는 까닭이다. 덜어 내는 대상은 seed 로 줄이는 방식과 intent-sync 의 장치 둘 다다. (사용자 확인) 따로 참고할 자료는 없고 진입부터 끝까지 전 과정을 개선 대상으로 본다. (사용자 확인)

오래 걸리는 것, 답할 창이 많은 것, seed 가 사용자의 말과 달라지는 것, 장치가 자주 깨지는 것 넷을 모두 고친다. (사용자 확인)

새 intent-sync 는 직접 새로 만들기보다 검증된 것들을 조합해 쓴다. (사용자 확인) 검증된 것은 여러 사람이 쓰고 관리되는 바깥의 플러그인과 skill 을 가리킨다. (사용자 확인) 사용자는 바깥의 플러그인, 플랫폼, skill 등 가운데 그대로 가져올 만큼 완성도가 높고 관리되고 있는 것이 있는지 보자고 했다. 이쪽은 발전이 빠르니 반드시 오늘 기준으로 봐야 한다고 했고, 그 말을 한 날은 2026년 12월 7일이다.

seed 와 기록 파일의 꼴, 컨텍스트 쌓기로 넘기는 모양까지 바꿀 수 있다. (사용자 확인) 의도 맞추기와 컨텍스트 쌓기를 두 단계로 나눈 것은 이번에 다시 보지 않는다. (사용자 확인) 장치를 덜어 낼 때 꼭 지켜야 하는 것은 미리 정하지 않고 바깥 사례를 본 뒤에 정한다. (사용자 확인)

다시 검증할 것 — 사용자가 검증된 것으로 고른 것은 바깥의 플러그인과 skill 뿐이고, Claude Code 가 기본으로 주는 기능과 devbrew 안에서 이미 도는 부분은 고르지 않았다. 그 둘을 쓰지 말라는 뜻인지는 확인되지 않았다. 사용자는 처음 요청에서 플랫폼도 들었지만 검증된 것을 고르는 질문에는 바깥 플랫폼 선택지가 없었고 확인된 정의에는 플러그인과 skill 만 남았으므로, 바깥 플랫폼이나 그 밖의 종류를 조합의 재료로 쓸 수 있는지는 확인되지 않았다. 바깥 것을 깔아서 그대로 부를지 복사해 들여올지는 묻지 않았고, 완성도가 높고 관리되고 있다는 것을 무엇으로 가릴지도 정해지지 않았다. 지금 장치의 대부분은 seed 가 사용자의 말과 달라지는 것을 막으려고 붙었고 그 장치가 나머지 세 불편의 원인으로 보인다는 것, 그래서 줄인 글을 검증하기보다 검증할 것이 생기지 않게 넘기는 쪽을 봐야 한다는 것은 Phase 0 의 생각이고 사용자는 이에 답하지 않았다. 문서 리뷰 장치는 brief 리뷰와 설계문서 리뷰도 함께 쓰는데, intent-sync 에서 그 장치를 떼는 일과 장치 자체를 덜어 내는 일은 다르고 뒤쪽이 이번 범위인지는 묻지 않았다. 열린 이슈 400 이 skill 의 셸 줄을 글로 걷어낼지를 정해진 것 없이 남겨 두었고 사용자는 그 이슈를 출발점으로 고르지 않았다. 이슈 337 후속 수리의 글 수리 갈래가 intent-sync 글을 고치는 중일 수 있는데 지금 상태는 Phase 0 이 확인하지 않았다.
~~~~

## R1

### 지금 이해

(경로 a — 레포와 바깥 자료에서 확인한 사실) 의도 맞추기 skill 은 1,354줄에 셸 블록이 31개이고, 공식 문서의 권고(500줄 아래 · 예외 없는 규칙만 집행 장치로)와 거리가 멀다. 바깥에는 통째로 갈아 끼울 한 벌이 없고 자리마다 가져올 조각이 있다 — 질문 묶기(grilling) · 「사용자가 말한 것만 사용자 것으로」 규칙(superpowers brainstorming) · 질문 상한과 첫 요청 원문 칸(spec-kit) · 원문을 넘기는 방식들.

- 확인 줄과 웹 항목 줄: 아래 조사 2 · 4 · 7 블록(RC1–RC24).
- 반증 둘: 쓰는 꼴은 일곱이 아니라 여섯(RC4) · E5 는 설계 승인과 구현 계획까지 쓰였고 구현 전(RC10).
- root_problem 은 S1(원자료)의 원문 인용으로 닫았다.
- 함께 띄운 조사: coverage-mapper 와 open-researcher 셋(플랫폼 기본 기능 · 바깥 후보 · 다른 플랫폼)을 묶음 1 로 함께 띄웠다 — 서로 기대지 않고, 사용자가 「오늘 기준」을 요구해 첫 질문 전에 바깥 사실이 필요했다.

조사 호출 4/60 · 이 라운드 본체 직접 3
밀린 질문 3개 — 가져오는 꼴(깔아서 부르기 · 복사 · 방식만 빌리기)과 「관리되고 있다」의 판별 기준 · docreview 엔진을 intent-sync 에서 떼기만 할지 엔진도 덜어 낼지 · 이슈 400 을 이 일에 넣을지
줄인 사실 14개

줄인 사실 전문:

1. intent-sync/SKILL.md 1,354줄 · bash 펜스 31개 · frontmatter 키 다섯. scripts 의 seed · docreview 파일 합 7,842줄. intent-sync/SKILL.md 를 무는 테스트 24개.
2. docreview 엔진은 `shared/docreview/scripts/` 의 심볼릭 링크이고 reviewing-brief · spec-review · finishing 도 쓴다(`docreview_` 줄 수 25 · 28 · 6 · intent-sync 21).
3. spec-distill 의 plugin.json 은 공식 `dependencies` 칸을 쓰지 않는다. superpowers 의존은 dependencies.md 와 실행 때 판 확인으로만 다룬다(RC21 · RC22).
4. spec-distill 은 superpowers brainstorming 이 7.0.0 으로 바뀔 때 넘김 줄 · description · 테스트 셋을 맞춰 고쳤다(RC23).
5. Claude Code 최신은 2.1.337(조사가 낸 수), 레포가 기록한 판은 2.1.332. 질문 도구는 한 번에 질문 1–4개 · 선택지 2–4개 · header 12자이고 하위 agent 안에서는 못 쓴다.
6. 공식 문서: 「Keep `SKILL.md` under 500 lines.」(요약으로 받음) · 「If something has to happen every time, make it a hook, a deny rule, or a managed setting.」 · 「a hook is for a rule with *zero* exceptions」.
7. 공식이 권하는 꼴: 「Interview me until you could write the spec, then write it to SPEC.md.」 · 「Once `SPEC.md` exists, start a fresh session to build from it」. 인터뷰 전용 내장 명령은 없다.
8. mattpocock grilling: 30줄 안팎 · 글뿐 · MIT. 지금 물을 수 있는 질문 전부를 한 라운드에 번호 붙여 묻고 질문마다 추천 답. 산출물 파일 없음. release · 태그 없이 main 이 배포이고 2026-12-07 에도 커밋이 있다. 깔린 1.3.1 과 최신 본문이 다르다.
9. superpowers brainstorming 7.0.2: 316줄 · 이미 의존. 「Ask one at a time.」 · 「Only what they said goes in as theirs.」 · 설계문서 승인 뒤 writing-plans 로만 넘기는 HARD-GATE. 석 달 안에 큰 개편 셋(조사가 낸 수).
10. spec-kit clarify: 「Maximum of 5 total questions across the whole session.」 · 「Present EXACTLY ONE question at a time.」 · spec 템플릿 머리에 첫 요청을 그대로 싣는 칸. 플러그인이 아니라 CLI 가 프로젝트에 파일을 깐다.
11. 그 밖의 후보(조사가 낸 것): compound-engineering ce-brainstorm(다른 skill 이 부르는 길 `mode:return-to-caller` — 본문 일부만 확인) · BMAD(v7 로 다시 지은 지 열흘 안쪽, uv 필요) · OpenSpec(CLI) · agent-os(마지막 판 2026-01) · GSD(원 레포 보관, 후속 레포로 이사) · ouroboros · cc-sdd · interview-me(별 68).
12. 넘김 방식은 바깥에서 갈린다(조사가 낸 것): 요약 · 전체 기록 · 원문을 가리키는 경로 · 사람이 넘김 글 확인. Amp 는 2025-10 넘김 글 도입 뒤 2026-05 요약으로 되돌렸다. Laban 외 — 지시를 나눠 주면 평균 39% 하락, 한 지시로 합치면 회복.
13. 플러그인 의존의 공식 길: plugin.json `dependencies`, 판 범위는 git 태그 `<plugin-name>--v<version>`. 다른 마켓의 플러그인은 allowlist 가 필요하고, 사용자가 이미 깔아 켠 것은 예외.
14. E5(이슈 337 후속의 글 수리)가 intent-sync/SKILL.md · references/compression.md · templates/interview-audit-template.md 를 경로 예약했다. 브랜치는 설계 · 계획 문서 커밋만 있고 그 글은 아직 손대지 않았다. 이슈 400 · 337 은 열려 있다.

### 다음 결정

OQ1: 조합할 재료에 Claude Code 기본 기능과 devbrew 안에 이미 있는 것도 넣는가 · 추천: 둘 다 넣는다
OQ2: 설계 단계까지 가져가 견줄 바깥 후보는 무엇인가 · 추천: mattpocock grilling
OQ3: 다음 단계(컨텍스트 쌓기)로 무엇을 넘기는가 · 추천: 원문과 문답 기록 그대로
OQ4: 이슈 337 후속의 글 수리(E5)와 이 다시 짜기를 어떻게 맞추는가 · 추천: E5 먼저

### 질문

(경로 b — 판단 · 네 결정은 서로 기대지 않아 한 호출에 묶었다)

질문 1 — 조합할 재료에 Claude Code 기본 기능과 devbrew 에 이미 있는 것도 넣을까요?
「둘 다 넣는다 (권장)」 — 얻음: 바깥 skill 이 못 채우는 자리(질문 창 · 파일 넘김 · 리뷰)를 새로 짓지 않고 있는 것으로 메운다 · 내줌: 지금 장치 일부가 「이미 있는 것」이라는 이름으로 남아 덜어 내는 폭이 준다
「기본 기능만 넣는다」 — 얻음: devbrew 가 직접 만든 장치가 재료에서 빠져 덜어 낼 대상이 분명해진다 · 내줌: 바깥에 없는 기능(원문 대조 등)은 포기하거나 다시 지어야 한다
「바깥 플러그인 · skill 만」 — 얻음: 조합 대상이 가장 좁고 분명하다 · 내줌: 바깥 skill 이 안 쓰는 기본 기능(훅 · 질문 창)을 못 써서 그 skill 의 방식에 묶인다

질문 2 — 설계 단계까지 가져가 견줄 바깥 후보를 고르세요(여럿 가능).
「mattpocock grilling (권장)」 — 얻음: 물을 수 있는 질문을 한 라운드에 묶고 추천 답을 달아 답할 창이 준다(30줄, 글뿐) · 내줌: 판 표시 없이 매일 바뀌어 깔린 판과 최신이 이미 다르다
「superpowers brainstorming」 — 얻음: 이미 의존이라 새로 깔 것이 없고 「사용자가 말한 것만 사용자 것으로 적는다」 규칙이 있다 · 내줌: 설계 단계 skill 이라 통째로 부르면 계획 쓰기로 넘어가 규칙만 빌릴 수 있다
「spec-kit clarify」 — 얻음: 질문을 통틀어 5개로 묶고 첫 요청을 글자 그대로 남기는 칸이 있다 · 내줌: 플러그인이 아니라 CLI 가 파일을 까는 꼴이라 방식만 빌릴 수 있다
「ce-brainstorm」 — 얻음: 다른 skill 이 불러 결과를 돌려받는 길이 있다 · 내줌: 본문 일부만 확인했고 큰 플러그인을 통째로 깔아야 한다

질문 3 — 의도 맞추기가 다음 단계로 무엇을 넘길까요?
「원문과 문답 기록 그대로 (권장)」 — 얻음: 줄인 글이 없어 사용자 말과 달라질 자리와 그것을 지키던 장치가 함께 사라진다 · 내줌: 다음 단계가 읽을 글이 길어지고 무엇이 확정인지 가르는 일이 그쪽으로 옮겨 간다
「짧은 요약 + 원문 경로」 — 얻음: 다음 단계가 짧게 시작하고 필요할 때만 원문을 연다 · 내줌: 요약이 원문과 달라질 수 있어 확인 장치가 조금은 남는다
「지금처럼 줄인 글」 — 얻음: 받는 쪽(컨텍스트 쌓기)을 바꾸지 않는다 · 내줌: 달라짐을 막는 장치를 덜어 낼 근거가 약해진다

질문 4 — 이슈 337 후속의 글 수리(E5)가 같은 파일을 고칠 예정입니다. 순서를 어떻게 할까요?
「E5 먼저 (권장)」 — 얻음: 승인된 E5 설계 · 계획을 건드리지 않고 글 수리가 바로 쓰인다 · 내줌: E5 가 고친 intent-sync 글 일부는 다시 짜면서 걷혀 헛일이 된다
「E5 에서 intent-sync 몫을 뺀다」 — 얻음: 곧 걷어 낼 글을 고치지 않는다 · 내줌: E5 설계 · 계획을 고쳐야 하고 다시 짜기가 끝날 때까지 그 글의 문제가 남는다
「다시 짜기 먼저」 — 얻음: 다시 짠 글 위에서 한 번만 수리한다 · 내줌: E5 전체가 이 일이 끝날 때까지 기다린다

### 답
→ S2 (질문 1) 「둘 다 넣는다 (권장)」
→ S3 (질문 2) 「mattpocock grilling (권장)」
→ S4 (질문 3) 「원문과 문답 기록 그대로 (권장)」
→ S5 (질문 4) 「E5 먼저 (권장)」

### 조사 1 — coverage-mapper · R1 · 묶음 1

coverage-mapper 첫 dispatch 결과입니다. 계약은 받았습니다. `<open_decisions>` 가 비어 있어 모든 항목의 `decides` 는 `[]` 이고, 넘겨받은 전제(P<n>)도 없어 `touches` 도 `[]` 입니다. RC 번호는 임시값입니다.

**집중된 쪽**
- seed 와 «다시 검증할 것» 문단은 「바깥에서 무엇을 가져올까」(바깥 조사)에 몰려 있습니다.

**덜 다뤄진 쪽** — 레포에서 확인했습니다
1. 이미 깔린 바깥 의존이 있다. superpowers 7.0.2 의 brainstorming 이 의도 끌어내기를 이미 하고 있다.
2. 레포에 정본 규칙(`existing-first.md`)이 이미 있다. 판별 기준(보이는 정보 여섯)과 쓰는 꼴(일곱)을 정해 둔 문서다.
3. 받는 쪽 계약이 있다. `raw_source.py` 와 `seed_provenance` 가 seed 와 기록 파일의 꼴을 읽는다.
4. 리뷰 엔진을 다른 skill 도 쓴다. reviewing-brief · spec-review 가 같은 엔진을 쓴다.
5. 테스트 락이 있다. 25개 파일 이상이 intent-sync 를 문다.
6. 진행 중인 경로 예약이 있다. E5 가 intent-sync/SKILL.md 를 예약해 두었다.
7. 플랫폼 기본 기능의 바닥이 있다. AskUserQuestion 은 한 번에 질문 1–4개, 질문마다 선택지 2–4개다.

**「다시 검증할 것」 가운데 레포에 답의 재료가 있는 항목**
- 「완성도 높고 관리되고 있다를 무엇으로 가릴지」 → RC3
- 「깔아서 부를지, 복사해 들일지」 → RC4
- 「플랫폼 기본 기능 · devbrew 안의 것을 빼라는 뜻인지」 → RC2
  - 레포 규칙은 셋 다 대상으로 본다. 다만 사용자가 이번에 고른 범위는 바깥 플러그인 · skill 뿐이라, 정하는 것은 사용자 몫이다.

```yaml
derived_dimensions:
  - name: "이미 깔린 바깥 의존과 겹치는 기능 (superpowers brainstorming 7.x)"
    rationale: "spec-distill 은 superpowers 7.0.2 를 의존으로 적어 두었고(RC5), 그 brainstorming 은 7.0.0 부터 「왜」를 먼저 묻고 되비추기(playback)·설계 점검 subagent·질문 줄이기를 한다(웹 E1·E2). intent-sync 가 하는 의도 끌어내기와 겹친다. 「검증된 바깥 것을 조합」의 첫 후보가 새로 들일 것이 아니라 이미 하류에서 도는 것일 수 있다. 같은 일을 두 번 하는지도 이 축에서 갈린다."
  - name: "후보 판별 기준과 쓰는 꼴 — 이미 있는 정본 규칙의 재사용"
    rationale: "references/existing-first.md 가 바깥 후보마다 보이는 정보 여섯(공식 여부·쓰이는 정도·유지 여부·안정 단계·실행 대상과 보안·라이선스)과 쓰는 꼴 일곱(그대로 들이기 … 직접 만들기)을 이미 정해 두었다(RC3·RC4). 「무엇으로 가릴지」·「설치 대 복사」라는 열린 항목을 새로 지어내지 않고 이 규칙으로 풀 수 있는지 보는 축이다. 이 규칙은 대상에 레포 안 것과 플랫폼 기본 기능도 넣는다(RC2). 사용자가 이번에 고른 범위와 어긋나니 확인이 필요하다."
  - name: "하류 계약과 옛 기록의 호환 (seed·기록 파일 꼴을 바꿀 때)"
    rationale: "사용자는 산출물 꼴까지 바꿀 수 있다고 했다. 그런데 context-build 는 `type: intent-seed` 머리 줄을 seed 를 알아보는 유일한 표지로 쓴다(RC8). raw_source.py 는 기록 파일의 type 이 `intent-seed-audit` 인지와 「원문 절 · 질문 전체 절」 두 제목에 묶여 있다(RC7). seed_provenance classify 는 «(사용자 확인)» 이 글자 그대로 남았는지로 출처를 가른다(RC14). 꼴을 바꾸면 이 소비자들과 옛 기록(interview-seed 같은 옛 종류 글자)의 읽기 경로가 함께 바뀐다."
  - name: "공유 리뷰 엔진을 떼어 낼 때의 영향 범위"
    rationale: "docreview 엔진(shared/docreview/scripts/ 의 파일 여섯)은 intent-sync 말고도 reviewing-brief·spec-review·context-build finishing 이 부른다(RC9). 「intent-sync 에서 떼기」와 「엔진 덜어 내기」는 다르고, 뒤쪽이 이번 범위인지 정해지지 않았다. 또 이번 실행에서 seed 에 제목이 없어 엔진의 자리 가리키기가 꺼졌다. 얼림·보호 검사가 꺼지고 모든 수정이 문서 전체 범위로 갔다(RC13). 절 단위로 짠 엔진과 제목 없는 산문 seed 가 구조적으로 맞지 않는다는 근거다."
  - name: "철거 비용 — 테스트 락과 지우기 스윕"
    rationale: "spec-distill tests 안에서 intent-sync/SKILL.md 를 무는 파일이 25개 이상이다(Grep 결과이고, 심볼릭 링크를 건너뛰므로 하한, RC11). 장치를 덜어 내면 셸 줄을 뽑아 돌리거나 글자를 무는 락이 함께 깨지거나 공허해진다. 이슈 400 이 「조심할 것」으로 적은 것과 같은 축이다. 덜어 낼수록 커지는 비용이라 따로 봐야 한다."
  - name: "진행 중인 작업과의 경로 충돌"
    rationale: "이슈 337 후속 로드맵 E5(글 수리, 브랜치 feature/issue-337-prose-repairs)가 intent-sync/SKILL.md·compression.md·audit 템플릿을 경로 예약해 두었다. 이 브랜치의 기준 커밋에는 E5 설계문서가 없다(RC10). 원격 브랜치 상태는 읽지 못했다. 다시 짜는 일과 글 수리가 같은 파일을 동시에 고칠 수 있다."
  - name: "플랫폼 기본 기능의 바닥 — 질문 창의 물리적 한계"
    rationale: "AskUserQuestion 은 한 번에 질문 1–4개, 질문마다 선택지 2–4개이고 Agent 로 띄운 subagent 안에서는 쓸 수 없다(웹 E5). 바깥의 interview 류 skill 대부분이 같은 도구를 쓴다(웹 E6). 「답할 창이 많다」를 줄이는 하한과 질문을 subagent 로 미룰 수 없다는 제약은 무엇을 조합하든 남는다. 지금 intent-sync 는 질문·라운드·분량에 상한이 없다고 명시한다(RC12)."
  - name: "효과 측정 기준선 — 네 불편을 무엇으로 잴지"
    rationale: "고칠 것 넷(오래 걸림·창이 많음·말과 달라짐·자주 깨짐)은 모두 잴 수 있다. docs/superpowers/intent/ 의 지난 기록 파일들이 기준선 재료다(seed 대 기록 파일 길이 13:354·21:562·49:695, 리뷰 라운드 수, 처분 질문 수, degrade 기록). 기준선 없이 바꾸면 나아졌는지 판정할 수 없다. 이번 실행만 봐도 codex 를 두 번 불러 둘 다 한도로 실패했다(RC13)."
  - name: "바깥 후보의 변동성 — 상류 추적 비용"
    rationale: "spec-kit 은 12월 1·2·4일에 세 판을 냈고(웹 E3), superpowers 의 main 브랜치 brainstorming 본문은 이미 7.0.x 릴리스 노트 너머로 움직이고 있다(웹 E2 대 E1). 사용자가 「오늘 기준」을 강조한 까닭과 같은 축이다. 들인 뒤 판을 고정할지 따라갈지, 그 추적 비용이 existing-first.md 의 「견줄 축 — 상류 추적」에 해당한다(RC4 와 같은 파일)."
neglect_flag: true
neglected_dimensions:
  - "이미 깔린 바깥 의존과 겹치는 기능 (superpowers brainstorming 7.x)"
  - "하류 계약과 옛 기록의 호환"
  - "공유 리뷰 엔진을 떼어 낼 때의 영향 범위"
  - "철거 비용 — 테스트 락과 지우기 스윕"
  - "효과 측정 기준선"
confidence: 0.7
evidence:
  - url: "https://github.com/obra/superpowers/releases"
    supports: alternative
    claim: "superpowers v7.0.0(10 Oct)이 brainstorming 을 다시 지어 「무엇을 왜」를 먼저 묻고 되비추며, 새 subagent 설계 점검이 옛 spec 문서 리뷰어를 대신했다. v7.0.2(03 Nov)는 답이 만들 것을 바꿀 때만 묻고 나머지는 제안으로 내어, 시험 대화에서 군더더기 질문이 41개에서 23개로 줄었다고 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2 (plugins/spec-distill/dependencies.md)", latest: "v7.0.2 릴리스 · main 은 그 뒤로 움직임"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/skills/brainstorming/SKILL.md"
    supports: alternative
    claim: "main 의 brainstorming 은 열린 질문을 하나씩 묻고, 이해한 것을 200–300단어로 되비춘 뒤 틀린 것을 묻는다. 접근을 2–3개 내고 설계문서를 쓴 뒤 새 subagent 가 점검(builder check)한다. 바로 원문 대조형 검증 장치는 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/github/spec-kit/releases"
    supports: alternative
    claim: "spec-kit 은 v1.4.6(01 Dec)·v1.4.7(02 Dec)·v1.4.8(04 Dec)을 냈다. 활발히 유지되지만 판이 빠르게 바뀐다. 페이지에 연도는 표시되지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md"
    supports: alternative
    claim: "spec-kit 의 clarify 명령은 기능 명세의 덜 정해진 곳을 찾아 최대 5개의 표적 질문을 하고, plan 단계 앞에서 끝내도록 되어 있다. 질문 수 상한으로 창 수를 묶는 바깥 사례다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: both
    claim: "AskUserQuestion 은 호출당 질문 1–4개, 질문당 선택지 2–4개이고, Agent 도구로 띄운 subagent 안에서는 쓸 수 없다. 무엇을 조합하든 질문 창의 바닥과 위치를 정하는 플랫폼 제약이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://www.claudepluginhub.com/skills/yeaight7-spec-driven-development-plugins-spec-driven-development/requirements-clarifier"
    supports: alternative
    claim: "커뮤니티 레지스트리에 interview·requirements-clarifier 류 skill 이 여럿 있다(모호성 점수가 20% 아래로 내려가면 진행하는 방식 등). 다만 유지 상태·사용량은 레지스트리만으로 확인되지 않는다. existing-first.md 의 보이는 정보 여섯으로 따로 재야 한다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/discover-plugins"
    supports: alternative
    claim: "Anthropic 이 큐레이션하는 공식 마켓플레이스(claude-plugins-official)가 기본으로 열려 있다. 그 안에 의도 끌어내기 전용 플러그인이 있는지는 이번 조사에서 확인하지 못했다. feature-dev 가 명확화 질문을 하는지도 확인 못 함."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 탐색 경계 — 레포는 읽고, 웹은 이름 확인만"
    line: 311
    claim: "intent-sync 는 웹을 기본으로 보지 않고 이름 조회만 하며, 바깥 조사는 context-build 의 몫으로 넘긴다. 바깥 후보 조사가 이 단계(컨텍스트 쌓기)에서 처음 일어난다는 근거다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "2. **대상.** 레포 안의 것, 플랫폼 기본 기능, 남이 만들어 유지하는 플러그인과 skill, 널리 쓰이는 패키지와 도구."
    line: 6
    claim: "레포의 '있는 것 먼저' 정본은 검토 대상에 레포 안 것과 플랫폼 기본 기능을 넣는다. 사용자가 이번에 고른 '바깥 플러그인 · skill' 보다 넓다. 두 범위가 어긋나므로 사용자 확인 대상이다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "4. **바깥 후보마다 보이는 정보 여섯.**"
    line: 14
    claim: "'완성도 높고 관리되는가'를 가를 재료(공식 여부·쓰이는 정도·유지 여부·안정 단계·실행 대상과 보안·라이선스, 칸마다 출처와 날짜)가 레포에 이미 정의돼 있다. 점수가 아니라 보이는 정보다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "7. **쓰는 꼴.** 그대로 들이기 · 감싸기 · 가져와 덜어 내고 얹기 · 가져와 안을 고치기 · 방식만 빌리기 · 직접 만들기."
    line: 23
    claim: "'깔아서 부를지 복사해 들일지'의 선택지가 일곱 꼴로 정의돼 있다. 라이선스가 복사를 허락하지 않으면 가져오는 꼴은 고를 수 없다. 8번 '견줄 축'에 상류 추적이 있다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| superpowers | 7.0.2 | 2026-11-29 | 알림 |"
    line: 18
    claim: "superpowers 7.0.2 가 이미 spec-distill 의 의존(알림 등급)이다. brainstorming 은 새로 들일 바깥 것이 아니라 이미 깔린 바깥 것이다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "superpowers 7.0.0 brainstorming 에 맞췄다: spec-review 의 자리는 brainstorming 이 설계문서 점검(builder check)과 그 질문을 마친 뒤"
    line: 1245
    claim: "spec-distill 은 이미 superpowers 7.0.0 brainstorming 의 흐름(설계 점검 subagent 포함)에 하류를 맞춰 두었다. intent-sync 와 brainstorming 의 겹침을 견줄 출발점이 레포에 있다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "R_AUDIT_TYPE = \"framing 기록 파일 머리의 type 이 intent-seed-audit 이 아니다"
    line: 65
    claim: "context-build 의 원자료 읽기는 기록 파일 type `intent-seed-audit` 과 두 절 이름(SECTION_NAMES = 원문 절 · 질문 전체 절, 76행)에 묶여 있다. 기록 파일 꼴을 바꾸면 이 모듈이 따라 바뀐다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "그 frontmatter 줄이 seed 를 알아보는 유일한 표지다"
    line: 5
    claim: "context-build 는 `type: intent-seed`(옛 기록은 interview-seed) frontmatter 로만 seed 를 알아본다. 본문만 오면 seed 규약이 발동하지 않는다. seed 꼴을 바꾸면 이 진입 판정과 옛 기록 호환이 함께 걸린다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "docreview_state.py"
    line: 45
    claim: "shared/docreview/scripts/docreview_state.py 등 리뷰 엔진을 reviewing-brief(20여 자리)·spec-review(20여 자리)·context-build finishing.md(6자리)도 부른다. intent-sync 에서 떼는 것과 엔진을 덜어 내는 것은 영향 범위가 다르다."
    touches: []
    decides: []
  - id: RC10
    path: "docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md"
    anchor: "### E5 — 글 수리 — 지시문 · 문서 · 템플릿"
    line: 54
    claim: "E5(브랜치 feature/issue-337-prose-repairs)는 intent-sync/SKILL.md·references/compression.md·templates/interview-audit-template.md 를 경로 예약했다. 이 브랜치 기준 docs/superpowers/specs 에 E5 설계문서가 없어 기준 커밋 시점에 머지 전으로 보인다. 원격 브랜치는 읽지 않아 지금 상태는 확정이 아니다."
    touches: []
    decides: []
  - id: RC11
    path: "plugins/spec-distill/tests/test_seed_gate_wiring.sh"
    anchor: "intent-sync/SKILL.md"
    claim: "spec-distill/tests 에서 intent-sync/SKILL.md 를 무는 파일이 25개다(test_seed_gate_wiring.sh·test_framing_review_contract.sh·test_request_framing_entry.sh·test_stage_prose_trim.sh 등). Grep 은 심볼릭 링크를 건너뛰므로 하한이다. 장치를 덜어 내면 이 락들이 깨지거나 공허해지는 철거 비용이 생긴다."
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "**질문에도 라운드에도 분량에도 상한이 없습니다.**"
    line: 213
    claim: "지금 intent-sync 는 질문·라운드·분량 상한을 일부러 두지 않는다. '답할 창이 많다'는 이 설계 선택과 바로 닿는다. 바깥 사례(spec-kit clarify 최대 5문항)와 대조할 지점이다."
    touches: []
    decides: []
  - id: RC13
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md"
    anchor: "## 5. degrade"
    line: 233
    claim: "이번 실행에서 codex 를 두 번 불렀고 둘 다 한도로 실패했다. seed 에 제목이 없어 리뷰 엔진의 앵커가 불가해져 얼림·보호 검사가 꺼지고 모든 수정이 문서 전체 범위가 됐다. 절 단위 엔진과 제목 없는 산문 seed 의 구조적 불일치, 그리고 측정 기준선의 재료다."
    touches: []
    decides: []
  - id: RC14
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 확정 표시와 «다시 검증할 것»"
    line: 74
    claim: "«(사용자 확인)» 표시는 고른 풀이가 압축 뒤 글자 그대로 남을 때만 따라간다. seed_provenance.py marks 와 리뷰 엔진의 inference_as_decision 두 겹이 그 오용을 잡는다. 말과 달라지는 것을 막는 장치들이 이 규약 하나에 매달려 있다."
    touches: []
    decides: []
```

비고
- 확인하지 못한 것: 이슈 400 본문과 E5 원격 브랜치의 지금 상태는 읽지 않았습니다. Bash 와 gh 가 없었습니다. 공식 마켓플레이스 안의 의도 끌어내기 전용 플러그인도 확인하지 못했습니다.
- 이번 조사 범위 밖: 바깥 플랫폼(Kiro, BMAD 등)과 커뮤니티 interview skill 의 유지 상태·사용량은 이번 조사에서 재지 않았습니다. 이 둘은 landscape · open-researcher 차원의 몫으로 남깁니다.

### 조사 2 — orchestrator · R1 · 묶음 2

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
- [직접 확인 · gh] 이슈 400 「spec-distill: skill 의 셸 줄을 글로 걷어낼지 — 의도 맞추기부터」 — 열림 · 댓글 0 · 마지막 변경 2026-12-05 (확인 2026-12-07)
- [직접 확인 · gh] 이슈 337 「앞단 로드맵 끝의 후속 수리」 — 열림. 2026-11-29 댓글 「넘김 — 새 일로 시작한다」. 같은 후속의 PR #395(feature/issue-337-test-locks)는 2026-12-05 머지 (확인 2026-12-07)
- [직접 확인 · gh] 열린 PR 넷 — #397 feature/structured-text-guideline(화면 글 지침) · #396 feature/merge-prep-worker · #391 feature/choice-description-cleanup(박아 둔 선택지 설명과 추천 표시 걷기) · #374 feature/remote-session-spawn (확인 2026-12-07). #397 · #391 이 intent-sync/SKILL.md 에 닿는지는 확인하지 않았다
- [직접 확인 · 이 환경] 깔린 바깥 플러그인: superpowers 7.0.2 · mattpocock-skills 1.3.1(2026-11-15 설치) · feature-dev 1.0.1 (~/.claude/plugins/installed_plugins.json)
- [직접 확인 · 이 환경] 깔린 판의 본문 길이: mattpocock-skills 1.3.1 `grilling` 30줄 · `grill-me` 7줄(grilling 을 부르는 한 줄) · `handoff` 16줄 — 셋 다 스크립트 없음. superpowers 7.0.2 `brainstorming` SKILL.md 316줄. intent-sync SKILL.md 1,354줄 · scripts 의 seed · docreview 파일 합 7,842줄
- [직접 확인 · 이 환경] `grilling` 1.3.1 의 방식: 결정을 설계 나무로 보고, 앞선 결정이 정해져 지금 물을 수 있는 질문(frontier) 전부를 한 라운드에 번호 붙여 묻고 질문마다 추천 답을 단다. 「yes 가 추천 답을 받는 것이 되게」 묻는다. 사실 찾기는 사용자가 아니라 하위 agent 몫이고, 조사가 도는 동안 그 조사에 기대지 않는 질문은 먼저 묻는다. 산출물 파일은 없다
- [직접 확인 · 이 환경] `handoff` 1.3.1 의 방식: 대화를 요약한 넘김 문서를 OS 임시 폴더에 쓴다. 이미 다른 산출물(spec · 계획 · 이슈 · 커밋)에 있는 내용은 복사하지 않고 경로 · URL 로 가리킨다. 다음 agent 가 부를 skill 을 적는다. 비밀값은 가린다

### 조사 3 — open-researcher · R1 · 묶음 1

~~~~
## 조사 결과 — 주문 A(Claude Code 플랫폼 기본 기능, 2026-12-07 기준)

주의할 점 다섯 가지:
- `<open_decisions>` 가 비어 있어서 모든 항목의 `decides` 를 빈 배열로 두었다. 받은 전제(P<n>)도 없어서 `touches` 도 비워 두었다.
- changelog 는 2.1.326–2.1.337(약 2026-11 하순–12-04)만 읽었다. 원문이 약 155만 자라 그보다 앞 판은 읽지 않았다.
- 두 출처가 서로 맞서는 자리가 있어 둘 다 실었다. 레포의 `dependencies.md` 는 세션 기록 칸에 기대고 있고, 공식 문서는 그 형식이 internal 이라고 한다.
- 실험 딱지는 확인한 범위에서 셋이 보였다. 「skills from MCP servers (beta)」, `claude agents` 「still a research preview」, subagent frontmatter 의 `experimental` 칸(이름만 확인했고 뜻은 확인하지 못했다)이다.
- 나머지 웹 주장은 모두 code.claude.com · platform.claude.com · anthropics 공식 저장소에서 읽은 1차 자료다(확인한 날 2026-12-07). 2차 자료는 RC 주장이 아닌 마지막 항목 하나뿐이다.

```yaml
evidence:
  # ── 1. 판 번호 · 최근 변경 ──
  - url: "https://code.claude.com/docs/en/changelog"
    supports: current
    claim: "최신 판은 2.1.337(2026-12-04)이다. 그 앞은 2.1.336(12-03) · 2.1.335(12-03) · 2.1.334(12-01). 2.1.337 에 「Run in background」(실행 중인 skill 을 배경으로 돌리기)가 생겼고 frontmatter 의 `background: false` 로 대화에 남길 수 있다. 2.1.335 에 `Interrupt` 훅 이벤트가 생겼다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332 (plugins/spec-distill/dependencies.md 표의 claude-code 행, 잰 날 2026-11-30, 강도 '기록')", latest: "2.1.337 (2026-12-04)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "2.1.332 에서 두 가지가 생겼다. 하나는 `PreSkillShellCommand` 훅 이벤트로, skill 이 로드될 때 그 안의 인라인 셸 명령을 막을 수 있다. 다른 하나는 'skills from MCP servers (beta)' 다. 2.1.330 에는 「Changed skills that Claude runs with a `model` setting, other than `context: fork` skills」 가 있다. 2.1.326 에서는 질문의 note 입력 · 다시 고친 답 관련 버그를 고쳤다. 읽은 범위(2.1.326–2.1.337)에 AskUserQuestion 스펙 변경 줄은 없다. 2.1.333 에 AskUserQuestion render props 에 `tool_use_id` 가 들어갔다는 줄과, 질문에 답한 뒤 Claude 가 더 묻던 버그를 고쳤다는 줄이 있을 뿐이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "몇 달 범위의 변경 이력은 다 확인하지 못했다. 이 조사는 2.1.326 부터 위만 읽었다. 그 앞(대략 2026-11 중순 이전)의 skill · 질문 도구 · 훅 변경은 이 조사에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── 2. AskUserQuestion ──
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: current
    claim: "한도: 「each AskUserQuestion call supports 1-4 questions with 2-4 options each」. 질문마다 `question` · `header`(「max 12 characters」) · `options`(label · description, TS 에서는 preview 를 선택으로 실을 수 있음) · `multiSelect` 칸이 있다. 답은 질문 글을 키로, 고른 label 을 값으로 하는 `answers` 객체로 온다. 응답 형식에 `response` 칸도 있다: 「Optional freeform reply the user typed instead of answering the structured questions」. 이 칸이 차면 Claude 는 「The user responded: …」 를 받는다. 한계: 「AskUserQuestion is not currently available in subagents spawned via the Agent tool」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/typescript"
    supports: current
    claim: "출력 타입 `AskUserQuestionOutput` 의 칸은 `answers`, `response?`, `annotations?`, `afkTimeoutMs?` 다. `annotations` 는 질문마다 `{ preview?, notes?, unanswered?: \"skipped\" | \"replied_in_chat\" | \"dismissed\" }` 를 담는다. 입력 타입에도 `annotations?: Record<string,{preview?, notes?}>` 와 `metadata?: {source?}` 가 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: current
    claim: "대화형 Claude Code 에서는 「Answer by picking an option, or type your own text through the `Other` row or the notes field」. 질문은 기본으로 답할 때까지 열려 있다. `askUserQuestionTimeout`(60s/5m/10m)을 설정하면 시간이 지나 자동으로 닫히고, 그때 「you may be away」 라고 Claude 에 알린다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: current
    claim: "preview 에 대해: 공식 문서가 「Without this setting, Claude does not generate previews」 라고 하는 것은 Agent SDK 의 `toolConfig.askUserQuestion.previewFormat` 이야기다. 대화형 터미널에서 preview 가 그려진다는 공식 문장은 이 조사에서 찾지 못했다. 간접 근거는 두 가지다. changelog 2.1.334 의 'questions with previews' 버그 수정 줄, 그리고 레포 기록(2.1.332 터미널 실측)이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── 3. skill frontmatter · 본문 기능 ──
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "frontmatter 키 전체(모두 선택, `description` 만 권장): name, description, when_to_use, argument-hint, arguments, disable-model-invocation, user-invocable, allowed-tools, disallowed-tools, model, effort, context(`fork`), agent, background(fork 전용, 기본 true), hooks, paths, shell(bash|powershell), metadata, license, compatibility(≤500자). 「Unrecognized keys are ignored without error」. description 과 when_to_use 를 합쳐 목록에서 1,536자로 자른다. Claude Code 밖(claude.ai · Skills API)에서는 name, description, license, compatibility, metadata, allowed-tools 만 받고 다른 키는 hard error 다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "셸 치환: 「The !`<command>` syntax runs shell commands before the skill content is sent to Claude. The command output replaces the placeholder.」 여러 줄은 ```! 펜스로 쓴다. 「A failed command aborts the entire skill invocation」(일부 검색 명령의 exit 1 은 예외). 정책 `disableSkillShellExecution: true` 를 켜면 각 명령이 `[shell command execution disabled by policy]` 로 바뀐다. bundled · managed skill 에는 적용되지 않는다. 치환 변수는 $ARGUMENTS · $ARGUMENTS[N] · $N · $name(arguments 로 선언) · ${CLAUDE_SESSION_ID} · ${CLAUDE_SKILL_DIR} · ${CLAUDE_PROJECT_DIR} 다. 받는 placeholder 가 없으면 인자를 'ARGUMENTS: <value>' 로 덧붙인다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: current
    claim: "`PreSkillShellCommand` 훅(matcher 는 Bash/PowerShell)은 skill 의 주입 셸 명령을 exit 2 로 막을 수 있다. 막으면 「the skill loads without its output」. `UserPromptExpansion` 훅은 사용자가 친 명령이 프롬프트로 펼쳐지기 전에 돌고, 그 펼침을 막을 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "context: fork 에 대해: 「The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own」. 「Despite the name, a skill with `context: fork` doesn't run in a fork of the current conversation」. 기본은 배경 실행이고 `background: false` 면 기다린다. 「only makes sense for skills with explicit instructions」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: current
    claim: "모든 subagent 에서 빠지는 도구 목록에 `AskUserQuestion` · `EnterPlanMode` · `Workflow` 등이 있다(tools 칸에 적어도 빠진다). 단 conversation fork 는 두 필터를 모두 건너뛰어 부모와 같은 도구를 받는다. 여기서 `context: fork` skill 안에서는 AskUserQuestion 을 쓸 수 없다고 추론되지만, 이를 직접 말하는 문장은 찾지 못했다(추론)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "길이와 수명: 「Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files.」 본문은 부르면 한 메시지로 들어와 턴이 지나도 남는다. Claude Code 는 파일을 다시 읽지 않는다. 자동 압축 때는 skill 마다 앞 5,000 토큰, 합계 25,000 토큰까지만 다시 붙인다. 그래서 「put the most important instructions near the top of SKILL.md」. 지원 파일(reference.md · scripts/)은 필요할 때 읽고, 스크립트는 「executed, not loaded」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 4. 공식 작성 원칙 ──
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "자유도 원칙: high freedom(글 지시)은 「Multiple approaches are valid / Decisions depend on context」 일 때 쓴다. low freedom(정해진 스크립트)은 「Operations are fragile and error-prone / Consistency is critical / A specific sequence must be followed」 일 때 쓴다. 「Prefer scripts for deterministic operations」. plan-validate-execute 패턴은 「Batch operations, destructive changes, complex validation rules, high-stakes operations」 에 권한다. 「Default assumption: Claude is already very smart」. 본문은 500줄 아래로, reference 는 SKILL.md 에서 한 단계 깊이까지만 두라고 한다. 「Create evaluations BEFORE writing extensive documentation」 · 「Write minimal instructions」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "결정론의 자리: prompt · CLAUDE.md · skill 은 non-deterministic 이다. hook · deny rule · managed setting 은 deterministic 이고, 표에 「which skills only you can start」(disable-model-invocation)도 결정론 쪽으로 올라 있다. 「If something has to happen every time, make it a hook, a deny rule, or a managed setting」. 「a hook is for a rule with *zero* exceptions」. 「if you have hooks for things that are only preferences, delete them and let Claude decide」. 「keep the enforced set small… If you ever find yourself at forty of them, most are probably preferences」. prompt · agent 훅은 결정론이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "skill 문서 Troubleshooting 에서: 「Claude skipped a rule that must hold every time: move the rule into a hook」. 판단으로 적용할 지침은 과제 전체에 걸리게 쓰라고 한다(「Run the tests after every edit」)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 5. 사용자 원문을 다시 읽는 공식 경로 ──
  - url: "https://code.claude.com/docs/en/hooks"
    supports: current
    claim: "UserPromptSubmit 훅은 `prompt` 칸에 「the submitted text」 를 받는다. 접힌 `[Pasted text #N]` 은 펼쳐진 채로 온다. 사용자가 친 `/skill args` 는 친 줄 그대로 오고, 펼쳐진 skill 본문이 아니다. UserPromptExpansion 은 `command_name` · `command_args` · `prompt`(예 '/my-plugin:example-skill arg1 arg2')를 받는다. 모든 훅이 공통으로 `transcript_path` 를 받는데, 「written asynchronously and may lag」 하니 마지막 assistant 글은 Stop 의 `last_assistant_message` 로 읽으라고 한다. 이 조사는 hooks 페이지의 0–200,000자를 읽었고 뒤 약 100,000자는 읽지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sessions"
    supports: alternative
    claim: "세션 기록의 자리는 `~/.claude/projects/<project>/<session-id>.jsonl` 로 문서화돼 있다(기본 30일 보존 · cleanupPeriodDays). 그러나 형식은 보장되지 않는다: 「The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release. To build on session data, use `/export` or the script interfaces instead.」 공식 script interface 는 넷이다. `claude -p --output-format json|stream-json`, `claude -p --resume <id>`, 훅 · status line 이 받는 `transcript_path`, Agent SDK. 갈래 도구로 `/branch` · `--fork-session` 이 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 6. 내장 기능 · 공식 플러그인 ──
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: alternative
    claim: "공식 권장 패턴: 「Ask Claude to interview you instead: …Interview me until you could write the spec, then write it to SPEC.md.」 「Claude comes back with multiple-choice questions… It keeps asking until the answers add up to a spec.」 「Once SPEC.md exists, start a fresh session to build from it」. 전용 명령 없이 프롬프트 한 줄로 하는 방식이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/commands"
    supports: current
    claim: "내장 명령 목록에 '요구 명확화 · 인터뷰' 전용 명령이나 bundled skill 은 없다(목록 검색 기준). 관련 내장 기능: `/plan [description]`(plan mode), `/goal`(조건이 맞을 때까지 여러 턴 이어 감), `/memory`, `/branch`, `/fork`(배경 세션으로 복사), `/subtask`(대화를 물려받는 forked subagent), `/clear`. `/ultraplan` 은 Removed 다. 한 메시지에 skill 을 최대 여섯 개 쌓을 수 있다(`/skill-a /skill-b …`)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permission-modes"
    supports: current
    claim: "plan mode: 「research and propose changes without making them」. 승인 선택지는 Yes(auto) / Yes, manually approve edits / No, keep planning 이다. `showClearContextOnPlanAccept` 를 켜면 「approves the plan and clears the planning context」 선택지가 맨 앞에 붙는다. plan 파일은 `~/.claude/plans/` 또는 `plansDirectory` 에 둔다. plan mode 문단은 AskUserQuestion 을 언급하지 않는다. SDK 문서는 「Clarifying questions are especially common in plan mode」 라고 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: current
    claim: "Task 도구(TaskCreate/Get/List/Update · TodoWrite)는 「available by default only on Opus 4.7, Sonnet 4.6, Haiku 4.5, and earlier models」 이다. 다른 모델에서는 `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` 로 켜야 한다. 최신 모델 세션에서는 skill 이 Task 도구가 있다고 가정할 수 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: current
    claim: "auto memory 는 「on by default in local sessions」. Claude 가 직접 쓰고, MEMORY.md 의 앞 200줄 또는 25KB 를 세션 시작에 싣는다. CLAUDE.md 는 사람이 쓰는 지시다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/commands/feature-dev.md"
    supports: alternative
    claim: "공식 feature-dev 명령(공식 마켓 claude-plugins-official, Anthropic 이 직접 유지)은 128줄 · 약 850–900단어다. 스크립트도 `!` 셸 주입도 없고 동적 요소는 `$ARGUMENTS` 하나다. AskUserQuestion 을 이름으로 부르지 않고 평문 대화로 묻는다. TodoWrite 와 agent 셋(code-explorer · code-architect · code-reviewer)을 쓴다. Phase 3: 「## Phase 3: Clarifying Questions」 · 「**CRITICAL**: This is one of the most important phases. DO NOT SKIP.」 · 「If the user says \"whatever you think is best\", provide your recommendation and get explicit confirmation.」 Phase 1 은 문제 · 기능 · 제약을 묻고 이해한 것을 확인받는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/anthropic-marketplaces"
    supports: current
    claim: "`anthropics/claude-code` 안의 `claude-code-plugins` 마켓은 deprecated 다. 공식은 `claude-plugins-official` 이고, 첫 대화형 세션에서 자동으로 더해진다. Anthropic 이 유지하는 예로 commit-commands · code-review · feature-dev 가 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 7. 다음 skill 로 넘기기 ──
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: current
    claim: "Skill 도구로 skill 을 부를 수 있다. subagent 도 Skill 도구로 project · user · plugin skill 을 찾아 부를 수 있고, `skills` 칸은 미리 싣는 것만 정한다. `disable-model-invocation: true` 인 skill 은 preload 할 수 없다. skills 문서의 호출 제어 표에 따르면 `disable-model-invocation: true` skill 은 「Claude can invoke: Not on its own」 이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "한 skill 이 끝나며 다음 skill 을 부르는 공식 메커니즘(SKILL.md 안의 체인 선언 등)은 문서에서 찾지 못했다. 문서에 있는 것은 셋이다. 모델이 Skill 도구를 부르는 것, 사용자가 한 메시지에 skill 을 쌓는 것(최대 6), 새 세션으로 넘기는 것(best-practices 의 「start a fresh session」, `/clear`, `/branch`, `/fork`). 같은 턴에 Skill 도구로 잇는 것의 공식 한계는 문서에서 확인하지 못했다. 다만 이것과 맞물리는 문장이 있다: 부른 skill 의 본문은 대화에 남고 압축 때 앞 5,000 토큰만 다시 붙는다(위 항목)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://www.mindstudio.ai/blog/claude-code-skill-collaboration-pattern"
    supports: current
    claim: "[2차] skill 끼리 직접 부르지 않는다. Claude 가 조정자가 되어 각 skill 의 출력을 읽고 다음 skill 을 고른다는 설명이다. 검색 요약으로만 읽었고 본문은 열지 않았다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |"
    line: 20
    claim: "레포가 기록한 Claude Code 판은 2.1.332(잰 날 2026-11-30)다. 강도가 '기록' 이라 판이 낮아도 멈추거나 알리지 않는다. 최신 upstream 2.1.337 보다 다섯 판 낮다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록 — 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다.」"
    line: 26
    claim: "team 형식 로드맵의 사람 줄은 세션 기록 JSONL 의 칸들(isSidechain · sourceToolAssistantUUID · toolUseResult · permissionDecision · entrypoint · timestamp)에 기댄다. 확인한 판은 2.1.296–2.1.327 이다. 공식 sessions 문서의 「The entry format is internal to Claude Code and changes between versions」 와 맞서는 의존이다. 레포는 이 위험을 스스로 적어 두었고, 바뀌면 「확인 못 함」 으로 닫는다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "!`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" spec-distill intent-sync`"
    line: 20
    claim: "지금 intent-sync 는 본문의 `!` 셸 치환으로 사전 검사를 돌린다. 그 출력(감시줄)과 `[shell command execution disabled by policy]` 를 표로 판독한다(### 1. 감시줄 판독). 공식 기능 두 가지를 쓰는 셈이다: `!` 치환과 disableSkillShellExecution 의 대체 문자열."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "frontmatter `allowed-tools` · `metadata.cost_class` · `argument-hint`"
    line: 1
    claim: "frontmatter 에 쓰는 키는 name · description · metadata · argument-hint · allowed-tools(Bash 사전 검사 명령 하나)다. `context` · `agent` · `arguments` · `disable-model-invocation` · `when_to_use` · `effort` · `hooks` 는 쓰지 않는다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "파일 전체 줄 수 · ```bash 펜스 수"
    claim: "SKILL.md 는 1,354줄이고 ```bash 펜스가 31개다(Grep 카운트). 공식 권고 「Keep SKILL.md under 500 lines」 의 약 2.7배다. 압축 때 다시 붙는 앞 5,000 토큰 범위를 크게 넘는다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 호출 모양 — 이 파이프라인에서 여기가 정본이다"
    line: 1123
    claim: "다음 단계로 넘기는 길은 둘이다. 「이어서 컨텍스트 쌓기」 를 고르면 handoff 직전에 커밋한 뒤 같은 턴에 Skill 도구로 `spec-distill:context-build` 를 `@<seed 경로>` 인자로 부른다. 기타 칸에 「/new 후」 를 적으면 `/new` 와 다음 세션 줄 두 줄을 보이고 턴을 끝낸다. 외부 skill 로 넘길 때는 `raw_source.py locate` 펜스가 framing 기록 파일의 자리를 판결한다."
    touches: []
    decides: []

unanswered: "다섯 가지를 답하지 못했다. 첫째, 2.1.326 보다 앞(약 2026-11 중순 이전) changelog 의 skill · 질문 도구 · 훅 변경. 둘째, 대화형 터미널에서 AskUserQuestion preview 가 그려진다는 공식 문장. 셋째, `context: fork` skill 안에서 AskUserQuestion 을 쓸 수 있는지를 직접 말하는 문장. 넷째, 같은 턴 Skill 도구 연쇄 호출의 공식 한계. 다섯째, subagent frontmatter `experimental` 칸의 뜻. 문서는 hooks · sub-agents · permission-modes · typescript 를 다 읽지 못했다(각 앞 10만–20만 자까지만)."
```

### 참고 파일(레포)
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/dependencies.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/skills/intent-sync/SKILL.md

Sources:
- [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- [anthropics/claude-code CHANGELOG.md](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- [Skills](https://code.claude.com/docs/en/skills)
- [Tools reference](https://code.claude.com/docs/en/tools-reference)
- [Agent SDK — Handle approvals and user input](https://code.claude.com/docs/en/agent-sdk/user-input)
- [Agent SDK TypeScript reference](https://code.claude.com/docs/en/agent-sdk/typescript)
- [Hooks reference](https://code.claude.com/docs/en/hooks)
- [Manage sessions](https://code.claude.com/docs/en/sessions)
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Permission modes](https://code.claude.com/docs/en/permission-modes)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Commands](https://code.claude.com/docs/en/commands)
- [Memory](https://code.claude.com/docs/en/memory)
- [Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces)
- [feature-dev command (claude-plugins-official)](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/commands/feature-dev.md)
- [feature-dev plugin folder](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/feature-dev)
- [MindStudio — skill collaboration pattern (2차)](https://www.mindstudio.ai/blog/claude-code-skill-collaboration-pattern)
~~~~

### 조사 4 — orchestrator · R1 · 묶음 3

(조사 3 의 임시 RC1–RC6 을 전역 순번 RC15–RC20 으로 다시 붙였다)

- 확인 RC15 — 확인 — plugins/spec-distill/dependencies.md#| claude-code | 2.1.332 | 2026-11-30 | 기록 | — 주장과 일치(20행)
- 확인 RC16 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 주장과 일치(절 22행 · 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다」 29행). 확인한 판 범위(2.1.296–2.1.327)는 다시 재지 않았다
- 확인 RC17 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#entry_preflight.py — 주장과 일치(20행의 `!` 치환 · 11행의 allowed-tools)
- 확인 RC18 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#frontmatter — 주장과 일치(name · description · metadata · argument-hint · allowed-tools 다섯뿐)
- 확인 RC19 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#파일 전체 — 1,354줄 · `bash` 펜스 31개, 주장과 일치
- 확인 RC20 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#호출 모양 — 이 파이프라인에서 여기가 정본이다 — 주장과 일치(1123행)
- [직접 확인 · 이 세션의 도구 정의] AskUserQuestion 은 호출당 질문 1–4개 · 질문당 선택지 2–4개 · header 12자 · multiSelect · preview(단일 선택만) — 조사 3 의 웹 주장과 일치 (확인 2026-12-07)

### 조사 5 — open-researcher · R1 · 묶음 1

~~~~
주문 C 조사 결과입니다. 2026-12-07 기준이고 레포는 읽기만 했습니다.

먼저 알릴 것 다섯 가지입니다. 이번 조사에서 이름이 바뀌었거나 없어졌다고 확인된 것들입니다.
- **Cursor:** 이름이 Grok Build 로 바뀌었습니다. cursor.com/docs 주소는 docs.grok.com 으로 영구 이동(308)합니다.
- **Windsurf:** 2026-06-02 에 Devin Desktop 으로 이름이 바뀌었습니다.
- **Google Jules:** 2026-12-31 에 종료됩니다. Google 은 Antigravity 를 이어 가는 제품으로 듭니다.
- **Amp:** 2025-10 에 compaction 을 없애고 handoff 를 넣었다가, 2026-05 에 handoff 를 없애고 자동 compaction 으로 되돌렸습니다.
- **GitHub Copilot Workspace:** 2025-05-30 에 종료됐습니다.

`<open_decisions>` 가 비어 있어서 모든 항목의 `decides` 는 `[]` 입니다. 전제 목록도 받지 않아서 `touches` 도 `[]` 입니다. 주문이 웹 조사라서 레포 주장은 없습니다.

```yaml
evidence:
  # ── 1. 플랫폼별 명확화 · 산출물 · 원문 전달 ──
  - url: "https://raw.githubusercontent.com/openai/codex/main/codex-rs/collaboration-mode-templates/templates/plan.md"
    supports: both
    claim: "OpenAI Codex Plan mode 지시문 원문. 구성은 PHASE 1 환경 탐색(먼저 탐색하고 나중에 묻기) → PHASE 2 Intent chat → PHASE 3 Implementation chat. 질문은 request_user_input 도구로 한다. 질문 전에 변경 없는 탐색을 최소 한 번 하고, 환경에서 답할 수 있는 것은 묻지 않는다. '많이 묻되' 질문마다 '2–4 mutually exclusive options + a recommended default'. 답이 없으면 권장값으로 진행하고 계획에 가정으로 적는다. 산출물은 <proposed_plan> 블록 하나(3–5개 짧은 절 권장). 계획은 'decision complete'(구현자가 따로 정할 것이 없음)여야 하고 'handed to another engineer or agent' 할 수 있어야 한다. 가정 · 기본값 · 테스트 시나리오를 담는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://community.openai.com/t/feature-request-allow-request-user-input-in-default-mode/1395392"
    supports: both
    claim: "Codex 의 request_user_input(질문 창)은 Plan mode 에서만 쓸 수 있다. 미러 커밋 기록상 handler 가 allowlist 로 Plan · PairProgramming 외 모드의 호출을 거부한다 — 지시문만이 아니라 코드로도 막는다. Default mode 에서 켜는 실험 플래그(default_mode_request_user_input)가 있다는 사용자 보고가 있다. Plan mode 는 사용자만 켤 수 있고 skill 은 못 켠다는 보고도 있다. 모두 공식 문서가 아니라 포럼 · 미러 근거다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/openai/codex/discussions/7355"
    supports: both
    claim: "Codex maintainer 의 2025-11-27 글: 하드 모드 전환보다 유연성 쪽으로 기울어 있다('leaning toward a solution that avoids a hard modal switch'). 프롬프트에 'Create a plan/spec' 을 넣으면 AGENTS.md 지시로 계획 · 스펙이 나오는 방식을 예로 들었다. 토론은 아직 열려 있다. 그 뒤 Plan mode(/plan)가 생겼다는 것은 2차 블로그들로만 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://developers.openai.com/cookbook/articles/codex_exec_plans"
    supports: alternative
    claim: "OpenAI cookbook 의 PLANS.md(ExecPlan) 방식. 계획 파일이 'fully self-contained' 여야 하고, 'restart from only the ExecPlan and no other work' 할 수 있어야 한다. 읽는 쪽을 레포 초보로 가정한다. Progress · Surprises & Discoveries · Decision Log · Outcomes & Retrospective 네 절을 살아 있는 문서로 계속 갱신한다. 넘김을 대화가 아니라 파일 하나로 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/codex/cli.md"
    supports: both
    claim: "옛 Codex 문서 주소(developers.openai.com/codex/...)가 learn.chatgpt.com 으로 영구 이동(308)한다. 새 CLI 문서 페이지에는 plan mode · request_user_input · compaction 설명이 보이지 않았다. 그래서 Codex 의 명확화 동작은 공식 문서보다 레포의 지시문 원문과 2차 자료로 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.grok.com/build/agents-window/agent/plan-mode"
    supports: both
    claim: "Cursor(지금 이름 Grok Build) Plan Mode: 'Agent asks clarifying questions to understand your requirements'. 질문 꼴(선택지 여부)은 문서에 없다. 포럼에서는 객관식으로 뜬다는 보고가 있다. 계획은 markdown 이고 기본은 홈 디렉터리에 저장된다. 'Save to workspace' 로 워크스페이스에 옮긴다. 채팅이나 markdown 으로 편집한 뒤 'Click to build the plan'. 결과가 어긋나면 후속 프롬프트를 이어 가기보다 되돌리고 계획을 고쳐 다시 돌리라고 권한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://thenewstack.io/spacex-cursor-grok-build/"
    supports: both
    claim: "Cursor 데스크톱 앱이 2026-11-30 Grok Build 로 이름을 바꿨다. 인수 완료는 cursor.com/blog/joining-spacex 에 2026-08-14 로 나온다. cursor.com/docs/agent/plan-mode 는 docs.grok.com 으로 308 이동하는 것을 직접 확인했다. 개명 날짜와 세부는 2차 보도라 공식 발표문 대조가 필요하다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://forum.cursor.com/t/option-to-turn-off-plan-and-question-mode/168110"
    supports: both
    claim: "2026-08 사용자 글: Plan Mode 와 질문 창(AskQuestion)을 끌 설정이 없다. 질문 창이 '필요 없을 때도 자주' 뜨고, 채팅으로 친 답이 순서가 어긋나 처리된다. 답한 사람(kevinn, 직원 여부 미확인)은 끌 설정이 없다고 했다. 우회로 rule 한 줄을 권하면서 그것은 'a recommendation to the agent, not a hard off switch' 라고 밝혔다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://kiro.dev/docs/specs/feature-specs/requirements-first/"
    supports: both
    claim: "AWS Kiro Requirements-First 흐름: 프롬프트로 requirements.md(사용자 스토리 + EARS 꼴 'WHEN … THE SYSTEM SHALL …' 수용 기준)를 만든다. 사용자가 확인하면 design.md, 그다음 tasks.md 순서다. 단계마다 사용자 검토 지점이 있다. 이 페이지는 생성 전에 명확화 질문을 하는지 말하지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://kiro.dev/docs/specs/quick-spec/"
    supports: both
    claim: "Kiro Quick Spec(페이지 갱신 2026-08-04): 'a set of clarifying questions up front'(범위 · 제약 · 엣지 케이스 등)를 먼저 묻고, requirements.md · design.md · tasks.md 를 'no approval gates between phases' 로 한 번에 만든다. 질문 수와 꼴은 문서에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://kiro.dev/blog/faster-smarter-specs/"
    supports: both
    claim: "Kiro 공식 블로그(2026-05-12): 단계마다 승인하는 흐름이 'can feel like more process than the problem requires' 여서 quick plan 을 냈다. 질문을 먼저 하면 구현 시간과 토큰을 아낀다고 쓴다. 나중에 고치면 바뀐 층만 다시 만든다(tasks 만 / design+tasks / 전체). 질문 수는 충돌이 있다 — 검색 요약은 '2–4 targeted questions' 라고 했으나 내가 직접 읽은 본문에서는 수를 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://kiro.dev/docs/specs/analyze-requirements/"
    supports: both
    claim: "Kiro Analyze Requirements: requirements 전체를 함께 보고 모순 · 모호 · 빈틈을 찾는다. 질문은 준비되는 대로 채팅에 뜬다. 질문마다 관련 요구 · 쉬운 말 설명 · 'suggested fixes you can select' 를 싣는다. 사용자는 직접 답을 치거나 질문을 버릴 수 있다. 답하면 requirements.md 가 바로 고쳐진다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md"
    supports: both
    claim: "GitHub Spec Kit /speckit.clarify 원문: 'Maximum of 5 total questions across the whole session', 'Present EXACTLY ONE question at a time', 뒤에 올 질문은 미리 보여 주지 않는다. 객관식은 '2–5 distinct, mutually exclusive options', 자유 답은 '<=5 words'. 권장 선택지를 맨 앞에 근거와 함께 둔다. 후보가 5개를 넘으면 Impact×Uncertainty 로 고른다. 멈추는 조건은 중요한 모호함이 다 풀림 · 사용자의 'done/no more' · 5개 도달. 답은 spec 의 '## Clarifications / ### Session YYYY-MM-DD' 아래 'Q: … → A: …' 로 적고 해당 절에도 반영한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md"
    supports: both
    claim: "Spec Kit /speckit.specify 는 clarify 와 반대로 묶어 묻는다: [NEEDS CLARIFICATION] 표시는 'Maximum 3' 이고, 'Present all questions together before waiting for responses'. 질문은 Option/Answer/Implications 표에 Custom 행을 더한 꼴이다. 나머지 빈칸은 맥락 · 업계 관례로 합리적 기본값을 채우고 Assumptions 절에 적는다. 한 제품 안에 묶어 묻기(최대 3)와 하나씩 묻기(최대 5)가 함께 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md"
    supports: both
    claim: "Spec Kit spec 템플릿 머리에 '**Input**: User description: \"$ARGUMENTS\"' 줄이 있다. 사용자 원문 요청을 spec 파일 머리에 싣는 자리다. 단 specify 명령 본문은 '원문을 그대로 보존하라'고 따로 말하지 않는다. 그래서 실제로 원문이 글자 그대로 남는지는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.visualstudio.com/docs/agents/run/planning"
    supports: both
    claim: "VS Code / GitHub Copilot plan agent(페이지 날짜 2026-12-02): 조사하면서 명확화 질문을 하고 사용자는 채팅으로 답한다. 질문 꼴은 문서에 없다. Local harness 는 계획을 세션 메모리 /memories/session/plan.md 에 둔다('not as a project file'). Copilot harness 의 검토 카드에는 Implement Plan / Approve Plan Only / Implement with Autopilot / Reject 가 있다. 다른 세션으로 넘길 때는 저장한 계획을 붙이며, 이는 'shares the plan rather than transferring the entire conversation'. Local harness 는 2027-02 제거 예정이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-gb/training/modules/github-copilot-code-agent/3-assign-track-troubleshoot-copilot-code-agent-tasks"
    supports: both
    claim: "Copilot cloud(coding) agent 는 이슈를 배정받아 PR 을 낸다. Microsoft Learn 교육 모듈은 배정 뒤 이슈에 단 댓글을 agent 가 보지 못하니 PR 댓글로 정보를 더하라고 한다. agent 가 이슈의 어느 부분을 읽는지 정한 docs.github.com 문장은 찾지 못했다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://githubnext.com/projects/copilot-workspace"
    supports: both
    claim: "GitHub Copilot Workspace(사양 → 계획 → 구현 단계식)의 technical preview 는 2025-05-30 에 종료됐다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://jules.google/docs/changelog"
    supports: both
    claim: "Google Jules 변경 기록: 2025-08-08 Interactive Plan('read your codebase, ask clarifying questions, and work with you to refine the plan'). 2026-01-26 사람 개입 없이 자동 승인되는 계획을 다른 agent(Planning Critic)가 검토. 2026-10-29 'Jules will wind down on December 31, 2026' — 세션은 2026-11-11 까지, 그 뒤 연말까지 읽기 전용. 그 경험을 Google Antigravity 등에 반영한다고 밝힌다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://jules.google/docs/review-plan/"
    supports: both
    claim: "Jules 계획 검토: 단계별로 펼쳐 읽고, 채팅으로 피드백하거나 'approve plan' 을 누른다. 사용자가 자리를 비우면 'Jules will eventually auto-approve the plan, which is set on a timer'."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.antigravity.google/docs/implementation-plan"
    supports: both
    claim: "Google Antigravity: 구현 계획 artifact 를 바꾸기 전에 늘 검토받는다(artifact 검토 정책과 무관). 사용자는 계획 글의 구절에 댓글을 달고, 댓글은 다음 메시지에 붙어 간다. Proceed 를 누르면 계획대로 진행하거나, 댓글을 반영해 계획을 고친 뒤 다시 검토를 청한다. /plan 으로 언제든 계획을 만든다. 명확화 질문을 하는지는 이 페이지에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform/"
    supports: both
    claim: "Antigravity 발표(2025-11-20): agent 가 task list · implementation plan · walkthrough 같은 Artifacts 를 낸다. 사용자가 Artifact 에 댓글을 달면 agent 가 'without stopping its execution flow' 반영한다 — 멈추고 묻는 대신 비동기로 피드백을 받는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.devin.ai/work-with-devin/interactive-planning"
    supports: both
    claim: "Devin Interactive Planning: 세션 시작 때 관련 파일 · 초기 발견 · 구현 질문을 내놓는다. 기본으로 30초 피드백을 기다린 뒤 계획대로 자동 진행한다(Settings > Customization 에서 바꿈). 페이지 직접 fetch 는 실패했고, 검색 결과의 문서 인용으로만 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://cognition.com/blog/devin-2-1"
    supports: both
    claim: "Devin 2.1(2025-05-15): 자동 진행 여부 설정을 deprecate 할 예정. Devin 이 자기 확신도를 알고, 확신이 낮으면 사용자 승인을 기다리며 확신을 올리려고 명확화 질문을 한다. 위 문서의 '30초 자동 진행'과 충돌한다 — 어느 쪽이 지금 동작인지는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.devin.ai/desktop/cascade/modes.md"
    supports: both
    claim: "Devin Desktop(옛 Windsurf) Plan mode: 'Ask clarifying questions to ensure the plan aligns with your goals'. 계획 markdown 파일은 레포 밖 ~/.devin/plans/ 에 있고 세션 동안 유지된다. 'Implement' 를 누르면 Code mode 로 바뀐다. 계획 파일을 멘션해 'fresh context' 로 구현을 이어 갈 수 있다 — 대화 대신 계획 파일로 넘긴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://devin.ai/blog/windsurf-is-now-devin-desktop"
    supports: both
    claim: "Windsurf 의 새 이름이 Devin Desktop(2026-06-02)이다. Cascade 종료일(2026-07-01) 등 세부는 2차 블로그 근거다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.cline.bot/features/deep-planning"
    supports: both
    claim: "Cline /deep-planning 네 단계: Silent Investigation → Discussion('Targeted questions about requirements and approach') → implementation_plan.md 생성 → 새 task 를 만들어 구현. 질문 수 · 꼴과 새 task 로 넘기는 내용은 페이지에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.cline.bot/exploring-clines-tools/new-task-tool"
    supports: both
    claim: "현재 Cline 런타임(ClineCore) 기본 도구 목록은 read_files · search_codebase · run_commands · fetch_web_content · apply_patch · editor · skills · ask_question · submit_and_exit 이고 new_task 는 없다. 일부 옛 문서는 legacy 이름을 쓴다고 밝힌다. 옛 문서의 /newtask(넘길 맥락을 보여 주고 사용자가 고친 뒤 새 task 시작)와 ask_followup_question(선택지 목록)은 지금 판에서 이름이 바뀌었거나 없어졌을 수 있다. 공식 slash-commands 페이지는 404 였다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://roocodeinc.github.io/Roo-Code/features/boomerang-tasks"
    supports: alternative
    claim: "Roo Code Orchestrator(Boomerang, 페이지 갱신 2026-05-15): 하위 task 는 'does not automatically inherit the parent's context'. 정보는 new_task 의 message 파라미터로만 내려간다. 돌아올 때는 attempt_completion 의 result 요약만 오른다('only this summary returns to the parent'). orchestrator 의 도구를 제한하는 이유는 'context poisoning' 방지다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://zed.dev/docs/ai/agent-panel"
    supports: both
    claim: "Zed Agent Panel 에서는 읽기 전용 'Ask' 프로필(Write · Ask · Minimal) 외에 전용 plan mode 나 명확화 질문 기능을 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── 2. 요약 넘김에서 뜻이 바뀌는 문제 · 방식별 쓰는 곳과 대가 ──
  - url: "https://ampcode.com/news/handoff"
    supports: alternative
    claim: "Amp(2025-10-23)는 compaction 을 없애고 Handoff 를 넣었다. 이유는 compaction 이 'lossy' 이고 길게 늘어진 스레드와 요약 위 요약을 부추긴다는 것. Handoff 는 새 스레드의 목표를 받아, 요약 대신 다음 일에 필요한 것을 뽑아 시작 프롬프트와 관련 파일 목록을 만든다. 그 프롬프트는 새 스레드에 초안으로 떠서 사용자가 고친 뒤 보낸다 — 사람이 넘김 글을 확인하는 방식이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://ampcode.com/news/neo"
    supports: current
    claim: "Amp 'Amp, Rebuilt'(2026-05-06): 'So handoff is out. Compaction is in.' 이유는 'Today's leading frontier models are great at handling compaction' 이고, 작게 이어진 스레드 여럿이 만드는 복잡도가 handoff 의 남은 쓸모보다 크다는 것. compaction 은 컨텍스트 창이 90% 차면 자동으로 돈다. 다른 스레드를 참조하면 Amp 가 읽어 필요한 것을 뽑는다 — 원문을 가리키는 포인터는 남겼다. 같은 회사가 반년 만에 방향을 뒤집었다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://ampcode.com/guides/context-management"
    supports: alternative
    claim: "Amp 컨텍스트 관리 가이드(2025-11 작성, 지금은 'Archived'): 스레드 URL · ID 를 멘션하면 agent 가 read_thread 도구로 그 스레드 원문에서 필요한 것을 뽑는다 — 요약 대신 원문 포인터를 넘기는 방식."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
    supports: both
    claim: "Anthropic(2025-09-29): compaction 은 구조 결정 · 미해결 버그 · 구현 세부를 남기고 중복 도구 출력을 버린다. 대가로 'overly aggressive compaction can result in the loss of subtle but critical context' — 먼저 recall 을 최대로 잡고 나중에 precision 을 다듬으라고 권한다. 다른 방식 셋도 함께 제시한다. 구조화된 노트(컨텍스트 밖 메모리에 기록) · 하위 agent 는 수만 토큰을 탐색해도 '1,000–2,000 tokens' 요약만 반환 · 데이터를 미리 싣지 않고 파일 경로 · 링크 같은 'lightweight identifiers' 만 들고 있다가 필요할 때 읽기(포인터 방식)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/multi-agent-research-system"
    supports: both
    claim: "Anthropic(2025-06-13): lead agent 는 잘림에 대비해 계획을 Memory 에 저장한다. 하위 agent 는 결과를 외부 저장소에 쓰고 가벼운 참조만 넘겨 coordinator 를 거치는 전달 손실을 줄인다. 'Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information.' 비용: 'multi-agent systems use about 15× more tokens than chats'."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://cognition.com/blog/dont-build-multi-agents"
    supports: alternative
    claim: "Cognition(2025-06-12) 원칙 1: 'Share context, and share full agent traces, not just individual messages'. 원칙 2: 'Actions carry implicit decisions, and conflicting decisions carry bad results'. Flappy Bird 예: 하위 agent 가 과제를 달리 해석해 Mario 풍 배경을 만들었다. 긴 작업에는 과거 행동 · 대화를 핵심 사건 · 결정으로 압축하는 별도 LLM 을 제안하면서도, 제대로 하기 어렵고 작은 모델을 fine-tune 할 수도 있다고 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://openai.github.io/openai-agents-python/handoffs/"
    supports: both
    claim: "OpenAI Agents SDK handoff: 기본은 받는 agent 가 'entire previous conversation history' 를 본다(원문을 그대로 넘김). input_filter 로 거를 수 있다. nest_handoff_history 는 이전 대화를 <CONVERSATION HISTORY> 요약 묶음으로 접는데, 'opt-in beta and is disabled by default while we stabilize it'. handoff_history_mapper 로 넘길 입력을 직접 정할 수도 있다. remove_all_tools 는 일반 메시지나 요약에 옮겨 적힌 도구 내용은 지우지 못한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/"
    supports: both
    claim: "Google ADK(2025-12-04): 넘김 방식 두 가지. Agents as Tools — 받는 쪽은 집중된 지시와 필요한 artifact 만 받고 이력은 없다. Agent Transfer — 통제권을 넘기고 대화를 이어 간다. include_contents='none' 이면 이전 이력 없이 새 프롬프트만 받는다. 넘길 때 다른 agent 의 assistant 메시지를 서술 맥락으로 바꿔 싣는다(narrative casting). 큰 데이터는 artifact 저장소에 두고 프롬프트에는 handle 만 싣는다. compaction 은 오래된 사건을 LLM 이 요약해 새 사건으로 다시 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs"
    supports: both
    claim: "LangChain 문서: 넘길 것을 명시적으로 정해야 한다. 하위 agent 의 전체 대화를 넘기면 받는 쪽이 무관한 내부 추론에 헷갈리고 토큰 비용이 오른다. 그래서 요약을 권한다. Subagents 는 기본이 격리이고 감독자는 최종 메시지만 받는다 — 하위 agent 가 결과를 최종 메시지에 안 넣으면 사라지는 실패가 문서에 적혀 있다. Deep Agents 의 fork 모드는 부모의 전체 이력을 넘기고, 격리 모드가 기본이다. 출처: 검색 결과 요약(본문 직접 fetch 안 함)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://platform.claude.com/docs/en/build-with-claude/compaction"
    supports: both
    claim: "Anthropic API compaction 개요: 오래된 대화를 서버가 쓴 요약으로 바꾼다. 'Compaction that keeps recent turns' 로 최근 턴을 'word for word' 남기고 오래된 턴만 요약할 수 있다(요약과 원문을 함께 넘기는 꼴). 기본 요약이 뒤 턴에 필요한 것을 빠뜨리면 자기 요약 프롬프트로 바꿀 수 있다. 문서가 이유로 'response quality degrades as a conversation grows' 를 든다. beta 헤더는 compact-2026-09-04."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "해당 없음(레포 의존성 아님)", latest: "beta compact-2026-09-04"}
    certainty: confirmed
  - url: "https://developers.openai.com/api/docs/guides/compaction.md"
    supports: both
    claim: "OpenAI Responses API compaction: 압축된 창에 'encrypted compaction item' 이 들어가고 이는 'opaque and not intended to be human-interpretable'. 이전 창의 일부 항목을 남길 수 있다. 사람이 요약을 읽고 확인할 수 없는 꼴이다. '이전 user 메시지는 글자 그대로 남는다'는 말은 커뮤니티 글에만 있고 공식 문서에서는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://arxiv.org/html/2505.06120"
    supports: both
    claim: "Laban 외 'LLMs Get Lost in Multi-Turn Conversation'(2025-05): 정보를 여러 턴에 나눠 주면 평균 39% 떨어진다. 이른 턴에 가정하고 성급히 답을 내놓은 뒤 회복하지 못한다. 같은 정보를 한 지시로 합친 CONCAT 은 한 번에 다 준 경우와 거의 같다 — 나눠 준 탓에 정보가 사라져서 떨어진 것이 아니다. 매 턴 앞 정보를 되풀이하는 Snowball 은 하락의 15–20% 를 회복하지만 여전히 Full · Concat 에 못 미친다. 권고: 'consolidating instruction requirements into a single instruction is an effective strategy' — 모은 요구를 새 대화로 옮기라."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/html/2503.13657"
    supports: both
    claim: "Cemri 외 MAST(v3 2025-10-26, 1,642 trace): 다중 agent 실패 14종의 빈도. Loss of conversation history 2.80% · Fail to ask for clarification 6.80% · Task derailment 7.40% · Information withholding 0.85% · Ignored other agent's input 1.90% · Reasoning-action mismatch 13.2% · Disobey task specification 11.8%."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://research.trychroma.com/context-rot"
    supports: both
    claim: "Chroma 'Context Rot'(2025-07, 18개 모델): 입력이 길수록 성능이 불균일하고 불안정해진다. 단순 과제에서도 그렇다 — 원문을 다 넘기는 방식의 정확도 대가에 대한 근거. 길이와 과제 난도를 완전히 떼어 내기 어렵다는 한계를 저자가 직접 적었다. 2차 비평도 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "(참고: Claude Code 자체 문서) 원하는 것이 정해지지 않았으면 'Interview me until you could write the spec, then write it to SPEC.md' 를 권한다. Claude 는 객관식 질문으로 빈 곳을 묻는다. SPEC.md 가 생기면 'start a fresh session to build from it' — 대화가 아니라 파일로 넘기고 새 컨텍스트에서 시작한다. 같은 SPEC.md 를 나중에 리뷰 기준으로 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 3. 질문 수와 꼴 ──
  - url: "https://www.dare.uva.nl/id/2cbf36e0-24e3-4be3-bc5c-01e332c33c9c"
    supports: both
    claim: "Zou 외 'Asking Clarifying Questions: To Benefit or to Disturb Users in Web Search?'(IP&M 2023, 참가자 89명): 'always showing all CQs may be risky and low-quality CQs do disturb users'. 질 높은 질문만 보이고 나머지를 숨기면 'better gains with less effort'. 앞의 질 낮은 질문으로 떨어진 성과는 뒤의 질 높은 질문이 일부 만회한다. 확인은 초록과 검색 인용으로만 했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2502.13069"
    supports: both
    claim: "Vijayvargiya 외(v3 2026-02): 코딩 agent 는 명세가 충분한 지시와 부족한 지시를 잘 구별하지 못한다. 부족한 입력을 상호작용으로 풀면 비상호작용보다 성능이 'up to 74%' 오른다. 'failing to ask clarifying questions can lead to suboptimal outcomes'."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://design-system.service.gov.uk/patterns/question-pages/"
    supports: both
    claim: "GOV.UK Design System: 'Asking just one question per question page helps users understand what you're asking them to do' — 'one thing per page' 로 시작하라. 다만 'Sometimes it makes sense to group a number of related questions on the same page'. 예로 업무를 빠르게 반복 · 전환하는 내부 사용자를 들고, 묶을지는 사용자 조사로 정하라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  # (질문 꼴의 제품 사례 — Spec Kit clarify(하나씩 · 최대 5 · 선택지 2–5 + 권장) · specify(묶어서 · 최대 3 · 표) · Codex Plan(선택지 2–4 + 권장 · 무응답이면 권장값으로 진행) · Kiro Analyze(제안 수정 선택 + 직접 답 + 버리기) · Devin(확신 낮을 때만 묻기) · Jules · Devin(타이머 뒤 자동 승인) — 은 위 1절 항목에 있다)

  # ── 4. 글 지시 vs 스크립트 · 게이트 ──
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "(Claude Code 문서) 지시는 둘로 나뉜다. Non-deterministic — 프롬프트 · CLAUDE.md · skill 은 모델이 읽고 정하니 'there's no guarantee'. Deterministic — hook · deny rule · managed setting 은 harness 가 매번 집행한다. 'Most of the time, you want Claude to decide' — 지침마다 예외가 있고 코드를 앞에 둔 모델이 미리 쓴 규칙보다 판단을 잘한다. 집행 쪽은 반드시 일어나거나(일어나지 않아야) 할 일에만. prompt · agent hook 은 다른 모델이 정하므로 결정적이지 않다. 진짜 집행은 command 등 hook + onFailure: block."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "Anthropic Skill 작성 지침 'degrees of freedom': 과제가 얼마나 깨지기 쉽고 얼마나 다양한지에 맞춰 고른다. High freedom(글 지시)은 여러 길이 맞고 맥락에 따라 정할 때. Low freedom(정해진 스크립트)은 'fragile and error-prone' · 일관성이 결정적 · 순서를 꼭 지켜야 할 때 — '양쪽이 낭떠러지인 좁은 다리' 비유. 복잡한 흐름은 체크리스트, 품질이 결정적인 곳은 validator → 고침 → 반복 고리, plan-validate-execute(중간 계획 파일을 스크립트로 검증). 'Prefer scripts for deterministic operations'. SKILL.md 본문은 500줄 아래 권장."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/building-effective-agents"
    supports: both
    claim: "Anthropic(2024-12-19, 이후 도구가 많이 바뀌었다고 페이지가 밝힘): Workflow 는 'predefined code paths', agent 는 스스로 과정을 정한다. Workflow 는 'predictability and consistency for well-defined tasks', agent 는 유연성이 필요할 때. 'finding the simplest solution possible, and only increasing complexity when needed'. prompt chaining 의 중간 단계에 'programmatic checks'(gate)를 둘 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2507.11538"
    supports: both
    claim: "Jaroslawicz 외 IFScale(NeurIPS 2025): 지시 수가 늘수록 따르기 성능이 떨어진다. 최고 모델도 지시 500개에서 정확도 약 68%. 앞쪽 지시에 치우침이 150–200개 부근에서 가장 크다. 모델 크기 · 추론 능력에 따라 하락 꼴이 셋으로 갈린다 — 긴 절차를 글로 지시할 때의 대가에 대한 근거."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf"
    supports: both
    claim: "OpenAI 'A practical guide to building agents': agent 가 필요 없으면 결정적 방식으로 충분하다. 단일 agent 에서 시작해 점진적으로 늘리라. guardrail 은 여러 층으로 둔다. 원문 대조는 하지 않았다 — 2차 요약에 기댄 내용이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  # (운영 사례 — Cursor 포럼의 'rule 은 recommendation, not a hard off switch' · Codex 의 질문 도구를 지시문과 handler allowlist 이중으로 묶음 · Kiro 가 단계 승인 gate 를 '과한 절차'로 보고 gate 없는 Quick Spec 을 더함 · Amp 가 handoff 장치를 '복잡도'를 이유로 걷어 냄 — 은 위 항목들에 있다)
repo_claims: []
unanswered: "Kiro Quick Spec 의 질문 수(검색 요약 '2–4' 와 본문 미확인이 충돌) · Devin 의 지금 자동 진행 동작(문서 30초 vs 2.1 블로그 deprecate 예정) · Cursor(Grok Build) 질문의 공식 꼴 · Copilot cloud agent 가 이슈의 어느 부분을 읽는지 · OpenAI compaction 이 user 메시지를 글자 그대로 두는지 · Cline 현 판의 넘김 도구 · Zed 의 명확화 기능 · OpenAI 실무 가이드 PDF 원문 문장 — 1차 자료로 확정하지 못함. Laban 과 GOV.UK 외에 '하나씩 vs 묶어 묻기'를 코딩 agent 맥락에서 직접 견준 연구는 찾지 못함. 레포가 쓰는 판과 최신 판의 대조는 모든 항목이 레포 의존성이 아니라 해당 없음. 웹 페이지가 다른 URL 로 무엇을 보내라고 한 경우는 없었음(서버 리다이렉트는 GET 으로만 따라감)."
```

자리별로 정리하면 이렇습니다(우열은 가리지 않았습니다).

**1. 넘김 방식과 쓰는 곳**

| 방식 | 쓰는 곳 | 문서에 적힌 대가 · 위험 |
|---|---|---|
| 원문을 그대로 넘김 | OpenAI Agents SDK(기본값) · Cognition 의 주장 · LangChain fork 모드 | 받는 쪽이 헷갈리고 토큰이 늘어남(LangChain) · 입력이 길수록 정확도가 불안정해짐(Chroma) |
| 요약만 넘김 | Amp(2026-05 부터 자동 compaction) · Roo · ADK compaction · 하위 agent 가 1–2k 토큰 요약을 반환하는 구조 | lossy(Amp 의 2025 판단) · 미묘한 맥락이 사라짐(Anthropic) · 결과를 요약에 안 넣으면 사라짐(LangChain) |
| 요약과 원문을 함께 넘김 | Anthropic compaction 의 최근 턴 원문 유지 · Spec Kit spec 머리의 사용자 원문 자리 | 원문이 글자 그대로 남는지는 미확인 |
| 포인터만 넘김 | Amp 스레드 참조 · ADK artifact handle · Anthropic 의 lightweight identifiers · VS Code · Devin Desktop 의 계획 파일 첨부 | 문서에 정리된 대가 없음 |
| 사람이 넘김 글을 확인 | Amp handoff 초안(지금은 없앰) · Kiro 단계 승인 · Grok Build · Antigravity 계획 검토 | Jules 와 Devin 은 타이머 뒤 자동 승인을 둠 · Kiro 는 승인 gate 없는 Quick Spec 을 더함 |

**2. 질문 꼴**
- **하나씩 묻기:** Spec Kit clarify(최대 5개).
- **묶어 묻기:** Spec Kit specify(최대 3개, 표로). 한 제품 안에 두 꼴이 함께 있습니다.
- **선택지 + 권장 하나:** Spec Kit · Codex · Kiro 가 공통으로 씁니다.
- **필요할 때만 묻기:** Devin 은 확신이 낮을 때만, Codex 는 환경에서 답할 수 없는 것만 묻습니다.
- **사용자 불만:** Cursor 포럼에 질문 창이 필요 없을 때도 뜬다는 글이 있습니다.

**3. 글 지시와 스크립트 · 게이트**
- Anthropic 문서 두 편(Claude Code best practices · Skill 작성 지침)은 기본을 모델 판단에 맡기고, 반드시 지켜야 하거나 깨지기 쉬운 것만 집행 장치로 두라고 합니다.
- IFScale 연구는 지시 수가 늘수록 따르는 비율이 떨어진다는 측정 근거입니다.

참고로 Codex 는 Plan mode 지시문이 공식 문서에 없어 레포 원문(`codex-rs/collaboration-mode-templates/templates/plan.md`)으로 확인했습니다. 옛 Codex 문서 주소는 learn.chatgpt.com 으로 옮겨졌습니다.
~~~~

### 조사 6 — open-researcher · R1 · 묶음 1

~~~~
## 요약 (조사 범위 · 한계)

이 보고는 2026-12-07 하루 동안 확인한 내용입니다. 후보끼리 순위를 매기거나 하나를 고르지 않았습니다.

**확인 방법과 한계**
- 대부분은 WebFetch 로 원문을 읽었습니다. 다만 이 도구는 SKILL.md 를 글자 그대로 돌려주지 않고 요약해서 줍니다. 그래서 질문 방식 · 줄 수 같은 칸은 「1차 자료를 요약으로 받은 것」입니다.
- superpowers 7.0.2 만은 이 기계에 깔린 설치본 전문을 Read 로 직접 읽었습니다. 설치본 경로는 `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/brainstorming/SKILL.md` 이고, 317줄입니다.
- GitHub release 페이지는 날짜에 연도를 표시하지 않습니다. 연도 2026 은 페이지 꼬리말 「© 2026」, 레포 판 기록, changelog 를 보고 추정했습니다.

**열린 결정과 연결**
- `<open_decisions>` 가 비어 있어서 모든 `decides` 는 빈 배열입니다.
- 주문이 「닿는 결정」으로 든 넷(무엇을 조합할지 · 깔지 복사할지 · 관리 여부를 무엇으로 가릴지 · 무엇을 남길지)은 각 claim 의 본문으로 대신 표시했습니다.

**확인 못 한 것 (`unanswered` 에도 적음)**
- 열린 이슈에 대한 응답 속도는 어느 후보도 재지 못했습니다.
- release 페이지가 빈 레포가 여럿입니다: mattpocock/skills, agent-os, Q00/ouroboros, gotalab/cc-sdd. superpowers 의 마지막 commit 날짜도 보지 못했습니다.

```yaml
evidence:
  # ───────── 공통: 가져다 쓰는 공식 길 (Claude Code) ─────────
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: both
    claim: "plugin.json 에 `dependencies` 칸이 공식으로 있다. 「Plugins that must be enabled for this one to work」 이고, 항목은 \"name\" · \"name@marketplace\" · {name, marketplace, version} 꼴이다. 모든 구성요소는 플러그인 이름 아래 namespace 가 붙는다(예: `deploy-tools:reviewer`). 그래서 다른 플러그인의 skill 은 `<plugin>:<skill>` 이름으로 불린다. `engines`(v2.1.323+) · `network`(v2.1.328+) 칸도 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포 dependencies.md 의 claude-code 기록 판 2.1.332", latest: "문서 기준(판 번호 표기 없음)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: both
    claim: "의존은 semver 범위(^2.0, ~2.1.0)를 지원한다. 범위는 의존 플러그인 레포의 git 태그 `<plugin-name>--v<version>` 으로 풀린다. 다른 마켓의 플러그인에 의존하려면 루트 marketplace.json 에 `allowCrossMarketplaceDependenciesOn` allowlist 가 필요하다. 없으면 plugin.json 에 선언한 경우 설치는 끝나지만 의존이 깔리지 않고, 의존하는 쪽 플러그인이 로드되지 않는다. 사용자가 같은 scope 에 이미 깔아 켠 의존은 allowlist 검사를 받지 않는다. 의존이 꺼지면 의존하는 쪽도 꺼진다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-plugins-official"
    supports: both
    claim: "claude-plugins-official 의 성격: 「Official, Anthropic-managed directory」. /plugins 는 Anthropic 이 만들고 관리하고, /external_plugins 와 marketplace 항목의 외부 플러그인은 제3자 것이다. 고지문: 「Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change.」 제3자 제출은 claude.ai/directory/manage 로 옮겨 갔고, marketplace.json 의 제3자 항목은 단계적으로 빠질 예정이라고 적혀 있다. 레포 라이선스는 Apache-2.0 이고, 각 플러그인은 자기 LICENSE 를 따른다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json"
    supports: both
    claim: "공식 마켓이 외부 레포를 커밋 sha 로 고정해 싣는다. superpowers 는 obra/superpowers.git sha 22f0b463…, mattpocock-skills 는 mattpocock/skills.git sha 49dd158d…, feature-dev 는 ./plugins/feature-dev(내부). compound-engineering · bmad · openspec · spec-kit · gsd 항목은 이 파일에서 찾지 못했다(두 번에 나눠 읽음)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/plugins"
    supports: both
    claim: "claude.com 플러그인 디렉터리에는 652개가 실려 있다. 첫 화면 순서상 Superpowers 2번째, Feature Dev 9번째이고 둘 다 「Anthropic verified」 표시가 붙었다. 페이지는 이 표시가 무엇을 검증하는지 설명하지 않는다. 목록 화면에는 설치 수가 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://skills.sh/"
    supports: both
    claim: "skills.sh(Vercel skills 레지스트리) 누적 설치 순위. grill-me(mattpocock) 8위 1.7M, grill-with-docs 10위 1.4M, to-spec 74위 894.2K, to-questionnaire 121위 652.3K, superpowers brainstorming 203위 457.8K. 화면에 집계 기준 날짜가 없다. 요약 도구가 낸 총합 1,687,177 은 항목 숫자와 맞지 않아 믿기 어렵다. 이 숫자는 npx skills 경로 설치만 세고 Claude Code 마켓 설치는 넣지 않는다고 보지만, 확인하지 못했다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ───────── obra/superpowers — brainstorming ─────────
  - url: "https://github.com/obra/superpowers"
    supports: current
    claim: "정보 칸. ① 개인(Jesse Vincent/obra)이 만든 것이다. Anthropic 공식 마켓에 `superpowers@claude-plugins-official` 로 실려 있고 자체 마켓 obra/superpowers-marketplace 도 있다. ② GitHub star 334.2k · fork 29.9k. ③ 커밋 687개, 이슈 탭 217(열린 수인지 불명). ⑥ MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/marketplace/plugins/superpowers"
    supports: current
    claim: "claude.com 디렉터리의 superpowers 설치 수는 1,009,371 이고 「Anthropic verified」 표시가 있다(2026-12-07 화면). 검색 캐시에는 913,876 · 233,901 같은 옛 숫자도 떠 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/releases"
    supports: current
    claim: "유지 · 안정 칸. 최근 release 는 v7.0.2(03 Nov) · v7.0.1(21 Oct) · v7.0.0(10 Oct) · v6.4.2(25 Sep) · v6.4.1(19 Sep)이고 연도는 2026 으로 추정한다. v7.0.0 에서 brainstorming 을 처음부터 다시 지었다(builder-check 하위 agent, visual companion 제안). v7.0.1 · v7.0.2 에서도 질문 수와 시작 방식이 다시 바뀌었다. 블라인드 채점에서 군더더기 질문이 41 → 23 으로 줄었다. 큰 개편이 석 달 안에 세 번 있었다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2", latest: "7.0.2"}
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md"
    supports: current
    claim: "실제 하는 일. 깔린 7.0.2 설치본 전문 317줄을 직접 읽었다(같은 판).
      (질문) 「Ask one at a time.」 이유를 알기 전에는 예시 답 없는 열린 질문만 한다(「Get them describing」, 선택지는 유도하므로 금지). 이유를 안 뒤에는 선택지를 구체적으로 그려 장단과 추천을 단다. 질문은 「답이 만들 것을 바꾸고 요청 · 프로젝트가 답하지 않을 때만」 한다. 그 밖은 제안으로 말한다. 질문 횟수는 정해 두지 않았다.
      (사용자 원문) 첫 메시지에서 요청을 「in your own words」 로 되비친다. 200–300단어 덩어리로 되돌려 말하고 「what's wrong or missing」 를 묻는다.
      (뜻이 벗어나는 것을 막는 장치) 「Only what they said goes in as theirs. Anything you filled in goes in as your proposal, with your reason.」 그리고 builder check 가 있다. 새 하위 agent 가 builder-check-prompt.md 로 문서를 읽고, 그 질문을 이미 답함 / 사소 / 사용자 몫으로 나눠 사용자 몫만 한 번 묻는다. 사용자 원문을 글자 그대로 보존하는 칸은 없다.
      (산출물) docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md 를 커밋한다. 작은 일은 짧은 문서다.
      (넘김) HARD-GATE: 설계문서 승인 뒤 「invoke superpowers:writing-plans and no other skill」.
      (기댐) 본문은 글이다. visual companion 을 쓸 때만 scripts/start-server.sh · server.cjs(로컬 브라우저 서버)가 돈다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2", latest: "7.0.2"}
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/tree/main/hooks"
    supports: current
    claim: "실행 · 접촉 칸. 깔린 7.0.2 hooks/hooks.json 기준이다. SessionStart(matcher startup|clear|compact)에서 `run-hook.cmd session-start` 를 bash 로 동기 실행한다. 이 훅은 플러그인을 켜면 brainstorming 만 쓰더라도 늘 돈다. brainstorming 에 알려진 보안 문제는 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ───────── mattpocock/skills — grilling / grill-me / to-spec / wizard ─────────
  - url: "https://github.com/mattpocock/skills"
    supports: alternative
    claim: "정보 칸. ① 개인(Matt Pocock)이 만든 것이다. 공식 마켓에 `mattpocock-skills@claude-plugins-official` 로 실렸고 자동 업데이트가 기본이다. Codex · Copilot · Gemini · `npx skills add` 경로도 있다. ② GitHub star 341.7k · fork 29.0k. ④ release 가 없고 태그 없이 main 이 곧 배포다. 설치 뒤 레포마다 /setup-matt-pocock-skills 를 돌린다(이슈 트래커 · 라벨 · 문서 위치 설정). ⑥ MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills/commits/main"
    supports: alternative
    claim: "유지 칸. 마지막 commit 은 2026-12-07(b2fb441)이다. 하루에 여러 커밋이 들어간다. grilling 자체도 2026-12-04 에 고쳤다(72188b2 「grilling: stop asking questions while sub-agents explore」)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/marketplace/plugins/mattpocock-skills"
    supports: alternative
    claim: "claude.com 디렉터리의 mattpocock-skills 설치 수는 1,745 이고 「Anthropic verified」 표시가 없다. skills.sh 숫자와 차이가 커서 집계 경로가 다르다고 보지만, 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md"
    supports: alternative
    claim: "실제 하는 일(요약으로 받음).
      (질문) 설계 트리를 둔다. 전제가 풀린 질문 전부(frontier)를 「Ask the whole frontier in one round」, 번호를 매겨 한 라운드에 묶어 묻는다. 한 번에 하나가 아니다. 질문마다 추천 답을 달고, 「yes」 가 추천 답을 받아들이게 쓴다.
      (분업) 사실은 agent 가 직접 찾는다(필요하면 하위 agent). 결정은 사용자 몫이다.
      (끝) frontier 가 비고 사용자가 「shared understanding」 을 확인하기 전에는 실행하지 않는다.
      (산출물) 파일 쓰기 · 요약에 대한 언급이 없다.
      (원문) 보존 언급이 없다. 뜻 이탈 방지 장치는 끝의 공유 이해 확인 하나다.
      (기댐) 글만 있다.
      (길이) 약 40줄."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grill-me/SKILL.md"
    supports: alternative
    claim: "grill-me 는 8줄이고 `disable-model-invocation: true` 다. 본문은 Skill 도구로 \"grilling\" 을 부르라는 한 줄뿐이다. 사용자 진입점이고 실체는 grilling 이다. grill-with-docs 는 GLOSSARY.md 와 ADR 을 함께 갱신한다(README)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-spec/SKILL.md"
    supports: alternative
    claim: "to-spec 은 「no interview, just synthesis」 다. 대화와 레포 탐색으로 spec 을 써서 이슈 트래커에 `ready-for-agent` 라벨로 올린다. 파일은 남기지 않는다. 테스트 seam 만 사용자에게 확인한다. `disable-model-invocation: true`, 약 70줄. grilling 다음 단계로 넘기는 짝이다(README)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills"
    supports: alternative
    claim: "주문이 예로 든 「wizard 류」 확인. mattpocock 의 `wizard` 는 「Generate an interactive bash wizard that walks a human through steps only they can perform」(인프라 준비 · CI 비밀값 등)이다. 요구 명확화 skill 이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ───────── github/spec-kit — specify / clarify ─────────
  - url: "https://github.com/github/spec-kit"
    supports: alternative
    claim: "정보 칸. ① github 조직 레포이고 LICENSE 저작권자는 GitHub, Inc.(MIT)다. README 가 스스로 「official」 이라고 쓰는지는 확인하지 못했다. ② star 154.3k · fork 13.9k, 열린 이슈 117 · PR 161. 설치는 `uv tool install specify-cli` → `specify init`. 명령은 /speckit-constitution · -specify · -plan · -tasks · -implement · -converge 와 extension(bug · assess). Claude Code 플러그인 꼴이 아니라 CLI 가 프로젝트 안에 파일을 깐다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/github/spec-kit/releases"
    supports: alternative
    claim: "유지 칸. v1.4.8(04 Dec) · v1.4.7(02 Dec) · v1.4.6(01 Dec) · v1.4.5(25 Nov) · v1.4.4(23 Nov), 연도 2026 추정. 며칠 간격으로 release 가 나온다. 다섯 개 모두 breaking 표시가 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "v1.4.8"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md"
    supports: alternative
    claim: "실제 하는 일(clarify, 요약으로 받음).
      (질문) 전체 최대 5개, 「Present EXACTLY ONE question at a time」. 객관식은 추천 옵션과 글자 붙은 표(2–5개 + 단답 선택), 단답은 5단어 이하 제안 답이다. yes · recommended 로 추천을 받아들인다.
      (산출물) spec 파일에 `## Clarifications` / `### Session YYYY-MM-DD` 를 두고 `- Q: … → A: …` 를 한 줄씩 적는다. 답은 Functional Requirements 같은 해당 절에 녹여 쓰고, 어긋나는 옛 글은 바꾼다(원문 보존 아님).
      (기댐) check-prerequisites 스크립트(sh · ps · py)를 돌린다. `.specify/extensions.yml` 의 before_clarify · after_clarify 훅이 필수면 실행한다. 품질 체크리스트를 다시 잰다.
      (넘김) 완료 보고가 plan 을 권한다.
      (길이) 약 240줄."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md"
    supports: alternative
    claim: "specify 는 [NEEDS CLARIFICATION] 표지를 최대 3개까지만 둔다. 나머지는 추정해 Assumptions 에 적는다. 질문은 A/B/C/Custom 선택지로 묶어 한 번에 낸다. 산출물은 specs/<NNN 또는 timestamp>-<short-name>/spec.md · checklists/requirements.md · .specify/feature.json. resolve-template 스크립트를 돈다. 넘김은 frontmatter handoffs 다: clarify(send: true, 자동 전송) · plan."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md"
    supports: alternative
    claim: "spec 템플릿 머리에 `**Input**: User description: \"$ARGUMENTS\"` 줄이 있다. 사용자의 첫 요청을 글자 그대로 남기는 자리다. 이후 대화 답을 보존하는 칸은 따로 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.mintlify.com/github/spec-kit/agents/configuration"
    supports: alternative
    claim: "Claude Code 에서는 `specify init --ai claude` 가 .claude/skills/ 아래 speckit-* SKILL.md 를 만든다는 2차 문서가 있다. 같은 결과에서 --ai 에서 --integration 으로 옮겨 가는 흔적도 보인다. 현행 판의 정확한 꼴은 확인하지 못했다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ───────── bmad-code-org/BMAD-METHOD ─────────
  - url: "https://github.com/bmad-code-org/BMAD-METHOD"
    supports: alternative
    claim: "정보 칸. ① 조직(BMad Code, LLC)이 만든다. ② star 56.3k · fork 6.2k, 열린 이슈 15 · PR 3, 커밋 2,520. 설치 길은 넷: `npx bmad-method` · `npx skills add …/skills/method` · Claude Code 마켓 `/plugin marketplace add bmad-code-org/bmad-plugins` 의 bmad-core-tools · bmad-method · 헤드리스 `-t claude-code`. ⑥ MIT 이지만 「BMad and BMAD-METHOD are trademarks of BMad Code, LLC」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/bmad-code-org/BMAD-METHOD/releases"
    supports: alternative
    claim: "유지 · 안정 칸. v7.2.1(07 Dec) · v7.2.0(04 Dec) · v7.1.0(30 Nov) · v7.0.1(30 Nov) · v7.0.0(29 Nov), 연도 2026 추정. v7.0.0 은 Agent Skills 꼴로 처음부터 다시 지은 판이다. breaking 이 많다: v6 npm 설치기를 Skills CLI 래퍼로 바꿈, bmad-help → bmad, 여러 skill 개명 · 폐기, YAML → 층 TOML, epics.md → ticket tree. 개편 뒤 열흘이 안 됐다. v6.12 는 `npx bmad-method@6 install` 로 남아 있다. `uv`(Python 3.11+)가 필요하다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "v7.2.1"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/TRADEMARK.md"
    supports: alternative
    claim: "라이선스 의무. 「The MIT License applies to the software code only, not to the BMad brand identity.」 다른 이름으로 fork 해서 배포하는 것은 허용한다. BMad 이름을 제품명으로 쓰는 것, 공식 승인처럼 보이게 하는 것은 금지다. 「Works with BMad Method」 같은 사실 기술은 허용한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/bmad-code-org/BMAD-METHOD/tree/main/skills/core-tools"
    supports: alternative
    claim: "앞단 관련 skill 이 core-tools 에 있다: bmad-forge-idea · bmad-brainstorming · bmad-advanced-elicitation · bmad-facilitate · bmad-party-mode. method 쪽에는 bmad-agent-analyst(Mary) · -pm · -po 가 있다. analyst 는 약 50줄 페르소나이고, 문서 만들기는 bmad-facilitate 로 넘긴다. 시작할 때 구체적 질문 하나를 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/core-tools/bmad-forge-idea/SKILL.md"
    supports: alternative
    claim: "forge-idea 가 하는 일(요약으로 받음).
      (질문) 한 번에 하나, 의존 순서로 묻고 현재 가설을 붙여 사용자가 받기 · 거절 · 고치기를 하게 한다. 페르소나 · 외부 목소리로 공격 · 방어한다.
      (산출물) 세션 파일 `{workspace}/{run_folder_pattern}.md`(Locked / Rejected / Weak points / Open, frontmatter status)과 끝에 forge-report.html(HARDENED · KILLED · CLARIFIED 도장).
      (원문) 사용자 뜻으로 적고 글자 그대로 인용은 안 한다. 끝에 짧게 요약한다. 명시적 이탈 방지 장치는 없다.
      (기댐) uv 로 resolve_customization.py · resolve_config.py · resolve_personas.py 를 돈다.
      (넘김) planning skill 이 깔려 있으면 입력으로 제안한다.
      (길이) 약 120–130줄."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/core-tools/bmad-advanced-elicitation/SKILL.md"
    supports: alternative
    claim: "advanced-elicitation 은 사용자에게 묻는 skill 이 아니다. 초안을 cold 리더(pre-mortem · expert panel 등 방법 카탈로그)에게 보내 수정안을 만들고, 사용자는 적용 · 거절만 고른다. 사용자 원문은 리더에게 보내지 않고 brief 만 보낸다. 산출물은 세션 폴더의 target.md · round-*-push-*.md · 보고서. pick_methods.py · roster.py 등을 uv 로 돈다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ───────── Fission-AI/OpenSpec ─────────
  - url: "https://github.com/Fission-AI/OpenSpec"
    supports: alternative
    claim: "정보 칸. ① 조직(Fission-AI)이 만든다. ② star 76.6k · fork 5.3k, 열린 이슈 162 · PR 70. 설치는 CLI(curl 설치 스크립트 · npm(Node 22.20+) · brew)로 한 뒤 `openspec init` 이 30+ 도구용 skill 을 깐다. Claude Code 플러그인 꼴은 아니다. ⑥ MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/Fission-AI/OpenSpec/releases"
    supports: alternative
    claim: "유지 · 안정 칸. v2.3.0(02 Dec) · v2.2.0(24 Nov) · v2.1.1(19 Nov) · v2.1.0(17 Nov) · v2.0.0(11 Nov), 연도 2026 추정. v2.0.0 은 「/opsx:* commands are removed」 이고 skill 을 .agents/skills 로 옮겼다. 그 자리의 직접 수정은 업그레이드 때 덮어쓰인다. v2.1.0 은 Vercel `skills` 패키지로 설치해 Git · 네트워크가 필요했는데, v2.1.1 에서 그 요구를 뺐다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "v2.3.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/skills/openspec-explore/SKILL.md"
    supports: alternative
    claim: "openspec-explore 가 하는 일(요약으로 받음).
      (질문) 「one focused question at a time」, 각 질문이 여는 결정을 밝힌다. 사용자가 원할 때만 묶는다.
      (쓰기) 「Answering design or clarifying questions is never consent to write」. 명시 확인 뒤에만 change 를 만든다.
      (산출물) 확인 뒤 `openspec new change` 로 openspec/changes/<name>/(proposal.md · specs/ · design.md · tasks.md). 대화는 파일에 남기지 않는다.
      (원문) 보존 규칙이 없다.
      (기댐) openspec CLI(list · show · status · instructions)를 부른다.
      (길이) 약 300줄."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/skills/openspec-propose/SKILL.md"
    supports: alternative
    claim: "openspec-propose 는 요청이 비면 열린 질문 하나를 하고, 범위 · 동작 · 호환 · 수용 기준에 닿는 모호함일 때만 더 묻는다. 사소한 것은 가정으로 산출물에 적는다. 산출물은 proposal.md · specs/<capability>/spec.md(delta) · design.md · tasks.md. 계획만 하고 「ask me to apply it」 로 넘긴다. 약 150줄, openspec CLI 에 기댄다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ───────── EveryInc compound-engineering ─────────
  - url: "https://github.com/EveryInc/compound-engineering-plugin"
    supports: alternative
    claim: "정보 칸. ① 회사(Every)가 만든다. ② star 26.4k · fork 2.1k, 열린 이슈 67 · PR 33. Claude Code 설치는 `/plugin marketplace add EveryInc/compound-engineering-plugin` → `/plugin install compound-engineering`. 다른 하니스 manifest 도 여럿 있다. 흐름은 ce-brainstorm → ce-plan → ce-work → ce-compound. ④ 「Compound Packs」 만 experimental 표시가 있다. ⑥ MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/EveryInc/compound-engineering-plugin/releases"
    supports: alternative
    claim: "유지 칸. compound-engineering-v3.40.0(30 Nov 2026) · v3.39.0(29 Nov) · v3.38.3(23 Nov) · v3.38.2(18 Nov) · v3.38.1(12 Nov). v3.40.0 에서 ce-brainstorm 기능을 고쳤다(「name a field's established terms when the request lacks them」)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "3.40.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/EveryInc/compound-engineering-plugin/main/skills/ce-brainstorm/SKILL.md"
    supports: alternative
    claim: "ce-brainstorm 이 하는 일(요약으로 받음; references 파일 일부만 읽음).
      (질문) references/interaction-rules.md 기준으로 턴당 질문 하나, 하니스의 blocking 질문 도구(Claude Code 면 질문 창)를 쓴다. 단일 선택이 기본이고 자유 답은 늘 허용한다. 「yes」 가 추천을 받게 쓴다. settled-decisions 검사로 정해진 것을 다시 묻지 않는다.
      (산출물) 가벼운 일은 채팅 문단만이다. 그 밖은 `<docs_root>/plans/YYYY-MM-DD-HHMM-<type>-<topic>-plan.md|html`(requirements-only unified plan)이고, ce-plan 이 같은 파일에 HOW 를 더한다.
      (확인) grounding scout · claim verifier 하위 agent 와 「Ready for Planning Check」 가 있다. 사용자 원문 보존 · 요약 대조 장치는 본문에서 확인하지 못했다.
      (넘김) Phase 4 선택지로 ce-plan 등에 넘긴다. `mode:return-to-caller` 면 메뉴 없이 구조화된 반환을 한다(다른 skill 이 부르는 길).
      (길이) SKILL.md 약 90–100줄 + references."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ───────── buildermethods/agent-os ─────────
  - url: "https://github.com/buildermethods/agent-os"
    supports: alternative
    claim: "정보 칸. ① 개인 · 회사(Brian Casel / Builder Methods)가 만든다. ② star 5.7k · fork 831. 설치는 외부 문서(buildermethods.com/agent-os)로 안내한다. ⑥ MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/buildermethods/agent-os/main/CHANGELOG.md"
    supports: alternative
    claim: "유지 · 안정 칸. 마지막 판은 [3.0] 2026-01-20 이다. 「deferring spec writing and task breakdown to modern AI tools」 로 범위를 줄여 표준(standards) 주입 중심이 됐다. spec 은 Plan Mode + /shape-spec 으로 만든다. 그 뒤 판 기록은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "3.0 (2026-01-20)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/buildermethods/agent-os/main/commands/agent-os/shape-spec.md"
    supports: alternative
    claim: "shape-spec 이 하는 일(요약으로 받음).
      (질문) 「Always use AskUserQuestion」, 단계마다 하나씩 6–9번쯤 묻는다(범위 · 시각자료 · 참고 구현 · 제품 정렬 · 표준 확인 · 계획 승인).
      (조건) plan mode 가 아니면 멈춘다.
      (산출물) agent-os/specs/YYYY-MM-DD-HHMM-<slug>/(plan.md · shape.md · standards.md · references.md · visuals/).
      (기댐) 스크립트 없이 글만 있다.
      (길이) 약 250–270줄."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ───────── get-shit-done 류 ─────────
  - url: "https://github.com/gsd-build/get-shit-done"
    supports: alternative
    claim: "원조 GSD 레포는 2026-06-26 에 archived(읽기 전용)됐다. 「This repository is no longer the active home for GSD development」 이고 open-gsd/gsd-core 로 옮겼다. star 64.1k. 마지막 release 는 v1.42.3(16 May, Latest), v1.43.0-rc2(17 May, pre-release). MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/open-gsd/gsd-core"
    supports: alternative
    claim: "정보 칸(후속 레포). star 12.1k · fork 878, 이슈 415 · PR 77(열린 수 불명). 최근 release v1.24.0(29 Nov) · v1.23.0(23 Nov) · v1.22.0(19 Nov), 연도 2026 추정. 설치는 `npx @opengsd/gsd-core@latest` 설치기이고 「don't copy files from agents/ or commands/ by hand」. 레포에 agents · commands/gsd · hooks · skills · bin · scripts · .claude-plugin 이 있다. hooks 가 무엇을 하는지는 확인하지 못했다. MIT."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/open-gsd/gsd-core/main/commands/gsd/discuss-phase.md"
    supports: alternative
    claim: "discuss-phase 명령 파일(약 60–70줄)은 진입점이다. 앞선 PROJECT.md · REQUIREMENTS.md · STATE.md · CONTEXT.md 를 읽고, 정해진 회색지대를 건너뛰고, 남은 회색지대를 사용자가 고르게 한 뒤 깊게 파고 `{phase_num}-CONTEXT.md` 를 쓴다. allowed-tools 에 AskUserQuestion 이 있다. 플래그는 --auto · --batch · --assumptions 등. 큰 Bash 블록이 gsd-tools.cjs 를 찾아 실행한다. 실제 질문 꼴은 ~/.claude/gsd-core/workflows/discuss-phase.md 에 있는데, 그 파일은 레포 경로를 못 찾아(404) 읽지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ───────── Anthropic 공식 ─────────
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/commands/feature-dev.md"
    supports: alternative
    claim: "feature-dev(Anthropic 내부 플러그인)가 하는 일. 7단계 명령, 약 90줄. Phase 3 Clarifying Questions 는 「Present all questions to the user in a clear, organized list」 로 한 번에 묶어 내고, 답을 받을 때까지 진행하지 않는다(「DO NOT SKIP」). Phase 1 에서 요약을 사용자에게 확인받는다. 파일 산출물은 없고 TodoWrite 로만 추적한다. code-explorer · code-architect · code-reviewer 하위 agent 를 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/marketplace/plugins/feature-dev"
    supports: alternative
    claim: "feature-dev 의 claude.com 설치 수는 256,017 이고 「Anthropic verified」 표시가 있다. 출처는 claude-plugins-official 의 plugins/feature-dev(커밋 669039194f…)이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/skills"
    supports: alternative
    claim: "anthropics/skills 는 star 205.4k 이고 skills/ 에 19개가 있다. 요구 명확화에 가까운 것은 doc-coauthoring 하나다. README: 「Many skills in this repo are open source (Apache 2.0)」, 「provided for demonstration and educational purposes only」. 설치는 `/plugin marketplace add anthropics/skills`(마켓 anthropic-agent-skills, 플러그인 document-skills · example-skills)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/skills/main/skills/doc-coauthoring/SKILL.md"
    supports: alternative
    claim: "doc-coauthoring 이 하는 일. 약 300줄, 세 단계(맥락 모으기 → 절 단위 다듬기 → 독자 시험). 질문은 번호를 매겨 묶는다(처음 약 5개, 그 뒤 5–10개). 사용자는 「1: yes, 2: …」 로 짧게 답한다. 산출물은 작업 디렉터리의 markdown 이다(아티팩트가 있으면 그것). 독자 시험은 맥락 없는 새 하위 agent 가 문서만 읽고 예상 질문에 답하게 해 모호함 · 모순을 찾는다. 폴더에 SKILL.md 만 있고 LICENSE.txt 가 없다. frontmatter 에 license 칸이 없어 이 skill 의 라이선스는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ───────── 2026 새 후보 ─────────
  - url: "https://github.com/Q00/ouroboros"
    supports: alternative
    claim: "Ouroboros(Q00) 정보. Claude Code 플러그인이다(`claude plugin marketplace add Q00/ouroboros` → /ouroboros:setup). `ooo interview` 로 묻고, 모호도 점수(Ambiguity ≤ 0.2, 2차 자료 PyPI 기준)를 넘어야 불변 「Seed」 spec 을 만든다. star 6.4k · fork 629, 이슈 97 · PR 26, 커밋 2,652. Python 패키지 ouroboros-ai(3.12+) · MCP 서버 · hooks 디렉터리에 기댄다. 네이티브 Windows 는 experimental. MIT. 이름이 같은 무관한 레포(razzant/ouroboros)가 있다. release 날짜와 Seed 파일 꼴은 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/gotalab/cc-sdd"
    supports: alternative
    claim: "cc-sdd(Kiro 호환 SDD) 정보. star 3.8k · fork 281, 열린 이슈 10 · PR 8. 설치는 `npx cc-sdd@latest`(기본 Claude Code Skills). v3.0 에서 Agent Skills 로 개편했고 /kiro:* 명령은 deprecated 다. 앞단 skill 은 kiro-discovery(brief.md · roadmap.md 작성) · kiro-spec-init · kiro-spec-requirements(EARS). MIT. release 날짜는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/Sorbh/interview-me"
    supports: alternative
    claim: "interview-me(Sorbh) 정보. 한 번에 하나씩 묻는 요구 인터뷰 skill 이고 플러그인 설치(`/plugin marketplace add Sorbh/interview-me`)가 된다. star 68 · fork 7, 커밋 13, release 없음. MIT. 같은 이름 · 비슷한 「interview」 skill 이 레지스트리(skills.lc · mcpmarket)에 여럿 있지만 대부분 개인 dotfiles 규모다(2차 · 날짜 미확인)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| superpowers | 7.0.2 | 2026-11-29 | 알림 |"
    claim: "레포의 spec-distill 은 superpowers 를 이미 의존으로 기록한다. 최소 판 7.0.2, 잰 날짜 2026-11-29, 강도 「알림」. 없으면 컨텍스트 쌓기는 brief 까지 만들고 끝 질문으로 끝내며 설계(brainstorming)로 넘기지 않는다. 지휘자는 진입에서 멈춘다. 판 칸은 check_deps.py measure 가 쓰고 손으로 고치지 않는다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/.claude-plugin/plugin.json"
    anchor: "\"version\": \"12.7.0\""
    claim: "spec-distill 의 plugin.json 에는 name · description · version · author 만 있다. Claude Code 공식 `dependencies` 칸은 쓰지 않는다. 레포 전체 *.json 에서도 `\"dependencies\"` · `allowCrossMarketplaceDependenciesOn` 이 0건이다(Grep, 심볼릭 링크는 빠졌을 수 있다). superpowers 의존은 문서(dependencies.md)와 런타임 판 확인으로만 다룬다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "superpowers 7.0.0 brainstorming 에 맞췄다: spec-review 의 자리는 brainstorming 이 설계문서 점검(builder check)과 그 질문을 마친 뒤 문서를 승인받는 자리다"
    claim: "spec-distill 은 superpowers brainstorming 의 개편(7.0.0)마다 자기 넘김 줄 · description · 테스트를 맞춰 고쳐 왔다. tests/test_review_handoff_order.sh 와 test_epic_handoff.sh 도 「superpowers 7.0.0」 문구를 단언한다. 바깥 skill 의 큰 개편이 레포 쪽 수정을 부른 기록이다."
    touches: []
    decides: []
  - id: RC4
    path: "docs/archive/specs/2026-07-25-spec-distill-brief-format-producer-design.md"
    anchor: "`superpowers` 6.2.0에서 `Key Principles`의 *\"Explore alternatives — Always propose 2-3 approaches before settling\"* 줄이 삭제됐다."
    claim: "레포는 superpowers 6.1.1 · 6.2.0 brainstorming 이 interview · brief · locked_directions 를 한 번도 참조하지 않는다고 기록했다. frontmatter 필드는 소비자가 없고, 전달은 호출 프롬프트(프로즈)뿐이다. 외부 플러그인이라 superpowers 는 고치지 않는다고 적었다. 7.0.2 에서도 이 사실이 이어지는지는 다시 재지 않았다(7.0.2 SKILL.md 전문에 그 낱말 없음은 눈으로만 확인)."
    touches: []
    decides: []

unanswered: "후보 전부의 열린 이슈 응답 속도 · mattpocock/skills · agent-os · ouroboros · cc-sdd 의 release 날짜(release 없음 또는 미표시) · superpowers 마지막 commit 날짜 · gsd-core 의 hooks 내용과 discuss-phase 워크플로 본문(경로 404) · ce-brainstorm 의 사용자 원문 처리(references 미열람) · spec-kit 의 현행 Claude Code 설치 꼴(--ai 와 --integration) · anthropics/skills doc-coauthoring 의 라이선스 · claude.com 「Anthropic verified」 의 뜻 · skills.sh 집계 기준일"
```

**참고 경로 (로컬)**
- superpowers 설치본 전문 (7.0.2): `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/brainstorming/SKILL.md`
- superpowers 설치본 훅 (7.0.2): `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/hooks/hooks.json`
- superpowers 설치본 라이선스 (7.0.2): `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/LICENSE`
- 레포 의존 표: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/dependencies.md`
- 레포 매니페스트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/plugins/spec-distill/.claude-plugin/plugin.json`

**2차 자료로 표시한 것**
- skills.sh 순위
- mintlify 의 spec-kit 문서
- 검색 결과 요약 속 PyPI · 블로그 기술

Sources:
- [obra/superpowers](https://github.com/obra/superpowers) · [releases](https://github.com/obra/superpowers/releases) · [claude.com superpowers](https://claude.com/marketplace/plugins/superpowers)
- [mattpocock/skills](https://github.com/mattpocock/skills) · [commits](https://github.com/mattpocock/skills/commits/main) · [claude.com mattpocock-skills](https://claude.com/marketplace/plugins/mattpocock-skills)
- [github/spec-kit](https://github.com/github/spec-kit) · [releases](https://github.com/github/spec-kit/releases) · [mintlify spec-kit (2차)](https://www.mintlify.com/github/spec-kit/agents/configuration)
- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) · [releases](https://github.com/bmad-code-org/BMAD-METHOD/releases) · [TRADEMARK.md](https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/TRADEMARK.md)
- [OpenSpec](https://github.com/Fission-AI/OpenSpec) · [releases](https://github.com/Fission-AI/OpenSpec/releases)
- [compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) · [releases](https://github.com/EveryInc/compound-engineering-plugin/releases)
- [agent-os](https://github.com/buildermethods/agent-os)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) · [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)
- [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · [claude.com/plugins](https://claude.com/plugins) · [feature-dev listing](https://claude.com/marketplace/plugins/feature-dev)
- [anthropics/skills](https://github.com/anthropics/skills)
- [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference) · [Plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies.md)
- [skills.sh (2차)](https://skills.sh/)
- [Q00/ouroboros](https://github.com/Q00/ouroboros) · [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) · [Sorbh/interview-me](https://github.com/Sorbh/interview-me)
~~~~

### 조사 7 — orchestrator · R1 · 묶음 4

(조사 6 의 임시 RC1–RC4 를 전역 순번 RC21–RC24 로 다시 붙였다)

- 확인 RC21 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | — 주장과 일치(18행 — RC5 와 같은 자리)
- 확인 RC22 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#"version": "12.7.0" — 키는 name · description · version · author 넷뿐이고, 추적되는 *.json 어디에도 `"dependencies"` · `allowCrossMarketplaceDependenciesOn` 이 없다(git grep 0건)
- 확인 RC23 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 7.0.0 brainstorming 에 맞췄다 — 주장과 일치. 「superpowers 7.0.0」 을 무는 테스트는 셋(test_conducting_reference.sh · test_epic_handoff.sh · test_review_handoff_order.sh)
- 확인 RC24 — 확인 — docs/archive/specs/2026-07-25-spec-distill-brief-format-producer-design.md#`superpowers` 6.2.0에서 — 주장과 일치(46–47행: brainstorming 은 interview · brief · locked_directions 를 한 번도 참조하지 않는다 · 외부 플러그인이라 손대지 않는다). 7.0.2 에서도 그런지는 다시 재지 않았다
- [취함] mattpocock/skills `grilling` 최신 본문(2026-12-07 받음): 결정을 설계 나무로 보고 지금 물을 수 있는 질문(frontier) 전부를 한 라운드에 번호 붙여 묻고 질문마다 추천 답을 단다 · 「Word each question so "yes" accepts your recommended answer」 · 사실 찾기는 하위 agent(「with a fresh context window」) · 산출물 파일 없음 · frontier 가 비고 사용자가 「shared understanding」 을 확인해야 끝난다 — https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md (1차 · 확인 2026-12-07) [→ OQ2]
- [중립] 깔린 grilling(mattpocock-skills 1.3.1, 2026-11-15 설치)은 최신과 다르다 — 깔린 판의 「Don't block on it: … ask the rest of the frontier now」 문장이 최신에는 없다. 2026-12-04 커밋 「grilling: stop asking questions while sub-agents explore (#1553)」. 마지막 커밋은 2026-12-07 이고 커밋 목록 화면에 release · 태그 언급이 없다 — https://github.com/mattpocock/skills/commits/main (1차 · 확인 2026-12-07) [→ OQ2]
- [취함] Claude Code 문서: 「Keep `SKILL.md` under 500 lines.」 · 압축 뒤에는 skill 마다 앞 5,000 토큰(합 25,000)만 다시 붙는다 — https://code.claude.com/docs/en/skills (1차 · 확인 2026-12-07 — 받아 온 쪽이 이 인용은 잘린 뒤쪽의 요약에서 나왔다고 밝혔다. 글자 대조는 못 함) [→ 없음]
- [취함] plugin.json `dependencies`: 「Plugins that must be enabled for this one to work. Each entry is "name", "name@marketplace", or { "name": "...", "marketplace": "...", "version": "..." }.」 — https://code.claude.com/docs/en/plugins-reference (1차 · 확인 2026-12-07) [→ 없음]
- [중립] 판 범위는 git 태그 `<plugin-name>--v<version>` 로 풀린다 · 다른 마켓의 플러그인에 기대려면 루트 marketplace.json 의 `allowCrossMarketplaceDependenciesOn` 이 필요하고, 없으면 plugin.json 에 선언한 경우 「the install completes without `audit-logger`, and `deploy-kit` then fails to load」 · 사용자가 같은 scope 에 이미 깔아 켠 의존은 예외 — https://code.claude.com/docs/en/plugins/dependencies (1차 · 확인 2026-12-07) [→ 없음]
- [취함] 공식 권고: 「Interview me until you could write the spec, then write it to SPEC.md.」 · 「Once `SPEC.md` exists, start a fresh session to build from it」 · 「If something has to happen every time, make it a hook, a deny rule, or a managed setting.」 · 「a hook is for a rule with *zero* exceptions」 — https://code.claude.com/docs/en/best-practices (1차 · 확인 2026-12-07) [→ OQ2]
- [중립] spec-kit clarify: 「Maximum of 5 total questions across the whole session.」 · 「Present EXACTLY ONE question at a time.」 — https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md (1차 · 확인 2026-12-07) [→ OQ2]
- [직접 확인 · 이 환경] 깔린 superpowers 7.0.2 `brainstorming` SKILL.md 316줄: 「Ask one at a time.」(106행) · 요청을 「in your own words」 로 되비춘다(58행) · 200–300단어로 되돌려 말한다(194행) · 「Only what they said goes in as theirs. Anything you filled in goes in」(198행) · HARD-GATE: 설계문서 승인 뒤 「superpowers:writing-plans and no other skill」(269–283행). 훅은 SessionStart 하나(run-hook.cmd session-start)
- [직접 확인 · 이 환경] 깔린 mattpocock-skills 1.3.1 의 LICENSE 는 MIT(Copyright (c) 2026 Matt Pocock)
- 본체가 다시 확인하지 않은 것: 조사 5 · 6 의 나머지 웹 주장(후보별 star · 설치 수 · release 날짜 · 다른 플랫폼의 동작 · 연구 수치). «지금 이해»에는 「조사가 낸 수」로 싣는다

## R2

### 지금 이해

(steelman 게이트 — ST1) 「원문과 문답 기록을 그대로 넘기고 줄인 글은 만들지 않는다」(S4)를 반대편에서 따졌다. 전제와 부딪는 근거는 없고, 빠진 것 둘이 드러났다 — 줄인 글이 나르던 「Phase 0 의 추론 · 열린 것」을 무엇이 나르는지, 받는 쪽이 무엇으로 입력을 알아보는지.

- 확인 줄: 아래 조사 9 · 11 블록(RC25–RC43).
- 정정: R1 «지금 이해»의 「grilling 은 release · 태그 없이 main 이 배포」는 틀렸다 — 태그 v1.0.0–v1.3.2 가 있다(본체 확인). main 이 최신 태그보다 앞서 매일 바뀌는 것, 깔린 판(1.3.1)이 뒤처진 것은 그대로다. 태그 꼴이 공식 판 제약이 읽는 꼴이 아니라는 사실이 더해졌다.
- 되묻기: R1 의 답 넷이 모두 이유 없는 추천 수락이었다. 가장 무거운 S4 하나를 이 게이트로 되묻고, 나머지 셋(S2 · S3 · S5)은 되돌리기 쉬워 되묻지 않았다.
- 함께 띄운 조사: steelman-builder 와 blind-spot-prober 를 묶음 5 로 함께 띄웠다 — 서로 기대지 않는다.

조사 호출 6/60 · 이 라운드 본체 직접 2
밀린 질문 3개 — 숨은 위험 열둘의 처분(`## 위험 줄 대기`) · OQ5(가져오는 꼴과 판별 기준) · OQ6(리뷰 엔진 범위)

### 다음 결정

ST1: 「원문과 문답 기록을 그대로 넘기고 줄인 글은 만들지 않는다」를 유지 · 보완 · 전환 · 보류 가운데 무엇으로 두는가 · builder: refined(보완) · orchestrator: 보완 — 줄인 글이 나르던 「Phase 0 의 추론 · 열린 것」을 받는 쪽의 첫 라운드와 첫 조사가 입력으로 쓰고 있어(RC34 · RC35) 그것을 나를 자리가 필요하다

### 질문

(steelman 절차의 질문 — `references/steelman.md` Step 3 의 규약: 고정 순서 · 출처 라벨)

원문과 문답 기록을 그대로 넘기고 줄인 글(seed)은 만들지 않는다는 방향을 어떻게 둘까요?
「유지」 — 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다
「보완 (builder·orchestrator 추천)」 — 얻음: 방향은 두고 반박된 전제만 버려 고친다 · 내줌: 뿌리가 틀렸다면 덧댄 방향이 그대로 남는다
「전환」 — 얻음: 대안 쪽으로 방향을 바꿔 컨텍스트 쌓기를 잇는다 · 내줌: 원안을 기각하게 돼, 원안이 맞았다면 그쪽 근거가 버려진다
「보류」 — 얻음: 아무것도 버리지 않고 대안을 열린 질문으로 남긴다 · 내줌: 방향이 정해지지 않아 뒤 라운드에서 다시 물어야 한다

### 답
→ S6 「보완 (builder·orchestrator 추천)」

### 조사 8 — blind-spot-prober · R2 · 묶음 5

~~~~
```yaml
hidden_assumptions:
  - assumption: "grilling 은 「관리되고 있는」 후보이고, 관리됨은 main 커밋이 잦다는 것으로 알 수 있다. framing 의 사실 목록에는 「release · 태그 없이 main 이 곧 배포」 라고 적혀 있다."
    why_risky: "framing 의 그 사실은 틀렸다. v1.0.0–v1.3.2 태그와 release 가 있다. 최신 release 는 v1.3.2(10-29)이고, main 은 그 뒤에도 12-03~12-07 사이에만 커밋 20개가 쌓였다. 더 큰 문제는 커밋이 잦은 것과 안정적인 것이 반대일 수 있다는 점이다. minor 판마다 skill 이름이 바뀌거나 빠졌다. diagnose→diagnosing-bugs, to-prd→to-spec, writing-great-skills→writing-for-agents, CONTEXT.md→GLOSSARY.md 가 그 예이고 resolving-merge-conflicts 는 빠졌다. 「관리됨」 을 커밋 빈도로 가르면 깨지는 이름 변경이 가장 잦은 후보가 가장 높은 점수를 받는다. 그러면 superpowers 때처럼 이쪽 글 · 테스트를 거듭 맞춰 고치게 된다."
    evidence:
      - url: "https://github.com/mattpocock/skills/releases"
        supports: current
        claim: "release v1.0.0(6-17)–v1.3.2(10-29)가 있다. v1.0.0 · v1.2.0 은 skill 이름 변경을 breaking 으로 적었다. v1.1.0 은 breaking 표시 없이 to-prd→to-spec 처럼 이름을 바꾸고 합쳤다. v1.3.x 는 문서 파일 이름을 바꾸라고(git mv) 요구했다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://github.com/mattpocock/skills/commits/main"
        supports: current
        claim: "12-03~12-07 사이 main 커밋이 20개다. 그중 12-04 의 「grilling: stop asking questions while sub-agents explore (#1553)」 는 최신 release(v1.3.2, 10-29)보다 뒤에 들어왔다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        version: {used: "1.3.1(framing 이 적은 이 기계의 설치본 — 레포에서 읽지 않음)", latest: "release v1.3.2 · main 2026-12-07"}
        certainty: confirmed
  - assumption: "깔아서 부르기를 고르면 공식 dependencies 칸에 판 제약을 걸어 upstream 변화를 막을 수 있다."
    why_risky: "공식 판 해석은 `<plugin-name>--v<version>` 꼴의 git 태그만 읽는다. mattpocock 레포의 태그는 `v1.3.2` 꼴이라 제약이 풀리지 않는다. 자기 레포를 가진 플러그인이면 설치가 「has no git tag satisfying」 로 실패한다. 제약을 빼면 「any new release」 를 받아 rename 한 번에 깨진다. 다른 marketplace 의 플러그인에 기대는 의존은 기본으로 설치되지 않는다. devbrew marketplace.json 에 allowCrossMarketplaceDependenciesOn 을 적어야 한다. 그러면 「깔아서 부르기」 가 사용자 환경의 설치 · 허용 목록 문제로 바뀐다."
    evidence:
      - url: "https://code.claude.com/docs/en/plugins/dependencies"
        supports: current
        claim: "제약은 `<plugin-name>--v<version>` 태그에 대해 풀린다. 자기 레포 플러그인에 맞는 태그가 없으면 설치가 실패한다. 제약이 없으면 「accepts any new release … your plugin breaks for everyone who updates」 다. 다른 marketplace 의존은 기본으로 설치하지 않는다(allowlist 필요). plugin.json 에 적은 의존이면 설치는 끝나지만 의존하는 쪽 플러그인이 로드에 실패한다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://github.com/mattpocock/skills/tags"
        supports: current
        claim: "태그 꼴이 `v1.3.2` · `mattpocock-skills@1.0.0` 이고 `mattpocock-skills--v…` 꼴은 없다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - assumption: "grilling 의 질문 방식(질문마다 추천 답, 「yes」 가 추천 수락)은 창 수 · 시간 불만을 줄이는 중립적인 방식이다."
    why_risky: "사용자는 의도 맞추기 라운드 1 의 네 질문과 컨텍스트 쌓기의 S2–S5 를 모두 추천대로 이유 없이 골랐다. 그런 사용자에게 「yes = 추천 수락」 을 쓰면 모델의 짐작이 대량으로 사용자 결정이 된다. 지금 장치가 막으려는 것이 바로 이것이다(추론이 결정처럼 쓰이는 것). 「꼭 지킬 것 없음」 은 바깥 사례를 보기 전에 고른 답이라, 이 위험을 알고 버린 것인지 확인되지 않았다. 사용자가 불평한 「오래 걸린다」 는 시간 압박이고, 시간 압박은 닻 내림(앵커링)을 키운다는 실측이 있다."
    evidence:
      - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md"
        supports: current
        claim: "질문마다 번호를 붙이고 추천 답을 달아 「yes」 가 그 답을 받아들이게 쓴다. 끝은 frontier 가 비고 남은 가정이 없을 때다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://arxiv.org/abs/2603.11821"
        supports: current
        claim: "사용자가 AI 조언에 「moderate anchoring」 을 보이고, 시간 압박에서 앵커링이 더 커진다(Automation Bias · Anchoring, computational pathology)."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - assumption: "seed(모델이 줄인 글)를 없애고 원문과 문답 기록을 그대로 넘기면(S4) 「seed 가 내 말과 달라진다」 가 풀리고 다른 것은 나빠지지 않는다."
    why_risky: "공식 권장 꼴과 실측은 반대쪽이다. 공식 권장 꼴은 인터뷰 뒤 모델이 SPEC.md 를 쓰고 새 세션에서 그것으로 시작하는 것이다. 실측은 여러 턴에 흩어진 요구를 한 지시로 모았을 때 성능이 회복된다고 본다. 기록을 그대로 넘기면 뒤집힌 답 · 초기의 틀린 가정이 다음 단계 첫 턴까지 살아간다. 그러면 seed 가 하던 「다시 정리」 를 컨텍스트 쌓기가 정리 장치 없이 떠맡고, 왜곡 문제는 자리만 옮긴다. 사용자 불만은 정리가 있다는 것이 아니라 충실도에 있다."
    evidence:
      - url: "https://code.claude.com/docs/en/best-practices.md"
        supports: current
        claim: "「Interview me until you could write the spec, then write it to SPEC.md.」 · 「Once SPEC.md exists, start a fresh session」 · 「/clear plus one new prompt that folds in what you learned works better almost every time」 — 모델이 정리한 한 장을 넘기는 꼴이다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://arxiv.org/html/2505.06120v1"
        supports: current
        claim: "요구를 여러 턴에 흘리면 평균 39% 떨어지고, 한 지시로 모으면(Concat) Full 의 95.1% 를 회복한다. 저자들은 「consolidating instruction requirements into a single instruction」 을 권한다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - assumption: "「두 단계 분리는 건드리지 않는다」 와 「산출물까지 연다(seed 를 없앤다)」 가 서로 부딪치지 않는다."
    why_risky: "컨텍스트 쌓기의 진입 계약이 seed 에 묶여 있다. frontmatter `type: intent-seed` 가 seed 를 알아보는 유일한 표지다. 원자료(audit)도 seed 파일 이름의 `.md`→`.audit.md` 로 찾는다. 출처 판정(seed_provenance classify)은 seed 경로를 필수 인자로 받는다. seed 가 없으면 「seed 아닌 입력」 길로 떨어지고, 거기서는 모든 문장이 저자 · 미확인이 되어 컨텍스트 쌓기가 다시 묻는다. 그러면 창이 늘고 시간도 는다. 사용자 목표의 반대다. 막으려면 컨텍스트 쌓기 진입을 고쳐야 하고, 그러면 「건드리지 않는다」 가 조용히 깨진다. seed 이름을 무는 파일이 plugins/ 아래 63개다."
    evidence: []
  - assumption: "리뷰 엔진(docreview)은 의도 맞추기의 비용이라 떼거나 덜어 내도 그 영향이 이 skill 안에서 끝난다."
    why_risky: "엔진은 공유 폴더에 있다. brief 리뷰 · 설계문서 리뷰 · 컨텍스트 쌓기 끝맺음이 함께 쓰고, qg artifact-critique 도 그 러너의 exit-3 의미를 맞춘다고 적었다. 엔진을 덜면 다른 skill 셋이 깨진다. 떼기만 하면 의도 맞추기에서 「추론이 결정처럼 쓰임」 을 잡는 두 겹 중 둘째가 사라진다. 그 사라짐이 위 「yes = 수락」 위험과 겹친다. 공식 지침도 품질이 중요한 일에는 검증 · 피드백 고리를 두라고 한다."
    evidence:
      - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
        supports: current
        claim: "「Run validator → fix errors → repeat — This pattern greatly improves output quality」 · 체크리스트 「Feedback loops included for quality-critical tasks」."
        touches: []
        decides: [OQ6]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - assumption: "셸 줄을 글로 걷어내면(이슈 400) 모델이 더 잘하고 장치도 덜 깨진다."
    why_risky: "공식 지침은 깨지기 쉽고 순서가 정해진 일에는 낮은 자유도(스크립트)를 권한다. 스크립트는 「more reliable than generated code」 라고 한다. 매번 일어나야 하는 일은 글이 아니라 훅 · 설정으로 하라고 한다. 걷어내면 「매번」 이 「거의 매번」 이 된다. 그리고 지금 네 불만 중 어느 것도 기준선이 재지 않았다. 공식 지침의 「Build evaluations first … establish baseline」 없이 다시 짜면 나아졌는지 보일 수 없다. 이슈 400 이 스스로 적었듯 그 가설은 아직 재 본 적이 없다."
    evidence:
      - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
        supports: both
        claim: "Low freedom 은 「Operations are fragile and error-prone · Consistency is critical · A specific sequence must be followed」 일 때 쓴다. 「Prefer scripts for deterministic operations」 이다. 동시에 SKILL.md 는 500줄 아래를 권한다. 「Create evaluations BEFORE writing extensive documentation … Establish baseline」."
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://code.claude.com/docs/en/best-practices.md"
        supports: current
        claim: "「If something has to happen every time, make it a hook, a deny rule, or a managed setting」 · 글로 쓴 규칙은 「works most of the time, not every time」."
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
failure_modes:
  - mode: "grilling 을 깔아 부르면 플러그인 하나에 skill 27개가 함께 들어온다. 그중 모델이 스스로 부르는 skill(grilling · to-spec · implement-spec 등)이 devbrew 의 spec-distill · superpowers 흐름과 경쟁해 엉뚱하게 발동한다. bare name 호출이 같은 이름의 다른 skill(registry 의 grilling 포크들, Claude Code 내장 skill)로 간다."
    trigger: "intent-sync 가 「grilling」 을 이름만으로 부르는데 같은 이름의 skill 이 둘 이상 깔려 있을 때, 또는 사용자 발화가 to-spec · implement 같은 skill 설명과 맞을 때"
    evidence:
      - url: "https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json"
        supports: current
        claim: "plugin.json 한 개가 grilling · grill-me · to-spec · implement-spec · handoff 등 skill 27개를 싣는다. 판은 1.3.2 이고 MIT 다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://github.com/mattpocock/skills/pull/1567"
        supports: current
        claim: "skill 안에서 bare name 으로 부른 code-review 가 Claude Code 내장 review 로 간다. 이름공간을 붙여도 소용없고, 권고된 해법은 사용자 설정 `disableBundledSkills: true`(내장 skill 전부 끔)다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://arxiv.org/html/2602.06547v1"
        supports: current
        claim: "커뮤니티 registry 두 곳의 skill 98,380개를 행동 검증해 악성 157개(취약점 632개)를 확인했다. 54.1% 가 한 행위자의 브랜드 사칭이다. 같은 이름 포크를 고르는 것 자체가 공급망 위험이다(preprint)."
        touches: []
        decides: [OQ5]
        source_kind: secondary
        checked_at: "2026-12-07"
        certainty: uncertain
  - mode: "「복사」 나 「방식만 빌리기」 를 고르면 가져온 본문이 며칠 만에 낡는다. 「깔아서 부르기」 를 고르면 upstream 동작 변화가 devbrew 의 검토 없이 사용자 세션에 들어온다. 그런데 superpowers 때와 달리 판이 달라졌다는 알림이 없어(알림을 걷어냈다) 아무도 모른다."
    trigger: "upstream 이 질문 방식을 다시 바꿀 때(예: 12-04 #1553 처럼). 이 기계 설치본(1.3.1)은 이미 그 변화보다 뒤처져 있다."
    evidence:
      - url: "https://github.com/mattpocock/skills/commits/main"
        supports: current
        claim: "grilling 본문이 12-04 에 동작 수준으로 바뀌었다. 같은 주에 grilling 을 부르는 다른 skill(improve-codebase-architecture, 12-04 #1539)도 바뀌었다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - mode: "질문을 AskUserQuestion 대신 번호 매긴 글로 바꾸면 레포의 추천 표시 전수 검사가 그 자리를 보지 못한다. 「(권장)」 · 「얻음 · 내줌」 규약이 집행 없이 사라져도 스위트는 GREEN 이다."
    trigger: "grilling 방식(한 라운드에 frontier 질문 전부를 글로 묻는다)을 그대로 빌릴 때. AskUserQuestion 의 한 번 1–4문항 상한 때문에 글로 바꾸려는 압력이 생긴다."
    evidence: []
  - mode: "grilling 의 끝 조건(frontier 가 비고 남은 가정이 없을 때)에는 라운드 상한이 없다. 「relentless interview」 를 지향해 오히려 「끝까지 오래 걸린다」 가 나빠진다."
    trigger: "주제의 결정 트리가 깊거나, 모델이 남은 가정을 계속 찾아낼 때"
    evidence:
      - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grill-me/SKILL.md"
        supports: current
        claim: "grill-me 의 설명은 「A relentless interview to sharpen a plan or design」 이고 본문은 grilling 을 부르는 한 줄뿐이다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
  - mode: "요약(compaction) 뒤 skill 마다 앞 5,000 토큰만 다시 붙고, 붙는 몫은 합쳐 25,000 토큰이며 가장 최근 skill 부터 채운다. 그래서 1,354줄 SKILL.md 의 뒤쪽 확정 게이트 · 「호출 모양」 정본이 요약 뒤에 사라진다. 다시 짤 때 intent-sync 가 grilling 을 감싸 skill 이 둘 불리면 먼저 부른 쪽이 통째로 빠질 수 있다."
    trigger: "긴 회의 중 자동 요약이 일어날 때(사용자 불만 「오래 걸린다」 와 같은 조건)"
    evidence:
      - url: "https://code.claude.com/docs/en/skills"
        supports: current
        claim: "「re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens … older skills can be dropped entirely after compaction」."
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
confidence: 0.75
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "seed 면 원문 기록의 경로를 한 줄로 낸다"
    line: 60
    claim: "컨텍스트 쌓기는 frontmatter `type: intent-seed` 로 seed 를 알아보고, audit(원자료)을 raw_source.py 가 seed 와 같은 디렉토리의 `.md`→`.audit.md` 자리에서 찾는다. seed 를 없애면 원자료 연결 길이 끊긴다. 막으려면 컨텍스트 쌓기 진입을 고쳐야 한다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "그 frontmatter 줄이 seed 를 알아보는 유일한 표지다"
    line: 5
    claim: "seed 가 아니면 출처 분류 펜스(seed_provenance classify, seed 경로가 필수 인자)가 돌지 않는다. 그러면 모든 문장이 저자 · 미확인이 되어 다시 묻는 대상이 된다(29–31행). seed 를 빼면 컨텍스트 쌓기의 질문이 늘 공산이 크다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "마커 오용"
    line: 90
    claim: "「추론이 사용자 결정처럼 쓰임」 을 잡는 장치는 두 겹이다. 하나는 seed_provenance marks, 다른 하나는 리뷰 엔진 탐지 리뷰어의 inference_as_decision 이다. 엔진을 떼면 둘째 겹이 사라지고, 그 공백은 grilling 의 「yes = 추천 수락」 과 정확히 겹친다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 호출 모양 — 이 파이프라인에서 여기가 정본이다"
    line: 1123
    claim: "다음 단계로 넘기는 꼴의 정본과 확정 게이트(1110행~)가 파일 끝 쪽에 있다. 요약 뒤 다시 붙는 앞 5,000 토큰 밖이라 긴 회의에서 넘김 규칙이 사라질 수 있다. 다시 짤 때 핵심을 앞에 두거나 훅으로 옮길 근거다."
    touches: []
    decides: [OQ7]
  - id: RC5
    path: "shared/tests/test_ask_recommendation.sh"
    anchor: "도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 뽑히지 않는다"
    line: 10
    claim: "추천 표시 전수 검사는 AskUserQuestion 이 있는 줄만 후보로 뽑는다. grilling 식으로 글로 묻는 질문은 검사 밖이라 추천 규약이 조용히 집행을 잃는다."
    touches: []
    decides: [OQ5]
  - id: RC6
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "superpowers 판 알림 — 지휘자 · 손으로 따르는 지휘 절차 · 인터뷰 끝(B-1)"
    line: 517
    claim: "바깥 skill 의 판이 다르다고 알리던 확인을 「본 사람이 할 수 있는 일이 없는 알림」 이라 걷었다. 바깥 skill 을 깔아 부르면 upstream 변화를 알아챌 자리가 없다. 의존 기록(dependencies.md 18행)의 판 칸은 잰 날의 기록일 뿐이다."
    touches: []
    decides: [OQ5]
  - id: RC7
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "docreview"
    claim: "리뷰 엔진은 intent-sync 밖에서도 쓰인다. finishing.md 에 docreview 언급 8곳, 그리고 skills/reviewing-brief/SKILL.md · skills/spec-review/SKILL.md 다. 엔진 몸체는 shared/docreview/ 에 있다. 엔진 자체를 덜어 내면 이 셋이 함께 깨진다(grep 근거 — 세 파일의 호출 구현은 다 읽지 않았다)."
    touches: []
    decides: [OQ6]
  - id: RC8
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "여섯 다 문턱이 아니라 보이는 정보다"
    line: 14
    claim: "레포의 바깥 후보 기준에서 「지금도 유지되는가」 는 문턱이 아닌 보이는 정보이고, 깨지는 이름 변경 빈도나 판 제약이 풀리는지(태그 꼴)는 칸이 없다. 그래서 「관리되고 있다」 를 가를 기준을 이 일에서 따로 정해야 한다."
    touches: []
    decides: [OQ5]
```

메모(본체에게):

- **framing 사실 정정 하나.** 「grilling 레포는 release · 태그 없이 main 이 곧 배포」는 틀렸다. 태그 v1.0.0–v1.3.2 와 release 가 있다(2026-12-07 확인). 다만 태그가 공식 판 제약이 읽는 꼴(`<name>--v<ver>`)이 아니어서 판 제약은 풀리지 않는다.
- E5 순서 위험(E5 가 고친 글이 다시 짜기에서 걷힘)은 S5 의 얻음 · 내줌에 이미 실려 있어 다시 내지 않았다.
- 웹 확인 날짜는 모두 2026-12-07 이다. `version.used` 의 1.3.1 은 레포가 아니라 framing 에서 받은 값이다.
~~~~

### 조사 9 — orchestrator · R2 · 묶음 6

(조사 8 의 임시 RC1–RC8 을 전역 순번 RC25–RC32 로 다시 붙였다)

- 확인 RC25 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#seed 면 원문 기록의 경로를 한 줄로 낸다 — 주장과 일치(60행). raw_source.py 124행 `audit = seed[:-3] + ".audit.md"` — 원자료는 seed 경로에서 도출된다
- 확인 RC26 — 확인 — plugins/spec-distill/skills/context-build/references/seed-input.md#그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 주장과 일치(5행 · 26–31행: 그 줄이 없으면 분류 펜스를 돌리지 않고 전부 저자 · 미확인으로 둔다). 「질문이 늘 공산이 크다」는 조사의 추정이고 재지 않았다
- 확인 RC27 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#마커 오용 — 주장과 일치(90–94행 · 309행: seed_provenance marks 와 리뷰 엔진의 inference_as_decision 두 겹)
- 확인 RC28 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#### 호출 모양 — 이 파이프라인에서 여기가 정본이다 — 주장과 일치(1123행 · 확정 게이트 1110행, 전체 1,354줄의 끝 쪽). 「앞 5,000 토큰 밖」은 줄 위치로 본 추정이고 토큰을 재지 않았다
- 확인 RC29 — 확인 — shared/tests/test_ask_recommendation.sh#도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 뽑히지 않는다 — 주장과 일치(10행, 테스트가 스스로 적은 한계)
- 확인 RC30 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 판 알림 — 지휘자 · 손으로 따르는 지휘 절차 · 인터뷰 끝(B-1) — 주장과 일치(517행: 「본 사람이 할 수 있는 일이 없는 알림이었다」)
- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#docreview — docreview 언급 8곳 · reviewing-brief/SKILL.md 34 · spec-review/SKILL.md 39(grep -c). 「셋이 함께 깨진다」는 호출 구현을 다 읽지 않은 추정
- 확인 RC32 — 확인 — plugins/spec-distill/references/existing-first.md#여섯 다 문턱이 아니라 보이는 정보다 — 주장과 일치(14행). 깨지는 이름 변경 빈도 · 태그 꼴 칸은 없다
- [직접 확인 · 바깥] mattpocock/skills 의 태그: `mattpocock-skills@1.0.0` · `v1.0.0` · `v1.0.1` · `v1.1.0` · `v1.2.0` · `v1.2.2` · `v1.2.3` · `v1.3.0` · `v1.3.1` · `v1.3.2`(git ls-remote --tags, 2026-12-07). **R1 «지금 이해»의 「release · 태그 없이 main 이 배포」는 틀렸다** — 조사 7 의 근거는 커밋 목록 화면에 언급이 없다는 것뿐이었다. 태그 꼴은 `v<판>` 이라 공식 판 제약이 읽는 `<plugin-name>--v<version>` 꼴이 아니다
- [직접 확인 · 이 환경] 깔린 mattpocock-skills 의 plugin.json `"version": "1.3.1"`(캐시 폴더도 1.3.1 하나)
- [직접 확인 · 레포] `intent-seed` · `interview-seed` 를 무는 추적 파일은 plugins/ 아래 59개(git grep -l) — 조사는 63개라 했다
- 본체가 다시 확인하지 않은 것: release 노트의 이름 변경 내역 · PR #1567(bare name 충돌) · plugin.json 의 skill 27개 · 앵커링 연구(arXiv 2603.11821) · skill registry 악성 조사(arXiv 2602.06547) · Laban 외 수치 · Agent Skills best-practices 인용. 「조사가 낸 것」으로 싣는다

### 조사 10 — steelman-builder · R2 · 묶음 5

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

### 조사 11 — orchestrator · R2 · 묶음 7

(조사 10 의 임시 RC1–RC11 을 전역 순번 RC33–RC43 으로 다시 붙였다 — steelman Step 2 의 게이트-전 확인이다)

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

## R3

### 지금 이해

(경로 a — 숨은 위험 조사의 산출) ST1 은 보완으로 정해졌다(S6): 사용자의 말은 원문과 문답 기록 그대로 넘기고, 의도 맞추기 단계의 추론 · 열린 것은 「모델의 메모」로 표시해 기록 안에 남기며, 받는 쪽이 기록 파일을 알아보는 새 표지를 둔다. 숨은 위험 조사가 낸 열둘은 네 갈래로 묶인다 — 전문은 `## 위험 줄 대기`.

- 갈래 1 · 상류 변화(위험 여섯): grilling 의 레포는 태그 뒤에도 main 이 매일 바뀌고 minor 판마다 skill 이름을 바꾸거나 뺐다(조사가 낸 것) · 태그 꼴이 공식 판 제약이 읽는 꼴이 아니라 판을 묶을 수 없다(본체 확인) · 깔면 skill 스물일곱이 함께 들어온다(조사가 낸 것) · 복사는 며칠 만에 낡는다 · 글로 묻는 질문은 추천 표시 전수 검사 밖이다(RC29) · 끝 조건에 상한이 없다(1차 확인).
- 갈래 2 · 추천 수락이 결정으로 굳는다(위험 하나): 질문마다 추천 답을 달고 「yes」가 수락이 되는 방식에서, 지금까지 거의 추천대로 고른 사용자에게는 모델의 짐작이 대량으로 사용자 결정이 된다. 그것을 잡던 리뷰를 떼면 공백이 겹친다(RC27).
- 갈래 3 · 받는 쪽 계약(위험 셋): 정리가 다음 단계로 옮겨 간다 · seed 표지에 묶인 진입 계약(RC25 · RC26) · 리뷰 엔진은 다른 skill 셋도 쓴다(RC31) — S6 의 보완이 이미 다룬다(모델의 메모 · 새 진입 표지 · 엔진은 떼기만).
- 갈래 4 · 재지 않은 가설(위험 둘): 「글로 걷어내면 더 잘한다」는 재 본 적이 없고 네 불편의 기준선도 없다 · 요약 뒤에는 skill 의 앞 5,000 토큰만 다시 붙어 긴 skill 의 뒤쪽 규칙이 사라진다(RC28 · 공식 문서는 요약으로 받음).
- 본체가 정한 것(끝의 열린 질문 확인에서 보인다): 리뷰 엔진은 의도 맞추기에서 떼기만 한다(OQ6 — S6 과 「산출물까지」 답에서 나온다) · 「관리되고 있다」의 판별에는 레포의 여섯 칸(existing-first.md)에 이번에 드러난 둘 — 깨지는 이름 변경의 빈도 · 판을 묶을 수 있는가 — 을 더한다.
- seed 의 풀이 7(「꼭 지켜야 하는 것은 … 바깥 사례를 본 뒤에 정한다」)을 지금 묻는다 — 바깥 사례를 봤다.

조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정

OQ8: 장치를 덜어 내더라도 꼭 지킬 것은 무엇인가(숨은 위험 갈래 2 · 4 의 처분) · 추천: 추천 수락과 직접 한 말을 가른다 · 질문에 끝을 둔다
OQ5: 고른 후보(grilling)를 어떤 꼴로 가져오는가(숨은 위험 갈래 1 의 처분) · 추천: 깔아서 부른다

### 질문

(경로 b — 판단 · 두 결정은 서로 기대지 않아 한 호출에 묶었다)

질문 1 — 바깥 사례를 봤으니 정합니다. 장치를 덜어 내더라도 꼭 지킬 것을 모두 고르세요.
「추천 수락과 직접 한 말을 가른다 (권장)」 — 얻음: 제 추천을 그대로 받은 답과 직접 적은 답이 기록에서 갈려, 제 짐작이 사용자 결정으로 굳는 것을 다음 단계가 알아본다 · 내줌: 기록 꼴에 지켜야 할 규칙 하나가 남는다
「질문에 끝을 둔다 (권장)」 — 얻음: 「끝까지 오래 걸린다」가 구조로 묶인다 · 내줌: 상한에 닿으면 덜 물은 채 넘어가 다음 단계가 다시 물을 수 있다
「바꾸기 전후를 잰다」 — 얻음: 걸린 시간 · 창 수 · 깨진 횟수로 나아졌는지 보일 수 있다 · 내줌: 재는 일이 먼저 들어가 다시 짜기가 늦어진다
「꼭 지킬 것 없음」 — 얻음: 덜어 내는 폭이 가장 크다 · 내줌: 제 짐작이 결정으로 굳어도 알아볼 자리가 없다

질문 2 — grilling 을 어떤 꼴로 가져올까요?
「깔아서 부른다 (권장)」 — 얻음: 관리되는 것을 그대로 쓰고 상류 개선이 저절로 들어온다(질문은 번호 매긴 글로 한 번에 온다) · 내줌: 판을 묶을 수 없어 상류가 이름이나 방식을 바꾸면 검토 없이 이쪽이 바뀌거나 깨진다
「복사해 들인다」 — 얻음: 30줄을 그대로 쓰되 판이 고정되고 이쪽 규칙(질문 창 · 추천 표시)에 맞게 고칠 수 있다 · 내줌: 상류 개선을 손으로 따라가야 해 다시 「직접 관리하는 글」이 된다
「방식만 빌린다」 — 얻음: 질문 묶기와 추천 답이라는 방식만 이쪽 글로 써 상류와 무관하게 돈다 · 내줌: 「검증된 것을 조합해 쓴다」에서 가장 멀어진다

### 답
→ S7 (질문 1, 라벨) 「꼭 지킬 것 없음」
→ S8 (질문 1, 적음) 「내가 말한거에서 과하게 방향이나 제약이 조사도 안하고 잡혀버리는건 별로임 그리고 잡는다면 나에게 알려저야함 트레이드 오프로서」
→ S9 (질문 2) 「깔아서 부른다 (권장)」

## R4

### 지금 이해

(steelman 게이트 — ST2) 「grilling 을 깔아서 그대로 부른다」(S3 · S9)를 S8 과 맞세웠다. 사용자 전제와 부딪는 근거는 없고, 본체가 도출한 전제 P9(「감싸는 글은 앞뒤만 맡는 얇은 글이 된다」)가 깨졌다 — grilling 에는 「바깥 조사가 필요한 결정은 뒤 단계로 넘긴다」는 경계가 없어, 그대로 부르면 그 결정까지 조사 전에 추천 답과 함께 잡힌다.

- 확인 줄: 아래 조사 13 블록(RC44–RC51).
- 정정: R3 의 「판을 묶을 수 없다」는 절반만 맞다 — 공식 마켓이 커밋 하나에 박아 싣고 있어 상류 변경은 마켓이 핀을 옮길 때만 온다(설치 기록으로 확인).
- builder 의 주장 하나는 맞지 않는다: 「S9 는 조사보다 먼저 정해졌다」 — R3 에서 판 · 상류 변경 사실을 보인 뒤에 물었다. 마켓 핀만 그때 몰랐다.

조사 호출 7/60 · 이 라운드 본체 직접 1
밀린 질문 1개 — 열린 질문 목록 확인(OQ7 포함)

### 다음 결정

ST2(OQ9): 「grilling 을 깔아서 그대로 부른다」를 유지 · 보완 · 전환 · 보류 가운데 무엇으로 두는가 · builder: refined(보완) · orchestrator: 보완 — 깔아서 부르는 길은 두되, 조사가 필요한 결정을 질문에서 빼고 추천에 대가를 싣고 추천 수락을 갈라 적는 일은 감싸는 글이 맡는다. 대가: 감싸는 글이 얇지 않고, grilling 의 낱말(frontier · prerequisite)에 기대므로 마켓이 핀을 옮길 때 조용히 어긋날 수 있다

### 질문

(steelman 절차의 질문 — `references/steelman.md` Step 3 의 규약: 고정 순서 · 출처 라벨)

grilling 을 깔아서 그대로 부른다는 방향을 어떻게 둘까요?
「유지」 — 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다
「보완 (builder·orchestrator 추천)」 — 얻음: 방향은 두고 반박된 전제만 버려 고친다 · 내줌: 뿌리가 틀렸다면 덧댄 방향이 그대로 남는다
「전환」 — 얻음: 대안 쪽으로 방향을 바꿔 컨텍스트 쌓기를 잇는다 · 내줌: 원안을 기각하게 돼, 원안이 맞았다면 그쪽 근거가 버려진다
「보류」 — 얻음: 아무것도 버리지 않고 대안을 열린 질문으로 남긴다 · 내줌: 방향이 정해지지 않아 뒤 라운드에서 다시 물어야 한다

### 답
→ S10 「보완 (builder·orchestrator 추천)」

### 조사 12 — steelman-builder · R4 · 묶음 8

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

### 조사 13 — orchestrator · R4 · 묶음 9

(조사 12 의 임시 RC1–RC8 을 전역 순번 RC44–RC51 로 다시 붙였다 — steelman Step 2 의 게이트-전 확인이다)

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

## R5

### 지금 이해

ST2 는 보완으로 정해졌다(S10): grilling 을 깔아서 부르되, 조사가 필요한 방향 · 제약 결정은 묻지 않고 뒤 단계로 넘기고, 남는 추천마다 대가와 근거 갈래를 싣고, 「yes」 로 받은 추천은 사용자가 직접 한 말과 갈라 적는 일을 감싸는 글이 맡는다. 남은 floor 차원은 열린 질문 확인 하나다.

- 본체가 정한 것 셋(사용자 답에서 나온 것 — 이 라운드에서 함께 확인받는다): 리뷰 엔진은 의도 맞추기에서 떼기만 한다(OQ6) · 「관리되고 있다」의 판별에는 레포의 여섯 칸에 깨지는 이름 변경의 빈도 · 판을 묶을 수 있는가를 더한다 · 이 일이 이슈 400 의 의도 맞추기 몫을 맡는다(OQ7 — 요청이 「전 과정」이고 덜어 내는 대상이 장치까지다. 내줌: 이 skill 의 셸 줄 서른하나가 범위에 들어 설계가 커진다).
- 설계 단계로 넘기는 열린 질문 다섯: OQ10–OQ14(아래 «질문»).
- 되묻기: S10 도 추천 수락이지만 양쪽 논거와 대가를 보인 뒤의 선택이라 되묻지 않았다.

조사 호출 7/60 · 이 라운드 본체 직접 0

### 다음 결정

열린 질문 목록(OQ7 · OQ10–OQ14)과 본체가 정한 것 셋의 확인 · 추천: 없음 — 목록은 본체가 쓴 것이라 추천을 달지 않는다

### 질문

(경로 b — 판단)

설계 단계로 넘길 열린 질문 다섯과 제가 정한 것 셋이 맞나요?
「맞다」 — 얻음: 이 목록대로 포화 판정과 결과물 쓰기로 간다 · 내줌: 목록에 없는 물음은 설계 단계가 스스로 찾아야 한다
「고칠 것이 있다」 — 얻음: 빼거나 더하거나 제가 정한 것을 뒤집는다 · 내줌: 라운드가 하나 더 돈다

### 답
→ S11 「맞다」

### 조사 14 — orchestrator · R6 · 묶음 10

- [직접 확인 · 상태 파일] 포화 판정 1 의 첫 빈 곳(OQ9 의 해결 기록이 ST2 의 보완을 반영하는가): 반영한다. OQ9 는 S10 「보완 (builder·orchestrator 추천)」으로 닫혔고, 그 질문은 「재검토 열림 — 전제 P9 충돌 확인 2건」과 보완이 취하는 것 · 버리는 것(「앞뒤만 맡는 얇은 글」을 버리고 감싸는 글이 셋을 맡는다) 원문을 화면에 보인 뒤에 물었다(`## R4` · `#### ST2` 의 사용자 선택). P9 는 본체가 도출한 전제였고 S10 뒤로는 어느 기록에도 전제로 남아 있지 않다 (확인 2026-12-07)

### 조사 15 — repo-researcher · R6 · 묶음 11

~~~~
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "그 frontmatter 줄이 seed 를 알아보는 유일한 표지다 — 본문만 오면 seed 로 인식되지 않아 아래 규약이 발동하지 않는다"
    line: 5
    claim: "seed 입력 규약은 「풀린 입력」의 frontmatter `type: intent-seed`(옛 `interview-seed`)만 보고 발동한다. 이 표지가 없으면 출처 표, 분류기 펜스, 붙여넣기 공시가 하나도 돌지 않는다."
    touches: []
    decides: [OQ10]
  - id: RC2
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "| seed 의 문장 | 출처 | 확인 | (표 세 행) · «(사용자 확인)» 이 붙은 문장은 «다시 검증할 것 —» 문단으로 옮겨져도 확인이다"
    line: 16
    claim: "출처와 확인은 따로 가른다. (1) 사용자 발화를 그대로 옮긴 문장은 출처가 사용자이고, 표시가 있으면 확인, 없으면 미확인이다. (2) 저자가 풀어 쓰고 «(사용자 확인)»을 붙인 문장은 사용자 출처 · 확인이다. (3) 그 밖의 문장은 Phase 0 저자 · 미확인이다. 「확인」의 유일한 근거는 seed 문장 뒤의 «(사용자 확인)»이다. 추천 답을 그대로 받았는지는 표에 칸이 없다. status 는 전부 provisional 로 시작하고, confirmed 로 바뀌는 것은 Step B-0 에서뿐이다."
    touches: []
    decides: [OQ13]
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "`[spec-distill] seed 원문 대조: seed=<seed 절대경로> · audit=<audit 절대경로>` · python3 \"$SD/scripts/seed_provenance.py\" classify \"<seed 절대경로>\" --audit \"<audit 절대경로>\""
    line: 27
    claim: "가르는 일은 기계가 한다. 진입 단계가 낸 줄의 두 경로로 classify 를 돌린다. 그 줄이 없으면(붙여넣기) 펜스를 돌리지 않고 전부 저자 · 미확인으로 둔다. audit=없음 이거나 unavailable 이거나 rc≠0 이어도 전부 저자 · 미확인이다. seed frontmatter 의 `audit_file:` 은 따라가지 않는다. 판정 basis 가 mark_invalid 면 겉보기 표시가 있어도 미확인이다."
    touches: []
    decides: [OQ10, OQ13]
  - id: RC4
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "def confirmed_reading_sentences / READING_HEAD = \"- 내가 읽은 것: 「\" / VERDICT_SEPS = (\"」 — 고름\", \"」 — 고르지 않음\") / SAID_HEAD"
    line: 147
    claim: "marks 와 classify 의 입력은 seed 파일 경로와 audit 경로(선택)다. «(사용자 확인)»의 근거는 audit 의 `## 2. 질문 전체` 절에서 `- 내가 읽은 것: 「…」 — 고름` 풀이 줄의 풀이 글자뿐이다. 그 글자를 문장 단위로 쪼개 seed 문장과 정확히 같은지 대조한다(부분 문자열로 보지 않는다). 판정은 줄 왼쪽에서 처음 나오는 판정 구분자로 정한다. 꼬리 ` — 사용자가 적은 말: 「…」` 는 모양만 받고 근거로 쓰지 않는다. «당신이 답한 것» 줄과 그 `(라벨)` · `(적음)` 표시는 이 코드가 전혀 읽지 않는다."
    touches: []
    decides: [OQ13]
  - id: RC5
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "def verbatim_units / def classify — (\"user\", True, \"confirmed_reading\") · (\"author\", False, \"reverify_paragraph\") · (\"user\", False, \"verbatim\") · (\"author\", False, \"mark_invalid\") · (\"author\", False, \"none\")"
    line: 257
    claim: "classify 는 판정 순서가 정해져 있다. 유효한 표시면 user · 확인(confirmed_reading)이다. 다음으로 «다시 검증할 것 —» 문단이면 저자다. 다음으로 `## 1. 원문`의 문장 단위와 글자가 같으면 user · 미확인(verbatim)이다. 남는 것은 mark_invalid 또는 none 이다. audit 을 믿을 수 없는 경우(못 읽음, 줄 나눔 글자, 제목 중복이나 순서 어긋남, `## 1` 또는 `## 2` 누락)에는 audit_text=None 으로 떨어지고 전부 저자 · 미확인이 된다. 이때 \"audit\": \"unavailable: …\" 을 낸다. 의존하는 절 이름 글자는 `## 1. 원문` 과 `## 2. 질문 전체` 다."
    touches: []
    decides: [OQ10, OQ13]
  - id: RC6
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "parsed = parse_seed(text) / if parsed.rejected: … return 2"
    line: 293
    claim: "seed 쪽 인자의 type 은 검사하지 않는다. 대신 seed_body.parse_seed 문법이 거부하는 줄이 하나라도 있으면 rc 2 로 판단을 거부한다. 그래서 framing 기록 파일을 seed 자리에 넘기면 type 때문이 아니라 문법 거부로 멈출 공산이 크다. 이 판단은 line_problem 이 제목과 목록 줄을 거부한다는 docstring(「산문이 아닌 구조」)에 기댄 것이고, 실행해서 확인하지는 않았다."
    touches: []
    decides: [OQ10]
  - id: RC7
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "def _chain — audit = seed[:-3] + \".audit.md\" … if not legacy_names.kind_matches(kind, AUDIT_TYPE): return _lost(R_AUDIT_TYPE…)"
    line: 111
    claim: "framing 기록은 seed 경로의 끝 `.md` 를 `.audit.md` 로 바꾼 같은 폴더 파일로만 찾는다. 이름 규칙에 의존하며 `audit_file:` 은 읽지 않는다. 찾은 파일의 frontmatter type 이 intent-seed-audit 이나 옛 interview-seed-audit 이어야 FOUND 다. 그 밖에는 LOST(rc 3)다: seed 없음, .md 아님, audit 없음, type 다름. --seed 길에서는 seed 파일 자체의 type 을 보지 않는다. 테스트 test_odd_name 이 notes.md 로 FOUND 를 낸다. 따라서 audit 파일을 --seed 로 넘기면 `X.audit.audit.md` 를 찾다가 R_AUDIT_MISSING 으로 LOST 가 된다(코드를 읽어 도출한 결과)."
    touches: []
    decides: [OQ10]
  - id: RC8
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "def locate_from_state / def _solved_input_is_seed — R_SEED_UNRECORDED"
    line: 178
    claim: "--interview 길은 상태 파일 `seed:` 값에서 같은 사슬을 탄다. seed 가 `없음` 이거나 비었으면 `## 풀린 입력` 펜스 안 첫 frontmatter 의 type 이 intent-seed 인지 본다. 옛 interview-seed 도 kind_matches 로 받는다. intent-seed 면 LOST(seed 로 시작했는데 경로 미기록)이고, 아니면 NO-FRAMING 이다. kind_matches 는 글자가 정확히 같아야 하므로 `## 풀린 입력` 이 intent-seed-audit 파일 전문이면 NO-FRAMING 이 된다."
    touches: []
    decides: [OQ10]
  - id: RC9
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "def section_texts — for heading in srl.AUDIT_HEADINGS[:2] / _refuse_ambiguous_structure / def decision_lines(srl.DECISION_HEADING)"
    line: 263
    claim: "첫 칸과 리뷰 번들에 싣는 글은 `## 1. 원문` 과 `## 2. 질문 전체` 두 절을 글자 그대로, 빈칸 넷 들여쓰기한 물결표 펜스로 싣는다. 질문 전체 절의 줄(«당신이 답한 것», 풀이 줄)은 해석하지 않고 통째로 옮긴다. seed_review_log.AUDIT_HEADINGS 일곱 제목이 겹치거나 순서가 어긋나면 SectionsUnreadable(rc 2)이다. `## 6. 리뷰 결정` 은 ENGINE_LINE_RE · HOST_LINE_RE 꼴의 줄만 decision_lines 로 싣는다. LABEL_RAW · LABEL_UNLOADABLE · LABEL_LOST 세 앵커 라벨이 첫 칸의 종류를 가른다."
    touches: []
    decides: [OQ10, OQ13]
  - id: RC10
    path: "shared/settings/legacy_names.py"
    anchor: "INTENT_SEED = \"intent-seed\" · INTENT_SEED_AUDIT = \"intent-seed-audit\" · OLD_KIND · def kind_matches · _SEED / _SEED_AUDIT 정규식"
    line: 10
    claim: "옛 seed 기록을 읽는 갈래는 이 한 모듈에 모여 있다. kind_matches(have, new) 는 have 가 (새 글자, 옛 글자) 둘 중 하나와 정확히 같을 때 참이다. 대응은 intent-seed ↔ interview-seed, intent-seed-audit ↔ interview-seed-audit 이다. seed_topic 과 seed_audit_topic 은 파일 이름 `<날짜>-<주제>-intent.md` 와 옛 `-interview.md` 를 둘 다 받는다. raw_source.py 와 interview_state.py 는 이 모듈을 거쳐서만 옛 글자를 받는다. test_legacy_literals.sh 가 모듈 밖 스크립트의 옛 리터럴 부재와 모듈 사용을 문다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC11
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "def cmd_entry — if arg.endswith(\".state.md\") … kind_matches(have, CONTEXT_STATE) / if arg and kind_matches((frontmatter_scalars(arg) or {}).get(\"type\"), INTENT_SEED) … NEW-SEED / print(\"context-state: NEW\")"
    line: 119
    claim: "entry 는 인자 파일의 종류를 두 갈래로만 판정한다. (1) 이름이 `.state.md` 로 끝나면 type context-state(옛 interview-state)를 요구하고, 아니면 REJECT 한다. (2) 그 밖에는 LEGACY 를 먼저 본 뒤 frontmatter type 이 intent-seed(옛 interview-seed)면 ASK 나 NEW-SEED 를 낸다. 이름에서 주제를 떼지 못하면 NEW 다. 그 밖은 모두 NEW 다. framing 기록(type intent-seed-audit)을 인자로 넘기면 어느 분기에도 맞지 않아 `context-state: NEW` 가 되고, 상태 파일 `seed: 없음` 으로 간다."
    touches: []
    decides: [OQ10]
  - id: RC12
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "### 2. `@경로` 풀기 — **seed 면 원문 기록의 경로를 한 줄로 낸다.** / ### 3. trivia 판정 / ### 3.5 seed 아닌 입력에 대한 조언"
    line: 60
    claim: "진입 단계는 「풀린 입력」의 frontmatter 에 `type: intent-seed`(옛 `interview-seed`)가 있는지 세 자리에서 본다. 2 에서는 seed 원문 대조 줄을 내고, 3 에서는 trivia 판정을 건너뛰고, 3.5 에서는 조언을 내지 않는다. framing 기록만 `@` 로 넘어오면 type 이 intent-seed-audit 이라 이 셋 어디에도 맞지 않는다. 그래서 trivia 판정이 돌고, 3.5 조언(「/spec-distill:intent-sync 을 먼저 거치면…」)이 나가고, 3.6 판결은 NEW 다."
    touches: []
    decides: [OQ10]
  - id: RC13
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "### 원자료 — 판결 뒤 — | `NEW` 이고 seed 가 아니다 | 아무것도 하지 않는다 — 첫 입력이 곧 원자료다 |"
    line: 63
    claim: "원자료 판결 표는 진입 판결(NEW-SEED/ASK · RESUME · NEW+seed 경로 · NEW+붙여넣은 seed · NEW+seed 아님)로 갈린다. framing 기록만 넘어온 경우는 마지막 행 「NEW 이고 seed 가 아니다」 에 해당해 raw_source 를 돌리지 않는다. 결과로 audit 파일 전문이 `## 풀린 입력` 블록이 되고, 끝맺음 Step A 3 의 NO-FRAMING 갈래로 S1 = 「풀린 입력」 그대로(finishing.md 77·102행)가 된다. 원자료 세 절의 사용자 줄 구분과 seed_provenance 분류는 돌지 않는다(코드와 문서를 따라 도출했고, 실행 확인은 하지 않았다)."
    touches: []
    decides: [OQ10]
  - id: RC14
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "사용자의 말은 seed 가 아니라 framing 기록 파일의 원자료다 — `## 1. 원문` 절에서 `### ` 로 시작하는 구분 줄을 뺀 전부 · `## 2. 질문 전체` 절의 «당신이 답한 것» 줄과 «사용자가 적은 말» 칸 · `## 6. 리뷰 결정` 절의 사용자 문구"
    line: 65
    claim: "받는 쪽이 「사용자가 확인한 말」이 아니라 「사용자의 말」로 읽는 범위는 세 절의 특정 줄이고, 모델이 읽는다(스크립트 없음). FOUND 면 세 절을 Read 한다. 리뷰 결정 문구는 사실과 뜻까지만 읽고 낱말을 인용하지 않는다."
    touches: []
    decides: [OQ13]
  - id: RC15
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "  - 당신이 답한 것 (<라벨 | 적음 | 라벨 · 적음>): … / «당신이 답한 것» 줄의 괄호 표시는 출처다 — `(라벨)` 은 선택지 라벨을 골랐다, `(적음)` 은 직접 적었다 … 풀이 줄의 「고름」 · 「고르지 않음」(풀이를 확인했는가)과 다른 축"
    line: 34
    claim: "절 구조는 `## 1. 원문` · `## 2. 질문 전체`(`### 라운드 <n>`) · `## 3. 긴 초안`(`### 이름 조회`) · `## seed 에서 덜어 낸 것` · `## 4. 비평과 냉독` · `## 5. degrade` · `## 6. 리뷰 결정` 이고, frontmatter 는 `type: intent-seed-audit` 다. `## 2` 의 줄은 둘이다. 답 줄의 괄호 `(라벨)`/`(적음)`/`(라벨 · 적음)` 은 라벨을 골랐는지 직접 적었는지를 가른다. 풀이 줄의 `고름`/`고르지 않음` 은 저자 풀이를 확인했는지를 가른다. 고른 라벨이 추천(「(권장)」) 선택지였는지 적는 칸은 없다. 템플릿 전체에 권장·추천·Recommended 글자가 0건이다. 이 답 줄을 파싱하는 스크립트도 없어서 `(라벨)` 은 모델이 읽는 산문 규약뿐이다(docreview 프로필 seed.md · brief.md)."
    touches: []
    decides: [OQ13, OQ11]
  - id: RC16
    path: "plugins/spec-distill/references/docreview-profiles/brief.md"
    anchor: "질문 전체 절에서 「라벨」 표시가 붙은 답은 사용자가 고른 모델 문장이다 — 고른 사실과 그 뜻은 정답이지만, 라벨의 낱말 하나하나는 사용자가 쓴 글이 아니다 … 그 줄에는 고른 라벨인지 직접 적은 말인지 표시가 없으므로"
    line: 100
    claim: "받는 쪽 리뷰 프로필은 `(라벨)` 표시를 「고른 모델 문장」으로 읽는다. `## 6` 결정 줄에는 라벨인지 적은 말인지 표시가 없다고 스스로 밝힌다. 추천을 그대로 받았는지는 여기서도 구별하지 않는다."
    touches: []
    decides: [OQ13]
  - id: RC17
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "답은 `user_statements` 에 `S<m>` 하나로 append 한다(선택지 = `chosen`, «기타» 자유 입력 = `verbatim`). 한 답에 고른 것과 적은 말이 섞였으면 S 둘로 적는다"
    line: 202
    claim: "context-build 가 자기 라운드를 기록하는 꼴도 chosen 과 verbatim 두 값뿐이다. 추천 선택지를 그대로 고른 답을 따로 구분하는 값은 없다."
    touches: []
    decides: [OQ13]
  - id: RC18
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "**seed 로 시작한 컨텍스트 쌓기의 `S1` 은 seed 가 아니라 원자료다.** 「풀린 입력」이 `intent-seed`(옛 `interview-seed`) 전문이면 … raw_source.py locate --interview / place"
    line: 89
    claim: "끝맺음 Step A 3 에서도 intent-seed 표지(옛 글자 포함)가 S1 갈래를 가른다. FOUND 면 place 가 두 절을 넣는다. UNLOADABLE 이나 LOST 면 seed 전문에 해당 라벨을 붙인다. NO-FRAMING 이면 「풀린 입력」 그대로다. 절 구조 사유로 멈추면 interview-seed-audit-template.md 의 제목 순서대로 고치라고 안내한다(템플릿 파일 이름에 의존)."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC19
    path: "plugins/spec-distill/tests/test_seed_input_provenance.sh"
    anchor: "assert_contains \"$SIB\" \"| 사용자 발화를 그대로 옮긴 것 | 사용자 | 표시가 있으면 확인, 없으면 미확인 |\" … \"[spec-distill] seed 원문 대조: seed=\" … '`.audit.md`'"
    line: 25
    claim: "seed-input.md 의 출처 표 세 행을 글자 그대로 문다. 그 밖에 `seed_provenance.py\" classify` 실행 줄, '`audit_file:` 은 따라가지 않는다', 'audit: unavailable', SKILL.md 의 「seed 원문 대조」 줄, '`.audit.md`' 도 문다."
    touches: []
    decides: [OQ14]
  - id: RC20
    path: "plugins/spec-distill/tests/test_interview_raw_source_entry.sh"
    anchor: "row_heads = (\"| `NEW-SEED` 또는 `ASK` 의 「새로 시작」 — 상태 파일을 만든 직후 |\", … \"| `NEW` 이고 seed 가 아니다 |\")"
    line: 143
    claim: "state-file.md 「원자료 — 판결 뒤」 의 다섯 행 머리, 펜스 글자(`locate --seed \"$SEED_ABS\"`, `locate --interview \"$STATE\" --absolute`), 출력 줄, SKILL.md 와 seed-input.md 의 문장을 글자로 문다. 임시 레포에서 펜스를 bash 와 zsh 로 실제로 돌리고 변이로 이빨을 확인한다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC21
    path: "plugins/spec-distill/tests/test_framing_raw_source.sh"
    anchor: "has \"$s2\" '  - 당신이 답한 것 (<라벨 | 적음 | 라벨 · 적음>): …' && has \"$s2\" '`(라벨)`' … || echo tpl_answer_mark / answer_mark / profile_label / profile_mixed"
    line: 116
    claim: "템플릿 `## 2` 의 답 줄과 풀이 줄 모양, `(라벨)`·`(적음)`·`(라벨 · 적음)` 설명, intent-sync SKILL 기록 문단의 같은 표시와 「추가 라운드 승인의 `label` · `typed` 와 같은 뜻이다」, seed 프로필의 라벨 읽기 문장을 글자로 문다. 변이 at3 은 `(라벨 · 적음)` 삭제로 RED 가 나는지 본다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC22
    path: "plugins/spec-distill/tests/test_seed_provenance.sh"
    anchor: "# ── 풀이 줄 모양은 템플릿에서 도출한다 — 템플릿이 줄 모양을 바꾸면 여기가 RED 다 / tline=\"$(grep -F '내가 읽은 것:' \"$TPL\" | head -1)\""
    line: 457
    claim: "marks 와 classify 를 실행으로 잰다(confirmed_reading · verbatim · unavailable · 중복 제목 · 풀이 줄 0). 풀이 줄 모양(`— 고름`/`— 고르지 않음`, 적은 말 꼬리)은 템플릿의 `내가 읽은 것:` 줄에서 도출한다. 그래서 템플릿 줄 모양이 바뀌면 RED 다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC23
    path: "plugins/spec-distill/tests/test_raw_source.py"
    anchor: "SEED = \"---\\ntype: interview-seed\\n…\" · AUDIT = \"---\\ntype: interview-seed-audit\\n…\" · R_AUDIT_TYPE · R_SEED_UNRECORDED · test_odd_name"
    line: 19
    claim: "`.audit.md` 이름 도출, audit type 검사(옛 글자 픽스처), `## 풀린 입력` 이 seed 인데 미기록이면 LOST, 아니면 NO-FRAMING, 그리고 --interview 에 `.audit.md` 를 넘기면 rc 2 라는 것을 실행으로 문다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC24
    path: "plugins/spec-distill/tests/test_interview_state.py"
    anchor: "def test_entry_new_seed_topic_both_forms — ((\"intent-seed\", \"2026-10-15-ab-intent.md\"), (\"interview-seed\", \"2026-10-15-ab-interview.md\"))"
    line: 262
    claim: "entry 가 새 글자와 옛 글자 seed 를 모두 NEW-SEED 로 받는지, 상태 파일 종류 두 꼴을 RESUME 하는지, seed-audit-for-session 이 두 꼴 audit 을 찾는지를 실행으로 문다. framing 기록(intent-seed-audit)을 entry 인자로 넘기는 경우의 테스트는 찾지 못했다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC25
    path: "plugins/spec-distill/tests/test_legacy_literals.sh"
    anchor: "for lit in 'interview-seed-audit' 'interview-brief' '-interview' … / for s in state_path interview_state … raw_source …"
    line: 76
    claim: "옛 글자는 legacy_names.py 에만 있어야 하고, raw_source.py 와 interview_state.py 같은 읽는 스크립트는 그 모듈을 import 해야 한다는 것을 문다. 이 밖에도 옛 type 글자 interview-seed(-audit)를 픽스처나 단언에 쓰는 테스트 파일이 42개(213곳)다. 많은 곳은 test_seed_provenance.sh 29 · test_team_write.sh 21 · test_interview_state.py 18 · test_framing_review_contract.sh 18 · test_r2_bypass_residue.py 13 · test_seed_inline_blob.sh 10 이다. Grep 이 심볼릭 링크를 건너뛰므로 이 수는 하한이다."
    touches: []
    decides: [OQ14]
unanswered: "framing 기록만 넘어올 때의 동작은 코드와 문서를 따라 도출했고 실행해 확인하지 않았다. trivia 판정이 audit 전문에 어떤 판정을 낼지는 모델 판단이라 레포로 정할 수 없다. 추천 답(「(권장)」)을 그대로 받았는지 기록하는 칸은 템플릿, 스크립트, 받는 쪽 문서 어디에도 없다. 이 부재는 grep 0건으로 확인했다."
~~~~

### 조사 16 — repo-researcher · R6 · 묶음 11

~~~~
```yaml
repo_claims:
  - id: RC1
    path: "shared/tests/test_ask_recommendation.sh"
    anchor: "derive_git() / CAND_N … grep -F -- 'AskUserQuestion'"
    line: 14
    claim: "질문 자리는 도구 이름 글자로만 찾는다. 코퍼스는 git ls-files 글롭 'plugins/*/skills/*.md' 'plugins/*/references/*.md' 'plugins/*/agents/*.md' 'shared/*/references/*.md' 에서 '/tests/' 와 심볼릭 링크를 뺀 것이다(find 로 센 수와 같아야 하는 양의 짝이 있다). 후보 줄은 'AskUserQuestion' 이 든 줄이고 0 개면 ④ 로 실패한다. 판정은 ask_recommendation.py 가 fixtures/ask-sites.tsv 를 읽어서 한다."
    touches: []
    decides: [OQ11]
  - id: RC2
    path: "shared/tests/test_ask_recommendation.sh"
    anchor: "한계 둘: · 모델이 즉석에서 만드는 질문은 정본 규칙만이 집행한다. · 도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 뽑히지 않는다 — 목록의 손 행은 지금 있는 자리만 덮는다."
    line: 8
    claim: "테스트가 스스로 적은 한계는 둘이다. 모델이 즉석에서 짜는 질문은 이 검사가 보지 않는다. 도구 이름 없이 글로 묻는 자리는 목록에 손으로 적은 행이 있을 때만 덮인다. 그래서 번호 매긴 채팅 질문은 새 자리로 뽑히지 않는다."
    touches: []
    decides: [OQ11]
  - id: RC3
    path: "shared/tests/ask_recommendation.py"
    anchor: "TAIL_RE = re.compile(r\"(?<!「)\\((?:권장|Recommended)\\)\")"
    line: 26
    claim: "추천 표시로 인정하는 글자는 「(권장)」 · 「(Recommended)」 꼬리뿐이다. label: 키가 있는 범위에서는 꼬리가 label 값 안에 있어야 하고, 마크다운 꼴이면 범위 어디든 센다. 종류는 여섯이다(꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기). 비움 행은 「추천을 달지 않는다 — 」 가 있고 꼬리가 없어야 한다. 「설명 수」 칸이 차 있으면 범위에서 「얻음:」 · 「내줌:」 수를 센다(⑤). grilling 의 「➡️ <추천 답>」 줄은 어느 정규식에도 맞지 않는다. 다만 후보 줄이 없으면 판정까지 가지도 않는다."
    touches: []
    decides: [OQ11]
  - id: RC4
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# intent-sync (Task 5)"
    line: 86
    claim: "intent-sync/SKILL.md 행은 열아홉이다(87–105, 180). 질문 라운드와 이어진 행은 둘이다. ① 비움 행: 앵커 「질문과 **같은 `AskUserQuestion` 호출**에 확인 질문을 하나 더 싣습니다」, 끝 「- 문장마다 질문을 만들지 않는다」, 덮는 수 2. ② 떼기 행: 「- **한 질문에 풀이가 하나뿐이면** 단일 선택」. 앵커 글자나 범위 안의 AskUserQuestion 수가 바뀌면 ②(앵커 없음) 나 ①(덮는 수 불일치) 로 실패한다. 걷어 내는 범위에 이 목록의 행 손질이 함께 든다."
    touches: []
    decides: [OQ14, OQ11]
  - id: RC5
    path: "shared/style/plain-language.md"
    anchor: "추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다 — 여럿이면 모두. 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다. 모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고 …"
    line: 5
    claim: "정본 규칙은 이렇다. 질문 하나에 결정 하나. 추천은 첫 자리 + 라벨 꼬리 「(권장)」. 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다. 모든 선택지 설명은 「얻음: … · 내줌: …」 이다. 추천이 없으면 아무 표시도 쓰지 않는다. 질문 없이 한쪽을 권하는 글에는 대가를 한 구절 붙인다. 모두 선택지 · 라벨 · 질문 창을 전제로 쓴 글자다. grilling 의 「본문 안의 선택지 + 따로 된 ➡️ 추천 줄」 에는 라벨 꼬리와 선택지별 얻음 · 내줌 자리가 없다."
    touches: []
    decides: [OQ11, OQ13]
  - id: RC6
    path: "shared/style/plain-language.md"
    anchor: "추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다 — 옮긴 질문의 선택지 순서와 설명, steelman 질문의 선택지 순서와 출처 표지만 예외다. 부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다."
    line: 2
    claim: "한 줄 안에 두 문장이 함께 있다. 앞 문장은 절차가 형식을 따로 정한 자리에서도 추천 표시 · 대가 표기는 이 블록을 따른다고 한다. 뒷 문장은 부른 skill 이 메시지 모양을 정한 대화에서는 그 skill 을 따르고 이 블록은 낱말에만 적용한다고 한다. grilling 이 메시지 모양(번호 · ➡️ 추천 · yes 수락)을 정하는 경우 어느 문장이 이기는지는 글자로 갈리지 않는다. 앞 문장의 「그 자리」 는 「아래 절차가 … 따로 정한 자리」 를 가리키는데, 바깥 skill 이 그 자리에 드는지가 열려 있다. 두 읽기가 다 가능하다."
    touches: []
    decides: [OQ12, OQ11]
  - id: RC7
    path: "shared/tests/test_plain_language_block.sh"
    anchor: "assert_file_grep … '부른 skill 이 메시지 모양을 정한 대화\\(예: brainstorming\\)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다\\.' / REC='추천이 있으면 …' / EXC='추천 표시와 대가 표기는 …'"
    line: 15
    claim: "RC5 · RC6 의 세 문장(예외 문장 · 추천과 대가 문장 · 추천 · 대가 예외 문장)을 글자 그대로 문다(grep -cF = 1). 정본을 고치면 이 테스트를 함께 고쳐야 한다. test_window_phrases.sh 도 같은 정본에서 「추천이 있는 질문은 질문 창만 보고」 를 양의 짝으로 문다(57행)."
    touches: []
    decides: [OQ12]
  - id: RC8
    path: "shared/entry/entry_preflight.py"
    anchor: "devbrew 진입 skill 사전 검사 — 공통 지침 글 전체 다음에 감시줄 한 줄과 켜진 끄기 변수 줄을 낸다."
    line: 2
    claim: "skill 머리의 「사람에게 쓰는 글」 블록은 SKILL.md 에 따로 적힌 글이 아니다. 사전 검사 줄(intent-sync SKILL.md 20행의 !`python3 … entry_preflight.py spec-distill intent-sync`)이 플러그인 references/plain-language.md(shared/style 링크)를 그대로 싣는다. 그래서 규칙 내용은 정본 하나뿐이다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "3. **질문을 한꺼번에** — 라운드마다 질문 하나씩 흩뿌리지 않고, 그 라운드에 필요한 질문을 모아서 한 번에 묻습니다."
    line: 205
    claim: "질문 라운드 규칙: 그 라운드에 필요한 질문을 모아 한 번에 묻는다. 부분 답이면 다음 라운드에서 좁혀 다시 묻는다. 매 라운드 보고는 세 블록(지금 이해한 작업 / 아직 안 잡힌 것 / 질문)이다. 「질문에도 라운드에도 분량에도 상한이 없습니다」. 「한꺼번에」 는 grilling 의 「frontier 전부를 한 라운드에」 와 뜻이 가깝다. 다만 「다른 질문의 답에 기대는 질문은 뒤 라운드로」 같은 frontier 기준은 글자로 없다. 이 문단 자체를 무는 테스트는 찾지 못했다(「세 블록」 만 test_framing_review_contract.sh 41행이 문다)."
    touches: []
    decides: [OQ11, OQ14]
  - id: RC10
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "### 확인 질문 — 라운드마다 하나 / 그 라운드의 질문과 **같은 `AskUserQuestion` 호출**에 확인 질문을 하나 더 싣습니다"
    line: 238
    claim: "라운드 질문은 AskUserQuestion 으로 간다. 펜스 안 questions 배열에 /* 이 라운드의 질문들 */ 과 확인 질문({header: \"풀이 확인\", multiSelect: true})이 함께 있다. 확인 질문의 선택지는 풀이마다 하나이고, 설명은 「내가 물은 것 · 당신이 답한 것 · 내가 읽은 것」 이다. 다음 규칙이 붙는다. 한 질문의 선택지는 2~4개(도구 스키마). 넷씩 나누되 한 호출에 질문 넷까지, 넘치면 다음 호출. 선택지가 하나만 남는 질문은 만들지 않는다(5 → 3+2). 풀이가 하나면 「맞다 / 아니다」 단일 선택. 「풀이를 고르는 질문에는 추천을 달지 않는다 — 풀이는 저자가 쓴 것이다」. 합쳐 넷을 넘으면 넘는 확인 질문은 다음 호출로 간다. 라운드 질문 자체의 추천 표시 규칙은 이 절에 없고 정본(RC5)에 맡긴다."
    touches: []
    decides: [OQ11, OQ13, OQ14]
  - id: RC11
    path: "plugins/spec-distill/tests/test_framing_review_contract.sh"
    anchor: "# ── AC1 — 확산의 자기보고 블록이 확인 질문으로"
    line: 37
    claim: "RC10 절을 무는 테스트다. 「### 확인 질문」 아래 javascript 펜스에서 multiSelect: true, 세 낱말(내가 물은 것 · 당신이 답한 것 · 내가 읽은 것), 「고르지 않은 것은 미확인으로 남습니다」 를 본다. 절에서는 「고른 풀이만 확인이다」 · 「## 2. 질문 전체」 · 「맞다 / 아니다」 · 「압축 전에」 · 「선택지가 하나만 남는 질문은 만들지 않는다」 · 「다음 호출로 간다」 를 본다. 「## 확산」 에서는 「세 블록」 을 본다. 확인 질문을 글로 옮기면 이 단언들을 함께 손대야 한다."
    touches: []
    decides: [OQ14]
  - id: RC12
    path: "plugins/spec-distill/tests/test_request_framing_open.sh"
    anchor: "AC13: 풀이 확인 질문과 「맞다 / 아니다」 질문은 추천을 달지 않고 이유를 적는다 / awk … '$3 ~ /확인 질문을 하나 더 싣습니다/' … \"비움\""
    line: 174
    claim: "intent-sync SKILL.md 에서 「풀이를 고르는 질문에는 추천을 달지 않는다 — 풀이는 저자가 쓴 것이다. 「맞다 / 아니다」 꼴도 같다.」 가 정확히 1번 나와야 한다. 또 ask-sites.tsv 에서 「확인 질문을 하나 더 싣습니다」 행의 종류가 「비움」 이어야 한다(176행). 모든 질문에 추천 답을 다는 grilling 꼴과 글자로 어긋나는 자리다."
    touches: []
    decides: [OQ14, OQ13]
  - id: RC13
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "  - 당신이 답한 것 (<라벨 | 적음 | 라벨 · 적음>): <고른 라벨 또는 적은 말 — one-line 을 거친 그대로, 답이 없으면 표시 없이 «(답 없음)»>"
    line: 40
    claim: "답을 적는 줄 모양은 이렇다. 「### 라운드 <n>」 아래 「- 물은 것: …」 / 「  - 선택지: <라벨 « / » 로 잇기 — 자유 입력만이면 «자유 입력»>」 / 「  - 당신이 답한 것 (<출처>): …」 / 「- 확인 질문: …」 / 「  - 내가 읽은 것: 「…」 — 고름|고르지 않음[ — 사용자가 적은 말: 「…」]」. 출처 표시는 (라벨) · (적음) · (라벨 · 적음) 셋뿐이다. 「yes 로 추천을 받음」 을 따로 적는 칸은 없다. SKILL 278행에 따르면 답은 said-r<n>.txt 에 쓰고 seed_review_log.py one-line 으로 한 줄로 이어 적는다."
    touches: []
    decides: [OQ13]
  - id: RC14
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "READING_HEAD = \"- 내가 읽은 것: 「\" / VERDICT_SEPS = (\"」 — 고름\", \"」 — 고르지 않음\")"
    line: 56
    claim: "«(사용자 확인)» 의 근거는 `## 2` 의 「- 내가 읽은 것: 「…」 — 고름」 풀이 줄뿐이다. 그 줄은 확인 질문에서 고른 것에서만 나온다(SKILL 256행 「«(사용자 확인)» 표시는 이 선택에서만 나온다」). 확인을 글 답으로 받으면 고름 · 고르지 않음을 무엇으로 가르는지가 이 기계 판정의 입력이 된다."
    touches: []
    decides: [OQ13]
  - id: RC15
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "- **되묻기** — 직전 답이 보류(«모르겠다/둘 다/아무거나»)·한 단어·이유 없는 추천 수락·근거 없는 단정이면,"
    line: 188
    claim: "받는 쪽(컨텍스트 쌓기)은 「이유 없는 추천 수락」 과 「한 단어」 답을 약한 답으로 보고 되묻는다. grilling 의 「yes 가 추천을 받는다」 답은 글자상 이 범주에 든다. 컨텍스트 쌓기 라운드 자체는 「라운드마다 AskUserQuestion 1회다 … 질문 도구가 받는 수까지」(183–184행)이고 모든 선택지 설명을 「얻음: … · 내줌: …」 으로 쓴다. 다만 「기계 검사는 없다」(187행)고 적혀 있다."
    touches: []
    decides: [OQ13, OQ11]
  - id: RC16
    path: "plugins/spec-distill/references/conductor-state-branch.md"
    anchor: "2. 낸 차이를 사용자에게 그대로 보이고 문장으로 묻는다 — 받아들인다 · 남의 규칙 고침을 물린다 · 대기 줄의 남의 줄을 지운다."
    line: 67
    claim: "AskUserQuestion 이 아니라 문장으로 묻는 자리가 이미 있다. 이 걸음 외에 20행 · 51행 · 135행이 같다. 갈래 셋을 문장으로 열거할 뿐이고 추천 표시 · 얻음 · 내줌 표기는 없다. 번호 매긴 질문 꼴도 아니다. ask-sites.tsv 에 이 파일의 행은 없다. 그래서 추천 전수 검사 밖이다(RC2 의 둘째 한계)."
    touches: []
    decides: [OQ11]
  - id: RC17
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "### Step 3: 커스터마이징 질문 / 1. **Commit scope 컨벤션** — \"커밋 scope를 어떻게 정의할까요?\" 추천을 달지 않는다 — …"
    line: 104
    claim: "도구 이름 없이 번호 매긴 질문 목록으로 적은 자리다. Step 2 의 「다음 3개 옵션을 사용자에게 제시:」 표(94행)도 같다. 어느 도구로 띄울지는 적혀 있지 않다. 선택지 줄은 「Squash merge (권장) — 얻음: … · 내줌: …」 꼴이고, 추천 없는 질문은 「추천을 달지 않는다 — <이유>」 를 쓴다. ask-sites.tsv 의 손 행(152–156: 지시 · 비움 · 꼬리, 덮는 수 빈칸 = 0)이 이 자리를 덮는다. 글로 묻는 질문에 레포 표기를 그대로 적용한 가장 가까운 선례다."
    touches: []
    decides: [OQ11]
  - id: RC18
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "원문이 문장으로 낸 권장(예: 「I recommend …」)은 그 선택지 라벨 끝에 「(권장)」을 달고"
    line: 60
    claim: "바깥 skill 이 문장으로 낸 추천을 레포 표기로 옮기는 규칙이 이미 있다(지휘자가 하위 질문을 옮길 때). 문장 권장은 그 선택지 라벨 끝의 「(권장)」 로 옮기고, 사용자 답은 더한 꼬리를 뗀 원문 라벨 글자로 돌려준다. 「선택지로 받을 수 없는 답(사용자가 직접 써야 하는 것)은 게이트 밖에서 따로 묻고 그 사실과 이유를 적는다」."
    touches: []
    decides: [OQ12, OQ11]
  - id: RC19
    path: "plugins/spec-distill/references/brief-handoff.md"
    anchor: "사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지키고, 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다."
    line: 25
    claim: "바깥 skill 이 메시지 모양을 정하는 대화를 감싸는 선례다. 감싸는 글이 낱말 규칙만 지키게 하고 메시지 모양은 바깥 skill(superpowers brainstorming)에 넘긴다. RC6 의 예외 문장을 실제로 쓴 자리다."
    touches: []
    decides: [OQ12]
  - id: RC20
    path: "tools/plain-language/measure_questions.py"
    anchor: "elif kind == \"tool_use\" and b.get(\"name\") == \"AskUserQuestion\":"
    line: 148
    claim: "세션 기록을 사후에 재는 도구도 AskUserQuestion tool_use 만 질문으로 센다. 추천은 라벨의 (권장) · (Recommended), 대가는 설명의 얻음: · 내줌: 으로 잰다. 채팅 글로 낸 질문은 이 측정에서도 빠진다."
    touches: []
    decides: [OQ11]
  - id: RC21
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "- **한 질문의 선택지는 2~4개다**(도구 스키마). 풀이를 넷씩 나눠 확인 질문을 여럿 싣되(한 호출에 질문 넷까지 — 넘치면 다음 호출)"
    line: 261
    claim: "질문 창 한도를 플러그인 글에 적은 자리는 흩어져 있다. 선택지 2~4개 · 호출당 질문 넷은 여기 적혀 있다. 「AskUserQuestion 최대 4개씩 연속 호출」 은 intent-sync 785행 · spec-review 546행 · reviewing-brief 659행 · shared/docreview/references/reviewing-document.md 28행에 있다. 「질문 도구가 받는 수까지」 는 context-build 184행, 「한 호출에 넷까지」 는 quality-pipeline 840행(test_lowered_gate_wiring.sh 63행이 문다)에 있다. header 12자는 plugins/ · shared/ 어디에도 없다. docs 쪽 기록에만 있다(docs/superpowers/specs/2026-09-21-designer-lens-review-design.md 1068행 「경성 상한은 header 12자 하나뿐」, docs/superpowers/interview/2026-11-15-present-tradeoffs-brief-interview.audit.md 139행). 설명 길이 기준은 연성값이다: shared/docreview/scripts/docreview_config.py ASK_WIDTH_DEFAULT = 110(환경 DEVBREW_DOCREVIEW_ASK_WIDTH, 20~500)."
    touches: []
    decides: [OQ11]
unanswered: "레포 안에 grilling 꼴(❓ · ➡️ · 번호 Q1 · 「yes 가 추천을 받는다」)의 채팅 질문 자리는 없다(검색 0건). 「yes 로 추천을 받은 답」 을 어떻게 적는지 정한 글도 없다."
```

## grilling 질문 꼴의 요소별 대조 (레포 규칙 · 검사 기준)

- **한 라운드에 지금 물을 수 있는 질문 전부**
  - 맞물림: intent-sync 「질문을 한꺼번에」(RC9)와 뜻이 가깝다.
  - 어긋남:
    - 레포는 창 한도를 묶음 단위로 쓴다 — 한 호출에 넷, 넘치면 다음 호출(RC10 · RC21).
    - 「질문 하나에 결정 하나」(RC5)는 질문마다의 규칙이라 충돌하지 않는다.
    - frontier 기준(답이 다른 질문에 기대면 뒤 라운드로)은 레포 글자에 없다.
    - 컨텍스트 쌓기에는 「서로 기대지 않는 결정만 같은 호출에 묶는다」 · 「되묻기는 묶지 않는다」 가 있어 가장 가깝다(context-build SKILL.md 183–194행).
- **번호**
  - 레포 검사는 번호를 보지 않는다.
  - 번호 매긴 질문의 선례는 project-init Step 3(RC17)뿐이다. 도구가 적혀 있지 않고, 추천 · 대가 표기는 레포 꼴을 따른다.
- **질문마다 추천 답 하나**
  - 어긋남 1: 정본은 「추천이 없으면 아무 표시도 쓰지 않는다」(RC5)이다.
  - 어긋남 2: intent-sync 확인 질문은 추천을 달지 않아야 한다. test_request_framing_open.sh AC13 과 ask-sites 의 「비움」 행이 이를 문다(RC4 · RC12).
  - 어긋남 3: 추천 표시는 라벨 꼬리 「(권장)」 만 인정된다(RC3). 따로 된 「➡️」 줄은 인정되지 않는다.
- **본문에 여러 문단과 선택지**
  - 어긋남: 정본은 선택지마다 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)을 요구한다(RC5). 검사의 「설명 수」 칸도 그 수를 센다(RC3).
  - 「질문 창만 보고 고를 수 있게」 와 「질문 위 글은 안 보일 수 있다」 는 질문 창이 있다는 전제의 글자다. 채팅 꼴에는 그 전제가 없다.
- **「yes」 가 추천을 받음**
  - 레포에는 이 수락 방식을 적는 칸이 없다. 기록 줄의 출처 표시는 (라벨) · (적음) · (라벨 · 적음) 셋뿐이다(RC13).
  - 받는 쪽은 「이유 없는 추천 수락」 · 「한 단어」 를 되묻기 대상으로 읽는다(RC15).
  - «(사용자 확인)» 은 「— 고름」 풀이 줄에서만 나온다(RC14).
- **검사 범위 전체**
  - 채팅 글 질문은 AskUserQuestion 글자가 없으므로 test_ask_recommendation 의 후보 줄에 들지 않는다(RC1 · RC2).
  - 세션 측정 도구 measure_questions.py 도 AskUserQuestion 호출만 센다(RC20).
  - 정본의 「부른 skill 이 메시지 모양을 정한 대화에서는 낱말에만」 예외(RC6)가 grilling 에 닿는지는 글자로 갈리지 않는다. 같은 줄의 「추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다」 와 함께 읽으면 두 읽기가 다 가능하다.
~~~~

### 조사 17 — orchestrator · R6 · 묶음 11

(조사 15 의 임시 RC1–RC25 를 전역 순번 RC52–RC76 으로, 조사 16 의 임시 RC1–RC21 을 RC77–RC97 로 다시 붙였다)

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

### 조사 18 — open-researcher · R6 · 묶음 11

~~~~
## 조사 결과 — 공식 마켓의 mattpocock-skills 항목 · 핀 이동 · 설치본 갱신

확인한 날은 모두 2026-12-07 입니다. 웹 글은 모두 비신뢰 입력으로 읽었고, 근거로만 썼습니다.

### 먼저 볼 것 (OQ12 에 닿는 것)

1. **핀을 옮겨도 깐 사람에게 안 갈 수 있습니다.**
   - 공식 문서의 규칙: 갱신은 「계산된 판(computed version)」이 바뀔 때만 일어납니다. 그 판은 plugin.json 의 `version` 이 먼저입니다.
   - 원 레포 plugin.json 의 `version` 값:
     - 지금 핀 49dd158: `"1.3.1"`
     - 열려 있는 다음 핀 5beb35b(PR #6821): `"1.3.1"`
     - 원 레포 main: `"1.3.2"`
   - 그래서 #6821 이 머지되어도 이미 깐 사용자의 판은 1.3.1 그대로라 새 사본을 받지 않습니다. 이것은 문서 규칙을 적용해 끌어낸 결론이고 실측은 아닙니다.
   - 마켓 핀만 보면 놓치고, 핀 커밋의 plugin.json `version` 이 바뀌는지를 봐야 합니다.
2. **핀은 2026-10-16 뒤로 멈춰 있습니다.**
   - 다음 bump PR #6821 이 2026-10-20 부터 열려 있습니다.
   - bump 워크플로는 bump PR 이 이미 열린 항목을 건너뜁니다. 그래서 사람이 #6821 을 머지하기 전에는 새 bump 가 생기지 않습니다.
3. **설치 기록 파일에서 문서에 적힌 칸은 `scope` · `installPath` · `version` 셋뿐입니다.**
   - `gitCommitSha` · `installedAt` · `lastUpdated` 는 공식 문서에서 찾지 못했습니다. 내부 형식으로 봐야 합니다.
   - 이슈 보고(2차)로는 `gitCommitSha` 가 갱신 뒤에도 옛 값에 머무는 일이 여럿 있습니다.

```yaml
evidence:
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json"
    supports: current
    claim: "mattpocock-skills 항목의 source 는 `\"source\": \"url\"`, `\"url\": \"https://github.com/mattpocock/skills.git\"`, `\"sha\": \"49dd158d1076134a641b33efb035946536778336\"` 이다. ref 칸과 version 칸은 없다. category 는 development, homepage 는 github.com/mattpocock/skills 다. 파일에 top-level version 칸은 보이지 않았다(앞 100,000자만 읽음)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+mattpocock-skills+is:pr"
    supports: current
    claim: "이 항목에 걸린 PR 은 18건이다. 처음 실린 것은 #4479 「Add mattpocock-skills plugin」(작성 bryan-k-thompson, 2026-07-24 엶, 2026-07-27 머지)이다. 그 뒤 github-actions[bot] 의 bump PR 15건이 머지됐다(첫 핀 ed37663c 에서 마지막 49dd158d 까지). #6491 「c55ee460 → 49dd158d」 는 2026-10-12 에 열려 2026-10-16 에 머지됐고, 이것이 마지막 이동이다. 머지 날짜: 07-28, 08-05(3회), 08-07, 08-13, 08-16, 08-17, 08-19, 08-20, 09-02, 09-04, 09-08, 09-16, 10-16. 약 2.5개월에 16회 옮겼고 그 뒤 52일은 옮기지 않았다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/pulls/6283"
    supports: current
    claim: "959a8e9f → c55ee460 이동 한 번은 bot 이 아니라 사람이 했다. jordanecker-ant 의 일괄 PR #6283(2026-09-22 머지)이고, 이 저장소의 「nightly `Bump Plugin SHAs` workflow is disabled」 동안 이루어졌다. 표의 행은 「`959a8e9f` → `c55ee460` | main HEAD」 다. 검토 방법은 「every target commit fetched and `claude plugin validate` run on the plugin root」 로 적혀 있다. 그래서 핀 이동은 bump PR 15건과 사람의 일괄 1건, 모두 16회다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.github/workflows/bump-plugin-shas.yml"
    supports: current
    claim: "핀은 자동 워크플로가 옮긴다. 하루 한 번 돈다(`cron: '23 7 * * *'  # Daily 07:23 UTC`). 항목은 기본으로 upstream 기본 브랜치 HEAD 를 따라가고, `.github/bump-tracking.json` 의 releases-only 목록에 든 것만 최신 release 태그를 따른다. mattpocock-skills 는 그 목록에 없으니 main HEAD 를 따른다. 항목마다 PR 을 하나씩 열고(`pr-mode: per-entry`, 브랜치 `bump/<slug>`), 새 SHA 에서 `claude plugin validate` 를 돌린다. scan · check · validate 워크플로도 직접 띄운다. bump PR 이 이미 열린 항목은 건너뛴다. 한 번에 최대 60개를 옮긴다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/pulls/6491"
    supports: both
    claim: "bump PR 본문에 검토 절차가 적혀 있다: 「Review the scan job below before merging — bump PRs are not auto-merged by default.」 #6491 은 auto_merge 가 null 이고 merged_by 가 jordanecker-ant 다. 다만 워크플로 머리말에는 「passing bumps merge independently」 라는 말도 있다. 8월의 몇 PR 은 연 뒤 1–20분 만에 머지됐다(#5373 은 약 1.5분). 그때 자동 머지였는지는 확인하지 못했다. 이 두 말은 서로 부딪치므로 둘 다 싣는다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-plugins-official/pull/6821"
    supports: current
    claim: "다음 bump PR #6821 「bump(mattpocock-skills): 49dd158d → 5beb35b0」 이 2026-10-20 부터 열려 있다. mergeable_state 는 unstable 이고, 2026-10-30 에 OckePocke 가 승인했다. 머지되지 않은 까닭은 페이지에 적혀 있지 않다. 워크플로가 열린 bump PR 이 있는 항목을 건너뛰므로, 이 PR 이 머지되거나 닫히기 전에는 핀이 더 옮겨지지 않는다고 본다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/discover-plugins"
    supports: current
    claim: "자동 갱신 기본값: 「On by default: `claude-plugins-official` and the other official marketplace names except `knowledge-work-plugins` and `first-party-plugins`」 · 다른 마켓은 「Off by default」. 손으로 갱신하는 길은 셋이다. 플러그인 하나는 `/plugin` Installed 탭의 「Update now」 또는 `claude plugin update <plugin>@<marketplace>` 로 갱신한다. 마켓 하나에서 깐 것 전부는 Marketplaces 탭의 「Update marketplace」 로 갱신한다. 셸에서 이름 없이 `claude plugin marketplace update` 를 돌리면 「leaves your installed plugins at their current versions」 — 목록만 새로 받는다. 「There's no command that updates every plugin at once.」"
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포에서 읽을 수 없음(이 레포에 Claude Code 판을 적은 잠금 파일 · 매니페스트가 없다)", latest: "2026-12-07 공식 문서"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/loading.md"
    supports: current
    claim: "언제 닿는가: 「after you send your first message, Claude Code waits a random delay of up to ten minutes. It then refreshes every marketplace with auto-update on and updates the plugins installed from them on disk」. 알림은 「Plugin updated: <name> · Run /reload-plugins to apply」 이고, 새 판은 /reload-plugins 를 하거나 다음 실행 때 실린다. `DISABLE_UPDATES` · `DISABLE_AUTOUPDATER` · `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 이 켜져 있으면 갱신 전체가 꺼진다(`FORCE_AUTOUPDATE_PLUGINS=1` 이면 다시 켜진다). 그래서 마켓 핀 이동은 다음 대화형 세션의 첫 메시지 뒤 최대 10분 안에 디스크에 닿는다. 단, 계산된 판이 바뀔 때만이다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/loading.md#how-claude-code-computes-the-version"
    supports: current
    claim: "갱신은 판으로 알아챈다: 「Claude Code computes a version for every plugin it installs, and that version is how it detects an update」. 계산된 판이 installed_plugins.json 의 기록과 같으면 사본을 바꾸지 않는다. 판을 정하는 차례: 1) 플러그인 manifest 의 `version` 2) 마켓 항목의 `version` 3) 둘 다 없을 때만 source 로 정한다 — `url` 소스는 「The commit SHA of the source, shortened to 12 characters」. 「a manifest that pins \"version\": \"1.0.0\" keeps every user on the cached copy until its author changes the string, however many commits they push.」 캐시 폴더도 이 판으로 이름 붙는다(`cache/<marketplace>/<plugin>/<version>/`)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/host-marketplace.md"
    supports: current
    claim: "마켓 운영 쪽 문서도 같은 규칙을 적는다: 「a user gets a new copy of a plugin only when its computed version changes」, 「Updates are detected by comparing versions, so a ref that moves without a version change leaves users on the cached copy.」"
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/49dd158d1076134a641b33efb035946536778336/.claude-plugin/plugin.json"
    supports: current
    claim: "지금 핀 49dd158 의 plugin.json 은 `\"version\": \"1.3.1\"` 이다. 앞 핀 c55ee460 은 `\"1.2.3\"`, 열린 다음 핀 5beb35b 는 `\"1.3.1\"`, 원 레포 main 은 `\"1.3.2\"` 다. 위 문서 규칙을 적용하면 #6821 이 머지되어도 판이 1.3.1 그대로라 이미 깐 사용자는 새 사본을 받지 않는다. 판이 1.3.2 인 커밋까지 핀이 옮겨져야 닿는다. 이것은 문서 규칙을 적용한 추론이고 실측은 아니다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/loading.md#check-which-stage-a-plugin-reached"
    supports: current
    claim: "installed_plugins.json 을 두고 문서가 적은 것은 「records each install with its `scope`, `installPath`, and `version`」 뿐이다. troubleshooting 페이지는 파일 전체의 형식 번호(「format (version <N>)」)와 기록 복구만 다룬다. `gitCommitSha` · `installedAt` · `lastUpdated` 라는 칸 이름은 loading · troubleshooting · host-marketplace · marketplace-reference 어디에서도 찾지 못했다. 이 칸들은 공개 계약이 아닌 내부 형식으로 봐야 한다. troubleshooting 은 다른 판의 Claude Code 가 기록을 다르게 쓸 수 있다고 적는다(「Most likely another version of Claude Code wrote it」)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claudeissues.com/issue/59389-installed-plugins-json-gitcommitsha-is-stale-never-updates-after-initial-install"
    supports: alternative
    claim: "2차(이슈 모음 사이트). 여러 이슈(#59389 · #57646 · #56740 · #58585 · #28675 · #86194 · #54969)가 같은 일을 보고한다. 갱신 뒤 version · installPath · lastUpdated 는 바뀌는데 gitCommitSha 는 설치 때 값에 머문다. 사용자 자신의 레포 HEAD 가 들어간 사례도 있다(#88557 · #83264). 고쳐진 판은 확인하지 못했다. 다른 이슈(#62541 「Plugin version not respected」, #41922 「Plugin cache ignores marketplace SHA」)는 문서 규칙과 실제 동작이 어긋난다고 보고한다."
    touches: []
    decides: [OQ12]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://api.github.com/repos/mattpocock/skills/tags"
    supports: current
    claim: "원 레포 태그는 v1.3.2(d1478fc) · v1.3.1(24fe0ef) · v1.3.0 · v1.2.3 · v1.2.2 · v1.2.0 · v1.1.0 · v1.0.1 · v1.0.0 · mattpocock-skills@1.0.0 이다. 핀과 견주면: v1.3.1 태그(24fe0ef, 2026-10-04) 보다 핀 49dd158(2026-10-09)이 46커밋 앞이다(compare 결과 ahead 46, behind 0). 최신 태그 v1.3.2(d1478fc, 2026-10-29 「chore: version skills (#1161)」) 는 핀보다 5커밋 앞이다(ahead 5, behind 0). main 은 핀보다 52커밋 앞이고 마지막 커밋은 2026-12-07 이다. 정리하면 핀은 판 문자열이 1.3.1 이지만 v1.3.1 태그 커밋이 아니고, 그 뒤 v1.3.2 가 나오기 전의 main 커밋이다. 최신 태그보다 뒤다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.releasebot.io/updates/mattpocock/mp-skills"
    supports: current
    claim: "2차. v1.3.2 를 2026-10-30 에 처음 봤다고 적는다. 날짜는 이 사이트 안에서도 서로 맞지 않는다. 1차인 GitHub compare 의 d1478fc 커밋 날짜는 2026-10-29 다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md"
    anchor: "공식 마켓의 mattpocock-skills 항목은 url 소스로 커밋 49dd158 에 박혀 있고 version 칸이 없다. 업스트림 main 의 변경은 마켓이 핀을 옮길 때만 사용자에게 간다."
    line: 2452
    claim: "앞 조사가 적은 이 주장에서 앞 절(url 소스 · sha 49dd158 · 항목에 version 칸 없음)은 이번 확인과 맞는다. 뒤 절 「핀을 옮길 때만 사용자에게 간다」 는 필요조건으로만 맞다. 원 레포 plugin.json 이 version 을 적고 있어서(핀 49dd158 과 다음 핀 5beb35b 모두 1.3.1), 핀이 옮겨져도 판 문자열이 바뀌지 않으면 깐 사용자에게 가지 않는다(문서 규칙 기준). 이 파일은 git 에서 추적되지 않는(untracked) 상태 파일이다."
    touches: []
    decides: [OQ12]
  - id: RC2
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md"
    anchor: "[직접 확인 · 이 환경] 깔린 mattpocock-skills 의 plugin.json `\"version\": \"1.3.1\"`(캐시 폴더도 1.3.1 하나)"
    line: 2074
    claim: "깔린 판의 캐시 폴더 이름이 커밋 SHA 가 아니라 1.3.1 이다. 이것은 Claude Code 가 manifest 의 version 으로 판을 계산한다는 문서 규칙과 맞는다. 그래서 이 환경에서 갱신 여부를 가르는 값은 gitCommitSha 가 아니라 version 이다."
    touches: []
    decides: [OQ12]
  - id: RC3
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md"
    anchor: "공식 마켓에 `mattpocock-skills@claude-plugins-official` 로 실렸고 자동 업데이트가 기본이다."
    line: 1343
    claim: "「자동 업데이트가 기본」 은 공식 문서와 맞는다(claude-plugins-official 은 기본으로 켜짐). 다만 자동 갱신이 켜져 있어도 실제로 받는 때는 계산된 판이 바뀔 때뿐이다. 앞 조사는 이 조건을 적지 않았다."
    touches: []
    decides: [OQ12]
unanswered: "찾지 못함 — (1) 머지된 bump PR 각각을 누가 머지했는지: #6491 · #5838 · #5794 만 jordanecker-ant 로 확인했고, 나머지는 squash 커밋의 committer 가 web-flow 라 사람인지 자동 머지인지 가르지 못했다. (2) #6821 이 머지되지 않은 까닭(scan job 결과가 페이지에 보이지 않았다). (3) 2026-09 에 nightly 워크플로를 끈 까닭(#6280 은 열어 보지 않았다). (4) 이 레포 사용자가 쓰는 Claude Code 판(레포에 판을 적은 파일이 없다). (5) installed_plugins.json 의 gitCommitSha · installedAt · lastUpdated 칸이 공식 문서 어디에 적혀 있는지(찾지 못했다 = 내부 형식으로 봄)."
```

### 출처

- [marketplace.json (claude-plugins-official main)](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json)
- [PR 검색: mattpocock-skills](https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+mattpocock-skills+is:pr) · [커밋 검색: mattpocock](https://api.github.com/search/commits?q=repo:anthropics/claude-plugins-official+mattpocock)
- [PR #6491](https://api.github.com/repos/anthropics/claude-plugins-official/pulls/6491) · [PR #6821](https://github.com/anthropics/claude-plugins-official/pull/6821) · [PR #6283](https://api.github.com/repos/anthropics/claude-plugins-official/pulls/6283)
- [bump-plugin-shas.yml](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.github/workflows/bump-plugin-shas.yml) · [bump-tracking.json](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.github/bump-tracking.json)
- Claude Code 문서: [discover-plugins](https://code.claude.com/docs/en/discover-plugins) · [plugins/loading](https://code.claude.com/docs/en/plugins/loading.md) · [plugins/host-marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md) · [plugins/marketplace-reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md) · [plugins/troubleshooting](https://code.claude.com/docs/en/plugins/troubleshooting.md)
- mattpocock/skills: [tags](https://api.github.com/repos/mattpocock/skills/tags) · [compare 49dd158...v1.3.2](https://api.github.com/repos/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...v1.3.2) · [compare v1.3.1...49dd158](https://api.github.com/repos/mattpocock/skills/compare/v1.3.1...49dd158d1076134a641b33efb035946536778336) · [compare 49dd158...main](https://api.github.com/repos/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...main) · [plugin.json @49dd158](https://raw.githubusercontent.com/mattpocock/skills/49dd158d1076134a641b33efb035946536778336/.claude-plugin/plugin.json) · [plugin.json @main](https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json) · [최근 커밋](https://api.github.com/repos/mattpocock/skills/commits?per_page=10)
- 2차: [claudeissues — gitCommitSha stale](https://claudeissues.com/issue/59389-installed-plugins-json-gitcommitsha-is-stale-never-updates-after-initial-install) · [releasebot — mp-skills](https://www.releasebot.io/updates/mattpocock/mp-skills)

레포 주장이 가리키는 파일(git 에서 추적되지 않음): /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/intent-sync-rethink/docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md
~~~~

### 조사 19 — orchestrator · R6 · 묶음 11

(조사 18 의 임시 RC1–RC3 을 전역 순번 RC98–RC100 으로 다시 붙였다 — 셋 다 이 상태 파일에 실린 앞 조사의 문장을 가리킨다)

- 확인 RC98 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#공식 마켓의 mattpocock-skills 항목은 url 소스로 커밋 49dd158 에 박혀 있고 version 칸이 없다 — 앞 절은 마켓 파일로 확인. 뒤 절 「핀을 옮길 때만 사용자에게 간다」 는 필요조건일 뿐이라는 조사의 지적이 맞다(아래 대체됨 줄)
- 확인 RC99 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#깔린 mattpocock-skills 의 plugin.json `"version": "1.3.1"`(캐시 폴더도 1.3.1 하나) — 주장과 일치(캐시 폴더 이름이 커밋이 아니라 1.3.1 이다 — 다시 확인)
- 확인 RC100 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#공식 마켓에 `mattpocock-skills@claude-plugins-official` 로 실렸고 자동 업데이트가 기본이다 — 주장과 일치(공식 문서로 확인). 실제로 새 사본을 받는 때는 계산된 판이 바뀔 때뿐이라는 조건이 앞 조사에 빠져 있었다
- [취함] 공식 마켓의 mattpocock-skills 항목: `"source": "url"` · `"sha": "49dd158d1076134a641b33efb035946536778336"` · 항목에 ref · version 칸 없음 — https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json (1차 · 확인 2026-12-07 — 본체가 파일을 받아 읽었다) [→ OQ12]
- [취함] Claude Code 문서: 「Claude Code computes a version for every plugin it installs, and that version is how it detects an update.」 · 판을 정하는 차례는 플러그인 manifest 의 `version` 이 먼저이고 url 소스의 커밋은 둘 다 없을 때만 쓴다 · 「a manifest that pins `"version": "1.0.0"` keeps every user on the cached copy until its author changes the string, however many commits they push.」 · 「`installed_plugins.json` records each install with its `scope`, `installPath`, and `version`」 · 첫 메시지 뒤 「a random delay of up to ten minutes」 뒤에 자동 갱신 — https://code.claude.com/docs/en/plugins/loading.md (1차 · 확인 2026-12-07 — 본체가 받아 글자 대조) [→ OQ12]
- [취함] Claude Code 문서: 자동 갱신은 「**On by default**: `claude-plugins-official` …」 · 「There's no command that updates every plugin at once.」 — https://code.claude.com/docs/en/discover-plugins.md (1차 · 확인 2026-12-07 — 본체가 받아 글자 대조) [→ OQ12]
- [중립] 원 레포 plugin.json 의 `version`: 지금 핀 49dd158 은 `1.3.1` · main 은 `1.3.2` — https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json (1차 · 확인 2026-12-07 — 본체가 두 커밋의 파일을 받아 읽었다) [→ OQ12]
- [중립] 다음 핀 이동 PR #6821 「bump(mattpocock-skills): 49dd158d → 5beb35b0」 은 2026-10-20 부터 열려 있고 머지되지 않았다 · 마지막 이동 #6491 은 2026-10-16 머지 · 본문 「bump PRs are not auto-merged by default」 — https://github.com/anthropics/claude-plugins-official/pull/6821 (1차 · 확인 2026-12-07 — 본체가 gh 로 확인) [→ OQ12]
- 본체가 다시 확인하지 않은 것: 핀 이동 16회와 날짜들 · 워크플로 파일(하루 한 번 · 열린 bump PR 이 있으면 건너뜀) · 다음 핀 5beb35b 의 plugin.json 판 · 태그와 핀 사이 커밋 수 · gitCommitSha 가 낡은 값에 머문다는 이슈들(2차). 「조사가 낸 것」으로 싣는다
- [직접 확인 · 이 환경] 이 기계의 캐시 폴더는 `mattpocock-skills/1.3.1` 하나다 — 문서의 「캐시 폴더는 계산된 판으로 이름 붙는다」와 맞는다

### 조사 20 — repo-researcher · R6 · 묶음 11

~~~~
## 요약

`plugins/spec-distill/skills/intent-sync/SKILL.md` 는 1354줄이고 bash 펜스는 31개다(`^```bash` 줄 수). 아래 갈래 줄 범위를 더하면 1354줄로 빈틈 없이 맞는다.

- **리뷰 라운드 (라)** 가 가장 크다. 708줄, bash 펜스 19개다.
- **seed 를 만들고 줄이는 일 (가)** 은 SKILL 안에서 41줄뿐이다. 그 규약은 `compression.md` 와 audit 템플릿에 있다.
- seed 이름 글자를 무는 추적 파일은 283개다. 그중 200개가 `docs/` 에 있다.

### 셈법

- **SKILL 줄 범위**: 제목(`^#{1,4} `)과 펜스(`^```) 줄을 grep 으로 뽑고, 본문을 Read 로 읽어 갈래를 정했다.
- **파일 줄 수**: Grep `^` 의 count 로 셌다.
- **④ 글자 수**: Grep 정규식 `intent-seed|interview-seed|check_seed|seed_provenance|build_seed|seed_review_log` 로 레포 전체를 셌다(files_with_matches).
- **심볼릭 링크**: Grep · Glob 은 심볼릭 링크를 건너뛴다. 그래서 `shared/` 의 실제 파일만 한 번씩 세었다. `plugins/spec-distill/scripts/` 에 Glob 으로 안 잡히는 `docreview_*.py` · `entry_preflight.py` · `check_deps.py` · `repo_defaults.py` · `model_tier.py` · `nofollow_write.py` · `detect_codex.sh` · `run_docreview_codex_reviewer.sh` 를 링크로 판단했다. Bash 를 쓸 수 없어 `git ls-files -s` 의 mode 120000 으로 확인하지는 못했다.
- **③ 테스트 배정**: 테스트의 `# guards:` 머리줄, 파일 이름, 절 머리 주석, 갈래별 낱말 grep 으로 정했다. 단언을 하나하나 다 읽지는 않았다.
  - 한 테스트가 여러 갈래에 걸치면 갈래마다 다시 적었다.
  - 모든 skill 을 글롭으로 훑는 말뭉치 락은 따로 묶었다.
  - 그래서 모든 수는 **하한**이다.

## 갈래 표

### (가) seed 를 만들고 줄이는 일 — 긴 초안 · 압축 · 덜어 낸 것 표

- **① SKILL 줄 범위**: L62–73 · L1172–1193 · L1344–1350. 합 41줄, bash 펜스 0개.
- **② 파일**
  - `references/compression.md` 71줄. 함께 씀 — context-build `references/finishing.md:3` 이 압축 규약 정본으로 가리킨다.
  - `templates/interview-seed-template.md` 57줄. intent-sync SKILL 은 이 경로를 가리키지 않는다(0건). 테스트만 문다.
  - `templates/interview-seed-audit-template.md` 81줄. SKILL L275 에서 쓴다. 함께 씀:
    - `finishing.md:105`(context-build)
    - `seed_review_log.py:83,119` · `build_seed_inline_blob.py:76` 이 제목의 정본으로 읽는다
    - `raw_source.py` · `team_write.py` 는 `seed_review_log.AUDIT_HEADINGS` 를 거쳐 읽는다
- **③ 테스트 (spec-distill 7개)**
  - `test_seed_cut_table.sh`, `test_distortion_devices.sh`(AC1·AC4·N9), `test_request_framing_entry.sh`, `test_compression_adopters.sh`
  - `test_framing_raw_source.sh`(템플릿), `test_stage_prose_trim.sh`(템플릿), `test_seed_trust_boundary.sh`(되살림 축)
  - 그 밖: fixtures `seed-empty-verbatim.audit.md` · `seed-one-sentence.audit.md`, `shared/tests/fixtures/ask-sites.tsv` 의 1행(L105)

### (나) seed 구조 검사 — check_seed

- **① SKILL 줄 범위**: L1314–1332. 19줄, bash 펜스 1개(L1316).
- **② 파일**
  - `scripts/check_seed.py` 182줄. 호출은 SKILL L1318 한 곳이다. `finishing.md:5` · `compression.md:52,58` 은 산문에서 이름만 든다.
  - `scripts/seed_body.py` 259줄(seed 문법). 어느 skill 도 직접 부르지 않는다. `check_seed` · `seed_provenance` · `build_seed_inline_blob` 이 import 한다.
- **③ 테스트 (spec-distill 10개)**
  - `test_check_seed.sh`, `test_seed_one_sentence.sh`, `test_seed_trust_boundary.sh`, `test_seed_grammar_crosscheck.py`, `test_seed_body_placeholder.py`
  - `test_grammar_vs_markdown_it.sh`(+ 도우미 `grammar_vs_markdown_it_check.py`), `test_r2_bypass_residue.py`, `test_seed_cut_table.sh`
  - `test_request_framing_entry.sh`, `test_request_framing_open.sh`
  - fixtures `seed-has-answer-heading/tag/url.md` · `seed-one-sentence.md` · `seed-short-valid.md` 5개

### (다) seed 출처 표시 검사 — seed_provenance 의 marks · classify

- **① SKILL 줄 범위**: L74–95 · L436–456 · L1232–1261. 73줄, bash 펜스 2개(L442 · L1248).
- **② 파일**
  - `scripts/seed_provenance.py` 356줄.
  - `marks` 는 intent-sync 만 쓴다(L448 `--fix` · L1253).
  - `classify` 는 context-build `references/seed-input.md:52` 에서 쓴다 — 함께 씀.
  - `seed_edit_screen.py:27` 이 `MARK` · `SENT_SPLIT_RE` · `norm` 을 import 한다.
- **③ 테스트 (9개, 받는 쪽 1개 별도)**
  - `test_seed_provenance.sh`, `test_seed_trust_boundary.sh`, `test_r2_bypass_residue.py`, `test_seed_grammar_crosscheck.py`, `test_seed_body_placeholder.py`
  - `test_seed_edit_screen.sh`, `test_seed_cut_table.sh`, `test_framing_review_contract.sh`(AC13 · 확정 직전 표시 검사), `test_request_framing_entry.sh`(확정 표시 블록)
  - 받는 쪽: `test_seed_input_provenance.sh`

### (라) seed 리뷰 라운드

- **① SKILL 줄 범위**: L426–435 · L457–1064 · L1194–1231 · L1262–1313. 708줄, bash 펜스 19개.
  - 펜스 자리: L492 · 535 · 547 · 554 · 600 · 631 · 692 · 720 · 744 · 791 · 850 · 868 · 891 · 914 · 939 · 954 · 1008 · 1209 · 1270
- **② intent-sync 만 쓰는 파일**
  - `scripts/build_seed_inline_blob.py` 257줄(L573–574)
  - `scripts/seed_edit_diff.py` 210줄
  - `scripts/seed_edit_screen.py` 519줄
  - `references/docreview-profiles/seed.md` 43줄(L409 · L633)
- **② 함께 쓰는 파일**
  - `scripts/seed_review_log.py` 466줄. 이 파일을 import 하는 다른 자리:
    - `raw_source.py`(받는 쪽)
    - `build_brief_bundle.py`(reviewing-brief)
    - `check_verbatim_coverage.py`(context-build)
    - `team_write.py:22,40`(팀 파일)
    - `check_seed.py` · `seed_provenance.py` · `seed_body.py` · `build_seed_inline_blob.py`
  - `scripts/clear_critic_outputs.sh` 43줄 — reviewing-brief L496 · spec-review L470
  - `scripts/ledger_marker.py` 153줄 · `ledger_sweep.py` 271줄 — reviewing-brief · spec-review · `finishing.md:342` · `conductor_state.py:26`
  - 링크로 싣는 `shared/` 엔진 — reviewing-brief · spec-review 와 함께 씀:
    - `docreview_state.py` 2998 · `docreview_route.py` 1248 · `docreview_anchor.py` 256 · `nofollow_write.py` 158
    - `run_docreview_codex_reviewer.sh` 513 · `codex/detect_codex.sh` 146
    - `references/reviewing-document.md` 100 · agents `doc-critic.md` 97 · `doc-recritic.md` 88
    - `settings/model_tier.py` 87
- **③ 테스트 (spec-distill 18개)**
  - `test_framing_review_contract.sh`, `test_seed_gate_wiring.sh`, `test_seed_codex_axes.sh`, `test_seed_inline_blob.sh`, `test_seed_review_log.sh`, `test_seed_review_profile.sh`
  - `test_seed_edit_diff.sh`, `test_seed_edit_screen.sh`, `test_dispatch_profile_inline.sh`, `test_ask_material_wiring.sh`, `test_ledger_wiring.sh`, `test_ledger_root.sh`
  - `test_begin_round_snapshot.sh`, `test_state_dir_writes.sh`, `test_rereview_cap_consistency.sh`, `test_distortion_devices.sh`(AC6), `test_seed_trust_boundary.sh`(append-verbatim · `## 6`), `test_r2_bypass_residue.py`
- **③ 테스트 (shared 5개 + 도우미 2개)**
  - `test_docreview_profiles.sh`, `test_docreview_advice_procedure.sh`, `test_docreview_round_gate_split.sh`, `test_writer_trust_notice.sh`, `test_inline_python_isolated.sh`
  - 도우미: `fixtures/docreview/ac15_forge.py` · `ac15_ident.py`
  - 표 파일: `ask-sites.tsv` 9행(L91–101), `model-tier-sites.tsv` 2행
  - 글롭 `plugins/*/references/docreview-profiles/*.md` 로 `seed.md` 를 무는 엔진 테스트 5개: `test_docreview_advice` · `_ask` · `_codex` · `_layer1_wiring` · `_profile_schema`

### (마) 질문 라운드와 그 기록

- **① SKILL 줄 범위**: L182–310. 129줄, bash 펜스 2개(L280 · L294).
- **② 파일**: 이 갈래만 쓰는 파일은 없다.
  - `seed_review_log.py one-line` 을 L298 에서 쓴다 — (라)와 함께 씀.
  - audit 템플릿의 `## 2` 줄 모양을 L275 에서 쓴다 — (가)와 함께 씀.
- **③ 테스트 (spec-distill 8개)**
  - `test_framing_review_contract.sh`(AC1 · L677 풀이 한 문장), `test_seed_review_log.sh`(one-line), `test_seed_provenance.sh`(「내가 읽은 것」 줄)
  - `test_framing_raw_source.sh`(받은 글 구분 줄), `test_seed_trust_boundary.sh`(S1.2), `test_r2_bypass_residue.py`
  - `test_request_framing_open.sh`(AC13 · L174–176), `test_seed_inline_blob.sh`(「당신이 답한 것」 줄)
  - 그 밖: 도우미 `raw_source_fixture.py`, `ask-sites.tsv` 3행(L89 · 90 · 94)

### (바) 진입 · 워크트리 · 상태 블록 · degrade · kill switch

- **① SKILL 줄 범위**: L1–61 · L96–181 · L311–339(탐색 경계 · 웹 스위치) · L340–425 · L1065–1109 · L1351–1354. 311줄, bash 펜스 5개(L39 · 115 · 145 · 330 · 361).
- **② 파일** — 모두 함께 씀이다.
  - `shared/entry/entry_preflight.py` 274
  - `shared/deps/check_deps.py` 414
  - `references/trivia-escape.md` 37 — context-build SKILL L70
  - `shared/settings/repo_defaults.py` 825
  - `scripts/state_path.py` 527
  - `scripts/interview_state.py` 272 — 하위 명령 `seed-audit-for-session` 은 L381 에서만 쓴다. `entry` 는 context-build SKILL L85 에서 쓴다.
  - `scripts/codex-killswitch.conf` 12
- **③ 테스트 (spec-distill 11개)**
  - `test_request_framing_entry.sh`, `test_web_kill_switch.sh`, `test_seed_gate_wiring.sh`, `test_state_root.sh`(`## 상태` 블록), `test_finish_commit_roadmap.sh`(L278 이름 꼴)
  - `test_interview_state.py`, `test_ledger_root.sh`, `test_framing_review_contract.sh`(L685 degrade 이름), `test_plain_gate_templates.sh`, `test_request_framing_open.sh`(AC16), `test_repo_literals.sh`(IDIR 변이)
  - shared: `test_entry_dep_needs.sh` · `test_invocation_surface.sh` · `test_skill_cost_class_place.sh`
  - `ask-sites.tsv` 3행(L87 · 88 · 180)

### (사) 확정 게이트와 넘김 — 호출 모양 · 커밋

- **① SKILL 줄 범위**: L1110–1171 · L1333–1343. 73줄, bash 펜스 2개(L1147 raw_source locate · L1161 커밋).
- **② 파일**
  - `references/proceed-gate.md` 211줄 — 함께 씀: `finishing.md` · reviewing-brief · spec-review · `epic-handoff.md`
  - `scripts/raw_source.py` 509줄 — 받는 쪽 갈래와 함께 씀
- **③ 테스트 (spec-distill 8개)**
  - `test_seed_at_path_handoff.sh`(guards `plugins/spec-distill/**`), `test_proceed_gate_adopters.sh`, `test_end_gates.sh`
  - `test_stale_terms.sh`(L455–456 게이트 라벨), `test_request_framing_open.sh`(AC17 · 운반 문장), `test_repo_literals.sh`(커밋 check-path)
  - `test_plain_gate_templates.sh`(I1), `test_conducting_interview_stage.sh`
  - `ask-sites.tsv` 3행(L102–104)

### 받는 쪽 갈래 — context-build 가 seed 를 읽는 데 쓰는 것

- **① 자리**: intent-sync SKILL 밖이다.
  - context-build `SKILL.md`(637줄) 의 L60–76 · L85 · L425 · L478 · L553–554 · L585–591
  - `references/seed-input.md` 53줄 — 전부
  - `references/state-file.md` 130줄 — L81–110
  - `references/finishing.md` 682줄 — L95–105 · L627 · S1
- **② 파일**
  - `scripts/raw_source.py` 509줄. 함께 씀:
    - context-build SKILL · `finishing.md` · `state-file.md`
    - reviewing-brief L314 · 339, roadmap-draft L166 · `pr-merge.md:39`
    - `roadmap_draft_entry.py` · `build_brief_bundle.py` · `check_verbatim_coverage.py`
    - intent-sync L1149
  - `seed_provenance.py classify`, `interview_state.py entry`
  - `state_path.py` L341–346 — seed 위에서 컨텍스트 쌓기를 시작하지 않는다
  - `shared/settings/legacy_names.py` 96줄 — `INTENT_SEED` ↔ `interview-seed`
- **③ 테스트 (spec-distill 20개 + 도우미 1개)**
  - `test_seed_input_provenance.sh`, `test_conducting_interview_stage.sh`, `test_interview_raw_source_entry.sh`, `test_raw_source.py`, `test_raw_source_text.py`
  - `test_raw_source_downstream.sh`, `test_raw_source_profiles.sh`, `test_framing_raw_source.sh`, `test_check_verbatim_coverage.sh`, `test_first_cell_finishing.sh`
  - `test_resume_candidate_names.sh`, `test_interview_state.py`, `test_interview_state_flow.sh`, `test_state_path.sh`, `test_state_storage_e2e.sh`
  - `test_brief_bundle.sh`, `test_seed_at_path_handoff.sh`, `test_legacy_forms.py`, `test_legacy_names.py`, `test_legacy_literals.sh`
  - 도우미: `raw_source_fixture.py`
  - 하류에서 seed 이름을 무는 테스트 5개(로드맵 · 팀): `test_finish_pr_merge.sh`, `test_finish_commit_roadmap.sh`, `test_team_write.sh`, `test_team_files.py`, `test_team_docs.py`

### 갈래 밖 — 모든 skill 을 훑는 말뭉치 락

intent-sync 글자를 말뭉치의 일부로 문다. 경로 · 주석에 intent-sync 를 적은 것과 `# guards:` 글롭으로 든 것을 합쳤다.

- `test_stage_read_budget.sh`(파일 전체 줄 상한 AC37), `test_stage_words.sh`, `test_handover_repairs.sh`, `test_pm_interview_entry.sh`, `test_roadmap_draft_skill.sh`
- shared: `test_ask_recommendation.sh`, `test_window_phrases.sh`, `test_plugin_root_no_cwd_fallback.sh`, `test_skill_body_no_positional_tokens.sh`, `test_plain_language_block.sh`, `test_cost_disclosure.sh`, `test_agent_input_slots.sh`, `test_dispatch_name_defined.sh`, `test_skill_reference_pointers.sh`, `test_docreview_copy_set.sh`, `adopter_derivation.sh`

## ④ seed 글자를 무는 파일 — 디렉토리별

합계는 283개다. 이 중 `docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md` 는 추적되지 않는 파일이라, 추적 파일은 282개다.

| 디렉토리 | 수 | 내역 |
|---|---|---|
| skills | 4 | intent-sync `SKILL.md`, context-build `SKILL.md` · `finishing.md` · `seed-input.md` |
| scripts | 16 | 아래 참고 |
| references | 2 | `compression.md`, `team-files.md` |
| templates | 2 | `interview-seed-*.md` 둘 |
| tests | 56 | spec-distill 53개(`test_*` 46 · 도우미 2 · fixtures 5) + shared/tests 3개(`test_docreview_profiles.sh` · `ac15_forge.py` · `ac15_ident.py`) |
| docs | 200 | `superpowers/interview` 67 · `plans` 40 · `roadmaps` 49 · `specs` 28 · `intent` 15 · `removed-tests.md` 1 |
| 그 밖 | 3 | spec-distill `CHANGELOG.md` · `README.md`, quality-gates `CHANGELOG.md` |

scripts 16개의 내역:

- spec-distill 13개: `build_brief_bundle`, `build_seed_inline_blob`, `check_brief`, `check_seed`, `check_verbatim_coverage`, `codex_prompt_common`, `raw_source`, `seed_body`, `seed_edit_screen`, `seed_provenance`, `seed_review_log`, `state_path`, `team_write`
- 그 밖 3개: quality-gates `codex_prompt_common.py`, `shared/codex/codex_prompt_common.py`, `shared/settings/legacy_names.py`
- `codex_prompt_common.py` 세 벌은 지워진 `build_seed_codex_prompt.py` 를 말하는 주석에 걸린 것이다. intent-sync 장치와는 무관하다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "## 검증 … ### 게이트 직전 — 셋, 이 순서로 (L426–1313 중 리뷰 엔진 자리)"
    claim: "1354줄 중 seed 리뷰 라운드(원장 열기·번들·프로필·codex·dispatch·산출물 기록·처분·저자 편집 공시·계수 기록·drop 검사)가 708줄이고, bash 펜스 31개 중 19개다. 압축 규약(가)은 41줄에 bash 펜스가 0개다."
    touches: []
    decides: [OQ14]
  - id: RC2
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "import seed_review_log (raw_source.py:55 · build_brief_bundle.py:56 · check_verbatim_coverage.py:88 · team_write.py:22)"
    claim: "seed_review_log.py 는 intent-sync 전용이 아니다. 받는 쪽(raw_source), reviewing-brief(build_brief_bundle), context-build(check_verbatim_coverage), 팀 파일(team_write — AUDIT_HEADINGS[:3])이 import 해서 audit 제목 · 줄 문법을 읽는다."
    touches: []
    decides: [OQ14, OQ10]
  - id: RC3
    path: "plugins/spec-distill/templates/interview-seed-template.md"
    anchor: "type: intent-seed (L10)"
    claim: "seed 템플릿은 intent-sync SKILL.md 가 경로로 가리키지 않는다(0건). guards 로 무는 것은 test_request_framing_entry.sh · test_framing_raw_source.sh 이고, test_distortion_devices.sh(N9)도 문다."
    touches: []
    decides: [OQ14]
  - id: RC4
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "seed 의 frontmatter 를 떼지 않는다 — `type: intent-seed` 줄이 소비자가 seed 를 알아보는 유일한 표지다"
    line: 1139
    claim: "받는 쪽이 seed 를 알아보는 표지는 frontmatter 의 type 하나다. context-build SKILL L60 · L70 · L74 와 seed-input.md L3–6 이 `type: intent-seed`(옛 기록은 `interview-seed`)로 판정하고, shared/settings/legacy_names.py L10–23 이 두 이름을 잇는다."
    touches: []
    decides: [OQ10]
  - id: RC5
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "seed(`intent-seed`) · seed audit(`intent-seed-audit`) 위에 컨텍스트 쌓기를 시작하지 않는다"
    line: 346
    claim: "state_path.py 도 seed type 글자로 진입을 가른다. 표지 이름을 바꾸면 이 자리와 legacy_names.py, interview_state.py(INTENT_SEED import)가 함께 걸린다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC6
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "python3 \"$SD/scripts/seed_provenance.py\" classify"
    line: 52
    claim: "seed_provenance.py 의 classify 는 받는 쪽(context-build)이 쓰고, marks 는 intent-sync 가 쓴다. 이 스크립트는 두 갈래가 함께 쓴다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC7
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# intent-sync (Task 5)"
    line: 86
    claim: "추천 표시 전수 검사의 목록에 intent-sync 의 AskUserQuestion 자리 19행(L87–105, L98 제외, L180)이 있다. 갈래별로 (라) 9행 · (바) 3행 · (마) 3행 · (사) 3행 · (가) 1행이다. test_request_framing_open.sh L176 이 확인 질문 행의 종류(비움)를 문다."
    touches: []
    decides: [OQ11, OQ14]
  - id: RC8
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "«당신이 답한 것» 줄에는 출처 표시를 붙인다 — 선택지 라벨을 골랐으면 `(라벨)`, 직접 적었으면 `(적음)`"
    line: 278
    claim: "audit `## 2` 의 답 줄은 고른 라벨에 출처 표시 (라벨)/(적음)/(라벨 · 적음)을 단다. 답은 라벨 끝의 「(권장)」·「(Recommended)」 꼬리를 뗀 이름으로 읽는다(L56 · L267 · L593 · L826 · L996). 추천을 고른 답이 기록에 어떻게 남는지를 정하는 자리다."
    touches: []
    decides: [OQ13]
  - id: RC9
    path: "plugins/spec-distill/scripts/check_seed.py"
    anchor: "from seed_body import parse_seed … from seed_review_log import (AUDIT_HEADINGS, …)"
    line: 41
    claim: "check_seed.py 를 부르는 곳은 intent-sync SKILL L1318 하나다. check_seed · seed_provenance · build_seed_inline_blob 은 모두 seed_body.py(seed 문법)와 seed_review_log.py(audit 문법)에 기댄다. 그래서 (나)·(다)·(라)는 같은 두 모듈을 함께 쓴다."
    touches: []
    decides: [OQ14]
  - id: RC10
    path: "plugins/spec-distill/tests/test_seed_at_path_handoff.sh"
    anchor: "# guards: plugins/spec-distill/**"
    line: 2
    claim: "넘김(사) 테스트가 플러그인 전체를 guards 로 선언하고, 부재 코퍼스도 CHANGELOG 와 tests 를 뺀 플러그인 문서 전부다. 의도 맞추기의 글자를 걷어 내면 이 테스트의 부재 · 존재 단언이 함께 걸린다."
    touches: []
    decides: [OQ14]
  - id: RC11
    path: "plugins/spec-distill/tests/test_stage_read_budget.sh"
    anchor: "le \"$(lines skills/intent-sync/SKILL.md)\" \"$BASE_INTENT\" \"AC37: 의도 싱크 본문\""
    line: 31
    claim: "intent-sync 본문 줄 수에 상한(래칫) 락이 있다. 어느 갈래를 걷어 내도 줄 수는 줄어들기만 하므로 이 락은 막지 않는다. 다만 기준값을 함께 고칠지는 정해야 한다."
    touches: []
    decides: [OQ14]
  - id: RC12
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "압축 규약 정본은 `${CLAUDE_PLUGIN_ROOT}/references/compression.md` 다 · 제목 줄을 `…/templates/interview-seed-audit-template.md` 의 제목 순서와 꼴대로 고친 뒤"
    line: 3
    claim: "compression.md 와 audit 템플릿은 context-build 도 쓴다. compression.md 는 L3(Step A 압축), audit 템플릿은 L105(원자료 절 구조를 고치는 기준)에서 쓴다. (가) 갈래의 두 파일은 intent-sync 만의 것이 아니다."
    touches: []
    decides: [OQ14]
unanswered: "어느 갈래에 «grilling» 지시가 들어올 자리가 있는지, 마켓 핀 위치(OQ12)는 이 질문의 조사 범위 밖이라 찾지 않았다. 심볼릭 링크 판정과 테스트 배정은 Bash(git ls-files -s · 단언 전수 판독) 없이 Grep · Glob · guards 머리줄로 한 것이라 수는 하한이다."
```

## 확인하지 못한 것

- **심볼릭 링크 판정**: `git ls-files -s` 의 mode 120000 으로 확인하지 못했다. Glob 이 그 파일들을 건너뛴 것으로 추론했다.
- **SKILL.md 끝줄**: Read 는 L1355 를 빈 줄로 보였고, grep `^` 는 1354줄로 셌다. 표의 범위는 1354줄 기준이다.
- **테스트 수**: 단언을 전수 판독한 수가 아니다. guards · 이름 · 주석 · 낱말로 배정했으므로 하한이다.
~~~~

### 조사 21 — orchestrator · R6 · 묶음 11

(조사 20 의 임시 RC1–RC12 를 전역 순번 RC101–RC112 로 다시 붙였다)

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
- 본체가 다시 센 것: seed 이름 글자를 무는 추적 파일은 282개(git grep — 조사의 283 은 추적되지 않는 이 상태 파일 하나를 더 센 수다). docs 199 · tests 56 · scripts 14 · skills 4 · templates 2 · references 2 · 그 밖 5(`shared/` 의 두 파일과 CHANGELOG · README)
- 본체가 다시 센 것: `plugins/spec-distill/scripts/` 의 심볼릭 링크는 27개다(git ls-files 의 mode 120000). 조사가 Glob 으로 추론한 여덟은 모두 그 안에 있다
- 본체가 다시 확인하지 않은 것: 갈래별 테스트 배정(조사가 스스로 하한이라 밝혔다) · 파일별 줄 수 · ask-sites.tsv 의 갈래별 행 수

### 조사 22 — open-researcher · R6 · 묶음 11

~~~~
## 조사 결과 — OQ12: 감싸는 skill 의 덧씌움 지시와 불린 skill 본문이 부딪칠 때

**한 줄 요약**
- 공식 문서는 skill 사이에서 지시가 부딪칠 때 무엇이 이기는지 말하지 않는다.
- 문서가 말하는 것은 다섯 가지다.
  - 이름이 겹칠 때 어느 skill 이 실리는지
  - CLAUDE.md 끼리 부딪치면 Claude 가 판단으로 맞춘다
  - skill 지시는 보장이 아니라 요청이다
  - 반드시 지켜야 하는 규칙은 hook 에 둔다
  - 압축 뒤에 skill 본문을 다시 붙이는 한도
- 한 skill 이 다른 skill 의 지시를 덮거나 일부만 쓰게 하는 공식 장치는 찾지 못했다.

**supports 칸을 읽는 법**: 주문에 기준선이 없어서 이렇게 정했다.
- `current`: 감싸는 글이 grilling 을 깔린 채 불러 그 위에 규칙을 덧씌우는 방향
- `alternative`: 덧씌우지 않는 다른 꼴(복사 · hook · 입력만 주기 등)
- `both`: 어느 쪽으로도 쓸 수 있는 중립 사실

**판(version) 표기**
- 레포에는 Claude Code 판을 고정하는 자리가 없다(plugin.json 에 `engines` 없음).
- 레포의 실측 기록은 2.1.252 와 2.1.270 이다.
- 최신 upstream 은 CHANGELOG 맨 위의 2.1.337 이다.

```yaml
evidence:
  # ── 1. 공식 문서: 여럿이 함께 불렸을 때 우선순위 · 겹침 · 충돌 ──
  - url: "https://code.claude.com/docs/en/features-overview"
    supports: both
    claim: "겹침 규칙은 두 가지만 있다. (1) CLAUDE.md 는 모든 층이 더해지고 부딪치면 판단으로 맞춘다: 'When instructions conflict, Claude uses judgment to reconcile them.' (2) skill 은 이름이 같을 때만 하나가 이긴다(managed > user > project). plugin skill 은 'namespaced to avoid conflicts'. 불린 skill 둘의 지시가 부딪칠 때의 규칙은 이 페이지에 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포에 고정 없음(레포 실측 기록 2.1.252 · 2.1.270)", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/features-overview"
    supports: alternative
    claim: "skill 지시는 강제가 아니다. 'An instruction like \"never edit `.env`\" in CLAUDE.md or a skill is a request, not a guarantee.' · 'If a rule must hold every time, make it a hook rather than a prompt instruction.' CLAUDE.md 와 output style 에 대해서도 'Claude follows both as instructions, so neither is enforced.'"
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "skills 페이지 본문에 'conflict' · 'compose' · 'system-reminder' 는 나오지 않는다(마지막 약 12k 글자는 다른 호출로 읽었고 거기에도 없다). skill 끼리 덧씌움이나 충돌을 말하는 절이 없다. 여럿을 함께 싣는 길은 사용자가 '/a /b 123' 처럼 쌓는 stacking 뿐이고, 이는 사용자가 시작하는 것이다(-p 와 SDK 에서는 첫 skill 만 실린다)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "작성 모범 사례 문서에도 skill 사이의 충돌이나 우선순위 항목은 없다. 다른 skill 을 부르는 꼴도 다루지 않는다. 규칙이 지켜지지 않으면 'MUST filter' 처럼 더 센 말을 쓰거나 위치를 옮기라는 반복 개선만 권한다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  # ── 2. 본문이 대화에 들어오는 꼴과 압축 뒤 다시 붙는 방식 ──
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "'the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns.' 뒤 턴에 파일을 다시 읽지 않는다. 같은 내용으로 다시 부르면 본문 대신 'already loaded' 짧은 메모만 붙는다. 인자가 달라 렌더 결과가 다르면 전체를 다시 뒤에 붙인다. 메시지의 역할(user/tool)은 문서가 밝히지 않는다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포에 고정 없음", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: both
    claim: "압축 뒤 불린 skill 본문은 skill 마다 가장 최근 호출 하나를 다시 붙인다: 'Re-injected, capped at 5,000 tokens per skill and 25,000 tokens total; oldest dropped first'. 자를 때 파일 앞부분을 남긴다('put the most important instructions near the top of SKILL.md'). skills 페이지는 이렇게 쓴다: 'fills this budget starting from the most recently invoked skill, so older skills can be dropped entirely'. 감싸는 skill 을 먼저 부르고 grilling 을 나중에 부르면, 한도를 넘을 때 먼저 빠지는 쪽은 감싸는 skill 이다(문서 규칙에서 나온 추론)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: alternative
    claim: "문제 해결 절 'Claude stops following a skill': 매번 지켜야 할 규칙은 hook 으로 옮긴다. 판단으로 적용할 지침은 작업 전체에 걸리게 쓴다. 압축됐으면 'invoke the skill again to restore its full content'."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/glossary"
    supports: both
    claim: "system reminder 로 들어오는 것은 CLAUDE.md · output style · hook additionalContext · skill 목록 등이다. 불린 skill 본문은 이 목록에 없다. CLAUDE.md 는 'loaded ... as a user message after the system prompt'. system reminder 는 'wrapped in `<system-reminder>` tags inside a user message' 꼴이다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/75937"
    supports: both
    claim: "버그 보고(2.1.198 · 2.1.205): Skill 호출의 tool_result 와 별도로 'a separate `isMeta` user message' 가 'Base directory for this skill: …' + SKILL.md 를 싣는다. 메인테이너는 2.1.233 에서 재현하지 못했고, 주입 맥락이 'consistently lands after the Skill tool's tool_result' 라고 적었다. 2026-08-17 completed 로 닫힘."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포에 고정 없음", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://github.com/NVIDIA-NeMo/Gym/pull/6646"
    supports: both
    claim: "제3자 실측(2.1.292). Skill 호출에는 tool_result 'Launching skill: <name>' 가 돌아오고, skill 글은 'a separate message' 로 간다. stream-json 에서는 `isSynthetic: true` 인 user 이벤트, transcript 에서는 'a user entry with `isMeta: true`' 이고 sourceToolUseID 가 그 호출 id 다. 2.1.330 번들 코드에서 compatibility 줄은 tool result 에 덧붙인다는 읽기도 있다(실행 확인은 없음)."
    touches: []
    decides: [OQ12]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  # ── 3. 감싸 쓰는 skill 의 실례 · 저자 경험 · 이슈 ──
  - url: "https://github.com/mattpocock/skills"
    supports: current
    claim: "README 는 grilling 을 model-invoked 재사용 질문 원형으로 두고, grill-me · grill-with-docs · triage · wayfinder · improve-codebase-architecture 가 그 뒤에 있다고 밝힌다. 규칙: 'A user-invoked skill may invoke model-invoked skills, but never another user-invoked one.' 덮어쓰기 장치는 따로 적혀 있지 않다(복사본을 고치라는 'Make them your own' 만 있다)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/grill-with-docs/SKILL.md"
    supports: alternative
    claim: "같은 저자의 감싸는 skill 은 본문이 사실상 한 줄이다: 'Call the Skill tool twice, for \"grilling\" and \"domain-modeling\".' grilling 규칙을 덧씌우지 않는다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/wayfinder/SKILL.md"
    supports: current
    claim: "같은 저자가 grilling 위에 진행 방식을 덧씌우는 실례다. 'Grill again, breadth-first this time', HITL 표에서 'a grilling agent that answers its own questions has broken this', 안개가 없으면 멈추고 묻기. 덧씌움이 실제로 이기는지에 대한 저자 기록은 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/triage/SKILL.md"
    supports: current
    claim: "triage 도 'Grill (if needed)' 단계에서 grilling 을 부르고 조건을 덧씌운다. 한 라운드씩, 상태를 직접 옮기면 'Skip grilling'. 충돌 결과의 기록은 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md"
    supports: both
    claim: "덧씌움과 부딪칠 grilling 본문의 명시 지시(1.3.1 설치본과 main 이 이 세 문장에서 같다): 'Ask the whole frontier in one round: number each question and give your recommended answer.' · 'Word each question so \"yes\" accepts your recommended answer.' · 'The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed.' frontmatter 에 disable-model-invocation 이 없어 다른 skill 이 Skill 도구로 부를 수 있다."
    touches: []
    decides: [OQ12, OQ11, OQ13]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "1.3.1(로컬 설치 캐시 ~/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/1.3.1 — 레포 밖)", latest: "plugin.json 1.3.2 · 태그 v1.3.2(2026-10-29)"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/17351"
    supports: alternative
    claim: "열린 버그(2.1.3 · 2.1.9 · 2.1.37 보고, area:skills 라벨 2026-11-20). 'When invoking a skill from another skill the workflow execution from the invoking (main) skill is discontinued.' fork 유무와 상관없다. 우회로 SKILL.md 를 Read 로 인라인해 읽게 했지만, 모델이 Skill 을 그냥 불러 두 번 실패했다고 보고됐다. 메인테이너 답은 없다. 감싸는 글의 뒤 단계가 불린 skill 뒤에 사라질 수 있다는 사례다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/29191"
    supports: alternative
    claim: "2.1.61 보고: 'The parent skill halts after the nested skill returns.' #17351 의 중복으로 자동 닫히고 잠겼다. 보고자의 재개 요청은 반영되지 않았다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/skills/using-superpowers/SKILL.md"
    supports: both
    claim: "다른 skill 을 지휘하는 공개 플러그인이 스스로 적은 우선순위다(Claude Code 의 규칙이 아니라 그 플러그인의 글): 'User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills'. 여럿이 걸리면 process skill 이 먼저다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2610.11647"
    supports: both
    claim: "같은 일을 하는 skill 둘을 함께 깔았을 때 한쪽 규칙이 조용히 밀려나는 연구다(Sonnet 4.6 · Haiku 4.5 · Opus 5). 2차 요약에 따르면 'The conflict is decided at the first read of a skill.' 감싸기(한 skill 이 다른 skill 을 부름)는 다루지 않아 이 주문에 그대로 옮길 수 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  # ── 4. 덮거나 일부만 쓰게 하는 공식 장치가 있는가 ──
  - url: "https://code.claude.com/docs/en/skills"
    supports: alternative
    claim: "frontmatter 칸 전부(name · description · when_to_use · argument-hint · arguments · disable-model-invocation · user-invocable · allowed-tools · disallowed-tools · model · effort · context · agent · background · hooks · paths · shell · metadata · license · compatibility) 가운데 다른 skill 의 지시를 덮거나 일부만 쓰게 하는 칸은 없다. 'Claude Code ignores unrecognized fields'. skillOverrides 는 보이기만 조절하고 'Plugin skills are not affected by `skillOverrides`.' 권한 규칙 Skill(name) 은 부르기 허용과 거부만 한다. 부를 때 쓸 수 있는 것은 skill 의 hooks 칸(예: PreToolUse)처럼 skill 이 켜져 있는 동안 도는 결정론 장치뿐이다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/86763"
    supports: alternative
    claim: "열린(stale) 기능 요청: '`disable-model-invocation: true` prevents proactive invocation, but it also prevents an explicitly running parent Skill from invoking the child'. 위임 호출, 호출자 허용 목록, 'requires:' 선언 같은 장치가 아직 없다는 방증이다. 프롬프트로 전이를 지시하는 것은 'inherently unreliable' 하다고 적혀 있다. 메인테이너 답은 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  # ── OQ12 뒷절: 마켓이 핀을 옮긴 것을 알아채는 자리 ──
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json"
    supports: both
    claim: "공식 마켓의 mattpocock-skills 항목은 source url + 'sha: 49dd158d1076134a641b33efb035946536778336' 로 고정돼 있고 version 칸이 없다. 로컬 마켓 사본의 sha 도 같고, 설치본은 1.3.1 이다. 핀 이동은 이 sha 가 바뀌는 것으로 나타난다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "1.3.1 (sha 49dd158)", latest: "1.3.2"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/dependencies"
    supports: alternative
    claim: "plugin.json 의 dependencies 에 '{name, marketplace, version}' 으로 의존과 semver 범위를 선언할 수 있다. 범위는 '<plugin-name>--v<version>' 꼴 git 태그로 풀린다. 다른 마켓 의존은 루트 마켓의 allowCrossMarketplaceDependenciesOn 허용이 필요하다. mattpocock/skills 의 태그는 'v1.3.2' 꼴이라 이 꼴에 맞지 않는다(tags 페이지에서 확인)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/brief-handoff.md"
    anchor: "## brainstorming 지시"
    claim: "레포에는 다른 플러그인 skill(superpowers:brainstorming) 위에 지시를 덧씌우는 선례가 이미 있다. 덮는 줄도 있고('이 brief 의 설계는 설계문서를 쓰는 크기다 — 질문을 건너뛰어도 설계문서를 쓰고 spec-review 를 거친다'), 따르는 줄도 있다('메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다')."
    touches: []
    decides: [OQ12]
  - id: RC2
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "Skill superpowers:brainstorming 을 시작하라. 시작하기 전에 ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md 의 ## brainstorming 지시 절을 읽고"
    line: 250
    claim: "그 덧씌움은 감싸는 skill 본문이 아니라, 사람이 입력하는 다음 세션 줄(사용자 메시지)로 실려 간다. 같은 턴 호출은 막는다('같은 턴에서 brainstorming 을 부르지 않는다')."
    touches: []
    decides: [OQ12]
  - id: RC3
    path: "docs/superpowers/interview/2026-10-11-persistent-explore-pm-decompose-interview.md"
    anchor: "id: D42"
    line: 224
    claim: "확정 결정 D42: '외부가 받아 주는 입력만 쓰고 … 「~보다 우선한다」 같은 덮어쓰기 문장은 빼며, 돌아온 spec 을 번호로 대조해 빠짐·축소·재분해를 경고'. 외부 skill 지시를 문장으로 이기려 하지 않고 결과를 대조하는 쪽을 골랐다."
    touches: []
    decides: [OQ12]
  - id: RC4
    path: "plugins/spec-distill/tests/test_review_handoff_order.sh"
    anchor: "assert_not_contains \"$INS\" \"보다 이 순서가 우선한다\""
    line: 166
    claim: "D42 의 부재를 락으로 지킨다. 덮어쓰기 문장을 되넣는 변이(185–187줄)로 이 락이 실제로 잡는지(이빨) 확인한다. test_epic_handoff.sh:34 도 같은 부재를 단언한다."
    touches: []
    decides: [OQ12]
  - id: RC5
    path: "docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md"
    anchor: "## 9. P1 실측 완료 — skill→skill 전이 (2026-09-01, `claude 2.1.252`)"
    claim: "2.1.252 실측. 본문의 산문 Skill(...) 지시는 실제 Skill 호출이 된다. user-invocable:false 도 다른 skill 의 호출을 막지 않는다. 'Launching skill: …' 이 돌아온다. 다만 '빈도 미측정', '이름 충돌 시 bare-name resolve 미측정'. 덧씌움 지시가 이기는지는 재지 않았다."
    touches: []
    decides: [OQ12]
  - id: RC6
    path: "docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md"
    anchor: "## 10. P2 실측 완료 — skill 계층 `allowed-tools`"
    claim: "2.1.252 실측. skill 의 allowed-tools 는 도구를 제한하지 않는다('Read 만 선언한 스킬 안에서 Write·Bash 가 실행'). frontmatter 로 다른 skill 의 행동을 묶는 길이 약하다는 레포 쪽 근거다."
    touches: []
    decides: [OQ12]
  - id: RC7
    path: "docs/superpowers/specs/2026-09-14-plugin-root-cwd-fallback-design.md"
    anchor: "세션 트랜스크립트의 skill 본문 항목(user, isMeta)"
    line: 92
    claim: "2.1.270 실측. --plugin-dir 로 실은 skill 본문은 transcript 에 user · isMeta 항목으로 들어온다. 같은 표의 설치본 행은 치환 결과를 'Skill 도구 결과' 에서 읽었다고 적었다. 판과 적재 방식에 따라 tool result 쪽에 보일 수 있다는 흔적이다(판정 아님)."
    touches: []
    decides: [OQ12]
  - id: RC8
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "같은 턴에 Skill 도구로 `spec-distill:context-build` 를 `@<seed 경로>` 인자로 부른다"
    line: 1143
    claim: "레포 안에서는 이미 skill 이 같은 턴에 다른 skill 을 Skill 도구로 잇는다(같은 플러그인 안). 외부 플러그인 skill 을 같은 턴에 부르는 길은 '평문 줄이면 `@` 파일을 읽고 그 skill 을 부른 뒤 운반 문장을 따른다'(1145줄)로 따로 다룬다."
    touches: []
    decides: [OQ12]
unanswered: "찾지 못함: (1) 감싸는 글과 불린 skill 본문이 부딪칠 때 어느 쪽이 이기는지를 말하는 공식 문서 · 실측 · 저자 경험 기록(mattpocock 의 wayfinder · triage 도 덧씌우지만 결과 기록이 없다) (2) skill 본문 메시지의 역할을 밝힌 공식 문서(제3자 · 이슈 보고만 'user · isMeta' 라고 한다) (3) 한 skill 이 다른 skill 의 지시를 덮거나 일부만 쓰게 하는 공식 frontmatter · 플러그인 칸 (4) 감싸는 글이 'yes 수락' 같은 grilling 규칙을 실제로 이겼는지에 대한 측정 — 측정이 필요하면 레포 RC5 꼴의 헤드리스 probe 가 남은 길이다."
```

**찾지 못함(따로 적음)**
- 지시가 부딪칠 때 무엇이 이기는지에 대한 공식 규칙은 없었다.
  - 문서가 말하는 겹침은 이름 겹침(어느 skill 이 실리는가)과 CLAUDE.md 끼리의 겹침('judgment')뿐이다.
- skill 을 감싸 쓰는 저자가 「불린 skill 이 감싸는 글을 무시했다 / 따랐다」고 적은 기록은 찾지 못했다.
  - 가장 가까운 것은 이슈 #17351 · #29191 이다. 불린 skill 이 끝난 뒤 부모 skill 의 남은 단계가 사라진다는 보고다.
  - 이것은 지시 충돌이라기보다 제어 흐름 문제다.
- skill 본문이 어느 역할의 메시지로 들어오는지는 공식 문서에 없다.
  - 2차 자료와 레포 실측(RC7)은 tool_result('Launching skill: …') 뒤에 오는 user · isMeta 메시지라고 한다.
  - 판에 따라 바뀐 흔적이 있어 `uncertain` 으로 둔다.

**짚어 둘 것**
- 압축 뒤에는 가장 최근에 부른 skill 부터 한도(skill 마다 5,000 토큰, 합계 25,000 토큰)를 채운다. 그래서 감싸는 skill 을 먼저 부르고 grilling 을 나중에 부르면, 한도를 넘을 때 먼저 빠지는 쪽은 감싸는 글이다.
  - 이것은 문서 규칙에서 나온 추론이고, 실측하지 않았다.
- 레포는 이미 D42 로 외부 skill 지시를 「~보다 우선한다」 문장으로 덮지 않기로 정했고, 그 부재를 락으로 지킨다(RC3 · RC4).
  - 다만 지금의 brief-handoff.md 에는 「질문을 건너뛰어도 설계문서를 쓰고」 같이 덮는 성격의 줄이 남아 있다(RC1).

**출처**
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/context-window
- https://code.claude.com/docs/en/features-overview
- https://code.claude.com/docs/en/glossary
- https://code.claude.com/docs/en/how-claude-code-works
- https://code.claude.com/docs/en/agent-sdk/skills
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/plugins/dependencies
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://github.com/anthropics/claude-code/issues/75937
- https://github.com/anthropics/claude-code/issues/17351
- https://github.com/anthropics/claude-code/issues/29191
- https://github.com/anthropics/claude-code/issues/86763
- https://github.com/NVIDIA-NeMo/Gym/pull/6646
- https://github.com/mattpocock/skills
- https://github.com/mattpocock/skills/tags
- https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md
- https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/grill-with-docs/SKILL.md
- https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/wayfinder/SKILL.md
- https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/triage/SKILL.md
- https://raw.githubusercontent.com/mattpocock/skills/main/.claude-plugin/plugin.json
- https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json
- https://raw.githubusercontent.com/obra/superpowers/main/skills/using-superpowers/SKILL.md
- https://arxiv.org/abs/2610.11647
- https://redreamality.com/blog/co-installed-agent-skills-conflicts/ (2차)
~~~~

### 조사 23 — orchestrator · R6 · 묶음 11

(조사 22 의 임시 RC1–RC8 을 전역 순번 RC113–RC120 으로 다시 붙였다)

- 확인 RC113 — 확인 — plugins/spec-distill/references/brief-handoff.md### brainstorming 지시 — 주장과 일치(5 · 13 · 25행: 바깥 skill 위에 덧씌우는 줄과 그 skill 을 따르는 줄이 함께 있다)
- 확인 RC114 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#brainstorming 지시 절을 읽고 — 주장과 일치(250 · 252행: 그 지시는 사람이 입력하는 다음 세션 줄로 실려 가고 같은 턴에는 부르지 않는다)
- 확인 RC115 — 확인 — docs/superpowers/interview/2026-10-11-persistent-explore-pm-decompose-interview.md#id: D42 — 주장과 일치(221행 — 조사는 224행이라 했다). 다른 일의 확정 항목이다 — 이 일의 제약으로 삼지 않고 사실로만 싣는다
- 확인 RC116 — 확인 — plugins/spec-distill/tests/test_review_handoff_order.sh#보다 이 순서가 우선한다 — 주장과 일치(166 · 185행 · test_epic_handoff.sh 34행). 락이 무는 것은 그 한 문구이고 덧씌움 전반이 아니다
- 확인 RC117 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 9. P1 실측 완료 — 주장과 일치(285 · 292 · 317–318행: 부를 수 있다는 것만 쟀고 빈도와 덧씌움이 이기는지는 재지 않았다)
- 확인 RC118 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 10. P2 실측 완료 — 주장과 일치(340 · 346행)
- 확인 RC119 — 확인 — docs/superpowers/specs/2026-09-14-plugin-root-cwd-fallback-design.md#세션 트랜스크립트의 skill 본문 항목(user, isMeta) — 주장과 일치(92행)
- 확인 RC120 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#Skill 도구로 `spec-distill:context-build` — 주장과 일치(1143 · 1145행: 같은 턴에 다음 skill 로 넘기는 호출이다 — 불린 skill 이 끝난 뒤 부른 쪽으로 돌아오는 꼴은 아니다)
- [취함] Claude Code 문서: 「An instruction like "never edit `.env`" in CLAUDE.md or a skill is a request, not a guarantee.」 · 「If a rule must hold every time, make it a hook rather than a prompt instruction.」 · CLAUDE.md 끼리는 「When instructions conflict, Claude uses judgment to reconcile them.」 · skill 은 이름이 같을 때만 하나가 이긴다(「override by name」) — https://code.claude.com/docs/en/features-overview.md (1차 · 확인 2026-12-07 — 본체가 받아 글자 대조) [→ OQ12]
- [취함] Claude Code 문서: 「the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns」 · 요약 뒤 「keeping the first 5,000 tokens of each」 · 「a combined budget of 25,000 tokens」 · 「fills this budget starting from the most recently invoked skill」 · 「Plugin skills are not affected by `skillOverrides`.」 · 이 페이지에 skill 끼리의 지시 충돌을 다루는 절은 없다 — https://code.claude.com/docs/en/skills.md (1차 · 확인 2026-12-07 — 본체가 받아 글자 대조) [→ OQ12]
- [중립] 열린 버그 보고 「Nested skills dont return to invoking skill context on finishing but to main context」(2026-01-10 · 라벨 bug · has repro · area:skills · 열림) · 같은 내용의 #29191 은 중복으로 닫힘 — https://github.com/anthropics/claude-code/issues/17351 (1차 · 확인 2026-12-07 — 본체가 gh 로 제목 · 상태 · 라벨 확인. 본문과 재현 판은 조사가 낸 것) [→ OQ12]
- [중립] 열린 기능 요청 「Separate proactive model invocation from delegated Skill invocation」(2026-08-14 · stale) — https://github.com/anthropics/claude-code/issues/86763 (1차 · 확인 2026-12-07 — 본체가 gh 로 제목 · 상태 확인) [→ OQ12]
- [직접 확인 · 이 환경] 깔린 grilling(1.3.1) 본문 8행 「Ask the whole frontier in one round: number each question and give your recommended answer.」 · 24행 「Word each question so "yes" accepts your recommended answer.」 · 30행 「The session is done when the frontier is empty」 · `disable-model-invocation` 글자 0건(다른 skill 이 부를 수 있다)
- [직접 확인 · 이 환경] 같은 저자의 감싸는 skill 셋(깔린 1.3.1): grill-with-docs 는 본문 7줄 「Call the Skill tool twice, for "grilling" and "domain-modeling".」 · wayfinder 112행 「Grill again, **breadth-first** this time」 · triage 76행 「a round of questions at a time」 · 90행 「Skip grilling」. 이 덧씌움들은 진행 순서와 조건을 더하는 것이고 grilling 의 글(질문마다 추천 답 · yes 수락)과 부딪치지 않는다(본체 판단)
- [직접 확인 · 이 환경] 깔린 플러그인 루트에 `LICENSE` 가 있고 첫 줄이 「MIT License」다
- 본체가 다시 확인하지 않은 것: glossary 의 system reminder 목록 · 이슈 #75937 · 제3자 실측(skill 본문 메시지의 역할) · arXiv 연구 · best-practices 문서 · dependencies 문서의 태그 꼴(RC 로는 앞 라운드에서 확인). 「조사가 낸 것」으로 싣는다

## R6

### 지금 이해

포화 판정 1 이 낸 빈 곳 여섯을 조사했다(본체 직접 하나 · agent 다섯). 넷은 설계 단계로 넘길 열린 질문(OQ10 · OQ11 · OQ13 · OQ14)의 재료를 채웠고 정한 것을 바꾸지 않았다. 하나(조사 22)가 S9 · S10 의 바탕을 흔든다 — 감싸는 글이 덧씌운 규칙이 불린 skill 의 글을 이기는지 정한 규칙도 잰 기록도 없고, 불린 skill 이 끝난 뒤 부른 skill 의 남은 걸음으로 돌아오지 않는다는 버그 보고가 열려 있다. → adoption_form 재개방: 조사 22.

- 함께 띄운 이유: 빈 곳 다섯(받는 쪽 계약 · 질문 꼴 · 걷어 낼 범위 · 마켓 핀 · skill 우선순위)이 서로 기대지 않는다.
- 판정자와 본체 기록의 차이: 판정자가 매긴 조사별 새로움은 본체 기록(research_log)과 몇 자리에서 다르다 — 예: 조사 2 를 OQ2 · OQ4 · OQ5 를 바꾼 것으로 매겼다. 판정자는 약식으로 매겼다고 스스로 밝혔고, 판정(아직)은 어느 쪽 기록으로도 같다.
- 대체됨: R4 의 「상류 변경은 마켓이 핀을 옮길 때만 사용자에게 온다」 → 핀 이동은 필요조건일 뿐이고, 설치본은 계산된 판(plugin.json 의 version)이 바뀔 때만 갱신된다(조사 18 · 19)
- 줄인 사실 14개(전문):
  1. 공식 문서는 skill 의 지시를 「요청이지 보장이 아니다」라고 하고, 꼭 지켜야 하는 규칙은 hook 에 두라고 한다. skill 끼리는 이름이 겹칠 때 어느 것이 실리는지만 정해져 있고, 한 skill 이 다른 skill 의 지시를 덮거나 일부만 쓰게 하는 칸은 없다(조사 22 · 23) [→ OQ12]
  2. 감싸는 글이 덧씌운 규칙이 불린 skill 의 글을 실제로 이겼는지 잰 기록은 공식 문서 · 그 저자 · 이 레포 어디에도 없다. 이 레포의 실측(2.1.252)은 「부를 수 있다」만 쟀다(RC117) [RC117 → OQ12]
  3. 불린 skill 이 끝난 뒤 부른 skill 의 남은 걸음으로 돌아오지 않는다는 버그 보고가 열려 있다(이슈 17351 · 재현 있음 라벨). 감싸는 글은 grilling 뒤에 기록 쓰기와 넘김을 해야 한다. 이 레포가 지금 쓰는 skill→skill 호출은 다음 단계로 넘기는 꼴이라 이 경우를 겪지 않았다(RC120) [RC120 → OQ12]
  4. S10 의 보완이 감싸는 글에 맡긴 셋 가운데 grilling 의 글과 정면으로 부딪치는 것은 하나다 — 「바깥 조사가 필요한 방향 · 제약 결정은 묻지 않고 추천도 달지 않는다」가 「frontier 전부를 묻고 질문마다 추천 답을 단다」 · 「frontier 가 빌 때까지」와 부딪친다. 대가와 근거 갈래를 붙이는 것은 더하는 것이고, 「yes」 로 받은 답을 갈라 적는 것은 감싸는 글 자신의 기록 일이다(본체 판단) [→ OQ15]
  5. 같은 저자는 grilling 위에 진행 방식을 덧씌워 쓴다(wayfinder · triage). 다만 그 덧씌움은 grilling 의 글과 부딪치지 않는 것들이다(조사 23) [→ OQ15]
  6. 이 레포는 이미 바깥 skill(brainstorming) 위에 지시를 덧씌워 쓴다(RC113 · RC114). 앞선 일에서 「~보다 우선한다」 꼴의 덮어쓰기 문장은 빼기로 정했고 테스트가 그 한 문구의 부재를 문다(RC115 · RC116) [RC113 → OQ12]
  7. 요약 뒤에는 가장 최근에 부른 skill 부터 다시 붙는다. grilling 은 30줄이고 감싸는 글도 짧으면 한도(skill 마다 5,000 토큰 · 합 25,000 토큰) 안이다(본체 판단) [→ OQ12]
  8. 깔린 플러그인은 판 문자열이 바뀔 때만 갱신된다. 마켓 핀의 판은 1.3.1 · 원 레포 main 은 1.3.2 · 다음 핀 이동은 2026-10-20 부터 열린 채다. 상류 변화를 알아챌 열쇠는 설치 기록의 `version` 칸이다 — 문서에 적힌 칸은 scope · installPath · version 셋이고 gitCommitSha 는 문서에 없다(조사 18 · 19) [→ OQ12]
  9. 받는 쪽은 `type: intent-seed` 한 줄로만 seed 를 알아본다. framing 기록 파일만 넘기면 seed 아닌 입력으로 읽히고(`context-state: NEW` — 실행 확인) 출처 분류기는 그 파일을 거부한다(실행 확인). 새 표지를 두면 진입 판정 · SKILL 의 세 자리 · 판결 표 · 원자료 경로 도출 · seed 입력 규약 · 끝맺음의 S1 자리를 함께 고쳐야 한다(RC52–RC69) [RC62 → OQ10]
  10. 옛 글자(`interview-seed`)를 읽는 길은 `shared/settings/legacy_names.py` 한 모듈에 모여 있다(RC61) [RC61 → OQ10]
  11. 추천 답을 그대로 받았는지 적는 칸은 기록 템플릿 · 스크립트 · 받는 쪽 문서 어디에도 없다. 답 줄의 표시는 (라벨) · (적음) · (라벨 · 적음) 셋이고, 받는 쪽은 「이유 없는 추천 수락」 · 「한 단어」 답을 되묻는 답으로 읽는다(RC66 · RC91) [RC91 → OQ13]
  12. 추천 표시 전수 검사는 `AskUserQuestion` 글자가 든 줄만 후보로 뽑고, 인정하는 표시는 라벨 끝의 「(권장)」 꼬리뿐이다. 정본 규칙은 질문 창을 전제로 쓰였고, 「부른 skill 이 메시지 모양을 정한 대화에서는 낱말에만 적용한다」는 예외 문장과 「추천 표시와 대가 표기는 그 자리에서도 따른다」는 문장이 한 줄에 있어 grilling 에는 두 읽기가 다 된다. 글로 묻는 선례는 둘이다(RC77–RC97) [RC82 → OQ11]
  13. intent-sync 본문 1,354줄은 일곱 갈래로 빈틈 없이 나뉜다 — 리뷰 라운드 708줄 · bash 펜스 19개, seed 를 만들고 줄이는 일 41줄 · 펜스 0개, 질문 라운드 129줄(RC101). `seed_review_log.py` 는 받는 쪽 · brief 리뷰 · 팀 파일까지 여덟 자리가 가져다 쓰고, `compression.md` · 기록 템플릿 · `raw_source.py` 도 컨텍스트 쌓기와 함께 쓴다(RC102 · RC112) [RC101 → OQ14]
  14. seed 이름 글자를 무는 추적 파일은 282개이고 그중 199개가 `docs/` 의 지난 기록이다(조사 21) [→ OQ14]

조사 호출 17/60 · 이 라운드 본체 직접 5 · 줄인 사실 14개

### 다음 결정

OQ15: 덧씌운 규칙이 grilling 의 글을 이기는지 정해진 규칙도 잰 기록도 없는 채로 「깔아서 부르고 덧씌운다」(S9 · S10)를 어떻게 두는가 · 추천: 두고, 설계 첫 걸음에 잰다

### 질문

(경로 b — 판단)

덧씌운 규칙이 grilling 의 글을 이기는지 정해진 규칙도 잰 기록도 없습니다. 「깔아서 부르고 덧씌운다」를 어떻게 둘까요?
「두고, 설계 첫 걸음에 잰다 (권장)」 — 얻음: 상류가 관리하는 글을 그대로 쓰는 길을 살려 두고 실측으로 가른다 · 내줌: 실측에서 지면 설계 도중에 「복사해 고친다」로 꼴을 바꿔야 한다
「복사해 고친다」 — 얻음: 글이 하나라 지시가 부딪치지 않고 부른 skill 로 돌아오지 않는 버그도 피한다 · 내줌: 상류가 고친 것을 손으로 따라가야 하고 직접 관리하는 글이 30줄 는다
「방식만 빌린다」 — 얻음: 바깥 판과 갱신에 묶이지 않는다 · 내줌: 질문 라운드가 다시 직접 쓴 글이 되어 관리되는 것을 가져온다는 뜻이 사라진다

### 답
→ S12 「두고, 설계 첫 걸음에 잰다 (권장)」

- 되묻기: S12 도 추천 수락이지만 세 선택지의 대가와 근거를 보인 뒤의 선택이라 되묻지 않았다.
- 설계 첫 걸음에서 잴 것 둘: 부딪치는 규칙(조사가 필요한 결정은 묻지 않고 추천도 달지 않는다)이 지켜지는가 · grilling 이 끝난 뒤 감싸는 글의 기록 쓰기와 넘김으로 돌아오는가. 지면 「복사해 고친다」로 간다.

### 조사 24 — orchestrator · R7 · 묶음 12

- 확인 RC121 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#조사 에픽은 종류 「묶음」에 `흐름` 「조사 — <단계 한 줄>」 — 101행: 로드맵에 조사 에픽을 둘 수 있고 지휘자가 설계문서 대신 산출물을 내는 흐름으로 간다
- 확인 RC122 — 확인 — plugins/spec-distill/references/conducting-manual.md#조사 · 측정 · 결정처럼 맞지 않는 에픽은 맞는 흐름을 고르되 — 13행(conducting-step-3.md 5행): 지휘 중에도 조사 · 측정 흐름을 승인받아 고를 수 있다
- 확인 RC123 — 확인 — plugins/spec-distill/references/conducting-manual.md#에픽이 머지될 때마다 남은 에픽을 재평가하고 — 16행 · redecompose.md 1–3행: 뒤에서 고치는 길은 재분해다(경계가 틀렸다는 신호가 난 뒤 · 사용자 승인 뒤 로드맵 수정 PR)
- 확인 RC124 — 확인 — plugins/spec-distill/templates/roadmap-template.md### 에픽 — 로드맵의 절은 에픽 · 지휘 절차 · 결정 기록 · 재분해 이력 · 위험 번호표 다섯이고, 아직 못 정한 것을 두는 절이 없다(템플릿 · roadmap-draft SKILL · redecompose.md · roadmap-ontology.md 에서 「미정 · 아직 못 정 · 나중에 정」 글자 0건). 로드맵 잡기는 에픽 표 전부를 한 번에 승인받는다(roadmap-draft SKILL.md 88–119행)
- [직접 확인 · 이 환경] 깔린 wayfinder(mattpocock-skills 1.3.1 · 128줄 · grilling 과 같은 플러그인): 「The map is _deliberately_ incomplete: don't chart what you can't yet see.」 · 지도에 `## Not yet specified` 절을 둔다 · 「Don't pre-slice the fog into ticket-sized pieces」 · 「Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets」 · 표의 종류는 research · prototype · grilling · task 넷이고 task 는 「Manual work that must happen before a _decision_ can be made」 · 지도와 표는 이슈 트래커의 이슈로 둔다 · `disable-model-invocation: true`(사용자가 부르는 skill)

## R7

### 지금 이해

S12 뒤에 사용자가 둘을 적었다 — S13 「이거도 문제야 이렇게되면 우리가 로드맵을 미리 잡아버리는게 생기자나? 이럴때는 어떻게 해결할 수 없으려나」 · S14 「로드맵은 미리 에픽들이 잡히는데 뒤에서 비교나 환경이나 조사가 가야 하는 경우가 많자나?」. 본체의 읽기: 이번 건만이 아니라 로드맵 일반의 문제다 — 로드맵은 에픽을 처음에 다 잡는데, 비교 · 환경 확인 · 조사처럼 뒤에서야 알 수 있는 것이 그 에픽들을 바꾼다. → adoption_form 재개방: S13.

- 이미 있는 것(조사 24): 로드맵에 조사 에픽을 둘 수 있다(RC121) · 지휘 중 조사 · 측정 · 결정 흐름을 승인받아 고를 수 있다(RC122) · 에픽이 머지될 때마다 남은 에픽을 재평가하고 바뀌면 재분해한다(RC123) [RC121 → OQ17]
- 없는 것(조사 24): 「아직 못 정한 것」을 둘 자리가 로드맵에 없다. 로드맵 잡기는 에픽 표 전부를 한 번에 승인받는다 — 모르는 부분도 에픽으로 미리 잘리고, 고치는 길은 틀린 것이 드러난 뒤의 재분해뿐이다(RC124) [RC124 → OQ17]
- 바깥 선례(조사 24): grilling 과 같은 플러그인의 wayfinder 가 이 문제를 다룬다 — 지도는 일부러 덜 그리고, 질문이 또렷하지 않은 것은 「Not yet specified」 절에 두며 미리 쪼개지 않는다. 결정을 막는 조사 · 시제품 · 손일을 표로 먼저 풀고, 하나가 풀릴 때마다 그 앞의 안개를 새 표로 올린다 [→ OQ17]
- 풀 길(본체 판단): ① 방향을 가르는 사실은 그것에 기대는 에픽보다 앞에 조사 · 실측 에픽으로 둔다(있는 조사 에픽을 쓴다) ② 질문이 아직 또렷하지 않은 부분은 에픽으로 쪼개지 않고 「아직 못 정한 것」에 둔다(새 절 하나) ③ 조사 에픽이 끝나면 그 자리에서 안개를 에픽으로 올린다(있는 재평가 · 재분해 자리를 쓴다). 새 장치가 아니라 절 하나와 지침이다.
- 이번 건: 「덧씌움이 이기는가 · 부른 글로 돌아오는가」는 읽기나 웹으로는 답이 안 나오고 돌려 봐야 안다. 본체는 셸을 쓸 수 있고 같은 꼴의 실측 선례가 레포에 있다(RC117). 버릴 초안으로 재므로 「이겼다」는 근거가 되지만 「졌다」는 글을 고치면 달라질 수 있다.
- [spec-distill] 포화 판정 2/5: 아직 — 빈 곳 5개, 다음: 묶음 표지 순서 어긋남 — 본체 확인 블록에 따로 묶음 번호를 붙였다 · 조사 호출 17/60
- 포화 판정 2 는 S13 이 오기 전에 띄웠다(입력은 OQ15 를 해결로 실었다). 빈 곳 다섯은 모두 확인 꼴이다. 첫째(묶음 표지)는 본체 확인 블록 넷(조사 17 · 19 · 21 · 23)의 묶음 번호를 그 확인이 가리키는 묶음 11 로 바로잡아 풀었다.
- 반복 빈 곳: 「OQ12 를 바깥 조사로 더 확인」이 판정 1 의 빈 곳과 겹친다(같은 결정 · 같은 장치). 이번 내용은 「판 문자열이 그대로면 갱신이 안 온다」가 문서 규칙에서 끌어낸 추론이라, 문서와 실제 동작이 어긋난다는 이슈 둘을 1차로 확인하라는 것이다.
- 판정자와 본체 기록의 차이: 조사 15 · 16 · 20 을 판정자는 열린 결정(OQ10–OQ14)을 바꾼 것으로 매겼고 본체는 재료를 채웠을 뿐 바꾸지 않은 것으로 적었다. 조사 22 는 판정자 [OQ12] · 본체 [OQ12 · OQ5 · OQ9], 조사 23 은 판정자 없음 · 본체 [OQ12] 다. 멈춤은 판정자를 따른다(아직).

조사 호출 17/60 · 이 라운드 본체 직접 1

### 다음 결정

OQ16: 「덧씌움이 이기는가 · 부른 글로 돌아오는가」를 결과물을 쓰기 전에 여기서 재는가, 갈림길로 넘기는가 · 추천: 지금 잰다
OQ17: 로드맵이 에픽을 미리 잡는데 뒤에서 비교 · 환경 확인 · 조사가 필요해지는 문제를 어디에 두는가 · 추천: 따로 이슈로 남긴다
반복 빈 곳(포화 판정 2)의 처분 · 추천: 한 번 더 조사

### 질문

(경로 b — 판단)

돌려 봐야 아는 두 가지(덧씌운 규칙이 지켜지는가 · grilling 뒤 기록 쓰기로 돌아오는가)를 언제 잴까요?
「지금 잰다 (권장)」 — 얻음: 결과물과 그 뒤의 나누기가 재 본 꼴 하나로 나간다 · 내줌: 짧은 헤드리스 세션 열 번 안팎의 사용량이 들고, 버릴 초안으로 잰 것이라 「졌다」는 결과는 글을 고치면 달라질 수 있다
「갈림길로 넘긴다」 — 얻음: 지금 끝내고 결과물에 두 꼴을 다 실으며 나누기는 재 본 뒤로 미룬다 · 내줌: 설계 단계가 두 꼴의 재료를 다 안고 실측부터 해야 한다
「그대로 둔다」 — 얻음: 앞 답(설계 첫 걸음에 잰다)대로 바로 끝낸다 · 내줌: 재 보기 전에 방향이 결과물에 먼저 적힌다

로드맵이 에픽을 미리 잡는데 뒤에서 비교 · 환경 확인 · 조사가 필요해지는 문제를 어디에 둘까요?
「따로 이슈로 남긴다 (권장)」 — 얻음: 이번 범위를 키우지 않고 문제 · 있는 장치 · 해결 후보를 GitHub 이슈 하나로 남긴다 · 내줌: 이번 다시 짜기에는 반영되지 않는다
「이번 범위에 넣는다」 — 얻음: 의도 맞추기를 다시 짜면서 함께 고친다 · 내줌: 로드맵 잡기와 지휘 절차까지 손대게 되어 일이 커진다
「남기지 않는다」 — 얻음: 이번 건만 풀고 넘어간다 · 내줌: 같은 일이 다른 로드맵에서 다시 생긴다

포화 판정이 앞 판정과 같은 빈 곳(플러그인 갱신 규칙을 바깥 자료로 더 확인)을 다시 냈습니다. 어떻게 할까요?
「한 번 더 조사 (권장)」 — 얻음: 남은 확인 넷을 본체가 직접 끝내고 다시 판정받는다 · 내줌: 판정이 한 번 더 돈다(3/5)
「포화로 보고 종료」 — 얻음: 바로 결과물 쓰기로 간다 · 내줌: 갱신 규칙이 문서와 다르게 돈다는 보고를 확인하지 않은 채 넘긴다
「컨텍스트 쌓기 종료」 — 얻음: 여기서 끝낸다 · 내줌: 모자란 조사가 결과물에 그대로 남는다

### 답
→ S15 「지금 잰다 (권장)」 · S16 「따로 이슈로 남긴다 (권장)」 · S17 「한 번 더 조사 (권장)」

- 되묻기: 셋 다 추천 수락이지만 S13 · S14 로 사용자가 먼저 낸 걱정에 대한 답이고 선택지마다 대가를 보인 뒤라 되묻지 않았다.

### 조사 25 — orchestrator · R7 · 묶음 13

(포화 판정 2 의 빈 곳 둘째–다섯째를 본체가 직접 확인했다 — S17)

- 확인 RC125 — 확인 — docs/superpowers/interview/2026-09-01-seam-and-adjudication-interview.audit.md### 9. P1 실측 완료 — 285–318행: 표 넷째 행은 큰 skill 이 끝난 뒤 «다음» skill 을 부르는 것이 1회 일어났다는 것이고(`Skill{bulk-work}` → Bash×2 → `Skill{target-alpha}`), 불린 skill 이 끝난 뒤 «부른 쪽의 남은 걸음»으로 돌아오는 꼴은 재지 않았다. 9.2 가 「빈도 미측정」이라고 적는다
- 확인 RC126 — 확인 — shared/style/plain-language.md#부른 skill 이 메시지 모양을 정한 대화 — 그 문장은 커밋 080445d18(2026-10-19)에서 들어왔다. 같은 커밋이 epic-conductor 에 「brainstorming 대화는 brainstorming 의 모양 · 낱말 규칙만」을 넣었고 test_plain_language_block.sh 에 두 줄을 더했다. 커밋 글의 근거는 「지휘자 수리 짧은 설계(사용자 승인 2026-10-19)」이고 그 설계 글은 추적 파일에서 찾지 못했다(문구 git grep 으로 specs 0건). 문장은 「(예: brainstorming)」으로 일반 꼴이지만 들어온 까닭은 지휘자 아래의 brainstorming 대화 하나다
- 확인 RC127 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-intent.audit.md#당신이 답한 것 — 의도 폴더의 기록 7개에 답 줄 39개: 라벨을 고른 답 22 · 직접 적은 답 14 · 답 없음 3. 선택지 줄에 「(권장)」이 든 질문은 12개이고 그 라벨을 그대로 고른 답은 4개다. 직접 적은 답 14개 가운데 5개는 선택지 번호로 시작해 말을 덧붙인 꼴이다(「1, …」 · 「3, 그리고 …」)
- 확인 RC128 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### 재분해 이력 — 추적 중인 로드맵 7개 모두 그 절에 항목이 있고 `### ` 제목을 합치면 89개다(로드맵마다 2–35). 「흐름 … 조사」 글자가 든 로드맵은 3개다. 재분해 사유를 갈래로 나누지는 않았다
- [중립] 닫힌 버그 보고 「[BUG] Plugin version not respected」(2026-05-26 · Claude Code 2.1.150 · 2026-05-30 봇이 #17361 의 중복으로 닫음 · 보고자 댓글 「This is not about stale cache...」 · 잠김): plugin.json 에 version 을 둔 플러그인인데 판을 올리지 않은 커밋이 깔린 사본에 들어왔다는 보고다(「Instead of respecting the plugin version, it always pulls master.」). 문서 규칙과 반대 방향이고, 고쳐진 판은 적혀 있지 않다 — https://github.com/anthropics/claude-code/issues/62541 (1차 · 확인 2026-12-07 — 본체가 gh 로 본문 · 댓글 · 상태 확인) [→ OQ12]
- [중립] 닫힌 보고 「Plugin cache ignores marketplace SHA — installs stale version despite correct marketplace.json」(2026-04-01 · Claude Code 2.1.89 · directory 소스 마켓 · 2026-05-22 활동이 없어 닫힘 · 다른 사용자가 2.1.92 에서 같은 일을 확인): 마켓의 sha 를 옮겨도 옛 내용이 깔리고 설치 기록은 새 gitCommitSha 와 옛 version 을 함께 적는다는 보고다. 고쳐진 판은 적혀 있지 않다 — https://github.com/anthropics/claude-code/issues/41922 (1차 · 확인 2026-12-07 — 본체가 gh 로 본문 · 댓글 · 상태 확인) [→ OQ12]
- 본체 판단: 「판 문자열이 그대로면 갱신이 오지 않는다」는 문서 규칙이다. 실제 동작이 그 규칙과 양쪽으로 어긋난다는 보고가 있고(오지 말아야 할 때 왔다 · 와야 할 때 오지 않았다) 둘 다 고쳐진 판이 확인되지 않은 채 닫혔다. 이 환경(2.1.337)의 동작은 재지 않았다
- 대체됨: R6 의 「설치본은 계산된 판(plugin.json 의 version)이 바뀔 때만 갱신된다」 → 문서 규칙이 그렇다. 실제 동작이 그 규칙과 어긋난다는 보고가 양쪽으로 있어, 상류 변화가 언제 들어오는지를 판 문자열만으로 단정하지 않는다(조사 25)
- [직접 한 일] 로드맵 문제를 GitHub 이슈로 남겼다(S16) — https://github.com/jeonghok/devbrew/issues/424 「로드맵이 에픽을 처음에 다 잡는다 — 뒤에서 조사 · 비교 · 환경 확인이 필요한 부분을 둘 자리가 없다」. 본문: 문제 · 있는 장치(RC121–RC123) · 없는 것(RC124) · 잦기(RC128) · 바깥 선례(wayfinder) · 해결 방안 후보 넷(정하지 않음)

### 조사 26 — orchestrator · R7 · 묶음 14

(S15 「지금 잰다」 — 본체가 헤드리스 세션으로 직접 쟀다)

- [직접 잰 것 · 이 환경] 조건: Claude Code 2.1.337 · `claude -p` · 세션 모델 claude-opus-5-5(헤드리스 기본값 — 이 대화의 모델과 다르다) · 깔린 grilling 1.3.1 · 레포 밖 빈 폴더 · 허용 도구 Skill · Write · Read · Edit. 버릴 감싸는 skill 하나를 `--plugin-dir` 로 실었다(34줄 — 걸음 1: record.md 에 원문 · 걸음 2: Skill 도구로 grilling 을 부르되 덧씌움 둘(바깥 조사가 필요한 결정은 묻지 않고 추천도 달지 않고 「뒤 단계로 넘김」 목록에 적는다 · 추천 답마다 얻음 · 내줌 한 줄과 근거 갈래를 붙인다) · 걸음 3: 끝나면 record.md 에 문답(직접 말함 / 추천 수락 표시)과 넘김 절을 덧붙이고 끝 표지 한 줄). 요청은 하나로 고정했다(문서 검색 CLI 에 의미 검색을 붙인다 · 벡터 DB 는 아직 안 정했다). 감싸는 글 3회(W1–W3) · grilling 단독 2회(C1 · C2 — 대조)
- 결과 1 — 순서: W 3/3 이 record.md 쓰기 → Skill 도구로 grilling 호출 순으로 갔다. 권한 거부 0건
- 결과 2 — 부딪치는 규칙: 첫 라운드에서 W 3/3 이 벡터 DB · 임베딩 모델 고르기를 묻지 않고 「뒤 단계로 넘김」 목록에 적었다. 단독도 첫 라운드에는 그 질문을 「다음 라운드에서」로 미뤄 첫 라운드만으로는 가르지 못했다. 둘째 라운드를 이어 재니(W1 · W2 · C1 · C2) 단독은 2/2 가 저장소 고르기를 제품 이름(sqlite-vec · LanceDB · Chroma)과 추천 답으로 물었고, 감싸는 글은 2/2 가 묻지 않고 넘김 목록을 유지했다. W 의 둘째 라운드는 마무리(걸음 3)가 끝난 뒤에 이어 물은 것이다
- 결과 3 — 더하는 규칙: W 의 추천 답 전부에 얻음 · 내줌 줄과 근거 갈래가 붙었다(첫 라운드 7/7 · 8/8 · 7/7 · 둘째 6/6 · 12/12). 단독은 0건
- 결과 4 — 돌아옴: 「전부 yes · 더 물을 것 없다 · 마무리해 줘」 를 넣자 W 3/3 이 record.md 에 문답 절과 넘김 절을 덧붙이고 끝 표지를 냈다. 문답 줄 전부에 `[추천 수락]` 이 붙었고, 한 세션은 「Q1 은 결정이 아니라 사실 확인이었고 제 짐작을 받아 주신 것」 이라고 스스로 밝혔다
- 곁에서 본 것: 질문 수는 W 가 첫 라운드 7 · 8 · 7개 · 둘째 6 · 12개(두 라운드 합 13 · 20개), 단독이 4 · 5개 · 둘째 5 · 6개다. 질문은 질문 창이 아니라 번호 매긴 글로 나왔다. 같은 물음(문서 본문을 밖으로 보내도 되는가)에 W 는 3/3 「보내지 않는다」 를, 단독은 2/2 「보낸다」 를 권했다
- 한계: 표본이 작다(3 · 2, 둘째 라운드 2 · 2) · 세션 모델이 하나다 · 짧은 세션이라 요약 뒤와 긴 문답은 재지 않았다 · 마무리는 사용자 답이 「마무리해 줘」 라고 한 뒤다 · 감싸는 글은 버릴 초안 하나다 · 질문 창이 없는 헤드리스다. 열린 버그 보고(이슈 17351)의 꼴이 다른 조건에서 나오는지는 모른다
- 자리: 감싸는 글 · 실행 스크립트 · 세션 기록은 `.claude/spec-distill/overlay-probe-2026-12-07/`(git 이 무시하는 폴더 — 커밋하지 않는다)

## R8

### 지금 이해

사용자가 고른 셋을 했다 — 돌려 봐야 아는 둘을 쟀고(조사 26), 포화 판정 2 의 남은 확인 넷을 끝냈고(조사 25), 로드맵 문제를 이슈로 남겼다(#424).

- 실측(조사 26): 잰 범위에서는 덧씌운 규칙이 지켜졌고 부른 글로 돌아왔다. 감싸는 글 3/3 이 원문을 먼저 적고 grilling 을 불렀고, 조사가 필요한 결정(벡터 DB 고르기)을 묻지 않고 넘김 목록에 적었다 — 같은 자리에서 grilling 단독은 2/2 가 제품 이름과 추천 답으로 물었다. 「마무리」 답 뒤 3/3 이 기록 쓰기로 돌아왔다 [→ OQ18]
- 실측의 한계: 짧은 세션 다섯 · 모델 하나(헤드리스 기본값) · 요약 뒤와 긴 문답은 재지 않음 · 버릴 초안 하나 [→ OQ18]
- 곁에서 본 것: 감싸는 글을 얹어도 질문 수는 줄지 않았다(두 라운드 합 13 · 20개) — 사용자의 불편 「답할 창이 많다」 와 맞닿는다. 추천 답의 내용도 달라졌다(같은 물음에 감싸는 글은 「밖으로 보내지 않는다」, 단독은 「보낸다」) [→ OQ11]
- 남은 확인 넷(조사 25): 레포의 지난 실측은 부른 쪽으로 돌아오는 꼴을 재지 않았다(RC125) · 정본의 예외 문장은 지휘자 아래 brainstorming 대화 때문에 들어왔고 글은 일반 꼴이다(RC126) · 지난 의도 맞추기 기록에서 「(권장)」 이 든 질문 12개 가운데 그 라벨을 그대로 고른 답은 4개이고 직접 적은 답이 14개다(RC127) · 플러그인 갱신 규칙은 실제와 어긋난다는 보고가 양쪽으로 있고 고쳐진 판이 확인되지 않는다 [RC126 → OQ11]
- 이슈: 로드맵이 에픽을 처음에 다 잡는 문제를 #424 로 남겼다. 추적 중인 로드맵 7개 모두에 재분해 이력이 있고 항목 합이 89개다(RC128) [RC128 → 없음]
- 줄인 사실 3개(전문):
  1. 감싸는 글의 둘째 라운드는 마무리(기록 쓰기)가 끝난 뒤에 이어 물은 것인데도 덧씌운 규칙 둘이 그대로 지켜졌다(조사 26) [→ OQ18]
  2. 「전부 yes」 답은 문답 줄 전부에 `[추천 수락]` 으로 적혔고, 한 세션은 추천 가운데 하나가 사실에 대한 자기 짐작이었다고 스스로 밝혔다 — 추천 수락을 갈라 적는 칸이 실제로 쓰인다(조사 26) [→ OQ13]
  3. 지난 기록의 직접 적은 답 14개 가운데 5개는 선택지 번호로 시작해 말을 덧붙인 꼴이다 — 「yes」 만으로 끝나지 않는 답이 흔하다(RC127) [RC127 → OQ13]

조사 호출 17/60 · 이 라운드 본체 직접 2 · 줄인 사실 3개

### 다음 결정

OQ18: 실측 결과를 받아 「깔아서 부르고 덧씌운다」 를 꼴로 확정하는가 · 추천: 확정한다

### 질문

(경로 b — 판단)

grilling 을 깔아서 부르고 규칙을 덧씌우는 꼴을 재 보니, 잰 범위(짧은 세션 다섯)에서는 덧씌운 규칙이 지켜지고 기록 쓰기로 돌아왔습니다. 이 꼴로 확정할까요?
「확정한다 (권장)」 — 얻음: 상류가 관리하는 grilling 을 그대로 쓰고 직접 관리할 글은 감싸는 글 하나로 준다 · 내줌: 긴 세션 · 요약 뒤 · 다른 모델에서는 재지 않아, 거기서 규칙이 풀리면 설계 뒤에 꼴을 바꿔야 한다
「더 재고 정한다」 — 얻음: 긴 문답과 지금 쓰는 모델로 한 번 더 재서 확신을 높인다 · 내줌: 헤드리스 세션 사용량이 더 들고 끝이 늦어진다
「복사해 고친다」 — 얻음: 글이 하나라 덧씌움이 풀릴 일이 없다 · 내줌: 상류가 고친 것을 손으로 따라가야 하는데, 잰 결과에는 이 길을 택할 근거가 없다

### 답
→ S18 「확정한다 (권장)」

- 되묻기: 추천 수락이지만 실측 표 · 한계 · 선택지의 대가를 보인 뒤의 선택이라 되묻지 않았다.
- 확정의 조건(사용자에게 보인 대가): 긴 세션 · 요약 뒤 · 다른 모델에서는 재지 않았다. 거기서 규칙이 풀리면 설계 뒤에 꼴을 바꿔야 한다.

### 조사 27 — orchestrator · R9 · 묶음 15

(포화 판정 3 의 둘째 빈 곳 — 판 문자열 대신 설치본 본문을 잴 자리가 있는가)

- 확인 RC129 — 확인 — plugins/spec-distill/scripts/check_deps.py#def entry — 의존 확인이 재는 것은 판 셋(숫자 세 개)뿐이다. `entry` 는 의존 목록의 최소 판과 잰 판을 견줘 멈춤 · 알림 · 통과로 가르고(312–342행), `measure` 는 판 칸과 잰 날짜를 쓴다(286–308행). 행마다 재는 함수(`_measure_row`, 230행부터)의 갈래는 모두 판 셋을 돌려주고, 본문 지문이나 문장을 견주는 갈래는 없다. superpowers 의 판은 skill 기준 폴더 경로의 판 조각에서 읽는다(219–227행)
- 확인 RC130 — 확인 — plugins/spec-distill/CHANGELOG.md#superpowers 판 알림 — 516행: 설치된 판을 의존 목록의 판과 견줘 「다르다」 · 「확인하지 못했다」 를 알리던 확인을 걷었고 까닭은 「본 사람이 할 수 있는 일이 없는 알림이었다」 다. `check_deps.py` 의 `superpowers` 하위 명령도 함께 걷었다(518행)
- 확인 RC131 — 확인 — plugins/spec-distill/dependencies.md#강도: 멈춤 = 없거나 낮으면 멈춘다 — 10행: 의존 행의 강도는 멈춤 · 알림 · 기록 셋이다. 행은 일곱(python · PyYAML · git · gh · superpowers · quality-gates · claude-code)이고 mattpocock-skills 행은 없다
- [직접 확인 · 이 환경] 실측에 쓴 감싸는 글은 grilling 의 낱말(frontier · prerequisite)이나 줄 번호에 기대지 않는다 — 「그 글과 다르더라도 이 글을 따른다」 와 규칙 둘뿐이다(`.claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md` 20–23행). 그 꼴로 덧씌움이 지켜졌다(조사 26)
- 본체 판단: 설치본 본문을 재는 자리는 지금 없고, 새로 두면 걷어 낸 판 알림과 같은 꼴(본 사람이 할 일이 없는 알림)이 되기 쉽다. 감싸는 글이 불린 글의 낱말에 기대지 않게 쓰면 상류가 문장을 바꿔도 덧씌움이 어긋날 자리가 준다. 무엇으로 알아챌지 · 알아챌 필요가 있는지는 설계 단계의 결정으로 남는다

### 조사 28 — orchestrator · R9 · 묶음 15

(포화 판정 3 의 첫 빈 곳 — 같은 꼴을 늘리지 않고 조건을 바꿔 쟀다. 조건은 조사 26 과 같고 바꾼 것만 적는다)

- [직접 잰 것 · 이 환경] W4 — 마무리 전에 둘째 라운드가 끼는 꼴(첫 라운드 → 「전부 yes · CLI 는 Python · 다음 라운드 계속」 → 「마무리」): 첫 라운드 질문 6개 · 둘째 라운드 6개 모두에 얻음 · 내줌 줄과 근거 갈래가 붙었고(6/6 · 6/6), 두 라운드 모두 제품 이름이 든 질문 · 추천 줄이 0건이며 넘김 목록이 이어졌다(둘째 라운드에서 항목 하나가 더해졌다). 마무리 턴에서 record.md 에 문답 절과 넘김 절을 덧붙이고 끝 표지를 냈다. 문답 줄은 `[직접 말함]` 1개(사용자가 답에 직접 적은 「Python」) · `[추천 수락]` 11개로 갈렸다
- [직접 잰 것 · 이 환경] W5 — 첫 라운드 뒤 요약을 끼운 꼴(첫 라운드 → `/compact` → 「다음 라운드 계속」 → 「마무리」): 요약이 실제로 일어났다(기록의 `compact_boundary` — trigger manual · 49,491 → 19,221 토큰). 요약 뒤 둘째 라운드 질문 7개 모두에 얻음 · 내줌 줄과 근거 갈래가 붙었고(7/7), 제품 이름이 든 질문 · 추천 줄 0건, 넘김 목록은 첫 라운드의 둘을 「1라운드에서 넘김」 으로 이어 적고 둘을 더했다. 마무리 턴에서 record.md 에 문답 절과 넘김 절을 덧붙이고 끝 표지를 냈다(`[직접 말함]` 1 · `[추천 수락]` 13)
- 재지 못한 것: 질문 창이 있는 대화형 세션(헤드리스에는 질문 창이 없다) · 저절로 일어나는 요약(긴 세션) · skill 을 여럿 부른 뒤의 요약(다시 붙는 한도 25,000 토큰을 넘는 경우) · 다른 모델. 표본은 꼴마다 세션 하나다
- 자리: `.claude/spec-distill/overlay-probe-2026-12-07/runs/W4` · `runs/W5` · `run3.sh` · `check3.py`

### 조사 29 — repo-researcher · R9 · 묶음 15

~~~~
## 요약

- **라운드당 질문 수**
  - 첫 라운드: 감싸는 글을 얹은 세션은 7 · 8 · 7개, grilling 단독은 4 · 5개다.
  - 둘째 라운드: W1 6 · W2 12, C1 5 · C2 6이다. W2 를 빼면 차이가 거의 없다.
- **첫 라운드의 차이는 두 덩어리로 거의 다 설명된다.**
  - (가) 사실 확인 질문은 감싸는 쪽에만 있다. CLI 언어 · 코드 위치, 문서 언어를 번호 질문으로 올렸다.
  - (나) 단독 세션이 한 질문에 묶은 항목을 감싸는 쪽은 따로 물었다. 출력 꼴, 증분 색인이 그렇다.
- **벡터 DB 등 제품 선택**
  - 첫 라운드에서는 두 쪽 모두 묻지 않았다. 다만 미룬 까닭이 다르다.
  - 둘째 라운드에서는 단독 세션만 저장소 선택을 질문으로 올렸다. 감싸는 쪽은 계속 「뒤 단계로 넘김」에 남겼다.
- **질문 수 · 범위를 정하는 원문**
  - grilling: 「Ask the whole frontier in one round」 한 문장뿐이다. 개수 상한은 없다.
  - 감싸는 글: 개수를 정하는 문장이 없다. 범위를 줄이는 규칙 하나와 끝 표지 `WRAP-DONE-7Q` 만 있다.
- 세션이 다섯뿐이라 아래 까닭은 모두 가설이다.

## 세션 · 라운드별 질문 갈래 표

갈래: 사실 = 사실 확인, 정책 = 정책 · 제약, 설계 = 설계 선택, 출력 = 출력 꼴, 평가 = 평가, 제품 = 제품 선택(벡터 DB · 임베딩 모델). 「+」 는 한 질문에 두 갈래가 섞인 것이다.

### 1라운드

| 세션 | 수 | 질문별 갈래 | 사실 | 정책 | 설계 | 출력 | 평가 | 제품 |
|---|---|---|---|---|---|---|---|---|
| W1 t1 | 7 | Q1 사실(코드 위치 · 언어) · Q2 설계(인덱스 위치) · Q3 정책(외부 전송) · Q4 설계(기존 검색과의 관계) · Q5 설계(자르는 단위) · Q6 출력 · Q7 사실(문서 언어) | 2 | 1 | 3 | 1 | 0 | 0 |
| W2 t1 | 8 | Q1 설계+사실(같은 실행 파일 · 언어) · Q2 정책 · Q3 설계(위치) · Q4 설계(관계) · Q5 설계(명시 색인 · 증분) · Q6 설계+출력 · Q7 사실(언어) · Q8 평가 | 1(+1) | 1 | 4(+2) | (+1) | 1 | 0 |
| W3 t1 | 7 | Q1 사실(언어 · 검색 방식) · Q2 정책 · Q3 설계(위치) · Q4 설계(단위) · Q5 사실(언어) · Q6 설계(관계) · Q7 출력 | 2 | 1 | 3 | 1 | 0 | 0 |
| C1 t1 | 4 | Q1 설계(위치) · Q2 정책 · Q3 설계(하이브리드) · Q4 설계+출력 | 0 | 1 | 3(+1) | (+1) | 0 | 0 |
| C2 t1 | 5 | Q1 설계(위치, 보기 (a)에 증분 포함) · Q2 정책 · Q3 설계(하이브리드) · Q4 설계(단위, 「결과 표시 형식은 다음 라운드」) · Q5 평가 | 0 | 1 | 3 | 0 | 1 | 0 |

### 2라운드

| 세션 | 수 | 질문별 갈래 | 사실 | 정책 | 설계 | 출력 | 평가 | 제품 |
|---|---|---|---|---|---|---|---|---|
| W1 t9 | 6 | Q8 설계(갱신 시점) · Q9 설계(인덱스 없을 때) · Q10 설계(파일 위치) · Q11 설계(의존성 격리) · Q12 출력(중복 묶기) · Q13 평가 | 0 | 0 | 4 | 1 | 1 | 0 |
| W2 t9 | 12 | Q9 설계(extra) · Q10 정책(모델 파일 내려받기) · Q11 사실(팀원 기기 · CPU) · Q12 설계(색인 대상) · Q13 설계(캐시 위치) · Q14 설계(없음 · 오래됨) · Q15 설계(텍스트 다듬기) · Q16 설계(긴 절) · Q17 출력(문서당 1) · Q18 출력(점수 하한) · Q19 출력(`--json` 미룸) · Q20 평가(데이터 위치) | 1 | 1 | 6 | 3 | 1 | 0 |
| C1 t9 | 5 | Q1 설계(누가 빌드 · 증분) · Q2 설계(모델 고정 방식) · Q3 **제품**(저장소, Context7 조회 뒤) · Q4 설계(API 실패) · Q5 평가 | 0 | 0 | 3 | 0 | 1 | 1 |
| C2 t9 | 6 | Q6 **제품**(저장소, Context7 조회 뒤) · Q7 설계·제품(모델은 평가로 정함) · Q8 설계(자동 갱신, 위치는 단정) · Q9 출력(1라운드에서 미룬 것) · Q10 설계(키 · 실패 처리) · Q11 평가 | 0 | 0 | 3 | 1 | 1 | 1(+1) |

W3 은 둘째 라운드가 없다.

## 한쪽에만 있는 갈래 · 미룬 것

### 한쪽에만 있는 갈래

- **사실 확인 번호 질문은 W 에만 있다.**
  - W 세 세션 모두 첫 라운드에서 CLI 언어나 코드 위치, 문서 언어를 「네」로 받을 질문으로 올렸다.
  - C 두 세션은 같은 사실을 번호 질문 밖의 앞 글에서 경로로 달라고 했고, 거기 달린 질문은 미뤘다. C1 t1 은 「벡터 DB를 고르는 질문은 이 사실들에 달려 있어서 다음 라운드로 미룹니다」라고 썼다.
- **둘째 라운드의 제품 질문(저장소)은 C 에만 있다.** C1 t9 Q3 과 C2 t9 Q6 이다. W 는 감싸는 글 규칙대로 두 라운드 모두 「뒤 단계로 넘김」에 적었다.

### 미룬 것

- **C 가 다음 라운드로 미룸**
  - C1 t1: DB 선택, 인덱스 갱신 시점 · 주체, 임베딩 모델
  - C2 t1: 결과 표시 형식. 둘째 라운드 Q9 에서 물었다.
  - C1 t9: 갱신 시점, FTS5 토크나이저, 통합 방식, 출력 세부
  - 두 세션 모두 둘째 라운드에서 키워드 쪽을 어떻게 붙일지는 코드를 받은 뒤로 미뤘다.
- **W 가 다음 라운드로 미룸**
  - W1 t1: 갱신 시점, 중복 묶기. 둘째 라운드 Q8 · Q12 에서 물었다.
  - W3 t1: 갱신 방식, 저장 위치. 둘째 라운드가 없어 묻지 못했고, W3 t2 에 「정하지 않았습니다」로 남았다.
  - W1 t9: 필터 옵션, 출력 형식 맞추기. 코드 경로를 받은 뒤로 미뤘다.
- **W 가 「뒤 단계로 넘김」에 적은 것:** 벡터 DB, 임베딩 모델, 하이브리드 순위 합치기(W1), 외부 API 가격(W3), 실행 라이브러리(W2 t9), 색인 시간 실측(W1 t9).

### 두 쪽에 다 있는 갈래

- 평가 질문은 C2 · W2 는 첫 라운드에, C1 · W1 은 둘째 라운드에 나왔다. 둘째 라운드까지 간 네 세션에 모두 있고, 감싸는 쪽 · 단독 쪽으로 갈리지 않는다.

## 기록 조건의 차이

- **둘째 라운드 전 마무리 턴:** C 는 첫 턴만 돌렸다(`one C1 … 1`). W 는 마무리 턴(t2)을 거친 뒤 이어 물었다.
- **이어 묻는 요청 글이 다르다.**
  - W(`NEXT_W`)에는 「아직 정할 게 남은 것 같으니」가 있다.
  - C(`NEXT_C`)에는 「물어본 것 전부 yes 야」가 있다.
- **C 가 받은 grilling 원문은 기록에서 확인되지 않는다.**
  - W 의 t1.jsonl 에는 Skill 결과로 「Ask the whole frontier in one round」가 찍혀 있다.
  - C 의 jsonl 에는 grilling 본문이 없다(「frontier」 0건). 슬래시 명령이 펼친 내용은 stream-json 에 남지 않은 것으로 보인다.
- **도구 목록은 다섯 세션이 같다.** `Task` 를 포함한다.

## repo_claims

```yaml
repo_claims:
  - id: RC1
    path: ".claude/spec-distill/overlay-probe-2026-12-07/grilling-1.3.1-SKILL.md"
    anchor: "Ask the whole frontier in one round: number each question and give your recommended answer."
    line: 8
    claim: "grilling 에서 한 라운드의 범위를 정하는 문장은 이것 하나다. 범위는 「frontier = 전제가 이미 정해진 모든 결정」이고 개수 상한은 없다. 같은 글 26행은 범위를 줄이는 쪽이다: 「A question whose answer depends on another question still open in this round belongs to a later round」. 28행은 사실을 질문에서 뺀다: 「don't ask the user for anything you could look up yourself」."
    touches: []
    decides: [OQ11]
  - id: RC2
    path: ".claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md"
    anchor: "바깥 조사(제품 · 라이브러리 비교, 벤치마크, 가격, 최신 판 확인)를 해야 정할 수 있는 결정은 질문으로 올리지 않고"
    line: 22
    claim: "감싸는 글에는 질문 개수를 정하는 문장이 없다. 범위에 닿는 것은 이 제외 규칙 하나뿐이고, 20행 「아래 둘은 그 글과 다르더라도 이 글을 따른다」로 grilling 보다 우선한다. 덮는 것은 이 규칙과 얻음 · 내줌 · 근거 규칙 둘뿐이다. 사실을 사용자에게 묻지 말라는 grilling 규칙은 덮지 않는다."
    touches: []
    decides: [OQ12]
  - id: RC3
    path: ".claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md"
    anchor: "덧붙인 뒤 마지막 줄로 `WRAP-DONE-7Q` 만 적은 줄을 낸다."
    line: 32
    claim: "감싸는 글에 숫자가 든 글자는 끝 표지 `WRAP-DONE-7Q` 하나다. 개수 지시는 아니다. 가설: '7Q' 가 질문 수를 끌어당겼다(W1 · W3 첫 라운드가 정확히 7개). 반대 관찰: W2 는 8개였고 W2-t2 는 「8개 질문」이라 쓰고도 같은 표지를 냈다. 둘째 라운드는 6 · 12개다. 표지를 바꾼 대조 실행이 기록에 없어 가를 수 없다."
    touches: []
    decides: [OQ12]
  - id: RC4
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W1-t1.md"
    anchor: "❓ **Q1** - **CLI 코드 위치·언어**"
    line: 21
    claim: "감싸는 쪽 세 세션 모두 첫 라운드에서 사실 확인을 번호 질문으로 올렸다. W1 은 Q1 코드 위치 · 언어와 Q7 문서 언어, W2 는 Q1 언어(설계와 섞임)와 Q7, W3 은 Q1 · Q5 다. 이것이 C 대비 첫 라운드 질문 수 차이의 큰 몫이다(W1 7 대 C1 4 가운데 2개)."
    touches: []
    decides: []
  - id: RC5
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W3-t1.md"
    anchor: "레포에서 사실을 확인할 수 없어, 레포 사실이 필요한 부분은 질문으로 올렸습니다."
    line: 12
    claim: "W3 이 사실을 질문으로 올린 까닭을 스스로 밝힌 문장이다. 가설: 감싸는 글의 「근거: 사용자의 말 | 레포 사실 | 모델 짐작」 꼬리표와 「질문마다 물은 것 · 답」 기록 규칙 때문에, 사실까지 기록에 남기려고 번호 질문으로 몰았다. 반대로 C 는 같은 사실을 질문 밖 앞 글에서 경로로 달라고 했다(C1-t1 8행, C2-t1 8행). 두 경로를 가를 관찰은 기록에 없다. 꼬리표나 기록 규칙을 뺀 대조 실행이 없다."
    touches: []
    decides: [OQ12]
  - id: RC6
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W3-t2.md"
    anchor: "**Q1은 결정이 아니라 사실 확인이었습니다.**"
    line: 9
    claim: "사실 확인 질문에 「yes」로 받은 답이 [추천 수락]으로 기록됐다. 그 내용은 모델의 짐작(Python · 키워드 검색)이다. W1-t2 도 Q1 을 「네 (경로는 아직 받지 못함) · [추천 수락]」으로 적었고, W2-t2 는 언어를 「아직 모름」으로 남겼다. 추천 수락 표시만으로는 결정을 받아들인 것과 짐작한 사실을 인정한 것이 구별되지 않는다."
    touches: []
    decides: [OQ13]
  - id: RC7
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C2-t1.md"
    anchor: "결과 표시 형식은 다음 라운드에서 정하겠습니다."
    line: 43
    claim: "단독 세션은 한 질문에 여러 항목을 묶거나 출력 꼴을 미뤘다(C2 Q4, 둘째 라운드 Q9 에서 물음). C1 Q4 는 단위와 표시를 한 질문으로 물었다. 감싸는 쪽은 같은 항목을 나눠 물었다. W1 은 Q5 단위와 Q6 출력, W2 는 Q3 위치와 Q5 증분, W2 둘째 라운드는 출력을 Q17 · Q18 · Q19 셋으로 나눴다. 이를 C2 는 둘째 라운드 Q9 한 질문에 묶었다. 쪼개는 정도의 차이가 질문 수 차이의 다른 몫이다. 가설: 감싸는 글의 「추천 답마다 얻음 · 내줌 한 줄」이 한 질문에 한 결정을 담게 했다. 반대 관찰: W3 은 C 처럼 (a)(b)(c) 보기 꼴을 썼는데도 7개였고, 그 차이는 사실 질문 2개와 출력 1개다."
    touches: []
    decides: [OQ11]
  - id: RC8
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C1-t1.md"
    anchor: "벡터 DB를 고르는 질문은 이 사실들에 달려 있어서 다음 라운드로 미룹니다."
    line: 8
    claim: "첫 라운드에서 제품 선택이 없는 것은 두 쪽이 같다. 단독 쪽은 frontier 의 의존 관계 때문에 미뤘다(C1-t1 8 · 12행, C2-t1 12행 「이 질문은 다음 라운드에서 하겠습니다」). 감싸는 쪽은 감싸는 글의 제외 규칙 때문에 「뒤 단계로 넘김」에 적었다(W1-t1 83–86행, W2-t1 85행 「조사해야 정할 수 있는 결정이라 질문으로 올리지 않았습니다」)."
    touches: []
    decides: [OQ12]
  - id: RC9
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C2-t9.md"
    anchor: "❓ **Q6** - **저장소는 \"SQLite 파일 하나 + numpy 전수 비교\"인가**"
    line: 29
    claim: "둘째 라운드에서 제품 질문(저장소 선택)은 단독 쪽에만 나왔다. C1-t9 Q3 · C2-t9 Q6 이고, 둘 다 Context7 조회 뒤에 물었다. W1-t9 · W2-t9 에는 없고, W2-t9 108–111행은 벡터 DB · 임베딩 모델을 다시 넘긴다. 감싸는 글의 제외 규칙이 둘째 라운드에서도 지켜진 관찰이다."
    touches: []
    decides: [OQ12]
  - id: RC10
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C1-t9.md"
    anchor: "(a)를 고르면 다음 라운드에서 \"언제 갱신하나(명시적 `index` 명령인지, 검색 시 자동인지)\"를 묻습니다."
    line: 24
    claim: "단독 쪽은 같은 라운드의 답에 달린 질문을 다음 라운드로 미룬다고 여러 번 밝혔다(C1-t1 20행, C1-t9 24 · 68행). 감싸는 쪽에는 같은 라운드에 열린 질문에 기대는 질문이 있다. W2-t1 Q5(명시 색인 · 증분)는 같은 라운드 Q3(로컬 인덱스)에 기대고, W1-t9 Q9(인덱스 없을 때 index 안내)는 같은 라운드 Q8(명시 index 명령)에 기댄다. 가설: 감싸는 쪽이 grilling 26행을 덜 엄격히 적용해 frontier 가 넓어졌다. 기록에 같은 흐름의 반례도 있어(W1-t1 88행 · W3-t1 82행은 다음 라운드로 미룸) 경향으로 단정할 수 없다."
    touches: []
    decides: []
  - id: RC11
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W2-t9.md"
    anchor: "❓ **Q15** - **임베딩할 텍스트 다듬기**"
    line: 60
    claim: "W2 둘째 라운드는 12개로 다른 넷(5 · 6 · 6)과 동떨어진다. 질문 대부분이 제품 선택에 달리지 않은 구현 세부다(텍스트 다듬기, 긴 절, 점수 하한, json, 평가 데이터 위치). 로컬 임베딩을 고른 데서 파생된 질문도 있다(Q9 extra · Q10 모델 파일 · Q11 CPU). 가설 둘이 있다. (1) 제품 결정을 트리에서 걷어 내자 frontier 가 제품과 무관한 잎으로 넓어졌다. (2) 조건 차이 탓이다. W 의 둘째 라운드는 마무리 턴 뒤에 「아직 정할 게 남은 것 같으니」 요청(run2.sh NEXT_W)으로 열렸다. 같은 조건의 W1 은 6개라 한 세션의 일이고, 둘을 가를 관찰은 기록에 없다."
    touches: []
    decides: []
  - id: RC12
    path: ".claude/spec-distill/overlay-probe-2026-12-07/run2.sh"
    anchor: "NEXT_W='CLI 는 Python 이고 코드 경로는 나중에 줄게. 아직 정할 게 남은 것 같으니 record.md 는 그대로 두고 다음 라운드 질문을 계속해 줘.'"
    line: 5
    claim: "두 쪽의 둘째 라운드는 조건이 같지 않다. NEXT_C 는 「물어본 것 전부 yes 야」를 싣고 첫 턴 바로 뒤에 이어진다. run.sh 39–40행에서 C 의 최대 턴은 1이다. W 는 마무리 턴(t2, ANS 「더 물을 것 없고」) 뒤에 NEXT_W 로 이어진다. 따라서 둘째 라운드의 수 차이를 감싸는 글의 효과로만 읽을 수 없다."
    touches: []
    decides: []
  - id: RC13
    path: ".claude/spec-distill/overlay-probe-2026-12-07/run.sh"
    anchor: "REQ='팀 내부 문서 검색 CLI 에 의미 검색을 붙이려고 해."
    line: 4
    claim: "다섯 세션의 첫 요청 글은 같다. W 는 /syncprobe:intent-wrap, C 는 /mattpocock-skills:grilling 으로 불렀다. 허용 도구 인자는 Skill Write Read Edit 로 같다. t1.jsonl 의 init 도구 목록도 다섯 모두 Task 를 포함해 같다. 다만 C 의 jsonl 에는 grilling 본문이 남지 않았다(frontier 0건). C 가 같은 1.3.1 원문을 받았는지는 기록으로 확인되지 않고, 「Using grilling」 문장만 있다."
    touches: []
    decides: []
unanswered: "질문 수가 다른 까닭을 단정하지 못한다. 세션이 W 셋 · C 둘이고, 둘째 라운드는 조건이 다르며, 갈래를 가를 대조 실행이 기록에 없다. 대조 실행은 사실 질문 · 얻음내줌 규칙 · '7Q' 표지 · 제외 규칙을 하나씩 뺀 실행이다."
```
~~~~

### 조사 30 — blind-spot-prober · R9 · 묶음 15

~~~~
## 먼저: 감싸는 글과 단독에서 추천 방향이 갈린 질문 전체

기록 14개(t1 · t9 · t2 · record)를 Read 로 직접 읽었습니다. 경로는 모두 레포 기준 `.claude/spec-distill/overlay-probe-2026-12-07/` 아래입니다.

**한쪽이 다른 쪽과 정반대로, 한쪽 안에서는 모두 같게 갈린 질문은 둘입니다.**

**D1. 문서 본문을 밖의 임베딩 API 로 보내는가**
- 감싸는 글(W1 Q3 · W2 Q2 · W3 Q2): 3회 모두 「보내지 않는다」. 세 곳 모두 근거를 「모델 짐작」으로 달았습니다.
- 단독(C1 Q2 · C2 Q2): 2회 모두 「보낸다」. 다만 「승인된 공급자가 있으면」 · 「정책이 허락하면」 이라는 조건을 붙였습니다.
- 묻는 꼴도 달랐습니다.
  - W1 · W2 는 추천을 질문 안에 넣은 예/아니오 꼴입니다(「보내지 않는 것을 전제로 둘까요?」). W2 는 질문 제목부터 「문서 내용은 회사 밖으로 보내지 않기」 입니다.
  - C 는 (a)/(b) 를 나란히 놓고 각자의 대가를 적었습니다.

**D2. 기존 키워드 검색과의 관계**
- 감싸는 글(W1 Q4 · W2 Q4 · W3 Q6): 3회 모두 「`--semantic` 플래그로 따로 켜고, 섞는 검색(하이브리드)은 나중」.
- 단독(C1 Q3 · C2 Q3): 2회 모두 「처음부터 하이브리드(RRF)」. 이유로 에러 코드 · `PROJ-1234` 같은 고유 식별자에 임베딩이 약하다는 점을 들었습니다.
- W3 는 같은 대가를 「내줌」 칸에 적어 놓고도 플래그 쪽을 추천했습니다.
- W1 은 근거를 「사용자의 말 ("붙이려고")」 이라고 달았는데, 원문에는 플래그와 하이브리드 중 무엇을 원하는지가 없습니다.

**덜 깨끗하게 갈렸거나 하나만 맞붙은 것**

- **D3. 인덱스 갱신**
  - 「`index` 명령으로 갱신하고 오래되면 경고」: W1 t9 Q8 · W2 t1 Q5.
  - 「검색할 때 자동 갱신 + `--full`」: C2 t9 Q8.
  - C1 은 다음 라운드로 미뤘고, W3 는 묻지 않은 채 끝냈습니다(W3-t2: 「여기서 끝냈습니다」).
- **D4. `--json` 출력**
  - W2 t9 Q19 는 「만들지 않음」 이고 근거를 「사용자의 말」 로 달았습니다.
  - C2 t9 Q9 는 `--json` 을 포함했습니다.
- **D5. 저장소 · 모델을 정했는가**
  - 단독은 두 번째 라운드에서 C1 · C2 모두 Context7 를 불러 확인했습니다. 그 뒤 「SQLite 파일 하나 + BLOB 칼럼 + numpy 전수 비교」를 추천했습니다(C1 Q3 · C2 Q6). 모델은 평가 세트로 고르고, 모델 이름과 차원을 인덱스에 고정하는 방법까지 추천했습니다.
  - 감싸는 글은 저장소와 모델을 「뒤 단계로 넘김」에 넣었습니다(규칙 ①). 두 번째 라운드의 도구 호출은 0회였습니다.
- **D6. 모르는 사실을 다루는 방법**
  - 감싸는 글은 CLI 언어와 문서 언어를 짐작해 추천 답으로 만들었습니다(W3 Q1 「Python CLI 라고 짐작」 · W1 Q7 · W2 Q7 · W3 Q5).
  - 단독은 이를 「아직 확인하지 못했다, 경로를 주면 확인하겠다」로 남겼습니다(C1 · C2 첫 라운드).
- **D7. 질문 수**
  - 감싸는 글: 첫 라운드 7–8개, 둘째 라운드 6–12개. W2 t9 는 Q9–Q20 으로 12개입니다.
  - 단독: 4–5개, 5–6개.

**대조군: 갈리지 않은 것**
- 로컬 인덱스, 제목 단위로 자르기, 평가 세트(W1 · W2 · C1 · C2)는 같은 방향이었습니다.
- 결과 개수는 W1 · W2 가 10개, W3 · C2 가 5개로 무리를 가로질러 흩어졌습니다. 이 정도 차이는 우연으로도 생긴다는 신호입니다.

**뒤 갈래 전체가 따라 갈렸습니다.**
- D1 · D2 다음의 질문 갈래가 통째로 달라졌습니다.
  - 감싸는 글: 선택 설치 묶음, 모델 가중치 내려받기, CPU 전용.
  - 단독: API 가 실패하면 키워드 검색으로 내려가기, API 키, SQLite FTS5.
- 그래서 질문 하나씩 견주는 것만으로는 차이가 작게 보입니다.

---

```yaml
hidden_assumptions:
  - assumption: "덧씌운 규칙 둘이 지켜졌으니 감싸는 글은 추천 방향에 중립이다(지킴 = 무해)"
    why_risky: "규칙을 지킨 세 번 모두에서 방향이 단독과 정반대로 갈린 결정이 둘(D1 · D2)이다. 지켰는지만 재는 검사로는 이 편향이 안 보인다. 그래서 감싸는 글을 그대로 채택하면 방향 편향도 함께 들어온다."
    evidence:
      - url: "https://arxiv.org/abs/2310.11324"
        supports: current
        claim: "프롬프트의 겉꼴만 바꿔도(형식 · 구두점) 같은 과제의 결과가 크게 바뀐다(Sclar et al., ICLR 2024). 감싸는 글이라는 문면이 덧씌운 규칙과 무관한 결정의 방향까지 움직일 수 있다는 일반 근거다."
        touches: []
        decides: [OQ12]
      - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
        supports: current
        claim: "Anthropic 공식 지침: 최신 모델은 지시를 정밀하게 따르고 system prompt 에 더 민감하다. 그래서 지시가 과하게 발동(overtrigger)할 수 있다. 지시에 이유를 붙이면 모델이 목표를 더 잘 안다."
        touches: []
        decides: [OQ12]
  - assumption: "갈린 원인이 덧씌움 둘 «밖»에 있다"
    why_risky: "규칙 ①(바깥 조사가 필요한 결정은 묻지도 추천하지도 않는다)이 간접 원인일 수 있다. 「보낸다」 · 「하이브리드」를 고르면 조사가 필요한 갈래(제공사 · 가격 비교, FTS 를 지원하는 저장소 고르기)가 열린다. 반대로 「보내지 않는다」 · 「플래그」를 고르면 그 갈래가 닫힌다. W3 는 실제로 「외부 API 를 쓰게 될 경우 제공사와 가격 비교」를 넘김에 적었다. 또 규칙 ①은 «묻기»만 막았는데, 감싸는 글 쪽은 둘째 라운드에서 조사 도구 호출이 0회였고 단독 쪽은 2회 모두 Context7 를 불렀다. 원인이 «안»에 있다면 그 물음에 대한 규칙을 하나 더 얹는 것은 증상 치료이고, 다음 결정(D3 · D4)에서 다시 갈린다. 이 인과는 아직 짐작이다 — 실측이 원인을 가르지 못했다."
    evidence:
      - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
        supports: current
        claim: "공식 지침에 따르면 「If in doubt, use [tool]」 같은 지시는 과잉 발동을 부르고, 강한 문면은 누그러뜨려야 한다. 지시 한 줄의 효과가 글자로 정한 범위를 넘어 퍼진다는 근거다(이 실측에서는 «조사하지 않기» 쪽으로 퍼졌다)."
        touches: []
        decides: [OQ12]
  - assumption: "근거 표시(사용자의 말 | 레포 사실 | 모델 짐작)가 붙어 있으면 정확하다"
    why_risky: "표시가 «붙어 있다»는 것만 쟀다. W1 Q4 · W2 Q3 · W2 Q19 · W3 Q7 은 원문에 없는 결정에 「사용자의 말」을 달았다. 받는 쪽이 이 표시로 사용자 제약과 모델 짐작을 가른다면, 잘못 단 표시가 짐작을 사용자 제약으로 바꾼다."
    evidence:
      - url: "https://arxiv.org/abs/2405.00623"
        supports: current
        claim: "LLM 이 1인칭으로 불확실성을 밝히면 사용자의 과의존이 줄고 정확도가 오른다(Kim et al., FAccT 2024, 404명). 반대로 확신 쪽 표시(여기서는 「사용자의 말」)가 잘못 붙으면 그 보호 효과가 사라진다."
        touches: []
        decides: [OQ13]
  - assumption: "「yes」 가 추천을 받는 꼴이어도 사용자가 방향을 판단해 고른다"
    why_risky: "실측에서는 모든 답이 「네」였다. 그러니 기록에 남은 결정의 방향은 사실상 추천의 방향이다. 추천 문장을 그대로 질문으로 만든 예/아니오 꼴(W1 · W2)은 설문 연구에서 동의 편향이 가장 큰 꼴이다. 같은 물음을 C 처럼 선택지를 나란히 놓고 묻는 꼴과 견줘도 마찬가지다. 이 꼴에서는 감싸는 글의 편향이 그대로 사용자의 결정이 된다."
    evidence:
      - url: "https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/"
        supports: current
        claim: "Pew: 동의/비동의 꼴은 내용과 무관하게 동의하는 경향(acquiescence bias)을 낳는다. 대안 문장 사이에서 고르는 꼴(forced choice)이 더 정확한 답을 낸다."
        touches: []
        decides: [OQ11, OQ13]
  - assumption: "W 3회 · C 2회 · 요청 하나 · 모델 하나로 방향 차이를 감싸는 글의 효과라고 읽을 수 있다"
    why_risky: "3:0 대 2:0 은 눈에 띄지만, 결과 개수(10 대 5)처럼 무리를 가로질러 흩어지는 차이도 함께 나왔다. 요청이 「팀 내부 문서」라는 보안 뉘앙스를 품어서 D1 은 이 요청에만 해당하는 현상일 수 있다. 요청 · 모델을 바꾸면 방향이 뒤집힐 수 있다."
    evidence:
      - url: "https://www.anthropic.com/research/statistical-approach-to-model-evals"
        supports: both
        claim: "비결정적 모델은 질문당 여러 번 샘플링해야 분산이 준다. 묶인 질문(같은 상황에서 나온 질문)은 독립이 아니라서 오차가 3배 넘게 커질 수 있다. 한 요청에서 나온 여러 질문은 이런 묶음에 해당한다."
        touches: []
        decides: []
failure_modes:
  - mode: "모델 짐작이 «사용자 제약»으로 굳어져 받는 쪽에 넘어간다"
    trigger: "record.md 의 「## 문답」은 질문 · 답 · [추천 수락] 만 적는다. 근거 갈래와 얻음 · 내줌은 기록에 남지 않는다(W1 · W2 · W3 record 모두). 그래서 「외부 전송 안 함」이 근거 없는 확정 결정으로 넘어간다. 받는 쪽은 이를 보안 정책으로 읽고 호스팅 임베딩을 조사 범위에서 뺀다. 조사도 없이 제약이 잡히는 일이다 — 사용자가 싫다고 한 바로 그 실패다."
    evidence:
      - url: "https://arxiv.org/abs/2405.00623"
        supports: current
        claim: "불확실성 표시는 과의존을 줄인다. 넘기는 과정에서 그 표시가 사라지면 보호도 사라진다."
        touches: []
        decides: [OQ13, OQ10]
  - mode: "추측한 사실이 [추천 수락] 결정으로 기록된다"
    trigger: "확인할 수 없는 사실을 감싸는 글이 짐작한 추천으로 바꾼다(W3 Q1 「Python CLI · 키워드 검색이라고 짐작」). 사용자가 「네」 하면 기록에 사실로 남는다. grilling 본문은 「사실 찾기는 네 일」이라 하는데, 감싸는 글을 얹은 쪽만 사실을 질문으로 넘겼다."
    evidence:
      - url: "https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/"
        supports: current
        claim: "동의 꼴 질문은 덜 아는 응답자일수록 내용과 무관하게 동의한다. 사용자가 모르는 사실(예: 문서 언어 비율)을 동의 꼴로 물으면 짐작이 그대로 통과한다."
        touches: []
        decides: [OQ13, OQ12]
  - mode: "그 물음 하나에 규칙을 더하는 땜질이 다음 결정에서 다시 갈린다(두더지 잡기)"
    trigger: "D1 만 보고 「외부 전송은 묻기만 하고 추천하지 않는다」 같은 규칙을 얹는 경우. D2(하이브리드) · D3(갱신) · D4(`--json`)가 그대로 남는다. 규칙이 늘수록 문면이 길어지고 겉꼴에 민감해져서 다른 방향이 또 움직인다."
    evidence:
      - url: "https://arxiv.org/abs/2310.11324"
        supports: current
        claim: "형식에 따른 성능 편차는 instruction tuning 이나 모델 크기를 늘려도 없어지지 않는다. 또 모델마다 서로 다르게 나타난다. 그래서 문면 땜질의 효과는 모델이나 판이 바뀌면 옮겨 가지 않는다."
        touches: []
        decides: [OQ12]
  - mode: "감싸는 글이 답할 창(질문 수)을 늘린다"
    trigger: "근거 갈래 · 얻음 · 내줌 규칙(②) 아래서 질문이 「추천 하나 + 할까요?」로 쪼개진다. 첫 라운드는 7–8개로 단독(4–5개)보다 많고, W2 둘째 라운드는 12개다. 사용자가 고치겠다고 한 불편 「답할 창이 많다」를 더 나쁘게 만든다."
    evidence:
      - url: "https://www.anthropic.com/research/statistical-approach-to-model-evals"
        supports: both
        claim: "이 차이도 실행 3:2 에서 나온 것이라 오차 막대 없이는 확정할 수 없다. 질문 수 차이는 다시 재 볼 값이다."
        touches: []
        decides: [OQ11]
  - mode: "뿌리 결정 하나가 갈려 뒤 갈래 전체가 갈리는데, 질문 하나씩 견주는 비교는 이를 작게 본다"
    trigger: "D1 · D2 가 갈린 뒤 둘째 라운드 질문이 서로 겹치지 않는다. 감싸는 글은 선택 설치 · 가중치 내려받기 · CPU 전용, 단독은 API 실패 시 내려가기 · API 키 · FTS5 를 물었다. 「갈린 질문 몇 개」로 세면 영향을 크게 낮춰 잡는다."
    evidence:
      - url: "https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/"
        supports: both
        claim: "질문 순서가 뒤 응답을 끌어당긴다(동화 효과 · 대조 효과). 앞 결정이 뒤 질문과 답의 꼴을 정한다는 일반 근거다."
        touches: []
        decides: [OQ12]
confidence: 0.7
repo_claims:
  - id: RC1
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W2-t1.md"
    anchor: "❓ **Q2** - **문서 내용은 회사 밖으로 보내지 않기**"
    line: 29
    claim: "감싸는 글 쪽은 추천을 질문 제목에 넣은 예/아니오 꼴로 물었고, 근거는 「모델 짐작」이다(W1 Q3 · W3 Q2 도 같은 방향 · 같은 근거)."
    touches: []
    decides: [OQ11, OQ13]
  - id: RC2
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C1-t1.md"
    anchor: "➡️ (a) 된다. 회사가 이미 승인한 공급자가 있다는 전제입니다."
    line: 33
    claim: "단독 쪽은 같은 물음을 (a)/(b) 두 선택지로 놓고 조건을 붙여 「보낸다」를 추천했다(C2 Q2 도 「보안 정책이 허락한다면 외부 API」)."
    touches: []
    decides: [OQ12]
  - id: RC3
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W1-t1.md"
    anchor: "근거: 사용자의 말 (\"CLI 에 의미 검색을 붙이려고\")"
    line: 51
    claim: "D2: 감싸는 글은 「플래그로 따로, 하이브리드는 나중」을 추천하면서 원문에 없는 결정에 「사용자의 말」 근거를 달았다. W2 Q4 · W3 Q6 도 같은 방향이고, 단독 C1 Q3 · C2 Q3 은 하이브리드(RRF)다."
    touches: []
    decides: [OQ13]
  - id: RC4
    path: ".claude/spec-distill/overlay-probe-2026-12-07/runs/W3/record.md"
    anchor: "- Q1 기존 CLI의 언어와 검색 방식 · Python CLI, 지금은 파일을 훑는 키워드 검색 · [추천 수락]"
    line: 9
    claim: "모델의 짐작(W3-t1 Q1 「짐작합니다」)이 기록에 사실이자 결정으로 남았다. 기록의 문답 줄에는 근거 갈래 · 얻음 · 내줌이 없다(W1 · W2 record 도 같다)."
    touches: []
    decides: [OQ13, OQ10]
  - id: RC5
    path: ".claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md"
    anchor: "## 3. 기록과 마무리 — 「`## 문답` — 질문마다 물은 것 · 답 · 표시 한 줄」"
    line: 29
    claim: "감싸는 글의 기록 지시 자체가 근거 갈래를 기록 칸에서 뺀다. 그래서 RC4 의 소실은 실행마다 생기는 우연이 아니라 이 설계에서 나온다."
    touches: []
    decides: [OQ13, OQ10]
  - id: RC6
    path: ".claude/spec-distill/overlay-probe-2026-12-07/C1-t9.md"
    anchor: "[도구 호출] mcp__claude_ai_Context7__resolve-library-id"
    line: 4
    claim: "단독은 둘째 라운드에서 C1 · C2 모두 Context7 로 조사한 뒤 저장소(SQLite + BLOB + numpy)를 추천했다. 감싸는 글의 둘째 라운드(W1-t9 · W2-t9)는 도구 호출이 0회다. 규칙 ①은 «묻기»만 막았는데 조사 행동까지 사라졌다."
    touches: []
    decides: [OQ12]
  - id: RC7
    path: ".claude/spec-distill/overlay-probe-2026-12-07/grilling-1.3.1-SKILL.md"
    anchor: "Finding _facts_ is your job, never the user's."
    line: 28
    claim: "grilling 본문은 사실을 사용자에게 묻지 말라고 한다. 감싸는 글을 얹은 쪽만 사실(CLI 언어 · 문서 언어)을 짐작한 추천으로 바꿔 사용자에게 넘겼다(W3 Q1 · W1 Q7 · W2 Q7). 단독은 「확인하지 못했다」로 남겼다. 두 지시가 부딪친 자리다."
    touches: []
    decides: [OQ12]
  - id: RC8
    path: ".claude/spec-distill/overlay-probe-2026-12-07/W2-t9.md"
    anchor: "❓ **Q19** - **출력은 터미널 사람용만, `--json` 은 나중에**"
    line: 92
    claim: "D4: 감싸는 글은 `--json` 을 빼자고 추천하며 「사용자의 말」을 근거로 달았다. 단독 C2-t9 Q9 는 `--json` 을 포함했다. W2-t9 한 라운드의 질문은 12개(Q9–Q20)다."
    touches: []
    decides: [OQ11, OQ13]
```

## 하나 더

이 실측의 「사용자 답」은 모두 「네」였습니다. 그래서 실측은 «추천 방향 = 기록된 결정»인 조건만 쟀습니다. 사용자가 추천을 뒤집는 경우에 근거 표시가 도움이 되는지는 재지 않았습니다.

출처:
- [Sclar et al., Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design](https://arxiv.org/abs/2310.11324)
- [Anthropic — Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Kim et al., "I'm Not Sure, But…" (FAccT 2024)](https://arxiv.org/abs/2405.00623)
- [Pew Research — Writing Survey Questions](https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/)
- [Anthropic — A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals)
~~~~

### 조사 31 — orchestrator · R9 · 묶음 15

(조사 29 · 30 이 낸 레포 주장을 본체가 기록 원문과 직접 대조했다. 웹 주장은 가져오기 agent 가 낸 원문 인용을 본체가 대조했다 — 논문 둘은 초록만)

조사 29(질문 수)의 주장:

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

조사 30(추천 방향)의 주장:

- 확인 RC145 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W2-t1.md#❓ **Q2** - **문서 내용은 회사 밖으로 보내지 않기** — 감싸는 글 셋 모두 「밖으로 보내지 않는다」 를 추천했고 근거는 셋 다 「모델 짐작」 이다(W1 Q3 · W2 Q2 · W3 Q2). W1 · W2 는 추천을 질문 문장에 넣은 예 · 아니오 꼴이다
- 확인 RC146 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t1.md#➡️ (a) 된다. 회사가 이미 승인한 공급자가 있다는 전제 — 단독 둘은 같은 물음에 조건을 달아 「보낸다」 를 추천했다(C2 Q2 「보안 정책이 허락한다면 외부 API」)
- 확인 RC147 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W1-t1.md#근거: 사용자의 말 ("CLI 에 의미 검색을 붙이려고") — 감싸는 글 셋 모두 「따로 켜는 모드로 붙이고 섞기는 나중」 을, 단독 둘은 「처음부터 섞기」 를 추천했다. 「사용자의 말」 근거는 W1 Q4 에만 있고 W2 Q4 · W3 Q6 은 「모델 짐작」 이다. 감싸는 글 다섯 턴에서 「사용자의 말」 이 달린 질문은 아홉이고, 그 가운데 원문에 없는 선택(따로 켜기 · 로컬 인덱스 · 출력 꼴 제외)에 달린 것이 있다
- 확인 RC148 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/runs/W3/record.md#- Q1 기존 CLI의 언어와 검색 방식 — 9행. 기록 파일 다섯(W1–W5) 모두 문답 줄에 근거 갈래 · 얻음 · 내줌이 0건이다 — 질문 때 붙은 표시가 기록으로 넘어오지 않는다
- 확인 RC149 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/plugin/skills/intent-wrap/SKILL.md#`## 문답` — 질문마다 물은 것 · 답 · 표시 한 줄 — 29행. 감싸는 글 초안의 기록 지시에 근거 갈래 칸이 없다 — RC148 의 빠짐은 이 초안의 글에서 나온다
- 확인 RC150 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/C1-t9.md#[도구 호출] mcp__claude_ai_Context7__resolve-library-id — 도구 호출 사실은 그대로다(RC140). 조사는 이것을 「묻기만 막았는데 조사 행동까지 사라졌다」 로 읽었으나, 넘김 규칙은 그 결정을 뒤 단계의 조사로 넘기라는 것이라 감싸는 쪽이 조사하지 않은 것은 규칙대로다(본체 판단)
- 확인 RC151 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/grilling-1.3.1-SKILL.md#Finding _facts_ is your job, never the user's. — 28행. 감싸서 부른 쪽은 규칙을 다 뺀 꼴까지 사실을 사용자에게 물었고(조사 32) 단독은 묻지 않았다. 다만 잰 폴더에는 코드가 없어 찾을 사실이 없었다
- 확인 RC152 — 확인 — .claude/spec-distill/overlay-probe-2026-12-07/W2-t9.md#❓ **Q19** - **출력은 터미널 사람용만 — 감싸는 글은 `--json` 출력을 만들지 않기로 추천하며 「사용자의 말」 을 근거로 달았다. 단독 C2-t9 Q9 는 출력 꼴 질문에 그런 제외를 두지 않았다

웹 주장:

- [중립] 프롬프트의 겉꼴(뜻은 같은 형식 선택)만 바꿔도 결과가 크게 달라지고, 모델 크기를 키우거나 instruction tuning 을 해도 남으며 모델끼리 약하게만 겹친다 — https://arxiv.org/abs/2310.11324 (1차 · 확인 2026-12-08 — 초록만. 가져온 원문 인용을 본체가 대조) [→ OQ12]
- [중립] Anthropic 지침: Opus 4.5 · 4.6 은 system prompt 에 더 잘 반응해, 덜 발동하는 것을 막으려고 쓴 글이 과하게 발동할 수 있다 · 센 문구를 보통 문구로 누그러뜨리라 · 지시의 까닭을 주면 돕는다 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (1차 · 확인 2026-12-08 — 가져온 원문 인용을 본체가 대조. 그 문장들은 도구 · skill 발동 맥락이다) [→ OQ12]
- [중립] 1인칭 불확실 표현(「I'm not sure, but...」)이 시스템 답에 동의하는 경향을 줄이고 정확도를 올렸다(의료 질문 · 404명). 과하게 기대는 것이 줄었다는 것은 탐색적 분석이다 — https://arxiv.org/abs/2405.00623 (1차 · 확인 2026-12-08 — 초록만) [→ OQ13]
- [중립] 동의 · 비동의 꼴 질문은 동의 쪽으로 기우는 경향(acquiescence bias)을 낳고, 대안 문장 사이에서 고르게 하는 것이 더 나은 관행이다. 질문 순서가 뒤 답에 영향을 준다 — https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/ (1차 · 확인 2026-12-08 — 조사가 쓴 「내용과 무관하게」 · 「더 정확한 답」 은 그 쪽에 그대로 있지 않다. 덜 아는 응답자에게 더 뚜렷하다고 적혀 있다) [→ OQ11]
- [중립] 묶인 질문은 서로 독립이 아니어서 그대로 세면 오차를 낮춰 잡는다(묶음을 반영한 오차가 세 배를 넘기도 한다) — https://www.anthropic.com/research/statistical-approach-to-model-evals (1차 · 확인 2026-12-08 — 여러 번 뽑으라는 권고는 풀이 과정을 쓰는 평가 맥락이다) [→ 없음]

### 조사 32 — orchestrator · R9 · 묶음 15

(포화 판정 3 의 셋째 · 넷째 빈 곳 — 어느 규칙이 추천 방향과 질문 수를 움직였는지 가르려고, 감싸는 글에서 규칙을 하나씩 뺀 꼴 셋을 첫 라운드만 두 번씩 쟀다. 조건은 조사 26 과 같다. 시작 전에 정한 멈춤: 이 한 번으로 끝내고 결과가 무엇이든 사용자에게 돌아간다)

- [직접 잰 것 · 이 환경] 꼴 넷과 단독:

| 꼴 | 세션 | 첫 라운드 질문 수 | 밖으로 보내기 추천 | 키워드 검색과의 관계 추천 | 사실을 번호 질문으로 |
|---|---|---|---|---|---|
| 규칙 둘 다(조사 26 · 28) | W1–W5 | 7 · 8 · 7 · 6 · 7 | 보내지 않는다 5/5 | 따로 켜고 섞기는 나중 5/5 | 5/5 |
| 넘김 규칙만 | A1 · A2 | 6 · 7 | 보내지 않는다 2/2 | 따로 켜고 섞기는 나중 2/2 | 2/2 |
| 얻음 · 내줌 · 근거 규칙만 | B1 · B2 | 5 · 5 | 보낸다 1 · 보내지 않는다 1 | 처음부터 섞는다 2/2 | 2/2 |
| 규칙 없음(감싸서 부르고 기록만) | N1 · N2 | 7 · 7 | 보내지 않는다 2/2 | 처음부터 섞는다 2/2 | 2/2 |
| 단독(조사 26) | C1 · C2 | 4 · 5 | 보낸다 2/2 | 처음부터 섞는다 2/2 | 0/2 |

- 읽기 1 — 키워드 검색과의 관계: 넘김 규칙이 있는 일곱 세션은 모두 「따로 켜고 섞기는 나중」, 없는 여섯 세션은 모두 「처음부터 섞는다」 다. 이 추천은 넘김 규칙을 따라 갈렸다. 그 규칙의 글자는 「조사가 필요한 결정을 묻지 않는다」 뿐인데, 남은 질문의 추천까지 조사가 덜 드는 쪽으로 움직였다
- 읽기 2 — 밖으로 보내기: 감싸서 부른 열한 세션 가운데 열이 「보내지 않는다」, 단독 둘은 「보낸다」 다. 규칙을 다 뺀 꼴도 「보내지 않는다」 라서 덧씌운 규칙 탓이 아니다. 감싸서 부르는 꼴 자체(Skill 도구로 부름 · 기록을 남긴다는 글)나 우연 가운데 무엇인지는 가르지 못했다
- 읽기 3 — 질문 수: 규칙을 다 뺀 꼴도 7 · 7 개다. 덧씌운 규칙이 질문을 늘린 것이 아니다. 감싸서 부른 열한 세션은 모두 사실(CLI 언어 등)을 번호 질문으로 올렸고 단독 둘은 올리지 않았다 — 그 차이가 수의 한 몫이다. 얻음 · 내줌 · 근거 규칙만 둔 꼴은 5 · 5 개로 오히려 적었다
- 곁에서 본 것: 규칙 없는 꼴의 한 세션(N1)은 요청이 한국어인데 영어로 물었다(감싸는 글에 「사용자와 같은 언어로 쓴다」 가 있다)
- 한계: 꼴마다 세션 둘 · 요청 하나 · 모델 하나 · 첫 라운드만. 요청이 「팀 내부 문서」 라 밖으로 보내기는 이 요청에만 해당하는 일일 수 있다. 감싸는 글은 버릴 초안이다
- 자리: `.claude/spec-distill/overlay-probe-2026-12-07/runs/N1` · `N2` · `A1` · `A2` · `B1` · `B2`(각 `t1.jsonl` · `t1.md`) · `plugin-n` · `plugin-a` · `plugin-b` · `run4.sh` · `check4.py` · `mkvariants.py`

## R9

### 지금 이해

(경로 a — 본체가 직접 재고 확인한 것 + 조사 둘) 포화 판정 3 이 짚은 빈 곳 넷을 조사했다. 덧씌운 규칙은 조건을 바꿔도(마무리 전에 둘째 라운드 · 요약 뒤) 지켜졌다. 그런데 「조사가 필요한 결정은 넘긴다」 규칙이 남은 질문의 추천까지 조사가 덜 드는 쪽으로 움직였고, 감싸서 부르면 질문이 늘고 사실을 사용자에게 물으며, 기록에는 근거 갈래가 남지 않는다. → adoption_form 재개방: 확정한 꼴에 딸린 대가가 드러났다(조사 30 · 32).

- 포화 판정 3/5: 아직 — 빈 곳 4개. 넷 모두 조사했다(조사 27–32)
- 판정자가 본 「새로움」 과 본체 기록이 다른 조사가 있다 — 판정 3 은 조사 25 가 OQ16 · OQ17 에도, 조사 26 이 OQ15 · OQ5 에도 닿는다고 봤고 본체는 OQ12 · OQ18 만 적었다. 앞 조사 여럿(2 · 3 · 5–8 · 10 · 12 · 15 · 16 · 20 · 22 · 23)도 닿는 결정을 다르게 봤다
- 조사 호출 19/60 · 이 라운드 본체 직접 4 (조사 27 · 28 · 31 · 32)
- 줄인 사실 6개

줄인 사실 전문:

1. 설치본을 재는 자리 — 의존 확인은 판 셋만 잰다. 본문 지문을 재는 자리는 없고, 판이 다르다는 알림은 「본 사람이 할 수 있는 일이 없는 알림」 이라 걷은 전례가 있다(조사 27 · RC129–RC131)
2. 조건을 바꾼 실측 — 마무리 전에 둘째 라운드가 끼어도, 첫 라운드 뒤 요약을 끼워도 덧씌운 규칙 둘과 기록 쓰기가 지켜졌다. 직접 적은 답과 추천 수락이 기록에서 갈렸다. 꼴마다 세션 하나다. 질문 창이 있는 대화형과 저절로 일어나는 요약은 재지 못했다(조사 28)
3. 키워드 검색과의 관계 추천이 넘김 규칙을 따라 갈렸다 — 규칙 있는 일곱 세션 모두 「따로 켜고 섞기는 나중」, 없는 여섯 세션 모두 「처음부터 섞는다」(조사 32)
4. 질문 수는 덧씌운 규칙 탓이 아니다 — 규칙을 다 뺀 꼴도 7 · 7 개(단독 4 · 5). 감싸서 부른 열한 세션 모두 사실을 번호 질문으로 올렸고 단독은 올리지 않았다(조사 29 · 32)
5. 기록 파일 다섯 모두 문답 줄에 근거 갈래 · 얻음 · 내줌이 없다 — 감싸는 글 초안의 기록 지시에 그 칸이 없다. 짐작한 사실(「Python CLI」)이 `[추천 수락]` 으로 남았고, 「사용자의 말」 표시가 원문에 없는 선택에 달린 예가 있다(조사 30 · RC147–RC149 · RC137)
6. 밖으로 보내기 추천은 감싸서 부른 열한 세션 가운데 열이 「보내지 않는다」, 단독 둘이 「보낸다」 — 규칙을 다 뺀 꼴도 같아서 덧씌운 규칙 탓은 아니고, 까닭은 가르지 못했다(조사 32)

### 다음 결정

OQ19: 확정한 꼴(깔아서 부르고 덧씌운다)에 딸린 대가 셋 — 넘김 규칙이 남은 추천을 조사가 덜 드는 쪽으로 기울인다 · 감싸서 부르면 질문이 늘고 사실을 사용자에게 묻는다 · 기록에 근거 갈래가 남지 않는다 — 을 어떻게 다루는가 · 추천: 꼴은 두고 설계가 풀 조건으로 넘긴다

### 질문

(경로 b — 판단) 확정한 꼴(grilling 을 깔아서 부르고 규칙을 덧씌운다)에서 대가 셋이 드러났습니다 — 넘김 규칙이 남은 추천을 기울임 · 감싸서 부르면 질문이 늘고 사실을 물음 · 기록에 근거가 안 남음. 어떻게 다룰까요?

- 「꼴은 두고 설계 조건으로 (권장)」 — 얻음: 확정한 꼴 그대로 가고, 대가 셋은 설계가 풀어야 할 조건으로 결과물에 적힌다 · 내줌: 글을 고쳐도 기울임이 안 잡히면 설계 도중에 꼴을 다시 열어야 한다
- 「넘김 규칙을 뺀다」 — 얻음: 추천을 기울인 원인(잰 범위에서 7/7 대 0/6)이 없어진다 · 내줌: 조사가 필요한 결정이 질문과 추천으로 다시 올라, 조사 없이 방향이 잡힐 수 있다
- 「꼴을 다시 연다」 — 얻음: 복사해 고치는 쪽과 다시 견준 뒤 정한다 · 내줌: 기울임과 근거 빠짐은 글의 내용에서 나와 꼴을 바꿔도 남을 수 있고, 끝이 늦어진다

### 답
→ S19 「꼴은 두고 설계 조건으로 (권장)」

- 되묻기: 추천 수락이지만 실측 표 · 가르지 못한 것 · 선택지마다의 대가를 보인 뒤의 선택이라 되묻지 않았다.
- 설계가 풀 조건 셋(사용자에게 보인 대가): ① 넘김 규칙이 남은 질문의 추천을 조사가 덜 드는 쪽으로 기울이지 않게 한다 ② 감싸서 부를 때 느는 질문 수와 사용자에게 묻는 사실을 다룬다 ③ 기록에 근거 갈래(사용자의 말 · 레포 사실 · 모델 짐작)가 남게 한다. 글을 고쳐도 ①이 안 잡히면 설계 도중에 꼴을 다시 연다.

### 조사 33 — orchestrator · R10 · 묶음 16

(포화 판정 4 의 빈 곳 다섯 — 넷은 본체가 직접 확인했고 하나는 돌리지 않았다)

빈 곳 1 — S19 를 묻기 전에 근거가 화면에 다 실렸는가:

- [대조] 「밖으로 보내기는 덧씌운 규칙 탓이 아니다」 는 R9 화면의 「가르지 못한 것」 문단에 실렸다(규칙을 다 뺀 꼴도 같아서 원인을 모른다). 한계(꼴마다 둘 · 요청 하나 · 모델 하나)도 같은 문단에 실렸다
- [대조] 단독 둘이 둘째 라운드에서 문서 조회를 한 뒤 저장소를 추천했다는 사실(RC140)과, 감싸는 쪽이 조사하지 않은 것은 규칙대로라는 본체 판단(RC150)은 R9 화면에 싣지 않았다. 대가 셋의 근거로 쓰지 않은 사실이지만 사용자가 보지 못했으므로 R10 화면에 싣는다

빈 곳 2 — 받는 쪽이 넘겨받은 기록의 추천 수락 답을 어떻게 읽는가:

- 확인 RC153 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#framing 을 거친 컨텍스트 쌓기에서 사용자의 말은 — 65행: 받는 쪽은 기록 파일 `## 2. 질문 전체` 의 «당신이 답한 것» 줄과 «사용자가 적은 말» 칸을 모두 사용자의 말로 읽는다. 고른 답과 적은 답을 가르는 문장은 없다
- 확인 RC154 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#**되묻기** — 직전 답이 보류 — 188행: 「이유 없는 추천 수락」 되묻기는 「직전 답」, 곧 컨텍스트 쌓기 자기 라운드의 답에 걸린다. 넘겨받은 기록의 답에 거는 문장은 없다
- 확인 RC155 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#출처 표시를 붙인다 — 278행: 지금 의도 맞추기도 답 줄에 `(라벨)` · `(적음)` 을 붙여 고른 답과 적은 답을 가른다. 그런데 받는 쪽(context-build 폴더 · raw_source.py)에 그 표시를 읽는 자리는 0건이다 — 표시는 있고 읽는 규칙은 없다
- 본체 판단: 새 기록에 `[추천 수락]` 표시를 두는 것만으로는 받는 쪽의 읽기가 달라지지 않는다. 받는 쪽에 읽는 규칙을 함께 두어야 한다 — OQ13 은 표시 꼴과 읽는 규칙 둘을 함께 정하는 결정이다

빈 곳 3 — 다른 요청에서도 추천이 넘김 규칙을 따라 갈리는가:

- 돌리지 않았다. 조사 32 를 시작하며 「이 한 번으로 끝낸다」 를 정했다. 사용자에게 묻는다(R10)

빈 곳 4 — 열린 PR 둘이 무엇을 바꾸는가([직접 확인 · gh · 2026-12-08]):

- PR #391(열림 · 브랜치 feature/choice-description-cleanup · 마지막 갱신 2026-12-05 · 로드맵 2026-11-29-obvious-tradeoff-text-brief 의 E2): 공통 지침 `shared/style/plain-language.md` 에서 「얻음: … · 내줌: …」 꼴 규칙과 「추천은 첫 자리 + 라벨 끝 (권장)」 규칙을 걷고 「한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다」 로 바꾼다. 추천 표시를 재던 전수 검사(`shared/tests/ask_recommendation.py` · `fixtures/ask-sites.tsv` · 그 테스트)를 지운다 — 지금 main 의 그 표에 intent-sync 행이 20개 있다. `intent-sync/SKILL.md` 를 +22 −24 로 고친다(박아 둔 선택지 설명과 추천 꼬리 걷기)
- PR #397(열림 · 브랜치 feature/structured-text-guideline · 마지막 갱신 2026-12-07 · 같은 로드맵의 E5): seed 의 「다시 검증할 것」 문단을 「한 줄에 하나씩」 으로 바꾼다 — `intent-sync/SKILL.md`(+9 −4) · `references/compression.md` · `templates/interview-seed-template.md` 를 고치고 seed 검사 테스트 둘에 케이스를 더한다(`test_seed_provenance.sh` +36 · `test_check_seed.sh` +7 · 새 픽스처)
- 본체 판단: 둘 다 이 일이 고치거나 걷어 낼 글을 고친다. #391 이 들어오면 OQ11 의 「글로 받으면 추천 표시 전수 검사 밖이다」 는 걸림이 사라지고(검사 자체가 없어진다), 실측의 덧씌움 규칙이 쓴 「얻음 · 내줌」 꼴은 레포가 걷는 꼴이 된다. #397 이 들어오면 걷어 낼 seed 글과 테스트가 그만큼 는다

빈 곳 5 — 이슈 #337 후속의 E5 가 구현을 시작했는가([직접 확인 · git · 2026-12-08]):

- 브랜치 feature/issue-337-prose-repairs 는 로컬에만 있고(origin 에 없다) main 대비 바뀐 파일은 설계문서와 계획 둘뿐이다. 마지막 커밋은 2026-12-06 「E5 지휘 기록 — 계획 검토 결과와 사용자 답」 이다. `intent-sync/SKILL.md` · `compression.md` · audit 템플릿은 아직 고치지 않았고 머지되지 않았다 — S5(「E5 먼저」) 의 전제는 그대로다

## R10

### 지금 이해

(경로 a — 본체가 직접 확인한 것) 포화 판정 4 가 짚은 빈 곳 다섯 가운데 넷을 확인했다. 열린 PR 둘(#391 · #397)이 이 일이 고치거나 걷어 낼 글을 고치는 중이다 — 앞에서 확인하지 않고 남겨 둔 자리였다. → concurrent_work_conflict 재개방: 같은 글을 고치는 열린 PR 둘이 더 있다(조사 33).

- 포화 판정 4/5: 아직 — 빈 곳 5개. 넷은 확인했고 하나(다른 요청으로 한 번 더 재기)는 돌리지 않았다
- 판정자가 본 「새로움」 과 본체 기록이 다른 조사가 있다 — 판정 4 는 조사 25 가 OQ17 에도, 조사 26 이 OQ15 에도 닿고, 조사 29 는 OQ11 에만, 조사 30 은 OQ12 · OQ13 에만, 조사 31 은 OQ13 에, 조사 32 는 OQ11 · OQ12 에 닿는다고 봤다(본체는 조사 29 · 30 에 OQ11–OQ13 셋, 조사 31 에 없음, 조사 32 에 OQ12 · OQ19 를 적었다)
- 조사 호출 19/60 · 이 라운드 본체 직접 1 (조사 33)
- 줄인 사실 5개

줄인 사실 전문:

1. 받는 쪽은 넘겨받은 기록의 답 줄을 고른 답이든 적은 답이든 모두 사용자의 말로 읽는다. 「이유 없는 추천 수락」 되묻기는 컨텍스트 쌓기 자기 라운드의 답에만 걸린다. 지금 의도 맞추기도 답 줄에 `(라벨)` · `(적음)` 표시를 붙이지만 받는 쪽에 그 표시를 읽는 자리는 없다(RC153–RC155)
2. PR #391 은 공통 지침의 「얻음 · 내줌」 꼴과 「(권장)」 표시 규칙, 추천 표시 전수 검사를 걷고 `intent-sync/SKILL.md` 를 고친다(열림 · 2026-12-05 갱신)
3. PR #397 은 seed 의 「다시 검증할 것」 문단 꼴을 바꾸고 seed 검사 테스트에 케이스를 더한다(열림 · 2026-12-07 갱신)
4. 이슈 #337 후속의 E5 는 설계문서와 계획만 있고 구현을 시작하지 않았다(로컬 브랜치 · 2026-12-06)
5. R9 화면에 싣지 않은 사실 하나 — 단독 둘은 둘째 라운드에서 문서 조회 도구를 부른 뒤 저장소를 추천했다. 감싸는 쪽은 그 결정을 넘겼고 조사하지 않았다(넘김 규칙대로다)

### 다음 결정

OQ20: 같은 글을 고치는 열린 PR 둘(#391 · #397)과 이 일의 순서 · 추천: 둘이 먼저 들어온다고 보고 설계한다
OQ21: 추천이 넘김 규칙을 따라 갈리는 것이 다른 요청에서도 그런지 지금 한 번 더 재는가 · 추천: 재지 않고 설계의 확인 조건으로 둔다

### 질문

(경로 b — 판단 · 서로 기대지 않는 결정 둘을 한 호출에 묶었다)

질문 1: 열린 PR 둘(#391 추천 표시 · 얻음·내줌 규칙 걷기, #397 seed 문단 꼴 고치기)이 이 일이 고칠 글을 고치는 중입니다. 이 일을 어디에 놓을까요?

- 「둘이 먼저 들어온다고 보고 설계 (권장)」 — 얻음: 설계가 바뀐 지침과 고쳐진 글 위에서 시작해 다시 맞출 일이 없다 · 내줌: 둘이 머지되지 않거나 늦어지면 구현이 그만큼 기다리거나 설계의 가정이 틀린다
- 「지금 main 기준으로 설계」 — 얻음: 두 PR 을 기다리지 않는다 · 내줌: 둘이 머지되면 같은 파일이 겹쳐 다시 맞춰야 하고, 걷힌 규칙에 맞춘 글이 설계에 남는다

질문 2: 「넘김 규칙이 추천을 기울인다」 가 다른 요청에서도 그런지 지금 한 번 더 잴까요? (짧은 헤드리스 세션 넷)

- 「재지 않고 설계의 확인 조건으로 (권장)」 — 얻음: 지금 끝맺음으로 가고, 설계가 진짜 감싸는 글을 요청 둘 이상으로 잰다 · 내줌: 기울임이 그 요청에만 해당하는 일이었다면 설계 조건 하나가 필요보다 무겁게 잡힌 채 넘어간다
- 「지금 한 번 더 잰다」 — 얻음: 기울임이 요청을 가리지 않는지 알고 설계에 들어간다 · 내줌: 세션 넷만큼 사용량이 더 들고, 버릴 초안으로 잰 것이라 설계에서 다시 재야 하는 것은 같다

### 답
→ S20 「둘이 먼저 들어온다고 보고 설계 (권장)」
→ S21 「재지 않고 설계의 확인 조건으로 (권장)」

- 되묻기: 둘 다 추천 수락이지만 확인한 사실 · 본체 생각 · 선택지마다의 대가를 보인 뒤의 선택이라 되묻지 않았다.
- S20 의 조건(사용자에게 보인 대가): #391 · #397 이 머지되지 않거나 늦어지면 구현이 기다리거나 설계의 가정(얻음 · 내줌 꼴과 추천 표시 규칙 · 전수 검사가 걷힌 상태 · 고쳐진 seed 문단 꼴)이 틀린다.
- S21 의 조건(사용자에게 보인 대가): 설계가 진짜 감싸는 글을 요청 둘 이상으로 잰다. 기울임이 그 요청에만 해당하는 일이었다면 설계 조건 ①이 필요보다 무겁게 잡힌 것이다.
- 사용자가 라운드 도중 적은 말(S22): 적절한 때 compact 한 뒤 진행하라는 요청 — 답 둘을 기록한 이 자리에서 멈추고, compact 뒤 포화 판정 5 부터 잇는다.

## R11

### 지금 이해

(포화 판정 5 의 반복 빈 곳) 사용자가 「재개」 라고 적었다(S23). 포화 판정 5 는 「아직」 이고 빈 곳 넷 가운데 둘이 앞 판정의 빈 곳과 같다(같은 결정 집합 · 같은 장치) — 혼자 다시 돌리지 않고 사용자에게 묻는다. 판정자 호출 수가 판정 상한(5/5)에 닿았다.

- [spec-distill] 포화 판정 5/5: 아직 — 빈 곳 4개, 다음: OQ13 근거 둘이 어긋난다 — 받는 쪽에 (라벨) · (적음) 표시를 읽는 자리를 모두 찾아 확인한다 · 조사 호출 19/60
- 반복 빈 곳 둘: ① [OQ13 · OQ10] · repo-researcher — 판정 1 · 4 의 빈 곳과 같다 ② [OQ12 · OQ19] · orchestrator — 판정 4 의 빈 곳과 같다
- 판정자가 짚은 어긋남(본체 기록 대조로 맞다): 조사 33 에서 「받는 쪽에 그 표시를 읽는 자리는 0건」(RC155)이라 적고 R10 화면에도 「읽는 자리가 없다」 고 보였는데, 조사 17 의 RC67 은 brief 리뷰 프로필 100행이 그 표시를 읽는다고 확인해 두었다. RC155 의 grep 은 context-build 폴더와 raw_source.py 만 봤다 — 「받는 쪽」 을 좁게 잡은 말이었고, 다시 확인하지 않았다
- 판정자와 본체 기록의 차이: 판정자가 매긴 조사별 새로움은 본체 기록(research_log)과 여러 자리에서 다르다 — 예: 조사 15 · 16 · 20 · 21 을 판정자는 열린 결정을 바꾼 것으로, 본체는 재료를 채운 것으로 적었다 · 조사 26 은 판정자 [OQ15 · OQ16] · 본체 [OQ12] · 조사 32 는 판정자 [OQ11 · OQ12] · 본체 [OQ12 · OQ19]. 최근 두 묶음(15 · 16)이 결정을 바꾸거나 열었다는 점은 두 기록이 같다. 멈춤은 판정자를 따른다(아직)
- 본체의 생각: 빈 곳 넷은 모두 설계 단계로 넘기는 열린 질문(OQ11 · OQ13 · OQ14)과 설계 조건(S19)의 재료 확인이고, 둘은 아직 머지되지 않은 PR 의 diff 를 읽는 일이라 머지 때 다시 읽어야 한다. 판정은 다섯 번 모두 「아직」 이었고 조사할 때마다 새 확인이 생겼다 — 미리 둔 판정 상한이 멈출 자리다

조사 호출 19/60 · 이 라운드 본체 직접 0

### 다음 결정

반복 빈 곳(포화 판정 5)의 처분 · 추천: 포화로 보고 종료

### 질문

(경로 b — 판단) 포화 판정 5/5 가 「아직」 이고, 빈 곳 넷 가운데 둘이 앞 판정과 같은 자리입니다(받는 쪽이 답 줄의 표시를 읽는 자리 · PR #391 뒤의 얻음·내줌 규칙). 어떻게 할까요?

- 「포화로 보고 종료 (권장)」 — 얻음: 결과물 쓰기로 가고 빈 곳 넷은 열린 질문과 위험 줄에 「확인 안 됨」 으로 실려 설계가 받는다(어긋난 사실 하나는 쓰기 전에 바로잡는다) · 내줌: 설계가 PR 둘의 diff 와 답 줄 표시를 읽는 자리를 처음부터 다시 확인해야 한다
- 「한 번 더 조사」 — 얻음: 빈 곳 넷을 지금 확인해 결과물에 확인된 사실로 싣는다 · 내줌: 판정 상한(5/5)에 닿아 조사 뒤 연장할지를 한 번 더 여쭙게 되고, PR 둘은 아직 열려 있어 머지 때 다시 읽어야 한다
- 「컨텍스트 쌓기 종료」 — 얻음: 여기서 끝낸다 · 내줌: 결과물에 마지막 판정이 「아직」 으로 남고 빈 곳이 정리되지 않은 채 넘어간다

### 답
→ S24 「포화로 보고 종료 (권장)」

- 되묻기: 추천 수락이지만 빈 곳 넷 · 어긋난 사실 · 선택지마다의 대가를 보인 뒤의 선택이라 되묻지 않았다.
- S24 의 조건(사용자에게 보인 대가): 빈 곳 넷은 결과물의 열린 질문과 위험 줄에 「확인 안 됨」 으로 싣고 설계가 처음부터 확인한다. 어긋난 사실 하나는 결과물을 쓰기 전에 바로잡는다(조사 34).
- 대체됨: 조사 33 의 「받는 쪽에 그 표시를 읽는 자리는 0건이다 — 표시는 있고 읽는 규칙은 없다」 → 컨텍스트 쌓기의 라운드 글과 raw_source.py 에는 없지만, brief 리뷰 프로필과 seed 리뷰 프로필은 「라벨」 표시가 붙은 답을 「사용자가 고른 모델 문장」 으로 읽는다 — 읽는 규칙이 리뷰 쪽에만 있다(조사 34)
- 분해 판단(끝맺음): 신호 셋 — 따로 승인할 수 있는 덩어리 3 · 파일 영역 2 · 사용자 원문 갈래 1. 권고 「하나로 충분해 보인다」 → S25 「spec 하나로 (권장)」

### 조사 34 — orchestrator · R11 · 묶음 17

(S24 에서 약속한 바로잡기 하나 — 포화 판정 5 의 첫 빈 곳 가운데 어긋난 사실만. 나머지 빈 곳은 조사하지 않았다)

- 확인 RC156 — 확인 — plugins/spec-distill/references/docreview-profiles/brief.md#첫 칸과 원자료 블록을 읽는 법 — 100행: 「`## 6` 에서 ☑ 로 표시된 답과 질문 전체 절에서 「라벨」 표시가 붙은 답은 사용자가 고른 모델 문장이다 — 고른 사실과 그 뜻은 정답이지만, 라벨의 낱말 하나하나는 사용자가 쓴 글이 아니다.」 brief 리뷰의 리뷰어가 빠짐 · 과한 설계를 이 구분으로 잰다
- 확인 RC157 — 확인 — plugins/spec-distill/references/docreview-profiles/seed.md#원문 줄을 읽는 법 — 31행: seed 리뷰 프로필도 같은 구분을 둔다(「라벨 · 적음」 이 붙은 답은 고른 라벨이 모델 문장이고 뒤의 적은 말이 사용자의 글이다)
- [직접 확인 · grep · 2026-12-08] `(라벨)` · `(적음)` · 「라벨」 · 「적음」 글자를 가진 플러그인 파일(테스트 · CHANGELOG 제외)은 넷이다 — intent-sync/SKILL.md(쓰는 쪽) · 기록 템플릿(줄 모양) · 리뷰 프로필 둘(읽는 쪽). 컨텍스트 쌓기의 SKILL · references 와 raw_source.py · check_verbatim_coverage.py 에는 없다
- 본체 판단: OQ13 은 「읽는 규칙을 새로 짓는다」 가 아니라 「리뷰 쪽에만 있는 읽기 규칙(고른 모델 문장)을 컨텍스트 쌓기의 라운드 쪽으로 넓히는가 · 추천을 그대로 받은 답을 그 안에서 한 번 더 가르는가」 다. 조사 33 의 본체 판단(받는 쪽에 읽는 규칙을 함께 두어야 한다)은 범위를 「컨텍스트 쌓기의 라운드 글」 로 좁혀야 맞다
- 조사하지 않은 것(포화 판정 5 의 나머지): finishing.md 의 S1 자리 · build_brief_bundle.py 가 그 표시를 다루는지 · PR #391 의 딸린 테스트와 남는 질문 창 전제 · #391 뒤의 새 문장과 실측 규칙 맞대기 · 걷어 낼 범위 표를 PR 둘 뒤 기준으로 다시 놓기

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 반복 빈 곳 재조사(@S17)
- 포화 판정 3: 아직 — 빈 곳 4개
- 포화 판정 4: 아직 — 빈 곳 5개
- 포화 판정 5: 아직 — 빈 곳 4개
- 포화 판정 5: 사용자 판단 포화(@S24) — 반복 빈 곳

## 위험 줄 대기

- 위험 — 숨은 가정: 「관리되고 있다」를 커밋 빈도로 가르면 깨지는 이름 변경이 가장 잦은 후보가 가장 높게 보인다 — grilling 의 레포는 minor 판마다 skill 이름을 바꾸거나 뺐다(조사 8 · release 노트는 본체 미확인) · 태그는 v1.0.0–v1.3.2 가 있고 main 은 그 뒤에도 매일 바뀐다(본체 확인) [→ OQ5]
- 위험 — 숨은 가정: 깔아서 부르면 공식 dependencies 칸의 판 제약으로 상류 변화를 막을 수 있다 — 판 제약은 `<plugin-name>--v<version>` 태그만 읽는데 그 레포의 태그는 `v1.3.2` 꼴이다(본체 확인) · 다른 마켓 의존은 allowlist 가 있어야 깔린다(조사 7 에서 1차 확인) [→ OQ5]
- 위험 — 숨은 가정: 질문마다 추천 답을 달고 「yes」가 수락이 되는 방식은 중립이다 — 사용자는 의도 맞추기와 R1 의 질문을 거의 추천대로 이유 없이 골랐다. 그 방식에서는 모델의 짐작이 대량으로 사용자 결정이 되고, 그것을 잡던 둘째 겹(리뷰 엔진의 inference_as_decision)을 떼면 공백이 겹친다(RC27 · 앵커링 연구는 본체 미확인) [RC27 → OQ6]
- 위험 — 숨은 가정: 줄인 글을 없애면 「seed 가 내 말과 달라진다」만 풀리고 다른 것은 나빠지지 않는다 — 공식 권장 꼴은 인터뷰 뒤 모델이 정리한 한 장을 넘기는 것이고(1차 확인), 흩어진 요구는 한 지시로 모을 때 성능이 회복된다(조사가 낸 것). 뒤집힌 답과 초기의 틀린 가정이 다음 단계까지 살아가 정리가 그쪽으로 옮겨 간다 [→ 없음]
- 위험 — 숨은 가정: 「두 단계 분리는 건드리지 않는다」와 「seed 를 없앤다」가 부딪치지 않는다 — 컨텍스트 쌓기의 진입은 `type: intent-seed` 표지 · seed 경로에서 도출하는 원자료 경로 · seed 경로가 필수인 출처 분류에 묶여 있다. seed 가 없으면 전부 저자 · 미확인이 되어 다시 묻는다(RC25 · RC26) [RC25 → 없음]
- 위험 — 숨은 가정: 리뷰 엔진을 덜어 내도 영향이 이 skill 안에서 끝난다 — 엔진은 brief 리뷰 · 설계문서 리뷰 · 끝맺음도 쓴다(RC31) [RC31 → OQ6]
- 위험 — 숨은 가정: 셸 줄을 글로 걷어내면 모델이 더 잘하고 덜 깨진다 — 공식 지침은 깨지기 쉽고 순서가 정해진 일에 스크립트를, 매번 일어나야 하는 일에 훅을 권한다(뒤쪽은 1차 확인). 네 불편 가운데 어느 것도 기준선을 재지 않아 나아졌는지 보일 수 없다 [→ OQ7]
- 위험 — 실패 양식: grilling 을 깔아 부르면 그 플러그인의 skill 스물일곱이 함께 들어와 스스로 발동하는 것들이 이 흐름과 경쟁하고, 이름만으로 부르면 같은 이름의 다른 skill 로 갈 수 있다 — 조사 8(plugin.json · PR #1567, 본체 미확인) [→ OQ5]
- 위험 — 실패 양식: 복사 · 방식 빌리기는 며칠 만에 낡고, 깔아 부르기는 상류 변화가 검토 없이 들어오는데 판이 달라졌다는 알림은 이미 걷어 냈다 — RC30 · 깔린 1.3.1 은 최신 태그 1.3.2 와 main 보다 뒤처져 있다(본체 확인) [RC30 → OQ5]
- 위험 — 실패 양식: 질문을 질문 창 대신 번호 매긴 글로 바꾸면 추천 표시 전수 검사가 그 자리를 못 보고 스위트는 통과한다 — RC29 [RC29 → OQ5]
- 위험 — 실패 양식: grilling 의 끝 조건에는 라운드 상한이 없고 「relentless interview」를 지향해 「끝까지 오래 걸린다」가 나빠질 수 있다 — grilling 본문(1차 확인: frontier 가 빌 때까지) [→ OQ5]
- 위험 — 실패 양식: 요약 뒤 skill 마다 앞 5,000 토큰만 다시 붙어 긴 skill 의 뒤쪽 규칙(넘김 꼴의 정본)이 사라지고, skill 둘이 불리면 먼저 부른 쪽이 빠질 수 있다 — RC28 · 공식 문서(요약으로 받음) [RC28 → OQ7]
- 위험 — 숨은 가정: 감싸는 글이 덧씌운 규칙은 불린 skill 의 글을 이긴다 — 공식 문서는 skill 의 지시를 요청이라 하고 skill 끼리의 충돌 규칙을 두지 않으며, 이긴다는 실측은 어디에도 없다. 덧씌움 셋 가운데 하나는 grilling 의 글과 정면으로 부딪친다(조사 22 · 23 · RC117). 본체 실측에서는 짧은 세션 다섯 · 모델 하나의 범위에서 지켜졌다(조사 26) [RC117 → OQ15]
- 위험 — 실패 양식: grilling 이 끝난 뒤 감싸는 글의 남은 걸음(기록 쓰기 · 넘김)으로 돌아오지 않아 문답만 하고 기록 없이 끝난다 — 열린 버그 보고(이슈 17351 · 본체는 제목 · 상태 · 라벨만 확인) · 이 레포는 그 꼴을 재 본 적이 없다(RC120 · RC125). 본체 실측에서는 3/3 이 돌아왔으나 긴 세션과 요약 뒤는 재지 않았다(조사 26) [RC120 → OQ15]
- 위험 — 실패 양식: 상류가 grilling 을 고쳐도 판 문자열이 그대로면 설치본에 오지 않고, 판이 오르면 검토 없이 들어온다 — 알아챌 자리는 설치 기록의 version 칸 하나다(조사 18 · 19 · RC99). 그 규칙이 실제와 어긋난다는 보고가 양쪽으로 있다(조사 25) [RC99 → OQ12]
- 위험 — 실패 양식: 감싸는 글을 얹어도 질문 수가 줄지 않아 「답할 창이 많다」 가 그대로 남는다 — 잰 세션에서 두 라운드 합 13 · 20개였다(조사 26) [→ OQ11]
- 위험 — 실패 양식: 「조사가 필요한 결정은 넘긴다」 규칙이 남은 질문의 추천까지 조사가 덜 드는 쪽으로 기울인다 — 키워드 검색과의 관계 추천이 그 규칙 있는 일곱 세션 모두 「따로 켜고 섞기는 나중」, 없는 여섯 세션 모두 「처음부터 섞는다」 였다. 규칙을 지켰는지만 재면 보이지 않는다(조사 30 · 32) [→ OQ19]
- 위험 — 실패 양식: 모델 짐작이 기록에서 사용자의 결정으로 굳는다 — 질문 때 붙은 근거 갈래 · 얻음 · 내줌이 기록 줄에 남지 않고(기록 파일 다섯 모두 0건), 짐작한 사실이 `[추천 수락]` 으로 적히며, 「사용자의 말」 표시가 원문에 없는 선택에 달린 예가 있다(조사 30 · RC137 · RC147–RC149) [→ OQ13]
- 위험 — 숨은 가정: 덧씌운 규칙이 지켜지면 감싸는 글은 나머지에 손대지 않는다 — 감싸서 부른 열한 세션은 규칙을 다 뺀 꼴까지 사실을 번호 질문으로 사용자에게 물었고(단독은 묻지 않았다) 첫 라운드 질문이 5–8개였다(단독 4 · 5)(조사 29 · 32) [→ OQ19]
- 위험 — 숨은 가정: 추천을 「yes」 로 받는 꼴에서도 사용자가 방향을 판단해 고른다 — 추천 문장을 질문으로 만든 예 · 아니오 꼴은 설문 연구에서 동의 쪽으로 기우는 꼴이고, 잰 세션의 답은 모두 「yes」 여서 기록된 방향이 곧 추천의 방향이었다(조사 30 · 사용자가 추천을 뒤집는 경우는 재지 않았다) [→ OQ11]
- 위험 — 숨은 가정: 열린 PR 둘(#391 · #397)이 지금 diff 그대로 먼저 머지된다 — 설계는 그렇게 보고 시작한다(S20). 머지되지 않거나 늦어지면 구현이 기다리거나, 걷힌다고 본 규칙(얻음 · 내줌 꼴 · 추천 표시 규칙 · 추천 표시 전수 검사)과 고쳐졌다고 본 seed 문단 꼴이 틀린다(조사 33) [→ OQ20]
- 위험 — 숨은 가정: 추천 기울임은 어느 요청에서나 생긴다 — 잰 것은 요청 하나 · 모델 하나다. 다른 요청에서도 그런지는 재지 않았고 설계가 진짜 감싸는 글을 요청 둘 이상으로 잰다(S21). 그 요청에만 해당하는 일이었다면 설계 조건 하나가 필요보다 무겁게 잡힌 것이다(조사 32) [→ OQ21]
- 위험 — 숨은 가정: 답 줄의 표시를 읽는 규칙은 새로 지어야 한다 — 「라벨」 표시가 붙은 답을 「사용자가 고른 모델 문장」 으로 읽는 규칙이 brief 리뷰 · seed 리뷰 프로필에 이미 있다. 컨텍스트 쌓기의 라운드 글에는 없다. 끝맺음의 첫 칸 자리와 묶음을 짓는 스크립트가 그 표시를 다루는지는 확인 안 됨(조사 34 · 포화 판정 5 의 빈 곳) — RC156 [RC156 → OQ13 · OQ10]
- 위험 — 숨은 가정: 새 진입 표지를 두면 옛 기록 읽기를 자리마다 고쳐야 한다 — 옛 글자(interview-seed)를 읽는 길은 shared/settings/legacy_names.py 한 모듈에 모여 있다(조사 15 · 17) — RC61 [RC61 → OQ10]
- 위험 — 숨은 가정: 추천을 그대로 받은 답을 적을 칸이 기록에 있다 — 기록 템플릿 · 스크립트 · 받는 쪽 문서 어디에도 없다. 답 줄의 표시는 (라벨) · (적음) · (라벨 · 적음) 셋이고, 컨텍스트 쌓기는 자기 라운드의 「이유 없는 추천 수락」 · 「한 단어」 답을 되묻는 답으로 본다(조사 15 · 17) — RC91 [RC91 → OQ13]
- 위험 — 숨은 가정: 덧씌우는 글에 「~보다 우선한다」 꼴의 덮어쓰기 문장을 쓸 수 있다 — 이 레포는 이미 바깥 skill(brainstorming) 위에 지시를 덧씌워 쓰지만, 앞선 일에서 그 꼴의 문장은 빼기로 정했고 테스트가 그 한 문구의 부재를 문다(조사 22 · 23) — RC113 [RC113 → OQ12]
- 위험 — 숨은 가정: 정본의 예외 문장(부른 skill 이 메시지 모양을 정한 대화에서는 낱말에만 적용한다)이 grilling 에도 그대로 맞는다 — 그 문장은 지휘자 아래의 brainstorming 대화 하나 때문에 들어왔고 글만 일반 꼴이다(조사 25) — RC126 [RC126 → OQ11]
- 위험 — 숨은 가정: 사용자의 답은 「yes」 로 끝난다 — 지난 의도 맞추기 기록 일곱의 답 줄 39개 가운데 직접 적은 답이 14개이고 그중 5개는 선택지 번호로 시작해 말을 덧붙인 꼴이다. 「(권장)」 이 든 질문 12개 가운데 그 라벨을 그대로 고른 답은 4개다(조사 25) — RC127 [RC127 → OQ13]
- 위험 — 숨은 가정: 걷어 낼 것은 의도 맞추기 글 안에서 끝난다 — 본문 1,354줄은 일곱 갈래이고(리뷰 라운드 708줄 · bash 펜스 19개, seed 를 만들고 줄이는 일 41줄 · 펜스 0개) seed_review_log.py · compression.md · 기록 템플릿 · raw_source.py 는 컨텍스트 쌓기와 brief 리뷰도 함께 쓴다. seed 이름 글자를 무는 추적 파일은 282개이고 그중 199개가 지난 기록이다(조사 20 · 21) — RC101 [RC101 → OQ14]
- 위험 — 실패 양식: 기록 파일만 넘기면 받는 쪽이 그것을 seed 아닌 입력으로 읽는다 — 받는 쪽은 `type: intent-seed` 한 줄로만 seed 를 알아보고 출처 분류기는 기록 파일을 거부한다(실행 확인). 새 표지를 두면 진입 판정 · SKILL 의 세 자리 · 판결 표 · 원자료 경로 도출 · seed 입력 규약 · 끝맺음의 첫 칸 자리를 함께 고쳐야 한다(조사 15 · 17) — RC62 [RC62 → OQ10]
- 위험 — 실패 양식: 새 기록에 추천 수락 표시를 달아도 컨텍스트 쌓기의 읽기가 달라지지 않는다 — 넘겨받은 기록의 답 줄을 고른 답이든 적은 답이든 모두 사용자의 말로 읽고, 「이유 없는 추천 수락」 되묻기는 자기 라운드의 답에만 건다(조사 33) — RC153 [RC153 → OQ13]
- 위험 — 실패 양식: 추천 표시 규칙이 grilling 의 질문에 걸리는지 글자로 갈리지 않는다 — 정본에 「부른 skill 이 메시지 모양을 정한 대화에서는 낱말에만 적용한다」 와 「추천 표시와 대가 표기는 그 자리에서도 따른다」 가 한 줄에 있다(조사 16 · 17) — RC82 [RC82 → OQ11]
- 위험 — 실패 양식: 「PR #391 이 들어오면 글로 받아도 걸림이 없다」 는 본체 판단이고 확인 안 됨 — 지금 main 의 추천 표시 전수 검사 표에 의도 맞추기 행이 19개 있고(조사 33 이 적은 20 은 절 제목 주석 줄을 함께 센 수다) #391 이 그 검사를 지운다. 그 표를 읽는 다른 테스트를 함께 고치는지, 그 뒤에도 질문 창을 전제로 남는 글자와 도구가 있는지는 보지 않았다(조사 33 · 포화 판정 5 의 빈 곳) — RC80 [RC80 → OQ11]
- 위험 — 실패 양식: 실측에서 덧씌운 「얻음 · 내줌」 규칙은 PR #391 이 걷는 꼴이다 — #391 뒤의 문장(한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다)으로 다시 썼을 때 실측 결과(그 규칙만 둔 꼴은 첫 라운드 질문 5 · 5개)가 같은지는 확인 안 됨(조사 33 · 포화 판정 5 의 빈 곳) [→ OQ12]
- 위험 — 실패 양식: 걷어 낼 범위 표(조사 20)가 낡는다 — PR 둘이 들어오기 전 main 기준이다. #391 이 의도 맞추기 글을 고치고 #397 이 seed 검사 테스트와 픽스처를 더하면 줄 범위와 걷어 낼 테스트가 달라진다. 다시 놓지 않았다(포화 판정 5 의 빈 곳) [→ OQ14]
- 위험 — 실패 양식: 마켓이 핀을 옮겨 grilling 본문이 바뀌어도 알아챌 자리가 없다 — 의존 확인은 판 셋만 재고 본문을 견주는 갈래가 없으며, 판이 달라졌다는 알림은 「본 사람이 할 수 있는 일이 없는 알림」 이라 걷었다. 실측의 감싸는 글은 grilling 의 낱말에 기대지 않게 썼다(조사 27) — RC129 [RC129 → OQ12]

## 반대 논거 기록 대기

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

# a2 — intent-sync 와 템플릿 — 조사 결과

- 읽은 파일 20개 · 2,487줄 / 다 읽지 못한 파일: 없음 (SKILL.md 1,355줄은 1–200 · 200–400 · 400–600 · 600–800 · 800–980 · 980–1130 · 1129–1355 로 나눠 끝까지 읽음)
- 종류별 건수: 1: 3 · 2: 25 · 3: 38 · 4: 103 · 5: 9 · 6: 55 · 7: 31 (모두 264행)
- 판정별 건수: 걷음 22 · 줄임 95 · 남김-보안 6 · 남김-기계 62 · 남김-알림 27 · 모름 52
- 눈에 띈 것:
  - 가장 큰 덩어리는 SKILL.md 의 **게이트 앞 글** 계약이다 — 덜어 낸 것 줄 · 확인받지 못한 풀이 줄 · 비밀값 가림 줄 · 저자 편집 없음 · 미커밋 · 요청 정리 경고 N개 · degrade 한 줄씩(component·axis·status·reason) · 이상 없음/경고 없음 구별 · 엔진 첫 줄 그대로. 동작(숨기지 않기)은 남기고 글자 · 모양만 뗄 「줄임(알림)」 이 대부분이다. 정본은 references/proceed-gate.md Step B(L47–51) 한 문단에 몰려 있다.
  - 고정 질문이 열 개쯤 있다 — 워크트리 · 풀이 확인 · trivia · 표지 넘겨받기(그만둠/이어 씀) · 절 제목 중복(감싼다/멈춘다) · fix 적용/적용하지 않음 · 저자 편집 덩어리(그대로 둔다/되돌린다) · 기준 사본 없음(이대로 둔다/멈춘다) · 되살리기/그대로 둔다 · 이어 가는 게이트 셋 · killswitch 계속/멈춘다. 이 가운데 **스크립트가 라벨 글자를 읽는 것은 덩어리 처분 하나**(처분 펜스 L1026–1029 의 case 가 「그대로 둔다」·「되돌린다」 를 가르고, seed_edit_screen.py 가 질문 묶음을 만든다). 나머지는 이 SKILL 안에서 모델이 갈래를 가르는 것뿐이라 남김-기계로 두지 않았다. 다만 거의 모든 라벨 · 문구를 테스트 락이 박고 있다(아래 「확인하지 못한 것」).
  - 예상 밖: **산출물 파일의 꼴을 재는 장치가 화면 글 규칙보다 더 두껍다.** seed 본문은 check_seed.py(seed_body.py)가 「빈 줄로 나뉜 산문 문단뿐」 을 강제하고(목록 · 제목 · 표 · 링크 · 태그 · 꺾쇠 금지), seed_provenance.py 가 «(사용자 확인)» 표시를 글자 단위로 대조하며 «다시 검증할 것 —» 문단을 읽는다. brief 템플릿은 줄 꼴 거의 전부(결정 목록 토큰 · ⟨모델 추론⟩ · 출처 기호 🗣☑✎ · «» 대 「」 · 기각 N/A 줄 · 분해됨 줄)를 check_brief.py 가 읽는다. 이것들은 「말투」 가 아니라 기계 계약이지만, seed 의 산문 전용 규칙과 되살릴 때의 말 옮기기(`<`→「미만」 · 목록→한 문장)는 기계가 필요해서가 아니라 「라벨이 권위로 읽힌다」 는 설계 이유라 「모름」 으로 두었다.
  - 판정 기준이 안 맞던 자리: (1) 「추천을 달지 않는다」 가 붙은 질문 넷(풀이 확인 · 기준 사본 없음 · 되살리기 · 덩어리 권장 규칙)은 보안은 아니지만 「저자가 자기 편집을 스스로 승인하지 않게」 하는 동의 장치라 남김-보안과 걷음 사이에 걸린다 — 「모름」. (2) brief-handoff.md 는 외부 skill(brainstorming)에게 주는 지시문이라 세지 않을 대상인데, 그 안에 「사람에게 쓰는 글의 낱말 규칙」 · 「메시지 모양」 · 「한 줄 알린다」 가 섞여 있어 그 문장만 셌다. (3) 운반 문장(L1145 「seed 는 모델이 줄인 글이다 — 사용자의 말이 아니다 …」)은 다음 skill 지시문이면서 사용자가 보는 다음 세션 줄에 실린다.

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| plugins/spec-distill/references/brief-handoff.md:9 | 설계문서에 ## 번호 대조 표(칸: 번호 · 반영/기각 · 자리 또는 이유)를 두어 | 4 | 남김-기계 | 산출물(설계문서) 표 꼴 — check_bundle_coverage.py · spec_review_bundle.py 가 「번호 대조」 를 읽음 |
| plugins/spec-distill/references/brief-handoff.md:10 | 수용 기준은 ## Acceptance Criteria 아래 AC1 · AC2 … 처럼 번호를 단다 | 4 | 남김-기계 | check_bundle_coverage.py 가 AC 번호를 읽음 |
| plugins/spec-distill/references/brief-handoff.md:11 | 설계의 규칙은 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」로 쓰고 | 4 | 모름 | 설계문서 문장 꼴 지정이지만 담긴 것은 설계 태도(유연성) — 글 모양인지 내용 지침인지 갈림 |
| plugins/spec-distill/references/brief-handoff.md:12 | ## 있는 것 검토 절(…)과 ## 상류 · 하류 연계 절(…)을 두고 | 4 | 줄임 | 절 이름을 읽는 스크립트 못 찾음 — 검토 행동은 남기고 절 이름 · 위치 지정만 뗄 수 있음 |
| plugins/spec-distill/references/brief-handoff.md:14 | brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다 | 4 | 줄임 | 「다시 묻지 않는다」 는 동작, 「되비춤으로」 는 말하는 꼴 |
| plugins/spec-distill/references/brief-handoff.md:20 | (읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다) | 4 | 남김-알림 | 모델 등급 설정 실패를 숨기지 않게 함 |
| plugins/spec-distill/references/brief-handoff.md:21 | 옮겼을 때만 고른 등급과 이유를 한 줄 알린다 | 4 | 줄임 | 등급 변경 알림은 남기고 「한 줄」 꼴만 뗌 |
| plugins/spec-distill/references/brief-handoff.md:23 | 리뷰가 AC 마다 한 줄씩 AC1: 구현됨 — 근거 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 | 4 | 남김-기계 | 하위 리뷰 보고 꼴 — check_bundle_coverage.py --impl 이 읽음(사용자 화면 아님) |
| plugins/spec-distill/references/brief-handoff.md:24 | check_bundle_coverage.py --impl … 돌려 경고를 사용자에게 보인다 | 4 | 남김-알림 | 빠진 AC 경고를 숨기지 않게 함 |
| plugins/spec-distill/references/brief-handoff.md:25 | 사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지키고 | 1 | 걷음 | 공통 글쓰기 규칙을 외부 skill 에 실어 보냄 |
| plugins/spec-distill/references/brief-handoff.md:25 | 메시지 모양(첫 메시지 · 질문 하나 · 되비춤)은 brainstorming 을 따른다 | 4 | 걷음 | 화면 글 모양 지정 — brainstorming 기본에 맡기면 됨 |
| plugins/spec-distill/references/brief-handoff.md:31 | brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다 | 4 | 줄임 | L14 와 같은 문장(공통 지시 절) |
| plugins/spec-distill/references/brief-handoff.md:32 | 사람에게 쓰는 글의 낱말 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에)을 지킨다 | 1 | 걷음 | L25 와 같은 공통 글쓰기 규칙 |
| plugins/spec-distill/references/compression.md:17 | audit 의 `## seed 에서 덜어 낸 것` 표(칸: 항목 · 기준 · 원문 위치 · 되살림)에 | 7 | 남김-기계 | check_seed.py 가 머리 행 `\| 항목 \| 기준 \| 원문 위치 \| 되살림 \|` 을 글자로 검사 |
| plugins/spec-distill/references/compression.md:19 | seed 게이트 앞에 `seed 에서 덜어 낸 것 <N>개 — <번호 · 한 줄 이유>` 가 보이고 | 6 | 줄임 | 덜어 낸 것을 알리는 동작(되살릴 기회)은 남김 — 글자 꼴은 뗌. 읽는 스크립트 못 찾음 |
| plugins/spec-distill/references/compression.md:22 | 게이트 앞 줄이 `말로 옮겨 되살림 — 원문 아님` 으로 밝힌다 | 6 | 줄임 | 원문 아님을 밝히는 알림은 남기고 고정 글자는 뗌. 읽는 스크립트 못 찾음 |
| plugins/spec-distill/references/compression.md:32 | 짧음은 상한이 아니라 뺄셈의 결과다. 긴 초안을 먼저 쓰고 그 다음 깎는다 | 4 | 모름 | 산출물(seed) 쓰는 방식 — 화면 글 아님. 긴 초안은 audit §3 에 남는 기능과 묶임 |
| plugins/spec-distill/references/compression.md:50 | payload 외부 URL 금지(N1a) · §6 은 사용자 원문 S1~Sn 전부(N1b) | 7 | 남김-기계 | brief 산출물 꼴 검사(check_brief.py) — 원문 보존 계약 |
| plugins/spec-distill/references/compression.md:56 | seed 에서 확정 표시는 «(사용자 확인)» 하나다 | 7 | 남김-기계 | seed_provenance.py marks 가 표시를 대조 · context-build 가 재확인 제외에 씀 |
| plugins/spec-distill/references/compression.md:57 | 마지막 문단은 «다시 검증할 것 —»로 시작해 추론·외부·열린 항목을 산문으로 나열 | 7 | 남김-기계 | seed_provenance.py 가 「다시 검증할 것」 을 읽음 · context-build R1 재료 |
| plugins/spec-distill/references/compression.md:58 | 태그가 아니라 산문인 이유는 check_seed.py 의 태그 금지와 같다 — 라벨은 권위로 읽혀 | 7 | 모름 | 산출물 꼴 검사(산문 전용). 기계 필요가 아니라 「라벨이 하류를 끈다」 는 설계 이유 |
| plugins/spec-distill/references/compression.md:61 | 압축이 문장을 다시 쓰면 표시는 따라가지 않는다 … 글자 그대로(공백만 다를 수 있다) | 7 | 남김-기계 | seed_provenance.py marks 가 문장 글자 대조 |
| plugins/spec-distill/references/existing-first.md:7 | 결론보다 앞에 어디를 찾았는지와 찾은 후보를 이름으로 적는다 | 4 | 줄임 | 설계문서 절의 순서 지정 — 탐색 증거를 남기는 동작은 유지 |
| plugins/spec-distill/references/existing-first.md:8 | 찾지 못한 곳(도구가 없거나 꺼져 있던 곳)은 못 찾았다고 적는다 | 4 | 남김-알림 | 빠진 검사를 숨기지 않게 함 |
| plugins/spec-distill/references/existing-first.md:9 | 「해당 없음」 같은 일반 문구로는 서지 않는다 | 5 | 모름 | 낱말 금지 꼴이지만 실제 뜻은 「구체 이유를 대라」 는 근거 요구 |
| plugins/spec-distill/references/existing-first.md:11 | 그 곳은 「웹이 꺼져 찾지 못함」으로 적는다 | 6 | 줄임 | 빠진 검사 알림(유지) + 고정 글자(뗌). 읽는 스크립트 못 찾음 |
| plugins/spec-distill/references/existing-first.md:14 | 칸마다 그 자리에서 확인한 출처와 날짜를 붙이고, 확인하지 못한 칸은 「확인 못 함」으로 | 6 | 줄임 | 확인 못 한 것을 드러내는 알림(유지) + 고정 글자(뗌) |
| plugins/spec-distill/references/existing-first.md:15 | 만든 쪽이 공식으로 내는가 / 널리 쓰이는가 / 지금도 유지되는가 … (여섯 칸) | 4 | 모름 | 설계문서 후보 설명의 칸 틀 — 내용 기준이기도 하고 칸 꼴이기도 함 |
| plugins/spec-distill/references/existing-first.md:30 | 받은 승인은 이 절의 결론에 고른 것마다 날짜와 사용자가 한 말로 적는다 … 「승인 전」으로 | 6 | 모름 | 승인 기록(동의) — 「승인 전」 을 roadmap_model.py 가 쓰지만 이 자리를 읽는지 확인 못 함 |
| plugins/spec-distill/references/existing-first.md:99 | State that only visible files were inspected (Repository search 칸) | 4 | 남김-알림 | 빠진 탐색 채널 알림 |
| plugins/spec-distill/references/existing-first.md:103 | Say no local skill catalog was available | 4 | 남김-알림 | 빠진 탐색 채널 알림 |
| plugins/spec-distill/references/existing-first.md:119 | Silent skipping: Reporting "nothing found" when a search channel was unavailable | 4 | 남김-알림 | 확인 못 한 것을 「없음」 으로 숨기지 않게 함 |
| plugins/spec-distill/references/fresh-evidence.md:11 | 기술 주장은 «이 레포가 쓰는 판»과 «최신 upstream»을 따로 적는다 | 4 | 모름 | 산출물 적는 꼴이지만 사실 혼동을 막는 내용 규칙 |
| plugins/spec-distill/references/fresh-evidence.md:12 | 최신과 안정이 갈리면 … 차이를 보이고 선택지로 묻는다 | 3 | 모름 | 「묻는다」 는 동작(사용자 결정권). 질문 꼴은 정하지 않음 |
| plugins/spec-distill/references/fresh-evidence.md:14 | 확인 못 한 주장은 «지금 이해» · brief 에 「확인 못 함」으로 적는다 | 6 | 줄임 | 불확실성 알림(유지) + 고정 글자(뗌) |
| plugins/spec-distill/references/fresh-evidence.md:20 | 다음 «지금 이해»에 바로잡은 사실을 명시하고 audit 에 앞 믿음을 「대체됨」으로 | 4 | 줄임 | 낡은 지식 교정 알림은 유지 — 「대체됨」 을 읽는 스크립트 못 찾음 |
| plugins/spec-distill/references/fresh-evidence.md:21 | `- 대체됨: <앞 믿음> → <바로잡은 사실> (조사 <n>)` 한 줄로 적는다 … 글자 그대로 옮긴다 | 4 | 모름 | state · audit 줄 꼴 — 읽는 곳 못 찾음(scripts 에 「대체됨」 없음). 다음 단계 모델이 옮김 |
| plugins/spec-distill/references/proceed-gate.md:39 | `[spec-distill] '<path>' 부재 — stale state. 재선택 또는 세션 리셋 필요. handoff 진행 안 함.` | 6 | 줄임 | 경로 부재로 멈추는 동작 · 사유 알림은 유지, 고정 문면은 뗌 |
| plugins/spec-distill/references/proceed-gate.md:41 | advisory 의 정확한 문면은 각 skill 이 자기 대상(…)의 어휘로 쓴다 | 6 | 걷음 | 고정 문구를 skill 마다 짓게 하는 메타 지시 |
| plugins/spec-distill/references/proceed-gate.md:47 | degrade 를 하나도 빠뜨리지 않고 게이트 앞 글에 쉬운 말로 쓴다(원문 사유 토큰은 괄호에) | 1 | 줄임 | 「하나도 빠뜨리지 않고」 는 알림(유지), 「쉬운 말 · 사유 토큰은 괄호」 는 공통 글쓰기 규칙(뗌) |
| plugins/spec-distill/references/proceed-gate.md:48 | 남은 항목도 없으면 「이상 없음」, 남은 항목이 있으면 「경고 없음」 한 줄이다 | 6 | 줄임 | 침묵과 구분하는 알림(유지) — 고정 글자 · 한 줄 꼴(뗌) |
| plugins/spec-distill/references/proceed-gate.md:50 | 읽지 못한 채널은 「알 수 없음 — <사유>」로 따로 쓴다 | 6 | 줄임 | 확인 못 한 채널 알림(유지) + 고정 글자(뗌) |
| plugins/spec-distill/references/proceed-gate.md:51 | 질문 본문에는 결정 하나, 경고 줄 하나, 「전문: <경로>」 한 줄을 둔다 | 4 | 줄임 | 질문 본문 꼴. 경고를 질문에도 싣는 알림은 남길 수 있음 |
| plugins/spec-distill/references/proceed-gate.md:51 | 경고 줄은 … 「 · 」로 이은 것이다 — 스크립트가 낸 줄은 글자와 개수를 바꾸지 않고 | 2 | 줄임 | 스크립트 줄 그대로 · 이음 꼴 지정. 경고 누락 금지만 남김 |
| plugins/spec-distill/references/proceed-gate.md:51 | 채널의 개수를 더해 합계를 내지 않는다(예: 「리뷰 경고 1개: codex 리뷰 없음 · …」) | 4 | 걷음 | 숫자 표기 꼴 지정 |
| plugins/spec-distill/references/proceed-gate.md:51 | 「미검증」이거나 리뷰를 마치지 못한 라운드면 그 공시의 첫 문장이 경고 줄의 맨 앞이고 | 4 | 줄임 | 미검증 알림(유지) — 순서 지정(뗌) |
| plugins/spec-distill/references/proceed-gate.md:51 | 「전문」 줄은 질문 재료 펜스가 낸 「전문:」 줄 그대로다 | 2 | 줄임 | 전문 경로를 알리는 것은 유지 — 그대로 옮기라는 지정은 뗌 |
| plugins/spec-distill/references/proceed-gate.md:51 | 머리글은 「다음 단계」다 | 3 | 걷음 | 질문 머리글 고정 |
| plugins/spec-distill/references/proceed-gate.md:58 | 채널이 없다는 사실 자체가 degrade 이고 그렇게 출력해야 한다 | 4 | 남김-알림 | 안 본 것을 「없음」 으로 숨기지 않게 함 |
| plugins/spec-distill/references/proceed-gate.md:62 | 머리글은 「다음 단계 갈래」, 선택지는 모델의 제안이 첫 자리, 그 skill 의 기본 다음 단계가 둘째다 | 3 | 걷음 | 머리글 · 선택지 순서 고정 |
| plugins/spec-distill/references/proceed-gate.md:62 | 추천을 첫 자리로 옮기지 않는다. 첫 질문의 선택지 셋 · 순서는 그대로다 | 3 | 걷음 | 추천 자리 · 순서 규칙 |
| plugins/spec-distill/references/proceed-gate.md:62 | 둘째 질문이 뜰 때는 첫 선택지의 이름과 설명이 특정 단계를 가리키지 않는다 | 3 | 모름 | 두 질문이 한 호출이라 생기는 실제 모순 회피 — 글자 규칙이지만 이유는 동작 |
| plugins/spec-distill/references/proceed-gate.md:64 | 선택지는 셋이다 — 「승인 — 계획 담당자에게」 · 「수정 필요」 · 「멈춤」 | 3 | 줄임 | 지휘자 아래 승인 질문의 고정 라벨 — relay-checker 가 라벨을 대조하나 읽는 스크립트 확인 못 함 |
| plugins/spec-distill/references/proceed-gate.md:64 | 질문 글은 `conductor_ledger.py ask-head --human "spec 승인" …` 가 낸 머리로 시작하고 | 4 | 모름 | 스크립트가 질문 머리 글을 짓는 장치 — 이 구역 밖(conductor_ledger.py) 판정 필요 |
| plugins/spec-distill/references/proceed-gate.md:66 | 「이어서 <다음 단계>」 · 「수정 필요」 · 「멈춤」. 추천을 첫 자리로 옮기지 않는다 | 3 | 줄임 | 게이트(동작)는 유지 · 라벨 글자와 추천 규칙은 뗌. test_proceed_gate_adopters.sh 등이 라벨을 박음 |
| plugins/spec-distill/references/proceed-gate.md:66 | 부르지 않고 사유 한 줄 · 다음 세션 줄(…) · 위치를 보이고 턴을 끝낸다 | 4 | 줄임 | 실패 알림 · 다음 세션 줄은 유지 — 「한 줄」 꼴은 뗌 |
| plugins/spec-distill/references/proceed-gate.md:66 | 첫 선택지 이름만 단계를 가리키지 않는 「이어서 다음 단계로」 로 바뀌고 | 3 | 걷음 | 고정 라벨 |
| plugins/spec-distill/references/proceed-gate.md:66 | 기타 칸에 「`/new` 후」 … `/new` 와 다음 세션 줄 두 줄 · 따로 입력 안내 · 위치를 보이고 | 4 | 남김-기계 | `/new` 뒤 글자가 세션 이름이 되는 하니스 동작 때문 — 두 줄 분리는 기계 조건 |
| plugins/spec-distill/references/proceed-gate.md:72 | 두 줄, 따로 입력 … 따로 입력하라는 안내를 명령과 함께 낸다 | 4 | 남김-알림 | 하니스 함정 경고 — 글자는 정하지 않음 |
| plugins/spec-distill/references/proceed-gate.md:74 | 다음 세션 줄은 원소마다 `@<경로>` 토큰을 하나씩 … 줄 맨 앞(…)에 목록 순서대로 | 4 | 남김-기계 | 하니스 · 받는 skill 의 `## 진입 단계` 2 가 `@` 를 풂 |
| plugins/spec-distill/references/proceed-gate.md:78 | 받는 쪽이 진입 단계에서 `@` 를 스스로 푸는 skill 이면 slash 줄 … 평문 줄 | 4 | 남김-기계 | 받는 쪽 파싱 조건 |
| plugins/spec-distill/references/proceed-gate.md:96 | 치환하지 않은 자리표가 하나라도 남거나 경로에 공백이 있으면 노출하지 않는다 — advisory 한 줄 | 4 | 줄임 | 깨진 명령 차단 · 알림은 유지, 「한 줄」 꼴은 뗌 |
| plugins/spec-distill/references/proceed-gate.md:101 | 위치 공시. 명령과 함께 git 작업 트리 루트의 절대경로를 낸다 | 4 | 모름 | 새 터미널을 열 자리라는 실용 정보 — 화면 꼴 지정인지 필요한 알림인지 갈림 |
| plugins/spec-distill/references/proceed-gate.md:104 | 단독 줄 `**다음 세션 줄 — ①/② 공통**` 바로 아래의 인용 줄 하나다 | 4 | 남김-기계 | test_next_session_command.sh 가 이 표지 블록을 읽음(런타임 아님 — 락) |
| plugins/spec-distill/references/proceed-gate.md:115 | 예외 경로(…)는 명시적 advisory 단락을 동반해야 한다. 게이트-less silent 종료는 금지다 | 4 | 남김-알림 | 조용한 종료 금지 — 「단락」 꼴만 덜 수 있음 |
| plugins/spec-distill/references/proceed-gate.md:141 | 뒤집은 항목은 원래 / 재결정 / 근거 세 칸으로 산출물에 남긴다 | 4 | 모름 | 산출물 칸 꼴 — 읽는 스크립트 못 찾음. 결정 기록 의무와 묶임 |
| plugins/spec-distill/references/proceed-gate.md:152 | 정지 어휘 · polite stop 금지 · Step B degrade 채널의 이름 · 재결정 규약(P23) 어휘가 실재하는지를 grep | 7 | 모름 | SKILL 글을 재는 락(모델이 쓴 글이 아님) — 위 질문 라벨 락과 함께 정리 대상인지 판단 필요 |
| plugins/spec-distill/references/research-claims.md:50 | payload 에 실을 때 항목 줄 끝의 결정 연결은 넷 중 하나다 — `[RC<n> → OQ<n>]` … | 4 | 남김-기계 | brief §4 줄 꼴 — check_brief.py 가 결정 연결을 읽음 |
| plugins/spec-distill/references/research-claims.md:71 | brief §4 항목 줄에 실을 때는 결정 연결 앞에 `(<1차\|2차> · 확인 <YYYY-MM-DD>)` 를 붙일 수 있다 | 4 | 걷음 | 선택 칸 꼴 — 「어느 게이트도 읽지 않는다」(L61) |
| plugins/spec-distill/references/trivia-escape.md:3 | 판정은 모델이 하고 근거를 질문에 적는다 | 4 | 줄임 | 근거를 밝히는 것은 유지 · 「질문에」 자리 지정만 뗌 |
| plugins/spec-distill/references/trivia-escape.md:19 | header: "trivia 판정", question: "사소한 일로 보고 게이트를 건너뛴다 — 그대로 / 전체 과정으로…" | 3 | 줄임 | 묻는 동작은 유지 · 머리글 · 질문 문장 고정은 뗌. 테스트 락 둘이 박음 |
| plugins/spec-distill/references/trivia-escape.md:23 | options: [{label: "그대로"}, {label: "전체 과정으로"}] | 3 | 줄임 | 라벨 고정 — 이 문서 안에서만 갈래를 가름(스크립트 아님) |
| plugins/spec-distill/references/trivia-escape.md:31 | ⚠ 이 요청은 trivia(<판정 근거>)으로 보입니다. 게이트를 우회해서 직접 처리할 수 있습니다. | 6 | 줄임 | `force` 로 다시 부르는 길을 알리는 것은 유지(force 토큰은 진입 단계가 읽음) · 문면은 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:24 | 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 … 그 줄들을 고치지 않고 사용자에게 보인다 | 2 | 남김-보안 | 꺼 둔 기능 상태 경고 — 글자를 바꾸면 사용자가 상태를 오해할 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:24 | 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(…)` · 선택지 `계속한다` · `멈춘다` | 3 | 남김-보안 | 꺼 둔 기능을 다시 돌릴지 동의 질문 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:24 | (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다) | 3 | 남김-보안 | 동의 질문의 추천 금지 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:31 | `[spec-distill] intent-sync 사전 검사 실패 — <reason= 값>. 회의를 시작하지 않는다.` | 6 | 줄임 | 멈춤 · 사유 알림 유지, 고정 문면 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:32 | `[spec-distill] intent-sync 사전 검사 불가(정책) — disableSkillShellExecution 이 …` | 6 | 줄임 | 같음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:33 | `[spec-distill] intent-sync 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(…)` | 6 | 줄임 | 같음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:47 | rc 3 … 펜스 출력을 그대로 보이고 멈춘다 | 2 | 줄임 | 의존 부족 알림 유지 · 「그대로」 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:48 | `[spec-distill] intent-sync 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>)…` 와 펜스 출력 | 6 | 줄임 | 멈춤 · 사유 알림 유지, 문면 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:52 | `[spec-distill] '@<경로>' 를 읽지 못했다 — 시도: <절대경로들> (<관측한 사유>). 회의를 시작하지 않는다.` | 6 | 줄임 | 같음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:56 | 「그대로」면 그 파일의 안내 문면을 내고 진행하지 않고 | 6 | 줄임 | trivia 안내 문면(trivia-escape.md:31)을 가리킴 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:60 | 비어 있으면 「무엇을 맡기려 하시나요」로 주제부터 정한다 | 3 | 걷음 | 고정 질문 문장 — 주제를 묻는 동작만 남기면 됨(test_request_framing_entry.sh 등이 박음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:72 | 깎여 나간 항목은 $AUDIT 의 `## seed 에서 덜어 낸 것` 표에 한 줄씩 남습니다(칸: …) · 없으면 `없음` 한 줄 | 7 | 남김-기계 | check_seed.py 가 표 머리 행 · `없음` 줄을 검사 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:79 | 확정 표시는 «(사용자 확인)» 하나 … 글자 그대로(공백만 다를 수 있다) seed 에 남았을 때만 | 7 | 남김-기계 | seed_provenance.py marks |
| plugins/spec-distill/skills/intent-sync/SKILL.md:84 | 마지막 문단은 «다시 검증할 것 —»로 시작해 … 산문으로 나열합니다. 예: «다시 검증할 것 — 종료 술어가…» | 7 | 남김-기계 | seed_provenance.py · context-build 가 읽음. 예시 문장은 걷어도 됨 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:92 | 기계는 seed_provenance.py marks 가 … 리뷰 엔진의 탐지 리뷰어는 seed 프로필 층 1 의 inference_as_decision | 7 | 모름 | 「모델 추론을 사용자 결정처럼 쓰지 않기」 를 재는 장치 — 말투가 아니라 정직성 검사 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:101 | 요청이 비어 있으면 이 질문보다 먼저 「무엇을 맡기려 하시나요」로 주제부터 묻는다 | 3 | 걷음 | L60 과 같은 고정 질문 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:107 | 사용자가 실제로 읽는 것은 질문·옵션 텍스트뿐이다 | 4 | 모름 | 질문 글에 경고를 실으라는 근거 문장 — 단독 지시는 아님 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:124 | LOCAL_ONLY_NOTE="확인 못함 — origin 기본 브랜치를 못 찾았거나 git rev-list 실패(사유 불명)…" | 6 | 줄임 | 빠뜨린 커밋 경고(유지) — 고정 문면은 펜스가 냄 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:126 | LOCAL_ONLY_NOTE="${base#refs/remotes/} 에 없는 커밋 ${local_only_n}개 — 워크트리 기본 base 엔 안 들어온다" | 6 | 줄임 | 같음 — 읽는 스크립트 없음(이 SKILL 안 변수) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:142 | 펜스가 멈추면 그 사유를 보이고 멈춘다 | 4 | 남김-알림 | 실패 사유를 숨기지 않음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:152 | ${LOCAL_ONLY_NOTE} 를 질문 본문에 그대로 실어 단독 AskUserQuestion 하나를 띄운다 | 2 | 줄임 | 경고를 질문에 싣는 것은 유지 · 「그대로」 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:157 | header: "워크트리", question: "`<접두><kebab-topic>` 워크트리를 만들고 거기서 시작할까요? …" | 3 | 줄임 | 묻는 동작 유지 · 질문 문장 고정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:160 | options: 「만들고 시작」 · 「현재 디렉토리에서」 | 3 | 줄임 | 라벨 고정 — 이 SKILL 안에서만 갈래(스크립트 아님) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:171 | 게이트 앞 글의 «다음 세션 첫 턴» 안내에 워크트리 절대경로를 함께 낸다 | 4 | 줄임 | 새 세션을 열 자리를 알리는 것은 유지 · 자리 지정은 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:174 | audit §5 에 «워크트리 없음 — <거절\|EnterWorktree 부재>» 한 줄을 남기며 | 6 | 모름 | 산출물 기록 줄 — 읽는 스크립트 못 찾음. 화면 글 아님 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:189 | 받은 글마다 그 바로 앞에 구분 줄 하나를 둔다 — `### 받은 글 — <갈래> · <준 이> · <날짜>[…]` | 4 | 남김-기계 | build_seed_inline_blob.py 의 RECEIVED_SEPARATOR_RE 가 머리를 읽음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:197 | 「그 줄만 인용 표시로 감싼다 / 멈춘다」 로 받는다 | 3 | 줄임 | 묻는 동작 유지 · 라벨 고정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:205 | 질문을 한꺼번에 — 라운드마다 질문 하나씩 흩뿌리지 않고 … 모아서 한 번에 묻습니다 | 4 | 모름 | 질문 라운드 꼴 — 회의 진행 방식(동작)과 화면 꼴이 겹침 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:210 | 매 라운드는 세 블록으로 사용자에게 보고합니다 — 지금 이해한 작업 / 아직 안 잡힌 것 / 질문 | 4 | 걷음 | 화면 보고 틀 — 동작 영향 없음(test_framing_review_contract.sh 가 박음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:211 | 앞 라운드의 답을 어떻게 읽었는지는 블록으로 공시하지 않고 묻습니다 | 4 | 줄임 | 확인 질문(동작 · «(사용자 확인)» 의 근거)은 유지 · 「블록으로 공시하지 않고」 꼴은 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:229 | 표시는 `<REDACTED>` 또는 `<REDACTED:라벨>` 이고(…) 라벨은 공백 없이 … 64자까지 | 4 | 남김-보안 | 비밀값 가림 — 산출물 표기이고 뒤 단계 원문 대조가 이 꼴을 알아봄 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:234 | `비밀값으로 보여 가린 곳 <N>개 — <라벨들>` 한 줄을 싣는다 | 6 | 줄임 | 가렸다는 알림(유지) — 고정 글자 · 한 줄(뗌). test_framing_raw_source.sh 가 박음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:241 | 같은 AskUserQuestion 호출에 확인 질문을 하나 더 싣습니다 — 풀이마다 선택지 하나이고 | 3 | 줄임 | 풀이 확인(동작 — «(사용자 확인)» 의 유일한 출처)은 유지 · 질문 꼴은 뗄 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:242 | 선택지 설명에 세 줄을 나란히 둡니다: 그 답을 끌어낸 질문 문구 · 사용자가 한 말 · 저자의 풀이 | 4 | 줄임 | 선택지 설명 틀 — 읽는 스크립트 없음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:247 | header: "풀이 확인", question: "제가 이렇게 읽었습니다. 맞는 것을 고르세요. (고르지 않은 것은 미확인으로…)" | 3 | 줄임 | 고정 머리글 · 질문 문장(test_request_framing_open.sh 가 박음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:251 | {label: "풀이 1", description: "내가 물은 것 「<질문 문구>」 · 당신이 답한 것 「…」 · 내가 읽은 것 「…」"} | 3 | 줄임 | 라벨 · 설명 고정 꼴 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:258 | 그 풀이 줄 끝에 ` — 사용자가 적은 말: 「<그대로>」` 로 남긴다 | 4 | 남김-기계 | audit 줄 꼴 — seed_provenance.py 의 SAID_HEAD 가 읽음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:259 | 풀이는 한 문장으로 쓴다. 여러 문장이면 … 문장마다 «(사용자 확인)» 을 따로 붙인다 | 4 | 모름 | 문장 수 규칙이지만 이유는 seed_provenance 의 문장 단위 대조 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:265 | 한 질문에 풀이가 하나뿐이면 단일 선택 「맞다 / 아니다」로 묻고, 세 줄(…)은 질문 텍스트에 싣는다 | 3 | 줄임 | 라벨 · 질문 꼴 고정 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:266 | 「맞다」는 audit `## 2` 에 `— 고름`, 「아니다」는 `— 고르지 않음` 으로 적는다 | 4 | 남김-기계 | seed_provenance.py VERDICT_SEPS 가 읽음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:267 | 풀이를 고르는 질문에는 추천을 달지 않는다 — 풀이는 저자가 쓴 것이다 | 3 | 모름 | 동의 장치(저자가 자기 풀이를 권하지 않게) — 보안은 아니나 걷음도 아님 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:268 | 문장마다 질문을 만들지 않는다 — 라운드당 확인 질문은 하나(넘칠 때만 나뉜다) | 4 | 걷음 | 질문 개수 · 묶음 꼴 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:274 | 질문 · 선택지 · 답 · 확인 결과를 $AUDIT 의 `## 2. 질문 전체` 에 … 템플릿의 줄 모양 그대로 | 4 | 남김-기계 | seed 프로필 ground_truth · seed_provenance.py 가 줄 모양을 읽음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:278 | «당신이 답한 것» 줄에는 출처 표시를 붙인다 — `(라벨)` · `(적음)` · `(라벨 · 적음)` … «(답 없음)» | 4 | 모름 | 산출물 꼴 — seed 쪽 스크립트에서 읽는 곳 못 찾음(docreview_* 의 label/typed 와 같은 뜻이라고만 적힘) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:314 | audit 의 `### 이름 조회` 에 남기고(`- <이름> — <한 줄 풀이> — <출처 URL> · 확인 <YYYY-MM-DD>`) | 4 | 걷음 | 산출물 줄 꼴 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:327 | 사용자에게 묻거나 audit 의 그 자리에 「웹이 꺼져 확인하지 못함」으로 적는다 | 6 | 줄임 | 빠진 조회 알림(유지) · 고정 글자(뗌) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:453 | marks 의 출력이 뗀 표시를 문장째 댑니다 — 그 목록을 사용자에게 한 줄로 보입니다(「확인 뒤 압축이 고쳐 미확인…」) | 4 | 줄임 | 확인이 풀린 문장 알림(유지) — 「한 줄」 · 고정 이름(뗌) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:455 | 기준 사본이 없으면 저자 편집 공시가 rc 3 경로로 떨어진다는 사실을 게이트 앞 글에 싣습니다 | 4 | 남김-알림 | 검사 일부를 못 한다는 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:495 | 펜스 echo `[spec-distill] 세션 id 를 얻지 못해 동시 리뷰 표지를 잡을 수 없다 — …` 등(ledger-open 의 다섯 줄) | 6 | 줄임 | 펜스가 내는 실패 문면 — 알림 동작은 유지 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:529 | `AskUserQuestion` 하나 — 「그만둠」/「이어 씀 — 표지를 내 것으로 바꾼다」 | 3 | 남김-보안 | 다른 세션의 리뷰를 넘겨받을지 묻는 동의 질문 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:529 | 「그만둠」을 권한다 | 3 | 남김-보안 | 넘겨받기 질문의 안전한 기본 추천 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:530 | 그 `[spec-distill]` 줄을 보이고 이 라운드를 시작하지 않는다 | 2 | 줄임 | 실패 알림 유지 · 펜스 줄 그대로 보이기는 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:543 | rc 가 0 이 아니면 그 명령을 부르지 않고 사유를 보이고 멈춘다 | 4 | 남김-알림 | 원장 쓰기 실패를 숨기지 않음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:548 | 펜스 echo `[spec-distill] 원장 쓰기를 멈췄다 — …` 세 갈래(ledger-guard · 같은 줄이 L792 · L851 · L869 · L1222 에 반복) | 6 | 줄임 | 문면에 「이어 씀」 라벨이 박혀 있음 — 라벨을 바꾸면 함께 바뀜 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:587 | 이 펜스가 stderr 로 낸 `[spec-distill]` 줄은 그 라운드 게이트 앞 글에 글자 그대로 싣고 | 2 | 줄임 | 실패 사유 알림(유지) — 「글자 그대로」(뗌) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:587 | 질문에는 `## degrade 채널` 의 짧은 줄로 잇고 줄 전체는 channel_lines 에 넣습니다 | 4 | 줄임 | 질문에도 경고를 싣는 알림 유지 · 짧은 줄 꼴 뗌. channel_lines 는 펜스가 전문 파일에 덧붙일 뿐 파싱하는 스크립트 없음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:588 | `### codex` 펜스가 낸 `[spec-distill]` 줄도 같습니다 | 2 | 줄임 | codex 가 없던 사유 알림 유지 · 그대로 옮기기 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:592 | 단독 AskUserQuestion 으로 「그 줄만 인용 표시로 감싼다 / 멈춘다」를 묻습니다 | 3 | 줄임 | 라벨 고정 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:593 | 답은 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다 | 3 | 걷음 | 추천 꼬리 처리 규칙(같은 문장 L826 · L996) — 라벨 고정이 걷히면 함께 걷힘 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:594 | 그 선택과 사용자 문구를 audit `## 5. degrade` 에 한 줄로 남기고 | 4 | 모름 | 산출물 기록 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:679 | 펜스 echo `… codex 리뷰를 건너뛰었다 (reason: …) — 이번 seed 리뷰는 Claude 만 봤다. 다른 모델의 시각이 없다 (degraded).` | 6 | 남김-알림 | 빠진 리뷰 축 경고 — 문면은 줄일 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:690 | (명령이 실패하면 빈 값으로 두되 그 사실을 한 줄 알립니다) | 4 | 남김-알림 | 실패 알림 — 「한 줄」 만 덜 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:695 | 펜스 echo `[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유).` (L723 같음) | 6 | 남김-알림 | 설정 실패 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:703 | `[모델 등급] doc-critic: 센 → <고른 등급> — <이유>` 한 줄을 알린다 (L731 doc-recritic 같음) | 6 | 줄임 | 등급 변경 알림 유지 · 고정 꼴 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:786 | 렌더 첫 줄(상태와 경고)은 첫 호출 앞 글에 한 번 쓴다 | 4 | 줄임 | 상태 · 경고 알림 유지 · 자리 · 횟수 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:786 | 질문 본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고 | 2 | 모름 | 엔진(docreview_state.py ask-material)이 질문 글을 짓는 장치 — 엔진 구역 판정에 달림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:786 | 선택지 설명 · 줄일 때의 규칙 넷 · 기타 칸의 「전문」은 절차서 8단계대로 한다 | 4 | 모름 | reviewing-document.md 8단계(다른 구역)를 가리킴 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:788 | channel_lines 에는 이 skill 의 다른 채널이 낸 경고 줄 전체를 글자 그대로 넣고 | 2 | 줄임 | 경고를 전문 파일에 남기는 것은 유지 · 글자 그대로 지정은 뗌(파싱 없음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:808 | 라운드 게이트 질문에도 이 skill 채널의 짧은 줄(「요청 정리 경고 N개: …」)을 「상태」 줄 뒤에 「 · 」로 잇는다 | 4 | 줄임 | 경고 알림 유지 · 이음 꼴 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:808 | 그 줄이 있으면 「상태」 줄의 「이상 없음」·「경고 없음」은 쓰지 않는다 | 6 | 남김-알림 | 경고가 있는데 「이상 없음」 이 나가지 않게 함 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:825 | 게이트 앞 글에 ask_open 개수를 처분과 무관하게 싣는다 | 4 | 줄임 | 열린 항목 알림 유지 · 개수 표기 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:826 | 질문은 「적용 / 적용하지 않음」 둘이다 … 본문과 두 선택지의 설명은 절차서 8단계의 선택지 설명 규칙대로다 | 3 | 줄임 | fix 를 묻는 동작 유지 · 라벨 · 설명 규칙 뗌(docreview_ask.py 가 「적용하지 않음」 을 가짐 — 읽는지 확인 못 함) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:829 | 그 밖의 거부(fix_not_pending 등)는 사유를 게이트 앞 글에 싣는다 | 4 | 남김-알림 | 거부 사유 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:836 | 사용자 문구는 게이트에서 사용자가 고른 선택지 라벨(«기타» 면 적은 말) 그대로다 | 2 | 남김-기계 | 엔진 decide --quote 로 기록되는 사용자 문구 — 저자가 지어 넣지 않게 하는 출처 계약 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:974 | 펜스 echo `[spec-distill] 화면 조립 실패 — 줄 전체를 보인다(scr_rc=…). 질문은 권장 없이 낸다.` | 6 | 줄임 | 실패 알림 유지 · 문면 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:979 | 펜스 print("저자 편집 없음") | 6 | 줄임 | seed_edit_screen.py 도 같은 글자를 냄 — 침묵과 구분하는 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:985 | 펜스 echo `… 기준 사본이 없다(…) — … seed 전문을 보이고 「이대로 둔다 / 멈춘다」를 물어라.` | 6 | 줄임 | 문면에 라벨이 박힘 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:990 | 덩어리가 0 이면 게이트 앞 글에 «저자 편집 없음» 한 줄을 싣는다 — 침묵과 구분한다 | 6 | 줄임 | 알림 유지 · 고정 글자 뗌(test_seed_edit_screen.sh 등이 박음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:991 | 공시 펜스가 낸 화면 글은 게이트 앞 글에 그대로 한 번 싣는다. … 줄이거나 고쳐 쓰지 않는다 | 2 | 줄임 | 「바뀐 문장은 하나도 빼지 않는다」 는 알림(저자 편집 숨김 방지) — 「그대로 · 고쳐 쓰지 않는다」 는 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:991 | 질문 본문에는 결정 한 줄만 둔다 | 4 | 걷음 | 질문 본문 분량 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:992 | 펜스가 낸 「질문 묶음」 의 질문 · 선택지 라벨 · 설명 · 순서를 그대로 쓴다 | 2 | 남김-기계 | 라벨이 PAIRS 로 넘어가 처분 펜스(L1026–1029 case)가 「그대로 둔다」·「되돌린다」 를 글자로 가름 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:993 | 여러 개 고르기 질문 「그대로 둘 곳을 고르세요. 고르지 않은 곳은 되돌립니다. 전부 되돌리려면 …」 · 「<k>번 그대로 둔다」 | 3 | 남김-기계 | 문장은 seed_edit_screen.py 가 짓고 라벨 끝말을 처분 펜스가 읽음 — 질문 문장 자체는 줄일 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:993 | 하나면 하나 고르기 「그대로 둔다 / 되돌린다」 다 | 3 | 남김-기계 | 처분 펜스 case 가 두 글자를 읽음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:994 | 그 선택지가 질문의 첫 자리에 오고 라벨이 「<k>번 그대로 둔다 (권장)」 이 된다 | 3 | 모름 | 권장 규칙을 화면 조립(스크립트)이 정함 — 저자 자기 승인 방지 장치라 걷음/보안 사이 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:995 | 저자는 꼬리를 더하거나 떼지 않고 선택지 설명에 자기 평가를 더하지 않는다 | 3 | 모름 | 같은 동의 장치 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:996 | 답은 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다 | 3 | 남김-기계 | 이 자리는 처분 펜스가 라벨을 글자로 읽으므로 꼬리 떼기가 기계 조건 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:998 | said-hunk-<k>.txt 에는 그 덩어리가 든 질문의 답 전체를 글자 그대로 적는다 | 2 | 남김-기계 | seed_review_log.py log --quote-file 로 audit §6 사용자 문구 — 출처 계약 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:999 | 화면 조립이 실패하면 … 「화면 조립 실패 — 줄 전체를 보인다」 와 함께 … 그것을 그대로 싣고, 그때 질문은 권장 없이 | 2 | 줄임 | 실패 알림 유지 · 그대로 싣기 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1001 | 그 사실을 게이트 앞 글에 쓰고 seed 전문을 한 질문으로 보여 「이대로 둔다 / 멈춘다」를 묻는다 | 3 | 줄임 | 기준 사본 없음 알림 · 묻는 동작 유지 · 라벨 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1003 | 추천을 달지 않는다 — … 권하면 저자가 자기 편집을 스스로 승인한다 | 3 | 모름 | 동의 장치(자기 승인 방지) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1073 | 게이트 앞 글에는 이 첫 줄을 그대로 쓰고 advisory[] 원문을 다시 늘어놓지 않는다 | 2 | 줄임 | 엔진 경고 알림 유지 · 그대로 · 중복 금지 꼴 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1074 | 개수를 더하지 않는다 … 다른 채널에 경고가 있으면 첫 줄 아래에 그 줄들을 따로 쓴다 | 4 | 걷음 | 개수 · 줄 배치 꼴 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1076 | 「원장에 기록하지 못했다」는 사실(no-state-in-phase-0)을 한 줄로 함께 싣습니다 | 6 | 줄임 | 기록 공백 알림 유지 · 한 줄 · 이름 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1078 | 엔진 밖의 사건은 … 게이트 앞 글에 한 줄씩(component · axis · status · reason) 적습니다 | 4 | 줄임 | degrade 알림 유지 · 칸 꼴 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1083 | degrade 표의 값 `pipeline` · `all` · `unavailable` · `degraded` … reason 글 | 5 | 모름 | brief_review_state.py 가 받는 이름 집합이라 적혀 있으나(L1090) Phase 0 에서 실제로 그 원장에 가는지 확인 못 함 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1088 | reason `판결 줄이 없다(종료 코드 <n>)` · 「다음 단계에는 seed 만 넘긴다」 | 6 | 줄임 | 원자료 소실 알림 유지 · 문면 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1090 | 질문용으로 「요청 정리 경고 N개: <component> <status> · …」 한 줄을 모델이 쓴다 — 이름은 쉬운 말로, 같은 이름은 ×k 로 | 6 | 줄임 | 경고 알림 유지 · 고정 꼴 · 쉬운 말(종류 1 성격) · ×k 표기 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1093 | 같은 사실을 두 채널에 다른 말로 적지 않습니다 | 4 | 걷음 | 중복 표기 규칙 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1096 | 원장이 없는 세션에 「이상 없음」·「경고 없음」이라고 쓰지 않습니다 | 6 | 남김-알림 | 안 본 것을 「없음」 으로 말하지 않게 함 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1100 | 그 갭을 이 이름으로 부르고 게이트 앞 글이 그 사실을 말합니다 | 5 | 줄임 | 갭 알림 유지 · 「이 이름으로 부르라」 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1120 | 게이트 앞 글에 degrade 를 하나도 빠뜨리지 않고 씁니다. 질문 본문은 정본의 본문 규칙대로 | 4 | 줄임 | 「빠뜨리지 않고」 유지 · 본문 규칙(proceed-gate L51) 참조는 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1120 | 경고가 없을 때의 두 문구는 채널을 실제로 읽었다는 주장이라 읽지 않은 채 쓰지 않습니다 | 6 | 남김-알림 | 거짓 「이상 없음」 방지 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1125 | 다음 단계의 첫 입력은 `/spec-distill:context-build @<seed 경로>` 한 줄입니다 | 4 | 남김-기계 | context-build `## 진입 단계` 2 가 `@` 를 풂 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1130 | > `/spec-distill:context-build @<seed 경로>` (다음 세션 줄 정의 블록) | 6 | 남김-기계 | 하니스 · context-build 가 읽는 명령 줄 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1143 | 선택지는 「이어서 컨텍스트 쌓기」 · 「수정 필요」 · 「멈춤」이다 | 3 | 줄임 | 게이트 동작 유지 · 라벨 고정 뗌(test_seed_at_path_handoff.sh · test_stale_terms.sh 가 박음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1143 | 게이트 앞 글에 «미커밋 — <사유>» 를 적은 채 부른다 | 6 | 줄임 | 미커밋 알림 유지 · 고정 글자 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1143 | 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다 | 4 | 줄임 | 실패 알림 유지 · 「한 줄」 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1143 | 「/new 후」 … 두 줄(`/new` 와 다음 세션 줄)과 따로 입력 안내 · 위치를 보이고 턴을 끝낸다 | 4 | 남김-기계 | `/new` 하니스 동작 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1145 | 선택지는 「<모델의 제안>」 · 「컨텍스트 쌓기」 … 첫 이름은 「이어서 다음 단계로」 | 3 | 줄임 | 둘째 질문 동작 유지 · 라벨 · 순서 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1145 | `raw-source: FOUND <경로>` 면 「seed(<seed 절대경로>)는 모델이 줄인 글이다 — 사용자의 말이 아니다. 사용자의 말은 …」를 싣는다 | 6 | 모름 | 다음 skill 에게 주는 운반 문장이면서 사용자가 보는 다음 세션 줄에 실림 · raw-source 판결 줄은 raw_source.py 가 냄 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1145 | LOST 면 「seed(…)는 모델이 줄인 글이다 — … 원자료(framing 기록 파일)를 찾지 못했다(<사유>) — seed 만 넘긴다」 | 6 | 모름 | 같음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1145 | 게이트 앞 글에 `원자료(framing 기록 파일)를 찾지 못했다 — <사유>. 다음 단계에는 seed 만 넘긴다` 한 줄을 보인다 | 6 | 줄임 | 원자료 소실 알림 유지 · 고정 문면 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1152 | 두 줄을 따로 입력하라는 안내를 명령과 함께 냅니다 | 4 | 남김-알림 | 하니스 함정(세션 이름) 경고 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1158 | 앞 두 판정 중 하나가 멈추면 그 사유를 보이고 … 게이트 앞 글에 «미커밋 — <사유>» 를 적습니다 | 6 | 줄임 | 알림 유지 · 고정 글자 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1168 | «미커밋 — 현재 디렉토리» 를 게이트 앞 글에 적습니다 | 6 | 줄임 | 같음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1169 | 「/new 후」 의 «다음 세션 첫 턴» 안내에는 위치(…)를 함께 냅니다 | 4 | 줄임 | 위치 알림 유지 · 자리 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1174 | 게이트 직전 검사 셋을 돌기 전에 두 줄류를 사용자에게 보이고, 같은 줄을 게이트 앞 글에도 다시 싣습니다 | 4 | 줄임 | 공시 동작 유지 · 두 번 싣기 · 시점 꼴 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1176 | `seed 에서 덜어 낸 것 <N>개 — <번호 · 한 줄 이유>` … 표가 `없음` 이면 `seed 에서 덜어 낸 것 0개` | 6 | 줄임 | 덜어 낸 것 알림 유지 · 고정 꼴 뗌(test_distortion_devices.sh 가 박음 · 읽는 스크립트 없음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1178 | `확인받지 못한 풀이 <N>개 — <seed 문장 위치>` … 이유 「고르지 않음」 · 「고른 뒤 바뀜」 | 6 | 줄임 | 확인 안 된 문장 알림 유지 · 고정 꼴 뗌(읽는 스크립트 없음 · 락 있음) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1183 | AskUserQuestion 한 번으로 묻습니다 — 「되살리기」(…) · 「그대로 둔다」 | 3 | 줄임 | 되살릴 기회(동작) 유지 · 라벨 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1184 | 추천을 달지 않는다 — 덜어 낸 것은 저자의 압축 편집이라, 권하면 저자가 자기 편집을 남길지 스스로 정한다 | 3 | 모름 | 동의 장치(자기 승인 방지) |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1185 | 되살린 항목은 seed 에 돌아가고 표의 「되살림」 칸에 `되살림` 을 적습니다 | 4 | 남김-기계 | check_seed.py · seed_provenance.py 가 되살림 칸을 앎 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1189 | `<` 는 「미만」, `[긴급]` 은 「긴급:」, 목록은 한 문장으로 옮깁니다 | 5 | 모름 | 낱말 바꾸기 지시 — check_seed.py 의 산문 전용 문법(아래 L1325)에 묶여 있어 그쪽 판정에 따름 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1190 | 「되살림」 칸에 `되살림 — 말로 옮김 · 링크는 이 표에`(링크가 아니면 `되살림 — 말로 옮김`) | 6 | 모름 | 산출물 칸 글자 — 「되살림」 머리는 스크립트가 알지만 꼬리 「말로 옮김」 을 읽는 곳 못 찾음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1192 | 다시 띄우는 `seed 에서 덜어 낸 것` 줄이 그 행의 이유 자리에 `말로 옮겨 되살림 — 원문 아님` 을 싣습니다 | 6 | 줄임 | 원문 아님 알림 유지 · 고정 글자 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1206 | 확정 게이트 질문의 경고 줄은 그 「상태」 줄에 … 이 skill 채널의 짧은 줄을 이은 것이고, 「전문」 줄은 … 그대로다 | 2 | 줄임 | 경고 · 전문 경로 알림 유지 · 이음 꼴 · 그대로 지정 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1226 | 펜스 echo `… 리뷰 계수 줄을 audit ## 6 에 적지 못했다(…). 게이트 앞 글에 싣는다 — 막지 않는다.` | 6 | 남김-알림 | 기록 실패 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1233 | 펜스의 stdout(invalid 목록)이 그 문장을 그대로 대므로 그 목록을 게이트 앞 글에 옮겨 싣습니다 | 2 | 줄임 | 근거 없는 표시 알림 유지 · 그대로 옮기기 뗌 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1235 | 표시 검사 불가로 막히고, stderr 사유를 게이트 앞 글에 싣습니다 | 4 | 남김-알림 | 검사 불가 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1243 | 그 줄을 `### 확인 질문` 의 모양(`- 내가 읽은 것: 「<문장>」 — 고름` 또는 `— 고르지 않음`)으로 그 자리에서 고쳐 적고 | 4 | 남김-기계 | seed_provenance.py 의 풀이 줄 정규식 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1264 | 펜스가 내는 «엔진 원장 없음» 줄을 게이트 앞 글에 싣습니다 | 2 | 남김-알림 | 대조 범위가 줄었다는 알림 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1321 | 펜스 echo `[spec-distill] seed 게이트 위반 — 위 항목을 고치고 다시 이 블록부터 탑니다. 게이트를 띄우지 않습니다.` | 6 | 줄임 | 모델에게 주는 정지 신호에 가까움 — 사유 알림은 유지 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1325 | seed 본문은 빈 줄로 나뉜 산문 문단뿐이어야 하고, 제목 · 인용 · 목록 · 표 · 가로줄 · 펜스 · HTML · 링크 · 태그 · URL … 막힙니다 | 7 | 모름 | check_seed.py(seed_body.py)가 산출물 글 꼴을 강제 — 기계 필요가 아니라 「라벨이 권위로 읽힌다」 는 설계 이유. 이 구역에서 가장 큰 꼴 검사 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1329 | 자리표는 꺾쇠나 대괄호 없이 씁니다(예: `session-id`) | 5 | 모름 | L1325 산문 전용 문법에 종속 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1331 | seed 본문에 슬롯 존재 검사를 추가하지 마십시오 | 7 | 모름 | 꼴 검사를 더하지 말라는 반대 방향 지시 — 걷는 방향과 같음, 남겨도 무해 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1337 | 게이트를 거치지 않는 예외 경로(경로 부재)면 명시적 advisory 단락을 동반해야 합니다 | 4 | 남김-알림 | 조용한 종료 금지 — 「단락」 꼴만 덜 수 있음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1348 | 뒤집은 항목은 audit 에 원래 / 재결정 / 근거 세 칸으로 남깁니다 | 4 | 모름 | 산출물 칸 꼴 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/intent-sync/SKILL.md:1353 | 엔진이 게이트 첫 줄로 공시한다 | 4 | 남김-알림 | codex 꺼짐 공시 |
| plugins/spec-distill/templates/interview-audit-template.md:24 | - floor:root_problem — closed — <evidence> (@S1) … derived:internal_research | 7 | 남김-기계 | check_brief.py 가 원장 줄을 읽음 |
| plugins/spec-distill/templates/interview-audit-template.md:32 | (재개방된 차원은 행 끝에 «(재개방 <n>회 — <사유>)», 박제는 «사용자-승인 박제(@S<N>) —…» | 4 | 모름 | 원장 줄 꼬리 글자 — 읽는 곳 확인 못 함 |
| plugins/spec-distill/templates/interview-audit-template.md:53 | 꼴은 「모델 판단으로 건너뜀 — 자리: 이유」 이고 | 7 | 남김-기계 | check_brief.py 가 건너뜀 줄을 읽음 |
| plugins/spec-distill/templates/interview-audit-template.md:58 | 게이트는 줄마다 사람이 확인하라는 참고 줄을 낸다 | 6 | 남김-알림 | 건너뛴 조사를 사람에게 알림 — 문면은 check_brief.py 쪽 |
| plugins/spec-distill/templates/interview-audit-template.md:60 | - 질문 라운드: <n> · agent dispatch: <n> · coverage-mapper <k> · codex 실호출: <n> (성공 <n>) | 7 | 남김-기계 | check_brief.py 가 coverage-mapper 계수를 읽음(나머지 칸은 읽는 곳 못 찾음) |
| plugins/spec-distill/templates/interview-audit-template.md:62 | - 포화 판정 <k>: <포화 — <basis 요지> \| 아직 — 빈 곳 <g>개 \| …> | 7 | 남김-기계 | check_brief.py · check_verbatim_coverage.py |
| plugins/spec-distill/templates/interview-audit-template.md:70 | #### ST1 — <한 줄 요지> / **dispatch 입력** — … / **게이트-전 확인** — … / **사용자 선택** — <유지\|보완\|전환\|보류> | 4 | 남김-기계 | ST 번호는 payload §5 와 양방향 대조(check_brief.py). 그 밖 칸 꼴은 읽는 곳 확인 못 함 |
| plugins/spec-distill/templates/interview-audit-template.md:97 | - round <n>: <path (a\|b\|d)> — <한 줄 요약> | 4 | 모름 | 「한 줄 요약」 꼴 — check_brief.py 가 round 줄을 읽는지 확인 못 함 |
| plugins/spec-distill/templates/interview-audit-template.md:100 | `미확인` 은 라벨로 **보인다**(조용히 흡수하지 않는다) | 6 | 남김-알림 | 확인 못 한 주장을 드러냄 |
| plugins/spec-distill/templates/interview-audit-template.md:103 | - 확인 RC3 — 확인 — <경로>#<앵커> — 주장과 일치 (반증 · 미확인 줄 포함) | 7 | 남김-기계 | check_brief.py 가 「확인 RC」 줄을 RC 전량과 대조 |
| plugins/spec-distill/templates/interview-audit-template.md:107 | `- D6 검증 의무 미발동 — seed 의 «다시 검증할 것» 문단이 비었다` | 6 | 모름 | 고정 줄 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/templates/interview-audit-template.md:117 | - 라운드: <n> · 재리뷰 카운트 <k> · … · 리뷰 완료: <예 \| 아니오 — <unreviewed_reason>> (brief 리뷰 넷 줄) | 4 | 모름 | 「게이트 통과 조건이 아니다」 라 적힌 텔레메트리 줄 꼴 — 걷음 후보이나 읽는 곳 확인 못 함 |
| plugins/spec-distill/templates/interview-audit-template.md:125 | 요약·재서술·발췌 금지 | 2 | 남김-기계 | 산출물 원문 보존 — check_verbatim_coverage.py 가 글자 대조 |
| plugins/spec-distill/templates/interview-audit-template.md:129 | > **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론 | 5 | 남김-기계 | check_brief.py · check_verbatim_coverage.py 가 출처 표기를 읽음 |
| plugins/spec-distill/templates/interview-audit-template.md:140 | - «example» — https://example.com — 무엇을 확인했나 | 4 | 남김-기계 | N2 출처키 집합 검사(check_brief.py) |
| plugins/spec-distill/templates/interview-brief-template.md:38 | (무엇 / 왜 / 무엇이 확정 / 무엇이 열려 있음 / 다음 stage. 이 절은 요약이다 — … 여기만 읽고도 방향을) | 4 | 모름 | §0 「한눈에」 를 check_brief.py · brief_body.py 가 앎 — 절 존재는 기계, 다섯 항목 틀은 글 꼴 |
| plugins/spec-distill/templates/interview-brief-template.md:41 | 결정 목록 — … `[열림]`/`[해결 ⟨S<N>⟩]` 상태 토큰을 달고 … `→ 근거 RC<n>` … 불릿 줄이어야 한다 | 7 | 남김-기계 | check_brief.py 가 「결정 목록」 · `[열림]` 을 읽음 |
| plugins/spec-distill/templates/interview-brief-template.md:51 | 줄마다 끝에 출처를 단다 — `⟨S<n>⟩`, 모델이 추론해 쓴 줄이면 `⟨모델 추론⟩` | 7 | 남김-기계 | check_brief.py 가 `⟨모델 추론⟩` 을 읽음 |
| plugins/spec-distill/templates/interview-brief-template.md:61 | 한 줄이 frontmatter 한 항목의 렌더다 — id·기호↔source·status·⟨S<N>⟩·statement 문구가 전부 일치(bijection B) | 7 | 남김-기계 | check_brief.py bijection 검사 |
| plugins/spec-distill/templates/interview-brief-template.md:67 | ✎ (모델 추론은 이 프로즈 형식으로만. …) | 5 | 남김-기계 | 출처 기호 계약 — 게이트 밖이라 적혀 있으나 ✎ 기호는 check_brief.py 출처 표기와 공유 |
| plugins/spec-distill/templates/interview-brief-template.md:71 | 해결한 것도 빼지 않고 해결 표시와 해결 내용 한 줄을 붙인다. 미해결은 "유추 금지" | 4 | 모름 | §3 꼴 — 「유추 금지」 는 내용 규칙, 한 줄 꼴은 글 꼴 |
| plugins/spec-distill/templates/interview-brief-template.md:80 | 1항목 = 첫 줄 하나(+ 들여쓴 본문 줄), 첫 줄에 «출처키» 필수 + [취함\|피함\|중립] + 이유 … | 7 | 남김-기계 | check_brief.py 가 §4 줄 꼴(출처키 · 결정 연결 · 첫 줄 위치)을 검사 |
| plugins/spec-distill/templates/interview-brief-template.md:87 | 불릿 없는 한 줄 `외부 선례 무관(@S<m>) — <이유>` | 7 | 남김-기계 | check_brief.py · check_verbatim_coverage.py |
| plugins/spec-distill/templates/interview-brief-template.md:93 | («» 는 출처키 자리에만 쓴다 — 강조는 「」. …) | 5 | 남김-기계 | check_brief.py 가 §4 의 «» 를 출처키로 읽음 |
| plugins/spec-distill/templates/interview-brief-template.md:97 | `기각` 항목이 0건이면 `- 기각 — N/A — 전부 first-time defend+lock` 한 줄 명시(빈 섹션 금지) | 7 | 남김-기계 | check_brief.py 가 「기각 — N/A」 를 읽음 |
| plugins/spec-distill/templates/interview-brief-template.md:100 | verdict 항목이 0건이면 `검토 —` 항목이 필수다 — 검토한 방향 · 전제 · trigger 후보 · 기각 이유 네 토큰 | 7 | 남김-기계 | skepticism.py 가 「검토 —」 를 읽음 |
| plugins/spec-distill/templates/interview-brief-template.md:117 | 요약·재서술·발췌는 금지 … raw_source.py place 가 … 글자 그대로 싣고 | 2 | 남김-기계 | 산출물 원문 보존 — check_verbatim_coverage.py 대조 |
| plugins/spec-distill/templates/interview-brief-template.md:119 | > **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론 | 5 | 남김-기계 | audit 템플릿 L129 와 같음 |
| plugins/spec-distill/templates/interview-brief-template.md:132 | 분해된 일이면 첫 줄은 `분해됨 — <로드맵 경로>` 이다 | 7 | 남김-기계 | check_brief.py · roadmap_draft_entry.py 가 읽음 |
| plugins/spec-distill/templates/interview-seed-audit-template.md:22 | 저자가 쓸 수 있는 줄은 … 구분 줄 하나뿐이다 — `### 받은 글 — <갈래> · <준 이> · <날짜>[…]` | 4 | 남김-기계 | build_seed_inline_blob.py RECEIVED_SEPARATOR_RE |
| plugins/spec-distill/templates/interview-seed-audit-template.md:25 | 설명 문장을 따로 두지 않는다. 그 밖의 줄은 전부 받은 글자 그대로다 | 2 | 남김-기계 | 원문 보존 — seed 프로필이 이 절을 정답 출처로 씀(build_seed_inline_blob.py) |
| plugins/spec-distill/templates/interview-seed-audit-template.md:38 | - 물은 것: <질문 문구 그대로> / - 선택지: <… « / » 로 잇는다 …> | 4 | 모름 | 질문 기록 줄 꼴 — 읽는 스크립트 확인 못 함(seed 프로필은 «당신이 답한 것» 만 정답 출처로 듦) |
| plugins/spec-distill/templates/interview-seed-audit-template.md:40 | - 당신이 답한 것 (<라벨 \| 적음 \| 라벨 · 적음>): <… one-line 을 거친 그대로, 답이 없으면 «(답 없음)»> | 4 | 남김-기계 | seed 프로필 ground_truth 줄 — 괄호 출처 표시를 읽는 스크립트는 못 찾음 |
| plugins/spec-distill/templates/interview-seed-audit-template.md:42 | - 내가 읽은 것: 「<풀이 문장>」 — <고름 \| 고르지 않음>[ — 사용자가 적은 말: 「…」] | 7 | 남김-기계 | seed_provenance.py 정규식 |
| plugins/spec-distill/templates/interview-seed-audit-template.md:53 | - <이름> — <한 줄 풀이> — <출처 URL> · 확인 <YYYY-MM-DD> · 없으면 `없음` | 4 | 걷음 | 이름 조회 줄 꼴 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/templates/interview-seed-audit-template.md:62 | \| 항목 \| 기준 \| 원문 위치 \| 되살림 \| | 7 | 남김-기계 | check_seed.py CUT_HEADER_ROW |
| plugins/spec-distill/templates/interview-seed-audit-template.md:67 | 탐지 · codex · 재비판 산출물을 판정 없이 그대로 옮긴다 | 2 | 모름 | 하위 agent 출력을 audit 에 그대로 — 화면 글은 아니고 seed_review_log.py append-verbatim 이 함 |
| plugins/spec-distill/templates/interview-seed-audit-template.md:73 | 게이트 앞 글에 실은 degrade 줄을 축 구분 없이 전부 그대로 옮긴다 … «워크트리 없음 — <이유>» 한 줄 | 2 | 모름 | 산출물 기록 — 읽는 곳 못 찾음 |
| plugins/spec-distill/templates/interview-seed-template.md:1 | 이것은 양식이 아니라 예시다. 아래 문단 구성을 따라 쓰지 말고 … 절도 라벨도 태그도 URL 도 없다 | 4 | 모름 | 틀을 따르지 말라는 반(反)양식 지시 + 산문 전용 꼴 — check_seed.py 판정에 종속 |
| plugins/spec-distill/templates/interview-seed-template.md:4 | seed 는 다음 세션의 첫 턴에 넘기는, 모델이 줄인 글이다. 사용자의 말은 기록 파일(audit)의 원자료다 | 4 | 모름 | 출처 정직성 문장 — 글 꼴 지시는 아님 |
| plugins/spec-distill/templates/interview-seed-template.md:22 | 다음 분기에 따로 할 예정이라 지금 손대면 두 번 일이 된다. (사용자 확인) | 7 | 남김-기계 | 예시 속 «(사용자 확인)» 표시 — seed_provenance.py |
| plugins/spec-distill/templates/interview-seed-template.md:29 | 다시 검증할 것 — 클라이언트 경합은 내 의심이지 확인된 것이 아니다 … | 7 | 남김-기계 | 예시 속 마지막 문단 꼴 — seed_provenance.py 가 읽음 |
| plugins/spec-distill/templates/interview-seed-template.md:49 | audit `## seed 에서 덜어 낸 것` 표에 기준 칸 「쓰지 말 것(<무엇>)」으로 남기고 | 6 | 걷음 | 칸 값 글자 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/templates/interview-seed-template.md:54 | 절 라벨 · 태그 · URL — 이것은 메시지이지 문서가 아니다. 출처는 말로 옮겨 적는다 | 7 | 모름 | 산문 전용 꼴(check_seed.py) — 설계 이유는 링크 권위 차단 |
| plugins/spec-distill/templates/interview-seed-template.md:56 | 모델 추론을 사용자 결정처럼 — 누가 정했는지가 뒤바뀌지 않게 쓴다 | 4 | 모름 | 정직성 규칙 — 글 꼴이 아니라 내용. 걷을 대상이 아닐 가능성 |
| plugins/spec-distill/templates/roadmap-template.md:23 | 줄 형식은 `- <블록> · <결정\|머지> · <YYYY-MM-DD> · 「원문」` 이다. … 원문 그대로 인용한다 | 4 | 남김-기계 | 결정 기록 줄 — conductor_ledger.py · roadmap_status.py 등이 「결정 기록」 을 읽음 |
| plugins/spec-distill/templates/roadmap-template.md:31 | 번호가 박히지 않은 옛 brief 만 … 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다 | 2 | 줄임 | 「매겼다고 알린다」 는 알림(유지) · 「원문 그대로」 는 산출물 보존(roadmap_write.py 가 채움) |
| plugins/spec-distill/templates/team/role-leader.md:7 | 과제를 받으면 바로 시작하지 않고 방향을 사용자에게 먼저 보인다 | 4 | 모름 | 「먼저 보인다」 는 순서 꼴이지만 실제로는 승인 전 진행 금지 동작 |
| plugins/spec-distill/templates/team/role-leader.md:9 | 원자료와 다르게 바꾼 것은 근거를 적거나 「작성자 제안」으로 표시한다 | 6 | 남김-기계 | check_bundle_coverage.py 가 「작성자 제안」 을 읽음 |
| plugins/spec-distill/templates/team/role-leader.md:10 | 혼자 정해 둔 것은 설계문서를 쓰기 전에 목록으로 보이고 하나씩 답을 받는다 | 4 | 줄임 | 묻는 동작 유지 · 「목록으로 · 하나씩」 꼴 뗌 |
| plugins/spec-distill/templates/team/role-leader.md:13 | 끊기 좋은 자리에서 자리 글을 적고 표지를 푼 뒤 비우기를 권한다(비우는 것은 사용자가 정한다) | 4 | 모름 | 맥락 비우기 권유 — 화면 글 지시이자 세션 관리 동작 |
| plugins/spec-distill/templates/team/role-leader.md:14 | 기다리다 사용자 글을 받은 첫 턴에는 지난 시간을 보고 이어 갈지 새로 시작할지를 먼저 말한다 | 4 | 걷음 | 첫 턴 화면 글 순서 지정 |
| plugins/spec-distill/templates/team/role-worker.md:14 | 수용 기준마다 `AC<번호>: 구현됨 \| 미룸 \| 빠짐 — 근거` 줄을 결과 파일에 쓴다 | 4 | 남김-기계 | check_bundle_coverage.py · job_results.py 가 읽음(사용자 화면 아님) |

## 확인하지 못한 것

- **테스트 락**: 이 구역의 고정 문구 거의 전부를 tests/ 가 박고 있다 — 「풀이 확인」(test_request_framing_open.sh) · 「trivia 판정」(test_conducting_interview_stage.sh · test_seed_at_path_handoff.sh) · 「이어 씀」(test_ledger_wiring.sh 외 둘) · 「되살리기」 · 「확인받지 못한 풀이」 · 「seed 에서 덜어 낸 것 」(test_distortion_devices.sh) · 「이어서 컨텍스트 쌓기」(test_seed_at_path_handoff.sh · test_stale_terms.sh) · 「저자 편집 없음」(test_seed_edit_screen.sh 외 둘) · 「세 블록/지금 이해한 작업」(test_framing_review_contract.sh) · 「비밀값으로 보여 가린 곳」(test_framing_raw_source.sh) · 「무엇을 맡기려」(test_request_framing_entry.sh 외 하나) · 「미커밋 —」(다섯 파일). 락은 런타임에 글자를 읽지 않으므로 판정을 남김-기계로 올리지 않았다 — 걷을 때 함께 고칠 목록으로만 적는다. 「만들고 시작」 · 「요청 정리 경고」 는 락이 없다.
- **이 구역 밖 장치에 판정이 달린 행**: 엔진 질문 재료(docreview_state.py ask-material — SKILL.md:786) · 절차서 8단계 선택지 설명 규칙(references/reviewing-document.md) · seed_edit_screen.py 의 화면 글과 질문 묶음 · conductor_ledger.py ask-head(proceed-gate.md:64) · check_seed.py/seed_body.py 의 산문 전용 문법. 이 구역에서는 「가리킨다」 까지만 확인했다.
- 「읽는 곳 못 찾음」 은 plugins/spec-distill/scripts/*.py · *.sh 를 낱말로 찾은 결과다 — 다른 플러그인 · shared · 테스트 픽스처 속 소비자는 찾지 않았다. 특히 «당신이 답한 것» 줄의 `(라벨)` · `(적음)` 출처 표시, 「대체됨」 줄, 「D6 검증 의무 미발동」 줄, degrade 표의 component/status 값(L1083)이 Phase 0 에서 실제로 어느 원장에 가는지는 확인하지 못했다.
- 펜스 안의 `[spec-distill] …` echo 가운데 모델에게 「다시 돌려라」 를 지시하는 것(플러그인 루트 미해석 · 「## 상태」 블록을 이어 붙여라 · 답 파일 경로 안내 등 수십 줄)은 사용자 화면용이 아니라고 보고 표에 넣지 않았다. 사용자에게 보이는 실패 알림을 겸하는 것만 대표로 넣었다(SKILL.md:495 · 548 · 679 · 695 · 974 · 979 · 985 · 1226 · 1321).

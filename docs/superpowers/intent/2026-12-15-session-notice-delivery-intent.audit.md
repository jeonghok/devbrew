---
type: intent-seed-audit
payload: 2026-12-15-session-notice-delivery-intent.md
created_at: 2026-12-15
session_id: 0184a58f-2d83-495e-a23e-3932af18c5d7
source: spec-distill intent-sync
---

# session-notice-delivery — Intent Seed Audit

> 순수 텔레메트리 — 다음 단계 줄 `/spec-distill:context-build @<seed 경로>` 가 가리키는 것은 payload(seed)
> 파일이고, 여기에는 확산·압축이 어떻게 진행됐는지의 과정 기록만 남는다. payload 의 `audit_file`
> 이 이 파일을 가리킨다.

## 1. 원문

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-15

434 이슈 진행하자

### 받은 글 — 다른 세션이 넘긴 글 · GitHub 이슈 #434 본문 · 2026-12-15

세션 사이 알림이 읽혔는지 확인할 길이 없다 — 여러 세션에 방향을 알릴 때 확실히 전하는 방법 정하기

## 무슨 일이 있었나

2026-12-09, 한 로드맵에서 정한 방향(모델의 말하기를 정하는 지침을 걷어내고 Claude Code 기본에 맡긴다)을 같은 컴퓨터에서 돌고 있던 다른 세션 13개에 알려야 했다. 다른 세션이 이 방향과 반대되는 변경을 머지하면 걷어낸 것이 다시 퍼지기 때문이다.

- Claude Code 의 세션 사이 메시지로 13곳에 보냈다. 13건 모두 "상대 받은함에 들어갔다"까지만 확인됐다.
- 상대가 읽었는지는 보낸 쪽에서 알 수 없다. 상대가 거절하거나 붙잡아 둔 경우에만 알림이 온다.
- `hc read` 로 13개 터미널의 화면을 읽어 보니 5곳에만 알림 글이 보였다. 나머지 8곳은 아직 안 읽은 것인지, 읽었는데 접혀서 안 보이는 것인지 구분할 수 없었다.
- 그 8곳에 `hc send` 로 같은 글을 다시 넣었다. 이 방식은 상대 입력창에 직접 넣어서 반드시 읽히지만, 쉬고 있던 세션이 이 글 때문에 깨어난다.

## 정말 문제인가

- 당장 사고가 난 것은 아니다. 쉬고 있는 세션은 다시 움직일 때 받은함을 읽으니, 그 전에 머지할 일은 없다.
- 그래도 보낸 쪽이 누가 읽었고 누가 아직인지 모르면 사용자에게 "다 알렸다"고 말할 근거가 약하다. 이번에도 사용자가 "다 알렸어?", "받았다는 확인이 보여?"를 차례로 물었다.
- 메시지는 지금 떠 있는 세션에만 간다. 나중에 새로 뜨는 세션, 다른 컴퓨터의 세션, 닫았다가 다시 여는 세션은 이 알림을 못 받는다.
- 지휘 절차 문서(`plugins/spec-distill/references/conducting.md`)에는 "다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다"고만 적혀 있다. 전해졌는지 확인하는 방법도, 세션 메시지와 hc 가운데 어느 쪽을 쓸지도 없다.

## 해결 방안 후보 (정하지 않음)

1. **오래 가는 결정은 레포에 적는다.** 방향처럼 모든 세션이 따라야 하는 결정은 메시지가 아니라 `CLAUDE.md` 한 줄(또는 기본 브랜치의 문서)로 올려, 어느 세션이든 시작할 때 읽게 한다. 메시지는 "하던 일에 영향이 있으니 확인하라"는 보조로만 쓴다.
2. **확인을 받는 순서를 정한다.** 알림에 "읽었으면 한 줄 답장"을 요청하고, 답이 없는 세션에만 hc 로 다시 보낸다. 세션이 많으면 답장이 쌓이는 것이 흠이다.
3. **세션이 아니라 PR 에 알린다.** 부딪히는 열린 PR 에 코멘트를 달아, 머지하려는 사람이 그 자리에서 보게 한다.
4. **Claude Code 쪽 기능에 기댄다.** 세션 사이 메시지에 읽음 표시가 생기면 풀린다. devbrew 밖의 일이라 여기서 할 수 있는 것은 요청뿐이다.

## 관련

- 로드맵 `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief`
- `plugins/spec-distill/references/conducting.md` 의 "다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다" 문장

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-16 · 라운드 1 의 답

이건 이 이슈가 뭔지 알려줘 둘다하는게 좋은지고

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-16 · 라운드 2 의 답

445하는 세션이 있어

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-16 · 라운드 2 의 답

방향을 전달하는거도 이번 이슈에 들어가 있나

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-16

지금 소통은 서로 어떻게하고 있지?
내생각은 지휘자끼리 소통하고 지휘자가 자기 담당자들과 소통하고 이게 좋지 않을까 수평 수직 소통이 있는거지 그리고 수평 소통에서 말주고 받았다 이게 필요
그리고 방향이라는건 뭐야 지금 다루는건 서로 전달하는거 말하는거 맞지? 뭔가 가정하거나 글보고 짐작하거나 있어?

## 2. 질문 전체

(라운드마다 블록 하나 — 답하지 않은 질문도 남긴다. **«당신이 답한 것» 줄과 «사용자가 적은 말» 칸만 사용자의 말이다** —
 질문 문구 · 선택지 · 내가 읽은 것은 저자가 쓴 것이다. 리뷰는 이 구분으로 정답을 가른다.
 «기타» 로 적은 말이나 「아니다」 뒤에 덧붙인 말이 있으면 그 풀이 줄 끝에 ` — 사용자가 적은 말: 「…」` 를 붙인다 — 이 칸도 사용자의 말이다.
 두 칸의 값은 `seed_review_log.py one-line` 을 통과시켜 **한 줄로** 적는다 — 여러 줄 답이 풀이 줄 모양의 줄을 만들지 못하게 한다.
 «당신이 답한 것» 줄의 괄호 표시는 출처다 — `(라벨)` 은 선택지 라벨을 골랐다, `(적음)` 은 직접 적었다, `(라벨 · 적음)` 은 둘 다이고 고른 라벨을 앞에 적는다. 「라벨」 이 붙은 답은 사용자가 고른 모델 문장이다. 풀이 줄의 「고름」 · 「고르지 않음」(풀이를 확인했는가)과 다른 축이고, 추가 라운드 승인의 `label` · `typed` 와 같은 뜻이다.)

### 라운드 1

- 물은 것: 이번 일로 무엇이 풀리면 되나요? (여러 개 고를 수 있습니다)
  - 선택지: 받았는지 안다 / 나중 세션도 안다 / 쉬는 세션을 안 깨운다 / 머지 전에 걸린다
  - 당신이 답한 것 (라벨): 받았는지 안다
- 물은 것: 이슈의 후보 넷 가운데 계속 검토할 것은 어느 것인가요? 제 생각은 '레포에 적기'를 중심에 두고 나머지를 보조로 쓰는 쪽입니다. (여러 개 고를 수 있습니다)
  - 선택지: 레포에 적기 / 답장으로 확인 / 열린 PR 에 알리기 / Claude Code 기능 요청
  - 당신이 답한 것 (라벨): 답장으로 확인
- 물은 것: 이슈 #445(CLAUDE.md 의 원칙이 이미 열린 브랜치의 세션에 닿지 않는다)와 함께 풀까요?
  - 선택지: 434 만 따로 / #445 와 함께
  - 당신이 답한 것 (적음): 이건 이 이슈가 뭔지 알려줘 둘다하는게 좋은지고
- 물은 것: 이 알리는 방법은 누가 쓰는 것으로 잡을까요?
  - 선택지: 어느 세션이든 / 지휘자만
  - 당신이 답한 것 (라벨): 지휘자만

### 라운드 2

- 물은 것: #445 는 CLAUDE.md 원칙이 열린 브랜치의 일꾼 세션에 늦게 닿고, 팀 규칙이 전체 원칙으로 올라가는 길도 없다는 이슈입니다. 이번에 고르신 방향(답장으로 확인)과는 손대는 자리가 달라 따로 가기를 권합니다. 어떻게 할까요?
  - 선택지: 따로 간다 (권장) / 함께 한다
  - 당신이 답한 것 (적음): 445하는 세션이 있어
- 물은 것: 한 줄 답장을 청했는데 답이 없는 세션은 어떻게 할까요?
  - 선택지: hc 로 다시 넣는다 / 사용자에게 목록만
  - 당신이 답한 것 (라벨): hc 로 다시 넣는다
- 물은 것: 지휘자가 방향을 알릴 대상은 누구인가요? 12월 9일에는 이 컴퓨터의 다른 세션 13곳 전부에 보냈습니다.
  - 선택지: 모든 세션 / 다른 리더 세션만
  - 당신이 답한 것 (적음): 방향을 전달하는거도 이번 이슈에 들어가 있나
- 확인 질문: 라운드 1 의 풀이
  - 내가 읽은 것: 「이번에 풀 문제는 보낸 쪽이 누가 받았는지 아는 것 하나이고, 나중 세션 · 깨우지 않기 · 머지 전 차단은 이번 범위가 아니다.」 — 고름
  - 내가 읽은 것: 「해결 방향은 알림에 한 줄 답장을 청해 받은 세션을 가리는 것이고, 레포에 적기 · PR 코멘트 · 기능 요청은 이번에 검토하지 않는다.」 — 고름
  - 내가 읽은 것: 「이 절차는 로드맵을 이끄는 지휘자의 절차로 conducting.md 에 둔다.」 — 고름

### 라운드 3

- 물은 것: 지휘자가 방향을 알릴 대상을 이번 절차에서 정해 둘까요? (12월 9일에는 이 컴퓨터의 다른 세션 13곳 전부에 보냈습니다)
  - 선택지: 모든 세션 / 다른 리더 세션만 / 정해 두지 않는다
  - 당신이 답한 것 (라벨): 정해 두지 않는다
- 확인 질문: 라운드 2 의 풀이
  - 내가 읽은 것: 「#445 는 다른 세션이 맡고 있으니 이번 일은 434 만 다룬다.」 — 고름
  - 내가 읽은 것: 「답이 없는 세션에는 hc 로 그 세션 입력창에 다시 넣고, 쉬던 세션이 깨어나는 것은 감수한다.」 — 고름

### 라운드 4

- 물은 것: 지휘자와 자기 담당자 사이(수직)는 지금 있는 방식을 그대로 둘까요? 지금은 일하는 중에 보낸 방향 고침만 담당자가 결과 파일에 '받은 고침' 한 줄로 확인하고, 그 밖의 글은 따로 확인을 받지 않습니다.
  - 선택지: 그대로 둔다 / 같이 손본다
  - 당신이 답한 것 (라벨): 그대로 둔다
- 확인 질문: 2026-12-16 사용자가 먼저 한 말(수평 · 수직 소통)의 풀이
  - 내가 읽은 것: 「세션 사이 소통은 지휘자끼리의 수평 소통과 지휘자와 자기 담당자 사이의 수직 소통 둘로 나눈다.」 — 고름
  - 내가 읽은 것: 「이번에 더할 것은 지휘자끼리 말을 주고받았다는 확인이고, 다른 로드맵의 담당자에게는 그 지휘자가 수직으로 전한다.」 — 고름
  - 내가 읽은 것: 「다루는 것은 방향이라는 특정 내용이 아니라 지휘자끼리 글을 전하고 받았음을 확인하는 일이다.」 — 고름

### 라운드 5

- 물은 것: 지휘자가 다른 지휘자에게 처음 알릴 때 무엇으로 보낼까요? (답이 없으면 hc 로 다시 넣는 것은 이미 정하셨습니다)
  - 선택지: 세션 메시지 먼저 / 처음부터 hc / 지휘자가 그때 고른다
  - 당신이 답한 것 (라벨): 세션 메시지 먼저

## 3. 긴 초안

1. 일어난 일 — 2026-12-09, 한 로드맵의 지휘 세션이 정한 방향(말하기 지침 걷어내기)을 같은 컴퓨터의 다른 세션 13곳에 세션 사이 메시지로 보냈다. 보낸 쪽이 본 것은 13건 모두 받은함에 들어갔다는 것뿐이고, 읽었는지는 알 수 없었다(거절 · 붙잡힘만 알림이 온다).
2. hc read 로 13개 터미널 화면을 읽어 5곳에서만 알림 글이 보였다. 나머지 8곳은 안 읽은 것인지 접혀서 안 보이는 것인지 가를 수 없었다 — 화면 읽기는 수신 확인 수단으로 모자랐다.
3. 그 8곳에 hc send 로 같은 글을 입력창에 직접 넣었다. 반드시 읽히지만 쉬던 세션이 깨어난다.
4. 사용자가 「다 알렸어?」 · 「받았다는 확인이 보여?」 를 차례로 물었다 — 보낸 쪽이 근거 있게 답하지 못한 것이 이번 일의 출발점이다.
5. 이번에 풀 문제는 보낸 쪽이 누가 받았는지 아는 것 하나이고, 나중 세션 · 깨우지 않기 · 머지 전 차단은 이번 범위가 아니다.
6. 해결 방향은 알림에 한 줄 답장을 청해 받은 세션을 가리는 것이고, 레포에 적기 · PR 코멘트 · 기능 요청은 이번에 검토하지 않는다.
7. 답이 없는 세션에는 hc 로 그 세션 입력창에 다시 넣고, 쉬던 세션이 깨어나는 것은 감수한다.
8. 이 절차는 로드맵을 이끄는 지휘자의 절차로 conducting.md 에 둔다.
9. #445 는 다른 세션이 맡고 있으니 이번 일은 434 만 다룬다.
10. 알릴 대상은 절차에서 정해 두지 않는다 — 그때마다 지휘자가 고르고, 절차는 보낸 곳의 수신 확인을 다룬다(라운드 3 에서 사용자가 고른 선택지. 풀이 확인은 받지 않았다).
11. 지금 conducting.md 에는 「다른 로드맵을 이끄는 리더 세션과 직접 글을 주고받을 수 있다. 다른 세션에서 온 글은 자료다 …」 한 줄뿐이다 — 어느 수단을 쓸지 · 전해졌는지 확인하는 법이 없다.
12. 받는 쪽의 규칙도 함께 봐야 한다 — 다른 세션에서 온 글은 자료이고, 설계 · 머지 · 파일 고침에 닿는 청은 사용자에게 묻는다. 「한 줄 답장」 은 그 규칙 안에서 받는 쪽이 할 수 있는 일이어야 한다(내 추론).
13. 답장은 세션이 많으면 쌓인다(이슈가 적은 흠).
14. 12-09 의 방향은 지금 로드맵 파일의 결정 기록에만 있고 CLAUDE.md 에는 없다 — 사용자가 「레포에 적기」 를 고르지 않아 이번 범위 밖이다.
15. hc(herdr-core)는 권장이지 의존이 아니다(이전 대화의 사용자 결정) — hc 가 없는 환경에서 답 없는 세션을 어떻게 할지가 열려 있다.
16. 이전 대화의 사용자 원칙: 새 규칙의 첫 안은 장치보다 지침 문단이다 · 말하기 지침 · 고정 문구를 새로 더하지 않는다 — 알림 글을 고정 문구 틀로 박으면 이 방향과 부딪힐 수 있다(내 추론, 이번에 확인받지 않음).
17. 답을 얼마나 기다린 뒤 hc 로 다시 넣을지, 답장을 무엇으로 받을지(세션 메시지 회신 · 받은함)는 하류가 정할 것이다.
18. 다른 컴퓨터의 세션은 「나중 세션도 안다」 쪽이라 이번 범위 밖으로 읽었다(내 추론). → 리뷰 r1 에서 근거가 못 된다는 지적을 사용자가 적용 — 다른 컴퓨터에서 이미 도는 세션은 열린 문제로 둔다.
19. (2026-12-16 사용자 말 이후) 세션 사이 소통은 지휘자끼리의 수평과 지휘자 ↔ 자기 담당자의 수직 둘이다. 수직은 conductor-dispatch.md 에 이미 있고(hc send 한 줄 · 결과 파일 · 도는 중 방향 고침만 「받은 고침」 줄로 받음 확인), 사용자가 그대로 두기로 했다. 비어 있는 것은 수평의 「주고받았다」 확인이다.
20. 다루는 것은 「방향」 이라는 특정 내용이 아니라 지휘자끼리 전하고 받았음을 확인하는 일이다. 전달도 범위에 든다(리뷰 r1 D1.1 채택).
21. 처음 알림은 세션 사이 메시지로 보내고, 답이 없는 지휘자에게만 hc 로 다시 넣는다(라운드 5 선택지 — 풀이 확인은 받지 않음).
22. 수직의 「받은 고침」 줄이 수평 확인의 본보기가 될 수 있다 — 내 의견이고 사용자와 정하지 않았다.
23. hc 가 없는 환경 항목은 지운다 — 2026-12-05 사용자 결정으로 devbrew 전체가 herdr 필수(리뷰 r1 지적, 사용자 적용).
24. 12-09 의 13곳이 지휘자였는지 담당자였는지는 이슈에 없어 모른다.
25. 세션 사이 메시지가 다른 컴퓨터의 세션까지 닿는지는 확인하지 못했다. hc 는 다른 기계로 보낼 수 있다는 기록이 conductor-remote.md 에 있다.

### 이름 조회

없음

## seed 에서 덜어 낸 것

| 항목 | 기준 | 원문 위치 | 되살림 |
|---|---|---|---|
| 12-09 의 방향이 로드맵 결정 기록에만 있고 CLAUDE.md 에는 없다 | 범위 밖 — 사용자가 「레포에 적기」 를 고르지 않음 | `## 3` 14 | |
| 수직의 「받은 고침」 줄을 수평 확인의 본보기로 삼자는 내 의견 | 하류가 정할 것 | `## 3` 22 | |
| 출처: GitHub 이슈 #434 · 로드맵 2026-11-29-obvious-tradeoff-text-brief | 출처 링크 | `## 1` | |

## 4. 비평과 냉독

### 라운드 1 — 탐지 1 (doc-critic)

> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: premature_closure
>   anchor: "#__doc__"
>   disposition: decide
>   summary: "The user asked whether getting the direction out to the sessions is part of this issue, and that question was never answered. The seed then closes it by saying the procedure only covers checking receipt, so it never says which channel the first notice goes through."
>   evidence: "Issue body: \"전해졌는지 확인하는 방법도, 세션 메시지와 hc 가운데 어느 쪽을 쓸지도 없다.\" / title: \"여러 세션에 방향을 알릴 때 확실히 전하는 방법 정하기\" / user's typed answer in round 2: \"방향을 전달하는거도 이번 이슈에 들어가 있나\" / round 3 only asked about who to notify (\"지휘자가 방향을 알릴 대상을 이번 절차에서 정해 둘까요?\"), and the user picked the label \"정해 두지 않는다\". / seed: \"알릴 대상은 절차에서 정해 두지 않는다 — 그때마다 지휘자가 고르고, 절차는 보낸 곳의 수신 확인을 다룬다.\" and \"어느 수단을 쓰는지와 전해졌는지 확인하는 법은 없다\" (it records the gap but never says whether this work fills it)"
>   replacement: "Ask the user whether this work also sets how the first notice goes out (for example, send it first as a session message and re-send through hc only to sessions that don't reply). Write the answer into the seed with the user's confirmation. If the user leaves the channel to the conductor, say that in the seed and add the sentence answering the user's question (sending the direction is or isn't in scope)."
>   if_unfixed: "The user's question about whether sending the direction is in scope stays unanswered. The plan writes a procedure that covers only receipt checking, so the channel choice the issue calls missing is left out of conducting.md again."
> - ref: c2
>   layer: 1
>   category: unfounded_addition
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "The open item about what to do when hc isn't installed rests on an earlier decision that hc is only recommended. The user later decided that all of devbrew requires herdr, so the item raises a question the user didn't ask, on a basis that has been overturned."
>   evidence: "seed: \"hc 는 권장이지 의존이 아니라는 이전 결정이 있어, hc 가 없는 환경에서 답 없는 세션을 어떻게 할지는 열려 있다.\" / round 2: the user picked the label \"hc 로 다시 넣는다\" with no condition / repo: plugins/spec-distill/dependencies.md:30 \"herdr-core(`hc`) — 권장.\" (current state) / later user decision: docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md:15 \"devbrew 전체가 herdr 를 필수로 하고, herdr 없이 도는 대체 경로는 걷어 내 길을 하나로 한다. (사용자 확인) … 지금 레포에서 herdr 는 권장 의존이고 없으면 하위 agent 로 대신 도는데, 이번 결정은 그것을 뒤집는다.\""
>   edit_scope: "#__doc__"
>   if_unfixed: "The plan may design a fallback for setups without hc, even though the user never asked for one and the decision to make herdr required for all of devbrew points the other way."
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 1 — codex

> findings:
>   - agent: codex-reviewer
>     ref: x1
>     layer: 1
>     category: inference_as_decision
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 알릴 대상을 미리 정하지 않겠다는 답을 지휘자가 매번 직접 고른다는 결정으로 넓혔다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: 알릴 대상은 절차에서 정해 두지 않는다 — 그때마다 지휘자가 고르고, 절차는 보낸 곳의 수신 확인을 다룬다.
>     replacement: 알릴 대상은 절차에서 정해 두지 않는다. 절차는 보낸 곳의 수신 확인을 다룬다.
>     if_unfixed: 사용자가 알릴 대상을 지정하는 경우에도 지휘자가 직접 골라야 한다고 읽힐 수 있다.
>   - agent: codex-reviewer
>     ref: x2
>     layer: 1
>     category: premature_closure
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 나중에 시작하는 세션을 제외한다는 결정으로 다른 컴퓨터에서 이미 실행 중인 세션까지 범위 밖으로 처리했다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: "| 다른 컴퓨터의 세션은 이번 범위 밖으로 읽음 | 자명 — 범위 풀이(나중 세션 제외)가 덮는다 | `## 3` 18 | |"
>     replacement: 다른 컴퓨터에서 이미 실행 중인 세션까지 수신 확인을 다룰지는 정하지 않았다.
>     if_unfixed: 다른 컴퓨터에서 이미 실행 중인 세션의 수신 확인이 사용자 결정 없이 검토 대상에서 빠진다.
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 1 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
>   - f: f2
>     verdict: confirm
>   - f: f3
>     verdict: confirm
>   - f: f4
>     verdict: confirm
> added: []
> ```
>
> I confirmed all four findings and found nothing new to add.
>
> - **f1, confirmed.** In round 3 the user picked the label 「정해 두지 않는다」. The confirmed readings in the audit don't include 「그때마다 지휘자가 고르고」. The seed itself says the reading was never confirmed: 「알릴 대상을 정해 두지 않는다는 것은 사용자가 고른 선택지이고, 풀이 확인은 받지 않았다」. Even so, the body states it as settled. That is a guess written up as a decision.
>
> - **f2, confirmed.** The table gives the reason for dropping other-computer sessions as 「범위 풀이(나중 세션 제외)가 덮는다」. That doesn't cover a session that is already running on another computer. The issue lists 「다른 컴퓨터의 세션」 apart from 「나중에 새로 뜨는 세션」, and the user never ruled on it. So the scope was closed early, with a reason in the table that doesn't hold.
>
> - **f3, confirmed.** In round 2 the user asked 「방향을 전달하는거도 이번 이슈에 들어가 있나」. Round 3 asked only whom to notify, so the user's question was never answered. The seed then closes it by saying 「절차는 보낸 곳의 수신 확인을 다룬다」. The issue says the guide also lacks 「세션 메시지와 hc 가운데 어느 쪽을 쓸지」. Only the user can settle this, so `decide` is the right handling. It shares a sentence with f1 but is a separate defect, so I did not mark them as the same.
>
> - **f4, confirmed.** In round 2 the user picked 「hc 로 다시 넣는다」 with no condition. The seed's open item rests on 「hc 는 권장이지 의존이 아니라는 이전 결정」. plugins/spec-distill/dependencies.md:30 still says 「herdr-core(`hc`) — 권장」 (current repo state). docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md:15 records a later user-confirmed decision that 「devbrew 전체가 herdr 를 필수로 하고 … (사용자 확인) … 이번 결정은 그것을 뒤집는다」. So the seed treats a decision that has since been reversed as still current, and opens a question the user never asked. `fix` fits. This finding has `replacement: null`. A suggested text: either remove the open item about setups without hc, or reword it to say that the later decision makes herdr required for all of devbrew.
>
> No defects added.

### 라운드 2 — 탐지 1 (doc-critic)

> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: unfounded_addition
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "초안은 처음 알림을 세션 메시지로 보내는 까닭으로 「쉬는 지휘자를 깨우지 않는다」를 붙였습니다. 그런데 사용자는 깨우지 않기를 이번에 풀 목표로 고르지 않았고, 초안의 다른 문장도 그것을 범위 밖이라고 적고 있습니다."
>   edit_scope: "#__doc__"
>   evidence: "seed: 「처음 알림은 세션 사이 메시지로 보내 쉬는 지휘자를 깨우지 않고, 답이 없는 지휘자에게만 hc 로 다시 넣는다.」 / seed: 「나중 세션 · 깨우지 않기 · 머지 전 차단은 이번 범위가 아니다. (사용자 확인)」 / 라운드 1 «당신이 답한 것 (라벨): 받았는지 안다»(「쉬는 세션을 안 깨운다」는 고르지 않음) / 라운드 5 «당신이 답한 것 (라벨): 세션 메시지 먼저»(까닭은 고르지 않음)"
>   replacement: "목적을 말하는 구절을 빼고, 사용자가 고른 것만 적는다. 「처음 알림은 세션 사이 메시지로 보내고, 답이 없는 지휘자에게만 hc 로 다시 넣는다.」 깨우지 않는다는 효과를 남기려면 저자의 관찰로 적는다. 예: 「세션 메시지는 쉬는 세션이 다시 움직일 때 읽힌다(이슈 본문)」."
>   if_unfixed: "다음 단계가 이 문장을 「쉬는 지휘자를 깨우지 않아야 한다」는 요구로 읽을 수 있습니다. 그러면 사용자가 범위 밖으로 둔 목표가 설계 조건으로 되살아나고, 같은 문서 안에서 범위 문장과 부딪힙니다."
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 2 — codex

> findings: []
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 2 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
> added: []
> ```
>
> f1 은 실제 결함으로 판단해 그대로 인정했고, 처분은 `fix` 를 유지합니다. 근거는 다음과 같습니다.
>
> - **목적 구절이 비어 있다.** 라운드 5 에서 사용자는 「세션 메시지 먼저」 라벨만 골랐고, 그렇게 하는 까닭은 고르지 않았습니다. 초안의 다시 검증할 것 목록도 「처음 알림을 세션 메시지로 보낸다는 것은 사용자가 고른 선택지이고, 풀이 확인은 받지 않았다」 고 스스로 적고 있습니다. 그러니 「쉬는 지휘자를 깨우지 않고」 라는 목적 구절은 원문에 근거가 없습니다. 그 문장에는 「(사용자 확인)」 표시도 없습니다.
> - **사용자가 범위 밖으로 둔 목표다.** 라운드 1 에서 사용자는 「쉬는 세션을 안 깨운다」 를 고르지 않았습니다. 초안도 「나중 세션 · 깨우지 않기 · 머지 전 차단은 이번 범위가 아니다. (사용자 확인)」 라고 적었습니다. 라운드 3 에서는 「쉬던 세션이 깨어나는 것은 감수한다」 를 골랐습니다. 목적 구절은 이 세 자리와 같은 문서 안에서 부딪힙니다.
> - **처분.** 닫힌 자리를 다시 여는 일이라 `fix` 가 맞습니다. 올릴 근거는 없습니다.
>
> 나머지 문장도 원문, «당신이 답한 것» 줄, 결정 문구와 하나씩 대조했습니다. 원문의 요구 가운데 초안에도 덜어 낸 것 표에도 빠진 것은 찾지 못해서 새로 더한 지적은 없습니다. `<diff>` 를 받지 않았으므로 이 변경이 결함을 도입했는지는 판단하지 않았습니다.

### 라운드 3 — 탐지 1 (doc-critic)

> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 3 — codex

> findings: []
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 3 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts: []
> added: []
> ```
>
> 판단할 finding 이 없었고, 새로 낼 결함도 찾지 못했다. 0건이 결과다.

## 5. degrade

## 6. 리뷰 결정
- D1.1 · r1 · adopt · 7c0f5fba#r1.2 · "고친다 — 전달 범위 답하기" — The user asked whether getting the direction out to the sessions is part of this issue, and that question was never answered. The seed then closes it by saying the procedure only covers checking receipt, so it never says which channel the first notice goes through.

- 편집 · r2 · 덩어리 1 · 그대로 둔다 · "2번 그대로 둔다 (권장), 셋 다 그대로 둔다" —

- 편집 · r2 · 덩어리 2 · 그대로 둔다 · "2번 그대로 둔다 (권장), 셋 다 그대로 둔다" —

- 편집 · r2 · 덩어리 3 · 그대로 둔다 · "2번 그대로 둔다 (권장), 셋 다 그대로 둔다" —

- 편집 · r3 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —
- docreview 계수 — spec-distill-59ec298a/2026-12-15-session-notice-delivery-inten-5f7df23c435f21da r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-session-notice-delivery-inten-5f7df23c435f21da r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-session-notice-delivery-inten-5f7df23c435f21da r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0

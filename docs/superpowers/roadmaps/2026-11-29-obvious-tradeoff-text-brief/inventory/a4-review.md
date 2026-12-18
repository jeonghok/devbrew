# a4 — 문서 리뷰 · 로드맵 skill · 공통 문서 — 조사 결과

- 읽은 파일 23개 · 약 3,906줄 / 다 읽지 못한 파일: 없음 (spec-review SKILL 879줄 · qg README 560줄 · spec-distill README 455줄은 나눠 읽었다)
- 종류별 건수: 1: 16 · 2: 54 · 3: 50 · 4: 75 · 5: 10 · 6: 96 · 7: 11 (합 312행)
- 판정별 건수: 걷음 76 · 줄임 161 · 남김-보안 14 · 남김-기계 13 · 남김-알림 9 · 모름 39
- 눈에 띈 것:
  - 가장 큰 덩어리는 spec-review SKILL 이다(94행). 사람에게 내는 `[spec-distill] …` 고정 줄이 35행이고, 그 가운데 「플러그인 루트 미해석 — … 리뷰 없이 끝났다 — … 검토를 요청하라」 펜스 첫 줄 하나가 20자리에 똑같이 박혀 있다. 「그대로 보인다」 지시도 19행이다. 대부분은 실패를 알리는 줄이라 「줄임」(알림 동작은 두고 글자만 뗀다)으로 적었다. 고정 줄 다수는 bash 펜스의 `echo` 라서, 걷어내려면 펜스 코드를 고쳐야 한다.
  - reviewing-document.md 8단계(와 spec-review `## 게이트` 의 같은 글)는 질문 글을 만드는 장치 한 벌이다. 「본문 · 상태 · 덧줄 · 전문」 을 엔진 글자 그대로 싣기, 라벨 규약(1–5 낱말 · 같은 라벨 금지 · 「대체안 미작성 N건」), 선택지 설명 칸, 「줄일 때의 규칙 넷」, 설명 110자 기준, 「(권장)」 꼬리 떼기가 들어 있다. 동작과 무관해 거의 「걷음」 이다. 같은 장치의 엔진 쪽(`docreview_state.py` 의 `ask-material` · `gate --render` 첫 줄 · `APPROVE_WITH_OPEN` · `DEVBREW_DOCREVIEW_ASK_WIDTH`)은 스크립트 구역에 있다.
  - 예상 밖: 공통 글쓰기 규칙이 spec-review 의 다음 세션 줄(writing-plans 로 넘기는 고정 지시문, 771행) 안에 「사람에게 쓰는 글 규칙(…첫 줄에 상태, 끝에 할 일…)을 지킨다」 로 숨어 있다. doc-critic · doc-critic-web · doc-recritic 은 리뷰어에게 「summary · if_unfixed · replacement 는 게이트에 그대로 실린다 — 쉬운 말로, 내부 번호 없이」 라고 시킨다. 하위 agent 를 통해 같은 규칙을 화면에 싣는 길이다.
  - 걷어낸 것을 되살리는 저자용 규칙: `CLAUDE.md:24`(플러그인 글은 plain-language.md 를 따른다) · `docs/plugin-authoring.md:19`(진입 skill 이 있으면 references/plain-language.md 링크를 두고 사전 검사 줄이 싣는다 — `shared/entry/entry_preflight.py:208` 이 이 경로를 읽는다) · `plugin-authoring.md:16`(진입 skill 꼴의 본보기가 spec-review — 고정 문구로 가득한 그 꼴을 새 skill 이 베낀다). `docs/testing.md` 의 「글을 무는 확인」 은 화면 글 지시도 「행동을 정하는 문장」 으로 잠글 수 있는 일반 규칙이다. 반대로 62행 · 97행은 질문 표 · 보고 첫 줄 · 마지막 글 글자 잠금을 막는다 — 그래서 「모름」 으로 적었다. spec-distill README 109행은 화면 문면을 잠그는 테스트 여섯 개의 이름을 적고 있다.
  - 판정 기준이 맞지 않던 자리: ① 스크립트가 아니라 모델이 화면 글자를 다시 읽고 갈래를 가르는 곳이 있다 — `머지 뒤 할 일:`(pr-merge 116 → 11) · 「로드맵 폴더 · 상태 파일을 커밋했다」 줄(roadmap-draft 펜스 → pr-merge 1) · `질문 줄:` · `번호 대조 경고 N개`(spec-review 150 → 게이트). 이것들은 「남김-기계(읽는 쪽이 모델)」 로 적었다. ② 「리뷰 없이 끝났다 — … 검토를 요청하라」 복귀 문장은 사용자에게 보이는 줄이면서 모델에게 다음 할 일을 시키는 지시이기도 하다. ③ 확인한 기계: `docreview_state.py` 는 추가 라운드 승인 라벨을 글자로 견주지 않는다(빈 값만 거른다, 1071행). 그래서 「추가 라운드 1회 열기」 등은 글자를 뗄 수 있다. `docreview_route.py` 는 「대체안 없음 — 그냥 뺀다」 를 파싱하지 않고 그대로 넘긴다(515행). 「[모델 등급] …」 줄은 읽는 스크립트를 찾지 못했다. `ask-head` 질문 머리는 기계가 읽는다 — `conductor_ledger.py` 가 세션 기록에서 그 머리로 답을 찾는다(1088행 `NO_ANSWER`).

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| shared/style/plain-language.md:1 | `## 사람에게 쓰는 글` | 1 | 걷음 | 공통 글쓰기 블록의 제목 |
| shared/style/plain-language.md:2 | 이 절은 사용자에게 보이는 글(답변·보고·질문·선택지·경고·PR 본문·커밋)에만 적용한다… | 1 | 걷음 | 적용 범위 선언 |
| shared/style/plain-language.md:2 | 부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는… 이 블록은 낱말에만 | 1 | 걷음 | 다른 skill 위에도 낱말 규칙을 덧씌움 |
| shared/style/plain-language.md:3 | 처음 보는 사람이 한 번에 이해하게 쓴다. 번호·해시·필드 이름·내부 용어는…괄호 안에만 | 5 | 걷음 | 낱말 · 표기 지정 |
| shared/style/plain-language.md:3 | 지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다 | 5 | 걷음 | 낱말 지정 |
| shared/style/plain-language.md:4 | 순서: 첫 줄에 지금 상태…가운데에 이유·근거, 맨 끝에 사용자가 할 일 | 4 | 걷음 | 화면 글 순서 틀 |
| shared/style/plain-language.md:4 | 할 일은 기본 하나다 — 여럿이거나 함께(병렬로)…할 일이 없으면 없다고 쓴다 | 4 | 걷음 | 끝 문단 틀 |
| shared/style/plain-language.md:5 | 질문 하나에 결정 하나. 선택지 이름은 짧은 쉬운 말로, 설명에는… | 3 | 걷음 | 질문 · 선택지 꼴 |
| shared/style/plain-language.md:5 | 본문에 없던 주제를 선택지에서 꺼내지 않는다 | 3 | 걷음 | 선택지 규칙 |
| shared/style/plain-language.md:5 | 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 | 3 | 걷음 | 질문 글 꼴 |
| shared/style/plain-language.md:5 | 한쪽을 권할 때는 그쪽만 좋게 쓰지 않는다 — 질문에서도… | 3 | 걷음 | 추천 표시 규칙 |
| shared/style/plain-language.md:6 | 제목과 목록으로 나누되 표의 칸은 짧게 쓴다. 굵은 글씨는… | 4 | 걷음 | 모양 지정 |
| shared/style/plain-language.md:7 | 사용자가 알 필요 없는 글은 쓰지 않는다: 도구 호출 사이의 진행 설명… | 4 | 걷음 | 분량 지정 |
| shared/style/plain-language.md:7 | 확인해서 남은 것도 경고도 없으면 「이상 없음」 한 줄로 쓴다 | 6 | 걷음 | 고정 문구 |
| shared/style/plain-language.md:7 | 확인하지 못한 것·빠진 검사·셀 수 없는 것은 따로 한 줄씩…없는 것과 확인 못 한 것은 다르다 | 4 | 줄임 | 알림 — 숨기지 않는 것은 두고 「한 줄씩」 꼴만 뗀다 |
| shared/style/plain-language.md:8 | 판정·개수·공시 줄은 스크립트가 낸 쉬운 첫 줄을 그대로 쓰고, 자기 말로 다시 풀거나… | 2 | 걷음 | 원문 그대로 일반 규칙 |
| shared/style/plain-language.md:8 | 스크립트·subagent 가 낸 원문은 고치지 않는다 | 2 | 걷음 | reviewing-document:46 이 이 문장을 예외의 기준으로 인용한다 |
| shared/style/plain-language.md:8 | 스크립트가 풀어 두지 않은 오류에만 쉬운 설명을 앞에 붙이되 통과·실패는 말하지 않는다 | 4 | 걷음 | 화면 글 꼴 |
| shared/style/plain-language.md:9 | 사용자와 대화하는 언어로 쓴다. 코드·명령·고유명사…영어 그대로 둔다 | 5 | 걷음 | Claude Code 기본과 겹침 |
| shared/style/plain-language.md:9 | 커밋·PR은 그 레포의 규칙을 따르고, 없으면 대화 언어로 쓴다 | 5 | 걷음 | 낱말 · 언어 지정 |
| shared/style/plain-language.md:10 | 예) 전: `[미적용 fix] 3720b2b7#r1.1` → 후: 리뷰가 고치라고 한 곳 하나가… | 4 | 걷음 | 꼴 예시 |
| shared/style/plain-language.md:11 | 예) 전: (codex 정상 · 재비판 정상 · …) → 후: 이상 없음. | 4 | 걷음 | 꼴 예시 |
| CLAUDE.md:24 | 플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다. | 1 | 걷음 | 저자 규칙 — 남으면 새로 쓰는 skill 이 지침을 다시 단다 |
| CLAUDE.md:11 | 언어: 커밋 메시지의 설명과 PR 본문은 한국어로 쓴다. `type`·`scope` 는 영어다 | 5 | 모름 | 이 레포를 고치는 세션의 커밋 · PR 규칙 — 플러그인이 내는 화면 글이 아니다 |
| CLAUDE.md:23 | 레포 문서는 한국어로 쓴다. 영어는 식별자 · 고유명사 · … | 5 | 모름 | 산출물(레포 문서) 언어 — 화면 글이 아니다 |
| docs/plugin-authoring.md:19 | `plain-language.md # 진입 skill 이 있으면 둔다 — …심볼릭 링크. 사전 검사 줄이 이 글을 skill 글에 싣는다` | 1 | 걷음 | 저자 규칙 — 새 플러그인이 공통 지침을 싣게 한다(entry_preflight.py:208 이 이 경로를 읽는다) |
| docs/plugin-authoring.md:16 | 진입 skill 의 꼴(allowed-tools 한 줄 · ! 사전 검사 줄 · ## 진입 단계)은 …spec-review 를 본보기로 | 1 | 줄임 | 사전 검사(스위치 · 의존)는 남는다. 다만 본보기인 spec-review 가 고정 문구 · 그대로 보이기로 가득해, 베끼면 걷은 것이 다시 생긴다 |
| docs/plugin-authoring.md:21 | `scripts/ # …진입 사전 검사 스크립트(entry_preflight.py, shared/entry/ 정본의 심볼릭 링크)` | 1 | 모름 | 사전 검사가 지침 싣기와 스위치 공시를 함께 한다 — 지침 싣기만 떼야 한다 |
| docs/plugin-authoring.md:28 | 기본(센)에서 옮겼으면 고른 등급과 이유를…리뷰어 모델 알림 줄(…`[모델 등급] <agent>: <기본> → <고른 등급> — <이유>` 줄)에 보인다 | 6 | 줄임 | 알림 — 등급 변경 공시는 둔다. 줄 글자를 읽는 스크립트는 못 찾음 |
| docs/plugin-authoring.md:37-45 | 처분 앵커 `**처분** — consumer=… · fail-<open\|closed> · disclosure=<리터럴>` + test_dispatch_disposition.sh | 6 | 모름 | 락이 disclosure 리터럴의 실재를 잰다 — 그 리터럴이 화면 공시 문구인지 확인 못 함 |
| docs/plugin-authoring.md:59 | 새 파일 · 문면을 쓰기 전에 그 경로를 코퍼스로 삼는 락(`# guards:` 글롭 · 부재 스캔)을 찾는다 | 7 | 모름 | 문면 락 일반 규칙 — 화면 글 지시를 지우면 락이 RED 가 됨을 예고할 뿐 |
| docs/testing.md:26 | public interface · seam → …모델이 읽는 글 가운데 행동을 정하는 문장(「글을 무는 확인」 절) | 7 | 모름 | 글을 테스트 대상으로 삼는 근거 |
| docs/testing.md:59-64 | 글자를 그대로 대조하는 확인은 행동을 정하는 문장에 둔다 — 아래를 다 만족할 때만이다 | 7 | 모름 | 문구 락 일반 규칙 — 「첫 줄에 …」 · 「그대로 보인다」 도 「지우면 하는 일이 달라지는 문장」 으로 잠길 수 있어 걷은 지시가 락으로 남는 길 |
| docs/testing.md:62 | 이유 · 설명 · 예시 문장, 질문 표의 한 줄 전체, 보고 글의 첫 줄과 끝 문단은 들지 않는다 | 7 | 모름 | 반대 방향(화면 글 잠금을 막는다) — 남기는 쪽이 방향에 맞음 |
| docs/testing.md:77 | 문서가 보이는 예시와 틀(출력 꼴 · JSON 예 · 가리키는 경로) \| 구조 확인 | 7 | 모름 | 화면 「출력 꼴」 틀도 구조 확인으로 잠길 수 있음 |
| docs/testing.md:97 | 마지막 글의 글자를 정규식으로 무는 채점기는 쓰지 않는다 — 말만 바꿔도 깨진다 | 7 | 모름 | 반대 방향(글자 채점 금지) — 남기는 쪽 |
| docs/testing.md:111 | 끝에 요약 한 줄을 낸다 — `plugin-evals: <통과\|실패\|부분> · 케이스 …` | 6 | 모름 | 레포 개발 도구의 출력 — 플러그인 화면 글이 아니다 |
| docs/testing.md:116-117 | 요약 줄을 PR 본문에 싣는다 · 「평가를 돌리지 못했다 — 이유」 를 싣는다 | 6 | 줄임 | 알림 — 못 돌린 사실은 두고 문구를 뗀다(레포 개발 PR 본문) |
| docs/testing.md:36-41 | 설계문서에 `## 테스트할 자리` 절…표의 머리는 이렇다 `\| 자리 \| 확인할 동작 \| …` | 4 | 모름 | 설계문서(산출물) 표 꼴 — 승인받는 글이지만 화면 글은 아님 |
| docs/testing.md:44 | 설계문서 없이 가는 일은 같은 표를 PR 본문에 싣는다 | 4 | 모름 | PR 본문 꼴(레포 개발 규칙) |
| docs/testing.md:183-184 | 표를 먼저 만든다. 칸은 다섯이다…사용자에게 보여 승인…PR 본문에는 승인받은 표를 그대로 싣는다 | 4 | 줄임 | 승인받는 동작은 두고 칸 · 「그대로」 를 뗀다 |
| docs/testing.md:207-209 | (원문) confirm them with the user…Ask: "What's the public interface, and which seams…" | 3 | 모름 | 외부 원문 인용 — 위쪽 43행 「따로 묻지 않는다」 가 앞선다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:27 | 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면…그 줄들을 고치지 않고 사용자에게 보인다 | 2 | 줄임 | 스위치 공시(보안)는 두고 「고치지 않고」 만 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:27 | 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면…계속할까?` · 선택지 `계속한다` · `멈춘다` | 3 | 남김-보안 | 꺼 둔 기능을 다시 돌릴지 묻는 동의 |
| plugins/spec-distill/skills/spec-review/SKILL.md:27 | (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다) | 3 | 남김-보안 | 동의 질문의 추천 금지 |
| plugins/spec-distill/skills/spec-review/SKILL.md:32 | `[spec-distill] spec-review 사전 검사 실패 — <reason= 값>.` 과 `[spec-distill] 리뷰 없이 끝났다 — writing-plans 로…` | 6 | 줄임 | 알림 — 실패 · 리뷰 없음은 두고 글자를 뗀다. 복귀 문장은 모델에게 다음 할 일을 시키는 지시도 겸한다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:33 | `[spec-distill] spec-review 사전 검사 불가(정책) — disableSkillShellExecution 이…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:34 | `[spec-distill] spec-review 사전 검사 결과 없음 — 그 자리에 감시줄이 없다…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:39,57,135,164,179,227,281,297,309,343,460,488,516,571,621,661,686,696,734,828 | `echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를…멈춰 보고하라 — 리뷰 없이 끝났다…"` | 6 | 줄임 | 알림 — 같은 고정 줄이 20자리(펜스 코드) |
| plugins/spec-distill/skills/spec-review/SKILL.md:59,136 | `RETURN_MSG="[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를…"` | 6 | 줄임 | 알림 — 펜스가 내는 복귀 문장 글자 |
| plugins/spec-distill/skills/spec-review/SKILL.md:46 | rc 3 (`[devbrew-deps] 멈춤 …`) → 펜스 출력을 그대로 보이고 멈춘다 — 위 복귀 문장을 덧붙인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:47 | `[spec-distill] spec-review 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>).` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:61-88 | `[spec-distill] 진입 검사 실패(끔으로 친다) — 모듈 부재 / rc= / 출력이 계약…을 어긴다 / 검사기 자체가 실패` | 6 | 줄임 | 알림(펜스 출력 넷) |
| plugins/spec-distill/skills/spec-review/SKILL.md:102-104 | 펜스가 낸 `[spec-distill]` 줄(실패 사유 · advisory · 복귀 지시)을 **그대로** 한 단락으로 보이고 | 2 | 줄임 | 알림 — 「그대로 · 한 단락」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:105-106 | `PROCEED` 여도 `[spec-distill]` 줄(은퇴 스위치 공시)이 있으면 그대로 보인다 | 2 | 줄임 | 은퇴 스위치 공시는 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:137 | `echo "[spec-distill] 읽은 트리: 이 작업공간"` | 6 | 걷음 | 늘 같은 고정 줄 — 알림 아님 |
| plugins/spec-distill/skills/spec-review/SKILL.md:149 | `[spec-distill] 번호 대조 진입 검사가 실패했다(rc $be_rc) — --bundle 확인과 번호 대조 없이 리뷰한다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:150-151 | `질문 줄: 번호 대조 경고 1개: 검사 불가` · `번호 대조 경고 1개` | 6 | 남김-기계 | 이 skill 의 `## 게이트` 가 N 과 「질문 줄:」 뒤 글을 읽는다(읽는 쪽이 모델) |
| plugins/spec-distill/skills/spec-review/SKILL.md:157 | `bundle-entry: REFUSE` 면 펜스가 낸 `[spec-distill]` 줄들…을 그대로 보이고 게이트 없이 끝낸다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:157 | `PROCEED` 면 그 앞 줄들(읽은 트리 줄 · 번호 대조 출력)을 사용자에게 그대로 보이고 | 2 | 줄임 | 번호 대조 경고는 알림 — 「그대로」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:159 | 인자가 없으면 후보를…`AskUserQuestion` 으로 고르게 한다(추천을 달지 않는다 — 어느 문서를…) | 3 | 걷음 | 추천 표시 규칙만 — 고르게 하는 동작은 남는다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:173 | 펜스가 멈추면(그 사유를 그대로 보인다) 아래 「대상 부재」로 끝낸다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:186,189 | `[spec-distill] 상태 리졸버 부재 …` · `[spec-distill] 세션 상태 디렉토리를 특정할 수 없다 … 리뷰 없이 끝났다…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:209-212 | 게이트를 띄우지 않고 이 문면 그대로 끝낸다 `[spec-distill] current_spec '<path>' 부재 (…) — handoff 진행 안 함…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:233 | `[spec-distill] 리뷰 원장은 문서가 사는 레포(${doc_top})의 것을 쓴다 — 지금 작업 폴더의 레포…와 다르다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:239-263 | ledger-open 펜스 echo 다섯(세션 id 를 얻지 못해… · 상태 폴더를 쓸 수 없다… · 원장 자리를 열지 못했다… · 다른 세션(…)이 이 문서를 리뷰하고 있다 · 표지를 잡지 못했다) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:276 | 멈추고 `AskUserQuestion` 하나 — 「그만둠」/「이어 씀 — 표지를 내 것으로 바꾼다」 | 3 | 남김-보안 | 다른 세션의 리뷰를 넘겨받을지 |
| plugins/spec-distill/skills/spec-review/SKILL.md:276 | 「그만둠」을 권한다 | 3 | 남김-보안 | 넘겨받기 동의의 추천 |
| plugins/spec-distill/skills/spec-review/SKILL.md:276 | `[spec-distill] 다른 세션이 이 문서를 리뷰하고 있어 그만뒀다 — 리뷰 없이 끝났다…` 한 줄을 보이고 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:277 | `NO_SESSION` · `NO_DIR` · `ERROR` → 그 `[spec-distill]` 줄을 보이고 게이트 없이 끝난다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:333(+576,639,762) | `[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다… / …이 세션 것이 아니다… 「이어 씀」을 고른다.` | 6 | 줄임 | 알림(같은 블록 네 자리) |
| plugins/spec-distill/skills/spec-review/SKILL.md:415 | `[spec-distill] codex 게이트 입력 부재 — spec_path=… 이 라운드의 codex 축은 없이 간다.` | 6 | 줄임 | 알림 · 모델 지시를 겸함 |
| plugins/spec-distill/skills/spec-review/SKILL.md:421 | `[spec-distill] codex 산출물 경로를 비우지 못했다 — 지우지도 절단하지도 못했다…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:439 | `[spec-distill] codex 리뷰를 건너뛰었다 (reason: …) — 이번 리뷰는 Claude 만 봤다. 다른 모델의 시각이 없다 (degraded).` | 6 | 줄임 | 알림 — 빠진 검사 |
| plugins/spec-distill/skills/spec-review/SKILL.md:444-446 | 발화한 스위치는 아래 degrade 채널로 공시한다 | 4 | 남김-알림 | 스위치가 꺼 둔 검사를 숨기지 않음 |
| plugins/spec-distill/skills/spec-review/SKILL.md:468-473 | `[spec-distill] 프로필 내용을 읽지 못했다…` · `critic 출력 파일을 비우지 못했다…` · `…비우지 않았다 — STATE_DIR 도출 실패…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:485 | (명령이 실패하면 빈 값으로 두되 그 사실을 한 줄 알린다) | 4 | 줄임 | 알림 — 「한 줄」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:490,518 | `echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:498,526 | `[모델 등급] doc-critic: 센 → <고른 등급> — <이유>` 한 줄을 알린다 (doc-recritic 도) | 6 | 줄임 | 알림 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/spec-review/SKILL.md:548 | 렌더 첫 줄(상태와 경고)은 첫 호출 **앞 글**에 한 번 쓴다 | 4 | 줄임 | 알림 — 경고 보이기는 두고 자리 · 횟수 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:548 | 질문 본문은 엔진의 질문 재료가 낸 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고 | 2 | 걷음 | 엔진 글자 그대로 싣기 |
| plugins/spec-distill/skills/spec-review/SKILL.md:548 | 선택지 설명 · 줄일 때의 규칙 넷 · 기타 칸의 「전문」은 절차서 8단계대로…질문을 띄우기 직전마다 아래 질문 재료 펜스를 돈다 | 3 | 걷음 | 질문 글을 만드는 장치(ask-material 펜스 567-590 포함) |
| plugins/spec-distill/skills/spec-review/SKILL.md:551-555 | 1단계 선택지는 「추가 라운드 1회 열기」와 「진행 옵션으로」 둘뿐…「열기 / 열지 않음」 | 3 | 줄임 | 사용자가 라운드를 여는 동작은 둔다 — docreview_state.py 는 라벨을 글자로 견주지 않음(빈 값만, 1071행) |
| plugins/spec-distill/skills/spec-review/SKILL.md:556 | 고른 선택지는 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다 | 3 | 걷음 | 추천 꼬리 처리 — 엔진은 인용만 한다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:567 | `channel_lines` 에는 이 skill 의 다른 채널이 낸 경고 줄 전체를 글자 그대로 넣고 | 2 | 줄임 | 알림 — 경고를 전문 파일에 싣는 동작은 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:592 | 각 선택지 `label` 은 상태별 라벨 + `— <replacement 를 1–5 낱말로 압축>`…같은 라벨을 갖지 않는다 | 3 | 걷음 | 라벨 규약 |
| plugins/spec-distill/skills/spec-review/SKILL.md:592 | 부재 건수를 함께 공시한다(「대체안 미작성 N건」) | 6 | 걷음 | 라벨 규약에 딸린 공시 |
| plugins/spec-distill/skills/spec-review/SKILL.md:592 | 질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고 설명 괄호에만 쓴다 | 5 | 걷음 | 낱말 지정 |
| plugins/spec-distill/skills/spec-review/SKILL.md:592 | 승인 선택지 이름은 엔진 렌더의 「열린 지적 N개를 두고 진행」을 그대로 쓴다 | 3 | 줄임 | 열린 지적이 남았다는 알림은 둔다 — docreview_state.py:2202 가 글자를 내지만 답을 글자로 읽는 곳은 못 찾음 |
| plugins/spec-distill/skills/spec-review/SKILL.md:594-600 | 「미검증」 라운드 — 라벨의 정본은 엔진 출력이다…렌더 첫 줄이 그 공시를 맨 앞에…「다음:」 줄에…꼬리 | 6 | 줄임 | 알림 — 리뷰가 끝나지 않았다는 공시 |
| plugins/spec-distill/skills/spec-review/SKILL.md:602 | 다음 단계 질문의 두 줄 — 참고 목록 펜스보다 먼저…경고 줄과 「전문」 줄은…질문 재료 펜스를 한 번 더 돈다 | 4 | 줄임 | 알림 — 경고 줄은 두고 「전문」 줄 · 순서 장치는 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:604-605 | 참고(advisory) 목록 — 2단계 앞에서 한 번…아래 펜스를 한 번 돌리고 출력을 그대로 보인다 | 2 | 걷음 | 「그대로」 — 박제 · 계수 동작은 펜스에 남는다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:612-613 | 그 사실을 한 줄로 낸다 · 박제 · 계수가 실패하면 공시한 뒤 | 4 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:631-647 | advice 펜스 echo 다섯(`참고(advisory) 목록 없음 — … 2단계 게이트 앞 글에 싣는다.` 등) | 6 | 줄임 | 알림 — 「게이트 앞 글에」 자리 지정을 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:654 | 접는 줄(`… 외 K건`)이 있으면…`AskUserQuestion` 한 번 — 「참고 전부 보기」 · 「접은 채로 둔다」 | 3 | 걷음 | 보이는 분량만 정하는 질문 |
| plugins/spec-distill/skills/spec-review/SKILL.md:666-675 | advice-all 펜스 출력 꼴 `참고 전부 %d건` · `- [%s] %s — %s` (+ 실패 echo 둘) | 4 | 걷음 | 보이는 꼴 |
| plugins/spec-distill/skills/spec-review/SKILL.md:680 | 번호 대조 줄은 게이트 앞 글에 엔진 렌더 첫 줄 다음으로 그대로 다시 싣고, `질문 줄:` 뒤의 글을…그대로 잇고 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:680 | `질문 줄:` 이 있으면(경고가 있으면) 「이상 없음」·「경고 없음」을 쓰지 않는다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:682 | 2단계 질문 앞 글에…기각한 번호의 수와 목록을 아래 펜스 출력 그대로 싣는다 — 로드맵 속 위치 줄들 바로 앞에 | 2 | 줄임 | 되돌릴 수 있는 결정을 보이는 동작은 둔다 — 자리 · 「그대로」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:688 | `[spec-distill] 이 설계가 받지 않기로 한 번호를 셀 수 없다 — 스크립트가 실패했다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:692 | 로드맵 속 위치와 이웃 결정…출력을 게이트 앞 글의 맨 끝(질문 바로 앞)에 그대로 싣는다 | 2 | 걷음 | 자리 · 「그대로」 |
| plugins/spec-distill/skills/spec-review/SKILL.md:699 | `[spec-distill] 로드맵 속 위치를 보일 수 없다 — 스크립트가 실패했다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:707 | 이어 가는 게이트 — 「승인 — 이어서 계획 작성」 · 「수정 필요」 · 「멈춤」 | 3 | 줄임 | 승인 · 수정 · 멈춤 갈래는 둔다 — 라벨 글자를 읽는 스크립트 없음 |
| plugins/spec-distill/skills/spec-review/SKILL.md:707 | 부르지 않고 사유 한 줄 · 다음 세션 줄 · 손으로 커밋할 설계문서 경로…· 위치를 보이고 턴을 끝낸다 | 4 | 줄임 | 알림 — 보일 줄 목록을 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:707 | 「`/new` 후」…`/new` 와 다음 세션 줄 두 줄을 따로 입력하라는 안내 · 위치와 함께 보이고 | 4 | 줄임 | 턴을 끝내는 동작은 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:709 | 「승인 — 이어서 지휘자」 · 「수정 필요」 · 「멈춤」 | 3 | 줄임 | 갈래는 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:709 | writing-plans 줄을 「계획 agent 의 입력(지휘자가 넘긴다 — 지휘자 없이…칠 때만 친다)」 머리 아래 보인 뒤 | 4 | 걷음 | 고정 머리 |
| plugins/spec-distill/skills/spec-review/SKILL.md:709 | 사유 한 줄 · 지휘자 줄(…) · 손으로 커밋할 설계문서 경로 · 위치를 보이고 턴을 끝낸다…커밋한 뒤 두 줄을 입력하라고 알린다 | 4 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:711 | 후속 질문 하나로 갈래를 묻는다 — 「지적대로 고치기」 · 「컨텍스트 쌓기 다시 열기」 · 「직접 편집」 | 3 | 줄임 | 갈래는 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:713-714 | 「이 에픽 다시 설계」 를 더한다 · …라벨은 로드맵 에픽이면 「로드맵 다시 잡기」 다 | 3 | 줄임 | 갈래는 둔다 — 라벨 · 낱말 지정을 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:716 | 두 갈래 중 이번 지적에 맞는 쪽을 권한다 — 고르는 것은 사용자다 | 3 | 걷음 | 추천 규칙 |
| plugins/spec-distill/skills/spec-review/SKILL.md:724 | `declare-related` 가 rc 0 이 아니면(묶지 못했다) 엔진이 낸 사유를 그대로 보이고 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:724 | `## 결정 기록` 에 `- B<n> · 결정 · <YYYY-MM-DD> · 기각 되돌림 <번호> — 「<사용자가 적은 글 그대로>」` 한 줄 | 4 | 남김-기계 | 산출물 줄 — log-decision 이 쓰고 얼림 검사가 출처를 읽는다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:735-753 | 결정 줄 펜스 echo 일곱(`[spec-distill] 결정 줄을 쓰지 않았다 — … 손으로 쓰지 말고 이 사유를 보고하라.` 등) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:771 | 다음 세션 줄 `@<spec_path> 이 설계문서로 Skill superpowers:writing-plans 를 시작하라. confirmed 항목은…` | 6 | 모름 | 사용자가 다음 세션에 넣는 고정 지시문 — 화면 글이면서 다음 단계 입력 |
| plugins/spec-distill/skills/spec-review/SKILL.md:771 | 사람에게 쓰는 글 규칙(번호·해시는 내용을 문장으로 먼저 쓰고 괄호 안에, 첫 줄에 상태, 끝에 할 일…)을 지킨다 | 1 | 걷음 | 공통 지침이 다음 세션 넘김 글에 숨어 있다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:771 | 리뷰가 AC 마다 한 줄씩 AC1: 구현됨 — 근거 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 해 | 4 | 남김-기계 | check_bundle_coverage.py --impl 이 그 보고 파일을 읽는다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:771 | 옮겼을 때만 고른 등급과 이유를 한 줄 알린다 · 읽지 못하면…사유 줄을 보인다 · 경고를 사용자에게 보인다 | 4 | 줄임 | 알림 — 「한 줄」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:774-775 | `[spec-distill] 다음 세션 줄을 만들 수 없다 — <사유>. 설계문서: <spec_path 값>…아래 문장을 그대로 붙여 넣어…` + 나머지 문장을 그대로 보인 뒤 멈춘다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:775-776 | 「`/new` 후」 는 첫 줄 `/new` 와 이 줄을 노출하고, 두 줄을 따로 입력하라는 안내와…절대경로를 함께 낸다 | 4 | 줄임 | 보일 것 목록 · 꼴 |
| plugins/spec-distill/skills/spec-review/SKILL.md:778 | 둘째 줄은…`/spec-distill:epic-conductor <roadmap 절대경로>` · 머리 아래 그대로 · `[spec-distill] 다음 세션 줄을 만들 수 없다 — …인자 없이 부르면…` | 4 | 줄임 | 명령 줄은 동작 — 머리 · 실패 문구 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:780 | 「지휘자 아래 — 승인 질문 하나」 셋 — 「승인 — 계획 담당자에게」 · 「수정 필요」 · 「멈춤」 | 3 | 줄임 | 갈래는 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:780 | 승인 줄 기록(고른 선택지 원문)과 그 에픽 worktree 의 커밋 | 2 | 모름 | 고른 라벨 원문을 기록 — 지휘자 · relay-checker 가 읽을 수 있음, 확인 못 함 |
| plugins/spec-distill/skills/spec-review/SKILL.md:780 | 질문 글은 `conductor_ledger.py ask-head --human "spec 승인" …` 가 낸 머리로 시작하고 | 4 | 남김-기계 | conductor_ledger.py record --human 이 세션 기록에서 그 머리로 답을 찾는다(1088행 NO_ANSWER) — 사람 승인 관문 |
| plugins/spec-distill/skills/spec-review/SKILL.md:787-790 | 게이트를 거치지 않는 예외 경로…면 명시적 advisory 단락을 동반한다 — 게이트-less silent 종료는 금지다 | 4 | 남김-알림 | 조용히 끝내지 않기 |
| plugins/spec-distill/skills/spec-review/SKILL.md:799-800 | 사용자가 진행을 고르면…이 펜스를 돌리고, 나온 `[spec-distill]` 줄을 그대로 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:806-816 | 미커밋 확인 echo 넷(`미커밋 확인 입력 부재…` · `대상 부재…` · `커밋 여부를 확인하지 못했다…` · `커밋되지 않은 변경…이 있다…`) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:824 | 펜스 앞에…같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/spec-review/SKILL.md:829-853 | 커밋 펜스 echo `[spec-distill] 커밋하지 않았다 — … 직접 커밋하라: …` 열하나 · `설계문서를 커밋했다 — …` | 6 | 줄임 | 알림 — `spec-commit:` 판결 줄은 이 skill 이 갈래를 가르는 기계 줄이라 따로 둔다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:848 | `git commit … -m "docs(spec): ${stem} 리뷰 결과"` | 6 | 모름 | 스크립트가 만드는 커밋 제목 — 모델 말 아님 |
| plugins/spec-distill/skills/spec-review/SKILL.md:862-863 | `fin.json` 의 `advisory[]` — …사람에게는 아래 렌더 첫 줄이 이 원문을 싣는다 | 4 | 모름 | 엔진 렌더 설명(글자는 스크립트 구역) |
| plugins/spec-distill/skills/spec-review/SKILL.md:866-871 | 렌더 첫 줄…`경고 N개:` 뒤에 advisory[] 의 사실을 전부(쉬운 줄로, 사유 토큰은 괄호에)…「경고 없음」…「이상 없음」…둘째 줄 | 4 | 모름 | 엔진(docreview_state.py) 렌더 꼴 설명 — 공시 내용은 알림, 꼴 · 「쉬운 줄」 은 지침 냄새 |
| plugins/spec-distill/skills/spec-review/SKILL.md:873-874 | 게이트 앞 글에는 이 첫 줄을 그대로 쓰고 advisory[] 원문을 다시 늘어놓지 않는다…그대로 잇고…개수를 더하지 않는다 | 2 | 줄임 | 알림 — 「그대로 · 늘어놓지 않음」 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:876 | 게이트를 띄우기 직전에 이 셋을 읽어 하나도 빠뜨리지 않고 게이트 앞 글에 쓰고 | 4 | 줄임 | 알림 — 빠뜨리지 않기는 두고 자리를 뗀다 |
| plugins/spec-distill/skills/spec-review/SKILL.md:876-877 | 승인 게이트 질문의 본문은 정본(`proceed-gate.md`)의 본문 규칙대로 싣는다 | 3 | 걷음 | proceed-gate.md(다른 구역)의 질문 본문 규칙으로 잇는 문장 |
| plugins/spec-distill/skills/spec-review/SKILL.md:877-878 | 셋 다 비었을 때만…「이상 없음」…「경고 없음」 — 채널을 실제로 읽었다는 주장이므로…번호 대조 경고가 있으면…쓰지 않는다 | 6 | 줄임 | 알림 — 읽지 않고 이상 없다고 하지 않기는 둔다 |
| shared/docreview/references/reviewing-document.md:5 | 쓰인 값과 출처는 게이트 둘째 줄이 낸다 | 4 | 줄임 | 알림 — 자리 지정 |
| shared/docreview/references/reviewing-document.md:18 | N 과 그 출처는 게이트 둘째 줄이 공시한다 | 4 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:22 | 조용히 넘어가지 말고 그 라운드의 codex 축을 끄고 사유(`residue_unclearable`)와 함께 공시한다 | 4 | 남김-알림 | 빠진 검사 공시 |
| shared/docreview/references/reviewing-document.md:24 | 러너 stderr 에 `codex_profile` 이 든 줄이 있으면 그 줄을 그대로 사용자에게 보인다 | 2 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:25 | 「탐지 N 중 k 사망」으로 공시 · 렌더 첫 줄이 그 공시로 시작한다 | 6 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:31 | 렌더 첫 줄(상태와 경고)은 첫 호출 **앞 글**에 한 번 쓴다 | 4 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:31 | 질문은 질문 창만 보고 고를 수 있게 싣는다 | 3 | 걷음 | plain-language:5 를 다시 말함 |
| shared/docreview/references/reviewing-document.md:31 | 질문 본문은 그 묶음의 「본문」 · 「상태」 · 「덧줄」(있을 때) · 「전문」 줄을 이 순서로, 엔진이 낸 글자 그대로다 — 다시 쓰지 않는다 | 2 | 걷음 | 원문 그대로 · 순서 |
| shared/docreview/references/reviewing-document.md:31 | 그 채널의 짧은 줄을 「상태」 줄 뒤에 「 · 」로 잇는다 — 글자와 개수를 바꾸지 않고 | 2 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:31 | 「상태」 줄이 경고가 없다는 문구(「경고 없음」 · 「이상 없음」)면 그 문구는 빼고 | 6 | 줄임 | 알림(경고와 부딪히지 않게) |
| shared/docreview/references/reviewing-document.md:31 | 「미검증」이나 리뷰를 마치지 못한 라운드의 공시 첫 문장은 빼지 않고 맨 앞에 둔다 | 4 | 줄임 | 알림 — 빼지 않기는 두고 「맨 앞」 뗀다 |
| shared/docreview/references/reviewing-document.md:31 | 질문 재료 펜스가 0 이 아닌 코드로 끝나면…그 사유를 사용자에게 그대로 보이고…없이 띄운다는 사실을 알리고 | 2 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:35-38 | 「추가 라운드 1회 열기」와 「진행 옵션으로」 둘뿐인 질문…「열기 / 열지 않음」 | 3 | 줄임 | 승인 동작은 둔다 — 글자 비교 없음 |
| shared/docreview/references/reviewing-document.md:39 | 고른 선택지는 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다 | 3 | 걷음 | 추천 꼬리 |
| shared/docreview/references/reviewing-document.md:40 | (지휘 세션 아래는 승인 질문 하나 — 승인 · 수정 필요 · 멈춤) 2단계 질문의 「상태」 · 「전문」 줄은…받는다 | 3 | 줄임 | 갈래는 둔다 — 줄 지정 뗀다 |
| shared/docreview/references/reviewing-document.md:42 | 각 선택지 `label` 은 상태별 라벨 + `— <replacement 를 1–5 낱말로 압축>`…같은 라벨을 갖지 않는다 | 3 | 걷음 | 라벨 규약 |
| shared/docreview/references/reviewing-document.md:42 | 부재 건수를 함께 공시한다(「대체안 미작성 N건」) | 6 | 걷음 | 라벨 규약에 딸림 |
| shared/docreview/references/reviewing-document.md:42 | 질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고 설명 괄호에만 쓴다 | 5 | 걷음 | 낱말 지정 |
| shared/docreview/references/reviewing-document.md:42 | 승인 선택지 이름은 엔진 렌더의 「열린 지적 N개를 두고 진행」을 그대로 쓴다 | 3 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:44 | 「고친다」의 설명은…「고치면」 칸, 「그대로 둔다」의 설명은…「그대로 두면」 칸…「고르면」 줄의 사실을 빠뜨리지 않고 | 3 | 걷음 | 선택지 설명 틀 |
| shared/docreview/references/reviewing-document.md:44 | 길이는 완성된 설명으로 잰다 — 묶음의 길이 표시가 쓰는 기준(기본 110자) 안이어야 한다 | 7 | 걷음 | 글 길이를 재는 규칙(ask-material 의 길이 표시 · DEVBREW_DOCREVIEW_ASK_WIDTH) |
| shared/docreview/references/reviewing-document.md:44 | 칸의 표시가 「그대로」이고…기준 안이면 리뷰어 글을 그대로 싣고, 넘으면 줄인다 | 2 | 걷음 | 원문 그대로 |
| shared/docreview/references/reviewing-document.md:44 | 적용 여부를 묻는 수정 행(「적용 / 적용하지 않음」)도 같다 | 3 | 걷음 | 선택지 이름 |
| shared/docreview/references/reviewing-document.md:46 | 「스크립트·subagent 가 낸 원문은 고치지 않는다」의 예외는 이 자리의 두 칸…뿐이다 | 2 | 걷음 | plain-language:8 이 전제 |
| shared/docreview/references/reviewing-document.md:46 | ① 리뷰어가 고치는 길을 둘 이상 냈으면…길마다 「고친다」 선택지…넘는 길을 「리뷰어가 낸 다른 길: …」 한 구절로 | 3 | 걷음 | 선택지 구성 · 고정 구절 |
| shared/docreview/references/reviewing-document.md:46 | ② 모델이 스스로 낸 길을 선택지로 세우면 설명 첫머리에 「리뷰어가 낸 길이 아니다」를 적고 | 6 | 줄임 | 출처를 밝히는 것(알림 성격)은 두고 글자 · 자리 뗀다 |
| shared/docreview/references/reviewing-document.md:46 | ③ 원문이 있는 칸에는 원문에 없는 수량 · 장치 · 귀결을 더하지 않는다 | 2 | 걷음 | 원문 보존 |
| shared/docreview/references/reviewing-document.md:46 | ④ 「그대로 둔다」 설명에는 리뷰어가 그 길에 단 조건…을 남긴다 | 3 | 걷음 | 선택지 설명 내용 |
| shared/docreview/references/reviewing-document.md:48 | 기타 칸에 「전문」…을 쓰면 「전문」 줄이 가리키는 파일의 글을 그대로 보이고 같은 질문을 다시 띄운다 | 2 | 줄임 | 전문 요청에 응하는 동작은 둔다 — 「그대로」 · 고정 낱말 뗀다 |
| shared/docreview/references/reviewing-document.md:48 | 전문 파일을 쓰지 못한 라운드에는 `gate --render` 출력을 그대로 보인다 | 2 | 걷음 | 원문 그대로 |
| shared/docreview/references/reviewing-document.md:50-51 | `approval_label` 이 있으면(「미검증」) 승인 게이트를 그 라벨로 연다 — 라벨의 정본은 엔진 출력 | 6 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:57 | 렌더 첫 줄이 그것을 공시하며 「다음:」 줄에 리뷰 완료가 아니라는 꼬리가 붙는다 | 4 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:67 | 8단계 렌더는 `참고 N건(…) — 끝에 한 목록으로 보인다` 한 줄(…`참고 항목은 없다 — 이번 라운드에 세어 봤다.`…) | 6 | 모름 | 엔진 렌더 글자 설명(스크립트 구역) — 「세어 봤다」 는 확인했다는 공시 |
| shared/docreview/references/reviewing-document.md:68 | 목록은 **끝에서 한 번** 보인다 | 4 | 걷음 | 자리 · 횟수 |
| shared/docreview/references/reviewing-document.md:77-78 | 머리 줄이 값과 출처를 밝힌다 · `--render` 는…머리 한 줄 + 항목 한 줄씩(최대 cap) + `외 K건` 한 줄로 낸다(≤10줄) | 4 | 걷음 | 보이는 분량 |
| shared/docreview/references/reviewing-document.md:81 | `--log-file` 은 라운드별 계수 줄(`docreview 계수 — <리뷰 정체> r<n>: …`)을…`decision_log` 절에 | 4 | 남김-기계 | 산출물 줄 — 다음 재리뷰가 「계수 줄 아래」 를 경계로 읽는다(94행) |
| shared/docreview/references/reviewing-document.md:86 | 고른 선택지는 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다(반복) | 3 | 걷음 | 추천 꼬리 |
| shared/docreview/references/reviewing-document.md:90 | `drop`·recritic `reject` → 회계에만 남고 게이트 앞 글에 개수 공시 | 4 | 줄임 | 알림 |
| shared/docreview/references/reviewing-document.md:92 | 그 줄은 질문 재료의 「덧줄」로 나온다 — 질문 본문에 그대로 싣는다 | 2 | 걷음 | 원문 그대로(선택지를 빼는 동작은 decide 가 거부하므로 남는다) |
| shared/docreview/references/reviewing-document.md:99 | codex 부재·critic 층 2 부재·recritic 부재는 `fin.json` 의 `advisory[]` 와 게이트 첫 줄로 공시한다 | 4 | 줄임 | 알림 — 「게이트 첫 줄」 자리 뗀다 |
| shared/docreview/references/reviewing-document.md:101 | 사용자에게 원장 경로와 복구 길 둘을 그대로 보이고 | 2 | 줄임 | 알림 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:51-61 | 판정 한 줄 `<앵커>: <태그> <무엇이 과한가>. <더 단순한 대안>. └ 천장: <이 판정이 틀릴 조건>` + 태그 표 | 4 | 모름 | 리뷰어 출력 꼴 — summary · replacement 로 질문에 실림. 태그 · └ 를 읽는 스크립트 못 찾음 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:63 | 필드 사상 — …`summary` 에 문장 그대로…`replacement` 는…**한 줄, 개행 없이**로 쓴다 | 4 | 모름 | 칸 사상은 기계(route), 「한 줄」 은 화면용 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:65 | 없으면 빈칸이 아니라 `대체안 없음 — 그냥 뺀다` 로 **명시**한다 | 6 | 줄임 | 삭제 제안과 침묵을 가르는 뜻은 둔다 — route.py:515 는 글자를 파싱하지 않음 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:67 | 조건을 못 적으면 `천장: (없음) · no-trigger` 로 남긴다 — 되돌릴 길이 없다는 공시다 | 6 | 줄임 | 알림 성격 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:69 | 금지 어법 — ❌ 「…가 과할 수도 있는데 고려해 보셨나요?」 같은 헤지형 질문. ✅ 사실 서술 + 대체안 | 5 | 모름 | 리뷰어 말투 — 질문에 실리지만 대체안 필수(판정 품질)와 붙어 있다 |
| plugins/spec-distill/references/docreview-profiles/design-doc.md:94 | `overdesign` finding 이 하나도 없으면 「**이 문서는 이미 최소다.**」 한 줄만 적는다 | 6 | 걷음 | 리뷰어 고정 문구 — 읽는 곳 못 찾음 |
| plugins/spec-distill/references/docreview-profiles/brief.md:21 | finding 하나마다 사용자가 결정할 질문 하나를 `summary` 에 담고 처분은 `decide` 다 | 3 | 모름 | 리뷰어에게 사용자 질문 꼴을 시킨다 — 처분과 묶여 있다 |
| plugins/spec-distill/references/docreview-profiles/brief.md:32-51 | (design-doc 와 같은 판정 한 줄 · 필드 사상 · 대체안 없음 · 천장 · 금지 어법) | 4 | 모름 | design-doc 51-69 의 복사 — 위 다섯 행과 같이 갈린다(대체안 없음 · 천장은 줄임) |
| plugins/spec-distill/references/docreview-profiles/brief.md:53 | 결정 질문을 의문문으로 쓰지 말고, 사용자가 고를 두 상태를 사실로 제시해서 세워라 | 3 | 걷음 | 질문 말투 지정 |
| plugins/spec-distill/references/docreview-profiles/brief.md:78 | 「**이 문서는 이미 최소다.**」 한 줄만 적는다 | 6 | 걷음 | 리뷰어 고정 문구 |
| plugins/spec-distill/references/docreview-profiles/brief.md:3,100 | 리뷰어는 그 칸에 견준 finding 의 `summary` 에 모델이 줄인 글에 견줬다고 적고, 리뷰 앞 글과 기록의 공시는 리뷰를 돌리는 쪽이 한다 | 4 | 남김-알림 | 원자료 없이 견줬다는 사실을 숨기지 않기 |
| plugins/spec-distill/references/docreview-profiles/brief.md:100 | 근거를…들 때는…`S1(원문 절)` · `S1(질문 전체 절 — 라운드 <n> 의 «당신이 답한 것»)` · `원자료 블록(…)` | 4 | 모름 | evidence 표기 — 게이트에 보이지만 근거 추적용 |
| shared/docreview/agents/doc-critic.md:67 | `summary`·`if_unfixed`·`replacement` 는 게이트에 그대로 실려 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 쓴다 | 1 | 걷음 | 하위 agent 에게 화면에 보일 글의 꼴을 시킨다(쉬운 말 규칙) |
| shared/docreview/agents/doc-critic.md:67 | 항목 첫 줄(summary)은 지적 id · AC 번호 · § 같은 내부 기호 없이…문장 뒤 괄호에 둔다 | 5 | 걷음 | 낱말 지정 |
| shared/docreview/agents/doc-critic.md:67 | `summary`(한 문장) | 4 | 걷음 | 분량 지정 |
| shared/docreview/agents/doc-critic.md:67 | 삭제를 제안할 때는 「대체안 없음 — 그냥 뺀다」를 명시적으로 쓴다 | 6 | 줄임 | design-doc:65 와 같음 |
| shared/docreview/agents/doc-critic.md:67 | `if_unfixed`(「그대로 두면 무엇이 남는가」 — 문제의 재진술이 아니라 **결과**) | 4 | 모름 | 칸 내용 정의 — 질문 설명으로 실림. 내용 요구에 가깝다 |
| shared/docreview/agents/doc-critic.md:67 / doc-recritic.md:57 | `evidence` 는 문서 인용이라 원문 그대로 둔다 | 2 | 모름 | 근거 인용의 정확성 — 화면 꼴보다 근거 무결성 |
| shared/docreview/agents/doc-critic-web.md:73 | (doc-critic:67 과 같은 문장 — 게이트에 그대로 실려…쉬운 말로 · 내부 기호 없이 · 한 문장 · 대체안 없음) | 1 | 걷음 | variant 사본 — 같이 걷는다(대체안 없음 은 줄임) |
| shared/docreview/agents/doc-recritic.md:57 | `summary`·`if_unfixed`·`replacement` 는 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로…항목 첫 줄…내부 기호 없이 | 1 | 걷음 | 재비판자의 added 항목에도 같은 지침 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:20 | 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면…그 줄들을 고치지 않고 사용자에게 보인다 | 2 | 줄임 | 스위치 공시는 둔다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:20 | 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다…계속할까?` · 선택지 `계속한다` · `멈춘다` | 3 | 남김-보안 | 꺼 둔 기능 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:20 | (추천을 달지 않는다 — 꺼 두었다고 믿던 일을…) | 3 | 남김-보안 | 동의 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:27-29 | `[spec-distill] roadmap-draft 사전 검사 실패 / 불가(정책) / 결과 없음 — … 로드맵을 잡지 않는다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:36,53,84,106,127,170,243 | `echo "[spec-distill] 플러그인 루트 미해석 — …멈춰 보고하라"` | 6 | 줄임 | 알림(펜스 일곱 자리) |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:43 | rc 3 → 펜스 출력을 그대로 보이고 멈춘다. 로드맵을 잡지 않는다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:44 | `[spec-distill] roadmap-draft 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>)…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:48 | `[spec-distill] roadmap-draft 인자는 결과물 경로 한 토큰(@<경로>)이다 — 받은 것: <인자>…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:55,108,172 | `[spec-distill] 진입 검사 입력 부재 / 표 세기 입력 부재 / 커밋 입력 부재 — BRIEF 가 비었거나 자리표 그대로다…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:65 | `roadmap-entry: STOP <사유>` 줄들을 고치지 않고 보이고 멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:66 | 판결 줄 없음 · 그 밖 → 출력을 그대로 보이고 멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:68 | `roadmap-entry: RESUME <무엇이 있는가>` 줄을 그대로 보이고 | 2 | 줄임 | 무엇이 남았는지 알리는 것은 두고 「그대로」 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:68 | `AskUserQuestion` 하나로 묻는다 — 「그 표에서 이어 간다」 · 「표를 버리고 처음부터」 | 3 | 줄임 | 묻는 동작은 둔다 — 라벨 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:75 | 진입 검사의 첫 줄을 한 줄로 보인다 — 「원자료: 읽음 — <경로>」 · 「원자료: 찾지 못함 — <사유>」 · 「원자료: 없음」 | 4 | 줄임 | 원자료를 못 찾은 사실은 알림 — 꼴 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:77 | 대화에만 있고 결과물에 없는 것을 분해안에 쓰면…`대화에서 온 근거: <에픽 번호> — <한 줄>` 줄로 밝힌다 | 4 | 줄임 | 출처 공시는 둔다 — 꼴 뗀다(읽는 곳 못 찾음) |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:81 | 근거는 표 아래에 에픽마다 한 줄로(…) 적는다 · 겹침은 막지 않고 표 아래에 보인다 | 4 | 줄임 | 겹침은 알림 — 자리 · 꼴 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:90-101 | 분해안 표 칸 열하나 `\| 번호 \| 이름 \| 종류 \| …` · 칸 값 꼴(「묶음」 · 「브랜치 …」 · 「결정」 · 「없음」 · 열일곱 칸) | 4 | 남김-기계 | roadmap_write.py check / create --plan-table 이 상태 파일의 표를 읽는다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:103 | `roadmap-table:` 줄과 그 아래 목록을 고치지 않고 표 아래에 보인다 | 2 | 줄임 | 미배정 번호 알림 — 「고치지 않고 · 표 아래」 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:113 | `roadmap-table: FAIL …` 이면 그 줄과 목록을 보인 채 승인 질문으로 간다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:119 | `AskUserQuestion` 하나 — 옵션 셋: 「승인」 · 「고치기」 · 「spec 하나로」 | 3 | 줄임 | 승인 게이트는 둔다 — 라벨 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:119 | 세 번 고칠 때마다 「계속 고칠까요」를 묻고(옵션: 「계속 고친다」 · 「지금 표로 승인」 · 「spec 하나로」) | 3 | 줄임 | 묻는 동작은 둔다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:120 | 승인되면…`승인: 「<사용자가 고른 옵션 또는 말>」` 한 줄을 둔다 | 2 | 모름 | 승인 원문 기록(로드맵에도 --approval 로 실림) — 글자를 검사하는 곳 못 찾음 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:149 | rc 0 이면 나온 `[spec-distill]` 줄을 그대로 보이고…rc 1 이면 사유 줄을 그대로 보이고 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:151 | 표를 고치지 않고 그 번호와 사유를 그대로 보이고…멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:153 | 표로 고칠 수 없는 사유…면 사유를 그대로 보이고 멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:166 | 펜스의…자리표를…바꿔 돌리고, 나온 `[spec-distill]` 줄을 그대로 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:180-210 | 커밋 펜스 echo `[spec-distill] 커밋하지 않았다 — … 확인한 뒤 직접 커밋하라: ${FILES}` 열둘 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:203,212 | `[spec-distill] 로드맵 폴더 · 상태 파일은 이미 커밋돼 있다 — …` · `…을 커밋했다 — …` | 6 | 남김-기계 | pr-merge.md:1 이 이 두 줄의 글자로 PR 걸음을 열지 가른다(읽는 쪽이 모델) |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:208,247 | 커밋 제목 `docs(roadmap): <폴더> 로드맵 · 분해안` · `docs(roadmap): <로드맵 폴더 이름> 나누지 않기로` | 6 | 모름 | 커밋 메시지 고정 — 모델 말 아님 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:229-231 | 지휘자 줄 `/spec-distill:epic-conductor <roadmap-path>` · 못 만들면 `[spec-distill] 다음 세션 줄을 만들 수 없다 — <사유>…` | 6 | 줄임 | 명령은 동작 — 실패 문구 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:247 | 지금 기본 브랜치 위거나 detached HEAD 면…「커밋하지 않았다 — <사유>. 확인한 뒤 직접 커밋하라: <경로들>」 을 보인다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:250 | 나누지 않은 일의 다음 세션 줄 `@<brief-path> 이 context brief 로 Skill superpowers:brainstorming 을 시작하라…` | 6 | 모름 | 다음 세션 입력이 되는 고정 지시문 |
| plugins/spec-distill/skills/roadmap-draft/SKILL.md:252 | 바꾸지 못한 자리표가 남거나…그 줄을 보이지 않고 사유와 결과물 경로를 보인 뒤 멈춘다 | 4 | 남김-알림 | 실패를 숨기지 않기(꼴 지정 없음) |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:1 | 그 줄이 아니면…지휘자 줄 앞에 지휘 세션을 이 커밋이 기본 브랜치에 머지된 뒤 열라고 한 줄로 알린다 | 4 | 줄임 | 알림 — 「한 줄 · 지휘자 줄 앞」 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:4 | 펜스가 낸 `[spec-distill]` 줄은 보이고 지휘자 줄은 보이지 않는다 | 4 | 걷음 | 보일 줄 지정 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:5-12 | 머지 뒤 갈래마다 「펜스가 낸 줄 · `/new` 한 줄 · 지휘자 줄 한 줄 · 두 줄을 따로 입력하라는 안내 · 위치…를 보이고 턴을 끝낸다」 · 「답의 맨 끝에 보이고」 | 4 | 줄임 | 부를지 · 턴을 끝낼지는 동작 — 보일 줄 목록 · 순서 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:15 | 지휘자를 부르지 못하면 사유 한 줄 · 지휘자 줄(…) · 위치를 보이고 턴을 끝낸다…조용히 멈추지 않는다 | 4 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:17 | 나온 `[spec-distill]` 줄을(그 아래 파일 줄까지) 그대로 보인다 | 2 | 줄임 | 파일 목록은 머지 판단에 필요 — 「그대로」 만 뗀다 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:17 | `roadmap-pr-files:` 줄로 낸다 — `ONLY` · `MIXED` · `UNKNOWN` | 6 | 남김-기계 | 2 의 추천 여부를 이 판결로 가른다(읽는 쪽이 모델) |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:17 | `roadmap-pr: NONE` 이면 지휘자 줄 앞에…한 줄로 알린다 | 4 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:23-111 | PR 펜스 echo(`PR 을 열지 않았다 — … 직접 열어 머지한 뒤 지휘자를 부른다.` · `PR 을 열었다` · `이 브랜치의 열린 PR 을 쓴다` · 의도 폴더 밖 알림 넷 · 파일 세기 셋 `(스무 개까지 보인다)`) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:52 | PR 본문 고정 틀 `## Summary\n- 결과물 · audit · 상태 파일과 로드맵 폴더를 올린다…\n- 머지되면 지휘자…` | 6 | 모름 | 스크립트가 GitHub 에 올리는 글의 고정 꼴 — 모델 말 아님 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:115 | 질문 앞 글에 한 줄을 보인다 — 머지가 확인되면 이 세션이 바로 지휘를 시작한다 · 빈 맥락에서…「`/new` 후」 | 4 | 걷음 | 질문 앞 글 고정 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:115 | 질문 「<주제> — 지휘자는 로드맵을 기본 브랜치에서 읽어, 이 PR(<PR 주소>)이 머지돼야…지금 머지할까?」, 선택지 「머지」 · 「직접 머지」 | 3 | 남김-보안 | 원격 기본 브랜치에 머지하는 동의 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:115 | `ONLY` 면 「머지」를 권한다…`MIXED` 나 `UNKNOWN` 이면 권하지 않고, 질문 앞 글에…파일 목록을 다시 보인다 | 3 | 남김-보안 | 무엇이 함께 머지되는지 보고 고르게 한다 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:116 | 띄운 턴에는 `[spec-distill] PR 머지를 기다린다 — CI 검사가 끝나면…· 머지 뒤 할 일: <…>` 한 줄을 보이고 | 6 | 남김-기계 | `머지 뒤 할 일:` 을 판결이 온 턴에 모델이 화면에서 다시 읽는다(11행) — 스크립트는 아님. 나머지 글자는 뗄 수 있다 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:116 | 알림이 온 턴에 출력의 `[spec-distill]` 줄을 그대로 보이고 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:116 | 지휘자 줄 앞에 PR 주소와 함께 지휘 세션을…열라고 한 줄로 알린다(「`/new` 후」…`/new` 줄도) | 4 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:124-237 | 머지 · 다시 확인 펜스 echo(`머지하지 않았다 — … 직접 머지한 뒤 지휘자를 부른다` · `머지 뒤 origin 을 받지 못했다…` · `PR 이 이미 머지돼 있다` · `gh 는 머지 요청을 받았지만…` · `PR 을 머지했다` · `…거절됐다 — 다음 방식을 시도한다` · 다시 확인 다섯) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:198 | 나온 `[spec-distill]` 줄을 그대로 보인 뒤…읽지 못했다는 사실을 따로 알린다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:16 | 지도는…이 skill 은 그것을 한 번 돌려 그대로 보인다 | 2 | 줄임 | 지도를 보이는 것이 기능 — 「그대로」 만 뗀다 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:22 | 감시줄 아래에 `[devbrew-switch]`…그 줄들을 고치지 않고 사용자에게 보인다 | 2 | 줄임 | 스위치 공시는 둔다 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:22 | 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다…계속할까?` · 선택지 `계속한다` · `멈춘다` | 3 | 남김-보안 | 꺼 둔 기능 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:22 | (추천을 달지 않는다 — …) | 3 | 남김-보안 | 동의 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:29-31 | `[spec-distill] roadmap-status 사전 검사 실패 / 불가(정책) / 결과 없음 — … 지도를 내지 않는다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:38,55 | `echo "[spec-distill] 플러그인 루트 미해석 — …"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:45 | rc 3 → 펜스 출력을 그대로 보이고 멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:46 | `[spec-distill] roadmap-status 의존 확인 실패 — …(rc <값>). 지도를 내지 않는다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:50 | `[spec-distill] roadmap-status 인자는 로드맵 경로 하나 또는…— 받은 것: <인자>.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:61 | 출력을 고치지 않고 그대로 보인다 — 첫 줄이 지금 상태다 | 2 | 줄임 | 경고가 들어 있음 — 알림. 「고치지 않고 · 첫 줄」 뗀다 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:61 | 맨 끝에 할 일 한 줄만 더한다…「검사 불가 사유를 먼저 풀어 주세요: …」 · 「경고를 먼저 살펴 주세요: …」 · 「할 일 없음.」 | 4 | 걷음 | plain-language 「끝에 할 일」 의 구현 |
| plugins/spec-distill/skills/roadmap-status/SKILL.md:61 | 출력이 「에픽 … 가 로드맵 … 에 없다」 한 줄뿐이면 그 줄만 보이고 할 일 줄은 더하지 않는다 | 4 | 걷음 | 꼴 지정 |
| shared/README.md:39 | `style/` \| 「사람에게 쓰는 글」 지침의 원본(`plain-language.md`) — 플러그인 셋이…링크로 싣고, 진입 skill 의 사전 검사 줄…이 skill 글에 낸다 | 1 | 걷음 | 장치 설명 — 장치를 걷으면 함께 |
| shared/README.md:31 | `entry/` \| 진입 skill 사전 검사(`entry_preflight.py`, 세 플러그인에 심볼릭 링크) | 1 | 모름 | 사전 검사가 지침 싣기와 스위치 공시를 겸함 |
| plugins/project-init/README.md:81 | **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다… | 1 | 걷음 | 지침 싣기 설명 |
| plugins/project-init/README.md:93,104 | 은퇴한 이름을…켜 둔 채…진입 skill 을 부르면 첫머리에 `[devbrew-switch] 더 듣지 않는다 — …` 줄이 보인다 | 6 | 남김-보안 | 은퇴 스위치 공시 설명 |
| plugins/project-init/README.md:59 | Phase 1이…기본 4개 질문으로(쓴 수를 공시하고 「더 묻기」로 더 받는다) elicit | 3 | 모름 | project-init SKILL(다른 구역)의 질문 설명 |
| plugins/project-init/README.md:128 | 각 항목 최대 3회 재질문 뒤 사용자가 건너뛰기 · 계속 묻기 · 중단을 고른다 | 3 | 모름 | 같은 이유 |
| plugins/project-init/README.md:115 | (훅) loud advisory로 알리고 검증을 건너뛴다 · …`git branch -m …` 을 모델 채널에 낸다 · 작업 트리 경로를 사람 채널에 적으며… | 6 | 남김-알림 | 훅 출력 설명 — 훅 문구 자체는 다른 구역 |
| plugins/quality-gates/README.md:3,36 | 판정 뒤 쉬운 설명과 판정 줄을 코멘트 하나로 단다 · 새 코멘트 하나(이해글 + 판정 줄) | 4 | 모름 | 바깥(PR)에 올리는 글의 꼴 — 「쉬운 설명」 은 지침 냄새. 게시 동의는 kill switch 가 맡는다 |
| plugins/quality-gates/README.md:14,212-224 | 실행마다 찍는 두 공시 줄(dispatch 전 시작 줄: 계획한 수와 더한 수 · …끝 줄…) | 6 | 줄임 | 알림(규모 공시) |
| plugins/quality-gates/README.md:17 | 암묵 session scope로 파이프라인이 돌 때 그 사실을 사용자-가시 한 줄로 밝히는 scope 투명성 | 4 | 줄임 | 알림 |
| plugins/quality-gates/README.md:136 | 옮겼으면 그 자리에서 `[모델 등급] <agent>: 센 → <고른 등급> — <이유>` 한 줄을 알린다 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:141 | `리뷰어 모델: <모델> · 추론 강도 <강도>(등급 센(strong) · <값의 출처>)` · 못 읽으면 `리뷰어 모델: agent 정의에 적힌 모델…` | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:172 | 범위 공시 줄 끝에 `· 테스트 폴더의 테스트 아닌 파일 <n>개가 바뀌어…` · 「조사용 실행 — 판정에 안 씀」으로 표시 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:180 | `> [quality-gates] 이미 단 댓글을 확인하지 못했다(<사유>) — 게시한다(…)` · stderr 안내를 그대로 보인다 · `게시 안 함 — 커밋 안 된 변경이 있다(…)` | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:180 | `skipped: <사유>` 한 줄 · `posted:` · `failed: gh-unavailable` 등 리터럴 | 6 | 남김-기계 | publish-comment.sh 마지막 줄 — 파이프라인이 읽는다(README 근거) |
| plugins/quality-gates/README.md:321 | `> [quality-gates] 차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — 결과가 경합일 수 있다(…)` 를 한 번 보이고 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:319-328 | 옛 인자는 한 줄 공지 후 진행 · 안내 한 줄을 내고 실행하지 않는다 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:334 | `문서 경로 … — 리뷰에서 뺀 경로 N개.` 한 줄로 알린다 · 모델이 읽는 파일은…이름만 알린다 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:336 | qg 가 쓴 추적 안 되는 상태 파일은…그 수와 경로를 한 줄로 알린다 | 4 | 줄임 | 알림 |
| plugins/quality-gates/README.md:338 | `바뀐 경로 <이름> 는 바이너리로 보여(…) 리뷰 diff 에 내용이 없어 리뷰하지 않았다` | 6 | 줄임 | 알림 — 빠진 검사 |
| plugins/quality-gates/README.md:340 | `추적 안 되는 중첩 레포 <이름> 는 리뷰하지 않았다 — …` · `기준의 .gitmodules 에 선언되지 않은 gitlink <이름> 는…` | 6 | 줄임 | 알림 — 빠진 검사 |
| plugins/quality-gates/README.md:347 | `리뷰 범위: 이번 세션에서 바뀐 파일 N개.` · `리뷰 범위: 토픽 <키> — …` · `리뷰 범위: <시작>..<끝> — …` | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:349 | 판정 줄은 `qg: <판정> · 막는 지적 B · 선택 O · 차등 새 실패 F[ · e2e E] · <sha>` 꼴이다 | 6 | 모름 | verdict.py 출력 — 게시 · result.md 에 실린다. 읽는 곳 확인 못 함 |
| plugins/quality-gates/README.md:382-383 | JSON 대신 `stop: <사유>` 한 줄과 exit 3 으로 멈추고, 파이프라인도 그 줄을 보이고 멈춘다 | 2 | 줄임 | 알림(`stop:` 은 discover-spec.sh 판결 — 기계) |
| plugins/quality-gates/README.md:388 | 실행마다 `intent: <intent_source>[ (<intent_note>)] — <출처 요약>` 한 줄을 정확히 한 번 낸다 | 6 | 줄임 | 알림 |
| plugins/quality-gates/README.md:400 | **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다… | 1 | 걷음 | 지침 싣기 설명 |
| plugins/quality-gates/README.md:416,435 | 첫머리에 `[devbrew-switch] 꺼져 있다 — …` 줄이 보인다 · 은퇴 이름 「더 듣지 않는다」 줄 · 통째 끄기면 계속할지 한 번 묻는다 | 6 | 남김-보안 | 스위치 공시 · 동의 질문 설명 |
| plugins/quality-gates/README.md:463 | 공시 줄의 출처가 「기본 — 이 변경이 설정을 바꿨다」가 된다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/README.md:18,136,150,161 | 시작할 때 규모를 한 줄로 알리고 진행합니다 · 규모 줄(남은 에픽 · agent 약 · 순서 · 리뷰 라운드 상한 · 상한 없는 부분) | 4 | 줄임 | 알림 — 지휘자 절차(다른 구역)의 설명 |
| plugins/spec-distill/README.md:42,56 | proceed 게이트 ①이어서 컨텍스트 쌓기 · ②수정 필요 · ③멈춤 · 「확정하고 이어서 brainstorming」 · 「이어서 다음 단계로」 | 3 | 줄임 | 갈래는 둔다 — 정본은 proceed-gate.md · context-build(다른 구역) |
| plugins/spec-distill/README.md:80 | 리뷰 결과 셋째 줄과 `## 한계` 절의 같은 문장으로 알린다 | 4 | 줄임 | 알림 — 자리 지정 |
| plugins/spec-distill/README.md:89 | 덜어 낸 것을 사용자가 보는 자리에 한 줄로 공시하고 되살릴 길을 준다(압축 규약 `references/compression.md`) | 4 | 줄임 | 알림 — compression.md 는 다른 구역 |
| plugins/spec-distill/README.md:94 | 화면은 `scripts/seed_edit_screen.py` 가 바뀐 문장만 보이게 조립하고, 권장은…붙는다 | 7 | 모름 | 화면 글을 조립하는 스크립트 · 추천 규칙(다른 구역) |
| plugins/spec-distill/README.md:95 | 게이트 첫 줄이 「이상 없음」·「경고 없음」일 수 없고 「다음:」 줄에 꼬리가 붙는다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/README.md:109 | 문면은 `tests/test_epic_handoff.sh` · `test_decompose_surface.sh` · `test_review_handoff_order.sh` · `test_seed_at_path_handoff.sh` · `test_conducting_reference.sh` 가 잠근다 · …`tests/test_end_gates.sh` 가 잠근다 | 7 | 모름 | 화면 문면 락 목록 — 문면을 걷으면 이 락들도 손봐야 함(락 자체는 테스트 구역) |
| plugins/spec-distill/README.md:127,445 | 지휘자는…qg 가 겹쳐 돌았다고 낸 줄을 그대로 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/README.md:154 | 남의 표지면 멈추고 「그만둠」/「이어 씀」을 묻는다 · 「이전 리뷰 라운드 <n> 에서 이어 간다」 한 줄이 나온다 | 3 | 남김-보안 | 넘겨받기 동의(이어 감 줄은 알림 — 글자는 뗄 수 있음) |
| plugins/spec-distill/README.md:188 | relay-checker…선택지 수 · 순서 · 라벨(표시까지 글자 그대로)과 사용자 답이 그대로 갔는지 대조한다 | 7 | 줄임 | 질문을 글자 그대로 옮겼는지 재는 장치 — 답 전달 대조는 두고 라벨 · 순서 글자 대조는 뗀다(agent 정의는 다른 구역) |
| plugins/spec-distill/README.md:197 | 리더가 `ask-head` 로 질문 머리를 받아 질문에 붙이고 답이 오면 `record --human` 으로 적으며 | 4 | 남김-기계 | conductor_ledger.py 가 세션 기록에서 머리로 답을 찾는다 |
| plugins/spec-distill/README.md:105 | 그 건너뜀은 끝 질문 앞에서 사용자에게 보인다 | 4 | 남김-알림 | 건너뛴 검사 숨기지 않기 |
| plugins/spec-distill/README.md:106,257 | 「없음」과 「확인 못 함」(`검사 불가` · `셀 수 없음`)을 섞지 않는다 | 6 | 남김-알림 | 상태줄 · 지도 출력(스크립트) |
| plugins/spec-distill/README.md:231,241,259 | `상태줄 꺼짐 — 플러그인을 못 찾음` · ` · 시간 초과` · `상태줄 — 시간 초과` | 6 | 남김-알림 | 상태줄 스크립트 출력 — 모델 말 아님 |
| plugins/spec-distill/README.md:267,277 | 라운드마다 게이트 둘째 줄에 쓴 값과 그 출처를 밝힌다 | 4 | 줄임 | 알림 — 자리 지정 |
| plugins/spec-distill/README.md:273-275 | `DEVBREW_DOCREVIEW_RENDER_CAP` · `…SUMMARY_WIDTH`(지적 요약 줄 너비 60) · `…ASK_WIDTH`(질문 설명의 기준 길이 110 — 넘는 원문 칸에 「줄인다」를 표시) | 7 | 걷음 | 화면 글 길이 · 분량을 재는 설정(구현은 docreview_state.py) |
| plugins/spec-distill/README.md:357,380,410 | 첫머리에 `[devbrew-switch] 꺼져 있다 — …` 줄 · 은퇴 「더 듣지 않는다」 줄 · 계속할지 한 번 묻는다 · 은퇴 스위치 advisory | 6 | 남김-보안 | 스위치 공시 · 동의 질문 설명 |
| plugins/spec-distill/README.md:438 | **skill 의 셸 실행** — 「사람에게 쓰는 글」 공통 지침은 진입 skill 의 사전 검사 줄이 싣는다… | 1 | 걷음 | 지침 싣기 설명 |
| plugins/spec-distill/README.md:445 | 「품질 게이트 없이 간다 — quality-gates 가 설치돼 있지 않다」를 알리고 · 「잠금 없이 돌았다」 를 알린다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/README.md:445 | 지휘자는 리뷰 결과를 맥락 머리로 시작하는 글로 보인 뒤 묻는다 | 4 | 걷음 | 꼴 지정(지휘 절차는 다른 구역) |
| plugins/spec-distill/README.md:448 | 설치를 요구하지 않고 한 줄로 알린다 | 4 | 줄임 | 알림 |
| plugins/spec-distill/README.md:331 | 옛 키 `interview_dir` 가 있으면 그 값을 읽고 한 줄로 알린다 | 4 | 줄임 | 알림 |
| plugins/spec-distill/dependencies.md:19 | (없을 때 칸) 지휘자의 품질 게이트 자리 둘이 자리마다 「품질 게이트 없이 간다」를 알리고 진행한다 | 6 | 줄임 | 알림 — check_deps.py 는 이 칸을 그대로 둔다(9행) |
| plugins/quality-gates/dependencies.md:16 | 실패하면 `failed: gh-unauthenticated` 로 알린다 | 6 | 남김-기계 | publish-comment.sh 리터럴 |
| plugins/spec-distill/dependencies.md:25-30 | 세션 기록…질문 창 도구(`AskUserQuestion`)의…`toolUseResult`(질문 글 · 고른 답) | 3 | 남김-기계 | 사람 줄 관문이 질문 창 기록을 읽는다 — 질문 머리 꼴이 바뀌면 판정이 「확인 못 함」 |

## 확인하지 못한 것

- 남김-기계로 적은 자리 가운데 읽는 쪽이 스크립트가 아니라 모델인 곳(`질문 줄:` · `번호 대조 경고 N개` · `roadmap-pr-files:` · `머지 뒤 할 일:` · 「로드맵 폴더 · 상태 파일을 커밋했다」 줄)이 있다. 이 자리들은 모델이 앞 출력 글자로 갈래를 가르는 구조라, 글자를 바꾸면 skill 본문의 갈래 문장도 같이 바꿔야 한다.
- `[모델 등급] …` 줄 · 「승인: 「…」」 · 승인 줄 기록(고른 선택지 원문) · 판정 줄 `qg: …` 은 읽는 곳을 찾지 못했다. 대시보드나 relay-checker 가 읽을 수 있는데, 그 코드는 이 구역 밖이라 열어 보지 않았다.
- 엔진 렌더(`gate --render` 첫 줄 · 둘째 줄 · `ask-material` 묶음 · `APPROVE_WITH_OPEN`)와 `proceed-gate.md` · `compression.md` · `conducting*.md` · relay-checker agent 정의는 이 구역 밖이다. 이 구역 문서는 그쪽을 가리키기만 한다.
- BRIEF 의 Grep 도구는 이 세션에 없었다. 판정 근거를 확인하는 데에만 Bash 의 grep · sed 를 읽기 전용으로 썼다(docreview_state.py:1071 · 2202, docreview_route.py:515, conductor_ledger.py:1084-1242, entry_preflight.py:208, check_deps.py:9 · 33, roadmap_draft_entry.py). 파일은 하나도 고치지 않았다.

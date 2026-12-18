# a3 — context-build 와 reviewing-brief — 조사 결과

- 읽은 파일 8개 · 2,598줄 (SKILL.md 637 · finishing.md 679 · saturation.md 170 · seed-input.md 54 · state-file.md 131 · state-migration.md 65 · steelman.md 146 · reviewing-brief/SKILL.md 767) / 다 읽지 못한 파일: 없음
- 종류별 건수(305행): 1: 1 · 2: 31 · 3: 51 · 4: 29 · 5: 5 · 6: 135 · 7: 53
- 판정별 건수: 걷음 32 · 줄임 154 · 남김-보안 11 · 남김-기계 53 · 남김-알림 28 · 모름 27
- 눈에 띈 것:
  - 가장 큰 덩어리는 종류 6(고정 출력 문구) — 거의 모두 실패 · 강등 알림의 `[spec-distill] …` 글자라 「줄임」(알리는 동작은 남기고 글자만 뗌). 그다음이 finishing.md 의 Step B 게이트 앞 글 · 끝 질문(질문 글자 · 선택지 셋 · 「이상 없음/경고 없음/알 수 없음」 문구 · 「그대로」 지시)과 steelman.md Step 3(4-block 틀 · 선택지 고정 순서 · `(builder 추천)` 출처 라벨 · builder 출력 verbatim).
  - 남김-기계 53행은 거의 다 brief · audit 줄 꼴(audit §2 사건 줄 · `확인 RC<n>` · `[RC → OQ]` 연결 · `- 위험 K<n>` · `- 검토 — steelman 0건` · `- 기각 — N/A` · 앵커 `- **S<N>**` · ☑🗣✎ 표시 · sentinel)이고 읽는 곳은 check_brief.py · check_verbatim_coverage.py · skepticism.py · roadmap_write.py 다. 화면 질문의 선택지 라벨을 스크립트가 읽는 곳은 둘뿐이다 — reviewing-brief 「검사 없이 계속」(펜스가 audit 줄을 `grep -qxF`)과 추가 라운드 승인 이름(`--extra-approval`). 나머지 라벨은 모델이 글자로 갈래를 가를 뿐이고 읽는 스크립트는 못 찾았다.
  - 남김-보안은 넷 자리 — 끄기 변수 무시 경고 · 질문(SKILL.md:24), 비밀값 확인 질문 · 경고(finishing.md:104-105), 다른 세션 진행 기록 이어 감(state-file.md:51), 다른 세션 리뷰 표지 넘겨받기(reviewing-brief:157). reviewing-brief 의 「검사 없이 계속」 동의 질문은 보안 목록 밖이라 「모름」 으로 두었다.
  - 기준이 안 맞던 자리 — ① 모델 자신이 뒤에서 다시 읽는 줄(`seed 원문 대조` 줄 · 원자료 판결 머리줄 · 커밋 펜스의 「커밋하지 않았다/했다」)은 스크립트가 아니라 모델이 읽는 기계 입력이라 「모름」 · 「줄임」 사이에 걸린다. ② 사용자가 다음 세션에 붙여 넣는 명령(다음 세션 줄 · `/new` · 로드맵 잡기 줄)은 글자 자체가 입력이다. ③ 「플러그인 루트 미해석」 echo 가 펜스 약 35곳에 되풀이되는데 사용자에게 보일 글인지 모델 지시인지 불분명. ④ 종류 1(공통 쉬운 말 규칙)은 이 구역에 한 곳뿐(finishing.md:488) — 공통 규칙 블록을 불러오는 장치는 없다.

표기 — 같은 파일 안에서 글자가 같은 지시가 여러 자리에 되풀이되면 한 행에 줄 번호를 「·」로 이어 적었다(예: `[모델 등급]` 알림). 「읽는 곳」 은 `plugins/spec-distill/scripts/*.py` 를 낱말로 찾아 확인한 것이다.

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| plugins/spec-distill/skills/context-build/SKILL.md:24 | 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 … 그 줄들을 고치지 않고 사용자에게 보인다 | 2 | 남김-보안 | 꺼 둔 끄기 변수를 더 듣지 않는다는 경고 — 꺼 둔 기능이 다시 도는 일에 닿음 |
| plugins/spec-distill/skills/context-build/SKILL.md:24 | 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로…` | 3 | 남김-보안 | 꺼 둔 기능을 다시 돌릴지 묻는 동의 질문 |
| plugins/spec-distill/skills/context-build/SKILL.md:24 | 선택지 `계속한다` · `멈춘다` / 「계속한다」 를 고를 때만 간다 | 3 | 남김-보안 | 같은 동의 질문의 선택지 — 갈래는 모델이 라벨로 가름(스크립트 아님) |
| plugins/spec-distill/skills/context-build/SKILL.md:24 | (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다) | 3 | 남김-보안 | 동의 질문에 추천을 달지 않는 규칙 — 이유가 동의 |
| plugins/spec-distill/skills/context-build/SKILL.md:31 | `[spec-distill] context-build 사전 검사 실패 — <reason= 값>. 컨텍스트 쌓기를 시작하지 않는다.` | 6 | 줄임 | 알림 — 실패 사유를 알리고 멈추는 동작은 남기고 문장 글자는 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:32 | `[spec-distill] context-build 사전 검사 불가(정책) — disableSkillShellExecution 이…` | 6 | 줄임 | 알림 — 같음 |
| plugins/spec-distill/skills/context-build/SKILL.md:33 | `[spec-distill] context-build 사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패…` | 6 | 줄임 | 알림 — 같음 |
| plugins/spec-distill/skills/context-build/SKILL.md:47 | rc 3 (`[devbrew-deps] 멈춤 …`) — 펜스 출력을 그대로 보이고 멈춘다 | 2 | 줄임 | 알림 — 의존 부족을 알리는 것은 남기고 「그대로」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:48 | `[spec-distill] context-build 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>)…` 와 펜스 출력을 내고 | 6 | 줄임 | 알림 — 같음 |
| plugins/spec-distill/skills/context-build/SKILL.md:40·84·236·265·336·348·452·508 | `echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면…멈춰 보고하라"` | 6 | 모름 | 모델에게 하는 지시가 stderr 로 나오는 줄 — 사용자에게 보일 글인지 불분명. 이 구역 8파일의 펜스 거의 전부(약 35곳)에 같은 글 |
| plugins/spec-distill/skills/context-build/SKILL.md:52 | `[spec-distill] '@…' 에 공백이 있다 — 공백 없는 경로 한 토큰으로 다시 불러라…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:58 | `[spec-distill] '@<경로>' 를 읽지 못했다 — 시도: <절대경로들> (<관측한 사유>). seed 를 만든…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:60-62 | 아래 한 줄을 그대로 낸다: `[spec-distill] seed 원문 대조: seed=<seed 절대경로> · audit=<…>` | 6 | 모름 | 모델 자신이 뒤에서 이 줄의 두 경로로 분류기를 돌린다(seed-input.md:28) — 스크립트가 읽는 곳 못 찾음. 화면 글인지 모델의 메모인지 애매 |
| plugins/spec-distill/skills/context-build/SKILL.md:64 | 판결이 찾음이 아니면 `audit=없음(<판결 줄의 사유>)` 로 낸다 | 6 | 모름 | 같은 줄 — seed-input.md:31 이 이 글자로 `--audit` 을 뺄지 가름(모델이 읽음) |
| plugins/spec-distill/skills/context-build/SKILL.md:70 | 해당하면 그 파일의 질문을 … 띄웁니다 — 「그대로」면 안내 문면을 내고 … 「전체 과정으로」면 3.5 로 | 3 | 모름 | 질문 · 안내 문면의 정본은 references/trivia-escape.md(다른 구역) — 여기는 라벨로 갈래만 가름 |
| plugins/spec-distill/skills/context-build/SKILL.md:76 | > 💡 `/spec-distill:intent-sync` 을 먼저 거치면 첫 턴이 정리된 상태로 시작합니다. 지금 그대로… | 6 | 걷음 | 막지 않는 조언 한 줄 — 지워도 동작 같음 |
| plugins/spec-distill/skills/context-build/SKILL.md:80 | `context-state: REJECT …` 면 그 줄을 보이고 멈춘다 … 판결이 아니면 그 출력을 보이고 멈춘다 | 2 | 줄임 | 알림 — 멈춘 사유를 알리는 것은 남기고 「그 줄을」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:162 | 사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다 | 4 | 줄임 | 화면 꼴을 상태 기록 꼴에 묶음 — 상태 기록(이어 가기 · Step A 재료)은 남기고 화면 꼴 묶음은 뗌. `## R<n>` · «지금 이해» 를 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/SKILL.md:162 | 단 «추천: 없음 — <이유>» 는 상태 파일에만 쓰고 화면의 질문에는 표시를 두지 않는다 | 3 | 걷음 | 추천 표시 규칙 |
| plugins/spec-distill/skills/context-build/SKILL.md:162 | «지금 이해» 끝의 `사실로 보고 직접 답한 질문 <N>개 — <질문 · 찾은 답 한 줄씩>` | 4 | 줄임 | 알림 — 묻지 않고 스스로 정한 것을 밝히는 공시는 남기고 꼴은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:162 | `줄인 사실 <N>개` … 출력에는 수만 붙이고 … 「전부 보기」라고 하면 그 원문을 그대로 보인다 | 4 | 걷음 | 화면 분량 · 꼴 규칙(상태 기록은 따로 남음) |
| plugins/spec-distill/skills/context-build/SKILL.md:164-180 | 라운드 틀 `## R<n>` / `### 지금 이해` / `### 다음 결정` / `### 질문` / `### 답 → S<m>` | 4 | 줄임 | 화면 결과 글 틀 — 상태 파일 기록 꼴로는 남길 수 있으나(확인 줄 · 조사 블록이 그 안에 삶) 화면 꼴 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:168 | <확인한 사실과 그 라운드에 바뀐 것 — 한두 문장(사용자 문제 서술은 다시 쓰지 않는다)… | 4 | 걷음 | 분량 · 내용 꼴 |
| plugins/spec-distill/skills/context-build/SKILL.md:169 | 끝줄 «조사 호출 <n>/<limit> · 이 라운드 본체 직접 <e>» | 6 | 걷음 | 매 라운드 고정 줄 — 상한 도달은 saturation.md 가 따로 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:169·495 | 재개방이면 «→ <차원> 재개방: <사유>» | 6 | 줄임 | 상태 변화 알림은 남기고 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:172 | `OQ<n>: <무엇을 정하는지 한 줄> · 추천: <권한 선택지 이름 \| 없음 — <이유>>` | 4 | 줄임 | OQ 번호는 open_decisions → brief §0 · §3(check_brief.py)로 이어지는 기계 쪽 — 화면에 이 꼴로 보일 필요는 없음 |
| plugins/spec-distill/skills/context-build/SKILL.md:176 | <선택지마다 한 줄 — 「<라벨>」 — <설명>> | 4 | 걷음 | 화면 꼴 |
| plugins/spec-distill/skills/context-build/SKILL.md:183-185 | 라운드마다 AskUserQuestion 1회다. 기본은 질문 1개이고 … 같은 호출에 질문을 여럿 묶을 수 있다 | 3 | 모름 | 라운드(R<n> · S<m> 기록) 단위와 묶여 있어 동작인지 질문 꼴인지 가르기 어려움 |
| plugins/spec-distill/skills/context-build/SKILL.md:186 | question 본문은 무엇을 정하는지·용어·기술 사실을 푼다 | 4 | 걷음 | 질문 글 내용 지시 |
| plugins/spec-distill/skills/context-build/SKILL.md:187-188 | 되묻기 — … 그 라운드의 질문은 이유·사례·실패 조건 중 하나를 되묻고 모델의 추측을 선택지 하나로 둔다 | 3 | 줄임 | 약한 답을 되묻는 동작은 남기고 선택지 구성 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:190 | 다음 질문의 선택지에 「이 주제를 더 파기」를 둔다 | 3 | 줄임 | 더 팔지 사용자가 여는 동작은 남기고 라벨 글자는 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:194 | 넘어간 질문은 그 라운드 «지금 이해»에 `밀린 질문 <N>개 — <한 줄씩>` 으로 보인다 — 숨은 후순위를… | 4 | 줄임 | 알림(숨은 후순위 없음)은 남기고 꼴은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:195-198 | steelman 절차의 질문 — … 그 파일의 규약(선택지 순서·라벨·추천 표기·시점)을 따르고 | 3 | 줄임 | 고정 질문을 가리키는 문장 — 시점(언제 묻는가)만 남김 |
| plugins/spec-distill/skills/context-build/SKILL.md:199 | 인자 없이 부른 경로의 R1 은 … «지금 이해»를 «아직 없음»으로 두고 | 6 | 걷음 | 화면 고정 문구 |
| plugins/spec-distill/skills/context-build/SKILL.md:207-209 | `- 확인 RC3 — 확인 — <경로>#<앵커> — 주장과 일치` / `— 반증 —` / `— 미확인 —` | 7 | 남김-기계 | check_brief.py 가 audit §5 `확인 RC<n>` 줄을 읽음(없으면 red) + finishing.md Step A 6 펜스 |
| plugins/spec-distill/skills/context-build/SKILL.md:209 | `미확인` 은 라벨로 **보인다** — 조용히 흡수하지 않는다 | 6 | 남김-알림 | 확인 못 한 것을 숨기지 않게 |
| plugins/spec-distill/skills/context-build/SKILL.md:214-215 | 웹 주장(`evidence[]`)은 … 1차 자료로 한 번 더 확인하거나 «지금 이해»에 「확인 못 함」으로 둔다 | 6 | 줄임 | 알림 — 확인 못 함을 밝히는 것은 남기고 글자는 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:216-219 | 조사 항목 줄 끝에 레포 `[RC3 → OQ1]` · `[RC3 → 없음]`, 웹 `[→ OQ1]` … 첫 줄 끝에 | 7 | 남김-기계 | check_brief.py 가 §4 · §5 첫 줄 끝 연결을 읽음(본문 줄이면 red) |
| plugins/spec-distill/skills/context-build/SKILL.md:154-158 | 치환 토큰은 `<REDACTED>` 또는 `<REDACTED:라벨>` 형태로 씁니다 | 7 | 남김-기계 | check_verbatim_coverage.py 가 이 토큰 집합으로 L2 를 advisory 로 강등 — 보안에도 닿음 |
| plugins/spec-distill/skills/context-build/SKILL.md:231-232·262·277·360·366 | 공시는 loud advisory + audit §2 unavailable 사유 / + 본체 직접 조사로 강등 | 6 | 남김-알림 | 조사 장치를 못 띄운 사실을 숨기지 않게 |
| plugins/spec-distill/skills/context-build/SKILL.md:242 | `echo "[spec-distill] 조사 주장 계약을 읽지 못했다(cat rc $claims_rc): … 이 장치를 dispatch 하지 않는다…"` | 6 | 줄임 | 알림 — 글자 고정은 뗌(모델 지시 섞임) |
| plugins/spec-distill/skills/context-build/SKILL.md:255 | 외부는 web sweep(아래 R2), 표기 `[from-web]` | 5 | 모름 | 어디(화면 · brief)에 붙이는 표기인지 불분명 · 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/SKILL.md:259 | 매 라운드의 «지금 이해»·«질문» 에 어떤 path 인지 명시하십시오 | 4 | 걷음 | 화면 꼴 |
| plugins/spec-distill/skills/context-build/SKILL.md:267·350·454·510 | `echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."` | 6 | 줄임 | 알림(설정 판독 실패) — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:272·355·459·515 | `[모델 등급] <agent>: 센 → <고른 등급> — <이유>` 한 줄을 알린다 | 6 | 줄임 | 기본에서 벗어난 판단을 밝히는 알림 — 글자 고정은 뗌(걷음으로 볼 수도 있음) |
| plugins/spec-distill/skills/context-build/SKILL.md:288-289 | 여럿을 함께 띄우면 «지금 이해»에 무엇을 왜 함께 띄웠는지 한 줄 적는다 | 4 | 걷음 | 화면 내용 지시 |
| plugins/spec-distill/skills/context-build/SKILL.md:306 | 후보마다 정보 여섯 칸 … 칸은 … 들여쓴 본문 줄에 한 칸 한 줄로 … 출처는 «키» 로 적어 audit §7 에 선언 | 7 | 모름 | brief §4 칸 꼴 — 연결 · RC 위치는 check_brief.py 가 읽지만 여섯 칸 글자(「공식인가」 등)를 읽는 곳 못 찾음(existing-first.md 는 다른 구역) |
| plugins/spec-distill/skills/context-build/SKILL.md:307 | 바깥 것은 사용자 검토 뒤에만 쓴다 — 후보와 차이를 보이고 묻는다 | 3 | 줄임 | 묻는 동작은 남기고 보일 내용 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:308 | 만들 것이 없는 일(조사 · 결정만)이면 건너뛰고 이유를 적는다 | 6 | 남김-알림 | 건너뛴 것을 밝힘 |
| plugins/spec-distill/skills/context-build/SKILL.md:326 | `[spec-distill] web 비활성 — open-researcher 를 띄우지 않는다… 「웹이 꺼져 확인하지 못함」으로 «지금 이해»에…` | 6 | 줄임 | 알림 — 웹이 꺼져 확인 못 한 것을 밝히는 것은 남기고 글자는 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:340 | `[spec-distill] 신선한 근거 요약을 읽지 못했다(rc $fe_rc): … open-researcher 를 띄우지 않고…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:399 | 건너뛴 그 순간 … `- 모델 판단으로 건너뜀 — <자리>: <이유>` 한 줄을 덧붙인다 | 7 | 남김-기계 | check_brief.py 가 읽음(나눈 일 거부 · mapper 0 받침) |
| plugins/spec-distill/skills/context-build/SKILL.md:400 | 건너뛴 것은 끝 질문 앞에서 사용자에게 보이고, 사용자가 하라고 하면 그때 돌린다 | 6 | 남김-알림 | 빠진 검사 공시 |
| plugins/spec-distill/skills/context-build/SKILL.md:401 | (양의 정수가 아니면 60 · 5 와 한 줄 알림) | 6 | 남김-알림 | 설정값이 무시된 것을 알림(글자 지정 없음) |
| plugins/spec-distill/skills/context-build/SKILL.md:402-404 | 첫 조사 agent dispatch 직전에 아래 한 줄을 그대로 내고: `[spec-distill] 이 컨텍스트 쌓기는 조사 agent 를 최대 <limit>번까지…` | 6 | 걷음 | 고정 공시 — 상한 · 연장 질문(동작)은 saturation.md 에 그대로 |
| plugins/spec-distill/skills/context-build/SKILL.md:430-433·474 | `coverage-mapper 0 (unavailable: <이유>)` 로 적는다 / `(unavailable: 계약 배달 실패)` | 7 | 남김-기계 | check_brief.py 의 mapper 정규식이 읽음(advisory 통과) |
| plugins/spec-distill/skills/context-build/SKILL.md:432-433·475 | 게이트는 advisory 로 통과시키고 Step B 가 사람에게 보인다 | 6 | 남김-알림 | 범위 조사를 못 띄운 것을 숨기지 않게 |
| plugins/spec-distill/skills/context-build/SKILL.md:437-438·445 | loud advisory: `[spec-distill] web 비활성 — coverage-mapper가 codebase 근거만 사용` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:468-469 | `neglect_flag: true`면 다음 probe에서 neglected 차원 하나를 추천 답안으로 제시 | 3 | 줄임 | 소홀한 차원을 다루는 것은 남기고 「추천 답안」 표시 지정은 뗌 |
| plugins/spec-distill/skills/context-build/SKILL.md:479-480 | 그 문단이 비어 있으면 이 의무는 미발동이고, 그 사실을 audit §5 에 한 줄로 공시한다 | 6 | 남김-알림 | 하지 않은 검증을 밝힘 |
| plugins/spec-distill/skills/context-build/SKILL.md:486 | steelman 출력은 자기 게이트 제시 형식(`references/steelman.md` Step 3)으로 사용자 처분 S 를 받은 뒤 | 4 | 줄임 | 형식을 가리키는 문장 — 처분을 받는 동작은 남김 |
| plugins/spec-distill/skills/context-build/SKILL.md:489·544 | R1 사용자 말 그대로 — root_problem 은 … 사용자 발화를 **원문 그대로 인용**해 닫는다 | 2 | 남김-기계 | 원장 evidence 의 S 인용 · §6 원문을 check_brief.py · check_verbatim_coverage.py 가 잼 |
| plugins/spec-distill/skills/context-build/SKILL.md:544 | 다시 쓴 문장 · 확인 질문 없음 | 3 | 모름 | 「확인 질문을 하지 않는다」 는 언제 묻는가(동작)이면서 말하기 꼴 — 가르기 어려움 |
| plugins/spec-distill/skills/context-build/SKILL.md:504-505·526-527 | loud advisory 후 inline premortem … `[spec-distill] web 비활성 — blind-spot-prober 자동 생략, inline premortem으로 전환` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:523 | **`위험` 항목**(`- 위험 — <숨은 가정 \| 실패 양식>: <내용> — <근거>`)으로 기록 | 7 | 남김-기계 | brief §5 위험 줄 — check_brief.py §5 항목 판독 · roadmap_write.py check |
| plugins/spec-distill/skills/context-build/SKILL.md:526 | brief 를 쓸 때 Step A 가 줄마다 `위험` 바로 뒤에 번호를 박는다(`- 위험 K<n> — …`) | 7 | 남김-기계 | roadmap_write.py · roadmap_model.py 가 `위험 K` 를 읽음 |
| plugins/spec-distill/skills/context-build/SKILL.md:546 | trigger 0건이면 `- 검토 — steelman 0건: …` 한 줄 명시(빈 섹션 금지) | 7 | 남김-기계 | skepticism.py(check_brief.py) 가 네 토큰을 요구 |
| plugins/spec-distill/skills/context-build/SKILL.md:547 | 0건이면 `- 기각 — N/A — 전부 first-time defend+lock` 한 줄 명시(빈 섹션 금지) | 7 | 남김-기계 | check_brief.py `REJECT_NA_RE` |
| plugins/spec-distill/skills/context-build/SKILL.md:562 | 라운드 질문에서 「외부 선례 무관 — <이유>」를 선택지로 보인다 | 3 | 모름 | 게이트는 brief §4 줄과 audit §6 ☑ 로 S 를 확인 — 선택지 라벨 글자 자체를 읽는지 확인 못 함 |
| plugins/spec-distill/skills/context-build/SKILL.md:563 | brief §4 에 불릿 없는 한 줄 `외부 선례 무관(@S<m>) — <이유>` | 7 | 남김-기계 | check_brief.py · check_verbatim_coverage.py 가 「외부 선례 무관」 을 읽음 |
| plugins/spec-distill/skills/context-build/SKILL.md:566 | 모든 외부 주장은 출처 URL 필수 — payload §4 에 `[취함\|피함\|중립]` + 이유와 함께 | 7 | 모름 | URL 은 check_brief.py(§4 항목)가 재지만 `[취함\|피함\|중립]` 글자를 읽는 곳 못 찾음 |
| plugins/spec-distill/skills/context-build/SKILL.md:567-568 | **loud** 생략(crash 금지): `[spec-distill] web 비활성 — landscape 생략, codebase 근거만 사용` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/SKILL.md:582 | builder 출력은 verbatim 으로 다룬다(약화·편집 금지) | 2 | 모름 | brief §5 쪽은 check_brief.py(PN4 부분 문자열)가 재고 audit §3 원문 보존과 묶임 — 화면 쪽만 떼기 애매 |
| plugins/spec-distill/skills/context-build/SKILL.md:606-607 | `evidence` 에 `사용자-승인 박제(@사용자 종료 요청) — §Open Questions 참조` 를 적고 | 7 | 모름 | finishing 이 이 접두로 §3 이월을 가름(모델) — 이 접두를 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/SKILL.md:610 | `- 사용자 종료(@S<n>) — 포화 판정 전` / `- 사용자 종료(@S<n>) — 마지막 판정 아직` | 7 | 남김-기계 | check_brief.py `SAT_STOP_RE` |
| plugins/spec-distill/skills/context-build/references/steelman.md:13-14 | 적을 수 없으면 「orchestrator 도출」로 표기한다 | 5 | 줄임 | 모델이 지은 전제를 가리는 표시(알림)는 남기고 낱말 지정은 뗌 — audit §3 에 들어감 |
| plugins/spec-distill/skills/context-build/references/steelman.md:26 | `echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/steelman.md:35·138 | `[spec-distill] web 비활성 — steelman 자동 생략, 사용자에게 의심 방향 수동 확인 요청` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/steelman.md:39 | `[모델 등급] steelman-builder: 센 → <고른 등급> — <이유>` 한 줄을 알린다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/steelman.md:51-54 | 공시는 loud advisory + 수동 의심 게이트 전환 … 계약 배달 실패 사유를 명시한다 | 6 | 남김-알림 | 장치 실패 공시 |
| plugins/spec-distill/skills/context-build/references/steelman.md:59-60 | `미확인` … 4-block 에서 `[미확인]` 라벨로 **보인다** … 조용히 흡수하지 않는다 | 6 | 줄임 | 알림 — 숨기지 않음은 남기고 라벨 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:66·75 | 반증된 부착은 `[반증됨]` 라벨로 노출 / 4-block 의 반증 라벨은 이 하나뿐 | 6 | 줄임 | 알림 — 같음 |
| plugins/spec-distill/skills/context-build/references/steelman.md:69-70 | 확인 줄 `- 확인 RC<n> — {확인\|반증\|미확인} — <경로>#<앵커> — <사유>` | 7 | 남김-기계 | check_brief.py 확인-줄 ∀ 술어 |
| plugins/spec-distill/skills/context-build/references/steelman.md:83 | 충돌 ≥1 → `재검토 열림 — 전제 P<n> 충돌 확인 <k>건` | 6 | 걷음 | 「막힌 결정」 첫 줄 고정 문구 — 자격 판정(동작)은 남음 |
| plugins/spec-distill/skills/context-build/references/steelman.md:84 | 충돌 0 → `재검토 사유 없음 — 확인된 전제 충돌 0건` | 6 | 걷음 | 같음 |
| plugins/spec-distill/skills/context-build/references/steelman.md:85-86 | 「추천 답안」의 orchestrator 줄은 유지 또는 보완 중 하나 … switched 면 `[전제 충돌 없음]` 라벨 | 3 | 줄임 | 「전제 충돌 없이 전환을 권하지 않는다」 는 판단 규칙으로 남기고 라벨 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:87-88 | §5 항목 끝에 `— 사용자 override(전제 충돌 0)` 를 붙이고 audit §3 에도 같은 문구 | 7 | 모름 | brief 줄 꼴 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/steelman.md:89 | `premise_list_challenge` 가 … 지목하면 「막힌 결정」에 그대로 보이고 | 2 | 줄임 | 보여서 받아들일지 묻는 동작은 남기고 「그대로」 는 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:93-101 | Step 3 — 4-block 제시: 현재 이해 · 막힌 결정 · 추천 답안 · 질문 | 4 | 걷음 | 화면 글 틀 |
| plugins/spec-distill/skills/context-build/references/steelman.md:96 | 전제 목록 P1..Pn **그대로**(C2) → builder 의 `premise_list_challenge` 원문 | 2 | 걷음 | 화면에 원문 그대로 |
| plugins/spec-distill/skills/context-build/references/steelman.md:98 | 두 줄 나란히 — 「builder: <recommendation>」 / 「orchestrator: <판정> — <이유>」 | 4 | 걷음 | 화면 꼴 |
| plugins/spec-distill/skills/context-build/references/steelman.md:99 | `case_for_alternative` 와 `case_for_current` 를 verbatim 으로 | 2 | 걷음 | builder 출력을 화면에 원문 그대로 |
| plugins/spec-distill/skills/context-build/references/steelman.md:99-100 | evidence 는 항목마다 `[부착 P<n>]` 또는 `[비부착]` … `repo_claims` 도 `[확인]` / `[반증됨]` / `[미확인]` | 5 | 줄임 | 반증 · 미확인 노출(알림)은 남기고 라벨 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:101 | 마지막 줄 「근거 N 중 부착 M · 리포 주장 K 중 확인 J」 | 6 | 걷음 | 화면 고정 줄 |
| plugins/spec-distill/skills/context-build/references/steelman.md:102 | `AskUserQuestion` 선택지 **고정 순서** 유지 / 보완 / 전환 / 보류 — 추천을 첫 자리로 옮기지 않는다 | 3 | 걷음 | 선택지 순서 규칙 |
| plugins/spec-distill/skills/context-build/references/steelman.md:102 | 추천 표시는 출처 라벨뿐이다: `(builder 추천)` · `(orchestrator 추천)` · `(builder·orchestrator 추천)` · `(builder 추천 · 전제 충돌 없음)` | 3 | 걷음 | 추천 표시 규칙 — 이 꼬리를 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/steelman.md:102 | 도구·라운드 규약의 `(Recommended)`·`(권장)` 접미사는 붙이지 않는다 | 3 | 걷음 | 추천 표시 규칙 |
| plugins/spec-distill/skills/context-build/references/steelman.md:102 | 설명은 그때 나온 대안과 … 버려질 전제를 담아 쓴다 … 그 출력에 없으면 지어내지 않고, 고른 뒤에 묻는다고 쓴다 | 3 | 줄임 | 「지어내지 않는다」 는 정직 규칙으로 남기고 설명 내용 · 문구 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:102 | builder 의 kept / refined / switched 는 유지 / 보완 / 전환이다 | 5 | 모름 | 화면 낱말 대응이면서 §5 `verdict: kept` 영어 토큰(check_brief.py)과 짝 |
| plugins/spec-distill/skills/context-build/references/steelman.md:104 | context-build 는 builder 출력을 **약화·편집하지 않는다** — verbatim 계약이다 | 2 | 모름 | 화면 쪽은 꼴 규칙이나 brief §5 · audit §3 쪽은 check_brief.py(PN4)가 잼 — 섞임 |
| plugins/spec-distill/skills/context-build/references/steelman.md:110-117 | §5 항목 꼴 `- 기각 — <…> → <이유> — verdict: kept — ST<N> — 부착 M/N` 외 셋 · `- 보류 — …` | 7 | 남김-기계 | check_brief.py(§5 verdict · 기각 계수) · skepticism.py(bijection A) |
| plugins/spec-distill/skills/context-build/references/steelman.md:113-114 | 게이트 **직후** `AskUserQuestion` 1회(자유 텍스트)로 취함/버림을 받아 | 3 | 줄임 | 묻는 동작은 남기고 질문 꼴(자유 텍스트) 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/steelman.md:119-122 | audit §3 `#### ST<N> — <요지>` 블록 순서: dispatch 입력 → builder 출력 verbatim → 게이트-전 확인 → 사용자 선택 | 7 | 남김-기계 | check_brief.py · skepticism.py 가 §5 ↔ audit §3 `ST<N>` 대조 |
| plugins/spec-distill/skills/context-build/references/steelman.md:128 | `- 검토 — steelman 0건: 검토한 방향 <N>개 · 전제 <P1..Pn> · trigger 후보 <…> → 기각 이유 <…>` | 7 | 남김-기계 | skepticism.py 가 네 토큰 요구 |
| plugins/spec-distill/skills/context-build/references/steelman.md:139-140 | §5 항목은 사용자 판단을 근거로 기록하되 URL 부재 사유를 명시한다 | 6 | 남김-알림 | 웹 근거가 없음을 밝힘 |
| plugins/spec-distill/skills/context-build/references/saturation.md:5 | 줄 형식은 끝의 `### audit §2 줄` 이 정본이고 `check_brief.py gate` 가 그 글자를 읽는다 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/saturation.md:11-13·18·21 | 양의 정수가 아니면 60 으로 두고 그 사실을 한 줄로 알린다 / echo `… 가 양의 정수가 아니다 — 60 으로 둔다.` | 6 | 줄임 | 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/saturation.md:29-31 | 그 순간 한 줄을 그대로 낸다: `[spec-distill] 조사 호출 상한 도달 — <n>/<limit>. 연장 · 판정 · 종료 중 고르세요.` | 6 | 줄임 | 알림(상한 도달) — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/saturation.md:33 | `<n>/<limit>` 뒤에 `, 띄우려는 <k>개가 남은 <r>번보다 많다` 를 붙인다 | 6 | 줄임 | 같음 |
| plugins/spec-distill/skills/context-build/references/saturation.md:35-41 | 선택지 「같은 크기만큼 연장」 · 「지금 포화 판정으로」 · 「컨텍스트 쌓기 종료」 | 3 | 줄임 | 셋 중 하나를 받는 동작은 남기고 라벨은 뗌 — check_brief.py 는 `상한 도달` 접두만 읽고 라벨 글자 읽는지 확인 못 함 |
| plugins/spec-distill/skills/context-build/references/saturation.md:43 | `- 상한 도달 <n>/<limit> — 사용자 선택 S<m>: …` 을 … 대기 줄에 덧붙인다 | 7 | 남김-기계 | check_brief.py 사건 줄 판독 |
| plugins/spec-distill/skills/context-build/references/saturation.md:63 | `echo "[모델 등급] 설정을 읽지 못해 …"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/saturation.md:68 | `[모델 등급] saturation-judge: 센 → <고른 등급> — <이유>` 한 줄을 알린다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/saturation.md:79-81 | 판정마다 사용자에게 한 줄을 그대로 낸다 … `[spec-distill] 포화 판정 <k>/<saturation_limit>: <포화 \| 아직 — …>` + 같은 줄을 «지금 이해»에도 | 6 | 걷음 | 진행 공시 고정 문구 — 판정 · 이후 동작은 그대로 |
| plugins/spec-distill/skills/context-build/references/saturation.md:85-91 | `- 포화 판정 <k>: 포화 — <basis 요지>` / `… 사용자 판단 포화(@S<m>) — 조사 불필요` / `… 아직 — 빈 곳 <g>개` | 7 | 남김-기계 | check_brief.py `SAT_LINE_RE` |
| plugins/spec-distill/skills/context-build/references/saturation.md:87-89 | 다음 라운드 질문에 「조사 불필요 — 판단만 남음」 선택지를 이유와 함께 둔다 … `OQ<n>` 을 들고 … 한 줄씩 | 3 | 줄임 | 선택지를 내는 조건(동작)은 남기고 라벨 · 이유 꼴은 뗌 — check_verbatim_coverage.py 는 그 S 의 chosen 을 봄(라벨 글자 아님) |
| plugins/spec-distill/skills/context-build/references/saturation.md:96-97 | 판정자의 `novelty` 와 본체의 `research_log` 표시가 다르면 그 라운드의 «지금 이해»에 한 줄로 보인다 | 6 | 남김-알림 | 판정 불일치 경고 |
| plugins/spec-distill/skills/context-build/references/saturation.md:105-106 | 그 빈 곳을 사용자에게 보인 뒤 `AskUserQuestion` 1회로 「한 번 더 조사」 · 「포화로 보고 종료」 · 「컨텍스트 쌓기 종료」 | 3 | 줄임 | 묻는 동작은 남기고 라벨은 뗌 |
| plugins/spec-distill/skills/context-build/references/saturation.md:109-111 | 「한 번 더 조사」 → `- 포화 판정 <k>: 아직 — 반복 빈 곳 재조사(@S<m>)` 외 둘 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/saturation.md:116-118 | 한 줄을 낸다: `[spec-distill] 포화 판정 불가 — <사유>` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/saturation.md:120 | `AskUserQuestion` 1회로 「포화로 보고 종료」 · 「조사 계속」 중 하나를 받는다 | 3 | 줄임 | 묻는 동작은 남기고 라벨은 뗌 |
| plugins/spec-distill/skills/context-build/references/saturation.md:124-125 | `- 포화 판정 <k>: 사용자 판단 포화(@S<m>) — 판정 불가(<사유>)` / `… 판정 불가(<사유>) — 조사 계속(@S<m>)` | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/saturation.md:131-133 | 한 줄을 낸다: `[spec-distill] 포화 판정 상한 도달 — <k>/<limit>. 연장 · 포화로 보고 종료 · …` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/saturation.md:135 | `AskUserQuestion` 1회로 「같은 크기만큼 연장」 · 「포화로 보고 종료」 · 「컨텍스트 쌓기 종료」 | 3 | 줄임 | 묻는 동작은 남기고 라벨은 뗌 |
| plugins/spec-distill/skills/context-build/references/saturation.md:136-137 | `- 판정 상한 도달 <k>/<limit> — 사용자 선택 S<m>: …` · 잇는 줄 둘 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/saturation.md:144-146 | `- 모델 판단으로 건너뜀 — 범위 조사: <이유>` · `— 맹점 조사:` · `— 포화 판정:` | 7 | 남김-기계 | check_brief.py 건너뜀 줄 판독 |
| plugins/spec-distill/skills/context-build/references/saturation.md:157-167 | audit §2 줄 정본 — `- 조사 호출 <n>/<limit> (장치별: 커버리지 <a> · …)` 외 열 줄 | 7 | 남김-기계 | check_brief.py(`SAT_LINE_RE` · mapper · 사건 줄 접두 · 「조사 호출」) |
| plugins/spec-distill/skills/context-build/references/saturation.md:169 | 장치 이름(`coverage-mapper`)은 mapper 줄 밖에 쓰지 않는다 | 5 | 남김-기계 | check_brief.py 하한 검사가 그 글자의 첫 매치를 읽음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:31-35 | 세 숫자를 한 줄씩 보인다. 숫자마다 근거 번호를 괄호에 … 보기: `따로 승인할 수 있는 덩어리 3 (C1 · C2 / OQ2 · RC3 / D5)` | 4 | 줄임 | 판단 재료를 보이는 동작은 남기고 줄 꼴 · 보기 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:36 | 권고 한 줄 — 「하나로 충분해 보인다 — <이유>」 또는 「나누는 게 좋아 보인다 — <이유>」 | 6 | 걷음 | 고정 문구 |
| plugins/spec-distill/skills/context-build/references/finishing.md:41-42 | question: "신호 셋 — 덩어리 <n> · 파일 영역 <n> · 원문 갈래 <n>. 이 일을 어떻게 진행할까?", header: "분해 판단" | 3 | 걷음 | 고정 질문 글자 |
| plugins/spec-distill/skills/context-build/references/finishing.md:44-45 | {label: "spec 하나로"} · {label: "나눈다 — 확정 뒤 로드맵 잡기로"} | 3 | 줄임 | 나눌지 묻는 동작은 남기고 라벨은 뗌 — 라벨을 읽는 스크립트 못 찾음(모델이 갈래) |
| plugins/spec-distill/skills/context-build/references/finishing.md:52 | Step A 가 §7 첫 줄에 `분해됨 — <로드맵 경로>` 를 쓰고 | 7 | 남김-기계 | check_brief.py · roadmap_draft_entry.py 가 읽음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:69·71 | 모델 추론은 … 본문에 ✎ 프로즈로 / §6 의 표시는 … 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론 | 7 | 남김-기계 | check_verbatim_coverage.py(source_mismatch 가 ☑ · 🗣 대조) · check_brief.py 글리프 판독 |
| plugins/spec-distill/skills/context-build/references/finishing.md:87 | payload §6 맨 앞에 앵커 줄 `- **S1** 🗣 최초 요청:` 한 줄만 두고 | 7 | 남김-기계 | check_brief.py · check_verbatim_coverage.py 앵커 판독 |
| plugins/spec-distill/skills/context-build/references/finishing.md:92·94·95 | `printf … "[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: …"` · `원자료 판결 종료 코드 ${rc} — …` | 6 | 줄임 | 알림(모델 지시 섞임) |
| plugins/spec-distill/skills/context-build/references/finishing.md:97 | 앵커 라벨은 「최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절)」 이고 … 손대지 않는다 | 7 | 남김-기계 | raw_source.py place 가 쓰고 check_verbatim_coverage.py(first_cell)가 라벨 대조 |
| plugins/spec-distill/skills/context-build/references/finishing.md:98 | 앵커 줄을 `- **S1** 🗣 최초 요청(원자료를 그대로 싣지 못함 — 모델이 줄인 글. 원자료는 …):` 로 | 7 | 남김-기계 | check_verbatim_coverage.py first_cell 라벨 대조 |
| plugins/spec-distill/skills/context-build/references/finishing.md:98 | 사용자에게 `원자료를 그대로 싣지 못했다 — 결과물 문법이 받지 않는 줄 <n>개(첫 줄: …). 첫 칸에는 seed 전문…` 한 줄 | 6 | 줄임 | 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:99 | 앵커 줄을 `- **S1** 🗣 최초 요청(원자료를 찾지 못함 — 모델이 줄인 글):` 로 | 7 | 남김-기계 | first_cell 라벨 대조 |
| plugins/spec-distill/skills/context-build/references/finishing.md:101 | `[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: <경로>` 줄이 나오면 … 그 줄을 그대로 보인다 | 2 | 줄임 | 알림 — 「그대로」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:102 | 판결 줄 없이 끝나면 … 끝맺음을 멈추고 펜스 출력을 그대로 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:104 | 값 자체는 보이지 않고 `첫 칸에 실을 글에 비밀값으로 보이는 값이 있다 — <원문 절 \| 질문 전체 절> <k>째 줄, …` 값마다 한 줄 | 6 | 남김-보안 | 비밀값 경고 — 값을 화면에 내지 않는 규칙 포함 |
| plugins/spec-distill/skills/context-build/references/finishing.md:104 | `AskUserQuestion` 하나로 묻는다 — 「기록부터 가린다」 · 「비밀값이 아니다 — 그대로 싣는다」 · 「멈춘다」 | 3 | 남김-보안 | 비밀값을 실을지 묻는 동의 질문 |
| plugins/spec-distill/skills/context-build/references/finishing.md:104 | 「기록부터 가린다」를 권한다 | 3 | 남김-보안 | 보안 쪽 기본값 추천 |
| plugins/spec-distill/skills/context-build/references/finishing.md:105 | 같은 표시로 함께 가린 뒤 `가린 자리 <N>곳 — <파일 · 절 · 줄>` 을 보인다 | 6 | 줄임 | 사용자 파일을 고친 결과 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:105 | `이 값은 git 이력의 옛 커밋에 남아 있다 — 값을 폐기하고 바꾸는 것이 먼저다` 한 줄을 보인다 | 6 | 남김-보안 | 비밀값 유출 경고 |
| plugins/spec-distill/skills/context-build/references/finishing.md:108-112 | 앵커 줄은 열 0 의 `- **S<N>**` 꼴만 받습니다 … 열 0 펜스에 그대로 … 펜스 글자는 … 길게 | 7 | 남김-기계 | check_brief.py · check_verbatim_coverage.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:113-114 | 이 검사를 돌리지 못하면(검사 불가) 게이트가 막고 사용자에게 계속할지 묻습니다 | 6 | 남김-알림 | 검사 불가를 숨기지 않음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:115-120 | sentinel 한 줄(`# confirmed 0건 — 사용자가 전부 잠정으로 판단`)을 **반드시** … 한 줄 전체가 그 문구여야 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:128-133 | 닫힌 행의 evidence 는 … `S<N>` 을 인용 · `사용자-승인 박제(@S12) — §Open Questions 참조` · `(재개방 <n>회 — <마지막 사유>)` | 7 | 남김-기계 | check_brief.py(`evidence cites no S<N> anchor` · 재개방) — 「사용자-승인 박제」 접두를 읽는 곳은 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:134-140 | audit §2 Budget 의 **불릿(데이터) 줄**에 `coverage-mapper <k>` · `coverage-mapper 0 (unavailable: <이유>)` | 7 | 남김-기계 | check_brief.py mapper 정규식 |
| plugins/spec-distill/skills/context-build/references/finishing.md:141-145 | 조사 호출 줄 한 줄 … 대기 줄 블록을 글자 그대로 순서대로 옮겨 … 다시 짓거나 요약하지 않고 | 7 | 남김-기계 | check_brief.py 가 마지막 판정 줄을 읽음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:146-147 | `- 대체됨: <앞 믿음> → <바로잡은 사실> (조사 <n>)` 줄을 … audit §5 에 글자 그대로 | 7 | 모름 | 읽는 스크립트 못 찾음(줄 꼴의 정본 fresh-evidence.md 는 다른 구역) |
| plugins/spec-distill/skills/context-build/references/finishing.md:148 | `- 확인 RC<n> — …` 줄을 라운드 순서대로 audit `## 5. 프로세스 로그` 에 글자 그대로 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:150-152 | `- 위험 K<n> — <숨은 가정 \| 실패 양식 \| 리뷰 참고> …` · 지운 번호는 다시 쓰지 않는다 | 7 | 남김-기계 | roadmap_write.py check · roadmap_model.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:157-161 | 결정 연결 `[RC3 → OQ1]` · `[RC3 → 없음]` · `[→ OQ1]` · 복수 `[RC3 → OQ1 · OQ4]` · 첫 줄 끝 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:162 | 역참조 `- OQ1: <한 줄> → 근거 RC3` | 7 | 남김-기계 | check_brief.py(§3 · §0 대조) |
| plugins/spec-distill/skills/context-build/references/finishing.md:164-170 | §0 `- OQ1 [열림] — <한 줄> → 근거 RC3` / `- OQ4 [해결 ⟨S2⟩] — …` · §3 `— 해결: <한 줄>` | 7 | 남김-기계 | check_brief.py 가 해결 토큰 S 를 §6 에서 확인 |
| plugins/spec-distill/skills/context-build/references/finishing.md:183-192 | V2 펜스 — payload §4 · §5 의 RC<n> ↔ audit §5 `확인 RC<n>` 차집합 | 7 | 남김-기계 | 이 펜스 자체(comm) + check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:196-197 | V1 판정이 `반증` 이었던 항목은 … §5 에 *원래 / 재결정 / 근거* 세 칸으로 | 7 | 모름 | 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:209 | 첫 줄이 `brief-risk: FAIL 못 읽었다: …` 면 … 그 줄을 그대로 보이고 멈춘다 · rc 2 는 … 출력을 그대로 보이고 | 2 | 줄임 | 알림 — 「그대로」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:236 | 상한 뒤의 추가 라운드는 사용자가 … 고른 선택지 이름이나 기타 칸에 쓴 말을 승인으로 남겨(출처와 함께 기록) | 3 | 남김-기계 | docreview_state.py begin-round `--extra-approval` 로 기록(reviewing-brief extra-approval 펜스) |
| plugins/spec-distill/skills/context-build/references/finishing.md:243 | 그 닫힌 질문을 `AskUserQuestion` 선택지로 다시 묻는다 — 닫는 선택지(「외부 선례 무관」 · 「조사 불필요」) · 「조사 계속」 | 3 | 줄임 | 다시 묻는 동작은 남기고 라벨은 뗌 — check_verbatim_coverage.py 는 chosen 기록을 봄(라벨 글자 아님) |
| plugins/spec-distill/skills/context-build/references/finishing.md:244 | 새 포화 판정 줄(`- 포화 판정 <k>: 사용자 판단 포화(@S<n>) — 조사 불필요`) | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:245 | 멈춤 문장이 그 사실을 함께 알린다 | 6 | 남김-알림 | 다시 이을 수 없음을 숨기지 않음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:254-257 | 공통 계약(순서 · 두 가드 · 예외 경로)은 proceed-gate.md … 이 skill 의 **어휘**(확정 후보 제시 · 옵션 라벨 · 다음 세션 줄…) | 4 | 줄임 | 질문 꼴의 정본(references/proceed-gate.md — 다른 구역)을 가리킴; 게이트를 거치는 동작은 남김 |
| plugins/spec-distill/skills/context-build/references/finishing.md:273-278 | 확정 후보 목록을 **프로즈로** 출력 · 각 후보를 `<id> — <statement> (source, ⟨S<N>⟩)` 한 줄로 · 제외 항목도 이유와 | 4 | 줄임 | 확정(동의) 대상을 보이고 고르게 하는 동작은 남기고 꼴은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:280 | 함께 보이는 공시 — … 이 순서로 보입니다. 접지 않습니다 | 4 | 줄임 | 공시는 남기고 순서 · 접음 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:282-283 | `§1 <Goal \| Non-goal>: <줄> — 출처 ⟨S<n>⟩ \| 모델 추론` · 「모델 추론」 줄은 사용자가 말하지 않은 목표 | 4 | 줄임 | 모델이 지은 목표를 드러내는 공시(알림)는 남기고 화면 꼴은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:285-286 | `확정으로 올리지 않은 발화 <N>개 — S<n> · <한 줄 이유>` · 0개면 `확정으로 올리지 않은 발화 0개` | 6 | 줄임 | 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:287 | `위험으로 보낸 참고 <N>개 — <id> · <이유>` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:288-289 | `출처를 가르지 못한 seed 문장 <N>개 — 붙여넣기라 분류기를 못 돌림` … 그 줄을 다시 보입니다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:291-292 | §1 줄을 고치거나 빼고(출처 표시도 함께, 줄 끝 `⟨S<n>⟩` \| `⟨모델 추론⟩` 모양을 지킨다) | 7 | 남김-기계 | check_brief.py §1 출처 표시 검사 |
| plugins/spec-distill/skills/context-build/references/finishing.md:302-311 | question: "확정 목록을 두 번 고쳤습니다. 어떻게 할까요?", header: "확정 목록" | 3 | 걷음 | 고정 질문 글자 |
| plugins/spec-distill/skills/context-build/references/finishing.md:307-309 | {label: "계속 고친다(2번 더)"} · {label: "지금 목록으로 확정"} · {label: "brief 만 종료"} | 3 | 줄임 | 세 갈래(동작)는 남기고 라벨은 뗌 — 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:343·345·347·349 | `[spec-distill] 참고(advisory) 목록 건너뜀 — …(위 사유 · PAYLOAD=…). … 게이트 앞 글에 싣는다.` 외 셋 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:351 | `[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다…` / `… 「이어 씀」을 고른다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:362-363·387·390 | `[spec-distill] 참고 목록 판독 · 표시 실패(rc …)` · `참고 목록 표시도 실패했다` · `참고 전부 보기 실패 — …` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:370 | 펜스 출력(머리 한 줄 + 항목 줄 + `외 K건` …)과 `[spec-distill]` 줄을 그대로 보입니다 | 2 | 줄임 | 참고 목록 · 실패 공시를 보이는 것(알림)은 남기고 「그대로」 는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:372-373 | 「표시도 실패했다」 줄이 나왔으면 … 그 사실을 B-2 에 싣습니다 · 그 `[spec-distill]` 줄을 B-2 에 싣습니다 | 6 | 남김-알림 | 사용자가 보지 못한 항목을 숨기지 않음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:375-376 | 접는 줄이 있으면 … `AskUserQuestion` 한 번 — 「참고 전부 보기」 · 「접은 채로 둔다」 | 3 | 걷음 | 보이는 분량만 가르는 질문 — 박제(동작)는 어느 쪽이든 같음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:394-396 | `print("참고 전부 %d건" …)` · `print("- [%s] %s — %s" …)` | 6 | 걷음 | 화면 꼴 |
| plugins/spec-distill/skills/context-build/references/finishing.md:406-407 | §3 `- OQ<n>: [참고 · <category>] <summary> (리뷰 <id>)` · §0 `- OQ<n> [열림] — [참고 · <category>] <summary>` | 7 | 남김-기계 | OQ 머리 · `[열림]` 은 check_brief.py — `[참고 · …]` 글자를 읽는 곳은 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:408 | §5 `- 위험 K<n> — 리뷰 참고 \| [<category>] <anchor> — <summary> (리뷰 <id>)` | 7 | 남김-기계 | roadmap_write.py · check_brief.py |
| plugins/spec-distill/skills/context-build/references/finishing.md:437 | `[spec-distill] 나눈 일은 건너뛴 리뷰 부품을 돌려야 끝낼 수 있다 — 추가 라운드를 열거나…` 를 보이고 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:443 | 질문 앞에 B-0 의 확정 후보와 B-2 의 게이트 앞 글 목록을 같은 순서 · 같은 규칙으로 보인다 | 4 | 줄임 | 공시는 남기고 순서 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:448-449 | question: "context brief 를 만들었다: <brief-path> (구조 검사 통과 · 리뷰 …). <경고 줄…>. 전문: <경로>. superpowers 가 없어…", header: "끝내기" | 3 | 줄임 | 경고 줄을 질문에 싣는 것(알림)은 남기고 질문 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:451-453 | {label: "확정하고 끝낸다"} · {label: "확정 목록 수정"} · {label: "brief만 종료"} | 3 | 줄임 | 확정 동의 갈래(동작)는 남기고 라벨은 뗌 — 라벨을 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:460 | 나눈 일이면 첫 선택지를 「확정하고 이어서 로드맵 잡기」로 … 「superpowers 가 없어도 로드맵 잡기는 이어 간다.」 로 바꾼다 | 3 | 줄임 | 같음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:463 | 끝에 `[spec-distill] superpowers 가 없어 다음 단계를 열지 못했다 — 설치한 뒤 새 세션에서 아래 줄로 잇는다.` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:467 | `[spec-distill] superpowers 가 없어 이어 갈 다음 단계가 없다.` 한 줄을 보이고 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:474-476 | loud advisory 후 STOP: `[spec-distill] brief '<brief-path>' 부재 — 재작성/세션 리셋 필요` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:480-495 | 게이트를 띄우기 전에 … 프로즈로 출력: 1 리뷰 게이트 결과 · 2 남은 항목 · 3 경고 · 4 건너뛴 것 | 4 | 줄임 | 경고 · 빠진 검사 공시(알림)는 남기고 순서 · 꼴은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:483 | `approval_label` · `round_reviewed` · `unreviewed_reason` 을 그대로 싣고, … 기억해 라벨을 붙이지 않습니다 | 2 | 남김-알림 | 「미검증」 · 리뷰 미완을 기억으로 덮지 않게 |
| plugins/spec-distill/skills/context-build/references/finishing.md:488 | 경고를 한 줄씩 쉬운 말로 쓴다(원문 사유 토큰은 괄호에) | 1 | 걷음 | 쉬운 말 규칙(경고를 싣는 것 자체는 아래 행들) |
| plugins/spec-distill/skills/context-build/references/finishing.md:489-491 | 경고가 없으면 … 「이상 없음」, … 「경고 없음」 … 읽지 못한 채널은 「알 수 없음 — <사유>」 로 따로 한 줄 | 6 | 줄임 | 읽지 못한 채널을 숨기지 않는 것(알림)은 남기고 문구 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:492-495 | **건너뛴 것 <N>개** — `- <자리>: <이유>` … 「(경고에도 있다)」 … 「하게 하려면 기타 칸에 적는다」 | 6 | 줄임 | 빠진 검사 알림은 남기고 꼴 · 문구는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:500-503 | 경고(목록 3)에는 그 첫 줄의 경고 줄을 그대로 쓰고 … 「구조 검사 참고 N개」 … 스크립트가 낸 줄은 글자를 바꾸지 않는다 | 2 | 줄임 | 경고를 다 싣는 것(알림)은 남기고 「그대로 · 글자를 바꾸지 않는다」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:504 | 「이상 없음」·「경고 없음」은 그 채널들을 실제로 읽었다는 주장이므로, 조회하지 않은 채 쓰지 않습니다 | 6 | 남김-알림 | 확인 못 한 것을 「이상 없음」 으로 가리지 않게 |
| plugins/spec-distill/skills/context-build/references/finishing.md:506 | 모든 degrade record 는 게이트 앞 글에 한 줄씩 … 「전문」 줄은 … 「전문:」 줄 그대로입니다 | 2 | 줄임 | degrade 공시는 남기고 한 줄씩 · 「그대로」 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:508-514 | `advisories` 도 게이트 앞 글에 … `내부 조사 0건` · `신 계약 미적용 brief` | 6 | 남김-알림 | 게이트 advisory 를 사람에게 |
| plugins/spec-distill/skills/context-build/references/finishing.md:519-520 | question: "context brief 를 만들었다: <brief-path> (구조 검사 통과 · 리뷰 <…>). <경고 줄 …>. 전문: <경로>. 다음 단계는?", header: "다음 단계" | 3 | 줄임 | 경고 줄을 질문에 싣는 것(알림)은 남기고 질문 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:522-524 | {label: "확정하고 이어서 brainstorming"} · {label: "확정 목록 수정"} · {label: "brief만 종료"} | 3 | 줄임 | 확정 · 넘김 갈래(동작)는 남기고 라벨은 뗌 — 라벨을 읽는 스크립트 못 찾음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:533-538 | 선택지 셋의 개수 · 순서는 … 그대로이고 첫 선택지의 이름만 다음 단계에 맞춘다(이름 표) | 3 | 걷음 | 선택지 이름 · 순서 규칙 |
| plugins/spec-distill/skills/context-build/references/finishing.md:540 | 나눈 일 — 선택지만 다르다: 「확정하고 이어서 로드맵 잡기」 · 「확정 목록 수정」 · 「brief만 종료」 | 3 | 줄임 | 같음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:542 | 둘째 질문 — … 선택지는 「<모델의 제안>」 · 「brainstorming」이다 | 3 | 줄임 | 다른 다음 단계를 묻는 동작은 남기고 선택지 꼴은 뗌(정본 proceed-gate.md) |
| plugins/spec-distill/skills/context-build/references/finishing.md:559 | 다음 세션 줄 `@<brief-path> 이 context brief 로 Skill superpowers:brainstorming 을 시작하라. 시작하기 전에 …` | 6 | 모름 | 사용자가 새 세션에 붙여 넣는 명령이자 다음 모델이 따르는 지시 — 스크립트는 아니나 글자가 입력이 됨 |
| plugins/spec-distill/skills/context-build/references/finishing.md:562-563 | `[spec-distill] 다음 세션 줄을 만들 수 없다 — <사유>. brief: <PAYLOAD 값>. 새 세션에서 … 그대로 붙여 넣어…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:565 | 줄에는 … 이 문장을 싣는다 — 「시작하기 전에 ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md 의 ## 공통 지시 절을 읽고…」 | 6 | 모름 | 559 와 같음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:573 | 게이트 뒤 글에 «미커밋 — <사유>» 와 손으로 커밋할 파일 목록을 적은 채 | 6 | 줄임 | 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:574 | 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다 | 4 | 줄임 | 알림은 남기고 구성 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:577-580 | 두 줄을 *그대로 보이게* 노출 · 첫 줄은 맨 `/new` · … 두 줄을 따로 입력하라는 안내와 … 절대경로 | 4 | 모름 | `/new` 뒤 글자가 세션 이름이 되는 등 하네스가 읽는 명령 — 화면 꼴이면서 기계 입력 |
| plugins/spec-distill/skills/context-build/references/finishing.md:590 | 결과물 경로와 확정하지 않고 끝냈다는 한 줄을 보인 뒤 끝낸다 | 6 | 줄임 | 확정 안 된 채 끝남을 알리는 것은 남기고 줄 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:592 | 커밋하지 않았으면 … 사유 한 줄 · 손으로 커밋할 파일 목록 · 로드맵 잡기 줄 · 위치를 보이고 | 4 | 줄임 | 알림은 남기고 구성 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:599-600 | 펜스의 `BRIEF` 자리표를 … 바꿔 돌리고, 나온 `[spec-distill]` 줄을 그대로 보인다 | 2 | 줄임 | 커밋 결과 알림은 남기고 「그대로」 는 뗌 |
| plugins/spec-distill/skills/context-build/references/finishing.md:604 | framing 기록 파일이나 seed 파일에 … 커밋되지 않은 변경이 있으면 같은 커밋에 넣고 그 사실을 한 줄로 알린다 | 6 | 남김-알림 | 사용자의 다른 파일을 커밋에 넣는 사실을 숨기지 않음 |
| plugins/spec-distill/skills/context-build/references/finishing.md:610-653 | 커밋 펜스 echo — `[spec-distill] 커밋하지 않았다 — <사유>. 확인한 뒤 직접 커밋하라: …` · `커밋이 실패했다` · `… 커밋했다 — <sha>` · `읽은 트리: 이 작업공간` | 6 | 줄임 | 알림 — 단 「커밋하지 않았다」 · 「커밋이 실패했다」 · 「커밋했다」 글자로 모델이 다음 갈래를 가름(:572 · :592, 스크립트 아님) |
| plugins/spec-distill/skills/context-build/references/finishing.md:662 | 로드맵 잡기 줄 `/spec-distill:roadmap-draft @<결과물 절대경로>` 를 *그대로 보이게* 노출 … 「/new 후」 면 맨 `/new` 를 첫 줄로 | 6 | 모름 | 사용자가 입력할 명령 — 글자 자체가 기계 입력 |
| plugins/spec-distill/skills/context-build/references/finishing.md:663 | `[spec-distill] 다음 세션 줄을 만들 수 없다 — <사유>. 결과물: … 작업 트리 루트: …` + 의도 폴더 공백 안내 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:664 | 손으로 커밋할 파일 목록과 함께 로드맵 잡기 줄을 내고 「커밋한 뒤 입력하라」 고 알린다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/finishing.md:672 | "brief 완결!"만 narrate 하며 … 부르지 않고 설명만 하고 끝내도 polite stop · silent 종료 금지 | 4 | 모름 | 동작(같은 턴에 다음 skill 을 부름) 규칙이 중심이나 말하기 꼴을 겨눈 문장이 섞임 |
| plugins/spec-distill/skills/context-build/references/seed-input.md:27-32 | 진입 단계 2 가 … 낸 한 줄 `[spec-distill] seed 원문 대조: …` 의 두 경로로 … 그 줄이 없으면(붙여넣기) 펜스를 돌리지 않고 | 6 | 모름 | 모델이 앞서 낸 줄의 글자로 다음 동작을 가름 — 스크립트 아님(SKILL.md:60 과 짝) |
| plugins/spec-distill/skills/context-build/references/seed-input.md:33-35 | 그 출력을 그대로 R1 에 싣고 … 그 사실과 `unavailable:` 사유를 R1 «지금 이해»에 한 줄로 밝힌다(침묵하지 않는다) | 2 | 줄임 | 알림 — 「그대로 R1 에」 · 한 줄 지정은 뗌 |
| plugins/spec-distill/skills/context-build/references/seed-input.md:40-41 | R1 «지금 이해»에 `출처를 가르지 못한 seed 문장 <N>개 — 붙여넣기라 분류기를 못 돌림` 한 줄 … 함께 적는다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/seed-input.md:42 | `[spec-distill] 원자료: 찾지 못함 — 붙여 넣은 seed` · R1 에 `원자료를 찾지 못했다(붙여 넣은 seed) — seed 만 읽는다` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/seed-input.md:44-46 | 그 뒤집음을 새 `S<N>` 으로 추가하고 … §5 `기각` 에 *원래 / 재결정 / 근거* 로 남긴다. 조용히 덮어쓰지 않는다 | 7 | 모름 | 「기각」 계수는 check_brief.py 가 세지만 세 칸 꼴을 읽는 곳 못 찾음 |
| plugins/spec-distill/skills/context-build/references/state-file.md:38-39 | rc 가 0 이 아니면 그 stderr 를 보이고 멈춘다 … rc 0 이어도 stderr 에 `[spec-distill]` 줄이 있으면 그대로 보인다 | 2 | 줄임 | 알림 — 「그대로」 는 뗌 |
| plugins/spec-distill/skills/context-build/references/state-file.md:51-52 | `AskUserQuestion` 하나로 「이어 감」/「새로 시작」을 묻는다(… 설명 앞에 후보 이름을 붙인다) | 3 | 남김-보안 | 끝나지 않은 다른 세션의 진행 기록을 넘겨받을지 묻는 질문 |
| plugins/spec-distill/skills/context-build/references/state-file.md:53 | 판결이 RESUME 일 때만 … (아니면 그 줄을 보이고 멈춘다) | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:59 | 「풀린 입력」은 없음(`S1` 없음)이다 — 그 사실을 사용자에게 한 번 알린다 | 6 | 남김-알림 | 빠진 원문 공시(글자 지정 없음) |
| plugins/spec-distill/skills/context-build/references/state-file.md:71 | `[spec-distill] 원자료: 찾지 못함 — seed 경로가 상태 파일에 기록되지 않는다` 를 낸다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:72 | `[spec-distill] 원자료: 찾지 못함 — 붙여 넣은 seed` 를 낸다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:80·87 | `echo "[spec-distill] seed 옆 기록 파일(분류기용):"` · `echo "[spec-distill] 이 컨텍스트 쌓기의 원자료:"` | 6 | 모름 | 모델이 이 머리줄로 두 판결 줄을 가름(:94-95) — 스크립트 아님 |
| plugins/spec-distill/skills/context-build/references/state-file.md:82-83·86·89-90 | `printf … "[spec-distill] 판결 종료 코드 …"` · `[spec-distill] 상태 파일이 없다(…)` | 6 | 줄임 | 알림(모델 지시 섞임) |
| plugins/spec-distill/skills/context-build/references/state-file.md:96 | `[spec-distill] 원자료: 읽음 — <절대경로>` 를 낸다 | 6 | 걷음 | 성공 공시 — 지워도 동작 같음 |
| plugins/spec-distill/skills/context-build/references/state-file.md:97 | `[spec-distill] 원자료: 찾지 못함 — <사유>` 를 낸다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:98 | `[spec-distill] 원자료: 없음 — framing 없는 컨텍스트 쌓기` 를 낸다 | 6 | 걷음 | 정상 갈래 공시 |
| plugins/spec-distill/skills/context-build/references/state-file.md:99 | 펜스 출력을 그대로 보이고 `[spec-distill] 원자료: 찾지 못함 — 판결 줄이 없다(종료 코드 <n>: …)` … 첫 라운드에 함께 밝힌다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:100 | 첫 라운드의 «지금 이해» 에 `원자료를 찾지 못했다(<사유>) — seed 만 읽는다` 한 줄을 밝힌다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/context-build/references/state-file.md:105 | 옮긴다. 출력 줄을 그대로 보인다 | 2 | 줄임 | 진행 기록 파일을 옮긴 사실 알림 — 「그대로」 는 뗌 |
| plugins/spec-distill/skills/context-build/references/state-migration.md:58-61 | 사용자에게 advisory 한 줄 출력: `[spec-distill] state schema migration: coverage_mapper_dispatches/… -> research_dispatches…` | 6 | 줄임 | 상태 파일을 고친 사실 알림은 남기고 내부 키 나열 글자는 뗌 |
| plugins/spec-distill/skills/context-build/references/state-migration.md:63-64 | → "구세션 in-flight state 호환 실패 — 세션 재시작 권장" 알림 + 상태 파일 보존 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:30-31 | 인자 없이 들어왔으면(직접 호출) loud advisory 를 내고 두 경로를 사용자에게 확인한다 | 6 | 남김-알림 | 글자 지정 없음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:47·90·219·294·487·528 | `echo "[spec-distill] brief · audit · 상태 파일 중 링크를 거치거나 작업 트리 밖인 경로가 있다 … Step B 게이트 앞 글에 싣는다."` | 6 | 줄임 | 알림(모델 지시 섞임) |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:65-67 | loud advisory(`[spec-distill] brief 리뷰 degrade 원장 기록 불가 (<reason>) — 이 리뷰의 record 는 두 번째 채널로만…`) | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:71 | 발화한 스위치는 `## degrade 채널` 로 공시한다 | 6 | 남김-알림 | 꺼진 부품 공시 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:95 | `printf … "- (state 기록 실패) component=<a> axis=<b> status=<c> reason=<r>"` 두 번째 채널 줄 | 6 | 남김-기계 | brief_review_state.py `short --fallback-file` 가 읽음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:114 | `echo "[spec-distill] 리뷰 원장은 문서가 사는 레포(${doc_top})의 것을 쓴다 — 지금 작업 폴더의 레포…와 다르다."` | 6 | 줄임 | 다른 레포의 원장을 쓴다는 알림 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:120·123·126·130·132·141·144 | ledger-open echo — `세션 id 를 얻지 못해…` · `상태 폴더를 쓸 수 없다…` · `원장 정리가 실패했다…` · `다른 세션(${m_who})이 이 문서를 리뷰하고 있다…` 등 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:157 | `ledger-open: OTHER:<sid>` → `AskUserQuestion` 하나 — 「그만둠」/「이어 씀 — 표지를 내 것으로 바꾼다」 | 3 | 남김-보안 | 다른 세션의 리뷰를 넘겨받을지 묻는 질문 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:157 | 「그만둠」을 권한다 | 3 | 남김-보안 | 넘겨받기 질문의 안전 쪽 추천 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:158 | `NO_SESSION` · `NO_DIR` · `ERROR` — 그 `[spec-distill]` 줄을 보이고 record 를 남기고 | 2 | 줄임 | 알림 — 「그 줄」 지정은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:181 | `## audit §2 대기 줄` 에 `- 모델 판단으로 건너뜀 — <재비판 \| codex>: <이유>` 한 줄을 더한다 | 7 | 남김-기계 | check_brief.py |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:183 | 이 줄은 … 구조 게이트에 닿게 하고 끝 질문 앞에서 사용자에게 보인다 | 6 | 남김-알림 | 빠진 리뷰 부품 공시 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:208 | rc 3 (`[devbrew-deps] 멈춤 …`) — 펜스 출력을 그대로 보이고 멈춘다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:209 | `[spec-distill] reviewing-brief 의존 확인 실패 — 필요한 프로그램의 판을 확인하지 못했다(rc <값>)…` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:228·303 | `echo "[spec-distill] 직전 라운드 번들을 지우지도 비우지도 못했다: $BUNDLE — …해소: 그 파일을 직접 지우거나…"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:234 | `echo "[spec-distill] 구조 게이트 미통과 — 이 라운드를 시작하지 않는다 (Law 1). failures 를 고치고…"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:246 | `echo "[spec-distill] §6 원문 완전성 위반이나 닫은 답의 출처 위반이나 첫 칸 · 답 표시 위반 — …"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:247 | `echo "[spec-distill] 원문이 빠짐없이 옮겨졌는지 확인하지 못했다(… rc ${vc_rc}) — … 「멈춘다」 · 「검사 없이 계속」을 묻는다."` | 6 | 줄임 | 알림(모델 지시 섞임) |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:248 | `echo "[spec-distill] 건너뛰기 변수가 켜져 있지만 건너뛰지 않는다 — audit 「게이트 실행 기록」 절에…"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:252 | `echo "[spec-distill] 원문 완전성 검사(…)를 건너뛰고 계속한다 — 사용자가 「검사 없이 계속」을 골랐다…확인되지 않았다."` | 6 | 줄임 | 빠진 검사 경고 — 글자 고정은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:255·266 | 질문 「원문이 빠짐없이 옮겨졌는지 확인하지 못했다. 어떻게 할까?」 | 3 | 모름 | 검사 없이 진행할지 묻는 동의 질문 — 주문서의 보안 목록엔 없으나 검사 우회 동의라 남김-보안에 가까움 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:255 | 선택지 「멈춘다」 · 「검사 없이 계속」 | 3 | 남김-기계 | 「검사 없이 계속」 글자가 audit 줄 `skipped_by_user: 검사 없이 계속` 에 들어가고 같은 펜스(:240-241)가 `grep -qxF` 로 글자 대조 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:255 | 「멈춘다」를 권한다 | 3 | 모름 | 검사 우회 질문의 안전 쪽 추천 — 위 질문과 같은 이유 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:255 | audit `## 4. 게이트 실행 기록` 에 `- check_verbatim_coverage.py — exit <rc> — skipped_by_user: 검사 없이 계속 (<오늘 날짜>)` | 7 | 남김-기계 | 펜스 :240-241 의 `grep -qxF` |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:259 | `advisories` 가 비어 있지 않으면 그 줄들을 record 로 남긴다 — 「이 발화는 대조하지 못했다」가 사람에게 닿지 않으면… | 6 | 남김-알림 | 대조 못 한 것을 숨기지 않음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:261 | not_chosen — 검사 출력 `advisories` 의 「컨텍스트 쌓기를 닫은 답 …」 줄을 고쳐 쓰지 않고 그대로 사용자에게 보인다 | 2 | 줄임 | 알림 — 「고쳐 쓰지 않고 그대로」 는 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:261 | 그 닫힌 질문을 `AskUserQuestion` 선택지로 다시 묻는다(닫는 선택지 · 「조사 계속」) | 3 | 줄임 | finishing.md:243 과 같음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:262 | first_cell — 「첫 칸 위반 — …」 줄을 고쳐 쓰지 않고 그대로 사용자에게 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:263 | source_mismatch — 「표시 위반 — …」 줄을 고쳐 쓰지 않고 그대로 사용자에게 보인다 | 2 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:310 | `echo "[spec-distill] 엔진 상태 디렉토리 없음 — ${why}. 이 라운드를 시작하지 않는다(record 후 Step B)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:319 | `echo "[spec-distill] 원자료(framing 기록 파일)를 찾지 못했다(…) — 이 리뷰는 첫 칸의 seed 전문…에 견준다 (degraded)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:323 | `echo "[spec-distill] 원자료 판결을 받지 못했다(rc ${rs_rc}) — 이 라운드를 시작하지 않는다…"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:329 | `echo "[spec-distill] 번들 조립 실패(rc $blob_rc) — 이 라운드를 시작하지 않는다(record 후 Step B)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:357-358·362·689 | rc 가 0 이 아니면 … 사유를 보이고 멈춘다 / `[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다…` 외 둘 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:366-367 | 라운드 4 이상은 사용자가 승인 게이트에서 고른 선택지 이름이나 기타 칸에 쓴 말을 승인으로 남겨(출처와 함께 기록) | 3 | 남김-기계 | docreview_state.py begin-round `--extra-approval` |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:426 | `echo "[spec-distill] codex 게이트 입력 부재 — PAYLOAD=… 이 라운드의 codex 축은 없이 간다."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:431 | `echo "[spec-distill] codex 산출물 경로를 비우지 못했다 — …해소: 그 파일을 직접 지우거나…"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:440·442 | `model_skip_note=" 모델 판단으로 건너뛰었다 — 이유: …"` · `" 모델 판단 건너뜀(…)보다 위 사유가 앞선다 — …"` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:452 | `[spec-distill] codex 리뷰를 건너뛰었다 (reason: …) — 이번 리뷰는 Claude 만 봤다. 다른 모델의 시각과…(degraded).` | 6 | 줄임 | 알림 — 단 `(reason: model_skip)` 글자로 모델이 건너뜀 줄을 쓸지 가름(:186) |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:466-467 | 둘 다 꺼진 라운드에는 외부 근거가 0 이다. 그 사실은 `## degrade 채널` 의 웹 줄로 매번 공시한다 | 6 | 남김-알림 | 웹 근거 부재 공시 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:494·497·499 | `[spec-distill] 프로필 내용을 읽지 못했다(…) — 탐지 · 재비판을 dispatch 하지 않는다…` · critic 출력 비우기 실패 줄 둘 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:544·548 | `[spec-distill] 프로필의 web 값을 읽지 못했다…(degraded).` · `[spec-distill] 웹 비활성(…) — 탐지는 웹 없는 doc-critic 으로 간다…(degraded).` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:562 | 명령이 실패하면 빈 값으로 두되 그 사실을 한 줄 알린다 | 6 | 남김-알림 | 글자 지정 없음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:569·593·621 | `echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:577·601·629 | `[모델 등급] <doc-critic-web \| doc-critic \| doc-recritic>: 센 → <고른 등급> — <이유>` 한 줄을 알린다 | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:659-661 | `AskUserQuestion` 최대 4개씩 연속 호출 … 렌더 첫 줄은 첫 호출 앞 글에 한 번 … 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고 | 2 | 줄임 | 결정을 묻는 동작은 남기고 「그대로 싣고」 · 앞 글 자리 지정은 뗌(엔진 렌더 docreview_state.py ask-material 은 다른 구역) |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:661 | 선택지 설명 · 줄일 때의 규칙 넷 · 기타 칸의 「전문」은 절차서 8단계대로 한다 | 4 | 줄임 | 꼴의 정본(references/reviewing-document.md — 다른 구역)을 가리킴 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:664-668 | 1단계 선택지는 「추가 라운드 1회 열기」와 「진행 옵션으로」 둘뿐 … 「열기 / 열지 않음」 둘뿐인 그 자신의 질문 · 렌더 순서 맨 끝 | 3 | 줄임 | 상한 뒤 라운드는 사용자 승인으로만(동작) — 라벨 · 자리 지정은 뗌. 갈래는 모델이 가름 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:669 | 고른 선택지는 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다 | 3 | 남김-기계 | 그 이름이 `--extra-approval` 값으로 docreview_state.py `extra_rounds` 에 기록됨 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:680 | `channel_lines` 에는 이 skill 의 다른 채널이 낸 경고 줄 전체를 글자 그대로 넣고 | 2 | 줄임 | 경고를 전문 파일에 싣는 것(알림)은 남기고 「글자 그대로」 는 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:699 | `echo "[spec-distill] 다른 채널의 경고 줄을 전문 파일에 덧붙이지 못했다 — 질문에 싣는 경고 줄은 그대로다."` | 6 | 줄임 | 알림 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:705 | 라운드 게이트 질문에도 brief 경고 원장의 짧은 줄을 「상태」 줄 뒤에 「 · 」로 잇는다 … 「이상 없음」·「경고 없음」은 쓰지 않는다 | 4 | 줄임 | 경고를 질문에 싣는 것(알림)은 남기고 이음 꼴은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:713-714 | 상한에 닿으면 열린 채로 1단계에 서고 사용자가 판정한다 — 조용히 통과로 바뀌지 않는다 | 6 | 남김-알림 | 열린 지적을 숨기지 않음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:717-723 | 「미검증」 라벨은 엔진 출력에서 읽는다 … 그 값을 그대로 Step B 로 넘긴다 · `round_reviewed` 가 거짓이면 … 사유를 그대로 | 2 | 남김-알림 | 리뷰 미완 · 미검증을 기억으로 덮지 않게 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:724-726 | polite stop 금지 — … 예외 경로면 record 와 명시적 advisory 단락을 동반하고 … 조용한 종료는 금지다 | 6 | 남김-알림 | 실패 경로를 숨기지 않음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:732-736 | 엔진 게이트 결과 — 마지막 `gate --render` 전문 · 도달 사유 · 리뷰 완료 여부 · … / degrade — 채널 전부를 한 줄씩 | 4 | 줄임 | 넘길 공시(알림)는 남기고 「전문」 · 한 줄씩 꼴은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:738 | 질문 재료 펜스를 한 번 더 돈다 … 그 「상태」 · 「전문」 줄을 위 둘과 함께 넘긴다 | 2 | 줄임 | 다음 질문의 경고 재료 — 글자 그대로 넘김 지정은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:740-741 | audit §5 의 `### brief 리뷰 (…)` 에 템플릿 줄 모양대로 한 줄씩 — 기록이지 게이트가 아니다 | 4 | 걷음 | 산출물 줄 꼴 규칙 — 읽는 스크립트 없음(문서가 「게이트가 아니다」 라고 밝힘) |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:753-755 | 게이트 앞 글에는 이 첫 줄을 그대로 쓰고 `advisory[]` 원문을 다시 늘어놓지 않는다 … 개수를 더하지 않는다 | 2 | 줄임 | finishing.md:500-503 과 같음 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:760-762 | 매번 싣는 한 줄 — `웹: Claude <doc-critic-web \| doc-critic(DISABLE_WEB) \| …> · codex <켜짐 \| 꺼짐(DISABLE_WEB) \| codex 부재>` | 6 | 줄임 | 웹 · codex 꺼짐 알림은 남기고 고정 꼴은 뗌 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:764 | Step B 게이트를 띄우기 직전에 이 채널들을 읽어 하나도 빠뜨리지 않고 게이트 앞 글에 … 「이상 없음」 … 읽지 않은 채 쓰지 않는다 | 6 | 남김-알림 | degrade 를 빠짐없이 · 확인 못 한 것을 「이상 없음」 으로 가리지 않게 |
| plugins/spec-distill/skills/reviewing-brief/SKILL.md:765-766 | `get` 이 실패하면 … `degrade 원장 판독 불가 — <get 이 낸 reason>` 을 한 줄로 쓴다 | 6 | 줄임 | 알림 — 글자 고정은 뗌 |

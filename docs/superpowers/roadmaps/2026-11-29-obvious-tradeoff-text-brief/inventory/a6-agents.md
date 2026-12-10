# a6 — agent 정의 파일 — 조사 결과

- 읽은 파일 15개 · 1,409줄 / 다 읽지 못한 파일: 없음
- 종류별 건수: 1: 8 · 2: 9 · 3: 2 · 4: 15 · 5: 3 · 6: 10 · 7: 3
- 판정별 건수: 걷음 26 · 줄임 14 · 남김-보안 0 · 남김-기계 2 · 남김-알림 0 · 모름 8
- 눈에 띈 것:
  - 가장 큰 덩어리는 리뷰어 출력 칸에 심은 쉬운 말 규칙이다. qg 쪽은 `plain` 칸(리뷰어 4개 파일 · 6행)이고, docreview 쪽은 「처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로」 · 「evidence 는 원문 그대로」 · 「첫 줄은 내부 기호 없이」 세 묶음이 doc-critic · doc-critic-web · doc-recritic 에 들어 있다(9행). 이 문장들은 `shared/tests/test_docreview_agent_fields.sh:51,87-111` 이 글자로 잠그고 있다. `plain` 칸은 합성기가 읽는다(`synthesize_findings.py:717,733` · `synthesize_artifact_findings.py:107-144` · `build_codex_prompt.py:84`). 다만 선택 칸이라, agent 파일에서 빼면 합성기는 `summary` 로 돌아간다. 걷을 때는 합성기 · codex 프롬프트 · 잠금 테스트도 함께 손봐야 한다(모두 다른 구역).
  - spec-distill 의 doc-critic · doc-critic-web · doc-recritic 은 `shared/docreview/agents/` 원본의 사본이다(머리말 `# copy-of:`). 원본도 같이 고쳐야 한다. 이 구역 목록에는 원본이 없다.
  - relay-checker 는 agent 하나가 통째로 종류 7 장치다. 지휘자가 하위 질문을 옮길 때의 글자 규칙(`plugins/spec-distill/references/conductor-dispatch.md:60`)을 회고 때 대조하고, 결과는 사용자에게 전부 보인다(`skills/epic-conductor/SKILL.md:150`). 판정이 상위 규칙에 달려 있어서 갈라 적었다. 추천 표시 · 「지휘자 의견:」 꼴은 걷음이다. 선택지 수 · 라벨 글자 · 답 라벨은 사용자의 결정권 보존과 얽혀 모름이다. 이 세션에 설치된 relay-checker 설명(「(권장)」 꼬리를 떼고 비교)은 레포 사본(「recommendation marks included」)과 다르다. 설치본이 옛 판이다.
  - steelman-builder 의 「verbatim 계약」은 말투 규칙이라기보다 반대 논거가 약해지지 않게 막는 장치다(`skills/context-build/references/steelman.md:104,145` 와 짝). 그래서 판정 기준 「원문 그대로 보이기 = 걷음 후보」 와 맞지 않아 모름으로 두었다.

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| plugins/quality-gates/agents/artifact-adversarial.md:69 | `plain: "optional — one plain sentence for a first-time reader, no internal IDs"` | 1 | 걷음 | 출력 형식 안(§10 YAML). 선택 칸이라 빼도 합성기가 summary 로 돌아간다(synthesize_artifact_findings.py:107) |
| plugins/quality-gates/agents/artifact-critic.md:54 | `summary: "one sentence"` | 4 | 걷음 | 출력 형식 안. 칸 이름은 남기고 「한 문장」 분량 지정만 뺀다. 합성기는 글자 수로 자르기만 한다 |
| plugins/quality-gates/agents/artifact-critic.md:55 | `plain: "optional — the same finding in one plain sentence for a first-time reader…` | 1 | 걷음 | 출력 형식 안. 위 plain 과 같다 |
| plugins/quality-gates/agents/code-recritic.md:76 | lower 의 `evidence` 는 사용자에게 보고서 「낮춘 지적」 절로 그대로 보이고 사용자가 되올릴지 고른다 | 2 | 줄임 | 출력 형식 밖(칸 설명문). 표는 스크립트가 evidence 를 그대로 싣는다(synthesize_findings.py:770). 인용 필수와 되올림 게이트는 동작이라 남긴다 |
| plugins/quality-gates/agents/code-recritic.md:76 | 무엇을 왜 낮췄는지 인용과 함께 처음 보는 사람이 읽을 한 문장으로 쓴다 | 4 | 걷음 | 출력 형식 밖. 독자 · 분량 지정뿐이다 |
| plugins/quality-gates/agents/code-recritic.md:80 | `plain`(선택)에는 같은 지적을 처음 보는 사람이 읽을 쉬운 한 문장을 — 내부 번호 없이 — 쓴다 | 1 | 걷음 | 출력 형식 밖(added 칸 설명). 읽는 곳은 synthesize_findings.py:717,733 이고 선택 칸이다 |
| plugins/quality-gates/agents/code-recritic.md:108 | `plain: "선택 — 처음 보는 사람이 읽을 쉬운 한 문장"` | 1 | 걷음 | 출력 형식 안(qg-recritic 예시 블록) |
| plugins/quality-gates/agents/security-reviewer.md:101 | `summary: <one-sentence describing the vulnerability and its path>` | 4 | 걷음 | 출력 형식 안. 「한 문장」 분량만 뺀다 |
| plugins/quality-gates/agents/security-reviewer.md:102 | `plain: <optional — the same finding in one plain sentence a first-time reader…` | 1 | 걷음 | 출력 형식 안. 읽는 곳은 synthesize_findings.py:717,733 이고 선택 칸이다 |
| plugins/spec-distill/agents/blind-spot-prober.md:100 | **confidence < 0.4** 면 "표면화된 blind-spot 약함 — framing 견고"를 명시 | 6 | 줄임 | 출력 형식 밖(동작 규칙). 읽는 곳 못 찾음. 약하다는 사실을 알리는 것은 남기고 글자만 뗀다 |
| plugins/spec-distill/agents/blind-spot-prober.md:103 | 계약을 못 받았으면 … 주장을 내지 않고 그 사실을 첫 줄에 적는다 | 4 | 줄임 | 출력 형식 밖. 알림이다. 「첫 줄」 자리 지정만 뗀다. 받는 쪽은 오케스트레이터이고 화면에 닿는지는 확인 못 함 |
| plugins/spec-distill/agents/coverage-mapper.md:105 | 계약을 못 받았으면 … 주장을 내지 않고 그 사실을 첫 줄에 적는다 | 4 | 줄임 | 위와 같다(출력 형식 밖, 알림) |
| plugins/spec-distill/agents/doc-critic-web.md:74 | `summary`(한 문장) | 4 | 걷음 | 출력 형식 절 안(키 정의). 분량 지정뿐이다 |
| plugins/spec-distill/agents/doc-critic-web.md:74 | **삭제를 제안할 때는 「대체안 없음 — 그냥 뺀다」를 명시적으로 쓴다.** | 6 | 줄임 | 출력 형식 절 안. docreview_route.py:515 는 이 글자를 파싱하지 않고 빈칸 「(대체안 미작성)」과 구별만 한다. 「삭제 제안은 빈칸이 아니라 명시」는 남기고 글자는 뗀다. test_docreview_agent_fields.sh:51 이 글자를 잠근다 |
| plugins/spec-distill/agents/doc-critic-web.md:74 | `summary`·`if_unfixed`·`replacement` 는 게이트에 그대로 실려 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 | 1 | 걷음 | 출력 형식 절 안. 쉬운 말 규칙의 재진술이다. 잠금: test_docreview_agent_fields.sh:87-90 |
| plugins/spec-distill/agents/doc-critic-web.md:74 | `evidence` 는 문서 인용이라 원문 그대로 둔다 | 2 | 걷음 | 출력 형식 절 안. 쉬운 말 규칙의 예외 조항이라 규칙과 함께 빠진다. 잠금: test:91 |
| plugins/spec-distill/agents/doc-critic-web.md:74 | 항목 첫 줄(summary)은 지적 id · AC 번호 · § 같은 내부 기호 없이 무엇이 문제인지 문장으로 | 5 | 걷음 | 출력 형식 절 안. 낱말 금지다. 잠금: test:100-111 |
| plugins/spec-distill/agents/doc-critic.md:68 | `summary`(한 문장) | 4 | 걷음 | 출력 형식 절 안(키 정의). shared/docreview/agents 원본의 사본 |
| plugins/spec-distill/agents/doc-critic.md:68 | **삭제를 제안할 때는 「대체안 없음 — 그냥 뺀다」를 명시적으로 쓴다.** | 6 | 줄임 | 출력 형식 절 안. 위 doc-critic-web 과 같다(route.py:515 비파싱 · test:51 잠금) |
| plugins/spec-distill/agents/doc-critic.md:68 | `summary`·`if_unfixed`·`replacement` 는 게이트에 그대로 실려 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 | 1 | 걷음 | 출력 형식 절 안. 잠금: test:87-90 |
| plugins/spec-distill/agents/doc-critic.md:68 | `evidence` 는 문서 인용이라 원문 그대로 둔다 | 2 | 걷음 | 출력 형식 절 안. 쉬운 말 예외 조항. 잠금: test:91 |
| plugins/spec-distill/agents/doc-critic.md:68 | 항목 첫 줄(summary)은 지적 id · AC 번호 · § 같은 내부 기호 없이 | 5 | 걷음 | 출력 형식 절 안. 잠금: test:100-111 |
| plugins/spec-distill/agents/doc-recritic.md:58 | `summary`·`if_unfixed`·`replacement` 는 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 쓴다 | 1 | 걷음 | 출력 형식 밖(added 칸 설명 문단). 잠금: test:87-90 |
| plugins/spec-distill/agents/doc-recritic.md:58 | `evidence` 는 문서 인용이라 원문 그대로 둔다 | 2 | 걷음 | 출력 형식 밖. 쉬운 말 예외 조항 |
| plugins/spec-distill/agents/doc-recritic.md:58 | 항목 첫 줄(summary)은 지적 id · AC 번호 · § 같은 내부 기호 없이 | 5 | 걷음 | 출력 형식 밖. 잠금: test:100-111 |
| plugins/spec-distill/agents/integration-reviewer.md:60 | `- 이음매: … 자리: … 무엇이 깨지나: … 고칠 곳: … 근거:` 지적 블록 꼴 | 4 | 줄임 | 출력 형식 안이지만 읽는 스크립트는 못 찾음. 지휘자가 PR 본문 인계 절과 사용자에게 보인다(epic-conductor SKILL:135). 칸 내용(자리 · 근거)은 남기고 꼴은 뗀다 |
| plugins/spec-distill/agents/integration-reviewer.md:63 | 무엇이 깨지나: <한두 문장> | 4 | 걷음 | 출력 형식 안. 분량 지정뿐이다 |
| plugins/spec-distill/agents/integration-reviewer.md:64 | 고칠 곳: 이 PR 이 고침 \| <에픽> 이 고침 | 4 | 남김-기계 | 출력 형식 안. 지휘자가 이 라벨로 나눠 싣고(SKILL:135), 다음 회차 이 agent 가 인계의 「뒤 에픽이 고침」을 읽는다(L53 이음매 6). 둘 다 모델이 읽고, 스크립트 reader 는 못 찾음 |
| plugins/spec-distill/agents/integration-reviewer.md:68 | 지적이 없으면 「이음매 지적 없음」 한 줄과 본 이음매 목록을 낸다 | 6 | 줄임 | 내는 것 절 안, 블록 밖. 읽는 곳 못 찾음. 「본 이음매를 밝힌다」는 남기고 글자는 뗀다 |
| plugins/spec-distill/agents/integration-reviewer.md:68 | 확인하지 못한 것은 「확인 못 함 — <이유>」 로 따로 적는다 | 6 | 줄임 | 내는 것 절 안, 블록 밖. 알림이다(없음과 확인 못 함을 가른다). 글자만 뗀다 |
| plugins/spec-distill/agents/relay-checker.md:7 | compares choices (count · order · labels verbatim, recommendation marks included) | 7 | 모름 | frontmatter 설명. agent 전체가 conductor-dispatch.md:60 옮김 규칙의 측정 장치라, 그 규칙의 판정에 따라 통째로 걷거나 일부만 남긴다 |
| plugins/spec-distill/agents/relay-checker.md:31 | 선택지 수 — skill 원문과 띄운 질문의 선택지 수가 같은가 | 7 | 모름 | 출력 형식 밖(판정 기준). 선택지가 빠지면 사용자가 고를 수 없는 갈래가 생긴다. 글자 규칙인지 결정권 보존인지 갈린다 |
| plugins/spec-distill/agents/relay-checker.md:32 | 순서 — 같은 차례인가 | 3 | 걷음 | 출력 형식 밖. 선택지 순서 규칙이다 |
| plugins/spec-distill/agents/relay-checker.md:33 | 라벨 — 라벨이 글자 그대로 같은가 | 2 | 모름 | 출력 형식 밖. 답 라벨을 하위가 다시 받으므로(L35) 기계와 얽힐 수 있다. 읽는 곳 못 찾음 |
| plugins/spec-distill/agents/relay-checker.md:33 | 원문이 라벨에 붙인 추천 표시도 라벨의 일부다. 빠졌거나 원문에 없던 표시가 붙었으면 어긋남 | 3 | 걷음 | 출력 형식 밖. 추천 표시 규칙이다 |
| plugins/spec-distill/agents/relay-checker.md:34 | 지휘자 의견이 선택지 설명 안으로 들어갔으면 어긋남이다(「지휘자 의견:」 은 선택지 밖 한 줄이다) | 4 | 걷음 | 출력 형식 밖. 화면 질문의 꼴을 대조한다 |
| plugins/spec-distill/agents/relay-checker.md:35 | 사용자 답 — 하위에게 돌려보낸 글에 원문 라벨 글자 그대로 있는가 | 2 | 모름 | 출력 형식 밖. 화면 글이 아니라 하위로 가는 글이다. 하위 skill 이 라벨로 갈래를 가를 공산이 크지만 읽는 곳 못 찾음 |
| plugins/spec-distill/agents/relay-checker.md:37 | relay 파일에 「지휘자가 만든 질문」 으로 표시된 질문은 … 원문에서 확인하고 | 7 | 걷음 | 출력 형식 밖. 상위 옮김 규칙의 표시 대조라 그 규칙을 따라간다 |
| plugins/spec-distill/agents/relay-checker.md:43 | `- 파일: … 판정: 일치 \| 어긋남 — … 근거:` 파일마다 한 블록 | 4 | 줄임 | 출력 형식 안이지만 읽는 스크립트는 못 찾음. 지휘자가 결과 전부를 사용자에게 보인다(SKILL:150). 판정 · 근거는 남기고 꼴은 뗀다 |
| plugins/spec-distill/agents/relay-checker.md:49 | 확인하지 못한 것 … 「확인 못 함 — <이유>」 블록으로 따로 낸다 | 6 | 줄임 | 내는 것 절 안. 알림이다. 글자만 뗀다 |
| plugins/spec-distill/agents/relay-checker.md:49 | 끝에 일치 · 어긋남 · 확인 못 함의 수를 한 줄로 낸다 | 4 | 걷음 | 내는 것 절 안. 화면 꼴 지정이다 |
| plugins/spec-distill/agents/saturation-judge.md:57 | `kind: confirm` 빈 곳(「묶음 표지 순서 어긋남 — <n…>」)을 낸다 | 6 | 줄임 | 출력 형식 안(gaps.look_at 값). look_at 은 상태 줄 「다음: <첫 look_at>」으로 화면에 나온다(saturation.md:81). 읽는 곳은 테스트뿐이다. 알림 |
| plugins/spec-distill/agents/saturation-judge.md:65 | 「조사가 두 묶음 미만 — 열린 결정에 닿는 조사를 하나 더」 | 6 | 남김-기계 | 출력 형식 안(look_at 값). 본체가 이 글로 「판단만 남은 경로」 갈래를 가른다(context-build/references/saturation.md:86) |
| plugins/spec-distill/agents/saturation-judge.md:70 | 빈 곳(「조사 실패 — 묶음 <b> 의 <장치>: 다른 장치나 다른 물음으로 다시」) | 6 | 줄임 | 출력 형식 안(look_at 값). 읽는 곳 못 찾음. 실패를 숨기지 않는 알림은 남기고 글자만 뗀다 |
| plugins/spec-distill/agents/steelman-builder.md:35 | Output is consumed verbatim by context-build. | 2 | 모름 | frontmatter 설명. 아래 L119 와 같은 계약이다 |
| plugins/spec-distill/agents/steelman-builder.md:81 | Output 형식 (이 형식을 정확히 준수 — context-build 가 verbatim 사용) | 2 | 모름 | 출력 형식 절 머리. steelman.md:99 가 막힌 결정 화면에 case 둘을 verbatim 으로 싣는다. 무력화 방지 장치와 얽힌다 |
| plugins/spec-distill/agents/steelman-builder.md:83 | 순서가 계약이다: 대안 → 원안 → 전제 반증 판정 → 추천 → 근거. | 4 | 모름 | 출력 형식 안. 대안을 먼저 쓰게 해 원안 쪽으로 기울지 않게 하는 장치인지, 화면 순서인지 갈린다. 읽는 스크립트 못 찾음 |
| plugins/spec-distill/agents/steelman-builder.md:88 | strongest: "<… 길이는 근거가 정한다(보기: 2-4줄)>" (L90 같은 꼴) | 4 | 걷음 | 출력 형식 안. 분량 예시뿐이다 |
| plugins/spec-distill/agents/steelman-builder.md:94 | premise_list_challenge: "<… 없으면 「없음」과 그 이유>" | 6 | 줄임 | 출력 형식 안. 막힌 결정에 그대로 보인다(steelman.md:89,96). 「없으면 이유를 댄다」는 남기고 글자는 뗀다 |
| plugins/spec-distill/agents/steelman-builder.md:119 | **verbatim 계약**: 출력 전체를 context-build 가 **그대로**(약화·편집 없이) audit 에 기록합니다 | 2 | 모름 | 출력 형식 밖(동작 규칙). 오케스트레이터에게 원문 그대로를 시킨다. 짝은 steelman.md:104,145(「verbatim pass-through 로 무력화 방지」). 걷으면 사용자가 보는 반대 논거의 세기가 바뀔 수 있다 |

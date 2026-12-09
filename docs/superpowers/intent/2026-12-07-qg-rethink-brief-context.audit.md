---
type: context-audit
payload: 2026-12-07-qg-rethink-brief-context.md
created_at: 2026-12-08
session_id: 08788bdb-5e1f-4d35-b586-d8effd475aef
source: spec-distill context-build
---

# qg 재검토 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — S1 — 「qg의 경우 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자」 · 「외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자」
- floor:landscape — closed — S2 — 바깥 조사 결과를 「부분 대체로 받는다」 로 처분
- floor:skepticism — closed — S6 — 반대 논거 절차 ST1 의 판정 「보완」
- floor:blind_spot — closed — S7 — 숨은 가정 조사의 위험 네 묶음을 모두 설계 조건으로 넘긴다
- floor:open_questions — closed — S12 — 설계로 넘길 열린 질문 여섯이 맞다 · S13 — 보안 리뷰어 · e2e 걷기는 설계가 다시 본다 · S16 — 최소 판 · 결과 파일 칸 질문 둘을 설계로 넘길 열린 질문에 더한다
- derived:internal_research — closed — 조사가 레포 주장을 냈다 — 레포 주장의 처분으로 닫는다; S8 — 레포에서 확인한 사실을 결과물의 근거로 싣는다
- derived:입력 계약 — closed — 재검토의 계기다. 생성 파일 · 큰 diff 를 리뷰 입력에서 어떻게 다루는지가 지금 구현과 바깥 후보를 견주는 같은 축이다(coverage-mapper 제안 1); S9 — 생성 파일은 자동으로 빼고 알린다
- derived:결합 범위 — closed — qg 를 바꾸거나 없애도 지휘자의 호출 꼴 · 결과 파일 계약 · 공유 코드가 함께 움직인다. 유지 부담 계산은 이 결합을 넣어야 맞다(coverage-mapper 제안 2); S7 — 지휘자가 읽는 결과 파일 · 재비판 · 차등 테스트를 옮기는 동안 지킬 것으로 못박는다
- derived:기능 대체 지도 — closed — 남길 넷 말고도 보안 fail-closed · e2e 걷기 · 비밀값 스캔 · 범위 모드 · 조건부 리뷰어가 있고 그 처분을 아무도 묻지 않았다(coverage-mapper 제안 3 · 6 일부); S13 — 비밀값 스캔 · 범위 모드만 못박고 보안 리뷰어 · e2e 걷기는 설계가 다시 본다 · S6 — 조건부 리뷰어는 견주는 탐지 자리에 든다
- derived:후보 자격 잣대 — closed — 관리 주체 · 과금 · 실행 위치 · 사용 기록 전송 기준에 걸리는 실례가 이미 있다. 잣대를 정하지 않으면 후보 판정이 매번 달라진다(coverage-mapper 제안 4 · 5); S3 · S4 — 클라우드 단계는 빼고 superpowers 는 걸리지 않는다 · S7 — 관리 여부를 최근 활동으로도 본다 · S10 — 전송은 자기 호출에서 끄고 나머지는 안내
- derived:범위 · 산출물 — closed — 문서 비평 skill 을 넣는지, 산출물이 표인지 구현까지인지, 한 번에 옮기는지가 정해지지 않았다(coverage-mapper 제안 7 · 8); S5 — 코드 리뷰만 다룬다 · S11 — 확실한 수리 먼저, 재기는 따로 · S14 — codex 전송 끄기는 부르는 세 자리 모두

## 2. Budget

agent dispatch 28 은 이 컨텍스트 쌓기에서 띄운 하위 agent 의 총계다 — 조사 장치 14(맹점 조사는 두 번 띄웠고 한 번만 조사 호출로 셌다) · 포화 판정자 4(판정은 두 번) · 원문 확인용 웹 가져오기 10. 조사 원문은 상태 파일(같은 줄기의 `.state.md`)에 번호 순으로 있다.

- 질문 라운드: 8 · agent dispatch: 28 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 13/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 2 · 만든 조사 8 · 본체 직접 5)
- 포화 판정 1: 아직 — 빈 곳 7개
- 포화 판정 2: 아직 — 빈 곳 7개
- 포화 판정 2: 사용자 판단 포화(@S15) — 반복 빈 곳

## 3. Steelman 원문

#### ST1 — 부분 대체(탐지 리뷰 · PR 코멘트만 기본 리뷰로)

dispatch 입력
- 의심 방향: 탐지 리뷰와 PR 코멘트 게시 자리는 Claude Code 기본 리뷰 명령(/code-review)으로 바꾸고, 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너는 qg 에 남긴다.
- trigger: 기존 사용자 제약과의 충돌 — 유지 부담 줄이기가 먼저인데(S1), 맹점 조사(조사 7)는 부분 대체가 접착 코드와 고정할 수 없는 상류를 더해 유지 부담을 줄이지 못하거나 늘릴 수 있다고 본다.
- goal: S1 — 「qg의 경우 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자 그리고 외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자 특히 오늘 기준으로 봐야해 이쪽의 발전은 빠르니까」
- 전제 목록:
  - P1: 불편(유지 부담 · 가장자리 사고 · 시간과 비용 · 리뷰 품질)이 서로 부딪치면 유지 부담 줄이기가 먼저다. (S1 — 사용자가 고른 풀이 1 · 5)
  - P2: 다른 모델 계열의 눈, 차등 테스트, 출처 가린 재비판, 판정 한 줄과 PR 코멘트는 기능으로 남아야 한다. (S1 — 사용자가 고른 풀이 2)
  - P3: 그 기능을 지금 구현보다 완성도 높게 해 주는 바깥 것이 있으면 구현은 그것으로 바꾼다. (S1 — 사용자가 고른 풀이 2)
  - P4: 바깥 후보에서 따로 돈 내는 서비스, 코드를 제3자 서버로 보내는 것, Claude Code 밖에서 도는 것, 개인 혼자 관리하는 것은 뺀다. (S1 — 사용자가 고른 풀이 6 · S3)
  - P5: 탐지 리뷰와 PR 코멘트 자리는 기본 /code-review 가 후보이고, 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남길 것이다. (S2)
  - P6: 구현을 바깥 것으로 바꾸면 직접 만든 양이 줄어 유지 부담이 준다. (orchestrator 도출)
  - P7: 기본 /code-review 는 지금 qg 의 탐지 리뷰(pr-review-toolkit agent 다섯)보다 완성도가 높거나 같다. (orchestrator 도출)
- 제약 S-id 범위: S1–S5

builder 출력 (verbatim)

~~~~
```yaml
case_for_alternative:
  statement: "탐지 리뷰 자리(지금은 pr-review-toolkit agent 다섯)를 기본 /code-review 로 바꾸고, 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너는 qg 에 남긴다."
  strongest: "goal 은 「완성도 높고 관리되고 있는 것을 오늘 기준으로」 찾는 것이다. 지금 탐지 리뷰를 맡은 pr-review-toolkit 은 내용이 2026-04-28 이후 바뀌지 않았다(10월 커밋은 판 번호만 달았다). 기본 /code-review 는 Anthropic 이 판마다 손보고, 범위 모드에 필요한 리비전 범위(`HEAD~15..HEAD` · `main...feature`)를 대상으로 받는다. 자기 문맥을 따로 가진 subagent 로 돌고, 2.1.328 부터는 지적마다 Important · Pre-existing · Nit 을 달고 고칠 방법을 붙인다. 걱정한 「새 파서」는 필요 없다. qg 는 지금도 외부 리뷰어가 낸 글을 모델이 YAML 로 옮긴다(SKILL.md 「Their output is prose; you convert each finding to a YAML item.」). 그래서 출처만 바뀌고 접착 코드는 늘지 않는다. 에픽 지휘자와 맺은 계약(result.md · 합치기 전 YAML)도 qg 가 계속 쓰므로 바뀌지 않는다. 생성 파일 문제에는 REVIEW.md 라는 본래 기능의 길이 생겼다(2.1.333 · 2.1.334)."
case_for_current:
  strongest: "P1(유지 부담이 먼저)으로 재면 이 교체가 줄이는 「직접 만든 양」은 거의 없다. 바뀌는 탐지 리뷰어는 원래 바깥 것(pr-review-toolkit)이었다. qg 가 직접 만든 부분은 그대로 남는다. 보안 리뷰어, codex 러너, 리뷰어마다 같은 diff 를 끝까지 읽었는지 확인하는 칸 사본과 끝 값 대조, 판정 엔진이 그렇다. 대신 판을 고정할 수 없고 본문도 볼 수 없는 상류를 따라가야 한다. 이 상류는 2.1.328 에서 2.1.336 사이(몇 주)에만 리뷰 범위를 「버그 · CLAUDE.md 위반만」으로 좁혔다. 대상 없는 기본 범위를 바꿨다. 「여러 커밋 브랜치에서 diff 를 잃는」 결함과 「PR 대신 체크아웃된 브랜치를 말없이 리뷰한」 결함을 고쳤다. REVIEW.md 를 넣고 바로 두 번 고쳤다. 공식 문서는 아직 「It doesn't read REVIEW.md」라고 적어 changelog 와 어긋난다. /code-review 는 대상 글만 받고 자기 diff 를 스스로 만든다. 그래서 qg 는 리뷰어가 무엇을 읽었는지 확인하지도 막지도 못한다. 생성 파일 거르기, 의도 싣기, 끝 값 대조가 모두 닿지 않는다. 상류가 조용히 엉뚱한 입력을 읽어도 qg 의 판정 한 줄은 그것을 모른 채 clean 으로 남을 수 있다. 이런 어긋남은 코드 줄 수로 잡히지 않는 유지 부담이다."
premise_refutation:
  hits: [P5, P6, P7]
  why: |
    P5 (「PR 코멘트 자리는 기본 /code-review 가 후보」):
      - 공식 문서(code-review-local)를 보면 `--comment` 는 리뷰가 낸 지적을 리뷰 단계 안에서 PR 인라인 코멘트로 바로 올린다.
      - qg 의 PR 코멘트는 재비판 · 차등 테스트 · 판정을 거친 뒤 쓰는 판정 글이다(SKILL.md `## Publish` 「판정이 무엇이든 … 그 판정을 그대로 게시한다」). 게시 통로는 secret-scan · kill switch · 중복 확인을 거치는 유일한 통로 publish-comment.sh 하나다(머리 주석 「qg 게시의 유일한 sink」).
      - 따라서 `--comment` 를 쓰면 재비판 전의 걸러지지 않은 지적이 secret-scan 을 거치지 않고 PR 에 붙는다. PR 코멘트 자리는 탐지 자리와 묶일 수 없고 판정 뒤에 와야 한다.
      - 탐지 절반은 이 충돌에 걸리지 않는다.
    P6 (「구현을 바깥 것으로 바꾸면 직접 만든 양이 줄어 유지 부담이 준다」):
      - 바뀌는 대상이 직접 만든 것이 아니다. SKILL.md Step 3 구성표의 탐지 자리 다섯은 `pr-review-toolkit:*` 다.
      - 직접 만든 탐지 자리(보안 · codex · 칸 사본 대조)는 남는다.
      - 상류 changelog 2.1.328–2.1.336 은 범위 · 출력 꼴 · 대상 해석 · REVIEW.md 동작을 거듭 바꿨다. 판을 고정할 수 없는 의존이 따라가는 일을 새로 만든다.
      - 이 교체에서는 P6 의 「직접 만든 양이 준다」는 전건이 성립하지 않는다.
    P7 (「기본 /code-review 는 지금 탐지 리뷰보다 완성도가 높거나 같다」):
      - changelog 2.1.328 원문: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations」. 지금 구성의 조용한 실패 · 테스트 품질 · 타입 설계 · 주석 자리가 맡는 범위가 빠진다.
      - 「여러 agent + 오탐 검증」은 Anthropic 블로그가 관리형 GitHub 서비스(이번 후보에서 뺀 클라우드 쪽)에 대해 쓴 말이다. 로컬 명령의 문서에는 재검증 언급이 없다.
      - 같은 PR 에서 견준 비교 근거는 찾지 못했다. 그래서 「같거나 높다」는 확인되지 않았고, 적어도 범위 쪽에서는 반대 근거가 있다.
premise_list_challenge: |
  전제 목록이 빠뜨린 것:
  - 입력 통제가 빠졌다. 판정 not-certified 는 「리뷰어가 무엇을 읽었는가」를 qg 가 안다는 것에 기댄다. 그 장치가 칸 사본 · 끝 값 대조 · 거른 diff 다. /code-review 는 대상 글만 받으므로 이 전제를 깬다. 지금 목록의 어느 전제도 이것을 묻지 않는다.
  - 전제 P6 은 「직접 만든 양」과 「유지 부담」을 같은 것으로 본다. 판을 고정할 수 없는 상류를 따라가는 부담을 재는 전제가 없다.
  - P5 는 의존 순서가 다른 두 자리를 한 묶음으로 둔다. 탐지는 재비판 앞이고, PR 코멘트는 판정 뒤다.
  trigger 의 두 근거:
  - (1) 「글로만 나오는 결과를 잇는 새 파서」는 사실과 다르다. qg 는 지금도 외부 리뷰어의 글을 모델이 YAML 로 옮긴다(SKILL.md 520행). 새 코드는 들지 않는다.
  - (2) 상류를 따라가는 부담은 changelog 원문으로 뒷받침된다.
  기타:
  - 생성 파일(OQ6): /code-review 를 쓰면 거르는 일을 qg 의 diff 조립에서 할 수 없다. 설치해 쓰는 각 레포의 REVIEW.md 로 넘어가는데, 그 기능은 생긴 지 몇 판 되지 않았고 문서와 changelog 가 어긋난다.
  - 반복 입력이라는 느낌은 없다.
recommendation: refined
refined_takes: "차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너를 qg 에 남긴다. 탐지 자리에서는 기본 /code-review 를 후보로 둔다. 지금처럼 모델이 글을 YAML 로 옮기고, 범위 모드는 리비전 범위를 대상으로 넘긴다. 쓸지 말지는 같은 과거 PR 몇 건에 지금 구성과 /code-review 를 함께 돌려 견준 뒤 정한다. 쓴다면 result.md 에 그 실행의 Claude Code 판을 남겨 상류가 바뀐 것을 판정과 맞춰 볼 수 있게 한다."
refined_drops: "PR 코멘트 자리를 /code-review --comment 로 바꾸는 것은 뺀다. 게시는 판정 뒤에 publish-comment.sh 로 하는 길 하나로 둔다. P7 을 전제로 두는 것과, 부분 대체가 유지 부담을 줄인다는 기대(P6)를 이 방향의 근거로 쓰는 것도 뺀다. 생성 파일 거르기를 /code-review 의 REVIEW.md 에 맡기는 것도 뺀다. qg 의 diff 조립에서 거르는 길(예: linguist-generated 표지)은 OQ6 에서 따로 정한다."
evidence:
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: alternative
    claim: "/code-review 는 PR 번호 · 브랜치 · 경로 · 리비전 범위를 대상으로 받는다. 터미널에서는 자기 문맥을 가진 forked subagent 로 돌고, 지적을 답글의 글로 낸다."
    touches: [P5]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "`--comment` 는 리뷰의 지적을 PR 인라인 코멘트로 올리고, 이 일은 리뷰 단계 안에서 일어난다(「With `--fix` or `--comment`, Claude applies or posts the findings as part of the review」). 판정 뒤 게시와 순서가 맞지 않는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "공식 문서는 「It doesn't read `REVIEW.md`」라고 적어 changelog 2.1.333 · 2.1.334 와 어긋난다. 대상 뒤 글은 모두 대상으로 읽히므로 의도나 거른 diff 를 넘길 칸이 없다. 추론 강도를 적지 않으면 지난 세션에 쓴 값을 다시 쓴다."
    touches: [P6, P7]
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "2.1.328: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations; run `/simplify` for reuse, simplification and efficiency cleanups」(범위가 좁아짐). 같은 판에서 지적마다 Important · Pre-existing · Nit 을 다는 꼴로 바뀌었다(YAML 로 옮기기는 쉬워짐)."
    touches: [P7]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: current
    claim: "2.1.329 는 대상 없는 /code-review 의 기본 범위를 바꾸고 「losing the diff on multi-commit branches」를 고쳤다. 2.1.328 바로 위 판은 「sometimes reviewing the checked-out branch instead of the pull request without saying so」를 고쳤다. 상류가 말없이 엉뚱한 입력을 리뷰한 일이 있었다."
    touches: [P6, P7]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "REVIEW.md 지원이 2.1.333(루트)에 들어왔고 2.1.334(폴더 단위)에서 넓어졌다. 이어 2.1.335 · 2.1.336 에서 두 번 고쳐졌다(「skipping some REVIEW.md rules: past 150,000 bytes …」). 생성 파일을 빼는 본래 기능의 길은 생겼지만 아직 자리잡지 않았다."
    touches: [P6]
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "pr-review-toolkit 의 마지막 내용 변경은 2026-04-28(agent 예시 문구)이다. 2026-10-26 커밋은 판 번호를 다는 일이었다. 지금 탐지 리뷰어는 사실상 멈춰 있다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "옛 자리(claude-code 레포)의 pr-review-toolkit 폴더에는 커밋이 둘뿐이다(2025-10 묶음 · 2026-10 마켓플레이스 이전)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://claude.com/blog/code-review"
    supports: current
    claim: "「dispatches a team of agents … verify bugs to filter out false positives」는 GitHub App 으로 켜는 관리형 Code Review 서비스에 대한 설명이다(2026-03-09). 로컬 /code-review 에 그런 재검증이 있다는 근거는 아니다."
    touches: [P7]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github"
    supports: current
    claim: ".gitattributes 의 linguist-generated 는 생성 파일을 표시하는 널리 쓰이는 관례다. diff 를 스스로 조립하는 쪽이라면 이 표지를 읽어 생성 파일을 뺄 수 있다. git CLI 자체는 이 표지를 무시한다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Their output is prose; you convert each finding to a YAML item."
    line: 520
    claim: "지금도 외부 탐지 리뷰어의 출력은 글이고, 모델이 YAML 지적으로 옮긴다. /code-review 의 글 출력도 같은 길로 받을 수 있어 새 파서가 들지 않는다."
    touches: [P6]
    decides: [OQ7]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "### Step 3 — reviewers · 시작 구성 표(정확성 · 보안 · 다른 모델 계열 · 테스트 품질 · 조용한 실패 · 타입 설계 · 주석 · 재비판)"
    line: 380
    claim: "탐지 자리 다섯은 이미 바깥 것(`pr-review-toolkit:*`)이다. 직접 만든 탐지 자리는 보안 리뷰어와 codex 러너다. 부분 대체로 줄어드는 직접 만든 양은 리뷰어를 부르는 펜스 정도다."
    touches: [P6]
    decides: [OQ5]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`FILTERED_DIFF` = the content of `${TOP}/.claude/quality-gates/<session-id>/review-i1.diff` … 보안 · 외부 리뷰어에게는 위 두 칸의 글 대신 이 경로가 간다"
    line: 356
    claim: "qg 는 리뷰어에게 자기가 조립한 diff 와 의도를 칸 사본으로 주고, qg_nonce.py check 로 끝까지 읽었는지 확인한다. /code-review 는 대상만 받고 diff 를 스스로 만들므로 이 통제와 diff 단계의 생성 파일 거르기가 닿지 않는다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "publish-comment.sh — qg 게시의 유일한 sink. gh 쓰기는 이 파일에만 있다(AC15)."
    line: 2
    claim: "PR 게시는 kill switch · 인증 · 열린 PR 확인 · secret-scan · 길이 · 중복 확인을 거치는 통로 하나다. `/code-review --comment` 는 이 통로를 거치지 않는 두 번째 게시 길이 된다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## Publish — 「판정이 무엇이든(막는 지적이나 차등 결함으로 끝난 `defect` 도) 그 판정을 그대로 게시한다.」"
    line: 1431
    claim: "qg 의 PR 코멘트는 이 실행의 결과(지적 · 차등 테스트 · 고칠 목록)에서 판정 뒤에 쓴다. 탐지 단계의 지적을 그대로 올리는 것과는 쓰는 자리와 내용이 다르다."
    touches: [P2, P5]
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "읽는 파일은 보관 폴더의 둘뿐이다 — `result.md`(판정 · 범위 · 고칠 목록)"
    line: 5
    claim: "에픽 지휘자는 qg 가 쓰는 result.md 와 합치기 전 지적 YAML(severity)만 읽는다. 탐지 출처를 바꿔도 qg 가 이 두 파일을 계속 쓰면 계약은 그대로다."
    touches: []
    decides: [OQ9]
  - id: RC7
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "def anonymize(findings) — `agent`·`sources`·`confidence` 는 싣지 않는다"
    line: 384
    claim: "재비판자는 file · line · severity · summary 를 가진 익명 목록을 받는다. /code-review 의 Important · Pre-existing · Nit 을 이 severity 로 옮기는 대응표는 설계에서 정해야 한다(특히 Pre-existing 의 자리)."
    touches: []
    decides: [OQ7]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**범위 모드면**(세션 폴더에 `range-scope.txt` 가 있으면) … 게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다"
    line: 1433
    claim: "지휘자가 부르는 범위 모드에는 PR 코멘트가 없다. /code-review 가 리비전 범위를 대상으로 받으므로 탐지 자리는 범위 모드에도 맞출 수 있다. 다만 PR 코멘트를 바꾸는 이득은 범위 모드에서 0 이다."
    touches: [P5]
    decides: [OQ9]
```

## 정리
- 방향 안의 두 절반은 결과가 다르다.
  - **PR 코멘트 절반**은 전제 P5 와 부딪친다. `--comment` 는 재비판 전의 지적을 올리고, 게시 통로 publish-comment.sh 의 secret-scan 도 거치지 않는다.
  - **탐지 절반**은 유지 부담으로는 거의 득실이 없다. 걱정한 접착 코드는 이미 있어서 새로 들지 않는다. 남는 이유는 리뷰 품질과 상류가 관리된다는 점뿐이다.
  - 그 품질(P7)은 확인되지 않았다. 2.1.328 에서 범위가 좁아진 것은 오히려 반대 근거다.
- 그래서 추천은 refined 다.
  - 탐지 자리는 과거 PR 에 두 구성을 함께 돌려 견준 뒤 정한다.
  - PR 코멘트는 qg 에 남긴다.
- 확인하지 못한 것:
  - changelog 2.1.328 바로 위 판(결함을 고친 세 줄)의 판 번호. 본문 조각에 판 머리가 없었다.
  - 2.1.328 보다 앞선 판의 /code-review 관련 줄. 전문을 다 읽지 않았다.
  - 로컬 /code-review 의 실제 품질. 같은 PR 로 비교한 실측은 없다.
- 참조 파일 경로:
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/publish-comment.sh
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/synthesize_findings.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/qg_review_archive.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md

Sources:
- [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local.md)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog.md)
- [pr-review-toolkit commits (claude-plugins-official)](https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit)
- [pr-review-toolkit commits (claude-code)](https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit)
- [Bringing Code Review to Claude Code](https://claude.com/blog/code-review)
- [Customizing how changed files appear on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)
- [Key Updates in Claude Code v2.1.333 (Classmethod)](https://dev.classmethod.jp/en/articles/20261201-cc-updates-v2-1-333/)
~~~~

게이트-전 확인
- 리포 주장 RC1 → RC77 — 확인 — SKILL.md 520행
- 리포 주장 RC2 → RC78 — 확인 — SKILL.md 380–389행 구성표
- 리포 주장 RC3 → RC79 — 확인 — SKILL.md 356–357 · 523 · 536 · 550행
- 리포 주장 RC4 → RC80 — 확인 — publish-comment.sh 2–5 · 146행 [부착 P5 — 충돌 확인]
- 리포 주장 RC5 → RC81 — 확인 — SKILL.md 1422 · 1431행 [부착 P2 · P5 — P5 충돌 확인]
- 리포 주장 RC6 → RC82 — 확인 — qg_review_archive.py 5–6행
- 리포 주장 RC7 → RC83 — 확인 — synthesize_findings.py 384–401행(등급은 disposition 칸)
- 리포 주장 RC8 → RC84 — 확인 — SKILL.md 1433–1435행 [부착 P5]
- 리포 주장 RC1 · RC2 의 부착 P6 — 확인 — 탐지 자리 다섯이 이미 바깥 것이라 「직접 만든 양이 준다」 와 충돌
- evidence 1 (대상 · subagent · 글 출력) [부착 P5] — 확인 — 공식 문서 원문
- evidence 2 (`--comment` 는 리뷰 단계 안에서 올린다) [부착 P5] — 확인 — 공식 문서 원문. P5 의 PR 코멘트 절반과 충돌
- evidence 3 (문서는 REVIEW.md 를 안 읽는다고 적음 · 대상 뒤 글은 모두 대상) [부착 P6 · P7] — 확인 — 공식 문서 원문(ultra 일 때는 긴 글이 메모가 된다는 예외가 있다)
- evidence 4 (2.1.328 범위 좁힘 · 등급 셋) [부착 P7] — 확인 — changelog 원문. P7 과 충돌
- evidence 5 (2.1.329 기본 범위 변경 · diff 소실 수정 · 체크아웃된 브랜치를 말없이 리뷰한 결함 수정) [부착 P6 · P7] — 확인 — changelog 2.1.329 원문
- evidence 6 (REVIEW.md 지원 2.1.333 · 2.1.334 · 뒤이은 수정 둘) [부착 P6] — 확인 — changelog 원문. 수정이 든 판은 2.1.335 · 2.1.337 이다(조사는 2.1.336 으로 적었다)
- evidence 9 (여러 agent + 오탐 검증은 관리형 서비스 설명) [부착 P7] — 확인 — 블로그 원문(2026-03-09)
- 전제 충돌 판정: P5 · P6 · P7 충돌 확인 3건 → 재검토 열림
- 근거 10 중 부착 7 · 리포 주장 8 중 확인 8

사용자 선택
- S6 — 보완(refined). builder 추천도 refined 라 「버림」 은 builder 의 refined_drops 에서 온다.
- 취함(refined_takes): 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너를 qg 에 남긴다. 탐지 자리에서는 기본 /code-review 를 후보로 두고, 같은 과거 PR 몇 건에 지금 구성과 /code-review 를 함께 돌려 견준 뒤 정한다. 쓴다면 결과 파일에 그 실행의 Claude Code 판을 남긴다.
- 버림(refined_drops): PR 코멘트 자리를 /code-review --comment 로 바꾸는 것 · P7 을 전제로 두는 것과 부분 대체가 유지 부담을 줄인다는 기대(P6)를 근거로 쓰는 것 · 생성 파일 거르기를 /code-review 의 REVIEW.md 에 맡기는 것.
- 결과물 §5 줄: `- 기각 — PR 코멘트 자리를 /code-review --comment 로 바꾸는 것 · 부분 대체가 유지 부담을 줄인다는 근거(P6 · P7) · 생성 파일 거르기를 REVIEW.md 에 맡기는 것 → 게시는 판정 뒤 한 통로여야 하고, 바뀌는 탐지 자리는 이미 바깥 것이며, 기본 리뷰의 품질은 견준 적이 없다 — verdict: refined — ST1 — 부착 7/10`

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-08) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-08)

## 5. 프로세스 로그

- round 1: path (a) · (b) — 범위 조사 · 바깥 조사 · 레포 조사를 함께 띄운 뒤 바깥 조사 결과 처분 · 클라우드 단계 · superpowers · 재검토 범위를 물었다 (S2–S5)
- round 2: path (b) — 부분 대체 방향의 반대 논거 절차(ST1) — 사용자 선택 보완 (S6)
- round 3: path (a) · (b) — 맹점 조사의 위험 처분 · 레포 사실 싣기 · 생성 파일 · 전송 끄기를 물었다 (S7–S10)
- round 4: path (b) — 산출물 모양과 옮겨 가는 길 · 설계로 넘길 열린 질문 목록 (S11 · S12)
- round 5: path (b) — 사용자가 짚지 않은 기능의 처분 (S13)
- round 6: path (a) · (b) — 포화 판정 1 이 아직을 낸 뒤 빈 곳 일곱을 조사했고, codex 전송을 끄는 범위를 물었다 (S14)
- round 7: path (b) — 포화 판정 2 가 아직을 냈고 빈 곳 하나가 겹쳐 처분을 물었다. 판정이 새로 짚은 질문 둘을 열린 질문에 더했다 (S15 · S16)
- round 8: path (b) — 분해 판단 — 나눈다 (S17)

- 확인 RC1 — 확인 — plugins/quality-gates/scripts/doc_paths.py#def select — 185행이 문서 확장자(DOC_EXTS 다섯)이고 모델이 읽는 파일이 아닐 때만 뺀다. 패턴에 `*.html` 을 넣어도 kept 로 남는다. 주장과 일치 (조사 1 RC1)
- 확인 RC2 — 확인 — plugins/quality-gates/scripts/review-diff.sh#제외를 pathspec 으로 빼지 않는다 — 548행 주석과 QG_NAMES 허용 목록(231행~)을 읽었다. 생성 파일 · linguist 를 다루는 자리가 없다. 주장과 일치 (조사 1 RC2)
- 확인 RC3 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#바이너리로 보여 내용 없이 든 바뀐 경로 — 282 · 289 · 292행과 778행(`--reason error-axis`)을 읽었다. `-diff` 로 내용을 빼면 그 실행은 clean 이 되지 못한다. 주장과 일치 (조사 1 RC3)
- 확인 RC4 — 확인 — plugins/quality-gates/scripts/review-diff.sh#KEEP_BATCH_N=500 — 133–135행 주석대로 git 인자 길이용 묶음 크기다. `git grep`(심볼릭 링크 대상인 shared 포함)으로 「입력 한도」 · 「linguist」 · 「잡아먹」 0건, 「생성 파일」 은 테스트 docstring 1건뿐. 경고 문구는 qg 글자에 없다. 주장과 일치 — 조사가 남긴 「링크 대상 미확인」 한계는 본체가 shared 까지 훑어 닫았다 (조사 1 RC4)
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#나눠 돌림 — 403행(크면 파일 묶음으로 나눠 부를 수 있다)과 474행(보안 fail-closed)을 읽었다. 나눌 기준 수치는 없다. 주장과 일치 (조사 1 RC5)
- 확인 RC6 — 반증 — shared/codex/detect_codex.sh#timeout_binary_missing — 러너에 호출 시간 상한이 없다는 것(run_codex_reviewer.sh 240행)과 감지기가 timeout 바이너리를 요구한다는 것(85–93행)은 맞다. 그러나 「쓰지 않는 도구를 요구하는 낡은 게이트」 라는 주장은 틀렸다 — 감지기 101행이 그 바이너리로 `codex --version` 판 확인을 5초로 묶는다(84행 주석 「hung version probe」). 남는 사실은 「timeout 이 없는 기기에서는 codex 리뷰가 통째로 빠진다」 다 (조사 1 RC6)
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#tools.web_search=false — 249–259행 호출에 analytics · otel 을 끄는 설정이 없다. plugins · shared 의 `analytics` · `DISABLE_TELEMETRY` · `NONESSENTIAL_TRAFFIC` 0건. 주장과 일치 (조사 1 RC7)
- 확인 RC8 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#호출 줄 — 14행 호출 꼴, 21–23행 미설치 시 건너뜀과 `--no-qg`. 주장과 일치 (조사 1 RC8)
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#RESULT_NAME — 17–18행 두 파일 이름, 160–194행 read_archive 가 그 둘만 읽는다. 주장과 일치 (조사 1 RC9)
- 확인 RC10 — 확인 — shared/test-selection/README.md#DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST — 9행, merge_check.py 50–52행이 같은 스크립트를 쓴다. 두 플러그인의 run-test-selection.sh 는 같은 대상을 가리키는 링크다(git mode 120000 · 같은 blob). 주장과 일치 (조사 1 RC10)
- 확인 RC11 — 확인 — shared/README.md#두 락 모두 — 23행. 주장과 일치 (조사 1 RC11)
- 확인 RC12 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#Critique → revise → re-critique — 4행 설명, 220 · 238 · 284행, synthesize_artifact_findings.py 37–41행. plugins/spec-distill 전체에서 `artifact-critique` 0건(테스트 포함). shared/README.md 38행 docreview. 주장과 일치 (조사 1 RC12)
- 확인 RC13 — 확인 — plugins/spec-distill/dependencies.md#superpowers — 18 · 19 · 34행, quality-gates/dependencies.md 18행. 세 dependencies.md 어디에도 `codex` 가 없다. 주장과 일치 (조사 1 RC13)
- 확인 RC14 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#시작 구성 — 380–389행 표, 474행, agents/code-recritic.md 38행, 1611행(secret-scan) · 1614–1618행(e2e). 주장과 일치 (조사 1 RC14)
- 확인 RC15 — 확인 — plugins/project-init/templates/shared/pr-process.md#quality-gates (설치 시) — 78행. docs/git-workflow/pr-process.md 78행과 같은 글. 주장과 일치 (조사 1 RC15)
- 확인 RC16 — 확인 — plugins/quality-gates/dependencies.md#claude-code — 17행 2.1.332 · 기록. 주장과 일치 (조사 2 RC1)
- 확인 RC17 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#One pipeline, one verdict — 6–8행 설명. 주장과 일치 (조사 2 RC2)
- 확인 RC18 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#다른 모델 계열 — 384행 「codex 러너 · 항상 시도」. 주장과 일치 (조사 2 RC3)
- 확인 RC19 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#정확성 — 382–389행. RC14 와 같은 자리. 주장과 일치 (조사 2 RC4)
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#바이너리로 보여 — 289행. RC3 · RC4 와 같은 결론. 주장과 일치 (조사 2 RC5)
- 확인 RC21 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Law 2 (Writer ≠ Reviewer) — 51–52행, 두 agent 의 `tools: Read, Grep, Glob`. 레포 쪽 주장과 일치. Workflow agent 에 도구 범위를 줄 수 있는지는 조사도 「확인 못 함」 으로 냈다 (조사 2 RC6)
- 확인 RC22 — 확인 — shared/deps/check_deps.py#def entry — 35행 강도 셋, 40–44행 FIXES 가 python · git · gh 셋, 230행 · 311행. 주장과 일치 (조사 5 RC1)
- 확인 RC23 — 확인 — plugins/quality-gates/dependencies.md#의존 표 — 14–18행. codex · PyYAML 행이 없다. 주장과 일치 (조사 5 RC2)
- 확인 RC24 — 확인 — plugins/spec-distill/dependencies.md#의존 표 — 14–20 · 22–34행. 주장과 일치 (조사 5 RC3)
- 확인 RC25 — 확인 — plugins/project-init/dependencies.md#python-hook — 14–16행, SKILL.md 30행. 주장과 일치 (조사 5 RC4)
- 확인 RC26 — 확인 — plugins/spec-distill/README.md#Prerequisites — 434–449행. 주장과 일치 (조사 5 RC5)
- 확인 RC27 — 확인 — plugins/quality-gates/README.md#사전 요건 — 396–410 · 217–219행. 주장과 일치 (조사 5 RC6)
- 확인 RC28 — 확인 — plugins/project-init/README.md#통합 — 108–111행, hooks.json 10행. 「부르는 코드가 없다」 는 부재 주장은 따로 훑지 않았다 (조사 5 RC7)
- 확인 RC29 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#superpowers 확인 — 39 · 48행, conducting-manual.md 6행. 세 플러그인 skill 의 `--need` 열 곳 어디에도 superpowers · quality-gates 가 없다. 주장과 일치 (조사 5 RC8)
- 확인 RC30 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#통합 리뷰어 — 124행. 주장과 일치 (조사 5 RC9)
- 확인 RC31 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#머지 메뉴 — spec-distill 의 references · skills 에서 이름으로 불리는 superpowers skill 은 열한 개다(`git grep -o` 로 셈). 50행은 그 메뉴의 「3번」 에 기댄다. 주장과 일치 (조사 5 RC10)
- 확인 RC32 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#B-1 — superpowers 가용성 분기 — 442–444 · 563행, roadmap-draft/SKILL.md 250행. 713행과 spec-review 설명은 따로 읽지 않았다 (조사 5 RC11)
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/workflow_superpowers.py#TASK_HEAD — 23–27행, 쓰는 모듈 여섯, shared/settings/repo_defaults.py 23–25행. 주장과 일치 (조사 5 RC12)
- 확인 RC34 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#subagent_type: "pr-review-toolkit:<리뷰어>" — 405–407 · 507–521행. 주장과 일치 (조사 5 RC13)
- 확인 RC35 — 확인 — shared/codex/detect_codex.sh#emit_skip — 59–122행 판정 순서와 바닥 0.118.0, 호출 자리 셋(249 · 139 · 489행), runner_common.sh 103–125행, 두 플러그인의 codex-killswitch.conf 와 감지기 링크. 주장과 일치 (조사 5 RC14)
- 확인 RC36 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#다른 전제 각도 — codex — 563–570행, 러너 4행 처분, artifact-critique 208 · 237 · 260행. 주장과 일치 (조사 5 RC15)
- 확인 RC37 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#DETECT_OUT — 403 · 418 · 656행, README 449행. 주장과 일치 (조사 5 RC16)
- 확인 RC38 — 확인 — plugins/spec-distill/scripts/gh_repo.py#STOP_NO_GH — 38행, 110행. 주장과 일치. 하위 명령 목록은 따로 세지 않았다 (조사 5 RC17)
- 확인 RC39 — 확인 — plugins/quality-gates/scripts/gh-repo.sh#gh 가 없다 — 24–27행 rc 4, discover-spec.sh 220행, publish-comment.sh 15 · 70행, artifact-critique 35행. 주장과 일치 (조사 5 RC18)
- 확인 RC40 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — 17 · 19 · 91 · 134행, conductor_sync.py 479–491행. 주장과 일치 (조사 5 RC19)
- 확인 RC41 — 확인 — plugins/spec-distill/agents/open-researcher.md#tools: — 5행과 웹 도구를 쓰는 agent 다섯, context-build SKILL 의 web 비활성 줄. steelman.md 134–140행은 따로 읽지 않았다 (조사 5 RC20)
- 확인 RC42 — 확인 — plugins/quality-gates/references/e2e.md#걸을 도구 — 27–29행, e2e-state.sh 306–308행. 주장과 일치 (조사 5 RC21)
- 확인 RC43 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#import yaml — 39행(보호 없음), synthesize_artifact_findings.py 37행, extract_codex_artifact_yaml.py 29행, docreview_state.py 32–35행 · qg_review_archive.py 55–61행(보호 있음). qg 의존 표에 PyYAML 행 0건. 주장과 일치 (조사 5 RC22)
- 확인 RC44 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 22–30행. 주장과 일치 (조사 5 RC23)
- 확인 RC45 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#호출 줄 — 9–23 · 194–202 · 213–224행, setup-qg.sh 155행. 주장과 일치 (조사 5 RC24)
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#def read_archive — 64–194행 전부를 읽었다. 절 이름 · 칸 이름 · 판정 갈래가 주장대로다. state-file-format.md 9–11행. 주장과 일치 (조사 5 RC25)
- 확인 RC47 — 확인 — plugins/quality-gates/scripts/verdict.py#def render_line — 204–245행. qg_review_file.py 의 「판정 줄」 칸은 205 · 269 · 417행이다(조사의 100행은 아니다 — 내용은 같다). qg-review.md 245 · 303행 (조사 5 RC26)
- 확인 RC48 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#머지 앞 리뷰 상태 — 50 · 88 · 293행. 주장과 일치. 종료 코드 표는 따로 읽지 않았다 (조사 5 RC27)
- 확인 RC49 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#GATE_OPEN_NO_QG — 883행 · 1414행. `--no-qg` 인자 자리는 1563 · 1565 · 1568행이다(조사의 줄 번호와 다르다 — 내용은 같다) (조사 5 RC28)
- 확인 RC50 — 확인 — plugins/spec-distill/references/#qg-review.md 를 가리키는 자리 — references 에서 `qg-review.md` 12줄 · `qg_review_state.py` 10줄. walk-table · roadmap-ontology · team-files 세 자리는 따로 읽지 않았다 (조사 5 RC29)
- 확인 RC51 — 확인 — shared/suite-lock/README.md#바꿀 때 — 17–18행, with-suite-lock.sh 50–77행, setup-qg.sh 221–223행, merge_check.py 141–154행. 주장과 일치 (조사 5 RC30)
- 확인 RC52 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#AGENTS_PER_EPIC — 72행, README 350행. 주장과 일치 (조사 5 RC31)
- 확인 RC53 — 확인 — docs/git-workflow/pr-process.md#quality-gates (설치 시) — 78행, project-init README 111행, docs/plugin-authoring.md 34행(조사의 28행에는 그 이름이 없다) (조사 5 RC32)
- 확인 RC54 — 확인 — tools/plain-language/test_measure_output.py#question: "(qg — 175–182행, measure_output.py 61–74행, tools/adjudication 의 qg 경로 30줄. 주장과 일치 (조사 5 RC33)
- 확인 RC55 — 확인 — plugins/quality-gates/dependencies.md#gh — 16행 2.88.1 · 멈춤. 주장과 일치 (조사 4 RC1)
- 확인 RC56 — 확인 — plugins/quality-gates/dependencies.md#pr-review-toolkit — 18행. 주장과 일치 (조사 4 RC2)
- 확인 RC57 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#정확성 — 382–388 · 508행. 주장과 일치 (조사 4 RC3)
- 확인 RC58 — 확인 — plugins/spec-distill/dependencies.md#superpowers — 18행. 주장과 일치 (조사 4 RC4)
- 확인 RC59 — 확인 — plugins/spec-distill/references/conducting-step-5.md#부를 skill — 16행, qg-review.md 316행. 주장과 일치 (조사 4 RC5)
- 확인 RC60 — 확인 — shared/codex/detect_codex.sh#CODEX_VERSION_FLOOR — 122행 0.118.0, 110–111행 known-bad 셋. 레포 쪽 주장과 일치. 보안 권고의 영향 판 범위는 웹 주장이라 본체가 따로 확인하지 않았다 (조사 4 RC6)
- 확인 RC61 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행. RC7 과 같은 결론. 주장과 일치 (조사 4 RC7)
- 확인 RC62 — 확인 — plugins/quality-gates/README.md#DEVBREW_QUALITY_GATES_DISABLE_CODEX — 502행 · 391–392행. 주장과 일치 (조사 4 RC8)
- 확인 RC63 — 확인 — docs/testing.NOTICE.txt#저장소 — 4–6행. plugins 에서 `mattpocock` 0건, `feature-dev` 는 CHANGELOG · tests 뿐. 주장과 일치 (조사 4 RC9)
- 확인 RC64 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.md#기본 code-review 명령이나 Workflow — 25행. 주장과 일치 (조사 4 RC10)
- 확인 RC65 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/pr-review-toolkit/1.0.1/agents/code-reviewer.md#By default, review unstaged changes — 4행 model: opus, 21행, 41행. qg 가 부르는 리뷰어 다섯 모두 `tools:` 줄이 없다(code-simplifier 와 review-pr 명령은 따로 읽지 않았다). 주장과 일치 (조사 4 RC11)
- 확인 RC66 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/requesting-code-review/code-reviewer.md#git diff — 29–30행, 54–61행(하위 agent 금지 · 크면 스스로 나눠 본다), receiving-code-review/SKILL.md 21행. 같은 설치본의 brainstorming/scripts/server.cjs 106–112행이 primeradiant.com 로고 주소와 끄는 변수 셋을 둔다. 주장과 일치 (조사 4 RC12)
- 확인 RC67 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/code-review/1.0.1/commands/code-review.md#launch parallel subagents to validate — 2행, 56–58행, 64행. 주장과 일치. feature-dev 쪽은 따로 읽지 않았다 (조사 4 RC13)
- 확인 RC68 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행 호출 꼴, 233–236행(추론 강도를 고정하지 않는다). 주장과 일치 (조사 3 RC1)
- 확인 RC69 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#version_below_floor — 597행, tests/mocks 의 0.117.0 · 0.145.0. 주장과 일치 (조사 3 RC2)
- 확인 RC70 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#익명화 전 목록 — 667행 prepare, 680–685행(raw diff 만 · 대응표는 재비판자가 닿지 않는 폴더). 레포 쪽 주장과 일치. 바깥 후보에 출처 가림이 없다는 부분은 웹 주장이다 (조사 3 RC3)
- 확인 RC71 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/differential-test.md#차등 테스트 절차 — 1–12행(제목과 3행 설명이 조사에서는 한 줄로 합쳐져 있었다 — 내용은 같다), 72행 기준선 커밋. 주장과 일치 (조사 3 RC4)
- 확인 RC72 — 확인 — plugins/quality-gates/scripts/review-diff.sh#review-i<N>.diff — 23행. RC1 · RC2 와 같은 결론. 주장과 일치 (조사 3 RC5)
- 확인 RC73 — 확인 — plugins/quality-gates/scripts/publish-comment.sh#qg 게시의 유일한 sink — 2–6행. 주장과 일치 (조사 3 RC6)
- 확인 RC74 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#읽는 파일은 보관 폴더의 둘뿐이다 — 5–6행, 21–22행(판정 없음 · 다른 범위 사유), 165 · 172 · 174행(「얻지 못함」 으로 돌려준다). 주장과 일치 (조사 7 RC1)
- 확인 RC75 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행(웹 검색만 설정으로 끈다). plugins/quality-gates 전체에 analytics · GH_TELEMETRY · DO_NOT_TRACK 0건, telemetry 는 tests/e2e-scenarios.md 190행 한 줄(비용 기록 이야기)뿐. 주장과 일치 (조사 7 RC2)
- 확인 RC76 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md### 5. degrade — 352행 「codex 리뷰어가 세 라운드 모두 돌지 못했다 — 사용 한도 초과」. 그 호출이 qg 가 아니라 spec-distill 문서 리뷰의 codex 경로라는 단서까지 주장과 일치 (조사 7 RC3)
- 확인 RC77 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Their output is prose; you convert each finding to a YAML item. — 520행. 주장과 일치 (조사 9 RC1)
- 확인 RC78 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Step 3 — reviewers — 380–389행 구성표: `pr-review-toolkit:*` 다섯, 자체 보안 리뷰어, codex 러너, 자체 재비판. 주장과 일치 (조사 9 RC2)
- 확인 RC79 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`FILTERED_DIFF` — 356–357행(칸 사본 경로를 준다), 523행 「응답 사본 · 대조」, 536 · 550행 `qg_nonce.py check` · `check-reviewer`. 주장과 일치 (조사 9 RC3)
- 확인 RC80 — 확인 — plugins/quality-gates/scripts/publish-comment.sh#qg 게시의 유일한 sink — 2–5행(kill switch → 인증 → 열린 PR → secret-scan → 길이 → 이미 단 댓글 확인), 146행 secret-scan 호출. 주장과 일치 (조사 9 RC4)
- 확인 RC81 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Publish — 1422행 제목, 1431행 「판정이 무엇이든 … 그 판정을 그대로 게시한다」. 주장과 일치 (조사 9 RC5)
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#읽는 파일은 보관 폴더의 둘뿐이다 — 5–6행. RC74 와 같은 자리. 주장과 일치 (조사 9 RC6)
- 확인 RC83 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#def anonymize — 384–401행. 익명 목록의 칸은 f · file · line · disposition · summary 이고 등급(severity)은 `disposition` 칸으로 실린다(조사는 칸 이름을 severity 로 적었다 — 내용은 같다). 주장과 일치 (조사 9 RC7)
- 확인 RC84 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#범위 모드면 — 1433–1435행 「게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다」. 주장과 일치 (조사 9 RC8)
- 확인 RC85 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \`(249행) — 넘기는 설정은 project_doc_max_bytes · 웹 끔 둘 · --json 이고 전송을 끄는 설정이 없다
- 확인 RC86 — 확인 — plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh#`codex exec - \`(139행) — 같은 인자 묶음이고 전송을 끄는 설정이 없다
- 확인 RC87 — 확인 — shared/docreview/scripts/run_docreview_codex_reviewer.sh#`codex exec - \`(489행) — 전송을 끄는 설정이 없다. plugins/spec-distill/scripts/ 의 같은 이름은 이 파일을 가리키는 링크다
- 확인 RC88 — 확인 — shared/codex/detect_codex.sh#`codex --version`(101행) — 판 바닥 0.118.0(122행) · 0.120.0–0.120.2 막음(110행) · 인증 셋 중 하나(79행). runner_common.sh 는 `codex exec` 를 두지 않는다고 적는다(109행)
- 확인 RC89 — 확인 — shared/codex/runner_common.sh#`codex_profile_name()`(110행) — 프로필 이름은 사람이 설정에 적었을 때만 생긴다. 「`-c` 가 프로필보다 앞선다」 는 문서의 우선순위에서 미룬 것이고 실행으로 재지 않았다
- 확인 RC90 — 확인 — plugins/quality-gates/scripts/doc_paths.py#`def select`(177행) — 경로를 빼는 규칙은 이 파일 하나이고 기본 패턴은 README* · CHANGELOG*(36행), 문서 형식이면서 모델이 읽는 파일이 아닐 때만 뺀다(185행). 생성 파일 규칙은 없다
- 확인 RC91 — 확인 — plugins/quality-gates/scripts/doc_paths.py#`default-settings-changed`(241행) — 리뷰하는 변경이 그 설정 키를 바꾸면 기본 목록으로 돌아간다. 머리 주석이 「리뷰 범위를 정하지 못하게」 라고 적는다(7행)
- 확인 RC92 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`doc_paths.py" select`(426행) — 경로 목록 → 제외 고르기 → 접두 경로 되살리기 → 남길 경로를 `:(literal)` 로 적어 diff 만들기 → 바이너리 가리기 순서다. 뺀 수는 stdout `excluded:` 에 나온다(151행)
- 확인 RC93 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`say_binary`(463행) — 「Binary files … differ」 줄이 실제로 있을 때만 세고(618–622행), 걸리면 `degraded: yes` 를 낸다(662행). `--text` 를 붙이지 않는다(130행)
- 확인 RC94 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「바이너리로 보여 내용 없이 든 바뀐 경로」(282 · 778행) — 리뷰하지 못한 항목이 있으면 `--reason error-axis` 를 싣는다
- 확인 RC95 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「리뷰에서 뺀 경로」(293행) — 문서 경로 제외는 공시 한 줄이고, 전부 빠지면 「리뷰할 diff 가 비었다」 로 scope-empty 로 간다(297행). verdict.py 는 `--excluded` 를 받지 않는다(308–309행)
- 확인 RC96 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「경로 목록은 옮기지 않는다」(1355행) — 결과 파일의 문서 경로 절은 요약 줄만 옮기고, PR 코멘트는 이해글과 판정 줄뿐이다(1531행)
- 확인 RC97 — 확인 — plugins/quality-gates/scripts/verdict.py#`REASONS`(26–39행) — 사유는 열둘로 닫혀 있고 생성 파일 · 뺀 파일을 뜻하는 사유가 없다
- 확인 RC98 — 확인 — plugins/quality-gates/tests/test_review_diff.sh#`case_binary_attr_not_reviewed()`(126행) — 바이너리 · 문서 제외 · 인증 막기 케이스가 이 파일에 있고(222 · 783 · 1267행), `--excluded` 거절은 test_v1_verdict_line.sh 152–154행, 판정 펜스의 제외 자리 부재는 test_verdict_no_reread.sh 144행이 잠근다
- 확인 RC99 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`GITD=(`(136행) — plugins · shared 의 추적 파일에 linguist · @generated 가 0건이고 qg 스크립트 · skill 에 minif · package-lock 이 0건이다. 추적되는 `.gitattributes` 는 없다
- 확인 RC100 — 확인 — plugins/quality-gates/agents/security-reviewer.md#`tools: Read, Grep, Glob`(6행) — 입력 칸은 다섯이고(7행 아래) 파일은 122줄이다
- 확인 RC101 — 확인 — plugins/quality-gates/agents/security-reviewer.md#`## Hunt categories`(53행) — 읽지 못하면 `QG_INPUT_UNREADABLE:` 한 줄만 낸다(36 · 92행). 웹 도구가 없다는 문장이 의존 매니페스트 항목에 있다(66행)
- 확인 RC102 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「늘 부른다」(448행) — 구성표의 보안 행이 「항상」 이다(383행)
- 확인 RC103 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「**칸 사본**」(409행) — 호출 앞에 `qg_nonce.py attach` 가 사본을 만들고(418–419행) 응답은 `check-reviewer` 가 대조한다(550행)
- 확인 RC104 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「**fail-closed 의 뜻**」(474행) — 두 번째 시도도 실패하면 `security: absent(source-failed)` 이고 판정은 `not-certified (angle-absent)` 다. angles.py 30행 · synthesize_findings.py 1009행 · verdict.py 33행이 받친다
- 확인 RC105 — 확인 — plugins/quality-gates/tests/test_security_reviewer_persona.sh#파일 줄 수 — 148 · 37 · 205줄과 fixture 세 파일이 맞다. `security-reviewer` 문자열은 본체가 세면 추적 파일 31개 · 203줄이다(주장은 32개 · 215회 — 세는 단위가 다르다)
- 확인 RC106 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`## e2e`(930행) — 절은 930행에서 E6 결과 줄 펜스(1100행) 뒤까지이고, 최종 판정 펜스는 그 줄이 비면 exit 4 다(1200행). 범위 모드는 걷지 않은 실행으로 E6 만 돈다(1120행)
- 확인 RC107 — 확인 — plugins/quality-gates/references/e2e.md#「걸을 도구」(27행) — API · CLI 는 Bash 로, 웹 UI 는 접근성 트리 스냅숏을 주는 브라우저 도구가 있을 때만 걷는다(28–30행). 파일은 157줄이다
- 확인 RC108 — 확인 — plugins/quality-gates/references/e2e.md#「승인이다」(54행) — 고른 시나리오가 부팅 명령 실행의 승인이고 추천을 달지 않는다(57행). 게이트 선택지는 판정안마다 정해져 있고(105–107행) 뒤집으면 `e2e-flip.md` 에 적는다(154행)
- 확인 RC109 — 확인 — plugins/quality-gates/scripts/e2e-state.sh#`cmd_propose`(315행) — 하위명령 다섯(363행) · 포트가 이미 열려 있으면 `boot-failed: port-in-use`(240행) · 새 세션으로 띄움(248행) · 시작 시각 대조(294–297행) · kill switch 면 exit 3(21 · 57행). 파일은 372줄이다
- 확인 RC110 — 확인 — plugins/quality-gates/scripts/verdict.py#`E2E_STATES`(42–43행) — 여덟 값이고 `fail` 만 defect(46행), 미확인 · 무효는 사유 `e2e-unconfirmed`(45행)다
- 확인 RC111 — 확인 — plugins/quality-gates/tests/test_e2e_state.sh#파일 줄 수 — 451 · 384 · 129 · 72줄, fixture 여덟 파일 296줄, e2e.md 157줄, e2e-state.sh 372줄, e2e-scenarios.md 197줄이 모두 맞다
- 확인 RC112 — 확인 — plugins/quality-gates/switches.md#`DEVBREW_QUALITY_GATES_DISABLE_E2E`(18행) — 은퇴 행이고 실행을 막으려면 차등 테스트 끄기 변수를 쓰라고 적는다
- 확인 RC113 — 확인 — plugins/quality-gates/.claude-plugin/plugin.json#`"version": "19.1.0"`(4행) — 의존 표의 claude-code 행은 2.1.332 · 기록, pr-review-toolkit 행은 판 없이 기록이다(dependencies.md 17–18행)
- 확인 RC114 — 확인 — plugins/quality-gates#telemetry · analytics 검색 — 추적 파일에 telemetry 는 tests/e2e-scenarios.md 190행 한 건이고 analytics 는 0건이다
- 확인 RC115 — 확인 — docs/superpowers/roadmaps/*/reviews/*.md#`- qg 판정:` — 추적되는 기록 37건(로드맵 여섯), 판정은 defect 26 · clean 5 · not-certified 6(silent-drop 5 · scope-empty 1), 차등 새 실패가 0 이 아닌 것 1건, 37건 모두 「e2e 안 함」 — 본체가 다시 세어 같은 수
- 확인 RC116 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#「셸 복사한다」(199행) — 보관 사본은 메인 체크아웃의 `.claude/spec-distill/conductor/` 아래에 있고 `.gitignore` 219행이 막는다. result.md 는 102건이고 한 건은 판정이 없다
- 확인 RC117 — 확인 — (추적 안 됨) 메인 체크아웃 `.claude/spec-distill/conductor/*/files/report/qg-*/result.md`#`qg:` 줄 — 101건이 defect 70 · clean 20 · not-certified 11(silent-drop 10 · scope-empty 1), 차등 새 실패 1건, angle-absent 5건, 모두 「e2e 안 함」, 판정이 겹쳐 쌓인 파일 없음 — 본체가 다시 세어 같은 수. 설계문서 두 줄의 「재비판은 … 적용되지 않았다」 도 그 자리에 있다(test-prune-design 463 · 467행)
- 확인 RC118 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`printf '\n## 지적\n\n'`(1374행) — 결과 파일에는 지적 표와 낮춘 표만 옮긴다(1374–1375행). 처분 줄은 render_disposition.py 39행이 내고 결과 파일로 가지 않는다. 낮춘 지적은 32건 실행 68행이다(본체 셈)
- 확인 RC119 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#`session_id` · `started_at`(17–18행) — 머리말은 그 둘뿐이고 codex 실행 여부 · 도구 판 칸이 없다. codex 를 건너뛰면 화면 배너로만 알리고(SKILL.md 605행), 다른 모델 계열 각도는 판정을 막는 집합에 없다(angles.py 26–30행). 낸 곳에 codex 가 있는 보관 사본은 15건이다(본체 셈)
- 확인 RC120 — 확인 — docs/superpowers/specs/2026-11-26-test-prune-design.md#「codex 는 사용 한도로 돌지 못했다」(458 · 463 · 467 · 469 · 470행) — 설계문서 지휘 기록에 자유 글로 남는다. 줄 수는 낱말에 따라 달라지는 하한이다 — 본체의 정규식으로는 판정 줄 45줄 가운데 못 돎 32줄(파일 14개) · 돌았다 5줄(주장은 34줄 · 파일 15개 · 5줄)
- 확인 RC121 — 미확인 — docs/superpowers/intent/*.audit.md · docs/superpowers/interview/*.audit.md#`- degrade:` — 든 예 가운데 이번 의도 싱크의 기록 한 건만 앞서 확인했다(RC76). 나머지 목록과 재비판 기각 표는 다시 열어 보지 않았다
- 확인 RC122 — 확인 — docs/superpowers/specs/2026-10-09-qg-v10-c2-replay-record.md#「confirm 73 · raise 5 · reject 1 · lower 1」(103행) — 8건 중 8건 · 하위 결함 20건 중 19건(107행), 한 건은 codex 단독(109행), 재현 입력은 남기지 않았다(73 · 131행)
- 확인 RC123 — 확인 — shared/deps/check_deps.py#`if row["strength"] == "멈춤":`(336행) — 「기록」 행은 판이 달라도 통과 목록으로 간다(340–341행). qg 진입은 `--need python,git,gh` 만 싣는다(SKILL.md 36행). claude 판을 재는 곳은 measure 다(240행)
- 확인 RC124 — 확인 — plugins/quality-gates/dependencies.md#`| claude-code | 2.1.332 | 2026-11-26 | 기록 |`(17행) — spec-distill(20행) · project-init(16행)도 같은 기록 행이다. 판 칸은 measure 가 쓴다는 문장뿐이고(8행) 언제 다시 잴지는 적혀 있지 않다
- 확인 RC125 — 확인 — docs/superpowers/specs/2026-10-20-dependency-portability-design.md#「Claude Code 판은 기록만」(216행) — `claude --version` 이 실행 중인 판과 다를 수 있어 판정에서 뺐다. 실행 판 대조는 플러그인 자기 판이 맡는다(168행)
- 확인 RC126 — 확인 — plugins/spec-distill/dependencies.md#「확인한 판 — Claude Code 2.1.296 – 2.1.327.」(27행) — 세션 기록 칸이 바뀌면 「확인 못 함」 으로 멈춘다(29행). check_deps.py 가 재지 않는다(24행)
- 확인 RC127 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`comment-head.md"; printf`(1531행) — 결과 파일과 PR 코멘트에 도구 판 칸이 없다. detect_codex.sh 는 `codex_version:` 을 stdout 으로만 낸다(145행). 설계문서의 손으로 적은 판 줄은 한 건만 봤다(test-prune-design 456행 「19.0.1」)
- 확인 RC128 — 확인 — (추적 안 됨) 메인 체크아웃 `…/files/report/qg-E2-premerge-pr341-2026-11-26/result.md`#`| 심각도 | 위치 | 내용 | 낸 곳 |`(39행) — 지적 표에 낸 곳 칸이 있다

- 대체됨: 「감지기가 쓰지 않는 timeout 도구를 요구한다」(조사 1) → 감지기가 그 도구로 codex 판 확인을 5초로 묶는다. 남는 사실은 「timeout 이 없는 기기에서는 codex 리뷰가 통째로 빠진다」 다 (RC6 반증)
- 대체됨: 「로컬 /code-review 는 REVIEW.md 를 읽지 않는다」(공식 문서 페이지 · 조사 1 · 3) → changelog 2.1.337 이 로컬 /code-review 의 REVIEW.md 규칙 수정을 적어 지금 판은 읽는 것으로 보인다. 문서끼리 어긋나 「확인 못 함」 으로 둔다 (조사 2 · 조사 6)
- 대체됨: 「기본 리뷰 기능에 따로 과금되는 단계가 있는지 확인하지 않았다」(seed 다시 검증할 것) → 클라우드 단계가 사용 크레딧으로 따로 과금된다 (조사 2 · 조사 6)
- 대체됨: 「superpowers 가 개인 관리인지 확인하지 않았다」(seed 다시 검증할 것) → 개인 계정 소유 · 한 사람 78% · 회사 표기 · verified (조사 4)
- 대체됨: 「로컬 /code-review 가 REVIEW.md 를 읽는지 확인 못 함」(R1) → 2.1.333(루트) · 2.1.334(폴더)에서 지원이 들어왔고 2.1.335 · 2.1.337 에서 고쳐졌다. 공식 문서 페이지가 낡았다 (조사 8 · 조사 10)
- 대체됨: 「부분 대체는 글로 나온 지적을 구조로 바꾸는 파서를 새로 만든다」(조사 7) → qg 는 지금도 바깥 리뷰어의 글을 모델이 YAML 로 옮긴다. 새 코드는 들지 않는다 (조사 9 · RC77)
- 대체됨: 「탐지 리뷰 · PR 코멘트 자리는 기본 리뷰가 후보」(R1) → `--comment` 는 재비판 · 판정 앞에서 지적을 올려 qg 의 게시 순서와 맞지 않는다. 후보로 남는 것은 탐지 자리뿐이다 (조사 9 · RC80 · RC81)
- 대체됨: 「구현을 바깥 것으로 바꾸면 직접 만든 양이 준다」(전제 P6) → 이 교체에서 바뀌는 탐지 자리 다섯은 이미 바깥 것이라 직접 만든 양이 거의 줄지 않는다 (조사 9 · RC78)
- 대체됨: codex 가 기본으로 사용 기록을 보내는지는 공식 문서에서 확인 못 함 → 기본으로 보낸다 — 공식 문서 문장과 `codex exec` 코드의 기본값이 같다 (조사 12 · 조사 18)
- 대체됨: 남길 기능의 효과를 잰 적이 없다 → 리뷰 층 전체로는 한 번 잰 기록이 있다(2026-10-09 · 고친 커밋 8건 재생) — 부품을 하나씩 빼서 잰 적은 없다 (조사 17)
- 대체됨: pr-review-toolkit 은 최근 6개월에 커밋 1건이 있다 → 그 1건은 판 문자열만 바꿨고 내용 변경은 0건이다 — 마지막 내용 변경은 2026-04-28 (조사 14 · 조사 18)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 5건 · 열린 채 남은 항목 0건(ask · decide 없음) — 3라운드의 고칠 곳 2건(0138b17b#r3.1 · 54d639fc#r3.1)은 수정 범위 확인 뒤 반영했으나 추가 라운드를 열지 않아 엔진에는 「아직 안 고친 곳 2개」 로 남았다(1단계의 사용자 선택: 「열지 않음」)
- codex: 없음 — exit_nonzero(quota · 세 라운드 모두 · 실호출 3회) · 웹: Claude doc-critic-web · codex codex 부재
- degrade: codex:exit_nonzero — codex 리뷰가 없어 다른 모델의 시각이 빠졌다(세 라운드 모두) · brief 경고 원장: 없음

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (R1 답):
  > "「부분 대체로 받는다 (권장)」 — 탐지 리뷰 · PR 코멘트는 기본 리뷰를 후보로, 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남길 것으로 두고 설계로 넘긴다"
- **S3** ☑ 선택 (R1 답):
  > "「뺀다 (권장)」 — 기본 리뷰의 클라우드 단계(ultra)를 후보에서 뺀다"
- **S4** ☑ 선택 (R1 답):
  > "「걸리지 않는다 (권장)」 — superpowers 는 「개인 혼자 관리」 기준에 걸리지 않는 것으로 본다"
- **S5** ☑ 선택 (R1 답):
  > "「코드 리뷰만 (권장)」 — 문서 비평 skill(artifact-critique)은 이번 재검토에 넣지 않는다"
- **S6** ☑ 선택 (R2 답):
  > "「보완 (builder·orchestrator 추천)」 — PR 코멘트는 qg 에 남기고, 탐지는 같은 과거 PR 에 두 구성을 돌려 견준 뒤 정한다"
- **S7** ☑ 선택 (R3 답):
  > "「상류가 바뀐다 (권장)」 · 「효과를 잰 적 없다 (권장)」 · 「옮기는 중에 깨진다 (권장)」 · 「멈춘 상류가 통과한다 (권장)」 — 위험 네 묶음을 모두 설계가 반드시 다뤄야 할 조건으로 넘긴다"
- **S8** ☑ 선택 (R3 답):
  > "「싣는다 (권장)」 — 레포에서 직접 확인한 사실을 결과물의 근거로 싣는다"
- **S9** ☑ 선택 (R3 답):
  > "「자동으로 빼고 알린다 (권장)」 — 생성 파일은 설치한 레포가 적지 않아도 리뷰 입력에서 빼고 무엇을 뺐는지 결과에 남긴다"
- **S10** ☑ 선택 (R3 답):
  > "「자기 호출은 끄고 나머지는 안내 (권장)」 — qg 가 부르는 codex · gh 호출은 전송을 끄고, 사용자가 직접 쓰는 쪽은 끄는 법을 안내한다"
- **S11** ☑ 선택 (R4 답):
  > "「확실한 수리 먼저, 재기는 따로 (권장)」 — 생성 파일 빼기 · 전송 끄기를 먼저 하고, 과거 PR 로 재는 일은 따로 한다"
- **S12** ☑ 선택 (R4 답):
  > "「맞다 (권장)」 — 설계로 넘길 열린 질문 여섯(OQ13–OQ18)이 맞다"
- **S13** ☑ 선택 (R5 답):
  > "「스캔 · 범위 모드만 못박는다 (권장)」 — 비밀값 스캔 · 범위 모드는 남길 것으로 못박고, 보안 리뷰어 · e2e 걷기는 설계가 다시 본다"
- **S14** ☑ 선택 (R6 답):
  > "「세 자리 모두 끈다 (권장)」 — devbrew 가 부르는 codex 호출 세 자리(qg 코드 리뷰 · qg 산출물 비평 · spec-distill 문서 리뷰) 모두에서 사용 기록 전송을 끈다"
- **S15** ☑ 선택 (R7 답):
  > "「포화로 보고 종료 (권장)」 — 지금까지 확인한 것으로 결과물을 쓰고, 남은 확인은 위험과 열린 질문으로 설계에 넘긴다"
- **S16** ☑ 선택 (R7 답):
  > "「둘 다 더한다 (권장)」 — codex · gh 의 최소 판을 보안 권고에 맞춰 올리는가, qg 결과 파일에 codex 실행 여부와 도구 판을 적는 칸을 더하는가를 설계로 넘길 열린 질문에 더한다"
- **S17** ☑ 선택 (R8 답):
  > "「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 — 이 일을 덩어리로 나눠 로드맵 잡기에서 에픽마다 따로 승인한다"
- **S18** ☑ 선택 (리뷰 1라운드 답):
  > "「고친다 — devbrew 전체 gh 호출 (권장)」 — 「자기 호출」을 devbrew 전체로 읽고 지금 글자를 둔다"
- **S19** ☑ 선택 (리뷰 1라운드 답):
  > "「고친다 — 기준 커밋 규칙만 믿는다 (권장)」 — 자동 판정에 기준 커밋 쪽 규칙만 쓰고, 변경이 붙인 표지로만 걸린 파일은 「생성 파일로 보임」 표시만 단다"
- **S20** ☑ 선택 (리뷰 1라운드 답):
  > "「고친다 — 쓰는 모델 제공자는 제외 (권장)」 — 「제3자 서버」를 이미 계정으로 쓰는 모델 제공자(Anthropic · OpenAI) 밖의 서버로 정의해 codex 는 남는다"
- **S21** ☑ 선택 (리뷰 1라운드 답):
  > "「고친다 — 「만」을 두고 근거를 단다 (권장)」 — 기준을 「Claude Code 안에서 부를 수 없고 밖에서만 도는 것」으로 읽어 codex CLI 는 걸리지 않는다"
- **S22** ☑ 선택 (리뷰 2라운드 답):
  > "「고친다 — 안내 글 명령에도 붙인다 (권장)」 — 모델이 안내 글을 읽고 치는 gh 명령도 devbrew 호출로 보고 명령마다 끄는 설정을 붙인다. 직접 치는 gh 는 안 건드린다"

## 7. 확산 원자료

- «code-review-local» — https://code.claude.com/docs/en/code-review-local — 위험 줄의 근거
- «context-rot» — https://trychroma.com/research/context-rot — 위험 줄의 근거
- «arxiv-2510-05381» — https://arxiv.org/html/2510.05381v1 — 위험 줄의 근거
- «cc-changelog» — https://code.claude.com/docs/en/changelog — 위험 줄의 근거
- «arxiv-2610-01471» — https://arxiv.org/pdf/2610.01471 — 위험 줄의 근거
- «copilot-review-blog» — https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/ — 위험 줄의 근거
- «arxiv-2611-18616» — https://arxiv.org/pdf/2611.18616 — 위험 줄의 근거
- «arxiv-2512-05379» — https://arxiv.org/html/2512.05379v1 — 위험 줄의 근거
- «arxiv-2606-15689» — https://arxiv.org/abs/2606.15689 — 위험 줄의 근거
- «martian-bench» — https://github.com/withmartian/code-review-benchmark — 위험 줄의 근거
- «codex-plugin-cc» — https://github.com/openai/codex-plugin-cc — 위험 줄의 근거
- «gh-telemetry-changelog» — https://github.blog/changelog/2026-04-22-github-cli-opt-out-usage-telemetry — 위험 줄의 근거
- «gh-telemetry-docs» — https://docs.github.com/en/github-cli/github-cli/github-cli-telemetry — 위험 줄의 근거
- «codex-config-reference» — https://developers.openai.com/codex/config-reference — 위험 줄의 근거
- «phorge-changeset-engine» — https://raw.githubusercontent.com/phorgeit/phorge/master/src/applications/differential/engine/DifferentialChangesetEngine.php — 위험 줄의 근거
- «codex-config-advanced» — https://learn.chatgpt.com/docs/config-file/config-advanced — 위험 줄의 근거
- «codex-updates-rs» — https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/tui/src/updates.rs — 위험 줄의 근거
- «fin-pr-approval» — https://ideas.fin.ai/p/from-ai-code-review-to-pr-approval — 위험 줄의 근거
- «arxiv-2401-15788» — https://arxiv.org/pdf/2401.15788 — 위험 줄의 근거
- «deflaker» — https://cs.cornell.edu/~legunsen/pubs/BellETAL18DeFlaker.pdf — 위험 줄의 근거
- «arxiv-2509-01494» — https://arxiv.org/pdf/2509.01494 — 위험 줄의 근거
- «arxiv-2601-19072» — https://arxiv.org/html/2601.19072 — 위험 줄의 근거
- «hyrums-law» — https://www.hyrumslaw.com/ — 위험 줄의 근거
- «ultrareview» — https://code.claude.com/docs/en/ultrareview — 클라우드 단계의 과금 · 실행 위치 · 안정 단계
- «claude-plugins-official» — https://github.com/anthropics/claude-plugins-official — 소유 · 라이선스 · 바깥 PR 을 받지 않는다는 README
- «pr-review-toolkit-commits» — https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit · https://claude.com/plugins/pr-review-toolkit — 커밋 일곱과 내용 변경 · 설치 수
- «code-review-plugin» — https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review · https://claude.com/plugins/code-review — code-review 플러그인의 판 · 설치 수(feature-dev 는 같은 저장소)
- «claude-security-readme» — https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md · https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md · https://code.claude.com/docs/en/claude-security.md — 스캔 대상 · 검증자 · 격리 · 사용 수치 전송
- «cc-commands» — https://code.claude.com/docs/en/commands · https://code.claude.com/docs/en/skills — 보안 리뷰 명령 · 앱 실행 명령의 문서 사실
- «codex-repo» — https://github.com/openai/codex · https://api.github.com/repos/openai/codex/releases/latest · https://registry.npmjs.org/@openai/codex/latest — 소유 · 라이선스 · 최신 판
- «codex-exec-lib-rs» — https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/exec/src/lib.rs · https://raw.githubusercontent.com/openai/codex/rust-v0.118.0/codex-rs/exec/src/lib.rs — codex exec 의 analytics 기본값 줄
- «codex-analytics-client-rs» — https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/client.rs — 분석 이벤트 큐가 생기는 조건 줄
- «codex-env-vars» — https://learn.chatgpt.com/docs/config-file/environment-variables — 끄는 환경 변수가 목록에 없다는 것
- «openai-cve-2026-19591» — https://openai.com/security/advisories/cve-2026-19591/ — 권고의 영향 판과 수정 판
- «superpowers» — https://github.com/obra/superpowers · https://claude.com/plugins/superpowers — 소유 · 기여 분포 · 설치 수 · 로고 요청과 끄는 변수
- «coderabbit-pricing» — https://www.coderabbit.ai/pricing · https://www.greptile.com/pricing · https://raw.githubusercontent.com/coderabbitai/skills/main/README.md — 두 서비스의 요금과 코드가 가는 곳
- «baseline-repo» — https://github.com/seanjohnson-dev/baseline — 차등 테스트를 하는 바깥 플러그인
- «claude-code-security-review» — https://github.com/anthropics/claude-code-security-review · https://api.github.com/repos/anthropics/claude-code-action — CI 전용 액션 둘
- «review-benchmarks» — https://github.com/withmartian/code-review-benchmark · https://arxiv.org/abs/2509.01494 · https://arxiv.org/abs/2610.13668 · https://arxiv.org/abs/2611.26942 · https://arxiv.org/abs/2603.23448 · https://arxiv.org/pdf/2609.35815 · https://arxiv.org/abs/2610.36010 — 조사 13 이 읽은 공개 벤치마크와 논문
- «anthropic-statistical-evals» — https://www.anthropic.com/research/statistical-approach-to-model-evals — 쌍 비교 권고
- «ossf-scorecard-checks» — https://github.com/ossf/scorecard/blob/main/docs/checks.md · https://github.com/ossf/scorecard/blob/main/checks/evaluation/maintained.go · https://chaoss.community/kb/metric-project-velocity/ · https://peps.python.org/pep-0792/ — Maintained 검사의 기준과 다른 잣대들
- «linguist-generated-rb» — https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/generated.rb · https://raw.githubusercontent.com/github-linguist/linguist/main/docs/overrides.md · https://git-scm.com/docs/gitattributes · https://git-scm.com/docs/git-check-attr · https://docs.gitlab.com/user/project/merge_requests/changes/ — 생성 파일 판정 규칙과 속성으로 덮는 법
- «coderabbit-which-files» — https://docs.coderabbit.ai/pr-reviews/which-files.md — 전부 걸러졌을 때의 동작
- «레포» — 이 레포의 추적 파일과 플러그인 설치본(주소 없음) — 항목마다 RC 번호가 붙고, 자리와 판정은 §5 의 확인 줄에 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 0138b17b#r1.1 · "고친다 — devbrew 전체 gh 호출" — gh 사용 기록을 끄는 범위가 사용자가 고른 「qg 가 부르는 호출」에서 「devbrew 가 부르는 호출」 전체로 넓어졌다. 사용자가 devbrew 전체로 넓힌 것은 codex 뿐이다.
- D1.2 · r1 · adopt · abf668a4#r1.1 · "고친다 — 기준 커밋 규칙만 믿는다" — 생성 파일을 설치한 레포가 적지 않아도 자동으로 빼면, 리뷰받는 변경이 스스로 붙인 표지나 이름으로 자기 코드를 리뷰에서 빼낼 수 있다. 문서가 적은 신뢰 원칙과 부딪친다.
- D1.3 · r1 · adopt · b73addba#r1.1 · "고친다 — 쓰는 모델 제공자는 제외" — 「코드를 제3자 서버로 보내는 것은 뺀다」는 기준에서 「제3자」가 누구인지 정해져 있지 않다. 그래서 같은 성질을 가진 둘이 다르게 처리된다. CodeRabbit · Greptile 은 이 이유로 빠졌고, codex 는 리뷰 입력을 OpenAI 로 보내는데도 「취함」이다.
- D1.4 · r1 · adopt · 30e53be6#r1.1 · "고친다 — 「만」을 두고 근거를 단다" — 목표 절의 하지 않을 것 목록이 사용자가 고른 「Claude Code 밖에서 도는 것」을 「Claude Code 밖에서만 도는 것」으로 좁혔다. 「만」 한 글자 때문에 Claude Code 안에서 불러 밖의 별도 프로그램으로 도는 도구(codex CLI 같은 것)가 빼는 기준에서 빠진다.
- D2.5 · r2 · adopt · abf668a4#r2.1 · "고친다 — 안내 글 명령에도 붙인다" — devbrew 의 gh 호출 가운데 일부는 스크립트가 아니라 모델이 안내 글을 읽고 사용자의 셸에서 직접 친다. 그래서 「devbrew 가 부르는 호출은 끈다」와 「사용자가 직접 쓰는 쪽은 끄는 법만 안내한다」 사이의 경계가 이 호출들에서는 정해져 있지 않다. 정할 것은 둘 중 하나다. 안내 글의 명령마다 끄는 설정을 붙이는 것, 아니면 이 호출들을 사용자가 직접 쓰는 쪽으로 보는 것.
- docreview 계수 — spec-distill-59ec298a/2026-12-07-qg-rethink-brief-context-74b1b135893495d5 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-07-qg-rethink-brief-context-74b1b135893495d5 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-07-qg-rethink-brief-context-74b1b135893495d5 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0

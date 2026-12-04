---
name: drop-compact-suggestions
type: design
created_at: 2026-12-03
next_phase: superpowers:writing-plans
---

# `/compact` 권유 걷어내기 — 설계

spec-distill 이 사용자에게 `/compact` 를 치라고 권하는 자리를 모두 없앤다. 넘김 게이트는 모두 「이어 가는 게이트」 하나의 꼴이 되고, 승인하면 같은 턴에 다음 단계를 부른다.

## Context / Why

- 사용자 원문(2026-12-03):
  - 「compact를 하자는 제안은 다빼자 오토 컴팩트 기능이 향상되었고 더 빠르게 잘 오토컴팩트 진행해줌」
  - spec 리뷰 → 지휘자 넘김: 「a」(같은 턴에 지휘자를 바로 부른다)
  - 만드는 방법: 「1」(압축 게이트를 정본에서 지우고 모든 넘김을 이어 가는 게이트로)
- 앞선 결정: `docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md` 가 「맥락이 바뀌는 넘김에만 `/compact`」 로 정했다(B1). 그때 남긴 압축 자리가 이번에 걷어낼 대상이다.
- 지금 `/compact` 를 권하는 자리(2026-12-03 실측, `git grep -n '/compact' -- plugins/spec-distill`):

  | 자리 | 파일 | 지금 |
  |---|---|---|
  | 컨텍스트 쌓기 → brainstorming (하나짜리 brief) | `skills/context-build/references/finishing.md` B-2 · B-3 | 압축 게이트 ① 「확정하고 /compact 후 brainstorming (권장)」 |
  | 의도 맞추기 끝, 둘째 질문(다른 다음 단계 제안)이 뜰 때 | `skills/intent-sync/SKILL.md` | 압축 게이트 ① 「/compact 후 다음 단계로 (권장)」 |
  | spec 리뷰 → 지휘자 (지휘 세션 없이 리뷰한 로드맵 에픽) | `skills/spec-review/SKILL.md` | 압축 게이트 ① 「`/compact` 후 다음 세션 줄」 |
  | 지휘자 스스로 | `references/conducting-manual.md` 「/compact.」 · `references/conducting-resume.md` 「/compact 시점」 | 맥락이 무거우면 `/compact` 를 권하고 이어 갈 줄을 준다 |
  | 로드맵 잡기, 나누지 않기로 한 일 | `skills/roadmap-draft/SKILL.md` | 「새 세션(`/compact` 또는 `/new` 뒤)에서 그 줄을 입력하라」 |
  | 이어 가는 게이트의 기타 칸 | `references/proceed-gate.md` · 세 skill | 「`/compact` 후」 를 적으면 두 줄을 보이고 턴을 끝낸다 |

- 넘김 게이트의 정본은 `plugins/spec-distill/references/proceed-gate.md` 다 — 「넘김 표」 의 `/compact` 칸이 「함」 이면 압축 게이트(선택지 넷), 「안 함」 이면 이어 가는 게이트(선택지 셋)다.

## Goals

1. spec-distill 의 어느 표면도 사용자에게 `/compact` 를 권하지 않는다 — 선택지 · 안내 줄 · 지휘자 권유 모두.
2. 넘김 게이트는 모두 이어 가는 게이트다. 승인 선택지를 고르면 고유 단계(확정 · 커밋 등)를 마친 뒤 같은 턴에 다음 skill 을 부른다.

   | 넘김 | 게이트 주인 | 바뀐 뒤 |
   |---|---|---|
   | 의도 맞추기 → 컨텍스트 쌓기 | `intent-sync` | 이어 가는 게이트 — 둘째 질문이 떠도 같다 (바뀜) |
   | 컨텍스트 쌓기 → brainstorming (하나짜리 brief) | `context-build` | 이어 가는 게이트 — 둘째 질문이 떠도 같다 (바뀜) |
   | 컨텍스트 쌓기 → 로드맵 잡기 (나눈 일) | `context-build` | 이어 가는 게이트 (그대로) |
   | 로드맵 잡기 → 지휘자 | — | 게이트 아님 (그대로) |
   | spec 리뷰 → 계획 (로드맵 에픽 아님 · 지휘 세션 없음) | `spec-review` | 이어 가는 게이트 (그대로) |
   | spec 리뷰 → 지휘자 (지휘 세션 없이 부른 로드맵 에픽) | `spec-review` | 이어 가는 게이트 — 같은 턴에 지휘자를 부른다 (바뀜, 사용자 결정 「a」) |

3. 지휘자는 맥락이 무거워도 `/compact` 를 권하지 않는다. 압축(자동이든 사용자가 쳤든) 뒤 걸음 1 부터 다시 읽는 규칙은 그대로다.

## Non-goals

- 「지휘자 아래 — 승인 질문 하나」(지휘 세션이 리뷰를 돌린 로드맵 에픽)는 바꾸지 않는다 — 이미 같은 턴에 이어 간다. 그 문단 안의 「압축(`/compact`)은 지휘 세션이 끊기 좋은 자리에서 따로 권한다」 한 구절만 지운다.
- 지휘자가 에픽마다 띄우는 담당자 세션의 시작 줄(`epic-handoff.md`)의 넘김 방식은 바꾸지 않는다.
- 압축 뒤에도 맞는 회복 규칙(「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」 · 「압축 뒤 다시 부른 경우」 · 「끊김 · 압축 뒤」)은 그대로 둔다 — 자동 압축 뒤에도 필요하다.
- intent-sync 의 「압축」(seed 를 줄이는 단계 — `references/compression.md`)은 맥락 압축과 다른 뜻이라 손대지 않는다.
- 다른 플러그인은 바꾸지 않는다 — `/compact` 권유는 spec-distill 에만 있다(2026-12-03 `git grep` 실측, `PreCompact` 훅 · 테스트 픽스처 제외).

## Anti-goals

- 승인 질문 없이 다음 단계로 넘어가는 것 — 게이트는 그대로 사람이 정하는 자리다.
- 「이어서」 를 골랐는데 다음 skill 을 부르지도, 줄을 보이지도 않고 끝나는 것(polite stop).
- 빈 맥락에서 시작하는 길을 아예 잃는 것 — 기타 칸 「`/new` 후」 는 남긴다.

## Constraints

- `/compact` 는 사용자만 칠 수 있다. 자동 압축은 Claude Code 가 맥락이 찰 때 스스로 한다 — 이 설계는 그것에 기댄다.
- 모델이 Skill 도구로 skill 을 불러도 진입 사전 검사(`!` 줄)가 돈다 — 실측: `docs/superpowers/plans/2026-10-09-skill-only-surface.md` 예비 M1. `epic-conductor` 도 `disable-model-invocation` 이 없다(2026-11-30 설계 Constraints).
- 받는 쪽 모양은 그대로다: `context-build` · `roadmap-draft` 는 인자의 `@경로` 를 스스로 풀고, `epic-conductor` 는 로드맵 경로를 인자로 받고, `brainstorming` · `writing-plans` 는 외부 skill 이라 운반 문장으로 지시를 받는다.
- 사람에게 쓰는 글 규칙(`shared/style/plain-language.md`) — 추천은 첫 자리 + 「(권장)」, 설명은 「얻음 · 내줌」.
- 호출 이름(slash 명령 · skill 이름)은 바뀌지 않는다 — minor 판 올림.
- 테스트는 `docs/testing.md` 를 따른다. 사라지는 동작을 지키던 확인은 지우지 않고 부재 확인으로 뒤집되 양성 짝을 함께 둔다.

## Approaches

| | 방법 | 얻음 | 내줌 |
|---|---|---|---|
| **1 (사용자가 고름)** | 압축 게이트 꼴을 정본에서 지우고 모든 넘김을 이어 가는 게이트로. 둘째 질문을 이어 가는 게이트로 옮긴다 | 꼴이 하나로 준다 · 쓰이지 않는 꼴과 그 락이 남지 않는다 | 정본 · 세 skill · 테스트를 고루 고친다 |
| 2 | 압축 게이트 꼴은 정본에 두고 넘김 표의 「함」 만 전부 「안 함」 으로 | 고칠 곳이 적다 | 쓰이지 않는 꼴과 그것을 지키는 락이 남아 다음 독자가 언제 쓰는지 헷갈린다 |
| 3 | 선택지 넷을 두고 ① 만 「이어서」 로, ② `/new` 는 보이는 선택지로 남긴다 | 새 세션 길이 눈에 보인다 | 11-30 에 이어 가는 게이트에서 `/new` 를 기타 칸으로 내린 결정과 갈라지고 선택지가 하나 는다 |

## 설계

### 1. 정본 (`references/proceed-gate.md`)

- **넘김 표** — `/compact` 칸을 지운다. 칸은 넘김 · 게이트 주인 · 게이트 꼴이다. 게이트 꼴 칸의 값만 Goals 2 표대로 바꾸고, 넘김 칸과 꼴 칸의 풀이(「superpowers 가 없을 때의 끝 질문 포함」 · 「로드맵 잡기의 머지 뒤 끝 줄이 정한다」)는 그대로 둔다.
- **사라지는 꼴을 전제한 문장은 찾아서 바꾼다** — 선택지 넷 꼴과 그 번호(①–④)를 전제한 문장은 아래 각 절이 이름으로 든 것만이 아니다. 계획은 spec-distill 의 제품 파일 전체(CHANGELOG · tests 제외)와 spec-distill 이 링크로 싣는 공용 파일(`shared/docreview/references/*.md` — 링크라 경로 검색이 건너뛸 수 있으니 `git ls-files` 로 목록을 잡는다)을 `①` · `②` · `③` · `④` · `넷 대신` · `네 선택지` · `네 옵션` · `옵션 넷` · `선택지 넷` · `압축 게이트` · `cross-compact` 로 찾아, 걸린 문장마다 지운 꼴을 가리키면 이어 가는 게이트의 선택지 이름(「이어서」 · 「수정 필요」 · 「멈춤」 · 기타 칸 「`/new` 후」)으로 바꾸거나 지운다. 다른 뜻의 번호(예: 로드맵 걸음 번호 · 표의 일련번호)는 그대로 둔다. 2026-12-03 리뷰가 찾은 예: 정본 「지휘자 아래」 의 「선택지는 넷 대신 셋이고」 · 「그 skill 의 ①/② 고유 단계」, `## 다음 세션 명령` 의 「①/② 가 노출하는 명령의 공통 규칙이다」 · 「①·② 서술은 첫 줄과 그 블록을 가리킨다」, Step B 공통 규칙의 「선택지 넷의 설명은 위 표의 얻음 · 내줌 꼴이다」(`test_plain_gate_templates.sh` 가 이 글자를 문다), `conducting-step-3.md` 의 「네 선택지 대신 승인 질문 하나」, spec-review 「지휘 세션이 돌린 리뷰면」 문단의 「넷 대신」 · 「압축을 위한 두 갈래(①/②)가 없다」 · 「①/② 의 것이다」, intent-sync 「다른 다음 단계」 문단의 「다음 세션 줄을 노출한다」(이제는 같은 턴에 부른다), `skills/reviewing-brief/SKILL.md` 의 「승인 게이트 2단계(진행 옵션 넷)」(Files to Modify 표의 행 밖이라도 이 규칙으로 고친다).
- **압축 게이트 꼴을 지운다** — 「Step B」 의 선택지 넷 표와 그 꼴에만 걸린 문장을 지운다. Step B 의 공통 규칙(게이트 앞 글 · degrade 를 감추지 않을 의무 · 질문 본문 규칙 · 머리글 「다음 단계」)은 남겨 이어 가는 게이트와 「지휘자 아래 — 승인 질문 하나」 가 함께 쓴다.
- **이어 가는 게이트가 Step B 의 기본 꼴이 된다** — 선택지 셋: 「이어서 <다음 단계> (권장)」 · 「수정 필요」 · 「멈춤」. 지우는 표의 ③ · ④ 행이 들고 있던 동작 정의를 이어 가는 게이트 문단으로 옮긴다 — 「수정 필요」 는 후속 질문으로 갈라지고, 「멈춤」 은 상태를 보존하고 끝낸다. 그 뒤 ③ · ④ 를 가리키던 문장(「「수정 필요」는 ③ 과, 「멈춤」은 ④ 와 같게 간다」 등)은 그 정의를 이름으로 가리킨다. 완료 동작 · 실패 갈래 · 고유 단계 예외 규칙은 지금 문단 그대로다.
- **「이어서」 의 내줌 문구** — 「맥락이 무거우면 다음 단계 중간에 자동 압축이 끼어들 수 있다」 를 「다음 단계가 문서보다 이 대화에 기대 돌 수 있다」 로 바꾼다(설계자 판단 — 자동 압축을 손해로 적은 문구가 이번 근거와 맞지 않는다. 남는 실제 손해는 문서 자족성을 시험받지 않는다는 것이다). 세 skill 의 같은 문구도 함께 바꾼다.
- **둘째 질문을 이어 가는 게이트로 옮긴다** — 지금 「이 꼴에는 둘째 질문이 없다」 를 지운다. 둘째 질문이 뜨면 첫 선택지 이름은 단계를 가리키지 않는다: 「이어서 다음 단계로 (권장)」 (얻음: 이 대화의 맥락을 안고 고른 다음 단계를 같은 턴에 시작한다 · 내줌: 다음 단계가 문서보다 이 대화에 기대 돌 수 있다). 두 질문이 한 호출에 나가므로 이름이 둘째 답에 기대지 않는다. 이어서를 고르면 둘째 질문에서 고른 단계의 줄을 같은 턴에 따른다 — slash 줄이면 Skill 도구로, 평문 줄이면 `@` 파일을 읽고 그 skill 을 부른 뒤 운반 문장을 따른다(지금 이어 가는 게이트 ① 의 부르는 법 그대로). 지휘자 아래 승인 질문의 둘째 질문 규칙(병렬 질문뿐)은 그대로다.
- **기타 칸** — 「`/compact` 후」 갈래를 지운다. 「`/new` 후」(같은 뜻의 말 포함)는 남는다 — 고유 단계를 마친 뒤 `/new` 와 다음 세션 줄 두 줄 · 따로 입력 안내 · 위치를 보이고 턴을 끝낸다. 「여기서 계속」 은 「이어서」 로 읽는다. 사용자가 기타 칸에 맥락 압축을 뜻하는 말을 적으면 「`/new` 후」 와 같이 다루지 않는다 — 불분명한 말로 보고 다시 묻는다(설계자 판단 — 맥락 압축은 사용자가 언제든 직접 칠 수 있어 게이트가 줄을 만들어 줄 일이 아니다). 이 문장은 슬래시 명령 글자를 쓰지 않는다 — AC1 의 부재 확인에 예외를 두지 않으려는 것이다.
- **압축 게이트 쪽 「기타 칸 — 여기서 계속」 문단** — 압축 게이트가 없어지므로 지운다. 그 문단의 부르는 법은 이미 이어 가는 게이트 문단에 옮겨져 있다.
- **`## 다음 세션 명령`** — 첫 줄은 기타 칸 「`/new` 후」 의 `/new` 하나뿐이다. 규칙 1 의 `/compact` 뒤 텍스트 설명을 지우고 `/new` 뒤 텍스트가 세션 이름이 된다는 설명만 남긴다. 나머지 규칙(읽힐 경로 목록 · 줄의 모양 · 한도 표 · 치환 · Step A · 위치 공시)은 그대로다 — 이어 가는 게이트에서 그 줄은 같은 턴에 따를 지시이자 부르지 못할 때 보일 줄이다.
- **가드** — 가드 1(polite stop)의 금지는 그대로이되, 「approve(①/②) 를 고른 뒤 …」 · 「①/② 의 완료 동작은 … 두 줄 명령과 위치를 노출하고 턴을 끝내는 것이다」 처럼 지워지는 ①/② 를 전제로 한 문장을 이어 가는 게이트의 「이어서」(완료 = 고유 단계 뒤 같은 턴에 다음 skill 을 부른다)와 기타 칸 「`/new` 후」(완료 = 두 줄과 위치를 노출하고 턴을 끝낸다)로 다시 쓴다. 가드 2 는 이름을 「명령 노출 뒤 조기 진행 금지」 로 바꾸고 기타 칸 「`/new` 후」 하나에만 선다고 적는다(설계자 판단 — 「cross-compact」 이름은 지운 동작을 가리킨다). 앵커 번호(AC19)는 그대로 둔다.
- **「지휘자 아래 — 승인 질문 하나」** — 「압축(`/compact`)은 지휘 세션이 끊기 좋은 자리에서 따로 권한다」 구절만 지운다. 「압축 게이트인 넘김의 질문은 넷 그대로다」 문장도 지운다.
- **재결정 규약(P23)** — 「이 규약은 **네 옵션 전부와** 게이트를 지나지 않는 예외 경로에도 적용된다」 를 「게이트의 모든 선택지와 …」 로 바꾼다. 「핸드오프하는 두 옵션」 도 「넘기는 선택지」 로 바꾼다.
- **「검증」 절의 앵커 목록** — 지워지는 앵커(spec-review 옵션 표 ①·② 행 · context-build `#### B-3` ①·② · intent-sync 「호출 모양」 옵션 표 ①·② 행 · 「Step B 표의 ① 행」)를 빼고, 남는 앵커(세 skill 의 「다음 세션 줄」 블록 · 이어 가는 게이트 문단 · 기타 칸 「`/new` 후」 문장 · 가드 2 본문)로 다시 적는다. 코퍼스 경계 논리(이 파일은 스캔 대상이 아니다)는 그대로다. 실제 앵커 이름은 `test_proceed_gate_adopters.sh` 와 맞춘다.

### 2. 의도 맞추기 끝 (`skills/intent-sync/SKILL.md`)

- 「둘째 질문이 뜨면 — 압축 게이트(선택지 넷)」 절과 그 표 · 노출 모양 블록을 지운다. 둘째 질문이 떠도 이어 가는 게이트다 — 첫 선택지 이름만 「이어서 다음 단계로 (권장)」 으로 바뀐다.
- 「다른 다음 단계(둘째 질문)」 문단의 ①/② 이름 문장을 위 이름으로 바꾼다. 원자료 펜스 · 운반 문장 · 게이트 앞 글 규칙은 그대로다 — 이어서를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계를 부른다.
- 「다음 세션 줄 — ①/② 공통」 표지 줄은 표지 이름을 유지한다(앵커 — `## 다음 세션 명령` 마지막 문단과 채택자 락이 이 표지를 찾는다). 이름 안의 ①/② 가 낡은 말이 되는지는 계획이 락과 함께 정한다.
- 「handoff 직전 커밋」 · 두 가드 절에서 「압축 게이트의 ①/②」 · 「`/compact` 후」 를 지우고 「이어서」 와 기타 칸 「`/new` 후」 만 남긴다.
- **지우는 표의 ③ · ④ 행** — ③ 행이 들고 있던 동작(수정 · `check-intent` · 다음 라운드 전에 원장 열기(`ledger-open`)를 다시 돈다)을 이어 가는 게이트의 「수정 필요」 서술로 옮긴다. 「갈래는 아래 표 ③ 과 같다」 처럼 번호를 가리키는 문장은 「수정 필요」 · 「멈춤」 이름으로 바꾼다.

### 3. 컨텍스트 쌓기 끝 (`skills/context-build/references/finishing.md` · `state-file.md` · `templates/interview-brief-template.md`)

- **하나짜리 brief → brainstorming** — B-2 호출이 선택지 셋이 된다: 「확정하고 이어서 brainstorming (권장)」(얻음: 확정을 커밋하고 이 대화의 맥락을 안고 brainstorming 을 같은 턴에 시작한다 · 내줌: brainstorming 이 brief 보다 이 대화에 기대 돌 수 있다) · 「확정 목록 수정」 · 「brief만 종료」. B-2 이름 표는 두 행이 된다 — 둘째 질문 없음: 「확정하고 이어서 brainstorming (권장)」 / 있음: 「확정하고 이어서 다음 단계로 (권장)」.
- **B-3 ①** — 확정 반영 → brief 재저장 → `check_brief.py gate` 재실행 → 커밋 펜스(`context-commit`) → 같은 턴에 brief 줄(또는 「다른 다음 단계의 줄」)을 따른다: brief 를 이 세션에서 읽고 `superpowers:brainstorming`(또는 고른 skill)을 부른 뒤 운반 문장의 지시(`brief-handoff.md` 의 절을 읽고 따른다)를 따른다. 커밋 펜스가 커밋하지 않았어도 멈추지 않는다 — 게이트 뒤 글에 «미커밋 — <사유>» 와 손으로 커밋할 파일 목록을 적은 채 부른다(설계자 판단 — brainstorming 은 작업 트리의 brief 파일만 있으면 시작하고, 지금 ①/② 도 커밋 결과와 상관없이 줄을 보인다. 정본의 「다음 skill 이 고유 단계의 결과 없이도 시작할 수 있는 넘김은 그 skill 이 이름으로 밝힌다」 에 따라 이 예외를 B-3 에 적는다). Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다.
- **B-3 ②(/new) 를 지운다** — 기타 칸 「`/new` 후」 갈래 하나로 옮긴다: 확정 반영 · 커밋 펜스를 돈 뒤 `/new` 와 다음 세션 줄 두 줄을 보이고 턴을 끝낸다.
- **나눈 일** — 지금 그대로. 「나눈 일 — 기타 칸」 과 「로드맵 잡기 줄 — 나눈 일」 에서 「/compact 후」 를 지운다.
- **B-1(superpowers 없음)** — 그대로. 하나짜리 일의 끝 안내 「설치한 뒤 새 세션에서 아래 줄로 잇는다」 는 권유가 아니라 그대로 둔다.
- **B-4** — AP2 문장을 새 꼴에 맞춘다(「이어서」 의 완료는 같은 턴에 다음 skill 을 부르는 것). cross-compact 가드는 기타 칸 「`/new` 후」 에만 선다고 적는다.
- **B-0 · 「끝내기 커밋」 · `state-file.md` · 템플릿의 「①/②」** — 확정이 일어나는 선택지 이름(「확정하고 이어서 …」 · 기타 칸 「`/new` 후」)으로 바꾼다.
- **③ · ④ 를 가리키는 문장** — 「③ 확정 목록 수정」 · 「④ brief만 종료」 · 「나눈 일 ② · ③: 위 ③ · ④ 그대로」 · 「「brief 만 종료」는 ④ 를 따른다」 처럼 번호로 가리키는 자리를 선택지 이름(「확정 목록 수정」 · 「brief만 종료」)으로 바꾼다. 동작은 그대로다.

### 4. spec 리뷰 승인 (`skills/spec-review/SKILL.md`)

- **지휘 세션 없이 부른 로드맵 에픽** — 압축 게이트 표(옵션 넷)를 지우고 이어 가는 게이트로: 「승인 — 이어서 지휘자 (권장)」(얻음: 이 대화의 맥락을 안고 지휘자를 같은 턴에 시작한다 · 내줌: 지휘자가 문서보다 이 대화에 기대 돌 수 있다) · 「수정 필요」 · 「멈춤」. 승인이면 `### 미커밋 확인` → `### 커밋 — 이어 가는 게이트의 승인` 펜스 → 판결이 `CLEAN` · `COMMITTED` 면 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<roadmap 절대경로>` 인자로 부른다. `REFUSED` · 판결 없음 · 부르기 실패면 부르지 않고 사유 한 줄 · 지휘자 줄 · 손으로 커밋할 설계문서 경로(커밋하지 못했을 때) · 위치를 보이고 턴을 끝낸다(지휘자는 git 에서 상태를 다시 계산하므로 커밋되지 않은 설계문서를 보지 못한다). writing-plans 줄은 지금처럼 「계획 agent 의 입력(지휘자가 넘긴다 …)」 머리 아래 보인 뒤 지휘자를 부른다 — 지휘자가 그 줄을 계획 agent 에게 넘기는 지금 규칙을 바꾸지 않는다.
- **로드맵 에픽 아님** — 지금 그대로. 내줌 문구만 바꾸고 기타 칸 「`/compact` 후」 를 지운다.
- **「①/② 의 정지 요건」 불릿** — 기타 칸 「`/new` 후」 로 두 줄을 노출한 자리에만 선다고 적는다. 「`### 미커밋 확인`」 의 「압축 게이트에서는 진행을 막지 않는다」 를 지운다.
- **지우는 표의 ③ · ④ 행과 번호 가리킴** — ③ 행의 동작(수정 · `check-intent` · 다음 라운드 전에 원장 열기(`ledger-open`)를 다시 돈다 — 끝맺음 펜스가 표지를 풀었다)과 로드맵 에픽의 후속 질문(「지적대로 고치기」 · 「이 에픽 다시 설계」 · 「로드맵 다시 잡기」 · 「직접 편집」)을 「수정 필요」 서술로 옮긴다. 「③ 의 갈래와 로드맵 에픽」 머리, 「「수정 필요」 는 아래 ③ 의 후속 갈래 그대로, 「멈춤」 은 ④ 다」, 「③ 이면 수정 · …」 처럼 번호를 가리키는 자리를 「수정 필요」 · 「멈춤」 이름으로 바꾼다. 같은 번호를 가리키는 바깥 자리도 함께 바꾼다: `references/redecompose.md`(「spec-review 게이트 ③」) · `references/epic-handoff.md`(「게이트 ③ 에서」) · `README.md`(「게이트 ③」) · `scripts/spec_review_bundle.py` 가 사용자에게 내는 글(「③ 수정 필요를 고르고」 → 「「수정 필요」를 고르고」). 이 글자를 무는 테스트(예: `test_decompose_surface.sh` · `test_entry_guidance.sh`)는 계획이 `③` 으로 찾아 함께 고친다.

### 5. 지휘자 (`references/conducting-manual.md` · `references/conducting-resume.md` · 이 둘을 가리키는 차례)

- `conducting-manual.md` 의 「**/compact.**」 문단을 지운다. 같은 파일 걸음 3 의 두 구절도 함께 고친다:
  - 「그리고 같은 턴에 계획 agent 를 보낸다 — 압축은 아래 **/compact.** 의 판단이고, 끊김 · 압축 뒤에는 …」 → 「그리고 같은 턴에 계획 agent 를 보낸다 — 끊김 · 압축 뒤에는 …」 (사라진 문단을 가리키는 구절만 뺀다. 압축 뒤 회복 문장은 남긴다).
  - 「… 다음 에픽의 설계로 간다 — 맥락이 무거우면 그 전에 압축을 권한다.」 → 「… 다음 에픽의 설계로 간다.」
- `conducting-resume.md` 는 「### /compact 시점」 절 하나뿐이라 파일째 지운다. 그 파일을 가리키는 자리를 함께 고친다(2026-12-03 `git grep conducting-resume` 실측):
  - `conducting.md` 「걸음에 달리지 않은 지시서」 의 첫 줄(맥락이 무거울 때 — `conducting-resume.md`)을 지운다.
  - `conducting-step-3.md` 의 「압축은 `<SD>/references/conducting-resume.md` 의 판단이다.」 문장을 지운다.
  - `conducting-step-3.md` 의 「보낸 뒤는 끊기 좋은 자리다 — 맥락이 무거우면 `<SD>/references/conducting-resume.md` 대로 압축을 권하고, 아니면 같은 턴에 다음 에픽의 설계로 간다.」 를 「보낸 뒤 같은 턴에 다음 에픽의 설계로 간다.」 로 바꾼다.
  - `README.md` 의 지시서 목록에서 「끊고 잇기(`conducting-resume.md`)」 를 지운다. CHANGELOG 의 옛 항목은 이력이라 그대로 둔다.
  - 테스트: `tests/conducting_corpus.sh` 의 `cd_resume_file` · `tests/test_conducting_loop.sh` 의 「/compact 시점」 확인 · `tests/test_conductor_toc.py` 가 실제 차례를 읽는 확인(합성 픽스처의 문자열은 파서 시험이라 그대로 둘 수 있다 — 계획이 가른다) · `tests/test_plain_gate_templates.sh` 와 `tests/test_repo_literals.sh` 의 대상 파일 목록. 파일을 지우는 과제에서 이 다섯과 `# guards:` 글롭 커버리지 락을 함께 돌린다 — 지운 파일을 목록에 쥔 락이 조용히 RED 가 되거나 공허해지는 것을 그 과제 안에서 본다.
- `conducting-step-3.md` 의 「사용자에게 다른 세션을 열라는 줄을 주지 않는다 — 같은 세션의 `/compact` 뒤 이어 갈 줄만 준다.」 를 「사용자에게 다른 세션을 열라는 줄을 주지 않는다.」 로 줄인다.
- `conducting-step-3.md` · `conducting-manual.md` 의 「「수정 필요」 는 spec-review 의 ③ 갈래로 가고」 를 「「수정 필요」 는 spec-review 의 「수정 필요」 갈래로 가고」 로 바꾼다.
- 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」(`conducting.md`) · 「압축 뒤 다시 부른 경우」 · 「끊김 · 압축 뒤」(`conducting-step-3.md`)는 그대로다.

### 6. 로드맵 잡기 (`skills/roadmap-draft/SKILL.md`)

- 나누지 않은 일의 끝: 「새 세션(`/compact` 또는 `/new` 뒤)에서 그 줄을 입력하라고 알리고 턴을 끝낸다」 를 「그 줄을 입력하라고 알리고 턴을 끝낸다」 로 바꾼다. 같은 턴에 brainstorming 을 부르지 않는 규칙은 그대로다(나누지 않기로 한 취소 갈래라 사용자가 다시 정하는 자리다). 「새 세션 · `/new`」 안내까지 지우는 것은 사용자 결정이다(결정 기록 D2.1 — 리뷰 2라운드에서 「/new 안내는 남김」 대신 「/new 안내도 지움」 을 골랐고, 4라운드 D4.9 에서 「/new 까지 지움 유지」 로 다시 확인했다. D3.8 · D4.10 은 반영 확인 기록을 닫으려고 같은 결정을 다시 적은 줄이라 결정 내용을 바꾸지 않는다).

### 7. 권유가 아닌 `/compact` 언급 (설계자 판단 — 부재 확인을 깨끗이 하려고)

- `references/brief-handoff.md` 두 곳 · `references/epic-handoff.md` 두 곳의 「/compact 요약에 기대지 말고」 → 「압축 요약에 기대지 말고」. 자동 압축에도 맞는 말이다.
- `references/docreview-profiles/design-doc.md` 의 `handoff_incomplete` — 「`/compact` 뒤 이 문서만 읽고」 → 「압축 뒤 이 문서만 읽고」. 뜻은 같다(리뷰어 기준을 약하게 하지 않는다).

### 8. 판 · 기록

- spec-distill `plugin.json` 판을 머지 시점 기본 브랜치의 판에서 minor 로 올린다(설계를 쓸 때 12.1.1 → 12.2.0).
- CHANGELOG:
  - `Changed` — 넘김 게이트가 모두 이어 가는 게이트다. 재결정 기록 세 칸 — 원래: 맥락이 바뀌는 넘김에만 `/compact`(2026-11-30, B1) · 재결정: 어느 넘김도 `/compact` 를 권하지 않는다 · 근거: 위 사용자 원문.
  - `Removed` — 압축 게이트(선택지 넷)의 `/compact` · `/new` 선택지 · 기타 칸 「`/compact` 후」 · 지휘자의 `/compact` 권유. 사용자가 명시 결정한 재건이라 deprecation 창을 두지 않는다(CLAUDE.md 메타데이터 절) — 승인 기록을 함께 적는다. 빈 맥락 길은 기타 칸 「`/new` 후」 로 남는다.
- README 흐름 그림의 게이트 줄 셋(의도 맞추기 · Step B · spec 리뷰)과 AP2 요약을 새 꼴에 맞춘다.

## 있는 것 검토

| 후보 | 어디 | 맞음 판정 | 쓰나 |
|---|---|---|---|
| 이어 가는 게이트 | `proceed-gate.md` | Goals 2 의 동작(승인 → 같은 턴에 다음 skill)을 이미 정의한다 | 씀 — 유일한 꼴로 올린다 |
| `### 커밋 — 이어 가는 게이트의 승인` 펜스 | `spec-review/SKILL.md` | 설계문서 하나를 경로 지정 커밋하고 판결 줄을 낸다 | 씀 — 지휘자 넘김에도 쓴다 |
| `context-commit` 펜스 | `finishing.md` | 하나짜리 brief 의 ① 이 이미 돈다 | 씀 — 그대로 |
| Claude Code 자동 압축 | 플랫폼 기본 | 맥락이 차도 세션이 죽지 않는다 | 씀 — 기댄다 |
| 지휘자의 걸음 1 다시 읽기 규칙 | `conducting.md` | 압축 뒤 회복을 이미 다룬다 | 씀 — 그대로 |

바깥 후보는 찾지 않았다 — 게이트는 이 플러그인 고유의 표면이다.

## 상류 · 하류 연계

- **받는 곳** — 사용자의 게이트 답(「이어서 …」 · 「수정 필요」 · 「멈춤」 · 기타 칸).
- **넘기는 곳** — 같은 턴의 다음 skill: `spec-distill:context-build` · `superpowers:brainstorming`(또는 둘째 질문에서 고른 skill) · `spec-distill:roadmap-draft` · `superpowers:writing-plans` · `spec-distill:epic-conductor`.
- **되돌아오는 길** — 부르기 실패 · 커밋 실패면 다음 세션 줄과 위치를 보이고 턴을 끝낸다. 사용자는 그 줄을 이 세션이나 새 세션에서 친다. 하류에서 확정이 틀렸음이 드러나면 재결정 규약(P23) 그대로.
- **같은 상태를 읽는 표면** — 지휘자는 git · 기계 상태에서 에픽 단계를 다시 계산한다(spec 리뷰가 같은 턴에 불러도 그 계산은 같다). `roadmap-status` 는 읽기만 해서 영향이 없다.
- **이음매 담당** — 정본 `proceed-gate.md` 가 꼴을 정하고, 세 채택자(`intent-sync` · `context-build` · `spec-review`)가 자기 어휘로 채운다. 표 ↔ 게이트 일치는 `tests/test_proceed_gate_adopters.sh` 가 잰다.

## Acceptance Criteria

- **AC1** — `git grep -n '/compact' -- plugins/spec-distill ':!plugins/spec-distill/CHANGELOG.md' ':!plugins/spec-distill/tests'` 가 0건이다.
- **AC2** — 정본 넘김 표에 `/compact` 칸이 없고, 게이트 꼴 칸의 값은 「이어 가는 게이트」 와 「게이트 아님」 뿐이다. 정본에 압축 게이트(선택지 넷) 꼴이 없다.
- **AC3** — 정본이 이어 가는 게이트의 둘째 질문을 허용하고, 그때의 첫 선택지 이름이 「이어서 다음 단계로 (권장)」 이다.
- **AC4** — 의도 맞추기 끝: 둘째 질문이 떠도 선택지 셋이고, 이어서를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계(기본 `spec-distill:context-build`)를 부른다.
- **AC5** — 컨텍스트 쌓기 하나짜리 brief: B-2 선택지가 「확정하고 이어서 brainstorming (권장)」 · 「확정 목록 수정」 · 「brief만 종료」 셋이고(둘째 질문 있음이면 첫 이름이 「확정하고 이어서 다음 단계로 (권장)」), 이어서를 고르면 커밋 펜스 뒤 같은 턴에 brainstorming(또는 고른 skill)을 부른다. 커밋하지 못해도 «미커밋» 을 적고 부른다.
- **AC6** — spec 리뷰, 지휘 세션 없이 부른 로드맵 에픽: 선택지가 「승인 — 이어서 지휘자 (권장)」 · 「수정 필요」 · 「멈춤」 셋이고, 승인이면 미커밋 확인 → 커밋 펜스 → `CLEAN`/`COMMITTED` 면 같은 턴에 `spec-distill:epic-conductor <roadmap 절대경로>` 를 부른다. `REFUSED` 면 부르지 않고 지휘자 줄 · 손 커밋 경로 · 위치를 보인다.
- **AC7** — 지휘자 절차(`conducting*.md`)에 `/compact` 를 권하는 문장이 없고, 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」 는 남아 있다.
- **AC8** — 기타 칸 「`/new` 후」 는 세 채택자 모두에서 두 줄 노출 + 턴 종료로 남고, 가드 2 가 그 자리에 선다.
- **AC9** — 세 채택자의 「이어서」 내줌 문구에 「자동 압축」 이 없다.
- **AC10** — 로드맵 잡기 나누지 않은 일의 끝 안내에 `/compact` · `/new` 가 없다.
- **AC11** — spec-distill 판이 minor 로 올랐고 CHANGELOG 에 Changed(재결정 세 칸) · Removed(승인 기록 포함)가 있다. README 흐름 그림에 `/compact` 가 없다.
- **AC12** — spec-distill 테스트 스위트가 통과한다.

## Files to Modify

| 파일 | 바꾸는 것 |
|---|---|
| `plugins/spec-distill/references/proceed-gate.md` | 설계 1 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md` | 설계 2 |
| `plugins/spec-distill/skills/context-build/references/finishing.md` | 설계 3 |
| `plugins/spec-distill/skills/context-build/references/state-file.md` | 설계 3 의 「①/②」 이름 |
| `plugins/spec-distill/templates/interview-brief-template.md` | 설계 3 의 「①/②」 이름 |
| `plugins/spec-distill/skills/spec-review/SKILL.md` | 설계 4 |
| `plugins/spec-distill/references/conducting-manual.md` | 설계 5 |
| `plugins/spec-distill/references/conducting-resume.md` | 설계 5 — 파일 삭제 |
| `plugins/spec-distill/references/conducting.md` · `references/conducting-step-3.md` | 설계 5 — 가리킴 · 권유 문장 |
| `plugins/spec-distill/references/redecompose.md` · `scripts/spec_review_bundle.py` | 설계 4 — 「게이트 ③」 · 「③ 수정 필요」 를 이름으로 |
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 설계 6 |
| `plugins/spec-distill/references/brief-handoff.md` · `references/epic-handoff.md` · `references/docreview-profiles/design-doc.md` | 설계 7 |
| `plugins/spec-distill/README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json` | 설계 8 |
| `plugins/spec-distill/skills/reviewing-brief/SKILL.md` | 설계 1 의 찾아 바꾸기 — 「승인 게이트 2단계(진행 옵션 넷)」 |
| `shared/docreview/references/reviewing-document.md` | 설계 1 의 찾아 바꾸기 — 「2단계(네 옵션)」. spec-distill 이 링크로 싣는 공용 파일이다 — 계획이 `git ls-files -s` 로 이 파일을 싣는 다른 플러그인이 있는지 재고, 있으면 그 플러그인의 판도 올린다 |
| `shared/tests/fixtures/ask-sites.tsv` | 지운 질문 자리(정본 Step B 표 · spec-review 「2단계의 옵션 넷」 · 「③ 의 갈래와 로드맵 에픽」 · 「③ 을 고르면 후속 질문 하나로」 · intent-sync 「게이트의 네 옵션」 · finishing 「①② 이름」)의 앵커를 남는 이어 가는 게이트 문장으로 옮기고 설명 수를 4 에서 3 으로 바꾼다. 옮길 자리가 없어 행을 지우면 docs/testing.md 의 지우기 표 승인을 받는다 |
| `shared/tests/test_docreview_advice_procedure.sh` | 순서 확인이 찾는 「승인 게이트 **2단계**의 옵션 넷」 줄을 남는 2단계 질문 문장으로 바꾼다 |
| `plugins/spec-distill/tests/*` | 아래 「테스트할 자리」 — 지금 `/compact` · 압축 게이트 · `cross-compact` · `conducting-resume` 를 무는 확인을 새 동작으로 고치거나 부재 확인 + 양성 짝으로 뒤집는다. 2026-12-03 실측 18개 파일(`git grep -l -E '/compact|압축 게이트|cross-compact|conducting-resume' -- plugins/spec-distill/tests`). 압축 게이트의 「①/②」 이름만 무는 파일이 더 있을 수 있어 계획이 `①/②` 로도 찾는다. 「테스트할 자리」 표에 없는 파일(`test_conductor_ledger.py` · `test_roadmap_approval.py` · `test_brief_review_entry.sh` · `test_seed_grammar_crosscheck.py` · `test_epic_handoff.sh` · `test_handoff_conversation_reference.sh` 등)도 같은 기준으로 고친다 — 테스트 데이터 안의 옛 라벨 글자(예: 원장의 승인 줄 예시)는 동작을 무는 것이 아니면 그대로 둘 수 있다 |

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 플러그인 전체 글 | `/compact` 가 spec-distill 의 모델이 읽는 글에 없다(AC1). 양성 짝: 정본에 「이어서 다음 단계로 (권장)」 가 있다 | 권유가 다시 들어오는 것을 잡는다 · 「압축하라」 처럼 슬래시 없이 권하는 말은 못 잡는다 | `tests/test_stale_terms.sh` (부재 목록에 더한다) |
| 정본 넘김 표 ↔ 채택자 게이트 | 표의 꼴 칸이 「이어 가는 게이트」 · 「게이트 아님」 뿐이고, 각 채택자 표면의 첫 선택지가 「이어서 …(권장)」 다(AC2) | 표와 skill 이 갈라지는 것을 잡는다 · skill 이 실제로 같은 턴에 부르는지는 못 잡는다 | `tests/test_proceed_gate_adopters.sh` (압축 게이트 갈래를 지우고 고친다. 역방향 이름 대조 — 「이어서 … (권장)」 이름이 표 행의 다음 단계로 시작해야 한다 — 에서 둘째 질문용 일반 이름 「다음 단계로」 하나만 뺀다. 짝 확인: 「다음 단계로」 가 둘째 질문 문단 안에서만 쓰인다) |
| 의도 맞추기 게이트 | 둘째 질문 갈래가 이어 가는 꼴이고 「이어서 다음 단계로 (권장)」 이름을 쓴다(AC3 · AC4) | 옛 압축 꼴이 남는 것을 잡는다 · 모델의 실제 부르기는 못 잡는다 | `tests/test_seed_at_path_handoff.sh` · `tests/test_request_framing_open.sh` |
| 컨텍스트 쌓기 B-2 · B-3 | B-2 선택지 셋과 이름 표 두 행 · B-3 ① 이 커밋 뒤 같은 턴에 부른다 · 미커밋이어도 부른다(AC5) | 라벨 · 걸음 문장의 회귀를 잡는다 · 미커밋 예외가 모델에게 지켜지는지는 못 잡는다 | `tests/test_end_gates.sh` · `tests/test_conducting_interview_stage.sh` |
| spec 리뷰 로드맵 에픽 갈래 | 승인 → 미커밋 확인 → 커밋 펜스 → `epic-conductor` 를 같은 턴에 부른다 · `REFUSED` 면 부르지 않는다(AC6) | 순서 문장의 회귀를 잡는다 · 커밋 펜스 동작 자체는 기존 `test_spec_review_commit_fence.sh` 가 지킨다 | `tests/test_review_handoff_order.sh` |
| 지휘자 절차 | `/compact` 권유 문장이 없고(부재) 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」 가 있다(양성 짝, AC7) | 권유가 돌아오는 것과 회복 규칙을 같이 지우는 것을 잡는다 | `tests/test_conducting_loop.sh` · `tests/test_conducting_reference.sh` |
| 기타 칸 「`/new` 후」 | 세 채택자에 두 줄 노출 + 턴 종료 문장이 남는다(AC8) | 빈 맥락 길을 잃는 것을 잡는다 | `tests/test_next_session_command.sh` |
| 판 · CHANGELOG | 해당 없음 — 기존 레포 락(판 올림 · CHANGELOG 연속)이 지킨다 | — | — |

사라지는 동작을 무는 확인은 지우지 않고 부재 확인으로 뒤집고 양성 짝을 둔다 — 지워지는 테스트가 없으면 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표는 필요 없다. 계획 중 지울 확인이 생기면 그 절대로 표를 만들어 승인받는다.

평가 케이스: `plugins/spec-distill/tests/evals` 의 케이스(roadmap-status 둘)는 이 변경의 파일을 지키지 않는다 — 돌리지 않는다.

## Verification Plan

1. 위 AC1 의 `git grep` 이 0건.
2. spec-distill 테스트 스위트 전체 실행 — 머지 전 대조 한 번(구현 과제마다는 고친 테스트 파일만). 공용 테스트 `shared/tests/test_ask_recommendation.sh` · `shared/tests/test_docreview_advice_procedure.sh` 도 함께 돌린다 — 이 설계가 지우는 질문 자리와 문장을 쥐고 있다.
3. 부재 확인마다 망가뜨려 보기 — `/compact` 권유 한 줄을 사본에 되살려 그 확인이 실패하는 것을 본다(양성 대조: 되살리지 않은 사본에서 통과).
4. 손 확인 — 새 세션에서 하나짜리 brief 로 컨텍스트 쌓기 끝 게이트를 띄워 선택지 셋을 보고, 「이어서 brainstorming」 을 골라 같은 턴에 brainstorming 이 시작되는지 본다(머지 뒤 새 세션 몫 — 지금 세션은 옛 판을 읽는다).

## Rejected Alternatives

- **2 — 압축 게이트 꼴을 정본에 남김.** 1 과 같은 기준(꼴의 수 · 다음 독자의 혼란 · 고칠 곳)으로 보면 고칠 곳은 적지만 쓰이지 않는 꼴과 그 락이 남는다. 레포의 가볍게 가는 방향과 어긋난다.
- **3 — 선택지 넷을 두고 ① 만 「이어서」.** `/new` 를 보이는 선택지로 남기면 11-30 결정(이어 가는 게이트에서 `/new` 는 기타 칸)과 갈라지고, 이번 근거(같은 세션에서 자동 압축에 맡긴다)에 비해 선택지가 하나 많다.
- **spec 리뷰 → 지휘자에서 줄만 보이고 턴 끝내기(B).** 사용자가 「a」 로 같은 턴 부르기를 골랐다.

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 최종 리뷰 4 — 표지 「다음 세션 줄 — ①/② 공통」 이 이제 선택지가 아닌 번호를 가리킨다 | 표지 이름을 바꾸면 그 표지를 무는 락과 세 채택자를 함께 옮겨야 한다 — 이 변경의 범위(권유 빼기) 밖 | #381 |
| 최종 리뷰 5 — spec 리뷰의 로드맵 에픽 승인 길이 승인 줄을 남기지 않아 지휘자가 spec 승인을 다시 물을 수 있다 | 이 변경 전부터 있던 동작이고, 승인 줄을 어디에 둘지 논의가 필요하다 | #382 |

## 결정 기록

- B1 · 결정 · 2026-12-03 · `/compact` 권유를 모두 뺀다 — 「compact를 하자는 제안은 다빼자 오토 컴팩트 기능이 향상되었고 더 빠르게 잘 오토컴팩트 진행해줌」
- B2 · 결정 · 2026-12-03 · spec 리뷰 → 지휘자는 같은 턴에 지휘자를 부른다 — 「a」
- B3 · 결정 · 2026-12-03 · 압축 게이트 꼴을 정본에서 지우고 모든 넘김을 이어 가는 게이트로 — 「1」
- D2.1 · r2 · adopt · 310879e7#r2.1 · "/new 안내도 지움" — 로드맵 잡기에서 나누지 않기로 한 일의 끝 안내가 /compact 권유만이 아니라 「새 세션」과 /new 안내까지 함께 지운다. 사용자 원문에 근거가 없고 「설계자 판단」 표시도 없다. 수용 기준도 /new 가 없어야 한다고 못 박는다.
- D3.2 · r3 · adopt · 298b3d80#r3.1 · "현재 변경 유지" — finding 없이 바뀜: 4. spec 리뷰 승인 (`skills/spec-review/SKILL.md`) (modified)
- D3.3 · r3 · adopt · 2c1f72f2#r3.1 · "현재 변경 유지" — finding 없이 바뀜: 6. 로드맵 잡기 (`skills/roadmap-draft/SKILL.md`) (modified)
- D3.4 · r3 · adopt · 41be8a96#r3.1 · "현재 변경 유지" — finding 없이 바뀜: 5. 지휘자 (`references/conducting-manual.md` · `references/conducting-resume.md` · 이 둘을 가리키는 차례) (modified)
- D3.5 · r3 · adopt · 6c8b9494#r3.1 · "현재 변경 유지" — finding 없이 바뀜: Files to Modify (modified)
- D3.6 · r3 · adopt · 9c09ce2c#r3.1 · "현재 변경 유지" — finding 없이 바뀜: 3. 컨텍스트 쌓기 끝 (`skills/context-build/references/finishing.md` · `state-file.md` · `templates/interview-brief-template.md`) (modified)
- D3.7 · r3 · adopt · e06e2738#r3.1 · "현재 변경 유지" — finding 없이 바뀜: 2. 의도 맞추기 끝 (`skills/intent-sync/SKILL.md`) (modified)
- D3.8 · r3 · adopt · 310879e7#r3.1 · "고친다(채택)" · supersedes D2.1 — 채택 후 미적용(expired): 로드맵 잡기에서 나누지 않기로 한 일의 끝 안내가 /compact 권유만이 아니라 「새 세션」과 /new 안내까지 함께 지운다. 사용자 원문에 근거가 없고 「설계자 판단」 표시도 없다. 수용 기준도 /new 가 없어야 한다고 못 박는다.
- D4.9 · r4 · adopt · 2eac4021#r4.1 · "/new 까지 지움 유지" · supersedes D3.8 — 로드맵 잡기 끝 안내에서 「새 세션 · /new」 까지 지우는 근거로 2라운드 결정을 들고 있는데, 결정 기록에는 그 결정을 대체한 3라운드 「고친다(채택)」 이 적용되지 않은 채 남아 있다. 어느 결정이 유효한지 문서끼리 맞지 않는다.
- D4.10 · r4 · reject · 310879e7#r4.1 · "그대로 둔다(기각)" · supersedes D4.9 — 채택 후 미적용(expired): 채택 후 미적용(expired): 로드맵 잡기에서 나누지 않기로 한 일의 끝 안내가 /compact 권유만이 아니라 「새 세션」과 /new 안내까지 함께 지운다. 사용자 원문에 근거가 없고 「설계자 판단」 표시도 없다. 수용 기준도 /new 가 없어야 한다고 못 박는다.
- docreview 계수 — spec-distill-59ec298a/2026-12-03-drop-compact-suggestions-desi-ddf96905392471fa r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-03-drop-compact-suggestions-desi-ddf96905392471fa r2: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-03-drop-compact-suggestions-desi-ddf96905392471fa r3: advice_new=3 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-03-drop-compact-suggestions-desi-ddf96905392471fa r4: advice_new=1 · advice_repeat=3 · mc_preexisting_new=0

## Handoff Context

- 이 설계는 2026-11-30 설계(`2026-11-30-handoff-compact-placement-design.md`)가 만든 이어 가는 게이트를 유일한 꼴로 올리는 일이다 — 그 설계의 「설계 1」 이 이어 가는 게이트의 완료 동작 · 실패 갈래 · 고유 단계 예외를 정했고 이 설계는 그것을 바꾸지 않는다.
- 구현은 `feature/drop-compact-suggestions` 브랜치(worktree `.claude/worktrees/feature+drop-compact-suggestions`)에서 한다.
- 동시에 열린 PR 이 spec-distill 판을 올릴 수 있다 — 머지 전에 기본 브랜치를 합치고 판을 그 위에서 정한다.

## Metadata

- 플러그인: spec-distill (설계를 쓸 때 12.1.1)
- 크기: 프로젝트 — 정본 하나 · skill 셋 · 지휘자 reference 셋(하나는 삭제) · 테스트 18개 파일 이상
- 위험: 낮음 — 보안 · 정확성 게이트를 바꾸지 않는다. 리뷰어 persona 의 `handoff_incomplete` 한 줄은 낱말만 바꾸고 기준을 약하게 하지 않는다

### Deferred to plan

| d1e88bad#r2.1 | 두 수용 기준이 「테스트할 자리」 표에 행이 없다. 하나는 이어 가는 게이트의 내줌 문구에 「자동 압축」 이 없어야 한다는 것(AC9), 다른 하나는 로드맵 잡기 끝 안내에 /new 가 없어야 한다는 것(AC10)이다. 어느 테스트 파일이 이를 잴지는 계획이 정할 일이다. |

| # | 항목 |
|---|---|
| 0b618227#r1.1 | 참고(testing) #acceptance-criteria — 권유가 사라졌는지를 슬래시가 붙은 `/compact` 글자 하나로만 재서, 같은 개념을 다른 이름으로 적은 자리(「압축 게이트」 · 슬래시 없는 「압축을 권한다」)는 남아도 통과한다. — 고치면: AC1 옆에 같은 범위(CHANGELOG · tests 제외)에서 「압축 게이트」 · 「cross-compact」 가 0건이라는 부재 확인을 더하고, `test_stale_terms.sh` 의 부재 목록에도 넣는다(양성 짝은 지금 것 그대로). 슬래시 없는 권유는 그대로 「못 잡는다」 로 공시한다. └ 천장: 정본이 지운 꼴을 옛 사례로 일부러 이름 대야 하는 문장이 생기면, 그 파일만 이유를 적어 예외로 둔다. |
| 9cad9456#r2.1 | 참고(handoff_incomplete) #설계 — 선택지 넷의 표를 지울 때, 그 표의 ③ · ④ 행에만 있던 동작과 그 번호를 가리키는 다른 문장이 어디로 가는지 설계가 말하지 않는다. — 고치면: 2 · 3 · 4 · 5절에 한 줄씩 더한다. 먼저 ③ 행이 들고 있던 동작(원장 열기 다시 돌기, 후속 갈래 질문)을 「수정 필요」 서술로 옮긴다고 적는다. 다음으로 「③ 의 갈래와 로드맵 에픽」 머리와, ③ · ④ 를 가리키는 문장(spec-review · intent-sync · finishing.md · conducting-step-3 · conducting-manual)을 「수정 필요」 · 「멈춤」 이름으로 바꾼다고 적는다. |
| 48175573#r3.1 | 참고(ambiguity) #1-정본-referencesproceed-gatemd — Once the canonical four-option table is deleted, nothing in the canonical file says what 「수정 필요」 and 「멈춤」 actually do. The design only swaps the ③/④ references for the names, so the sentence ends up pointing at itself. |
| 1cdda836#r3.1 | 참고(handoff_incomplete) #files-to-modify — reviewing-brief still describes the context-build closing gate as the four-option gate, and the file to modify is missing from the table. |
| 67850a98#r3.1 | 참고(ambiguity) #설계 — Several sentences still assume the four-option gate or its ①/② choices, and the design doesn't list them. After the change they would point at choices that no longer exist. |
| d1e88bad#r4.1 | 참고(testing) #테스트할-자리 — 새로 들이는 「이어서 다음 단계로 (권장)」 이름이, 넘김 표 대조 테스트의 역방향 확인(모든 「이어서 … (권장)」 이름마다 그 다음 단계의 표 행이 있어야 한다)에 걸린다. 그런데 테스트 표는 「압축 게이트 갈래를 지우고 고친다」 고만 적었다. — 고치면: 그 행의 확인할 동작에 이렇게 더한다: 역방향 이름 대조는 둘째 질문용 일반 이름 「다음 단계로」 를 표 행 대조에서 빼되, 빼는 이름은 그 하나뿐이다. 「다음 단계로」 가 둘째 질문 문단 안에서만 쓰이는지를 짝 확인으로 둔다. |

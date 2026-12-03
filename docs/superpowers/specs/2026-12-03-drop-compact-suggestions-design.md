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

- **넘김 표** — `/compact` 칸을 지운다. 칸은 넘김 · 게이트 주인 · 게이트 꼴이다. 행은 Goals 2 표대로 바꾼다.
- **압축 게이트 꼴을 지운다** — 「Step B」 의 선택지 넷 표와 그 꼴에만 걸린 문장을 지운다. Step B 의 공통 규칙(게이트 앞 글 · degrade 를 감추지 않을 의무 · 질문 본문 규칙 · 머리글 「다음 단계」)은 남겨 이어 가는 게이트와 「지휘자 아래 — 승인 질문 하나」 가 함께 쓴다.
- **이어 가는 게이트가 Step B 의 기본 꼴이 된다** — 선택지 셋: 「이어서 <다음 단계> (권장)」 · 「수정 필요」 · 「멈춤」. 지금 ③ · ④ 를 가리키던 문장은 「수정 필요」 · 「멈춤」 을 이름으로 가리킨다. 완료 동작 · 실패 갈래 · 고유 단계 예외 규칙은 지금 문단 그대로다.
- **「이어서」 의 내줌 문구** — 「맥락이 무거우면 다음 단계 중간에 자동 압축이 끼어들 수 있다」 를 「다음 단계가 문서보다 이 대화에 기대 돌 수 있다」 로 바꾼다(설계자 판단 — 자동 압축을 손해로 적은 문구가 이번 근거와 맞지 않는다. 남는 실제 손해는 문서 자족성을 시험받지 않는다는 것이다). 세 skill 의 같은 문구도 함께 바꾼다.
- **둘째 질문을 이어 가는 게이트로 옮긴다** — 지금 「이 꼴에는 둘째 질문이 없다」 를 지운다. 둘째 질문이 뜨면 첫 선택지 이름은 단계를 가리키지 않는다: 「이어서 다음 단계로 (권장)」 (얻음: 이 대화의 맥락을 안고 고른 다음 단계를 같은 턴에 시작한다 · 내줌: 다음 단계가 문서보다 이 대화에 기대 돌 수 있다). 두 질문이 한 호출에 나가므로 이름이 둘째 답에 기대지 않는다. 이어서를 고르면 둘째 질문에서 고른 단계의 줄을 같은 턴에 따른다 — slash 줄이면 Skill 도구로, 평문 줄이면 `@` 파일을 읽고 그 skill 을 부른 뒤 운반 문장을 따른다(지금 이어 가는 게이트 ① 의 부르는 법 그대로). 지휘자 아래 승인 질문의 둘째 질문 규칙(병렬 질문뿐)은 그대로다.
- **기타 칸** — 「`/compact` 후」 갈래를 지운다. 「`/new` 후」(같은 뜻의 말 포함)는 남는다 — 고유 단계를 마친 뒤 `/new` 와 다음 세션 줄 두 줄 · 따로 입력 안내 · 위치를 보이고 턴을 끝낸다. 「여기서 계속」 은 「이어서」 로 읽는다. 사용자가 기타 칸에 맥락 압축을 뜻하는 말을 적으면 「`/new` 후」 와 같이 다루지 않는다 — 불분명한 말로 보고 다시 묻는다(설계자 판단 — 맥락 압축은 사용자가 언제든 직접 칠 수 있어 게이트가 줄을 만들어 줄 일이 아니다). 이 문장은 슬래시 명령 글자를 쓰지 않는다 — AC1 의 부재 확인에 예외를 두지 않으려는 것이다.
- **압축 게이트 쪽 「기타 칸 — 여기서 계속」 문단** — 압축 게이트가 없어지므로 지운다. 그 문단의 부르는 법은 이미 이어 가는 게이트 문단에 옮겨져 있다.
- **`## 다음 세션 명령`** — 첫 줄은 기타 칸 「`/new` 후」 의 `/new` 하나뿐이다. 규칙 1 의 `/compact` 뒤 텍스트 설명을 지우고 `/new` 뒤 텍스트가 세션 이름이 된다는 설명만 남긴다. 나머지 규칙(읽힐 경로 목록 · 줄의 모양 · 한도 표 · 치환 · Step A · 위치 공시)은 그대로다 — 이어 가는 게이트에서 그 줄은 같은 턴에 따를 지시이자 부르지 못할 때 보일 줄이다.
- **가드** — 가드 1(polite stop)은 그대로. 가드 2 는 이름을 「명령 노출 뒤 조기 진행 금지」 로 바꾸고 기타 칸 「`/new` 후」 하나에만 선다고 적는다(설계자 판단 — 「cross-compact」 이름은 지운 동작을 가리킨다). 앵커 번호(AC19)는 그대로 둔다.
- **「지휘자 아래 — 승인 질문 하나」** — 「압축(`/compact`)은 지휘 세션이 끊기 좋은 자리에서 따로 권한다」 구절만 지운다. 「압축 게이트인 넘김의 질문은 넷 그대로다」 문장도 지운다.

### 2. 의도 맞추기 끝 (`skills/intent-sync/SKILL.md`)

- 「둘째 질문이 뜨면 — 압축 게이트(선택지 넷)」 절과 그 표 · 노출 모양 블록을 지운다. 둘째 질문이 떠도 이어 가는 게이트다 — 첫 선택지 이름만 「이어서 다음 단계로 (권장)」 으로 바뀐다.
- 「다른 다음 단계(둘째 질문)」 문단의 ①/② 이름 문장을 위 이름으로 바꾼다. 원자료 펜스 · 운반 문장 · 게이트 앞 글 규칙은 그대로다 — 이어서를 고르면 handoff 직전 커밋 뒤 같은 턴에 고른 단계를 부른다.
- 「다음 세션 줄 — ①/② 공통」 표지 줄은 표지 이름을 유지한다(앵커 — `## 다음 세션 명령` 마지막 문단과 채택자 락이 이 표지를 찾는다). 이름 안의 ①/② 가 낡은 말이 되는지는 계획이 락과 함께 정한다.
- 「handoff 직전 커밋」 · 두 가드 절에서 「압축 게이트의 ①/②」 · 「`/compact` 후」 를 지우고 「이어서」 와 기타 칸 「`/new` 후」 만 남긴다.

### 3. 컨텍스트 쌓기 끝 (`skills/context-build/references/finishing.md` · `state-file.md` · `templates/interview-brief-template.md`)

- **하나짜리 brief → brainstorming** — B-2 호출이 선택지 셋이 된다: 「확정하고 이어서 brainstorming (권장)」(얻음: 확정을 커밋하고 이 대화의 맥락을 안고 brainstorming 을 같은 턴에 시작한다 · 내줌: brainstorming 이 brief 보다 이 대화에 기대 돌 수 있다) · 「확정 목록 수정」 · 「brief만 종료」. B-2 이름 표는 두 행이 된다 — 둘째 질문 없음: 「확정하고 이어서 brainstorming (권장)」 / 있음: 「확정하고 이어서 다음 단계로 (권장)」.
- **B-3 ①** — 확정 반영 → brief 재저장 → `check_brief.py gate` 재실행 → 커밋 펜스(`context-commit`) → 같은 턴에 brief 줄(또는 「다른 다음 단계의 줄」)을 따른다: brief 를 이 세션에서 읽고 `superpowers:brainstorming`(또는 고른 skill)을 부른 뒤 운반 문장의 지시(`brief-handoff.md` 의 절을 읽고 따른다)를 따른다. 커밋 펜스가 커밋하지 않았어도 멈추지 않는다 — 게이트 뒤 글에 «미커밋 — <사유>» 와 손으로 커밋할 파일 목록을 적은 채 부른다(설계자 판단 — brainstorming 은 작업 트리의 brief 파일만 있으면 시작하고, 지금 ①/② 도 커밋 결과와 상관없이 줄을 보인다. 정본의 「다음 skill 이 고유 단계의 결과 없이도 시작할 수 있는 넘김은 그 skill 이 이름으로 밝힌다」 에 따라 이 예외를 B-3 에 적는다). Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 한 줄 · 다음 세션 줄 · 위치를 보이고 턴을 끝낸다.
- **B-3 ②(/new) 를 지운다** — 기타 칸 「`/new` 후」 갈래 하나로 옮긴다: 확정 반영 · 커밋 펜스를 돈 뒤 `/new` 와 다음 세션 줄 두 줄을 보이고 턴을 끝낸다.
- **나눈 일** — 지금 그대로. 「나눈 일 — 기타 칸」 과 「로드맵 잡기 줄 — 나눈 일」 에서 「/compact 후」 를 지운다.
- **B-1(superpowers 없음)** — 그대로. 하나짜리 일의 끝 안내 「설치한 뒤 새 세션에서 아래 줄로 잇는다」 는 권유가 아니라 그대로 둔다.
- **B-4** — AP2 문장을 새 꼴에 맞춘다(「이어서」 의 완료는 같은 턴에 다음 skill 을 부르는 것). cross-compact 가드는 기타 칸 「`/new` 후」 에만 선다고 적는다.
- **B-0 · 「끝내기 커밋」 · `state-file.md` · 템플릿의 「①/②」** — 확정이 일어나는 선택지 이름(「확정하고 이어서 …」 · 기타 칸 「`/new` 후」)으로 바꾼다.

### 4. spec 리뷰 승인 (`skills/spec-review/SKILL.md`)

- **지휘 세션 없이 부른 로드맵 에픽** — 압축 게이트 표(옵션 넷)를 지우고 이어 가는 게이트로: 「승인 — 이어서 지휘자 (권장)」(얻음: 이 대화의 맥락을 안고 지휘자를 같은 턴에 시작한다 · 내줌: 지휘자가 문서보다 이 대화에 기대 돌 수 있다) · 「수정 필요」 · 「멈춤」. 승인이면 `### 미커밋 확인` → `### 커밋 — 이어 가는 게이트의 승인` 펜스 → 판결이 `CLEAN` · `COMMITTED` 면 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<roadmap 절대경로>` 인자로 부른다. `REFUSED` · 판결 없음 · 부르기 실패면 부르지 않고 사유 한 줄 · 지휘자 줄 · 손으로 커밋할 설계문서 경로(커밋하지 못했을 때) · 위치를 보이고 턴을 끝낸다(지휘자는 git 에서 상태를 다시 계산하므로 커밋되지 않은 설계문서를 보지 못한다). writing-plans 줄은 지금처럼 「계획 agent 의 입력(지휘자가 넘긴다 …)」 머리 아래 보인 뒤 지휘자를 부른다 — 지휘자가 그 줄을 계획 agent 에게 넘기는 지금 규칙을 바꾸지 않는다.
- **로드맵 에픽 아님** — 지금 그대로. 내줌 문구만 바꾸고 기타 칸 「`/compact` 후」 를 지운다.
- **「①/② 의 정지 요건」 불릿** — 기타 칸 「`/new` 후」 로 두 줄을 노출한 자리에만 선다고 적는다. 「`### 미커밋 확인`」 의 「압축 게이트에서는 진행을 막지 않는다」 를 지운다.

### 5. 지휘자 (`references/conducting-manual.md` · `references/conducting-resume.md` · 이 둘을 가리키는 차례)

- `conducting-manual.md` 의 「**/compact.**」 문단을 지운다.
- `conducting-resume.md` 는 「### /compact 시점」 절 하나뿐이라 파일째 지운다. 그 파일을 가리키는 자리를 함께 고친다(2026-12-03 `git grep conducting-resume` 실측):
  - `conducting.md` 「걸음에 달리지 않은 지시서」 의 첫 줄(맥락이 무거울 때 — `conducting-resume.md`)을 지운다.
  - `conducting-step-3.md` 의 「압축은 `<SD>/references/conducting-resume.md` 의 판단이다.」 문장을 지운다.
  - `conducting-step-3.md` 의 「보낸 뒤는 끊기 좋은 자리다 — 맥락이 무거우면 `<SD>/references/conducting-resume.md` 대로 압축을 권하고, 아니면 같은 턴에 다음 에픽의 설계로 간다.」 를 「보낸 뒤 같은 턴에 다음 에픽의 설계로 간다.」 로 바꾼다.
  - `README.md` 의 지시서 목록에서 「끊고 잇기(`conducting-resume.md`)」 를 지운다. CHANGELOG 의 옛 항목은 이력이라 그대로 둔다.
  - 테스트: `tests/conducting_corpus.sh` 의 `cd_resume_file` · `tests/test_conducting_loop.sh` 의 「/compact 시점」 확인 · `tests/test_conductor_toc.py` 가 실제 차례를 읽는 확인(합성 픽스처의 문자열은 파서 시험이라 그대로 둘 수 있다 — 계획이 가른다) · `tests/test_plain_gate_templates.sh` 와 `tests/test_repo_literals.sh` 의 대상 파일 목록. 파일을 지우는 과제에서 이 다섯과 `# guards:` 글롭 커버리지 락을 함께 돌린다 — 지운 파일을 목록에 쥔 락이 조용히 RED 가 되거나 공허해지는 것을 그 과제 안에서 본다.
- `conducting-step-3.md` 의 「사용자에게 다른 세션을 열라는 줄을 주지 않는다 — 같은 세션의 `/compact` 뒤 이어 갈 줄만 준다.」 를 「사용자에게 다른 세션을 열라는 줄을 주지 않는다.」 로 줄인다.
- 「압축이나 비우기 뒤에는 읽은 것으로 치지 않는다」(`conducting.md`) · 「압축 뒤 다시 부른 경우」 · 「끊김 · 압축 뒤」(`conducting-step-3.md`)는 그대로다.

### 6. 로드맵 잡기 (`skills/roadmap-draft/SKILL.md`)

- 나누지 않은 일의 끝: 「새 세션(`/compact` 또는 `/new` 뒤)에서 그 줄을 입력하라고 알리고 턴을 끝낸다」 를 「그 줄을 입력하라고 알리고 턴을 끝낸다」 로 바꾼다. 같은 턴에 brainstorming 을 부르지 않는 규칙은 그대로다(나누지 않기로 한 취소 갈래라 사용자가 다시 정하는 자리다).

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
| `plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 설계 6 |
| `plugins/spec-distill/references/brief-handoff.md` · `references/epic-handoff.md` · `references/docreview-profiles/design-doc.md` | 설계 7 |
| `plugins/spec-distill/README.md` · `CHANGELOG.md` · `.claude-plugin/plugin.json` | 설계 8 |
| `plugins/spec-distill/tests/*` | 아래 「테스트할 자리」 — 지금 `/compact` · 압축 게이트 · `cross-compact` · `conducting-resume` 를 무는 확인을 새 동작으로 고치거나 부재 확인 + 양성 짝으로 뒤집는다. 2026-12-03 실측 18개 파일(`git grep -l -E '/compact|압축 게이트|cross-compact|conducting-resume' -- plugins/spec-distill/tests`). 압축 게이트의 「①/②」 이름만 무는 파일이 더 있을 수 있어 계획이 `①/②` 로도 찾는다. 「테스트할 자리」 표에 없는 파일(`test_conductor_ledger.py` · `test_roadmap_approval.py` · `test_brief_review_entry.sh` · `test_seed_grammar_crosscheck.py` · `test_epic_handoff.sh` · `test_handoff_conversation_reference.sh` 등)도 같은 기준으로 고친다 — 테스트 데이터 안의 옛 라벨 글자(예: 원장의 승인 줄 예시)는 동작을 무는 것이 아니면 그대로 둘 수 있다 |

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 플러그인 전체 글 | `/compact` 가 spec-distill 의 모델이 읽는 글에 없다(AC1). 양성 짝: 정본에 「이어서 다음 단계로 (권장)」 가 있다 | 권유가 다시 들어오는 것을 잡는다 · 「압축하라」 처럼 슬래시 없이 권하는 말은 못 잡는다 | `tests/test_stale_terms.sh` (부재 목록에 더한다) |
| 정본 넘김 표 ↔ 채택자 게이트 | 표의 꼴 칸이 「이어 가는 게이트」 · 「게이트 아님」 뿐이고, 각 채택자 표면의 첫 선택지가 「이어서 …(권장)」 다(AC2) | 표와 skill 이 갈라지는 것을 잡는다 · skill 이 실제로 같은 턴에 부르는지는 못 잡는다 | `tests/test_proceed_gate_adopters.sh` (압축 게이트 갈래를 지우고 고친다) |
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
2. spec-distill 테스트 스위트 전체 실행 — 머지 전 대조 한 번(구현 과제마다는 고친 테스트 파일만).
3. 부재 확인마다 망가뜨려 보기 — `/compact` 권유 한 줄을 사본에 되살려 그 확인이 실패하는 것을 본다(양성 대조: 되살리지 않은 사본에서 통과).
4. 손 확인 — 새 세션에서 하나짜리 brief 로 컨텍스트 쌓기 끝 게이트를 띄워 선택지 셋을 보고, 「이어서 brainstorming」 을 골라 같은 턴에 brainstorming 이 시작되는지 본다(머지 뒤 새 세션 몫 — 지금 세션은 옛 판을 읽는다).

## Rejected Alternatives

- **2 — 압축 게이트 꼴을 정본에 남김.** 1 과 같은 기준(꼴의 수 · 다음 독자의 혼란 · 고칠 곳)으로 보면 고칠 곳은 적지만 쓰이지 않는 꼴과 그 락이 남는다. 레포의 가볍게 가는 방향과 어긋난다.
- **3 — 선택지 넷을 두고 ① 만 「이어서」.** `/new` 를 보이는 선택지로 남기면 11-30 결정(이어 가는 게이트에서 `/new` 는 기타 칸)과 갈라지고, 이번 근거(같은 세션에서 자동 압축에 맡긴다)에 비해 선택지가 하나 많다.
- **spec 리뷰 → 지휘자에서 줄만 보이고 턴 끝내기(B).** 사용자가 「a」 로 같은 턴 부르기를 골랐다.

## 결정 기록

- B1 · 결정 · 2026-12-03 · `/compact` 권유를 모두 뺀다 — 「compact를 하자는 제안은 다빼자 오토 컴팩트 기능이 향상되었고 더 빠르게 잘 오토컴팩트 진행해줌」
- B2 · 결정 · 2026-12-03 · spec 리뷰 → 지휘자는 같은 턴에 지휘자를 부른다 — 「a」
- B3 · 결정 · 2026-12-03 · 압축 게이트 꼴을 정본에서 지우고 모든 넘김을 이어 가는 게이트로 — 「1」

## Handoff Context

- 이 설계는 2026-11-30 설계(`2026-11-30-handoff-compact-placement-design.md`)가 만든 이어 가는 게이트를 유일한 꼴로 올리는 일이다 — 그 설계의 「설계 1」 이 이어 가는 게이트의 완료 동작 · 실패 갈래 · 고유 단계 예외를 정했고 이 설계는 그것을 바꾸지 않는다.
- 구현은 `feature/drop-compact-suggestions` 브랜치(worktree `.claude/worktrees/feature+drop-compact-suggestions`)에서 한다.
- 동시에 열린 PR 이 spec-distill 판을 올릴 수 있다 — 머지 전에 기본 브랜치를 합치고 판을 그 위에서 정한다.

## Metadata

- 플러그인: spec-distill (설계를 쓸 때 12.1.1)
- 크기: 프로젝트 — 정본 하나 · skill 셋 · 지휘자 reference 셋(하나는 삭제) · 테스트 18개 파일 이상
- 위험: 낮음 — 보안 · 정확성 게이트를 바꾸지 않는다. 리뷰어 persona 의 `handoff_incomplete` 한 줄은 낱말만 바꾸고 기준을 약하게 하지 않는다

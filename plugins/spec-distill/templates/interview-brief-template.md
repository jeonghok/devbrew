---
name: <kebab-topic>
type: context-brief
created_at: YYYY-MM-DD
session_id: <uuid>
source: spec-distill context-build
next_phase: superpowers:brainstorming   # 기본 다음 단계 — 끝 게이트의 둘째 질문에서 다른 단계를 고르면 그 skill 의 완전명(리더로 넘기는 일은 그대로 둔다)
# contract: v2 — 조사 축 술어 다섯의 옵트인 스위치. 빼면 전부 미발동 + advisory
contract: v2
audit_file: <줄기>.audit.md   # basename만 (같은 디렉토리). <줄기> 는 이 결과물 파일 이름에서 확장자를 뺀 것
# user_sourced_items — **사용자 출처 항목만**. `source: inferred`는 여기 들어갈 수 없다(게이트 fail).
# 모델 추론은 본문 프로즈에 ✎ 표기로만 산다.
# status는 컨텍스트 쌓기 종료 직전 사용자 일괄 확인으로만 confirmed가 된다 — 라운드 중에는 전부 provisional.
# 그래서 brief를 처음 쓰는 시점(Step A)에는 confirmed가 0건이고, 아래 블록 첫 줄의 sentinel이
# 반드시 있어야 게이트를 통과한다. 확정 반영(「확정하고 이어서 …」 · 기타 칸 「/new 후」 선택) 시 그 줄을 같은 write에서 지운다.
# 각 항목의 값 뒤 `# ...`는 YAML 인라인 주석이며 게이트가 값에서 떼어낸다(값의 일부가 아니다).
user_sourced_items:
# confirmed 0건 — 사용자가 전부 잠정으로 판단
  - id: C1
    source: verbatim          # verbatim(발화 그대로) | chosen(선택지 선택)
    status: provisional       # confirmed | provisional | open
    statement: "<C1 제약 한 줄>"   # 모델이 쓴 요약. P21 secret placeholder 치환
    evidence: S1              # 원문 §6(payload 또는 audit)의 어느 발화에서 나왔는가 — 필수
  - id: D2
    source: chosen
    status: provisional
    statement: "<D2 제약 한 줄>"
    evidence: S1              # payload §6 의 S<N> — §6 이 원문 전량이다
---

# <Topic> — Context Brief

> 이 brief는 단독 완결 산출물이다. superpowers가 있으면
> §7 대로 기본 다음 단계(brainstorming 해답공간)로 넘어가고, 없으면 이 brief 자체가 다음 단계의 입력이다. 텔레메트리는 `audit_file`에 있다.

## 0. 한눈에

(무엇 / 왜 / 무엇이 확정 / 무엇이 열려 있음 / 다음 stage. **이 절은 요약이다** — 본문을 여기
 옮겨 적는 자리가 아니라, 다음 세션이 여기만 읽고도 방향을 잡을 수 있어야 하는 자리다.)

**결정 목록** — state `orchestration.open_decisions[]` 전량. `[열림]`/`[해결 ⟨S<N>⟩]` 상태 토큰을
달고, 해결된 것도 **지우지 않는다** — §3 에서도 지우지 않는다(조사가 그 결정을 해결하는 데 기여했으면 그것이 성공 사례다).
조사가 닿은 결정은 줄 끝에 `→ 근거 RC<n>` 로 그 근거의 id 를 되가리킨다. 불릿 줄이어야 한다.

- OQ1 [열림] — <한 줄> → 근거 RC3
- OQ4 [해결 ⟨S2⟩] — <한 줄> → 근거 RC3
- OQ5 [열림] — <한 줄>

## 1. Goal · Non-goal

(줄마다 끝에 출처를 단다 — 사용자 발화에서 왔으면 `⟨S<n>⟩`, 모델이 추론해 쓴 줄이면 `⟨모델 추론⟩`. Step B-0 이
 이 절을 출처와 함께 보이고 사용자가 고치거나 뺀다.)

- Goal: ... ⟨S1⟩
- Non-goal: ... ⟨모델 추론⟩

## 2. 제약

(이 절의 진술은 모델이 쓴 요약이다. 원문은 payload §6 에 전부 있고, `⟨S<N>⟩` 가 그중 하나를
 가리킨다.
 한 줄이 frontmatter 한 항목의 렌더다 — id·기호↔`source`·`status`·`⟨S<N>⟩`·statement 문구가
 **전부** 일치해야 한다(bijection B). 한쪽만 고치면 게이트가 red를 낸다.)

- 🗣 provisional **C1** — <C1 제약 한 줄> ⟨S1⟩
- ☑ provisional **D2** — <D2 제약 한 줄> ⟨S1⟩

✎ (모델 추론은 이 프로즈 형식으로만. frontmatter 계약 밖이라 게이트 대상이 아니다.)

## 3. Open Questions

(열린 결정과 해결한 결정 전부 — 해결한 것도 빼지 않고 해결 표시와 해결 내용 한 줄을 붙인다. 미해결은 "유추 금지".
 탐색 대상이므로 앞쪽에 온다.)

- OQ1: ... → 근거 RC3
- OQ4 [해결 ⟨S2⟩]: ... — 해결: <한 줄> → 근거 RC3
- OQ5: ... (조사가 닿지 않은 열린 결정은 역참조가 없다)

## 4. External Landscape

(1항목 = 첫 줄 하나(+ 들여쓴 본문 줄), 첫 줄에 **«출처키» 필수** + [취함|피함|중립] + 이유. 그 키가 가리키는 원자료
 URL은 audit `## 7. 확산 원자료`에 선언한다 — payload에는 키만 남는다.
 **줄 끝에 결정 연결** 넷 중 하나: 레포 `[RC<n> → OQ<n>]` · `[RC<n> → 없음]`, 웹 `[→ OQ<n>]` ·
 `[→ 없음]`(`없음` = 닿는 결정 없음). 레포 주장은 연결 안에 항상 `RC<n>` 을 싣는다(웹 주장만 `[→ …]`).
 복수는 `[RC3 → OQ1 · OQ4]`. 항목은 여러 줄로 쓸 수 있다 — 첫 줄이 항목이고 들여쓴 줄은 그 항목의 본문이다.
 결정 연결과 `RC<n>` 은 첫 줄에 둔다(본문 줄에 두면 red).
 확인 시점 · 출처 종류를 실을 때는 결정 연결 **앞**에 `(<1차|2차> · 확인 <YYYY-MM-DD>)`.
 외부 선례가 상관없는 일이고 사용자가 라운드 질문에서 그렇게 골랐으면 항목 대신 불릿 없는 한 줄
 `외부 선례 무관(@S<m>) — <이유>` — `S<m>` 은 audit §6 에 ☑ 로 있는 그 답이다.)

- ... «example» — [취함] — 이유 (1차 · 확인 <YYYY-MM-DD>) [→ OQ1]
- ... «other» — [중립] — 이유 [→ 없음]

(«» 는 출처키 자리에만 쓴다 — 강조는 「」. §4 의 «» 는 본문 줄까지 모두 출처키로 읽혀 audit §7 선언을 요구받는다.)

## 5. 기각 · Blind Spots

(`기각` 항목이 0건이면 `- 기각 — N/A — 전부 first-time defend+lock` 한 줄 명시(빈 섹션 금지).
 이 절에서 조사 축의 대상은 **`RC<n>` 리터럴을 가진 줄만**이다 — 네 모양(기각·보류·검토·위험) 중
 어느 것인지는 묻지 않는다. `RC<n>` 이 없는 줄은 결정 연결을 요구받지 않는다.
 `verdict:`를 가진 항목은 audit §3의 `ST<N>` 참조가 필수다. verdict 항목이 0건이면 `검토 —` 항목이
 필수다 — 검토한 방향 · 전제 · trigger 후보 · 기각 이유 네 토큰을 담는다.)

- 기각 — <시도한 방향> → <버린 이유>
- 기각 — <버린 것> → <버린 이유> — verdict: kept — ST1 — 부착 M/N
- 보류 — <대안 statement> → §3 OQ1 — verdict: deferred — ST2 — 부착 M/N
- 검토 — steelman 0건: 검토한 방향 <N>개 · 전제 <P1..Pn> · trigger 후보 <무엇을 봤는가> → 기각 이유 <왜 trigger 가 아닌가>
- 위험 K1 — <숨은 가정 | 실패 양식>: <내용> — <근거>
- 위험 K2 — 숨은 가정 | <내용> — RC3 (plugins/x/y.py#sym) [RC3 → OQ1]
- 기각 — <원래> / <재결정> / <근거 RC4 반증> — V1 판정이 반증이었을 때의 세 칸 [RC4 → 없음]

## 6. 사용자 원문

(사용자 원문 **S1~Sn 전부**가 여기 있다 — S1 최초 요청, S2 이상 컨텍스트 쌓기 발화. audit `## 6. 사용자 원문` 도
 S2 이상을 같은 글자로 가진다. **추가만 허용** — 이미 있는 원문 글자는 어떤 처분으로도 고치지 않고, brief
 리뷰 중 사용자 결정 발화는 새 `S<N>` 으로 이 절 끝 · audit §6 · state `user_statements` 에 같은 write 로
 더한다. 허용 변환은 P21 placeholder 치환·앞뒤 공백 정리·인용 블록 래핑·열 0 펜스 래핑(백틱 · 코드 펜스 · 문자
 참조 · HTML 이 든 발화 — context-build `references/finishing.md`)뿐이며 요약·재서술·발췌는 금지. seed 로 시작한 컨텍스트 쌓기의 `S1` 은 손으로 옮겨 치지 않는다 — `raw_source.py place` 가 framing 기록의 원문 절과 질문 전체 절을 글자 그대로 싣고, 그 칸의 질문 문구 · 선택지 · 풀이 줄 · `### ` 구분 줄은 모델이나 저자가 쓴 줄이다. 원자료를 찾지 못했거나 그대로 싣지 못할 때만 seed 전문을 싣고 앵커 라벨로 밝힌다(context-build `references/finishing.md`).)

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S1** 🗣 최초 요청:
  > "..."
- **S2** 🗣 R1 답:
  > "..."

## 7. Next Action

(기본 다음 단계 — superpowers 있으면: 이 brief를 context로 `superpowers:brainstorming` 호출 → `-design.md` 작성·커밋
 → 그 설계문서 경로로 `spec-distill:spec-review`(brainstorming 의 설계문서 점검과 그 질문을 마친 뒤 문서를 승인받는 자리) → 승인
 게이트에서 진행을 고른 뒤 `superpowers:writing-plans`. 없으면: 이 brief가 완결 산출물 — 직접 사용.)

(분해된 일이면 첫 줄은 `분해됨 — <로드맵 경로>` 이다 — 다음 단계는 brainstorming 하나가 아니라 로드맵 잡기(`/spec-distill:roadmap-draft`)이고, 그 경로의 로드맵은 로드맵 잡기가 만든다.)

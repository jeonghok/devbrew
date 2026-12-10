---
name: hc-workspace-convention
type: context-brief
created_at: 2026-12-09
session_id: f80ca2f0-08a1-4f9d-aba6-ad5452529b5e
source: spec-distill context-build
next_phase: superpowers:brainstorming
contract: v2
audit_file: 2026-12-09-hc-workspace-convention-brief-context.audit.md
user_sourced_items:
  - id: C1
    source: chosen
    status: confirmed
    statement: "작업 자리 약속은 세션 · worktree 같은 작업 자리를 만드는 devbrew 의 모든 skill(hc 로 세션을 띄우는 지휘자와 worktree 를 만드는 quality-gates 같은 skill)이 따른다."
    evidence: S26
  - id: C2
    source: chosen
    status: confirmed
    statement: "기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다."
    evidence: S1
  - id: C3
    source: chosen
    status: confirmed
    statement: "그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다."
    evidence: S1
  - id: C4
    source: chosen
    status: confirmed
    statement: "다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다."
    evidence: S1
  - id: C5
    source: chosen
    status: confirmed
    statement: "워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다."
    evidence: S1
  - id: C6
    source: chosen
    status: confirmed
    statement: "경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다."
    evidence: S1
  - id: C7
    source: chosen
    status: confirmed
    statement: "거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다."
    evidence: S1
  - id: C8
    source: chosen
    status: confirmed
    statement: "기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다."
    evidence: S1
  - id: C9
    source: chosen
    status: confirmed
    statement: "이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다."
    evidence: S1
  - id: D10
    source: chosen
    status: confirmed
    statement: "기록은 자리와 만든 주체(어느 세션 · 에픽 · 일 때문에 생겼는지)를 함께 다룬다."
    evidence: S2
  - id: D11
    source: chosen
    status: confirmed
    statement: "거두는 동작은 #393 에 맡기고, 이 일은 그것이 읽을 기록을 만든다."
    evidence: S4
  - id: D12
    source: chosen
    status: provisional
    statement: "Claude Code 주기 청소를 정리 주체 하나로 세고, 뿌리 기록 꼴은 ghq 처럼 표준 자리를 먼저 검토한다."
    evidence: S5
  - id: C13
    source: verbatim
    status: confirmed
    statement: "새 뿌리에 devbrew 를 새로 clone 해 새로 시작하는 devbrew 일은 거기서 하고, 지금 도는 세션은 끝나면 옮긴다."
    evidence: S6
  - id: D14
    source: chosen
    status: confirmed
    statement: "이 Mac 의 workspace 뿌리는 ~/workspace 다(~/Downloads 아래가 아니다)."
    evidence: S7
  - id: D15
    source: chosen
    status: confirmed
    statement: "옮길 목록과 절차(메모리 · 무시된 상태 폴더)를 이 일의 산출물에 넣고, 도는 세션이 끝난 뒤 확인받고 옮긴다."
    evidence: S8
  - id: D16
    source: chosen
    status: confirmed
    statement: "맹점 조사가 낸 위험은 모두 받아 설계에서 다룬다 — 기록 밖 워크트리의 몫을 밝히고 · 기록은 쓸 때 실제와 대조하고 · 덧붙이기로 쓰고 · 문구와 테스트를 함께 고친다."
    evidence: S9
  - id: C17
    source: verbatim
    status: confirmed
    statement: "가능한 표준과 기존 있는 방식을 쓴다."
    evidence: S10
  - id: D18
    source: chosen
    status: confirmed
    statement: "약속과 읽기 · 쓰기 도구는 shared 한 곳에 두고, 지휘 문서와 워크트리를 만드는 skill 은 부르는 한 줄만 둔다."
    evidence: S11
  - id: D19
    source: chosen
    status: confirmed
    statement: "모든 걸 다 짜지 않는다 — 약속은 짧은 지침 한 곳, 자리 같은 사실은 문서에 박지 않고 네이티브에서 그때 읽고, 도구는 최소, 세부는 설계 · 구현 때 그 시점 사실로 정한다."
    evidence: S15
  - id: D20
    source: chosen
    status: confirmed
    statement: "확인은 이 Mac 에서 실제로 하고, 다른 기계 갈래는 흉내 시험으로 하며, 서버가 붙으면 처음 쓸 때 명령마다 확인한다."
    evidence: S13
  - id: D21
    source: chosen
    status: confirmed
    statement: "기계의 workspace 뿌리는 git 사용자 전역 설정의 키 하나에 적는다."
    evidence: S17
  - id: C22
    source: verbatim
    status: confirmed
    statement: "다른 기계를 언제 쓸지 판단하는 일은 없던 일로 한다."
    evidence: S20
  - id: D23
    source: verbatim
    status: confirmed
    statement: "레포 배치는 <root>/<repo> 로 하고 owner 칸은 두지 않는다."
    evidence: S32
---

# hc 작업 자리 약속 — Context Brief

> 이 brief는 단독 완결 산출물이다. superpowers가 있으면
> §7 대로 기본 다음 단계(brainstorming 해답공간)로 넘어가고, 없으면 이 brief 자체가 다음 단계의 입력이다. 텔레메트리는 `audit_file`에 있다.

## 0. 한눈에

**무엇** — devbrew 가 세션 · worktree · 레포를 어디에 두는지 사람과 에이전트가 함께 알 수 있게 하는 「작업 자리 약속」을 만든다. 위치를 막는 규칙이 아니라 경로를 알 수 있게 하는 약속이다.

**왜** — hc 로 세션을 띄울 때 어느 폴더에서 일할지 묻지 않고, worktree 와 작업 자리가 곳곳에 흩어져 정리도 관리도 어렵다(이 레포에만 worktree 156개). 누수 수리(#392 · #393)가 지우는 쪽을 고친다면, 이 일은 자리를 잊는 쪽을 고친다.

**조사가 낸 것**

- 자리의 진실은 이미 네이티브에 있다. `git worktree list --porcelain` 은 중첩 · 하니스 agent worktree 까지 빠짐없이 낸다. 레포도 이미 「자리는 git 목록, 만든 주체는 `## 자원` 이 덧씌움」 꼴을 쓴다.
- 빠진 것은 「누가 만들었나」다. 정리 수리가 쌓인 worktree 를 훑지 못한 이유도 자리가 아니라 이것이었다. 하니스 잠금 사유에는 agent id · pid 까지만 있고, 그마저 청소 때 풀린다.
- 뿌리 기록에는 ghq 의 선례(git config 키 하나 · 레포 목록은 훑어서 냄)가 있다. 다만 devbrew 는 지금 git config 를 읽기만 한다.
- `~/Downloads` 는 macOS TCC 보호 폴더라 권한 회수 때 함께 막힌다.
- 새 자리로 clone 하면 자동 메모리(157개 파일)가 따라오지 않는다. 메모리 자리는 git 레포에서 정해지고, 공식 설정 `autoMemoryDirectory` 로 옮길 수 있다.
- Claude Code 주기 청소는 직접 건 잠금을 풀지 않는다. 그래서 devbrew 가 잠금 사유에 만든 주체를 적으면 그 worktree 가 청소에서 영영 빠진다.

**사용자가 정한 것** (잠정인지 확정인지는 §2 의 표시를 따른다) — 약속은 devbrew 전체가 따르고, 레포 안 자리는 도구 기본(.claude)에 둔다. 뿌리는 기록에 없을 때만 묻고, 이 Mac 의 뿌리는 `~/workspace` 이며 git 사용자 전역 설정의 키에 적는다. 레포 배치는 `<root>/<repo>` 로 하고 owner 칸은 두지 않으며, 뿌리 키의 이름은 설계가 정한다. 자리 목록을 다시 쓰는 devbrew 전용 새 기록을 만들지 않고(만든 주체를 어디에 둘지는 OQ10), 자리는 네이티브에서 읽고 만든 주체만 기록한다. 거두는 동작은 #393 이 하고 이 일은 그것이 읽을 기록을 만든다. 약속은 shared 한 곳에 두고 진입은 한 줄이다. 모든 걸 다 짜지 않는다. 이 Mac 의 devbrew 를 새 뿌리로 옮기는 절차도 이 일에 든다. 다른 기계를 언제 쓸지 판단하는 일은 없던 일로 했다(기계를 지정해도 이 기계에서 도는 증상도 함께).

**열린 것** — 만든 주체 기록의 자리(`## 자원` 을 넓힐지 · 기계 단위 층 · 레포 공용 git config 키), 사람이 보는 명령의 꼴, 뿌리 키의 이름과 키가 없을 때 묻는 문구, 이름이 같은 레포가 겹칠 때의 처리, 이행 세부(메모리 복사 · 연결, 옮길 상태 폴더, 도는 세션이 끝났음을 아는 법), #393 과의 시점, 에픽 worktree 를 청소로부터 지킬지.

**다음** — spec 하나로 간다. 이 brief 를 context 로 brainstorming 에서 설계한다(§7).

**결정 목록**

- OQ1 [해결 ⟨S2⟩] — 기록이 메울 빈칸 — 자리(어디)만인가, 누가 · 무엇 때문에 만들었는지도인가 → 근거 RC11
- OQ2 [해결 ⟨S6⟩] — 지금 있는 자리(이 Mac 의 ~/Downloads/devbrew)를 첫 기록으로 받는가, 새 뿌리를 권하는가
- OQ3 [해결 ⟨S4⟩] — 중첩까지 거두는 일을 착수 전인 정리 수리 PR 2(#393)와 어떻게 나누는가 → 근거 RC9 · RC10
- OQ4 [해결 ⟨S5⟩] — 바깥 근거(Claude Code 자체 worktree 청소 · ghq 의 뿌리 기록) 처분 (ghq 는 뒤에 쓰지 않기로 함 — S27)
- OQ5 [해결 ⟨S8⟩] — 새 자리로 받을 때 옮길 것(경로로 묶인 메모리 · 무시된 상태 폴더)을 이 일이 맡는가 → 근거 RC46
- OQ6 [해결 ⟨S9⟩] — 맹점 조사의 숨은 가정 · 실패 양식 처분
- OQ7 [해결 ⟨S10⟩] — devbrew 전용 기록을 새로 만드는가, 네이티브 자리로 자리와 만든 주체를 담는가 → 근거 RC24 · RC26
- OQ8 [해결 ⟨S11⟩] — 약속을 어디에 두는가(shared 한 곳 대 지휘 문서만)
- OQ9 [해결 ⟨S13⟩] — 다른 기계 경로 확인을 어디까지 하는가
- OQ10 [열림] — 만든 주체 기록을 어디에 두는가 — 로드맵마다 있는 `## 자원` 을 넓히는가, 기계 단위 귀속 층을 새로 두는가, 레포 공용 git config 에 worktree 이름을 키로 적는가(예: `devbrew.worktree.<이름>.owner` · worktreeConfig 없이)(자리는 담지 않음) → 근거 RC11 · RC17 · RC26 · RC28 · RC32
- OQ11 [열림] — 사람이 보는 꼴 — 명령(ghq list 처럼) 하나를 두고 대시보드 화면(E1)이 같은 출력을 읽는가 → 근거 RC36 · RC39 · RC40
- OQ12 [열림] — 뿌리 키의 이름(S29)과 그 키가 기록에 없을 때 묻는 문구, devbrew 가 대신 쓸지 사용자가 칠 명령을 알려 줄지, 그리고 주인만 다르고 이름이 같은 레포가 한 기계에 겹칠 때의 처리 (owner 칸을 둘 때 넘기기로 한 세 경우 — 원격이 여럿인 포크 · 주인이나 이름이 바뀐 레포 · 원격이 없거나 GitHub 이 아닌 레포 — 는 owner 칸을 빼며 owner 를 원격 주소에서 얻을 일이 없어져 남지 않는다 — S31 · S32) → 근거 RC1 · RC43 · RC44 · RC45
- OQ13 [열림] — 이행 절차의 세부 — 메모리를 복사할지 연결(autoMemoryDirectory)할지 · 옮길 상태 폴더 목록 · 도는 세션이 끝났음을 어떻게 아는가 → 근거 RC36 · RC46 · RC47
- OQ14 [열림] — #393 과의 이음매 시점 — #393 이 먼저 나오면 기록 없이 돌고 뒤에 맞춘다 → 근거 RC9 · RC38
- OQ15 [열림] — 에픽 worktree 를 데스크톱 앱 GC · 종료 정리로부터 지킬지(잠금 · 자리) — 도구 기본 자리 결정과의 관계 → 근거 RC18 · RC48

## 1. Goal · Non-goal

- Goal: hc 로 세션을 띄울 때 어느 폴더에서 일할지를 사용자와 에이전트가 함께 알게 해, 자리를 잊는 쪽을 고친다 ⟨S14⟩
- Goal: 기계마다 workspace 뿌리를 기록에 없을 때 한 번만 묻고, 기록해 다음부터 그 자리로 간다 ⟨S1⟩
- Goal: worktree · 작업 자리를 만든 주체(세션 · 에픽 · 일)를 기록해 #393 이 거둘 때 읽게 한다 ⟨S4⟩
- Goal: 이 Mac 의 devbrew 를 ~/workspace 로 옮기는 이행 절차(메모리 · 상태 폴더 포함)를 낸다 ⟨S8⟩
- Non-goal: 위치를 한 곳으로 막는 규칙 — 레포 안 자리는 도구 기본대로 둔다 ⟨S1⟩
- Non-goal: 자리 목록을 다시 쓰는 새 devbrew 원장 · 파일 ⟨S10⟩
- Non-goal: 거두는 동작 자체 — #393 의 몫이다 ⟨S4⟩
- Non-goal: 기록된 자리를 보이는 화면 만들기 — artifact-dashboard E1 의 몫이다 ⟨S1⟩
- Non-goal: 다른 기계를 언제 쓸지 판단하기 ⟨S20⟩

## 2. 제약

- ☑ confirmed **C1** — 작업 자리 약속은 세션 · worktree 같은 작업 자리를 만드는 devbrew 의 모든 skill(hc 로 세션을 띄우는 지휘자와 worktree 를 만드는 quality-gates 같은 skill)이 따른다. ⟨S26⟩
- ☑ confirmed **C2** — 기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다. ⟨S1⟩
- ☑ confirmed **C3** — 그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다. ⟨S1⟩
- ☑ confirmed **C4** — 다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다. ⟨S1⟩
- ☑ confirmed **C5** — 워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다. ⟨S1⟩
- ☑ confirmed **C6** — 경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다. ⟨S1⟩
- ☑ confirmed **C7** — 거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다. ⟨S1⟩
- ☑ confirmed **C8** — 기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다. ⟨S1⟩
- ☑ confirmed **C9** — 이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다. ⟨S1⟩
- ☑ confirmed **D10** — 기록은 자리와 만든 주체(어느 세션 · 에픽 · 일 때문에 생겼는지)를 함께 다룬다. ⟨S2⟩
- ☑ confirmed **D11** — 거두는 동작은 #393 에 맡기고, 이 일은 그것이 읽을 기록을 만든다. ⟨S4⟩
- ☑ provisional **D12** — Claude Code 주기 청소를 정리 주체 하나로 세고, 뿌리 기록 꼴은 ghq 처럼 표준 자리를 먼저 검토한다. ⟨S5⟩
- 🗣 confirmed **C13** — 새 뿌리에 devbrew 를 새로 clone 해 새로 시작하는 devbrew 일은 거기서 하고, 지금 도는 세션은 끝나면 옮긴다. ⟨S6⟩
- ☑ confirmed **D14** — 이 Mac 의 workspace 뿌리는 ~/workspace 다(~/Downloads 아래가 아니다). ⟨S7⟩
- ☑ confirmed **D15** — 옮길 목록과 절차(메모리 · 무시된 상태 폴더)를 이 일의 산출물에 넣고, 도는 세션이 끝난 뒤 확인받고 옮긴다. ⟨S8⟩
- ☑ confirmed **D16** — 맹점 조사가 낸 위험은 모두 받아 설계에서 다룬다 — 기록 밖 워크트리의 몫을 밝히고 · 기록은 쓸 때 실제와 대조하고 · 덧붙이기로 쓰고 · 문구와 테스트를 함께 고친다. ⟨S9⟩
- 🗣 confirmed **C17** — 가능한 표준과 기존 있는 방식을 쓴다. ⟨S10⟩
- ☑ confirmed **D18** — 약속과 읽기 · 쓰기 도구는 shared 한 곳에 두고, 지휘 문서와 워크트리를 만드는 skill 은 부르는 한 줄만 둔다. ⟨S11⟩
- ☑ confirmed **D19** — 모든 걸 다 짜지 않는다 — 약속은 짧은 지침 한 곳, 자리 같은 사실은 문서에 박지 않고 네이티브에서 그때 읽고, 도구는 최소, 세부는 설계 · 구현 때 그 시점 사실로 정한다. ⟨S15⟩
- ☑ confirmed **D20** — 확인은 이 Mac 에서 실제로 하고, 다른 기계 갈래는 흉내 시험으로 하며, 서버가 붙으면 처음 쓸 때 명령마다 확인한다. ⟨S13⟩
- ☑ confirmed **D21** — 기계의 workspace 뿌리는 git 사용자 전역 설정의 키 하나에 적는다. ⟨S17⟩
- 🗣 confirmed **C22** — 다른 기계를 언제 쓸지 판단하는 일은 없던 일로 한다. ⟨S20⟩
- 🗣 confirmed **D23** — 레포 배치는 <root>/<repo> 로 하고 owner 칸은 두지 않는다. ⟨S32⟩

✎ S12 「stale되지 않도록 모든걸 다 짜지 말고」는 S15 로 풀이를 확인받았다 — 설계는 자리 · 경로 같은 사실을 문서에 박지 말고, 그때 네이티브(`git worktree list` · `git config` · `hc ls --json --all`)에서 읽는 꼴로 짠다.
✎ intent-sync 에서 확인한 두 문장 — 「다른 기계는 쓰는 것이 이로울 때 쓰라는 뜻…」 · 「다른 기계를 쓰는 판단은 … 지휘자 hc 활용 세션이 맡고 …」 — 은 그 세션이 접히고 사용자가 그 판단을 없던 일로 해서(S19 · S20) 확정 후보에서 뺐다. 다른 기계에 레포가 없을 때 한 번 묻고 받아 오는 약속(C4)은 남는다.
✎ 뿌리를 git config 전역 키에 두면(D21) devbrew 가 사용자 git 설정에 처음으로 쓰게 된다 — §5 위험 K4.
✎ C1–C9 는 intent-sync 확인 질문에서 사용자가 고른 풀이 문장이라 ☑ 로 적는다(S1 질문 전체 절의 「— 고름」 줄). C1 은 리뷰에서 범위를 넓혔다(S26 — 처음 고른 글은 「지휘자뿐 아니라 hc 로 세션을 띄우는 devbrew 의 모든 skill」).
✎ C17 은 S10 의 글자다. 「자리 목록을 다시 쓰는 새 기록을 만들지 않고, 자리는 네이티브 목록에서 읽고 만든 주체만 기록한다」는 사용자가 「2」 로 고른 반대 논거 판정 「보완」(§5 ST1)의 풀이이고 사용자의 글자가 아니다.
✎ C22 는 S19 「그냥 없던일로 하자」 와 그 범위를 좁힌 S20 을 함께 읽은 것이다. 그것이 접은 conductor-hc-leverage 세션의 일이라는 것과 이 일이 넘겨받지 않는다는 것은 그 세션의 알림을 근거로 한 모델 풀이다.
✎ 라운드 1 답의 「말해도 이 기계에서 돈다」 도 다른 기계를 언제 쓸지 판단하는 일과 함께 없던 일로 했다(S24).
✎ 사용자는 화면을 「E2의 대시보드」 몫이라고 했다. artifact-dashboard 로드맵에서 화면은 E1 몫이라(§4 RC13) §1 · §3 은 E1 으로 적었다 — 모델이 고쳐 읽은 것이다.
✎ D12 의 「ghq 처럼」은 S5 때 고른 글 그대로다. 뒤에 사용자가 ghq 는 쓰지도 고려하지도 않고 gh 같은 더 큰 곳의 표준을 따르겠다고 했다(S27) — 뿌리 기록 꼴의 기준은 git config 같은 표준 자리이고, ghq 는 선례로도 따르지 않는다.
✎ D23 은 처음에 ghq 의 키 이름과 배치를 빌렸으나(S23 · S25), 사용자가 ghq 는 쓰지 않고 gh 같은 더 큰 곳의 표준을 따르려 했다고 해서(S27) 다시 정했다. gh 와 git 에는 뿌리 폴더를 정하는 키가 없다 — 이 Mac 의 gh 2.88.1 은 설정 키가 11개이고 그 가운데 뿌리 폴더 키가 없으며, `gh repo clone <OWNER/REPO> [<directory>]` 는 폴더를 주지 않으면 지금 폴더에 `<repo>` 로 받는다. 그래서 키 이름은 설계에 맡겼다(S29). 배치는 처음에 gh 의 `OWNER/REPO` 를 따른 `<root>/<owner>/<repo>` 로 정했다가(S31), 사용자가 owner 칸을 두지 말고 `<root>/<repo>` 로 하자고 했다(S32). 이 배치가 gh 가 받을 때의 폴더 이름(`<repo>`)과 같다는 것, root 가 기계마다의 workspace 뿌리(D21 · 이 Mac 은 `~/workspace`)라서 다른 기계에서 받아 올 때(C4)도 같은 배치가 된다는 것은 모델의 풀이다. 이름이 같은 레포가 겹칠 때의 처리는 OQ12 에 남는다.

## 3. Open Questions

- OQ1 [해결 ⟨S2⟩]: 기록이 메울 빈칸 — 자리(어디)만인가, 누가 · 무엇 때문에 만들었는지도인가 — 해결: 자리와 만든 주체를 함께 다룬다(뒤에 S10 으로 고른 반대 논거 판정 「보완」이 자리는 네이티브에서 읽고 만든 주체만 기록하는 쪽으로 다듬음) → 근거 RC11
- OQ2 [해결 ⟨S6⟩]: 지금 있는 자리(이 Mac 의 ~/Downloads/devbrew)를 첫 기록으로 받는가, 새 뿌리를 권하는가 — 해결: 새 뿌리에 새로 clone 하고 도는 세션은 끝나면 옮긴다 — 뿌리는 ~/workspace(S7)
- OQ3 [해결 ⟨S4⟩]: 중첩까지 거두는 일을 착수 전인 정리 수리 PR 2(#393)와 어떻게 나누는가 — 해결: #393 이 거두고 이 일은 기록 → 근거 RC9 · RC10
- OQ4 [해결 ⟨S5⟩]: 바깥 근거(Claude Code 자체 worktree 청소 · ghq 의 뿌리 기록) 처분 — 해결: 둘 다 취함 — 뒤에 사용자가 ghq 는 쓰지도 고려하지도 않기로 했다(S27)
- OQ5 [해결 ⟨S8⟩]: 새 자리로 받을 때 옮길 것(경로로 묶인 메모리 · 무시된 상태 폴더)을 이 일이 맡는가 — 해결: 이 일에 이행 절차로 → 근거 RC46
- OQ6 [해결 ⟨S9⟩]: 맹점 조사의 숨은 가정 · 실패 양식 처분 — 해결: 모두 받아 설계에서 다룸
- OQ7 [해결 ⟨S10⟩]: devbrew 전용 기록을 새로 만드는가, 네이티브 자리로 자리와 만든 주체를 담는가 — 해결: 보완 — 만든 주체만 기록, 자리는 네이티브 목록에서 읽음, 뿌리는 git config 전역 키(S17) → 근거 RC24 · RC26
- OQ8 [해결 ⟨S11⟩]: 약속을 어디에 두는가(shared 한 곳 대 지휘 문서만) — 해결: shared 한 곳 + 진입 한 줄
- OQ9 [해결 ⟨S13⟩]: 다른 기계 경로 확인을 어디까지 하는가 — 해결: 이 Mac 실제 + 다른 기계는 흉내 시험
- OQ10: 만든 주체 기록을 어디에 두는가 — 로드맵마다 있는 `## 자원` 을 넓히는가, 기계 단위 귀속 층을 새로 두는가, 레포 공용 git config 에 worktree 이름을 키로 적는가(예: `devbrew.worktree.<이름>.owner` · worktreeConfig 없이)(자리는 담지 않음) → 근거 RC11 · RC17 · RC26 · RC28 · RC32
- OQ11: 사람이 보는 꼴 — 명령(ghq list 처럼) 하나를 두고 대시보드 화면(E1)이 같은 출력을 읽는가 → 근거 RC36 · RC39 · RC40
- OQ12: 뿌리 키의 이름(S29)과 그 키가 기록에 없을 때 묻는 문구, devbrew 가 대신 쓸지 사용자가 칠 명령을 알려 줄지, 그리고 주인만 다르고 이름이 같은 레포가 한 기계에 겹칠 때의 처리 (owner 칸을 둘 때 넘기기로 한 세 경우 — 원격이 여럿인 포크 · 주인이나 이름이 바뀐 레포 · 원격이 없거나 GitHub 이 아닌 레포 — 는 owner 칸을 빼며 owner 를 원격 주소에서 얻을 일이 없어져 남지 않는다 — S31 · S32) → 근거 RC1 · RC43 · RC44 · RC45
- OQ13: 이행 절차의 세부 — 메모리를 복사할지 연결(autoMemoryDirectory)할지 · 옮길 상태 폴더 목록 · 도는 세션이 끝났음을 어떻게 아는가 → 근거 RC36 · RC46 · RC47
- OQ14: #393 과의 이음매 시점 — #393 이 먼저 나오면 기록 없이 돌고 뒤에 맞춘다 → 근거 RC9 · RC38
- OQ15: 에픽 worktree 를 데스크톱 앱 GC · 종료 정리로부터 지킬지(잠금 · 자리) — 도구 기본 자리 결정과의 관계 → 근거 RC18 · RC48

## 4. External Landscape

- Claude Code worktree 문서 — 기본 자리는 `.claude/worktrees/<name>/` 이고 주기 청소가 오래된 하위 agent worktree 를 지우며, 사용자가 직접 건 잠금은 풀지 않고, 자리를 바꾸려면 WorktreeCreate 훅으로 생성을 통째로 대체해야 한다 «cc-worktrees» — [취함] — 청소를 정리 주체 하나로 세고, 잠금 사유에 기록하거나 생성 훅을 대체하지 않는다 (1차 · 확인 2026-12-09) [→ OQ7 · OQ15]
- ghq 는 뿌리를 git config `ghq.root` 에 두고(환경 변수가 우선 · 기본 ~/ghq) 레포 목록은 기록하지 않고 뿌리 아래를 훑어 `ghq list` 로 낸다 «ghq» — [피함] — 사용자가 ghq 는 쓰지도 고려하지도 않기로 했다(S27). 뿌리를 git config 키에 두는 꼴과 사람이 보는 꼴의 비교 재료로만 남는다 (1차 · 확인 2026-12-09) [→ OQ7 · OQ11 · OQ12]
- `git worktree list --porcelain` 은 잠긴 worktree 를 사유와 함께, 사라진 것을 prunable 로 낸다 — worktree 마다 config 를 두려면 `extensions.worktreeConfig` 가 필요하고 옛 git 은 그 레포를 거부한다 «git-worktree» — [취함] — 자리 목록의 원천으로 쓰고, worktreeConfig 는 켜지 않는다 (1차 · 확인 2026-12-09) [→ OQ7]
- AI agent 병렬 작업용 worktree 도구 worktrunk 는 자기 상태를 `.git/` 안과 `git config worktrunk.*` 에만 둔다 «worktrunk» — [중립] — 도구 메타데이터를 git 의 네이티브 자리에 두는 선례 (1차 · 확인 2026-12-09) [→ OQ7]
- 자동 메모리 자리는 git 레포에서 정해져 같은 레포의 worktree 가 함께 쓰고, `autoMemoryDirectory`(절대경로나 `~/`)로 옮길 수 있다 «cc-memory» — [취함] — 새 clone 이 메모리를 잃지 않게 하는 공식 길이다 (1차 · 확인 2026-12-09) [→ OQ13]
- `autoMemoryDirectory` 는 어느 설정 범위에서도 읽히지만, 레포가 준 설정은 작업 폴더 밖 읽기 막기 설정이 켜져 있으면 그 폴더를 쓰지 않는다 «cc-settings» — [취함] — 이행 때 어느 범위에 둘지의 제약 (1차 · 확인 2026-12-09) [→ OQ13]
- `~/Downloads` 는 macOS TCC 가 지키는 폴더다 «tcc» — [피함] — 뿌리를 그 아래에 두지 않는다 (2차 · 확인 2026-12-09) [→ OQ2]
- 프로젝트 메모리 · 대화 기록이 경로로 묶여 폴더를 옮기면 조용히 끊긴다는 사용자 보고 «issue-69752» — [중립] — 이행에서 메모리를 따로 다뤄야 하는 이유 (2차 · 확인 2026-12-09) [→ OQ5]
- EnterWorktree 가 레포 안 `.claude/worktrees/` 에 worktree 를 중첩해 편집기 마찰이 생긴다는 사용자 보고 «issue-73791» — [중립] — 도구 기본 자리가 바뀔 수 있다는 신호, 반영은 확인 못 함 (2차 · 확인 2026-12-09) [→ 없음]
- 정리 수리 설계는 쌓인 worktree 를 `git worktree list` 로 훑지 않기로 했다 — 다른 세션의 agent 와 가를 수 없어서다 «레포» — [취함] — 빠진 것은 자리가 아니라 만든 주체다 (RC11 · tmp-cleanup 설계문서 §2.3) [RC11 → OQ1 · OQ10]
- `c_orphans` 는 `git worktree list` 를 진실로 삼고 `## 자원` 을 귀속으로 겹친다 «레포» — [취함] — 자리를 원장에 다시 쓰지 않는 선례 (RC26 · plugins/spec-distill/scripts/conductor_ledger.py) [RC26 → OQ7 · OQ10]
- 하니스가 만든 agent worktree 의 잠금 사유는 모두 「claude agent agent-<id> (pid N start T)」 꼴이다 «레포» — [중립] — 네이티브 귀속은 프로세스 수준까지만 있다 (RC24 · .git/worktrees/*/locked) [RC24 → OQ7]
- 기계 상태 파일은 `<state-root>/conductor/<로드맵>/` 아래에 있어 `## 자원` 은 레포 × 로드맵 단위다 «레포» — [중립] — 기계 단위 기록으로 쓰려면 넓혀야 한다 (RC28 · plugins/spec-distill/scripts/conductor_state.py) [RC28 → OQ10]
- 다른 서버의 자리 기록은 이미 그 로드맵의 자원 줄(`<서버>:<경로>`)이다 «레포» — [중립] — 로드맵마다 따로라 줄이 지워지면 기억도 사라진다 (RC17 · plugins/spec-distill/references/conductor-remote.md) [RC17 → OQ10]
- 다른 서버 자원 줄은 둘이다 «레포» — [중립] — 기록 층을 넓힐 때 함께 볼 자리 (RC32 · plugins/spec-distill/references/conductor-remote.md) [RC32 → OQ10]
- 정리 수리 PR 2(#393)는 계획만 있고 PR 1 머지 뒤 착수한다 «레포» — [중립] — 이음매 시점이 열려 있다 (RC9 · tmp-cleanup PR 2 계획) [RC9 → OQ3 · OQ14]
- PR 2 는 지울 worktree 아래의 중첩 worktree 를 먼저 지우는 규칙을 넣을 예정이다 «레포» — [취함] — 「거둘 때 중첩까지」 는 PR 2 의 일이다 (RC10 · tmp-cleanup 설계문서 §2.3) [RC10 → OQ3]
- PR 2 Task 6 은 Agent 결과가 알려 준 worktree 경로를 읽는다 «레포» — [중립] — 만든 주체 기록이 그 입력을 넓힐 수 있다 (RC38 · tmp-cleanup PR 2 계획) [RC38 → OQ14]
- 지휘 동기화는 이미 `hc ls --json --all` 을 부른다 — 이 Mac 에서 세션마다 cwd 와 live · finished 상태가 나온다 «레포» — [취함] — 세션의 작업 자리와 끝남을 네이티브로 안다 (RC36 · plugins/spec-distill/scripts/conductor_sync.py) [RC36 → OQ11 · OQ13]
- 대시보드 E1 은 다른 에픽에서 받는 것이 없고 CLI JSON 을 읽기를 권한다 «레포» — [취함] — 사람이 보는 명령의 출력을 화면도 읽게 한다 (RC39 · artifact-dashboard E1.md §7) [RC39 → OQ11]
- `roadmap_status.py --json` 이 JSON 을 내는 명령의 선례다 «레포» — [중립] — 보는 명령의 꼴 재료 (RC40 · plugins/spec-distill/scripts/roadmap_status.py) [RC40 → OQ11]
- 지휘 문서의 다른 서버 자리는 「다시 묻지 않고 같은 경로로 간다」 이다 «레포» — [중립] — 「기록에 없을 때 묻는다」(C3)로 바뀔 문구다 (RC1 · plugins/spec-distill/references/conductor-remote.md) [RC1 → OQ12]
- git config 는 「--get」 꼴만 부르는 가드가 있다 «레포» — [중립] — 뿌리 키를 쓰려면 이 가드 밖에 쓰는 길이 따로 필요하다 (RC43 · plugins/spec-distill/scripts/conductor_branch.py) [RC43 → OQ12]
- 기계 전체 값의 devbrew 자리는 사용자 설정 `~/.claude/devbrew.md` 다 «레포» — [중립] — 뿌리 자리 비교에서 고르지 않은 쪽 (RC44 · shared/settings/repo_defaults.py) [RC44 → OQ12]
- 사람에게 묻는 질문의 규칙은 plain-language 한 곳에 있다 «레포» — [취함] — 뿌리를 묻는 문구가 따를 정본 (RC45 · shared/style/plain-language.md) [RC45 → OQ12]
- 메모리 자리는 git 레포에서 나와 새 clone 은 다른 키를 갖는다 «레포» — [중립] — 이행에서 메모리를 잇는 법이 열려 있다 (RC46 · 상태 파일 조사 6) [RC46 → OQ5 · OQ13]
- worktree 키 폴더 45개 가운데 메모리를 가진 것이 없다 «레포» — [중립] — worktree 세션은 본 checkout 키의 메모리를 쓴다 (RC47 · 상태 파일 조사 6) [RC47 → OQ13]
- worktree 홈은 `.claude/worktrees/` 상수다 «레포» — [중립] — 도구 기본 자리를 레포가 이미 따른다 (RC18 · shared/settings/repo_defaults.py) [RC18 → OQ15]
- 지휘자의 hc 세션 작업 자리는 에픽 worktree 의 절대경로로 정해진다 «레포» — [중립] — 이 Mac 안에서는 이미 묻지 않고 정한다 (RC5 · plugins/spec-distill/references/conductor-dispatch.md) [RC5 → 없음]
- 화면은 artifact-dashboard 의 E1 몫이다 «레포» — [중립] — C8 의 대상 확인 (RC13 · artifact-dashboard roadmap.md) [RC13 → 없음]
- E2 · E5 가 이 일이 고칠 지휘 문서를 경로 예약에 두고 있다 «레포» — [중립] — 같은 파일을 여럿이 고친다 (RC14 · artifact-dashboard roadmap.md) [RC14 → 없음]

## 5. 기각 · Blind Spots

- 기각 — 자리 목록을 다시 쓰는 새 devbrew 파일 · 원장, 잠금 사유에 귀속 적기, extensions.worktreeConfig, WorktreeCreate 훅 → 이중 장부 · 청소 차단 · 레포 형식 변경 · 생성 대체 — verdict: refined — ST1 — 부착 6/6
- 기각 — 이 Mac 의 뿌리를 `~/Downloads/workspace` 로(S3) → TCC 보호 폴더라 권한 회수 때 함께 막혀 `~/workspace` 로 바꿨다(S7)
- 기각 — 뿌리 키와 레포 배치를 ghq 의 방식(`ghq.root` · `<root>/<host>/<owner>/<repo>`)으로 빌리기(S23 · S25) → ghq 는 쓰지 않고 그 사용자도 고려하지 않으며, 따르려던 것은 gh 같은 더 큰 곳의 표준이었다(S27)
- 기각 — 레포 배치에 owner 칸을 두기(`<root>/<owner>/<repo>` — S31) → 사용자가 owner 칸을 두지 말고 `<root>/<repo>` 로 하자고 했다(S32)
- 기각 — 뿌리를 devbrew 사용자 설정 `~/.claude/devbrew.md` 에 적기 → devbrew 밖 도구와 사람이 바로 알 수 있게 git 사용자 전역 설정 키를 골랐다(S17)
- 기각 — 원래: hc 를 부르는 지휘 문서는 둘이라는 조사 주장 / 재결정: C1 을 작업 자리를 만드는 devbrew 의 모든 skill 로 넓혔다(S26) — hc 를 쓰는 skill 만으로는 고르지 않은 「지휘자만」과 같아진다 / 근거: RC7 반증 — conducting-resume.md 까지 셋이고, 셋 다 epic-conductor 문서라 「hc 를 쓰는 skill 은 하나」 는 맞다 [RC7 → 없음]
- 위험 K1 — 숨은 가정: 새 자리로 clone 하면 경로 키로 묶인 자동 메모리 · 세션 기록이 따라오지 않는다 — «issue-69752» · 본체 확인(memory 157개 파일)
- 위험 K2 — 숨은 가정: ~/Downloads/workspace 는 여전히 macOS TCC 보호 폴더 안이다 — «tcc»
- 위험 K3 — 숨은 가정: skill 이 남기는 기록은 하니스가 만드는 agent-* worktree(74%)를 덮지 못한다 — «cc-worktrees»
- 위험 K4 — 숨은 가정: devbrew 는 지금 git config 를 읽기만 하고(「--get 꼴만」 가드) devbrew 키가 하나도 없다 — 뿌리 키(S17)는 devbrew 가 사용자 git 설정에 쓰는 첫 자리가 된다 — RC43 (plugins/spec-distill/scripts/conductor_branch.py#git config 는 읽는 꼴만 부른다) [RC43 → OQ12]
- 위험 K5 — 실패 양식: Claude Code 주기 청소가 기록과 실제를 어긋나게 한다 — «cc-worktrees»
- 위험 K6 — 실패 양식: 원격 지시서의 옛 두 문구를 락이 고정해 바꾸면 RED, 안 바꾸면 약속이 공허 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh — RC22 [RC22 → 없음]
- 위험 K7 — 실패 양식: 같은 기계 여러 세션이 한 기록을 동시에 고쳐 줄이 사라진다 — «cc-worktrees»
- 위험 K8 — 실패 양식: 「같은 경로」 유도가 이 Mac 의 ~/Downloads 자리를 서버 기본값으로 번지게 한다 — plugins/spec-distill/references/conductor-remote.md — RC20 [RC20 → 없음]
- 위험 K9 — 실패 양식: Claude Code 주기 청소 · 데스크톱 앱 정리가 `.claude/worktrees/` 안을 지우는 주체가 문서보다 많다 — 도구 기본 자리에 둔 에픽 worktree 도 그 대상일 수 있다 — RC48 (`.claude/worktrees` 밖 `git worktree add` 는 남긴다는 문서 구절) [RC48 → OQ15]

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):
~~~~
    ## 1. 원문
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09
    
    hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음 hc 다른 머신이나 서버 잘 사용안하는거 같음
    그리고 worktree나 작업관련해 만드는 자리를 한 곳으로 정함 workspace같은거, 서버 곳곳에 흩어져 있으면 정리도 어렵고 관리도 어려움, 위치의 경우 특정 위치로 한정하라는게 아니라 경로를 알 수 있게 하라는거야 각각 네이티브하게 지정된 위치(예를 들어 .claude) 같은곳에 잘 위치했음 좋겠는거지 작업은 workspace 폴더 아래서 했음 좋겠는거고 이렇게 위치를 제약하는게 아니라 약속을 하는거야
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 1 의 답
    
    위 말들이 제약이 될까 해서 이야기하는데 쓰면 좋으면 썼음 좋겠어 단순히
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 2 의 답
    
    2, 다만 거두는 방식의 경우 지금 이슈를 잡아 돌고 있는 세션도 있고 기존에 만든거도 있으니 잘 사용해서 갈라지지 않게 해줘 하나를 잘 만들라는거야 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 2 의 답
    
    1, 다만 거기서 더 개선할 부분 개선 이어서 하라하고 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 3 의 답
    
    2, 지휘자 밖에서 다른 기계를 쓰는거 등 그 세션에서 하라고 해 devbrew 전체 몸에 대해서, 너는 너의 일에 집중하자 그리고 같이 계속 소통해서 맞추고 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 3 의 답
    
    1, 놓치지 않기 위함이야 누수 수리에서 이슈 하나 올렸자나 거기서는 지우는쪽을 고쳤을 거고 우리는 그 위치를 잊는쪽을 고치는거야 그리고 E2의 대시보드의 경우는 그거를 보여주는쪽까지 포함해서 그리고 더 성능 높은 모델이 기안을 하는거고 
~~~~
~~~~
    ## 2. 질문 전체
    
    ### 라운드 1
    
    - 물은 것: 작업 자리 약속(workspace)을 누가 지켜야 하나요?
      - 선택지: devbrew 전체 / 지휘자만 / devbrew 밖까지
      - 당신이 답한 것 (라벨): devbrew 전체
    - 물은 것: hc 로 세션을 띄울 때 어느 폴더에서 일할지 언제 물어야 하나요? (지금 지휘 문서는 「다시 묻지 않고 같은 경로로 간다」)
      - 선택지: 모를 때 한 번 / 띄울 때마다 / 새 기계 · 새 레포일 때
      - 당신이 답한 것 (라벨): 모를 때 한 번
    - 물은 것: 「hc 가 다른 머신이나 서버를 잘 안 쓴다」는 어떤 장면인가요? 바라는 동작에 가까운 것을 모두 고르세요.
      - 선택지: 기계를 묻지 않는다 / 먼저 권하지 않는다 / 말해도 이 기계에서 돈다
      - 당신이 답한 것 (라벨 · 적음): 기계를 묻지 않는다, 먼저 권하지 않는다, 말해도 이 기계에서 돈다, 위 말들이 제약이 될까 해서 이야기하는데 쓰면 좋으면 썼음 좋겠어 단순히
    - 물은 것: workspace 폴더에는 무엇을 두나요? (워크트리 · 상태처럼 도구가 정한 자리는 그대로 둔다는 전제)
      - 선택지: 레포들을 둔다 / 레포 밖 작업물도
      - 당신이 답한 것 (라벨): 레포들을 둔다
    
    ### 라운드 2
    
    - 확인 질문: 라운드 1 의 풀이
      - 내가 읽은 것: 「작업 자리 약속은 지휘자뿐 아니라 hc 로 세션을 띄우는 devbrew 의 모든 skill 이 따른다.」 — 고름
      - 내가 읽은 것: 「그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다.」 — 고름
      - 내가 읽은 것: 「다른 기계는 쓰는 것이 이로울 때 쓰라는 뜻이고, 기계를 묻고 · 권하고 · 말한 기계에서 끝내는 것은 예시이지 매번 거쳐야 할 절차가 아니다.」 — 고름
      - 내가 읽은 것: 「기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다.」 — 고름
    - 물은 것: hc 로 다른 기계에 띄우려는데 그 기계의 workspace 에 이 레포가 없으면 어떻게 할까요? (지금 지휘 문서는 멈추고 알린다)
      - 선택지: 받아 온다 / 묻고 받는다 / 멈추고 알린다
      - 당신이 답한 것 (라벨): 묻고 받는다
    - 물은 것: 이번 일에 「정리 · 관리」까지 넣을까요?
      - 선택지: 약속까지만 / 거두기까지
      - 당신이 답한 것 (적음): 2, 다만 거두는 방식의 경우 지금 이슈를 잡아 돌고 있는 세션도 있고 기존에 만든거도 있으니 잘 사용해서 갈라지지 않게 해줘 하나를 잘 만들라는거야
    - 물은 것: artifact-dashboard 로드맵의 E2(herdr 필수화, 시작 전)가 이 일이 고칠 지휘 문서를 맡고 있습니다. 이 일을 어떻게 둘까요?
      - 선택지: 따로 간다 / E2 에 합친다
      - 당신이 답한 것 (적음): 1, 다만 거기서 더 개선할 부분 개선 이어서 하라하고
    
    ### 라운드 3
    
    - 확인 질문: 라운드 2 의 풀이
      - 내가 읽은 것: 「다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다.」 — 고름
      - 내가 읽은 것: 「거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다.」 — 고름
      - 내가 읽은 것: 「이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다.」 — 고름
    - 물은 것: 오늘 다른 세션의 「지휘자 hc 활용」 회의가 「지휘자가 스스로 어느 머신에 보낼지 고른다」를 정했습니다. 이 일은 「다른 기계를 쓰면 좋으면 쓴다」를 어디까지 맡을까요?
      - 선택지: devbrew 전체 몫 / 자리만
      - 당신이 답한 것 (적음): 2, 지휘자 밖에서 다른 기계를 쓰는거 등 그 세션에서 하라고 해 devbrew 전체 몸에 대해서, 너는 너의 일에 집중하자 그리고 같이 계속 소통해서 맞추고
    - 물은 것: 워크트리 안에서 또 워크트리를 만들면 지금은 그 안의 .claude/worktrees 에 생깁니다(예: artifact-dashboard 안의 status-board-skeleton). 이것을 어떻게 할까요?
      - 선택지: 본 레포 한 곳으로 / 도구 기본대로
      - 당신이 답한 것 (라벨): 도구 기본대로
    - 물은 것: 「경로를 알 수 있게」는 누가 알아야 하나요?
      - 선택지: 나와 에이전트 / 에이전트만
      - 당신이 답한 것 (적음): 1, 놓치지 않기 위함이야 누수 수리에서 이슈 하나 올렸자나 거기서는 지우는쪽을 고쳤을 거고 우리는 그 위치를 잊는쪽을 고치는거야 그리고 E2의 대시보드의 경우는 그거를 보여주는쪽까지 포함해서 그리고 더 성능 높은 모델이 기안을 하는거고
    
    ### 라운드 4
    
    - 확인 질문: 라운드 3 의 풀이
      - 내가 읽은 것: 「다른 기계를 쓰는 판단은 지휘자 밖(devbrew 전체 몫)까지 지휘자 hc 활용 세션이 맡고, 이 일은 작업 자리 약속에 집중하며 그 세션과 계속 소통해 맞춘다.」 — 고름
      - 내가 읽은 것: 「워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다.」 — 고름
      - 내가 읽은 것: 「경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다.」 — 고름
      - 내가 읽은 것: 「기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다.」 — 고름
~~~~
- **S2** ☑ 선택 (R1 답):
  > "자리와 만든 주체 (권장) — 자리 기록에 어디 있는지와 어느 세션 · 에픽 · 일 때문에 생겼는지를 함께 담는다"
- **S3** 🗣 발화 (R1 답):
  > "부모 아래 workspace라는 폴더 만들고 거기를 뿌리로 잡자 "
- **S4** ☑ 선택 (R1 답):
  > "#393 이 거두고 여기는 기록 (권장) — 거두는 동작은 #393 에 맡기고 이 일은 그것이 읽을 기록(자리 · 만든 주체)을 만든다"
- **S5** ☑ 선택 (R1 답):
  > "둘 다 취함 — Claude Code 주기 청소를 정리 주체 하나로 세고, 뿌리 기록 꼴은 ghq 처럼 표준 자리(git config 등)를 먼저 검토한다"
- **S6** 🗣 발화 (R2 답):
  > "거기에 깃 클론하고 새로 시작하는 devbrew 관련은 거기서 하면 되지 않을까? 메모리나 다른거 옮길거가 있어 그럴까 지금 돌고 있는 세션은 끝나면 옮길거고 "
- **S7** ☑ 선택 (R3 답):
  > "~/workspace — 새 뿌리를 홈 바로 아래 ~/workspace 에 둔다(S3 의 ~/Downloads/workspace 를 TCC 근거로 바꿈)"
- **S8** ☑ 선택 (R3 답):
  > "이 일에 이행 절차로 (권장) — 옮길 목록과 절차(메모리 복사나 연결 · 상태 폴더)를 이 일의 산출물에 넣고 도는 세션이 끝난 뒤 확인받고 옮긴다"
- **S9** ☑ 선택 (R3 답):
  > "모두 받아 설계에서 다룸 (권장) — 기록 밖 워크트리의 몫을 밝히고 · 기록은 쓸 때 실제와 대조 · 덧붙이기로 쓰고 · 문구와 테스트를 함께 고친다"
- **S10** 🗣 발화 (R4 답):
  > "2, 그래 가능한 표준과 기존 있는 방식 쓰는게 좋아 "
- **S11** ☑ 선택 (R5 답):
  > "shared 한 곳 + 진입 한 줄 (권장) — 약속과 읽기 · 쓰기 도구를 shared 에 하나로, 지휘 문서와 워크트리를 만드는 skill 은 부르는 한 줄만"
- **S12** 🗣 발화 (R5 답):
  > "1, 그리고 stale되지 않도록 모든걸 다 짜지 말고 이해하지?"
- **S13** ☑ 선택 (R5 답):
  > "이 Mac + 흉내 시험 — 이 Mac 에서 실제로, 다른 기계 갈래는 로컬 흉내 시험으로 확인하고 서버가 붙으면 처음 쓸 때 명령마다 확인"
- **S14** ☑ 선택 (R5 답):
  > "그대로 — 뿌리 문제는 「우리는 그 위치를 잊는쪽을 고치는거야」 · 「hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음」"
- **S15** ☑ 선택 (R6 답):
  > "맞다 — 「모든 걸 다 짜지 말고」 = 약속은 짧은 지침 한 곳 · 자리 같은 사실은 문서에 박지 않고 네이티브에서 그때 읽음 · 도구는 최소 · 세부는 설계 · 구현 때 그 시점 사실로"
- **S16** ☑ 선택 (R6 답):
  > "맞다 — 설계로 넘길 열린 질문 다섯(OQ10–OQ14)"
- **S17** ☑ 선택 (R8 답):
  > "git config 전역 키 (권장) — 이 기계의 workspace 뿌리를 git 사용자 전역 설정의 키 하나에 적는다(devbrew 사용자 설정 파일이 아니라)"
- **S18** ☑ 선택 (R8 답):
  > "멈추고 brief 로 (권장) — 남은 빈 곳(autoMemoryDirectory 실측 · 귀속 층 두 안 재대조 · 에픽 worktree 보호)은 열린 질문으로 설계 · 구현 때"
- **S19** 🗣 발화 (R9 답):
  > "그냥 없던일로 하자"
- **S20** 🗣 발화 (R9 답):
  > "아니 저쪽 세션에서 하던일 다른 기계 사용 시점 판단"
- **S21** ☑ 선택 (R10 답):
  > "고친다 — git config 후보 추가"
- **S22** 🗣 발화 (R10 답):
  > "1, ghq가 gh 이거 말하는거지? "
- **S23** ☑ 선택 (R10 답):
  > "고친다 — ghq.root 와 배치 따름"
- **S24** ☑ 선택 (R10 답):
  > "고친다 — 함께 없던 일"
- **S25** 🗣 발화 (R10 답):
  > "ghq의 방식을 차용하도록 하자 "
- **S26** ☑ 선택 (R11 답):
  > "고친다 — C1 을 넓힘"
- **S27** 🗣 발화 (R12 답):
  > "ghq는 안쓸거야 그 사용자를 고려하지도 않을거고 그러니 그걸 전재로 다시 생각해, 나는 gh같이 더 큰곳의 표준을 따르려 했던거야"
- **S28** 🗣 발화 (R13 답):
  > "1, 그래서 저 오너에다가 이름을 다르게 넣겠다는거지? 그런데 저게 그 용도의 값인가? owner가 혼용될거 같은데 지금 같은 계정 이름이 아니라 "
- **S29** ☑ 선택 (R13 답):
  > "설계에 통째로 맡김"
- **S30** 🗣 발화 (R14 답):
  > "1, 저 형식으로 다른 위치에 두겠다는거인가? 원격과 혼용은 안되는지 생각해봐"
- **S31** ☑ 선택 (R15 답):
  > "정하고 세 경우는 넘김"
- **S32** 🗣 발화 (R16 답):
  > "1, 저게 경로를 정하는거였구나 owner는 두지말자 root repo로 하고 여기서 root가 사용자가 정한 위치인거지? 나는 저게 에이전트가 만든걸 추적하는데 쓰이는줄 알았는데 그건 어떻게 되었어"
- **S33** ☑ 선택 (R17 답):
  > "현재 변경 유지"
- **S34** ☑ 선택 (R17 답):
  > "현재 변경 유지"
- **S35** ☑ 선택 (R17 답):
  > "현재 변경 유지"
- **S36** ☑ 선택 (R17 답):
  > "현재 변경 유지"
- **S37** ☑ 선택 (R18 답):
  > "열지 않음"

## 7. Next Action

이 brief 를 context 로 `superpowers:brainstorming` 을 부른다 → `-design.md` 작성 · 커밋 → 그 설계문서 경로로 `spec-distill:spec-review` → 승인 게이트에서 진행을 고른 뒤 `superpowers:writing-plans`.

✎ 설계가 먼저 정할 것은 §3 의 열린 질문 여섯이다. 「모든 걸 다 짜지 않는다」(D19)에 따라 세부는 그 시점의 사실로 정한다.

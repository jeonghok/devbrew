---
type: context-audit
payload: 2026-12-09-hc-workspace-convention-brief-context.md
created_at: 2026-12-09
session_id: f80ca2f0-08a1-4f9d-aba6-ad5452529b5e
source: spec-distill context-build
---

# hc 작업 자리 약속 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — @S14 — 사용자 원문 「우리는 그 위치를 잊는쪽을 고치는거야」 · 「hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음」 그대로
- floor:landscape — closed — @S5 — 외부 근거(Claude Code worktree 청소 · ghq 뿌리 기록) 처분: 둘 다 취함
- floor:skepticism — closed — @S10 — ST1 보완(refined): 만든 주체만 기록 · 자리는 네이티브에서 읽음 · 뿌리는 git config 키
- floor:blind_spot — closed — @S9 — 숨은 가정 · 실패 양식 모두 받아 설계에서 다룸 · @S7 — TCC 근거로 뿌리를 ~/workspace 로
- floor:open_questions — closed — @S16 — 열린 질문 OQ10–OQ14 목록 확인
- derived:internal_research — closed — coverage-mapper 첫 dispatch 가 repo_claims 를 냈다(조사 1); @S4 — 레포 주장(RC8–RC10 정리 수리 PR 1/PR 2 경계) 처분
- derived:record_scope — closed — 기록이 메울 빈칸 — 위치(어디)인가 귀속(누가 만들었나)도인가 · 있는 기록(자원 줄 · git worktree 목록)을 넓히는가(조사 1 RC11 RC12 RC17); @S2 — 기록은 자리와 만든 주체를 담는다
- derived:cleanup_actors — closed — 정리 길 하나 — 이미 도는 정리 주체 전수(Claude Code 주기 청소 · ledger cleanup · PR 2 중첩 정리 · TTL-GC · 다른 서버 거두기)(조사 1); @S5 — Claude Code 주기 청소를 정리 주체로 센다 · @S4 — 거두는 주체는 #393 의 지휘 정리
- derived:cleanup_seam — closed — 정리 수리 이음매는 PR 1(#392)/PR 2(#393, 착수 전) 갈라 본다(조사 1 RC8 RC9 RC10); @S4 — 거두기는 #393, 이 일은 기록
- derived:file_overlap_locks — closed — 같은 파일을 E2 · E5 · PR 2 · 이 일이 예약 · 바꿀 문구를 테스트가 리터럴로 고정(조사 1 RC4 RC14); @S9 — 원격 지시서 문구와 테스트 락을 함께 고친다
- derived:scope_reality — closed — 「hc 로 띄우는 모든 skill」은 지금 epic-conductor 하나 — 약속을 어디에 둘지(조사 1 RC7); @S11 — shared 한 곳 + 진입 한 줄 · @S12 — 모든 걸 다 짜지 않는다
- derived:verifiability — closed — 다른 기계 경로를 재 볼 대상이 없음(조사 1 RC3); @S13 — 이 Mac 실제 + 다른 기계는 흉내 시험
- derived:current_placement — closed — 지금 자리(이 Mac 의 레포가 ~/Downloads 아래)를 첫 기록으로 받는가(조사 1); @S6 — 새 뿌리에 clone 해 새 일은 거기서, 도는 세션은 끝나면 옮김 · @S7 — 뿌리는 ~/workspace · @S8 — 이행 절차를 이 일에 넣음

## 2. Budget

agent dispatch 7 은 조사 장치 5 와 포화 판정자 2 다. 조사 원문은 상태 파일(같은 줄기의 `.state.md`)에 번호 순으로 있다.

- 질문 라운드: 9 · agent dispatch: 7 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 5/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 1 · 만든 조사 1 · 본체 직접 2)
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S18) — 마지막 판정 아직

## 3. Steelman 원문

#### ST1 — devbrew 전용 기록 대 네이티브 자리
- dispatch 입력: goal = intent-sync 라운드 4 답 원문(「1, 놓치지 않기 위함이야 … 우리는 그 위치를 잊는쪽을 고치는거야 …」) · 전제 P1–P9(P1 · P2 · P3 · P9 원문 · intent-sync 확인, P4 S2, P5 S4, P6 S5, P7 S6–S8, P8 S9) · 제약 = 원 요청과 intent-sync 직접 친 답 전부 + S2–S9
- trigger: 기존 사용자 제약(「네이티브하게 지정된 위치」 · 「제약이 아니라 약속」)과의 충돌 + landscape 모순(git worktree 목록 · lock 사유 · git config · Claude Code 관리가 이미 자리 · 귀속을 담을 수 있음)
- builder 출력(verbatim):

```yaml
case_for_alternative:
  statement: "새 devbrew 파일 · 원장을 만들지 않는다. 자리는 네이티브 목록에서 그때그때 읽고, 레포 밖 뿌리는 git config 키에 둔다. 만든 주체는 네이티브 기록이 이미 담는 만큼 읽어 쓰고, 빈 부분만 있는 원장(`## 자원`)에 붙인다."
  strongest: "목적은 「놓치지 않기」다. 이 기준에서 가장 놓치기 어려운 기록은 대상 자체에 붙어 있다가 대상과 함께 사라지는 기록이다. `git worktree list --porcelain` 은 중첩 · 하니스 agent-* · 다른 세션이 만든 것까지 모든 worktree 를 빠짐없이 낸다. 잠긴 worktree 는 사유도 함께 나온다. 이 레포의 하니스 잠금 사유는 이미 「claude agent agent-<id> (pid N start <때>)」 꼴로 만든 프로세스를 적고 있다(RC20). 하니스가 만든 worktree 는 74% 인데 skill 이 남기는 기록으로는 못 덮는다. 네이티브 목록은 그것까지 덮는다. 뿌리는 ghq 의 선례대로 `git config` 의 키 하나로 둔다. 레포 목록도 기록하지 않고 뿌리 아래를 훑어서 낸다. 이렇게 하면 장부가 하나뿐이라 어긋남 · 동시 쓰기 · 옮긴 뒤 낡은 경로라는 실패 양식(P8)이 애초에 생기지 않는다. worktrunk 도 자기 상태를 `.git/` 와 `git config worktrunk.*` 에만 둔다. 사용자 원문 「네이티브하게 지정된 위치」 · 「하나를 잘 만들라」와 가장 가깝다."
case_for_current:
  strongest: "네이티브 자리는 P4 의 「만든 주체」를 «어느 세션 · 에픽 · 일» 수준으로 담지 못한다. 담게 만들면 다른 것이 깨진다. (1) 잠금 사유는 Claude Code 가 쓰는 칸이다. 그 프로세스가 끝나면 주기 청소가 잠금을 푼다. 그러면 그나마 있던 pid 귀속도 사라진다. devbrew 가 직접 잠금을 걸어 사유를 적으면 「The sweep never releases a lock you set yourself」 때문에 네이티브 청소가 그 worktree 를 영원히 건너뛴다. P6 에서 정리 주체 하나로 세기로 한 그 청소를 끄는 셈이다. (2) worktree 마다 따로 두는 git config 는 `extensions.worktreeConfig` 를 켜야 쓸 수 있다. 이것은 레포 형식을 바꾸고, 옛 git 이 그 레포를 거부한다. (3) 임시 폴더 · relay 파일 · 다른 서버의 `<서버>:<경로>` 는 git 목록에 아예 들어가지 않는다. (4) `## 자원` 은 로드맵마다 따로 있다. 줄을 지우면 기억도 함께 사라진다(RC17). 정리 수리(#393)가 쌓인 worktree 를 못 거둔 이유는 자리가 아니라 귀속을 몰라서였다(RC11). 따라서 기계 단위로 귀속을 적는 기록이 있어야 #393 이 읽을 것이 생긴다(P5)."
premise_refutation:
  hits: []
premise_list_challenge: "전제 목록에 빠진 것이 둘 있다. (a) 「자리」의 진실 원천이 무엇인지 정하지 않았다. P4 는 기록이 자리와 만든 주체를 «담는다»고만 한다. 그래서 새 기록이 자리 목록을 다시 쓰는 것(git worktree 목록과 이중 장부)인지, 네이티브 목록에 귀속만 덧씌우는 것인지가 열려 있다. 레포에는 이미 뒤쪽 꼴이 있다. `c_orphans` 는 `git worktree list` 를 진실로 삼고 `## 자원` 을 귀속으로 겹친다(RC22). 전제로 「자리는 네이티브 목록에서 읽고, 기록은 네이티브가 못 담는 귀속만 담는다」를 두어야 한다. 사용자 원문 「갈라지지 않게 … 하나를 잘 만들라」는 거두는 길에 대해 한 말이다. 그래도 같은 논리가 기록에도 걸린다. (b) 이미 있는 귀속 기록 둘이 전제에 없다. 로드맵별 `## 자원`(종류 · 경로 · 에픽 · 용도 · 만든 때, RC21)과 하니스의 잠금 사유(RC20)다. P4 · P8 은 이 둘과의 관계(넓혀 쓰는가, 새로 만드는가)를 말하지 않는다. 그 밖에 P7 의 옮김(~/workspace 로 새로 clone)은 경로를 열쇠로 쓰는 모든 기록을 낡게 만든다. 새 devbrew 기록도 `## 자원` 도 같다. 이 비용도 전제에 드러나지 않는다. 이 입력은 처음 받았다(반복 아님)."
recommendation: refined
refined_takes: "만든 주체(세션 · 에픽 · 일) 귀속은 기록한다. 네이티브는 이것을 pid 수준까지만 담고, 그것도 청소 때 풀려 사라지기 때문이다. 기계 단위의 workspace 뿌리는 ghq 처럼 사용자 전역 `git config` 키 하나로 둔다(P6 · P9). 뿌리가 없을 때만 묻고, 그 답을 그 키에 적는다. #393 이 읽을 귀속 정보를 남긴다(P5). 다른 서버 · git 밖 자원(임시 · relay · `<서버>:<경로>`)도 귀속 기록 대상에 넣는다."
refined_drops: "자리 목록을 다시 쓰는 새 파일 · 새 원장은 버린다. worktree 의 «어디»는 늘 `git worktree list --porcelain` 에서 읽는다(중첩 · 하니스 잠금 사유 포함). 레포의 «어디»는 뿌리 아래를 훑어서 낸다. 귀속은 네이티브 목록 위에 경로를 열쇠로 덧씌우는 층으로만 둔다. 가능하면 `## 자원` 을 넓히는 꼴로, 새로 만들더라도 자리의 진실은 담지 않는다. devbrew 귀속을 `git worktree lock --reason` 에 적지 않는다. 사용자 잠금이 되어 Claude Code 주기 청소를 막기 때문이다. `extensions.worktreeConfig` 를 켜지 않는다. 레포 형식이 바뀌기 때문이다. WorktreeCreate 훅으로 생성을 대체하지 않는다."
evidence:
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: current
    claim: "Claude Code 는 agent · 배경 세션 worktree 에 `git worktree lock` 을 건다. 주기 청소는 끝난 프로세스의 Claude Code 잠금을 풀지만 「The sweep never releases a lock you set yourself with `git worktree lock`」. 그래서 devbrew 가 잠금 사유에 귀속을 적으면 네이티브 청소 대상에서 영구히 빠진다. 반대로 Claude Code 가 적은 잠금 사유(귀속)는 청소 때 사라진다."
    touches: [P6, P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "기본 자리는 `.claude/worktrees/<name>/` 이다. 주기 청소는 `.claude/worktrees/` 밖에 `git worktree add` 로 만든 것은 남긴다. 자리를 바꾸려면 「Configure a `WorktreeCreate` hook to replace the default `git worktree` logic entirely」 해야 한다. 그래서 생성 시점에 devbrew 가 하니스 worktree 를 기록하려면 생성을 통째로 대체해야 하고, 그 대가가 크다."
    touches: [P2, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: alternative
    claim: "Claude Code 가 git 으로 만든 worktree 에 들어가고 나오면 transcript 가 따라간다. 세션의 worktree 묶음(binding)과 그 해제도 transcript 에 적힌다. «어느 세션이 어느 worktree 에»의 연결은 네이티브로 이미 남는다. 다만 에픽 · 일 수준은 아니다."
    touches: [P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://git-scm.com/docs/git-worktree"
    supports: both
    claim: "`list --porcelain` 은 잠긴 worktree 를 `locked <사유>` 로 내고 사라진 것을 `prunable` 로 낸다. 자리 목록의 네이티브 원천이다. worktree 마다 따로 두는 config 는 `extensions.worktreeConfig` 를 켜야 하는데, 「Older Git versions will refuse to access repositories with this extension」. 귀속 칸으로 쓰기에는 레포 형식을 바꾸는 비용이 있다."
    touches: [P4, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/x-motemen/ghq"
    supports: alternative
    claim: "ghq 는 뿌리를 git config `ghq.root` 에 둔다. 값은 여럿일 수 있고 마지막 값이 주 뿌리다. 환경 변수 `GHQ_ROOT` 가 가장 우선이다. 기본값은 ~/ghq 다. 레포 목록은 기록하지 않고 뿌리 아래를 훑어서 낸다(`ghq list`). 기계별 뿌리를 새 파일 없이 표준 자리에 두는 선례다."
    touches: [P6, P9]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://docs.rs/crate/worktrunk/0.45.0/source/docs/static/faq.md"
    supports: alternative
    claim: "AI agent 병렬 작업용 worktree 관리 도구 worktrunk 는 자기 상태를 `.git/` 안(`git config worktrunk.*` 키 · `.git/wt/`)에만 둔다. 「No files outside `.git/`, config directories, or worktree directories」 · 「No modifications to `~/.gitconfig`」. 도구 메타데이터를 git 의 네이티브 자리에 두는 선례다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
repo_claims:
  - id: RC20
    path: ".git/worktrees/agent-a12506e61b9b604b2/locked (본 checkout /Users/jeonghokim/Downloads/devbrew 기준)"
    anchor: "claude agent agent-a12506e61b9b604b2 (pid 26612 start Thu Dec  3 10:35:32 2026)"
    line: 1
    claim: "하니스가 만든 agent-* worktree 의 잠금 사유에는 이미 만든 주체가 프로세스 수준(agent id · pid · 시작 시각)으로 적혀 있다. 확인한 15개 모두 이 꼴이다. pid 7311 · 26612 두 세션, 12-03 시작. 6일이 지났는데도 잠금이 남아 있다. 네이티브 귀속은 있지만 세션 · 에픽 · 일 수준이 아니다. 청소가 언제 돌아 풀지도 기대에 맞지 않을 수 있다."
    touches: [P4, P8]
    decides: [OQ7]
  - id: RC21
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def add_resource — 「`## 자원` 에 한 줄을 더한다 — 칸은 `종류 · 경로 · 에픽 · 용도 · 만든 때`.」"
    line: 870
    claim: "지휘자가 만드는 자원의 «자리와 만든 주체» 기록은 이미 있다. 로드맵마다 있고, 표지를 쥔 세션만 쓴다. 새 devbrew 기록을 만들면 이 원장과 범위가 겹친다."
    touches: [P4]
    decides: [OQ7]
  - id: RC22
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_orphans — 「known = {str(Path(r[\"경로\"]).resolve()) for r in load(root, a.roadmap)[\"자원\"]}」 · 「stray = [w for w in items[1:] if w[\"path\"] not in known]」"
    line: 1032
    claim: "레포는 이미 «자리는 `git worktree list`(worktrees()) 가 진실, 귀속은 `## 자원` 이 덧씌움» 꼴을 쓴다. 자리를 원장에 다시 쓰지 않는 선례다."
    touches: [P4, P5]
    decides: [OQ7]
```

참고 경로: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/plugins/spec-distill/scripts/conductor_ledger.py · /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked · /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md(앞선 조사 RC1–RC19 와 겹치지 않게 RC20 부터 번호를 매겼다).

확인하지 못한 것:
- claudeissues.com 의 청소 버그 보고(#89199 · #74719 — 청소가 지저분한 · 사용자 worktree 를 지운다는 보고)는 DNS 실패로 본문을 열지 못했다. 그래서 근거에 넣지 않았다.
- `config.worktree` 가 `remove` · `prune` 때 함께 지워지는지는 git 문서에 명시돼 있지 않다. 추론일 뿐이라 주장하지 않았다.

- 게이트-전 확인:
  - RC24(builder RC20) — 확인 — /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked#claude agent agent-a12506e61b9b604b2 — 주장과 일치(잠긴 agent worktree 20개 모두 같은 꼴 · builder 는 15개 확인이라 적음)
  - RC25(builder RC21) — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치(870–871행)
  - RC26(builder RC22) — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치(1032–1035행)
  - evidence 1–3(code.claude.com worktrees) — 확인 — 본체가 1차 자료로 다시 읽음: 「The sweep never releases a lock you set yourself with `git worktree lock`」 · 「Configure a `WorktreeCreate` hook to replace the default `git worktree` logic entirely」 · 「Claude Code takes a `git worktree lock` on the worktree it creates for an agent」
  - evidence 4–6(git-scm · ghq · worktrunk) — 부착 대조: 전제 문장과 충돌 주장 없음(지지 · 대안) — 본체 재방문 안 함
  - 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건
- 사용자 선택: S10 — 보완(refined) · builder 추천 refined 와 같음 · premise_list_challenge 받아들임(자리의 진실 원천은 네이티브 목록, 기록은 귀속만 · 기존 귀속 기록 `## 자원` · 하니스 잠금 사유와의 관계 · 옮김이 경로 키 기록을 낡게 함)
- §5 재료: - 기각 — 자리 목록을 다시 쓰는 새 devbrew 파일 · 원장, 잠금 사유에 귀속 적기, extensions.worktreeConfig, WorktreeCreate 훅 → 이중 장부 · 청소 차단 · 레포 형식 변경 · 생성 대체 — verdict: refined — ST1 — 부착 6/6

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-09) — web: enabled

## 5. 프로세스 로그

- round 1: b — 기록이 담을 것 · 지금 자리 · #393 과의 나눔 · 바깥 근거 처분(S2–S5)
- round 2: b — 되묻기: 지금 레포를 어떻게 할지(S6)
- round 3: a · b — TCC 근거로 뿌리 자리 · 이행 절차 · 맹점 처분(S7–S9)
- round 4: b — 반대 논거 ST1 판정(S10)
- round 5: b · d — 약속 자리 · 확인 범위 · 뿌리 문제(S11–S14)
- round 6: b — S12 풀이 · 열린 질문 목록 확인(S15 · S16)
- round 7: a — 포화 판정 1 의 빈 곳 조사(묶음 4 · 5)
- round 8: b — 뿌리 기록 자리 · 조사 멈춤(S17 · S18) · 분해 판단: spec 하나로
- round 9: b — conductor-hc-leverage 세션이 접혔다는 알림 뒤 지울 범위(S19 · S20)

- 확인 RC1 — 확인 — plugins/spec-distill/references/conductor-remote.md### 자리 — 주장과 일치(10행)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-remote.md### 띄우기 전 확인과 멈춤 — 주장과 일치(20행)
- 확인 RC3 — 확인 — plugins/spec-distill/references/conductor-remote.md#셋째 줄 — 주장과 일치(3행)
- 확인 RC4 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#for lit in — 두 문구 모두 174 · 177행 리터럴 목록에 있다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#어디서 일할지는 띄울 때 정한다 — 주장과 일치(100행)
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_worktree_path — 본 checkout / WORKTREE_HOME / 이름 을 낸다
- 확인 RC7 — 반증 — plugins/spec-distill/references/conductor-dispatch.md#hc run — 부르는 문서는 conducting-resume.md 까지 셋이고 주장은 둘이었다(셋 다 epic-conductor 문서라 「hc 를 쓰는 skill 은 하나」는 맞다)
- 확인 RC8 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#§4 PR 나누기 — 주장과 일치(170행)
- 확인 RC9 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#착수 조건 — 주장과 일치(5행)
- 확인 RC10 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#중첩 — 주장과 일치(150행)
- 확인 RC11 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#경로의 출처 — 주장과 일치(140행)
- 확인 RC12 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md### 미룸 — 주장과 일치(229행)
- 확인 RC13 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### E1 — 주장과 일치(12행)
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#경로 예약 — 30행 E2 · 60행 E5 가 conductor-dispatch.md 를, E5 가 conductor_ledger.py 를 예약
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E2.md### 1. — 주장과 일치(22행)
- 확인 RC16 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md#관련 열린 이슈 — 주장과 일치(108행)
- 확인 RC17 — 확인 — plugins/spec-distill/references/conductor-remote.md### 자리 — 주장과 일치(10행)
- 확인 RC18 — 확인 — shared/settings/repo_defaults.py#WORKTREE_HOME — 주장과 일치(27행)
- 확인 RC19 — 확인 — (conductor-hc-leverage 작업 트리) docs/superpowers/intent/2026-12-09-conductor-hc-leverage-brief-context.state.md#overlap_with_parallel_work — 주장과 일치(20행에도 같은 이름)
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-remote.md#그 서버의 자원 줄이 없고 — 주장과 일치(10행, 9행의 홈 기준 같은 경로 유도도 있음)
- 확인 RC21 — 확인 — plugins/spec-distill/references/conductor-remote.md#레포를 받아 오지 않고 — 주장과 일치(20행)
- 확인 RC22 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#for lit in — 주장과 일치(174 · 177행)
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#띄운 뒤 적기 — 주장과 일치(102행)
- 확인 RC24 — 확인 — /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked#claude agent agent-a12506e61b9b604b2 — 주장과 일치(잠긴 agent worktree 20개 모두 같은 꼴)
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/conductor_state.py#SECTIONS 자원 — 주장과 일치(43행)
- 확인 RC28 — 확인 — plugins/spec-distill/scripts/conductor_state.py#def machine_dir — 주장과 일치(95행)
- 확인 RC29 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치(경로 정규화 없이 split_cells 후 update — 871–873행)
- 확인 RC30 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치(1032행)
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_cleanup — 주장과 일치(함수는 951행에서 시작, 인용 비교는 972행)
- 확인 RC32 — 확인 — plugins/spec-distill/references/conductor-remote.md#자원 줄은 둘이다 — 주장과 일치(56행)
- 확인 RC33 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#띄운 뒤 적기 — 주장과 일치(102행)
- 확인 RC34 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#임시 폴더 — 주장과 일치(37행)
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#LEFT_KIND — 주장과 일치(71행)
- 확인 RC36 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#hc ls --json --all — 주장과 일치(484행)
- 확인 RC37 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#Task 4 cleanup --epic — 주장과 일치(107행 부근)
- 확인 RC38 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#Task 6 결과가 알려 준 worktree 경로 — 주장과 일치(167행)
- 확인 RC39 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#7. 인터페이스 — 주장과 일치(433행)
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#--json — 주장과 일치(1506행)
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/control_plane.py#def run_status — 주장과 일치(972행)
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/conductor_state.py#show --roadmap — 주장과 일치(11행)
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#git config 는 읽는 꼴만 부른다 — 주장과 일치(137행)
- 확인 RC44 — 확인 — shared/settings/repo_defaults.py#USER_SETTINGS_FILE — 주장과 일치(41행 · USER_LAYER_KEYS 47행)
- 확인 RC45 — 확인 — shared/style/plain-language.md#질문 하나에 결정 하나 — 주장과 일치(5행)
- 확인 RC46 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#공식 수리는 없다 — 주장과 일치(그 위험 줄은 메모리 키를 「절대경로」로 적었으나 문서는 「git 레포에서 나온다」 · autoMemoryDirectory 공식 설정이 있다 — 위험 줄은 새 clone 이 다른 키를 갖는다는 점에서 유지)
- 확인 RC47 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#worktree 키 폴더 45개 — 주장과 일치
- 확인 RC48 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#.claude/worktrees 밖에 git worktree add — 주장과 일치


### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 4 · 재리뷰 카운트 2 · 추가 라운드 1 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 9건 · 열린 채 남은 항목 6건(fix 0138b17b#r4.1 · 1677e331#r4.1 · 40f9462c#r4.1 · d968a524#r4.1 · e99bfa50#r4.1 · eb353eb4#r4.1 — 저자가 고쳤으나 사용자가 추가 라운드를 열지 않아(S37) 리뷰가 고침을 다시 확인하지 않았다)
- codex: 없음 — exit_nonzero(사용량 한도 · 라운드마다 한 번씩 4회 호출, 모두 돌지 못함) · 웹: Claude doc-critic-web · codex codex 부재
- degrade: codex:사용량 한도로 4라운드 모두 다른 모델의 시각 없음 · 전달:탐지 · 재비판 리뷰어에게 번들 · 프로필을 내용이 아니라 레포 안 경로(brief-bundle.md · profile-for-reviewer.md)로 넘겼다 — skill 글자와 다르다 · 독립성:3라운드 탐지 리뷰어가 입력 밖의 엔진 원장 · 지난 게이트 기록을 스스로 읽었다(4라운드부터는 읽지 말라고 적어 보냄) · 리뷰 뒤 고침:3라운드 뒤 D23 을 다시 정한 고침은 4라운드(S32 로 엶)가 봤다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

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

## 7. 확산 원자료

- «cc-worktrees» — https://code.claude.com/docs/en/worktrees — worktree 기본 자리 · 주기 청소 · 잠금 · WorktreeCreate 훅
- «ghq» — https://github.com/x-motemen/ghq — ghq.root 와 ghq list
- «git-worktree» — https://git-scm.com/docs/git-worktree — list --porcelain · extensions.worktreeConfig
- «worktrunk» — https://docs.rs/crate/worktrunk/0.45.0/source/docs/static/faq.md — 상태를 .git 안에만 둠
- «cc-memory» — https://code.claude.com/docs/en/memory — 메모리 자리는 git 레포에서 · autoMemoryDirectory
- «cc-settings» — https://code.claude.com/docs/en/settings — autoMemoryDirectory 의 설정 범위
- «tcc» — https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/ — ~/Downloads 는 TCC 보호 폴더
- «issue-69752» — https://claudeissues.com/issue/69752-project-memory-chat-history-are-keyed-by-absolute-path-moving-a-project-dir-sile — 폴더 옮김과 메모리 끊김 보고
- «issue-73791» — https://claudeissues.com/issue/73791-dx-enterworktree-nests-worktrees-inside-the-repo-claude-worktrees-causing-editor — 레포 안 worktree 중첩 보고
- «레포» — 이 레포의 추적 파일 · 정리 수리 작업 트리 · 이 Mac 의 git 상태(주소 없음) — 항목마다 RC 번호가 붙고, 자리와 판정은 §5 의 확인 줄에 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 402da1b4#r1.1 · "고친다 — git config 후보 추가" — 만든 주체 기록을 어디에 둘지 묻는 질문이 devbrew 만의 자리 둘(로드맵마다 있는 자원 줄을 넓히기 · 기계 단위 층을 새로 만들기)만 놓고 고르게 합니다. 이 문서가 표준을 먼저 쓴다고 정했고 선례로도 든 git 네이티브 자리(레포 git config)는 후보에 없습니다. (OQ10 · C17)
- D1.2 · r1 · adopt · f0f95e2d#r1.4 · "고친다 — 함께 없던 일" — 처음 요청의 「말해도 이 기계에서 돈다」(사용자가 기계를 지정해도 무시된다)가 「다른 기계를 언제 쓸지 판단」과 함께 빠졌는지, 아니면 그것과 다른 일로 남아야 하는지 원문이 두 가지로 읽힙니다. 지금은 이 일도, 다른 어디도 맡지 않습니다.
- D1.3 · r1 · adopt · abf668a4#r1.1 · "고친다 — ghq.root 와 배치 따름" — 뿌리 기록의 본으로 ghq 를 따른다고 했지만, 실제 설계는 ghq 와 다른 키 이름 · 다른 폴더 배치 · 다른 받아 오기 흐름을 devbrew 가 새로 만드는 쪽입니다. ghq 의 키와 배치를 그대로 쓰는 길이 비교에 없습니다. (D12 · D21 · C4 · OQ12)
- D2.4 · r2 · adopt · abf668a4#r2.1 · "고친다 — C1 을 넓힘" — 약속을 지킬 쪽을 「hc 로 세션을 띄우는 모든 skill」로 적으면, 리포에서 hc 를 쓰는 skill 은 지휘자 하나뿐이라 사용자가 고르지 않은 「지휘자만」과 같아진다. worktree 를 따로 만드는 quality-gates 같은 skill 은 빠지는데, 약속을 어디에 둘지 정한 항목(D18)은 「워크트리를 만드는 skill」까지 넓혀 적어 두 확정 항목이 서로 다른 범위를 말한다.
- D3.5 · r3 · reject · 402da1b4#r3.1 · "ghq는 안쓸거야 그 사용자를 고려하지도 않을거고 그러니 그걸 전재로 다시 생각해, 나는 gh같이 더 큰곳의 표준을 따르려 했던거야" — 뿌리를 git 전역 설정의 키 하나에서만 읽으면, ghq 가 실제로 쓰는 뿌리와 어긋날 수 있습니다. ghq 는 환경 변수를 먼저 보고, 키에 값이 여럿이면 마지막 값을 쓰며, 받아 오기 전에 모든 뿌리에서 이미 받은 레포를 찾습니다. ghq 방식을 빌린 까닭이 「뿌리가 둘로 갈리지 않게」였는데, 지금 적힌 대로면 ghq 사용자에게 그 일이 다시 생깁니다. (D21 · D23 · C4 · OQ12)
- D4.6 · r4 · adopt · 14b32652#r4.1 · "현재 변경 유지" — finding 없이 바뀜: 2. 제약 (modified)
- D4.7 · r4 · adopt · 4039a5a0#r4.1 · "현재 변경 유지" — finding 없이 바뀜: 3. Open Questions (modified)
- D4.8 · r4 · adopt · 5443440e#r4.1 · "현재 변경 유지" — finding 없이 바뀜: 0. 한눈에 (modified)
- D4.9 · r4 · adopt · ad526e9e#r4.1 · "현재 변경 유지" — finding 없이 바뀜: 5. 기각 · Blind Spots (modified)
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-brief-2d72d7e13430ab0b r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-brief-2d72d7e13430ab0b r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-brief-2d72d7e13430ab0b r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-brief-2d72d7e13430ab0b r4: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1

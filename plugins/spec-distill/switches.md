---
type: devbrew-switches
plugin: spec-distill
---

# spec-distill 끄기 변수

상태: 남음 = 계속 듣는다 · 은퇴 예정 = 지금은 듣고, 곧 듣지 않는다 · 은퇴 = 더 듣지 않는다.

| 이름 | 끄는 것 | 상태 | 대신할 길 |
|---|---|---|---|
| `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` | codex 리뷰 | 남음 | — |
| `DEVBREW_SPEC_DISTILL_DISABLE_WEB` | 컨텍스트 쌓기와 brief 리뷰의 웹 조사, 설계문서 리뷰의 codex 웹 검색 | 남음 | — |
| `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` | 리더의 스위트 대조가 저장소 테스트를 돌리기. 문서 리뷰의 codex 에게는 돌리지 말라고 알리고 쓸 자리를 주지 않을 뿐, 실행 자체는 막지 못한다 | 남음 | — |
| `DEVBREW_SPEC_DISTILL_DISABLE` | spec-distill 전체 | 은퇴 | Claude Code 의 플러그인 끄기(`/plugin` · `claude plugin disable` · 설정의 `enabledPlugins`) — 새 세션부터 먹는다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_RECRITIC` | 문서 리뷰의 재비판 | 은퇴 | 없음 — 작은 일에서 건너뛰는 것은 모델 판단이 이유를 적고 한다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_BRIEF_REVIEW` | brief 리뷰 | 은퇴 | 없음 — 첫 검토는 늘 돈다. 작은 일에서 재비판 · codex 를 건너뛰는 것은 모델 판단이 이유를 적고 한다 |
| `DEVBREW_SPEC_DISTILL_DISABLE_WORKTREE` | intent-sync 의 워크트리 만들기 | 은퇴 | 부를 때 워크트리를 만들지 말라고 적는다 |
| `DEVBREW_SPEC_DISTILL_DESIGN_MODE_DISABLE` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:review-entry` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:statusline` | 상태줄과 로드맵 지도 | 은퇴 | 상태줄 설정을 지운다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:SessionEnd` · `DEVBREW_SKIP_HOOKS=spec-distill:session-end-cleanup` | 리뷰 원장 정리 | 은퇴 | 유예 시간 `DEVBREW_SPEC_DISTILL_TTL_HOURS` 를 크게 준다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:spec-distill-gc` | 리뷰 원장 정리 | 은퇴 | 유예 시간 `DEVBREW_SPEC_DISTILL_TTL_HOURS` 를 크게 준다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:Stop` · `DEVBREW_SKIP_HOOKS=spec-distill:review-dispatch` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SPEC_DISTILL_SKIP_AUTOREVIEW` | 설계문서 리뷰 | 은퇴 | `/spec-distill:spec-review` 를 부르지 않는다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:validator` · `DEVBREW_SKIP_HOOKS=spec-distill:PostToolUse` | 지워진 훅 | 은퇴 | 없음 — 끌 대상이 지워졌다 |
| `DEVBREW_SKIP_HOOKS=spec-distill:reminder` · `DEVBREW_SKIP_HOOKS=spec-distill:UserPromptSubmit` | 지워진 훅 | 은퇴 | 없음 — 끌 대상이 지워졌다 |

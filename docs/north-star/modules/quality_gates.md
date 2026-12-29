# quality-gates — 안쪽

진입은 둘이다. 코드는 코드 파이프라인이, 문서는 문서 비평이 맡는다. 진입 skill 을 읽은 세션이 각 단계를 차례로 부르고 결과를 다음 단계에 넘긴다. 단계끼리 직접 잇지 않는다.

![quality-gates 의 안쪽](../diagrams/quality_gates.svg)

- 본 커밋: 441c8523d

## 구조

```mermaid
flowchart LR
  classDef planned stroke-dasharray: 8 4
  classDef open stroke-dasharray: 2 3
  pipeline["코드 파이프라인"]
  critique["문서 비평"]
  setup["준비와 범위"]
  reviewers["리뷰 agent"]
  codex["codex 리뷰"]
  synth["합성과 판정"]
  difftest["차등 테스트"]
  e2e["앱 걷기"]
  publish["PR 게시"]
  pipeline -->|"범위를 정한다"| setup
  pipeline -->|"리뷰를 맡긴다"| reviewers
  pipeline -->|"리뷰를 맡긴다"| codex
  pipeline -->|"지적을 넘긴다"| synth
  pipeline -->|"테스트를 견준다"| difftest
  pipeline -->|"앱을 띄운다"| e2e
  pipeline -->|"판정을 올린다"| publish
  critique -->|"폴더를 연다"| setup
  critique -->|"비평을 맡긴다"| reviewers
  critique -->|"비평을 맡긴다"| codex
  critique -->|"지적을 넘긴다"| synth
```

## 모듈

폴더 칸의 경로는 `plugins/quality-gates/` 기준이다. `scripts/` 의 일부는 `shared/` 정본으로 가는 링크다.

- **코드 파이프라인** · pipeline · 있음 · Claude Code skill · skills/quality-pipeline/ — 범위, 리뷰, 재비판, 차등 테스트, 판정, 앱 걷기, 게시를 한 턴에 차례로 부른다. 코드는 고치지 않고 고칠 목록을 남긴다
- **문서 비평** · critique · 있음 · Claude Code skill · skills/artifact-critique/ — 코드가 아닌 문서를 비평하고 고치고 다시 비평한다. 라운드마다 커밋한다. 단계 스크립트는 scripts/artifact_round.sh 등 artifact_ 로 시작하는 것들이다
- **준비와 범위** · setup · 있음 · Bash, Python · scripts/setup-qg.sh, scripts/review-diff.sh, scripts/discover-spec.sh, hooks/ — 세션 폴더를 만들고 치우며, 리뷰할 diff 와 의도 출처를 정한다. 압축 뒤 끝나지 않은 실행을 알리는 훅도 이 폴더를 읽는다
- **리뷰 agent** · reviewers · 있음 · Claude Code agent · agents/ — 보안 리뷰, 재비판, 문서 비평, 반박. 읽기 도구만 가진다. 코드 리뷰에는 pr-review-toolkit 의 리뷰어도 함께 부른다
- **codex 리뷰** · codex · 있음 · Python, codex, herdr-core · scripts/codex_review.py, references/codex-review.md — 다른 모델 계열의 리뷰를 버릴 복사본 안에서 돌린다. 없거나 실패하면 알리고 나머지로 잇는다
- **합성과 판정** · synth · 있음 · Python · scripts/synthesize_findings.py, scripts/verdict.py, scripts/synthesize_artifact_findings.py — 지적과 재비판을 합치고 버린 지적도 센다. 코드의 판정 낱말과 사유는 verdict.py 한 곳이 정한다
- **차등 테스트** · difftest · 있음 · Bash, Python · skills/quality-pipeline/references/differential-test.md, scripts/run-test-selection.sh — 영향받는 테스트를 기준선과 지금 트리 양쪽에서 돌려 새 실패를 가른다
- **앱 걷기** · e2e · 있음 · Bash · scripts/e2e-state.sh, references/e2e.md — 사람이 승인한 명령으로 앱을 띄워 걷고, 걷는 사이 코드가 바뀌었는지 지문으로 본다
- **PR 게시** · publish · 있음 · Bash, Python, gh · scripts/publish-comment.sh, scripts/secret-scan.py — 비밀값을 검사한 뒤 열린 PR 에 설명과 판정을 새 댓글 하나로 단다

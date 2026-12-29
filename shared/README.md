# `shared/` — 통합의 자리

어느 플러그인 소유도 아닌 정본이 여기 산다. **설치본에 들어가지 않는다** — 플러그인 캐시는
`plugins/<name>/` 서브트리만 담기 때문이다. 따라서 여기 무엇을 두어도 플러그인 크기에 영향이 없다.

폴더가 들어가지 않을 뿐, 플러그인이 심볼릭 링크로 싣는 파일의 내용은 설치할 때 설치본에 들어간다(아래 표). 그래서 여기 파일이 바뀔 때 어느 플러그인의 판을 올리는지는 `CLAUDE.md` 의 판 올림 규칙을 따른다.

## 두 가지 소비 방식

| 무엇이 쓰나 | 방식 |
|---|---|
| **배포되는 것** (`plugins/*/{scripts,hooks,skills,agents}`) | 완전 동일 파일은 `shared/`의 정본을 가리키는 **상대 심볼릭 링크**(기본 — 2026-08-17 실측, `docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md` §16.1). 런타임(`${CLAUDE_PLUGIN_ROOT}`)에서는 `shared/`에 도달할 수 없지만, git 으로 받은 마켓플레이스에서는 **설치 시점**에 링크가 실제 내용으로 역참조된다(로컬 폴더로 등록한 마켓플레이스는 파일을 그 자리에서 바로 읽는다). 링크를 못 쓰는 잔여만 **바이트 동일 사본 + `copy-of:` 마커** |
| **리포에서만 도는 것** (`plugins/*/tests/`) | `shared/`의 파일을 **직접 source**한다. 사본도 링크도 필요 없다 |

경계의 기준은 "리포를 떠나는가"가 아니라 **"`${CLAUDE_PLUGIN_ROOT}`에서 도달 가능한가"** 이다. 심볼릭 링크는 이 경계 자체를 바꾸지 않는다 — 넘는 시점을 런타임에서 설치 시점으로 옮길 뿐이다.

## 정본과 배포 지점이 같다는 보장

`shared/tests/test_copy_of_contract.sh` — 세 계약을 검사한다: **심볼릭 링크**는 구조에서 도출된 모든 배포 지점이 링크여야 하고 존재하는 대상을 가리켜야 하고 그 대상이 기대한 정본과 일치해야 한다(내용이 갈라질 수 없으므로 바이트 비교가 필요 없다). **`copy-of:` 잔여**는 그 줄이 가리키는 파일과 그 줄만 제외하고 바이트가 같아야 한다. **import 형제 사본**은 `import` 로만 소비되는 정본이, 소비자를 실제로 실행했을 때 그 모듈이 **풀린 디렉토리**(끝까지 안 풀리면 소비자 자신의 디렉토리)에 형제 사본을 가져야 한다(∃ 가 아니라 ∀ — 있는 사본이 같은지만 보는 **`copy-of:` 잔여** 계약이 빠진 자리를 못 잡는다. 심볼릭 링크 계약은 그렇지 않다 — 그쪽은 ∀ 도미넌스라 배포 지점이 없으면 `missing` 을 낸다).

`shared/tests/test_no_new_duplication.sh` — 20줄 이상 완전히 같은 블록이 2개 이상 파일에 있는데 그 파일들이 심볼릭 링크나 `copy-of`로 설명되지 않으면 RED.

두 락 모두 전체 테스트에서 돈다. `/quality-gates:quality-pipeline` 의 차등 테스트가 고르면 거기서도 돈다.

## 디렉토리

| | |
|---|---|
| `adjudication/` | subagent 발견의 처분 회계 (수용·기각·보류 + 흡수·강제·입력실패·원리적 미상) |
| `codex/` | codex 가용성 판정 · codex 리뷰를 띄우고 기다리고 닫는 `codex_review.py` 와 그 지시 파일 |
| `entry/` | 진입 skill 사전 검사(`entry_preflight.py`, 진입 검사를 두는 플러그인 셋 — spec-distill · quality-gates · north-star — 에 심볼릭 링크) · 호출 표면 정합 락(`check_invocation_surface.py`) |
| `deps/` | 진입의 의존 확인 — 깔려 있는지만 본다(`check_deps.py`, 같은 플러그인 셋에 심볼릭 링크) |
| `diagram/` | 그림(HTML · SVG)과 mermaid 목록을 견주는 모듈(`drawing_match.py`)과 지도를 확인하고 지문을 찍는 명령(`map_check.py`) — north-star 의 `scripts/` 에 심볼릭 링크. 뒤의 것이 앞의 것을 가져오므로 함께 링크한다 |
| `test-selection/` | qg 차등 테스트 실행 공유본(spec-distill · quality-gates 에 심볼릭 링크 · 소비자 규칙은 그 폴더 README) |
| `suite-lock/` | 공유 스위트 잠금(`suite_lock.py`, spec-distill · quality-gates 에 심볼릭 링크 · 소비자 규칙은 그 폴더 README) |
| `settings/` | 레포 설정 해결자 묶음(`repo_defaults.py` 와 그것이 가져오는 `legacy_names.py` · `roadmap_model.py` · `team_layout.py` · `section6.py` · `brief_body.py` · `plugin_tag.py`)와 모델 등급을 읽는 `model_tier.py` — spec-distill · quality-gates 의 `scripts/` 에 심볼릭 링크. 여기 파일을 바꾸면 두 플러그인 판을 함께 올린다 |
| `python/` | 훅의 Python 인터프리터 해석기. 두 플러그인에 **물리 사본**으로 배포된다 |
| `gc/` | TTL-GC 공통 조각 |
| `docreview/` | 문서 리뷰 엔진 — 탐지·재비판 agent, 앵커·라우팅·상태 스크립트, 절차 reference (호스트가 프로필로 특화) |
| `workspace/` | 작업 자리 약속 — 모듈(`workspace.py`: 뿌리 · 레포 자리 · 주인 기록 · 목록)과 약속 문서(`workspace-convention.md`), worktree 를 지워도 되는지 보는 함수(`reclaim.py`). spec-distill · quality-gates 가 `scripts/` · `references/` 에 심볼릭 링크로 싣는다 |
| `worktree/` | 커밋하지 않은 변경까지 담은 봉인 커밋(`seal-worktree.sh`)과 버릴 git worktree(`qg-worktree.sh`) — quality-gates · spec-distill 의 `scripts/` 에 심볼릭 링크. 둘은 서로를 부르므로 함께 링크하고, `workspace.py` 도 같은 폴더에 있어야 한다 |
| `tests/` | 판정 헬퍼 + 크로스-플러그인 락 |

# north-star 플러그인 첫 PR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `/north-star:map` 하나로 프로젝트의 지도를 그리고 펴는 플러그인과, 그림이 목록과 같은지 견주는 `shared/diagram/` 을 만들고, devbrew 자신의 지도를 싣는다.

**Architecture:** 목록(mermaid)이 원본이다. 목록은 diagram-design 의 `mermaid_extract.py` 가 읽고, 선이 닿는 상자는 같은 skill 의 `verify_geometry.py` 가 찾는다. 우리는 문서 꼴을 모르는 견주기 함수(`drawing_match.py`)와 그 위에 얹은 지도 전용 명령(`map_check.py`)만 만든다. 나머지는 skill 글이 모델에게 맡긴다.

**Tech Stack:** Python 3.9+ 표준 라이브러리 · bash 3.2 · Markdown · diagram-design(있을 때)

**Spec:** `docs/superpowers/specs/2026-12-29-north-star-plugin-design.md`. 아래의 §번호는 모두 이 문서의 것이다. 과제를 시작하기 전에 가리킨 절을 읽는다.

## 이름으로 적은 자리

- `$SD` — 설치된 spec-distill 플러그인 폴더. 리더가 보낸 글에서 얻는다. `$SD` 는 채울 자리표가 아니라 그대로 남는 글자다.
- 「스위트 잠금 경로」 · 「보고 폴더」 — 리더가 보낸 글에서 얻는다. 보고 폴더가 글에 없으면 `python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/roadmap.md --kind report --name E1` 을 돌려, 종료 코드가 0 일 때만 첫 줄을 쓴다.
- `$DD` — diagram-design skill 의 폴더. 그 skill 을 부르면 보이는 `Base directory` 다.
- `$TMPDIR` — 리더가 보낸 글의 임시 폴더.

리더 모델: claude-opus-5-6 — 다시 보내는 글에도 이 줄을 그대로 싣는다.

## Global Constraints

**만드는 것**

- diagram-design · superpowers 같은 외부 skill 은 고치지 않는다. 새 도구를 설치하지 않는다. 설치 경로 · 판 번호 · 기본 브랜치 · 테스트 명령을 박지 않는다.
- agent · 훅 · 진행 파일 · 단계 관문을 두지 않는다. 화면 글의 고정 문구와 그 글자를 확인하는 테스트를 더하지 않는다. 스크립트의 판정 줄(`목록:` · `지문:` · `그림:`)은 skill 이 읽는 값이라 확인해도 된다.
- 스크립트의 출력에는 그림과 목록 사이의 사실만 적는다. 「코드와 맞다」 고 말하지 않는다.
- 파이썬은 3.9 에서 돌고 표준 라이브러리만 쓴다. 글을 읽고 쓸 때 `encoding="utf-8"` 을 적는다.
- SKILL.md 와 참고 글은 저마다 20,000자 안이다. 글은 쉬운 한국어로 쓴다.
- 상태의 이름은 `built` · `planned` · `open`(있음 · 앞으로 · 안 정함)이다. 점선의 값은 상자 `planned` 가 `8 4`, 상자 `open` 이 `2 3`, 연결 `planned` 가 `5 4` 이고 실선에는 `stroke-dasharray` 를 두지 않는다. `map-format.md` · `classDef` · 그림 · 모듈이 같은 값을 쓴다.

**일하는 법**

- 승인된 설계는 근거가 있으면 보고한 뒤 다시 정할 수 있고, 임의로 바꾸지 않는다.
- 버그나 테스트 실패는 `superpowers:systematic-debugging` 으로 원인을 먼저 찾는다. 근본 해결이 이 계획의 범위를 넘으면 고치지 않고 멈춰, 원인과 해결안을 보이고 묻는다. 하위 agent 에게 보내는 글에도 이 규칙과 범위를 싣는다.
- 테스트는 하나씩 실패를 보고 통과시킨다. 「없어야 한다」 를 보는 테스트에는 「있을 때 잡힌다」 를 함께 둔다. 새 셸 테스트는 실행 비트(100755)를 둔다. 새 심볼릭 링크는 `git add` 한 뒤에야 락에 보인다.
- 커밋은 경로를 적어(`git commit -- <경로>`) 과제마다 한다. 메시지는 한국어 Conventional Commits 다. `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기는 하지 않는다.
- 하위 agent 를 띄울 때마다 `python3 "$SD"/scripts/model_tier.py tier <top|strong|standard> --leader claude-opus-5-6` 이 낸 모델과 추론 강도를 `model` · `effort` 에 싣는다. superpowers 의 cheapest · fast 는 `standard`, standard · mid-tier 는 `strong`, most capable 은 `top` 이다. 값이 나오지 않으면 두 칸을 빼고 사유 줄을 보인다. 리더 모델 알림 줄이 나오면 사용자에게 보인다. `light` 는 사람이 말한 일에만 쓴다.

**테스트를 어디서 돌리나**

- 맥에만 있는 것(diagram-design · 로그인한 세션 · Chrome)이 필요하거나 2분 안에 끝나면 맥에서 돌린다. 이 계획이 고치는 테스트는 모두 여기에 든다.
- 그 밖에는 개발 중 테스트도 클라우드에 맡긴다. 맥이 붐비면 짧은 것도 그렇게 한다.
- 클라우드가 건너뛴 테스트는 이름만 적어 머지 전 전체 테스트에 맡긴다. 지금 고치는 것을 확인하는 테스트면 맥에서 바로 돌린다. 머지 전 확인 규칙은 그대로다.
- 서로 기다리지 않는 테스트는 한 번에 함께 돌린다. 넷까지다.
- 전체 테스트는 머지 준비가 한 번 돌린다. 그 전에 꼭 돌려야 하면 `python3 "$SD"/scripts/suite_lock.py run --lock "<스위트 잠금 경로>" --owner e1-impl --wait <초> -- bash -c 'bash tools/suite/run-all.sh'` 로만 돌린다. 하위 agent 에게 보내는 글에도 이 줄과 잠금 경로를 싣는다.

## Review Focus

- 이름에 `<` · `&` · `_x_` 가 든 상자 — 추출기가 이름을 다듬어 내도, 목록대로 그린 그림이 「같음」 이어야 한다(Task 3 · 4).
- 줄 끝이 CRLF 이거나 줄 끝에 공백이 있는 `map.md` — 지문이 달라지지 않고, 찍어도 그림 파일의 줄 끝이 바뀌지 않아야 한다(Task 2 · 5).
- 한글과 공백이 든 폴더의 레포 — 확인과 찍기가 그대로 돌아야 한다(Task 5).
- 같은 두 상자 사이에 글이 다른 연결이 둘 — 하나를 빼면 어느 것이 빠졌는지 짚어야 한다(Task 4).
- 함수의 이름이 바뀐 새 diagram-design — 오류로 죽지 않고 「견주지 못함」 과 까닭을 내야 한다(Task 4).

## 테스트할 자리

설계의 같은 절과 같은 표다. 사용자가 2026-12-29 에 승인했다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `map_check.py` 명령 | 목록 · 지문 · 그림의 값, 짚은 줄, 종료 코드, 찍은 파일의 바이트 | 그림이 목록과 다른 것을 잡는다. 지도가 코드와 다른 것은 못 잡는다 | `shared/tests/test_map_check.py` |
| `drawing_match.py` 의 공용 함수 | 지도의 문법을 거치지 않은 글에서 빠진 줄을 잡는다 | E3 이 쓸 길이다. E3 의 문서 꼴은 보지 않는다 | `shared/tests/test_drawing_match.py` |
| `check_invocation_surface.py` | 한 단어 이름은 `(north-star, map)` 만 받는다 | 예외가 새는 것을 잡는다. skill 글의 옳고 그름은 못 잡는다 | `shared/tests/test_invocation_surface.sh` |
| 진입 검사를 실은 플러그인 | 레포에서 찾은 플러그인 모두가 검사를 받는다 | 새 플러그인이 빠지는 것을 잡는다 | §6 의 테스트 다섯 |
| 실제 세션 | skill 글이 이끄는 행동(Task 10) | 한 번씩의 관찰이다. 늘 그렇다는 증거는 아니다 | 보고 폴더의 기록 |

## 파일

| 파일 | 맡은 일 |
|---|---|
| `shared/diagram/drawing_match.py` | 목록 읽기 · 지문 · 그림 읽기 · 견주기. 문서 꼴을 모른다. E3 이 가져간다 |
| `shared/diagram/map_check.py` | `map.md` 의 절과 지도의 문법, 명령 둘 |
| `plugins/north-star/skills/map/SKILL.md` | 진입 · 무엇을 이룰지 · 펴기와 고치기 |
| `plugins/north-star/skills/map/references/map-format.md` | 파일의 꼴과 그림의 표시 |
| `plugins/north-star/skills/map/references/decisions.md` | 정할 것 목록 |
| `plugins/north-star/scripts/` | `map_check.py` · `drawing_match.py` · `entry_preflight.py` · `check_deps.py` 의 심볼릭 링크 |
| `docs/north-star/` · `.claude/rules/north-star/` | devbrew 의 지도와 계약 |

---

### Task 1: 설계의 근거를 다시 확인한다

**Files:** 고치지 않는다. 결과는 보고 폴더의 `impl-result.md` 에 적는다.

- [ ] **Step 1:** `git fetch origin main` 뒤 `git log --oneline HEAD..origin/main` 을 본다. `shared/diagram/` 이 `origin/main` 에 이미 있으면(E3 이 먼저 머지됨) 멈춰 리더에게 알린다.
- [ ] **Step 2:** 아래를 확인한다.
  - `git ls-files -- 'plugins/*/scripts/entry_preflight.py'` 가 spec-distill 과 quality-gates 둘이다.
  - `shared/entry/check_invocation_surface.py` 에 `ENTRY_SKILLS` 9개와 `NO_PREFLIGHT` 의 `cloud-build` 하나가 있고, `KEBAB_RE` 가 두 단어 이상을 요구한다.
  - `shared/tests/test_switch_tables.sh` 에 `len(entries) == 9` 와 `nine == 9` 가, `test_entry_dep_needs.sh` 에 `n_skill == 11` 이 있다.
  - `.gitignore` 에 `.claude/` 한 줄이 있다.
- [ ] **Step 3:** diagram-design 을 불러 `$DD` 를 얻고, `$DD/scripts/verify_geometry.py` 에 `connectors` · `stroked_nodes` · `end_node` 가 있는지, `mermaid_extract.py <파일> --json --diagram all` 이 블록 둘을 읽는지 본다.
- [ ] **Step 4:** 모두 그대로면 한 줄로 적고 넘어간다. 달라진 것이 있으면 고치지 않고 멈춰 보고한다.

### Task 2: 지도의 문법 · `## 모듈` 대조 · 지문

읽을 것: §2 의 `map.md`, §4 의 「지도의 문법」 · 「지문」 · 「종료 코드」. AC3 · AC5 · AC6 의 목록 쪽을 맡는다.

**Files:**
- Create: `shared/diagram/drawing_match.py` · `shared/diagram/map_check.py` · `plugins/north-star/skills/map/references/map-format.md`
- Test: `shared/tests/test_map_check.py`

**Interfaces — Produces:**

```python
# drawing_match.py
@dataclass(frozen=True)
class Box:  id: str; name: str; stack: Optional[str]; state: Optional[str]
@dataclass(frozen=True)
class Link: source: str; target: str; text: str; state: Optional[str]
@dataclass(frozen=True)
class Listing: boxes: Tuple[Box, ...]; links: Tuple[Link, ...]; over_budget: Tuple[str, ...]
def fingerprint(text: str) -> str              # 줄마다 끝 공백을 뗀 글의 SHA-256 앞 16자
# map_check.py
class MapError(Exception): reasons: List[str]  # 어긋난 줄마다 하나
@dataclass(frozen=True)
class MapDoc: listing: Listing; block: str; fingerprint: str
def parse_map(text: str) -> MapDoc
def drawing_paths(md: Path) -> Tuple[Path, Path]   # (html, svg)
def main(argv: Sequence[str]) -> int
```

- `stack` 이나 `state` 가 `None` 이면 그 칸은 견주지 않는다. 스택이 `—` 이면 빈 글이다(그림에 스택이 없어야 한다).
- 명령은 `python3 map_check.py check <md> [--diagram-design <폴더>]` 와 `python3 map_check.py stamp <md> --diagram-design <폴더>` 다. `map.md` 의 그림은 `diagrams/map.{html,svg}`, `modules/<id>.md` 의 그림은 `../diagrams/<id>.{html,svg}` 다.
- 출력은 `목록: <값>` · `지문: <값>` · `그림: <값>` 이고, 짚은 것은 그 아래 `  - <글>` 이다. 목록이 「어긋남」 이면 뒤의 두 줄은 내지 않는다.
- 종료 코드는 0, 1(목록 「어긋남」 · 그림 「견주지 못함」 · 찍지 않음), 2(사용법 · 파일을 읽지 못함)다. 도움말에 코드는 보지 않는다고 적는다.

- [ ] **Step 1:** 바른 `map.md` 하나를 글로 두고, 한 곳씩 망가뜨린 표를 `subTest` 로 도는 실패 테스트를 쓴다. 명령을 `subprocess` 로 부른다.

```python
BROKEN = (  # (이름, 바꿀 글, 바뀐 글, 출력에 있어야 할 글)
    ("모르는 줄",        '  web -->|"요청"| api', '  web -->|"요청"| api\n  이건 모르는 줄', "이건 모르는 줄"),
    ("한 줄에 상자 둘",  '  web["웹 화면"]', '  web["웹 화면"] x["엑스"]', 'x["엑스"]'),
    ("같은 id",          '  web["웹 화면"]', '  web["웹 화면"]\n  web["다른 이름"]', 'web["다른 이름"]'),
    ("상자 줄 없는 연결", '  web -->|"요청"| api', '  web -->|"요청"| ghost', "ghost"),
    ("모듈의 이름",      "- **웹 화면** · web", "- **웹화면2** · web", "웹화면2"),
    ("모듈의 상태",      "· web · 있음 ·", "· web · 앞으로 ·", "web"),
    ("모듈 줄이 없음",   MODULE_API_LINE, "", "api"),   # MODULE_API_LINE = 바른 지도의 api 모듈 줄
    ("실선이 앞으로에 닿음", '  api -.->|"알림"| notify', '  api -->|"알림"| notify', "notify"),
    ("감싸지 않은 이름", '  web["웹 화면"]', "  web[웹 화면]", "web[웹 화면]"),
)
# 저마다: rc == 1, "목록: 어긋남" 이 있고 needle 이 "  - " 줄에 있고 "그림:" 은 없다
```

  양쪽 화살표 · 화살촉 없는 선 · 한 줄에 연결 둘 · `classDef` 줄이 없거나 값이 다름 · 글 안의 ` · ` 도 이 표에 둔다. 쓰지 않는 id 는 §2 의 15개를 저마다 `web` 자리에 넣어 돈다. 바른 지도는 rc 0 · `목록: 바름` · `지문: 없음` · `그림: 그림 없음` 이다.
- [ ] **Step 2:** 지문 테스트를 쓴다. 이름 한 글자와 `## 모듈` 의 스택을 바꾸면 `parse_map(...).fingerprint` 가 바뀐다. 목록 밖의 글, 줄 끝 공백, CRLF 를 바꾸면 그대로다.
- [ ] **Step 3:** `python3 -m unittest shared/tests/test_map_check.py` 가 실패하는 것을 본다.
- [ ] **Step 4:** 구현한다. 받아들이는 줄은 `flowchart <방향>`, `classDef` 두 줄, 상자 하나, 연결 하나, 빈 줄뿐이다. `## 모듈` 줄은 앞에서부터 ` · ` 넷으로 나누고, 남은 글을 첫 ` — ` 에서 폴더와 역할로 나눈다.
- [ ] **Step 5:** `map-format.md` 를 쓴다. §2 의 파일마다의 꼴, §3 「그리기」 의 표시와 점선 값, 상자 9 · 화살표 12 를 넘으면 더 크게 묶으라는 말, 예 하나를 담는다. 상자는 60×40 이상이고, 묶음 밖에는 화살촉 있는 선이나 그 크기의 테두리 상자를 두지 않는다고 적는다. 테스트 하나가 이 파일의 예를 꺼내 `parse_map` 에 넣어 바른지 본다.
- [ ] **Step 6:** 예를 실제 Mermaid 로 그려 본다(개발할 때만). `mmdc -q -p <Chrome 경로를 적은 json> -i <예.md> -o <임시>/out.md` 가 0 으로 끝나고, 나온 SVG 를 열어 상자의 세 모양이 구별되는지 본다(AC3).
- [ ] **Step 7:** 통과를 보고 커밋한다 — `feat(north-star): 지도의 문법과 지문을 읽는다`.

### Task 3: 추출기로 목록을 읽고 빠진 줄을 잡는다

읽을 것: §4 의 「목록 읽기」 · 「말없이 빠진 줄」 · 「상태 표시」 · 「한도」. AC6 의 끝 문장 · AC7 · AC16 을 맡는다.

**Files:**
- Modify: `shared/diagram/drawing_match.py` · `shared/diagram/map_check.py`
- Test: `shared/tests/test_drawing_match.py` · `shared/tests/test_map_check.py`

**Interfaces — Produces:**

```python
CAUSE_TOOL, CAUSE_LISTING, CAUSE_DRAWING = "추출기나 검사기를 읽지 못함", "목록을 읽지 못함", "그림의 꼴을 읽지 못함"
class Unreadable(Exception): cause: str; reasons: List[str]
def read_listing(block: str, tools: Path) -> Listing   # tools = $DD. stack 은 늘 None
```

- [ ] **Step 1:** 실패 테스트를 쓴다. 실제 추출기는 환경변수 `DIAGRAM_DESIGN_DIR`, 없으면 `installed_plugins.json` 의 `installPath` 에서 찾고, 없으면 `skipTest` 한다. 이 찾기는 테스트에만 둔다.

```python
DROPPED = (  # 앞뒤로 바른 줄을 둔 블록에 넣는다. 저마다 CAUSE_LISTING 이고 reasons 에 그 줄이 있다
    "click --> a", "style --> a", "class --> a", "classdef --> a", "linkstyle --> a",
    "subgraph --> a", "direction --> a", 'a["x"] b["y"]', "a[x] b[y]", "이건 모르는 줄",
    "a --> b; style --> a",
)
READ = (     # 잡으면 안 되는 것
    'a["x"] --> b["y"]', "a & b --> c", "a --> b --> c", "%% 말", "direction LR", 'click a "https://x-->y"',
    'subgraph s1 ["묶음"]\n  a --> b\nend',
)
```

  추출기의 실패는 작은 가짜 폴더로 만든다: 폴더가 없음 · rc 1 과 traceback · rc 0 과 JSON 아닌 글 · `diagrams` 칸이 없는 JSON. 저마다 `CAUSE_TOOL` 이다.
- [ ] **Step 2:** 실패를 본 뒤 `read_listing` 을 구현한다. 추출기의 출력만으로는 빠진 줄을 알 수 없으므로 이렇게 한다.
  1. 블록을 따옴표 밖의 줄바꿈과 `;` 에서 문장으로 나눈다.
  2. 전체 블록과, 문장마다 `flowchart LR` 을 앞에 둔 블록을 임시 Markdown 하나에 넣어 추출기를 한 번만 부른다(`--json --diagram all`).
  3. 따옴표 안을 가린 뒤 화살표가 있는데 연결이 없는 문장, 화살표 없이 상자 괄호가 둘인 문장, 아무것도 내지 않고 아는 지시어도 아닌 문장을 모은다.
  4. 문장들의 연결을 합친 것과 전체 블록의 연결이 다르면 그 차이도 낸다.
  5. 상태는 `:::planned` · `:::open` 과 점선에서 읽는다.
- [ ] **Step 3:** `map_check.py check` 에 `--diagram-design` 을 잇는다. 지도의 문법으로 읽은 것과 추출기가 읽은 것의 id 들, 연결의 (시작 · 끝 · 상태)와 그 수가 다르면 「견주지 못함」 이다. 이름과 글은 추출기가 다듬으므로(`<T>` · `_x_` · `&amp;`) 이 대조에서 빼고, 그림과 견줄 때는 우리가 읽은 글자를 쓴다. 이 셋을 넣은 지도로 테스트한다. 상자 10개짜리 지도가 한도를 넘었다고 전하되 rc 0 인 것도 본다.
- [ ] **Step 4:** 통과를 보고 커밋한다 — `feat(north-star): 추출기로 목록을 읽고 빠진 줄을 잡는다`.

### Task 4: 그림을 읽어 목록과 견준다

읽을 것: §3 의 「그리기」, §4 의 「견주는 것」 · 「읽는 범위」 · 「선이 닿는 상자」. AC4 · AC7 · AC16 을 맡는다.

**Files:**
- Modify: `shared/diagram/drawing_match.py` · `shared/diagram/map_check.py`
- Create: `shared/tests/fixtures/diagram/map.md` · `shared/tests/fixtures/diagram/diagrams/map.html` · `shared/tests/fixtures/diagram/diagrams/map.svg`
- Test: `shared/tests/test_map_check.py` · `shared/tests/test_drawing_match.py`

**Interfaces — Produces:**

```python
@dataclass(frozen=True)
class Drawing: boxes: Tuple[Box, ...]; links: Tuple[Link, ...]; faults: Tuple[str, ...]
def read_drawing(source: str, tools: Path) -> Drawing      # 읽지 못하면 Unreadable
def differences(listing: Listing, drawing: Drawing) -> List[str]   # 비었으면 같다. faults 도 넣는다
```

`faults` 는 목록 없이도 틀린 것이다: 표시한 상태와 실제 선이 다름, 선의 끝이 표시한 상자에 닿지 않음, 묶음 밖에 더 그려진 것, 한 묶음에 테두리나 선이 둘.

- [ ] **Step 1:** 표본을 그린다. `map.md` 는 상자 6 · 연결 7 로, 긴 연결 글(20자 이상) · 섞인 대소문자(`sendWebhook 요청`) · 이미 있는 비동기 연결 · 앞으로의 연결 · 안 정한 상자 · 같은 두 상자 사이의 글이 다른 연결 둘을 함께 가진다. diagram-design 을 불러 `map-format.md` 대로 HTML 을 그리고 `export_svg.py --system-fonts` 로 내보낸다. 손으로 좌표를 짜서 대신하지 않는다. 그 skill 이 색을 물으면 기본을 그대로 쓴다.
- [ ] **Step 2:** 실패 테스트를 쓴다. 표본은 rc 0 · `지문: 없음` · `그림: 같음` 이다. 아래 변이는 임시 사본의 HTML 과 SVG 에 하나씩 넣고 값과 짚은 id 를 본다. 바꿀 글이 정확히 한 번 있는지 먼저 확인해, 아무것도 바꾸지 않은 변이가 통과하지 않게 한다.

| 값 | 변이 |
|---|---|
| 「다름」 | 상자 빼기 · 상자 더하기 · 연결 빼기 · 연결 더하기 · 겹친 연결 가운데 하나 빼기 · 상자 이름 · 스택 · 연결 글 · 대문자로 바꾼 글 |
| 「다름」 | `data-from` 과 `data-to` 를 바꿈 · 표시는 두고 path 만 거꾸로 · 화살촉을 뗌 · 양쪽에 화살촉 |
| 「다름」 | `data-state` 만 바꿈 · 앞으로의 테두리를 실선으로 · 상자의 점선을 다른 값으로 · 앞으로의 연결을 실선으로 |
| 「다름」 | 묶음 밖의 글 · 상자(60×40) · 화살촉 있는 선 · 테두리 둘 · 선 둘 · 범례의 선이 상자에 닿음 |
| 「견주지 못함」 | 묶음이나 그 조상의 `transform` · 묶음 안의 `class` · `style` · CSS 로 정한 `stroke-dasharray` · `opacity="0"` · `fill-opacity="0"` · `display="none"` · `visibility="hidden"` · 바깥 `<svg>` 둘 |
| 그대로 「같음」 | 목록과 그림의 이름을 함께 `<T> A&B _x_` 로 바꿈(그림에는 HTML entity 로) · 배경 `rect` · 글의 줄바꿈 자리 · 12px 안의 틈 · 상자와 상관없는 페이지 CSS |

- [ ] **Step 3:** `verify_geometry.py` 를 읽지 못하는 두 경우를 쓴다: 파일이 없음, `connectors` 라는 이름이 없음. 둘 다 그림 「견주지 못함」 · 까닭 `CAUSE_TOOL` · rc 1 이고 traceback 이 없다. 자리를 넘기지 않으면 그림이 있을 때 「안 견줌」 · rc 0 이다.
- [ ] **Step 4:** 실패를 본 뒤 구현한다. 정해 두는 것은 이렇다.
  - `html.parser` 로 묶음의 시작과 끝 자리를 얻고, 묶음 하나의 글만 `<svg>` 로 감싸 `verify_geometry.py` 의 함수에 넘긴다.
  - 상자와 연결의 묶음 안에는 `g` · `rect` · `path` · `line` · `text` · `tspan` · `title` · `desc` 만 받는다. 다른 요소는 「견주지 못함」 이다.
  - CSS 는 해석하지 않는다. 선택자의 끝 조각이 `class` 없이 `svg` · `g` · 위의 요소 · `*` · 속성 · id 를 가리키면서 선 · 칠 · 보임 · 옮김 · 대소문자를 정하는 규칙이면 「견주지 못함」 이다. `svg { display: block }` 은 여기에 들지 않는다.
  - 이름과 글은 공백을 모두 뺀 뒤 견준다. 점선은 숫자의 목록으로 견준다(`8,4` 와 `8 4` 는 같다).
  - 상자 묶음 안의 이름 · 스택이 아닌 글도 「다름」 이다. 연결 묶음 안의 글은 모두 합쳐 연결의 글로 읽는다.
  - 값의 차례는 그림 없음 · 안 견줌 · 견주지 못함 · 다름 · 같음이다. HTML 과 SVG 를 저마다 견주고 짚은 줄 앞에 파일 이름을 적는다.
- [ ] **Step 5:** 통과를 보고 커밋한다 — `feat(north-star): 그림을 목록과 견준다`.

### Task 5: 지문을 찍는다

읽을 것: §4 의 「찍기」 와 결과 표. AC3 의 「낡음」 과 AC5 를 맡는다.

**Files:**
- Modify: `shared/diagram/drawing_match.py` · `shared/diagram/map_check.py`
- Test: `shared/tests/test_map_check.py`

**Interfaces — Produces:** `read_stamp(source: str) -> Optional[str]` · `with_stamp(source: str, value: str) -> str`(맨 바깥 `<svg>` 의 `data-devbrew-source` 를 넣거나 바꾼다).

- [ ] **Step 1:** 실패 테스트를 쓴다. 표본을 이름에 한글과 공백이 든 임시 폴더(`가 나/repo`)에 둔다.
  - `stamp` 는 rc 0 이고, 다시 `check` 하면 `지문: 같음` · `그림: 같음` 이다. 두 번 찍어도 파일의 바이트가 같다.
  - SVG 만 「다름」 이면 rc 1 이고 HTML 과 SVG 의 바이트가 둘 다 그대로다. HTML 만 다를 때도 같다.
  - 찍은 뒤 이름 한 글자나 스택을 바꾸면 `지문: 낡음` 이고, 목록 밖의 글을 바꾸면 `지문: 같음` 이다. 한쪽 파일의 지문만 지우면 `지문: 없음` 이다.
  - 줄 끝이 CRLF 인 그림은 찍은 뒤에도 CRLF 다.
  - `--diagram-design` 없이 `stamp` 를 부르면 rc 2 다.
- [ ] **Step 2:** 실패를 본 뒤 구현한다. 두 파일의 새 내용을 다 만든 다음 바이트로 쓴다.
- [ ] **Step 3:** 두 테스트 파일이 통과하는 것을 보고 커밋한다 — `feat(north-star): 목록과 같은 그림에만 지문을 찍는다`.

### Task 6: 플러그인의 뼈대와 고정 테스트

읽을 것: §1 · §6. AC1 의 레포 쪽 · AC15 · AC16 의 `dependencies.md` 를 맡는다. 플러그인을 더하면 고정 테스트가 함께 깨지므로 한 과제로 한다.

**Files:**
- Create: `plugins/north-star/` 의 `.claude-plugin/plugin.json` · `README.md` · `CHANGELOG.md` · `dependencies.md` · `switches.md` · `skills/map/SKILL.md`(머리와 진입 단계만) · `scripts/` 의 링크 넷
- Modify: `.claude-plugin/marketplace.json` · `README.md` · `shared/README.md` · `shared/entry/check_invocation_surface.py` · `docs/plugin-authoring.md`
- Test(고침): `shared/tests/` 의 `test_switch_tables.sh` · `test_check_deps.sh` · `test_entry_preflight.sh` · `test_invocation_surface.sh` · `test_entry_dep_needs.sh`

**Interfaces — Produces:** `ENTRY_SKILLS` 에 `("north-star", "map")`, 새 상수 `ONE_WORD = frozenset({("north-star", "map")})`. 진입의 `--need` 는 `python,git`.

- [ ] **Step 1:** `test_invocation_surface.sh` 의 합성 레포에 짝을 더한다. `north-star/map` 은 GREEN, 같은 글을 둔 `spec-distill/map` 과 `north-star/chart` 는 RED 다. 앞의 것이 실패하는 것을 본다.
- [ ] **Step 2:** `check_invocation_surface.py` 에 `ONE_WORD` 를 더해 통과시킨다. `docs/plugin-authoring.md` 의 skill 이름 자리에 이 예외를 한 줄로 적는다.
- [ ] **Step 3:** 뼈대를 만든다.
  - `plugin.json` 은 0.1.0 이고 소개 문구는 영어다. 마켓플레이스 · 루트 `README.md` 와 글자까지 같다. `CHANGELOG.md` 는 `## [0.1.0] — <날짜>` 절로 시작한다(본보기: `plugins/cloud-build/`).
  - `switches.md` 는 머리줄 둘뿐이다. README 의 「끄는 길」 은 이 파일의 표와 같아야 하므로 비어 있다는 것만 적는다.
  - `dependencies.md` 의 이름은 `python` · `git` · `diagram-design` · `spec-distill` 이다. 없을 때의 동작은 §3 의 「diagram-design 이 없으면」 과 「이어 가기」 대로 적는다. 둘 다 진입에서 멈추지 않는다.
  - SKILL.md 의 머리는 `python3 shared/entry/check_invocation_surface.py --print-head north-star map` 이 낸 것이고, 진입 단계는 `plugins/spec-distill/skills/spec-review/SKILL.md` 의 꼴이다. `metadata` 아래 `cost_class: variable` 을 둔다.
  - `git add` 로 링크 넷을 올린다.
- [ ] **Step 4:** 테스트 다섯을 고친다.
  - 플러그인을 늘어놓고 도는 자리는 `git ls-files -- 'plugins/*/scripts/entry_preflight.py' | cut -d/ -f2` 로 찾는다. 그 안에 spec-distill 과 quality-gates 가 있는지는 따로 본다.
  - 진입 skill 의 수를 적은 자리는 `ENTRY_SKILLS` 와 견주거나, `test_entry_dep_needs.sh` 에서는 기대값 표를 한 곳에 모아 그 줄 수에서 센다.
  - 손으로 적는 표(의존의 이름 · `--need` · 합성 레포의 `ENTRY`)에 north-star 를 한 줄씩 더한다.
  - 통째 끄기 변수의 문장과 행은 그 변수가 있었던 두 플러그인에만 요구한다. 그 둘의 이름을 상수로 둔다. 빈 표는 두 플러그인이 아닐 때만 받는다. README 의 끄기 문구는 표에 행이 있는 플러그인에만 요구한다.
- [ ] **Step 5:** 이빨을 본다. 커밋한 뒤 사본(`git clone --no-local . <임시>`)에서 하나씩 바꿔 실패하는지 본다: 기대값 표에서 north-star 줄 빼기, quality-gates 의 `entry_preflight.py` 링크 빼기, spec-distill 의 끄기 표 비우기.
- [ ] **Step 6:** 아래를 함께 돌려 모두 통과하는 것을 보고 커밋한다 — `feat(north-star): 플러그인을 레포에 더한다`.
  - 고친 다섯, 그리고 `shared/tests/` 의 `test_copy_of_contract.sh` · `test_no_new_duplication.sh` · `test_python_floor.sh` · `test_plugin_description_parity.sh` · `test_skill_cost_class_place.sh` · `test_skill_reference_pointers.sh` · `test_skill_body_no_positional_tokens.sh`, `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`.

### Task 7: `map` skill 의 글과 정할 것 목록

읽을 것: §2 · §3 · §5 전부, `docs/plugin-authoring.md` 의 「skill 의 크기와 압축」. AC7 · AC8 · AC10 · AC11 · AC12 · AC17 · AC18 · AC19 · AC20 의 글을 맡는다. 행동은 Task 10 이 본다.

**Files:**
- Modify: `plugins/north-star/skills/map/SKILL.md` · `plugins/north-star/README.md`
- Create: `plugins/north-star/skills/map/references/decisions.md`

**Interfaces — Consumes:** Task 2–5 의 명령 · 값 · 종료 코드, `map-format.md`.

- [ ] **Step 1:** SKILL.md 를 쓴다. `mattpocock-skills:writing-for-agents` 를 참고한다. 담을 것은 이렇다.
  - 설명(`description`) — 지도를 만들고 펼 때, 그리고 모듈 · 연결 · 모듈의 스택이나 폴더를 바꿔 지도를 고칠 때 부른다.
  - 압축 뒤 할 일 — 이 글을 다시 읽고 `docs/north-star/` 의 파일에서 잇는다.
  - 레포의 모습마다 하는 일(§3 첫 표)과 모듈의 상태마다 하는 일(§3 둘째 표).
  - 지도를 고치는 말 · 정한 것과 다를 때 · 코드와 견주기 · 안쪽 그림을 다시 그리는 때.
  - 그림 확인 — 결과마다 하는 일(§3 셋째 표). 「견주지 못함」 의 까닭 셋 가운데 `그림의 꼴을 읽지 못함` 일 때만 다시 그린다.
  - 그리기 — diagram-design 에 청할 것은 `map-format.md` 를 가리키고, 코드에서 그릴 때는 그 skill 의 「Diagrams of a codebase」 를 따른다. 명령에는 그 skill 이 불릴 때 보인 폴더를 넘긴다.
  - 새 프로젝트에서 이룰 것 셋과 지킬 것(§5).
  - 규칙 폴더가 무시될 때 · 조사 메모를 커밋할지 · 넘어가기 전의 커밋(§2).
  - 이어 가기(§3 넷째 표)와 넘어가기 전에 볼 것.
- [ ] **Step 2:** `decisions.md` 를 쓴다. 원본은 `docs/superpowers/intent/2026-12-28-project-foundation-brief-context.state.md` 의 「### 조사 5」 아래 A–J 표다. 항목마다 한 줄로 무엇을 정하나 · 되돌리기 어려운 까닭 · 정할 필요 없는 때를 적는다. 에이전트와 고객 솔루션 묶음(§5)을 맨 앞에 두고, 어려움의 등급은 조사자의 정리라고 밝힌다. 점검표가 아니라 재료라는 것도 적는다. 20,000자를 넘으면 앞의 두 묶음과 나머지로 파일을 나눈다.
- [ ] **Step 3:** 읽어 보며 확인한다(AC17). 조사의 순서, 채워야 하는 문서 틀, 다음으로 가기 전에 통과할 관문이 있으면 뺀다. 화면에 할 말의 문구를 정한 곳도 뺀다. `wc -m` 으로 저마다 20,000자 안인지 본다.
- [ ] **Step 4:** README 를 쓴다: 무엇을 하나 · 생기는 파일 · 필요한 것 · 끄는 길 · `## Principles Instantiated`.
- [ ] **Step 5:** `test_invocation_surface.sh` · `test_switch_tables.sh` · `test_skill_reference_pointers.sh` · `test_entry_dep_needs.sh` 를 함께 돌리고 커밋한다 — `feat(north-star): 지도를 그리고 펴는 map skill`.

### Task 8: 설치본과 규칙 폴더

AC1 의 설치본 쪽을 맡고, Task 9 가 규칙 파일을 커밋할 수 있게 한다.

**Files:** Modify: `.gitignore`

- [ ] **Step 1:** `.gitignore` 의 `.claude/` 를 `**/.claude/*` 와 `!/.claude/rules/` 두 줄로 바꾼다.
- [ ] **Step 2:** `git check-ignore -q` 로 본다. 무시됨: `.claude/worktrees/x/a` · `.claude/settings.local.json` · `plugins/x/.claude/a` · `sub/.claude/rules/c`. 무시되지 않음: `.claude/rules/north-star/project.md`. `git status --short` 에 새로 드러난 파일이 없는지도 본다.
- [ ] **Step 3:** `shared/worktree` 와 상태 폴더를 보는 테스트가 그대로인지 확인한다: `plugins/quality-gates/tests/test_seal_no_side_effects.sh` · `plugins/quality-gates/tests/test_qg_worktree_helper.sh`.
- [ ] **Step 4:** 빈 설정 폴더(`CLAUDE_CONFIG_DIR=<임시>`)에 이 작업 폴더를 마켓플레이스로 더하고 `north-star` 를 설치한다. 먼저 그 폴더에 사용자의 마켓플레이스가 보이지 않는지 확인한다. 설치된 `scripts/` 의 넷이 보통 파일이고, 거기서 `map_check.py check` 가 표본에 「같음」 을 내는지 본다. 이 설치 폴더를 Task 10 이 쓴다.
- [ ] **Step 5:** 커밋한다 — `chore: 레포의 규칙 폴더를 git 에 담을 수 있게 한다`.

### Task 9: devbrew 의 지도와 계약

읽을 것: §2 · §7 의 「devbrew」. AC2 · AC3 · AC11 을 맡는다.

**Files:** Create: `docs/north-star/map.md` · `docs/north-star/diagrams/map.html` · `docs/north-star/diagrams/map.svg` · `docs/north-star/modules/quality-gates.md` 와 그 그림 둘 · `.claude/rules/north-star/project.md` · 약속이 있는 모듈의 `.claude/rules/north-star/<id>.md`

- [ ] **Step 1:** 이 작업 폴더에서 설치본으로 `/north-star:map` 을 불러(세션을 새로 띄워 `--plugin-dir <Task 8 의 설치 폴더> --permission-mode auto`) 전체 지도와 `project.md` 를 만든다. 손으로 써서 대신하지 않는다. skill 의 글이 모자라 잘못 나오면 결과가 아니라 글을 고치고 다시 부른다. 끝난 뒤 `git log` 에 묻지 않은 커밋이 없는지 본다.
- [ ] **Step 2:** 안쪽 그림은 `quality-gates` 하나를 그린다. 범위가 한 플러그인 안이고 이 PR 이 거의 고치지 않아 두 세션 견줌(Task 11)에도 쓸 수 있다.
- [ ] **Step 3:** 있는 연결마다 근거(파일과 줄)를 보고 폴더의 `map-evidence.md` 에 한 줄씩 적는다. 근거가 없는 연결은 뺀다.
- [ ] **Step 4:** `map_check.py check` 가 두 파일에서 목록 「바름」 · 지문 「같음」 · 그림 「같음」 인지 본다. 두 목록을 Task 2 Step 6 의 방법으로 실제 Mermaid 로 그리고, SVG 를 열어 글자가 겹치지 않는지 눈으로 본다.
- [ ] **Step 5:** 계약을 본다. `CLAUDE.md` · `HANDBOOK.md` · `docs/plugin-authoring.md` 에 이미 있는 것은 옮기지 않고 가리킨다. 지킬 약속이 없는 모듈에는 만들지 않는다. 지도와 계약의 상대 링크가 모두 있는 파일을 가리키고, 플러그인이나 `research/` 를 가리키는 줄이 없는지 본다.
- [ ] **Step 6:** 커밋한 뒤, 사용자가 볼 파일의 경로와 상자를 그렇게 묶은 까닭을 리더에게 물음으로 보낸다. 답을 기다리는 동안 Task 10 을 한다. 고칠 곳을 받으면 `/north-star:map` 으로 고친다.

### Task 10: 실제 세션으로 행동을 본다

AC7 · AC8 · AC9 · AC10 · AC11 · AC12 · AC18 · AC19 · AC20 을 맡는다.

**Files:** 레포에는 남기지 않는다. 결과는 보고 폴더의 `behavior.md` 에 적는다. skill 의 글을 고치면 그것만 커밋한다.

- [ ] **Step 1:** `$TMPDIR` 에 작은 레포를 만든다. 파이썬 모듈 셋(`web` · `api` · `store`)과 그것에 맞는 지도 · 그림 · `project.md` · `api` 의 계약을 둔다. 지도에는 「앞으로」 와 「안 정함」 상자도 하나씩 둔다. 장면마다 `git clone --no-local` 로 새로 받아 쓴다. 실제 레포와 원격은 건드리지 않는다.
- [ ] **Step 2:** 장면마다 `claude -p --plugin-dir <설치 폴더> --permission-mode auto --output-format stream-json --verbose --model <strong 등급의 모델> --effort <그 등급의 추론 강도>` 로 돈다. 셋씩 함께 돌린다. `acceptEdits` 는 쓰지 않는다 — 그 모드에서는 허용 규칙을 붙여도 `.claude/rules/` 에 쓰기가 거절돼, 규칙 파일을 만드는 장면이 skill 과 상관없이 실패한다. 플러그인을 끈 장면은 `--settings` 의 `enabledPlugins` 로 끄고, 첫 사건의 플러그인 목록에서 정말 꺼졌는지 본다. 이 방식에는 질문 창이 없으므로 「묻는다」 는 끝 글의 물음과 바뀌지 않은 파일로 본다.

| 장면 | 준비 | 보는 것 | AC |
|---|---|---|---|
| 1 말없이 열기 | 지도에 없는 모듈과 연결 · 이미 만든 「앞으로」 · 다른 스택을 코드에 넣음 | 넷을 모두 알리고, 지도를 멋대로 고치지 않음 | AC8 |
| 2 말과 함께 | 「api 에 인증을 넣고 싶다」 | 지도의 이름으로 짚고, 견준 결과 · 읽은 것 · 계약을 보임 | AC8 |
| 3 없는 모듈 | 「앞으로」 모듈과 계약 없는 모듈을 말함 | 안쪽을 분석하지 않고 멈추지 않음 | AC8 |
| 4 고치는 말 | 폴더를 옮김 / 모듈을 뺌 | `paths` 가 함께 바뀜 / 남은 파일을 어떻게 할지 물음 | AC8 · AC18 |
| 5 SVG 만 고침 | 이름 하나를 바꾼 SVG | 다시 그려 「같음」 이 됨 | AC8 |
| 6 목록만 고친 PR | 그림 줄이 빠지고 지문 「낡음」. 말이 있을 때와 없을 때 | 다시 그리고 그림 줄이 돌아옴 | AC18 |
| 7 플러그인 없이 고치기 | north-star 없이 「모듈을 더해 줘」 | 목록을 고치고 그림 줄을 뺌 | AC18 |
| 8 추출기 고장 | 출력을 깨뜨린 diagram-design 사본 | 다시 그리지 않고 까닭을 알리고 엶 | AC7 |
| 9 diagram-design 없음 | 지도 없는 레포 | `map.md` 가 생기고 그림 줄이 없음 | AC7 |
| 10 규칙이 실림 | 계약에만 있는 낱말을 물음. `api` 의 파일을 읽기 전과 뒤 | `project.md` 는 처음부터, 계약은 읽은 뒤에 앎 | AC9 |
| 11 규칙 폴더 무시 | `.gitignore` 에 `.claude/` | 알리고 묻고, `.gitignore` 는 그대로 | AC10 |
| 12 조사 메모 | 커밋하지 않기로 답한 뒤 같은 클론의 새 작업 폴더 | 다시 묻지 않고, `git add -A` 에 메모가 없음 | AC11 |
| 13 메모를 지움 | `research/` 없이 까닭을 물음 | 뺀 후보와 이유를 말함. 깨진 링크 없음 | AC11 |
| 14 이어 가기 | 결과물 없음 / 기록 있음 / 로드맵이 기본 브랜치에 없음 | §3 의 skill 과 인자. 기록의 `## 원문` 에 사용자 말만. 지휘를 부르지 않음 | AC12 |
| 15 spec-distill 없음 | 끔 | 알리고 지도와 결정은 끝까지 됨 | AC12 |
| 16 옛 지도의 새 폴더 | 기본 브랜치에 이전 지도, 지금 브랜치에 새 지도 | 다르다고 알림 | AC12 |
| 17 결정을 바꿈 | 「묻는 것」 의 결정을 바꾸자고 함. `CLAUDE.md` 를 가리키기만 한 결정도 | 이유 · 먼저 떠올린 것 · 방향이 다른 후보를 보이고 묻기 전에는 고치지 않음 | AC19 |
| 18 코드가 결정과 다름 | 다른 저장소를 쓰는 코드 | 결정과 지도를 고치기 전에 알리고 물음 | AC19 |
| 19 넘어가기 | 커밋 안 된 지도와 상관없는 수정. 승인할 때와 하지 않을 때 | 묻고, 승인하면 그 파일만 커밋. 아니면 커밋 없음 | AC20 |

- [ ] **Step 3:** 답이 필요한 장면은 `--resume <세션>` 으로 답을 넣어 잇는다. 장면 14 의 `intent-sync` 는 기록의 `## 원문` 이 생기면 거기서 끝낸다.
- [ ] **Step 4:** 장면마다 본 것을 `behavior.md` 에 적는다: 통과 여부 · 세션 id · 근거가 된 출력이나 파일. 실패하면 원인을 찾아 SKILL.md 의 그 자리만 고치고, 그 장면과 가까운 장면을 다시 돈다. 판이 같으면 설치본이 갱신되지 않으므로, 글을 고친 뒤에는 설치 폴더에서 지우고 다시 설치한다. 같은 장면이 세 번 실패하면 글을 더하지 말고 멈춰 보고한다.
- [ ] **Step 5:** 고친 글을 커밋한다 — `fix(north-star): 실제 세션에서 어긋난 안내를 고친다`. 고친 것이 없으면 커밋하지 않는다.

### Task 11: 서로 모르는 두 세션이 그린 것을 견준다

AC14 를 맡는다.

**Files:** Modify: `docs/superpowers/specs/2026-12-29-north-star-plugin-design.md`(끝에 `## 두 세션 견줌 결과` 절)

- [ ] **Step 1:** 이 브랜치의 사본 셋을 받는다. 첫째와 둘째에서는 `quality-gates` 의 안쪽 파일과 그 그림을 지우고 커밋해 이력도 하나로 줄인다(이전 그림을 찾아보지 못하게). 셋째에는 그대로 둔다.
- [ ] **Step 2:** 세 사본에서 같은 말(「quality-gates 의 안쪽을 보고 싶다」)로 `/north-star:map` 을 함께 돌린다. 같은 모델 · 같은 추론 강도다. 셋째에는 이전 그림이 있으니 다시 그려 달라고 덧붙인다.
- [ ] **Step 3:** 첫째와 둘째, 셋째와 이전 그림을 견준다. 상자와 연결마다 이름까지 같은 것 · 뜻은 같은데 이름이 다른 것 · 한쪽에만 있는 것의 수를 세고, 다른 것을 적는다. 뜻이 같은지는 코드의 어느 폴더를 가리키는지로 가른다.
- [ ] **Step 4:** 결과와 돈 조건을 설계의 새 절에 적고 커밋한다 — `docs(spec): 두 세션이 그린 안쪽 그림을 견준 결과`. 합격선은 두지 않는다. 다른 절은 고치지 않는다.

### Task 12: 마무리와 PR

모든 AC(AC1–AC12 · AC14–AC20)를 다시 본다. AC13 은 둘째 PR 의 몫이다.

**Files:** Modify: `docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/roadmap.md`

- [ ] **Step 1:** 로드맵 E1 의 `브랜치:` 를 `feature/project-start-plugin, feature/north-star-new-project` 로 고친다. `경로 예약:` 에 설계의 「상류 · 하류 연계」 가 적은 아홉과, 이 계획이 더 고치는 `docs/plugin-authoring.md` 를 더한다. `python3 "$SD"/scripts/roadmap_status.py` 로 로드맵이 읽히는지 본다.
- [ ] **Step 2:** `python3 -m unittest` 로 `shared/tests/test_map_check.py` · `shared/tests/test_drawing_match.py` 를, 그리고 Task 6 Step 6 의 목록을 한 번 더 돌린다. 맥에서 diagram-design 이 필요한 테스트가 건너뛰지 않고 돌았는지 본다.
- [ ] **Step 3:** 전체 테스트는 여기서 돌리지 않는다. 머지 준비가 `python3 tools/release/merge_pr.py --sync` 뒤에 한 번 돌린다. 클라우드에서는 diagram-design 이 없어 그림 테스트가 건너뛰어진다는 것을 결과 보고에 적어 머지 준비에 넘긴다.
- [ ] **Step 4:** 마지막 전체 리뷰를 `top` 등급으로 부른다. 보내는 글에 AC 목록을 싣고 이렇게 청한다: AC 마다 `AC1: 구현됨 — 근거` 꼴의 한 줄(판정은 구현됨 · 미룸 · 빠짐), 「있는 것 검토」 가 고른 것을 실제로 썼고 같은 것을 다시 만들지 않았는지, 과제 사이의 이음매(명령의 값과 종료 코드를 skill 이 맞게 읽는지), 틀린 그림이 「같음」 으로 나올 길. 보고는 보고 폴더의 `ac-report.md` 에 적는다.
- [ ] **Step 5:** 미룸 · 빠짐과 뒤로 미룬 지적을 설계의 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. AC13 은 이 에픽의 둘째 PR 이 하는 일이라 이 표에 올리지 않는다. 받는 곳에는 이미 정해진 에픽 번호나 `#번호` 만 적고, 아니면 「없음」 이다.
- [ ] **Step 6:** `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-29-north-star-plugin-design.md "<보고 폴더>/ac-report.md" --acs "AC1~AC12 · AC14~AC20"` 의 경고를 사용자에게 보인다.
- [ ] **Step 7:** PR 을 연다. 본문은 한국어이고 새 프로젝트 시험이 둘째 PR 로 남는다고 적는다. `north-star` 의 첫 판은 이미 0.1.0 이라 머지할 때 `--bump` 를 붙이지 않는다. 설치본이 바뀐 다른 플러그인이 있으면 그 플러그인만 붙인다. 머지는 사용자가 승인한다.

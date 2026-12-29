# north-star

프로젝트에 무엇이 있고 어떻게 이어지는지를 지도로 남기고, 바꾸기 전에 물어야 할 결정을 에이전트가 늘 읽는 자리에 둔다. `/north-star:map [<하고 싶은 말>]` 로 부른다.

- **코드가 있는 레포** — 코드를 읽어 모듈 · 연결 · 기술 스택의 지도를 그린다.
- **새 프로젝트** — 되돌리기 어려운 결정을 조사하고 함께 정한 뒤 첫 지도를 그린다.
- **지도가 있는 레포** — 지도를 펴고, 코드와 달라 보이는 곳을 알린다. 할 말을 함께 적으면 닿는 모듈을 짚는다.

## 생기는 파일

| 자리 | 담는 것 |
|---|---|
| `docs/north-star/map.md` · `modules/<id>.md` | 지도. mermaid 목록이 원본이고 그림은 목록대로 그린다 |
| `docs/north-star/diagrams/` | 그림(HTML · SVG) |
| `docs/north-star/research/` | 새 프로젝트를 정하며 조사한 것. 커밋할지는 프로젝트마다 한 번 묻는다 |
| `.claude/rules/north-star/project.md` | 세션마다 실리는 결정과 까닭 |
| `.claude/rules/north-star/<id>.md` | 모듈의 약속. 그 모듈의 파일을 읽을 때 실린다 |

커밋은 묻고 나서 한다. Claude Code 가 `.claude/rules/` 에 파일을 쓸 때 권한을 물을 수 있다.

## 필요한 것

- Python 3 와 git.
- [diagram-design](https://github.com/cathrynlavery/diagram-design) — 그림을 그린다. 없으면 mermaid 목록만 남는다.
- spec-distill — 첫 기능으로 넘어갈 때 부른다. 없어도 지도와 결정은 끝까지 된다.

없을 때의 동작은 [`dependencies.md`](dependencies.md) 에 있다.

## Principles Instantiated

- **그림을 믿기 전에 견준다.** 그림에 실제로 적힌 이름 · 스택 · 글 · 방향 · 선의 모양을 목록과 견주고, 같을 때만 지문을 찍는다. 지키는 장치는 `scripts/map_check.py` 다.
- **확인하지 못한 것을 같다고 하지 않는다.** 그림이나 추출기를 읽지 못하면 까닭과 함께 「견주지 못함」 을 낸다. 이 명령은 코드를 보지 않으므로 지도가 코드와 맞다고도 하지 않는다.
- **묻고 나서 바꾼다.** 되돌리기 어려운 결정 · 커밋 · `.gitignore` 는 답을 받은 뒤에 고친다. 지키는 장치는 skill 의 글과 프로젝트에 남기는 `project.md` 다.
- **지도가 낡는 것을 막지는 않는다.** PR 을 막거나 알리는 장치는 없다. 지도를 펼 때 견준다.

## 끄는 길

Claude Code 의 플러그인 끄기(`/plugin`)로 끈다. 끄기 변수는 없어서 표가 비어 있다.

<!-- switches:begin -->
| 이름 | 끄는 것 | 상태 | 대신할 길 |
|---|---|---|---|
<!-- switches:end -->

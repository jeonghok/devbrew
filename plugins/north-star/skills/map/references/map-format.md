# 지도 적는 법

`docs/north-star/map.md` 와 `docs/north-star/modules/<id>.md` 의 꼴, 그리고 그림에 다는 표시다. 목록이 원본이고 그림은 목록대로 그린다. `map_check.py` 가 이 꼴을 읽는다.

## 파일

| 파일 | 담는 것 | 그림 |
|---|---|---|
| `docs/north-star/map.md` | 전체 지도 | `docs/north-star/diagrams/map.html` · `map.svg` |
| `docs/north-star/modules/<id>.md` | 모듈 하나의 안쪽 | `docs/north-star/diagrams/<id>.html` · `<id>.svg` |

두 파일의 꼴은 같다. `modules/<id>.md` 의 `<id>` 는 `map.md` 의 상자 id 다.

- **그림 줄** — `![<설명>](diagrams/map.svg)`. 안쪽 파일에서는 `../diagrams/<id>.svg` 다. 지금 목록대로 그린 그림이 있을 때만 둔다.
- **`## 구조`** — mermaid 블록 하나.
- **`## 모듈`** — 상자마다 한 줄.
- **`- 본 커밋: <해시>`** — 안쪽 파일에만, `## 구조` 앞에 둔다. 코드에서 그렸을 때 그 코드의 커밋이다.
- **`## 기술 스택` · `## 안 정함`** — `map.md` 에만 둔다. 꼴은 자유다. 앞의 절에는 여러 모듈이 함께 쓰는 것만 적는다. 안 정한 것이 없으면 뒤의 절은 두지 않는다.

## 예

````markdown
# 주문 알림 — 지도

![주문 알림의 구조](diagrams/map.svg)

## 구조

```mermaid
flowchart LR
  classDef planned stroke-dasharray: 8 4
  classDef open stroke-dasharray: 2 3
  web["주문 화면"]
  api["주문 받기"]
  store["주문 저장소"]
  notify["알림 보내기"]:::planned
  login["로그인"]:::open
  web -->|"주문을 넣는다"| api
  api -->|"저장한다"| store
  api -.->|"끝난 주문을 넘긴다"| notify
  web -.-> login
```

## 모듈

- **주문 화면** · web · 있음 · Next.js, TypeScript · web/ — 사용자가 주문을 넣고 상태를 본다
- **주문 받기** · api · 있음 · FastAPI · services/api/ — 주문을 확인하고 저장한다
- **주문 저장소** · store · 있음 · PostgreSQL · db/ — 주문과 상태를 보관한다
- **알림 보내기** · notify · 앞으로 · — · — — 끝난 주문을 사용자에게 알린다
- **로그인** · login · 안 정함 · — · — — 누가 주문하는지 확인한다

## 기술 스택

- 배포: Docker, GitHub Actions

## 안 정함

- 로그인을 직접 둘지 고객사의 것을 쓸지
````

## `## 구조`

한 줄에 상자 하나나 연결 하나만 적는다. 위의 예에 나온 줄의 꼴만 읽힌다. 주석이나 묶음(`subgraph`)은 쓰지 않는다.

- **머리** — `flowchart <방향>` 과 `classDef` 두 줄. 두 줄은 예의 글자 그대로 둔다. 쓰지 않는 상태라도 둔다.
- **상자** — `<id>["<이름>"]`. 앞으로 만들 것은 뒤에 `:::planned`, 안 정한 것은 `:::open` 을 붙인다. 표시가 없으면 있는 것이다. id 마다 상자 줄은 하나다.
- **연결** — 있는 것은 `a -->|"<글>"| b`, 앞으로 만들 것은 `a -.->|"<글>"| b`. 글은 없어도 된다(`a --> b`).
  - 두 끝은 모두 상자 줄이 있어야 한다.
  - 앞으로 만들거나 안 정한 상자에 닿으면 점선이다. 점선은 다른 뜻으로 쓰지 않는다. 이미 있는 비동기 호출은 실선이다.
  - 서로 오가면 연결 둘로 적는다. 양쪽 화살표와 화살촉 없는 선은 쓰지 않는다.
- **글** — 이름과 연결의 글은 큰따옴표로 감싼다. 그 안에 큰따옴표, `|`, 역따옴표, ` · ` 는 쓰지 않는다.
- **id** — 영문 소문자로 시작하고 영문 소문자 · 숫자 · 밑줄만 쓴다. 아래 낱말은 쓰지 않는다.
  - `map` · `project`
  - `click` · `call` · `href` · `style` · `class` · `classdef` · `linkstyle` · `subgraph` · `direction` · `end` · `graph` · `flowchart` · `interpolate`

상자 9개나 화살표 12개를 넘으면 확인 명령이 알린다. 막지는 않는다. 상자를 더 크게 묶고, 나눠 보고 싶은 것은 그 모듈의 안쪽 파일로 옮긴다.

## `## 모듈`

`- **<이름>** · <id> · <있음 | 앞으로 | 안 정함> · <기술 스택> · <폴더> — <한 줄 역할>`

이름 · id · 상태는 `## 구조` 와 같다. 스택이 여럿이면 쉼표로 잇는다. 스택이나 폴더가 없으면 그 칸에 `—` 를 적는다. 이 절에는 다른 목록이나 ` · ` 가 든 다른 글을 두지 않는다. 모듈 줄을 잘못 적은 것으로 읽힌다.

## 그림

diagram-design 의 구조 그림(architecture)으로 HTML 을 만들고, 그 skill 의 `export_svg.py --system-fonts` 로 SVG 를 내보낸다. 그 skill 의 기본과 다르게 아래를 지킨다. 견주는 명령이 이것을 읽는다.

**글과 선**

- 이름 · 스택 · 연결의 글은 목록의 글자 그대로 쓴다. 줄은 나눠도 된다. 대문자로 바꾸거나 줄이지 않고, 상자를 합치지 않는다. 글이 길어 그림이 나빠지면 목록에 쓸 더 짧은 글을 제안한다.
- 상자에는 이름과 스택만 적는다. 스택이 `—` 이면 이름만 적는다. 종류 꼬리표와 뜻 없는 강조색은 쓰지 않는다.
- 상자는 60×40 이상인 `rect` 다. 선의 끝은 상자의 테두리에 닿고, 화살촉은 끝에만 `marker-end` 로 단다.
- 선의 모양은 상태를 뜻한다.

| 상태 | 목록 | `data-state` | 상자의 `stroke-dasharray` | 연결의 `stroke-dasharray` |
|---|---|---|---|---|
| 있음 | 표시 없음 · `-->` | `built` | 적지 않는다 | 적지 않는다 |
| 앞으로 | `:::planned` · `-.->` | `planned` | `8 4` | `5 4` |
| 안 정함 | `:::open` | `open` | `2 3` | 없다 |

**표시**

```html
<g data-from="api" data-to="notify" data-state="planned">
  <path d="M 416,144 H 544" fill="none" stroke="#4f5d75" stroke-dasharray="5 4" marker-end="url(#map-arrow)"/>
  <rect x="432" y="120" width="96" height="16" fill="#f5f5f5"/>
  <text x="480" y="132" text-anchor="middle">끝난 주문을 넘긴다</text>
</g>
<g data-object-id="notify" data-state="planned">
  <rect data-part="border" x="544" y="112" width="128" height="64" fill="#ffffff" stroke="#2d3142" stroke-dasharray="8 4"/>
  <text data-part="name" x="608" y="148" text-anchor="middle">알림 보내기</text>
</g>
```

- 상자마다 `<g>` 하나에 `data-object-id` 와 `data-state` 를 단다. 그 안의 테두리 · 이름 · 스택에 `data-part` 를 `border` · `name` · `stack` 으로 단다. 테두리는 하나다. 뒤에 까는 `rect` 에는 `stroke` 를 두지 않는다.
- 연결마다 `<g>` 하나에 `data-from` · `data-to` · `data-state` 를 단다. 선 하나와 그 글을 같은 묶음에 둔다.
- 제목과 범례는 `<svg>` 안에 두고 저마다 `<g data-part="title">` · `<g data-part="legend">` 로 묶는다. 범례의 선은 상자에서 12px 넘게 떼어 둔다.
- 이 묶음들 밖에는 글, 화살촉 있는 선, 60×40 이상의 테두리 상자를 두지 않는다. 배경은 괜찮다.
- HTML 파일에 바깥 `<svg>` 는 하나이고 `viewBox` 를 적는다. 상자의 테두리와 연결의 글은 `viewBox` 안에, 이름과 스택의 글은 테두리 안에 둔다. 글의 자리는 `x` · `y` · `dx` · `dy` 로 읽는다.

**읽히는 요소와 속성**

`<svg>` 안에는 아래 것만 쓴다. 묶음 밖의 배경과 장식도 같다. 다른 것이 있으면 「견주지 못함」 이다.

| 요소 | 속성 |
|---|---|
| 모두 | `id` · `role` · `lang` · `data-*` · `aria-*` |
| `g` · `title` · `desc` | 더 없다. 선이나 칠을 `g` 에 적어 물려주지 않는다 |
| `rect` | `x` · `y` · `width` · `height` · `rx` · `ry` · 칠과 선 |
| `path` · `line` | `d` 또는 `x1` · `y1` · `x2` · `y2` · `marker-start` · `marker-end` · 칠과 선 |
| `text` · `tspan` | `x` · `y` · `dx` · `dy` · `text-anchor` · `dominant-baseline` · `font-family` · `font-size` · `font-weight` · `font-style` · `letter-spacing` · `fill` · `fill-opacity` · `opacity` |

- 칠과 선은 `fill` · `fill-opacity` · `opacity` · `stroke` · `stroke-width` · `stroke-opacity` · `stroke-dasharray` · `stroke-linecap` · `stroke-linejoin` 이다.
- 상자의 테두리 · 이름 · 스택과 연결의 선 · 글의 색은 `#rgb` · `#rrggbb` · `rgb(…)` · `rgba(…)` 로 적는다. 투명도가 0 인 색, 색 이름, `var()` · `url()` 은 읽지 않는다.
- 도형 · `text` · `g` 는 `<svg>` 나 `g` 바로 안에, `tspan` 은 `text` 나 `tspan` 안에 둔다. `rect` · `path` · `line` 안에는 `title` · `desc` 만 둘 수 있다. 다른 요소 안에 든 것은 그려지지 않는다.
- SVG 파일은 XML 로 열려야 한다. 손으로 고칠 때 `&` 는 `&amp;` 로 적고, `&nbsp;` 같은 HTML 의 이름은 쓰지 않는다. `<!ENTITY …>` 와 `<?xml-stylesheet …?>` 는 쓰지 않는다. SVG 의 이름공간이 아닌 요소는 `defs` 안에도 두지 않는다.
- HTML 파일의 `<svg>` 안에서는 끝 태그마다 짝이 있어야 한다. 짝 없는 `</p>` 하나로도 브라우저는 그림을 거기서 끝낸다. 주석은 파일 어디에서나 `-->` 로 닫는다.
- 자리 · 크기 · 굵기 · 투명도 · 점선은 단위 없는 수로 적는다. `stroke` 를 적지 않은 배경 `rect` 의 `width` · `height` 만 `100%` 도 된다.
- `transform` · `class` · `style` 은 쓰지 않는다.
- `defs` · `marker` · `pattern` 안은 보지 않는다. 화살촉과 배경 무늬는 거기에 둔다.
- 페이지의 CSS 로 `<svg>` 안의 선 · 칠 · 크기 · 보임을 정하지 않는다. `font-family` · `font-weight` · `font-style` · `letter-spacing` · `color` · `margin` · `padding` 과 `--이름` 변수는 어디에 적어도 된다. `<svg>` 와 그것을 감싼 요소에는 `background` · `border` · `width` · `height` · `display`(`block` · `flex` · `grid`) · `overflow` · `gap` · `line-height` · `text-align` 과 flex · grid 의 배치도 정할 수 있다. 이때 선택자는 `body` · `.frame` 처럼 태그나 클래스로 적는다. `:root` 나 `*` 는 그림 안쪽에도 닿는 것으로 본다.
- `<svg>` 를 감싸는 요소는 `div` · `main` · `figure` · `section` · `article` 만 쓴다.

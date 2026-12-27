#!/usr/bin/env python3
"""quality-pipeline SKILL.md 의 판정 펜스 하나를 뽑아 자리를 채운 셸 파일로 쓴다.

사용: verdict_fence.py <SKILL.md> <표지> <출력 .sh> [이름=값 ...]

- 표지: `<!-- <표지>:begin -->` 와 `<!-- <표지>:end -->` 사이의 첫 ```bash 펜스를 뽑는다.
- 이름이 `QG_ARGS_` 로 시작하면 펜스의 heredoc(정확히 하나) 안에서 `<이름> ` 으로 시작하는 줄의 값을 바꾼다.
  heredoc 끝 표지의 `<8 hex>` 는 시험 값 `deadbeef` 로 바꾼다. 값 안의 줄바꿈은 자리 이름이 없는 이어진 줄이 된다.
  같은 이름을 두 번 주면 뒤 값이 이긴다(호출부가 기본값 뒤에 덮어쓸 값을 준다).
- 그 밖의 이름은 글자 그대로 바꿀 자리표시다(예: `<session-id>=sid1` · `<N>=2`).

펜스 · 표지 · heredoc · 자리 줄을 못 찾으면 stderr 에 사유를 내고 exit 3 — 테스트가 빈 펜스를 돌려 공허하게
통과하지 않게 한다.
"""
import re
import sys


def die(msg):
    print(f"verdict_fence.py: {msg}", file=sys.stderr)
    raise SystemExit(3)


def extract(text, marker):
    begin, end = f"<!-- {marker}:begin -->", f"<!-- {marker}:end -->"
    lines = text.split("\n")
    try:
        b = lines.index(begin)
        e = lines.index(end, b + 1)
    except ValueError:
        die(f"표지 {marker} 의 begin/end 를 찾지 못했다")
    window = lines[b + 1:e]
    try:
        o = window.index("```bash")
        c = window.index("```", o + 1)
    except ValueError:
        die(f"표지 {marker} 안에 bash 펜스가 없다")
    return window[o + 1:c]


NONCE = "deadbeef"
# 여는 줄의 따옴표 꼴은 가리지 않는다 — 따옴표가 빠진 펜스도 채워 돌려야 위조 줄 케이스가 그 결함을 잰다.
OPENER = re.compile(r"""<<(['"]?)([A-Za-z_][A-Za-z0-9_]*_<8 hex>)\1[ \t]*$""")


def fill_slots(body, slots):
    starts = [(i, m.group(2)) for i, m in enumerate(map(OPENER.search, body)) if m]
    if len(starts) != 1:
        die(f"`_<8 hex>` 끝 표지를 쓰는 heredoc 이 {len(starts)}개다(정확히 하나여야 한다)")
    i, term = starts[0]
    if term not in body[i + 1:]:
        die(f"heredoc {term} 의 끝 줄이 없다")
    e = body.index(term, i + 1)
    real = term.replace("<8 hex>", NONCE)
    filled = body[i + 1:e]
    for name, value in slots.items():
        at = [k for k, l in enumerate(filled) if l.startswith(name + " ")]
        if len(at) != 1:
            die(f"자리 {name} 줄이 {len(at)}개다(정확히 하나여야 한다)")
        filled[at[0]] = f"{name} {value}"
    return body[:i] + [body[i].replace(term, real)] + filled + [real] + body[e + 1:]


def main(argv):
    if len(argv) < 4:
        die("인자: <SKILL.md> <표지> <출력 .sh> [이름=값 ...]")
    skill, marker, out = argv[1], argv[2], argv[3]
    with open(skill, encoding="utf-8") as f:
        body = extract(f.read(), marker)
    slots, subs = {}, []
    for pair in argv[4:]:
        if "=" not in pair:
            die(f"이름=값 꼴이 아니다: {pair!r}")
        name, value = pair.split("=", 1)
        if name.startswith("QG_ARGS_"):
            slots[name] = value
        else:
            subs.append((name, value))
    text = "\n".join(fill_slots(body, slots)) + "\n"
    for name, value in subs:
        if name not in text:
            die(f"자리표시 {name!r} 가 펜스에 없다")
        text = text.replace(name, value)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

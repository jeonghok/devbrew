#!/usr/bin/env bash
# AC9 — test_agent_frontmatter_keys.sh 의 이빨 증명. 각 케이스(mutation 은 RED,
# 보강/기준선 케이스는 GREEN) 가 각 want 대로 정확히 나와야 한다.
# RED 가 안 나는 락은 장식이다.
#
# ⚠️ 이 하니스가 증명하는 것은 락 **술어의 모양**뿐이다. *"락이 검증했다고 믿은 값 = 파서가
# 실제로 resolve 하는 값"* 이라는 **의미론적 속성**은 증명하지 않는다 — 실증: 이 하니스는
# v2.14.1 직전 중복 키 `tools : [Write]` 와 NBSP-패딩 `tools: <NBSP>[]` 두 실제 우회를
# **45/45 GREEN 인 채로** 통과시켰다(S-3). 그 속성은 `test_agent_tools_lock_differential.sh`
# 가 담당한다.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
LOCK="$ROOT/plugins/quality-gates/tests/test_agent_frontmatter_keys.sh"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# GC9: mktemp 가드 — 대입 실패 시 trap arm 전에 abort. 빈 변수가 cwd 로 laundering 되면
# trap 의 rm -rf 가 repo 를 지운다.
TMP="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || { echo "FAIL: mktemp 실패"; exit 1; }
[ -n "$TMP" ] && [ -d "$TMP" ] || { echo "FAIL: TMP 가 유효한 디렉토리가 아님"; exit 1; }
trap 'rm -rf "$TMP"' EXIT

FIX="$TMP/plugins/probe/agents"
mkdir -p "$FIX" || exit 1

# 기준선: 이 픽스처는 GREEN 이어야 한다. 아니면 아래 mutation 의 RED 는 무의미하다.
write_agent() {
  printf -- '---\nname: probe\ndescription: fixture\nmodel: inherit\n%s\n---\n\nbody\n' "$1" > "$FIX/probe.md"
}

expect() {  # expect <RED|GREEN> <설명>
  local want="$1" msg="$2"
  if bash "$LOCK" "$TMP" >/dev/null 2>&1; then local got=GREEN; else local got=RED; fi
  assert_eq "$got" "$want" "$msg (want $want, got $got)"
}

echo "== 기준선 =="
write_agent 'tools: Read, Grep, Glob'
expect GREEN "정상 allowlist 는 통과"

echo "== ① allowedTools 재도입 =="
write_agent 'tools: Read, Grep, Glob
allowedTools:
  - Read'
expect RED "allowedTools 재도입"

echo "== ② kebab 재도입 =="
write_agent 'tools: Read, Grep, Glob
allowed-tools:
  - Read'
expect RED "kebab allowed-tools 재도입"

echo "== ③ tools: 제거 =="
write_agent 'disallowedTools:
  - Write'
expect RED "tools: 부재 (카브아웃 없음)"

echo "== ④ 금지 8종 각각을 마커 없이 추가 =="
for t in Write Edit MultiEdit NotebookEdit Agent Bash Monitor 'mcp__*'; do
  write_agent "tools: Read, Grep, Glob, $t"
  expect RED "마커 없는 금지 도구: $t"
done

echo "== ⑤ 다른 도구의 마커만 있는 채 금지 도구 추가 (1:1 매칭 이빨) =="
write_agent '# TOOL-EXCEPTION: Bash — 근거가 있는 척
tools: Read, Grep, Glob, Write'
expect RED "Bash 마커가 Write 를 정당화하지 못함"

# 🔴 위치 독립성 — 이 3건을 지우지 말 것.
# 실측: 토큰 루프의 후행-개행 버그는 **마지막 토큰만** 조용히 버렸다. ④·⑤ 가 전부
# 금지 도구를 맨 뒤에 두기 때문에, 이 3건이 없으면 그 버그가 12/12 GREEN 으로 통과한다.
echo "== 위치 독립성 (마지막-토큰 드롭 회귀 감지) =="
write_agent 'tools: Write, Read, Grep'
expect RED "금지 도구가 맨앞"
write_agent 'tools: Read, Bash, Grep'
expect RED "금지 도구가 중간"
write_agent 'tools: Read, Grep, Monitor'
expect RED "금지 도구가 맨끝"

echo "== 보강: 마커가 있으면 통과 (예외 경로가 실제로 열리는지) =="
write_agent '# TOOL-EXCEPTION: Bash — sandbox executor
tools: Read, Grep, Glob, Bash'
expect GREEN "자기 이름 마커가 있는 금지 도구는 통과"

echo "== 보강: per-tool MCP 정확 이름은 마커 없이 통과 (AC6 과의 정합) =="
write_agent 'tools: Read, mcp__plugin_chrome-devtools-mcp_chrome-devtools__click'
expect GREEN "per-tool MCP 정확 이름은 서버 grant 가 아님"

echo "== 보강: 서버 단위 grant 는 RED =="
write_agent 'tools: Read, mcp__plugin_chrome-devtools-mcp_chrome-devtools'
expect RED "mcp__<server> 서버 단위 grant"
write_agent 'tools: Read, mcp__plugin_chrome-devtools-mcp_chrome-devtools__*'
expect RED "mcp__<server>__* 서버 전체 grant"

# 🔴 adversarial review (Task 8 재현) — YAML-구문 우회 4종. 실 agent 17개는 전부 plain
# 단일 라인 unquoted 라서 오늘은 안전하지만, 락이 이 형태를 못 잡으면 quote/block
# scalar/중복 키로 금지 도구를 숨긴 agent 가 조용히 GREEN 을 받는다.
echo "== ⑥ YAML-구문 우회: 이중 인용 =="
write_agent 'tools: "Read, Grep, Write"'
expect RED "이중 인용 scalar 는 plain 이 아니라 거절(fail-closed)"

echo "== ⑦ YAML-구문 우회: 단일 인용 =="
write_agent "tools: 'Read, Grep, Write'"
expect RED "단일 인용 scalar 는 plain 이 아니라 거절(fail-closed)"

echo "== ⑧ YAML-구문 우회: block scalar (>) =="
write_agent 'tools: >
  Read, Grep, Write'
expect RED "block scalar 뒤에 숨은 진짜 목록은 단일 라인 검증 불가 -> FAIL"

echo "== ⑨ YAML-구문 우회: 중복 tools: 키 (첫 값=무해한 decoy) =="
write_agent 'tools: Read, Grep
tools: Read, Write'
expect RED "중복 tools: 키는 grep -m1 이 decoy 만 보게 만듦 -> FAIL"

echo "== ⑩ YAML-구문 우회: flow-sequence 대괄호 ([...]) =="
write_agent 'tools: [Read, Bash]'
expect RED "flow-sequence 는 토큰이 '[Read'/'Bash]' 로 쪼개져 정확매칭을 피해감 -> FAIL"

# 🔴 adversarial review (iter-1 재현) — YAML-구문 우회 2종 추가. codex 가 ⑪ 을,
# adversarial 이 ⑫ 를 실 픽스처로 재현했다. ⑪ 은 inline 주석, ⑫ 는 anchor 접두.
echo "== ⑪ YAML-구문 우회: 인라인 주석 (tools: Read, Write # 주석) =="
write_agent 'tools: Read, Grep, Glob, Write # 무해해 보이는 주석'
expect RED "인라인 주석 뒤 Write 는 YAML 이 주석을 벗겨 부여 -> 토큰화 前 주석 제거로 잡아야 FAIL"

echo "== ⑫ YAML-구문 우회: anchor 접두 (tools: &a [Read, Write]) =="
write_agent 'tools: &a [Read, Write]'
expect RED "anchor 접두는 flow-seq 가드(\`[\`*)를 피하므로 거절 -> FAIL"

# 🔴 codex iter-1 재검증 적발 — 내 첫 comment-strip 이 YAML-비인식이라 인용 안 `#` 에서
# 잘려 새 우회를 열었다. quote-aware 처리(인용 먼저 벗기고 토큰화)로 봉쇄.
echo "== ⑬ YAML-구문 우회: 인용 안의 # (tools: \"Read, Grep # x, Write\") =="
write_agent 'tools: "Read, Grep # x, Write"'
expect RED "인용 scalar 거절이 인용 안 # 우회를 원천 차단(harness 는 Write 부여)"

echo "== ⑭ YAML-구문 우회: tag (tools: !!seq [Read, Write]) =="
write_agent 'tools: !!seq [Read, Write]'
expect RED "tag(!!seq) 접두는 plain scalar 가 아니므로 거절 -> FAIL"

# 🔴 codex iter-1 재검증(2차) 적발 — 인용 scalar 가 다음 줄로 이어지면 grep -m1 이 첫 줄만
# 봐서 Write 를 놓친다(block-scalar 와 같은 클래스). 인용 전면 거절로 봉쇄.
echo "== ⑮ YAML-구문 우회: multiline 인용 scalar (값이 다음 줄로) =="
write_agent 'tools: "Read,
  Write"'
expect RED "multiline 인용은 첫 줄만 봐서는 Write 를 놓친다 -> 인용 거절로 봉쇄"

echo "== ⑯ YAML-구문 우회: multiline plain scalar (tools: Read,⏎  Write) =="
write_agent 'tools: Read,
  Write'
expect RED "plain 값이 다음 줄로 접히면 continuation 탐지로 거절 (첫 줄만 보면 Write 놓침)"

# 🔴 codex 3차 재검증 적발 — continuation 이 빈 줄을 낀 경우(YAML 은 여전히 한 scalar).
echo "== ⑰ YAML-구문 우회: 빈 줄 낀 multiline plain (tools: Read,⏎<빈줄>⏎  Write) =="
write_agent 'tools: Read,

  Write'
expect RED "빈 줄을 건너뛰고 첫 비어있지 않은 indented 줄을 검사 -> Write continuation 거절"

echo "== 보강: plain 안전 목록의 인라인 주석은 GREEN (주석 제거가 over-reject 아님) =="
write_agent 'tools: Read, Grep, Glob # 정상 주석'
expect GREEN "plain scalar 는 주석 제거 후 통과"

echo "== 보강: 안전해 보여도 인용은 거절(fail-closed; 실 agent 17개는 unquoted plain) =="
write_agent 'tools: "Read, Grep, Glob"'
expect RED "인용 scalar 는 plain 이 아니라 거절 — plain 'Read, Grep, Glob' 로 쓸 것"

# 🔴 v2.14.0 카브아웃 — **리터럴 빈 시퀀스** `tools: []` 하나만 열린다.
# flow-seq 전면 거절의 근거(위 ⑩)는 *"토큰이 쪼개져/숨어 금지 이름 정확매칭을 피한다"* 인데,
# 리터럴 빈 시퀀스에는 **숨길 토큰이 0개**라 그 근거가 적용되지 않는다. 아래 케이스들이
# 카브아웃의 경계를 양방향으로 못 박는다 — 하나라도 GREEN 으로 새면 카브아웃이 flow-seq
# 거절 전체를 무력화한 것이다.
echo "== 카브아웃: 리터럴 빈 시퀀스는 유효한 zero-tool 선언 =="
write_agent 'tools: []'
expect GREEN "tools: [] — 숨길 토큰이 0개라 flow-seq 거절 근거가 적용되지 않는다"
write_agent 'tools:   []'
expect GREEN "tools:   [] — 콜론 뒤 수평 공백은 이미 trim 된다"
write_agent 'tools: []   '
expect GREEN "tools: []<후행공백> — 후행 수평 공백도 이미 trim 된다"

echo "== 카브아웃 경계: 토큰이 하나라도 있으면 여전히 RED =="
write_agent 'tools: [Write]'
expect RED "tools: [Write] — 카브아웃이 이걸 열면 안 된다"
write_agent 'tools: [ Read ]'
expect RED "tools: [ Read ] — 내부 공백이 있어도 토큰이 있으면 거절"
write_agent 'tools: [Read, Write]'
expect RED "tools: [Read, Write] — 다중 토큰 flow-seq 거절 유지(⑩ 과 같은 클래스)"

# `[ ]` 를 **거절**하기로 한 결정과 그 근거:
#   카브아웃 술어는 2바이트 문자열 `[]` 에 대한 **정확 일치**다. 대괄호 안에 무엇이든
#   허용하는 술어는 경계를 가진 술어이고, 경계는 틀릴 수 있다(`[ ]` 를 허용하면 다음은
#   `[  ]`, `[\t]`, `[ , ]` … 열거 게임이 열린다 — 이 파일이 ⑥~⑰ 로 세 라운드에 걸쳐
#   배운 바로 그 게임이다). 보안 컨트롤에서 카브아웃은 **가능한 가장 좁게**가 옳고,
#   `[ ]` 는 zero-tool 을 뜻하려는 저자가 실수로 쓰는 형태도 아니다(실 agent 2개 모두
#   `[]`). 거절 비용은 *"tools: [] 로 쓰라"* 는 명확한 FAIL 메시지 하나다.
echo "== 카브아웃 경계: 내부 공백만 있는 [ ] 도 거절(카브아웃은 정확 일치) =="
write_agent 'tools: [ ]'
expect RED "tools: [ ] — 카브아웃은 리터럴 '[]' 정확 일치이며 그 밖은 열지 않는다"

echo "== 카브아웃 경계: bare tools: (YAML null) 는 계속 거절 =="
write_agent 'tools:'
expect RED "bare tools: 는 YAML null — 런타임이 '키 미설정 = 전 도구 허용'으로 읽을 수 있는 fail-open"

echo "== 카브아웃 경계: [] 뒤에 토큰을 이어 붙이는 우회 =="
write_agent 'tools: [], Write'
expect RED "tools: [], Write — 정확 일치가 아니므로 flow-seq 거절로 떨어진다"
write_agent 'tools: []Write'
expect RED "tools: []Write — 정확 일치가 아니므로 flow-seq 거절로 떨어진다"

echo "== 카브아웃 경계: [] 뒤 continuation 줄 (multiline 가드가 살아있는가) =="
write_agent 'tools: []
  Write'
expect RED "tools: [] 뒤 indented continuation — 카브아웃이 multiline 가드를 건너뛰면 안 된다"

# ── L0: 파서가 못 읽는 frontmatter (PR 3 최종 리뷰 F3) ─────────────────────────
# 런타임 로더는 frontmatter 를 못 읽으면 오류 없이 **파일명 이름 + 전 도구**로 agent 를 싣는다
# (PR 3 관측 태스크 T9 p9). 형태 화이트리스트(L2)는 column-0 줄의 모양만 봐서 아래 셋을 전부
# 통과시켰다 — `tools: Read, Grep, Glob` 이 멀쩡히 보여도 런타임에는 그 allowlist 가 없다.
write_raw() {   # write_raw <name 과 tools 사이에 끼울 줄들>
  printf -- '---\nname: probe\n%s\nmodel: inherit\ntools: Read, Grep, Glob\n---\n\nbody\n' "$1" > "$FIX/probe.md"
}
echo "== L0: 파서가 못 읽는 frontmatter =="
write_raw 'description: "unclosed'
expect RED "description 의 안 닫힌 큰따옴표 — 파서가 못 읽는다 (런타임은 전 도구로 싣는다)"
write_raw "description: 'unclosed"
expect RED "description 의 안 닫힌 작은따옴표 — 파서가 못 읽는다"
write_raw 'description: fixture
color: [red'
expect RED "안 닫힌 flow 값(color: [red) — 파서가 못 읽는다"
echo "== L0 보강: 같은 모양이 닫혀 있으면 통과 (L0 이 over-reject 하지 않는다) =="
write_raw 'description: "closed"
color: [red]'
expect GREEN "닫힌 따옴표 · 닫힌 flow 값은 파싱되므로 통과"

# ── L0 완주 신호 · 인덱스 키잉 · 중복 키 (PR 3 qg iter 1) ─────────────────────────
# L0 는 파이썬이 끝까지 돌았다는 양성 신호(`L0_DONE <파일 수> <위반 수>`)가 있고 셸의 대조가 그와 맞을
# 때만 통과다. (a)(b)(b2)(c)(e1)(e2) 는 수정 전 락에서 전부 GREEN 이었다(결함 재현 — 리포트에 출력).
# (e3) 은 위반 수 대조의 이빨이다(수정 전 락은 경로 키라 이 변형에 흔들리지 않았다).
expect_env() {  # expect_env <RED|GREEN> <설명> <VAR=값…> — 할당은 락 실행에만 얹힌다
  local want="$1" msg="$2"; shift 2
  if env "$@" bash "$LOCK" "$TMP" >/dev/null 2>&1; then local got=GREEN; else local got=RED; fi
  assert_eq "$got" "$want" "$msg (want $want, got $got)"
}
echo "== L0 (a): 같은 매핑의 중복 키 =="
write_raw 'description: fixture
description: 두 번째'
expect RED "description: 두 줄 — 파서는 조용히 마지막 값을 쓰고 L2 의 중복 검사는 tools: 만 센다"

echo "== L0 (b): 파일명에 탭 + 안 닫힌 따옴표 =="
write_agent 'tools: Read, Grep, Glob'
ODDF="$FIX/tab$(printf '\t')name.md"
printf -- '---\nname: oddname\ndescription: "unclosed\nmodel: inherit\ntools: Read, Grep, Glob\n---\n\nbody\n' > "$ODDF"
expect RED "탭이 든 파일명의 안 닫힌 따옴표 — 경로 키 레코드는 대조에 실패해 그 파일의 L0 가 빠졌다"
printf -- '---\nname: oddname\ndescription: closed\nmodel: inherit\ntools: Read, Grep, Glob\n---\n\nbody\n' > "$ODDF"
expect GREEN "탭이 든 파일명이어도 파싱되는 frontmatter 는 통과 (인덱스 대조가 이상한 이름에 over-reject 하지 않는다)"
rm -f "$ODDF"
echo "== L0 (b2): 파일명에 개행 + 안 닫힌 따옴표 =="
ODDF="$FIX/nl"$'\n'"name.md"
printf -- '---\nname: oddname\ndescription: "unclosed\nmodel: inherit\ntools: Read, Grep, Glob\n---\n\nbody\n' > "$ODDF"
expect RED "개행이 든 파일명의 안 닫힌 따옴표 — 경로 키 레코드가 두 줄로 쪼개졌다"
rm -f "$ODDF"

# 파이썬 시작 환경을 흔드는 셀 — PYTHONPATH 앞자리에 둔 모듈이 락의 파이썬에만 얹힌다.
# 주입 디렉토리는 스캔 루트(`$TMP`) **밖**의 형제 mktemp 디렉토리다(PR 3 qg iter 3) — 락은 import 전에 스캔 루트
# 아래의 sys.path 항목을 뺀다. 루트 안에 두면 `yaml.py` 를 싣는 셀(c)이 그 제거로 공허해진다(PyYAML 부재가 아니라
# 진짜 PyYAML 로 읽혀 다른 이유로 RED 가 된다). sitecustomize 는 시작 시 돌아 그 제거와 무관하다.
SHROOT="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || { echo "FAIL: mktemp 실패 (주입 디렉토리)"; exit 1; }
[ -n "$SHROOT" ] && [ -d "$SHROOT" ] || { echo "FAIL: SHROOT 가 유효한 디렉토리가 아님"; exit 1; }
trap 'rm -rf "$TMP" "$SHROOT"' EXIT
SH_NOYAML="$SHROOT/py-noyaml"; SH_NOISE="$SHROOT/py-noise"; SH_MUTE="$SHROOT/py-mute"; SH_ARGV="$SHROOT/py-argv"; SH_SHIFT="$SHROOT/py-shift"; SH_EXIT="$SHROOT/py-exit"
mkdir -p "$SH_NOYAML" "$SH_NOISE" "$SH_MUTE" "$SH_ARGV" "$SH_SHIFT" "$SH_EXIT" || exit 1
printf 'raise ImportError("PyYAML shadowed by the L0 mutation cell")\n' > "$SH_NOYAML/yaml.py"
printf 'import sys\nsys.stderr.write("sitecustomize: startup warning\\n")\n' > "$SH_NOYAML/sitecustomize.py"
cp "$SH_NOYAML/sitecustomize.py" "$SH_NOISE/sitecustomize.py"
printf 'import os, sys\nsys.stdout = open(os.devnull, "w")\n' > "$SH_MUTE/sitecustomize.py"
printf 'import sys\ndel sys.argv[2:]\n' > "$SH_ARGV/sitecustomize.py"
# 위반 레코드(`<i>\t<사유>`)의 인덱스만 100 밀어 찍는다 — 파이썬의 print 를 감싼다. builtins.enumerate 를
# 바꾸면 PyYAML 까지 깨져 셀이 rc 검사로 RED 가 됐다(위반 수 대조를 지운 변이가 안 잡혔다 — 변이 표 M3).
cat > "$SH_SHIFT/sitecustomize.py" <<'PY'
import builtins, re
_print = builtins.print
def _shifted(*args, **kw):
    if args and isinstance(args[0], str):
        m = re.match(r"(\d+)\t", args[0])
        if m:
            args = ("%d\t%s" % (int(m.group(1)) + 100, args[0][m.end():]),) + args[1:]
    return _print(*args, **kw)
builtins.print = _shifted
PY
printf 'import atexit, os, sys\natexit.register(lambda: (sys.stdout.flush(), os._exit(1)))\n' > "$SH_EXIT/sitecustomize.py"

echo "== L0 (c): PyYAML 부재 + 시작 시 stderr 한 줄 =="
write_raw 'description: "unclosed'
expect_env RED "PyYAML 을 못 읽는데 stderr 에 경고 한 줄이 섞였다 — 완전 일치 비교가 빗나가 L0 가 아무것도 안 쟀다" PYTHONPATH="$SH_NOYAML"
echo "== L0 (c) 보강: stderr 경고만 있고 PyYAML 은 있다 =="
write_agent 'tools: Read, Grep, Glob'
expect_env GREEN "시작 시 stderr 경고 한 줄은 판정을 바꾸지 않는다 (stderr 는 파싱 출력에 섞이지 않는다)" PYTHONPATH="$SH_NOISE"

echo "== L0 (e1): 파이썬의 stdout 이 사라졌다 — 완주 신호 없음 =="
write_raw 'description: "unclosed'
expect_env RED "rc 0 인데 아무 출력이 없으면 L0 는 아무것도 안 잰 것이다 — 침묵은 통과가 아니다" PYTHONPATH="$SH_MUTE"
echo "== L0 (e2): 파이썬이 파일 일부만 받았다 — 파일 수 불일치 =="
write_agent 'tools: Read, Grep, Glob'
printf -- '---\nname: zlate\ndescription: "unclosed\nmodel: inherit\ntools: Read, Grep, Glob\n---\n\nbody\n' > "$FIX/zlate.md"
expect_env RED "파이썬이 첫 파일만 보고 끝냈다 — 완주 신호의 파일 수가 셸의 \$# 와 다르다" PYTHONPATH="$SH_ARGV"
echo "== L0 (e3): 위반 레코드의 인덱스가 어긋났다 — 위반 수 불일치 =="
expect_env RED "위반 레코드가 셸이 모르는 인덱스를 달았다 — 셸이 소비한 위반 수가 완주 신호의 위반 수보다 적다" PYTHONPATH="$SH_SHIFT"
rm -f "$FIX/zlate.md"
echo "== L0 (e4): 완주 신호 뒤에 비-0 으로 끝났다 — 종료 코드 =="
write_agent 'tools: Read, Grep, Glob'
expect_env RED "완주 신호가 찍혔어도 rc ≠ 0 이면 FAIL 이다 (무엇이 찍혔든)" PYTHONPATH="$SH_EXIT"

# ── L0 완주 신호 위조 — 스캔 루트의 모듈이 PyYAML 을 가린다 (PR 3 qg iter 2) ───────────────
# 락은 스캔 루트로 cd 한 뒤 `python3 -c` 로 돈다 — sys.path 첫 자리가 cwd 라, 스캔 루트에 심은 yaml.py ·
# yaml/ 가 PyYAML 보다 먼저 import 돼 `L0_DONE <파일 수> 0` 을 찍고 끝낼 수 있었다. (f1)(f2) 는 수정 전 락에서
# GREEN 이었다(우회 재현 — 리포트에 출력).
# (f3)(f3c)(f4) — PR 3 qg iter 3. 스캔 루트 **아래** 디렉토리를 PYTHONPATH(절대 · 상대 · 대소문자 변형)로 싣는 위조.
# (f3) 은 FORGE yaml.py, (f4) 는 PyYAML 이 import 하는 datetime 의 가짜다 — `yaml.__file__` 은 정상이라 import 뒤
# 검사로는 못 잡는다. (f3)(f4) 는 수정 전 락(dbae116b)에서 GREEN 이었다(우회 재현 — 리포트에 출력). import 전에 루트
# 아래 sys.path 항목을 빼는 첫 벽이 막는다. (f5) 는 두 번째 벽(import 뒤 `yaml.__file__` 위치 검사)을 잰다 — 루트 밖
# sitecustomize 가 시작 시 루트 안의 가짜 yaml 을 미리 import 해 두면(sys.modules) 첫 벽은 늦고 두 번째 벽만 막는다.
FORGE='import sys\nprint("L0_DONE %%d 0" %% (len(sys.argv) - 1))\nraise SystemExit(0)\n'
echo "== L0 (f1): 스캔 루트에 심은 yaml.py 가 완주 신호를 위조한다 =="
write_raw 'description: "unclosed'
printf "$FORGE" > "$TMP/yaml.py"
expect RED "스캔 루트의 yaml.py 가 L0_DONE 을 위조해도 통과시키지 않는다 (cwd 는 import 경로에서 빠진다)"
rm -f "$TMP/yaml.py"
echo "== L0 (f2): 스캔 루트에 심은 yaml/__init__.py 가 완주 신호를 위조한다 =="
mkdir -p "$TMP/yaml" || exit 1
printf "$FORGE" > "$TMP/yaml/__init__.py"
expect RED "스캔 루트의 yaml 패키지가 L0_DONE 을 위조해도 통과시키지 않는다"
rm -rf "$TMP/yaml"
echo "== L0 (f3): 스캔 루트 아래 vendor/yaml.py 가 PYTHONPATH 로 완주 신호를 위조한다 =="
write_raw 'description: "unclosed'
mkdir -p "$TMP/vendor" || exit 1
printf "$FORGE" > "$TMP/vendor/yaml.py"
expect_env RED "PYTHONPATH(절대)=<루트>/vendor 의 yaml.py 위조 — import 전에 루트 아래 항목이 빠진다" PYTHONPATH="$TMP/vendor"
expect_env RED "PYTHONPATH(상대)=vendor 의 yaml.py 위조 — 락은 루트로 cd 하므로 상대 항목도 루트 아래다" PYTHONPATH=vendor
echo "== L0 (f3c): 대소문자만 다른 루트 경로의 vendor/yaml.py (APFS) =="
VARIANT="$(dirname "$TMP")/$(basename "$TMP" | tr 'a-zA-Z' 'A-Za-z')"
if [ "$VARIANT" != "$TMP" ] && [ -d "$VARIANT/vendor" ]; then
  expect_env RED "대소문자 변형 PYTHONPATH — 문자열로는 루트 밖이지만 (st_dev, st_ino) 조상 걷기로 루트 아래다" PYTHONPATH="$VARIANT/vendor"
else
  echo "  (f3c 건너뜀 — 대소문자를 구별하는 파일시스템이라 변형 경로가 없다. 이 셀은 재지 않는다)"
fi
rm -f "$TMP/vendor/yaml.py"
echo "== L0 (f4): 스캔 루트 아래 vendor/datetime.py — PyYAML 이 import 하는 모듈의 위조 =="
printf "$FORGE" > "$TMP/vendor/datetime.py"
expect_env RED "PYTHONPATH(절대) 의 datetime.py 위조 — yaml.__file__ 은 정상이라 import 뒤 검사로는 못 잡는다" PYTHONPATH="$TMP/vendor"
expect_env RED "PYTHONPATH(상대) 의 datetime.py 위조" PYTHONPATH=vendor
rm -f "$TMP/vendor/datetime.py"
echo "== L0 (f5): 시작 시 미리 import 된 루트 안의 가짜 yaml — 두 번째 벽 =="
cat > "$TMP/vendor/yaml.py" <<'PY'
class MappingNode(object):
    pass


class SafeLoader(object):
    def __init__(self, *args, **kwargs):
        pass


def load(text, Loader=None):
    return {"tools": "Read"}
PY
SH_PRE="$SHROOT/py-preimport"; mkdir -p "$SH_PRE" || exit 1
printf 'import sys\nsys.path.insert(0, "%s")\nimport yaml\ndel sys.path[0]\n' "$TMP/vendor" > "$SH_PRE/sitecustomize.py"
expect_env RED "시작 과정이 루트 안의 yaml 을 이미 import 해 뒀으면 import 뒤 위치 검사가 FAIL 로 막는다 (PYYAML_SHADOWED)" PYTHONPATH="$SH_PRE"
rm -rf "$TMP/vendor"
echo "== L0 (f) 보강: 심은 모듈이 없으면 정상 agent 는 통과 =="
write_agent 'tools: Read, Grep, Glob'
expect GREEN "스캔 루트에 yaml 모듈이 없으면 PyYAML 로 읽고 통과한다 (위치 검사가 over-reject 하지 않는다)"

echo "== L0 (d): 기준선은 여전히 GREEN =="
write_agent 'tools: Read, Grep, Glob'
expect GREEN "정상 allowlist 는 L0 강화 뒤에도 통과"

# ── A-1 (v2.14.2): 진단 스위치가 verdict 를 뒤집던 fail-open ──────────────────
# 199d682 은 DECL 진단을 **agent 루프 안에서 fd 1** 로 printf 했다. stdout 이 쓰기 불가면
# (`>&-`) 그 printf 는 실패하지만 bash 의 stdio 버퍼에 내용이 **남고**, 바로 뒤 L3 토큰 루프의
# process substitution 이 fork 하는 자식이 그 버퍼를 상속해 **토큰 파이프로 flush** 했다.
# 토큰 루프는 도구 이름 대신 DECL 텍스트를 읽었고 금지 도구 Write 를 놓쳤다. 실측:
#                     정상 stdout   stdout 닫힘(`>&-`)
#     EMIT 미설정         rc=1            rc=1
#     EMIT=1              rc=1            rc=0   ← 진짜 Law 2 위반이 PASS
# 진단은 이제 전용 fd 3 으로만 나간다(락의 "진단 채널" 참조). 아래 16 케이스가 그 불변식이다:
# **EMIT 값과 stdout 가용성의 어떤 조합도 verdict 를 바꿀 수 없다.**
# 🔴 이 섹션을 지우지 말 것 — 진단 emission 을 fd 1 로 되돌리는 한 줄이 다시 통과한다.
emit_expect() {  # emit_expect <RED|GREEN> <EMIT 값|UNSET> <open|closed> <설명>
  local want="$1" ev="$2" so="$3" msg="$4" got rc
  # stdout 닫기는 하위 셸에서만 — 이 하니스 자신의 stdout 은 살려 둔다.
  if [ "$so" = closed ]; then
    if [ "$ev" = UNSET ]; then
      bash -c 'bash "$0" "$1" >&- 2>/dev/null' "$LOCK" "$TMP"; rc=$?
    else
      DEVBREW_QUALITY_GATES_AGENT_TOOLS_LOCK_EMIT="$ev" bash -c 'bash "$0" "$1" >&- 2>/dev/null' "$LOCK" "$TMP"; rc=$?
    fi
  else
    if [ "$ev" = UNSET ]; then
      bash "$LOCK" "$TMP" >/dev/null 2>&1; rc=$?
    else
      DEVBREW_QUALITY_GATES_AGENT_TOOLS_LOCK_EMIT="$ev" bash "$LOCK" "$TMP" >/dev/null 2>&1; rc=$?
    fi
  fi
  if [ "$rc" -eq 0 ]; then got=GREEN; else got=RED; fi
  assert_eq "$got" "$want" "$msg (want $want, got $got)"
}

echo "== A-1: 진단 스위치(EMIT) × stdout 가용성은 verdict 를 바꿀 수 없다 — 위반 코퍼스 =="
write_agent 'tools: Read, Write'
for ev in UNSET 0 1 arbitrary; do
  for so in open closed; do
    emit_expect RED "$ev" "$so" "금지 도구 Write: EMIT=${ev}, stdout=${so}"
  done
done

echo "== A-1: 같은 조합, 정상 코퍼스 (진단이 GREEN 도 흔들지 않는다) =="
write_agent 'tools: Read, Grep, Glob'
for ev in UNSET 0 1 arbitrary; do
  for so in open closed; do
    emit_expect GREEN "$ev" "$so" "정상 allowlist: EMIT=${ev}, stdout=${so}"
  done
done

finish

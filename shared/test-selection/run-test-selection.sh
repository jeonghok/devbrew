#!/usr/bin/env bash
# run-test-selection.sh — 테스트 러너 어댑터 표의 유일 소유자 (차등 테스트).
#
#   detect      <tree>                                 → 어댑터 집합 (runner/granularity/setup_cmd 3줄 × N, 빈 줄 구분)
#   granularity <runner>                               → file|package|bulk (순수 함수)
#   assign      <tree> <assign-file>      < 후보 파일    → 배정 파일을 원자적으로 쓴다
#   run         <tree> <runner> <bulk|per-unit|flaky> <rows-file> <unit>...
#                                                      → 행 파일에 그 unit 들의 행을 원자적으로 병합한다
#   unrun       <rows-file> <runner> <commit|-> <unit>...  → 관측 없는 행(unrun)을 병합한다
#   pending     <rows-file> <unit>...                  → 관측된 행이 아직 없는 unit 을 한 줄씩 낸다
#
# 배정 파일: `<unit>\t<runner|unclaimed|support>\t<granularity>` 행들 + 마지막 줄 — support 는 러너가 아니다(지원 파일 — 돌리지 않는다)
#   `#qg-assign\tadapters=<a,b|->\trows=<N>`
# 행 파일:   `<unit>\t<pass|fail|error|unrun|absent>\t<exit|->\t<bulk|per-unit|flaky|skip>` 행들 + 마지막 줄
#   `#qg-rows\trunner=<runner>\tcommit=<sha|->\trows=<N>\tflaky=<0|1>`
# 두 꼬리 줄은 이 스크립트만 쓴다. diff-test-results.py 가 그것을 요구한다 — 잘린 파일과 빈 결과를
# 가르는 것은 꼬리 줄이다(R17).
#
# 결과는 종료 코드로만 읽는다 — 0=pass · 1=fail · 127=unrun · 그 밖=error(R2~R4). 러너별 출력 파서는 없다.
#
# Exit: 0 = 정상 · 2 = 사용 오류(아무것도 쓰지 않는다) · 3 = 어댑터 사용 불가(run: 해당 unit 을 unrun 으로 병합)
# DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1 이면 run 은 저장소 코드를 돌리지 않고 3 으로 끝난다(R22).
set -u

die() { echo "run-test-selection: $*" >&2; exit 2; }

cargo_target_dir_for() { printf '%s/target\n' "$1"; }

# 심볼릭 링크를 끝까지 따라가 최종 대상의 정규화 위치를 낸다. 고리 · 끝이 링크면 실패.
resolve_leaf_dir() {
  local p=$1 hops=0 t
  while [[ -L "$p" && $hops -lt 20 ]]; do
    t=$(readlink "$p") || return 1
    case "$t" in
      /*) p=$t ;;
      *)  p="$(dirname "$p")/$t" ;;
    esac
    hops=$((hops + 1))
  done
  [[ -L "$p" ]] && return 1
  if [[ -d "$p" ]]; then
    (cd "$p" 2>/dev/null && pwd -P) || return 1
  else
    (cd "$(dirname "$p")" 2>/dev/null && pwd -P) || return 1
  fi
}

# unit 은 트리 안이어야 한다 — 절대경로 · `..` 성분 · 트리 밖으로 풀리는 링크를 거부한다(R20).
unit_within_worktree() {
  local w=$1 u=$2 root d leaf
  case "$u" in
    /*)                            return 1 ;;
    ..|../*|*/../*|*/..)           return 1 ;;
  esac
  root=$(cd "$w" 2>/dev/null && pwd -P) || return 1
  d=$(cd "$w/$(dirname -- "$u")" 2>/dev/null && pwd -P) || return 0
  case "$d" in
    "$root"|"$root"/*) ;;
    *) return 1 ;;
  esac
  if [[ -L "$w/$u" ]]; then
    leaf=$(resolve_leaf_dir "$w/$u") || return 1
    case "$leaf" in
      "$root"|"$root"/*) ;;
      *) return 1 ;;
    esac
  fi
  return 0
}

dir_is_ignored() {
  git -C "$1" rev-parse --git-dir >/dev/null 2>&1 || return 0
  git -C "$1" check-ignore -q "$2/" 2>/dev/null
}

poetry_in_project() {
  local w=$1
  case "${POETRY_VIRTUALENVS_IN_PROJECT:-}" in
    1|true|True|TRUE)    return 0 ;;
    0|false|False|FALSE) return 1 ;;
  esac
  if [[ -f "$w/poetry.toml" ]] \
     && grep -qE '^[[:space:]]*in-project[[:space:]]*=[[:space:]]*true' "$w/poetry.toml" 2>/dev/null; then
    return 0
  fi
  if command -v poetry >/dev/null 2>&1; then
    local cfg
    cfg=$( (cd "$w" && poetry config virtualenvs.in-project 2>/dev/null) ) || cfg=""
    case "$cfg" in
      true)  return 0 ;;
      false) return 1 ;;
      *)     return 0 ;;
    esac
  fi
  return 0
}

setup_env_dir_of() {
  case "$2" in
    pytest|unittest)
      case "$(python_env_of "$1")" in
        uv|venv) echo .venv ;;
        poetry)  poetry_in_project "$1" && echo .venv || echo "" ;;
        *)       echo "" ;;
      esac ;;
    jest|vitest|npm-script) echo node_modules ;;
    *) echo "" ;;
  esac
}

python_env_of() {
  local w=$1
  if   [[ -f "$w/uv.lock"          ]]; then echo uv
  elif [[ -f "$w/poetry.lock"      ]]; then echo poetry
  elif [[ -f "$w/requirements.txt" ]]; then echo venv
  else echo ambient; fi
}

py_argv() {
  case "$(python_env_of "$1")" in
    uv)     PY_ARGV=(uv run python) ;;
    poetry) PY_ARGV=(poetry run python) ;;
    venv)   PY_ARGV=(.venv/bin/python) ;;
    *)      PY_ARGV=(python3) ;;
  esac
}

granularity_of() {
  case "$1" in
    pytest|unittest|shell|jest|vitest|node) echo file ;;
    go)                                     echo package ;;
    cargo|make|npm-script)                  echo bulk ;;
    *) die "unknown runner: $1" ;;
  esac
}

pkg_field() {
  python3 -I -X utf8 - "$1/package.json" "$2" <<'PY' 2>/dev/null
import json, sys
try:
    with open(sys.argv[1], encoding="utf-8") as fh:
        cur = json.load(fh)
except Exception:
    sys.exit(1)
for key in sys.argv[2].split("."):
    if not isinstance(cur, dict) or key not in cur:
        sys.exit(1)
    cur = cur[key]
print(cur if isinstance(cur, str) else "1")
PY
}

pkg_json_malformed() {
  [[ -f "$1/package.json" ]] || return 1
  if ! command -v python3 >/dev/null 2>&1; then
    PKG_JSON_REASON=no_parser; return 1
  fi
  python3 -I -X utf8 -c 'import json,sys; json.load(open(sys.argv[1], encoding="utf-8"))' \
    "$1/package.json" >/dev/null 2>&1 && return 1
  PKG_JSON_REASON=parse_error
  return 0
}

has_pytest_config() {
  local w=$1
  [[ -f "$w/pytest.ini" ]] && return 0
  [[ -f "$w/tox.ini"    ]] && grep -q '^\[pytest\]'      "$w/tox.ini"    2>/dev/null && return 0
  [[ -f "$w/setup.cfg"  ]] && grep -q '^\[tool:pytest\]' "$w/setup.cfg"  2>/dev/null && return 0
  [[ -f "$w/pyproject.toml" ]] && grep -q '^\[tool\.pytest' "$w/pyproject.toml" 2>/dev/null && return 0
  return 1
}

# unittest 가 이 파일을 판정할 수 있는가(R21 · AC20). 모듈 수준 `def test…`(pytest 꼴)가 있으면 글자로 거른다 —
# 불러 보지 않는다. 나머지는 assign 이 루프 뒤에 한 번 불러 본다(unittest_probe).
unittest_has_bare_test() {
  grep -qE '^(async[[:space:]]+)?def[[:space:]]+test' "$1/$2" 2>/dev/null
}

# 불러 보기 한 번(폴더 하나)에 주는 초. 불러올 때 멈추는 파일이 있어도 고르기가 끝난다.
UT_PROBE_LIMIT=120

# 불러 보기를 지켜본다. argv: <한도(초)> <명령>... — 시간은 밖에서 잰다. 불러온 모듈이 신호를 바꾸거나 자식을 띄워도 한도가
# 듣도록 명령을 새 세션에서 돌리고, 어떻게 끝나든 그 프로세스 그룹을 끝낸다 — 남은 자식은 부른 쪽의 출력 파이프를 붙잡는다.
# 스스로 새 세션을 연 자식은 그룹 밖이라 끝나지 않는다.
# 새 세션에는 터미널의 신호가 가지 않아 여기서 받아 끝낸다. 한도를 넘었을 때만 124 다.
UT_WATCH='import os, signal, subprocess, sys
def stop(*_):
    sys.exit(1)
for s in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
    if signal.getsignal(s) != signal.SIG_IGN:
        signal.signal(s, stop)
p = subprocess.Popen(sys.argv[2:], start_new_session=True)
try:
    p.wait(int(sys.argv[1]))
except subprocess.TimeoutExpired:
    sys.exit(124)
finally:
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except OSError:
        pass
'

# 불러 보기(§5). argv: <결과 파일> <파일>... — 한 폴더의 파일들. `-c` 가 sys.path[0] 에 두는 '' 는 `-m` 처럼 그때의
# 작업 폴더 절대경로로 바꾼다. 쓰기 함수는 함수 안에 두어 `__main__` 의 이름이 아니다. 그 폴더에 `__init__.py` 가 있거나 폴더가 `.` 이면
# 트리 최상위를 sys.path 앞에 두고 점 이름으로, 아니면 그 폴더를 앞에 두고 바탕 이름으로 부른다(실행 줄과 같은 꼴).
# 그 모듈에서 정의된 모듈 수준 클래스 가운데 이름이 Test 로 시작하거나 test 로 시작하는 이름(물려받은 것 포함)을
# 가진 것이 모두 unittest.TestCase 의 자손이면 claim. 불러 본 모듈은 `unittest discover` 처럼 캐시에 남기고(다시 불러오지
# 않는다), 불러 보려고 probe 가 넣은 sys.path 항목만 뺀다 — 불러온 모듈(보조 파일)이 넣은 경로는 남는다. 판정은 결과 파일의 줄로만 낸다 — 표준 출력 · 종료 코드는 보지 않는다.
UT_PROBE='import importlib, os, sys, unittest
if sys.path and sys.path[0] == "":
    sys.path[0] = os.getcwd()
def _probe():
    out_path, files = sys.argv[1], sys.argv[2:]
    sys.argv = sys.argv[:1]
    top = os.getcwd()
    out = open(out_path, "w", encoding="utf-8")
    def put(f, *cells):
        out.write("\t".join((f,) + cells) + "\n")
        out.flush()
    for f in files:
        d, b = os.path.split(f)
        d = d or "."
        stem = b[:-3] if b.endswith(".py") else b
        if d == "." or os.path.isfile(os.path.join(d, "__init__.py")):
            name, entry = (stem if d == "." else d.replace("/", ".") + "." + stem), top
        else:
            name, entry = stem, os.path.join(top, d)
        sys.path.insert(0, entry)
        try:
            mod = importlib.import_module(name)
        except BaseException as exc:
            put(f, "no", "import " + type(exc).__name__)
            continue
        finally:
            if entry in sys.path:
                sys.path.remove(entry)
        bad = []
        try:
            for key, val in list(vars(mod).items()):
                if not isinstance(val, type) or getattr(val, "__module__", None) != mod.__name__:
                    continue
                if key.startswith("Test") or any(n.startswith("test") for n in dir(val)):
                    if not issubclass(val, unittest.TestCase):
                        bad.append(key)
        except BaseException as exc:
            put(f, "no", "inspect " + type(exc).__name__)
            continue
        if bad:
            put(f, "no", "TestCase 자손이 아닌 테스트 클래스 " + ",".join(bad))
        else:
            put(f, "claim")
    out.close()
_probe()
'

# unittest 실행(§5). argv[1:] 는 `-m unittest` 의 인자 그대로다(argv[0] 은 프로그램 이름 자리). 테스트 0개로 끝나면 5(오류) — 파이썬 판에 따라
# 통과(3.12 미만)와 오류(3.12 부터)로 갈리지 않게 한다. 실패 · 오류는 1, 통과는 0. sys.path[0] 은 `-m unittest` 와 같게
# 작업 폴더 절대경로다(`-c` 의 '' 는 테스트가 작업 폴더를 옮기면 다른 곳을 가리킨다).
UT_RUN='import os, sys, unittest
if sys.path and sys.path[0] == "":
    sys.path[0] = os.getcwd()
prog = unittest.main(module=None, argv=sys.argv, exit=False)
res = prog.result
sys.exit(5 if res.testsRun == 0 else (0 if res.wasSuccessful() else 1))
'

# 이 레포가 pytest 를 선언했는가 — 이 머신에 pytest 가 깔렸는가가 아니다.
repo_declares_pytest() {
  local w=$1 f
  find "$w" -name .git -prune -o -type f -name 'conftest.py' -print 2>/dev/null | head -1 | grep -q . && return 0
  for f in requirements.txt requirements-dev.txt requirements/dev.txt pyproject.toml setup.cfg tox.ini; do
    [[ -f "$w/$f" ]] && grep -qiE '(^|[^a-z-])pytest(-[a-z0-9]+)*([^a-z-]|$)' "$w/$f" 2>/dev/null && return 0
  done
  return 1
}

has_python_tests() {
  find "$1" -name .git -prune -o -type f \
       \( -name 'test_*.py' -o -name '*_test.py' \) -print 2>/dev/null | head -1 | grep -q .
}

has_exec_shell_tests() {
  find "$1" -name .git -prune -o -type f -perm -u+x -name '*.sh' -path '*/tests/*' \
       -print 2>/dev/null | head -1 | grep -q .
}

# node 가 맡는 파일 — 이름이 `*.test.mjs` 이고 `node:test` 를 불러오며(같은 이름을 vitest 도 쓴다), 파일의 폴더부터 트리
# 최상위까지의 package.json 이 모두 설치할 것도 정해 둔 테스트 실행 방법도 두지 않은 것. 그런 것이 있는 파일을 그냥 돌리면 틀린
# 실패가 나온다 — 맡지 않고 전처럼 unclaimed 로 남긴다. 주석과 다른 문자열 속 글자는 세지 않는다. 링크로 닿는 파일은 맡지 않는다.
# node_unit <tree> <path> — 맡으면 0. node_unit <tree> — 트리에 맡을 파일이 하나라도 있으면 0.
node_unit() {
  python3 -I -X utf8 - "$@" <<'PY'
import json, os, re, sys
root = os.path.realpath(sys.argv[1])
TOKEN = re.compile(r"""//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`""", re.S)
LOADS = re.compile(r"""(?:\bfrom|\bimport|\bimport\s*\(|\brequire\s*\()\s*["']node:test["']""")
KEYS = ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies", "workspaces")

def keep(m):
    t = m.group(0)
    return t if t[1:-1] == "node:test" else " " if t[0] == "/" else '""'

seen = {}   # 폴더 → plain 의 답. 같은 package.json 을 두 번 읽지 않고, 읽지 못했다는 알림도 한 번만 낸다

def plain(folder):
    if folder not in seen:
        seen[folder] = read_plain(os.path.join(folder, "package.json"))
    return seen[folder]

def read_plain(rel):
    path = os.path.join(root, rel)
    if not os.path.lexists(path):
        return True
    if not os.path.isfile(path):   # 장치 파일 · FIFO 는 열면 끝나지 않을 수 있다
        why = "일반 파일이 아니다" if os.path.exists(path) else "끊어진 링크"
    else:
        try:
            with open(path, encoding="utf-8") as fh:
                d = json.load(fh)
            return not (any(d.get(k) for k in KEYS) or (d.get("scripts") or {}).get("test"))
        except (OSError, ValueError, AttributeError, RecursionError) as exc:
            why = "%s: %s" % (type(exc).__name__, exc)
    print("run-test-selection: %s 을 읽지 못했다(%s) — 그 아래 *.test.mjs 는 node 가 맡지 않는다" % (rel, why), file=sys.stderr)
    return False

def ours(rel):
    rel = os.path.normpath(rel)
    path = os.path.join(root, rel)
    if not rel.endswith(".test.mjs") or "node_modules" in rel.split(os.sep) or os.path.realpath(path) != path:
        return False
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        return False
    if not LOADS.search(TOKEN.sub(keep, text)):
        return False
    folder = os.path.dirname(rel)
    while plain(folder):
        if not folder:
            return True
        folder = os.path.dirname(folder)
    return False

if len(sys.argv) > 2:
    sys.exit(0 if ours(sys.argv[2]) else 1)
for base, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
    if any(ours(os.path.relpath(os.path.join(base, f), root)) for f in files if f.endswith(".test.mjs")):
        sys.exit(0)
sys.exit(1)
PY
}

setup_cmd_of() {
  local w=$1
  case "$2" in
    pytest|unittest)
      case "$(python_env_of "$w")" in
        uv)     echo 'uv sync --frozen' ;;
        poetry) echo 'poetry install --no-interaction' ;;
        venv)   echo 'python3 -m venv .venv && .venv/bin/python -m pip install -q -r requirements.txt' ;;
        *)      echo '-' ;;
      esac ;;
    jest|vitest|npm-script)
      if   [[ -f "$w/pnpm-lock.yaml"    ]]; then echo 'pnpm install --frozen-lockfile'
      elif [[ -f "$w/yarn.lock"         ]]; then echo 'yarn install --frozen-lockfile'
      elif [[ -f "$w/package-lock.json" ]]; then echo 'npm ci'
      else echo 'npm install --no-audit --no-fund --no-package-lock'; fi ;;
    shell|node|go|cargo|make) echo '-' ;;
    *) die "unknown runner: $2" ;;
  esac
}

detect_set() {
  local w=$1 out=""
  if has_pytest_config "$w"; then
    out="$out pytest"
  elif has_python_tests "$w" && repo_declares_pytest "$w"; then
    out="$out pytest"
  elif has_python_tests "$w"; then
    out="$out unittest"
  fi

  has_exec_shell_tests "$w" && out="$out shell"

  local has_jest=0 has_vitest=0 js_pick="" test_script=""
  PKG_JSON_REASON=""
  if pkg_json_malformed "$w"; then
    echo "run-test-selection: package.json 이 있으나 파싱에 실패했다 — JS 어댑터(jest·vitest·npm-script) 감지를 건너뛴다 (in $w). 'JS 어댑터 없음' 과 다른 사건이다." >&2
  elif [[ "$PKG_JSON_REASON" == "no_parser" ]]; then
    echo "run-test-selection: python3 가 없어 package.json 을 읽지 못했다 — JS 어댑터 감지를 건너뛴다 (in $w)." >&2
  fi
  pkg_field "$w" devDependencies.jest   >/dev/null 2>&1 && has_jest=1
  pkg_field "$w" devDependencies.vitest >/dev/null 2>&1 && has_vitest=1
  if [[ $has_jest -eq 1 && $has_vitest -eq 1 ]]; then
    test_script=$(pkg_field "$w" scripts.test 2>/dev/null || true)
    case "$test_script" in
      *vitest*) js_pick=vitest ;;
      *jest*)   js_pick=jest ;;
      *)        js_pick=""
                echo "run-test-selection: jest 와 vitest 가 함께 선언됐고 scripts.test 가 어느 쪽도 호출하지 않는다 — npm-script(bulk)로 폴백한다 (in $w)." >&2 ;;
    esac
  elif [[ $has_jest   -eq 1 ]]; then js_pick=jest
  elif [[ $has_vitest -eq 1 ]]; then js_pick=vitest
  fi
  [[ -n "$js_pick" ]] && out="$out $js_pick"

  [[ -f "$w/go.mod"     ]] && out="$out go"
  [[ -f "$w/Cargo.toml" ]] && out="$out cargo"
  [[ -f "$w/Makefile"   ]] && grep -qE '^test:' "$w/Makefile" 2>/dev/null && out="$out make"
  if [[ -z "$js_pick" ]] && pkg_field "$w" scripts.test >/dev/null 2>&1; then
    out="$out npm-script"
  fi
  # 흡수 러너가 있으면 이 파일들은 그 러너의 몫이다 — 실행에 필요한 node 인자를 그쪽이 안다.
  case " $out " in
    *" cargo "*|*" make "*|*" npm-script "*) ;;
    *) node_unit "$w" && out="$out node" ;;
  esac

  local r
  for r in $out; do echo "$r"; done
}

runner_available() {
  local w=$1
  case "$2" in
    shell)       command -v bash  >/dev/null 2>&1 ;;
    go)          command -v go    >/dev/null 2>&1 ;;
    cargo)       command -v cargo >/dev/null 2>&1 ;;
    make)        command -v make  >/dev/null 2>&1 ;;
    npm-script)  command -v npm   >/dev/null 2>&1 ;;
    node)        node -e 'require("node:test")' >/dev/null 2>&1 ;;
    jest|vitest) command -v npx >/dev/null 2>&1 \
                   && ( cd "$w" && npx --no-install "$2" --version ) >/dev/null 2>&1 ;;
    pytest)      ( cd "$w" && "${PY_ARGV[@]}" -m pytest --version ) >/dev/null 2>&1 ;;
    unittest)    ( cd "$w" && "${PY_ARGV[@]}" -c '' ) >/dev/null 2>&1 ;;
    *)           return 1 ;;
  esac
}

# 실행 관문. 순서가 계약이다: kill switch → 이 트리의 감지(R14) → setup 이 만들 환경 디렉토리가
# 무시되는가 → setup(R3) → 러너 가용성(R3). setup 앞에서 디렉토리를 봐야 무시되지 않는 디렉토리에
# 설치하지 않고, 가용성은 setup 뒤에 봐야 setup 이 설치하는 러너를 놓치지 않는다.
# 바이트코드 캐시 자리(#392) — 준비 명령(venv · pip)과 러너가 만드는 .pyc 를 그 일회용 트리의 git-dir 아래로 보낸다.
# git status 에 보이지 않고, `git worktree remove` 가 git-dir 을 통째로 지우므로 트리와 함께 사라진다. 시스템 Python 의
# 기본 캐시(macOS 는 ~/Library/Caches/com.apple.python)에 트리 경로를 본뜬 사본이 쌓이지 않게 한다. pip 는 설치할 때
# .pyc 를 일부러 만들어 PYTHONDONTWRITEBYTECODE 가 막지 못하지만 이 자리는 따른다(2026-12-09 실측).
# 사용자가 비어 있지 않은 값을 정했으면 덮지 않는다. git-dir 을 읽지 못하면 아무것도 바꾸지 않는다.
use_tree_pycache() {
  local gd
  [[ -n "${PYTHONPYCACHEPREFIX:-}" ]] && return 0
  gd=$(git -C "$1" rev-parse --absolute-git-dir 2>/dev/null) || return 0
  [[ -n "$gd" ]] || return 0
  export PYTHONPYCACHEPREFIX="$gd/qg-pycache"
}
# 준비 명령의 임시 자리(#392) — venv 를 만들 때 pip(ensurepip)가 TMPDIR 에 cacert.pem 을 풀어 두고 지우지 않는다.
# 준비 명령에만 그 트리의 git-dir 아래 자리를 TMPDIR 로 준다(트리와 함께 사라진다). 러너에는 주지 않는다 — 사용자
# 테스트의 소켓 경로 길이 같은 것을 바꾸지 않기 위해서다. 자리를 못 만들면 빈 줄을 내고 TMPDIR 을 그대로 둔다.
tree_setup_tmp() {
  local gd
  gd=$(git -C "$1" rev-parse --absolute-git-dir 2>/dev/null) || return 0
  [[ -n "$gd" ]] && mkdir -p "$gd/qg-tmp" 2>/dev/null && printf '%s\n' "$gd/qg-tmp"
  return 0
}

adapter_usable() {
  local w=$1 runner=$2 scmd env_dir stmp
  USABLE_REASON=""
  if [[ "${DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST:-}" == "1" ]]; then
    echo "run-test-selection: 차등 테스트가 DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1 로 꺼져 있다 — 저장소 코드를 돌리지 않는다 ($runner in $w)" >&2
    USABLE_REASON=kill_switch; return 1
  fi
  if ! detect_set "$w" | grep -qxF -- "$runner"; then
    echo "run-test-selection: 어댑터 사용 불가: $runner — 이 트리가 선언하지 않았다 (in $w)" >&2
    USABLE_REASON=not_detected; return 1
  fi
  use_tree_pycache "$w"
  scmd=$(setup_cmd_of "$w" "$runner")
  if [[ "$scmd" != "-" ]]; then
    env_dir=$(setup_env_dir_of "$w" "$runner")
    if [[ -n "$env_dir" ]] && ! dir_is_ignored "$w" "$env_dir"; then
      echo "run-test-selection: 어댑터 사용 불가: $runner — setup 이 만드는 '$env_dir/' 를 이 레포가 gitignore 하지 않는다 (in $w)" >&2
      USABLE_REASON=env_dir_not_ignored; return 1
    fi
    stmp=$(tree_setup_tmp "$w")
    if ! ( cd "$w" && { [[ -z "$stmp" ]] || export TMPDIR="$stmp"; } && sh -c "$scmd" ) >&2 2>&1; then
      echo "run-test-selection: setup 실패: $scmd" >&2
      USABLE_REASON=setup_failed; return 1
    fi
  fi
  PY_ARGV=(python3)
  py_argv "$w"
  if ! runner_available "$w" "$runner"; then
    echo "run-test-selection: 러너 실행 불가: $runner — 도구가 이 머신에 없다 (in $w)" >&2
    USABLE_REASON=runner_missing; return 1
  fi
  return 0
}

# 가장 가까운 tests · test 폴더보다 안쪽의 spike · fixtures 폴더에 든 셸 스크립트 가운데 이름이 테스트 꼴이 아닌 것 —
# 예제를 만드는 스크립트 같은 도구라 실행 비트가 있어도 테스트로 맡지 않는다(#512). 예제 앱이 자기 테스트 폴더를 가지면
# 그 안의 스크립트는 그 앱의 테스트다. support_split 도 가장 가까운 테스트 폴더로 가르므로 기준을 같게 둔다.
fixture_tool() {
  local inner="/${1%/*}/"
  case "${1##*/}" in test_*|*_test.sh|*.test.sh|*.spec.sh) return 1 ;; esac
  inner="/${inner##*/tests/}"; inner="/${inner##*/test/}"
  case "$inner" in */fixtures/*|*/spike/*) return 0 ;; esac
  return 1
}

# 지원 파일(§5) — 맡지 않은 파일 가운데 이름이 테스트 꼴이 아니고 경로에 tests · test 폴더가 있는 것. 그 파일이 든
# 폴더부터 가장 가까운 tests · test 폴더까지(둘 다 포함)의 길 위 폴더에 러너가 맡은 파일(패키지로 접기 전 경로)이 바로
# 들어 있으면 support, 없으면 unclaimed 다. 길 위 폴더 가운데 경로 성분에 spike · fixtures 가 든 폴더는 보지 않는다
# (compute-test-scope-candidates.sh 가 넓히지 않는 폴더와 같다). 이름이 테스트 꼴인 파일은 unclaimed 그대로다.
# 테스트 꼴 이름: 마지막 성분이 `test_` 로 시작하거나 `_test.<확장자>` · `.test.<확장자>` · `.spec.<확장자>` 로 끝난다.
# 입력: IN_F · IN_R · n_in(맡는 판정이 끝난 값). 출력: SPLIT — 맡지 않은(IN_R 이 빈) 입력마다 차례로 support|unclaimed.
support_split() {
  local i claimed_list="" open_list="" n_open=0 line
  SPLIT=()
  for ((i = 0; i < n_in; i++)); do
    case "${IN_R[i]}" in
      "!") ;;
      "")  open_list="$open_list${IN_F[i]}"$'\n'; n_open=$((n_open + 1)) ;;
      *)   claimed_list="$claimed_list${IN_F[i]}"$'\n' ;;
    esac
  done
  [[ $n_open -eq 0 ]] && return 0
  i=0
  while IFS= read -r line; do
    SPLIT[i]=$line; i=$((i + 1))
  done < <(awk '
    function is_test(b) { return b ~ /^test_/ || b ~ /_test\.[A-Za-z0-9]+$/ || b ~ /\.(test|spec)\.[A-Za-z0-9]+$/ }
    function dir_of(x,   n, p) { n = split(x, p, "/"); return n < 2 ? "" : substr(x, 1, length(x) - length(p[n]) - 1) }
    FILENAME == ARGV[1] { if ($0 != "") have[dir_of($0)] = 1; next }
    { n = split($0, p, "/"); cls = "unclaimed"
      if (n >= 2 && !is_test(p[n])) {
        k = 0; for (i = n - 1; i >= 1; i--) if (p[i] == "tests" || p[i] == "test") { k = i; break }
        m = n; for (i = 1; i < n; i++) if (p[i] == "spike" || p[i] == "fixtures") { m = i; break }
        for (j = n - 1; k && j >= k; j--) {
          if (j >= m) continue
          d = p[1]; for (i = 2; i <= j; i++) d = d "/" p[i]
          if (d in have) { cls = "support"; break }
        }
      }
      print cls }' <(printf '%s' "$claimed_list") <(printf '%s' "$open_list"))
  [[ $i -eq $n_open ]] || { rm -f "$tmp"; die "지원 파일 판정의 줄 수가 맞지 않는다(${i} ≠ ${n_open})"; }
}

# 일회용 트리인가(R11) — 브랜치에 붙지 않았고, 그 worktree 의 최상위이며, 주 작업 트리가 아니다(git-dir ≠ common-dir).
# 아니면 TREE_REASON 에 까닭을 두고 1. run(거부)과 assign(불러 보기 관문)이 함께 쓴다.
tree_is_disposable() {
  local w=$1 top gd gcd
  TREE_REASON=""
  git -C "$w" rev-parse --git-dir >/dev/null 2>&1 || { TREE_REASON="git 트리가 아니다: $w"; return 1; }
  if git -C "$w" symbolic-ref -q HEAD >/dev/null 2>&1; then
    TREE_REASON="브랜치에 붙은 트리에서는 돌리지 않는다 — create-baseline/create-head 가 만든 detached 트리를 넘겨라: $w"; return 1
  fi
  # 인자는 그 worktree 의 최상위여야 한다 — 하위 디렉토리에서는 git-dir 이 절대, common-dir 이 상대로 나온다.
  top=$(git -C "$w" rev-parse --show-toplevel 2>/dev/null) || { TREE_REASON="트리의 최상위를 읽지 못했다: $w"; return 1; }
  [[ "$(cd "$w" && pwd -P)" == "$(cd "$top" && pwd -P)" ]] || { TREE_REASON="트리의 최상위 디렉토리를 넘겨라: $w"; return 1; }
  gd=$(cd "$w" && cd "$(git rev-parse --git-dir)" && pwd -P) || { TREE_REASON="git-dir 을 정규화하지 못했다: $w"; return 1; }
  gcd=$(cd "$w" && cd "$(git rev-parse --git-common-dir)" && pwd -P) || { TREE_REASON="git-common-dir 을 정규화하지 못했다: $w"; return 1; }
  [[ "$gd" != "$gcd" ]] || { TREE_REASON="주 작업 트리에서는 돌리지 않는다 — 일회용 트리를 넘겨라: $w"; return 1; }
  return 0
}

# assign 의 unittest 불러 보기(§5 · AC20 · AC28). IN_R 이 `?` 인 입력을 모아 한 번 판정해 `unittest` 또는 빈 값으로 바꾼다.
# 관문: 일회용 트리 → adapter_usable(kill switch → 감지 → 환경 폴더 무시 여부 → 준비 → 러너). 멈추면 불러 보지 않는다.
unittest_probe() {
  local i d n_q=0 res rc line pf pv nv dirs="" files hung
  for ((i = 0; i < n_in; i++)); do [[ "${IN_R[i]}" == "?" ]] && n_q=$((n_q + 1)); done
  [[ $n_q -eq 0 ]] && return 0
  if ! tree_is_disposable "$w"; then
    echo "run-test-selection: unittest 판정 안 함 — 일회용 트리가 아니다 (in $w)" >&2
  elif adapter_usable "$w" unittest; then
    for ((i = 0; i < n_in; i++)); do
      [[ "${IN_R[i]}" == "?" ]] || continue
      d=$(dirname -- "${IN_F[i]}")
      printf '%s\n' "$dirs" | grep -qxF -- "$d" || dirs="$dirs$d"$'\n'
    done
    # 불러 보기는 트리로 cd 한 뒤 결과 파일을 쓴다 — 배정 파일이 상대 경로여도 결과 파일은 절대 경로로 둔다.
    res=$(CDPATH= cd -- "$(dirname -- "$out")" && mktemp "$PWD/.qg-probe.XXXXXX") || { rm -f "$tmp"; die "임시 파일을 만들 수 없다: $out"; }
    while IFS= read -r d; do
      [[ -z "$d" ]] && continue
      files=()
      for ((i = 0; i < n_in; i++)); do
        [[ "${IN_R[i]}" == "?" && "$(dirname -- "${IN_F[i]}")" == "$d" ]] && files+=("${IN_F[i]}")
      done
      : > "$res"
      ( cd "$w" && PYTHONDONTWRITEBYTECODE=1 python3 -I -X utf8 -c "$UT_WATCH" "$UT_PROBE_LIMIT" "${PY_ARGV[@]}" -c "$UT_PROBE" "$res" "${files[@]}" ) >&2 2>&1 </dev/null
      rc=$?; hung=""
      for ((i = 0; i < n_in; i++)); do
        [[ "${IN_R[i]}" == "?" && "$(dirname -- "${IN_F[i]}")" == "$d" ]] || continue
        # 판정 줄은 파일마다 정확히 하나여야 읽는다 — 불러 본 모듈이 줄을 더 썼으면 맡지 않는다.
        pv=""; nv=0
        while IFS=$'\t' read -r pf line; do
          [[ "$pf" == "${IN_F[i]}" ]] && { pv=$line; nv=$((nv + 1)); }
        done < "$res"
        [[ $nv -gt 1 ]] && pv="판정 줄이 ${nv}개"
        # 파일 순서대로 불러 보므로 판정 줄이 없는 첫 파일이 멈춘 파일이다. 그 뒤는 불러 보지 못했다.
        if [[ $nv -eq 0 && $rc -eq 124 ]]; then
          if [[ -z "$hung" ]]; then hung=${IN_F[i]}; pv="시간 초과(${UT_PROBE_LIMIT}초)"; else pv="불러 보지 못했다 — 앞의 ${hung} 에서 시간 초과"; fi
        fi
        if [[ "$pv" == "claim" ]]; then
          IN_R[i]=unittest
        else
          echo "run-test-selection: unittest 맡지 않음: ${IN_F[i]} — ${pv:-판정 줄 없음} (in $w)" >&2
          IN_R[i]=""
        fi
      done
    done < <(printf '%s' "$dirs")   # `<<<` 는 임시 파일을 쓴다 — 아래 units 를 읽는 자리와 같다
    rm -f "$res"
  fi
  for ((i = 0; i < n_in; i++)); do [[ "${IN_R[i]}" == "?" ]] && IN_R[i]=""; done
  return 0
}

COMMIT_RE='^([0-9a-f]{40}|[0-9a-f]{64}|-)$'

# 행 파일을 읽어 ROWS_UNIT/ROWS_LINE 배열과 꼬리 값(T_RUNNER/T_COMMIT/T_FLAKY)을 채운다.
# 없는 파일은 빈 행 집합이다. 꼬리 줄이 정확히 하나, 마지막 줄이 아니거나 행 수가 다르면 die.
ROWS_UNIT=(); ROWS_LINE=(); T_RUNNER=""; T_COMMIT=""; T_FLAKY=0; T_ROWS=""
load_rows() {
  local f=$1 line n=0 tails=0 last=""
  ROWS_UNIT=(); ROWS_LINE=(); T_RUNNER=""; T_COMMIT=""; T_FLAKY=0; T_ROWS=""
  [[ -e "$f" ]] || return 0
  [[ -f "$f" ]] || die "행 파일이 일반 파일이 아니다: $f"
  while IFS= read -r line || [[ -n "$line" ]]; do
    [[ -z "$line" ]] && continue
    last=$line
    if [[ "$line" == '#qg-rows'$'\t'* ]]; then
      tails=$((tails + 1))
      T_RUNNER=$(printf '%s\n' "$line" | tr '\t' '\n' | sed -n 's/^runner=//p')
      T_COMMIT=$(printf '%s\n' "$line" | tr '\t' '\n' | sed -n 's/^commit=//p')
      T_FLAKY=$(printf '%s\n' "$line" | tr '\t' '\n' | sed -n 's/^flaky=//p')
      T_ROWS=$(printf '%s\n' "$line" | tr '\t' '\n' | sed -n 's/^rows=//p')
      continue
    fi
    ROWS_UNIT+=("${line%%$'\t'*}")
    ROWS_LINE+=("$line")
    n=$((n + 1))
  done < "$f"
  [[ $tails -eq 1 && "$last" == '#qg-rows'$'\t'* ]] || die "행 파일 꼬리 줄이 정확히 하나의 마지막 줄이 아니다: $f"
  [[ "${T_ROWS:-}" == "$n" ]] || die "행 파일 행 수 불일치(꼬리 ${T_ROWS:-?} · 실제 $n): $f"
  [[ -n "$T_RUNNER" ]] || die "행 파일 꼬리의 runner= 가 비었다: $f"
  [[ "$T_COMMIT" =~ $COMMIT_RE ]] || die "행 파일 꼬리의 commit= 가 sha 도 '-' 도 아니다: $f"
  [[ "$T_FLAKY" == "0" || "$T_FLAKY" == "1" ]] || die "행 파일 꼬리의 flaky= 가 0·1 이 아니다: $f"
}

# 새 행(NEW_UNIT/NEW_LINE)을 기존 행에 병합해 원자적으로 쓴다. 같은 unit 은 교체한다(R7).
write_rows() {
  local f=$1 runner=$2 commit=$3 flaky=$4 tmp i j keep n=0
  tmp=$(mktemp "$(dirname "$f")/.qg-rows.XXXXXX") || die "임시 파일을 만들 수 없다: $(dirname "$f")"
  {
    for ((i = 0; i < ${#ROWS_UNIT[@]}; i++)); do
      keep=1
      for ((j = 0; j < ${#NEW_UNIT[@]}; j++)); do
        [[ "${ROWS_UNIT[$i]}" == "${NEW_UNIT[$j]}" ]] && { keep=0; break; }
      done
      [[ $keep -eq 1 ]] && { printf '%s\n' "${ROWS_LINE[$i]}"; n=$((n + 1)); }
    done
    for ((j = 0; j < ${#NEW_UNIT[@]}; j++)); do
      printf '%s\n' "${NEW_LINE[$j]}"; n=$((n + 1))
    done
    printf '#qg-rows\trunner=%s\tcommit=%s\trows=%s\tflaky=%s\n' "$runner" "$commit" "$n" "$flaky"
  } > "$tmp" || { rm -f "$tmp"; die "행 파일을 쓰지 못했다: $f"; }
  mv -f "$tmp" "$f" || { rm -f "$tmp"; die "행 파일을 옮기지 못했다: $f"; }
}

# 같은 unit 이 인자에 두 번 오면 거부한다 — 병합이 입력 순서에 의존하게 된다.
reject_duplicate_units() {
  local seen="" u
  for u in "$@"; do
    printf '%s\n' "$seen" | grep -qxF -- "$u" && die "unit 이 두 번 왔다: $u"
    seen="$seen
$u"
  done
}

case "${1:-}" in
  detect)
    [[ $# -eq 2 ]] || die "usage: detect <tree>"
    w=$2
    [[ -d "$w" ]] || die "not a directory: $w"
    first=1
    while IFS= read -r r; do
      [[ -z "$r" ]] && continue
      [[ $first -eq 1 ]] || echo
      first=0
      g=$(granularity_of "$r")     || die "unknown runner from detect_set: $r"
      s=$(setup_cmd_of "$w" "$r")  || die "unknown runner from detect_set: $r"
      echo "runner: $r"
      echo "granularity: $g"
      echo "setup_cmd: $s"
    done < <(detect_set "$w")
    exit 0
    ;;
  granularity)
    [[ $# -eq 2 ]] || die "usage: granularity <runner>"
    granularity_of "$2"
    exit 0
    ;;
  assign)
    [[ $# -eq 3 ]] || die "usage: assign <tree> <assign-file>   # stdin: 후보 파일 경로"
    w=$2; out=$3
    [[ -d "$out" ]] && die "배정 파일 경로가 디렉토리다: $out"
    rm -f -- "$out" || die "이전 배정 파일을 지우지 못했다: $out"
    [[ -d "$w" ]] || die "not a directory: $w"
    [[ -d "$(dirname -- "$out")" ]] || die "배정 파일의 디렉토리가 없다: $out"
    adapters=$(detect_set "$w")
    has_adapter() { printf '%s\n' "$adapters" | grep -qxF -- "$1"; }
    # bulk 러너는 어느 파일 어댑터도 claim 하지 않은 잔여를 흡수한다. 둘 이상이면 첫째만 흡수자다.
    absorber=""; unused_bulk=""
    for r in cargo make npm-script; do
      if has_adapter "$r"; then
        if [[ -z "$absorber" ]]; then absorber="$r"; else unused_bulk="$unused_bulk $r"; fi
      fi
    done
    py=""; has_adapter pytest && py=pytest; has_adapter unittest && py=unittest
    js=""; has_adapter jest   && js=jest;   has_adapter vitest   && js=vitest
    # 같은 경로를 두 번 받으면 불러 보기가 판정 줄을 두 번 써서 맡지 않게 된다 — 처음 것만 남긴다.
    units=$(LC_ALL=C awk '!seen[$0]++') || die "입력 목록을 읽지 못했다"
    tmp=$(mktemp "$(dirname -- "$out")/.qg-assign.XXXXXX") || die "임시 파일을 만들 수 없다: $out"
    residual=0; seen=""; n=0
    emit() {   # emit <unit> <runner> <granularity> — 같은 unit 은 한 번만
      printf '%s\n' "$seen" | grep -qxF -- "$1" && return 0
      printf '%s\t%s\t%s\n' "$1" "$2" "$3" >> "$tmp" || { rm -f "$tmp"; die "배정 파일을 쓰지 못했다: $out"; }
      seen="$seen
$1"
      n=$((n + 1))
    }
    # 입력마다 맡는 러너를 먼저 정하고(IN_R — 빈 값은 맡지 않음, `!` 는 트리 밖) 행은 입력 순서대로 마지막에 쓴다.
    # 맡지 않은 파일을 support · unclaimed 로 가르는 것은 맡는 판정이 모두 끝난 뒤의 맡은 파일로 한다.
    IN_F=(); IN_R=(); n_in=0
    while IFS= read -r f || [[ -n "$f" ]]; do
      [[ -z "$f" ]] && continue
      IN_F[n_in]=$f; IN_R[n_in]=""; n_in=$((n_in + 1))
      if ! unit_within_worktree "$w" "$f"; then
        IN_R[n_in - 1]="!"; continue
      fi
      claimed=""
      case "$f" in
        *_test.go) has_adapter go && claimed=go ;;
      esac
      if [[ -z "$claimed" && -n "$py" ]]; then
        case "$f" in test_*.py|*/test_*.py|*_test.py) claimed="$py" ;; esac
        if [[ "$claimed" == "unittest" ]]; then
          if unittest_has_bare_test "$w" "$f"; then claimed=""; else claimed="?"; fi
        fi
      fi
      if [[ -z "$claimed" ]] && has_adapter shell; then
        case "$f" in
          tests/*.sh|*/tests/*.sh) [[ -x "$w/$f" ]] && ! fixture_tool "$f" && claimed=shell ;;
        esac
      fi
      if [[ -z "$claimed" && -n "$js" ]]; then
        case "${f##*/}" in
          *.test.ts|*.test.tsx|*.test.js|*.test.jsx|*.spec.*) claimed="$js" ;;
        esac
      fi
      if [[ -z "$claimed" ]] && has_adapter node; then
        case "$f" in *.test.mjs) node_unit "$w" "$f" && claimed=node ;; esac
      fi
      IN_R[n_in - 1]=$claimed
    done < <(printf '%s\n' "$units")   # `<<<` 는 bash 3.2 에서 임시 파일을 쓴다 — 쓰지 못하면 한 줄도 돌지 않고 성공한다
    unittest_probe
    SPLIT=()
    [[ -z "$absorber" ]] && support_split
    j=0
    for ((i = 0; i < n_in; i++)); do
      f=${IN_F[i]}; claimed=${IN_R[i]}
      if [[ "$claimed" == "!" ]]; then
        emit "$f" unclaimed file
      elif [[ -n "$claimed" ]]; then
        if [[ "$(granularity_of "$claimed")" == "package" ]]; then
          emit "$(dirname -- "$f")" "$claimed" package
        else
          emit "$f" "$claimed" file
        fi
      elif [[ -n "$absorber" ]]; then
        residual=1
      else
        emit "$f" "${SPLIT[j]}" file; j=$((j + 1))
      fi
    done
    [[ $residual -eq 1 ]] && emit BULK "$absorber" bulk
    for r in $unused_bulk; do
      echo "run-test-selection: 미실행 러너: $r (bulk 잔여는 $absorber 가 흡수)" >&2
    done
    adapter_list=$(printf '%s\n' "$adapters" | sed '/^$/d' | paste -sd, -)
    printf '#qg-assign\tadapters=%s\trows=%s\n' "${adapter_list:--}" "$n" >> "$tmp" \
      || { rm -f "$tmp"; die "배정 파일을 쓰지 못했다: $out"; }
    mv -f "$tmp" "$out" || { rm -f "$tmp"; die "배정 파일을 옮기지 못했다: $out"; }
    exit 0
    ;;
  run)
    [[ $# -ge 6 ]] || die "usage: run <tree> <runner> <bulk|per-unit|flaky> <rows-file> <unit>..."
    w=$2; runner=$3; mode=$4; rows=$5; shift 5
    [[ -d "$w" ]] || die "not a directory: $w"
    case "$mode" in bulk|per-unit|flaky) ;; *) die "unknown mode: $mode (expected bulk|per-unit|flaky)" ;; esac
    gran=$(granularity_of "$runner") || die "unknown runner: $runner"
    [[ -d "$(dirname -- "$rows")" ]] || die "행 파일의 디렉토리가 없다: $rows"
    reject_duplicate_units "$@"
    # HEAD 축과 기준선 축은 둘 다 일회용 트리다 — 브랜치에 붙은 작업 트리에서는 돌리지 않는다(R11).
    tree_is_disposable "$w" || die "$TREE_REASON"
    commit=$(git -C "$w" rev-parse HEAD 2>/dev/null) || die "트리의 커밋을 읽지 못했다: $w"
    load_rows "$rows"
    if [[ ${#ROWS_UNIT[@]} -gt 0 || -n "$T_RUNNER" ]]; then
      [[ "$T_RUNNER" == "$runner" ]] || die "행 파일의 러너가 다르다(${T_RUNNER} ≠ $runner): $rows"
      [[ "$T_COMMIT" == "$commit" ]] || die "행 파일이 다른 트리의 것이다(${T_COMMIT} ≠ $commit): $rows"
    fi
    flaky_out=$T_FLAKY
    if [[ "$mode" == "flaky" ]]; then
      [[ "$T_FLAKY" == "0" ]] || die "flaky 재실행은 행 파일당 한 번이다(R15): $rows"
      flaky_out=1
    fi

    NEW_UNIT=(); NEW_LINE=()
    if ! adapter_usable "$w" "$runner"; then
      if [[ "$mode" != "flaky" ]]; then
        for u in "$@"; do NEW_UNIT+=("$u"); NEW_LINE+=("$u"$'\t'"unrun"$'\t'"-"$'\t'"$mode"); done
      fi
      write_rows "$rows" "$runner" "$commit" "$flaky_out"
      exit 3
    fi
    PY_ARGV=(python3)
    py_argv "$w"

    has_go_tests() {
      local d=$1 g
      for g in "$d"/*_test.go; do [[ -f "$g" ]] && return 0; done
      return 1
    }
    # file unit 은 트리 안의 일반 파일, package unit 은 *_test.go 가 있는 디렉토리여야 존재한다(R20 · R21).
    exists_unit() {
      case "$gran" in
        file)    unit_within_worktree "$w" "$1" && [[ -f "$w/$1" ]] ;;
        package) unit_within_worktree "$w" "$1" && [[ -d "$w/$1" ]] && has_go_tests "$w/$1" ;;
        bulk)    [[ "$1" == "BULK" ]] ;;
      esac
    }
    shell_unit_in_scope() {
      unit_within_worktree "$w" "$1" || return 1
      case "$1" in
        tests/*.sh|*/tests/*.sh) [[ -x "$w/$1" ]] && ! fixture_tool "$1" ;;
        *) return 1 ;;
      esac
    }
    refused=""
    is_refused() { printf '%s\n' "$refused" | grep -qxF -- "$1"; }
    status_of_exit() {
      case "$1" in 0) echo pass ;; 1) echo fail ;; 127) echo unrun ;; *) echo error ;; esac
    }
    run_units() {
      local rc=0 u d b dotted
      local -a go_args
      case "$runner" in
        pytest)
          ( cd "$w" && PYTHONDONTWRITEBYTECODE=1 "${PY_ARGV[@]}" -m pytest -p no:cacheprovider -q "$@" ) >&2 || rc=$? ;;
        unittest)
          for u in "$@"; do
            d=$(dirname -- "$u"); b=$(basename -- "$u")
            if [[ "$d" == "." || -f "$w/$d/__init__.py" ]]; then
              dotted="${u%.py}"; dotted=$(printf '%s' "$dotted" | tr '/' '.')
              ( cd "$w" && PYTHONDONTWRITEBYTECODE=1 "${PY_ARGV[@]}" -c "$UT_RUN" "$dotted" ) >&2 || rc=$?
            else
              ( cd "$w" && PYTHONDONTWRITEBYTECODE=1 "${PY_ARGV[@]}" -c "$UT_RUN" discover -s "$d" -p "$b" ) >&2 || rc=$?
            fi
          done ;;
        shell)
          for u in "$@"; do
            if ! shell_unit_in_scope "$u"; then
              echo "run-test-selection: 실행 거부: $u — shell 어댑터의 범위(tests/*.sh, 실행 비트, tests 안쪽 fixtures · spike 폴더에서는 테스트 꼴 이름) 밖" >&2
              refused="$refused
$u"
              continue
            fi
            ( cd "$w" && bash "$u" ) >&2 || rc=$?
          done ;;
        jest)
          ( cd "$w" && npx --no-install jest --cache=false --ci "$@" ) >&2 || rc=$? ;;
        vitest)
          ( cd "$w" && npx --no-install vitest run "$@" ) >&2 || rc=$? ;;
        node)
          # `node --test <경로>` 는 경로를 글롭으로 읽어 `[id]` 같은 폴더의 파일을 0개 돌리고 통과로 끝낸다 — 파일을 바로 돌린다.
          # 기준선에서는 같은 이름의 파일이 다른 러너의 것일 수 있다 — 맡지 않는 파일은 돌리지 않는다(unrun).
          for u in "$@"; do
            if ! node_unit "$w" "$u"; then
              echo "run-test-selection: 실행 거부: $u — 이 트리에서 node 어댑터가 맡는 파일이 아니다" >&2
              refused="$refused
$u"
              continue
            fi
            ( cd "$w" && node "./$u" ) >&2 || rc=$?
          done ;;
        go)
          # 모듈 모드에서 `./` 없는 패턴은 import 경로로 풀린다 — 디렉토리 패턴으로 넘긴다.
          go_args=()
          for u in "$@"; do
            case "$u" in
              .|./*) go_args+=("$u") ;;
              *)     go_args+=("./$u") ;;
            esac
          done
          ( cd "$w" && go test "${go_args[@]}" ) >&2 || rc=$? ;;
        cargo)
          # 빌드 산출물은 트리마다 따로 둔다 — 두 축이 같은 target 을 나누면 한쪽 빌드가 다른 쪽을 덮는다.
          ( cd "$w" && CARGO_TARGET_DIR="$(cargo_target_dir_for "$w")" cargo test ) >&2 || rc=$? ;;
        make)
          ( cd "$w" && make test ) >&2 || rc=$? ;;
        npm-script)
          ( cd "$w" && npm test ) >&2 || rc=$? ;;
      esac
      return $rc
    }
    row_mode=$mode
    [[ "$mode" == "flaky" ]] && row_mode=flaky
    add_row() {   # add_row <unit> <status> <exit>
      if [[ "$mode" == "flaky" ]]; then
        # flaky 재실행이 관측하지 못한 unit 은 원래 행을 지킨다(R15).
        case "$2" in pass|fail|error) ;; *) return 0 ;; esac
      fi
      NEW_UNIT+=("$1"); NEW_LINE+=("$1"$'\t'"$2"$'\t'"$3"$'\t'"$row_mode")
    }
    exec_mode=$mode
    [[ "$mode" == "flaky" ]] && exec_mode=per-unit
    if [[ "$exec_mode" == "bulk" ]]; then
      present=()
      for u in "$@"; do exists_unit "$u" && present+=("$u"); done
      if [[ ${#present[@]} -gt 0 ]]; then
        run_units "${present[@]}"; brc=$?
        bst=$(status_of_exit "$brc")
      fi
      for u in "$@"; do
        if is_refused "$u"; then add_row "$u" unrun -
        elif exists_unit "$u"; then add_row "$u" "$bst" "$brc"
        else add_row "$u" absent -; fi
      done
    else
      for u in "$@"; do
        if exists_unit "$u"; then
          run_units "$u"; urc=$?
          if is_refused "$u"; then add_row "$u" unrun -
          else add_row "$u" "$(status_of_exit "$urc")" "$urc"; fi
        else
          add_row "$u" absent -
        fi
      done
    fi
    write_rows "$rows" "$runner" "$commit" "$flaky_out"
    exit 0
    ;;
  unrun)
    [[ $# -ge 5 ]] || die "usage: unrun <rows-file> <runner> <commit|-> <unit>..."
    rows=$2; runner=$3; commit=$4; shift 4
    granularity_of "$runner" >/dev/null
    [[ "$commit" =~ $COMMIT_RE ]] || die "commit 은 전체 sha 또는 '-' 여야 한다: $commit"
    [[ -d "$(dirname -- "$rows")" ]] || die "행 파일의 디렉토리가 없다: $rows"
    reject_duplicate_units "$@"
    load_rows "$rows"
    if [[ ${#ROWS_UNIT[@]} -gt 0 || -n "$T_RUNNER" ]]; then
      [[ "$T_RUNNER" == "$runner" ]] || die "행 파일의 러너가 다르다(${T_RUNNER} ≠ $runner): $rows"
      [[ "$T_COMMIT" == "$commit" ]] || die "행 파일이 다른 커밋의 것이다(${T_COMMIT} ≠ $commit): $rows"
    fi
    NEW_UNIT=(); NEW_LINE=()
    for u in "$@"; do NEW_UNIT+=("$u"); NEW_LINE+=("$u"$'\t'"unrun"$'\t'"-"$'\t'"skip"); done
    write_rows "$rows" "$runner" "$commit" "$T_FLAKY"
    exit 0
    ;;
  pending)
    [[ $# -ge 3 ]] || die "usage: pending <rows-file> <unit>..."
    rows=$2; shift 2
    load_rows "$rows"
    for u in "$@"; do
      observed=0
      for ((i = 0; i < ${#ROWS_UNIT[@]}; i++)); do
        if [[ "${ROWS_UNIT[$i]}" == "$u" ]]; then
          st=$(printf '%s\n' "${ROWS_LINE[$i]}" | cut -f2)
          [[ "$st" != "unrun" ]] && observed=1
          break
        fi
      done
      [[ $observed -eq 1 ]] || printf '%s\n' "$u"
    done
    exit 0
    ;;
  *)
    die "unknown subcommand: ${1:-} (expected detect|granularity|assign|run|unrun|pending)"
    ;;
esac

#!/usr/bin/env bash
# AC12 — 게이트 연결을 **실행 관측**으로 판정한다.
#
# 호출자 책임인 detect·kill switch가 codex 호출 **앞에** 실제로 연결됐는지를 본다
# — kill switch는 P21 보안 컨트롤이라 그 공백을 남기면 "껐다고 믿게만" 만든다.
#
# 여기서는 SKILL의 마킹된 게이트 블록을 잘라내 아래 시나리오들로 **실행하고**,
# codex mock이 실제로 몇 번 불렸는지 센다.
set -u -o pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
OBS_REPO="$ROOT"
. "$ROOT/plugins/quality-gates/tests/lib/codex_observation.sh"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/qg-gate.XXXXXX")" || exit 1
# 감지기 부재는 사본의 링크를 지워 재고, 실제 배포 지점은 건드리지 않는다.
# 사본 트리는 `plugins/<플러그인>/` 과 `shared/` 를 레포와 같은 깊이로 둔다 — 감지기 링크는
# 상대 링크(`../../../shared/codex/detect_codex.sh`)라 그 깊이여야 사본 안을 가리킨다.
COPY_TREE="$SCRATCH/tree"
copy_plugin_tree() {   # $1=플러그인 이름 → 사본의 플러그인 루트를 낸다
  local p="$1"
  if [ ! -d "$COPY_TREE/shared" ]; then
    mkdir -p "$COPY_TREE/plugins" && cp -R "$ROOT/shared" "$COPY_TREE/shared" || return 1
  fi
  if [ ! -d "$COPY_TREE/plugins/$p" ]; then
    cp -R "$ROOT/plugins/$p" "$COPY_TREE/plugins/$p" || return 1
  fi
  printf '%s\n' "$COPY_TREE/plugins/$p"
}
_ACTIVE_DETECTOR_ORIG=""
_ACTIVE_DETECTOR_TARGET=""
restore_active_detector() {
  # 같은 플러그인의 다음 label 이 같은 사본에서 감지기 부재를 잰다 — `ln -sf` 실패를
  # 삼키지 않고 `no()` 로 센다.
  if [ -n "$_ACTIVE_DETECTOR_TARGET" ]; then
    if ln -sf "$_ACTIVE_DETECTOR_TARGET" "$_ACTIVE_DETECTOR_ORIG"; then
      _ACTIVE_DETECTOR_TARGET=""
    else
      no "${label:-detector}: 사본의 감지기 복원 실패 — $_ACTIVE_DETECTOR_ORIG 를 $_ACTIVE_DETECTOR_TARGET 로 못 되살렸다"
      _ACTIVE_DETECTOR_TARGET=""
    fi
  fi
}
# 가짜 `hc` 는 창을 모른다고만 답해, 진짜 `start` 가 만든 전용 임시 폴더가 /tmp 에 남는다 — 실행 기록에서 찾되, 기록의 실행
# 번호로 `start` 가 만들었을 자리와 같은 것만 지운다
cleanup() {
  find "$SCRATCH" -name 'run-*.json' -exec python3 -I -c 'import json, os, shutil, sys
for path in sys.argv[1:]:
    tmp, run = json.load(open(path, encoding="utf-8")).get("tmp") or "", os.path.basename(path)[4:-5]
    if run and tmp == os.path.join(os.path.realpath("/tmp"), "devbrew-codex-" + run): shutil.rmtree(tmp, ignore_errors=True)' {} +
  rm -rf "$SCRATCH"
}
trap cleanup EXIT
obs_setup "$SCRATCH" || { no "가짜 codex 를 준비하지 못했다 — 게이트를 돌리지 않는다"; finish; exit 1; }
# 창을 띄우는 명령의 자리표 — 있기만 하면 `start` 가 codex 를 부르는 데까지 간다. 띄우기는 거절한다.
printf '#!/bin/sh\necho "{\\"error\\":{\\"kind\\":\\"not_found\\"}}"; exit 1\n' > "$OBS_MOCKBIN/hc"; chmod +x "$OBS_MOCKBIN/hc"
# `start` 는 환경 변수를 거의 빼고 codex 를 부른다 — 캡처 자리를 환경이 아니라 옆 파일에서 읽는 자리표를 쓴다.
cat > "$OBS_MOCKBIN/codex" <<'MOCK'
#!/bin/bash
[ "${1:-}" = "--version" ] && { echo "codex-cli 0.145.0"; exit 0; }
mktemp -d "$(cat "$(dirname "$0")/capture-dir")/call-XXXXXX" >/dev/null
exit 1
MOCK
chmod +x "$OBS_MOCKBIN/codex"

# ── 마킹된 게이트 블록 수집 ──────────────────────────────────────────────────
declare -a GATED_RUNNER=() GATED_SKILL=()
while IFS= read -r sk; do
  [ -f "$sk" ] || continue
  while IFS= read -r r; do
    [ -n "$r" ] || continue
    GATED_RUNNER+=("$r"); GATED_SKILL+=("$sk")
  done < <(grep -oE '<!--[[:space:]]*codex-gate:begin[[:space:]]+runner=[A-Za-z0-9_.-]+' "$sk" \
           | sed -E 's/.*runner=//')
done < <(find "$ROOT"/plugins/*/skills -name SKILL.md 2>/dev/null | sort)

# 바닥은 지금 마킹된 게이트 수(2 — reviewing-brief · spec-review)다. 의도 맞추기의 codex 게이트는
# 그 skill 의 리뷰 라운드와 함께 걷혔다(2026-12-10) — 수집이 0 · 1 로 무너지면 아래 판정이 공허하다.
if [ "${#GATED_RUNNER[@]}" -ge 2 ]; then
  ok "마킹된 게이트 ${#GATED_RUNNER[@]}곳 수집 (vacuous 아님)"
else
  no "마킹된 게이트가 ${#GATED_RUNNER[@]}곳뿐 — 계측기 붕괴, 아래 판정 무의미"
fi

# ── codex 를 띄우는 곳은 하나다 ──────────────────────────────────────────────
# 제한을 거는 곳이 `codex_review.py` 하나이므로, 다른 곳에서 띄우면 제한 없이 돈다. 보지 못하는 꼴은
# lib/codex_observation.sh 의 수집기에 적혀 있다.
P="$SCRATCH/planted"; mkdir -p "$P/plugins/x/tests" "$P/shared" "$P/tools"
plant() { cat > "$P/$1"; }
plant plugins/x/exec.sh <<<'codex exec -'
plant plugins/x/variable.sh <<<'"$CODEX_BIN" exec -'
plant plugins/x/default.sh <<<'"${CODEX_BIN:-codex}" exec -'
plant plugins/x/SKILL.md <<<$'글\n```bash\ncodex exec - < p.md\n```'
plant shared/options.sh <<<'codex -s read-only exec -'
plant shared/two-lines.sh <<<$'codex \\\n  exec -'
plant shared/list.py <<<'run(["codex", "exec", "-"])'
plant shared/splice.py <<<'run(["env", codex, *words])'
plant tools/no-exec.sh <<<'codex -m x "$PROMPT"'
plant tools/no-exec-prompt.sh <<<'if codex "$PROMPT"; then :; fi'
plant tools/no-exec-window.sh <<<'hc run --bg -- codex "$PROMPT"'
plant tools/no-exec-stdin.sh <<<'codex < p.md'
plant tools/no-exec.py <<<'run(["codex", "-m", model, prompt])'
plant tools/no-exec-time.sh <<<'time codex "$P"'
plant tools/no-exec-xargs.sh <<<'cat list | xargs codex "$P"'
plant shared/array.sh <<<'"${CODEX[@]}" exec -'
plant shared/which.py <<<'run([shutil.which("codex"), "exec", "-"])'
plant shared/attribute.py <<<'run([self.codex, "exec", "-"])'
plant shared/item.py <<<'run([cfg["codex"], "exec", "-"])'
plant shared/execvp.py <<<'os.execvp("codex", argv)'
plant shared/spawn.mjs <<<'spawn("codex", args)'
plant plugins/x/tilde.md <<<$'글\n~~~bash\ncodex exec - < p.md\n~~~'
want="$(cd "$P" && find plugins shared tools -type f | LC_ALL=C sort)"
# 여기부터는 걸리면 안 되는 것이다
plant plugins/x/tests/run.sh <<<'codex exec -'
plant plugins/x/README.md <<<$'`codex exec -` 로 부른다.\ncodex exec - 는 설명이다'
plant shared/quiet.py <<<$'run(["codex", "mcp", "list"])\nrun([codex, "--version"])\nnames = ["codex", "security-reviewer"]\nclose(codex, age)\nrun([which("codex"), "login"])'
plant tools/quiet.sh <<'QUIET'
codex --version
printenv OPENAI_API_KEY | codex login --with-api-key
codex sandbox -P p -- true
codex debug prompt
codex -c a=b mcp list --json
command -v codex
echo "codex 를 부른다"
# codex exec -
printf '%s' "$CODEX_HOME" "$x"
QUIET
assert_eq "$(OBS_REPO="$P"; codex_candidates | LC_ALL=C sort)" "$want" "심어 둔 codex 호출을 꼴마다 찾고, 모델을 부르지 않는 명령과 설명글은 세지 않는다"
assert_eq "$(codex_candidates)" "shared/codex/codex_review.py" "codex 를 띄우는 곳은 codex_review.py 하나다"

# ── PATH 전제 검증 ────────────────────────────────────────────────────────────
# "미설치이길 바란다"가 아니라 "그 PATH에서 codex가 실제로 무엇으로 해석되는지
# 확인했다"여야 한다. 이 머신은 시스템에 진짜 codex가 설치돼 있다(/opt/homebrew/bin
# 등). `PATH="$mock:$PATH"`처럼 mock을 앞에 붙이고 원래 $PATH를 뒤에 이어붙이면,
# "미설치"를 흉내내려 mock에서 codex만 뺀 시나리오도 뒤의 진짜 $PATH로 새서 실제
# codex를 찾는다 — 러너가 그 실제 codex를 부르고, 관측 장치(이 PATH 의 자리표)는
# 외부 프로세스를 모르므로 캡처가 0건이다. "부재를 검출했다"와 "호출을 못 봤다"가
# 우연히 같은 값(0)이 되어 구별 불가능해지고, 테스트가 돌 때마다 의도치 않은 실제
# 외부 프로세스가 실행된다. 그래서 각 시나리오는 PATH를 **진짜 $PATH를 이어붙이지
# 않고 명시적으로만** 구성하고(리포 선례: test_codex_copies_agree.sh의 probe_out()),
# 게이트를 부르기 **전에** 그 PATH에서 `codex`가 무엇으로 해석되는지 확인한다.
# 기대와 다르면 그 시나리오를 RED로 만들고 — 전제가 깨진 채로 실행을 강행하면
# 어느 codex든 실제로 실행될 수 있으므로 — 게이트 자체를 부르지 않는다.
codex_premise_ok() {   # $1=PATH 문자열, $2=기대 디렉토리("" 면 "해석되면 안 됨")
  local test_path="$1" expect_dir="$2" resolved
  resolved="$(PATH="$test_path" command -v codex 2>/dev/null || true)"
  if [ -z "$expect_dir" ]; then
    [ -z "$resolved" ]
  else
    case "$resolved" in "$expect_dir"/*) return 0 ;; *) return 1 ;; esac
  fi
}
codex_resolved_desc() {   # 진단용 — 위와 같은 PATH에서 실제 해석 경로(또는 부재)
  PATH="$1" command -v codex 2>/dev/null || echo "<해석 안 됨>"
}

# ── 마킹된 게이트를 아래 시나리오들(가용·kill switch·미설치·감지기
# 부재 — 목록은 아래 루프 본문이 정의하며 여기서 개수를 세지 않는다: 개수
# 리터럴은 시나리오가 늘 때마다 이 자리에서 stale 해진다)로 실행한다 ───────────
# 블록이 요구하는 변수는 하니스가 전부 공급한다 — 어느 이름을 쓰는지는 블록 자유다.
run_gate() {   # $1=SKILL, $2=runner basename, $3=capture, $4=gate_path(전제 검증 통과), $5..=env KEY=VAL
  local sk="$1" runner="$2" cap="$3" gate_path="$4"; shift 4
  local plugin_root; plugin_root="$(cd "$(dirname "$sk")/../.." && pwd)"
  local w; w="$(mktemp -d "$SCRATCH/gate-XXXXXX")"
  # 러너 basename은 파일명 문자셋([A-Za-z0-9_.-]+)만 허용되지만(수집 단계),
  # `.`은 awk ERE에서 임의의 한 글자다 — 이스케이프 없이 그대로 넣으면 접두부가
  # 비슷한 러너가 나중에 추가될 때 다른 블록을 잘못 자를 수 있다.
  local runner_re; runner_re="$(printf '%s' "$runner" | sed 's/\./\\./g')"
  # 마커 사이의 bash fence 하나를 잘라낸다.
  awk -v r="$runner_re" '
    $0 ~ ("codex-gate:begin[[:space:]]+runner=" r) {ing=1; next}
    /codex-gate:end/ {ing=0}
    ing && /^```bash$/ {inb=1; next}
    ing && inb && /^```$/ {inb=0; next}
    ing && inb {print}
  ' "$sk" > "$w/gate.sh"
  [ -s "$w/gate.sh" ] || { echo "0"; return; }
  printf '%s\n%s\n' "$OBS_SENTINEL" "관측 입력" > "$w/input.md"
  mkdir -p "$cap"; printf '%s' "$cap" > "$OBS_MOCKBIN/capture-dir"
  # 버릴 레포에서 돈다 — `start` 가 문서가 사는 레포에 상태 폴더와 복사본을 만든다
  ( { cd "$w" && git init -q && git add input.md && git -c user.name=t -c user.email=t@t commit -qm x; } || exit 1
    if [ -f "$plugin_root/scripts/ledger_marker.py" ]; then   # 문서 리뷰는 라운드를 열 때 이 세션의 표지를 잡는다
      d="$(python3 "$plugin_root/scripts/docreview_state.py" state-dir-for \
            --root "$(python3 "$plugin_root/scripts/state_path.py" state-root-for "$w/input.md")" --doc "$w/input.md")" && mkdir -p "$d" \
        && python3 "$plugin_root/scripts/ledger_marker.py" acquire --dir "$d" --session sess-observe >/dev/null || exit 1
    fi
    env "$@" PATH="$gate_path" \
        CLAUDE_PLUGIN_ROOT="$plugin_root" PR="$plugin_root" SD="$plugin_root" \
        AXIS_FILE="$w/input.md" PAYLOAD="$w/input.md" spec_path="$w/input.md" \
        CODEX_JSON="$w/out.json" CODEX_YAML="$w/out.yaml" BUNDLE="$w/input.md" \
        HOME="$SCRATCH/home" CODEX_API_KEY=t DEVBREW_SPEC_DISTILL_SESSION_ID=sess-observe \
        bash "$w/gate.sh" ) >"$cap.stdout" 2>"$cap.stderr" || true
  obs_call_count "$cap"
}

# 전제를 검증하고, 통과하면 게이트를 실행해 호출 수를 낸다. 실패하면 게이트를
# **부르지 않고** 실패로 보고한다("PREMISE_FAIL:<해석된 경로>"를 emit) — 전제가
# 깨진 채로 실행을 강행하지 않는다(안전 + 의미: 무엇을 셌는지 모르는 카운트는
# 카운트가 아니다).
run_scenario() {   # $1=SKILL $2=runner $3=capture $4=gate_path $5=기대디렉토리("" 이면 부재) $6..=env
  local sk="$1" runner="$2" cap="$3" gate_path="$4" expect_dir="$5"; shift 5
  if ! codex_premise_ok "$gate_path" "$expect_dir"; then
    printf 'PREMISE_FAIL:%s\n' "$(codex_resolved_desc "$gate_path")"
    return
  fi
  run_gate "$sk" "$runner" "$cap" "$gate_path" "$@"
}

mkdir -p "$SCRATCH/home"
# bash/awk/sed/grep/python3/mktemp 등 게이트·러너가 쓰는 coreutils가 여기 있다
# (리포 선례: test_codex_copies_agree.sh의 probe_out()과 동일 계열). homebrew 등
# 사용자 설치 경로는 명시적으로 제외한다 — 진짜 codex 로 새는 leak 경로다.
BASE_SUFFIX="/usr/bin:/bin"

for i in "${!GATED_RUNNER[@]}"; do
  r="${GATED_RUNNER[$i]}"; sk="${GATED_SKILL[$i]}"
  label="$(basename "$(dirname "$sk")")"
  plugin_root_dir="$(cd "$(dirname "$sk")/../.." && pwd)"
  plugin="$(basename "$plugin_root_dir")"
  case "$plugin" in
    quality-gates) sw=DEVBREW_QUALITY_GATES_DISABLE_CODEX ;;
    spec-distill)  sw=DEVBREW_SPEC_DISTILL_DISABLE_CODEX ;;
    *) no "$label: 알 수 없는 플러그인 $plugin — kill switch 변수를 특정할 수 없다"; continue ;;
  esac

  n="$(run_scenario "$sk" "$r" "$SCRATCH/g-$label-avail" "$OBS_MOCKBIN:$BASE_SUFFIX" "$OBS_MOCKBIN" "IGNORE=1")"
  case "$n" in
    0) no "$label: 가용 → codex 0회 — 아래의 0회 판정이 공허하다 ($(cat "$SCRATCH/g-$label-avail.stdout" "$SCRATCH/g-$label-avail.stderr"))" ;;
    PREMISE_FAIL:*) no "$label: 가용 전제 실패 — PATH에서 codex가 mock으로 해석되지 않는다 (실제: ${n#PREMISE_FAIL:})" ;;
    *) ok "$label: 가용 → codex ${n}회" ;;
  esac

  n="$(run_scenario "$sk" "$r" "$SCRATCH/g-$label-kill" "$OBS_MOCKBIN:$BASE_SUFFIX" "$OBS_MOCKBIN" "$sw=1")"
  case "$n" in
    0) ok "$label: kill switch → codex 0회 (P21 집행 확인)" ;;
    PREMISE_FAIL:*) no "$label: kill switch 전제 실패 — PATH에서 codex가 mock으로 해석되지 않는다 (실제: ${n#PREMISE_FAIL:})" ;;
    *) no "$label: kill switch → codex ${n}회 — 스위치가 우회된다" ;;
  esac

  # 미설치: mock 디렉토리에 codex를 두지 않는다(bin-stubs의 gtimeout/timeout만).
  # PATH는 이 디렉토리 + $BASE_SUFFIX로 **명시적으로만** 구성한다 — 진짜 $PATH를
  # 이어붙이지 않는다. 그래야 위 전제 검증이 실제로 뭔가를 막는다는 것이 의미 있다.
  NOTINST_BIN="$SCRATCH/notinst-$label-bin"; mkdir -p "$NOTINST_BIN"
  cp "$ROOT/plugins/quality-gates/tests/mocks/bin-stubs/"* "$NOTINST_BIN/" 2>/dev/null || true
  n="$(run_scenario "$sk" "$r" "$SCRATCH/g-$label-noinst" "$NOTINST_BIN:$BASE_SUFFIX" "" "IGNORE=1")"
  case "$n" in
    0) ok "$label: 미설치 → codex 0회" ;;
    PREMISE_FAIL:*) no "$label: 미설치 전제 실패 — PATH에서 codex가 여전히 해석된다 (실제: ${n#PREMISE_FAIL:}) — 전제 누출" ;;
    *) no "$label: 미설치 → codex ${n}회" ;;
  esac

  # 감지기 부재 — detect_codex.sh 심볼릭 링크가 dangling 이 되면(예: 배포가
  # target 없이 나가면) 게이트 스크립트 자체가 안 돈다 — 그 상태에서도 codex 를 부르면
  # 안 된다. PATH 는 "가용" 시나리오와 동일하게 codex 가 정상 해석되도록 둔다 — PATH
  # 문제가 아니라 감지기 부재 자체가 codex 호출을 막는지를 격리해서 잰다.
  #
  # 호출 횟수만으로는 다른 건너뜀과 구별되지 않아 판결 줄(`FAILED detect_failed`)도 본다.
  # 게이트 블록은 사본의 SKILL 에서 잘라 `CLAUDE_PLUGIN_ROOT` 가 사본을 가리키게 돈다.
  # 펜스가 그 변수가 아닌 고정 경로로 실제 감지기를 부르면 여기서 codex 1회가 나와 RED 다.
  if ! copy_root="$(copy_plugin_tree "$plugin")"; then
    no "$label: 사본 트리를 못 만들었다 — 감지기 부재 시나리오를 건너뛴다"
    continue
  fi
  copy_sk="$copy_root/${sk#"$plugin_root_dir/"}"
  _ACTIVE_DETECTOR_ORIG="$copy_root/scripts/detect_codex.sh"
  # 지우는 자리는 SCRATCH 안의 사본뿐이다. 링크가 아니면 `readlink` 가 빈 값을 내 아래
  # `rm -f` 가 실파일을 지우고 복원도 건너뛰므로, 지우기를 시작하지 않는다.
  case "$_ACTIVE_DETECTOR_ORIG" in
    "$SCRATCH"/*) ;;
    *) no "$label: 지울 감지기가 사본 밖이다($_ACTIVE_DETECTOR_ORIG) — 감지기 부재 시나리오를 건너뛴다"; continue ;;
  esac
  if [ ! -L "$_ACTIVE_DETECTOR_ORIG" ]; then
    no "$label: 사본의 감지기가 심볼릭 링크가 아니다 — 감지기 부재 시나리오를 건너뛴다"
    continue
  fi
  # 지우기 전에 링크가 사본 안에서 풀려야 한다 — 이미 풀리지 않는 사본이면 「부재」 를 지우기가 아니라 사본이 만든다.
  if [ ! -e "$_ACTIVE_DETECTOR_ORIG" ]; then
    no "$label: 사본 링크가 풀리지 않는다 — 감지기 부재 시나리오를 건너뛴다"
    continue
  fi
  _ACTIVE_DETECTOR_TARGET="$(readlink "$_ACTIVE_DETECTOR_ORIG")"
  rm -f "$_ACTIVE_DETECTOR_ORIG"
  NODETECT_CAP="$SCRATCH/g-$label-nodetect"
  n="$(run_scenario "$copy_sk" "$r" "$NODETECT_CAP" "$OBS_MOCKBIN:$BASE_SUFFIX" "$OBS_MOCKBIN" "IGNORE=1")"
  # 복원은 `finish` 앞이어야 그 실패가 Total 에 든다 — 이 호출을 루프 밖으로 옮기지 않는다.
  restore_active_detector
  case "$n" in
    0)
      if grep -qx 'codex-review: FAILED detect_failed' "$NODETECT_CAP.stdout" 2>/dev/null; then
        ok "$label: 감지기 부재 → codex 0회 + 실패 판결"
      else
        no "$label: 감지기 부재 → codex 0회지만 실패 판결이 없다 ($(tail -1 "$NODETECT_CAP.stdout"))"
      fi
      ;;
    PREMISE_FAIL:*) no "$label: 감지기 부재 전제 실패 — PATH에서 codex가 mock으로 해석되지 않는다 (실제: ${n#PREMISE_FAIL:})" ;;
    *) no "$label: 감지기 부재 → codex ${n}회 — 게이트가 codex 호출을 막지 못한다" ;;
  esac
done
finish

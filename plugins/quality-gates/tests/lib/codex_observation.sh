#!/usr/bin/env bash
# codex_observation.sh — 실행 관측 공유 하니스. `source`해서 쓴다.
#
# 설계 §4.3. 이 파일이 소유하는 것:
#   (1) 후보 수집 — 무엇을 실행할지
#   (2) 관측 환경 — 가짜 codex 를 앞에 둔 PATH
#   (3) 캡처 판독 — 불린 횟수
# 지금 쓰는 것은 `codex_candidates` · `obs_setup` · `obs_call_count` 다. `obs_invoke` · `obs_known_candidates` 의 표에 있는
# 스크립트는 지워졌고, 둘과 `obs_argv` 를 부르는 곳은 없다.
#
# 수집기가 실제로 찾는지는 test_codex_gate_observation.sh 가 심어 둔 호출들로 본다.

OBS_REPO="${OBS_REPO:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)}"

# ── (1) 후보 수집 ────────────────────────────────────────────────────────────
# `plugins/` · `shared/` · `tools/` 에서 codex 를 띄우는 파일을 낸다. 모델을 부르지 않는 명령(SAFE)과 문서의
# 설명글은 세지 않는다 — 문서는 코드 펜스 안만 본다.
# 보지 못하는 것: 이름에 codex 가 없는 변수로 부르는 것(`"$BIN" exec -`), 목록이나 명령을 여러 줄의 코드로 나눠
# 짓는 것, 펜스 밖에서 말로 시키는 것, 문서 펜스 안의 Python 목록, 테스트(`tests/` 폴더와 `test_*` 파일). `exec` 없이 부르는 것
# 가운데 — 문자열이나 JSON 값으로 준 명령(shell=True · `bash -c '…'` · `{"command": "codex", …}`), 따옴표 없는 낱말을 프롬프트로
# 준 것(`codex fix-this`), 앞 명령에 옵션이 붙은 것(`timeout -k 5 60` · `env -u X` · `npx -y`), 앞에 리다이렉트나 빈칸 든 대입이 있는 것.
codex_candidates() {
  python3 -I - "$OBS_REPO" <<'PY'
import os, re, sys
SAFE = r"(?:login|logout|sandbox|debug|mcp|completion|features|help|--version|-V|--help|-h)\b"
NAME = r"""["']?(?:(?:[\w.~${}-]*/)*codex|\$\{?\w*codex\w*(?:\[[@*]\]|:-[^}\s]*)?\}?)["']?"""
START = (r"(?:^|[;|&({`]|(?:\b(?:if|while|until|then|do|else|exec|nohup|command|env|time|nice|sudo|xargs|g?timeout[ ]+\S+)|--|!)[ ])"   # 명령이 시작하는 자리
         r"[ \t]*(?:\w+=\S*[ ]+)*")
OPTS = r"(?:[ \t]+-\S+(?:[ \t]+(?!exec\b)[^\s-]\S*)?)*"
WORD = r"""(?:[\w.]+[(\[]\s*)?(?:["'](?:[\w.~-]*/)*codex["']|(?:\w+\.)*\w*codex\w*)\s*[)\]]?"""   # `which("codex")` · `self.codex` · `cfg["codex"]` 도
SHELL = [re.compile(rule, re.I | re.M) for rule in (
    r"(?<![\w./$-])" + NAME + OPTS + r"[ \t]+(?:exec|e)(?![\w-])",
    START + NAME + r"(?!" + OPTS + r"[ \t]+" + SAFE + r")(?:[ \t]+(?:[-\"'$<]|(?:review|resume|fork)\b)|[ \t]*$)")]
LIST = [re.compile(rule, re.I) for rule in (
    r"[\[(,]\s*" + WORD + r"\s*,\s*\[?\s*(?![\"']" + SAFE + r")(?:[\"'](?:-|(?:exec|e|review|resume|fork)[\"'])|\*)",
    r"\[\s*" + WORD + r"\s*(?:,\s*[A-Za-z_]|\]\s*\+)",
    r"\b(?:spawn|exec)\w*\(\s*" + WORD + r"\s*,\s*[A-Za-z_]")]
for top in ("plugins", "shared", "tools"):
    for base, dirs, names in os.walk(os.path.join(sys.argv[1], top)):
        dirs[:] = sorted(d for d in dirs if d not in ("tests", "__pycache__"))
        for name in sorted(names):
            path = os.path.join(base, name)
            if name.startswith("test_") or os.path.islink(path):   # 링크의 정본은 shared/ 에서 본다
                continue
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            rules = SHELL + LIST
            if name.endswith(".md"):
                text, rules = "\n".join(body for _, body in re.findall(r"^[ \t]*(```|~~~)[^\n]*\n(.*?)^[ \t]*\1", text, re.M | re.S)), SHELL
            text = re.sub(r"\\\n", " ", re.sub(r"^[ \t]*#.*$", "", text, flags=re.M))
            if any(rule.search(text) for rule in rules):
                print(os.path.relpath(path, sys.argv[1]))
PY
}

# ── (2) 관측 환경 ────────────────────────────────────────────────────────────
# $1 = scratch 디렉토리. OBS_SENTINEL / OBS_MOCKBIN을 세팅한다.
#
# 가짜 codex 를 두지 못하면 1 을 낸다. 그대로 이으면 `PATH="$OBS_MOCKBIN:$PATH"` 가 이 컴퓨터의 진짜 codex 로
# 풀려 실제 호출이 나가니, 부르는 쪽은 반환값을 보고 멈춘다. `test_codex_gate_observation.sh` 는 게이트를 돌리기 직전에도
# PATH 에서 codex 가 무엇으로 풀리는지 본다(`codex_premise_ok`).
# 실패해도 두 변수는 먼저 정해 둔다 — `set -u` 로 도는 쪽이 준비 실패 대신 「unbound variable」 로 죽지 않게.
obs_setup() {
  OBS_SCRATCH="$1"
  OBS_MOCKBIN="$OBS_SCRATCH/bin"
  # sentinel은 **입력 파일**에 심는다. 빌더가 그것을 프롬프트에 치환하므로,
  # sentinel이 stdin에 있으면 프롬프트가 stdin으로 갔다는 뜻이고 argv에 있으면
  # argv로 샜다는 뜻이다. 프롬프트 전문 대조보다 강하다 — `$(cat f)`가 후행 개행을
  # 삭제해도 sentinel은 온전하다.
  OBS_SENTINEL='CODEX_OBS_SENTINEL_7f3a9c2b'
  mkdir -p "$OBS_SCRATCH/bin"
  cp "$OBS_REPO/plugins/quality-gates/tests/mocks/capture-codex/codex" "$OBS_SCRATCH/bin/codex" || {
    echo "obs_setup: mock codex 복사 실패 — 계속하면 PATH가 real codex로 조용히 폴백한다" >&2
    return 1
  }
  chmod +x "$OBS_SCRATCH/bin/codex"
  cp "$OBS_REPO/plugins/quality-gates/tests/mocks/bin-stubs/"* "$OBS_SCRATCH/bin/" 2>/dev/null || true
  [ -x "$OBS_MOCKBIN/codex" ] || {
    echo "obs_setup: mock codex가 최종적으로 실행 가능한 상태가 아니다($OBS_MOCKBIN/codex) — real codex 폴백 위험" >&2
    return 1
  }
}

# $1 = 후보 파일 경로, $2 = capture 디렉토리. 성공하면 0.
# **fail-closed**: 표에 없는 후보는 비-0을 내고 호출자가 RED로 만든다. 열거이지만
# 방향이 반대다 — 잊으면 조용히 skip되는 게 아니라 검사가 깨진다.
obs_invoke() {
  local cand="$1" capture="$2"
  # 가짜 codex 가 없으면 부르지 않는다 — PATH 가 진짜 codex 로 풀린다.
  if [ ! -x "${OBS_MOCKBIN:-}/codex" ]; then
    echo "obs_invoke: mock codex가 없다(OBS_MOCKBIN=${OBS_MOCKBIN:-<unset>}) — real codex 폴백을 막기 위해 호출을 거부한다" >&2
    return 96
  fi
  local base; base="$(basename "$cand")"
  local work; work="$(mktemp -d "$OBS_SCRATCH/work-XXXXXX")"
  local input="$work/input.md" out="$work/out.yaml"
  printf 'devbrew observation input\n%s\n필요 없는 본문 한 줄.\n' "$OBS_SENTINEL" > "$input"

  local qg="$OBS_REPO/plugins/quality-gates" sd="$OBS_REPO/plugins/spec-distill"
  local rc=0
  case "$base" in
    run_codex_reviewer.sh)
      printf 'diff --git a/x b/x\n+%s\n' "$OBS_SENTINEL" > "$input"
      PATH="$OBS_MOCKBIN:$PATH" CODEX_CAPTURE_DIR="$capture" CLAUDE_PLUGIN_ROOT="$qg" \
        bash "$cand" "$input" "$OBS_REPO" "$out" >/dev/null 2>&1 || rc=$?
      ;;
    run_artifact_codex_reviewer.sh)
      PATH="$OBS_MOCKBIN:$PATH" CODEX_CAPTURE_DIR="$capture" CLAUDE_PLUGIN_ROOT="$qg" \
        bash "$cand" "$input" "$OBS_REPO" "$out" >/dev/null 2>&1 || rc=$?
      ;;
    run_docreview_codex_reviewer.sh)
      # 인자 넷 — <profile> <doc-or-bundle> <project_dir> <out_yaml>. `web` 은 부르는 쪽이 고른다(`OBS_DOCREVIEW_WEB`,
      # 기본 false). true|false 밖의 값은 거부한다 — false 로 떨어뜨리면 켠 것을 재려던 호출이 끈 것을 잰다.
      local web_val="${OBS_DOCREVIEW_WEB:-false}"
      if [ "$web_val" != true ] && [ "$web_val" != false ]; then
        echo "obs_invoke: OBS_DOCREVIEW_WEB 는 true|false 만 받는다 — '$web_val'" >&2
        return 95
      fi
      local profile; profile="$work/docreview-profile.md"
      {
        printf -- '---\n'
        printf 'ground_truth: "devbrew observation fixture"\n'
        printf 'layer_rubric:\n  layer1: [observation]\n  layer2: []\n'
        printf 'allowed_dispositions: [decide, ask]\n'
        printf 'web: %s\n' "$web_val"
        printf -- '---\n'
        printf 'devbrew observation profile\n'
      } > "$profile"
      PATH="$OBS_MOCKBIN:$PATH" CODEX_CAPTURE_DIR="$capture" CLAUDE_PLUGIN_ROOT="$qg" \
        bash "$cand" "$profile" "$input" "$OBS_REPO" "$out" >/dev/null 2>&1 || rc=$?
      ;;
    test_codex_json_extraction.sh)
      # 성공하면 자기 옆에 fixture 를 쓰는 실험이라 사본을 돌린다. cwd 는 레포 안이어야 `git rev-parse --show-toplevel` 이 산다.
      mkdir -p "$work/spike"
      cp "$cand" "$work/spike/"
      cp "$(dirname "$cand")/spike_prompt.md" "$work/spike/" 2>/dev/null || true
      printf '\n%s\n' "$OBS_SENTINEL" >> "$work/spike/spike_prompt.md"
      # `CODEX_API_KEY=t` — 감지기의 판정이 이 컴퓨터의 로그인 여부를 타지 않게 한다.
      ( cd "$OBS_REPO" && PATH="$OBS_MOCKBIN:$PATH" CODEX_CAPTURE_DIR="$capture" \
          CODEX_API_KEY=t \
          bash "$work/spike/$base" ) >/dev/null 2>&1 || rc=$?
      ;;
    *)
      echo "obs_invoke: 인자 표에 없는 후보 — $cand" >&2
      return 90
      ;;
  esac
  return 0   # 러너 계약은 항상 exit 0이고, 관측은 종료 코드가 아니라 캡처로 한다.
}

# obs_invoke의 `case "$base" in ... esac`가 "무엇이 후보로 존재해야 하는가"의
# 유일한 권한 있는 목록이다. 여기서 같은 이름들을 다시 나열하면 목록이 둘이 되고,
# 둘이 갈라지는 순간 커버리지 검사 자체가 무의미해진다(devbrew 열거 금지 제약).
# 그래서 나열하지 않고 `declare -f`로 obs_invoke의 소스를 되읽어 case 라벨을
# 뽑는다 — 표가 바뀌면(러너 추가·개명) 이 함수도 같은 커밋 안에서 자동으로
# 따라간다.
#
# **핵심 불변식: 이 함수는 조용히 덜 걷을 수 없다.** 라벨 한 줄이 구체 파일명
# 으로 분해 안 되면(compound `a|b)`는 분해해서 지원하지만, glob·따옴표·변수
# 경유·기타 미상 형태는 분해 불가) 더 적은 집합을 반환하는 대신 비-0으로
# 으로 분해 안 되면(compound `a|b)`는 분해해서 지원하지만, glob·따옴표·변수
# 경유·기타 미상 형태는 분해 불가) 더 적은 집합을 반환하는 대신 비-0으로
# 실패한다 — 호출자는 그 실패를 실패로 다룬다. 라벨 추출 자체는 나열이 아니라
# case 문법의 구조적 불변식에 의존한다: `case ... in` 직후 첫 줄과 각 `;;`
# 종료 다음 첫 줄은 문법상 항상 다음 arm의 패턴이다(바디가 거기 올 수 없다).
# `esac`가 뒤에 명령이 더 있으면 `esac;`로 세미콜론이 붙어 나오는 것도 흡수한다.
obs_known_candidates() {
  local src label_lines label alt names="" bad=0

  src="$(declare -f obs_invoke)"

  label_lines="$(printf '%s\n' "$src" | awk '
    /case "\$base" in/ { incase=1; expect=1; next }
    incase && /^[[:space:]]*esac;?[[:space:]]*$/ { incase=0; next }
    incase && expect { print; expect=0; next }
    incase && /^[[:space:]]*;;[[:space:]]*$/ { expect=1 }
  ')"

  if [ -z "$label_lines" ]; then
    echo "obs_known_candidates: case 표에서 라벨 줄을 하나도 못 찾았다 — 추출기가 case 문법과 어긋났다" >&2
    return 91
  fi

  while IFS= read -r label; do
    [ -n "$label" ] || continue
    label="$(printf '%s' "$label" | sed -E 's/^[[:space:]]+//; s/[[:space:]]+$//; s/\)$//')"

    # `*` — 의도된 fail-closed 캐치올(obs_invoke의 표에 없는 후보를 막는 방향).
    # 정규식이 우연히 못 맞혀서 빠지는 게 아니라, 여기서 이름으로 콕 집어 제외한다.
    [ "$label" = "*" ] && continue

    # compound 라벨(`a.sh|b.sh)`)은 지원한다 — `|`로 나눠 각 alternative를
    # 구체 파일명 문자셋([A-Za-z0-9_.-])인지 검사한다. 하나라도 그 문자셋을
    # 벗어나면(글롭 메타문자·따옴표·`$`변수·공백 등) 이 라벨 전체를 미상 형태로
    # 보고 시끄럽게 실패한다 — 그 alternative만 조용히 빼고 나머지로 계속하지 않는다.
    while IFS= read -r alt; do
      alt="$(printf '%s' "$alt" | sed -E 's/^[[:space:]]+//; s/[[:space:]]+$//')"
      case "$alt" in
        ''|*[!A-Za-z0-9_.-]*)
          echo "obs_known_candidates: 라벨 '$alt'를 구체 파일명으로 분해할 수 없다(글롭·따옴표·변수 경유·기타 미상 형태) — 원본 라벨: '$label'" >&2
          bad=1
          ;;
        *)
          names="$names
$alt"
          ;;
      esac
    done <<EOF_ALT
$(printf '%s' "$label" | tr '|' '\n')
EOF_ALT
  done <<EOF_LABELS
$label_lines
EOF_LABELS

  [ "$bad" -eq 0 ] || return 92
  printf '%s\n' "$names" | grep -v '^$' | sort -u
}

# ── (3) 캡처 판독 ────────────────────────────────────────────────────────────
# $1 = call 디렉토리. argv를 줄 단위로 emit (인자에 개행이 있으면 그 줄만 깨지는데,
# 우리가 재는 것은 플래그와 sentinel 부재라 영향이 없다).
obs_argv() {
  local a
  while IFS= read -r -d '' a; do printf '%s\n' "$a"; done < "$1/argv"
}

# $1 = capture 디렉토리 → 기록된 호출 수
obs_call_count() {
  local n=0 d
  for d in "$1"/call-*; do [ -d "$d" ] && n=$((n + 1)); done
  printf '%s\n' "$n"
}

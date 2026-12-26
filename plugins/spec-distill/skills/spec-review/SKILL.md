---
name: spec-review
description: >
  Use right after superpowers:brainstorming writes and commits a design doc
  (`...-design.md` in the design-doc folder `specs_dir`), before superpowers:writing-plans — this review takes the
  place where brainstorming, after its builder check and that check's questions, hands the document
  over for approval. Pass the design doc path as the argument. Optionally pass `--bundle <epic bundle, context brief, or job file (INTENT.md)>` — it must be the file the design doc's `source_intent` names. Runs the shared
  document-review engine with the design-doc profile (snapshot → detection → codex → anonymize →
  re-critique → freeze-check and routing → gate) inside a single turn and closes with the shared
  proceed gate. Design-mode only — the context brief has its own reviewers (reviewing-brief).
metadata:
  cost_class: medium
argument-hint: <설계문서 경로> [--bundle <에픽 묶음|context brief|과제 파일>]
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill spec-review)
---

# spec-review — 문서 리뷰 엔진의 design doc 자리

이 skill 은 진입 껍데기다. 한 라운드의 절차는 공유 엔진이 갖고 있고, 여기 남는 것은 이 자리의
것 — 진입 검사 · 입력 · 프로필 · dispatch 둘 · 게이트 · degrade 채널 — 뿐이다.

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill spec-review`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽는다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — spec-distill 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 아래 의존 확인 펜스로 간다. 그 줄의 `root=` 값을 `## 입력` 에서 쓴다 |
| `[devbrew-entry] error …` | 사전 검사가 실패했다는 것과 `reason=` 값을 알리고, `[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리).` 를 내고 멈춘다 |
| `[shell command execution disabled by policy]` | `disableSkillShellExecution` 정책이 사전 검사를 막았다는 것을 알리고, 위 복귀 문장을 내고 멈춘다 |
| 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어(치환 실패 · 출력 소실) 사전 검사 결과가 없다는 것과 정책 설정과는 무관하다는 것을 알리고, 위 복귀 문장을 내고 멈춘다 |

의존 확인 — 아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
python3 "$SD/scripts/check_deps.py" entry --plugin-root "$SD" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 아래 `## 진입 검사`(1.5)로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다 — 위 복귀 문장을 덧붙인다 |
| 그 밖 | 의존 확인이 실패해 필요한 프로그램을 확인하지 못했다는 것과 rc 값을 알리고, 위 복귀 문장과 펜스 출력을 내고 멈춘다 |

## 진입 검사

`## 진입 단계` 의 감시줄 판독과 의존 확인 펜스 다음(1.5)에 한 번 돈다 — 인자 해석·후보 제시보다, 엔진 라운드보다 앞이다. 검사는
이 펜스가 하고, 산문은 펜스 출력의 **마지막 줄**(판결)만
읽는다 — 조건을 산문으로 적지 않는다. 산문 조건은 집행되지 않는다.

<!-- review-entry:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
ENTRY="$SD/scripts/review_entry.py"
RETURN_MSG="[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
if [ ! -f "$ENTRY" ]; then
  block="$(printf '%s\n' "[spec-distill] 진입 검사 실패(끔으로 친다) — 모듈 부재: $ENTRY" "review-entry: DISABLED:entry_check_failed")"
else
  entry_err="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX" 2>/dev/null || printf '/dev/null')"
  entry_out="$(python3 "$ENTRY" 2>"$entry_err")"; entry_rc=$?
  entry_err_last="$(tail -n 1 "$entry_err" 2>/dev/null)"
  [ "$entry_err" != /dev/null ] && rm -f "$entry_err"
  if [ "$entry_rc" -ne 0 ]; then
    block="$(printf '%s\n' "[spec-distill] 진입 검사 실패(끔으로 친다) — $ENTRY rc=$entry_rc: $entry_err_last" "review-entry: DISABLED:entry_check_failed")"
  else
    block="$(printf '%s' "$entry_out" | python3 -I -X utf8 -c '
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
raw = sys.stdin.buffer.read().decode("utf-8", "replace")
try:
    d = json.loads(raw)
except ValueError:
    d = None
ok = (isinstance(d, dict)
      and isinstance(d.get("advisories"), list)
      and all(isinstance(a, str) and "\n" not in a and "\r" not in a for a in d["advisories"]))
if not ok:
    print("[spec-distill] 진입 검사 실패(끔으로 친다) — 출력이 계약(JSON 객체 · advisories 문자열 배열 · 개행 없음)을 어긴다: " + raw[:120].replace("\n", " "))
    print("review-entry: DISABLED:entry_check_failed")
    sys.exit(0)
for a in d["advisories"]:
    print(a)
print("review-entry: PROCEED")
')" || block="$(printf '%s\n' "[spec-distill] 진입 검사 실패(끔으로 친다) — 출력 계약 검사기 자체가 실패했다" "review-entry: DISABLED:entry_check_failed")"
  fi
fi
verdict="$(printf '%s\n' "$block" | tail -n 1)"
case "$verdict" in
  "review-entry: PROCEED"|"review-entry: DISABLED:"?*) ;;
  *) verdict="review-entry: DISABLED:entry_check_failed" ;;
esac
printf '%s\n' "$block" | sed '$d'
[ "$verdict" = "review-entry: PROCEED" ] || printf '%s\n' "$RETURN_MSG"
printf '%s\n' "$verdict"
```
<!-- review-entry:end -->

마지막 줄이 정확히 `review-entry: PROCEED` 일 때만 `## 입력` 을 거쳐 `## 절차` 로 간다.
그 밖이면 — `review-entry: DISABLED:<사유>` — 펜스가 낸 `[spec-distill]` 줄(실패 사유 ·
advisory · 복귀 지시)을 **그대로** 보이고 게이트 없이 끝난다(그 줄들의 마지막이 복귀
지시다). `PROCEED` 여도 `[spec-distill]` 줄(은퇴
스위치 공시)이 있으면 그대로 보인다.

진입
검사 자신이 실패하면(모듈 부재 · rc≠0 · 출력 계약 위반 · 검사기 자체 실패) 끔으로 친다.

## 입력

`$spec_path` 는 **호출 인자**다 — `Skill spec-distill:spec-review <설계문서 경로>` 또는
`/spec-distill:spec-review <경로>`. 인자가 `@` 로 시작하면 그 `@` 하나를 뗀다. 상대 경로면 진입 단계 감시줄의 `root=` 기준 절대 경로로 바꿔 쓴다.

**경로 대입 줄.** 이 skill 의 펜스 앞에 붙이는 값 대입은 전부 아래 꼴이다 — 변수 하나마다 세 줄이다. 첫 줄의 `spec_path` 를 그 변수 이름으로 바꾸고, `<경로 그대로>` 자리에 값을 글자 그대로 넣는다. 값을 따옴표로 감싸지 않는다(따옴표 heredoc 이 글자 그대로 넘긴다). 값이 없으면 값 줄을 빈 줄로 둔다. 값에 줄바꿈이 있으면 대입하지 말고 멈춰 그 사실과 값을 사용자에게 보인다(`approval_choice` 만 예외 — 아래 그 변수 줄). 값에 구분 줄(`DEVBREW_PATH_EOF`)과 똑같은 줄이 있으면 그 변수의 여는 줄과 닫는 줄의 구분자를 값에 없는 다른 낱말로 함께 바꾼다. 변수마다 넣는 값:

- `spec_path` — 위에서 절대 경로로 바꾼 설계문서 경로
- `bundle_arg` — `--bundle` 값(없으면 빈 값)
- `repo_root` — 진입 단계 감시줄의 `root=` 값
- `bundle_path` — 아래 번호 대조 진입 펜스가 낸 `bundle-entry: PROCEED` 뒤 경로
- `approval_choice` — 승인 게이트에서 고른 선택지 원문(기타 칸이면 사용자가 적은 글. token · key · credential 로 보이는 값은 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다. 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾸고, 그 밖의 글자는 그대로 둔다). `single-roadmap.md` 를 따르는 일은 그 파일이 정한 고른 글을 넣는다. 그 밖에 기타 칸 글이 여러 줄이면 이 변수만은 멈추지 않고 값 줄을 빈 줄로 둔다 — 승인 줄 펜스가 승인 줄만 건너뛰고 커밋 · 리더 부르기는 그대로 잇는다

<!-- path-assign:begin -->
```bash
IFS= read -r spec_path <<'DEVBREW_PATH_EOF'
<경로 그대로>
DEVBREW_PATH_EOF
```
<!-- path-assign:end -->

인자에 `--bundle <에픽 묶음|context brief|과제 파일>` 가 붙으면 그 값을 `bundle_arg` 로 뗀다 — 설계문서 경로는 첫 인자다. 상태 디렉토리 블록 다음, 엔진 라운드 전에 아래 펜스를 한 번 돌린다. 펜스 앞에 `spec_path` · `bundle_arg` · `repo_root` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌린다. `--bundle` 은 리뷰어에게 가지 않는다 — 리뷰어는 설계문서 frontmatter `source_intent`(옛 문서는 `source_interview`) 로 정답 출처에 닿고, 이 펜스는 그 값이 그 머리 키와 같은 파일인지 확인해 진입 대조와 승인 때 로드맵 위치의 입력으로 쓴다.

<!-- bundle-entry:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
RETURN_MSG="[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
echo "[spec-distill] 읽은 트리: 이 작업공간"
be_rc=0
be_out="$(python3 "$SD/scripts/spec_review_bundle.py" entry --spec "${spec_path:-}" --bundle "${bundle_arg:-}" --root "${repo_root:-}" 2>&1)" || be_rc=$?
be_last="$(printf '%s\n' "$be_out" | tail -n 1)"
case "$be_last" in
  "bundle-entry: REFUSE")
    printf '%s\n' "$be_out" | sed '$d'
    printf '%s\n' "$RETURN_MSG" "$be_last" ;;
  "bundle-entry: PROCEED "*)
    printf '%s\n' "$be_out" ;;
  *)
    [ -n "$be_out" ] && printf '%s\n' "$be_out"
    echo "[spec-distill] 번호 대조 진입 검사가 실패했다(rc $be_rc) — --bundle 확인과 번호 대조 없이 리뷰한다."
    echo "질문 줄: 번호 대조 경고 1개: 검사 불가"
    echo "번호 대조 경고 1개"
    echo "bundle-entry: PROCEED -" ;;
esac
```
<!-- bundle-entry:end -->

마지막 줄이 `bundle-entry: REFUSE` 면 펜스가 낸 `[spec-distill]` 줄들(읽은 트리 줄 · 쓸 수 없는 사유 · 복귀 문장)을 그대로 보이고 게이트 없이 끝낸다 — `### 대상 부재` 와 같은 예외 경로다. `bundle-entry: PROCEED` 면 그 앞 줄들(읽은 트리 줄 · 번호 대조 출력)을 사용자에게 그대로 보이고 리뷰를 시작한다 — 리뷰는 경로로 받은 설계문서를 이 작업공간의 파일로 읽는다. `번호 대조 경고 <N>개` 의 N 과 `PROCEED` 뒤의 경로(`-` 면 없음)는 `## 게이트` 가 쓴다. 번호 대조가 「검사 불가」여도 리뷰는 계속한다 — 사람이 보는 경고이지 리뷰의 정답이 아니다.

인자가 없으면 후보를 뽑아 `AskUserQuestion` 으로 고르게 한다(추천을 달지 않는다 — 어느 문서를 리뷰할지는 사용자가 고른다) — 설계문서(`-design.md`)를 추가한 최근
커밋 50개에서 나온 것 중 최신 5개와 untracked 전부:

<!-- review-candidates:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
top="$(git rev-parse --show-toplevel)"
SPECS="$(python3 "$SD/scripts/repo_defaults.py" get specs_dir --root "$top")" || SPECS=""
[ -n "$SPECS" ] || { echo "[spec-distill] 설계문서 폴더를 정하지 못했다 — 위 줄의 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
git -C "$top" -c core.quotePath=false log -n 50 --diff-filter=A --name-only --pretty=format: -- "${SPECS}*-design.md" | awk 'BEGIN{FS="\037"} NF && !seen[$NF]++' | while IFS= read -r p; do [ -e "$top/$p" ] && printf '%s/%s\n' "$top" "$p"; done | head -n 5
git -C "$top" -c core.quotePath=false ls-files --others --exclude-standard -- "${SPECS}*-design.md" | while IFS= read -r p; do [ -e "$top/$p" ] && printf '%s/%s\n' "$top" "$p"; done
```
<!-- review-candidates:end -->

후보가 없거나, 사용자가 고르지 않거나, 펜스가 멈추면(그 사유를 그대로 보인다) 아래 「대상 부재」로 끝낸다.

상태 디렉토리는 `state_path.py` 리졸버(세션)와 엔진의 `state-dir-for`(문서)로 연다 — 이 문서의 엔진 상태
(`docreview-state.md`)와 codex 산출물이 여기 산다:

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}")"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"   # 엔진 상태 — 이 문서만의 디렉토리
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
if [ ! -f "$SD/scripts/state_path.py" ]; then
  STATE_DIR=""
  echo "[spec-distill] 상태 리졸버 부재: $SD/scripts/state_path.py (플러그인 루트 미해석) — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
elif [ -z "$harness_sid" ] || [ -z "$ROOT" ]; then
  STATE_DIR=""
  echo "[spec-distill] 세션 상태 디렉토리를 특정할 수 없다(session id 또는 state root 미해석) — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
fi
```

두 `[spec-distill]` 줄(상태 리졸버 부재 · 세션 상태 디렉토리 미특정) 중 하나가 나오면 게이트 없이 끝낸다 —
아래 `### 대상 부재` 의 하위 경우다.

엔진 상태(`$STATE_DIR`)는 **문서별**이다 — 문서 경로의 순수 함수
(`<state-root>/.docreview/<stem>-<해시>`)라서 같은 문서는 dispatch 와 세션을 넘어 같은 디렉토리로
돌아와 라운드와 재리뷰 상한이 이어지고, 다른 문서는 다른 디렉토리로 간다. 한 디렉토리를
여러 문서가 쓰면 둘째 문서가 첫 문서의 라운드·상한·finding 위에서 시작한다(`init` 은 그런 원장을
`state_doc_mismatch` 로 거부한다). 그러므로 `$spec_path` 를 이 블록보다 **먼저** 경로 대입 줄로 대입한다. 세션 id
를 못 풀면 위 블록이 `$STATE_DIR` 을 비우고, `$spec_path` 가 비면 도출이 사유를 stderr 로 내고 빈 값이다 — 선결의
`init` 이 `state_dir_missing` 으로 멈춘다. **선결의 `init` 이 rc 0 이 아니면 값과 무관하게 이 라운드를
진행하지 않는다** — `begin-round` 는 원장에 적힌 문서만 읽으므로, `state_doc_mismatch` 같은 거부를 넘어
진행하면 다른 문서의 원장 위에서 라운드가 돈다.

### 대상 부재 — 게이트 없이 끝나는 경로 (정본 Step A)

`$spec_path` 가 working-tree 에 없거나(삭제된 워크트리 경로 등) 인자 없이 불려 후보를 고르지
않았으면 게이트를 띄우지 않는다. 어느 설계문서 경로가 없는지와 그 까닭(working-tree 에 없거나 후보를 고르지
않았다), handoff 를 진행하지 않는다는 것을 알리고, 아래 복귀 문장을 그대로 내고 끝낸다. 승인 게이트 직전에도 같은
확인을 한 번 더 한다.

> `[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리).`

원장 열기가 표지를 잡은 뒤 이 경로로 끝나면 `### codex 창 닫기` 펜스를 `--now` 로 돈 다음 `## 표지와 원장 열기` 의 해제
펜스(`ledger-release`)로 푼다(남의 표지는 풀지 않는다).

## 표지와 원장 열기 — 라운드마다 선결 앞

절차서의 선결(`mkdir -p` · `init`) 앞에 매 라운드 이 펜스를 같은 Bash 호출 앞에 이어 붙여 돈다. 펜스 앞에
`spec_path` 의 경로 대입 줄을 붙이고, 정리가 남은 codex 창을 닫을 수 있으니 Bash 제한 시간을 600초(`timeout: 600000`)로 준다. 마지막 줄이 판결이고, `HELD` 가 아니면 펜스가 rc 3 으로 끝나 같은 호출의 뒤 명령이 돌지 않는다.
원장 자리가 레포 밖이거나 레포 꼭대기 아래에서 링크(`.claude` · `spec-distill` · `.docreview` 포함)를
지나면 만들지 않는다. 원장 정리는 이 세션이 이미 표지를 쥔 다음 라운드가 아니면 원장 자리를 만들기
전에 한 번 돈다.

<!-- ledger-open:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" --ensure)" || ROOT=""
common_dir() { d="$(git rev-parse --git-common-dir 2>/dev/null)" && [ -n "$d" ] && (cd "$d" && pwd -P); }
here_top="$(git rev-parse --show-toplevel 2>/dev/null || true)"; here_common="$(common_dir || true)"
if [ -n "${spec_path:-}" ] && doc_top="$(cd "$(dirname "$spec_path")" 2>/dev/null && git rev-parse --show-toplevel 2>/dev/null)"; then
  [ "$(cd "$(dirname "$spec_path")" && common_dir || true)" = "$here_common" ] || echo "[spec-distill] 리뷰 원장은 문서가 사는 레포(${doc_top})의 것을 쓴다 — 지금 작업 폴더의 레포(${here_top:-없음})와 다르다."
fi
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
lo="ERROR"
if [ -z "$harness_sid" ]; then
  echo "[spec-distill] 세션 id 를 얻지 못해 동시 리뷰 표지를 잡을 수 없다 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
  lo="NO_SESSION"
elif [ -z "$ROOT" ]; then
  echo "[spec-distill] 상태 폴더를 쓸 수 없다(위 사유) — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
  lo="NO_DIR"
elif [ -z "$STATE_DIR" ] || ! python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR"; then
  echo "[spec-distill] 원장 자리를 열지 못했다(STATE_DIR='${STATE_DIR:-}' — 비었거나 레포 밖이거나 링크를 지난다, 위 사유) — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
  lo="NO_DIR"
else
  own=""; [ -f "$STATE_DIR/reviewing-by" ] && [ ! -L "$STATE_DIR/reviewing-by" ] && own="$(head -n 1 "$STATE_DIR/reviewing-by" 2>/dev/null)"
  [ "$own" = "$harness_sid" ] || python3 "$SD/scripts/ledger_sweep.py" --root "$ROOT" || echo "[spec-distill] 원장 정리가 실패했다 — 리뷰는 계속한다."
  if ! mkdir -p "$STATE_DIR" 2>/dev/null; then
    echo "[spec-distill] 원장 자리를 만들지 못했다(STATE_DIR='${STATE_DIR}') — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
    lo="NO_DIR"
  else
    python3 "$SD/scripts/ledger_marker.py" resume-note --dir "$STATE_DIR" --session "$harness_sid"
    m_rc=0; m_out="$(python3 "$SD/scripts/ledger_marker.py" acquire --dir "$STATE_DIR" --session "$harness_sid")" || m_rc=$?
    if [ "$m_rc" -eq 0 ]; then
      lo="HELD"
    elif [ "$m_rc" -eq 3 ]; then
      case "$m_out" in ""|*[!A-Za-z0-9_-]*) m_who="(알 수 없는 표지)" ;; *) m_who="$m_out" ;; esac
      echo "[spec-distill] 다른 세션(${m_who})이 이 문서를 리뷰하고 있다 — ${STATE_DIR}"
      lo="OTHER:${m_who}"
    else
      echo "[spec-distill] 동시 리뷰 표지를 잡지 못했다(rc ${m_rc}) — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)."
      lo="ERROR"
    fi
  fi
fi
echo "ledger-open: ${lo}"
[ "$lo" = HELD ] || exit 3
```
<!-- ledger-open:end -->

| 마지막 줄 | 동작 |
|---|---|
| `ledger-open: HELD` | 선결로 간다 |
| `ledger-open: OTHER:<sid>` · `OTHER:(알 수 없는 표지)` | 멈추고 `AskUserQuestion` 하나로 그만둘지 이어 쓸지 묻는다. 이어 쓰는 선택지의 이름은 「이어 씀」 이고, 이어 쓰면 표지가 이 세션 것으로 바뀐다는 것을 알린다. 그만두는 쪽을 권한다. 「이어 씀」 이면 아래 넘겨받기 펜스를 돈 뒤 이 펜스를 다시 돈다. 그만두면 다른 세션이 이 문서를 리뷰하고 있어 그만뒀다는 것을 알리고, `[spec-distill] 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리).` 를 보이고 게이트 없이 끝난다(남의 표지라 풀지 않는다) |
| `ledger-open: NO_SESSION` · `NO_DIR` · `ERROR` | 그 `[spec-distill]` 줄을 보이고 게이트 없이 끝난다(`### 대상 부재` 의 하위 경우) |

<!-- ledger-takeover:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$harness_sid" ] && [ -n "$STATE_DIR" ] && python3 "$SD/scripts/ledger_marker.py" takeover --dir "$STATE_DIR" --session "$harness_sid"
```
<!-- ledger-takeover:end -->

이 펜스는 사용자가 「이어 씀」을 고른 뒤에만 돈다.

해제 펜스 — 원장 열기가 `HELD` 를 낸 뒤 게이트 없이 끝나는 출구(`### 대상 부재`)에서 돈다. 펜스 앞에
`spec_path` 의 경로 대입 줄을 붙인다.

<!-- ledger-release:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$harness_sid" ] && [ -n "$STATE_DIR" ] && [ -d "$STATE_DIR" ] && python3 "$SD/scripts/ledger_marker.py" release --dir "$STATE_DIR" --session "$harness_sid"
```
<!-- ledger-release:end -->

## 프로필

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
PROFILE="${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/design-doc.md"
```

프로필은 `design-doc.md` 로 **고정**이다 — 이 skill 은 design 자리 전용이고 다른 프로필을 고르지 않는다.

## 절차

```
Read ${CLAUDE_PLUGIN_ROOT}/references/reviewing-document.md
```

그 파일의 여덟 단계를 **한 턴 안에서** 돈다. 절차를 여기 복사하지 않는다 — 네 자리가 같은 절차를
쓰기 때문에 공유 정본에 두는 것이다. `--state-dir` 는 위 `$STATE_DIR` 이고, 상한은 그 문서가 정하는
재리뷰 상한(기본 2 — 게이트 둘째 줄이 알린다)이다(라운드 4 이상은 사용자가 승인 게이트에서 열어야만 돈다).

**원장 쓰기 전 확인.** 절차서의 원장 쓰기 명령 — `docreview_state.py` 의 `init` · `begin-round` ·
`record-findings` · `decide` · `fix` · `ask` · `defer` · `observe-diff` · `advice` · `declare-related` · `log-decision` · `gate-file`, `docreview_route.py` 의
`prepare-recritic` · `finalize`, `docreview_anchor.py check-intent` — 은 전부 같은 Bash 호출 안에서 아래 한 줄
**다음에만** 부른다. rc 가 0 이 아니면 그 명령을 부르지 않고 사유를 보이고 멈춘다 — 다른 세션이 표지를 넘겨받았거나
표지가 없다.

<!-- ledger-guard:begin -->
```bash
g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
```
<!-- ledger-guard:end -->

**4단계 codex.** `${CLAUDE_PLUGIN_ROOT}/references/codex-review.md` 를 읽고 그 절차를 따른다(도중에 맥락을 잃었으면 다시 읽는다). 절차에 줄 것은
절차서 4단계와 아래 두 펜스가 정한다. 담을 커밋은 띄우기 펜스가 문서가 사는 작업 폴더를 `scripts/seal-worktree.sh` 로 담아 만들고, 견줄 커밋은
없다. 복사본은 `scripts/qg-worktree.sh` 가 만든다. 문서 경로는 펜스가 적으니 `<첫 글의 나머지>` 만 쓴다 — 왜 바꿨나에는 설계문서 머리의
`source_intent`(옛 문서는 `source_interview`) 경로를 적고, 앞 라운드의 지적이나 결론은 적지 않는다. 글에 구분 줄(`DEVBREW_CODEX_PROMPT_EOF`)과
똑같은 줄이 있으면 여는 줄과 닫는 줄의 구분자를 함께 바꾼다. codex 펜스마다 앞에 `spec_path` 의 경로 대입 줄을 붙이고, Bash 제한 시간을 600초(`timeout: 600000`)로 준다.

띄우기 — 탐지 dispatch 와 나란히, 라운드마다 한 번. 끄는 스위치는 `start` 가 읽으므로 조건을 따로 보지 않고 그대로 돌린다:

<!-- codex-gate:begin runner=codex_review.py -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="${harness_sid:-$(python3 "$SD/scripts/state_path.py" session-id || true)}"
ROOT="${ROOT:-$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)}"
STATE_DIR="${STATE_DIR:-$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)}"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
RD="$STATE_DIR/codex"
CODEX_YAML="$STATE_DIR/docreview-codex.yaml"
if [ -z "${spec_path:-}" ] || [ -z "$harness_sid" ] || [ -z "$STATE_DIR" ]; then
  echo "[spec-distill] codex 게이트 입력 부재 — spec_path='${spec_path:-}' 세션='$harness_sid' STATE_DIR='$STATE_DIR'. spec_path 의 경로 대입 줄을 이 펜스 앞에 붙여 같은 Bash 호출로 돌린다." >&2
  echo "codex-review: FAILED gate_inputs_missing"
elif ! held="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)"; then
  echo "[spec-distill] 이 문서의 리뷰 표지가 이 세션 것임을 확인하지 못해 codex 를 띄우지 않았다: ${held}" >&2; case "$held" in *"다른 세션"*) echo "codex-review: FAILED other_session" ;; *) echo "codex-review: FAILED marker_missing" ;; esac
elif [ -L "$RD" ] || ! mkdir -p "$RD" 2>/dev/null; then
  echo "[spec-distill] codex 의 실행 폴더가 링크이거나 만들 수 없다: $RD" >&2; echo "codex-review: FAILED run_dir_unusable"
else
  SESSION_DIR="$PWD"
  DOC_DIR="$(dirname "$spec_path")"; TOP="$(git -C "$DOC_DIR" rev-parse --show-toplevel 2>/dev/null)" || TOP="$DOC_DIR"   # 복사본은 문서가 사는 레포에서 뜬다
  COMMIT="$(cd "$TOP" && bash "$SD/scripts/seal-worktree.sh" seal "$harness_sid")" || COMMIT=""
  REL="$(git -C "$DOC_DIR" rev-parse --show-prefix 2>/dev/null || true)$(basename "$spec_path")"; DOC="$spec_path"
  case "/$(printf '%s' "$REL" | tr '[:upper:]' '[:lower:]')/" in
    */.agents/*|*/.codex/*) AT="" ;;   # 복사본에서 빠진다
    */.env/*|*/.env.*) AT=HEAD ;;      # 커밋한 것만 복사본에 있다
    *) AT="$COMMIT" ;;
  esac
  # git 변수가 다른 레포를 가리키면 TOP 이 그 레포라, 같은 이름의 다른 문서일 수 있다
  if [ -n "$AT" ] && [ "$TOP/$REL" -ef "$spec_path" ] && git -C "$TOP" cat-file -e "$AT:$REL" 2>/dev/null; then DOC="$REL (이 폴더 기준)"
  elif [ "$AT" = HEAD ]; then echo "[spec-distill] '$REL' 은 커밋하지 않은 .env 파일이라 복사본에 없고, 원본은 codex 가 읽지 못하게 막는다" >&2; echo "codex-review: FAILED doc_not_readable"; exit 1; fi
  FIRST_MSG="$RD/prompt.md"
  { printf '리뷰할 설계문서: %s\n\n' "$DOC"; cat <<'DEVBREW_CODEX_PROMPT_EOF'
<첫 글의 나머지>
DEVBREW_CODEX_PROMPT_EOF
  } | python3 "$SD/scripts/nofollow_write.py" run --out "$RD/prompt.md" -- cat || FIRST_MSG=""   # 쓰지 못했으면 앞 라운드의 글을 보내지 않고 start 가 실패로 끝낸다
  ( cd "$TOP" && python3 -I -X utf8 "$SD/scripts/codex_review.py" start --commit "$COMMIT" --prompt "$FIRST_MSG" \
    --run-dir "$RD" --out "$CODEX_YAML" --session "$harness_sid" --session-dir "$SESSION_DIR" --session-dir "$DOC_DIR" ) || echo "codex rc=$?"
fi
```
<!-- codex-gate:end -->

기다리기 — `STARTED` 면 배경으로 돌린다. 이번 라운드가 `STARTED` 였고 `FAILED` 로 끝나지 않았으면 5단계 바로 앞에서 한 번 더 돌린다:

<!-- codex-wait:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
harness_sid="${harness_sid:-$(python3 "$SD/scripts/state_path.py" session-id || true)}"
ROOT="${ROOT:-$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)}"
STATE_DIR="${STATE_DIR:-$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)}"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$STATE_DIR" ] || { echo "[spec-distill] codex 의 실행 폴더를 찾지 못했다 — spec_path='${spec_path:-}'" >&2; exit 1; }
held="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { echo "[spec-distill] 이 문서의 리뷰 표지가 이 세션 것임을 확인하지 못해 codex 의 답을 받지 않았다: ${held}" >&2; case "$held" in *"다른 세션"*) echo "codex-review: FAILED other_session" ;; *) echo "codex-review: FAILED marker_missing" ;; esac; exit 1; }
DOC_DIR="$(dirname "$spec_path")"; TOP="$(git -C "$DOC_DIR" rev-parse --show-toplevel 2>/dev/null)" || TOP="$DOC_DIR"
if ! python3 "$SD/scripts/docreview_route.py" this-round --state-dir "$STATE_DIR" --file "$STATE_DIR/codex/prompt.md"; then
  echo "[spec-distill] 이번 라운드에 codex 를 띄운 흔적을 확인하지 못했다(위 사유) — 앞 라운드의 답을 받지 않도록 기다리지 않았다. 띄우기 펜스를 아직 돌리지 않았으면 돌리고, 돌렸는데 실패했으면 그 사유로 codex 없이 잇는다" >&2
  echo "codex-review: FAILED not_started"; exit 1
fi
( cd "$TOP" && python3 -I -X utf8 "$SD/scripts/codex_review.py" wait --run-dir "$STATE_DIR/codex" --prompt "$STATE_DIR/codex/prompt.md" ) || echo "codex rc=$?"
```
<!-- codex-wait:end -->

마지막 창은 `### codex 창 닫기` 가 닫는다.

`DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1` 은 codex 만, `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 은 codex 의 웹 검색만 끄고 탐지 리뷰는 그대로 돈다.
스위치는 캐시하지 않고 `start` 마다 다시 읽는다. codex 가 돌지 않은 사유는 아래 degrade 채널로 공시한다.

## dispatch 블록 둘

`${PROFILE}` 에는 경로가 아니라 **프로필 파일의 내용**을 싣는다 — 플러그인 캐시는 사용자 프로젝트 밖이라 리뷰어의
Read 가 거부된다. 탐지 dispatch 직전에(재dispatch 포함) 아래 펜스를 돌려 그 stdout 전문을 탐지와 재비판의
`<profile>` 슬롯에 싣는다. 펜스의 rc 가 0 이 아니면 dispatch 하지 않는다 — 펜스가 critic 출력 파일
(`$STATE_DIR/critic.txt` 와 `$STATE_DIR/critic-<번호>.txt`)을 비우고(`$STATE_DIR` 이 비면 건너뛴다) 5단계가 그것을
critic 사망(rc 4)으로 읽어 재dispatch 1회(이 펜스부터 다시), 또 실패면 「미검증」이다. 엔진도 라운드 시작보다 오래된 critic 파일을 부재로
읽는다(`critic_predates_round`). 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여 이 펜스와 **같은 Bash 호출**에서 대입한다(codex 게이트 펜스와
같다) — 새 셸에는 앞 호출의 대입이 남지 않아 `$STATE_DIR` 이 비고, 그러면 펜스는 비움을 건너뛰고 그 사실을 알린다.

<!-- profile-content:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}")"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"   # 엔진 상태 — 이 문서만의 디렉토리
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
PROFILE="${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/design-doc.md"
prof_rc=0; PROFILE_TEXT="$(cat "$PROFILE")" || prof_rc=$?
if [ "$prof_rc" -ne 0 ] || [ -z "$PROFILE_TEXT" ]; then
  echo "[spec-distill] 프로필 내용을 읽지 못했다(cat rc $prof_rc): $PROFILE — 탐지 · 재비판을 dispatch 하지 않는다. 5단계가 critic 사망으로 읽는다(재dispatch 1회 → 「미검증」)." >&2
  if [ -n "${STATE_DIR:-}" ] && [ -d "$STATE_DIR" ]; then
    clr_rc=0; bash "$SD/scripts/clear_critic_outputs.sh" "$STATE_DIR" >&2 || clr_rc=$?
    case "$clr_rc" in 0|1|2) ;; *) echo "[spec-distill] critic 출력 파일을 비우지 못했다 — 비우는 스크립트가 돌지 않았다(rc ${clr_rc}): $SD/scripts/clear_critic_outputs.sh" >&2 ;; esac
  else
    echo "[spec-distill] critic 출력 파일을 비우지 않았다 — STATE_DIR 도출 실패(spec_path='${spec_path:-}' · harness_sid='${harness_sid:-}' · STATE_DIR='${STATE_DIR:-}'). spec_path 는 「## 입력」의 경로 대입 줄로 이 펜스와 같은 Bash 호출에서 대입한다. 5단계는 라운드 시작보다 오래된 critic 파일을 부재로 읽는다(critic_predates_round)." >&2
  fi
  exit 1
fi
# frontmatter 의 `must_catch:` 줄(엔진 라우팅 키)은 리뷰어에게 싣지 않는다 — 막는 축을 아는 리뷰어는 category 로 차단 여부를 조종할 수 있다.
printf '%s\n' "$PROFILE_TEXT" | sed -e '2,/^---$/{' -e '/^must_catch:/d' -e '}'
```
<!-- profile-content:end -->

3단계 탐지 — 1단계 출력의 `config.detectors.value`(N) 만큼 아래 블록을 dispatch 한다(한 메시지에 Agent 호출 여럿 —
병렬). 리뷰어 i 의 출력을 요약·전사 없이 verbatim 파일 `$STATE_DIR/critic-<i>.txt`(i = 1…N)로 저장한다. N 명이라는
규모는 게이트 둘째 줄이 알린다 — 선언된 fan-out 이다. 파싱은 `docreview_route.py` 가 그 파일들에서 한다.
`RELATED_CHANGES` 는 `python3 "$SD/scripts/docreview_state.py" related-changes --state-dir "$STATE_DIR"` 출력이다 — 이번 라운드에 사용자가 고친다로 정한 결정 때문에 함께 바뀐 절의 제목과 앵커뿐이고, 없으면 빈 값이다(명령이 실패하면 빈 값으로 두되 그 사실을 알린다).

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({
  description: "Document review detection (layer 1 then layer 2)",
  subagent_type: "spec-distill:doc-critic",
  // **처분** — consumer=plugins/spec-distill/scripts/docreview_route.py · fail-closed
  // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `doc-critic` 을 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
  // 센 아래로 고르지 않는다. 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
  model: "<tier_line 의 첫 낱말>",
  effort: "<tier_line 의 둘째 낱말>",
  prompt: "<document>${DOCUMENT}</document>
    <profile>${PROFILE}</profile>
    <prior_finding_ids>${PRIOR_FINDING_IDS}</prior_finding_ids>
    <related_changes>${RELATED_CHANGES}</related_changes>"
})
```

6단계 재비판 — 입력 슬롯은 **다섯**이고 그중 `diff` 와 `related_changes` 는 **선택**이다: 문서 · `prep.json` 의
`items`(출처 라벨 없음) · 프로필 · `diff`(선택) · `related_changes`(선택 — 위 탐지와 같은 출력). 이 자리(문서 경로)는 `diff` 를 싣지 않는다 —
싣는 것은 코드 경로뿐이고, 재비판자는 `diff` 를 못 받으면 「이 변경이 도입했는가」 축을 쓰지
않는다. dispatch 사유도, 이전 대화도, 어느 리뷰어가 냈는지도 넣지 않는다 — 그것을 알면 판단이 그
프레이밍을 흡수한다. 출력은 verbatim 파일(`recritic.txt`)로.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({
  description: "Framing-blind re-critique of the finding list",
  subagent_type: "spec-distill:doc-recritic",
  // **처분** — consumer=plugins/spec-distill/scripts/docreview_route.py · fail-open
  // 등급: 센(strong). 크기 · 위험이 크면 최상(top)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `doc-recritic` 을 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
  // 센 아래로 고르지 않는다. 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
  model: "<tier_line 의 첫 낱말>",
  effort: "<tier_line 의 둘째 낱말>",
  prompt: "<document>${DOCUMENT}</document>
    <findings>${FINDINGS}</findings>
    <profile>${PROFILE}</profile>
    <related_changes>${RELATED_CHANGES}</related_changes>"
})
```

## 게이트

골격 · 두 가드 · 예외 경로의 정본은 아래 파일이다. 게이트 진입 시 읽고 따른다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md
```

엔진 8단계의 `docreview_state.py gate --state-dir "$STATE_DIR" --render` 가 어느 게이트인지 정한다.
`round_gate_needed` 면 라운드 게이트(결정 묶음 + 차단 `ask`, 렌더 순서)를 **`AskUserQuestion` 최대 4개씩
연속 호출**로 나눠 띄운다 — 도구가 호출당 질문을 4개로 제한하고, 한 결정을 다른 결정의
질문에 묶으면 그 결정의 선택지가 사라지기 때문이다. 렌더 첫 줄(상태와 경고)은 글자 그대로 알린다. 질문은 아래 결과 글 펜스가 낸 글을 읽고 쓴다 — 질문마다 결정 하나를 묻고(경고 줄과 전문 파일의 경로는 글자 그대로), 함께 알릴 것 · 선택지 설명 · 줄일 때의 규칙 넷 · 기타 칸의 「전문」은 절차서 8단계대로 한다. 질문을 띄우기 직전마다 그 펜스를 돈다. 한 호출에 묶는 질문은 서로의 답에 기대지 않는 결정이다 — 다른 결정의 답에 따라 달라지는 결정은 다음 호출로 미룬다. 응답을 `decide`·`fix`·`ask` 서브커맨드로 반영한다. `approval_gate_open` 이면 승인
게이트다. 열린 것이 남아 있으면 두 단계다(**1단계는 라운드 게이트와 같은 형태라 같은 분할이
적용된다**). **상한 도달이면 열린 것이 0 이어도 항상 두 단계다** — 그때 1단계는 열린 것의 유무로
갈린다: **열린 것이 0 이면 1단계는 「추가 라운드 1회 열기」와 「진행 옵션으로」 두 갈래뿐인
질문 하나다.** **열린 것이 있으면 그 열린 항목들과 함께 「추가 라운드 1회 열기」가 별개 항목으로
렌더 순서 맨 끝에 서고, 같은 4개씩 분할에 함께 세어지며, 열지 말지 두 갈래뿐인 그
자신의 질문이다**(열린 항목을 마저 처리하는 것과는 독립적으로 고른다 — 다른 항목의 질문에
얹지 않는다). 추가 라운드를 열지 묻는 질문에서는 재리뷰 상한에 닿았다는 것도 알린다. 「추가 라운드 1회 열기」를 고르면
다음 라운드 1단계의 `begin-round` 에 `--extra-approval="$extra_approval" --extra-approval-source label|typed` 를 붙여 돈다 — 선택지를 골랐으면 `label`, 기타 칸에 썼으면 `typed`. 둘이 `extra_rounds` 에 함께 기록된다. 그 Bash 호출 앞에 아래 펜스를 붙이고, 자리에 고른 선택지 이름 또는 기타 칸에 쓴 말을 따옴표로 감싸지 않고 글자 그대로 넣는다. 말에 구분 줄(`DEVBREW_EXTRA_APPROVAL_EOF`)과 똑같은 줄이 있으면 여는 줄과 닫는 줄의 구분자를 말에 없는 다른 낱말로 함께 바꾼다.

<!-- extra-approval:begin -->
```bash
IFS= read -r -d '' extra_approval <<'DEVBREW_EXTRA_APPROVAL_EOF' || true
<고른 선택지 이름 또는 기타 칸에 쓴 말 그대로>
DEVBREW_EXTRA_APPROVAL_EOF
extra_approval="${extra_approval%$'\n'}"
```
<!-- extra-approval:end -->

질문을 띄우기 직전마다 — 첫 호출 앞과, 답을 반영한 뒤 다음 호출 앞에 — 아래 펜스를 돈다. 펜스 앞에 `spec_path` 의 경로 대입 줄과 `channel_lines` 대입을 붙여 같은 Bash 호출로 돌린다. `channel_lines` 에는 이 skill 의 다른 채널이 낸 경고 줄 전체를 글자 그대로 넣고, 없으면 빈 값으로 둔다. 펜스는 그 라운드의 게이트 전문 파일을 다시 쓰고(이 라운드의 지적 원문 구역은 그대로 둔다) 결과 글(`gate --render`)과 전문 파일의 경로(쓰지 못했으면 그 사유)를 낸다. 이 펜스는 8단계 게이트에서만 돈다 — 7단계가 끝나기 전에는 돌리지 않는다. `channel_lines` 대입은 따옴표 heredoc 꼴이다: `IFS= read -r -d '' channel_lines <<'DEVBREW_CHANNEL_EOF' || true` 다음 줄부터 경고 줄을 글자 그대로 넣고 `DEVBREW_CHANNEL_EOF` 한 줄로 닫은 뒤 `channel_lines="${channel_lines%$'\n'}"` 를 둔다. 경고 줄에 구분 줄과 똑같은 줄이 있으면 여는 줄과 닫는 줄의 구분자를 줄에 없는 다른 낱말로 함께 바꾼다.

<!-- gate-text:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
gf="$(python3 "$SD/scripts/docreview_state.py" gate-file --state-dir "$STATE_DIR" 2>&1)" || true
gf_path="$(printf '%s' "$gf" | python3 -I -X utf8 -c 'import json, sys
try:
    d = json.load(sys.stdin)
    print(d["path"] if d.get("ok") else "")
except Exception:
    print("")')"
if [ -n "$gf_path" ] && [ -n "${channel_lines:-}" ]; then
  printf '\n## 다른 채널의 경고\n%s\n' "$channel_lines" | python3 "$SD/scripts/nofollow_write.py" append --out "$gf_path" \
    || echo "[spec-distill] 다른 채널의 경고 줄을 전문 파일에 덧붙이지 못했다 — 질문에 싣는 경고 줄은 그대로다."
fi
python3 "$SD/scripts/docreview_state.py" gate --state-dir "$STATE_DIR" --render --gate-file-result "$gf"
```
<!-- gate-text:end -->

리뷰어가 대체안을 적지 않은 결정(렌더의 `(대체안 미작성)`)은 그렇다고 알리고, 같은 라운드에 그런 결정이 둘 이상이면 그 수도 알린다. 상한 · 정체로 열린 승인 게이트에서 열린 지적을 두고 진행하는 갈래는 열린 지적의 수를 알린다.

**「미검증」 라운드** — 라벨의 정본은 엔진 출력이다. 요약(`gate --state-dir "$STATE_DIR"`, `--render` 없이)의
`approval_label` 이 「미검증」이면 승인 게이트를 그 라벨로 연다(엔진이 `approval_gate_open` 을 참으로 내고, 사유는
`unverified` 가 말하며, 렌더 첫 줄이 그 공시를 맨 앞에 싣는다). **`finalize` 의 rc 가 0 이 아니면 값과 무관하게 이 라운드를 정상 게이트로 넘기지 않는다** —
그 라운드의 `fin.json` 은 비었거나 직전 라운드 것이라 판정에 쓰지 않고, 엔진이 「미검증」(`unverified: finalize_incomplete`)으로
낸 게이트를 띄운다. 어느 쪽이든 요약의 `round_reviewed` 가 거짓이다 — 그 라운드는 리뷰 완료가 아니다.
「미검증」이 아니어도 `round_reviewed` 가 거짓이면(`unreviewed_reason: unrouted` — 이번 라운드의 finalize 보고서가 없다)
라벨은 붙지 않지만 렌더 첫 줄이 그 사실을 공시하고 「다음:」 줄에 리뷰 완료가 아니라는 꼬리가 붙는다.

**다음 단계 질문이 받는 것 — 참고 목록 펜스보다 먼저.** 승인 게이트 2단계 질문(리더 세션이 돌린 리뷰면 아래 승인 질문 하나)에서 알릴 결과 글의 첫 줄과 전문 파일의 경로(쓰지 못했으면 그 사유)는 표지를 푸는 펜스(아래 참고 목록 펜스)보다 먼저 돈 결과 글 펜스의 마지막 출력에서 받는다. 그래서 승인 게이트에 닿으면 — 1단계가 있었으면 그 마지막 답을 반영한 뒤 — 참고 목록 펜스보다 먼저 위 결과 글 펜스를 한 번 더 돈다(경로 대입 줄과 `channel_lines` 대입도 같다). 그 한 번이 전문 파일의 「지금 게이트 글」 구역을 마지막 답까지 반영해 다시 쓴다. 질문으로 뜨는 행이 없어도 펜스는 결과 글과 전문 파일 줄을 낸다. 2단계 질문에서는 그 첫 줄과 다른 채널의 짧은 줄을 정본의 본문 규칙대로 알리고, 전문 파일의 경로는 결과 글 펜스가 낸 「전문:」 줄 그대로 알린다 — 참고 목록 펜스의 머리 줄 안에 있는 「전문: ### Deferred to plan」 같은 글이 아니다. 참고 목록 펜스 뒤에는 결과 글 펜스를 돌리지 않는다 — 표지가 풀려 rc 3 과 「원장 열기 펜스(ledger-open)를 먼저 다시 돌려라」가 나오는데, 그 안내를 따르면 표지를 다시 쥔 채 리뷰가 끝난다. 그때는 원장 열기를 다시 돌리지 않고 앞서 받은 첫 줄과 전문 파일의 경로를 쓴다. 원장 열기를 다시 도는 자리는 「수정 필요」 의 수정 · 다음 라운드 앞이다.

**참고(advisory) 목록 — 2단계 앞에서 한 번.** 승인 게이트 2단계(진행 옵션)를 띄우기 직전에 아래 펜스를 한 번 돌리고
출력을 보인다. 1단계가 있었으면 그것이 진행 쪽으로 닫힌 뒤다.
「추가 라운드 1회 열기」를 고른 흐름에서는 돌리지 않는다(다음 라운드 끝으로 미뤄진다). 펜스는 세 가지를 한다:

- advisory 항목을 설계문서의 `### Deferred to plan` 에 표 행으로 박제한다.
- 라운드별 계수 줄을 `## 결정 기록` 에 적는다.
- 목록을 낸다.

설계문서가 working-tree 에 없으면 셋 다 건너뛰고 그 사실을 한 줄로 낸다 — 아래 재확인이 `### 대상 부재` 로 간다.
박제 · 계수가 실패하면 공시한 뒤 목록만 다시 낸다(표시는 문서를 쓰지 않는다).

셋 다 멱등이라 「수정 필요」 로 고친 뒤 다시 와도 두 번 적지 않는다. 문서가 바뀌므로 진행 직전의 미커밋 확인이 그 변경을 알리고, 이어 가는 게이트의 승인이면 커밋 펜스가 커밋한다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여
같은 Bash 호출로 돌린다. 이 펜스가 이 리뷰의 마지막 원장 쓰기다 — 표지를 잡아(이미 잡았으면 그대로) 쓰고
끝에서 푼다. 「수정 필요」 면 수정 · `check-intent` · 다음 라운드의 어느 원장 쓰기보다 먼저 원장 열기(`ledger-open`)를 다시 돈다 — 표지를 다시 잡는다.

<!-- advice-display:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
lm_rc=0
if [ -n "${STATE_DIR:-}" ] && [ -d "$STATE_DIR" ] && [ -n "${harness_sid:-}" ]; then
  python3 "$SD/scripts/ledger_marker.py" acquire --dir "$STATE_DIR" --session "$harness_sid" >/dev/null || lm_rc=$?
fi
if [ -z "${STATE_DIR:-}" ] || [ ! -f "$STATE_DIR/docreview-state.md" ]; then
  echo "[spec-distill] 참고(advisory) 목록 없음 — 엔진 원장을 찾지 못했다(spec_path='${spec_path:-}' · STATE_DIR='${STATE_DIR:-}'). 2단계 게이트 앞 글에 싣는다."
elif [ "$lm_rc" -eq 3 ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — 이 원장의 표지가 다른 세션 것이다(rc ${lm_rc}). 박제 · 계수 · 표시를 하지 않는다."
elif [ "$lm_rc" -ne 0 ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — 표지를 확인하지 못했다(rc ${lm_rc}) — 원장 쓰기를 하지 않는다. 박제 · 계수 · 표시를 하지 않는다."
elif [ ! -f "$spec_path" ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — 설계문서가 없다(spec_path='${spec_path}'). 박제 · 계수 · 표시를 하지 않는다 — 아래 대상 부재 재확인으로 간다."
else
  g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
  adv_rc=0
  adv_out="$(python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --sink "$spec_path" --log-file "$spec_path" --render 2>&1)" || adv_rc=$?
  if [ "$adv_rc" -eq 0 ]; then
    printf '%s\n' "$adv_out"
  else
    printf '%s\n' "$adv_out" >&2
    echo "[spec-distill] 참고 목록 표시 · 박제 실패(rc $adv_rc) — 위 stderr 의 사유를 2단계 게이트 앞 글에 싣는다. 진행은 막지 않는다."
    printf '%s' "$adv_out" | grep -qE '"reason": "(profile_has_no_must_catch|advice_module_missing)"' || python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --render || echo "[spec-distill] 참고 목록 표시도 실패했다 — 목록 본문 없음을 2단계 게이트 앞 글에 싣는다."
  fi
fi
[ -z "${STATE_DIR:-}" ] || [ ! -d "$STATE_DIR" ] || [ -z "${harness_sid:-}" ] || python3 "$SD/scripts/ledger_marker.py" release --dir "$STATE_DIR" --session "$harness_sid"
```
<!-- advice-display:end -->

펜스 출력에 접는 줄(`… 외 K건`)이 있으면 2단계 게이트를 띄우기 전에 전부 볼지(「참고 전부 보기」) 접은 채로 둘지(「접은 채로 둔다」)
`AskUserQuestion` 으로 묻는다. 「접은 채로 둔다」면 접은 목록 그대로 2단계 게이트로 간다. 「참고 전부 보기」면 아래 펜스로 엔진 목록 전부를 요약 전문으로 보인다(박제된 표는 설계문서의
`### Deferred to plan` 에 이미 있다 — 이 펜스는 원장을 읽기만 하고, 앞 펜스가 표지를 풀었으므로 원장 폴더에 아무것도
쓰지 않는다 — 목록은 `advice-list` 가 읽기 전용으로 내고 `$(…)` 로 받는다). 앞 펜스와 같이 `spec_path` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌린다:

<!-- advice-all:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "${spec_path:-}" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
if [ -z "${STATE_DIR:-}" ] || [ ! -f "$STATE_DIR/docreview-state.md" ]; then
  echo "[spec-distill] 참고(advisory) 목록 없음 — 엔진 원장을 찾지 못했다(spec_path='${spec_path:-}' · STATE_DIR='${STATE_DIR:-}'). 게이트 앞 글에 싣는다."; exit 0
fi
adv_all="$(python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR")" \
  || { echo "[spec-distill] 참고 전부 보기 실패 — 엔진 원장을 읽지 못했다. 게이트 앞 글에 싣는다."; exit 0; }
printf '%s' "$adv_all" | python3 -I -X utf8 -c '
import json, sys
items = json.load(sys.stdin).get("items") or []
print("참고 전부 %d건" % len(items))
for it in items:
    print("- [%s] %s — %s" % (it.get("category"), it.get("anchor"), " ".join(str(it.get("summary") or "").split())))
'
```
<!-- advice-all:end -->

**번호 대조 경고 — 라운드 · 승인 게이트 모두.** `## 입력` 의 진입 펜스가 낸 번호 대조 줄은 그대로 다시 알리고, 진입 펜스가 낸 `질문 줄:` 뒤의 글을 질문에서 그대로 알리고, 번호 대조 줄 전체를 `channel_lines` 에 넣는다. `질문 줄:` 이 있으면(경고가 있으면) 「이상 없음」·「경고 없음」을 쓰지 않는다. 번호 대조 경고는 degrade 가 아니라 정답 출처 대조의 경고다 — 채널은 진입 펜스의 출력이다.

**기각한 번호 — 2단계 질문 앞(N18).** 2단계 질문 앞에서, 이 설계가 받지 않기로 한 번호(`## 번호 대조` 표의 「기각」 행)의 수와 목록을 아래 펜스 출력으로 알린다. 출력이 없으면(번호 대조 표가 없는 설계문서) 아무것도 알리지 않는다. 이 수는 경고로 알리지 않는다 — 경고가 아니라 사용자가 되돌릴 수 있는 결정이다. 되돌리는 길은 아래 `**기타 칸 — 기각 번호 되돌리기.**` 문단이다. 펜스 앞에 `spec_path` · `repo_root` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌린다.

<!-- rejected-numbers:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
python3 "$SD/scripts/spec_review_bundle.py" rejected --spec "${spec_path:-}" --root "${repo_root:-}" \
  || echo "[spec-distill] 이 설계가 받지 않기로 한 번호를 셀 수 없다 — 스크립트가 실패했다."
```
<!-- rejected-numbers:end -->

**로드맵 속 위치와 이웃 결정 — 2단계 질문 바로 앞.** 진입 펜스의 `PROCEED` 뒤 경로가 `-` 가 아니면 2단계 질문 앞에서 아래 펜스를 돌려 출력을 알린다. 출력이 없으면(brief · 로드맵 밖) 아무것도 알리지 않는다. 펜스 앞에 `bundle_path` · `repo_root` 의 경로 대입 줄을 붙인다. 출력에 `[spec-distill] 로드맵 속 위치를 보일 수 없다` 로 시작하는 줄이 있으면 그 줄을 `channel_lines` 에 넣고 그 뒤의 글을 질문에서 그대로 알린다 — 그때 「이상 없음」·「경고 없음」을 쓰지 않는다.

<!-- roadmap-position:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라 — 리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리)." >&2; exit 1; }
if [ -n "${bundle_path:-}" ] && [ "${bundle_path}" != "-" ]; then
  python3 "$SD/scripts/spec_review_bundle.py" neighbors --bundle "${bundle_path}" --root "${repo_root:-}" \
    || echo "[spec-distill] 로드맵 속 위치를 보일 수 없다 — 스크립트가 실패했다."
fi
```
<!-- roadmap-position:end -->

설계문서 머리에 `user_words` 칸이 있으면 승인 게이트를 띄우기 전에 `${CLAUDE_PLUGIN_ROOT}/references/user-words.md` 의 「다시 대조」 가운데 승인을 묻기 직전의 일을 먼저 한다. 그 대조로 설계가 바뀌면 묻지 않고 원장 열기(`ledger-open`)부터 다시 돌아 바뀐 곳을 리뷰한다.

승인 게이트를 띄우기 직전에 `$spec_path` 가 working-tree 에 있는지 다시 본다 — 없으면
`### 대상 부재` 대로 끝낸다(게이트 없음).

**로드맵 에픽이 아니면 — 리더로 넘길 수 있는 일인가.** 설계문서 frontmatter 에 `roadmap:` 줄이 없고 리더 세션 없이 부른 리뷰면 2단계 질문을 띄우기 전에 아래 펜스를 돌린다. 레포와 함께, 설계문서가 이 세션의 작업 트리에 있는지와 그 작업 트리가 지금 기본 브랜치 위인지도 본다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌린다.

<!-- leader-usable:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/single_roadmap.py" usable --spec "${spec_path:-}"
```
<!-- leader-usable:end -->

이유가 기본 브랜치인지 확인하지 못했다는 것이면 아래 `ask-default-branch` 펜스를 한 번 돌리고 `leader-usable` 펜스를 다시 돌려 새 판결을 따른다. 이 펜스는 원격에 물어 이 레포의 `origin/HEAD` 를 정한다. 그래도 확인하지 못했으면 되풀이하지 않고 새 이유로 아래 `NO` 로 간다 — 이 펜스가 실패했으면 그 출력도 이유와 함께 보인다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙인다.

<!-- ask-default-branch:begin -->
```bash
: "${spec_path:?설계문서의 절대경로를 대입한다}" && git -C "$(dirname -- "$spec_path")" remote set-head origin --auto
```
<!-- ask-default-branch:end -->

- `leader-usable: YES` — 2단계 질문은 정본의 「이어 가는 게이트 — 선택지 셋」 이다 — 「승인 — 이어서 리더, 로드맵 PR 머지까지」 · 「수정 필요」 · 「멈춤」. 뒤의 둘은 아래 문단과 같다. 승인이면 `### 미커밋 확인` 을 돈 뒤 같은 턴에 아래 파일을 Read 로 읽고 「바로 설계한 일」 로 「만들기」 부터 따른다 — 승인 줄과 설계문서 커밋도 그 파일의 차례대로 한다. 기타 칸의 「`/new` 후」 · 「여기서 계속」 도 미커밋 확인까지 같고, 그 뒤는 그 파일의 「기타 칸」 을 따른다. 아래에서 계획 작성으로 넘기는 글은 이 갈래에 쓰지 않는다. 따르지 않은 채 설명만 하고 끝내면 polite stop 이다.
- `leader-usable: NO <이유>` 거나 그 줄이 없으면 — 그 이유(줄이 없으면 받은 출력)를 게이트 앞 글에 보이고 아래 문단대로 묻는다. 다만 그 줄이 없고 출력이 펜스를 다시 돌리라고 하면(`spec_path` 를 대입하지 않은 종료 코드 2 · 플러그인 루트 미해석) 그 값을 고쳐 한 번 더 돌리고, 그래도 없을 때 이 갈래로 온다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/single-roadmap.md
```

**로드맵 에픽이 아니면 — 이어 가는 게이트(선택지 셋).** 설계문서 frontmatter 에 `roadmap:` 줄이 없고 리더 세션 없이 부른 리뷰이고 위 판결이 `YES` 가 아니면 2단계 질문은 정본의 「이어 가는 게이트 — 선택지 셋」 이다 — 「승인 — 이어서 계획 작성」 · 「수정 필요」 · 「멈춤」. 「수정 필요」 는 아래 「수정 필요」 의 후속 갈래 그대로이고, 「멈춤」 은 리뷰 상태를 보존하고 끝낸다. 승인이면 `### 미커밋 확인` 을 돈 뒤 아래 `### 커밋 — 이어 가는 게이트의 승인` 펜스를 돈다. 판결이 `spec-commit: CLEAN` 이나 `spec-commit: COMMITTED` 면 같은 턴에 Skill 도구로 `superpowers:writing-plans` 를 부른다 — 아래 다음 단계 줄의 지시를 따르되 `@<spec_path>` 는 이 세션에서 그 파일을 읽는 것으로 갈음하고, 부른 뒤 운반 문장의 지시를 따른다. 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없거나 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄 · 손으로 커밋할 설계문서 경로(커밋하지 못했을 때) · 위치를 보이고 턴을 끝낸다. 승인을 고르고 계획 작성을 부르지 않은 채 설명만 하고 끝내면 polite stop 이다. 기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면 미커밋 확인 · 커밋 펜스를 돈 뒤 `/new` 와 다음 단계 줄 두 줄을 따로 입력하라는 안내 · 위치와 함께 보이고 턴을 끝낸다(아래 정지 요건이 선다). 「여기서 계속」 은 승인으로 읽는다. 맥락 압축을 뜻하는 말을 적으면 불분명한 말로 보고 다시 묻는다.

**로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 리더.** 설계문서 frontmatter 에 `roadmap:` 줄이 있고 리더 세션 없이 부른 리뷰면 2단계 질문도 정본의 「이어 가는 게이트 — 선택지 셋」 이다(리더 세션이 돌린 로드맵 에픽은 아래 「리더 세션이 돌린 리뷰면 — 승인 질문 하나」) — 「승인 — 이어서 리더」 · 「수정 필요」 · 「멈춤」. 「수정 필요」 는 아래 「수정 필요」 의 후속 갈래 그대로이고(로드맵 에픽이라 갈래가 넷이다), 「멈춤」 은 리뷰 상태를 보존하고 끝낸다. 승인이면 `### 미커밋 확인` 을 돈 뒤 아래 `### 승인 줄 — 리더 없이 승인한 로드맵 에픽` 펜스로 설계문서 `## 지휘 기록` 에 승인 줄을 적고(판결이 무엇이든 잇는다 — 적지 못했으면 그 줄을 보인다), 아래 `### 커밋 — 이어 가는 게이트의 승인` 펜스를 돈다. 판결이 `spec-commit: CLEAN` 이나 `spec-commit: COMMITTED` 면 아래 writing-plans 줄을 보이며 그 줄은 계획 agent 의 입력이라 리더가 넘기고 리더 없이 이 세션에서 이어 갈 때만 친다는 것을 알린 뒤, 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<roadmap 절대경로>` 인자로 부른다(`<roadmap 절대경로>` 는 아래 「로드맵 에픽이면 — 둘째 줄은 리더 호출」 의 것). 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 리더를 부르지 않는다 — 리더는 git 에서 상태를 다시 계산하므로 커밋되지 않은 설계문서를 보지 못한다. 그때는 사유 · 리더 줄(`/spec-distill:epic-conductor <roadmap 절대경로>`) · 손으로 커밋할 설계문서 경로 · 위치를 보이고 턴을 끝낸다. 부르기 실패 — Skill 도구가 `spec-distill:epic-conductor` 를 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄(리더 줄) · 위치를 보이고 턴을 끝낸다. 승인을 고르고 리더를 부르지 않은 채 설명만 하고 끝내면 polite stop 이다. 기타 칸은 위 문단과 같다 — 「`/new` 후」 면 둘째 줄이 리더 줄이다. 그 갈래에서도 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 손으로 커밋할 설계문서 경로를 함께 보이고, 그 문서를 커밋한 뒤 두 줄을 입력하라고 알린다 — 리더는 커밋되지 않은 설계문서를 보지 못한다. 「`/new` 후」 갈래도 커밋 펜스 앞에 승인 줄 펜스를 돈다 — 리더는 그 줄로 spec 승인을 센다.

**「수정 필요」 의 후속 갈래와 로드맵 에픽.** 「수정 필요」 를 고르면 후속 질문 하나로 갈래를 묻는다 — 「지적대로 고치기」(revise per findings) · 「컨텍스트 쌓기 다시 열기」(`context-build` 재진입) · 「직접 편집」(사용자 직접 편집). 수정 · `check-intent` · 다음 라운드 전에 원장 열기(`ledger-open`)를 먼저 다시 돈다(끝맺음 펜스가 표지를 풀었다). 설계문서 frontmatter 에 `roadmap:` 줄이 있으면 그 문서는 로드맵 에픽이고, 갈래가 넷이다:

- 「이 에픽 다시 설계」 를 더한다 — 지적이 이 에픽의 묶음 안에서 끝날 때(다른 에픽의 범위 · 의존 · 경로 예약을 바꾸지 않을 때)의 길이다. 이 skill 을 여기서 끝내고, 같은 세션에서 같은 묶음(`--bundle` 값) · 지금 설계문서 · 이번 라운드의 지적을 입력으로 Skill superpowers:brainstorming 을 다시 시작한다. 설계문서는 같은 경로에 고쳐 쓰고 커밋한 뒤 그 경로 뒤에 `--bundle <묶음>` 을 붙여 이 skill 을 다시 부른다 — 새 경로에 쓰면 번호 대조가 같은 묶음의 설계문서 둘(「여러 spec」)로 경고한다. 묶음 · 로드맵은 고치지 않는다.
- 「컨텍스트 쌓기 다시 열기」 갈래의 라벨은 로드맵 에픽이면 「로드맵 다시 잡기」 다 — 컨텍스트 쌓기를 다시 열지 않고 같은 로드맵 위의 재분해 절차로 간다. 지적이 다른 에픽의 경계에 닿을 때(범위가 다른 에픽으로 옮겨 가거나 새 에픽이 필요할 때)의 길이다.

두 갈래 중 이번 지적에 맞는 쪽을 권한다 — 고르는 것은 사용자다. 재분해 절차는 아래 파일이다:

```
Read ${CLAUDE_PLUGIN_ROOT}/references/redecompose.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

**기타 칸 — 기각 번호 되돌리기.** 후속 질문의 기타 칸에 사용자가 위에서 알린 기각 번호(N18)를 적으면 그 번호를 「반영」으로 되돌린다 — 먼저 원장 열기를 다시 돈다(어느 편집보다 앞). 표 행을 고치기 전에 — 이 라운드 게이트에서 이 되돌림의 근거가 된 채택 결정이 있으면 `docreview_state.py declare-related --state-dir D --decision <D#> --anchors '<번호 대조 절 앵커>' '<내용을 더한 절 앵커>'` 로 이 되돌림이 고칠 절을 모두 결정에 묶는다(원장 쓰기 — 진입 skill 의 표지 확인 줄 다음에만, 같은 Bash 호출에서). 내용을 더한 절은 아래 「자리가 없으면 그 내용을 설계에 더한다」 의 절이다 — 더할 절이 없으면 번호 대조 절만 묶고, 새 절을 만들면 그 자리를 `insert-after:<그 앞 절 앵커>` 로 묶는다. `declare-related` 가 rc 0 이 아니면(묶지 못했다) 엔진이 낸 사유를 그대로 보이고, 채택한 결정이 없을 때와 같이 사용자에게 먼저 알린다. 채택한 결정이 없으면 고친 행과 내용을 더한 절은 다음 게이트에 「허가 없이 바뀜」 결정으로 다시 온다 — 그 사실을 사용자에게 먼저 알리고, 그 게이트에서 「고친 대로 둠」으로 닫는다. 그다음 `## 번호 대조` 표의 그 행을 「반영」 과 설계문서의 자리로 고치고(자리가 없으면 그 내용을 설계에 더한다), `## 결정 기록` 에 `- B<n> · 결정 · <YYYY-MM-DD> · 기각 되돌림 <번호> — 「<사용자가 적은 글 그대로>」` 한 줄을 남긴다(`B<n>` 은 그 문서 `## 결정 기록` 의 다음 B 번호). 이 줄은 손으로 쓰지 않고 아래 결정 줄 펜스로 쓴다 — 손으로 쓴 줄은 다음 라운드에 「허가 없이 바뀜」 질문으로 돌아온다. 그 뒤 「지적대로 고치기」 와 같은 길로 다음 라운드를 돈다. 로드맵 에픽이 아니어도 같다. 적은 번호가 기각 목록에 없으면 그 사실을 보이고 다시 묻는다. 기각 사유가 다른 에픽을 가리키는 번호는 되돌리면 그 에픽의 경계에 닿으니 재분해 신호로 보고, 바로 되돌리지 말고 「컨텍스트 쌓기 다시 열기」(재분해, 로드맵 에픽이면 「로드맵 다시 잡기」) 갈래를 권한다.

**결정 줄 펜스.** 사람이 내린 결정 한 줄(기각 되돌림 · 재결정 · 재분해)을 설계문서 `## 결정 기록` 끝에 엔진이 쓴다 — 엔진이 쓴 줄이라 다음 라운드의 얼림 검사를 지난다. 원장 열기 다음에 돈다. 펜스는 그 문서가 사는 레포의 원장으로 쓰고, 지금 작업 폴더가 다른 레포면 그 사실을 알린다(같은 레포의 다른 worktree 는 원장이 같아 알리지 않는다). 문서가 git 작업 트리 밖이면 지금 작업 폴더 레포의 원장에 쓴다 — 원장 열기와 같은 원장이고, 쓸 때마다 git 밖이라는 줄이 난다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙이고, 두 heredoc 자리에 글을 그대로 넣는다 — `<결정 줄>` 자리에는 줄(앞의 「- 」 와 끝의 「 — 「…」」 를 뺀 것), `<사용자가 적은 글 그대로>` 자리에는 사용자가 적은 글. 이 줄은 설계문서와 함께 커밋되므로, 넣기 전에 사용자가 적은 글에서 token · key · credential 로 보이는 값을 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다. 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾼다. 그 밖의 글자는 바꾸지 않는다. 줄도 말도 따옴표 안에 넣지 않는다(heredoc 이 글자 그대로 넘긴다). 넣는 글에 구분 줄(`DEVBREW_DECISION_LINE_EOF` · `DEVBREW_DECISION_QUOTE_EOF`)과 똑같은 줄이 있으면 그 자리의 여는 줄과 닫는 줄의 구분자를 글에 없는 다른 낱말로 함께 바꾼다. 엔진이 `- <줄> — 「<사용자 말>」` 한 줄을 쓴다. 결과는 셋이다.

- rc 2 — 넣은 글이 거부됐다. 줄은 이미 한 줄이어야 하고 엔진 줄 · 목록 · 제목 표지로 시작하지 못한다 — 사유가 줄이면(`line_*`) 줄을 고쳐 다시 돈다. 사유가 사용자 말이면(`quote_*`) 멈추고 사유를 사용자에게 보인다.
- rc 1 · rc 3 — 쓰지 않았다. 원장 자리를 찾지 못했거나(`spec_path` 가 절대 경로가 아니다 · 문서의 폴더로 들어가지 못했다 · 상태 루트를 얻지 못했다 · 원장 자리가 레포 밖이거나 링크를 지난다), 엔진이 거부했거나(`profile_decision_log_not_doc_section` · `log_file_not_ledger_doc` · `state_missing` · 손상된 원장 등), 표지 확인이 멈췄다(rc 3). 사유와 값을 보이고 멈춘다 — 결정 줄을 손으로 쓰지 않는다(손으로 쓴 줄은 열린 리뷰의 다음 라운드에 「허가 없이 바뀜」 질문으로 돌아온다).
- rc 0 — 엔진이 썼거나, 원장 자리는 찾았는데 이 문서의 리뷰 원장이 없다고 알렸다. 원장이 없을 때만 줄을 손으로 쓴다(다음 리뷰가 기준선으로 받는다).

<!-- decision-line:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
[ -n "${spec_path:-}" ] || { echo "[spec-distill] 결정 줄을 쓰지 않았다 — spec_path 가 비었다(「## 입력」의 경로 대입 줄로 이 펜스와 같은 Bash 호출에서 대입한다)." >&2; exit 1; }
case "$spec_path" in /*) ;; *) echo "[spec-distill] 결정 줄을 쓰지 않았다 — spec_path 가 절대 경로가 아니다(spec_path='${spec_path}'). 손으로 쓰지 말고 이 사유를 보고하라." >&2; exit 1 ;; esac
common_dir() { d="$(git rev-parse --git-common-dir 2>/dev/null)" && [ -n "$d" ] && (cd "$d" && pwd -P); }
here_top="$(git rev-parse --show-toplevel 2>/dev/null || true)"
here_common="$(common_dir || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "$spec_path" || true)"
cd "$(dirname "$spec_path")" || { echo "[spec-distill] 결정 줄을 쓰지 않았다 — 설계문서의 폴더로 들어가지 못했다(spec_path='${spec_path}'). 손으로 쓰지 말고 이 사유를 보고하라." >&2; exit 1; }
doc_top="$(git rev-parse --show-toplevel 2>/dev/null || true)"
[ -z "$doc_top" ] || [ "$(common_dir || true)" = "$here_common" ] || echo "[spec-distill] 결정 줄은 문서가 사는 레포(${doc_top})의 원장으로 쓴다 — 지금 작업 폴더의 레포(${here_top:-없음})와 다르다."
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
if [ -z "${STATE_DIR:-}" ]; then
  echo "[spec-distill] 결정 줄을 쓰지 않았다 — 원장 자리를 찾지 못했다(spec_path='${spec_path}' · ROOT='${ROOT:-}' — 원장 자리가 비었거나 레포 밖이거나 링크를 지난다, 위 사유). 손으로 쓰지 말고 이 사유를 보고하라." >&2; exit 1
fi
if [ ! -f "$STATE_DIR/docreview-state.md" ]; then
  echo "[spec-distill] 이 문서의 리뷰 원장이 없다(STATE_DIR='${STATE_DIR}') — 결정 줄을 엔진으로 쓰지 않았다. 결정 기록 끝에 손으로 쓴다(다음 리뷰가 기준선으로 받는다)."; exit 0
fi
LF="$(mktemp "${TMPDIR:-/tmp}/decision-line.XXXXXX")" || { echo "[spec-distill] 결정 줄 임시 파일을 만들지 못했다 — 결정 줄을 쓰지 않았다." >&2; exit 1; }
QF="$(mktemp "${TMPDIR:-/tmp}/decision-quote.XXXXXX")" || { rm -f -- "$LF"; echo "[spec-distill] 사용자 말 임시 파일을 만들지 못했다 — 결정 줄을 쓰지 않았다." >&2; exit 1; }
trap 'rm -f -- "$LF" "$QF"' EXIT
cat > "$LF" <<'DEVBREW_DECISION_LINE_EOF'
<결정 줄>
DEVBREW_DECISION_LINE_EOF
cat > "$QF" <<'DEVBREW_DECISION_QUOTE_EOF'
<사용자가 적은 글 그대로>
DEVBREW_DECISION_QUOTE_EOF
g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
python3 "$SD/scripts/docreview_state.py" log-decision --state-dir "$STATE_DIR" --log-file="$spec_path" --line="$(cat "$LF")" --quote="$(cat "$QF")"
```
<!-- decision-line:end -->

「지적대로 고치기」 · 「직접 편집」 갈래와, `roadmap:` 줄이 없는 문서의 세 갈래는 지금 그대로다.

**다음 단계 줄**

> `@<spec_path> 이 설계문서로 Skill superpowers:writing-plans 를 시작하라. confirmed 항목은 근거 있으면 보고 후 재결정 가능하고 임의 변경은 금지다. 계획을 쓴 뒤 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --plan <spec_path> 뒤에 계획 경로를 붙여 돌리고, 계획에 없는 AC 는 계획에 더한다. 계획 문서는 커밋되므로 계획에 홈 폴더부터 적은 전체 경로를 적지 않는다. 계획에 적는 명령 줄도 같고, 전체 경로는 셸에서 실제로 치는 명령에만 쓴다. 폴더 이름에 섞인 사용자 이름(전체 경로의 / 를 - 로 바꾼 꼴)도 적지 않고 자리표나 실행할 때 구하는 이름을 쓴다. 작업 트리 안의 파일은 레포 루트 기준 경로로 적는다. spec-distill 의 스크립트는 "$SD"/scripts/… 로 적고, SD 가 설치된 spec-distill 플러그인 폴더라는 것을 계획 앞머리에 한 번 적는다($SD 는 채울 자리표가 아니라 계획에 그대로 남는 글자다). 스위트 잠금 · 보고 폴더처럼 돌릴 때 정해지는 자리는 값 대신 이름으로 적는다(예: 보낸 글의 스위트 잠금 경로). 로드맵이 없는 일이면 공유 잠금이 없으니 잠금을 적지 않고, 전체 스위트는 잠금 없이 그대로 돌린다. 이름으로 적은 자리를 어디서 얻는지도 계획 앞머리에 적는다 — 리더가 보낸 글이 있으면 그 글에서 얻는다. 그 글이 없거나 거기에 없으면 이렇게 얻는다: 플러그인 폴더는 이 줄의 스크립트 경로에서 얻는다(새 세션이면 설정 폴더(CLAUDE_CONFIG_DIR, 없으면 ~/.claude)의 plugins/installed_plugins.json 에서 spec-distill 의 installPath 를 보고, 쓸 스크립트가 그 폴더에 있는지 확인한다). 잠금은 로드맵이 있을 때 python3 "$SD"/scripts/conductor_ledger.py suite-lock --roadmap 에 로드맵 경로를 붙여 돌린 첫 줄이고, 로드맵이 있는데 얻지 못하면 전체 스위트를 돌리지 않는다. 보고 폴더는 로드맵이 있으면 같은 스크립트의 resource-dir 에 --roadmap 로드맵 경로 · --kind report · --name 에픽 번호를 붙여 얻고, 없으면 실행하는 담당자가 git 이 추적하지 않는 자리로 정한다. 두 명령 모두 종료 코드 0 으로 끝났을 때만 첫 줄을 쓴다(실패하면 그 자리에 사유가 나온다). 버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. 근본 해결이 승인된 요청의 범위를 넘으면 고치지 않고 멈춰, 원인과 근본 해결안을 보이고 묻는다. 요청 안에서 계획만 바꾸면 되는 일은 계획을 바꾸는 지금의 절차로 간다. 구현을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다. 고른 실행 방식의 마지막 전체 리뷰에 이 설계문서 ## Acceptance Criteria 의 AC 목록을 싣고, 리뷰가 AC 마다 한 줄씩 AC1: 구현됨 — 근거 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 해 그 보고를 git 이 추적하지 않는 파일에 적는다. 그 리뷰가 설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻게 한다. 미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 ## 미룸 표(항목 · 이유 · 받는 곳)에 올리고, PR 을 만들기 전에 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --impl <spec_path> 뒤에 보고 파일 경로를 붙여 돌려 경고를 사용자에게 보인다. 받는 곳 칸에는 로드맵이 있으면 같은 로드맵의 에픽 번호나 GitHub 이슈 번호(#123 꼴)를 적고, 정하지 못했으면 없음으로 적는다(리더가 머지 준비 전에 사용자에게 묻는다). 번호는 사용자나 설계문서가 이미 정한 것만 적고, 짐작이면 없음으로 적는다. 로드맵이 없으면 GitHub 이슈 번호(#123 꼴)만 받는 곳으로 센다. superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다. 하위 agent 를 띄울 때마다 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/model_tier.py tier 뒤에 등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 --leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다). 기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 한 줄 알린다. 가벼운 등급은 사람이 명시한 일에만 쓴다. 등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. 모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.`

`<spec_path>` 는 세 자리 모두 `## 입력` 에서 바꾼 설계문서의 절대경로로 치환한 뒤 노출한다. 치환하지 않은 자리표가
남으면 노출하지 않는다 — 줄을 만들지 못한 사유와 설계문서의 경로(`<spec_path>` 값)를 알리고,
다음 단계 줄에서 `@` 토큰을 뗀 나머지 문장을 그대로 보인 뒤 멈춘다(정본 `## 다음 단계 명령` 규칙 5). 기타 칸 「`/new` 후」 는 첫 줄 `/new` 와 이 줄을
노출하고, 두 줄을 따로 입력하라는 안내와 git 작업 트리 루트의 절대경로를 함께 낸다(규칙 1 · 7). 이어 가는 게이트의 「승인」 은 이 줄의 지시를 같은 턴에 따르고, 부르지 못할 때 이 줄을 보인다.

**로드맵 에픽이면 — 둘째 줄은 리더 호출.** 설계문서 frontmatter 에 `roadmap:` 줄이 있으면 「승인 — 이어서 리더」 가 같은 턴에 따르고 기타 칸 「`/new` 후」 가 치게 하는 둘째 줄은 위 줄 대신 `/spec-distill:epic-conductor <roadmap 절대경로>` 다(`<roadmap 절대경로>` 는 `roadmap:` 값을 git 작업 트리 루트에 붙인 것) — 계획은 리더가 계획 agent 로 보낸다. 위 writing-plans 줄은 지우지 않고 그대로 보이며, 그 줄은 계획 agent 의 입력이라 리더가 넘기고 리더 없이 이 세션에서 이어 갈 때만 친다는 것을 알린다 — 리더가 그 줄을 계획 agent 에게 넘긴다. 노출하지 못하면 줄을 만들지 못한 사유와, `/spec-distill:epic-conductor` 를 인자 없이 부르면 로드맵을 찾는다는 것을 알린 뒤 멈춘다. 이 갈래는 리더 세션 없이 이 리뷰를 부른 경우다 — 리더 세션이 돌린 리뷰는 아래 문단이다. `roadmap:` 줄이 없으면 위 줄 그대로다.

**리더 세션이 돌린 리뷰면 — 승인 질문 하나.** 설계문서 frontmatter 에 `roadmap:` 줄이 있고 리더 세션(`/spec-distill:epic-conductor`, 또는 그 손 절차를 따르는 세션)이 이 리뷰를 돌렸으면, 2단계 질문은 위 「승인 — 이어서 리더」 의 이어 가는 게이트 대신 정본의 「리더 아래 — 승인 질문 하나」 셋이다 — 「승인 — 계획 담당자에게」 · 「수정 필요」 · 「멈춤」. 계획부터는 리더 세션이 보내는 계획 담당자(계획 agent)가 하므로 리더를 부르는 「이어서」 도, 다음 단계 줄을 보이는 기타 칸 「`/new` 후」 도 없다. 「수정 필요」 는 위 「수정 필요」 의 후속 갈래 그대로이고, 「멈춤」 은 상태를 보존하고 끝낸다. 같은 호출에 지휘 순환 걸음 3 의 병렬 질문이 둘째 질문으로 붙을 수 있다(지휘 절차 걸음 3). 승인이면 `### 미커밋 확인` → 승인 줄 기록(고른 선택지 원문)과 그 에픽 worktree 의 커밋 → 기계 상태 저장(위 writing-plans 줄을 계획 agent 의 입력 줄로 둔다)을 마친 뒤, 같은 턴에 리더 세션이 계획 agent 를 보낸다(지휘 절차의 걸음 3). 이 갈래는 명령 두 줄을 노출하지 않고 여기서 턴을 끝내지도 않는다 — 아래 정지 요건은 기타 칸 「`/new` 후」 의 것이다. 승인을 고르고 기록과 계획 agent 보내기 없이 설명만 하고 끝내면 polite stop 이다. team 형식 로드맵의 과제(설계 파일 옆에 INTENT.md 가 있는 과제 폴더)면 질문 글은 `conductor_ledger.py ask-head --human "spec 승인" --roadmap <로드맵> --job <과제>` 가 낸 머리로 시작하고, 승인 줄은 고른 글을 넘기지 않고 `conductor_ledger.py record --human "spec 승인" --roadmap <로드맵> --job <과제>` 가 쓴다 — 그 줄을 쓴 뒤 커밋한다. 레포 설정이 `human_gate: 끔` 이면 형식 정본(`team-files.md`) §10 의 「꺼진 대조」 글머리를 따라 적는다.

- **명령 노출 뒤 조기 진행 금지 — 「/new 후」 의 정지 요건** — 기타 칸 「/new 후」 로 두 줄을 노출한 자리에만 선다. 그 자리에서 **턴 종료(STOP)** 한다. 같은 턴에서 `writing-plans` 를
  호출하지 않는다(로드맵 에픽이면 리더도 — 명령 전 진입은 「/new 후」 를 무력화한다). 진입은 사용자가 두 줄을 실제로 입력한
  **다음 턴**에 사용자 트리거로만 일어나고, 사용자가 redirect 하면 미진입한다(P17).
- **polite stop 금지 (AP2)** — 기타 칸 「/new 후」 를 골랐는데 narrate 만 하고 `### 미커밋 확인` 과 두 줄 명령 노출을
  skip 하면 polite stop 이다. 「/new 후」 의 완료는 미커밋 확인 → (로드맵 에픽이면 승인 줄 펜스 →) 커밋 펜스 → 두 줄과 위치 노출 → 턴 종료다. 이어 가는 게이트의 「승인」 의 완료는 미커밋 확인 → (로드맵 에픽이면 승인 줄 펜스 →) 커밋 펜스 → 같은 턴에 `writing-plans`(로드맵 에픽이면 `spec-distill:epic-conductor`)를 부르는 것이다. 리더로 넘기는 일(위 판결이 `YES`)은 둘 다 미커밋 확인 뒤 `single-roadmap.md` 를 끝까지 따르는 것이 완료다.
  이 skill 을 종료하는 모든 경로는 이 게이트를 거치거나, 게이트를
  거치지 않는 예외 경로(`### 대상 부재` — `## 입력` 의 상태 리졸버·session id 출구는 그 하위 경우다 ·
  `## 진입 검사` 의 끔)면 명시적 advisory 단락을 동반한다 —
  게이트-less silent 종료는 금지다.
- **재결정 규약 (P23)** — `decide` 처분이 컨텍스트 쌓기가 이미 확정한 항목을 겨냥하면 조용히 덮어쓰지
  않는다. 설계문서 `## 결정 기록` 에 *원래 / 재결정 후보 / 근거* 한 줄을 결정 줄 펜스로 적어(사용자 말은 그
  결정을 고른 답) 다음 라운드로 들고 가고,
  확정이 실제로 뒤집히는 자리는 이 승인 게이트 하나다 — 사용자가 판정한다. 하류의 반증은 보고의
  근거이지 임의 변경의 근거가 아니다. 정본은 `proceed-gate.md` 의 「재결정 규약」 절.

### codex 창 닫기

승인 게이트의 답을 받으면 어느 답이든 그 답의 절차보다 먼저 돈다. 다만 「추가 라운드 1회 열기」 면 다음 라운드의 띄우기가 닫는다. 라운드 게이트에서 멈출 때도 `--now` 없이 돈다. 리뷰가 게이트에
닿지 못하고 멈추면 `close` 에 `--now` 를 붙여 돈다. 이 펜스나 다음 라운드의 띄우기가 알린, 재비판 뒤에 나온 답에 지적이 있으면 재비판을 거치지 않았다고 밝혀 따로 보인다.

<!-- codex-close:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
harness_sid="${harness_sid:-$(python3 "$SD/scripts/state_path.py" session-id || true)}"
DOC_DIR="$(dirname "${spec_path:-}")"
while [ ! -d "$DOC_DIR" ]; do DOC_DIR="$(dirname "$DOC_DIR")"; done   # 문서의 폴더가 지워졌으면 남아 있는 위 폴더의 레포에서 찾는다
ROOT="${ROOT:-$(spec_path="$DOC_DIR/x"; python3 "$SD/scripts/state_path.py" state-root-for "$spec_path" || true)}"
STATE_DIR="${STATE_DIR:-$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "${spec_path:-}" || true)}"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$STATE_DIR" ] || { echo "[spec-distill] codex 의 실행 폴더를 찾지 못했다 — spec_path='${spec_path:-}'" >&2; exit 1; }
[ -d "$(dirname "$spec_path")" ] || [ -d "$STATE_DIR/codex" ] || { echo "[spec-distill] 문서의 폴더가 지워졌고 codex 의 실행 폴더도 찾지 못했다 — 이 리뷰의 창(codex-review-…)이 남아 있을 수 있다. 문서가 살던 레포에서 다시 돌린다" >&2; exit 1; }
TOP="$(git -C "$DOC_DIR" rev-parse --show-toplevel 2>/dev/null)" || TOP="$DOC_DIR"
( cd "$TOP" && python3 -I -X utf8 "$SD/scripts/codex_review.py" close --run-dir "$STATE_DIR/codex" --session "$harness_sid" ) || echo "codex rc=$?"
```
<!-- codex-close:end -->

### 미커밋 확인 — 진행 직전

사용자가 진행을 고르면 다음 단계로 가기 전에 이 펜스를 돌리고, 나온 `[spec-distill]` 줄을 그대로
보인다. 이어 가는 게이트의 「승인」 이나 기타 칸 「`/new` 후」 면 이 펜스 다음에(로드맵 에픽이면 아래 승인 줄 펜스를 거쳐) 아래 커밋 펜스를 돈다. 리더로 넘기는 일은 `single-roadmap.md` 의 차례로 커밋한다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여
같은 Bash 호출로 돌린다 — 호출마다 새 셸이라 앞 대입이 오지 않는다.

<!-- uncommitted-check:begin -->
```bash
if [ -z "${spec_path:-}" ]; then
  echo "[spec-distill] 미커밋 확인 입력 부재 — spec_path 가 비었다(Bash 호출마다 새 셸이다 — 호출 인자를 「## 입력」의 경로 대입 줄로 이 펜스 앞에 다시 대입하라)."
elif [ ! -e "$spec_path" ]; then
  echo "[spec-distill] 미커밋 확인 대상 부재 — '$spec_path' 가 없다(cwd=$(pwd)). 커밋 여부를 확인하지 못했다."
else
  spec_dir="$(dirname -- "$spec_path")"
  spec_base="$(basename -- "$spec_path")"
  born_out="$(git -C "$spec_dir" status --porcelain --ignored --untracked-files=all -- "$spec_base" 2>/dev/null)"; born_rc=$?
  if [ "$born_rc" -ne 0 ]; then
    echo "[spec-distill] 커밋 여부를 확인하지 못했다(git rc=$born_rc) — '$spec_path' 가 git 작업 트리 밖이거나 git 이 실패했다. 다음 단계 전에 문서가 커밋됐는지 직접 확인하라."
  elif [ -n "$born_out" ]; then
    echo "[spec-distill] 커밋되지 않은 변경(또는 미추적·ignore 된 문서)이 있다: $spec_path — 다음 단계 전에 커밋하라."
  fi
fi
```
<!-- uncommitted-check:end -->

### 승인 줄 — 리더 없이 승인한 로드맵 에픽

「로드맵 에픽이면 — 이어 가는 게이트」 에서 승인으로 읽는 답(「승인 — 이어서 리더」 · 기타 칸 「여기서 계속」 · 기타 칸 「`/new` 후」)이면 미커밋 확인 다음, 아래 커밋 펜스 앞에 이 펜스를 돈다 — 리더는 설계문서 `## 지휘 기록` 의 승인 줄로 spec 승인을 세므로, 이 줄이 없으면 이어 부른 리더가 승인을 다시 묻는다. 펜스 앞에 `spec_path` · `approval_choice` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다. 판결이 무엇이든 이어서 커밋 펜스를 돈다. 리더로 넘기는 일(`leader-usable: YES`)은 `single-roadmap.md` 의 「바로 설계한 일」 4 가 `roadmap:` 줄을 더한 뒤 이 펜스를 부른다.

<!-- roadmap-approval:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
again="리더가 이 에픽의 spec 승인을 다시 물을 수 있다"
case "${spec_path:-}" in "") echo "[spec-distill] 승인 줄을 적지 않았다 — spec_path 가 비었다. ${again}"; echo "approval-line: SKIPPED 입력 없음"; exit 0 ;; esac
[ -n "${approval_choice+set}" ] || { echo "[spec-distill] 승인 줄을 적지 못했다 — approval_choice 를 대입하지 않았다(경로 대입 줄). ${again}"; echo "approval-line: FAILED 입력 없음"; exit 0; }
case "${approval_choice:-}" in "") echo "[spec-distill] 승인 줄을 적지 않았다 — approval_choice 가 비었다(여러 줄인 기타 칸 글은 비워 넘긴다). ${again}"; echo "approval-line: SKIPPED 고른 글 없음"; exit 0 ;; esac
top="$(git -C "$(dirname -- "${spec_path}")" rev-parse --show-toplevel)" || top=""
[ -n "$top" ] || { echo "[spec-distill] 승인 줄을 적지 않았다 — 설계문서의 git 저장소를 찾지 못했다(위 사유). ${again}"; echo "approval-line: SKIPPED git 저장소 확인 실패"; exit 0; }
inside() {   # 커밋 펜스와 같은 경로 판정 — rc 2 만 「작업 트리 밖 · 링크」 다. 적기 직전에 한 번 더 부른다
  p_rc=0; python3 "$SD/scripts/state_path.py" path-inside --root "$top" "${spec_path}" || p_rc=$?
  [ "$p_rc" -ne 0 ] || return 0
  if [ "$p_rc" -eq 2 ]; then echo "[spec-distill] 승인 줄을 적지 않았다 — 설계문서가 작업 트리 밖이거나 링크를 거친다(위 사유) — 아래 커밋 펜스도 같은 판정으로 이 문서를 커밋하지 않는다. ${again}"; echo "approval-line: SKIPPED 작업 트리 밖"
  else echo "[spec-distill] 승인 줄을 적지 않았다 — 설계문서 경로를 판정하지 못했다(rc ${p_rc} · 위 사유). ${again}"; echo "approval-line: SKIPPED 경로 판정 실패 rc ${p_rc}"; fi
  exit 0
}
inside
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || def=""
b_rc=0; cur="$(git -C "$top" branch --show-current)" || b_rc=$?
[ -n "$def" ] || { echo "[spec-distill] 승인 줄을 적지 않았다 — 기본 브랜치를 판정하지 못했다(위 사유) — 커밋 여부는 아래 커밋 펜스의 판결로 본다. ${again}"; echo "approval-line: SKIPPED 기본 브랜치 판정 실패"; exit 0; }
git check-ref-format --branch "$def" >/dev/null 2>&1 || { echo "[spec-distill] 승인 줄을 적지 않았다 — 기본 브랜치 판별 결과가 브랜치 이름 한 줄이 아니다(받은 글: ${def}) — 커밋 여부는 아래 커밋 펜스의 판결로 본다. ${again}"; echo "approval-line: SKIPPED 기본 브랜치 판정 실패"; exit 0; }
[ "$b_rc" -eq 0 ] || { echo "[spec-distill] 승인 줄을 적지 않았다 — 현재 브랜치를 읽지 못했다(git rc ${b_rc} · 위 사유). ${again}"; echo "approval-line: SKIPPED 브랜치 확인 실패"; exit 0; }
[ -n "$cur" ] || { echo "[spec-distill] 승인 줄을 적지 않았다 — 지금 브랜치 위가 아니다 — 아래 커밋 펜스도 detached HEAD 에서는 이 문서를 커밋하지 않는다. ${again}"; echo "approval-line: SKIPPED detached HEAD"; exit 0; }
[ "$cur" != "$def" ] || { echo "[spec-distill] 승인 줄을 적지 않았다 — 지금 기본 브랜치(${def})에 있다 — 아래 커밋 펜스도 기본 브랜치에서는 이 문서를 커밋하지 않는다. ${again}"; echo "approval-line: SKIPPED 기본 브랜치"; exit 0; }
t_rc=0
t_out="$(python3 -I -X utf8 -c 'import sys
sys.path.insert(0, sys.argv[1])
import conductor_ledger as c
try:
    print("team" if c.team_intent(sys.argv[2], sys.argv[3]) else "classic")
except c.Fail as e:
    print(e, file=sys.stderr)
    sys.exit(e.rc)' "$SD/scripts" "$top" "${spec_path}")" || t_rc=$?
if [ "$t_rc" -ne 0 ]; then echo "[spec-distill] 승인 줄을 적지 못했다 — team 형식인지 판별하지 못했다(rc ${t_rc} · 위 사유) — ${again}"; echo "approval-line: FAILED rc ${t_rc}"; exit 0; fi
case "$t_out" in
  classic) ;;
  team) echo "[spec-distill] 승인 줄을 적지 않았다 — 설계문서가 layout: team 로드맵의 과제 폴더 안이다(사람 줄은 리더가 질문 창으로 받는다). ${again}"; echo "approval-line: SKIPPED team"; exit 0 ;;
  *) echo "[spec-distill] 승인 줄을 적지 못했다 — team 형식 판별 결과를 읽지 못했다(받은 글: ${t_out}) — ${again}"; echo "approval-line: FAILED 판별 결과 읽기 불가"; exit 0 ;;
esac
inside
d="$(date +%F)"; a_rc=0
a_out="$(python3 "$SD/scripts/conductor_ledger.py" --root "$top" record --spec="${spec_path}" --approval --date="$d" --choice="${approval_choice}" 2>&1)" || a_rc=$?
if [ "$a_rc" -ne 0 ]; then echo "[spec-distill] 승인 줄을 적지 못했다(rc ${a_rc}): ${a_out} — ${again}"; echo "approval-line: FAILED rc ${a_rc}"; exit 0; fi
r_out="$(python3 -I -X utf8 -c 'import sys
sys.path.insert(0, sys.argv[1])
import roadmap_model as m
with open(sys.argv[2], encoding="utf-8") as f:
    print(m.approval_date(f.read()) or "-")' "$SD/scripts" "${spec_path}")" || r_out="읽기 실패(위 사유)"
if [ "$r_out" != "$d" ]; then
  echo "[spec-distill] 승인 줄을 적었지만 리더가 읽는 함수(roadmap_model.approval_date)로 다시 읽으니 오늘 날짜(${d})가 아니다(읽은 값: ${r_out}) — 적은 줄은 설계문서에 남았다. ${again}"; echo "approval-line: FAILED 읽히지 않음"
else
  echo "[spec-distill] 설계문서 「## 지휘 기록」 에 승인 줄을 적었다 — 커밋됐는지는 아래 커밋 펜스의 판결로 본다"; echo "approval-line: WRITTEN"
fi
```
<!-- roadmap-approval:end -->

### 커밋 — 이어 가는 게이트의 승인

git 이 추적하는 설계문서 하나만 경로를 정해 커밋한다 — 이미 stage 된 다른 파일을 끌어들이지 않고 새 파일을 올리지 않는다. 펜스 앞에 `spec_path` 의 경로 대입 줄을 붙여 같은 Bash 호출로 돌리고 나온 `[spec-distill]` 줄을 그대로 보인다.

<!-- spec-commit:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
case "${spec_path:-}" in "") echo "[spec-distill] 커밋하지 않았다 — spec_path 가 비었다(「## 입력」의 경로 대입 줄로 이 펜스와 같은 Bash 호출에서 대입한다). 직접 커밋하라: (경로 없음)"; echo "spec-commit: REFUSED 입력 없음"; exit 0 ;; esac
[ -f "$spec_path" ] || { echo "[spec-distill] 커밋하지 않았다 — 설계문서가 없다. 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 파일 없음"; exit 0; }
top="$(git -C "$(dirname -- "$spec_path")" rev-parse --show-toplevel 2>/dev/null)" || top=""
[ -n "$top" ] || { echo "[spec-distill] 커밋하지 않았다 — git 저장소가 아니다. 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED git 저장소가 아니다"; exit 0; }
python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$spec_path" || { echo "[spec-distill] 커밋하지 않았다 — 설계문서가 작업 트리 밖이거나 링크를 거친다(위 사유). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 작업 트리 밖"; exit 0; }
l_rc=0; l_err="$(git -C "$top" ls-files --error-unmatch -- "$spec_path" 2>&1 >/dev/null)" || l_rc=$?
[ "$l_rc" -ne 1 ] || { echo "[spec-distill] 커밋하지 않았다 — git 이 추적하지 않는 문서다(이 펜스는 새 파일을 올리지 않는다). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 추적하지 않는 문서"; exit 0; }
[ "$l_rc" -eq 0 ] || { echo "[spec-distill] 커밋하지 않았다 — 추적 여부를 확인하지 못했다(git rc ${l_rc}: ${l_err}). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 상태 확인 실패 rc ${l_rc}"; exit 0; }
s_rc=0; s_out="$(git -C "$top" status --porcelain --ignored --untracked-files=all -- "$spec_path")" || s_rc=$?
[ "$s_rc" -eq 0 ] || { echo "[spec-distill] 커밋하지 않았다 — 커밋 여부를 확인하지 못했다(git rc ${s_rc}, 위 사유). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 상태 확인 실패 rc ${s_rc}"; exit 0; }
[ -n "$s_out" ] || { echo "spec-commit: CLEAN"; exit 0; }
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "[spec-distill] 커밋하지 않았다 — 기본 브랜치를 판정하지 못했다(위 사유). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 기본 브랜치 판정 실패"; exit 0; }
cur="$(git -C "$top" branch --show-current 2>/dev/null)" || cur=""
[ -n "$cur" ] || { echo "[spec-distill] 커밋하지 않았다 — 지금 브랜치 위가 아니다(detached HEAD). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED detached HEAD"; exit 0; }
[ "$cur" != "$def" ] || { echo "[spec-distill] 커밋하지 않았다 — 지금 기본 브랜치(${def})에 있다. 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 기본 브랜치"; exit 0; }
stem="$(basename -- "$spec_path")"; stem="${stem%.md}"
c_rc=0
git -C "$top" commit -q --only -m "docs(spec): ${stem} 리뷰 결과" -- "$spec_path" || c_rc=$?
if [ "$c_rc" -ne 0 ]; then
  echo "[spec-distill] 커밋하지 않았다 — 커밋이 실패했다(rc ${c_rc}). 직접 커밋하라: ${spec_path}"; echo "spec-commit: REFUSED 커밋 실패 rc ${c_rc}"
else
  h="$(git -C "$top" rev-parse --short HEAD)"
  echo "[spec-distill] 설계문서를 커밋했다 — ${h} (${cur})"; echo "spec-commit: COMMITTED ${h}"
fi
```
<!-- spec-commit:end -->

## degrade 채널

이 skill 의 degrade 채널은 엔진의 것이고 별도 원장을 만들지 않는다. 이름은 셋이다:

- `fin.json` 의 `advisory[]` — codex 부재 · critic 층 2 부재 · recritic 부재 · 처분 회계의 degrade
  사유가 전부 이 한 채널로 온다. 사람에게는 아래 렌더 첫 줄이 이 원문을 싣는다.
- `fin.json` 의 `blocks` — 막는지를 참/거짓 하나로 말한다. critic 사망(주 판정자) · 항목 소실 · 셀 수 없음일
  때만 참이고, 무엇이 막는지는 위 `advisory[]` 에 함께 실린다.
- `docreview_state.py gate --render` 의 **첫 줄** — 그 라운드의 상태와 경고다. 라운드 번호 · 남은 항목 수와
  함께, 경고가 있으면 그 수와 `advisory[]` 의 사실을 전부 싣는다. 남은 것은 있고 경고가 없으면
  「경고 없음」, 남은 것도 경고도 없으면 「이상 없음」이 온다. 이번 라운드가 「미검증」이면(요약의 `unverified` — critic
  사망 · `finalize` 실패, `fin.json` 이 없는 라운드 포함) 그 공시가, 「미검증」은 아니지만 리뷰 완료가 아닌 라운드(요약의
  `round_reviewed` 거짓 · `unreviewed_reason: unrouted`)면 판정 기록 부재 공시가 오고 「이상 없음」·「경고 없음」은
  나올 수 없다. 재리뷰 횟수와 상한 도달·stagnation 은 첫 줄이 아니라 그다음 줄에 있다.
  `advisory[]` 원문은 하나하나가 이 첫 줄의 경고 줄 중 하나에 대응한다 — 같은 사실을 두 출처가 말한 원문은 한 줄로
  합치므로 `경고 N개` 의 N 은 원문 수가 아니라 사실 수다. 이 첫 줄을 글자 그대로 알리고
  `advisory[]` 원문을 다시 늘어놓지 않는다. `--bundle` 로 불렀으면 진입 펜스의 `질문 줄:` 뒤의 글을 질문에서 그대로 알리고 번호 대조 줄 전체를 `channel_lines` 에 넣는다(`## 게이트` 의 번호 대조 경고 문단). 질문에서는 렌더 첫 줄과 다른 채널의 짧은 줄을 알린다 — 개수를 더하지 않는다.

게이트를 띄우기 **직전에** 이 셋을 읽어 하나도 빠뜨리지 않고 알리고, 승인 게이트 질문의
본문은 정본(`proceed-gate.md`)의 본문 규칙대로 싣는다. 셋 다 비었을 때만, 남은 항목도 없으면 「이상 없음」, 있으면 「경고 없음」이다
— 그 문구는 **채널을 실제로 읽었다는 주장**이므로, 읽지 않은 채 쓰지 않는다. 번호 대조 경고가 있으면 셋이 비었어도 「이상 없음」·「경고 없음」은 쓰지 않는다. 「로드맵 속 위치를 보일 수 없다」 줄이 있어도 같다.

# 진입 — 워크트리 질문

기본 브랜치나 detached HEAD 위에서 컨텍스트 쌓기를 시작하면, 상태 파일을 만들기 **직전**에 워크트리를 한 번 묻는다. 끝의 「확정하고 이어서」 는 brief 가 커밋되지 않으면 다음 단계를 부르지 않는다(`finishing.md` B-3) — 그 전에 브랜치 위로 옮길 기회를 여기서 준다.

## 언제

| 진입 판결 | 이 파일을 따르는 때 |
|---|---|
| `NEW-SEED` · 기록으로 부르지 않은 `ASK` 의 「새로 시작」 | 첫 라운드 전, 상태 파일을 만들기 전 |
| 기록을 경로로 받지 않은 `NEW` | 첫 라운드에서 주제를 정한 직후, 상태 파일을 만들기 전 |
| `RESUME` · `LEGACY` | 따르지 않는다 — 상태 파일이 이미 그 자리에 있다 |
| `NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 기록을 경로로 받은 `NEW` | 따르지 않는다 — 의도 맞추기 기록으로 시작했고, 의도 맞추기가 이미 워크트리를 물었다 |

`EnterWorktree` 도구가 없어도 아래 판정 펜스는 돈다 — 판결이 `ASK` 인데 도구가 없으면 질문을 띄우지 않고 맨 아래 「현재 디렉토리에서 · 도구 없음」 으로 간다. `SKIP` 이면 도구와 상관없이 그대로 진행한다.

## 판정 펜스

`SEED_ABS` 자리표를 seed 절대경로(진입 단계 2 에서 Read 한 경로)로 바꿔 돌린다. seed 로 시작하지 않았으면 빈 값으로 둔다. 마지막 줄이 판결이다.

- `worktree-ask: ASK` — 아래 질문을 띄운다.
- `worktree-ask: SKIP <사유>` — 묻지 않고 진행한다. 사유가 「기본 브랜치를 판정하지 못했다」 나 「작업 트리를 확인하지 못했다」 일 때만 그 줄(과 위 사유 줄)을 보인다. 끝의 커밋 펜스가 같은 판정으로 다시 거절하므로 main 커밋은 생기지 않는다.

<!-- context-worktree-check:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
SEED_ABS='<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>'
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
if [ -z "$top" ]; then
  why="$(LC_ALL=C git rev-parse --show-toplevel 2>&1 >/dev/null | tr '\n' ' ')" || why=""
  case "$why" in
    *"not a git repository (or any "*) echo "worktree-ask: SKIP git 저장소가 아니다" ;;
    *) echo "worktree-ask: SKIP 작업 트리를 확인하지 못했다 — ${why:-git 이 말을 내지 않았다}" ;;
  esac
  exit 0
fi
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)"; exit 0; }
cur="$(git -C "$top" branch --show-current 2>/dev/null)" || cur=""
[ -z "$cur" ] || [ "$cur" = "$def" ] || { echo "worktree-ask: SKIP 이미 브랜치 ${cur} 위다"; exit 0; }
case "$SEED_ABS" in ""|"<seed "*) ;; *)
  rv="$(python3 "$SD/scripts/raw_source.py" locate --seed "$SEED_ABS" --absolute 2>/dev/null)" || rv=""
  case "$rv" in "raw-source: FOUND "*)
    a="${rv#raw-source: FOUND }"
    if awk '{sub(/\r$/, "")} /^## /{f=($0 == "## 5. degrade")} f{sub(/^[-* \t]+/, ""); sub(/[* \t.]+$/, ""); print}' "$a" | grep -qxF -e '워크트리 없음 — 거절' -e '«워크트리 없음 — 거절»'; then echo "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다"; exit 0; fi ;;
  esac ;;
esac
echo "worktree-ask: ASK"
```
<!-- context-worktree-check:end -->

의도 맞추기에서 워크트리를 거절한 기록(그 audit 의 제목 줄이 정확히 `## 5. degrade` 인 절에 «워크트리 없음 — 거절» 만 적힌 줄 — 줄머리의 목록 표지 · 앞뒤의 `*` · 끝 마침표는 보지 않는다)이 있으면 질문을 띄우지 않는다 — 사용자는 의도 맞추기에서 이미 한 번 골랐다. «EnterWorktree 부재» 는 거절이 아니므로 묻는다.

## 질문

판결이 `ASK` 면 질문 전에 두 펜스를 돈다. 브랜치 접두 — `BR_TOPIC` 자리표를 주제(`<kebab-topic>`)로 바꿔 돌린다. 멈추면 그 사유를 보이고 멈춘다(사유를 고친 뒤 다시 돈다):

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
BP="$(python3 "$SD/scripts/repo_defaults.py" get branch_prefix)" || BP=""
[ -n "$BP" ] || { echo "[spec-distill] 브랜치 접두를 정하지 못했다 — 위 줄의 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
BR_TOPIC='<kebab-topic>'
case "$BR_TOPIC" in ""|"<"*) echo "[spec-distill] BR_TOPIC 이 비었거나 자리표 그대로다 — 주제로 바꿔 다시 돌린다" >&2; exit 1 ;; esac
bp_ok=1
case "${BP}${BR_TOPIC}" in *"'"*) bp_ok=0 ;; esac
git check-ref-format --branch "${BP}${BR_TOPIC}" >/dev/null 2>&1 || bp_ok=0
[ "$bp_ok" -eq 1 ] || { echo "[spec-distill] 브랜치 이름 「${BP}${BR_TOPIC}」 은 쓸 수 없다(작은따옴표가 들었거나 git 이 받지 않는 이름) — 레포 설정의 branch_prefix 나 주제를 고친 뒤 다시 돌린다" >&2; exit 1; }
echo "$BP"
```

새 워크트리의 기본 base(`worktree.baseRef=fresh` — origin 의 기본 브랜치)에 없는 로컬 커밋 수 — 못 재면 0 이 아니라 「확인 못함」 이다:

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
def=""
[ -z "$top" ] || def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --root "$top")" || def=""
base=""
[ -z "$def" ] || base="refs/remotes/origin/${def}"
local_only_n=""
[ -z "$base" ] || local_only_n="$(git rev-list --count "$base"..HEAD 2>/dev/null)"
case "$local_only_n" in
  ""|*[!0-9]*) LOCAL_ONLY_NOTE="확인 못함 — origin 기본 브랜치를 못 찾았거나 git rev-list 실패(사유 불명). 원격 origin 을 연결하고 git remote set-head origin --auto 로 기본 브랜치를 정한다" ;;
  0) LOCAL_ONLY_NOTE="${base#refs/remotes/} 에 없는 커밋 0개" ;;
  *) LOCAL_ONLY_NOTE="${base#refs/remotes/} 에 없는 커밋 ${local_only_n}개 — 워크트리 기본 base 엔 안 들어온다" ;;
esac
echo "$LOCAL_ONLY_NOTE"
```

그다음 `AskUserQuestion` 하나를 띄워 하나를 고르게 한다(`<접두>` 는 위 펜스가 낸 값, `<kebab-topic>` 은 진입 판결의 주제 — `NEW` 면 첫 라운드에서 정한 주제). 정하는 것은 `<접두><kebab-topic>` 워크트리를 만들고 거기서 시작할지다. 지금 기본 브랜치(또는 detached HEAD) 위라는 것, 리더로 넘기면 새 워크트리의 브랜치에는 컨텍스트 쌓기와 로드맵까지만 싣고 설계부터는 에픽 브랜치에서 한다는 것, 위 펜스가 낸 `${LOCAL_ONLY_NOTE}` 줄 그대로, 거절하면 현재 디렉토리에서 진행하고 끝에서 brief 를 커밋하지 못해 다음 단계를 부르지 않는다는 것을 질문과 함께 알린다. 갈래는 둘이다 — 「만들고 시작」 · 「현재 디렉토리에서」. 뒤에 할 일은 아래 같은 이름의 절에 있다.

## 「만들고 시작」

순서 고정. 1–3 은 단순 명령 하나다(격리 세션의 git 가드가 복합 명령을 막는다). 지금 checkout 의 브랜치는 바꾸지 않는다 — 같은 checkout 을 쓰는 다른 세션의 HEAD 가 함께 바뀐다. 1 이나 2 가 실패하면 다음으로 가지 않고 사유를 보이고 멈춘다 — 1 이 실패한 채 2 를 돌리면 지금 checkout 의 브랜치 이름이 바뀐다.

1. `EnterWorktree(name=<kebab-topic>)` — 만들어지는 브랜치에는 `worktree-` 접두가 붙는다.
2. `git branch -m '<접두><kebab-topic>'` — 이름을 따옴표로 묶어 한 인자로 넘긴다(접두에 공백이 섞여도 다른 브랜치의 이름을 바꾸지 않는다).
3. `python3 "${CLAUDE_PLUGIN_ROOT}"/scripts/workspace.py own --worktree . --purpose context-build` — 실패해도 진행한다.
4. seed 파일로 시작했으면 그 seed 와 옆의 framing 기록(`<seed 이름>.audit.md`, 있으면)을 새 워크트리의 같은 레포 상대경로로 복사한다 — 새 워크트리는 origin 기준이라 커밋하지 않은 seed 가 없다. 옮기지 않는다: 원본은 원래 checkout 에 남는다. 무엇을 복사했는지와 원본이 남는다는 것을 알린다. 새 워크트리의 그 자리에 이미 다른 파일이 있으면 덮지 않고 멈춰 사용자에게 보인다. 원래 checkout 에 framing 기록이 없는데 새 워크트리의 그 자리에 기록이 있으면 가져오지 않고 멈춰 사용자에게 보인다 — 그 기록은 이번 원문이 아닐 수 있다. 붙여 넣은 seed 처럼 seed 파일이 없으면 가져올 것이 없다. 가져온 파일은 끝의 커밋 펜스가 원자료를 찾으면 brief 와 함께 커밋한다.
5. seed 를 가져왔으면 그 뒤 seed 절대경로는 워크트리 안의 경로다 — 진입 단계 2 의 `seed 원문 대조` 줄을 새 경로로 다시 내고, 상태 파일과 `원자료 — 판결 뒤` 펜스(`state-file.md`)는 워크트리 안에서 돈다.
6. 상태 파일을 만든 직후 워크트리 절대경로와 이어 가는 줄 `/spec-distill:context-build @<상태 파일의 레포 상대경로>` 를 보이고, 끊기면 이 워크트리 폴더에서 세션을 열고 그 줄을 부르라고 알린다 — 상태 파일 경로로 불러야 앞 진행(`RESUME`)을 잇는다. 레포 상대경로라 워크트리 폴더 경로에 공백이 있어도 부를 수 있다. seed 경로로 다시 부르면 그 seed 자리에서 앞 진행을 찾아 원래 checkout 에서는 못 찾는다.

## 「현재 디렉토리에서」 · 도구 없음

그대로 진행한다. 상태 파일을 만들 때 본문에 `## 워크트리 대기 줄` 절을 두고 한 줄을 쓴다 — 질문이 상태 파일보다 먼저 뜨므로 여기서 적어 두고, brief 를 쓸 때(`finishing.md` Step A 4) audit `## 5. 프로세스 로그` 로 옮긴다:

```markdown
## 워크트리 대기 줄

- 워크트리 없음 — <거절|EnterWorktree 부재>
```

판결이 `SKIP` 이면 이 절을 두지 않는다.

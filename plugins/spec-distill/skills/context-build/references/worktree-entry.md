# 진입 — 워크트리 질문

기본 브랜치나 detached HEAD 위에서 컨텍스트 쌓기를 시작하면, 상태 파일을 만들기 **직전**에 워크트리를 한 번 묻는다. 끝의 「확정하고 이어서」 는 brief 가 커밋되지 않으면 다음 단계를 부르지 않는다(`finishing.md` B-3) — 그 전에 브랜치 위로 옮길 기회를 여기서 준다. 질문 꼴은 의도 맞추기의 `## 워크트리 — 진입 직후` 와 같다.

## 언제

| 진입 판결 | 이 파일을 따르는 때 |
|---|---|
| `NEW-SEED` · `ASK` 의 「새로 시작」 | 첫 라운드 전, 상태 파일을 만들기 전 |
| `NEW` | 첫 라운드에서 주제를 정한 직후, 상태 파일을 만들기 전 |
| `RESUME` · `LEGACY` | 따르지 않는다 — 상태 파일이 이미 그 자리에 있다 |

`EnterWorktree` 도구가 없어도 아래 판정 펜스는 돈다 — 판결이 `ASK` 인데 도구가 없으면 질문을 띄우지 않고 맨 아래 「현재 디렉토리에서 · 도구 없음」 으로 간다. `SKIP` 이면 도구와 상관없이 그대로 진행한다.

## 판정 펜스

`SEED_ABS` 자리표를 seed 절대경로(진입 단계 2 에서 Read 한 경로)로 바꿔 돌린다. seed 로 시작하지 않았으면 빈 값으로 둔다. 마지막 줄이 판결이다.

- `worktree-ask: ASK` — 아래 질문을 띄운다.
- `worktree-ask: SKIP <사유>` — 묻지 않고 진행한다. 사유가 「기본 브랜치를 판정하지 못했다」 일 때만 그 줄(과 위 사유 줄)을 보인다. 끝의 커밋 펜스가 같은 판정으로 다시 거절하므로 main 커밋은 생기지 않는다.

<!-- context-worktree-check:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
SEED_ABS='<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>'
top="$(git rev-parse --show-toplevel 2>/dev/null)" || top=""
[ -n "$top" ] || { echo "worktree-ask: SKIP git 저장소가 아니다"; exit 0; }
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)"; exit 0; }
cur="$(git -C "$top" branch --show-current 2>/dev/null)" || cur=""
[ -z "$cur" ] || [ "$cur" = "$def" ] || { echo "worktree-ask: SKIP 이미 브랜치 ${cur} 위다"; exit 0; }
case "$SEED_ABS" in ""|*"<"*) ;; *)
  rv="$(python3 "$SD/scripts/raw_source.py" locate --seed "$SEED_ABS" --absolute 2>/dev/null)" || rv=""
  case "$rv" in "raw-source: FOUND "*)
    a="${rv#raw-source: FOUND }"
    if awk '{sub(/\r$/, "")} /^## /{f=($0 == "## 5. degrade")} f' "$a" | grep -qF '워크트리 없음 — 거절'; then echo "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다"; exit 0; fi ;;
  esac ;;
esac
echo "worktree-ask: ASK"
```
<!-- context-worktree-check:end -->

의도 맞추기에서 워크트리를 거절한 기록(그 audit 의 제목 줄이 정확히 `## 5. degrade` 인 절의 «워크트리 없음 — 거절»)이 있으면 질문을 띄우지 않는다 — 사용자는 의도 맞추기에서 이미 한 번 골랐다. «EnterWorktree 부재» 는 거절이 아니므로 묻는다.

## 질문

판결이 `ASK` 면 질문 전에 두 펜스를 돈다. 브랜치 접두 — 멈추면 그 사유를 보이고 멈춘다(레포 설정을 고친 뒤 다시 돈다):

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
BP="$(python3 "$SD/scripts/repo_defaults.py" get branch_prefix)" || BP=""
[ -n "$BP" ] || { echo "[spec-distill] 브랜치 접두를 정하지 못했다 — 위 줄의 사유를 고친 뒤 다시 돌린다" >&2; exit 1; }
echo "$BP"
```

새 워크트리의 base(origin 의 기본 브랜치)에 없는 로컬 커밋 수 — 못 재면 0 이 아니라 「확인 못함」 이다:

```bash
base="$(git symbolic-ref --quiet refs/remotes/origin/HEAD 2>/dev/null)"
case "$base" in refs/remotes/origin/?*) ;; *) base="" ;; esac
local_only_n=""
[ -z "$base" ] || local_only_n="$(git rev-list --count "$base"..HEAD 2>/dev/null)"
case "$local_only_n" in
  ""|*[!0-9]*) LOCAL_ONLY_NOTE="확인 못함 — origin 기본 브랜치를 못 찾았거나 git rev-list 실패" ;;
  0) LOCAL_ONLY_NOTE="${base#refs/remotes/} 에 없는 커밋 0개" ;;
  *) LOCAL_ONLY_NOTE="${base#refs/remotes/} 에 없는 커밋 ${local_only_n}개 — 새 워크트리엔 안 들어온다" ;;
esac
echo "$LOCAL_ONLY_NOTE"
```

그다음 `AskUserQuestion` 하나를 띄운다(`<접두>` 는 위 펜스가 낸 값, `<kebab-topic>` 은 진입 판결의 주제 — `NEW` 면 첫 라운드에서 정한 주제):

```javascript
AskUserQuestion({ questions: [{
  header: "워크트리",
  question: "지금 기본 브랜치(또는 detached HEAD) 위다. `<접두><kebab-topic>` 워크트리를 만들고 거기서 시작할까요? 이 브랜치에서 컨텍스트 쌓기·설계·계획·구현까지 갑니다. (${LOCAL_ONLY_NOTE}) 거절하면 현재 디렉토리에서 진행하고, 끝에서 brief 를 커밋하지 못해 다음 단계를 부르지 않습니다.",
  options: [
    {label: "만들고 시작"},
    {label: "현재 디렉토리에서"}],
  multiSelect: false }] })
```

## 「만들고 시작」

순서 고정. 1–3 은 단순 명령 하나다(격리 세션의 git 가드가 복합 명령을 막는다). 지금 checkout 의 브랜치는 바꾸지 않는다 — 같은 checkout 을 쓰는 다른 세션의 HEAD 가 함께 바뀐다.

1. `EnterWorktree(name=<kebab-topic>)` — 만들어지는 브랜치에는 `worktree-` 접두가 붙는다.
2. `git branch -m <접두><kebab-topic>`
3. `python3 "${CLAUDE_PLUGIN_ROOT}"/scripts/workspace.py own --worktree . --purpose context-build` — 실패해도 진행한다.
4. seed 로 시작했으면 아래 가져오기 펜스로 seed 와 그 framing 기록을 새 워크트리의 같은 상대경로로 복사한다(`<seed 원래 절대경로>` 는 진입 때의 seed 절대경로). 새 워크트리는 origin 기준이라 커밋하지 않은 seed · push 하지 않은 커밋의 seed 가 없다. 옮기지 않고 늘 복사한다 — 원본은 원래 checkout 에 남고, 펜스는 커밋되지 않은 원본을 「머지된 뒤 원래 checkout 에서 지운다」 로 알린다(남기면 그쪽 `git pull` 이 같은 파일에 막힌다). 링크를 거치는 원본(상위 폴더 포함)은 가져오지 않는다. framing 기록을 찾지 못하면 seed 만 복사하고 찾지 못한 사유를 보인다 — 그때 새 워크트리에 같은 이름의 framing 기록이 있으면 아무것도 가져오지 않고 멈춘다. rc 1 이면 그 사유와 경로를 보이고 멈춘다. 가져온 파일은 끝의 커밋 펜스가 brief 와 함께 커밋한다 — framing 기록을 찾지 못해 seed 만 가져왔으면 커밋 펜스도 원자료를 찾지 못해 seed 를 커밋하지 않는다.
5. 그 뒤 seed 절대경로는 워크트리 안의 경로다 — 진입 단계 2 의 `seed 원문 대조` 줄을 새 경로로 다시 내고, 상태 파일과 `원자료 — 판결 뒤` 펜스(`state-file.md`)는 워크트리 안에서 돈다.
6. 상태 파일을 만든 직후 워크트리 절대경로와 이어 가는 줄 `/spec-distill:context-build @<상태 파일 절대경로>` 를 보이고, 끊기면 이 워크트리 폴더에서 세션을 열고 그 줄을 부르라고 알린다 — 상태 파일 경로로 불러야 앞 진행(`RESUME`)을 잇는다. seed 경로로 다시 부르면 그 seed 자리에서 앞 진행을 찾아 원래 checkout 에서는 못 찾는다.

<!-- context-worktree-carry:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
SEED_ABS='<seed 원래 절대경로>'
case "$SEED_ABS" in /*) ;; *) echo "[spec-distill] seed 원래 절대경로가 절대경로가 아니다(자리표 그대로일 수 있다 — 진입 때의 seed 절대경로로 바꿔 다시 돌려라): ${SEED_ABS}" >&2; exit 1 ;; esac
new_top="$(git rev-parse --show-toplevel)" || { echo "[spec-distill] 새 워크트리의 루트를 찾지 못했다 — seed 를 가져오지 않는다" >&2; exit 1; }
# 원래 checkout 꼭대기는 seed 경로를 링크를 풀지 않고 거슬러 올라가 찾는다 — 꼭대기 접두만 물리 경로로 바꾸고, 그 아래 성분(링크 포함)은 path-inside 가 잰다.
d="${SEED_ABS%/*}"
while [ -n "$d" ] && [ ! -e "$d/.git" ]; do d="${d%/*}"; done
[ -n "$d" ] || { echo "[spec-distill] seed 의 원래 checkout 을 찾지 못했다 — ${SEED_ABS}" >&2; exit 1; }
orig_top="$(cd "$d" && pwd -P)" || { echo "[spec-distill] seed 의 원래 checkout 으로 들어가지 못했다 — ${d}" >&2; exit 1; }
seed="$orig_top/${SEED_ABS#"$d"/}"
[ -f "$seed" ] || { echo "[spec-distill] seed 파일이 없다 — ${seed}" >&2; exit 1; }
[ "$orig_top" != "$new_top" ] || { echo "[spec-distill] seed 가 이미 이 워크트리 안이다 — 가져올 것이 없다"; exit 0; }
rv_rc=0; rv="$(python3 "$SD/scripts/raw_source.py" locate --seed "$seed" --absolute)" || rv_rc=$?
audit=""
case "$rv" in
  "raw-source: FOUND "*) audit="${rv#raw-source: FOUND }" ;;
  *) echo "[spec-distill] framing 기록을 찾지 못했다(${rv:-판결 줄 없음 — 종료 코드 ${rv_rc}}) — seed 만 복사한다. 끝의 커밋 펜스는 이 seed 를 커밋하지 않는다" ;;
esac
python3 "$SD/scripts/state_path.py" path-inside --root "$orig_top" "$seed" ${audit:+"$audit"} \
  || { echo "[spec-distill] seed 나 framing 기록이 링크를 거치거나 원래 checkout 밖이다(위 사유) — 아무것도 가져오지 않는다" >&2; exit 1; }
for f in "$seed" "$audit"; do
  [ -n "$f" ] || continue
  case "$f" in "$orig_top"/*) ;; *) echo "[spec-distill] 원래 checkout 안의 상대경로를 정하지 못했다 — ${f}" >&2; exit 1 ;; esac
  dst="$new_top/${f#"$orig_top"/}"
  if [ -L "$dst" ] || { [ -e "$dst" ] && ! cmp -s "$f" "$dst"; }; then
    echo "[spec-distill] 새 워크트리의 그 자리에 다른 내용이 있다 — 아무것도 가져오지 않는다: ${f} · ${dst}" >&2; exit 1
  fi
done
if [ -z "$audit" ]; then
  da="$new_top/${seed#"$orig_top"/}"; da="${da%.md}.audit.md"
  if [ -e "$da" ] || [ -L "$da" ]; then
    echo "[spec-distill] 원래 checkout 에서 찾지 못한 framing 기록이 새 워크트리에만 있다 — 옛 기록을 이번 원문으로 읽지 않게 아무것도 가져오지 않는다: ${da}" >&2; exit 1
  fi
fi
left=""
for f in "$seed" "$audit"; do
  [ -n "$f" ] || continue
  r="${f#"$orig_top"/}"; dst="$new_top/$r"
  if [ -e "$dst" ]; then
    echo "그대로 둔다(같은 내용이 이미 있다): $r"
  else
    { mkdir -p "$(dirname "$dst")" && cp -- "$f" "$dst"; } || { echo "[spec-distill] 복사하다 멈췄다 — ${r}(원본은 그대로다)" >&2; exit 1; }
    echo "복사했다: $r"
  fi
  git -C "$orig_top" ls-files --error-unmatch -- "$r" >/dev/null 2>&1 || left="${left}${left:+ · }${f}"
done
[ -z "$left" ] || echo "원래 checkout 에 커밋되지 않은 원본이 남는다 — 이 브랜치가 머지된 뒤 원래 checkout 에서 지운다(남기면 그쪽 git pull 이 같은 파일에 막힌다): ${left}"
```
<!-- context-worktree-carry:end -->

## 「현재 디렉토리에서」 · 도구 없음

그대로 진행한다. 상태 파일을 만들 때 본문에 `## 워크트리 대기 줄` 절을 두고 한 줄을 쓴다 — 질문이 상태 파일보다 먼저 뜨므로 여기서 적어 두고, brief 를 쓸 때(`finishing.md` Step A 4) audit `## 5. 프로세스 로그` 로 옮긴다:

```markdown
## 워크트리 대기 줄

- 워크트리 없음 — <거절|EnterWorktree 부재>
```

판결이 `SKIP` 이면 이 절을 두지 않는다.

#!/usr/bin/env bash
# 컨텍스트 쌓기 진입의 워크트리 질문(이슈 #401, 2026-12-15 설계 AC1–AC4).
# 판정 펜스(context-worktree-check)를 임시 레포에서 돌려 판결 줄을 보고, 들어가는 줄 · 절차 글을 잠근다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_context_worktree_entry.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
unset DEVBREW_SPEC_DISTILL_DISABLE DEVBREW_SKIP_HOOKS
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; [ -n "$T" ] && [ "$T" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
trap 'rm -rf "$T"' EXIT

CB="$SD/skills/context-build"
WE="$CB/references/worktree-entry.md"
FENCE="$(awk '/<!-- context-worktree-check:begin -->/{f=1;next} /<!-- context-worktree-check:end -->/{f=0} f' "$WE" 2>/dev/null | awk '/^```bash$/{c=1;next} c&&/^```$/{exit} c')"
[ -n "$FENCE" ] && ok "펜스(양성 대조): worktree-entry.md 에서 판정 펜스를 떴다" || no "펜스: worktree-entry.md 에 context-worktree-check 펜스가 없다"

# run_fence <dir> <seed 절대경로 또는 빈 값> — 펜스 stdout 마지막 줄
run_fence() {
  local f="${FENCE//<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>/$2}"
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$f" 2>/dev/null ) | tail -n 1
}
# mkrepo <dir> — bare origin 을 붙이고 기본 브랜치 main 을 정한 레포
mkrepo() {
  git init -q --bare -b main "$1.git"; git init -q -b main "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin main
  git -C "$1" remote set-head origin --auto >/dev/null
}
# mkseed <repo> <기록 줄이 들어갈 절 이름> — seed 와 그 framing 기록. 절대경로를 낸다.
mkseed() {
  local d="$1/docs/superpowers/intent"; mkdir -p "$d"
  printf -- '---\ntype: intent-seed\n---\nseed\n' > "$d/2026-12-15-t-intent.md"
  {
    printf -- '---\ntype: intent-seed-audit\n---\n# audit\n'
    for s in '## 1. 원문' '## 5. degrade' '## 6. 리뷰 결정'; do
      printf '%s\n' "$s"
      [ "$s" = "$2" ] && printf -- '- 워크트리 없음 — 거절\n'
    done
  } > "$d/2026-12-15-t-intent.audit.md"
  printf '%s' "$d/2026-12-15-t-intent.md"
}

# C1 — git 저장소가 아니다
mkdir -p "$T/plain"
assert_eq "$(run_fence "$T/plain" "")" "worktree-ask: SKIP git 저장소가 아니다" "C1: git 저장소 밖이면 묻지 않는다"
# C2 — 기본 브랜치 위
mkrepo "$T/r2"
assert_eq "$(run_fence "$T/r2" "")" "worktree-ask: ASK" "C2: 기본 브랜치(main) 위면 묻는다"
# C3 — 기능 브랜치 위
mkrepo "$T/r3"; git -C "$T/r3" checkout -q -b fix/t
assert_eq "$(run_fence "$T/r3" "")" "worktree-ask: SKIP 이미 브랜치 fix/t 위다" "C3: 기본 브랜치가 아닌 브랜치 위면 묻지 않는다"
# C4 — detached HEAD
mkrepo "$T/r4"; git -C "$T/r4" checkout -q --detach
assert_eq "$(run_fence "$T/r4" "")" "worktree-ask: ASK" "C4: detached HEAD 면 묻는다"
# C5 · C6 — 의도 맞추기 audit 의 거절 기록(§5 안 · 밖)
mkrepo "$T/r5"; s5="$(mkseed "$T/r5" '## 5. degrade')"
assert_contains "$(python3 "$SD/scripts/raw_source.py" locate --seed "$s5" --absolute)" "raw-source: FOUND " "C5(양성 대조): fixture 의 framing 기록을 찾는다"
assert_eq "$(run_fence "$T/r5" "$s5")" "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다" "C5: seed audit §5 에 거절 기록이 있으면 다시 묻지 않는다"
mkrepo "$T/r6"; s6="$(mkseed "$T/r6" '## 1. 원문')"
assert_eq "$(run_fence "$T/r6" "$s6")" "worktree-ask: ASK" "C6: 거절 문장이 §5 밖(원문 인용)에만 있으면 묻는다(C5 의 짝)"
# C7 — origin 이 없어 기본 브랜치를 판정하지 못한다
git init -q -b main "$T/r7"; git -C "$T/r7" config user.email t@t.t; git -C "$T/r7" config user.name t; git -C "$T/r7" commit -q --allow-empty -m init
assert_contains "$(run_fence "$T/r7" "")" "worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)" "C7: 기본 브랜치를 판정하지 못하면 사유와 함께 묻지 않는다"

# 들어가는 줄 · 절차 글
S36="$(awk '/^### 3.6 /{f=1;next} /^### 4\. /{f=0} f' "$CB/SKILL.md" | tr '\n' ' ' | tr -s ' ')"
[ -n "$S36" ] && ok "진입 3.6(양성 대조): 절을 떴다" || no "진입 3.6 절을 뜨지 못했다"
assert_contains "$S36" 'references/worktree-entry.md' "AC1: 진입 3.6 이 worktree-entry.md 를 가리킨다"
assert_not_contains "$(awk '/^### 2\. /{f=1;next} /^### 3\. /{f=0} f' "$CB/SKILL.md")" 'worktree-entry.md' "AC1: 진입 2 에는 가리키는 줄이 없다(위 단언의 짝 — 자리가 3.6 이다)"
SF="$CB/references/state-file.md"
FIRST="$(awk '/^### 처음 만들 때/{f=1;next} f&&NF{print;exit}' "$SF")"
assert_contains "$FIRST" 'worktree-entry.md' "AC1: 상태 파일 「처음 만들 때」 첫 줄이 워크트리 절차를 먼저 따르게 한다"
assert_contains "$(awk '/^### 상태 파일 본문의 절/{f=1;next} /^### /{f=0} f' "$SF")" '`## 워크트리 대기 줄`' "AC4: 상태 파일 본문 절 목록에 워크트리 대기 줄이 있다"
WEF="$(tr '\n' ' ' < "$WE" | tr -s ' ')"
for lit in '「만들고 시작」' '「현재 디렉토리에서」' 'EnterWorktree(name=<kebab-topic>)' 'git branch -m <접두><kebab-topic>' '--purpose context-build' '`## 워크트리 대기 줄`' '- 워크트리 없음 — <거절|EnterWorktree 부재>' '없거나 내용이 다르면'; do
  assert_contains "$WEF" "$lit" "AC3·AC4: worktree-entry.md 에 «${lit}»"
done
for bad in 'git switch' 'git checkout -b'; do
  assert_not_contains "$WEF" "$bad" "Anti-goal: worktree-entry.md 에 지금 checkout 의 브랜치를 바꾸는 «${bad}» 가 없다(양성 짝: 위 EnterWorktree 단언)"
done
# 최종 리뷰 Important 1 — 워크트리에 들어간 뒤 이어 가려면 그 워크트리에서 세션을 열어야 한다(원래 checkout 에서 부르면 새로 시작한다)
MAKE="$(awk '/^## 「만들고 시작」/{f=1;next} /^## /{f=0} f' "$WE" | tr '\n' ' ' | tr -s ' ')"
[ -n "$MAKE" ] && ok "「만들고 시작」(양성 대조): 절을 떴다" || no "「만들고 시작」 절을 뜨지 못했다"
assert_contains "$MAKE" '이어 갈 때는 이 워크트리 폴더에서 세션을 열고 같은 줄을 다시 부른다' "Final-I1: 「만들고 시작」 이 이어 갈 자리를 알린다"
assert_contains "$MAKE" '워크트리 절대경로' "Final-I1: 알리는 줄에 워크트리 절대경로가 든다"
FIN="$CB/references/finishing.md"
assert_contains "$(tr '\n' ' ' < "$FIN" | tr -s ' ')" 'state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다' "AC4: Step A 4 가 워크트리 대기 줄을 audit §5 로 옮긴다"

finish

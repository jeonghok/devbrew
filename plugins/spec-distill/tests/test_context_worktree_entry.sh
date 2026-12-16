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
# mkrepo <dir> [<기본 브랜치>] — bare origin 을 붙이고 기본 브랜치(없으면 main)를 정한 레포
mkrepo() {
  local b="${2:-main}"
  git init -q --bare -b "$b" "$1.git"; git init -q -b "$b" "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin "$b"
  git -C "$1" remote set-head origin --auto >/dev/null
}
# mkseed <repo> <기록 줄이 들어갈 절 이름> [<그 절에 넣을 줄>] — seed 와 그 framing 기록. 절대경로를 낸다.
mkseed() {
  local d="$1/docs/superpowers/intent"; mkdir -p "$d"
  printf -- '---\ntype: intent-seed\n---\nseed\n' > "$d/2026-12-15-t-intent.md"
  {
    printf -- '---\ntype: intent-seed-audit\n---\n# audit\n'
    for s in '## 1. 원문' '## 5. degrade' '## 6. 리뷰 결정'; do
      printf '%s\n' "$s"
      [ "$s" = "$2" ] && printf -- '%s\n' "${3:-- 워크트리 없음 — 거절}"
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
r7all="$(cd "$T/r7" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${FENCE//<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>/}" 2>&1)"
assert_contains "$r7all" "[spec-distill] 기본 브랜치를 알 수 없다 — origin 원격이 없다" "C7: 「위 사유」 가 가리키는 사유 줄이 판결 위에 실제로 나온다(stderr 를 삼키지 않는다)"
# C8 — §5 에 «부재» 만 있으면 거절이 아니다(거절 문구를 넓히면 실패)
mkrepo "$T/r8"; s8="$(mkseed "$T/r8" '## 5. degrade' '- 워크트리 없음 — EnterWorktree 부재')"
assert_eq "$(run_fence "$T/r8" "$s8")" "worktree-ask: ASK" "C8: §5 에 «EnterWorktree 부재» 만 있으면 묻는다(거절만 질문을 건너뛴다)"
# C9 — 원문(§1)에 붙어 온 「## 5. degrade 사례」 제목 아래의 거절 문장은 §5 가 아니다(제목 줄 전체 일치, 2차 G)
mkrepo "$T/r9"; s9="$(mkseed "$T/r9" '## 1. 원문' "$(printf '## 5. degrade 사례\n- 워크트리 없음 — 거절')")"
assert_eq "$(run_fence "$T/r9" "$s9")" "worktree-ask: ASK" "C9: 원문의 「## 5. degrade 사례」 아래 거절 문장으로 질문을 건너뛰지 않는다"
# C10 — 기본 브랜치가 main 이 아닌 레포(trunk): trunk 위면 묻고, main 은 기능 브랜치다
mkrepo "$T/r10" trunk
assert_eq "$(run_fence "$T/r10" "")" "worktree-ask: ASK" "C10: 기본 브랜치가 trunk 면 trunk 위에서 묻는다"
git -C "$T/r10" checkout -q -b main
assert_eq "$(run_fence "$T/r10" "")" "worktree-ask: SKIP 이미 브랜치 main 위다" "C10: 기본 브랜치가 trunk 인 레포의 main 은 기능 브랜치다(이름 main 을 박지 않는다)"
# C11 — seed 는 있는데 framing 기록이 없으면(원자료 LOST) 거절 기록을 확인할 수 없으니 묻는다
mkrepo "$T/r11"; s11="$(mkseed "$T/r11" '## 5. degrade')"; rm -f "${s11%.md}.audit.md"
assert_contains "$(python3 "$SD/scripts/raw_source.py" locate --seed "$s11" --absolute)" "raw-source: LOST " "C11(양성 대조): framing 기록이 없으면 원자료 판결이 LOST 다"
assert_eq "$(run_fence "$T/r11" "$s11")" "worktree-ask: ASK" "C11: framing 기록이 없으면 묻는다(LOST 를 거절로 읽지 않는다)"
# C12 — CRLF 로 저장된 framing 기록의 거절도 거절이다(qg 3차)
mkrepo "$T/r12"; s12="$(mkseed "$T/r12" '## 5. degrade')"
a12="${s12%.md}.audit.md"; sed 's/$/\r/' "$a12" > "$a12.crlf" && mv "$a12.crlf" "$a12"
grep -q $'\r$' "$a12" && ok "C12(양성 대조): fixture 의 framing 기록이 CRLF 다" || no "C12: fixture 를 CRLF 로 만들지 못했다"
assert_eq "$(run_fence "$T/r12" "$s12")" "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다" "C12: CRLF framing 기록의 §5 거절도 다시 묻지 않는다"

# 「만들고 시작」 4 — seed 가져오기 펜스(context-worktree-carry, qg 3차)
CARRY="$(awk '/<!-- context-worktree-carry:begin -->/{f=1;next} /<!-- context-worktree-carry:end -->/{f=0} f' "$WE" 2>/dev/null | awk '/^```bash$/{c=1;next} c&&/^```$/{exit} c')"
[ -n "$CARRY" ] && ok "가져오기 펜스(양성 대조): worktree-entry.md 에서 떴다" || no "가져오기 펜스: worktree-entry.md 에 context-worktree-carry 펜스가 없다"
# run_carry <새 워크트리> <seed 원래 절대경로> — stdout+stderr 와 마지막 줄 rc=N
run_carry() {
  local f="${CARRY//<seed 원래 절대경로>/$2}"
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$f" 2>&1; echo "rc=$?" )
}
# mkwt <repo> <워크트리> [<시작점>] — 원래 checkout 에 연결된 워크트리
mkwt() { git -C "$1" worktree add -q -b "wt-${2##*/}" "$2" ${3:+"$3"} >/dev/null 2>&1; }
REL="docs/superpowers/intent/2026-12-15-t-intent"
# K1 — 추적 안 된 seed · 기록 → 늘 복사한다(원본이 남는다) · 머지 뒤 지울 원본을 알린다
mkrepo "$T/k1"; k1="$(mkseed "$T/k1" '## 1. 원문')"; mkwt "$T/k1" "$T/k1w"
o1="$(run_carry "$T/k1w" "$k1")"
assert_contains "$o1" "rc=0" "K1: 가져오기 펜스가 0 으로 끝난다"
[ -f "$T/k1/$REL.md" ] && [ -f "$T/k1/$REL.audit.md" ] && [ -f "$T/k1w/$REL.md" ] && [ -f "$T/k1w/$REL.audit.md" ] \
  && ok "K1: 추적 안 된 seed · 기록도 복사한다(원본이 남는다)" || no "K1: 원본이 사라졌거나 가져오지 않았다 — $o1"
assert_contains "$o1" "머지된 뒤 원래 checkout 에서 지운다" "K1: 커밋되지 않은 원본은 머지 뒤 지우라고 알린다"
assert_contains "$o1" "$REL.audit.md" "K1: 지울 원본 목록에 framing 기록이 든다"
# K2 — 이미 끝난 앞 컨텍스트 쌓기가 이 seed 를 읽어도 → 복사(앞 진행의 원자료가 남는다)
mkrepo "$T/k2"; k2="$(mkseed "$T/k2" '## 1. 원문')"; mkwt "$T/k2" "$T/k2w"
printf -- '---\ntype: context-state\nseed: %s.md\n---\nx\n' "$REL" > "$T/k2/docs/superpowers/intent/2026-12-15-t-brief-context.state.md"
o2="$(run_carry "$T/k2w" "$k2")"
[ -f "$T/k2/$REL.md" ] && [ -f "$T/k2/$REL.audit.md" ] && [ -f "$T/k2w/$REL.md" ] && [ -f "$T/k2w/$REL.audit.md" ] \
  && ok "K2: 앞 진행이 같은 seed 를 읽어도 원본이 남는다" || no "K2: 원본이 사라졌거나 가져오지 않았다 — $o2"
# K3 — 커밋은 됐지만 새 워크트리의 시작점(origin)에 없다 → 복사 · 지울 원본으로 알리지 않는다
mkrepo "$T/k3"; k3="$(mkseed "$T/k3" '## 1. 원문')"; git -C "$T/k3" add -A; git -C "$T/k3" commit -q -m seed
mkwt "$T/k3" "$T/k3w" origin/main
o3="$(run_carry "$T/k3w" "$k3")"
[ -f "$T/k3/$REL.md" ] && [ -f "$T/k3w/$REL.md" ] && [ -f "$T/k3w/$REL.audit.md" ] \
  && ok "K3: 추적되는 파일도 복사한다" || no "K3: 원본이 사라졌거나 가져오지 않았다 — $o3"
assert_not_contains "$o3" "머지된 뒤 원래 checkout 에서 지운다" "K3: 커밋된 원본은 지우라고 알리지 않는다"
# K4 — framing 기록이 없다(원자료 LOST) → seed 만 복사 · 스크립트가 준 사유를 그대로 싣는다
mkrepo "$T/k4"; k4="$(mkseed "$T/k4" '## 1. 원문')"; rm -f "$T/k4/$REL.audit.md"; mkwt "$T/k4" "$T/k4w"
o4="$(run_carry "$T/k4w" "$k4")"
assert_contains "$o4" "rc=0" "K4: 원자료를 찾지 못해도 seed 는 가져온다(rc 0)"
[ -f "$T/k4/$REL.md" ] && [ -f "$T/k4w/$REL.md" ] && ok "K4: seed 를 복사하고 원본을 남긴다" || no "K4: seed 원본이 사라졌거나 가져오지 않았다 — $o4"
assert_contains "$o4" "framing 기록을 찾지 못했다(raw-source: LOST seed 옆에 framing 기록 파일이 없다" "K4: 원자료를 못 찾은 사유(LOST 판결 줄)를 그대로 싣는다"
assert_not_contains "$o4" "판결 줄 없음" "K4: 판결 줄이 있을 때 「판결 줄 없음」 이라고 하지 않는다"
# K5 — framing 기록이 바깥 파일을 가리키는 링크다 → 아무것도 가져오지 않고 멈춘다
mkrepo "$T/k5"; k5="$(mkseed "$T/k5" '## 1. 원문')"; mkwt "$T/k5" "$T/k5w"
mv "$T/k5/$REL.audit.md" "$T/k5-outside.audit.md"; ln -s "$T/k5-outside.audit.md" "$T/k5/$REL.audit.md"
o5="$(run_carry "$T/k5w" "$k5")"
assert_contains "$o5" "rc=1" "K5: 링크인 framing 기록이면 멈춘다(rc 1)"
assert_contains "$o5" "링크를 거치거나 원래 checkout 밖이다" "K5: 링크라서 멈춘다고 알린다"
[ ! -e "$T/k5w/$REL.md" ] && [ ! -e "$T/k5w/$REL.audit.md" ] && [ ! -L "$T/k5w/$REL.audit.md" ] \
  && ok "K5: 새 워크트리에 아무것도 생기지 않는다" || no "K5: 멈추기 전에 무언가 가져왔다 — $o5"
# K6 — 새 워크트리의 그 자리에 다른 내용이 있다 → 아무것도 가져오지 않고 멈춘다
mkrepo "$T/k6"; k6="$(mkseed "$T/k6" '## 1. 원문')"; mkwt "$T/k6" "$T/k6w"
mkdir -p "$T/k6w/docs/superpowers/intent"; printf 'other\n' > "$T/k6w/$REL.audit.md"
o6="$(run_carry "$T/k6w" "$k6")"
assert_contains "$o6" "rc=1" "K6: 다른 내용이 있으면 멈춘다(rc 1)"
[ ! -e "$T/k6w/$REL.md" ] && ok "K6: 멈출 때 아무것도 가져오지 않는다(먼저 다 본 뒤 가져온다)" || no "K6: 멈추기 전에 일부를 가져왔다 — $o6"
# K7 — 같은 내용이 이미 있으면 그대로 둔다
mkrepo "$T/k7"; k7="$(mkseed "$T/k7" '## 1. 원문')"; mkwt "$T/k7" "$T/k7w"
mkdir -p "$T/k7w/docs/superpowers/intent"; cp "$T/k7/$REL.md" "$T/k7w/$REL.md"
o7="$(run_carry "$T/k7w" "$k7")"
assert_contains "$o7" "rc=0" "K7: 같은 내용이 있으면 멈추지 않는다"
[ -f "$T/k7w/$REL.audit.md" ] && ok "K7: 나머지 파일은 가져온다" || no "K7: 같은 내용 하나 때문에 나머지를 가져오지 않았다 — $o7"
# K8 — seed 가 든 폴더가 레포 안 다른 폴더를 가리키는 링크다 → 아무것도 가져오지 않고 멈춘다(qg 4차)
mkrepo "$T/k8"; k8="$(mkseed "$T/k8" '## 1. 원문')"; mkwt "$T/k8" "$T/k8w"
mv "$T/k8/docs/superpowers/intent" "$T/k8/real-intent"; ln -s "$T/k8/real-intent" "$T/k8/docs/superpowers/intent"
[ -f "$k8" ] && ok "K8(양성 대조): 링크 폴더를 거쳐 seed 가 보인다" || no "K8: fixture 링크가 seed 를 가리키지 않는다"
o8="$(run_carry "$T/k8w" "$k8")"
assert_contains "$o8" "rc=1" "K8: 상위 폴더가 링크면 멈춘다(rc 1)"
[ ! -e "$T/k8w/$REL.md" ] && [ ! -e "$T/k8w/$REL.audit.md" ] && [ ! -e "$T/k8w/real-intent" ] \
  && ok "K8: 링크 폴더 너머의 원본을 가져오지 않는다" || no "K8: 링크를 따라가 가져왔다 — $o8"
# K9 — framing 기록을 못 찾았는데 새 워크트리에 같은 이름의 기록이 있다 → 멈춘다(옛 기록을 이번 원문으로 읽지 않게, qg 4차)
mkrepo "$T/k9"; k9="$(mkseed "$T/k9" '## 1. 원문')"; rm -f "$T/k9/$REL.audit.md"; mkwt "$T/k9" "$T/k9w"
mkdir -p "$T/k9w/docs/superpowers/intent"; printf -- '---\ntype: intent-seed-audit\n---\nold\n' > "$T/k9w/$REL.audit.md"
o9="$(run_carry "$T/k9w" "$k9")"
assert_contains "$o9" "rc=1" "K9: 원본에 없는 framing 기록이 새 워크트리에만 있으면 멈춘다(rc 1)"
[ ! -e "$T/k9w/$REL.md" ] && ok "K9: 멈출 때 seed 를 가져오지 않는다" || no "K9: seed 를 가져왔다 — $o9"

# 들어가는 줄 · 절차 글
S36="$(awk '/^### 3.6 /{f=1;next} /^### 4\. /{f=0} f' "$CB/SKILL.md" | tr '\n' ' ' | tr -s ' ')"
[ -n "$S36" ] && ok "진입 3.6(양성 대조): 절을 떴다" || no "진입 3.6 절을 뜨지 못했다"
assert_contains "$S36" 'references/worktree-entry.md' "AC1: 진입 3.6 이 worktree-entry.md 를 가리킨다"
assert_contains "$S36" '판결이 `NEW-SEED` · `ASK` 의 「새로 시작」 · `NEW` 면' "AC1 · AC2: 워크트리 절차를 따르는 판결은 셋뿐이다"
assert_not_contains "$(awk '/^### 2\. /{f=1;next} /^### 3\. /{f=0} f' "$CB/SKILL.md")" 'worktree-entry.md' "AC1: 진입 2 에는 가리키는 줄이 없다(위 단언의 짝 — 자리가 3.6 이다)"
SF="$CB/references/state-file.md"
FIRST="$(awk '/^### 처음 만들 때/{f=1;next} f&&NF{print;exit}' "$SF")"
assert_contains "$FIRST" 'worktree-entry.md' "AC1: 상태 파일 「처음 만들 때」 첫 줄이 워크트리 절차를 먼저 따르게 한다"
assert_contains "$(awk '/^### 상태 파일 본문의 절/{f=1;next} /^### /{f=0} f' "$SF")" '`## 워크트리 대기 줄`' "AC4: 상태 파일 본문 절 목록에 워크트리 대기 줄이 있다"
WEF="$(tr '\n' ' ' < "$WE" | tr -s ' ')"
assert_contains "$WEF" '| `RESUME` · `LEGACY` | 따르지 않는다' "AC2: RESUME · LEGACY 는 워크트리를 묻지 않는다"
assert_contains "$WEF" '`EnterWorktree` 도구가 없어도 아래 판정 펜스는 돈다 — 판결이 `ASK` 인데 도구가 없으면 질문을 띄우지 않고 맨 아래 「현재 디렉토리에서 · 도구 없음」 으로 간다.' "AC2 · 2차 F: 도구가 없어도 판정을 먼저 돌고, ASK 일 때만 도구 없음 갈래로 간다"
assert_not_contains "$WEF" '도구가 없으면 아래 펜스를 돌리지 않고' "2차 F: 도구가 없으면 판정 없이 «부재» 를 적던 옛 문장이 없다(양성 짝: 위 단언)"
grep -qF 'audit §5 에 «워크트리 없음 — <거절|EnterWorktree 부재>»' "$SD/skills/intent-sync/SKILL.md" && ok "생산자-소비자: 의도 맞추기가 audit §5 에 «워크트리 없음 — <거절|EnterWorktree 부재>» 를 적는다(펜스가 찾는 문구와 절의 출처)" || no "생산자-소비자: 의도 맞추기의 거절 기록 문구나 적는 절이 바뀌었다 — 판정 펜스의 grep · awk 와 맞춘다"
grep -qxF '## 5. degrade' "$SD/templates/interview-seed-audit-template.md" && ok "생산자-소비자: seed audit 템플릿에 「## 5. degrade」 제목 줄이 있다(펜스가 찾는 절)" || no "생산자-소비자: seed audit 템플릿의 「## 5. degrade」 제목이 바뀌었다 — 판정 펜스와 맞춘다"
for lit in '「만들고 시작」' '「현재 디렉토리에서」' 'EnterWorktree(name=<kebab-topic>)' 'git branch -m <접두><kebab-topic>' '--purpose context-build' '`## 워크트리 대기 줄`' '- 워크트리 없음 — <거절|EnterWorktree 부재>' 'context-worktree-carry'; do
  assert_contains "$WEF" "$lit" "AC3·AC4: worktree-entry.md 에 «${lit}»"
done
for bad in 'git switch' 'git checkout -b'; do
  assert_not_contains "$WEF" "$bad" "Anti-goal: worktree-entry.md 에 지금 checkout 의 브랜치를 바꾸는 «${bad}» 가 없다(양성 짝: 위 EnterWorktree 단언)"
done
# 최종 리뷰 Important 1 — 워크트리에 들어간 뒤 이어 가려면 그 워크트리에서 세션을 열어야 한다(원래 checkout 에서 부르면 새로 시작한다)
MAKE="$(awk '/^## 「만들고 시작」/{f=1;next} /^## /{f=0} f' "$WE" | tr '\n' ' ' | tr -s ' ')"
[ -n "$MAKE" ] && ok "「만들고 시작」(양성 대조): 절을 떴다" || no "「만들고 시작」 절을 뜨지 못했다"
assert_contains "$MAKE" '워크트리 절대경로와 이어 가는 줄 `/spec-distill:context-build @<상태 파일 절대경로>` 를 보이고' "2차 D: 이어 가는 줄은 상태 파일 경로로 부른다(seed 경로로 부르면 RESUME 이 아니다)"
assert_not_contains "$MAKE" '같은 줄을 다시 부른다' "2차 D: 같은 줄(seed 경로)을 다시 부르라던 옛 안내가 없다(양성 짝: 위 단언)"
assert_contains "$(awk '/^### 처음 만들 때/{f=1;next} /^### /{f=0} f' "$SF" | tr '\n' ' ' | tr -s ' ')" '「만들고 시작」 6' "2차 D: 상태 파일을 만든 뒤 이어 가는 줄을 낸다고 「처음 만들 때」 가 가리킨다"
FIN="$CB/references/finishing.md"
STEPA="$(awk '/^### Step A — /{f=1;next} /^### /{f=0} f' "$FIN" | tr '\n' ' ' | tr -s ' ')"
[ -n "$STEPA" ] && ok "Step A(양성 대조): 절을 떴다" || no "Step A 절을 뜨지 못했다"
assert_contains "$STEPA" 'state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다' "AC4: Step A 4 가 워크트리 대기 줄을 audit §5 로 옮긴다(Step A 절 안에서)"

finish

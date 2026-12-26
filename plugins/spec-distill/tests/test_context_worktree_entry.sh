#!/usr/bin/env bash
# 컨텍스트 쌓기 진입의 워크트리 질문(이슈 #401, 2026-12-15 설계 AC1–AC4).
# 판정 펜스(context-worktree-check)를 임시 레포에서 돌려 판결 줄을 보고, 들어가는 줄 · 절차 글을 잠근다.
# 의도 맞추기 글도 함께 본다 — 두 skill 의 브랜치 접두 펜스(P) · 로컬 커밋 수 펜스를 돌리고, 워크트리 만들기가 실패하면
# 멈추는 문장과 `git branch -m` 의 따옴표를 문다.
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
# C1b — git 이 다른 이유로 거부한 폴더(모르는 저장소 판 · 연결이 깨진 워크트리)는 저장소가 아니라고 하지 않고 git 의 말을 싣는다
git init -q "$T/rej" && git -C "$T/rej" config core.repositoryformatversion 99
mkrepo "$T/bwm"; git -C "$T/bwm" worktree add -q --detach "$T/bwt"
[ -f "$T/bwt/.git" ] && ok "C1b(전제): 끊을 워크트리가 만들어졌다" || no "C1b(전제): git worktree add 가 워크트리를 만들지 못했다"
rm -rf "$T/bwm/.git/worktrees/bwt"
for d in "$T/rej" "$T/bwt"; do
  why="$(cd "$d" && LC_ALL=C git rev-parse --show-toplevel 2>&1)" && why=""
  case "$why" in
    *"not a git repository (or any "*) no "C1b(전제 ${d##*/}): git 이 저장소가 아니라고 답한다 — 거부를 내는 준비물이 아니다: ${why}" ;;
    *fatal:*) ok "C1b(전제 ${d##*/}): git 이 다른 이유로 거부한다" ;;
    *) no "C1b(전제 ${d##*/}): git 이 거부하지 않는다: ${why}" ;;
  esac
  d_rc=0; d_out="$(cd "$d" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${FENCE//<seed 절대경로 — seed 로 시작하지 않았으면 빈 값>/}" 2>/dev/null)" || d_rc=$?
  d_line="$(printf '%s\n' "$d_out" | tail -n 1)"
  case "$d_line" in
    "worktree-ask: SKIP 작업 트리를 확인하지 못했다 — "*) ok "C1b(${d##*/}): 확인하지 못했다고 하고 묻지 않는다" ;;
    *) no "C1b(${d##*/}): 판결이 다르다: ${d_line}" ;;
  esac
  assert_contains "$d_line" "fatal:" "C1b(${d##*/}): git 의 말을 싣는다"
  assert_not_contains "$d_line" "git 저장소가 아니다" "C1b(${d##*/}): 저장소가 아니라고 하지 않는다"
  assert_eq "$d_rc" "0" "C1b(${d##*/}): rc 0"
done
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

# C13 — §5 다음 절(§6)의 거절 문장은 §5 가 아니다 — 절은 다음 ## 제목에서 끝난다(C6 의 오른쪽 짝, qg 6차)
mkrepo "$T/r13"; s13="$(mkseed "$T/r13" '## 6. 리뷰 결정')"
assert_eq "$(run_fence "$T/r13" "$s13")" "worktree-ask: ASK" "C13: 거절 문장이 §5 다음 절에만 있으면 묻는다"

# C14 — 폴더 이름에 `<` 가 든 seed 경로는 채우지 않은 자리표가 아니다 — 거절 기록을 읽는다(C5 의 변형, qg 7차)
mkrepo "$T/r<14"; s14="$(mkseed "$T/r<14" '## 5. degrade')"
assert_eq "$(run_fence "$T/r<14" "$s14")" "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다" "C14: seed 경로에 < 가 있어도 거절 기록을 읽고 다시 묻지 않는다"

# C15 · C16 — 거절은 그 줄 전체가 거절 기록일 때만이다(qg 8차): §5 의 다른 줄이 문구를 인용한 것은 거절이 아니고, 겹꺾쇠째 적은 줄은 거절이다
mkrepo "$T/r15"; s15="$(mkseed "$T/r15" '## 5. degrade' '- codex 리뷰 실패 — 지난 기록의 «워크트리 없음 — 거절» 을 다시 읽지 못했다')"
assert_eq "$(run_fence "$T/r15" "$s15")" "worktree-ask: ASK" "C15: §5 의 다른 줄이 거절 문구를 인용하기만 하면 묻는다"
mkrepo "$T/r16"; s16="$(mkseed "$T/r16" '## 5. degrade' '- «워크트리 없음 — 거절»')"
assert_eq "$(run_fence "$T/r16" "$s16")" "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다" "C16: 지침의 겹꺾쇠째 적은 거절 줄도 거절이다(C15 의 짝)"
# C17 — 줄 끝 꾸밈(굵게 닫는 ** · 마침표)만 다른 거절 줄도 거절이다(qg 9차). 앞 꾸밈과 같이 벗긴다 — C15 는 그대로 묻는다(위)
n=0; for line in '- **워크트리 없음 — 거절**' '- 워크트리 없음 — 거절.' '* «워크트리 없음 — 거절» '; do
  n=$((n + 1)); mkrepo "$T/r17-$n"; s17="$(mkseed "$T/r17-$n" '## 5. degrade' "$line")"
  assert_eq "$(run_fence "$T/r17-$n" "$s17")" "worktree-ask: SKIP 의도 맞추기에서 워크트리를 거절했다" "C17: 끝 꾸밈만 다른 거절 줄($line)도 거절이다"
done

# P — 브랜치 접두 펜스(두 skill): 이름을 작은따옴표로 묶어 넘기므로, 따옴표를 깨거나 git 이 받지 않는 접두는 질문 전에 멈춘다(qg 7차)
# prefix_fence <파일> — branch_prefix 를 읽는 bash 펜스 본문
prefix_fence() { awk '/^```bash$/{b="";f=1;next} /^```$/{if(f&&b~/get branch_prefix/){printf "%s",b;exit} f=0} f{b=b $0 "\n"}' "$1"; }
mkrepo "$T/rp"
for who in context-build intent-sync; do
  case "$who" in context-build) pf="$(prefix_fence "$WE")" ;; *) pf="$(prefix_fence "$SD/skills/intent-sync/SKILL.md")" ;; esac
  [ -n "$pf" ] && ok "P(양성 대조) ${who}: 접두 펜스를 떴다" || no "P ${who}: 접두 펜스를 뜨지 못했다"
  # 실제 이름(접두 + 주제)을 검사한다 — 접두만 보면 `demo.` + `lock` 처럼 합쳐야 틀리는 이름을 놓친다(qg 8차)
  for pre in "topic/" "other' 'feature/" "o'x/" "main feature/" "demo."; do
    pt="t"; [ "$pre" = "demo." ] && pt="lock"
    printf -- '---\nbranch_prefix: "%s"\n---\n' "$pre" > "$T/rp/.devbrew.md"
    git -C "$T/rp" add .devbrew.md; git -C "$T/rp" commit -q -m cfg; git -C "$T/rp" push -q origin main
    p_rc=0; p_out="$(cd "$T/rp" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${pf//<kebab-topic>/$pt}" 2>"$T/p.err")" || p_rc=$?
    if [ "$pre" = "topic/" ]; then
      assert_eq "${p_rc}:${p_out}" "0:topic/" "P ${who}: 쓸 수 있는 접두는 그대로 낸다"
    else
      assert_eq "${p_rc}:${p_out}" "1:" "P ${who}: 접두 «${pre}» 는 내지 않고 멈춘다"
      assert_contains "$(cat "$T/p.err")" "브랜치 이름 「${pre}${pt}」 은 쓸 수 없다" "P ${who}: 접두 «${pre}» 로 멈춘 사유를 보인다"
    fi
  done
  # 양성 짝 — 같은 접두라도 합친 이름이 맞으면 낸다 · 자리표를 채우지 않으면 검사하지 않은 채 넘어가지 않는다
  # 앞 루프의 마지막 설정에 기대지 않고 여기서 다시 쓴다. 판정은 기본 브랜치의 설정을 읽으므로 커밋 · push 까지 한다.
  printf -- '---\nbranch_prefix: "demo."\n---\n' > "$T/rp/.devbrew.md"
  git -C "$T/rp" add .devbrew.md; git -C "$T/rp" commit -q --allow-empty -m cfg; git -C "$T/rp" push -q origin main
  p_rc=0; p_out="$(cd "$T/rp" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${pf//<kebab-topic>/t}" 2>/dev/null)" || p_rc=$?
  assert_eq "${p_rc}:${p_out}" "0:demo." "P ${who}: 접두 «demo.» 도 주제와 합친 이름이 맞으면 낸다"
  p_rc=0; p_out="$(cd "$T/rp" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$pf" 2>"$T/p.err")" || p_rc=$?
  assert_eq "${p_rc}:${p_out}" "1:" "P ${who}: 주제 자리표를 채우지 않으면 멈춘다"
  assert_contains "$(cat "$T/p.err")" "BR_TOPIC 이 비었거나 자리표 그대로다" "P ${who}: 자리표로 멈춘 사유를 보인다"
done

# 로컬 커밋 수 블록(두 skill) — 기본 브랜치 이름은 repo_defaults.py 가 정하고, 견주는 것은 원격 참조다
# count_fence <파일> — rev-list 로 커밋을 세는 bash 펜스 본문
count_fence() { awk '/^```bash$/{b="";f=1;next} /^```$/{if(f&&b~/rev-list --count/){printf "%s",b;exit} f=0} f{b=b $0 "\n"}' "$1"; }
# run_count <dir> <펜스> — 펜스 stdout
run_count() { ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$2" 2>/dev/null ); }
git init -q -b main "$T/n0"; git -C "$T/n0" config user.email t@t.t; git -C "$T/n0" config user.name t; git -C "$T/n0" commit -q --allow-empty -m init
for f in "$WE" "$SD/skills/intent-sync/SKILL.md"; do
  case "$f" in "$WE") who=context-build ;; *) who=intent-sync ;; esac
  cf="$(count_fence "$f")"
  [ -n "$cf" ] && ok "수(양성 대조) ${who}: 로컬 커밋 수 펜스를 떴다" || no "수 ${who}: 로컬 커밋 수 펜스를 뜨지 못했다"
  assert_contains "$(run_count "$T/n0" "$cf")" "확인 못함" "수 ${who}: origin 이 없으면 0 이 아니라 「확인 못함」"
  # git 이 거부한 폴더 — stderr 까지 본다. 저장소가 아니라는 말이 새지 않는다
  rej_out="$(cd "$T/rej" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$cf" 2>&1)"
  assert_contains "$rej_out" "확인 못함" "수 ${who}: git 이 거부하면 「확인 못함」"
  assert_not_contains "$rej_out" "git 레포가 아니다" "수 ${who}: git 이 거부한 폴더를 레포가 아니라고 하지 않는다"
  mkrepo "$T/n-$who"
  assert_eq "$(run_count "$T/n-$who" "$cf")" "origin/main 에 없는 커밋 0개" "수 ${who}: push 직후면 0개"
  git -C "$T/n-$who" checkout -q -b fix/t
  git -C "$T/n-$who" commit -q --allow-empty -m a; git -C "$T/n-$who" commit -q --allow-empty -m b
  assert_eq "$(run_count "$T/n-$who" "$cf")" "origin/main 에 없는 커밋 2개 — 워크트리 기본 base 엔 안 들어온다" "수 ${who}: 빈 커밋 둘이면 2개"
  # 로컬 main 이 원격보다 하나 앞선 채 그 위 — 짧은 이름(main)과 견주면 0개가 된다
  mkrepo "$T/n1-$who"; git -C "$T/n1-$who" commit -q --allow-empty -m a
  assert_eq "$(run_count "$T/n1-$who" "$cf")" "origin/main 에 없는 커밋 1개 — 워크트리 기본 base 엔 안 들어온다" "수 ${who}: 로컬 main 이 아니라 원격 origin/main 과 견준다"
  # 기본 브랜치가 main 이 아닌 레포 — 이름을 박지 않고 도출한다
  mkrepo "$T/nt-$who" trunk; git -C "$T/nt-$who" checkout -q -b main; git -C "$T/nt-$who" commit -q --allow-empty -m a
  assert_eq "$(run_count "$T/nt-$who" "$cf")" "origin/trunk 에 없는 커밋 1개 — 워크트리 기본 base 엔 안 들어온다" "수 ${who}: 기본 브랜치가 trunk 면 origin/trunk 와 견준다"
done

# 「만들고 시작」 4 — seed 가져오기는 펜스가 아니라 지침이다(qg 5차 뒤 걷음): 늘 복사 · 붙여 넣은 seed 는 가져올 것이 없다
MAKE4="$(awk '/^## 「만들고 시작」/{f=1;next} /^## /{f=0} f' "$WE" | grep '^4\. ' | tr -s ' ')"
[ -n "$MAKE4" ] && ok "「만들고 시작」 4(양성 대조): 줄을 떴다" || no "「만들고 시작」 4 줄을 뜨지 못했다"
assert_contains "$MAKE4" '옮기지 않는다: 원본은 원래 checkout 에 남는다.' "4: seed 는 옮기지 않고 복사한다"
assert_contains "$MAKE4" '붙여 넣은 seed 처럼 seed 파일이 없으면 가져올 것이 없다.' "4: 붙여 넣은 seed 는 가져올 것이 없다(멈추지 않는다)"
assert_contains "$MAKE4" '이미 다른 파일이 있으면 덮지 않고 멈춰 사용자에게 보인다.' "4: 새 워크트리의 다른 파일은 덮지 않고, 그 파일로 이어 가지도 않는다(qg 7차)"
assert_not_contains "$(cat "$WE")" 'context-worktree-carry' "4: 가져오기 펜스가 없다(양성 짝: 위 4 줄 단언)"
assert_not_contains "$MAKE4" '머지된 뒤 원래 checkout 에서 지운다' "4: 원본을 지우라고 안내하지 않는다(seed 가 어느 커밋에도 없을 수 있다)"
assert_contains "$MAKE4" '원래 checkout 에 framing 기록이 없는데 새 워크트리의 그 자리에 기록이 있으면 가져오지 않고 멈춰 사용자에게 보인다' "4: 새 워크트리에 남은 옛 framing 기록을 이번 원문으로 쓰지 않는다(qg 6차)"
LO="$(awk '/^## 질문/{f=1;next} /^## /{f=0} f' "$WE")"
assert_contains "$LO" '워크트리 기본 base 엔 안 들어온다' "질문: 로컬 커밋 안내는 기본 base(fresh) 기준이라고 말한다(의도 맞추기와 같은 글, qg 6차)"
assert_not_contains "$LO" '새 워크트리엔 안 들어온다' "질문: baseRef=head 사용자에게 틀린 「새 워크트리엔 안 들어온다」 가 없다(양성 짝: 위 단언)"
assert_contains "$LO" 'git remote set-head origin --auto' "질문: 로컬 커밋 수를 못 재면 고치는 법을 싣는다(의도 맞추기와 같은 글)"
grep -qF "2. \`git branch -m '<접두><kebab-topic>'\`" "$SD/skills/intent-sync/SKILL.md" && ok "의도 맞추기도 브랜치 이름을 따옴표로 한 인자로 넘긴다(짝)" || no "의도 맞추기의 git branch -m 이 따옴표 없이 남았다"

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
# 의도 맞추기 기록으로 시작한 진입은 워크트리를 다시 묻지 않는다(사용자 결정 2026-12-19) — 진입 3.6 · 「언제」 표 · 「처음 만들 때」
# 첫 줄 세 자리가 같은 줄에서 기록 진입 셋을 「따르지 않는다」 로 말한다. 한 자리라도 빠지면 그 자리를 읽은 모델이 다시 묻는다.
REC_SKIP='`NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 기록을 경로로 받은 `NEW`'
rs_n=0
for rs_sc in "$(awk '/^### 3.6 /{f=1;next} /^### 4\. /{f=0} f' "$CB/SKILL.md")" "$(awk '/^## 언제/{f=1;next} f&&/^## /{exit} f' "$WE")" "$FIRST"; do
  printf '%s\n' "$rs_sc" | grep -F -- "$REC_SKIP" | grep -qF '따르지 않는다' && rs_n=$((rs_n + 1))
done
assert_eq "$rs_n" "3" "기록 진입: 진입 3.6 · 「언제」 표 · 「처음 만들 때」 첫 줄이 모두 기록으로 시작한 진입은 워크트리 절차를 따르지 않는다고 말한다"
WEF="$(tr '\n' ' ' < "$WE" | tr -s ' ')"
assert_contains "$WEF" '| `RESUME` · `LEGACY` | 따르지 않는다' "AC2: RESUME · LEGACY 는 워크트리를 묻지 않는다"
assert_contains "$WEF" '`EnterWorktree` 도구가 없어도 아래 판정 펜스는 돈다 — 판결이 `ASK` 인데 도구가 없으면 질문을 띄우지 않고 맨 아래 「현재 디렉토리에서 · 도구 없음」 으로 간다.' "AC2 · 2차 F: 도구가 없어도 판정을 먼저 돌고, ASK 일 때만 도구 없음 갈래로 간다"
assert_not_contains "$WEF" '도구가 없으면 아래 펜스를 돌리지 않고' "2차 F: 도구가 없으면 판정 없이 «부재» 를 적던 옛 문장이 없다(양성 짝: 위 단언)"
grep -qF 'audit §5 에 «워크트리 없음 — <거절|EnterWorktree 부재>»' "$SD/skills/intent-sync/SKILL.md" && ok "생산자-소비자: 의도 맞추기가 audit §5 에 «워크트리 없음 — <거절|EnterWorktree 부재>» 를 적는다(펜스가 찾는 문구와 절의 출처)" || no "생산자-소비자: 의도 맞추기의 거절 기록 문구나 적는 절이 바뀌었다 — 판정 펜스의 grep · awk 와 맞춘다"
grep -qxF '## 5. degrade' "$SD/templates/interview-seed-audit-template.md" && ok "생산자-소비자: seed audit 템플릿에 「## 5. degrade」 제목 줄이 있다(펜스가 찾는 절)" || no "생산자-소비자: seed audit 템플릿의 「## 5. degrade」 제목이 바뀌었다 — 판정 펜스와 맞춘다"
for lit in '「만들고 시작」' '「현재 디렉토리에서」' 'EnterWorktree(name=<kebab-topic>)' "git branch -m '<접두><kebab-topic>'" '--purpose context-build' '`## 워크트리 대기 줄`' '- 워크트리 없음 — <거절|EnterWorktree 부재>'; do
  assert_contains "$WEF" "$lit" "AC3·AC4: worktree-entry.md 에 «${lit}»"
done
for bad in 'git switch' 'git checkout -b'; do
  assert_not_contains "$WEF" "$bad" "Anti-goal: worktree-entry.md 에 지금 checkout 의 브랜치를 바꾸는 «${bad}» 가 없다(양성 짝: 위 EnterWorktree 단언)"
done
# 최종 리뷰 Important 1 — 워크트리에 들어간 뒤 이어 가려면 그 워크트리에서 세션을 열어야 한다(원래 checkout 에서 부르면 새로 시작한다)
MAKE="$(awk '/^## 「만들고 시작」/{f=1;next} /^## /{f=0} f' "$WE" | tr '\n' ' ' | tr -s ' ')"
[ -n "$MAKE" ] && ok "「만들고 시작」(양성 대조): 절을 떴다" || no "「만들고 시작」 절을 뜨지 못했다"
assert_contains "$MAKE" '워크트리 절대경로와 이어 가는 줄 `/spec-distill:context-build @<상태 파일의 레포 상대경로>` 를 보이고' "2차 D: 이어 가는 줄은 상태 파일 경로로 부른다(seed 경로로 부르면 RESUME 이 아니다)"
STOP12='1 이나 2 가 실패하면 다음으로 가지 않고 사유를 보이고 멈춘다 — 1 이 실패한 채 2 를 돌리면 지금 checkout 의 브랜치 이름이 바뀐다.'
assert_contains "$MAKE" "$STOP12" "「만들고 시작」: 워크트리 만들기가 실패하면 지금 브랜치의 이름을 바꾸지 않는다(qg 8차)"
assert_contains "$(tr '\n' ' ' < "$SD/skills/intent-sync/SKILL.md" | tr -s ' ')" "$STOP12" "의도 맞추기도 워크트리 만들기가 실패하면 멈춘다(짝)"
assert_not_contains "$MAKE" '같은 줄을 다시 부른다' "2차 D: 같은 줄(seed 경로)을 다시 부르라던 옛 안내가 없다(양성 짝: 위 단언)"
assert_contains "$(awk '/^### 처음 만들 때/{f=1;next} /^### /{f=0} f' "$SF" | tr '\n' ' ' | tr -s ' ')" '「만들고 시작」 6' "2차 D: 상태 파일을 만든 뒤 이어 가는 줄을 낸다고 「처음 만들 때」 가 가리킨다"
FIN="$CB/references/finishing.md"
STEPA="$(awk '/^### Step A — /{f=1;next} /^### /{f=0} f' "$FIN" | tr '\n' ' ' | tr -s ' ')"
[ -n "$STEPA" ] && ok "Step A(양성 대조): 절을 떴다" || no "Step A 절을 뜨지 못했다"
assert_contains "$STEPA" 'state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다' "AC4: Step A 4 가 워크트리 대기 줄을 audit §5 로 옮긴다(Step A 절 안에서)"

finish

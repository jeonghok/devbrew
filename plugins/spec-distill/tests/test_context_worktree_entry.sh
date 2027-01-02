#!/usr/bin/env bash
# 컨텍스트 쌓기 진입의 워크트리 질문(이슈 #401, 2026-12-15 설계 AC1–AC4).
# 판정 펜스(context-worktree-check)를 임시 레포에서 돌려 판결 줄을 보고, 들어가는 줄 · 절차 글을 잠근다.
# 의도 맞추기 글도 함께 본다 — 브랜치 접두(P)와 로컬 커밋 수를 컨텍스트 쌓기는 펜스로, 의도 맞추기는 intent_worktree_check.sh 로 돌리고, 워크트리 만들기가 실패하면
# 2 로 가지 않는 문장과 `git branch -m` 의 따옴표를 문다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_context_worktree_entry.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; [ -n "$T" ] && [ "$T" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
trap 'rm -rf "$T"' EXIT

CB="$SD/skills/context-build"
WE="$CB/references/worktree-entry.md"
FENCE="$(awk '/<!-- context-worktree-check:begin -->/{f=1;next} /<!-- context-worktree-check:end -->/{f=0} f' "$WE" 2>/dev/null | awk '/^```bash$/{c=1;next} c&&/^```$/{exit} c')"
[ -n "$FENCE" ] && ok "펜스(양성 대조): worktree-entry.md 에서 판정 펜스를 떴다" || no "펜스: worktree-entry.md 에 context-worktree-check 펜스가 없다"

# run_fence <dir> — 펜스 stdout 마지막 줄
run_fence() { ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$FENCE" 2>/dev/null ) | tail -n 1; }
# mkrepo <dir> [<기본 브랜치>] — bare origin 을 붙이고 기본 브랜치(없으면 main)를 정한 레포
mkrepo() {
  local b="${2:-main}"
  git init -q --bare -b "$b" "$1.git"; git init -q -b "$b" "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin "$b"
  git -C "$1" remote set-head origin --auto >/dev/null
}
# C1 — git 저장소가 아니다
mkdir -p "$T/plain"
assert_eq "$(run_fence "$T/plain")" "worktree-ask: SKIP git 저장소가 아니다" "C1: git 저장소 밖이면 묻지 않는다"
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
  d_rc=0; d_out="$(cd "$d" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$FENCE" 2>/dev/null)" || d_rc=$?
  d_line="$(printf '%s\n' "$d_out" | tail -n 1)"
  case "$d_line" in
    "worktree-ask: SKIP 작업 트리를 확인하지 못했다 — "*) ok "C1b(${d##*/}): 확인하지 못했다고 하고 묻지 않는다" ;;
    *) no "C1b(${d##*/}): 판결이 다르다: ${d_line}" ;;
  esac
  assert_contains "$d_line" "fatal:" "C1b(${d##*/}): git 의 말을 싣는다"
  assert_not_contains "$d_line" "git 저장소가 아니다" "C1b(${d##*/}): 저장소가 아니라고 하지 않는다"
  assert_eq "$d_rc" "0" "C1b(${d##*/}): rc 0"
done
# C1c — 작업 트리를 묻는 같은 갈래가 든 펜스 모두(다른 skill 의 것까지). pipefail · errexit · nounset 을 켠 셸에서도 git 의 말을 잃지 않는다.
# 깨지면: 저장소가 아닌 폴더에서도 「확인하지 못했다 — git 이 말을 내지 않았다」 가 나와, 저장소 밖이라 이어 가던 길이 막힌다
cat > "$T/fences.py" <<'PY'
import pathlib, re, sys
root, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
for md in sorted(root.rglob("*.md")):
    for n, body in enumerate(re.findall(r"^```bash\n(.*?)^```$", md.read_text(encoding="utf-8"), re.M | re.S)):
        asks = "LC_ALL=C git" in body and "rev-parse --show-toplevel 2>&1" in body
        if not asks and "/scripts/context_commit.sh" not in body:   # 그 갈래를 스크립트로 옮긴 펜스
            continue
        body = re.sub(r'^BRIEF="<.*>"$', 'BRIEF="$DOC"', body, flags=re.M)
        body = re.sub(r'^URL="<.*>"$', 'URL="https://github.com/a/b/pull/1"', body, flags=re.M)
        body = re.sub(r'^HEAD_SHA="<.*>"$', 'HEAD_SHA="abc123"', body, flags=re.M)
        (out / ("%s-%d.sh" % (md.stem if md.stem != "SKILL" else md.parent.name, n))).write_text(
            'RECORD="$DOC"; spec_path="$DOC"\n' + body, encoding="utf-8")
PY
mkdir -p "$T/fences"; python3 "$T/fences.py" "$SD/skills" "$T/fences"
assert_eq "$(ls "$T/fences" | wc -l | tr -d ' ')" "7" "C1c(양성 대조): 작업 트리를 묻는 펜스 일곱을 떴다"
# 의도 맞추기의 커밋은 스크립트가 한다 — 같은 갈래를 같은 칸으로 잰다
printf 'bash "${CLAUDE_PLUGIN_ROOT}/scripts/intent_record_commit.sh" "$DOC"\n' > "$T/fences/intent_record_commit.sh"
for d in "$T/plain" "$T/rej"; do mkdir -p "$d/docs"; printf 'x\n' > "$d/docs/a.md"; done
shells="bash"; if command -v zsh >/dev/null 2>&1; then shells="bash zsh"; else note "zsh 가 없다 — C1c 는 bash 만 잰다"; fi
for f in "$T/fences/"*.sh; do for sh in $shells; do for opts in "-o pipefail" "-e -o pipefail" "-eu -o pipefail"; do
  who="$(basename "$f" .sh) · ${sh} · set ${opts}"
  nf=""; [ "$sh" != zsh ] || nf="-f"
  runf() { ( cd "$1" && DOC="$1/docs/a.md" CLAUDE_PLUGIN_ROOT="$SD" "$sh" $nf -c "set ${opts}
$(cat "$f")" 2>&1 ); }
  o="$(runf "$T/plain")"
  assert_contains "$o" "git 저장소가 아니다" "C1c(${who}): 저장소가 아닌 폴더는 저장소가 아니라고 한다"
  assert_not_contains "$o" "작업 트리를 확인하지 못했다" "C1c(${who}): 저장소가 아닌 폴더를 확인하지 못했다고 하지 않는다"
  o="$(runf "$T/rej")"
  assert_contains "$o" "작업 트리를 확인하지 못했다 — fatal:" "C1c(${who}): 거부한 폴더는 git 의 말을 싣는다"
  assert_not_contains "$o" "git 저장소가 아니다" "C1c(${who}): 거부한 폴더를 저장소가 아니라고 하지 않는다"
done; done; done
# C1d — 한글 경로가 든 git 의 말(소유자가 다른 레포)을 글자표가 EUC-KR 인 로캘에서도 끝까지 싣는다. bash 3.2 는 그 로캘에서 한글이 든 펜스를
# 읽지 못해 zsh 로만 잰다. 깨지면: 사유가 한글 첫 글자에서 잘려, git 이 알려 주는 고치는 명령(safe.directory)이 사라진다
own="$T/한글 레포"; mkdir -p "$own/docs"; git init -q "$own"; printf 'x\n' > "$own/docs/a.md"
if ! command -v zsh >/dev/null 2>&1 || [ "$(LC_ALL=ko_KR.eucKR locale charmap 2>/dev/null)" != "eucKR" ]; then
  note "zsh 나 ko_KR.eucKR 로캘이 없다 — C1d 는 재지 않는다"
else
  for f in "$T/fences/"*.sh; do for loc in ko_KR.eucKR en_US.UTF-8; do
    o="$(cd "$own" && DOC="$own/docs/a.md" CLAUDE_PLUGIN_ROOT="$SD" GIT_TEST_ASSUME_DIFFERENT_OWNER=1 LC_ALL="$loc" zsh -f -c "$(cat "$f")" 2>&1)"
    assert_contains "$o" "작업 트리를 확인하지 못했다 — fatal: detected dubious ownership in repository at '${own}'" "C1d($(basename "$f" .sh) · ${loc}): 한글 경로가 든 git 의 말을 싣는다"
    assert_contains "$(printf '%s\n' "$o" | grep -F '작업 트리를 확인하지 못했다 — fatal:')" "safe.directory" "C1d($(basename "$f" .sh) · ${loc}): 고치는 명령까지 싣는다"
  done; done
fi
# C2 — 기본 브랜치 위
mkrepo "$T/r2"
assert_eq "$(run_fence "$T/r2")" "worktree-ask: ASK" "C2: 기본 브랜치(main) 위면 묻는다"
# C3 — 기능 브랜치 위
mkrepo "$T/r3"; git -C "$T/r3" checkout -q -b fix/t
assert_eq "$(run_fence "$T/r3")" "worktree-ask: SKIP 이미 브랜치 fix/t 위다" "C3: 기본 브랜치가 아닌 브랜치 위면 묻지 않는다"
# C4 — detached HEAD
mkrepo "$T/r4"; git -C "$T/r4" checkout -q --detach
assert_eq "$(run_fence "$T/r4")" "worktree-ask: ASK" "C4: detached HEAD 면 묻는다"
# C7 — origin 이 없어 기본 브랜치를 판정하지 못한다
git init -q -b main "$T/r7"; git -C "$T/r7" config user.email t@t.t; git -C "$T/r7" config user.name t; git -C "$T/r7" commit -q --allow-empty -m init
assert_contains "$(run_fence "$T/r7")" "worktree-ask: SKIP 기본 브랜치를 판정하지 못했다(위 사유)" "C7: 기본 브랜치를 판정하지 못하면 사유와 함께 묻지 않는다"
r7all="$(cd "$T/r7" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$FENCE" 2>&1)"
assert_contains "$r7all" "[spec-distill] 기본 브랜치를 알 수 없다 — origin 원격이 없다" "C7: 「위 사유」 가 가리키는 사유 줄이 판결 위에 실제로 나온다(stderr 를 삼키지 않는다)"
# C10 — 기본 브랜치가 main 이 아닌 레포(trunk): trunk 위면 묻고, main 은 기능 브랜치다
mkrepo "$T/r10" trunk
assert_eq "$(run_fence "$T/r10")" "worktree-ask: ASK" "C10: 기본 브랜치가 trunk 면 trunk 위에서 묻는다"
git -C "$T/r10" checkout -q -b main
assert_eq "$(run_fence "$T/r10")" "worktree-ask: SKIP 이미 브랜치 main 위다" "C10: 기본 브랜치가 trunk 인 레포의 main 은 기능 브랜치다(이름 main 을 박지 않는다)"

# P — 브랜치 접두(두 skill — 의도 맞추기는 펜스가 아니라 스크립트다): 이름을 작은따옴표로 묶어 넘기므로, 따옴표를 깨거나 git 이 받지 않는 접두는 질문 전에 멈춘다(qg 7차)
# prefix_fence <파일> — branch_prefix 를 읽는 bash 펜스 본문
prefix_fence() { awk '/^```bash$/{b="";f=1;next} /^```$/{if(f&&b~/get branch_prefix/){printf "%s",b;exit} f=0} f{b=b $0 "\n"}' "$1"; }
CHECK='bash "$CLAUDE_PLUGIN_ROOT/scripts/intent_worktree_check.sh"'
grep -qxF 'bash "${CLAUDE_PLUGIN_ROOT}/scripts/intent_worktree_check.sh" '"'<주제>'" "$SD/skills/intent-sync/SKILL.md" \
  && ok "의도 맞추기(양성 대조): 글이 intent_worktree_check.sh 를 부른다" || no "의도 맞추기: 글이 intent_worktree_check.sh 를 부르지 않는다 — 아래 단언이 공허하다"
mkrepo "$T/rp"
for who in context-build intent-sync; do
  # 스크립트는 접두가 아니라 합친 이름을 `branch: ` 줄로 낸다
  case "$who" in context-build) pf="$(prefix_fence "$WE")" ;; *) pf="${CHECK} '<kebab-topic>' | sed -n 's/^branch: //p'; exit \${PIPESTATUS[0]}" ;; esac
  want() { [ "$who" = context-build ] && printf '%s' "$1" || printf '%s%s' "$1" "$2"; }   # want <접두> <주제>
  [ -n "$pf" ] && ok "P(양성 대조) ${who}: 접두 펜스를 떴다" || no "P ${who}: 접두 펜스를 뜨지 못했다"
  # 실제 이름(접두 + 주제)을 검사한다 — 접두만 보면 `demo.` + `lock` 처럼 합쳐야 틀리는 이름을 놓친다(qg 8차)
  for pre in "topic/" "other' 'feature/" "o'x/" "main feature/" "demo."; do
    pt="t"; [ "$pre" = "demo." ] && pt="lock"
    printf -- '---\nbranch_prefix: "%s"\n---\n' "$pre" > "$T/rp/.devbrew.md"
    git -C "$T/rp" add .devbrew.md; git -C "$T/rp" commit -q -m cfg; git -C "$T/rp" push -q origin main
    p_rc=0; p_out="$(cd "$T/rp" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${pf//<kebab-topic>/$pt}" 2>"$T/p.err")" || p_rc=$?
    if [ "$pre" = "topic/" ]; then
      assert_eq "${p_rc}:${p_out}" "0:$(want topic/ t)" "P ${who}: 쓸 수 있는 접두는 그대로 낸다"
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
  assert_eq "${p_rc}:${p_out}" "0:$(want demo. t)" "P ${who}: 접두 «demo.» 도 주제와 합친 이름이 맞으면 낸다"
  p_rc=0; p_out="$(cd "$T/rp" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$pf" 2>"$T/p.err")" || p_rc=$?
  case "$who" in context-build) p_want="1:" ;; *) p_want="2:" ;; esac   # 스크립트의 2 는 인자 오류다
  assert_eq "${p_rc}:${p_out}" "$p_want" "P ${who}: 주제 자리표를 채우지 않으면 멈춘다"
  assert_contains "$(cat "$T/p.err")" "비었거나 자리표 그대로다" "P ${who}: 자리표로 멈춘 사유를 보인다"
done

# 로컬 커밋 수(두 skill — 의도 맞추기는 스크립트의 `local-only: ` 줄) — 기본 브랜치 이름은 repo_defaults.py 가 정하고, 견주는 것은 원격 참조다
# count_fence <파일> — rev-list 로 커밋을 세는 bash 펜스 본문
count_fence() { awk '/^```bash$/{b="";f=1;next} /^```$/{if(f&&b~/rev-list --count/){printf "%s",b;exit} f=0} f{b=b $0 "\n"}' "$1"; }
# run_count <dir> <펜스> — 펜스 stdout
run_count() { ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$2" 2>/dev/null ); }
git init -q -b main "$T/n0"; git -C "$T/n0" config user.email t@t.t; git -C "$T/n0" config user.name t; git -C "$T/n0" commit -q --allow-empty -m init
mkdir "$T/plain"
for who in context-build intent-sync; do
  case "$who" in context-build) cf="$(count_fence "$WE")" ;; *) cf="${CHECK} t | sed -n 's/^local-only: //p'" ;; esac
  [ -n "$cf" ] && ok "수(양성 대조) ${who}: 로컬 커밋 수 펜스를 떴다" || no "수 ${who}: 로컬 커밋 수 펜스를 뜨지 못했다"
  assert_contains "$(run_count "$T/n0" "$cf")" "확인 못함" "수 ${who}: origin 이 없으면 0 이 아니라 「확인 못함」"
  g_rc=0; g_out="$(run_count "$T/plain" "set -o pipefail
${cf}")" || g_rc=$?
  assert_contains "$g_out" "확인 못함" "수 ${who}: git 이 아닌 폴더면 「확인 못함」"
  assert_eq "$g_rc" "0" "수 ${who}: git 이 아닌 폴더여도 rc 0"
  # git 이 거부한 폴더 — stderr 까지 본다. 저장소가 아니라는 말이 새지 않는다
  rej_out="$(cd "$T/rej" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$cf" 2>&1)"
  # 의도 맞추기의 스크립트는 접두를 먼저 읽다가 git 의 말을 보이고 멈춘다 — 어느 쪽도 0 으로 읽지 않는다
  case "$who" in context-build) rej_want="확인 못함" ;; *) rej_want="작업 트리를 확인하지 못했다" ;; esac
  assert_contains "$rej_out" "$rej_want" "수 ${who}: git 이 거부하면 「${rej_want}」"
  assert_not_contains "$rej_out" "git 레포가 아니다" "수 ${who}: git 이 거부한 폴더를 레포가 아니라고 하지 않는다"
  # 커밋이 없는 브랜치에서는 rev-list 가 실패한다 — errexit 를 켠 셸에서도 블록이 끝까지 돌아 「확인 못함」 을 낸다
  mkrepo "$T/ne-$who"; git -C "$T/ne-$who" checkout -q --orphan empty
  for opts in "" "set -e -o pipefail"; do
    e_rc=0; e_out="$(run_count "$T/ne-$who" "${opts}
${cf}")" || e_rc=$?
    assert_contains "$e_out" "확인 못함" "수 ${who}: 커밋을 세지 못하면 「확인 못함」(${opts:-옵션 없음})"
    assert_eq "$e_rc" "0" "수 ${who}: 커밋을 세지 못해도 rc 0(${opts:-옵션 없음})"
  done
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
  # origin/HEAD 가 없으면 origin/main 이 있어도 main/master 로 대신 재지 않고, 고치는 명령을 알린다.
  # 의도 맞추기는 이 줄로 물을지를 정하므로 원격 참조 전부와 한 번 더 견준다. 컨텍스트 쌓기는 늘 묻는다.
  mkrepo "$T/nh-$who"; git -C "$T/nh-$who" commit -q --allow-empty -m a; git -C "$T/nh-$who" remote set-head origin -d >/dev/null 2>&1
  h_out="$(run_count "$T/nh-$who" "$cf")"
  case "$who" in
    context-build) assert_contains "$h_out" "확인 못함" "수 ${who}: origin/HEAD 가 없으면 origin/main 이 있어도 「확인 못함」" ;;
    *) assert_contains "$h_out" "없는 커밋 1개 — " "수 ${who}: origin/HEAD 가 없어도 어느 원격 참조에도 없는 커밋이 있으면 그 수를 낸다"
       assert_not_contains "$h_out" "확인 못함" "수 ${who}: 그때 묻지 않는 갈래(「확인 못함」)로 보내지 않는다"
       # 같은 레포에서 그 커밋을 origin 의 다른 브랜치로 올리면 로컬에만 있는 커밋이 없다
       git -C "$T/nh-$who" push -q origin HEAD:refs/heads/other; git -C "$T/nh-$who" fetch -q origin 2>/dev/null
       git -C "$T/nh-$who" remote set-head origin -d >/dev/null 2>&1
       p_out="$(run_count "$T/nh-$who" "$cf")"
       assert_contains "$p_out" "확인 못함 — " "수 ${who}: origin/HEAD 가 없고 로컬에만 있는 커밋도 없으면 「확인 못함」"
       assert_contains "$p_out" "origin 의 원격 참조 가운데 어딘가에 있다" "수 ${who}: 그때 무엇과 견줬는지 말한다"
       assert_not_contains "$p_out" "없는 커밋" "수 ${who}: 그때 묻는 갈래의 줄을 내지 않는다" ;;
  esac
  assert_contains "$h_out" "git remote set-head origin --auto" "수 ${who}: 「확인 못함」 줄이 기본 브랜치를 정하는 명령을 알린다"
  # 로컬 브랜치 origin/main 이 있어도 견주는 것은 원격 참조의 전체 이름이다
  git -C "$T/nh-$who" remote set-head origin main >/dev/null 2>&1; git -C "$T/nh-$who" branch origin/main HEAD
  assert_eq "$(run_count "$T/nh-$who" "$cf")" "origin/main 에 없는 커밋 1개 — 워크트리 기본 base 엔 안 들어온다" "수 ${who}: 로컬 브랜치 origin/main 이 있어도 원격 참조와 견준다"
done

LO="$(awk '/^## 질문/{f=1;next} /^## /{f=0} f' "$WE")"
assert_contains "$LO" '워크트리 기본 base 엔 안 들어온다' "질문: 로컬 커밋 안내는 기본 base(fresh) 기준이라고 말한다(의도 맞추기와 같은 글, qg 6차)"
assert_not_contains "$LO" '새 워크트리엔 안 들어온다' "질문: baseRef=head 사용자에게 틀린 「새 워크트리엔 안 들어온다」 가 없다(양성 짝: 위 단언)"
assert_contains "$LO" 'git remote set-head origin --auto' "질문: 로컬 커밋 수를 못 재면 고치는 법을 싣는다(의도 맞추기와 같은 글)"
grep -qF "2. \`git branch -m '<branch: 줄의 이름>'\`" "$SD/skills/intent-sync/SKILL.md" && ok "의도 맞추기도 브랜치 이름을 따옴표로 한 인자로 넘긴다(짝)" || no "의도 맞추기의 git branch -m 이 따옴표 없이 남았다"

# 들어가는 줄 · 절차 글
S36="$(awk '/^### 3.6 /{f=1;next} /^### 4\. /{f=0} f' "$CB/SKILL.md" | tr '\n' ' ' | tr -s ' ')"
[ -n "$S36" ] && ok "진입 3.6(양성 대조): 절을 떴다" || no "진입 3.6 절을 뜨지 못했다"
assert_contains "$S36" 'references/state-file.md' "AC1: 진입 3.6 이 판결 뒤에 읽을 파일(state-file.md)을 가리킨다"
assert_not_contains "$(awk '/^### 2\. /{f=1;next} /^### 3\. /{f=0} f' "$CB/SKILL.md")" 'worktree-entry.md' "AC1: 진입 2 에는 가리키는 줄이 없다(위 단언의 짝 — 자리가 3.6 뒤다)"
SF="$CB/references/state-file.md"
MADE="$(awk '/^### 처음 만들 때/{f=1;next} /^### /{f=0} f' "$SF")"
FIRST="$(printf '%s\n' "$MADE" | awk 'NF{print;exit}')"
START_ROW="$(grep -F '| 시작 |' "$CB/SKILL.md")"
assert_contains "$FIRST" '판결이 `NEW` 면 상태 파일을 만들기 직전에' "AC1 · AC2: 워크트리 절차를 따르는 판결은 NEW 뿐이다"
assert_contains "$FIRST" 'worktree-entry.md' "AC1: 상태 파일 「처음 만들 때」 첫 줄이 워크트리 절차를 먼저 따르게 한다"
assert_contains "$(awk '/^### 상태 파일 본문의 절/{f=1;next} /^### /{f=0} f' "$SF")" '`## 워크트리 대기 줄`' "AC4: 상태 파일 본문 절 목록에 워크트리 대기 줄이 있다"
# 의도 맞추기 기록으로 시작한 진입은 워크트리를 다시 묻지 않는다(사용자 결정 2026-12-19) — 「언제」 표 · 「처음 만들 때」
# 두 자리가 같은 줄에서 기록 진입 셋을 「따르지 않는다」 로 말하고, 본문 흐름 표의 시작 행은 기록으로 시작하지 않았을 때만 읽게 한다.
# 한 자리라도 빠지면 그 자리를 읽은 모델이 다시 묻는다.
REC_SKIP='`NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 기록을 경로로 받은 `NEW`'
rs_n=0
printf '%s\n' "$START_ROW" | grep -qF '판결이 `NEW` 고 기록으로 시작하지 않았으면 상태 파일을 만들기 직전에 `worktree-entry.md`' && rs_n=$((rs_n + 1))
for rs_sc in "$(awk '/^## 언제/{f=1;next} f&&/^## /{exit} f' "$WE")" "$MADE"; do
  printf '%s\n' "$rs_sc" | grep -F -- "$REC_SKIP" | grep -qF '따르지 않는다' && rs_n=$((rs_n + 1))
done
assert_eq "$rs_n" "3" "기록 진입: 흐름 표 시작 행 · 「언제」 표 · 「처음 만들 때」 가 모두 기록으로 시작한 진입은 워크트리 절차를 따르지 않는다고 말한다"
WEF="$(tr '\n' ' ' < "$WE" | tr -s ' ')"
assert_contains "$WEF" '| `RESUME` · `LEGACY` | 따르지 않는다' "AC2: RESUME · LEGACY 는 워크트리를 묻지 않는다"
assert_contains "$WEF" '`EnterWorktree` 도구가 없어도 아래 판정 펜스는 돈다 — 판결이 `ASK` 인데 도구가 없으면 질문을 띄우지 않고 맨 아래 「현재 디렉토리에서 · 도구 없음」 으로 간다.' "AC2 · 2차 F: 도구가 없어도 판정을 먼저 돌고, ASK 일 때만 도구 없음 갈래로 간다"
assert_not_contains "$WEF" '도구가 없으면 아래 펜스를 돌리지 않고' "2차 F: 도구가 없으면 판정 없이 «부재» 를 적던 옛 문장이 없다(양성 짝: 위 단언)"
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
for lit in '1 이 실패하면 2 로 가지 않고' '1 이 실패한 채 2 를 돌리면 지금 checkout 의 브랜치 이름이 바뀐다' '2 가 실패하면 사유를 보이고 멈춘다'; do
  assert_contains "$(tr '\n' ' ' < "$SD/skills/intent-sync/SKILL.md" | tr -s ' ')" "$lit" "의도 맞추기도 만들기가 실패하면 지금 브랜치의 이름을 바꾸지 않는다(짝): ${lit}"
done
assert_not_contains "$MAKE" '같은 줄을 다시 부른다' "2차 D: 같은 줄(seed 경로)을 다시 부르라던 옛 안내가 없다(양성 짝: 위 단언)"
assert_contains "$(awk '/^### 처음 만들 때/{f=1;next} /^### /{f=0} f' "$SF" | tr '\n' ' ' | tr -s ' ')" '「만들고 시작」 4' "2차 D: 상태 파일을 만든 뒤 이어 가는 줄을 낸다고 「처음 만들 때」 가 가리킨다"
FIN="$CB/references/finishing.md"
STEPA="$(awk '/^### Step A — /{f=1;next} /^### /{f=0} f' "$FIN" | tr '\n' ' ' | tr -s ' ')"
[ -n "$STEPA" ] && ok "Step A(양성 대조): 절을 떴다" || no "Step A 절을 뜨지 못했다"
assert_contains "$STEPA" 'state 본문 `## 워크트리 대기 줄` 의 줄을 audit `## 5. 프로세스 로그` 에 글자 그대로 옮겨 씁니다' "AC4: Step A 4 가 워크트리 대기 줄을 audit §5 로 옮긴다(Step A 절 안에서)"

finish

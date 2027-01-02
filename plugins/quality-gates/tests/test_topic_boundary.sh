#!/usr/bin/env bash
# test_topic_boundary.sh — scripts/resolve-topic.sh (설계 §6.2, AC3·AC4·AC5·AC15·AC16).
#
# 각 케이스는 mktemp 아래 **일회용 git 리포**를 세운다 — 실제 리포에서 fixture git 실행 금지.
# 합성 토픽 픽스처 F1–F8(F5b 포함 9개) + 양성 대조 + 조립·nkeys 정합 케이스가 이 락의 이빨이다.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
RT="$PLUGIN_ROOT/scripts/resolve-topic.sh"
CT="$PLUGIN_ROOT/scripts/combine-tips.sh"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

KEY='docs/x-design.md#pr1'
REPO=""
cleanup() { cd / && rm -rf "$REPO"; }

# 기준선은 origin/HEAD 가 가리키는 ref 하나다. 이 픽스처의 기본 브랜치는 로컬 main 이라
# 부를 때마다 origin/main 을 main 에 맞추고 origin/HEAD 를 그리로 둔다.
sync_base() {   # 이미 맞으면 ref 를 건드리지 않는다(ref 이동 · 훅 실행 없음)
  local m; m=$(git rev-parse --verify --quiet refs/heads/main) || return 0
  [ "$(git rev-parse --verify --quiet refs/remotes/origin/main)" = "$m" ] \
    || git update-ref refs/remotes/origin/main "$m"
  [ "$(git symbolic-ref --quiet refs/remotes/origin/HEAD)" = refs/remotes/origin/main ] \
    || git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
}
rt() { sync_base; bash "$RT" "$@"; }

# 견본: 빈 리포 + main 두 커밋(둘째가 $KEY 의 선언 대상 경로). 파일에서 한 번 짓고 끝나면 지운다.
# AC16 은 선언이 가리키는 경로가 실재해야 "ok" 로 간다 — $KEY 의 경로
# (docs/x-design.md) 를 여기서 만들어 두지 않으면 F1·F2·F3 의 "status: ok"
# 기대치가 원리적으로 도달 불가능해진다(모든 브랜치가 이 커밋의 후손이라
# working tree 에 상속된다).
_TB_TEMPLATE=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1
trap 'rm -rf "$_TB_TEMPLATE"' EXIT
( cd "$_TB_TEMPLATE" || exit 1
  git init -q .
  git config user.email t@t.test; git config user.name tester
  git checkout -q -b main
  echo r0 > f.txt; git add f.txt; git commit -qm r0
  mkdir -p docs; echo '# design' > docs/x-design.md
  git add docs/x-design.md; git commit -qm "add design doc"
) || exit 1

new_repo() {   # 견본을 새 자리에 복사한다(빈 리포 + main 두 커밋). CWD = 리포
  REPO=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1
  cp -R "$_TB_TEMPLATE/." "$REPO/" || exit 1
  cd "$REPO" || exit 1
  sync_base
}

# ── 준비물 사본 격리: 한 사본에 더한 커밋이 다음 사본에 없고, 사본의 .git 이 견본 경로를 담지 않는다 ──
#    견본 경로는 두 꼴(받은 꼴 · 링크를 푼 실제 경로 — macOS 의 /var/folders → /private/var/folders)로 찾는다.
case_new_repo_copies_are_isolated() {
  new_repo
  echo iso > iso.txt; git add iso.txt; git commit -qm iso
  local sha; sha=$(git rev-parse HEAD)
  cleanup
  new_repo
  assert_eq "$(git rev-list --count HEAD 2>/dev/null)" "2" "사본 격리: 새 사본은 main 두 커밋 레포다(양의 짝)"
  git cat-file -e "$sha" 2>/dev/null
  assert_eq "$?" "1" "사본 격리: 앞 사본에 더한 커밋이 새 사본에 없다"
  local real; real=$(cd "$_TB_TEMPLATE" && pwd -P)
  assert_eq "$({ grep -rlF "$_TB_TEMPLATE" .git; grep -rlF "$real" .git; } | grep -c .)" "0" \
    "사본 격리: 새 사본의 .git 에 견본 경로가 없다(두 꼴 모두)"
  cleanup
}

case_git_refusal_is_told_in_gits_words() {
  new_repo
  local plain how where want out rc sub sha
  sha=$(git rev-parse HEAD)
  plain=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$plain" ] || exit 1
  for how in "GIT_TEST_ASSUME_DIFFERENT_OWNER=1|$REPO|dubious ownership" "LC_ALL=C|$plain|not a git repository"; do
    where="${how#*|}"; want="${where#*|}"; where="${where%%|*}"
    for sub in "resolve $KEY" "resolve $KEY --seal $sha" detect; do   # 인자에 공백이 없다 — 나눠 넘긴다
      out=$(cd "$where" && env LC_ALL=C GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 "${how%%|*}" bash "$RT" $sub 2>/dev/null); rc=$?
      assert_eq "$rc:$(field status "$out")" "0:base-unresolved" "${sub}: git 이 거부하면 base-unresolved (${want})"
      assert_contains "$(field reason "$out")" "$want" "${sub}: git 이 댄 까닭이 reason 에 있다 (${want})"
      assert_eq "$(printf '%s\n' "$out" | grep -vcE '^[a-z_]+: ')" "0" "${sub}: 출력은 key: value 줄뿐이다 (${want})"
    done
  done
  rm -rf "$plain"; cleanup
}

decl_commit() {   # <파일> <내용> <메시지> — 토픽 선언 트레일러를 단 커밋
  echo "$2" > "$1"; git add "$1"
  git commit -qm "$3

Spec: $KEY"
}

# detect 출력 4줄 계약 — 총 줄 수와 «그 넷의 키가 고정 넷뿐임»을 함께 잰다.
# 총 줄 수만 세면 떠돌이 줄(예: 빈 Spec: 값이 sort -u 로 topic_key 값에 개행째 섞여
# 들어와 실제로는 5줄인데 우연히 4로 셀 수 있는 경우)를 놓친다 — 두 단언을 묶는다.
assert_detect_shape() {   # <out> <label>
  local out="$1" label="$2"
  assert_eq "$(printf '%s\n' "$out" | grep -c .)" "4" "$label: 정확히 4줄"
  assert_eq "$(printf '%s\n' "$out" | grep -vcE '^(topic_key|status|reason|base_ref): ')" "0" \
    "$label: 4줄 모두 지정된 키 중 하나다(떠돌이 줄 없음)"
}

# ── F1: 형제 브랜치 둘이 같은 토픽을 선언 → 한 집합 (AC3) ──────────────────
case_f1_two_siblings() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  git checkout -q topicA
  git checkout -q -b noise "$R"; echo n > n.txt; git add n.txt; git commit -qm "noise (선언 없음)"
  git checkout -q topicA
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "F1 status: ok"
  assert_eq "$(field declared "$out")" "2" "F1 선언 커밋 2"
  assert_grep "$(field branches "$out")" 'topicA' "F1 branches 에 topicA"
  assert_grep "$(field branches "$out")" 'topicB' "F1 branches 에 topicB"
  assert_eq "$(field branches "$out" | tr ',' '\n' | grep -c .)" "2" "F1 branches 가 정확히 2개다"
  assert_not_grep "$(field branches "$out")" 'noise' "F1 선언 없는 noise 브랜치는 branches 에 없다"
  cleanup
}

# ── F2: 구성원 하나가 머지됨 + ref 살아 있음 → 기준선 · in_base 공시 (AC4 재정의) ──
#    머지된 topicA 의 선언은 판정 대상이 아니라 기준선이다 — 구성원은 아직 base 에 안 든
#    topicB 뿐이고, 머지된 선언의 수가 in_base 로 나온다(재결정 P23).
case_f2_merged_ref_alive() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main
  git merge -q --no-ff -m "merge topicA" topicA     # ref 는 그대로 둔다
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "F2 status: ok"
  assert_eq "$(field declared "$out")" "2" "F2 선언 커밋 2(C 전체)"
  assert_eq "$(field in_base "$out")" "1" "F2 base 에 든 선언 1 이 in_base 로 공시된다"
  assert_eq "$(field branches "$out")" "topicB" "F2 구성원은 topicB 뿐 — 머지된 topicA 는 기준선"
  assert_eq "$(field boundary "$out")" "$R" "F2 경계 = topicB 의 분기점"
  assert_eq "$(field commits "$out")" "1" "F2 T = topicB 의 커밋 하나"
  cleanup
}

# ── F3: 구성원 하나가 머지되고 ref 도 삭제됨 → 같은 답 (AC4 재정의) ────────────
case_f3_merged_ref_deleted() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main
  git merge -q --no-ff -m "merge topicA" topicA
  git branch -q -D topicA
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "F3 status: ok"
  assert_eq "$(field in_base "$out")" "1" "F3 in_base 1"
  assert_eq "$(field branches "$out")" "topicB" "F3 구성원은 topicB 뿐 — merged: 구성원이 없다"
  assert_eq "$(field boundary "$out")" "$R" "F3 경계 = topicB 의 분기점"
  cleanup
}

# ── F5: 조각은 서로 다른 토픽이다 (D1.4) ────────────────────────────────────
case_f5_fragment_discriminates() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  echo b1 > b.txt; git add b.txt
  git commit -qm "b1

Spec: docs/x-design.md#pr2"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field declared "$out")" "1" "F5 #pr1 질의가 #pr2 를 매치하지 않는다"
  local out2; out2=$(rt resolve 'docs/x-design.md')
  assert_eq "$(field status "$out2")" "no-declaration" "F5 맨 경로 질의는 조각을 매치하지 않는다"
  cleanup
}

# ── F5b: 조각 하나가 다른 조각의 리터럴 접두일 때도 구분돼야 한다 ───────────
#    #pr1 과 #pr2 는 끝 글자부터 다르므로 접두 관계가 아니다 — 끝 앵커를 빼도
#    이 둘로는 충돌을 못 만든다(F5 는 이 축을 재지 못한다). #pr1 은 #pr10 의
#    리터럴 접두다 — 끝 앵커가 실제로 막아야 하는 충돌은 이 모양이다.
case_f5b_prefix_fragment_collision() {
  new_repo
  git checkout -q -b topicA
  echo a1 > a.txt; git add a.txt
  git commit -qm "a1

Spec: docs/x-design.md#pr1"
  echo b1 > b.txt; git add b.txt
  git commit -qm "b1

Spec: docs/x-design.md#pr10"
  local out; out=$(rt resolve 'docs/x-design.md#pr1')
  assert_eq "$(field declared "$out")" "1" "F5b #pr1 질의가 #pr10 을 매치하지 않는다"
  local out2; out2=$(rt resolve 'docs/x-design.md#pr10')
  assert_eq "$(field declared "$out2")" "1" "F5b #pr10 질의는 자기 자신만 매치한다"
  cleanup
}

# ── F6: 트레일러는 있는데 가리키는 경로가 실재하지 않음 (AC16) ──────────────
case_f6_path_absent() {
  new_repo
  git checkout -q -b topicA
  echo a1 > a.txt; git add a.txt
  git commit -qm "a1

Spec: docs/nonexistent-design.md#pr1"
  local out; out=$(rt resolve 'docs/nonexistent-design.md#pr1')
  assert_eq "$(field status "$out")" "declaration-invalid" "F6 경로 부재 → declaration-invalid"
  assert_grep "$(field reason "$out")" '.' "F6 사유가 비어 있지 않다"
  cleanup
}

# ── path 체크는 repo-root-relative 다 ──────────
#    cwd-relative 검사(`[ -e "$path" ]`)는 하위 디렉터리에서 부르면
#    거짓 declaration-invalid 를 낸다. 다른 모든 케이스는 cwd == repo root 라서
#    이 차이를 구분 못 한다 — 이 케이스만 cwd != repo root 를 만들어 구분한다.
case_path_check_is_repo_root_relative() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  mkdir -p sub/dir; cd sub/dir
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "하위 디렉터리에서 호출해도 declared path 는 repo-root 기준으로 resolve 된다"
  cleanup
}

# ── F1 의 경계 (AC5) — 형제 둘의 fork 가 같으므로 경계 = 분기점 ─────────────
case_f1_boundary() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  git checkout -q topicA
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field boundary "$out")" "$R" "F1 경계 = 두 fork 의 merge-base = 분기점"
  assert_eq "$(field commits "$out")" "2" "F1 |T| = 2"
  cleanup
}

# ── 키의 선언이 전부 base 에 있다 → no-declaration (§6.2.2 3단계) ──────────────
case_all_declared_in_base() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main
  echo r2 >> f.txt; git commit -qam r2
  git merge -q --no-ff -m "merge topicA" topicA
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "no-declaration" "선언 전부 base: status: no-declaration"
  assert_grep "$(field reason "$out")" 'already in base_ref' "reason 이 base 에 들었음을 적는다"
  assert_eq "$(field declared "$out")" "1" "declared 는 C 전체(1)"
  assert_eq "$(field in_base "$out")" "1" "in_base 1"
  local rc; rt commits "$KEY" >/dev/null 2>&1; rc=$?
  assert_eq "$rc" "3" "commits 는 status≠ok 이면 exit 3(그대로)"
  cleanup
}

# ── C_live 원소가 어느 살아 있는 ref 에도 없다 → 고아 (§6.2.2 3단계) ────────────
case_orphan_tag_only() {
  new_repo
  git checkout -q --detach HEAD; decl_commit t.txt t1 "t1 (태그에만)"
  git tag only-tag
  git checkout -q main
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "declaration-invalid" "태그에만 있는 선언: declaration-invalid"
  assert_grep "$(field reason "$out")" '^orphan declaration commit' "reason 이 고아를 이름 붙인다"
  assert_eq "$(field in_base "$out")" "0" "고아는 base 에 없다(in_base 0)"
  cleanup
}

# ── F4: 선언 없는 조상 커밋도 브랜치 소속으로 들어온다 (§6.2.2) ─────────────
#    R→A→B 에서 B 에만 트레일러를 붙여도 A 가 T 에 들어야 한다. 안 그러면
#    A 의 회귀가 선재 결함으로 숨는다.
case_f4_undeclared_ancestor_included() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA
  echo a1 > a.txt; git add a.txt; git commit -qm "a1 (선언 없음)"
  decl_commit b.txt b1 "b1"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field boundary "$out")" "$R" "F4 경계 = 브랜치 분기점(선언 커밋이 아니다)"
  assert_eq "$(field commits "$out")" "2" "F4 선언 없는 조상 a1 도 T 에 든다"
  local cs; cs=$(rt commits "$KEY")
  assert_eq "$(printf '%s\n' "$cs" | grep -c .)" "2" "F4 commits 서브커맨드도 2줄"
  cleanup
}

# ── F7: 토픽 커밋 집합이 서로 다른 토픽 키를 함께 담음 (AC16) ───────────────
case_f7_mixed_keys_in_T() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  echo b1 > b.txt; git add b.txt
  git commit -qm "b1

Spec: docs/x-design.md#pr2"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "declaration-invalid" "F7 한 집합에 두 토픽 키 → declaration-invalid"
  local cout crc
  cout=$(rt commits "$KEY" 2>/dev/null); crc=$?
  assert_eq "$crc" "3" "F7 status != ok 이면 commits 는 exit 3 (fail-closed)"
  assert_eq "$cout" "" "F7 commits 가 stdout 에 아무것도 내지 않는다"
  cleanup
}

# ── nkeys 추출 정합: 소문자 spec: 트레일러는 거짓 declaration-invalid 를 안 낸다 ──
#    짝: 진짜 트레일러의 다른 키는 declaration-invalid 로 잡는다 — case_f7_mixed_keys_in_T.
#    트레일러 atom(`%(trailers:key=Spec,valueonly)`)은 키를 대소문자 무시로 매치하므로
#    이 케이스에서 nkeys=2 로 부풀려 거짓 declaration-invalid 를 낸다. --grep 계열
#    (대소문자 구분)은 안 낸다.
case_nkeys_lowercase_trailer_no_false_positive() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  echo b1 > b.txt; git add b.txt
  git commit -qm "b1

spec: docs/other.md#zz"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "nkeys: 소문자 spec: 트레일러는 declaration-invalid 를 유발하지 않는다"
  cleanup
}

# ── F8: 끝점 = 봉인을 «먼저 넣고» 극대원소 (AC6) ────────────────────────────
#    스택 A→B 에서 현재 체크아웃이 A 면 tip(A) 는 tip(B) 의 조상이라 극대원소가
#    아니다 — 「끝점 중 현재 브랜치 것을 치환」할 자리가 없다. 봉인을 먼저 넣으면
#    그 자신이 극대원소로 선다.
case_f8_seal_first_then_maximal() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  local TIPA; TIPA=$(git rev-parse HEAD)
  git checkout -q -b topicB; decl_commit b.txt b1 "b1"
  local TIPB; TIPB=$(git rev-parse HEAD)
  git checkout -q topicA
  # 봉인 커밋을 손으로 만든다 — 이 케이스는 resolve-topic.sh 만 잰다(seal-worktree.sh 에
  # 기대지 않는다).
  local SEAL; SEAL=$(git commit-tree "$TIPA^{tree}" -p "$TIPA" -m seal)

  local out0; out0=$(rt resolve "$KEY")
  assert_not_contains "$(field tips "$out0")" "$TIPA" "F8 --seal 없으면 tip(A) 는 극대원소가 아니라 빠진다"
  assert_contains "$(field tips "$out0")" "$TIPB" "F8 tip(B) 는 끝점이다"

  local out1; out1=$(rt resolve "$KEY" --seal "$SEAL")
  assert_contains "$(field tips "$out1")" "$SEAL" "F8 봉인을 먼저 넣으면 끝점에 든다"
  assert_not_contains "$(field tips "$out1")" "$TIPA" "F8 tip(A) 는 여전히 빠진다(조상이므로)"

  # ── 합성 봉인 커밋은 tips 의 끝점이지만 commits 의 원소가 아니다 ──
  #    ref 없는 합성 커밋이 「토픽 커밋」으로 세이면 GC 뒤 사라질 SHA 가 clean 튜플에
  #    낀다. tips 는 그대로 봉인을 담아야 한다(§6.2.4) — commits 만 뺀다.
  local cout1; cout1=$(rt commits "$KEY" --seal "$SEAL")
  assert_not_contains "$cout1" "$SEAL" "F8 commits 는 봉인 SHA 를 포함하지 않는다(합성 커밋 제외)"
  assert_contains "$cout1" "$TIPB" "F8 commits 는 여전히 실제 토픽 커밋(tip B)을 포함한다"
  cleanup
}

# ── 봉인의 부모가 토픽 안 — seal_on_topic: yes (D1 disclosure) ──────────────
case_seal_on_topic_yes() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"
  local TIPA; TIPA=$(git rev-parse HEAD)
  local SEAL; SEAL=$(git commit-tree "$TIPA^{tree}" -p "$TIPA" -m seal)
  local out; out=$(rt resolve "$KEY" --seal "$SEAL")
  assert_eq "$(field status "$out")" "ok" "봉인-토픽안: status: ok"
  assert_eq "$(field seal_on_topic "$out")" "yes" "봉인-토픽안: seal_on_topic: yes(봉인의 부모가 B_t 구성원)"
  assert_contains "$(field tips "$out")" "$SEAL" "봉인-토픽안: tips 에 봉인 SHA 가 있다"
  cleanup
}

# ── 봉인의 부모가 토픽 밖 — seal_on_topic: no · status: ok · 오염 없음 ──────
#    `$MAXIMAL`(끝점 = tips ∪ 봉인)에서 T·nkeys 를 뽑고 봉인을 사후에
#    `grep -v -x -F` 로만 걷어내면 봉인의 부모(outside 브랜치)가
#    끌고 온 조상 커밋은 그 후처리로 못 잡는다. `$BR_TIPS`(브랜치 집합 자체) 에서
#    뽑으면 outside 브랜치가 애초에 B_t 밖이라 안 들어온다.
case_seal_off_topic_excludes_commits() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"
  local TIPA; TIPA=$(git rev-parse HEAD)
  git checkout -q -b outside "$R"
  echo o1 > o.txt; git add o.txt; git commit -qm "o1 (선언 없음, 토픽 밖)"
  local OUTSIDE_TIP; OUTSIDE_TIP=$(git rev-parse HEAD)
  git checkout -q topicA
  local SEAL; SEAL=$(git commit-tree "$OUTSIDE_TIP^{tree}" -p "$OUTSIDE_TIP" -m seal)

  local out; out=$(rt resolve "$KEY" --seal "$SEAL")
  assert_eq "$(field status "$out")" "ok" "봉인-토픽밖: status: ok(진행하되 공시일 뿐 막지 않는다)"
  assert_eq "$(field seal_on_topic "$out")" "no" "봉인-토픽밖: seal_on_topic: no"
  assert_contains "$(field tips "$out")" "$SEAL" "봉인-토픽밖: tips 는 여전히 봉인 SHA 를 담는다(끝점 자격은 유지)"

  local cs; cs=$(rt commits "$KEY" --seal "$SEAL")
  assert_eq "$(printf '%s\n' "$cs" | grep -c .)" "1" "봉인-토픽밖: commits 는 정확히 1개 — 토픽 자신의 커밋만"
  assert_contains "$cs" "$TIPA" "봉인-토픽밖: commits 에 topicA 자신의 커밋(TIPA)이 있다"
  assert_not_contains "$cs" "$OUTSIDE_TIP" "봉인-토픽밖: commits 에 outside 브랜치의 커밋이 없다(오염 없음)"
  cleanup
}

# ── 끝점 순서 결정론: «발견 순서» 와 무관해야 한다 ──────────────────────────
#    같은 스크립트를 두 번 부르는 것으로는 못 잰다 — 리포가 안 바뀌면 정규화가
#    없어도 같은 답이 나온다. 브랜치를 개명하면 SHA 는 그대로인 채
#    `git for-each-ref` 열거 순서가 바뀌므로, 그때도 같은 순서여야 한다.
case_tips_order_deterministic() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b zzz "$R"; decl_commit z.txt z "z"
  git checkout -q -b aaa "$R"; decl_commit a.txt a "a"
  git checkout -q -b mmm "$R"; decl_commit m.txt m "m"
  git checkout -q main
  local o1; o1=$(field tips "$(rt resolve "$KEY")")
  git branch -m zzz b_zzz; git branch -m aaa y_aaa; git branch -m mmm a_mmm
  local o2; o2=$(field tips "$(rt resolve "$KEY")")
  assert_eq "$o2" "$o1" "브랜치 개명으로 발견 순서가 바뀌어도 tips 순서가 같다"
  assert_eq "$(printf '%s' "$o1" | tr ',' '\n' | grep -c .)" "3" "끝점 3개"
  cleanup
}

# ── 선언이 아예 없는 리포 ───────────────────────────────────────────────────
case_no_declaration() {
  new_repo
  git checkout -q -b topicA
  echo a1 > a.txt; git add a.txt; git commit -qm "a1 (선언 없음)"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "no-declaration" "선언 0 → no-declaration"
  assert_eq "$(field declared "$out")" "0" "declared: 0"
  local cout crc
  cout=$(rt commits "$KEY" 2>/dev/null); crc=$?
  assert_eq "$crc" "3" "no-declaration 이면 commits 는 exit 3 (fail-closed)"
  assert_eq "$cout" "" "no-declaration 이면 commits 가 stdout 에 아무것도 내지 않는다"
  cleanup
}

# ── B1: 원격-전용 미머지 구성원도 1단계가 받는다 (D2 재결정, §8) ────────────
#    선언 발견(C)은 `--all` 로 원격-추적 ref 까지 보는데 1단계가 `refs/heads` 만 보면
#    비대칭이 생겨 이 구성원이 고아(declaration-invalid)로 떨어진다. `git clone` 은
#    로컬에 main 만 만들므로 이것이 신선한 clone·CI 체크아웃의 기본 상태다.
case_remote_only_unmerged_member() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"
  local TIPA; TIPA=$(git rev-parse HEAD)
  git update-ref refs/remotes/origin/topicA "$TIPA"
  git checkout -q main
  git branch -q -D topicA
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "원격-전용 미머지 구성원: status: ok(orphan 이 아니다)"
  assert_grep "$(field branches "$out")" 'origin/topicA' "원격-전용 미머지 구성원: branches 에 원격-추적 이름이 있다"
  cleanup
}

# ── B1: 로컬 브랜치와 그 원격-추적 대응이 같은 커밋 → 구성원 한 번만 ────────
case_local_and_remote_same_commit_dedup() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"
  local TIPA; TIPA=$(git rev-parse HEAD)
  git update-ref refs/remotes/origin/topicA "$TIPA"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "로컬+원격 같은 커밋: status: ok"
  assert_eq "$(field branches "$out" | tr ',' '\n' | grep -c .)" "1" "로컬+원격 같은 커밋: branches 에 구성원이 한 번만"
  assert_eq "$(field branches "$out")" "topicA" "로컬+원격 같은 커밋: 로컬 이름이 이긴다(사전순으로 먼저 스캔됨)"
  cleanup
}

# ── 출력 계약: 11키가 «항상» 나온다 (in_base 가 다섯째 키) ─────────────────────
case_eleven_keys_always() {
  new_repo
  local out; out=$(rt resolve "$KEY")
  local n; n=$(printf '%s\n' "$out" | grep -cE '^[a-z_]+:')
  assert_eq "$n" "11" "선언 0 인 리포에서도 11키 전부 emit"
  assert_eq "$(printf '%s\n' "$out" | sed -n '5p')" "in_base: 0" "다섯째 줄이 in_base — 선언 0 이면 0"
  assert_eq "$(field seal_on_topic "$out")" "-" "--seal 없으면 seal_on_topic: -"
  local rc; rt resolve "$KEY" >/dev/null 2>&1; rc=$?
  assert_eq "$rc" "0" "정상 경로 exit 0"
  cleanup
}

# ── 합치기 정상: 겹치지 않는 두 끝점 → 트리 하나 (AC6) ─────────────────────
case_combine_clean() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"; local TA; TA=$(git rev-parse HEAD)
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"; local TB; TB=$(git rev-parse HEAD)
  local out; out=$(bash "$CT" "$TA" "$TB")
  assert_eq "$(field status "$out")" "ok" "합치기 정상 → status: ok"
  assert_eq "$(field steps "$out")" "1" "끝점 둘 → merge-tree 1회"
  assert_grep "$(field tree "$out")" '^[0-9a-f]{40}$' "트리 OID 한 개"
  # 합친 트리가 양쪽 파일을 다 갖는다
  local names; names=$(git ls-tree -r --name-only "$(field tree "$out")")
  assert_grep "$names" '^a\.txt$' "합친 트리에 a.txt"
  assert_grep "$names" '^b\.txt$' "합친 트리에 b.txt"
  assert_grep "$(field intermediates "$out")" '^[0-9a-f]{40}$' "중간 커밋 SHA 가 나온다"
  cleanup
}

# ── 합치기 충돌: status · 충돌 파일 · 귀속 (AC7) ────────────────────────────
case_combine_conflict() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit f.txt AAA "a"; local TA; TA=$(git rev-parse HEAD)
  git checkout -q -b topicB "$R"; decl_commit f.txt BBB "b"; local TB; TB=$(git rev-parse HEAD)
  local out; out=$(bash "$CT" "$TA" "$TB")
  assert_eq "$(field status "$out")" "merge-conflict" "충돌 → status: merge-conflict"
  assert_eq "$(field tree "$out")" "-" "충돌이면 트리를 내지 않는다"
  assert_eq "$(field conflicts "$out")" "f.txt" "충돌 파일 목록"
  assert_eq "$(field failed_at "$out")" "$TB" "충돌을 일으킨 구성원이 귀속된다(순차의 이득)"
  cleanup
}

# ── 끝점 하나 · 나쁜 입력 ───────────────────────────────────────────────────
case_combine_edges() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"; local TA; TA=$(git rev-parse HEAD)
  local out; out=$(bash "$CT" "$TA")
  assert_eq "$(field status "$out")" "ok" "끝점 하나도 정상"
  assert_eq "$(field steps "$out")" "0" "끝점 하나 → merge-tree 0회"
  assert_eq "$(field tree "$out")" "$(git rev-parse "$TA^{tree}")" "끝점 하나면 그 트리 그대로"
  assert_eq "$(field intermediates "$out")" "-" "중간 커밋 없음"

  local out2; out2=$(bash "$CT" "deadbeefdeadbeefdeadbeefdeadbeefdeadbeef")
  assert_eq "$(field status "$out2")" "bad-input" "없는 커밋 → bad-input"
  local out3; out3=$(bash "$CT")
  assert_eq "$(field status "$out3")" "bad-input" "인자 0 → bad-input"

  local n; n=$(printf '%s\n' "$out3" | grep -cE '^[a-z_]+:')
  assert_eq "$n" "6" "bad-input 에서도 6키 전부 emit"
  cleanup
}

# ── 합치기 정상: 끝점 셋 → 누적기가 진짜 자란다 (AC6, 순차 2+ 스텝) ─────────
#    두-끝점 케이스만으로는 sequential accumulation 자체(스텝이
#    누적되는지, N-1 회 도는지)가 안 잠긴다. 형제 셋을 겹치지 않게 붙여
#    steps: N-1 과 intermediates 개수·트리에 세 파일 전부를 확인한다.
case_combine_three_clean() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"; local TA; TA=$(git rev-parse HEAD)
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"; local TB; TB=$(git rev-parse HEAD)
  git checkout -q -b topicC "$R"; decl_commit c.txt c1 "c1"; local TC; TC=$(git rev-parse HEAD)
  local out; out=$(bash "$CT" "$TA" "$TB" "$TC")
  assert_eq "$(field status "$out")" "ok" "끝점 셋 합치기 → status: ok"
  assert_eq "$(field steps "$out")" "2" "끝점 셋 → merge-tree 2회(N-1) — 누적이 실제로 돈다"
  local inter; inter=$(field intermediates "$out")
  assert_eq "$(printf '%s' "$inter" | tr ',' '\n' | grep -c .)" "2" "중간 커밋 2개(스텝마다 하나)"
  assert_grep "$inter" '^[0-9a-f]{40},[0-9a-f]{40}$' "중간 커밋 둘 다 40-hex SHA"
  local names; names=$(git ls-tree -r --name-only "$(field tree "$out")")
  assert_grep "$names" '^a\.txt$' "합친 트리에 a.txt(1차 누적)"
  assert_grep "$names" '^b\.txt$' "합친 트리에 b.txt(1차 누적)"
  assert_grep "$names" '^c\.txt$' "합친 트리에 c.txt(2차 누적 — 누적기가 앞 결과를 버리지 않는다)"
  cleanup
}

# ── 합치기 충돌 — 셋 중 «둘째»에서 충돌 (귀속이 "마지막 인자" 함정을 피함) ──
#    끝점 둘짜리 충돌 케이스는 failed_at 이 유일하게 tip2 (=
#    마지막 인자) 값 하나만 취할 수 있어, 「진짜 실패한 스텝의 tip」과
#    「그냥 마지막 인자」를 구분 못 한다. 셋째 끝점(TC, 무관)을 더해
#    첫 스텝(acc=TA, tip=TB)에서 충돌시키면 failed_at 이 TB(끝에서 둘째)여야
#    하고 TC(마지막 인자)여서는 안 된다 — 이 비대칭이 귀속을 정말 잠근다.
case_combine_three_conflict_attribution() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit f.txt AAA "a"; local TA; TA=$(git rev-parse HEAD)
  git checkout -q -b topicB "$R"; decl_commit f.txt BBB "b"; local TB; TB=$(git rev-parse HEAD)
  git checkout -q -b topicC "$R"; decl_commit c.txt c1 "c1"; local TC; TC=$(git rev-parse HEAD)
  local out; out=$(bash "$CT" "$TA" "$TB" "$TC")
  assert_eq "$(field status "$out")" "merge-conflict" "셋 중 첫 스텝(TA·TB)이 충돌 → status: merge-conflict"
  assert_eq "$(field steps "$out")" "1" "충돌은 첫 merge-tree 호출(acc=TA, tip=TB)에서 남 — steps: 1"
  assert_eq "$(field failed_at "$out")" "$TB" "귀속은 실제로 충돌시킨 tip(TB) — 「마지막 인자」가 아니다"
  assert_not_contains "$(field failed_at "$out")" "$TC" "failed_at 이 마지막 인자(TC)가 아님을 명시적으로 못박는다"
  cleanup
}

# ── 조립: resolve 의 tips(콤마) 를 combine 이 실제로 받는다(공백) ────────
#    두 스크립트가 실제로 물리는지(이음매)를 잰다 — 콤마 → 공백 변환은 두 스크립트
#    헤더 어디에도 적혀 있지 않다.
case_resolve_tips_feed_combine() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA "$R"; decl_commit a.txt a1 "a1"
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  git checkout -q -b topicC "$R"; decl_commit c.txt c1 "c1"
  git checkout -q topicA
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "조립: resolve 가 status ok 를 낸다(전제 확인)"
  local cout; cout=$(bash "$CT" $(field tips "$out" | tr ',' ' '))
  assert_eq "$(field status "$cout")" "ok" "조립: resolve 의 tips(콤마) 를 combine(공백 인자) 이 받는다"
  local names; names=$(git ls-tree -r --name-only "$(field tree "$cout")")
  assert_grep "$names" '^a\.txt$' "조립: 합친 트리에 a.txt(구성원 A)"
  assert_grep "$names" '^b\.txt$' "조립: 합친 트리에 b.txt(구성원 B)"
  assert_grep "$names" '^c\.txt$' "조립: 합친 트리에 c.txt(구성원 C)"
  cleanup
}

# ── 로컬-이름 우선 dedupe 가 정렬 순서에 기댄다 — 순서를 기본값에 맡기지 않는다 ──
case_for_each_ref_sort_pinned() {
  local got
  got=$(grep -n 'for-each-ref' "$RT" | grep -vE '^[0-9]+:[[:space:]]*#')
  assert_eq "$(printf '%s\n' "$got" | grep -c .)" "1" "for-each-ref 호출은 한 곳이다"
  assert_grep "$got" '--sort=refname ' "그 호출이 같은 줄에 --sort=refname 을 싣는다"
  assert_not_grep "$got" '--sort=-' "역순(--sort=-…)이 아니다"
}

# ── base 원격 ref · origin/HEAD 는 선언을 «담아도» 구성원이 아니다 ─────────
#    `%(refname:short)` 는 refs/remotes/origin/HEAD 를 `origin` 으로 찍는다. 다만
#    main · origin/main · origin/HEAD 는 같은 tip 이라 tip 중복 제거가 사전순으로 먼저 스캔된
#    `main` 하나만 남긴다 — 첫 검사(base_ref 의 조상인 ref 를 뺀다)를 지우는 변이에서 이 락은
#    `main` 으로 발화한다.
case_base_remote_ref_never_member() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main; git merge -q --no-ff topicA -m "merge topicA"
  git update-ref refs/remotes/origin/main HEAD
  git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
  git checkout -q -b topicB "$R"; decl_commit b.txt b1 "b1"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "base 원격 ref 가 선언 커밋을 담아도 status: ok"
  assert_eq "$(field base_ref "$out")" "refs/remotes/origin/main" "base_ref 는 origin/HEAD 가 가리키는 refs/remotes/origin/main"
  assert_not_grep "$(field branches "$out")" '(^|,)(origin|origin/HEAD|origin/main|main)(,|$)' \
    "origin/HEAD(=origin) · origin/main · main 은 구성원이 아니다"
  assert_grep "$(field branches "$out")" '(^|,)topicB(,|$)' "살아 있는 구성원 topicB 는 있다(양의 짝)"
  assert_eq "$(field in_base "$out")" "1" "머지된 topicA 의 선언은 in_base 로 공시된다(양의 짝)"
  cleanup
}

# ── base_ref 는 전체 이름 — 로컬 브랜치 · 태그 `origin/main` 이 토픽 끝에 있어도 기준선이 바뀌지 않는다 ──
case_local_branch_named_origin_main() {
  local kind out0 out1
  for kind in branch tag; do
    new_repo
    git checkout -q -b topicA; decl_commit a.txt a1 "a1"
    out0=$(rt resolve "$KEY" 2>/dev/null)
    case "$kind" in
      branch) git branch -q origin/main HEAD ;;
      tag)    git tag origin/main HEAD ;;
    esac
    assert_eq "$(git rev-parse --verify --quiet origin/main 2>/dev/null)" "$(git rev-parse HEAD)" \
      "양성 대조($kind): 짧은 이름 origin/main 은 토픽 끝으로 풀린다"
    out1=$(rt resolve "$KEY" 2>/dev/null)
    assert_eq "$(field status "$out0")" "ok" "양의 짝($kind): 심기 전 status: ok"
    assert_eq "$(field in_base "$out0")" "0" "양의 짝($kind): 심기 전 in_base 0"
    assert_eq "$(field status "$out1")" "ok" "$kind origin/main 이 있어도 status: ok"
    assert_eq "$(field in_base "$out1")" "$(field in_base "$out0")" "$kind origin/main 이 있어도 in_base 가 같다"
    assert_eq "$(field boundary "$out1")" "$(field boundary "$out0")" "$kind origin/main 이 있어도 boundary 가 같다"
    assert_eq "$(git rev-parse --verify --quiet "$(field base_ref "$out1")")" "$(git rev-parse refs/remotes/origin/main)" \
      "$kind origin/main 이 있어도 base_ref 는 원격 추적 커밋"
    cleanup
  done
}

# ── detect: 현재 브랜치가 base 위에 얹은 커밋의 트레일러 → 토픽 키 ────────────
case_detect_statuses() {
  new_repo
  local R out; R=$(git rev-parse HEAD)
  git checkout -q -b plain; echo p > p.txt; git add p.txt; git commit -qm plain
  out=$(rt detect)
  assert_eq "$(field status "$out")" "no-declaration" "detect: 선언 없음"
  assert_eq "$(field topic_key "$out")" "-" "detect: 선언 없으면 topic_key: -"
  assert_detect_shape "$out" "detect(no-declaration)"
  git checkout -q -b late "$R"; echo u > u.txt; git add u.txt; git commit -qm "undeclared first"
  decl_commit l.txt l1 "declared later"
  out=$(rt detect)
  assert_eq "$(field status "$out")" "ok" "detect: 뒤 커밋에만 트레일러 → ok"
  assert_eq "$(field topic_key "$out")" "$KEY" "detect: topic_key 는 트레일러 값 전체(조각 포함)"
  assert_detect_shape "$out" "detect(ok)"
  git checkout -q -b stacked "$R"; decl_commit s1.txt s1 "s1"
  git commit -q --allow-empty -m "s2

Spec: docs/x-design.md#pr2"
  out=$(rt detect)
  assert_eq "$(field status "$out")" "declaration-invalid" "detect: 한 브랜치에 키 둘 → declaration-invalid"
  assert_grep "$(field reason "$out")" '2 distinct' "detect: reason 이 키 수를 적는다"
  assert_eq "$(field topic_key "$out")" "-" "detect: 키가 둘이면 topic_key: -"
  assert_detect_shape "$out" "detect(declaration-invalid)"
  git checkout -q --detach HEAD
  out=$(rt detect)
  assert_eq "$(field status "$out")" "base-unresolved" "detect: detached HEAD → base-unresolved"
  assert_eq "$(field reason "$out")" "resolve-baseline.sh degraded (detached)" "detect: reason 이 기준선 사유를 싣는다"
  assert_detect_shape "$out" "detect(base-unresolved)"
  git checkout -q main; git symbolic-ref --delete refs/remotes/origin/HEAD
  out=$(bash "$RT" resolve "$KEY" 2>/dev/null)
  assert_eq "$(field reason "$out")" "resolve-baseline.sh degraded (no-default-branch)" "resolve: origin/HEAD 없음 → reason 이 no-default-branch"
  cleanup
}

# ── detect: 값이 빈 Spec: 트레일러는 키로 세지 않는다 ──────────────
#    `--cleanup=verbatim` 으로 트레일러 뒤 공백을 보존해 `Spec: `(값 없음) 줄을 만든다.
#    sort -u 는 빈 문자열을 진짜 키보다 앞에 두므로, 빈 값을 거르지 않으면 그것이
#    topic_key 자리에 개행째 섞여 들어가고 진짜 키가 5번째 줄로 떠돈다.
case_detect_empty_spec_value_excluded() {
  new_repo
  local R; R=$(git rev-parse HEAD)
  git checkout -q -b withblank "$R"
  git commit -q --cleanup=verbatim --allow-empty -m "blank spec

Spec: "
  decl_commit real.txt r1 "real key"
  local out; out=$(rt detect)
  assert_eq "$(field status "$out")" "ok" "detect: 빈 Spec: 값과 진짜 키 하나 → ok(빈 값은 무시)"
  assert_eq "$(field topic_key "$out")" "$KEY" "detect: topic_key 는 진짜 키(빈 값이 앞자리를 차지하지 않는다)"
  assert_detect_shape "$out" "detect(빈 Spec 값 배제)"
  cleanup
}

case_detect_ignores_base_history() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main; git merge -q --no-ff topicA -m "merge topicA"
  git checkout -q -b next; echo n > n.txt; git add n.txt; git commit -qm "next (선언 없음)"
  assert_eq "$(field status "$(rt detect)")" "no-declaration" \
    "detect: base 에 이미 든 앞 토픽의 트레일러는 세지 않는다"
  cleanup
}

case_detect_lowercase_trailer_ignored() {
  new_repo
  git checkout -q -b low; echo l > l.txt; git add l.txt
  git commit -qm "low

spec: $KEY"
  assert_eq "$(field status "$(rt detect)")" "no-declaration" \
    "detect: 소문자 spec: 는 선언이 아니다(nkeys 와 같은 계열)"
  cleanup
}

case_detect_usage() {
  new_repo
  local rc; rt detect extra >/dev/null 2>&1; rc=$?
  assert_eq "$rc" "2" "detect 는 인자를 받지 않는다(exit 2)"
  cleanup
}

# ── 머지 뒤 base 에서 딴 무관 브랜치는 구성원이 아니다 (재결정 P23) ────
case_unrelated_after_merge_not_member() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main; git merge -q --no-ff -m "merge topicA" topicA
  git branch -q -D topicA
  git checkout -q -b unrelated; echo u > u.txt; git add u.txt; git commit -qm "u (선언 없음)"
  git update-ref refs/remotes/origin/other "$(git rev-parse HEAD)"
  git checkout -q main; git checkout -q -b topicB2; decl_commit b2.txt b2 "b2 — 같은 키 후속"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "같은 키 후속: status: ok"
  assert_eq "$(field branches "$out")" "topicB2" "구성원은 topicB2 뿐 — unrelated · origin/other 는 아니다"
  assert_eq "$(field in_base "$out")" "1" "머지된 앞 조각은 in_base 1"
  assert_eq "$(field commits "$out")" "1" "T = topicB2 의 커밋 하나"
  cleanup
}

# ── 머지 뒤 쌓인 main 이력이 리뷰 대상에 흡수되지 않는다 ────────────
case_n1_main_history_not_absorbed() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q -b topicB; decl_commit b.txt b1 "b1 — A 위에 쌓은 스택"
  git checkout -q main; git merge -q --no-ff -m "merge topicA" topicA
  local i; for i in 1 2 3 4 5; do echo "m$i" > "m$i.txt"; git add "m$i.txt"; git commit -qm "main m$i"; done
  git checkout -q topicB; git merge -q --no-edit main      # 스택 뒤 조각이 main 을 merge 로 최신화
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "N1: status: ok"
  assert_eq "$(field branches "$out")" "topicB" "N1: 구성원 topicB 뿐"
  assert_eq "$(field boundary "$out")" "$(git rev-parse main)" "N1: 경계 = 방금 최신화한 main"
  assert_eq "$(git diff --name-only "$(field boundary "$out")" topicB)" "b.txt" \
    "N1: 경계..topicB 의 변경은 b.txt 뿐 — main 이력 · 머지된 A 없음"
  cleanup
}

# ── 중첩 머지(git-flow)에서 구성원이 넓어지지 않는다 ─────────────────
case_n2_nested_merge_not_expanded() {
  new_repo
  git checkout -q -b develop
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q develop; git merge -q --no-ff -m "merge topicA into develop" topicA
  echo x > x.txt; git add x.txt; git commit -qm "develop x (무관)"
  git checkout -q main; git merge -q --no-ff -m "merge develop" develop
  git branch -q -D topicA
  git checkout -q develop; echo y > y.txt; git add y.txt; git commit -qm "develop y (무관, 머지 뒤)"
  git checkout -q main; git checkout -q -b topicB2; decl_commit b2.txt b2 "b2 — 같은 키 후속"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "N2: status: ok"
  assert_eq "$(field branches "$out")" "topicB2" "N2: 구성원 topicB2 뿐 — develop 은 아니다"
  assert_eq "$(field commits "$out")" "1" "N2: T = topicB2 의 커밋 하나(develop 의 x · y 없음)"
  cleanup
}

# ── 알려진 한계 기록(§15-12): squash 로 든 앞 조각은 ref 가 살아 있으면 여전히 구성원 ──
case_squash_front_still_member() {
  new_repo
  git checkout -q -b topicA; decl_commit a.txt a1 "a1"
  git checkout -q main; git merge -q --squash topicA; git commit -qm "squash topicA"
  git checkout -q -b topicB2; decl_commit b2.txt b2 "b2 — 같은 키 후속"
  local out; out=$(rt resolve "$KEY")
  assert_eq "$(field status "$out")" "ok" "squash: status: ok"
  assert_grep "$(field branches "$out")" '(^|,)topicA(,|$)' \
    "squash: 원래 커밋이 base 의 조상이 아니라 topicA 가 여전히 구성원이다(§15-12)"
  assert_eq "$(field in_base "$out")" "0" "squash: 원래 선언 커밋은 base 에 없다(in_base 0)"
  cleanup
}

# ── 옛 2단계(머지된 구성원) 기계가 되살아나지 않는다 — 위 회귀들의 원인 ──────────
case_no_merged_member_machinery() {
  local code; code=$(grep -vE '^[[:space:]]*#' "$RT")
  assert_eq "$(printf '%s\n' "$code" | grep -c -- '--ancestry-path')" "0" "코드에 --ancestry-path 가 없다"
  assert_eq "$(printf '%s\n' "$code" | grep -c 'merged:')" "0" "코드가 merged: 구성원을 만들지 않는다"
  assert_eq "$(printf '%s\n' "$code" | grep -c 'MERGED_MAINLINE')" "0" "머지된 구성원의 fork 보정이 없다"
  # 양의 짝 — 구성원 · 고아 루프가 C_LIVE 를 순회한다
  assert_eq "$(printf '%s\n' "$code" | grep -cE '^[[:space:]]*for c in \$C_LIVE; do$')" "2" \
    "C_LIVE 를 순회하는 루프가 둘(구성원 1단계 · 고아)"
}

# ── base-unresolved 이전 경로: in_base 는 «셀 수 없음»(-) 이지 0 이 아니다 ──
#    C 를 세기 전에 끝나는 경로(git 리포조차 아님)에서 IN_BASE 의 초기값이 그대로 나간다.
#    그 초기값을 0 으로 바꾸는 변이는 「선언이 base 에 없다」는 거짓 확답을 만든다 —
#    «셀 수 없음»과 «0»은 다른 사실이다(status 단언과 묶은 양의 짝).
case_base_unresolved_in_base_is_dash() {
  local nogit; nogit=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1
  local out; out=$(cd "$nogit" && rt resolve "$KEY")
  assert_eq "$(field status "$out")" "base-unresolved" "git 리포가 아님: status: base-unresolved"
  assert_eq "$(field in_base "$out")" "-" "git 리포가 아님: in_base 는 -(C 를 세기 전에 끝난다 — 0 이 아니다)"
  rm -rf "$nogit"
}

for c in case_f1_two_siblings case_f1_boundary case_f2_merged_ref_alive \
         case_all_declared_in_base case_orphan_tag_only case_f3_merged_ref_deleted \
         case_f4_undeclared_ancestor_included case_f5_fragment_discriminates \
         case_f5b_prefix_fragment_collision \
         case_f6_path_absent case_f7_mixed_keys_in_T \
         case_nkeys_lowercase_trailer_no_false_positive \
         case_f8_seal_first_then_maximal \
         case_seal_on_topic_yes case_seal_off_topic_excludes_commits \
         case_tips_order_deterministic case_path_check_is_repo_root_relative \
         case_no_declaration \
         case_remote_only_unmerged_member case_local_and_remote_same_commit_dedup \
         case_eleven_keys_always \
         case_combine_clean case_combine_conflict case_combine_edges \
         case_combine_three_clean case_combine_three_conflict_attribution \
         case_resolve_tips_feed_combine \
         case_for_each_ref_sort_pinned case_base_remote_ref_never_member \
         case_local_branch_named_origin_main \
         case_detect_statuses case_detect_ignores_base_history \
         case_detect_lowercase_trailer_ignored case_detect_usage \
         case_detect_empty_spec_value_excluded \
         case_unrelated_after_merge_not_member case_n1_main_history_not_absorbed \
         case_n2_nested_merge_not_expanded case_squash_front_still_member \
         case_no_merged_member_machinery case_base_unresolved_in_base_is_dash \
         case_new_repo_copies_are_isolated case_git_refusal_is_told_in_gits_words; do
  echo "== $c"; $c
done
finish

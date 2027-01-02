#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/* plugins/spec-distill/references/* plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/scripts/repo_defaults.py shared/settings/repo_defaults.py plugins/spec-distill/scripts/state_path.py plugins/spec-distill/scripts/single_roadmap.py
# roadmap-draft skill 글 · 커밋 펜스 락(AC6 · AC7 · AC8 · AC9 · AC11 · AC12 · AC13 · AC14).
# 정적 락이다 — 모델이 이 글을 실제로 따르는지는 재지 못한다. 커밋 펜스(roadmap-commit)만 뽑아 임시 저장소에서 돌린다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then   # 읽는 파일: roadmap-draft 글 + 부재 단언의 코퍼스(skill 글 · reference) + 판 · 변경 기록 · README + 커밋 펜스가 부르는 스크립트
  git -C "$ROOT" ls-files -- plugins/spec-distill/skills plugins/spec-distill/references
  printf '%s\n' plugins/spec-distill/README.md plugins/spec-distill/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json \
    plugins/spec-distill/scripts/repo_defaults.py shared/settings/repo_defaults.py \
    plugins/spec-distill/scripts/state_path.py plugins/spec-distill/scripts/single_roadmap.py
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
SK="$SD/skills/roadmap-draft/SKILL.md"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT

has() {    # has <파일> <리터럴>
  if grep -qF -- "$2" "$1" 2>/dev/null; then ok "${1#"$ROOT"/}: 「$2」"; else no "${1#"$ROOT"/}: 「$2」 가 없다"; fi
}
lacks() {  # lacks <파일> <리터럴> — 파일이 없으면 실패(공허한 통과를 막는다)
  if [ ! -f "$1" ]; then no "${1#"$ROOT"/}: 파일이 없다 — 부재 단언이 공허하다"; return; fi
  if grep -qF -- "$2" "$1"; then no "${1#"$ROOT"/}: 「$2」 가 있다"; else ok "${1#"$ROOT"/}: 「$2」 가 없다"; fi
}
lacks_all() {  # lacks_all <리터럴> — spec-distill 의 skill 글 · reference 전부(추적된 파일)
  local files hit
  files="$(git -C "$ROOT" ls-files -- plugins/spec-distill/skills plugins/spec-distill/references)"
  case "$files" in *"plugins/spec-distill/skills/roadmap-draft/SKILL.md"*) ok "코퍼스(양성 짝): skill 글 · reference $(printf '%s\n' "$files" | grep -c .)개에 roadmap-draft 가 든다" ;;
    *) no "코퍼스(양성 짝): roadmap-draft 가 코퍼스에 없다 — 부재 단언이 공허하다" ;; esac
  hit="$(git -C "$ROOT" grep -lF -- "$1" -- plugins/spec-distill/skills plugins/spec-distill/references)"
  assert_eq "$hit" "" "skill 글 · reference 어디에도 「$1」 가 없다"
}
fence() {  # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
nob() { no "$1"; printf '      출력: %s\n' "$2"; }

[ -f "$SK" ] && ok "roadmap-draft SKILL.md 가 있다" || no "roadmap-draft SKILL.md 가 없다"

# ── 진입 · 다시 불렀을 때(AC6) ─────────────────────────────────────────────────
has "$SK" 'python3 "$SD/scripts/roadmap_draft_entry.py" --brief'
has "$SK" '「그 표에서 이어 간다」 · 「표를 버리고 처음부터」'
# ── 읽기(AC7 · AC12) ───────────────────────────────────────────────────────────
has "$SK" '결과물 전문 · audit · 상태 파일과, 찾았으면 원자료를 읽은 뒤에 표를 제안한다'
for lit in '같은 세션에서 컨텍스트 쌓기에 이어 불렸어도 이 읽기부터 한다' '대화(조사 · 사용자 말)는 에픽 표를 짜는 보탬으로 쓴다' '대화에서 온 근거: <에픽 번호> — <한 줄>'; do
  has "$SK" "$lit"
done
lacks "$SK" '대화가 아니라 이 읽기부터'
# ── 나누기 전 확인(AC13) ───────────────────────────────────────────────────────
has "$SK" '에픽마다 고칠 자리를 코드에서 열어 확인하고, 경로 예약에 그 근거를 함께 적는다'  # Ruling: 옛 문장 그대로 — 「에픽마다 고칠 자리를 · 함께 적는다」 을 다른 테스트가 물지 않는다
has "$SK" '표의 경로 예약 칸에는 경로만 쓴다 — 스크립트가 그 칸을 경로 목록으로 읽는다'   # 근거를 칸에 넣으면 겹침 · 예약 밖 판정이 깨진다  # Ruling: 옛 문장 그대로 — 「표의 · — 스크립트가 그 칸을 경로 목록으로 읽는다」 을 다른 테스트가 물지 않는다
has "$SK" '근거는 표 아래에 에픽마다 한 줄로'
has "$SK" '펜스의 `<결과물 절대경로>` 자리에는 진입 단계 2 에서 푼 절대경로를 넣는다 — 생성기에 넘기는 레포 상대경로는 펜스가 git 에서 얻는다'   # Ruling: 옛 문장 그대로 — 둘째 규칙 「레포 상대경로는 펜스가 git 에서 얻는다」 를 다른 테스트가 물지 않는다
lacks "$SK" '`<file>`'
has "$SK" '다른 로드맵의 경로 예약과 겹치는지 본다 — 겹침은 막지 않고 알린다'
# ── 분해안 표 · 고치기(AC8) ────────────────────────────────────────────────────
has "$SK" 'python3 "$SD/scripts/roadmap_write.py" check --brief'
has "$SK" '고친 횟수: '
# 새 에픽 번호 — 표 아래 「번호는」 줄에서만 잰다(「그대로 둔다」 는 다른 줄에도 있다)
num_line="$(grep -E '^ +- 번호는 ' "$SK")"
assert_contains "$num_line" 'E<숫자>' "번호: 새 에픽은 E 로 매긴다"
assert_contains "$num_line" '그대로 둔다' "번호: 이미 도는 로드맵의 번호는 바꾸지 않는다"
lacks_all 'decompose_edits'
# ── 생성(AC14 · AC9) ───────────────────────────────────────────────────────────
has "$SK" 'roadmap_write.py" create --brief'
RD_FILES="$(git -C "$ROOT" ls-files 'plugins/spec-distill/skills/roadmap-draft/*')"
[ -n "$RD_FILES" ] && ok "roadmap-draft 추적 파일 $(printf '%s\n' "$RD_FILES" | grep -c .)개(양성 짝)" || no "roadmap-draft 추적 파일이 없다 — 아래 부재 단언이 공허하다"
for f in $RD_FILES; do lacks "$ROOT/$f" '다시 생성'; done
has "$SK" '실패해 표를 고친 뒤 다시 도는 것과 끊긴 뒤 이어 가며 도는 것은 같은 생성 기록 위에서 그 기록의 파일만 덮어쓴다'   # Ruling: 옛 문장 그대로 — 조건 「실패해 표를 고친 뒤」 를 다른 테스트가 물지 않는다(test_decompose_surface.sh 와 같은 글자)
# ── 커밋(AC10 의 커밋 몫) ─────────────────────────────────────────────────────
has "$SK" '<!-- roadmap-commit:begin -->'
has "$SK" 'docs(roadmap): '
# ── 되돌아가는 길(AC11) ────────────────────────────────────────────────────────
has "$SK" '§7 의 `분해됨` 줄을 지우는 것 하나뿐이다'  # Ruling: 옛 문장 그대로 — 「§7 의」 을 다른 테스트가 물지 않는다
has "$SK" '생성 기록의 파일 지우기 · 상태 파일의 두 절 비우기 · `분해됨` 줄 지우기를 한 커밋에 넣는다'   # Ruling: 옛 문장 그대로 — 한 커밋에 드는 앞 둘을 다른 테스트가 물지 않는다
has "$SK" '「spec 하나로」 · 그 결과물을 입력으로 새 `/spec-distill:context-build`'   # Ruling: 옛 글자 그대로 — 갈래가 부르는 명령을 다른 테스트가 물지 않는다

# ── 커밋 펜스 동작 — 펜스를 뽑아 임시 저장소에서 돌린다 ───────────────────────
PH='<결과물 절대경로>'
cf="$(fence "$SK" roadmap-commit)"
case "$cf" in *"BRIEF=\"$PH\""*) ok "전제: 커밋 펜스에 BRIEF 자리표" ;; *) no "전제: 커밋 펜스를 못 뽑았거나 BRIEF 자리표가 없다 — 아래 칸이 공허하다" ;; esac
STEM=docs/superpowers/interview/2026-10-15-t-interview
RREL=docs/superpowers/roadmaps/2026-10-15-t
mk() {   # mk <이름> <§7 첫 줄> [레포 설정 머리말 줄] → origin 을 가진 클론 · 기능 브랜치 · 커밋된 결과물 · audit · 상태 파일
  local o="$T/$1-origin.git" c="$T/$1"
  git init -q --bare -b main "$o"; git clone -q "$o" "$c" 2>/dev/null
  git -C "$c" config user.email t@t.t; git -C "$c" config user.name t; git -C "$c" config commit.gpgsign false
  if [ -n "${3:-}" ]; then printf -- '---\n%s\n---\n' "$3" > "$c/.devbrew.md"; git -C "$c" add -- .devbrew.md; fi
  git -C "$c" commit -q --allow-empty -m init; git -C "$c" push -q origin main 2>/dev/null
  git -C "$c" remote set-head origin main >/dev/null 2>&1
  git -C "$c" switch -q -c feature/x
  mkdir -p "$c/docs/superpowers/interview"
  printf -- '---\ntype: interview-brief\n---\n## 7. Next Action\n\n%s\n' "$2" > "$c/$STEM.md"
  printf '# audit\n' > "$c/$STEM.audit.md"
  printf '# state\n\n## 풀린 입력\n\nx\n' > "$c/$STEM.state.md"
  git -C "$c" add -- docs; git -C "$c" commit -q -m "docs(context): 결과물"
  printf '%s' "$c"
}
generated() {   # generated <클론> → 생성 뒤 꼴: 로드맵 폴더 · 상태 파일의 두 절, 결과물 · audit 은 커밋하지 않은 변경
  local c="$1"
  mkdir -p "$c/$RREL"; printf -- '---\ntype: roadmap\n---\n# 로드맵\n' > "$c/$RREL/roadmap.md"; printf '# R1\n' > "$c/$RREL/R1.md"
  printf '\n## 분해안\n\n| 번호 |\n\n고친 횟수: 0\n승인: 「승인」\n\n## 생성 기록\n\n- %s/roadmap.md\n' "$RREL" >> "$c/$STEM.state.md"
  printf 'dirty\n' >> "$c/$STEM.md"; printf 'dirty\n' >> "$c/$STEM.audit.md"
}
runc() { ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${cf//"$PH"/$1/$STEM.md}" 2>&1 ); }
files_of_head() { git -C "$1" show --name-only --pretty=format: HEAD | sed '/^$/d' | LC_ALL=C sort | tr '\n' ' '; }
nhead() { git -C "$1" rev-list --count HEAD; }
DEC="분해됨 — $RREL/roadmap.md"

# 1. 로드맵 폴더 + 상태 파일이 한 커밋에 · 결과물 · audit 은 그 커밋에 없고 stage 도 되지 않는다 · 제목이 docs(roadmap):
c="$(mk ok "$DEC")"; generated "$c"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "3" "커밋: 커밋이 하나 생겼다"
assert_eq "$(files_of_head "$c")" "$STEM.state.md $RREL/R1.md $RREL/roadmap.md " "커밋: 로드맵 폴더와 상태 파일이 한 커밋에 든다(결과물 · audit 은 없다)"
assert_eq "$(git -C "$c" log -1 --format=%s)" "docs(roadmap): 2026-10-15-t 로드맵 · 분해안" "커밋: 제목이 docs(roadmap): <로드맵 폴더 이름> 로드맵 · 분해안"
assert_eq "$(git -C "$c" diff --cached --name-only)" "" "커밋: 결과물 · audit 을 stage 하지 않는다"
assert_eq "$(git -C "$c" status --porcelain -- "$STEM.md" "$STEM.audit.md" | sed '/^$/d' | wc -l | tr -d ' ')" "2" "커밋: 결과물 · audit 의 변경은 커밋되지 않은 채 남는다"
assert_contains "$o" "[spec-distill] 로드맵 폴더 · 상태 파일을 커밋했다 — " "커밋: 성공 줄"
# §7 줄이 목록 · 코드 꼴이어도 같은 로드맵 폴더를 도출한다
c="$(mk code "- \`$DEC\`")"; generated "$c"
o="$(runc "$c")"
assert_eq "$(files_of_head "$c")" "$STEM.state.md $RREL/R1.md $RREL/roadmap.md " "커밋(§7 목록 · 코드 꼴): 로드맵 폴더와 상태 파일이 한 커밋에 든다"

# 2. 기본 브랜치 위면 커밋하지 않고 손 목록(로드맵 폴더 · 상태 파일)을 낸다
c="$(mk onmain "$DEC")"; git -C "$c" switch -q main; git -C "$c" merge -q --ff-only feature/x; generated "$c"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "2" "기본 브랜치: 커밋하지 않는다"
assert_eq "$(git -C "$c" diff --cached --name-only)" "" "기본 브랜치: 아무것도 stage 하지 않는다"
case "$o" in *"커밋하지 않았다 — 지금 기본 브랜치(main)에 있다. 확인한 뒤 직접 커밋하라: $c/$RREL · $c/$STEM.state.md"*) ok "기본 브랜치: 사유와 손 목록(로드맵 폴더 · 상태 파일)" ;;
  *) nob "기본 브랜치: 사유 · 손 목록이 없다" "$o" ;; esac

# 3. §7 의 분해됨 줄에 경로가 없으면 커밋하지 않는다 — 나눈 일이라 결과물 이름에서 폴더를 얻지 않는다(줄이 아예 없는 하나짜리는 test_finish_commit_roadmap.sh 3d)
c="$(mk nodec "분해됨 — ")"; generated "$c"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "2" "분해됨 줄에 경로 없음: 커밋하지 않는다"
assert_contains "$o" "커밋하지 않았다 — 결과물 §7 의 분해됨 줄에 로드맵 경로가 없다" "분해됨 줄에 경로 없음: 사유를 보인다"

# 4. §7 의 파일이 로드맵이 아니면(roadmap-check) 커밋하지 않는다
c="$(mk notrm "분해됨 — $RREL/R1.md")"; generated "$c"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "2" "로드맵 아님: 커밋하지 않는다"
assert_contains "$o" "로드맵 꼴인지 확인하지 못했거나 아니다" "로드맵 아님: 사유를 보인다"

# 5. 로드맵 폴더가 정해진 폴더 바로 아래가 아니면 커밋하지 않는다
c="$(mk wide "분해됨 — docs/x/roadmap.md")"; generated "$c"; mkdir -p "$c/docs/x"; printf -- '---\ntype: roadmap\n---\n' > "$c/docs/x/roadmap.md"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "2" "폴더 밖: 커밋하지 않는다"
assert_contains "$o" "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다" "폴더 밖: 사유를 보인다"

# 6. 끝내기 커밋에서 옮겨 온 로드맵 폴더 판정 — 이 판정은 이제 로드맵 잡기의 커밋 펜스에만 있다(AC5)
stated() {   # stated <클론> → 상태 파일에 두 절을 더해 커밋할 변경을 만든다(로드맵 폴더는 만들지 않는다)
  printf '\n## 분해안\n\n| 번호 |\n\n고친 횟수: 0\n' >> "$1/$STEM.state.md"
}
rmdir_at() {   # rmdir_at <클론> <레포 상대 폴더> → 그 자리에 로드맵 꼴 폴더
  mkdir -p "$1/$2"; printf -- '---\ntype: roadmap\n---\n# 로드맵\n' > "$1/$2/roadmap.md"; printf '# R1\n' > "$1/$2/R1.md"
}
refused_rd() {   # refused_rd <클론> <출력> <라벨> <사유 조각>
  assert_eq "$(nhead "$1")" "2" "$3: 커밋하지 않는다"
  assert_eq "$(git -C "$1" diff --cached --name-only)" "" "$3: 아무것도 stage 하지 않는다"
  case "$2" in *"커밋하지 않았다"*"$4"*"$STEM.state.md"*) ok "$3: 사유와 손 목록을 보인다" ;; *) nob "$3: 사유 · 손 목록이 없다" "$2" ;; esac
}
c="$(mk wide2 "분해됨 — docs/superpowers/roadmaps/roadmap.md")"; stated "$c"; rmdir_at "$c" docs/superpowers/roadmaps
o="$(runc "$c")"; refused_rd "$c" "$o" "roadmaps 폴더 자체" "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다"
c="$(mk dot "분해됨 — docs/superpowers/roadmaps/./roadmap.md")"; stated "$c"; rmdir_at "$c" "$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "폴더 이름 ." "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다"
c="$(mk case1 "분해됨 — docs/superpowers/Roadmaps/2026-10-15-t/roadmap.md")"; stated "$c"; rmdir_at "$c" "$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "대소문자(부모)" "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다"
assert_contains "$o" "대소문자만 다른 경로" "대소문자(부모): 해결자의 사유를 보인다"
c="$(mk case2 "분해됨 — docs/superpowers/roadmaps/2026-10-15-T/roadmap.md")"; stated "$c"; rmdir_at "$c" "$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "대소문자(폴더)" "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다"
assert_contains "$o" "대소문자만 다른 경로" "대소문자(폴더): 해결자의 사유를 보인다"
# 레포 설정 roadmaps_dir — 설정의 폴더가 기준이다
c="$(mk cfg-ok "분해됨 — plan/roadmaps/x/roadmap.md" 'roadmaps_dir: plan/roadmaps/')"; stated "$c"; rmdir_at "$c" plan/roadmaps/x
o="$(runc "$c")"
assert_eq "$(files_of_head "$c")" "$STEM.state.md plan/roadmaps/x/R1.md plan/roadmaps/x/roadmap.md " "설정 roadmaps_dir: 설정 폴더 아래 로드맵 폴더와 상태 파일이 한 커밋에"
c="$(mk cfg-def "$DEC" 'roadmaps_dir: plan/roadmaps/')"; stated "$c"; rmdir_at "$c" "$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "설정 roadmaps_dir · 기본 자리" "정해진 로드맵 폴더 바로 아래인지 확인하지 못했거나 아니다"
# 폴더가 없다 · 폴더가 아니다 · 비었다 · git 이 무시하는 파일뿐이다
c="$(mk gone "$DEC")"; stated "$c"
o="$(runc "$c")"; refused_rd "$c" "$o" "폴더 없음" "로드맵 폴더가 없거나 폴더가 아니다"
c="$(mk notdir "$DEC")"; stated "$c"; mkdir -p "$c/docs/superpowers/roadmaps"; printf 'f\n' > "$c/$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "폴더 아님" "로드맵 폴더가 없거나 폴더가 아니다"
c="$(mk empty "$DEC")"; stated "$c"; mkdir -p "$c/$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "빈 폴더" "로드맵 폴더에 커밋할 파일이 없다"
c="$(mk ignored "$DEC")"; stated "$c"; mkdir -p "$c/$RREL"; printf 'junk\n' > "$c/$RREL/.DS_Store"; printf '.DS_Store\n' >> "$c/.git/info/exclude"
o="$(runc "$c")"; refused_rd "$c" "$o" "무시 파일뿐인 폴더" "로드맵 폴더에 커밋할 파일이 없다"
# 보안 — 로드맵 폴더가 밖의 폴더로 가는 링크 · 끊긴 링크
c="$(mk link "$DEC")"; stated "$c"; mkdir -p "$T/outside-rm" "$c/docs/superpowers/roadmaps"; printf -- '---\ntype: roadmap\n---\n밖\n' > "$T/outside-rm/roadmap.md"
ln -s "$T/outside-rm" "$c/$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "보안: 링크" "링크"
assert_eq "$(tail -n 1 "$T/outside-rm/roadmap.md")" "밖" "보안: 링크 너머 파일은 그대로"
c="$(mk dangling "$DEC")"; stated "$c"; mkdir -p "$c/docs/superpowers/roadmaps"; ln -s "$T/no-such-dir" "$c/$RREL"
o="$(runc "$c")"; refused_rd "$c" "$o" "보안: 끊긴 링크" "$RREL"

# 끝내기 커밋에서 옮겨 온 도출 칸 — §7 절대경로 · §7 밖의 분해됨 줄 · 다른 cwd 레포 · 다른 이름의 로드맵
RD3="$STEM.state.md $RREL/R1.md $RREL/roadmap.md "
c="$(mk dec-abs "분해됨 — $T/dec-abs/$RREL/roadmap.md")"; generated "$c"
o="$(runc "$c")"
assert_eq "$(files_of_head "$c")" "$RD3" "커밋(§7 절대경로): 로드맵 폴더와 상태 파일이 한 커밋에 든다"
# (그 줄의 폴더 이름을 결과물 이름에서 얻는 폴더와 다르게 두어, 줄을 읽었으면 커밋되고 읽지 않았으면 폴더가 없게 한다)
c="$(mk outside7 "다음 단계로 간다.")"; generated "$c"; mv -- "$c/$RREL" "$c/$RREL-other"
printf -- '---\ntype: interview-brief\n---\n## 2. 제약\n\n%s\n\n## 7. Next Action\n\n다음 단계로 간다.\n' "분해됨 — $RREL-other/roadmap.md" > "$c/$STEM.md"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "2" "§7 밖의 분해됨 줄: 분해 신호가 아니다 — 커밋하지 않는다"
assert_contains "$o" "로드맵 폴더가 없거나 폴더가 아니다($c/$RREL)" "§7 밖의 분해됨 줄: 결과물 이름에서 얻은 폴더가 없다는 사유를 보인다"
# cwd 가 다른 레포(다른 interview_dir · 기본 브랜치 모름)여도 결과물 레포에 커밋하고 cwd 레포에는 커밋하지 않는다
c="$(mk elsewhere "$DEC")"; generated "$c"
x="$(mk cwdrepo "다음 단계로 간다." 'interview_dir: notes/')"; git -C "$x" remote set-head origin -d >/dev/null 2>&1
o="$( cd "$x" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "${cf//"$PH"/$c/$STEM.md}" 2>&1 )"
assert_eq "$(files_of_head "$c")" "$RD3" "다른 레포에서 돌림: 결과물 레포의 설정으로 로드맵 폴더와 상태 파일이 한 커밋에"
assert_eq "$(nhead "$x")" "2" "다른 레포에서 돌림: cwd 레포에는 커밋하지 않는다"
# 양의 짝 — 이름이 roadmap.md 가 아니어도 머리말 type: roadmap 이면 로드맵이다(끝내기 커밋에서 옮긴 칸 그대로 — roadmap-check 의 결함을 지켜본다)
c="$(mk othername "분해됨 — $RREL/plan.md")"; generated "$c"; mv -- "$c/$RREL/roadmap.md" "$c/$RREL/plan.md"
o="$(runc "$c")"
assert_eq "$(files_of_head "$c")" "$STEM.state.md $RREL/R1.md $RREL/plan.md " "다른 이름의 로드맵: 로드맵 폴더와 상태 파일이 한 커밋에"

# brief_rel_from_git — 생성 펜스(## 5.)의 BRIEF_REL 은 결과물의 레포 상대 경로를 git 에서 얻는다(의도 폴더 + 파일 이름으로 짓지 않는다).
# 생성기 · 해결자는 받은 인자를 적는 가짜로 바꾼다 — 재는 것은 펜스가 넘기는 --brief 하나다.
gf="$(awk '/^## 5\. 생성/{f=1;next} f&&/^## /{exit} f&&/^```bash$/{c=1;b="";next}
  f&&c&&/^```$/{c=0; if (index(b, "roadmap_write.py\" create")) {printf "%s", b; exit}; next} f&&c{b=b $0 "\n"}' "$SK")"
case "$gf" in *'BRIEF_REL="$(git -C "$(dirname -- "<결과물 절대경로>")" -c core.quotePath=false ls-files --full-name -- "<결과물 절대경로>")"'*) ok "brief_rel_from_git: 전제 — 생성 펜스를 뽑았고 BRIEF_REL 을 git 에서 얻는다" ;;
  *) no "brief_rel_from_git: 생성 펜스를 못 뽑았거나 BRIEF_REL 을 git 에서 얻지 않는다 — 아래 칸이 공허하다" ;; esac
assert_not_contains "$gf" '--layout' "생성 펜스는 형식 인자를 적지 않는다(말하지 않은 대화는 옛 형식이다)"
assert_not_contains "$gf" 'IDIR' "brief_rel_from_git: 생성 펜스에 의도 폴더 변수(IDIR)가 없다"
GSTUB="$T/gen-stub"; mkdir -p "$GSTUB/scripts"
printf '%s\n' 'import sys' 'print("docs/superpowers/roadmaps/")' > "$GSTUB/scripts/repo_defaults.py"
printf '%s\n' 'import os, sys' 'a = sys.argv[1:]' 'open(os.environ["GEN_OUT"], "w", encoding="utf-8").write(a[a.index("--brief") + 1] + "\n" + a[a.index("--audit") + 1] + "\n")' > "$GSTUB/scripts/roadmap_write.py"
gen_brief() {   # gen_brief <클론> <결과물 절대경로> → 「rc|생성기가 받은 --brief|--audit」
  local s="$gf" rc=0
  s="${s//<결과물 절대경로>/$2}"; s="${s//<주제 한 줄>/제목}"; s="${s//<승인 원문>/승인}"
  s="${s//<YYYY-MM-DD>-<주제 또는 주제-HHMM>\//2026-10-15-t/}"; s="${s//<YYYY-MM-DD>/2026-10-15}"
  rm -f "$T/gen.out"
  ( cd "$1" && GEN_OUT="$T/gen.out" CLAUDE_PLUGIN_ROOT="$GSTUB" bash -c "$s" ) >"$T/gen.log" 2>&1 || rc=$?
  printf '%s|%s' "$rc" "$(tr '\n' '|' 2>/dev/null < "$T/gen.out")"
}
c="$(mk genold "$DEC")"
assert_eq "$(gen_brief "$c" "$c/$STEM.md")" "0|$STEM.md|$STEM.audit.md|" "brief_rel_from_git: 옛 폴더의 옛 꼴 결과물 — 레포 상대 경로 그대로"
NSTEM=docs/superpowers/intent/2026-11-24-t-context
mkdir -p "$c/docs/superpowers/intent"; for s in .md .audit.md .state.md; do cp "$c/$STEM$s" "$c/$NSTEM$s"; done
git -C "$c" add -- docs; git -C "$c" commit -q -m new-form
assert_eq "$(gen_brief "$c" "$c/$NSTEM.md")" "0|$NSTEM.md|$NSTEM.audit.md|" "brief_rel_from_git: 새 폴더의 새 꼴 결과물 — 레포 상대 경로 그대로"
assert_eq "$(gen_brief "$c/docs" "$c/$NSTEM.md")" "0|$NSTEM.md|$NSTEM.audit.md|" "brief_rel_from_git: cwd 가 하위 폴더여도 레포 루트 기준 경로"
# 영어가 아닌 글자가 든 의도 폴더 — git 의 core.quotePath 기본값은 0x80 이상 바이트를 따옴표 · 8진 이스케이프로 감싼다.
# 그 글자가 그대로 생성기에 가면 없는 경로다. 레포 설정에서 quotePath 를 켜 두어 사용자 설정과 무관하게 잰다.
KSTEM="docs/의도 폴더/2026-11-24-t-context"
mkdir -p "$c/docs/의도 폴더"; for s in .md .audit.md .state.md; do cp "$c/$STEM$s" "$c/$KSTEM$s"; done
git -C "$c" config core.quotePath true
git -C "$c" add -- docs; git -C "$c" commit -q -m korean-folder
assert_eq "$(gen_brief "$c" "$c/$KSTEM.md")" "0|$KSTEM.md|$KSTEM.audit.md|" "brief_rel_from_git: 영어가 아닌 글자 · 빈칸이 든 의도 폴더도 레포 상대 경로를 글자 그대로 넘긴다"
printf 'x\n' > "$c/docs/superpowers/intent/untracked-context.md"
r="$(gen_brief "$c" "$c/docs/superpowers/intent/untracked-context.md")"
assert_eq "$r" "1|" "brief_rel_from_git: 추적되지 않는 결과물이면 생성기를 부르지 않고 멈춘다"
assert_contains "$(cat "$T/gen.log")" "결과물의 레포 상대경로를 git 에서 얻지 못했다" "brief_rel_from_git: 그 사유를 보인다"

# 커밋 뒤 끊겨 다시 부른 로드맵 잡기 — 이미 커밋된 로드맵이면 새 커밋 없이 그 사실을 낸다(상태 파일 · 로드맵 폴더가 그대로일 때만)
c="$(mk again "$DEC")"; generated "$c"; runc "$c" >/dev/null; o="$(runc "$c")"
assert_eq "$(nhead "$c")" "3" "다시 돌린 커밋 펜스: 새 커밋이 생기지 않는다"
assert_contains "$o" "[spec-distill] 로드맵 폴더 · 상태 파일은 이미 커밋돼 있다 — " "다시 돌린 커밋 펜스: 이미 커밋됐다는 줄을 낸다"
assert_not_contains "$o" "커밋이 실패했다" "다시 돌린 커밋 펜스: 실패 줄을 내지 않는다"
# 양의 짝 — 상태 파일만 바뀌면 새 커밋이 생긴다(「이미 커밋」 이 모든 재실행을 삼키지 않는다)
c="$(mk again-state "$DEC")"; generated "$c"; runc "$c" >/dev/null
awk '{print} /^고친 횟수: /{print "승인: 「다시」"}' "$c/$STEM.state.md" > "$c/state.tmp" && mv -- "$c/state.tmp" "$c/$STEM.state.md"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "4" "상태 파일만 바뀜: 새 커밋이 생긴다"
assert_contains "$o" "[spec-distill] 로드맵 폴더 · 상태 파일을 커밋했다 — " "상태 파일만 바뀜: 커밋했다 줄을 낸다"
# 양의 짝 — 로드맵 폴더에 추적 안 된 새 파일이 생기면 새 커밋이 생기고 그 파일이 든다
c="$(mk again-new "$DEC")"; generated "$c"; runc "$c" >/dev/null
printf '# R2\n' > "$c/$RREL/R2.md"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "4" "추적 안 된 새 파일: 새 커밋이 생긴다"
assert_eq "$(files_of_head "$c")" "$RREL/R2.md " "추적 안 된 새 파일: 그 커밋에 새 파일이 든다"
# 사용자 설정 status.showUntrackedFiles=no 에서도 같다 — 추적 안 된 새 파일을 놓치지 않는다
c="$(mk again-new-no "$DEC")"; generated "$c"; runc "$c" >/dev/null
git -C "$c" config status.showUntrackedFiles no
printf '# R2\n' > "$c/$RREL/R2.md"
o="$(runc "$c")"
assert_eq "$(nhead "$c")" "4" "표시 설정 no · 추적 안 된 새 파일: 새 커밋이 생긴다"
assert_contains "$o" "[spec-distill] 로드맵 폴더 · 상태 파일을 커밋했다 — " "표시 설정 no · 추적 안 된 새 파일: 커밋했다 줄을 낸다"
assert_eq "$(files_of_head "$c")" "$RREL/R2.md " "표시 설정 no · 추적 안 된 새 파일: 그 커밋에 새 파일이 든다"
# 상태 파일이 인덱스에서 빠지고 git 이 무시하면 「이미 커밋」 을 내지 않는다
c="$(mk again-ign "$DEC")"; generated "$c"; runc "$c" >/dev/null
git -C "$c" rm -q --cached -- "$STEM.state.md"; git -C "$c" commit -q -m drop; printf '%s\n' "$STEM.state.md" >> "$c/.git/info/exclude"
o="$(runc "$c")"
assert_not_contains "$o" "이미 커밋돼 있다" "무시된 상태 파일: 이미 커밋됐다고 하지 않는다"

# AC19 — 판 · 변경 기록 · README
ver=$(python3 -I -c 'import json,sys;print(json.load(open(sys.argv[1],encoding="utf-8"))["version"])' "$SD/.claude-plugin/plugin.json")
if python3 -I -c 'import sys; sys.exit(0 if tuple(int(x) for x in sys.argv[1].split(".")) >= (9, 0, 0) else 1)' "$ver" 2>/dev/null; then ok "AC19: 판이 9.0.0 이상이다(판 번호는 묶지 않는다 — 9.0.0 의 내용은 CHANGELOG 9.0.0 절이 지킨다)"; else no "AC19: 판이 9.0.0 보다 낮다: ${ver}"; fi
OLD1="request-""framing"; OLD2="pm-""interview"
sec=$(awk '/^## \[9\.0\.0\]/{f=1;print;next} f&&/^## \[/{exit} f' "$SD/CHANGELOG.md")
if printf '%s' "$sec" | grep -qF "$OLD1" && printf '%s' "$sec" | grep -qF "$OLD2"; then ok "AC19: 9.0.0 절이 두 옛 이름을 싣는다"; else no "AC19: 9.0.0 절에 옛 이름이 없다"; fi
if printf '%s' "$sec" | grep -qF '옛 명령 줄'; then ok "AC19: 옛 명령 줄이 돌지 않음을 적는다"; else no "AC19: 옛 명령 줄이 돌지 않음을 적지 않았다"; fi
has "$SD/README.md" '9.0.0 에서 호출 이름이 바뀌었다'
has "$SD/README.md" 'CHANGELOG.md'
has "$SD/README.md" '/spec-distill:roadmap-draft'

# AC10 — 나누지 않은 일의 끝 안내(brainstorming 줄을 내는 걸음 블록)에 /compact · /new · 새 세션 안내가 없다. 블록만 잘라 잰다(파일 전체가 아니다).
blk="$(awk '/^  [0-9]+\. 나누지 않은 일의 다음 단계 줄을 낸다/{f=1} f&&/^- \*\*결과물에서 모자란 것을/{exit} f' "$SK")"
if printf '%s' "$blk" | grep -qF '다음 단계 줄' && printf '%s' "$blk" | grep -qF '턴을 끝낸다'; then ok "AC10: 그 걸음 블록을 잘랐다(공허 방지 — 블록이 비지 않았다)"; else no "AC10: 그 걸음 블록을 자르지 못했다 — 부재 단언이 공허하다"; fi
assert_contains "$blk" '그 줄을 입력하라고 알리고 턴을 끝낸다' "AC10(양성 짝): 끝 안내는 「그 줄을 입력하라고 알리고 턴을 끝낸다」"
assert_contains "$blk" '같은 턴에서 brainstorming 을 부르지 않는다' "AC10(양성 짝): 같은 턴에 brainstorming 을 부르지 않는 규칙은 남는다"
assert_not_contains "$blk" '/compact' "AC10: 끝 안내에 /compact 가 없다"
assert_not_contains "$blk" '/new' "AC10: 끝 안내에 /new 가 없다"
assert_not_contains "$blk" '새 세션' "AC10: 끝 안내에 「새 세션」 안내가 없다"

finish

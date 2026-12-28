# 커밋에 든 링크인 과제 파일을 재는 테스트들이 함께 source 하는 도우미. team_repo.sh 를 먼저 source 하고 repo_copy 를 부른 뒤에 쓴다.
# source 하면 E1 · E3 · R1 과 fail_step · step · back · swap · lnk · why_of · received_e1 이 생긴다.
E1="$TM/jobs/E1"; E3="$TM/jobs/E3"; R1=implement-plan-1-1.md
fail_step() { no "걸음 실패: $1"; }
step() {  # git 은 고리 링크 아래의 옛 파일을 볼 때 경고를 낸다 — 실패했을 때만 보인다
  { g add -A && g commit -qm "$1" && g push -q -f origin HEAD && g fetch -q origin; } 2> "$T/step.err" || fail_step "$1: $(cat "$T/step.err")"
}
back() {  # back <커밋> — 지금 브랜치를 그 커밋으로 되돌려 올린다(임시 레포). 고리 링크는 git 이 경고를 내서 먼저 푼다
  find "${W:?}/${RD:?}" -type l -exec unlink {} \;
  g reset -q --hard "$1" && g push -q -f origin HEAD && g fetch -q origin || fail_step "되돌리기 $1"
}
swap() {  # swap <레포 상대 경로> <옛 글> <새 글> — 한 번 나오는 글을 바꾼다. 없거나 둘이면 실패
  python3 - "$W/$1" "$2" "$3" <<'PY' || fail_step "swap $1"
import sys
path, old, new = sys.argv[1:4]
text = open(path, encoding="utf-8", newline="").read()
if text.count(old) != 1:
    sys.exit("바꿀 글이 한 번 나오지 않는다: %r" % old)
open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))
PY
}

lnk() {  # lnk <레포 상대 경로> <모양> — 그 파일(폴더)을 그 모양의 링크로 바꾼다. 원래 것은 멀쩡한 링크면 real-<이름> 이 되고 아니면 레포 밖으로 나간다
  local f="${W:?}/${1:?}" d b; d="$(dirname "$f")"; b="$(basename "$f")"
  if [ "$2" = "ok" ]; then mv "$f" "$d/real-$b"; else mv "$f" "$(mktemp -d "${T:?}/away.XXXXXX")/"; fi
  case "$2" in
    ok) ln -s "real-$b" "$f" ;;
    dang) ln -s nowhere.md "$f" ;;
    loop) ln -s "$b" "$f" ;;
    flat) echo x > "$d/flat.txt"; ln -s flat.txt/x "$f" ;;
    away) ln -s /nonexistent-devbrew/x "$f" ;;
  esac
}
why_of() {
  case "$1" in
    ok) echo "" ;;
    dang) echo "가리키는 파일이 없는 링크" ;;
    loop) echo "Too many levels of symbolic links" ;;
    flat) echo "Not a directory" ;;
    away) echo "레포 밖을 가리키는 링크" ;;
  esac
}

received_e1() {  # received_e1 — feature/tm-e1 에서 E1 을 설계 승인 · 계획 검토 · 결과 받음까지 보낸다(구현 끝)
  g checkout -q -b feature/tm-e1 main
  put "$E1/design.md" "$(printf -- '---\ntype: design\njob: E1\n---\n\n# 링크 픽스처 설계\n\n### §1 자리\n\n읽는다.\n\n## 번호 대조\n\n| 번호 | 처리 | 자리 · 이유 |\n|---|---|---|\n| C1 · S1 | 반영 | §1 |\n\n## Acceptance Criteria\n\n- AC1: 링크를 읽는다\n\n## 미룸\n\n| 항목 | 이유 | 받는 곳 |\n|---|---|---|\n| 넘길 일 | 이유 | E3 |')"
  g commit -qm "설계" && approved "spec 승인" E1 - - 2026-11-20 || fail_step "설계 승인"
  put "$E1/plan-1.md" "$(printf '# 링크 픽스처 계획\n\n### Task 1: 읽기\n\nAC1 을 만든다.')"
  g commit -qm "계획" && approved "계획 검토" E1 1 - 2026-11-21 && push_br feature/tm-e1 || fail_step "계획 검토"
  finish_attempt 1 "AC1: 구현됨 — src/e1/a1.txt" || fail_step "시도 1"
  assert_eq "$(rcheck --job E1 --result "$R1")" "0" "바탕: 결과 대조가 지난다"
  decide E1 "$(grep '^- 결과 받음 · ' "$T/c.txt")" && step "받음 줄"
}

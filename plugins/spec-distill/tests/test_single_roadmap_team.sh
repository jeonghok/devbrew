#!/usr/bin/env bash
# 바로 설계한 일을 새 형식(`layout: team`)의 하나짜리 로드맵으로 넘기는 길을 brief 부터 계획 걸음의 시작 묶음까지 걷는다.
# 새 형식에서 달라지는 걸음과 정리는 `references/single-roadmap.md` 의 펜스를 꺼내 자리표만 채워 그대로 돌린다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_single_roadmap_team.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
T0="$T"
trap 'rm -rf "$T0"' EXIT
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"

WORK="feature/small"                                    # 작업 브랜치 — 에픽 브랜치가 된다
OLD_SPEC="docs/superpowers/specs/2026-01-05-small-design.md"
NEW="### 바로 설계한 일 — 새 형식"
sr() { python3 "$S/single_roadmap.py" "$@" > "$T/sr.txt" 2> "$T/sr.err"; echo $?; }
first() { head -n 1 "$T/sr.txt"; }
done0() { if [ "$1" = "0" ]; then ok "$2"; else no "$2 — rc $1 $(cat "$T/sr.txt" "$T/sr.err")"; fi; }   # done0 <rc> <메시지>

# step <절 제목> <항목 이름> [펜스 번호 [줄 수]] — 문서의 그 번호 항목에 든 펜스를 차례로 돌린다(번호를 주면 그 펜스만, 줄 수를 주면 앞의 그만큼만).
# 한 줄이라도 실패하면 거기서 멈추고 그 rc 를 echo 한다. 출력은 $T/sr.txt · $T/sr.err. 값이 빈 자리표(seed 가 없는 일의 seed)가 든 펜스는 돌지 않는다.
step() {
  local rc=0
  python3 - "$ROOT/plugins/spec-distill/references/single-roadmap.md" "$1" "$2" "${3:-0}" "${4:-0}" \
    "<SD>=$ROOT/plugins/spec-distill" "<지금 자리>=$W" "<로드맵 worktree>=$WT" "<작업 브랜치>=$WORK" "<기본 브랜치>=main" "<주제>=small" \
    "<brief>=$BRIEF" "<audit>=${BRIEF%.md}.audit.md" "<상태 파일>=${BRIEF%.md}.state.md" "<과제 폴더>=$J" \
    "<설계문서 레포 상대경로>=$OLD_SPEC" "<seed>=$SEED" "<framing audit>=${SEED:+${SEED%.md}.audit.md}" \
    > "$T/step.sh" 2> "$T/sr.err" <<'PY' || { : > "$T/sr.txt"; echo 99; return; }
import re, sys
doc, heading, item, nth, count = sys.argv[1:6]
values = dict(a.split("=", 1) for a in sys.argv[6:])
lines = open(doc, encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l == heading)
start = next(i for i in range(start, len(lines)) if re.match(r"\d+\. \*\*" + re.escape(item), lines[i]))
end = next((i for i in range(start + 1, len(lines)) if re.match(r"\d+\. |#+ ", lines[i])), len(lines))
fences = re.findall(r"^ *```bash\n(.*?)\n *```$", "\n".join(lines[start:end]), re.S | re.M)
if not fences:
    sys.exit("펜스가 없다: " + item)
for fence in [fences[int(nth) - 1]] if int(nth) else fences:
    if any(not v and k in fence for k, v in values.items()):
        continue
    for key, value in values.items():
        fence = fence.replace(key, value)
    left = re.search(r"<[^>]+>", fence)
    if left:
        sys.exit("채우지 못한 자리표: " + left.group())
    text = "\n".join(l.strip() for l in fence.split("\n")[:int(count) or None])
    print(re.sub(r" &&$", "", text) if int(count) else text)   # 줄 수로 자른 때만 끝의 잇는 글자를 뗀다
PY
  bash -e "$T/step.sh" > "$T/sr.txt" 2> "$T/sr.err" || rc=$?
  echo "$rc"
}

make_team() {
  sr --root "$WT" make --brief "$BRIEF" --spec "$OLD_SPEC" --branch "$WORK" --name "글자 수 세기" --intent "글자 수를 센다" \
    --scope "한다 세는 명령 하나 / 안 한다 저장 꼴 바꾸기" --approval "승인 — 이어서 리더" --date 2026-01-05 --layout team
}

# head_line <파일> <줄> — 머리의 끝에 그 줄을 더한다(머리가 없으면 만든다)
head_line() {
  python3 - "$1" "$2" <<'PY'
import sys
path, line = sys.argv[1:]
text = open(path, encoding="utf-8").read()
new = text.replace("\n---\n", "\n%s\n---\n" % line, 1) if text.startswith("---\n") else "---\n%s\n---\n\n%s" % (line, text)
open(path, "w", encoding="utf-8").write(new)
PY
}

# walk <이름> <new|existing|seed> — new: 설계문서만 있다 · existing: 설계문서가 가리키는 brief 가 작업 브랜치에만 있다 ·
# seed: 거기에 그 brief 의 seed 와 framing audit 도 작업 브랜치에만 있다
walk() {
  local is="$1" kind="$2" said=EXISTING state
  repo_copy "$T0/$kind" team || { no "${is}: 팀 레포를 세우지 못했다"; return; }
  # 새로 받은 레포에서 한다 — 픽스처가 커밋하지 않고 남긴 공통 문서가 없어, 이 로드맵이 처음 깐다.
  W="$T/work"; WT="$T/roadmap-small"; J=""; SEED=""; BRIEF=""
  git clone -q "$T/origin.git" "$W" && g config user.name t && g config user.email t@example.invalid && g config commit.gpgsign false \
    && [ ! -e "$W/${RD}HANDBOOK.md" ] && ok "${is}: 팀 레포를 세웠다" || { no "${is}: 팀 레포를 받지 못했다"; return; }
  printf '글자 수를 세는 명령을 만들어 줘\n' > "$T/origin.txt"
  g checkout -q -b "$WORK"
  put "$OLD_SPEC" "$(printf '# 글자 수 세기\n\n### §1 세는 명령\n\n글자 수를 세는 명령 하나를 둔다.\n\n## Acceptance Criteria\n\n- AC1: 글자 수를 낸다')"
  if [ "$kind" = "new" ]; then
    said=CREATED
  else
    done0 "$(sr --root "$W" short-brief --spec "$W/$OLD_SPEC" --origin "$T/origin.txt")" "${is}: brief 를 작업 브랜치에 둔다"
    BRIEF="$(sed -n 's/^short-brief: CREATED //p' "$T/sr.txt")"
    head_line "$W/$OLD_SPEC" "source_intent: $BRIEF"
    if [ "$kind" = "seed" ]; then
      SEED="${BRIEF%/*}/2026-01-05-small-intent.md"
      put "$SEED" "$(printf -- '---\ntype: intent-seed\n---\n\n글자 수를 센다')"
      put "${SEED%.md}.audit.md" "$(printf -- '---\ntype: intent-seed-audit\n---\n\n## 1. 원문\n\n처음 청한 글의 전문\n\n## 2. 질문 전체\n\n물은 것\n\n## 3. 긴 초안\n\n없음')"
      head_line "$W/${BRIEF%.md}.state.md" "seed: $SEED"
    fi
    g add -- docs/superpowers
  fi
  g commit -qm "설계"

  g worktree add -q "$WT" -b feature/roadmap-small origin/main
  done0 "$(sr --root "$WT" short-brief --spec "$W/$OLD_SPEC" --from "$WORK" --origin "$T/origin.txt")" "${is}: 로드맵 worktree 에 brief 를 둔다"
  BRIEF="$(sed -n 's/^short-brief: [A-Z]* //p' "$T/sr.txt")"; state="${BRIEF%.md}.state.md"
  assert_eq "$(first)" "short-brief: ${said} ${BRIEF}" "${is}: brief 가 어디서 왔는지 낸다"
  [ "$kind" != "new" ] || assert_eq "$(make_team)" "1" "${is}: 커밋하지 않은 brief 로는 만들지 않는다"
  done0 "$(step "$NEW" "brief 커밋.")" "${is}: brief 를 커밋한다"
  assert_eq "$(git -C "$WT" status --porcelain)" "" "${is}: brief 커밋에 빠진 것이 없다"

  done0 "$(sr --root "$WT" path --brief "$BRIEF")" "${is}: 로드맵 경로를 얻는다"
  RM="$(sed -n 's/^roadmap-path: NAMED //p' "$T/sr.txt")"
  TM="${RM%/roadmap.md}"; J="$TM/jobs/E1"
  done0 "$(sr --root "$W" link-spec --spec "$W/$OLD_SPEC" --roadmap "$RM")" "${is}: 설계문서에 로드맵을 적는다"
  g commit -qm "roadmap 줄" -- "$OLD_SPEC"

  done0 "$(make_team)" "${is}: 새 형식으로 만든다"
  assert_eq "$(first)" "single-roadmap: CREATED ${RM}" "${is}: 첫 줄은 로드맵 경로다"
  [ "$kind" != "seed" ] || assert_contains "$(cat "$WT/$TM/intent/original.md" 2>/dev/null)" "처음 청한 글의 전문" "${is}: 원자료 사본에 framing 원문이 있다"
  git -C "$WT" add -- docs && git -C "$WT" commit -qm "로드맵"
  if [ "$kind" = "existing" ]; then
    [ "$(step "$NEW" "합치기.")" != "0" ] && [ "$(g symbolic-ref --short -q HEAD)" = "$WORK" ] \
      && ok "${is}: 로드맵이 머지되기 전에는 합치지 않고 작업 브랜치에 머문다" || no "${is}: 로드맵이 머지되기 전인데 합치기가 지나갔거나 작업 브랜치를 놓았다"
  fi
  git -C "$WT" push -q origin feature/roadmap-small:main && g fetch -q origin && g cat-file -e "origin/main:$J/sources.md" 2>/dev/null \
    && ok "${is}: 로드맵이 기본 브랜치에 있다" || { no "${is}: 로드맵을 기본 브랜치에 합치지 못했다"; return; }

  if [ "$kind" = "existing" ]; then   # 브랜치를 놓지 못했다 — 한 줄이 실패해도 이어 도는 셸에 붙여 넣어도 뒤의 명령이 돌지 않는다
    : > "$W/dirty.txt"
    step "$NEW" "합치기." > /dev/null
    bash "$T/step.sh" > "$T/sr.txt" 2> "$T/sr.err"
    assert_contains "$(cat "$T/sr.txt")" "release: KEPT" "${is}: 커밋하지 않은 파일이 있으면 브랜치를 놓지 않는다"
    assert_eq "$(g status --porcelain)" "?? dirty.txt" "${is}: 놓지 않았으면 합치기도 시작하지 않는다"
    rm -f "$W/dirty.txt"
  fi
  if [ "$kind" = "existing" ]; then   # 작업 브랜치를 놓은 뒤에 끊겼다 — 아래에서 처음부터 다시 돈다
    step "$NEW" "합치기." 1 3 > /dev/null
    assert_eq "$(g symbolic-ref --short -q HEAD)" "" "${is}: 끊긴 자리는 작업 브랜치를 놓은 뒤다"
  fi
  done0 "$(step "$NEW" "합치기.")" "${is}: 기본 브랜치를 작업 브랜치에 합친다"
  [ "$(g symbolic-ref --short -q HEAD)" = "$WORK" ] && [ -f "$W/$J/sources.md" ] && [ -f "$W/${RD}HANDBOOK.md" ] \
    && [ -z "$(g ls-files -u)" ] && ok "${is}: 작업 브랜치에 과제 폴더와 공통 문서가 들어왔다" || { no "${is}: 작업 브랜치에 과제 폴더나 공통 문서가 없거나 충돌이 남았다"; return; }
  assert_eq "$(g rev-parse -q --verify "HEAD:$state")" "$(g rev-parse "origin/main:$state")" "${is}: 상태 파일은 기본 브랜치의 것이다"
  done0 "$(step "$NEW" "합치기.")" "${is}: 합친 뒤에 다시 돌아도 된다"

  done0 "$(step "$NEW" "옮기기." 1)" "${is}: 설계문서를 과제 폴더로 옮긴다"
  python3 - "$W/$J/design.md" "$J/INTENT.md" <<'PY'
import re, sys
path, intent = sys.argv[1:]
head, body = open(path, encoding="utf-8").read().split("\n---\n", 1)
head = re.sub(r"\nsource_intent: .*", "", head) + "\nsource_intent: " + intent
rows = "## 번호 대조\n\n| 번호 | 반영/기각 | 자리 또는 이유 |\n|---|---|---|\n| C1 · S1 | 반영 | §1 |\n"
open(path, "w", encoding="utf-8").write(head + "\n---\n" + body.rstrip("\n") + "\n\n" + rows)
PY
  done0 "$(step "$NEW" "옮기기." 2)" "${is}: 번호 대조를 지나 옮긴 문서를 커밋한다"
  assert_eq "$(g status --porcelain)" "" "${is}: 옮긴 커밋에 빠진 것이 없다"

  done0 "$(step "## 리더로 넘기기" "정리")" "${is}: 정리한다"
  assert_eq "$(first)" "release: DONE" "${is}: 정리의 첫 줄에 남긴 것이 없다"
  [ ! -e "$WT" ] && [ -z "$(g symbolic-ref --short -q HEAD)" ] && ok "${is}: 로드맵 worktree 를 지우고 작업 브랜치를 놓았다" \
    || no "${is}: 로드맵 worktree 가 남았거나 작업 브랜치를 놓지 않았다"

  # 승인 — 옮긴 문서로, 에픽 브랜치가 된 작업 브랜치에서
  g checkout -q "$WORK"
  claim && ok "${is}: 지휘 표지를 쥔다" || no "${is}: 지휘 표지를 쥐지 못했다 — $(cat "$T/led.txt")"
  check 1 "${is}: 승인 전에는 계획 묶음이 나오지 않는다" --job E1 --stage plan --plan 1
  assert_contains "$(cat "$T/b.err")" "spec 승인" "${is}: 멈춘 까닭은 승인이다"
  approved "spec 승인" E1 && ok "${is}: 옮긴 문서로 승인받는다" || no "${is}: 승인 줄을 적지 못했다 — $(cat "$T/led.txt")"
  check 0 "${is}: 승인 뒤 계획 묶음이 나온다" --job E1 --stage plan --plan 1
  assert_contains "$(sed -n '/읽을 것/,/^쓸 것/p' "$T/b.txt")" "$J/design.md" "${is}: 읽을 것에 옮긴 설계문서가 있다"
}

# drafted <새 폴더> — 나눈 일의 brief 로 에픽 둘짜리 새 형식 로드맵을 만들어 커밋한 레포. BRIEF · ST(상태 파일) · RM · TM 을 세운다
drafted() {
  repo_copy "$1" team || return 1
  BRIEF=docs/tv/brief.md; ST=docs/tv/brief.state.md; TM="${RD}brief"; RM="$TM/roadmap.md"
  g checkout -q -b feature/draft
  printf '\n분해됨 — %s\n' "$RM" >> "$W/$BRIEF"
  put "$ST" "$(printf '# 상태\n\n## 분해안\n\n%s\n%s\n%s\n%s' \
    '| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 지시 원문 범위 |' \
    '|---|---|---|---|---|---|---|---|---|---|---|---|' \
    '| E1 | 첫 일 | 묶음 | 첫 일을 한다 | 한다 읽기 / 안 한다 쓰기 | 없음 | feature/draft-e1 | src/a/ | C1 · D2 · S1 · S2 | 없음 | 없음 | 2–4 |' \
    '| E2 | 둘째 일 | 묶음 | 둘째 일을 한다 | 한다 쓰기 / 안 한다 읽기 | 없음 | feature/draft-e2 | src/b/ | C3 · OQ1 · S3 · S4 | 없음 | 없음 | 5–7 |')"
  g add -- "$BRIEF" && g commit -qm "나눈 brief" || return 1
  (cd "$W" && python3 "$RW" original --brief "$BRIEF" --out "$TM" \
    && python3 "$RW" create --layout team --brief "$BRIEF" --audit docs/tv/brief.audit.md --plan-table "$ST" --out "$TM" \
      --title "나눈 일" --date 2026-01-05 --approval "이대로 승인") > "$T/out.txt" 2>&1 || return 1
  g add -- docs && g commit -qm "로드맵"
}

# undo <folders|record> — `skills/roadmap-draft/SKILL.md` 「되돌아가는 길」 의 2 · 3 · 5: 생성 기록의 파일을 지우고(folders 면 빈 결과 폴더만 남은
# 과제 폴더도), 나눈 표시와 상태 파일의 두 절을 지워 한 커밋에 넣는다. 지운 것은 git 이 추적하던 파일로 모은다.
undo() {
  local p d
  sed -n '/^## 생성 기록/,$s/^- //p' "$W/$ST" > "$T/record.txt"
  while IFS= read -r p; do rm -- "$W/$p" || return 1; done < "$T/record.txt"
  if [ "$1" = "folders" ]; then
    while IFS= read -r p; do
      case "$p" in */INTENT.md) d="$W/${p%/INTENT.md}" ;; *) continue ;; esac
      [ "$(cd "$d" && find . ! -type d)" = "./results/.gitkeep" ] && rm -r -- "$d"
    done < "$T/record.txt"
  fi
  python3 - "$W/$BRIEF" "$W/$ST" <<'PY'
import sys
brief, state = sys.argv[1:]
text = open(brief, encoding="utf-8").read()
open(brief, "w", encoding="utf-8").write("".join(l for l in text.splitlines(True) if not l.startswith("분해됨 — ")))
open(state, "w", encoding="utf-8").write("# 상태\n")
PY
  g ls-files -d > "$T/gone.txt"
  g add -- "$BRIEF" "$ST" && g --literal-pathspecs rm -q --cached --pathspec-from-file="$T/gone.txt" && g commit -qm "나누지 않기로"
}

# back — 만든 뒤 「spec 하나로」 로 돌아온다. 과제 폴더를 지우는 걸음이 빠지면 막히고, 있으면 하나짜리 로드맵이 만들어진다.
back() {
  local is="되돌아가기" kind
  drafted "$T0/drafted" && [ -f "$W/$TM/jobs/E2/results/.gitkeep" ] && ok "${is}: 에픽 둘짜리 새 형식 로드맵을 만들었다" \
    || { no "${is}: 로드맵을 만들지 못했다 — $(cat "$T/out.txt")"; return; }
  for kind in record folders; do
    repo_copy "$T0/undo-$kind" "$T0/drafted" && undo "$kind" && [ -z "$(g status --porcelain)" ] \
      && ok "${is}(${kind}): 지운 것이 한 커밋에 다 들어갔다" || { no "${is}(${kind}): 되돌리지 못했거나 커밋에 빠진 것이 있다 — $(g status --short)"; continue; }
    sr --root "$W" make --brief "$BRIEF" --name "하나로" --intent "한 번에 한다" --scope "한다 읽고 쓰기 / 안 한다 없음" \
      --approval "spec 하나로" --date 2026-01-05 --layout team > "$T/rc.txt"
    if [ "$kind" = "folders" ]; then
      assert_eq "$(cat "$T/rc.txt") $(first)" "0 single-roadmap: CREATED ${RM}" "${is}: 과제 폴더까지 지우면 하나짜리 로드맵이 만들어진다"
      assert_eq "$(ls "$W/$TM/jobs")" "E1" "${is}: 과제 폴더는 하나다"
    else
      assert_eq "$(cat "$T/rc.txt")" "1" "${is}: 과제 폴더가 남으면 만들지 않는다"
      assert_contains "$(first)" "jobs/E2/INTENT.md" "${is}: 거절 사유가 남은 과제 폴더를 짚는다"
    fi
  done
}

# fewer — 만든 뒤 에픽 둘을 하나로 줄인 표로 다시 만든다(`skills/roadmap-draft/SKILL.md` 「다시 불렀을 때」 · 「5. 생성」 의 rc 1 갈래).
# 사라진 과제의 파일이 남아 있으면 막히고, 지우면 만들어진다.
fewer() {
  local is="에픽 줄이기" rc p
  repo_copy "$T0/fewer" "$T0/drafted" || { no "${is}: 레포 사본을 만들지 못했다"; return; }
  python3 - "$W/$ST" <<'PY'
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
old = "| C1 · D2 · S1 · S2 | 없음 | 없음 | 2–4 |"
assert text.count(old) == 1
text = text.replace(old, "| C1 · C3 · D2 · OQ1 · S1 · S2 · S3 · S4 | 없음 | 없음 | 2–7 |")
open(path, "w", encoding="utf-8").write("".join(l for l in text.splitlines(True) if not l.startswith("| E2 |")))
PY
  again() { rc=0; (cd "$W" && python3 "$RW" create --layout team --brief "$BRIEF" --audit docs/tv/brief.audit.md --plan-table "$ST" --out "$TM" \
      --title "나눈 일" --date 2026-01-05 --approval "이대로 승인") > "$T/out.txt" 2>&1 || rc=$?; echo "$rc"; }
  assert_eq "$(again)" "1" "${is}: 사라진 과제의 파일이 남아 있으면 rc 1"
  assert_contains "$(cat "$T/out.txt")" "생성 기록에 있는데 이번 표에 없는 과제의 파일이 남아 있다 — $TM/jobs/E2/INTENT.md · $TM/jobs/E2/sources.md" "${is}: 지울 파일을 짚는다"
  rm -- "$W/$TM/jobs/E2/INTENT.md" "$W/$TM/jobs/E2/sources.md"
  [ "$(cd "$W/$TM/jobs/E2" && find . ! -type d)" = "./results/.gitkeep" ] && rm -r -- "$W/$TM/jobs/E2"
  assert_eq "$(again)" "0" "${is}: 그 파일과 빈 결과 폴더를 지우면 다시 만들어진다"
  assert_eq "$(ls "$W/$TM/jobs")" "E1" "${is}: 과제 폴더는 하나다"
}

back
fewer
walk "설계문서만" new
walk "있던 brief" existing
walk "seed 를 거친 brief" seed
finish

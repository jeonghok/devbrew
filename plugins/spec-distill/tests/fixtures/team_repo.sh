#!/usr/bin/env bash
# 팀 로드맵 셸 테스트가 함께 source 하는 팀 레포 만들기. 부르는 쪽이 ROOT · T 를 정하고 shared/tests/assert.sh 를 먼저 source 한다.
# source 하면 S · RW · RS · W · g · js · status · put · decide · sync 와 사람 줄 도우미(SID · SID2 · SID3 · CL · SFX · led · claim ·
# answer · human · approved · hand_over · take_back · spec_head)와 시작 묶음 도우미(bundle · refused · check · finish_attempt · write_line · push_br · push_main · rcheck · reasons · hand_result · use_repo · new_repo · repo_copy)가 생기고, team_repo 를 부르면 W 에 레포가 선다.
export PYTHONDONTWRITEBYTECODE=1 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
S="$ROOT/plugins/spec-distill/scripts"
RW="$S/roadmap_write.py"
RS="$S/roadmap_status.py"
W="$T/repo"
SID="00000000-0000-4000-8000-00000000c0de"          # 지휘 표지를 쥔 가짜 세션
SID2="00000000-0000-4000-8000-00000000c0df"         # 그 세션을 이어받은 가짜 세션
SID3="00000000-0000-4000-8000-00000000c0e1"         # 표지를 넘겨받았다 돌려준 셋째 가짜 세션
export CLAUDE_CONFIG_DIR="$T/claude"                  # 세션 기록 자리 — 실제 설정 폴더를 읽지 않는다
export TZ=UTC                                         # 사람 줄의 날짜는 답한 시각의 지역 날짜다 — 테스트는 UTC 로 고정한다
CL="$S/conductor_ledger.py"
SFX="$ROOT/plugins/spec-distill/tests/fixtures/session_fixture.py"

g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false -c init.defaultBranch=main "$@"; }
# js <json 파일> <파이썬 식 — r 이 보고서>. 식은 부르는 테스트가 쓴 고정 문자열뿐이다.
js() { python3 -c 'import json,sys; r=json.load(open(sys.argv[1], encoding="utf-8")); print(eval(sys.argv[2]))' "$1" "$2"; }
status() {  # status <json 파일> [인자…] — 팀 로드맵의 현황을 파일에 쓰고 rc 를 echo 한다. 기본 브랜치 · 브랜치 끝을 읽으니 커밋 · push 뒤에 부른다
  local out="$1"; shift
  local rc=0
  (cd "$W" && python3 "$RS" "$RM" --json "$@") > "$out" 2>/dev/null || rc=$?
  echo "$rc"
}
put() {  # put <레포 상대 경로> <글> — 쓰고 add 한다
  mkdir -p "$(dirname "$W/$1")"
  printf '%s\n' "$2" > "$W/$1"
  g add -- "$1"
}
decide() {  # decide <과제> <줄> — 그 과제 INTENT.md 의 결정 기록에 한 줄을 더한다
  python3 - "$S" "$W/$TM/jobs/$1/INTENT.md" "$2" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import team_files
path, line = sys.argv[2], sys.argv[3]
text = open(path, encoding="utf-8", newline="").read()
open(path, "w", encoding="utf-8", newline="").write(team_files.append_decision(text, line))
PY
}
sync() {  # sync <과제> <결과 파일 이름> <job sync 인자…> — 그 과제 결과 폴더의 그 이름으로 job sync 를 부르고 rc 를 echo 한다. 출력은 $T/out.txt
  local job="$1" name="$2"; shift 2
  (cd "$W" && python3 "$RW" job sync --result "$TM/jobs/${job}/results/${name}" "$@") > "$T/out.txt" 2>&1
  echo $?
}

led() { (cd "$W" && python3 "$CL" "$@") > "$T/led.txt" 2>&1; echo $?; }   # 지휘 원장 명령 — rc 를 echo, 출력은 $T/led.txt
claim() { [ "$(led claim --roadmap "$RM" --session "$SID")" = "0" ]; }
answer() {  # answer <질문 글> <고른 글> [session_fixture answer 의 나머지 인자…] — 리더 세션 기록에 질문 창 답 하나를 덧붙인다. 답 항목의 uuid 는 $T/entry.txt
  local q="$1" a="$2"; shift 2
  python3 "$SFX" answer --config "$CLAUDE_CONFIG_DIR" --session "$SID" --question "$q" --label "$a" "$@" > "$T/entry.txt"
}
human() {  # human <종류> <과제> [계획|-] [관문 이름|-] [날짜] — 머리를 받아 통과 라벨로 답한 기록을 짓고 줄을 적는다. 날짜를 주면 그날 낮 12시(UTC)에 답한 것으로 짓는다. rc 를 echo(커밋은 부르는 쪽)
  # 관문 이름에 계획 번호가 있으면 --plan 으로도 넘긴다 — 그 계획의 브랜치에 쓴다(J7). 머리는 ask-head 의 표준 출력에서만 받는다.
  local kind="$1" job="$2" plan="${3:--}" gate="${4:--}" date="${5:-}" label head q rc
  case "$kind" in
    "spec 승인") label="승인 — 계획 담당자에게 (권장)" ;;
    "계획 검토") label="계획대로 구현한다" ;;
    "흐름 승인") label="설계 없이 진행" ;;
    *) case "$gate" in "다시 시도"*) label="다시 시도한다" ;; *) label="건너뛴다" ;; esac ;;
  esac
  if [ "$plan" = "-" ] && [ "$gate" != "-" ]; then
    plan="$(printf '%s\n' "$gate" | sed -n 's/.* plan \([1-9][0-9]*\).*/\1/p')"
    [ -n "$plan" ] || plan="-"
  fi
  set -- --human "$kind" --roadmap "$RM" --job "$job"
  [ "$plan" = "-" ] || set -- "$@" --plan "$plan"
  head="$(cd "$W" && python3 "$CL" ask-head "$@" 2> "$T/led.txt")"; rc=$?
  if [ "$rc" != "0" ]; then echo "ask-head 실패(rc ${rc}) — ${head} $(cat "$T/led.txt")" >&2; echo 1; return; fi
  if [ "$gate" = "-" ]; then q="${head} — 자리표시 질문"; else q="${head} — ${gate} 자리표시 질문"; set -- "$@" --gate "$gate"; fi
  if [ -n "$date" ]; then answer "$q" "$label" --when "${date}T12:00:00.000Z"; else answer "$q" "$label"; fi
  led record "$@"
}
approved() {  # approved <human 의 인자…> — 줄을 적고 그 과제의 INTENT.md 를 커밋한다
  [ "$(human "$@")" = "0" ] && g add -- "$TM/jobs/$2/INTENT.md" && g commit -qm "$1 — $2"
}
hand_over() {  # hand_over <세션> — 지금 표지를 쥔 세션이 release 하고 그 세션이 claim 한다(rc 를 확인한다). 이미 그 세션이 쥐었으면 그대로
  local owner
  [ "$(led claim --roadmap "$RM" --session "$1")" = "0" ] && return 0
  owner="$(sed -n 's/^다른 세션(\(.*\))이 이 로드맵을 지휘하고 있다.*/\1/p' "$T/led.txt")"
  [ -n "$owner" ] || { echo "hand_over: 쥔 세션을 읽지 못했다 — $(cat "$T/led.txt")" >&2; return 1; }
  [ "$(led release --roadmap "$RM" --session "$owner")" = "0" ] && grep -q '^표지를 풀었다$' "$T/led.txt" \
    && [ "$(led claim --roadmap "$RM" --session "$1")" = "0" ] || { echo "hand_over: 넘기지 못했다 — $(cat "$T/led.txt")" >&2; return 1; }
}
take_back() {  # take_back <머리> — 표지를 SID3 에 넘기고 SID3 가 그 머리의 질문에 「수정 필요」 를 고른 뒤 SID 로 돌려받는다(답은 2026-11-20 13:00 UTC)
  [ -n "$1" ] || { echo "take_back: 머리가 비었다" >&2; return 1; }
  hand_over "$SID3" && python3 "$SFX" answer --config "$CLAUDE_CONFIG_DIR" --session "$SID3" --question "$1 — 다시 묻는 질문" \
    --label "수정 필요" --when 2026-11-20T13:00:00.000Z > /dev/null && hand_over "$SID"
}
spec_head() { g show "$2:$TM/jobs/$1/INTENT.md" | sed -n "s/^- spec 승인 · .* · design\.md@\([0-9a-f]\{8\}\) · .*/$1 @\1/p" | tail -n 1; }   # spec_head <과제> <브랜치> — 그 브랜치 INTENT.md 의 마지막 spec 승인 줄의 머리

bundle() {  # bundle <start_bundle 인자…> — W 에서 과제 시작 묶음을 불러 rc 를 echo 한다. 출력은 $T/b.txt · 표준 오류는 $T/b.err
  (cd "$W" && python3 "$S/start_bundle.py" --roadmap "$RM" "$@") > "$T/b.txt" 2> "$T/b.err"; echo $?
}
refused() { [ "$(bundle "$@")" = "1" ] && [ ! -s "$T/b.txt" ]; }   # 멈춤(1)이고 표준 출력이 빈다
check() {  # check <기대 rc> <메시지> <bundle 인자…> — rc 를 재고, 0 이 아니면 표준 출력이 빈 것도 잰다
  local want="$1" msg="$2"; shift 2
  assert_eq "$(bundle "$@")" "$want" "$msg"
  [ "$want" = "0" ] || assert_eq "$(wc -c < "$T/b.txt" | tr -d ' ')" "0" "$msg — 표준 출력이 비었다"
}
finish_attempt() {  # finish_attempt <k> [AC 줄] — E1 의 implement 계획 1 시도 k: 묶음의 맞추는 명령 줄 그대로 결과 파일을 만들고, 준 줄을 넣고, 끝 줄을 적어 올린다(feature/tm-e1)
  local k="$1" ac="${2:-}" cmd code E1="$TM/jobs/E1"
  g checkout -q feature/tm-e1
  [ "$(bundle --job E1 --stage implement --plan 1)" = "0" ] || { echo "finish_attempt ${k}: 묶음이 나가지 않았다 — $(cat "$T/b.err")" >&2; return 1; }
  cmd="$(grep '^맞추는 명령: ' "$T/b.txt")"
  (cd "$W" && bash -c "${cmd#맞추는 명령: }") > "$T/out.txt" 2>&1 || { echo "finish_attempt ${k}: 맞추기 실패 — $(cat "$T/out.txt")" >&2; return 1; }
  put "src/e1/a${k}.txt" "시도 ${k}" && g commit -qm "시도 ${k} 코드" && code="$(g rev-parse HEAD)"
  [ -z "$ac" ] || printf '%s\n' "$ac" >> "$W/$E1/results/implement-plan-1-${k}.md"
  [ "$(sync E1 "implement-plan-1-${k}.md" --end "$code")" = "0" ] || { echo "finish_attempt ${k}: 끝 줄 실패 — $(cat "$T/out.txt")" >&2; return 1; }
  g add -- "$E1" && g commit -qm "결과 ${k}" && g push -q origin feature/tm-e1 && g fetch -q origin
}
write_line() { sed -n 's/^쓸 것: //p' "$T/b.txt"; }   # 마지막 bundle 이 낸 쓸 것 줄의 경로
push_br() { g push -q origin "$1" && g fetch -q origin; }   # push_br <브랜치> — 올리고 받아 둔다
push_main() { g push -q origin main && g fetch -q origin; }
rcheck() { (cd "$W" && python3 "$S/job_results.py" check --roadmap "$RM" "$@" --date 2026-11-30) > "$T/c.txt" 2>&1; local rc=$?; [ -z "${DBG:-}" ] || { echo "--- rcheck $* rc=$rc" >&2; cat "$T/c.txt" >&2; }; echo "$rc"; }
reasons() { grep '^거절 사유: ' "$T/c.txt"; }
hand_result() {  # hand_result <과제> <단계> <계획|-> <시도> [본문 줄…] — 지금 브랜치에 끝까지 쓴 결과 파일을 올린다(시작 묶음 없이 띄워진 담당자)
  local job="$1" stage="$2" plan="$3" k="$4" name head dir="$W/$TM/jobs/$1/results" planline=""
  shift 4
  head="$(g rev-parse HEAD)"
  if [ "$plan" = "-" ]; then name="${stage}-${k}.md"; else name="${stage}-plan-${plan}-${k}.md"; planline="plan: ${plan}"; fi
  mkdir -p "$dir"
  { printf -- '---\ntype: job-result\nstage: %s\n' "$stage"; [ -z "$planline" ] || printf '%s\n' "$planline"
    printf 'attempt: %s\nrole: worker\nhead: %s\nbundle_at: %s\njob_at: %s\n---\n\n' "$k" "$head" "$head" "$head"
    for l in "$@"; do printf '%s\n' "$l"; done; printf '끝 — %s\n' "$head"; } > "$dir/$name"
  g add -- "$TM/jobs/$job/results" && g commit -qm "${job} ${name}" && push_br "$(g symbolic-ref --short HEAD)"
}

use_repo() {  # use_repo <폴더> — 그 폴더에 선 팀 레포를 쓰도록 T · W · CLAUDE_CONFIG_DIR 를 옮긴다
  T="$1"; W="$T/repo"; CLAUDE_CONFIG_DIR="$T/claude"; export CLAUDE_CONFIG_DIR
}
new_repo() {  # new_repo <새 폴더> — 새 팀 레포를 세우고 공통 문서를 기본 브랜치에 올리고 지휘 표지를 쥔다. use_repo 도 한다
  mkdir -p "$1" || return 1
  use_repo "$1"
  team_repo || return 1
  g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm "공통 문서" \
    && g push -q origin main && g fetch -q origin && claim
}

team_repo() {
  mkdir -p "$W/docs/tv"
  cat > "$W/docs/tv/brief.md" <<'MD'
---
type: interview-brief
user_sourced_items:
  - id: C1
    statement: "읽기 쪽 첫 확정"
  - id: D2
    statement: "읽기 쪽 둘째 결정"
  - id: C3
    statement: "읽기 쪽 셋째 확정"
---

# 팀 읽기 픽스처 brief

## 0. 한눈에

**결정 목록**

- OQ1 [열림] — 읽기 쪽 열린 물음

## 1. Goal · Non-goal

- Goal: 결과 파일을 읽는다.
- Non-goal: 결과 파일을 새로 설계한다.

## 2. 제약

- 🗣 confirmed **C1** — 읽기 쪽 첫 확정 ⟨S1⟩
- ☑ confirmed **D2** — 읽기 쪽 둘째 결정 ⟨S2⟩
- 🗣 confirmed **C3** — 읽기 쪽 셋째 확정 ⟨S1⟩

## 3. Open Questions

- OQ1: 읽기 쪽 열린 물음

## 4. External Landscape

- 없음

## 5. 기각 · Blind Spots

- 없음

## 6. 사용자 원문

- **S1** 🗣 최초 요청:
  > 결과를 파일로 받아 읽자
- **S2** 🗣 발화 (round 1):
  > 단계는 파일로 센다
- **S3** ☑ 선택 (round 2):
  > 대조는 커밋으로 한다
- **S4** 🗣 발화 (round 3):
  > 막히면 막힘 파일을 둔다

## 7. Next Action

읽기 쪽을 만든다.
MD
  cat > "$W/docs/tv/brief.audit.md" <<'MD'
# 읽기 픽스처 audit

## 6. 사용자 원문

- **S1** 🗣 최초 요청:
  > 결과를 파일로 받아 읽자
- **S2** 🗣 발화 (round 1):
  > 단계는 파일로 센다
- **S3** ☑ 선택 (round 2):
  > 대조는 커밋으로 한다
- **S4** 🗣 발화 (round 3):
  > 막히면 막힘 파일을 둔다

## 7. 원자료

- 없음
MD
  git init -q --bare -b main "$T/origin.git"
  git init -q -b main "$W"
  g config maintenance.auto false && g config gc.auto 0   # 커밋 뒤의 자동 묶기를 끈다 — 낱개 객체 파일을 치우는 테스트가 있다(#529)
  g remote add origin "$T/origin.git"
  g add -- docs && g commit -qm "읽기 brief" && g push -q origin main && g fetch -q origin
  g remote set-head origin main
  RD="$(cd "$W" && python3 "$S/repo_defaults.py" get roadmaps_dir 2>/dev/null)"
  TM="${RD}tm"
  RM="$TM/roadmap.md"
  (cd "$W" && python3 "$RW" original --brief docs/tv/brief.md --out "$TM") > "$T/out.txt" 2>&1 || return 1
  g add -- "$TM" && g commit -qm "원자료 사본"
  local head='| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 지시 원문 범위 |'
  {
    printf '# 읽기 픽스처 분해\n\n## 분해안\n\n%s\n|---|---|---|---|---|---|---|---|---|---|---|---|\n' "$head"
    printf '%s\n' \
      '| P1 | 읽는 법 정하기 | 결정 | 읽는 법을 정한다 | 한다 정함 / 안 한다 구현 | 없음 | 없음 | 없음 | S3 · OQ1 | 없음 | 없음 | 없음 |' \
      '| E1 | 첫 읽기 | 묶음 | 첫 읽기를 만든다 | 한다 읽기 / 안 한다 쓰기 | 없음 | feature/tm-e1, feature/tm-e1b | src/e1/ | C1 · S1 | 없음 | E3 에 읽기 | 2–4 |' \
      '| E2 | 조사 하나 | 묶음 | 표로 정리한다 | 한다 표 / 안 한다 코드 | 없음 | feature/tm-e2 | src/e2/ | D2 · S2 | 없음 | 없음 | 5–7 |' \
      '| E3 | 이어 읽기 | 묶음 | 첫 읽기 위에 얹는다 | 한다 얹기 / 안 한다 고치기 | E1 | feature/tm-e3 | src/e3/ | C3 · S1 · S4 | E1 의 읽기 | 없음 | 2–4 |'
  } > "$T/tm-table.md"
  (cd "$W" && python3 "$RW" create --layout team --brief docs/tv/brief.md --audit docs/tv/brief.audit.md \
     --plan-table "$T/tm-table.md" --out "$TM" --title "읽기 픽스처" --date 2026-11-14 --approval "이대로 승인") > "$T/out.txt" 2>&1 || return 1
  python3 - "$W/$RM" "$TM" <<'PY'
import sys
path, tm = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()
at = text.index("### E2")
end = text.index("\n- 의도:", at)
line_end = text.index("\n", end + 1)
extra = "\n- 흐름: 조사 — 파일을 읽어 표로 낸다\n- 산출물: %s/jobs/E2/survey.md" % tm
open(path, "w", encoding="utf-8").write(text[:line_end] + extra + text[line_end:])
PY
  g add -- "$TM" && g commit -qm "팀 tm" && g push -q origin main && g fetch -q origin
  g remote set-head origin main
}

TEAM_TPL="$T/.team-tpl"
# repo_copy <새 폴더> <견본> — 견본 폴더의 팀 레포를 새 폴더로 복사하고 원격을 그 사본의 bare 레포로 돌린다. use_repo 도 한다.
# 견본: team(team_repo 를 막 부른 레포) · new(new_repo 를 막 부른 레포) · 팀 레포가 선 폴더 경로. team · new 는 처음 부를 때 TEAM_TPL 아래에 한 번 짓고,
# 견본이 세우는 RD · TM · RM 을 TEAM_TPL/<견본>.ok 에 적는다. 이미 지어진 견본을 쓸 때는 그 파일을 읽어 RD · TM · RM 을 세운다.
# rc 0 = 섰다 · 1 = 서지 못했다(까닭은 표준 오류 한 줄). 견본을 짓지 못함 · 없는 견본 · 새 폴더에 레포가 이미 있음이면 T · W · CLAUDE_CONFIG_DIR 를 옮기지 않는다
repo_copy() {
  local dst="$1" src="$2" oT oW oC rc=0
  case "$2" in
    team|new)
      if [ -z "${TEAM_TPL:-}" ] || [ -z "${TEAM_TPL%/*}" ]; then echo "repo_copy: 견본 자리 TEAM_TPL 이 비었거나 루트 바로 아래다: ${TEAM_TPL:-}" >&2; return 1; fi
      src="$TEAM_TPL/$2"
      if [ ! -e "$src.ok" ]; then
        oT="$T"; oW="$W"; oC="$CLAUDE_CONFIG_DIR"
        rm -rf "$src"
        if [ "$2" = "team" ]; then
          mkdir -p "$src" && use_repo "$src" && team_repo || rc=1
        else
          repo_copy "$src" team && g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" \
            && g commit -qm "공통 문서" && g push -q origin main && g fetch -q origin && claim || rc=1
        fi
        T="$oT"; W="$oW"; CLAUDE_CONFIG_DIR="$oC"; export CLAUDE_CONFIG_DIR
        if [ "$rc" != "0" ]; then echo "repo_copy: 견본 $2 를 짓지 못했다 — $(cat "$src/out.txt" "$src/led.txt" 2>/dev/null | tr '\n' ' ')" >&2; return 1; fi
        printf 'RD=%q TM=%q RM=%q\n' "$RD" "$TM" "$RM" > "$src.ok" || { rm -f "$src.ok"; echo "repo_copy: 견본 $2 의 값을 적지 못했다: ${src}.ok" >&2; return 1; }
      else
        . "$src.ok" || { echo "repo_copy: 견본 $2 의 값을 읽지 못했다: ${src}.ok" >&2; return 1; }
      fi ;;
  esac
  if [ ! -d "$src/repo" ] || [ ! -d "$src/origin.git" ]; then echo "repo_copy: 견본에 팀 레포가 없다: ${src}" >&2; return 1; fi
  if [ -e "$dst/repo" ] || [ -e "$dst/origin.git" ]; then echo "repo_copy: 새 폴더에 레포가 이미 있다: ${dst}" >&2; return 1; fi
  mkdir -p "$dst" && cp -R "$src/." "$dst/" || { echo "repo_copy: 견본을 복사하지 못했다: ${src} → ${dst}" >&2; return 1; }
  use_repo "$dst"
  g remote set-url origin "$dst/origin.git" || { echo "repo_copy: 원격을 사본의 bare 레포로 돌리지 못했다: ${dst}" >&2; return 1; }
  g fetch -q origin || { echo "repo_copy: 사본의 원격에서 받지 못했다: ${dst}" >&2; return 1; }
}

#!/usr/bin/env bash
# control_plane.py — 캐시 · 받은 시각 · 은퇴한 끄기 변수 · 읽기 전용 · 작업 목록 rc 를 버릴 git 저장소에서 잰다
# (R6 AC3 · AC4 · AC5 · AC7 · AC11 · AC13 · 은퇴 AC18). 상태 계산은 대역으로 바꿔 호출 수를 센다 — 대역은
# 부를 때마다 calls.log 에 인자를 적는다. 끝에서 진짜 상태 계산으로 인자 계약을 한 번 잰다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_control_plane.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
unset DEVBREW_SPEC_DISTILL_DISABLE DEVBREW_SKIP_HOOKS
REAL="$ROOT/plugins/spec-distill/scripts"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
mkdir -p "$T/claude-config" && export CLAUDE_CONFIG_DIR="$T/claude-config"   # 개발자 홈의 사용자 설정(devbrew.md)을 읽지 않는다
W="$T/work"; U="$T/up"; S="$T/scripts"; LOG="$S/calls.log"; CACHE="$W/.git/devbrew/control-plane.json"
SLONG="$ROOT/plugins/spec-distill/tests/fixtures/statusline_long.py"   # 상태줄의 내용을 볼 때 — 제한 300초. 걸린 시간을 보는 확인은 control_plane.py 를 직접 부른다
export STATUSLINE_LONG_FAILS="$T/statusline-long-fails"   # 도우미의 실패가 모이는 곳 — 끝에서 비었는지 본다
RM="docs/superpowers/roadmaps/rm/roadmap.md"
g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
u() { git -C "$U" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
push_file() {  # push_file <경로> <내용> — 다른 사본(U)이 main 에 올리고 W 는 받기만 한다 — W 의 로컬 브랜치는 그대로다
  mkdir -p "$(dirname "$U/$1")" && printf '%s\n' "$2" > "$U/$1" && u add -- "$1" && u commit -qm "$1" \
    && u push -q origin main && g fetch -q origin && age "$W/.git/FETCH_HEAD" -86400   # 받은 시각을 하루 앞으로 — 부르는 동안 1분이 지나도 「받은 지 0분」
}
rmtext() { printf -- '---\ntype: roadmap\n---\n%s' "$1"; }   # 로드맵 표지(type: roadmap)를 단 글
calls() { if [ -f "$LOG" ]; then wc -l < "$LOG" | tr -d ' '; else echo 0; fi; }
sl()   { (cd "$W" && python3 "$SLONG" "$S/control_plane.py" </dev/null); }
show() { (cd "$W" && python3 "$S/control_plane.py" show "$@" </dev/null); }
age()  { python3 -I -c 'import os,sys,time; t=time.time()-int(sys.argv[2]); os.utime(sys.argv[1],(t,t))' "$1" "$2"; }

echo "=== 상태줄 도우미 — 실패를 숨기지 않는다 ==="
stub_cp() { mkdir -p "$T/$1" && printf '%s\n' "$2" 'def main(argv):' '    print("상태줄 — 시간 초과", globals().get("STATUSLINE_BUDGET"))' '    return 0' > "$T/$1/control_plane.py"; }
long_fail() { STATUSLINE_LONG_FAILS="$T/$1.fails" python3 "$SLONG" "$T/$1/control_plane.py" </dev/null 2>/dev/null; echo "rc $?"; }
stub_cp h-late 'STATUSLINE_BUDGET = 3.0'
assert_eq "$(long_fail h-late)" "상태줄 — 시간 초과 300.0
rc 97" "제한을 300초로 늘려 부르고, 그래도 시간 초과면 출력은 그대로 내고 rc 97"
assert_eq "$(wc -l < "$T/h-late.fails" | tr -d ' ')" "1" "그 실패가 기록 파일에 한 줄 남는다(양성 짝: 끝의 빈 기록 확인)"
stub_cp h-renamed 'BUDGET = 3.0'
assert_eq "$(long_fail h-renamed)" "rc 2" "제한 값의 이름이 바뀌면 3초로 돌지 않고 실패한다"
assert_eq "$(long_fail h-none)" "rc 1" "받은 경로에 파일이 없으면 실패한다"
mkdir -p "$T/h-broken" && cp "$REAL"/*.py "$T/h-broken/" && printf '\ndef gather(*a, **k):\n    raise KeyError("x")\n' >> "$T/h-broken/control_plane.py"   # 진짜 스크립트에서 상태 모으기만 깨뜨린다 — 내부 오류의 글자가 바뀌어도 잡는다
assert_eq "$(long_fail h-broken)" "검사 불가 — 상태줄 내부 오류(KeyError)
rc 1" "상태줄이 내부 오류를 내면 출력은 그대로 내고 실패한다"
assert_eq "$(cat "$T/h-renamed.fails" "$T/h-none.fails" "$T/h-broken.fails" | wc -l | tr -d ' ')" "3" "세 실패도 기록에 남는다"

# ── 픽스처 ────────────────────────────────────────────────────────────────────
git init -q --bare -b main "$T/origin.git"
git clone -q "$T/origin.git" "$U" 2>/dev/null
printf 'x\n' > "$U/README.txt" && u add README.txt && u commit -qm init && u push -q -u origin main
git clone -q "$T/origin.git" "$W" 2>/dev/null
push_file "$RM" "$(rmtext 로드맵)"
mkdir -p "$S"
cp "$REAL/control_plane.py" "$REAL/conductor_state.py" "$REAL/repo_defaults.py" \
  "$REAL/ledger_marker.py" "$REAL/roadmap_model.py" "$REAL/team_layout.py" "$REAL/section6.py" "$REAL/brief_body.py" "$REAL/suite_lock.py" \
  "$REAL/workflow_superpowers.py" "$REAL/legacy_names.py" "$REAL/state_path.py" "$S/"
# 기계 상태 읽기는 scripts/ 의 형제 .claude-plugin/plugin.json 에서 자기 판을 읽는다 — 사본(S · m-*)의 부모에도 둔다
mkdir -p "$T/.claude-plugin" && cp "$ROOT/plugins/spec-distill/.claude-plugin/plugin.json" "$T/.claude-plugin/"
cat > "$S/roadmap_status.py" <<'PY'
#!/usr/bin/env python3
"""테스트 대역 — 부를 때마다 calls.log 에 인자를 적고 stub-<로드맵 폴더>.json(없으면 report.json)을 낸다."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def render(report):
    return "대역 첫 줄 — 블록 %d개" % len(report.get("blocks") or [])


if __name__ == "__main__":
    with open(os.path.join(HERE, "calls.log"), "a", encoding="utf-8") as fh:
        fh.write(" ".join(sys.argv[1:]) + "\n")
    if os.path.exists(os.path.join(HERE, "hang.flag")):
        time.sleep(30)
    if os.path.exists(os.path.join(HERE, "garbage.flag")):
        print("상태 계산이 깨졌다")
        sys.exit(2)
    parts = sys.argv[1].split("/")
    path = os.path.join(HERE, "stub-%s.json" % (parts[-2] if len(parts) > 1 else ""))
    if not os.path.exists(path):
        path = os.path.join(HERE, "report.json")
    with open(path, encoding="utf-8") as fh:
        report = json.load(fh)
    print(json.dumps(report, ensure_ascii=False))
    sys.exit(report["exit"])
PY
cat > "$S/report.json" <<'JSON'
{"roadmap": "r", "source": "origin/main", "fetched_at": null, "notice": "", "overlaps": [],
 "unassigned": [], "orphans": ["S9"], "unknown_ids": [], "format_errors": [], "unknown_reasons": [], "exit": 1,
 "blocks": [
  {"id": "R1", "title": "하나", "kind": "bundle", "stage": "설계 중", "reason": "spec 있음", "task_status": "in_progress", "deps": [], "warnings": ["경고 하나"], "notes": []},
  {"id": "R2", "title": "둘", "kind": "bundle", "stage": "계획", "reason": "계획 있음", "task_status": "in_progress", "deps": ["R1"], "warnings": [], "notes": []},
  {"id": "R3", "title": "셋", "kind": "bundle", "stage": "준비", "reason": "의존 완료", "task_status": "pending", "deps": [], "warnings": [], "notes": []}]}
JSON
LINE="rm · 설계 1 · 구현 1 · 준비 1 · 경고 2 · 기본 브랜치 main · 받은 지 0분(어느 원격 · 브랜치든) · PR 캐시 없음"
STATE_DIR="$W/docs/superpowers/intent"
write_state() {  # write_state <폴더> <파일 이름> <조사 수 하나> — 진행 중 인터뷰 상태 파일
  mkdir -p "$1"
  printf -- '---\ntype: context-state\nseed: none\norchestration:\n  research_dispatches: {coverage_mapper: %s, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 0}\n  research_limit: 20\n---\n\n## audit §2 대기 줄\n\n- 포화 판정 1: 아직 — 빈 곳 1개\n' "$3" > "$1/$2"
}

echo "=== 상태줄 · 캐시(AC1 · AC4) ==="
assert_eq "$(sl)" "$LINE" "상태줄 모양"
assert_eq "$(calls)" "1" "양성 대조: 첫 호출은 상태 계산을 부른다"
assert_eq "$(head -n 1 "$LOG")" "$RM --json" "상태 계산 인자 = <경로> --json"
assert_eq "$(sl)" "$LINE" "캐시가 맞는 둘째 호출도 같은 줄"
assert_eq "$(calls)" "1" "캐시가 맞으면 상태 계산을 다시 부르지 않는다"
g branch -q topic
sl >/dev/null; assert_eq "$(calls)" "2" "키 요소 — 브랜치 머리 목록이 바뀌면 다시 계산"
sl >/dev/null; assert_eq "$(calls)" "2" "다시 맞으면 부르지 않는다"
push_file other.txt "다른 파일"
sl >/dev/null; assert_eq "$(calls)" "3" "키 요소 — origin/main 커밋만 바뀌어도(로드맵 그대로) 다시 계산"
push_file "$RM" "$(rmtext '로드맵 바뀜')"
sl >/dev/null; assert_eq "$(calls)" "4" "키 요소 — 대상 로드맵 사본이 바뀌면 다시 계산"
printf '# 내용이 바뀐 사본\n' >> "$S/state_path.py"   # 같은 내용을 다시 깔면 내용이 키에 들어도 드러나지 않는다
sl >/dev/null; assert_eq "$(calls)" "4" "state_path.py 의 내용이 바뀌어도 키가 아니므로 다시 계산하지 않는다"
write_state "$STATE_DIR" 2026-10-15-t-context.state.md 1
assert_eq "$(sl)" "$LINE · 컨텍스트 쌓기 조사 3/20" "진행 중 인터뷰 조각"
assert_eq "$(calls)" "4" "진행 중 컨텍스트 쌓기 상태 파일이 생겨도 상태 계산은 다시 부르지 않는다(인터뷰는 캐시 밖)"
age "$STATE_DIR/2026-10-15-t-context.state.md" 3000
assert_eq "$(sl)" "$LINE · 컨텍스트 쌓기 조사 3/20" "인터뷰 상태 파일 수정 시각이 바뀌어도 줄은 맞고"
assert_eq "$(calls)" "4" "상태 계산은 다시 부르지 않는다"
# 장치 칸 다섯(open_researcher 포함) · 기본 60. 마지막 칸이 0 이 아니어야 «마지막 칸 빠뜨림»이 보인다.
printf -- '---\ntype: context-state\nseed: none\norchestration:\n  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 1, open_researcher: 2}\n  research_limit: 60\n---\n' \
  > "$STATE_DIR/2026-10-19-o-context.state.md"
assert_eq "$(sl)" "$LINE · 컨텍스트 쌓기 조사 6/60 외 1" "장치 칸 다섯을 모두 더한다(open_researcher 2 포함)"
rm -f "$STATE_DIR/2026-10-19-o-context.state.md"
git -C "$W" worktree add -q --detach "$T/wt2" HEAD
sl2() { (cd "$T/wt2" && python3 "$SLONG" "$S/control_plane.py" </dev/null); }
sl >/dev/null; sl2 >/dev/null; base="$(calls)"
sl >/dev/null; sl2 >/dev/null; sl >/dev/null; sl2 >/dev/null
assert_eq "$(calls)" "$base" "worktree 둘이 번갈아 불러도 둘 다 캐시가 맞는다(서로의 칸을 밀지 않는다)"
write_state "$T/wt2/docs/superpowers/intent" 2026-10-15-w-context.state.md 5
sl >/dev/null; sl2 >/dev/null; sl >/dev/null; sl2 >/dev/null
assert_eq "$(calls)" "$base" "한쪽 worktree 에 인터뷰가 생겨도 다른 쪽 캐시를 밀지 않는다"
assert_contains "$(sl2)" "컨텍스트 쌓기 조사 7/20" "그 인터뷰는 그 worktree 에서만 보인다"
assert_not_contains "$(sl)" "7/20" "다른 worktree 의 인터뷰는 이쪽에 안 보인다"
git -C "$W" worktree remove --force "$T/wt2"
printf 'brief\n' > "$STATE_DIR/2026-10-15-t-context.md"
assert_eq "$(sl)" "$LINE" "짝 brief 가 생기면 진행 중이 아니다"
printf -- '---\ntype: context-state\n' > "$STATE_DIR/2026-10-16-u-context.state.md"
assert_eq "$(sl)" "$LINE · 컨텍스트 쌓기 셀 수 없음" "읽지 못한 상태 파일은 셀 수 없음 — 로드맵 부분은 그대로"
assert_contains "$(show)" "    docs/superpowers/intent/2026-10-16-u-context.state.md — 셀 수 없음(frontmatter 가 닫히지 않았다)" "지도에 사유"
rm -f "$STATE_DIR/2026-10-16-u-context.state.md"

echo "=== 받은 시각은 캐시 밖(AC13) ==="
sl >/dev/null; before="$(calls)"
assert_contains "$(sl)" "· 받은 지 0분" "양성 대조: 방금 받았으면 0분"
age "$W/.git/FETCH_HEAD" 600
assert_grep "$(sl)" "· 받은 지 1[0-5]분\(" "새 커밋 없이 FETCH_HEAD 만 바뀌어도 경과가 따라온다(부르는 동안 5분까지 지나도 된다)"
assert_eq "$(calls)" "$before" "그때 상태 계산은 다시 부르지 않는다"
assert_contains "$(show)" "대역 첫 줄" "지도 첫 줄은 상태 계산의 첫 줄"
g fetch -q origin && age "$W/.git/FETCH_HEAD" -86400

echo "=== 캐시를 못 쓸 때(AC5) ==="
printf 'not json' > "$CACHE"
out="$(show)"
assert_contains "$out" "캐시를 쓰지 못했다 — 캐시 파일이 깨져 있었다" "깨진 캐시 — 지도에 사유 한 줄"
assert_contains "$out" "R1 하나 — 설계 중 · spec 있음" "깨진 캐시 — 결과는 맞다"
printf 'not json' > "$CACHE"
assert_eq "$(sl)" "$LINE" "깨진 캐시 — 상태줄도 맞다"
rm -rf "$W/.git/devbrew"; printf 'x' > "$W/.git/devbrew"
out="$(show)"
assert_contains "$out" "캐시를 쓰지 못했다 — 캐시 파일을 쓰지 못했다" "쓸 수 없는 캐시 자리 — 사유 한 줄"
assert_contains "$out" "R1 하나 — 설계 중 · spec 있음" "쓸 수 없는 캐시 자리 — 결과는 맞다"
assert_eq "$(sl)" "$LINE" "쓸 수 없는 캐시 자리 — 상태줄도 맞다"
rm -f "$W/.git/devbrew"

echo "=== 동시 호출 ==="
rm -f "$CACHE"
for i in 1 2 3 4; do sl >/dev/null & done; wait
python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); sys.exit(0 if d.get("version")==1 else 1)' "$CACHE" \
  && ok "동시 호출 뒤에도 캐시는 온전한 JSON" || no "동시 호출 뒤 캐시가 깨졌다"
left="$(find "$W/.git/devbrew" -name '.control-plane.*' | wc -l | tr -d ' ')"
assert_eq "$left" "0" "임시 파일이 남지 않는다"

echo "=== 은퇴한 끄기 변수는 듣지 않는다(AC18) ==="
rm -f "$CACHE"
base_show="$(show)"
assert_contains "$base_show" "R1 하나" "양성 짝: 변수 없이 show 는 지도를 낸다"
assert_eq "$(sl)" "$LINE" "양성 짝: 변수 없이 상태줄은 한 줄을 낸다"
for sw in "DEVBREW_SPEC_DISTILL_DISABLE=1" "DEVBREW_SKIP_HOOKS=spec-distill:statusline" "DEVBREW_SKIP_HOOKS=x:y,spec-distill:statusline"; do
  out="$(cd "$W" && env "$sw" python3 "$SLONG" "$S/control_plane.py" </dev/null)"; rc=$?
  assert_eq "$out|$rc" "$LINE|0" "$sw — 상태줄이 빈 줄이 아니다"
  out="$(cd "$W" && env "$sw" python3 "$S/control_plane.py" show </dev/null)"; rc=$?
  assert_eq "$out|$rc" "$base_show|0" "$sw — show 가 같은 지도를 낸다"
  assert_not_contains "$out" "꺼져 있다" "$sw — show 가 꺼짐을 말하지 않는다"
  (cd "$W" && env "$sw" python3 "$S/control_plane.py" show --tasks </dev/null >/dev/null 2>&1); rc=$?
  assert_eq "$rc" "0" "$sw — show --tasks rc 0"
done

echo "=== 읽기 전용(AC7) ==="
rm -f "$CACHE"
s0="$(g status --porcelain --untracked-files=all)"; h0="$(g rev-parse HEAD)"; r0="$(g for-each-ref)"
sl >/dev/null; show >/dev/null; show --tasks >/dev/null 2>&1
assert_eq "$(g status --porcelain --untracked-files=all)" "$s0" "작업 트리 상태가 같다"
assert_eq "$(g rev-parse HEAD)|$(g for-each-ref)" "$h0|$r0" "HEAD 와 참조가 같다"
[ -f "$CACHE" ] && ok "양성 짝: 캐시는 git 디렉토리 안에 실제로 쓰였다" || no "캐시 파일이 없다 — 읽기 전용 단언이 공허하다"

echo "=== 작업 목록(AC3) ==="
out="$(show --tasks 2>/dev/null)"; rc=$?
assert_eq "$rc" "0" "작업 목록 rc 0"
assert_eq "$(printf '%s\n' "$out" | head -n 1)" "$(printf 'R1 하나 — 설계 중\tin_progress')" "첫 줄 = 제목 탭 상태"
cp "$S/report.json" "$S/stub-rm.json"
python3 -I -c 'import json,sys; p=sys.argv[1]; d=json.load(open(p,encoding="utf-8")); d["exit"]=3; d["unknown_reasons"]=["로드맵을 못 읽었다: x"]; json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False)' "$S/stub-rm.json"
rm -f "$CACHE"
out="$(show --tasks 2>"$T/err")"; rc=$?
assert_eq "$out|$rc" "|3" "상태 계산이 3 이면 표준 출력이 비고 rc 3"
assert_eq "$(cat "$T/err")" "검사 불가 — 로드맵을 못 읽었다: x" "사유는 표준 오류"
assert_eq "$(sl)" "rm · 설계 1 · 구현 1 · 준비 1 · 경고 2 · 기본 브랜치 main · 받은 지 0분(어느 원격 · 브랜치든) · PR 캐시 없음 · 검사 불가" "상태줄은 검사 불가 조각"
rm -f "$S/stub-rm.json" "$CACHE"

echo "=== 상태 계산이 깨짐 ==="
: > "$S/garbage.flag"
assert_eq "$(sl)" "rm · 설계 0 · 구현 0 · 준비 0 · 경고 없음 · 기본 브랜치 main · 받은 지 0분(어느 원격 · 브랜치든) · PR 캐시 없음 · 검사 불가" "JSON 이 아닌 출력은 검사 불가"
assert_contains "$(show)" "검사 불가: 상태 계산 출력을 읽지 못했다(rc 2)" "지도에 사유"
rm -f "$S/garbage.flag"
assert_eq "$(sl)" "$LINE" "깨진 출력은 캐시에 남지 않는다 — 고쳐지면 바로 정상 줄"
rm -f "$CACHE"

echo "=== 로드맵 여럿 · 고르기 ==="
printf '{"roadmap":"d","source":"origin/main","fetched_at":null,"notice":"","overlaps":[],"unassigned":[],"orphans":[],"unknown_ids":[],"format_errors":[],"unknown_reasons":[],"exit":0,"blocks":[{"id":"A1","title":"끝","kind":"bundle","stage":"머지됨","reason":"r","task_status":"completed","deps":[],"warnings":[],"notes":[]}]}\n' > "$S/stub-done.json"
push_file docs/superpowers/roadmaps/done/roadmap.md "$(rmtext '끝난 로드맵')"
assert_eq "$(sl)" "$LINE" "블록이 다 끝난 로드맵은 고르지 않는다"
push_file docs/superpowers/roadmaps/rn/roadmap.md "$(rmtext '둘째 로드맵')"
assert_eq "$(sl)" "rm 외 1 · 설계 2 · 구현 2 · 준비 2 · 경고 4 · 기본 브랜치 main · 받은 지 0분(어느 원격 · 브랜치든) · PR 캐시 없음" "로드맵 둘 — 첫 이름 + 외 1, 수는 합"
out="$(show --tasks 2>"$T/err")"; rc=$?
assert_eq "$out|$rc" "|2" "로드맵이 여럿인데 경로 없음 — rc 2"
out="$(show --tasks "docs/superpowers/roadmaps/rn/roadmap.md" 2>/dev/null)"; rc=$?
assert_eq "$rc|$(printf '%s\n' "$out" | wc -l | tr -d ' ')" "0|3" "경로를 주면 그 로드맵만"
out="$(show --tasks "$W/docs/superpowers/roadmaps/rn/roadmap.md" 2>/dev/null)"; rc=$?
assert_eq "$rc" "0" "절대 경로 인자도 레포 상대로 바뀐다"
assert_eq "$(tail -n 1 "$LOG")" "docs/superpowers/roadmaps/rn/roadmap.md --json" "절대 경로 → 상대 경로로 상태 계산에"
out="$(show -- -x 2>/dev/null)"; rc=$?
assert_eq "$rc" "2" "- 로 시작하는 경로는 사용법 오류"

echo "=== 설정 폴더가 다른 레포(R8 AC6 · AC29) ==="
P="$T/plan-work"
pg() { git -C "$P" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
pput() { mkdir -p "$(dirname "$P/$1")" && printf '%s\n' "$2" > "$P/$1"; }
git init -q --bare -b main "$T/plan-origin.git"
git clone -q "$T/plan-origin.git" "$P" 2>/dev/null
pput .devbrew.md "$(printf -- '---\nroadmaps_dir: plan/roadmaps/\n---')"
pput plan/roadmaps/pa/roadmap.md "$(rmtext 가)"
pput plan/roadmaps/pb/plan.md "$(rmtext 나)"
pput plan/roadmaps/pa/A1.md "$(printf -- '---\ntype: epic-bundle\n---')"
pput plan/roadmaps/pa/notes.md "# 메모"
pput plan/roadmaps/pa/deep/roadmap.md "$(rmtext 깊음)"
pput plan/roadmaps/pc/broken.md "$(printf -- '---\ntype: roadmap\n# 머리말이 닫히지 않았다')"
pput docs/superpowers/roadmaps/dz/roadmap.md "$(rmtext 기본폴더)"
pput templates/roadmap-template.md "$(rmtext 템플릿)"
pg add -A && pg commit -qm init && pg push -q -u origin main && pg remote set-head origin --auto >/dev/null \
  || no "픽스처: 설정 폴더가 다른 레포를 만들지 못했다"
WANT="$(printf '%s\n' plan/roadmaps/pa/roadmap.md plan/roadmaps/pb/plan.md plan/roadmaps/pc/broken.md)"
cp_list="$(python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import control_plane as cp
r = cp.Repo(sys.argv[2], cp.Deadline(30)); tree, folder, why = cp.listing_full(r, cp.default_ref(r)[0])[:3]
print("\n".join(cp.candidates(r, tree, folder)[0])); print(why or "사유 없음")' "$S" "$P")"
assert_eq "$cp_list" "$WANT
사유 없음" "상태줄 후보: 설정 폴더 바로 아래 폴더의 type: roadmap 과 못 읽는 후보만(기본 폴더 · 템플릿 · 두 단계 · 다른 표지 아님)"
ledger_out="$(python3 "$REAL/conductor_ledger.py" --root "$P" roadmaps)"
ledger_list="$(printf '%s\n' "$ledger_out" | cut -f1 | sort)"
assert_eq "$ledger_list" "$WANT" "로드맵 목록(conductor_ledger roadmaps)도 같은 목록"
assert_eq "$(printf '%s\n' "$ledger_out" | grep '^plan/roadmaps/pc/broken\.md	')" \
  "$(printf 'plan/roadmaps/pc/broken.md\t검사 불가 — 머리말이 닫히지 않았다')" "로드맵 목록: 머리말을 못 읽은 후보의 검사 불가 줄에 사유가 붙는다"
for p in plan/roadmaps/pa/roadmap.md plan/roadmaps/pb/plan.md; do
  row="$(printf '%s\n' "$ledger_out" | grep -F "$p	" | cut -f2-)"
  assert_eq "$row" "검사 불가 — frontmatter source_brief 가 없다" \
    "로드맵 목록: 상태 계산이 검사 불가인 ${p} 에 상태 계산의 첫 사유가 붙는다"
done
LS="$T/ledger-scripts"; cp -RL "$REAL" "$LS"   # 링크는 설치본처럼 풀어 싣는다(suite_lock.py 는 shared/ 링크)
printf 'import sys\nprint("JSON 아님")\nsys.exit(2)\n' > "$LS/roadmap_status.py"
row="$(python3 "$LS/conductor_ledger.py" --root "$P" roadmaps | grep -F "plan/roadmaps/pa/roadmap.md	" | cut -f2-)"
assert_eq "$row" "검사 불가 — 상태 계산 출력을 읽지 못했다(rc 2)" "로드맵 목록: 상태 계산 출력이 JSON 이 아니면 그 rc 를 사유로"
before="$(calls)"
pline="$(cd "$P" && python3 "$SLONG" "$S/control_plane.py" </dev/null)"
assert_contains "$pline" "검사 불가" "상태줄: 머리말을 못 읽는 후보는 검사 불가로 센다(조용히 빼지 않는다)"
assert_eq "$(tail -n +"$((before + 1))" "$LOG" | sort | tr '\n' '|')" \
  "plan/roadmaps/pa/roadmap.md --json|plan/roadmaps/pb/plan.md --json|" "상태줄: 상태 계산은 찾은 로드맵에만 부른다"
assert_contains "$(cd "$P" && python3 "$S/control_plane.py" show </dev/null)" "plan/roadmaps/pc/broken.md" "지도: 못 읽는 후보의 경로를 보인다"
cat > "$T/catcount.py" <<'PY'
"""gather 를 두 번 돌려 로드맵 후보 글 읽기(cat-file, 레포 설정 파일 제외) 수를 센다. fail 모드는 첫 번째에 pa 읽기를 실패시킨다."""
import os
import subprocess
import sys

sys.path.insert(0, sys.argv[1])
import control_plane as cp  # noqa: E402

P, mode = sys.argv[2], sys.argv[3]


def rev(spec):
    return subprocess.run(["git", "-C", P, "rev-parse", spec], capture_output=True, encoding="utf-8").stdout.strip()


settings, pa = rev("origin/HEAD:.devbrew.md"), rev("origin/HEAD:plan/roadmaps/pa/roadmap.md")
orig, log, fail, procs = cp.Repo.raw, [], set(), []


def raw(self, *args, data=None):
    if args[0] == "cat-file" and args[1:] == ("--batch",):
        shas = data.decode("ascii").split()
        log.extend(shas)
        procs.append(len(shas))
        data = "".join(s + "\n" for s in shas if s not in fail).encode("ascii")   # 실패시킬 blob 은 빼고 묻는다
    elif args[0] == "cat-file" and args[-1] != settings:
        log.append(args[-1])
        procs.append(1)
    return orig(self, *args, data=data)


cp.Repo.raw = raw
try:
    os.unlink(os.path.join(P, ".git", "devbrew", "control-plane.json"))
except FileNotFoundError:
    pass


def gather():
    del log[:], procs[:]
    v = cp.gather(P, None, cp.Deadline(30), {}, detail=False)
    return len(log), dict((p, r.get("exit")) for p, r in v["items"])


if mode == "fail":
    fail.add(pa)
n1, items1 = gather()
procs1 = len(procs)
fail.clear()
n2, items2 = gather()
pa_path = "plan/roadmaps/pa/roadmap.md"
print("%s:%d %s:%d pa=%s>%s procs=%d" % ("miss" if n1 else "none", n1, "hit" if not n2 else "read", n2,
                                         items1.get(pa_path), items2.get(pa_path), procs1))
PY
out="$(python3 "$T/catcount.py" "$S" "$P" hit)"
case "$out" in miss:*" hit:0 "*) ok "캐시가 맞으면 로드맵 후보 글을 하나도 읽지 않는다(cat-file 0) — $out" ;;
  *) no "캐시가 맞을 때도 후보 글을 읽는다 — $out" ;; esac
assert_contains "$out" "miss:5 " "양성 대조: 캐시가 없으면 로드맵 자리의 .md 다섯을 읽는다(pa 셋 · pb · pc)"
assert_contains "$out" " procs=1" "캐시가 없을 때 후보 글은 git 한 번(cat-file --batch)으로 읽는다 — 파일 수만큼 부르지 않는다"
out="$(python3 "$T/catcount.py" "$S" "$P" fail)"
assert_contains "$out" "pa=3>1" "읽기 실패는 검사 불가로 보이되 캐시에 남지 않는다 — 다시 읽으면 상태 계산이 돈다($out)"
assert_not_contains "$out" " hit:0 " "읽기 실패 뒤 둘째 호출은 캐시를 쓰지 않고 다시 읽는다"
pput .devbrew.md "$(printf -- '---\nroadmaps_dir: plan/roadmaps/\ntypo_key: x\n---')"
pg commit -qam typo && pg push -q origin main || no "픽스처: 깨진 설정을 올리지 못했다"
assert_contains "$(cd "$P" && python3 "$SLONG" "$S/control_plane.py" </dev/null)" "검사 불가" "상태줄: 레포 설정이 깨지면 기본 폴더로 조용히 찾지 않고 검사 불가"
assert_contains "$(cd "$P" && python3 "$S/control_plane.py" show </dev/null)" "typo_key" "지도: 깨진 설정의 사유를 보인다"

echo "=== 레포 밖 · 표준 입력 작업 디렉토리 ==="
mkdir -p "$T/plain"
assert_eq "$(cd "$T/plain" && python3 "$SLONG" "$S/control_plane.py" </dev/null)" "" "레포 밖 — 빈 줄"
# 입력은 부르기 전에 다 써 둔다(하나는 파일, 하나는 쓰는 쪽을 닫은 파이프) — 쓰면서 부르면 쓰는 쪽이 0.5초(STDIN_WAIT) 넘게 늦을 때 버려지고, 도우미는 이 제한을 늘리지 않는다
piped() {  # piped <글> <명령…> — 글을 파이프에 다 쓰고 쓰는 쪽을 닫은 뒤에 명령을 부른다. 글은 파이프 버퍼에 들어갈 만큼 짧아야 한다
  python3 -I -c 'import os, sys
r, w = os.pipe()
os.write(w, os.fsencode(sys.argv[1]))
os.close(w)
os.dup2(r, 0)
os.execvp(sys.argv[2], sys.argv[2:])' "$@"
}
printf '{"workspace":{"current_dir":"%s"}}' "$W" > "$T/stdin.json"
out="$(cd "$T/plain" && python3 "$SLONG" "$S/control_plane.py" < "$T/stdin.json")"
assert_contains "$out" "rm 외 1 · " "표준 입력 JSON 의 workspace.current_dir 를 쓴다"
out="$(cd "$T/plain" && piped "{\"cwd\":\"$W\"}" python3 "$SLONG" "$S/control_plane.py")"
assert_contains "$out" "rm 외 1 · " "표준 입력 JSON 의 cwd 도 쓴다"
git init -q "$T/noorigin"
assert_eq "$(cd "$T/noorigin" && python3 "$SLONG" "$S/control_plane.py" </dev/null)" "" "origin 없는 레포 — 빈 줄"
mkdir -p "$T/noorigin/docs/superpowers/intent"
write_state "$T/noorigin/docs/superpowers/intent" 2026-10-15-v-context.state.md 2
assert_eq "$(cd "$T/noorigin" && python3 "$SLONG" "$S/control_plane.py" </dev/null)" "컨텍스트 쌓기 조사 4/20" "로드맵 없이 진행 중 인터뷰 — 인터뷰 조각만"

echo "=== 진짜 상태 계산과의 인자 계약 ==="
out="$(cd "$W" && python3 "$REAL/control_plane.py" show docs/superpowers/roadmaps/none/roadmap.md)"
assert_contains "$out" "로드맵이 아직 기본 브랜치(origin/main)에 없다" "기본 브랜치에 없는 로드맵 — 없음 줄"
out="$(cd "$W" && python3 "$REAL/control_plane.py" show --tasks docs/superpowers/roadmaps/none/roadmap.md 2>"$T/err4")"; rc=$?
assert_eq "$out|$rc" "|4" "작업 목록: 기본 브랜치에 없는 로드맵 → 표준 출력 비고 rc 4"
assert_contains "$(cat "$T/err4")" "--roadmap-file" "작업 목록: 머지 전이면 작업 트리 사본으로 계산하라는 안내(표준 오류)"

# origin/HEAD 만 없는 레포 — 「로드맵 없음」이 아니라 기본 브랜치를 모른다고 말한다
git clone -q "$T/origin.git" "$T/nohead" 2>/dev/null
git -C "$T/nohead" remote set-head origin -d >/dev/null 2>&1
out="$(cd "$T/nohead" && python3 "$REAL/control_plane.py" show </dev/null)"
assert_contains "$out" "기본 브랜치를 알 수 없다" "origin/HEAD 없음: show 는 기본 브랜치를 모른다고 말한다"
assert_not_contains "$out" "로드맵 없음" "origin/HEAD 없음: 「로드맵 없음」으로 뭉개지 않는다"
out="$(cd "$T/nohead" && python3 "$REAL/control_plane.py" show --tasks </dev/null 2>"$T/err5")"; rc=$?
assert_eq "$out|$rc" "|3" "origin/HEAD 없음: 작업 목록은 비고 rc 3"
assert_contains "$(cat "$T/err5")" "기본 브랜치를 알 수 없다" "origin/HEAD 없음: 사유가 표준 오류에"
assert_eq "$(cd "$T/nohead" && python3 "$SLONG" "$REAL/control_plane.py" </dev/null)" "" "origin/HEAD 없음: 상태줄은 조용하다"

echo "=== 변이(AC11) — 통과가 정답인 단언이 이빨을 갖는가 ==="
mutant() {  # mutant <이름> <옛 글자> <새 글자> — 대역 폴더 사본에 한 곳을 바꾼다. 못 심으면 계측기 고장
  rm -rf "$T/m-$1"; cp -R "$S" "$T/m-$1"; rm -f "$T/m-$1/calls.log"
  python3 -I -c 'import sys
p, old, new = sys.argv[1:4]
t = open(p, encoding="utf-8").read()
if t.count(old) != 1:
    sys.exit(1)
open(p, "w", encoding="utf-8").write(t.replace(old, new))' "$T/m-$1/control_plane.py" "$2" "$3" \
    || no "변이 심기 실패: $1 — '$2' 가 정확히 한 번 있지 않다"
}
mcalls() { if [ -f "$T/m-$1/calls.log" ]; then wc -l < "$T/m-$1/calls.log" | tr -d ' '; else echo 0; fi; }
msl() { (cd "$W" && python3 "$SLONG" "$T/m-$1/control_plane.py" </dev/null); }

# 각 변이: 캐시를 비우고 한 번 → 호출 수 c1 → 그 요소만 바꾸고 한 번 → c2. 원본은 위 단언에서 c2 > c1 이었다.
mutant hit "    if hit is not None:" "    if False:"
rm -f "$CACHE"; msl hit >/dev/null; c1="$(mcalls hit)"; msl hit >/dev/null; c2="$(mcalls hit)"
[ "$c2" -gt "$c1" ] && ok "변이 잡힘: 캐시를 안 쓰면 호출 수 단언이 RED" || no "변이 생존: 캐시 끄기($c1 → $c2)"
mutant refs 'main or "-", refs_hash,' 'main or "-", "refs",'
rm -f "$CACHE"; msl refs >/dev/null; c1="$(mcalls refs)"; g branch -q topic2; msl refs >/dev/null; c2="$(mcalls refs)"
[ "$c1" -gt 0 ] && [ "$c2" = "$c1" ] && ok "변이 잡힘: 브랜치 요소를 빼면 브랜치 단언이 RED" || no "변이 생존: 브랜치 요소($c1 → $c2)"
mutant main 'mode, main or "-",' 'mode, "-",'
rm -f "$CACHE"; msl main >/dev/null; c1="$(mcalls main)"; push_file other2.txt "또"; msl main >/dev/null; c2="$(mcalls main)"
[ "$c1" -gt 0 ] && [ "$c2" = "$c1" ] && ok "변이 잡힘: origin/main 요소를 빼면 커밋 단언이 RED" || no "변이 생존: origin/main 요소($c1 → $c2)"
mutant stamps 'interview = read_interviews(files, folder_error, deadline)  # 캐시 밖' 'interview = {"items": [], "errors": []}  # 캐시 밖'
write_state "$STATE_DIR" 2026-10-15-t-context.state.md 1; rm -f "$STATE_DIR/2026-10-15-t-context.md"
rm -f "$CACHE"; msl stamps >/dev/null
mutant stampsctl 'interview = read_interviews(files, folder_error, deadline)  # 캐시 밖' 'interview = read_interviews(files, folder_error, deadline)  # 캐시 밖'
[[ "$(msl stampsctl)" == *"컨텍스트 쌓기 조사 3/20" ]] && ok "양성 대조: 변이 없는 사본은 인터뷰 조각을 낸다" || no "양성 대조 실패 — 아래 단언이 공허하다"
[[ "$(msl stamps)" != *"컨텍스트 쌓기 조사"* ]] && ok "변이 잡힘: 인터뷰를 안 읽으면 인터뷰 조각 단언이 RED" || no "변이 생존: 인터뷰 읽기"
rm -rf "$W/docs/superpowers/intent"
mutant place 'Path(repo.cwd, common) / "devbrew"' 'Path(repo.cwd) / "devbrew"'
s0="$(g status --porcelain --untracked-files=all)"; msl place >/dev/null
[ "$(g status --porcelain --untracked-files=all)" != "$s0" ] && ok "변이 잡힘: 캐시를 작업 트리에 쓰면 읽기 전용 단언이 RED" || no "변이 생존: 캐시 자리"
rm -rf "$W/devbrew"

echo "=== 표시 명령이 멈추지 않는다(멈춘 하위 프로세스 · 닫히지 않는 입력 · 큰 파일) ==="
timed() {  # timed <초> <명령…> — 출력 끝에 「@<걸린 초>」. 상한을 넘기면 묶음째 죽이고 TIMEOUT. 표준 입력은 물려받는다
  python3 -I -c 'import os, signal, subprocess, sys, time
lim = float(sys.argv[1]); t = time.monotonic()
p = subprocess.Popen(sys.argv[2:], stdout=subprocess.PIPE, start_new_session=True)
try:
    out, _ = p.communicate(timeout=lim)
    sys.stdout.write(out.decode("utf-8", "replace").rstrip("\n") + "@%.1f" % (time.monotonic() - t))
except subprocess.TimeoutExpired:
    os.killpg(p.pid, signal.SIGKILL)
    p.communicate()
    sys.stdout.write("TIMEOUT")' "$@"
}
within() {  # within <timed 출력> <초> — 시간 안에 끝났는가
  [ "$1" != "TIMEOUT" ] && awk -v e="${1##*@}" -v l="$2" 'BEGIN { exit !(e + 0 < l + 0) }'
}
body() { printf '%s' "${1%@*}"; }
slfifo() { body "$(cd "$W" && timed 330 python3 "$SLONG" "$S/control_plane.py" </dev/null)"; }   # 파이프가 놓인 자리의 내용 — 상태줄의 제한은 막힌 열기를 끊지 못하니 도우미의 300초보다 긴 바깥 상한을 둔다
alive() {  # alive <pid 파일> — 아직 돌고 있는 pid 수. 끝났는데 부모가 거두지 않은 것(Z)은 세지 않는다
  n=0; for pid in $(cat "$1" 2>/dev/null); do running "$pid" && n=$((n + 1)); done; echo "$n"
}
HANG="$T/hang"; mkdir -p "$HANG"
printf '#!/bin/sh\nsleep 30 &\necho $! >> "%s/orphans"\nwait\n' "$HANG" > "$HANG/git"; chmod +x "$HANG/git"
LINE2="rm 외 1 · 설계 2 · 구현 2 · 준비 2 · 경고 4 · 기본 브랜치 main · 받은 지 0분(어느 원격 · 브랜치든) · PR 캐시 없음"

rm -f "$CACHE"
out="$(cd "$W" && timed 15 env PATH="$HANG:$PATH" python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 6 && ok "멈춘 git — 상태줄이 시간 안에 끝난다(${out##*@}초)" || no "멈춘 git 에 상태줄이 막혔다: $out"
assert_eq "$(body "$out")" "상태줄 — 시간 초과" "기억한 줄이 없으면 시간 초과 한 줄"
[ -s "$HANG/orphans" ] && ok "양성 짝: 멈춘 git 대역이 실제로 불렸다" || no "멈춘 git 대역이 불리지 않았다 — 위 단언이 공허하다"
assert_eq "$(alive "$HANG/orphans")" "0" "시간 초과 뒤 하위 프로세스(손자까지)가 남지 않는다"
assert_eq "$(sl)" "$LINE2" "양성 대조: 진짜 git 이면 정상 줄(그리고 이 줄을 기억한다)"

: > "$S/hang.flag"; g branch -q t-hang
out="$(cd "$W" && timed 15 python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 6 && ok "멈춘 상태 계산 — 상태줄이 시간 안에 끝난다(${out##*@}초)" || no "멈춘 상태 계산에 막혔다: $out"
assert_eq "$(body "$out")" "$LINE2 · 시간 초과" "기억한 마지막 줄 + 시간 초과"
rm -f "$S/hang.flag"

out="$( (printf '{"cwd": "'; sleep 4) | (cd "$W" && timed 15 python3 "$S/control_plane.py" statusline) )"
within "$out" 3 && ok "닫히지 않는 표준 입력 — 기다리지 않는다(${out##*@}초)" || no "닫히지 않는 표준 입력에 막혔다: $out"
out="$( (printf '{"cwd": "'; sleep 4) | (cd "$W" && python3 "$SLONG" "$S/control_plane.py") )"
assert_eq "$out" "$LINE2" "읽다 만 입력은 버리고 프로세스 cwd 를 쓴다"

# 64KB 를 넘는 상태 파일 — 라운드 도중(결과 문서 없음)과 마무리 도중(결과 문서 + finished: no)이 진행 중으로 나오고 조사 수를 센다
write_state "$STATE_DIR" 2026-10-16-round-context.state.md 1
write_state "$STATE_DIR" 2026-10-16-close-context.state.md 2
python3 -I -c 'import sys
round_f, close_f = sys.argv[1:]
text = open(close_f, encoding="utf-8").read()
open(close_f, "w", encoding="utf-8").write(text.replace("type: context-state\n", "type: context-state\nfinished: no\n", 1))
for path in (round_f, close_f):
    with open(path, "a", encoding="utf-8") as fh:
        fh.write("\n## R1\n\n" + "가나다라 마바사\n" * 10000)' "$STATE_DIR/2026-10-16-round-context.state.md" "$STATE_DIR/2026-10-16-close-context.state.md"
printf 'brief\n' > "$STATE_DIR/2026-10-16-close-context.md"
age "$STATE_DIR/2026-10-16-round-context.state.md" 3000
assert_eq "$(sl)" "$LINE2 · 컨텍스트 쌓기 조사 4/20 외 1" "64KB 를 넘는 진행 중 파일 둘 — 상태줄이 조사 수를 센다"
out="$(show)"
assert_contains "$out" "컨텍스트 쌓기: 진행 중 2개" "64KB 를 넘는 진행 중 파일 둘 — 상태 화면이 진행 중으로 센다"
assert_contains "$out" "2026-10-16-round-context.state.md — 조사 3/20 · 마지막 사건: 포화 판정 1" "라운드 도중 파일의 조사 수와 마지막 사건"
assert_contains "$out" "2026-10-16-close-context.state.md — 조사 4/20" "마무리 도중 파일의 조사 수"
rm -f "$STATE_DIR"/*

STATE_MAX="$(python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import control_plane as c; print(c.STATE_MAX_BYTES)' "$S")"
python3 -I -c 'import sys
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("---\ntype: context-state\n  research_limit: " + "9" * 30000000 + "\n---\n")' "$STATE_DIR/2026-10-17-big-context.state.md"
python3 -I -c 'import sys
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("---\ntype: context-state\norchestration:\n  research_dispatches: {a: 1}\n  research_limit: " + "9" * 60000 + "\n---\n")' "$STATE_DIR/2026-10-18-digits-context.state.md"
out="$(cd "$W" && timed 15 python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 2.5 && ok "큰 상태 파일 · 긴 숫자 — 시간 안에 끝난다(${out##*@}초)" || no "큰 상태 파일에 막혔다: $out"
assert_eq "$(sl)" "$LINE2 · 컨텍스트 쌓기 셀 수 없음" "큰 상태 파일은 셀 수 없음 — 로드맵 부분은 그대로"
out="$(show)"
assert_contains "$out" "2026-10-17-big-context.state.md — 셀 수 없음(파일이 ${STATE_MAX}바이트를 넘는다)" "사유: 크기 상한"
assert_contains "$out" "2026-10-18-digits-context.state.md — 셀 수 없음(research_limit 가 수가 아니다" "사유: 수의 자릿수 상한"
long="$(printf '%s\n' "$out" | awk 'length($0) > 400' | wc -l | tr -d ' ')"
assert_eq "$long" "0" "사유는 줄여 낸다 — 400바이트 넘는 줄이 없다"
rm -f "$STATE_DIR"/*
i=0; while [ "$i" -le 200 ]; do : > "$STATE_DIR/2026-10-19-n$i-context.state.md"; i=$((i + 1)); done
assert_contains "$(show)" "진행 중 컨텍스트 쌓기 상태 파일이 200개를 넘는다(201개)" "진행 중 상태 파일 수 상한"
i=0; while [ "$i" -le 200 ]; do : > "$STATE_DIR/2026-10-19-n$i-context.md"; i=$((i + 1)); done
out="$(show)"
assert_contains "$out" "컨텍스트 쌓기: 진행 중 없음" "짝 brief 가 있는 상태 파일은 상한에 세지 않는다"
assert_not_contains "$out" "개를 넘는다" "끝난 인터뷰가 많아도 셀 수 없음이 아니다"
rm -f "$STATE_DIR"/*
mkfifo "$STATE_DIR/2026-10-20-pipe-context.state.md"
mkfifo "$T/fifo"; ln -s "$T/fifo" "$STATE_DIR/2026-10-20-link-context.state.md"
out="$(cd "$W" && timed 15 python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 6 && ok "파이프 · 파이프로 가는 링크 — 기다리지 않는다(${out##*@}초)" || no "파이프에 상태줄이 막혔다: $out"
assert_eq "$(slfifo)" "$LINE2 · 컨텍스트 쌓기 셀 수 없음" "파이프 · 링크 상태 파일은 셀 수 없음"
# 파이프를 열고 기다리게 되면 끝나지 않는다 — 상한이 있어야 멈추지 않고 실패한다. 빠르기를 재는 것이 아니라 60초를 준다:
# 이 호출은 0.3초 걸린다(2026-12-27, 1분 부하 11 에서 열 번). 부하 때문에 200배 느려져도 실패하지 않는다.
out="$(cd "$W" && timed 60 python3 "$S/control_plane.py" show </dev/null)"
assert_contains "$out" "2026-10-20-pipe-context.state.md — 셀 수 없음(일반 파일이 아니다)" "사유: 일반 파일이 아니다"
assert_contains "$out" "2026-10-20-link-context.state.md — 셀 수 없음(읽지 못했다(" "링크는 따라가지 않는다"
rm -rf "$STATE_DIR"; mkdir -p "$T/real-interview"; ln -s "$T/real-interview" "$STATE_DIR"
assert_contains "$(show)" "의도 폴더 경로에 링크가 있다: docs/superpowers/intent" "링크된 의도 폴더는 읽지 않는다"
rm -f "$STATE_DIR"

# 변이 — 위 단언들이 이빨을 갖는가
mutant group 'os.killpg(proc.pid, signal.SIGKILL)' 'proc.kill()'
rm -f "$CACHE" "$HANG/orphans"
(cd "$W" && timed 15 env PATH="$HANG:$PATH" python3 "$T/m-group/control_plane.py" statusline </dev/null) >/dev/null
[ "$(alive "$HANG/orphans")" -gt 0 ] && ok "변이 잡힘: 묶음째 죽이지 않으면 남은 하위 프로세스 단언이 RED" || no "변이 생존: 프로세스 묶음"
for pid in $(cat "$HANG/orphans" 2>/dev/null); do kill "$pid" 2>/dev/null; done
mutant budget 'STATUSLINE_BUDGET = 3.0' 'STATUSLINE_BUDGET = 60.0'
# 예산을 60초로 늘리면 멈춘 git 앞에서 상태줄이 끝나지 않는다. 상한 6.5초는 위 멈춘 git 단언(within 6)의 허용보다
# 0.5초 길어 그 단언이 RED 가 되는지만 보고, 60초를 기다리지 않는다
out="$(cd "$W" && timed 6.5 env PATH="$HANG:$PATH" python3 "$T/m-budget/control_plane.py" statusline </dev/null)"
within "$out" 6 && no "변이 생존: 상태줄 시간 예산" || ok "변이 잡힘: 예산을 늘리면 시간 단언이 RED"
for pid in $(cat "$HANG/orphans" 2>/dev/null); do kill "$pid" 2>/dev/null; done
mutant stdin 'end = time.monotonic() + STDIN_WAIT' 'end = time.monotonic() + 30'
out="$( (printf '{"cwd": "'; sleep 4) | (cd "$W" && timed 15 python3 "$T/m-stdin/control_plane.py" statusline) )"
within "$out" 3 && no "변이 생존: 표준 입력 대기 상한" || ok "변이 잡힘: 입력을 끝까지 기다리면 시간 단언이 RED"
mutant digits 'value.isdigit() and len(value) <= 9' 'value.isdigit()'
mkdir -p "$STATE_DIR"
python3 -I -c 'import sys
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("---\ntype: context-state\norchestration:\n  research_dispatches: {a: 1}\n  research_limit: " + "9" * 60000 + "\n---\n")' "$STATE_DIR/2026-10-18-digits-context.state.md"
out="$(cd "$W" && timed 30 python3 "$T/m-digits/control_plane.py" show </dev/null)"
assert_contains "$out" "2026-10-18-digits-context.state.md" "양성 짝: 자릿수 변이 실행이 그 상태 파일을 봤다"
case "$out" in *"research_limit 가 수가 아니다"*) no "변이 생존: 자릿수 상한" ;; *) ok "변이 잡힘: 자릿수 상한이 없으면 사유 단언이 RED" ;; esac
rm -rf "$STATE_DIR"
mutant cap 'STATE_MAX_BYTES = 4 << 20' 'STATE_MAX_BYTES = 1 << 26'
mkdir -p "$STATE_DIR"
python3 -I -c 'import sys
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("---\ntype: context-state\n  research_limit: " + "9" * 30000000 + "\n---\n")' "$STATE_DIR/2026-10-17-big-context.state.md"
out="$(cd "$W" && python3 "$T/m-cap/control_plane.py" show </dev/null)"
assert_contains "$out" "2026-10-17-big-context.state.md — 셀 수 없음(" "양성 짝: 크기 변이 실행이 그 상태 파일을 봤다"
case "$out" in *"바이트를 넘는다"*) no "변이 생존: 크기 상한" ;; *) ok "변이 잡힘: 크기 상한이 없으면 사유 단언이 RED" ;; esac
rm -rf "$STATE_DIR"
mutant nonblock 'os.O_RDONLY | os.O_NONBLOCK | getattr(os, "O_NOFOLLOW", 0)' 'os.O_RDONLY'
mkdir -p "$STATE_DIR"
mkfifo "$STATE_DIR/2026-10-20-pipe-context.state.md"
# 상한 6.5초는 위 파이프 단언(「파이프 · 파이프로 가는 링크 — 기다리지 않는다」 의 within 6)의 허용보다 0.5초 길다
# — 그 안에 끝나는 느린 실행을 멈춤으로 세지 않는다
out="$(cd "$W" && timed 6.5 python3 "$T/m-nonblock/control_plane.py" statusline </dev/null)"
assert_eq "$out" "TIMEOUT" "변이 잡힘: 파이프를 막힘 없이 열지 않으면 상태줄이 멈춘다(시간 단언이 RED)"
rm -rf "$STATE_DIR"

echo "=== 기계 상태 덧씌우기 — 배선 · 캐시 · 상한 ==="
MPATH="$(python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import conductor_state as c; print(c.machine_path(sys.argv[2], sys.argv[3]))' "$REAL" "$W/.claude/spec-distill" "$RM")"
LEDGER="$T/exec-ledger.md"
printf '# SDD ledger — plan: p\nTask 1: Ruling: 가 — 왜 — 비용\n' > "$LEDGER"
write_machine() {  # write_machine <PR 상태> <원장 경로> [<번호>:<상태>:<교차 레포>:<base> …] — 진짜 기계 상태 파일을 쓴다.
  # 첫 줄은 이 레포에서 main 으로 연 #12, 뒤 인자는 그 뒤에 적는 feature/a 의 줄들(적힌 차례 그대로)
  mkdir -p "$(dirname "$MPATH")"
  python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import conductor_state as c
d = c.empty()
def row(num, state, cross, base):
    return {"브랜치": "feature/a", "번호": num, "상태": state, "확인한 때": "2026-10-17 10:00",
            "headRefOid": "a" * 40, "교차 레포": cross, "baseRefName": base, "mergeCommit": "-",
            "쓴 세션": "session-aaaa1111"}
d["PR"].append(row("#12", sys.argv[4], "아니오", "main"))
for extra in sys.argv[6:]:
    d["PR"].append(row(*extra.split(":")))
d["실행 원장"].append({"에픽": "R5", "계획": "p.md", "원장": sys.argv[5], "읽은 줄": "0"})
open(sys.argv[2], "w", encoding="utf-8").write(c.render_machine(sys.argv[3], d))' "$REAL" "$MPATH" "$RM" "$@"
}
python3 -I -c 'import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
d["blocks"] = [{"id": "R5", "title": "다섯", "kind": "bundle", "stage": "구현 끝", "reason": "계획 구현 대조 있음",
                "task_status": "in_progress", "deps": [], "warnings": [], "notes": [],
                "branch_states": [{"branch": "feature/a", "tip": "abcdef12", "merged": None}]}]
d["orphans"] = []; d["exit"] = 0
json.dump(d, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)' "$S/report.json" "$S/stub-rm.json"
rm -f "$CACHE" "$MPATH"
out="$(show)"
assert_contains "$out" "    PR: 알 수 없음 — PR 캐시에 없다 — 리더가 채운다" "PR 캐시에 그 브랜치 줄이 없으면 리더가 채운다고 밝힌다(gh 를 부르지 않는다)"
assert_contains "$(sl)" "· PR 캐시 없음" "상태줄: 기계 상태가 없으면 PR 캐시 없음"
write_machine 열림 "$LEDGER"
CALLS_BEFORE="$(calls)"
sl >/dev/null
[ "$(calls)" -gt "$CALLS_BEFORE" ] && ok "PR 캐시 줄이 생기면 다시 계산한다(결과 캐시 열쇠에 PR 캐시 지문)" || no "PR 캐시 줄이 생기면 다시 계산한다(결과 캐시 열쇠에 PR 캐시 지문) — 호출 수 $CALLS_BEFORE → $(calls)"
out="$(show)"
assert_contains "$out" "R5 다섯 — PR · #12 열림(PR 캐시)" "PR 캐시의 열린 PR 이 단계를 PR 로 바꾼다(gather 배선)"
assert_contains "$out" "    PR: #12 열림(PR 캐시)" "PR 줄"
assert_contains "$out" "    R5: Task 1: Ruling: 가 — 왜 — 비용" "실행 원장의 판정 줄"
assert_grep "$(sl)" ' · PR 캐시 [0-9]+시간 전$' "상태줄: PR 캐시의 나이(가장 최근 확인한 때, 네트워크 없음)"
CALLS_BEFORE="$(calls)"
write_machine 닫힘 "$LEDGER"
sl >/dev/null
out="$(show)"
[ "$(calls)" -gt "$CALLS_BEFORE" ] && ok "PR 캐시 줄만 바꿔도 다시 계산한다(결과 캐시 열쇠)" || no "PR 캐시 줄만 바꿔도 다시 계산한다(결과 캐시 열쇠) — 호출 수 $CALLS_BEFORE → $(calls)"
assert_contains "$out" "    PR: #12 닫힘(PR 캐시)" "PR 캐시를 바꾸면 화면이 따라간다"
assert_not_contains "$out" "열림(PR 캐시)" "옛 PR 상태가 캐시를 타고 남지 않는다"
assert_not_contains "$(cat "$CACHE")" "PR 캐시)" "캐시 파일에 덧씌움이 없다"
printf '# SDD ledger — plan: p\nTask 1: Ruling: 나 — 왜 — 비용\n' > "$T/exec-ledger-2.md"
CALLS_BEFORE="$(calls)"
write_machine 닫힘 "$T/exec-ledger-2.md"
sl >/dev/null
assert_eq "$(calls)" "$CALLS_BEFORE" "양성 짝: PR 줄 밖(실행 원장)만 바뀌면 다시 계산하지 않는다"
assert_contains "$(show)" "    R5: Task 1: Ruling: 나 — 왜 — 비용" "실행 원장은 캐시 밖에서 매번 읽는다"

echo "=== PR 캐시: fork · 다른 base 의 같은 이름 PR 은 고르지 않는다(줄 순서와 무관) ==="
write_machine 열림 "$LEDGER" "#99:열림:예:main" "#50:열림:아니오:dev"
out="$(show)"
assert_contains "$out" "R5 다섯 — PR · #12 열림(PR 캐시)" "뒤에 적힌 fork 줄이 단계와 번호를 정하지 않는다"
assert_not_contains "$out" "#99" "fork PR 번호를 보이지 않는다"
assert_not_contains "$out" "#50" "다른 base 의 PR 번호를 보이지 않는다"
write_machine 닫힘 "$LEDGER" "#99:열림:예:main"
out="$(show)"
assert_contains "$out" "R5 다섯 — 구현 끝" "이 레포 PR 이 닫혔으면 뒤의 열린 fork PR 이 단계를 PR 로 바꾸지 않는다"
assert_contains "$out" "    PR: #12 닫힘(PR 캐시)" "PR 줄은 이 레포의 PR"
write_machine 닫힘 "$LEDGER" "#13:열림:아니오:main"
assert_contains "$(show)" "R5 다섯 — PR · #13 열림(PR 캐시)" "양성 짝: 이 레포의 열린 PR 은 줄 순서와 무관하게 고른다"
write_machine_fork_only() {  # 이 레포 줄 없이 fork 줄 하나
  python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import conductor_state as c
d = c.empty()
d["PR"].append({"브랜치": "feature/a", "번호": "#99", "상태": "열림", "확인한 때": "2026-10-17 10:00", "headRefOid": "a" * 40,
                "교차 레포": "예", "baseRefName": "main", "mergeCommit": "-", "쓴 세션": "session-aaaa1111"})
open(sys.argv[2], "w", encoding="utf-8").write(c.render_machine(sys.argv[3], d))' "$REAL" "$MPATH" "$RM"
}
write_machine_fork_only
out="$(show)"
assert_contains "$out" "    PR: 없음(PR 캐시 — fork PR 1개는 세지 않았다)" "fork 줄만 있으면 이 레포의 PR 은 없다고 밝힌다"
assert_contains "$out" "R5 다섯 — 구현 끝" "fork 줄만 있으면 단계를 바꾸지 않는다"
write_machine 닫힘 "$LEDGER"

echo "=== gh 없는 PATH(AC23a) — 상태줄 · 상태 보기는 gh 를 보지 않는다 ==="
NOGH="$T/nogh"; mkdir -p "$NOGH"
ln -s "$(command -v git)" "$NOGH/git"; PYBIN="$(command -v python3)"
(PATH="$NOGH" command -v gh >/dev/null 2>&1) && no "그 PATH 에 gh 가 있다 — 아래 단언이 공허하다" || ok "양성 짝: 그 PATH 에 gh 가 없다"
rm -f "$MPATH" "$CACHE"
out="$(cd "$W" && PATH="$NOGH" "$PYBIN" "$SLONG" "$S/control_plane.py" </dev/null)"; rc=$?
assert_eq "$rc" "0" "gh 없음: 상태줄 rc 0"
assert_contains "$out" "rm 외 1 · 설계" "gh 없음: 상태줄이 정상 줄을 낸다"
assert_not_grep "$out" '(^|[^A-Za-z0-9_])gh([^A-Za-z0-9_]|$)' "gh 없음: 상태줄에 「gh」 낱말이 없다"
out="$(cd "$W" && PATH="$NOGH" "$PYBIN" "$S/control_plane.py" show </dev/null)"; rc=$?
assert_eq "$rc" "0" "gh 없음: 상태 보기 rc 0"
assert_contains "$out" "    PR: 알 수 없음 — PR 캐시에 없다 — 리더가 채운다" "gh 없음: PR 칸은 PR 캐시만 읽는다"
assert_not_grep "$out" '(^|[^A-Za-z0-9_])gh([^A-Za-z0-9_]|$)' "gh 없음: 상태 보기에 「gh」 낱말이 없다"
out="$(cd "$W" && PATH="$NOGH" "$PYBIN" "$S/control_plane.py" show "$RM" R5 </dev/null)"; rc=$?
assert_eq "$rc" "0" "gh 없음: 에픽 보기 rc 0"
assert_not_grep "$out" '(^|[^A-Za-z0-9_])gh([^A-Za-z0-9_]|$)' "gh 없음: 에픽 보기에 「gh」 낱말이 없다"
(grep -qE '(^|[^A-Za-z0-9_])gh([^A-Za-z0-9_]|$)' <<< "기계 상태에 없고 gh 가 없다") && ok "양성 대조: 판독 패턴이 옛 문장 「… gh 가 없다」를 잡는다" || no "판독 패턴이 옛 문장을 못 잡는다 — 위 단언이 공허하다"
mutant fp 'refs_hash, "\n".join("%s=%s" % t for t in targets), pr_prints]' 'refs_hash, "\n".join("%s=%s" % t for t in targets), "-"]'
rm -f "$CACHE" "$MPATH"; msl fp >/dev/null; c1="$(mcalls fp)"; write_machine 열림 "$LEDGER"; msl fp >/dev/null; c2="$(mcalls fp)"
[ "$c1" -gt 0 ] && [ "$c2" = "$c1" ] && ok "변이 잡힘: 열쇠에서 PR 캐시 지문을 빼면 다시 계산 단언이 RED" || no "변이 생존: PR 캐시 지문($c1 → $c2)"
write_machine 닫힘 "$LEDGER"
printf '깨진 파일\n' > "$MPATH"
out="$(show)"
assert_contains "$out" "기계 상태를 읽지 못했다 — frontmatter 가 없다" "깨진 기계 상태는 사유로 보인다"
assert_contains "$out" "R5 다섯 — 구현 끝" "깨진 파일 하나가 보고서를 비우지 않는다"
rm -f "$MPATH"; mkfifo "$MPATH"
out="$(cd "$W" && timed 10 python3 "$S/control_plane.py" show </dev/null)"
within "$out" 8 && ok "FIFO 기계 상태에도 지도가 멈추지 않는다" || no "FIFO 기계 상태에서 지도가 멈췄다: $(body "$out")"
assert_contains "$out" "기계 상태 파일을 읽지 못했다" "FIFO 는 사유로 보인다"
out="$(cd "$W" && timed 10 python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 8 && ok "FIFO 기계 상태에도 상태줄이 멈추지 않는다" || no "FIFO 기계 상태에서 상태줄이 멈췄다"
assert_grep "$(slfifo)" '^rm 외 1 · 설계 1 · .* · PR 캐시 읽기 불가$' "FIFO 기계 상태: 상태줄은 정상 줄이고 PR 캐시 자리에 읽기 불가"
rm -f "$MPATH"
head -c 3000000 /dev/zero | tr '\0' x > "$MPATH"
out="$(cd "$W" && timed 10 python3 "$S/control_plane.py" show </dev/null)"
within "$out" 8 && ok "큰 기계 상태에도 지도가 멈추지 않는다" || no "큰 기계 상태에서 지도가 멈췄다"
assert_contains "$out" "바이트를 넘는다" "큰 파일은 사유로 보인다"
rm -f "$MPATH"
mkfifo "$T/fifo-ledger"
write_machine 열림 "$T/fifo-ledger"
out="$(cd "$W" && timed 10 python3 "$S/control_plane.py" show </dev/null)"
within "$out" 8 && ok "FIFO 원장에도 지도가 멈추지 않는다" || no "FIFO 원장에서 지도가 멈췄다"
assert_contains "$out" "    원장 읽기 불가: $T/fifo-ledger — 일반 파일이 아니다" "읽지 못한 원장은 경로와 사유를 보인다"
out="$(cd "$W" && timed 10 python3 "$S/control_plane.py" statusline </dev/null)"
within "$out" 8 && ok "FIFO 원장에도 상태줄이 멈추지 않는다" || no "FIFO 원장에서 상태줄이 멈췄다"
assert_grep "$(slfifo)" '^rm 외 1 · 설계 1 · .* · PR 캐시 [0-9]+시간 전$' "FIFO 원장: 상태줄은 정상 줄이고 PR 캐시 자리에 지난 시간"
rm -f "$MPATH" "$S/stub-rm.json" "$CACHE" "$T/fifo-ledger"

echo "=== README 상태줄 스크립트(AC9) ==="
README="$ROOT/plugins/spec-distill/README.md"
awk '/<!-- control-plane-statusline:begin -->/{f=1;next} /<!-- control-plane-statusline:end -->/{f=0} f&&/^```sh$/{b=1;next} f&&b&&/^```$/{exit} f&&b' "$README" > "$T/sl.sh"
[ -s "$T/sl.sh" ] && ok "README 에서 스크립트를 뽑았다" || no "README 표시 줄 사이에 sh 펜스가 없다"
assert_not_grep "$(cat "$T/sl.sh")" '[0-9]+\.[0-9]+\.[0-9]+' "스크립트에 버전 붙은 폴더가 박혀 있지 않다"
mkdir -p "$T/cfg-none"
out="$(cd "$W" && CLAUDE_CONFIG_DIR="$T/cfg-none" sh "$T/sl.sh" </dev/null)"; rc=$?
assert_eq "$out|$rc" "상태줄 꺼짐 — 플러그인을 못 찾음|0" "설치본이 없으면 꺼짐 문구(빈 줄 아님)"
mkdir -p "$T/cache/devbrew/spec-distill/9.9.9/scripts" "$T/cfg/plugins"
cp "$S/"*.py "$S/"*.json "$T/cache/devbrew/spec-distill/9.9.9/scripts/"
# README 스크립트는 그 폴더의 control_plane.py 를 직접 부르므로 도우미를 끼울 수 없다 — 이 사본의 제한만 늘린다
python3 -I -c 'import sys
p, old, new = sys.argv[1:4]
t = open(p, encoding="utf-8").read()
if t.count(old) != 1:
    sys.exit(1)
open(p, "w", encoding="utf-8").write(t.replace(old, new))' "$T/cache/devbrew/spec-distill/9.9.9/scripts/control_plane.py" 'STATUSLINE_BUDGET = 3.0' 'STATUSLINE_BUDGET = 300.0' \
  || no "설치본 흉내 사본의 제한을 늘리지 못했다 — 'STATUSLINE_BUDGET = 3.0' 이 정확히 한 번 있지 않다"
printf '{\n  "version": 2,\n  "plugins": {\n    "spec-distill@devbrew": [\n      {\n        "scope": "user",\n        "installPath": "%s/cache/devbrew/spec-distill/9.9.9",\n        "version": "9.9.9"\n      }\n    ]\n  }\n}\n' "$T" > "$T/cfg/plugins/installed_plugins.json"
out="$(cd "$W" && CLAUDE_CONFIG_DIR="$T/cfg" sh "$T/sl.sh" </dev/null)"
assert_contains "$out" "rm 외 1 · 설계 2" "installPath 의 control_plane.py 를 실행 때 찾아 부른다"
rm -f "$T/cache/devbrew/spec-distill/9.9.9/scripts/control_plane.py"
out="$(cd "$W" && CLAUDE_CONFIG_DIR="$T/cfg" sh "$T/sl.sh" </dev/null)"
assert_eq "$out" "상태줄 꺼짐 — 플러그인을 못 찾음" "installPath 에 control_plane.py 가 없으면(옛 버전) 꺼짐 문구"
for want in '"statusLine"' '이어 붙' '플러그인이 대신 켜 줄 수 없' '상태줄 — 시간 초과'; do
  assert_contains "$(cat "$README")" "$want" "README 에 '$want'"
done

echo "=== 취소 신호 · 남은 임시 파일 · 코드가 바뀐 캐시 ==="
cancel_run() {  # cancel_run <control_plane.py> <출력 파일> — 멈춘 git 아래 상태줄을 띄우고, 대역이 뜨면 SIGTERM
  rm -f "$CACHE" "$HANG/orphans"
  (cd "$W" && exec env PATH="$HANG:$PATH" python3 "$1" statusline </dev/null >"$2") &
  bg=$!
  i=0; while [ ! -s "$HANG/orphans" ] && [ "$i" -lt 50 ]; do sleep 0.1; i=$((i + 1)); done
  kill -TERM "$bg" 2>/dev/null; wait "$bg" 2>/dev/null; sleep 0.3
}
cancel_run "$S/control_plane.py" "$T/cancel.out"
[ -s "$HANG/orphans" ] && ok "양성 짝: 취소 전에 멈춘 git 대역이 떠 있었다" || no "멈춘 git 대역이 뜨지 않았다 — 아래 단언이 공허하다"
assert_eq "$(alive "$HANG/orphans")" "0" "취소 신호를 받으면 하위 프로세스 묶음도 끝난다"
assert_eq "$(cat "$T/cancel.out")" "상태줄 — 시간 초과" "취소돼도 한 줄을 낸다"
mutant cancel 'signal.signal(sig, _cancel)' 'None'
cancel_run "$T/m-cancel/control_plane.py" "$T/cancel-m.out"
[ "$(alive "$HANG/orphans")" -gt 0 ] && ok "변이 잡힘: 신호를 받지 않으면 남은 하위 프로세스 단언이 RED" || no "변이 생존: 취소 신호"
for pid in $(cat "$HANG/orphans" 2>/dev/null); do kill "$pid" 2>/dev/null; done

mkdir -p "$W/.git/devbrew"
: > "$W/.git/devbrew/.control-plane.old.tmp"; : > "$W/.git/devbrew/.control-plane.new.tmp"
age "$W/.git/devbrew/.control-plane.old.tmp" 3600
rm -f "$CACHE"; sl >/dev/null
[ ! -e "$W/.git/devbrew/.control-plane.old.tmp" ] && ok "끊긴 쓰기가 남긴 오래된 임시 파일을 지운다" || no "오래된 임시 파일이 남았다"
[ -e "$W/.git/devbrew/.control-plane.new.tmp" ] && ok "양성 짝: 방금 만든 임시 파일은 지우지 않는다" || no "방금 만든 임시 파일까지 지웠다"
rm -f "$W/.git/devbrew/.control-plane.new.tmp"

sl >/dev/null; c1="$(calls)"; sl >/dev/null
assert_eq "$(calls)" "$c1" "양성 대조: 코드가 그대로면 캐시를 쓴다"
age "$S/roadmap_status.py" 120; sl >/dev/null
[ "$(calls)" -gt "$c1" ] && ok "상태 계산 코드가 바뀌면 캐시를 쓰지 않는다" || no "코드가 바뀌어도 옛 캐시를 썼다"
mutant short 'return value if len(value) <= 80 else value[:80] + "…"' 'return value'
mkdir -p "$STATE_DIR"
python3 -I -c 'import sys
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("---\ntype: context-state\norchestration:\n  research_dispatches: {a: 1}\n  research_limit: " + "9" * 60000 + "\n---\n")' "$STATE_DIR/2026-10-18-digits-context.state.md"
out="$(cd "$W" && python3 "$T/m-short/control_plane.py" show </dev/null)"
assert_contains "$out" "2026-10-18-digits-context.state.md — 셀 수 없음(" "양성 짝: 줄이기 변이 실행이 그 상태 파일을 봤다"
[ "$(printf '%s\n' "$out" | awk 'length($0) > 400' | wc -l | tr -d ' ')" -gt 0 ] && ok "변이 잡힘: 사유를 줄이지 않으면 줄 길이 단언이 RED" || no "변이 생존: 사유 줄이기"
rm -rf "$STATE_DIR"

echo "=== 의도 폴더는 기본 브랜치의 레포 설정 ==="
push_file .devbrew.md "$(printf -- '---\nintent_dir: notes/iv/\n---')"
write_state "$W/notes/iv" 2026-10-20-n-context.state.md 2
write_state "$STATE_DIR" 2026-10-20-d-context.state.md 7
out="$(show)"
assert_contains "$out" "notes/iv/2026-10-20-n-context.state.md" "설정한 의도 폴더의 상태 파일을 읽는다"
assert_not_contains "$out" "2026-10-20-d-context.state.md" "기본 폴더의 상태 파일은 읽지 않는다"
assert_contains "$(sl)" "컨텍스트 쌓기 조사 4/20" "상태줄도 설정한 폴더의 컨텍스트 쌓기를 센다"
push_file .devbrew.md "$(printf -- '---\nintent_dir: /abs/\n---')"
assert_contains "$(show)" "의도 폴더를 정하지 못했다" "레포 설정이 깨지면 컨텍스트 쌓기 칸에 그 사유를 보인다"
# 새 키와 옛 키가 다른 폴더를 가리키면 둘 다 센다 — 옛 폴더의 옛 꼴 상태 파일도 진행 중이다
push_file .devbrew.md "$(printf -- '---\nintent_dir: notes/iv/\ninterview_dir: notes/old/\n---')"
write_state "$W/notes/old" 2026-10-05-o-interview.state.md 3
out="$(show)"
assert_contains "$out" "컨텍스트 쌓기: 진행 중 2개" "새 · 옛 폴더에 하나씩이면 둘 다 센다"
assert_contains "$out" "notes/old/2026-10-05-o-interview.state.md" "옛 폴더의 옛 꼴 상태 파일을 지도에 보인다"
assert_contains "$(sl)" "컨텍스트 쌓기 조사 5/20 외 1" "상태줄도 둘을 센다(가장 새 것 + 외 1)"
# 옛 키만 있어 두 폴더가 같으면 한 번만 센다
push_file .devbrew.md "$(printf -- '---\ninterview_dir: notes/old/\n---')"
rm -rf "$W/notes/iv"; write_state "$W/notes/old" 2026-10-06-o2-context.state.md 1
out="$(show)"
assert_contains "$out" "컨텍스트 쌓기: 진행 중 2개" "두 키가 같은 폴더면 한 번만 센다(그 폴더의 두 꼴 파일 둘)"
assert_not_contains "$out" "진행 중 4개" "같은 폴더를 두 번 읽지 않는다"
rm -rf "$STATE_DIR" "$W/notes"

echo "=== AC18 한 출처 — 적은 번호가 있는 브랜치는 이름으로 고르지 않는다 ==="
recorded() {  # recorded <scripts 폴더> — 적은 #7(머지됨) 곁에 열린 #9 · 더 새 머지 #11. 「pr_fact merged_prs」 번호를 낸다
  python3 -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import control_plane as cp
def row(n, s):
    return {"브랜치": "feature/a", "번호": n, "상태": s, "확인한 때": "2026-10-17 10:00", "headRefOid": "a" * 40,
            "교차 레포": "아니오", "baseRefName": "main", "mergeCommit": "-", "쓴 세션": "session-aaaa1111"}
rows = [row("#7", "머지됨"), row("#9", "열림"), row("#11", "머지됨")]
rec = [{"에픽": "R5", "브랜치": "feature/a", "번호": "#7", "적은 때": "2026-10-23 09:00", "쓴 세션": "session-aaaa1111"}]
b = {"id": "R5", "branch_states": [{"branch": "feature/a", "tip": None, "merged": "x"}]}
fact = cp.pr_fact(rows, "feature/a", "main", cp.PR_MISSING, epic="R5", epic_rows=rec)["number"]
merged = [p["number"] for _br, p in cp.merged_prs(b, rows, "main", epic_rows=rec)]
print(fact, " ".join(merged))' "$1"
}
assert_eq "$(recorded "$S")" "#7 #7" "pr_fact · merged_prs 가 적은 번호 #7 을 낸다(이름으로는 #9 · #11)"
mutant rec_fact "number, recorded = cs.recorded_cache_row(epic_rows, rows, epic, branch)" "number, recorded = (None, None)"
cmp -s "$S/control_plane.py" "$T/m-rec_fact/control_plane.py" && no "변이가 심기지 않았다: rec_fact" || ok "변이 심김: rec_fact(cmp 다름)"
assert_eq "$(recorded "$T/m-rec_fact")" "#9 #11" "변이 잡힘: pr_fact 가 한 출처를 우회하면 #7 단언이 RED"
mutant rec_merged 'PR_MISSING_DONE % b.get("id"), first="머지됨", epic=b.get("id"), epic_rows=epic_rows)' \
  'PR_MISSING_DONE % b.get("id"), first="머지됨", epic=b.get("id"))'
cmp -s "$S/control_plane.py" "$T/m-rec_merged/control_plane.py" && no "변이가 심기지 않았다: rec_merged" || ok "변이 심김: rec_merged(cmp 다름)"
assert_eq "$(recorded "$T/m-rec_merged")" "#7 #11" "변이 잡힘: merged_prs 가 적은 번호를 넘기지 않으면 #7 단언이 RED"

echo "=== 역할 이름 폴더의 로드맵 알림(b14) ==="
ROLE_NOTE="알림: 역할 이름 폴더(leader)의 로드맵은 목록에 싣지 않는다"
norm() { sed 's/받은 지 [0-9]*분/받은 지 N분/g; s/[0-9]\{4\}-[0-9][0-9]-[0-9][0-9] [0-9:]*/시각/g'; }
# 로드맵이 둘이면 --tasks 는 오류(rc 2)만 낸다 — 성공 갈래를 재려고 둘째 로드맵을 지워 하나만 남긴다
u rm -q -- docs/superpowers/roadmaps/rn/roadmap.md && u commit -qm "rn 지움" && u push -q origin main && g fetch -q origin && age "$W/.git/FETCH_HEAD" -86400
SL0="$(sl | norm)"; TASKS0="$(show --tasks 2>&1 | norm)"; case "$TASKS0" in *"로드맵이 여럿"*) no "기준 --tasks 가 오류다";; esac; SHOW0="$(show)"
assert_not_contains "$SHOW0" "알림: 역할 이름 폴더" "역할 폴더에 로드맵이 없으면 현황에 그 알림이 없다(양의 짝)"
push_file "docs/superpowers/roadmaps/leader/roadmap.md" "$(rmtext 역할이름폴더)"
SHOW1="$(show)"
assert_eq "$(printf '%s\n' "$SHOW1" | grep -c -F -- "$ROLE_NOTE")" "1" "현황: 역할 이름 폴더의 로드맵 알림이 한 줄 있다"
assert_contains "$SHOW1" "폴더 이름을 바꾼다: docs/superpowers/roadmaps/leader/roadmap.md" "현황: 알림이 그 파일 경로를 보인다"
assert_eq "$(printf '%s\n' "$(show)" | grep -c -F -- "$ROLE_NOTE")" "1" "현황: 캐시를 맞힌 둘째 호출에도 알림이 있다"
printf 'not json' > "$CACHE"
SHOW2="$(show)"
assert_eq "$(printf '%s\n' "$SHOW2" | awk -v a="$ROLE_NOTE" -v b="캐시를 쓰지 못했다" 'index($0,a){x=NR} index($0,b){y=NR} END{print (x && y && x<y) ? "앞" : "아님 " x " " y}')" "앞" \
  "현황: 알림은 「캐시를 쓰지 못했다」 줄 앞에 있다"
assert_eq "$(sl | norm)" "$SL0" "상태줄은 역할 폴더 로드맵이 있어도 바이트로 같다"
assert_eq "$(show --tasks 2>&1 | norm)" "$TASKS0" "show --tasks 는 역할 폴더 로드맵이 있어도 바이트로 같다"
TASKS1="$(show --tasks 2>/dev/null)"; TASKS_RC=$?
assert_eq "$TASKS_RC" "0" "양성 대조: --tasks 는 성공 갈래(rc 0)를 돈다"
assert_contains "$TASKS1" "R1 하나 — 설계 중" "양성 대조: --tasks 출력이 비어 있지 않다(작업 줄이 있다)"
assert_not_contains "$TASKS1" "역할 이름 폴더" "show --tasks 성공 갈래의 출력에 역할 폴더 알림이 없다"
assert_not_contains "$(show "$RM")" "알림: 역할 이름 폴더" "경로 인자로 연 한 로드맵 보기에는 싣지 않는다"

[ ! -s "$STATUSLINE_LONG_FAILS" ] && ok "상태줄 도우미가 실패한 적이 없다" || no "상태줄 도우미가 실패했다: $(sort "$STATUSLINE_LONG_FAILS" | uniq -c)"

finish

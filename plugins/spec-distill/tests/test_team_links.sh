#!/usr/bin/env bash
# 커밋에 든 링크인 과제 파일 — 링크면 멀쩡해도 읽지 않고 까닭을 말한다. 링크에 적힌 경로를 글로 읽지 않는다(AC11).
# 문서 × 링크 모양마다 상태 계산 · 결과 대조 · 시작 묶음 · human-check · audit 를 부른다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_team_links.sh
# guards: plugins/spec-distill/scripts/roadmap_status.py
# guards: plugins/spec-distill/scripts/team_status.py
# guards: plugins/spec-distill/scripts/job_results.py
# guards: plugins/spec-distill/scripts/human_lines.py
# guards: plugins/spec-distill/scripts/start_bundle.py
# guards: plugins/spec-distill/scripts/conductor_ledger.py
set -u
[ "${1:-}" = "--emit-scanned" ] && exit 0   # 스크립트를 돌려 보는 테스트라 훑는 파일이 없다 — 위 선언은 테스트 고르기에 쓴다
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
T0="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T0" ] && [ -d "$T0" ] || exit 1
trap 'rm -rf "$T0"' EXIT
T="$T0"
. "$ROOT/plugins/spec-distill/tests/fixtures/team_repo.sh"
repo_copy "$T0/a" new && ok "팀 레포를 세웠다(${TM})" || { no "팀 레포를 세우지 못했다 — $(cat "$T/out.txt" "$T/led.txt" 2>/dev/null)"; finish; exit 1; }
. "$ROOT/plugins/spec-distill/tests/fixtures/team_links.sh"
received_e1
TIP="$(g rev-parse HEAD)"

# ── 문서 × 링크 모양 — 모양마다 레포 사본 하나에서 나란히 잰다 ──
DOCS="INTENT.md design.md plan-1.md results/$R1 results"
ask() {  # ask <번호> <파이썬 스크립트> <인자…> — 읽기 명령 하나를 부르고 출력 · 종료 코드를 $O 에 둔다
  local n="$1"; shift
  (cd "$W" && python3 "$S/$1" "${@:2}") > "$O/$n.txt" 2>&1; printf '%s ' "$?" >> "$O/rc"
}
look() {  # look <결과 폴더> — 읽기 명령 다섯: 상태 계산 · 결과 대조 · 시작 묶음 · human-check · audit
  local O="$1"; mkdir -p "$O"
  printf '%s ' "$(status "$O/s.json")" > "$O/rc"
  js "$O/s.json" "'\n'.join([b['reason'] + '\n' + '\n'.join(b['warnings'] + b['notes']) for b in r['blocks'] if b['id']=='E1'] + r['unknown_reasons'])" > "$O/1.txt"
  js "$O/s.json" "[b['stage'] for b in r['blocks'] if b['id']=='E1'][0]" > "$O/stage"
  js "$O/s.json" "[(h['item'], h['state']) for h in r['handoffs'] or []]" > "$O/hand"
  ask 2 job_results.py check --roadmap "$RM" --job E1 --result "$R1" --date 2026-11-30
  ask 3 start_bundle.py --roadmap "$RM" --job E1 --stage implement --plan 1
  ask 4 conductor_ledger.py human-check --roadmap "$RM" --job E1
  case "$O" in *design.md.d) ask 5 conductor_ledger.py audit --roadmap "$RM" --epic E1 ;; esac   # audit 는 설계문서만 읽는다
}
measure() {  # measure <모양> — 문서마다 그 모양의 링크로 바꿔 재고 되돌린다
  local doc
  repo_copy "$T0/$1" "$T0/a" || return 1
  for doc in $DOCS; do lnk "$E1/$doc" "$1"; step "$doc $1"; look "$T0/out/$1/$doc.d"; back "$TIP"; done
}
FALSE_WHY='머리말이 없다|머리를 읽지 못했다|절이 없다|머리\(첫 줄|본문이 승인한 판'
cell() {  # cell <문서> <모양> <기대: 단계 · 종료 코드들> [까닭을 말할 명령 번호…]
  local O="$T0/out/$2/$1.d" at="$1 · $2" quiet="" n; local doc="$1" shape="$2" want="$3"; shift 3
  assert_eq "$(cat "$O/stage") · $(sed 's/ $//' "$O/rc")" "$want" "${at}: 단계 · 종료 코드"
  for n in "$@"; do grep -qF -- "$(why_of "$shape")" "$O/$n.txt" || quiet="$quiet $n"; done
  assert_eq "$quiet" "" "${at}: 명령 $* 이 까닭을 말한다"
  assert_eq "$(cat "$O"/[1-5].txt | grep -E "$FALSE_WHY")" "" "${at}: 링크를 글로 읽은 거짓 까닭이 없다"
}
printf '%s\n' '설계문서에 수용 기준 절이 없다' '머리(첫 줄 `---`)가 없다' > "$T/false.txt"
assert_eq "$(grep -cE "$FALSE_WHY" "$T/false.txt")" "2" "거짓 까닭을 찾는 식이 그 글을 찾는다"
look "$T/plain"
BASE="구현 끝 · 0 0 0 0"
assert_eq "$(cat "$T/plain/stage") · $(sed 's/ $//' "$T/plain/rc")" "$BASE" "바탕: 링크가 아닐 때"
for shape in ok dang loop flat away; do (measure "$shape") > "$T0/$shape.log" 2>&1 & done; wait
assert_eq "$(cat "$T0"/*.log)" "" "잰 걸음이 실패하지 않았다"
for shape in ok dang loop flat away; do
  far=3; [ "$shape" != "dang" ] || far=1   # 가리키는 파일이 없다고 확인됐으면 없는 파일과 같은 거절(1), 그 밖의 링크는 확인하지 못한 것(3)
  cell INTENT.md "$shape" "알 수 없음 · 3 $far $far 3" 1 2 3 4
  cell design.md "$shape" "설계 중 · 3 3 1 1 0" 1 2 3 4 5
  assert_contains "$(cat "$T0/out/$shape/design.md.d/1.txt")" "미룸 셀 수 없음(" "design.md · $shape: 미룸을 세지 못했다고 알린다"
  seen=3; [ "$shape" != "dang" ] || seen=0
  cell plan-1.md "$shape" "구현 중 · $seen 3 1 1" 1 2 3 4
  cell "results/$R1" "$shape" "구현 중 · $seen $far 3 0" 1 2 3
  folder="알 수 없음"; [ "$shape" != "dang" ] || folder="계획"   # 결과 파일이 없는 것과 같다 — 까닭은 알림이 말한다
  cell results "$shape" "$folder · $seen $far 3 3" 1 2 3 4
done
finish

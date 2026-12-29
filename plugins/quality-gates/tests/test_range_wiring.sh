#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/e2e.md plugins/quality-gates/references/codex-review.md plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md plugins/quality-gates/README.md plugins/quality-gates/scripts/run_verdict.sh plugins/quality-gates/scripts/run_start.sh plugins/quality-gates/scripts/run_cleanup.sh plugins/quality-gates/scripts/run_record.sh plugins/quality-gates/scripts/run_publish.sh plugins/quality-gates/scripts/review_slots.sh plugins/quality-gates/scripts/reviewer_models.sh plugins/quality-gates/scripts/differential_axis.sh
# test_range_wiring.sh — 범위 모드(range <시작>[..<끝>])가 파이프라인 전체에 이어져 있다(AC21 · AC22).
#
# 문면 락은 각 사실이 적힌 절 창 안에서 잰다(제목이 대신 만족시키지 못하게). 끝에서 끝 사슬은
# 실제 스크립트와 SKILL · reference 의 펜스를 시작 커밋에 체크아웃한 픽스처에서 돌려 모든 소비자가
# 같은 두 커밋(diff 기준 · 차등 기준선 = <시작>, HEAD 축 · 판정 커밋 = <끝>)을 쓰는지 본다.
set -u
. "$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)/lib/reconstruct-skill.sh"
[ "${1:-}" = "--emit-scanned" ] && { reconstruct_sources; printf '%s\n' \
  plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md \
  plugins/quality-gates/README.md; moved_scripts; exit 0; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
. "$(cd "$SCRIPT_DIR/../../.." && pwd)/shared/tests/assert.sh"
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
SK="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
DT="$PLUGIN_ROOT/skills/quality-pipeline/references/differential-test.md"
SF="$PLUGIN_ROOT/skills/quality-pipeline/references/state-file-format.md"
RM="$PLUGIN_ROOT/README.md"
RVS="$PLUGIN_ROOT/scripts/run_verdict.sh"
START="$PLUGIN_ROOT/scripts/run_start.sh"; CLEAN="$PLUGIN_ROOT/scripts/run_cleanup.sh"
RECORD="$PLUGIN_ROOT/scripts/run_record.sh"; PUBLISH="$PLUGIN_ROOT/scripts/run_publish.sh"
AXIS="$PLUGIN_ROOT/scripts/differential_axis.sh"
export PYTHONDONTWRITEBYTECODE=1

ROOT=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
TPL=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")   # 픽스처 견본(아래 「끝에서 끝 사슬」) — 케이스 폴더 ROOT 밖에 둔다
[ -n "$TPL" ] && [ -d "$TPL" ] || { echo "FAIL: mktemp"; rm -rf "$ROOT"; exit 1; }
trap 'rm -f "$SK"; rm -rf "$ROOT" "$TPL"' EXIT

# 펜스 사전 — SKILL · DT 의 ```bash 펜스를 python 한 번으로 뽑아 $ROOT/fences/<번호> 에 둔다(들여쓰기를 걷어 낸 본문).
# <번호>.raw 는 여는 줄부터 닫는 줄까지의 원문, <번호>.body 는 본문 원문이다.
# 파이썬 본문은 `$( )` 안 heredoc 으로 두지 않는다 — 최상위 heredoc 으로 변수에 담는다.
IFS= read -r -d '' PY_FENCE <<'PY' || true
import os, re, sys, textwrap
out = sys.argv[1]
os.makedirs(out)
open_re = re.compile(r'^[ \t]*```bash\s*$')
close_re = re.compile(r'^[ \t]*```\s*$')
n = 0
for path in sys.argv[2:]:
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    i = 0
    while i < len(lines):
        if open_re.match(lines[i]):
            j = i + 1
            while j < len(lines) and not close_re.match(lines[j]):
                j += 1
            body = "\n".join(lines[i + 1:j])
            for name, text in (("%d.raw" % n, "\n".join(lines[i:j + 1])), ("%d.body" % n, body),
                               ("%d" % n, textwrap.dedent(body) + "\n")):
                with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
                    fh.write(text)
            n += 1
            i = j + 1
        else:
            i += 1
print(n)
PY
NFENCE=$(python3 -I -X utf8 -c "$PY_FENCE" "$ROOT/fences" "$SK" "$DT") || { echo "펜스 사전을 만들지 못했다"; exit 1; }
FENCE_RAW=(); FENCE_BODY=(); FENCE_OUT=()
_k=0
while [ "$_k" -lt "$NFENCE" ]; do
  _v=""; IFS= read -r -d '' _v < "$ROOT/fences/$_k.raw"; FENCE_RAW[_k]="$_v"
  _v=""; IFS= read -r -d '' _v < "$ROOT/fences/$_k.body"; FENCE_BODY[_k]="$_v"
  _v=""; IFS= read -r -d '' _v < "$ROOT/fences/$_k"; FENCE_OUT[_k]="$_v"
  _k=$((_k+1))
done
# 펜스 뽑기 — stdin 의 글에서 본문에 needle 이 든 첫 ```bash 펜스(들여쓰기를 걷어 낸 본문). 사전에서 원문이 stdin 에
# 통째로 들고 본문에 needle 이 든 펜스 가운데 stdin 에서 가장 앞선 것을 낸다. stdin 은 SK · DT 를 줄 단위로 그대로
# 자른 창만 받는다 — 창이 펜스를 자르면 그 펜스는 찾지 못한다(빈 출력).
fence_with() {
  local inp k pre pos best=-1 bestpos=-1
  inp="$(cat)"
  k=0
  while [ "$k" -lt "$NFENCE" ]; do
    case "${FENCE_BODY[k]}" in *"$1"*)
      case "$inp" in *"${FENCE_RAW[k]}"*)
        pre="${inp%%"${FENCE_RAW[k]}"*}"; pos=${#pre}
        if [ "$bestpos" -lt 0 ] || [ "$pos" -lt "$bestpos" ]; then bestpos=$pos; best=$k; fi ;;
      esac ;;
    esac
    k=$((k+1))
  done
  [ "$best" -lt 0 ] || printf '%s' "${FENCE_OUT[best]}"
}

# 판정 펜스 셋(일반 · trivia · scope-empty) — 판정 스크립트를 부르는 펜스마다 범위 자리(QG_ARGS_S) 한 줄을 넘기는가.
# 범위 파일을 읽거나 지금 HEAD 를 스스로 풀지 않는다.
IFS= read -r -d '' PY_VERDICT_FENCES <<'PY' || true
import re, sys
text = sys.stdin.read()
lines = text.splitlines()
open_re = re.compile(r'^[ \t]*```bash\s*$')
close_re = re.compile(r'^[ \t]*```\s*$')
fences = []
i = 0
while i < len(lines):
    if open_re.match(lines[i]):
        j = i + 1
        body = []
        while j < len(lines) and not close_re.match(lines[j]):
            body.append(lines[j].strip())
            j += 1
        fences.append(body)
        i = j + 1
    else:
        i += 1
vf = [b for b in fences if any('scripts/run_verdict.sh' in l or 'scripts/verdict.py' in l for l in b)]
print("VERDICT_FENCES:%d" % len(vf))
good = 0
for b in vf:
    s = [k for k, l in enumerate(b) if l.startswith("QG_ARGS_S <")]
    v = [k for k, l in enumerate(b) if l.startswith('"$QG/scripts/run_verdict.sh" ') and l.endswith(" <<'QG_VERDICT_<8 hex>'")]
    body = "\n".join(b)
    if len(s) == 1 and len(v) == 1 and v[0] < s[0] and 'range-scope.txt' not in body and 'rev-parse' not in body:
        good += 1
print("SHA_SLOT_FENCES:%d" % good)
PY

g() {   # g <repo> <git args…> — 전역 설정에 기대지 않는 커밋
  local r="$1"; shift
  git -C "$r" -c user.email=t@t -c user.name=t -c commit.gpgsign=false "$@"
}

# ── 문면 락 ─────────────────────────────────────────────────────────────

case_text_locks() {
  echo "[문면 — SKILL]"
  assert_grep "$(sed -n '1,20p' "$SK")" '^argument-hint: .*range <시작>\[\.\.<끝>\]' "인자 안내에 range 가 있다 — R5 가 이것으로 범위 입력 여부를 정한다"
  assert_grep "$(awk '/^\*\*P2 — /{f=1} /^\*\*P2b — /{f=0} f' "$SK")" '^Arguments: .*`range <시작>\[\.\.<끝>\]`.*origin/HEAD' "Arguments 줄: range 와 끝 생략 = origin/HEAD"

  local P2B; P2B="$(awk '/^\*\*P2b — /{f=1} /^\*\*P3 — /{f=0} f' "$SK")"
  [ -n "$P2B" ] && ok "P2b 창이 있다(양성 짝)" || no "P2b 창이 없다 — 아래 단언이 공허하다"
  assert_contains "$P2B" '범위를 풀지 못했다' "P2b: 못 풀면 판정 없이 멈추는 줄"
  assert_contains "$P2B" '리뷰 범위를 알린다 — 시작 커밋(`start:`)과 끝 커밋(`end:`)' "P2b: 풀리면 범위(시작 · 끝 커밋)를 알린다"
  assert_contains "$(grep '^  stale=(' "$START")" '"$RD/range-scope.txt"' "P2 가 앞 실행의 range-scope.txt 를 지운다"

  # 리뷰어가 읽는 트리 — 범위 모드의 리뷰어 · codex · 재비판은 끝 커밋을 읽는다.
  assert_contains "$(grep '^  stale=(' "$START")" '"$RD/review-tree.txt"' "P2 가 앞 실행의 review-tree.txt 를 지운다"
  assert_contains "$P2B" '리뷰어가 끝 커밋의 임시 트리를 읽는다는 것' "P2b: 범위 줄이 리뷰어가 읽는 트리(늘 끝 커밋의 임시 트리)를 밝힌다"
  # 보안 — head_is_end 로 갈라 체크아웃을 넘기던 지름길이 없다(펜스 본문 · SKILL 전체). 양성 짝은 case_review_tree 의 「리뷰 트리 펜스를 뽑았다」.
  assert_not_contains "$(printf '%s\n' "$P2B" | fence_with 'run_start.sh" review-tree')$(cat "$START")" 'head_is_end' "P2b 리뷰 트리 펜스와 그 스크립트: head_is_end 로 갈라지지 않는다"
  local f MOVED
  MOVED="$(moved_scripts)" || no "펜스에서 옮긴 스크립트를 다 읽지 못했다"
  for f in "$SK" "$DT" $MOVED; do
    case "$f" in /*) ;; *) f="$PLUGIN_ROOT/scripts/${f##*/}" ;; esac
    assert_eq "$(grep -c 'review_tree: checkout' "$f")" "0" "$([ "$f" = "$SK" ] && echo '본문과 단계 파일' || echo "${f##*/}"): 지금 체크아웃을 리뷰 트리로 내는 갈래가 없다"
  done
  assert_contains "$P2B" '범위 모드는 늘 끝 커밋의 임시 트리를 하나 만들어 그 경로를 `project_dir` 로 쓴다 — 지금 체크아웃이 범위 끝이어도(`head_is_end: yes`) 그렇다.' "P2b: 체크아웃이 끝이어도 임시 트리(규칙 줄)"
  assert_contains "$P2B" '- `review_tree: <경로>` 의 그 경로가 이 실행의 `project_dir` 이다' "P2b: 임시 트리 경로가 project_dir 가 된다(규칙 줄)"
  assert_contains "$P2B" '지금 체크아웃으로 대신하지 않는다' "P2b: 트리를 못 만들면 체크아웃으로 대신하지 않는다(규칙 줄)"
  assert_contains "$(awk '/^\*\*P0 — /{f=1} /^\*\*P0b — /{f=0} f' "$SK")" '예외는 하나다 — 범위 모드는 P2b 의 리뷰 트리 펜스가 낸 `review_tree: <경로>` 가 이 실행의 `project_dir` 이다(실행에 한 번 정하고, 그 뒤로 다시 도출하지 않는다).' \
    "P0: 범위 모드의 project_dir 예외 하나"
  assert_not_contains "$(awk '/^\*\*P0 — /{f=1} /^\*\*P0b — /{f=0} f' "$SK")" 'intent-critic' "P0: 게시 뒤 단계의 project_dir 예외가 없다(위 양성 짝)"
  local S3W; S3W="$(awk '/^### Step 3 — reviewers$/{f=1;next} f&&/^### Step 3\.5/{exit} f' "$SK")"
  assert_contains "$S3W" '- `PROJECT_DIR` = P0 의 `project_dir` — 범위 모드에서 P2b 의 리뷰 트리 펜스가 `review_tree: <경로>` 를 냈으면 그 경로다.' \
    "Step 3: 모든 dispatch 의 PROJECT_DIR 는 범위 모드의 리뷰 트리 경로"
  assert_contains "$(awk '/^### Step 3\.5 /{f=1;next} f&&/^### Step 4 /{exit} f' "$SK")" '`<project_dir>` = Step 3 의 `PROJECT_DIR`' "Step 3.5: 재비판의 project_dir 도 리뷰 트리"
  # 지우기 실패 안내 — 세션 정리(qg-gc.py)는 worktrees/ 를 건드리지 않는다. 거짓 약속이 없고, 강제로 지우는 명령을 권하지 않는다(실제로 돌린 짝은 case_review_tree 에).
  local RMF; RMF="$(cat "$CLEAN")"
  assert_contains "$RMF" '리뷰 트리를 지우지 못했다' "지우기 실패 안내가 있다(양성 짝)"
  assert_not_contains "$RMF" '세션 정리가 회수' "Final verdict: 지우기 실패 안내가 세션 정리가 회수한다고 약속하지 않는다"
  assert_not_contains "$(cat "$SK" "$RM" "$SF"; moved_text)" '오래된 세션 정리가 회수' "SKILL · README · state-file-format · 옮긴 스크립트: 리뷰 트리를 세션 정리가 회수한다는 문장이 없다"
  assert_not_contains "$RMF" 'git worktree remove --force' "Final verdict: 실패 안내가 강제로 지우는 명령을 권하지 않는다"
  assert_not_contains "$RMF" "--force \$(cat" "Final verdict: 실패 안내의 경로가 따옴표 없이 펼쳐지지 않는다"

  local P3W; P3W="$(awk '/^\*\*P3 — /{f=1} /^## Flow/{f=0} f' "$SK")"
  assert_contains "$P3W" '설계문서 N개' "P3: 여러 설계문서의 의도 줄"
  # 위 단언은 형식 줄(`<spec 첫 제목 | 설계문서 N개 …>`)로도 채워진다 — 규칙 문단 자신의 글을 잰다
  assert_contains "$P3W" 'paths in `specs`, the tail is `설계문서 N개 (<경로> · <경로> …)`' "P3: 둘 이상이면 꼬리가 설계문서 N개다(규칙 문단)"
  assert_contains "$P3W" "Do not take the intent file's first heading then" "P3: 여러 문서면 의도 파일의 첫 제목을 쓰지 않는다(규칙 문단)"

  local S1; S1="$(awk '/^### Step 1 — scope$/{f=1;next} f&&/^### Step 1b/{exit} f' "$SK")"
  assert_grep "$S1" '^ *\| range \| `--mode range --scope-file "\$RD/range-scope\.txt"` \|$' "Step 1c 표: range 행이 범위 파일을 넘긴다"
  assert_contains "$S1" '범위 모드는 1a 를 돌리지 않는다' "Step 1: 범위 모드는 override — 1a 를 돌리지 않는다"
  assert_contains "$(awk '/^### Step 1b /{f=1;next} f&&/^### Step 3 /{exit} f' "$SK")" '범위 모드는 `check-review-scope.sh` 를 돌리지 않는다' "Step 1b: 범위 모드는 건너뛴다"
  # 한 실행은 한 번 지난다 — 캐시는 이 실행 동안만 쓰고, 뒤 반복이 다시 쓴다는 문구가 없다
  assert_contains "$(awk '/^### Step 1b /{f=1;next} f&&/^### Step 3 /{exit} f' "$SK")" '`$degraded_reason`, `$degraded` for the turn.' "Step 1b: 캐시는 이 실행(턴) 동안 쓴다"
  assert_not_contains "$(awk '/^### Step 1b /{f=1;next} f&&/^### Step 3 /{exit} f' "$SK")" 'later iterations' "Step 1b: 뒤 반복이 캐시를 다시 쓴다는 옛 문구가 없다(위 양성 짝)"
  # codex 가 읽는 트리 — 표의 네 칸을 커밋하지 않은 변경이 있는 레포에서 실제로 돌린다
  local CX RDX RX mode sealed; RDX="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; RX="$RDX/repo"
  printf 'status: ok\nstart: aaa111\nend: bbb222\n' > "$RDX/range-scope.txt"; printf 'status: ok\nhead_commit: ccc333\n' > "$RDX/topic-scope.txt"
  git init -q "$RX"; echo old > "$RX/a.txt"; git -C "$RX" add -A; git -C "$RX" -c user.name=t -c user.email=t@t commit -qm x; echo new > "$RX/a.txt"
  codex_commit() {   # <표의 첫 칸> → 그 줄의 COMMIT= 값을 돌린 결과
    CX="$(awk '/^\*\*다른 전제 각도 — codex/{f=1} f&&/^#### /{exit} f' "$SK" | awk -v m="| $1 | " 'index($0, m)==1{sub(/^.*\| `/, ""); sub(/` \|$/, ""); print}' | sed 's/<session-id>/tablesess01/')"
    ( cd "$RX" && QG="$PLUGIN_ROOT" RD="$RDX" bash -c "printf '%s' ${CX:-없음}" )
  }
  assert_eq "$(codex_commit range)" "bbb222" "Step 3: 범위 모드의 codex 는 범위 파일의 끝 커밋을 읽는다"
  assert_eq "$(codex_commit 'topic (`status: ok`)')" "ccc333" "Step 3: 토픽 모드의 codex 는 합친 커밋을 읽는다"
  assert_contains "$(codex_commit branch)" 'Step 1c' "Step 3: branch 모드의 codex 는 Step 1c 가 낸 커밋을 읽는다"
  assert_contains "$(codex_commit branch)" 'head:' "Step 3: 그 커밋은 head: 값이다 — HEAD 를 다시 풀지 않는다"
  sealed="$(codex_commit 'session · paths · 그 밖')"
  assert_eq "$(git -C "$RX" show "$sealed:a.txt" 2>&1)" "new" "Step 3: 세션 모드의 codex 는 커밋하지 않은 변경까지 담은 커밋을 읽는다"
  rm -rf -- "$RDX"
  assert_contains "$(awk '/^### Step 4\.5 /{f=1;next} f&&/^---$/{exit} f' "$SK")" '`$RD/range-scope.txt` 를 보인다' "Step 4.5: 범위 모드면 범위 파일을 판정 꼬리 뒤에 보인다"

  # 범위 모드도 한 번 지나고 묻지 않는다 — 끝내기 질문(범위 모드 갈래)이 없고, 고칠 목록은 다른 실행과 같다
  local P2W; P2W="$(awk '/^\*\*P2b — /{f=1} /^\*\*리뷰 트리 /{f=0} f' "$SK")"
  assert_contains "$P2W" '앱을 걷지 않고' "P2b: 범위 모드는 앱을 걷지 않는다(양성 짝)"
  assert_contains "$P2W" 'PR 코멘트를 달지 않는다' "P2b: 범위 모드는 PR 코멘트를 달지 않는다(양성 짝)"
  assert_not_contains "$(cat "$SK"; moved_text)" '범위 모드 갈래' "범위 모드의 끝내기 질문 갈래가 없다"
  assert_not_contains "$P2W$(cat "$START")" '고치고 다시 돌지 않고' "P2b: 고치고 다시 돌지 않는다는 옛 갈래 안내가 없다"

  local E2; E2="$(awk '/^## e2e$/{f=1;next} f&&/^\*\*E0/{exit} f' "$SK")"
  assert_contains "$E2" '범위 모드는 질문 없이 걷기를 건너뛰' "e2e: 범위 모드는 걷지 않는다"
  assert_contains "$E2" '[quality-gates] 범위 모드라 앱을 걷지 않는다' "e2e: 걷지 않는 이유를 공시한다"

  local FV; FV="$(awk '/^## Final verdict$/{f=1;next} f&&/^## Publish$/{exit} f' "$SK")"
  local vf; vf="$(printf '%s\n' "$FV" | python3 -I -X utf8 -c "$PY_VERDICT_FENCES")"
  assert_grep "$vf" '^VERDICT_FENCES:3$' "판정 펜스는 셋이다(양성 짝)"
  assert_grep "$vf" '^SHA_SLOT_FENCES:3$' "판정 펜스 셋 모두 범위 자리를 판정 스크립트에 넘긴다 — 범위 파일을 다시 읽거나 HEAD 를 스스로 풀지 않는다"
  assert_eq "$(grep -v '^#' "$RVS" | grep -F 'rev-parse --short' | sort -u | sed 's/^ *//')" 'if [ "$S_LINE" = "범위 아님" ]; then S_ARGS=(--sha "$(git rev-parse --short HEAD)")' \
    "판정 스크립트는 「범위 아님」 일 때만 지금 HEAD 를 쓴다"
  assert_not_contains "$(cat "$RVS")" 'range-scope.txt' "판정 스크립트는 범위 파일을 읽지 않는다"
  assert_grep "$FV" '^\| `QG_ARGS_S` [^|]*\| [^|]*리뷰 트리 펜스가 낸 줄 \|' "Final verdict: 범위 모드면 범위 결과 줄을 넣는다"
  assert_contains "$(printf '%s\n' "$FV" | fence_with 'run_record.sh"')" '"$QG/scripts/run_record.sh" --session "<session-id>" ' "기록 펜스를 뽑았다"
  assert_contains "$(cat "$RECORD")" "if [ -f \"\$RD/range-scope.txt\" ]; then printf '\n## 범위\n\n'; cat \"\$RD/range-scope.txt\"; fi" "기록 스크립트: 범위 모드면 ## 범위 절을 남긴다"

  local PB; PB="$(awk '/^## Publish$/{f=1;next} f&&/^## /{exit} f' "$SK")"
  [ -n "$PB" ] && ok "게시 절을 뽑았다" || no "게시 절이 비었다"
  assert_contains "$PB" '펜스가 sink 를 부르지 않고' "게시: 범위 모드는 달지 않고 공시한다"
  # 범위 거절은 게시 펜스가 부르는 스크립트 하나 안에 있다 — sink 를 부르는 줄 앞(범위 공시 · sink 에 닿지 않음). 결과 파일의 `## 게시` 줄로
  # 건너뛰는 첫 검사는 없다(R7 §2 — 심은 줄이 게시를 막지 못한다).
  local pf; pf="$(printf '%s\n' "$PB" | fence_with 'run_publish.sh"')$(cat "$PUBLISH")"
  local l_rng l_sink
  assert_not_contains "$pf" "grep -qx '## 게시'" "게시 펜스: 결과 파일의 \`## 게시\` 줄로 건너뛰는 첫 검사가 없다"
  l_rng="$(printf '%s\n' "$pf" | grep -nxF 'if [ -f "$D/range-scope.txt" ]; then' | head -n 1 | cut -d: -f1)"
  l_sink="$(printf '%s\n' "$pf" | grep -nF 'bash "$HERE/publish-comment.sh"' | head -n 1 | cut -d: -f1)"
  if [ -n "$l_rng" ] && [ -n "$l_sink" ] && [ "$l_rng" -lt "$l_sink" ]; then
    ok "게시 펜스: 범위 거절이 publish-comment.sh 를 부르는 줄 앞에 있다"
  else no "게시 펜스: 범위 거절 위치 (range=$l_rng sink=$l_sink)"; fi
  assert_eq "$(printf '%s\n' "$PB" | cat - "$PUBLISH" | grep -c '범위 모드라 PR 코멘트를 달지 않는다(범위에는')" "2" "게시: 범위 문구는 설명 한 줄 + 게시 스크립트 한 줄뿐이다(따로 떨어진 범위 펜스가 없다)"

  echo "[문면 — differential-test.md · 그 스크립트 · state-file-format.md]"
  assert_file_grep "$DT" 'scope0=range' "D0: 범위 모드의 기준선은 시작 커밋"
  assert_file_grep "$AXIS" '\-\-range "\$RD/range-scope.txt"' "D1: HEAD 축은 create-head --range"
  assert_file_grep "$DT" '\-\-topic <start> <end>' "D2: 범위의 후보는 --topic <start> <end>"
  assert_file_grep "$DT" '\-\-total \-\-tree <end>' "D2: 범위의 분모는 --total --tree <end>"
  assert_file_grep "$SF" '^## 범위$' "state-file-format: ## 범위 절"
  assert_contains "$(awk '/^같은 폴더의 다른 파일/{f=1} f' "$SF")" '`range-scope.txt`' "state-file-format: 다른 파일 목록에 range-scope.txt"
  assert_contains "$(awk '/^같은 폴더의 다른 파일/{f=1} f' "$SF")" '`review-tree.txt`' "state-file-format: 다른 파일 목록에 review-tree.txt"
}

# 범위 모드의 리뷰어가 읽는 트리(보안) — 체크아웃이 시작이든 끝이든, 커밋 안 된 변경과
# 추적 안 된 파일이 있어도 리뷰어는 늘 끝 커밋의 임시 트리를 읽는다. P2b · 리뷰 트리 · 지우기 펜스를 그대로 돌린다.
case_review_tree() {
  echo "[리뷰 트리 — 펜스]"
  local sid=sid12345 p2b tree rmf out rc rt where
  rt_run() {   # rt_run <본문> — R 에서 플러그인 루트를 주고 돌린다. out · rc 를 채운다.
    printf '%s\n' "$1" > "$ROOT/rt.sh"
    out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash "$ROOT/rt.sh" 2>"$ROOT/rt.err"); rc=$?
  }
  local P2B; P2B="$(awk '/^\*\*P2b — /{f=1} /^\*\*P3 — /{f=0} f' "$SK")"
  p2b="$(printf '%s\n' "$P2B" | fence_with 'resolve-range.sh')"
  tree="$(printf '%s\n' "$P2B" | fence_with 'run_start.sh" review-tree' | LC_ALL=C sed "s/<session-id>/$sid/g")"
  rmf="$(awk '/^## Final verdict$/{f=1;next} f&&/^## Publish$/{exit} f' "$SK" | fence_with 'run_cleanup.sh" finish' | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e 's/<메모 경로 · 없음 · 모름>/없음/')"
  [ -n "$tree" ] && ok "P2b 의 리뷰 트리 펜스를 뽑았다" || no "P2b 에 리뷰 트리 펜스(review_tree:)가 없다"
  [ -n "$rmf" ] && ok "Final verdict 의 리뷰 트리 지우기 펜스를 뽑았다" || no "Final verdict 에 리뷰 트리 지우기 펜스가 없다"

  for where in end start; do
    # 체크아웃을 끝(where=end) 또는 시작(where=start)에 두고, 추적 파일을 고치고 추적 안 된 파일을 둔다
    mkfix
    if [ "$where" = end ]; then git -C "$R" checkout -q --detach "$E"; fi
    rt_run "$(printf '%s\n' "$p2b" | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e "s/\\\$ARGUMENTS/range $S/g")"
    if [ "$where" = end ]; then
      assert_eq "$(sed -n 's/^head_is_end: //p' "$F" 2>/dev/null)" "yes" "[$where] 전제: 체크아웃이 범위 끝이다(head_is_end 는 그대로 공시된다)"
    else
      assert_eq "$(sed -n 's/^head_is_end: //p' "$F" 2>/dev/null)" "no" "[$where] 전제: 체크아웃(시작 커밋)은 범위 끝이 아니다"
    fi
    printf '# dirty\n' > "$R/README.md"; printf 'x\n' > "$R/untracked-probe.txt"
    rt_run "$tree"
    assert_eq "$rc" "0" "[$where] 리뷰 트리 펜스 rc 0"
    assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "qg-verdict-args: --sha $(git -C "$R" rev-parse --short "$E")" "[$where] 리뷰 트리 펜스가 끝 커밋의 범위 결과 줄을 낸다"
    assert_eq "$(printf '%s\n' "$out" | grep -c '^review_tree: checkout$')" "0" "[$where] 지금 체크아웃을 리뷰어에게 넘기지 않는다"
    rt="$(printf '%s\n' "$out" | sed -n 's/^review_tree: //p')"
    if [ -n "$rt" ] && [ -d "$rt" ]; then
      assert_eq "$(git -C "$rt" rev-parse HEAD)" "$E" "[$where] 리뷰 트리의 HEAD = 끝 커밋"
      assert_eq "$(cat "$rt/README.md")" "# a" "[$where] 커밋 안 된 추적 변경이 리뷰 트리에 없다"
      [ ! -e "$rt/untracked-probe.txt" ] && ok "[$where] 추적 안 된 파일이 리뷰 트리에 없다" || no "[$where] 추적 안 된 파일이 리뷰 트리에 있다"
      assert_eq "$(cat "$R/README.md")" "# dirty" "[$where] 체크아웃의 변경은 그대로다"
      assert_eq "$(cat "$D/review-tree.txt" 2>/dev/null)" "$rt" "[$where] review-tree.txt 에 그 경로를 남긴다"
      rt_run "$rmf"
      [ ! -d "$rt" ] && ok "[$where] 지우기 펜스가 리뷰 트리를 지웠다" || no "[$where] 리뷰 트리가 남았다: $rt"
      [ ! -e "$D/review-tree.txt" ] && ok "[$where] 지우기 펜스가 review-tree.txt 도 지웠다" || no "[$where] review-tree.txt 가 남았다"
    else
      no "[$where] 끝 커밋의 임시 트리를 내지 않았다 (out: $out · err: $(cat "$ROOT/rt.err"))"
    fi
  done

  # 트리를 못 만들면 0 이 아닌 값으로 멈춘다 — 체크아웃으로 대신하지 않는다
  cp "$F" "$ROOT/rs.bak"
  sed 's/^end: .*/end: 0000000000000000000000000000000000000000/' "$ROOT/rs.bak" > "$F"
  rt_run "$tree"
  [ "$rc" -ne 0 ] && ok "트리를 못 만들면 0 이 아닌 값으로 끝난다 (rc $rc)" || no "트리를 못 만들었는데 rc 0"
  assert_not_contains "$out" 'review_tree:' "못 만들면 리뷰 트리 줄을 내지 않는다(체크아웃으로 대신하지 않는다)"
  [ ! -e "$D/review-tree.txt" ] && ok "못 만들면 review-tree.txt 가 없다" || no "못 만들었는데 review-tree.txt 가 있다"
  assert_contains "$(cat "$ROOT/rt.err")" '지금 체크아웃으로 대신하지 않고 멈춘다' "못 만들면 멈춤 줄을 낸다"
  rm -f "$D/review-tree.txt"; rt_run "$rmf"
  assert_eq "$rc" "0" "지울 트리가 없으면 지우기 펜스는 아무 일 없이 끝난다"

  # 그 자리가 다른 저장소(A)의 worktree 면 남기고, 스크립트의 까닭과 폴더의 경로를 보인다
  local slot; slot="$(cd "$R" && pwd -P)/.claude/worktrees/qg-head-$sid"
  mkdir -p "${slot%/*}"; git -C "$A" worktree add -q --detach "$slot" && echo mine > "$slot/precious"
  printf '%s\n' "$slot" > "$D/review-tree.txt"; rt_run "$rmf"
  assert_eq "$(cat "$slot/precious" 2>/dev/null)" "mine" "남의 폴더면 지우기 펜스가 남긴다"
  assert_contains "$(grep '^qg-worktree: ' "$ROOT/rt.err")" "지우지 않는다: $slot" "남의 폴더면 스크립트의 까닭이 보인다"
  assert_contains "$(grep '^\[quality-gates\] ' "$ROOT/rt.err")" "$slot" "남의 폴더면 안내가 그 폴더의 경로를 보인다"
  assert_not_contains "$(cat "$ROOT/rt.err")" 'worktree remove' "남의 폴더를 강제로 지우라고 권하지 않는다"

  # 리뷰 트리의 경로를 기록하지 못하면(그 자리가 폴더라 쓰지 못한다) 멈춘다 — 트리를 지웠는지는 사실대로 말한다
  mkfix; slot="$(cd "$R" && pwd -P)/.claude/worktrees/qg-head-$sid"
  rt_run "$(printf '%s\n' "$p2b" | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e "s/\\\$ARGUMENTS/range $S/g")"
  mkdir "$D/review-tree.txt"
  rt_run "$tree"
  assert_eq "$rc" "6" "경로를 기록하지 못하면 6 으로 멈춘다"
  assert_not_contains "$out" 'review_tree:' "경로를 기록하지 못하면 리뷰 트리 줄을 내지 않는다"
  [ ! -e "$slot" ] && ok "경로를 기록하지 못하면 만든 트리를 지운다" || no "경로를 기록하지 못했는데 트리가 남았다: $slot"
  assert_contains "$(cat "$ROOT/rt.err")" '트리를 지우고 멈춘다' "트리를 지웠으면 지웠다고 말한다"
  # 만든 트리의 .git 이 그 사이 다른 저장소(A)를 가리키게 바뀌면 remove 가 거절한다 — 진짜 스크립트를 부르고 .git 만 바꾸는 루트로 돌린다
  mkdir -p "$ROOT/swap/scripts"
  printf '#!/bin/bash\nout=$("%s" "$@"); rc=$?\n[ "$1" != create-head ] || [ "$rc" != 0 ] || printf "gitdir: %%s\\n" "%s" > "$out/.git"\n[ -z "$out" ] || printf "%%s\\n" "$out"\nexit "$rc"\n' \
    "$PLUGIN_ROOT/scripts/qg-worktree.sh" "$A/.git" > "$ROOT/swap/scripts/qg-worktree.sh"; chmod +x "$ROOT/swap/scripts/qg-worktree.sh"
  cp "$START" "$ROOT/swap/scripts/"
  printf '%s\n' "$tree" > "$ROOT/rt.sh"
  out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$ROOT/swap" bash "$ROOT/rt.sh" 2>"$ROOT/rt.err"); rc=$?
  assert_eq "$rc" "6" "지우기가 거절돼도 6 으로 멈춘다"
  assert_not_contains "$out" 'review_tree:' "지우기가 거절돼도 리뷰 트리 줄을 내지 않는다"
  [ -d "$slot" ] && ok "거절된 트리는 남아 있다(전제)" || no "거절된 트리가 없다 — 아래가 공허하다"
  assert_contains "$(grep '^\[quality-gates\] ' "$ROOT/rt.err")" "$slot" "지우지 못한 트리의 경로를 보인다"
  assert_not_contains "$(cat "$ROOT/rt.err")" '지우고 멈춘다' "지우지 못했으면 지웠다고 말하지 않는다"
  assert_not_grep "$(cat "$ROOT/rt.err")" 'worktree remove|rm -rf|--force' "지우지 못한 트리를 강제로 지우라고 권하지 않는다"
}


# ── 끝에서 끝 사슬 ───────────────────────────────────────────────────────
# 픽스처: 레포 A(trunk: S → c1(설계 a · 코드) → E(설계 b · tests/test_x.sh 100755)) · 클론 R 을 S 에 체크아웃.
# 견본을 파일에서 한 번 짓는다(S · E 를 채운다). mkfix 가 케이스마다 새 자리에 복사해 전역 A R S E D F 를 채운다.
A="$TPL/A"; R="$TPL/R"
git init -q -b trunk "$A"
echo "# a" > "$A/README.md"; g "$A" add README.md; g "$A" commit -q -m c0
S=$(git -C "$A" rev-parse HEAD)
mkdir -p "$A/docs/specs" "$A/src" "$A/tests"
printf '# A 설계\n- a\n' > "$A/docs/specs/a-design.md"
printf 'echo x\n' > "$A/src/x.sh"
g "$A" add -A; g "$A" commit -q -m "feat: x" -m "Spec: docs/specs/a-design.md"
printf '# B 설계\n- b\n' > "$A/docs/specs/b-design.md"
printf '#!/bin/sh\n. ./src/x.sh\n' > "$A/tests/test_x.sh"; chmod +x "$A/tests/test_x.sh"
g "$A" add -A; g "$A" commit -q -m "test: x" -m "Spec: docs/specs/b-design.md"
E=$(git -C "$A" rev-parse HEAD)
git clone -q "$A" "$R"
git -C "$R" checkout -q --detach "$S"
rm -rf "$R/.git/logs"   # 클론의 reflog 는 견본 경로(clone: from …)를 담는다 — 사본에 싣지 않는다
unset A R   # mkfix 를 부르지 않은 케이스가 견본을 쓰지 않고 set -u 로 멈추게

mkfix() {
  local d; d=$(mktemp -d "$ROOT/fix.XXXXXX")
  [ -n "$d" ] && [ -d "$d" ] || { echo "FAIL: mktemp"; exit 1; }
  cp -R "$TPL/." "$d/" || exit 1
  A="$d/A"; R="$d/R"
  git -C "$R" remote set-url origin "$A"
  D="$R/.claude/quality-gates/sid12345"; mkdir -p "$D"; F="$D/range-scope.txt"
}

specs_of() {   # 읽을 수 없는 JSON 은 빈 줄 — 단언이 실패로 센다
  python3 -I -X utf8 -c '
import json, sys
try:
    print(" ".join(json.loads(sys.stdin.read())["specs"]))
except Exception:
    print("")'
}

case_chain_agrees() {
  echo "[사슬 — 스크립트]"
  mkfix
  assert_eq "$(git -C "$R" rev-parse HEAD)" "$S" "전제: R 은 시작 커밋에 체크아웃돼 있다"
  assert_eq "$(git -C "$A" ls-files -s tests/test_x.sh | cut -c1-6)" "100755" "전제: tests/test_x.sh 는 실행 비트가 있다"
  local out rc
  out=$(cd "$R" && bash "$PLUGIN_ROOT/scripts/resolve-range.sh" --out "$F" -- range "$S" 2>"$ROOT/err"); rc=$?
  assert_eq "$rc" "0" "resolve-range rc 0"
  assert_eq "$(sed -n 's/^start: //p' "$F")" "$S" "범위 파일 start = S"
  assert_eq "$(sed -n 's/^end: //p' "$F")" "$E" "범위 파일 end = E (origin/HEAD)"
  assert_eq "$(sed -n 's/^end_from: //p' "$F")" "origin/HEAD" "끝을 생략하면 origin/HEAD 에서 온다"

  out=$(cd "$R" && bash "$PLUGIN_ROOT/scripts/review-diff.sh" --dir "$D" --iter 1 --mode range --scope-file "$F" 2>"$ROOT/err"); rc=$?
  assert_eq "$rc" "0" "review-diff rc 0"
  assert_eq "$(field base "$out")" "$S" "review-diff 의 base: = S"
  assert_eq "$(field head "$out")" "$E" "review-diff 의 head: = E"
  assert_file_grep "$D/review-i1.names" '^src/x\.sh$' "리뷰 diff 에 범위 안 코드 변경이 있다"

  out=$(cd "$R" && bash "$PLUGIN_ROOT/scripts/discover-spec.sh" --intent-out "$D/intent.md" --range "$S" "$E" 2>"$ROOT/err"); rc=$?
  assert_eq "$rc" "0" "discover-spec rc 0"
  assert_eq "$(printf '%s' "$out" | specs_of)" "docs/specs/a-design.md docs/specs/b-design.md" "specs 둘, 커밋 순서"
  assert_file_grep "$D/intent.md" '^<!-- qg-spec 2/2: docs/specs/b-design\.md -->$' "의도 파일에 문서 구분 줄이 있다"

  out=$(cd "$R" && bash "$PLUGIN_ROOT/scripts/compute-test-scope-candidates.sh" --topic "$S" "$E" 2>"$ROOT/err"); rc=$?
  assert_eq "$rc" "0" "후보 rc 0"
  assert_grep "$out" '^tests/test_x\.sh$' "후보에 tests/test_x.sh"

  local ht
  ht=$(cd "$R" && bash "$PLUGIN_ROOT/scripts/qg-worktree.sh" create-head "$E" sid12345 --range "$F" 2>"$ROOT/err"); rc=$?
  assert_eq "$rc" "0" "create-head --range rc 0"
  if [ -n "$ht" ] && [ -d "$ht" ]; then
    assert_eq "$(git -C "$ht" rev-parse HEAD)" "$E" "HEAD 축 트리의 HEAD = E"
    (cd "$R" && bash "$PLUGIN_ROOT/scripts/qg-worktree.sh" remove "$ht" >/dev/null 2>&1)
    [ ! -d "$ht" ] && ok "만든 트리를 지웠다" || no "만든 트리가 남았다: $ht"
  else
    no "HEAD 축 트리를 만들지 못했다: $(cat "$ROOT/err")"
  fi
}

# 같은 사슬을 SKILL · reference 의 펜스 그대로 — 펜스가 스크립트에 넘기는 값이 범위 파일의 두 커밋인가
case_fences_agree() {
  echo "[사슬 — 펜스]"
  mkfix
  local sid=sid12345 body out rc
  run_fence() {   # run_fence <본문> — R 에서 플러그인 루트를 주고 돌린다. out · rc 를 채운다.
    printf '%s\n' "$1" > "$ROOT/fence.sh"
    out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash "$ROOT/fence.sh" 2>"$ROOT/err"); rc=$?
  }

  body="$(awk '/^\*\*P2b — /{f=1} /^\*\*P3 — /{f=0} f' "$SK" | fence_with 'resolve-range.sh')"
  [ -n "$body" ] && ok "P2b 펜스를 뽑았다" || no "P2b 펜스가 없다"
  body="$(printf '%s\n' "$body" | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e "s/\\\$ARGUMENTS/range $S/g")"
  run_fence "$body"
  assert_contains "$out" 'range rc=0' "P2b 펜스: range rc=0"
  assert_eq "$(sed -n 's/^end: //p' "$F" 2>/dev/null)" "$E" "P2b 펜스가 범위 파일을 세션 폴더에 썼다(end = E)"

  body="$(awk '/^\*\*P3 — /{f=1} /^## Flow/{f=0} f' "$SK" | fence_with ' --range ' | LC_ALL=C sed "s/<session-id>/$sid/g")"
  run_fence "$body"
  assert_contains "$out" 'intent rc=0' "P3 범위 펜스: intent rc=0"
  assert_eq "$(printf '%s\n' "$out" | grep '^{' | specs_of)" "docs/specs/a-design.md docs/specs/b-design.md" "P3 범위 펜스: specs 둘"

  body="$(fence_with 'scope0=' < "$DT" | LC_ALL=C sed "s/<session-id>/$sid/g")"
  run_fence "$body"
  assert_grep "$out" '^scope0=range$' "D0 펜스: scope0=range"
  assert_grep "$out" "^boundary=$S\$" "D0 펜스: 기준선 커밋 = S"

  body="$(fence_with 'differential_axis.sh" head-tree ' < "$DT" | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e 's/<D0 의 스코프: [^>]*>/range/' -e "s/<D0 의 기준선 커밋>/$S/")"
  run_fence "$body"
  assert_grep "$out" '^axis=ok$' "D1 펜스: axis=ok"
  assert_grep "$out" '^scope=range$' "D1 펜스: scope=range"
  assert_grep "$out" "^head_commit=$E\$" "D1 펜스: head_commit = E"
  local ht; ht="$(printf '%s\n' "$out" | sed -n 's/^head_tree=//p')"
  if [ -n "$ht" ] && [ -d "$ht" ]; then
    assert_eq "$(git -C "$ht" rev-parse HEAD)" "$E" "D1 펜스: HEAD 축 트리의 HEAD = E"
    (cd "$R" && bash "$PLUGIN_ROOT/scripts/qg-worktree.sh" remove "$ht" >/dev/null 2>&1)
  else
    no "D1 펜스가 HEAD 축 트리를 만들지 못했다: $(cat "$ROOT/err")"
  fi

  body="$(fence_with 'differential_axis.sh" candidates ' < "$DT" | LC_ALL=C sed "s/<session-id>/$sid/g")"
  run_fence "$body"
  assert_grep "$out" '^tests/test_x\.sh$' "D2 펜스: 후보에 범위 안 테스트(tests/test_x.sh)"
  assert_contains "$out" 'candidates rc=0' "D2 펜스: candidates rc=0"
  assert_grep "$out" '^1$' "D2 펜스: 분모는 끝 커밋 트리의 테스트 수(1)"
  assert_contains "$out" 'total rc=0' "D2 펜스: total rc=0"

  run_fence "$(awk '/^\*\*P2b — /{f=1} /^\*\*P3 — /{f=0} f' "$SK" | fence_with 'run_start.sh" review-tree' | LC_ALL=C sed "s/<session-id>/$sid/g")"
  (cd "$R" && bash "$PLUGIN_ROOT/scripts/qg-worktree.sh" remove "$(cat "$D/review-tree.txt")" >/dev/null 2>&1)
  out="$(printf '%s\n' "$out" | tail -n 1)"
  assert_eq "$out" "qg-verdict-args: --sha $(git -C "$R" rev-parse --short "$E")" "판정 커밋: 범위 결과 줄은 끝 커밋이다(체크아웃은 시작 커밋)"
  assert_not_contains "$out" "$(git -C "$R" rev-parse --short HEAD)" "판정 커밋: 범위 결과 줄은 지금 체크아웃(시작 커밋)이 아니다(양성 짝)"
  # 그 줄을 판정 펜스 셋에 넣는다 — 판정 줄의 커밋은 끝 커밋이고, 줄을 잃으면 셋 다 판정 없이 멈춘다(체크아웃으로 대신하지 않는다)
  local sline="$out" m
  for m in final-verdict trivia-verdict scope-empty-verdict; do
    set -- "<session-id>=$sid"
    [ "$m" = final-verdict ] && set -- "$@" "QG_ARGS_R=qg-verdict-args: --blocking 0 --optional 0" "QG_ARGS_RR=되올림 없음" \
      "QG_ARGS_D=qg-verdict-args: --new-failures 0" "QG_ARGS_E=qg-verdict-args: --e2e 안 함"
    python3 -I "$PLUGIN_ROOT/tests/lib/verdict_fence.py" "$SK" "$m" "$ROOT/verdict.sh" "$@" "QG_ARGS_S=$sline"
    run_fence "$(cat "$ROOT/verdict.sh")"
    assert_grep "$out" "^qg: .* · $(git -C "$R" rev-parse --short "$E")\$" "$m 펜스: 판정 줄의 커밋이 범위의 끝이다"
    rm -f "$D/verdict.out"
    python3 -I "$PLUGIN_ROOT/tests/lib/verdict_fence.py" "$SK" "$m" "$ROOT/verdict.sh" "$@" "QG_ARGS_S="
    run_fence "$(cat "$ROOT/verdict.sh")"
    assert_eq "$out" "" "$m 펜스: 범위 줄을 잃으면 판정 줄이 없다"
    assert_contains "$(cat "$ROOT/err")" '범위 결과 줄이 비었다' "$m 펜스: 멈춘 이유를 밝힌다"
    [ ! -e "$D/verdict.out" ] && ok "$m 펜스: 범위 줄을 잃으면 verdict.out 을 쓰지 않는다" || no "$m 펜스: verdict.out 이 생겼다"
  done

  printf -- '---\nsession_id: "%s"\n---\n\n# qg result\n' "$sid" > "$D/result.md"
  # 게시 펜스(하나뿐) — 플러그인 루트는 sink 호출을 기록하는 대역이다
  mkdir -p "$ROOT/fakeplug/scripts"
  printf '#!/bin/sh\necho called >> "%s"\necho "posted: x"\n' "$ROOT/sink.log" > "$ROOT/fakeplug/scripts/publish-comment.sh"
  chmod +x "$ROOT/fakeplug/scripts/publish-comment.sh"; cp "$PUBLISH" "$ROOT/fakeplug/scripts/"; : > "$ROOT/sink.log"
  body="$(awk '/^## Publish$/{f=1;next} f&&/^## /{exit} f' "$SK" | fence_with 'run_publish.sh"' \
    | LC_ALL=C sed -e "s/<session-id>/$sid/g" -e "s|\${CLAUDE_PLUGIN_ROOT}|$ROOT/fakeplug|")"
  assert_contains "$body" "run_publish.sh" "게시 펜스를 뽑았다"
  run_fence "$body"
  assert_eq "$out" "게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)" "게시 펜스: 범위 모드면 범위 공시 줄"
  assert_eq "$(grep -cx '## 게시' "$D/result.md")" "1" "게시 펜스: ## 게시 절을 남긴다"
  assert_eq "$(cat "$ROOT/sink.log")" "" "게시 펜스: 범위 모드면 sink 를 부르지 않는다"
  run_fence "$body"
  assert_eq "$out" "게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)" "게시 펜스: 두 번째도 범위 공시 줄(거절하지 않는다)"
  assert_eq "$(grep -cx '## 게시' "$D/result.md")" "1" "게시 펜스: 두 번째도 ## 게시 는 하나뿐이다"
  assert_eq "$(cat "$ROOT/sink.log")" "" "게시 펜스: 두 번째도 범위 모드면 sink 를 부르지 않는다"
}

# 준비물 사본 격리 — 한 사본에서 더한 커밋이 다음 사본에 없고, 사본 R 의 origin 은 그 사본의 A 이며, 사본의 .git 이
# 견본 경로를 담지 않는다. 견본 경로는 두 꼴(받은 꼴 · 링크를 푼 실제 경로 — macOS 의 /var → /private/var)로 찾는다.
case_mkfix_copies_are_isolated() {
  echo "[준비물 — 사본 격리]"
  mkfix
  local a1="$A" sha real
  printf 'iso\n' > "$R/iso.txt"; g "$R" add iso.txt; g "$R" commit -q -m iso
  sha=$(git -C "$R" rev-parse HEAD)
  git -C "$R" push -q origin HEAD:refs/heads/iso 2>/dev/null
  git -C "$a1" cat-file -e "$sha" 2>/dev/null
  assert_eq "$?" "0" "사본 격리: 첫 사본 R 의 커밋이 origin(그 사본의 A)으로 push 됐다(양의 짝)"
  mkfix
  assert_eq "$(git -C "$R" rev-parse HEAD) $(cat "$R/README.md") $(git -C "$R" worktree list | grep -c .) $(git -C "$A" rev-list --all | grep -c .)" \
    "$S # a 1 3" "사본 격리: 새 사본은 견본 그대로다 — R 은 시작 커밋 · README 그대로 · worktree 하나 · A 커밋 셋(양의 짝)"
  git -C "$R" cat-file -e "$sha" 2>/dev/null
  assert_eq "$?" "1" "사본 격리: 앞 사본에 더한 커밋이 새 사본 R 에 없다"
  git -C "$A" cat-file -e "$sha" 2>/dev/null
  assert_eq "$?" "1" "사본 격리: 앞 사본이 push 한 커밋이 새 사본 A 에 없다"
  assert_eq "$(git -C "$R" remote get-url origin)" "$A" "사본 격리: 사본 R 의 origin 은 그 사본의 A 다"
  real=$(cd "$TPL" && pwd -P)
  assert_eq "$({ grep -rlF "$TPL" "$A/.git" "$R/.git"; grep -rlF "$real" "$A/.git" "$R/.git"; } | grep -c .)" "0" \
    "사본 격리: 사본 A · R 의 .git 에 견본 경로가 없다(두 꼴 모두)"
}

case_text_locks
case_chain_agrees
case_fences_agree
case_review_tree
case_mkfix_copies_are_isolated
finish

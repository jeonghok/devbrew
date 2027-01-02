#!/usr/bin/env bash
# artifact-critique SKILL orchestration-shape locks.
set -u
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
S="plugins/quality-gates/skills/artifact-critique/SKILL.md"
RS="plugins/quality-gates/scripts/artifact_round.sh"   # 라운드의 셸 — 본문은 갈래로 부른다
. shared/tests/assert.sh

# 앞 글(압축된 뒤에 할 일 · 안전 규칙과 단계 요약)에도 스크립트 이름과 규칙이 나온다. 절차를 보는 단언은 진입 게이트부터만 본다.
body_lines() { awk '/^## 진입 게이트/{f=1} f' "$S"; }
BODY="$(body_lines)"
section() { awk -v h="$1" '$0==h{f=1; print; next} f&&/^## /{exit} f' "$S"; }   # section <## 제목 줄>

# frontmatter + narrow Bash allowlist (no wildcard)
assert_file_grep "$S" '^name: artifact-critique$' "skill name"
assert_file_absent "$S" '^\s*-\s*Bash\(\*\)\s*$' "no Bash(*) wildcard (narrow allowlist)"
assert_contains "$(cat "$S")" 'classify_artifact_target.py' "wires E1 classifier"
assert_contains "$BODY" 'artifact_branch_guard.sh' "wires E2 branch guard"
assert_contains "$BODY" 'artifact_change_signal.sh' "wires change signal"
assert_contains "$BODY" 'artifact_commit.sh' "wires commit-scope"
for verb in merge synth; do
  assert_contains "$(cat "$S")" "artifact_round.sh\" $verb " "wires synthesizer: $verb"
done
assert_contains "$(cat "$RS")" 'synthesize_artifact_findings.py" --phase key' "merge 는 합성기의 key 걸음을 부른다"
assert_contains "$(cat "$RS")" 'synthesize_artifact_findings.py" --phase synth' "synth 는 합성기의 synth 걸음을 부른다"
assert_contains "$BODY" 'artifact_stagnation.py' "wires stagnation"
assert_contains "$BODY" 'artifact_max_rounds.sh' "wires max-rounds"
for verb in start wait close; do
  assert_contains "$(cat "$S")" "artifact_round.sh\" codex-$verb " "codex 를 herdr 창으로 부른다: $verb"
  assert_contains "$(cat "$RS")" "codex_review $verb " "라운드 스크립트가 codex_review.py 를 부른다: $verb"
done
assert_contains "$(cat "$RS")" 'python3 -I -X utf8 "$S/codex_review.py" "$@"' "라운드 스크립트에 codex_review.py 를 부르는 줄이 있다"

# E1 three-branch classify
assert_grep "$BODY" 'code.*(종료|안내|exit)|코드.*종료' "E1 code -> stop"
assert_contains "$(cat "$S")" 'ambiguous' "E1 ambiguous branch"
# 본문의 게이트 호출(백틱으로 감싼 `AskUserQuestion` 뒤에 「으로」 나 「:」)만 잰다 — 낱말만 언급한 산문으로는 통과하지 않는다.
assert_file_grep "$S" '`AskUserQuestion`(으로|:)' "E1/E3 gates call AskUserQuestion in the body (call form followed by 으로 or :, not a bare mention in prose)"

# E2b clean precondition + E3 disclosure-integrity
# `커밋/stash 후 재실행` 은 E2b 집행 본문의 dirty 거절 안내에만 있다 — 절 머리로는 통과하지 않는다.
assert_contains "$(cat "$S")" '커밋/stash 후 재실행' "E2b clean precondition (enforcement body, not heading)"
# E2b 는 untracked 대상도 거절한다(`git diff --quiet HEAD` 는 untracked 를 못 봐 changed:false 로 읽는다) —
# 이 거절 문장은 tracked:false 집행 줄에만 있다.
assert_file_grep "$S" '아직 커밋되지 않은\(untracked\) 파일이라는 것[^.]*알리고 \*\*멈춘 이유로 모은다' "E2b rejects an untracked target (tracked: false reject line, body-unique)"
assert_file_grep "$S" '`changed: true`\(HEAD 대비.*알리고 \*\*멈춘 이유로 모은다' "E2b: 커밋하지 않은 변경도 멈춘 이유로 모은다"
# `disclosure-integrity` 는 E3 본문 문장에만 있다 — 루프 절 머리의 `effective_max_rounds` 로는 통과하지 않는다.
# E3 는 범위 고르기 · 규모 공시다 — 지출 승인을 묻지 않는다. 판정은 E3 절 본문에서만 한다.
E3="$(awk '/^### E3 — /{f=1} f&&/^## /{exit} f' "$S")"
assert_contains "$E3" '### E3 — 범위 고르기 · 규모 공시' "E3 머리가 범위 고르기 · 규모 공시다"
assert_contains "$E3" 'disclosure-integrity' "E3 uses effective_max_rounds (disclosure-integrity, E3 본문 고유)"
assert_grep "$E3" '범위를 고르는 질문이다 —[^.]*띄울 수와 상한을 알린다\.' "E3 끝 문단: 범위 질문 + 규모를 알린다"
assert_contains "$E3" '지출 승인을 묻지 않는다' "E3 지출 승인을 묻지 않는다"
assert_contains "$E3" '**실행**' "E3 선택지 실행"
assert_contains "$E3" '**대상 변경**' "E3 선택지 대상 변경"
assert_contains "$E3" '**취소**' "E3 선택지 취소"
assert_not_contains "$E3" '이유(사용자가 부른 대상 · 모드 그대로다)는 질문 위 글에 쓴다' "E3 첫째 질문: 이유를 질문 위 글에 쓰라는 옛 문장이 없다"
assert_contains "$E3" '「실행」의 설명에는 codex 를 쓸 수 있으면 레포 전체의 내용이 바깥 프로그램에 넘어갈 수 있다는 사실을 싣는다.' "E3 첫째 질문: 「실행」 설명의 알림 문장(바깥 전송)"
assert_contains "$E3" '「1명」' "E3 비평자 수 선택지"
# E3 의 두 자리를 각각 문다 — 한도를 읽는 문장(콜론 꼴)과 질문 틀의 상한 자리(꺾쇠 꼴). 하나를 지우면 다른 하나로 통과하지 않는다.
assert_contains "$E3" '`effective_max_rounds:` 값을 읽어' "E3 effective_max_rounds: 한도 값을 읽는 문장"
assert_contains "$E3" '최대 `<effective_max_rounds>`라운드' "E3 effective_max_rounds: 질문 틀의 상한 자리"
assert_not_contains "$E3" 'consent-integrity' "E3 에 consent-integrity 없다"
assert_not_contains "$E3" '지출-전 명시 승인' "E3 에 지출-전 명시 승인 없다"
assert_not_contains "$E3" '동의 범위 = 실행 범위' "E3 에 동의 범위 = 실행 범위 없다"
assert_not_contains "$(cat "$S")" 'Upfront 동의 게이트' "SKILL 에 Upfront 동의 게이트 없다"

# read-only reviewer dispatch (Law 2)
assert_contains "$BODY" 'artifact-critic' "dispatches artifact-critic"
assert_contains "$BODY" 'artifact-adversarial' "dispatches artifact-adversarial"
# 리뷰어 dispatch 의 프롬프트 칸 `project_dir: <project_dir>` 를 잰다 — E2 머리 · E2c 의 스크립트 인자에는 없는 꼴이다.
assert_contains "$(cat "$S")" 'project_dir: <project_dir>' "threads project_dir to reviewers (prompt field, body-unique)"

# codex degrade: two DISTINCT lines (unavailable vs runtime-fail).
# 두 줄은 각자 자기 글로만 맞는다 — `미가용\(` 는 배너 `codex 미가용(<사유>)` 에만, `리뷰 실패\(` 는 실패 줄에만 있다.
assert_file_grep "$S" '미가용\(|not.*available' "codex unavailable degrade line"
assert_file_grep "$S" '리뷰 실패\(' "codex runtime-fail degrade line (distinct)"

# degraded-adversarial -> NEEDS_RESOLUTION ; un-adjudicated fail-closed 알림
# 이 degraded 게이트 질문 문장은 step 4 본문에만 있다 — 종료 사유 요약의 NEEDS_RESOLUTION 토큰으로는 통과하지 않는다.
# 알릴 것이 여럿인 문장은 그 문장만 잘라 사실마다 짧게 잰다 — 문장의 머리가 없으면 창이 비어 모두 실패한다.
FLAT="$(tr '\n' ' ' <<< "$BODY" | tr -s ' ')"
sent() { grep -oE -- "$1" <<< "$FLAT" | head -1; }
DEG="$(sent '재시도할지 중단할지 묻는다\. [^.]*\.')"
assert_contains "$DEG" '재시도할지 중단할지 묻는다' "degraded adversarial -> NEEDS_RESOLUTION (enforcement body, not 종료 summary)"
assert_contains "$DEG" '질문에서 이번 라운드 adversarial 판정 실패' "degraded adversarial: 질문에서 이번 라운드의 판정 실패를 알린다"
assert_contains "$DEG" '(`degraded_reason`)를 알려' "degraded adversarial: 실패의 사유를 알린다"
assert_file_grep "$S" '`unadjudicated > 0` → 반박자가 판정하지 못한 지적의 수를 알린다' "판정 못 한 지적의 수를 알린다"

# 라운드마다 부르는 수는 E3 의 질문이 알린다 — 비평자 기본 1명이면 3이다.
assert_contains "$E3" '(1명이면 3)' "fan-out 기본 3 documented"

# ORDERING LOCK: change-signal reference BEFORE commit reference — 진입 게이트 뒤에서 각 스크립트 이름의
# 마지막 자리로 잰다(E2b 의 루프 앞 호출이 첫 자리를 채우므로) — 루프의 6b 가 7 앞이다.
sig_ln="$(body_lines | grep -nF 'artifact_change_signal.sh' | tail -1 | cut -d: -f1)"
com_ln="$(body_lines | grep -nF 'artifact_commit.sh' | tail -1 | cut -d: -f1)"
if [ -n "$sig_ln" ] && [ -n "$com_ln" ] && [ "$sig_ln" -lt "$com_ln" ]; then
  ok "change signal captured BEFORE commit"
else
  no "change signal must appear before commit (sig=$sig_ln com=$com_ln)"
fi
# ...and the SKILL states the signal is pre-commit
assert_grep "$BODY" '커밋 전|커밋-전|pre-commit|BEFORE.*commit|before the commit' "SKILL states signal is pre-commit"

# ORDERING LOCK: path-auth (E2c) must run BEFORE the reviewers read the artifact — 아니면 project_dir 밖을 가리키는
# tracked symlink 를 critic/codex 가 먼저 읽는다(수렴 라운드는 step 6 을 건너뛴다). 본문에서 artifact_path_auth.py 의
# 첫 자리가 첫 artifact-critic dispatch 앞이다(step-6 TOCTOU 재확인은 세지 않는 자리).
auth_ln="$(body_lines | grep -nF 'artifact_path_auth.py' | head -1 | cut -d: -f1)"
critic_ln="$(body_lines | grep -nF 'quality-gates:artifact-critic' | head -1 | cut -d: -f1)"
if [ -n "$auth_ln" ] && [ -n "$critic_ln" ] && [ "$auth_ln" -lt "$critic_ln" ]; then
  ok "path-auth (E2c) precedes reviewer reads (symlink-exfil lock)"
else
  no "path-auth must precede critic dispatch (auth=$auth_ln critic=$critic_ln)"
fi

# ALL THREE reviewer dispatches thread the E2c-frozen canonical, NEVER raw `artifact_path: <path>` — critic +
# adversarial 은 `artifact_path: <artifact_path>${CANONICAL_PATH}</artifact_path>` 칸으로, codex 는
# 띄우기 펜스가 넘기는 첫 줄 <canonical> 로(커밋 · change-signal 의 <path> 는 프롬프트 칸이 아니다).
canon_n="$(grep -cF 'artifact_path: <artifact_path>${CANONICAL_PATH}</artifact_path>' "$S")"
[ "$canon_n" -ge 2 ] && ok "critic + adversarial thread artifact_path: <artifact_path>\${CANONICAL_PATH}</artifact_path> (count=$canon_n)" || no "expected >=2 artifact_path: <artifact_path>\${CANONICAL_PATH}</artifact_path> (got $canon_n)"
# 칸의 모든 모습을 뽑아 인가한 값 하나뿐인지 본다 — 금지 글자 하나만 보면 다르게 적은 raw 경로가 통과한다.
raw_paths() {
  grep -oE '<artifact_path>[^<]*' "$1" | grep -vxF '<artifact_path>${CANONICAL_PATH}'
  grep -oE 'artifact_path:.{0,16}' "$1" | grep -vxF 'artifact_path: <artifact_path>'
}
for f in "$S" "$RS"; do
  assert_file_absent "$f" 'artifact_path: <path>' "no reviewer dispatch threads raw artifact_path: <path>: ${f##*/}"
  assert_eq "$(raw_paths "$f")" "" "리뷰어의 경로 칸은 인가한 canonical 뿐이다: ${f##*/}"
done
assert_eq "$(grep -A1 -F 'artifact_round.sh" codex-start' "$S" | tail -n 1)" '<canonical>' "codex 의 첫 글은 <canonical> 로 적는다, not raw <path>"
# step-6 edit must re-verify the canonical is UNCHANGED vs E2c (swap detection), not
# blindly re-resolve; body-unique phrase from the step-6 mismatch-reject guidance.
assert_contains "$(cat "$S")" 'canonical mismatch' "step-6 rejects on canonical mismatch (TOCTOU swap detection)"

# final summary contract
assert_file_grep "$S" '라운드.*히스토리|round.*history|커밋 SHA|commit SHA' "final summary: rounds + commit SHAs"

# 자동 압축 뒤에는 앞 20,000자쯤만 다시 붙는다 — 그때 있어야 하는 절은 끝까지 그 안에 든다. 전체 크기는 보지 않는다.
# 모델에게 실리는 글로 잰다: frontmatter 를 빼고, 플러그인 경로를 100자로, 사전 검사 줄을 감시줄로 채운다.
ks_lines="$(grep -n '^## kill switch$' "$S" | cut -d: -f1)"
gate_line="$(grep -n '^## 진입 게이트' "$S" | head -1 | cut -d: -f1)"
ENDS="$(python3 -I -c '
import io, re, sys
P = "/" + "p" * 99
text = re.sub(r"\A---\n.*?\n---\n", "", io.open(sys.argv[1], encoding="utf-8").read(), flags=re.S)
text = text.replace("${CLAUDE_PLUGIN_ROOT}", P).replace("${CLAUDE_SKILL_DIR}", P)
text, pre = re.subn(r"(?m)^!`.*entry_preflight\.py.*`$", "[devbrew-entry] ok plugin=quality-gates skill=artifact-critique root=" + P, text)
heads, fence, at = [], False, 0
for line in text.splitlines(True):
    if line.startswith("```"):
        fence = not fence
    elif not fence and line.startswith("## "):
        heads.append((line.strip(), at))
    at += len(line)
names = [h for h, _ in heads]
for i, h in enumerate(names):
    if pre == 1 and names.count(h) == 1:
        print("%d\t%s" % (heads[i + 1][1] if i + 1 < len(heads) else at, h))
' "$S")"
end_of() { awk -F'\t' -v h="$1" '$2==h{print $1; f=1} END{if (!f) print 0}' <<< "$ENDS"; }   # 없거나 둘이면 0
for h in '## 압축된 뒤에 할 일' '## 안전 규칙과 단계 요약' '## kill switch'; do
  [ "$(end_of "$h")" -gt 0 ] && [ "$(end_of "$h")" -le 20000 ]; assert_eq "$?" 0 "앞 20,000자 안: $h"
done
if [ -n "$ks_lines" ] && [ -n "$gate_line" ] && [ "$ks_lines" -lt "$gate_line" ]; then
  ok "kill switch 목록 절이 진입 게이트보다 앞이다"
else
  no "kill switch 목록 절(L${ks_lines:-?})이 진입 게이트(L${gate_line:-?})보다 앞이 아니다"
fi
assert_contains "$(sed -n "${ks_lines:-1},\$p" "$S" | sed -n '1,/^## [^k]/p')" 'DEVBREW_QUALITY_GATES_DISABLE_CODEX=1' "kill switch 목록 절에 codex 스위치 줄이 그대로 있다(양의 짝)"

# 앞 글 — 압축된 뒤에는 이것만 남을 수 있다.
COMPACT="$(section '## 압축된 뒤에 할 일')"
for w in '추측하지 않' '다시 띄우지 않' 'E2c' '0 단계' 'critic-<i>-t<T>-r<R>.yaml' 'critique(round'; do
  assert_contains "$COMPACT" "$w" "압축된 뒤에 할 일: $w"
done
assert_grep "$COMPACT" '압축됐거나[^.]*이 절대로 잇는다' "압축된 뒤에 할 일: 압축된 뒤에만 잇는다"
assert_grep "$COMPACT" '그 비평 뒤에 새로 비평을 청했거나[^.]*그 비평이[^.]*취소[^.]*E1 부터' "압축된 뒤에 할 일: 그 비평 뒤의 새 비평이나 그 비평이 취소된 것은 E1 부터"
assert_grep "$COMPACT" '압축된 적이 없[^.]*시작한 비평이 없[^.]*E1 부터' "압축된 뒤에 할 일: 압축된 적이 없거나 시작한 비평이 없으면 E1 부터"
# 처음부터 하라는 문장은 저마다 자기 경우를 댄다 — 「그 밖」 처럼 나머지를 다 덮으면 도중에 압축된 비평까지 처음부터 돈다.
E1_SENTENCES="$(awk '{gsub(/\. /, ".\n")} 1' <<< "$COMPACT" | grep 'E1 부터')"
assert_eq "$(grep -E '그 밖|나머지' <<< "$E1_SENTENCES"; grep -vE '청했거나|끝났거나|적이 없|비평이 없' <<< "$E1_SENTENCES")" "" "압축된 뒤에 할 일: E1 부터 하라는 문장이 도는 비평을 덮지 않는다"
assert_grep "$COMPACT" '「그 비평」[^.]*가장 최근에 시작한' "압축된 뒤에 할 일: 이을지는 가장 최근 비평으로 정한다"
row() { grep -E -- "^\| *$2" <<< "$1"; }   # row <절> <첫 칸의 머리(ERE)>
assert_grep "$(row "$COMPACT" '대상에 남은, 커밋하지 않은 변경')" '「지적만 받기」[^.]*그대로 두고' "커밋하지 않은 변경: 지적만 받기는 멈추지 않는다"
DONE_ROW="$(row "$COMPACT" '`canonical`[^|]*이미 끝났다')"
assert_contains "$DONE_ROW" '「변경 신호」' "canonical: 고침이 끝난 것은 커밋으로도 확인한다"
assert_contains "$DONE_ROW" '(9)' "canonical: 상한 질문을 건너뛰지 않는다"
assert_contains "$(row "$COMPACT" '`canonical`[^|]*끝나지 않았다')" '`artifact_round.sh restart' "canonical: 다시 돌기 전에 이번 라운드의 앞 답을 비운다"
assert_contains "$(row "$COMPACT" '비평자 · 반박자의 답')" '비었으면' "비평자 · 반박자의 답: 비운 파일은 답이 아니다"
assert_contains "$(row "$COMPACT" '띄워 둔 codex')" '`FAILED not_started` 일 때만' "띄워 둔 codex: 띄우지 않은 것이 확인될 때만 띄운다"
SAFE="$(section '## 안전 규칙과 단계 요약')"
assert_contains "$(row "$SAFE" '6 ')" '판정하지 못한 지적' "단계 요약 6: 판정하지 못한 지적은 고치지 않는다"
assert_contains "$(row "$SAFE" '7 ')" '`error:`' "단계 요약 7: 커밋 오류는 다음 단계로 가지 않는다"
assert_eq "$(awk '/^\| *규칙 *\|/{f=1; next} f&&/^\|-/{next} f&&/^\|/{n++; next} f{exit} END{print n+0}' <<< "$SAFE")" 9 "안전 규칙은 아홉 줄이다"
for w in artifact_path_auth.py artifact_change_signal.sh artifact_commit.sh artifact_stagnation.py; do
  assert_contains "$SAFE" "$w" "단계 요약: $w"
done

# 여러 대상 · 「지적만 받기」 읽기 전용 모드 · 상한에서 사용자가 엶 · 비평자 수.
# 모든 문구는 본문에만 있다(제목 · frontmatter 는 영어거나 이 문구를 담지 않는다).
assert_grep "$BODY" '지적만 받기' "읽기 전용 모드"
assert_file_grep "$S" '편집 · 커밋을 하지 않는다' "지적만 받기는 커밋하지 않는다"
assert_file_grep "$S" '대상이 여럿' "여러 대상"
assert_file_grep "$S" '비평자 <k>명\(기본 1명\)' "라운드마다 기본값과 쓴 수를 공시"
assert_file_grep "$S" '라운드마다 비평자를 몇 명' "사용자가 그 자리에서 비평자 수를 정한다"
assert_file_grep "$S" '한 번 더 돌기' "라운드 상한에서 사용자가 연다"
# 위 단언들은 낱말 하나라 다른 문장이 대신 채울 수 있다 — 장치마다 그 자리의 문장을 함께 잰다.
assert_contains "$(cat "$S")" '인자에 `--findings-only` 가 있거나' "E1: --findings-only 인자가 모드를 정한다"
assert_contains "$(cat "$S")" '「지적만 받기」는 E2 의 `project_dir:` 만 쓰고 `branch_ok` · E2b 를 요구하지 않는다(커밋하지 않는다) — 곧장 E2c 로 간다.' "지적만 받기는 브랜치 · clean 전제 대신 경로 인가(E2c)로 간다"
# 지적만 받기 · 대상 여럿이 연 보안 불변식을 문장째 잰다.
# 지적만 받기로 가는 문장은 모두 E2c(경로 인가)로 간다 — E3 등 다른 단계로 가면 인가 없이 바깥 파일이 codex 에 간다.
# 단위는 줄이 아니라 문단(빈 줄로 나뉨)이다 — 「지적만 받기」와 「… 로 간다」가 줄바꿈으로 갈라져도 잡힌다.
fo_routes() {   # fo_routes <파일> — 「<수> <서로 다른 자리…>」
  PYTHONDONTWRITEBYTECODE=1 python3 -I -c '
import io, re, sys
paras = io.open(sys.argv[1], encoding="utf-8").read().split("\n\n")
hits = [m for p in paras if "지적만 받기" in p for m in re.findall(r"(E[0-9][a-z]?|루프) ?(?:로|부터) [^.]{0,10}간다", p.replace("\n", " "))]
print(len(hits), " ".join(sorted(set(hits))))
' "$1"
}
assert_eq "$(fo_routes "$RS")" "0 " "라운드 스크립트에 지적만 받기의 길 안내가 없다(음성)"
fo_routes="$(fo_routes "$S")"
assert_eq "${fo_routes#* }" "E2c" "지적만 받기 문단의 「… 로 간다」는 모두 E2c 다(음성)"
[ "${fo_routes%% *}" -ge 3 ] 2>/dev/null && ok "지적만 받기 문단의 길 안내가 셋 이상 잡힌다(창이 비지 않았다, n=${fo_routes%% *})" \
  || no "지적만 받기 문단의 길 안내 수가 셋 미만(${fo_routes%% *})"
assert_contains "$(cat "$S")" '지적만 받는다. 모드를 바꾸고 E2c 로 간다) /' "멈출 때의 선택: 지적만 받기로 진행은 E2c 로 간다(양성 짝)"
assert_contains "$(cat "$S")" '「고치며 돌기」에서 `branch_ok: false`면 아래 사실을 알리고 멈춘 이유로 모은다' "고치며 돌기는 branch_ok: false 를 멈춘 이유로 모은다"
assert_contains "$(cat "$S")" '「고치며 돌기」에서만, 대상마다:' "E2b 는 고치며 돌기에서 대상마다 돈다"
assert_grep "$FLAT" '산출물을 \*\*읽기 전에\*\* 대상 경로를 인가하고[^.]*\. 두 모드 모두, 대상마다:' "E2c 경로 인가는 읽기 전에, 두 모드 모두 대상마다 돈다"
assert_contains "$(cat "$S")" '고르면 E2 의 `branch_ok` 검사와 E2b 를 다시 돈다 — `project_dir` 는 E2 에서 얼린 값 그대로' "고치며 돌기로 바꾸면 브랜치 · clean 검사를 다시 돈다(project_dir 는 그대로)"
assert_contains "$(cat "$S")" '`auth: reject` → **종료**. `<path>` 를 거부했다는 것을 `reason:` 에 맞는 까닭과 함께 알린다' "E2c 거부는 실행을 끝낸다"
# 여러 대상: 질문 하나 · 실행 전체 전환 · 그 대상만 빼기 · canonical 로 중복 합치기.
assert_contains "$(cat "$S")" '여럿이어도 질문은 하나이고' "멈춘 대상이 여럿이어도 질문은 하나"
assert_grep "$(cat "$S")" '지적만 받기로 진행\*\*\(실행 전체를 [^)]*바꾼다 —' "지적만 받기로 진행은 실행 전체를 바꾼다고 말한다"
assert_contains "$(cat "$S")" '**그 대상만 빼고 진행**' "그 대상만 빼고 진행 선택지"
assert_contains "$(cat "$S")" '**멈추기**' "멈출 때의 선택: 「멈추기」 선택지"
assert_not_contains "$(cat "$S")" '안내 줄대로 고친 뒤 다시 부른다' "멈출 때의 선택: 「멈추기」 설명이 질문 밖 알림을 가리키지 않는다"
SAME="$(sent '어느 두 경로가 같은 파일이[^.]*\.')"
assert_contains "$SAME" '한 번만 비평한다' "같은 canonical 대상은 한 번만 비평하고 알린다"
assert_contains "$SAME" '어느 쪽이 먼저 적은 것인지' "같은 canonical 대상: 어느 쪽이 먼저 적은 것인지 알린다"
assert_contains "$SAME" '(`canonical`)와 함께 알리고' "같은 canonical 대상: 실제 경로와 함께 알린다"
# artifact_path_auth.py 는 경로 어디에든 링크가 있으면 늘 거절한다(reason: symlink_target) — 링크와 원본을 합친다는
# 약속은 지킬 수 없고, 링크 거절을 「project_dir 밖」 으로 안내하면 틀린 안내다.
assert_not_contains "$(cat "$S")" 'symlink 와 그 대상' "E2c: 링크와 그 대상을 하나로 합친다고 말하지 않는다"
assert_not_contains "$(cat "$S")" 'symlink 와 그것이 가리키는 파일을' "E1: 링크와 원본을 함께 적으면 합친다고 말하지 않는다"
assert_contains "$(cat "$S")" '`reason: symlink_target` 이면 링크(symlink)라 비평하지 않는다는 것' "E2c: 링크 거절은 링크라고 안내한다"
assert_contains "$(cat "$S")" '`reason: escapes_project_dir` 이면 project_dir 밖을 가리킨다는 것' "E2c: project_dir 밖 거절은 그 사유로 안내한다(양성 짝)"
assert_contains "$E3" '대상 파일만이 아니라 레포 전체의 복사본에서 일한다. 레포의 모든 파일을 커밋하지 않은 것까지 읽을 수 있고' "E3 첫째 질문이 codex 가 레포 전체를 읽을 수 있다고 알린다"
assert_contains "$E3" '`~/.ssh` · codex 로그인 파일 · git 이 무시하는 `.env` · `.env.*` 는 읽지 못하게 막는다' "E3 첫째 질문이 막는 비밀 파일을 알린다"
assert_grep "$(cat "$S")" '부르는 수는 비평자 수 \+ 2\([^)]*\), codex 를 못 쓰면 \+ 1' "비평자 수 질문이 라운드당 부르는 총수를 알린다"
# 지적만 받기 보고가 판정 못 한 지적을 숨기지 않는다.
assert_grep "$(tr '\n' ' ' < "$S")" '함께 알리는 것은 모드마다 다르다: [^.]*\. +- 「지적만 받기」: 그 지적은 고친 것도 버린 것도 아니라는 것' "판정 못 한 지적 알림이 지적만 받기에서는 편집 제외라고 말하지 않는다"
assert_grep "$(tr '\n' ' ' < "$S")" '함께 알리는 것은 모드마다 다르다: +- 「고치며 돌기」: 그 지적은 이번 라운드 편집에서 제외한다는 것\(fail-closed\)' "고치며 돌기의 판정 못 한 지적 알림(양성 짝)"
UNJ="$(sent '보고에서 판정 못 한 지적[^.]*\.')"
assert_contains "$UNJ" '지적의 수를 알리고' "4b 가 판정 못 한 지적의 수를 알린다"
assert_contains "$UNJ" '`unadjudicated_items` 를 하나씩' "4b 가 판정 못 한 지적을 하나씩 보인다"
assert_contains "$UNJ" '판정하지 못한 지적이라는 것과 함께' "4b 가 판정하지 못한 지적이라고 밝힌다"
assert_contains "$UNJ" '`summary` 로 보인다' "4b 가 판정 못 한 지적을 요약으로 보인다"
CLN="$(sent '판정 못 한 지적이 있으면[^.]*\.')"
assert_contains "$CLN" '그 수를 함께 알리고' "판정 못 한 지적이 있으면 보고가 그 수를 알린다"
assert_contains "$CLN" '「남은 지적 없음」 · 「이상 없음」' "판정 못 한 지적이 있으면 문제없다는 말로 보고하지 않는다"
assert_contains "$CLN" '깨끗하게 읽히게 쓰지 않는다' "판정 못 한 지적이 있으면 보고가 깨끗하게 읽히지 않는다"
assert_contains "$(cat "$S")" '- **판정 못 한 지적**(`unadjudicated > 0` 일 때, 모드 무관)' "종료 요약에 판정 못 한 지적 항목"
lab_n="$(grep -c '판정하지 못한 지적이라는 것과 함께' "$S")"
[ "$lab_n" -ge 2 ] && ok "판정하지 못한 지적이라고 밝히라는 글이 4b 와 요약 양쪽에 있다(count=$lab_n)" || no "판정하지 못한 지적이라고 밝히라는 글이 $lab_n 줄 < 2"
assert_contains "$(cat "$S")" '**지적만 받기로 진행**' "고치며 돌기가 E2 · E2b 에서 멈추면 지적만 받기로 넘어가는 선택지"
assert_contains "$(cat "$S")" '**지적만 받기로 바꾸기**' "E3 에서 모드를 바꾸는 선택지"
assert_contains "$(cat "$S")" '「1명」 · 「2명」 · 「3명」' "E3 비평자 수 선택지(차례 1 · 2 · 3명)"
assert_contains "$(cat "$S")" '대상이 여럿이면 대상마다 이 루프를 차례로 돈다' "대상마다 라운드 · 커밋 · 상한"
assert_contains "$(cat "$S")" '--critics "<비평자 수>" [--codex]' "2.5 가 비평자 k 명의 지적을 모두 합친다"
assert_contains "$(cat "$S")" '`<비평자 수>` 는 `<k>` 이고' "2.5 의 비평자 수는 E3 에서 정한 k 다"
assert_contains "$BODY" 'critic-<i>-t<T>-r<R>.yaml' "1: 비평자마다 자기 파일"
assert_contains "$(cat "$S")" '5~9 와 편집 · 커밋을 하지 않는다(종료 사유 `findings_only`)' "지적만 받기는 4 뒤에 보고하고 끝낸다"
assert_contains "$(cat "$S")" '`추가 라운드 승인: <label | typed> · <원문>`' "상한에서 연 승인의 기록 줄(출처 label | typed)"
assert_contains "$(cat "$S")" 'converged / max_rounds(N) / stagnant(reason) / findings_only /' "종료 사유 목록에 findings_only"
# 순서 락 — 공시 줄은 비평자 dispatch 앞(크게 쓰기 전에 규모를 알린다), 지적만 받기의 멈춤은 4(synth) 뒤 · 5 앞.
ann_ln="$(body_lines | grep -nF '비평자 <k>명(기본 1명)' | head -1 | cut -d: -f1)"
cdisp_ln="$(body_lines | grep -nF 'subagent_type: "quality-gates:artifact-critic"' | head -1 | cut -d: -f1)"
if [ -n "$ann_ln" ] && [ -n "$cdisp_ln" ] && [ "$ann_ln" -lt "$cdisp_ln" ]; then
  ok "라운드 공시 줄이 비평자 dispatch 보다 앞이다"
else
  no "라운드 공시 줄(L${ann_ln:-?})이 비평자 dispatch(L${cdisp_ln:-?})보다 앞이 아니다"
fi
synth_ln="$(body_lines | grep -nF -- 'artifact_round.sh" synth' | head -1 | cut -d: -f1)"
fo_ln="$(body_lines | grep -nF '5~9 와 편집 · 커밋을 하지 않는다' | head -1 | cut -d: -f1)"
conv_ln="$(body_lines | grep -nF '**5. 수렴 체크**' | head -1 | cut -d: -f1)"
if [ -n "$synth_ln" ] && [ -n "$fo_ln" ] && [ -n "$conv_ln" ] && [ "$synth_ln" -lt "$fo_ln" ] && [ "$fo_ln" -lt "$conv_ln" ]; then
  ok "지적만 받기의 멈춤이 4(synth) 뒤 · 5(수렴) 앞이다"
else
  no "지적만 받기 멈춤 위치(synth=L${synth_ln:-?} fo=L${fo_ln:-?} conv=L${conv_ln:-?})"
fi
# 상한 게이트는 9(다음 라운드) 자리에 있다 — 한 번 더 돌기가 루프 밖(종료 요약 등)에만 있으면 RED.
nine_ln="$(body_lines | grep -nF '**9. ' | head -1 | cut -d: -f1)"
more_ln="$(body_lines | grep -nF '**한 번 더 돌기**' | head -1 | cut -d: -f1)"
end_ln="$(body_lines | grep -nF '## 종료 & 최종 요약' | head -1 | cut -d: -f1)"
if [ -n "$nine_ln" ] && [ -n "$more_ln" ] && [ -n "$end_ln" ] && [ "$nine_ln" -lt "$more_ln" ] && [ "$more_ln" -lt "$end_ln" ]; then
  ok "상한 게이트(한 번 더 돌기)가 9 와 종료 요약 사이에 있다"
else
  no "상한 게이트 위치(9=L${nine_ln:-?} more=L${more_ln:-?} end=L${end_ln:-?})"
fi

# 루프의 한 단계만 자른다 — step <이 단계> <다음 단계>.
step() { awk -v a="**$1 " -v b="**$2 " 'index($0,b)==1{f=0} index($0,a)==1{f=1} f' "$S"; }

# 수렴은 판정 못 한 지적이 0 일 때만이다 — 합성 스크립트의 조건과 같다.
assert_contains "$(step 5. 6.)" '`unadjudicated` == 0' "5: 수렴 조건에 판정 못 한 지적이 0"

# 첫 대상을 열지 못한 것 · 경로 거절 · 편집 직전의 거절과 경로 바뀜 · 커밋 오류는 남은 대상까지 끝낸다.
# 앞 비평의 열림 표시가 남아 있으면 스크립트는 뒤 대상을 열어 줄 수 있다 — 0 에서 부르지 않는 것이 막는다.
OPEN_FAIL="$(row "$(step 0. 라운드)" 'rc ≠ 0')"
assert_grep "$OPEN_FAIL" '첫 대상이면[^.]*실행 전체를 끝낸다' "0: 첫 대상을 열지 못하면 실행 전체를 끝낸다"
assert_grep "$OPEN_FAIL" '뒤 대상이면[^.]*다음 대상으로 간다' "0: 뒤 대상을 열지 못하면 그 대상만 멈춘다"
assert_grep "$(row "$SAFE" '0 ')" '첫 대상[^.]*실행 전체를 끝낸다' "단계 요약 0: 첫 대상을 열지 못하면 실행 전체를 끝낸다"
E2C="$(awk '/^### E2c — /{f=1} /^### E3 — /{f=0} f' "$S")"
assert_contains "$E2C" '실행 전체를 끝낸다' "E2c: 경로 거절은 실행 전체를 끝낸다"
assert_eq "$(step 6. 6b. | grep -o '실행 전체를 끝' | wc -l | tr -d ' ')" 2 "6: 거절과 경로 바뀜 둘 다 실행 전체를 끝낸다"
assert_contains "$(step 7. 8.)" '실행 전체를 끝낸다' "7: 커밋 오류는 실행 전체를 끝낸다"

# codex 의 목록 — 실패와 「원문은 있는데 목록을 읽을 수 없다」 를 가른다.
LIST="$(step 2. 2.5 | grep -A3 '`findings` 가 목록이 아니다')"
assert_contains "$(step 2. 2.5)" '원문이 있어도' "2: codex_failed: true 는 원문이 있어도 실패다"
assert_contains "$LIST" '`codex-wait`' "2: 읽을 수 없는 목록은 codex-wait 로 원문을 찾는다"
assert_contains "$LIST" '다시 옮긴다' "2: 읽을 수 없는 목록은 원문에서 다시 옮긴다"
assert_contains "$LIST" '4 의 판정 실패 질문' "2: 다시 옮기지 못하면 묻는다"
assert_grep "$(step 2. 2.5 | tr '\n' ' ' | tr -s ' ')" '여기와 4 가 `codex-review\.md`[^.]*「실패」[^.]*「재비판에 넘긴 뒤에는[^.]*앞선다' "2: 원문이 있는 깨진 목록은 이 본문이 codex-review.md 보다 앞선다"
assert_grep "$(step 2. 2.5 | tr '\n' ' ' | tr -s ' ')" '`FAILED` 여도[^.]*앞서 나온 `DONE`[^.]*원문이 있으면 거기서 옮긴다' "2: codex-wait 가 실패해도 이번 라운드의 앞선 원문이 있으면 거기서 옮긴다"
assert_contains "$(step 2.5 3.)" '묻지 않고 빼지 않는다' "2.5: 읽을 수 없는 목록을 묻지 않고 빼지 않는다"

# 펜스 줄까지 저장한 비평자 파일은 합성 스크립트가 잃은 것으로 센다.
assert_contains "$(step 1. 2.)" '펜스 줄' "1: 비평자의 답은 펜스 줄 없이 저장한다"

# 판정 실패 뒤의 재시도 — 어디서 다시 시작하나.
RETRY="$(step 4. 4b. | sed -n '/묻기 전에/,$p' | tr '\n' ' ' | tr -s ' ')"
assert_contains "$RETRY" '`sources_failed`' "4 재시도: 병합 원본의 sources_failed 를 본다"
assert_contains "$RETRY" '`degraded_reason` 만으로 정하지 않는다' "4 재시도: degraded_reason 만으로 정하지 않는다"
assert_grep "$RETRY" '`sources_failed` 가 0 보다 큰데[^.]*비평자 파일이 깨진 것' "4 재시도: codex 쪽이 멀쩡한데 잃은 것이 있으면 비평자 파일이 깨진 것이다"
assert_grep "$RETRY" 'codex 의 `<목록>` 인데 `meta:` 의 `codex_failed` 가 불리언 `false` 가 아니다' "4 재시도: codex 의 목록도 meta 가 틀리면 깨진 것이다"
assert_grep "$RETRY" '비평자 파일이 깨졌으면[^.]*질문에서 그 파일을 알린다' "4 질문: 깨진 비평자 파일을 알린다"
assert_grep "$RETRY" '가릴 수 없으면[^.]*모두' "4 재시도: 어느 비평자인지 가릴 수 없으면 모두 다시 부른다"
assert_grep "$RETRY" '비평자 파일이 있으면[^.]*그 비평자만' "4 재시도: 깨진 비평자부터 다시 부른다"
assert_grep "$RETRY" '반박자만 실패[^.]*2\.5 부터' "4 재시도: 반박자만 실패했으면 병합부터"
assert_grep "$RETRY" 'codex 는 다시 띄우지 않' "4 재시도: 도는 codex 를 다시 띄우지 않는다"
assert_grep "$RETRY" '옮기지 못했으면[^.]*\*\*codex 없이 이어 가기\*\*' "4 질문: codex 없이 이어 가기는 다시 옮기지 못했을 때 더한다"
assert_contains "$RETRY" '다른 경우에는 이 갈래를 내지 않는다' "4 질문: codex 없이 이어 가기는 그때만"

# 끝 표시 — 쓰는 부름과 쓰는 때는 「종료 & 최종 요약」 절에 있다.
END="$(awk '/^## 종료 & 최종 요약$/{f=1; print; next} f&&/^## /{exit} f' "$S")"
assert_eq "$(grep -c -F -- 'artifact_round.sh" finish' <<< "$END")" 1 "종료 절에 끝 표시 부름이 하나"
assert_contains "$END" '연 뒤에만' "끝 표시는 이번 실행이 세션 폴더를 연 뒤에만 쓴다"
WHY="$(grep -F -- '- **종료 사유**' <<< "$END")"
for w in '경로 거절' '편집 직전' '커밋 오류' '멈춤 줄을 그대로'; do
  assert_contains "$WHY" "$w" "종료 사유: $w"
done
assert_grep "$END" '^- \*\*시작하지 않은 대상\*\*\(0 · ' "보고: 실행 전체가 끝나 시작하지 못한 대상도 싣는다 — 0 에서 끝난 것도"
assert_contains "$END" 'codex 의 지적을 읽지 못한 라운드' "보고: codex 없이 이어 간 라운드를 밝힌다"

finish

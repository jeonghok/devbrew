#!/usr/bin/env bash
# README 동기 — spec-distill README 의 살아 있는 줄이 지금 표면과 어긋나지 않는가.
# · 끄기 변수 공시: README 가 끄기 변수 이름 둘(WEB · CODEX)을 댄다.
# · Principles Instantiated 절이 있다.
# · 죽은 술어의 부재와 양의 짝: 옛 stagnation 카운터 · 지워진 brief agent 이름.
# · 파일 실재: 살아 있는 줄이 대는 .py · .sh 파일이 리포에 있다(추출기 양성 대조 · 지금 소비자 짝).
# · agent 목록(Subagent spray): 목록의 이름 · 적힌 수 · agents/ 파일 수가 같다.
# Run: bash plugins/spec-distill/tests/test_readme_sync.sh
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
README="$REPO_ROOT/plugins/spec-distill/README.md"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

for kw in 'DEVBREW_SPEC_DISTILL_DISABLE_WEB' 'DEVBREW_SPEC_DISTILL_DISABLE_CODEX'; do
  grep -q "$kw" "$README" \
    && ok "README-sync: mentions $kw" || no "README-sync: missing $kw"
done

# Principles Instantiated 절 — 아래 brief 자리 양의 짝이 이 창을 읽는다(빈 창이면 그 짝이 공허하다).
pi_block="$(awk '/^## Principles Instantiated/{f=1;print;next} /^## /{f=0} f' "$README")"
[[ -n "$pi_block" ]] && ok "Principles Instantiated 절을 읽었다" || no "Principles Instantiated 절이 없다 — 아래 brief 자리 짝이 공허하다"

# ── 삭제된 술어의 부재 + 그 양성 짝 ────────────────────
# 위 스윕들은 전부 「이 키워드가 **있는가**」만 묻는다. 그래서 문서 리뷰 엔진 전환이
# 옛 stagnation 술어의 생산자와 소비자를 design doc 자리에서 통째로 걷어낸 뒤에도, 그
# 술어를 현재형으로 서술하는 README 줄이 그대로 살아남아 이 스위트를 통과했다 —
# 이 파일에 부재를 묻는 단언이 하나도 없었기 때문이다. 제거된 구성물이 표면에 남으면
# 그것은 오탈자가 아니라 **거짓 인용**이고, 다음 세션이 그 줄을 근거로 삼는다.
#
# **부재 단언에는 짝이 필요하다.** 「옛 이름이 없다」만 걸면 그 줄을 통째로 지워도
# 통과한다(부재는 대상을 삭제하면 언제나 참이다) — 모양만 있고 이빨은 없는 락이 된다.
# 그래서 같은 자리에서 「**지금** 술어를 이름으로 대는가」를 함께 잰다. 둘이 한 쌍이고,
# 한쪽만으로는 어느 방향도 못 잡는다:
#   · 옛 이름을 되살리면 → 부재 단언이 RED
#   · 지금 술어의 서술을 지우면 → 양성 짝이 RED
# 부재는 README **전체**에서 잰다(어느 절로 옮겨도 거짓 인용은 거짓 인용이다). 양성
# 짝은 그 술어가 사는 절로 좁힌다 — file-wide 면 다른 절의 우연한 언급이 만족시킨다.
absorb_block="$(awk '/^### 지키는 규칙/{f=1;print;next} f && /^#/{f=0} f' "$README")"
if [[ -z "$absorb_block" ]]; then
  no "stagnation: '지키는 규칙' 절을 못 찾았다 — 구조 앵커 파손(조용한 통과 금지)"
else
  ok "stagnation: '지키는 규칙' 절 추출 ($(printf '%s\n' "$absorb_block" | wc -l | tr -d ' ')줄)"
  ABSORB_TMP="$(mktemp "${TMPDIR:-/tmp}/readme-absorb.XXXXXX")"
  printf '%s\n' "$absorb_block" > "$ABSORB_TMP"
  # 부재 — 엔진이 대체한 옛 술어의 두 카운터. 이 플러그인에는 생산자도 소비자도
  # 없다(마지막 구현이던 옛 병합 스크립트는 brief 자리 전환과 함께 지워졌다).
  if grep -qE 'raised_count|dismissed_by_user' "$README"; then
    no "stagnation/부재: 옛 stagnation 술어의 카운터 이름이 README 에 남아 있다 — 생산자도 소비자도 없는 술어를 현재형으로 서술한다(거짓 인용)"
  else
    ok "stagnation/부재: 옛 stagnation 술어의 카운터 이름이 README 에 없다"
  fi
  # 양성 짝 — 지금 술어를 실제 식별자로 댄다. 이게 없으면 위 부재 단언은 stagnation 줄을
  # 통째로 지우는 것만으로 만족된다.
  if grep -qF 'open_lineages' "$ABSORB_TMP" && grep -qF 'gate_summary' "$ABSORB_TMP"; then
    ok "stagnation/양성 짝: 지금 stagnation 술어(열린 계보 open_lineages · gate_summary)를 이름으로 댄다"
  else
    no "stagnation/양성 짝: '지키는 규칙' 절이 지금 stagnation 술어를 이름으로 대지 않는다 — 부재 단언이 대상 삭제만으로 만족된다"
  fi
  rm -f "$ABSORB_TMP"
fi

# ── brief 자리 엔진 전환(3.1.0) — 죽은 술어의 부재 + 양의 짝 ─────────────────
# 위 stagnation 쌍과 같은 병이 한 번 더 났다. 엔진 전환이 옛 brief 파이프라인의 agent 둘 · 병합
# 스크립트 · codex 러너와 그 「재dispatch 상한」을 지웠는데, README 가 흐름도 · Principles ·
# kill switch 목록에서 그것들을 현재형으로 계속 댔고(처분 회계 소비자 줄은 지워진 파일 둘을
# 소비자로 댔다) 이 스위트는 «존재»만 물어서 조용했다.
#
# 살아 있는 줄 = README 전체. 지난 버전의 기록은 CHANGELOG 몫이라 README 에는 면제가 없다.
# 한계(재지 못하는 것 — 이 셋은 GREEN 으로 통과한다): (1) 은 이름을 리포 전체 파일시스템(git 인덱스 아님, 다른 플러그인 · 미추적 파일 포함)에서 풀어 다른 플러그인에만 있는 파일을 이 플러그인의 것처럼 대도 통과하고, `.py`·`.sh` 만 보므로 지워진 `.md` 를 현재형으로 대도 통과하며, (3) 은 리터럴 셋이라 옛 규칙을 다른 말로 되살린 문장(개념 별칭)을 못 잡는다.
LIVE_TMP="$(mktemp "${TMPDIR:-/tmp}/readme-live.XXXXXX")"
cp "$README" "$LIVE_TMP"
n_live="$(wc -l < "$LIVE_TMP" | tr -d ' ')"
[ "$n_live" -ge 100 ] \
  && ok "live: README 전체 ${n_live}줄을 살아 있는 줄로 본다" \
  || no "live: README 전체 ${n_live}줄을 살아 있는 줄로 본다 — 100줄 미만이면 README 를 못 읽었거나 구조가 무너졌다"

# (1) 도출 ∀ — 살아 있는 줄이 이름으로 대는 `.py` · `.sh` 파일은 전부 리포에 실재한다.
# 지워진 파일 이름을 목록으로 금지하지 않는다 — 그러면 다음에 지워질 파일에서 이 락이 다시
# 침묵한다. 경로꼴(`a/b.py`)은 그 꼬리로 끝나는 파일이, 이름꼴(`b.py`)은 그 이름의 파일이 리포
# 어딘가에 있어야 한다. 여러 파일을 뜻하는 표기(중괄호 · 별표 · 꺾쇠 · 쉼표)는 건너뛴다.
# 출력: 없는 이름마다 `MISSING<TAB>이름`, 끝에 `COUNT<TAB>n`.
file_check() {
  python3 -c 'import os, re, sys
root, src = sys.argv[1], sys.argv[2]
text = open(src, encoding="utf-8").read()
toks = set()
for t in re.findall(r"[A-Za-z0-9_./{},*<>-]+\.(?:py|sh)(?![A-Za-z0-9_])", text):
    if any(c in t for c in "{}*<>,"):
        continue
    toks.add(t.lstrip("./"))
paths = []
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in (".git", ".claude", "node_modules")]
    for f in files:
        paths.append(os.path.relpath(os.path.join(d, f), root))
for t in sorted(toks):
    if not any(p == t or p.endswith("/" + t) for p in paths):
        print("MISSING\t" + t)
print("COUNT\t%d" % len(toks))' "$REPO_ROOT" "$1" 2>&1
}
# 양성 대조 — 추출기가 지워진 이름을 실제로 «없다»고 말하고 실재하는 이름은 통과시키는가.
# 이것이 없으면 아래 「MISSING 0」은 추출기가 아무것도 못 뽑아도 나온다.
PROBE_TMP="$(mktemp "${TMPDIR:-/tmp}/readme-probe.XXXXXX")"
printf '%s\n' '소비자는 `scripts/merge_review.py` 와 `plugins/spec-distill/scripts/check_brief.py`로 간다.' > "$PROBE_TMP"
probe_out="$(file_check "$PROBE_TMP")"
{ grep -qx "$(printf 'MISSING\tscripts/merge_review.py')" <<<"$probe_out" \
    && ! grep -qF 'check_brief.py' <<<"$(grep '^MISSING' <<<"$probe_out")" \
    && grep -qx "$(printf 'COUNT\t2')" <<<"$probe_out"; } \
  && ok "파일 실재(양성 대조): 추출기가 지워진 이름을 없다고 하고, 한국어 조사가 붙은 실재 이름은 통과시킨다" \
  || no "파일 실재(양성 대조): 추출기가 고장났다 — 아래 판정은 증거가 아니다 (출력: $(tr '\n' ' ' <<<"$probe_out"))"
rm -f "$PROBE_TMP"
live_out="$(file_check "$LIVE_TMP")"
live_count="$(grep '^COUNT' <<<"$live_out" | cut -f2)"
live_missing="$(grep '^MISSING' <<<"$live_out" | cut -f2 | tr '\n' ' ')"
{ [[ "$live_count" =~ ^[0-9]+$ ]] && [ "$live_count" -ge 10 ]; } \
  && ok "파일 실재(비공허): 살아 있는 줄에서 .py · .sh 이름 ${live_count}개를 뽑았다" \
  || no "파일 실재(비공허): 뽑은 이름이 '${live_count}'개 — 10개 미만이면 추출이 무너진 것이다"
[ -z "$live_missing" ] \
  && ok "파일 실재(부재): README 의 살아 있는 줄이 대는 .py · .sh 파일이 전부 리포에 있다" \
  || no "파일 실재(부재): README 가 없는 파일을 현재형으로 댄다: ${live_missing}— 지워졌거나 옮겨졌다(거짓 인용)"
# 양의 짝 — 지금 소비자를 이름으로 댄다. 처분 회계 줄을 통째로 지우면 위 부재 단언은 만족된다.
adj_line="$(grep -F '처분 회계(adjudication' "$LIVE_TMP" | head -1)"
grep -qF 'scripts/docreview_route.py' <<<"$adj_line" \
  && ok "파일 실재(양의 짝): 처분 회계 불릿이 지금 소비자 docreview_route.py 를 댄다" \
  || no "파일 실재(양의 짝): 처분 회계 불릿이 지금 소비자(scripts/docreview_route.py)를 대지 않는다 — 부재 단언이 줄 삭제만으로 만족된다"

# (2) Subagent spray 줄의 에이전트 목록 — 이름마다 agents/ 에 실재하고, 목록의 수 · 적힌 N종 · 디렉토리의
# 파일 수가 셋 다 같다. 목록에서 지운 agent 이름이 남으면(실재 단언) · 새 agent 가 목록에 없으면
# (개수 단언) RED 다. 디렉토리가 기준이라 agent 를 더하거나 지우는 PR 이 이 줄을 함께 고친다.
agents_line="$(grep -F '**Subagent spray**' "$LIVE_TMP" | head -1)"
agents_report="$(python3 -c 'import os, re, sys
d, line = sys.argv[1], sys.argv[2]
m = re.search(r"(\d+)종\(([^)]*)\)", line)
if not m:
    print("PARSE\tfail"); sys.exit(0)
names = [x.strip() for x in m.group(2).split("·") if x.strip()]
on_disk = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md"))
print("CLAIM\t%s" % m.group(1))
print("LISTED\t%d" % len(names))
print("DISK\t%d" % len(on_disk))
for n in names:
    if n not in on_disk:
        print("GONE\t" + n)
for n in on_disk:
    if n not in names:
        print("UNLISTED\t" + n)' "$REPO_ROOT/plugins/spec-distill/agents" "$agents_line" 2>&1)"
agents_claim="$(grep '^CLAIM' <<<"$agents_report" | cut -f2)"
agents_listed="$(grep '^LISTED' <<<"$agents_report" | cut -f2)"
agents_disk="$(grep '^DISK' <<<"$agents_report" | cut -f2)"
{ [[ "$agents_disk" =~ ^[0-9]+$ ]] && [ "$agents_disk" -ge 5 ] && [[ "$agents_listed" =~ ^[0-9]+$ ]]; } \
  && ok "agent 목록(양성 대조): 목록 ${agents_listed}개 · 디렉토리 ${agents_disk}개를 읽었다" \
  || no "agent 목록(양성 대조): agent 목록이나 agents/ 를 못 읽었다 — $(tr '\n' ' ' <<<"$agents_report")"
if grep -qE '^(GONE|UNLISTED)' <<<"$agents_report"; then
  no "agent 목록: 목록과 agents/ 가 어긋난다 — $(grep -E '^(GONE|UNLISTED)' <<<"$agents_report" | tr '\n' ' ')"
else
  ok "agent 목록: 목록의 이름이 전부 agents/ 에 있고, agents/ 의 파일이 전부 목록에 있다"
fi
{ [ "$agents_claim" = "$agents_listed" ] && [ "$agents_listed" = "$agents_disk" ]; } \
  && ok "agent 목록: 적힌 ${agents_claim}종 = 목록 수 = 디렉토리 수" \
  || no "agent 목록: 적힌 수 '${agents_claim}' · 목록 수 '${agents_listed}' · 디렉토리 수 '${agents_disk}' 가 다르다"

# (3) 옛 brief 파이프라인의 이름 — 살아 있는 줄에 없다. 이 둘과 그 상한은 파일이 아니라 (1) 의
# 도출에 안 걸리는 이름이다. 양의 짝: Principles 의 brief 자리 불릿이 지금 리뷰어를 한 줄에 댄다
# (file-wide 면 흐름도 · 다른 절의 우연한 언급이 만족시킨다).
if grep -qE 'brief-critic|brief-direction-reviewer|재dispatch 상한' "$LIVE_TMP"; then
  no "brief 자리/부재: 지워진 brief agent 이름이나 은퇴한 「재dispatch 상한」이 README 의 살아 있는 줄에 있다: $(grep -nE 'brief-critic|brief-direction-reviewer|재dispatch 상한' "$LIVE_TMP" | cut -c1-80 | tr '\n' ' ')"
else
  ok "brief 자리/부재: 지워진 brief agent 이름 · 은퇴한 「재dispatch 상한」이 살아 있는 줄에 없다"
fi
# 줄머리를 `- **분리 리뷰(brief 자리)` 로 묶는다 — 세 이름을 함께 대는 줄이 agent 목록 줄(`doc-critic-web·doc-recritic` 과
# `reviewing-brief`)에도 있어서, 머리 없이 재면 brief 자리 불릿을 통째로 지워도 agent 목록 줄이 짝을 만족시킨다
# (변이 M3 실측 — 헤더 만족과 같은 병).
brief_row="$(grep -E '^- \*\*분리 리뷰\(brief 자리\)' <<<"$pi_block" | grep -F 'reviewing-brief' | grep -F 'doc-critic-web' | grep -F 'doc-recritic' || true)"
[ -n "$brief_row" ] \
  && ok "brief 자리/양의 짝: Principles 의 분리 리뷰(brief 자리) 불릿 한 줄이 reviewing-brief · doc-critic-web · doc-recritic 를 함께 댄다" \
  || no "brief 자리/양의 짝: Principles 에 brief 자리의 지금 리뷰어(doc-critic-web → doc-recritic)를 대는 분리 리뷰(brief 자리) 불릿이 없다 — 부재 단언이 불릿 삭제만으로 만족된다"
rm -f "$LIVE_TMP"
finish

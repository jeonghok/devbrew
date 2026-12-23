#!/usr/bin/env bash
# Spec B T15·T18·T31·E10 — README Law 2 항목 · 끄기 스위치 서술 · 훅 무증가 · 정규화 구현 · 이빨 없는 체크.
# AC19(Law 2 항목) · AC22a(등록된 훅은 하나) · AC11(구현이 NFC) · AC22c(이빨 없는 체크 0)
# Run: bash plugins/spec-distill/tests/test_brief_review_meta.sh
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
RM="$SD/README.md"
HOOKS="$SD/hooks"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
section() { awk -v pat="$1" '$0 ~ pat {inw=1; next} inw && /^## / {exit} inw' "$2"; }

# --- T15 / AC19 : Principles Instantiated 의 Law 2 항목 ---------------------
PRIN="$(section '^## Principles Instantiated' "$RM")"
KS="$(section '^## 끄는 법' "$RM")"
grep -qF 'Law 2' <<<"$PRIN" && ok "T15: Principles Instantiated에 Law 2" || no "T15: Law 2 항목 부재"

# codex kill switch가 두 엔진 자리까지 문서화됐는가 (design-doc 경로만 적혀 있었다).
# 3.1.0 에서 brief 자리의 codex 호출이 옛 파이프라인의 세 지점에서 엔진 라운드마다 도는
# 리터럴 게이트 펜스 하나로 바뀌었다. 옛 단언(`3곳|세 곳`)은 그 전환 뒤 거짓 문장을 요구하므로,
# README 가 **지금** 대는 것 — 두 자리 · 공유 러너 · 펜스 표지 — 을 재고, 그 주장이 참인지(두
# SKILL 에 그 러너의 게이트 펜스가 정확히 하나씩 있는가)를 SKILL 에서 도출해 함께 잰다.
# 부재 짝: 옛 세 지점 서술과 지워진 러너 이름이 이 줄에 돌아오면 RED 다.
KS_CODEX="$(grep -F 'DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1' <<<"$KS" | head -1)"
{ grep -qF 'spec-review' <<<"$KS_CODEX" && grep -qF 'reviewing-brief' <<<"$KS_CODEX" \
    && grep -qF 'run_docreview_codex_reviewer.sh' <<<"$KS_CODEX" && grep -qF 'codex-gate' <<<"$KS_CODEX"; } \
  && ok "C4: codex kill switch 가 두 엔진 자리 · 공유 러너 · 게이트 펜스 표지를 댄다" \
  || no "C4: codex kill switch 서술이 두 엔진 자리(spec-review · reviewing-brief) · 공유 러너(run_docreview_codex_reviewer.sh) · codex-gate 펜스 중 하나를 대지 않는다"
if grep -qE '3곳|세 곳|세 지점|run_brief_codex_reviewer' <<<"$KS_CODEX"; then
  no "C4/부재: codex kill switch 서술이 은퇴한 brief 파이프라인의 세 호출 지점이나 지워진 러너를 현재형으로 댄다"
else
  ok "C4/부재: 은퇴한 세 호출 지점 · 지워진 러너 서술 없음"
fi
# 두 수를 센다 — 느슨한 수는 펜스 소비자(residue 둘 · ledger_wiring 의 추출기)와 같은 꼴(들여쓰기 · 주석 없음도 센다),
# 줄 수는 HTML 주석 줄 전체다. 둘 다 1 이어야 한다.
for sk in spec-review reviewing-brief; do
  n_loose="$(grep -cE 'codex-gate:begin[[:space:]]+runner=run_docreview_codex_reviewer\.sh' "$SD/skills/$sk/SKILL.md" 2>/dev/null || true)"
  n_fence="$(grep -cxF '<!-- codex-gate:begin runner=run_docreview_codex_reviewer.sh -->' "$SD/skills/$sk/SKILL.md" 2>/dev/null || true)"
  [[ "$n_loose|$n_fence" == "1|1" ]] \
    && ok "C4(사실): $sk 에 공유 러너의 codex 게이트 펜스가 정확히 하나 — README 의 「펜스 하나」가 참이다" \
    || no "C4(사실): $sk 의 공유 러너 codex 게이트 펜스가 HTML 주석 줄 '${n_fence:-없음}'개 · 느슨한 마커 '${n_loose:-없음}'개 — README 의 「펜스 하나」 주장과 어긋난다"
done

# --- T18 / AC22a : 훅 표면 무증가 — 등록된 훅은 압축 직후 알림 하나뿐이다 -----
hook_files="$(ls -1 "$HOOKS" 2>/dev/null | tr '\n' ' ')"
[[ "$hook_files" == "hooks.json session-progress-notice.py " ]] \
  && ok "T18: hooks/ 에 등록 파일과 압축 직후 알림 훅만 있다" \
  || no "T18: hooks/ 의 파일이 다르다 [$hook_files]"
hook_shape="$(python3 -c 'import json, sys
events = json.load(open(sys.argv[1], encoding="utf-8"))["hooks"]
entries = [e for listed in events.values() for e in listed]
print("events=%s matchers=%s commands=%d" % (",".join(events), ",".join(str(e.get("matcher")) for e in entries),
                                            sum(len(e["hooks"]) for e in entries)))' "$HOOKS/hooks.json" 2>/dev/null || echo unreadable)"
[[ "$hook_shape" == "events=SessionStart matchers=compact commands=1" ]] \
  && ok "T18: 등록된 훅은 SessionStart · compact 하나다" \
  || no "T18: 등록된 훅이 SessionStart · compact 하나가 아니다 ($hook_shape)"
# 훅은 plugin.json 의 "hooks" 열쇠로도 등록된다 — hooks/ 만 봐서는 그 길을 못 본다.
inline="$(python3 -c 'import json, sys
manifest = json.load(open(sys.argv[1], encoding="utf-8"))
print("%s inline=%s" % (manifest["name"], "hooks" in manifest))' "$SD/.claude-plugin/plugin.json" 2>/dev/null || echo unreadable)"
[[ "$inline" == *" inline=False" ]] \
  && ok "T18: plugin.json 에 인라인 훅이 없다" || no "T18: plugin.json 에 \"hooks\" 열쇠가 있거나 읽지 못했다 ($inline)"
[[ "$inline" == "spec-distill "* ]] \
  && ok "T18: 양의 짝 — 읽은 plugin.json 이 spec-distill 것이다" || no "T18: plugin.json 을 읽지 못했다 — 위 부재는 공허하다 ($inline)"

# --- T31 / AC11 : 구현 쪽 정규화 — check_verbatim_coverage.py 가 NFC 를 쓴다 ----
grep -qF 'unicodedata.normalize("NFC"' "$SD/scripts/check_verbatim_coverage.py" \
  && ok "T31: 구현이 NFC를 쓴다" || no "T31: 구현이 NFC가 아니다 (문서-코드 drift)"

# --- E10 : 신규 결정론 체크가 이빨 없는 의례를 도입하지 않았는가 -------------
# skills/reviewing-brief/SKILL.md:359는 이 패턴을 이름으로 지목해 "넣지 않는다"고
# 기각하는 서술이다 — 원래 assertion(단일 grep)은 그 문장 자체와 매치해 항상 FAIL하는
# 오탐이었다(문서가 안티패턴을 *기술*하는 것과 실제로 *도입*하는 것을 구분 못 함).
# 같은 줄에 부정 문맥이 있으면 서술로 보고 제외한다 — 단 "않습니다"는 제외 목록에
# 넣지 않는다: 그건 일반 한국어 부정 종결어미일 뿐 안티패턴을 "기각한다"는 표지가
# 아니다("리뷰 라운드 기록이 존재하지 않습니다"처럼 정확히 그 안티패턴을 실행하는
# 에러 메시지에도 등장해, 그렇게 두면 진짜 도입을 놓친다). 관행 자체를
# 부정하는 어구(넣지 않/도입하지 않)만 남긴다 — 검사 대상 자신이 그 어구까지 함께
# 조작하지 않는 한 통과 조건을 못 바꾼다는 뜻은 아니다(§6.3의 T-lock 계열과 같은
# 한계). 분류 정확성은 V8(사람) 몫 — 기계는 열거만 본다.
# `$SD/references` (플러그인 레벨 공유 계약) 도 스캔 루트다 — skills/ 밖이라
# 앞 판본의 두 루트로는 안 닿았다. 부재 스캔의 코퍼스는 줄어도 RED 가 되지 않는다.
#
# 루트를 문자열로 덧붙이기만 하면 이 수리는 **조용히 되돌아간다**:
# 오타나 디렉터리 개명이 생겨도 `grep -r` 은 *No such file* 을 stderr 로 내는데 그 stderr 가
# `2>/dev/null` 로 삼켜지고, 부재 단언은 좁아진 코퍼스 위에서 태연히 통과한다. 배열 원소가
# **전부 실재**하는지 먼저 확인해 그 경로를 막는다. 배열의 다른 원소(`scripts`·`skills`)에도
# 같은 보호가 붙는다 — 이 검사는 특정 디렉터리가 아니라 **열거의 정직성**을 잰다.
# shared/settings — scripts/ 에 심볼릭 링크로 실리는 해결자 묶음의 정본 자리(grep -r 은 링크를 따라가지 않는다).
E10_ROOTS=("$SD/scripts" "$SD/skills" "$SD/references" "$REPO_ROOT/shared/settings")
for _r in "${E10_ROOTS[@]}"; do
  [[ -d "$_r" ]] \
    && ok "AC22c: 스캔 루트 실재 — ${_r#"$REPO_ROOT/"}" \
    || no "AC22c: 스캔 루트 '${_r#"$REPO_ROOT/"}' 부재 — grep -r 이 그 코퍼스를 조용히 건너뛴다(stderr 는 삼켜진다)"
done
E10_HITS="$(grep -rnE '리뷰 라운드 기록이 (있는가|존재)' "${E10_ROOTS[@]}" 2>/dev/null \
  | grep -vE '넣지 않|도입하지 않')"
[[ -z "$E10_HITS" ]] \
  && ok "AC22c: 이빨 없는 기록 검사 부재(서술 언급 제외)" \
  || no "AC22c: 이빨 없는 '리뷰 라운드 기록' 검사가 도입됐다: ${E10_HITS}"
finish

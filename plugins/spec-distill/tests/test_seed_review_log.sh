#!/usr/bin/env bash
# guards: plugins/spec-distill/scripts/seed_review_log.py plugins/spec-distill/scripts/raw_source.py plugins/spec-distill/templates/interview-seed-audit-template.md shared/tests/fixtures/docreview/seed.md shared/docreview/scripts/docreview_state.py shared/docreview/scripts/docreview_route.py shared/docreview/scripts/docreview_anchor.py
#
# 옛 기록을 읽는 함수가 두 모양과 맞는가 — 절 제목은 옛 기록의 틀과, 결정 줄은 실제 엔진이 적은 줄과(엔진 왕복,
# `raw_source.decision_lines` 로 읽는다). `seed_review_log.py` 는 엔진의 결정 기록 줄 모양에 결합돼 있다 —
# 그 결합이 깨질 때 소리를 내는 곳이 여기다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/scripts/seed_review_log.py"
  echo "plugins/spec-distill/scripts/raw_source.py"
  echo "plugins/spec-distill/templates/interview-seed-audit-template.md"
  echo "shared/tests/fixtures/docreview/seed.md"
  echo "shared/docreview/scripts/docreview_state.py"
  echo "shared/docreview/scripts/docreview_route.py"
  echo "shared/docreview/scripts/docreview_anchor.py"
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
S="$ROOT/plugins/spec-distill/scripts"
L="$S/seed_review_log.py"
TPL="$ROOT/plugins/spec-distill/templates/interview-seed-audit-template.md"
# 엔진 왕복의 프로필 — 플러그인이 싣지 않게 된 seed 프로필의 사본(공용 리뷰 엔진 테스트의 픽스처)
PROF="$ROOT/shared/tests/fixtures/docreview/seed.md"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/sd-seed-log.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT
test -f "$L" || { no "부재: $L"; finish; exit; }

# ── AUDIT_HEADINGS — 손으로 적은 제목 목록이 템플릿의 '## N.' 줄과 같다, 순서까지 ──
tpl_headings="$(grep '^## ' "$TPL")"
py_headings="$(PYTHONPATH="$S" python3 -c '
import seed_review_log as m
for h in m.AUDIT_HEADINGS:
    print(h)
')"
assert_eq "$py_headings" "$tpl_headings" "AUDIT_HEADINGS: seed_review_log 의 제목이 템플릿의 '## N.' 줄과 순서까지 같다"

# ── 엔진 왕복 — 엔진이 쓴 줄을 읽는 쪽이 읽는가 ───────────────────────────────
# 읽힌 결정 줄(글자 그대로, 한 줄에 하나). 구조를 거절하면 「거절: <사유>」 를 낸다 — 빈 출력과 섞이지 않게.
decisions() {
  PYTHONPATH="$S" python3 -X utf8 -c '
import sys
import raw_source as r, seed_review_log as l
try:
    print("\n".join(r.decision_lines(l.read_audit_text(sys.argv[1]))))
except r.SectionsUnreadable as e:
    print("거절: %s" % e)
' "$1"
}
printf -- '---\ntype: interview-seed\n---\n\n로그인이 가끔 실패한다.\n' > "$TMP/s.md"
cp "$TPL" "$TMP/rt.audit.md"
D="$TMP/rt-state"; mkdir -p "$D"
python3 "$S/docreview_state.py" init --state-dir "$D" --doc "$TMP/s.md" --profile "$PROF" >/dev/null
python3 "$S/docreview_state.py" begin-round --state-dir "$D" >/dev/null
cat > "$D/critic.txt" <<'EOF'
```docreview-layer1
- ref: c1
  category: unfounded_addition
  anchor: "#__doc__"
  disposition: fix
  summary: "RT_FIX_Q"
- ref: c2
  category: example_as_requirement
  anchor: "#__doc__"
  disposition: fix
  summary: "RT_FIX_EMPTY"
- ref: c3
  category: premature_closure
  anchor: "#__doc__"
  disposition: fix
  summary: "RT_FIX_NOLOG"
- ref: c4
  category: inference_as_decision
  anchor: "#__doc__"
  disposition: decide
  summary: "RT_DEC"
```
```docreview-layer2
[]
```
EOF
python3 "$S/docreview_route.py" prepare-recritic --state-dir "$D" --critic "$D/critic.txt" > "$D/prep.json"
python3 "$S/docreview_route.py" finalize --state-dir "$D" --recritic-skipped --doc "$TMP/s.md" > "$D/fin.json"
fid() { python3 -c 'import json,sys; d=json.load(open(sys.argv[1], encoding="utf-8")); print([f["id"] for f in d["findings"] if f.get("summary")==sys.argv[2]][0])' "$D/fin.json" "$1" 2>/dev/null; }
F_Q="$(fid RT_FIX_Q)"; F_E="$(fid RT_FIX_EMPTY)"; F_N="$(fid RT_FIX_NOLOG)"; F_D="$(fid RT_DEC)"
if [ -z "$F_Q" ] || [ -z "$F_E" ] || [ -z "$F_N" ] || [ -z "$F_D" ]; then
  no "왕복 전제: 라우팅이 네 finding 을 내지 않았다(Q=$F_Q E=$F_E N=$F_N D=$F_D) — 아래 판정은 무의미하다"
else
  python3 "$S/docreview_state.py" decide --state-dir "$D" --id "$F_D" --choice adopt --quote "RT_DECIDE_QUOTE" --log-file "$TMP/rt.audit.md" >/dev/null
  python3 "$S/docreview_state.py" fix --state-dir "$D" --id "$F_Q" --event drop --reason "RT_DROP_QUOTE" --log-file "$TMP/rt.audit.md" >/dev/null
  got="$(decisions "$TMP/rt.audit.md")"
  assert_eq "$(printf '%s\n' "$got" | wc -l | tr -d ' ')" "2" "왕복: 문구와 함께 적은 처분 둘이 두 줄로 읽힌다"
  assert_contains "$got" "\"RT_DECIDE_QUOTE\"" "왕복: 엔진이 적은 decide 줄을 읽는다"
  assert_contains "$got" "\"RT_DROP_QUOTE\"" "왕복: 엔진이 적은 drop 줄을 읽는다"
  # 문구를 비운 drop 은 줄은 적히지만 읽는 쪽이 사용자 문구로 내지 않는다. --log-file 이 없으면 줄이 없다.
  python3 "$S/docreview_state.py" fix --state-dir "$D" --id "$F_E" --event drop --log-file "$TMP/rt.audit.md" >/dev/null
  python3 "$S/docreview_state.py" fix --state-dir "$D" --id "$F_N" --event drop >/dev/null
  assert_eq "$(grep -F " · drop · $F_E · " "$TMP/rt.audit.md" | grep -cF ' · "" —')" "1" "왕복 전제: 문구를 비운 drop 줄이 기록에 적혔다"
  assert_eq "$(grep -cF "$F_N" "$TMP/rt.audit.md")" "0" "왕복: --log-file 없이 누른 drop 은 기록에 없다"
  assert_eq "$(decisions "$TMP/rt.audit.md")" "$got" "왕복: 문구를 비운 drop 은 읽히는 줄에 들지 않는다"
fi
finish

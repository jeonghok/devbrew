#!/usr/bin/env bash
# guards: plugins/quality-gates/scripts/synthesize_artifact_findings.py shared/adjudication/adjudication.py shared/adjudication/render_disposition.py plugins/*/scripts/adjudication.py plugins/*/scripts/render_disposition.py
# T5/AC6/AC16/AC20 — artifact synthesizer: key(dedup) + synth(verdict/kept/converge/degrade).
#
# R2/R3 (adjudication-topology Task 15c) — 이 파일은 `# guards:` 선언이 전혀 없었다.
# `synthesize_artifact_findings.py` 는 `from adjudication import Ledger` ·
# `from render_disposition import disposition_lines, disposition_report` 로
# 실제 회계·렌더를 수행하고(아래 T1-B·T1-C 가 그 렌더의 «값»을 직접 검사한다) —
# `sys.path[0]` 이 스크립트 자신의 디렉터리라, 파이썬이 실제로 여는 sibling 은
# `plugins/quality-gates/scripts/` 안의 심볼릭 링크 둘뿐이다(quality-gates 에만
# 존재 — spec-distill 쪽에는 이 스크립트의 사본이 없다). `plugins/*/scripts/…`
# 글롭은 test_synthesize_disposition.sh(F3) 와 같은 이유로 spec-distill 쪽
# 심볼릭 링크 사본까지 fail-safe 하게 넓힌다 — 다만 "선언 ⊇ 실제는 무해"가 이
# 리포의 무조건 규약은 «아니다»(수정 라운드 1, I2 — R5 가 test_synthesize_
# disposition.sh 에서 정정한 바로 그 문장을 이 파일도 조건 없이 반복하고 있었다.
# 서로 다른 두 파일이 진실 여부를 서로에게 미루면 다음 사람이 어느 쪽을 읽느냐로
# 답이 갈리므로, 인용하지 않고 같은 조건을 여기 직접 적는다): `test_guards_
# coverage_bidirectional.sh` 의 방향 B 는 스캔 결과를 하나도 안 덮는 글롭을
# FAIL 시킨다. 이 글롭이 지금 무해한 것은 quality-gates 쪽 사본(스캔 목록
# 안)에도 걸려 최소 1건을 맞기 때문이지, 초과분 자체가 면제돼서가 아니다 —
# 스캔 목록 밖만 가리키는 글롭을 추가하면 방향 B 가 FAIL 한다. `--emit-scanned`
# 는 그와 별개로 실제로 여는 다섯 경로만 낸다.
set -u

if [ "${1:-}" = "--emit-scanned" ]; then
  cat <<'SCANNED'
plugins/quality-gates/scripts/synthesize_artifact_findings.py
shared/adjudication/adjudication.py
shared/adjudication/render_disposition.py
plugins/quality-gates/scripts/adjudication.py
plugins/quality-gates/scripts/render_disposition.py
SCANNED
  exit 0
fi
S="plugins/quality-gates/scripts/synthesize_artifact_findings.py"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
tmp="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"

# --- key phase: within-round dedup (critic + codex same anchor/category/summary -> 1) ---
cat > "$tmp/critic.yaml" <<'Y'
findings:
  - {agent: artifact-critic, category: logic, target_anchor: "#s1", severity: CRITICAL, summary: "gap A", proposed_fix: "fix A"}
Y
cat > "$tmp/codex.yaml" <<'Y'
findings:
  - {agent: codex-reviewer, category: logic, target_anchor: "#s1", severity: CRITICAL, summary: "gap A", proposed_fix: "fix A2"}
  - {agent: codex-reviewer, category: ambiguity, target_anchor: "#s2", severity: IMPORTANT, summary: "amb B", proposed_fix: "fix B"}
Y
python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/codex.yaml" > "$tmp/merged.yaml"
n="$(python3 -c "import yaml;print(len(yaml.safe_load(open('$tmp/merged.yaml'))['findings']))")"
[ "$n" = "2" ] && ok "key dedup merges duplicate anchor+cat+summary (2 unique)" || no "key dedup wrong count: $n"
# each finding carries a dedup_key
python3 -c "import yaml;fs=yaml.safe_load(open('$tmp/merged.yaml'))['findings'];assert all(f.get('dedup_key') for f in fs)" \
  && ok "key phase injects dedup_key" || no "dedup_key missing"

# capture the #s1 finding's dedup_key for verdict targeting
K1="$(python3 -c "import yaml;fs=yaml.safe_load(open('$tmp/merged.yaml'))['findings'];print([f['dedup_key'] for f in fs if f['target_anchor']=='#s1'][0])")"
K2="$(python3 -c "import yaml;fs=yaml.safe_load(open('$tmp/merged.yaml'))['findings'];print([f['dedup_key'] for f in fs if f['target_anchor']=='#s2'][0])")"

# --- synth: confirm #s1 (CRITICAL kept), reject #s2 -> kept_critical=1, not converged ---
cat > "$tmp/adv1.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: confirm, evidence: real}
  - {finding_key: "$K2", verdict: reject, evidence: fp}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv1.yaml")"
echo "$out" | grep -q "kept_critical: 1" && ok "confirm keeps CRITICAL" || no "confirm should keep CRITICAL ($out)"
echo "$out" | grep -q "converged: false" && ok "not converged with CRITICAL kept" || no "should not converge ($out)"

# --- synth: all reject -> converged true ---
cat > "$tmp/adv2.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: reject, evidence: fp}
  - {finding_key: "$K2", verdict: reject, evidence: fp}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv2.yaml")"
echo "$out" | grep -q "converged: true" && ok "all-reject converges" || no "all-reject should converge ($out)"

# --- un-adjudicated fail-closed: only #s1 judged -> #s2 kept-excluded, unadjudicated=1 ---
cat > "$tmp/adv3.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: confirm, evidence: real}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv3.yaml")"
echo "$out" | grep -q "unadjudicated: 1" && ok "un-adjudicated counted" || no "unadjudicated should be 1 ($out)"
# R2a 계획 3 Task 12 수정 1 — 판정 못 한 지적 그 자체를 낸다(지적만 받기 보고가 판정하지 못한 지적이라는 것과 함께 보인다).
printf '%s\n' "$out" > "$tmp/synth3.yaml"
uq() { python3 -c 'import sys,yaml; d=yaml.safe_load(open(sys.argv[1],encoding="utf-8")); exec(sys.argv[2])' "$1" "$2"; }
assert_eq "$(uq "$tmp/synth3.yaml" 'print(",".join(i["target_anchor"]+"/"+i["severity"]+"/"+i["summary"] for i in d["unadjudicated_items"]))')" "#s2/IMPORTANT/amb B" \
  "unadjudicated_items 가 판정 못 한 지적(#s2) 그 자체를 낸다"
assert_eq "$(uq "$tmp/synth3.yaml" 'print(len(d["unadjudicated_items"])==d["unadjudicated"]==1)')" "True" \
  "unadjudicated_items 의 수는 unadjudicated 와 같다"
assert_eq "$(uq "$tmp/synth3.yaml" 'print(any(k["dedup_key"]==i["dedup_key"] for k in d["kept"] for i in d["unadjudicated_items"]))')" "False" \
  "판정 못 한 지적은 kept 에 없다(fail-closed 그대로)"
# 뒤 호환 — 기존 키의 이름 · 순서는 그대로이고 새 키는 맨 뒤에 하나 더해졌다.
assert_eq "$(uq "$tmp/synth3.yaml" 'print(" ".join(d.keys()))')" \
  "converged degraded degraded_reason unadjudicated kept_critical kept_important kept_suggestion stagnation_keys ledger adjudication kept unadjudicated_items" \
  "synth 출력 키: 기존 순서 그대로 + unadjudicated_items 가 맨 뒤"
out_all="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv1.yaml")"
printf '%s\n' "$out_all" > "$tmp/synth1.yaml"
assert_eq "$(uq "$tmp/synth1.yaml" 'print(d["unadjudicated_items"])')" "[]" "모두 판정되면 unadjudicated_items 는 빈 목록이다(양성 짝)"

# --- whole-branch review fix: un-adjudicated CRITICAL must NOT false-converge ---
# Only #s2 (IMPORTANT) is judged here; #s1 (CRITICAL, K1) is left entirely
# un-adjudicated. kept excludes #s1 (fail-closed) so kept_critical=0, and verdicts
# is non-empty so NOT degraded -- the pre-fix formula (converged = not degraded and
# crit+imp==0) read this as converged:true (false-clean over a CRITICAL that was
# never adjudicated or fixed, and not even surfaced as residual).
cat > "$tmp/adv_partial_crit.yaml" <<Y
verdicts:
  - {finding_key: "$K2", verdict: reject, evidence: fp}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv_partial_crit.yaml")"
echo "$out" | grep -q "converged: false" && echo "$out" | grep -q "unadjudicated: 1" \
  && ok "un-adjudicated CRITICAL blocks false-convergence" || no "un-adjudicated CRITICAL must not converge ($out)"

# --- downgrade needs new_severity: CRITICAL -> SUGGESTION drops out of crit/imp ---
cat > "$tmp/adv4.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: downgrade, new_severity: SUGGESTION, evidence: overstated}
  - {finding_key: "$K2", verdict: reject, evidence: fp}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv4.yaml")"
echo "$out" | grep -q "kept_critical: 0" && echo "$out" | grep -q "kept_suggestion: 1" \
  && ok "downgrade applies new_severity" || no "downgrade new_severity not applied ($out)"

# --- degraded-adversarial: findings existed but 0 verdicts -> degraded, NOT converged ---
cat > "$tmp/adv_empty.yaml" <<'Y'
verdicts: []
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && echo "$out" | grep -q "degraded_reason: adversarial" \
  && ok "degraded adversarial blocks false-convergence" || no "degraded guard failed ($out)"

# --- genuine clean: NO findings + empty verdicts -> converged, NOT degraded ---
cat > "$tmp/none.yaml" <<'Y'
findings: []
Y
python3 "$S" --phase key --findings "$tmp/none.yaml" > "$tmp/none_merged.yaml"
out="$(python3 "$S" --phase synth --findings "$tmp/none_merged.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "converged: true" && echo "$out" | grep -q "degraded: false" \
  && echo "$out" | grep -q "degraded_reason: none" \
  && ok "empty findings = genuine clean (not degraded)" || no "empty findings misread ($out)"

# --- T5-Important fix: findings-load fail-closed (missing --findings file) ---
out="$(python3 "$S" --phase synth --findings "$tmp/does_not_exist.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && echo "$out" | grep -q "degraded_reason: findings_load" \
  && ok "missing --findings file forces degraded (fail-closed)" || no "missing findings file should force degraded ($out)"

# --- T5-Important fix: findings-load fail-closed (unparseable YAML) ---
printf ': : : bad yaml\n' > "$tmp/bad.yaml"
out="$(python3 "$S" --phase synth --findings "$tmp/bad.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && echo "$out" | grep -q "degraded_reason: findings_load" \
  && ok "unparseable --findings file forces degraded (fail-closed)" || no "unparseable findings file should force degraded ($out)"

# --- T5-Important fix: key phase counts a failed source instead of silently skipping it ---
python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/does_not_exist.yaml" > "$tmp/partial_merged.yaml"
python3 -c "
import yaml
d = yaml.safe_load(open('$tmp/partial_merged.yaml'))
assert d.get('sources_failed') == 1, ('sources_failed', d.get('sources_failed'))
assert len(d['findings']) == 1, ('findings', d['findings'])
assert d['findings'][0]['target_anchor'] == '#s1', d['findings'][0]
" && ok "key phase counts failed source + keeps loadable finding" || no "key phase sources_failed / partial findings wrong"

# --- T5-Important fix: synth on a merged doc carrying sources_failed>0 -> degraded ---
cat > "$tmp/merged_with_failure.yaml" <<'Y'
findings: []
sources_failed: 1
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged_with_failure.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && echo "$out" | grep -q "degraded_reason: sources_failed" \
  && ok "sources_failed>0 on merged doc forces degraded (fail-closed)" || no "sources_failed>0 should force degraded ($out)"

# --- new_findings from adversarial added to kept ---
cat > "$tmp/adv5.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: reject, evidence: fp}
  - {finding_key: "$K2", verdict: reject, evidence: fp}
new_findings:
  - {agent: artifact-adversarial, category: completeness, target_anchor: "#s9", severity: IMPORTANT, summary: "missed C"}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv5.yaml")"
echo "$out" | grep -q "kept_important: 1" && ok "adversarial new_findings kept" || no "new_findings not kept ($out)"

# --- stagnation_key is summary-independent (across-round stability) ---
K1S="$(python3 -c "import yaml,hashlib
def n(s):return ' '.join(str(s).strip().lower().split())
raw=n('logic')+chr(0)+n('#s1');print(hashlib.sha1(raw.encode()).hexdigest()[:12])")"
python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv1.yaml" | grep -q "$K1S" \
  && ok "stagnation_keys summary-independent" || no "stagnation_key mismatch (want $K1S)"

# ============================================================================
# Review-gate self-dogfood (iter-1 Retry) fail-closed hardening.
# ============================================================================

# --- F-A: an empty/degenerate merged file must degrade, not read as converged ---
# A 0-byte merged.yaml -> yaml.safe_load == None is a LOAD failure, not a genuine
# zero-findings round. Mutation proof: reverting phase_synth's guard to
# `merged_doc == "__ERR__"` reddens this (None != "__ERR__" -> converged:true).
: > "$tmp/empty_merged.yaml"
out="$(python3 "$S" --phase synth --findings "$tmp/empty_merged.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && echo "$out" | grep -q "degraded_reason: findings_load" \
  && ok "empty merged file forces degraded (fail-closed, not false-clean)" || no "empty merged file must degrade ($out)"

# --- F-A: a null/scalar merged doc must degrade too ---
printf 'null\n' > "$tmp/null_merged.yaml"
out="$(python3 "$S" --phase synth --findings "$tmp/null_merged.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "degraded_reason: findings_load" \
  && ok "null/scalar merged doc forces degraded (fail-closed)" || no "null merged doc must degrade ($out)"

# --- F-A: phase_key counts a wrong-schema source (dict w/o findings list) ---
# A source that loads but lacks a findings list (a stray `codex_failed: true` doc,
# or reviewer prose parsed to a scalar) must increment sources_failed, NOT be read
# as zero findings. Mutation proof: reverting the phase_key guard to
# `doc == "__ERR__"` reddens this (wrong-schema doc -> sources_failed:0).
printf 'codex_failed: true\nreason: boom\n' > "$tmp/wrongschema.yaml"
python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/wrongschema.yaml" > "$tmp/ws_merged.yaml"
python3 -c "
import yaml
d = yaml.safe_load(open('$tmp/ws_merged.yaml'))
assert d.get('sources_failed') == 1, ('sources_failed', d.get('sources_failed'))
assert len(d['findings']) == 1, ('findings', d['findings'])
" && ok "key phase counts a wrong-schema source (no silent 0-findings)" || no "wrong-schema source must count as sources_failed"

# --- codex 의 목록은 `codex_failed: false` 일 때만 성공이다. 비었거나 null · 0 이면 결과를 적지 못한 것이다 ---
bad=""
for value in "" null 0 true '"false"' false; do
  printf 'meta:\n  codex_failed: %s\nfindings: []\n' "$value" > "$tmp/codex_mark.yaml"
  python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/codex_mark.yaml" > "$tmp/mark_merged.yaml"
  want=1; [ "$value" = false ] && want=0
  grep -q "^sources_failed: $want$" "$tmp/mark_merged.yaml" || bad="$bad [$value]"
done
for doc in 'meta: {raw: x}' 'meta:' 'meta: failed' 'codex_failed: true'; do
  printf '%s\nfindings: []\n' "$doc" > "$tmp/codex_mark.yaml"
  python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/codex_mark.yaml" > "$tmp/mark_merged.yaml"
  grep -q '^sources_failed: 1$' "$tmp/mark_merged.yaml" || bad="$bad [$doc]"
done
[ -z "$bad" ] && ok "codex 목록은 codex_failed 가 false 일 때만 센다" || no "codex_failed 를 잘못 읽은 값:$bad"

# --- F-B: an off-vocabulary severity fails CLOSED to CRITICAL (blocks convergence) ---
# A reviewer emitting `severity: BLOCKER` (or a typo, or omitting it) must NOT be
# demoted to the non-blocking SUGGESTION. Mutation proof: reverting _norm_sev's
# fallback to "SUGGESTION" reddens this (kept_critical:0 -> converged:true).
cat > "$tmp/offvocab.yaml" <<'Y'
findings:
  - {agent: artifact-critic, category: logic, target_anchor: "#z1", severity: BLOCKER, summary: "grave gap", proposed_fix: "fix"}
Y
python3 "$S" --phase key --findings "$tmp/offvocab.yaml" > "$tmp/ov_merged.yaml"
KOV="$(python3 -c "import yaml;fs=yaml.safe_load(open('$tmp/ov_merged.yaml'))['findings'];print(fs[0]['dedup_key'])")"
cat > "$tmp/adv_ov.yaml" <<Y
verdicts:
  - {finding_key: "$KOV", verdict: confirm, evidence: real}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/ov_merged.yaml" --adversarial "$tmp/adv_ov.yaml")"
echo "$out" | grep -q "kept_critical: 1" && echo "$out" | grep -q "converged: false" \
  && ok "off-vocab severity fails closed to CRITICAL (blocks convergence)" || no "off-vocab severity must block ($out)"

# --- F-I: downgrade WITHOUT new_severity keeps the original severity (fail-closed) ---
# The code keeps the original severity when new_severity is missing/off-vocab; this
# gives that previously-untested branch teeth. Mutation proof: changing that
# fallback to `continue` (drop the finding) reddens this (kept_critical:1 -> 0,
# converged:false -> true) = a dropped-CRITICAL false-convergence.
cat > "$tmp/adv_dg_nosev.yaml" <<Y
verdicts:
  - {finding_key: "$K1", verdict: downgrade, evidence: overstated}
  - {finding_key: "$K2", verdict: reject, evidence: fp}
Y
out="$(python3 "$S" --phase synth --findings "$tmp/merged.yaml" --adversarial "$tmp/adv_dg_nosev.yaml")"
echo "$out" | grep -q "kept_critical: 1" && echo "$out" | grep -q "converged: false" \
  && ok "downgrade w/o new_severity keeps CRITICAL (fail-closed)" || no "downgrade w/o new_severity must keep CRITICAL ($out)"

# ============================================================================
# iter-2 re-review (fixes to the fixes): further fail-closed hardening.
# ============================================================================

# --- F-A/iter2: synth invoked with NO --findings at all must degrade (not clean) ---
# Mutation proof: reverting to `bool(findings_path) and not _is_findings_doc(...)`
# lets an empty findings_path read as converged:true.
out="$(python3 "$S" --phase synth --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && ok "synth with no --findings degrades (fail-closed)" || no "no --findings must degrade ($out)"

# --- F-A/iter2: a non-mapping finding ENTRY counts as a source failure ---
# `findings: ["bare string"]` passes _is_findings_doc (list present) but the entry is
# not a mapping; it must count as sources_failed, not be silently skipped.
cat > "$tmp/garbled_src.yaml" <<'Y'
findings:
  - "this is a bare string, not a mapping"
Y
python3 "$S" --phase key --findings "$tmp/critic.yaml" --findings "$tmp/garbled_src.yaml" > "$tmp/g_merged.yaml"
python3 -c "
import yaml
d = yaml.safe_load(open('$tmp/g_merged.yaml'))
assert d.get('sources_failed') == 1, ('sources_failed', d.get('sources_failed'))
" && ok "malformed non-mapping finding entry -> sources_failed (no silent skip)" || no "non-mapping finding must count as sources_failed"

# --- F-A/iter2: a non-int sources_failed on the merged doc forces degraded ---
cat > "$tmp/badsf.yaml" <<'Y'
findings: []
sources_failed: unknown
Y
out="$(python3 "$S" --phase synth --findings "$tmp/badsf.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && ok "non-int sources_failed on merged doc forces degraded (fail-closed)" || no "non-int sources_failed must degrade ($out)"

# --- F-B/iter2: dedup keeps the STRICTEST severity across sources (not first-wins) ---
# critic (processed first) emits SUGGESTION; codex emits the SAME dedup key with
# CRITICAL. The merged finding must carry CRITICAL, so a later confirm can't leave
# only a non-blocking SUGGESTION. Mutation proof: dropping the strictest-severity
# merge leaves the first-wins SUGGESTION -> RED.
cat > "$tmp/critic_low.yaml" <<'Y'
findings:
  - {agent: artifact-critic, category: logic, target_anchor: "#d1", severity: SUGGESTION, summary: "dup gap", proposed_fix: "x"}
Y
cat > "$tmp/codex_high.yaml" <<'Y'
findings:
  - {agent: codex-reviewer, category: logic, target_anchor: "#d1", severity: CRITICAL, summary: "dup gap", proposed_fix: "x2"}
Y
python3 "$S" --phase key --findings "$tmp/critic_low.yaml" --findings "$tmp/codex_high.yaml" > "$tmp/dup_merged.yaml"
sev="$(python3 -c "import yaml;fs=yaml.safe_load(open('$tmp/dup_merged.yaml'))['findings'];print(fs[0]['severity'])")"
[ "$sev" = "CRITICAL" ] && ok "dedup keeps strictest severity (SUGGESTION+CRITICAL -> CRITICAL)" || no "dedup must keep strictest severity (got $sev)"

# ============================================================================
# iter-3 convergence check (codex): adversarial schema fail-closed.
# ============================================================================

# --- CX3-1: malformed adversarial new_findings (a MAPPING, not a list) with NO prior
# findings must degrade, not silently drop + converge. Mutation proof: reverting the
# schema guard (coerce non-list -> []) reads the dropped malformed new_finding as clean.
cat > "$tmp/nf_map.yaml" <<'Y'
verdicts: []
new_findings:
  agent: artifact-adversarial
  severity: IMPORTANT
  summary: "missed issue emitted as a single mapping, not a list"
Y
out="$(python3 "$S" --phase synth --findings "$tmp/none_merged.yaml" --adversarial "$tmp/nf_map.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && ok "malformed adversarial new_findings (mapping) degrades (fail-closed)" || no "malformed new_findings must degrade ($out)"

# --- CX3-1: a non-mapping adversarial doc (bare scalar) must degrade too ---
printf 'just a bare string\n' > "$tmp/adv_scalar.yaml"
out="$(python3 "$S" --phase synth --findings "$tmp/none_merged.yaml" --adversarial "$tmp/adv_scalar.yaml")"
echo "$out" | grep -q "degraded: true" && ok "non-mapping adversarial doc degrades (fail-closed)" || no "scalar adversarial doc must degrade ($out)"

# --- regression guard: a genuine no-findings round with a WELL-FORMED empty verdicts
# list must STILL converge (the schema guard must not over-degrade the happy path) ---
out="$(python3 "$S" --phase synth --findings "$tmp/none_merged.yaml" --adversarial "$tmp/adv_empty.yaml")"
echo "$out" | grep -q "converged: true" && echo "$out" | grep -q "degraded: false" \
  && ok "well-formed empty verdicts + no findings still converges (no over-degrade)" || no "genuine clean must still converge ($out)"

# --- CX4 (final convergence): a non-mapping ELEMENT inside a valid new_findings LIST
# must degrade, not be silently skipped + converged (the list is well-shaped but an
# entry is a bare scalar). Mutation proof: removing the element-mapping check reads
# the dropped scalar new_finding as clean.
cat > "$tmp/nf_scalar.yaml" <<'Y'
verdicts: []
new_findings:
  - "IMPORTANT: rollback behavior unspecified (emitted as a bare scalar, not a mapping)"
Y
out="$(python3 "$S" --phase synth --findings "$tmp/none_merged.yaml" --adversarial "$tmp/nf_scalar.yaml")"
echo "$out" | grep -q "degraded: true" && echo "$out" | grep -q "converged: false" \
  && ok "non-mapping new_findings ELEMENT degrades (fail-closed)" || no "scalar new_findings element must degrade ($out)"

note "── 처분 회계 (T1-B)"
# kept finding 은 리터럴 dedup_key 를 빼서 :151 의 setdefault 가 내용(category+target_anchor+
# summary)에서 해시를 만들게 한다. :234(new_findings)는 echo 된 dedup_key 를 신뢰하지 않고
# 항상 그 셋을 재계산하므로, 아래 new_findings 항목이 같은 target_anchor/summary(카테고리
# 없음도 동일)를 가져야 «내용으로» 충돌해 실제 absorbed 흡수가 일어난다 — 수정 라운드 1
# (판정 ①): 리터럴 dedup_key 로 맞추려던 원래 fixture 는 :234 의 방어적 재계산과 만나
# 절대 충돌하지 않았다.
AKEY="$(python3 -c "import hashlib
def n(s):return ' '.join(str(s).strip().lower().split())
raw=''+chr(0)+n('#a')+chr(0)+n('kept');print(hashlib.sha1(raw.encode()).hexdigest()[:12])")"
cat > "$tmp/afind.yaml" <<YAML
findings:
  - {agent: critic, target_anchor: "#a", severity: CRITICAL, summary: kept}
  - {agent: critic, target_anchor: "#b", severity: IMPORTANT, summary: rejected, dedup_key: k2}
  - {agent: critic, target_anchor: "#c", severity: IMPORTANT, summary: 판정없음, dedup_key: k3}
sources_failed: 1
YAML
cat > "$tmp/aadv.yaml" <<YAML
verdicts:
  - {finding_key: "$AKEY", verdict: confirm}
  - {finding_key: k2, verdict: reject}
new_findings:
  - "형태 불량"
  - {agent: adv, target_anchor: "#a", severity: IMPORTANT, summary: kept}  # category(없음)+target_anchor+summary 가 위 kept finding 과 같아 해시 충돌 -> absorbed
YAML
OUT="$(PYTHONDONTWRITEBYTECODE=1 python3 "$S" --phase synth \
        --findings "$tmp/afind.yaml" --adversarial "$tmp/aadv.yaml" 2>&1)"
assert_grep "$OUT" 'rejected: *[1-9]'  "기각이 원장에 실린다"
assert_grep "$OUT" 'held: *[1-9]'      "판정자 부재가 원장에 실린다"
assert_grep "$OUT" 'absorbed: *[1-9]'  "kept_keys 중복 흡수가 세어진다"
assert_grep "$OUT" 'sources_failed: *[1-9]' "입력 실패가 원장에 실린다"

note "── 처분 회계 (T1-C, key 단계)"
# R3 (adjudication-topology Task 15c) — 위 T1-B 는 `--phase synth` 의 원장(YAML
# stdout, disposition_report())만 값으로 잰다. `main()` 의 `key` 분기(:306-322)가
# `disposition_lines()` 로 stderr 에 내는 처분 세 줄(**처분:**/**배관 손실:**/풀이줄)은
# 이 파일 어디서도 검사되지 않았다 — 두 렌더 분기 중 한쪽만 잠겨 있던 Critical
# (synth 의 :625 clean 분기)과 같은 부류, `key`/`synth` 축으로 다른 자리다.
# 실패 소스(findings 문서 아님 — codex_failed 뿐인 dict) 하나 + 파손 항목
# (findings 리스트 안의 non-dict 스칼라) 하나를 넣어 :113 의 hold("항목 파손: …")
# 와 :107 의 source_failed 를 함께 태운다. key 단계엔 "판정자 부재" hold 가
# 원리적으로 없으므로(그 축은 synth 의 verdict 적용 몫) 미판정은 항상 0 —
# 이것도 값으로 못박아, 두 렌더 분기가 서로 다른 신뢰 축을 잰다는 것을 드러낸다.
cat > "$tmp/keybad_source.yaml" <<'YAML'
codex_failed: true
YAML
cat > "$tmp/keybad_entry.yaml" <<'YAML'
findings:
  - {agent: critic, category: logic, target_anchor: "#k", severity: CRITICAL, summary: kept}
  - "malformed scalar entry, not a mapping"
YAML
KEY_ERR="$(PYTHONDONTWRITEBYTECODE=1 python3 "$S" --phase key \
        --findings "$tmp/keybad_source.yaml" --findings "$tmp/keybad_entry.yaml" \
        2>&1 >/dev/null)"
assert_grep "$KEY_ERR" '\*\*처분:\*\*.*미판정 0' \
  "key 단계 처분줄 — 미판정 0(판정자 부재 클래스는 key 단계에 없다)"
assert_grep "$KEY_ERR" '\*\*배관 손실:\*\* 2 ' \
  "key 단계 배관줄 — 값 2(항목 파손 1 + source_failed 1)"
assert_grep "$KEY_ERR" '\*\*배관 손실:\*\*.*\(실행 차단: 예\)' \
  "key 단계 배관줄 — held 가 비지 않았으니 degraded(실행 차단: 예)"
assert_grep "$KEY_ERR" '↳ 억제=규칙이 자른 것' \
  "key 단계에서도 회계어 풀이 줄이 난다 (AC21)"

# 수정 라운드 1 (m1) — 위 KEY_ERR 는 (실행 차단: 예) 방향만 잠근다. `report["degraded"]`
# 를 무조건 True 로 뒤집는 변이(M7)는 그 자리만으로는 안 잡힌다 — 참값도 True 라
# 우연히 통과한다. clean 입력(critic.yaml+codex.yaml, 위 :40-49 — source_failed
# 도 malformed 항목도 없다)으로 (실행 차단: 아니오) 방향도 같은 자리에서 잠근다.
KEY_CLEAN="$(PYTHONDONTWRITEBYTECODE=1 python3 "$S" --phase key \
        --findings "$tmp/critic.yaml" --findings "$tmp/codex.yaml" \
        2>&1 >/dev/null)"
assert_grep "$KEY_CLEAN" '\*\*배관 손실:\*\* 0 ' \
  "key 단계 배관줄 — clean 입력이면 배관 손실 0 (분기 확인)"
assert_grep "$KEY_CLEAN" '\*\*배관 손실:\*\*.*\(실행 차단: 아니오\)' \
  "key 단계 배관줄 — clean 입력(소실 없음)은 차단이 아니다"

# 최종 fix wave (m2) — 위 KEY_ERR 는 hold(항목 파손 1건)를 함께 가져서 `L.blocks()`
# 도 참이다 — key 단계 셋째 인자를 `report["degraded"]` 대신 `L.blocks()` 로 바꾸는
# 오답이 그 자리만으로는 안 잡힌다. codex_failed 문서(keybad_source.yaml, 위 :383-385
# 재사용) 하나 + 정상 critic 문서(critic.yaml, 위 :40-43 재사용) — 항목 파손 없이
# source_failed 만 1건(전부 secondary) 세워 `L.blocks()`(False, primary 아님)와
# `report["degraded"]`(True, sources_failed 존재) 를 갈라낸다.
KEY_SEC="$(PYTHONDONTWRITEBYTECODE=1 python3 "$S" --phase key \
        --findings "$tmp/critic.yaml" --findings "$tmp/keybad_source.yaml" \
        2>&1 >/dev/null)"
assert_grep "$KEY_SEC" '\*\*처분:\*\*.*미판정 0' \
  "key 단계 처분줄(보조 source_failed 전용) — 미판정 0"
assert_grep "$KEY_SEC" '\*\*배관 손실:\*\* 1 ' \
  "key 단계 배관줄 — 값 1(source_failed 1, 항목 파손 없음)"
assert_grep "$KEY_SEC" '\*\*배관 손실:\*\*.*\(실행 차단: 예\)' \
  "key 단계 배관줄 — L.blocks() 는 거짓(보조 source_failed 뿐)이어도 degraded 는 차단이다"

rm -rf "$tmp"
finish

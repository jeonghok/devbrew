#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/** plugins/spec-distill/references/** plugins/quality-gates/skills/** plugins/quality-gates/references/** plugins/quality-gates/README.md plugins/quality-gates/scripts/*.sh docs/plugin-authoring.md shared/tests/model-tier-sites.tsv shared/settings/*.py
# dispatch 자리마다 등급 모듈이 낸 모델 · 추론 강도를 싣는지 잰다(설계
# docs/superpowers/specs/2026-12-06-model-routing-design.md §5 · §7).
#
# 기대값은 같은 폴더의 model-tier-sites.tsv 다 — 줄마다 파일 · subagent_type · 기본 등급 키 · 판정 여부.
# 자리 하나(= `subagent_type` 을 담은 펜스 하나)에 대해:
#  - 펜스 안 `Agent(` 뒤에 `model:` 로 시작하는 줄 · `effort:` 로 시작하는 줄이 정확히 하나씩이고(값이 무엇이든 센다 —
#    둘째 `model:` 줄도 RED), 그 값은 tier_line 의 첫째 · 둘째 낱말 자리표다.
#  - 펜스 안에 그 자리의 기본 등급 주석(한국어 이름 + 키)과 두 칸을 빼는 경우. merge-prep.md 행이면
#    `[모델 등급] ` 머리도 있다 — 머지 준비 담당자가 그 머리로 결과 파일에 적고 리더가 그 머리로 찾는다.
#  - 판정 행이면 바닥 문장이 있고, 판정이 아닌 행이면 없다(뒤집힌 표지도 RED).
#  - 바로 앞 펜스가 bash 펜스이고, 첫 줄이 루트 가드, 그 가드 변수로 같은 등급 키를 묻는 tier_line 줄과
#    알림 · 대체 줄이 있다. 예외 하나: 루트를 `<SD>` 자리표로 정의한 지휘 reference(qg-review.md)는 그
#    파일의 다른 펜스처럼 가드 없이 `"<SD>"/scripts/model_tier.py` 꼴을 쓴다 — 거기에 가드를 두면 루트 토큰이
#    생겨 test_plugin_root_no_cwd_fallback.sh 축 3 이 그 파일을 여는 SKILL.md 절대 Read 줄을 요구한다.
# 그리고 훑는 범위의 `subagent_type` 펜스 수와 tsv 행 수가 같다 — tsv 에 없는 펜스 · 펜스가 없는 행 모두 RED.
#
# 훑는 범위(SCAN)는 `git ls-files` 로 모은다 — Grep · Glob 은 심볼릭 링크를 건너뛴다.
# spec-distill · quality-gates 의 skills · references 를 본다. `subagent_type` 값은 따옴표가 없어도 센다.
# qg 외부 리뷰어(pr-review-toolkit)는 구성표의 리뷰어마다 같은 펜스 하나(`pr-review-toolkit:<리뷰어>`)로 띄워 한 행이다.
# 지휘의 담당자 대체 틀(conductor-dispatch.md)은 `subagent_type` 펜스가 아니라 이 락이 세지 않는다.
#
# 양성 대조는 같은 판정기를 바꾼 사본에 돌려 RED 가 나는지 본다(effort 줄 삭제 · tsv 밖 펜스 ·
# 틀린 등급 · 뒤집힌 판정 표지 · 앞 bash 펜스의 등급 불일치 · 둘째 model 줄 · 따옴표 없는 tsv 밖 펜스 ·
# qg 자리의 effort 줄 삭제 · merge-prep.md 자리의 `[모델 등급] ` 머리 삭제).
#
# qg 쪽 단언 셋(설계 §5 · AC9): quality-pipeline Step 3 첫 펜스를 실제로 돌려 리뷰어 모델 알림 줄이 등급 모듈의
# 출력을 보이는지(읽지 못하면 agent 정의에 적힌 모델 · 없으면 하위 agent 기본 모델 설정이나 세션 모델 + 사유) · 외부 리뷰어 문장 · README 의 설정 안내.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
. "$HERE/assert.sh"
ROOT="$(cd "$HERE/../.." && pwd)"
TSV="$HERE/model-tier-sites.tsv"
cd "$ROOT" || exit 1
scan_files() {
  git ls-files -- 'plugins/spec-distill/skills/*.md' 'plugins/spec-distill/references/*.md' \
    'plugins/quality-gates/skills/*.md' 'plugins/quality-gates/references/*.md'
}
if [ "${1:-}" = "--emit-scanned" ]; then   # 읽는 파일
  scan_files
  printf '%s\n' plugins/quality-gates/README.md plugins/quality-gates/scripts/*.sh docs/plugin-authoring.md shared/tests/model-tier-sites.tsv
  for f in model_tier repo_defaults legacy_names roadmap_model section6 brief_body team_layout plugin_tag; do echo "shared/settings/$f.py"; done
  exit 0
fi

TMPD="$(mktemp -d "${TMPDIR:-/tmp}/model-tier-sites.XXXXXX")" || exit 1
[ -n "$TMPD" ] && [ -d "$TMPD" ] || exit 1
trap 'rm -rf "$TMPD"' EXIT

scan_files > "$TMPD/scan.txt"
n_scan="$(grep -c . "$TMPD/scan.txt" || true)"
n_qg="$(grep -c '^plugins/quality-gates/' "$TMPD/scan.txt" || true)"
if [ "${n_qg:-0}" -ge 5 ]; then ok "훑는 범위: quality-gates 파일 ${n_qg}개"
else no "훑는 범위: quality-gates 파일 ${n_qg:-0}개 — qg 경로 꼴이 맞지 않는다"; fi
if [ "${n_scan:-0}" -ge 30 ]; then ok "훑는 범위: git ls-files 로 ${n_scan}개 파일"
else no "훑는 범위: git ls-files 로 ${n_scan:-0}개 — 경로 꼴이 0 에 가깝게 맞는다(판정이 공허하다)"; fi

cat > "$TMPD/check.py" <<'PY'
import re
import sys

KO = {"top": "최상", "strong": "센", "standard": "표준", "light": "가벼운"}
FLOOR = "센 아래로 고르지 않는다"
MODEL_LINE = 'model: "<tier_line 의 첫 낱말>",'
EFFORT_LINE = 'effort: "<tier_line 의 둘째 낱말>",'
FALLBACK = ('echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 '
            '띄운다(위 사유)."')
# 맨 위 리더의 모델을 어디서 얻는지 — 부르는 줄 끝에 함께 둔다(설계 2026-12-23-leader-model-cap)
LEADER_NOTE = "  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름"
OPEN = re.compile(r"^\s*(`{3,})([A-Za-z0-9_-]*)\s*$")
# 값의 따옴표는 없어도 된다(`subagent_type: spec-distill:foo`). `<…>` 자리표가 든 이름도 센다.
SUBAGENT = re.compile(r"""subagent_type["']?\s*[:=]\s*["']?([\w:.<>-]+)["']?""")
KEY_LINE = re.compile(r"""^["']?(model|effort)["']?\s*:""")
GUARD = re.compile(r'^\s*([A-Z_]+)="\$\{CLAUDE_PLUGIN_ROOT\}"; '
                   r'\[ -n "\$([A-Z_]+)" \] \|\| \{ echo ')
# 지휘 reference 는 루트를 `<SD>` 자리표로 쓴다(파일 머리에서 그 뜻을 정의한다). 그 정의가 있는
# 파일만 가드 대신 `"<SD>"` 꼴의 tier_line 줄을 받는다.
SD_DEF = re.compile(r"^`<SD>` 는 \S+ 플러그인 폴더의 절대경로", re.M)


def fences(text):
    """(info, start_line, body_lines) 를 파일 차례로 낸다."""
    out, cur = [], None
    for i, line in enumerate(text.split("\n"), 1):
        if cur is None:
            m = OPEN.match(line)
            if m:
                cur = (len(m.group(1)), m.group(2), i, [])
            continue
        m = re.match(r"^\s*(`{3,})\s*$", line)
        if m and len(m.group(1)) >= cur[0]:
            out.append((cur[1], cur[2], cur[3]))
            cur = None
        else:
            cur[3].append(line)
    return out


def check_site(path, sub, tier, judge, fl, idx, text, bad):
    info, start, body = fl[idx]
    where = "%s:%d %s" % (path, start, sub)
    agent_at = next((k for k, l in enumerate(body) if "Agent(" in l), None)
    if agent_at is None:
        bad.append("%s — 펜스에 Agent( 줄이 없다" % where)
        return
    after = [l.strip() for l in body[agent_at:]]
    for want, name in ((MODEL_LINE, "model"), (EFFORT_LINE, "effort")):
        keyed = [l for l in after if KEY_LINE.match(l) and KEY_LINE.match(l).group(1) == name]
        if len(keyed) != 1:
            bad.append("%s — Agent( 뒤 `%s` 칸 줄이 %d개(정확히 1)" % (where, name, len(keyed)))
        elif keyed[0] != want:
            bad.append("%s — `%s` 칸의 값이 tier_line 자리표가 아니다: %s" % (where, name, keyed[0]))
    joined = "\n".join(body)
    label = "등급: %s(%s)." % (KO[tier], tier)
    if label not in joined:
        bad.append("%s — 기본 등급 주석 「%s」 가 없다" % (where, label))
    others = [t for t in KO if t != tier and "등급: %s(%s)." % (KO[t], t) in joined]
    if others:
        bad.append("%s — 다른 기본 등급 주석이 함께 있다: %s" % (where, others))
    needs = ["등급 모듈이 값을 내지 못했으면 두 칸을 뺀다"]
    if path.endswith("/merge-prep.md"):
        needs.append("[모델 등급] ")
    for need in needs:
        if need not in joined:
            bad.append("%s — 「%s」 가 없다" % (where, need))
    if judge == "판정" and FLOOR not in joined:
        bad.append("%s — 판정 자리인데 「%s」 가 없다" % (where, FLOOR))
    if judge != "판정" and FLOOR in joined:
        bad.append("%s — 판정 자리가 아닌데 「%s」 가 있다" % (where, FLOOR))
    if idx == 0 or fl[idx - 1][0] != "bash":
        bad.append("%s — 바로 앞 펜스가 bash 펜스가 아니다" % where)
        return
    prev = [l.strip() for l in fl[idx - 1][2] if l.strip()]
    g = GUARD.match(prev[0]) if prev else None
    if SD_DEF.search(text) and not g:
        tl = ('tier_line="$(python3 "<SD>"/scripts/model_tier.py tier %s --leader "<리더 모델>")" '
              '|| tier_line=""%s' % (tier, LEADER_NOTE))
    elif not g or g.group(1) != g.group(2):
        bad.append("%s — 앞 bash 펜스의 첫 줄이 루트 가드가 아니다" % where)
        return
    else:
        tl = ('tier_line="$(python3 "$%s/scripts/model_tier.py" tier %s --leader "<리더 모델>")" '
              '|| tier_line=""%s' % (g.group(1), tier, LEADER_NOTE))
    note = ('[ -n "$tier_line" ] && echo "등급 %s: $tier_line" || %s'
            % (tier, FALLBACK))
    if tl not in prev:
        bad.append("%s — 앞 bash 펜스에 줄이 없다: %s" % (where, tl))
    if note not in prev:
        bad.append("%s — 앞 bash 펜스에 알림 · 대체 줄이 없다(등급 %s)" % (where, tier))


def main(argv):
    tsv, scan = argv[1], argv[2]
    override = {}
    if len(argv) > 3:
        with open(argv[4], encoding="utf-8") as fh:
            override[argv[3]] = fh.read()
    rows = []
    with open(tsv, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            cols = line.split("\t")
            if len(cols) != 4 or cols[2] not in KO or cols[3] not in ("판정", "-"):
                print("  ✗ tsv 줄 꼴이 틀렸다: %r" % line)
                return 4
            rows.append(tuple(cols))
    with open(scan, encoding="utf-8") as fh:
        files = [l.strip() for l in fh if l.strip()]
    bad, found = [], []
    for path in files:
        if path in override:
            text = override[path]
        else:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        fl = fences(text)
        for idx, (info, start, body) in enumerate(fl):
            subs = [m.group(1) for l in body for m in SUBAGENT.finditer(l)]
            if len(subs) > 1:
                bad.append("%s:%d — 펜스 하나에 subagent_type %d개" % (path, start, len(subs)))
            for sub in subs[:1]:
                found.append((path, sub, idx, fl, text))
    pending = list(rows)
    for path, sub, idx, fl, text in found:
        hit = next((r for r in pending if r[0] == path and r[1] == sub), None)
        if hit is None:
            bad.append("%s:%d %s — tsv 에 없는 subagent_type 펜스" % (path, fl[idx][1], sub))
            continue
        pending.remove(hit)
        check_site(path, sub, hit[2], hit[3], fl, idx, text, bad)
    for r in pending:
        bad.append("%s %s — tsv 행인데 훑는 범위에 그 펜스가 없다" % (r[0], r[1]))
    print("rows=%d fences=%d" % (len(rows), len(found)))
    for b in bad:
        print("  ✗ " + b)
    return 4 if bad else 0


sys.exit(main(sys.argv))
PY

run_check() {   # run_check <tsv> [<덮을 경로> <덮을 내용 파일>] — 출력은 $TMPD/out.txt, rc 는 $chk_rc
  chk_rc=0
  PYTHONDONTWRITEBYTECODE=1 python3 "$TMPD/check.py" "$1" "$TMPD/scan.txt" ${2:+"$2"} ${3:+"$3"} > "$TMPD/out.txt" 2>&1 || chk_rc=$?
}

n_rows="$(grep -vc '^#' "$TSV" || true)"

note "── 실제 자리"
run_check "$TSV"
OUT="$(cat "$TMPD/out.txt")"
note "$OUT"
assert_eq "$chk_rc" "0" "tsv 의 모든 자리가 등급 모델 · 추론 강도를 싣고, tsv 밖 subagent_type 펜스가 없다"
assert_contains "$OUT" "rows=${n_rows} fences=${n_rows}" "훑은 subagent_type 펜스 수 = tsv 행 수 (${n_rows})"

# ── 양성 대조 — 같은 판정기가 바꾼 사본에 RED 를 내는가 ─────────────────────────
first_file="$(grep -v '^#' "$TSV" | head -1 | cut -f1)"
first_sub="$(grep -v '^#' "$TSV" | head -1 | cut -f2)"
note "── 양성 대조 (${first_file} · ${first_sub})"

# 1) 그 자리 펜스의 effort 줄 하나를 지운 사본
PYTHONDONTWRITEBYTECODE=1 python3 - "$first_file" "$first_sub" "$TMPD/no-effort.md" <<'PY'
import sys
path, sub, out = sys.argv[1:4]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
k = next(i for i in range(at, len(lines)) if lines[i].strip().startswith("effort:"))
del lines[k]
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
run_check "$TSV" "$first_file" "$TMPD/no-effort.md"
assert_eq "$chk_rc" "4" "대조: effort 줄을 지운 사본은 RED"
assert_contains "$(cat "$TMPD/out.txt")" '`effort` 칸 줄이 0개' "대조: 그 RED 의 사유가 effort 칸이다"

# 1b) 그 자리 바로 앞 bash 펜스가 다른 등급을 묻는 사본(Agent 펜스 · tsv 는 그대로)
PYTHONDONTWRITEBYTECODE=1 python3 - "$first_file" "$first_sub" "$TMPD/bash-tier.md" <<'PY'
import re
import sys
path, sub, out = sys.argv[1:4]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
k = next(i for i in range(at, -1, -1) if 'model_tier.py" tier ' in lines[i])
lines[k] = re.sub(r"tier (top|strong|standard|light) --leader",
                  lambda m: "tier %s --leader" % ("standard" if m.group(1) != "standard" else "top"), lines[k])
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
run_check "$TSV" "$first_file" "$TMPD/bash-tier.md"
assert_eq "$chk_rc" "4" "대조: 앞 bash 펜스가 다른 등급을 물으면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "앞 bash 펜스에 줄이 없다" "대조: 그 RED 의 사유가 bash 펜스의 등급 줄이다"

# 1c) 그 자리 바로 앞 bash 펜스가 리더 모델을 넘기지 않는 사본
PYTHONDONTWRITEBYTECODE=1 python3 - "$first_file" "$first_sub" "$TMPD/no-leader.md" <<'PY'
import sys
path, sub, out = sys.argv[1:4]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
k = next(i for i in range(at, -1, -1) if 'model_tier.py" tier ' in lines[i])
lines[k] = lines[k].replace(' --leader "<리더 모델>"', "", 1)
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
run_check "$TSV" "$first_file" "$TMPD/no-leader.md"
assert_eq "$chk_rc" "4" "대조: 앞 bash 펜스가 리더 모델을 넘기지 않으면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "앞 bash 펜스에 줄이 없다" "대조: 그 RED 의 사유가 등급 줄이다"

# 2) tsv 에 없는 subagent_type 펜스를 더한 사본
{ cat "$first_file"; printf '\n```\nAgent({ subagent_type: "spec-distill:zz-probe" })\n```\n'; } > "$TMPD/extra.md"
run_check "$TSV" "$first_file" "$TMPD/extra.md"
assert_eq "$chk_rc" "4" "대조: tsv 밖 subagent_type 펜스가 있으면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "zz-probe — tsv 에 없는" "대조: 그 RED 의 사유가 tsv 밖 펜스다"

# 3) tsv 에서 첫 행의 등급만 바꾼 사본(펜스 · bash 줄은 그대로)
awk -F'\t' 'BEGIN{OFS="\t"} /^#/ {print; next} !d {$3 = ($3 == "top" ? "standard" : "top"); d = 1} {print}' "$TSV" > "$TMPD/tier.tsv"
run_check "$TMPD/tier.tsv"
assert_eq "$chk_rc" "4" "대조: 기본 등급이 tsv 와 다르면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "기본 등급 주석" "대조: 그 RED 의 사유가 기본 등급 주석이다"

# 4) tsv 에서 첫 행의 판정 표지만 뒤집은 사본
awk -F'\t' 'BEGIN{OFS="\t"} /^#/ {print; next} !d {$4 = ($4 == "판정" ? "-" : "판정"); d = 1} {print}' "$TSV" > "$TMPD/judge.tsv"
run_check "$TMPD/judge.tsv"
assert_eq "$chk_rc" "4" "대조: 판정 표지가 뒤집히면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "「센 아래로 고르지 않는다」 가" "대조: 그 RED 의 사유가 바닥 문장이다"

# 5) tsv 에서 첫 행을 지운 사본 — 펜스 수와 행 수가 갈린다
awk '/^#/ {print; next} !d {d = 1; next} {print}' "$TSV" > "$TMPD/short.tsv"
run_check "$TMPD/short.tsv"
assert_eq "$chk_rc" "4" "대조: 행이 하나 빠지면 RED"
assert_contains "$(cat "$TMPD/out.txt")" "tsv 에 없는 subagent_type 펜스" "대조: 그 RED 의 사유가 tsv 밖 펜스다"

# mutate <원본> <subagent_type> <모드> <출력> — 그 자리 펜스 하나만 바꾼 사본을 쓴다.
cat > "$TMPD/mutate.py" <<'PY'
import sys
path, sub, mode, out = sys.argv[1:5]
with open(path, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
at = next(i for i, l in enumerate(lines) if '"%s"' % sub in l)
end = next(i for i in range(at, len(lines)) if lines[i].strip().startswith("```"))
model_at = next(i for i in range(at, end) if lines[i].strip().startswith("model:"))
ind = lines[model_at][:len(lines[model_at]) - len(lines[model_at].lstrip())]
if mode == "extra-model":      # 자리표 줄은 그대로 두고 model 줄을 하나 더
    lines.insert(model_at + 1, ind + 'model: "<다른 값>",')
elif mode == "literal-model":  # 자리표 대신 글자 값
    lines[model_at] = ind + 'model: "<글자 값>",'
elif mode == "no-effort":
    del lines[next(i for i in range(at, end) if lines[i].strip().startswith("effort:"))]
elif mode == "no-mark":        # 펜스에서 `[모델 등급] ` 머리만
    k = next(i for i in range(at, end) if "[모델 등급] " in lines[i])
    lines[k] = lines[k].replace("[모델 등급] ", "")
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
PY
mutate() { PYTHONDONTWRITEBYTECODE=1 python3 "$TMPD/mutate.py" "$@"; }

# 6) 틈 1 — 자리표 줄은 그대로 두고 model 줄을 하나 더 둔 사본 · model 값을 글자로 바꾼 사본
mutate "$first_file" "$first_sub" extra-model "$TMPD/extra-model.md"
run_check "$TSV" "$first_file" "$TMPD/extra-model.md"
assert_eq "$chk_rc" "4" "대조: model 줄이 둘이면 RED"
assert_contains "$(cat "$TMPD/out.txt")" '`model` 칸 줄이 2개' "대조: 그 RED 의 사유가 model 칸 줄 수다"
mutate "$first_file" "$first_sub" literal-model "$TMPD/literal-model.md"
run_check "$TSV" "$first_file" "$TMPD/literal-model.md"
assert_eq "$chk_rc" "4" "대조: model 값이 tier_line 자리표가 아니면 RED"
assert_contains "$(cat "$TMPD/out.txt")" '`model` 칸의 값이 tier_line 자리표가 아니다' "대조: 그 RED 의 사유가 model 칸 값이다"

# 7) 틈 2 — 따옴표 없는 subagent_type 펜스를 더한 사본
{ cat "$first_file"; printf '\n```\nAgent({\n  subagent_type: spec-distill:zz-bare,\n})\n```\n'; } > "$TMPD/bare.md"
run_check "$TSV" "$first_file" "$TMPD/bare.md"
assert_eq "$chk_rc" "4" "대조: 따옴표 없는 tsv 밖 subagent_type 펜스도 RED"
assert_contains "$(cat "$TMPD/out.txt")" "spec-distill:zz-bare — tsv 에 없는" "대조: 그 RED 의 사유가 따옴표 없는 그 펜스다"

# 8) 통합 리뷰어 자리 — merge-prep.md 펜스에서 `[모델 등급] ` 머리만 지운 사본
mp_file="plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
mutate "$mp_file" "spec-distill:integration-reviewer" no-mark "$TMPD/no-mark.md"
run_check "$TSV" "$mp_file" "$TMPD/no-mark.md"
assert_eq "$chk_rc" "4" "대조: merge-prep.md 펜스에서 [모델 등급] 머리를 지운 사본은 RED"
assert_contains "$(cat "$TMPD/out.txt")" "「[모델 등급] 」 가 없다" "대조: 그 RED 의 사유가 [모델 등급] 머리다"

# 9) qg 자리 — 보안 리뷰어 펜스의 effort 줄을 지운 사본
qg_file="plugins/quality-gates/skills/quality-pipeline/references/reviewers.md"
# 없음 확인은 본문과 단계 파일, 그 펜스가 부르는 셸 스크립트 전부에서 본다.
qg_all() { cat plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/skills/quality-pipeline/references/*.md plugins/quality-gates/references/*.md plugins/quality-gates/scripts/*.sh; }
QG_ALL="$(qg_all)" || no "quality-pipeline 의 글이나 셸 스크립트를 다 읽지 못했다"
mutate "$qg_file" "quality-gates:security-reviewer" no-effort "$TMPD/qg-no-effort.md"
run_check "$TSV" "$qg_file" "$TMPD/qg-no-effort.md"
assert_eq "$chk_rc" "4" "대조(qg): 보안 리뷰어 펜스의 effort 줄을 지운 사본은 RED"
assert_grep "$(cat "$TMPD/out.txt")" 'security-reviewer — Agent\( 뒤 `effort` 칸 줄이 0개' "대조(qg): 그 RED 의 사유가 보안 리뷰어 자리의 effort 칸이다"

# ── qg 단언 — 리뷰어 모델 알림 줄 · 외부 리뷰어 문장 · README ─────────────────────
note "── qg: 리뷰어 모델 알림 줄 (Step 3 첫 펜스를 실제로 돌린다)"
S3F="$TMPD/s3-fence.sh"
awk '/^### Step 3 — reviewers$/{s=1;next} s&&/^```bash$/{f=1;next} f&&/^```$/{exit} f' "$qg_file" > "$S3F"
models_sh="plugins/quality-gates/scripts/reviewer_models.sh"
assert_grep "$(cat "$S3F")" '^"\$QG/scripts/reviewer_models\.sh" --leader "<리더 모델>" --named "" --for ""$' "Step 3 첫 펜스가 리뷰어 모델 스크립트에 리더 모델을 넘긴다"
assert_grep "$(cat "$models_sh")" '^tier_line="\$\(python3 "\$HERE/model_tier\.py" tier strong --leader "\$LEADER" 2>/dev/null\)"' "그 스크립트가 등급 모듈로 센 등급을 묻는다"
assert_not_grep "$QG_ALL" 'CLAUDE_CODE_SUBAGENT_MODEL' "quality-pipeline 이 CLAUDE_CODE_SUBAGENT_MODEL 을 읽지 않는다"
G="$TMPD/repo"; mkdir -p "$G" "$TMPD/cfg-ok" "$TMPD/cfg-bad"
git init -q "$G"
printf -- '---\nmodel_strong: zz-not-a-model\n---\n' > "$TMPD/cfg-bad/devbrew.md"
want="$(cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/cfg-ok" PYTHONDONTWRITEBYTECODE=1 python3 "$ROOT/plugins/quality-gates/scripts/model_tier.py" tier strong 2>/dev/null)"
[ -n "$want" ] && ok "등급 모듈이 센 등급 값을 냈다($want)" || no "등급 모듈이 센 등급 값을 내지 않았다 — 아래 알림 줄 단언이 공허하다"
ok_line="$(cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/cfg-ok" CLAUDE_PLUGIN_ROOT="$ROOT/plugins/quality-gates" PYTHONDONTWRITEBYTECODE=1 bash "$S3F" 2>/dev/null | grep '리뷰어 모델:')"
assert_eq "$(printf '%s\n' "$ok_line" | grep -c .)" "1" "알림 줄은 한 줄이다"
assert_contains "$ok_line" "> [quality-gates] 리뷰어 모델: ${want%% *} · 추론 강도 ${want#* }(등급 센(strong) · 값의 출처: " "알림 줄이 등급 모듈의 모델 · 추론 강도와 출처를 보인다"
bad_line="$(cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/cfg-bad" CLAUDE_PLUGIN_ROOT="$ROOT/plugins/quality-gates" PYTHONDONTWRITEBYTECODE=1 bash "$S3F" 2>/dev/null | grep '리뷰어 모델:')"
assert_contains "$bad_line" "> [quality-gates] 리뷰어 모델: agent 정의에 적힌 모델, 없으면 하위 agent 기본 모델 설정이나 세션 모델(설정을 읽지 못함 — " "설정을 읽지 못하면 agent 정의에 적힌 모델, 없으면 하위 agent 기본 모델 설정이나 세션 모델이라고 알린다"
assert_contains "$bad_line" "zz-not-a-model" "그 알림 줄이 등급 모듈의 사유를 싣는다"

# 리더 모델보다 높아 낮춘 값과 그 줄이 알림에 보인다(leader-model-cap AC4). 자리표는 모델이 채우는 자리라 여기서 opus 로 채운다.
mkdir -p "$TMPD/cfg-high"
printf -- '---\nmodel_strong: fable\n---\n' > "$TMPD/cfg-high/devbrew.md"
sed 's/<리더 모델>/opus/g' "$S3F" > "$TMPD/s3-opus.sh"
s3_opus() { (cd "$G" && CLAUDE_CONFIG_DIR="$1" CLAUDE_PLUGIN_ROOT="$ROOT/plugins/quality-gates" PYTHONDONTWRITEBYTECODE=1 bash "$TMPD/s3-opus.sh" 2>/dev/null); }
cap_out="$(s3_opus "$TMPD/cfg-high")"
assert_contains "$cap_out" "> [quality-gates] 리뷰어 모델: opus · " "리더 모델보다 높으면 알림 줄이 낮춘 모델을 보인다"
assert_contains "$cap_out" "> [quality-gates] 리더 모델보다 높아 낮췄다: fable → opus(리더 모델 opus)" "낮췄다는 줄을 사용자에게 보인다"
same_out="$(s3_opus "$TMPD/cfg-ok")"
assert_contains "$same_out" "리뷰어 모델: ${want%% *}" "대조: 낮출 것이 없어도 알림 줄은 나온다"
assert_not_contains "$same_out" "리더 모델보다 높아" "대조: 낮추지 않았으면 그 줄이 없다"
bad_opus="$(s3_opus "$TMPD/cfg-bad")"
assert_contains "$bad_opus" "> [quality-gates] 리뷰어 모델: opus · 추론 강도 high(등급 센(strong) · 값의 출처: " "설정을 읽지 못해도 리더가 Opus 면 알림 줄이 Opus 를 보인다"
assert_contains "$(printf '%s\n' "$bad_opus" | grep -F '> [quality-gates] 리더 모델로 띄운다: ')" "zz-not-a-model" "그 줄이 설정의 무엇이 틀렸는지 함께 보인다"
# 사용자가 말한 모델 — 실제로 띄우는 모델을 알리고, 낮췄다고 하지 않는다
sed '/reviewer_models\.sh/s/--named ""/--named "fable"/' "$TMPD/s3-opus.sh" > "$TMPD/s3-named.sh"
cmp -s "$TMPD/s3-opus.sh" "$TMPD/s3-named.sh" && no "펜스에 --named 칸이 없다 — 아래 판정이 공허하다" || ok "펜스의 --named 칸을 채웠다"
s3_run() { (cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/$2" CLAUDE_PLUGIN_ROOT="$ROOT/plugins/quality-gates" PYTHONDONTWRITEBYTECODE=1 bash "$TMPD/$1" 2>/dev/null | grep '^> '); }
named_out="$(s3_run s3-named.sh cfg-high)"
assert_contains "$named_out" "> [quality-gates] 리뷰어 모델: fable · 추론 강도 high(사용자가 말함" "사용자가 말한 모델을 알린다"
assert_not_contains "$named_out" "낮췄다" "사용자가 말한 모델로 띄우면 낮췄다고 하지 않는다"
assert_not_contains "$named_out" "그 밖의 리뷰어" "모든 리뷰어에 말했으면 나머지 줄이 없다"
# 일부 리뷰어에만 말했다 — 나머지는 등급 표대로 돌고, 그 모델과 낮춘 줄이 그대로 보인다
sed '/reviewer_models\.sh/s/--for ""/--for "security-reviewer"/' "$TMPD/s3-named.sh" > "$TMPD/s3-some.sh"
cmp -s "$TMPD/s3-named.sh" "$TMPD/s3-some.sh" && no "펜스에 --for 칸이 없다 — 아래 판정이 공허하다" || ok "펜스의 --for 칸을 채웠다"
some_out="$(s3_run s3-some.sh cfg-high)"
assert_contains "$some_out" "리뷰어 모델: fable · 추론 강도 high(사용자가 말함 — security-reviewer)" "말한 모델을 그 리뷰어 이름과 함께 알린다"
assert_contains "$some_out" "> [quality-gates] 그 밖의 리뷰어 모델: opus · " "나머지 리뷰어가 도는 모델을 따로 알린다"
assert_contains "$some_out" "> [quality-gates] 리더 모델보다 높아 낮췄다: fable → opus" "나머지 리뷰어를 낮췄다는 줄이 남는다"
# 설정을 읽지 못한 까닭은 말한 모델이 있어도 사라지지 않는다 — 리더가 Opus(모듈이 값을 냄) · Fable(내지 못함)
sed 's/--leader "opus"/--leader "fable"/g' "$TMPD/s3-named.sh" > "$TMPD/s3-named-fable.sh"
cmp -s "$TMPD/s3-named.sh" "$TMPD/s3-named-fable.sh" && no "리더를 fable 로 바꾸지 못했다 — 아래 판정이 공허하다" || ok "리더를 fable 로 바꿨다"
for s in s3-named.sh s3-named-fable.sh s3-some.sh; do
  assert_contains "$(s3_run "$s" cfg-bad)" "zz-not-a-model" "$s: 설정의 무엇이 틀렸는지 보인다"
done
assert_not_contains "$(s3_run s3-named.sh cfg-bad)" "opus 를 낸다" "모든 리뷰어에 말했으면 opus 로 띄운다고 하지 않는다"

# #416-12 — 해결자가 없는 설치본(등급 모듈만 있는 폴더)은 알림 줄에 「다시 설치」 를 싣고, 형제가 갖춰진 폴더는 싣지 않는다.
mkdir -p "$TMPD/qg-broken/scripts" "$TMPD/qg-full/scripts"
cp -L "$ROOT/plugins/quality-gates/scripts/model_tier.py" "$ROOT/$models_sh" "$TMPD/qg-broken/scripts/"
for f in reviewer_models.sh model_tier.py repo_defaults.py legacy_names.py roadmap_model.py section6.py brief_body.py team_layout.py plugin_tag.py; do
  cp -L "$ROOT/plugins/quality-gates/scripts/$f" "$TMPD/qg-full/scripts/"
done
broken_line="$(cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/cfg-ok" CLAUDE_PLUGIN_ROOT="$TMPD/qg-broken" PYTHONDONTWRITEBYTECODE=1 bash "$S3F" 2>/dev/null | grep '리뷰어 모델:')"
assert_contains "$broken_line" "플러그인을 다시 설치하면 고쳐진다" "해결자가 없는 설치본의 알림 줄이 다시 설치를 알린다"
full_line="$(cd "$G" && CLAUDE_CONFIG_DIR="$TMPD/cfg-ok" CLAUDE_PLUGIN_ROOT="$TMPD/qg-full" PYTHONDONTWRITEBYTECODE=1 bash "$S3F" 2>/dev/null | grep '리뷰어 모델:')"
assert_contains "$full_line" "리뷰어 모델: ${want%% *}" "대조: 형제가 갖춰진 설치본의 알림 줄은 등급 모듈의 모델을 보인다"
assert_not_contains "$full_line" "다시 설치" "대조: 그 줄에 다시 설치가 없다"

note "── qg: 리뷰어 모델 스크립트를 직접 부른다"
models() { (cd "$G${3:+/$3}" && CLAUDE_CONFIG_DIR="$TMPD/$1" PYTHONDONTWRITEBYTECODE=1 bash "$ROOT/$models_sh" ${2:+--leader "$2"} "${@:4}" 2>&1); }
plain_out="$(s3_run s3-opus.sh cfg-high)"
assert_eq "$(printf '%s\n' "$plain_out" | grep -c .)" "2" "대조: 펜스의 알림 줄은 모델 줄과 낮췄다는 줄 둘이다"
assert_eq "$(models cfg-high opus "")" "$plain_out" "--named 를 주지 않으면 빈 값을 준 것과 같다"
assert_eq "$(models cfg-high opus "" --named "" --for security-reviewer)" "$plain_out" "말한 모델이 없으면 --for 는 아무 일도 하지 않는다"
assert_eq "$(models cfg-high opus "" --named fable)" "$named_out" "--for 를 주지 않으면 모든 리뷰어에 말한 것이다"
mkdir -p "$G/sub/deep"; before="$(cd "$G" && find . -path ./.git -prune -o -print | sort)"
assert_eq "$(models cfg-high opus sub/deep)" "$plain_out" "하위 폴더에서 불러도 같은 줄이다"
assert_eq "$(cd "$G" && find . -path ./.git -prune -o -print | sort)" "$before" "레포에 아무것도 만들지 않는다"
for bad in "|" "opus|--named" "opus|--for x" "opus|--named fable --for" "opus|--named fable --who x" "opus|--model x"; do
  # shellcheck disable=SC2086
  bad_out="$(models cfg-high "${bad%%|*}" "" ${bad#*|})"; bad_rc=$?
  assert_eq "$bad_rc:$(printf '%s\n' "$bad_out" | grep -c .)" "2:1" "사용법(${bad}): 2 로 끝나고 한 줄만 낸다"
  assert_contains "$bad_out" "사용: reviewer_models.sh --leader <모델>" "사용법(${bad}): 쓰는 법을 보인다"
done

note "── 등급 모듈을 부르는 모든 자리가 리더 모델을 넘긴다(leader-model-cap AC5)"
# 펜스만이 아니라 글 속의 명령(넘김 글 · 지휘 지침)도 센다. 부르는 말 뒤 같은 줄 90자 안에 --leader 가 있어야 한다.
cat > "$TMPD/leader.py" <<'PY'
import re
import sys
n = 0
bad = []
for path in open(sys.argv[1], encoding="utf-8").read().split():
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        for m in re.finditer(r'model_tier\.py"? tier', line):
            n += 1
            if "--leader" not in line[m.end():m.end() + 90]:
                bad.append("%s:%d" % (path, i))
print("calls=%d" % n)
for b in bad:
    print("  ✗ 리더 모델을 넘기지 않는다 — " + b)
sys.exit(4 if bad else 0)
PY
{ cat "$TMPD/scan.txt"; echo "$models_sh"; } > "$TMPD/scan-leader.txt"   # 펜스에서 스크립트로 옮긴 부름도 센다
assert_eq "$(grep -v '^ *#' "$models_sh" | grep -c 'model_tier\.py" tier')" "2" "옮긴 부름 둘이 그 스크립트에 있다"
ld_rc=0; ld_out="$(PYTHONDONTWRITEBYTECODE=1 python3 "$TMPD/leader.py" "$TMPD/scan-leader.txt")" || ld_rc=$?
note "$ld_out"
assert_eq "$ld_rc" "0" "등급 모듈을 부르는 자리가 모두 --leader 를 넘긴다"
[ "$(printf '%s\n' "$ld_out" | sed -n 's/^calls=//p')" -gt "$n_rows" ] && ok "센 자리가 dispatch 펜스보다 많다(글 속의 명령도 셌다)" || no "글 속의 명령을 세지 못했다 — 위 판정이 공허하다"
sed 's/ --leader "<리더 모델>"//' plugins/spec-distill/references/conductor-dispatch.md > "$TMPD/cd-no-leader.md"
printf '%s\n' "$TMPD/cd-no-leader.md" > "$TMPD/scan-one.txt"
ld_rc=0; PYTHONDONTWRITEBYTECODE=1 python3 "$TMPD/leader.py" "$TMPD/scan-one.txt" > "$TMPD/ld.txt" || ld_rc=$?
assert_eq "$ld_rc" "4" "대조: 글 속의 명령에서 --leader 를 지우면 RED"

assert_contains "$(grep -F '리뷰어 모델 알림 줄은 늘 찍는다' "$qg_file")" '리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)' "등급을 옮긴 자리에서 낮췄을 때도 그 줄을 보이라고 한다"

note "── 규칙 문서: 리더보다 높은 모델(leader-model-cap AC8)"
assert_contains "$(cat docs/plugin-authoring.md)" '리더의 모델보다 높으면 리더의 모델로 낮춘다' "plugin-authoring 이 리더보다 높은 모델을 낮추라고 한다"
assert_contains "$(cat docs/plugin-authoring.md)" '`--leader`' "plugin-authoring 이 띄우는 자리에 --leader 를 넘기라고 한다"

note "── qg: 외부 리뷰어 문장 · README"
assert_not_contains "$QG_ALL" 'Do not thread a' "외부 dispatch 에 모델을 싣지 말라는 옛 문장이 없다"
assert_contains "$(cat "$qg_file")" '외부 리뷰어에도 등급 모듈의 모델 · 추론 강도를 싣는다 — 그 플러그인 정의의 `model:` 을 호출 인자가 덮는다' "외부 리뷰어에도 등급 모듈의 값을 싣는다"
QGR="$(cat plugins/quality-gates/README.md)"
assert_not_contains "$QGR" 'CLAUDE_CODE_SUBAGENT_MODEL' "README 가 CLAUDE_CODE_SUBAGENT_MODEL 을 권하지 않는다"
assert_contains "$QGR" 'Claude Code 설정 폴더의 `devbrew.md`' "README 가 사용자 설정 파일 자리를 안내한다"
assert_contains "$QGR" '레포 루트의 `.devbrew.md`' "README 가 레포 설정 파일 자리를 안내한다"
assert_contains "$QGR" '사용자 설정 파일은 agent 도 고칠 수 있다 — 실제 리뷰어 모델은 위 알림 줄과 대시보드로 본다' "README 가 받아들인 위험을 한 줄로 밝힌다"

note "── codex_profile 경고를 보이라는 지침"
# codex 를 부르는 자리는 모두 codex_review.py 의 표준 오류를 모두 보인다(codex_profile 줄도 거기로 나온다)
assert_contains "$(cat shared/codex/codex-review.md)" '표준 오류에 나온 줄은 성공했을 때도 네가 사용자에게 전한다' "codex-review.md 가 표준 오류를 보이라고 한다"
finish

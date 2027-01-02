#!/usr/bin/env bash
# team 형식 생성기 끝에서 끝 — 원자료 사본(`roadmap_write.py original`) · team 나무 검사(`team_layout.py check`) (R1 AC3–AC5).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_team_write.sh
set -u
export PYTHONDONTWRITEBYTECODE=1 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SD="$ROOT/plugins/spec-distill"
S="$SD/scripts"
RW="$S/roadmap_write.py"
RS="$S/roadmap_status.py"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
T="$(cd "$T" && pwd -P)" || exit 1   # TMPDIR 가 / 로 끝나거나 링크를 거치면(macOS 기본은 둘 다 그렇다) 스크립트가 내는 경로와 글자가 다르다. 겹친 / 를 없애고 링크도 푼다
trap 'chmod -R u+rwX "$T" 2>/dev/null; rm -rf "$T"' EXIT   # 읽을 수 없게 둔 파일 · 폴더가 남아 있어도 지운다
W="$T/repo"
g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false -c init.defaultBranch=main "$@"; }
tree_of() { (cd "$1" && find . -type f | LC_ALL=C sort); }
assert_file_has() {  # assert_file_has <파일> <고정 문자열> <라벨>
  if grep -qF -- "$2" "$1" 2>/dev/null; then ok "$3"; else no "$3 — 없음: $2"; fi
}
markers() { grep -c '^<!-- 출처: ' "$1"; }   # markers <original.md> — 구간 출처 줄 수
marker_heads() {  # marker_heads <original.md> — 출처 줄에서 커밋과 줄 범위를 떼고 경로 · 절 이름만 남긴다
  grep '^<!-- 출처: ' "$1" | sed 's/@[0-9a-f]*//; s/ · [0-9]*–[0-9]*행 · [0-9]*줄//'
}

# sections_match 의 몸 — original.md 를 이 테스트가 따로 읽어(구현의 파서를 쓰지 않는다) 구간마다 출처의 그 줄들과 견준다
cat > "$T/sections_match.py" <<'PY'
import re, subprocess, sys
path, repo = sys.argv[1], sys.argv[2]
MARK = re.compile(r"<!-- 출처: (.+)@([0-9a-f]{40}) · (원문|질문 전체|사용자 원문) · ([0-9]+)–([0-9]+)행 · ([0-9]+)줄(?: · .+)? -->")
data = open(path, "rb").read()
lines = [l + b"\n" for l in data.split(b"\n")]
lines[-1] = lines[-1][:-1]
if not lines[-1]:
    lines.pop()
i, seen = 0, 0
while i < len(lines):
    m = MARK.fullmatch(lines[i].decode("utf-8", "replace").rstrip("\n"))
    if not m:
        sys.exit(print("%d행이 출처 줄이 아니다: %r" % (i + 1, lines[i][:80])))
    src, commit, label, first, last, n = m.group(1), m.group(2), m.group(3), int(m.group(4)), int(m.group(5)), int(m.group(6))
    body = lines[i + 1:i + 1 + n]
    p = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (commit, src)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    want = [l + b"\n" for l in p.stdout.split(b"\n")]
    want[-1] = want[-1][:-1]
    want = want[first - 1:last]
    if p.returncode or last - first + 1 != n or len(body) != n or body != want:
        sys.exit(print("%d행 구간(%s · %s %d–%d행)이 출처와 바이트가 다르다" % (i + 1, src, label, first, last)))
    i, seen = i + 1 + n, seen + 1
print("ok" if seen else "구간이 없다")
PY
sections_match() { python3 "$T/sections_match.py" "${1:-$O}" "$W"; }   # sections_match [<original.md>] — ok 또는 첫 어긋남

# ── 픽스처: framing seed · audit, 인터뷰 brief · audit · 상태 파일 (이 파일만의 글) ─────────────
mkdir -p "$W/docs/iv"
cat > "$W/docs/iv/t-seed-interview.md" <<'MD'
---
type: interview-seed
next_phase: spec-distill:context-build
audit_file: t-seed-interview.audit.md
---

팀 폴더 하나에 역할 문서를 두고 과제마다 의도 파일을 먼저 쓰게 하고 싶다.
MD
cat > "$W/docs/iv/t-seed-interview.audit.md" <<'MD'
---
type: interview-seed-audit
seed: t-seed-interview.md
---

# 틀잡기 감사

## 1. 원문

> 팀 폴더를 하나 두고 역할마다 문서를 둔다.
## 목표 / ## 지시 원문
> 위 줄도 사용자가 붙여 넣은 글이다.

## 2. 질문 전체

- 질문 — 역할 이름을 무엇으로? 고른 답: devbrew 말로

## 3. 긴 초안

초안 단락 하나.
MD
cat > "$W/docs/iv/t-brief-interview.md" <<'MD'
---
type: interview-brief
user_sourced_items:
  - id: C1
    statement: "팀 폴더 하나"
  - id: D2
    statement: "역할 문서 넷"
---

# 팀 픽스처 brief

## 0. 한눈에

**결정 목록**

- OQ1 [열림] — 과제 폴더 이름 짓기

## 1. Goal · Non-goal

- Goal: 팀 폴더를 세운다.
- Non-goal: 배포 자동화.

## 2. 제약

- 🗣 confirmed **C1** — 팀 폴더 하나 ⟨S1⟩
- ☑ confirmed **D2** — 역할 문서 넷 ⟨S2⟩

## 3. Open Questions

- OQ1: 과제 폴더 이름 짓기

## 4. External Landscape

- 바깥 사례 하나 «ext-a» — [취함] [→ OQ1]

## 5. 기각 · Blind Spots

- 기각 — 폴더를 역할마다 따로 — verdict: kept — ST1 — 부착 1/1
- 위험 K1 — 숨은 가정: 팀 이름이 역할 이름과 겹친다 — 근거 약함
- 위험 — 사실 | 레포 사실 하나 — RC1 (s/t.py) [RC1 → OQ1]

## 6. 사용자 원문

- **S1** 🗣 최초 요청:
  > 팀 폴더를 만들어 달라

## 7. Next Action

다음 걸음.
MD
cat > "$W/docs/iv/t-brief-interview.audit.md" <<'MD'
# 인터뷰 감사

## 6. 사용자 원문

- **S2** 🗣 발화 (round 1):
  > 둘째 말
- **S3** ☑ 선택 (round 2):
  > 셋째 말
MD
printf -- '---\ntype: interview-state\nseed: docs/iv/t-seed-interview.md\nphase: 1\n---\n' > "$W/docs/iv/t-brief-interview.state.md"
# 상태 파일의 seed 가 「없음」 인 짝(u) · 다른 framing audit · CRLF 로 커밋한 brief(v) · 끝 줄바꿈 없는 audit(w)
cp "$W/docs/iv/t-brief-interview.md" "$W/docs/iv/u-brief-interview.md"
cp "$W/docs/iv/t-brief-interview.audit.md" "$W/docs/iv/u-brief-interview.audit.md"
printf -- '---\ntype: interview-state\nseed: 없음\n---\n' > "$W/docs/iv/u-brief-interview.state.md"
cp "$W/docs/iv/t-seed-interview.audit.md" "$W/docs/iv/other-seed-interview.audit.md"
sed 's/^type: interview-seed-audit$/type: interview-brief/' "$W/docs/iv/t-seed-interview.audit.md" > "$W/docs/iv/typed-seed-interview.audit.md"   # 세 절은 있고 type 만 다르다
awk '{printf "%s\r\n", $0}' "$W/docs/iv/t-brief-interview.md" > "$W/docs/iv/v-brief-interview.md"
cp "$W/docs/iv/t-brief-interview.audit.md" "$W/docs/iv/v-brief-interview.audit.md"
cp "$W/docs/iv/u-brief-interview.state.md" "$W/docs/iv/v-brief-interview.state.md"
cp "$W/docs/iv/t-brief-interview.md" "$W/docs/iv/w-brief-interview.md"
printf -- '# 감사\n\n## 6. 사용자 원문\n\n- **S2** 🗣 발화 (round 1):\n  > 끝 줄바꿈이 없는 말' > "$W/docs/iv/w-brief-interview.audit.md"
cp "$W/docs/iv/u-brief-interview.state.md" "$W/docs/iv/w-brief-interview.state.md"

git init -q --bare -b main "$T/origin.git"
git init -q -b main "$W"
g remote add origin "$T/origin.git"
g add -- docs && g commit -qm fixtures && g push -q origin main && g fetch -q origin
g remote set-head origin main
RD="$(cd "$W" && python3 "$S/repo_defaults.py" get roadmaps_dir 2>/dev/null)"
[ -n "$RD" ] && ok "로드맵 폴더를 해결자에서 얻었다(${RD})" || no "로드맵 폴더를 해결자에서 얻지 못했다"

orig() { (cd "$W" && python3 "$RW" original --brief docs/iv/t-brief-interview.md --out "${RD}t1" "$@") > "$T/out.txt" 2>&1; echo $?; }
check() { (cd "$W" && python3 "$S/team_layout.py" check --roadmap "${RD}t1/roadmap.md" "$@") > "$T/chk.txt" 2>&1; echo $?; }
orig_b() {  # orig_b <brief 레포 상대> <팀 이름> [인자…] — 다른 brief · 다른 팀 폴더로 original 을 부르고 rc 를 echo 한다
  local b="$1" t="$2"; shift 2
  (cd "$W" && python3 "$RW" original --brief "$b" --out "${RD}${t}" "$@") > "$T/out.txt" 2>&1; echo $?
}
O="$W/${RD}t1/intent/original.md"

# ── original: 원자료 사본 (AC5) ──────────────────────────────────────────────
assert_eq "$(orig)" "0" "original: rc 0"
assert_eq "$(grep -c '^<!-- 출처: ' "$O")" "4" "original: 구간 넷(원문 · 질문 전체 · brief §6 · audit §6)"
assert_grep "$(head -n 1 "$O")" '^<!-- 출처: docs/iv/t-seed-interview\.audit\.md@[0-9a-f]{40} · 원문 · [0-9]+–[0-9]+행 · [0-9]+줄 -->$' "AC5: 첫 줄이 구간의 출처 줄이다(파일 머리가 따로 없다)"
assert_file_has "$O" "## 목표 / ## 지시 원문" "Review Focus 1: 원문 절 안의 제목 꼴 줄까지 옮겼다"
assert_eq "$(sections_match)" "ok" "AC5: 옮긴 구간이 출처와 바이트가 같다"
cp "$O" "$T/o1"; assert_eq "$(orig)" "0" "original 다시: rc 0"; cmp -s "$O" "$T/o1" && ok "다시 불러도 바이트가 같다" || no "다시 부르니 바뀌었다"
assert_eq "$(marker_heads "$O")" \
  "$(printf '%s\n' '<!-- 출처: docs/iv/t-seed-interview.audit.md · 원문 -->' '<!-- 출처: docs/iv/t-seed-interview.audit.md · 질문 전체 -->' \
     '<!-- 출처: docs/iv/t-brief-interview.md · 사용자 원문 · framing docs/iv/t-seed-interview.audit.md -->' '<!-- 출처: docs/iv/t-brief-interview.audit.md · 사용자 원문 -->')" \
  "구간 순서: framing 원문 · framing 질문 전체 · brief · audit"
# ── 출처 줄의 짝 표지 (b18) ───────────────────────────────────────────────────
assert_grep "$(marker_heads "$O" | grep 't-brief-interview\.md · 사용자 원문')" ' · framing docs/iv/t-seed-interview\.audit\.md -->$' "AC5 짝 표지: framing 을 찾은 사본의 brief 구간 출처 줄에 표지가 있다"
cat > "$T/fp.py" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import team_files, team_write
scene = sys.argv[2]
F, B, OB = "docs/iv/f.audit.md", "docs/iv/b.md", "docs/iv/other.md"
SHA = "a" * 40
def sec(src, label, note=""):
    return team_files.marker_line(src, SHA, label, 1, 1, note) + "\n" + "본문\n"
mark = "framing " + F
parts = {
    "marked-apart": [sec(F, "원문"), sec(F, "질문 전체"), sec(OB, "사용자 원문"), sec(B, "사용자 원문", mark)],
    "unmarked-apart": [sec(F, "원문"), sec(F, "질문 전체"), sec(OB, "사용자 원문"), sec(B, "사용자 원문")],
    "unmarked-adjacent": [sec(F, "원문"), sec(F, "질문 전체"), sec(B, "사용자 원문")],
    "marked-missing": [sec(OB, "사용자 원문"), sec(B, "사용자 원문", mark)],
}[scene]
print(team_write.framing_pair("".join(parts).encode("utf-8"), B))
PY
assert_eq "$(python3 -I "$T/fp.py" "$S" marked-apart)" "docs/iv/f.audit.md" "AC5 짝 표지: 차례가 떨어져 있어도 표지로 짝을 찾는다"
assert_eq "$(python3 -I "$T/fp.py" "$S" unmarked-apart)" "None" "AC5 옛 사본: 표지가 없으면 지금 차례 규칙(떨어지면 짝이 아니다)"
assert_eq "$(python3 -I "$T/fp.py" "$S" unmarked-adjacent)" "docs/iv/f.audit.md" "AC5 옛 사본: 표지 없는 바로 앞 짝은 그대로 짝이다"
assert_eq "$(python3 -I "$T/fp.py" "$S" marked-missing)" "None" "AC5 짝 표지: 표지가 가리키는 구간이 사본에 없으면 짝이 아니다"
assert_eq "$(grep -c '^## 3\. 긴 초안' "$O")" "0" "질문 전체 구간은 긴 초안 절 앞에서 끝난다"
assert_file_has "$O" "## 2. 질문 전체" "질문 전체 구간은 그 절 머리부터다"
assert_eq "$(tree_of "$W/${RD}t1")" "$(printf './.gitattributes\n./intent/original.md')" "original 은 original.md 와 .gitattributes 만 만든다"
assert_eq "$(g status --porcelain -- docs/iv)" "" "original 은 출처 파일을 건드리지 않는다"

# ── 커밋되지 않은 출처 (Review Focus 2) ─────────────────────────────────────────
printf -- '- **S4** 🗣 발화 (round 3):\n  > 넷째 말\n' >> "$W/docs/iv/t-brief-interview.audit.md"   # §6 끝에 닿게 픽스처를 짠다
assert_eq "$(orig)" "1" "커밋 안 된 출처: 옮기지 않는다"
assert_contains "$(cat "$T/out.txt")" "먼저 커밋" "커밋 안 된 출처: 할 일을 말한다"
cmp -s "$O" "$T/o1" && ok "커밋 안 된 출처: 파일 그대로" || no "커밋 안 된 출처인데 파일이 바뀌었다"
g add -- docs/iv && g commit -qm s4
assert_eq "$(orig)" "0" "커밋 뒤: rc 0"
head -c "$(wc -c < "$T/o1")" "$O" | cmp -s - "$T/o1" && ok "AC5: 새 구간을 붙여도 앞 바이트가 그대로다" || no "앞 줄이 바뀌었다"
assert_eq "$(grep -c '^<!-- 출처: ' "$O")" "5" "늘어난 꼬리만 새 구간 하나"
assert_eq "$(tail -n 3 "$O" | head -n 1 | sed 's/@[0-9a-f]*//')" "<!-- 출처: docs/iv/t-brief-interview.audit.md · 사용자 원문 · 9–10행 · 2줄 -->" "꼬리 구간은 audit 의 새 두 줄(9–10행)이다"
assert_eq "$(sections_match)" "ok" "AC5: 늘어난 꼬리 구간도 출처와 바이트가 같다"
cp "$O" "$T/o5"
mkdir -p "$W/docs/nc"
cp "$W/docs/iv/u-brief-interview.md" "$W/docs/nc/x-brief-interview.md"
cp "$W/docs/iv/u-brief-interview.audit.md" "$W/docs/nc/x-brief-interview.audit.md"
assert_eq "$(orig_b docs/nc/x-brief-interview.md t8)" "1" "추적되지 않는 출처: 옮기지 않는다"
assert_contains "$(cat "$T/out.txt")" "먼저 커밋" "추적되지 않는 출처: 할 일을 말한다"
[ ! -e "$W/${RD}t8" ] && ok "추적되지 않는 출처: 팀 폴더를 만들지 않았다" || no "추적되지 않는 출처인데 팀 폴더가 생겼다"

# ── framing audit 를 찾는 세 길 ────────────────────────────────────────────
# 상태 파일의 seed 가 「없음」 이고 --framing-audit 도 없으면 brief 쪽 구간만, 출처 줄 끝에 그 사실
assert_eq "$(orig_b docs/iv/u-brief-interview.md t2)" "0" "framing 없음: rc 0"
O2="$W/${RD}t2/intent/original.md"
assert_eq "$(markers "$O2")" "2" "framing 없음: brief · audit 구간 둘"
assert_eq "$(grep -c '^<!-- 출처: .* · 사용자 원문 · .* · framing audit 없음 -->$' "$O2")" "2" "framing 없음: brief 쪽 구간의 출처 줄 끝이 「framing audit 없음 -->」"
assert_eq "$(sections_match "$O2")" "ok" "framing 없음: 구간이 출처와 바이트가 같다"
# --framing-audit 로 주면 그 파일의 두 절이 실린다
assert_eq "$(orig_b docs/iv/u-brief-interview.md t3 --framing-audit docs/iv/other-seed-interview.audit.md)" "0" "--framing-audit: rc 0"
O3="$W/${RD}t3/intent/original.md"
assert_eq "$(marker_heads "$O3" | sed -n 1,2p)" \
  "$(printf '%s\n' '<!-- 출처: docs/iv/other-seed-interview.audit.md · 원문 -->' '<!-- 출처: docs/iv/other-seed-interview.audit.md · 질문 전체 -->')" "--framing-audit: 그 파일의 원문 · 질문 전체 절이 먼저 실린다"
assert_eq "$(markers "$O3")" "4" "--framing-audit: 구간 넷"
assert_eq "$(grep -c 'framing audit 없음' "$O3")" "0" "--framing-audit: 「framing audit 없음」 표지가 없다"
assert_eq "$(sections_match "$O3")" "ok" "--framing-audit: 구간이 출처와 바이트가 같다"
# 상태 파일이 가리키는 audit 과 --framing-audit 이 다르면 사용법 오류, 같으면 받는다
assert_eq "$(orig_b docs/iv/t-brief-interview.md t4 --framing-audit docs/iv/other-seed-interview.audit.md)" "2" "framing 둘이 다르다: rc 2"
assert_contains "$(cat "$T/out.txt")" "t-seed-interview.audit.md" "framing 둘이 다르다: 상태 파일이 가리키는 파일을 보인다"
[ ! -e "$W/${RD}t4" ] && ok "framing 둘이 다르다: 팀 폴더를 만들지 않았다" || no "framing 둘이 다른데 팀 폴더가 생겼다"
assert_eq "$(orig --framing-audit docs/iv/t-seed-interview.audit.md)" "0" "framing 둘이 같다: rc 0(양의 짝)"
# --framing-audit 이 type: interview-seed-audit 이 아니면 쓰지 않는다(세 절이 다 있어도)
assert_grep "$(cat "$W/docs/iv/typed-seed-interview.audit.md")" '^type: interview-brief$' "픽스처: type 만 다른 framing 꼴 파일"
assert_eq "$(orig_b docs/iv/u-brief-interview.md t5 --framing-audit docs/iv/typed-seed-interview.audit.md)" "1" "framing 의 type 이 다르다: rc 1"
assert_contains "$(cat "$T/out.txt")" "intent-seed-audit" "framing 의 type 이 다르다: 기대한 type 을 말한다"
[ ! -e "$W/${RD}t5" ] && ok "framing 의 type 이 다르다: 팀 폴더를 만들지 않았다" || no "framing 의 type 이 다른데 팀 폴더가 생겼다"

# ── 줄바꿈 꼴 (Review Focus 3) ─────────────────────────────────────────────
# CRLF 로 커밋한 brief — 구간 바이트에 \r\n 이 그대로 있다
assert_eq "$(orig_b docs/iv/v-brief-interview.md t6)" "0" "CRLF 출처: rc 0"
O6="$W/${RD}t6/intent/original.md"
assert_eq "$(sections_match "$O6")" "ok" "CRLF 출처: 구간이 출처와 바이트가 같다"
assert_eq "$(grep -c $'\r$' "$O6")" "$(awk '/^## 6\./{f=1} /^## 7\./{f=0} f' "$W/docs/iv/v-brief-interview.md" | grep -c $'\r$')" "CRLF 출처: brief §6 의 줄마다 \\r\\n 이 그대로다"
[ "$(grep -c $'\r$' "$O6")" -gt 0 ] && ok "CRLF 출처: \\r 이 남은 줄이 있다(양성 대조)" || no "CRLF 출처: \\r 이 사라졌다"
assert_eq "$(grep '^<!-- 출처: ' "$O6" | grep -c $'\r$')" "0" "CRLF 출처: 출처 줄 자체는 LF 다"
# 끝 줄바꿈 없는 출처 — 옮기지 않고 그 사실을 말한다
assert_eq "$(orig_b docs/iv/w-brief-interview.md t7)" "1" "끝 줄바꿈 없는 출처: rc 1"
assert_contains "$(cat "$T/out.txt")" "끝에 줄바꿈" "끝 줄바꿈 없는 출처: 그 사실을 말한다"
[ ! -e "$W/${RD}t7" ] && ok "끝 줄바꿈 없는 출처: 팀 폴더를 만들지 않았다" || no "끝 줄바꿈 없는 출처인데 팀 폴더가 생겼다"

cmp -s "$O" "$T/o5" && [ "$(markers "$O")" = "5" ] && ok "t1 은 다음 과제(create --layout team)가 쓸 상태다(구간 다섯)" || no "t1 의 original.md 가 바뀌었다"

# ── original: 출처 판독의 두 갈래 (Task 6 리뷰에서 넘어온 것) ──────────────────────
# audit §6 구간을 빼는 것은 audit 에 발화 번호가 하나 이상 있고 그것이 모두 brief §6 에 있을 때뿐이다
printf -- '# xa 브리프\n\n## 6. 사용자 원문\n\n- **S1** 🗣 최초 요청:\n  > 가 요청\n- **S2** 🗣 발화 (round 1):\n  > 나 발화\n\n## 7. Next Action\n\n없음.\n' > "$W/docs/iv/xa-brief-interview.md"
printf -- '# xa 감사\n\n## 6. 사용자 원문\n\n- **S2** 🗣 발화 (round 1):\n  > 나 발화\n' > "$W/docs/iv/xa-brief-interview.audit.md"
cp "$W/docs/iv/xa-brief-interview.md" "$W/docs/iv/xb-brief-interview.md"
printf -- '# xb 감사\n\n## 6. 사용자 원문\n\n- **S2** 🗣 발화 (round 1):\n  > 나 발화\n- **S3** ☑ 선택 (round 2):\n  > 다 선택\n' > "$W/docs/iv/xb-brief-interview.audit.md"
cp "$W/docs/iv/xa-brief-interview.md" "$W/docs/iv/xc-brief-interview.md"
printf -- '# xc 감사\n\n## 6. 사용자 원문\n\n번호 없이 남은 사용자 말 한 줄.\n' > "$W/docs/iv/xc-brief-interview.audit.md"
g add -- docs/iv && g commit -qm x-fixtures
assert_eq "$(orig_b docs/iv/xa-brief-interview.md xa)" "0" "audit 발화가 모두 brief §6 에 있다: rc 0"
assert_eq "$(marker_heads "$W/${RD}xa/intent/original.md")" "<!-- 출처: docs/iv/xa-brief-interview.md · 사용자 원문 · framing audit 없음 -->" "audit 발화가 모두 brief §6 에 있다: audit 구간을 싣지 않는다"
assert_eq "$(orig_b docs/iv/xb-brief-interview.md xb)" "0" "audit 에 brief 에 없는 발화가 있다: rc 0"
assert_eq "$(markers "$W/${RD}xb/intent/original.md")" "2" "audit 에 brief 에 없는 발화가 있다: audit 구간을 싣는다"
assert_eq "$(orig_b docs/iv/xc-brief-interview.md xc)" "0" "audit §6 에 글은 있고 발화 번호가 없다: rc 0"
assert_eq "$(markers "$W/${RD}xc/intent/original.md")" "2" "audit §6 에 글은 있고 발화 번호가 없다: audit 구간을 싣는다(빈 번호 집합은 「모두 brief 에 있다」 가 아니다)"
assert_file_has "$W/${RD}xc/intent/original.md" "번호 없이 남은 사용자 말 한 줄." "audit §6 의 번호 없는 글이 사본에 있다"
# 출처 커밋 찾기는 사용자 git 설정(log.showSignature)에 흔들리지 않는다 — 가짜 git 이 서명 줄을 끼운다
REALGIT="$(command -v git)"
mkdir -p "$T/fg1" "$T/fg2"
printf '#!/bin/sh\nL= N=\nfor a in "$@"; do [ "$a" = log ] && L=1; [ "$a" = --no-show-signature ] && N=1; done\n[ -n "$L" ] && [ -z "$N" ] && echo "gpg: Signature made (가짜 서명 줄)"\nexec "%s" "$@"\n' "$REALGIT" > "$T/fg1/git"
printf '#!/bin/sh\nfor a in "$@"; do [ "$a" = log ] && { echo "커밋-번호-아님"; exit 0; }; done\nexec "%s" "$@"\n' "$REALGIT" > "$T/fg2/git"
chmod +x "$T/fg1/git" "$T/fg2/git"
orig_path() {  # orig_path <가짜 git 폴더> <팀 이름> — 그 git 을 PATH 앞에 두고 original 을 부른다
  (cd "$W" && PATH="$1:$PATH" python3 "$RW" original --brief docs/iv/u-brief-interview.md --out "${RD}$2") > "$T/out.txt" 2>&1; echo $?
}
assert_eq "$(orig_path "$T/fg1" xs)" "0" "log.showSignature 꼴 출력: --no-show-signature 로 커밋을 읽는다(rc 0)"
assert_eq "$(markers "$W/${RD}xs/intent/original.md")" "2" "log.showSignature 꼴 출력: 구간 둘을 옮겼다"
assert_eq "$(orig_path "$T/fg2" xt)" "1" "git log 출력이 커밋 번호가 아니다: rc 1"
assert_contains "$(cat "$T/out.txt")" "커밋을 정하지 못했다" "git log 출력이 커밋 번호가 아니다: 커밋을 정하지 못했다고 말한다"
assert_not_contains "$(cat "$T/out.txt")" "먼저 커밋" "git log 출력이 커밋 번호가 아니다: 「먼저 커밋」 으로 말하지 않는다"
[ ! -e "$W/${RD}xt" ] && ok "git log 출력이 커밋 번호가 아니다: 팀 폴더를 만들지 않았다" || no "커밋을 정하지 못했는데 팀 폴더가 생겼다"
g push -q origin main   # 픽스처(s4 · x)를 origin 에 — 아래 새 레포 사본이 같은 출처를 받는다

# ── create --layout team: 한 거래로 팀 폴더 (AC3 · AC4 · AC5 · AC8 · AC18) ─────────
HEAD_T='| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 지시 원문 범위 |'
SEP_T='|---|---|---|---|---|---|---|---|---|---|---|---|'
TP1='| P1 | 이름 정하기 | 결정 | 과제 폴더 이름을 정한다 | 한다 이름 / 안 한다 구현 | 없음 | 없음 | 없음 | S2 · OQ1 | 없음 | 없음 | 없음 |'
TE1='| E1 | 팀 폴더 | 묶음 | 팀 폴더를 세운다 | 한다 폴더 / 안 한다 배포 | P1 | feature/t-e1 | docs/team/ | C1 · D2 · «ext-a» · S1 | 없음 | E2 에 폴더 | 2–4 |'
TE2='| E2 | 역할 문서 | 묶음 | 역할 문서를 깐다 | 한다 문서 / 안 한다 권한 | E1 | feature/t-e2 | 없음 | ST1 · K1 · RC1 · S3 · S4 | E1 의 폴더 | 없음 | 9–12 |'
ttable() {  # ttable <파일> <행들…> — team 표 파일
  local f="$1"; shift
  { printf '# 팀 분해 상태\n\n## 분해안\n\n%s\n%s\n' "$HEAD_T" "$SEP_T"; printf '%s\n' "$@"; } > "$f"
}
otable() {  # otable <파일> <team 행들…> — 같은 행에서 마지막 칸(지시 원문 범위)을 뗀 옛 표 파일
  local f="$1"; shift
  { printf '# 옛 분해 상태\n\n## 분해안\n\n%s\n%s\n' "${HEAD_T% 지시 원문 범위 |}" "${SEP_T%---|}"; for r; do printf '%s|\n' "${r%|*|}"; done; } > "$f"
}
record_of() { sed -n '/^## 생성 기록/,$p' "$1" | grep '^- ' > "$1.record"; }   # record_of <표 파일> — 생성 기록 줄만 <표>.record 로
cat > "$T/snap.py" <<'PY'
import hashlib, os, sys
top = sys.argv[1]
for d, dirs, files in os.walk(top):
    if d == top and ".git" in dirs:
        dirs.remove(".git")
    dirs.sort()
    rel = os.path.relpath(d, top)
    print("d", rel)
    for n in sorted(files + dirs):
        p = os.path.join(d, n)
        if os.path.islink(p):
            print("l", os.path.join(rel, n), os.readlink(p))
        elif n in files:
            print("f", os.path.join(rel, n), hashlib.sha256(open(p, "rb").read()).hexdigest())
PY
snap() { python3 "$T/snap.py" "$1"; }   # snap <폴더> — .git 밖의 폴더 · 파일(내용 해시) · 링크 전부
ttc() {  # ttc <레포> <표 파일> <--out> [인자…] — 그 레포에서 create --layout team, rc 를 echo 한다(뒤 인자가 --layout 을 덮을 수 있다)
  local w="$1" tb="$2" out="$3"; shift 3
  (cd "$w" && python3 "$RW" create --layout team --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$tb" --out "$out" --title "팀 픽스처" --date 2026-11-14 --approval "이대로 승인 (권장)" "$@") > "$T/out.txt" 2>&1; echo $?
}
ocreate() {  # ocreate <표 파일> <--out> — 옛 형식 create(--layout 없음), rc 를 echo 한다
  (cd "$W" && python3 "$RW" create --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$1" --out "$2" --title "팀 픽스처" --date 2026-11-14 --approval "이대로 승인 (권장)") > "$T/out.txt" 2>&1; echo $?
}
fresh() {  # fresh <이름> — origin 째로 새 레포 사본 $T/<이름>(origin $T/<이름>.git)과 생성 기록 없는 제 표 $T/<이름>.md
  git clone -q --bare "$T/origin.git" "$T/$1.git" && git clone -q "$T/$1.git" "$T/$1" && ttable "$T/$1.md" "$TP1" "$TE1" "$TE2"
}
gx() { local w="$1"; shift; git -C "$w" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false "$@"; }
tcreate() { (cd "$W" && python3 "$RW" create --layout team --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
   --plan-table "$1" --out "$2" --title "팀 픽스처" --date 2026-11-14 --approval "이대로 승인 (권장)") > "$T/out.txt" 2>&1; echo $?; }

ttable "$T/state.md" "$TP1" "$TE1" "$TE2"
assert_eq "$(tcreate "$T/state.md" "${RD}t1")" "0" "AC3: create --layout team rc 0"
cp "$T/out.txt" "$T/out.create.txt"
assert_eq "$(tree_of "$W/${RD}t1")" "$(printf './.gitattributes\n./RULES.md\n./intent/original.md\n./jobs/E1/INTENT.md\n./jobs/E1/results/.gitkeep\n./jobs/E1/sources.md\n./jobs/E2/INTENT.md\n./jobs/E2/results/.gitkeep\n./jobs/E2/sources.md\n./roadmap.md')" "AC3: §11 의 파일(결정 블록은 과제 폴더가 없다)"
assert_eq "$(sed -n 1,5p "$W/${RD}t1/roadmap.md")" "$(printf -- '---\ntype: roadmap\nlayout: team\nsource_brief: docs/iv/t-brief-interview.md\n---')" "AC3: 머리말 layout: team"
assert_file_has "$W/${RD}t1/roadmap.md" "- 묶음: jobs/E1/sources.md" "블록의 묶음 값이 번호 파일을 가리킨다"
assert_file_has "$W/${RD}t1/roadmap.md" "에픽마다 과제 폴더의 INTENT.md 를 넘긴다." "로드맵 머리 글이 team 문장이다"
assert_eq "$(grep -c '에픽마다 원본 brief' "$W/${RD}t1/roadmap.md")" "0" "로드맵 머리 글에 옛 문장이 남지 않았다"
for r in leader worker; do cmp -s "$W/${RD}${r}/CLAUDE.md" "$SD/templates/team/role-${r}.md" && ok "AC18: 역할 문서 ${r} 를 틀 그대로 깔았다" || no "AC18: 역할 문서 ${r}"; done
for gone in designer writer; do [ ! -e "$W/${RD}${gone}" ] && ok "AC38: 생성기가 ${gone} 폴더를 깔지 않는다" || no "AC38: ${gone} 폴더를 깔았다"; done
cmp -s "$W/${RD}HANDBOOK.md" "$SD/templates/team/HANDBOOK.md" && ok "AC18: HANDBOOK.md 를 깔았다" || no "AC18: HANDBOOK.md"
cmp -s "$W/${RD}t1/RULES.md" "$SD/templates/team/RULES.md" && ok "RULES.md 를 빈 틀 그대로 깔았다" || no "RULES.md 가 틀과 다르다"
[ ! -e "$W/REVIEW.md" ] && ok "생성기는 REVIEW.md 를 깔지 않는다" || no "REVIEW.md 를 깔았다"
cmp -s "$O" "$T/o5" && ok "있던 original.md 는 바이트 그대로다" || no "create 가 있던 original.md 를 바꿨다"
assert_eq "$(check)" "0" "AC3: 만든 나무가 구조 검사를 통과한다"
assert_file_has "$W/${RD}t1/jobs/E1/INTENT.md" "- 범위: intent/original.md 2–4행" "AC4: 지시 원문은 줄 범위를 적는다"
assert_eq "$(grep -c '둘째 말' "$W/${RD}t1/jobs/E1/INTENT.md" "$W/${RD}t1/jobs/E1/sources.md" | awk -F: '{s+=$2} END{print s}')" "0" "AC4: 원자료의 글을 다시 싣지 않는다"
assert_eq "$(grep -c '팀 폴더를 하나 두고' "$W/${RD}t1/jobs/E1/INTENT.md")" "0" "AC4: 범위 안의 원자료 글도 INTENT.md 에 싣지 않는다"
assert_contains "$(cat "$T/out.create.txt")" "E1 지시 원문 2–4행" "create 가 과제마다 그 범위의 글을 화면에 낸다"
assert_contains "$(cat "$T/out.create.txt")" "> 팀 폴더를 하나 두고 역할마다 문서를 둔다." "화면에 그 범위의 줄(original.md 4행)이 있다"
assert_contains "$(cat "$T/out.create.txt")" "E2 지시 원문 9–12행" "E2 의 범위도 화면에 낸다"
assert_file_has "$W/${RD}t1/jobs/E2/sources.md" "ids: [RC1, K1, ST1, S3, S4]" "sources.md 머리 ids 는 그 행의 번호다"
assert_eq "$(grep -c '사용자 원문' "$W/${RD}t1/jobs/E2/sources.md")" "0" "sources.md 는 사용자 원문 절을 싣지 않는다"
record_of "$T/state.md"
assert_eq "$(grep -c . "$T/state.md.record")" "5" "생성 기록: 로드맵 · INTENT.md 둘 · sources.md 둘"   # RULES · original · 역할 문서는 기록하지 않는다
assert_eq "$(grep -c 'RULES\|original\|CLAUDE\|HANDBOOK\|gitkeep' "$T/state.md.record")" "0" "생성 기록에 없을 때만 까는 파일은 없다"

# 한 거래 (AC3) — 실패하면 아무것도 남지 않는다
before="$(snap "$W")"
same_tree() { [ "$(snap "$W")" = "$before" ] && ok "$1: 나무 그대로(폴더 · 파일 내용 · 링크)" || no "$1: 나무가 바뀌었다"; }
ttable "$T/bad-un.md" "$TP1" "${TE1/C1 · /}" "$TE2"
assert_eq "$(tcreate "$T/bad-un.md" "${RD}t9")" "1" "배정 번호에서 C1 을 뺀 표(unassigned): rc 1"
assert_contains "$(cat "$T/out.txt")" "unassigned: C1" "unassigned: 검증 실패 사유에 C1"
same_tree "unassigned"
[ ! -e "$W/${RD}t9" ] && ok "unassigned: 새 팀 폴더를 남기지 않았다" || no "unassigned: 팀 폴더가 남았다"
ttable "$T/bad-far.md" "$TP1" "${TE1/2–4 |/9999–10000 |}" "$TE2"
assert_eq "$(tcreate "$T/bad-far.md" "${RD}t9")" "1" "AC4: 범위가 파일 밖(9999–10000): rc 1"
assert_contains "$(cat "$T/out.txt")" "9999–10000" "AC4: 범위가 파일 밖: 그 범위를 짚는다"
assert_contains "$(cat "$T/out.txt")" "검사 실패" "범위가 파일 밖: 거래 안의 team 나무 검사가 멈췄다"
same_tree "범위가 파일 밖"
for bad in "4–2" "0–3" "없음"; do
  ttable "$T/bad-r.md" "$TP1" "${TE1/2–4 |/${bad} |}" "$TE2"
  assert_eq "$(tcreate "$T/bad-r.md" "${RD}t9")" "1" "Review Focus 5: 묶음 행의 범위 「${bad}」: rc 1"
  assert_contains "$(cat "$T/out.txt")" "E1: 지시 원문 범위" "Review Focus 5: 범위 「${bad}」: 표의 그 행 · 그 칸을 짚는다"
  assert_not_contains "$(cat "$T/out.txt")" "검사 실패" "Review Focus 5: 범위 「${bad}」: 쓰기 전에 표를 읽을 때 멈춘다"
  same_tree "범위 「${bad}」"
done
ttable "$T/bad-br.md" "$TP1" "${TE1/| 묶음 |/| 브랜치 docs/b-design.md |}" "$TE2"
assert_eq "$(tcreate "$T/bad-br.md" "${RD}t9")" "1" "Review Focus 5: 브랜치 종류 행: rc 1"
assert_contains "$(cat "$T/out.txt")" "브랜치 블록" "브랜치 종류 행: team 형식에서 쓰지 않는다고 말한다"
assert_not_contains "$(cat "$T/out.txt")" "검증 실패" "브랜치 종류 행: 쓰기 전에 표를 읽을 때 멈춘다"
same_tree "브랜치 종류 행"
assert_eq "$(tcreate "$T/state.md" "${RD}worker")" "1" "AC8: --out 이 역할 이름: rc 1"
assert_contains "$(cat "$T/out.txt")" "역할 이름" "AC8: --out 이 역할 이름: 그 사유"
otable "$T/old.md" "$TP1" "$TE1" "$TE2"
assert_eq "$(ocreate "$T/old.md" "${RD}leader")" "1" "AC8: 옛 형식(--layout 없이)도 역할 이름을 거절한다"
assert_contains "$(cat "$T/out.txt")" "역할 이름" "AC8: 옛 형식: 그 사유"
same_tree "역할 이름"
assert_eq "$(tcreate "$T/state.md" docs/elsewhere/t9)" "1" "로드맵 폴더 밖(--out docs/elsewhere/t9): rc 1"
assert_contains "$(cat "$T/out.txt")" "로드맵 폴더" "로드맵 폴더 밖: 그 사유"
same_tree "로드맵 폴더 밖"
assert_eq "$(ttc "$W" "$T/state.md" "${RD}t9" --layout nope)" "2" "--layout nope: rc 2"
same_tree "--layout nope"
# 역할 문서가 아직 없는 새 레포 사본 — 거래가 실패하면 역할 폴더 · HANDBOOK.md · 새 빈 폴더까지 남지 않는다
fresh w1
b1="$(snap "$T/w1")"
assert_eq "$(ttc "$T/w1" "$T/bad-un.md" "${RD}t1")" "1" "새 사본 · 검증 실패: rc 1"
[ "$(snap "$T/w1")" = "$b1" ] && ok "새 사본 · 검증 실패: 역할 폴더 · HANDBOOK.md · original.md · 빈 폴더 없이 그대로" || no "새 사본 · 검증 실패: 나무가 바뀌었다"
assert_eq "$(ttc "$T/w1" "$T/bad-far.md" "${RD}t1")" "1" "새 사본 · team 나무 검사 실패: rc 1"
assert_contains "$(cat "$T/out.txt")" "검사 실패" "새 사본 · team 나무 검사 실패: 그 사유"
[ "$(snap "$T/w1")" = "$b1" ] && ok "새 사본 · team 나무 검사 실패: 그대로" || no "새 사본 · team 나무 검사 실패: 나무가 바뀌었다"
assert_eq "$(ttc "$T/w1" "$T/w1.md" "${RD}t1")" "0" "새 사본 · 같은 레포에서 좋은 표: rc 0(양의 짝)"
[ -f "$T/w1/${RD}leader/CLAUDE.md" ] && [ -f "$T/w1/${RD}t1/intent/original.md" ] && ok "새 사본 · 좋은 표: 역할 문서와 original.md 를 만들었다" || no "새 사본 · 좋은 표: 만들지 않았다"

# 있는 것은 건드리지 않는다 (AC18 · Review Focus 4)
fresh w2
mkdir -p "$T/w2/${RD}leader"
printf '# 사람이 고친 리더 문서\n' > "$T/w2/${RD}leader/CLAUDE.md"
printf '# 사람이 쓴 HANDBOOK\n- 규칙 하나\n' > "$T/w2/${RD}HANDBOOK.md"
cp "$T/w2/${RD}leader/CLAUDE.md" "$T/w2-leader"; cp "$T/w2/${RD}HANDBOOK.md" "$T/w2-hb"
assert_eq "$(ttc "$T/w2" "$T/w2.md" "${RD}t1")" "0" "반쯤 있는 자리: rc 0"
cmp -s "$T/w2/${RD}leader/CLAUDE.md" "$T/w2-leader" && ok "AC18: 있던 leader/CLAUDE.md 는 바이트 그대로" || no "AC18: 있던 leader/CLAUDE.md 를 바꿨다"
cmp -s "$T/w2/${RD}HANDBOOK.md" "$T/w2-hb" && ok "AC18: 있던 HANDBOOK.md 는 바이트 그대로" || no "AC18: 있던 HANDBOOK.md 를 바꿨다"
for r in worker; do cmp -s "$T/w2/${RD}${r}/CLAUDE.md" "$SD/templates/team/role-${r}.md" && ok "반쯤 있는 자리: 없던 ${r} 는 깔았다" || no "반쯤 있는 자리: ${r} 를 깔지 않았다"; done
fresh w3
mkdir -p "$T/w3-elsewhere" "$T/w3/${RD}"
ln -s "$T/w3-elsewhere" "$T/w3/${RD}worker"
b3="$(snap "$T/w3")"
assert_eq "$(ttc "$T/w3" "$T/w3.md" "${RD}t1")" "1" "역할 폴더가 심볼릭 링크: rc 1"
assert_contains "$(cat "$T/out.txt")" "링크" "역할 폴더가 심볼릭 링크: 링크라서 멈췄다고 말한다"
assert_eq "$(ls -A "$T/w3-elsewhere")" "" "역할 폴더가 심볼릭 링크: 링크 대상 폴더에 파일이 생기지 않는다"
[ "$(snap "$T/w3")" = "$b3" ] && ok "역할 폴더가 심볼릭 링크: 레포 나무도 그대로" || no "역할 폴더가 심볼릭 링크: 레포에 무엇이 남았다"
fresh w4
printf -- '---\nroadmaps_dir: .claude/roadmaps/\n---\n' > "$T/w4/.devbrew.md"
gx "$T/w4" add -- .devbrew.md && gx "$T/w4" commit -qm cfg && gx "$T/w4" push -q origin main
assert_eq "$(cd "$T/w4" && python3 "$S/repo_defaults.py" get roadmaps_dir 2>/dev/null)" ".claude/roadmaps/" "픽스처: origin 의 .devbrew.md 가 roadmaps_dir 을 .claude 아래로 둔다"
assert_eq "$(ttc "$T/w4" "$T/w4.md" .claude/roadmaps/t1)" "1" "roadmaps_dir 이 .claude 아래: rc 1"
assert_contains "$(cat "$T/out.txt")" ".claude" "roadmaps_dir 이 .claude 아래: 그 자리를 짚는다"
[ ! -e "$T/w4/.claude" ] && ok "roadmaps_dir 이 .claude 아래: .claude 아래에 아무것도 없다" || no "roadmaps_dir 이 .claude 아래인데 .claude 가 생겼다"
# common-docs — 커밋 · PR 펜스가 함께 실을 공통 문서: 작업 트리에 있고 그 ref 에 없는 것만
commons() {  # commons <레포> <로드맵(레포 상대)> <ref> [--for-commit] — rc 를 echo 하고 표준 출력은 $T/cd.out, 표준 오류는 $T/cd.err
  (cd "$1" && python3 "$RW" common-docs --roadmap "$2" --base "$3" ${4:+"$4"}) > "$T/cd.out" 2> "$T/cd.err"; echo $?
}
refused_commons() {  # refused_commons <rc> <라벨> <사유 조각> — 3 · 표준 출력 없음 · 표준 오류에 사유
  assert_eq "$1|$(cat "$T/cd.out")" "3|" "$2: rc 3 이고 표준 출력이 비었다"
  assert_contains "$(cat "$T/cd.err")" "$3" "$2: 표준 오류에 까닭"
}
fresh cm
assert_eq "$(ttc "$T/cm" "$T/cm.md" "${RD}t1")" "0" "common-docs(전제): 팀 폴더를 만들었다"
assert_eq "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main)" "0" "common-docs: rc 0"
assert_eq "$(cat "$T/cd.out")" "$(printf '%s\n' "${RD}leader/CLAUDE.md" "${RD}worker/CLAUDE.md" "${RD}HANDBOOK.md")" "common-docs: 기본 브랜치에 하나도 없으면 셋을 한 줄씩"
gx "$T/cm" add -- "${RD}worker/CLAUDE.md" && gx "$T/cm" commit -qm worker && gx "$T/cm" push -q origin HEAD:main
printf '사용자가 고친 줄\n' >> "$T/cm/${RD}worker/CLAUDE.md"
assert_eq "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main)" "0" "common-docs · 하나만 기본 브랜치에: rc 0"
assert_eq "$(cat "$T/cd.out")" "$(printf '%s\n' "${RD}leader/CLAUDE.md" "${RD}HANDBOOK.md")" "common-docs: 기본 브랜치에 있는 worker/CLAUDE.md 는 고쳤어도 내지 않는다"
assert_eq "$(cat "$T/cd.err")" "" "common-docs: 이 브랜치가 추적하는 worker/CLAUDE.md 에는 알림이 없다"
mv "$T/cm/${RD}HANDBOOK.md" "$T/cm-hb"
commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main >/dev/null
assert_eq "$(cat "$T/cd.out")" "${RD}leader/CLAUDE.md" "common-docs: 작업 트리에 없는 문서는 내지 않는다"
refused_commons "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)" "common-docs · 두 곳 모두에 없는 HANDBOOK.md" "${RD}HANDBOOK.md(틀: "
mv "$T/cm-hb" "$T/cm/${RD}HANDBOOK.md"
rm -f "$T/cm/${RD}worker/CLAUDE.md"
assert_eq "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)|$(cat "$T/cd.out")" "$(printf '0|%s\n' "${RD}leader/CLAUDE.md" "${RD}HANDBOOK.md" | sed '2s/^0|//')" "common-docs: 작업 트리에 없어도 기본 브랜치에 있으면 모자란 것이 아니다"
gx "$T/cm" checkout -q -- "${RD}worker/CLAUDE.md"
# 이 브랜치가 기본 브랜치보다 뒤처짐 — 기본 브랜치에만 있는 문서를 이 브랜치에서 새로 깔았다
gx "$T/cm" branch -q keep && gx "$T/cm" reset -q --soft HEAD~1 && gx "$T/cm" reset -q -- "${RD}worker/CLAUDE.md"
assert_eq "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)|$(grep -c worker "$T/cd.out")" "0|0" "common-docs · 뒤처진 브랜치: 기본 브랜치에 있는 worker/CLAUDE.md 는 내지 않는다"
assert_contains "$(cat "$T/cd.err")" "${RD}worker/CLAUDE.md 는 refs/remotes/origin/main 에 이미 있어 커밋할 목록에 넣지 않았다" "common-docs · 뒤처진 브랜치: 추적되지 않은 채 남는 문서를 알린다"
gx "$T/cm" reset -q --soft keep && gx "$T/cm" reset -q
# 생성기가 만든 파일이 커밋에 들지 못한다 — 무시 규칙 · 사라짐
printf 'results/\n' >> "$T/cm/.git/info/exclude"
refused_commons "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)" "common-docs · 무시된 results/" "git 무시 규칙에 걸려 커밋에 들지 않는 파일이 있다 — ${RD}t1/jobs/E1/results/.gitkeep"
gx "$T/cm" add -f -- "${RD}t1"
assert_eq "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)" "0" "common-docs · 이미 추적되는 results/.gitkeep: 무시 규칙이 있어도 rc 0"
gx "$T/cm" reset -q; : > "$T/cm/.git/info/exclude"; mv "$T/cm/${RD}t1/RULES.md" "$T/cm-rules"
refused_commons "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/main --for-commit)" "common-docs · 사라진 RULES.md" "생성기가 만든 파일이 없다 — ${RD}t1/RULES.md"
mv "$T/cm-rules" "$T/cm/${RD}t1/RULES.md"
mkdir -p "$T/cm/${RD}old"; printf -- '---\ntype: roadmap\n---\n# 로드맵\n' > "$T/cm/${RD}old/roadmap.md"
assert_eq "$(commons "$T/cm" "${RD}old/roadmap.md" refs/remotes/origin/main)|$(cat "$T/cd.out" "$T/cd.err")" "0|" "common-docs · 옛 형식: 아무 줄도 없이 rc 0(leader/CLAUDE.md 는 기본 브랜치에 없는데도)"
refused_commons "$(commons "$T/cm" "${RD}t1/roadmap.md" refs/remotes/origin/nope)" "common-docs · 없는 --base" "refs/remotes/origin/nope"
refused_commons "$(commons "$T/cm" "${RD}none/roadmap.md" refs/remotes/origin/main)" "common-docs · 없는 로드맵" "none/roadmap.md"
printf -- '---\ntype: roadmap\nlayout: nope\n---\n' > "$T/cm/${RD}old/roadmap.md"
refused_commons "$(commons "$T/cm" "${RD}old/roadmap.md" refs/remotes/origin/main)" "common-docs · 모르는 형식" "nope"
mkdir -p "$T/nogit"; cp "$T/cm/${RD}t1/roadmap.md" "$T/nogit/roadmap.md"
refused_commons "$(GIT_CEILING_DIRECTORIES="$T" commons "$T/nogit" roadmap.md refs/remotes/origin/main)" "common-docs · git 밖" "git"
# 미리 있던 공통 문서 — create 가 그대로 두고, 커밋된 적이 없고 틀과 다르면 함께 커밋된다고 알린다
fresh kc; mkdir -p "$T/kc/${RD}worker"; printf '# 직접 쓴 글\n' > "$T/kc/${RD}worker/CLAUDE.md"
assert_eq "$(ttc "$T/kc" "$T/kc.md" "${RD}t1")" "0" "미리 있던 worker 문서: create 는 지난다"
assert_eq "$(cat "$T/kc/${RD}worker/CLAUDE.md")" "# 직접 쓴 글" "미리 있던 worker 문서: 그대로 둔다"
assert_contains "$(cat "$T/out.txt")" "미리 있던 ${RD}worker/CLAUDE.md 를 그대로 뒀다" "미리 있던 worker 문서: 함께 커밋된다고 알린다"
assert_not_contains "$(cat "$T/out.txt")" "미리 있던 ${RD}leader/CLAUDE.md" "미리 있던 worker 문서: 새로 깐 문서에는 알림이 없다"
# 걷은 역할 이름은 팀 이름으로 다시 받는다 — 새 사본에서(이 파일의 뒤 행들은 $W 에 다른 로드맵이 없다고 본다)
fresh rn
assert_eq "$(ttc "$T/rn" "$T/rn.md" "${RD}designer")" "0" "AC38: 걷은 역할 이름 designer 를 팀 이름으로 받는다"
printf -- '- [손] 손으로 더한 규칙 · 출처: 사람 · 확인: 본다\n' >> "$W/${RD}t1/RULES.md"
cp "$W/${RD}t1/RULES.md" "$T/rules.hand"
assert_eq "$(tcreate "$T/state.md" "${RD}t1")" "0" "RULES.md 에 손으로 규칙을 더한 뒤 다시: rc 0"
cmp -s "$W/${RD}t1/RULES.md" "$T/rules.hand" && ok "AC18: 다시 돌려도 RULES.md 는 그대로다" || no "AC18: 다시 돌리니 RULES.md 가 바뀌었다"

# 다시 돌리기 (P13)
before="$(snap "$W")"
assert_eq "$(tcreate "$T/state.md" "${RD}t1")" "0" "P13: 같은 표로 다시: rc 0"
same_tree "P13: 같은 표로 다시"
I1="$W/${RD}t1/jobs/E1/INTENT.md"
cp "$I1" "$T/i1.orig"
printf -- '- 결정 · 2026-11-15 · 「가」\n' >> "$I1"
cp "$I1" "$T/i1.decided"
assert_eq "$(tcreate "$T/state.md" "${RD}t1")" "1" "P13: INTENT.md 에 결정 기록 줄이 있으면 다시 쓰지 않는다: rc 1"
assert_contains "$(cat "$T/out.txt")" "update" "P13: 결정 기록 줄: update 로 가라고 말한다"
cmp -s "$I1" "$T/i1.decided" && ok "P13: 결정 기록 줄: INTENT.md 그대로" || no "P13: 결정 기록 줄이 있는 INTENT.md 를 바꿨다"
cp "$T/i1.orig" "$I1"
before="$(snap "$W")"
ttable "$T/no-e2.md" "$TP1" "${TE1/S1 |/S1 · ST1 · K1 · RC1 · S3 · S4 |}"
sed -n '/^## 생성 기록/,$p' "$T/state.md" >> "$T/no-e2.md"
assert_eq "$(tcreate "$T/no-e2.md" "${RD}t1")" "1" "P13: 표에서 E2 를 빼고 다시: rc 1"
assert_contains "$(cat "$T/out.txt")" "jobs/E2" "P13: E2 를 뺐다: 남은 과제 파일을 짚는다"
same_tree "P13: E2 를 뺐다"

# 옛 형식은 그대로 (AC3 · AC8)
assert_eq "$(ocreate "$T/old.md" "${RD}old1")" "0" "AC3: 옛 형식 create(--layout 없이) rc 0"
assert_eq "$(tree_of "$W/${RD}old1")" "$(printf './E1.md\n./E2.md\n./roadmap.md')" "AC3: 옛 나무는 old1/{E1.md,E2.md,roadmap.md}"
[ ! -e "$W/${RD}old1/jobs" ] && [ ! -e "$W/${RD}old1/intent" ] && ok "AC3: 옛 나무에 과제 폴더 · 원자료 폴더가 없다" || no "AC3: 옛 나무에 team 폴더가 생겼다"
assert_eq "$(grep -c '^layout:' "$W/${RD}old1/roadmap.md")" "0" "AC3: 옛 로드맵 머리말에 layout 이 없다"
g add -- "${RD}old1" && g commit -qm old1 && g push -q origin main
st_json() {  # st_json — 기본 브랜치의 old1 상태 JSON 에서 blocks · format_errors · unknown_reasons · exit
  (cd "$W" && python3 "$RS" --roadmap "${RD}old1/roadmap.md" --json) | python3 -c 'import json, sys
r = json.load(sys.stdin)
print(json.dumps([r.get(k) for k in ("blocks", "format_errors", "unknown_reasons", "exit")], ensure_ascii=False, sort_keys=True))'
}
s_before="$(st_json)"
assert_grep "$s_before" '"id": "E2"' "픽스처: old1 상태 JSON 에 블록이 있다(빈 값끼리 견주지 않는다)"
g add -- "${RD}leader" "${RD}worker" "${RD}HANDBOOK.md" && g commit -qm roles && g push -q origin main
assert_eq "$(st_json)" "$s_before" "AC8: 역할 문서 둘 · HANDBOOK.md 를 push 한 뒤에도 old1 상태(blocks · format_errors · unknown_reasons · exit)가 같다"
awk '{print} /^줄 형식은/{print ""; print "- P1 · 결정 · 2026-11-14 · 「이름은 짧게」"}' "$W/${RD}old1/roadmap.md" > "$T/old1.rm" && cp "$T/old1.rm" "$W/${RD}old1/roadmap.md"
g add -- "${RD}old1" && g commit -qm old1-decided && g push -q origin main
[ "$(st_json)" != "$s_before" ] && ok "양성 대조: old1 자신의 변경(결정 기록 줄)은 같은 비교에서 잡힌다" || no "양성 대조: old1 을 바꿨는데 상태 JSON 이 같다 — 비교가 공허하다"

# 검사의 이빨 (AC4 · AC5) — 만든 나무를 커밋 · push 한 뒤
g add -- "${RD}t1" && g commit -qm t1 && g push -q origin main
assert_eq "$(check)" "0" "push 한 나무: 검사 rc 0(양의 짝)"
cp "$O" "$T/o.pushed"
awk 'NR==4{sub(/팀 폴더/, "팀 퐅더")}1' "$T/o.pushed" > "$O"
assert_eq "$(check)" "1" "AC5: original.md 본문의 글자 하나를 바꿨다: rc 1"
assert_contains "$(cat "$T/chk.txt")" "docs/iv/t-seed-interview.audit.md · 원문" "AC5: 어긋난 구간의 출처 경로와 절 이름을 낸다"
tail -n +2 "$T/o.pushed" > "$O"
assert_eq "$(check)" "1" "AC4: 첫 줄(표지)을 지웠다: rc 1"
assert_contains "$(cat "$T/chk.txt")" "앞 줄을 바꾸거나 지웠다" "AC4: 첫 줄을 지웠다: 덧붙이기만 받는다고 말한다"
{ cat "$T/o.pushed"; printf '구간이 아닌 줄\n'; } > "$O"
assert_eq "$(check)" "1" "끝에 구간이 아닌 줄을 붙였다: rc 1"
cp "$T/o.pushed" "$O"
assert_eq "$(check --base no-such-ref)" "3" "--base no-such-ref: rc 3"
cp "$I1" "$T/i1.pushed"
sed 's/2–4행/9–3행/' "$T/i1.pushed" > "$I1"
assert_eq "$(check)" "1" "AC4: 범위 줄이 9–3(뒤집힘): rc 1"
assert_contains "$(cat "$T/chk.txt")" "9–3" "AC4: 뒤집힌 범위를 짚는다"
grep -v '^- 범위: intent/' "$T/i1.pushed" > "$I1"
assert_eq "$(check)" "1" "AC4: 범위 줄을 지웠다: rc 1"
cp "$T/i1.pushed" "$I1"
assert_eq "$(check)" "0" "P4: 계획 파일이 없을 때 check rc 0(양성 대조)"
printf '# 계획\n' > "$W/${RD}t1/jobs/E1/plan-1.md"
assert_eq "$(check)" "0" "P4: plan-1.md 하나만(범위 안 올바른 이름): rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "계획 번호" "P4: plan-1.md — 계획 파일 문제 글이 없다"
rm -- "${W:?}/${RD:?}t1/jobs/E1/plan-1.md"
printf '# 계획\n' > "$W/${RD}t1/jobs/E1/plan-0.md"
assert_eq "$(check)" "1" "P4: plan-0.md 하나만(번호 0): rc 1"
assert_contains "$(cat "$T/chk.txt")" "계획 번호 0 가 이 과제의 브랜치 수" "P4: plan-0.md — 범위 밖 사유"
rm -- "${W:?}/${RD:?}t1/jobs/E1/plan-0.md"
printf '# 계획\n' > "$W/${RD}t1/jobs/E1/plan-01.md"
assert_eq "$(check)" "1" "P4: plan-01.md 하나만(앞의 0, 범위 안): rc 1"
assert_contains "$(cat "$T/chk.txt")" "plan-1.md" "P4: plan-01.md — plan-1.md 안내"
assert_contains "$(cat "$T/chk.txt")" "0 으로 시작하지 않는" "P4: plan-01.md — 앞의 0 사유"
rm -- "${W:?}/${RD:?}t1/jobs/E1/plan-01.md"
printf '# 계획\n' > "$W/${RD}t1/jobs/E1/plan-02.md"
assert_eq "$(check)" "1" "P4: plan-02.md 하나만(앞의 0, 범위 밖): rc 1"
assert_contains "$(cat "$T/chk.txt")" "계획 번호 02 가 이 과제의 브랜치 수" "P4: plan-02.md — 범위 밖 사유"
rm -- "${W:?}/${RD:?}t1/jobs/E1/plan-02.md"
printf '# 계획\n' > "$W/${RD}t1/jobs/E1/plan-2.md"
assert_eq "$(check)" "1" "P4: 브랜치 하나인 과제에 plan-2.md: rc 1"
assert_contains "$(cat "$T/chk.txt")" "plan-2.md" "P4: plan-2.md 를 짚는다"
# original 다시 — 로드맵이 있는 나무에서 쓴 뒤의 검사가 실패하면 되돌린다
printf -- '- **S5** 🗣 발화 (round 4):\n  > 다섯째 말\n' >> "$W/docs/iv/t-brief-interview.audit.md"
g add -- docs/iv && g commit -qm s5
assert_eq "$(orig)" "1" "original 다시 · 쓴 뒤의 검사 실패(plan-2.md): rc 1"
assert_contains "$(cat "$T/out.txt")" "검사 실패" "original 다시 · 검사 실패: 그 사유"
cmp -s "$O" "$T/o.pushed" && ok "original 다시 · 검사 실패: original.md 를 되돌렸다" || no "original 다시 · 검사 실패인데 original.md 가 바뀌었다"
rm -- "${W:?}/${RD:?}t1/jobs/E1/plan-2.md"
assert_eq "$(orig)" "0" "audit 에 발화를 더해 커밋한 뒤 original 다시: rc 0"
assert_eq "$(markers "$O")" "6" "덧붙인 구간 하나"
assert_eq "$(check)" "0" "AC4: 덧붙이기는 받는다(check rc 0)"
assert_eq "$(sed -n 2,4p "$O")" "$(printf '## 1. 원문\n\n> 팀 폴더를 하나 두고 역할마다 문서를 둔다.')" "AC4: E1 의 범위 2–4 가 가리키는 줄이 그대로다(framing 원문 절 머리 세 줄)"
head -c "$(wc -c < "$T/o.pushed")" "$O" | cmp -s - "$T/o.pushed" && ok "AC5: 덧붙인 뒤에도 push 한 사본의 바이트가 앞머리 그대로다" || no "AC5: 덧붙이다 앞 바이트가 바뀌었다"
cp "$I1" "$T/i1.keep"
sed 's/^팀 폴더를 세운다$/팀 폴더를 세웠다/' "$T/i1.keep" > "$I1"
assert_eq "$(grep -c '^팀 폴더를 세웠다$' "$I1")" "1" "픽스처: 목표 칸의 한 글자를 바꿨다"
rc="$( (cd "$W" && python3 "$S/team_layout.py" check --roadmap "${RD}t1/roadmap.md") 2> "$T/err.txt" > /dev/null; echo $?)"
assert_eq "$rc" "0" "AC28: 목표 칸이 블록과 다르다: rc 0(알림일 뿐)"
assert_contains "$(cat "$T/err.txt")" "목표" "AC28: 표준 오류에 「목표」 알림"
cp "$T/i1.keep" "$I1"

# 기본 브랜치 트리의 로드맵 찾기 (AC8)
cat > "$T/count.py" <<'PY'
import subprocess, sys
sys.path.insert(0, sys.argv[1])
import roadmap_model as M
repo, rd = sys.argv[2], sys.argv[3]
out = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "-z", "origin/HEAD"], stdout=subprocess.PIPE, check=True).stdout
entries = M.tree_entries(out, rd)
def cat(sha):
    p = subprocess.run(["git", "-C", repo, "cat-file", "blob", sha], stdout=subprocess.PIPE)
    return p.returncode, p.stdout
found, unchecked = M.find_roadmaps(list(entries), M.blob_reader(entries, cat, set()), rd)
print(" ".join(found) + " | 검사 불가 %d" % len(unchecked))
PY
assert_eq "$(python3 "$T/count.py" "$S" "$W" "$RD")" "${RD}old1/roadmap.md ${RD}t1/roadmap.md | 검사 불가 0" "AC8: 기본 브랜치의 로드맵은 old1 · t1 둘이고 검사 불가가 없다(역할 폴더 · HANDBOOK.md 가 같은 자리에 있어도)"

# ── update · extract: team 형식의 재분해와 표 뽑기 (AC6) ─────────────────────────
# 위 「검사의 이빨」 은 original.md 에 구간 하나를 덧붙이고 audit 의 S5 를 커밋만 한 채 끝난다 — 커밋 · push 한 깨끗한 t1 에서 시작한다
# audit 의 S5 는 원자료 사본을 늘리려고 더한 것이라 어느 행에도 없다(검증의 orphans) — audit 에서 빼고 사본의 구간은 그대로 둔다
sed '/^- \*\*S5\*\* /,$d' "$W/docs/iv/t-brief-interview.audit.md" > "$T/audit.nos5" && cp "$T/audit.nos5" "$W/docs/iv/t-brief-interview.audit.md"
g add -- "${RD}t1" docs/iv/t-brief-interview.audit.md
g commit -qm t1-appended
g push -q origin main
assert_eq "$(grep -c 'S5' "$W/docs/iv/t-brief-interview.audit.md")" "0" "픽스처: audit 에 S5 가 없다(t1 의 표가 모든 발화를 받는다)"
assert_eq "$(g status --porcelain -- "${RD}t1" docs/iv)" "" "픽스처: t1 · 출처는 커밋 · push 한 깨끗한 나무다"
assert_eq "$(check)" "0" "픽스처: 커밋한 t1 이 구조 검사를 통과한다"
[ "$(wc -l < "$O")" -ge 14 ] && ok "픽스처: original.md 가 14줄 이상이다(E3 의 범위 13–14 가 파일 안)" || no "픽스처: original.md 가 짧다"

extract() { (cd "$W" && python3 "$RW" extract --roadmap "${RD}t1/roadmap.md"); }
tupdate() { (cd "$W" && python3 "$RW" update --roadmap "${RD}t1/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
   --plan-table "$1" --date 2026-11-15 --change "픽스처 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
cat > "$T/cell.py" <<'PY'
import sys
src, dst, rid, col, val = sys.argv[1:6]
lines = open(src, encoding="utf-8").read().split("\n")
head, hit = None, 0
for i, l in enumerate(lines):
    cells = [c.strip() for c in l.strip()[1:-1].split("|")] if l.startswith("|") else None
    if cells and cells[0] == "번호":
        head = cells
    elif cells and head and cells[0] == rid:
        cells[head.index(col)] = val
        lines[i] = "| " + " | ".join(cells) + " |"
        hit += 1
if hit != 1:
    sys.exit("행 %s 를 %d번 찾았다" % (rid, hit))
open(dst, "w", encoding="utf-8").write("\n".join(lines))
PY
cell() { python3 "$T/cell.py" "$@"; }   # cell <표> <새 표> <번호> <칸 이름> <값> — 그 행의 그 칸만 바꾼 사본
changed_rows() { diff "$1" "$2" | grep '^>' | cut -d'|' -f2 | tr -d ' ' | tr '\n' ' '; }   # changed_rows <표> <새 표> — 달라진 행의 번호들

extract > "$T/x1.md"
assert_grep "$(sed -n 3p "$T/x1.md")" '\| 지시 원문 범위 \|$' "AC6: team extract 의 표 끝에 지시 원문 범위 칸"
assert_contains "$(grep '^| E1 ' "$T/x1.md")" "| 2–4 |" "AC6: 범위는 INTENT.md 에서 뽑는다"
assert_contains "$(grep '^| P1 ' "$T/x1.md")" "| 없음 |" "결정 행의 범위는 없음"
assert_eq "$(grep '^| P1 ' "$T/x1.md" | awk -F' [|] ' '{print NF, $NF}')" "12 없음 |" "결정 행은 칸이 열둘이고 마지막 칸(지시 원문 범위)이 없음"
assert_eq "$(tupdate "$T/x1.md")" "0" "AC6: 뽑은 표를 그대로 받는다"
assert_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "뽑은 표 그대로면 쓰지 않는다"

# ── check --layout team --out: 과제마다 그 범위의 원문 · 맡지 않은 줄 (AC1 · AC2) ──────────
tcheck() {  # tcheck <표> [팀 이름] — 셈 줄 뒤에 원문을 내는 check, rc 를 echo 한다
  (cd "$W" && python3 "$RW" check --layout team --out "${RD}${2:-t1}" --brief docs/iv/t-brief-interview.md \
     --audit docs/iv/t-brief-interview.audit.md --plan-table "$1") > "$T/out.txt" 2>&1; echo $?
}
after_line() { awk -v head="$1" 'on {print} index($0, head) {on = 1}' "$T/out.txt"; }   # after_line <글> — 화면에서 그 글이 든 줄 뒤의 줄들
ck_before="$(snap "$W")"
ck_total="$(($(wc -l < "$O")))"
cell "$T/x1.md" "$T/ck0.md" E1 "지시 원문 범위" "2–4"
cell "$T/ck0.md" "$T/ck-all.md" E2 "지시 원문 범위" "5–8 · 9–${ck_total}"
cell "$T/ck-all.md" "$T/ck-less.md" E1 "지시 원문 범위" "2–3"
assert_eq "$(tcheck "$T/ck-all.md")" "0" "check --out: 모두 맡은 표 rc 0"
assert_eq "$(sed -n 1,2p "$T/out.txt")" "$(printf 'brief-risk: OK\nroadmap-table: OK 미배정 0 · 고아 0 · 모르는 번호 0')" "check --out: 앞 두 줄은 위험 줄과 셈 줄이다"
assert_eq "$(after_line "E1 지시 원문 2–4행" | sed -n 1,3p)" "$(sed -n 2,4p "$O")" "check --out: E1 의 범위 줄 바로 뒤가 원자료 사본의 그 줄이다"
assert_eq "$(after_line "E2 지시 원문 5–8 · 9–${ck_total}행")" "$(sed -n "5,${ck_total}p" "$O")" "check --out: E2 의 두 범위의 줄을 차례로 낸다"
assert_not_contains "$(cat "$T/out.txt")" "맡지 않은 줄" "check --out: 남은 것이 출처 줄(1행)뿐이면 맡지 않은 줄 머리가 없다"
assert_eq "$(tcheck "$T/ck-less.md")" "0" "check --out: 한 줄 줄인 표도 종료 코드는 그대로 0"
assert_eq "$(after_line "맡지 않은 줄 4–4행")" "$(sed -n 4p "$O")" "check --out: 줄인 한 줄의 글이 맡지 않은 줄 머리 아래에 있다"
assert_eq "$(tcheck "$T/x1.md")" "0" "check --out: 여러 구간에 남은 줄이 있는 표 rc 0"
assert_eq "$(after_line "맡지 않은 줄 ")" "$(sed -e 2,4d -e 9,12d "$O" | grep -v '^<!-- 출처: ' | grep -v '^[[:space:]]*$')" "check --out: 맡지 않은 줄은 출처 줄 · 빈 줄을 뺀 나머지 전부다"
[ "$(sed -e 2,4d -e 9,12d "$O" | grep -c '^<!-- 출처: ')" -gt 1 ] && [ "$(sed -e 2,4d -e 9,12d "$O" | grep -c '^[[:space:]]*$')" -gt 0 ] && ok "픽스처: 범위 밖에 출처 줄 여럿과 빈 줄이 있다" || no "픽스처: 범위 밖에 출처 줄이나 빈 줄이 없다"
cell "$T/ck-less.md" "$T/ck-un.md" E1 "배정 번호" "D2 · «ext-a» · S1"
assert_eq "$(tcheck "$T/ck-un.md")" "1" "check --out: 미배정이 있으면 rc 1"
assert_contains "$(cat "$T/out.txt")" "roadmap-table: FAIL 미배정 1" "check --out: 미배정 셈 줄"
assert_eq "$(after_line "맡지 않은 줄 4–4행")" "$(sed -n 4p "$O")" "check --out: 셈이 FAIL 이어도 원문과 맡지 않은 줄을 낸다"
ck_unknown() {  # ck_unknown <라벨> — 화면이 위험 줄과 UNKNOWN 한 줄뿐이다
  assert_eq "$(sed 's/^\(roadmap-table: UNKNOWN\) ..*/\1/' "$T/out.txt")" "$(printf 'brief-risk: OK\nroadmap-table: UNKNOWN')" "$1"
}
cell "$T/x1.md" "$T/ck-far.md" E2 "지시 원문 범위" "9–$((ck_total + 1))"
assert_eq "$(tcheck "$T/ck-far.md")" "1" "check --out: 범위가 사본 밖이면 rc 1"
ck_unknown "check --out: 범위가 사본 밖이면 UNKNOWN 한 줄뿐이다"
assert_contains "$(cat "$T/out.txt")" "E2: 지시 원문 범위 9–$((ck_total + 1))" "check --out: 사본 밖인 행과 범위를 짚는다"
assert_eq "$(tcheck "$T/x1.md" t-none)" "1" "check --out: 원자료 사본이 없으면 rc 1"
ck_unknown "check --out: 원자료 사본이 없으면 UNKNOWN 한 줄뿐이다"
assert_contains "$(cat "$T/out.txt")" "${RD}t-none/intent/original.md" "check --out: 읽지 못한 사본의 경로를 짚는다"
[ "$(snap "$W")" = "$ck_before" ] && ok "check --out 은 아무것도 쓰지 않는다" || no "check --out 이 나무를 바꿨다"
mkdir -p "$W/${RD}t-broken/intent" && printf '출처 줄이 없는 글\n' > "$W/${RD}t-broken/intent/original.md"
assert_eq "$(tcheck "$T/x1.md" t-broken)" "1" "check --out: 구간으로 읽히지 않는 사본 rc 1"
ck_unknown "check --out: 구간으로 읽히지 않는 사본이면 UNKNOWN 한 줄뿐이다"
rm -r "$W/${RD}t-broken"

# 번호만 옮긴다(E1 의 D2 를 E2 로) — 목표 · 범위는 그대로
cell "$T/x1.md" "$T/m0.md" E1 "배정 번호" "C1 · «ext-a» · S1"
cell "$T/m0.md" "$T/moved.md" E2 "배정 번호" "D2 · ST1 · K1 · RC1 · S3 · S4"
assert_eq "$(changed_rows "$T/x1.md" "$T/moved.md")" "E1 E2 " "픽스처 moved.md: 뽑은 표에서 E1 · E2 행만 바꿨다(배정 번호 칸)"
assert_eq "$(grep -c 'D2' "$W/${RD}t1/jobs/E2/sources.md")" "0" "픽스처: 옮기기 전 E2 의 sources.md 에 D2 가 없다"
# 리더가 남긴 결정 기록 줄 — 생성기가 E1 의 INTENT.md 를 같은 글로 다시 써도 이 줄이 사라져 아래 cmp 가 잡는다
printf -- '- 결정 · 2026-11-15 · 「리더가 남긴 줄」\n' >> "$W/${RD}t1/jobs/E1/INTENT.md"
assert_eq "$(grep -c '^- 결정 · 2026-11-15 · 「리더가 남긴 줄」$' "$W/${RD}t1/jobs/E1/INTENT.md")" "1" "픽스처: E1 의 INTENT.md 에 결정 기록 줄 하나"
cp "$W/${RD}t1/jobs/E1/INTENT.md" "$T/i1"
cp "$W/${RD}t1/jobs/E2/INTENT.md" "$T/i2"
assert_eq "$(tupdate "$T/moved.md")" "0" "번호만 바뀌면 rc 0"
assert_not_contains "$(cat "$T/out.txt")" "머지 여부를 확인하지 못했다" "team update: 단계를 세므로 머지 여부 알림이 없다"
assert_not_contains "$(cat "$T/out.txt")" "손으로 고칠 것" "번호만 바뀌면 손으로 고칠 것이 없다"
cmp -s "$W/${RD}t1/jobs/E1/INTENT.md" "$T/i1" && ok "AC6: INTENT.md 는 바이트 그대로" || no "AC6: INTENT.md 가 바뀌었다"
cmp -s "$W/${RD}t1/jobs/E2/INTENT.md" "$T/i2" && ok "AC6: E2 의 INTENT.md 도 바이트 그대로" || no "AC6: E2 의 INTENT.md 가 바뀌었다"
assert_file_has "$W/${RD}t1/jobs/E2/sources.md" "D2" "AC6: sources.md 는 다시 쓴다"
assert_eq "$(grep '^ids:' "$W/${RD}t1/jobs/E1/sources.md" | grep -c 'D2')" "0" "AC6: E1 의 sources.md 머리 ids 에서 D2 가 빠졌다"
assert_eq "$(check)" "0" "update 뒤에도 구조 검사를 통과한다"

# 목표가 바뀐다(E1 의 의도) + 새 에픽 E3(번호는 E2 에서 하나 옮긴다 — 범위는 original.md 안의 줄)
extract > "$T/x2.md"
assert_contains "$(grep '^| E2 ' "$T/x2.md")" "D2" "update 뒤 뽑은 표: 옮긴 D2 가 E2 행에 있다"
assert_not_contains "$(grep '^| E1 ' "$T/x2.md")" "D2" "update 뒤 뽑은 표: E1 행에는 D2 가 없다"
cell "$T/x2.md" "$T/g0.md" E1 "의도" "새 의도 글"
cell "$T/g0.md" "$T/g1.md" E2 "배정 번호" "D2 · ST1 · K1 · RC1 · S3"
{ cat "$T/g1.md"; printf '%s\n' '| E3 | 새 과제 | 묶음 | 새 과제를 연다 | 한다 열기 / 안 한다 닫기 | E2 | feature/t-e3 | 없음 | S4 | 없음 | 없음 | 13–14 |'; } > "$T/goal.md"
assert_eq "$(changed_rows "$T/x2.md" "$T/goal.md")" "E1 E2 E3 " "픽스처 goal.md: E1 의 의도 · E2 의 배정 번호(S4 를 뺐다)를 바꾸고 E3 을 더했다"
assert_eq "$(tupdate "$T/goal.md")" "4" "AC6: 목표가 바뀌면 종료 코드 4"
assert_contains "$(cat "$T/out.txt")" "손으로 고칠 것" "AC6: 고칠 내용을 낸다"
assert_contains "$(cat "$T/out.txt")" "새 의도 글" "AC6: 새 목표 글이 화면에 있다"
assert_contains "$(cat "$T/out.txt")" "과제 브랜치가 있으면" "어느 INTENT.md 를 고치는지 말한다"
assert_eq "$(sed -n '/손으로 고칠 것 — E1 /,/^    - 배포$/p' "$T/out.txt")" "$(printf '%s\n' \
  "[spec-distill] 손으로 고칠 것 — E1 의 INTENT.md(${RD}t1/jobs/E1/INTENT.md)는 다시 쓰지 않았다. 사용자 승인 뒤 아래대로 고치고 결정 기록에 \`- 결정 · <날짜> · 「…」\` 한 줄을 남긴다. 과제 브랜치가 있으면 일꾼이 돌아온 뒤 그 브랜치의 INTENT.md 를, 없으면 이 브랜치의 것을 고친다." \
  '  목표:' '    새 의도 글' '    ' '    - 범위: 폴더' '  지시 원문 범위: 2–4' '  하지 않을 것:' '    - 배포')" "AC6: 손으로 고칠 것의 글이 글자 그대로(줄마다 네 칸 들임)"
assert_eq "$(grep -c '손으로 고칠 것 — ' "$T/out.txt")" "1" "고칠 것은 목표가 바뀐 E1 하나뿐(번호만 바뀐 E2 · 새 E3 은 없다)"
cmp -s "$W/${RD}t1/jobs/E1/INTENT.md" "$T/i1" && ok "AC6: 목표가 바뀌어도 INTENT.md 는 그대로" || no "INTENT.md 를 다시 썼다"
assert_file_has "$W/${RD}t1/roadmap.md" "- 의도: 새 의도 글" "쓰기는 끝났다 — 로드맵 블록이 바뀌었다"
[ -f "$W/${RD}t1/jobs/E3/INTENT.md" ] && [ -f "$W/${RD}t1/jobs/E3/sources.md" ] && [ -f "$W/${RD}t1/jobs/E3/results/.gitkeep" ] && ok "새 과제 폴더를 만들었다" || no "새 과제 폴더가 없다"
assert_file_has "$W/${RD}t1/jobs/E3/INTENT.md" "- 범위: intent/original.md 13–14행" "새 과제의 INTENT.md 는 표의 범위를 적는다"
assert_eq "$(check)" "0" "종료 코드 4 뒤의 나무도 구조 검사를 통과한다"
assert_contains "$(cat "$T/chk.txt")" "목표" "검사가 INTENT.md 와 블록의 어긋남을 알린다"
assert_eq "$(tupdate "$T/goal.md")" "0" "같은 표로 다시: 바뀐 에픽이 없다"
assert_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "같은 표로 다시: 쓰지 않았다고 말한다"

# 범위만 바뀐 표(E2 의 범위 9–12 → 9–13) — 종료 코드 4, INTENT.md 는 그대로
hist_n() { sed -n '/^## 재분해 이력/,$p' "$W/${RD}t1/roadmap.md" | grep -c '^### '; }   # 재분해 이력 항목 수
cp "$W/${RD}t1/jobs/E2/INTENT.md" "$T/i2"
cp "$W/${RD}t1/roadmap.md" "$T/rm.r0"
cp "$W/${RD}t1/jobs/E2/sources.md" "$T/s2.r0"
h0="$(hist_n)"
[ "$h0" -ge 3 ] && ok "픽스처: 재분해 이력 항목을 센다(${h0}개)" || no "픽스처: 재분해 이력 항목 수가 이상하다(${h0})"
cell "$T/goal.md" "$T/range.md" E2 "지시 원문 범위" "9–13"
assert_eq "$(changed_rows "$T/goal.md" "$T/range.md")" "E2 " "픽스처 range.md: E2 의 범위 칸만 바꿨다"
assert_eq "$(tupdate "$T/range.md")" "4" "AC6: 범위만 바뀌어도 종료 코드 4"
assert_contains "$(cat "$T/out.txt")" "  지시 원문 범위: 9–13" "AC6: 새 범위 9–13 을 화면에 낸다"
assert_contains "$(cat "$T/out.txt")" "손으로 고칠 것 — E2 의 INTENT.md" "범위가 바뀐 E2 의 INTENT.md 를 고치라고 말한다"
assert_eq "$(grep -c '손으로 고칠 것 — ' "$T/out.txt")" "1" "범위만 바뀐 표: 고칠 것은 E2 하나뿐"
cmp -s "$W/${RD}t1/jobs/E2/INTENT.md" "$T/i2" && ok "AC6: 범위가 바뀌어도 INTENT.md 는 그대로" || no "범위가 바뀌었는데 INTENT.md 를 다시 썼다"
# 범위의 집은 INTENT.md 다 — 범위만 다르면 생성기가 쓰는 것이 없다(R-N)
cmp -s "$W/${RD}t1/roadmap.md" "$T/rm.r0" && ok "범위만 바뀐 표: 로드맵은 바이트 그대로" || no "범위만 바뀐 표인데 로드맵을 다시 썼다"
assert_eq "$(hist_n)" "$h0" "범위만 바뀐 표: 재분해 이력 항목이 늘지 않았다"
assert_contains "$(cat "$T/out.txt")" "아무것도 쓰지 않았다" "범위만 바뀐 표: 아무것도 쓰지 않았다고 말한다"
assert_not_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "범위만 바뀐 표: 종료 코드 4 인데 바뀐 것이 없다고 말하지 않는다"
assert_eq "$(tupdate "$T/range.md")" "4" "범위만 바뀐 표를 다시: 여전히 종료 코드 4"
cmp -s "$W/${RD}t1/roadmap.md" "$T/rm.r0" && ok "다시: 로드맵은 바이트 그대로" || no "다시 돌리니 로드맵이 바뀌었다"
assert_eq "$(hist_n)" "$h0" "다시: 재분해 이력 항목이 늘지 않았다"
cmp -s "$W/${RD}t1/jobs/E2/sources.md" "$T/s2.r0" && ok "다시: E2 의 sources.md 도 바이트 그대로" || no "다시 돌리니 sources.md 가 바뀌었다"
sed 's/9–12행/9–13행/' "$T/i2" > "$W/${RD}t1/jobs/E2/INTENT.md"
assert_file_has "$W/${RD}t1/jobs/E2/INTENT.md" "- 범위: intent/original.md 9–13행" "픽스처: E2 의 INTENT.md 범위를 손으로 9–13 으로 고쳤다"
assert_eq "$(tupdate "$T/range.md")" "0" "INTENT.md 를 고친 뒤 같은 표: rc 0"
assert_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "INTENT.md 를 고친 뒤 같은 표: 바뀐 에픽이 없다"
cp "$T/i2" "$W/${RD}t1/jobs/E2/INTENT.md"
# 범위 바뀜 + 번호 옮김이 한 표에 — 옮김은 이력 한 항목으로 쓰고 범위는 손으로 고칠 것, 다시 돌리면 쓰지 않는다
cell "$T/range.md" "$T/rm0.md" E1 "배정 번호" "C1 · D2 · «ext-a» · S1"
cell "$T/rm0.md" "$T/rangemove.md" E2 "배정 번호" "ST1 · K1 · RC1 · S3"
assert_eq "$(changed_rows "$T/goal.md" "$T/rangemove.md")" "E1 E2 " "픽스처 rangemove.md: E2 의 범위 9–13 과 D2 를 E2 에서 E1 로"
assert_eq "$(tupdate "$T/rangemove.md")" "4" "범위 + 번호 옮김: 종료 코드 4"
assert_eq "$(hist_n)" "$((h0 + 1))" "범위 + 번호 옮김: 재분해 이력 항목 하나만 늘었다"
assert_contains "$(cat "$T/out.txt")" "손으로 고칠 것 — E2 의 INTENT.md" "범위 + 번호 옮김: E2 의 범위를 손으로 고치라고 말한다"
assert_file_has "$W/${RD}t1/jobs/E1/sources.md" "D2" "범위 + 번호 옮김: 옮긴 번호는 썼다"
cp "$W/${RD}t1/roadmap.md" "$T/rm.r1"
assert_eq "$(tupdate "$T/rangemove.md")" "4" "범위 + 번호 옮김을 다시: 종료 코드 4"
assert_eq "$(hist_n)" "$((h0 + 1))" "범위 + 번호 옮김을 다시: 재분해 이력 항목이 늘지 않았다"
cmp -s "$W/${RD}t1/roadmap.md" "$T/rm.r1" && ok "범위 + 번호 옮김을 다시: 로드맵은 바이트 그대로" || no "범위 + 번호 옮김을 다시 돌리니 로드맵이 바뀌었다"
assert_eq "$(tupdate "$T/goal.md")" "0" "픽스처: goal.md 의 번호로 되돌린다(뒤 단언이 goal.md 상태에서 시작한다)"

# 파일 밖 범위로 바꾼 표 — 쓰지 않는다(있던 과제 · 새 과제), 거래 안의 검증이 실패하면 새 과제 폴더까지 되돌린다
before="$(snap "$W")"
cell "$T/goal.md" "$T/far.md" E2 "지시 원문 범위" "9999–10000"
assert_eq "$(changed_rows "$T/goal.md" "$T/far.md")" "E2 " "픽스처 far.md: 범위만 바뀐 표(E2 의 범위 칸만)"
assert_eq "$(tupdate "$T/far.md")" "1" "Review Focus 5: 있던 과제(E2)의 범위가 파일 밖: rc 1"
assert_contains "$(cat "$T/out.txt")" "9999–10000" "있던 과제의 범위가 파일 밖: 그 범위를 짚는다"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 쓰지 않았다 — " "범위만 바뀐 표의 범위가 파일 밖: 손으로 고칠 글 대신 쓰지 않았다고 멈춘다"
assert_not_contains "$(cat "$T/out.txt")" "손으로 고칠 것" "범위가 파일 밖: 파일 밖 범위를 손으로 적으라고 하지 않는다"
same_tree "있던 과제의 범위가 파일 밖"
E4ROW='| E4 | 넷째 과제 | 묶음 | 넷째를 연다 | 한다 넷 / 안 한다 다섯 | E2 | feature/t-e4 | 없음 | K1 | 없음 | 없음 | 2–3 |'
cell "$T/goal.md" "$T/f0.md" E2 "배정 번호" "D2 · ST1 · RC1 · S3"
{ cat "$T/f0.md"; printf '%s\n' "${E4ROW/2–3 |/9999–10000 |}"; } > "$T/far4.md"
assert_eq "$(tupdate "$T/far4.md")" "1" "새 과제(E4)의 범위가 파일 밖: rc 1"
assert_contains "$(cat "$T/out.txt")" "9999–10000" "새 과제의 범위가 파일 밖: 그 범위를 짚는다"
same_tree "새 과제의 범위가 파일 밖"
cell "$T/f0.md" "$T/u0.md" E1 "배정 번호" "«ext-a» · S1"
{ cat "$T/u0.md"; printf '%s\n' "$E4ROW"; } > "$T/unas4.md"
assert_eq "$(tupdate "$T/unas4.md")" "1" "새 과제 E4 를 더하며 C1 을 뺀 표(unassigned): rc 1"
assert_contains "$(cat "$T/out.txt")" "검증 실패" "unassigned: 쓴 뒤의 검증이 멈췄다"
assert_contains "$(cat "$T/out.txt")" "unassigned: C1" "unassigned: 사유에 C1"
same_tree "unassigned(되돌림)"
[ ! -e "$W/${RD}t1/jobs/E4" ] && ok "unassigned: 새 과제 폴더 E4 를 되돌려 지웠다" || no "unassigned: 새 과제 폴더 E4 가 남았다"

# E3 을 뺀 표 — 과제 폴더는 그대로 두고 알린다
grep -v '^| E3 ' "$T/goal.md" > "$T/n0.md"
cell "$T/n0.md" "$T/noe3.md" E2 "배정 번호" "D2 · ST1 · K1 · RC1 · S3 · S4"
assert_eq "$(changed_rows "$T/goal.md" "$T/noe3.md")" "E2 " "픽스처 noe3.md: E3 행을 지우고 S4 를 E2 로 돌렸다"
assert_eq "$(tupdate "$T/noe3.md")" "0" "E3 을 뺀 표: rc 0"
[ -f "$W/${RD}t1/jobs/E3/INTENT.md" ] && [ -f "$W/${RD}t1/jobs/E3/sources.md" ] && ok "사라진 에픽의 과제 폴더는 그대로 있다" || no "사라진 에픽의 과제 폴더를 지웠다"
assert_contains "$(cat "$T/out.txt")" "사라진 에픽 E3" "사라진 에픽 E3 을 알린다"
assert_contains "$(cat "$T/out.txt")" "${RD}t1/jobs/E3" "사라진 에픽의 과제 폴더 경로를 낸다"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 사라진 에픽 E3: 과제 폴더 ${RD}t1/jobs/E3 를 그대로 뒀다 — 필요 없으면 손으로 지운다" "사라진 에픽 알림 줄이 글자 그대로"
assert_eq "$(check)" "0" "E3 을 뺀 나무: 구조 검사 rc 0"
assert_contains "$(cat "$T/chk.txt")" "로드맵에 없는 에픽 과제 폴더" "검사가 로드맵에 없는 에픽 과제 폴더를 알린다"

# 새 에픽 E4 인데 jobs/E4/INTENT.md 가 이미 있다 — 덮어쓰지 않는다(매달린 링크여도)
mkdir -p "$W/${RD}t1/jobs/E4"
printf '# 사람이 먼저 둔 의도 파일\n' > "$W/${RD}t1/jobs/E4/INTENT.md"
cp "$W/${RD}t1/jobs/E4/INTENT.md" "$T/e4.hand"
cell "$T/noe3.md" "$T/e40.md" E2 "배정 번호" "D2 · ST1 · RC1 · S3 · S4"
{ cat "$T/e40.md"; printf '%s\n' "$E4ROW"; } > "$T/e4.md"
before="$(snap "$W")"
assert_eq "$(tupdate "$T/e4.md")" "1" "새 에픽 E4 의 INTENT.md 가 이미 있다: rc 1"
assert_contains "$(cat "$T/out.txt")" "덮어쓰지 않는다" "INTENT.md 가 이미 있다: 덮어쓰지 않는다고 말한다"
cmp -s "$W/${RD}t1/jobs/E4/INTENT.md" "$T/e4.hand" && ok "있던 E4 INTENT.md 는 바이트 그대로" || no "있던 E4 INTENT.md 를 바꿨다"
same_tree "새 에픽의 INTENT.md 가 이미 있다"
rm -- "$W/${RD}t1/jobs/E4/INTENT.md"
ln -s INTENT-gone.md "$W/${RD}t1/jobs/E4/INTENT.md"   # 레포 안을 가리키는 매달린 링크
before="$(snap "$W")"
assert_eq "$(tupdate "$T/e4.md")" "1" "새 에픽 E4 의 INTENT.md 자리가 매달린 링크: rc 1"
assert_contains "$(cat "$T/out.txt")" "덮어쓰지 않는다" "매달린 링크: 덮어쓰지 않는다고 말한다"
assert_eq "$(readlink "$W/${RD}t1/jobs/E4/INTENT.md")" "INTENT-gone.md" "매달린 링크가 그대로 있다"
[ ! -e "$W/${RD}t1/jobs/E4/INTENT-gone.md" ] && ok "매달린 링크 너머에 쓰지 않았다" || no "매달린 링크 너머에 파일이 생겼다"
same_tree "새 에픽의 INTENT.md 자리가 매달린 링크"
rm -- "$W/${RD}t1/jobs/E4/INTENT.md"
rmdir -- "$W/${RD}t1/jobs/E4"
assert_eq "$(tupdate "$T/e4.md")" "0" "자리가 비면 새 에픽 E4 를 받는다: rc 0(양의 짝)"
assert_file_has "$W/${RD}t1/jobs/E4/INTENT.md" "job: E4" "새 에픽 E4 의 INTENT.md 를 만들었다"

# 쓴 뒤의 team 나무 검사는 거래 안에서 돈다 — 손으로 깨진 INTENT.md(E1 머리의 roadmap 이 다른 파일)가 있으면 되돌린다
cp "$W/${RD}t1/jobs/E1/INTENT.md" "$T/i1.ok"
sed 's/^roadmap: .*/roadmap: elsewhere.md/' "$T/i1.ok" > "$W/${RD}t1/jobs/E1/INTENT.md"
assert_eq "$(grep -c '^roadmap: elsewhere.md$' "$W/${RD}t1/jobs/E1/INTENT.md")" "1" "픽스처: E1 INTENT.md 머리의 roadmap 을 바꿨다"
cell "$T/e4.md" "$T/e4t.md" E4 "이름" "넷째 과제 둘"
assert_eq "$(changed_rows "$T/e4.md" "$T/e4t.md")" "E4 " "픽스처 e4t.md: E4 의 이름 칸만 바꿨다"
before="$(snap "$W")"
assert_eq "$(tupdate "$T/e4t.md")" "1" "INTENT.md 가 깨진 나무에서 update: rc 1"
assert_contains "$(cat "$T/out.txt")" "team 나무 검사 실패" "INTENT.md 가 깨진 나무: 쓴 뒤의 team 나무 검사가 멈췄다"
same_tree "INTENT.md 가 깨진 나무(되돌림)"
cp "$T/i1.ok" "$W/${RD}t1/jobs/E1/INTENT.md"

# 모르는 layout 값 — extract · update 둘 다 옛 형식 규칙으로 읽지 않는다
cp "$W/${RD}t1/roadmap.md" "$T/rm.keep"
sed 's/^layout: team$/layout: no-such/' "$T/rm.keep" > "$W/${RD}t1/roadmap.md"
assert_eq "$(grep -c '^layout: no-such$' "$W/${RD}t1/roadmap.md")" "1" "픽스처: 로드맵 머리말 layout: no-such"
before="$(snap "$W")"
assert_eq "$( (extract) > "$T/out.txt" 2>&1; echo $?)" "1" "layout: no-such — extract rc 1"
assert_contains "$(cat "$T/out.txt")" "no-such" "layout: no-such — extract 가 그 값을 짚는다"
assert_not_contains "$(cat "$T/out.txt")" "| 번호 |" "layout: no-such — extract 가 옛 형식 표를 내지 않는다"
assert_eq "$(tupdate "$T/e4.md")" "1" "layout: no-such — update rc 1"
assert_contains "$(cat "$T/out.txt")" "no-such" "layout: no-such — update 가 그 값을 짚는다"
same_tree "layout: no-such"
cp "$T/rm.keep" "$W/${RD}t1/roadmap.md"

# 옛 형식 로드맵(old1)의 extract 출력에는 그 칸이 없고, 그 표에 칸을 더해 update 하면 rc 1
oupdate() { (cd "$W" && python3 "$RW" update --roadmap "${RD}old1/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
   --plan-table "$1" --date 2026-11-15 --change "옛 형식 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
(cd "$W" && python3 "$RW" extract --roadmap "${RD}old1/roadmap.md") > "$T/ox.md"
assert_grep "$(sed -n 3p "$T/ox.md")" '^\| 번호 \|.*\| 넘기는 것 \|$' "옛 형식 extract: 표 머리가 넘기는 것 칸으로 끝난다"
assert_not_contains "$(cat "$T/ox.md")" "지시 원문 범위" "옛 형식 extract: 지시 원문 범위 칸이 없다"
assert_eq "$(oupdate "$T/ox.md")" "0" "옛 형식: 뽑은 표를 그대로 받는다(양의 짝)"
assert_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "옛 형식: 뽑은 표 그대로면 쓰지 않는다"
sed -e '3s/$/ 지시 원문 범위 |/' -e '4s/$/---|/' -e '/^| P1 /s/$/ 없음 |/' -e '/^| E1 /s/$/ 2–4 |/' -e '/^| E2 /s/$/ 9–12 |/' "$T/ox.md" > "$T/ox-col.md"
assert_grep "$(sed -n 3p "$T/ox-col.md")" '\| 지시 원문 범위 \|$' "픽스처: 옛 표에 지시 원문 범위 칸을 더했다"
assert_eq "$(sed -n '5,$p' "$T/ox-col.md" | awk -F' [|] ' '{print $NF}' | tr '\n' ' ')" "없음 | 2–4 | 9–12 | " "픽스처: 더한 칸의 값은 team 표로 읽힐 값이다(결정 없음 · 묶음 줄 범위)"
cp "$W/${RD}old1/roadmap.md" "$T/old1.keep"
before="$(snap "$W")"
assert_eq "$(oupdate "$T/ox-col.md")" "1" "옛 형식 로드맵에 칸을 더한 표: rc 1(옛 형식의 표는 바뀌지 않는다)"
assert_contains "$(cat "$T/out.txt")" "분해안 표 머리" "칸을 더한 표: 표 머리가 맞지 않는다고 말한다"
cmp -s "$W/${RD}old1/roadmap.md" "$T/old1.keep" && ok "칸을 더한 표: old1 로드맵 그대로" || no "칸을 더한 표: old1 로드맵이 바뀌었다"
same_tree "옛 형식 로드맵에 칸을 더한 표"
# 옛 형식 update 의 있는 테스트는 test_roadmap_write.sh 가 그대로 잰다(고치지 않고 통과)

# create: 기록에 없는 과제 INTENT.md 자리의 매달린 링크(레포 안을 가리킨다)는 남의 파일이다 — 파일로 바꾸지 않는다
mkdir -p "$W/${RD}tl/jobs/E1"
ln -s INTENT-gone.md "$W/${RD}tl/jobs/E1/INTENT.md"
ttable "$T/tl.md" "$TP1" "$TE1" "$TE2"
before="$(snap "$W")"
assert_eq "$(tcreate "$T/tl.md" "${RD}tl")" "1" "create: 과제 INTENT.md 자리의 매달린 링크: rc 1"
assert_contains "$(cat "$T/out.txt")" "덮어쓰지 않는다" "create: 매달린 링크: 덮어쓰지 않는다고 말한다"
assert_eq "$(readlink "$W/${RD}tl/jobs/E1/INTENT.md")" "INTENT-gone.md" "create: 매달린 링크가 그대로 있다"
[ ! -e "$W/${RD}tl/jobs/E1/INTENT-gone.md" ] && ok "create: 매달린 링크 너머에 쓰지 않았다" || no "create: 매달린 링크 너머에 파일이 생겼다"
same_tree "create: 과제 INTENT.md 자리의 매달린 링크"

# create: 화면 줄(지시 원문 범위의 글) 계산은 거래 안에서 한다 — 거기서 실패하면 쓴 것을 되돌린다(「쓰지 않았다」 와 나무가 맞다)
cat > "$T/boom.py" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import roadmap_write
import team_write
def boom(*_a, **_k):
    raise RuntimeError("화면 줄 계산 실패(테스트)")
team_write.range_screen = boom
sys.exit(roadmap_write.main(sys.argv[2:]))
PY
fresh w5
b5="$(snap "$T/w5")"
rc="$( (cd "$T/w5" && python3 "$T/boom.py" "$S" create --layout team --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$T/w5.md" --out "${RD}tb" --title "팀 픽스처" --date 2026-11-14 --approval "이대로 승인 (권장)") > "$T/out.txt" 2>&1; echo $?)"
assert_eq "$rc" "1" "create: 화면 줄 계산이 실패하면 rc 1"
assert_contains "$(cat "$T/out.txt")" "화면 줄 계산 실패" "create: 화면 줄 계산 실패: 그 사유"
[ "$(snap "$T/w5")" = "$b5" ] && ok "create: 화면 줄 계산 실패: 쓴 것을 되돌렸다" || no "create: 화면 줄 계산이 실패했는데 쓴 파일이 남았다"
assert_eq "$(ttc "$T/w5" "$T/w5.md" "${RD}tb")" "0" "create: 같은 사본 · 같은 표를 그대로 돌리면 rc 0(양의 짝)"

# ── job new: 단순 작업의 과제 폴더 (AC7) ──────────────────────────────────────
# 위 블록들이 끝난 t1 — 묶음 E1 · E2 · E4 와 결정 P1 의 블록, 로드맵 밖 에픽 과제 폴더 E3 — 이 구조 검사를 통과하는 상태에서 시작한다
assert_eq "$(check)" "0" "픽스처: job new 앞의 t1 이 구조 검사를 통과한다"
assert_eq "$(sed -n '/^## 에픽/,/^## 재분해 이력/p' "$W/${RD}t1/roadmap.md" | grep '^### ' | cut -d' ' -f2 | tr '\n' ' ')" "P1 E1 E2 E4 " "픽스처: t1 로드맵의 블록 번호는 P1 · E1 · E2 · E4 다"
[ ! -e "$W/${RD}t1/jobs/P1" ] && [ -d "$W/${RD}t1/jobs/E1" ] && [ ! -e "$W/${RD}t1/jobs/fix-typo" ] && ok "픽스처: 결정 블록 P1 은 과제 폴더가 없고 E1 은 있고 fix-typo 는 아직 없다" || no "픽스처: t1 의 jobs 아래가 예상과 다르다"
head0="$(g rev-parse HEAD)"; branches0="$(g branch --list --format='%(refname)')"
atbranch() {  # atbranch <레포> <브랜치> <명령…> — 그 브랜치를 체크아웃(없으면 만든다)하고 명령을 돈 뒤 원래 브랜치로 돌아온다(만든 브랜치는 지운다)
  local repo="$1" b="$2" back rc made=0; shift 2
  back="$(git -C "$repo" rev-parse --abbrev-ref HEAD)"
  if ! git -C "$repo" checkout -q "$b" > /dev/null 2>&1; then git -C "$repo" checkout -qb "$b" > /dev/null 2>&1; made=1; fi
  "$@"; rc=$?
  git -C "$repo" checkout -q "$back" > /dev/null 2>&1
  [ "$made" = 1 ] && git -C "$repo" branch -qD "$b" > /dev/null 2>&1
  return $rc
}
jobnew_raw() { (cd "$W" && python3 "$RW" job new --roadmap "${RD}t1/roadmap.md" "$@") > "$T/out.txt" 2>&1; echo $?; }
jobnew_on() {  # jobnew_on <브랜치> <job new 인자…> — 그 브랜치를 체크아웃(없으면 만든다)하고 job new 를 부른 뒤 원래 브랜치로 돌아온다, rc 를 echo 한다
  local b="$1" back rc made=0; shift
  back="$(git -C "$W" rev-parse --abbrev-ref HEAD)"
  if ! git -C "$W" checkout -q "$b" > /dev/null 2>&1; then git -C "$W" checkout -qb "$b" > /dev/null 2>&1; made=1; fi
  local tip0; tip0="$(git -C "$W" rev-parse HEAD)"
  rc="$(jobnew_raw "$@")"
  [ "$(git -C "$W" rev-parse HEAD)" = "$tip0" ] || echo "$b: job new 뒤 브랜치 끝이 ${tip0:0:8} 에서 움직였다" >> "$T/jobnew-moved.txt"   # $(...) 안이라 no 는 집계에 닿지 않는다 — 파일로 내보내 P10 행이 읽는다
  git -C "$W" checkout -q "$back" > /dev/null 2>&1
  [ "$made" = 1 ] && git -C "$W" branch -qD "$b" > /dev/null 2>&1   # 만든 브랜치는 지운다 — job new 가 브랜치를 만들지 않는다는 행(P10)이 읽는다
  echo "$rc"
}
jobnew() {  # jobnew <job new 인자…> — --branch 의 브랜치에서 부른다(job new 는 지금 브랜치가 --branch 와 같아야 한다)
  local b="" prev=""
  for a in "$@"; do [ "$prev" = "--branch" ] && b="$a"; prev="$a"; done
  if [ -n "$b" ]; then jobnew_on "$b" "$@"; else jobnew_raw "$@"; fi
}
printf '줄 하나\n## 하지 않을 것\n{{JOB}} 그대로\r\n끝 줄바꿈 없음' > "$T/said.bin"
assert_eq "$(jobnew --name fix-typo --branch fix/typo --paths "a/b.py, docs/c.md" --goal "오타를 고친다" --not "코드 동작 바꾸기" < "$T/said.bin")" "0" "AC7: job new rc 0"
J="$W/${RD}t1/jobs/fix-typo"
assert_eq "$(sed -n 1,8p "$J/INTENT.md")" "$(printf -- '---\ntype: job\njob: fix-typo\nkind: task\nroadmap: %st1/roadmap.md\nbranch: fix/typo\npaths: [a/b.py, docs/c.md]\n---' "$RD")" "AC7: 머리"
[ -f "$J/results/.gitkeep" ] && ok "AC7: results/ 를 만든다" || no "AC7: results/ 없음"
cat > "$T/sec.py" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import team_files as F
s = F.intent_sections(open(sys.argv[2], "rb").read().decode("utf-8"))
print(s["지시 원문"].encode("utf-8") == open(sys.argv[3], "rb").read(), s["목표"], s["하지 않을 것"], repr(s["결정 기록"]))
PY
assert_eq "$(python3 "$T/sec.py" "$S" "$J/INTENT.md" "$T/said.bin")" "True 오타를 고친다 - 코드 동작 바꾸기 ''" "AC7: 지시 원문이 받은 글과 바이트가 같다(제목 꼴 줄 · 자리표 · CRLF · 끝 줄바꿈 없음)"
assert_eq "$(check)" "0" "task 과제 폴더가 든 나무도 구조 검사를 통과한다(범위 검사의 대상이 아니다)"
[ ! -e "$J/sources.md" ] && ok "task 에는 sources.md 가 없다" || no "task 에 sources.md 가 있다"
assert_eq "$(tree_of "$J")" "$(printf './INTENT.md\n./results/.gitkeep')" "AC7: 과제 폴더에는 INTENT.md 와 결과 폴더의 빈 파일만 있다"
assert_contains "$(cat "$T/out.txt")" "${RD}t1/jobs/fix-typo" "job new 가 만든 과제 폴더 경로를 화면에 낸다"
assert_eq "$(grep -c '^{{JOB}} 그대로' "$J/INTENT.md")" "1" "받은 말의 {{JOB}} 은 자리표로 다시 읽지 않는다(글자 그대로)"
assert_eq "$(g rev-parse HEAD)" "$head0" "P10: job new 는 커밋하지 않는다"
[ ! -s "$T/jobnew-moved.txt" ] && ok "P10: job new 는 커밋하지 않는다 — job new 를 돌린 브랜치의 끝도 그대로다" || no "P10: job new 는 커밋하지 않는다 — job new 를 돌린 브랜치의 끝이 움직였다: $(cat "$T/jobnew-moved.txt")"
assert_eq "$(g branch --list --format='%(refname)')" "$branches0" "P10: job new 는 브랜치를 만들지 않는다"
cp "$J/INTENT.md" "$T/fix-typo.intent"

#  · --not 없이 → 하지 않을 것이 「- 없음」 · --not 을 여럿 주면 한 줄씩
printf '둘째 일을 한다\n' > "$T/said2.txt"
assert_eq "$(jobnew --name no-not --branch fix/no-not --paths "x.py" --goal "둘째 목표" < "$T/said2.txt")" "0" "--not 없이: rc 0"
assert_eq "$(python3 "$T/sec.py" "$S" "$W/${RD}t1/jobs/no-not/INTENT.md" "$T/said2.txt")" "True 둘째 목표 - 없음 ''" "--not 없이: 하지 않을 것이 「- 없음」 (받은 말의 끝 줄바꿈도 그대로)"
assert_eq "$(jobnew --name two-not --branch fix/two-not --paths "y.py" --goal "셋째 목표" --not "가 하기" --not "나 하기" < "$T/said2.txt")" "0" "--not 둘: rc 0"
assert_eq "$(sed -n '/^## 하지 않을 것$/,/^## 결정 기록$/p' "$W/${RD}t1/jobs/two-not/INTENT.md")" "$(printf '## 하지 않을 것\n\n- 가 하기\n- 나 하기\n\n## 결정 기록')" "--not 둘: 한 줄씩 「- 」 를 붙여 준 순서로"
assert_eq "$(check)" "0" "task 과제 폴더 셋이 든 나무도 구조 검사를 통과한다"

assert_eq "$(jobnew_on main --name off-branch --branch fix/elsewhere --paths src/a.txt --goal x < "$T/said.bin")" "1" "AC9 다른 브랜치에서 부른 job new: rc 1"
assert_contains "$(cat "$T/out.txt")" "지금 브랜치(main)가 --branch(fix/elsewhere)와 다르다" "AC9 다른 브랜치: 사유"
[ ! -e "$W/${RD}t1/jobs/off-branch" ] && ok "AC9 다른 브랜치: 과제 폴더를 만들지 않았다" || no "AC9 다른 브랜치: 과제 폴더가 생겼다"
mkdir -p "$W/src" && printf 'x\n' > "$W/src/a.txt"
assert_eq "$(jobnew_on fix/dir --name dir-noslash --branch fix/dir --paths src --goal x < "$T/said.bin")" "1" "AC9 끝 / 없는 폴더 paths: rc 1"
assert_contains "$(cat "$T/out.txt")" "--paths 의 src 는 폴더다" "AC9 끝 / 없는 폴더: 사유"
assert_eq "$(jobnew_on fix/dir --name dir-slash --branch fix/dir --paths src/ --goal x < "$T/said.bin")" "0" "AC9 양성: 바른 브랜치 · 끝 / 붙은 폴더는 rc 0(Review Focus 5)"
rm -r "$W/${RD}t1/jobs/dir-slash" "$W/src"
#  · 실패한 경우마다 jobs/ 아래 나무가 그대로다 — 경우마다 부르기 직전의 레포 전체(.git 밖)의 폴더 · 파일 내용 · 링크와 견준다
jin() {  # jin <기대 rc> <말> <라벨> <받은 말 파일> [job new 인자…] — rc · 말 · 나무 그대로를 단언한다
  local want="$1" says="$2" label="$3" said="$4"; shift 4
  before="$(snap "$W")"
  assert_eq "$(jobnew "$@" < "$said")" "$want" "${label}: rc ${want}"
  assert_contains "$(cat "$T/out.txt")" "$says" "${label}: 「${says}」"
  same_tree "$label"
}
jfail() { local want="$1" says="$2" label="$3"; shift 3; jin "$want" "$says" "$label" "$T/said.bin" "$@"; }   # jfail — 받은 말 said.bin 으로 jin
#  · --name worker / leader → rc 1 「역할 이름」 (AC7)
for n in worker leader; do
  jfail 1 "역할 이름" "AC7: --name ${n}" --name "$n" --branch fix/x --paths a.py --goal "목표"
  assert_not_contains "$(cat "$T/out.txt")" "검사 실패" "AC7: --name ${n}: 쓰기 전에 이름에서 멈춘다(쓴 뒤의 나무 검사가 아니다)"
done
#  · --name fix-typo 다시 → rc 1 「이미 있다」, 파일 그대로 (AC7)
jfail 1 "이미 있다" "AC7: --name fix-typo 다시" --name fix-typo --branch fix/other --paths z.py --goal "다른 목표"
assert_not_contains "$(cat "$T/out.txt")" "검사 실패" "AC7: --name fix-typo 다시: 쓰기 전에 멈춘다"
cmp -s "$J/INTENT.md" "$T/fix-typo.intent" && ok "AC7: 있던 fix-typo 의 INTENT.md 는 바이트 그대로" || no "AC7: 있던 fix-typo 의 INTENT.md 가 바뀌었다"
#  · 과제 폴더 자리가 매달린 링크여도 「이미 있다」 (lexists)
ln -s gone-folder "$W/${RD}t1/jobs/dangle"
jfail 1 "이미 있다" "과제 폴더 자리가 매달린 링크" --name dangle --branch fix/x --paths a.py --goal "목표"
assert_eq "$(readlink "$W/${RD}t1/jobs/dangle")" "gone-folder" "매달린 링크가 그대로 있다"
[ ! -e "$W/${RD}t1/jobs/gone-folder" ] && ok "매달린 링크 너머에 폴더를 만들지 않았다" || no "매달린 링크 너머에 폴더가 생겼다"
rm -- "$W/${RD}t1/jobs/dangle"
#  · --name E1(에픽 번호) · --name P1(결정 블록 번호 — 폴더는 없다) → rc 1
jfail 1 "블록 번호" "--name E1(묶음 블록 번호)" --name E1 --branch fix/x --paths a.py --goal "목표"
jfail 1 "블록 번호" "--name P1(결정 블록 번호 — 과제 폴더가 없다)" --name P1 --branch fix/x --paths a.py --goal "목표"
jfail 1 "블록 번호" "--name p1(대소문자만 다른 블록 번호)" --name p1 --branch fix/x --paths a.py --goal "목표"
#  · --name "a/b" · ".x" · "한글" → rc 1
for n in "a/b" ".x" "한글"; do
  jfail 1 "작업 이름" "--name ${n}" --name "$n" --branch fix/x --paths a.py --goal "목표"
  assert_not_contains "$(cat "$T/out.txt")" "검사 실패" "--name ${n}: 쓰기 전에 이름에서 멈춘다"
done
[ ! -e "$W/${RD}t1/jobs/a" ] && ok "--name a/b: jobs 아래에 a 폴더를 만들지 않았다" || no "--name a/b: a 폴더가 생겼다"
#  · 빈 표준 입력 → rc 1 「받은 말이 비었다」 (Review Focus 3)
jin 1 "받은 말이 비었다" "빈 표준 입력" /dev/null --name empty-in --branch fix/x --paths a.py --goal "목표"
printf ' \r\n\n' > "$T/blank.txt"
jin 1 "받은 말이 비었다" "공백 · 줄바꿈뿐인 표준 입력" "$T/blank.txt" --name blank-in --branch fix/x --paths a.py --goal "목표"
#  · UTF-8 이 아닌 바이트 → rc 1
printf '앞 글 \377\376 뒤 글\n' > "$T/bad-utf8.bin"
jin 1 "UTF-8 이 아니다" "UTF-8 이 아닌 표준 입력" "$T/bad-utf8.bin" --name bad-in --branch fix/x --paths a.py --goal "목표"
#  · --goal 에 줄바꿈 · --branch 가 빈 글 · --paths 가 비었거나 원소에 `[` `]` `,` 줄바꿈 → rc 2
jfail 2 "--goal" "--goal 에 줄바꿈" --name u1 --branch fix/x --paths a.py --goal $'첫 줄\n둘째 줄'
jfail 2 "--goal" "--goal 이 빈 글" --name u1 --branch fix/x --paths a.py --goal ""
jfail 2 "--branch" "--branch 가 빈 글" --name u1 --branch "" --paths a.py --goal "목표"
jfail 2 "--branch" "--branch 에 줄바꿈" --name u1 --branch $'fix/x\nfix/y' --paths a.py --goal "목표"
jfail 2 "--paths" "--paths 가 빈 글" --name u1 --branch fix/x --paths "" --goal "목표"
jfail 2 "--paths" "--paths 원소에 [" --name u1 --branch fix/x --paths "a[0].py" --goal "목표"
jfail 2 "--paths" "--paths 원소에 ]" --name u1 --branch fix/x --paths "a.py, b]" --goal "목표"
jfail 2 "--paths" "--paths 에 빈 원소(쉼표가 겹친다)" --name u1 --branch fix/x --paths "a.py,,b.py" --goal "목표"
jfail 2 "--paths" "--paths 에 빈 원소(끝 쉼표)" --name u1 --branch fix/x --paths "a.py," --goal "목표"
jfail 2 "--paths" "--paths 원소에 줄바꿈" --name u1 --branch fix/x --paths $'a.py\nb.py' --goal "목표"
#  · --not 에 줄바꿈 → rc 2 (하지 않을 것 칸은 한 줄에 하나)
jfail 2 "--not" "--not 에 줄바꿈" --name u1 --branch fix/x --paths a.py --goal "목표" --not $'가\n- 나'
jfail 2 "--not" "--not 이 빈 글" --name u1 --branch fix/x --paths a.py --goal "목표" --not ""
[ ! -e "$W/${RD}t1/jobs/u1" ] && ok "사용법 오류: 과제 폴더 u1 을 만들지 않았다" || no "사용법 오류인데 u1 폴더가 생겼다"
# 한 줄 값이 칸 제목 꼴이면 쓰기 전에 되읽어 멈춘다(받은 말 안의 제목 꼴 줄은 위 AC7 처럼 그대로 받는다)
jfail 1 "되읽히지 않는다" "--goal 이 「## 지시 원문」" --name goal-head --branch fix/x --paths a.py --goal "## 지시 원문"
#  · 옛 형식 로드맵(old1)에 → rc 1 「team 형식 로드맵이 아니다」
before="$(snap "$W")"
assert_eq "$( (cd "$W" && python3 "$RW" job new --roadmap "${RD}old1/roadmap.md" --name old-job --branch fix/x --paths a.py --goal "목표" < "$T/said.bin") > "$T/out.txt" 2>&1; echo $?)" "1" "옛 형식 로드맵(old1): rc 1"
assert_contains "$(cat "$T/out.txt")" "team 형식 로드맵이 아니다" "옛 형식 로드맵: 「team 형식 로드맵이 아니다」"
[ ! -e "$W/${RD}old1/jobs" ] && ok "옛 형식 로드맵: old1 아래에 과제 폴더를 만들지 않았다" || no "옛 형식 로드맵: old1 아래에 과제 폴더가 생겼다"
same_tree "옛 형식 로드맵(old1)"
# 모르는 layout 값 — 옛 형식으로도 team 형식으로도 읽지 않는다
cp "$W/${RD}t1/roadmap.md" "$T/rm.job"
sed 's/^layout: team$/layout: no-such/' "$T/rm.job" > "$W/${RD}t1/roadmap.md"
assert_eq "$(grep -c '^layout: no-such$' "$W/${RD}t1/roadmap.md")" "1" "픽스처: t1 로드맵 머리말 layout: no-such"
jfail 1 "no-such" "layout: no-such 인 로드맵" --name lay-job --branch fix/x --paths a.py --goal "목표"
cp "$T/rm.job" "$W/${RD}t1/roadmap.md"
# 쓴 뒤의 team 나무 검사가 실패하면 되돌린다 — 손으로 깨진 E1 INTENT.md(머리 roadmap 이 다른 파일)
sed 's/^roadmap: .*/roadmap: elsewhere.md/' "$T/i1.ok" > "$W/${RD}t1/jobs/E1/INTENT.md"
assert_eq "$(grep -c '^roadmap: elsewhere.md$' "$W/${RD}t1/jobs/E1/INTENT.md")" "1" "픽스처: E1 INTENT.md 머리의 roadmap 을 바꿨다"
jfail 1 "검사 실패" "쓴 뒤의 team 나무 검사 실패" --name chk-job --branch fix/x --paths a.py --goal "목표"
[ ! -e "$W/${RD}t1/jobs/chk-job" ] && ok "team 나무 검사 실패: 새 과제 폴더 chk-job 을 되돌려 지웠다" || no "team 나무 검사 실패: chk-job 폴더가 남았다"
cp "$T/i1.ok" "$W/${RD}t1/jobs/E1/INTENT.md"
assert_eq "$(jobnew --name chk-job --branch fix/x --paths a.py --goal "목표" < "$T/said.bin")" "0" "E1 을 되돌린 뒤 같은 job new: rc 0(양의 짝)"
assert_eq "$(check)" "0" "job new 를 마친 t1 이 구조 검사를 통과한다"
assert_eq "$(g rev-parse HEAD)" "$head0" "P10: 실패 · 성공을 거친 뒤에도 커밋이 없다"
[ ! -s "$T/jobnew-moved.txt" ] && ok "P10: 실패 · 성공을 거친 뒤에도 커밋이 없다 — job new 를 돌린 브랜치의 끝도 그대로다" || no "P10: 실패 · 성공을 거친 뒤에도 커밋이 없다 — job new 를 돌린 브랜치의 끝이 움직였다: $(cat "$T/jobnew-moved.txt")"

# ── 읽지 못한 까닭 — 끊어진 링크 · 파일이 아닌 경로는 어긋남(1), 권한 같은 읽기 실패는 검사 불가(3) (AC11) ──────────
why() {  # why <기대 rc> <경로> <까닭의 앞> <라벨>
  assert_eq "$(check)" "$1" "까닭: $4 — 종료 코드"
  assert_contains "$(cat "$T/chk.txt")" "$2: $3" "까닭: $4"
}
for f in "${RD}t1/RULES.md" "${RD}t1/intent/original.md" "${RD}t1/jobs/E1/INTENT.md" "${RD}t1/jobs/E1/sources.md" "${RD}worker/CLAUDE.md"; do
  mv "$W/$f" "$T/kept" && ln -s nowhere.md "$W/$f"; why 1 "$f" "가리키는 파일이 없는 링크" "끊어진 링크 ${f##*/}"
  rm "$W/$f"; why 1 "$f" "없다" "없는 파일 ${f##*/}"
  mkdir "$W/$f"; why 1 "$f" "파일이 아니다" "파일 자리가 폴더 ${f##*/}"; rmdir "$W/$f"
  cp "$T/kept" "$W/$f"
  if [ "$(id -u)" != 0 ]; then
    chmod 000 "$W/$f"; why 3 "$f" "읽지 못했다 — " "읽기 실패 ${f##*/}"; chmod 644 "$W/$f"
  fi
  assert_eq "$(check)" "0" "까닭: 되돌리면 통과 ${f##*/}"
done
cp "$W/${RD}t1/jobs/E1/INTENT.md" "$T/kept"; printf '\377\n' >> "$W/${RD}t1/jobs/E1/INTENT.md"
why 1 "${RD}t1/jobs/E1/INTENT.md" "UTF-8 이 아니다" "UTF-8 이 아닌 INTENT.md"; cp "$T/kept" "$W/${RD}t1/jobs/E1/INTENT.md"
if [ "$(id -u)" != 0 ]; then
  chmod 000 "$W/${RD}t1/jobs/E1"; assert_eq "$(check)" "3" "까닭: 과제 폴더를 읽지 못하면 3"
  assert_not_contains "$(cat "$T/chk.txt")" "Traceback" "까닭: 과제 폴더를 읽지 못해도 죽지 않는다"; chmod 755 "$W/${RD}t1/jobs/E1"
  chmod 311 "$W/${RD}t1/jobs/E1"; why 3 "${RD}t1/jobs/E1" "읽지 못했다 — " "이름 목록만 읽지 못하는 과제 폴더"; chmod 755 "$W/${RD}t1/jobs/E1"
  chmod 311 "$W/${RD}t1/jobs"; why 3 "${RD}t1/jobs" "읽지 못했다 — " "이름 목록을 읽지 못하는 jobs"; chmod 755 "$W/${RD}t1/jobs"
  chmod 444 "$W/${RD}t1/jobs"; why 3 "${RD}t1/jobs/E1/results" "읽지 못했다 — " "결과 폴더가 있는지 알 수 없다"
  why 3 "${RD}t1/jobs/E3" "읽지 못했다 — " "블록 없는 이름이 폴더인지 알 수 없다"; chmod 755 "$W/${RD}t1/jobs"
  for at in "000 ${RD}t1" "444 ${RD}t1" "000 ${RD%/}"; do   # 로드맵까지 닿지 못하는 폴더
    chmod "${at%% *}" "$W/${at#* }"; why 3 "${RD}t1/roadmap.md" "읽지 못했다 — " "읽을 수 없는 폴더 ${at}"
    assert_not_contains "$(cat "$T/chk.txt")" "Traceback" "까닭: 읽을 수 없는 폴더 ${at} — 죽지 않는다"; chmod 755 "$W/${at#* }"
  done
  # 생성기는 검사 불가면 쓰지 않고 멈춘다
  chmod 000 "$W/${RD}t1/RULES.md"; assert_eq "$(orig)" "1" "까닭: 규칙 파일을 읽지 못하면 original 은 멈춘다"
  assert_contains "$(cat "$T/out.txt")" "검사 불가 — ${RD}t1/RULES.md: 읽지 못했다 — " "까닭: original 이 그 까닭을 말한다"; chmod 644 "$W/${RD}t1/RULES.md"
else
  echo "알림: root 로 돌아 권한이 막지 않는다 — 읽기 실패 사례를 건너뛰었다"
fi
assert_eq "$(check)" "0" "까닭: 권한을 되돌린 t1 이 통과한다"

# ── 출처 커밋이 사라진 팀 폴더 (최종 리뷰 Important 1) ────────────────────────────
# 브랜치에서 framing audit 을 고쳐 커밋 → create --layout team → 그 브랜치를 squash 로 main 에 머지 → 새 clone.
# 새 clone 에는 원자료 사본이 적은 출처 커밋이 없다. 같은 바이트의 나무를 출처 커밋이 남은 사본(sq)에서 양의 짝으로 잰다.
sqcheck() { (cd "$1" && python3 "$S/team_layout.py" check --roadmap "${RD}sq/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }   # sqcheck <레포>
sqorig() { (cd "$1" && python3 "$RW" original --brief docs/iv/t-brief-interview.md --out "${RD}sq") > "$T/out.txt" 2>&1; echo $?; }   # sqorig <레포>
squpdate() {  # squpdate <레포> <표> — 그 레포의 sq 로드맵을 다시 나눈다, rc 를 echo 한다
  (cd "$1" && python3 "$RW" update --roadmap "${RD}sq/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$2" --date 2026-11-15 --change "출처 커밋 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
sqjob() { atbranch "$1" fix/sq sqjob_raw "$1"; }
sqjob_raw() {  # sqjob <레포> — 그 레포의 sq 로드맵에 단순 작업 sq-job 을 만든다(fix/sq 에서), rc 를 echo 한다
  (cd "$1" && python3 "$RW" job new --roadmap "${RD}sq/roadmap.md" --name sq-job --branch fix/sq --paths a.py --goal "출처 커밋 과제" < "$T/said2.txt") > "$T/out.txt" 2>&1; echo $?; }
sqmoved() {  # sqmoved <레포> <새 표> — 그 레포의 sq 표를 뽑아 D2 를 E1 에서 E2 로 옮긴 표
  (cd "$1" && python3 "$RW" extract --roadmap "${RD}sq/roadmap.md") > "$T/sqx.md"
  cell "$T/sqx.md" "$T/sqx0.md" E1 "배정 번호" "C1 · «ext-a» · S1" && cell "$T/sqx0.md" "$2" E2 "배정 번호" "D2 · ST1 · K1 · RC1 · S3 · S4"
}
fresh sq
gx "$T/sq" checkout -qb feature/sq
printf '초안 단락 둘.\n' >> "$T/sq/docs/iv/t-seed-interview.audit.md"   # 긴 초안 절만 — 옮길 두 절의 바이트는 main 과 같다
gx "$T/sq" add -- docs/iv && gx "$T/sq" commit -qm sq-src
src_commit="$(gx "$T/sq" rev-parse HEAD)"
assert_eq "$(ttc "$T/sq" "$T/sq.md" "${RD}sq")" "0" "출처 커밋 픽스처: 브랜치에서 create --layout team rc 0"
gx "$T/sq" add -- "${RD}sq" && gx "$T/sq" commit -qm sq-team
gx "$T/sq" checkout -q main && gx "$T/sq" merge -q --squash feature/sq > /dev/null && gx "$T/sq" commit -qm sq-squash && gx "$T/sq" push -q origin main
stamp="$(grep -m1 '^<!-- 출처: docs/iv/t-seed-interview.audit.md@' "$T/sq/${RD}sq/intent/original.md" | sed 's/^<!-- 출처: [^@]*@\([0-9a-f]*\) .*/\1/')"
assert_eq "$stamp" "$src_commit" "출처 커밋 픽스처: framing 구간의 출처 커밋은 브랜치의 커밋이다"
git clone -q "$T/sq.git" "$T/sq2"
git -C "$T/sq" cat-file -e "${stamp}^{commit}" 2>/dev/null && ok "출처 커밋 픽스처: 머지한 사본(sq)에는 그 커밋이 있다(양성 대조)" || no "출처 커밋 픽스처: sq 에 그 커밋이 없다"
git -C "$T/sq2" cat-file -e "${stamp}^{commit}" 2>/dev/null && no "출처 커밋 픽스처: 새 clone 에 그 커밋이 남았다 — 픽스처가 읽히는 커밋으로 무너졌다" || ok "출처 커밋 픽스처: 새 clone 에는 그 커밋이 없다"
cmp -s "$T/sq/${RD}sq/intent/original.md" "$T/sq2/${RD}sq/intent/original.md" && ok "출처 커밋 픽스처: 두 사본의 원자료 사본이 같은 바이트다" || no "출처 커밋 픽스처: 두 사본의 원자료 사본이 다르다"
sqmoved "$T/sq2" "$T/sq2-moved.md"
# 양의 짝 — 출처 커밋이 남은 sq(같은 나무)에서는 같은 명령이 검사 불가를 내지 않는다
assert_eq "$(sqcheck "$T/sq")" "0" "양의 짝(sq): check rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "검사 불가" "양의 짝(sq): check 에 「검사 불가」 가 없다"
assert_not_contains "$(cat "$T/chk.txt")" "를 읽지 못해 기준" "대체 대조: 출처 커밋이 읽혀도 기준 · HEAD 의 조상이 아니면(squash 뒤) 「읽지 못해」 라 하지 않는다"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${stamp:0:12} 가 기준 · HEAD 의 조상이 아니어서 기준 refs/remotes/origin/HEAD 의 같은 줄과 견줬다 — 같다" "대체 대조(sq): squash 뒤 남은 출처 커밋도 기준과 견준다 — 새 clone(sq2)과 판정이 같다"
assert_eq "$(sqorig "$T/sq")" "0" "양의 짝(sq): original rc 0"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "양의 짝(sq): original 에 「검사 불가」 가 없다"
assert_eq "$(ttc "$T/sq" "$T/sq.md" "${RD}sq")" "0" "양의 짝(sq): create 다시 rc 0"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "양의 짝(sq): create 에 「검사 불가」 가 없다"
sqmoved "$T/sq" "$T/sq-moved.md"
assert_eq "$(squpdate "$T/sq" "$T/sq-moved.md")" "0" "양의 짝(sq): update rc 0"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "양의 짝(sq): update 에 「검사 불가」 가 없다"
assert_not_contains "$(cat "$T/out.txt")" "목표 칸이" "양의 짝(sq): 번호만 옮긴 update 에는 목표 칸 알림이 없다"
assert_eq "$(sqjob "$T/sq")" "0" "양의 짝(sq): job new rc 0"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "양의 짝(sq): job new 에 「검사 불가」 가 없다"
# update 가 team 나무 검사의 알림을 화면에 낸다 — E1 의 의도만 바꾸면 INTENT.md 는 그대로라 목표 칸 알림이 난다
(cd "$T/sq" && python3 "$RW" extract --roadmap "${RD}sq/roadmap.md") > "$T/sqg0.md"
cell "$T/sqg0.md" "$T/sq-goal.md" E1 "의도" "출처 커밋 새 의도"
assert_eq "$(squpdate "$T/sq" "$T/sq-goal.md")" "4" "update · 의도를 바꿨다: 종료 코드 4"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] ${RD}sq/jobs/E1/INTENT.md: 목표 칸이 로드맵의 의도 · 범위와 다르다" "update: team 나무 검사의 알림 줄을 화면에 낸다"
# 새 clone(sq2) — 출처 커밋을 읽지 못한다. 옮긴 두 절의 바이트는 기본 브랜치와 같다 → 기준의 같은 줄과 견줘 통과한다(B22)
assert_eq "$(sqcheck "$T/sq2")" "0" "대체 대조: 출처 커밋이 없어도 기준의 같은 줄과 같으면 check rc 0"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/iv/t-seed-interview.audit.md · 원문 " "출처 커밋이 없다: check 가 그 구간의 출처 경로와 절 이름을 낸다"
assert_eq "$(grep -c "출처 커밋 ${stamp:0:12} 를 읽지 못해 기준 refs/remotes/origin/HEAD 의 같은 줄과 견줬다 — 같다" "$T/chk.txt")" "2" "대체 대조: 구간마다 알림 한 줄(원문 · 질문 전체)"
assert_not_contains "$(cat "$T/chk.txt")" "검사 불가" "대체 대조: 통과하면 검사 불가가 없다"
sq2_note="출처 커밋 ${stamp:0:12} 를 읽지 못해 기준 refs/remotes/origin/HEAD 의 같은 줄과 견줬다 — 같다"
b_u="$(snap "$T/sq2")"
assert_eq "$(squpdate "$T/sq2" "$T/sq2-moved.md")" "0" "대체 대조: update 가 쓴다"
[ "$(snap "$T/sq2")" != "$b_u" ] && ok "대체 대조: update 가 나무를 바꿨다(쓴다)" || no "대체 대조: update 가 rc 0 인데 나무가 그대로다"
assert_contains "$(cat "$T/out.txt")" "를 읽지 못해 기준 " "대체 대조: update 가 알림을 화면에 낸다"
assert_eq "$(grep -c "$sq2_note" "$T/out.txt")" "2" "대체 대조: update 의 알림은 구간마다 그 출처 커밋을 짚는다"
b_c="$(snap "$T/sq2")"
assert_eq "$(ttc "$T/sq2" "$T/sq.md" "${RD}sq")" "0" "대체 대조: create 다시 rc 0"
[ "$(snap "$T/sq2")" != "$b_c" ] && ok "대체 대조: create 가 나무를 바꿨다(쓴다)" || no "대체 대조: create 가 rc 0 인데 나무가 그대로다"
assert_eq "$(grep -c "$sq2_note" "$T/out.txt")" "2" "대체 대조: create 가 구간마다 알림을 화면에 낸다"
b_o="$(snap "$T/sq2")"
assert_eq "$(sqorig "$T/sq2")" "0" "대체 대조: original rc 0"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "대체 대조: original 에 검사 불가 줄이 없다"
assert_eq "$(grep -c "$sq2_note" "$T/out.txt")" "2" "대체 대조: original 이 구간마다 알림을 화면에 낸다"
[ "$(snap "$T/sq2")" = "$b_o" ] && ok "출처 커밋이 없다: original 은 쓰지 않았다(사본이 이미 출처와 같다)" || no "출처 커밋이 없다: original 이 나무를 바꿨다"
assert_eq "$(sqjob "$T/sq2")" "0" "대체 대조: job new rc 0"
assert_eq "$(grep -c "$sq2_note" "$T/out.txt")" "2" "대체 대조: job new 가 구간마다 알림을 화면에 낸다"
[ -f "$T/sq2/${RD}sq/jobs/sq-job/INTENT.md" ] && [ -f "$T/sq2/${RD}sq/jobs/sq-job/results/.gitkeep" ] && ok "출처 커밋이 없다: job new 가 과제 폴더를 만들었다" || no "출처 커밋이 없다: job new 가 과제 폴더를 만들지 않았다"
assert_not_contains "$(cat "$T/out.txt")" "검사 불가" "대체 대조: job new 에 검사 불가 줄이 없다"

# ── 대체 대조: 기준과도 다른 경우 · 기준에 파일이 없는 경우 · 기준을 모르는 경우 ─────────────
# 기준을 바꾸는 커밋은 모두 sq 의 main 에 쌓아 push 하고, 갈래마다 그 뒤 새 clone 을 뜬다. 출처 커밋은 어느 clone 에도 없다.
sqcheckb() { (cd "$1" && python3 "$S/team_layout.py" check --roadmap "${RD}sq/roadmap.md" --base "$2") > "$T/chk.txt" 2>&1; echo $?; }   # sqcheckb <레포> <ref>
FA=docs/iv/t-seed-interview.audit.md
cp "$T/sq/$FA" "$T/fa.orig"
git clone -q "$T/sq.git" "$T/sq5"   # sq5 — 기준을 고치기 전에 떠 둔다: 지역 main 의 두 절이 사본과 같다
# sq3 — 기준의 「원문」 절 안 한 줄에서 글자 하나만 바꾼다(줄 수는 그대로)
sed 's/역할마다 문서를 둔다/역할마다 문서도 둔다/' "$T/fa.orig" > "$T/sq/$FA"
assert_eq "$(diff "$T/fa.orig" "$T/sq/$FA" | grep -c '^>')" "1" "대체 대조 픽스처(sq3): 기준 사본에서 한 줄만 바뀌었다"
assert_eq "$(wc -l < "$T/sq/$FA")" "$(wc -l < "$T/fa.orig")" "대체 대조 픽스처(sq3): 줄 수는 그대로다"
gx "$T/sq" commit -qm sq-base-char -- "$FA" && gx "$T/sq" push -q origin main
git clone -q "$T/sq.git" "$T/sq3"
git -C "$T/sq3" cat-file -e "${stamp}^{commit}" 2>/dev/null && no "대체 대조 픽스처(sq3): 출처 커밋이 남았다" || ok "대체 대조 픽스처(sq3): 출처 커밋이 없다"
assert_eq "$(sqcheck "$T/sq3")" "0" "대체 대조: 기준의 같은 줄과 다르나 기준 이력의 같은 줄과 같으면 check rc 0"
assert_eq "$(grep -c '검사 불가 — ' "$T/chk.txt")" "0" "대체 대조: 기준 이력에서 찾으면 검사 불가 줄이 없다"
assert_eq "$(grep -c '^\[spec-distill\] 알림: .*· 원문 .*기준 이력의 커밋 ' "$T/chk.txt")" "1" "대체 대조: 바뀐 원문 구간은 기준 이력의 커밋을 짚는 알림 한 줄(첫머리 「알림: 」)"
assert_contains "$(cat "$T/chk.txt")" "의 같은 줄과는 다르나 기준 이력의 커밋 " "대체 대조: 기준과 다르나 이력과 같다고 적는다"
assert_eq "$(grep ' 의 같은 줄과 견줬다 — 같다' "$T/chk.txt" | grep -c '· 질문 전체 ')" "1" "대체 대조: 그대로인 질문 전체 구간은 알림 「 — 같다」"
assert_not_contains "$(cat "$T/chk.txt")" "바이트가 다르다" "대체 대조: 기준과 다른 것은 어긋남(1)이 아니다"
sqmoved "$T/sq3" "$T/sq3-moved.md"
b_sq3="$(snap "$T/sq3")"
assert_eq "$(squpdate "$T/sq3" "$T/sq3-moved.md")" "0" "대체 대조: 기준 이력에서 찾으면 update rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: " "대체 대조: update 가 이력 알림을 화면에 낸다"
assert_contains "$(cat "$T/out.txt")" "기준 이력의 커밋 " "대체 대조: update 의 알림이 이력의 커밋을 짚는다"
[ "$(snap "$T/sq3")" != "$b_sq3" ] && ok "대체 대조: 기준 이력에서 찾으면 update 가 나무를 바꿨다(쓴다)" || no "대체 대조: update 가 rc 0 인데 나무가 그대로다"
b_sq3c="$(snap "$T/sq3")"
assert_eq "$(ttc "$T/sq3" "$T/sq.md" "${RD}sq")" "0" "대체 대조: 기준 이력에서 찾으면 create 다시 rc 0"
assert_contains "$(cat "$T/out.txt")" "기준 이력의 커밋 " "대체 대조: create 의 알림이 이력의 커밋을 짚는다"
[ "$(snap "$T/sq3")" != "$b_sq3c" ] && ok "대체 대조: 기준 이력에서 찾으면 create 가 나무를 바꿨다(쓴다)" || no "대체 대조: create 가 rc 0 인데 나무가 그대로다"
# 얕은 복제 — 기준 이력이 잘려 같은 줄을 못 찾으면 「같은 줄과도 다르다」 로 검사 불가다(위 행들의 옛 갈래)
git clone -q --no-local --depth 1 "file://$T/sq.git" "$T/sq3s"
assert_eq "$(git -C "$T/sq3s" rev-parse --is-shallow-repository)" "true" "대체 대조 픽스처(sq3s): 얕은 복제다"
git -C "$T/sq3s" cat-file -e "${stamp}^{commit}" 2>/dev/null && no "대체 대조 픽스처(sq3s): 출처 커밋이 남았다" || ok "대체 대조 픽스처(sq3s): 출처 커밋이 없다"
assert_eq "$(sqcheck "$T/sq3s")" "3" "얕은 복제 · 대체 대조: 기준의 같은 줄과 다르면 check rc 3(검사 불가)"
assert_eq "$(grep -c '검사 불가 — ' "$T/chk.txt")" "1" "얕은 복제 · 대체 대조: 검사 불가 줄은 하나(바뀐 원문 구간)"
assert_contains "$(grep '검사 불가 — ' "$T/chk.txt")" "· 원문 " "얕은 복제 · 대체 대조: 그 검사 불가 줄은 원문 구간을 짚는다"
assert_contains "$(cat "$T/chk.txt")" "[spec-distill] 검사 불가 — ${RD}sq/intent/original.md " "얕은 복제 · 대체 대조: 기준과 다르면 「검사 불가 — 」 로 원자료 사본을 짚는다"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${stamp:0:12} 의 파일을 읽지 못했고 기준 refs/remotes/origin/HEAD 의 같은 줄과도 다르다 — 사본이 틀렸는지 출처가 그 뒤 고쳐졌는지 알 수 없다" "얕은 복제 · 대체 대조: 기준과 다르면 무엇과 견줬는지 적는다"
assert_eq "$(grep ' 의 같은 줄과 견줬다 — 같다' "$T/chk.txt" | grep -c '· 질문 전체 ')" "1" "얕은 복제 · 대체 대조: 그대로인 질문 전체 구간은 알림 「 — 같다」"
assert_not_contains "$(cat "$T/chk.txt")" "바이트가 다르다" "얕은 복제 · 대체 대조: 기준과 다른 것은 어긋남(1)이 아니다"
sqmoved "$T/sq3s" "$T/sq3s-moved.md"
b_sq3s="$(snap "$T/sq3s")"
assert_eq "$(squpdate "$T/sq3s" "$T/sq3s-moved.md")" "1" "얕은 복제 · 대체 대조: 기준과 다르면 update rc 1"
assert_contains "$(cat "$T/out.txt")" "의 같은 줄과도 다르다" "얕은 복제 · 대체 대조: update 가 기준과 다르다는 사유를 낸다"
[ "$(snap "$T/sq3s")" = "$b_sq3s" ] && ok "얕은 복제 · 대체 대조: 기준과 다르면 update 뒤 나무 그대로" || no "얕은 복제 · 대체 대조: 기준과 다른데 update 가 나무를 바꿨다"
assert_eq "$(ttc "$T/sq3s" "$T/sq.md" "${RD}sq")" "1" "얕은 복제 · 대체 대조: 기준과 다르면 create 다시 rc 1"
[ "$(snap "$T/sq3s")" = "$b_sq3s" ] && ok "얕은 복제 · 대체 대조: 기준과 다르면 create 뒤 나무 그대로" || no "얕은 복제 · 대체 대조: 기준과 다른데 create 가 나무를 바꿨다"
# sq4 — 기준에서 framing audit 파일을 지운다
gx "$T/sq" rm -q -- "$FA" && gx "$T/sq" commit -qm sq-base-rm -- "$FA" && gx "$T/sq" push -q origin main
rm_commit="$(gx "$T/sq" rev-parse HEAD)"   # framing audit 이 없는 커밋 — 아래 sq8 이 출처 커밋으로 쓴다
git clone -q "$T/sq.git" "$T/sq4"
[ ! -e "$T/sq4/$FA" ] && ok "대체 대조 픽스처(sq4): 기준에 framing audit 이 없다" || no "대체 대조 픽스처(sq4): framing audit 이 남았다"
assert_eq "$(sqcheck "$T/sq4")" "3" "대체 대조: 기준에 파일이 없으면 check rc 3(검사 불가)"
assert_eq "$(grep -c '검사 불가 — .*기준 refs/remotes/origin/HEAD 에도 그 파일이 없다' "$T/chk.txt")" "2" "대체 대조: 기준에 파일이 없다는 검사 불가 줄이 두 구간에 하나씩"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${stamp:0:12} 의 파일을 읽지 못했고 기준 refs/remotes/origin/HEAD 에도 그 파일이 없다" "대체 대조: 기준에 파일이 없으면 그렇게 적는다"
# sq6 — 기준에 framing audit 을 다시 두되 「원문」 절 맨 앞(머리 줄 다음)에 한 줄을 끼운다: 글은 같고 줄 번호만 밀렸다
awk '{ print } /^## 1\. 원문$/ { print "> 기준 쪽에만 끼운 줄." }' "$T/fa.orig" > "$T/sq/$FA"
assert_eq "$(( $(wc -l < "$T/sq/$FA") ))" "$(( $(wc -l < "$T/fa.orig") + 1 ))" "대체 대조 픽스처(sq6): 기준 사본이 원래보다 한 줄 길다(끼운 줄이 실제로 들어갔다)"
grep -v '^> 기준 쪽에만 끼운 줄\.$' "$T/sq/$FA" | cmp -s - "$T/fa.orig" && ok "대체 대조 픽스처(sq6): 기준 사본은 원래 글에 한 줄만 더했다" || no "대체 대조 픽스처(sq6): 기준 사본이 한 줄 더하기가 아니다"
gx "$T/sq" add -- "$FA" && gx "$T/sq" commit -qm sq-base-shift -- "$FA" && gx "$T/sq" push -q origin main
git clone -q "$T/sq.git" "$T/sq6"
assert_eq "$(sqcheck "$T/sq6")" "0" "대체 대조: 줄이 밀린 기준이어도 기준 이력에 사본과 같은 판이 있으면 check rc 0"
assert_eq "$(grep -c '검사 불가 — ' "$T/chk.txt")" "0" "대체 대조: 줄이 밀린 기준 — 두 구간 모두 이력에서 찾아 검사 불가 줄이 없다"
assert_eq "$(grep -c '^\[spec-distill\] 알림: .*기준 이력의 커밋 ' "$T/chk.txt")" "2" "대체 대조: 줄이 밀린 기준 — 이력 알림이 구간마다 한 줄"
assert_eq "$(grep -o '기준 이력의 커밋 [0-9a-f]*' "$T/chk.txt" | sort -u | wc -l | tr -d ' ')" "2" "대체 대조: 줄이 밀린 기준 — 두 구간이 서로 다른 커밋의 판과 같다"
assert_not_contains "$(cat "$T/chk.txt")" " — 같다" "대체 대조: 줄이 밀린 기준에는 「 — 같다」 알림이 없다"
# sq5 — 기준을 모른다(origin/HEAD 를 지운 새 clone)
gx "$T/sq5" remote set-head origin -d
gx "$T/sq5" rev-parse -q --verify refs/remotes/origin/HEAD > /dev/null && no "대체 대조 픽스처(sq5): origin/HEAD 가 남았다" || ok "대체 대조 픽스처(sq5): origin/HEAD 가 없다"
assert_eq "$(sqcheck "$T/sq5")" "3" "대체 대조: 기준을 모르면 check rc 3(검사 불가)"
assert_eq "$(grep -c "검사 불가 — .*출처 커밋 ${stamp:0:12} 의 파일을 읽지 못했다 — 기준(refs/remotes/origin/HEAD)을 몰라 같은 줄과 견주지 못했다" "$T/chk.txt")" "2" "대체 대조: 기준을 모르면 두 구간이 그렇게 적힌 검사 불가"
assert_contains "$(cat "$T/chk.txt")" "검사 불가 — " "대체 대조: 기준을 모르면 덧붙이기 검사도 검사 불가로 적힌다"
assert_contains "$(cat "$T/chk.txt")" "기본 브랜치(refs/remotes/origin/HEAD)를 몰라 덧붙이기 검사를 하지 못했다" "대체 대조: 기준을 모르면 덧붙이기 검사를 하지 못했다는 줄이 나온다"
assert_not_contains "$(cat "$T/chk.txt")" "건너뛰었다" "대체 대조: 기준을 모르면 「건너뛰었다」 알림이 없다"
assert_eq "$(sqcheckb "$T/sq5" main)" "0" "대체 대조: --base main 이면 check rc 0"
assert_eq "$(grep -c "출처 커밋 ${stamp:0:12} 를 읽지 못해 기준 main 의 같은 줄과 견줬다 — 같다" "$T/chk.txt")" "2" "대체 대조: --base 로 준 기준의 이름을 알림에 적는다"
assert_not_contains "$(cat "$T/chk.txt")" "refs/remotes/origin/HEAD" "대체 대조: --base 를 주면 기본 브랜치를 보지 않는다"
assert_eq "$(sqcheckb "$T/sq5" no-such-ref)" "3" "대체 대조: --base 로 준 기준을 읽지 못하면 check rc 3"
assert_contains "$(cat "$T/chk.txt")" "[spec-distill] 검사 불가 — ${RD}sq/intent/original.md: 기준 no-such-ref 를 읽지 못했다" "대체 대조: 읽지 못한 --base 는 지금 그대로 검사 불가"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${stamp:0:12} 의 파일을 읽지 못했다 — 기준(no-such-ref)을 몰라 같은 줄과 견주지 못했다" "대체 대조: 읽지 못한 --base 이면 구간도 기준을 몰라 견주지 못했다고 적는다"
# sq7 — 기준의 framing audit 자리에 파일 대신 폴더를 둔다: 경로는 기준에 있지만 파일로 읽지 못한다(「없다」 와 가른다)
#   (파일 → 폴더 바꿈은 경로를 준 commit 이 받지 않는다 — 인덱스가 깨끗한 작업 사본 sqw 에서 커밋한다)
git clone -q "$T/sq.git" "$T/sqw"
gx "$T/sqw" rm -q -- "$FA" && mkdir "$T/sqw/$FA" && cp "$T/fa.orig" "$T/sqw/$FA/inner.md"
gx "$T/sqw" add -- "$FA" && gx "$T/sqw" commit -qm sq-base-dir && gx "$T/sqw" push -q origin main
dir_commit="$(gx "$T/sqw" rev-parse HEAD)"   # framing audit 자리가 폴더인 커밋 — 아래 sq8 이 출처 커밋으로도 쓴다
git clone -q "$T/sq.git" "$T/sq7"
[ -d "$T/sq7/$FA" ] && ok "대체 대조 픽스처(sq7): 기준의 framing audit 자리가 폴더다" || no "대체 대조 픽스처(sq7): 그 자리가 폴더가 아니다"
assert_eq "$(sqcheck "$T/sq7")" "3" "대체 대조: 기준의 그 파일을 읽지 못하면 check rc 3(검사 불가)"
assert_eq "$(grep -c '검사 불가 — .*기준 refs/remotes/origin/HEAD 의 그 파일도 읽지 못했다' "$T/chk.txt")" "2" "대체 대조: 기준에서 읽지 못함은 두 구간 모두 「그 파일도 읽지 못했다」"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${stamp:0:12} 의 파일을 읽지 못했고 기준 refs/remotes/origin/HEAD 의 그 파일도 읽지 못했다" "대체 대조: 기준에서 읽지 못하면 그렇게 적는다"
assert_not_contains "$(cat "$T/chk.txt")" "에도 그 파일이 없다" "대체 대조: 기준에 경로가 있으면 「없다」 라 하지 않는다"
# sq8 — 출처 커밋은 읽히지만 그 커밋에 출처 파일이 없다: 두 구간의 출처 커밋을 framing audit 을 지운 커밋으로 바꿔 커밋한다
gx "$T/sqw" rm -rq -- "$FA" && cp "$T/fa.orig" "$T/sqw/$FA"
gx "$T/sqw" add -- "$FA" && gx "$T/sqw" commit -qm sq-base-back && gx "$T/sqw" push -q origin main
git clone -q "$T/sq.git" "$T/sq8"
cmp -s "$T/sq8/$FA" "$T/fa.orig" && ok "대체 대조 픽스처(sq8): 기준의 framing audit 이 원래 바이트다" || no "대체 대조 픽스처(sq8): 기준의 framing audit 이 원래 바이트가 아니다"
sed "s/@${stamp} /@${rm_commit} /" "$T/sq8/${RD}sq/intent/original.md" > "$T/sq8-original.md" && cp "$T/sq8-original.md" "$T/sq8/${RD}sq/intent/original.md"
assert_eq "$(grep -c "@${rm_commit} " "$T/sq8/${RD}sq/intent/original.md")" "2" "대체 대조 픽스처(sq8): 두 구간의 출처 커밋을 바꿨다"
gx "$T/sq8" commit -qm sq8-stamp -- "${RD}sq/intent/original.md"
gx "$T/sq8" cat-file -e "${rm_commit}^{commit}" 2>/dev/null && ok "대체 대조 픽스처(sq8): 그 출처 커밋은 읽힌다" || no "대체 대조 픽스처(sq8): 그 출처 커밋이 없다"
gx "$T/sq8" cat-file -e "${rm_commit}:$FA" 2>/dev/null && no "대체 대조 픽스처(sq8): 그 커밋에 framing audit 이 있다" || ok "대체 대조 픽스처(sq8): 그 커밋에 framing audit 이 없다"
assert_eq "$(sqcheckb "$T/sq8" HEAD)" "0" "대체 대조: 출처 커밋에 그 파일이 없어도 기준의 같은 줄과 같으면 check rc 0"
assert_eq "$(grep -c "출처 커밋 ${rm_commit:0:12} 에 그 파일이 없어 기준 HEAD 의 같은 줄과 견줬다 — 같다" "$T/chk.txt")" "2" "대체 대조: 커밋은 읽히고 파일만 없으면 「에 그 파일이 없어」 로 적는다"
assert_not_contains "$(cat "$T/chk.txt")" "를 읽지 못해" "대체 대조: 읽히는 출처 커밋을 「읽지 못해」 라 하지 않는다"
# sq8 다시 — 출처 커밋을 framing audit 자리가 폴더인 커밋으로: 커밋도 경로도 있지만 파일로 읽지 못한다
sed "s/@${rm_commit} /@${dir_commit} /" "$T/sq8/${RD}sq/intent/original.md" > "$T/sq8-original.md" && cp "$T/sq8-original.md" "$T/sq8/${RD}sq/intent/original.md"
assert_eq "$(grep -c "@${dir_commit} " "$T/sq8/${RD}sq/intent/original.md")" "2" "대체 대조 픽스처(sq8): 두 구간의 출처 커밋을 폴더 커밋으로 바꿨다"
gx "$T/sq8" commit -qm sq8-stamp-dir -- "${RD}sq/intent/original.md"
assert_eq "$(sqcheckb "$T/sq8" HEAD)" "0" "대체 대조: 출처 커밋의 그 경로를 파일로 읽지 못해도 기준의 같은 줄과 같으면 check rc 0"
assert_eq "$(grep -c "출처 커밋 ${dir_commit:0:12} 에서 그 파일을 읽지 못해 기준 HEAD 의 같은 줄과 견줬다 — 같다" "$T/chk.txt")" "2" "대체 대조: 경로는 있고 파일로 읽지 못하면 「에서 그 파일을 읽지 못해」 로 적는다"
assert_not_contains "$(cat "$T/chk.txt")" "에 그 파일이 없어" "대체 대조: 출처 커밋에 경로가 있으면 「없어」 라 하지 않는다"


# ── framing 을 거친 인터뷰의 framing audit 찾기 (PR #283 통합 리뷰) ───────────────────
# 찾는 규칙은 인터뷰와 같다 — seed 와 같은 폴더에서 seed 파일 이름의 .md 를 .audit.md 로 바꾼 파일. seed 머리의 audit_file 은 따르지 않는다.
# 상태 파일의 seed 가 「없음」 이 아닌데 seed 파일이나 그 이름의 audit 이 없으면 쓰지 않고 멈춘다(rc 1). 푸는 길은 original --framing-audit 이다.
# seed 가 「없음」 이거나 상태 파일이 없는 갈래는 위 t2 · xa 가 잰다.
fresh fa
FA="$T/fa"
mkdir -p "$FA/docs/fa"
fa_audit() {  # fa_audit <이름> <표시 글> — docs/fa/<이름> 에 framing audit 꼴 파일(원문 구간 여섯 줄 · 질문 전체 구간 네 줄)
  printf -- '---\ntype: interview-seed-audit\n---\n\n# 찾기 픽스처\n\n## 1. 원문\n\n> %s 첫 줄\n> %s 가운데 줄\n> %s 끝 줄\n\n## 2. 질문 전체\n\n- 물음 — %s 는 어디서 왔나? 답: 파일 이름\n\n## 3. 긴 초안\n\n비움.\n' "$2" "$2" "$2" "$2" > "$FA/docs/fa/$1"
}
fa_seed() {  # fa_seed <이름> [audit_file 값] — docs/fa/<이름> 에 seed(값을 주면 머리에 audit_file 줄)
  { printf -- '---\ntype: interview-seed\n'; [ $# -gt 1 ] && printf 'audit_file: %s\n' "$2"; printf -- '---\n\n찾기 픽스처의 seed 본문.\n'; } > "$FA/docs/fa/$1"
}
fa_pair() {  # fa_pair <줄기> <seed 레포 상대> — t 픽스처의 brief · audit 을 docs/fa/<줄기>-brief.* 로 베끼고 상태 파일에 그 seed 를 적는다
  cp "$FA/docs/iv/t-brief-interview.md" "$FA/docs/fa/$1-brief.md"
  cp "$FA/docs/iv/t-brief-interview.audit.md" "$FA/docs/fa/$1-brief.audit.md"
  printf -- '---\ntype: interview-state\nseed: %s\n---\n' "$2" > "$FA/docs/fa/$1-brief.state.md"
}
fa_orig() {  # fa_orig <줄기> [인자…] — docs/fa/<줄기>-brief.md 로 팀 폴더 fa-<줄기> 에 original, rc 를 echo 한다
  local k="$1"; shift
  (cd "$FA" && python3 "$RW" original --brief "docs/fa/$k-brief.md" --out "${RD}fa-$k" "$@") > "$T/out.txt" 2>&1; echo $?
}
fa_create() {  # fa_create <줄기> — 같은 brief 로 팀 폴더 fa-<줄기> 에 create --layout team(표는 줄기마다 따로), rc 를 echo 한다
  [ -f "$T/fa-$1.md" ] || ttable "$T/fa-$1.md" "$TP1" "$TE1" "$TE2"
  (cd "$FA" && python3 "$RW" create --layout team --brief "docs/fa/$1-brief.md" --audit "docs/fa/$1-brief.audit.md" \
     --plan-table "$T/fa-$1.md" --out "${RD}fa-$1" --title "찾기 픽스처" --date 2026-11-15 --approval "이대로 승인 (권장)") > "$T/out.txt" 2>&1; echo $?
}
fa_o() { printf '%s' "$FA/${RD}fa-$1/intent/original.md"; }   # fa_o <줄기> — 그 팀 폴더의 원자료 사본 경로
fa_heads() { marker_heads "$(fa_o "$1")" | sed -n 1,2p; }   # fa_heads <줄기> — 첫 두 구간의 출처 경로 · 절 이름
fa_want() { printf '%s\n' "<!-- 출처: docs/fa/$1 · 원문 -->" "<!-- 출처: docs/fa/$1 · 질문 전체 -->"; }   # fa_want <audit 이름>
fa_match() { python3 "$T/sections_match.py" "$(fa_o "$1")" "$FA"; }
fa_audit ka-seed.audit.md "이름-규칙-글"; fa_audit ka-other.audit.md "머리-값-글"
fa_seed ka-seed.md ka-other.audit.md; fa_pair ka docs/fa/ka-seed.md              # 머리 값과 이름 규칙이 다른 파일을 가리키고 둘 다 있다
fa_audit kb-seed.audit.md "kb-이름-글"; fa_seed kb-seed.md kb-gone.audit.md; fa_pair kb docs/fa/kb-seed.md   # 머리 값의 파일은 없다
fa_seed kc-seed.md; fa_pair kc docs/fa/kc-seed.md                                # seed 는 있고 audit 이 없다
fa_seed kd-seed.md ka-other.audit.md; fa_pair kd docs/fa/kd-seed.md              # 머리 값의 파일만 있고 이름 규칙의 파일은 없다
fa_audit ke-seed.audit.md "ke-글"; fa_pair ke docs/fa/ke-seed.md                 # seed 파일이 없다(이름 규칙 자리의 audit 은 있다)
fa_seed kf-seed.txt; fa_pair kf docs/fa/kf-seed.txt                              # seed 이름이 .md 로 끝나지 않는다
gx "$FA" add -- docs/fa && gx "$FA" commit -qm fa-fixtures
[ ! -e "$FA/docs/fa/kb-gone.audit.md" ] && [ ! -e "$FA/docs/fa/kc-seed.audit.md" ] && [ ! -e "$FA/docs/fa/kd-seed.audit.md" ] && [ ! -e "$FA/docs/fa/ke-seed.md" ] \
  && ok "픽스처: 없어야 할 파일 넷(kb 의 머리 값 · kc · kd 의 이름 규칙 audit · ke 의 seed)이 없다" || no "픽스처: 없어야 할 파일이 있다"
assert_eq "$(gx "$FA" status --porcelain -- docs/fa)" "" "픽스처: docs/fa 가 모두 커밋됐다"

# audit_file 이 이름 규칙과 다른 파일을 가리킨다 — 이름 규칙의 파일을 옮긴다
assert_eq "$(fa_orig ka)" "0" "audit_file 이 다른 파일: original rc 0"
assert_eq "$(fa_heads ka)" "$(fa_want ka-seed.audit.md)" "audit_file 이 다른 파일: seed 이름으로 정한 audit 의 두 절이 실린다"
assert_file_has "$(fa_o ka)" "> 이름-규칙-글 첫 줄" "audit_file 이 다른 파일: 이름 규칙 파일의 원문이 사본에 있다"
assert_eq "$(grep -c '머리-값-글' "$(fa_o ka)")" "0" "audit_file 이 다른 파일: 머리 값이 가리킨 파일의 글은 없다"
assert_eq "$(fa_match ka)" "ok" "audit_file 이 다른 파일: 구간이 출처와 바이트가 같다"
assert_eq "$(fa_orig ka --framing-audit docs/fa/ka-other.audit.md)" "2" "audit_file 이 다른 파일: 머리 값의 파일을 --framing-audit 로 주면 이름 규칙의 파일과 달라 rc 2"
assert_contains "$(cat "$T/out.txt")" "docs/fa/ka-seed.audit.md" "audit_file 이 다른 파일: rc 2 사유가 이름 규칙의 파일을 보인다"
assert_eq "$(fa_orig ka --framing-audit docs/fa/ka-seed.audit.md)" "0" "audit_file 이 다른 파일: 이름 규칙의 파일을 --framing-audit 로 주면 rc 0(양의 짝)"
# audit_file 이 없는 파일을 가리킨다 — 이름 규칙의 파일이 있으니 그것을 옮긴다(create 의 길로)
assert_eq "$(fa_create kb)" "0" "audit_file 이 없는 파일: create --layout team rc 0"
assert_eq "$(fa_heads kb)" "$(fa_want kb-seed.audit.md)" "audit_file 이 없는 파일: seed 이름으로 정한 audit 의 두 절이 실린다"
assert_eq "$(grep -c 'framing audit 없음' "$(fa_o kb)")" "0" "audit_file 이 없는 파일: 「framing audit 없음」 으로 떨어지지 않는다"
assert_eq "$(fa_match kb)" "ok" "audit_file 이 없는 파일: 구간이 출처와 바이트가 같다"

# 멈춤 — 쓰지 않고 rc 1, 사유에 찾은 자리와 푸는 길
b_fa="$(snap "$FA")"
fa_stop() {  # fa_stop <rc> <라벨> <사유에 있어야 할 글…> — 방금 명령의 rc 1 · 사유 글 · 푸는 길 · 나무 그대로
  local rc="$1" label="$2" out; shift 2
  out="$(cat "$T/out.txt")"
  assert_eq "$rc" "1" "${label}: rc 1"
  assert_contains "$out" "framing audit 를 찾지 못했다" "${label}: 찾지 못했다고 말한다"
  for needle; do assert_contains "$out" "$needle" "${label}: 사유에 「${needle}」"; done
  assert_contains "$out" "original --brief <brief> --out <로드맵 폴더> --framing-audit <경로>" "${label}: 푸는 길(original 의 --framing-audit)을 가리킨다"
  [ "$(snap "$FA")" = "$b_fa" ] && ok "${label}: 나무 그대로(폴더 · 파일 내용 · 링크)" || no "${label}: 나무가 바뀌었다"
}
fa_stop "$(fa_orig kc)" "seed 는 있고 audit 이 없다 · original" "docs/fa/kc-seed.audit.md" "docs/fa/kc-brief.state.md"
fa_stop "$(fa_create kc)" "seed 는 있고 audit 이 없다 · create" "docs/fa/kc-seed.audit.md" "docs/fa/kc-seed.md"
fa_stop "$(fa_orig kd)" "audit_file 의 파일만 있다 · original" "docs/fa/kd-seed.audit.md"
assert_not_contains "$(cat "$T/out.txt")" "ka-other" "audit_file 의 파일만 있다: 머리 값의 파일을 찾은 자리로 내지 않는다"
fa_stop "$(fa_create kd)" "audit_file 의 파일만 있다 · create" "docs/fa/kd-seed.audit.md"
fa_stop "$(fa_orig ke)" "seed 파일이 없다 · original" "seed 파일 docs/fa/ke-seed.md 이 없다"
fa_stop "$(fa_create ke)" "seed 파일이 없다 · create" "seed 파일 docs/fa/ke-seed.md 이 없다"
fa_stop "$(fa_orig kf)" "seed 이름이 .md 가 아니다 · original" "docs/fa/kf-seed.txt" ".md 로 끝나지 않"
for k in kc kd ke kf; do [ ! -e "$FA/${RD}fa-$k" ] && ok "멈춤: 팀 폴더 fa-$k 를 만들지 않았다" || no "멈춤: 팀 폴더 fa-$k 가 생겼다"; done

# 푸는 길 — original --framing-audit 로 원자료 사본을 먼저 만들면 create --layout team 이 그것을 그대로 받는다
assert_eq "$(fa_orig kc --framing-audit docs/fa/ka-other.audit.md)" "0" "푸는 길: original --framing-audit rc 0"
assert_eq "$(fa_heads kc)" "$(fa_want ka-other.audit.md)" "푸는 길: 준 audit 의 두 절이 먼저 실린다"
cp "$(fa_o kc)" "$T/fa-kc.o"
assert_eq "$(fa_create kc)" "0" "푸는 길: 그 뒤 create --layout team rc 0"
cmp -s "$(fa_o kc)" "$T/fa-kc.o" && ok "푸는 길: create 는 있던 original.md 를 바이트 그대로 받는다" || no "푸는 길: create 가 original.md 를 바꿨다"
assert_file_has "$(fa_o kc)" "> 머리-값-글 첫 줄" "푸는 길: 준 audit 의 원문이 original.md 에 있다"
assert_eq "$(markers "$(fa_o kc)")" "4" "푸는 길: 구간 넷(원문 · 질문 전체 · brief §6 · audit §6)"
assert_eq "$(grep -c 'framing audit 없음' "$(fa_o kc)")" "0" "푸는 길: 「framing audit 없음」 표지가 없다"
assert_eq "$(fa_match kc)" "ok" "푸는 길: 구간이 출처와 바이트가 같다"
assert_eq "$( (cd "$FA" && python3 "$S/team_layout.py" check --roadmap "${RD}fa-kc/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "0" "푸는 길: 만든 나무가 구조 검사를 통과한다"
[ -f "$FA/${RD}fa-kc/jobs/E1/INTENT.md" ] && ok "푸는 길: 과제 폴더를 만들었다" || no "푸는 길: 과제 폴더가 없다"
assert_eq "$(fa_orig ke --framing-audit docs/fa/ke-seed.audit.md)" "0" "푸는 길: seed 파일이 없어도 --framing-audit 을 주면 rc 0"
assert_eq "$(fa_heads ke)" "$(fa_want ke-seed.audit.md)" "푸는 길: seed 파일이 없는 짝도 준 audit 의 두 절을 싣는다"


# ── framing 구간 없이 옮길 때의 화면 줄 (PR #283 좁은 재리뷰) ────────────────────────
# 표지 「framing audit 없음」 을 적는 갈래 넷 — seed 가 「없음」 · seed 값이 비었다 · seed 키가 없다 · 상태 파일이 없다 — 에서
# original · create --layout team 이 화면에 한 줄을 낸다(rc 는 0 그대로). 그 뒤 original --framing-audit 로 framing 구간을 덧붙일 수 있다.
FN_LINE='[spec-distill] framing 원문 · 질문 전체 없이 brief 쪽 사용자 원문만 옮겼다 — 출처 줄 끝에 `framing audit 없음` 을 적었다. framing 을 거친 컨텍스트 쌓기라면 `original --brief <brief> --out <로드맵 폴더> --framing-audit <경로>` 로 덧붙인다'
fn_fix() {  # fn_fix <줄기> <none|empty|nokey|nostate|found|record|recgone> — docs/fa/<줄기>-brief.* 짝과 그 갈래의 상태 파일
  local st="$FA/docs/fa/$1-brief.state.md"
  cp "$FA/docs/iv/t-brief-interview.md" "$FA/docs/fa/$1-brief.md"
  cp "$FA/docs/iv/t-brief-interview.audit.md" "$FA/docs/fa/$1-brief.audit.md"
  case "$2" in
    none)    printf -- '---\ntype: interview-state\nseed: 없음\nphase: 2\n---\n' > "$st" ;;
    empty)   printf -- '---\ntype: interview-state\nseed:\nphase: 2\n---\n' > "$st" ;;
    nokey)   printf -- '---\ntype: interview-state\nphase: 2\n---\n' > "$st" ;;
    nostate) rm -f "$st" ;;
    found)   printf -- '---\ntype: interview-state\nseed: docs/fa/ka-seed.md\nphase: 2\n---\n' > "$st" ;;
    record)  printf -- '---\ntype: interview-state\nseed: 없음\nintent_record: docs/fa/rec-intent.md\nphase: 2\n---\n' > "$st" ;;
    recgone) printf -- '---\ntype: interview-state\nseed: 없음\nintent_record: docs/fa/rec-gone-intent.md\nphase: 2\n---\n' > "$st" ;;
  esac
}
fn_said() { grep -cF -- "$FN_LINE" "$T/out.txt"; }   # fn_said — 방금 명령의 화면에 그 한 줄이 몇 번 나왔나
fn_marked() { grep -c '^<!-- 출처: .* · 사용자 원문 · .* · framing audit 없음 -->$' "$(fa_o "$1")"; }   # fn_marked <줄기> — 표지가 붙은 출처 줄 수
for kind in none empty nokey nostate found record recgone; do fn_fix "n-$kind" "$kind"; fn_fix "o-$kind" "$kind"; done
printf -- '---\ntype: intent-record\n---\n\n# 기록 픽스처\n' > "$FA/docs/fa/rec-intent.md"   # record 갈래의 기록 칸이 가리키는 파일 — recgone 의 rec-gone-intent.md 는 일부러 없다
gx "$FA" add -- docs/fa && gx "$FA" commit -qm fn-fixtures
assert_eq "$(grep -c '^seed:$' "$FA/docs/fa/n-empty-brief.state.md")" "1" "픽스처: 상태 파일의 seed 값이 비었다"
assert_eq "$(grep -c '^seed' "$FA/docs/fa/n-nokey-brief.state.md")" "0" "픽스처: 상태 파일에 seed 키가 없다"
[ -f "$FA/docs/fa/n-nokey-brief.state.md" ] && [ ! -e "$FA/docs/fa/n-nostate-brief.state.md" ] && ok "픽스처: 키 없는 상태 파일은 있고 nostate 짝은 상태 파일이 없다" || no "픽스처: 상태 파일 갈래가 섞였다"
for kind in none empty nokey nostate; do
  assert_eq "$(fa_orig "n-$kind")" "0" "framing 없이(${kind}) · original: rc 0"
  assert_eq "$(fn_said)" "1" "framing 없이(${kind}) · original: 화면에 그 한 줄이 글자 그대로 한 번"
  assert_eq "$(fn_marked "n-$kind")" "2" "framing 없이(${kind}) · original: brief 쪽 두 구간의 출처 줄 끝에 표지"
  assert_eq "$(fa_create "o-$kind")" "0" "framing 없이(${kind}) · create --layout team: rc 0"
  assert_eq "$(fn_said)" "1" "framing 없이(${kind}) · create --layout team: 화면에 그 한 줄이 글자 그대로 한 번"
  assert_contains "$(cat "$T/out.txt")" "팀 폴더를 만들었다" "framing 없이(${kind}) · create --layout team: 만들었다는 줄도 그대로 낸다"
  assert_eq "$(fn_marked "o-$kind")" "2" "framing 없이(${kind}) · create --layout team: brief 쪽 두 구간의 출처 줄 끝에 표지"
done
assert_eq "$( (cd "$FA" && python3 "$S/team_layout.py" check --roadmap "${RD}fa-o-none/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "0" "AC3 framing 없음: brief · audit 구간만 든 사본은 출처 검사를 지난다(rc 0)"
# 음의 짝 — framing audit 를 찾은 인터뷰와, 붙일 것이 없는 다시 부르기에는 그 줄이 없다
assert_eq "$(fa_orig n-found)" "0" "framing 을 찾았다 · original: rc 0"
assert_eq "$(fn_said)" "0" "framing 을 찾았다 · original: 그 줄이 없다"
assert_eq "$(fn_marked n-found)" "0" "framing 을 찾았다 · original: 표지도 없다"
assert_eq "$(fa_create o-found)" "0" "framing 을 찾았다 · create --layout team: rc 0"
assert_eq "$(fn_said)" "0" "framing 을 찾았다 · create --layout team: 그 줄이 없다"
# 기록으로 시작한 brief 는 framing audit 이 처음부터 없다 — 알림이 없고 출처 줄의 표지는 그대로다. 기록 칸이 가리키는 파일이 없으면 지금처럼 알린다
[ -f "$FA/docs/fa/rec-intent.md" ] && [ ! -e "$FA/docs/fa/rec-gone-intent.md" ] && ok "픽스처: 기록 파일은 있고 recgone 이 가리키는 파일은 없다" || no "픽스처: 기록 파일 갈래가 섞였다"
assert_eq "$(fa_orig n-record)" "0" "기록으로 시작 · original: rc 0"
assert_eq "$(fn_said)" "0" "기록으로 시작 · original: framing 을 덧붙이라는 알림이 없다"
assert_eq "$(fn_marked n-record)" "2" "기록으로 시작 · original: 출처 줄의 표지는 그대로다"
assert_eq "$(fa_create o-record)" "0" "기록으로 시작 · create --layout team: rc 0"
assert_eq "$(fn_said)" "0" "기록으로 시작 · create --layout team: framing 을 덧붙이라는 알림이 없다"
assert_eq "$(fn_marked o-record)" "2" "기록으로 시작 · create --layout team: 출처 줄의 표지는 그대로다"
assert_eq "$(fa_orig n-recgone)" "0" "기록 칸이 가리키는 파일이 없다 · original: rc 0"
assert_eq "$(fn_said)" "1" "기록 칸이 가리키는 파일이 없다 · original: 지금처럼 알림을 낸다"
assert_eq "$(fa_create o-recgone)" "0" "기록 칸이 가리키는 파일이 없다 · create --layout team: rc 0"
assert_eq "$(fn_said)" "1" "기록 칸이 가리키는 파일이 없다 · create --layout team: 지금처럼 알림을 낸다"
assert_eq "$(fa_orig n-none)" "0" "framing 없이 · original 다시: rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "framing 없이 · original 다시: 붙이지 않았다"
assert_eq "$(fn_said)" "0" "framing 없이 · original 다시: 표지를 새로 적지 않았으니 그 줄도 없다"
# 덧붙이기 — 표지와 함께 만든 사본에 original --framing-audit 을 부르면 framing 구간이 끝에 붙고 앞 바이트는 그대로다
fn_append() {  # fn_append <줄기> <라벨> — 그 사본에 ka-other 의 framing 구간을 덧붙이고 잰다
  local o; o="$(fa_o "$1")"
  cp "$o" "$T/fn-before.o"
  assert_eq "$(fa_orig "$1" --framing-audit docs/fa/ka-other.audit.md)" "0" "$2: original --framing-audit rc 0"
  assert_eq "$(fn_said)" "0" "$2: framing 구간을 붙일 때는 그 줄이 없다"
  head -c "$(wc -c < "$T/fn-before.o")" "$o" | cmp -s - "$T/fn-before.o" && ok "$2: 앞 바이트가 그대로다" || no "$2: 앞 바이트가 바뀌었다"
  assert_eq "$(markers "$o")" "4" "$2: 구간이 둘에서 넷이 됐다"
  assert_eq "$(marker_heads "$o" | sed -n 3,4p)" "$(fa_want ka-other.audit.md)" "$2: 끝의 두 구간이 준 audit 의 원문 · 질문 전체다"
  assert_file_has "$o" "> 머리-값-글 가운데 줄" "$2: 준 audit 의 원문이 사본에 있다"
  assert_eq "$(fa_match "$1")" "ok" "$2: 구간이 출처와 바이트가 같다"
}
fn_append n-none "덧붙이기(original 로 만든 사본)"
fn_append o-empty "덧붙이기(create --layout team 이 만든 사본)"
assert_eq "$( (cd "$FA" && python3 "$S/team_layout.py" check --roadmap "${RD}fa-o-empty/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "0" "덧붙이기(create --layout team 이 만든 사본): 덧붙인 뒤에도 구조 검사를 통과한다"
# --framing-audit 로 처음부터 만든 팀 폴더(위 kc — seed 는 있고 그 이름의 audit 이 없다)는 사본에서 brief 첫 구간 바로 앞에
# 같은 출처의 원문 · 질문 전체 짝이 있어 인자 없이 다시 불러도 통과한다(리더 답 T-i). 짝이 없으면 지금처럼 같은 인자가 든다(아래 「짝」 블록)
cp "$(fa_o kc)" "$T/fa-kc.o2"
assert_eq "$(fa_orig kc)" "0" "--framing-audit 로 푼 팀 폴더: 사본의 brief 구간 바로 앞에 같은 출처의 framing 짝이 있으면 인자 없이 다시 불러도 rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "--framing-audit 로 푼 팀 폴더: 인자 없이 다시 부르면 붙일 것이 없다(멈추지 않는다)"
cmp -s "$(fa_o kc)" "$T/fa-kc.o2" && ok "--framing-audit 로 푼 팀 폴더: 인자 없이 다시 불러도 사본은 바이트 그대로" || no "--framing-audit 로 푼 팀 폴더: 인자 없이 다시 부르니 사본이 바뀌었다"
assert_eq "$(fa_orig kc --framing-audit docs/fa/ka-other.audit.md)" "0" "--framing-audit 로 푼 팀 폴더: 같은 인자를 주면 rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "--framing-audit 로 푼 팀 폴더: 같은 인자로 다시 부르면 붙일 것이 없다"

# ── framing 구간이 이미 든 사본에 framing 없이 덧붙일 때 (PR #283 좁은 재리뷰 넘김 E) ─────────────
# seed 가 「없음」 인 인터뷰의 사본을 --framing-audit 로 처음부터 만든 뒤 audit §6 이 자라면, 인자 없이 부른 original 은
# 새 꼬리 구간에 「framing audit 없음」 표지를 적지 않고 그 화면 줄도 내지 않는다 — 이 brief 의 첫 구간 바로 앞에 같은 출처의
# 원문 · 질문 전체 짝이 있고 그 첫 구간에 표지가 없을 때만이다(framing_pair). 짝이 없으면 지금처럼 적는다(양의 짝).
fn_fix e-fr none; fn_fix e-bare none
gx "$FA" add -- docs/fa && gx "$FA" commit -qm e-fixtures
assert_eq "$(fa_orig e-fr --framing-audit docs/fa/ka-other.audit.md)" "0" "넘김 E 픽스처: seed 「없음」 인 인터뷰의 사본을 --framing-audit 로 만든다"
assert_eq "$(fn_marked e-fr)" "0" "넘김 E 픽스처: framing 구간과 함께 만든 사본에는 표지가 없다"
assert_eq "$(fa_orig e-bare)" "0" "넘김 E 픽스처: 같은 꼴의 짝은 framing 없이 만든다"
assert_eq "$(fn_marked e-bare)" "2" "넘김 E 픽스처: framing 없이 만든 짝에는 표지가 둘"
for k in e-fr e-bare; do printf -- '- **S8** 🗣 발화 (round 4):\n  > 자란 말\n' >> "$FA/docs/fa/$k-brief.audit.md"; done
gx "$FA" add -- docs/fa && gx "$FA" commit -qm e-grown
assert_eq "$(fa_orig e-fr)" "0" "넘김 E: framing 구간이 든 사본에 인자 없이 덧붙이면 rc 0"
assert_eq "$(markers "$(fa_o e-fr)")" "5" "넘김 E: 자란 audit §6 의 꼬리 구간 하나를 더 붙였다"
assert_eq "$(fn_marked e-fr)" "0" "넘김 E: 새 꼬리 구간에 「framing audit 없음」 표지를 적지 않는다"
assert_eq "$(fn_said)" "0" "넘김 E: framing 없이 옮겼다는 화면 줄을 내지 않는다"
assert_eq "$(fa_match e-fr)" "ok" "넘김 E: 구간이 출처와 바이트가 같다"
assert_eq "$(fa_orig e-bare)" "0" "넘김 E 양의 짝: framing 구간이 없는 사본에 덧붙이면 rc 0"
assert_eq "$(fn_marked e-bare)" "3" "넘김 E 양의 짝: 새 꼬리 구간에도 표지를 적는다"
assert_eq "$(fn_said)" "1" "넘김 E 양의 짝: 화면 줄을 낸다"

# ── 이 인터뷰의 framing 짝 — 사본에서 이 brief 의 첫 사용자 원문 구간 바로 앞, 같은 출처의 원문 · 질문 전체 (리더 답 T-i) ──────
# 짝이 있으면 --framing-audit 없이 다시 불러도 통과한다. 짝이 아니면 지금처럼 멈춘다 — 다른 brief 의 짝뿐 · 짝과 brief 사이에 다른 구간 ·
# 질문 전체 없는 원문 · 출처가 다른 두 구간. 다섯 brief 는 모두 seed 이름 규칙의 audit 가 없는 인터뷰다(①이 멈춘다).
fa_seed lx-seed.md
for k in pa pb pc pd; do fa_pair "$k" docs/fa/lx-seed.md; done
gx "$FA" add -- docs/fa && gx "$FA" commit -qm pair-fixtures
[ ! -e "$FA/docs/fa/lx-seed.audit.md" ] && ok "짝 픽스처: seed 이름 규칙의 audit 가 없다" || no "짝 픽스처: lx-seed.audit.md 가 있다"
fa_orig_in() {  # fa_orig_in <brief 줄기> <팀 줄기> [인자…] — docs/fa/<brief 줄기>-brief.md 로 팀 폴더 fa-<팀 줄기> 에 original, rc 를 echo 한다
  local k="$1" t="$2"; shift 2
  (cd "$FA" && python3 "$RW" original --brief "docs/fa/$k-brief.md" --out "${RD}fa-$t" "$@") > "$T/out.txt" 2>&1; echo $?
}
pair_stop() {  # pair_stop <rc> <라벨> — 방금 명령이 rc 1 · 찾지 못했다는 사유 · 나무 그대로(b_pair 와 견준다)
  assert_eq "$1" "1" "$2: rc 1"
  assert_contains "$(cat "$T/out.txt")" "framing audit 를 찾지 못했다" "$2: 찾지 못했다는 사유로 멈춘다"
  [ "$(snap "$FA")" = "$b_pair" ] && ok "$2: 나무 그대로" || no "$2: 나무가 바뀌었다"
}
# 다른 brief 의 짝뿐 — pa 를 --framing-audit 로 만든 사본에 pb 를 인자 없이
assert_eq "$(fa_orig_in pa po --framing-audit docs/fa/ka-other.audit.md)" "0" "짝 픽스처: pa 의 사본을 --framing-audit 로 만든다"
b_pair="$(snap "$FA")"
pair_stop "$(fa_orig_in pb po)" "다른 brief 의 framing 짝만 든 사본"
assert_eq "$(fa_orig_in pa po)" "0" "같은 사본에서 pa 는 제 짝이 바로 앞에 있어 인자 없이 통과한다(양의 짝)"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "pa 인자 없이: 붙일 것이 없다"
# 짝과 brief 사이에 다른 구간 — 같은 사본에 pb 를 --framing-audit 로 덧붙이면 pb 의 첫 구간 앞은 pa 의 audit 구간이다
assert_eq "$(fa_orig_in pb po --framing-audit docs/fa/ka-other.audit.md)" "0" "짝 픽스처: pb 를 --framing-audit 로 덧붙인다"
assert_eq "$(marker_heads "$(fa_o po)" | sed -n 4,5p)" "$(printf '%s\n' '<!-- 출처: docs/fa/pa-brief.audit.md · 사용자 원문 -->' '<!-- 출처: docs/fa/pb-brief.md · 사용자 원문 · framing docs/fa/ka-other.audit.md -->')" "짝 픽스처: pb 의 첫 구간 바로 앞이 pa 의 audit 구간이다"
# 표지가 짝을 가리키면 떨어져 있어도 짝이다(b18) — 아래는 표지가 없는 옛 사본의 차례 규칙이라 표지를 떼어 옛 사본을 흉내 낸다
cp "$(fa_o po)" "$T/po.marked"
assert_eq "$(fa_orig_in pb po)" "0" "짝 표지: 사이에 다른 구간이 들어도 표지가 짝을 가리키면 인자 없이 rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "짝 표지: 붙일 것이 없다"
cmp -s "$(fa_o po)" "$T/po.marked" && ok "짝 표지: 사본 바이트 그대로" || no "짝 표지: 사본이 바뀌었다"
sed 's/ · framing docs\/fa\/ka-other\.audit\.md -->$/ -->/' "$T/po.marked" > "$(fa_o po)"
b_pair="$(snap "$FA")"
pair_stop "$(fa_orig_in pb po)" "짝과 brief 첫 구간 사이에 다른 구간이 든 사본"
# 질문 전체 없는 원문 — pc 의 사본에서 질문 전체 구간을 뺀다
cat > "$T/drop_section.py" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import team_files
path, label = sys.argv[2], sys.argv[3]
data = open(path, "rb").read()
lines = team_files.byte_lines(data)
hits = [s for s in team_files.parse_original(data) if s.label == label]
if len(hits) != 1:
    sys.exit("%s 구간이 %d개다" % (label, len(hits)))
s = hits[0]
open(path, "wb").write(b"".join(lines[:s.start - 2] + lines[s.start - 1 + s.last - s.first + 1:]))
PY
assert_eq "$(fa_orig_in pc pq --framing-audit docs/fa/ka-other.audit.md)" "0" "짝 픽스처: pc 의 사본을 --framing-audit 로 만든다"
python3 "$T/drop_section.py" "$S" "$(fa_o pq)" "질문 전체"
assert_eq "$(marker_heads "$(fa_o pq)" | sed -n 1,2p)" "$(printf '%s\n' '<!-- 출처: docs/fa/ka-other.audit.md · 원문 -->' '<!-- 출처: docs/fa/pc-brief.md · 사용자 원문 · framing docs/fa/ka-other.audit.md -->')" "짝 픽스처: 원문 구간 바로 뒤가 pc 의 첫 구간이다(질문 전체 없음)"
b_pair="$(snap "$FA")"
pair_stop "$(fa_orig_in pc pq)" "질문 전체 없이 원문만 앞에 든 사본"
# 출처가 다른 두 구간 — pd 의 사본에서 질문 전체 구간의 출처 경로만 다른 audit 로 바꾼다
assert_eq "$(fa_orig_in pd pm --framing-audit docs/fa/ka-other.audit.md)" "0" "짝 픽스처: pd 의 사본을 --framing-audit 로 만든다"
sed '/ · 질문 전체 · /s#docs/fa/ka-other.audit.md@#docs/fa/ka-seed.audit.md@#' "$(fa_o pm)" > "$T/pm.o" && cp "$T/pm.o" "$(fa_o pm)"
assert_eq "$(marker_heads "$(fa_o pm)" | sed -n 1,3p)" "$(printf '%s\n' '<!-- 출처: docs/fa/ka-other.audit.md · 원문 -->' '<!-- 출처: docs/fa/ka-seed.audit.md · 질문 전체 -->' '<!-- 출처: docs/fa/pd-brief.md · 사용자 원문 · framing docs/fa/ka-other.audit.md -->')" "짝 픽스처: 원문과 질문 전체의 출처가 다르다"
b_pair="$(snap "$FA")"
pair_stop "$(fa_orig_in pd pm)" "출처가 다른 원문 · 질문 전체가 앞에 든 사본"
# 짝이 있고 brief 쪽이 자랐다 — 새 꼬리 구간에 「framing audit 없음」 표지를 적지 않는다(T-i ③)
printf -- '- **S8** 🗣 발화 (round 4):\n  > 짝 뒤에 자란 말\n' >> "$FA/docs/fa/pa-brief.audit.md"
gx "$FA" add -- docs/fa && gx "$FA" commit -qm pa-grown
assert_eq "$(fa_orig_in pa po)" "0" "짝이 있고 audit §6 이 자랐다: 인자 없이 rc 0"
assert_eq "$(markers "$(fa_o po)")" "7" "짝이 있고 audit §6 이 자랐다: 꼬리 구간 하나를 더 붙였다"
assert_eq "$(grep -c 'framing audit 없음' "$(fa_o po)")" "0" "짝이 있고 audit §6 이 자랐다: 「framing audit 없음」 표지가 없다"
assert_eq "$(fn_said)" "0" "짝이 있고 audit §6 이 자랐다: framing 없이 옮겼다는 화면 줄이 없다"

# ── 다른 brief 를 위해 끝에 나중에 붙은 짝 바로 뒤에 framing 없이 옮겨진 brief (재리뷰 2 Probe M · S) ─────────────
# qp(seed 없음)를 인자 없이 → qp 를 --framing-audit 로(짝이 끝에 붙는다) → 다른 인터뷰를 인자 없이(첫 구간에 표지, 짝 바로 뒤).
# 그 첫 구간의 표지가 「framing 없이 옮겼다」 는 기록이므로 짝으로 읽지 않는다 — 표지 쪽(M)은 표지 · 화면 줄, 멈춤 쪽(S)은 rc 1.
for k in qp qa qr qs qc1 qc2; do fn_fix "$k" none; done
fa_pair qc3 docs/fa/lx-seed.md
gx "$FA" add -- docs/fa && gx "$FA" commit -qm late-pair-fixtures
qa_marked() { grep -c "^<!-- 출처: docs/fa/$1-brief.*framing audit 없음 -->\$" "$(fa_o "$2")"; }   # qa_marked <brief 줄기> <팀 줄기> — 그 brief 쪽 구간 가운데 표지가 붙은 것
assert_eq "$(fa_orig_in qp mq)" "0" "늦은 짝 픽스처(M): qp 를 인자 없이 옮긴다"
assert_eq "$(fa_orig_in qp mq --framing-audit docs/fa/ka-other.audit.md)" "0" "늦은 짝 픽스처(M): qp 에 --framing-audit 로 짝을 끝에 덧붙인다"
assert_eq "$(fa_orig_in qa mq)" "0" "늦은 짝 픽스처(M): 다른 인터뷰 qa 를 인자 없이 옮긴다"
assert_eq "$(marker_heads "$(fa_o mq)" | sed -n 3,5p)" "$(printf '%s\n' '<!-- 출처: docs/fa/ka-other.audit.md · 원문 -->' '<!-- 출처: docs/fa/ka-other.audit.md · 질문 전체 -->' '<!-- 출처: docs/fa/qa-brief.md · 사용자 원문 · framing audit 없음 -->')" "늦은 짝 픽스처(M): qa 의 첫 구간(표지 있음)이 짝 바로 뒤다"
printf -- '- **S8** 🗣 발화 (round 4):\n  > 늦은 짝 뒤에 자란 말\n' >> "$FA/docs/fa/qa-brief.audit.md"
gx "$FA" add -- docs/fa && gx "$FA" commit -qm qa-grown
assert_eq "$(fa_orig_in qa mq)" "0" "늦은 짝 뒤 framing 없이 옮긴 brief(M): 자란 audit 를 인자 없이 붙이면 rc 0"
assert_eq "$(qa_marked qa mq)" "3" "늦은 짝 뒤 framing 없이 옮긴 brief(M): 새 꼬리 구간에도 표지를 적는다(셋)"
assert_eq "$(fn_said)" "1" "늦은 짝 뒤 framing 없이 옮긴 brief(M): framing 없이 옮겼다는 화면 줄을 낸다"
assert_eq "$(fa_orig_in qr ms)" "0" "늦은 짝 픽스처(S): qr 을 인자 없이 옮긴다"
assert_eq "$(fa_orig_in qr ms --framing-audit docs/fa/ka-other.audit.md)" "0" "늦은 짝 픽스처(S): qr 에 짝을 끝에 덧붙인다"
assert_eq "$(fa_orig_in qs ms)" "0" "늦은 짝 픽스처(S): 다른 인터뷰 qs 를 인자 없이 옮긴다(첫 구간에 표지)"
printf -- '---\ntype: interview-state\nseed: docs/fa/lx-seed.md\nphase: 2\n---\n' > "$FA/docs/fa/qs-brief.state.md"
gx "$FA" add -- docs/fa && gx "$FA" commit -qm qs-seed-lost
b_pair="$(snap "$FA")"
pair_stop "$(fa_orig_in qs ms)" "늦은 짝 뒤 framing 없이 옮긴 brief(S): seed 의 audit 를 찾지 못하면"
assert_eq "$(fn_said)" "0" "늦은 짝 뒤 framing 없이 옮긴 brief(S): 멈추면 화면 줄도 없다"
# 짝 바로 뒤의 brief 가 표지 없이 옮겨진 다른 꼴 — 그 brief 의 framing 이 사본에 이미 같은 바이트로 있어 그 구간을 건너뛰었다.
# qc1 을 Y(ka-seed)로 처음부터 → qc2 를 인자 없이 뒤 X(ka-other) 짝을 끝에 → qc3(①이 멈춘다)을 --framing-audit Y 로: Y 구간은 건너뛰고
# qc3 의 첫 구간이 X 짝 바로 뒤에 표지 없이 붙는다. 그 brief 는 framing 원문(Y)과 함께 옮겨졌으므로 인자 없이 다시 불러도 통과한다.
assert_eq "$(fa_orig_in qc1 mc --framing-audit docs/fa/ka-seed.audit.md)" "0" "건너뛴 framing 픽스처: qc1 을 Y 로 처음부터 만든다"
assert_eq "$(fa_orig_in qc2 mc)" "0" "건너뛴 framing 픽스처: qc2 를 인자 없이 옮긴다"
assert_eq "$(fa_orig_in qc2 mc --framing-audit docs/fa/ka-other.audit.md)" "0" "건너뛴 framing 픽스처: qc2 에 X 짝을 끝에 덧붙인다"
assert_eq "$(fa_orig_in qc3 mc --framing-audit docs/fa/ka-seed.audit.md)" "0" "건너뛴 framing 픽스처: qc3 을 --framing-audit Y 로 옮긴다(Y 구간은 이미 같아 건너뛴다)"
assert_eq "$(marker_heads "$(fa_o mc)" | sed -n 7,9p)" "$(printf '%s\n' '<!-- 출처: docs/fa/ka-other.audit.md · 원문 -->' '<!-- 출처: docs/fa/ka-other.audit.md · 질문 전체 -->' '<!-- 출처: docs/fa/qc3-brief.md · 사용자 원문 · framing docs/fa/ka-seed.audit.md -->')" "건너뛴 framing 픽스처: qc3 의 첫 구간(framing 표지는 Y)이 X 짝 바로 뒤다"
assert_eq "$(marker_heads "$(fa_o mc)" | grep -c 'ka-seed.audit.md · ')" "2" "건너뛴 framing 픽스처: qc3 이 받은 Y 의 원문 · 질문 전체가 사본에 있다"
cp "$(fa_o mc)" "$T/mc.o"
assert_eq "$(fa_orig_in qc3 mc)" "0" "건너뛴 framing: 제 framing(Y)이 사본에 있는 brief 는 인자 없이 다시 불러도 rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "건너뛴 framing: 붙일 것이 없다"
cmp -s "$(fa_o mc)" "$T/mc.o" && ok "건너뛴 framing: 사본 바이트 그대로" || no "건너뛴 framing: 사본이 바뀌었다"

# ── 머지된 에픽은 team 에서도 바꾸지 않는다(계획 1 의 P6 를 되돌린다) ─────────────
# 픽스처: 새 사본 mg 에 create --layout team → 커밋 · push → feature/t-e1 에 커밋 하나 → main 에 merge 커밋으로 합쳐 push(E1 이 「머지됨」)
fresh mg
MG="$T/mg"
mgupdate() {  # mgupdate <표> — mg 로드맵을 다시 나눈다, rc 를 echo 한다
  (cd "$MG" && python3 "$RW" update --roadmap "${RD}mg/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$1" --date 2026-11-16 --change "머지 보호 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
mg_stage() {  # mg_stage <번호> — 기본 브랜치의 mg 로드맵에서 그 블록의 단계
  (cd "$MG" && python3 "$RS" --json "${RD}mg/roadmap.md") > "$T/mg.json" 2>/dev/null
  python3 -c 'import json, sys; r = json.load(open(sys.argv[1], encoding="utf-8")); print(next(b["stage"] for b in r["blocks"] if b["id"] == sys.argv[2]))' "$T/mg.json" "$1"
}
assert_eq "$(ttc "$MG" "$T/mg.md" "${RD}mg")" "0" "머지 픽스처: create --layout team rc 0"
gx "$MG" add -- "${RD}mg" && gx "$MG" commit -qm mg-team && gx "$MG" push -q origin main
gx "$MG" checkout -qb feature/t-e1 && printf 'e1 일\n' > "$MG/mg-e1.txt" && gx "$MG" add -- mg-e1.txt && gx "$MG" commit -qm mg-e1
gx "$MG" checkout -q main && gx "$MG" merge -q --no-ff feature/t-e1 -m "Merge pull request #7 from o/feature/t-e1" && gx "$MG" push -q origin main feature/t-e1
assert_eq "$(mg_stage E1)" "머지됨" "머지 픽스처: E1 이 머지됨이다"
assert_eq "$(gx "$MG" status --porcelain)" "" "머지 픽스처: 작업 트리가 깨끗하다"
(cd "$MG" && python3 "$RW" extract --roadmap "${RD}mg/roadmap.md") > "$T/mgx.md"
b_mg="$(snap "$MG")"
cell "$T/mgx.md" "$T/mg-goal.md" E1 "의도" "머지 뒤 바꾼 의도"
assert_eq "$(mgupdate "$T/mg-goal.md")" "1" "머지 보호: 머지된 E1 의 의도를 바꾼 표 rc 1"
assert_contains "$(cat "$T/out.txt")" "머지되거나 끝난 에픽은 바꾸거나 지우지 않는다 — E1" "머지 보호: 의도를 바꾼 표 — 거절 글"
[ "$(snap "$MG")" = "$b_mg" ] && ok "머지 보호: 의도를 바꾼 표 — 나무 그대로" || no "머지 보호: 의도를 바꾼 표 — 나무가 바뀌었다"
cell "$T/mgx.md" "$T/mg-range.md" E1 "지시 원문 범위" "2–5"
assert_eq "$(changed_rows "$T/mgx.md" "$T/mg-range.md")" "E1 " "픽스처 mg-range.md: E1 의 범위 칸만 바꿨다"
assert_eq "$(mgupdate "$T/mg-range.md")" "1" "머지 보호: 머지된 E1 의 지시 원문 범위만 바꾼 표 rc 1(종료 코드 4 가 아니다)"
assert_contains "$(cat "$T/out.txt")" "머지되거나 끝난 에픽은 바꾸거나 지우지 않는다 — E1" "머지 보호: 범위만 바꾼 표 — 같은 거절 글"
assert_not_contains "$(cat "$T/out.txt")" "아무것도 쓰지 않았다" "머지 보호: 범위만 바꾼 표 — 「아무것도 쓰지 않았다」 로 가지 않는다"
[ "$(snap "$MG")" = "$b_mg" ] && ok "머지 보호: 범위만 바꾼 표 — 나무 그대로" || no "머지 보호: 범위만 바꾼 표 — 나무가 바뀌었다"
cell "$T/mgx.md" "$T/mg-range2.md" E2 "지시 원문 범위" "9–13"
assert_eq "$(mgupdate "$T/mg-range2.md")" "4" "머지 보호 양의 짝: 머지되지 않은 E2 의 범위만 바꾼 표는 종료 코드 4"
assert_contains "$(cat "$T/out.txt")" "아무것도 쓰지 않았다" "머지 보호 양의 짝: 「아무것도 쓰지 않았다」"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 지시 원문 범위는 이 브랜치의 INTENT.md 에서 읽는다 — 과제 브랜치의 INTENT.md 를 고쳤으면 그 브랜치가 이 브랜치에 합쳐진 뒤에 같은 표로 다시 돌아야 0 이다(그 전에는 같은 고칠 글을 다시 내고 종료 코드 4 다)" "넘김 C: 범위를 고칠 때 어느 INTENT.md 를 읽는지와 0 이 되는 때를 말한다"
assert_eq "$(grep -c '손으로 고칠 것 — ' "$T/out.txt")" "1" "넘김 C: 덧붙인 줄은 고칠 것 머리 줄로 세지 않는다"
[ "$(snap "$MG")" = "$b_mg" ] && ok "머지 보호 양의 짝: 범위만 바꾼 표 — 쓰지 않았다" || no "머지 보호 양의 짝: 범위만 바꾼 표인데 나무가 바뀌었다"
# 범위를 과제 브랜치의 INTENT.md 에서만 고쳤다 — 그 브랜치가 합쳐지기 전에는 4, 합쳐진 뒤 같은 표는 0. 뒤 단언이 mg 의 지금 상태에 기대므로 사본에서 한다
MG0="$MG"; cp -R "$MG" "$T/mg5"; MG="$T/mg5"; I5="$MG/${RD}mg/jobs/E2/INTENT.md"
gx "$MG" checkout -qb feature/t-e2-range && sed 's/9–12행/9–13행/' "$MG0/${RD}mg/jobs/E2/INTENT.md" > "$I5" && gx "$MG" commit -qam "E2 범위" && gx "$MG" checkout -q main
assert_eq "$(mgupdate "$T/mg-range2.md")" "4" "재분해: 과제 브랜치에서만 고쳤으면 4"
gx "$MG" merge -q --no-edit feature/t-e2-range
assert_eq "$(mgupdate "$T/mg-range2.md")" "0" "재분해: 그 브랜치가 합쳐진 뒤 같은 표는 0"
MG="$MG0"
cell "$T/mgx.md" "$T/mg-goal2.md" E2 "의도" "머지 안 된 E2 의 새 의도"
assert_eq "$(mgupdate "$T/mg-goal2.md")" "4" "넘김 C 음의 짝: 범위가 같고 의도만 바뀐 표는 종료 코드 4"
assert_not_contains "$(cat "$T/out.txt")" "지시 원문 범위는 이 브랜치의 INTENT.md 에서 읽는다" "넘김 C 음의 짝: 범위가 같으면 그 줄을 내지 않는다"
# 차례만 다른 범위 — INTENT.md 는 「9–12 · 2–4」, 표는 「2–4 · 9–12」
I2MG="$MG/${RD}mg/jobs/E2/INTENT.md"
cp "$I2MG" "$T/mg-i2"
sed 's/9–12행$/9–12행 · 2–4행/' "$T/mg-i2" > "$I2MG"
assert_file_has "$I2MG" "- 범위: intent/original.md 9–12행 · 2–4행" "픽스처: E2 의 INTENT.md 범위가 9–12 · 2–4 다"
(cd "$MG" && python3 "$RW" extract --roadmap "${RD}mg/roadmap.md") > "$T/mgx2.md"
cell "$T/mgx2.md" "$T/mg-order.md" E2 "지시 원문 범위" "2–4 · 9–12"
assert_eq "$(changed_rows "$T/mgx2.md" "$T/mg-order.md")" "E2 " "픽스처 mg-order.md: E2 의 범위 칸만 2–4 · 9–12 로"
assert_eq "$(mgupdate "$T/mg-order.md")" "0" "차례만 다른 범위: 손으로 고칠 것이 없다(rc 0)"
assert_not_contains "$(cat "$T/out.txt")" "손으로 고칠 것" "차례만 다른 범위: 고칠 글을 내지 않는다"
assert_contains "$(cat "$T/out.txt")" "바뀐 에픽이 없다" "차례만 다른 범위: 바뀐 에픽이 없다"
cp "$T/mg-i2" "$I2MG"

# ── 잔여: 종류 전환 · 범위 칸 · 손으로 둔 번호 파일 · 범위 줄 없는 INTENT.md · 에픽 번호 꼴 이름 ─────────────
fresh rz
RZ="$T/rz"
rzupdate() {  # rzupdate <표> — rz 로드맵을 다시 나눈다, rc 를 echo 한다
  (cd "$RZ" && python3 "$RW" update --roadmap "${RD}rz/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$1" --date 2026-11-16 --change "잔여 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
rzextract() { (cd "$RZ" && python3 "$RW" extract --roadmap "${RD}rz/roadmap.md") > "$1" 2>&1; echo $?; }   # rzextract <출력 파일> — rc 를 echo 한다
rzjob() { atbranch "$RZ" fix/rz rzjob_raw "$1"; }
rzjob_raw() {  # rzjob <이름> — rz 로드맵에 단순 작업을 만든다(fix/rz 에서), rc 를 echo 한다
  (cd "$RZ" && python3 "$RW" job new --roadmap "${RD}rz/roadmap.md" --name "$1" --branch fix/rz --paths a.py --goal "잔여 과제" < "$T/said2.txt") > "$T/out.txt" 2>&1; echo $?; }
assert_eq "$(ttc "$RZ" "$T/rz.md" "${RD}rz")" "0" "잔여 픽스처: create --layout team rc 0"
gx "$RZ" add -- "${RD}rz" && gx "$RZ" commit -qm rz-team && gx "$RZ" push -q origin main
# 에픽 번호 꼴의 과제 이름
b_rz="$(snap "$RZ")"
assert_eq "$(rzjob E7)" "1" "job new --name E7: rc 1"
assert_contains "$(cat "$T/out.txt")" "E7 은 에픽 번호 꼴이다 — 뒤에 올 에픽의 과제 폴더 자리를 막는다" "job new --name E7: 에픽 번호 꼴이라 거절한다"
[ "$(snap "$RZ")" = "$b_rz" ] && ok "job new --name E7: 나무 그대로" || no "job new --name E7: 나무가 바뀌었다"
assert_eq "$(rzjob E7a)" "1" "job new --name E7a: 끝 소문자 하나가 붙은 번호 꼴도 rc 1"
assert_contains "$(cat "$T/out.txt")" "E7a 은 에픽 번호 꼴이다 — 뒤에 올 에픽의 과제 폴더 자리를 막는다" "job new --name E7a: 에픽 번호 꼴이라는 사유로 거절한다"
assert_eq "$(rzjob e7x)" "1" "job new --name e7x: rc 1(대소문자 없이 보면 에픽 번호 꼴 E7x 다)"
assert_eq "$(rzjob e7)" "1" "AC9 job new --name e7: 소문자 에픽 번호 꼴도 거절"
assert_contains "$(cat "$T/out.txt")" "은 에픽 번호 꼴이다" "AC9 e7: 사유"
# 범위 줄이 없는 INTENT.md — extract 가 표가 틀렸다고 내지 않고 그 파일을 짚는다
I1RZ="$RZ/${RD}rz/jobs/E1/INTENT.md"
cp "$I1RZ" "$T/rz-i1"
grep -v '^- 범위: intent/' "$T/rz-i1" > "$I1RZ"
assert_eq "$(grep -c '^- 범위: intent/' "$I1RZ")" "0" "픽스처: E1 의 INTENT.md 에서 범위 줄을 지웠다"
assert_eq "$(rzextract "$T/rzx-bad.md")" "1" "범위 줄 없는 INTENT.md: extract rc 1"
assert_contains "$(cat "$T/rzx-bad.md")" "${RD}rz/jobs/E1/INTENT.md: 지시 원문에 줄 범위가 없다 — 표의 그 행을 만들 수 없다" "범위 줄 없는 INTENT.md: 그 경로와 사유를 낸다"
assert_not_contains "$(cat "$T/rzx-bad.md")" "| E1 |" "범위 줄 없는 INTENT.md: 표를 내지 않는다"
cp "$T/rz-i1" "$I1RZ"
assert_eq "$(rzextract "$T/rzx.md")" "0" "범위 줄을 되돌리면 extract rc 0(양의 짝)"
# 새 에픽 E3 자리에 손으로 둔 번호 파일
mkdir -p "$RZ/${RD}rz/jobs/E3"
printf '# 손으로 둔 번호 파일\n' > "$RZ/${RD}rz/jobs/E3/sources.md"
cp "$RZ/${RD}rz/jobs/E3/sources.md" "$T/rz-e3.hand"
cell "$T/rzx.md" "$T/rz-e30.md" E2 "배정 번호" "ST1 · K1 · RC1 · S3"
{ cat "$T/rz-e30.md"; printf '%s\n' '| E3 | 셋째 과제 | 묶음 | 셋째를 연다 | 한다 셋 / 안 한다 넷 | E2 | feature/t-e3 | 없음 | S4 | 없음 | 없음 | 2–3 |'; } > "$T/rz-e3.md"
b_rz="$(snap "$RZ")"
assert_eq "$(rzupdate "$T/rz-e3.md")" "1" "새 에픽 E3 자리에 손으로 둔 sources.md: rc 1"
assert_contains "$(cat "$T/out.txt")" "이 생성기가 만들지 않은 파일은 덮어쓰지 않는다 — ${RD}rz/jobs/E3/sources.md" "손으로 둔 sources.md: 옛 형식의 묶음 규칙과 같은 글로 짚는다"
cmp -s "$RZ/${RD}rz/jobs/E3/sources.md" "$T/rz-e3.hand" && ok "손으로 둔 sources.md: 바이트 그대로" || no "손으로 둔 sources.md 를 덮어썼다"
[ "$(snap "$RZ")" = "$b_rz" ] && ok "손으로 둔 sources.md: 나무 그대로" || no "손으로 둔 sources.md: 나무가 바뀌었다"
rm -r -- "$RZ/${RD}rz/jobs/E3"
assert_eq "$(rzupdate "$T/rz-e3.md")" "0" "자리가 비면 새 에픽 E3 을 받는다: rc 0(양의 짝)"
assert_file_has "$RZ/${RD}rz/jobs/E3/sources.md" "ids: [S4]" "새 에픽 E3 의 sources.md 를 생성기가 썼다"
# 「범위」 칸만 바꾼 표 — 종료 코드 4 와 새 하지 않을 것 글
rzextract "$T/rzx2.md" > /dev/null
cell "$T/rzx2.md" "$T/rz-scope.md" E1 "범위" "한다 폴더 / 안 한다 배포와 권한"
assert_eq "$(changed_rows "$T/rzx2.md" "$T/rz-scope.md")" "E1 " "픽스처 rz-scope.md: E1 의 범위 칸만 바꿨다"
assert_eq "$(rzupdate "$T/rz-scope.md")" "4" "「범위」 칸만 바꾼 표: 종료 코드 4"
assert_contains "$(sed -n '/손으로 고칠 것 — E1 /,$p' "$T/out.txt")" "$(printf '  하지 않을 것:\n    - 배포와 권한')" "「범위」 칸만 바꾼 표: 「하지 않을 것:」 아래 새 글"
# 종류 전환 — 묶음 E2 를 결정으로: 과제 폴더는 그대로 두고 알린다
rzextract "$T/rzx3.md" > /dev/null
cell "$T/rzx3.md" "$T/rz-k0.md" E1 "넘기는 것" "없음"
cell "$T/rz-k0.md" "$T/rz-k1.md" E2 "종류" "결정"
cell "$T/rz-k1.md" "$T/rz-k2.md" E2 "브랜치" "없음"
cell "$T/rz-k2.md" "$T/rz-k3.md" E2 "받는 것" "없음"
cell "$T/rz-k3.md" "$T/rz-kind.md" E2 "지시 원문 범위" "없음"
b_e2="$(snap "$RZ/${RD}rz/jobs/E2")"
assert_eq "$(rzupdate "$T/rz-kind.md")" "0" "종류 전환(묶음 E2 → 결정): rc 0"
[ "$(snap "$RZ/${RD}rz/jobs/E2")" = "$b_e2" ] && ok "종류 전환(묶음 E2 → 결정): jobs/E2 폴더 그대로" || no "종류 전환: jobs/E2 폴더가 바뀌었다"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 사라진 에픽 E2: 과제 폴더 ${RD}rz/jobs/E2 를 그대로 뒀다 — 필요 없으면 손으로 지운다" "종류 전환(묶음 E2 → 결정): 사라진 에픽 알림"
# 종류 전환 — 결정 P1 을 묶음으로(범위 칸 채움): 과제 폴더를 깐다
rzextract "$T/rzx4.md" > /dev/null
cell "$T/rzx4.md" "$T/rz-p0.md" P1 "종류" "묶음"
cell "$T/rz-p0.md" "$T/rz-p1.md" P1 "브랜치" "feature/t-p1"
cell "$T/rz-p1.md" "$T/rz-p1b.md" P1 "지시 원문 범위" "5–6"
[ ! -e "$RZ/${RD}rz/jobs/P1" ] && ok "픽스처: 결정 P1 의 과제 폴더가 없다" || no "픽스처: 결정 P1 의 과제 폴더가 이미 있다"
assert_eq "$(rzupdate "$T/rz-p1b.md")" "0" "종류 전환(결정 P1 → 묶음): rc 0"
[ -f "$RZ/${RD}rz/jobs/P1/INTENT.md" ] && [ -f "$RZ/${RD}rz/jobs/P1/results/.gitkeep" ] && ok "종류 전환(결정 P1 → 묶음): jobs/P1/INTENT.md · .gitkeep 을 깔았다" || no "종류 전환: jobs/P1 을 깔지 않았다"
assert_file_has "$RZ/${RD}rz/jobs/P1/INTENT.md" "- 범위: intent/original.md 5–6행" "종류 전환(결정 P1 → 묶음): INTENT.md 가 표의 범위를 적는다"
# 종류 전환 — 결정이 된 E2 를 다시 묶음으로: 그대로 둔 과제 폴더의 파일은 덮어쓰지 않되, 남의 파일이라고 말하지 않는다
rzextract "$T/rzx5.md" > /dev/null
cell "$T/rzx5.md" "$T/rz-b0.md" E2 "종류" "묶음"
cell "$T/rz-b0.md" "$T/rz-b1.md" E2 "브랜치" "feature/t-e2"
cell "$T/rz-b1.md" "$T/rz-back.md" E2 "지시 원문 범위" "9–12"
[ -f "$RZ/${RD}rz/jobs/E2/sources.md" ] && [ -f "$RZ/${RD}rz/jobs/E2/INTENT.md" ] && ok "픽스처: 결정이 된 E2 의 과제 폴더가 그대로 있다" || no "픽스처: E2 의 과제 폴더가 없다"
b_rz="$(snap "$RZ")"
assert_eq "$(rzupdate "$T/rz-back.md")" "1" "묶음 → 결정 → 묶음(E2): rc 1"
assert_contains "$(cat "$T/out.txt")" "${RD}rz/jobs/E2/sources.md 가 이미 있다 — 묶음이 아니던 과제 E2 의 자리에 남은 파일이다" "묶음 → 결정 → 묶음(E2): 남은 파일이라는 사유"
assert_not_contains "$(cat "$T/out.txt")" "이 생성기가 만들지 않은 파일" "묶음 → 결정 → 묶음(E2): 생성기가 만들지 않았다고 말하지 않는다"
[ "$(snap "$RZ")" = "$b_rz" ] && ok "묶음 → 결정 → 묶음(E2): 나무 그대로" || no "묶음 → 결정 → 묶음(E2): 나무가 바뀌었다"
# 틀의 넘김 문장이 사용자 글(brief 의 위험 줄)에도 있다 — 그린 글이 아니라 틀에서 바꾸므로 거절하지 않는다
fresh ho
sed 's/^- 위험 K1 — 숨은 가정: 팀 이름이 역할 이름과 겹친다 — 근거 약함$/- 위험 K1 — 숨은 가정: 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. — 근거 약함/' \
  "$T/ho/docs/iv/t-brief-interview.md" > "$T/ho-brief" && cp "$T/ho-brief" "$T/ho/docs/iv/t-brief-interview.md"
assert_eq "$(grep -c '에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다\.' "$T/ho/docs/iv/t-brief-interview.md")" "1" "픽스처: brief 의 위험 줄에 옛 넘김 문장"
gx "$T/ho" commit -qm ho-brief -- docs/iv/t-brief-interview.md
assert_eq "$(ttc "$T/ho" "$T/ho.md" "${RD}ho")" "0" "brief 의 글에 옛 넘김 문장이 있어도 create --layout team rc 0"
assert_contains "$(grep '^- K1 — ' "$T/ho/${RD}ho/roadmap.md")" "숨은 가정: 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다." "사용자 글의 옛 문장은 그대로 남는다(로드맵의 위험 K1 줄)"
assert_eq "$(grep -c '에픽마다 과제 폴더의 INTENT.md 를 넘긴다\.' "$T/ho/${RD}ho/roadmap.md")" "1" "머리 글은 team 문장 하나다"
assert_eq "$(grep -c '에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다\.' "$T/ho/${RD}ho/roadmap.md")" "1" "옛 문장은 사용자 글의 한 번뿐이다"

# ── 단계를 셀 수 없는 team 로드맵의 update 는 쓰지 않는다(머지 여부를 모른다) ─────────────
fresh nh
NH="$T/nh"
nhupdate() {  # nhupdate <표> — nh 로드맵을 다시 나눈다, rc 를 echo 한다
  (cd "$NH" && python3 "$RW" update --roadmap "${RD}nh/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$1" --date 2026-11-16 --change "모름 재분해" --approval "다시 나눈다") > "$T/out.txt" 2>&1; echo $?; }
assert_eq "$(ttc "$NH" "$T/nh.md" "${RD}nh")" "0" "모름 픽스처: create --layout team rc 0"
gx "$NH" add -- "${RD}nh" && gx "$NH" commit -qm nh-team && gx "$NH" push -q origin main
(cd "$NH" && python3 "$RW" extract --roadmap "${RD}nh/roadmap.md") > "$T/nhx.md"
cell "$T/nhx.md" "$T/nh-goal.md" E1 "의도" "모를 때 바꾼 의도"
cell "$T/nhx.md" "$T/nh-range.md" E2 "지시 원문 범위" "9–13"
nh_blocks() {  # nh_blocks — 기본 브랜치의 nh 로드맵 상태에서 단계를 센 블록 수(「알 수 없음」 은 세지 않는다)
  (cd "$NH" && python3 "$RS" --json "${RD}nh/roadmap.md") > "$T/nh.json" 2>/dev/null
  python3 -c 'import json, sys; r = json.load(open(sys.argv[1], encoding="utf-8")); print(sum(1 for b in r["blocks"] if b["stage"] != "알 수 없음"))' "$T/nh.json"
}
assert_eq "$(nh_blocks)" "3" "모름 픽스처 양성 대조: 기본 브랜치를 알면 세 블록의 단계를 센다"
gx "$NH" remote set-head origin -d
assert_eq "$(nh_blocks)" "0" "모름 픽스처: origin/HEAD 를 지우면 단계를 센 블록이 없다"
gx "$NH" rev-parse -q --verify refs/remotes/origin/HEAD > /dev/null && no "모름 픽스처: origin/HEAD 가 남았다" || ok "모름 픽스처: origin/HEAD 가 없다"
assert_eq "$(gx "$NH" status --porcelain)" "" "모름 픽스처: 작업 트리가 깨끗하다"
b_nh="$(snap "$NH")"
assert_eq "$(nhupdate "$T/nh-goal.md")" "1" "단계를 셀 수 없다 · 의도를 바꾼 표: rc 1"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 쓰지 않았다 — 머지 여부를 알 수 없다" "단계를 셀 수 없다 · 의도를 바꾼 표: 머지 여부를 알 수 없다고 멈춘다"
[ "$(snap "$NH")" = "$b_nh" ] && ok "단계를 셀 수 없다 · 의도를 바꾼 표: 나무 그대로" || no "단계를 셀 수 없다 · 의도를 바꾼 표: 나무가 바뀌었다"
assert_eq "$(nhupdate "$T/nh-range.md")" "1" "단계를 셀 수 없다 · 범위만 바꾼 표: rc 1(종료 코드 4 가 아니다)"
assert_contains "$(cat "$T/out.txt")" "[spec-distill] 쓰지 않았다 — 머지 여부를 알 수 없다" "단계를 셀 수 없다 · 범위만 바꾼 표: 머지 여부를 알 수 없다고 멈춘다"
assert_not_contains "$(cat "$T/out.txt")" "손으로 고칠 것" "단계를 셀 수 없다 · 범위만 바꾼 표: 고칠 글을 내지 않는다"
[ "$(snap "$NH")" = "$b_nh" ] && ok "단계를 셀 수 없다 · 범위만 바꾼 표: 나무 그대로" || no "단계를 셀 수 없다 · 범위만 바꾼 표: 나무가 바뀌었다"

# ── 원자료 사본의 출처 경로 (보안 지적 AC1 · AC3) ───────────────────────────────
# 출처는 로드맵 source_brief · 그 audit · framing audit(견주는 파일의 머리 type 이 intent-seed-audit — 옛 기록은 interview-seed-audit) 가운데 하나다.
fresh src
SRC="$T/src"
gx "$SRC" config maintenance.auto false && gx "$SRC" config gc.auto 0   # 커밋 뒤의 자동 묶기를 끈다 — 아래에서 낱개 객체 파일을 치운다(#529)
assert_eq "$(ttc "$SRC" "$T/src.md" "${RD}src")" "0" "출처 픽스처: create --layout team rc 0"
gx "$SRC" add -- "${RD}src" && gx "$SRC" commit -qm src-team && gx "$SRC" push -q origin main
SRCO="$SRC/${RD}src/intent/original.md"
cp "$SRCO" "$T/src.o"
srccheck() { (cd "$T/src" && python3 "$S/team_layout.py" check --roadmap "${RD}src/roadmap.md" "$@") > "$T/chk.txt" 2>&1; echo $?; }
cat > "$T/plant.py" <<'PY'
import subprocess, sys
sys.path.insert(0, sys.argv[1])
import team_files
repo, path, source, commit, first, last = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
blob = subprocess.run(["git", "-C", repo, "cat-file", "blob", "%s:%s" % (commit, source)], stdout=subprocess.PIPE, check=True).stdout
lines = team_files.byte_lines(blob)[first - 1:last]
data = open(path, "rb").read()
new, _notes = team_files.extend_original(data, [(source, commit, "사용자 원문", first, lines, "")])
open(path, "wb").write(new)
PY
plant() {  # plant <레포> <원자료 사본> <출처> <커밋> <첫 줄> <끝 줄> — 그 커밋의 그 줄들을 사본 끝에 구간 하나로 붙인다
  local before; before="$(markers "$2")"
  python3 "$T/plant.py" "$S" "$@"
  assert_eq "$(markers "$2")" "$((before + 1))" "plant: 구간 하나를 붙였다(${3} ${5}–${6}행)"
}
assert_eq "$(srccheck)" "0" "AC3 framing 있음: 만든 그대로의 사본(framing 원문 · 질문 전체 · brief · audit)은 rc 0"
assert_grep "$(marker_heads "$SRCO" | head -n 1)" '^<!-- 출처: docs/iv/t-seed-interview\.audit\.md · 원문 -->$' "AC3 framing 있음: 첫 구간이 framing audit 에서 왔다(양성 대조의 전제)"
# 위조 출처 — audit 를 베껴 §6 한 줄만 바꾼 새 파일
mkdir -p "$SRC/docs/x"
sed 's/^  > 둘째 말$/  > 위조한 말/' "$SRC/docs/iv/t-brief-interview.audit.md" > "$SRC/docs/x/forged.audit.md"
gx "$SRC" add -- docs/x && gx "$SRC" commit -qm forged
FL="$(grep -n '^  > 위조한 말$' "$SRC/docs/x/forged.audit.md" | cut -d: -f1)"
[ -n "$FL" ] && ok "픽스처: 위조 파일에 바꾼 줄이 있다(${FL}행)" || no "픽스처: 위조 파일에 바꾼 줄이 없다"
plant "$SRC" "$SRCO" docs/x/forged.audit.md "$(gx "$SRC" rev-parse HEAD)" "$FL" "$FL"
assert_eq "$(srccheck)" "1" "AC1 위조 출처: rc 1"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/x/forged.audit.md · 사용자 원문 " "AC1 위조 출처: 그 구간의 자리를 짚는다"
assert_contains "$(cat "$T/chk.txt")" "출처가 로드맵 source_brief(docs/iv/t-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "AC1 위조 출처: 사유를 낸다"
cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "AC1 위조 출처: 되돌린 사본은 rc 0(양성 짝)"
# 빈 source_brief — 따옴표 친 빈 값이어도 출처 검사가 조용히 꺼지지 않는다
plant "$SRC" "$SRCO" docs/x/forged.audit.md "$(gx "$SRC" rev-parse HEAD)" "$FL" "$FL"
RM="$SRC/${RD}src/roadmap.md"; cp "$RM" "$T/src.rm"
for q in '""' "''"; do
  sed "s|^source_brief: .*|source_brief: ${q}|" "$T/src.rm" > "$RM"
  assert_eq "$(srccheck)" "1" "AC1 빈 source_brief: ${q} 이면 rc 1"
  assert_contains "$(cat "$T/chk.txt")" "frontmatter source_brief 가 없다" "AC1 빈 source_brief: ${q} 이면 오류 줄이 있다"
  assert_eq "$(grep -c 'frontmatter source_brief 가 없다' "$T/chk.txt")" "1" "AC1 빈 source_brief: ${q} 오류 줄은 한 번"
done
cp "$T/src.rm" "$RM"; cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "AC1 빈 source_brief: 값을 되돌린 사본은 rc 0(양성 짝)"
# 다른 brief — 같은 레포의 다른 컨텍스트 쌓기가 낸 brief
UL="$(grep -n '^  > 팀 폴더를 만들어 달라$' "$SRC/docs/iv/u-brief-interview.md" | cut -d: -f1)"
[ -n "$UL" ] && ok "픽스처: 다른 brief 에 그 줄이 있다(${UL}행)" || no "픽스처: 다른 brief 에 그 줄이 없다"
plant "$SRC" "$SRCO" docs/iv/u-brief-interview.md "$(gx "$SRC" rev-parse HEAD)" "$UL" "$UL"
assert_eq "$(srccheck)" "1" "AC1 다른 brief: 다른 brief 의 §6 줄을 붙인 사본은 rc 1"
assert_contains "$(cat "$T/chk.txt")" "team 로드맵의 결과물(brief)은 옮기지 않는다" "AC5 결과물을 옮긴 로드맵: 문구"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/iv/u-brief-interview.md · 사용자 원문 " "AC1 다른 brief: 그 구간의 자리를 짚는다"
assert_contains "$(cat "$T/chk.txt")" "출처가 로드맵 source_brief(docs/iv/t-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "AC1 다른 brief: 사유를 낸다"
cp "$T/src.o" "$SRCO"
b_src="$(snap "$SRC")"
assert_eq "$( (cd "$SRC" && python3 "$RW" original --brief docs/iv/u-brief-interview.md --out "${RD}src") > "$T/out.txt" 2>&1; echo $?)" "1" "AC1 다른 brief · original: rc 1"
assert_contains "$(cat "$T/out.txt")" "검사 실패" "AC1 다른 brief · original: 쓰기 전 검사에서 거절한다"
assert_contains "$(cat "$T/out.txt")" "출처가 로드맵 source_brief(docs/iv/t-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "AC1 다른 brief · original: 사유를 낸다"
[ "$(snap "$SRC")" = "$b_src" ] && ok "AC1 다른 brief · original: 나무 그대로" || no "AC1 다른 brief · original: 나무가 바뀌었다"
# 읽지 못한 커밋 — 없는 커밋을 출처로 적으면 대체 대조가 기준의 같은 파일과 견준다. 그 파일에도 출처 규칙이 걸린다
NOSHA=0123456789abcdef0123456789abcdef01234567
gx "$SRC" cat-file -e "${NOSHA}^{commit}" 2>/dev/null && no "픽스처: 없는 커밋이 있다" || ok "픽스처: ${NOSHA:0:12} 는 없는 커밋이다"
plant_nosha() {  # plant_nosha <출처> <줄> — HEAD 의 그 줄을 붙인 뒤 그 구간의 출처 커밋을 없는 커밋으로 바꾼다
  local h; h="$(gx "$SRC" rev-parse HEAD)"
  plant "$SRC" "$SRCO" "$1" "$h" "$2" "$2"
  sed "s/@${h} /@${NOSHA} /" "$SRCO" > "$T/src.nosha" && cp "$T/src.nosha" "$SRCO"
  assert_eq "$(grep -c "@${NOSHA} " "$SRCO")" "1" "픽스처: 붙인 구간 하나의 출처 커밋을 없는 커밋으로 바꿨다(${1})"
}
plant_nosha docs/iv/u-brief-interview.md "$UL"
assert_eq "$(srccheck)" "1" "AC1 읽지 못한 커밋 · 다른 brief: 기준에 있는 다른 brief 의 줄은 rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처가 로드맵 source_brief(docs/iv/t-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "AC1 읽지 못한 커밋 · 다른 brief: 사유를 낸다"
assert_not_contains "$(cat "$T/chk.txt")" " — 같다" "AC1 읽지 못한 커밋 · 다른 brief: 「같다」 알림이 없다"
cp "$T/src.o" "$SRCO"
TL="$(grep -n '^  > 팀 폴더를 만들어 달라$' "$SRC/docs/iv/t-brief-interview.md" | cut -d: -f1)"
[ -n "$TL" ] && ok "픽스처: source_brief 에 그 줄이 있다(${TL}행)" || no "픽스처: source_brief 에 그 줄이 없다"
plant_nosha docs/iv/t-brief-interview.md "$TL"
assert_eq "$(srccheck)" "0" "AC1 읽지 못한 커밋 · source_brief: 기준의 같은 줄과 같으면 rc 0(양성 짝)"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${NOSHA:0:12} 를 읽지 못해 기준 refs/remotes/origin/HEAD 의 같은 줄과 견줬다 — 같다" "AC1 읽지 못한 커밋 · source_brief: 기준과 견줬다는 알림"
cp "$T/src.o" "$SRCO"
# 남는 것 — framing audit 꼴(머리 type interview-seed-audit)을 갖춘 새 파일은 지나간다(설계가 공시하는 경계 · framing 길의 양성 대조)
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 꾸민 framing 말\n' > "$SRC/docs/x/fake-seed.audit.md"
gx "$SRC" add -- docs/x && gx "$SRC" commit -qm fake-seed
plant "$SRC" "$SRCO" docs/x/fake-seed.audit.md "$(gx "$SRC" rev-parse HEAD)" 7 7
assert_eq "$(srccheck)" "0" "남는 것(framing 꼴): 머리 type 이 interview-seed-audit 인 새 파일의 줄은 rc 0"
cp "$T/src.o" "$SRCO"
# 남는 것 — 그 꼴의 파일을 커밋했다 같은 브랜치에서 지워도 지나가고, 기준과 견준 바뀐 파일 목록에는 나오지 않는다(형식 정본이 공시하는 경계)
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 지울 framing 말\n' > "$SRC/docs/x/gone-seed.audit.md"
gx "$SRC" add -- docs/x && gx "$SRC" commit -qm gone-seed
gone_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" rm -q -- docs/x/gone-seed.audit.md && gx "$SRC" commit -qm gone-seed-removed
[ ! -e "$SRC/docs/x/gone-seed.audit.md" ] && ok "픽스처: 지운 framing 꼴 파일이 HEAD 에 없다" || no "픽스처: 지운 framing 꼴 파일이 남았다"
plant "$SRC" "$SRCO" docs/x/gone-seed.audit.md "$gone_commit" 7 7
assert_eq "$(srccheck)" "1" "AC1 넣었다 지운 기록: 커밋했다 지운 framing 꼴 파일의 줄은 rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처 docs/x/gone-seed.audit.md 가 지금 HEAD 에 없고 출처 커밋 ${gone_commit:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다" "AC1 넣었다 지운 기록: 사유"
assert_contains "$(cat "$T/chk.txt")" "그 파일을 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다" "AC1 넣었다 지운 기록: 할 일"
# 얕은 복제 — 지운 커밋과 그 앞 커밋만 든 복제에서는 기준 이력을 읽을 수 없어 검사 불가다(--no-local 이 아니면 depth 를 무시한다)
rm -rf "$T/shal"
git clone -q --no-local --depth 2 "file://$T/src" "$T/shal"
assert_eq "$(git -C "$T/shal" rev-parse --is-shallow-repository)" "true" "픽스처: 얕은 복제다"
git -C "$T/shal" cat-file -e "${gone_commit}^{commit}" 2>/dev/null && ok "픽스처: 얕은 복제에 지운 커밋이 든다" || no "픽스처: 얕은 복제에 지운 커밋이 없다"
SHALO="$T/shal/${RD}src/intent/original.md"; cp "$SHALO" "$T/shal.o"
shalcheck() { (cd "$T/shal" && python3 "$S/team_layout.py" check --roadmap "${RD}src/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(shalcheck)" "0" "AC1 얕은 복제: 만든 그대로의 사본은 rc 0(양성 짝)"
plant "$T/shal" "$SHALO" docs/x/gone-seed.audit.md "$gone_commit" 7 7
assert_eq "$(shalcheck)" "3" "AC1 얕은 복제 · 지운 기록: rc 3"
assert_contains "$(cat "$T/chk.txt")" "얕은 복제라 기준" "AC1 얕은 복제: 사유"
assert_contains "$(cat "$T/chk.txt")" "의 이력이 다 있는지 알 수 없다 — 지금 HEAD 에 없는 출처 docs/x/gone-seed.audit.md 는 온전한 복제에서만 판정한다" "AC1 얕은 복제: 조상이 확인된 때는 조상을 못 봤다고 말하지 않는다"
cp "$T/shal.o" "$SHALO"
plant "$T/shal" "$SHALO" docs/x/fake-seed.audit.md "$(git -C "$T/shal" rev-parse HEAD)" 7 7
assert_eq "$(shalcheck)" "0" "AC1 얕은 복제 · 지금 HEAD 에 있는 framing 꼴 파일의 구간: rc 0"
cp "$T/shal.o" "$SHALO"
changed="$(gx "$SRC" diff --name-only refs/remotes/origin/HEAD HEAD)"
assert_contains "$changed" "docs/x/fake-seed.audit.md" "남는 것(지운 framing 꼴): 지우지 않은 파일은 바뀐 파일 목록에 나온다(양성 대조)"
assert_not_contains "$changed" "gone-seed" "남는 것(지운 framing 꼴): 지운 파일은 바뀐 파일 목록에 나오지 않는다"
cp "$T/src.o" "$SRCO"
# 양성 짝 — 기준 이력에 있던 기록은 같은 브랜치에서 지워도 지나간다(그 기록의 커밋만 기준에 올린다)
br="$(gx "$SRC" symbolic-ref --short HEAD)"
gx "$SRC" checkout -q --detach refs/remotes/origin/HEAD
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 기준에 있던 framing 말\n' > "$SRC/docs/x/kept-seed.audit.md"
gx "$SRC" add -- docs/x/kept-seed.audit.md && gx "$SRC" commit -qm kept-seed
kept_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" push -q origin HEAD:main
gx "$SRC" checkout -q "$br"
gx "$SRC" merge -q --no-edit refs/remotes/origin/main
gx "$SRC" rm -q -- docs/x/kept-seed.audit.md && gx "$SRC" commit -qm kept-seed-removed
[ ! -e "$SRC/docs/x/kept-seed.audit.md" ] && ok "픽스처: 기준에 있던 기록이 HEAD 에 없다" || no "픽스처: 기준에 있던 기록이 남았다"
gx "$SRC" merge-base --is-ancestor "$kept_commit" refs/remotes/origin/HEAD && ok "픽스처: 그 기록의 커밋이 기준 이력에 있다" || no "픽스처: 그 기록의 커밋이 기준 이력에 없다"
plant "$SRC" "$SRCO" docs/x/kept-seed.audit.md "$kept_commit" 7 7
assert_eq "$(srccheck)" "0" "AC1 넣었다 지운 기록 · 기준 이력에 있던 기록: rc 0(양성 짝)"
cp "$T/src.o" "$SRCO"
# 기준 이력에 있던 경로에 같은 브랜치에서 다른 내용을 커밋하고 옮긴 뒤 지운다 — 경로는 기준 이력에 있으나 출처 커밋은 기준의 조상이 아니다
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 같은 경로에 지어낸 framing 말\n' > "$SRC/docs/x/kept-seed.audit.md"
gx "$SRC" add -- docs/x/kept-seed.audit.md && gx "$SRC" commit -qm kept-seed-forged
forged_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" rm -q -- docs/x/kept-seed.audit.md && gx "$SRC" commit -qm kept-seed-forged-removed
gx "$SRC" cat-file -e "refs/remotes/origin/HEAD:docs/x/kept-seed.audit.md" 2>/dev/null && ok "픽스처: 그 경로는 기준에 있다(지금 HEAD 에는 없다)" || no "픽스처: 그 경로가 기준에 없다"
gx "$SRC" merge-base --is-ancestor "$forged_commit" refs/remotes/origin/HEAD && no "픽스처: 고친 커밋이 기준의 조상이다" || ok "픽스처: 고친 커밋은 기준의 조상이 아니다"
plant "$SRC" "$SRCO" docs/x/kept-seed.audit.md "$forged_commit" 7 7
assert_eq "$(srccheck)" "1" "AC1 기준 이력에 있던 경로에 다른 내용을 커밋하고 옮긴 뒤 지움: rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${forged_commit:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다" "AC1 기준 이력에 있던 경로에 다른 내용: 사유"
cp "$T/src.o" "$SRCO"
# 지운 파일 자리에 같은 이름의 폴더를 둔다 — 지금 HEAD 에 그 경로의 항목은 있어도 파일이 아니다
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 폴더로 가릴 framing 말\n' > "$SRC/docs/x/folder-seed.audit.md"
gx "$SRC" add -- docs/x/folder-seed.audit.md && gx "$SRC" commit -qm folder-seed
folder_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" rm -q -- docs/x/folder-seed.audit.md
mkdir -p "$SRC/docs/x/folder-seed.audit.md" && printf 'x\n' > "$SRC/docs/x/folder-seed.audit.md/keep.txt"
gx "$SRC" add -- docs/x/folder-seed.audit.md && gx "$SRC" commit -qm folder-seed-replaced
assert_eq "$(gx "$SRC" cat-file -t "HEAD:docs/x/folder-seed.audit.md")" "tree" "픽스처: 지금 HEAD 에 그 경로는 폴더다"
plant "$SRC" "$SRCO" docs/x/folder-seed.audit.md "$folder_commit" 7 7
gx "$SRC" merge-base --is-ancestor "$folder_commit" refs/remotes/origin/HEAD && no "픽스처: 그 출처 커밋이 기준의 조상이다" || ok "픽스처: 그 출처 커밋은 기준의 조상이 아니다"
assert_eq "$(srccheck)" "1" "AC1 지운 파일 자리의 같은 이름 폴더: rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${folder_commit:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다" "AC1 지운 파일 자리의 같은 이름 폴더: 사유"
cp "$T/src.o" "$SRCO"
# ── §8.4 · AC41 — 출처 커밋이 기준의 조상이 아니면 옮긴 줄이 지금 HEAD 의 출처 파일에도 같은 글자로 있어야 한다
seed_file() { printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> %s\n' "$2" > "$SRC/docs/x/$1" && gx "$SRC" add -- "docs/x/$1" && gx "$SRC" commit -qm "$1 — $2"; }
moved_reason() {  # moved_reason <출처> <출처 커밋> <라벨> — 어긋남 1 과 사유 · 할 일
  assert_eq "$(srccheck)" "1" "$3: rc 1"
  assert_contains "$(cat "$T/chk.txt")" "옮긴 줄이 지금 HEAD 의 출처 $1 에 같은 글자로 이어져 있지 않고 출처 커밋 ${2:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다" "$3: 사유"
  assert_contains "$(cat "$T/chk.txt")" "출처의 그 줄을 옮긴 때의 글자로 되돌린다. 사본이 아직 기준에 없으면 사본 파일을 지우고 처음 만들 때와 같은 인자로(framing 기록을 \`--framing-audit\` 로 주었으면 그것도) 다시 만들어도 된다" "$3: 할 일"
}
edit_plant_revert() {  # edit_plant_revert <출처> <옛 줄> <새 줄> — 그 줄을 고쳐 커밋하고 그 줄을 옮긴 뒤 되돌린다. EPR 에 고친 커밋
  local n
  n="$(grep -n -F -x -- "$2" "$SRC/$1" | head -n 1 | cut -d: -f1)"
  [ -n "$n" ] || { no "픽스처: $1 에 「${2}」 줄이 없다"; return 1; }
  python3 - "$SRC/$1" "$2" "$3" <<'PY'
import sys
p, old, new = sys.argv[1:4]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t.replace(old + "\n", new + "\n", 1))
PY
  gx "$SRC" add -- "$1" && gx "$SRC" commit -qm "고쳐 옮길 줄 — $1" && EPR="$(gx "$SRC" rev-parse HEAD)" || { no "픽스처: $1 의 고친 줄을 커밋하지 못했다"; return 1; }
  gx "$SRC" revert --no-edit HEAD > /dev/null || { no "픽스처: $1 의 고친 커밋을 되돌리지 못했다"; return 1; }
  plant "$SRC" "$SRCO" "$1" "$EPR" "$n" "$n"
}
# 덮어쓴 framing 꼴 파일 — 새로 넣고 옮긴 뒤 다른 내용으로 덮어쓰면 옮긴 줄이 지금 파일에 없다(계획 6 앞에는 지나가던 공시 행이다)
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 덮어쓸 framing 말\n' > "$SRC/docs/x/over-seed.audit.md"
gx "$SRC" add -- docs/x/over-seed.audit.md && gx "$SRC" commit -qm over-seed
over_commit="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 다른 내용으로 덮어쓴 말\n' > "$SRC/docs/x/over-seed.audit.md"
gx "$SRC" add -- docs/x/over-seed.audit.md && gx "$SRC" commit -qm over-seed-overwritten
assert_eq "$(gx "$SRC" cat-file -t "HEAD:docs/x/over-seed.audit.md")" "blob" "픽스처: 지금 HEAD 에 그 경로는 파일이다"
gx "$SRC" merge-base --is-ancestor "$over_commit" refs/remotes/origin/HEAD && no "픽스처: 그 출처 커밋이 기준의 조상이다" || ok "픽스처: 그 출처 커밋은 기준의 조상이 아니다"
plant "$SRC" "$SRCO" docs/x/over-seed.audit.md "$over_commit" 7 7
moved_reason docs/x/over-seed.audit.md "$over_commit" "AC41 덮어쓴 framing 꼴 파일"
cp "$T/src.o" "$SRCO"
# 고쳐 옮긴 뒤 되돌린 출처 — framing 꼴의 새 파일 · 기준에 있던 framing audit · 결과물 · 그 audit
seed_file back-seed.audit.md "처음 framing 말"
edit_plant_revert docs/x/back-seed.audit.md "> 처음 framing 말" "> 고쳐 옮긴 framing 말" && moved_reason docs/x/back-seed.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 framing 꼴 파일"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-seed-interview.audit.md "> 팀 폴더를 하나 두고 역할마다 문서를 둔다." "> 팀 폴더를 고쳐 옮긴 말." && moved_reason docs/iv/t-seed-interview.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 framing audit(기준에 있던 파일)"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-brief-interview.md "  > 팀 폴더를 만들어 달라" "  > 팀 폴더를 고쳐 달라" && moved_reason docs/iv/t-brief-interview.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 결과물"
cp "$T/src.o" "$SRCO"
edit_plant_revert docs/iv/t-brief-interview.audit.md "  > 둘째 말" "  > 고쳐 옮긴 둘째 말" && moved_reason docs/iv/t-brief-interview.audit.md "$EPR" "AC41 고쳐 옮긴 뒤 되돌린 결과물의 audit"
cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "AC41: 되돌린 사본은 rc 0(양성 짝 — 출처 파일은 모두 고치기 전 글자다)"
# 줄 번호 밀림 — 옮긴 줄 위에 줄이 늘어도 같은 글자의 줄 묶음이 지금 파일에 있으면 받는다
seed_file shift-seed.audit.md "밀릴 framing 말"
shift_commit="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 위에 는 줄 하나\n> 위에 는 줄 둘\n> 밀릴 framing 말\n' > "$SRC/docs/x/shift-seed.audit.md"
gx "$SRC" add -- docs/x/shift-seed.audit.md && gx "$SRC" commit -qm shift-seed-grown
assert_eq "$(sed -n 9p "$SRC/docs/x/shift-seed.audit.md")" "> 밀릴 framing 말" "픽스처: 옮긴 줄이 7행에서 9행으로 밀렸다"
plant "$SRC" "$SRCO" docs/x/shift-seed.audit.md "$shift_commit" 7 7
assert_eq "$(srccheck)" "0" "AC41 줄 번호 밀림: 옮긴 줄 위에 줄이 늘어도 rc 0"
cp "$T/src.o" "$SRCO"
# 두 줄 구간 — 줄 묶음은 이어져 있어야 한다(사이에 다른 줄이 끼면 같은 묶음이 아니다)
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 묶음 첫 줄\n> 묶음 둘째 줄\n' > "$SRC/docs/x/pair-seed.audit.md"
gx "$SRC" add -- docs/x/pair-seed.audit.md && gx "$SRC" commit -qm pair-seed && pair_commit="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 묶음 첫 줄\n> 사이에 낀 줄\n> 묶음 둘째 줄\n' > "$SRC/docs/x/pair-seed.audit.md"
gx "$SRC" add -- docs/x/pair-seed.audit.md && gx "$SRC" commit -qm pair-seed-split
plant "$SRC" "$SRCO" docs/x/pair-seed.audit.md "$pair_commit" 7 8
moved_reason docs/x/pair-seed.audit.md "$pair_commit" "AC41 두 줄 구간 사이에 줄이 낌"
gx "$SRC" checkout -q "$pair_commit" -- docs/x/pair-seed.audit.md && gx "$SRC" commit -qm pair-seed-back || no "픽스처: pair-seed 를 옮긴 때의 글자로 되돌리지 못했다"
assert_eq "$(srccheck)" "0" "AC41 출처의 그 줄을 옮긴 때의 글자로 되돌림: rc 0(사유가 말한 첫째 길)"
cp "$T/src.o" "$SRCO"
# 사본을 지우고 같은 인자로 다시 만드는 길 — 진짜 생성기로, framing 구간을 --framing-audit 로 덧붙인 사본(기준에 없다)에서
fn_fix mk none
gx "$FA" add -- docs/fa && gx "$FA" commit -qm mk-fixture || no "픽스처: mk 를 커밋하지 못했다"
mkcheck() { (cd "$FA" && python3 "$S/team_layout.py" check --roadmap "${RD}fa-mk/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(fa_orig mk) $(fa_orig mk --framing-audit docs/fa/ka-other.audit.md) $(fa_create mk)" "0 0 0" "픽스처 mk: original · --framing-audit 로 덧붙임 · create 가 모두 rc 0"
gx "$FA" add -- "${RD}fa-mk" && gx "$FA" commit -qm mk-team || no "픽스처: mk 팀 폴더를 커밋하지 못했다"
# 구간의 출처 경로 · 절 이름만 견준다 — 출처 줄 끝의 framing 표시(없음 · 어느 파일)는 한 번에 만들었는지에 따라 다르다
MKO="$(fa_o mk)"; mk_heads="$(marker_heads "$MKO" | sed 's/ · framing .* -->$/ -->/' | sort)"
assert_eq "$(markers "$MKO") $(mkcheck)" "4 0" "픽스처 mk: 구간 넷이고 고치기 전 검사는 rc 0"
gx "$FA" cat-file -e "refs/remotes/origin/HEAD:${RD}fa-mk/intent/original.md" 2> /dev/null && no "픽스처: mk 의 사본이 기준에 있다" || ok "픽스처: mk 의 사본이 아직 기준에 없다"
mk_commit="$(gx "$FA" log -1 --format=%H -- docs/fa/mk-brief.md)"
sed 's/^  > 팀 폴더를 만들어 달라$/  > 팀 폴더를 고쳐 달라/' "$FA/docs/fa/mk-brief.md" > "$T/mk.brief" && cp "$T/mk.brief" "$FA/docs/fa/mk-brief.md" \
  && gx "$FA" commit -qm mk-edited -- docs/fa/mk-brief.md || no "픽스처: mk 의 옮긴 줄을 고치지 못했다"
MK_SAID="옮긴 줄이 지금 HEAD 의 출처 docs/fa/mk-brief.md 에 같은 글자로 이어져 있지 않고 출처 커밋 ${mk_commit:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다"
assert_eq "$(mkcheck)" "1" "AC41 진짜 생성기의 사본 · 옮긴 줄을 고침: rc 1"
assert_contains "$(cat "$T/chk.txt")" "$MK_SAID" "AC41 진짜 생성기의 사본 · 옮긴 줄을 고침: 사유"
cp "$MKO" "$T/mk.o"
assert_eq "$(fa_orig mk --framing-audit docs/fa/ka-other.audit.md)" "1" "AC41 지우지 않고 다시 만듦: rc 1"
assert_contains "$(cat "$T/out.txt")" "$MK_SAID" "AC41 지우지 않고 다시 만듦: 옛 구간이 남아 같은 사유로 다시 거절된다"
cmp -s "$MKO" "$T/mk.o" && ok "AC41 지우지 않고 다시 만듦: 사본은 바이트 그대로" || no "AC41 지우지 않고 다시 만듦: 사본이 바뀌었다"
rm -- "$MKO"
assert_eq "$(fa_orig mk --framing-audit docs/fa/ka-other.audit.md)" "0" "AC41 지우고 같은 인자로 다시 만듦: original rc 0"
assert_eq "$(marker_heads "$MKO" | sed 's/ · framing .* -->$/ -->/' | sort)" "$mk_heads" "AC41 지우고 같은 인자로 다시 만듦: framing 구간까지 구간 넷이 모두 돌아온다"
assert_eq "$(fa_match mk) $(mkcheck)" "ok 0" "AC41 지우고 같은 인자로 다시 만듦: 구간이 출처와 바이트가 같고 검사는 rc 0(사유가 말한 둘째 길)"
# 옮긴 뒤 출처의 뒤 줄을 지워 옮긴 줄이 끝 줄바꿈 없는 끝 줄이 됐다 — 그 줄의 글자는 그대로라 받는다
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 끝에 남을 말\n> 지울 말\n' > "$SRC/docs/x/tail-seed.audit.md"
gx "$SRC" add -- docs/x/tail-seed.audit.md && gx "$SRC" commit -qm tail-seed && tail_commit="$(gx "$SRC" rev-parse HEAD)"
plant "$SRC" "$SRCO" docs/x/tail-seed.audit.md "$tail_commit" 7 7
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 끝에 남을 말' > "$SRC/docs/x/tail-seed.audit.md"
gx "$SRC" add -- docs/x/tail-seed.audit.md && gx "$SRC" commit -qm tail-seed-cut
assert_eq "$(srccheck)" "0" "AC41 끝 줄바꿈 없는 끝 줄: 옮긴 줄이 출처의 끝 줄(줄바꿈 없음)이 돼도 rc 0"
cp "$T/src.o" "$SRCO"
# 옮긴 구간의 마지막 줄이 빈 줄이다 — 파일 끝 줄바꿈 뒤는 빈 줄이 아니므로, 그 빈 줄을 지우면 같은 묶음이 아니다
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 빈 줄 앞의 말\n\n' > "$SRC/docs/x/blank-seed.audit.md"
gx "$SRC" add -- docs/x/blank-seed.audit.md && gx "$SRC" commit -qm blank-seed && blank_commit="$(gx "$SRC" rev-parse HEAD)"
plant "$SRC" "$SRCO" docs/x/blank-seed.audit.md "$blank_commit" 7 8
assert_eq "$(srccheck)" "0" "AC41 빈 줄로 끝나는 구간: 출처가 그대로면 rc 0(양성 짝)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 빈 줄 앞의 말\n' > "$SRC/docs/x/blank-seed.audit.md"
gx "$SRC" add -- docs/x/blank-seed.audit.md && gx "$SRC" commit -qm blank-seed-cut
moved_reason docs/x/blank-seed.audit.md "$blank_commit" "AC41 빈 줄로 끝나는 구간 · 출처에서 그 빈 줄을 지움"
cp "$T/src.o" "$SRCO"
# 출처는 그대로인데 사본의 줄을 고쳤다 — 출처를 되돌리라 하지 않고 사본이 출처 커밋과 다르다고 말한다
plant "$SRC" "$SRCO" docs/x/shift-seed.audit.md "$shift_commit" 7 7
sed 's/^> 밀릴 framing 말$/> 사본에서 고친 말/' "$SRCO" > "$T/copy.o" && cp "$T/copy.o" "$SRCO"
assert_eq "$(grep -c '^> 사본에서 고친 말$' "$SRCO")" "1" "픽스처: 사본의 옮긴 줄을 고쳤다"
COPY_SAID="(출처 docs/x/shift-seed.audit.md · 사용자 원문 7–7행): 출처의 그 줄들과 바이트가 다르다"
assert_eq "$(srccheck)" "1" "AC41 기준에 없는 출처 커밋 · 사본을 고침: rc 1"
assert_contains "$(cat "$T/chk.txt")" "$COPY_SAID" "AC41 기준에 없는 출처 커밋 · 사본을 고침: 사유"
assert_not_contains "$(cat "$T/chk.txt")" "출처의 그 줄을 옮긴 때의 글자로 되돌린다" "AC41 기준에 없는 출처 커밋 · 사본을 고침: 출처를 되돌리라 하지 않는다"
srccheck --base no-such-ref > /dev/null
assert_contains "$(cat "$T/chk.txt")" "$COPY_SAID" "AC41 기준 모름 · 사본을 고침: 그 구간은 바이트가 다르다고 말한다"
assert_not_contains "$(cat "$T/chk.txt")" "출처 커밋 ${shift_commit:0:12} 가 기준의 조상인지 보지 못했다" "AC41 기준 모름 · 사본을 고침: 그 구간을 검사 불가로 내지 않는다"
cp "$T/src.o" "$SRCO"
# 기준의 이력이 깨져 조상 검사가 실패한다 — 조상이 아니라고 말하지 않고 검사 불가다
gx "$SRC" checkout -q -b broken-base refs/remotes/origin/HEAD && gx "$SRC" commit -q --allow-empty -m broken-1 && broken_oid="$(gx "$SRC" rev-parse HEAD)" \
  && mkdir -p "$SRC/docs/x" && printf -- '---\ntype: note\n---\n\n## 1. 원문\n\n> 보통 문서의 말\n' > "$SRC/docs/x/plain-doc.md" && gx "$SRC" add -- docs/x/plain-doc.md && gx "$SRC" commit -qm broken-2 && gx "$SRC" checkout -q "$br" || no "픽스처: 깨뜨릴 기준을 만들지 못했다"
broken_obj="$SRC/.git/objects/${broken_oid:0:2}/${broken_oid:2}"
mv "$broken_obj" "$T/broken.obj" || no "픽스처: 지울 커밋 객체가 낱개 파일이 아니다"
LC_ALL=C gx "$SRC" merge-base --is-ancestor "$over_commit" broken-base 2> "$T/broken.err"; broken_rc=$?
# 옛 git(2.43)은 이때 오류를 적고도 「조상이 아니다」 의 종료 코드 1 로 끝난다
case "$broken_rc" in 128) broken_said=실패 ;; 1) grep -q '^error:' "$T/broken.err" && broken_said=실패 || broken_said="1 · 오류 글 없음" ;; *) broken_said="$broken_rc" ;; esac
assert_eq "$broken_said" "실패" "픽스처: 그 기준의 조상 검사는 실패한다(128, 옛 git 은 오류 글과 1)"
gx "$SRC" merge-base --is-ancestor "$over_commit" HEAD && ok "픽스처: 그 출처 커밋은 HEAD 의 조상이다" || no "픽스처: 그 출처 커밋이 HEAD 의 조상이 아니다"
assert_eq "$(srccheck --base broken-base)" "0" "AC41 조상 검사 실패: 옮긴 줄이 지금 HEAD 에 있으면 조상인지와 상관없이 rc 0"
plant "$SRC" "$SRCO" docs/x/over-seed.audit.md "$over_commit" 7 7
assert_eq "$(srccheck --base broken-base)" "3" "AC41 조상 검사 실패 · 옮긴 줄이 지금 HEAD 에 없음: rc 3"
assert_contains "$(cat "$T/chk.txt")" "조상 검사(merge-base --is-ancestor)가 실패해 출처 커밋 ${over_commit:0:12} 가 기준 broken-base 의 조상인지 보지 못했다" "AC41 조상 검사 실패 · 옮긴 줄이 지금 HEAD 에 없음: 사유"
assert_not_contains "$(cat "$T/chk.txt")" "의 조상이 아니" "AC41 조상 검사 실패 · 옮긴 줄이 지금 HEAD 에 없음: 조상이 아니라고 말하지 않는다"
# 옛 git 을 본뜬 git — 조상 검사가 실패하면 오류를 적고 종료 코드 1 로 끝난다
mkdir -p "$T/oldgit" && printf '#!/bin/bash\n"%s" "$@"; rc=$?\ncase " $* " in *" --is-ancestor "*) [ "$rc" = 128 ] && { echo "error: Could not read %s" >&2; exit 1; } ;; esac\nexit "$rc"\n' "$(command -v git)" "$broken_oid" > "$T/oldgit/git" && chmod +x "$T/oldgit/git"
PATH="$T/oldgit:$PATH" git -C "$SRC" merge-base --is-ancestor "$over_commit" broken-base 2> /dev/null; assert_eq "$?" "1" "픽스처: 옛 git 을 본뜬 git 은 깨진 이력에 1 로 끝난다"
assert_eq "$(PATH="$T/oldgit:$PATH" srccheck --base broken-base)" "3" "AC41 조상 검사 실패(옛 git): 종료 코드 1 이어도 오류 글이 있으면 rc 3"
assert_contains "$(cat "$T/chk.txt")" "조상 검사(merge-base --is-ancestor)가 실패해 출처 커밋 ${over_commit:0:12} 가 기준 broken-base 의 조상인지 보지 못했다" "AC41 조상 검사 실패(옛 git): 사유"
assert_not_contains "$(cat "$T/chk.txt")" "의 조상이 아니" "AC41 조상 검사 실패(옛 git): 조상이 아니라고 말하지 않는다"
cp "$T/src.o" "$SRCO"
# HEAD 의 조상도 아닌 출처 커밋 — 기준의 같은 줄과 견주되, 조상이 아니라고 말하지 않는다
gx "$SRC" checkout -q -b broken-side "$over_commit" && printf '> 옆 갈래의 줄\n' >> "$SRC/docs/x/over-seed.audit.md" && gx "$SRC" commit -qm broken-side -- docs/x/over-seed.audit.md \
  && bside_commit="$(gx "$SRC" rev-parse HEAD)" && gx "$SRC" checkout -q "$br" || no "픽스처: HEAD 밖의 출처 커밋을 만들지 못했다"
plant "$SRC" "$SRCO" docs/x/over-seed.audit.md "$bside_commit" 8 8
assert_eq "$(srccheck --base broken-base)" "3" "AC41 조상 검사 실패 · HEAD 밖의 출처 커밋: rc 3"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${bside_commit:0:12} 가 기준 · HEAD 의 조상인지 확인하지 못했고 기준 broken-base 에도 그 파일이 없다" "AC41 조상 검사 실패 · HEAD 밖의 출처 커밋: 사유"
assert_not_contains "$(cat "$T/chk.txt")" "의 조상이 아니" "AC41 조상 검사 실패 · HEAD 밖의 출처 커밋: 조상이 아니라고 말하지 않는다"
cp "$T/src.o" "$SRCO"
# 그때 기준의 그 파일이 출처 꼴이 아니어도 어긋났다고 정하지 않는다 — 조상이면 출처 커밋의 판(출처 꼴)으로 판정한다
gx "$SRC" checkout -q broken-side && printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 보통 문서의 말\n' > "$SRC/docs/x/plain-doc.md" && gx "$SRC" add -- docs/x/plain-doc.md \
  && gx "$SRC" commit -qm broken-side-flip && bflip_commit="$(gx "$SRC" rev-parse HEAD)" && gx "$SRC" checkout -q "$br" || no "픽스처: HEAD 밖에서 type 을 뒤집지 못했다"
plant "$SRC" "$SRCO" docs/x/plain-doc.md "$bflip_commit" 7 7
assert_eq "$(srccheck --base broken-base)" "3" "AC41 조상 검사 실패 · 기준의 그 파일은 출처 꼴이 아님: rc 3"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${bflip_commit:0:12} 가 기준 · HEAD 의 조상인지 확인하지 못했고 기준 broken-base 의 출처가 로드맵 source_brief(" "AC41 조상 검사 실패 · 기준의 그 파일은 출처 꼴이 아님: 사유"
mv "$T/broken.obj" "$broken_obj"
cp "$T/src.o" "$SRCO"
# 줄바꿈 변환 — core.autocrlf=true 로 작업 폴더의 글자가 CRLF 여도 판정이 같다(지금 HEAD 의 출처는 git 객체에서 읽는다)
gx "$SRC" config core.autocrlf true && gx "$SRC" rm -r -q --cached . && gx "$SRC" reset -q --hard
assert_eq "$(tr -cd '\r' < "$SRC/docs/x/shift-seed.audit.md" | wc -c | tr -d ' ')" "9" "픽스처: 작업 폴더의 출처 파일이 CRLF 다"
assert_eq "$(gx "$SRC" status --porcelain)" "" "픽스처: 줄바꿈 변환을 켠 뒤에도 작업 트리가 깨끗하다"
plant "$SRC" "$SRCO" docs/x/shift-seed.audit.md "$shift_commit" 7 7
assert_eq "$(srccheck)" "0" "AC41 줄바꿈 변환: 줄 번호가 밀린 출처는 rc 0 그대로"
cp "$T/src.o" "$SRCO"
plant "$SRC" "$SRCO" docs/x/over-seed.audit.md "$over_commit" 7 7
moved_reason docs/x/over-seed.audit.md "$over_commit" "AC41 줄바꿈 변환: 덮어쓴 출처"
cp "$T/src.o" "$SRCO"
gx "$SRC" config --unset core.autocrlf && gx "$SRC" rm -r -q --cached . && gx "$SRC" reset -q --hard
assert_eq "$(srccheck)" "0" "AC41 줄바꿈 변환: 끈 뒤 만든 그대로의 사본은 rc 0"
# 조상이라고 확인되는 출처는 얕은 복제에서도 지금 HEAD 의 파일을 보지 않는다 — 옮긴 뒤 brief 를 고쳐도 판정이 앞과 같다
fresh sh1
assert_eq "$(ttc "$T/sh1" "$T/sh1.md" "${RD}sh1")" "0" "AC41 얕은 복제 픽스처: create --layout team rc 0"
gx "$T/sh1" add -- "${RD}sh1" && gx "$T/sh1" commit -qm sh1-team
git clone -q --no-local --depth 2 "file://$T/sh1" "$T/sh1s"
assert_eq "$(git -C "$T/sh1s" rev-parse --is-shallow-repository)" "true" "픽스처: 조상 확인용 복제가 얕다"
# 얕은 복제에 든 기준의 커밋을 출처로 구간 하나를 더 붙인다(create 가 적은 출처 커밋은 이 얕은 복제에 없다)
SHO="$T/sh1s/${RD}sh1/intent/original.md"
sh_at="$(git -C "$T/sh1s" rev-parse refs/remotes/origin/HEAD)"
sh_line="$(grep -n '^  > 팀 폴더를 만들어 달라$' "$T/sh1s/docs/iv/t-brief-interview.md" | cut -d: -f1)"
plant "$T/sh1s" "$SHO" docs/iv/t-brief-interview.md "$sh_at" "$sh_line" "$sh_line"
gx "$T/sh1s" merge-base --is-ancestor "$sh_at" refs/remotes/origin/HEAD && ok "픽스처: 얕은 복제에서도 그 출처 커밋이 기준의 조상이다" || no "픽스처: 얕은 복제에서 그 출처 커밋이 기준의 조상이라고 확인되지 않는다"
python3 - "$T/sh1s/docs/iv/t-brief-interview.md" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t.replace("  > 팀 폴더를 만들어 달라\n", "  > 팀 폴더를 뒤에 고쳤다\n", 1))
PY
gx "$T/sh1s" add -- docs/iv/t-brief-interview.md && gx "$T/sh1s" commit -qm sh1-brief-edit || no "픽스처: 얕은 복제에서 brief 를 고쳐 커밋하지 못했다"
assert_eq "$( (cd "$T/sh1s" && python3 "$S/team_layout.py" check --roadmap "${RD}sh1/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "0" "AC41 얕은 복제 · 조상인 출처: 옮긴 뒤 brief 를 고쳐도 rc 0"
# 조상이라고 확인되지 않는 얕은 복제 — 복제 뒤에 만든 커밋에서 옮기고 brief 를 다시 고치면 지금 HEAD 에 파일은 있어도 그 줄이 없다
sh_local="$(gx "$T/sh1s" rev-parse HEAD)"
plant "$T/sh1s" "$SHO" docs/iv/t-brief-interview.md "$sh_local" "$sh_line" "$sh_line"
python3 - "$T/sh1s/docs/iv/t-brief-interview.md" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8", newline="").read()
open(p, "w", encoding="utf-8", newline="").write(t.replace("  > 팀 폴더를 뒤에 고쳤다\n", "  > 팀 폴더를 또 고쳤다\n", 1))
PY
gx "$T/sh1s" add -- docs/iv/t-brief-interview.md && gx "$T/sh1s" commit -qm sh1-brief-edit-again || no "픽스처: 얕은 복제에서 brief 를 다시 고쳐 커밋하지 못했다"
gx "$T/sh1s" merge-base --is-ancestor "$sh_local" refs/remotes/origin/HEAD && no "픽스처: 그 출처 커밋이 기준의 조상이다" || ok "픽스처: 복제 뒤에 만든 출처 커밋은 기준의 조상이 아니다"
assert_eq "$( (cd "$T/sh1s" && python3 "$S/team_layout.py" check --roadmap "${RD}sh1/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "3" "AC41 얕은 복제 · 조상이 확인되지 않는 출처: rc 3"
assert_contains "$(cat "$T/chk.txt")" "얕은 복제라 기준 refs/remotes/origin/HEAD 의 이력을 읽을 수 없어 출처 커밋 ${sh_local:0:12} 가 기준의 조상인지 보지 못했다" "AC41 얕은 복제 · 조상이 확인되지 않는 출처: 사유"
sed 's/^  > 팀 폴더를 뒤에 고쳤다$/  > 얕은 복제의 사본에서 고쳤다/' "$SHO" > "$T/sho.edit" && cp "$T/sho.edit" "$SHO"
assert_eq "$(grep -c '^  > 얕은 복제의 사본에서 고쳤다$' "$SHO")" "1" "픽스처: 얕은 복제의 사본을 고쳤다"
assert_eq "$( (cd "$T/sh1s" && python3 "$S/team_layout.py" check --roadmap "${RD}sh1/roadmap.md") > "$T/chk.txt" 2>&1; echo $?)" "1" "AC41 얕은 복제 · 조상이 확인되지 않는 출처 · 사본을 고침: rc 1"
assert_contains "$(cat "$T/chk.txt")" "출처의 그 줄들과 바이트가 다르다" "AC41 얕은 복제 · 조상이 확인되지 않는 출처 · 사본을 고침: 사유"
# 지금 HEAD 의 트리에는 있는데 블롭을 읽지 못하는 출처 — 「없다」 가 아니라 검사 불가다
seed_file miss-seed.audit.md "블롭을 잃을 말"
miss_commit="$(gx "$SRC" rev-parse HEAD)"
printf '> 뒤에 더한 줄\n' >> "$SRC/docs/x/miss-seed.audit.md"
gx "$SRC" add -- docs/x/miss-seed.audit.md && gx "$SRC" commit -qm miss-seed-grown
plant "$SRC" "$SRCO" docs/x/miss-seed.audit.md "$miss_commit" 7 7
miss_oid="$(gx "$SRC" rev-parse HEAD:docs/x/miss-seed.audit.md)"
miss_obj="$SRC/.git/objects/${miss_oid:0:2}/${miss_oid:2}"
mv "$miss_obj" "$T/miss.obj" || no "픽스처: 지울 블롭 객체가 낱개 파일이 아니다"
gx "$SRC" rev-parse -q --verify HEAD:docs/x/miss-seed.audit.md > /dev/null && ok "픽스처: 지금 HEAD 의 트리에 그 경로가 있다" || no "픽스처: 지금 HEAD 의 트리에 그 경로가 없다"
gx "$SRC" cat-file blob HEAD:docs/x/miss-seed.audit.md > /dev/null 2>&1 && no "픽스처: 지운 블롭이 읽힌다" || ok "픽스처: 지금 HEAD 의 그 블롭은 읽히지 않는다"
assert_eq "$(srccheck)" "3" "AC41 읽지 못한 지금 출처: rc 3"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/x/miss-seed.audit.md · 사용자 원문 7–7행): 지금 HEAD 에서 그 파일을 읽지 못했다" "AC41 읽지 못한 지금 출처: 사유"
assert_not_contains "$(cat "$T/chk.txt")" "지금 HEAD 에 없고" "AC41 읽지 못한 지금 출처: 없다고 말하지 않는다"
mv "$T/miss.obj" "$miss_obj"
cp "$T/src.o" "$SRCO"
# 지금 HEAD 의 출처 파일도 출처 꼴이어야 한다 — 보통 문서의 머리 type 만 뒤집어 옮긴 뒤 되돌리면 옮긴 줄은 그대로다
printf -- '---\ntype: note\n---\n\n## 1. 원문\n\n> 보통 문서의 말\n' > "$SRC/docs/x/note-doc.md"
gx "$SRC" add -- docs/x/note-doc.md && gx "$SRC" commit -qm note-doc || no "픽스처: 보통 문서를 커밋하지 못했다"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 보통 문서의 말\n' > "$SRC/docs/x/note-doc.md"
gx "$SRC" add -- docs/x/note-doc.md && gx "$SRC" commit -qm note-doc-flip || no "픽스처: type 을 뒤집어 커밋하지 못했다"
flip_commit="$(gx "$SRC" rev-parse HEAD)"
plant "$SRC" "$SRCO" docs/x/note-doc.md "$flip_commit" 7 7
gx "$SRC" revert --no-edit HEAD > /dev/null || no "픽스처: type 뒤집기를 되돌리지 못했다"
assert_eq "$(sed -n 2p "$SRC/docs/x/note-doc.md")" "type: note" "픽스처: 지금 HEAD 의 문서는 보통 문서다"
assert_eq "$(srccheck)" "1" "AC41 type 만 뒤집었다 되돌린 문서: rc 1"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/x/note-doc.md · 사용자 원문 7–7행): 지금 HEAD 의 출처가 로드맵 source_brief(docs/iv/t-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "AC41 type 만 뒤집었다 되돌린 문서: 사유"
assert_eq "$(srccheck --base no-such-ref)" "3" "AC41 type 뒤집기 · 기준 모름: rc 3"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/x/note-doc.md · 사용자 원문 7–7행): 기준(no-such-ref)을 몰라 출처 커밋 ${flip_commit:0:12} 가 기준의 조상인지 보지 못했다" "AC41 type 뒤집기 · 기준 모름: 그 구간은 검사 불가"
cp "$T/src.o" "$SRCO"
# 조상이 아닌 커밋에서 옮긴 뒤 brief 를 브랜치에서 지운다
brief_before="$(gx "$SRC" rev-parse HEAD)"
edit_plant_revert docs/iv/t-brief-interview.md "  > 팀 폴더를 만들어 달라" "  > 팀 폴더를 지우기 전에 고쳤다"
gx "$SRC" rm -q -- docs/iv/t-brief-interview.md && gx "$SRC" commit -qm brief-removed || no "픽스처: brief 를 지워 커밋하지 못했다"
assert_eq "$(srccheck)" "1" "AC41 조상이 아닌 커밋에서 옮긴 뒤 brief 를 지움: rc 1"
gx "$SRC" cat-file -e refs/remotes/origin/HEAD:docs/iv/t-brief-interview.md 2>/dev/null && ok "픽스처: 지운 brief 는 기준에 있던 파일이다" || no "픽스처: 지운 brief 가 기준에 없다"
assert_contains "$(cat "$T/chk.txt")" "출처 docs/iv/t-brief-interview.md 가 지금 HEAD 에 없고 출처 커밋 ${EPR:0:12} 가 기준 refs/remotes/origin/HEAD 의 조상이 아니다 — 기준 이력 밖의 출처는 지금 HEAD 에도 있어야 받는다. 그 파일을 되살리거나 기본 브랜치에 먼저 머지 커밋으로 머지한다" "AC41 기준에 있던 brief 를 고쳐 옮긴 뒤 지움: 사유가 확인한 것만 말한다"
gx "$SRC" checkout -q "$brief_before" -- docs/iv/t-brief-interview.md && gx "$SRC" commit -qm brief-back || no "픽스처: 지운 brief 를 되살리지 못했다"
cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "AC41 brief 를 되살린 뒤의 사본은 rc 0(양성 짝)"
# 양성 짝 — 넣었다 지운 브랜치가 머지 커밋으로 기준에 들어간 뒤에는 그 기록의 커밋이 기준 이력에 있어 지나간다(이력 줄이기가 그 커밋을 가리면 안 된다)
gx "$SRC" checkout -q -b merged-side refs/remotes/origin/HEAD
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 머지된 브랜치의 framing 말\n' > "$SRC/docs/x/merged-seed.audit.md"
gx "$SRC" add -- docs/x/merged-seed.audit.md && gx "$SRC" commit -qm merged-seed
merged_add="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" rm -q -- docs/x/merged-seed.audit.md && gx "$SRC" commit -qm merged-seed-removed
gx "$SRC" checkout -q --detach refs/remotes/origin/HEAD
gx "$SRC" merge -q --no-ff --no-edit merged-side
gx "$SRC" push -q origin HEAD:main
gx "$SRC" checkout -q "$br"
gx "$SRC" merge -q --no-edit refs/remotes/origin/main
gx "$SRC" branch -q -D merged-side
assert_eq "$(gx "$SRC" rev-list --parents -n 1 refs/remotes/origin/HEAD | wc -w | tr -d ' ')" "3" "픽스처: 기준의 끝이 머지 커밋이다"
gx "$SRC" merge-base --is-ancestor "$merged_add" refs/remotes/origin/HEAD && ok "픽스처: 넣은 커밋이 기준 이력에 있다" || no "픽스처: 넣은 커밋이 기준 이력에 없다"
[ ! -e "$SRC/docs/x/merged-seed.audit.md" ] && ok "픽스처: 그 기록이 HEAD 에 없다" || no "픽스처: 그 기록이 HEAD 에 남았다"
plant "$SRC" "$SRCO" docs/x/merged-seed.audit.md "$merged_add" 7 7
assert_eq "$(srccheck)" "0" "AC1 넣었다 지운 기록 · 머지 커밋으로 기준에 들어간 뒤: rc 0(양성 짝)"
cp "$T/src.o" "$SRCO"
# b20 새 폴더 · 새 이름 꼴 결과물 — 글자 대조로 받는다
fresh nf
NF="$T/nf"
mkdir -p "$NF/docs/superpowers/intent"
cp "$NF/docs/iv/t-brief-interview.md" "$NF/docs/superpowers/intent/n-context.md"
cp "$NF/docs/iv/t-brief-interview.audit.md" "$NF/docs/superpowers/intent/n-context.audit.md"
gx "$NF" add -- docs/superpowers/intent && gx "$NF" commit -qm nf-brief && gx "$NF" push -q origin main
assert_eq "$(ttc "$NF" "$T/nf.md" "${RD}nf" --brief docs/superpowers/intent/n-context.md --audit docs/superpowers/intent/n-context.audit.md)" "0" "픽스처: 새 폴더 · 새 이름 꼴 결과물로 create --layout team rc 0"
gx "$NF" add -- "${RD}nf" && gx "$NF" commit -qm nf-team
nfcheck() { (cd "$NF" && python3 "$S/team_layout.py" check --roadmap "${RD}nf/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(nfcheck)" "0" "AC5 새 폴더 · 새 이름 꼴 결과물: 나무 검사 rc 0"
# 옛 기록 읽기 — framing audit 의 머리 type 은 새 글자 · 옛 글자 둘 다 출처로 받고, framing 이 아닌 종류(context-audit)는 받지 않는다
for k in intent-seed-audit interview-seed-audit context-audit; do
  printf -- '---\ntype: %s\n---\n\n## 1. 원문\n\n> %s framing 말\n' "$k" "$k" > "$SRC/docs/x/kind-${k}.audit.md"
  gx "$SRC" add -- docs/x && gx "$SRC" commit -qm "kind-${k}"
  plant "$SRC" "$SRCO" "docs/x/kind-${k}.audit.md" "$(gx "$SRC" rev-parse HEAD)" 7 7
  case "$k" in context-audit) want=1 ;; *) want=0 ;; esac
  assert_eq "$(srccheck)" "$want" "옛 기록 읽기(framing 종류): 머리 type 이 ${k} 인 파일의 줄은 rc ${want}"
  cp "$T/src.o" "$SRCO"
done
# source_brief 를 다른 brief 로 바꾼다 — 기준에 사본이 있으면 옛 brief 의 구간이 어긋남으로 남는다(사본은 덧붙이기만 받는다)
RM="$SRC/${RD}src/roadmap.md"; cp "$RM" "$T/src.rm"
sed "s|^source_brief: .*|source_brief: docs/iv/u-brief-interview.md|" "$T/src.rm" > "$RM"
assert_eq "$(grep -c '^source_brief: docs/iv/u-brief-interview\.md$' "$RM")" "1" "픽스처: source_brief 를 다른 brief 로 바꿨다"
plant "$SRC" "$SRCO" docs/iv/u-brief-interview.md "$(gx "$SRC" rev-parse HEAD)" "$UL" "$UL"
assert_eq "$(srccheck)" "1" "바꾼 source_brief · 기준에 사본 있음: rc 1"
assert_contains "$(cat "$T/chk.txt")" "(출처 docs/iv/t-brief-interview.md · 사용자 원문 " "바꾼 source_brief · 기준에 사본 있음: 옛 brief 의 구간을 짚는다"
assert_contains "$(cat "$T/chk.txt")" "출처가 로드맵 source_brief(docs/iv/u-brief-interview.md) · 그 audit · framing audit 가운데 하나가 아니다" "바꾼 source_brief · 기준에 사본 있음: 사유를 낸다"
cp "$T/src.rm" "$RM"; cp "$T/src.o" "$SRCO"
assert_eq "$(srccheck)" "0" "바꾼 source_brief · 기준에 사본 있음: 되돌린 로드맵은 rc 0(양성 짝)"
# 남는 것 — 기준에 그 팀 폴더가 없는 브랜치에서는 source_brief 를 바꾸고 사본을 그 brief 로 다시 만들어도 지나간다(형식 정본이 공시하는 경계)
fresh nb
NB="$T/nb"
assert_eq "$(ttc "$NB" "$T/nb.md" "${RD}nb")" "0" "기준에 없는 팀 폴더 픽스처: create --layout team rc 0"
gx "$NB" add -- "${RD}nb" && gx "$NB" commit -qm nb-team
gx "$NB" cat-file -e "refs/remotes/origin/HEAD:${RD}nb/roadmap.md" 2>/dev/null && no "픽스처: 그 팀 폴더가 기준에 있다" || ok "픽스처: 그 팀 폴더는 기준에 없다(push 하지 않았다)"
nbcheck() { (cd "$NB" && python3 "$S/team_layout.py" check --roadmap "${RD}nb/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(nbcheck)" "0" "기준에 없는 팀 폴더: 만든 그대로는 rc 0"
sed "s|^source_brief: .*|source_brief: docs/iv/u-brief-interview.md|" "$NB/${RD}nb/roadmap.md" > "$T/nb.rm" && cp "$T/nb.rm" "$NB/${RD}nb/roadmap.md"
assert_eq "$(nbcheck)" "1" "기준에 없는 팀 폴더 · 바꾼 source_brief: 사본을 그대로 두면 rc 1"
rm "$NB/${RD}nb/intent/original.md"
assert_eq "$( (cd "$NB" && python3 "$RW" original --brief docs/iv/u-brief-interview.md --out "${RD}nb") > "$T/out.txt" 2>&1; echo $?)" "0" "기준에 없는 팀 폴더 · 바꾼 source_brief: 사본을 그 brief 로 다시 만든다(rc 0)"
assert_grep "$(marker_heads "$NB/${RD}nb/intent/original.md" | head -n 1)" '^<!-- 출처: docs/iv/u-brief-interview\.md · 사용자 원문' "픽스처: 다시 만든 사본의 첫 구간이 다른 brief 에서 왔다"
gx "$NB" add -A && gx "$NB" commit -qm nb-swapped
assert_eq "$(nbcheck)" "0" "남는 것(기준에 없는 팀 폴더): source_brief 와 사본을 함께 바꾼 브랜치는 rc 0"
# 기준에 사본이 있는 로드맵 — 사본을 다른 brief 로 다시 만들면 덧붙이기 검사가 거절한다. 기본 기준을 모르면 그 검사를 건너뛰어 지나간다(형식 정본이 공시하는 경계)
fresh ub
UB="$T/ub"
assert_eq "$(ttc "$UB" "$T/ub.md" "${RD}ub")" "0" "기준을 모르는 픽스처: create --layout team rc 0"
gx "$UB" add -- "${RD}ub" && gx "$UB" commit -qm ub-team && gx "$UB" push -q origin main
gx "$UB" cat-file -e "refs/remotes/origin/HEAD:${RD}ub/intent/original.md" 2>/dev/null && ok "픽스처: 기준에 그 사본이 있다" || no "픽스처: 기준에 그 사본이 없다"
ubcheck() { (cd "$UB" && python3 "$S/team_layout.py" check --roadmap "${RD}ub/roadmap.md" "$@") > "$T/chk.txt" 2>&1; echo $?; }
uboriginal() { (cd "$UB" && python3 "$RW" original --brief docs/iv/u-brief-interview.md --out "${RD}ub" "$@") > "$T/out.txt" 2>&1; echo $?; }
sed "s|^source_brief: .*|source_brief: docs/iv/u-brief-interview.md|" "$UB/${RD}ub/roadmap.md" > "$T/ub.rm" && cp "$T/ub.rm" "$UB/${RD}ub/roadmap.md"
rm "$UB/${RD}ub/intent/original.md"
assert_eq "$(uboriginal)" "1" "바꾼 source_brief · 기준에 사본 있음 · 사본 다시 만들기: rc 1"
assert_contains "$(cat "$T/out.txt")" "기준 refs/remotes/origin/HEAD 의 사본에서 앞 줄을 바꾸거나 지웠다 — 원자료 사본은 덧붙이기만 받는다" "바꾼 source_brief · 기준에 사본 있음 · 사본 다시 만들기: 덧붙이기 검사가 거절한다"
gx "$UB" remote set-head origin -d
gx "$UB" rev-parse -q --verify refs/remotes/origin/HEAD > /dev/null && no "픽스처: origin/HEAD 가 남았다" || ok "픽스처: origin/HEAD 가 없다(기본 기준을 모른다)"
assert_eq "$(uboriginal)" "1" "기본 기준을 모름 · original: 검사 불가면 쓰지 않고 멈춘다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "기본 브랜치(refs/remotes/origin/HEAD)를 몰라 덧붙이기 검사를 하지 못했다" "기본 기준을 모름 · original: 사유"
assert_contains "$(cat "$T/out.txt")" "git remote set-head origin -a" "기본 기준을 모름 · original: 풀 길 둘을 말한다"
[ ! -e "$UB/${RD}ub/intent/original.md" ] && ok "기본 기준을 모름 · original: 사본을 쓰지 않았다" || no "기본 기준을 모름 · original: 사본이 생겼다"
assert_eq "$(uboriginal --base refs/remotes/origin/main)" "1" "준 기준 · 바꾼 source_brief: 덧붙이기 검사가 거절한다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "기준 refs/remotes/origin/main 의 사본에서 앞 줄을 바꾸거나 지웠다" "준 기준: 그 기준으로 덧붙이기 검사가 돈다"
gx "$UB" checkout -q -- "${RD}ub"   # 바꾼 로드맵 · 지운 사본을 되돌린다
ubsame() { (cd "$UB" && python3 "$RW" original --brief docs/iv/t-brief-interview.md --out "${RD}ub" "$@") > "$T/out.txt" 2>&1; echo $?; }   # 사본이 이미 출처와 같은 쓰지 않는 갈래
assert_eq "$(ubsame)" "1" "기본 기준을 모름 · original(사본이 이미 같음): 쓰지 않는 갈래도 멈춘다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "검사 불가 — " "기본 기준을 모름 · original(사본이 이미 같음): 검사 불가라는 사유"
assert_contains "$(cat "$T/out.txt")" "하지 못했다" "기본 기준을 모름 · original(사본이 이미 같음): 하지 못했다는 사유"
assert_eq "$(ubsame --base refs/remotes/origin/main)" "0" "준 기준 · original(사본이 이미 같음): rc 0"
assert_contains "$(cat "$T/out.txt")" "이미 출처와 같다" "준 기준 · original(사본이 이미 같음): 쓰지 않았다는 말"
assert_contains "$(cat "$T/out.txt")" "알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다" "준 기준 · original(사본이 이미 같음): 사람이 준 기준 알림"
assert_eq "$(ubcheck)" "3" "기본 기준을 모름: 나무 검사는 rc 3"
assert_not_contains "$(cat "$T/chk.txt")" "건너뛰었다" "기본 기준을 모름: 「건너뛰었다」 알림이 없다"
assert_eq "$(ubcheck --base refs/remotes/origin/main)" "0" "준 기준: rc 0"
assert_contains "$(cat "$T/chk.txt")" "알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다" "준 기준 · 기본 브랜치를 모름: 사람이 준 기준 알림"
assert_eq "$(srccheck --base refs/remotes/origin/HEAD)" "0" "준 기준이 기본 브랜치와 같다: rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "사람이 준 것이다" "준 기준이 기본 브랜치와 같다: 알림이 없다(Review Focus 2)"
# 생성기 명령의 --base
cp "$T/ub.md" "$T/ub2.md"
assert_eq "$(ttc "$UB" "$T/ub2.md" "${RD}ub2")" "1" "--base 없이 · 기본 기준을 모름: create --layout team 은 쓰지 않고 멈춘다(rc 1)"
assert_contains "$(cat "$T/out.txt")" "검사 불가 — " "--base 없이 · create: 검사 불가라는 사유"
assert_contains "$(cat "$T/out.txt")" "를 몰라 덧붙이기 검사를 하지 못했다" "--base 없이 · create: 기준을 모른다는 사유"
cp "$T/ub.md" "$T/ub2.md"
assert_eq "$(ttc "$UB" "$T/ub2.md" "${RD}ub2" --base refs/remotes/origin/main)" "0" "--base 를 주고 create --layout team: rc 0"
assert_contains "$(cat "$T/out.txt")" "알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다" "--base 를 주고 create: 사람이 준 기준 알림"
ubjob() { atbranch "$UB" fix/ub ubjob_raw "$@"; }
ubjob_raw() { (cd "$UB" && python3 "$RW" job new --roadmap "${RD}ub/roadmap.md" --name ub-job --branch fix/ub --paths a.py --goal "기준 과제" "$@" < "$T/said2.txt") > "$T/out.txt" 2>&1; echo $?; }
assert_eq "$(ubjob --base refs/remotes/origin/main)" "0" "--base 를 주고 job new: rc 0(인자를 받는다)"
assert_contains "$(cat "$T/out.txt")" "알림: 기준 refs/remotes/origin/main 는 사람이 준 것이다" "--base 를 주고 job new: 사람이 준 기준 알림"
ubupdate() { (cd "$UB" && python3 "$RW" update --roadmap "${RD}ub/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md \
     --plan-table "$T/ub3.md" --date 2026-11-15 --change "기준 재분해" --approval "다시 나눈다" "$@") > "$T/out.txt" 2>&1; echo $?; }
(cd "$UB" && python3 "$RW" extract --roadmap "${RD}ub/roadmap.md") > "$T/ub3x.md"
cell "$T/ub3x.md" "$T/ub3.md" E1 "의도" "기준 재분해 의도"
# update 는 기본 브랜치를 모르면 머지 여부를 계산하는 앞 단계에서 먼저 멈춘다 — 여기서는 --base 를 받는 것만 본다
ubupdate --base refs/remotes/origin/main > /dev/null
assert_not_contains "$(cat "$T/out.txt")" "unrecognized arguments" "--base 를 주고 update: 모르는 인자가 아니다"
ubbad_job() { (cd "$UB" && python3 "$RW" job new --roadmap "${RD}ub/roadmap.md" --name ub-bad --branch fix/b --paths a.py --goal g "$1" < "$T/said2.txt"); }
ubbad() {  # ubbad <명령> <--base 꼴> — 쓰지 않고 rc 2 와 사유를 낸다
  case "$1" in
    create) (cd "$UB" && python3 "$RW" create --layout team --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md --plan-table "$T/ub2.md" --out "${RD}ub4" --title t --date 2026-11-14 --approval a "$2") ;;
    update) (cd "$UB" && python3 "$RW" update --roadmap "${RD}ub/roadmap.md" --brief docs/iv/t-brief-interview.md --audit docs/iv/t-brief-interview.audit.md --plan-table "$T/ub3.md" --date 2026-11-15 --change c --approval a "$2") ;;
    original) (cd "$UB" && python3 "$RW" original --brief docs/iv/t-brief-interview.md --out "${RD}ub" "$2") ;;
    job) atbranch "$UB" fix/b ubbad_job "$2" ;;
  esac > "$T/out.txt" 2>&1; echo $?
}
for cmd in create update original job; do
  assert_eq "$(ubbad $cmd --base=)" "2" "--base 가 비었다 · $cmd: rc 2"
  assert_contains "$(cat "$T/out.txt")" "--base 는 ref 이름이다" "--base 가 비었다 · $cmd: 사유"
  assert_eq "$(ubbad $cmd --base=-x)" "2" "--base 가 - 로 시작한다 · $cmd: rc 2"
  assert_contains "$(cat "$T/out.txt")" "--base 는 ref 이름이다" "--base 가 - 로 시작한다 · $cmd: 사유"
done

# 기본 기준을 아는 레포에서 기본 브랜치가 아닌 커밋을 기준으로 주면 알림이 나온다 — check 와 update 가 그 기준을 검사까지 넘긴다
gx "$UB" remote set-head origin main
assert_eq "$(ubcheck --base refs/remotes/origin/main~1)" "0" "기본 기준을 아는 레포 · 다른 커밋을 준 기준: rc 0"
assert_contains "$(cat "$T/chk.txt")" "알림: 기준 refs/remotes/origin/main~1 는 사람이 준 것이다" "기본 기준을 아는 레포 · 다른 커밋을 준 기준: 알림이 나온다"
assert_eq "$(ubcheck --base refs/remotes/origin/main)" "0" "기본 기준을 아는 레포 · 같은 커밋을 다른 이름으로 준 기준: rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "사람이 준 것이다" "기본 기준을 아는 레포 · 같은 커밋을 준 기준: 알림이 없다"
assert_eq "$(ubupdate --base refs/remotes/origin/main~1)" "4" "기본 기준을 아는 레포 · update --base: 손으로 고칠 것이 있어 rc 4"
assert_contains "$(cat "$T/out.txt")" "알림: 기준 refs/remotes/origin/main~1 는 사람이 준 것이다" "기본 기준을 아는 레포 · update --base: 검사까지 넘어가 알림이 나온다"

# b2: 기준에 그 경로가 있는데 파일이 아니어서 읽지 못한다 — 검사 불가(조용히 지나가지 않는다)
fresh bb
BB="$T/bb"
assert_eq "$(ttc "$BB" "$T/bb.md" "${RD}bb")" "0" "b2 픽스처: create --layout team rc 0"
gx "$BB" add -- "${RD}bb" && gx "$BB" commit -qm bb-team && gx "$BB" push -q origin main
bb_c1="$(gx "$BB" rev-parse HEAD)"
gx "$BB" rm -q -- "${RD}bb/intent/original.md"
mkdir -p "$BB/${RD}bb/intent/original.md" && printf 'x\n' > "$BB/${RD}bb/intent/original.md/inner.md"
gx "$BB" add -- "${RD}bb/intent" && gx "$BB" commit -qm bb-dir && gx "$BB" push -q origin main
gx "$BB" checkout -q -b bb-work "$bb_c1"
[ -f "$BB/${RD}bb/intent/original.md" ] && ok "b2 픽스처: 작업 트리의 사본은 파일이다" || no "b2 픽스처: 작업 트리의 사본이 파일이 아니다"
bbcheck() { (cd "$BB" && python3 "$S/team_layout.py" check --roadmap "${RD}bb/roadmap.md" "$@") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(bbcheck)" "3" "b2 기준 판을 읽지 못함: rc 3"
assert_contains "$(cat "$T/chk.txt")" "기준 refs/remotes/origin/HEAD 의 사본을 읽지 못했다" "b2: 사유"

# ── 기준 · HEAD 의 조상이 아닌 출처 커밋 (보안 지적 AC2) ──────────────────────────────
# 커밋이 읽혀도 기준 · 지금 HEAD 어느 쪽의 조상도 아니면 기준의 같은 파일 · 같은 줄과 견준다(출처 커밋을 읽지 못한 때와 같다).
TB=docs/iv/t-brief-interview.md
# 다른 ref 의 위조 — side 브랜치에서 source_brief 의 §6 한 줄을 바꿔 커밋한다. 브랜치는 남긴다(커밋이 읽힌다)
gx "$SRC" checkout -qb side
sed 's/^  > 팀 폴더를 만들어 달라$/  > 다른 ref 에 심은 말/' "$SRC/$TB" > "$T/side.md" && cp "$T/side.md" "$SRC/$TB"
gx "$SRC" commit -qm side -- "$TB"
side_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" checkout -q main
KL="$(grep -n '^  > 다른 ref 에 심은 말$' "$T/side.md" | cut -d: -f1)"
[ -n "$KL" ] && ok "픽스처: side 의 source_brief 에 바꾼 줄이 있다(${KL}행)" || no "픽스처: side 의 source_brief 에 바꾼 줄이 없다"
gx "$SRC" cat-file -e "${side_commit}^{commit}" 2>/dev/null && ok "픽스처: side 커밋은 읽힌다" || no "픽스처: side 커밋이 없다"
plant "$SRC" "$SRCO" "$TB" "$side_commit" "$KL" "$KL"
assert_eq "$(python3 "$T/sections_match.py" "$SRCO" "$T/src")" "ok" "AC2 다른 ref 의 위조: 구간이 출처 커밋의 그 줄과 바이트가 같다(옛 검사라면 지나갈 사본)"
assert_eq "$(srccheck)" "3" "AC2 다른 ref 의 위조: rc 3"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${side_commit:0:12} 가 기준 · HEAD 의 조상이 아니고 기준 refs/remotes/origin/HEAD 의 같은 줄과도 다르다" "AC2 다른 ref 의 위조: 기준과 견줘 다르다고 적는다"
assert_contains "$(cat "$T/chk.txt")" "--base <그 커밋>" "AC4 이력에도 없음: 푸는 길"
# I1 — git log 출력에 낱말이 섞여도(log.showSignature 꼴) 그 낱말을 커밋으로 읽지 않는다. 낱말 이름의 태그가 기준 이력 밖 커밋(위조)을 가리킨다
gx "$SRC" tag signature "$side_commit"
mkdir -p "$T/fg3" "$T/fg4"
printf '#!/bin/sh\nL= N=\nfor a in "$@"; do [ "$a" = log ] && L=1; [ "$a" = --no-show-signature ] && N=1; done\n[ -n "$L" ] && [ -n "$N" ] && echo seen >> "%s/seen"\n[ -n "$L" ] && [ -z "$N" ] && echo signature\nexec "%s" "$@"\n' "$T/fg3" "$REALGIT" > "$T/fg3/git"
printf '#!/bin/sh\nfor a in "$@"; do [ "$a" = log ] && echo signature; done\nexec "%s" "$@"\n' "$REALGIT" > "$T/fg4/git"
chmod +x "$T/fg3/git" "$T/fg4/git"
srccheckp() { (cd "$T/src" && PATH="$1:$PATH" python3 "$S/team_layout.py" check --roadmap "${RD}src/roadmap.md") > "$T/chk.txt" 2>&1; echo $?; }
assert_eq "$(gx "$SRC" rev-parse --verify -q "signature^{commit}")" "$side_commit" "픽스처: 낱말 signature 는 기준 이력 밖 위조 커밋을 가리킨다"
assert_eq "$(srccheckp "$T/fg3")" "3" "I1 서명 줄이 섞인 log 출력(--no-show-signature 없이 부르면): 위조는 rc 3 그대로"
assert_not_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "I1 서명 줄 · 플래그: 이력 밖 커밋을 이력의 판으로 받지 않는다"
[ -s "$T/fg3/seen" ] && ok "I1 서명 줄 · 플래그: 이력 대조의 git log 에 --no-show-signature 가 붙는다" || no "I1: 이력 대조의 git log 에 --no-show-signature 가 없다"
assert_eq "$(srccheckp "$T/fg4")" "3" "I1 log 출력에 커밋 번호 아닌 줄이 항상 섞임: 위조는 rc 3 그대로"
assert_not_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "I1 번호 아닌 줄: 이력 밖 커밋을 이력의 판으로 받지 않는다"
mkdir -p "$T/fg5"
printf '#!/bin/sh\nfor a in "$@"; do [ "$a" = log ] && echo "%s"; done\nexec "%s" "$@"\n' "$side_commit" "$REALGIT" > "$T/fg5/git"
chmod +x "$T/fg5/git"
assert_eq "$(srccheckp "$T/fg5")" "3" "I1 log 출력에 기준 이력 밖 커밋의 전체 번호가 섞임: 조상 검사가 막아 rc 3"
assert_not_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "I1 이력 밖 커밋 번호: 이력의 판으로 받지 않는다"
gx "$SRC" tag -d signature > /dev/null
cp "$T/src.o" "$SRCO"
# 다른 ref · 같은 바이트 — side2 에서 §6 밖의 줄만 바꾼다. 바뀌지 않은 §6 줄은 기준과 같아 지나간다
gx "$SRC" checkout -qb side2
sed 's/^- Goal: 팀 폴더를 세운다\.$/- Goal: 다른 ref 의 목표./' "$SRC/$TB" > "$T/side2.md" && cp "$T/side2.md" "$SRC/$TB"
assert_eq "$(diff "$T/src/$TB" <(gx "$SRC" show "main:$TB") | grep -c '^<')" "1" "픽스처: side2 는 §6 밖의 한 줄만 바꿨다"
gx "$SRC" commit -qm side2 -- "$TB"
side2_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" checkout -q main
plant "$SRC" "$SRCO" "$TB" "$side2_commit" "$TL" "$TL"
assert_eq "$(srccheck)" "0" "AC2 다른 ref · 같은 바이트: rc 0"
assert_contains "$(cat "$T/chk.txt")" "출처 커밋 ${side2_commit:0:12} 가 기준 · HEAD 의 조상이 아니어서 기준 refs/remotes/origin/HEAD 의 같은 줄과 견줬다 — 같다" "AC2 다른 ref · 같은 바이트: 기준과 견줘 같다는 알림"
cp "$T/src.o" "$SRCO"
# HEAD 의 조상 — 지금 브랜치에서 push 하지 않은 커밋으로 §6 한 줄을 바꾼다. 출처 커밋의 바이트로 견주고 대체 대조는 돌지 않는다
sed 's/^  > 팀 폴더를 만들어 달라$/  > 아직 push 하지 않은 말/' "$SRC/$TB" > "$T/local.md" && cp "$T/local.md" "$SRC/$TB"
gx "$SRC" commit -qm local -- "$TB"
local_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" merge-base --is-ancestor "$local_commit" refs/remotes/origin/HEAD && no "픽스처: 그 커밋이 기준에 들었다" || ok "픽스처: 그 커밋은 기준의 조상이 아니다(push 하지 않았다)"
plant "$SRC" "$SRCO" "$TB" "$local_commit" "$TL" "$TL"
assert_eq "$(srccheck)" "0" "AC2 HEAD 의 조상: rc 0"
assert_not_contains "$(cat "$T/chk.txt")" "의 같은 줄과 견줬다" "AC2 HEAD 의 조상: 대체 대조가 돌지 않는다"
cp "$T/src.o" "$SRCO"

# b3 출처가 그 뒤 고쳐졌다 — 사본의 줄이 기준 이력의 옛 판과 바이트로 같으면 지나간다
old_base="$(gx "$SRC" rev-parse refs/remotes/origin/HEAD)"
gx "$SRC" checkout -q --detach "$old_base"
sed 's/^  > 팀 폴더를 만들어 달라$/  > 기준에서 그 뒤 고친 말/' "$SRC/$TB" > "$T/b3.md" && cp "$T/b3.md" "$SRC/$TB"
gx "$SRC" commit -qm b3-fixed -- "$TB"
gx "$SRC" push -q origin HEAD:main
gx "$SRC" checkout -q main
plant "$SRC" "$SRCO" "$TB" "$old_base" "$TL" "$TL"
sed "s/@${old_base} /@${NOSHA} /" "$SRCO" > "$T/src.b3" && cp "$T/src.b3" "$SRCO"
assert_eq "$(grep -c "@${NOSHA} " "$SRCO")" "1" "픽스처: 붙인 구간의 출처 커밋을 없는 커밋으로 바꿨다(b3)"
assert_eq "$(srccheck)" "0" "AC4 출처가 그 뒤 고쳐짐: 기준 이력의 같은 줄과 같으면 rc 0"
assert_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "AC4: 어느 커밋의 줄과 같았는지 알림"
cp "$T/src.o" "$SRCO"
# 같은 줄이 --no-ff 로 머지된 가지에만 있다 — 파일 이력 줄이기가 그 가지를 가리면 못 찾는다(--full-history)
fh_base="$(gx "$SRC" rev-parse refs/remotes/origin/HEAD)"
gx "$SRC" checkout -q --detach "$fh_base"
gx "$SRC" checkout -q -b fh-side
sed 's/^  > 기준에서 그 뒤 고친 말$/  > 머지된 가지의 말/' "$SRC/$TB" > "$T/fh1.md" && cp "$T/fh1.md" "$SRC/$TB"
gx "$SRC" commit -qm fh-side -- "$TB"
fh_commit="$(gx "$SRC" rev-parse HEAD)"
gx "$SRC" checkout -q --detach "$fh_base"
sed 's/^  > 기준에서 그 뒤 고친 말$/  > 기준에서 한 번 더 고친 말/' "$SRC/$TB" > "$T/fh2.md" && cp "$T/fh2.md" "$SRC/$TB"
gx "$SRC" commit -qm fh-main -- "$TB"
gx "$SRC" merge -q -s ours --no-ff --no-edit fh-side
gx "$SRC" push -q origin HEAD:main
gx "$SRC" checkout -q main
assert_eq "$(gx "$SRC" rev-list --parents -n 1 refs/remotes/origin/HEAD | wc -w | tr -d ' ')" "3" "픽스처: 기준의 끝이 머지 커밋이다(fh)"
assert_eq "$(gx "$SRC" log --format=%H refs/remotes/origin/HEAD -- "$TB" | grep -c "$fh_commit")" "0" "픽스처: 이력 줄이기는 그 가지의 커밋을 가린다"
assert_eq "$(gx "$SRC" log --full-history --format=%H refs/remotes/origin/HEAD -- "$TB" | grep -c "$fh_commit")" "1" "픽스처: --full-history 는 그 가지의 커밋을 낸다"
plant "$SRC" "$SRCO" "$TB" "$fh_commit" "$TL" "$TL"
sed "s/@${fh_commit} /@${NOSHA} /" "$SRCO" > "$T/src.fh" && cp "$T/src.fh" "$SRCO"
assert_eq "$(grep -c "@${NOSHA} " "$SRCO")" "1" "픽스처: 붙인 구간의 출처 커밋을 없는 커밋으로 바꿨다(fh)"
assert_eq "$(srccheck)" "0" "AC4 머지된 가지에만 있던 판: --full-history 로 찾아 rc 0"
assert_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 ${fh_commit:0:12}" "AC4 머지된 가지: 그 가지의 커밋을 알림에 적는다"
cp "$T/src.o" "$SRCO"

# I4 — 이력의 판에도 출처 꼴을 건다: 사본과 같은 옛 판의 머리가 framing 꼴이 아니었으면 받지 않는다
shape_base="$(gx "$SRC" rev-parse refs/remotes/origin/HEAD)"
gx "$SRC" checkout -q --detach "$shape_base"
mkdir -p "$SRC/docs/x"
printf -- '---\ntype: note\n---\n\n## 1. 원문\n\n> 옛 판의 줄\n' > "$SRC/docs/x/shape-a.md"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 옛 판의 줄\n' > "$SRC/docs/x/shape-b.md"
gx "$SRC" add -- docs/x/shape-a.md docs/x/shape-b.md && gx "$SRC" commit -qm shape-old
shape_old="$(gx "$SRC" rev-parse HEAD)"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 고친 줄\n' > "$SRC/docs/x/shape-a.md"
printf -- '---\ntype: interview-seed-audit\n---\n\n## 1. 원문\n\n> 고친 줄\n' > "$SRC/docs/x/shape-b.md"
gx "$SRC" commit -qam shape-new
gx "$SRC" push -q origin HEAD:main
gx "$SRC" checkout -q main
plant "$SRC" "$SRCO" docs/x/shape-a.md "$shape_old" 7 7
sed "s/@${shape_old} /@${NOSHA} /" "$SRCO" > "$T/src.shape" && cp "$T/src.shape" "$SRCO"
assert_eq "$(srccheck)" "3" "I4 옛 판의 머리가 framing 꼴이 아니었다: 이력의 같은 줄이어도 받지 않는다(rc 3)"
assert_contains "$(cat "$T/chk.txt")" "의 같은 줄과도 다르다" "I4 옛 판의 머리가 framing 꼴이 아니었다: 사유는 기준의 같은 줄과도 다르다"
assert_not_contains "$(cat "$T/chk.txt")" "기준 이력의 커밋 " "I4 옛 판의 머리가 framing 꼴이 아니었다: 이력 알림이 없다"
cp "$T/src.o" "$SRCO"
plant "$SRC" "$SRCO" docs/x/shape-b.md "$shape_old" 7 7
sed "s/@${shape_old} /@${NOSHA} /" "$SRCO" > "$T/src.shape" && cp "$T/src.shape" "$SRCO"
assert_eq "$(srccheck)" "0" "I4 옛 판의 머리가 framing 꼴이었다: 같은 줄이면 rc 0(양성 짝)"
assert_contains "$(cat "$T/chk.txt")" "알림: " "I4 양성 짝: 이력 알림 줄이 「알림: 」 로 시작한다"
cp "$T/src.o" "$SRCO"

# ── core.autocrlf 레포 (b4) — 작업 트리 바이트는 필터를 거친 커밋 판과 견준다 ─────────────────────────
fresh cr
CR="$T/cr"
gx "$CR" config core.autocrlf true
gx "$CR" rm -rq --cached . && gx "$CR" reset -q --hard
[ "$(grep -c $'\r' "$CR/docs/iv/t-brief-interview.md")" != "0" ] && ok "autocrlf 픽스처: brief 작업 트리에 CR 이 생겼다" || no "autocrlf 픽스처: brief 에 CR 이 없다"
assert_eq "$(ttc "$CR" "$T/cr.md" "${RD}cr")" "0" "AC6 core.autocrlf: create --layout team rc 0"
assert_eq "$(cat "$CR/${RD}cr/.gitattributes")" "$(printf 'intent/original.md -text\njobs/**/INTENT.md -text')" "AC6: 팀 폴더에 줄바꿈 변환을 끄는 .gitattributes"
gx "$CR" add -- "${RD}cr" && gx "$CR" commit -qm cr-team
rm -rf "$CR/${RD}cr/intent" && gx "$CR" checkout -q -- "${RD}cr"
assert_eq "$(grep -c $'\r' "$CR/${RD}cr/intent/original.md")" "0" "AC6: 다시 받은 original.md 에 CR 이 없다"
assert_eq "$( (cd "$CR" && python3 "$S/team_layout.py" check --roadmap "${RD}cr/roadmap.md") >/dev/null 2>&1; echo $?)" "0" "AC6: 다시 받은 뒤 team_layout.py check rc 0"
# 팀 폴더에 .gitattributes 가 이미 있으면 덮어쓰지 않고, 두 줄이 없을 때만 알린다
fresh cg
CG="$T/cg"
mkdir -p "$CG/${RD}cg" && printf '*.md text\n' > "$CG/${RD}cg/.gitattributes"
gx "$CG" add -- "${RD}cg" && gx "$CG" commit -qm cg-attr
assert_eq "$(ttc "$CG" "$T/cg.md" "${RD}cg")" "0" "AC6 있던 .gitattributes: create rc 0"
assert_eq "$(cat "$CG/${RD}cg/.gitattributes")" "*.md text" "AC6 있던 .gitattributes: 바이트 그대로"
assert_contains "$(cat "$T/out.txt")" "알림: 팀 폴더의 .gitattributes 가 이미 있어 그대로 뒀다" "AC6 있던 .gitattributes: 두 줄이 없으면 알린다"

# autocrlf 레포에서 LF 로 쓰고 커밋한 출처(다시 내려받지 않은 작업 트리) — 필터 없는 블롭과 같으면 받는다
fresh cl
CL="$T/cl"
gx "$CL" config core.autocrlf true
assert_eq "$(grep -c $'\r' "$CL/docs/iv/t-brief-interview.md")" "0" "autocrlf LF 픽스처: brief 작업 트리가 LF 다"
assert_eq "$(gx "$CL" status --porcelain)" "" "autocrlf LF 픽스처: 작업 트리가 깨끗하다"
assert_eq "$(ttc "$CL" "$T/cl.md" "${RD}cl")" "0" "autocrlf LF 출처: create --layout team rc 0"
assert_eq "$(grep -c $'\r' "$CL/${RD}cl/intent/original.md")" "0" "autocrlf LF 출처: 사본 바이트가 블롭 그대로다(CR 없음)"
assert_eq "$( (cd "$CL" && python3 "$RW" original --brief docs/iv/t-brief-interview.md --out "${RD}cl2") >/dev/null 2>&1; echo $?)" "0" "autocrlf LF 출처: original rc 0"
cmp -s "$CL/${RD}cl/intent/original.md" "$CL/${RD}cl2/intent/original.md" && ok "autocrlf LF 출처: original 사본이 create 사본과 같다" || no "autocrlf LF 출처: 두 사본이 다르다"

# ── 작업 트리를 정하지 못할 때의 사유 — 깨지면: git 이 거부한 레포의 사용자가 「git 작업 트리 밖이다」 라는 틀린 까닭을 받는다 ──
toporig() {  # toporig <폴더> [<남의 소유로 볼까 0|1>] — 그 폴더를 --out 으로 original 을 부른다, rc 를 echo 한다
  (cd "$T" && GIT_TEST_ASSUME_DIFFERENT_OWNER="${2:-0}" python3 "$RW" original --brief "$1/b.md" --out "$1/새 폴더") > "$T/out.txt" 2>&1; echo $?
}
mkdir -p "$T/top-plain" "$T/top-cut"
assert_eq "$(toporig "$T/top-plain")" "2" "저장소가 아닌 폴더: rc 2"
assert_contains "$(cat "$T/out.txt")" "git 작업 트리 밖이다: $T/top-plain" "저장소가 아닌 폴더: 작업 트리 밖이라고 한다"
assert_not_contains "$(cat "$T/out.txt")" "확인하지 못했다" "저장소가 아닌 폴더: 확인하지 못했다고 하지 않는다"
git init -q "$T/top-v99" && git -C "$T/top-v99" config core.repositoryformatversion 99
git init -q "$T/top-owner"
printf 'gitdir: %s/없는폴더\n' "$T" > "$T/top-cut/.git"
for row in "top-v99|0|found 99" "top-owner|1|safe.directory" "top-cut|0|not a git repository: "; do
  d="${row%%|*}"; said="${row##*|}"; owner="${row#*|}"; owner="${owner%%|*}"
  assert_eq "$(toporig "$T/$d" "$owner")" "2" "git 이 거부한 폴더(${d}): rc 는 그대로 2"
  assert_contains "$(cat "$T/out.txt")" "작업 트리를 확인하지 못했다 — " "git 이 거부한 폴더(${d}): 확인하지 못했다고 한다"
  assert_contains "$(cat "$T/out.txt")" "$said" "git 이 거부한 폴더(${d}): git 의 말이 있다"
  assert_not_contains "$(cat "$T/out.txt")" "작업 트리 밖이다" "git 이 거부한 폴더(${d}): 작업 트리 밖이라고 하지 않는다"
  [ ! -e "$T/$d/새 폴더" ] && ok "git 이 거부한 폴더(${d}): 아무것도 만들지 않는다" || no "git 이 거부한 폴더(${d}): 폴더를 만들었다"
done
# 나무 검사도 같다 — 레포 밖은 사용법(2)이고, git 이 거부했으면 그 까닭을 대고 검사 불가(3)다
topcheck() {  # topcheck <폴더> [<남의 소유로 볼까 0|1>] — 그 폴더의 로드맵으로 나무 검사를 부른다, rc 를 echo 한다
  (cd "$T" && GIT_TEST_ASSUME_DIFFERENT_OWNER="${2:-0}" python3 "$S/team_layout.py" check --roadmap "$1/roadmap.md") > "$T/chk.txt" 2>&1; echo $?
}
assert_eq "$(topcheck "$T/top-plain") · $(cat "$T/chk.txt")" "2 · [spec-distill] 사용법 오류 — git 작업 트리 밖이다: $T/top-plain/roadmap.md" "나무 검사: 레포 밖이면 2"
git init -q "$T/top-shut"
for row in "top-v99|0|found 99" "top-owner|1|fatal: detected dubious ownership" "top-cut|0|fatal: not a git repository: " "top-shut|0|$T/top-shut/.git 이 있는데"; do
  d="${row%%|*}"; said="${row##*|}"; owner="${row#*|}"; owner="${owner%%|*}"
  if [ "$d" = top-shut ]; then
    [ "$(id -u)" != 0 ] || { echo "  SKIP: 읽을 수 없는 .git — root 로 돌아 권한이 듣지 않는다"; continue; }
    chmod 000 "$T/top-shut/.git"
  fi
  got="$(topcheck "$T/$d" "$owner")"
  [ "$d" != top-shut ] || chmod 755 "$T/top-shut/.git"
  assert_eq "$got · $(wc -l < "$T/chk.txt" | tr -d ' ')" "3 · 1" "나무 검사: git 이 거부한 폴더(${d}) — 3 · 한 줄"
  assert_contains "$(cat "$T/chk.txt")" "$said" "나무 검사: git 이 거부한 폴더(${d}) — 그 까닭을 댄다"
done
# 한글 경로의 레포를 글자표가 UTF-8 이 아닌 로캘에서 — 깨지면: 멀쩡한 레포를 읽지 못했다거나 작업 트리 밖이라고 하며 쓰지 않는다
KO="$T/한글 레포"
mkdir -p "$KO/docs"
printf -- '---\ntype: context-brief\n---\n\n# b\n\n## 6. 사용자 원문\n\n- **S1** 🗣 최초 요청:\n  > 가\n\n## 7. Next Action\n\n- 없음\n' > "$KO/docs/b.md"
printf -- '---\ntype: context-audit\n---\n\n## 6. 사용자 원문\n\n- **S2** ☑ 선택:\n  > 나\n' > "$KO/docs/b.audit.md"
git init -q "$KO" && git -C "$KO" add -A \
  && git -C "$KO" -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false commit -qm b || no "한글 경로 레포를 만들지 못했다"
for loc in en_US.UTF-8 en_US.ISO8859-1 ko_KR.eucKR C; do
  inloc() { env -u LANG -u LC_CTYPE -u PYTHONIOENCODING LC_ALL="$loc" PYTHONUTF8=0 PYTHONCOERCECLOCALE=0 "$@"; }
  # 맥의 파이썬은 로캘과 상관없이 경로를 UTF-8 로 다루고, 리눅스의 파이썬은 그 로캘의 글자표로 다룬다
  [ "$(inloc python3 -c 'import sys; print(sys.getfilesystemencoding())')" = utf-8 ] || { echo "  SKIP: 한글 경로(${loc}) — 이 파이썬은 이 로캘에서 경로를 UTF-8 로 다루지 않는다"; continue; }
  cs="$(inloc python3 -c 'import codecs, locale; print(codecs.lookup(locale.getpreferredencoding(False)).name)')"
  # 로캘이 이 컴퓨터에 없으면 다른 글자표로 돌아 아래가 아무것도 재지 않는다 — 여기서 실패로 알린다
  case "$loc" in en_US.UTF-8) want=utf-8 ;; en_US.ISO8859-1) want=iso8859-1 ;; ko_KR.eucKR) want=euc_kr ;; C) want=ascii ;; esac
  assert_eq "$cs" "$want" "한글 경로(${loc}): 이 로캘의 글자표로 돈다"
  out_rel="docs/superpowers/roadmaps/t-${want}"
  (cd "$KO" && inloc python3 "$RW" original --brief docs/b.md --out "$out_rel") > "$T/out.txt" 2>&1
  assert_eq "$?" "0" "한글 경로(${loc}): 원자료 사본을 쓴다"
  assert_file_has "$KO/$out_rel/intent/original.md" "최초 요청" "한글 경로(${loc}): 사본이 그 레포 안에 있다"
done

finish

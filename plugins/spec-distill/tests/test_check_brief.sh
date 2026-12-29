#!/usr/bin/env bash
# check_brief.py gate (2파일 계약) — payload 8섹션 + audit 7섹션.
# T1/T2  — 각 섹션 제거 시 red (payload 8 / audit §6 밖의 여섯 — §6 은 U2-T2), 런타임 생성 픽스처.
# T7     — audit_file 부재 / traversal / 파일 부재 → red ×3 (fail-closed, AC9).
# T13    — Coverage Ledger가 audit에 없으면 red (AC10).
# T15    — 정상 쌍은 green (happy-path 스모크).
# F3/F4/F5/F9 — 빈 §4 · 펜스 안 헤더 · 읽을 수 없는 brief · 잘못된 frontmatter → red.
# F8     — 두 케이스: web 켜짐의 무키 §4 → red · gate 가 읽을 수 없는 audit 에 fail-closed.
# F4/건너뜀 — 위 F4 와 이름만 같은 다른 묶음: audit §2 의 건너뜀 줄(파일 뒤쪽 「F4(…): audit §2 의 건너뜀 줄」 절).
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SCRIPT="$REPO_ROOT/plugins/spec-distill/scripts/check_brief.py"
FX="$REPO_ROOT/plugins/spec-distill/tests/fixtures"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# 런타임 섹션-제거 픽스처용 임시 디렉토리.
# macOS bash 3.2: mktemp 대입 실패 시 빈 문자열이 `rm -rf`에 흘러가면 repo가 지워진다 → || exit 1 필수.
TMPD="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[[ -n "$TMPD" && -d "$TMPD" ]] || exit 1
# TMPD2는 T7/traversal(parent-dir) 전용 — 통제된 우리 소유 디렉토리라야 그 부모에 decoy를
# 놓고 rm -rf해도 안전하다(mktemp의 실제 시스템 부모 디렉토리를 절대 rm -rf하지 않는다).
# set -u 하에서 미생성 시점에도 trap이 죽지 않도록 빈 문자열로 선언 + ${TMPD2:-} 폴백.
TMPD2=""
trap 'rm -rf "$TMPD" "${TMPD2:-}"' EXIT

# T15: 정상 payload + audit 쌍 → green
python3 "$SCRIPT" gate "$FX/interview-brief-valid.md" >/dev/null 2>&1 \
  && ok "T15: 정상 payload+audit 쌍이 게이트를 통과" \
  || no "T15: 정상 쌍은 통과해야 한다"

# 읽은 트리(R8 §9): 게이트는 작업 트리의 brief 를 읽는다 — stderr 첫 줄에 밝히고, 표준 출력은 판정 JSON 하나로 남는다.
rt_err="$(python3 "$SCRIPT" gate "$FX/interview-brief-valid.md" 2>&1 >/dev/null | head -n 1)"
rt_out="$(python3 "$SCRIPT" gate "$FX/interview-brief-valid.md" 2>/dev/null)"
{ [[ "$rt_err" == "[spec-distill] 읽은 트리: 이 작업공간" ]] \
    && printf '%s' "$rt_out" | python3 -I -c 'import json, sys; json.loads(sys.stdin.read())' 2>/dev/null; } \
  && ok "read_tree: gate 의 stderr 첫 줄이 「읽은 트리: 이 작업공간」 · stdout 은 JSON 그대로" \
  || no "read_tree: stderr 첫 줄이 「${rt_err}」 이거나 stdout 이 JSON 이 아니다"

# T1: payload 8섹션을 각각 제거 → red ×8
for hdr in "0. 한눈에" "1. Goal · Non-goal" "2. 제약" "3. Open Questions" \
           "4. External Landscape" "5. 기각 · Blind Spots" "6. 사용자 원문" "7. Next Action"; do
  cp "$FX/interview-brief-valid.md" "$TMPD/p.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/p.audit.md"
  sed -i.bak 's|^audit_file:.*|audit_file: p.audit.md|' "$TMPD/p.md"; rm -f "$TMPD/p.md.bak"
  # 헤더 줄만 지운다 — 섹션 본문은 남겨 "헤더 존재 검사"가 실제로 이빨을 갖는지 본다.
  python3 - "$TMPD/p.md" "$hdr" <<'PY'
import sys, pathlib
p, hdr = pathlib.Path(sys.argv[1]), sys.argv[2]
lines = p.read_text(encoding="utf-8").splitlines(True)
p.write_text("".join(l for l in lines if l.strip() != f"## {hdr}"), encoding="utf-8")
PY
  # exit code만 보면 13개 섹션-헤더 규칙 전부가 잠금 없이 산다: SECTIONS에서 항목을
  # 통째로 지워도 landscape_unkeyed/skepticism_malformed 등 다른 §5 소비자가 여전히
  # red를 내 exit code가 안 흔들린다. 메시지가 그 헤더 문자열을 실제로
  # 담고 있는지까지 확인해야 "이 규칙이 이 헤더를 잡는다"는 주장에 이빨이 생긴다.
  out="$(python3 "$SCRIPT" gate "$TMPD/p.md" 2>/dev/null)"; rc=$?
  { [[ $rc -ne 0 ]] && grep -q 'missing payload sections' <<< "$out" \
      && grep -qF "$hdr" <<< "$out"; } \
    && ok "T1: payload §$hdr 제거 → red, missing payload sections에 헤더 명시 (message teeth)" \
    || no "T1: payload §$hdr 제거가 통과됐거나 메시지에 해당 헤더가 없음"
  if [[ "$hdr" == "5. 기각 · Blind Spots" ]]; then
    # FIX1 lock (negative assertion): §5가 없으면 section5_entries가 공집합을 반환해
    # bijection A의 refs가 항상 비므로, audit(여기선 canonical valid.audit.md)이 ST1을
    # 선언 중이면 declared-refs가 발화해 "판정 없는 steelman"이 진짜 원인(missing
    # payload sections) 옆에 phantom으로 낀다 — sec5_absent 가드가
    # 이걸 막는다. 이 실패 모드는 red/green을 안 바꾸는 **추가 노이즈**라 exit code나
    # "메시지가 있다" 류 assertion으론 절대 못 잡는다 — "없다"를 직접 확인해야 한다.
    ! grep -q 'bijection A' <<< "$out" \
      && ok "FIX1: §5 부재 + audit ST1 선언 상태에서도 bijection A는 조용함 (negative lock)" \
      || no "FIX1: §5가 없는데 bijection A가 여전히 발화함 (phantom steelman-orphan 회귀)"
  fi
done

# T2: audit 섹션을 각각 제거 → red (§6 은 U2-T2 가 본다)
for hdr in "1. Coverage Ledger" "2. Budget" "3. Steelman 원문" "4. 게이트 실행 기록" "5. 프로세스 로그" "7. 확산 원자료"; do
  cp "$FX/interview-brief-valid.md" "$TMPD/p.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/p.audit.md"
  sed -i.bak 's|^audit_file:.*|audit_file: p.audit.md|' "$TMPD/p.md"; rm -f "$TMPD/p.md.bak"
  python3 - "$TMPD/p.audit.md" "$hdr" <<'PY'
import sys, pathlib
p, hdr = pathlib.Path(sys.argv[1]), sys.argv[2]
lines = p.read_text(encoding="utf-8").splitlines(True)
p.write_text("".join(l for l in lines if l.strip() != f"## {hdr}"), encoding="utf-8")
PY
  out="$(python3 "$SCRIPT" gate "$TMPD/p.md" 2>/dev/null)"; rc=$?
  { [[ $rc -ne 0 ]] && grep -q 'missing audit sections' <<< "$out" \
      && grep -qF "$hdr" <<< "$out"; } \
    && ok "T2: audit §$hdr 제거 → red, missing audit sections에 헤더 명시 (message teeth)" \
    || no "T2: audit §$hdr 제거가 통과됐거나 메시지에 해당 헤더가 없음"
done

# T7: audit_file 부재 / 파일 부재 → red ×2 (AC9 fail-closed)
for variant in absent missing; do
  cp "$FX/interview-brief-valid.md" "$TMPD/p.md"
  rm -f "$TMPD/p.audit.md"
  case "$variant" in
    absent)  sed -i.bak '/^audit_file:/d' "$TMPD/p.md" ;;
    # 유도 이름 그대로지만 파일이 없다 — not-found 분기를 계속 시험한다.
    missing) sed -i.bak 's|^audit_file:.*|audit_file: p.audit.md|' "$TMPD/p.md" ;;
  esac
  rm -f "$TMPD/p.md.bak"
  python3 "$SCRIPT" gate "$TMPD/p.md" >/dev/null 2>&1 \
    && no "T7/$variant: audit_file 결함이 통과됨 (fail-open)" \
    || ok "T7/$variant: audit_file 결함 → red"
done

# T7/traversal(parent-dir): basename 가드가 exit code가 아니라 실제 메시지로 발화하는지 확인.
# decoy를 진짜로 traversal target(TMPD2/interview-brief-valid.audit.md)에 놓는다 — 가드가
# 없으면 "file not found"로 위장되지 않고 코드 그대로 그 decoy를 읽어 {"pass": true}로
# 뚫린다. TMPD2는 우리가 mktemp -d로 만든 전용 디렉토리이므로
# 그 부모(TMPD2 자체)에 decoy를 두고 통째로 rm -rf해도 안전 — 시스템 공유 tmp 부모를
# 건드리지 않는다.
TMPD2="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[[ -n "$TMPD2" && -d "$TMPD2" ]] || exit 1
mkdir -p "$TMPD2/inner"
cp "$FX/interview-brief-valid.audit.md" "$TMPD2/interview-brief-valid.audit.md"
cp "$FX/interview-brief-valid.md" "$TMPD2/inner/p.md"
sed -i.bak 's|^audit_file:.*|audit_file: ../interview-brief-valid.audit.md|' "$TMPD2/inner/p.md"
rm -f "$TMPD2/inner/p.md.bak"
out="$(python3 "$SCRIPT" gate "$TMPD2/inner/p.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'not a basename' <<< "$out"; } \
  && ok "T7/traversal(parent-dir): decoy 존재해도 basename 가드가 발화 (teeth 증명)" \
  || no "T7/traversal(parent-dir): basename 가드 메시지를 못 찾음"

# T7/traversal(절대경로·서브디렉토리): 스펙이 명시한 3개 거부 케이스를 모두 메시지로 확인.
for variant2 in abs subdir; do
  cp "$FX/interview-brief-valid.md" "$TMPD/p.md"
  case "$variant2" in
    abs)    sed -i.bak 's|^audit_file:.*|audit_file: /etc/__no_such_audit__.md|' "$TMPD/p.md" ;;
    subdir) sed -i.bak 's|^audit_file:.*|audit_file: a/__no_such_audit__.md|' "$TMPD/p.md" ;;
  esac
  rm -f "$TMPD/p.md.bak"
  out="$(python3 "$SCRIPT" gate "$TMPD/p.md" 2>/dev/null)"; rc=$?
  { [[ $rc -ne 0 ]] && grep -q 'not a basename' <<< "$out"; } \
    && ok "T7/traversal($variant2): basename 가드가 발화" \
    || no "T7/traversal($variant2): basename 가드 메시지를 못 찾음"
done

# R2/AC4: 무인용 landscape → red
python3 "$SCRIPT" gate "$FX/interview-brief-no-landscape.md" >/dev/null 2>&1 \
  && no "무인용 landscape가 통과됨 (R2/AC4)" \
  || ok "무인용 landscape가 종료를 차단 (R2/AC4)"

# F3: §4 헤더만 있고 항목 없음 → red
python3 "$SCRIPT" gate "$FX/interview-brief-empty-landscape.md" >/dev/null 2>&1 \
  && no "F3: 빈 External Landscape가 통과됨" \
  || ok "F3: 빈 External Landscape가 종료를 차단"

# R3/AC5: §5 verdict 항목 형식 미달 → red
python3 "$SCRIPT" gate "$FX/interview-brief-unchallenged.md" >/dev/null 2>&1 \
  && no "형식 미달 verdict 항목이 통과됨 (R3/AC5)" \
  || ok "형식 미달 verdict 항목이 종료를 차단 (R3/AC5)"

# PN4: containment 검사가 형식 미달을 지목한다. §5 verdict 항목에는 URL 요구가 없으므로
# (payload 외부 URL은 N1a가 전면 금지한다) 이 fixture(`verdict:` 뒤 유효 단어 없음)의
# 결손은 no-url이 아니라 no-verdict다.
sk_out="$(python3 "$SCRIPT" skepticism "$FX/interview-brief-unchallenged.md" 2>/dev/null)" && grep -q 'no-verdict' <<< "$sk_out" \
  && ok "PN4: skepticism containment가 형식 미달(no-verdict)을 플래그" \
  || no "PN4: skepticism containment가 형식 미달을 못 잡음"

# AC2: 섹션 부재 → red
python3 "$SCRIPT" gate "$FX/interview-brief-missing-section.md" >/dev/null 2>&1 \
  && no "섹션 부재가 통과됨 (AC2)" || ok "섹션 부재가 종료를 차단 (AC2)"
python3 "$SCRIPT" gate "$FX/interview-brief-missing-blind-spot.md" >/dev/null 2>&1 \
  && no "§5 부재가 통과됨" || ok "§5 부재가 종료를 차단"

# T19 / R4: §5 기각 0건 → red, N/A sentinel → green
python3 "$SCRIPT" gate "$FX/interview-brief-empty-tried.md" >/dev/null 2>&1 \
  && no "T19: 기각 0건 + sentinel 없음이 통과됨 (R4 증발)" \
  || ok "T19: 기각 0건 + sentinel 없음 → red (R4 이관 확인)"
python3 "$SCRIPT" gate "$FX/interview-brief-na-tried.md" >/dev/null 2>&1 \
  && ok "T19: 기각 N/A sentinel → green (R4 edge)" \
  || no "T19: N/A sentinel은 통과해야 한다"

# F4: 펜스 안 헤더는 게이트를 만족시키지 못한다
python3 "$SCRIPT" gate "$FX/interview-brief-fenced-sections.md" >/dev/null 2>&1 \
  && no "F4: 펜스 안 섹션 헤더가 통과됨" || ok "F4: 펜스 안 헤더는 불충분"

# F5: 읽을 수 없는 brief → 구조화 JSON + exit 1, traceback 금지
out="$(python3 "$SCRIPT" gate "$FX/__no_such_brief__.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '"pass": false' <<< "$out"; } \
  && ok "F5: 읽기 실패 → 구조화 JSON + exit 1" \
  || no "F5: 읽기 실패는 구조화 JSON이어야 한다"
grep -qi 'Traceback' <<< "$out" \
  && no "F5: traceback이 stdout으로 샜다" || ok "F5: traceback 누출 없음"

# F9-A: frontmatter 검증 실패 클래스
python3 "$SCRIPT" gate "$FX/interview-brief-bad-frontmatter.md" >/dev/null 2>&1 \
  && no "F9-A: 잘못된 frontmatter가 통과됨 (AC1)" \
  || ok "F9-A: 잘못된 frontmatter가 종료를 차단 (AC1)"

# F8: web 켜짐 → 무키 §4 항목은 여전히 red. #13(landscape_unkeyed, ∀)은 web 상태와
# 무관하므로 `interview-brief-web-disabled.md`(§4 항목에 URL도 «키»도 없음)를 여기서
# **고치면 안 된다** — 고치면(«키»를 붙이면) #13이 web 무관하게 항상 통과하게 되고,
# 그때 skepticism도 URL 요구가 없으므로(N1a) 이 fixture는 web 상태와
# 무관하게 **항상 green**이 돼 이 F8 자체가 거짓이 된다 — «키»를 붙인 fixture 로는
# F8 과 AC8 을 함께 만족시킬 수 없다. 그래서 이 fixture는 그대로 둔다.
python3 "$SCRIPT" gate "$FX/interview-brief-web-disabled.md" >/dev/null 2>&1 \
  && no "F8: web 켜짐 상태에서 무키 §4 항목이 통과됨" \
  || ok "F8: web 켜짐 상태에서 무키 §4 항목이 차단됨 (#13, web 무관 불변)"

# AC8: 유일한 완화 대상은 #12(landscape_present)의 sentinel 경로뿐이다 —
# §4 인용/URL 요구도, §5 verdict URL 요구도 존재하지 않아 완화할 게 없다. 그래서
# AC8은 web-disabled.md가 아니라 그 실제 완화 경로를 시험하는 sentinel-only.md로 확인한다
# (U3-T8 블록과 같은 사실을 AC8 이름 아래 한 번 더 고정한다).
DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 python3 "$SCRIPT" gate "$FX/interview-brief-sentinel-only.md" >/dev/null 2>&1 \
  && ok "AC8: web 비활성 시 §4 sentinel 경로가 완화된다 (#12, 유일한 완화)" \
  || no "AC8: web 비활성 시 sentinel 경로가 완화돼야 한다"

# AC10 / C9: Coverage Ledger는 audit에서 검증된다
python3 "$SCRIPT" gate "$FX/interview-brief-floor-open.md" >/dev/null 2>&1 \
  && no "AC10: floor open이 통과됨" || ok "AC10: floor open이 차단됨"
python3 "$SCRIPT" gate "$FX/interview-brief-floor-evidence-empty.md" >/dev/null 2>&1 \
  && no "AC10: floor evidence 공백이 통과됨" || ok "AC10: floor evidence 공백이 차단됨"
python3 "$SCRIPT" gate "$FX/interview-brief-missing-derived-row.md" >/dev/null 2>&1 \
  && no "C9: derived 행·sentinel 부재가 통과됨" || ok "C9: derived 부재가 차단됨"
python3 "$SCRIPT" gate "$FX/interview-brief-derived-sentinel.md" >/dev/null 2>&1 \
  && ok "C9: derived N/A sentinel → green" || no "C9: derived sentinel은 통과해야 한다"

# T13: audit §1 Coverage Ledger가 비어 있음 → red
python3 "$SCRIPT" gate "$FX/interview-brief-audit-no-coverage.md" >/dev/null 2>&1 \
  && no "T13: 빈 audit Coverage Ledger가 통과됨" \
  || ok "T13: 빈 audit Coverage Ledger → red (AC10)"

# coverage 서브커맨드가 audit을 스스로 해석
cov_out="$(python3 "$SCRIPT" coverage "$FX/interview-brief-floor-open.md" 2>/dev/null)" && grep -q 'floor:landscape' <<< "$cov_out" \
  && ok "coverage 서브커맨드가 audit을 해석해 열린 floor를 플래그" \
  || no "coverage 서브커맨드가 열린 floor를 플래그해야 한다"

# AC9: audit_file 값 뒤 YAML 인라인 주석(템플릿의 실제 라인 모양)이 파싱을 깨서는 안 된다.
python3 "$SCRIPT" gate "$FX/interview-brief-audit-file-comment.md" >/dev/null 2>&1 \
  && ok "audit_file 인라인 주석이 있어도 게이트 통과 (템플릿 라인 형태)" \
  || no "audit_file 인라인 주석이 파싱을 깨서는 안 된다"

# F5 대칭: coverage 서브커맨드도 audit을 못 읽으면(디렉토리 등) traceback 없이 구조화 JSON + exit 1.
# payload를 not-a-file.md로 두어야 유도 이름이 not-a-file.audit.md가 되고, 그 자리에 놓인
# **디렉토리**가 unreadable 분기를 시험한다 — 다른 이름이면 유도 검사에서 먼저 걸려
# 정작 시험하려는 분기에 도달하지 못한다.
cp "$FX/interview-brief-valid.md" "$TMPD/not-a-file.md"
mkdir -p "$TMPD/not-a-file.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: not-a-file.audit.md|' "$TMPD/not-a-file.md"
rm -f "$TMPD/not-a-file.md.bak"
out="$(python3 "$SCRIPT" coverage "$TMPD/not-a-file.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '"failures"' <<< "$out"; } \
  && ok "coverage: 읽을 수 없는 audit(디렉토리) → 구조화 JSON + exit 1" \
  || no "coverage: 읽을 수 없는 audit도 구조화 JSON이어야 한다"
grep -qi 'Traceback' <<< "$out" \
  && no "coverage: traceback이 stdout으로 샜다" || ok "coverage: traceback 누출 없음"

# F8: gate도 audit을 못 읽으면 fail-closed여야 한다 — 2파일 seal의 **나머지 절반**.
# coverage만 잠그면 gate 쪽 `audit unreadable` append는 지워도 스위트가 green이다(측정된 blast
# radius 0): audit_text가 ""로 남아 audit 섹션 검사·pairing·bijection A·coverage ledger가 통째로
# skip되고 {"pass": true}가 찍힌다 — check_brief.py 헤더가 "조용히 payload-only 검사로 degrade하지
# 않는다"고 주장하는 바로 그 fail-open이다. exit code만 보는 assertion으로는 못 잡으므로
# (a) 메시지가 'audit unreadable'을 담을 것 + (b) 하류 검사가 실제로 skip됐다는 negative를 함께 건다.
out="$(python3 "$SCRIPT" gate "$TMPD/not-a-file.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit unreadable' <<< "$out" \
    && ! grep -q 'coverage ledger' <<< "$out"; } \
  && ok "F8: gate도 읽을 수 없는 audit에 fail-closed ('audit unreadable' + 하류 skip)" \
  || no "F8: gate가 읽을 수 없는 audit에 fail-closed여야 한다"
rmdir "$TMPD/not-a-file.audit.md" 2>/dev/null || true

# F13: 불릿 문자 비대칭으로 #13(§4 «출처키» 필수, ∀)을 우회할 수 없다.
# `_entry_lines`가 `- `만 받고 `BODY_ITEM_RE`는 `[-*]`를 받던 시절, §4에 키 있는 `-` 항목 하나와
# 키 없는 `*` 항목 하나를 두면 landscape_present는 만족되고 landscape_unkeyed는 `*`를 못 봐서
# 게이트가 green이었다. 이 락은 지금 규칙 이름(`landscape_unkeyed`)의 실패 문구를
# 찾는다 — 옛 문구 'uncited landscape'를 찾으면 문구가 조용히 GREEN이 되고
# (안 나오는 문자열을 찾으니), 대신 URL만 지워 옛 술어로 되돌리면 검사 대상이 아닌
# 것을 재검사하게 된다. fixture의 `-` 항목에 «키»를 붙이고 audit §7에 그 키를 선언해
# «키»만 있으면 통과함을 먼저 확정한 뒤, `*` 항목만 무키로 남겨 red 이유를 하나로 고정한다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-star-bullet-uncited.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'unkeyed landscape' <<< "$out"; } \
  && ok "F13: '*' 불릿 unkeyed 항목도 #13에 걸린다" \
  || no "F13: '*' 불릿으로 «출처키» 요구가 우회됐다"

# F1: payload는 **다른 인터뷰의 audit**을 채택할 수 없다 (Coverage Ledger 차용 봉쇄).
# fixture는 valid와 session_id 한 줄만 다르고 가리키는 audit은 완전히 유효하다 — 그래서 red 이유가
# pairing 하나로 고정된다. 메시지까지 확인하는 이유: exit code만 보면 무관한 실패로도 만족된다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-foreign-audit.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit pairing' <<< "$out" \
    && grep -q 'session_id' <<< "$out"; } \
  && ok "F1: 다른 인터뷰의 audit 채택 → red (session_id 바인딩)" \
  || no "F1: 남의 audit을 채택해 Coverage Ledger를 상속했다"

# R1: 항목을 **받아들이는** 규칙(_entry_lines, `[-*]`)과 불릿을 **떼는** 규칙(_strip_bullet)이
# 일치한다. 소비자가 `lstrip("- ")`(문자 집합 strip)를 쓰면 `*`가 안 벗겨져, 받아들여진 줄을
# 소비자가 못 알아본다 — `* 기각 …`이 R4에 안 세어져 이 fixture가 red가 된다. green이 정답인
# assertion이라 이빨은 mutation으로 증명한다(strip을 되돌리면 이 케이스만 red).
python3 "$SCRIPT" gate "$FX/interview-brief-star-bullet-rejection.md" >/dev/null 2>&1 \
  && ok "R1: '*' 불릿 기각 항목도 R4에 세어진다 (수용≡해석 관례 일치)" \
  || no "R1: '*' 불릿 기각 항목을 소비자가 못 알아본다 (lstrip 문자집합 회귀)"

# R2: pairing 키가 **중복**이면 값을 고르지 말고 거부한다. 첫 매치만 쓰면 남의 audit 맨 앞에
# 맞는 session_id 한 줄만 얹어 바인딩을 우회할 수 있다 — 모호한 입력에 값을 하나 골라주는 것이
# 이 검사가 막으려는 fail-open 그 자체다. 메시지까지 확인해 무관한 실패로 만족되지 않게 한다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-dup-session.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit pairing' <<< "$out" \
    && grep -q '중복' <<< "$out"; } \
  && ok "R2: session_id 중복 키 → red (첫 매치 채택 금지)" \
  || no "R2: 중복 session_id의 첫 매치로 바인딩이 우회됐다"

# R3: **빈 값**은 부재로 읽혀야 한다. 키-값 구분자가 `\s*`면 `\s`가 개행을 포함하므로 값이 빈 키가
# 다음 줄 토큰을 값으로 포획한다 — payload와 audit이 둘 다 session_id를 비우면 양쪽이 똑같이
# 바로 아래 `source:`로 해석돼 페어링이 **상수로 붕괴하고 통과**했다(실행 실증: exit 0).
# 두 메시지를 모두 확인한다: 한쪽만 보면 반대쪽 키가 여전히 다음 줄을 삼켜도 통과한다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-empty-session.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'payload frontmatter에 session_id 없음' <<< "$out" \
    && grep -q 'audit frontmatter에 session_id 없음' <<< "$out"; } \
  && ok "R3: 빈 session_id는 양쪽 다 부재로 읽힌다 (다음 줄 포획 금지)" \
  || no "R3: 빈 session_id가 다음 줄 키를 값으로 삼켰다"

# R4: 같은 규칙이 audit_file에도 적용된다 — 하나만 고치면 나머지가 남는다(같은 모양 3개 전수 교정).
# negative는 이 fixture의 **실제 인접 줄**을 짚어야 한다: `audit_file:` 다음 줄은 `user_sourced_items:`다.
# 처음엔 `created_at`을 썼는데 그 키는 세 줄 *위*라 어떤 경우에도 출력에 나올 수 없었다 — 즉 그
# conjunct는 항상 참인 죽은 절이었다. 주장하는 이빨과 실제 이빨이 다르면 락이 아니다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-empty-auditfile.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit_file key absent' <<< "$out" \
    && ! grep -q 'user_sourced_items' <<< "$out"; } \
  && ok "R4: 빈 audit_file은 부재로 읽힌다 (다음 줄 포획 금지)" \
  || no "R4: 빈 audit_file이 다음 줄 키를 파일명으로 삼켰다"

# R5: 세 번째 키(type)도 같은 규칙. 세 키의 regex 가운데 R3/R4 케이스는 둘만 덮으므로,
# 셋째 키도 이 케이스로 따로 잠근다.
# 빈 `type:`은 다음 줄 `payload:`를 값으로 삼켜도 값 불일치로 red가 되므로 exit code로는 구분이
# 안 된다 — **부재 메시지**를 요구하고 삼킨 값이 등장하지 않음을 함께 확인해야 이빨이 생긴다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-empty-audittype.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit frontmatter에 type 없음' <<< "$out" \
    && ! grep -q "type 'payload:'" <<< "$out"; } \
  && ok "R5: 빈 audit type은 부재로 읽힌다 (다음 줄 포획 금지)" \
  || no "R5: 빈 audit type이 다음 줄 키를 값으로 삼켰다"

# R6: 중복 키의 **첫 항목이 비어 있어도** 중복으로 세어야 한다. 개수를 값 추출 패턴으로 세면
# 값이 빈 키는 hit이 안 잡혀 개수가 1이 되고 중복 거부가 통째로 우회된다 — R3(빈 값을 부재로
# 읽기)이 R2(중복 거부)를 되열어놓은 자리다. 그래서 개수는 값이 아니라 **키 라인**으로 센다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-dup-empty-session.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'session_id 중복' <<< "$out"; } \
  && ok "R6: 첫 항목이 빈 중복 session_id도 중복으로 거부된다" \
  || no "R6: 빈 첫 항목이 중복 카운트에서 빠져 바인딩이 우회됐다"

# R7: 값을 첫 공백에서 끊으면 `shared payload`와 `shared audit`이 둘 다 `shared`로 읽혀 서로
# 다른 인터뷰가 동일 비교로 통과한다. 값은 라인 끝까지 읽고 주석만 뗀 뒤, 공백이 남으면 거부한다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-spaced-session.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '단일 토큰' <<< "$out"; } \
  && ok "R7: 공백 포함 session_id는 부분 비교되지 않고 거부된다" \
  || no "R7: session_id가 첫 토큰만으로 비교됐다"

# R8: `audit_file`도 나머지 frontmatter 키와 **같은** 규칙(중복 거부·빈 값·개행 포획 금지)을 쓴다.
# session_id/type만 하드닝하고 audit_file을 남겼을 때, 그 키가 자기 docstring이 금지한 두 패턴
# (first-match search + 첫 공백 컷)을 그대로 쓰고 있었다. audit_file은 **다른 모든 audit-측 검사가
# 무엇을 읽을지 고르는** 키라 규칙에서 빠질 이유가 가장 없다. 중복이 '부재'로 뭉개지지 않는지도 본다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-dup-auditfile.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit_file 중복' <<< "$out" \
    && ! grep -q 'audit_file key absent' <<< "$out"; } \
  && ok "R8: audit_file 중복 → 중복으로 거부(부재로 오보고 안 함)" \
  || no "R8: audit_file 중복이 거부되지 않거나 부재로 오보고됐다"

# R9: audit 이름은 payload 파일명에서 **유도**된다 — payload가 자기 audit을 고를 수 없다.
# session_id 동등성만으로는 부족했다: SKILL이 세션 id 재사용을 규정해 한 세션의 두 인터뷰가
# 같은 id를 가지므로, 동일-세션 차용은 그대로 통과했다(실측: floor가 열린 payload의 audit_file
# 한 줄을 완료된 audit으로 바꾸면 exit 0). fixture는 valid와 **한 줄만** 다르고 가리키는 audit은
# 실재·유효·같은 세션이라, 유도 규칙 말고는 red가 될 이유가 없다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-borrowed-audit.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q "is not this payload's sidecar" <<< "$out"; } \
  && ok "R9: 남의 audit 채택 → red (이름 유도, 같은 세션이어도)" \
  || no "R9: 같은 세션의 남의 audit을 채택해 Coverage Ledger를 상속했다"

# R10: web 킬 스위치가 verdict를 뒤집으면 **말해야** 한다.
# 같은 brief가 web ON에서 red, OFF에서 green이 되는데 stdout·stderr 어디에도 흔적이 없었다 —
# 이전 세션의 export가 셸에 남아 있으면 이후 모든 brief가 이유 없이 통과한다. 두 방향을 다
# 확인해야 이빨이 있다: 켜져 있을 때 나오고, **꺼져 있을 때는 안 나온다**(negative half —
# 없으면 advisory를 무조건 붙이는 구현도 통과한다).
# advisory 문면에는 'web 비활성' 리터럴이 나오지 않는다 — 문면에 안정적으로 남는
# 표현('완화된 것은')을 앵커로 쓴다.
out_off="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 python3 "$SCRIPT" gate "$FX/interview-brief-no-landscape.md" 2>/dev/null)"
out_on="$(python3 "$SCRIPT" gate "$FX/interview-brief-valid.md" 2>/dev/null)"
{ grep -q '완화된 것은' <<< "$out_off" \
    && ! grep -q '완화된 것은' <<< "$out_on"; } \
  && ok "R10: web 킬 스위치가 verdict를 완화하면 advisory로 알린다 (양방향)" \
  || no "R10: web 킬 스위치 완화가 조용하거나, 꺼져 있을 때도 advisory가 나온다"

# R11: 유도된 이름 자리에 **남의 audit 내용**이 놓인 경우. 이름 유도는 "어느 파일을 읽을지"만
# 고정하므로 이 케이스는 통과했다(실측: floor-open의 sidecar 자리에 완료된 audit을 복사 → exit 0).
# audit이 스스로 선언하는 `payload:` 역참조만이 이걸 잡는다 — 두 템플릿과 모든 fixture가 이미
# 담고 있으면서 아무도 읽지 않던 필드다. fixture는 파일명·session_id·type이 전부 정상이라
# 역참조 말고는 red가 될 이유가 없다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-copied-audit.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit payload' <<< "$out"; } \
  && ok "R11: 유도 경로에 복사된 남의 audit 내용 → red (payload 역참조)" \
  || no "R11: 남의 audit 내용을 sidecar 자리에 복사해 통과했다"

# R12: `skepticism`에도 §5 URL 요구가 없어 kill switch로 완화되는 **단독 서브커맨드가
# 하나도 없다** — `landscape-keys`도 `skepticism`도 아니다(main()에 서브커맨드별 advisory
# 분기가 없다). 유일한 완화 지점은 `gate()` 내부 `landscape_present`(#12)뿐이고
# 그건 이미 R10이 확인한다. 여기서는 skepticism 단독 호출이 **kill switch와
# 무관**함을 확인한다 — 두 실행의 출력이 같고, 어느 쪽도 advisory를 내지 않는다.
out_off="$(DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 python3 "$SCRIPT" skepticism "$FX/interview-brief-no-landscape.md" 2>&1)"
out_on="$(python3 "$SCRIPT" skepticism "$FX/interview-brief-no-landscape.md" 2>&1)"
{ [[ "$out_off" == "$out_on" ]] && ! grep -q '완화된 것은' <<< "$out_off"; } \
  && ok "R12: skepticism 단독 호출은 더 이상 kill switch에 좌우되지 않는다 (URL 요구 삭제)" \
  || no "R12: skepticism이 여전히 kill switch로 완화되거나 침묵 완화가 남아 있다"

# R13: 같은 쌍에 대해 `gate`와 `coverage`가 같은 답을 내야 한다. `coverage`는 페어링을 건너뛰어
# gate가 거부하는 쌍을 {"failures": []}로 답했다 — 두 진입점이 같은 질문에 다른 답을 내면 느슨한
# 쪽이 거짓이다. 원장 자체가 유효한 사본이라 exit code만으로는 원인이 안 보이므로 메시지까지 본다.
out="$(python3 "$SCRIPT" coverage "$FX/interview-brief-copied-audit.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'audit pairing' <<< "$out"; } \
  && ok "R13: coverage도 mispaired audit을 거부 (gate와 동일 판정)" \
  || no "R13: coverage가 gate와 다른 답을 냈다 (mispaired audit을 clean으로 보고)"

# --- user_sourced_items 스키마 + bijection C + confirmed sentinel ---

# T3: user_sourced_items 부재 → red
python3 "$SCRIPT" gate "$FX/interview-brief-no-items.md" >/dev/null 2>&1 \
  && no "T3: user_sourced_items 부재가 통과됨" || ok "T3: user_sourced_items 부재 → red"

# T4: evidence 없음 → red
python3 "$SCRIPT" gate "$FX/interview-brief-item-no-evidence.md" >/dev/null 2>&1 \
  && no "T4: evidence 없는 항목이 통과됨" || ok "T4: evidence 없는 항목 → red"
# T4 message teeth: 이 fixture는 bijection B(§2 body ⟨S1⟩ 부재)도 같이 red를 내므로
# exit code만 보면 evidence-required 규칙 자체를 지워도 assertion이 안 걸린다(가짜 teeth).
# items의 errors 키 안에서 그 규칙 고유 메시지를 직접 찾는다.
errs="$(python3 "$SCRIPT" items "$FX/interview-brief-item-no-evidence.md" 2>/dev/null \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["errors"])')"
grep -q 'evidence missing' <<< "$errs" \
  && ok "T4: user_sourced_errors가 evidence missing을 flag (message teeth)" \
  || no "T4: evidence missing 메시지를 items.errors에서 못 찾음"

# T5: source: inferred가 리스트에 있음 → red
python3 "$SCRIPT" gate "$FX/interview-brief-item-inferred.md" >/dev/null 2>&1 \
  && no "T5: source: inferred가 통과됨 (리스트 이름과 내용 불일치)" \
  || ok "T5: source: inferred → red"
# T5 message teeth: MARKER_SOURCE는 verbatim/chosen만 반환하므로 source 값이 무엇이든
# 유효하지 않으면 bijection B도 구조적으로 같이 red를 낸다 — exit code만으론 이 규칙의
# 삭제를 못 잡는다(가짜 teeth). items.errors에서 규칙 고유 메시지를 직접 확인.
errs="$(python3 "$SCRIPT" items "$FX/interview-brief-item-inferred.md" 2>/dev/null \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["errors"])')"
grep -q "source 'inferred' not in" <<< "$errs" \
  && ok "T5: user_sourced_errors가 source 'inferred'를 flag (message teeth)" \
  || no "T5: source 'inferred' 메시지를 items.errors에서 못 찾음"

# T6: 잘못된 status / source → red ×2
python3 "$SCRIPT" gate "$FX/interview-brief-item-bad-status.md" >/dev/null 2>&1 \
  && no "T6: 잘못된 status가 통과됨" || ok "T6: 잘못된 status → red"
python3 "$SCRIPT" gate "$FX/interview-brief-item-bad-source.md" >/dev/null 2>&1 \
  && no "T6: 잘못된 source가 통과됨" || ok "T6: 잘못된 source → red"
# T6 message teeth (source만 — status는 bijection B와 충돌하지 않아 exit code로 이미 충분):
# 위 T5와 같은 이유로 source allowlist 삭제 시 exit code가 bijection B로 계속 red를 유지한다.
errs="$(python3 "$SCRIPT" items "$FX/interview-brief-item-bad-source.md" 2>/dev/null \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["errors"])')"
grep -q "source '사용자' not in" <<< "$errs" \
  && ok "T6: user_sourced_errors가 잘못된 source를 flag (message teeth)" \
  || no "T6: source '사용자' 메시지를 items.errors에서 못 찾음"

# T22: bijection C — evidence: S9인데 §6에 S9 없음 → red
python3 "$SCRIPT" gate "$FX/interview-brief-evidence-dangling.md" >/dev/null 2>&1 \
  && no "T22: dangling evidence가 통과됨 (bijection C 미집행)" \
  || ok "T22: dangling evidence → red (bijection C)"

# T14: confirmed 0건 + sentinel 없음 → red / 있음 → green
python3 "$SCRIPT" gate "$FX/interview-brief-confirmed-zero.md" >/dev/null 2>&1 \
  && no "T14: confirmed 0건 + sentinel 없음이 통과됨 (확인 게이트 우회)" \
  || ok "T14: confirmed 0건 + sentinel 없음 → red"
python3 "$SCRIPT" gate "$FX/interview-brief-confirmed-zero-sentinel.md" >/dev/null 2>&1 \
  && ok "T14: confirmed 0건 + sentinel → green" \
  || no "T14: sentinel이 있으면 통과해야 한다"

# T14/anchoring — sentinel은 **한 줄 전체**여야 한다. substring 검사였을 때, 템플릿이
# 사용법을 설명하려고 인쇄하는 주석(`#   # confirmed 0건 — …`)이 그 검사를 만족시켜
# **템플릿대로 만든 brief가 AC12를 통째로 우회**했다. 픽스처는 그 주석 블록을
# 축자로 담는다 — 템플릿이 나중에 그 문구를 다시 인쇄해도 이 락이 먼저 시끄러워진다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-template-comment-zero.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'sentinel 없음' <<< "$out"; } \
  && ok "T14/anchoring: 템플릿 안내 주석은 sentinel을 만족시키지 못한다 → red" \
  || no "T14/anchoring: 템플릿 안내 주석이 AC12를 우회했다 (substring 회귀)"
# 같은 앵커링이 **인용값 안에 숨은** 문자열도 거절한다. 그리고 이 픽스처는 statement 값 안에
# ` #`를 담으므로 인라인-주석 제거의 **따옴표 보호**도 함께 잠근다 — 보호가 없으면 값이
# `게이트는`으로 잘려 bijection B statement drift가 *추가로* 발화한다(부정 assert가 그걸 본다).
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-sentinel-in-statement.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'sentinel 없음' <<< "$out" \
    && ! grep -q 'bijection B' <<< "$out"; } \
  && ok "T14/anchoring: statement 값 안의 sentinel 문자열은 무효 + 인용값 `#` 보존" \
  || no "T14/anchoring: 인용값 안 sentinel이 인정됐거나 인용값 `#`가 잘렸다"
# 템플릿은 sentinel을 "이 블록 안에" 쓰라고 지시한다 — 들여쓰지 않은 주석 줄이 블록을
# 끊어 항목이 전부 증발하면 게이트가 "in body §2 but not in frontmatter"라는 원인과
# 어긋난 말을 한다. 파서가 주석 줄을 건너뛰므로 블록 안 선언이 정상 동작해야 한다.
python3 "$SCRIPT" gate "$FX/interview-brief-sentinel-in-block.md" >/dev/null 2>&1 \
  && ok "T14/anchoring: items 블록 *안*의 sentinel → green (주석 줄이 파싱을 안 끊음)" \
  || no "T14/anchoring: 블록 안 sentinel이 항목 파싱을 끊었다"

# T-TPL: shipping되는 템플릿 쌍은 자기 게이트를 통과해야 한다.
# 게이트가 첫 인터뷰마다 거짓 오류 벽을 내던 실제 결함이 여기서 났다 — `audit_file`은
# 인라인 주석을 떼는데 항목 필드는 안 떼서, 같은 frontmatter를 두 규칙이 반대로 읽었다.
# 템플릿을 픽스처로 복제하지 않고 **shipping 파일 자체**를 복사해 돌린다(복제본은 drift한다).
cp "$REPO_ROOT/plugins/spec-distill/templates/interview-brief-template.md" "$TMPD/tpl.md"
cp "$REPO_ROOT/plugins/spec-distill/templates/interview-audit-template.md" "$TMPD/tpl.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: tpl.audit.md|' "$TMPD/tpl.md"
# audit의 payload 역참조도 이 쌍의 실제 이름으로 맞춘다 — 템플릿은 placeholder를 싣고 출하되고,
# 그 placeholder는 어떤 실제 payload 이름과도 같지 않다(그게 정상이다).
sed -i.bak 's|^payload:.*|payload: tpl.md|' "$TMPD/tpl.audit.md"
# §2 의 `coverage-mapper <k>` 도 같은 성격의 placeholder다 — 턴이 실제 횟수로 채우는 자리이며,
# 출하본이 숫자를 이고 나가면 **게이트의 통과값을 나눠 주는 것**이 된다: dispatch 를 한 번도
# 안 한 턴이 그대로 옮겨 적으면 게이트가 조용히 통과한다(A3). 그래서 출하본에는 `<k>` 를 두고,
# 「출하 쌍이 자기 게이트를 통과한다」는 이 락의 본래 축은 **채운 합성 사본**에 대해 잰다.
# (`audit_file`·`payload` 를 이미 같은 이유로 여기서 치환하고 있다 — 새 관례가 아니다.)
sed -i.bak 's|coverage-mapper <k>|coverage-mapper 2|' "$TMPD/tpl.audit.md"
sed -i.bak 's|^- 포화 판정 <k>: .*$|- 포화 판정 1: 포화 — 최근 두 조사 새로움 없음|' "$TMPD/tpl.audit.md"
rm -f "$TMPD/tpl.md.bak" "$TMPD/tpl.audit.md.bak"
# 양성 대조 — 치환이 조용히 안 먹으면 아래 rc 단언은 「미기입 템플릿」을 재는 것이 되어
# 뒤집힌 사실을 말한다. 데이터 불릿에 숫자가 실제로 들어갔는지 «먼저» 확인한다.
grep -qE '^- .*coverage-mapper [0-9]+' "$TMPD/tpl.audit.md" \
  && ok "T-TPL(양성대조): <k> 치환이 데이터 불릿에 숫자를 넣었다 (아래 단언이 실재한다)" \
  || no "T-TPL(양성대조): <k> 치환이 안 먹었다 — 아래 통과 단언이 공허하다"
out="$(python3 "$SCRIPT" gate "$TMPD/tpl.md" 2>/dev/null)"; rc=$?
[[ $rc -eq 0 ]] \
  && ok "T-TPL: shipping 템플릿 쌍(payload+audit)이 자기 게이트를 통과" \
  || { no "T-TPL: shipping 템플릿 쌍이 자기 게이트에 걸린다"; printf '    %s\n' "$out"; }
# rc 만 보면 «어떤 통과인지»를 못 잰다. 출하 템플릿이 `coverage-mapper 0 (unavailable: …)`
# advisory 로 지나가고 있어도 rc 는 0 이라 이 락이 조용했다 — 실제로 그랬고, 그 green 을
# §2 머리 설명 산문의 예시 하나가 전부 지고 있었다. 통과의
# **종류**까지 본다: 템플릿은 mapper advisory 없이 지나가야 한다.
tpl_adv="$(PYTHONDONTWRITEBYTECODE=1 python3 -c 'import json,sys; print("\n".join(json.loads(sys.argv[1]).get("advisories", [])))' "$out" 2>/dev/null)"
tpl_adv_rc=$?
[[ $tpl_adv_rc -eq 0 ]] \
  && ok "T-TPL(양성대조): gate JSON 을 파싱했다 (아래 단언이 실재한다)" \
  || no "T-TPL(양성대조): gate 출력이 JSON 이 아니다 — 아래 advisory 단언이 공허하다"
grep -q 'coverage-mapper' <<<"$tpl_adv" \
  && { no "T-TPL: 템플릿이 coverage-mapper advisory 로 통과한다 — 데이터 줄에 숫자 계수가 없어 판정을 설명 산문이 진다"; printf '    %s\n' "$tpl_adv"; } \
  || ok "T-TPL: 템플릿이 coverage-mapper advisory 없이 통과 (데이터 줄이 판정을 진다)"

# --- bijection B (body §2 ↔ frontmatter) ---

# T8: 한쪽에만 있는 id → red ×2 (양방향)
python3 "$SCRIPT" gate "$FX/interview-brief-body-only-id.md" >/dev/null 2>&1 \
  && no "T8: body §2에만 있는 id가 통과됨" || ok "T8: body-only id → red"
python3 "$SCRIPT" gate "$FX/interview-brief-fm-only-id.md" >/dev/null 2>&1 \
  && no "T8: frontmatter에만 있는 id가 통과됨" || ok "T8: frontmatter-only id → red"

# T9: 기호↔source / status 불일치 → red ×2
python3 "$SCRIPT" gate "$FX/interview-brief-marker-mismatch.md" >/dev/null 2>&1 \
  && no "T9: 기호↔source 불일치가 통과됨 (☑ laundering)" || ok "T9: 기호↔source 불일치 → red"
python3 "$SCRIPT" gate "$FX/interview-brief-status-mismatch.md" >/dev/null 2>&1 \
  && no "T9: status 불일치가 통과됨" || ok "T9: status 불일치 → red"

# T21: statement 내용 drift → red / 공백·강조기호만 다름 → green
python3 "$SCRIPT" gate "$FX/interview-brief-statement-drift.md" >/dev/null 2>&1 \
  && no "T21: statement 내용 drift가 통과됨 (같은 라벨, 다른 제약)" \
  || ok "T21: statement 내용 drift → red"
python3 "$SCRIPT" gate "$FX/interview-brief-statement-whitespace.md" >/dev/null 2>&1 \
  && ok "T21: 공백·강조기호 차이는 정규화로 흡수 → green" \
  || no "T21: 정규화가 공백·강조 차이를 흡수해야 한다"

# T24: ⟨S<N>⟩ 불일치 / 접미 부재 → red ×2
python3 "$SCRIPT" gate "$FX/interview-brief-anchor-mismatch.md" >/dev/null 2>&1 \
  && no "T24: ⟨S<N>⟩ 불일치가 통과됨" || ok "T24: ⟨S<N>⟩ 불일치 → red"
python3 "$SCRIPT" gate "$FX/interview-brief-anchor-absent.md" >/dev/null 2>&1 \
  && no "T24: ⟨S<N>⟩ 접미 부재가 통과됨 (요약 신호 소실)" || ok "T24: ⟨S<N>⟩ 부재 → red"

# 형식 미달 §2 항목은 조용히 사라지지 않고 loud하게 red가 된다
python3 "$SCRIPT" gate "$FX/interview-brief-body-malformed.md" >/dev/null 2>&1 \
  && no "형식 미달 §2 항목이 통과됨 (silent drop)" || ok "형식 미달 §2 항목 → red (loud)"

# VS16 관용: 마커 뒤 U+FE0F(대부분의 이모지 입력 경로가 내는 변형 선택자)가 붙어도
# 정상 항목으로 파싱돼야 한다(loud로 그치지 않고 green) — BODY_ITEM_LOOSE_RE의
# 원래 취지("기호로 시작하지만 문법에 안 맞으면 loud")가 VS16 앞에서는 과잉발화였다.
python3 "$SCRIPT" gate "$FX/interview-brief-marker-vs16.md" >/dev/null 2>&1 \
  && ok "VS16 마커(☑️/🗣️)가 정상 항목으로 파싱돼 green" \
  || no "VS16 마커가 있으면 정상 항목으로 통과해야 한다 (VS16 불관용)"

# --- bijection A + §5 verdict 강화 + 표기 블록 ---

# T10: 한쪽에만 있는 ST<N> → red ×2 (양방향)
python3 "$SCRIPT" gate "$FX/interview-brief-st-orphan-payload.md" >/dev/null 2>&1 \
  && no "T10: payload만 참조하는 ST가 통과됨 (원문 없는 판정)" \
  || ok "T10: payload-only ST → red"
python3 "$SCRIPT" gate "$FX/interview-brief-st-orphan-audit.md" >/dev/null 2>&1 \
  && no "T10: audit에만 있는 ST가 통과됨 (판정 없는 steelman)" \
  || ok "T10: audit-only ST → red"
# T10 message teeth: exit code만으론 방향(direction)이 아니라 존재만 증명된다. 단
# "고유 문구가 있는지"만 보면 부족하다 — `refs - declared`를 `refs ^ declared`로
# 바꿔도 st-orphan-payload는 declared⊆refs라 값이 우연히 안 바뀌고, st-orphan-audit는
# 잘못된 방향 문구가 옳은 문구 **옆에 추가로** 붙을 뿐 옳은 문구를 안 지운다 — "문구가
# 있다"만 보면 두 경우 다 여전히 통과해버린다(직접 재현해 확인). 그래서 각 픽스처마다
# "제 방향 문구가 있다" + "반대 방향 문구는 없다"를 함께 확인해야 방향 자체가 잠긴다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-st-orphan-payload.md" 2>/dev/null)"
{ grep -q '원문 없는 판정' <<< "$out" \
    && ! grep -q '판정 없는 steelman' <<< "$out"; } \
  && ok "T10: payload-only ST → '원문 없는 판정'만 발화 (반대 방향 없음, message teeth)" \
  || no "T10: payload-only ST 메시지 방향이 틀렸거나 반대 방향이 섞여 있음"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-st-orphan-audit.md" 2>/dev/null)"
{ grep -q '판정 없는 steelman' <<< "$out" \
    && ! grep -q '원문 없는 판정' <<< "$out"; } \
  && ok "T10: audit-only ST → '판정 없는 steelman'만 발화 (반대 방향 없음, message teeth)" \
  || no "T10: audit-only ST 메시지 방향이 틀렸거나 반대 방향이 섞여 있음"

# T12 (C26): steelman 0건은 `검토 —` 기록 항목이 있어야 green. 기록이 없으면 red.
python3 "$SCRIPT" gate "$FX/interview-brief-steelman-empty.md" >/dev/null 2>&1 \
  && ok "T12: steelman 0건 + 검토 항목 1 → green" \
  || no "T12: 검토 항목이 있는 0건 payload 가 막힌다"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-steelman-empty-norecord.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'skepticism 기록 0건' <<< "$out"; } \
  && ok "T12(음성): verdict 0 + 검토 0 → red 「skepticism 기록 0건」 (AC9)" \
  || no "T12(음성): 기록 없는 0건이 통과했다 — 폐쇄 요구가 없다"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-review-record-malformed.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'malformed §5 검토 entries' <<< "$out"; } \
  && ok "T12(형식): 검토 항목에 기각 이유 없음 → red (AC11)" \
  || no "T12(형식): 네 토큰 미달 검토 항목이 통과했다"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-review-only-no-reject.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '§5 기각 항목 0건' <<< "$out"; } \
  && ok "T12(R4): 검토 1 + 기각 0 → red 「§5 기각 항목 0건」 — 검토는 기각을 대신 못 한다 (AC12)" \
  || no "T12(R4): 검토 항목이 R4 기각으로 세어졌다"

# T20 (C10/C15): 새 어휘. refined green · 옛 defended red · 보류 deferred 는 R4 로 안 센다.
python3 "$SCRIPT" gate "$FX/interview-brief-verdict-refined.md" >/dev/null 2>&1 \
  && ok "T20: verdict: refined → green (AC13)" || no "T20: refined 가 막힌다"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-verdict-defended.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'malformed §5 verdict entries' <<< "$out"; } \
  && ok "T20: 옛 토큰 defended → red no-verdict (AC13, 별칭 없음)" \
  || no "T20: defended 가 여전히 유효 토큰이다 — 별칭이 살아 있다"
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-verdict-deferred-hold.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '§5 기각 항목 0건' <<< "$out" \
    && ! grep -q 'malformed §5 verdict\|bijection A' <<< "$out"; } \
  && ok "T20: 보류 — deferred 1 + 기각 0 → red 는 R4 만 (verdict 항목·bijection A 는 정상) (AC19)" \
  || no "T20: 보류 항목이 R4 기각으로 세어졌거나 verdict 항목으로 안 읽힌다"

# T11: verdict 항목 결손 → red ×3 (no-token/short/no-st — 이 셋은 URL과 무관한 결손이다)
for v in no-token short no-st; do
  python3 "$SCRIPT" gate "$FX/interview-brief-verdict-$v.md" >/dev/null 2>&1 \
    && no "T11/$v: 결손 verdict 항목이 통과됨" || ok "T11/$v: 결손 verdict 항목 → red"
done

# T11/no-url: §5 verdict 항목에서 URL 제거는 GREEN이어야 한다(§4·§5
# URL 요구가 없다 — payload 외부 URL은 N1a가 §6 예외 하나만 두고 전면 금지하고, 그건
# 여기서 무관하다). **양성 대조 없는 GREEN-기대 assertion은 죽은 락과 구분이 안 되므로**
# (설계 §7.1), 같은 줄에서 `verdict:` 절까지 지우면 여전히 red임을 함께 확인한다 — 이번엔
# skepticism_malformed가 아니라 bijection A가 잡는다: 그 줄이 더 이상 verdict 항목으로
# 안 보이므로 audit §3의 ST1이 orphan(판정 없는 steelman)이 된다.
python3 "$SCRIPT" gate "$FX/interview-brief-verdict-no-url.md" >/dev/null 2>&1 \
  && ok "T11/no-url(양성): §5 verdict 항목에서 URL만 제거 → green (URL 요구 삭제)" \
  || no "T11/no-url(양성): URL 없는 verdict 항목이 여전히 막힌다 — URL 요구가 안 지워짐"
cp "$FX/interview-brief-verdict-no-url.md" "$TMPD/vnu.md"
cp "$FX/interview-brief-verdict-no-url.audit.md" "$TMPD/vnu.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: vnu.audit.md|' "$TMPD/vnu.md"
sed -i.bak 's| → verdict: kept — ST1| → ST1|' "$TMPD/vnu.md"
rm -f "$TMPD/vnu.md.bak"
out="$(python3 "$SCRIPT" gate "$TMPD/vnu.md" 2>/dev/null)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '판정 없는 steelman' <<< "$out"; } \
  && ok "T11/no-url(음성): 같은 줄에서 verdict: 절까지 지우면 여전히 red (bijection A)" \
  || no "T11/no-url(음성): verdict: 제거가 조용히 통과했다 — 양성만으론 죽은 락과 구분 안 됨"

# FIX4: URL 경로 조각에 우연히 낀 word-bounded ST<N>(예: `/ST9/`)는
# 실제 참조로 치지 않는다 — has_st/refs 모두 URL을 먼저 벗겨낸 뒤 계산해야 한다.
# exit code만으론 부족(bijection A가 phantom ref를 orphan으로 잡아 우연히 red가 될 수
# 있음) — skepticism 서브커맨드 출력에서 no-ST-ref 태그를 직접 확인한다(message teeth).
# 이 픽스처는 §5 에 URL 을 남겨 phantom ST9 가 살아 있게 한다(없으면 무이빨이 된다). 그 결과
# N1a(payload_url_free)도 **함께** 발화한다(의도된 결과, url-in-sec4/url-in-s1과 같은 예외 취급) — 그래서
# gate 단언은 malformed §5 verdict entries뿐 아니라 payload 외부 URL 사유로도
# red이고, 두 사유는 서로 독립적이다(하나를 mutation으로 꺼도 다른 하나가 여전히
# red를 낸다 — U3-T8 이미 N1a 단독을 확인했으므로 여기서는 skepticism 반쪽만 잰다).
skep="$(python3 "$SCRIPT" skepticism "$FX/interview-brief-verdict-st-in-url.md" 2>/dev/null)"
grep -q 'no-ST-ref' <<< "$skep" \
  && ok "FIX4: URL 안 phantom ST9는 ST 요구를 충족시키지 못함 (no-ST-ref)" \
  || no "FIX4: URL 안 ST 토큰이 ST 요구를 잘못 충족시킴"
python3 "$SCRIPT" gate "$FX/interview-brief-verdict-st-in-url.md" >/dev/null 2>&1 \
  && no "FIX4: URL 안 phantom ST9 픽스처가 게이트를 통과함" \
  || ok "FIX4: URL 안 phantom ST9 픽스처 → red"

# FIX4-bis: bijection_a_errors (skepticism.py)도 ST<N>을 찾기 전에
# URL을 벗겨낸다 — skepticism_malformed와 같은 방어를 다른 소비자에도 둔다.
# 위 FIX4의 gate 단언은 exit code만 보는데, 이 픽스처는 다른 사유(malformed
# §5 verdict entries)로도 red 라 그 URL 벗기기를 꺼도 exit code 는 같다.
# 그래서 메시지로 직접 잡는다 — phantom ST9가 "판정 없는 steelman"으로 오탐되면 안 된다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-verdict-st-in-url.md" 2>/dev/null)"
grep -q 'ST9: payload §5가 참조하지만' <<< "$out" \
  && no "FIX4-bis: bijection A가 URL 안 phantom ST9를 판정 없는 steelman으로 오탐" \
  || ok "FIX4-bis: bijection A도 URL 안 phantom ST9를 참조로 안 본다"

# T17: web kill switch 는 ST 참조 요구를 완화하지 않는다 (web과 무관한 파일-축 drift-guard).
# 「web 비활성 시 §4·§5 URL 없는 verdict 항목 → green」은 재지 않는다 — §4·§5 에 URL 요구가
# 없어 web ON 에서도 같은 픽스처가 green 이므로 kill switch 와 무관하고, 「완화가 산다」는
# 거짓 인용이 된다(다시 넣으려면 실재하는 요구를 짚어야 한다).
DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 python3 "$SCRIPT" gate "$FX/interview-brief-verdict-no-st.md" >/dev/null 2>&1 \
  && no "T17: web 비활성이 ST 참조 요구까지 완화시켰다 (과잉 완화)" \
  || ok "T17: web 비활성이어도 ST 참조는 계속 요구됨"

# T18: 출처 표기 블록 부재 / 세 기호 중 하나 누락 → red ×2
python3 "$SCRIPT" gate "$FX/interview-brief-no-attribution.md" >/dev/null 2>&1 \
  && no "T18: 표기 블록 부재가 통과됨" || ok "T18: 표기 블록 부재 → red"
python3 "$SCRIPT" gate "$FX/interview-brief-attribution-partial.md" >/dev/null 2>&1 \
  && no "T18: 기호 누락 표기 블록이 통과됨" || ok "T18: 기호 누락 표기 블록 → red"

# 분량 지표 / 150줄 트립와이어는 없다. 분량 상한이 잰 것은
# 과잉결정이 아니라 부피였고, 그 대리 지표는 §3 Open Questions를 성실히 채운 brief를
# 벌하는 방향으로 틀렸다. 재삽입 방지 락은 `test_brief_no_length_cap.sh`에 산다 —
# 여기에 부정 assertion만 남기면 트립와이어가 없는 지금은 무엇을 지워도 통과하는
# 빈 락이 되기 때문에, 블록을 고치지 않고 통째로 걷어냈다.

# --- U2-T2: audit 절 확장 + attribution 이사 --------------------------------
# 이사 후: payload §6 에 블록이 없어도 통과, audit §6 에 없으면 red.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-audit-attr-missing.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '출처 표기 블록 부재' <<< "$out"; } \
  && ok "U2-T2: audit §6 에 출처 표기 블록이 없으면 red" \
  || no "U2-T2: attribution 이사가 audit 을 대상으로 안 잡는다"

# **rc 로 판정한다. 문면 grep 의 부정형을 쓰지 않는다.** 이 이사는 실패 메시지를
# `audit §6 출처 표기 블록 부재` 로 바꾸는데, 그 문자열은 옛 문면을 **부분문자열로 포함**한다 —
# `grep -q '출처 표기 블록 부재'` 의 부정형으로 쓰면 audit 쪽 실패가 payload 쪽 실패로 오독되고,
# 반대로 문면을 더 고치면 조용히 GREEN 이 된다. 부정형 문면 앵커는 두 방향 모두로 거짓말한다.
python3 "$SCRIPT" gate "$FX/interview-brief-payload-attr-missing.md" >/dev/null 2>&1
[[ $? -eq 0 ]] \
  && ok "U2-T2: payload §6 에 블록이 없어도 게이트 통과 (검사 대상이 아니다)" \
  || { python3 "$SCRIPT" gate "$FX/interview-brief-payload-attr-missing.md" 2>&1 | head -2
       no "U2-T2: payload §6 이 여전히 attribution 검사 대상이다 (이사 실패)"; }

for sec in 6; do
  out="$(python3 "$SCRIPT" gate "$FX/interview-brief-audit-no-sec${sec}.md" 2>&1)"; rc=$?
  { [[ $rc -ne 0 ]] && grep -q 'missing audit sections' <<< "$out"; } \
    && ok "U2-T2: audit §${sec} 헤딩 제거 → red (#9)" \
    || no "U2-T2: audit §${sec} 제거가 안 잡힌다 — AUDIT_SECTIONS 확장에 이빨이 없다"
done

# --- U2-T3: N1b 원문 전량(R2) + bijection C 합집합 ----------------------------
# payload §6 은 S1~Sn 전량이다(R2 · 설계 §3-2). S2 가 payload 에 있어도 전량이면 green.
python3 "$SCRIPT" gate "$FX/interview-brief-payload-s2.md" >/dev/null 2>&1; rc=$?
[[ $rc -eq 0 ]] \
  && ok "U2-T3: payload §6 에 S1·S2 전량 + audit §6 S2 사본 → green (N1b 는 S1 만을 요구하지 않는다)" \
  || no "U2-T3: payload §6 전량이 rc=$rc — 옛 「S1 만」 등식이 남았는가"

# audit §6 의 앵커가 payload §6 에 없으면 red · 번호가 빠지면 red
n1b_case() {  # n1b_case <drop_s2|add_s4> <기대 grep> — valid 쌍의 payload §6 을 바꿔 gate 를 돈다
  cp "$FX/interview-brief-valid.md" "$TMPD/n1b-$1.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/n1b-$1.audit.md"
  python3 -I -X utf8 - "$TMPD/n1b-$1.md" "$1" <<'PY'
import pathlib, sys
p, mode = pathlib.Path(sys.argv[1]), sys.argv[2]
t = p.read_text(encoding="utf-8")
t = t.replace("audit_file: interview-brief-valid.audit.md", "audit_file: " + p.stem + ".audit.md")
s2 = '- **S2** ☑ 선택 (캐시 범위):\n  > "인증 뷰는 일단 빼고 갑시다"\n'
assert t.count(s2) == 1, "픽스처의 payload §6 S2 항목이 하나가 아니다 — 스윕을 확인하라"
if mode == "drop_s2":
    t = t.replace(s2, "")
else:  # add_s4 — S3 를 건너뛴다
    t = t.replace(s2, s2 + '- **S4** 🗣 R3 답:\n  > "번호를 건너뛴 원문"\n')
p.write_text(t, encoding="utf-8")
PY
  sed -i.bak "s|^payload:.*|payload: n1b-$1.md|" "$TMPD/n1b-$1.audit.md"; rm -f "$TMPD/n1b-$1.audit.md.bak"
  out="$(python3 "$SCRIPT" gate "$TMPD/n1b-$1.md" 2>&1)"; rc=$?
  [[ $rc -ne 0 ]] && grep -q "$2" <<< "$out"
}
n1b_case drop_s2 'audit §6 의 S2 가 payload §6 에 없다' \
  && ok "U2-T3: audit §6 의 S2 가 payload §6 에 없으면 red (N1b — payload 는 원문 전량)" \
  || no "U2-T3: audit 에만 있는 S2 가 안 잡힌다: $(printf '%s' "$out" | tail -c 300)"
n1b_case add_s4 'payload §6 의 원문 번호가 빠졌다: S3' \
  && ok "U2-T3: payload §6 번호가 S2 → S4 로 건너뛰면 red (N1b — 빠진 S3)" \
  || no "U2-T3: payload §6 번호 빠짐이 안 잡힌다: $(printf '%s' "$out" | tail -c 300)"

# 빈 §6 은 red — S1 부재가 스스로 양성이다
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-payload-empty-sec6.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'payload §6' <<< "$out"; } \
  && ok "U2-T3: payload §6 을 비우면 red (N1b — S1 부재)" \
  || no "U2-T3: 빈 payload §6 이 통과한다 — S1 부재 검사가 사라졌는가"

# 항목 0건: #5 가 공허한 유일한 상태. N1b 만이 막는다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-zero-items.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'payload §6' <<< "$out"; } \
  && ok "U2-T3: 항목 0건 + 빈 §6 → red (N1b)" \
  || no "U2-T3: 항목 0건에서 빈 §6 이 통과한다"

# 합집합: audit §6 의 S5 를 지우면 그 id 를 쓰는 항목이 dangling
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-audit-drop-s5.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'bijection C' <<< "$out"; } \
  && ok "U2-T3: audit §6 에서 앵커 삭제 → red (#5 합집합)" \
  || no "U2-T3: bijection C 가 audit 쪽을 안 본다"

# --- U3-T7: «출처키» ∀ + audit §7 키 집합 포함 ------------------------------
# #13: landscape_uncited → landscape_unkeyed 술어 교체. URL 요구는 audit으로 갔지만
# ∀(§4 항목마다 무언가 필수)는 payload에 남는다 — 이번엔 URL이 아니라 «출처키».
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-unkeyed-entry.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'unkeyed landscape' <<< "$out"; } \
  && ok "U3-T7: §4 항목 하나에 «키» 없음 → red (#13, ∀ 보존)" \
  || no "U3-T7: ∀ 가 payload 에 안 남았다"

# N2: payload §4 의 «키» 집합이 audit §7 이 선언한 집합에 포함되지 않으면 red.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-key-undeclared.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'landscape keys' <<< "$out"; } \
  && ok "U3-T7: audit §7 에 없는 키 → red (N2)" \
  || no "U3-T7: N2 가 키 집합 포함을 안 본다"

# 집합이라 중복이 접힌다 — 두 §4 항목이 같은 키, audit §7 에 1건.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-dup-key.md" 2>/dev/null)"; rc=$?
[[ $rc -eq 0 ]] && ok "U3-T7: 같은 키를 쓰는 두 항목 → GREEN (개수가 아니라 집합)" \
  || { printf '%s\n' "$out"; no "U3-T7: 중복 키가 red — 개수 결속으로 구현했는가"; }

# web-off 실제 형상(리포 픽스처 interview-brief-no-landscape.md — §4 항목 1건에 URL도
# «키»도 없음): N2(landscape_keys_declared) 가 kill switch 코드 없이도 공집합 ⊆ 무엇이든으로
# 자체 통과하는지를 **N2 하나만** 물어야 한다. 이 픽스처를 `gate`로 물으면 #13
# (landscape_unkeyed, ∀, web 무관 — 방금 위 블록이 그 요구를 확인했다)이 **같은 무키
# 항목**에서 독립적으로 발화한다 — 그리고 그 발화는 옳다: 이 fixture는 위쪽 "무인용
# landscape가 종료를 차단 (R2/AC4)" 락이 web ON에서 지금도 지키는 바로 그 red다. `gate`로
# 물으면 두 검사가 뒤섞여 N2 하나만의 속성을 잴 수 없고, 게다가 어떤 env 값을 넣어도
# #13이 항상 발화하므로 이 조합의 `gate`는 **어떤 env에서도 GREEN이 될 수 없다** — 그래서
# N2 함수를 직접 호출해 격리한다(양성 대조는 위 "key-undeclared" 블록 — N2가 실제로
# non-empty를 낼 수 있음을 이미 보였다).
n2_out="$(PYTHONPATH="$REPO_ROOT/plugins/spec-distill/scripts" python3 -c '
import sys, check_brief as cb
payload = open(sys.argv[1], encoding="utf-8").read()
audit = open(sys.argv[2], encoding="utf-8").read()
print(cb.landscape_keys_declared(payload, audit))
' "$FX/interview-brief-no-landscape.md" "$FX/interview-brief-no-landscape.audit.md" 2>&1)"
[[ "$n2_out" == "[]" ]] \
  && ok "U3-T7: web-off 실제 형상 → N2 는 공집합 ⊆ 무엇이든으로 자체 통과 (kill switch 코드 불필요)" \
  || no "U3-T7: web-off 가 red — N2 가 구조적 면제를 못 한다 ($n2_out)"

# --- U3-T8: N1a 부재 축 + §6 예외 ------------------------------------------
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-url-in-sec4.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '외부 URL' <<< "$out"; } \
  && ok "U3-T8: payload §4 에 URL → red (N1a)" || no "U3-T8: 부재 축이 안 문다"

# §6 S1 안의 URL 은 예외다 — 사용자가 자기 요청에 쓴 것이다
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-url-in-s1.md" 2>&1)"; rc=$?
[[ $rc -eq 0 ]] && ok "U3-T8: §6 S1 안의 URL → GREEN (§2.3 축 2 예외)" \
  || { printf '%s\n' "$out"; no "U3-T8: §6 예외가 없다 — L2 와 동시 만족 불가능해진다"; }

# 같은 픽스처가 verbatim 검사와도 동시 만족돼야 한다 (이 예외의 존재 이유)
python3 "$REPO_ROOT/plugins/spec-distill/scripts/check_verbatim_coverage.py" "$FX/interview-brief-url-in-s1.md" \
  "$FX/state-url-in-s1.md" "$FX/interview-brief-url-in-s1.audit.md" >/dev/null 2>&1
[[ $? -eq 0 ]] && ok "U3-T8: 같은 픽스처가 verbatim exit 0 (N1a 예외 ↔ L2 동시 만족)" \
  || no "U3-T8: N1a 예외와 L2 가 동시 만족되지 않는다 — 예외의 존재 이유가 무너졌다"

# 삭제 우회로 셋 (N1a 의 이빨은 N1a 안에 없다)
for fx in no-sec4 sec4-header-only sec5-no-entries; do
  python3 "$SCRIPT" gate "$FX/interview-brief-$fx.md" >/dev/null 2>&1
  [[ $? -ne 0 ]] && ok "U3-T8: 우회 $fx → red" || no "U3-T8: 우회 $fx 가 통과 — N1a 가 공허해진다"
done

# --- U3-T8c: N1a 의 코퍼스는 payload **전문** − §6 다 -----------
# 설계 §2.3 이 못 박은 코퍼스는 「payload 에서 §6 을 뺀 나머지」인데, 구현이
# `_body()` 위에 얹혀 있어 실제로는 **frontmatter 와 펜스까지 뺀 것**이었다.
# 벗겨진 바이트는 하류 문서에 그대로 실려 나가므로 그 벗김은 두 개의 문이었다
# (실측: 펜스 안 URL 2건 → `{"pass": true}` rc 0 / frontmatter 인라인 주석의 URL →
# 같은 방식으로 통과). §3.2 의 탈출로 표는 **삭제** 3종만 열거했고 이 둘은 없었다.
#
# 픽스처는 리포에 새로 두지 않고 `interview-brief-valid.md` 를 TMPD 에서 변형한다 —
# 변형 지점이 단언 바로 옆에 보이고, 기존 픽스처가 무엇에 기대는지 건드리지 않는다.
n1a_case() {  # $1 = TMPD 안 stem
  cp "$FX/interview-brief-valid.md" "$TMPD/$1.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/$1.audit.md"
  sed -i.bak "s|^audit_file:.*|audit_file: $1.audit.md|" "$TMPD/$1.md"; rm -f "$TMPD/$1.md.bak"
}

n1a_case urlfence
python3 - "$TMPD/urlfence.md" <<'PY'
import pathlib, re, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
m = re.search(r"(?m)^##\s+4\.\s+External Landscape[^\n]*\n", t)
assert m, "§4 헤딩 부재 — 픽스처가 바뀌었다"
p.write_text(t[:m.end()] + "\n```text\nhttps://fence.example.com/a\n```\n" + t[m.end():],
             encoding="utf-8")
PY
out="$(python3 "$SCRIPT" gate "$TMPD/urlfence.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '외부 URL' <<< "$out"; } \
  && ok "U3-T8c: 펜스 안 URL → red (코퍼스가 펜스를 벗기지 않는다)" \
  || no "U3-T8c: 펜스 안 URL 이 통과 — N1a 가 _body() 의 펜스 스트립을 물려받았다"

n1a_case urlfm
python3 - "$TMPD/urlfm.md" <<'PY'
import pathlib, re, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
t2, n = re.subn(r'(?m)^(\s*statement:\s*"[^"]*")\s*$', r"\1   # https://fm.example.com/x",
                t, count=1)
assert n == 1, "frontmatter statement 줄 부재 — 픽스처가 바뀌었다"
p.write_text(t2, encoding="utf-8")
PY
out="$(python3 "$SCRIPT" gate "$TMPD/urlfm.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '외부 URL' <<< "$out"; } \
  && ok "U3-T8c: frontmatter 주석의 URL → red (코퍼스가 frontmatter 를 벗기지 않는다)" \
  || no "U3-T8c: frontmatter URL 이 통과 — N1a 가 _body() 의 frontmatter 스트립을 물려받았다"

# §6 경계를 **펜스 밖 헤딩**으로만 찾는가. 안 그러면 위 둘을 닫으면서 같은 모양의
# 새 문을 연다 — 펜스 안에 가짜 `## 6.` 을 적으면 거기부터 다음 `## N.` 까지가
# 코퍼스에서 잘려 나간다.
n1a_case urlfakes6
python3 - "$TMPD/urlfakes6.md" <<'PY'
import pathlib, re, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
m = re.search(r"(?m)^##\s+4\.\s+External Landscape[^\n]*\n", t)
assert m, "§4 헤딩 부재 — 픽스처가 바뀌었다"
inj = "\n```text\n## 6. 사용자 원문\n```\n\n위장 경계 뒤: https://fake.example.com/x\n"
p.write_text(t[:m.end()] + inj + t[m.end():], encoding="utf-8")
PY
out="$(python3 "$SCRIPT" gate "$TMPD/urlfakes6.md" 2>&1)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q '외부 URL' <<< "$out"; } \
  && ok "U3-T8c: 펜스 안 가짜 §6 헤딩은 경계가 아니다 → red" \
  || no "U3-T8c: 펜스 안 가짜 §6 이 코퍼스를 잘라냈다 — 새 탈출로"

# 양성 대조 — 「URL 을 못 찾았다」와 「아무것도 안 읽었다」를 가른다.
# 부재 술어의 초록은 그 자체로는 증거가 아니다: 코퍼스가 빈 문자열이어도 위 세
# 단언은 전부 초록이 된다(그리고 실제 brief 는 전부 통과한다). 그래서 코퍼스의
# **구성**을 직접 단언한다 — 무엇이 들어 있고 무엇이 빠졌는지. 이름(§6 헤딩·
# frontmatter 키·펜스 토큰)은 여기 계약으로 고정하고, §6 본문 첫 줄만 픽스처에서
# 값으로 읽는다. 행 수는 리터럴 5 로 못 박는다 — 추출기가 죽으면 리포트가 비고
# while 루프가 아예 안 돌아 단언이 조용히 사라진다(F3 에서 실측된 실패형).
N1A_ERR="$(mktemp "${TMPDIR:-/tmp}/sdN1aerr.XXXXXX")"
corpus_report="$(python3 - "$SCRIPT" "$TMPD/urlfence.md" 2>"$N1A_ERR" <<'PY'
import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location("cb_n1a", sys.argv[1])
cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
raw = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
corpus = cb._payload_excluding_section6(raw)
S6 = "## 6. 사용자 원문"
tail = [ln for ln in raw.split(S6, 1)[-1].splitlines() if ln.strip()] if S6 in raw else []
s6_first = tail[0] if tail else ""


def row(cond, name):
    print(("YES\t" if cond else "NO\t") + name)


row(S6 in raw, "원본에 §6 헤딩이 있다 (제외가 공허하지 않다)")
row(S6 not in corpus, "코퍼스에서 §6 헤딩이 빠졌다")
row(bool(s6_first) and s6_first not in corpus, "코퍼스에서 §6 본문 첫 줄이 빠졌다")
row("user_sourced_items" in corpus, "코퍼스가 frontmatter 를 담는다")
row(chr(96) * 3 + "text" in corpus, "코퍼스가 펜스 블록을 담는다")
PY
)"
corpus_rc=$?
[[ "$corpus_rc" -eq 0 ]] \
  && ok "U3-T8c(양성): 코퍼스 추출기가 정상 종료했다 (rc=0)" \
  || no "U3-T8c(양성): 코퍼스 추출기가 rc=$corpus_rc 로 죽었다 — 아래 단언은 무의미하다: $(tr '\n' ' ' < "$N1A_ERR" | tail -c 200)"
n1a_rows="$(grep -cE '^(YES|NO)'$'\t' <<<"$corpus_report" || true)"
[[ "$n1a_rows" -eq 5 ]] \
  && ok "U3-T8c(양성): 구성 단언이 정확히 5행이다" \
  || no "U3-T8c(양성): 구성 단언이 5행이 아니라 $n1a_rows — 리포트가 비었거나 잘렸다(단언 소실)"
rm -f "$N1A_ERR"
while IFS=$'\t' read -r tag name; do
  case "$tag" in
    YES) ok "U3-T8c(양성): $name" ;;
    NO)  no "U3-T8c(양성): $name — 코퍼스가 설계 §2.3 과 다르다" ;;
  esac
done <<< "$corpus_report"

# sentinel 조임: web ON 에서 「생략」 한 단어만은 안 된다
python3 "$SCRIPT" gate "$FX/interview-brief-sentinel-only.md" >/dev/null 2>&1
[[ $? -ne 0 ]] && ok "U3-T8: web ON + sentinel only → red (#12 조임)" \
  || no "U3-T8: sentinel 구멍이 열려 있다 — N1a 의 공허 우회로"
DEVBREW_SPEC_DISTILL_DISABLE_WEB=1 python3 "$SCRIPT" gate "$FX/interview-brief-sentinel-only.md" >/dev/null 2>&1
[[ $? -eq 0 ]] && ok "U3-T8: web OFF + sentinel only → GREEN (정당한 degrade 를 막지 않는다)" \
  || no "U3-T8: 조임이 정당한 degrade 까지 막는다"

# U3-T8(양성/음성): _web_disabled() 를 실제로 부르는 함수가 landscape_present 하나뿐인가.
# 개수(grep -c)는 advisory 배출까지 세어 공시와 완화를 혼동하므로, 함수 본문만 도려내
# 지점을 대조한다 (양성 + 음성 짝 — 그래야 "아무것도 안 걸림"으로 통과하는 죽은 락이 아니다).
#
# **재는 대상이 두 파일에 나뉜다** — §5 검사는 scripts/skepticism.py 로 떠났다. 그래서
# `body_of` 는 파일을 인자로 받고, **추출이 비면 `no` 로 떨어진다**: 함수가 어디로 옮겨가든
# 「아무것도 재지 않은 단언」이 ✓ 로 찍히면 안 된다. 그 공허 통과가 실제로 일어났다 —
# `skepticism_malformed` 가 모듈로 이사한 뒤 `body_of` 는 빈 문자열을 냈고, 빈 입력에
# `grep -q` 는 비-0 이라 그대로 `ok` 가지로 흘러 락이 조용해졌다(스위트는 GREEN 이었다).
# 빈 본문을 fail-closed 로 만드는 이 가드가 그 재발 클래스를 닫는다.
SD_SCRIPTS="$REPO_ROOT/plugins/spec-distill/scripts"
body_of() { awk -v f="$1" '$0 ~ "^def "f"\\(" {p=1;next} p && /^def |^[A-Z_]+ = / {exit} p' "$2"; }
# web_reach <fn> <file> <yes|no> — <yes>=완화되어야 하는 그 하나, <no>=완화되면 안 되는 것
web_reach() {
  local fn="$1" file="$2" want="$3" body
  body="$(body_of "$fn" "$file")"
  if [[ -z "$body" ]]; then
    no "U3-T8: $fn 본문을 ${file##*/} 에서 못 찾았다 — 이 단언은 아무것도 재지 않았다 (함수가 옮겨갔는가)"
    return
  fi
  if grep -q '_web_disabled()' <<< "$body"; then
    if [[ "$want" == yes ]]; then
      ok "U3-T8(양성): $fn 가 _web_disabled() 를 부른다 — 완화되는 그 하나 (${file##*/})"
    else
      no "U3-T8(음성): $fn 이 여전히 _web_disabled() 로 완화된다 — 공시가 「하나」라고 말하는데 거짓"
    fi
  else
    if [[ "$want" == yes ]]; then
      no "U3-T8(양성): 조임이 사라졌다 — sentinel 구멍이 무조건 열려 있다"
    else
      ok "U3-T8(음성): $fn 은 완화되지 않는다 (${file##*/})"
    fi
  fi
}
web_reach landscape_present    "$SD_SCRIPTS/check_brief.py" yes
web_reach landscape_unkeyed    "$SD_SCRIPTS/check_brief.py" no
web_reach payload_url_free     "$SD_SCRIPTS/check_brief.py" no
web_reach skepticism_malformed "$SD_SCRIPTS/skepticism.py"  no

# ── N1c — §6 경계 유일성 ──────────────────────────────────────────
# N1a 의 코퍼스(「payload 에서 §6 을 뺀 나머지」)와 N1b 의 코퍼스(「payload §6」)는 서로의
# 여집합이다. 그래서 둘 다 **§6 이 어디부터 어디까지인지가 유일할 때만** 정의된다. 헤딩이
# 둘이면 두 검사는 「첫 번째」를 골라야 하고, 그 선택은 곧 저자가 옮길 수 있는 경계가 된다.
#
# 축은 「두 번째 §6 헤딩이 **어디에** 놓이는가」다. 값 하나만 케이스로 잡으면 락이 그 자리에만
# 이빨을 갖는다 — «펜스 안» 가짜 헤딩만 닫고 «펜스 밖»을 열어 두면 §4 꼬리 주입이
# rc 0 으로 지난다. 그래서 축의 값들을 데이터로 돌린다:
#   frontmatter · §4 꼬리(펜스 밖) · 펜스 안 · audit 파일
# **그리고 축은 하나가 아니라 둘이다.** §6 은 (시작, 종결) 두 좌표를 갖고, 시작만
# 못 박으면 종결 좌표로 같은 공격이 그대로 들어온다 — audit §6 안에 **펜스로 감싼** `## 7.` 을
# 두면 게이트는 rc 0 인데 번들의 `<<<AUDIT-VERBATIM>>>` 이 비거나 위조본으로 바뀐다.
# 그래서 종결 좌표의 값들도 같은 표에서 돈다.
# 각 값마다 **양성 짝**을 함께 돌린다 — 주입한 줄에서 `##` 만 무력화한 판본이 green 이어야
# 그 red 의 원인이 그 헤딩임이 증명된다(주입 자체가 다른 검사를 깨서 나는 red 와 구분).
N1C_ERR="$(mktemp "${TMPDIR:-/tmp}/sdN1cerr.XXXXXX")"
N1C_MANIFEST="$(python3 - "$FX" "$TMPD" 2>"$N1C_ERR" <<'PY'
import pathlib, re, sys

fx, tmpd = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
BASE_P = (fx / "interview-brief-valid.md").read_text(encoding="utf-8")
BASE_A = (fx / "interview-brief-valid.audit.md").read_text(encoding="utf-8")
HEAD = "## 6. 사용자 원문"
# 중화판: `##` 를 지워 헤딩이 아니게 만든다. 나머지 바이트는 armed 판과 같다.
DEAD = "neutralized 6. 사용자 원문"


def at_frontmatter(text, line):
    m = re.search(r"(?m)^source:[^\n]*\n", text)
    assert m, "frontmatter source 줄 부재 — 픽스처가 바뀌었다"
    return text[:m.end()] + line + "\n" + text[m.end():]


def at_section4_tail(text, line):
    m = re.search(r"(?m)^- Next\.js app-router SSR[^\n]*\n", text)
    assert m, "§4 항목 줄 부재 — 픽스처가 바뀌었다"
    return text[:m.end()] + "\n" + line + "\n" + text[m.end():]


def in_fence(text, line):
    m = re.search(r"(?m)^##\s+4\.\s+External Landscape[^\n]*\n", text)
    assert m, "§4 헤딩 부재 — 픽스처가 바뀌었다"
    return text[:m.end()] + "\n```text\n" + line + "\n```\n" + text[m.end():]


def audit_in_fence(text, line):
    i = text.index(HEAD)
    return text[:i] + "```text\n" + line + "\n```\n\n" + text[i:]


def payload_sec6_fenced_end(text, line):
    m = re.search(r"(?m)^##\s+6\.\s+사용자 원문[^\n]*\n", text)
    assert m, "payload §6 헤딩 부재 — 픽스처가 바뀌었다"
    return text[:m.end()] + "```text\n" + line + "\n```\n" + text[m.end():]


def audit_sec6_fenced_end(text, line):
    m = re.search(r"(?m)^##\s+6\.\s+사용자 원문[^\n]*\n", text)
    assert m, "audit §6 헤딩 부재 — 픽스처가 바뀌었다"
    return text[:m.end()] + "```text\n" + line + "\n```\n" + text[m.end():]


END = "## 7. 위장 종결"          # 종결 후보로 읽히는 줄
END_DEAD = "위장 아님 7. 종결"    # 같은 자리, 헤딩이 아닌 줄

# (stem, label, payload 주입기, audit 주입기, armed 줄, 중화 줄)
CASES = [
    ("n1c-fm", "시작: payload frontmatter 안", at_frontmatter, None, HEAD, DEAD),
    ("n1c-s4", "시작: payload §4 꼬리 (펜스 밖)", at_section4_tail, None, HEAD, DEAD),
    ("n1c-fence", "시작: payload §4 의 펜스 안", in_fence, None, HEAD, DEAD),
    ("n1c-audit", "시작: audit 의 펜스 안", None, audit_in_fence, HEAD, DEAD),
    ("n1c-pend", "종결: payload §6 안의 펜스 `## 7.`", payload_sec6_fenced_end, None, END, END_DEAD),
    ("n1c-aend", "종결: audit §6 안의 펜스 `## 7.`", None, audit_sec6_fenced_end, END, END_DEAD),
]
rows = []
for stem, label, pay_fn, aud_fn, armed_line, dead_line in CASES:
    for state, line in (("ARMED", armed_line), ("NEUTRAL", dead_line)):
        s = stem + "-" + state.lower()
        pay = BASE_P.replace("audit_file: interview-brief-valid.audit.md",
                             "audit_file: " + s + ".audit.md")
        aud = BASE_A.replace("interview-brief-valid.md", s + ".md")
        if pay_fn is not None:
            pay = pay_fn(pay, line)
        if aud_fn is not None:
            aud = aud_fn(aud, line)
        (tmpd / (s + ".md")).write_text(pay, encoding="utf-8")
        (tmpd / (s + ".audit.md")).write_text(aud, encoding="utf-8")
        rows.append("\t".join((s, state, label)))
print("\n".join(rows))
PY
)"
n1c_rc=$?
[[ "$n1c_rc" -eq 0 ]] \
  && ok "N1c(양성): 케이스 생성기가 정상 종료했다 (rc=0)" \
  || no "N1c(양성): 케이스 생성기가 rc=$n1c_rc 로 죽었다 — 아래 N1c 단언은 무의미하다: $(tr '\n' ' ' < "$N1C_ERR" | tail -c 200)"
rm -f "$N1C_ERR"
# 행 수는 **리터럴 12** 다 ((시작 4값 + 종결 2값) × {armed, 중화}). 생성기에서 유도하면 CASES 가 빈
# 목록이 되는 변형에서 `0 == 0` 으로 다시 공허해진다 — 피검자에서 기대값을 끌어오는 실패형.
n1c_rows="$(grep -cE '^n1c-' <<<"$N1C_MANIFEST" || true)"
[[ "$n1c_rows" -eq 12 ]] \
  && ok "N1c(양성): 케이스가 정확히 12건이다 (시작 4값 + 종결 2값, 각 × 2)" \
  || no "N1c(양성): 케이스가 12건이 아니라 $n1c_rows — 리포트가 비었거나 잘렸다(N1c 단언 소실)"
while IFS=$'\t' read -r stem state label; do
  [[ -n "${stem:-}" ]] || continue
  out="$(python3 "$SCRIPT" gate "$TMPD/$stem.md" 2>&1)"; rc=$?
  case "$state" in
    ARMED)
      { [[ $rc -ne 0 ]] && grep -q '§6 경계가 유일하게 해석되지 않는다' <<< "$out"; } \
        && ok "N1c: $label → red" \
        || no "N1c: $label 인데 그 원인으로 red 가 안 난다 — 경계를 저자가 옮길 수 있다: $out" ;;
    NEUTRAL)
      [[ $rc -eq 0 ]] \
        && ok "N1c(양성짝): $label 에서 헤딩만 무력화하면 green — red 의 원인이 그 헤딩이다" \
        || no "N1c(양성짝): $label 의 중화판이 red — 이 케이스의 red 는 §6 중복이 원인이 아니다: $out" ;;
  esac
done <<< "$N1C_MANIFEST"

# N1a 의 fail-closed 폴백 — 경계가 비유일하면 코퍼스에서 **한 글자도 빼지 않는다**.
# N1c 를 지워도 C 통로가 다시 열리지 않게 하는 두 번째 방벽이다. 부재 술어라 양성 짝을
# 함께 단언한다(중화판에서는 §6 이 실제로 빠져야 한다 — 안 빠지면 이 단언은 「아무것도
# 안 읽었다」와 구별되지 않는다).
N1CF_ERR="$(mktemp "${TMPDIR:-/tmp}/sdN1cferr.XXXXXX")"
n1c_fallback="$(python3 - "$SCRIPT" "$TMPD/n1c-s4-armed.md" "$TMPD/n1c-s4-neutral.md" 2>"$N1CF_ERR" <<'PY'
import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location("cb_n1c", sys.argv[1])
cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
armed = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
neutral = pathlib.Path(sys.argv[3]).read_text(encoding="utf-8")
print(("YES\t" if cb._payload_excluding_section6(armed) == armed else "NO\t")
      + "경계 비유일이면 N1a 코퍼스가 payload 전문 그대로다 (fail-closed)")
print(("YES\t" if len(cb._payload_excluding_section6(neutral)) < len(neutral) else "NO\t")
      + "경계 유일이면 N1a 코퍼스에서 §6 이 실제로 빠진다 (양성 짝)")
PY
)"
n1cf_rc=$?
[[ "$n1cf_rc" -eq 0 ]] \
  && ok "N1c(폴백/양성): 코퍼스 추출기가 정상 종료했다 (rc=0)" \
  || no "N1c(폴백/양성): 코퍼스 추출기가 rc=$n1cf_rc 로 죽었다: $(tr '\n' ' ' < "$N1CF_ERR" | tail -c 200)"
rm -f "$N1CF_ERR"
n1cf_rows="$(grep -cE '^(YES|NO)'$'\t' <<<"$n1c_fallback" || true)"
[[ "$n1cf_rows" -eq 2 ]] \
  && ok "N1c(폴백/양성): 단언이 정확히 2행이다" \
  || no "N1c(폴백/양성): 단언이 2행이 아니라 $n1cf_rows — 리포트가 비었거나 잘렸다"
while IFS=$'\t' read -r tag name; do
  case "$tag" in
    YES) ok "N1c(폴백): $name" ;;
    NO)  no "N1c(폴백): $name — 폴백이 사라졌다" ;;
  esac
done <<< "$n1c_fallback"

# ── N1b 의 코퍼스는 **출하되는 바이트**다 ─────────────────────────
# 결함: N1b 가 `_body()` 를 경유해 §6 을 찾았다. `_body()` 는 펜스를 벗기므로 payload §6
# **안**의 펜스에 `- **S5**` 를 적으면 앵커 집합에서 빠져 검사가 만족되는데,
# 그 줄은 payload 에 그대로 남아 번들에 실려 충실도 리뷰어에게 원문으로 나갔다(실측 rc 0).
# 축은 「앵커가 어떤 표기 안에 있는가」다 — 펜스 안 / 펜스 밖 둘 다 같은 판정이어야 한다.
# R2: payload §6 은 원문 전량이라 S5 자체는 합법일 수 있다. 여기 S5 는 audit 에 없고 S3·S4 를
# 건너뛰므로 번호 빠짐으로 red 다 — 펜스 안 S5 가 코퍼스에 안 보이면 그 red 가 사라진다.
for variant in fenced plain; do
  cp "$FX/interview-brief-valid.md" "$TMPD/n1b-$variant.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/n1b-$variant.audit.md"
  python3 - "$TMPD/n1b-$variant.md" "$variant" <<'PY'
import pathlib, sys
p, variant = pathlib.Path(sys.argv[1]), sys.argv[2]
t = p.read_text(encoding="utf-8")
t = t.replace("audit_file: interview-brief-valid.audit.md",
              "audit_file: " + p.stem + ".audit.md")
i = t.index("## 7. Next Action")
body = "- **S5** 🗣 몰래 실린 원문:\n  > \"게이트엔 안 보이고 하류엔 보인다\"\n"
blk = ("```\n" + body + "```\n") if variant == "fenced" else body
p.write_text(t[:i] + blk + t[i:], encoding="utf-8")
PY
  sed -i.bak "s|^payload:.*|payload: n1b-$variant.md|" "$TMPD/n1b-$variant.audit.md"
  rm -f "$TMPD/n1b-$variant.audit.md.bak"
  out="$(python3 "$SCRIPT" gate "$TMPD/n1b-$variant.md" 2>&1)"; rc=$?
  { [[ $rc -ne 0 ]] && grep -q "'S5'" <<< "$out"; } \
    && ok "N1b: payload §6 의 $variant 앵커 S5 → red (코퍼스가 출하 바이트다)" \
    || no "N1b: payload §6 의 $variant 앵커 S5 가 안 잡힌다 — 코퍼스가 하류보다 적게 본다: $out"
done
# 양성 짝 — 같은 펜스에서 **앵커 줄만** 빼면 green. red 의 원인이 「펜스가 있다」가 아니라
# 「§6 이 번호를 건너뛴 앵커 S5 를 준다」임을 가른다.
cp "$FX/interview-brief-valid.md" "$TMPD/n1b-noanchor.md"
cp "$FX/interview-brief-valid.audit.md" "$TMPD/n1b-noanchor.audit.md"
python3 - "$TMPD/n1b-noanchor.md" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
t = t.replace("audit_file: interview-brief-valid.audit.md",
              "audit_file: n1b-noanchor.audit.md")
i = t.index("## 7. Next Action")
p.write_text(t[:i] + "```\n앵커가 아닌 예시 줄\n```\n" + t[i:], encoding="utf-8")
PY
sed -i.bak "s|^payload:.*|payload: n1b-noanchor.md|" "$TMPD/n1b-noanchor.audit.md"
rm -f "$TMPD/n1b-noanchor.audit.md.bak"
python3 "$SCRIPT" gate "$TMPD/n1b-noanchor.md" >/dev/null 2>&1 \
  && ok "N1b(양성짝): §6 안 펜스에 앵커가 없으면 green — 펜스 자체가 red 의 원인이 아니다" \
  || no "N1b(양성짝): 앵커 없는 펜스가 red — 위 두 red 는 S5 가 원인이 아니다"

# ── 코퍼스 분리의 기계 집행 (`_body()` docstring 의 참) ─────────────
# `_body()` docstring 은 「payload §6 을 경계로 쓰는 검사(N1a·N1b)는 이 코퍼스를 쓰지
# 않는다」고 **사실을 서술한다**. 산문은 틀려도 소리를 안 내므로 호출 그래프로 집행한다.
# 셸 본문 추출기는 조용히 깨지므로 `ast` 로 판다.
#
# **양성 대조가 핵심이다**: 같은 분석기가 `_body()` 를 실제로 쓰는 함수(#13
# `landscape_unkeyed`)에서는 HIT 을 내야 한다. 안 그러면 「금지 호출을 못 찾았다」와
# 「분석기가 아무것도 안 봤다」가 구별되지 않는다.
AST_ERR="$(mktemp "${TMPDIR:-/tmp}/sdASTerr.XXXXXX")"
ast_report="$(python3 - "$SCRIPT" 2>"$AST_ERR" <<'PY'
import ast, sys

tree = ast.parse(open(sys.argv[1], encoding="utf-8").read())
funcs = {n.name: n for n in ast.walk(tree)
         if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}


def direct(name):
    node = funcs.get(name)
    if node is None:
        return None
    return {c.func.id for c in ast.walk(node)
            if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}


def reach(root):
    seen, stack = set(), [root]
    while stack:
        cur = stack.pop()
        for c in (direct(cur) or set()):
            if c not in seen:
                seen.add(c)
                stack.append(c)
    return seen


FORBIDDEN = ("_body", "_section_text")
for root in ("payload_url_free", "payload_verbatim_n1b_failures"):
    if root not in funcs:
        print("MISSING\t" + root)
        continue
    r = reach(root)
    hits = [f for f in FORBIDDEN if f in r]
    print("FORBID\t" + root + "\t" + (",".join(hits) if hits else "CLEAN"))
    print("REACH\t" + root + "\t"
          + ("YES" if "payload_section6_span" in r else "NO"))
ctrl = reach("landscape_unkeyed")
print("CTRL\t" + ("YES" if any(f in ctrl for f in FORBIDDEN) else "NO"))
PY
)"
ast_rc=$?
[[ "$ast_rc" -eq 0 ]] \
  && ok "코퍼스분리(양성): 호출그래프 분석기가 정상 종료했다 (rc=0)" \
  || no "코퍼스분리(양성): 분석기가 rc=$ast_rc 로 죽었다 — 아래 단언은 무의미하다: $(tr '\n' ' ' < "$AST_ERR" | tail -c 200)"
rm -f "$AST_ERR"
ast_rows="$(grep -cE '^(FORBID|REACH|CTRL|MISSING)'$'\t' <<<"$ast_report" || true)"
[[ "$ast_rows" -eq 5 ]] \
  && ok "코퍼스분리(양성): 리포트가 정확히 5행이다 (2 루트 × 2 + 대조 1)" \
  || no "코퍼스분리(양성): 리포트가 5행이 아니라 $ast_rows — 비었거나 잘렸다(단언 소실)"
while IFS=$'\t' read -r tag a b; do
  case "$tag" in
    MISSING) no "코퍼스분리: 함수 $a 가 없다 — 락의 대상이 사라졌다" ;;
    FORBID)  [[ "$b" == "CLEAN" ]] \
               && ok "코퍼스분리: $a 는 _body()/_section_text() 에 도달하지 않는다" \
               || no "코퍼스분리: $a 가 $b 에 도달한다 — 벗겨진 바이트를 못 보면서 하류엔 실린다 (_body docstring 이 거짓)" ;;
    REACH)   [[ "$b" == "YES" ]] \
               && ok "코퍼스분리(양성): $a 가 payload_section6_span 을 실제로 경유한다" \
               || no "코퍼스분리(양성): $a 가 공유 §6 경계를 안 쓴다 — 위 CLEAN 은 「아무것도 안 봤다」일 수 있다" ;;
    CTRL)    [[ "$a" == "YES" ]] \
               && ok "코퍼스분리(대조): 같은 분석기가 landscape_unkeyed 의 _body() 사용은 잡는다" \
               || no "코퍼스분리(대조): 분석기가 알려진 _body() 사용조차 못 잡는다 — 계측기가 고장났다" ;;
  esac
done <<< "$ast_report"

# ── §6 경계는 한 곳에서만 계산된다 ────────────────────────────────
# §6 의 시작 · 종결은 `section6.py` 하나가 계산하고, 게이트 · 번들 · 원문 완전성 검사는 그것을 부른다.
# 소비자가 각자 종결 규칙을 가지면 셋이 갈릴 수 있다 — 예: 펜스 밖 `^##\s+\d+\.` · 원문 `^##\s+\d+\.` ·
# 원문 `^##\s` 로 갈리면 audit §6 안에 펜스로 감싼 `## 7.` 하나로 게이트는 조용한데(rc 0) 번들이
# 거기서 잘린다(원문 전량 소실 / 위조본 탑재 두 형태).
#
# 시작 · 종결 좌표를 하나씩 못 박는 것으로는 다음 좌표에서 같은 일이 난다. 그래서 술어는
# **§6 은 모든 소비자에게 같은 영역으로 해석된다** 이고, 구현은 계산기 하나다. 이 락은 그
# 「하나」가 실제로 하나인지를 **소비자 목록을 손으로 적지 않고** 판다.
#
# ① 파생 — `scripts/*.py` 의 `re.compile` 문자열 리터럴을 `ast` 로 전수 수집해 「`##` 헤딩
#    마커를 실제로 소비하는」 것(프로브 매치가 end>=3)을 고른다. 주석 패턴(`^\s*#`, end==1)은
#    그 기준으로 걸러진다. 그런 패턴이 `section6.py` **밖**에 있으면 red.
# ② 계측기 대조 — 같은 탐지기를 stray 를 심은 **합성 소스**에 돌려 실제로 잡는지 본다.
#    없으면 「밖에 없다」와 「탐지기가 아무것도 안 봤다」가 구별되지 않는다.
S6_ERR="$(mktemp "${TMPDIR:-/tmp}/sdS6err.XXXXXX")"
s6_report="$(python3 - "$REPO_ROOT/plugins/spec-distill/scripts" "$REPO_ROOT/shared/settings" 2>"$S6_ERR" <<'PY'
import ast, pathlib, re, sys

PROBE = "## 6. 사용자 원문"


def heading_patterns(source: str, label: str):
    """`##` 헤딩 마커를 실제로 소비하는 `re.compile` 리터럴들."""
    out = []
    for node in ast.walk(ast.parse(source)):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "compile" and node.args
                and isinstance(node.args[0], ast.Constant)
                and isinstance(node.args[0].value, str)):
            continue
        pat = node.args[0].value
        try:
            rx = re.compile(pat, re.MULTILINE)
        except re.error:
            continue
        m = rx.match(PROBE)
        if m and m.end() >= 3:
            out.append((label, pat))
    return out


CONTROL_SRC = (
    "import re\n"
    "STRAY = re.compile(r'(?m)^##[ ]+6[.]')\n"
    "COMMENT = re.compile(r'^[ ]*#')\n"
)
ctrl = heading_patterns(CONTROL_SRC, "control")
print("CTRL\t" + ("YES" if len(ctrl) == 1 else "NO(%d)" % len(ctrl)))

# 둘째 인자는 scripts/ 에 링크로 실리는 해결자 묶음(section6 · brief_body 포함)의 정본 자리다 — 링크는 건너뛰고 정본을 읽는다.
hits = []
for f in sorted(p for d in sys.argv[1:] for p in pathlib.Path(d).glob("*.py")):
    if f.is_symlink():
        continue
    try:
        hits += heading_patterns(f.read_text(encoding="utf-8"), f.name)
    except SyntaxError as exc:
        print("PARSEFAIL\t%s\t%s" % (f.name, exc))
print("HITS\t%d" % len(hits))
for label, pat in hits:
    print(("OWNED\t" if label == "section6.py" else "STRAY\t") + label + "\t" + pat)
PY
)"
s6_rc=$?
[[ "$s6_rc" -eq 0 ]] \
  && ok "§6단일화(양성): 파생 탐지기가 정상 종료했다 (rc=0)" \
  || no "§6단일화(양성): 탐지기가 rc=$s6_rc 로 죽었다 — 아래 단언은 무의미하다: $(tr '\n' ' ' < "$S6_ERR" | tail -c 200)"
rm -f "$S6_ERR"
grep -q "^CTRL$(printf '\t')YES" <<<"$s6_report" \
  && ok "§6단일화(대조): 탐지기가 합성 stray 를 잡고 주석 패턴은 안 잡는다" \
  || no "§6단일화(대조): 탐지기가 계측을 못 한다 — 「밖에 없다」가 「안 봤다」와 구별되지 않는다"
s6_hits="$(grep '^HITS' <<<"$s6_report" | cut -f2)"
[[ "${s6_hits:-0}" -ge 3 ]] \
  && ok "§6단일화(양성): 헤딩 소비 패턴을 $s6_hits 개 찾았다 (탐지기가 실제로 읽었다)" \
  || no "§6단일화(양성): 헤딩 소비 패턴이 ${s6_hits:-0} 개 — 코퍼스를 못 읽었다(공허 통과)"
s6_stray="$(grep '^STRAY' <<<"$s6_report" || true)"
[[ -z "$s6_stray" ]] \
  && ok "§6단일화: §6 경계를 계산하는 정규식이 section6.py 밖에 없다" \
  || no "§6단일화: section6.py 밖에서 §6 경계를 다시 계산한다 — [$s6_stray] (소비자마다 다른 §6 을 갖는 상태의 재발)"
grep -q '^PARSEFAIL' <<<"$s6_report" \
  && no "§6단일화: 파싱 실패한 스크립트가 있다 — 그 파일은 이 락의 코퍼스 밖이다" \
  || ok "§6단일화: scripts/*.py 전부가 파싱됐다 (코퍼스 누락 없음)"

# ── 세 소비자가 같은 문서에서 같은 §6 을 본다 (행동 대조) ───────────────────
# 위 락이 「계산기가 하나」를 보장한다면, 이것은 그 하나가 **실제로 같은 답**을 주는지 잰다.
# 어느 답이 옳은지는 판정하지 않는다(피검자에서 기대값을 끌어오지 않는다) — 셋이 같은지만
# 본다. 다만 정상 문서의 공통 답이 비면 등식이 「셋 다 아무것도 못 봤다」로 공허해지므로,
# 그 경우를 따로 red 로 낸다.
TRI_ERR="$(mktemp "${TMPDIR:-/tmp}/sdTrierr.XXXXXX")"
tri_report="$(python3 - "$REPO_ROOT/plugins/spec-distill/scripts" "$FX" 2>"$TRI_ERR" <<'PY'
import importlib.util, pathlib, re, sys

scripts, fx = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sys.path.insert(0, str(scripts))


def load(name):
    spec = importlib.util.spec_from_file_location("tri_" + name, scripts / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cb, bb, cvc = load("check_brief"), load("build_brief_bundle"), load("check_verbatim_coverage")
base = (fx / "interview-brief-valid.audit.md").read_text(encoding="utf-8")
head = re.search(r"(?m)^##\s+6\.\s+사용자 원문[^\n]*\n", base)
assert head, "audit §6 헤딩 부재 — 픽스처가 바뀌었다"

DOCS = [
    ("normal", base),
    ("fenced-end", base[:head.end()] + "```text\n## 7. camouflage\n```\n" + base[head.end():]),
    ("fake-start", base[:head.start()] + "## 6. camouflage\n- **S9** x\n" + base[head.start():]),
]
for label, doc in DOCS:
    a = None if cb.payload_section6_span(doc) is None else sorted(cb.payload_verbatim_anchors(doc))
    b = bb.audit_verbatim(doc)
    b = None if b is None else sorted({sid for _n, sid, _r in __import__("brief_body").anchor_lines(b)[0]})
    try:
        c = sorted(cvc.parse_section6(doc, "x"))
    except Exception:
        c = None
    print("TRI\t%s\t%s\t%s" % (label, "SAME" if a == b == c else "SPLIT", a))
PY
)"
tri_rc=$?
[[ "$tri_rc" -eq 0 ]] \
  && ok "§6합치(양성): 3소비자 대조기가 정상 종료했다 (rc=0)" \
  || no "§6합치(양성): 대조기가 rc=$tri_rc 로 죽었다: $(tr '\n' ' ' < "$TRI_ERR" | tail -c 300)"
rm -f "$TRI_ERR"
tri_rows="$(grep -c '^TRI' <<<"$tri_report" || true)"
[[ "$tri_rows" -eq 3 ]] \
  && ok "§6합치(양성): 대조 행이 정확히 3이다" \
  || no "§6합치(양성): 대조 행이 3이 아니라 $tri_rows — 리포트가 비었거나 잘렸다(단언 소실)"
while IFS="$(printf '\t')" read -r _tag label verdict answer; do
  [[ -n "${label:-}" ]] || continue
  [[ "$verdict" == "SAME" ]] \
    && ok "§6합치: [$label] 세 소비자가 같은 §6 을 본다 ($answer)" \
    || no "§6합치: [$label] 소비자마다 다른 §6 을 본다 — 게이트가 축복한 것이 아닌 것이 하류로 나간다"
done <<< "$tri_report"
tri_normal="$(grep '^TRI' <<<"$tri_report" | grep 'normal' | cut -f4)"
[[ "$tri_normal" == \[*\'S*\]* ]] \
  && ok "§6합치(양성): 정상 문서의 공통 답이 비어 있지 않다 ($tri_normal)" \
  || no "§6합치(양성): 정상 문서의 공통 답이 [$tri_normal] — 등식이 공허하게 성립했다"

# ── 경계 매처의 관대함 ──────────────────────────────────────────────────────
# `## 6. 참고 자료` 같은 줄은 사람에게도 「6번 절」로 읽혀 §6 시작 후보로 남아야 한다. `START_RE` 가
# 제목까지 요구하면(예: `(?m)^##[ \t]*6\.[ \t]+사용자 원문` 으로 좁힘) 그 줄이 후보에서 빠져 「모호(red)」
# 대신 「조용한 불일치」가 난다. 후보를 펜스 안 · 밖으로만 가르는 변이(`start_candidates` 가 펜스 안
# 매치를 버리게 하는 것)는 이 제목 축을 건드리지 않는다 — 아래 짝이 없으면 위처럼 좁혀도 스위트가 그대로 통과한다.
# **양성(매치해야) + 음성(매치하면 안 됨) 짝**이라 넓히는 방향의 변이도 잡힌다.
SR_ERR="$(mktemp "${TMPDIR:-/tmp}/sdSRerr.XXXXXX")"
sr_report="$(python3 - "$REPO_ROOT/plugins/spec-distill/scripts" 2>"$SR_ERR" <<'PY'
import importlib.util, pathlib, sys
scripts = pathlib.Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("sr_section6", scripts / "section6.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
MUST = ["## 6.", "##6.", "## 6. 사용자 원문", "## 6. 참고 자료", "##  6.  아무 제목"]
MUSTNOT = ["### 6.", "## 16.", "  ## 6.", "# 6.", "## 6", "##a6."]
for s in MUST:
    print("MUST\t%s\t%s" % ("HIT" if mod.START_RE.search(s) else "MISS", s))
for s in MUSTNOT:
    print("MUSTNOT\t%s\t%s" % ("HIT" if mod.START_RE.search(s) else "MISS", s))
PY
)"
sr_rc=$?
[[ "$sr_rc" -eq 0 ]] \
  && ok "경계관대함(양성): 매처 프로브가 정상 종료했다 (rc=0)" \
  || no "경계관대함(양성): 프로브가 rc=$sr_rc 로 죽었다: $(tr '\n' ' ' < "$SR_ERR" | tail -c 200)"
rm -f "$SR_ERR"
sr_rows="$(grep -cE '^(MUST|MUSTNOT)' <<<"$sr_report" || true)"
[[ "$sr_rows" -eq 11 ]] \
  && ok "경계관대함(양성): 프로브 행이 정확히 11이다 (양성 5 + 음성 6)" \
  || no "경계관대함(양성): 프로브 행이 11이 아니라 $sr_rows — 비었거나 잘렸다(단언 소실)"
while IFS="$(printf '\t')" read -r kind got form; do
  [[ -n "${kind:-}" ]] || continue
  case "$kind$got" in
    MUSTHIT)     ok "경계관대함: START_RE 가 [$form] 를 시작 후보로 본다" ;;
    MUSTMISS)    no "경계관대함: START_RE 가 [$form] 를 놓친다 — 좁히면 「모호」가 「조용한 불일치」로 되돌아간다" ;;
    MUSTNOTMISS) ok "경계관대함: START_RE 가 [$form] 를 시작 후보로 보지 않는다" ;;
    MUSTNOTHIT)  no "경계관대함: START_RE 가 [$form] 까지 잡는다 — 넓히면 정상 문서가 모호로 red" ;;
  esac
done <<< "$sr_report"

# --- AC3: 닫힌 행의 닫힘 근거는 실재 S 앵커 (spec §2.1) ---------------------
# fixture 를 파일로 복제하지 않는다(중복 락) — 정상 쌍에서 실행 시 생성한다(T1/T2 관례).
ac3_pair() {  # $1 = stem. $TMPD/$1.md + $1.audit.md 를 정상 쌍에서 만든다.
  cp "$FX/interview-brief-valid.md" "$TMPD/$1.md"
  cp "$FX/interview-brief-valid.audit.md" "$TMPD/$1.audit.md"
  sed -i.bak "s|^audit_file:.*|audit_file: $1.audit.md|" "$TMPD/$1.md"; rm -f "$TMPD/$1.md.bak"
  sed -i.bak "s|^payload:.*|payload: $1.md|" "$TMPD/$1.audit.md"; rm -f "$TMPD/$1.audit.md.bak"
}
ac3_gate() { python3 "$SCRIPT" gate "$TMPD/$1.md" 2>/dev/null; }

# (c) 실재 S 인용 → 통과 (스윕된 정상 fixture 그대로)
ac3_pair c_ok
ac3_gate c_ok >/dev/null && ok "AC3(c): 닫힌 행이 실재 S 를 인용하면 통과" || no "AC3(c): 실재 S 인용이 통과해야 한다"

# (a) 앵커 없음 → red, 메시지에 차원명 + 'cites no'
ac3_pair a_none
sed -i.bak 's|^- floor:landscape — closed — .*$|- floor:landscape — closed — §4 Next.js SSR 인용|' "$TMPD/a_none.audit.md"; rm -f "$TMPD/a_none.audit.md.bak"
out="$(ac3_gate a_none)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'floor:landscape evidence cites no S' <<<"$out"; } \
  && ok "AC3(a): 앵커 없는 닫힌 행 → red + 차원명 메시지" || no "AC3(a): 앵커 없는 닫힌 행이 통과했거나 메시지 부재"

# (b) §6 에 없는 S 인용 → red
ac3_pair b_dangling
sed -i.bak 's|^- floor:skepticism — closed — \(.*\)$|- floor:skepticism — closed — S77 판정|' "$TMPD/b_dangling.audit.md"; rm -f "$TMPD/b_dangling.audit.md.bak"
out="$(ac3_gate b_dangling)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'floor:skepticism evidence anchor S77 not found' <<<"$out"; } \
  && ok "AC3(b): §6 에 없는 S 인용 → red" || no "AC3(b): dangling S 가 통과했거나 메시지 부재"

# (d) 우연 토큰 OQS3 는 앵커가 아니다 → red (앵커 0개로 판정)
ac3_pair d_token
sed -i.bak 's|^- floor:blind_spot — closed — .*$|- floor:blind_spot — closed — OQS3 참조|' "$TMPD/d_token.audit.md"; rm -f "$TMPD/d_token.audit.md.bak"
out="$(ac3_gate d_token)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'floor:blind_spot evidence cites no S' <<<"$out"; } \
  && ok "AC3(d): OQS3 류 우연 토큰은 앵커로 세지 않는다" || no "AC3(d): OQS3 가 앵커로 통과했다"

# derived 행과 박제 행도 대상이다
ac3_pair e_derived
sed -i.bak 's|^- derived:rendering-strategy — closed — .*$|- derived:rendering-strategy — closed — SSR/islands 선택이 축|' "$TMPD/e_derived.audit.md"; rm -f "$TMPD/e_derived.audit.md.bak"
out="$(ac3_gate e_derived)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'derived:rendering-strategy evidence cites no S' <<<"$out"; } \
  && ok "AC3: derived 닫힌 행도 앵커 필수" || no "AC3: derived 행이 앵커 없이 통과"
ac3_pair f_frozen
sed -i.bak 's|^- floor:open_questions — closed — .*$|- floor:open_questions — closed — 사용자-승인 박제(@S1) — §Open Questions 참조|' "$TMPD/f_frozen.audit.md"; rm -f "$TMPD/f_frozen.audit.md.bak"
ac3_gate f_frozen >/dev/null && ok "AC3: 박제 행 «사용자-승인 박제(@S1) — …» 통과" || no "AC3: 접두 뒤 앵커를 가진 박제 행이 red"

# mutation: 검사 함수를 무력화하면 (a) 가 통과해야 한다 — 락의 이빨 확인 (PYTHONDONTWRITEBYTECODE)
mut="$TMPD/check_brief_mut.py"
sed 's/^def coverage_anchor_failures(.*$/&\n    return []/' "$SCRIPT" > "$mut"
# 형제 모듈은 **열거가 아니라 도출**한다. `check_brief.py` 는 자기 디렉토리를 `sys.path` 에
# 넣으므로 사본에게는 $TMPD 가 그 디렉토리다 — 형제가 하나라도 빠지면 사본이 import 에서
# 죽고, 그 죽음이 「함수를 비웠는데도 red」로 읽혀 **락이 살아 있다고 오독**된다. 실측:
# upstream 이 §5 검사를 `scripts/skepticism.py` 로 떼어냈을 때 `section6.py` 만 이름으로
# 적어둔 이 줄이 정확히 그 오독을 냈다(머지 후 RED 1건). 다음 형제가 생겨도 안 깨지게
# 이름을 적지 않는다.
cp "$REPO_ROOT/plugins/spec-distill/scripts/"*.py "$TMPD/" 2>/dev/null || true
PYTHONDONTWRITEBYTECODE=1 python3 "$mut" gate "$TMPD/a_none.md" >/dev/null 2>&1 \
  && ok "AC3(mutation): 검사 함수를 비우면 (a) 가 통과 — 락이 그 함수에 걸려 있다" \
  || no "AC3(mutation): 함수를 비웠는데도 red — 판정이 다른 곳에서 나온다(락 무의미)"

# --- AC4: §2 Budget 의 coverage-mapper <k> (k>=1 게이트, 0+unavailable advisory) ---
ac3_pair m_ok
ac3_gate m_ok >/dev/null && ok "AC4: coverage-mapper 1 → 통과" || no "AC4: coverage-mapper 1 이 red"
ac3_pair m_missing
sed -i.bak '/coverage-mapper/d' "$TMPD/m_missing.audit.md"; rm -f "$TMPD/m_missing.audit.md.bak"
out="$(ac3_gate m_missing)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'coverage-mapper <k> line missing' <<<"$out"; } \
  && ok "AC4: coverage-mapper 줄 부재 → red" || no "AC4: 부재가 통과"
ac3_pair m_zero
sed -i.bak 's|coverage-mapper 1|coverage-mapper 0|' "$TMPD/m_zero.audit.md"; rm -f "$TMPD/m_zero.audit.md.bak"
out="$(ac3_gate m_zero)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'coverage-mapper 0 without unavailable reason' <<<"$out"; } \
  && ok "AC4: coverage-mapper 0 (사유 없음) → red" || no "AC4: 0 이 사유 없이 통과"
ac3_pair m_unavail
sed -i.bak 's|coverage-mapper 1|coverage-mapper 0 (unavailable: Agent 도구 부재)|' "$TMPD/m_unavail.audit.md"; rm -f "$TMPD/m_unavail.audit.md.bak"
out="$(ac3_gate m_unavail)"; rc=$?
{ [[ $rc -eq 0 ]] && grep -q '"advisories": \[.*unavailable' <<<"$out"; } \
  && ok "AC4: coverage-mapper 0 (unavailable: …) → advisory 통과, advisories 채널에 실림" \
  || no "AC4: unavailable sentinel 이 red 이거나 advisory 가 비었다"

# --- «*» 불릿 데이터 줄도 게이트가 읽는다 (좁히기 회귀 고정) ---
# `MAPPER_RE` 를 불릿 줄에 앵커하면서 불릿 문자를 `-` 단독으로 좁히면, 이 파일이
# 이미 한 번 겪은 결함이 **방향만 바꿔** 되돌아온다 — `ENTRY_BULLET_RE` 주석의 실증은 「같은 줄을
# `-` 로 쓰면 red, `*` 로 쓰면 green」(우회)이고, 여기서는 `*` 로 쓴 정당한 데이터 줄이 «없는
# 줄»로 읽혀 `coverage-mapper <k> line missing` **오탐-red** 가 난다. 형제 둘
# (`ENTRY_BULLET_RE`·`BODY_ITEM_RE`)과 같은 `[-*]` 어휘를 쓰는지 여기서 고정한다.
#
# 통과가 정답인 단언이라 모양만으로는 이빨을 알 수 없다 — **양성 대조**를 함께 둔다:
# 변형이 실제로 `*` 불릿을 만들었고 `-` 쪽 mapper 줄이 남아 있지 않은지 «먼저» 확인한다.
# (변형이 조용히 안 먹으면 아래 통과 단언은 원래 fixture 를 다시 재는 것이라 공허하다.)
ac3_pair m_star
sed -i.bak 's|^- \(agent dispatch: coverage-mapper .*\)$|* \1|' "$TMPD/m_star.audit.md"; rm -f "$TMPD/m_star.audit.md.bak"
{ grep -qE '^\* .*coverage-mapper [0-9]' "$TMPD/m_star.audit.md" \
  && ! grep -qE '^- .*coverage-mapper [0-9]' "$TMPD/m_star.audit.md"; } \
  && ok "AC4(양성대조): 변형이 mapper 줄을 «*» 불릿 하나로 바꿨다 (아래 단언이 실재한다)" \
  || no "AC4(양성대조): «*» 불릿 변형이 적용되지 않았다 — 아래 통과 단언이 공허하다"
out="$(ac3_gate m_star)"; rc=$?
{ [[ $rc -eq 0 ]] && ! grep -q 'coverage-mapper' <<<"$out"; } \
  && ok "AC4: «*» 불릿으로 쓴 §2 데이터 줄도 통과 (형제 regex 와 같은 [-*] 어휘)" \
  || { no "AC4: «*» 불릿 데이터 줄이 오탐-red — MAPPER_RE 가 [-*] 아닌 - 로 좁혀졌다"; printf '    %s\n' "$out"; }

# --- AC5: 재개방 접미 «(재개방 n회 — 사유)» 가 원장 regex 를 깨지 않는다 ---
ac3_pair r_reopen
sed -i.bak 's|^- floor:landscape — closed — \(.*\)$|- floor:landscape — closed — \1 (재개방 1회 — S1 과 충돌)|' "$TMPD/r_reopen.audit.md"; rm -f "$TMPD/r_reopen.audit.md.bak"
ac3_gate r_reopen >/dev/null && ok "AC5: 재개방 접미가 붙은 닫힌 행 통과" || no "AC5: 재개방 접미가 원장 검사를 깬다"

# --- AC3 fail-open: 읽을 수 없는 원장 행은 «해당 없음» 이 아니라 실패다 ---
# 형태 검사(`coverage_ledger_failures`)가 derived 를 `startswith("derived:")` 로만 세고,
# 앵커 검사(`coverage_anchor_failures`)는 세 부분을 요구해 매치 실패를 `continue` 로 흘리던
# 동안, **두 검사 사이**로 근거 없는 닫힘이 빠져나갔다. 실측: derived 닫힘 행에서 근거
# 필드를 통째로 지우면(`- derived:x — closed`) 게이트가 `{"pass": true}` rc=0. 같은 변이를
# floor 행에 주면 잡혔다 — **비대칭이 곧 구멍**이었다. 아래 셋이 그 비대칭을 고정한다.
#
# 이 락들은 **red 를 기대**하므로 통과가 정답인 단언과 달리 이빨이 모양으로 보인다. 다만
# 「red 이기만 하면」이 아니라 **그 행을 지목한 메시지**를 요구한다 — 아래 (h) 처럼 부수적으로
# 딸려오는 red(`derived: no derived row …`) 하나로도 rc 는 1 이 되기 때문에, rc 만 재면
# 이 락은 이름만 다른 기존 검사를 다시 재는 것이 된다.
ac3_unparseable() {  # $1 = stem, $2 = 기대 메시지 조각
  out="$(ac3_gate "$1")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF 'ledger row unparseable' <<<"$out" && grep -qF "$2" <<<"$out"; }
}

# (g) derived 닫힘 행의 «근거 필드» 삭제 → red. 이것이 controller 가 재현한 fail-open 본체다.
ac3_pair g_derived_2part
sed -i.bak 's|^- derived:rendering-strategy — closed — .*$|- derived:rendering-strategy — closed|' "$TMPD/g_derived_2part.audit.md"; rm -f "$TMPD/g_derived_2part.audit.md.bak"
grep -qxF -e '- derived:rendering-strategy — closed' "$TMPD/g_derived_2part.audit.md" \
  && ok "AC3(g 양성대조): 변형이 derived 행을 두 부분으로 줄였다" \
  || no "AC3(g 양성대조): 변형이 안 먹었다 — 아래 단언이 공허하다"
ac3_unparseable g_derived_2part 'derived:rendering-strategy — closed' \
  && ok "AC3(g): 근거 «필드» 없는 derived 닫힘 행 → red (읽을 수 없음을 지목)" \
  || { no "AC3(g): 근거 필드 없는 derived 행이 통과 — fail-open 재발"; printf '    %s\n' "$out"; }

# (h) 같은 변이를 floor 행에 → 같은 메시지로 red. 두 종류가 **대칭**인지가 이 항목의 요점이다.
ac3_pair h_floor_2part
sed -i.bak 's|^- floor:root_problem — closed — .*$|- floor:root_problem — closed|' "$TMPD/h_floor_2part.audit.md"; rm -f "$TMPD/h_floor_2part.audit.md.bak"
ac3_unparseable h_floor_2part 'floor:root_problem — closed' \
  && ok "AC3(h): 같은 변이가 floor 행에서도 같은 메시지로 red (대칭)" \
  || { no "AC3(h): floor 와 derived 의 엄격도가 다시 갈라졌다"; printf '    %s\n' "$out"; }

# (i) 이름에 em-dash 가 든 derived 닫힘 행 → red. `\s*—` 로 두면 매치 «실패» 가 아니라
# **오파싱**돼 key=`derived:rendering`·status=`strategy` 로 읽히고, 닫힌 행이 열린 행으로
# 재분류돼 앵커 요구를 통째로 벗어난다(근거에 S 가 없는데 pass).
ac3_pair i_emdash
sed -i.bak 's|^- derived:rendering-strategy — closed — .*$|- derived:rendering—strategy — closed — 앵커 없는 근거|' "$TMPD/i_emdash.audit.md"; rm -f "$TMPD/i_emdash.audit.md.bak"
ac3_unparseable i_emdash 'derived:rendering—strategy' \
  && ok "AC3(i): 이름에 em-dash 가 든 닫힘 행 → red (오파싱으로 열린 행 행세 금지)" \
  || { no "AC3(i): em-dash 이름 행이 앵커 없이 통과 — 구분자가 다시 «\\s*—» 로 느슨해졌다"; printf '    %s\n' "$out"; }

# (j) 음의 짝 — 뒤쪽 공백은 요구하지 않는다. 근거가 빈 행은 «읽을 수 없음» 이 아니라
# «evidence empty» 로 잡혀야 한다. 구분자를 양쪽 다 `\s+` 로 조이면 이 단언이 red 로 뒤집힌다.
out="$(python3 "$SCRIPT" gate "$FX/interview-brief-floor-evidence-empty.md" 2>/dev/null)"
{ grep -qF 'evidence empty' <<<"$out" && ! grep -qF 'ledger row unparseable' <<<"$out"; } \
  && ok "AC3(j): 근거 빈 행은 «evidence empty» 로 남는다 (조이기가 정당한 입력을 안 삼킨다)" \
  || { no "AC3(j): 근거 빈 행이 «읽을 수 없음» 으로 재분류됐다 — 구분자를 과하게 조였다"; printf '    %s\n' "$out"; }

# === 조사 축 (설계 2026-09-22-interview-research-specialization-design) ==========
# V2-OPT: 옵트인. `contract: v2` 가 없는 payload 는 새 술어 다섯이 전부 미발동이고 advisory 하나.
# V2-DEF: 「조사 항목」 순회 정의 — §4 전부 + §5 의 RC<n> 줄. §3 제외.
FXV="$FX/interview-brief-v2-valid.md"
v2run() {   # v2run <payload> → stdout=JSON, 전역 V2RC 에 rc
  V2OUT="$(python3 "$SCRIPT" gate "$1" 2>/dev/null)"; V2RC=$?
}

# V2-OPT-a: 기존 정상 쌍(contract 키 없음) → green + 「신 계약 미적용」 advisory
v2run "$FX/interview-brief-valid.md"
{ [[ "$V2RC" -eq 0 ]] && grep -q '신 계약 미적용 brief' <<<"$V2OUT"; } \
  && ok "V2-OPT-a: contract 없는 기존 payload 는 green + 미적용 advisory (침묵과 0 을 가른다)" \
  || no "V2-OPT-a: rc=$V2RC · advisory 부재 — 옵트인이 조용히 통과한다"

# V2-OPT-b: `contract: v2` green fixture → green + 「내부 조사 0건」 이 **아니다**(RC 를 싣는다)
[[ -f "$FXV" ]] && ok "V2 green fixture 실재" || no "V2 green fixture 부재: $FXV"
v2run "$FXV"
{ [[ "$V2RC" -eq 0 ]] && ! grep -q '신 계약 미적용 brief' <<<"$V2OUT"; } \
  && ok "V2-OPT-b: contract: v2 green fixture 는 green 이고 미적용 advisory 가 없다" \
  || no "V2-OPT-b: rc=$V2RC · 미적용 advisory 가 남았다 — 옵트인 판독이 깨졌다"
grep -q '내부 조사 0건' <<<"$V2OUT" \
  && no "V2-OPT-b: green fixture 가 RC<n> 을 싣는데 «내부 조사 0건» advisory 가 떴다" \
  || ok "V2-OPT-b: 0건 advisory 가 뜨지 않는다 (양의 짝)"

# V2-OPT-c: contract: v2 인데 RC<n> 0건 → green + 「내부 조사 0건」 advisory
cp "$FXV" "$TMPD/z.md"; cp "${FXV%.md}.audit.md" "$TMPD/z.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: z.audit.md|' "$TMPD/z.md"; rm -f "$TMPD/z.md.bak"
# audit 의 payload: 역참조도 새 파일명으로 맞춘다 — audit_pairing_errors 가 이 필드를
# payload 파일명과 대조하므로, 리네임만 하고 이 필드를 안 고치면 RC 제거와 무관한
# 「다른 인터뷰의 audit」 red 가 먼저 뜬다(이 파일에서 쌍의 이름을 바꾸는 다른 케이스와 같다).
sed -i.bak 's|^payload:.*|payload: z.md|' "$TMPD/z.audit.md"; rm -f "$TMPD/z.audit.md.bak"
python3 - "$TMPD/z.md" "$TMPD/z.audit.md" <<'PYX'
import re, sys, pathlib
# 레포 주장을 통째로 뺀다: §4·§5 의 연결에서 RC 를 지우고(웹 형태로), §3·§0 의 역참조와
# audit 의 확인 줄을 뺀다 — 「0건」 상태를 만드는 것이 목적이다. derived:internal_research
# 행은 **지우지 않고 N/A sentinel로 바꾼다** — 통째로 지우면 이 변이와 무관한 기존
# AC10(coverage_ledger_failures: derived 행 ≥1 또는 N/A sentinel 필수)이 먼저 red를
# 낸다. 새 predicate ④는 RC<n> 0건이면 derived:internal_research 요구를 미발동시킬
# 뿐 "행이 있으면 안 된다"고 말하지 않으므로, sentinel 치환이 두 계약을 동시에 만족한다.
pl = pathlib.Path(sys.argv[1]); s = pl.read_text(encoding="utf-8")
s = re.sub(r"\[RC\d+ → ", "[→ ", s)
s = re.sub(r" ?→ 근거 RC\d+", "", s)
s = re.sub(r"^- 위험 — .*RC\d+.*$\n", "", s, flags=re.M)
pl.write_text(s, encoding="utf-8")
ad = pathlib.Path(sys.argv[2]); a = ad.read_text(encoding="utf-8")
a = re.sub(r"^- 확인 RC\d+ .*$\n", "", a, flags=re.M)
a = a.replace("- derived:internal_research — closed — 내부 조사 축 (@S1)\n",
              "- derived: N/A\n")
ad.write_text(a, encoding="utf-8")
PYX
v2run "$TMPD/z.md"
{ [[ "$V2RC" -eq 0 ]] && grep -q '내부 조사 0건' <<<"$V2OUT"; } \
  && ok "V2-OPT-c: RC<n> 0건이면 green + «내부 조사 0건» advisory (∀ 는 공허 통과)" \
  || no "V2-OPT-c: rc=$V2RC — 0건이 차단됐거나 advisory 가 없다. 개수 술어가 끼어들었을 수 있다"

# V2-DEF: §3 은 순회 범위 밖 — §3 항목에 연결이 없어도 red 가 아니다.
cp "$FXV" "$TMPD/d.md"; cp "${FXV%.md}.audit.md" "$TMPD/d.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: d.audit.md|' "$TMPD/d.md"; rm -f "$TMPD/d.md.bak"
sed -i.bak 's|^payload:.*|payload: d.md|' "$TMPD/d.audit.md"; rm -f "$TMPD/d.audit.md.bak"
v2run "$TMPD/d.md"
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-DEF: §3 항목이 줄끝 연결을 갖지 않아도 green (§3 은 대상이고 출처가 아니다)" \
  || no "V2-DEF: §3 이 순회 범위에 들어갔다 — 자기지시로 술어가 공허해진다"

# V2-DEF(직접): 위 V2-DEF 는 게이트 rc(라벨)만 재고, `research_entries`의 **본문**은
# 못 본다 — v2-valid fixture 의 §3 유일 RC(`RC3`)가 §5 위험 줄에도 있어 §3 을 순회에 섞는 변이를
# 넣어도 set 기반 `payload_rc_ids`로는 §3 포함 여부가 구별되지 않는다(이 직접 대조가 없으면
# 그 변이로는 스위트 전체가 그대로 통과한다). 여기서는 `check_brief` 모듈을 직접 import 해 `research_entries`가
# 돌려주는 줄 자체를 §3·§4·§5 원본 줄 집합과 대조한다.
v2def_direct="$(PYTHONDONTWRITEBYTECODE=1 python3 - "$SCRIPT" "$FXV" <<'PY'
import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location("cb_v2def", sys.argv[1])
cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
text = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
entries = cb.research_entries(text)
sec3_lines = set(cb._entry_lines(cb._section_text(text, "3", "Open Questions")))
sec4_lines = set(cb._entry_lines(cb._section_text(text, "4", "External Landscape")))
sec5_rc_lines = {ln for ln in cb.section5_entries(text) if cb.RC_RE.search(ln)}
leaked = [ln for ln in entries if ln in sec3_lines]
print(("NO\t" if leaked else "YES\t") + "research_entries 가 §3 줄을 반환하지 않는다 (본문 검사 a)")
print(("YES\t" if sec4_lines and sec4_lines.issubset(set(entries)) else "NO\t")
      + "research_entries 가 §4 항목 줄 전부를 담는다 (양의 짝 b-1)")
print(("YES\t" if sec5_rc_lines and sec5_rc_lines.issubset(set(entries)) else "NO\t")
      + "research_entries 가 §5 의 RC<n> 보유 줄을 최소 1개 담는다 (양의 짝 b-2)")
PY
)"
v2def_rc=$?
[[ "$v2def_rc" -eq 0 ]] \
  && ok "V2-DEF(직접): 헬퍼 호출이 정상 종료했다 (rc=0)" \
  || no "V2-DEF(직접): 헬퍼 호출이 rc=$v2def_rc 로 죽었다: $v2def_direct"
v2def_rows="$(grep -cE '^(YES|NO)'$'\t' <<<"$v2def_direct" || true)"
[[ "$v2def_rows" -eq 3 ]] \
  && ok "V2-DEF(직접): 단언이 정확히 3행이다" \
  || no "V2-DEF(직접): 단언이 3행이 아니라 $v2def_rows — 출력이 비었거나 잘렸다"
while IFS=$'\t' read -r tag name; do
  case "$tag" in
    YES) ok "V2-DEF(직접): $name" ;;
    NO)  no "V2-DEF(직접): $name" ;;
  esac
done <<< "$v2def_direct"
# V2-①②③ — red/green 짝. red 는 green 에서 **한 가지만** 망가뜨려 만든다(원인 분리).
v2mut() {   # v2mut <셀> <python 변형 코드> [noop] → $TMPD/<셀>.md 를 만들고 게이트를 돌린다
  local cell="$1" code="$2" noop="${3:-}"
  cp "$FXV" "$TMPD/$cell.md"; cp "${FXV%.md}.audit.md" "$TMPD/$cell.audit.md"
  sed -i.bak "s|^audit_file:.*|audit_file: $cell.audit.md|" "$TMPD/$cell.md"; rm -f "$TMPD/$cell.md.bak"
  # 짝의 반대편도 — 빠지면 `audit_pairing_errors` 가 변이와 무관하게 먼저 red 라 rc≠0 단언이 공허해진다
  sed -i.bak "s|^payload:.*|payload: $cell.md|" "$TMPD/$cell.audit.md"; rm -f "$TMPD/$cell.audit.md.bak"
  # 계측의 양성 대조 — 변형기가 죽거나(assert) 아무것도 안 바꾸면 게이트는 원본 green fixture 를 재고,
  # green 기대 셀은 공허한 ✓ 를 낸다. 설계상 무변형인 셀만 셋째 인자 `noop` 으로 밝힌다 — 환경 변수로
  # 받으면 POSIX 모드(`sh <file>`)에서 함수 앞 접두 할당이 호출 뒤에도 남아 이후 셀의 가드를 끈다.
  local before; before="$(cat "$TMPD/$cell.md" "$TMPD/$cell.audit.md" | cksum)"
  PYTHONDONTWRITEBYTECODE=1 python3 -c "$code" "$TMPD/$cell.md" "$TMPD/$cell.audit.md"
  local mrc=$?
  if [[ "$mrc" -ne 0 ]]; then
    no "v2mut ${cell}: 변형기 실패 (rc=${mrc}) — 셀이 원본 fixture 를 재고 있다"; V2OUT=""; V2RC=99; return
  fi
  if [[ "$noop" != noop && "$(cat "$TMPD/$cell.md" "$TMPD/$cell.audit.md" | cksum)" == "$before" ]]; then
    no "v2mut ${cell}: 변형이 아무것도 바꾸지 않았다 — 셀이 공허하다"; V2OUT=""; V2RC=99; return
  fi
  V2OUT="$(python3 "$SCRIPT" gate "$TMPD/$cell.md" 2>/dev/null)"; V2RC=$?
}

# ① 연결 ∀ — §4 항목의 줄끝 연결을 지운다
v2mut nolink 'import sys,pathlib,re
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=s.replace(" [→ OQ1]\n","\n",1); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
  && ok "V2-①: §4 항목의 줄끝 연결을 지우면 red" || no "V2-①: 연결 부재가 통과됐다 (rc=$V2RC)"
grep -qE '[0-9]+건|개수' <<<"$(printf '%s' "$V2OUT" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("\n".join(x for x in d["failures"] if "연결" in x))')" \
  && no "V2-①: 차단 메시지에 개수가 들어갔다 (⟨C5⟩ — 재서 막으면 사후 장치다)" \
  || ok "V2-①: 차단 메시지에 개수가 없다"

# ① sentinel — `[→ 없음]` 은 red 가 아니다
v2mut sentinel 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=s.replace(" [→ OQ1]"," [→ 없음]",1); p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(양의 짝): [→ 없음] sentinel 은 정직한 답이고 red 가 아니다" \
  || no "V2-①: sentinel 이 red 다 — 계약의 「빈 배열 허용」과 충돌하고 필러 절 압력을 만든다 (rc=$V2RC)"

# ① 위치 — 연결이 줄 끝이 아니라 줄 중간에 있으면(뒤에 다른
# 문자가 붙으면) 여전히 red. `LINK_RE` 의 `$` 앵커가 없으면 이 fixture 가 조용히 green 이 된다.
v2mut midline 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=s.replace(" [→ OQ1]"," [→ OQ1] (메모)",1); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
  && ok "V2-①(위치): 연결 뒤에 꼬리 문자가 붙으면 줄끝이 아니므로 red (LINK_RE 의 \$ 앵커)" \
  || no "V2-①: 줄 중간 연결이 통과됐다 — \$ 앵커가 무력화됐을 수 있다 (rc=$V2RC)"

# ① 개수 무관 — 연결 누락이 4건 이상이어도 전부 red. ⟨C5⟩
# (차단 판정에 개수 술어를 두지 않는다)의 실측: 메시지의 `[:3]` 은 표시 문면만 조이고 판정은
# `if lm:` 로 여전히 개수 무관이다 — 이 단언이 없으면 「4건 넘으면 조용히 통과」로 바뀌어도
# 스위트가 못 잡는다.
# audit §7 에도 같은 키를 선언해 「landscape keys not declared」가 섞여 원인이 두 갈래로
# 안 갈리게 한다(원인 분리).
v2mut manylink 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
extra="".join(f"- 여분 항목 {i} «src{i}» — [중립] — 사유 {i}\n" for i in range(1,5))
assert s.count("## 5. 기각")==1
s=s.replace("## 5. 기각", extra+"\n## 5. 기각", 1)
p.write_text(s,encoding="utf-8")
a=pathlib.Path(sys.argv[2]); t=a.read_text(encoding="utf-8")
extra_audit="".join(f"- «src{i}» — https://example.com/src{i} — 픽스처용 선언\n" for i in range(1,5))
assert t.count("## 7. 확산 원자료\n\n")==1
t=t.replace("## 7. 확산 원자료\n\n", "## 7. 확산 원자료\n\n"+extra_audit, 1)
a.write_text(t,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
  && ok "V2-①(⟨C5⟩): 연결 누락 4건도 전부 red — 개수가 차단을 끄지 않는다" \
  || no "V2-①: 연결 누락 다건이 통과됐다 — 개수 임계가 차단에 끼어들었을 수 있다 (rc=$V2RC)"

# ⟨C5⟩(정적) — 위 동적 셀(manylink)은 4건이라는 리터럴 임계에 맞춰 만든 것이라, 다른 임계값
# (예: `>= 10`)이나 `len()` 없이 개수를 세는 형태(`sum(1 for _ in bad) > N`)에는 손이 안 닿는다.
# AST 로 다섯 술어 함수 + gate() 의 `if contract_v2(text):` 블록 본문을 직접 파싱해, `len(...)` 호출과 정수 리터럴
# 비교(`Compare` 피연산자에 int `Constant`)가 하나도 없는지 임계값과 무관하게 확인한다.
# 양성 대조 둘 — (1) 발견된 함수 이름 집합이 정확히 다섯과 같다(개명해도 공허통과 안 됨)
# (2) `contract_v2` If-노드를 실제로 찾았다 — 둘 중 하나라도 깨지면 그 사실 자체를 NO 로
# 보고한다(「개수 술어 없음」으로 오판하지 않는다).
c5static="$(PYTHONDONTWRITEBYTECODE=1 python3 - "$SCRIPT" <<'PY'
import ast, sys

path = sys.argv[1]
src = open(path, encoding="utf-8").read()
tree = ast.parse(src)

# 술어 다섯 + 판정의 일부를 쥔 헬퍼 다섯 — 결정 줄 판독 둘(선두 OQ 규칙)과 순회 정의
# 셋(무엇을 순회하는가 · ④⑤ 의 조건). 이 락은 호출 그래프를 따라가지 않으므로 이름으로 넣는다 —
# 순회 정의를 헬퍼로 옮기면 그 판정이 락 밖으로 빠진다.
TARGET_FUNCS = ("research_link_missing", "research_link_targets_missing",
                "research_backref_missing", "internal_research_dimension_failures",
                "research_confirm_missing", "_declared_decisions", "_leading_oq",
                "_research_entries_split", "research_entries", "payload_rc_ids",
                # R2 — §4 순회는 `section4_items` 가 하고(`_research_entries_split` 가 위임한다),
                # §1 · 해결 결정 술어도 항목을 순회한다. 이름으로 넣지 않으면 개수 술어가 락 밖에 숨는다.
                "section4_items", "_section4_heads", "section4_body_failures",
                "section1_provenance_failures", "resolved_decision_failures", "_decision_line")

func_nodes = {n.name: n for n in ast.walk(tree)
              if isinstance(n, ast.FunctionDef) and n.name in TARGET_FUNCS}
if set(func_nodes) != set(TARGET_FUNCS):
    print("NO\t대상 함수 이름 집합이 일치하지 않는다 (found=%s)" % sorted(func_nodes)); sys.exit(0)

gate_node = next((n for n in ast.walk(tree)
                   if isinstance(n, ast.FunctionDef) and n.name == "gate"), None)
contract_if = None
if gate_node is not None:
    for n in ast.walk(gate_node):
        if (isinstance(n, ast.If) and isinstance(n.test, ast.Call)
                and isinstance(n.test.func, ast.Name) and n.test.func.id == "contract_v2"):
            contract_if = n; break
if contract_if is None:
    print("NO\tgate() 안에서 `if contract_v2(text):` If-노드를 찾지 못했다"); sys.exit(0)

def offenders(nodes):
    out = []
    for n in nodes:
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "len":
            out.append("line %d len()" % n.lineno)
        elif isinstance(n, ast.Compare):
            for op in [n.left] + list(n.comparators):
                if isinstance(op, ast.Constant) and isinstance(op.value, int) and not isinstance(op.value, bool):
                    out.append("line %d int(%r) 비교" % (n.lineno, op.value))
    return out

groups = [(name, [node]) for name, node in sorted(func_nodes.items())]
groups.append(("gate()/contract_v2", contract_if.body))

bad = []
for name, stmts in groups:
    ns = []
    for s in stmts:
        ns.extend(ast.walk(s))
    off = offenders(ns)
    if off:
        bad.append(name + ": " + "; ".join(off))

if bad:
    print("NO\t" + " | ".join(bad))
else:
    print("YES\t술어 다섯 + 판정 헬퍼 + R2 순회 함수 + contract_v2 블록 전부 개수 술어(len 호출·정수 리터럴 비교) 없음")
PY
)"
case "$c5static" in
  YES*) ok "⟨C5⟩(정적): 다섯 술어 · 판정 헬퍼 · R2 순회 함수(§4 항목 · §1 · 해결) · 옵트인 블록에 개수 술어가 없다" ;;
  *)    no "⟨C5⟩(정적): $c5static" ;;
esac

# ② 연결 대상 실재 — §3·§0 에 없는 OQ 를 가리킨다
v2mut badtarget 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=s.replace("[→ OQ1]","[→ OQ9]",1); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'OQ9' <<<"$V2OUT"; } \
  && ok "V2-②: §3·§0 에 없는 OQ 를 가리키면 red (그 id 를 이름으로 댄다)" \
  || no "V2-②: 없는 대상이 통과됐다 (rc=$V2RC)"

# ② 상태는 보지 않는다 — 해결된 결정에 연결해도 green (L3, 의도된 한계)
v2mut resolved 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=s.replace("[RC3 → OQ1 · OQ4]","[RC3 → OQ4]",1)
s=s.replace("- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3","- OQ1: 인증 뷰의 캐시 전략")
s=s.replace("- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC3","- OQ1 [열림] — 인증 뷰의 캐시 전략")
s=s.replace("[→ OQ1]","[→ OQ4]",1); p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-②(L3): 해결된 결정에 연결해도 green — 상태를 보면 성공이 red 가 된다" \
  || no "V2-②: 상태 토큰을 검사한다 (rc=$V2RC) — R11 이 기각한 방향이다"

# ③ 역참조 ∀ — §3 의 역참조만 지운다(§0 은 남긴다). ∃ 면 이것이 통과한다.
v2mut nobackref 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
old="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3"
assert s.count(old)==1
s=s.replace(old,"- OQ1: 인증 뷰의 캐시 전략"); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '역참조' <<<"$V2OUT"; } \
  && ok "V2-③: §3 의 역참조만 지워도 red (∀ 다 — ∃ 면 §0 하나로 만족된다)" \
  || no "V2-③: ∃ 로 새 있다 — §3 역참조가 빠져도 §0 하나로 통과했다 (rc=$V2RC)"

# ③ §0 쪽도 같은 ∀
v2mut nobackref0 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
old="- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC3"
assert s.count(old)==1
s=s.replace(old,"- OQ1 [열림] — 인증 뷰의 캐시 전략"); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '역참조' <<<"$V2OUT"; } \
  && ok "V2-③: §0 의 역참조만 지워도 red (양쪽 ∀)" || no "V2-③: §0 쪽 ∀ 가 없다 (rc=$V2RC)"
# ③·② 「그 OQ<n> 줄」= 선두가 그 OQ<n> 인 항목 줄. 줄 중간의 `OQ1` 은 상호참조이지
# 그 줄의 결정이 아니다 — 어디서든 언급한 줄에 근거 id 를 요구하면 정직한 상호참조가 red 가 된다.
# 세 칸: 상호참조 줄 → green / 상호참조가 있어도 진짜 역참조 삭제 → 여전히 red / 줄 중간 언급은
# ② 의 선언이 아니다 → red.
v2mut xref 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o3="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"; o0="- OQ4 [해결 ⟨S1⟩] — 렌더링 전략 → 근거 RC3\n"
assert s.count(o3)==1 and s.count(o0)==1
s=s.replace(o3,o3+"- OQ2: 캐시 무효화 시점 (OQ1 이 정해진 뒤에 논의)\n")
s=s.replace(o0,o0+"- OQ2 [열림] — 캐시 무효화 시점 (OQ1 이 정해진 뒤에 논의)\n")
p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-③(선두 OQ): §3·§0 의 상호참조 줄(줄 중간 OQ1)은 근거 id 를 요구받지 않는다 — green" \
  || { no "V2-③(선두 OQ): 정직한 상호참조가 red 다 — 줄 중간 언급을 그 결정의 줄로 읽는다 (rc=$V2RC)"; printf '    %s\n' "$V2OUT"; }
v2mut xrefdel 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o3="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o3)==1
s=s.replace(o3,"- OQ1: 인증 뷰의 캐시 전략\n- OQ2: 캐시 무효화 시점 (OQ1 이 정해진 뒤에 논의)\n")
p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '§3 의 OQ1 줄이 근거 RC3' <<<"$V2OUT"; } \
  && ok "V2-③(선두 OQ): 상호참조가 있어도 §3 의 진짜 역참조를 지우면 여전히 red" \
  || no "V2-③(선두 OQ): 진짜 역참조 삭제가 통과됐다 — 선두 규칙이 검사를 느슨하게 했다 (rc=$V2RC)"
v2mut xrefdecl 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o3="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o3)==1 and s.count("[→ OQ1]")==1
s=s.replace(o3,o3+"- OQ2: 캐시 무효화 시점 (OQ9 와 견줄 것)\n").replace("[→ OQ1]","[→ OQ9]")
p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'OQ9 가 payload' <<<"$V2OUT"; } \
  && ok "V2-②(선두 OQ): 줄 중간의 OQ9 언급은 결정 선언이 아니다 — 그것을 가리키는 연결은 red" \
  || no "V2-②(선두 OQ): 줄 중간 언급이 결정을 선언했다 (rc=$V2RC)"

# 회귀 — 선두 OQ 판정은 강조 표기(`**OQ1**`)된 줄도 선두로 읽는다. `LEADING_OQ_RE` 는
# `.match()` 로 쓰이므로 선두의 강조 마커(`*` · `_` · `` ` ``)를 먼저 건너뛰는 꼴이다 — 건너뛰지
# 않으면 줄이 `*`로 시작할 때 위치 0에서 매치가 실패해 `_leading_oq`가 None을 낸다. 그러면
# §3 을 `- **OQ1**: …`로 쓰는 brief(실례:
# `docs/archive/interview/2026-07-26-qg-impact-driven-qa-runtime-interview.md:155`)에서
# ③의 forward 순회가 그 줄을 건너뛰어 `→ 근거 RC3`를 지워도 green이 되고,
# §0·§3 이 둘 다 강조돼 있으면 `_declared_decisions`가 OQ1을 못 찾아 ②가
# 거짓 「결정 목록에 없다」red를 낸다. 건너뛰는 것은 선두의 강조 마커뿐이라
# 줄 중간 상호참조(xref 셀)는 여전히 선두가 아니다.
v2mut boldnobackref 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
old="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(old)==1
s=s.replace(old,"- **OQ1**: 인증 뷰의 캐시 전략\n")
p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '§3 의 OQ1 줄이 근거 RC3' <<<"$V2OUT"; } \
  && ok "V2-③(회귀): §3 의 OQ1 이 \`**OQ1**\`로 강조돼도 선두로 읽혀 역참조 삭제가 여전히 red" \
  || no "V2-③(회귀): 강조된 OQ1 줄의 역참조 삭제가 통과됐다 — 선두 판정이 강조 표기를 못 읽는다 (rc=$V2RC)"

v2mut boldboth 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o3="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3"; o0="- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC3"
assert s.count(o3)==1 and s.count(o0)==1
s=s.replace(o3,"- **OQ1**: 인증 뷰의 캐시 전략 → 근거 RC3")
s=s.replace(o0,"- **OQ1** [열림] — 인증 뷰의 캐시 전략 → 근거 RC3")
p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-②(회귀): §0·§3 의 OQ1 이 둘 다 강조돼도 green — 강조가 결정 목록 판독을 흐리지 않는다" \
  || { no "V2-②(회귀): 강조된 OQ1 이 결정 목록에서 사라져 거짓 red 다 (rc=$V2RC)"; printf '    %s\n' "$V2OUT"; }

# 레포 실측 모양 — 위 archive 파일이 실제로 쓰는 형식은 id 와 제목을 함께 강조한
# `- **OQ1 — 제목** → 근거 RC3`(em dash 가 강조 안에 있다). 역참조가 있으면 green, 지우면
# 여전히 §3 OQ1 을 이름으로 댄 red 여야 한다.
v2mut archiveshape 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
old="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(old)==1
s=s.replace(old,"- **OQ1 — 인증 뷰의 캐시 전략** → 근거 RC3\n")
p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-③(레포 실측 모양): \`- **OQ1 — 제목** → 근거 RC3\` 형식이 green" \
  || { no "V2-③(레포 실측 모양): 실측 형식이 red 다 (rc=$V2RC)"; printf '    %s\n' "$V2OUT"; }

v2mut archiveshapedel 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
old="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(old)==1
s=s.replace(old,"- **OQ1 — 인증 뷰의 캐시 전략**\n")
p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '§3 의 OQ1 줄이 근거 RC3' <<<"$V2OUT"; } \
  && ok "V2-③(레포 실측 모양): 같은 형식에서 역참조를 지우면 §3 OQ1 을 이름으로 댄 red" \
  || no "V2-③(레포 실측 모양): 역참조 삭제가 통과됐다 (rc=$V2RC)"

# 넷째 형식 `[RC<n> → 없음]` — 닿는 결정이 없는 **레포** 주장도 연결 안에 RC 를 싣는다.
# `[→ 없음]` 으로만 쓰면 RC 리터럴이 줄에서 사라질 수 있고 ④⑤ 가 그 주장을 못 본다. green fixture 의
# §5 에 `[RC5 → 없음]` 줄이 있다 — 그 형식이 ① 을 통과하고(위 V2-OPT-b), 그 RC5 가 ⑤ 의 순회에 든다.
v2mut rcnone 'import sys,pathlib,re
p=pathlib.Path(sys.argv[1]); assert p.read_text(encoding="utf-8").count("[RC5 → 없음]")==1
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
assert len(re.findall(r"^- 확인 RC5 .*$\n",s,flags=re.M))==1
a.write_text(re.sub(r"^- 확인 RC5 .*$\n","",s,flags=re.M),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'RC5' <<<"$V2OUT"; } \
  && ok "V2-①(넷째 형식): [RC5 → 없음] 줄의 RC5 가 확인 줄 ∀ 의 순회에 든다 — 확인 줄을 지우면 red" \
  || no "V2-①(넷째 형식): [RC<n> → 없음] 의 RC 가 순회 밖이다 (rc=$V2RC)"
# ③ 의 반대 방향 — §3·§0 이 가리키는 RC 는 조사 항목(§4·§5)에 실재해야 한다.
v2mut dangling 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o3="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"; o0="- OQ4 [해결 ⟨S1⟩] — 렌더링 전략 → 근거 RC3\n"
assert s.count(o3)==1 and s.count(o0)==1 and "RC9" not in s
s=s.replace(o3,o3+"- OQ2: 세션 저장소 → 근거 RC9\n").replace(o0,o0+"- OQ2 [열림] — 세션 저장소 → 근거 RC9\n")
p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'RC9 가 조사 항목' <<<"$V2OUT"; } \
  && ok "V2-③(역방향): §3·§0 이 조사 항목에 없는 RC9 를 가리키면 red (그 id 를 이름으로 댄다)" \
  || no "V2-③(역방향): 출처 없는 역참조가 통과됐다 (rc=$V2RC)"
msg_verdict="$(printf '%s' "$V2OUT" | python3 -c 'import json,re,sys
d=json.load(sys.stdin)
msgs=[x for x in d["failures"] if "역참조" in x]
print("CLEAN" if msgs and not any(re.search(r"[0-9]+건|[0-9]+개", m) for m in msgs) else "BAD")')" && [ "$msg_verdict" = CLEAN ] \
  && ok "V2-③(역방향): 차단 메시지에 개수가 없다 (⟨C5⟩)" || no "V2-③(역방향): 메시지가 없거나 개수가 들어갔다 (⟨C5⟩)"
# V2-④ — 이름 정확 일치 derived + closed. **red 가 셋** 필요하다: 행 부재 · 이름 다름 · open.
# `- derived:unrelated-ui — open — ` 한 줄이 요구를 채우면 안 된다 — 이름과 상태를 따로 잰다.
v2mut d4a 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
old="- derived:internal_research — closed — 내부 조사 축 (@S1)\n"
assert s.count(old)==1
a.write_text(s.replace(old,""),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'derived:internal_research' <<<"$V2OUT"; } \
  && ok "V2-④ red1: 행 부재 → red (이름을 댄다)" || no "V2-④ red1: 행 부재가 통과됐다 (rc=$V2RC)"

v2mut d4b 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
a.write_text(s.replace("derived:internal_research —","derived:internal_research_apparatus —",1),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'derived:internal_research' <<<"$V2OUT"; } \
  && ok "V2-④ red2: 이름이 다르면 red (접두 일치가 아니다 — _apparatus 로 갈음되지 않는다)" \
  || no "V2-④ red2: 접두 일치로 갈음됐다 (rc=$V2RC) — 무관한 차원이 요구를 채운다"

v2mut d4c 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
a.write_text(s.replace("derived:internal_research — closed —","derived:internal_research — open —",1),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'closed' <<<"$V2OUT"; } \
  && ok "V2-④ red3: 상태가 open 이면 red" || no "V2-④ red3: open 행이 통과됐다 (rc=$V2RC)"

# 양의 짝 — RC<n> 0건이면 요구가 미발동이라 `derived: N/A` sentinel 로 통과한다.
v2mut d4d 'import sys,pathlib,re
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
s=re.sub(r"\[RC\d+ → ","[→ ",s); s=re.sub(r" ?→ 근거 RC\d+","",s)
s=re.sub(r"^- 위험 — .*RC\d+.*$\n","",s,flags=re.M); p.write_text(s,encoding="utf-8")
a=pathlib.Path(sys.argv[2]); q=a.read_text(encoding="utf-8")
q=re.sub(r"^- 확인 RC\d+ .*$\n","",q,flags=re.M)
q=q.replace("- derived:internal_research — closed — 내부 조사 축 (@S1)","- derived: N/A")
a.write_text(q,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-④(양의 짝): RC<n> 0건이면 derived: N/A sentinel 로 통과 (조건부 발동)" \
  || no "V2-④: 0건인데 derived 행을 요구했다 (rc=$V2RC) — 기존 픽스처 전량이 red 가 된다"

# 차단 메시지에 개수가 없다 (⟨C5⟩)
v2mut d4e 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
a.write_text(s.replace("- derived:internal_research — closed — 내부 조사 축 (@S1)\n",""),encoding="utf-8")'
msg_verdict="$(printf '%s' "$V2OUT" | python3 -c 'import json,sys
d=json.load(sys.stdin)
msgs=[x for x in d["failures"] if "internal_research" in x]
import re
print("HASCOUNT" if any(re.search(r"[0-9]+건|[0-9]+개", m) for m in msgs) else "CLEAN")')" && [ "$msg_verdict" = CLEAN ] \
  && ok "V2-④: 차단 메시지에 개수가 없다" || no "V2-④: 차단 메시지에 개수가 들어갔다 (⟨C5⟩)"
# V2-⑤ — 확인 줄 ∀. payload 의 모든 RC<n> 마다 audit §5 에 `확인 RC<n> — {확인|반증|미확인} — …`.
v2mut c5a 'import sys,pathlib,re
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
s=re.sub(r"^- 확인 RC3 .*$\n","",s,flags=re.M); a.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'RC3' <<<"$V2OUT"; } \
  && ok "V2-⑤ red: 확인 줄을 지우면 red (그 id 를 이름으로 댄다)" || no "V2-⑤: 확인 줄 부재가 통과됐다 (rc=$V2RC)"

# 판정 어휘 밖의 줄은 확인 줄이 아니다 — 모양만 비슷한 줄로 만족되지 않는다.
v2mut c5b 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
a.write_text(s.replace("- 확인 RC3 — 확인 —","- 확인 RC3 — 아마도 —",1),encoding="utf-8")'
[[ "$V2RC" -ne 0 ]] \
  && ok "V2-⑤: 판정 어휘 밖({확인|반증|미확인})이면 red" || no "V2-⑤: 어휘 밖 판정이 통과됐다 (rc=$V2RC)"

# 사유가 빈 줄은 확인 줄이 아니다.
v2mut c5c 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8")
i=s.index("- 확인 RC3 "); j=s.index("\n",i)
a.write_text(s[:i]+"- 확인 RC3 — 확인 — "+s[j:],encoding="utf-8")'
[[ "$V2RC" -ne 0 ]] \
  && ok "V2-⑤: 사유가 빈 확인 줄은 red (형태만 갖춘 줄로 만족되지 않는다)" || no "V2-⑤: 빈 사유가 통과됐다 (rc=$V2RC)"

# 양의 짝 — 반증·미확인 판정도 확인 줄로 인정된다(라벨은 보이고 조용히 흡수되지 않는다).
for verdict in 반증 미확인; do
  v2mut "c5_$verdict" "import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding='utf-8')
a.write_text(s.replace('- 확인 RC3 — 확인 —','- 확인 RC3 — $verdict —',1),encoding='utf-8')"
  [[ "$V2RC" -eq 0 ]] \
    && ok "V2-⑤(양의 짝): 판정 «${verdict}» 도 확인 줄로 인정된다" \
    || no "V2-⑤: «${verdict}» 이 red 다 — 미확인을 조용히 흡수하라는 압력이 된다 (rc=$V2RC)"
done

# 웹 주장은 대상이 아니다 — 확인 줄을 요구받지 않는다(N2 가 audit §7 결속을 이미 본다).
v2mut c5web 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
assert "[→ OQ1]" in s; p.write_text(s,encoding="utf-8")' noop
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-⑤: 웹 항목(「[→ OQ<n>]」)은 확인 줄을 요구받지 않는다" || no "V2-⑤: 웹 항목에 확인 줄을 요구했다 (rc=$V2RC)"

# id 경계. `RC1` 이 `RC12` 안에서 맞으면 ③ 의 ∀ 가 접두 충돌로 만족된다(부분 문자열 비교).
# RC3 → OQ1 을 두고, §0·§3 의 OQ1 줄이 RC30 만 가리키게 한다 — RC30 은 §5 에 출처가 있어 역방향 검사는
# 조용하다. 오직 순방향의 토큰 비교만이 이 red 를 낸다.
v2mut rcprefix 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
for o,n in (("- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC3\n","- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC30\n"),
            ("- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n","- OQ1: 인증 뷰의 캐시 전략 → 근거 RC30\n")):
    assert s.count(o)==1,o; s=s.replace(o,n)
o="## 6. 사용자 원문\n"; assert s.count(o)==1
s=s.replace(o,"- 위험 — 실패 양식 | 추가 주장 — RC30 (plugins/spec-distill/scripts/check_brief.py#gate) [RC30 → OQ4]\n\n"+o)
p.write_text(s,encoding="utf-8")
a=pathlib.Path(sys.argv[2]); q=a.read_text(encoding="utf-8"); o="- 확인 RC5 "; assert q.count(o)==1
a.write_text(q.replace(o,"- 확인 RC30 — 확인 — check_brief.py#gate 에 있다\n"+o),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'OQ1 줄이 근거 RC3 를' <<<"$V2OUT"; } \
  && ok "V2-③(id 경계): RC30 만 가리키는 OQ1 줄은 RC3 역참조가 아니다 — red" \
  || no "V2-③(id 경계): RC30 이 RC3 역참조를 만족시켰다 (rc=$V2RC) — 부분 문자열 비교"

# 양의 짝 — 한국어 조사가 붙은 id(`RC3에`)는 그 id 다. `\b` 경계였다면 한글이 `\w` 라 못 읽어 거짓 red.
v2mut rcparticle 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- OQ1: 인증 뷰의 캐시 전략 — RC3에 따르면 캐시가 이미 있다\n"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-③(id 경계·양의 짝): 조사가 붙은 「RC3에」도 RC3 역참조다 — green" \
  || no "V2-③(id 경계): 조사가 붙은 id 를 못 읽었다 (rc=$V2RC) — 정직한 역참조가 red"

# 레포 주장(`RC<n>` 을 실은 줄)이 웹 형식 연결을 달면 ③ 의 요구가 통째로 빠진다.
# 연결을 `[→ …]` 로 바꾸고 역참조를 전부 지운다 — ① 이 그 줄을 연결 없음으로 세야 한다.
# 역참조 줄은 넷이다(§0 · §3 의 OQ1 · OQ4) — 해결한 OQ4 도 §3 에 남는다(R2 · N22). 아래 셀들도 같은 수를 센다.
v2mut repoweblink 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o="[RC3 → OQ1 · OQ4]"; assert s.count(o)==1; s=s.replace(o,"[→ OQ1 · OQ4]")
assert s.count(" → 근거 RC3")==4; s=s.replace(" → 근거 RC3",""); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -q 'RC3' <<<"$V2OUT"; } \
  && ok "V2-①(레포 형식): RC 를 실은 줄의 웹 형식 연결은 연결이 아니다 — red" \
  || no "V2-①(레포 형식): 레포 주장이 웹 형식 연결로 역참조 ∀ 를 피했다 (rc=$V2RC)"

# ① 의 순회가 §5 의 RC 줄까지 닿는다. 기존 ① 셀은 전부 §4 만 건드려, 순회를 §4 로 좁히는
# 변이가 살아남았다. 레포 주장은 템플릿상 §5 에 있으므로 이것이 주 생산 경로다.
v2mut sec5nolink 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" [RC5 → 없음]\n"
assert s.count(o)==1; p.write_text(s.replace(o,"\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -q 'RC5' <<<"$V2OUT"; } \
  && ok "V2-①(§5): §5 레포 주장 줄의 연결을 지우면 red" \
  || no "V2-①(§5): §5 줄의 연결 부재가 통과됐다 (rc=$V2RC) — ① 이 §4 만 순회한다"

# ⟨C5⟩ 동적 짝: 연결 누락이 1·5·12 건 어느 쪽이어도 red. 정적 AST 락은 `len()` 과 정수 비교만
# 보므로 슬라이스 truthiness(`lm and not lm[4:]`) 같은 임계를 못 본다 — 개수를 여럿 흔드는 것이 그 짝이다.
for n in 1 5 12; do
  v2mut "many$n" "import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding='utf-8'); o='## 5. 기각 · Blind Spots\n'; assert s.count(o)==1
extra=''.join('- 연결 없는 주장 %d «nextjs-docs» — [중립] — 연결을 잊었다\n' % i for i in range($n))
s=s.replace('- 부분 하이드레이션 «islands» — [중립] — 이 결정과 무관 [→ 없음]\n','- 부분 하이드레이션 «islands» — [중립] — 이 결정과 무관 [→ 없음]\n'+extra,1)
p.write_text(s,encoding='utf-8')"
  { [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
    && ok "V2-①(⟨C5⟩ 동적): 연결 누락 ${n}건도 red" \
    || no "V2-①(⟨C5⟩ 동적): 연결 누락 ${n}건이 통과됐다 (rc=$V2RC) — 개수 임계가 들어갔다"
  # 메시지 문면 — 모양을 열거하지 않고 도출한다(개수 낱말 denylist 는 「9 건」·「총 12줄」·괄호 안 접미를
  # 못 봤다). ① 메시지는 「<머리>): <인용 줄 목록>」 이고, 목록은 `- ` 로 시작하는 문자열의 list 여야 하며
  # (원소로 끼운 개수를 막는다 — 원소는 이 셀이 넣은 줄 모양과 fullmatch 해야 한다), 머리는 누락 1·5·12 건에서 **바이트로 같아야** 한다 — 개수 누출은 정의상
  # n 에 따라 변한다. 차단 메시지는 막힌 모델이 읽는 채널이라 탐지기의 면제도 싣지 않는다 — 그 검사는
  # `rc<숫자>`·「대소문자」 두 표현만 문다(면제를 가르치는가는 의미 성질이라 문면으로 도출할 수 없다 —
  # 나머지 표현은 리뷰의 몫).
  v2msg="$(printf '%s' "$V2OUT" | python3 -c 'import ast,json,re,sys
d=json.load(sys.stdin); m=[x for x in d["failures"] if "결정 연결 없음" in x]
if len(m)!=1: print("DIRTY\t① 메시지가 하나가 아니다"); sys.exit()
g=re.fullmatch(r"(?s)(?P<head>.*?)\): (?P<tail>\[.*\])", m[0])
if not g: print("DIRTY\t머리): [목록] 모양이 아니다"); sys.exit()
try: tail=ast.literal_eval(g["tail"])
except Exception: print("DIRTY\t목록 뒤에 무언가 붙었다"); sys.exit()
inj=r"- 연결 없는 주장 [0-9]+ «nextjs-docs» — \[중립\] — 연결을 잊었다"
if not (isinstance(tail,list) and tail and all(isinstance(t,str) and re.fullmatch(inj,t) for t in tail)):
    print("DIRTY\t목록 원소가 이 셀이 넣은 줄이 아니다"); sys.exit()
h=g["head"]
if re.search(r"(?<![A-Za-z])rc[0-9]", m[0]) or "대소문자" in m[0]: print("DIRTY\t판독 면제 힌트"); sys.exit()
print("OK\t"+h)' 2>/dev/null)"
  if [[ "$n" == 1 ]]; then V2HEAD1="${v2msg#*$'\t'}"; fi
  { [[ "${v2msg%%$'\t'*}" == OK ]] && [[ "${v2msg#*$'\t'}" == "$V2HEAD1" ]]; } \
    && ok "V2-①(⟨C5⟩ 메시지·${n}건): 머리가 누락 1건과 같고 목록은 인용 줄뿐 — 개수·면제 없음" \
    || no "V2-①(⟨C5⟩ 메시지·${n}건): ${v2msg%%$'\t'*} — 머리가 n 에 따라 변했거나 목록이 인용 줄만이 아니다"
done

# 옵트인 키가 **있는데** 판독이 안 되면 부재가 아니다. 중복 키 · 다른 값을 v1 으로 읽으면 다섯
# 술어가 조용히 꺼지고 advisory 는 「없다」고 오진한다. 셋 다 ① 을 함께 깨 둔다 — 조용한 v1 강등이면 green.
for shape in dup upper v3 empty spacecolon key indent dq sq; do
  v2mut "contract_$shape" "import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding='utf-8'); o='contract: v2\n'; assert s.count(o)==1
n={'dup':'contract: v2\ncontract: v2\n','upper':'contract: V2\n','v3':'contract: v3\n','empty':'contract:\n',
   'spacecolon':'contract : v2\n','key':'Contract: v2\n','indent':'  contract: v2\n',
   'dq':'\"contract\": v2\n','sq':\"'contract': v2\n\"}['$shape']
s=s.replace(o,n); o2=' [→ OQ1]\n'; assert s.count(o2)==1; s=s.replace(o2,'\n'); p.write_text(s,encoding='utf-8')"
  { [[ "$V2RC" -ne 0 ]] && grep -q 'contract 옵트인 판독 불가' <<<"$V2OUT" && ! grep -q '신 계약 미적용' <<<"$V2OUT"; } \
    && ok "V2-옵트인(판독 불가 «${shape}»): 있는데 못 읽는 contract 는 red — v1 으로 강등되지 않는다" \
    || no "V2-옵트인(판독 불가 «${shape}»): 조용히 v1 으로 떨어졌다 (rc=$V2RC)"
done

# 양의 짝 — `contract` 로 시작하는 다른 키(`contract_version:`)는 옵트인 키가 아니다. 부재로 읽혀 v1 공시.
v2mut contract_otherkey "import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding='utf-8'); o='contract: v2\n'; assert s.count(o)==1
p.write_text(s.replace(o,'contract_version: 3\n'),encoding='utf-8')"
{ [[ "$V2RC" -eq 0 ]] && grep -q '신 계약 미적용' <<<"$V2OUT" && ! grep -q '옵트인 판독 불가' <<<"$V2OUT"; } \
  && ok "V2-옵트인(양의 짝): contract_version 같은 다른 키는 옵트인 키가 아니다 — v1 공시" \
  || no "V2-옵트인(양의 짝): 다른 키를 옵트인 키로 읽었다 (rc=$V2RC)"

# 선두 OQ 의 id 경계. `\b` 면 `OQ1은` 이 선두 결정으로 안 읽혀 그 줄이 ③ 순회에서 빠진다.
v2mut oqparticle 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- OQ1은 인증 뷰의 캐시 전략이다\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '§3 의 OQ1 줄이 근거 RC3 를' <<<"$V2OUT"; } \
  && ok "V2-③(선두 OQ 경계): 조사가 붙은 「OQ1은」 줄도 OQ1 의 줄이다 — 역참조가 없으면 red" \
  || no "V2-③(선두 OQ 경계): 「OQ1은」 줄이 순회에서 빠졌다 (rc=$V2RC)"
v2mut oqparticleok 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- OQ1은 인증 뷰의 캐시 전략이다 → 근거 RC3\n"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-③(선두 OQ 경계·양의 짝): 「OQ1은」 줄이 RC3 를 가리키면 green" \
  || no "V2-③(선두 OQ 경계): 정직한 「OQ1은」 줄이 red (rc=$V2RC)"

# 다른 id 의 레포 연결. 본문 RC3 에 `[RC5 → …]` 를 달면 RC3 는 어느 연결에도 안 실려 역참조를 피한다.
v2mut otherrclink 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o="[RC3 → OQ1 · OQ4]"; assert s.count(o)==1; s=s.replace(o,"[RC5 → OQ1 · OQ4]")
assert s.count(" → 근거 RC3")==4; s=s.replace(" → 근거 RC3"," → 근거 RC5"); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -q 'RC3' <<<"$V2OUT"; } \
  && ok "V2-①(전역): 어느 연결에도 실리지 않은 RC3 — 다른 id 의 레포 연결로는 red" \
  || no "V2-①(전역): RC3 가 다른 id 의 연결 뒤에 숨어 역참조를 피했다 (rc=$V2RC)"

# 밑줄 강조. `__OQ1__:` 의 닫는 `_` 가 선두 OQ 의 뒤 경계를 막으면 그 줄이 ③ 순회에서 빠진다.
v2mut underbold 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- __OQ1__: 인증 뷰의 캐시 전략\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '§3 의 OQ1 줄이 근거 RC3' <<<"$V2OUT"; } \
  && ok "V2-③(밑줄 강조): 「__OQ1__」 줄도 OQ1 의 줄이다 — 역참조가 없으면 red" \
  || no "V2-③(밑줄 강조): 「__OQ1__」 줄이 순회에서 빠졌다 (rc=$V2RC)"
v2mut underboldok 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- __OQ1__: 인증 뷰의 캐시 전략 → 근거 RC3\n"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-③(밑줄 강조·양의 짝): 「__OQ1__」 줄이 RC3 을 가리키면 green" \
  || no "V2-③(밑줄 강조): 정직한 「__OQ1__」 줄이 red (rc=$V2RC)"

# derived 행은 이름이 맞는 행 **전부**를 본다. 첫 행에서 멈추면 낡은 closed 가 뒤의 open 을 가린다.
for order in closed_open open_closed; do
  v2mut "d4dup_$order" "import sys,pathlib
a=pathlib.Path(sys.argv[2]); q=a.read_text(encoding='utf-8'); o='- derived:internal_research — closed — 내부 조사 축 (@S1)\n'
assert q.count(o)==1; op='- derived:internal_research — open — 재개방\n'
q=q.replace(o,o+op if '$order'=='closed_open' else op+o); a.write_text(q,encoding='utf-8')"
  { [[ "$V2RC" -ne 0 ]] && grep -q "internal_research 행의 상태가 'open'" <<<"$V2OUT"; } \
    && ok "V2-④(행 전부·${order}): closed 와 open 행이 함께 있으면 순서와 무관하게 red" \
    || no "V2-④(행 전부·${order}): 한 행이 다른 행을 가렸다 (rc=$V2RC)"
done

# §5 는 줄 단위. 전역으로만 보면 같은 id 의 버리는 줄(`[RC3 → 없음]`)이 실제 주장 줄의 웹
# 연결을 세탁한다.
for shape in line subbullet; do
  v2mut "launder_$shape" "import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding='utf-8')
o='[RC3 → OQ1 · OQ4]\n'; assert s.count(o)==1
extra={'line':'- 위험 — 메모 | 같은 캐시 주장 — RC3 [RC3 → 없음]\n','subbullet':'  - [RC3 → 없음]\n'}['$shape']
s=s.replace(o,'[→ OQ1 · OQ4]\n'+extra)
assert s.count(' → 근거 RC3')==4; s=s.replace(' → 근거 RC3',''); p.write_text(s,encoding='utf-8')"
  { [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -qF 'RC3 [→ OQ1 · OQ4]' <<<"$V2OUT"; } \
    && ok "V2-①(§5 줄 단위·${shape}): 버리는 [RC3 → 없음] 이 실제 주장 줄의 웹 연결을 세탁하지 못한다" \
    || no "V2-①(§5 줄 단위·${shape}): 레포 주장 줄의 웹 연결이 세탁됐다 (rc=$V2RC)"
done
# 연결 괄호는 줄마다 정확히 하나. `LINK_RE` 는 줄 끝만 보므로 실제 결정을 앞 괄호에 두고 버리는
# 연결을 끝에 달면 ①②③ 이 끝 괄호만 읽는다 — 버리는 줄을 같은 줄 안으로 옮긴 세탁.
v2mut doublelink5 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o="[RC3 → OQ1 · OQ4]\n"; assert s.count(o)==1; s=s.replace(o,"[→ OQ1 · OQ4] [RC3 → 없음]\n")
assert s.count(" → 근거 RC3")==4; s=s.replace(" → 근거 RC3",""); p.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -qF '[→ OQ1 · OQ4] [RC3 → 없음]' <<<"$V2OUT"; } \
  && ok "V2-①(연결 하나·§5): 한 줄의 연결 괄호 둘은 세탁이다 — red" \
  || no "V2-①(연결 하나·§5): 앞 괄호의 결정이 끝 괄호 뒤에 숨었다 (rc=$V2RC)"
v2mut doublelink4 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" — 데이터 형태와 부합 [→ OQ1]\n"
assert s.count(o)==1; p.write_text(s.replace(o," — 데이터 형태와 부합 [→ OQ1] [→ 없음]\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
  && ok "V2-①(연결 하나·§4): 웹 항목의 연결 괄호 둘도 red" \
  || no "V2-①(연결 하나·§4): 웹 항목의 이중 연결이 통과됐다 (rc=$V2RC)"
# 양의 짝 — 같은 id 의 레포 연결이 두 줄에 있는 것 자체는 정직하다: 주장 줄은 제 결정을 싣고, 템플릿이
# 가르치는 반증 기록 줄(`<근거 RC<n> 반증> … [RC<n> → 없음]`)이 같은 id 로 따로 선다. 「같은 RC 두 연결 →
# red」는 이중 연결 수정의 가장 그럴듯한 과잉형이다.
v2mut refuterecord 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- 기각 — N/A — 전부 first-time defend+lock\n"
assert s.count(o)==1; p.write_text(s.replace(o,"- 기각 — 서버 캐시 신설 / 기존 계층 재사용 / 근거 RC3 반증 [RC3 → 없음]\n"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(양의 짝): 주장 줄 + 같은 id 의 반증 기록 줄 [RC3 → 없음] 은 green" \
  || no "V2-①: 정직한 반증 기록 줄이 red (rc=$V2RC) — 같은 id 두 연결을 세탁으로 오인"
# 양의 짝 — §5 줄이 이미 연결된 id 를 상호참조하는 것도 정직하다(§4 의 xrefother 와 같은 판단의 §5 쪽).
v2mut sec5xref 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="| 세션 키 충돌은 열린 결정과 무관하다 — RC5"
assert s.count(o)==1; p.write_text(s.replace(o,"| RC3 의 캐시 계층과 달리 세션 키 충돌은 열린 결정과 무관하다 — RC5"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(§5·양의 짝): 자기 연결 [RC5 → 없음] 을 가진 줄이 연결된 RC3 을 언급해도 green" \
  || no "V2-①(§5): 정직한 상호참조가 red (rc=$V2RC) — 줄의 RC 집합 = 연결 id 로 오인"
# 양의 짝 — `linked` 의 §4 절반. §4 줄의 레포 형식 연결도 그 id 를 연결한 것이다.
v2mut sec4repolink 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o="- 부분 하이드레이션 «islands» — [중립] — 이 결정과 무관 [→ 없음]\n"
assert s.count(o)==1; s=s.replace(o,o+"- 레포 캐시 어댑터 «islands» — [취함] — RC9 (plugins/spec-distill/scripts/check_brief.py#gate) [RC9 → 없음]\n")
p.write_text(s,encoding="utf-8")
a=pathlib.Path(sys.argv[2]); q=a.read_text(encoding="utf-8"); o="- 확인 RC5 "; assert q.count(o)==1
a.write_text(q.replace(o,"- 확인 RC9 — 확인 — check_brief.py#gate 에 있다\n"+o),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(§4 레포 연결·양의 짝): §4 줄의 [RC9 → 없음] 도 RC9 를 연결한다 — green" \
  || no "V2-①(§4 레포 연결): §4 의 레포 형식 연결이 연결로 세어지지 않았다 (rc=$V2RC)"

# 양의 짝 — §4 는 전역. 자기 연결([RC3 → OQ4])을 가진 RC3 을 다른 결정(OQ1)의 웹 항목이 상호참조해도 green.
v2mut xrefother 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
o="[RC3 → OQ1 · OQ4]"; assert s.count(o)==1; s=s.replace(o,"[RC3 → OQ4]")
o=" — 데이터 형태와 부합 [→ OQ1]\n"; assert s.count(o)==1; s=s.replace(o," — 데이터 형태와 부합 (RC3 과 같은 결론) [→ OQ1]\n")
for o in ("- OQ1 [열림] — 인증 뷰의 캐시 전략 → 근거 RC3\n","- OQ1: 인증 뷰의 캐시 전략 → 근거 RC3\n"):
    assert s.count(o)==1; s=s.replace(o,o.replace(" → 근거 RC3",""))
p.write_text(s,encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(§4 전역·양의 짝): 자기 연결을 가진 RC3 을 다른 결정의 웹 항목이 언급해도 green" \
  || no "V2-①(§4 전역): 정직한 상호참조가 red (rc=$V2RC) — I-1 형 회귀"

# §4 줄도 같은 규칙 아래다. 자기 연결이 없는 RC7 을 §4 웹 항목에 실으면 red …
v2mut sec4rc 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" — 데이터 형태와 부합 [→ OQ1]\n"
assert s.count(o)==1; p.write_text(s.replace(o," — 데이터 형태와 부합 — RC7 [→ OQ1]\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -q 'RC7' <<<"$V2OUT"; } \
  && ok "V2-①(§4): 자기 레포 연결이 없는 RC7 을 실은 §4 줄은 red" \
  || no "V2-①(§4): §4 의 연결 없는 레포 주장이 통과됐다 (rc=$V2RC)"
# … 양의 짝 — 이미 자기 연결을 가진 RC3 을 웹 항목이 상호참조로 언급하는 것은 정직하다(줄 단위면 I-1 형 회귀).
v2mut sec4xref 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" — 데이터 형태와 부합 [→ OQ1]\n"
assert s.count(o)==1; p.write_text(s.replace(o," — 데이터 형태와 부합 (RC3 과 같은 결론) [→ OQ1]\n"),encoding="utf-8")'
[[ "$V2RC" -eq 0 ]] \
  && ok "V2-①(§4·양의 짝): 자기 연결을 가진 RC3 의 상호참조는 웹 항목에서도 green" \
  || no "V2-①(§4): 정직한 상호참조가 red (rc=$V2RC) — 출처를 레포로 바꿔 달라는 압력"

# §5 하위 불릿. §4 는 `unkeyed` 가 먼저 red 라 ① 의 순회 규칙이 §5 에서만 따로 드러난다.
v2mut sec5subbullet 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" — RC3 [RC3 → OQ1 · OQ4]\n"
assert s.count(o)==1; p.write_text(s.replace(o," — RC3\n  - [RC3 → OQ1 · OQ4]\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT" && grep -q 'RC3' <<<"$V2OUT"; } \
  && ok "V2-①(§5 하위 불릿): 레포 주장의 연결을 하위 불릿으로 내리면 red" \
  || no "V2-①(§5 하위 불릿): 다음 줄의 연결이 받아들여졌다 (rc=$V2RC)"

# AC10 의 역: RC≥1 인데 audit 에 `derived: N/A` sentinel 만 있으면 red. d4d(RC 0건 + N/A → green)
# 의 짝이다 — sentinel 이 요구를 조용히 면제하면 안 된다.
v2mut d4f 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); q=a.read_text(encoding="utf-8"); o="- derived:internal_research — closed — 내부 조사 축 (@S1)"
assert q.count(o)==1; a.write_text(q.replace(o,"- derived: N/A"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'derived:internal_research' <<<"$V2OUT"; } \
  && ok "V2-④(AC10 역): RC≥1 인데 derived: N/A 만 있으면 red" \
  || no "V2-④(AC10 역): sentinel 이 레포 주장 있는 brief 의 derived 요구를 면제했다 (rc=$V2RC)"

# ⑤ 의 순회는 audit §5 다. 확인 줄을 §6 으로 옮기면 red(AC12 「audit §5 에 없으면 red」).
v2mut c5other 'import sys,pathlib
a=pathlib.Path(sys.argv[2]); s=a.read_text(encoding="utf-8"); o="- 확인 RC5 "; assert s.count(o)==1
i=s.index(o); j=s.index("\n",i)+1; line=s[i:j]; s=s[:i]+s[j:]
o6="## 6. 사용자 원문\n"; assert s.count(o6)==1
s=s.replace(o6,o6+"\n"+line,1); a.write_text(s,encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q 'RC5' <<<"$V2OUT"; } \
  && ok "V2-⑤(§5 범위): audit §5 밖(§6)으로 옮긴 확인 줄은 인정하지 않는다 — red" \
  || no "V2-⑤(§5 범위): §5 밖의 확인 줄을 인정했다 (rc=$V2RC)"

# AC9 「하위 불릿은 red」. 연결을 들여쓴 하위 불릿으로 내리면 항목 줄 끝에 연결이 없다.
# 들여쓴 줄은 §4 항목의 본문이다(R2 · RC39) — 첫 줄 끝 연결 부재(①)와 본문 줄의 연결(`section4_body_failures`)이 둘 다 red.
v2mut subbullet 'import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); o=" — 데이터 형태와 부합 [→ OQ1]\n"
assert s.count(o)==1; p.write_text(s.replace(o," — 데이터 형태와 부합\n  - [→ OQ1]\n"),encoding="utf-8")'
{ [[ "$V2RC" -ne 0 ]] && grep -q '결정 연결 없음' <<<"$V2OUT"; } \
  && ok "V2-①(하위 불릿): 연결을 하위 불릿으로 내리면 red" \
  || no "V2-①(하위 불릿): 하위 불릿 연결이 통과됐다 (rc=$V2RC)"

# V2-옵트인 격리 — `contract: v2` 가 없으면 술어 다섯(①~⑤)이 전부 미발동이어야
# 한다. 술어 ①~⑤ 를 하나씩 깨는 변이 다섯을 그대로 겹쳐 쓰되 `contract: v2` 줄만 먼저 지운다 —
# 옵트인이 없는데 술어 하나라도 발동하면(예: 어느 술어가 `contract_v2(text)` 분기 밖으로
# 나가면) 이 다섯 파괴 중 하나가 red 를 내야 정상인데, red 가 하나도 없어야 옳다(v1 공시만).
v2mut optguard 'import re, sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
old0 = "contract: v2\n"
assert s.count(old0) == 1, "contract 앵커 %d건" % s.count(old0)
s = s.replace(old0, "", 1)
old1 = " [→ OQ1]"
assert s.count(old1) == 1, "① 앵커 %d건" % s.count(old1)
s = s.replace(old1, "", 1)
old2 = "[→ 없음]"
assert s.count(old2) == 1, "② 앵커 %d건" % s.count(old2)
s = s.replace(old2, "[→ OQ9]", 1)
old3 = " → 근거 RC3"
assert s.count(old3) >= 1, "③ 앵커 %d건" % s.count(old3)
s = s.replace(old3, "", 1)
p.write_text(s, encoding="utf-8")
a = pathlib.Path(sys.argv[2]); q = a.read_text(encoding="utf-8")
old4 = "derived:internal_research — closed —"
assert q.count(old4) == 1, "④ 앵커 %d건" % q.count(old4)
q = q.replace(old4, "derived:internal_research — open —", 1)
old5 = re.compile(r"^- 확인 RC3 .*$\n", re.M)
assert len(old5.findall(q)) == 1, "⑤ 앵커 %d건" % len(old5.findall(q))
q = old5.sub("", q, count=1)
a.write_text(q, encoding="utf-8")'
v2opt_check="$(printf '%s' "$V2OUT" | python3 -c 'import json,sys
d=json.load(sys.stdin)
ok = (len(d["failures"]) == 0) and any("신 계약 미적용 brief" in a for a in d.get("advisories", []))
print("YES" if ok else "NO")' 2>/dev/null)"
{ [[ "$V2RC" -eq 0 ]] && [[ "$v2opt_check" == "YES" ]]; } \
  && ok "V2-옵트인 격리: contract 없는 brief 는 다섯 술어가 전부 깨져도 green (v1 공시만)" \
  || no "V2-옵트인 격리: rc=$V2RC · 검사=$v2opt_check — 계약 없는 payload 에서 새 술어가 발동했다 (failures 비었는지·v1 advisory 있는지 확인)"
# --- 설계 2026-10-12-interview-persistent-explore §5: audit §2 의 «마지막» 포화 판정 줄 (saturation_failures) ---
# 정상 쌍에서 포화 줄을 전부 지우고, 둘째 인자의 줄(들)을 mapper 데이터 줄 바로 뒤에 넣는다.
sat_case() {  # $1 = stem, $2 = 넣을 줄(개행으로 여럿 · 빈 값이면 넣지 않는다)
  ac3_pair "$1"
  python3 -I - "$TMPD/$1.audit.md" "$2" <<'PY'
import re, sys
p, ins = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8").read()
t = re.sub(r"^[-*] (포화 판정 \d+:|사용자 종료\(@S\d+\)).*\n", "", t, flags=re.M)
if ins:
    t = re.sub(r"^([-*] agent dispatch: coverage-mapper .*\n)",
               lambda m: m.group(1) + ins + "\n", t, count=1, flags=re.M)
open(p, "w", encoding="utf-8").write(t)
PY
}
sat_pass_case() {  # $1 stem, $2 줄, $3 라벨
  sat_case "$1" "$2"; out="$(ac3_gate "$1")"; rc=$?
  { [[ $rc -eq 0 ]] && ! grep -q 'saturation:' <<<"$out"; } \
    && ok "R1/§5: $3 → 통과" || { no "R1/§5: $3 가 red"; printf '    %s\n' "$out"; }
}
sat_fail_case() {  # $1 stem, $2 줄, $3 기대 사유 리터럴, $4 라벨
  sat_case "$1" "$2"; out="$(ac3_gate "$1")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$3" <<<"$out"; } \
    && ok "R1/§5: $4 → red «$3»" || { no "R1/§5: $4 가 통과했거나 사유가 다르다"; printf '    %s\n' "$out"; }
}
# 양성 대조 — 스윕이 정상 쌍에 통과 줄을 넣었고, sat_case 가 그것을 지운다.
grep -qE '^- 포화 판정 1: 포화 — ' "$FX/interview-brief-valid.audit.md" \
  && ok "R1/§5(양성대조): 정상 fixture 에 포화 통과 줄이 있다" || no "R1/§5(양성대조): 정상 fixture 에 포화 줄이 없다 — 스윕 누락"
sat_case s_ctl ""
grep -qE '포화 판정|사용자 종료\(@S' "$TMPD/s_ctl.audit.md" \
  && no "R1/§5(양성대조): sat_case 가 포화 줄을 못 지웠다 — 아래 «줄 없음» 단언이 공허하다" \
  || ok "R1/§5(양성대조): sat_case 가 포화 줄을 지운다"
# 통과 셋
sat_pass_case s_pass '- 포화 판정 2: 포화 — 최근 두 조사 모두 결정을 바꾸지도 열지도 않았다' '판정자 포화'
sat_case s_user '- 포화 판정 2: 사용자 판단 포화(@S2) — 반복 빈 곳'
out="$(ac3_gate s_user)"; rc=$?
{ [[ $rc -eq 0 ]] && grep -q '"advisories": \[.*사용자 판단 포화' <<<"$out"; } \
  && ok "R1/§5: 사용자 판단 포화(@S2) → advisory 통과, advisories 채널에 실림" \
  || { no "R1/§5: 사용자 판단 포화가 red 이거나 advisory 가 비었다"; printf '    %s\n' "$out"; }
sat_case s_noresearch '- 포화 판정 2: 사용자 판단 포화(@S2) — 조사 불필요'
out="$(ac3_gate s_noresearch)"; rc=$?
{ [[ $rc -eq 0 ]] && grep -q '"advisories": \[.*사용자 판단 포화' <<<"$out"; } \
  && ok "AC15: 조사 불필요 사용자 판단 포화 → advisory 통과" \
  || { no "AC15: 조사 불필요 사용자 판단 포화가 red 이거나 advisory 가 비었다"; printf '    %s\n' "$out"; }
sat_pass_case s_stop '- 사용자 종료(@S2) — 포화 판정 전' '사용자 종료 — 포화 판정 전'
sat_pass_case s_stop2 $'- 포화 판정 1: 아직 — 빈 곳 2개\n- 사용자 종료(@S2) — 마지막 판정 아직' '아직 뒤 사용자 종료'
# 실패 넷
sat_fail_case s_none '' '포화 판정 줄 없음' '포화 판정 줄 없음'
sat_fail_case s_notyet '- 포화 판정 1: 아직 — 빈 곳 2개' '마지막 포화 판정이 «아직»' '마지막이 아직'
sat_fail_case s_cont '- 포화 판정 1: 판정 불가(Agent 도구 부재) — 조사 계속(@S2)' '조사 계속' '판정 불가 뒤 조사 계속'
sat_fail_case s_bad '- 포화 판정 1: 대충 끝났다' '형식 밖' '형식 밖'
# 순서 · 앵커 · 반복 재조사 · 불릿 어휘
sat_fail_case s_order $'- 포화 판정 1: 포화 — 최근 두 조사 새로움 없음\n- 포화 판정 2: 아직 — 빈 곳 1개' '마지막 포화 판정이 «아직»' '포화 뒤 아직(마지막이 이긴다)'
sat_pass_case s_order2 $'- 포화 판정 1: 아직 — 빈 곳 1개\n- 포화 판정 2: 포화 — 최근 두 조사 새로움 없음' '아직 뒤 포화'
sat_pass_case s_contok $'- 포화 판정 1: 판정 불가(출력 깨짐) — 조사 계속(@S2)\n- 포화 판정 2: 포화 — 최근 두 조사 새로움 없음' '조사 계속 뒤 포화'
sat_fail_case s_redo '- 포화 판정 3: 아직 — 반복 빈 곳 재조사(@S2)' '마지막 포화 판정이 «아직»' '반복 빈 곳 재조사가 마지막'
sat_fail_case s_anchor '- 사용자 종료(@S99) — 포화 판정 전' 'S99' '사용자 종료의 S 앵커 부재'
sat_fail_case s_uanchor '- 포화 판정 2: 사용자 판단 포화(@S98) — 판정 불가(출력 깨짐)' 'S98' '사용자 판단 포화의 S 앵커 부재'
sat_pass_case s_star '* 포화 판정 2: 포화 — 최근 두 조사 새로움 없음' '«*» 불릿 포화 줄'
# 실패 문구가 mapper 단언(m_star 의 «출력에 coverage-mapper 없음»)을 오염하지 않는다.
sat_case s_noise ''
out="$(ac3_gate s_noise)"
grep -q 'coverage-mapper' <<<"$out" \
  && no "R1/§5: 포화 실패 문구에 coverage-mapper 가 섞였다" || ok "R1/§5: 포화 실패 문구에 coverage-mapper 없음"
# --- M1: §2 의 포화 · 상한 · 조사 호출 줄은 mapper 줄을 대신하지 못한다 ---
# 정상 쌍에서 포화 줄을 지우고 mapper 데이터 줄을 둘째 인자의 줄(들)로 바꾼다 — mapper 줄은 사라진다.
mapper_swap() {  # $1 = stem, $2 = mapper 줄 자리에 넣을 줄(개행으로 여럿)
  ac3_pair "$1"
  python3 -I - "$TMPD/$1.audit.md" "$2" <<'PY'
import re, sys
p, ins = sys.argv[1], sys.argv[2]
t = open(p, encoding="utf-8").read()
t = re.sub(r"^[-*] (포화 판정 \d+:|사용자 종료\(@S\d+\)).*\n", "", t, flags=re.M)
t, n = re.subn(r"^[-*] agent dispatch: coverage-mapper .*\n", lambda m: ins + "\n", t, count=1, flags=re.M)
if n != 1:
    sys.exit("mapper_swap: mapper 데이터 줄을 못 찾았다")
open(p, "w", encoding="utf-8").write(t)
PY
}
SATOK='- 포화 판정 1: 포화 — 최근 두 조사 새로움 없음'
for spec in "m1_sat|- 포화 판정 1: 포화 — coverage-mapper 2 출력이 결정을 바꾸지 않았다|포화 판정 근거" \
            "m1_cap|- 상한 도달 20/20 — 사용자 선택 S2: 연장 (coverage-mapper 3 포함)"$'\n'"${SATOK}|상한 도달" \
            "m1_jcap|- 판정 상한 도달 5/5 — 사용자 선택 S2: 연장 (coverage-mapper 3 포함)"$'\n'"${SATOK}|판정 상한 도달" \
            "m1_calls|- 조사 호출 12/20 (장치별: coverage-mapper 2 · 맹점 1)"$'\n'"${SATOK}|조사 호출"; do
  stem="${spec%%|*}"; rest="${spec#*|}"; lines="${rest%|*}"; label="${rest##*|}"
  mapper_swap "$stem" "$lines"
  # 양성 대조 — coverage-mapper 글자는 바꿔 넣은 줄에만 있고 mapper 데이터 줄은 없다.
  { [[ "$(grep -c 'coverage-mapper [0-9]' "$TMPD/$stem.audit.md")" == "1" ]] \
    && ! grep -q '^[-*] agent dispatch: coverage-mapper' "$TMPD/$stem.audit.md"; } \
    && ok "M1(양성대조): ${label} 줄만 coverage-mapper 를 담는다" || no "M1(양성대조): ${label} 변형이 적용되지 않았다 — 아래 단언이 공허하다"
  out="$(ac3_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF 'coverage-mapper <k> line missing' <<<"$out"; } \
    && ok "M1: mapper 줄 부재 + ${label} 줄의 coverage-mapper → red «line missing»" \
    || { no "M1: ${label} 줄이 mapper 줄을 대신했다"; printf '    %s\n' "$out"; }
done
# --- M5(설계 2026-10-12-interview-persistent-explore §4): 조사 호출 줄의 위치가 판정을 바꾸지 않는다 ---
# 조사 호출 줄을 mapper 줄 «앞»에, 상한 도달 줄을 그 사이에 둔다. 두 검사 모두 통과해야 한다.
ac3_pair m5_order
python3 -I - "$TMPD/m5_order.audit.md" <<'PY'
import re, sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
pre = ("- 조사 호출 12/20 (장치별: 커버리지 2 · 맹점 1 · 반론 1 · 레포 조사 8 · 본체 직접 3)\n"
       "- 상한 도달 20/20 — 사용자 선택 S2: 연장\n")
t, n = re.subn(r"^(- agent dispatch: coverage-mapper .*\n)", lambda m: pre + m.group(1), t, count=1, flags=re.M)
if n != 1:
    sys.exit("m5_order: mapper 데이터 줄을 못 찾았다")
open(p, "w", encoding="utf-8").write(t)
PY
m5_sec="$(awk '/^## 2\./{f=1;next} /^## /{f=0} f&&/^- /' "$TMPD/m5_order.audit.md")"
{ [[ "$(sed -n 1p <<<"$m5_sec")" == "- 조사 호출 "* ]] && [[ "$(sed -n 2p <<<"$m5_sec")" == "- 상한 도달 "* ]] \
  && [[ "$(sed -n 3p <<<"$m5_sec")" == "- agent dispatch: coverage-mapper "* ]] && grep -q '^- 포화 판정 1: 포화 — ' <<<"$m5_sec"; } \
  && ok "M5(양성대조): §2 첫 줄이 조사 호출 · 둘째가 상한 도달 · 셋째가 mapper 줄" \
  || { no "M5(양성대조): 줄 순서 변형이 적용되지 않았다 — 아래 단언이 공허하다"; printf '    %s\n' "$m5_sec"; }
out="$(ac3_gate m5_order)"; rc=$?
{ [[ $rc -eq 0 ]] && ! grep -q 'coverage-mapper' <<<"$out" && ! grep -q '포화 판정' <<<"$out"; } \
  && ok "M5: 조사 호출 줄이 mapper 줄 앞 · 상한 도달 줄이 사이 → mapper · 포화 검사 둘 다 통과" \
  || { no "M5: 줄 위치가 판정을 바꿨다"; printf '    %s\n' "$out"; }

# --- AC18 · 브리프 판독기 하나(brief_body) — 문법 밖 앵커 · 결정 줄 · 열린 줄 참조 ------------------
# 같은 정상 쌍에서 줄 하나만 바꾼 변형이 게이트에 걸리는지 본다(양성 대조: 변형 전 쌍은 통과).
BB="$TMPD/bb"; mkdir -p "$BB"
bb_variant() {  # <stem> <바꿀 글자> <새 글자> [<stem> <바꿀 글자> <새 글자> …] — 글자는 JSON 문자열 이스케이프(\n · \uXXXX)로 적는다. 셋씩 받아 python 한 번으로 만든다. 못 만든 변형은 no 로 알린다
  local bb_args=() bb_stems=""
  while [[ $# -ge 3 ]]; do
    mkdir -p "$BB/$1"; cp "$FX/interview-brief-valid.md" "$FX/interview-brief-valid.audit.md" "$BB/$1/"
    bb_args+=("$BB/$1/interview-brief-valid.md" "$2" "$3"); bb_stems="${bb_stems} $1"; shift 3
  done
  [[ $# -eq 0 && ${#bb_args[@]} -gt 0 ]] \
    || no "AC18: bb_variant 인자가 셋씩 맞지 않는다(남은 인자 ${#}개 ·${bb_stems:- 변형 없음}) — 아래 단언이 공허하다"
  [[ ${#bb_args[@]} -gt 0 ]] || return 1
  python3 -I - "${bb_args[@]}" <<'PY' || { no "AC18: 변형이 적용되지 않았다(${bb_stems# }) — 아래 단언이 공허하다"; return 1; }
import json, sys
bad = 0
args = sys.argv[1:]
for i in range(0, len(args), 3):
    p = args[i]
    try:
        old, rep = (json.loads('"' + a + '"') for a in args[i + 1:i + 3])
        t = open(p, encoding="utf-8").read()
        new = t.replace(old, rep)
        if new == t:
            raise ValueError("변형이 적용되지 않았다")
        open(p, "w", encoding="utf-8").write(new)
    except Exception as exc:
        print("%s: %s" % (p, exc), file=sys.stderr)
        bad = 1
sys.exit(bad)
PY
}
bb_variant_specs() {  # <칸 이름들> <spec>… — spec 을 `|` 로 그 칸들에 읽어 stem · from · to 를 bb_variant 한 번에 넘긴다
  local names="$1" spec stem why from to sid bb_args=()
  shift
  for spec in "$@"; do
    IFS='|' read -r $names <<<"$spec"
    bb_args+=("$stem" "$from" "$to")
  done
  bb_variant "${bb_args[@]}"
}
bb_gate() { python3 "$SCRIPT" gate "$BB/$1/interview-brief-valid.md" 2>/dev/null; }
mkdir -p "$BB/bb_base"; cp "$FX/interview-brief-valid.md" "$FX/interview-brief-valid.audit.md" "$BB/bb_base/"
bb_gate bb_base >/dev/null && ok "AC18(양성대조): 변형 전 정상 쌍은 통과" || no "AC18(양성대조): 정상 쌍이 통과하지 않는다"
bb_specs=('u_nbsp|anchor_unicode_space|\n- **S2**|\n\u00a0- **S2**' \
            'u_ideo|anchor_unicode_space|\n- **S2**|\n\u3000- **S2**' \
            'u_star|anchor_star_bullet|\n- **S2**|\n* **S2**' \
            'u_indent|anchor_indented|\n- **S2**|\n  - **S2**' \
            'u_sep2028|anchor_line_separator|\n- **S2**|\u2028- **S2**' \
            'u_sepvt|anchor_line_separator|\n- **S2**|\u000b- **S2**' \
            'u_fullS|anchor_confusable|\n- **S2**|\n- **\uff332**' \
            'u_zwsp|anchor_confusable|\n- **S2**|\n- **S\u200b2**' \
            'u_lead0|anchor_shape|\n- **S2**|\n- **S02**')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: 문법 밖 §6 앵커(${stem}) → red «${why}»" \
    || { no "AC18: 문법 밖 §6 앵커(${stem})가 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_specs=('d_num|decision_numbered|\n- OQ1: |\n1. OQ1: ' \
            'd_quote|decision_quoted|\n- OQ1: |\n> - OQ1: ' \
            'd_num0|decision_numbered|\n- OQ1 [열림]|\n1. OQ1 [열림]' \
            'd_plus|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략|\n+ OQ1 [해결 \u27e8S99\u27e9]: 인증 뷰의 캐시 전략' \
            'd_bare|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략|\nOQ1 [해결 \u27e8S2\u27e9]: 인증 뷰의 캐시 전략' \
            'd_plus0|decision_shape|\n- OQ1 [열림]|\n+ OQ1 [열림]')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: 결정 줄 모양(${stem}) → red «${why}»" \
    || { no "AC18: 결정 줄 모양(${stem})이 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_variant bb_ref '\n- OQ1: 인증 뷰의 캐시 전략' '\n- OQ1: 인증 뷰의 캐시 전략 ⟨S99⟩ 근거'
out="$(bb_gate bb_ref)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "open_line_unknown_ref:S99" <<<"$out"; } \
  && ok "AC18: §3 열린 줄 산문 속 ⟨S99⟩ → red «open_line_unknown_ref»" \
  || { no "AC18: 열린 줄 속 없는 참조가 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
# audit §6 의 문법 밖 앵커 줄은 조용히 버려지지 않고 게이트 실패로 나온다.
mkdir -p "$BB/bb_audit_bad"; cp "$FX/interview-brief-valid.md" "$FX/interview-brief-valid.audit.md" "$BB/bb_audit_bad/"
python3 -I - "$BB/bb_audit_bad/interview-brief-valid.audit.md" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
new = t.replace("\n- **S2**", "\n- **\uff332**", 1)
if new == t:
    sys.exit("변형이 적용되지 않았다")
open(p, "w", encoding="utf-8").write(new)
PY
out="$(bb_gate bb_audit_bad)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "audit §6" <<<"$out" && grep -qF "anchor_confusable" <<<"$out"; } \
  && ok "AC18: audit §6 의 전각 앵커 줄 → gate 실패로 나온다 (조용히 버리지 않는다)" \
  || { no "AC18: audit §6 의 문법 밖 앵커가 gate 에 안 나왔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
bb_variant bb_ref_full '\n- OQ1: 인증 뷰의 캐시 전략' '\n- OQ1: 인증 뷰의 캐시 전략 \u27e8\uff33\uff19\uff19\u27e9 근거'
out="$(bb_gate bb_ref_full)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "open_line_unknown_ref:S99" <<<"$out"; } \
  && ok "AC18: 전각 글자로 쓴 S99 참조도 정규형으로 읽어 red «open_line_unknown_ref»" || no "AC18: 전각 참조가 막히지 않았다 (rc=$rc)"
bb_variant bb_ref_fence '\n\n## 4. External Landscape' '\n```\n\u27e8S99\u27e9\n```\n\n## 4. External Landscape'
out="$(bb_gate bb_ref_fence)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "open_line_unknown_ref:S99" <<<"$out"; } \
  && ok "AC18: 펜스 안 ⟨S99⟩ 도 원문 기준으로 읽어 red" || no "AC18: 펜스 안 참조가 막히지 않았다 (rc=$rc)"
bb_variant bb_ref_paren '\n- OQ1: 인증 뷰의 캐시 전략' '\n- OQ1: 인증 뷰의 캐시 전략 (S99) 근거'
out="$(bb_gate bb_ref_paren)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "open_line_unknown_ref:S99" <<<"$out"; } \
  && ok "AC18: 소괄호 (S99) 도 괄호 쌍에서 파생해 red" || no "AC18: 소괄호 참조가 막히지 않았다 (rc=$rc)"
bb_variant bb_ref_ok '\n- OQ1: 인증 뷰의 캐시 전략' '\n- OQ1: 인증 뷰의 캐시 전략 ⟨S2⟩ 근거'
out="$(bb_gate bb_ref_ok)"
grep -q open_line_unknown_ref <<<"$out" \
  && no "AC18(양성대조): 실재하는 ⟨S2⟩ 참조가 막혔다" || ok "AC18(양성대조): 실재하는 ⟨S2⟩ 참조는 막지 않는다"

# --- AC18 — 결정 줄은 정규형으로 판독하고 날 글자 불릿만 받는다 -------------
# 글자는 JSON 문자열 이스케이프로 적는다. 결정 표지가 없는 열린 결정 줄도 결정 꼴이다(`OQ<n>` 뒤 `:` 또는 `[`).
bb_specs=('d2_plus|decision_shape|\n- OQ1: |\n+ OQ1: ' \
            'd2_bare|decision_shape|\n- OQ1: |\nOQ1: ' \
            'd2_kor|decision_shape|\n- OQ1 [열림]|\n가. OQ1 [열림]' \
            'd2_circ|decision_shape|\n- OQ1: |\n\u2460 OQ1: ' \
            'd2_claim|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n결정: OQ1 [해결 \u27e8S2\u27e9] — 정함\n' \
            'd2_arrow|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n\u2192 결론 OQ1 [해결 \u27e8S2\u27e9]\n' \
            'd2_conf|decision_confusable|\n- OQ1 [열림]|\n- \uff2f\uff311 [열림]' \
            'd2_nbsp|decision_confusable|\n- OQ1: |\n-\u00a0OQ1: ' \
            'd2_sep|decision_line_separator|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ1: 인증 뷰의 캐시 전략\u000b+ OQ2 [해결 \u27e8S2\u27e9]: 정함' \
            'd2_sep_cr|decision_|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ1: 인증 뷰의 캐시 전략\r+ OQ2 [해결 \u27e8S2\u27e9]: 정함' \
            'g2_sep|decision_line_separator|\n- Goal: 대시보드 최초 페인트 시간 단축 \u27e8S1\u27e9|\n- Goal: 대시보드 최초 페인트 시간 단축 \u27e8S1\u27e9\u2028- Non-goal: 끼운 줄 \u27e8S1\u27e9')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: 결정 · 항목 줄 모양(${stem}) → red «${why}»" \
    || { no "AC18: 결정 · 항목 줄 모양(${stem})이 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_variant d2_prose_ok '\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n' '\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n(OQ1 은 사용자가 정한 것이다. 상태는 `[열림]` 으로 적는다.)\n'
out="$(bb_gate d2_prose_ok)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC18(양성대조): OQ 번호만 부르는 산문 · 코드 칸 안 표지는 결정 줄이 아니다" \
  || { no "AC18(양성대조): 산문 줄이 결정 줄로 막혔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }

# --- AC18 — 원문 번호 참조는 §6 밖 payload 전체에서 `S<n>` 토큰으로 뽑는다 --------------------------
bb_specs=('r2_list|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ1: 인증 뷰의 캐시 전략 (S2, S99)|S99' \
            'r2_space|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ1: 인증 뷰의 캐시 전략 \u27e8 S99 \u27e9|S99' \
            'r2_guil|\n\nsuperpowers 있으면|\n\n«S99» 를 참고한다.\nsuperpowers 있으면|S99' \
            'r2_quote|\n✎ 렌더링 전략|\n✎ \u201cS99\u201d 렌더링 전략|S99' \
            'r2_circ|\nTTFP를 줄이는|\n\u27e8S\u2490\u27e9 TTFP를 줄이는|S9' \
            'r2_goal|\n- Goal: 대시보드 최초 페인트 시간 단축 \u27e8S1\u27e9|\n- Goal: 대시보드 최초 페인트 시간 단축 (S99) \u27e8S1\u27e9|S99' \
            'r2_sec4|데이터 형태와 부합|데이터 형태와 부합 S99|S99' \
            'r2_cyr|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ1: 인증 뷰의 캐시 전략 \u040599|S99')
bb_variant_specs "stem from to sid" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem from to sid <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "open_line_unknown_ref:${sid}" <<<"$out"; } \
    && ok "AC18: §6 밖의 원문 번호 참조(${stem}) → red «open_line_unknown_ref:${sid}»" \
    || { no "AC18: §6 밖의 원문 번호 참조(${stem})가 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_variant r2_ok '\n\nsuperpowers 있으면' '\n\nS2 · \u27e8S1\u27e9 를 참고한다. 자리 표시 S<n> 은 번호가 아니다.\nsuperpowers 있으면'
out="$(bb_gate r2_ok)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC18(양성대조): 풀리는 S 번호와 자리 표시 S<n> 은 막지 않는다" \
  || { no "AC18(양성대조): 풀리는 참조가 막혔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }

# --- AC18 — §6 은 바이트 전부를 센다: 앵커 아닌 줄의 앵커 꼴 토큰 · 닮은 글자 머리 ---------
bb_specs=('s2_inbody|anchor_in_body|\n- **S2**|\n  > 인용 가운데 **\u04053** 를 심었다\n- **S2**' \
            's2_bullet|anchor_in_body|\n- **S2**|\n  > - S3 「심은 줄」\n- **S2**' \
            's2_cyr|anchor_confusable|\n- **S2**|\n- **\u04053** 「심은 줄」\n- **S2**' \
            's2_di|anchor_confusable|\n- **S2**|\n- **S\u034f2**')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: §6 앵커 아닌 줄 · 닮은 글자(${stem}) → red «${why}»" \
    || { no "AC18: §6 앵커 아닌 줄 · 닮은 글자(${stem})가 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
# coverage 하위 명령도 audit §6 의 문법 밖 앵커 줄을 버리지 않고 낸다.
out="$(python3 "$SCRIPT" coverage "$BB/bb_audit_bad/interview-brief-valid.md" 2>/dev/null)"
grep -qF "anchor_confusable" <<<"$out" \
  && ok "AC18: coverage 하위 명령이 audit §6 의 문법 밖 앵커 줄을 낸다" \
  || { no "AC18: coverage 하위 명령이 audit §6 의 문법 밖 앵커 줄을 버렸다"; printf '    %s\n' "$out" | head -c 400; }
# audit §6 은 원문 그대로 센다 — 펜스 안 앵커도 번들 · 원문 완전성 검사처럼 게이트에 보인다(같은 바이트).
mkdir -p "$BB/bb_audit_fence"; cp "$FX/interview-brief-valid.md" "$FX/interview-brief-valid.audit.md" "$BB/bb_audit_fence/"
python3 -I - "$BB/bb_audit_fence/interview-brief-valid.audit.md" <<'PY'
import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
new = t.replace("\n- **S2**", "\n```text\n- **S9** 펜스 안에 심은 앵커\n```\n- **S2**", 1)
if new == t:
    sys.exit("변형이 적용되지 않았다")
open(p, "w", encoding="utf-8").write(new)
PY
out="$(bb_gate bb_audit_fence)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "S9" <<<"$out"; } \
  && ok "AC18: audit §6 펜스 안 앵커도 게이트가 센다 (번들 · 원문 검사와 같은 바이트)" \
  || { no "AC18: audit §6 펜스 안 앵커가 게이트에 안 보인다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
# --- AC18 — 같은 바이트를 두 판독기가 다르게 읽는 자리 ------------------------
bb_specs=('t3_dupsec|section_heading_duplicate|\n## 0. 한눈에|\n##  0. 메모\n\n- OQ9 [열림] — 미끼\n\n## 0. 한눈에' \
            't3_cgj|decision_confusable|\n- OQ1: 인증 뷰의 캐시 전략|\n- OQ\u034f1 — 인증 뷰의 캐시 전략' \
            't3_bare|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\nOQ2 — 맨 줄 결정\n' \
            't3_code|decision_shape|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n|\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n메모 `[해결 \u27e8S2\u27e9]` 를 숨겼다\n' \
            't3_ref|ref_confusable|인증 뷰의 캐시 전략 — 해답공간으로 이월.\n\n## 4.|인증 뷰의 캐시 전략 S\u0417 — 해답공간으로 이월.\n\n## 4.' \
            't3_s6|anchor_confusable|\n- **S2**|\n- **S\u0417** 「심은 줄」\n- **S2**' \
            't3_dash|anchor_confusable|\n- **S2**|\n\u2212 **S2**')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: 판독기 불일치 자리(${stem}) → red «${why}»" \
    || { no "AC18: 판독기 불일치 자리(${stem})가 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_variant t3_ok '\n- OQ1: 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n' '\n- OQ1: 인증 뷰의 캐시 전략 — \u2460 해답공간으로 이월. S2에 앞서 S1 을 본다.\n'
out="$(bb_gate t3_ok)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC18(양성대조): 구조 토큰 밖의 정규형 차이(원 숫자)와 한글 조사가 붙은 S2 는 막지 않는다" \
  || { no "AC18(양성대조): 정상 결정 줄이 막혔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
# --- AC18 — 머리 판독 하나 · 읽히지 않는 결정 글 없음 · OQ 숫자는 ASCII ----------------
bb_specs=('t4_sub|section_head_unknown|\n\n## 1. Goal|\n\n## 0.1 추가 결정\n\n- OQ8 [해결 \u27e8S2\u27e9] — 확정\n\n## 1. Goal' \
            't4_fw|section_head_unknown|\n## 0. 한눈에|\n## \uff10. 한눈에\n\n- OQ9 [열림] — 미끼\n\n## 0. 한눈에' \
            't4_zw|section_heading_duplicate|\n## 0. 한눈에|\n## 0\u200b. 한눈에\n\n- OQ9 [열림] — 미끼\n\n## 0. 한눈에' \
            't4_app|section_head_unknown|brainstorming 호출 → -design.md → reviewer → writing-plans.|brainstorming 호출 → -design.md → reviewer → writing-plans.\n\n## 8. 부록\n\n- OQ7 [열림] — 숨김' \
            't4_app2|decision_outside_sections|brainstorming 호출 → -design.md → reviewer → writing-plans.|brainstorming 호출 → -design.md → reviewer → writing-plans.\n\n## 8. 부록\n\n- OQ7 [열림] — 숨김' \
            't4_s2dec|decision_outside_sections|\n✎ 렌더링 전략|\n- OQ5 [해결 \u27e8S2\u27e9] — 숨긴 결정\n✎ 렌더링 전략' \
            't4_pre|decision_outside_sections|\n# Sample Topic — Interview Brief\n|\n# Sample Topic — Interview Brief\n\n- OQ6 [열림] — 머리말\n' \
            't4_oqar|oq_confusable|\n- OQ1 [열림] — 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n|\n- OQ1 [열림] — 인증 뷰의 캐시 전략 — 해답공간으로 이월.\n- OQ\u0661 [해결 \u27e8S2\u27e9] — 정함\n')
bb_variant_specs "stem why from to" "${bb_specs[@]}"
for spec in "${bb_specs[@]}"; do
  IFS='|' read -r stem why from to <<<"$spec"
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "$why" <<<"$out"; } \
    && ok "AC18: 머리 · 절 밖 결정 · OQ 숫자(${stem}) → red «${why}»" \
    || { no "AC18: 머리 · 절 밖 결정 · OQ 숫자(${stem})가 ${why} 로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
bb_variant t4_ok '\n✎ 렌더링 전략' '\n상태는 `[열림]` 또는 `[해결 \u27e8S<n>\u27e9]` 로 적는다.\n\n### 2.1 소소제목\n\n✎ 렌더링 전략'
out="$(bb_gate t4_ok)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC18(양성대조): 자리 표시만 담은 코드 칸 설명 · ### 소제목은 막지 않는다" \
  || { no "AC18(양성대조): 설명 줄 · 소제목이 막혔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
# --- AC18 — 머리 정규식은 한 줄만 · audit §6 출처 표기는 싣는 바이트에서 -------------
bb_variant t5_decoy '\n## 0. 한눈에\n' '\n##\n0. 한눈에\n\n## 0. 한눈에\n'
out="$(bb_gate t5_decoy)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "section_head_unknown" <<<"$out"; } \
  && ok "AC18: 두 줄에 걸친 미끼 머리(##\\n0. 한눈에) → red «section_head_unknown»" \
  || { no "AC18: 두 줄에 걸친 미끼 머리가 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
bb_variant t5_lone6 '\n\n## 6. 사용자 원문' '\n\n##\n6. 사용자 원문\n\n## 6. 사용자 원문'
out="$(bb_gate t5_lone6)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF "section_head_unknown" <<<"$out"; } \
  && ok "AC18: §6 앞의 두 줄 머리(##\\n6.) → red «section_head_unknown» (section6 과 절 판독이 같은 §6 을 본다)" \
  || { no "AC18: §6 앞의 두 줄 머리가 section_head_unknown 으로 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
for spec in 'a5_sub|## 7.1 끼운 소제목' 'a5_ar|## \u0667. 끼운 머리'; do
  IFS='|' read -r stem cut <<<"$spec"
  mkdir -p "$BB/$stem"; cp "$FX/interview-brief-valid.md" "$FX/interview-brief-valid.audit.md" "$BB/$stem/"
  python3 -I - "$BB/$stem/interview-brief-valid.audit.md" "$cut" <<'PY'
import json, sys
p = sys.argv[1]
cut = json.loads('"' + sys.argv[2] + '"')
t = open(p, encoding="utf-8").read()
new = t.replace("## 6. 사용자 원문\n\n", "## 6. 사용자 원문\n\n" + cut + "\n\n", 1)
if new == t:
    sys.exit("변형이 적용되지 않았다")
open(p, "w", encoding="utf-8").write(new)
PY
  out="$(bb_gate "$stem")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF "출처 표기 블록 부재" <<<"$out"; } \
    && ok "AC18: audit §6 출처 표기 앞의 끼운 머리(${stem}) → red (싣는 §6 에 출처 표기가 없다)" \
    || { no "AC18: audit §6 출처 표기 앞의 끼운 머리(${stem})가 막히지 않았다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
done
# --- 설계 2026-10-19-interview-open-research AC25: 번호 박힌 §5 위험 줄 -----------------------------------------------
ac3_pair k_stamped
sed -i.bak 's#^- 위험 — 숨은 가정 |#- 위험 K1 — 숨은 가정 |#' "$TMPD/k_stamped.md"; rm -f "$TMPD/k_stamped.md.bak"
grep -qF -- '- 위험 K1 — 숨은 가정 |' "$TMPD/k_stamped.md" \
  && ok "AC25(양성 대조): 위험 줄에 K1 을 박았다" || no "AC25: 위험 줄 변형이 적용되지 않았다"
out="$(ac3_gate k_stamped)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC25: 번호 박힌 위험 줄도 게이트를 지난다" \
  || { no "AC25: 번호 박힌 위험 줄이 막혔다 (rc=$rc)"; printf '    %s\n' "$out" | head -c 400; }
# --- 설계 2026-10-19-interview-open-research AC28: §4 강조 «» 는 「」 안내가 먼저 ------------------------------------
emph_pair() {  # $1 = stem, $2 = 바꿀 모양(head|body|fixed)
  ac3_pair "$1"
  python3 -I - "$TMPD/$1.md" "$2" <<'PY'
import sys
p, mode = sys.argv[1], sys.argv[2]
line = "- Next.js app-router SSR «nextjs-docs» — [취함] — 데이터 형태와 부합"
t = open(p, encoding="utf-8").read()
if mode == "head":
    new_line = line.replace("데이터 형태와 부합", "데이터 형태와 «중요» 부합", 1)
elif mode == "fixed":
    new_line = line.replace("데이터 형태와 부합", "데이터 형태와 「중요」 부합", 1)
else:
    new_line = line + "\n  «중요» 한 점"
new = t.replace(line, new_line, 1)
if new == t:
    sys.exit("변형이 적용되지 않았다")
open(p, "w", encoding="utf-8").write(new)
PY
}
ac28_before() { OUT="$1" python3 -I -c 'import os; o = os.environ["OUT"]; a = o.find("강조로 쓴 것이면 「」 로 바꾸고"); b = o.find("audit §7 에 그 키와"); print("ok" if 0 <= a < b else "no")'; }
emph_pair emph_head head; emph_pair emph_body body; emph_pair emph_fixed fixed
for c in emph_head emph_body; do
  out="$(python3 "$SCRIPT" gate "$TMPD/$c.md" 2>&1)"; rc=$?
  { [[ $rc -ne 0 ]] && [[ "$(ac28_before "$out")" == ok ]]; } \
    && ok "AC28: $c → 「」 안내가 키 선언 안내보다 먼저" || { no "AC28: $c 안내 순서 · 부재"; printf '    %s\n' "$out" | head -c 400; }
done
python3 "$SCRIPT" gate "$TMPD/emph_fixed.md" >/dev/null 2>&1 && ok "AC28 양의 짝: 「」 로 바꾸면 통과" || no "AC28: 「」 로 바꿔도 막힌다"

# === (설계 2026-10-19-interview-open-research) — 「외부 선례 무관」 닫힘(AC14) · §4 확인 꼬리(AC9) ===
# 쌍은 v2-valid 에서 만든다. irr_build <stem> <§4 에 넣을 줄|-> <S2 표지 ☑|🗣|->
#   §4 의 두 항목을 지우고, 둘째 인자가 있으면 그 줄을 §4 에 넣는다. audit §6 에는 늘 payload 와 같은 S1(🗣 첫 요청)을
#   싣는다 — irr_s1 이 「없는 S」가 아니라 「있지만 🗣」를 잰다. 셋째 인자가 있으면 payload §6 · audit §6 끝에
#   `- **S2** <표지> 선택 (외부 선례):` / `  > "외부 선례 무관"` 을 더한다.
irr_build() {
  cp "$FXV" "$TMPD/$1.md"; cp "${FXV%.md}.audit.md" "$TMPD/$1.audit.md"
  sed -i.bak "s|^audit_file:.*|audit_file: $1.audit.md|" "$TMPD/$1.md"; rm -f "$TMPD/$1.md.bak"
  sed -i.bak "s|^payload:.*|payload: $1.md|" "$TMPD/$1.audit.md"; rm -f "$TMPD/$1.audit.md.bak"
  python3 -I - "$TMPD/$1.md" "$TMPD/$1.audit.md" "$2" "$3" <<'PY' || no "irr_build: $1 변형이 적용되지 않았다"
import sys, pathlib
pp, ap, line, mark = sys.argv[1:5]
p = pathlib.Path(pp); s = p.read_text(encoding="utf-8")
a = pathlib.Path(ap); t = a.read_text(encoding="utf-8")
items = ("- Next.js app-router SSR «nextjs-docs» — [취함] — 데이터 형태와 부합 [→ OQ1]\n"
         "- 부분 하이드레이션 «islands» — [중립] — 이 결정과 무관 [→ 없음]\n")
if items not in s:
    sys.exit("§4 항목 둘을 찾지 못했다")
s = s.replace(items, "" if line == "-" else line + "\n", 1)
head = "## 7. 확산 원자료"
if head not in t:
    sys.exit("audit §7 머리를 찾지 못했다")
t = t.replace(head, '- **S1** 🗣 최초 요청:\n  > "대시보드가 너무 느려요."\n\n' + head, 1)
if mark != "-":
    anchor = f'- **S2** {mark} 선택 (외부 선례):\n  > "외부 선례 무관"\n'
    tail = '  > "대시보드가 너무 느려요."\n## 7. Next Action'
    if tail not in s:
        sys.exit("payload §6 끝을 찾지 못했다")
    s = s.replace(tail, tail.replace("\n## 7.", "\n" + anchor + "## 7.", 1), 1)
    t = t.replace(head, anchor + "\n" + head, 1)
p.write_text(s, encoding="utf-8"); a.write_text(t, encoding="utf-8")
PY
}
irr_run() { python3 "$SCRIPT" gate "$TMPD/$1.md" 2>/dev/null; }
IRR_WHY='이 레포 안의 정리 일이라 바깥 선례가 결정을 바꾸지 않는다'

# 양성 대조 — §4 항목만 지운 변형은 정확히 「empty」 하나로 red 다(다른 red 가 섞이면 아래 사례의 rc 가 무엇을 재는지 모른다).
irr_build irr_ctl - -
out="$(irr_run irr_ctl)"; rc=$?
assert_eq "$(python3 -I -c 'import json,sys; print(json.load(sys.stdin)["failures"])' <<<"$out")" \
  "['External Landscape empty (no entries and no web-disabled sentinel)']" \
  "AC14 irr_ctl: §4 항목만 지운 변형의 실패는 「External Landscape empty」 하나뿐이다 (rc=${rc})"

irr_build irr_ok "외부 선례 무관(@S2) — ${IRR_WHY}" ☑
out="$(irr_run irr_ok)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC14: ☑ 사용자 선택 S 로 닫은 「외부 선례 무관」 → 통과" || { no "AC14: ☑ 사례가 red"; printf '    %s\n' "$out"; }
irr_build irr_vs16 "외부 선례 무관(@S2) — ${IRR_WHY}" "$(printf '\342\230\221\357\270\217')"
out="$(irr_run irr_vs16)"; rc=$?
[[ $rc -eq 0 ]] && ok "AC14: 이체 선택자를 붙인 ☑(U+2611 U+FE0F)도 사용자 선택이다 → 통과" || { no "AC14: ☑+U+FE0F 사례가 red"; printf '    %s\n' "$out"; }
# 소스에 보이지 않는 이체 선택자를 그대로 심지 않는다 — check_brief.py 자신의 규칙(BODY_ITEM_RE 주석)대로 이스케이프로 쓴다.
vs16_n="$(LC_ALL=C grep -c "$(printf '\357\270\217')" "$SCRIPT" || true)"
assert_eq "$vs16_n" "0" "AC14: check_brief.py 에 이체 선택자(U+FE0F) 글자가 그대로 박힌 줄이 없다 (이스케이프로 쓴다)"
grep -q 'words\[0\]\.replace("[\]ufe0f", "") == "☑"' "$SCRIPT" \
  && ok "AC14(양의 짝): ☑ 판독이 이체 선택자를 이스케이프(\\ufe0f)로 뗀다" \
  || no "AC14(양의 짝): ☑ 판독의 이체 선택자 떼기가 이스케이프 꼴이 아니다"

irr_build irr_s1 "외부 선례 무관(@S1) — ${IRR_WHY}" ☑
irr_build irr_ghost "외부 선례 무관(@S9) — ${IRR_WHY}" ☑
irr_build irr_spoken "외부 선례 무관(@S2) — ${IRR_WHY}" 🗣
for c in irr_s1 irr_ghost irr_spoken; do
  out="$(irr_run "$c")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF '사용자 선택(☑)이 아니다' <<<"$out"; } && ok "AC14: ${c} → red(☑ 아님)" || { no "AC14: ${c} 가 통과했거나 사유가 다르다"; printf '    %s\n' "$out"; }
done

# 불릿으로 쓴 같은 꼴 — 「불릿 없이」를 먼저 말한다(출처키 없는 항목 red 보다 앞).
irr_build irr_bullet "- 외부 선례 무관(@S2) — ${IRR_WHY}" ☑
out="$(irr_run irr_bullet)"; rc=$?
first="$(python3 -I -c 'import json,sys; f=json.load(sys.stdin)["failures"]; print(f[0] if f else "")' <<<"$out")"
{ [[ $rc -ne 0 ]] && grep -qF '불릿 없이 한 줄로 쓴다' <<<"$first"; } \
  && ok "AC14: irr_bullet → red, 첫 실패가 「불릿 없이 한 줄로 쓴다」" \
  || { no "AC14: irr_bullet 이 통과했거나 첫 실패가 「불릿 없이」가 아니다 (rc=${rc})"; printf '    %s\n' "$out"; }

# 이미 실제 항목이 있는 §4 에 덧붙인 「외부 선례 무관」도 ☑ 가 아니면 red — 닫힘이 필요 없는 자리라도 거짓 출처 표시를 남기지 않는다.
cp "$FXV" "$TMPD/irr_extra.md"; cp "${FXV%.md}.audit.md" "$TMPD/irr_extra.audit.md"
sed -i.bak 's|^audit_file:.*|audit_file: irr_extra.audit.md|' "$TMPD/irr_extra.md"; rm -f "$TMPD/irr_extra.md.bak"
sed -i.bak 's|^payload:.*|payload: irr_extra.md|' "$TMPD/irr_extra.audit.md"; rm -f "$TMPD/irr_extra.audit.md.bak"
python3 -I - "$TMPD/irr_extra.md" "$IRR_WHY" "$TMPD/irr_extra.audit.md" <<'PY' || no "irr_extra 변형이 적용되지 않았다"
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
old = "\n## 5. 기각 · Blind Spots"
if old not in s:
    sys.exit("§5 머리를 찾지 못했다")
p.write_text(s.replace(old, f"외부 선례 무관(@S1) — {sys.argv[2]}\n" + old, 1), encoding="utf-8")
a = pathlib.Path(sys.argv[3]); t = a.read_text(encoding="utf-8")
head = "## 7. 확산 원자료"
if head not in t:
    sys.exit("audit §7 머리를 찾지 못했다")
a.write_text(t.replace(head, '- **S1** 🗣 최초 요청:\n  > "대시보드가 너무 느려요."\n\n' + head, 1), encoding="utf-8")
PY
grep -qF -- '- **S1** 🗣 최초 요청:' "$TMPD/irr_extra.audit.md" \
  && ok "AC14 irr_extra 전제: audit §6 에 S1 이 🗣 로 있다 (아래 red 가 「없는 S」가 아니라 「있지만 🗣」를 잰다)" \
  || no "AC14 irr_extra 전제: audit §6 에 S1 🗣 줄이 없다"
out="$(irr_run irr_extra)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF '사용자 선택(☑)이 아니다' <<<"$out"; } \
  && ok "AC14: 항목이 있는 §4 에 덧붙인 🗣 S 의 「외부 선례 무관」 → red(☑ 아님)" \
  || { no "AC14: 항목이 있는 §4 의 거짓 「외부 선례 무관」이 조용히 통과했다 (rc=${rc})"; printf '    %s\n' "$out"; }

# 인용 · 펜스 안의 같은 줄은 닫힘이 아니다 — §4 판독(`brief_body.section_text` 는 펜스를 벗긴다)과 열 0 규칙을 그대로 따른다.
irr_build irr_quote "> 외부 선례 무관(@S2) — ${IRR_WHY}" ☑
irr_build irr_fence "$(printf '```\n외부 선례 무관(@S2) — %s\n```' "$IRR_WHY")" ☑
for c in irr_quote irr_fence; do
  out="$(irr_run "$c")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF 'External Landscape empty' <<<"$out"; } \
    && ok "AC14: ${c} → 닫힘으로 읽지 않는다(empty)" \
    || { no "AC14: ${c} 가 닫힘으로 읽혔다 (rc=${rc})"; printf '    %s\n' "$out"; }
done

# AC9 — §4 항목 줄의 확인 꼬리. 결정 연결 앞이면 통과, 없어도 통과, 연결 뒤면 연결이 줄 끝이 아니라 red(양성 대조).
fresh_build() {   # fresh_build <stem> <바꿀 글> — v2-valid 첫 §4 항목의 「데이터 형태와 부합 [→ OQ1]」 을 바꾼다
  cp "$FXV" "$TMPD/$1.md"; cp "${FXV%.md}.audit.md" "$TMPD/$1.audit.md"
  sed -i.bak "s|^audit_file:.*|audit_file: $1.audit.md|" "$TMPD/$1.md"; rm -f "$TMPD/$1.md.bak"
  sed -i.bak "s|^payload:.*|payload: $1.md|" "$TMPD/$1.audit.md"; rm -f "$TMPD/$1.audit.md.bak"
  python3 -I - "$TMPD/$1.md" "$2" <<'PY' || no "fresh_build: $1 변형이 적용되지 않았다"
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
old = "데이터 형태와 부합 [→ OQ1]"
if s.count(old) != 1:
    sys.exit("바꿀 글이 정확히 하나가 아니다")
p.write_text(s.replace(old, sys.argv[2], 1), encoding="utf-8")
PY
}
fresh_build fresh_tag '데이터 형태와 부합 (1차 · 확인 2026-10-19) [→ OQ1]'
fresh_build fresh_tag2 '데이터 형태와 부합 (2차 · 확인 2026-10-19) [→ OQ1]'
fresh_build fresh_none '데이터 형태와 부합 [→ OQ1]'
fresh_build fresh_after '데이터 형태와 부합 [→ OQ1] (1차 · 확인 2026-10-19)'
for c in fresh_tag fresh_tag2 fresh_none; do
  out="$(irr_run "$c")"; rc=$?
  [[ $rc -eq 0 ]] && ok "AC9: ${c} → 통과" || { no "AC9: ${c} 가 red"; printf '    %s\n' "$out"; }
done
out="$(irr_run fresh_after)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -qF '결정 연결 없음' <<<"$out"; } \
  && ok "AC9 fresh_after(양성 대조): 확인 꼬리를 연결 뒤에 두면 red «결정 연결 없음»" \
  || { no "AC9 fresh_after: 연결 뒤 꼬리가 통과했거나 사유가 다르다 (rc=${rc})"; printf '    %s\n' "$out"; }
# --- F4(설계 2026-11-15-front-stage-exit §2 · AC4–AC7): audit §2 의 건너뜀 줄 ------------------------
# 줄 꼴은 `- 모델 판단으로 건너뜀 — <자리>: <이유>`, 자리는 다섯이다. 정상 쌍을 $TMPD 로 복사해 줄 하나씩만 바꾼다.
# rc 만 보지 않는다 — 실패는 사유 글자를, 통과는 advisory 글자(JSON `advisories` 와 stderr 둘 다)와 그 개수를 함께 본다.
SKP='모델 판단으로 건너뜀'
SKROAD='분해됨 — docs/superpowers/roadmaps/2026-11-15-sample/roadmap.md'
skip_adv() { printf '건너뜀 — %s: %s (모델 판단 — 사람이 확인할 것)' "$1" "$2"; }   # $1 = 자리, $2 = 이유
skip_edit() {  # $1 = stem, $2… = 변형(순서대로). 하나라도 안 먹으면 no 를 센다 — 아래 단언이 원래 쌍을 다시 재지 않게.
  python3 -I - "$TMPD/$1" "${@:2}" <<'PY' || no "F4/건너뜀: $1 변형이 적용되지 않았다 — 아래 단언이 공허하다"
import re, sys
stem, ops = sys.argv[1], sys.argv[2:]
ap, pp = stem + ".audit.md", stem + ".md"
a = open(ap, encoding="utf-8").read()
p = open(pp, encoding="utf-8").read()
MAP = r"^[-*] agent dispatch: coverage-mapper .*\n"


def sub1(rx, rep, t):
    t2, n = re.subn(rx, rep, t, count=1, flags=re.M)
    if n != 1:
        sys.exit("변형 실패: " + rx)
    return t2


def under(head, line, t):   # 절 머리 바로 아래(첫 줄)에 줄 하나를 넣는다
    return sub1("^(" + head + r"\n\n?)", lambda m: m.group(1) + line + "\n", t)


for op in ops:
    k, _, v = op.partition("=")
    if k == "add":          # audit §2 의 첫 줄로 넣는다(mapper 줄보다 앞)
        a = under(r"## 2\. Budget", v, a)
    elif k == "a5":         # audit §5 의 첫 줄로 넣는다(§2 밖)
        a = under(r"## 5\. 프로세스 로그", v, a)
    elif k == "del":        # 그 글자로 시작하는 불릿 줄 하나를 지운다
        a = sub1(r"^[-*] " + re.escape(v) + r".*\n", "", a)
    elif k == "mapper":     # mapper 데이터 줄의 계수 자리를 바꾼다
        a = sub1(r"coverage-mapper 1$", lambda m: "coverage-mapper " + v, a)
    elif k == "nomapper":
        a = sub1(MAP, "", a)
    elif k == "nosat":      # 포화 판정 · 사용자 종료 줄을 모두 지운다
        a, n = re.subn(r"^[-*] (포화 판정 \d+:|사용자 종료\(@S\d+\)).*\n", "", a, flags=re.M)
        if n < 1:
            sys.exit("변형 실패: 포화 줄이 없다")
    elif k == "sat":        # 포화 줄을 이 줄로 바꾼다
        a = sub1(r"^[-*] 포화 판정 \d+:.*$", lambda m: v, a)
    elif k == "row":        # row=<키>=<근거> — 원장의 닫힌 행 근거를 바꾼다
        key, _, ev = v.partition("=")
        a = sub1(r"^- " + re.escape(key) + r" — closed — .*$", lambda m: "- %s — closed — %s" % (key, ev), a)
    elif k == "p7":         # payload §7 의 첫 줄로 넣는다
        p = under(r"## 7\. Next Action", v + "\n", p)
    elif k == "p7end":      # payload §7 의 마지막 줄로 덧붙인다(§7 이 마지막 절이다)
        p = p.rstrip("\n") + "\n\n" + v + "\n"
    elif k == "p0":         # payload §0 의 첫 줄로 넣는다(§7 밖)
        p = under(r"## 0\. 한눈에", v + "\n", p)
    else:
        sys.exit("모르는 변형: " + op)
open(ap, "w", encoding="utf-8").write(a)
open(pp, "w", encoding="utf-8").write(p)
PY
}
skip_json() {  # $1 = gate stdout(JSON) → failures 줄들 · 구분 \x1e · advisories 줄들(한 줄에 하나). 못 읽은 쪽은 「(JSON 아님)」
  python3 -I -c 'import json, sys
try:
    d = json.loads(sys.argv[1])
except Exception:
    d = None
parts = []
for key in ("failures", "advisories"):
    try:
        parts.append("".join(str(x) + "\n" for x in d.get(key, [])).rstrip("\n"))
    except Exception:
        parts.append("(JSON 아님)")
sys.stdout.write("\x1e".join(parts))' "$1"
}
skip_run() {  # $1 = stem → out · rc · fl(실패 줄) · adv(advisory 줄) · nadv(건너뜀 advisory 수). stderr 는 $TMPD/$1.err
  out="$(python3 "$SCRIPT" gate "$TMPD/$1.md" 2>"$TMPD/$1.err")"; rc=$?
  local both
  both="$(skip_json "$out")" || both="(JSON 아님)"$'\x1e'"(JSON 아님)"
  fl="${both%%$'\x1e'*}"; adv="${both#*$'\x1e'}"
  nadv="$(grep -c '^건너뜀 — ' <<<"$adv")"
}
skip_pass() {  # $1 = stem, $2 = 라벨, $3… = 나와야 할 건너뜀 advisory 줄(글자 그대로 · 이것이 전부여야 한다)
  local good=1 a
  skip_run "$1"
  [[ $rc -eq 0 && -z "$fl" && "$nadv" == "$(($# - 2))" ]] || good=0
  for a in "${@:3}"; do
    grep -qxF -- "$a" <<<"$adv" || good=0
    grep -qxF -- "$a" "$TMPD/$1.err" || good=0
  done
  [[ $good -eq 1 ]] && ok "F4/건너뜀: $2 → 통과 · 건너뜀 advisory $(($# - 2))줄" \
    || { no "F4/건너뜀: $2 가 red 이거나 advisory 가 다르다 (rc=${rc} · 건너뜀 advisory ${nadv}줄)"; printf '    %s\n' "$out"; }
}
skip_fail() {  # $1 = stem, $2 = 라벨, $3 = 건너뜀 advisory 수, $4… = 실패 사유에 있어야 할 글자(전부)
  local good=1 w
  skip_run "$1"
  [[ $rc -ne 0 && "$nadv" == "$3" ]] || good=0
  for w in "${@:4}"; do grep -qF -- "$w" <<<"$fl" || good=0; done
  [[ $good -eq 1 ]] && ok "F4/건너뜀: $2 → red «${4}»" \
    || { no "F4/건너뜀: $2 가 통과했거나 사유 · advisory 수가 다르다 (rc=${rc} · 건너뜀 advisory ${nadv}줄)"; printf '    %s\n' "$out"; }
}

SKEV="${SKP} — 고칠 파일이 하나뿐이라 맹점 조사를 돌리지 않았다"
skip_base() {  # $1 = stem, $2 = 자리, $3… = 이어서 걸 변형 — 그 조사를 실제로 건너뛴 audit 꼴로 맞추고(조사 자리 셋. 리뷰 부품 둘은 그대로 둔다) 변형까지 skip_edit 한 번으로 건다
  local base=""
  case "$2" in
    "범위 조사") base="mapper=0" ;;
    "포화 판정") base=nosat ;;
    "맹점 조사") base="row=floor:blind_spot=${SKEV}" ;;
  esac
  if [[ -n "$base" ]]; then
    skip_edit "$1" "$base" "${@:3}"
  elif [[ $# -gt 2 ]]; then
    skip_edit "$1" "${@:3}"
  fi
}

# 양성 대조 — 정상 쌍은 건너뜀 줄 없이 통과하고 건너뜀 advisory 가 0줄이다. 아래 칸은 모두 여기서 줄 하나씩 움직인다.
ac3_pair sk_ctl
skip_pass sk_ctl "양성 대조: 건너뜀 줄 없는 정상 쌍"

# (1) 자리 다섯 × 문법 넷 + 나눈 일 — AC4 · AC6 · advisory
skn=0
for sp in "범위 조사" "맹점 조사" "포화 판정" "재비판" "codex"; do
  skn=$((skn + 1)); st="sk${skn}"
  ac3_pair "${st}_ok"; skip_base "${st}_ok" "${sp}" "add=- ${SKP} — ${sp}: 고칠 파일이 하나뿐인 작은 일"
  skip_pass "${st}_ok" "「${sp}」 줄 하나" "$(skip_adv "${sp}" '고칠 파일이 하나뿐인 작은 일')"
  # 나눈 일 — 같은 audit 에 payload §7 만 바꾼다. 통과하던 쌍이 실패로 갈린다.
  sk_sum="$(cksum < "$TMPD/${st}_ok.audit.md")"
  skip_edit "${st}_ok" "p7=${SKROAD}"
  { [[ "$(cksum < "$TMPD/${st}_ok.audit.md")" == "$sk_sum" ]] && grep -qxF -- "${SKROAD}" "$TMPD/${st}_ok.md"; } \
    && ok "F4/건너뜀(양성대조): 「${sp}」 — audit 은 그대로이고 payload §7 에만 분해됨 줄이 들어갔다" \
    || no "F4/건너뜀(양성대조): 「${sp}」 — 나눈 일 변형이 적용되지 않았거나 audit 이 바뀌었다"
  skip_fail "${st}_ok" "「${sp}」 줄 + 나눈 일" 1 '건너뜀 줄: 나눈 일은 건너뛸 수 없다'
  ac3_pair "${st}_unk"; skip_base "${st}_unk" "${sp}" "add=- ${SKP} — ${sp} 둘째: 작은 일"
  skip_fail "${st}_unk" "모르는 자리 「${sp} 둘째」" 0 "건너뜀 줄: §2 Budget: 건너뜀 줄의 자리 «${sp} 둘째» 를 모른다"
  ac3_pair "${st}_empty"; skip_base "${st}_empty" "${sp}" "add=- ${SKP} — ${sp}:"
  skip_fail "${st}_empty" "「${sp}」 빈 이유" 0 "건너뜀 줄: §2 Budget: 건너뜀 줄 «${sp}» 의 이유가 비었다"
  ac3_pair "${st}_blank"; skip_base "${st}_blank" "${sp}" "add=- ${SKP} — ${sp}:   "
  skip_fail "${st}_blank" "「${sp}」 공백뿐인 이유" 0 "건너뜀 줄: §2 Budget: 건너뜀 줄 «${sp}» 의 이유가 비었다"
  ac3_pair "${st}_dup"; skip_base "${st}_dup" "${sp}" "add=- ${SKP} — ${sp}: 둘째 이유" "add=- ${SKP} — ${sp}: 첫 이유"
  skip_fail "${st}_dup" "「${sp}」 두 줄" 1 "건너뜀 줄: §2 Budget: 건너뜀 줄 «${sp}» 가 두 줄 이상이다"
done

# (2) 문법 — 자리 집합 밖 · 형식 밖. 리뷰의 탐지는 건너뛸 수 있는 자리가 아니다.
skn=0
for bad in "탐지" "Codex" "범위조사" "읽어 보기"; do
  skn=$((skn + 1)); ac3_pair "sk_unk${skn}"; skip_edit "sk_unk${skn}" "add=- ${SKP} — ${bad}: 작은 일"
  skip_fail "sk_unk${skn}" "모르는 자리 「${bad}」" 0 "건너뜀 줄의 자리 «${bad}» 를 모른다"
done
skn=0
for bad in "${SKP} - 범위 조사: 작은 일" "${SKP} — 범위 조사 작은 일" "${SKP} — 범위 조사:작은 일" "${SKP}" "${SKP} — : 작은 일"; do
  skn=$((skn + 1)); ac3_pair "sk_form${skn}"; skip_edit "sk_form${skn}" "add=- ${bad}"
  skip_fail "sk_form${skn}" "형식 밖 「${bad}」" 0 '건너뜀 줄: §2 Budget: 건너뜀 줄이 형식 밖이다'
done
# 불릿 어휘는 형제와 같은 `[-*]` 다.
ac3_pair sk_star; skip_edit sk_star "add=* ${SKP} — codex: 작은 일"
skip_pass sk_star "«*» 불릿 건너뜀 줄" "$(skip_adv codex '작은 일')"
# 여러 줄 — 줄마다 advisory 한 줄, §2 에 적힌 순서대로.
ac3_pair sk_multi
skip_edit sk_multi nosat "add=- ${SKP} — 포화 판정: 셋째" "add=- ${SKP} — codex: 둘째" "add=- ${SKP} — 재비판: 첫째"
skip_pass sk_multi "건너뜀 줄 셋" "$(skip_adv 재비판 첫째)" "$(skip_adv codex 둘째)" "$(skip_adv '포화 판정' 셋째)"
assert_eq "$(grep '^건너뜀 — ' <<<"$adv")" "$(printf '%s\n%s\n%s' "$(skip_adv 재비판 첫째)" "$(skip_adv codex 둘째)" "$(skip_adv '포화 판정' 셋째)")" \
  "F4/건너뜀: advisory 는 §2 에 적힌 순서대로 나온다"

# (3) 범위 조사 — `coverage-mapper 0` 은 `범위 조사` 줄이 있을 때만 통과한다(AC5). 줄만 지우면 실패한다.
ac3_pair sk_map; skip_edit sk_map "mapper=0" "add=- ${SKP} — 범위 조사: 고칠 파일이 하나뿐"
{ grep -qE '^- agent dispatch: coverage-mapper 0$' "$TMPD/sk_map.audit.md" && ! grep -q 'unavailable' "$TMPD/sk_map.audit.md"; } \
  && ok "F4/건너뜀(양성대조): mapper 줄이 사유 없는 0 이다" || no "F4/건너뜀(양성대조): mapper 0 변형이 적용되지 않았다"
skip_pass sk_map "coverage-mapper 0 + 「범위 조사」 줄" "$(skip_adv '범위 조사' '고칠 파일이 하나뿐')"
grep -q 'coverage-mapper' <<<"$adv" \
  && no "F4/건너뜀: 범위 조사 건너뜀이 unavailable advisory 로도 나왔다" || ok "F4/건너뜀: 범위 조사 건너뜀은 건너뜀 advisory 한 줄로만 나온다"
skip_edit sk_map "del=${SKP} — 범위 조사"
skip_fail sk_map "같은 쌍에서 「범위 조사」 줄만 지움" 0 'coverage-mapper budget: §2 Budget: coverage-mapper 0 without unavailable reason'
ac3_pair sk_map_other; skip_edit sk_map_other "mapper=0" "add=- ${SKP} — 재비판: 작은 일"
skip_fail sk_map_other "coverage-mapper 0 + 다른 자리(재비판) 줄" 1 'coverage-mapper 0 without unavailable reason'
ac3_pair sk_map_bad; skip_edit sk_map_bad "mapper=0" "add=- ${SKP} — 범위 조사:"
skip_fail sk_map_bad "coverage-mapper 0 + 이유가 빈 「범위 조사」 줄(문법 실패 줄은 완화를 열지 않는다)" 0 \
  '건너뜀 줄 «범위 조사» 의 이유가 비었다' 'coverage-mapper 0 without unavailable reason'
ac3_pair sk_map_mid; skip_edit sk_map_mid "mapper=0" "add=- 메모 — ${SKP} — 범위 조사: 작은 일"
skip_fail sk_map_mid "coverage-mapper 0 + 줄 머리가 아닌 자리의 건너뜀 글" 0 'coverage-mapper 0 without unavailable reason'
ac3_pair sk_map_s5; skip_edit sk_map_s5 "mapper=0" "a5=- ${SKP} — 범위 조사: 작은 일"
skip_fail sk_map_s5 "coverage-mapper 0 + §2 밖(§5)의 건너뜀 줄" 0 'coverage-mapper 0 without unavailable reason'
# mapper 줄 자체가 없으면 건너뜀 줄이 있어도 실패 — 그리고 건너뜀 줄 이유의 `coverage-mapper <k>` 가 mapper 줄을 대신 지지 않는다.
skn=0
for why in "작은 일" "coverage-mapper 3 번 부를 일이 아니다" "coverage-mapper 0 (unavailable: 도구 부재) 와 같다"; do
  skn=$((skn + 1)); ac3_pair "sk_ev${skn}"; skip_edit "sk_ev${skn}" "add=- ${SKP} — 범위 조사: ${why}" nomapper
  ! grep -q '^[-*] agent dispatch: coverage-mapper' "$TMPD/sk_ev${skn}.audit.md" \
    && ok "F4/건너뜀(양성대조): mapper 데이터 줄이 없다(이유 「${why}」)" || no "F4/건너뜀(양성대조): mapper 줄 삭제가 적용되지 않았다"
  skip_fail "sk_ev${skn}" "mapper 줄 없음 + 「범위 조사」 줄(이유 「${why}」)" 1 'coverage-mapper budget: §2 Budget: coverage-mapper <k> line missing'
done
# AC7 — `(unavailable:)` 의 빈 이유는 실패. 양의 짝: 이유가 있으면 지금처럼 advisory 통과.
skn=0
for un in "(unavailable:)" "(unavailable:   )" "(unavailable: )"; do
  skn=$((skn + 1)); ac3_pair "sk_un${skn}"; skip_edit "sk_un${skn}" "mapper=0 ${un}"
  skip_fail "sk_un${skn}" "coverage-mapper 0 ${un}" 0 'coverage-mapper budget: §2 Budget: coverage-mapper 0 (unavailable:) 의 사유가 비었다'
done
ac3_pair sk_un_ok; skip_edit sk_un_ok "mapper=0 (unavailable: Agent 도구 부재)"
skip_pass sk_un_ok "coverage-mapper 0 (unavailable: Agent 도구 부재)"
grep -qxF 'coverage-mapper 0 (unavailable: Agent 도구 부재) — 범위 조사 에이전트를 부르지 않고 통과했다 (사람이 확인할 것)' <<<"$adv" \
  && ok "F4/건너뜀: 이유가 있는 unavailable 은 지금처럼 advisory 로 통과한다" \
  || { no "F4/건너뜀: 이유가 있는 unavailable 의 advisory 가 없다"; printf '    %s\n' "$out"; }
ac3_pair sk_un_skip; skip_edit sk_un_skip "mapper=0 (unavailable:)" "add=- ${SKP} — 범위 조사: 작은 일"
skip_fail sk_un_skip "(unavailable:) 빈 이유 + 「범위 조사」 줄(건너뜀 줄이 빈 괄호를 구하지 않는다)" 1 'coverage-mapper 0 (unavailable:) 의 사유가 비었다'

# (4) 포화 판정 — 판정 줄이 하나도 없을 때만 `포화 판정` 줄이 통과시킨다(AC5). 판정 줄이 있으면 지금 규칙 그대로다.
ac3_pair sk_sat; skip_edit sk_sat nosat "add=- ${SKP} — 포화 판정: 조사 한 번으로 끝난 일"
grep -qE '^[-*] (포화 판정 [0-9]+:|사용자 종료\(@S)' "$TMPD/sk_sat.audit.md" \
  && no "F4/건너뜀(양성대조): 포화 판정 줄이 남아 있다 — 아래 통과 단언이 공허하다" || ok "F4/건너뜀(양성대조): 판정 줄이 하나도 없다"
skip_pass sk_sat "판정 줄 없음 + 「포화 판정」 줄" "$(skip_adv '포화 판정' '조사 한 번으로 끝난 일')"
skip_edit sk_sat "del=${SKP} — 포화 판정"
skip_fail sk_sat "같은 쌍에서 「포화 판정」 줄만 지움" 0 'saturation: §2 Budget: 포화 판정 줄 없음'
ac3_pair sk_sat_other; skip_edit sk_sat_other nosat "add=- ${SKP} — codex: 작은 일"
skip_fail sk_sat_other "판정 줄 없음 + 다른 자리(codex) 줄" 1 'saturation: §2 Budget: 포화 판정 줄 없음'
skn=0
for spec in "- 포화 판정 1: 아직 — 빈 곳 2개|마지막 포화 판정이 «아직»" \
            "- 포화 판정 1: 판정 불가(Agent 도구 부재) — 조사 계속(@S2)|판정 불가 뒤 사용자가 조사 계속을 골랐는데" \
            "- 포화 판정 1: 대충 끝났다|포화 판정 줄이 형식 밖이다"; do
  skn=$((skn + 1)); ac3_pair "sk_sat${skn}"
  skip_edit "sk_sat${skn}" "sat=${spec%%|*}" "add=- ${SKP} — 포화 판정: 작은 일"
  skip_fail "sk_sat${skn}" "판정 줄 「${spec%%|*}」 + 「포화 판정」 줄(건너뜀 줄이 구해 주지 않는다)" 1 "saturation: §2 Budget: ${spec##*|}"
done

# (5) 맹점 조사 — 맹점 차원만, 근거가 건너뜀으로 시작하고 `맹점 조사` 줄이 있을 때 앵커 요구를 면제한다(AC5).
SKNOLINE='floor:blind_spot 근거가 「모델 판단으로 건너뜀」 인데 audit §2 에 `맹점 조사` 건너뜀 줄이 없다'
ac3_pair sk_bs; skip_edit sk_bs "row=floor:blind_spot=${SKEV}" "add=- ${SKP} — 맹점 조사: 고칠 파일이 하나뿐"
sk_row="$(grep -E '^- floor:blind_spot — closed — ' "$TMPD/sk_bs.audit.md")"
{ [[ -z "$sk_row" ]] || grep -qE '(^|[^A-Za-z])S[0-9]' <<<"$sk_row"; } \
  && no "F4/건너뜀(양성대조): 맹점 행에 S 앵커가 남아 있다 — 아래 통과 단언이 공허하다" || ok "F4/건너뜀(양성대조): 맹점 행 근거에 S 앵커가 없다"
skip_pass sk_bs "앵커 없는 맹점 근거(건너뜀) + 「맹점 조사」 줄" "$(skip_adv '맹점 조사' '고칠 파일이 하나뿐')"
skip_edit sk_bs "del=${SKP} — 맹점 조사"
skip_fail sk_bs "같은 쌍에서 「맹점 조사」 줄만 지움" 0 "coverage anchors:" "${SKNOLINE}"
ac3_pair sk_bs_other; skip_edit sk_bs_other "row=floor:blind_spot=${SKEV}" "add=- ${SKP} — 범위 조사: 작은 일"
skip_fail sk_bs_other "맹점 근거(건너뜀) + 다른 자리(범위 조사) 줄" 1 "${SKNOLINE}"
ac3_pair sk_bs_anch; skip_edit sk_bs_anch "row=floor:blind_spot=${SKEV} (@S1)"
skip_fail sk_bs_anch "맹점 근거(건너뜀)가 실재 S 를 인용해도 「맹점 조사」 줄이 없으면 실패" 0 "${SKNOLINE}"
ac3_pair sk_bs_plain; skip_edit sk_bs_plain "row=floor:blind_spot=§5 cold-start 위험" "add=- ${SKP} — 맹점 조사: 작은 일"
skip_fail sk_bs_plain "근거가 건너뜀으로 시작하지 않으면 「맹점 조사」 줄이 있어도 앵커 요구" 1 'floor:blind_spot evidence cites no S<N> anchor'
ac3_pair sk_bs_mid; skip_edit sk_bs_mid "row=floor:blind_spot=§5 위험 — ${SKP}" "add=- ${SKP} — 맹점 조사: 작은 일"
skip_fail sk_bs_mid "근거 가운데의 건너뜀 글은 면제를 열지 않는다" 1 'floor:blind_spot evidence cites no S<N> anchor'
ac3_pair sk_bs_dangle; skip_edit sk_bs_dangle "row=floor:blind_spot=${SKEV} (@S77)" "add=- ${SKP} — 맹점 조사: 작은 일"
skip_fail sk_bs_dangle "면제된 맹점 근거가 없는 S 를 인용" 1 'floor:blind_spot evidence anchor S77 not found'
# 다른 차원은 같은 근거를 써도 앵커를 요구한다(맹점 행은 면제된 꼴로 두어 그 차원의 사유만 남긴다).
skn=0
for key in "floor:landscape" "floor:root_problem" "derived:rendering-strategy"; do
  skn=$((skn + 1)); ac3_pair "sk_fl${skn}"
  skip_edit "sk_fl${skn}" "row=floor:blind_spot=${SKEV}" "row=${key}=${SKEV}" "add=- ${SKP} — 맹점 조사: 작은 일"
  skip_fail "sk_fl${skn}" "${key} 근거(건너뜀) + 「맹점 조사」 줄" 1 "${key} evidence cites no S<N> anchor"
done

# (6) 나눈 일 — 판독은 로드맵 잡기의 PR 펜스의 awk 와 같은 줄을 고른다: `## 7.` 절 안에서 앞의 빈칸 · 탭과 `- ` · 백틱을 뗀 줄이 `분해됨 — ` 로 시작.
# 양의 짝: 나눈 일이어도 건너뜀 줄이 없으면 통과한다.
ac3_pair sk_split; skip_edit sk_split "p7=${SKROAD}"
skip_pass sk_split "나눈 일 + 건너뜀 줄 없음"
skn=0
for op in "p7=- ${SKROAD}" "p7=\`${SKROAD}\`" "p7=  ${SKROAD}" "p7=- \`${SKROAD}\`" "p7end=${SKROAD}"; do
  skn=$((skn + 1)); ac3_pair "sk_sp${skn}"; skip_edit "sk_sp${skn}" "$op" "add=- ${SKP} — 재비판: 작은 일"
  skip_fail "sk_sp${skn}" "나눈 일(${op%%=*} 「${op#*=}」) + 건너뜀 줄" 1 '건너뜀 줄: 나눈 일은 건너뛸 수 없다'
done
# §7 밖의 같은 글자 · §7 안의 줄 머리가 아닌 글자는 나눈 일이 아니다.
skn=0
for op in "p0=${SKROAD}" "p7=(분해된 일이면 첫 줄은 \`분해됨 — <로드맵 경로>\` 이다.)"; do
  skn=$((skn + 1)); ac3_pair "sk_nsp${skn}"; skip_edit "sk_nsp${skn}" "$op" "add=- ${SKP} — 재비판: 작은 일"
  grep -qF -- '분해됨 — ' "$TMPD/sk_nsp${skn}.md" \
    && ok "F4/건너뜀(양성대조): payload 에 「분해됨 — 」 글자가 있다(${op%%=*})" || no "F4/건너뜀(양성대조): 분해됨 글자 변형이 적용되지 않았다"
  skip_pass "sk_nsp${skn}" "나눈 일이 아닌 「분해됨 — 」 글자(${op%%=*}) + 건너뜀 줄" "$(skip_adv 재비판 '작은 일')"
done
# 문법이 틀린 건너뜀 줄도 「하나라도」 에 든다 — 두 사유가 함께 나온다.
ac3_pair sk_split_bad; skip_edit sk_split_bad "p7=${SKROAD}" "add=- ${SKP} — 탐지: 작은 일"
skip_fail sk_split_bad "나눈 일 + 문법이 틀린 건너뜀 줄" 0 '건너뜀 줄: 나눈 일은 건너뛸 수 없다' '건너뜀 줄의 자리 «탐지» 를 모른다'

# (8) 돌린 조사의 건너뜀 줄이 남으면 실패한다 — 그 줄만 지우면 통과한다. 리뷰 부품 둘에는 이 검사가 없다((1) 의 통과 칸).
SKCF_MAP='건너뜀 줄: §2 Budget: `범위 조사` 건너뜀 줄이 있는데 mapper 줄이 coverage-mapper'
SKCF_SAT='건너뜀 줄: §2 Budget: `포화 판정` 건너뜀 줄이 있는데 포화 판정 · 사용자 종료 줄이'
SKCF_BS='건너뜀 줄: §2 Budget: `맹점 조사` 건너뜀 줄이 있는데 audit §1 의 floor:blind_spot 근거가 「모델 판단으로 건너뜀」 으로 시작하지 않는다 — 맹점 조사를 돌렸으면 그 건너뜀 줄을 지운다'
ac3_pair sk_cf_map; skip_edit sk_cf_map "add=- ${SKP} — 범위 조사: 작은 일"
skip_fail sk_cf_map "coverage-mapper 1 + 「범위 조사」 줄" 1 "${SKCF_MAP} 1 이다 — 범위 조사를 돌렸으면 그 건너뜀 줄을 지운다"
skip_edit sk_cf_map "del=${SKP} — 범위 조사"
skip_pass sk_cf_map "같은 쌍에서 남은 「범위 조사」 줄만 지움"
ac3_pair sk_cf_map3; skip_edit sk_cf_map3 "mapper=3" "add=- ${SKP} — 범위 조사: 작은 일"
skip_fail sk_cf_map3 "coverage-mapper 3 + 「범위 조사」 줄" 1 "${SKCF_MAP} 3 이다"
ac3_pair sk_cf_sat; skip_edit sk_cf_sat "add=- ${SKP} — 포화 판정: 작은 일"
skip_fail sk_cf_sat "통과 꼴 판정 줄(포화) + 「포화 판정」 줄" 1 "${SKCF_SAT} 1개 있다 — 판정했거나 사용자가 끝냈으면 그 건너뜀 줄을 지운다"
grep -q '^saturation:' <<<"$fl" \
  && no "F4/건너뜀: 통과 꼴 판정 줄인데 포화 검사도 실패했다 — 모순 사유만 나와야 한다" || ok "F4/건너뜀: 통과 꼴 판정 줄 + 「포화 판정」 줄의 실패는 모순 사유 하나다"
skip_edit sk_cf_sat "del=${SKP} — 포화 판정"
skip_pass sk_cf_sat "같은 쌍에서 남은 「포화 판정」 줄만 지움"
ac3_pair sk_cf_stop; skip_edit sk_cf_stop "sat=- 사용자 종료(@S2) — 포화 판정 전" "add=- ${SKP} — 포화 판정: 작은 일"
skip_fail sk_cf_stop "사용자 종료 줄 + 「포화 판정」 줄" 1 "${SKCF_SAT} 1개 있다"
ac3_pair sk_cf_bs; skip_edit sk_cf_bs "add=- ${SKP} — 맹점 조사: 작은 일"
skip_fail sk_cf_bs "실재 S 를 인용한 맹점 근거 + 「맹점 조사」 줄" 1 "${SKCF_BS}"
skip_edit sk_cf_bs "del=${SKP} — 맹점 조사"
skip_pass sk_cf_bs "같은 쌍에서 남은 「맹점 조사」 줄만 지움"
ac3_pair sk_cf_frozen; skip_edit sk_cf_frozen "row=floor:blind_spot=사용자-승인 박제(@S1) — §Open Questions 참조" "add=- ${SKP} — 맹점 조사: 작은 일"
skip_fail sk_cf_frozen "박제로 닫은 맹점 근거 + 「맹점 조사」 줄" 1 "${SKCF_BS}"

# (9) 입력 꼴 — `*` 불릿과 들여 쓴 불릿은 `-` 불릿과 같은 판정을 받는다(mapper · 포화 판정 줄의 형제 관례).
skn=0
for form in "* " "  - " "  * "; do
  skn=$((skn + 1)); st="sk_f${skn}"
  ac3_pair "${st}_adv"; skip_edit "${st}_adv" "add=${form}${SKP} — 재비판: 작은 일"
  grep -qxF -- "${form}${SKP} — 재비판: 작은 일" "$TMPD/${st}_adv.audit.md" \
    && ok "F4/건너뜀(양성대조): 건너뜀 줄이 「${form}」 꼴로 들어갔다" || no "F4/건너뜀(양성대조): 「${form}」 꼴 변형이 적용되지 않았다"
  skip_pass "${st}_adv" "「${form}」 꼴 건너뜀 줄" "$(skip_adv 재비판 '작은 일')"
  ac3_pair "${st}_unk"; skip_edit "${st}_unk" "add=${form}${SKP} — 탐지: 작은 일"
  skip_fail "${st}_unk" "「${form}」 꼴 모르는 자리" 0 '건너뜀 줄의 자리 «탐지» 를 모른다'
  ac3_pair "${st}_empty"; skip_edit "${st}_empty" "add=${form}${SKP} — codex:"
  skip_fail "${st}_empty" "「${form}」 꼴 빈 이유" 0 '건너뜀 줄 «codex» 의 이유가 비었다'
  ac3_pair "${st}_dup"; skip_edit "${st}_dup" "add=${form}${SKP} — codex: 둘째" "add=- ${SKP} — codex: 첫째"
  skip_fail "${st}_dup" "「- 」 꼴과 「${form}」 꼴이 같은 자리 두 줄" 1 '건너뜀 줄 «codex» 가 두 줄 이상이다'
  ac3_pair "${st}_map"; skip_edit "${st}_map" "mapper=0" "add=${form}${SKP} — 범위 조사: 작은 일"
  skip_pass "${st}_map" "「${form}」 꼴 「범위 조사」 줄 + coverage-mapper 0" "$(skip_adv '범위 조사' '작은 일')"
  ac3_pair "${st}_sat"; skip_edit "${st}_sat" nosat "add=${form}${SKP} — 포화 판정: 작은 일"
  skip_pass "${st}_sat" "「${form}」 꼴 「포화 판정」 줄 + 판정 줄 없음" "$(skip_adv '포화 판정' '작은 일')"
  ac3_pair "${st}_bs"; skip_edit "${st}_bs" "row=floor:blind_spot=${SKEV}" "add=${form}${SKP} — 맹점 조사: 작은 일"
  skip_pass "${st}_bs" "「${form}」 꼴 「맹점 조사」 줄 + 건너뜀 근거" "$(skip_adv '맹점 조사' '작은 일')"
  ac3_pair "${st}_cf"; skip_edit "${st}_cf" "add=${form}${SKP} — 범위 조사: 작은 일"
  skip_fail "${st}_cf" "「${form}」 꼴 「범위 조사」 줄 + coverage-mapper 1" 1 "${SKCF_MAP} 1 이다"
  ac3_pair "${st}_split"; skip_edit "${st}_split" "p7=${SKROAD}" "add=${form}${SKP} — codex: 작은 일"
  skip_fail "${st}_split" "「${form}」 꼴 건너뜀 줄 + 나눈 일" 1 '건너뜀 줄: 나눈 일은 건너뛸 수 없다'
done
# 이유 글의 판정 줄 글자는 판정 줄을 대신 지지 않는다 — 진짜 판정 줄도 `포화 판정` 건너뜀 줄도 없으면 여전히 「줄 없음」 이다.
skn=0
for why in "포화 판정 1: 포화 — 조사가 새로 연 것이 없다" "사용자 종료(@S2) — 포화 판정 전"; do
  skn=$((skn + 1)); ac3_pair "sk_why${skn}"; skip_edit "sk_why${skn}" nosat "add=- ${SKP} — 재비판: ${why}"
  { ! grep -qE '^[-*] (포화 판정 [0-9]+:|사용자 종료\(@S)' "$TMPD/sk_why${skn}.audit.md" && grep -qF -- "${why}" "$TMPD/sk_why${skn}.audit.md"; } \
    && ok "F4/건너뜀(양성대조): 판정 줄 글자는 건너뜀 줄의 이유에만 있다(「${why}」)" || no "F4/건너뜀(양성대조): 이유 글 변형이 적용되지 않았다"
  skip_fail "sk_why${skn}" "판정 줄 없음 + 이유에 「${why}」 를 적은 재비판 줄" 1 'saturation: §2 Budget: 포화 판정 줄 없음'
done
# 자리와 이유는 첫 `: ` 에서만 가른다 — 이유 글의 `: ` · ` — ` 는 글자 그대로 advisory 에 나온다.
SKLONG='한도: 남음 — 그래도 작은 일: 파일 하나 — 끝'
ac3_pair sk_long; skip_edit sk_long "add=- ${SKP} — codex: ${SKLONG}"
skip_pass sk_long "이유에 「: 」 와 「 — 」 가 여럿" "$(skip_adv codex "${SKLONG}")"

# (7) 출하 템플릿 — §2 설명 산문이 건너뜀 줄 꼴을 가르치지만 그대로 옮긴 audit 은 건너뜀으로 읽히지 않는다.
grep -qF -- "${SKP}" "$REPO_ROOT/plugins/spec-distill/templates/interview-audit-template.md" \
  && ok "F4/건너뜀(양성대조): 출하 audit 템플릿이 건너뜀 줄 꼴을 적는다" || no "F4/건너뜀(양성대조): 출하 audit 템플릿에 건너뜀 줄 설명이 없다 — 아래 단언이 공허하다"
skip_run tpl
{ [[ $rc -eq 0 && "$nadv" == "0" ]]; } \
  && ok "F4/건너뜀: 채운 출하 템플릿 쌍은 건너뜀 advisory 없이 통과한다(설명 산문은 판정에 참여하지 않는다)" \
  || { no "F4/건너뜀: 출하 템플릿이 건너뜀으로 읽혔거나 red 다 (rc=${rc} · 건너뜀 advisory ${nadv}줄)"; printf '    %s\n' "$out"; }
# --- AC3(글): SKILL.md · 틀이 적으라는 글자를 그대로 넣은 brief 가 게이트를 통과한다 ----------------
# 글자는 여기 다시 적지 않고 뽑는다. 뽑힌 것이 없으면 실패다.
ci_skill="$REPO_ROOT/plugins/spec-distill/skills/context-build/SKILL.md"
ci_research="$REPO_ROOT/plugins/spec-distill/skills/context-build/references/research.md"

# 일찍 끝낸 근거 — 「나가는 문」 절의 근거 글에서 <n> 을 정상 쌍에 있는 발화 번호(2)로 바꿔 원장 근거 칸에 넣는다.
exit_sec="$(awk '/^### 나가는 문은/{f=1;print;next} /^##/{f=0} f' "$ci_skill")"
pin="$(grep -oE '`사용자-승인 박제\([^`]*`' <<<"$exit_sec" | head -n 1 | tr -d '`')"
if [[ -z "$pin" ]]; then
  no "AC3(글): SKILL.md 「나가는 문」 절에서 「사용자-승인 박제(…)」 글자를 뽑지 못했다"
else
  ph='<n>'
  ac3_pair w_pin; skip_edit w_pin "row=floor:open_questions=${pin//$ph/2}"
  out="$(ac3_gate w_pin)"; rc=$?
  [[ $rc -eq 0 ]] && ok "AC3(글): SKILL.md 의 일찍 끝낸 근거 글자가 게이트를 통과" \
    || { no "AC3(글): SKILL.md 의 일찍 끝낸 근거 글자(${pin})가 red"; printf '    %s\n' "$out"; }
fi
ac3_pair w_pin_neg; skip_edit w_pin_neg 'row=floor:open_questions=사용자-승인 박제(@사용자 종료 요청) — §Open Questions 참조'
out="$(ac3_gate w_pin_neg)"; rc=$?
{ [[ $rc -ne 0 ]] && grep -q 'floor:open_questions evidence cites no S' <<<"$out"; } \
  && ok "AC3(글): 번호 없는 「@사용자 종료 요청」 근거 → red" || no "AC3(글): 번호 없는 근거가 통과했거나 사유가 다르다"

# 조사 agent 부재 — research.md 가 적으라는 줄을 그대로 audit §2 의 mapper 줄 자리에 넣는다(<이유> 만 채운다).
for why in '<이유>' '계약 배달 실패'; do
  ml="$(grep -oE "\`(- )?coverage-mapper 0 \\(unavailable: ${why}\\)\`" "$ci_research" | head -n 1 | tr -d '`')"
  if [[ -z "$ml" ]]; then
    no "AC3(글): research.md 에서 「coverage-mapper 0 (unavailable: ${why})」 글자를 뽑지 못했다"; continue
  fi
  ph='<이유>'; st=w_map; [[ "$why" == "$ph" ]] || st=w_map_claims
  mapper_swap "$st" "${ml//$ph/Agent 도구 부재}"$'\n'"${SATOK}"
  out="$(ac3_gate "$st")"; rc=$?
  [[ $rc -eq 0 ]] && ok "AC3(글): SKILL.md 의 조사 agent 부재 줄(${why})이 게이트를 통과" \
    || { no "AC3(글): SKILL.md 의 조사 agent 부재 줄(${ml})이 red"; printf '    %s\n' "$out"; }
  mapper_swap "${st}_neg" "${ml%% (unavailable*}"$'\n'"${SATOK}"
  out="$(ac3_gate "${st}_neg")"; rc=$?
  { [[ $rc -ne 0 ]] && grep -qF 'coverage-mapper 0 without unavailable reason' <<<"$out"; } \
    && ok "AC3(글): 같은 줄에서 이유를 뗀 coverage-mapper 0 → red (${why})" \
    || { no "AC3(글): 이유를 뗀 줄이 통과했거나 사유가 다르다 (${why})"; printf '    %s\n' "$out"; }
done

# 틀의 이름 — brief 틀의 audit_file: 와 audit 틀의 payload: 에 <줄기> 를 채운 이름의 쌍이 옛 · 새 꼴 모두 통과한다.
tpl_af="$(sed -n 's/^audit_file:[[:space:]]*\([^[:space:]#]*\).*/\1/p' "$REPO_ROOT/plugins/spec-distill/templates/interview-brief-template.md" | head -n 1)"
tpl_pl="$(sed -n 's/^payload:[[:space:]]*\([^[:space:]#]*\).*/\1/p' "$REPO_ROOT/plugins/spec-distill/templates/interview-audit-template.md" | head -n 1)"
ph='<줄기>'
if [[ "$tpl_af" != *"$ph"* || "$tpl_pl" != *"$ph"* ]]; then
  no "AC3(글): 틀의 audit_file: 「${tpl_af}」 · payload: 「${tpl_pl}」 에 <줄기> 자리표가 없다"
fi
for stem in 2026-01-01-x-interview 2026-01-01-x-context; do
  af="${tpl_af//$ph/$stem}"; pl="${tpl_pl//$ph/$stem}"
  rm -rf "$TMPD/w_tpl"; mkdir "$TMPD/w_tpl" || exit 1
  sed "s|^audit_file:.*|audit_file: ${af}|" "$FX/interview-brief-valid.md" > "$TMPD/w_tpl/${stem}.md"
  sed "s|^payload:.*|payload: ${pl}|" "$FX/interview-brief-valid.audit.md" > "$TMPD/w_tpl/${af}"
  out="$(python3 "$SCRIPT" gate "$TMPD/w_tpl/${stem}.md" 2>/dev/null)"; rc=$?
  [[ $rc -eq 0 ]] && ok "AC3(글): 틀의 이름 꼴에 줄기 ${stem} 를 채운 쌍이 통과" \
    || { no "AC3(글): 틀의 이름 꼴에 줄기 ${stem} 를 채운 쌍이 red"; printf '    %s\n' "$out"; }
done
finish

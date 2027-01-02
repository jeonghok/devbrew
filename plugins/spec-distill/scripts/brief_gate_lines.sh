#!/usr/bin/env bash
# brief_gate_lines.sh <PAYLOAD 절대경로> — 끊긴 마무리를 이을 때, 끝 질문에 실을 리뷰의 줄을 리뷰 기록에서 다시 낸다.
# 리뷰 표지를 잡고(이미 이 세션 것이면 그대로) 게이트 전문 파일을 다시 쓴 뒤 결과 글 · 「전문:」 줄 · brief 리뷰 경고의 짧은 줄을 차례로 낸다.
# 표지는 풀지 않는다 — 뒤이어 도는 brief_advice.sh list 가 푼다.
# 다른 세션의 표지이거나 원장이 없거나 세션 번호를 모르거나 원장 · brief · audit · 상태 파일의 경로가 링크를 거치면 아무것도 쓰지 않고 그 사실을 한 줄로 내고 3 으로 끝난다.
# 경고를 모은 파일이 링크이거나 보통 파일이 아니면 읽지 않고, 그 사실을 한 줄 싣고 계속한다. 결과 글을 내지 못하면 엔진의 종료 코드로, 인자가 틀리면 2 로 끝난다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
case "$#:${1:-}" in 1:/*) ;; *) echo "[spec-distill] 결과 글 인자 오류 — brief_gate_lines.sh <PAYLOAD 절대경로> 로 다시 불러라(받은 인자 ${#}개)." >&2; exit 2 ;; esac
PAYLOAD="$1"
AUDIT="${PAYLOAD%.md}.audit.md"
STATE="${PAYLOAD%.md}.state.md"
stop() { echo "[spec-distill] 리뷰의 결과 글을 다시 내지 않았다 — $1"; exit 3; }
harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "$PAYLOAD" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "$PAYLOAD" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
[ -n "$harness_sid" ] || stop "세션 번호를 몰라 리뷰 표지를 잡을 수 없다."
[ -n "${STATE_DIR:-}" ] || stop "리뷰 원장의 자리를 확인하지 못했다(위 사유)."
python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR/docreview-state.md" || stop "리뷰 원장이 링크이거나 작업 트리 밖이다(위 사유)."
[ -f "$STATE_DIR/docreview-state.md" ] || stop "brief 리뷰 원장을 찾지 못했다(STATE_DIR='${STATE_DIR}')."
wt_top="$(python3 "$SD/scripts/state_path.py" payload-root "$PAYLOAD")" && python3 "$SD/scripts/state_path.py" path-inside --root "$wt_top" "$PAYLOAD" "$AUDIT" "$STATE" \
  || stop "brief · audit · 상태 파일의 자리를 확인하지 못했거나, 링크를 거치거나 작업 트리 밖인 경로가 있다(위 사유)."
[ ! -e "$STATE" ] || [ -f "$STATE" ] || stop "상태 파일이 보통 파일이 아니다."
m_rc=0; m_out="$(python3 "$SD/scripts/ledger_marker.py" acquire --dir "$STATE_DIR" --session "$harness_sid")" || m_rc=$?
[ "$m_rc" -ne 3 ] || stop "이 원장의 표지가 다른 세션 것이다(${m_out})."
[ "$m_rc" -eq 0 ] || stop "리뷰 표지를 잡지 못했다(rc ${m_rc}, 위 사유)."
g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
# 기록하지 못한 경고를 모은 파일은 링크를 따라가지 않고 보통 파일일 때만 읽는다. 원장 쪽을 읽지 못하면 이 세션이 임시 폴더에 모은 파일을 대신 읽는다. 임시 폴더의 파일은 이름이 쓴 세션의 번호라, 다른 세션이 모은 것은 찾지 못한다.
FALLBACK="$STATE_DIR/brief-degrade-fallback.txt"
odd=""; not_plain() { [ -L "$1" ] || { [ -e "$1" ] && [ ! -f "$1" ]; }; }
if not_plain "$FALLBACK"; then
  odd="기록하지 못한 경고를 모은 파일이 링크이거나 보통 파일이 아니라 읽지 않았다 — ${FALLBACK}"
  FALLBACK="${TMPDIR:-/tmp}/brief-degrade-fallback.${harness_sid}.txt"
  ! not_plain "$FALLBACK" || { odd="${odd} · ${FALLBACK}"; FALLBACK=""; }
  odd="${odd} · 다른 세션이 임시 폴더에 모은 경고가 있었는지는 확인하지 못했다"
fi
recs="$(python3 "$SD/scripts/brief_review_state.py" get "$STATE")" || true
channel_lines="$(printf '%s' "$recs" | python3 -I -X utf8 -c '
import json, sys
def one(v): return " ".join(str(v).split())
try:
    d = json.load(sys.stdin)
except ValueError:
    d = {"ok": False, "reason": "출력이 JSON 이 아니다"}
if d.get("ok") is False:
    print("brief 경고 원장 판독 불가 — " + one(d.get("reason")))
for r in d.get("brief_review_degradations") or []:
    print("- %s · %s · %s — %s" % tuple(one(r.get(k)) for k in ("component", "affected_axis", "verification_status", "reason")))
rows = [sys.argv[2]] if sys.argv[2] else []
try:
    if sys.argv[1]:
        with open(sys.argv[1], encoding="utf-8", errors="replace") as fh:
            rows += [ln.rstrip() for ln in fh if ln.strip()]
except FileNotFoundError:
    pass
except OSError as exc:
    rows.append("두 번째 채널 파일 판독 불가 — %s" % exc.strerror)
print("\n".join(rows))
' "$FALLBACK" "$odd")" || channel_lines="다른 채널의 경고를 모으지 못했다(위 사유)"
gf="$(python3 "$SD/scripts/docreview_state.py" gate-file --state-dir "$STATE_DIR" 2>&1)" || true
gf_path="$(printf '%s' "$gf" | python3 -I -X utf8 -c 'import json, sys
try:
    d = json.load(sys.stdin)
    print(d["path"] if d.get("ok") else "")
except Exception:
    print("")')"
if [ -n "$gf_path" ] && [ -n "$channel_lines" ]; then
  printf '\n## 다른 채널의 경고\n%s\n' "$channel_lines" | python3 "$SD/scripts/nofollow_write.py" append --out "$gf_path" \
    || echo "[spec-distill] 다른 채널의 경고 줄을 전문 파일에 덧붙이지 못했다 — 아래 경고의 짧은 줄은 그대로다."
fi
gate_rc=0; python3 "$SD/scripts/docreview_state.py" gate --state-dir "$STATE_DIR" --render --gate-file-result "$gf" || gate_rc=$?
short="$(python3 "$SD/scripts/brief_review_state.py" short "$STATE" --fallback-file "$FALLBACK")" || short="brief 리뷰 경고: 알 수 없음 — ${short}"
[ -z "$short" ] || printf '%s\n' "$short"
[ -z "$odd" ] || printf '%s\n' "[spec-distill] ${odd}"
exit "$gate_rc"

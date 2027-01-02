#!/usr/bin/env bash
# R7 §2-2 · §2-4 · §3-2 — 리뷰 진입 펜스의 표지 · 정리 배선 (AC7 · AC8 · AC10 양의 짝).
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
unset DEVBREW_SPEC_DISTILL_TTL_HOURS
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'chmod -R u+rwx "$T" 2>/dev/null; rm -rf "$T"' EXIT

engine_ledger() {   # engine_ledger <파일> <문서> <라운드> — 엔진의 save_state 로 쓴다(손으로 만든 원장이 아니게)
  PYTHONPATH="$SD/scripts" python3 -c 'import sys, pathlib, docreview_state as ds
p = pathlib.Path(sys.argv[1]); st = ds._empty(sys.argv[2], "design-doc"); st["round"] = int(sys.argv[3]); st["_body"] = "# x\n"
ds.save_state(p.parent, st)' "$1" "$2" "$3"
}

fence() {   # fence <파일> <마커 이름> → 그 마커 사이 첫 bash 펜스 본문
  awk -v b="<!-- $2:begin -->" -v e="<!-- $2:end -->" '
    index($0,b){f=1;next} index($0,e){f=0} f&&/^```bash$/{c=1;next} f&&c&&/^```$/{c=0;next} f&&c' "$1"
}
SR="$SD/skills/spec-review/SKILL.md"; RB="$SD/skills/reviewing-brief/SKILL.md"
FIN_R="$SD/skills/context-build/references/finishing-review.md"   # 참고 목록 펜스 둘이 여기 있다
BAS="$SD/scripts/brief_advice.sh"   # finishing-review.md 의 참고 목록 펜스 둘이 부르는 스크립트

repo="$T/repo"; mkdir -p "$repo/docs" && git -C "$repo" init -q
doc="$repo/docs/a-design.md"; printf '# A\n' > "$doc"
run_open() {   # run_open <sid> → 원장 열기 펜스 출력
  ( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" \
      bash -c "spec_path='$doc'
$(fence "$SR" ledger-open)" 2>&1 )
}

o1="$(run_open sess-aaaa1111)"
assert_eq "$(printf '%s\n' "$o1" | tail -n 1)" "ledger-open: HELD" "AC8: 빈 원장에서 원장 열기가 표지를 잡는다"
SDIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$doc")"
assert_eq "$(cat "$SDIR/reviewing-by")" "sess-aaaa1111" "AC8: 표지가 원장 폴더에 세션 id 한 줄로 선다"
o2="$(run_open sess-bbbb2222)"
assert_eq "$(printf '%s\n' "$o2" | tail -n 1)" "ledger-open: OTHER:sess-aaaa1111" "AC8: 다른 세션의 표지가 있으면 멈추고 그 세션을 댄다"
grep -qF '그만둘지 이어 쓸지 묻는다. 이어 쓰는 선택지의 이름은 「이어 씀」 이고, 이어 쓰면 표지가 이 세션 것으로 바뀐다는 것을 알린다' "$SR" && grep -qF '그만두는 쪽을 권한다.' "$SR" \
  && ok "AC8: OTHER 판결이 그만둠/이어 씀 질문으로 간다(문면)" || no "AC8: 표지 질문 문면이 없다"
o3="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "unset CLAUDE_CODE_SESSION_ID DEVBREW_SPEC_DISTILL_SESSION_ID; spec_path='$doc'
$(fence "$SR" ledger-open)" 2>&1)"
assert_eq "$(printf '%s\n' "$o3" | tail -n 1)" "ledger-open: NO_SESSION" "§2-4: 세션 id 가 없으면 리뷰를 시작하지 않는다"

# AC7 — 이어 감 줄 두 분기
engine_ledger "$SDIR/docreview-state.md" "$doc" 2
python3 "$SD/scripts/ledger_marker.py" release --dir "$SDIR" --session sess-aaaa1111 >/dev/null
o4="$(run_open sess-cccc3333)"
printf '%s\n' "$o4" | grep -qF "[spec-distill] 이전 리뷰 라운드 2 에서 이어 간다 — $SDIR" \
  && ok "AC7: 다른 세션이 이어 받으면 이어 감 줄이 난다" || no "AC7: 이어 감 줄이 없다: $o4"
o5="$(run_open sess-cccc3333)"
printf '%s\n' "$o5" | grep -qF "이전 리뷰 라운드" && no "AC7: 같은 세션의 다음 라운드에서 이어 감 줄이 났다" \
  || ok "AC7: 같은 세션의 다음 라운드에서는 이어 감 줄이 없다"

# AC8 — 넘겨받기 뒤 넘겨준 세션의 쓰기가 멈추고 원장이 그대로다
( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-dddd4444 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-dddd4444 \
    bash -c "spec_path='$doc'
$(fence "$SR" ledger-takeover)" >/dev/null 2>&1 )
assert_eq "$(cat "$SDIR/reviewing-by")" "sess-dddd4444" "AC8: 「이어 씀」 뒤 표지가 바뀐다"
before="$(cksum < "$SDIR/docreview-state.md")"
guard="$(fence "$SR" ledger-guard)"
( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-cccc3333 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-cccc3333 \
    bash -c "SD='$SD'; STATE_DIR='$SDIR'; harness_sid=sess-cccc3333
$guard
python3 \"\$SD/scripts/docreview_state.py\" begin-round --state-dir \"\$STATE_DIR\"" >/dev/null 2>&1 ); rc=$?
assert_eq "$rc" "3" "AC8: 남의 표지 — 쓰기 전 확인이 rc 3 으로 멈춘다"
assert_eq "$(cksum < "$SDIR/docreview-state.md")" "$before" "AC8: 남의 표지 — 원장 파일이 바뀌지 않았다"
# 양의 짝 — 표지 주인은 확인을 지나 다음 명령에 닿는다(확인이 늘 멈추는 것이 아니다)
pos="$(cd "$repo" && bash -c "SD='$SD'; STATE_DIR='$SDIR'; harness_sid=sess-dddd4444
$guard
echo guard-passed" 2>&1)"; rc=$?
{ [ "$rc" -eq 0 ] && [ "$pos" = "guard-passed" ]; } \
  && ok "AC8: 표지 주인 — 쓰기 전 확인을 지나 다음 명령이 돈다(양의 짝)" || no "AC8: 표지 주인인데 확인이 막았다(rc $rc): $pos"
# 끝맺음 펜스 — 남의 표지면 박제 · 계수 · 표시를 하지 않고 표지도 풀지 않는다
adv_out="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-cccc3333 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-cccc3333 \
    bash -c "spec_path='$doc'
$(fence "$SR" advice-display)" 2>&1)"
assert_contains "$adv_out" "표지가 다른 세션 것이다" "AC8: 남의 표지 — 끝맺음 펜스가 참고 목록을 건너뛴다"
assert_eq "$(cksum < "$SDIR/docreview-state.md")" "$before" "AC8: 남의 표지 — 끝맺음 펜스 뒤에도 원장 파일이 그대로다"
assert_eq "$(cat "$SDIR/reviewing-by")" "sess-dddd4444" "AC8: 남의 표지 — 끝맺음 펜스의 해제가 남의 표지를 지우지 않는다"
rm -f "$SDIR/reviewing-by"
( cd "$repo" && bash -c "SD='$SD'; STATE_DIR='$SDIR'; harness_sid=sess-cccc3333
$guard
python3 \"\$SD/scripts/docreview_state.py\" begin-round --state-dir \"\$STATE_DIR\"" >/dev/null 2>&1 ); rc=$?
assert_eq "$rc" "3" "AC8: 표지 없음 — 쓰기 전 확인이 rc 3 으로 멈춘다"
assert_eq "$(cksum < "$SDIR/docreview-state.md")" "$before" "AC8: 표지 없음 — 원장 파일이 바뀌지 않았다"

# AC8 — 엔진 쓰기 하위 명령 앞에 같은 펜스의 표지 확인이 있다(정적). 판정은 하위 명령 «이름»으로만 한다.
# 읽기 전용은 아래 허용 목록뿐이고 그 밖의 엔진 하위 명령은 전부 쓰기다(새 하위 명령은 기본이 쓰기다).
# 읽지 못하는 것은 막는 쪽으로 닫는다 — 엔진 스크립트 이름이 `"$변수/scripts/<이름>.py" <하위명령>` 꼴이 아닌 자리
# (변수에 든 이름 · 작은따옴표 · eval · python3 -m · bash -c)는 「읽을 수 없는 엔진 호출」로 거부하고, 하위 명령이
# 없거나 따옴표 · 변수면 쓰기로 본다. 첫 줄이 정확히 ```bash 인 펜스(0열, 뒤 공백 · CR 없음)만 검사 대상이라,
# 그 밖의 펜스(```sh · 들여쓴 펜스 · 꼬리 공백 · CRLF)에 엔진 이름이 있으면 「검사 밖 펜스의 엔진 호출」로 거부한다.
# 처분 한 줄(`**처분** — consumer=…`)은 경로를 이름으로 댈 뿐이라 검사 밖 펜스에서도 뺀다. 펜스 밖 산문은 읽지 않는다. 엔진을 부르는 줄의 같은 줄 넘기기(`>`)는 읽기 · 쓰기와 무관하게 거부한다 — 결과는
# `$(…)` 로 받는다. 줄 이음(`\`)만 합치고 mktemp · 재대입 · `||` 갈래는 파싱하지 않는다.
# 이 락의 범위 밖(AC17 · 엔진 밖 원장 쓰기): `| tee` · `exec >` · `{ … } >` · `$(…)` 로 받은 값을 `printf >` 로
# 원장 폴더에 쓰는 줄. 같은 줄 `>` 만 본다.
# 대상 도출 — 엔진 이름이 들었거나, 엔진 이름이 든 `scripts/*.sh` 를 부르는 spec-distill 문서 전부(CHANGELOG 는 이력이라 뺀다). 링크(mode 120000)는 정본으로 바꾼다.
derive_guarded() {   # derive_guarded → 대상 파일 절대경로(줄마다 하나, 중복 없음)
  git -C "$ROOT_REPO" ls-files -s -z -- 'plugins/spec-distill/*.md' | python3 -I -c '
import os, re, sys
root = os.path.abspath(sys.argv[1])
NAME = re.compile(r"docreview_(?:state|route|anchor)")
SCRIPT = re.compile(r"/scripts/([A-Za-z0-9_-]+\.sh)")
def by_script(text):   # 문서가 부르는 셸 스크립트 가운데 엔진 이름이 든 것이 있는가
    for name in sorted(set(SCRIPT.findall(text))):
        p = os.path.join(root, "plugins/spec-distill/scripts", name)
        if os.path.isfile(p) and NAME.search(open(p, encoding="utf-8").read()):
            return True
    return False
out = set()
bad = []
for row in sys.stdin.buffer.read().decode("utf-8").split("\0"):
    if not row:
        continue
    meta, path = row.split("\t", 1)
    if os.path.basename(path) == "CHANGELOG.md":
        continue
    full = os.path.join(root, path)
    if meta.split()[0] == "120000":
        full = os.path.normpath(os.path.join(os.path.dirname(full), os.readlink(full)))
        if not full.startswith(root + os.sep):
            bad.append("레포 밖을 가리키는 링크: " + path)
            continue
    try:
        text = open(full, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError) as e:
        bad.append("읽지 못한 추적 파일: " + path + " (" + type(e).__name__ + ")")
        continue
    if NAME.search(text) or by_script(text):
        out.add(full)
print("\n".join(sorted(out)))
for b in bad:
    print(b, file=sys.stderr)
sys.exit(1 if bad else 0)' "$ROOT_REPO"
}
GUARDED="$(derive_guarded 2>"$T/derive-guarded.err")" && DERIVE_RC=0 || DERIVE_RC=$?
# 읽기 전용 하위 명령 — 이 락의 유일한 목록이다(정적 검사와 아래 쓰기 명령 문단 대조가 함께 쓴다).
AC8_READ_ONLY="this-round advice-list gate related-changes state-dir-for profile-check gate-rows exempt-anchors"
ac8_scan_many() {   # ac8_scan_many <파일>… → 파일마다 «<rc>\t<파일>» 한 줄. rc 0 이면 확인 없는 쓰기 · 넘기기 · 읽을 수 없는 엔진 호출이 없다 · 1 이면 있다 · 3 이면 스캐너가 예외로 멈췄다. 사유는 stderr
  python3 -I - "$AC8_READ_ONLY" "$@" <<'PY'
import re, sys, traceback
READ_ONLY = set(sys.argv[1].split())
NAME = re.compile(r'docreview_(?:state|route|anchor)')
CALL = re.compile(r'"\$\{?[A-Za-z_][A-Za-z0-9_]*\}?/scripts/docreview_(?:state|route|anchor)\.py"(?:[ \t]+([a-z][a-z-]*)(?![A-Za-z0-9_$"\'-]))?')
GUARD = 'ledger_marker.py" check --dir "$STATE_DIR"'
DISPOSITION = re.compile(r'^[ \t]*(?://|#)?[ \t]*\*\*처분\*\* —')
FENCE = re.compile(r'^[ \t]*(`{3,}|~{3,})')
def scan(path):   # 파일 하나 — bad · fences · cur 는 파일마다 새로 잡는다
    text = open(path, encoding="utf-8", newline="").read()   # CRLF 를 LF 로 바꿔 읽지 않는다
    bad = []
    fences, cur = [], None
    for ln in text.split("\n"):
        if cur is None:
            m = FENCE.match(ln)
            if m:
                cur = {"mark": m.group(1), "scan": ln == "```bash", "lines": []}
        else:
            if ln.strip() == cur["mark"]:
                fences.append(cur); cur = None
            else:
                cur["lines"].append(ln)
    if cur is not None:
        fences.append(cur)
    for fc in fences:
        if not fc["scan"]:
            for ln in fc["lines"]:
                if DISPOSITION.match(ln) and not re.search(r'[;&|`<>()]', ln):
                    continue        # 처분 한 줄은 소비자 경로를 이름으로 댄다 — 부르는 줄이 아니다
                if NAME.search(ln):
                    bad.append("검사 밖 펜스의 엔진 호출: " + ln.strip()[:120])
            continue
        joined = []
        for ln in fc["lines"]:                 # 줄 잇기만 한다 — 셸 문법을 흉내 내지 않는다
            if joined and joined[-1].endswith("\\"):
                joined[-1] = joined[-1][:-1] + " " + ln
            else:
                joined.append(ln)
        for i, ln in enumerate(joined):
            if not NAME.search(ln):
                continue
            calls = list(CALL.finditer(ln))
            if len(NAME.findall(ln)) != len(calls):
                bad.append("읽을 수 없는 엔진 호출: " + ln.strip()[:120])
            if ">" in ln.replace("2>&1", "").replace("&>", ">"):
                bad.append("넘기기: " + ln.strip()[:120])
            for m in calls:
                if m.group(1) not in READ_ONLY and GUARD not in "\n".join(joined[:i]):
                    bad.append("표지 확인 없는 쓰기: " + ln.strip()[:120])
    print("\n".join(bad), file=sys.stderr)
    return 1 if bad else 0
for path in sys.argv[2:]:
    try:
        rc = scan(path)
    except Exception:   # 스캐너가 예외로 멈춘 파일은 그 파일만 rc 3(위반 rc 1 과 다르다)이고 다음 파일을 계속 본다
        traceback.print_exc(); rc = 3
    print("%d\t%s" % (rc, path), flush=True)
PY
}
# 스캐너는 파일마다 띄우지 않는다 — 차례에 올린 파일을 *_many 한 번으로 보고, 올린 차례대로 같은 라벨로 판정한다.
probe_begin() {   # probe_begin <접두> → 차례를 비우고 첫 프로브 파일을 $pf 로 정한다
  PR_N=0; PR_F=(); PR_W=(); PR_OK=(); PR_NO=(); PR_PFX="$1"; pf="$T/$1-probe-1.md"
}
probe_want() {   # probe_want <파일> <기대 rc> <ok 라벨> <no 라벨> → 차례에 올리고 $pf 를 다음 프로브 파일로 넘긴다
  PR_N=$((PR_N + 1)); PR_F[$PR_N]="$1"; PR_W[$PR_N]="$2"; PR_OK[$PR_N]="$3"; PR_NO[$PR_N]="$4"
  pf="$T/$PR_PFX-probe-$((PR_N + 1)).md"
}
probe_run() {   # probe_run <스캐너_many> [<사유 갈 파일>] → 올린 파일을 한 번에 보고 차례마다 ok · no(스캐너가 예외로 멈췄거나 결과 줄이 없거나 다른 파일이면 기대와 상관없이 no). 파일을 안 주면 사유는 물려받은 stderr 로 간다
  [ "$PR_N" -gt 0 ] || return 0
  local i=1 got res="$T/$PR_PFX-results"
  if [ "$#" -ge 2 ]; then "$1" "${PR_F[@]}" > "$res" 2>"$2"; else "$1" "${PR_F[@]}" > "$res"; fi
  PR_R=(); while IFS= read -r got; do PR_R[${#PR_R[@]}]="$got"; done < "$res"
  while [ "$i" -le "$PR_N" ]; do
    got="${PR_R[$((i - 1))]:-}"
    if [ "$got" = "${PR_W[$i]}"$'\t'"${PR_F[$i]}" ]; then ok "${PR_OK[$i]}"
    elif [ "$got" = "3"$'\t'"${PR_F[$i]}" ]; then no "${PR_NO[$i]} — 스캐너가 이 파일에서 예외로 멈췄다(사유: ${2:-stderr})"
    elif [ "$got" = "0"$'\t'"${PR_F[$i]}" ] || [ "$got" = "1"$'\t'"${PR_F[$i]}" ]; then no "${PR_NO[$i]}"
    else no "${PR_NO[$i]} — 스캐너가 이 파일의 결과 줄을 내지 않았다"; fi
    i=$((i + 1))
  done
}
probe_begin ac8-guarded
for f in $GUARDED; do
  probe_want "$f" 0 "AC8: $(basename "$(dirname "$f")")/$(basename "$f") — 엔진 쓰기 앞에 확인이 있고 넘기기가 없다" "AC8: $f — 확인 없는 엔진 쓰기 · 넘기기 · 읽을 수 없는 엔진 호출"
done
# 펜스에서 옮긴 스크립트는 파일 전체를 펜스 하나로 본다. 대상은 엔진 이름이 든 `scripts/*.sh` 전부다(도출). 표지 확인 줄을 뺀 사본은 잡혀야 한다.
ENGINE_SH=()
for s in "$SD"/scripts/*.sh; do
  g_rc=0; grep -qE 'docreview_(state|route|anchor)' "$s" || g_rc=$?
  case "$g_rc" in 0) ENGINE_SH[${#ENGINE_SH[@]}]="$s" ;; 1) ;; *) no "AC8: 스크립트를 읽지 못했다 — ${s#$SD/}" ;; esac
done
for need in "$BAS" "$SD/scripts/codex_close.sh"; do
  case " ${ENGINE_SH[*]:-} " in *" $need "*) ok "AC8: 스크립트 도출에 ${need##*/} 가 든다" ;; *) no "AC8: 스크립트 도출에 ${need##*/} 가 없다" ;; esac
done
n_unguarded=0
for s in ${ENGINE_SH[@]+"${ENGINE_SH[@]}"}; do
  { echo '```bash'; cat "$s"; echo '```'; } > "$pf"
  probe_want "$pf" 0 "AC8: ${s##*/} — 엔진 쓰기 앞에 확인이 있고 넘기기가 없다" "AC8: ${s##*/} — 확인 없는 엔진 쓰기 · 넘기기 · 읽을 수 없는 엔진 호출"
  grep -qF 'ledger_marker.py" check --dir' "$s" || continue   # 원장에 쓰지 않는 스크립트에는 확인 줄이 없다 — 위 단언이 그것을 본다
  n_unguarded=$((n_unguarded + 1))
  { echo '```bash'; grep -vF 'ledger_marker.py" check --dir' "$s"; echo '```'; } > "$pf"
  probe_want "$pf" 1 "AC8: ${s##*/} — 확인 줄을 빼면 잡힌다" "AC8: ${s##*/} — 확인 줄을 뺐는데 잡히지 않는다"
done
[ "$n_unguarded" -ge 1 ] && ok "AC8: 확인 줄을 뺀 사본 ${n_unguarded}개를 시험한다" || no "AC8: 확인 줄을 뺀 사본이 없다 — 위 음성 짝이 공허하다"
probe_run ac8_scan_many
# AC8 음성 프로브 — 하위 명령 이름 축 · 넘기기 축 · 읽을 수 없는 꼴 축이 각각 잡는다(엔진 밖 원장 쓰기 — cp · echo > — 는 AC17).
probe_begin ac8
for probe in 'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --render' \
             'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" \
  --sink "$spec_path"' \
             'python3 "$SD/scripts/docreview_state.py" decide --state-dir "$STATE_DIR"' \
             'python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" > "$x"' \
             'python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" 2> "$x"' \
             'x="$(mktemp "$STATE_DIR/a.XXXX")"
python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" > "$x"' \
             'x="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"; x="$STATE_DIR/y"
python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" > "$x"' \
             'python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" || python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --render' \
             '> "$x"/y python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR"' \
             'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --rend' \
             'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --sin "$spec_path"' \
             'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" $ADV_FLAGS' \
             'python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" > /tmp/x' \
             'python3 "$SD/scripts/docreview_state.py" new-subcommand --state-dir "$STATE_DIR"' \
             'python3 "$SD/scripts/docreview_state.py" log-decision --state-dir "$STATE_DIR" --log-file "$spec_path" --line "$l" --quote "$q"' \
             'python3 "$SD/scripts/docreview_route.py" finalize --state-dir "$STATE_DIR"' \
             'python3 "$SD/scripts/docreview_state.py" "advice" --state-dir "$STATE_DIR" --render' \
             "python3 \"\$SD/scripts/docreview_state.py\" 'decide' --state-dir \"\$STATE_DIR\"" \
             'python3 "$SD/scripts/docreview_state.py" "$sub" --state-dir "$STATE_DIR"' \
             'python3 "$SD/scripts/docreview_state.py" --state-dir "$STATE_DIR"' \
             'D=docreview_state.py
python3 "$SD/scripts/$D" decide --state-dir "$STATE_DIR"' \
             'python3 -m docreview_state decide --state-dir "$STATE_DIR"' \
             'eval "python3 \"$SD/scripts/docreview_state.py\" decide --state-dir \"$STATE_DIR\""' \
             "python3 'docreview_state.py' decide --state-dir \"\$STATE_DIR\"" \
             'bash -c "python3 \"$SD/scripts/docreview_state.py\" decide"'; do
  printf '```bash\n%s\n```\n' "$probe" > "$pf"
  probe_want "$pf" 1 "AC8 음성 프로브: 잡힌다 — $(printf '%s' "$probe" | head -n 1 | cut -c 1-100)" "AC8 음성 프로브: 새는 꼴이 있다: $probe"
done
# 펜스 모양 축 — ```bash 가 아닌 펜스 안의 엔진 호출은 검사 밖이라 거부한다.
D1='python3 "$SD/scripts/docreview_state.py" decide --state-dir "$STATE_DIR"'
for fcase in '```sh' '```shell' '  ```bash' '```bash ' '~~~bash' '```BASH'; do
  printf '%s\n%s\n%s\n' "$fcase" "$D1" "$(printf '%s' "$fcase" | tr -d 'a-zA-Z')" > "$pf"
  probe_want "$pf" 1 "AC8 펜스 모양: 잡힌다 — «${fcase}» 펜스의 엔진 호출" "AC8 펜스 모양: 검사 밖 펜스가 새는 꼴이 있다: «${fcase}»"
done
printf '```bash\r\n%s\r\n```\r\n' 'python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR"' > "$pf"   # 읽기 전용 호출 — 펜스 모양만이 잡는다
probe_want "$pf" 1 "AC8 펜스 모양: 잡힌다 — CRLF 펜스의 엔진 호출" "AC8 펜스 모양: CRLF 펜스가 새는 꼴이 있다"
printf '```js\n%s\n```\n' '// **처분** — consumer=orchestrator · fail-closed · disclosure=x' > "$pf"
probe_want "$pf" 0 "AC8 펜스 모양(양성 짝): 처분 한 줄은 검사 밖 펜스에서도 통과한다" "AC8 펜스 모양(양성 짝): 처분 한 줄이 막혔다"
printf '```js\n%s\n```\n' '// **처분** — consumer=plugins/x/docreview_route.py · fail-closed' > "$pf"
probe_want "$pf" 0 "AC8 펜스 모양(양성 짝): 소비자 경로에 엔진 이름이 있는 처분 줄은 통과한다" "AC8 펜스 모양(양성 짝): 소비자 경로 처분 줄이 막혔다"
printf '```js\n%s\n```\n' '// **처분** — consumer=x; python3 "$SD/scripts/docreview_state.py" decide' > "$pf"
probe_want "$pf" 1 "AC8 펜스 모양: 처분 줄에 얹은 엔진 호출은 잡힌다" "AC8 펜스 모양: 처분 줄에 얹은 호출이 샌다"
for smuggle in 'cat <(python3 "$SD/scripts/docreview_state.py" decide)' 'tee >(python3 "$SD/scripts/docreview_state.py" decide)' \
               '> /dev/null python3 "$SD/scripts/docreview_state.py" decide' 'python3 "$SD/scripts/docreview_state.py" decide < /dev/null' '(python3 "$SD/scripts/docreview_state.py" decide)'; do
  printf '```js\n%s\n```\n' "// **처분** — consumer=x $smuggle" > "$pf"
  probe_want "$pf" 1 "AC8 펜스 모양: 처분 줄에 얹은 꼴은 잡힌다 — $(printf '%s' "$smuggle" | cut -c 1-40)" "AC8 펜스 모양: 처분 줄에 얹은 꼴이 샌다: $smuggle"
done
# 알려진 경계(범위 밖 — AC17): 같은 줄 넘기기만 본다. `| tee` 는 이 락이 못 본다는 사실을 못 박는다(잡히면 이 단언을 고친다).
printf '```bash\n%s\n```\n' 'python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" | tee "$STATE_DIR/x"' > "$pf"
probe_want "$pf" 0 "AC8 알려진 경계(AC17 몫): | tee 는 이 락이 보지 않는다" "AC8 알려진 경계: | tee 가 잡혔다 — 락 범위가 달라졌다, 문서와 이 단언을 고쳐라"
# AC8 양성 대조 — 읽기 전용 하위 명령의 «받기»(`$(…)`)와, 표지 확인 뒤의 쓰기는 통과한다.
for probe in 'adv="$(python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR")" || { echo "실패"; exit 0; }' \
             'g="$(python3 "$SD/scripts/docreview_state.py" gate --state-dir "$STATE_DIR" 2>&1)" || exit 1' \
             'g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$sid" 2>&1)" || exit 3
python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --render --cap 8' \
             'g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$sid" 2>&1)" || exit 3
python3 "$SD/scripts/docreview_route.py" finalize --state-dir "$STATE_DIR" --doc "$d"' \
             'g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$sid" 2>&1)" || exit 3
python3 "$SD/scripts/docreview_state.py" log-decision --state-dir "$STATE_DIR" --log-file "$spec_path" --line "$l" --quote "$q"'; do
  printf '```bash\n%s\n```\n' "$probe" > "$pf"
  probe_want "$pf" 0 "AC8 양성 대조: 통과한다 — $(printf '%s' "$probe" | tail -n 1 | cut -c 1-80)" "AC8 양성 대조: 정당한 꼴이 막혔다: $probe"
done
probe_run ac8_scan_many "$T/ac8-probe.err"
# AC12 — 대상은 도출한다(손으로 쓴 목록이 아니다). 링크 뒤의 정본이 빠지면 엔진 문서 규칙이 락 밖에 남는다.
RD_CANON="$ROOT_REPO/shared/docreview/references/reviewing-document.md"
assert_eq "$DERIVE_RC" "0" "AC12: 대상 도출이 읽지 못한 파일 · 레포 밖 링크 없이 끝난다 — $(cat "$T/derive-guarded.err")"
n_guarded="$(printf '%s\n' "$GUARDED" | grep -c .)"
[ "$n_guarded" -gt 0 ] && ok "AC12: 대상이 도출된다 — ${n_guarded}개" || no "AC12: 도출된 대상이 0개다"
case "$GUARDED" in *"$RD_CANON"*) ok "AC12: 도출에 reviewing-document.md 가 든다";; *) no "AC12: 도출에 reviewing-document.md 가 없다";; esac
for need in "$SR" "$RB" "$FIN_R"; do
  printf '%s\n' "$GUARDED" | grep -qxF "$need" && ok "AC12: 도출에 옛 목록 ${need#$SD/} 가 든다" || no "AC12: 도출에 옛 목록 ${need#$SD/} 가 없다"
done
# AC12 — 펜스 밖 산문 문단. 원장 쓰기 명령(declare-related · log-decision)을 `docreview_state.py` 꼴로 적은 문단은
# 「표지 확인 줄 다음에만」 을 담아야 한다. 문단 = 빈 줄 사이 블록, 목록 안에서는 (들여쓴 것까지) `- ` · `* ` · `+ ` ·
# `<숫자>. ` · `<숫자>) ` 항목 하나, `#` 제목 줄은 홀로 한 문단이다. 처분 줄(`**처분** —`)만 빼고 읽는다.
ac12_prose_scan_many() {   # ac12_prose_scan_many <파일>… → 파일마다 «<rc>\t<파일>» 한 줄. rc 0 이면 규칙 없는 쓰기 명령 문단이 없다 · 1 이면 있다 · 3 이면 스캐너가 예외로 멈췄다. 사유는 stderr
  python3 -I - "$@" <<'PY'
import re, sys, traceback
FORM = re.compile(r'docreview_state\.py[`"\']*\s*(?:의\s*)?[`"\']*\s*(declare-related|log-decision)(?![A-Za-z0-9-])')
RULE = "표지 확인 줄 다음에만"
FENCE = re.compile(r'^[ \t]*(`{3,}|~{3,})')
ITEM = re.compile(r'^[ \t]*(?:[-*+] |\d+[.)] )')
HEADING = re.compile(r'^[ \t]{0,3}#{1,6}(?:[ \t]|$)')
DISPOSITION = re.compile(r'^[ \t]*(?://|#)?[ \t]*\*\*처분\*\* —')
paras, cur, fence = [], [], None
def flush():
    global cur
    if cur:
        paras.append(cur)
    cur = []
def scan(path):   # 파일 하나 — paras · cur · fence · bad 는 파일마다 새로 잡는다
    global paras, cur, fence
    paras, cur, fence = [], [], None
    text = open(path, encoding="utf-8", newline="").read()
    for ln in text.replace("\r\n", "\n").split("\n"):
        if fence is None:
            m = FENCE.match(ln)
            if m:
                flush(); fence = m.group(1); continue
            if not ln.strip():
                flush()
            elif HEADING.match(ln):
                flush(); cur.append(ln); flush()
            elif ITEM.match(ln):
                flush(); cur.append(ln)
            else:
                cur.append(ln)
        elif ln.strip() == fence:
            fence = None
    flush()
    bad = []
    for p in paras:
        if p[0].startswith("**원장 쓰기 전 확인.**"):
            continue
        body = "\n".join(ln for ln in p if not DISPOSITION.match(ln))   # 처분 줄만 뺀다 — 바로 아래 줄은 그대로 읽는다
        # 알려진 한계: 규칙 문구가 문단 안에 «있는지»만 본다 — 부정문에 든 문구도 통과한다.
        if FORM.search(body) and RULE not in body:
            bad.append("표지 확인 규칙 없는 쓰기 명령 문단: " + p[0].strip()[:100])
    print("\n".join(bad), file=sys.stderr)
    return 1 if bad else 0
for path in sys.argv[1:]:
    try:
        rc = scan(path)
    except Exception:   # 스캐너가 예외로 멈춘 파일은 그 파일만 rc 3(위반 rc 1 과 다르다)이고 다음 파일을 계속 본다
        traceback.print_exc(); rc = 3
    print("%d\t%s" % (rc, path), flush=True)
PY
}
probe_begin ac12-guarded
for f in $GUARDED; do
  probe_want "$f" 0 "AC12: ${f#$ROOT_REPO/} — 쓰기 명령을 적은 문단마다 표지 확인 규칙이 있다" "AC12: ${f#$ROOT_REPO/} — 표지 확인 규칙 없는 쓰기 명령 문단"
done
probe_run ac12_prose_scan_many
RULE_TAIL='(진입 skill 의 표지 확인 줄 다음에만 부른다)'
probe_begin ac12
p12() { printf '%b\n' "$1" > "$pf"; }
for probe in 'docreview_state.py declare-related --state-dir D 로 묶는다.' \
             '`docreview_state.py log-decision` 으로 남긴다.' \
             '`docreview_state.py` 의 `declare-related` 로 묶는다.' \
             '`"$SD/scripts/docreview_state.py"` log-decision 으로 남긴다.' \
             "\`'docreview_state.py'\` declare-related 로 묶는다." \
             'python3 "$SD/scripts/docreview_state.py" log-decision --state-dir "$STATE_DIR"' \
             '- 앞 항목: 표지 확인 줄 다음에만 부른다.\n- 이 항목은 docreview_state.py log-decision 으로 쓴다.' \
             '1. 앞 항목: 표지 확인 줄 다음에만 부른다.\n2. docreview_state.py declare-related 로 묶는다.' \
             '- 부모\n  - 표지 확인 줄 다음에만 부른다.\n  - docreview_state.py log-decision 으로 쓴다.' \
             '1) 앞 항목: 표지 확인 줄 다음에만 부른다.\n2) docreview_state.py log-decision 으로 쓴다.' \
             '+ 앞 항목: 표지 확인 줄 다음에만 부른다.\n+ docreview_state.py log-decision 으로 쓴다.' \
             '표지 확인 줄 다음에만 부른다.\n## 제목\ndocreview_state.py log-decision 으로 쓴다.' \
             '**처분** — consumer=orchestrator · fail-closed · disclosure=x\ndocreview_state.py log-decision 으로 쓴다.'; do
  p12 "$probe"
  probe_want "$pf" 1 "AC12 음성 프로브: 잡힌다 — $(printf '%s' "$probe" | head -n 1 | cut -c 1-70)" "AC12 음성 프로브: 새는 꼴이 있다: $probe"
done
for probe in 'docreview_state.py declare-related --state-dir D 로 묶는다.' \
             '`docreview_state.py log-decision` 으로 남긴다.' \
             '`docreview_state.py` 의 `declare-related` 로 묶는다.' \
             '`"$SD/scripts/docreview_state.py"` log-decision 으로 남긴다.' \
             "\`'docreview_state.py'\` declare-related 로 묶는다." \
             'python3 "$SD/scripts/docreview_state.py" log-decision --state-dir "$STATE_DIR"' \
             '- 앞 항목.\n- 이 항목은 docreview_state.py log-decision 으로 쓴다 (표지 확인 줄 다음에만).' \
             '- 부모\n  - 앞 항목.\n  - 이 항목은 docreview_state.py log-decision 으로 쓴다 (표지 확인 줄 다음에만).'; do
  p12 "$probe $RULE_TAIL"
  probe_want "$pf" 0 "AC12 양성 대조: 규칙을 담으면 통과한다 — $(printf '%s' "$probe" | head -n 1 | cut -c 1-70)" "AC12 양성 대조: 규칙을 담은 문단이 막혔다: $probe"
done
for probe in '`declare-related` 로 묶는다.' '`docreview_state.py check-intent` 로 확인한다.' '`docreview_state.py` 의 `check-intent` 를 부른다.' \
             'docreview_state.py log-decisions 와 닮은 이름.' \
             '**처분** — consumer=plugins/x/docreview_state.py log-decision · fail-closed' \
             '**원장 쓰기 전 확인.** `docreview_state.py` 의 `declare-related` · `log-decision` 은 쓴다.' \
             '```bash\ndocreview_state.py log-decision\n```'; do
  p12 "$probe"
  probe_want "$pf" 0 "AC12 양성 대조: 쓰기 명령 문단이 아니다 — $(printf '%s' "$probe" | head -n 1 | cut -c 1-60)" "AC12 양성 대조: 쓰기 명령 문단이 아닌데 막혔다: $probe"
done
probe_run ac12_prose_scan_many "$T/ac12-probe.err"
# 엔진은 표지를 읽지 않는다(음) — 표지 이름은 spec-distill 쪽 스크립트에만 산다(양).
n_engine_py="$(ls "$ROOT_REPO"/shared/docreview/scripts/*.py 2>/dev/null | grep -c .)"
[ "$n_engine_py" -gt 0 ] && ok "AC12: 엔진 스크립트가 ${n_engine_py}개 있다(빈 글롭이 아니다)" || no "AC12: 엔진 스크립트 글롭이 비었다"
n_engine_marker="$(cat "$ROOT_REPO"/shared/docreview/scripts/*.py | grep -c 'reviewing-by')"
assert_eq "$n_engine_marker" "0" "AC12: 엔진 스크립트는 표지 이름(reviewing-by)을 읽지 않는다"
grep -q 'reviewing-by' "$SD/scripts/ledger_marker.py" && ok "AC12(양성 짝): 표지 이름은 ledger_marker.py 에 있다" || no "AC12(양성 짝): ledger_marker.py 에 표지 이름이 없다"
# AC8 — 진입 skill 둘의 「원장 쓰기 전 확인」 문단이 적는 `docreview_state.py` 쓰기 명령 = 엔진 하위 명령 − 읽기 전용 − 그 자리의 라운드가 부르지 않는 것(도출).
# 부르지 않는 것은 까닭도 잰다 — 절차서가 이름을 대지 않는 `record-findings` · `observe-diff`, 결정 기록 자리가 문서 절이 아니라 엔진이 거부하는 brief 의 `log-decision`.
# 앞의 둘은 두 skill 모두에서, `log-decision` 은 brief 리뷰에서만 그 skill 의 글(확인 문단은 뺀다)에도 이름이 없어야 한다 — 부르기 시작하면
# 문단에도 적어야 하므로 RED. 설계문서 리뷰는 `log-decision` 을 부르고 문단에도 적는다.
# 새 쓰기 명령(log-decision 등)을 문단에 적지 않으면 RED — 표지 확인 줄 다음에만 부른다는 규칙이 그 명령에 닿지 않는다.
for pair in "$SR|design-doc" "$RB|brief"; do
  f="${pair%|*}"
  python3 -I - "$SD/scripts" "$f" "$AC8_READ_ONLY" "$SD/references/docreview-profiles/${pair##*|}.md" "$ROOT_REPO/shared/docreview/references/reviewing-document.md" > "$T/ac8-writes.txt" 2>&1 <<'PY'
import argparse, re, sys
sys.path.insert(0, sys.argv[1])
import docreview_state as S
sub = next(a for a in S.build_parser()._actions if isinstance(a, argparse._SubParsersAction))
proc = open(sys.argv[5], encoding="utf-8").read()
unused = {"record-findings", "observe-diff"}
has = lambda c, text: re.search(r"(?<![\w-])%s(?![\w-])" % c, text)
named = sorted(c for c in unused if c not in sub.choices or has(c, proc))
if named or "begin-round" not in proc:
    sys.exit("다르다 — 부르지 않는 명령으로 뺐는데 절차서가 부르거나 엔진에 없다: %s" % named)
kind = re.findall(r"(?m)^decision_log: \{kind: ([a-z_]+)", open(sys.argv[4], encoding="utf-8").read())
if len(kind) != 1:
    sys.exit("다르다 — 프로필의 decision_log 를 읽지 못했다: %s" % kind)
if kind[0] != "doc_section":
    unused.add("log-decision")
writes = sorted(set(sub.choices) - set(sys.argv[3].split()) - unused)
t = open(sys.argv[2], encoding="utf-8").read()
i = t.find("**원장 쓰기 전 확인.**")
j = t.find("`docreview_route.py` 의", i)
k = t.find("`docreview_state.py` 의", i)
listed = sorted(re.findall(r"`([a-z][a-z-]*)`", t[k:j])) if 0 <= i < k < j else None
end = t.find("\n\n", i)
if listed is None or end < j:
    sys.exit("다르다 — 확인 문단의 경계를 찾지 못했다")
called = sorted(c for c in unused if has(c, t[:i] + t[end:]))
if called:
    sys.exit("다르다 — 부르지 않는 명령으로 뺐는데 이 skill 의 다른 글이 이름을 댄다: %s" % called)
print("같다" if listed == writes else "다르다 — 문단 %s · 엔진 %s" % (listed, writes))
PY
  assert_eq "$(cat "$T/ac8-writes.txt")" "같다" "AC8: $(basename "$(dirname "$f")") 의 원장 쓰기 명령 문단 = 그 자리가 부르는 엔진 쓰기 하위 명령(도출)"
done
# 결정 줄 펜스 — 원장이 없으면 쓰지 않고 알린다 · 표지 주인이면 엔진이 줄을 쓰고 출처를 남긴다 · 남의 표지면 rc 3 으로 멈춘다.
ddoc="$repo/docs/b-design.md"; printf '# B\n\n## 결정 기록\n\n- B1 · 결정 · 2026-10-19 · 처음 — 「네」\n' > "$ddoc"
dl_fill() {   # dl_fill <줄> <사용자 말> → 결정 줄 펜스 본문(두 heredoc 자리를 그 글로 채운다)
  fence "$SR" decision-line | python3 -I -c 'import sys
t = sys.stdin.read()
t = t.replace("\n<결정 줄>\n", "\n" + sys.argv[1] + "\n").replace("\n<사용자가 적은 글 그대로>\n", "\n" + sys.argv[2] + "\n")
sys.stdout.write(t)' "$1" "$2"
}
DL_LINE='B2 · 결정 · 2026-10-19 · 기각 되돌림 N7'
dl_run() {   # dl_run <sid> [<spec_path> [<플러그인 루트> [<cwd>]]] → 결정 줄 펜스 출력(자리에 줄과 사용자 말을 넣어 돈다)
  ( cd "${4:-$repo}" && CLAUDE_PLUGIN_ROOT="${3:-$SD}" CLAUDE_CODE_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" \
      decision_line="$DL_LINE" bash -c "spec_path='${2:-$ddoc}'
$(dl_fill "$DL_LINE" '되돌려 줘')" 2>&1 )
}
DL_FULL='- B2 · 결정 · 2026-10-19 · 기각 되돌림 N7 — 「되돌려 줘」'
dlo="$(dl_run sess-eeee5555)"; rc=$?
assert_eq "$rc $(grep -c 'B2 · 결정' "$ddoc")" "0 0" "결정 줄 펜스: 원장이 없으면 엔진으로 쓰지 않는다"
assert_contains "$dlo" "리뷰 원장이 없다" "결정 줄 펜스: 원장이 없으면 그렇게 알린다"
assert_contains "$dlo" "손으로 쓴다" "결정 줄 펜스: 원장 파일만 없을 때(자리는 찾음) 손으로 쓰라고 알린다(양성 짝)"
# 원장 자리를 찾지 못한 것은 「원장 없음」이 아니다 — 손으로 쓰라고 하면 열린 리뷰의 결정 줄이 다시 「허가 없이 바뀜」으로
# 돌아온다. 사유와 값을 보이고 비0 으로 멈춘다(원장 열기의 NO_DIR 과 같은 처리).
dl_no_dir() {   # dl_no_dir <라벨> <출력> <rc> <보일 값>
  { [ "$3" -ne 0 ] && ! printf '%s' "$2" | grep -qF "손으로 쓴다"; } \
    && ok "결정 줄 펜스: $1 — 비0(rc $3)으로 멈추고 손으로 쓰라고 하지 않는다" || no "결정 줄 펜스: $1 — rc $3 · 출력: $2"
  assert_contains "$2" "$4" "결정 줄 펜스: $1 — 사유에 값을 보인다"
  assert_contains "$2" "결정 줄을 쓰지 않았다" "결정 줄 펜스: $1 — 쓰지 않았다고 알린다"
}
dlo="$(dl_run sess-eeee5555 docs/b-design.md)"; rc=$?
dl_no_dir "spec_path 가 상대 경로" "$dlo" "$rc" "spec_path='docs/b-design.md'"
assert_contains "$dlo" "spec_path 가 절대 경로가 아니다" "결정 줄 펜스: 상대 경로 — 폴더로 들어가기 전에 절대 경로가 아니라는 사유로 멈춘다"
stubsd="$T/stub-sd"; mkdir -p "$stubsd/scripts"
for s in docreview_state.py ledger_marker.py; do ln -s "$SD/scripts/$s" "$stubsd/scripts/$s"; done
printf 'import runpy, sys\nREAL = %s\nif sys.argv[1:2] in (["state-root"], ["state-root-for"]):\n    sys.exit(1)\nsys.path.insert(0, REAL.rsplit("/", 1)[0]); sys.argv[0] = REAL\nrunpy.run_path(REAL, run_name="__main__")\n' \
  "$(python3 -I -c 'import sys; print(repr(sys.argv[1]))' "$SD/scripts/state_path.py")" > "$stubsd/scripts/state_path.py"
dlo="$(dl_run sess-eeee5555 "$ddoc" "$stubsd")"; rc=$?
dl_no_dir "상태 루트를 얻지 못함" "$dlo" "$rc" "spec_path='$ddoc'"
repo3="$T/repo3"; mkdir -p "$repo3/docs" "$repo3/.claude/spec-distill" "$T/elsewhere" && git -C "$repo3" init -q
ln -s "$T/elsewhere" "$repo3/.claude/spec-distill/.docreview"; cp "$ddoc" "$repo3/docs/b-design.md"
dlo="$(dl_run sess-eeee5555 "$repo3/docs/b-design.md" "$SD" "$repo3")"; rc=$?
dl_no_dir "원장 자리가 링크를 지나 레포 밖" "$dlo" "$rc" "ROOT='$repo3/.claude/spec-distill'"
assert_eq "$(grep -c 'B2 · 결정' "$ddoc" "$repo3/docs/b-design.md" | tr '\n' ' ')" "$ddoc:0 $repo3/docs/b-design.md:0 " "결정 줄 펜스: 원장 자리 실패 셋 — 어느 문서에도 쓰지 않았다"
( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-eeee5555 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-eeee5555 \
    bash -c "spec_path='$ddoc'
$(fence "$SR" ledger-open)" >/dev/null 2>&1 )
DSD="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$ddoc")"
python3 "$SD/scripts/docreview_state.py" init --state-dir "$DSD" --doc "$ddoc" --profile "$SD/references/docreview-profiles/design-doc.md" >/dev/null
python3 "$SD/scripts/docreview_state.py" begin-round --state-dir "$DSD" >/dev/null
dlo="$(dl_run sess-eeee5555)"; rc=$?
assert_eq "$rc $(grep -cxF -- "$DL_FULL" "$ddoc")" "0 1" "결정 줄 펜스: 표지 주인이면 엔진이 결정 줄 한 줄을 쓴다"
assert_not_contains "$dlo" "지금 작업 폴더의 레포(" "AC15(양성 짝): 문서의 레포에서 돌면 레포가 다르다고 알리지 않는다"
assert_eq "$(PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds; print(len(ds.load_state(sys.argv[1])["engine_lines"]))' "$DSD")" "1" "결정 줄 펜스: 그 줄의 출처가 원장에 남는다"
# 줄과 사용자 말은 둘 다 따옴표 heredoc 으로 들어간다 — 작은따옴표 · 명령 치환 · 백틱 · 「-」 머리 · 옛 구분자와 같은 줄이
# 셸로 새거나 옵션으로 읽히거나 heredoc 을 일찍 닫지 못한다.
DL_TRICK_L="B3 · 결정 · 2026-10-19 · 재결정 'a' \$(touch $T/pwned-l) \`touch $T/pwned-b\`"
DL_TRICK_Q="$(printf '%s\n%s\n%s' "-- it's ok \$(touch $T/pwned-q)" 'DECISION_QUOTE' "'; touch $T/pwned-s; '")"
dlo="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-eeee5555 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-eeee5555 \
    bash -c "spec_path='$ddoc'
$(dl_fill "$DL_TRICK_L" "$DL_TRICK_Q")" 2>&1)"; rc=$?
DL_TRICK_FULL="- ${DL_TRICK_L} — 「-- it's ok \$(touch $T/pwned-q) DECISION_QUOTE '; touch $T/pwned-s; '」"
assert_eq "$rc $(grep -cxF -- "$DL_TRICK_FULL" "$ddoc")" "0 1" "결정 줄 펜스: 따옴표 · 치환 · 「-」 머리 · 옛 구분자 줄이 든 줄과 말도 글자 그대로 한 줄로 쓴다"
assert_eq "$(ls "$T" | grep -c '^pwned-')" "0" "결정 줄 펜스: 줄 · 말 안의 명령이 돌지 않았다"
# 빈칸 없이 「-」 로 시작하는 말 — argparse 는 빈칸 있는 값만 값으로 읽는다. `=` 꼴이 아니면 옵션으로 읽혀 rc 2 다.
dlo="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-eeee5555 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-eeee5555 \
    bash -c "spec_path='$ddoc'
$(dl_fill 'B4 · 결정 · 2026-10-19 · 재결정' '-좋아')" 2>&1)"; rc=$?
assert_eq "$rc $(grep -cxF -- '- B4 · 결정 · 2026-10-19 · 재결정 — 「-좋아」' "$ddoc")" "0 1" "결정 줄 펜스: 「-」 로 시작하는 말도 옵션으로 읽히지 않고 쓴다(값은 = 꼴)"
cp "$ddoc" "$T/ddoc.before"
dlo="$(dl_run sess-ffff6666)"; rc=$?
assert_eq "$rc" "3" "결정 줄 펜스: 남의 표지면 쓰기 전 확인이 rc 3 으로 멈춘다"
cmp -s "$ddoc" "$T/ddoc.before" && ok "결정 줄 펜스: 남의 표지 — 문서가 그대로다" || no "결정 줄 펜스: 남의 표지인데 문서가 바뀌었다"
# AC15 — cwd 가 다른 레포여도 결정 줄 펜스는 문서가 사는 레포의 원장으로 쓰고, 레포가 다르다고 알린다.
orepo="$T/other-repo"; mkdir -p "$orepo" && git -C "$orepo" init -q
DL_OTHER='B5 · 결정 · 2026-10-19 · 다른 레포에서 씀'
dlo="$(DL_LINE="$DL_OTHER"; dl_run sess-eeee5555 "$ddoc" "$SD" "$orepo")"; rc=$?
assert_eq "$rc $(grep -cxF -- "- $DL_OTHER — 「되돌려 줘」" "$ddoc")" "0 1" "AC15: 다른 레포 cwd — 문서의 레포 원장을 찾아 엔진이 결정 줄 한 줄을 쓴다"
assert_contains "$dlo" "결정 줄은 문서가 사는 레포($repo)의 원장으로 쓴다 — 지금 작업 폴더의 레포($orepo)와 다르다." "AC15: 다른 레포 cwd — 레포가 다르다고 두 레포를 대어 알린다"
assert_not_contains "$dlo" "손으로 쓴다" "AC15: 다른 레포 cwd — 원장 없음으로 빠져 손으로 쓰라고 하지 않는다"
[ ! -e "$orepo/.claude" ] && ok "AC15: 다른 레포 cwd — 그 레포에 상태 폴더가 생기지 않는다" || no "AC15: 다른 레포에 상태 폴더가 생겼다: $(find "$orepo/.claude" | head -n 5)"
# 같은 레포의 본 작업 트리 cwd + 연결된 worktree 의 문서 — 원장은 같은 공용 자리라 알리지 않는다.
wm="$T/wt-main"; mkdir -p "$wm" && git -C "$wm" init -q && git -C "$wm" -c user.email=t@t.t -c user.name=t commit -q --allow-empty -m init
git -C "$wm" worktree add -q "$T/wt-linked" >/dev/null 2>&1
mkdir -p "$T/wt-linked/docs" && cp "$ddoc" "$T/wt-linked/docs/b-design.md"
[ -f "$T/wt-linked/.git" ] && ok "전제(AC15): 연결된 worktree 를 만들었다" || no "전제(AC15): 연결된 worktree 가 없다 — 아래 칸이 공허하다"
dlo="$(dl_run sess-eeee5555 "$T/wt-linked/docs/b-design.md" "$SD" "$wm")"; rc=$?
assert_not_contains "$dlo" "지금 작업 폴더의 레포(" "AC15: 본 작업 트리 cwd + 연결된 worktree 문서 — 원장이 같아 레포가 다르다고 알리지 않는다"
assert_contains "$dlo" "STATE_DIR='$wm/.claude/spec-distill/" "AC15: 연결된 worktree 문서 — 원장 자리는 공용 레포의 상태 폴더다"
# 문서 폴더로 들어가지 못하면 쓰지 않고 멈춘다(원장 없음으로 빠지지 않는다).
dlo="$(dl_run sess-eeee5555 "$T/no-such-dir/b-design.md" "$SD" "$orepo")"; rc=$?
dl_no_dir "문서 폴더가 없다" "$dlo" "$rc" "spec_path='$T/no-such-dir/b-design.md'"
assert_contains "$dlo" "설계문서의 폴더로 들어가지 못했다" "결정 줄 펜스: 문서 폴더가 없다 — 그 사유로 멈춘다"
# 문서가 git 작업 트리 밖이면 거절하지 않고 지금 작업 폴더 레포의 원장 자리를 쓰고, git 밖 줄을 낸다(R13 §5).
mkdir -p "$T/nogit"; cp "$ddoc" "$T/nogit/b-design.md"
git -C "$T/nogit" rev-parse --show-toplevel >/dev/null 2>&1 && no "전제(AC15): $T/nogit 이 git 작업 트리 안이다 — 아래 칸이 공허하다" || ok "전제(AC15): $T/nogit 은 git 작업 트리 밖이다"
dlo="$(dl_run sess-eeee5555 "$T/nogit/b-design.md" "$SD" "$orepo")"; rc=$?
assert_eq "$rc" "0" "결정 줄 펜스: 문서가 git 작업 트리 밖 — 거절하지 않는다"
assert_not_contains "$dlo" "결정 줄을 쓰지 않았다" "결정 줄 펜스: 문서가 git 작업 트리 밖 — 쓰지 않았다는 줄이 없다"
assert_contains "$dlo" "STATE_DIR='$orepo/.claude/spec-distill/" "결정 줄 펜스: 문서가 git 작업 트리 밖 — 지금 작업 폴더 레포의 원장 자리를 쓴다"
assert_contains "$dlo" "[spec-distill] 문서가 git 작업 트리 밖이다 — 지금 작업 폴더의 레포 원장을 쓴다: $T/nogit/b-design.md" "결정 줄 펜스: 문서가 git 작업 트리 밖 — git 밖 줄을 낸다"

# AC8 — 해제는 게이트 응답 기록 뒤(문면 순서) · 끝맺음 펜스가 release 로 끝난다
adv="$(fence "$SR" advice-display)"
printf '%s\n' "$adv" | grep -qF 'ledger_marker.py" acquire' && printf '%s\n' "$adv" | tail -n 3 | grep -qF 'ledger_marker.py" release' \
  && ok "AC8: spec-review 끝맺음 펜스가 acquire 로 시작해 release 로 끝난다" || no "AC8: spec-review 끝맺음 펜스 꼴"
python3 -I - "$SR" <<'PY' && ok "AC8: 해제가 finalize · 게이트 응답 반영 뒤에 온다(문면 순서)" || no "AC8: 해제 문면 순서"
import sys
t = open(sys.argv[1], encoding="utf-8").read()
a = t.find("응답을 `decide`·`fix`·`ask` 서브커맨드로 반영한다"); r = t.find("<!-- advice-display:begin -->")
sys.exit(0 if 0 <= a < r else 1)
PY
fence "$FIN_R" advice-ba | tail -n 1 | grep -qxF 'bash "$SD/scripts/brief_advice.sh" list "$PAYLOAD"' && tail -n 3 "$BAS" | grep -qF 'ledger_marker.py" release' \
  && ok "AC8: finishing B-A 가 release 로 끝난다" || no "AC8: finishing B-A 해제 없음"
grep -qE 'ledger_marker\.py" release|brief_advice\.sh"? list' "$RB" && no "AC8: reviewing-brief 가 스스로 표지를 푼다(B-A 가 푼다)" || ok "AC8: reviewing-brief 는 표지를 풀지 않는다"

# AC10 양의 짝 — 리뷰 진입 둘이 ledger_sweep.py 를 부른다.
SWEEPERS="$SR $RB"
for f in $SWEEPERS; do
  fence "$f" ledger-open | grep -qF 'ledger_sweep.py" --root "$ROOT"' && ok "AC10: $(basename "$(dirname "$f")") 원장 열기가 정리를 부른다" || no "AC10: $f 정리 호출 없음"
done

# ── 보충 A1 — 정리는 mkdir · acquire 앞에서, 같은 세션의 다음 라운드에서는 건너뛴다 ───────────────
age() {   # age <경로> → 그 경로와 아래 전부의 mtime 을 48시간 전으로
  python3 -I - "$1" <<'PY'
import os, sys, time
when = time.time() - 48 * 3600
for dp, dns, fns in os.walk(sys.argv[1]):
    for n in dns + fns:
        os.utime(os.path.join(dp, n), (when, when), follow_symlinks=False)
os.utime(sys.argv[1], (when, when))
PY
}
open_at() {   # open_at <repo> <문서> <sid> <skill 파일> → 원장 열기 펜스 출력(spec_path · PAYLOAD 둘 다 문서)
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID="$3" DEVBREW_SPEC_DISTILL_SESSION_ID="$3" \
      bash -c "spec_path='$2'; PAYLOAD='$2'
$(fence "$4" ledger-open)" 2>&1 )
}
ledger() {   # ledger <파일> <문서> <라운드>
  engine_ledger "$1" "$2" "$3"
}

# (i) 올린 뒤 첫 리뷰 — 같은 문서의 옛 원장이 원장 열기에서 .docreview 로 옮겨진다
r2="$T/repo2"; mkdir -p "$r2/docs" && git -C "$r2" init -q
d2="$r2/docs/b-design.md"; printf '# B\n' > "$d2"
R2="$r2/.claude/spec-distill"; mkdir -p "$R2/oldsess0001/docreview/k1"
ledger "$R2/oldsess0001/docreview/k1/docreview-state.md" "$d2" 1
printf 'x\n' > "$R2/oldsess0001/interview-basename"   # 직속 파일 — 옛 세션의 모양(ctime 은 되돌릴 수 없어 빈 폴더 유예 창을 비켜 간다)
age "$R2/oldsess0001"
S2="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$R2" --doc "$d2")"
oi="$(open_at "$r2" "$d2" sess-eeee5555 "$SR")"
assert_eq "$(printf '%s\n' "$oi" | tail -n 1)" "ledger-open: HELD" "A1(i): 옛 원장이 있는 첫 리뷰도 표지를 잡는다"
[ -f "$S2/docreview-state.md" ] && grep -qF "doc: $d2" "$S2/docreview-state.md" \
  && ok "A1(i): 같은 문서의 옛 원장이 .docreview/<키> 로 옮겨졌다(정리가 mkdir · acquire 보다 먼저 돈다)" \
  || no "A1(i): 옛 원장이 옮겨지지 않았다: $oi"
[ -d "$R2/oldsess0001" ] && no "A1(i): 옛 세션 폴더가 남았다" || ok "A1(i): 옮긴 뒤 옛 세션 폴더가 걷혔다"
assert_contains "$oi" "이전 리뷰 라운드 1 에서 이어 간다 — $S2" "A1(i): 옮겨진 원장에서 이어 감 줄이 난다"
assert_not_contains "$oi" "읽지 못한 원장" "A1(i): 막 연 자리가 「읽지 못한 원장」 으로 보고되지 않는다"

# (ii) 같은 세션의 다음 라운드는 정리를 건너뛰고, 다른 세션의 진입은 정리를 부른다
mkdir -p "$R2/.docreview/zz-0000000000000000"
ledger "$R2/.docreview/zz-0000000000000000/docreview-state.md" "$T/nope-design.md" 1
age "$R2/.docreview/zz-0000000000000000"
oii="$(open_at "$r2" "$d2" sess-eeee5555 "$SR")"
assert_eq "$(printf '%s\n' "$oii" | tail -n 1)" "ledger-open: HELD" "A1(ii): 같은 세션의 다음 라운드 — HELD"
[ -d "$R2/.docreview/zz-0000000000000000" ] && ok "A1(ii): 같은 세션의 다음 라운드는 정리를 부르지 않는다(문서 없는 원장이 남는다)" \
  || no "A1(ii): 같은 세션의 다음 라운드에서 정리가 돌았다"
oiii="$(open_at "$r2" "$d2" sess-ffff6666 "$SR")"
assert_eq "$(printf '%s\n' "$oiii" | tail -n 1)" "ledger-open: OTHER:sess-eeee5555" "A1(ii): 다른 세션 — OTHER"
[ -d "$R2/.docreview/zz-0000000000000000" ] && no "A1(ii): 다른 세션의 진입이 정리를 부르지 않았다" \
  || ok "A1(ii): 다른 세션의 진입은 표지 판결 전에 정리를 부른다(문서 없는 원장이 걷혔다)"

# (iii) .docreview 가 밖을 가리키는 링크면 원장 자리를 만들지 않는다
r3="$T/repo3"; mkdir -p "$r3/docs" && git -C "$r3" init -q
d3="$r3/docs/c-design.md"; printf '# C\n' > "$d3"
outside="$T/outside"; mkdir -p "$outside" "$r3/.claude/spec-distill"
ln -s "$outside" "$r3/.claude/spec-distill/.docreview"
for f in "$SR" "$RB"; do
  o="$(open_at "$r3" "$d3" sess-gggg7777 "$f")"
  assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "ledger-open: NO_DIR" "A1(iii): $(basename "$(dirname "$f")") — 링크된 .docreview 면 NO_DIR"
  assert_eq "$(ls -A "$outside")" "" "A1(iii): $(basename "$(dirname "$f")") — 링크 너머 폴더가 비어 있다"
done
# 상태 루트(.claude/spec-distill) 자신이 밖을 가리키는 링크여도 같다
outside2="$T/outside2"; mkdir -p "$outside2"
mv "$r3/.claude/spec-distill" "$T/r3-root-saved"; ln -s "$outside2" "$r3/.claude/spec-distill"
o="$(open_at "$r3" "$d3" sess-gggg7777 "$SR")"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "ledger-open: NO_DIR" "A1(iii): 상태 루트가 링크면 NO_DIR"
assert_eq "$(ls -A "$outside2")" "" "A1(iii): 상태 루트 링크 너머 폴더가 비어 있다"
rm -f "$r3/.claude/spec-distill"; mv "$T/r3-root-saved" "$r3/.claude/spec-distill"
# 양성 대조 — 링크를 걷으면 같은 진입이 표지를 잡는다(위 NO_DIR 이 상시 실패가 아니다)
rm -f "$r3/.claude/spec-distill/.docreview"
o="$(open_at "$r3" "$d3" sess-gggg7777 "$SR")"
assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "ledger-open: HELD" "A1(iii) 양성 대조: 링크가 없으면 HELD"

# reviewing-brief 원장 열기도 실제로 돈다 — HELD · OTHER
d4="$repo/docs/b-brief.md"; printf '# brief\n' > "$d4"
ob1="$(open_at "$repo" "$d4" sess-aaaa1111 "$RB")"
assert_eq "$(printf '%s\n' "$ob1" | tail -n 1)" "ledger-open: HELD" "AC8: reviewing-brief 원장 열기가 표지를 잡는다"
ob2="$(open_at "$repo" "$d4" sess-bbbb2222 "$RB")"
assert_eq "$(printf '%s\n' "$ob2" | tail -n 1)" "ledger-open: OTHER:sess-aaaa1111" "AC8: reviewing-brief — 남의 표지면 OTHER"

# ── fix 1 ─────────────────────────────────────────────────────────────────────
# (1) HELD 가 아닌 판결은 펜스를 rc 3 으로 끝내 같은 호출의 뒤 명령(절차서 선결의 mkdir)이 돌지 않는다
rm -rf "$r3/.claude/spec-distill/.docreview"   # 위 양성 대조가 진짜 폴더를 만들었다 — ln 이 그 안에 링크를 놓지 않게
ln -s "$outside" "$r3/.claude/spec-distill/.docreview"
[ -L "$r3/.claude/spec-distill/.docreview" ] && ok "fix1(1) 전제: .docreview 가 링크다" || no "fix1(1) 전제: .docreview 가 링크가 아니다 — 아래 칸이 공허하다"
for f in "$SR" "$RB"; do
  o="$(cd "$r3" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-gggg7777 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-gggg7777 \
      bash -c "spec_path='$d3'; PAYLOAD='$d3'
$(fence "$f" ledger-open)
mkdir -p \"\$STATE_DIR\"; echo after-fence-ran" 2>&1)"; rc=$?
  nm="$(basename "$(dirname "$f")")"
  assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "ledger-open: NO_DIR" "fix1(1): $nm — 뒤에 선결 mkdir 를 이어 붙여도 마지막 줄이 NO_DIR"
  assert_eq "$rc" "3" "fix1(1): $nm — NO_DIR 판결이 호출을 rc 3 으로 끝낸다"
  assert_eq "$(ls -A "$outside")" "" "fix1(1): $nm — 이어 붙인 mkdir 가 링크 너머에 원장 자리를 만들지 않았다"
done
rm -f "$r3/.claude/spec-distill/.docreview"
o="$(cd "$r3" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-gggg7777 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-gggg7777 \
    bash -c "spec_path='$d3'
$(fence "$SR" ledger-open)
echo after-fence-ran" 2>&1)"; rc=$?
{ [ "$rc" -eq 0 ] && [ "$(printf '%s\n' "$o" | tail -n 1)" = "after-fence-ran" ]; } \
  && ok "fix1(1) 양성 대조: HELD 면 같은 호출의 뒤 명령이 돈다" || no "fix1(1) 양성 대조: HELD 인데 뒤 명령이 돌지 않았다(rc $rc): $o"

# (2) 쓰기 전 확인 — 표지 없음은 원장 열기로, 남의 표지는 「이어 씀」 으로 안내한다
d9="$repo/docs/g-design.md"; printf '# G\n' > "$d9"
S9="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d9")"; mkdir -p "$S9"
for f in "$SR" "$RB"; do
  g="$(fence "$f" ledger-guard)"; nm="$(basename "$(dirname "$f")")"
  rm -f "$S9/reviewing-by"
  out="$(bash -c "SD='$SD'; PR='$SD'; STATE_DIR='$S9'; harness_sid=sess-cccc3333
$g
echo wrote" 2>&1)"; rc=$?
  { [ "$rc" -eq 3 ] && assert_contains "$out" "원장 열기 펜스(ledger-open)를 먼저 다시 돌려라" "fix1(2): $nm — 표지 없음이면 원장 열기를 다시 돌리라고 한다"; } \
    || no "fix1(2): $nm — 표지 없음에서 rc $rc"
  assert_not_contains "$out" "「이어 씀」" "fix1(2): $nm — 표지 없음에서 「이어 씀」 을 안내하지 않는다"
  printf 'sess-dddd4444\n' > "$S9/reviewing-by"
  out="$(bash -c "SD='$SD'; PR='$SD'; STATE_DIR='$S9'; harness_sid=sess-cccc3333
$g
echo wrote" 2>&1)"; rc=$?
  { [ "$rc" -eq 3 ] && assert_contains "$out" "「이어 씀」" "fix1(2): $nm — 남의 표지면 「이어 씀」 을 안내한다"; } \
    || no "fix1(2): $nm — 남의 표지에서 rc $rc"
  assert_not_contains "$out" "wrote" "fix1(2): $nm — 남의 표지에서 뒤 명령이 돌지 않았다"
done

# (3) 해제가 실제로 돈다 — 끝맺음 펜스 둘과 해제 펜스
d6="$repo/docs/e-design.md"; printf '# E\n' > "$d6"
o="$(open_at "$repo" "$d6" sess-hhhh8888 "$SR")"
S6="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d6")"
ledger "$S6/docreview-state.md" "$d6" 1
assert_eq "$(cat "$S6/reviewing-by" 2>/dev/null)" "sess-hhhh8888" "fix1(3): finalize 뒤(끝맺음 펜스 전)에는 표지가 남아 있다"
( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-hhhh8888 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-hhhh8888 \
    bash -c "spec_path='$d6'
$(fence "$SR" advice-display)" >/dev/null 2>&1 )
[ -e "$S6/reviewing-by" ] && no "fix1(3): spec-review 끝맺음 펜스 뒤에도 표지가 남았다" || ok "fix1(3): spec-review 끝맺음 펜스 뒤 표지가 사라졌다"
assert_eq "$(cat "$S6/last-session" 2>/dev/null)" "sess-hhhh8888" "fix1(3): spec-review 끝맺음 펜스가 last-session 에 자기 세션을 남겼다"

d7="$repo/docs/f-brief.md"; printf '# F\n' > "$d7"
o="$(open_at "$repo" "$d7" sess-iiii9999 "$RB")"
S7="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d7")"
ledger "$S7/docreview-state.md" "$d7" 1
assert_eq "$(cat "$S7/reviewing-by" 2>/dev/null)" "sess-iiii9999" "fix1(3): B-A 전에는 reviewing-brief 가 잡은 표지가 남아 있다"
ba="$(fence "$FIN_R" advice-ba | python3 -I -c 'import sys; t = sys.stdin.buffer.read().decode("utf-8"); k = "<Step A.5 의 PAYLOAD 절대경로>"; sys.stdout.buffer.write(t.replace(k, sys.argv[1]).encode("utf-8")); sys.exit(0 if k in t else 1)' "$d7")" \
  && ok "fix1(3): B-A 펜스의 PAYLOAD 자리표를 픽스처 경로로 바꿨다" || no "fix1(3): B-A 펜스에 PAYLOAD 자리표가 없다 — 아래 칸이 공허하다"
( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-iiii9999 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-iiii9999 \
    bash -c "$ba" >/dev/null 2>&1 )
[ -e "$S7/reviewing-by" ] && no "fix1(3): finishing B-A 뒤에도 표지가 남았다" || ok "fix1(3): finishing B-A 뒤 표지가 사라졌다"
assert_eq "$(cat "$S7/last-session" 2>/dev/null)" "sess-iiii9999" "fix1(3): finishing B-A 가 last-session 에 자기 세션을 남겼다"

# 보안 — B-A 는 payload 짝 audit 가 링크면 audit 에 쓰지 않는다(엔진 advice --log-file 이 링크를 따라간다)
d9="$repo/docs/g-brief.md"; printf '# G\n' > "$d9"
o="$(open_at "$repo" "$d9" sess-iiii9999 "$RB")"
S9="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d9")"
ledger "$S9/docreview-state.md" "$d9" 1
printf 'victim\n' > "$T/ba-victim"; ln -s "$T/ba-victim" "$repo/docs/g-brief.audit.md"
before9="$(cksum < "$S9/docreview-state.md")"
ba9="$(fence "$FIN_R" advice-ba | python3 -I -c 'import sys; t = sys.stdin.buffer.read().decode("utf-8"); k = "<Step A.5 의 PAYLOAD 절대경로>"; sys.stdout.buffer.write(t.replace(k, sys.argv[1]).encode("utf-8"))' "$d9")"
o="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-iiii9999 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-iiii9999 bash -c "$ba9" 2>&1)"
assert_contains "$o" "참고(advisory) 목록 건너뜀 — brief · audit · 상태 파일의 자리를 확인하지 못했거나, 링크를 거치거나" "보안: B-A — 짝 audit 가 링크면 참고 목록을 건너뛰고 사유를 보인다"
assert_eq "$(cat "$T/ba-victim")" "victim" "보안: B-A — 링크 너머 파일은 그대로다"
assert_eq "$(cksum < "$S9/docreview-state.md")" "$before9" "보안: B-A — 링크 칸에서 원장도 그대로다"
rm -f "$repo/docs/g-brief.audit.md"
# 보안 — payload 의 폴더가 저장소 밖(git 아님) 폴더로 가는 링크면 B-A 가 audit 에 쓰지 않는다
mkdir -p "$T/ba-out"; printf '# GL\n' > "$T/ba-out/gl-brief.md"; printf 'audit-victim\n' > "$T/ba-out/gl-brief.audit.md"
ln -s "$T/ba-out" "$repo/docs/balink"
dl="$repo/docs/balink/gl-brief.md"
bal="$(fence "$FIN_R" advice-ba | python3 -I -c 'import sys; t = sys.stdin.buffer.read().decode("utf-8"); k = "<Step A.5 의 PAYLOAD 절대경로>"; sys.stdout.buffer.write(t.replace(k, sys.argv[1]).encode("utf-8"))' "$dl")"
o="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-iiii9999 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-iiii9999 bash -c "$bal" 2>&1)"
assert_contains "$o" "참고(advisory) 목록 건너뜀 — brief · audit · 상태 파일의 자리를 확인하지 못했거나, 링크를 거치거나" "보안: B-A — payload 폴더가 git 아닌 밖으로 가는 링크면 건너뛴다"
assert_contains "$o" "링크를 거친다" "보안: B-A — payload-root 의 사유를 보인다"
assert_eq "$(cat "$T/ba-out/gl-brief.audit.md")" "audit-victim" "보안: B-A — 폴더 링크 너머 audit 는 그대로다"
rm -f "$repo/docs/balink"

# M3 — 표지를 확인하지 못한 것(rc 2)은 남의 표지(rc 3)와 다른 말로 알린다. 표지 자리에 심은 링크가 rc 2 를 낸다.
printf 'marker-victim\n' > "$T/mk-victim"
d11="$repo/docs/k-design.md"; printf '# K\n' > "$d11"
o="$(open_at "$repo" "$d11" sess-mmmm3333 "$SR")"
S11="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d11")"
ledger "$S11/docreview-state.md" "$d11" 1
rm -f "$S11/reviewing-by"; ln -s "$T/mk-victim" "$S11/reviewing-by"
o="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-mmmm3333 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-mmmm3333 \
    bash -c "spec_path='$d11'
$(fence "$SR" advice-display)" 2>&1)"
assert_contains "$o" "표지를 확인하지 못했다(rc 2) — 원장 쓰기를 하지 않는다" "M3: spec-review 끝맺음 — rc 2 는 「표지를 확인하지 못했다」"
assert_not_contains "$o" "표지가 다른 세션 것이다" "M3: spec-review 끝맺음 — rc 2 를 남의 표지로 말하지 않는다"
d12="$repo/docs/l-brief.md"; printf '# L\n' > "$d12"
o="$(open_at "$repo" "$d12" sess-mmmm3333 "$RB")"
S12="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d12")"
ledger "$S12/docreview-state.md" "$d12" 1
rm -f "$S12/reviewing-by"; ln -s "$T/mk-victim" "$S12/reviewing-by"
ba12="$(fence "$FIN_R" advice-ba | python3 -I -c 'import sys; t = sys.stdin.buffer.read().decode("utf-8"); k = "<Step A.5 의 PAYLOAD 절대경로>"; sys.stdout.buffer.write(t.replace(k, sys.argv[1]).encode("utf-8"))' "$d12")"
o="$(cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-mmmm3333 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-mmmm3333 bash -c "$ba12" 2>&1)"
assert_contains "$o" "표지를 확인하지 못했다(rc 2) — 원장 쓰기를 하지 않는다" "M3: finishing B-A — rc 2 는 「표지를 확인하지 못했다」"
assert_not_contains "$o" "표지가 다른 세션 것이다" "M3: finishing B-A — rc 2 를 남의 표지로 말하지 않는다"
assert_not_contains "$o" "advice-list:" "M3: finishing B-A — rc 2 면 참고 목록을 읽지도 내지도 않는다"
assert_eq "$(cat "$T/mk-victim")" "marker-victim" "M3: 심은 표지 링크 너머는 그대로다"

d8="$repo/docs/h-design.md"; printf '# H\n' > "$d8"
o="$(open_at "$repo" "$d8" sess-jjjj0000 "$SR")"
S8="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d8")"
run_release() {   # run_release <sid>
  ( cd "$repo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" \
      bash -c "spec_path='$d8'
$(fence "$SR" ledger-release)" >/dev/null 2>&1 )
}
run_release sess-kkkk1111
assert_eq "$(cat "$S8/reviewing-by" 2>/dev/null)" "sess-jjjj0000" "fix1(3): 해제 펜스 — 남의 표지는 지우지 않는다"
run_release sess-jjjj0000
[ -e "$S8/reviewing-by" ] && no "fix1(3): 해제 펜스 — 주인이 불러도 표지가 남았다" || ok "fix1(3): 해제 펜스 — 주인이 부르면 표지가 사라진다"
assert_eq "$(cat "$S8/last-session" 2>/dev/null)" "sess-jjjj0000" "fix1(3): 해제 펜스 — last-session 에 주인 세션을 남겼다"

# (4) 표지 내용은 판결 줄에 그대로 실리지 않는다 — 두 줄 표지가 HELD 를 위조하지 못한다
d10="$repo/docs/i-design.md"; printf '# I\n' > "$d10"
S10="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$d10")"; mkdir -p "$S10"
printf 'sess-zzzz9999\nledger-open: HELD\n' > "$S10/reviewing-by"
for f in "$SR" "$RB"; do
  o="$(open_at "$repo" "$d10" sess-llll2222 "$f")"
  assert_eq "$(printf '%s\n' "$o" | tail -n 1)" "ledger-open: OTHER:(알 수 없는 표지)" "fix1(4): $(basename "$(dirname "$f")") — 두 줄 표지는 OTHER:(알 수 없는 표지)"
done

bash_with() {   # bash_with <파일> <고정 문자열> → 그 문자열을 담은 첫 bash 펜스
  awk -v pat="$2" '/^```bash$/ {b=1; buf=""; next} b && /^```$/ {b=0; if (!done && index(buf, pat)) {printf "%s", buf; done=1}; next} b {buf = buf $0 "\n"}' "$1"
}

# ── T8 fix1 — 도출 지점의 관문: 링크된 .docreview 면 STATE_DIR 이 비고 어느 펜스도 링크 너머에 쓰지 않는다 ──────
cgate() { awk '/codex-gate:begin[[:space:]]+runner=codex_review\.py/ {g=1; next} /codex-gate:end/ {g=0} g && /^```bash$/ {b=1; next} g && b && /^```$/ {b=0; next} g && b' "$1"; }
crashy() { printf '%s\n' "$1" | grep -E 'unbound variable|syntax error|Traceback|command not found' || true; }
SRIN="$(bash_with "$SR" '# 엔진 상태 — 이 문서만의 디렉토리')"; SRCX="$(cgate "$SR")"
RBBU="$(bash_with "$RB" 'nofollow_write.py" run --out "$BUNDLE" -- python3 "$PR/scripts/build_brief_bundle.py" "$PAYLOAD" "$AUDIT"')"; RBCX="$(cgate "$RB")"
for v in SRIN SRCX RBBU RBCX; do
  eval "x=\"\$$v\""; [ -n "$x" ] && ok "전제(T8 관문): 펜스 $v 를 뽑았다" || no "전제(T8 관문): 펜스 $v 가 비었다 — 아래 칸이 공허하다"
done
G_LINE='|| python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" ||'
python3 -I - "$SR" "$RB" "$FIN_R" ${ENGINE_SH[@]+"${ENGINE_SH[@]}"} <<'PY' && ok "T8 관문: STATE_DIR 을 도출하는 줄마다 바로 다음 줄이 path-inside 관문이다" || no "T8 관문: 관문 없는 STATE_DIR 도출이 있다"
import re, sys
der = re.compile(r'^\s*STATE_DIR="(?:\$\{STATE_DIR:-)?\$\(python3 "\$(SD|PR)/scripts/docreview_state\.py" state-dir-for ')
bad = []; n = 0
for p in sys.argv[1:]:
    ls = open(p, encoding="utf-8").read().split("\n")
    for i, l in enumerate(ls):
        m = der.match(l)
        if not m:
            continue
        n += 1
        g = '[ -z "${STATE_DIR:-}" ] || python3 "$%s/scripts/state_path.py" path-inside --root "${ROOT%%/.claude/spec-distill}" "$STATE_DIR" || ' % m.group(1)
        if g not in ls[i + 1] or 'STATE_DIR=""' not in ls[i + 1]:
            bad.append("%s:%d" % (p, i + 1))
print("\n".join(bad), file=sys.stderr)
sys.exit(1 if bad or n < 20 else 0)
PY
lk_env() { env -i PATH=/usr/bin:/bin HOME="$T" PYTHONDONTWRITEBYTECODE=1 CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 bash -c "$2" 2>&1; }
lk_setup() {   # lk_setup <repo> <밖 폴더> [link] → brief · 설계문서를 둔 저장소, link 면 .docreview 를 밖으로
  mkdir -p "$1/docs" && git -C "$1" init -q
  printf -- '---\ntype: interview-brief\n---\n# brief\n' > "$1/docs/b-interview.md"; printf -- '---\ntype: interview-audit\n---\n# a\n' > "$1/docs/b-interview.audit.md"
  printf '# D\n' > "$1/docs/d-design.md"
  mkdir -p "$2" "$1/.claude/spec-distill"
  [ "${3:-}" != link ] || ln -s "$2" "$1/.claude/spec-distill/.docreview"
}
lkr="$T/lk"; lko="$T/lk-outside"; lk_setup "$lkr" "$lko" link
[ -L "$lkr/.claude/spec-distill/.docreview" ] && ok "전제(T8 관문): .docreview 가 밖을 가리키는 링크다" || no "전제(T8 관문): 링크가 아니다"
# (b) spec-review — ## 입력 + codex 펜스
o="$(cd "$lkr" && lk_env sess-lk000001 "spec_path='$lkr/docs/d-design.md'
$SRIN
$SRCX")"
assert_eq "$(crashy "$o")" "" "T8 관문(b): spec-review 입력 + codex 펜스가 링크 아래에서 죽지 않는다"
assert_eq "$(ls -A "$lko")" "" "T8 관문(b): spec-review codex 펜스 뒤 링크 너머 폴더가 비어 있다"
# (c) reviewing-brief — 번들 펜스 · codex 펜스
o="$(cd "$lkr" && lk_env sess-lk000001 "PAYLOAD='$lkr/docs/b-interview.md'; AUDIT='$lkr/docs/b-interview.audit.md'
$RBBU")"
assert_eq "$(crashy "$o")" "" "T8 관문(c): reviewing-brief 번들 펜스가 링크 아래에서 죽지 않는다"
assert_contains "$o" "엔진 상태 디렉토리 없음" "T8 관문(c): 번들 펜스는 엔진 자리 없음으로 라운드를 시작하지 않는다"
o="$(cd "$lkr" && lk_env sess-lk000001 "PAYLOAD='$lkr/docs/b-interview.md'
$RBCX")"
assert_eq "$(crashy "$o")" "" "T8 관문(c): reviewing-brief codex 펜스가 링크 아래에서 죽지 않는다"
assert_eq "$(ls -A "$lko")" "" "T8 관문(c): reviewing-brief 펜스 뒤 링크 너머 폴더가 비어 있다"
# 양성 대조 — 링크가 없으면 같은 펜스가 원장 자리에 산출물을 만든다
lpr="$T/lkp"; lk_setup "$lpr" "$T/lkp-outside"
LP_SR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$lpr/.claude/spec-distill" --doc "$lpr/docs/d-design.md")"
mkdir -p "$LP_SR"; python3 "$SD/scripts/ledger_marker.py" acquire --dir "$LP_SR" --session sess-lk000001 >/dev/null
o="$(cd "$lpr" && lk_env sess-lk000001 "spec_path='$lpr/docs/d-design.md'
$SRIN
$SRCX")"
[ -d "$LP_SR/codex" ] && ok "T8 관문 양성 대조(b): 링크가 없으면 spec-review codex 펜스가 원장 자리에 실행 폴더를 만든다" || no "T8 관문 양성 대조(b): 원장 자리에 실행 폴더가 없다: $o"
o="$(cd "$lpr" && lk_env sess-lk000001 "PAYLOAD='$lpr/docs/b-interview.md'; AUDIT='$lpr/docs/b-interview.audit.md'
$RBBU")"
LP_RB="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$lpr/.claude/spec-distill" --doc "$lpr/docs/b-interview.md")"
[ -d "$LP_RB" ] && ok "T8 관문 양성 대조(c): 링크가 없으면 reviewing-brief 번들 펜스가 원장 자리를 만든다" || no "T8 관문 양성 대조(c): 원장 자리가 없다: $o"
assert_not_contains "$o" "엔진 상태 디렉토리 없음" "T8 관문 양성 대조(c): 링크가 없으면 엔진 자리 없음이 나지 않는다"

# ── 참고 목록 스크립트 — brief_advice.sh list · all ──────────────────────────────
# 경로에 빈칸 · 작은따옴표 · `$` 를 넣는다. 원장은 참고 셋과 계수가 있는 1라운드이고, audit 은 리뷰 결정 절이 있다.
bad="$repo/docs/x y'z\$HOME"; mkdir -p "$bad"; bap="$bad/m-brief.md"; baa="$bad/m-brief.audit.md"
printf '# M\n' > "$bap"; printf '# audit\n\n## 8. 리뷰 결정\n\n- 처음\n' > "$baa"
BSD="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$repo/.claude/spec-distill" --doc "$bap")"; mkdir -p "$BSD"
PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds
st = ds._empty(sys.argv[2], sys.argv[3]); st["round"] = 1; st["_body"] = "# x\n"
st["rounds"] = {"1": {"open_lineages": [], "progress": 0, "route_report": {"advice_new": 3, "advice_repeat": 0, "mc_preexisting_new": 0}}}
st["advice"] = {str(i): {"id": "F%d" % i, "round": 1, "layer": 1, "category": "overdesign", "anchor": "#a%d" % i, "summary": "참고 %d" % i,
                         "replacement": None, "shown": False, "sunk": False} for i in (1, 2, 3)}
ds.save_state(sys.argv[1], st)' "$BSD" "$bap" "$SD/references/docreview-profiles/brief.md"
ba_sh() {   # ba_sh <sid> <인자…> → 스크립트 출력(표준 오류 포함), rc 는 스크립트의 rc
  local sid="$1"; shift
  ( cd "$repo" && CLAUDE_CODE_SESSION_ID="$sid" DEVBREW_SPEC_DISTILL_SESSION_ID="$sid" bash "$BAS" "$@" 2>&1 )
}
ba_sums() { cksum < "$BSD/docreview-state.md"; cksum < "$baa"; }
sums0="$(ba_sums)"

# 다른 세션의 표지 — 읽지도 쓰지도 않고 그 표지를 남긴다
printf 'sess-pppp1111\n' > "$BSD/reviewing-by"
rc=0; o="$(ba_sh sess-qqqq2222 list "$bap")" || rc=$?
assert_eq "$rc" "0" "참고 목록: 다른 세션의 표지면 0 으로 끝난다"
assert_contains "$o" "다른 세션 것이다(rc 3)" "참고 목록: 다른 세션의 표지면 건너뛴다고 말한다"
assert_not_contains "$o" "advice-list:" "참고 목록: 다른 세션의 표지면 목록을 내지 않는다"
assert_eq "$(ba_sums)" "$sums0" "참고 목록: 다른 세션의 표지면 원장과 audit 이 그대로다"
assert_eq "$(cat "$BSD/reviewing-by" 2>/dev/null)" "sess-pppp1111" "참고 목록: 다른 세션의 표지가 남아 있다"

# 원장 폴더를 읽지 못함
if [ "$(id -u)" -eq 0 ]; then echo "  SKIP: 참고 목록: 원장 폴더를 읽지 못함 — root 는 권한 000 도 읽는다"
else
  chmod 000 "$BSD"; o="$(ba_sh sess-qqqq2222 list "$bap")"; chmod 755 "$BSD"
  assert_grep "$o" '참고\(advisory\) 목록 (없음|건너뜀)' "참고 목록: 원장 폴더를 읽지 못하면 없음이나 건너뜀 줄을 낸다"
  assert_eq "$(ba_sums)" "$sums0" "참고 목록: 원장 폴더를 읽지 못하면 audit 과 원장이 그대로다"
fi

# 하위 명령 · 인자 오류 — 원장을 건드리지 않는다
rm -f "$BSD/reviewing-by"; ls0="$(ls -A "$BSD")"
BGL="$SD/scripts/brief_gate_lines.sh"
for bargs in "" "상대.md" "$bap $bap"; do
  ( cd "$repo" && CLAUDE_CODE_SESSION_ID=sess-qqqq2222 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-qqqq2222 bash "$BGL" $bargs >/dev/null 2>&1 )
  assert_eq "$?" "2" "결과 글: 인자가 「${bargs##*/}」 면 rc 2"
done
for bargs in "" "show" "list" "all"; do   # 뒤의 둘은 경로가 없다
  o="$(ba_sh sess-qqqq2222 $bargs)"; assert_eq "$?" "2" "참고 목록: 인자가 「${bargs}」 뿐이면 rc 2"
done
o="$(ba_sh sess-qqqq2222 show "$bap")"; assert_eq "$?" "2" "참고 목록: 모르는 하위 명령이면 경로가 있어도 rc 2"
assert_eq "$(ba_sums) $(ls -A "$BSD")" "$sums0 $ls0" "참고 목록: 인자가 틀리면 원장 폴더와 audit 이 그대로다"

# all — 읽기만 한다. finishing-review.md 의 펜스로 부른다
BA_PH='<Step A.5 의 PAYLOAD 절대경로>'; BA_VAR='$BAP'   # 자리표를 환경 변수로 바꿔 경로 글자가 그대로 넘어가게 한다
allf="$(bash_with "$FIN_R" 'brief_advice.sh" all "$PAYLOAD"')"; lstf="$(fence "$FIN_R" advice-ba)"
case "$allf|$lstf" in *"$BA_PH"*"|"*"$BA_PH"*) ok "전제(참고 목록): 펜스 둘에 PAYLOAD 자리표가 있다" ;; *) no "전제(참고 목록): 펜스를 뽑지 못했거나 자리표가 없다 — 아래 칸이 공허하다" ;; esac
ba_fence() {   # ba_fence <sid> <펜스 본문> → 자리표를 채워 돌린 출력
  ( cd "$repo" && BAP="$bap" CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID="$1" DEVBREW_SPEC_DISTILL_SESSION_ID="$1" bash -c "${2//"$BA_PH"/$BA_VAR}" 2>&1 )
}
all_want="$(printf '%s
' '참고 전부 3건' '- [overdesign] #a1 — 참고 1' '- [overdesign] #a2 — 참고 2' '- [overdesign] #a3 — 참고 3')"
assert_eq "$(ba_fence sess-qqqq2222 "$allf")" "$all_want" "참고 전부: 첫 줄이 건수이고 항목을 모두 낸다"
if [ "$(LC_ALL=ko_KR.eucKR locale charmap 2>/dev/null)" = "eucKR" ]; then   # bash 3.2 는 이 로캘에서 한글이 든 파일을 읽지 못할 때가 있다
  assert_eq "$(LC_ALL=ko_KR.eucKR ba_sh sess-qqqq2222 all "$bap")" "$all_want" "참고 전부: EUC-KR 로캘에서도 같은 글을 낸다"
  # 이 로캘에서 실제로 깨지는 줄 — 지금 스크립트의 글자 배열이 우연히 깨지지 않아도 로캘 두 줄이 하는 일을 본다. 그 줄을 `SD=` 다음에 끼운 사본은
  # 두 줄이 있으면 C 로캘과 같은 글을 내고, 두 줄을 빼면 다르다.
  euc_copy() {   # euc_copy <폴더> <스크립트> [strip] → scripts/ 에 깨지는 줄을 끼운 사본, 나머지는 링크
    local d="$T/$1" f; mkdir -p "$d/scripts"
    for f in "$SD"/*; do [ "${f##*/}" = scripts ] || ln -sfn "$f" "$d/${f##*/}"; done
    for f in "$SD"/scripts/*; do ln -sfn "$f" "$d/scripts/${f##*/}"; done
    rm -f "$d/scripts/${2##*/}"
    awk -v strip="${3:-}" 'strip != "" && (/^lc="\$\{LC_ALL/ || /^\[ -z "\$lc" \]/) {next} {print} /^SD=/ {print ": \"다\""}' "$2" > "$d/scripts/${2##*/}"
  }
  n_euc=0
  for s in ${ENGINE_SH[@]+"${ENGINE_SH[@]}"}; do
    n_euc=$((n_euc + 1)); b="${s##*/}"; euc_copy "euc-keep-$n_euc" "$s"; euc_copy "euc-strip-$n_euc" "$s" strip
    euc_want="$(cd "$repo" && LC_ALL=C bash "$T/euc-keep-$n_euc/scripts/$b" 2>&1; echo "rc $?")"
    assert_contains "$euc_want" "인자 오류" "전제(EUC-KR · ${b}): 인자 없이 부르면 인자 오류를 낸다"
    assert_eq "$(cd "$repo" && LC_ALL=ko_KR.eucKR bash "$T/euc-keep-$n_euc/scripts/$b" 2>&1; echo "rc $?")" "$euc_want" "EUC-KR 로캘: ${b} — 깨지는 줄이 들어도 같은 글을 낸다"
    [ "$(cd "$repo" && LC_ALL=ko_KR.eucKR bash "$T/euc-strip-$n_euc/scripts/$b" 2>&1; echo "rc $?")" != "$euc_want" ] \
      && ok "EUC-KR 로캘(짝): ${b} — 로캘 두 줄을 빼면 그 줄에서 깨진다" || no "EUC-KR 로캘(짝): ${b} — 로캘 두 줄을 빼도 같은 글이다(깨지는 줄이 깨지지 않는다)"
  done
else echo "  SKIP: 참고 전부: EUC-KR 로캘 — ko_KR.eucKR 로캘이 없다"; fi
assert_eq "$(ba_sums) $(ls -A "$BSD")" "$sums0 $ls0" "참고 전부: 원장 폴더와 audit 을 바꾸지 않는다"

# 세션 번호를 모름 — 표지를 잡지 않고 3 으로 끝난다
o="$(cd "$repo" && env -u CLAUDE_CODE_SESSION_ID -u DEVBREW_SPEC_DISTILL_SESSION_ID bash "$BAS" list "$bap" 2>&1)"
assert_eq "$?" "3" "참고 목록: 세션 번호가 없으면 rc 3"
assert_not_contains "$o" "advice-list:" "참고 목록: 세션 번호가 없으면 목록을 내지 않는다"
assert_eq "$(ba_sums) $(ls -A "$BSD")" "$sums0 $ls0" "참고 목록: 세션 번호가 없으면 원장 폴더와 audit 이 그대로다"

# 앞 실행이 푼 표지가 없는 원장 — 새로 잡고, 쓰고, 끝에서 푼다
printf 'sess-pppp1111
' > "$BSD/last-session"
o="$(ba_fence sess-qqqq2222 "$lstf")"
assert_contains "$o" "advice-list: {" "참고 목록: 표지가 없으면 새로 잡아 목록을 낸다"
miss_ids() { printf '%s\n' "$1" | sed -n 's/^advice-missing: //p' | python3 -I -X utf8 -c 'import json, sys; print(" ".join(sorted(x["id"] for x in json.load(sys.stdin))))'; }
all_ids="$(printf '%s\n' "$o" | sed -n 's/^advice-list: //p' | python3 -I -X utf8 -c 'import json, sys; print(" ".join(sorted(x["id"] for x in json.load(sys.stdin)["items"])))')"
assert_eq "$(printf '%s\n' "$o" | grep -n -A1 '^advice-list: ' | tail -n 1 | cut -c 1-20 | sed 's/^[0-9]*-//' | cut -d: -f1)" "advice-missing" "참고 목록: advice-missing 줄이 advice-list 줄 바로 다음이다"
assert_eq "$(miss_ids "$o")" "$all_ids" "참고 목록: 결과 문서에 없는 항목을 모두 advice-missing 으로 낸다"
assert_contains "$o" "참고(advisory) 3건" "참고 목록: 항목 셋을 보인다"
# 이미 보인 항목도 결과 문서에 없으면 남는다 — 보인 뒤 옮기기 전에 끊긴 일이 참고 항목을 잃지 않는다. 문서에 있으면 빠진다
o2="$(ba_fence sess-qqqq2222 "$lstf")"
assert_contains "$o2" '"shown": true' "전제(참고 목록): 둘째로 돌 때 항목은 이미 보인 것이다"
assert_eq "$(miss_ids "$o2")" "$all_ids" "참고 목록: 이미 보인 항목도 결과 문서에 없으면 advice-missing 에 있다"
bap_was="$(cat "$bap")"; for id in $all_ids; do printf -- '- OQ9: 참고 (리뷰 %s)\n' "$id" >> "$bap"; done
o2="$(ba_fence sess-qqqq2222 "$lstf")"
assert_contains "$o2" "advice-missing: []" "참고 목록: 결과 문서에 다 있으면 advice-missing 은 빈 배열이다"
# 결과 문서를 읽지 못하면 빠진 항목이 없다고 하지 않는다. 프로필 파일이 사라져 목록을 그리지 못해도 빠진 항목은 낸다
printf '\xff' > "$bap"; o2="$(ba_fence sess-qqqq2222 "$lstf")"
assert_not_contains "$o2" "advice-missing:" "참고 목록: 결과 문서를 읽지 못하면 advice-missing 줄을 내지 않는다"
assert_contains "$o2" "아직 없는 참고 항목을 가리지 못했다" "참고 목록: 결과 문서를 읽지 못하면 가리지 못했다고 한다"
printf '%s\n' "$bap_was" > "$bap"
ba_profile() { PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds
st = ds.load_state(sys.argv[1]); st["profile"] = sys.argv[2]; ds.save_state(sys.argv[1], st)' "$BSD" "$1"; }
ba_profile "$T/gone/brief.md"; o2="$(ba_fence sess-qqqq2222 "$lstf")"; ba_profile "$SD/references/docreview-profiles/brief.md"
assert_contains "$o2" "판독 · 표시 실패" "전제(참고 목록): 프로필 파일이 없으면 목록을 읽지 못한다"
assert_eq "$(miss_ids "$o2")" "$all_ids" "참고 목록: 프로필 파일이 없어도 빠진 항목을 낸다"
[ -e "$BSD/reviewing-by" ] && no "참고 목록: 끝난 뒤 표지가 남았다" || ok "참고 목록: 끝난 뒤 표지가 없다"
assert_eq "$(cat "$BSD/last-session" 2>/dev/null)" "sess-qqqq2222" "참고 목록: 표지를 잡았다 푼 세션이 이 세션이다"
{ [ "$(cksum < "$baa")" != "$(printf '%s
' "$sums0" | sed -n 2p)" ] && [ "$(cksum < "$BSD/docreview-state.md")" != "$(printf '%s
' "$sums0" | sed -n 1p)" ]; }   && ok "참고 목록 양성 대조: 표지 주인이면 원장과 audit 에 쓴다" || no "참고 목록 양성 대조: 쓰지 않았다 — 위 「그대로다」 단언이 공허하다"

# 표지를 풀지 못함 — 남은 표지를 풀었다고 하지 않는다
if [ "$(id -u)" -eq 0 ]; then echo "  SKIP: 참고 목록: 표지를 풀지 못함 — root 는 쓰기 금지 폴더에도 쓴다"
else
  printf 'sess-qqqq2222
' > "$BSD/reviewing-by"
  chmod 555 "$BSD"; o="$(ba_sh sess-qqqq2222 list "$bap")"; rc=$?; chmod 755 "$BSD"
  assert_eq "$rc $(cat "$BSD/reviewing-by")" "2 sess-qqqq2222" "참고 목록: 표지를 풀지 못하면 rc 2 이고 표지가 남아 있다"
  assert_contains "$o" "표지 release 실패" "참고 목록: 표지를 풀지 못한 까닭을 낸다"
fi

# ── AC14 — 경로 대입 줄: 따옴표 · 명령 치환 · 역따옴표가 든 경로도 셸로 새지 않고 글자 그대로 넘어간다 ──────
pa_fill() {   # pa_fill <변수> <값> → spec-review 「경로 대입 줄」 펜스를 그 변수 · 값으로 채운 것
  fence "$SR" path-assign | python3 -I -c 'import sys
t = sys.stdin.read()
lines = t.split("\n")
lines[0] = lines[0].replace(" spec_path ", " " + sys.argv[1] + " ", 1)
t = "\n".join(lines).replace("\n<경로 그대로>\n", "\n" + sys.argv[2] + "\n", 1)
sys.stdout.write(t)' "$1" "$2"
}
PA_DEF="$(fence "$SR" path-assign)"
assert_eq "$(printf '%s\n' "$PA_DEF" | head -n 1)" "IFS= read -r spec_path <<'DEVBREW_PATH_EOF'" "AC14: 경로 대입 줄 펜스의 첫 줄이 따옴표 heredoc 읽기다"
assert_eq "$(printf '%s\n' "$PA_DEF" | sed -n '2,$p')" "$(printf '%s\n%s' '<경로 그대로>' 'DEVBREW_PATH_EOF')" "AC14: 경로 대입 줄 펜스가 값 줄 · 닫는 구분 줄로 끝난다"
hrepo="$T/repo-h"; mkdir -p "$hrepo" && git -C "$hrepo" init -q
hdir="$hrepo/docs/x'\$(touch $T/pwned-p)\`touch $T/pwned-q\`a\"b \$HOME"
mkdir -p "$hdir" && hdoc="$hdir/h-design.md" && printf '# H\n' > "$hdoc"
[ -f "$hdoc" ] && ok "전제(AC14): 따옴표 · 치환이 든 폴더에 설계문서를 만들었다" || no "전제(AC14): 적대 경로의 설계문서를 만들지 못했다"
o="$(cd "$hrepo" && CLAUDE_PLUGIN_ROOT="$SD" CLAUDE_CODE_SESSION_ID=sess-hhhh7777 DEVBREW_SPEC_DISTILL_SESSION_ID=sess-hhhh7777 \
    bash -c "$(pa_fill spec_path "$hdoc")
$(fence "$SR" ledger-open)
python3 \"\$SD/scripts/docreview_state.py\" init --state-dir \"\$STATE_DIR\" --doc \"\$spec_path\" --profile \"\$SD/references/docreview-profiles/design-doc.md\" >/dev/null" 2>&1)"; rc=$?
assert_eq "$rc $(printf '%s\n' "$o" | grep -cxF 'ledger-open: HELD')" "0 1" "AC14: 적대 경로로 경로 대입 줄 + 원장 열기 + 선결 init 이 돈다"
assert_eq "$(ls "$T" | grep -c '^pwned-')" "0" "AC14: 경로 안의 명령이 돌지 않았다"
HSD="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$hrepo/.claude/spec-distill" --doc "$hdoc")"
assert_eq "$(PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds; print(ds.load_state(sys.argv[1])["doc"] == sys.argv[2])' "$HSD" "$hdoc" 2>&1)" "True" "AC14: 원장의 doc 이 그 경로 글자 그대로다"
assert_eq "$(cat "$HSD/reviewing-by" 2>/dev/null)" "sess-hhhh7777" "AC14: 그 경로의 원장 자리에 표지가 섰다"
# 빈 값 — 값 줄을 비우면 변수가 빈 값이고 읽기가 실패하지 않는다(set -e 아래에서도).
o="$(bash -c "set -e
$(pa_fill bundle_arg '')
printf '[%s]' \"\$bundle_arg\"" 2>&1)"; rc=$?
assert_eq "$rc $o" "0 []" "AC14: 빈 값 줄은 빈 변수가 되고 읽기가 rc 0 이다"
# 문면 — 아홉 자리는 정의를 가리키고 따옴표 대입 꼴이 남지 않는다(음) · 정의는 한 곳이다(양).
assert_eq "$(grep -cE "(spec_path|bundle_arg|bundle_path|repo_root)=['\"]<" "$SR")" "0" "AC14: spec-review 에 따옴표 대입 꼴(spec_path='<…>' 등)이 남지 않는다"
assert_eq "$(grep -cF '<!-- path-assign:begin -->' "$SR")" "1" "AC14: 경로 대입 줄 정의가 한 곳이다"
# 자리별 — 펜스 마커마다, 그 펜스 바로 앞 산문(앞 펜스의 닫는 줄이나 제목 다음부터 마커까지)이 그 자리의 변수를 대며
# 경로 대입 줄을 가리킨다. 합계가 아니라 자리마다 잰다 — 한 자리의 가리킴이 다른 자리의 빠짐을 갚지 못한다.
python3 -I - "$SR" > "$T/pa-sites.txt" 2>&1 <<'PY'
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
SITES = [("bundle-entry", "spec_path bundle_arg repo_root"), ("ledger-open", "spec_path"), ("ledger-release", "spec_path"),
         ("codex-gate", "spec_path"), ("profile-content", "spec_path"), ("advice-display", "spec_path"),
         ("advice-all", "spec_path"), ("rejected-numbers", "spec_path repo_root"), ("roadmap-position", "bundle_path repo_root"),
         ("decision-line", "spec_path"), ("uncommitted-check", "spec_path"),
         ("roadmap-approval", "spec_path approval_choice")]
STOP = re.compile(r"(?m)^(?:```[^\n]*|#{1,6} [^\n]*)$")
bad = []
for name, need in SITES:
    mk = "<!-- %s:begin" % name
    if t.count(mk) != 1:
        bad.append("%s: 마커 %d개" % (name, t.count(mk)))
        continue
    head = t[:t.find(mk)]
    ends = [m.end() for m in STOP.finditer(head)]
    win = head[ends[-1] if ends else 0:]
    lines = [ln for ln in win.split("\n") if "경로 대입 줄을 붙" in ln]
    if not lines:
        bad.append("%s: 경로 대입 줄을 가리키지 않는다" % name)
        continue
    miss = [v for v in need.split() if not any("`%s`" % v in ln for ln in lines)]
    if miss:
        bad.append("%s: 가리키는 줄에 변수 %s 가 없다" % (name, " ".join(miss)))
para = [p for p in t.split("\n\n") if "이 블록보다 **먼저**" in p]
if len(para) != 1 or "경로 대입 줄" not in para[0]:
    bad.append("상태 디렉토리 블록: 먼저 대입하라는 문단이 경로 대입 줄을 가리키지 않는다")
print("\n".join(bad) if bad else "자리 전부")
PY
assert_eq "$(cat "$T/pa-sites.txt")" "자리 전부" "AC14: 펜스 앞 대입 자리마다 그 자리의 변수로 경로 대입 줄을 가리킨다"
# 추가 라운드 승인 — 고른 선택지 이름 · 기타 칸에 쓴 말도 따옴표 heredoc 으로 받아 = 꼴로 넘긴다(엔진까지 실제로 돈다).
# 대상은 도출한다: 엔진 절차 정본(reviewing-document.md)을 Read 하는 진입 skill 전부 — 정본이 = 꼴을 가르치므로 그 skill 의
# 문면이 옛 큰따옴표 자리표로 남으면 정본과 어긋난다(정본을 따르면 rc 2, skill 문면을 따르면 사용자 말이 셸로 샌다).
EA_SKILLS=""
for f in "$ROOT_REPO"/plugins/*/skills/*/SKILL.md; do
  grep -qF 'references/reviewing-document.md' "$f" && EA_SKILLS="$EA_SKILLS $f"
done
case " $EA_SKILLS " in *" $SR "*) ok "전제(AC14): 정본을 읽는 skill 집합에 spec-review 가 든다" ;; *) no "전제(AC14): 정본을 읽는 skill 집합에 spec-review 가 없다 — 아래 칸이 공허하다" ;; esac
case " $EA_SKILLS " in *" $RB "*) ok "전제(AC14): 정본을 읽는 skill 집합에 reviewing-brief 가 든다" ;; *) no "전제(AC14): 정본을 읽는 skill 집합에 reviewing-brief 가 없다 — 아래 칸이 공허하다" ;; esac
EA_VAR_SKILLS=""
for f in $EA_SKILLS; do
  n="${f#"$ROOT_REPO"/}"
  assert_eq "$(grep -cF -- '--extra-approval "<' "$f")" "0" "AC14: ${n} — 추가 라운드 승인 말이 큰따옴표 자리표로 남지 않는다"
  grep -qF -- '--extra-approval=' "$f" \
    && ok "AC14: ${n} — 추가 라운드 승인을 = 꼴로 넘긴다(문면)" || no "AC14: ${n} — 추가 라운드 승인의 = 꼴 넘김이 문면에 없다"
  if grep -qF -- '--extra-approval="$extra_approval"' "$f"; then
    EA_VAR_SKILLS="$EA_VAR_SKILLS $f"
    fence "$f" extra-approval | grep -qF "IFS= read -r -d '' extra_approval <<'" \
      && ok "AC14: ${n} — extra_approval 을 따옴표 heredoc 펜스로 정의한다" || no "AC14: ${n} — extra_approval 변수를 넘기는데 그것을 정의하는 따옴표 heredoc 펜스가 없다"
  fi
done
case " $EA_VAR_SKILLS " in *" $SR "*) ok "AC14: spec-review 가 extra_approval 변수로 넘긴다" ;; *) no "AC14: spec-review 가 extra_approval 변수로 넘기지 않는다(정본 = 꼴과 어긋남)" ;; esac
case " $EA_VAR_SKILLS " in *" $RB "*) ok "AC14: reviewing-brief 가 extra_approval 변수로 넘긴다" ;; *) no "AC14: reviewing-brief 가 extra_approval 변수로 넘기지 않는다(정본 = 꼴과 어긋남)" ;; esac
# 위 skill 들이 Read 하는 엔진 절차 정본도 같은 꼴 — 두 자리(1단계 스냅샷 · 추가 라운드 열기) 모두.
assert_eq "$(grep -cF -- '--extra-approval "<' "$RD_CANON")" "0" "AC14: reviewing-document.md 에 추가 라운드 승인 말의 큰따옴표 자리표가 없다(양성 짝: 아래 = 꼴 두 자리)"
assert_eq "$(grep -cF -- '--extra-approval="$extra_approval" --extra-approval-source label|typed' "$RD_CANON")" "2" "AC14: reviewing-document.md 의 두 자리가 extra_approval 변수를 = 꼴로 넘긴다"
assert_eq "$(grep -cF -- '`extra_approval` 은 부른 skill 이 따옴표 heredoc 으로 읽은' "$RD_CANON")" "2" "AC14: reviewing-document.md 의 두 자리가 변수의 출처(부른 skill 의 따옴표 heredoc)를 적는다"
EA_WORDS="$(printf '%s\n%s' "-열어 \"줘\" it's \$(touch $T/pwned-x) \`touch $T/pwned-y\` \$HOME" "둘째 줄 DEVBREW_PATH_EOF ")"
EA_WS="  앞뒤에 빈칸이 있는 말  "   # IFS= 없이 읽으면 앞뒤 빈칸이 잘린다
ea_fill() {   # ea_fill <파일> <말> → 그 파일 extra-approval 펜스의 자리를 그 말로 채운 것
  fence "$1" extra-approval | python3 -I -c 'import sys
t = sys.stdin.read()
sys.stdout.write(t.replace("\n<고른 선택지 이름 또는 기타 칸에 쓴 말 그대로>\n", "\n" + sys.argv[1] + "\n", 1))' "$2"
}
ea_count() {   # ea_count → 엔진 원장의 extra_rounds 항목 수
  PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds
print(len(ds.load_state(sys.argv[1]).get("extra_rounds") or []))' "$HSD" 2>&1
}
ea_run() {   # ea_run <파일> <말> <설명> — 그 파일의 펜스로 말을 읽어 추가 라운드를 열고 원장에 글자 그대로 남았는지 잰다
  local ea_before o rc
  ea_before="$(ea_count)"
  o="$(cd "$hrepo" && bash -c "set -e
$(ea_fill "$1" "$2")
python3 \"$SD/scripts/docreview_state.py\" begin-round --state-dir \"$HSD\" --extra-approval=\"\$extra_approval\" --extra-approval-source typed" 2>&1)"; rc=$?
  assert_eq "$rc $(PYTHONPATH="$SD/scripts" python3 -c 'import sys, docreview_state as ds
x = ds.load_state(sys.argv[1]).get("extra_rounds") or [{}]
print(len(x) == int(sys.argv[3]) + 1 and x[-1].get("quote") == sys.argv[2])' "$HSD" "$2" "$ea_before" 2>&1)" "0 True" "AC14: ${1#"$ROOT_REPO"/} — $3 엔진의 추가 라운드 승인에 글자 그대로 남는다"
  [ "$rc" -eq 0 ] || printf '      출력: %s\n' "$o"
}
for i in 1 2 3; do python3 "$SD/scripts/docreview_state.py" begin-round --state-dir "$HSD" >/dev/null; done
for f in $EA_VAR_SKILLS; do   # skill 마다 그 skill 의 펜스로 말 둘의 추가 라운드 승인을 연다
  n="${f#"$ROOT_REPO"/}"
  [ -n "$(fence "$f" extra-approval)" ] && ok "전제(AC14): ${n} — 추가 라운드 승인 펜스를 뽑았다" || no "전제(AC14): ${n} — 추가 라운드 승인 펜스가 비었다 — 아래 칸이 공허하다"
  ea_run "$f" "$EA_WORDS" "따옴표 · 치환 · 「-」 머리 · 두 줄 · 끝 빈칸 말이"
  ea_run "$f" "$EA_WS" "앞뒤 빈칸이 있는 말이"
done
assert_eq "$(ls "$T" | grep -c '^pwned-')" "0" "AC14: 추가 라운드 승인 말 안의 명령이 돌지 않았다"
finish

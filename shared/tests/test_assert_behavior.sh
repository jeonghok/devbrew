#!/usr/bin/env bash
# guards: shared/tests/**
#
# assert.sh 헬퍼의 **종료 행동**을 고정한다.
#
# 왜 호출 수로 부족한가(설계 §9.2): "통합 전후 assertion 호출 수 대조"는
# `exit`→계속 전환에 **완전히 불변**이다. 헬퍼를 하나로 합치면서 실패 시
# 즉시 종료하던 것을 계속 진행하게 바꿔도 수 축은 그대로 통과한다 —
# 그러면 뒤 assertion들이 오염된 상태에서 돌고, 스위트는 여전히 "N개 실행"을 보고한다.
#
# 그래서 여기서는 **의도적으로 실패시키는 fixture**로 각 헬퍼가 실패 후
# 이어지는 줄을 실행하는지 아닌지를 직접 관측한다.
set -u
# 위 `# guards:` 선언의 짝 — 이 파일이 실제로 읽는 것은 `$HERE/assert.sh`
# (즉 `shared/tests/assert.sh`) 하나뿐이므로 그 경로를 낸다(repo-root 상대경로, 한 줄).
# 빈 출력으로 답하면 test_guards_coverage_bidirectional.sh:71 이 이 파일을 "미지원 —
# 커버리지 대조 대상 아님"으로 분류해 선언(`# guards:`)이 검증되지 않은 채 남는다
# 〔실측: 2026-08-17 리뷰 라운드 1 I1 — 그 결과 선언 보유 3파일이 전부 자기제외돼
# bidirectional 락의 방향 A(:76-89)·방향 B(:91-102)가 산 대상 0개였다〕. 관례는
# test_guards_coverage_bidirectional.sh:23.
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "shared/tests/assert.sh"
  exit 0
fi
HERE="$(cd "$(dirname "$0")" && pwd)"
pass=0; fail=0
t_ok() { pass=$((pass+1)); echo "  ✓ $1"; }
t_no() { fail=$((fail+1)); echo "  ✗ $1"; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/assert-behav.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT
# 파일 대상 헬퍼의 픽스처. `absent-file` 은 **만들지 않는다** — 부재 시 fail-closed 인지를
# 아래에서 잰다. 없는 파일에 grep 하면 부재 검사가 vacuous 하게 통과하기 때문이다.
printf 'NEEDLE here\n' > "$TMP/present.txt"
printf 'prefix -v suffix\n' > "$TMP/dashpattern.txt"

# 실패를 유발한 뒤 SENTINEL 을 찍는다. SENTINEL 이 보이면 "계속 진행", 안 보이면 "즉시 종료".
probe() {   # $1 = 헬퍼 호출 한 줄
  cat > "$TMP/probe.sh" <<PROBE
#!/usr/bin/env bash
set -u
. "$HERE/assert.sh"
$1
echo "SENTINEL_REACHED"
finish
PROBE
  bash "$TMP/probe.sh" 2>&1
}

# 계약: 판정 헬퍼는 **실패를 세고 계속 진행**한다. 종료는 finish 가 한다.
# (즉시 종료형으로 바꾸고 싶다면 그것은 계약 변경이고, 이 락이 RED 로 알린다.)
for call in 'assert_eq "a" "b" "의도적 실패"' \
            'assert_contains "haystack" "없는것" "의도적 실패"' \
            'assert_not_contains "haystack" "hay" "의도적 실패"' \
            'assert_grep "text" "없는패턴" "의도적 실패"' \
            'assert_not_grep "text" "te.t" "의도적 실패"' \
            'assert_count_ge "echo 1" 5 "의도적 실패"' \
            'assert_file_absent "'"$TMP"'/present.txt" "NEEDLE" "의도적 실패"' \
            'assert_file_grep "'"$TMP"'/absent-file" "x" "의도적 실패"' \
            'no "의도적 실패"'; do
  out="$(probe "$call")"
  case "$out" in
    *SENTINEL_REACHED*) t_ok "행동: ${call%% *} 실패 후 계속 진행 (계약대로)" ;;
    *) t_no "행동: ${call%% *} 가 실패 시 즉시 종료한다 — 계약이 바뀌었다 (통합이 이빨을 뺐을 수 있다)" ;;
  esac
  case "$out" in
    *"의도적 실패"*) t_ok "행동: ${call%% *} 가 실패 메시지를 낸다" ;;
    *) t_no "행동: ${call%% *} 가 실패를 조용히 삼킨다" ;;
  esac
done

# 부재 fail-closed 를 rc 로 잰다(CRITICAL C1, 2026-08-17 리뷰 라운드 1) — 위 루프의
# `*SENTINEL_REACHED*`·`*"의도적 실패"*` 검사는 ok()/no() 가 **같은 메시지**를 찍으므로
# 반전 축(가드가 통과 분기로 바뀌는 것)을 구별하지 못한다. finish 의 종료코드(rc)로 직접
# 잰다 — vacuous 통과라면 finish 가 0 으로 끝난다.
for fc in 'assert_file_grep' 'assert_file_absent'; do
  out="$(probe "$fc \"$TMP/absent-file\" \"x\" \"부재 fail-closed\"")"; rc=$?
  [ "$rc" -ne 0 ] \
    && t_ok "부재: $fc 가 없는 파일을 실패로 센다 (fail-closed, rc=$rc)" \
    || t_no "부재: $fc 가 없는 파일을 vacuous 통과시킨다 (ok()/무판정 return 반전 가능성, rc=$rc)"
done

# assert_not_contains 의 판정 방향을 rc 로 잰다(IMPORTANT I4, 2026-08-17 리뷰 라운드 1) —
# no()/ok() 완전 반전도 메시지만으로는 못 잡으므로(C1과 같은 이유) finish 종료코드로
# 직접 확인한다. 음의 짝(성공 경로)도 함께 재 "항상-실패" 헬퍼가 아님을 증명한다.
out="$(probe 'assert_not_contains "haystack" "hay" "의도적 실패"')"; rc=$?
[ "$rc" -ne 0 ] \
  && t_ok "행동: assert_not_contains 가 금지 문자열이 있으면 finish 를 non-zero 로 만든다" \
  || t_no "행동: assert_not_contains 가 금지 문자열이 있는데 finish 가 0 — no/ok 반전 가능성"
out="$(probe 'assert_not_contains "haystack" "없는것" "성공"')"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "행동: assert_not_contains 가 금지 문자열이 없으면 finish 를 0 으로 유지한다" \
  || t_no "행동: assert_not_contains 가 성공 경로인데 finish 가 non-zero — 항상-실패 가능성"

# finish 는 실패가 있으면 non-zero 로 끝나야 한다. 여기가 무너지면 스위트 전체가
# "전부 GREEN"으로 보고된다 — 가장 조용한 실패 모드.
out="$(probe 'assert_eq "a" "b" "의도적 실패"')"; rc=$?
[ "$rc" -ne 0 ] \
  && t_ok "행동: 실패가 있으면 finish 가 non-zero" \
  || t_no "행동: 실패가 있는데 finish 가 0 — 스위트 전체가 거짓 GREEN"

# 양의 짝 — 성공 경로에서는 0 이어야 한다. 없으면 "무엇이든 non-zero"와 구별 안 된다.
out="$(probe 'assert_eq "a" "a" "성공"')"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "행동: 실패가 없으면 finish 가 0" \
  || t_no "행동: 성공 경로가 non-zero — 항상-실패 헬퍼"

# 실패 줄의 **접두**를 못박는다. 위 루프의 `*"의도적 실패"*` 검사는 메시지가 나오는지만
# 보므로 **접두 변경에 완전히 불변**이다. 그런데 `tools/suite/run-all.sh` 와 spec-distill 의
# `merge_check.py` 는 실패 이름을 `✗ ` 줄에서 뽑는다 — 접두가 바뀌면 어느 단언이 실패했는지
# 그 두 자리가 이름을 뽑지 못한다. 그래서 접두 자체가 락 대상이다.
out="$(probe 'no "접두 프로브"')"
grep -q '^  ✗ 접두 프로브$' <<< "$out" \
  && t_ok "출력: 실패 줄 접두가 '  ✗ ' 다 (run-all.sh · merge_check.py 가 읽는 접두)" \
  || t_no "출력: 실패 줄 접두가 '  ✗ ' 가 아니다 — run-all.sh · merge_check.py 가 실패 이름을 못 뽑는다"
# 음의 짝 — 성공 줄도 함께 잰다. 실패 줄만 보면 "모든 줄이 ✗ 로 시작"하는 판본도 통과한다.
out="$(probe 'ok "접두 프로브"')"
grep -q '^  ✓ 접두 프로브$' <<< "$out" \
  && t_ok "출력: 성공 줄 접두가 '  ✓ ' 다" \
  || t_no "출력: 성공 줄 접두가 '  ✓ ' 가 아니다"

# field 의 **인자 순서**와 "값만·공백 보존"을 못박는다. 통합이 순서를 뒤집으면 호출부가
# 빈 문자열끼리 비교하며 조용히 통과하므로, 순서 자체가 락 대상이다. fixture 값은 **공백을
# 포함**시킨다(IMPORTANT I2, 2026-08-17 리뷰 라운드 1) — 단일 토큰(`true`)이면
# `awk '{print $2}'`류 첫-토큰-only 회귀가 우연히 통과한다.
CLAUDE_CONFIG_DIR="$TMP" . "$HERE/assert.sh"   # 이 파일은 finish 를 부르지 않는다 — 폴더를 만들지 않게 한다
got="$(field 'codex_available' 'codex_available: not available here
skip_reason: none')"
[ "$got" = "not available here" ] \
  && t_ok "field: 인자 순서 <key> <text>, 값만·공백 보존해 반환" \
  || t_no "field: 인자 순서/반환이 계약과 다르다 (got='$got')"

# `--` 보존을 잰다(IMPORTANT I5, 2026-08-17 리뷰 라운드 1) — 위 probe 목록의 ERE 는
# 전부 `-`로 시작하지 않으므로 `grep -qE --`의 `--`를 지워도 우연히 통과한다. `-`로
# 시작하는 패턴으로 4개 헬퍼(텍스트 대상 둘 + 파일 대상 둘) 전부를 rc 로 잰다 —
# 메시지만으론 ok()/no() 반전을 못 잡는다(C1과 같은 이유).
out="$(probe 'assert_grep "prefix -v suffix" "-v" "대시 패턴 매치 기대"')"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "-- 보존: assert_grep 이 '-'로 시작하는 패턴을 리터럴로 매치한다" \
  || t_no "-- 보존: assert_grep 이 '-'로 시작하는 패턴에서 실패한다 (-- 누락 의심, rc=$rc)"
out="$(probe 'assert_not_grep "prefix -v suffix" "-v" "대시 패턴 발견 → 실패 기대"')"; rc=$?
[ "$rc" -ne 0 ] \
  && t_ok "-- 보존: assert_not_grep 이 '-'로 시작하는 금지 패턴을 찾아 실패로 센다" \
  || t_no "-- 보존: assert_not_grep 이 '-'로 시작하는 패턴을 못 찾아 vacuous 통과시킨다 (-- 누락 의심, rc=$rc)"
out="$(probe "assert_file_grep \"$TMP/dashpattern.txt\" \"-v\" \"대시 패턴 파일 매치 기대\"")"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "-- 보존: assert_file_grep 이 '-'로 시작하는 패턴을 리터럴로 매치한다" \
  || t_no "-- 보존: assert_file_grep 이 '-'로 시작하는 패턴에서 실패한다 (-- 누락 의심, rc=$rc)"
out="$(probe "assert_file_absent \"$TMP/dashpattern.txt\" \"-v\" \"대시 패턴 파일 발견 → 실패 기대\"")"; rc=$?
[ "$rc" -ne 0 ] \
  && t_ok "-- 보존: assert_file_absent 가 '-'로 시작하는 금지 패턴을 찾아 실패로 센다" \
  || t_no "-- 보존: assert_file_absent 가 '-'로 시작하는 패턴을 못 찾아 vacuous 통과시킨다 (-- 누락 의심, rc=$rc)"

# 큰 텍스트 · pipefail 에서 판정이 뒤집히지 않는지 rc 로 잰다. 텍스트 대상 헬퍼가 파이프로
# grep 에 넘기면, 호출 테스트가 `set -o pipefail` 이고 텍스트가 파이프 버퍼보다 클 때 grep 이
# 첫 줄에서 끝나며 printf 가 SIGPIPE 로 죽어 파이프라인이 실패로 읽힌다 — 맞는데 실패
# (assert_grep), 금지 패턴이 있는데 통과(assert_not_grep, 부재 락 fail-open). 2MB 로 30/30
# 재현했다(2026-10-16). 첫 줄에 맞는 글을 두어 grep 이 가장 일찍 끝나게 한다.
{ printf 'MATCH_HERE\n'; head -c 2000000 /dev/zero | tr '\0' 'x'; printf '\n'; } > "$TMP/big.txt"
probe_pf() {   # $1 = 헬퍼 호출 한 줄 — $BIG 에 큰 텍스트, pipefail 켬
  cat > "$TMP/probe_pf.sh" <<PROBE
#!/usr/bin/env bash
set -u -o pipefail
. "$HERE/assert.sh"
BIG="\$(cat "$TMP/big.txt")"
$1
finish
PROBE
  bash "$TMP/probe_pf.sh" 2>&1
}
out="$(probe_pf 'assert_grep "$BIG" "MATCH_HERE" "큰 텍스트 매치"')"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "pipefail: assert_grep 이 큰 텍스트의 첫 줄 매치를 통과로 센다" \
  || t_no "pipefail: assert_grep 이 맞는 큰 텍스트를 실패로 센다 — 파이프 SIGPIPE 의심 (rc=$rc)"
out="$(probe_pf 'assert_not_grep "$BIG" "MATCH_HERE" "큰 텍스트 금지 패턴 → 실패 기대"')"; rc=$?
[ "$rc" -ne 0 ] \
  && t_ok "pipefail: assert_not_grep 이 큰 텍스트의 금지 패턴을 실패로 센다" \
  || t_no "pipefail: assert_not_grep 이 금지 패턴이 있는 큰 텍스트를 통과시킨다 — 부재 락 fail-open (rc=$rc)"
# 양의 짝 — 없는 패턴이면 assert_not_grep 은 통과여야 한다(항상-실패 헬퍼가 아님).
out="$(probe_pf 'assert_not_grep "$BIG" "NOT_THERE" "큰 텍스트 금지 패턴 없음"')"; rc=$?
[ "$rc" -eq 0 ] \
  && t_ok "pipefail: assert_not_grep 이 금지 패턴 없는 큰 텍스트를 통과로 센다" \
  || t_no "pipefail: assert_not_grep 이 금지 패턴 없는 큰 텍스트를 실패로 센다 (rc=$rc)"
# field 도 첫 매치에서 끝난다 — pipefail 이면 값은 맞아도 rc 141 이 `set -e` · `$?` 호출부를 깬다.
for fn in field; do
  out="$(probe_pf 'got="$('"$fn"' MATCH_HERE "MATCH_HERE: v
$BIG")"; r=$?; [ "$r" -eq 0 ] && ok "rc 0" || no "rc $r"')"; rc=$?
  [ "$rc" -eq 0 ] \
    && t_ok "pipefail: $fn 이 큰 텍스트에서 rc 0 으로 끝난다" \
    || t_no "pipefail: $fn 이 큰 텍스트에서 non-zero 로 끝난다 — 파이프 SIGPIPE 의심 ($out)"
done

# 하나만 돌린 테스트가 실행한 사람의 ~/.claude 를 읽지 않는지 잰다. 전체 실행에서는 run_one.sh 가 이미 폴더를 준다.
config_probe() {   # config_probe <설정값 | -> <파일 이름> <본문> — 「-」 면 변수를 없앤다
  { printf '#!/usr/bin/env bash\nset -eu\n%s\n. "%s/assert.sh"\n%s\n' "${4:-}" "$HERE" "$3"; } > "$TMP/$2"
  if [ "$1" = - ]; then env -u CLAUDE_CONFIG_DIR TMPDIR="$TMP/cfg-tmp" bash "$TMP/$2" 2>&1
  else CLAUDE_CONFIG_DIR="$1" TMPDIR="$TMP/cfg-tmp" bash "$TMP/$2" 2>&1; fi
}
mkdir "$TMP/cfg-tmp"
SHOW="bash -c 'echo \"dir=\$CLAUDE_CONFIG_DIR\"; [ -d \"\$CLAUDE_CONFIG_DIR\" ] && echo \"n=\$(ls -A \"\$CLAUDE_CONFIG_DIR\" | wc -l | tr -d \" \")\"'"
for given in - ""; do
  name="없을 때"; [ "$given" = - ] || name="빈 값일 때"
  out="$(config_probe "$given" cfg.sh "$SHOW; echo x > \"\$CLAUDE_CONFIG_DIR/f\"; finish")"; rc=$?
  dir="$(sed -n 's/^dir=//p' <<< "$out")"
  case "$dir" in "$TMP/cfg-tmp/"*) t_ok "설정 폴더($name): 하위 프로세스가 임시 폴더를 받는다" ;; *) t_no "설정 폴더($name): 하위 프로세스가 임시 폴더를 받지 못했다 ($out)" ;; esac
  grep -qx 'n=0' <<< "$out" && t_ok "설정 폴더($name): 비어 있다" || t_no "설정 폴더($name): 비어 있지 않거나 없다 ($out)"
  { [ "$rc" -eq 0 ] && [ -n "$dir" ] && [ ! -e "$dir" ]; } && t_ok "설정 폴더($name): finish 가 지우고 0 으로 끝난다" || t_no "설정 폴더($name): finish 뒤에 남았거나 rc 가 0 이 아니다 (rc=$rc, $dir)"
  config_probe "$given" cfg.sh 'no "의도적 실패"; finish' >/dev/null; rc=$?
  [ "$rc" -eq 1 ] && t_ok "설정 폴더($name): 실패가 있으면 폴더를 지운 뒤에도 1 로 끝난다" || t_no "설정 폴더($name): 실패가 있는데 rc=$rc"
done
[ -z "$(ls -A "$TMP/cfg-tmp")" ] && t_ok "설정 폴더: 임시 폴더에 남은 것이 없다" || t_no "설정 폴더: 남았다 ($(ls -A "$TMP/cfg-tmp"))"
mkdir "$TMP/mine"; echo keep > "$TMP/mine/devbrew.md"
out="$(config_probe "$TMP/mine" cfg.sh "$SHOW; finish")"
grep -qxF "dir=$TMP/mine" <<< "$out" && t_ok "설정 폴더: 이미 정한 값을 그대로 쓴다" || t_no "설정 폴더: 정한 값을 바꿨다 ($out)"
[ "$(cat "$TMP/mine/devbrew.md" 2>/dev/null)" = keep ] && t_ok "설정 폴더: 받은 폴더와 그 안의 파일을 지우지 않는다" || t_no "설정 폴더: 받은 폴더를 지웠다"
# 만들지 않은 폴더의 이름이 환경에 있어도 지우지 않는다
out="$(_ASSERT_CONFIG="$TMP/mine" config_probe "$TMP/mine" cfg.sh finish)"
[ -e "$TMP/mine/devbrew.md" ] && t_ok "설정 폴더: 환경으로 받은 이름을 지우지 않는다" || t_no "설정 폴더: 환경으로 받은 이름을 지웠다"
out="$(config_probe - cfg.sh finish 'trap "echo BEFORE" EXIT')"
grep -qx BEFORE <<< "$out" && t_ok "설정 폴더: source 앞에 둔 trap 이 돈다" || t_no "설정 폴더: source 앞에 둔 trap 이 사라졌다 ($out)"
out="$(config_probe - cfg.sh 'trap "echo AFTER" EXIT; finish')"
grep -qx AFTER <<< "$out" && t_ok "설정 폴더: source 뒤에 둔 trap 이 돈다" || t_no "설정 폴더: source 뒤에 둔 trap 이 사라졌다 ($out)"
[ -z "$(ls -A "$TMP/cfg-tmp")" ] && t_ok "설정 폴더: trap 을 바꾼 테스트도 남기지 않는다" || t_no "설정 폴더: trap 을 바꾼 테스트가 남겼다"
out="$(env -u CLAUDE_CONFIG_DIR TMPDIR="$TMP/없는 폴더" bash "$TMP/cfg.sh" 2>&1)"; rc=$?
[ "$rc" -eq 1 ] && t_ok "설정 폴더: 만들지 못하면 실패로 센다" || t_no "설정 폴더: 만들지 못했는데 rc=$rc ($out)"

# running: ps 가 답하지 않을 때는 그 뒤에 다시 물은 kill -0 의 답을 따른다. 부모가 거두지 않는 프로세스가 생기지 않게 고아로 띄운다.
( sleep 300 >/dev/null 2>&1 & echo $! > "$TMP/pid" )
pid="$(cat "$TMP/pid")"
( ps() { return 1; }; running "$pid" ); rc=$?
[ "$rc" -eq 0 ] && t_ok "running: ps 가 답하지 않고 살아 있으면 0" || t_no "running: ps 가 답하지 않는데 산 프로세스를 끝났다고 한다 (rc=$rc)"
( ps() { kill "$pid" 2>/dev/null; for _ in $(seq 100); do kill -0 "$pid" 2>/dev/null || break; sleep 0.05; done; return 1; }; running "$pid" ); rc=$?
[ "$rc" -eq 1 ] && t_ok "running: ps 가 답하지 않는 사이에 끝났으면 1" || t_no "running: ps 가 답하지 않는 사이에 끝난 프로세스를 돈다고 한다 (rc=$rc)"
kill "$pid" 2>/dev/null

echo; echo "Total: $((pass+fail)) | Pass: $pass | Fail: $fail"
[ "$fail" -eq 0 ]

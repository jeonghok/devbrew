# shellcheck shell=bash
# rts_leftovers.sh — run-test-selection.sh 가 만든 임시 파일이 남았는지 보고 테스트 폴더를 지우는 헬퍼.
# `source` 해서 쓴다. 호출자가 assert.sh 를 먼저 읽고 RTS(대상 스크립트) · _OWN_TMP(이 테스트의 임시 폴더) ·
# REPO(케이스의 폴더, _OWN_TMP 아래)를 정해 둬야 한다.
#
#   rmrepo         케이스의 폴더를 지운다. 지우기 전에 남은 것이 있으면 이름을 내고 실패로 센다.
#   own_tmp_done   EXIT trap. _OWN_TMP 를 지운다. 지우기 전에 남은 것이 있으면 이름을 내고 실패로 끝낸다.

# rts_leftovers <폴더> — <폴더> 아래에 남은 임시 파일을 줄마다 낸다. 이름 꼴은 대상 스크립트의 `mktemp` 줄에서 읽는다.
# 하나도 읽지 못하면 그 사실을 낸다 — 보지 못한 것이 「남은 것 없음」 으로 읽히지 않는다.
rts_leftovers() {
  local pats p
  pats="$(grep -E '\bmktemp ' "$RTS" | grep -oE '[^/" ]*XXX+' | tr X '?')"
  [ -n "$pats" ] || { printf '(이름 꼴을 읽지 못했다: %s)\n' "$RTS"; return; }
  while IFS= read -r p; do find "$1" -name "$p"; done <<< "$pats"
}
rmrepo() {
  local left; left="$(rts_leftovers "$REPO")"
  [ -z "$left" ] || no "대상 스크립트의 임시 파일이 남았다: $left"
  cd / && rm -rf "$REPO"
}
own_tmp_done() {
  local rc=$? left
  left="$(rts_leftovers "$_OWN_TMP")"
  rm -rf -- "$_OWN_TMP"
  [ -z "$left" ] || { printf '  ✗ 대상 스크립트의 임시 파일이 남았다: %s\n' "$left"; rc=1; }
  exit "$rc"
}

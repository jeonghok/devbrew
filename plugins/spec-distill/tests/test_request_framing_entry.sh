#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md
#
# `intent-sync` skill 의 `## 진입 단계` 가 자기 책임을 실제로 담고 있는가 — 빈 요청의 주제 질문. `/intent-sync` 명령 파일이 없는 것과
# 메모 · 워크트리 · 끝 절의 규칙 몇도 본다.
# 가벼운 일의 다섯 패턴을 이 파일에 복제하지 않았는지도 본다(정본은 `references/trivia-escape.md`).
#
# ── 이 락이 재지 «못하는» 것 ───────────────────────────────────────────────
# 진입 단계 단언은 전부 **그 절 어딘가에 그 리터럴이 있는가**를 보는 부분 문자열 검사다.
# 리터럴이 어느 문맥에 있는지, 그 문맥이 리터럴을 **긍정하는지 부정하는지**는 보지 않는다.
# 절 끝에 「아래를 **항상 무시**한다」는 문단을 붙이고 그 안에서 같은 리터럴을 인용하기만
# 해도 이 스위트는 GREEN 이다 — 「책임을 담고 있다」는 주장은 **리터럴 실재까지만** 보장한다.
# 리터럴 «삭제» 축에는 이빨이 있고, 리터럴 «부정» 축에는 없다 — 그 경계가 여기다.
#
# 실행할 대상이 있는 락은 관측된 사후상태로 판정해 이 부류를 넘는다. 진입 단계는
# 실행되는 코드가 아니라 모델이 읽는 지시문이라 같은 방법을 쓸 수 없다 — 갭을 닫는 대신
# 여기 적어 둔다. 사전 검사 줄 자체(감시줄 · kill switch 판정)는 `shared/` 의 진입 테스트가 잰다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
CMD="$SD/skills/intent-sync/SKILL.md"
. "$ROOT/shared/tests/assert.sh"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/intent-sync/SKILL.md"
  exit 0
fi

[ -f "$CMD" ] || { no "skill 파일 부재: $CMD"; finish; exit $?; }
ok "skill 파일 실재"

ENTRY="$(awk '/^## 진입 단계/{f=1;next} f&&/^## /{exit} f' "$CMD")"
[ -n "$ENTRY" ] && ok "진입 단계(양성): \`## 진입 단계\` 절을 읽었다" \
  || no "진입 단계(양성): \`## 진입 단계\` 절이 없다 — 아래 단언이 공허하다"

# 옛 이름의 명령 파일이 없는지는 test_stale_terms.sh 의 V10 이 잰다.
[ ! -e "$SD/commands/intent-sync.md" ] \
  && ok "\`/intent-sync\` 명령 파일이 없다 (skill 이 진입점)" \
  || no "\`commands/intent-sync.md\` 가 있다 — 명령과 skill 이 같은 이름으로 겹친다"

# 5패턴을 여기 «복제하지» 않았는가 — 정본이 있는데 사본이 있으면 둘이 갈라진다.
pc="$(grep -cE '^[0-9]\. \*\*(Typo|주석-only|formatting|단일 식별자|짧은 요청)' "$CMD")"
[ "$pc" -eq 0 ] \
  && ok "5패턴 본문이 복제되지 않았다 (정본만)" \
  || no "5패턴 본문이 이 파일에 복제돼 있다 (${pc}줄) — 정본과 갈라진다"

# --- 다시 검증할 것 → 모델의 메모 (절 스코프) ------------------------------------------------
# 옛 seed 의 마지막 문단(«다시 검증할 것 —»)이 맡던 일 — 이 단계가 확인하지 못한 것 · 열린 것을 다음 단계에 넘긴다 —
# 은 기록의 `## 모델의 메모` 가 맡는다(걸음 2 의 꼴 규칙 · 걸음 3 의 「확인 못 함」).
SK="$ROOT/plugins/spec-distill/skills/intent-sync/SKILL.md"
fsec() { awk -v h="$1" '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,h)==1)f=1} f' "$SK"; }
grep -qF '이 단계의 추론 · 읽은 사실 · 확인 못 한 것 · 아직 열린 것을 적는다' <<<"$(fsec '## 걸음 2 — 원문 남기기')" \
  && ok "AC11: 모델의 메모가 확인 못 한 것 · 열린 것을 적는다(걸음 2)" || no "AC11: 걸음 2 에 모델의 메모 규칙이 없다"
grep -qF '`## 모델의 메모` 에 「확인 못 함」 으로 적는다' <<<"$(fsec '## 걸음 3 — 먼저 읽기')" \
  && ok "AC11: 찾지 못한 사실은 모델의 메모에 「확인 못 함」 으로 적는다(걸음 3)" || no "AC11: 걸음 3 에 「확인 못 함」 규칙이 없다"

# --- 워크트리 (블록 스코프) — 접두와 로컬 커밋 수는 test_context_worktree_entry.sh 가 스크립트를 돌려 잰다 ------------------
wt_block="$(awk '/^## 워크트리 — 진입 직후/{f=1;print;next} /^## /{f=0} f' "$SK")"
[[ -n "$wt_block" ]] && ok "AC12(양성 대조): 워크트리 절을 떴다" || no "AC12: 워크트리 절 부재"
grep -qF 'feature/' <<<"$wt_block" && no "AC12: 워크트리 절에 브랜치 접두 글자(feature/)가 남았다" || ok "AC12: 워크트리 절에 브랜치 접두 글자가 없다"
{ grep -qF '무엇을 맡길지' <<<"$ENTRY" && grep -qF '워크트리 절' <<<"$ENTRY"; } && ok "AC12: 빈 요청이면 워크트리 절로 가기 전에 진입 단계가 주제를 묻는다" || no "AC12: 진입 단계에 빈 요청의 주제 질문이 없다"
# 끝 질문과 handoff 직전 커밋 — `## 걸음 5 — 끝` 절(코드 펜스 안의 `## ` 는 경계로 보지 않는다)
gate_block="$(awk '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,"## 걸음 5 — 끝")==1)f=1} f' "$SK")"
gate_flat="$(tr '\n' ' ' <<<"$gate_block" | tr -s ' ')"
# 커밋하는 것(메시지 · 기록 하나만)은 test_intent_sync_blocks.sh 가 스크립트를 돌려 잰다. 여기는 글이 그 스크립트를 부르는지와 커밋하지 않는 갈래를 본다.
grep -qF 'bash "${CLAUDE_PLUGIN_ROOT}/scripts/intent_record_commit.sh" ' <<<"$gate_block" && ok "AC12: 넘기기 앞에서 커밋 스크립트를 부른다" || no "AC12: 커밋 스크립트를 부르는 줄이 없다"
for opt in '- 「수정 필요」' '- 「멈춤」'; do
  grep -F -- "$opt" <<<"$gate_block" | grep -qF '커밋하지 않는다' && ok "AC12: ${opt#- } 은 커밋 없음" || no "AC12: ${opt#- } 비커밋 규칙 부재"
done
assert_not_contains "$gate_flat" '워크트리 안이면 「이어서」' "AC6(#401): 커밋을 의도 맞추기 워크트리 안으로 한정하던 문장이 없다(양성 짝: 위 커밋 스크립트 단언)"
assert_not_contains "$gate_flat" '«미커밋 — 현재 디렉토리»' "AC6(#401): 워크트리 밖이면 커밋하지 않던 «미커밋 — 현재 디렉토리» 가 없다"
# 미커밋이면 컨텍스트 쌓기로만 넘어간다 — 「넘기기」 표의 「그 밖의 미커밋」 행의 두 칸
UNC="$(grep -F '| 그 밖의 `미커밋` |' <<<"$gate_block")"
[ "$(grep -c . <<<"$UNC")" -eq 1 ] && ok "AC6b(양성 대조): 미커밋 행을 떴다" || no "AC6b: 「그 밖의 미커밋」 행이 하나가 아니다"
assert_contains "$(cut -d'|' -f3 <<<"$UNC")" '같은 턴에 부른다' "AC6b: 미커밋이어도 컨텍스트 쌓기는 부른다"
assert_contains "$(cut -d'|' -f4 <<<"$UNC")" '시작하지 않는다' "AC6b: 미커밋이면 다른 단계는 시작하지 않는다"
assert_contains "$gate_flat" '커밋되지 않았으면 사유와 손으로 커밋할 파일(기록 하나)도 함께 보인다' "2차 B: 「/new 후」 도 미커밋이면 커밋 안내를 낸다"
assert_contains "$gate_flat" '「시작하지 않는다」 는 polite stop 이 아니다' "polite stop: 미커밋이라 멈추는 갈래는 polite stop 이 아니다"
grep -qE '\(③ · ④\)|①/② 에서만' <<<"$gate_flat" && no "AC12: 옛 ③/④ · ①/② 표기가 게이트 절에 남음" || ok "AC12: 옛 ③/④ · ①/② 표기 부재"
grep -qE '워크트리 절대경로|절대경로' <<<"$gate_flat" && ok "AC12: 게이트 텍스트에 워크트리 경로" || no "AC12: 게이트 경로 안내 부재"
{ cat "$SD/scripts/intent_record_commit.sh"; printf '%s\n' "$gate_block"; } | grep -qF 'SEED_DIR' && no "AC12: 커밋 스크립트나 끝 절이 사라진 세션 폴더(SEED_DIR)를 쓴다" || ok "AC12: 커밋 스크립트와 끝 절이 세션 폴더에 기대지 않는다"

finish

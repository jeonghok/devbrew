#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/references/compression.md
#
# `intent-sync` skill 의 `## 진입 단계` 가 자기 책임을 실제로 담고 있는가 — kill switch ·
# trivia escape 포인터(+ `<command>` 완전명) · `/intent-sync` 명령 파일의 부재.
#
# **포인터로 재는 이유**: trivia 5패턴을 이 파일에 그대로 쓰면 다른 진입 skill 과
# 20줄 이상 동일 구간이 생겨 `shared/tests/test_no_new_duplication.sh` 가 RED 를 낸다.
# 그래서 정본은 `references/trivia-escape.md` 이고 여기는 가리키기만 한다.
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
  echo "plugins/spec-distill/references/compression.md"
  exit 0
fi

[ -f "$CMD" ] || { no "skill 파일 부재: $CMD"; finish; exit $?; }
ok "skill 파일 실재"

ENTRY="$(awk '/^## 진입 단계/{f=1;next} f&&/^## /{exit} f' "$CMD")"
[ -n "$ENTRY" ] && ok "진입 단계(양성): \`## 진입 단계\` 절을 읽었다" \
  || no "진입 단계(양성): \`## 진입 단계\` 절이 없다 — 아래 단언이 공허하다"

assert_contains "$ENTRY" 'references/trivia-escape.md' "trivia escape 정본 포인터가 진입 단계에 있다"
assert_contains "$ENTRY" '`spec-distill:intent-sync`' "trivia 안내의 <command> = 완전명"

[ ! -e "$SD/commands/request""-framing.md" ] \
  && ok "\`/intent-sync\` 명령 파일이 없다 (skill 이 진입점)" \
  || no "\`commands/request""-framing.md\` 가 남아 있다 — 명령과 skill 이 같은 이름으로 겹친다"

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

# --- compression.md 의 확정 표시 규약 절 (블록 스코프) -------------------------------------
CMP="$ROOT/plugins/spec-distill/references/compression.md"
cmp_block="$(awk '/^## 확정 표시와 마지막 문단/{f=1;print;next} /^## /{f=0} f' "$CMP")"
{ [[ -n "$cmp_block" ]] && grep -qF '(사용자 확인)' <<<"$cmp_block" && grep -qF '다시 검증할 것 —' <<<"$cmp_block"; } \
  && ok "AC11: compression.md 규약 절" || no "AC11: compression.md 규약 절 부재"

# --- v0.57.0 AC12: 워크트리 (블록 스코프) -------------------------------------------------
wt_block="$(awk '/^## 워크트리 — 진입 직후/{f=1;print;next} /^## /{f=0} f' "$SK")"
wt_flat="$(tr '\n' ' ' <<<"$wt_block" | tr -s ' ')"
{ [[ -n "$wt_block" ]] && grep -qF '단독 `AskUserQuestion` 하나를 띄워 하나를 고르게 한다' <<<"$wt_block"; } && ok "AC12: 워크트리 절 + 단독 AskUserQuestion" || no "AC12: 워크트리 절/질문 부재"
grep -qE 'audit[^.]{0,20}첫 write[^.]{0,10}전|첫 write 전' <<<"$wt_flat" && ok "AC12: audit 첫 write 전에 묻는다" || no "AC12: 시점(첫 write 전) 부재"
grep -qF '<접두><kebab-topic>' <<<"$wt_block" && ok "AC12: <접두><kebab-topic> 이름" || no "AC12: 브랜치 이름 규약 부재"
grep -qF 'repo_defaults.py" get branch_prefix' <<<"${wt_block%%하나를 띄워 하나를 고르게 한다*}" && ok "AC12: 브랜치 접두는 질문 앞에 레포 설정에서 얻는다" || no "AC12: 질문 앞에 브랜치 접두를 얻는 줄이 없다"
grep -qF 'feature/' <<<"$wt_block" && no "AC12: 워크트리 절에 브랜치 접두 글자(feature/)가 남았다" || ok "AC12: 워크트리 절에 브랜치 접두 글자가 없다"
[[ "$(grep -cE '^[1-5]\. ' <<<"$wt_block")" -eq 5 ]] && ok "AC12: 5단계 절차" || no "AC12: 5단계가 아니다 ($(grep -cE '^[1-5]\. ' <<<"$wt_block"))"
# 수정 라운드 1: base-ref 풋건이 질문 «앞»에서 확인되고 질문 본문에 실리는가(질문 뒤에만
# 적으면 사용자가 이미 고른 뒤에야 안다 — 리뷰 지적). 리터럴은 실제 실행 줄에만 있는
# 것으로 좁힌다 — bare 'rev-list'/'확인 못함' 은 같은 구간의 설명 산문(주석·caveat 문단)에도
# 다시 등장해, 규칙 줄(실제 명령/대입)을 지워도 그 산문이 대신 만족시켜 GREEN 이 유지된다
# (AC11 에서 실측된 것과 같은 결함 — 삭제-방향 뮤테이션으로 직접 확인 후 좁혔다).
pre_q="${wt_block%%하나를 띄워 하나를 고르게 한다*}"
grep -qF 'git rev-list --count' <<<"$pre_q" && ok "AC12: 로컬 전용 커밋 확인이 질문 앞에 있다" || no "AC12: 로컬 전용 커밋 확인이 질문 앞에 없다"
# v1.0.1: 빈 요청에는 워크트리 이름을 댈 주제가 없다. 주제 질문이 워크트리 질문 «앞»에 있는지
# (위치 축 — 절 안 어딘가가 아니라 pre_q), 그 답이 audit 원문으로 가는지, 진입 단계가 순서를
# 다시 정하지 않고 이 절을 가리키는지.
grep -qF '무엇을 맡길지' <<<"$pre_q" && ok "AC12: 빈 요청의 주제 질문이 워크트리 질문 앞에 있다" || no "AC12: 빈 요청의 주제 질문이 워크트리 질문 앞에 없다"
grep -qF '건너뛰는 경우도 같다' <<<"$(tr '\n' ' ' <<<"$pre_q" | tr -s ' ')" && ok "AC12: 워크트리를 건너뛰어도 주제 질문이 먼저다" || no "AC12: 워크트리를 건너뛰는 경로에서 주제 질문 순서가 빠졌다"
grep -qF '첫 행동**이다(빈 요청일 때만' <<<"$wt_flat" && ok "AC12: «첫 행동» 문장이 빈 요청 예외를 스스로 밝힌다" || no "AC12: «첫 행동» 문장이 빈 요청 예외 없이 단정한다 — 절 안에서 모순"
grep -qE '1\. 원문[^.]{0,20}첫 항목' <<<"$wt_flat" && ok "AC12: 주제 질문의 답이 audit 원문 첫 항목으로 간다" || no "AC12: 주제 질문의 답이 audit 원문으로 가는 규칙 부재"
{ grep -qF '무엇을 맡길지' <<<"$ENTRY" && grep -qF '워크트리 — 진입 직후' <<<"$ENTRY"; } && ok "AC12: 진입 단계가 빈 요청 순서의 정본으로 워크트리 절을 가리킨다" || no "AC12: 진입 단계의 빈 요청 안내가 워크트리 절을 안 가리킨다"
askq_block="$(awk -v h='단독 `AskUserQuestion`' 'index($0,h)==1{f=1} f&&/^$/{exit} f' <<<"$wt_block")"
grep -qF 'LOCAL_ONLY_NOTE' <<<"$askq_block" && ok "AC12: 질문 본문에 로컬 전용 커밋 안내가 실린다" || no "AC12: 질문 본문에 로컬 전용 커밋 안내 부재"
grep -qF 'LOCAL_ONLY_NOTE="확인 못함' <<<"$wt_block" && ok "AC12: base 부재/확인 실패가 «확인 못함» 으로 드러난다" || no "AC12: 확인 불가 상태가 침묵(또는 0건 오독)으로 떨어진다"
# 위 셋은 「확인이 있는가·앞에 있는가·실패가 드러나는가」만 재고 **무엇을 기준으로 재는가**는
# 안 봤다. 그래서 tracking branch(`@{u}`) 를 재던 동안 셋 다 green 이었다 — 워크트리 base 는
# origin 의 기본 브랜치인데(EnterWorktree baseRef=fresh) 자기 remote 를 추적하는 브랜치는
# push 를 마쳤다는 이유로 «0» 을 보고하면서 실제로는 origin/main 과 발산해 있을 수 있다.
# 그때 워크트리는 조용히 커밋을 빠뜨린다. 기준 자체를 잰다.
rev_line="$(grep -F 'git rev-list --count' <<<"$pre_q")"
[[ -n "$rev_line" ]] \
  && ok "AC12(양성대조): rev-list 실행 줄을 찾았다 (아래 단언이 실재한다)" \
  || no "AC12(양성대조): rev-list 실행 줄이 없다 — 아래 단언이 공허하다"
grep -qF '"@{u}"' <<<"$rev_line" \
  && no "AC12: 발산을 tracking branch 기준으로 잰다 — 워크트리 base(origin 기본 브랜치)가 아니다" \
  || ok "AC12: 발산 기준이 tracking branch 가 아니다"
grep -qF '"$base"..HEAD' <<<"$rev_line" \
  && ok "AC12: 발산을 «워크트리가 실제로 쓰는 base» 기준으로 잰다" \
  || no "AC12: rev-list 가 도출한 base 를 안 쓴다 — 산문의 «origin 기준» 주장과 갈린다"
grep -qF 'repo_defaults.py" default-branch --root' <<<"$pre_q" \
  && ok "AC12: origin 의 기본 브랜치를 열거가 아니라 도출한다" \
  || no "AC12: origin 기본 브랜치 도출이 없다 — main 하드코딩은 다른 기본 브랜치 리포서 틀린다"
# R8 AC9 · AC11 — base 펜스를 실제 저장소에서 돈다. origin/HEAD 가 없으면 main/master 로 대체하지 않고 「확인 못함」,
# 로컬 브랜치 origin/main 이 있어도 base 는 origin/HEAD 의 전체 참조 이름에서 온다.
r8_run() { ( cd "$bsr/c" && CLAUDE_PLUGIN_ROOT="$SD" bash -c "$base_fence" ); }
base_fence="$(awk '/^```bash$/{c=1;b="";next} c&&/^```$/{c=0; if (index(b, "git rev-list --count")) {printf "%s", b; exit}; next} c{b=b $0 "\n"}' <<<"$pre_q")"
grep -qF 'LOCAL_ONLY_NOTE=' <<<"$base_fence" && ok "R8(양성대조): base 펜스를 뽑았다" || no "R8(양성대조): base 펜스가 비었다 — 아래 칸이 공허하다"
bsr="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$bsr" ] && [ -d "$bsr" ] || { echo "mktemp 실패"; exit 1; }
bsr="$(cd "$bsr" && pwd -P)"; [ -n "$bsr" ] && [ "$bsr" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
git init -q --bare -b main "$bsr/o.git"; git clone -q "$bsr/o.git" "$bsr/c" 2>/dev/null
git -C "$bsr/c" config user.email t@t.t; git -C "$bsr/c" config user.name t
git -C "$bsr/c" commit -q --allow-empty -m a; git -C "$bsr/c" push -q origin main 2>/dev/null
git -C "$bsr/c" commit -q --allow-empty -m b
git -C "$bsr/c" remote set-head origin -d >/dev/null 2>&1
assert_contains "$(r8_run 2>&1)" "확인 못함" "R8 AC9: origin/HEAD 가 없으면 origin/main 이 있어도 「확인 못함」(main/master 대체 없음)"
assert_contains "$(r8_run 2>/dev/null)" "git remote set-head origin --auto" "R8 AC9: 「확인 못함」 줄이 기본 브랜치를 정하는 명령을 알린다"
git -C "$bsr/c" remote set-head origin main >/dev/null 2>&1; git -C "$bsr/c" branch origin/main HEAD
assert_eq "$(r8_run 2>/dev/null)" "origin/main 에 없는 커밋 1개 — 워크트리 기본 base 엔 안 들어온다" \
  "R8 AC11: 로컬 브랜치 origin/main 이 있어도 base 는 origin/HEAD 의 전체 참조 이름에서 온다"
rm -rf "$bsr"
{ grep -qF '실측한 것' <<<"$wt_block" && grep -qF '실측 밖' <<<"$wt_block"; } && ok "AC12: 단정 범위 문장이 잰 것/안 잰 것을 가른다" || no "AC12: 단정 범위 문장이 자기모순(모두 단정 안 함으로 읽힘)"
grep -qF '워크트리 없음 —' <<<"$wt_block" && ok "AC12: 거절/부재 시 audit §5 문구" || no "AC12: 강등 문구 부재"
grep -qE '(거절|부재|스위치)[^.]{0,60}seed[^.]{0,20}막지 않' <<<"$wt_flat" && ok "AC12: 어느 경우도 seed 작성을 막지 않는다" || no "AC12: 비차단 선언 부재"
# 끝 질문과 handoff 직전 커밋 — `## 걸음 5 — 끝` 절(코드 펜스 안의 `## ` 는 경계로 보지 않는다)
gate_block="$(awk '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,"## 걸음 5 — 끝")==1)f=1} f' "$SK")"
gate_flat="$(tr '\n' ' ' <<<"$gate_block" | tr -s ' ')"
grep -qF 'docs(intent): ${topic} 의도 맞추기 기록' <<<"$gate_block" && ok "AC12: 커밋 메시지 리터럴 (C10 과 동일)" || no "AC12: 커밋 메시지 리터럴 부재/불일치"
grep -qE '「이어서」 나 「/new 후」 를 고른 직후 handoff 직전[^.]{0,40}커밋' <<<"$gate_flat" && ok "AC12: 「이어서」 에서 handoff 직전 커밋" || no "AC12: 커밋 시점 규칙 부재"
grep -qE '수정 필요 · 멈춤에서는 커밋하지 않' <<<"$gate_flat" && ok "AC12: 「수정 필요」 · 「멈춤」 은 커밋 없음" || no "AC12: 「수정 필요」 · 「멈춤」 비커밋 규칙 부재"
assert_not_contains "$gate_flat" '워크트리 안이면 「이어서」' "AC6(#401): 커밋을 의도 맞추기 워크트리 안으로 한정하던 문장이 없다(양성 짝: 위 「고른 직후 handoff 직전」 단언)"
assert_not_contains "$gate_flat" '«미커밋 — 현재 디렉토리»' "AC6(#401): 워크트리 밖이면 커밋하지 않던 «미커밋 — 현재 디렉토리» 가 없다"
NOSUG="$(awk 'index($0,"**제안이 없으면 — 이어 가는 게이트")==1{print;exit}' "$SK")"
SECOND="$(awk 'index($0,"**다른 다음 단계(둘째 질문).**")==1{print;exit}' "$SK")"
[ -n "$NOSUG" ] && [ -n "$SECOND" ] && ok "AC6b(양성 대조): 두 문단을 떴다" || no "AC6b: 「제안이 없으면」 · 「다른 다음 단계」 문단을 뜨지 못했다"
assert_not_contains "$NOSUG" '워크트리가 아니어서' "AC6b: 「제안이 없으면」 문단에 워크트리 밖 미커밋 갈래가 없다"
assert_contains "$NOSUG" 'handoff 직전 커밋 펜스가 «미커밋 — <사유>» 로 끝났으면(판정 멈춤 · `git add` 실패 · `git commit` 실패 모두) 멈추지 않는다' "AC6b · qg 3차: 컨텍스트 쌓기로 넘기는 예외가 판정 멈춤뿐 아니라 add · commit 실패에도 선다"
assert_not_contains "$NOSUG" '커밋 판정이 멈춰 커밋하지 못했어도' "AC6b · qg 3차: 판정 멈춤만 가리키던 옛 예외 문장이 없다(양성 짝: 위 단언)"
assert_contains "$NOSUG" '이 예외는 컨텍스트 쌓기에만 선다' "AC6b: 미커밋이어도 부르는 예외가 컨텍스트 쌓기에만 선다"
assert_contains "$NOSUG" '커밋되지 않은 기록은 컨텍스트 쌓기의 끝내기 커밋이 결과물과 같은 커밋에 넣고' "2차 H(기록 꼴): 미커밋 기록은 컨텍스트 쌓기의 끝내기 커밋이 결과물과 함께 넣는다"
assert_contains "$SECOND" '컨텍스트 쌓기가 아닌 단계를 부르는 것은 커밋했을 때(이미 커밋돼 있을 때 포함)와 «미커밋 — git 저장소가 아니다» 일 때뿐이다 — 그 밖의 결과는 모두 부르지 않고 사유 · 손으로 커밋할 파일 목록 · 다음 단계 줄 · 위치를 보이고, 브랜치에서 커밋한 뒤 다음 단계 줄을 입력하라고 알린 뒤 턴을 끝낸다(polite stop 이 아니다).' "AC6b · 2차 A: 다른 단계를 부르는 경우만 적고, 그 밖은 모두 멈춘다(문장 전체)"
assert_contains "$SECOND" '기타 칸 「/new 후」 도 같은 결과면 두 줄과 함께 사유 · 손으로 커밋할 파일 목록 · 위치를 보이고, 브랜치에서 커밋한 뒤 두 줄을 입력하라고 알린다.' "2차 B: 의도 맞추기 「/new 후」 도 미커밋이면 커밋 안내를 낸다"
assert_not_contains "$SECOND" '미커밋이면 컨텍스트 쌓기가 아닌 단계는 git 저장소가 아닐 때만 부른다' "2차 A: 옛 꼴 문장이 없다(양성 짝: 위 문장 전체 단언)"
# 최종 리뷰(재등급 Important) — AP2 가드가 미커밋 멈춤 갈래를 polite stop 으로 부르면 모델이 그래도 부를 수 있다
AP2I="$(awk 'index($0,"- **polite stop 금지 (AP2)**")==1{f=1;print;next} f&&/^- \*\*/{exit} f' "$SK" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$AP2I" '컨텍스트 쌓기를 부르지 않고 설명만 하고 끝내는 것입니다' "Final-AP2(양성 대조): 의도 맞추기 AP2 불릿을 떴다"
assert_contains "$AP2I" '미커밋이라 고른 다음 단계를 부르지 않고 턴을 끝내는 갈래는 polite stop 이 아니다' "Final-AP2: 의도 맞추기 AP2 가 미커밋 멈춤 갈래를 polite stop 에서 뺀다"
grep -qE '\(③ · ④\)|①/② 에서만' <<<"$gate_flat" && no "AC12: 옛 ③/④ · ①/② 표기가 게이트 절에 남음" || ok "AC12: 옛 ③/④ · ①/② 표기 부재"
grep -qE '워크트리 절대경로|절대경로' <<<"$gate_flat" && ok "AC12: 게이트 텍스트에 워크트리 경로" || no "AC12: 게이트 경로 안내 부재"
grep -qF 'git commit -q --only -m "docs(intent): ${topic} 의도 맞추기 기록" -- "$RECORD"' <<<"$gate_block" && ok "AC12: 커밋은 메시지 리터럴을 단 한 줄 명령(경로 지정)" || no "AC12: 커밋 명령 모양 부재"
# 경로 지정 커밋 — 이미 stage 된 다른 작업을 쓸어 담지 않는다. 펜스 두 줄을 실제 저장소에서 돈다.
cm_block="$(awk '/<!-- record-commit:begin -->/{f=1;next} /<!-- record-commit:end -->/{f=0} f&&/^```bash$/{c=1;next} c&&/^```$/{c=0;next} c' "$SK")"
grep -qF 'git add -- "$RECORD" ||' <<<"$cm_block" && ok "AC12: 커밋 펜스의 add 는 기록 한 경로만" || no "AC12: 커밋 펜스 add 모양"
cmr="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$cmr" ] && [ -d "$cmr" ] || { echo "mktemp 실패"; exit 1; }
cmr="$(cd "$cmr" && pwd -P)"; [ -n "$cmr" ] && [ "$cmr" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
# cm_repo <dir> [<기본 브랜치>] — 기본 브랜치(없으면 main)를 origin 으로 정한 레포 + 의도 폴더의 기록(커밋 전)
cm_repo() {
  local b="${2:-main}"
  git init -q --bare -b "$b" "$1.git"; git init -q -b "$b" "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin "$b"; git -C "$1" remote set-head origin --auto >/dev/null
  mkdir -p "$1/docs/superpowers/intent"
  printf 'r\n' > "$1/docs/superpowers/intent/2026-10-15-t-intent.md"
}
# cm_run <dir> <출력 파일> — 펜스를 돌려 rc 를 낸다
cm_run() {
  local rc=0
  ( cd "$1" && CLAUDE_PLUGIN_ROOT="$ROOT/plugins/spec-distill" RECORD="docs/superpowers/intent/2026-10-15-t-intent.md" \
      bash -c "$cm_block" ) >"$2" 2>&1 || rc=$?
  printf '%s' "$rc"
}
# B3 — 의도 맞추기 워크트리가 아닌 평범한 checkout 의 기능 브랜치: 커밋한다(기록 하나만, stage 된 다른 파일은 그대로)
cm_repo "$cmr/b3"; git -C "$cmr/b3" checkout -q -b fix/t
printf 'other\n' > "$cmr/b3/other.txt"; git -C "$cmr/b3" add -- other.txt
assert_eq "$(cm_run "$cmr/b3" "$cmr/b3.out")" "0" "AC12 · B3: 기능 브랜치의 평범한 checkout 에서 펜스가 끝까지 돈다(rc 0)"
assert_eq "$(git -C "$cmr/b3" show --name-only --format= HEAD | sort | tr '\n' ' ')" "docs/superpowers/intent/2026-10-15-t-intent.md " "AC12 · B3: 커밋에는 기록 하나만 든다"
assert_eq "$(git -C "$cmr/b3" log -1 --format=%s)" "docs(intent): t 의도 맞추기 기록" "AC12: 커밋 제목의 주제는 기록 이름에서 뗀다"
assert_contains "$(cat "$cmr/b3.out")" "record-commit: COMMITTED" "AC12: 커밋하면 마지막 줄이 COMMITTED 다"
assert_eq "$(git -C "$cmr/b3" diff --cached --name-only)" "other.txt" "AC12 · B3: 이미 stage 된 다른 파일은 stage 된 채로 남는다"
# B9 — 이미 커밋된 기록으로 다시 돌면 실패가 아니다(qg 8차): rc 0 · 새 커밋 없음 · 그 기록의 커밋을 댄다(이 블록의 성공 줄 계약)
b3_head="$(git -C "$cmr/b3" rev-parse HEAD)"
assert_eq "$(cm_run "$cmr/b3" "$cmr/b3.out")" "0" "B9: 이미 커밋돼 있으면 rc 0 이다"
assert_eq "$(tail -n 1 "$cmr/b3.out")" "record-commit: COMMITTED $(git -C "$cmr/b3" rev-parse --short "$b3_head")" "B9: 이미 커밋돼 있으면 그 기록의 커밋을 COMMITTED 줄로 댄다"
assert_not_contains "$(cat "$cmr/b3.out")" "미커밋" "B9: 그때 «미커밋» 을 내지 않는다(양성 짝: 위 단언)"
assert_eq "$(git -C "$cmr/b3" rev-parse HEAD)" "$b3_head" "B9: 새 커밋을 만들지 않는다"
# cm_refused <케이스> <dir> <stderr 에 들 글> — rc 1 · 사유 · HEAD 불변 · stage 없음
cm_refused() {
  local before; before="$(git -C "$2" rev-parse HEAD 2>/dev/null)"
  assert_eq "$(cm_run "$2" "$2.out")" "1" "$1: 커밋하지 않고 rc 1"
  assert_contains "$(cat "$2.out")" "$3" "$1: 사유 «$3»"
  [ -z "$before" ] || assert_eq "$(git -C "$2" rev-parse HEAD)" "$before" "$1: 커밋이 생기지 않는다"
  [ -z "$before" ] || assert_eq "$(git -C "$2" diff --cached --name-only)" "" "$1: 아무것도 stage 하지 않는다"
}
cm_repo "$cmr/b1"
cm_refused "B1 기본 브랜치" "$cmr/b1" "미커밋 — 기본 브랜치(main)에 있다"
git -C "$cmr/b1" add docs; git -C "$cmr/b1" commit -q -m manual
cm_refused "B9 짝 깨끗한 기본 브랜치" "$cmr/b1" "미커밋 — 기본 브랜치(main)에 있다"
cm_repo "$cmr/b2"; git -C "$cmr/b2" checkout -q --detach
cm_refused "B2 detached HEAD" "$cmr/b2" "미커밋 — 브랜치 위가 아니다(detached HEAD)"
cm_repo "$cmr/b4"; git -C "$cmr/b4" remote remove origin; git -C "$cmr/b4" checkout -q -b fix/t
cm_refused "B4 origin 없음" "$cmr/b4" "미커밋 — 기본 브랜치를 판정하지 못했다"
mkdir -p "$cmr/b5/docs/superpowers/intent"
cm_refused "B5 git 저장소 아님" "$cmr/b5" "미커밋 — git 저장소가 아니다"
# B6 — 커밋이 실패해도(pre-commit 훅 거절) «미커밋» 으로 끝난다(2차 C)
cm_repo "$cmr/b6"; git -C "$cmr/b6" checkout -q -b fix/t
printf '#!/bin/sh\nexit 1\n' > "$cmr/b6/.git/hooks/pre-commit"; chmod +x "$cmr/b6/.git/hooks/pre-commit"
b6_before="$(git -C "$cmr/b6" rev-parse HEAD)"
assert_eq "$(cm_run "$cmr/b6" "$cmr/b6.out")" "1" "B6: 커밋이 실패하면 rc 1"
assert_contains "$(cat "$cmr/b6.out")" "미커밋 — git commit 이 실패했다" "B6: 커밋이 실패하면 «미커밋 — git commit 이 실패했다» 를 낸다"
assert_eq "$(git -C "$cmr/b6" rev-parse HEAD)" "$b6_before" "B6: 커밋이 생기지 않는다"
# B8 — git add 가 실패해도(무시 목록에 든 기록) «미커밋» 으로 끝난다(2차 C — B6 의 짝: add 단계)
cm_repo "$cmr/b8"; git -C "$cmr/b8" checkout -q -b fix/t
printf '*-intent.md\n' > "$cmr/b8/.gitignore"
b8_before="$(git -C "$cmr/b8" rev-parse HEAD)"
assert_eq "$(cm_run "$cmr/b8" "$cmr/b8.out")" "1" "B8: git add 가 실패하면 rc 1"
assert_contains "$(cat "$cmr/b8.out")" "미커밋 — git add 가 실패했다" "B8: git add 가 실패하면 «미커밋 — git add 가 실패했다» 를 낸다"
assert_eq "$(git -C "$cmr/b8" rev-parse HEAD)" "$b8_before" "B8: 커밋이 생기지 않는다"
# B7 — 기본 브랜치가 main 이 아닌 레포(trunk): trunk 위면 거절하고, main 은 기능 브랜치라 커밋한다
cm_repo "$cmr/b7" trunk
cm_refused "B7 기본 브랜치 trunk" "$cmr/b7" "미커밋 — 기본 브랜치(trunk)에 있다"
git -C "$cmr/b7" checkout -q -b main
assert_eq "$(cm_run "$cmr/b7" "$cmr/b7.out")" "0" "B7: 기본 브랜치가 trunk 인 레포의 main 에서는 커밋한다(이름 main 을 박지 않는다)"
rm -rf "$cmr"
# 음의 짝(R8) — 기본 브랜치의 레포 설정이 다른 의도 폴더를 정하면 check-path 가 거부하고, 거부하면 그 뒤의 git 명령은 하나도 돌지 않는다.
cmn="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$cmn" ] && [ -d "$cmn" ] || { echo "mktemp 실패"; exit 1; }
cmn="$(cd "$cmn" && pwd -P)"; [ -n "$cmn" ] && [ "$cmn" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
git init -q --bare -b trunk "$cmn/remote.git"; git init -q -b trunk "$cmn/w"
git -C "$cmn/w" config user.email t@t.t; git -C "$cmn/w" config user.name t
printf -- '---\nintent_dir: notes/\n---\n' > "$cmn/w/.devbrew.md"
git -C "$cmn/w" add -- .devbrew.md; git -C "$cmn/w" commit -q -m init
git -C "$cmn/w" remote add origin "$cmn/remote.git"; git -C "$cmn/w" push -q origin trunk; git -C "$cmn/w" remote set-head origin --auto >/dev/null
mkdir -p "$cmn/w/docs/superpowers/intent"
printf 'r\n' > "$cmn/w/docs/superpowers/intent/2026-10-15-t-intent.md"
head_before="$(git -C "$cmn/w" rev-parse HEAD)"
cm_rc=0
( cd "$cmn/w" && CLAUDE_PLUGIN_ROOT="$ROOT/plugins/spec-distill" RECORD="docs/superpowers/intent/2026-10-15-t-intent.md" \
    bash -c "$cm_block" ) >"$cmn/out" 2>&1 || cm_rc=$?
assert_eq "$cm_rc" "1" "R8: 다른 의도 폴더면 커밋 펜스가 check-path 에서 멈춘다(rc 1)"
assert_contains "$(cat "$cmn/out")" "미커밋 — 위 사유를 고친 뒤 다시 돌린다" "R8: 멈출 때 미커밋 사유를 낸다"
assert_eq "$(git -C "$cmn/w" rev-parse HEAD)" "$head_before" "R8: 거부되면 커밋이 생기지 않는다"
assert_eq "$(git -C "$cmn/w" diff --cached --name-only)" "" "R8: 거부되면 아무것도 새로 stage 하지 않는다"
rm -rf "$cmn"
grep -qF 'SEED_DIR' <<<"$gate_block" && no "AC12: 커밋 펜스가 사라진 세션 폴더(SEED_DIR)를 쓴다" || ok "AC12: 커밋 펜스가 세션 폴더에 기대지 않는다"

finish

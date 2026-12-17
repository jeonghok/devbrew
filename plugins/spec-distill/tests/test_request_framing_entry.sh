#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/references/compression.md plugins/spec-distill/templates/interview-seed-template.md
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
# 형제 둘(`test_seed_gate_wiring.sh` · `test_seed_codex_axes.sh`)은
# 관측된 사후상태로 판정해 이 부류를 넘지만, 그것들은 실행할 대상이 있는 락이다. 진입 단계는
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
  echo "plugins/spec-distill/templates/interview-seed-template.md"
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

# --- v0.57.0 AC11: seed 산문 규약 (블록 스코프) -------------------------------------------
SK="$ROOT/plugins/spec-distill/skills/intent-sync/SKILL.md"
CMP="$ROOT/plugins/spec-distill/references/compression.md"
TPL="$ROOT/plugins/spec-distill/templates/interview-seed-template.md"
conv_block="$(awk '/^### 확정 표시와 «다시 검증할 것»/{f=1;print;next} /^##/{f=0} f' "$SK")"
conv_flat="$(tr '\n' ' ' <<<"$conv_block" | tr -s ' ')"
# 수정 라운드 1: bare 리터럴 '(사용자 확인)' 은 이 블록의 안전망 문단(마커 오용 설명)에도
# 다시 등장해, 규칙 문장(「확정 표시는 «(사용자 확인)» 하나」)을 지워도 안전망 문단이 대신
# 만족시켜 GREEN 이 유지된다(자체 삭제-방향 뮤테이션으로 실측 — 리뷰가 지적한 것과 같은
# 결함을 이번 라운드의 내 수정이 새로 만들었다). 규칙 문장 고유의 리터럴로 좁힌다.
grep -qF '확정 표시는 «(사용자 확인)» 하나' <<<"$conv_block" && ok "AC11: SKILL 규약 절 + «(사용자 확인)» 표시" || no "AC11: 규약 절/확정 표시 부재"
# 수정 라운드 1: 「다시 검증할 것 —」bare 리터럴은 같은 블록 안 예시 문장(「예: «다시 검증할 것
# — 종료 술어가…»」)에도 그대로 있어, 규칙 문장(「마지막 문단은 «다시 검증할 것 —»로 시작」)을
# 지워도 예시가 대신 만족시켜 GREEN 이 유지됐다(리뷰 지적, 삭제-방향 뮤테이션으로 실측). 규칙
# 문장에만 있는 「…—»로 시작」 인접 표현으로 좁힌다 — 예시는 »다음에 「.」가 오지 「로 시작」이
# 오지 않으므로 이 리터럴을 만족시키지 못한다.
grep -qF '다시 검증할 것 —»로 시작' <<<"$conv_block" && ok "AC11: 마지막 문단 «다시 검증할 것 —»로 시작 규칙" || no "AC11: 재검증 문단 규약 부재"
grep -qE '그 밖[^.]{0,30}미확인|나머지[^.]{0,30}미확인' <<<"$conv_flat" && ok "AC11: 무표시 = 미확인" || no "AC11: 무표시=미확인 문장 부재"
# Phase 1 이 이 문단을 어디에 쓰는가 — context-build references/seed-input.md 와 같은 자리여야
# 한다(두 문서가 갈라지면 Phase 0 은 없는 블록을 겨냥해 문단을 쓴다).
grep -qF 'Phase 1 은 이 문단을 R1 의 «지금 이해»·질문의 재료와 coverage-mapper 첫 dispatch 의 입력으로 씁니다' <<<"$conv_flat" \
  && ok "AC4: 재검증 문단의 소비 자리 = R1 «지금 이해»·질문 + coverage-mapper 첫 dispatch" \
  || no "AC4: 재검증 문단의 소비 자리가 seed-input.md 와 갈렸다"
grep -qF '필요하면 Phase 1 이 질문으로 검증합니다' <<<"$conv_flat" \
  && ok "AC4: 무표시 문장은 Phase 1 이 질문으로 검증한다" || no "AC4: 무표시 문장의 검증 방식 문장 부재"
# 수정 라운드 1: 「태그[^.]{0,30}(쓰지 않|없)」는 안전망 문장(「태그 없는 산문으로 떨어질 뿐」)도
# 만족시켜, 규칙 문장(「seed 는 태그를 쓰지 않습니다」)을 지워도 GREEN 이 유지됐다(리뷰 지적,
# 삭제-방향 뮤테이션으로 실측). 규칙 문장 고유의 리터럴로 좁힌다.
grep -qF 'seed 는 태그를 쓰지 않습니다' <<<"$conv_block" && ok "AC11: 태그 문법 없음 (check_seed 정합)" || no "AC11: 태그 금지 문장 부재"
cmp_block="$(awk '/^## 확정 표시와 마지막 문단/{f=1;print;next} /^## /{f=0} f' "$CMP")"
{ [[ -n "$cmp_block" ]] && grep -qF '(사용자 확인)' <<<"$cmp_block" && grep -qF '다시 검증할 것 —' <<<"$cmp_block"; } \
  && ok "AC11: compression.md 규약 절" || no "AC11: compression.md 규약 절 부재"
tpl_ex="$(awk '/^```markdown/{f=1;next} f&&/^```/{exit} f' "$TPL")"
grep -qF '(사용자 확인)' <<<"$tpl_ex" && ok "AC11: seed 템플릿 예시에 확정 표시" || no "AC11: 템플릿 예시 확정 표시 부재"
[[ "$(printf '%s\n' "$tpl_ex" | grep -v '^\s*$' | tail -1 | head -c 400)" == *"다시 검증할 것"* || "$(awk -v RS='' 'END{print}' <<<"$tpl_ex")" == "다시 검증할 것 —"* ]] \
  && ok "AC11: 템플릿 예시의 마지막 문단이 «다시 검증할 것 —»로 시작" || no "AC11: 템플릿 마지막 문단 규약 위반"
# check_seed.py 는 seed 본문에 슬롯 존재 검사를 더하지 않는다 — v0.57.0 에서는 파일 diff 0 으로 쟀으나 R2 가
# audit 쪽 존재 검사(덜어 낸 것 표)를 의도로 더했다. 지키던 성질은 `gate()` 안에서 seed 본문 변수(`body` · `text`)를
# 읽는 자리를 기존 다섯으로 못 박아 잰다(ast) — 본문을 읽는 새 검사가 어디에 붙든 이 집합이 달라진다.
# R2 보안 검토(Task S)가 부재 검사 셋(답-슬롯 헤딩 · 태그 · URL)을 `seed_body.parse_seed` 문법(산문 문단만 받는
# 허용 목록) 하나로 바꿨다 — 그것은 모양 · 부재 검사이지 슬롯 «존재» 검사가 아니다(무엇이 있어야 한다고 요구하지 않는다).
# 행동 쪽 락은 test_seed_one_sentence.sh.
CS="$ROOT/plugins/spec-distill/scripts/check_seed.py"
cs_body_reads() {
  python3 -I -X utf8 - "$1" <<'PYAST'
import ast, sys
tree = ast.parse(open(sys.argv[1], encoding="utf-8").read())
g = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "gate"][0]
for par in ast.walk(g):
    for ch in ast.iter_child_nodes(par):
        if isinstance(ch, ast.Name) and ch.id in ("body", "text") and isinstance(ch.ctx, ast.Load):
            print(ast.unparse(par))
    if isinstance(par, ast.Call) and "cut_table_problems" in ast.unparse(par.func):
        print("CUT:" + ast.unparse(par))
PYAST
}
cs_want='parse_seed(text)
CUT:cut_table_problems(atext)
visible_content(body)'
cs_want="$(printf '%s\n' "$cs_want" | LC_ALL=C sort)"  # 로케일 무관 — 양쪽 모두 C 정렬
assert_eq "$(cs_body_reads "$CS" | LC_ALL=C sort)" "$cs_want" "AC11: check_seed.py gate() 가 seed 본문을 읽는 자리는 둘(seed_body 문법 — 모양 · 부재 검사이지 슬롯 존재 검사가 아니다 · 파일 전체 비어 있음)뿐이고 새 검사는 audit 텍스트만 받는다"
# 양성 짝(이빨) — 본문을 읽는 새 검사를 얹은 사본은 집합이 달라진다
CSX="$(mktemp -d "${TMPDIR:-/tmp}/sd-csx.XXXXXX")" && [ -d "$CSX" ] && {
  awk '/^    return problems$/{print "    if not re.search(r\"x\", body):"; print "        problems.append(\"x\")"} {print}' "$CS" > "$CSX/check_seed.py"
  [ "$(cs_body_reads "$CSX/check_seed.py" | LC_ALL=C sort)" != "$cs_want" ] \
    && ok "AC11(변이): seed 본문을 읽는 새 검사를 얹으면 락이 RED 가 된다" \
    || no "AC11(변이): 본문 검사를 얹어도 락이 못 잡는다"
  rm -rf "$CSX"
}

# --- v0.57.0 AC12: 워크트리 (블록 스코프) -------------------------------------------------
wt_block="$(awk '/^## 워크트리 — 진입 직후/{f=1;print;next} /^## /{f=0} f' "$SK")"
wt_flat="$(tr '\n' ' ' <<<"$wt_block" | tr -s ' ')"
{ [[ -n "$wt_block" ]] && grep -qF 'AskUserQuestion(' <<<"$wt_block"; } && ok "AC12: 워크트리 절 + 단독 AskUserQuestion" || no "AC12: 워크트리 절/질문 부재"
grep -qE 'audit[^.]{0,20}첫 write[^.]{0,10}전|첫 write 전' <<<"$wt_flat" && ok "AC12: audit 첫 write 전에 묻는다" || no "AC12: 시점(첫 write 전) 부재"
grep -qF '<접두><kebab-topic>' <<<"$wt_block" && ok "AC12: <접두><kebab-topic> 이름" || no "AC12: 브랜치 이름 규약 부재"
grep -qF 'repo_defaults.py" get branch_prefix' <<<"${wt_block%%AskUserQuestion(*}" && ok "AC12: 브랜치 접두는 질문 앞에 레포 설정에서 얻는다" || no "AC12: 질문 앞에 브랜치 접두를 얻는 줄이 없다"
grep -qF 'feature/' <<<"$wt_block" && no "AC12: 워크트리 절에 브랜치 접두 글자(feature/)가 남았다" || ok "AC12: 워크트리 절에 브랜치 접두 글자가 없다"
[[ "$(grep -cE '^[1-5]\. ' <<<"$wt_block")" -eq 5 ]] && ok "AC12: 5단계 절차" || no "AC12: 5단계가 아니다 ($(grep -cE '^[1-5]\. ' <<<"$wt_block"))"
# 수정 라운드 1: base-ref 풋건이 질문 «앞»에서 확인되고 질문 본문에 실리는가(질문 뒤에만
# 적으면 사용자가 이미 고른 뒤에야 안다 — 리뷰 지적). 리터럴은 실제 실행 줄에만 있는
# 것으로 좁힌다 — bare 'rev-list'/'확인 못함' 은 같은 구간의 설명 산문(주석·caveat 문단)에도
# 다시 등장해, 규칙 줄(실제 명령/대입)을 지워도 그 산문이 대신 만족시켜 GREEN 이 유지된다
# (AC11 에서 실측된 것과 같은 결함 — 삭제-방향 뮤테이션으로 직접 확인 후 좁혔다).
pre_q="${wt_block%%AskUserQuestion(*}"
grep -qF 'git rev-list --count' <<<"$pre_q" && ok "AC12: 로컬 전용 커밋 확인이 질문 앞에 있다" || no "AC12: 로컬 전용 커밋 확인이 질문 앞에 없다"
# v1.0.1: 빈 요청에는 워크트리 이름을 댈 주제가 없다. 주제 질문이 워크트리 질문 «앞»에 있는지
# (위치 축 — 절 안 어딘가가 아니라 pre_q), 그 답이 audit 원문으로 가는지, 진입 단계가 순서를
# 다시 정하지 않고 이 절을 가리키는지.
grep -qF '무엇을 맡기려' <<<"$pre_q" && ok "AC12: 빈 요청의 주제 질문이 워크트리 질문 앞에 있다" || no "AC12: 빈 요청의 주제 질문이 워크트리 질문 앞에 없다"
grep -qF '건너뛰는 경우도 같다' <<<"$(tr '\n' ' ' <<<"$pre_q" | tr -s ' ')" && ok "AC12: 워크트리를 건너뛰어도 주제 질문이 먼저다" || no "AC12: 워크트리를 건너뛰는 경로에서 주제 질문 순서가 빠졌다"
grep -qF '첫 행동**이다(빈 요청일 때만' <<<"$wt_flat" && ok "AC12: «첫 행동» 문장이 빈 요청 예외를 스스로 밝힌다" || no "AC12: «첫 행동» 문장이 빈 요청 예외 없이 단정한다 — 절 안에서 모순"
grep -qE '1\. 원문[^.]{0,20}첫 항목' <<<"$wt_flat" && ok "AC12: 주제 질문의 답이 audit 원문 첫 항목으로 간다" || no "AC12: 주제 질문의 답이 audit 원문으로 가는 규칙 부재"
{ grep -qF '무엇을 맡기려' <<<"$ENTRY" && grep -qF '워크트리 — 진입 직후' <<<"$ENTRY"; } && ok "AC12: 진입 단계가 빈 요청 순서의 정본으로 워크트리 절을 가리킨다" || no "AC12: 진입 단계의 빈 요청 안내가 워크트리 절을 안 가리킨다"
askq_block="$(awk '/^```javascript$/{f=1;next} f&&/^```$/{exit} f' <<<"$wt_block")"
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
grep -qF 'refs/remotes/origin/HEAD' <<<"$pre_q" \
  && ok "AC12: origin 의 기본 브랜치를 열거가 아니라 도출한다" \
  || no "AC12: origin 기본 브랜치 도출이 없다 — main 하드코딩은 다른 기본 브랜치 리포서 틀린다"
# R8 AC9 · AC11 — base 펜스를 실제 저장소에서 돈다. origin/HEAD 가 없으면 main/master 로 대체하지 않고 「확인 못함」,
# 로컬 브랜치 origin/main 이 있어도 base 는 origin/HEAD 의 전체 참조 이름에서 온다.
base_fence="$(awk '/^```bash$/{c=1;b="";next} c&&/^```$/{c=0; if (index(b, "git rev-list --count")) {printf "%s", b; exit}; next} c{b=b $0 "\n"}' <<<"$pre_q")"
grep -qF 'LOCAL_ONLY_NOTE=' <<<"$base_fence" && ok "R8(양성대조): base 펜스를 뽑았다" || no "R8(양성대조): base 펜스가 비었다 — 아래 칸이 공허하다"
bsr="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$bsr" ] && [ -d "$bsr" ] || { echo "mktemp 실패"; exit 1; }
bsr="$(cd "$bsr" && pwd -P)"; [ -n "$bsr" ] && [ "$bsr" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
git init -q --bare -b main "$bsr/o.git"; git clone -q "$bsr/o.git" "$bsr/c" 2>/dev/null
git -C "$bsr/c" config user.email t@t.t; git -C "$bsr/c" config user.name t
git -C "$bsr/c" commit -q --allow-empty -m a; git -C "$bsr/c" push -q origin main 2>/dev/null
git -C "$bsr/c" commit -q --allow-empty -m b
git -C "$bsr/c" remote set-head origin -d >/dev/null 2>&1
assert_contains "$(cd "$bsr/c" && bash -c "$base_fence" 2>&1)" "확인 못함" "R8 AC9: origin/HEAD 가 없으면 origin/main 이 있어도 「확인 못함」(main/master 대체 없음)"
assert_contains "$(cd "$bsr/c" && bash -c "$base_fence" 2>&1)" "git remote set-head origin --auto" "R8 AC9: 「확인 못함」 줄이 기본 브랜치를 정하는 명령을 알린다"
git -C "$bsr/c" remote set-head origin main >/dev/null 2>&1; git -C "$bsr/c" branch origin/main HEAD
assert_eq "$(cd "$bsr/c" && bash -c "$base_fence" 2>/dev/null)" "origin/main 에 없는 커밋 1개 — 워크트리 기본 base 엔 안 들어온다" \
  "R8 AC11: 로컬 브랜치 origin/main 이 있어도 base 는 origin/HEAD 의 전체 참조 이름에서 온다"
rm -rf "$bsr"
{ grep -qF '실측한 것' <<<"$wt_block" && grep -qF '실측 밖' <<<"$wt_block"; } && ok "AC12: 단정 범위 문장이 잰 것/안 잰 것을 가른다" || no "AC12: 단정 범위 문장이 자기모순(모두 단정 안 함으로 읽힘)"
grep -qF '워크트리 없음 —' <<<"$wt_block" && ok "AC12: 거절/부재 시 audit §5 문구" || no "AC12: 강등 문구 부재"
grep -qE '(거절|부재|스위치)[^.]{0,60}seed[^.]{0,20}막지 않' <<<"$wt_flat" && ok "AC12: 어느 경우도 seed 작성을 막지 않는다" || no "AC12: 비차단 선언 부재"
gate_block="$(awk '/^## 확정 — proceed 게이트/{f=1;print;next} /^## /{f=0} f' "$SK")"
gate_flat="$(tr '\n' ' ' <<<"$gate_block" | tr -s ' ')"
grep -qF 'docs(intent): <topic> intent seed + audit' <<<"$gate_block" && ok "AC12: 커밋 메시지 리터럴 (C10 과 동일)" || no "AC12: 커밋 메시지 리터럴 부재/불일치"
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
assert_contains "$NOSUG" '컨텍스트 쌓기 커밋 펜스가 원자료를 찾으면 seed 를 함께 커밋한다' "2차 H: seed 를 함께 커밋한다는 문장은 원자료를 찾을 때의 조건이다"
assert_contains "$SECOND" '컨텍스트 쌓기가 아닌 단계를 부르는 것은 커밋했을 때(이미 커밋돼 있을 때 포함)와 «미커밋 — git 저장소가 아니다» 일 때뿐이다 — 그 밖의 결과는 모두 부르지 않고 사유 한 줄 · 손으로 커밋할 파일 목록 · 다음 단계 줄 · 위치를 보이고, 브랜치에서 커밋한 뒤 다음 단계 줄을 입력하라고 알린 뒤 턴을 끝낸다(polite stop 이 아니다).' "AC6b · 2차 A: 다른 단계를 부르는 경우만 적고, 그 밖은 모두 멈춘다(문장 전체)"
assert_contains "$SECOND" '기타 칸 「/new 후」 도 같은 결과면 두 줄과 함께 사유 한 줄 · 손으로 커밋할 파일 목록 · 위치를 보이고, 브랜치에서 커밋한 뒤 두 줄을 입력하라고 알린다.' "2차 B: 의도 맞추기 「/new 후」 도 미커밋이면 커밋 안내를 낸다"
assert_not_contains "$SECOND" '미커밋이면 컨텍스트 쌓기가 아닌 단계는 git 저장소가 아닐 때만 부른다' "2차 A: 옛 꼴 문장이 없다(양성 짝: 위 문장 전체 단언)"
# 최종 리뷰(재등급 Important) — AP2 가드가 미커밋 멈춤 갈래를 polite stop 으로 부르면 모델이 그래도 부를 수 있다
AP2I="$(awk 'index($0,"- **polite stop 금지 (AP2)**")==1{f=1;print;next} f&&/^- \*\*/{exit} f' "$SK" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$AP2I" '컨텍스트 쌓기를 부르지 않고 설명만 하고 끝내는 것입니다' "Final-AP2(양성 대조): 의도 맞추기 AP2 불릿을 떴다"
assert_contains "$AP2I" '미커밋이라 고른 다음 단계를 부르지 않고 턴을 끝내는 갈래는 polite stop 이 아니다' "Final-AP2: 의도 맞추기 AP2 가 미커밋 멈춤 갈래를 polite stop 에서 뺀다"
grep -qE '\(③ · ④\)|①/② 에서만' <<<"$gate_flat" && no "AC12: 옛 ③/④ · ①/② 표기가 게이트 절에 남음" || ok "AC12: 옛 ③/④ · ①/② 표기 부재"
grep -qE '워크트리 절대경로|절대경로' <<<"$gate_flat" && ok "AC12: 게이트 텍스트에 워크트리 경로" || no "AC12: 게이트 경로 안내 부재"
grep -qF "git commit -q --only -m 'docs(intent): <topic> intent seed + audit' -- \"\$AUDIT\" \"\$SEED\"" <<<"$gate_block" && ok "AC12: 커밋은 메시지 리터럴을 단 한 줄 명령(경로 지정)" || no "AC12: 커밋 명령 모양 부재"
# 경로 지정 커밋 — 이미 stage 된 다른 작업을 쓸어 담지 않는다. 펜스 두 줄을 실제 저장소에서 돈다.
cm_block="$(awk '/^\*\*handoff 직전 커밋/{f=1} f&&/^```bash$/{c=1;next} c&&/^```$/{exit} c' "$SK")"
grep -qF 'git add -- "$AUDIT" "$SEED" ||' <<<"$cm_block" && ok "AC12: 커밋 펜스의 add 는 두 경로만" || no "AC12: 커밋 펜스 add 모양"
cmr="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$cmr" ] && [ -d "$cmr" ] || { echo "mktemp 실패"; exit 1; }
cmr="$(cd "$cmr" && pwd -P)"; [ -n "$cmr" ] && [ "$cmr" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
# cm_repo <dir> [<기본 브랜치>] — 기본 브랜치(없으면 main)를 origin 으로 정한 레포 + 의도 폴더의 seed · audit(커밋 전)
cm_repo() {
  local b="${2:-main}"
  git init -q --bare -b "$b" "$1.git"; git init -q -b "$b" "$1"
  git -C "$1" config user.email t@t.t; git -C "$1" config user.name t
  git -C "$1" commit -q --allow-empty -m init
  git -C "$1" remote add origin "$1.git"; git -C "$1" push -q origin "$b"; git -C "$1" remote set-head origin --auto >/dev/null
  mkdir -p "$1/docs/superpowers/interview"
  printf 'a\n' > "$1/docs/superpowers/interview/2026-10-15-t-interview.audit.md"
  printf 's\n' > "$1/docs/superpowers/interview/2026-10-15-t-interview.md"
}
# cm_run <dir> <출력 파일> — 펜스를 돌려 rc 를 낸다
cm_run() {
  local rc=0
  ( cd "$1" && SD="$ROOT/plugins/spec-distill" AUDIT="docs/superpowers/interview/2026-10-15-t-interview.audit.md" SEED="docs/superpowers/interview/2026-10-15-t-interview.md" \
      bash -c "${cm_block//<topic>/t}" ) >"$2" 2>&1 || rc=$?
  printf '%s' "$rc"
}
# B3 — 의도 맞추기 워크트리가 아닌 평범한 checkout 의 기능 브랜치: 커밋한다(seed · audit 둘만, stage 된 다른 파일은 그대로)
cm_repo "$cmr/b3"; git -C "$cmr/b3" checkout -q -b fix/t
printf 'other\n' > "$cmr/b3/other.txt"; git -C "$cmr/b3" add -- other.txt
assert_eq "$(cm_run "$cmr/b3" "$cmr/b3.out")" "0" "AC12 · B3: 기능 브랜치의 평범한 checkout 에서 펜스가 끝까지 돈다(rc 0)"
assert_eq "$(git -C "$cmr/b3" show --name-only --format= HEAD | sort | tr '\n' ' ')" "docs/superpowers/interview/2026-10-15-t-interview.audit.md docs/superpowers/interview/2026-10-15-t-interview.md " "AC12 · B3: 커밋에는 seed · audit 둘만 든다"
assert_eq "$(git -C "$cmr/b3" diff --cached --name-only)" "other.txt" "AC12 · B3: 이미 stage 된 다른 파일은 stage 된 채로 남는다"
# B9 — 이미 커밋된 seed · audit 으로 다시 돌면 실패가 아니다(qg 8차): rc 0 · 새 커밋 없음 · 그 사실을 알린다
b3_head="$(git -C "$cmr/b3" rev-parse HEAD)"
assert_eq "$(cm_run "$cmr/b3" "$cmr/b3.out")" "0" "B9: 이미 커밋돼 있으면 rc 0 이다"
assert_contains "$(cat "$cmr/b3.out")" "[spec-distill] 이미 커밋돼 있다 — 새로 커밋할 변경이 없다" "B9: 이미 커밋돼 있다고 알린다"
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
mkdir -p "$cmr/b5/docs/superpowers/interview"
cm_refused "B5 git 저장소 아님" "$cmr/b5" "미커밋 — git 저장소가 아니다"
# B6 — 커밋이 실패해도(pre-commit 훅 거절) «미커밋» 으로 끝난다(2차 C)
cm_repo "$cmr/b6"; git -C "$cmr/b6" checkout -q -b fix/t
printf '#!/bin/sh\nexit 1\n' > "$cmr/b6/.git/hooks/pre-commit"; chmod +x "$cmr/b6/.git/hooks/pre-commit"
b6_before="$(git -C "$cmr/b6" rev-parse HEAD)"
assert_eq "$(cm_run "$cmr/b6" "$cmr/b6.out")" "1" "B6: 커밋이 실패하면 rc 1"
assert_contains "$(cat "$cmr/b6.out")" "미커밋 — 커밋이 실패했다" "B6: 커밋이 실패하면 «미커밋 — 커밋이 실패했다» 를 낸다"
assert_eq "$(git -C "$cmr/b6" rev-parse HEAD)" "$b6_before" "B6: 커밋이 생기지 않는다"
# B8 — git add 가 실패해도(무시 목록에 든 audit) «미커밋» 으로 끝난다(2차 C — B6 의 짝: add 단계)
cm_repo "$cmr/b8"; git -C "$cmr/b8" checkout -q -b fix/t
printf '*.audit.md\n' > "$cmr/b8/.gitignore"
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
# 음의 짝(R8) — 기본 브랜치의 레포 설정이 다른 인터뷰 폴더를 정하면 check-path 가 거부하고, 한 셸로 돌려도 git 두 줄은 돌지 않는다.
cmn="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$cmn" ] && [ -d "$cmn" ] || { echo "mktemp 실패"; exit 1; }
cmn="$(cd "$cmn" && pwd -P)"; [ -n "$cmn" ] && [ "$cmn" != "/" ] || { echo "mktemp 경로 해석 실패"; exit 1; }
git init -q --bare -b trunk "$cmn/remote.git"; git init -q -b trunk "$cmn/w"
git -C "$cmn/w" config user.email t@t.t; git -C "$cmn/w" config user.name t
printf -- '---\ninterview_dir: notes/\n---\n' > "$cmn/w/.devbrew.md"
git -C "$cmn/w" add -- .devbrew.md; git -C "$cmn/w" commit -q -m init
git -C "$cmn/w" remote add origin "$cmn/remote.git"; git -C "$cmn/w" push -q origin trunk; git -C "$cmn/w" remote set-head origin --auto >/dev/null
mkdir -p "$cmn/w/docs/superpowers/interview"
printf 'a\n' > "$cmn/w/docs/superpowers/interview/2026-10-15-t-interview.audit.md"
printf 's\n' > "$cmn/w/docs/superpowers/interview/2026-10-15-t-interview.md"
head_before="$(git -C "$cmn/w" rev-parse HEAD)"
cm_rc=0
( cd "$cmn/w" && SD="$ROOT/plugins/spec-distill" AUDIT="docs/superpowers/interview/2026-10-15-t-interview.audit.md" SEED="docs/superpowers/interview/2026-10-15-t-interview.md" \
    bash -c "${cm_block//<topic>/t}" ) >"$cmn/out" 2>&1 || cm_rc=$?
assert_eq "$cm_rc" "1" "R8: 다른 인터뷰 폴더면 커밋 펜스가 check-path 에서 멈춘다(rc 1)"
assert_contains "$(cat "$cmn/out")" "미커밋 — 위 사유를 고친 뒤 다시 돌린다" "R8: 멈출 때 미커밋 사유를 낸다"
assert_eq "$(git -C "$cmn/w" rev-parse HEAD)" "$head_before" "R8: 거부되면 커밋이 생기지 않는다"
assert_eq "$(git -C "$cmn/w" diff --cached --name-only)" "" "R8: 거부되면 아무것도 새로 stage 하지 않는다"
rm -rf "$cmn"
grep -qF 'SEED_DIR' <<<"$gate_block" && no "AC12: 커밋 펜스가 사라진 세션 폴더(SEED_DIR)를 쓴다" || ok "AC12: 커밋 펜스가 세션 폴더에 기대지 않는다"

finish

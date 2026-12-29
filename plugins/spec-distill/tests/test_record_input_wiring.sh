#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/context-build/references/record-input.md plugins/spec-distill/skills/context-build/references/research.md plugins/spec-distill/skills/context-build/references/finishing-close.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/skills/context-build/references/state-file.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/agents/coverage-mapper.md plugins/spec-distill/references/docreview-profiles/brief.md plugins/spec-distill/references/docreview-profiles/design-doc.md plugins/spec-distill/references/team-files.md plugins/spec-distill/scripts/record_source.py plugins/spec-distill/scripts/interview_state.py
# 의도 맞추기 다시 짜기 AC9 · AC10 · AC11 — 컨텍스트 쌓기가 의도 맞추기 기록(`type: intent-record`)을 읽는 규칙과 그 배선.
# 읽는 규칙의 정본(record-input.md)이 있고, 진입 · 상태 파일 · 끝맺음 · 첫 조사 · 리뷰 프로필 둘 · 팀 파일 글이 기록 갈래를 싣는다.
# 글이 인용하는 판결 줄 · 칸 이름 · 읽는 법 줄의 라벨은 스크립트를 돌리거나 모듈에서 읽어 견준다(글자를 다시 치지 않는다).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_record_input_wiring.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' plugins/spec-distill/skills/context-build/references/record-input.md \
    plugins/spec-distill/skills/context-build/SKILL.md \
    plugins/spec-distill/skills/context-build/references/state-file.md \
    plugins/spec-distill/skills/context-build/references/finishing.md \
    plugins/spec-distill/skills/context-build/references/finishing-close.md \
    plugins/spec-distill/skills/context-build/references/research.md \
    plugins/spec-distill/agents/coverage-mapper.md \
    plugins/spec-distill/references/docreview-profiles/brief.md \
    plugins/spec-distill/references/docreview-profiles/design-doc.md \
    plugins/spec-distill/references/team-files.md \
    plugins/spec-distill/scripts/record_source.py \
    plugins/spec-distill/scripts/interview_state.py
  exit 0
fi
. "$ROOT_REPO/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
T="$(mktemp -d "${TMPDIR:-/tmp}/rec-wiring.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패"; exit 1; }
T="$(cd "$T" && pwd -P)"; trap 'rm -rf "$T"' EXIT

has() { grep -qF -- "$2" "$1" && ok "$3" || no "$3"; }   # has <파일> <낱말> <이름>
sec() { awk -v h="$2" 'index($0,h)==1{f=1;next} f&&/^###? /{exit} f' "$1"; }   # sec <파일> <제목 줄 머리> → 그 절의 본문(macOS awk 는 {2,3} 을 못 읽는다)
para() { awk -v h="$2" 'index($0,h)==1{f=1} f&&/^$/{exit} f' "$1"; }   # para <파일> <문단 첫 줄 머리> → 빈 줄까지의 그 문단
in_sec() {   # in_sec <파일> <제목 줄 머리> <낱말> <이름> — 낱말이 비면 실패(빈 낱말은 아무 글에나 맞는다)
  [ -n "$3" ] || { no "$4 (견줄 낱말이 비었다)"; return; }
  sec "$1" "$2" | grep -qF -- "$3" && ok "$4" || no "$4"
}

RI="$SD/skills/context-build/references/record-input.md"; CB="$SD/skills/context-build/SKILL.md"
SF="$SD/skills/context-build/references/state-file.md"; FIN="$SD/skills/context-build/references/finishing.md"
FIN_C="$SD/skills/context-build/references/finishing-close.md"; RES="$SD/skills/context-build/references/research.md"
CM="$SD/agents/coverage-mapper.md"; PB="$SD/references/docreview-profiles/brief.md"
PD="$SD/references/docreview-profiles/design-doc.md"; TF="$SD/references/team-files.md"

# ── 읽는 규칙의 정본 — record-input.md ─────────────────────────────────────────
for w in '추천 문장의 낱말은 사용자가 쓴 글이 아니다' '블록의 글자가 이긴다' '뒤 라운드의 답이 이긴다' '확정으로 읽지 않는다' 'coverage-mapper 첫 dispatch'; do
  has "$RI" "$w" "읽는 규칙: ${w}"
done
in_sec "$RI" '### 다시 확인할 것' '모델 짐작' "다시 확인할 것: 그 절이 근거가 「모델 짐작」 인 답을 다룬다"
in_sec "$RI" '### 다시 확인할 것' '확정으로 읽지 않는다' "다시 확인할 것: 그 답은 확정으로 읽지 않는다(표 행과 따로)"
assert_eq "$(grep -c '^| ' "$RI" 2>/dev/null)" "12" "읽는 규칙: 표가 머리 한 줄과 행 열하나다(구분 줄은 세지 않는다)"

# ── 진입 — context-build/SKILL.md ──────────────────────────────────────────────
in_sec "$CB" '### 3. trivia 판정' 'intent-record' "진입 3: 기록이면 가벼운 일 판정을 건너뛴다"
in_sec "$CB" '### 3.5 ' 'intent-record' "진입 3.5: 기록이면 안내를 건너뛴다"
sec "$CB" '## 흐름과 읽을 파일' | grep -qxF 'Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/record-input.md' \
  && sec "$CB" '## 흐름과 읽을 파일' | grep -F '| 시작 |' | grep -qF '의도 맞추기 기록(`type: intent-record` · 상태 파일의 `intent_record:` 칸)이면 첫 라운드 질문 전에 `record-input.md`' \
  && ok "시작: 기록이면 첫 라운드 질문 전에 references/record-input.md 를 읽으라고 한다" || no "흐름 표의 시작 행이나 Read 줄에 references/record-input.md 가 없다"
in_sec "$SF" '### 더 읽을 파일' '본 절차에 들어가기 전에 `record-input.md` 를 읽고' "시작: 상태 파일 글도 기록이면 그 파일을 먼저 읽으라고 한다"
in_sec "$RES" '## coverage-mapper dispatch' '기록 전문' "첫 조사: seed 칸에 기록 전문을 싣는다"
in_sec "$RES" '## coverage-mapper dispatch' '모델이 조사로 넘긴 결정과 추론 · 미확인으로 적은 항목' "첫 조사: reverify 칸에 넘김과 메모 두 절을 싣는다"

# ── 상태 파일 — state-file.md ──────────────────────────────────────────────────
in_sec "$SF" '### 진입 판결' 'context-state: NEW-RECORD' "상태 파일: 진입 판결 표에 NEW-RECORD 행이 있다"
in_sec "$SF" '### 처음 만들 때' 'intent_record:' "상태 파일: 처음 만들 때 기록 칸(intent_record:)을 적는다"
sec "$SF" '### 처음 만들 때' | grep -F 'context-state: NEW-RECORD' | grep -F 'intent_record:' | grep -qF '`seed:` 는 `없음`' \
  && ok "상태 파일: NEW-RECORD 면 seed: 없음 · intent_record: 로 만든다" || no "상태 파일: NEW-RECORD 생성 줄에 seed: 없음 · intent_record: 가 없다"
sec "$SF" '### 처음 만들 때' | grep -F 'seed 경로와 `intent_record:` 칸을 함께 적지' | grep -qF '원문 완전성 검사가 첫 칸을 기록과 대조하지 않는다' \
  && ok "상태 파일: seed 경로와 기록 칸을 함께 적지 않는 근거가 있다" || no "상태 파일: seed 경로와 기록 칸을 함께 적지 않는 근거가 없다"
in_sec "$SF" '### 이어 갈 때' 'intent_record:' "상태 파일: 기록으로 부른 ASK 의 새로 시작도 기록 칸을 적는다"
sec "$SF" '### 원자료 — 판결 뒤' | grep -F 'NEW-RECORD' | grep -qF '아무것도 하지 않는다' \
  && ok "원자료: 기록으로 시작하면 아무것도 하지 않는다(첫 입력이 곧 원자료)" || no "원자료 표에 기록 행이 없다"

# ── 끝맺음 — finishing.md Step A 3 의 NO-FRAMING 갈래 ──────────────────────────
in_sec "$FIN" '### Step A — brief 작성' 'record_source.py" place' "끝맺음: 기록이면 record_source.py place 로 첫 칸을 싣는다"
in_sec "$FIN" '### Step A — brief 작성' 'record-source: UNLOADABLE' "끝맺음: 싣지 못한 기록의 갈래가 있다"
# 비밀값 확인 — 기록 갈래도 싣기 전에 첫 칸에 실릴 글(기록 전체)을 읽고, 가릴 때는 기록부터 가린다(보안 갈래 · 결정 기록 B11)
sec "$FIN" '### Step A — brief 작성' | grep -F '**비밀값 확인 — 싣기 전에, 갈래를 가르기 전에.**' \
  | grep -qF '`intent_record:` 칸이 있으면(기록으로 시작한 컨텍스트 쌓기) `record_source.py place` 를 돌리기 전에 그 의도 맞추기 기록 전체를 읽는다 — `place` 가 기록 전문(요약 · 질문 · 추천 · 넘김 · 메모 줄도)을 첫 칸에 싣기 때문이다. token · key · credential 로 보이는 값이 있으면 **싣지 않고 멈춘다**' \
  && ok "끝맺음: 비밀값 확인 문단이 기록 갈래에서도 place 앞에 기록 전체(첫 칸에 실릴 글)를 읽는다" || no "끝맺음: 비밀값 확인 문단에 기록 갈래가 없다"
sec "$FIN" '### Step A — brief 작성' | grep -F '「기록부터 가린다」 면' \
  | grep -qF '기록으로 시작한 일이면 의도 맞추기 기록 파일과 상태 파일의 `## 풀린 입력` 블록을 같은 표시로 가린 뒤 같은 것을 알린다. 그 뒤에 `place` 를 돌린다' \
  && ok "끝맺음: 기록부터 가리면 기록 파일과 상태 파일 블록을 같은 표시로 가린 뒤 싣는다" || no "끝맺음: 기록 갈래의 가리기 순서가 없다"
grep -F '**기록으로 시작한 컨텍스트 쌓기도 `S1` 을 손으로 옮겨 치지 않는다.**' "$FIN" | grep -qF 'audit §6 에는 `S1` 을 두지 않는다' \
  && ok "끝맺음: 기록 갈래도 audit §6 에 S1 을 두지 않는다(손으로 친 S1 은 앵커 글자 불일치로 막힌다)" || no "끝맺음: 기록 문단에 audit §6 의 S1 을 두지 않는다는 구절이 없다"

# ── 첫 조사 agent — coverage-mapper.md 입력 목록 ───────────────────────────────
in_sec "$CM" '## Input' '의도 맞추기 기록' "coverage-mapper: seed 칸에 의도 맞추기 기록이 실릴 때를 적는다"
in_sec "$CM" '## Input' '## 뒤 단계로 넘김' "coverage-mapper: reverify 칸에 넘김과 메모 절이 실릴 때를 적는다"

# ── 리뷰 프로필 둘 · 팀 파일 ──────────────────────────────────────────────────
para "$PB" '**첫 칸과 원자료 블록을 읽는 법** —' | grep -qF '받은 답 블록만 사용자의 말' \
  && ok "brief 프로필: 첫 칸 읽는 법 문단에 기록 갈래가 있다" || no "brief 프로필: 첫 칸 읽는 법 문단에 기록 갈래가 없다"
para "$PD" '**사용자 원문 절의 첫 칸을 읽는 법** —' | grep -qF '받은 답 블록만 사용자의 말' \
  && ok "설계문서 프로필: 첫 칸 읽는 법 문단에 기록 갈래가 있다" || no "설계문서 프로필: 첫 칸 읽는 법 문단에 기록 갈래가 없다"
in_sec "$TF" '## §3 원자료' '받은 답 블록만 사용자의 말' "팀 파일: 원자료 사본 절에 기록 읽는 법이 있다"
in_sec "$TF" '## §3 원자료' 'framing 을 덧붙이라는 알림이 나오지 않는다' "팀 파일: 기록으로 시작한 brief 에는 framing 알림이 없다"

# ── 스크립트와 글이 같은 글자를 쓴다 — 판결 줄 · 칸 이름 · 읽는 법 줄 ─────────
key="$(PYTHONPATH="$SD/scripts" python3 -c 'import record_source as r; print(r.STATE_KEY)')"
in_sec "$SF" '### 처음 만들 때' "${key:+${key}:}" "상태 파일 글의 칸 이름이 스크립트의 것과 같다(${key})"
label="$(PYTHONPATH="$SD/scripts" python3 -c 'import re, record_source as r; print(re.search(r"\*\*(.+?)\*\*", r.READ_NOTE).group(1))')"
for f in "$PB:**첫 칸과 원자료 블록을 읽는 법** —" "$PD:**사용자 원문 절의 첫 칸을 읽는 법** —"; do
  if [ -n "$label" ] && para "${f%%:*}" "${f#*:}" | grep -qF "「${label}」"; then ok "프로필이 읽는 법 줄을 스크립트의 라벨로 가리킨다($(basename "${f%%:*}"))"
  else no "프로필이 읽는 법 줄을 스크립트의 라벨(${label})로 가리키지 않는다($(basename "${f%%:*}"))"; fi
done
in_sec "$TF" '## §3 원자료' "${label:+「${label}」}" "팀 파일이 읽는 법 줄을 스크립트의 라벨로 가리킨다"

repo="$T/repo"; mkdir -p "$repo" && git -C "$repo" init -q
rec="$repo/2026-12-09-t-intent.md"
printf -- '---\ntype: intent-record\n---\n## 원문\n~~~\n찾기를 고친다\n~~~\n' > "$rec"
ent="$(cd "$repo" && python3 "$SD/scripts/interview_state.py" entry --arg "$rec" --session t8-wiring 2>/dev/null | tail -n 1)"
tok="$(printf '%s\n' "$ent" | awk '$2=="NEW-RECORD"{print $1" "$2}')"
in_sec "$SF" '### 진입 판결' "$tok" "상태 파일의 NEW-RECORD 판결 글자가 진입 스크립트의 출력과 같다(${ent})"

brief_pair() {   # brief_pair <줄기> <상태 파일 머리 셋째 줄 — 없으면 빈 값>
  printf -- '---\ntype: context-brief\n---\n## 6. 사용자 원문\n- **S1** 🗣 최초 요청:\n## 7. Next Action\n' > "$repo/$1.md"
  printf -- '---\ntype: context-state\nseed: 없음\n%s---\n' "$2" > "$repo/$1.state.md"
}
brief_pair a-context "${key}: 2026-12-09-t-intent.md
"
brief_pair b-context ""
placed="$(cd "$repo" && python3 "$SD/scripts/record_source.py" place --interview "$repo/a-context.md" 2>/dev/null | tail -n 1 | awk '{print $1" "$2}')"
none="$(cd "$repo" && python3 "$SD/scripts/record_source.py" place --interview "$repo/b-context.md" 2>/dev/null | tail -n 1 | awk '{print $1" "$2}')"
err="$(cd "$repo" && python3 "$SD/scripts/record_source.py" place --interview "$repo/nope.md" 2>&1 >/dev/null | tail -n 1 | awk '{print $1}')"
unl="$(PYTHONPATH="$SD/scripts" python3 -c 'import record_source as r; print(" ".join(r.unloadable_line([(1, "x")]).split(" ")[:2]))')"
assert_eq "$placed" "record-source: PLACED" "준비: 기록 칸이 있는 상태 파일에서 place 가 싣는다"
assert_eq "$none" "record-source: NONE" "준비: 기록 칸이 없는 상태 파일에서 place 가 싣지 않는다"
for t in "$placed" "$none" "$unl"; do
  in_sec "$FIN" '### Step A — brief 작성' "$t" "끝맺음 글이 place 의 마지막 줄 「${t}」 을 스크립트의 글자로 다룬다"
done
# 거절 줄은 꼬리표 한 낱말이 아니라 그 갈래의 문장 전체(꼬리표 · 표준 오류 · 종료 코드 2)로 묶는다
assert_eq "$err" "[record_source]" "준비: place 의 거절 줄 꼬리표가 [record_source] 다"
in_sec "$FIN" '### Step A — brief 작성' "\`${err} <사유>\`(표준 오류, 종료 코드 2) — 판결 줄 없이 끝났다. 그 사유를 사용자에게 알리고 끝맺음을 멈춘다." \
  "끝맺음 글이 place 의 거절 줄(${err})을 표준 오류 · 종료 코드 2 · 멈춤의 갈래로 다룬다"
# 기록 갈래의 종료 코드는 글로 셋을 가른다 — 남의 펜스를 손질해 본뜨게 하지 않는다
in_sec "$FIN" '### Step A — brief 작성' '이 갈래의 종료 코드는 셋으로 가른다: 0 이면 아래 판결 줄을 따르고, 4 면 기록을 고쳐 다시 돌리고(아래 `UNLOADABLE`), 그 밖이면 판결 줄 없이 끝난 것이라 멈춘다' \
  "끝맺음: 기록 갈래의 종료 코드 0 · 4 · 그 밖을 글로 가른다"
# NONE 은 모델과 스크립트가 상태 파일 머리를 달리 읽은 것이다 — 「풀린 입력」 규칙으로 내려가지 않고 멈춘다
sec "$FIN" '### Step A — brief 작성' | grep -F "\`${none}\` —" | grep -qF '「풀린 입력」 규칙으로 내려가지 않는다 — 상태 파일의 머리를 보이고 끝맺음을 멈춘다' \
  && ok "끝맺음: 기록 갈래의 NONE 은 상태 파일 머리를 보이고 멈춘다" || no "끝맺음: 기록 갈래의 NONE 이 멈추지 않는다"
# ── 싣지 못할 줄 거르기 — 들어설 때 기록을 검사하고 걸린 줄을 고친다(설계 결정 기록 B12) ─────────────────
CKH='### 싣지 못할 줄 거르기'
ckname="${CKH#\#\#\# }"
grep -qxF "$CKH" "$RI" && ok "거르기: record-input.md 에 「${ckname}」 절이 있다" || no "거르기: record-input.md 에 「${ckname}」 절이 없다"
in_sec "$RI" "$CKH" '첫 라운드 질문을 내기 전에 기록을 검사한다 — 판결이 `NEW-RECORD` 일 때도, 같은 기록으로 이어 갈 때(`RESUME`' \
  "거르기: 첫 라운드 전에 검사한다 — 새로 시작할 때도 이어 갈 때도"
in_sec "$RI" "$CKH" '모델의 글(`## 요약` · 물은 것 · 추천 · 근거 · 단점(옛 기록은 내줌) 줄 · `## 뒤 단계로 넘김` · `## 모델의 메모`)이면 기록 파일의 그 줄을 뜻을 바꾸지 않고 고쳐 쓴다' \
  "거르기: 모델의 글이면 모델이 뜻을 바꾸지 않고 고쳐 쓴다"
in_sec "$RI" "$CKH" '고친 줄이 있었다는 것을 사용자에게 알린다' "거르기: 모델이 고친 줄이 있었다는 것을 알린다"
in_sec "$RI" "$CKH" '사용자의 글(`## 원문` 절 · `받은 답:` 블록)이면 모델이 고치지 않는다. 그 줄과 사유를 보이고 바꿔 적을 말을 사용자에게 글로 받는다' \
  "거르기: 사용자의 글이면 고치지 않고 바꿔 적을 말을 받는다"
# 옛 글자를 메모에 남기는 약속은 사용자 결정(2026-12-12)으로 뺐다 — 남기면 메모가 끝맺음의 비밀값 확인 전에 사용자의 옛 글자를 옮기는 자리가 된다는 qg 지적 때문이다
in_sec "$RI" "$CKH" '바꿔 적을 말을 사용자에게 글로 받는다 — 바꿔 적을 안을 함께 낼 수 있다. 받은 말로 기록의 그 줄을 바꾼다.' \
  "거르기: 받은 말로 그 줄만 바꾼다"
sec "$RI" "$CKH" | grep -qF '옛 글자' && no "거르기: 옛 글자를 어딘가에 남기라는 말이 남았다(양의 짝: 위 「그 줄만 바꾼다」)" \
  || ok "거르기: 옛 글자를 메모 등에 옮기라는 말이 없다(양의 짝: 위 「그 줄만 바꾼다」)"
# 판결 줄 없이 죽은 검사 · place(traceback 등)도 걸리는 줄 없음 · 실음으로 읽지 않는다
in_sec "$RI" "$CKH" '그 밖의 종료 코드(예외로 죽음 등 — 판결 줄도 `[record_source]` 줄도 없다) — 출력을 그대로 보이고 멈춘다.' "거르기: 그 밖의 종료 코드면 출력을 보이고 멈춘다"
in_sec "$FIN" '### Step A — brief 작성' '그 밖의 종료 코드(예외로 죽음 — traceback · 종료 코드 1 등)도 판결 줄 없이 끝난 것이다. 펜스 출력을 그대로 보이고 끝맺음을 멈춘다.' "끝맺음: 기록 갈래의 그 밖의 종료 코드도 멈춘다"
close_pre="$(awk '/<!-- context-commit:begin -->/{exit} 1' "$FIN_C")"
grep -qxF '기록으로 시작한 컨텍스트 쌓기의 의도 맞추기 기록(상태 파일의 `intent_record:` 값)도 같다.' <<<"$close_pre" \
  && grep -qxF -- '- 상태 파일의 `intent_record:` 값이 파일을 가리키지 않는다(없음 · 지움 · 폴더) — 조용히 빼지 않는다.' <<<"$close_pre" \
  && ok "끝맺음: 커밋 펜스 앞 글이 기록을 함께 커밋한다고 말하고, 기록 경로가 파일을 가리키지 않으면 커밋하지 않는 때로 든다" || no "끝맺음: 커밋 펜스 앞 글에 그 거절이 없다"
in_sec "$SF" '### 진입 판결' '「진입 인자의 머리를 읽지 못했다」 줄이 나오면 그 줄을 보이고, 인자가 기록 · seed 인지 확인하지 못했다는 것을 알린 뒤 판결대로 간다.' "상태 파일: 진입 인자 머리를 읽지 못한 줄을 받는 글이 있다"
# 상태 파일의 「풀린 입력」 블록을 고치지 않는다는 규칙이 거르기의 맞춤을 예외로 둔다(두 글이 어긋나지 않는다)
grep -F '치환 뒤에는 이 블록을 고치지 않는다' "$SF" | grep -qF '기록으로 시작한 일에서 「싣지 못할 줄 거르기」 로 고친 기록에 이 블록을 맞추는 것' \
  && ok "상태 파일: 「풀린 입력」 블록 불변 규칙이 거르기의 맞춤을 예외로 둔다" || no "상태 파일: 「풀린 입력」 블록 불변 규칙이 거르기와 어긋난다"
in_sec "$RI" "$CKH" '상태 파일을 이미 만들었으면 그 `## 풀린 입력` 블록도 고친 기록 전문으로 맞춘다.' "거르기: 상태 파일의 풀린 입력 블록도 고친 기록으로 맞춘다"
# 모델의 글을 고치는 안내는 실제 문법과 맞다 — 줄 어디에 있어도 앵커로 읽히는 꼴 · 줄 나눔 글자
in_sec "$RI" "$CKH" '스크립트가 낸 사유의 꼴이 고친 줄 어디에도 남지 않게' "거르기: 모델이 고친 줄에 사유의 꼴이 줄 어디에도 남지 않게 한다"
in_sec "$RI" "$CKH" '줄 어디에든 `**S2**` · `__S2__` 꼴이 있는 줄' "거르기: 줄 가운데의 앵커 꼴도 걸린다고 말한다"
in_sec "$RI" "$CKH" '줄을 나누는 다른 글자(홀로 선 CR · U+2028 등)가 든 줄' "거르기: 줄 나눔 글자가 든 줄도 걸린다고 말한다"
sec "$RI" "$CKH" | grep -qF '목록 머리가 S 와 숫자로 시작하지 않게' && no "거르기: 고치는 안내가 목록 머리만 말한다(양의 짝: 위 「줄 어디에도」)" \
  || ok "거르기: 고치는 안내가 목록 머리만 말하지 않는다(양의 짝: 위 「줄 어디에도」)"
in_sec "$RI" "$CKH" '고친 뒤 검사를 다시 돌린다. 걸리는 줄이 없을 때 첫 라운드로 간다.' "거르기: 고친 뒤 다시 검사하고 걸리는 줄이 없을 때 간다"
in_sec "$RI" "$CKH" '검사하지 못한 기록을 걸리는 줄이 없는 것으로 읽지 않는다' "거르기: 판결 줄 없이 끝나면 걸리는 줄 없음으로 읽지 않는다"
in_sec "$SF" '### 더 읽을 파일' "「${ckname}」 절대로 기록을 검사한다" "시작: 첫 라운드 전에 「${ckname}」 절대로 기록을 검사하라고 가리킨다"
unl_line="$(sec "$FIN" '### Step A — brief 작성' | grep -F '`record-source: UNLOADABLE')"
printf '%s\n' "$unl_line" | grep -qF "\`record-input.md\` 의 「${ckname}」 절대로 그 줄을 고친 뒤" \
  && ok "끝맺음 UNLOADABLE: 「${ckname}」 절대로 고친다" || no "끝맺음 UNLOADABLE 갈래가 「${ckname}」 절을 가리키지 않는다"
printf '%s\n' "$unl_line" | grep -qF '아래 「비밀값 확인」 부터 다시 하고 `place` 를 다시 돌린다.' \
  && ok "끝맺음 UNLOADABLE: 고친 뒤 비밀값 확인부터 다시 하고 place 를 다시 돌린다" || no "끝맺음 UNLOADABLE: 다시 돌리는 순서가 없다"
printf '%s\n' "$unl_line" | grep -qF '끝맺음을 멈춘다' \
  && no "끝맺음 UNLOADABLE 갈래가 아직 멈춘다(양의 짝: 위 「다시 돌린다」)" || ok "끝맺음 UNLOADABLE 갈래가 멈추지 않는다(양의 짝: 위 「다시 돌린다」)"
# 글이 쓰는 명령 · 판결 줄이 스크립트의 것과 같다 — 글의 명령 낱말로 스크립트를 돌려 받은 판결 줄을 글과 견준다
ckcmd="$(sec "$RI" "$CKH" | grep -oF '`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/record_source.py" check --record "<기록 경로>"`')"
[ -n "$ckcmd" ] && ok "거르기: 글이 검사 명령을 댄다" || no "거르기: 글에 검사 명령이 없다"
cksub="$(printf '%s\n' "$ckcmd" | awk '{print $3, $4}')"
printf -- '---\ntype: intent-record\n---\n## 원문\n~~~\n찾기\n~~~\n' > "$repo/ok-intent.md"
printf -- '---\ntype: intent-record\n---\n## 원문\n- S3 버킷\n' > "$repo/bad-intent.md"
# shellcheck disable=SC2086 — 글의 낱말 둘(서브커맨드 · 인자 이름)을 나눠 넘긴다
ckok="$(cd "$repo" && python3 "$SD/scripts/record_source.py" ${cksub:-없음} ok-intent.md 2>&1 | tail -n 1)"
# shellcheck disable=SC2086
ckbad="$(cd "$repo" && python3 "$SD/scripts/record_source.py" ${cksub:-없음} bad-intent.md 2>&1 | tail -n 1 \
  | sed -e 's/UNLOADABLE [0-9][0-9]*줄/UNLOADABLE <n>줄/' -e 's/기록 [0-9][0-9]*째 줄([a-z_]*)/기록 <k>째 줄(<사유>)/')"
assert_eq "$ckok" "record-source: LOADABLE" "준비: 글의 검사 명령이 걸리지 않는 기록에 LOADABLE 을 낸다"
in_sec "$RI" "$CKH" "\`${ckok}\`(종료 코드 0)" "거르기 글이 검사의 판결 줄 「${ckok}」 을 스크립트의 글자로 다룬다"
assert_eq "$ckbad" "record-source: UNLOADABLE <n>줄 — 첫 줄 기록 <k>째 줄(<사유>)" "준비: 글의 검사 명령이 걸리는 기록에 UNLOADABLE 을 낸다"
in_sec "$RI" "$CKH" "\`${ckbad}\`(종료 코드 4)" "거르기 글이 검사의 판결 줄 「UNLOADABLE」 꼴을 스크립트의 글자로 다룬다"


finish

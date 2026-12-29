#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/README.md plugins/spec-distill/dependencies.md plugins/spec-distill/.claude-plugin/plugin.json
# 의도 맞추기 다시 짜기 AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 — 의도 맞추기 글의 행동 문장과 기록 파일의 꼴.
# 질문 라운드는 grilling 에 맡기고 규칙과 라운드 · 끝을 정하는 문장을 글 머리부터 표지까지에 둔다 · 기록 파일의 꼴은 받는 쪽이 글자로 읽는 데이터다 ·
# 걷어 낸 장치(seed 압축 · 리뷰 라운드 · 경고 원장)의 낱말은 새로 쓴 글에 없다 — 「있다」 단언이 그 짝이다.
# 화면에 보일 글의 꼴은 묻지 않는다(설계 결정 B8).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_intent_sync_wrap.sh
set -u
ROOT_REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT_REPO/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/README.md \
    plugins/spec-distill/dependencies.md plugins/spec-distill/.claude-plugin/plugin.json
  exit 0
fi
. "$ROOT_REPO/shared/tests/assert.sh"

S="$SD/skills/intent-sync/SKILL.md"
[ -f "$S" ] || { no "skill 파일이 없다: $S"; finish; exit $?; }
has() { grep -qF -- "$1" "$S" && ok "$2" || no "$2"; }
# 새로 쓴 글 — 워크트리 절만 뺀다. 그 절에 걷힘 낱말(「앞선다」)이 앞 판 그대로 남아 있다.
# 진입 단계 등 앞 판 글자를 그대로 둔 다른 절은 걷힘 낱말이 없어 범위에 둔다.
newtext() { awk '/^## 워크트리 — 진입 직후/{w=1;next} w&&/^## /{w=0} !w' "$S"; }
lacks() { newtext | grep -qF -- "$1" && no "$2" || ok "$2"; }
# 규칙 절 — `## 질문 라운드와 끝` 에서 다음 `## ` 제목이나 표지 앞까지
rules() { awk '/^## 질문 라운드와 끝/{f=1;print;next} f&&(/^## /||/<!-- rounds-rules:end -->/){exit} f' "$S"; }
# 절 범위 — `## ` 제목에서 다음 `## ` 제목까지. 코드 펜스 안의 `## `(기록 꼴 예시)는 절 경계로 보지 않는다.
sec() { awk -v h="$1" '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,h)==1)f=1} f' "$S"; }
in_sec() { sec "$1" | grep -qF -- "$2" && ok "$3" || no "$3"; }
# 글 머리부터 표지까지 — 요약 뒤 다시 붙는 앞 5,000 토큰 구간(설계 §2)
upto_mark() { awk '{print} /<!-- rounds-rules:end -->/{exit}' "$S"; }

[ "$(wc -l < "$S")" -le 500 ] && ok "본문이 500줄 이하다" || no "본문이 500줄을 넘는다: $(wc -l < "$S" | tr -d ' ')"
in_sec '## 걸음 1' '`mattpocock-skills:grilling`' "grilling 을 온전한 이름으로 확인한다(걸음 1)"
in_sec '## 걸음 4' '`mattpocock-skills:grilling`' "grilling 을 온전한 이름으로 부른다(걸음 4)"
in_sec '## 걸음 1' '/plugin install mattpocock-skills@claude-plugins-official' "없으면 설치 방법을 안내한다(걸음 1)"
awk '/^## 걸음 1/{a=NR} /^## 워크트리/{b=NR} END{exit !(a && b && a<b)}' "$S" && ok "grilling 확인이 워크트리 절보다 앞이다" || no "grilling 확인이 워크트리 절 뒤에 있다"
# 규칙 절 끝 표지 — 표지가 없으면 upto_mark() 가 파일 끝까지 읽어 아래 「표지 앞」 단언이 다른 절의 글로 채워진다
awk '/^## 질문 라운드와 끝/{a=NR} /<!-- rounds-rules:end -->/{b=NR} /^## 걸음 1/{c=NR} END{exit !(a && b && c && a<b && b<c)}' "$S" \
  && ok "규칙 절이 표지로 닫히고 걸음 1 보다 앞이다" || no "규칙 절의 끝 표지가 없거나 자리가 어긋난다"
for w in '뒤 단계로 넘김:' '이 규칙을 두는 까닭은 조사 없이 방향이 잡히는 것을 막으려는 것이다' '조사가 드는 길을 피하라는 뜻이 아니다' '추천의 근거가 아니다' '그 답의 단점' '모델 짐작' \
         '지금 답을 받아야 다음 결정이 열리는 것만'; do
  rules | grep -qF -- "$w" && ok "규칙 절: ${w}" || no "규칙 절에 없다: ${w}"
done
# 라운드마다 · 끝을 정하는 문장 — 규칙 절 밖이어도 표지 앞에 있다. 낱말만 물면 뜻을 뒤집은 문장도 통과하므로 그 문장 끝까지 문다.
for w in '— 질문 라운드에는 질문 창을 쓰지 않는다.' '답을 받을 때마다 그 라운드의 문답을 기록에 덧붙인다' \
         '물을 것이 떨어지면 더 없는지 글로 따로 묻지 않고 걸음 5 로 간다' '의도 맞추기는 끝 질문에서 끝난다.'; do
  upto_mark | grep -qF -- "$w" && ok "표지 앞: ${w}" || no "표지 앞에 없다: ${w}"
done
# 기록 파일의 꼴 — 받는 쪽이 글자로 읽는 데이터다
for w in 'type: intent-record' '받은 답:' '[추천 수락 · 직접 말함]' '[답 없음]' '글자 그대로' '<REDACTED'; do in_sec '## 걸음 2' "$w" "기록: ${w}(걸음 2)"; done
in_sec '## 걸음 2' '### 비밀값 가리기' "절 범위(양성 대조): 걸음 2 범위가 기록 꼴 예시 펜스 뒤까지 닿는다"
in_sec '## 걸음 2' '고치거나 줄이지 않는다' "기록: 사용자의 글자를 고치거나 줄이지 않는다(걸음 2)"
# 깨지면: 「경로 말고는 바꾸지 말라」 로 읽혀, 사용자의 말에 든 token · key 가 가려지지 않은 채 커밋된다.
# 그 줄 하나로 좁힌다 — 「비밀값 가리기」 는 아래 절 제목에도 있다. 같은 줄에 비밀값 말을 덧붙여 뒤집는 것도 잡으려고 수를 센다.
own="$(grep -F -- '**사용자의 글자가 사는 자리는 둘이다**' "$S")"
{ [ "$(grep -c . <<<"$own")" -eq 1 ] && grep -qF '바꾸는 것은 전체 경로와 아래 「비밀값 가리기」 의 값뿐이다 — ' <<<"$own" \
  && [ "$(grep -oF '비밀값' <<<"$own" | grep -c .)" -eq 1 ]; } \
  && ok "기록: 사용자의 글자에서 바꾸는 것은 전체 경로와 비밀값이다" || no "기록: 사용자의 글자 줄이 비밀값 예외를 들지 않는다"
in_sec '## 걸음 2' 'URL 은 싣지 않는다' "기록: 이름 조회의 URL 을 기록에 싣지 않는다(걸음 2)"
in_sec '## 걸음 5' '기록을 남기고 종료한다' "끝: 「멈춤」 은 기록을 남기고 끝난다(걸음 5)"
in_sec '## 걸음 5' '이 skill 의 채널은' "끝: 게이트 앞 글의 경고가 어디서 오는지 이름 댄다(걸음 5)"
has '/spec-distill:context-build @' "끝: 같은 턴에 컨텍스트 쌓기를 부른다"
# 걸음마다의 동작 문장 — 파일 전체가 아니라 그 걸음의 절 안에서 문다(같은 이름 · 낱말이 머리말 · 규칙 절 · 다른 걸음에도 있다)
in_sec '## 걸음 1' '을 알리고 멈춘다 — 워크트리와 브랜치를 만들기 전에 멈추려고 워크트리 절보다 먼저 본다.' "걸음 1: grilling 이 없으면 설치 명령을 알리고 멈춘다"
in_sec '## 걸음 2' '물결표 펜스는 받은 글 안의 가장 긴 물결표 줄보다 길게 쓴다' "기록: 물결표 펜스는 받은 글의 가장 긴 물결표 줄보다 길게(걸음 2)"
in_sec '## 걸음 2' '**답 줄에는 표시만 적는다**' "기록: 답 줄에는 표시만 적는다(걸음 2)"
in_sec '## 걸음 3' '읽어서 알 수 있는 사실은 사용자에게 묻지 않는다' "걸음 3: 읽어서 알 수 있는 사실은 묻지 않는다(규칙 4)"
in_sec '## 걸음 4' 'Skill 도구로 `mattpocock-skills:grilling` 을 부르고' "걸음 4: Skill 도구로 grilling 을 부른다"
in_sec '## 걸음 5' '기본 브랜치 · detached HEAD 가 아닌 브랜치 위면 커밋합니다' "끝: 기본 브랜치 · detached HEAD 가 아닌 브랜치 위면 기록을 커밋한다(걸음 5 — #467 의 기준)"
has '추천 수락은 사용자가 고른 모델 문장이다' "끝: 다른 단계에 읽는 법을 내용으로 싣는다"
assert_eq "$(grep -c '^```bash$' "$S")" "6" "셸 블록이 여섯이다"
# 걷어 낸 것 — 위의 「있다」 들이 짝이다. 범위가 새로 쓴 글을 실제로 덮는지 먼저 본다.
{ newtext | grep -q '^## 걸음 5' && newtext | grep -q '^## 진입 단계' && ! newtext | grep -qF 'LOCAL_ONLY_NOTE'; } \
  && ok "걷힘 범위(양성 대조): 새로 쓴 글을 읽고 워크트리 절만 뺐다" || no "걷힘 범위가 어긋난다 — 아래 단언이 공허하다"
for w in 'check_seed' 'seed_provenance' 'build_seed_inline_blob' 'seed_edit_' 'docreview' 'degrade' '풀이 확인' '덜어 낸 것' '앞선다'; do lacks "$w" "걷힘: ${w}"; done

# 의존 기록 · 설치 안내 — grilling 은 바깥 플러그인의 skill 이라 의존 표 밖에 둔다
DEP="$SD/dependencies.md"; RM="$SD/README.md"
awk '/^## 부르는 바깥 skill/{f=1;next} f&&/^## /{exit} f' "$DEP" | grep -qF 'mattpocock-skills:grilling' && ok "의존: 바깥 skill 절에 이름이 있다" || no "의존: 바깥 skill 절이 없다"
awk '/^\| 이름 \|/{f=1} f&&/^$/{exit} f' "$DEP" | grep -q '^| python |' && ok "의존(양성 짝): 의존 표를 읽었다(python 행)" || no "의존(양성 짝): 의존 표를 찾지 못했다 — 아래 부재 단언이 공허하다"
awk '/^\| 이름 \|/{f=1} f&&/^$/{exit} f' "$DEP" | grep -qF 'grilling' && no "의존: 의존 표에 들어갔다" || ok "의존: 의존 표에는 없다"
grep -qF '/plugin install mattpocock-skills@claude-plugins-official' "$RM" && ok "README: 설치 방법" || no "README 에 설치 방법이 없다"
grep -qF '스스로 발동할 수 있다' "$RM" && ok "README: 함께 깔리는 skill 한 줄" || no "README 에 함께 깔리는 skill 안내가 없다"
grep -qF '"name": "spec-distill"' "$SD/.claude-plugin/plugin.json" && ok "plugin.json(양성 짝): 파일을 읽었다" || no "plugin.json(양성 짝): 파일을 읽지 못했다 — 아래 부재 단언이 공허하다"
grep -qF '"dependencies"' "$SD/.claude-plugin/plugin.json" && no "plugin.json 에 의존 칸이 생겼다" || ok "plugin.json 의 의존 칸은 그대로다(없다)"

finish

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
# 새로 쓴 글 — 앞 판의 글자를 그대로 두는 워크트리 절을 뺀 나머지. 그 절에는 걷힘 낱말(「앞선다」)이 앞 판 그대로 남아 있다.
newtext() { awk '/^## 워크트리 — 진입 직후/{w=1;next} w&&/^## /{w=0} !w' "$S"; }
lacks() { newtext | grep -qF -- "$1" && no "$2" || ok "$2"; }
# 규칙 절 — `## 질문 라운드와 끝` 에서 다음 `## ` 제목이나 표지 앞까지
rules() { awk '/^## 질문 라운드와 끝/{f=1;print;next} f&&(/^## /||/<!-- rounds-rules:end -->/){exit} f' "$S"; }
# 글 머리부터 표지까지 — 요약 뒤 다시 붙는 앞 5,000 토큰 구간(설계 §2)
upto_mark() { awk '{print} /<!-- rounds-rules:end -->/{exit}' "$S"; }

[ "$(wc -l < "$S")" -le 500 ] && ok "본문이 500줄 이하다" || no "본문이 500줄을 넘는다: $(wc -l < "$S" | tr -d ' ')"
has 'mattpocock-skills:grilling' "grilling 을 온전한 이름으로 부른다"
has '/plugin install mattpocock-skills@claude-plugins-official' "없으면 설치 방법을 안내한다"
awk '/^## 걸음 1/{a=NR} /^## 워크트리/{b=NR} END{exit !(a && b && a<b)}' "$S" && ok "grilling 확인이 워크트리 절보다 앞이다" || no "grilling 확인이 워크트리 절 뒤에 있다"
# 규칙 절의 범위 — 표지가 없으면 rules() 가 파일 끝까지 읽어 아래 단언이 다른 절의 글로 채워진다
awk '/^## 질문 라운드와 끝/{a=NR} /<!-- rounds-rules:end -->/{b=NR} /^## 걸음 1/{c=NR} END{exit !(a && b && c && a<b && b<c)}' "$S" \
  && ok "규칙 절이 표지로 닫히고 걸음 1 보다 앞이다" || no "규칙 절의 끝 표지가 없거나 자리가 어긋난다"
for w in '뒤 단계로 넘김:' '조사가 드는 길을 피하라는 뜻이 아니다' '추천의 근거가 아니다' '내주는 것' '모델 짐작' \
         '지금 답을 받아야 다음 결정이 열리는 것만'; do
  rules | grep -qF -- "$w" && ok "규칙 절: ${w}" || no "규칙 절에 없다: ${w}"
done
# 라운드마다 · 끝을 정하는 문장 — 규칙 절 밖이어도 표지 앞에 있다
for w in '질문 창을 쓰지 않는다' '답을 받을 때마다' '끝 질문에서 끝난다'; do
  upto_mark | grep -qF -- "$w" && ok "표지 앞: ${w}" || no "표지 앞에 없다: ${w}"
done
# 기록 파일의 꼴 — 받는 쪽이 글자로 읽는 데이터다
for w in 'type: intent-record' '받은 답:' '[추천 수락 · 직접 말함]' '[답 없음]' '글자 그대로' '<REDACTED'; do has "$w" "기록: ${w}"; done
# 절 범위 — `## ` 제목에서 다음 `## ` 제목까지. 코드 펜스 안의 `## `(기록 꼴 예시)는 절 경계로 보지 않는다.
sec() { awk -v h="$1" '/^```/{c=!c} !c&&/^## /{if(f)exit; if(index($0,h)==1)f=1} f' "$S"; }
in_sec() { sec "$1" | grep -qF -- "$2" && ok "$3" || no "$3"; }
in_sec '## 걸음 2' '### 비밀값 가리기' "절 범위(양성 대조): 걸음 2 범위가 기록 꼴 예시 펜스 뒤까지 닿는다"
in_sec '## 걸음 2' '고치거나 줄이지 않는다' "기록: 사용자의 글자를 고치거나 줄이지 않는다(걸음 2)"
in_sec '## 걸음 2' 'URL 은 싣지 않는다' "기록: 이름 조회의 URL 을 기록에 싣지 않는다(걸음 2)"
in_sec '## 걸음 5' '기록을 남기고 종료한다' "끝: 「멈춤」 은 기록을 남기고 끝난다(걸음 5)"
in_sec '## 걸음 5' '이 skill 의 채널은' "끝: 게이트 앞 글의 경고가 어디서 오는지 이름 댄다(걸음 5)"
has '/spec-distill:context-build @' "끝: 같은 턴에 컨텍스트 쌓기를 부른다"
has '추천 수락은 사용자가 고른 모델 문장이다' "끝: 다른 단계에 읽는 법을 내용으로 싣는다"
assert_eq "$(grep -c '^```bash$' "$S")" "6" "셸 블록이 여섯이다"
# 걷어 낸 것 — 위의 「있다」 들이 짝이다. 범위가 새로 쓴 글을 실제로 덮는지 먼저 본다.
{ newtext | grep -q '^## 걸음 5' && newtext | grep -q '^## 진입 단계' && ! newtext | grep -qF 'LOCAL_ONLY_NOTE'; } \
  && ok "걷힘 범위(양성 대조): 새로 쓴 글을 읽고 워크트리 절만 뺐다" || no "걷힘 범위가 어긋난다 — 아래 단언이 공허하다"
for w in 'check_seed' 'seed_provenance' 'build_seed_inline_blob' 'seed_edit_' 'docreview' 'degrade' '풀이 확인' '덜어 낸 것' '앞선다'; do lacks "$w" "걷힘: ${w}"; done

# 의존 기록 · 설치 안내 — grilling 은 바깥 플러그인의 skill 이라 판을 재는 표 밖에 둔다
DEP="$SD/dependencies.md"; RM="$SD/README.md"
awk '/^## 부르는 바깥 skill/{f=1;next} f&&/^## /{exit} f' "$DEP" | grep -qF 'mattpocock-skills:grilling' && ok "의존: 바깥 skill 절에 이름이 있다" || no "의존: 바깥 skill 절이 없다"
awk '/^\| 이름 \|/{f=1} f&&/^$/{exit} f' "$DEP" | grep -qF 'grilling' && no "의존: 판을 재는 표에 들어갔다" || ok "의존: 판을 재는 표에는 없다"
grep -qF '/plugin install mattpocock-skills@claude-plugins-official' "$RM" && ok "README: 설치 방법" || no "README 에 설치 방법이 없다"
grep -qF '스스로 발동할 수 있다' "$RM" && ok "README: 함께 깔리는 skill 한 줄" || no "README 에 함께 깔리는 skill 안내가 없다"
grep -qF '"dependencies"' "$SD/.claude-plugin/plugin.json" && no "plugin.json 에 의존 칸이 생겼다" || ok "plugin.json 의 의존 칸은 그대로다(없다)"

finish

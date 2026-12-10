# a8 — quality-gates · project-init · shared 의 스크립트와 훅, tools — 조사 결과

- 읽은 파일: 목록 129개 가운데 심볼릭 링크 30개를 빼면 실파일 99개(약 27,200줄). 전부 열람은 아니다 — entry_preflight.py · docreview_ask.py 는 끝까지, docreview_state.py(2994줄) · synthesize_findings.py · post-tool-use.py · publish-comment.sh 는 해당 구간을, 나머지는 머리 주석 + Grep 둘레만 읽었다. / 다 읽지 못한 파일: 사실상 거의 전부(스크립트 구역 방식) — 줄 단위로 읽은 것은 entry_preflight.py · docreview_ask.py 와 docreview_state.py 일부 구간뿐, 나머지는 머리 주석 + 문구 Grep
- 종류별 건수(표 86행): 1: 8 · 2: 1 · 3: 10 · 4: 14 · 5: 7 · 6: 29 · 7: 17
- 판정별 건수: 걷음 25 · 줄임 29 · 남김-보안 2 · 남김-기계 10 · 남김-알림 15 · 모름 5
- 눈에 띈 것:
  1. (A) 「사람에게 쓰는 글」 블록은 `shared/entry/entry_preflight.py` 가 `references/plain-language.md`(= `shared/style/plain-language.md` 11줄, 심볼릭 링크 3곳)를 **파일 통째로** 출력 맨 앞에 찍는 방식이다. 블록의 표지(마커)는 없다 — 블록 읽어 내는 코드 · 사본 맞추는 코드도 없다(사본은 심볼릭 링크). 같은 스크립트가 하는 다른 일은 둘이다: ① 감시줄 `[devbrew-entry] ok|error …`(스킬이 판독 행으로 읽고 `check_invocation_surface.py` 축 C 가 그 행을 잠금) ② 켜진 끄기 변수 알림 `[devbrew-switch] …`(`switches.md` 표를 읽음). 두 일은 지침 출력(`_guide_text`·`read_guide`·`guide_*`·`GUIDE_PREFIX`·`MAX_GUIDE_BYTES`, main 의 `guide + …` 한 줄)과 코드가 따로라서 **블록만 떼어 낼 수 있다** — 지울 것은 위 지침 함수들과 main 의 `guide` 항 뿐이고 감시줄 · 끄기 알림은 그대로 남는다. 호출 줄(`!`python3 …entry_preflight.py <plugin> <skill>``)은 감시줄 때문에 남는다. 위 변경은 `shared/tests/test_plain_language_block.sh` · `test_window_phrases.sh` · `test_switch_tables.sh` 가 문구를 잠그고 있어 같이 손봐야 한다(이 구역 밖).
  2. 가장 큰 덩어리는 `shared/docreview/scripts/docreview_state.py` 의 사람말 렌더(게이트 글 전체 · 사람말 표 6개 · 첫 줄 · 상태 줄 · 선택지 라벨)와 `docreview_ask.py`(질문 재료: 길이 표시 · 고정 설명 · 선택지 이름). 이 글자들은 하위 skill(spec-review · reviewing-brief · intent-sync 의 SKILL.md)이 라벨 글자로 갈래를 읽기도 한다 — 「적용 / 적용하지 않음」 · 「추가 라운드 1회 열기」 · 「열기 / 열지 않음」 · 「열린 지적 N개를 두고 진행」 은 **글자가 곧 기계 값**(남김-기계, 읽는 곳은 이 구역 밖 SKILL.md 줄 번호를 적음). 반대로 「고친다(채택)」 류 라벨은 기계 값이 `adopt/reject/hold`(id)라 글자는 정해진 것이 아닌데 사후 결정에선 「원복」 뜻이 동작 설명과 묶여 있어 「모름」.
  3. 「(권장)」 꼬리를 붙이거나 떼는 코드는 이 구역 스크립트에 **없다**(추천 표시는 SKILL 문서와 `tools/plain-language/measure_questions.py` 의 측정용 `RECOMMEND_MARKS` 뿐). 질문 문장을 문자열로 든 곳은 `docreview_ask.py`(`EXTRA_SUMMARY`) 하나.
  4. 종류 7(글의 꼴을 재는 장치)은 두 부류다. 화면용 자르기·길이 표시(`length_mark` 110자 · `clip` 60자 · `_ask_summary` 80자 · `summary_width` 설정 · `ASK_WIDTH` 환경 변수)와 칸 채움 검사(`plain` 칸이 공백뿐이면 칸째 뺌 — 합성기 둘 + codex 변환기). 이 둘은 걷어도 동작이 그대로다. 반대로 `publish-comment.sh` 의 65536자 · 이미지/HTML 거부와 `docreview_state.py` 의 `_blank_text` · `decision_line_problem` 은 게시 안전/위조 방지 가드라 말투와 무관 — 남김.
  5. project-init 훅(`post-tool-use.py`)의 `additionalContext` 는 「브랜치를 이렇게 바꾸라」 는 실행 명령(`git branch -m …` + 허용 접두어) 한 가지뿐이고 모델의 말하기를 정하는 글은 **없다**. 사람 채널 `systemMessage` 는 규칙 위반 사실 알림.
  6. `tools/plain-language/`(리포 전용, 플러그인에 안 들어감)는 이 방향의 측정 도구 묶음이다: 「쉬운 말 출력」 설계의 지표(턴당 글자 수 · 영어 위주 보고 비율 · 질문 창 밖 문구 · 상태 줄로 시작하는 질문)를 세션 기록에서 잰다. 규칙 블록을 걷으면 도구와 `window_phrases.txt` · `token_boundary.py`(블록이 5,000토큰 경계를 얼마나 미는지)가 쓸모를 잃는다. `measure_output.py` 의 `STATUS_RE` 는 `docreview_state.py` render_gate 첫 줄/둘째 줄 문구에 결합돼 있어 렌더를 바꾸면 같이 바뀐다.

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| shared/entry/entry_preflight.py:2 (모듈 docstring) | 「공통 지침 글 전체 다음에 감시줄 한 줄과 켜진 끄기 변수 줄을 낸다」 | 1 | 걷음 | 지침을 먼저 찍는다는 설명 — 지침 출력을 지우면 같이 고친다 |
| shared/entry/entry_preflight.py:12-13 (docstring) | 「공통 지침(`references/plain-language.md`)은 부른 경로의 플러그인 폴더…」 | 1 | 걷음 | 지침 파일 위치 설명 |
| shared/entry/entry_preflight.py:27-28 | `GUIDE_PREFIX = "[devbrew-guideline]"` · `MAX_GUIDE_BYTES = 16 * 1024` | 1 | 걷음 | 지침 출력 상수. 블록 표지(마커)는 아니다 — 파일 통째 출력 |
| shared/entry/entry_preflight.py:201-227 · GuideError/guide_path/read_guide | `def guide_path(script_path): … "references", "plain-language.md"` | 1 | 걷음 | 지침 파일을 읽어 통째 반환. 블록을 가려내는 코드는 없다 |
| shared/entry/entry_preflight.py:235-243 · _guide_text | `def _guide_text(argv): … read_guide(guide_path(...))` | 1 | 걷음 | 실패해도 감시줄은 살리는 래퍼 — 지침 쪽만 지우면 된다 |
| shared/entry/entry_preflight.py:259,262 · main | `guide = _guide_text(argv)` … `sys.stdout.write(guide + "".join(…[line]+extras…` | 1 | 걷음 | 출력 순서: 지침 → 감시줄 → 끄기 알림. 지침 항만 빼면 나머지는 그대로 |
| shared/entry/entry_preflight.py:230-232 · guide_unreadable_line | `"{0} 공통 지침을 싣지 못했다 — {1}. 플러그인을 다시 설치하면 고쳐진다…` | 6 | 걷음 | 지침을 싣지 못했다는 고정 알림 — 지침 출력과 함께 사라진다 |
| shared/entry/entry_preflight.py:231 | `…이 줄을 사용자에게 그대로 보인다` | 2 | 걷음 | 알림을 원문 그대로 보이라는 지시. 위 줄과 함께 걷힘 |
| shared/entry/entry_preflight.py:52-61 · sentinel | `"{0} ok {1} root={2}"` / `"{0} error plugin=? skill=? reason=usage…"` | 6 | 남김-기계 | 감시줄. 스킬 진입 단계가 판독 행으로 읽고 `check_invocation_surface.py:49-50 SENTINEL_ROWS` 가 행을 잠금(스킬 본문은 이 구역 밖) |
| shared/entry/entry_preflight.py:168-181 · switch_lines | `"{0} 꺼져 있다 — {1}"` / `"더 듣지 않는다 — {1}. 대신: {2}"` | 6 | 남김-알림 | 켜진 끄기 변수 알림 — 꺼 둔 기능이 숨지 않게 하는 문장. 출력 줄 접두 `[devbrew-switch]` 를 `test_switch_tables.sh` 가 잠금 |
| shared/entry/entry_preflight.py:184-186 · unreadable_line | `"끄기 변수 표를 읽지 못했다 — {1}. 켜진 끄기 변수가 있는지 알 수 없다"` | 6 | 남김-알림 | 확인 못 한 것을 숨기지 않는 문장 |
| shared/entry/check_invocation_surface.py:44 `_SCRIPT` · :229 축 C | `'"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" {plugin} {skill}'` | 1 | 줄임 | 지침을 불러오는 호출 줄의 잠금 템플릿. 호출 줄은 감시줄 때문에 남고 지침 때문에 있는 부분만 없다 — 이 잠금 자체는 유지 |
| plugins/project-init/hooks/post-tool-use.py:603-617 · retired_notice | `"[devbrew-switch] 더 듣지 않는다 — 플러그인 끄기를 쓴다({0})"` | 6 | 남김-알림 | 은퇴한 끄기 변수가 켜져 있음을 알림(사람 채널) |
| plugins/project-init/hooks/post-tool-use.py:552-560 · check_branch_name | `'project-init: 브랜치 이름이 이름 규칙에 맞지 않는다 — "{branch_name}".'` | 6 | 남김-알림 | 규칙 위반 사실 알림(systemMessage). 모델에겐 `additionalContext` 의 `git branch -m` 명령만 감 — 말하기 지침 아님 |
| plugins/project-init/hooks/post-tool-use.py:591-597 · validate_commit | `"project-init: 커밋 메시지가 Conventional Commits 형식이 아니다.\n형식: <type>(<scope>)…` | 6 | 남김-알림 | 위반 알림 + 제안 줄. 모델 채널엔 안 나감(재발동 방지) |
| tools/plain-language/token_boundary.py:52 | `canon = io.open("shared/style/plain-language.md", …)` | 1 | 걷음 | 규칙 블록 때문에 skill 앞 5,000토큰 경계가 밀리는 양을 재는 리포 전용 도구 — 블록과 같이 쓸모 없어짐 |
| shared/docreview/scripts/docreview_ask.py:69-74 · length_mark | `"%d자 · %s" % (n, "그대로" if n <= width else "줄인다")` | 7 | 걷음 | 원문 칸 글자 수를 세어 「줄인다」 를 표시. 읽는 곳: `shared/docreview/references/reviewing-document.md:44`(「칸의 표시가 …」 문단, 모델이 줄이게 함) |
| shared/docreview/scripts/docreview_ask.py:188-192 · render_material | `lines.append("%s (%s): %s" % (name, length_mark(v, width), text))` | 4 | 줄임 | 질문 재료 줄 모양(「고치면 (N자 · 줄인다): …」). 재료 자체는 남기고 길이 표시만 뗌 |
| shared/docreview/scripts/docreview_ask.py:172-198 · render_material | `"질문 %d/%d (%s)"` · `"본문: "` · `"상태: "` · `"선택지: "` · `"고르면: "` | 4 | 줄임 | 질문 창에 실을 재료의 줄 머리 틀. 읽는 곳 = spec-distill SKILL(`test_ask_material_wiring.sh` 가 잠금, 구역 밖) — 줄 머리를 파싱하는 코드는 이 구역에서 못 찾음 |
| shared/docreview/scripts/docreview_config.py:66-87 · ask_width | `ASK_WIDTH_DEFAULT = 110` · `DEVBREW_DOCREVIEW_ASK_WIDTH` 20~500 | 7 | 걷음 | 질문 설명 길이 기준(환경 변수). length_mark 만 읽음 |
| shared/docreview/scripts/docreview_state.py:2700-2705 · cmd_ask_material | `width = _cfg.ask_width(os.environ)` … `fail("config_invalid", …)` | 7 | 걷음 | width 를 읽고 범위 밖이면 rc 2. 길이 표시와 함께 걷힘 |
| shared/docreview/scripts/docreview_config.py:13-18,94-98 | `"summary_width": 60` · `"요약 %d자(%s)"` | 7 | 걷음 | 참고 목록 요약을 자르는 폭 설정 + 게이트 둘째 줄에 「요약 N자」 표시 |
| shared/docreview/scripts/docreview_advice.py:24,166-177 · clip/render_lines | `SUMMARY_WIDTH = 60` · `s[:width - 1] + "…"` · `"… 외 %d건 — %s 에 전부"` | 7 | 걷음 | 참고 항목 요약을 60자·8줄로 자르는 화면 가공 |
| shared/docreview/scripts/docreview_advice.py:173 | `"참고(advisory) %d건 — 게이트 질문이 아니고 승인을 막지 않는다 · 전문: %s%s"` | 6 | 줄임 | 고정 머리 줄. 「승인을 막지 않는다」 는 동작 사실이라 알림은 남기고 글자는 뗄 수 있음 |
| plugins/quality-gates/scripts/synthesize_findings.py:729-738 · _ask_summary | `ASK_SUMMARY_WIDTH = 80` … `text[:ASK_SUMMARY_WIDTH - 1] + "…"` | 7 | 걷음 | 질문 줄 요약을 80자에서 자름 |
| plugins/quality-gates/scripts/synthesize_findings.py:346-353,716-720 · _has_plain/_summary_cell | `isinstance(f.get("plain"), str) and bool(f["plain"].strip())` | 7 | 줄임 | `plain`(쉬운 한 문장) 칸이 비었으면 칸째 빼는 칸 채움 검사. 「내용」 칸이 `plain (요약)` 꼴 — plain 을 걷으면 요약만 나감 |
| plugins/quality-gates/scripts/synthesize_artifact_findings.py:107-109,129-146,197,288-296 | `if "plain" in g and not _has_plain(g): del g["plain"]` | 7 | 줄임 | 위와 같은 칸 채움 검사 + plain 물려받기(문서 비평 쪽 합성기) |
| shared/codex/codex_findings_to_yaml.py:66,107-122 · _usable_plain | `DEFAULT_KEYS = (…, "plain")` · `_usable_plain(v)` | 7 | 줄임 | codex 결과에서 plain 칸이 쓸 수 있는 문자열인지 검사 |
| plugins/quality-gates/scripts/build_codex_prompt.py:84 | `"plain": "<optional: the same finding in one plain sentence a first-time reader understands, no internal IDs>"` | 4 | 줄임 | codex 에게 보일 글의 꼴(쉬운 한 문장)을 돌려보내라는 지시. 칸 자체는 합성기 스키마 |
| plugins/quality-gates/scripts/build_artifact_codex_prompt.py:69 | `plain: "optional — the same finding in one plain sentence for a first-time reader, no internal IDs"` | 4 | 줄임 | 위와 같음(문서 비평 쪽) |
| shared/docreview/scripts/run_docreview_codex_reviewer.sh:451-454 | `'`summary`, `if_unfixed` and `replacement` are read by a first-time reader at the gate: write them in plain words, without internal IDs…` | 5 | 줄임 | 게이트 독자를 위한 낱말 지시 + 첫 줄 형태(「what is wrong in a sentence, with no finding ids, AC numbers or § marks」) |
| shared/docreview/scripts/run_docreview_codex_reviewer.sh:451-454 | `The first line of each finding (`summary`) says what is wrong in a sentence` | 4 | 줄임 | summary 첫 줄 모양 지정 |
| shared/docreview/scripts/run_docreview_codex_reviewer.sh:445-449 | `To propose deletion, write the literal `대체안 없음 — 그냥 뺀다`` | 6 | 모름 | 삭제 제안을 뜻하는 고정 문구. 라우터(`docreview_route.py:515` 주석)가 「리뷰어가 그 문자열을 실제로 냈을 때만」 이라 구분한다고 쓰지만 문자열을 비교하는 코드는 이 구역에서 못 찾음 |
| shared/docreview/scripts/docreview_route.py:523-524 · _decision_view / docreview_ask.py:39 ABSENT / docreview_state.py:2370-2371,2642 | `"(리뷰어가 안 적음)"` · `"(대체안 미작성)"` | 6 | 남김-기계 | 부재 표기 글자를 `_ask_fields` 가 `v == _ask.ABSENT[k]` 로 비교해 None 으로 되돌린다(docreview_state.py:2642) — 글자가 같아야 함 |
| shared/docreview/scripts/docreview_state.py:2149-2159 · _CHOICE_LABEL/choice_label | `"adopt": "고친다(채택)", "reject": "그대로 둔다(기각)", "hold": "나중에 정한다(보류)"` · post: `"현재 변경 유지(채택)"`, `"이전 상태로 원복(기각)"` | 3 | 모름 | 선택지 이름. 기계 값은 id(adopt/reject/hold)라 글자는 자유로우나 사후 결정에서 reject = revert permit 이라 라벨이 동작을 설명한다(주석 2144-2148). 라벨로 갈래를 읽는 코드는 스크립트에 없음 — 읽는 곳은 SKILL(구역 밖) |
| shared/docreview/scripts/docreview_state.py:1205-1211 · _decide_choices_for | `return ["adopt", "reject", "hold"]` / `["adopt", "reject"]` | 3 | 남김-기계 | 선택지 집합 · 순서의 정본(cmd_decide 거부 술어가 같은 함수). 글자 아닌 id 라 말투 지침 아님 — 걷지 말 것 |
| shared/docreview/scripts/docreview_ask.py:52 · FIX_CHOICES | `FIX_CHOICES = ("적용", "적용하지 않음")` | 3 | 남김-기계 | 「답은 라벨 끝의 (권장)·(Recommended) 꼬리를 뗀 이름으로 읽는다」 — `plugins/spec-distill/skills/intent-sync/SKILL.md:826`(구역 밖)이 라벨 글자로 갈래를 가름 |
| shared/docreview/scripts/docreview_ask.py:53-56 · EXTRA_CHOICES_READY/OPEN | `("추가 라운드 1회 열기", "extra_open"), ("진행 옵션으로", "to_options")` · `("열기", …), ("열지 않음", …)` | 3 | 남김-기계 | `reviewing-brief/SKILL.md:664-668` · `spec-review/SKILL.md:551-555` · `context-build/references/finishing.md:434` 가 라벨 글자 「추가 라운드 1회 열기」 로 갈래를 가름. 열린 것 0 이면 앞·뒤 순서도 SKILL 이 서술 |
| shared/docreview/scripts/docreview_ask.py:54 · EXTRA_SUMMARY | `"재리뷰 상한에 닿았다 — 리뷰를 한 번 더 열지 정한다"` | 3 | 걷음 | 추가 라운드 질문의 본문 문장 |
| shared/docreview/scripts/docreview_state.py:2202,2606-2612 · APPROVE_WITH_OPEN | `APPROVE_WITH_OPEN = "열린 지적 %d개를 두고 진행"` | 3 | 남김-기계 | 승인 게이트 1단계의 선택지 이름. 갈래를 글자로 읽는 SKILL(`spec-review/SKILL.md:592` 부근) 구역 밖 — 스크립트 안에서 읽는 곳은 못 찾음 |
| shared/docreview/scripts/docreview_ask.py:40-50 · FIXED_DESC | `"hold": "지금 정하지 않는다 — 이 지적은 승인을 더 막지 않고 리뷰가 다시 묻지 않는다"` 외 6 | 3 | 줄임 | 선택지 설명 고정문. 엔진이 그 선택으로 하는 일(동작 사실)이라 사실은 남기고 문구 지정만 뗄 수 있음 |
| shared/docreview/scripts/docreview_ask.py:57,164-169 · fixed_desc_line/APPROVE_TAIL_HEAD | `"%s = %s" % (label, plain)` · `"승인 선택지 고르면: "` | 3 | 줄임 | 「<라벨> = <평문>」 줄 모양과 머리 |
| shared/docreview/scripts/docreview_state.py:2663-2692 · _ask_bundles | `out.append(dict(blank, kind="extra", id=None, summary=_ask.EXTRA_SUMMARY, …))` | 3 | 모름 | 어떤 행이 질문이 되고 선택지가 어떤 순서(열기가 맨 끝 등)인지 정한다 — 순서는 SKILL 이 문서로 따로 서술해 두 곳이 어긋날 수 있다 |
| shared/docreview/scripts/docreview_state.py:2606-2612 · render_gate 끝 「다음:」 | `"다음: " + ag + " 1단계 — 「추가 라운드 1회 열기」(고른 선택지나 기타 칸에 쓴 말이 승인으로 남는다)…` | 4 | 줄임 | 다음 단계 안내 문장 — 선택지 이름을 글자로 인용 |
| shared/docreview/scripts/docreview_state.py:2524-2617 · render_gate | `out = [_first_line(g)]` … `"재리뷰 %d/%d회 썼다(상한 %d — %s) · %s"` … `WRITER_TRUST_NOTICE` | 4 | 줄임 | 화면 글을 통째로 짓는 코드(첫 줄 · 둘째 줄 · 항목 묶음 · 집계 · 다음). 기계가 읽는 것은 `gate` JSON 이라 글 렌더는 걷어도 동작 그대로. 단 알림 줄(미검증 · 셀 수 없음 · 경고)은 남겨야 해서 줄임 |
| shared/docreview/scripts/docreview_state.py:2333-2351 · _first_line | `head = ("리뷰 %d라운드" if lead else "리뷰 %d라운드를 마쳤다") % …` · `" — 이상 없음."` | 6 | 줄임 | 라운드 상태 첫 줄 문장 틀. `measure_output.py` 의 `STATUS_RE` 가 이 줄 머리를 읽음(측정 전용). 「이상 없음」 사용 조건은 경고 숨김 방지 규칙 |
| shared/docreview/scripts/docreview_state.py:2317-2330 · status_line | `"경고 없음" if any(g[r.name] for r in GATE_ROWS) else "이상 없음"` | 6 | 줄임 | 질문 창 상태 줄 고정 문구 |
| shared/docreview/scripts/docreview_ask.py:9-34 · short_warn_line | `SHORT_WARN_HEAD = "리뷰 경고 %d개: %s"` · `"그 밖 %d개"` | 6 | 줄임 | 질문 상태 줄에 실을 짧은 경고 줄 — 경고를 숨기지 않는 점은 남김 |
| shared/docreview/scripts/docreview_ask.py:77-94 · full_text_line | `FULL_TEXT_HEAD = "전문: "` · `"전문: 전문 파일을 쓰지 못했다 — "` | 6 | 줄임 | 「전문:」 줄 머리와 실패 사유 문장 — 실패 알림은 남김. 줄 머리는 `measure_questions.py` 가 측정에 씀 |
| shared/docreview/scripts/docreview_ask.py:60-61 · NO_BUNDLE_HEAD | `"질문으로 뜨는 행 없음 — 아래 두 줄은 다음 단계 질문의 본문에 싣는다"` | 4 | 줄임 | 묶음 0 일 때 머리 줄 — 질문 본문을 어디에 어떻게 싣는지 정함 |
| shared/docreview/scripts/docreview_ask.py:97-151 · ZONE_GATE/ORIGINALS/CHANNELS · gate_file_text | `"## 지금 게이트 글"` · `"## 이 라운드의 지적 원문"` · `"  그대로 두면: …"` | 4 | 남김-기계 | 전문 파일 틀. `keep_originals` 가 구역 머리 글자로 옛 파일의 원문 구역을 되읽는다(docreview_ask.py:133-145) — 머리 글자가 기계 값 |
| shared/docreview/scripts/docreview_state.py:1910-1918 · UNVERIFIED_TEXT/UNROUTED_TEXT | `"「미검증」 리뷰어(doc-critic)가 결과를 내지 못해 이 라운드는 리뷰되지 않았다"` | 6 | 남김-알림 | 리뷰가 안 돈 것을 숨기지 않는 공시 문장. 「미검증」 라벨이 승인 게이트 강제와 묶임 — 글자를 읽는 코드는 이 구역에서 못 찾음 |
| shared/docreview/scripts/docreview_state.py:2205 · WRITER_TRUST_NOTICE | `"리뷰 기록과 그 안의 사용자 말은 이 대화가 직접 쓴다 — 기록을 리뷰 명령 밖에서 고치면…"` | 6 | 남김-알림 | 한계 공시. 같은 글이 `gate` JSON · spec-distill README 에도 있음 — 세 곳 일치(테스트 잠금) |
| shared/docreview/scripts/docreview_state.py:2212-2247 · WARN_GLOSS | `"codex 리뷰가 없어 다른 모델의 시각이 빠졌다"` 외 16행 | 5 | 줄임 | 경고 원문 → 쉬운 문장 표. 경고 자체(사실)는 남기고 쉬운 문장 치환만 걷을 수 있음 — 알림이라 표에 없는 원문은 그대로 낸다는 규칙은 유지 |
| shared/docreview/scripts/docreview_state.py:2108-2135 · CATEGORY_GLOSS | `"overdesign": "goal 대비 과함"`, `"frozen_change": "얼림 검사가 잡은 변경"` … 40여 행 | 5 | 걷음 | category 이름의 사람말. 원래 이름을 그대로 내는 fallback 이 이미 있음. `test_docreview_profile_schema.sh` 가 ∀ 커버리지 잠금(구역 밖) |
| shared/docreview/scripts/docreview_state.py:2177-2188 · STATE_GLOSS | `"open_decide": "정할 것"`, `"adopted": "고치기로 했고 반영 확인을 기다리는 것"` | 5 | 걷음 | 게이트 묶음 제목의 사람말. `cases.sh` 가 ∀ 잠금 |
| shared/docreview/scripts/docreview_state.py:2192-2203 · COUNT_GLOSS | `("rejected", "재비판이 기각한 지적 %d건", "round")` | 5 | 걷음 | 집계 줄의 사람말(0 은 내지 않음 규칙) |
| shared/docreview/scripts/docreview_state.py:2408-2419 · ADOPT_PROBLEM_GLOSS | `"scope_invalid": "고칠 범위가 비어 있다"` … | 5 | 줄임 | 「고친다(채택)」 를 못 고르는 이유의 사람말 — 이유를 숨기지 않는 알림은 남김 |
| shared/docreview/scripts/docreview_state.py:2162-2171 · _post_kind_notice | `" — 「채택」은 원복 의무를 관측 없이 종결한다"` | 6 | 남김-알림 | 사후 결정 채택의 한계 고지(설계 §6.4) — 같은 문장을 모든 렌더러가 냄 |
| shared/docreview/scripts/docreview_state.py:2354-2381 · _rg_decide | `"  그대로 두면: %s"` · `"  고치면: %s"` · `"  근거: %s"` · `"  자리: %s"` · `"  대안: %s"` | 4 | 줄임 | 결정 항목 렌더 모양(칸 다섯). 내용은 남기고 칸 이름 · 순서 지정만 뗌 |
| shared/docreview/scripts/docreview_state.py:2434-2504 · _rg_adopted … _rg_ask_open | `"- %s — 다음 라운드에서 반영이 확인돼야 닫힌다 (%s)"` · `"사용자가 미뤘다. 승인을 막지 않는다"` 외 | 6 | 줄임 | 항목별 상태 한 줄 문장들. 상태 사실(막힘 · 보류)은 알림이라 남기고 글자 지정만 뗌 |
| shared/docreview/scripts/docreview_state.py:2563-2601 · render_gate 꼬리 | `"이 결정 때문에 함께 바뀐 곳 %d개"` · `"결정 기록 · 미룬 항목 절이 덧붙이기만 됐는지 셀 수 없다"` · `"참고 항목은 없다 — 이번 라운드에 세어 봤다."` | 6 | 줄임 | 확인 못 한 것 · 셀 수 없음을 알리는 줄이 섞임(알림) + 문장 지정 |
| plugins/quality-gates/scripts/synthesize_findings.py:685-713 · _status_line | `"리뷰를 합쳤다 — 지적 없음."` · `"읽지 못한 입력이 있어 지적 수를 확정하지 못했다."` | 6 | 줄임 | 합성 결과 첫 줄 문장. 「확정하지 못했다」 는 알림(0 과 섞지 않는 규칙) — 남기고 글자 지정만 뗌 |
| plugins/quality-gates/scripts/synthesize_findings.py:723-763 · _ask_line | `ASK_LINE_HEAD = "질문 줄: "` · `"막는 지적 %d개 · 제안 %d개 — 가장 무거운 것: …"` | 6 | 모름 | qg 질문 창에 싣는 한 줄. 접두 「질문 줄: 」 을 qg SKILL 이 읽는 곳은 못 찾음(spec-distill 쪽 `spec_review_bundle.py:93` 은 같은 접두를 자기 글에도 씀 — 구역 밖) |
| plugins/quality-gates/scripts/synthesize_findings.py:782-848 · render | `"## 리뷰 지적 (합친 결과)"` · `"| 심각도 | 위치 | 내용 | 낸 곳 |"` · `"**고칠 방법:**"` | 4 | 줄임 | 결과 글 틀(표 칸 · 절 이름). 합성기 출력 `synth.out` 은 SKILL 이 `cat` 으로 그대로 보임(quality-pipeline/SKILL.md:802) — 글 틀만 걷음 |
| plugins/quality-gates/scripts/synthesize_findings.py:802-806 | `f"blocking: {n_block}", f"optional: {counts['SUGGESTION']}", f"lowered: {len(lowered)}"` | 6 | 모름 | 영어 키 줄. SKILL 은 `qg-verdict-args:` 줄로 `--blocking` 을 읽음(SKILL.md:1161,1189) — 이 `blocking:` 줄 자체를 읽는 곳은 스크립트·SKILL 에서 못 찾음(테스트만 인용) |
| plugins/quality-gates/scripts/synthesize_findings.py:663-672 · _degrade_block | `"판정 degrade — **이 실행은 clean이 아니다**: 판정 경로가 온전하지 않았다."` | 6 | 남김-알림 | 판정이 온전하지 않았음을 숨기지 않는 공시. 마커 「판정 degrade」 는 `DEGRADE_MARKER` 로 `_ask_line` 도 씀 |
| plugins/quality-gates/scripts/synthesize_findings.py:811-815,839-840 | `f"{dropped_malformed}개 지적을 버렸다 — 형식이 깨졌다(dropped as malformed …` | 6 | 남김-알림 | 버려진 지적 공시 |
| plugins/quality-gates/scripts/synthesize_findings.py:766-779 · _lowered_lines | `"## 낮춘 지적"` · `"| 번호 | 위치 | 원래 심각도 | 내용 | 낮춘 이유 |"` · `"(사용자가 되올림) "` | 4 | 줄임 | 낮춘 지적 절 틀. 낮춘 사실과 이유는 알림이라 내용은 남김 |
| shared/adjudication/render_disposition.py:56-66 · line1/line2 | `"**처분:** 수용 %d · 기각 %d · 억제 %d · 흡수 %d · 미판정 %d     (미판정은 차단)"` · `"**배관 손실:** %d · 셀 수 없음 %d     (실행 차단: %s)"` | 4 | 줄임 | 처분 세 줄 틀. 개수와 「(미판정은 차단)」 는 알림이라 남기고 서식만 뗌. `tools/adjudication/check_wiring.py` 가 소비자 배선 잠금 |
| shared/adjudication/render_disposition.py:62-64 · line3 | `"↳ 억제=규칙이 자른 것 · 흡수=같은 것끼리 합친 것 · 미판정=볼 사람이 없던 것 · 배관 손실=…"` | 5 | 걷음 | 회계 낱말 풀이 줄 — 낱말 설명이 목적 |
| plugins/quality-gates/scripts/render-terminal.py:16-27 · cmd_table | `print(f"── {args.title} " + "─" * …)` · `RULE = "─" * 56` | 4 | 걷음 | 터미널 STATUS 표 모양(56칸 선). quality-pipeline SKILL 이 부름 — 줄 모양만 정함 |
| plugins/quality-gates/scripts/with-suite-lock.sh:32-41 | `'> [quality-gates] 차등 테스트가 다른 전체 테스트와 겹쳐 돈다 — 결과가 경합일 수 있다(%s).'` | 6 | 남김-알림 | 결과가 경합일 수 있음을 알리는 화면 줄 |
| plugins/quality-gates/scripts/run_codex_reviewer.sh:179-181 | `"[quality-gates] DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE 는 없어졌다 — 의도 입력은 언제나 codex 에 실린다…"` | 6 | 남김-알림 | 없어진 스위치를 켜 둔 사용자에게 알림 |
| shared/deps/check_deps.py:358-365,399-411 | `"{0} 멈춤 — 의존 목록을 읽지 못했다: {1}"` · `"할 일: 플러그인을 다시 설치하거나 업데이트한다."` | 6 | 남김-알림 | 의존 확인 실패 · 「멈춤」 줄. spec-distill intent-sync SKILL:47 이 「rc 3 (`[devbrew-deps] 멈춤 …`) → 펜스 출력을 그대로 보이고 멈춘다」 로 읽음 — 접두는 기계 값 쪽일 수 있음(구역 밖) |
| plugins/quality-gates/scripts/publish-comment.sh:240 | `echo "> [quality-gates] 이미 단 댓글을 확인하지 못했다(${check_note}) — 게시한다…"` | 6 | 남김-알림 | PR 댓글 본문에 들어가는 고정 알림 줄 |
| plugins/quality-gates/scripts/publish-comment.sh:23,165-167 | `MAX_CHARS=65536` … `"publish-comment: 본문 ${chars}자 > ${MAX_CHARS}"` | 7 | 남김-보안 | 바깥(GitHub)에 올릴 모델 글의 길이 상한 — 게시 가드. 말투 지침 아님 |
| plugins/quality-gates/scripts/publish-comment.sh:150-160 | `LC_ALL=C grep -qiE '!\[|<(img|image|picture|source|svg|video|audio)'` | 7 | 남김-보안 | 이미지 · HTML 태그가 든 본문 게시 거부(클릭 없이 URL 을 불러 값이 샘) — 글 꼴 검사지만 보안 가드 |
| shared/docreview/scripts/docreview_state.py:999-1010 · _blank_text/_BLANK_CATEGORIES | `_BLANK_CATEGORIES = ("Cc", "Cf", "Zs", …)` · `_BLANK_CHARS` | 7 | 남김-기계 | 문서 절이 비었는지(빈 칸 · 안 보이는 글자) 재는 검사 — `snapshot_problem`(1033)이 읽음. 모델 글 꼴 검사지만 얼림 검사의 기반 |
| shared/docreview/scripts/docreview_state.py:1734-1757 · decision_line_problem | `_DECISION_LINE_FORGED = re.compile(r"(?:D\d+\.\d+ · \|\*\*S\d+\*\*\|[-*+#>\|]\|\d+[.)])")` | 7 | 남김-기계 | 모델이 쓰는 결정 줄이 목록 · 제목 · 앵커 모양을 흉내 내면 거부 — `cmd_log_decision`(1757)이 거부. 위조 방지 |
| shared/settings/brief_body.py:366-376 · VERBATIM_FENCE_FIX/ANCHOR_LOOKALIKE_FIX | `" — 사용자 발화 원문이 이 글자를 담고 있으면 원문을 고치지 말고 … 사용자에게 그 사실을 알린다"` | 6 | 남김-알림 | 거부 사유 뒤에 붙는 다음 할 일 문장(원문을 고치지 말고 알리라). `anchor_reason` 이 사유별로 한 문장 붙임 |
| shared/settings/brief_body.py (전체) · shared/settings/section6.py · roadmap_model.py:726 | `"""brief_body.py — brief 를 읽는 허용 문법 하나: 줄 나눔 · 정규형 · 절 경계 · §6 앵커 줄 · 결정 줄…` | 7 | 남김-기계 | 모델이 쓰는 brief 산출물의 문법 판독기(구조: 앵커 · 결정 줄 · §4 항목). 화면 말투가 아니라 `check_brief` · `check_verbatim_coverage` · `roadmap_model` 이 읽는 구조라 걷으면 게이트가 깨짐 |
| tools/plain-language/measure_output.py:1-60 | `"""사람에게 보이는 글의 양을 고정한 세션 기록 목록에서 잰다 (쉬운 말 출력 설계 AC12).` | 7 | 걷음 | 턴당 보이는 글 글자 수 · 상태 줄로 시작하는 질문 · 영어 위주 보고(L>=20 · H/(H+L)<0.2) · ID 토큰이 든 질문을 세는 리포 전용 측정기. 방향이 바뀌면 쓸모 없어짐 |
| tools/plain-language/measure_questions.py:10-33 | `RECOMMEND_MARKS = ("(권장)", "(Recommended)")` · `STATE_WORDS = ("고친다", "그대로 둔다", "나중에 정한다", "채택", "기각", "보류", …)` | 3 | 걷음 | 질문 창 밖 문구 · 「(권장)」 · 리뷰 결정 질문의 전문 줄을 세션 기록에서 잰다(읽기 전용 측정). 라벨로 갈래를 가르는 것이 아니라 측정 목적 |
| tools/plain-language/measure_questions.py:1-20 · window_phrases.txt | `위에 적었다` · `이유는 질문 위 글에` · `제안 이유는 게이트 앞 글` · `(위 「낮춘 지적」 절)` · `옵션 description 에 싣지 않습니다` | 7 | 걷음 | 「질문 창 밖을 가리키는 문구」 목록(문구 6줄). `shared/tests/test_window_phrases.sh` 가 같은 목록을 SKILL · references 코퍼스에 대해 부재 검사(구역 밖) |
| tools/plain-language/test_measure_output.py · test_measure_questions.py (406줄) | `class …Test(unittest.TestCase)` — SKILL 의 질문 틀을 읽어 측정 | 7 | 걷음 | 측정기 단위 테스트 — 측정기와 함께 걷힘 |

## 파일마다 한 줄 (실파일 99개 · 심볼릭 링크 30개는 정본 한 번만 셈)

형식: 파일 · 하는 일 · 해당 자리 수(위 표 행 수 기준, 없으면 0). 「0」 인 파일은 머리 주석과 Grep 만 봤다.

### plugins/project-init
- plugins/project-init/hooks/hooks.json · PostToolUse(Bash|EnterWorktree)에 post-tool-use.py 를 단다 · 0
- plugins/project-init/hooks/post-tool-use.py · 새 브랜치 이름 · 커밋 형식 검증 후 systemMessage(사람) + additionalContext(`git branch -m` 명령만) · 3
- plugins/project-init/scripts/devbrew-python.sh · 훅용 파이썬 해석기 고르기 · 0
- (plugins/project-init/scripts/check_deps.py · entry_preflight.py 는 shared 링크 — shared 쪽에서 셈)

### plugins/quality-gates/scripts (링크 아닌 것)
- angles.py · 리뷰 각도 선정 · 0
- artifact_branch_guard.sh · 문서 비평 브랜치 가드 · 0
- artifact_change_signal.sh · 문서 변경 신호 · 0
- artifact_commit.sh · 문서 비평 커밋 · 0
- artifact_max_rounds.sh · 문서 비평 라운드 상한 · 0
- artifact_path_auth.py · 문서 경로 승인 · 0
- artifact_stagnation.py · 문서 비평 정체 판정 · 0
- build_artifact_codex_prompt.py · 문서 비평용 codex 프롬프트 조립(plain 칸 스키마) · 1
- build_codex_prompt.py · 코드 리뷰용 codex 프롬프트 조립(plain 칸 스키마) · 1
- check-review-scope.sh · 리뷰 범위 검사 · 0
- classify_artifact_target.py · 비평 대상 분류 · 0
- codex_jsonl.py · codex JSONL 읽기 · 0
- codex_prompt_common.py · codex 프롬프트 공통 조각 · 0
- codex-killswitch.conf · codex 끄기 설정 · 0
- combine-tips.sh · 끝점 합치기 · 0
- discover-spec.sh · 의도 출처 찾기 · 0
- doc_paths.py · 문서 경로 규칙 · 0
- e2e-state.sh · e2e 걷기 상태 · 0
- extract_codex_artifact_yaml.py · codex 문서 비평 YAML 추출 · 0
- gc_common.py · 정리 공통 · 0
- gh-repo.sh · origin 레포 해석 · 0
- publish-comment.sh · PR 에 qg 댓글 게시(길이 · 이미지/HTML · 비밀 검사 + 고정 알림 줄) · 3
- qg_nonce.py · 펜스 nonce · 0
- qg-gc.py · qg 임시 정리 · 0
- qg-worktree.sh · qg 격리 작업 트리 · 0
- render-terminal.py · 터미널 STATUS 표 그리기 · 1
- resolve-range.sh · 리뷰 범위 해석 · 0
- resolve-topic.sh · 토픽 해석 · 0
- review-diff.sh · 리뷰용 diff 조립 · 0
- run_artifact_codex_reviewer.sh · 문서 비평 codex 실행 · 0
- run_codex_reviewer.sh · 코드 리뷰 codex 실행(없어진 스위치 알림 줄) · 1
- runner_common.sh · codex 실행 공통 · 0
- scope_tuple.py · 범위 튜플 · 0
- seal-worktree.sh · 작업 트리 봉인 · 0
- secret-scan.py · 비밀 값 검사 · 0
- setup-qg.sh · qg 설치 · 0
- synthesize_artifact_findings.py · 문서 비평 지적 합성(plain 칸 채움 검사) · 1
- synthesize_findings.py · 코드 리뷰 지적 합성 · 질문 줄 · 결과 글 틀 · 7
- topic-head.sh · 토픽 머리 · 0
- verdict.py · 판정 어휘 · 사유 열거(글 꼴 지정 없음) · 0
- with-suite-lock.sh · 스위트 잠금 아래 실행(겹침 알림 줄) · 1

### shared
- shared/adjudication/adjudication.py · 처분 회계 원장 · 0
- shared/adjudication/render_disposition.py · 처분 세 줄 렌더 · 2
- shared/codex/codex_findings_to_yaml.py · codex 결과 → YAML(plain 칸 검사 · stderr 첫 줄 가림) · 1
- shared/codex/codex_jsonl.py · codex JSONL · 0
- shared/codex/codex_prompt_common.py · codex 프롬프트 공통 · 0
- shared/codex/detect_codex.sh · codex 설치 탐지 · 0
- shared/codex/prompt-preamble.md · codex 프롬프트 머리(신뢰 안 함 조항 — 말하기 지침 아님) · 0
- shared/codex/runner_common.sh · codex 실행 공통 · 0
- shared/deps/check_deps.py · 의존 판 점검(멈춤 줄 · 할 일 줄) · 1
- shared/docreview/scripts/docreview_advice.py · 참고(advisory) 항목 분류 · 렌더(60자 자름) · 2
- shared/docreview/scripts/docreview_anchor.py · 앵커 · fix 범위 · 0
- shared/docreview/scripts/docreview_ask.py · 질문 재료(길이 표시 · 고정 설명 · 선택지 이름) · 11
- shared/docreview/scripts/docreview_config.py · 리뷰 설정(요약 폭 · ASK_WIDTH) · 2
- shared/docreview/scripts/docreview_route.py · 라우팅 · decision_view 부재 표기 · 1(부재 표기, 한 행으로 묶어 셈)
- shared/docreview/scripts/docreview_state.py · 리뷰 원장 + 게이트 글 렌더 + 질문 재료 · 25 안팎(표 행 중 docreview_state 소속)
- shared/docreview/scripts/nofollow_write.py · 링크 안 따라 쓰기 · 0
- shared/docreview/scripts/run_docreview_codex_reviewer.sh · 리뷰 codex 프롬프트 조립(plain words · 첫 줄 · 삭제 문구) · 3
- shared/entry/check_invocation_surface.py · 호출 표면 정합 락(진입 skill 호출 줄 · 감시줄 행) · 1
- shared/entry/entry_preflight.py · 진입 사전 검사 = 지침 통째 출력 + 감시줄 + 끄기 알림 · 10
- shared/gc/gc_common.py · 정리 공통 · 0
- shared/python/devbrew-python.sh · 파이썬 해석기 고르기 · 0
- shared/settings/brief_body.py · brief 문법 판독 · 2
- shared/settings/legacy_names.py · 옛 이름 표 · 0
- shared/settings/model_tier.py · 모델 등급 표 · 0
- shared/settings/plugin_tag.py · 플러그인 표지 · 0
- shared/settings/repo_defaults.py · 레포 기본값 · 0
- shared/settings/roadmap_model.py · 로드맵 번호 문법(brief_body 와 함께 한 행) · 0
- shared/settings/section6.py · brief §6 경계(brief_body 행에 포함) · 0
- shared/settings/team_layout.py · team 형식 경로 · 0
- shared/suite-lock/README.md · 스위트 잠금 설명 · 0
- shared/suite-lock/suite_lock.py · 스위트 잠금 · 0
- shared/test-selection/compute-test-scope-candidates.sh · 테스트 범위 후보 · 0
- shared/test-selection/diff-test-results.py · 차등 테스트 결과 비교 · 0
- shared/test-selection/README.md · 설명 · 0
- shared/test-selection/resolve-baseline.sh · 기준선 해석 · 0
- shared/test-selection/run-test-selection.sh · 테스트 선택 실행 · 0

### tools
- tools/adjudication/check_consumed.py · 처분 소비자 점검 · 0
- tools/adjudication/check_names.py · 이름 점검 · 0
- tools/adjudication/check_slots.py · 칸 점검 · 0
- tools/adjudication/check_wiring.py · 배선 점검 · 0
- tools/adjudication/cite.py · 인용 도우미 · 0
- tools/plain-language/measure_output.py · 사람에게 보이는 글의 양 · 영어 위주 비율 측정 · 1
- tools/plain-language/measure_questions.py · 질문 창 밖 문구 · (권장) · 상태어 측정 · 2
- tools/plain-language/README.md · 도구 설명 · 0
- tools/plain-language/test_measure_output.py · 측정기 테스트 · 1(묶음)
- tools/plain-language/test_measure_questions.py · 측정기 테스트 · 0(위 묶음 행)
- tools/plain-language/token_boundary.py · 규칙 블록이 5,000토큰 경계를 미는 양 · 1
- tools/plain-language/window_phrases.txt · 창 밖 문구 목록 6줄 · 0(measure_questions 행에 포함)
- tools/plugin-evals/run_evals.py · 플러그인 eval 실행 · 0
- tools/plugin-evals/test_run_evals.py · 위 테스트 · 0
- tools/suite/run_unittest_dir.py · 단위 테스트 폴더 실행 · 0
- tools/suite/run-all.sh · 전체 스위트 · 0
- tools/suite/suite_peers.py · 스위트 동료 · 0
- tools/suite/test_suite_only_failed.py · 테스트 · 0
- tools/suite/test_suite_timing.py · 테스트 · 0

참고: 파일별 자리 수는 표 행을 파일에 귀속해 어림한 값이라 합이 86 과 정확히 맞지 않을 수 있다(docreview_state.py 소속 행이 가장 많다).

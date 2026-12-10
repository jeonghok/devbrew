# a7 — spec-distill 스크립트와 훅 — 조사 결과

- 읽은 파일 88개(전부 plugins/spec-distill/scripts/ 아래, 이 구역에 훅 파일은 없다 — hook_common.py 머리말 「훅이 없어진 뒤(6.0.0)」) · 약 42,600줄 중 머리 주석 · 함수 목록 · 검색 둘레 위주 / 다 읽지 못한 파일: 88개 모두 통독하지 않았다(주문의 방법대로 검색 둘레만). 특히 check_brief.py(2103줄) · docreview_state.py(2994줄) · control_plane.py · roadmap_status.py · conductor_ledger.py 는 일부만 봄
- 종류별 건수: 1: 5 · 2: 8 · 3: 23 · 4: 21 · 5: 5 · 6: 8 · 7: 20
- 판정별 건수: 걷음 19 · 줄임 33 · 남김-보안 2 · 남김-기계 22 · 남김-알림 7 · 모름 7
- 눈에 띈 것: (1) 가장 큰 덩어리는 docreview_state.py · docreview_ask.py 의 「쉬운 말 출력」 장치다. 회계어를 사람말로 바꾸는 번역표 다섯(COUNT_GLOSS · WARN_GLOSS · STATE_GLOSS · CATEGORY_GLOSS · SHORT_COMPONENT)과 게이트 글 · 질문 재료 틀이다. 코드에 이미 「번역이 없으면 원래 이름 그대로 낸다」 대비가 있어 번역표는 걷기 쉽다. 단 경고를 숨기지 않는 규칙(WARN_GLOSS 의 개수 · 합침)은 알림이라 남긴다. (2) 지침 불러오기는 entry_preflight.py 한 곳이다(shared/entry 정본의 심볼릭 링크 — 진입 skill 이 이것으로 plain-language.md 전문을 출력 맨 앞에 싣는다). (3) 「(권장)」 꼬리는 달고(seed_edit_screen.py) 떼는 쪽(human_lines.clean_label · qg_review_state 의 RECOMMENDED_TAIL 거절)이 둘 다 있다. 떼는 쪽은 「(Recommended)」 도 처리하므로 devbrew 가 달기를 걷어도 남는다. 선택지 이름은 스크립트가 직접 비교한다(qg_review_state CHOICES · human_lines PASS_LABELS) — 라벨 글자가 바뀌면 record 가 거절하니 남김-기계다. (4) 종류 7 은 「모델 글의 모양」 을 재는 검사가 거의 없고 대부분 스크립트가 읽는 형식 검사(남김-기계)다. 글쓰기 규칙에 가까운 것은 seed_body 의 산문 문단만 허용(목록 · 제목 · 표 거부) · skepticism 의 statement 10자 하한 · docreview_ask.length_mark 의 글자 수 재기 정도이고, check_seed · seed_body 는 URL · 보이지 않는 글자 거부(보안)와 같은 함수에 섞여 가르기 어렵다(모름). (5) 판정 기준이 안 맞던 자리: 상태 지도 · 현황 화면 렌더(roadmap_status · control_plane · conductor_status)는 사실 줄 위주라 세지 않는 쪽에 가깝지만 문단 길이의 고정 안내(roadmap_status NOTICE)가 있어 일부만 행으로 적었다.

| 파일:줄 | 원문(앞 60자쯤) | 종류 | 판정 | 이유(짧게) |
|---|---|---|---|---|
| plugins/spec-distill/scripts/entry_preflight.py:207 | def guide_path — 부른 플러그인 폴더의 references/plain-language.md 를 찾는다(shared/entry 정본의 심볼릭 링크) | 1 | 걷음 | 공통 글쓰기 규칙 파일을 불러오는 장치. 지워도 감시줄 · 끄기 변수 줄 동작은 그대로 |
| plugins/spec-distill/scripts/entry_preflight.py:211 | def read_guide — 16KB 한도 · UTF-8 · 빈 파일 검사로 지침 글을 읽는다 | 1 | 걷음 | 같은 장치의 읽기부 |
| plugins/spec-distill/scripts/entry_preflight.py:27 | GUIDE_PREFIX = "[devbrew-guideline]" · MAX_GUIDE_BYTES = 16 * 1024 | 1 | 걷음 | 지침 장치의 상수 |
| plugins/spec-distill/scripts/entry_preflight.py:259 | guide = _guide_text(argv) … stdout.write(guide + 감시줄 + 끄기 변수 줄) | 1 | 걷음 | 진입 skill 마다 지침 글 전체를 출력 맨 앞에 실어 모델 맥락에 넣는 자리(:235 _guide_text 포함). 감시줄은 따로 남는다 |
| plugins/spec-distill/scripts/entry_preflight.py:230 | def guide_unreadable_line — 「공통 지침을 싣지 못했다 — …. 플러그인을 다시 설치하면 고쳐진다.」 | 1 | 걷음 | 지침 장치가 없어지면 이 알림도 같이 없어진다 |
| plugins/spec-distill/scripts/entry_preflight.py:231 | …이 줄을 사용자에게 그대로 보인다 | 2 | 걷음 | 지침 장치 실패 줄을 원문 그대로 보이라는 꼬리 |
| plugins/spec-distill/scripts/merge_check.py:600 | print("판정: 새 실패는 찾지 못했으나 이름으로 가르지 못한 단위가 있다 — 위 줄을 사용자에게 보인다") | 2 | 줄임 | 「가르지 못한 단위가 있다」 는 확인 못 한 것의 알림이라 남기고, 「위 줄을 사용자에게 보인다」 지시만 뗀다 |
| plugins/spec-distill/scripts/conductor_ledger.py:849 | print("다른 세션(%s)이 이 로드맵을 지휘하고 있다 — … 읽기 전용으로 보인다. 넘겨받을지는 사용자가 정한다(takeover)") | 6 | 남김-보안 | 다른 세션의 일을 넘겨받을지 묻는 자리의 안내 줄 |
| plugins/spec-distill/scripts/conductor_ledger.py:1019 | print("지우지 않았다 — 위 내용을 사용자에게 보이고 묻는다(--force 를 쓰지 않는다)") | 2 | 남김-보안 | 지우기 전 동의(--force 금지)에 닿는 줄 |
| plugins/spec-distill/scripts/qg_review_state.py:57 | LEGACY_PR_BODY = "할 일 · 사용자 차례 · 옛 PR 본문의 막는 지적과 사용자 답을 한 번 보인다" | 2 | 줄임 | 오케스트레이터에게 내는 「할 일」 줄. 줄 머리 꼴(`할 일 · <꼴> · <글>`)은 소비하는 skill 몫이라 남기고 보이는 방식 지정만 뗀다. 읽는 곳은 이 구역 밖이라 못 찾음 |
| plugins/spec-distill/scripts/qg_review_state.py:1234 | _show_lines — 「할 일 · 상태 보이기 · 아무것도 하지 않고 상태 파일의 지금 값을 사용자에게 보인다」 | 2 | 줄임 | 상태 파일 값을 사용자에게 보이는 끝 줄. 값 줄 목록(:1215 _review_values)은 사실이라 남기고 보이는 방식 지시만 뗀다 |
| plugins/spec-distill/scripts/codex_findings_to_yaml.py:236 | show_stderr_head — codex 실패 글의 첫 줄을 화면(stderr)에만 보인다 | 2 | 남김-알림 | 실패 원인을 숨기지 않는 줄. 형식 지정이 아니라 사실 한 줄 |
| plugins/spec-distill/scripts/team_write.py:478 | 「과제마다 `<번호> 지시 원문 <범위>행:` 줄과 원자료 사본의 그 줄들 — 화면에만 낸다」 | 2 | 모름 | 사용자 원문을 화면에 비추는 줄인데 동의 확인용인지 참고용인지 이 구역에서 가르지 못함 |
| plugins/spec-distill/scripts/roadmap_render.py:37 | docstring 「분해안 표 · 묶음을 만들 수 없다 — 사유를 그대로 사용자에게 보인다」(roadmap_write.py:76 도 같은 말) | 2 | 걷음 | 오류 클래스 설명 글이고 모델에게 낸 지시가 아니다. 예외 메시지(사실)는 남는다 |
| plugins/spec-distill/scripts/docreview_ask.py:40 | FIXED_DESC = {"hold": "지금 정하지 않는다 — …", "post_adopt": …, "extra_open": …} 일곱 문장 | 3 | 줄임 | 선택지마다 붙는 고정 설명 문장. 지워도 묻는 동작은 그대로. 키(hold · post_adopt …)는 코드가 읽는다 |
| plugins/spec-distill/scripts/docreview_ask.py:52 | FIX_CHOICES = ("적용", "적용하지 않음") | 3 | 남김-기계 | skills/intent-sync/SKILL.md:826-830 이 이 두 이름으로 fix 를 닫는다(「(권장)」 꼬리를 뗀 이름으로 읽는다) |
| plugins/spec-distill/scripts/docreview_ask.py:54 | EXTRA_CHOICES_READY / EXTRA_CHOICES_OPEN = (("추가 라운드 1회 열기", "extra_open"), ("진행 옵션으로", "to_options")) · ("열기" · "열지 않음") | 3 | 남김-기계 | skills/reviewing-brief/SKILL.md:664-710 · skills/spec-review/SKILL.md:551-555 가 「추가 라운드 1회 열기」 · 「진행 옵션으로」 답으로 갈래를 가른다 |
| plugins/spec-distill/scripts/docreview_ask.py:53 | EXTRA_SUMMARY = "재리뷰 상한에 닿았다 — 리뷰를 한 번 더 열지 정한다" | 3 | 줄임 | 질문 문장. 묻는 시점(상한에 닿음)은 엔진이 정하고 글자는 아니다 |
| plugins/spec-distill/scripts/docreview_ask.py:57 | APPROVE_TAIL_HEAD = "승인 선택지 고르면: " | 3 | 줄임 | 질문 재료 꼬리 줄의 머리 글자 |
| plugins/spec-distill/scripts/docreview_ask.py:164 | def fixed_desc_line — 「<라벨> = <평문>」 한 줄 | 4 | 줄임 | 선택지 설명 줄의 꼴 지정 |
| plugins/spec-distill/scripts/docreview_ask.py:172 | def render_material — 「질문 N/M (id) / 본문: / 상태: / 전문: / 선택지: / 고치면 (N자 · 그대로): / 그대로 두면 / 덧줄: / 고르면:」 | 4 | 줄임 | 질문 재료 글의 줄 이름 · 순서 · 개수 틀. 묻는다는 동작은 남고 틀만 뗀다. 소비자는 skill(모델)이라 파서는 못 찾음 |
| plugins/spec-distill/scripts/docreview_ask.py:69 | def length_mark — 공백 접은 글의 글자 수를 재 「N자 · 그대로」 / 「줄인다」 를 붙인다 | 7 | 걷음 | 리뷰어가 쓴 칸(고치면 · 그대로 두면)의 글자 수를 재서 줄이라고 표시한다. 폭은 docreview_config 의 질문 기준 길이(기본 110) |
| plugins/spec-distill/scripts/docreview_ask.py:61 | NO_BUNDLE_HEAD = "질문으로 뜨는 행 없음 — 아래 두 줄은 다음 단계 질문의 본문에 싣는다" | 4 | 줄임 | 묶음이 0 일 때의 머리 줄. 「싣는다」 는 모델에게 한 지시 |
| plugins/spec-distill/scripts/docreview_ask.py:10 | SHORT_WARN_HEAD = "리뷰 경고 %d개: %s" · short_warn_line(:14) | 4 | 줄임 | 질문 상태 줄의 경고 줄. 경고가 있다는 사실(개수 · 이름)은 알림이라 남기고 접는 규칙(×k · 그 밖 N개)만 뗀다 |
| plugins/spec-distill/scripts/docreview_config.py:68 | ASK_WIDTH_DEFAULT = 110 · ASK_WIDTH_ENV · ask_width()(:77) · 값이 틀리면 ConfigInvalid | 4 | 걷음 | 질문 설명 글의 분량 한도(20–500)와 그 환경 변수. 지워도 동작 그대로 |
| plugins/spec-distill/scripts/docreview_advice.py:24 | SUMMARY_WIDTH = 60 · clip()(:166) · render_lines()(:171) 「참고(advisory) N건 — 게이트 질문이 아니고 승인을 막지 않는다 · 전문: …」 + 항목 줄 cap + 「… 외 N건」 | 4 | 줄임 | 끝 참고 목록의 분량 · 모양 지정. 참고 N건이 있다는 사실은 알림으로 남긴다 |
| plugins/spec-distill/scripts/docreview_state.py:2149 | _CHOICE_LABEL = {"pre": {"adopt": "고친다(채택)", "reject": "그대로 둔다(기각)", "hold": "나중에 정한다(보류)"}, "post": {"adopt": "현재 변경 유지(채택)", "reject": "이전 상태로 원복(기각)", …}} | 3 | 모름 | 선택지 이름. 엔진은 adopt · reject · hold 키로 읽지만(:1206 _decide_choices_for) 라벨을 답으로 읽는 skill 이 이 구역 밖(spec-review SKILL.md:592 근처)에 있다. post 의 「원복」 은 동작을 바르게 설명하는 이름이라 가르기 어렵다 |
| plugins/spec-distill/scripts/docreview_state.py:2202 | APPROVE_WITH_OPEN = "열린 지적 %d개를 두고 진행" · NEXT_MODE_GLOSS(:2203) | 3 | 모름 | 승인 선택지 이름. skill 쪽 소비를 이 구역에서 못 찾았다 |
| plugins/spec-distill/scripts/docreview_state.py:2606 | 「다음: … 1단계 — 「추가 라운드 1회 열기」(고른 선택지나 기타 칸에 쓴 말이 승인으로 남는다) 또는 「진행 옵션으로」」(:2608 · :2612 도) | 4 | 줄임 | 게이트 글의 다음 걸음 안내. 선택지 이름 자체는 :54 의 남김-기계 행과 한 몸 |
| plugins/spec-distill/scripts/docreview_state.py:2630 | _ASK_FIXED_KEY — 사후(post) 결정은 선택지마다, 사전(pre)은 「보류」만 고정 설명 키를 붙인다 | 3 | 줄임 | 어느 선택지에 설명을 붙일지 정하는 표 |
| plugins/spec-distill/scripts/docreview_state.py:2524 | def render_gate — 「사람이 읽는 게이트 글(쉬운 말 출력 설계 §3)」 GATE_ROWS 순서: 열린 결정 → 반영 확인 대기 → 막힌 결정 → 고칠 곳 → 질문 | 4 | 줄임 | 게이트 JSON(기계용)과 별개로 사람 글의 줄 순서 · 묶음 제목을 정한다. 게이트 상태 사실은 남고 글 꼴만 뗀다 |
| plugins/spec-distill/scripts/docreview_state.py:2333 | def _first_line — 첫 줄 = 「리뷰 N라운드를 마쳤다 — 열린 지적 N개 …」 상태와 경고 공시 한 문장, 「이상 없음」 / 「경고 없음」 구분 | 4 | 줄임 | 첫 줄 문장 틀. 경고 공시(알림)는 남기고 문장 틀만 뗀다 |
| plugins/spec-distill/scripts/docreview_state.py:2317 | def status_line — 질문 상태 줄: 공시 문장 + 짧은 경고 줄, 없으면 「경고 없음」 / 「이상 없음」 | 4 | 줄임 | 질문 상태 줄 틀 |
| plugins/spec-distill/scripts/docreview_state.py:2354 | def _rg_decide — 「- 요약 (id) / 그대로 두면: / 고치면: / 근거: / 자리: / 대안: 」 줄 틀 | 4 | 줄임 | 결정 한 건의 화면 줄 틀. 코드 주석이 이 틀을 락의 발동 조건이라 적어(「제안 = 수용」 락) 락과 함께 풀어야 한다 |
| plugins/spec-distill/scripts/docreview_state.py:2438 | def _rg_expired · _rg_held_decide(:2457) — 기한 지난 결정 · 보류 결정의 줄 틀 | 4 | 줄임 | 위와 같은 종류의 줄 틀 |
| plugins/spec-distill/scripts/docreview_state.py:2648 | def _ask_notes — 덧줄: 「반대라고 한 결정: …」 · 「고친다를 고를 수 없는 이유」 · 원복이 돌아갈 글 | 4 | 줄임 | 질문 재료의 덧줄 틀. 「고친다를 고를 수 없는 이유」 는 알림이라 사실은 남긴다 |
| plugins/spec-distill/scripts/docreview_state.py:2192 | COUNT_GLOSS — 「재비판이 기각한 지적 %d건」 「버린 지적(drop) %d건」 … 여덟 줄, 「0 은 내지 않는다(쉬운 말 출력 설계 §3 원칙 3)」 | 5 | 걷음 | 회계어를 사람말로 바꾸는 번역표. 지우면 원래 이름이 나가고 코드에 그 대비(:2378, :2553 「원래 이름 그대로 낸다」)가 이미 있다 |
| plugins/spec-distill/scripts/docreview_state.py:2212 | WARN_GLOSS — 경고 원문 정규식 열여덟 행을 「codex 리뷰가 없어 다른 모델의 시각이 빠졌다」 같은 쉬운 문장 + 짧은 이름으로 바꾼다 | 5 | 줄임 | 번역은 걷어도 되지만 경고를 숨기지 않는 규칙(표에 없는 원문은 그대로 낸다 · 같은 사실만 합친다 · :2289 _plain_warns 가 개수를 센다)은 알림이라 남긴다 |
| plugins/spec-distill/scripts/docreview_state.py:2177 | STATE_GLOSS — 「정할 것」 「고치기로 했고 반영 확인을 기다리는 것」 「기한이 지나 막힌 결정」 … 상태 이름의 사람말 | 5 | 걷음 | 번역표. 없으면 원래 이름이 나간다(:2553) |
| plugins/spec-distill/scripts/docreview_state.py:2108 | CATEGORY_GLOSS — category 의 사람말 + category_unglossed 알림 줄(:2378) | 5 | 걷음 | 번역표 |
| plugins/spec-distill/scripts/brief_review_state.py:175 | SHORT_COMPONENT = {"critic": "탐지 리뷰어", "codex": "codex", "verbatim_coverage": "원문 대조", …} · SHORT_STATUS = {"skipped": "건너뜀", "degraded": "일부만", "unavailable": "못 돎"} | 5 | 걷음 | 질문 경고 줄에 싣는 쉬운 말 번역표(「열거 밖 값은 원문 그대로」). 원장 값(기계)은 그대로 |
| plugins/spec-distill/scripts/docreview_state.py:1911 | UNVERIFIED_TEXT = {"critic_dead": "「미검증」 리뷰어(doc-critic)가 결과를 내지 못해 이 라운드는 리뷰되지 않았다", "finalize_incomplete": …} | 6 | 줄임 | 리뷰가 안 돌았다는 사실 공시라 알림. 「미검증」 토큰은 승인 게이트 강제와 묶여 있어(UNVERIFIED_LABEL :1910) 문장만 줄이고 토큰은 남긴다 |
| plugins/spec-distill/scripts/docreview_state.py:1918 | UNROUTED_TEXT = "리뷰를 마치지 못했다 — 이번 라운드의 판정 기록이 없다(finalize 를 거치지 않았다)" | 6 | 줄임 | 위와 같은 사실 공시. 사실은 남고 글자만 줄인다 |
| plugins/spec-distill/scripts/docreview_state.py:2205 | WRITER_TRUST_NOTICE = "리뷰 기록과 그 안의 사용자 말은 이 대화가 직접 쓴다 — … 잡히지 않는다" | 6 | 남김-알림 | 한계 공시(게이트 렌더 셋째 줄 · gate JSON writer_trust_notice · README 한계절이 같은 글). 형식이 아니라 한계를 숨기지 않는 문장 |
| plugins/spec-distill/scripts/docreview_state.py:2162 | _post_kind_notice — 「 — 「채택」은 원복 의무를 관측 없이 종결한다」 | 6 | 남김-알림 | 사후 결정에서 「채택」 뜻을 모르고 고르지 않게 하는 고지 |
| plugins/spec-distill/scripts/seed_edit_screen.py:299 | MULTI_QUESTION = "그대로 둘 곳을 고르세요. 고르지 않은 곳은 되돌립니다. 전부 되돌리려면 기타 칸에 적어 주세요." | 3 | 줄임 | 질문 문장. 「고르지 않은 곳은 되돌린다」 는 동작이라 skill 이 지켜야 하나 문장 글자는 아니다 |
| plugins/spec-distill/scripts/seed_edit_screen.py:320 | "header": "저자 편집", "question": "저자 편집 1곳을 그대로 둘까요?" · :337 header "편집 %d–%d" | 3 | 줄임 | 질문 창 제목 · 질문 문장 |
| plugins/spec-distill/scripts/seed_edit_screen.py:319 | label "그대로 둔다 (권장)" / "되돌린다" · :333 label "%d번 그대로 둔다" + " (권장)" | 3 | 줄임 | 선택지 이름. 답→덩어리 연결은 옵션의 hunk_id 필드가 나르고 라벨은 스크립트가 읽지 않는다. 소비자(intent-sync SKILL.md:968 이후)가 라벨을 읽는지는 끝까지 못 봄 |
| plugins/spec-distill/scripts/seed_edit_screen.py:300 | KEEP_HEAD = "%s · 고친 이유(저자가 댐): " · REVERT_DESC(:301) · keep_desc(:305) | 3 | 줄임 | 선택지 설명 글 + 폭(width)에 맞춰 이유 줄을 「…」 로 줄이는 규칙(REASON_MIN :302) |
| plugins/spec-distill/scripts/seed_edit_screen.py:329 | ordered = [v for v in group if v["recommend"]] + [v for v in group if not v["recommend"]] | 3 | 걷음 | 권장 선택지를 앞에 놓는 순서 규칙 |
| plugins/spec-distill/scripts/seed_edit_screen.py:368 | v["recommend"] = bool(ent["ids"]) and not ent["self"] and all(k == "confirmed" …) and used is not None | 3 | 걷음 | 「(권장)」 을 달지 말지 정하는 규칙(:181 finding_status 의 confirmed 갈래가 근거). 지워도 묻는 동작은 그대로 |
| plugins/spec-distill/scripts/seed_edit_screen.py:32 | RECOMMEND_NOTE = "(권장) 은 저자가 댄 지적을 사용자가 적용하기로 했다는 뜻입니다 — 편집이 그 지적에 맞는지는 아래 문장으로 직접 보세요" | 3 | 걷음 | 「(권장)」 꼬리 설명 문장(:382 에서 화면에 얹는다) |
| plugins/spec-distill/scripts/seed_edit_screen.py:378 | notices: 「리뷰 원장을 읽지 못했다 — 권장을 붙이지 않는다」 · 「쓴 지적 목록을 읽지 못했다 — 권장을 붙이지 않는다」 · 이유 파일 읽기 실패 · 낡음 · 읽지 못한 줄 N개 | 6 | 남김-알림 | 읽지 못한 것을 숨기지 않는 알림. 「권장을 붙이지 않는다」 꼬리는 권장이 없어지면 의미가 없어 그 구절만 뗀다 |
| plugins/spec-distill/scripts/seed_edit_screen.py:264 | def _render — 「N) 기준 a–b → 현재 c–d · 요약 / 고친 이유(저자가 댐): / 뺀 문장: / 더한 문장(자리 옮김): / 문단 나눔 · 공백도 바뀜」 + :381 「저자 편집 N곳 — 달라진 문장만 보입니다」 | 4 | 줄임 | 저자 편집 화면의 줄 틀. 바뀐 문장을 보이는 일(동작)은 남고 줄 머리 말들만 뗀다 |
| plugins/spec-distill/scripts/human_lines.py:19 | PASS_LABELS = {"spec 승인": ("승인 — 계획 담당자에게",), "계획 검토": ("계획대로 구현한다",), "흐름 승인": ("설계 없이 진행",), "걸음 건너뜀": ("건너뛴다", "다시 시도한다")} | 3 | 남김-기계 | human_lines.parse(:126)가 라벨이 이 표 안일 때만 줄을 받고, conductor_ledger.py:1266 _pass_label · 1316 _record_human 이 사람이 고른 라벨과 견준다. 라벨 글자가 바뀌면 줄이 거절된다 |
| plugins/spec-distill/scripts/human_lines.py:28 | RECOMMENDED = "(권장)" · RECOMMENDED_TAILS = ("(권장)", "(Recommended)") · clean_label(:143) | 3 | 남김-기계 | conductor_ledger.py:1303 · 1316 이 clean_label 로 꼬리를 뗀 뒤 PASS_LABELS 와 견준다. 「(Recommended)」 는 Claude Code 기본 꼬리라 devbrew 가 권장 달기를 걷어도 남는다 |
| plugins/spec-distill/scripts/human_lines.py:158 | def starts_with_head — 질문이 「<job> @<rev>」 · 「<job> plan N @<rev>」 머리로 시작해야 그 질문의 답으로 센다 | 3 | 남김-기계 | conductor_ledger.py:1309 · 1282 가 세션 기록에서 답을 찾을 때 질문 머리로 가른다. 질문 문장의 맨 앞 글자가 기계 키 |
| plugins/spec-distill/scripts/human_lines.py:42 | _LINE_RE · render(:139) — 「- spec 승인 · 날짜 · 「라벨」 · 파일@판 · 근거 세션:항목#번호」 지휘 기록 줄 | 6 | 남김-기계 | human_lines.parse / match 가 읽고 conductor_ledger.record --human 이 쓴다. 문서에 박히는 기록 줄 꼴이지 화면 글이 아니다 |
| plugins/spec-distill/scripts/qg_review_state.py:45 | ONE_MORE · RESEND · NO_REVIEW_GO · STOP_EPIC · RETURN_AGAIN · ACCEPT_REBUTTAL · LEAVE_REST · CHOICES = {ASK_FAILED: (…), ASK_UNFIXED: (…), ASK_TWO_MAX: (…)} 선택지 이름 아홉 | 3 | 남김-기계 | qg_review_state.py:207 · 531 · 605-607 · 683 · 746 가 a.answer == ONE_MORE 같은 비교로 갈래를 가르고 record(:683)가 이 목록 밖의 답을 Usage 로 거절한다 |
| plugins/spec-distill/scripts/qg_review_state.py:68 | ASK_FAILED = "지적 목록을 얻지 못함" · ASK_UNFIXED = "고치지 않은 막는 지적" · ASK_WORKER · ASK_TWO_MAX = "두 번까지" 질문 종류 이름 | 3 | 남김-기계 | F.ASK_KINDS 검사(:675)와 질문 정체 키(kind + id). 상태 파일에 박힌다 |
| plugins/spec-distill/scripts/qg_review_state.py:455 | _two_max_text(:455) — 「세는 재리뷰가 상한(%d)에 닿았는데 막는 지적 %d개가 돌아왔다 — 한 번 더 돌려보낼지, 남은 지적을 적고 머지 준비로 갈지」 · :546 _ask_unfixed 「구현 담당자가 고치지 않고 돌아온 막는 지적 %d개 — 다시 돌려보낼지, 반박을 받아들이고 남긴 지적으로 적을지」 | 3 | 줄임 | 질문 문장(상태 파일 Ask.text 에 저장). 묻는 시점은 상태 기계가 정하고 글자는 기계가 읽지 않는다 |
| plugins/spec-distill/scripts/qg_review_state.py:78 | RECOMMENDED_TAIL = "(권장)" · :679 value.endswith(RECOMMENDED_TAIL) → Usage 「답 값에서 「(권장)」 꼬리를 떼고 적는다」 | 3 | 줄임 | (권장) 꼬리를 쓰는 동안만 필요한 입력 검사. 라벨이 CHOICES 안인지 보는 검사(:683)는 남김-기계라 그대로 둔다 |
| plugins/spec-distill/scripts/check_verbatim_coverage.py:448 | 「컨텍스트 쌓기를 닫은 답 …이 고른 선택지로 기록되지 않았다 — 마무리 단계(finishing Step A.5)가 그 질문을 선택지로 다시 묻는다」 | 3 | 남김-기계 | 상태 원장의 source: chosen / verbatim 값으로 가르는 L3 검사(:36-40). 사용자가 닫는 답이 선택지로 기록됐는지가 기계 판정이다 |
| plugins/spec-distill/scripts/render_disposition.py:36 | disposition_lines — 「**처분:** 수용 N · 기각 N · 억제 N · 흡수 N · 미판정 N (미판정은 차단)」 · 「**배관 손실:** … (실행 차단: 예/아니오)」 · 「↳ 억제=규칙이 자른 것 · 흡수=같은 것끼리 합친 것 …」 | 4 | 줄임 | 소비자들이 공유하는 세 줄 렌더. 숫자 · 차단 여부는 알림이라 남기고 줄 머리 · 풀이 줄의 말투 틀만 뗀다. 풀이 줄은 「낱말 설명」 이라 걷어도 되나 코드 주석이 이 줄 위치를 락으로 묶었다 |
| plugins/spec-distill/scripts/check_bundle_coverage.py:846 | def render — 「번호 대조: 빠진 번호 N개 · 얕은 답 N개 · 받드는 에픽 없는 발화 N개 …」 + 번호별 줄 | 4 | 남김-알림 | 빠진 번호를 숨기지 않는 사실 줄(개수 · 번호). 모양 지정이라기보다 결과 보고 |
| plugins/spec-distill/scripts/check_bundle_coverage.py:787 | def render_impl — 「구현 대조: 경고 N개 …」 + 「빠짐은 머지 전에 고치거나 사용자가 미룸으로 옮긴다(설계문서 `## 미룸` 표).」 + 「(받는 곳 규칙: …)」 | 4 | 줄임 | 경고 개수는 알림이라 남기고 안내 한 문장(미룸으로 옮긴다 · 받는 곳 규칙)만 뗀다. render_plan(:675)은 사실 한 줄이라 세지 않는다 |
| plugins/spec-distill/scripts/roadmap_status.py:57 | NOTICE = "머지됨은 PR 상태로 판정한다(지휘자가 채운 PR 캐시) — 캐시가 없으면 … 틈이 남는다 …" 문단 길이 고정 안내 | 6 | 남김-알림 | 머지 판정의 한계(빠지는 틈)를 알리는 고정 문단. 형식 지정이 아니라 확인 못 한 것의 공시. :1458 render 머리줄이 이것을 모든 출력 맨 앞에 싣는다 |
| plugins/spec-distill/scripts/roadmap_status.py:1458 | def render — 「로드맵 상태 — 블록 N개 · 경고 N개 · 정보 N개 · 검사 불가 N개 (사본: … · 읽은 트리: … · 받은 시각: …)」 + 블록 줄 | 4 | 남김-알림 | 사실 줄(개수 · 상태)이라 세지 않는 쪽이지만 머리줄 꼴이 길어 한 행으로 적는다. 검사 불가 개수는 숨기지 않는다 |
| plugins/spec-distill/scripts/control_plane.py:388 | def show_text — 지도: 「<id> <제목> — <단계> · <이유> ← 기다림: …」 + 경고 · 정보 · PR · 원장 읽기 불가 줄 + :336 「권장 %d(%s — 상한이 아니다, 사용자가 늘린다)」 | 4 | 줄임 | 상태 지도 화면 틀. 사실 줄이 대부분이라 꼴만 뗀다. :336 의 「권장」 은 동시 작업 권장 수이고 선택지의 「(권장)」 꼬리와 다르다 |
| plugins/spec-distill/scripts/conductor_status.py:813 | def render_view — 현황 화면 「다른 로드맵과 닿는 것 (계산 …)」 + 내 글 · 남의 글 줄 · NO_STATUS(:56) 「STATUS 없음 — conductor_status.py sync 를 돌린다」 | 4 | 줄임 | 현황 화면 틀. 계산한 자료를 글로 옮길 뿐이라 사실 줄 위주 |
| plugins/spec-distill/scripts/conductor_status.py:83 | def render_status — STATUS.md 꼴: 「# STATUS — 제목 / 로드맵: / 계산: … · 기준 커밋 · 지휘 세션 / ## 에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침」 | 4 | 남김-기계 | parse_status(:91)가 같은 꼴을 읽는다(꼴이 다르면 StatusError). 파일 형식이지 화면 글이 아니다 |
| plugins/spec-distill/scripts/conductor_note.py:75 | def parse — 리더 자리 글: 절 이름 · 차례 고정, 절마다 `- ` 줄 하나 이상(없으면 「- 없음」), 머리 절 세 줄(적은 때 · 세션 · 터미널) | 7 | 남김-기계 | 모델이 쓴 자리 글의 칸 채움 검사지만 conductor_note.read_head · 지휘 이어받기가 이 꼴로 읽는다. 읽는 곳 호출부는 이 구역에서 일부만 봄 |
| plugins/spec-distill/scripts/check_seed.py:1 | 게이트 docstring · gate(:124) — seed 본문은 「산문 문단만」: 비어 있지 않음(check 0) + seed_body.parse_seed 모양 검사. 「슬롯 존재 검사를 두지 않는다」 | 7 | 모름 | 모델이 쓴 seed 의 모양을 거부하는 장치(제목 · 목록 · 표 · 링크 거부). 하류(seed_provenance 의 문장 대조 · audit 확인 표시)가 이 문법으로 읽는 부분은 남김-기계이고 「목록 · 표 금지」 자체는 글쓰기 규칙이라 걷음 후보. 둘이 한 문법 함수에 섞여 가르기 어렵다 |
| plugins/spec-distill/scripts/seed_body.py:148 | def line_problem — 줄 머리가 산문이 아니다 · 들여 쓴 코드 블록 · URL · char_ref · bare_domain · 링크 · 태그 · HTML 문법 · 정본이 아닌 확인 표시 · 보이지 않는 글자 | 7 | 모름 | 위와 같은 문법. URL · 보이지 않는 글자 · 확인 표시 거부는 보안 · 출처 무결성(docstring 「링크가 권위로 읽혀 하류를 끌고 가는 것」), 제목 · 목록 · 표 · 인용 거부는 글 모양. 같은 함수에 섞임 |
| plugins/spec-distill/scripts/seed_body.py:132 | _starts_as_prose — 목록(`1.` · `1)` · `*`/`_` 뒤 공백) · 제목 · 인용 · 표 · setext 로 시작하는 줄 거부 「목록을 받지 않는 이유: 목록은 문단을 항목 양식으로 바꾼다」 | 7 | 걷음 | 목록 · 제목 금지는 글 모양 지시다. 다만 seed_provenance 가 같은 파서로 문장을 가르므로 허용 문법을 넓히는 쪽으로 풀어야 한다 |
| plugins/spec-distill/scripts/seed_body.py:230 | def parse_seed — 빈 줄로 나뉜 문단 · frontmatter 는 `키: 값` 줄만 | 7 | 남김-기계 | check_seed · seed_provenance.marks/classify 가 모두 이 함수로 읽는다 |
| plugins/spec-distill/scripts/seed_provenance.py:68 | SENT_SPLIT_RE · marks — 「(사용자 확인)」 표시 문장이 audit `## 2` 의 「고름」 풀이 문장과 글자 그대로 같은지 대조, 다르면 rc 1(--fix 가 표시를 뗀다) | 7 | 남김-기계 | 글쓰기 규칙이 아니라 사용자 확인 표시의 무결성 검사. seed_edit_screen · check_seed 가 읽는다 |
| plugins/spec-distill/scripts/check_brief.py:1 | gate(:1785) — brief 구조 게이트: SECTIONS 필수 절(find_missing_sections :170), frontmatter 키(frontmatter_errors :1744), 항목 필드 id · source · status · statement · evidence(:388), 앵커 · 결정 줄 · 원문 번호 대조 | 7 | 남김-기계 | 로드맵(brief_body · roadmap_model)이 같은 문법으로 brief 를 읽는 구조 검사. 칸 존재 · 줄 머리 꼴이라 스크립트가 읽을 수 있는 형식 |
| plugins/spec-distill/scripts/check_brief.py:1349 | resolved_decision_failures — §3 해결 결정은 `— 해결: <한 줄>` 로 해결 내용을 싣는다(RESOLVED_BODY_RE :1302), §0 상태 자리는 `[열림]` 또는 `[해결 ⟨S<n>⟩] — <내용>` | 7 | 남김-기계 | 줄 머리 · 앵커를 brief_body.decision_entries(로드맵)가 읽는다. 「한 줄」 은 글자 수가 아니라 줄 머리 꼴 |
| plugins/spec-distill/scripts/check_brief.py:884 | tried_discarded_ok — §5 기각 항목 0건이면 명시 N/A sentinel 이 없으면 실패 | 7 | 모름 | 「기각이 없다」 를 말로 적게 하는 칸 채움 요구. 스크립트가 sentinel 을 읽는 건 맞으나 (통과 의례) 모델 글 습관을 강제하는 쪽이라 가르기 어렵다 |
| plugins/spec-distill/scripts/check_brief.py:1127 | research_link_missing · research_link_targets_missing · research_backref_missing · landscape_unkeyed(:746) · landscape_irrelevant_bulleted(:845) · attribution_block_missing(:858) · budget_mapper_failures(:1641) · saturation_failures(:1671) | 7 | 모름 | 항목마다 결정 연결 · 출처키 · 불릿 · 절 머리가 있는지 세는 검사들. 일부는 하류 파서가 쓰는 연결이고 일부는 「이렇게 써라」 에 가까워 개별 판정이 이 구역 읽기로는 어렵다 |
| plugins/spec-distill/scripts/skepticism.py:73 | skepticism_malformed — verdict 항목은 유효 토큰(kept · refined · switched · deferred) + statement 10자 이상 + ST<N> 참조(:85 `len(stripped) >= 10` · 「statement<10c」) | 7 | 걷음 | 모델이 쓴 기각 항목의 글자 수 하한. 토큰 · ST 참조는 bijection A(:98)가 읽는 키라 남기고 「10자」 하한만 글쓰기 규칙이다 |
| plugins/spec-distill/scripts/skepticism.py:50 | review_record_malformed — 「검토 — steelman 0건」 기록은 네 낱말(검토한 방향 · 전제 · trigger 후보 · 기각 이유)을 모두 담아야 한다(REVIEW_RECORD_TOKENS :39) | 7 | 걷음 | 필수 낱말 요구. 닫힘 판정(skepticism_closure_ok :60)이 이 기록을 읽지만 낱말 포함 자체는 글 습관 강제. 가르기 애매하나 근거 없이 남기지 않는다 |
| plugins/spec-distill/scripts/check_seed.py:104 | cut_table_problems — audit 의 「## seed 에서 덜어 낸 것」 표는 헤더 「\| 항목 \| 기준 \| 원문 위치 \| 되살림 \|」 고정, 행 칸 수 · 구분줄 검사 | 7 | 남김-기계 | seed_review_log.check_drops · seed_provenance 가 표를 읽는다. 기계가 읽는 표 |
| plugins/spec-distill/scripts/check_seed.py:83 | structure_problem · missing_heading_problems(:94) — audit 은 템플릿 제목 순서 · 중복 없음 · `## 1. 원문` | 7 | 남김-기계 | section_body · heading_structure 를 seed_provenance · build_seed_inline_blob 이 같은 파서로 읽는다 |
| plugins/spec-distill/scripts/check_verbatim_coverage.py:16 | L1–L5 — payload §6 이 state `user_statements` 를 글자 그대로(정규화 N1–N5) 포함하는지 · 첫 칸 라벨 · 표시(☑ chosen ↔ 🗣 verbatim) | 7 | 남김-기계 | 사용자 원문 보존 무결성 검사. 글 모양 규칙이 아니라 원문을 건드리지 않았다는 증명 |
| plugins/spec-distill/scripts/check_bundle_coverage.py:514 | def check — 설계문서 `## 번호 대조` 표가 원문 번호를 모두 덮는지, 「기각」 행의 에픽 번호가 로드맵에 있는지, 「바꿈」 · 「넘김」 행에 근거가 있는지(ORIGIN_SHALLOW :54) | 7 | 남김-기계 | 로드맵이 번호 문법으로 읽는 표. 「얕은 답」 은 칸이 비었는지를 센다(글자 수가 아님). 종료 코드는 안 바꾸는 경고 |
| plugins/spec-distill/scripts/team_rules.py:210 | check_files — team 규칙 파일의 줄 머리 `- [` · 표지(MARKERS)로 나눈 칸 검사 · 승격 후보 | 7 | 남김-기계 | 같은 모듈이 줄을 읽어 승격 후보를 낸다. 규칙 줄 형식 |
| plugins/spec-distill/scripts/team_check.py:210 | check_tree — team 나무(로드맵 · 역할 문서 · 과제 폴더 · 원자료 사본)의 파일 · 머리말 검사 | 7 | 남김-기계 | 폴더 · 머리말 구조 검사. 글 모양과 무관 |
| plugins/spec-distill/scripts/human_lines.py:307 | def shape — 「꼴 판정」: 줄이 정해진 정규식(_LINE_RE)에 맞고 라벨 · 파일 이름 · 관문 이름이 맞는지 | 7 | 남김-기계 | 기록 줄 꼴 검사(스크립트가 쓴 줄을 읽는다). 모델 글의 모양이 아니다 |

## 파일마다 한 줄 (파일 이름 · 하는 일 · 해당 자리 수)

- adjudication.py · subagent 발견의 처분 회계(수용 · 기각 · 보류 계수) · 0
- branch_tip.py · 대조 · 리뷰할 브랜치 끝 고르기 · 0
- brief_body.py · brief 를 읽는 허용 문법(줄 나눔 · 절 경계 · 앵커 · 결정 줄) · 0
- brief_review_state.py · brief 리뷰 degrade 원장 · 1
- build_brief_bundle.py · 문서 리뷰 엔진 한 라운드의 brief 번들 조립 · 0
- build_seed_inline_blob.py · seed 리뷰 번들 조립 · 0
- check_brief.py · brief 구조 게이트(절 · frontmatter · 앵커 · 결정 줄) · 4
- check_bundle_coverage.py · 에픽 묶음 · brief 번호와 설계문서 번호 대조표 맞춤 · 3
- check_deps.py · 의존 목록 읽고 판 재기 · 0
- check_seed.py · intent-seed 게이트(본문 모양 · audit 구조) · 3
- check_verbatim_coverage.py · payload/audit §6 사용자 원문 완전성 검사 · 2
- clear_critic_outputs.sh · 직전 라운드 critic 출력 비우기 · 0
- codex_findings_to_yaml.py · codex JSONL 을 finding YAML 로 바꾸기 · 1
- codex_jsonl.py · codex JSONL 에서 마지막 agent_message 뽑기 · 0
- codex_prompt_common.py · codex 프롬프트 빌더 공통(stdout 가드 · P21 로더) · 0
- codex-killswitch.conf · codex 끄기 설정 파일 · 0
- compute-test-scope-candidates.sh · 차등 테스트 후보 바닥 계산 · 0
- conductor_branch.py · 지휘자 상태 브랜치 이름 · 쓰기 판정 · 읽기 · 0
- conductor_ledger.py · 지휘자 쓰기 · 자원 · 기록 절 · 사람 줄 record · 2
- conductor_note.py · 리더 자리 글 쓰기 · 읽기 · 꼴 검사 · 1
- conductor_state.py · 지휘자 기계 상태 형식 · 읽기 · 원자 쓰기 · 0
- conductor_status.py · 지휘자 현황(STATUS) 꼴 · 계산 · sync · 화면 · 2
- conductor_sync.py · 지휘 걸음 1(맞추기) 명령 하나로 돌기 · 0
- conductor_toc.py · 지휘 지시서 차례에서 걸음 표 읽기 · 0
- control_plane.py · 로드맵 상태 상태줄 · 지도 · 작업 목록 화면 · 1
- detect_codex.sh · codex CLI 가용성 YAML 내기 · 0
- diff-test-results.py · 기준선 × HEAD 테스트 결과 짝짓기 · 0
- docreview_advice.py · must-catch 와 참고(advisory) 가르기 · 참고 목록 렌더 · 1
- docreview_anchor.py · 헤딩 단위 앵커 도구 · 0
- docreview_ask.py · 리뷰 뒤 질문 재료(선택지 · 설명 · 틀) 만들기 · 10
- docreview_config.py · 엔진 값(탐지 수 · 상한 · 폭) 해석 · 1
- docreview_route.py · critic · codex · recritic 원장 합쳐 최종 처분 확정 · 0
- docreview_state.py · 문서 리뷰 엔진 라운드 원장 · 게이트 글 · 질문 재료 · 18
- entry_preflight.py · 진입 skill 사전 검사(공통 지침 글 + 감시줄 + 끄기 변수 줄) · 6
- gc_common.py · TTL-GC 공통 조각 · 0
- gh_repo.py · gh 부르는 한 곳 · 0
- hook_common.py · 스크립트 공용 조각(_yaml_scalar) · 0
- human_lines.py · 사람 줄(spec 승인 등) 꼴 · 통과 라벨 · 대조 판정 · 5
- interview_state.py · 컨텍스트 쌓기 상태 파일 진입 판정 · 이월 · 0
- job_guard.py · 과제 브랜치의 지킬 파일 검사 · 0
- job_results.py · team 결과 대조 · 받음 줄 · 낡음 판정 · 0
- leader_seat.py · 리더 자리: 규칙 사본 · 남의 고침 확인 · 대기 줄 · 0
- ledger_marker.py · 리뷰 원장 동시 리뷰 표지 · 0
- ledger_sweep.py · 리뷰 진입 때 원장 정리 · 0
- legacy_names.py · 새 · 옛 글자 대응표 · 0
- merge_check.py · 머지 전 스위트 대조 · 1
- merged_pr_range.py · 머지된 PR 의 커밋 범위 확인 · 0
- model_tier.py · 등급 이름을 모델 · 추론 강도로 바꾸기 · 0
- nofollow_write.py · 링크를 따르지 않는 파일 쓰기 · 0
- plugin_tag.py · 실행 스크립트의 플러그인 이름 내기 · 0
- prompt-preamble.md · codex 프롬프트 공통 P21 untrusted-data 절(하위 agent 용) · 0
- qg_review_archive.py · qg 리뷰 보관 폴더 읽어 결과 가리기 · 0
- qg_review_file.py · qg 리뷰 상태 파일 꼴 · 읽기 · 쓰기 · 0
- qg_review_state.py · qg 리뷰 상태 명령 일곱(open · send · back · record · next · gate · render) · 6
- raw_source.py · 원자료(framing 기록) 찾기 · 결과물 첫 칸 글 · 0
- render_disposition.py · 처분 세 줄 공유 렌더 · 1
- repo_defaults.py · 설정 해결자(로드맵 · 레포 · 사용자 · 기본값 합치기) · 0
- resolve-baseline.sh · 공유 baseline 해석 · 0
- review_entry.py · spec-review 진입 검사(은퇴 스위치 공시) · 0
- review_intents.py · 통합 리뷰 묶음 intents.md 만들기 · 0
- roadmap_draft_entry.py · roadmap-draft 진입 검사 판결 줄 · 0
- roadmap_model.py · 번호 문법 · 로드맵 해석 · 0
- roadmap_render.py · 분해안 표 · 로드맵 블록 · 묶음 글 만들기 · 1
- roadmap_status.py · 로드맵과 git 읽어 에픽 단계 · 경고 내기 · 2
- roadmap_write.py · 분해안으로 로드맵 · 묶음 쓰고 검증 · 0
- run_docreview_codex_reviewer.sh · 문서 리뷰 codex 공동 리뷰어 실행 · 0
- run-test-selection.sh · 테스트 러너 어댑터 표 · 0
- runner_common.sh · codex 러너 공통 사본 · 0
- section6.py · brief §6 절 경계 한 곳 · 0
- seed_body.py · seed 본문 문법(산문 문단만 허용 목록) · 3
- seed_edit_diff.py · 저자 편집 덩어리 diff · 0
- seed_edit_screen.py · 저자 편집 화면 · 질문(선택지 · 권장) 조립 · 9
- seed_provenance.py · seed 문장 출처 · 확인 표시 대조 · 1
- seed_review_log.py · seed 리뷰 audit 기록 읽고 쓰기 · 0
- session_record.py · 세션 기록에서 질문 창 답 읽기 · 0
- skepticism.py · brief §5 skepticism 검사 · 2
- spec_review_bundle.py · spec-review --bundle 확인 · 번호 대조 · 0
- start_bundle.py · 일꾼 시작 묶음 내기 · 0
- state_path.py · 상태 경로 도우미 · 0
- suite_lock.py · 공유 스위트 잠금 · 0
- team_check.py · team 나무 검사 · 1
- team_files.py · team 틀 위치와 과제 파일 글 만들기 · 읽기 · 0
- team_layout.py · team 형식 이름 · 경로 한 곳 · 0
- team_rules.py · team 규칙 파일 줄 읽기 · 검사 · 승격 후보 · 1
- team_status.py · team 로드맵 읽기 쪽 · 0
- team_write.py · team 형식 생성기 몸 · 1
- walk_table.py · 걸음표 읽기 · 검사 · 다음 걸음 · 0
- workflow_superpowers.py · superpowers 계획 · 구현 원장 꼴 읽기 · 0

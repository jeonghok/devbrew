# group-3 — 수정 PR 정답 사례 판정

## fix #345 — 쓸 수 있음
- 원래 PR: #323 · 머지 커밋 607ac54e2bbcac94301566299d829ac9454ba20b · 범위 f6c2ddb3d5e609c8d614f4c0c64a696cb5bccf0d..5c3a348eacff1196b92df7a546788e36c8e4d310 · 바뀐 파일 157
- 드러난 길: 나중 리뷰 — 수정 PR 본문 「PR #323 의 머지 뒤 리뷰(막는 지적 8)」 표
- 덧붙임: #345 는 여러 PR(#287 · #288 · #299 · #301 · #303 · #323 · #332 · #335 · #339)의 지적을 함께 고친 묶음이다. 들인 PR 을 확인한 #323 의 결함 둘만 적는다(힌트 #323 과 같음). 나머지 묶음(측정 도구 문서 · 의도 싱크 글 · 옛 이름 되받기 · worktree 지우기 등)은 따지지 않았다.
### 결함 1
- 파일: plugins/spec-distill/scripts/roadmap_draft_entry.py
- 자리: `outside_two_sections` 안의 `kept`, 73–80행
- 무엇이 틀렸나: 상태 파일에서 두 절(분해안 · 생성 기록)을 뗀 나머지를 커밋본과 작업 트리본 사이에서 글자 그대로 견준다. 줄바꿈 꼴(CRLF)과 절 끝 빈 줄까지 견주므로, CRLF 로 커밋된 상태 파일이거나 마지막 절 뒤에 `## 분해안` 을 빈 줄 없이 덧붙이면 다른 절이 바뀌지 않았는데도 「두 절 밖 변경」 으로 보고 로드맵 잡기 진입을 거짓으로 멈춘다.
- 들인 줄: `        for title, body in sections(text):` · `            bodies[title] = bodies.get(title, "") + "\n".join(body) + "\x00"`
- 고친 근거: a396162dc9dbf056deb7f70069a8cff1ed056730 — plugins/spec-distill/scripts/roadmap_draft_entry.py:73–85
- 확신: 높음
### 결함 2
- 파일: plugins/spec-distill/scripts/roadmap_draft_entry.py
- 자리: `run`, 189행
- 무엇이 틀렸나: 커밋된 상태 파일이 작업 트리에서 지워진 경우 두 절 비교를 아예 건너뛰어, 커밋 뒤 변경이 있는데도 진입이 OK 를 낸다(두 절 밖 변경이면 멈춰야 하는 규칙을 빠져나간다).
- 들인 줄: `    if state_status != "never" and os.path.isfile(state):`
- 고친 근거: 9a1c268f0fba49ac5a5703bb02e77a19ce834fea — plugins/spec-distill/scripts/roadmap_draft_entry.py:193–195
- 확신: 높음

## fix #344 — 쓸 수 있음
- 원래 PR: #212 · 머지 커밋 b9338cceecc2a710425ae51566261a654f936016 · 범위 823eff29642f1ad3a6d2acc1a15feddf306136cd..8f43dfdb4b27ca9064d2de75d92dfa20bcfc9006 · 바뀐 파일 21
- 드러난 길: 쓰다가 — 사용자가 다른 레포에서 9.3.2 로 로드맵 잡기를 써 보다 「brief 에서 줄을 찾지 못한 번호」 로 멈춤(2026-11-26, 수정 PR 본문)
### 결함 1
- 파일: plugins/spec-distill/scripts/roadmap_render.py
- 자리: 모듈 상수 `RC_LINE_RE` · `ST_LINE_RE` 26–27행, `index_brief` 204행(§5 줄 찾기 219–224행), `bundle_parts` 의 `missing` 267행
- 무엇이 틀렸나: brief §5 에서 RC · ST 번호의 줄을 `RC<n> (` · ` — ST<n> — ` 꼴 줄에서만, 줄마다 첫 번호 하나만 찾는다. 그런데 배정할 번호를 세는 쪽(`roadmap_model.brief_universe`)은 §5 어디에 나온 `RC<n>` · `ST<n>` 이든 센다. 그래서 줄 끝 결정 연결(`[RC11 → OQ17]`)이나 본문 인용으로만 실린 번호는 분해안에 배정하라고 요구받고, 배정하면 묶음 생성이 「brief 에서 줄을 찾지 못한 번호」 로 멈춘다. 이 꼴은 같은 시점 플러그인의 brief 규약(finishing.md · SKILL.md 의 결정 연결)이 만드는 꼴이다.
- 들인 줄: `RC_LINE_RE = re.compile(r"(RC\d+) \(")` · `    missing = [t for t in ids if not _is_s(t) and t not in idx.lines and t not in idx.k_lines]`
- 고친 근거: 07850015edede254f4da23cac8e5481abe80d4f5 — plugins/spec-distill/scripts/roadmap_render.py(`index_brief` · `bundle_parts`, 옛 RC_LINE_RE · ST_LINE_RE 삭제), plugins/spec-distill/scripts/roadmap_model.py:588–611(`section5_lines` · `brief_universe`)
- 확신: 중간 — 세는 쪽 `brief_universe` 의 `set(RC_RE.findall(s5))` 는 #212 이전(#202 · #210)부터 roadmap_model.py 에 있었고 #212 diff 에는 없다. #212 diff 에서는 좁은 줄 찾기 식과 못 찾으면 멈추는 검사가 보이지만, 어긋남을 알아채려면 diff 밖의 `brief_universe` 와 brief 규약을 견줘야 한다.

## fix #330 — 쓸 수 있음
- 원래 PR: #283 · 머지 커밋 e795bc864bf948c3371dd834ff1d423f5aa0cf56 · 범위 cb485986a7fcb3bf26f3e7e5e6d2d4d4ad236595..324b9797527c5bb699a900f04bf35acf88a89421 · 바뀐 파일 76
- 드러난 길: 나중 리뷰 — 로드맵 「지휘 맥락 경제」 머지된 PR 들에 뒤늦게 건 품질 게이트 리뷰의 PR #283 지적(수정 PR 본문 표)
- 덧붙임: #330 이 다룬 다른 둘은 쓰지 않는다 — 개인정보 잠금(PR #305 지적)은 테스트 픽스처 락만의 손질이고, 자기 승인 구멍(PR #314 지적, 힌트 #314)은 막지 않고 드러내기만 해서 그 자리를 고치지 않았다.
### 결함 1
- 파일: plugins/spec-distill/scripts/team_check.py
- 자리: `check_tree` 의 「8. 옮긴 구간이 출처와 바이트가 같다」, 220–228행
- 무엇이 틀렸나: 원자료 사본의 구간마다 머리에 적힌 출처 경로 · 커밋을 그대로 믿고 그 커밋의 그 파일과 바이트만 견준다. 출처가 로드맵 `source_brief` · 그 audit · framing audit 중 하나인지 보지 않으므로, 아무 파일(같은 브랜치에 커밋한 가짜 파일 포함)을 출처로 적고 그 바이트를 옮기면 위조된 원자료가 검사를 통과한다.
- 들인 줄: `        blob = show(top, s.commit, s.source)` · `        elif b"".join(F.byte_lines(blob)[s.first - 1:s.last]) != s.body:`
- 고친 근거: 456203e7fde383dedc21be612b7e05da1e55cc48 — plugins/spec-distill/scripts/team_check.py:70–97 · 266–272(출처 허용 목록), 후속 43b5f0efd5edb4361743b3aed746e20c1da75184 · 23ce337cdf74490d5e7f054eaab026dfae921b0f(조상 아닌 출처 커밋 · 빈 source_brief)
- 확신: 높음

## fix #327 — 쓸 수 있음
- 원래 PR: #324 · 머지 커밋 f6c2ddb3d5e609c8d614f4c0c64a696cb5bccf0d · 범위 350a9f6633fd873f2e426cdf6ff0f7b2dec4f810..2928cd11ab71121004fcc46166691d5f28f3c829 · 바뀐 파일 20
- 드러난 길: 나중 리뷰 — PR #324 머지 뒤 품질 게이트의 선택 지적 셋(merge_check.py 217 · 222 · 245/248, 고친 커밋 메시지)
- 덧붙임: #327 의 나머지는 대부분 테스트만의 손질(로캘 · PATH · validate 키)이다. 제품 결함인 codex 결과 파서의 `sys.stdin.read()` 로캘 의존은 줄이 #119 의 사본 합치기(옮김)로 blame 되어 들인 PR 이 하나로 정해지지 않아 넣지 않았다.
### 결함 1
- 파일: plugins/spec-distill/scripts/merge_check.py
- 자리: `tmp_candidates` 217–219행 · `outside_git` 222–229행 · `side_tmps` 232–255행
- 무엇이 틀렸나: 테스트 임시 폴더 자리를 고를 때 git 작업 트리 밖인지를 `git rev-parse --is-inside-work-tree` 출력이 `true` 가 아니면 모두 「밖」 으로 친다. 그래서 git 이 다른 까닭으로 실패하거나 `.git` 폴더 안(답 `false`)이어도 밖으로 판정해 열린 쪽으로 떨어진다. 또 `tempfile.gettempdir()` 가 OSError 를 내면 후보 목록을 만들다 전체가 내부 오류로 끝나고, 후보에서 폴더를 만들지 못한 까닭은 버려진 채 대체 길로 간다.
- 들인 줄: `    return p.stdout.strip() != "true"` · `    return [tempfile.gettempdir(), "/tmp", "/var/tmp"]`
- 고친 근거: 017706422e0c59efc676cae95707c59b3ecd9a4f — plugins/spec-distill/scripts/merge_check.py:217–286, 후속 d57e85fdef1e6f29b65d8af0fa2b162c0de412f4(두 줄 오류의 「레포 아님」 판정)
- 확신: 높음

## fix #270 — 쓸 수 없음
- 이유: 고친 것이 전수 검사 테스트(`shared/tests/ask_recommendation.py`)와 그 픽스처의 빈틈이다 — 테스트만의 손질. 나머지 하나는 project-init SKILL.md 에 비움 이유 문장을 더한 지침 바꾸기다.

## fix #264 — 쓸 수 없음
- 이유: 추천 표시를 「첫 자리 + (권장)」 한 규칙으로 맞추는 지침 · 규약 바꾸기와 새 전수 검사(새 기능)다. relay-checker 대조 변경도 새 규칙에 맞춘 것이라 앞선 PR 이 들인 잘못된 동작을 고친 것이 아니다.

## fix #263 — 쓸 수 있음
- 원래 PR: #222 · 머지 커밋 e1121661b6dfc5f265bc0fc7af9e86bca0de8371 · 범위 529d4258f69222a2a7a6bbde56fcfc2b67762e10..3bb220e92372ccde5d2beb87c66d0569c5f711a3 · 바뀐 파일 34
- 드러난 길: 나중 리뷰 — 로드맵 전체 범위 qg(7afca58f..92eb2ece)의 막는 지적(수정 PR 본문 「roadmap_status.py:351 — merge-base 오류가 「설계 중」」)
- 덧붙임: #263 은 범위 qg 가 여러 PR 에 걸쳐 낸 지적 열 남짓을 함께 고쳤다. 힌트 #216 과 달리 확인한 결함은 PR 마다 갈린다. 여기에는 #222 의 결함 하나를 적는다. 같은 PR 의 다른 결함 하나도 쓸 수 있어 보인다 — 로드맵 쓰기 `_atomic` 이 `os.write` 의 돌려준 값을 보지 않아 짧은 쓰기를 다 쓴 것으로 바꿔 놓는 결함(들인 PR #212, 들인 줄 `        os.write(fd, data)`, 8f43dfdb… 의 roadmap_write.py:80, 고친 커밋 917142ea99b37ee3b61fd555524544a96d321f6a). 다른 지적(후보 이름 셸 인젝션 · seed 게이트 · docreview 계수 줄 등)의 들인 PR 은 따지지 않았다.
### 결함 1
- 파일: plugins/spec-distill/scripts/roadmap_status.py
- 자리: `Git.merge_base` 137–139행 · `progress` 289–296행
- 무엇이 틀렸나: `merge_base` 가 공통 조상이 정말 없는 경우(rc 1)와 git 오류(rc 128 · 얕은 클론 · 없는 객체)를 똑같이 None 으로 돌려주고 실패로 세지 않는다. `progress` 는 None 을 「갈라진 곳을 못 찾았다」 로 읽어 이미 계획 · 구현에 간 에픽을 「설계 중」 · 종료 코드 0 으로 보인다 — 읽지 못한 것이 「아직 안 함」 으로 떨어진다.
- 들인 줄: `        return out.strip() if rc == 0 and out.strip() else None` · `        return "설계 중", "spec 있음 · 기본 브랜치와 갈라진 곳을 못 찾았다", specs, []`
- 고친 근거: e3c98fb8ae34a5a1624044bc541e7b68bd1687f7 — plugins/spec-distill/scripts/roadmap_status.py:178–190 · 359–362
- 확신: 높음

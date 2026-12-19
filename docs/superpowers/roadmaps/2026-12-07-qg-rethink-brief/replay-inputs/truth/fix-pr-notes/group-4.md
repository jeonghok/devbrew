# group-4 — 수정 PR 정답 사례 판정

공통 메모
- #259 · #260 · #261 · #262 는 한 묶음의 수리 PR 이다 — 로드맵 전체 qg(범위 7afca58f..92eb2ece)가 낸 막는 지적을 덩어리 다섯으로 나눠 고쳤다(설계 `docs/superpowers/specs/2026-10-25-qg-range-repairs-design.md`). 그래서 드러난 길은 넷 모두 「나중 리뷰」다. 아래 원래 PR(#226 · #244 · #251) 셋 다 그 범위 안에 있음을 `merge-base --is-ancestor` 로 확인했다.
- 힌트가 틀린 곳: #262(힌트 #261)와 #233(힌트 #232)은 PR 브랜치가 앞 PR 머지 전 main 에서 갈라져 `M^1..M^2` diff 에 앞 PR 이 거꾸로 들어간 탓이다. #260(힌트 #259)도 형제 수리 PR 이다 — 실제 원래 PR 은 #226.
- 한 수정 PR 이 여러 PR 에서 온 결함을 고친 경우, 들인 PR 이 하나로 정해지고 diff 에서 보이는 결함만 골라 그 PR 하나로 적었다. 같은 원래 PR 이 두 번 나온다: #251(fix #259 · #261), #226(fix #260 · #245).

## fix #262 — 쓸 수 있음
- 원래 PR: #244 · 머지 커밋 c98bd386753a2881548d1d616ac77a804b61b86a · 범위 94205630dff953c4823b23c8142600518a70188e..76e532466142397df7dfae4911f9c63eeb0548d1 · 바뀐 파일 49
- 드러난 길: 나중 리뷰 — 로드맵 전체 qg 의 막는 지적 `tools/adjudication/check_wiring.py:245`(수리 ⑤ 덩어리)
### 결함 1
- 파일: tools/adjudication/check_wiring.py
- 자리: `_is_name_disposition_call` (245–249행) · 이를 부르는 `_disposition_calls` (252–255행)
- 무엇이 틀렸나: 배선 검사가 이름으로 부른 호출을 처분(회계) 호출로 셀 때 함수 이름을 보지 않는다. 첫 인자가 처분 이름 문자열이기만 하면 `print("hold", x)` 같은 아무 함수 호출도 회계된 처분으로 받아, 처분을 버리는 분기가 배선된 것으로 통과한다.
- 들인 줄:
  `+    return (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and bool(n.args)`
  `+            and n.args[0].value in DISPOSITION)`
- 고친 근거: 22b4ae48afaeb81c5d7e4e6a94b182b6919c32e1 — tools/adjudication/check_wiring.py:245–258(`DISPOSITION_FORWARDERS` 를 두고 `n.func.id` 를 그 안으로 제한)
- 확신: 높음

## fix #261 — 쓸 수 있음
- 원래 PR: #251 · 머지 커밋 fc9cf33e5ba04acbbd66688bcbce8a1379ba43b2 · 범위 e2198eb4224f91c89183c24935621c3995d7a080..a1040a83d23a17914c6fc4f48062fadc491a9125 · 바뀐 파일 88
- 드러난 길: 나중 리뷰 — 로드맵 전체 qg 의 막는 지적 `gh-repo.sh:45` · `publish-comment.sh:63`(수리 ③ 덩어리)
- 참고: 같은 PR 의 `review-diff.sh:131`(바이너리로 숨긴 코드) 결함은 #234 에서 왔고, codex 실패 사유 meta 는 새 기능이라 여기에 넣지 않았다.
### 결함 1
- 파일: plugins/quality-gates/scripts/gh-repo.sh
- 자리: origin URL 의 호스트를 뽑는 `case "$url"` 갈래(45 · 52행)와 결과 출력(67행)
- 무엇이 틀렸나: SSH 꼴 origin(`git@github-work:o/r` 처럼 `~/.ssh/config` 별칭 호스트)의 호스트 글자를 그대로 `-R <host>/<owner>/<repo>` 로 내보낸다. gh 는 ssh 설정을 쓰지 않아 그 별칭 호스트를 모르므로, 별칭으로 clone 한 레포에서는 리뷰의 gh 호출과 PR 코멘트 게시가 실패한다.
- 들인 줄:
  `+    host="${hostport##*@}"`
  `+printf '%s/%s/%s\n' "$host" "$owner" "$repo"`
- 고친 근거: 00db69d70fbdf3fab0a6473062cdaae247db01b1 — plugins/quality-gates/scripts/gh-repo.sh:38–42 · 60–85(SSH 꼴이면 `ssh -G` 의 hostname 으로 푼다)
- 확신: 높음
### 결함 2
- 파일: plugins/quality-gates/scripts/publish-comment.sh
- 자리: 「인증 — 부작용 전」 블록(62–64행)
- 무엇이 틀렸나: gh 가 로그인돼 있지 않으면 게시 sink 가 실패가 아니라 `skipped: gh-unavailable` 로 끝난다. 호출하는 SKILL 은 skipped 를 실패가 아닌 것으로 읽고, 같은 사유 토큰이 failed 쪽에서는 「gh 없음」 이라, PR 코멘트가 달리지 않았는데 사용자는 원인(미로그인)을 알 수 없다.
- 들인 줄:
  `+auth_err="$(gh auth status --active 2>&1 >/dev/null)" \`
  `+       printf '%s\n' "$auth_err" | tail -n 3 >&2; skip gh-unavailable; }`
- 고친 근거: 1f815d920387edcf98dd9543605caaaaeb5b3608 — plugins/quality-gates/scripts/publish-comment.sh:64(`fail gh-unauthenticated`)
- 확신: 중간 — 「건너뜀 대 실패」 분류는 설계 선택에 가까워, 리뷰어가 결함으로 볼지 갈릴 수 있다

## fix #260 — 쓸 수 있음
- 원래 PR: #226 · 머지 커밋 800e92cdde62588149c9baeab3787a8a160c0073 · 범위 d4d9dbe87599318d80c0e33a22e6ca3f2dc7b167..b1a6d5d8203b7b0b59ca440c91efee5c7b440b9c · 바뀐 파일 55
- 드러난 길: 나중 리뷰 — 로드맵 전체 qg 의 막는 지적 `merge_check.py:186` · `merge_check.py:421`(수리 ① 덩어리)
- 참고: 힌트 #259 는 틀렸다(형제 수리 PR). CRITICAL 지적(기계 상태에서 `test_command` 를 읽음)은 #226(c37872478)이 들이고 #249 가 `repo_defaults.py` 로 옮겨 원래 PR 이 둘이라 뺐다. `suite_lock.py:123` 은 #233 에서 왔다.
### 결함 1
- 파일: plugins/spec-distill/scripts/merge_check.py
- 자리: `names_in` (76–95행, 특히 89–95행) — `compare_command` (195행~, 205행의 `names_in(b_out, pattern)`)가 부른다
- 무엇이 틀렸나: `test_command` 를 실패 꼴 정규식 없이 돌리면 알려진 실패 꼴 가운데 처음 맞는 하나로만 실패 이름을 뽑는다. 한 출력에 꼴이 섞이면(이미 있던 pytest 실패 옆에 새 ✗ · tap 실패) 새 실패가 이름 집합에 들지 않아 「새 실패 없음」 으로 통과한다.
- 들인 줄:
  `+    shapes = [("test_failure_pattern", re.compile(pattern, re.M))] if pattern else list(KNOWN_SHAPES)`
  `+            return found, label`
- 고친 근거: c1d3b66e7834cc8c21c66112a5e8fad59eb0f1c2 — plugins/spec-distill/scripts/merge_check.py:89–105(정규식이 없으면 맞는 꼴 전부의 합집합)
- 확신: 높음
### 결함 2
- 파일: plugins/spec-distill/scripts/merge_check.py
- 자리: `run` 의 `finally` 블록(419 · 430–441행)
- 무엇이 틀렸나: `--keep-merged` 로 돌면 합친 사본만 남기려던 것이 실행 폴더 `run-<ts>/` 전체(테스트 임시 폴더 · 행 파일 등)를 지우지 않고 남겨, 대조를 돌릴 때마다 기계 상태 폴더에 실행 폴더가 쌓인다.
- 들인 줄:
  `+        if keep is None:`
  `+            shutil.rmtree(str(work), ignore_errors=True)`
- 고친 근거: 987f9a956af7c3848a48a913b39dd8e454926365 — plugins/spec-distill/scripts/merge_check.py:166–179 · 453–454(`drop_leftovers`)
- 확신: 중간 — 자원 정리 결함이고, 남은 사본을 지우는 쪽이 `ledger cleanup` 이라 리뷰어가 diff 만으로 「쌓인다」 까지 잇기 어렵다

## fix #259 — 쓸 수 있음
- 원래 PR: #251 · 머지 커밋 fc9cf33e5ba04acbbd66688bcbce8a1379ba43b2 · 범위 e2198eb4224f91c89183c24935621c3995d7a080..a1040a83d23a17914c6fc4f48062fadc491a9125 · 바뀐 파일 88
- 드러난 길: 나중 리뷰 — 로드맵 전체 qg 의 막는 지적 `post-tool-use.py:157` · `:201` · `:302`(수리 ② 덩어리)
### 결함 1
- 파일: plugins/project-init/hooks/post-tool-use.py
- 자리: `_last_reflog_line` (157–162행) · `new_branches` (183–208행, 201행)
- 무엇이 틀렸나: 새 브랜치 찾기가 브랜치 reflog 의 마지막 줄만 보고 그 줄이 만들기 · 이름 바꾸기 · 복사일 때만 새 브랜치로 센다. `git checkout -b X && git commit` 처럼 한 명령이 만들기 줄 뒤에 커밋 줄을 남기면, 규칙 밖 이름의 새 브랜치가 아무 알림 없이 지나간다.
- 들인 줄:
  `+    return lines[-1].decode("utf-8", "replace") if lines else ""`
  `+                line = _last_reflog_line(path)`
- 고친 근거: 1321cc358edcdad0f0097c60eb0cf8d0f32dc1a9 — plugins/project-init/hooks/post-tool-use.py:157–166 · 204–211(끝 8KB 의 온전한 줄 가운데 하나라도 만들기 줄이면 새 브랜치)
- 확신: 높음
### 결함 2
- 파일: plugins/project-init/hooks/post-tool-use.py
- 자리: `_observe` (285–292행)
- 무엇이 틀렸나: 공용 git 디렉토리의 브랜치 reflog 를 모두 읽어 60초 안에 만들어진 브랜치를 전부 다루므로, 같은 레포의 다른 세션이 만들고 어느 작업 트리도 쓰지 않는 브랜치에도 이 세션 모델에게 `git branch -m` 이름 바꾸기 명령을 낸다.
- 들인 줄:
  `+    names = [n for n in new_branches(cwd, now, deadline=deadline) if n not in PROTECTED_BRANCHES]`
- 고친 근거: 4fb795e4acd312730e80ab1c90d3db8db675cee6 — plugins/project-init/hooks/post-tool-use.py(`_observe` 가 도구 입력 글이 가리키거나 cwd 의 지금 브랜치만 다루게)
- 확신: 중간 — #251 의 셸 테스트 Old7 이 이 동작(무관한 명령 뒤에도 이름 바꾸기 명령)을 양성으로 잠가 두어, 그때는 의도한 동작이었을 수 있다

## fix #245 — 쓸 수 있음
- 원래 PR: #226 · 머지 커밋 800e92cdde62588149c9baeab3787a8a160c0073 · 범위 d4d9dbe87599318d80c0e33a22e6ca3f2dc7b167..b1a6d5d8203b7b0b59ca440c91efee5c7b440b9c · 바뀐 파일 55
- 드러난 길: 쓰다가 — 지휘 중 실제 사고(담당이 `push origin HEAD:<브랜치>` 로만 올려 로컬 이름이 옛 커밋에 남자 스위트 대조가 「합칠 수 없다」를 냄, PR 본문)
- 참고: 같은 PR 의 나머지(지휘 규칙 reference 한 줄씩 · relay-checker 프로필)는 지침 추가라 결함이 아니다.
### 결함 1
- 파일: plugins/spec-distill/scripts/merge_check.py (같은 규칙이 plugins/spec-distill/scripts/conductor_ledger.py `_tip` 516–521행, review-pack 958 · 979행에도)
- 자리: `make_copies` (149–160행, 154–158행)
- 무엇이 틀렸나: 대조할 브랜치 끝을 고를 때 로컬 브랜치가 있으면 무조건 그것을 쓰고 origin 은 로컬이 없을 때만 본다. 로컬 이름이 origin 보다 뒤처진 옛 커밋에 남아 있으면 스위트 대조와 통합 리뷰 묶음이 낡은 커밋을 대조한다.
- 들인 줄:
  `+    for ref in ("refs/heads/" + branch, "refs/remotes/origin/" + branch):`
  `+            tip = out`
- 고친 근거: 38b9f01b559d11d3d53a102c1b936a65b73acd59 — plugins/spec-distill/scripts/merge_check.py:115–146(앞선 쪽 끝을 고르고 갈라지면 rc 3) · e9bc4060b504d6fa019219620170cf9ecdfe39cb — conductor_ledger.py `c_review_pack`(한 모듈 `branch_tip.py` 로)
- 확신: 중간 — 「로컬이 최신」 이라는 전제가 diff 안의 설계 선택처럼 보여, 리뷰어가 이를 결함으로 짚으려면 push 만 하고 로컬을 안 옮기는 흐름을 떠올려야 한다

## fix #233 — 쓸 수 없음
- 이유: 대부분 새 기능 · 지침(공유 스위트 잠금 · `## 작업` 표 · 권장 수 · 원천에서 다시 세기)이다. 동작 결함으로 볼 만한 「review-pack 이 열린 에픽 브랜치를 기본 브랜치 블록에서만 찾음」은 review-pack(#226, c147976d)과 상태 계산의 사본 규칙(#227, 6ff47aa3c 가 새로 들임)이 어긋나서 생겼다. #226 때는 그 규칙이 없었고 #227 diff 는 review-pack 을 건드리지 않아, 들인 PR 이 하나로 정해지지 않고 어느 diff 에서도 보이지 않는다. 힌트 #232 는 브랜치가 낡은 main 에서 갈라진 탓의 거짓 신호다(#232 는 project-init · plugin-audit).

## fix #227 — 쓸 수 없음
- 이유: 대부분 지침 · 문구 · 새 기능(spec-review 자리 · 승인 질문 하나 · 하위 agent 자리 · 병렬 보내기)이다. 코드 결함 하나(계획이 남은 에픽이 첫 계획 머지 뒤 「머지됨」으로 보임, roadmap_status.py `compute`)의 세는 줄은 #222(86882a9f)에서 왔지만, 결함은 「다음 계획 브랜치가 자기 브랜치의 로드맵 사본에서만 블록에 더해지는」 지휘 흐름과 맞물려 생겼다 — #222 diff 만으로는 보이지 않고 들인 PR 이 하나로 정해지지 않는다.

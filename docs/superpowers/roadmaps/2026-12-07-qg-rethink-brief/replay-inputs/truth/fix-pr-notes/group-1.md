# group-1 결과

## fix #471 — 쓸 수 없음
- 이유: 고친 것은 「지휘자 없이 승인한 로드맵 에픽에 승인 줄을 남기는」 새 펜스다. 이슈 #382 가 「어디에 둘지 논의할 것」으로 연 설계 공백이고, 스스로 「이 변경 전부터 있던 동작」이라 적었다. 두 기능(spec-review 의 같은 턴 지휘자 호출 fc3306ee4 · 상태 계산의 승인 줄 읽기 5c4604fe0)이 맞물려 생긴 빈 곳이라 결함을 들인 PR 이 하나로 정해지지 않는다.

## fix #469 — 쓸 수 없음
- 이유: 지시문의 변수 이름 하나(`$AUDIT` → `$AUDIT_ABS`)만 바꿨다. PR 스스로 「화면 글과 동작은 그대로다」라고 적었고, 잘못된 동작이 확인되지 않았다.

## fix #466 — 쓸 수 없음
- 이유: 주로 보내는 쪽에 겹쳐 있던 공백 검사를 걷어 낸 단순화다. 새로 더한 「토큰이 둘 이상이면 거부」는 정해지지 않았던 경계 갈래를 규정한 것이라 들인 줄이 없다.

## fix #465 — 쓸 수 있음
- 원래 PR: #254 · 머지 커밋 1798366d93a452ba43abdcd6e279bea12a3be315 · 범위 ad7efbb6f4fb13ee145a1cd15c0cd43a526a3614..e71544f1431a023cb053640a9b6ec21ed3073bc7 · 바뀐 파일 54
- 드러난 길: 쓰다가 — 이슈 #412(2026-12-07 로드맵 끝 정리 뒤 `control_plane.py show` 가 머지된 E1 · E2 · E4 를 「설계 중」으로 냄)
- 참고: 힌트 #464 는 틀렸다. 수정 PR 의 `M^1..M^2` 에는 main 에 이미 들어간 #464 를 되돌린 것처럼 보이는 차이가 섞여 있다(브랜치가 #464 머지 전 main 에서 갈라졌다).
### 결함 1
- 파일: plugins/spec-distill/references/conducting.md (지금은 conducting-step-7.md 로 옮겨짐)
- 자리: `### 7. 끝` 절(73행)의 「기계 상태」 줄(78행). 짝: plugins/spec-distill/scripts/roadmap_status.py `merged_by_number`(533행)
- 무엇이 틀렸나: 지휘를 끝내며 기계 상태를 정리할 때 `## 에픽 PR` 만 남기고 PR 캐시(`## PR`)를 포함한 나머지를 비우라고 지시한다. 그런데 같은 PR 이 더한 상태 계산은 적은 번호가 있는 브랜치의 머지를 그 번호의 PR 캐시 줄로만 판정한다. 그래서 지시대로 정리하면 이미 머지된 에픽이 상태 보기에서 머지되지 않은 것(「설계 중」)으로 보인다. 「정리 뒤에도 같은 번호로 머지를 판정한다」는 설명은 캐시가 남아 있을 때만 맞다.
- 들인 줄: `+- 기계 상태: \`## 에픽 PR\` 은 남기고 나머지를 비운다(남은 자원 · agent · 쌓인 기록이 없을 때) — 에픽 PR 번호 기록은 다시 만들 수 없고, 정리 뒤에도 상태 계산이 같은 번호로 머지를 판정한다.` / 짝: `+    """적은 번호가 있는 브랜치의 판정 — … 그 번호의 캐시 줄(row)만 본다: …` · `+    if row is None:` · `+        return None, [RECORDED_MISSING % number], []`
- 고친 근거: d396419e26c5a601d9223d84d75e1d6e24e02051 — plugins/spec-distill/references/conducting-step-7.md:3 · :8
- 확신: 높음

## fix #464 — 쓸 수 있음
- 원래 PR: #346 · 머지 커밋 79596e51a01c12765a17371b8205682d7947eed7 · 범위 4edf39c19b5543f2e49d7c181b818d8c65f31de6..9dc9b08635352e364d2698c20e8254a4a417c00d · 바뀐 파일 106
- 드러난 길: 쓰다가 — 이슈 #431(PR #429 에 qg 를 두 번 돌렸는데 두 번 모두 `not-certified (angle-absent)` 가 나옴)
### 결함 1
- 파일: plugins/quality-gates/agents/code-recritic.md · plugins/quality-gates/skills/quality-pipeline/SKILL.md
- 자리: code-recritic.md `## 칸` 절 48–49행. SKILL.md `### Step 3.5 — re-critique (판정 각도)`(634행~), 재비판 칸 사본 넘기기(676행 언저리)
- 무엇이 틀렸나: 재비판자에게 diff 를 프롬프트 본문이 아니라 칸 파일 경로로 넘긴다. 그리고 그 파일의 끝 줄 `qg-slot-end` 값을 옮겨 적어야 성공으로 센다. 그런데 Read 도구는 큰 파일을 앞부분만 돌려줄 수 있다. 지시문은 「끝까지 읽는다」 한 줄뿐이라 잘린 것을 알아채고 이어 읽게 하지 않고, 실패해도 재비판을 다시 부르지 않는다. 그래서 diff 가 큰 PR 에서는 재비판자가 끝 값을 못 읽거나 지어내고, 코드와 무관하게 판정 각도가 빠진다(`not-certified (angle-absent)`).
- 들인 줄: `+- 칸의 경로에 있는 파일을 끝까지 읽는다.` · `+- 칸 파일마다 끝 줄 \`qg-slot-end: <값>\` 의 값을, 응답 맨 앞 출력 블록 밖에 칸마다 한 줄 \`qg-slot-end: <값>\` 으로 적는다.` (code-recritic.md) / SKILL.md: `-   … \`<diff>\` = content of` · `+   \`$RD/review-i1-slot-recritic-b1-t1-diff.txt\` · …`
- 고친 근거: 00226ab863a3b33c503e6f6033ff75ba9fbd5cca (code-recritic.md:48, 이어 읽기) · 963d553b6287fd432bfe73d2999b9017aa6836b2 외 (quality-pipeline/SKILL.md:757 언저리, 재비판 한 번 다시 부르기)
- 확신: 중간 — 원인의 절반은 모델이 지시(끝까지 읽기)를 지키지 않는 실행 중 행동이다. diff 만 봐서는 Read 가 잘라 돌려준다는 도구 사실을 알아야 지적할 수 있다. 수정 PR 도 「줄이기」라고 했고, 지침 효과는 재현으로 판별하지 못했다.

## fix #462 — 쓸 수 없음
- 이유: 「다음 세션 줄」 → 「다음 단계 줄」 이름 바꾸기다. 문구와 용어를 고친 것이고, PR 스스로 「게이트 동작과 넘기는 줄 자체의 글은 그대로」라고 적었다.

## fix #446 — 쓸 수 없음
- 이유: 지휘 중 worktree · 임시 폴더 · 대조 사본을 정리하는 때와 방법(잠금 풀기 · 중첩 · 남은 공간 검사)을 새로 정한 기능이다. 이슈 #393 은 「정리는 돈다, 로드맵 끝까지 기다릴 뿐」이라는 설계 선택을 문제 삼은 것이고, 들인 PR 하나와 그 diff 에서 보이는 틀린 줄로 정해지지 않는다.

## fix #443 — 쓸 수 있음
- 원래 PR: #437 · 머지 커밋 b95b0c8ed9b38e3a55a2c70f08f9ec434c134957 · 범위 3bbe26ca38975b7ff94f746fa07bfa4e389ba7ee..fcb8c2a0d3726a95ade21b09b17503adb32cb389 · 바뀐 파일 233
- 드러난 길: 모름 — 수정 PR 브랜치에서 같은 트랩을 따로 넣었다가(3cb740e1) 곧 스스로 고쳤다(639fcd64). 그 뒤 main 의 #437 을 합쳤다. 무엇이 알려 줬는지는 커밋에 없다.
- 참고: 바이트코드 캐시 · venv 준비 임시 파일을 사본 안에 두는 나머지 변경은 오래된 누수를 막는 새 동작이다. 들인 PR 이 하나로 정해지지 않아 사례에서 뺐다.
### 결함 1
- 파일: plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh
- 자리: 작업 폴더 만들기 다음의 EXIT 트랩(113행). 프롬프트 생성 실패 갈래(118–119행)와 맞물린다.
- 무엇이 틀렸나: 끝날 때 작업 폴더를 통째로 지우는 EXIT 트랩을 걸었다. 그런데 프롬프트 생성기의 stderr 는 바로 그 작업 폴더 안 파일(`$SCRATCH/codex.stderr`)로 돌려 두었다. 그래서 프롬프트 생성이 실패하면 유일한 진단인 오류 글이 함께 지워지고, `prompt_build_failed` 라는 낱말만 남는다.
- 들인 줄: `+trap '_degrade_if_empty; rm -rf -- "$SCRATCH" || echo "[quality-gates] 작업 폴더를 지우지 못했다: $SCRATCH" >&2' EXIT` (같은 덩이의 문맥 줄 ` ERR="$SCRATCH/codex.stderr"`. 생성기 줄 `… > "$PROMPT" 2>"$ERR"; then` 은 덩이 바로 아래 118행이라 diff 문맥 밖이다)
- 고친 근거: 639fcd64d6f40b6585c44b3d63558d77d57a1781 — plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh:118–119
- 확신: 중간 — 원래 PR 의 diff 가 233 파일로 크다. 결함의 다른 반쪽(stderr 를 폴더 안으로 돌리는 줄)은 diff 문맥 밖이라 파일을 열어 봐야 보인다. 진단 손실이라 동작 결과(판정)는 바뀌지 않는다.

## fix #440 — 쓸 수 있음
- 원래 PR(결함 1): #251 · 머지 커밋 fc9cf33e5ba04acbbd66688bcbce8a1379ba43b2 · 범위 e2198eb4224f91c89183c24935621c3995d7a080..a1040a83d23a17914c6fc4f48062fadc491a9125 · 바뀐 파일 88
- 원래 PR(결함 2): #263 · 머지 커밋 57ba3f20ff6178d39d4627c2d2f1f598931ad330 · 범위 af0c1baff9c116fe5da67549d90537753a2c019b..b955fe08bcaa7b5684166634b6c016c3f14e56dd · 바뀐 파일 42
- 드러난 길: 나중 리뷰 — 이슈 #268 「수리 PR 에서 다시 나온 제안」. 결함 1 은 뒤 PR #261 의 qg 가 qg 쪽 같은 결함을 고치며 짚었다. 결함 2 는 #263 브랜치의 머지 전 qg 가 제안으로 남긴 것이다(들인 PR 자신의 리뷰).
- 참고: 같은 PR 의 #268-7(지시문 문장 밝힘) · #268-9(얕은 클론 판정 실패의 stderr 를 사유에 싣기, 진단 보강) · #268-11(docstring 을 raw 로, 경고만 있음)은 결함 사례에서 뺐다.
### 결함 1
- 파일: plugins/spec-distill/scripts/gh_repo.py (새 파일)
- 자리: `parse_origin_url`(47–64행, 특히 57 · 62행의 host 추출). 그 host 로 `-R` 인자를 만드는 gh 호출(119–122행)
- 무엇이 틀렸나: origin URL 에서 호스트를 글자 그대로 떼어 gh 의 `-R <host>/<owner>/<repo>` 로 넘긴다. 그래서 origin 이 `~/.ssh/config` 의 SSH 별칭(예: `git@github-work:o/r`)을 쓰면, 실제 호스트(github.com)가 아닌 별칭이 gh 에 넘어가 gh 호출이 빗나간다.
- 들인 줄: `+        host = hostport.rpartition("@")[2]` · `+    slug = "%s/%s/%s" % (host, owner, repo)` · `+        p = subprocess.run([exe, *args, "-R", slug], cwd=str(cwd), …`
- 고친 근거: 750e47bdcb880866125fbfe979b67fd47ab8e4d0 — plugins/spec-distill/scripts/gh_repo.py:146(`ssh -G` 로 풀기) · :199(`gh_slug`)
- 확신: 높음
### 결함 2
- 파일: shared/docreview/scripts/docreview_state.py
- 자리: `_count_logged_here`(2672–2680행)
- 무엇이 틀렸나: 원장의 `count_logged` 값이 list 가 아니면 키가 아예 없는 옛 원장과 똑같이 다룬다. 그래서 키는 있는데 값이 깨진 원장(null 등)도 조용히 목적지 파일의 글자로 판정한다. 손상을 알리지 않고 계수 줄을 건너뛰거나 겹쳐 쓴다.
- 들인 줄: `+    rec = st.get(COUNT_LOGGED)` · `+    if not isinstance(rec, list):` · `+        return _adv.has_count_line(text, ident, rnd)`
- 고친 근거: 1a8e5f4eeb6e521f754a0c08119a3fc7cb59af84 — shared/docreview/scripts/docreview_state.py:2881–2886
- 확신: 중간 — 원장 값이 깨진 경우에만 드러나는 경계 사례다. 들인 PR 의 리뷰가 이미 짚고 미룬 것이라, 리뷰어에게 「잡힌다」는 쪽으로 기울어 있다.

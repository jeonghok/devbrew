# group-2 — 수정 PR 정답 사례 판정

요약: 쓸 수 있음 6 (#432 · #429 · #428 · #425 · #410 · #349) · 쓸 수 없음 3 (#437 · #423 · #398)

힌트와 다른 곳: #428 의 힌트 #194 는 맞았다(뿌리 결함). #425 는 힌트 #411 이 아니라 #346 이다(#411 몫 결함은 부르는 곳이 없어 버렸다). #410 은 힌트 #154 가 아니라 #385 다(#154 몫은 문구 교체뿐이다). #437 · #423 의 힌트 #226 은 쓰지 않는다.

## fix #437 — 쓸 수 없음
- 이유: 고친 것이 임시 파일 누수(qg codex 러너의 `SCRATCH` · qg 실행 임시 폴더 RV · 테스트 곳곳의 맨 `mktemp`)인데, 그 자리들이 여러 PR(#58 · #74 · #103 · #115 · #346 등)에 걸쳐 들어왔다. 들인 PR 이 하나로 정해지지 않는다. 233개 파일 가운데 대부분은 정리 장치 추가 · 테스트 손질 · 락이다. 본문에서 「전에는 trap 의 rm 이 실패하면 기록이 빠졌다」 고 한 결함은 이 PR 브랜치 안에서 생기고 고쳐진 것이라 main 에 들어간 적이 없다.

## fix #432 — 쓸 수 있음
- 원래 PR: #429 · 머지 커밋 4916abd5bed7afd9eff314e12cc47f4e658035e1 · 범위 fb5ee17a4db9736571e2217c1037997442f8c764..791e6b9cf181750752aae76f6bc02534da976aac · 바뀐 파일 25
- 드러난 길: 나중 리뷰 — 정확히는 원래 PR #429 의 머지 전 qg 가 선택 지적(막지 않음)으로 남긴 것을 따로 고쳤다(본문: 「PR #429 의 qg 가 남긴 제안 가운데 하나」). 원래 diff 를 본 리뷰어가 이미 한 번 짚은 결함이다.
### 결함 1
- 파일: shared/settings/model_tier.py (짝: shared/codex/runner_common.sh)
- 자리: model_tier.py `main()` 의 `codex-profile` 갈래, 값 없음(rc 1) 분기 72–73행 · runner_common.sh `codex_profile_name()`(118행~) 의 rc 1 갈래 167행
- 무엇이 틀렸나: git 레포 밖에서 `codex_profile` 을 적지 않았을 때(rc 1) 등급 모듈이 「레포 밖이라 레포 설정 파일을 읽지 못했다」 알림을 `repo_unread` 줄로 내보낸다. 러너는 그 줄을 보고 「codex_profile 을 레포 설정에서 읽지 못했을 수 있어 -p 없이 돈다」 경고를 낸다. 레포 밖에는 읽을 레포 설정이 처음부터 없으니 거짓 경고다. 원인은 `repo_unread` 에 레포 밖 알림이 함께 담기는데 rc 1 갈래가 레포 밖인지 가리지 않고 그대로 싣는 데 있다. 설계가 정한 두 경우 밖의 동작이다.
- 들인 줄:
  - `+                for line in result["repo_unread"]:` / `+                    _say(line)` (model_tier.py)
  - `+    out["repo_unread"] = list(notices)   # 받은 알림은 레포 설정 파일을 읽지 못했다는 알림뿐이다(_repo_file · 레포 밖) …` (repo_defaults.py)
- 고친 근거: e1fca9a489f54d8c719272ef854f25a43115448d · shared/settings/model_tier.py:73 (`if result["sources"][key] != OUTSIDE_LABEL:`)
- 확신: 중간 — 결함은 사람에게 보이는 거짓 경고 한 줄이고, 원래 PR 의 qg 가 이미 선택 지적으로 짚었다. 들인 자리는 확실하다.

## fix #429 — 쓸 수 있음
- 원래 PR: #411 · 머지 커밋 9198772dd52932697e92f8581542988bb2ec8d0b · 범위 0c2f614c4454b86ac349657c1ca9e93ff7c241bb..a601c343035c4fce15bb9214b983b2cd463009ef · 바뀐 파일 105
- 드러난 길: 나중 리뷰 — 정확히는 원래 PR #411 의 설계문서 「미룸」 표와 #411 머지 전 qg 2차 실행의 제안이 이슈 #416 · #417 로 옮겨진 것이다. 결함 4 는 #411 qg 가 낮춘 지적(L1)이고, 사용자가 그때 「그대로 둔다」 를 골랐다. 들일 때 이미 알고 미룬 결함들이다.
- 참고: #411 이 `repo_defaults.py` 를 `shared/settings/` 로 옮겨 그 diff 에서 파일 전체가 새 줄로 보인다. 아래 줄은 모두 그 diff 에 `+` 로 있다.
### 결함 1
- 파일: shared/settings/repo_defaults.py
- 자리: `_user_layer_value()` 364행
- 무엇이 틀렸나: `codex_profile` 값 검사가 `-` 로 시작하는 이름(예: `-c`)도 받는다. 그 값이 러너에서 `codex exec -p <값>` 으로 넘어가 codex 옵션으로 읽힐 수 있다.
- 들인 줄: `+    if re.fullmatch(r"[A-Za-z0-9_-]{1,64}", value):`
- 고친 근거: c3a1ddac5d30091913c02e42e9bf79a36dc2560b · shared/settings/repo_defaults.py:364
- 확신: 높음
### 결함 2
- 파일: shared/settings/model_tier.py (짝: shared/settings/repo_defaults.py)
- 자리: model_tier.py `_result()` 27–31행 · repo_defaults.py `main()` 의 레포 밖 `get` 갈래 782–784행
- 무엇이 틀렸나: git 레포 밖에서 값을 물으면 기본값의 출처 라벨로 「기본값(기본 브랜치 없음 — 설정 파일 못 읽음)」 을 쓴다. 레포 밖이라는 사실과 다르고, 사용자 설정 파일은 실제로 읽었는데도 못 읽었다고 표시한다. 레포 안에서 기본 브랜치가 없을 때 쓰는 라벨을 레포 밖 갈래에 그대로 가져다 썼기 때문이다.
- 들인 줄:
  - `+                                   rd._no_ref_label)` (model_tier.py `_result`)
  - `+                "git 레포 밖이라 레포 설정 파일을 읽지 못하고 기본값을 쓴다(%s)" % base], _no_ref_label)` (repo_defaults.py)
- 고친 근거: 769f312365f05efc363ca4deb76cfd9e8ab85698 · shared/settings/repo_defaults.py:394 (레포 밖 전용 라벨)·625–628 (`resolve_anywhere`)
- 확신: 높음
### 결함 3
- 파일: shared/settings/repo_defaults.py
- 자리: `strict_frontmatter()` 171행 · `read_user_file()` 583행
- 무엇이 틀렸나: 사용자 설정 파일(`~/.claude/devbrew.md`)에 머리말(`---`)이 없으면 오류 없이 빈 층으로 읽는다. 그래서 사용자가 적은 값이 아무 알림 없이 무시되고 기본값이 쓰인다. 같은 경우 레포 설정 파일은 오류로 다루는데, 머리말 없음 검사가 `where == "repo"` 만 오류로 친다.
- 들인 줄:
  - `+        if where == "repo":`
  - `+    return strict_frontmatter(text, "user", path) or None, label`
- 고친 근거: 59cbc0fee6d4e5c1058aaf67e5a43bd5c5b5a9ec · shared/settings/repo_defaults.py:171
- 확신: 중간 — 이슈가 「고치면 보이는 동작이 바뀌므로 논의 먼저」 라고 적었다. 설계 선택으로 읽힐 여지가 있다.
### 결함 4
- 파일: shared/settings/model_tier.py
- 자리: `main()` 53–61행 (파서 만들기가 `try` 앞)
- 무엇이 틀렸나: 인자 파서를 `try` 밖에서 만들어 `choices=rd.TIER_NAMES` 를 읽는다. 해결자 모듈이 옛 판이라 그 이름이 빠져 있으면 AttributeError 가 잡히지 않는다. 그러면 프로세스가 rc 1 로 끝나는데, rc 1 은 「값 없음」 과 같은 값이다. 러너가 이를 값 없음으로 읽어 알림 없이 `-p` 를 뺀다.
- 들인 줄: `+    ap = argparse.ArgumentParser(prog="model_tier.py")` … `+    p_tier.add_argument("name", choices=rd.TIER_NAMES)` (그 뒤 `+    try:`)
- 고친 근거: 71323f742daf0ad489a8f0d49a16b13f1c6390be · shared/settings/model_tier.py:53–55
- 확신: 중간 — 두 파일이 같은 정본에서 링크로 함께 실리므로 일부러 판을 섞지 않으면 드러나지 않는다.
### 결함 5
- 파일: plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh
- 자리: codex_profile 블록 125행
- 무엇이 틀렸나: 문서 비평 codex 러너가 `runner_common.sh` 를 싣지 못하면(파일 없음 · 문법 오류) 사유를 남기지 않는다. 사용자가 적은 프로필이 조용히 빠진 채 `-p` 없이 돈다. `. … 2>/dev/null && …` 와 `|| _PROFILE_NAME=""` 가 실패를 삼키기 때문이다. 다른 두 러너는 같은 실패를 사유 한 줄로 알린다.
- 들인 줄: `+_PROFILE_NAME="$( . "$PLUGIN_ROOT/scripts/runner_common.sh" 2>/dev/null && codex_profile_name "quality-gates artifact" "$PLUGIN_ROOT" "$PROJECT_DIR" )" || _PROFILE_NAME=""`
- 고친 근거: f104009d38800a1da947aff1d390ef45318df6e3 · 459d9ea3c24a7bbcb8b8f28062c406a6b54ef6ba · plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh:126–133
- 확신: 중간 — 설치본이 깨졌을 때만 드러난다.

## fix #428 — 쓸 수 있음
- 원래 PR: #194 · 머지 커밋 160b6e27fcdb881d047bb0f16b0014c4a2b7bbb2 · 범위 310ce78f4318270ba371880c6c176cff748f495d..b1c08a4408f101d375d506adec515d2194287acd · 바뀐 파일 84
- 드러난 길: 쓰다가 — 이슈 #409 (PR #385 에서 세션을 재개한 뒤 PR 코멘트 넷에 옛 판정 줄이 달림)
- 참고: 수정 PR 은 게시 쪽 방어도 함께 더했다. 게시 펜스는 첫 `## 판정` 을 고르는데(`awk '/^## 판정$/{if(seen)exit …'`), 이 줄은 #326 에서 들어왔다. 결과 파일에 판정이 쌓이지 않으면 문제가 되지 않으므로 따로 사례로 세지 않는다.
### 결함 1
- 파일: plugins/quality-gates/skills/quality-pipeline/SKILL.md
- 자리: P2 Preflight 펜스 91–93행
- 무엇이 틀렸나: P2 의 setup 은 `--session-id` 없이 불려 환경 변수의 세션 id 로 세션 폴더를 정하고 지운다. 나머지 펜스(`RD=…/<session-id>`, 바로 다음 줄의 「앞 판정이 있으면 새로 만든다」 검사 포함)는 모델이 채운 id 로 폴더를 고른다. 세션을 재개해 두 id 가 갈라지면 setup 은 다른 폴더를 다시 만든다. 그 사이 실제로 쓰는 폴더의 `result.md` 는 비워지지 않아 판정 절이 계속 쌓인다.
- 들인 줄:
  - `+RD="${TOP}/.claude/quality-gates/<session-id>"`
  - `+"$QG/scripts/setup-qg.sh" --ensure $ARGUMENTS || exit`
  - `+if grep -q '^## 판정$' "$RD/result.md" 2>/dev/null; then "$QG/scripts/setup-qg.sh" $ARGUMENTS || exit; fi`
- 고친 근거: 69c5adcc96afe2c95252877c3359dad00df1157b · plugins/quality-gates/skills/quality-pipeline/SKILL.md:79–80 (짝: setup-qg.sh 거부 글, a6bad83b8)
- 확신: 중간 — 두 id 출처가 어긋난 것은 diff 에 보인다. 하지만 결함이 터지려면 「재개하면 환경 변수 id 가 바뀌고 모델은 옛 id 를 기억한다」 는 하네스 동작을 알아야 하는데, 그 사실은 diff 에 없다.

## fix #425 — 쓸 수 있음
- 원래 PR: #346 · 머지 커밋 79596e51a01c12765a17371b8205682d7947eed7 · 범위 4edf39c19b5543f2e49d7c181b818d8c65f31de6..9dc9b08635352e364d2698c20e8254a4a417c00d · 바뀐 파일 106
- 드러난 길: 쓰다가 — 이슈 #418 항목 2 (PR #411 의 qg 실행 중 배정 단계가 `test_conductor_cross.py` 를 「맡지 않음 — import ModuleNotFoundError」 로 냄)
- 참고: 이 PR 은 결함을 하나 더 고쳤다. qg 사본의 `team_layout.py check` 가 `team_check` 를 찾지 못해 traceback 을 내던 것으로, #411 에서 들어왔다. 하지만 그 명령을 부르는 곳이 없어 드러나지 않는 결함이고 들인 PR 도 다르므로 사례에서 뺀다.
### 결함 1
- 파일: shared/test-selection/run-test-selection.sh
- 자리: `UT_PROBE` 안 `_probe()` (184행~) 의 파일별 불러 보기, 203행 · 211행
- 무엇이 틀렸나: unittest 어댑터는 테스트 파일을 하나씩 불러 보는데, 파일마다 `sys.path` 를 통째로 되돌린다. 그러면 앞 파일이 불러온 보조 파일(fixture)이 import 할 때 넣은 경로는 사라지고, 그 모듈은 `sys.modules` 캐시에 남는다. 같은 보조 파일을 쓰는 둘째 파일은 캐시된 모듈을 받아 경로 삽입이 다시 일어나지 않는다. 결국 그 경로의 모듈을 찾지 못해 ModuleNotFoundError 로 「맡지 않음」 이 된다. 실제 `unittest discover` 와 다른 동작이다.
- 들인 줄:
  - `+        saved = list(sys.path)`
  - `+            sys.path[:] = saved`
- 고친 근거: 1eb59cdb8ab0b66b3bf716ae57f5e4f2c618a32d · shared/test-selection/run-test-selection.sh:212 (`sys.path.remove(entry)`)
- 확신: 높음

## fix #423 — 쓸 수 없음
- 이유: 저절로 실패하는 테스트 셋의 수정은 테스트 · 픽스처만의 손질이다(커밋 해시 단언 · git 배경 정리 끄기 · 스레드 순서). 나머지(`run-all.sh` · `merge_check.py` 가 실패 출력을 남김)는 새 기능이다. 코드의 잘못된 동작을 고친 몫이 없다.

## fix #410 — 쓸 수 있음
- 원래 PR: #385 · 머지 커밋 a8777037e9005e1ed47fefc676ff87a433b5e224 · 범위 f3731e9ab5ac471af8a49860a7ca7e23a449f51b..65165bc5c8b361c40eafaedd2b13d61ed8c094cd · 바뀐 파일 48
- 드러난 길: 나중 리뷰 — 정확히는 원래 PR #385 의 마지막 qg(clean)가 낸 선택 제안 3을 따로 고친 것이다(본문 「PR #385 qg 제안 후속」).
- 참고: 같은 PR 의 「writing-plans 전에」 → 「다음 단계 전에」 는 문구 교체(#154 에서 들어옴)라 결함으로 치지 않는다. 나머지는 테스트만의 손질이다.
### 결함 1
- 파일: plugins/spec-distill/skills/spec-review/SKILL.md
- 자리: 「로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 지휘자」 문단, 689행 끝 「기타 칸」 문장
- 무엇이 틀렸나: 로드맵 에픽에서 기타 칸에 「/new 후」 를 고른 경우, 커밋 펜스 판결이 `REFUSED` 이거나 판결 줄이 없어도 `/new` 와 지휘자 줄 두 줄만 안내한다. 설계문서를 손으로 커밋하라는 말이 없다. 지휘자는 git 에서 상태를 다시 계산해 커밋되지 않은 설계문서를 보지 못하므로, 사용자가 안내대로 하면 다음 세션의 지휘자가 그 설계를 찾지 못한다. 같은 문단의 「승인」 갈래는 이 경우를 다루는데 「/new 후」 갈래만 빠졌다.
- 들인 줄: `+… 승인을 고르고 지휘자를 부르지 않은 채 설명만 하고 끝내면 polite stop 이다. 기타 칸은 위 문단과 같다 — 「`/new` 후」 면 둘째 줄이 지휘자 줄이다.`
- 고친 근거: 7b9a700dde2dbf8aab6bb3c6bf875e876ab2b05d · plugins/spec-distill/skills/spec-review/SKILL.md:689 (문단 끝에 덧붙인 문장)
- 확신: 중간 — 실행되는 지시문의 빠진 갈래라 결과는 막다른 안내 한 번이다. 원래 PR 의 qg 가 이미 선택 제안으로 짚었다.

## fix #398 — 쓸 수 없음
- 이유: 본문대로 「동작은 바꾸지 않는다」 — 검사 2 의 설명 문단, 막을 때 마지막 줄의 사유 문구(`drop_why`), CHANGELOG 문장, 테스트만 고쳤다. 막는 조건 · 종료 코드는 그대로라서 문구 · 설명 고침에 든다.

## fix #349 — 쓸 수 있음
- 원래 PR: #338 · 머지 커밋 f4fdcdf025998b5a044c0fa4b56e6ed9df84cf5d · 범위 74aee6d2a57f8070d459983208455b449f24e291..b2d08d72e2fa46c9dcfd79b8c8b44dca2878fc5e · 바뀐 파일 55
- 드러난 길: 다른 도구 — 자동 보안 리뷰가 `run_evals.py` 를 MEDIUM(Agent/Subprocess Permission Bypass)으로 짚었다(PR #349 본문 「왜」)
### 결함 1
- 파일: tools/plugin-evals/run_evals.py
- 자리: `main()` 189행 (`env` 만들기) · 208행 (`subprocess.run(cmd, env=env)`), 명령 꼴은 `build_command()` 31–36행
- 무엇이 틀렸나: 평가 실행기는 `claude plugin eval` 을 `--allow-tools Bash` · `--trust-plugin` · `--scaffold` 로 돌리는데, 그 자식 프로세스에 부른 사람의 환경변수를 통째로 복사해 넘긴다. 그래서 실행에 필요 없는 비밀 값(토큰 · 자격 변수 등)까지 Bash 를 쓸 수 있는 평가 세션에 노출된다.
- 들인 줄:
  - `+    env = dict(os.environ)`
  - `+        proc = subprocess.run(cmd, env=env)`
- 고친 근거: a7dbfafe220e2ab5774cef06dbbcd017d3626153 · tools/plugin-evals/run_evals.py:36 (`child_env` 허용 목록) · main 의 env 대입 줄 (뒤 커밋 d1ef62823 · 81dec679c · cd677292c 가 목록을 보완)
- 확신: 중간 — 기능 오류가 아니라 보안 강화 성격(과한 권한 · 노출)이다. 들인 PR 과 줄은 확실하다(파일 전체가 #338 에서 새로 생겼다).

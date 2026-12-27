# E4 발견 처분표 — 품질 게이트

기준은 2026-12-25 의 `main`(`e42e27c1c`)이다. 조사 발견 210건에 E8 이 넘긴 앞선 결정 9건, 그 밖에 넘어온 4건, 다시 볼 때 찾은 2건(새-1 · 새-2)을 더한 225건이고, 뿌리가 같은 발견은 한 행에 묶었다(156행). 끝의 두 행은 다른 에픽이 고칠 몫을 떼어 적은 것이라 건수에 넣지 않는다. 설계는 `docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md` 다. 경로는 따로 적지 않으면 `plugins/quality-gates/` 아래다.

- 처분: 고침 126 · 지움 45 · 닫음 51 · 넘김 3. PR 별로는 #567(PR 1) 20건 · #581(PR 2) 151건(글과 안 쓰는 코드 90 · 테스트 61) · 고치지 않는 것 54건이다.
- 닫음 가운데 「이미 고쳐짐」 은 다른 PR 이 먼저 고친 것이다. PR 번호를 적었다.
- 「지움 표」 라고 적은 행은 설계의 「지우고 합치는 테스트」 표에 있다. 사용자가 2026-12-25 에 그 표대로 승인했다.
- 고치기 직전에 자리를 다시 본다. 줄 번호는 위 커밋의 것이다. 처분이 달라지면 이 표를 같은 PR 에서 고친다.
- 고친 뒤 그 행의 「어느 PR」 칸에 PR 번호를 적는다. 이 표가 E9 에 넘기는 처분 기록이다.

## 가. 동작과 틀린 알림

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 05-RC1 | 기본 범위로 돌 때 「이번 세션에서 바뀐 파일」 만 봤고 `branch` 가 더 넓다고 알린다. 실제는 반대다 — 기본이 브랜치 전체에 커밋 안 된 변경을 더한 것이고 `branch` 는 커밋된 것만이다 | skills/quality-pipeline/SKILL.md:314 · README.md:361 | 고침 | 「브랜치에서 바뀐 것과 커밋 안 된 변경」 으로 바꾸고 `branch` 는 커밋된 것만 볼 때 쓴다고 적는다. README 와, 이 사실을 재는 `test_plain_qg_templates.sh:47` 도 같은 커밋에서 고친다. #527 이 고정 문장을 「알릴 내용」 으로 바꿨지만 알리는 사실은 그대로 틀리다 **끝난 자리** — `3bb11a71f` · `e5109acc8`. SKILL 의 범위 알림 문단과 README 의 명령 표 · 「암묵 session 범위」 문단 | #567 |
| 42-RC1 | 사본 폴더를 치울 때 이 레포의 worktree 목록만 본다. 그 자리에 다른 저장소의 worktree 가 있으면 커밋 안 한 파일까지 지운다 | scripts/qg-worktree.sh:125 | 고침 | 폴더의 `.git` 이 가리키는 경로를 풀어 이 저장소의 공통 git 폴더 아래 `worktrees/` 인지 본다. 그 아래면 관리 폴더가 이미 없어도 자기 찌꺼기로 보고 지운다. 가리키는 곳이 없으면 이 저장소에 등록된 경로일 때만 지운다. 그 밖에 다른 곳을 가리키거나(레포를 옮겨 옛 경로가 남은 때 포함) `.git` 이 폴더거나 읽을 수 없으면 지우지 않고 까닭을 대고 멈춘다. `.git` 이 없으면 지금처럼 지운다. `remove` 와 `clear_stale_copy` 둘 다. 사본 폴더에 묻는 git 만 `without_repo_env` 로 부른다. 강제로 지우라고 권하는 SKILL 의 안내(1464행)도 같은 커밋에서 고친다. 스크립트가 `shared/worktree/` 로 옮겨 간 뒤 그 자리에서 고치고, 두 플러그인의 판이 오른다 **끝난 자리** — `3dcd65359` · `39aa776ce` · `c778cf945` · `8b7ed789a` · `2b9a60a9d` · `9263977b9` · `1363f2622` · `72e089c10`. `shared/worktree/qg-worktree.sh` 의 `foreign_copy_reason` 하나를 만들기와 `remove` 가 함께 쓴다. 위에 더해, 이 저장소의 브랜치를 쥔 worktree 를 그 자리로 옮겨 둔 것도 지우지 않는다(사용자 2026-12-26). `.git` 이 깨진 폴더는 이 저장소에 등록된 경로일 때만 지운다. 남은 한계는 CHANGELOG 에 적었다 | #567 |
| 42-RC3 · 47-RC9 · 51-RC13 · 47-RC10 | 차등 테스트를 재지 않아도 판정 줄에 「차등 새 실패 0」 이 찍힌다 | scripts/verdict.py:360 · 테스트 넷(test_v1_verdict_line.sh:62–145 · test_verdict_no_reread.sh:77–91 · 287–362 · test_review_scope_composition.sh:147 · 163 · test_synthesize_findings.sh:141–150 · 196) | 고침 | 재지 않았거나 잰 테스트가 하나도 없으면 그 칸을 「안 잼」 으로 찍는다(사용자 2026-12-25). 일부만 쟀으면 잰 수 뒤에 「(확인 못 한 것 있음)」 을 붙인다. SKILL 펜스 셋 · 테스트 넷 · README 의 꼴 설명을 같은 커밋에서. 규칙은 설계의 「재지 않은 새 실패 수」 **끝난 자리** — `00cd73d9f` · `24cacc6a7`(테스트 `8b46a8ff4`). `scripts/verdict.py` 와 SKILL 의 판정 펜스 | #567 |
| 42-RC5 | 게시 앞 비밀값 검사가 원문 글자만 본다. HTML 주석 · 굵게 표시 · 엔티티 · 역슬래시로 쪼갠 키는 지나가지만 화면에서는 이어져 보인다 | scripts/secret-scan.py:52 | 고침 | 원문에 더해, 그 넷을 푼 글도 같은 규칙으로 한 번 더 검사한다. 굵게 표시는 `**` 와 `__` 다. 둘 가운데 하나라도 걸리면 막는다 **끝난 자리** — `b35d9c97e` · `d1b110b5d` · `1cc76161d` · `e7d94fbe1` · `032e2e1d5` · `b01be51ce` · `6df134de8` · `f84538f3b` · `6dbc4a25f` · `c5026692b`. 한글이 붙은 키(`9839bdd5e`)와 백틱에 붙거나 백틱으로 쪼갠 키(`3e3e66782` · `717e62cf1` · `4dbaa7e05`)도 막는다(사용자 2026-12-25). `scripts/secret-scan.py` 의 `rendered_views` · `line_readings`. 못 막는 꼴은 README 의 「게시의 알려진 한계」 에 적었다(재리뷰가 찾은 드문 꼴 넷은 고치지 않고 거기 적기로 함 — 사용자 2026-12-26) | #567 |
| 42-RC9 | 실행이 끝나기 전에 죽으면 메모 폴더(`qg-memo.*`)가 남고 다음 실행이 치우지 않는다 | scripts/qg-worktree.sh:309 · skills/quality-pipeline/references/differential-test.md 의 `memo-init` 펜스 · D8 펜스 | 고침 | 메모를 실행 임시 폴더 안에 만든다. 만드는 펜스(`memo-init`)와 끝에서 지우는 D8 펜스(`memo-drop`) 둘 다, 그 명령에만 같은 `TMPDIR` 을 준다 — 한쪽만 주면 D8 이 자리가 다르다며 2 로 거절한다(임시 레포에서 확인). 자리 검사는 풀지 않는다. 다음 시작이 이미 하는 임시 폴더 정리가 함께 치운다. 공유 임시 폴더를 이름으로 훑어 지우지 않는다 **끝난 자리** — `5cdb998cd`. `references/differential-test.md` 의 D0 · D8 펜스 | #567 |
| 05-RC8 · 07-RC1 · 26-RC3 | codex 러너의 실패 넷이 `meta` 없이 맨 위 칸에 사유를 적는다. SKILL 은 `meta.reason` 을 읽으므로 사유가 비어 보인다 | scripts/run_codex_reviewer.sh:159 · 163 · 168 · 216 | 닫음 | 이미 고쳐짐(#547 · #557) — #557 이 이 러너를 지웠다. 새 길 `shared/codex/codex_review.py` 의 `write_failure` 는 실패를 모두 `meta:` 아래에 적는다(codex 를 끈 실행으로 확인) | — |
| 05-RC26 · 04-RC4 | 없어진 인자를 알리는 줄이 `--ensure` 조기 종료 뒤에 있어, 앞 실행이 끝나지 않은 채 폴더가 남은 세션에서는 나오지 않는다. 앞 실행이 끝났으면 SKILL 의 둘째 호출이 알린다 | scripts/setup-qg.sh:270 · 324 · skills/quality-pipeline/SKILL.md:78–80 · README.md:335 | 고침 | 알림을 조기 종료 앞에서도 낸다. 단 `result.md` 에 `## 판정` 이 있으면(끝난 실행) 그 자리에서는 내지 않는다 — SKILL 이 곧바로 `--ensure` 없이 다시 불러 그 호출이 알리므로 두 번 나온다. README 문장은 그러면 맞는다 **끝난 자리** — `7f6ed0a11`. `scripts/setup-qg.sh` 의 `removed_args_notice` | #567 |
| 05-RC22 | 부팅이 실패한 뒤 정리까지 실패하면 SKILL 이 보이라는 `stop-failed:` 줄이 나오지 않는다. boot 가 정리의 출력을 버린다 | scripts/e2e-state.sh:246 · 273 · skills/quality-pipeline/SKILL.md:1036–1037 | 고침 | 정리가 실패하면 그 출력(`stop-failed:` 줄)과 stderr 로만 나온 까닭(기록 파일을 읽지 못한 때)을 함께 낸다. 정리가 성공하면 지금처럼 아무것도 내지 않아 `stopped:` 줄은 나오지 않는다. 신호를 받았을 때의 정리(246행)도 같다. 종료 코드는 그대로다 **끝난 자리** — `3dfe81f92`. `scripts/e2e-state.sh` 의 `stop_after_failed_boot` | #567 |
| 05-RC2 | trivia 실행과 걸러진 diff 가 빈 실행도 E6 을 돈다고 적는데, 같은 절의 E6 문단은 그 둘만 돌지 않는다고 적는다 | skills/quality-pipeline/SKILL.md:975 | 고침 | 「이 절에 오지 않고 Final verdict 의 해당 펜스로 간다」 로 고친다. 이 문장이 두 번 나오기를 요구하는 `test_verdict_no_reread.sh:387` 을 한 번(범위 모드)으로 함께 고친다 **끝난 자리** — `3bb11a71f`. SKILL 의 `## e2e` 첫 문단 | #567 |
| 05-RC3 | 파일 수의 정의와 판정 바닥이 Step 4.5 에 있다고 가리키지만 거기 없다 | skills/quality-pipeline/SKILL.md:314 | 고침 | Step 1b(정의) · Step 4(바닥)로 고친다. 05-RC1 과 같은 문단이라 함께 **끝난 자리** — `3bb11a71f`. SKILL 의 범위 알림 문단 | #567 |
| 05-RC4 | 기준선을 풀지 못한 실행의 알림 조건이 파일 수 0 을 요구한다. 그 실행의 값은 `-` 라 알림이 거의 뜨지 않는다 | skills/quality-pipeline/SKILL.md:869 | 고침 | 조건을 둘로 둔다 — `review-diff.sh` 의 출력이 `degraded: yes` 이고 `files: -` 이거나, `files: 0` 인데 `check-review-scope.sh` 의 출력이 `degraded: yes` 다. 앞의 것만 두면 변경이 있는지 재지 못한 실행에 나오던 알림이 사라진다. **끝난 자리** — `3bb11a71f` · `78f7d97a6`. SKILL 의 Step 4.5 | #567 |
| 04-RC33 | 문서 비평이 산출물 셋을 상대 경로로 써서 사용자의 작업 폴더에 남긴다. 같은 문서가 작업 폴더에 두지 않는다고 적는다 | skills/artifact-critique/SKILL.md:234–348 의 쓰는 자리 여섯 · scripts/review-diff.sh:264 · skills/quality-pipeline/references/state-file-format.md:116 | 닫음 | 이미 고쳐짐(#557) — 비평자 목록과 판정은 세션 폴더의 `artifact-critique/`, codex 목록은 `codex/` 아래에 쓴다. 대상과 라운드가 서로의 파일을 덮지 않고 작업 폴더에 남는 것이 없는지는 이 PR 의 `bbe0e3a32` 가 `test_artifact_slots.sh` 에 확인을 더했다 | — |
| 31-RC40 | 세션 폴더에 겹침 기록을 못 쓰면 bash 의 날 오류가 명령마다 새고 결과 글의 겹침 줄은 말없이 빠진다. 합치기 전 목록을 못 쓸 때 옛 목록이 남아도 말하지 않는다 | scripts/with-suite-lock.sh:35 · skills/quality-pipeline/SKILL.md:1424–1429 · scripts/synthesize_findings.py:813–816 | 고침 | 겹침을 기록하지 못하면 이미 내는 겹침 줄 끝에 그 까닭을 붙인다 — 명령마다 한 줄이고, 알렸다는 것을 따로 기억하지 않는다. 결과 글은 기록 파일이 있는데 읽지 못하거나 비었으면 겹쳤는지 확인하지 못했다고 까닭과 함께 적는다. 기록 파일이 없으면 아무 말도 하지 않는다(기록하지 못한 겹침은 명령마다 나온 줄로만 보인다). 옛 목록을 지우지 못했으면 이미 내는 오류 줄 끝에 그 사실을 붙인다. `scripts/` 의 다른 스크립트가 `suite-overlap` 을 알면 `test_differential_procedure.sh:323` 이 실패하므로 감싸개와 SKILL 의 기록 펜스만 고친다 **끝난 자리** — `f6e1100f9` · `45bae8b37` · `0b9e27d3f` · `ec72faa25`. `scripts/with-suite-lock.sh` · `scripts/synthesize_findings.py` · SKILL 의 기록 펜스 | #567 |
| 41-RC4 | 실행 임시 폴더를 지우지 못해도 그 경로 기록은 지운다. 한 실행에서 펜스가 두 번 돌면 첫 폴더를 잊는다 | skills/quality-pipeline/SKILL.md:77 · 81 · 386 · 1449 | 고침 | 지우지 못하면(링크라 지우지 않은 때 포함) 남은 폴더의 절대 경로와 까닭을 한 줄로 알린다. 기록은 지금처럼 지운다. 새 폴더를 만들기 전에 기록에 있는 앞 폴더를 먼저 지우고, 못 지우면 같은 줄로 알린 뒤 새로 만든다. 실행은 멈추지 않는다. 거부한 기록도 지우는 `test_run_tmp_cleanup.sh:70–75` 는 그대로다 **끝난 자리** — `c147401eb` · `f8064a8c8`. SKILL 의 실행 임시 폴더를 지우는 펜스 셋 | #567 |
| 37-RC9(qg 몫) | 주인 기록 명령이 글 없이 실패하면 경고의 사유가 빈칸이다 | scripts/qg-worktree.sh:88 `ws_record` | 고침 | 사유가 비면 종료 코드를 적는다. 이슈 #519 의 E4 몫 **끝난 자리** — `3dcd65359`. `shared/worktree/qg-worktree.sh` 의 `ws_record` | #567 |
| 07-RC28 · 14-RC17 · 04-RC8 | 은퇴한 끄기 변수 하나(`…DISABLE_SPEC_CONFORMANCE`)만 표에 없고 codex 러너가 따로 알린다 | switches.md · scripts/run_codex_reviewer.sh:183 · README.md:522 · skills/quality-pipeline/SKILL.md:594 | 고침 | `switches.md` 와 README 표에 은퇴 행을 더하고, README 표 밖의 이 변수 줄(522행)과 러너의 알림 · SKILL 의 문장(594행)을 뺀다 — 하나라도 남으면 `test_switch_tables.sh` 의 F 절(은퇴 이름이 표 밖에 없다)이 실패한다. 표를 재는 `shared/tests/test_switch_tables.sh` 의 기대와 `test_codex_runner_degrade_contract.sh:390–404` 를 함께 **끝난 자리** — `b956498f4`. `switches.md` 와 README 의 표. 러너의 알림과 SKILL 의 문장은 #547 · #557 이 이미 걷었다 | #567 |
| 42-RC11 | codex 리뷰가 신뢰된 프로젝트의 `.codex/config.toml` 을 읽는지 잰 적이 없고 그 사실도 적혀 있지 않다 | scripts/run_codex_reviewer.sh:255 | 닫음 | 이미 고쳐짐(#547) — codex 는 `.codex` 와 `.agents` 를 뺀 복사본에서 돈다. 임시 레포에서 맨 위와 하위 폴더의 `.codex` · `.agents` 가 복사본에 없는 것까지 확인했다. codex 를 불러 재지는 않았다 | — |

## 나. 스크립트의 글과 안 쓰는 코드

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 04-RC14 · 05-RC9 · 07-RC2 | 러너 머리가 「SKILL 의 좁은 Bash 허용 목록」 을 첫 격리 층이라 하지만 그런 목록은 없다 | scripts/run_codex_reviewer.sh:15 | 닫음 | 이미 고쳐짐(#557) — 그 문장이 든 옛 러너를 지웠다 | — |
| 07-RC3 · 17-RC9 | 없어진 Tier 이름으로 codex 각도를 부른다 | scripts/run_codex_reviewer.sh:9 · tests/test_codex_dispatch_invariant.sh:2 · tests/harness/test_skill_orchestration_behavior.sh:315(「Review gate」) | 고침 | 「다른 모델의 각도 — 없으면 알리기만 한다」 로 바꾼다. 하네스의 주석은 지금 단계 이름(Step 4)으로. **끝난 자리** — `aaf2d0cc1`. 러너 쪽은 #557 이 러너를 지워 끝났다 | #581 |
| 04-RC25 · 05-RC16 · 07-RC21 | `publish-comment.sh` 의 `--base` 를 넘기는 곳이 없다 | scripts/publish-comment.sh:20 | 지움 | 옵션을 지우고 기준은 스크립트가 찾는 길 하나로 둔다. **끝난 자리** — `15bbd9e7f` | #581 |
| 07-RC22 | `discover-spec.sh` 의 `--base` 는 테스트만 쓴다 | scripts/discover-spec.sh:16 · README.md | 고침 | 머리 글과 README 에 테스트용이라고 적는다. 옮기면 테스트가 더 복잡해진다. **끝난 자리** — `aee6dc488` · `6d935a663` | #581 |
| 05-RC14 · 07-RC23 · 18-RC2 | `qg_nonce.py` 의 `split` 을 테스트만 부른다. 이 일은 `gen_files.py slot` 이 한다 | scripts/qg_nonce.py:7 · 195 | 지움 | `split()` · 명령 갈래 · 그 테스트를 지운다. `gen_files.py` 가 쓰는 `select_chunks` 는 남기고, 조각 고르기 확인은 그 함수를 직접 부르게 옮긴다. **끝난 자리** — `15bbd9e7f` | #581 |
| 07-RC24 | `scope_tuple.py` 의 명령줄 진입점을 아무도 부르지 않는다. `angles.py` 것은 테스트만 부른다 | scripts/scope_tuple.py:121 · scripts/angles.py | 지움 | 앞의 것을 지우고 뒤의 것에는 테스트용이라고 적는다. **끝난 자리** — `15bbd9e7f` · `aee6dc488` | #581 |
| 04-RC24 · 05-RC13 · 07-RC19 · 14-RC2 · 17-RC23 | 앞 판정을 잇는 `--prior` 를 테스트만 부른다 | scripts/verdict.py:11 · 131 · 299 · 333 | 지움 | 인자 · `prior_of` · 관련 주석과 그것만 재는 테스트 갈래를 지운다. 42-RC3 과 같은 파일이라 PR 1 뒤에 한다. 테스트는 `test_e2e_verdict.sh:93–122` 의 `--prior` 케이스 둘과 `test_v1_verdict_line.sh:100` 의 `--prior` 항목이다. **끝난 자리** — `15bbd9e7f` | #581 |
| 07-RC20 | 없앤 옵션 둘의 이름을 짚어 거절하는 갈래를 테스트만 지나간다 | scripts/verdict.py:308 | 지움 | 지워도 일반 오류로 같은 종료 코드 2 가 난다. **끝난 자리** — `15bbd9e7f` | #581 |
| 04-RC20 | `--plan` 이 없어진 판이 도움말(v10)과 README(13.0.0)에서 다르다 | scripts/setup-qg.sh:148 | 고침 | 판 번호를 뗀다. **끝난 자리** — `aee6dc488` | #581 |
| 07-RC10 | 머리 글이 두 가지만 한다고 하지만 잠금 자리 · 앞 앱 내리기 · 오래된 폴더 정리도 한다 | scripts/setup-qg.sh:3 | 고침 | 세 가지를 더한다. **끝난 자리** — `aee6dc488` | #581 |
| 05-RC28 · 07-RC12 | 머리의 옵션 목록에 `--recritic-slot` 이 없다 | scripts/synthesize_findings.py:11–21 | 고침 | 한 줄 더한다. **끝난 자리** — `aee6dc488` | #581 |
| 07-RC7 | 머리 글이 `str.replace` 라고 하지만 코드는 한 번에 도는 `re.sub` 이다 | scripts/build_codex_prompt.py:5 · 16 | 닫음 | 이미 고쳐짐(#557) — 이 스크립트를 지웠다 | — |
| 07-RC8 | SKILL 의 옛 걸음 이름(Step 4.5)을 가리킨다 | scripts/check-review-scope.sh:7 · 10 · 53 | 고침 | Step 1b · Step 4 로 고친다. **끝난 자리** — `aee6dc488` | #581 |
| 07-RC11 | 이미 있는 소비자를 앞으로 올 것(PR4)으로 말하고, 받는 옵션 `--seal` 이 사용법에 없다 | scripts/resolve-topic.sh:13 · 39 · 199 | 고침 | 소비자를 `scope_tuple.py` 로 적고 사용법에 옵션을 더한다. **끝난 자리** — `aee6dc488` | #581 |
| 07-RC13 | 코드 파이프라인 SKILL 의 경로 가드를 본떴다고 하지만 거기에 그런 가드가 없다 | scripts/artifact_path_auth.py:5 | 고침 | 그 문장을 빼고 규칙만 남긴다. **끝난 자리** — `aee6dc488` | #581 |
| 07-RC14 | 라운드 상한을 동의 문구에 싣는다고 하지만 지금은 알리기만 한다 | scripts/artifact_max_rounds.sh:3 · README.md:134 · tests/test_artifact_critique_skill.sh:28 | 고침 | 「알림에 싣는다」 로 고친다. README 와 테스트 주석의 「동의 질문」 도 지금 이름으로 고친다. **끝난 자리** — `aee6dc488` · `24f5298b7` | #581 |
| 07-RC15 | 검사 줄로 거르는 것이 오케스트레이터라 하지만 게시 스크립트가 거른다 | scripts/secret-scan.py:5 | 고침 | 주어를 `publish-comment.sh` 로 바꾼다. **끝난 자리** — `0c070a577` | #581 |
| 07-RC17 | 스키마의 출처로 이름 없는 계획을 가리킨다 | scripts/synthesize_artifact_findings.py:31 | 고침 | 그 줄을 지운다. 칸은 agent 글과 코드에 있다. **끝난 자리** — `aee6dc488` | #581 |
| 새-2 | 스크립트의 주석과 오류 글이 정의 없는 원칙 번호를 쓴다(「Law 2 위반이다」 · 「P18」 · 「재결정 P23」 · 게시 요구 P1–P6) | scripts/angles.py:193 · 201 · scripts/artifact_branch_guard.sh:44 · scripts/artifact_max_rounds.sh:13 · scripts/resolve-topic.sh:121 · 178 · 212 · scripts/publish-comment.sh:8 · 39 · 67 · 147 · 190 · 243 | 고침 | 번호를 빼고 뜻을 짧은 말로 적는다. 오류 글은 같은 문장에 이미 있는 「자기 finding 자기 판정은」 뒤를 「허용하지 않는다」 로 맺는다. 준비 단계를 뜻하는 P2 · P2b 와 스크립트 주석의 「§」 · `AC` · `C` 번호는 둔다. codex 프롬프트 스크립트 셋의 P21 은 옮기는 작업이 그 파일을 지우며 없어진다. **끝난 자리** — `aee6dc488` | #581 |
| 05-RC12 | 한 실행이 여러 번 돌던 때의 말이 남았다(「iteration 사이에 다시 쓴다」) | skills/quality-pipeline/references/differential-test.md:221 · 260 | 고침 | 주석과 레퍼런스의 말만 지금 동작에 맞춘다. 인자와 파일 이름은 그대로 둔다(아래 36-RC7). `shared/test-selection/diff-test-results.py:9` 의 같은 주석은 E5 의 둘째 PR 로 넘긴다(바 절). **끝난 자리** — `24c5b344a` | #581 |

## 다. 두 skill · 레퍼런스 · agent 의 글

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 05-RC5 · 02-RC9 · 25-RC7 · 53-RC9 | 없는 철학 문서 · 없는 CLAUDE.md 조항 · 정의 없는 원칙 번호를 근거로 든다 | skills/quality-pipeline/SKILL.md:180 · 218 · 314 · 606 · 922 · 1478 · 1488 · 1628–1629 | 고침 | 번호와 인용을 빼고 까닭을 짧은 말로 적는다. spec-distill 쪽 같은 꼴은 정비 E6 · E7 의 몫. **끝난 자리** — `141efa4ab` | #581 |
| 25-RC5 · 25-RC6 · 25-RC19 · 05-RC24 | 한 문서에서 P 가 준비 단계 · 게시 요구 · 옛 원칙 셋을, R 과 E 가 둘씩을 뜻한다. 요구 색인이 가리키는 자리도 틀렸다 | skills/quality-pipeline/SKILL.md:146 · 1620 · 1642 · 1662 | 고침 | P 는 준비 단계에만 남기고 게시 요구는 말로 푼다. 규칙 R1–R6 은 이름으로 부른다. 준비 단계 제목은 테스트 10여 개가 찾으므로 두고, `test_v_requirements.sh:80–85` 를 같은 커밋에서 고친다. **끝난 자리** — `141efa4ab` | #581 |
| 25-RC10 · 28-RC12 | 어느 문서인지 대지 않고 「spec §5」 · 「spec §알려진 한계」 · `AC9` · `C1` 을 가리킨다 | skills/quality-pipeline/SKILL.md:142 · 167 · 202 · 1474 · 1489 | 고침 | 괄호를 빼고 필요한 것은 한 줄로 푼다. `(AC9)` 를 재는 `test_v_requirements.sh:145` 를 함께. **끝난 자리** — `141efa4ab` | #581 |
| 25-RC9 · 04-RC28 | 지적의 꼴을 「§10」 이라 부르는데 어느 문서에도 10절이 없다. `C7` · `AC11` 도 풀 곳이 없다 | skills/artifact-critique/SKILL.md:47 · 229 · 245 · 290 · 295 · 313 · 428 · agents/artifact-critic.md:3 · 45 · agents/artifact-adversarial.md:55 · README.md:36 | 고침 | 실제 제목(`## Output`)으로 바꾸고 번호를 뺀다. **끝난 자리** — `24c5b344a` · `6d935a663` | #581 |
| 05-RC6 | 세션 폴더가 매 실행 새로 만들어진다고 적는다 | skills/quality-pipeline/references/state-file-format.md:83 · 90 · 116 · skills/quality-pipeline/SKILL.md:87 · README.md:549 | 고침 | 「끝난 실행이면 새로 만들고, 아니면 두고 실행 파일만 지운다」 로 고친다. **끝난 자리** — `24c5b344a` · `6d935a663` · `24f5298b7` | #581 |
| 05-RC7 · 04-RC16 | `## 게시` 에 올 수 있는 줄 목록에 `failed: <사유>` 가 없다 | skills/quality-pipeline/references/state-file-format.md:73–78 | 고침 | 더한다. **끝난 자리** — `24c5b344a` | #581 |
| 05-RC10 | 게시 펜스의 `OUTCOME` 은 늘 같은 값이다 | skills/quality-pipeline/SKILL.md:1504 · 1514 · 1560 | 지움 | 자리 · 갈래 · 설명과 그것을 재는 테스트 줄을 지운다. 테스트 줄은 `test_publish_pipeline_wiring.sh:58 · 120 · 320 · 349–352` · `test_range_wiring.sh:203–213 · 419` · `test_plain_qg_templates.sh:71–75` 다. **끝난 자리** — `f804cfbbe`. 이 칸을 재던 단언 하나를 더 지우는 것은 사용자가 2026-12-27 에 승인했다 | #581 |
| 05-RC11 | 결과 줄을 검사하는 40줄이 세 펜스에 되풀이된다. 뒤의 둘에는 범위 줄만 온다 | skills/quality-pipeline/SKILL.md:1170–1392 | 고침 | 뒤의 두 펜스가 범위 줄만 받게 줄인다. 셋을 스크립트 하나로 모으는 것은 skill 크기 줄이기 E5 가 나눌 때 정한다. **끝난 자리** — `63217c753` | #581 |
| 18-RC16 | 앞에서 이미 지운 두 파일을 다시 지우는 펜스가 있고, 테스트들이 「여러 번 도는 실행」 을 말한다 | skills/quality-pipeline/SKILL.md:1329 · 테스트 일곱 | 지움 | 펜스와 그 테스트를 지우고 나머지 말은 「실행」 으로 고친다. `--iter 2 · 3` 케이스와 `test_diff_test_results.py` 의 `another_iteration` 은 남아 있는 인자 `--iter` 를 재므로 둔다. **끝난 자리** — `63217c753` · `fc97d8b76` | #581 |
| 05-RC19 | 없어진 「Stop」 선택지를 적고, D7 표의 머리가 바로 위 글과 다르다 | skills/quality-pipeline/references/differential-test.md:305 · 330 | 고침 | 「Stop ·」 을 빼고 표 머리를 「합성기에」 로 바꾼다. **끝난 자리** — `24c5b344a` | #581 |
| 05-RC20 | 들고 있으라는 값 셋이 뒤에서 쓰이지 않는다 | skills/quality-pipeline/SKILL.md:323 | 고침 | 쓰는 셋만 남긴다. **끝난 자리** — `141efa4ab` | #581 |
| 05-RC21 · 04-RC21 · 26-RC11 | 제목의 판 번호가 설치본과 다르다 | skills/quality-pipeline/SKILL.md:45 | 고침 | 제목에서 판을 뺀다. **끝난 자리** — `2d095c756`. 제목의 판 번호와 그것을 재던 확인 하나를 지우는 것은 사용자가 2026-12-27 에 승인했다 | #581 |
| 05-RC23 | codex 로그인 안내에 `OPENAI_API_KEY` 가 빠졌다 | skills/quality-pipeline/SKILL.md:619 | 닫음 | 이미 고쳐짐(#547 · #557) — 안내가 `codex login` 과 `codex login --with-api-key` 로 바뀌었다. `OPENAI_API_KEY` 를 더하면 틀린 안내가 된다 — 환경 변수만으로는 안 된다고 README 가 적는다 | — |
| 05-RC27 | 끝난 작업의 진행 상태가 실행 지침에 남아 있다 | skills/quality-pipeline/SKILL.md:610–612 | 닫음 | 이미 고쳐짐(#547) — 그 진행 상태 글을 지웠다 | — |
| 26-RC32 | 진입 표의 넷째 행이 다른 skill 여섯과 다르다 | skills/quality-pipeline/SKILL.md:30 · skills/artifact-critique/SKILL.md:29 | 고침 | 알릴 내용에 「정책 설정과는 무관하다」 는 사실을 더한다. #527 뒤에도 qg 의 두 곳과 `epic-conductor` 에만 없다. `epic-conductor` 는 정비 E7 의 몫. **끝난 자리** — `141efa4ab` · `24c5b344a` | #581 |
| 04-RC31 | 바로 아래 규칙을 「위」 라고 가리킨다 | references/e2e.md:48 | 고침 | 「아래」 로 고친다. **끝난 자리** — `24c5b344a` | #581 |
| 04-RC15 · 05-RC25 · 18-RC4 · 25-RC2 | 보안 리뷰어가 없어진 「Phase 1」 을 자기 자리로 적고, 쓰기 도구가 frontmatter 에서 금지됐다고 적는다 | agents/security-reviewer.md:3 · 25 · 120 | 고침 | 「보안 각도」 · 「쓰기 도구가 없다」 로 고친다. 옛 글을 줄째 무는 `test_gate_era_prose_absent.sh:42–45` 를 같은 커밋에서. **끝난 자리** — `24c5b344a` | #581 |
| 47-RC8 | 보안 리뷰어 테스트가 웹 금지의 근거 문장까지 문다 | tests/test_security_reviewer_persona.sh:151 | 고침 | 웹 금지는 그대로 둔다(#430). 근거 문장에서 번호 `(P21)` 만 빼고 151행을 같은 커밋에서 고친다. 까닭 문장(빼돌리는 길이 된다)은 계속 문다. **끝난 자리** — `24c5b344a` | #581 |

## 라. README · dependencies · switches · 소개 글

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 04-RC1 · 25-RC11 | README · 스크립트 주석 · 테스트 이름표가 CLAUDE.md 에 없는 조항(축 C 한계 · 상태 글머리 ②)을 근거로 든다 | README.md:9 · 25 · scripts/qg-gc.py:45 · scripts/angles.py:30 · scripts/verdict.py:183 · tests/test_plain_readme.sh:15 · tests/test_angle_coverage.sh:759 · tests/test_synthesize_recritic.sh:831 · 863 | 고침 | 인용을 빼고 한계와 규칙을 그 자리에서 말한다. **끝난 자리** — `6d935a663` · `fc97d8b76` · `24f5298b7` | #581 |
| 04-RC2 · 25-RC12 · 34-RC12 · 31-RC22 · 47-RC5 | 원칙 절이 정의 없는 번호로 규칙을 부른다 | README.md:5–65 | 고침 | 제목은 두고(테스트가 잰다) 본문을 「지키는 규칙과 지키는 장치」 로 다시 쓴다. 보안 보호 문장은 뜻을 줄이지 않는다. 이슈 #266 의 24번. 번호를 남기자던 앞선 결정보다 사용자의 S4 가 늦다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC29 | 원칙 절과 그 뒤 몇 문단이 영어다 | README.md:27–31 · 141 · 148–149 | 고침 | 한국어로 옮긴다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC30 | 같은 도구 목록을 두 번 적고, 지난 판의 경위를 길게 푼다 | README.md:18 · 22 · 59 | 고침 | 한 번만 적고 지금 동작만 남긴다. 리뷰어 표는 둔다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC12 | 폴더 정리가 `result.md` 의 시각만 본다고 읽힌다 | README.md:26 | 고침 | 그 구절을 뺀다. 코드는 폴더 안의 가장 새 시각을 쓴다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC13 | 폴더를 다시 셈하지 말라는 금지가 frontmatter 에 있다고 적는다 | README.md:24 | 고침 | 「agent 본문의 Forbidden 절과 테스트」 로 고친다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC10 | 파일 트리가 많은 파일을 빠뜨린다 | README.md:67 | 고침 | 폴더마다 한 줄로 줄인다. 다 채우면 다시 낡는다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC11 · 15-RC10 | codex 변환기의 출력 이름 셋 가운데 `docreview` 가 빠졌다 | README.md:99 | 고침 | 괄호를 뺀다. 정비 E5 가 `design` 갈래를 지우므로 값을 적지 않는다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC3 | 세션 폴더를 시작마다 지우고 다시 만든다고 적는다. 같은 README 안에서도 갈린다 | README.md:130 · 338 · 551 · 561 · scripts/setup-qg.sh:96 · 100 · scripts/qg-gc.py:5 · skills/artifact-critique/SKILL.md:192 · tests/test_qg_gc.py:857 · 900 · tests/test_skill_run_contract.sh:4 | 고침 | 05-RC6 과 같은 말로 고친다. 오래된 폴더 정리(GC)가 도는 때도 「세션 폴더를 새로 만들 때」 로 맞춘다. **끝난 자리** — `6d935a663` · `fc97d8b76` · `24f5298b7` | #581 |
| 04-RC5 · 07-RC9 · 29-RC1 | 정리 진단이 stderr 로 간다고 적는다(실제 stdout) | README.md:460 | 고침 | stdout 으로 고친다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC6 · 29-RC3 | 문서 비평의 라운드 상한 변수 이름이 어디에도 없다. 값이 0 이면 한 라운드도 돌지 않는데 그때 할 일이 SKILL 에 없다 | README.md:455 · scripts/artifact_max_rounds.sh:2 · 6 · tests/test_artifact_bounds.sh:24 | 고침 | README 의 조절 값 목록에 이름 · 기본 5 · 범위 1–10 한 줄. 0 은 1 로 올린다. **끝난 자리** — `afb324c01` | #581 |
| 04-RC7 · 29-RC13 | 끄기 변수의 정본이 이 절이라고 적는다. 도구가 읽는 정본은 `switches.md` 다 | README.md:485 | 고침 | 「변수마다 자세한 동작」 으로 바꾸고 정본을 가리킨다. **끝난 자리** — `6d935a663` | #581 |
| 29-RC2 · 30-RC6 · 47-RC2 · 51-RC2 | 설정 `env` 칸의 값이 스크립트에 닿는지 재지 않았다고 적는데, 같은 README 가 잰 기록을 댄다 | README.md:430 · 475 | 고침 | 잰 범위(헤드리스 실행 · 2.1.303)를 적은 문장 하나로 맞춘다. spec-distill 의 같은 문장은 정비 E6 의 몫, project-init 것은 E3 가 지운다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC17 | 의존 표에 codex · curl · pgrep/ps · 브라우저 MCP 가 없다 | dependencies.md | 고침 | 선택 의존 행을 더한다. **끝난 자리** — `6d935a663` · `8df817c35` | #581 |
| 04-RC18 | python 이 없으면 의존 확인에서 멈춘다고 적는데, 그 앞의 사전 검사가 이미 끊는다 | dependencies.md:10 | 고침 | README 와 같은 말로 맞춘다. **끝난 자리** — `6d935a663` · `8df817c35` | #581 |
| 04-RC19 | 소개 글이 「동작이 바뀐 테스트」 를 돌린다고 적는다. 실제는 변경에 영향받는 테스트다 | .claude-plugin/plugin.json:3 · README.md:3 · .claude-plugin/marketplace.json(레포 루트):11 · README.md(레포 루트):33 | 고침 | 네 자리와 글자를 무는 `shared/tests/test_charter_citations.sh` 를 함께 고친다. 루트 README 의 qg 소개는 정비 E2(#565)가 E4 의 둘째 PR 로 넘겼다. **끝난 자리** — `9416c32fa` | #581 |
| 04-RC22 | trivia 가 아니면 늘 codex 를 부른다고 적는다 | README.md:141 | 고침 | 「리뷰할 diff 가 있는 실행마다」 로 고친다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC23 | 리더보다 높은 등급은 늘 낮춘다고 적는다. 실제는 리더 Opus · 표 Fable 하나다 | README.md:167 | 고침 | 그 경우로 좁힌다. **끝난 자리** — `6d935a663` | #581 |
| 30-RC2 | 「skill 만 `subagent_type` 을 쓸 수 있다」 는 틀린 까닭을 든다 | README.md:185 | 고침 | 지금 참인 까닭(리더 세션이 차례와 판정을 쥔다)으로 바꾼다. **끝난 자리** — `6d935a663` | #581 |
| 04-RC9 · 29-RC8 | 훅이 없는데 skill 과 훅이 함께 꺼진다고 적었다 | README.md:428 | 닫음 | #515 가 훅을 더해 문장이 맞게 됐다 | — |

## 마. 테스트

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 17-RC1 | 테스트 넷의 `--emit-scanned` 가 읽은 파일이 아니라 자기 선언을 되뱉는다. 선언에 없는 파일을 재도 드러나지 않는다 | tests/test_plain_readme.sh:10 · test_plain_field_path.sh · test_plain_qg_templates.sh · test_plain_synth_output.sh(다섯째 `test_synthesize_ask_line.sh` 는 #527 이 지웠다) | 고침 | 본문의 경로 변수에서 목록을 내게 하고, `test_plain_readme.sh` 의 선언에 `scripts/review-diff.sh` 를 더한다. **끝난 자리** — `c932eb29f` | #581 |
| 17-RC2 | 비밀값을 묻지 않는지 보는 테스트가 한국어 문장 · agent 파일 · artifact-critique 를 보지 못한다 | tests/test_no_secret_prompts.py:34 | 고침 | 대상에 `agents/*.md` 와 `skills/*/SKILL.md` 를 넣고, 한국어 꼴을 더하고, 심은 문장을 잡는지 보는 케이스를 둔다. 없는 파일은 실패로 본다. **끝난 자리** — `c932eb29f` · `ce6e5aedb` · `abc44efc5` · `328bb2aca` | #581 |
| 18-RC12 | SKILL 에 Bash 전체를 허용해도 통과한다 | tests/test_skill_bash_allowlist_narrow.sh | 지움 | 같은 것을 `shared/entry/check_invocation_surface.py` 가 두 skill 모두에서 더 엄하게 막는다(사본에서 확인). 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 18-RC3 | 빈 범위 판정을 테스트 안에서 다시 짜 그 함수를 잰다. 실제 판정이 바뀌어도 통과한다 | tests/test_qg_false_clean_floor.sh:29 | 지움 | 세 갈래 모두 다른 테스트가 잡는다(사본에서 확인). 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 18-RC11 | codex 를 건너뛰었다는 문장이 없는지 보는 정규식이, 사이에 글자 n 이 있으면 지나친다 | tests/test_skill_codex_skip_prose.sh:31 | 고침 | `.*` 로 바꾸고, 심은 문장을 잡는 케이스를 더한다. **끝난 자리** — `c932eb29f` | #581 |
| 18-RC13 | 러너 수를 견주는 확인이, 모델이 읽는 자리(차등 테스트 레퍼런스)를 보지 못한다. 그 자리는 글이 두 줄로 나뉘어 있다 | tests/test_runner_adapters.sh:134 · skills/quality-pipeline/references/differential-test.md:175–176 | 고침 | 줄을 펴서 견준다. README 의 두 자리는 `6d935a663` 이 그 글을 빼서 없어졌고, 지금 견주는 자리는 레퍼런스 하나다. **끝난 자리** — `c932eb29f` | #581 |
| 17-RC21 | 없는 폴더 하나(`commands`)를 훑고 모델이 읽는 `references/` 는 빠졌다. 발견이 함께 든 `hooks/` 는 #515 뒤로 있는 폴더다 | tests/test_a20_tool_agnostic_scope.py:298 | 고침 | `commands` 를 `references` 로 바꾼다. `hooks` 는 둔다. **끝난 자리** — `c932eb29f` | #581 |
| 17-RC16 | 없어진 agent 의 부재와 러너의 실행 비트만 재면서 샌드박스를 지킨다고 말한다 | tests/test_codex_reviewer_frontmatter.sh:19 | 닫음 | 이미 고쳐짐(#557) — 이 테스트를 지웠다 | — |
| 17-RC18 | 빈 목록을 위해 180줄이 돈다 | tests/test_codex_backward_compat.sh · tests/codex-blessed-red.txt | 지움 | 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC24 | 같은 스크립트를 두 테스트가 나눠 잰다 | tests/test_guards_declaration_mapping.sh:3 | 지움 | 고유한 것(확장자 넷 · 탭 구분)을 `test_compute_test_scope_candidates.sh` 로 옮기고 지운다. 이 테스트를 부르는 `shared/tests/test_assert_behavior.sh:20` 의 주석은 E5 의 둘째 PR 로 넘긴다(바 절). 지움 표. **끝난 자리** — `15e528b65` · `13ce6e3aa` | #581 |
| 17-RC25 | 출력 칸을 두 테스트가 겹쳐 잰다 | tests/test_discover_spec_keys.sh | 지움 | 칸 집합 일치와 `spec_path` 부재를 `test_discover_spec.sh` 로 옮기고 지운다. 이 테스트를 이름으로 부르는 README 408행도 함께. 지움 표. **끝난 자리** — `15e528b65` · `70da10286` · `1a4d335ab` · `13ce6e3aa` | #581 |
| 18-RC14 | README 에 옛 문구가 없는지 재는 단언이 늘 통과한다 | tests/test_readme_scope_reconcile.sh | 지움 | 발견의 일부는 틀렸다 — 있는지 보는 단언도 다섯 있다. 그것도 README 의 글자를 무는 것이라 함께 지운다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC30 | 지운 스크립트가 돌아오지 않는지만 본다 | tests/test_precheck_retired.sh:36 · tests/test_agent_color.sh:3 | 지움 | 섞여 있는 세션 id 가드 확인은 `test_plain_synth_output.sh:163` 이 실제로 돌려 잰다. `test_agent_color.sh` 는 머리 글만 고친다. 지움 표. **끝난 자리** — `aaf2d0cc1` · `13ce6e3aa` | #581 |
| 17-RC5 · 18-RC8 | 찍지 않은 기준선을 왜 미뤘는지 적은 메모가 남아 있다. 읽는 곳이 없다 | tests/fixtures/baseline_capture_README.md | 지움 | 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC6 · 18-RC10 | 고정 파일이 자기 자신을 검사하고, diff 둘은 읽는 곳이 없다 | tests/fixtures/security-reviewer/ · tests/test_security_reviewer_behavior.py:13 | 지움 | 폴더와 그 케이스를 지운다. agent 본문을 재는 케이스는 남긴다(그쪽은 사본을 고장 내면 잡는다). 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC7 · 18-RC9 · 26-RC22 | 가짜 codex 여덟 개를 쓰는 테스트가 없다 | tests/mocks/mock-codex-{hang,auth-stderr,bad-json,exit1}.sh 와 spec-distill 의 넷 | 닫음 | 이미 고쳐짐(#557) — 가짜 codex 여덟을 지웠고 하한도 이미 2 다 | — |
| 17-RC17 | 없앤 표면의 이름 여덟이 없는지만 잰다 | tests/harness/test_skill_orchestration_behavior.sh:353 · 364 · 400 · 433 | 지움 | 그 단언만 지운다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC11 · 02-RC22 · 알림-1 | 머리의 근거가 모두 없어졌다(없는 폴더 `docs/handoff/` 포함). CLAUDE.md 를 보는 단언은 늘 통과한다 | tests/test_law2_prose.sh:6 · 18 · 75 · 86 | 지움 | CLAUDE.md 단언을 지우고 머리 글을 고친다. `test_governance_no_capability_caps.sh` 의 같은 꼴은 정비 E2 가 맡는다. 지움 표. **끝난 자리** — `aaf2d0cc1` · `13ce6e3aa` · `fc97d8b76` · `24f5298b7` | #581 |
| 18-RC15 | 없어진 상태 키가 없는지 재는 단언이 대상째 사라져 통과한다 | tests/test_setup_qg.sh:34 · tests/test_removed_plan_arg.sh | 지움 | 그 단언과 Case 3 을 지우고 머리 글을 고친다. 지움 표. **끝난 자리** — `aaf2d0cc1` · `13ce6e3aa` | #581 |
| 18-RC23 | 스스로 늘 참이라고 적은 단언이 있다 | tests/test_seal_no_side_effects.sh:47 | 지움 | `case_no_index_in_tree` 를 지운다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 18-RC28 | 비밀값 검사 테스트 둘이 도우미와 케이스를 나눠 갖는다 | tests/test_secret_scan_fp.py | 지움 | 겹친 케이스를 빼고 `test_secret_scan.py` 로 합친다. 보안 확인이라 고유 케이스는 모두 옮긴다. 지움 표. **끝난 자리** — `baa42539c` · `13ce6e3aa`. 앞의 것이 케이스를 옮긴 커밋이다 | #581 |
| 18-RC29 | 케이스 둘은 겹치고 하나는 다른 스크립트를 잰다 | tests/test_resolve_baseline.sh:172 · 196 · 337 | 지움 | 셋을 지운다. `--total` 은 `test_compute_test_scope_candidates.sh:96–102` 가 이미 재서 옮길 것이 없다. `case_detached` 가 보던 `degraded: yes` · `merge_base: -` 는 남는 케이스로 옮긴다. `same_as_head` 케이스는 출력 값을 재므로 둔다. 지움 표. **끝난 자리** — `15e528b65` · `13ce6e3aa` | #581 |
| 18-RC19 | 같은 동작을 두세 번 잰다 | tests/test_qg_gc.py:94 · 487 | 지움 | 잠금 경합 케이스를 하나로 줄인다. 옛 이름(`pipeline.md`) 폴더를 걷는 케이스 셋(48 · 149 · 181행)은 그대로 두었다 — 07-RC27 을 두므로 옛 이름은 재야 하고, 더 줄이는 것은 승인된 지움 표에 없다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 18-RC22 | 합성기 테스트끼리 같은 입력을 되풀이한다 | tests/test_verdict_vocabulary.sh:393 | 지움 | `test_synthesize_findings.sh:86–107` 과 입력 · 기대가 같은 케이스 셋(393 · 407 · 421행)만 지운다. 나머지와 `test_v_requirements.sh` 는 둔다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 18-RC21 | 보안 리뷰어의 같은 줄을 세 번 잰다 | tests/test_security_reviewer_persona.sh:54 · 62 · 149 | 지움 | `tools:` 줄을 재는 셋 가운데 하나(62행)와, 줄 전체 확인이 덮는 자원 고갈 확인 하나(140행)를 지운다. `tools:` 확인 둘(지금 54 · 147행)과 Severity 의 부분 글자 확인 여덟(지금 70–77행)은 그대로 두었다 — 보안 리뷰어의 확인이고 승인된 지움 표에 없다. 웹 도구 부재 단언(63행)은 그대로 둔다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |
| 17-RC26 | agent 넷의 도구와 모델을 레포 전체 테스트와 겹쳐 잰다 | tests/test_artifact_critic_frontmatter.sh 등 넷 | 닫음 | 다 겹치지는 않는다. 사본에서 `artifact-critic` 의 도구 목록에 `WebFetch` 를 더하면 이 테스트만 잡고, 견준 레포 전체 테스트 셋은 통과한다. `Bash` 와 `model:` 은 겹친다. 도구 목록을 지키는 보안 확인이라 그대로 둔다 | — |
| 18-RC17 | 주석이 낡았고 한 사람 컴퓨터의 경로를 증거로 든다. 같은 확인이 두 번 있다 | tests/test_verdict_vocabulary.sh:51 · 83 | 고침 | 주석을 몇 줄로 줄이고 경로를 뺀다. 사유 없는 not-certified 를 재는 단언 둘(86 · 280행)은 그대로 두었다 — 하나를 지우는 것은 승인된 지움 표에 없다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC20 | 머리 글과 뒤 주석이 반대로 말하고, 단언 넷이 같은 줄을 잰다 | tests/test_skill_drop_notice_consumed.sh:4 · 113 · 118 · 125 · tests/test_synthesize_promoted_findings.sh:188 | 지움 | 머리 글을 고치고 같은 줄을 재는 단언 넷(b1 · c · d3 · d5)을 둘(c · d5)로 줄인다. 지움 표. **끝난 자리** — `aaf2d0cc1` · `13ce6e3aa` · `24f5298b7` | #581 |
| 17-RC8 | 없어진 구조로 창을 설명한다 | tests/test_codex_result_banner.sh:28 | 고침 | 지금 제목으로 고친다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 17-RC10 | 경계의 이유로 든 줄이 없어졌고, 두 파일이 같은 낱말을 겹쳐 잰다 | tests/test_gate_era_prose_absent.sh:8 · 47 · tests/test_one_pipeline_surface.sh:48 | 고침 | 주석과 이름표를 고친다. 낱말은 모으지 않는다 — 소문자 `runtime gate` 를 SKILL 에 심으면 뒤의 파일만 잡는다. **끝난 자리** — `aaf2d0cc1` · `fc97d8b76` | #581 |
| 17-RC13 | 중단 방법이 러너마다 다르다고 적지만 셋이 같다 | tests/test_codex_runner_degrade_contract.sh:257 · 301 · 341 | 닫음 | 이미 고쳐짐(#557) — 이 테스트를 지웠다 | — |
| 17-RC14 | 따옴표가 엇갈려, 임시 폴더 이름에 빈칸이 있으면 깨진다 | tests/test_codex_runner_degrade_contract.sh:368 · 385 · tests/test_artifact_codex_reviewer.sh:164 · 181 | 닫음 | 이미 고쳐짐(#557) — 두 테스트를 지웠다 | — |
| 17-RC15 | 다른 두 테스트가 백스톱이 못 된다는 설명이 낡았다 | tests/test_codex_runner_no_effort_pin.sh:110 | 닫음 | 이미 고쳐짐(#557) — 이 테스트를 지웠다 | — |
| 17-RC19 | 레포 루트의 기본값이 한 칸 모자란다. 지금은 쓰는 곳이 모두 값을 넣어 드러나지 않는다 | tests/lib/codex_observation.sh:13 | 고침 | 한 칸 더하고 개수와 줄 번호를 뺀다. **끝난 자리** — `c932eb29f` | #581 |
| 17-RC20 | 주석의 실측값과 예가 낡았다 | tests/lib/reconstruct-skill.sh:12 · 18 · 31 · 95 | 고침 | 규칙만 남긴다. **끝난 자리** — `aaf2d0cc1` · `24f5298b7` | #581 |
| 17-RC22 | agent 수가 낡았다(지금 14개). 「도구 목록이 빈 agent」 도 없다 | tests/test_agent_frontmatter_keys.sh:453 · tests/test_agent_tools_lock_mutation.sh:94 · 162 · 192 | 고침 | 수를 뺀다. 조사가 적은 15도 지금은 틀리다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 17-RC27 | 파일 이름이 옛 skill 이름이다 | tests/test_critiquing_artifacts_skill.sh | 고침 | `test_artifact_critique_skill.sh` 로 이름만 바꾼다. 안의 글은 04-RC33 이 고치는 두 줄(PR 1) 말고 건드리지 않는다. 간결한 글 로드맵 E7 도 이 파일을 고친다. 그때 그쪽이 열려 있으면 기다리지 않고 알리고, 뒤에 머지하는 쪽이 새 이름의 파일에서 합친다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 17-RC28 | 걷은 게이트의 이름 갈래가 남아 있다 | tests/test_codex_gate_observation.sh:272 | 닫음 | 이미 고쳐짐(#557) — 그 갈래를 지웠다. 정비 E5 가 E6 으로 넘긴 31-RC77 의 한 자리도 함께 끝났다 | — |
| 17-RC29 | CLAUDE.md 에 없는 문구를 인용하고, 실패 글이 끝난 계획의 과제를 말한다 | tests/spike/test_codex_json_extraction.sh:23 · 195 | 닫음 | 이미 고쳐짐(#557) — 이 테스트를 지웠다 | — |
| 17-RC31 | 테스트 여덟이 레포 루트 밖에서 돌리면 실패한다 | tests/test_agent_color.sh 등 여덟 | 고침 | 머리에서 루트로 옮긴다. 원 발견의 일곱 가운데 지우는 파일 하나를 빼고, 같은 꼴 둘(`test_skill_codex_skip_prose.sh` · `test_synthesize_promoted_findings.sh`)을 더했다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 17-RC33 | 늘 빈 값만 받는 인자가 남아 있다 | tests/test_codex_prompt_untrusted_clause.sh · tests/test_e2e_docs.sh:73 | 고침 | 인자와 주석을 지운다. **끝난 자리** — `aaf2d0cc1`. codex 프롬프트 테스트 쪽은 #557 이 그 테스트를 지워 끝났다 | #581 |
| 18-RC5 | 출력 자리가 둘이라고 설명하지만 하나다 | tests/test_synthesize_disposition.sh:98 | 고침 | 설명만 고친다. 케이스는 산 동작을 잰다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC6 | 지금 쓰는 길을 「아직 켜지 않았다」 고 적는다 | tests/test_synthesize_recritic.sh:8 · 636 | 고침 | 지금 말로 고친다. 같은 경로를 가리키는 변수 둘(`B` · `SYNTH`)은 두었다 — 값이 같아 재는 것이 다르지 않고, 리뷰 뒤 고침은 테스트의 글만 바꾸기로 했다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC18 | 이미 고친 코드를 「고치기 전」 으로 말한다 | tests/test_qg_gc.py:123 | 고침 | 지금 보호하는 것을 적는다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC24 | 부르는 곳 없는 도우미와 곧바로 덮어쓰는 줄이 있다 | tests/test_qg_worktree_helper.sh:71 · 288 | 고침 | 둘을 지운다. 확인은 줄지 않는다. **끝난 자리** — `082823723` | #581 |
| 18-RC25 | 머리가 없어진 agent 와 입력을 말하고, 빈 케이스 설명 셋이 남았다 | tests/test_synthesize_promoted_findings.sh:2 | 고침 | 머리를 다시 쓰고 셋을 지운다. 80행의 옛 agent 이름도 고친다. **끝난 자리** — `aaf2d0cc1` · `fc97d8b76` | #581 |
| 18-RC26 | 주석이 스크립트의 낡은 줄 번호를 댄다 | tests/test_synthesize_artifact_findings.sh:357 · tests/test_synthesize_findings_adjudication.py:49 · 61 | 고침 | 함수 이름으로 바꾼다. 같은 꼴인 `test_verdict_vocabulary.sh` · `test_angle_coverage.sh` · `scripts/verdict.py` 의 줄 번호도 뺀다. **끝난 자리** — `aaf2d0cc1` · `fc97d8b76` | #581 |
| 18-RC27 | 머리 글 120여 줄이 고친 내력이고 지금 파일과 어긋난다 | tests/test_recritic_code_profile.sh:4 | 고침 | 무엇을 재는지 몇 줄로 줄인다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC30 | V1 부터 V12 까지 잰다고 하지만 V3 · V8 이 없다 | tests/test_v_requirements.sh:2 | 고침 | 둘이 사는 파일을 적는다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 18-RC32 | 없어진 commands 층을 전제하는 말이 셋, 없어진 옛 fallback 을 말하는 머리 글이 하나 있다 | tests/test_publish_surface_removed.sh:6 · tests/test_review_scope_composition.sh:271 · tests/test_one_pipeline_surface.sh:82 · tests/test_worktree.sh:8 | 고침 | 빼거나 지금 말로 고친다. `test_worktree.sh` 의 `HOME` 은 `setup-qg.sh` 를 부르는 동안만 사용자의 git 설정을 읽지 않게 하는 것이라(임시 레포를 만드는 단계는 읽는다) 두고 그 까닭을 적는다. **끝난 자리** — `aaf2d0cc1` · `fc97d8b76` · `24f5298b7` | #581 |
| 26-RC6 | SSH 별칭을 푸는 곳이 이 스크립트뿐이라고 적는다 | tests/test_gh_repo.sh:3 | 고침 | 「만」 을 빼고 짝을 가리킨다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 41-RC12 | 제목이 걷어낸 최소 판 검사를 말한다 | tests/test_detect_codex.sh:19 | 고침 | 제목에서 뺀다. 정비 E5 도 이 파일에 케이스를 더한다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 41-RC7 | `foo_test.py` · `bar.spec.ts` 이름과 머리 30줄 규칙을 직접 재는 케이스가 없다 | tests/test_compute_test_scope_candidates.sh:153 | 고침 | 케이스 셋을 더한다. **끝난 자리** — `15e528b65` | #581 |
| 46-RC9 | 세 빈틈 가운데 하나(준비 단계의 임시 폴더가 러너로 새는지)가 남았다 | tests/test_run_test_selection.sh:836 | 고침 | 러너가 받은 `TMPDIR` 을 재는 단언을 더한다. 둘째(캐시 위치)는 이미 어느 환경에서나 잰다. 셋째(`merge_check.py`)는 정비 E7 의 몫. **끝난 자리** — `15e528b65` | #581 |
| 46-RC10 | 중단 칸이 사유를 확인하지 않고, 임시 폴더 테스트에 두 칸이 없다 | tests/test_codex_runner_scratch_cleanup.sh:72 · tests/test_run_tmp_cleanup.sh | 닫음 | 이미 고쳐짐(#557) — 중단 사유를 보지 않던 테스트를 지웠다. 임시 폴더 테스트의 두 칸은 #567 이 41-RC4 와 함께 더했다 | — |
| 46-RC11 | 자기 임시 폴더를 통째로 지워, 대상이 남긴 것을 전체 실행이 보지 못한다 | tests/test_runner_adapters.sh:9 · tests/test_run_test_selection.sh:10 | 고침 | 지우기 전에 남은 이름이 없는지 본다. spec-distill 의 하나는 정비 E6 의 몫. **끝난 자리** — `c932eb29f` | #581 |
| 46-RC17 | 리뷰 중 남의 훅을 돌리지 않는지를 브랜치 하나로만 잰다 | tests/test_entry_safety_e1_e6.sh:354 | 고침 | 브랜치 둘을 합치는 칸에 같은 단언을 더한다. **끝난 자리** — `15e528b65`. 합치는 명령에서 훅 끄기만 빼는 고장으로는 실패하지 않는다. `git merge-tree` 와 `git commit-tree` 는 훅을 돌리지 않아서다. 합치기가 ref 를 만들고 합치는 명령에서 훅 끄기도 빼는 고장으로 쟀다. 둘 가운데 하나만으로는 통과한다 | #581 |
| 31-RC42 | 글 표지를 견줄 때 앞뒤 빈칸을 무시하고, 실행 폴더 확인이 한 가지 표기만 본다 | tests/test_heredoc_nonce.sh:85 · tests/test_slot_files.sh:623 | 고침 | 글자 그대로 견주고 `${RD}` 표기도 본다. 이슈 #377. **끝난 자리** — `c932eb29f` | #581 |
| 새-1 | 머리와 ⑤ 절의 설명이 범위 알림을 「모델이 그대로 내는 문구」 라고 부른다. #527 뒤로는 알릴 내용이다 | tests/test_plain_qg_templates.sh:4 · 44 | 고침 | 설명만 지금 말로 고친다. **끝난 자리** — `aaf2d0cc1` | #581 |
| 07-RC33 · 17-RC3 · 17-RC4 · 18-RC7 · 30-RC14 · 47-RC1 · 51-RC1 | 손으로 도는 시나리오 문서가 대부분 없는 단계 · agent · 결과를 적는다. 적힌 명령은 그대로 돌리면 실패한다 | tests/e2e-scenarios.md | 지움 | 파일째 지운다. 앞선 결정은 「그대로 둔다」 였고, 사용자가 2026-12-25 에 지우기로 다시 정했다. 지움 표. **끝난 자리** — `13ce6e3aa` | #581 |

## 바. 닫거나 넘기는 것

| 번호 | 발견 | 자리 | 처분 | 고치는 법이나 이유 | 어느 PR |
|---|---|---|---|---|---|
| 04-RC27 · 07-RC25 · 36-RC7 | 늘 1 인 반복 번호를 인자와 파일 이름에 나른다 | skills/quality-pipeline/SKILL.md:273 등 · scripts/review-diff.sh:4 · README.md:348 | 닫음 | 틀린 정보가 아니고, 걷으면 파일 이름 · 두 플러그인이 함께 싣는 스크립트 · 테스트가 모두 바뀐다. README 의 `<N>` 만 1 로 고친다(PR 2). skill 크기 줄이기 E5 가 나눌 때 원하면 함께 걷는다 | — |
| 04-RC26 · 06-RC13 | 문서 리뷰 엔진의 `generic` 프로필과 러너가 실리지만 부르는 skill 이 없다 | references/docreview-profiles/generic.md:16 | 닫음 | 엔진 테스트 여러 개(`shared/tests/fixtures/docreview/cases.sh` · `test_codex_profile_arg.sh` · 비신뢰 입력 절 테스트)가 이 자리를 재료로 쓴다. README 도 테스트만 읽는다고 적는다. 옮기면 정비 E5 가 고치는 파일까지 건드리고 얻는 것이 작다 | — |
| 05-RC15 | SKILL 이 쓰는 값에서는 걸릴 수 없는 각도 상태와 자기 판정 검사가 있다 | scripts/angles.py:39 | 닫음 | 합성기가 실제로 부르고, 모델이 다른 값을 적었을 때 리뷰어가 자기 지적을 판정하는 것을 막는다. 리뷰어 규칙이라 둔다 | — |
| 07-RC26 | 옛 인자를 알리는 갈래가 남아 있다 | scripts/setup-qg.sh:15 | 닫음 | 지금도 맞게 동작하는 안내다. 걷으면 「알리고 그대로 간다」 가 「멈춘다」 로 바뀐다 | — |
| 07-RC29 | codex 출력을 꺼내는 코드가 둘이다 | scripts/extract_codex_artifact_yaml.py:63 | 닫음 | 합치지 않기로 `shared/codex/codex_jsonl.py` 의 머리 글이 정했다(2026-08-17) | — |
| 07-RC30 · 46-RC19 | 등록된 worktree 인지 보는 코드가 둘이고 링크 경로의 케이스가 없다 | scripts/review-diff.sh:285 | 닫음 | 결과가 달라지는 입력을 찾지 못했다. 고치지 않는 코드에 케이스를 더하지 않는다 | — |
| 07-RC31 | gh 실패 글을 가르는 식이 두 파일에 있다 | scripts/publish-comment.sh:82 · scripts/discover-spec.sh | 닫음 | 둘 다 지금 맞고, 한쪽이 틀려도 안내 문장만 덜 자세해진다 | — |
| 31-RC32 | 끝난 설계 · 계획 문서도 리뷰 diff 에 든다 | scripts/doc_paths.py:36 | 닫음 | 경로로는 끝난 문서와 이번에 쓰는 문서를 가를 수 없다. 이슈 #267 의 12번 — 사용자가 2026-12-25 에 그대로 두고 닫기로 했다 | — |
| 31-RC43 | 게시 목록을 쪽 크기를 정하지 않고 읽는다 | scripts/publish-comment.sh:183 | 닫음 | 모든 쪽을 읽어 결과가 맞다. 이슈 #377 도 하지 않기로 적었다 | — |
| 31-RC27 | 이슈 #267 의 3 · 8 · 15 가 열려 있다 | skills/quality-pipeline/SKILL.md:420 | 닫음 | 할 일이 아니다. 대상이 없어졌거나 나누지 않기로 정했다. 이슈에도 이미 뺐다고 적혔다 | — |
| 31-RC28 · 31-RC31 | 이슈 #267 의 5 · 6 · 11 — 대기열 · 큰 실행 앞의 질문 · 보고서 요약이 없다 | skills/quality-pipeline/SKILL.md:420 · skills/quality-pipeline/references/state-file-format.md:13 | 닫음 | 새 기능이라 이 로드맵이 만들지 않는다. 이슈에도 뺀 항목으로 적혔다 | — |
| 31-RC54 · 47-RC7 · 51-RC10 | 보안 리뷰어에 웹 도구가 없다 | agents/security-reviewer.md | 닫음 | 사용자가 정한 일이다(#430 · 2026-08-02 설계의 C3). 다시 묻지 않는다. 지금 agent 는 14개이고 모두 도구를 좁혀 둔다 | — |
| 01-RC17 | 쓰는 코드가 없는 답 기록 폴더가 남아 있다 | docs/qg-intent-answers/ | 닫음 | #520(`29a7d602f`)이 아홉을 지웠다. 남은 하나는 도는 로드맵이 근거로 인용한다 | — |
| 17-RC32 | 없앤 agent 를 변이 대상으로 쓴다 | tests/test_agent_model_mutation.sh:61 | 닫음 | 지금은 `integration-reviewer.md` 를 쓴다 | — |
| 31-RC49 | 임시 폴더로 옮기지 못해도 이어 간다 | tests/test_setup_qg.sh:27 | 닫음 | 지금 코드에 멈추는 가드가 있다. PR 번호는 조사의 짐작이고 다시 확인하지 않았다 | — |
| 07-RC32 | `_has_plain` 이 두 합성기에 겹쳐 있다 | scripts/synthesize_findings.py | 닫음 | 이미 고쳐짐(#527) — 두 함수를 지웠다. 나머지 둘(세션 id 꼴 · 링크 확인)은 주석이 서로를 가리키고 셸과 파이썬이라 둔다 | — |
| 31-RC30 | 질문 하나에 부딪히는 답을 함께 고를 수 있다 | skills/quality-pipeline/SKILL.md:880 | 닫음 | 이미 고쳐짐(#527) — 정해진 질문 글과 선택지를 걷었다. 지적과 「그대로 둔다」 를 함께 골랐을 때 무엇이 이기는지는 SKILL 이 정해 둔다. 이슈 #267 의 10번은 #361 로 옮겨졌다 | — |
| 31-RC37 · 31-RC38 | 낮춘 지적 질문의 글과 게시 쪽 요구(#361)가 남아 있다 | skills/quality-pipeline/SKILL.md:876 · scripts/publish-comment.sh | 넘김 | 이슈 #361 과 화면 글 로드맵의 몫이다. #527 이 정해진 질문 글을 걷었다. 남은 것은 이 질문을 둘지와, 게시를 스크립트로 둘지 skill 로 둘지다 | — |
| #512 | 차등 테스트가 예제를 만드는 스크립트를 테스트로 돌려 틀린 `defect` 를 낸다 | shared/test-selection/run-test-selection.sh | 닫음 | 이미 고쳐짐(#531) — 셸 러너가 맡는 이름을 좁혔다. 이슈가 E4 에 맡긴 「후보 셋 가운데 고르기」 도 그 PR 이 정했고 이슈는 닫혔다 | — |
| 18-RC1 | 아무도 읽지 않는 값(`same_as_head`)을 게이트가 읽는다고 적는다 | shared/test-selection/resolve-baseline.sh:30 | 넘김 | 정비 E5 가 이미 맡았다 — 조사 결과의 E5 절에 있고 E5 의 처분표가 05-RC17 과 함께 「주석만 줄이고 출력 키는 둔다」 로 적었다(그쪽 PR 2) | — |
| 07-RC27 · 14-RC21 | 옛 판(4.x · 9.x)이 남긴 폴더를 알아보는 이름 넷이 남아 있다 | scripts/qg-gc.py:57 · scripts/setup-qg.sh:279 · README.md:547 | 닫음 | 틀린 정보가 아니라 지금도 도는 청소다. 지우면 오래 쓰지 않은 다른 기계의 옛 폴더가 저절로 치워지지 않는다. 주석이 적은 지울 조건(옛 폴더가 모두 24시간을 지났다)이 다른 기계에서도 찼는지 여기서 알 수 없다. 이 레포의 상태 폴더에는 그 이름이 0건이다 | — |
| 05-RC12 의 한 몫 | 두 플러그인이 함께 싣는 스크립트의 주석이 「같은 실행의 iteration 사이에 재사용된다」 고 적는다 | shared/test-selection/diff-test-results.py:9 | 넘김 | 정비 E5 의 둘째 PR 이 고쳤다(`137bc622f`). 그 폴더는 E5 의 예약이다. 나머지 두 자리는 나 절에서 E4 가 고친다 | E5 |
| 17-RC24 의 한 몫 | 주석이 E4 의 PR 2 가 지울 테스트(`test_guards_declaration_mapping.sh`)를 이름으로 부른다 | shared/tests/test_assert_behavior.sh:20 | 넘김 | 정비 E5 의 둘째 PR 이 고쳤다(`32f1e7528`). 주석이라 어느 쪽이 먼저 머지돼도 깨지는 것은 없다 | E5 |

## 버그 재현

2026-12-24 에 모두 임시 폴더의 사본이나 새로 만든 시험용 레포에서 했다. 2a 만 2026-12-25 에 했다. 여기 나온 스크립트는 그 뒤 지금 기준 커밋까지 바뀌지 않았다. 전체 테스트와 codex 는 돌리지 않았다. 「S」 는 `plugins/quality-gates/scripts` 다.

| # | 발견 | 명령(가장 작은 입력) | 나온 것 | 나와야 할 것 |
|---|---|---|---|---|
| 1 | 05-RC1 | 커밋 하나와 커밋 안 한 변경이 있는 레포에서 `S/review-diff.sh --mode session` 과 `--mode branch` | session 4파일, branch 2파일. SKILL 과 README 는 branch 가 더 넓다고 말한다 | 알림이 실제와 같다: 기본은 브랜치 전체 + 커밋 안 된 것, `branch` 는 커밋된 것만 |
| 2 | 42-RC3 | `python3 S/verdict.py --emit-args --reason kill-switch` | `qg-verdict-args: --new-failures 0 --reason kill-switch`. `--defect --reason error-axis --line` 은 `qg: defect · … 차등 새 실패 0 …` 이고 까닭이 줄에 없다 | 재지 않았다는 표시. `diff-test-results.py` 에 기준선이 모두 `unrun` 인 두 단위를 주면 결과 파일이 있어도 `new_failures: 0` 이다. 이때 `counts:` 는 `baseline_unrunnable: 2` 이고 나머지가 0 이다. 하나만 `unrun` 이면 나머지 칸에 수가 있다 |
| 2a | 42-RC3 | 테스트 둘 가운데 하나만 기준선이 `unrun` 인 결과(`degrade_causes: [baseline-unrunnable]` · `new_failures: 0`)와 막는 지적 하나를 `S/verdict.py --line` 에 | `qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · …`. 재지 못한 것이 있다는 말이 줄에 없다 | 일부를 확인하지 못했다는 표시 |
| 3 | 42-RC1 | 레포 A 의 `.claude/worktrees/qg-head-abcdefgh` 에 레포 B 의 worktree 를 두고 그 안에 커밋 안 한 파일을 만든 뒤 `S/qg-worktree.sh remove` | 종료 코드 0, 폴더째 없어짐. `create-baseline` 도 자기 자리에 있는 B 의 것을 지운다. 대조로 A 자신의 브랜치 worktree 는 2 로 거절한다 | 거절하고 까닭을 댄다 |
| 4 | 42-RC5 | 가짜 AWS 키를 본문에 넣고 `S/secret-scan.py` | 그대로 쓰거나 백틱으로 감싼 것은 막힘. HTML 주석 · `**` · 엔티티 · 역슬래시로 쪼갠 것은 `scan_ok: yes` | 화면에서 이어져 보이는 넷도 막힘 |
| 5 | 42-RC9 | `S/qg-worktree.sh memo-init` 뒤 `S/setup-qg.sh` 를 다시 실행 | `qg-memo.*` 폴더가 남는다 | 다음 시작이 치운다. 만들 때만 `TMPDIR` 을 주면 끝의 `memo-drop` 이 2 로 거절하고, 같은 `TMPDIR` 을 주면 0 으로 지운다(다시 잼) |
| 6 | 05-RC8 | `S/run_codex_reviewer.sh /dev/null "" out` 등 셋 | `{"codex_failed": true, "reason": …}`. 같은 스크립트의 다른 실패는 `meta:` 아래에 적는다 | `meta.reason` 에 까닭 |
| 7 | 05-RC22 | `ps` 가 실패하는 가짜를 PATH 앞에 두고 `S/e2e-state.sh boot --cmd 'sleep 6' --ready-log NEVER --timeout 1` | 종료 코드 5, `stop-failed:` 줄 없음, 앱은 살아 있음. 같은 기록으로 `stop` 을 부르면 그 줄이 나온다. `ps` 가 정상이면 `boot-failed: timeout-1s` 와 4 | `stop-failed:` 줄. 정리가 성공하면 `stopped:` 줄은 내지 않는다 |
| 8 | 05-RC26 | 없어진 인자를 주며 `S/setup-qg.sh --ensure` 를 두 번 | 둘째에는 없어진 인자 알림이 없다 | 실행마다 한 번 알림 |
| 9 | 31-RC40 | 쓰기를 막은 세션 폴더로 `S/with-suite-lock.sh <폴더> -- echo one` | `line 35: … Permission denied` 가 명령마다 나오고 겹침 기록은 없다 | 명령마다 까닭이 든 한 줄 |
| 10 | 37-RC9 | `python3` 가 글 없이 7 로 끝나게 하고 worktree 를 만듦 | `주인 기록을 남기지 못했다 — 계속한다: ` 뒤가 빈칸 | 종료 코드라도 적는다 |
| 11 | 04-RC5 | `DEVBREW_QUALITY_GATES_GC_VERBOSE=1` 로 정리 실행 | 진단이 stdout 으로 나온다 | README 가 stdout 이라고 적는다 |

05-RC2 · 05-RC3 · 05-RC4 · 04-RC33 · 41-RC4 는 글과 펜스를 읽어 확인했다. 모델이 따르는 글이라 명령으로 돌려 보지 않았다.

### 판정 줄을 읽는 곳

- 만드는 곳: `scripts/verdict.py` 의 `render_line`(226–245) · `--line` 이 네 값을 모두 요구하는 자리(325–329) · `--emit-args` 의 처음 값(360).
- 넘기는 곳: SKILL 의 kill switch 펜스(970) · 최종 판정 펜스(1170–1255) · 「없으면」 표(1159) · trivia 펜스(기본값 1278) · 빈 diff 펜스(기본값 1351)와 설명(1323), `differential-test.md` 의 D5 · D7 펜스.
- 읽는 곳: spec-distill 의 `qg_review_archive.py` 는 첫 `qg: ` 줄을 통째로 옮기고 판정과 사유는 `verdict:` · `reasons:` 줄에서 읽는다. `qg_review_state.py`(481 · 1476)와 `qg_review_file.py`(205 · 269 · 417)는 보이고 저장만 한다. 게시 펜스는 `qg: ` 로 시작하는지만 본다. 칸의 글자가 바뀌어도 깨지는 코드가 없다.
- 함께 고칠 테스트: `test_v1_verdict_line.sh` · `test_verdict_no_reread.sh` · `test_review_scope_composition.sh` · `test_synthesize_findings.sh`. 앞의 둘과 끝의 것은 `counts:` 줄이 없는 가짜 결과 파일을 써서 그 파일도 실제 꼴로 고친다. 꼴 설명은 README 363행이다.

### 늘 통과하는 테스트 — 사본을 고장 내 본 것

| 발견 | 고장 낸 것 | 결과 | 갈래 |
|---|---|---|---|
| 18-RC12 `test_skill_bash_allowlist_narrow.sh` | `allowed-tools` 를 `Bash` · `- Bash` · `Bash(bash:*)` · `Bash(* )` · `"Bash(*)"` 로 | 모두 통과. 글자 그대로 `Bash(*)` 만 잡는다. `shared/entry/check_invocation_surface.py` 는 두 skill 모두에서 전부 잡는다 | 지움 |
| 17-RC2 `test_no_secret_prompts.py` | 비밀값을 묻는 한국어 문장 넷, 보안 리뷰어와 artifact-critique 에 심은 영어 문장 | 모두 통과. quality-pipeline 에 심은 영어는 잡는다 | 고침 |
| 18-RC11 `test_skill_codex_skip_prose.sh` | 「Codex skipped: reason kill_switch」 | 통과. 사이에 n 이 없는 문장은 잡는다 | 고침 |
| 18-RC3 `test_qg_false_clean_floor.sh` | SKILL 의 `scope-empty` 를 모두 바꿈 · `verdict.py` 의 사유 목록에서 지움 · `check-review-scope.sh` 를 고장 냄 | 앞의 둘은 통과하고 다른 테스트가 잡는다. 셋째는 이 테스트와 `test_check_review_scope.sh` 가 함께 잡는다 | 지움 |
| 17-RC21 `test_a20_tool_agnostic_scope.py` | `references/e2e.md` 에 `pipeline.md` | 통과. `agents/` 에 심으면 잡는다 | 고침 |
| 18-RC13 `test_runner_adapters.sh` | `differential-test.md` 의 「10종도」 를 「7종도」 로 | 통과. README 39행을 바꾸면 잡는다 | 고침 |
| 17-RC6 `test_security_reviewer_behavior.py` | 보안 리뷰어의 출력 형식에서 칸 이름을 바꿈 | agent 본문을 보는 케이스가 잡는다 | 그 케이스는 남김 |
| 17-RC26 agent 넷의 frontmatter 테스트 | `artifact-critic` 의 도구 목록에 `WebFetch` | 이 테스트만 잡는다. 견준 레포 전체 테스트 셋(`test_agent_frontmatter_keys.sh` · `test_agent_model_unpinned_sweep.sh` · `test_model_tier_sites.sh`)은 통과한다 | 그대로 둠 |

## 앞선 결정

| 결정 | 어디 | 이 에픽에서 |
|---|---|---|
| 보안 리뷰어에 웹을 주지 않는다 | `docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md:118` · `2026-10-17-shared-review-engine-devices-design.md:81 · 181` · 이슈 #430 | 지킨다. 번호만 떼고 까닭 문장과 도구 목록 확인을 남긴다 |
| 판정은 한 줄로 보인다(사용자 결정) | 2026-10-03 인터뷰의 D24. 줄의 꼴은 `2026-10-08-qg-v10-rebuild-design.md:332` 에서 설계자가 정했다 | 한 줄은 그대로. 칸 하나의 글자만 바꾼다. 재지 않으면 0 이라는 결정은 찾지 못했다 |
| `e2e-scenarios.md` 를 그대로 둔다 | `2026-11-22-qg-review-only-design.md:553 · 573` | 사용자가 2026-12-25 에 다시 정했다: 파일째 지운다 |
| 잠금 감싸개에 새 알림 줄을 넣지 않는다 | `2026-11-24-qg-planted-text-suite-lock-design.md` AC22(353) · AC24(355) · 614 | 그 PR 의 범위 판단이었다. 이슈 #377 이 E4 에 맡겼으므로, 이미 내는 겹침 줄 끝에 기록하지 못한 까닭을 붙인다. 새 줄은 늘지 않는다. 잠금이 없어도 명령을 돌리는 동작은 지킨다 |
| 원칙 번호를 남긴다 | `2026-11-20-front-stage-restructure-design.md:221` | 뒤에 나온 S4(번호를 걷는다)를 따른다 |
| 비밀값 검사는 낯선 꼴을 못 잡는다고 받아들인다 | `2026-10-08-qg-v10-rebuild-design.md:640` | 아는 꼴을 쪼갠 것은 여기에 들지 않아 고친다 |
| codex 출력을 꺼내는 코드 둘을 합치지 않는다 | `shared/codex/codex_jsonl.py` 의 머리 글(2026-08-17) | 그대로 둔다 |
| `generic` 프로필을 부르는 곳 없이 싣는다 | `2026-09-27-review-stopping-criterion-design.md:76` · `2026-10-17-shared-review-engine-devices-design.md:446` | 그대로 둔다 |
| 반복 번호 인자를 걷지 않고 미룬다 | `2026-11-22-qg-review-only-design.md` 의 미룸 | 그대로 둔다. skill 크기 줄이기 로드맵이 나눌 때 정한다 |
| 설정 `env` 칸의 값이 스크립트에 닿는다(잰 기록) | `2026-11-18-official-switches-state-design.md:152` | README 의 「재지 않았다」 를 이 기록에 맞춘다 |

## codex 작업이 먼저 머지된다

브랜치 둘이 codex 를 부르는 길을 새 스크립트로 바꾼다. 리더끼리 이 둘을 먼저 머지하기로 했다(2026-12-25). 아래는 두 브랜치 끝에서 본 것이고, 그쪽이 더 바뀔 수 있으므로 머지된 글에서 다시 확인한다. 그때 대상이 없어진 행의 처분을 「닫음 — 이미 고쳐짐(PR 번호)」 으로 바꾸고 머리의 수를 고친다.

둘 다 머지됐다(#547 · #557, 2026-12-25). PR 1 이던 행 가운데 셋(05-RC8 · 04-RC33 · 42-RC11 의 행)은 위 가 절에서 닫음으로 바꿨다. PR 2(#581)이던 행 가운데 열둘도 나 · 다 · 마 절에서 닫음으로 바꿨다.

| 먼저 머지된 것 | 대상이 없어져 닫을 행 | 옮겨 간 자리에서 고칠 행 |
|---|---|---|
| `feature/codex-dispatch-check`(코드 리뷰) | 05-RC27 · 07-RC28 의 SKILL 문장. 05-RC8 은 코드 리뷰가 옛 러너를 더 부르지 않아 고칠 까닭이 없어진다. 42-RC11 은 새 길이 `.codex` 를 뺀 사본에서 codex 를 돌려 물음이 없어진다 | 05-RC23(로그인 안내가 새로 쓰였다 — 다시 읽는다) · 42-RC1 · 37-RC9(같은 스크립트가 바뀌었지만 두 버그는 남아 있다) |
| `feature/codex-doc-reviews`(문서 리뷰와 옛것 지우기) | 위에 더해 04-RC14 · 07-RC7 · 17-RC7 · 17-RC13 · 17-RC14 · 17-RC15 · 17-RC16 · 17-RC29 · 04-RC11, 07-RC3 · 07-RC28 의 러너 쪽, 17-RC33 의 codex 프롬프트 테스트, 46-RC10 의 중단 사유, 04-RC33(세 파일이 세션 폴더에 써지고 이름 목록과 `state-file-format.md` 도 맞다 — `f039a13f3`) | 42-RC1 · 37-RC9(`shared/worktree/qg-worktree.sh`) · 07-RC28 의 표 쪽(`switches.md` 의 은퇴 행과 README 줄) · 17-RC19 · 17-RC28 |

## 확인 못 한 것

- **42-RC11** — codex 가 리뷰할 레포의 `.codex/config.toml` 을 읽는지. codex 를 불러 재지 않았다. 머지된 코드로 복사본에 `.codex` 와 `.agents` 가 들지 않는 것까지 확인했다.
- **07-RC30** — 등록된 worktree 를 보는 두 코드의 결과가 달라지는 입력. 찾지 못했다. 그래서 고치지 않고 닫는 쪽으로 적었다.
- **31-RC49** 를 고친 PR 의 번호(#443 은 조사의 짐작이다). 지금 코드에 가드가 있는 것은 확인했다.
- 46-RC17 은 조사 때 고장 낸 자리가 그 파일에 없어 시험이 되지 않았고, 코드를 읽어 판정했다. #581 에서 쟀다(위 표의 46-RC17 행).
- 원칙 번호를 뗀 뒤의 글이 모델의 행동을 바꾸는지. 글과 테스트의 짝만 확인했다.

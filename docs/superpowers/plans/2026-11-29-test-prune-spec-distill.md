# 있는 테스트 정리 PR 4a — spec-distill 정리(시간 · 구조 · 받은 것) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 4a 판정 표(22행 + 받는 쪽 R1)대로 `plugins/spec-distill/tests/` 를 고친다. 대상 6 의 느린 파일에서는 시간이 드는 자리를 줄이고, 대상 5 의 두 파일은 임시 폴더 안에서만 쓰게 하고, 받은 확인 셋(merge_check 장면 19 · 19b · M6)을 고치거나 더하고, NG9 를 `test_state_root.sh` 로 합친다. 사라지는 확인은 4a-1 · 4a-8 두 자리뿐이고 `docs/removed-tests.md` 에 한 줄씩 적는다(설계 §7).

**Architecture:** #355(E4 PR 2)가 머지된 main 위에서 한다(과제 1 이 관문). 표의 행마다(관련 행은 묶어) 과제 하나다. 시간 고침은 확인 글을 바꾸지 않고 준비 · 호출 꼴만 바꾼다. 그래서 고치기 전 커밋(옛)과 고친 커밋(새)의 `git archive` 사본에 같은 변이를 걸어 ✗ 줄 집합이 같은지 견준다. 보안 행은 변이 넷(삭제 · 추가 · 반전 · 형태)과 양성 대조를 건다. 이력 주석 · 꼬리표는 마지막에 고친 파일 안에서 한 번 쓴다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · zsh · python3 3.9 · unittest · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §1 PR 4 · §3(준비물 고치는 길 ①–④ 와 조건) · §4 대상 4 · 5 · 6 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr4a-final.md` 의 「먼저 볼 것」 · 「PR 4a」 절(22행 + R1) · 「A 의 구체 주장 확인」 · 끝의 「사용자 답 (2026-11-29) — PR 4a」. 실측 근거(시간 · M6 사본 실행)는 같은 폴더 `table-pr4-a.md`(4a 절 · 부록 B). #337 목록은 `pr4-337-list.md`, 머지 순서는 `merge-order-notes.md`. 승인 줄은 설계문서 `## 지휘 기록` 의 「판정 표 승인 · 2026-11-29 · PR 4a」. 표의 행은 아래에서 `4a-<번호>` 로 부른다. 줄 번호는 main `3d0d6c4d6` 기준이고, 과제 1 이 합친 HEAD 에서 다시 맞춘다.

**사용자 답이 정한 것(바꾸지 않는다).** 4a-4 `test_team_write.sh` 둠 · 4a-8 B안(bash 는 both, zsh 는 only · none) · 4a-11 `test_conductor_sync.py` 둠 · 4a-18–20(conducting_loop · conducting_reference · interview_raw_source_entry)은 이 PR 에서 손대지 않음(4b-2 몫) · 4a-22 새 파일 열넷 둠.

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 17 Step 9(PR 본문 재료 — 승인 표 그대로 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행) |
| AC6 | 과제 1 Step 5(고칠 파일이 표의 행뿐) · 과제 17 Step 4(바뀐 파일 대조). 대상 6 의 spec-distill 일곱은 표의 4a-2 · 3 · 4 · 5 · 6 · 7 · 8 행이다 |
| AC7 | 과제 4 · 5 · 6 · 7 · 8 · 10 · 11 · 12 · 15 의 변이 표 |
| AC8 | 과제 3 Step 4(4a-1 한 줄) · 과제 9 Step 5(4a-8 한 줄) · 과제 17 Step 10(PR 번호 채움). 그 밖에 확인이 실제로 사라지는 자리가 생기면 멈추고 보고한다 |
| AC9 | 과제 14 Step 5 · 과제 17 Step 3(지운 파일 `test_hook_output_schema.py` 를 막는 문서에서 0건) |
| AC10 | 과제 3 Step 3(공유 락 여덟을 직접 돌림) · 과제 17 Step 3(§5 점검 · 테스트 다섯) |
| AC11 | 과제 16 |
| AC12 · AC14 | 과제 17 Step 4(금지 파일 · 판 올림 없음) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 4a 에는 넷째 줄로 줄인 글자 확인이 없다(과제 17 Step 9 에 그대로 적는다) |
| AC16 | 과제 12 Step 4 · 6(대상 5 둘이 작업 트리 · 고정 `/tmp` 에 쓰지 않는다) |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. 지휘자가 읽고 사용자에게 물을지 정한다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수 · 실행 꼴)를 바꾸는 것이다.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ | 4a-7 의 보안 변이 | 지휘자 목록의 보안 행에 4a-7 이 없지만, 변이 넷과 양성 대조를 건다 | 승인 표 4a-7 「보안 확인이 섞였는가」 칸이 「A 의 범위 그대로」 다(A: :51–52 · :81–83 · :86–123 · :146–148 · secret_* · profile_* → 변이 넷 + 양성 대조) | 실패 이름 집합 대조만 |
| K2 ✎ | 4a-8 B안의 범위 | 두 Z 절(:227–240 reviewing-brief · spec-review, :411– intent-sync) 모두에 건다. 대상은 only · both · none 세 꼴뿐이고, linked · hardlinked 는 두 셸에서 그대로 돈다 | 표 행이 두 절을 함께 들었다. 「칸 12 → 6」 은 첫 절만 센 수다 | 첫 절만 |
| K3 ✎ | zsh 가 없는 기계 | zsh 가 없으면 bash 가 only · both · none 을 모두 돈다 | B안대로만 하면 zsh 없는 기계에서 only · none 칸이 0 이 된다. 지금은 bash 칸이 그 꼴을 덮는다 | 알리고 건너뜀 |
| K4 ✎ | 새 복사 준비물의 사본 확인 | 한 번 지어 복사하는 준비물마다(4a-2 `mk` · `mknew`, 4a-10 `build`) 그 파일 안에 사본 격리 확인 하나를 둔다 — Total · 케이스 수가 하나씩 는다 | 설계 「테스트할 자리」 첫 줄. PR 2 · 5b 선례 | 구현 보고에만 |
| K5 ✎ | 4a-17 의 글 차례 | `"가%s/a가%s/b" % (home, w)` — 홈을 앞에, 레포 경로를 뒤에 둔다. 전제 단언(두 자리가 다름)도 둔다 | A 의 예시(레포 경로가 앞)는 레포 경로가 홈 아래면 두 자리가 같아져 max 변이를 못 잡는다. 홈을 앞에 두면 어느 기계에서도 갈린다 | A 의 차례 + 전제 단언만 |
| K6 ✎ | 4a-21 에서 옮기는 것 | `CLAUDE_PROJECT_DIR=<worktree>` 를 건 셸 진입 둘(`state-root` · `state-root-for <worktree 안 문서>`)을 `test_state_root.sh` linked_worktree 절에 더한다. python 안에서 부르던 두 꼴(`state_root(cwd)` · `state_root()`)은 옮기지 않는다 | CLI 가 같은 함수를 같은 인자로 부른다. 표 「그 변수 한 줄을 옮긴다」 | 넷 다 옮김 |
| K7 ✎ | 이력 꼬리표 쓸기의 범위 | 주석과 실패 메시지 안의 이력 꼬리(계획 · 과제 · 라운드 · 리뷰 지적 번호 · 커밋 해시 · 날짜+고침 · PR 번호)를 던다. 케이스 라벨 머리(`T15:` · `V2-OPT-a:` · `U3-T8c` · `F4/건너뜀:` 처럼 그 파일 안에서 케이스를 가르는 이름)와 요구 앵커(AC · § · J · M 번호), 단언 대상 글자, 제품 쪽 참조 이름은 둔다 | 지휘자 지시. 라벨 머리를 바꾸면 3,230줄 파일에서 라벨 대조가 쓸모없어진다 | 라벨 머리도 덜기 |
| K8 ✎ | 설계문서 `## 미룸` 의 M6 행(#355 가 더함 · 받는 곳 「E4 PR 4」) | 4a-17 이 들어가면 과제 17 에서 그 행을 지운다. 보류면 행을 두고 보고한다 | 받은 일을 끝낸 뒤에도 행이 남으면 다음 세션이 아직 남은 일로 읽는다(PR 1 · 5b 선례) | 「끝남」 표시 |
| K9 | 설계 §5 의 「`test_epic_conductor_skill.sh` 의 락 여덟」 | 설계문서 글은 고치지 않는다. 4a-1 뒤 그 기대가 없어진 것은 구현 보고와 PR 본문에 한 줄로 적는다 | 설계는 그때의 점검 목록이다. 기대는 곳 칸이 이미 「구현 보고에서 여덟을 직접 돌려 적는다」 로 받았다 | 설계 한 줄 고침 |
| K10 | 변이 자리 | 행마다 이 계획이 자리와 글자를 정한다(과제 본문). 옛에서 붉지 않으면 같은 갈래의 다른 자리를 고르고 까닭을 적는다 | 앞 PR 의 교훈 — 변이가 락의 전제를 공유하면 이빨을 못 잰다 | 구현자가 고름 |
| K11 | 4a-5 에서 묶을 보조 python | PATH 앞에 `python3` 를 세는 가짜를 두고 실측해, 많이 부르는 보조 python 부터 「줄어드는 초」 −10~20 띠에 닿을 때까지 묶는다. gate 실행은 프로세스 그대로 둔다 | 표 「묶음마다 한 프로세스 · gate 는 프로세스」. 173자리를 손으로 다 고르지 않는다 | 전수 |
| K12 | 4a-6 의 꼴 | 두 스캐너(ac8 · ac12)를 「파일 여럿을 한 번에」 로 바꾸고, 한 파일 함수는 그 위의 얇은 감싸개로 남긴다. `AC8_READ_ONLY=` 줄은 글자 그대로 둔다 | `shared/tests/fixtures/docreview/cases_ask.sh:326` 이 그 줄을 grep 으로 읽는다(없어지면 부재 단언이 공허해진다) | 스캐너를 새 파일로 |
| K13 | 4a-7 의 캐시 열쇠 | 경로가 열쇠다 — 다섯 실제 파일(SK · AT · ST · SI · PR)의 경로로 부를 때만, 처음 한 번 계산한 추출값을 쓴다. 사본 경로면 지금처럼 계산한다 | 변이는 언제나 사본 경로로 들어온다. 내용 체크섬은 프로세스를 하나 더 띄운다 | 내용 체크섬 |
| K14 | 4a-3 의 「실패를 먼저 보는 변이」 | 파일 안 변이 둘(budget · nonblock)의 바꿀 글자를 무해한 값으로 바꾼 메타 변이를 걸어, 낮춘 상한에서도 「변이 생존」 ✗ 가 나는지 본다 | 낮춘 상한이 거짓 「잡힘」 을 내지 않는지가 지킬 것이다 | 제품 변이만 |
| K15 | 기본 TMPDIR 한 바퀴 | 마무리에서 고친 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"`(`/var/…` 링크 꼴)로 한 번 더 돈다 | PR 2 의 C1(링크를 푼 경로를 못 알아봄)을 시간 재기 · 변이 · 지휘자 대조가 모두 놓쳤다 | 지휘자 TMPDIR 만 |
| K16 | 설계문서 합침의 같은 날 줄 | 「판정 표 승인 · 2026-11-29 · PR 4a」 줄은 main 의 2026-11-29 줄들 뒤에 둔다 | 줄에 시각이 없다. merge-order-notes 는 날짜 차례만 말한다(PR 5b 계획 K11 과 같다) | 그 줄들 앞 |
| K17 | 4a-14–16 의 꼴 | 14: 가짜 git(경계)이 표지 파일을 남기고 단언이 그 파일을 본다. 15: 가짜 git 둘(`fatal:` 없는 한 줄 · 빈 출력)과 side.py 경우 둘(`nofatal` · `empty`)을 더한다. 16: sticky.py 의 표준 오류를 파일로 받아, 단언이 실패하면 보인다 | 표 「양성 짝 · 확인 둘 · 표준 오류를 버리지 않음」 의 가장 작은 꼴 | — |
| K18 | 4a-12 의 사본 | 탐지기 사본은 `cp -L` 한 `detect_codex.sh` 와 그 옆 conf 하나뿐이다(scripts 폴더 전체를 뜨지 않음). `restore_conf` · 복원 trap · 「N5 잔여 위험」 주석은 지운다 | 탐지기는 `dirname "${BASH_SOURCE[0]}"` 의 conf 만 읽고 다른 파일을 source 하지 않는다(`shared/codex/detect_codex.sh:35–41`). 추적 conf 를 덮지 않으니 잔여가 없다 | scripts 전체 복사 |
| K19 | #355 · mail-retire 관문 | #355 가 머지 전이면 과제 1 에서 멈춘다. mail-retire 가 머지 전이면 과제 15(4a-17)만 건너뛰고 보고에 「4a-17 보류 — mail-retire 대기」 로 적는다 | 지휘자 지시 · 표 「먼저 볼 것」 | — |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 고치는 테스트 파일은 아래 「파일 표」 의 열다섯(지우는 `test_hook_output_schema.py` 포함)뿐이다. 4a-4 · 4a-11 · 4a-18–20 · 4a-22 의 파일과 그 밖의 파일은 건드리지 않는다. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **#337 표 밖 단언은 바이트 그대로 둔다** — `test_framing_raw_source.sh` 의 :144(overlap_unchanged 비교) · :147(secret_seed_rationale) · :211(sk5 변이 줄) · :223(sk16 변이 줄) · :36–44(OVERLAP_PIN). 줄이 옮겨 가도 글자는 같아야 한다(과제 8 Step 6 이 잰다).
- **사라지는 확인은 두 자리뿐이고 기록한다(설계 §7).** 4a-1 의 공유 락 루프(✓ 라벨 여덟)와 4a-8 B안이 빼는 Z 칸(첫 절 6칸 · 둘째 절 3칸의 라벨)이다. 둘 다 승인 표가 「고치면 잃는 확인: 없음」 으로 판정했지만, 확인이 다른 테스트로 옮겨지지 않고 사라지므로 `docs/removed-tests.md` `## 항목` 끝에 한 줄씩 적는다. 「지금 지키는 것」 에는 이미 지키던 자리의 경로를 적는다. 꼴은 그 파일 머리의 줄 꼴이다: `- 2026-11-29 · <테스트 파일 · 케이스> · 지키던 것: <한 문장> · 판정: <「값 대비 비용」 의 어느 줄> · 지금 지키는 것: <경로> · PR #<번호>`. 날은 지운 커밋의 날이고, PR 번호는 PR 을 연 뒤 같은 PR 의 다음 커밋에서 채운다(과제 17 Step 10). 옮긴 합치기(4a-21)와 같은 확인을 더 싼 꼴로 바꾼 것(4a-3 · 4a-5 · 4a-6 · 4a-7 · 4a-9 · 4a-12 · 4a-13)은 적지 않는다. 그 밖에 확인이 실제로 사라지는 자리가 생기면 멈추고 보고한다.
- **보안 확인**(표 「보안 확인이 섞였는가」 칸의 줄 범위)은 첫째 · 넷째 줄로 지우거나 줄이지 않는다. 준비 · 호출 꼴을 바꾼 보안 범위는 변이 넷과 양성 대조를 구현 보고에 싣는다(`docs/testing.md` 「망가뜨려 보기」).
- **변이 견주기의 꼴.** 과제 2 의 `mut.py` 로만 한다. 사본은 `git archive <커밋>` 을 `$W/m/<이름>/` 에 푼다(작업 트리를 고치지 않는다). 옛 = 그 과제의 고치기 전 커밋, 새 = 고친 커밋. 같은 변이를 같은 글자로 건다 — 자리가 0개면 무효다. 둘 이상이면 `nth` 로 하나를 짚고, 짚지 않았으면 무효다. 기대: 옛 ✗ 집합 = 새 ✗ 집합(확인 글이 그대로이니 같아야 한다). 변이 없는 두 사본은 실패 0 이어야 한다(양성 대조). **옛만 잡는 변이가 나오면** 그 과제의 고침이 이빨을 뺀 것이다 — 고침을 고쳐 다시 견준다. 고칠 수 없으면 멈추고 보고한다. 변이가 옛에서도 붉지 않으면 무효다 — 같은 갈래의 다른 자리를 골라 까닭을 적는다. 변이 전에는 커밋해 둔다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`.
- **같은 결과의 기준.** 셸 테스트는 ✓/✗ 라벨 목록(`^  [✓✗] ` 줄)과 `Total` 줄, python 은 `-v` 케이스 id 와 결과다. 과제마다 고치기 전(과제 2 기준값) · 뒤를 견준다. 다른 것은 그 과제가 정한 더함 · 뺌뿐이어야 한다.
- 새 파일을 만들지 않는다(`test_hook_output_schema.py` 를 지우는 것 말고). 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755 다.
- 판을 올리지 않는다 — 바뀌는 파일이 `plugins/spec-distill/tests/` · `docs/` 뿐이어야 한다(CLAUDE.md 판 올림 규칙의 제외). `plugin.json` · `CHANGELOG.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `docs/testing.md` · 제품 스크립트(`plugins/*/scripts/` · `shared/`)를 바꾸지 않는다 — 변이는 사본에서만 건다.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}` 로 쓴다. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh 다 — 파이프 종료 코드는 `bash -c` 안에서 잡는다. python 파일 읽기 · 쓰기에 `encoding="utf-8"` 를 쓰고, 긴 한글 줄은 인접 문자열로 나눈다. git 경로 꼴은 `'plugins/*/tests/*'` 다(`'plugins/*/tests'` 는 0건).
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일 · 받는 쪽 · 그 파일을 읽는 레포 락만 돈다. AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/10.2.0/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-sd-a --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`. 지휘자가 dispatch 에 다른 잠금 명령을 주면 그것을 따른다. 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다.
- git: 커밋은 pathspec 으로만 한다(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(spec-distill): …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>` 를 단다. 금지: `git stash` · `git checkout --` · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git. 격리 자리의 셸이 복합 명령을 막으면 스크립트 파일로 써서 `bash <파일>` 로 돈다.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-sd-a`)다. 기준값 · 보고 · 사본 · 진행 원장 사본은 그 아래 `W=$TMPDIR/e4-pr4a/` 에 둔다(worktree 가 세션 재개에 사라질 수 있다).
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus 다. 재기만 하는 걸음(과제 2)과 주석만 덜기(과제 16)는 Sonnet 을 허락한다(과제 머리에 적었다). 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 쓴 테스트 코드 · 계획이 정한 변이」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **복사한 레포가 견본을 가리키거나 index 가 낡는다.** 4a-2 의 클론 사본은 `origin` 이 `git@github.com:<owner>/r.git` 이어야 하고, 4a-10 의 사본은 견본 경로를 품지 않아야 한다. `cp -R` · `copytree` 사본은 inode · ctime 이 달라 `git status` 가 바뀐 파일로 볼 수 있다 — 사본 확인(K4)이 원격 주소 · 견본 경로 0 · `git diff-files --quiet` 0 을 잰다(과제 4 · 11).
2. **링크 꼴 TMPDIR.** `make_repo` 는 경로를 `realpath` 로 푼다(`raw_source_fixture.py:116`). 사본 자리를 풀지 않은 경로로 두면 `/var` 와 `/private/var` 가 갈려 단언이 어긋난다. 사본 자리도 `realpath` 로 풀고, 마무리에서 기본 TMPDIR(링크 꼴)로 한 바퀴 돈다(과제 11 · 17 Step 2).
3. **캐시가 낡은 값을 낸다.** 4a-7 의 캐시가 사본 경로에도 실제 파일의 값을 내면 변이가 「통과」 로 바뀐다 — 변이마다 `framing_fails` 의 전체 출력을 옛 · 새에서 견준다(과제 8 Step 4).
4. **한 프로세스로 묶은 스캐너가 파일 사이에 상태를 흘린다.** 4a-6 에서 앞 파일의 `bad` · `fences` · `cur` 가 다음 파일에 남으면 뒤 프로브가 거짓 ✗ · ✓ 를 낸다 — 파일마다 상태를 새로 잡고, 라벨 목록 대조와 변이(옛 = 새)로 본다(과제 7).
5. **B안이 zsh 없는 기계에서 only · none 을 잃는다.** zsh 가 없으면 bash 가 세 꼴을 모두 돈다(K3) — `PATH` 에서 zsh 를 뺀 실행으로 bash 의 세 칸이 도는지 본다(과제 9 Step 4).

---

## 파일 표

`plugins/spec-distill/tests/` 기준(다른 폴더는 레포 기준).

| 파일 | 맡는 일 | 과제 |
|---|---|---|
| `test_epic_conductor_skill.sh` | 4a-1 공유 락 루프 빼기 | 3 |
| `test_finish_pr_merge.sh` | 4a-2 `mk` · `mknew` 견본 복사 · 사본 확인 | 4 |
| `test_control_plane.sh` | 4a-3 시간 상한 둘 | 5 |
| `test_check_brief.sh` | 4a-5 보조 python 묶기 | 6 |
| `test_ledger_wiring.sh` | 4a-6 정적 스캐너 한 번 | 7 |
| `test_framing_raw_source.sh` | 4a-7 안 바뀐 파일의 추출 한 번 | 8 |
| `test_dispatch_profile_inline.sh` | 4a-8 Z 칸 B안 | 9 |
| `test_check_verbatim_coverage.sh` | 4a-9 rc · 출력 한 번 호출 | 10 |
| `test_roadmap_draft_entry.py` | 4a-10 클래스 견본 복사 · 사본 확인 | 11 |
| `test_detect_codex.sh` · `test_codex_findings_to_yaml.py` | 4a-12 · 4a-13 임시 사본에서만 | 12 |
| `test_merge_check.sh` | 4a-14–16 장면 19 · 19b | 13 |
| `test_state_root.sh` · `test_hook_output_schema.py`(지움) | 4a-21 · R1 | 14 |
| `test_conductor_status.py` | 4a-17 M6(mail-retire 뒤) | 15 |
| 위 파일 전부 | 이력 주석 · 꼬리표 | 16 |
| `docs/removed-tests.md` | 사라지는 확인 두 줄(4a-1 · 4a-8) · PR 번호 | 3 · 9 · 17 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 합침 충돌 · `## 미룸`(K8 · 리뷰 후속) | 1 · 17 |

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`$W/receivers.txt`): `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh`(코퍼스에 ledger_wiring) · `shared/tests/test_presence_corpus_behavior.sh`(spec-distill `tests/*.sh` 를 지킴) · `shared/tests/test_docreview_ask.sh`(`cases_ask.sh:326` 이 `^AC8_READ_ONLY=` 를 읽음) · `plugins/quality-gates/tests/test_run_test_selection.sh`(:569 가 roadmap_draft_entry 를 목록에 실음) · `shared/tests/test_no_new_duplication.sh` · 공유 락 여덟(과제 3).

---

### Task 1: 관문 · main 합침 · 줄 번호 다시 맞추기

**Model:** Opus(합침 충돌 풀이).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md`(충돌만)

- [ ] **Step 1: #355 머지 확인(K19)** — `gh pr view 355 --json state,mergeCommit`. `MERGED` 가 아니면 **여기서 멈추고** 지휘자에게 「PR 4a 과제 1 — #355 머지 대기」 를 보고한다(다른 과제로 가지 않는다). `MERGED` 면 `git fetch -q origin` 뒤 `git merge-base --is-ancestor <mergeCommit> origin/main` → 0.
- [ ] **Step 2: 다른 일 셋의 상태를 적는다** — `gh pr view 357 --json state,mergeCommit` · `git merge-base --is-ancestor origin/feature/roadmap-mail-retire origin/main`(mail-retire 는 PR 이 없을 수 있다 — `gh pr list --head feature/roadmap-mail-retire --state all --json number,state` 도 본다) · `gh pr list --head feature/test-prune-qg-b --state all --json number,state`. 결과를 `$W/gates.md` 에 적는다. #357 이 머지됐으면 4a-14–16 의 줄을 Step 5 에서 그 main 기준으로 맞춘다. mail-retire 가 main 에 없으면 과제 15 는 건너뛸 과제다.
- [ ] **Step 3: 합친다** — `git merge --no-edit origin/main`. 설계문서 충돌은 `merge-order-notes.md` 풀이로 푼다. 미룸 표는 모든 행을 한 표에 둔다(먼저 머지된 쪽 행이 위 · 표 안 빈 줄 없음). `## 판정` 은 하나이고 그 아래 `###` 은 머지된 차례다. `## 구현 대조 — ` 는 계획마다 한 절이다. 지휘 기록은 날짜 차례이고, 이 브랜치의 「판정 표 승인 · 2026-11-29 · PR 4a」 줄은 main 의 2026-11-29 줄들 뒤에 둔다(K16). 확인: `grep -c '^## 판정$'` = 1 · `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 구현 대조 — '` 가 `git show origin/main:<설계문서>` 의 같은 수와 같다 · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 가 없다. `docs/removed-tests.md` 는 이 브랜치에 줄이 없어 충돌이 없어야 한다. 다른 파일 충돌이 나면 고치기 전에 보고한다.
- [ ] **Step 4: 받는 곳이 「E4 PR 4」 인 미룸 행을 적는다** — 합친 설계문서 `## 미룸` 에서 받는 곳 칸(표의 마지막 칸)이 `E4 PR 4` 로 **시작하는** 행만 골라 `$W/deferred-pr4.md` 에 옮긴다. 칸 안 어딘가에 `PR 4` 가 든 행으로 고르지 않는다 — #355 의 M3 · M7 행은 받는 곳이 「없음 — … (사용자 2026-11-29 「M6만 PR 4로」)」 라 `PR 4` 를 품는다. 기대: 잡힌 행이 정확히 하나이고 그 행의 항목 칸에 `M6 shape` 가 있다(K8). 0개이거나 둘 이상이면 멈추고 보고한다. M3 · M7 행(항목 칸에 `M3 shape` · `M7 shape`)은 따로 `$W/deferred-m3m7.md` 에 글자 그대로 옮겨 둔다(과제 17 Step 7 이 견준다). 4a 의 행이 아닌 것(4b 몫)은 손대지 않는다.
- [ ] **Step 5: 표의 자리를 다시 연다(AC6)** — 표 22행 + R1 이 드는 줄(고칠 줄 · 보안 범위 · #337 표 밖 줄 · 받는 쪽)을 합친 HEAD 에서 열어 `$W/anchors.tsv`(행 · 표의 번호 · 지금 번호 · 같은 글인가)에 적는다. 이미 아는 어긋남(main `3d0d6c4d6` 실측): 4a-2 의 다른 레포 주소 장면은 :533–546 · 4a-12 의 덮고 되돌리기는 :66–75 · 4a-14 boundary 단언은 :654–655 · 19b 는 :674–692 · 4a-17 `Scrub` 은 #355 · mail-retire 가 옮긴다. 글이 달라진 자리가 있으면 그 행을 고치기 전에 BLOCKED 로 올린다.
- [ ] **Step 6: 합침 커밋 확인** — 합침 커밋이 생겼으면 그대로 둔다(따로 커밋할 것이 없다). 충돌을 푼 설계문서는 `git diff origin/main -- docs/superpowers/specs/2026-11-26-test-prune-design.md` 가 이 브랜치의 승인 줄 하나뿐임을 본다.

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기 둘은 계획이 정한 꼴대로 쓴다).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `B0` — 이 과제 시작 HEAD(`$W/B0`).
  - `$W/targets.txt` — 시간 재는 목록(레포 상대 경로 한 줄씩): 파일 표의 테스트 열다섯(`test_hook_output_schema.py` 는 앞에만 · `test_conductor_status.py` 는 과제 15 를 할 때만 뒤에도).
  - `$W/time.sh <목록> <결과 tsv>` — PR 5a 의 `…/files/tmp/e4-impl-qg/e4-pr5/time.sh` 를 복사하되, `.py` 는 `python3 -m unittest -q <경로>` 로 돈다(`test_conductor_status.py` 에는 `__main__` 이 없다). 칸: 파일 · real 초 · rc · 시작 부하 · 끝 부하.
  - `$W/before/<파일 이름>.labels` — 셸은 `^  [✓✗] ` 줄 전부와 `Total` 줄, python 은 `-v` 의 `^test_\S+ \(.*\) \.\.\. ` 줄(케이스 id · 결과).
  - `$W/mut.py <spec.json>` — spec: `{"commit": <커밋>, "name": <이름>, "edits": [{"file": <레포 상대>, "old": <글>, "new": <글>, "nth": <정수|없음>}], "cmd": [<인자>…]}`. `git archive <commit> | tar -x -C $W/m/<name>` 으로 뜨고(있으면 지우고 다시), edits 를 차례로 건다. `nth` 가 없으면 `old` 가 정확히 한 번 있어야 하고, 있으면 `nth` 번째 출현만 바꾼다(모자라면 무효). 무효면 rc 2 와 까닭을 낸다. 그 사본 안에서 `cmd` 를 `PYTHONDONTWRITEBYTECODE=1` 로 돌려 stdout+stderr 를 `$W/m/<name>.out` 에, ✗ 집합(셸 `^  ✗ ` 줄 · unittest `^(FAIL|ERROR): ` 줄)을 정렬해 `$W/m/<name>.fails` 에, rc 를 `$W/m/<name>.rc` 에 쓴다. edits 가 비면 양성 대조다.
  - `$W/pyshim/python3` — 부를 때마다 `argv[1:3]` 의 앞 60자를 `$PYSHIM_LOG` 에 한 줄로 적고 진짜 python3 로 `exec` 한다(과제 6 이 쓴다).

- [ ] **Step 1: 기준값** — `git rev-parse HEAD > $W/B0`. 파일 표의 테스트 열다섯을 하나씩 돌려 `before/<이름>.labels` 를 만든다(셸 `bash <경로>`, python `python3 -m unittest -v <경로>`). 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다).
- [ ] **Step 2: 계측기 확인** — `mut.py` 를 `test_detect_codex.sh` 하나로 시험한다. (가) edits 없이 → rc 0 · `.fails` 빈 파일. (나) `shared/codex/detect_codex.sh` 의 `emit_skip 'killswitch_config_invalid'` 첫 출현을 `emit_skip 'x'` 로 → `.fails` 에 malformed conf 두 줄. (다) 없는 글자 → rc 2. 셋 가운데 하나라도 다르면 계측기를 고친다.
- [ ] **Step 3: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`. rc 가 0 이 아닌 줄은 보고에 적는다.

### Task 3: 4a-1 — `test_epic_conductor_skill.sh` 공유 락 루프 빼기

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_epic_conductor_skill.sh:134-139` · `docs/removed-tests.md`(한 줄)

- [ ] **Step 1: 루프를 지운다** — `for f in test_invocation_surface.sh … test_inline_python_isolated.sh; do … done` 여섯 줄을 지운다. 다른 줄은 그대로 둔다.
- [ ] **Step 2: 돈다** — `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`. 기대: 실패 0. `before` 라벨과 견주어 빠진 것이 「공유 락 <이름> 가 통과한다」 여덟뿐이다.
- [ ] **Step 3: 공유 락 여덟을 직접 돈다(AC10)** — `shared/tests/` 의 `test_invocation_surface.sh` · `test_dispatch_disposition.sh` · `test_agent_input_slots.sh` · `test_plain_language_block.sh` · `test_skill_reference_pointers.sh` · `test_plugin_root_no_cwd_fallback.sh` · `test_skill_body_no_positional_tokens.sh` · `test_inline_python_isolated.sh` 를 하나씩 `bash` 로 돌려 rc 와 `Total` 줄을 `$W/shared-eight.tsv` 에 적는다. 기대: 여덟 모두 rc 0. 여덟 모두 `git ls-files -s` 로 100755 다(스위트가 따로 돈다는 근거).
- [ ] **Step 4: 기록 한 줄(AC8)** — `docs/removed-tests.md` `## 항목` 끝에: `- 2026-11-29 · plugins/spec-distill/tests/test_epic_conductor_skill.sh 공유 락 여덟 다시 돌리기 루프 · 지키던 것: 공유 락 여덟이 이 파일을 돌릴 때 함께 통과함 · 판정: 겹침(둘째 줄 — 여덟 모두 스위트에서 따로 돈다) · 지금 지키는 것: shared/tests/test_invocation_surface.sh · shared/tests/test_dispatch_disposition.sh · shared/tests/test_agent_input_slots.sh · shared/tests/test_plain_language_block.sh · shared/tests/test_skill_reference_pointers.sh · shared/tests/test_plugin_root_no_cwd_fallback.sh · shared/tests/test_skill_body_no_positional_tokens.sh · shared/tests/test_inline_python_isolated.sh · PR #<번호>`. 여덟 경로는 Step 3 에서 실제로 돈 파일 이름과 글자로 같아야 한다(`git ls-files` 로 확인). `PR #<번호>` 는 그대로 둔다(과제 17 Step 10).
- [ ] **Step 5: 커밋** — `test(spec-distill): epic_conductor_skill 이 공유 락 여덟을 다시 돌리지 않는다` (경로 둘).

### Task 4: 4a-2 — `test_finish_pr_merge.sh` 견본 복사

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_finish_pr_merge.sh:152-186`(`mk` · `mknew`) · 케이스 끝에 사본 확인 하나

**Interfaces:**
- Produces(이 파일 안):
  - `mk_tpl <old|new>` — 셸 루프 앞에서 한 번씩 부른다. 지금 `mk` · `mknew` 의 짓는 줄 그대로를 owner `tpl-<old|new>` 로 돌려 `$T/remotes/tpl-<…>/r.git` · `$T/tpl-<…>` 을 만든다.
  - `mk <owner>` · `mknew <owner>` — 이름 · 인자 · 출력(클론 경로)은 그대로다. 몸은 복사로 바꾼다: `mkdir -p "$T/remotes/$1" "$T/gh-$1"` → `cp -R "$T/remotes/tpl-<…>/r.git" "$T/remotes/$1/r.git"` → `cp -R "$T/tpl-<…>" "$T/$1"` → `git -C "$T/$1" remote set-url origin "git@github.com:$1/r.git"` → `git -C "$T/$1" update-index -q --refresh` → `printf '%s' "$T/$1"`. 하나라도 실패하면 `return 1`.

- [ ] **Step 1: 사본 확인을 먼저 쓴다(K4 — 계획이 쓴 테스트 코드)** — 셸 루프가 끝난 뒤(`finish` 앞)에 둔다. `mk iso-a` · `mk iso-b` 를 부른 뒤 다음을 단언한다. (0) 전제: `[ -d "$T/tpl-old/.git" ] && [ -d "$T/remotes/tpl-old/r.git" ]`(없으면 (3) 의 grep 이 오류로 빈 출력을 내 공허하게 통과한다). (1) 두 클론의 `git remote get-url origin` 이 각각 `git@github.com:iso-a/r.git` · `git@github.com:iso-b/r.git` 이다. (2) `git -C "$T/iso-a" diff-files --quiet` rc 0. (3) `grep -rlF "$T/tpl-old" "$T/iso-a" "$T/remotes/iso-a"` 가 빈 출력이다(`objects` 폴더 밖). (4) iso-a 에서 새 커밋을 `push origin HEAD:refs/heads/only-a` 하면 `remote_ref iso-a only-a` 는 값이 있고(양성 대조), `remote_ref iso-b only-a` 와 `git --git-dir="$T/remotes/tpl-old/r.git" rev-parse -q --verify refs/heads/only-a` 는 빈 값이다.
- [ ] **Step 2: 실패를 본다** — 지금 `mk` 로 돈다. 기대: (0) 전제가 ✗ 다(견본이 아직 없다). 나머지 단언의 결과도 적는다.
- [ ] **Step 3: `mk_tpl` · `mk` · `mknew` 를 위 Interfaces 대로 바꾼다.** 셸 루프 앞에서 `mk_tpl old` · `mk_tpl new` 를 한 번씩 부른다.
- [ ] **Step 4: 돈다** — `bash plugins/spec-distill/tests/test_finish_pr_merge.sh`. 기대: 실패 0. 라벨 목록은 `before` + 사본 확인 라벨뿐이다. zsh 가 없는 기계면 그 사실을 보고에 적는다.
- [ ] **Step 5: 사본 확인의 이빨(구현 보고)** — 새 커밋 사본에서 `mk` 를 셋으로 따로 망가뜨려 `mut.py` 로 돈다: (가) `remote set-url` 줄을 지움 → (1) ✗ · (나) `update-index` 줄을 지움 → (2) ✗ 또는 같은 파일의 다른 단언 ✗(어느 것인지 적는다) · (다) `cp -R "$T/remotes/tpl-old/r.git" …` 를 `ln -s "$T/remotes/tpl-old/r.git" …` 로 → (4) ✗. 망가뜨리지 않은 사본은 실패 0(양성 대조).
- [ ] **Step 6: 커밋** — `test(spec-distill): finish_pr_merge 가 PR 레포를 한 번 지어 복사한다`. 그 커밋을 `B4` 로 적는다.
- [ ] **Step 7: 보안 범위 변이 넷(AC7)** — 다른 레포 주소 거절(:533–546)이 지키는 `plugins/spec-distill/scripts/gh_repo.py` 에 옛(`B0`) · 새(`B4`)로 건다. 명령은 `bash plugins/spec-distill/tests/test_finish_pr_merge.sh`.
  - 삭제: `    if not same_repo(ref[1], origin):\n        raise GhStop("PR 주소의 레포(%s)가 origin(%s)이 아니다" % ("/".join(ref[1]), "/".join(origin)))\n` → 빈 글.
  - 추가: `return (a[0].lower(), a[1].casefold(), a[2].casefold()) == (b[0].lower(), b[1].casefold(), b[2].casefold())` → 같은 줄 끝에 ` or a[2].casefold() == b[2].casefold()`(repo 이름만 같아도 받음).
  - 반전: `    if not same_repo(ref[1], origin):` → `    if same_repo(ref[1], origin):`.
  - 형태: `a[2].casefold()) == (b[0].lower(), b[1].casefold(), b[2].casefold())` → `a[2]) == (b[0].lower(), b[1].casefold(), b[2])`(repo 대소문자를 가림 → 양성 짝이 깨짐).
  기대: 변이마다 옛 ✗ = 새 ✗, 넷 모두 ✗ 가 하나 이상이다. 변이 없는 두 사본은 실패 0. 결과 표를 `$W/mut-4.md` 에.

### Task 5: 4a-3 — `test_control_plane.sh` 시간 상한 둘

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_control_plane.sh:494`(`timed 10` → `timed 6.5`) · `:521`(`timed 10` → `timed 5`)

- [ ] **Step 1: 바꾼다** — 두 줄의 상한 숫자만 바꾼다. :494 의 `within "$out" 6` 판정은 그대로다 — 상한은 6 보다 커야 「6초 안에 끝남」 과 「멈춤」 을 가른다.
- [ ] **Step 2: 돈다** — 실패 0 · 라벨 목록이 `before` 와 같다. 커밋 `test(spec-distill): control_plane 의 멈추는 변이 둘을 낮은 상한으로 잰다` 를 `B5` 로 적는다.
- [ ] **Step 3: 메타 변이 — 낮춘 상한이 거짓 「잡힘」 을 내지 않는다(K14)** — 옛(`B0`) · 새(`B5`)에 건다. (가) 파일 안 `mutant budget 'STATUSLINE_BUDGET = 3.0' 'STATUSLINE_BUDGET = 60.0'` → `… 'STATUSLINE_BUDGET = 2.0'`(무해) → 「변이 생존: 상태줄 시간 예산」 ✗. (나) `mutant nonblock '…' 'os.O_RDONLY'` 의 새 글자를 옛 글자와 같은 `'os.O_RDONLY | os.O_NONBLOCK | getattr(os, "O_NOFOLLOW", 0)'` 로 → 「파이프를 막힘 없이 열지 않으면」 단언 ✗. 기대: 두 사본 모두 그 ✗ 가 난다.
- [ ] **Step 4: 보안 범위(:519–523 — O_NOFOLLOW · FIFO) 변이 넷(AC7)** — `plugins/spec-distill/scripts/control_plane.py` `read_capped` 에 옛 · 새로 건다.
  - 삭제: `os.O_RDONLY | os.O_NONBLOCK | getattr(os, "O_NOFOLLOW", 0)` → `os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)`(파이프에서 멈춤).
  - 추가: `        if not stat.S_ISREG(os.fstat(fd).st_mode):` → `        if not (stat.S_ISREG(os.fstat(fd).st_mode) or stat.S_ISFIFO(os.fstat(fd).st_mode)):`(파이프를 받음).
  - 반전: 같은 줄 → `        if stat.S_ISREG(os.fstat(fd).st_mode):`.
  - 형태: `getattr(os, "O_NOFOLLOW", 0))` → `0)`(링크를 따라감).
  기대: 옛 ✗ = 새 ✗, 넷 모두 ✗ 하나 이상, 양성 대조 실패 0. 결과를 `$W/mut-5.md` 에.

### Task 6: 4a-5 — `test_check_brief.sh` 보조 python 묶기

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_check_brief.sh`(보조 python 을 부르는 함수 · 블록만)

**Interfaces:**
- Produces(이 파일 안): 묶은 보조는 하나의 python 호출로 여러 값을 낸다 — 예: `skip_run` 이 `skip_json` 을 두 번 부르던 것을 한 번으로(`failures` 줄 · 구분 줄 `\x1e` · `advisories` 줄). 이름 · 인자 · 전역 출력 변수(`out` · `rc` · `fl` · `adv` · `nadv` 등)는 그대로 둔다.

- [ ] **Step 1: 어디서 python 이 뜨는지 잰다(K11)** — `PATH="$W/pyshim:$PATH" PYSHIM_LOG=$W/pyshim-before.log bash plugins/spec-distill/tests/test_check_brief.sh`. 로그를 꼴별로 세어 `$W/pyshim-before.tsv`(꼴 · 수)에 적는다. `check_brief.py gate` 줄은 묶지 않는 쪽으로 따로 센다.
- [ ] **Step 2: 고를 것을 정한다** — gate 가 아닌 꼴을 많은 차례로 줄 세우고, 위에서부터 고른다. 고른 꼴의 합이 줄일 python 수의 대부분(표 실측: python 1083번이 60초 가운데 49초)에 닿고, 어림이 −10~20 초 띠에 닿으면 멈춘다. 고른 꼴 · 그 꼴을 내는 함수 · 줄 범위 · 보안 범위(:92–137 · :200–210 · :370–400 · :680–690 · :940–995 · :1310–1320 — 합친 HEAD 의 번호)와 겹치는지를 `$W/batch-6.md` 에 적는다.
- [ ] **Step 3: 묶는다** — 고른 보조마다 python 호출을 하나로 묶는다. gate 실행(`python3 "$SCRIPT" gate …`)은 프로세스 그대로 둔다(종료 코드 · stdout · stderr 를 잃지 않게). 단언 줄의 글자는 바꾸지 않는다.
- [ ] **Step 4: 돈다** — 실패 0 · 라벨 목록이 `before` 와 같다. Step 1 을 `pyshim-after.log` 로 다시 돌려 고른 꼴의 수가 줄었음을 적는다. 커밋 `test(spec-distill): check_brief 의 보조 python 을 묶음마다 한 번 띄운다` 를 `B6` 로.
- [ ] **Step 5: 같은 결과의 이빨** — 묶은 보조마다 하나씩, 그 보조가 읽는 값을 바꾸는 변이를 `check_brief.py` 에 옛 · 새로 건다. 예: `skip_run` 을 묶었으면 건너뜀 advisory 를 내는 줄의 머리 `'건너뜀 — '` 를 `'건너뜀: '` 로 → F4/건너뜀 단언 ✗. 기대: 옛 ✗ = 새 ✗.
- [ ] **Step 6: 보안 범위와 겹친 묶음은 변이 넷(AC7)** — Step 2 에서 보안 범위와 겹친 묶음마다, 그 묶음이 재는 `check_brief.py` 갈래에 삭제 · 추가 · 반전 · 형태를 건다(자리와 글자를 `$W/mut-6.md` 에 먼저 적는다). 예(T7 의 audit_file 부재 · 없는 파일 fail-closed 를 재는 묶음이면): 그 갈래의 실패 append 를 지움 · 부재를 받는 조건을 더함 · 조건 반전 · 경로 검사를 `startswith` 로 느슨하게. 겹친 묶음이 없으면 「없음 — 묶음이 보안 범위 밖」 으로 적는다. 기대: 옛 ✗ = 새 ✗, 양성 대조 실패 0.

### Task 7: 4a-6 — `test_ledger_wiring.sh` 정적 스캐너 한 번

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_ledger_wiring.sh:133-353`(`ac8_scan` · `ac12_prose_scan` 과 그것을 부르는 루프)

**Interfaces:**
- Produces(이 파일 안):
  - `ac8_scan_many <파일>…` — python 한 번으로 받은 파일을 차례로 검사해 파일마다 `<rc>\t<파일>` 한 줄을 stdout 에 낸다(rc 는 지금 `ac8_scan` 의 종료 코드와 같은 값). 사유 줄은 지금처럼 stderr 로 낸다. 파일마다 `bad` · `fences` · `cur` 를 새로 잡는다.
  - `ac8_scan <파일>` — `ac8_scan_many` 를 파일 하나로 부르고 그 rc 를 돌려주는 감싸개.
  - `ac12_prose_scan_many` · `ac12_prose_scan` — 같은 꼴.
  - 프로브 루프 — 프로브마다 `$T/ac8-probe-<n>.md` 를 쓰고, 루프가 끝난 뒤 `*_many` 를 한 번 불러 결과를 같은 차례로 읽어 지금과 같은 라벨로 `ok` · `no` 를 낸다. `$GUARDED` 루프도 같은 꼴이다.
  - `AC8_READ_ONLY=` 줄은 글자 그대로 둔다(K12).

- [ ] **Step 1: 바꾼다** — 위 Interfaces 대로. 스캐너 몸의 판정 줄(정규식 · 조건)은 글자를 바꾸지 않고, 파일 하나를 보는 몸을 함수로 감싸 파일마다 부르게만 한다.
- [ ] **Step 2: 돈다** — 실패 0 · 라벨 목록이 `before` 와 차례까지 같다. `bash shared/tests/test_docreview_ask.sh` · `bash plugins/spec-distill/tests/test_begin_round_snapshot.sh` 도 실패 0. 커밋 `test(spec-distill): ledger_wiring 의 정적 스캐너를 프로브마다가 아니라 한 번 띄운다` 를 `B7` 로.
- [ ] **Step 3: 변이 넷 × 스캐너 둘(AC7)** — 옛(`B0`) · 새(`B7`)에 건다. ac8 과 ac12 에 같은 줄(`FENCE = re.compile(…)`)이 있으니 그 줄은 `nth` 로 짚는다(ac8 = 1, ac12 = 2).
  - ac8 삭제: `        if ">" in ln.replace("2>&1", "").replace("&>", ">"):\n            bad.append("넘기기: " + ln.strip()[:120])\n` → 빈 글.
  - ac8 추가: `if m.group(1) not in READ_ONLY and GUARD not in "\n".join(joined[:i]):` → 같은 줄의 `:` 앞에 ` and m.group(1) != "decide"`.
  - ac8 반전: `"scan": ln == "```bash"` → `"scan": ln != "```bash"`.
  - ac8 형태: `FENCE = re.compile(r'^[ \t]*(`{3,}|~{3,})')`(nth 1) → `FENCE = re.compile(r'^[ \t]*(`{3,})')`.
  - ac12 삭제: `    if FORM.search(body) and RULE not in body:` → `    if False:`.
  - ac12 추가: `    if p[0].startswith("**원장 쓰기 전 확인.**"):` → `    if p[0].startswith(("**원장 쓰기 전 확인.**", "- ")):`.
  - ac12 반전: `and RULE not in body:` → `and RULE in body:`.
  - ac12 형태: `ITEM = re.compile(r'^[ \t]*(?:[-*+] |\d+[.)] )')` → `ITEM = re.compile(r'^[ \t]*(?:[-*+] |\d+[.] )')`.
  기대: 변이마다 옛 ✗ = 새 ✗, 여덟 모두 ✗ 하나 이상, 양성 대조 실패 0. 결과를 `$W/mut-7.md` 에.
- [ ] **Step 4: 파일 사이 상태(Review Focus 4)** — 새 사본에서 프로브 차례를 뒤집어(루프 목록을 거꾸로 쓴 사본) 돌려도 라벨 집합(차례 무시)이 같다.

### Task 8: 4a-7 — `test_framing_raw_source.sh` 안 바뀐 파일의 추출 한 번

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_framing_raw_source.sh:48-169`(`framing_fails` 의 추출 줄만) · 그 앞에 실제 파일 추출값을 한 번 계산하는 자리

**Interfaces:**
- Produces(이 파일 안): 실제 파일 다섯의 추출값(`s1` · `s2` · `sk` · `sec_s` · `sj` · `ex1` · `rec` · `ext` · `shl` · `pin_s` · `dg` · seed_role 의 `join < "$si"` 두 값 · tpl_long_draft_redaction 의 `## 3` 추출 · tpl_separator_regex 와 secret_tokens 의 python 결과)을 첫 `framing_fails` 부름 전에 한 번 계산해 전역에 둔다. `framing_fails` 안에서는 받은 경로가 그 실제 경로와 같을 때만 전역 값을 쓰고, 다르면 지금 식 그대로 계산한다(K13). 단언 줄(`has … || echo …` · `[ "$pin_s" = "$OVERLAP_PIN" ] || echo …` · `{ … } || echo …`)은 글자 그대로 둔다.

- [ ] **Step 1: 변이마다 전체 출력을 남기는 계측(사본에서만)** — 옛(`B0`) 사본에 `expect_fail` · `expect_fail_sk` 의 `if` 앞에 `printf 'FF\t%s\t%s\n' "$want" "$(printf '%s' "$out" | sort | tr '\n' ' ')" >> "$FF_LOG"` 를 건 edits 로 돌려 `$W/ff-before.log` 를 만든다(`FF_LOG` 는 cmd 의 env 로 준다). 이 edits 는 Step 4 에서 새 사본에도 같은 글자로 건다.
- [ ] **Step 2: 바꾼다** — 위 Interfaces 대로. 실제 경로 비교는 함수 머리의 인자 다섯과 파일 머리의 `SK` · `AT` · `ST` · `SI` · `PR` 을 글자로 견준다.
- [ ] **Step 3: 돈다** — 실패 0 · 라벨 목록이 `before` 와 같다. 커밋 `test(spec-distill): framing_raw_source 가 바뀌지 않은 파일의 절을 한 번만 뽑는다` 를 `B8` 로.
- [ ] **Step 4: 실패 이름 집합 대조(Review Focus 3)** — 새(`B8`) 사본에 Step 1 의 계측을 같은 글자로 걸어 `ff-after.log` 를 만든다. 기대: `ff-before.log` = `ff-after.log`(변이마다 낸 이름 집합이 같다).
- [ ] **Step 5: 보안 범위 변이 넷(K1 · AC7)** — 옛 · 새에 intent-sync SKILL(`plugins/spec-distill/skills/intent-sync/SKILL.md`)의 비밀값 절로 건다. 명령은 그 테스트 파일이다 — 실제 경로의 캐시가 변이를 가리지 않는지가 이 대조의 몫이다(사본의 SKILL 이 바뀌면 그 사본의 실제 경로 값도 바뀌어야 한다).
  - 삭제: `` - `said-hunk-<k>.txt` `` 가 든 줄 하나 → secret_path ✗.
  - 추가: 비밀값 절의 `` `<KEY:...>` `` 바로 뒤에 `` · `<PASSWORD:...>` `` → secret_tokens ✗.
  - 반전: `가린 것이 없으면 그 줄을 내지 않는다` → `가린 것이 없어도 그 줄을 낸다` → secret_report_line ✗.
  - 형태: `### 비밀값 가리기 — 사용자의 말을 쓰기 전에` → `#### 비밀값 가리기 — 사용자의 말을 쓰기 전에` → secret_section ✗.
  기대: 옛 ✗ = 새 ✗, 넷 모두 ✗ 하나 이상, 양성 대조 실패 0. 넷 가운데 실제 파일에서 붉지 않는 것이 있으면 캐시가 사본 SKILL 의 바뀐 값을 못 본 것이다 — 고침을 고친다. 결과를 `$W/mut-8.md` 에.
- [ ] **Step 6: #337 표 밖 줄이 그대로다** — `git show B0:<파일>` 과 지금 파일에서 OVERLAP_PIN here-doc 본문 · overlap_unchanged 비교 줄 · secret_seed_rationale 줄 · sk5 · sk16 변이 줄을 글자로 뽑아 `cmp` 한다. 다섯 모두 같다.

### Task 9: 4a-8 — `test_dispatch_profile_inline.sh` Z 칸 B안

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_dispatch_profile_inline.sh:227-240`(첫 Z 루프) · `:411-438`(intent-sync Z 루프) · 머리말 :206–207 은 그대로 · `docs/removed-tests.md`(한 줄)

**Interfaces:**
- Produces(이 파일 안): 꼴 고르기 — bash 는 `both`, zsh 는 `only none`. zsh 가 없으면 bash 가 `only both none`(K3). intent-sync Z 는 bash `both linked hardlinked` · zsh `only none linked hardlinked`, zsh 가 없으면 bash 가 다섯 꼴 모두(K2).

- [ ] **Step 1: 바꾼다** — 두 루프의 `for shape in …` 목록을 셸에 따라 위처럼 고른다. 다른 줄은 그대로 둔다.
- [ ] **Step 2: 돈다** — 실패 0. `before` 라벨과 견주어 빠진 것이 첫 Z 의 `Z(bash·only)` · `Z(bash·none)` · `Z(zsh·both)` 칸(두 skill)과 intent-sync 의 같은 세 칸 라벨뿐이다. 커밋 `test(spec-distill): dispatch_profile_inline 의 Z 칸을 셸마다 회귀가 보이는 꼴로 줄인다` 를 `B9` 로.
- [ ] **Step 3: 머리말이 지키는 회귀를 남겼다(지휘자 지시)** — 펜스가 인라인 글롭으로 되돌아간 회귀를 사본에 심는다: `plugins/spec-distill/skills/reviewing-brief/SKILL.md` 와 `plugins/spec-distill/skills/spec-review/SKILL.md` 의 실패 분기 펜스에서 `clear_critic_outputs.sh` 를 부르는 줄을 `: > "$STATE_DIR/critic.txt"; for f in "$STATE_DIR"/critic-[0-9]*.txt; do : > "$f"; done` 로 바꾼다(줄 글자는 합친 HEAD 에서 그대로 옮겨 edits 의 old 로 쓴다). 옛(`B0`) · 새(`B9`)에 건다. 기대: 새의 ✗ 에 `Z(zsh·only)` · `Z(zsh·none)` 의 「글롭이 셸을 멈추지 않는다」 가 있다(두 skill). 옛 ✗ 가운데 새에 없는 것은 빠진 칸의 라벨뿐이다. 양성 대조 실패 0.
- [ ] **Step 4: zsh 없는 기계(Review Focus 5)** — 새 사본을 `PATH` 에서 zsh 를 뺀 폴더(`/usr/bin` · `/bin` 의 링크에서 `zsh` 만 뺀 폴더 — `test_detect_codex.sh` Case 7 의 꼴)로 돌린다. 기대: 실패 0, 「zsh 없음」 알림, 첫 Z 의 `Z(bash·only)` · `Z(bash·both)` · `Z(bash·none)` 라벨이 있다.
- [ ] **Step 5: 기록 한 줄(AC8)** — `docs/removed-tests.md` `## 항목` 끝에: `- 2026-11-29 · plugins/spec-distill/tests/test_dispatch_profile_inline.sh Z 칸 bash·only · bash·none · zsh·both(reviewing-brief · spec-review · intent-sync) · 지키던 것: 실패 분기가 그 셸 · 그 모양에서 critic 출력을 비우고 「비웠다」 고 보고함 · 판정: 겹침(둘째 줄 — 대표만) · 지금 지키는 것: plugins/spec-distill/tests/test_dispatch_profile_inline.sh 의 남는 Z 칸 bash·both · zsh·only · zsh·none(첫 Z 루프 :<줄> · intent-sync Z 루프 :<줄> — zsh 가 없으면 bash 가 세 꼴) · PR #<번호>`. `:<줄>` 은 이 과제 커밋의 두 `for shape` 줄 번호로 채운다. `PR #<번호>` 는 그대로 둔다(과제 17 Step 10). 커밋 `docs: dispatch_profile_inline 에서 뺀 Z 칸을 지운 테스트 기록에 적는다`(경로 하나).

### Task 10: 4a-9 — `test_check_verbatim_coverage.sh` rc · 출력 한 번 호출

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_check_verbatim_coverage.sh:15-16`(도우미) · 같은 인자로 `rc_of` 와 `json_of` 를 잇달아 부르는 자리(:60–61 · :460–461 · :484–485 와 같은 꼴 — 합친 HEAD 에서 모두 찾는다)

**Interfaces:**
- Produces(이 파일 안): `cv_run <payload> <state> <audit>` — 하위 셸 없이 부른다. `CV_OUT="$(python3 "$SCRIPT" "$1" "$2" "$3" 2>/dev/null)"; CV_RC=$?`. `rc_of` · `json_of` 는 남긴다(한 번만 부르는 자리는 그대로).

- [ ] **Step 1: 바꾼다** — 같은 세 인자로 `rc_of` 와 `json_of` 를 둘 다 부르는 자리마다 `cv_run` 한 번과 `rc="$CV_RC"` · `out="$CV_OUT"` 로 바꾼다. 단언 줄은 그대로 둔다. 정상 경로를 여러 번 재는 자리(:21 · :368 등)는 단언이 달라 그대로 둔다.
- [ ] **Step 2: 돈다** — 실패 0 · 라벨 목록이 `before` 와 같다. 커밋 `test(spec-distill): check_verbatim_coverage 가 한 번 불러 종료 코드와 출력을 함께 받는다` 를 `B10` 로.
- [ ] **Step 3: 변이 넷(AC7)** — `plugins/spec-distill/scripts/check_verbatim_coverage.py` 에 옛 · 새로 건다.
  - 삭제: `        if sid not in pay_ids:\n            result["missing_ids"].append(sid)\n            continue` → `        if sid not in pay_ids:\n            continue`.
  - 추가: `        if want and want in have:` → `        if want and (want in have or len(have) > 0):`.
  - 반전: `    if result["missing_ids"] or result["not_contained"] or result["unknown_ids"] or gated:` → `    if not (result["missing_ids"] or result["not_contained"] or result["unknown_ids"] or gated):`.
  - 형태: `unicodedata.normalize("NFC", s)` → `unicodedata.normalize("NFKC", s)`.
  기대: 옛 ✗ = 새 ✗, 넷 모두 ✗ 하나 이상, 양성 대조 실패 0. 결과를 `$W/mut-10.md` 에.

### Task 11: 4a-10 — `test_roadmap_draft_entry.py` 클래스 견본 복사

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_roadmap_draft_entry.py:42-70`(`Base.build`) · `Base` 에 사본 확인 케이스 하나

**Interfaces:**
- Produces(이 파일 안):
  - `Base.build(self, mode=…, split=…, state_extra=…, settings=…, split_value=…)` — 시그니처 · 돌려주는 속성(`self.tmp` · `self.repo` · `self.p` · `self.brief` · `self.audit` · `self.state`)은 그대로다. 열쇠 `(mode, split, state_extra, settings, split_value)` 마다 견본을 클래스에 한 번 짓고(`cls._tpl: dict` · 견본 뿌리는 `tempfile.mkdtemp()` 를 `os.path.realpath` 로 푼 곳 · `cls.addClassCleanup(shutil.rmtree, <뿌리>, True)`), 케이스마다 `shutil.copytree(<견본 repo>, <realpath(self.tmp.name)>/repo, symlinks=True)` → `git update-index -q --refresh` 를 한다. `self.p` 의 문자열 값 가운데 견본 repo 경로로 시작하는 것은 사본 경로로 바꾼다.
  - `split_value` 에 `{repo}` 가 든 열쇠는 견본을 쓰지 않고 지금처럼 케이스마다 짓는다(경로가 글에 박힌다 — 표 「절대경로 split_value 는 케이스마다」).
  - 견본에 견본 경로가 박히면(Step 1 의 사본 확인이 잡는다) 그 열쇠도 케이스마다 짓는다.

- [ ] **Step 1: 사본 확인을 먼저 쓴다(K4 — 계획이 쓴 테스트 코드)** — `TestEntry` 에 더한다:

```python
    def test_build_copies_share_nothing_and_carry_no_template_path(self):
        """build 의 사본 — 사본끼리 상태를 나누지 않고, 사본의 어느 파일에도 견본 경로가 없고, index 가 낡지 않았다."""
        self.build()
        first = self.repo
        self.append(self.brief, "\n첫 사본에만\n")
        self.build()
        self.assertNotEqual(first, self.repo)
        self.assertNotIn("첫 사본에만", Path(self.brief).read_text(encoding="utf-8"))
        self.assertEqual(subprocess.run(["git", "diff-files", "--quiet"], cwd=str(self.repo)).returncode, 0)
        tpl = [str(p) for p in getattr(type(self), "_tpl", {}).values()]
        self.assertTrue(tpl, "전제: 견본이 지어지지 않았다")
        left = [str(p) for p in self.repo.rglob("*") if p.is_file() and "objects" not in p.parts
                and any(t.encode("utf-8") in p.read_bytes() for t in tpl)]
        self.assertEqual(left, [])
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)                                           # 양성 대조 — 사본에서 진입이 돈다
```

  `_tpl` 값은 견본 repo 경로(`Path`)다 — Interfaces 대로 짓는다.
- [ ] **Step 2: 실패를 본다** — `python3 -m unittest -v plugins/spec-distill/tests/test_roadmap_draft_entry.py -k test_build_copies`. 기대: 「전제: 견본이 지어지지 않았다」 로 FAIL.
- [ ] **Step 3: `build` 를 Interfaces 대로 바꾼다.**
- [ ] **Step 4: 돈다** — 파일 전체 `-v`. 기대: OK · 케이스 id = `before` + 새 케이스 하나. 커밋 `test(spec-distill): roadmap_draft_entry 가 픽스처 레포를 열쇠마다 한 번 지어 복사한다` 를 `B11` 로.
- [ ] **Step 5: 사본 확인의 이빨(구현 보고)** — 새 사본에서 (가) `update-index` 부름을 지움 → `diff-files` 단언 ✗ 이거나 그대로 0(어느 것인지 적는다 — 0 이면 그 단언이 이 기계에서 낡음을 못 만든다는 사실을 적는다) · (나) copytree 를 견본 자리에서 바로 쓰게(사본 없이 `self.repo = <견본 repo>`) → 첫 사본 글 단언 ✗. 양성 대조 OK.
- [ ] **Step 6: 보안 범위(:432–477 — 링크 · `..`) 변이 넷(AC7)** — `plugins/spec-distill/scripts/state_path.py` `inside_root` 에 옛 · 새로 건다. 명령은 `python3 -m unittest -v plugins/spec-distill/tests/test_roadmap_draft_entry.py`.
  - 삭제: `    if ".." in str(path).split(os.sep):\n        return "'..' 성분이 있다"` → 빈 글(그 줄 끝 주석까지 old 에 넣는다).
  - 추가: 함수 몸 첫 줄 앞에 `    if str(path).startswith(os.path.abspath(str(root))):\n        return None\n`.
  - 반전: `        if os.path.islink(cur):` → `        if not os.path.islink(cur):`.
  - 형태: `str(path).split(os.sep)` → `str(path).split("\\")`.
  기대: 옛 FAIL 집합 = 새 FAIL 집합, 넷 모두 FAIL 하나 이상(`test_split_value_dotdot_stops` · `_parent_link_stops` · `_absolute_through_link_stops` 가운데), 양성 대조 OK. 결과를 `$W/mut-11.md` 에.

### Task 12: 4a-12 · 4a-13 — 대상 5 둘을 임시 사본에서만

**Model:** Opus.

**Files:**
- Modify `plugins/spec-distill/tests/test_detect_codex.sh:9-17`(백업 · 복원 · trap) · `:66-75`(malformed conf 둘)
- Modify `plugins/spec-distill/tests/test_codex_findings_to_yaml.py:52-57`

- [ ] **Step 1: detect_codex 를 바꾼다(K18)** — `$TMP/probe/` 를 만들고 `cp -L "$PROBE" "$TMP/probe/detect_codex.sh"` 한다. malformed conf 둘은 `"$TMP/probe/codex-killswitch.conf"` 에 쓰고 `bash "$TMP/probe/detect_codex.sh"` 로 돈다. `CONF_BACKUP` · `restore_conf` · trap 의 `restore_conf;` · 「N5 잔여 위험」 주석 넉 줄은 지운다(trap 은 `rm -rf "$TMP"` 만). 실제 `$CONF` 를 읽는 단언(:59 · :64)은 그대로 둔다. 단언 라벨은 그대로 둔다.
- [ ] **Step 2: codex_findings_to_yaml 를 바꾼다** — `test_auth_error_in_stderr(self)` 의 기본 인자 `tmp=Path("/tmp")` 를 없애고, `td = tempfile.TemporaryDirectory()` · `self.addCleanup(td.cleanup)` · `f = Path(td.name) / "sd_auth_stderr.txt"` · `f.write_text(…, encoding="utf-8")` 로 쓴다. `f.unlink()` 는 지운다. `import tempfile` 을 더한다. 단언은 그대로다.
- [ ] **Step 3: 돈다** — 두 파일 실패 0 · 라벨 · 케이스 id 가 `before` 와 같다. 커밋 `test(spec-distill): detect_codex · codex_findings_to_yaml 시험이 임시 폴더 안에서만 쓴다` 를 `B12` 로.
- [ ] **Step 4: 작업 트리에 쓰지 않는다(AC16 — 실패를 먼저 본다)** — 사본 둘(옛 `B0` · 새 `B12`)에서 `plugins/spec-distill/scripts/codex-killswitch.conf` 를 `chmod a-w` 한 뒤 `test_detect_codex.sh` 를 돈다(`mut.py` cmd 를 `bash -c 'chmod a-w plugins/spec-distill/scripts/codex-killswitch.conf && bash plugins/spec-distill/tests/test_detect_codex.sh'` 로). 기대: 옛은 malformed conf 단언이 ✗(덮어쓰지 못한다), 새는 실패 0. 고친 HEAD 의 작업 트리에서 두 파일을 돈 뒤 `git status --porcelain` 이 빈 출력이다.
- [ ] **Step 5: detect_codex 보안 범위 변이 넷(AC7)** — `shared/codex/detect_codex.sh` 의 식별자 검사에 옛 · 새로 건다(`$PROBE` 가 그 파일로 가는 링크라 사본의 `cp -L` 이 변이를 싣는다).
  - 삭제: `if [[ ! "$CODEX_KILL_SWITCH_VAR" =~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]; then\n  emit_skip 'killswitch_config_invalid'\n  exit 0\nfi\n` → 빈 글.
  - 추가: `=~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]` → `=~ ^[A-Za-z_][A-Za-z0-9_]*[[:space:]]*$ ]]`.
  - 반전: `if [[ ! "$CODEX_KILL_SWITCH_VAR" =~` → `if [[ "$CODEX_KILL_SWITCH_VAR" =~`.
  - 형태: `=~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]` → `=~ ^[A-Za-z_][A-Za-z0-9_]* ]]`.
  기대: 옛 ✗ = 새 ✗, 넷 모두 ✗ 하나 이상, 양성 대조 실패 0.
- [ ] **Step 6: codex_findings_to_yaml 변이 넷(AC7)** — `shared/codex/codex_findings_to_yaml.py` 에 옛 · 새로 건다. 명령은 `python3 -m unittest -v plugins/spec-distill/tests/test_codex_findings_to_yaml.py`.
  - 삭제: `        return bool(stderr_text and AUTH_ERROR_RE.search(stderr_text))` → `        return False`.
  - 추가: 같은 줄 → `        return bool(stderr_text and AUTH_ERROR_RE.search(stderr_text) and "authentication failed" not in stderr_text)`.
  - 반전: 같은 줄 → `        return not bool(stderr_text and AUTH_ERROR_RE.search(stderr_text))`.
  - 형태: `AUTH_ERROR_RE.search(stderr_text))` → `AUTH_ERROR_RE.match(stderr_text))`.
  기대: 옛 FAIL = 새 FAIL, 넷 모두 `test_auth_error_in_stderr` FAIL 을 품는다, 양성 대조 OK. 새 파일에 `'/tmp'` 글자가 0건이다(`grep -c "/tmp"`). 결과(Step 5 · 6)를 `$W/mut-12.md` 에.

### Task 13: 4a-14–16 — `test_merge_check.sh` 장면 19 · 19b

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_merge_check.sh` 장면 19(가짜 git 셋 · `side.py` · boundary 단언 둘) · 19b(sticky 실행 줄과 단언 둘). 줄은 과제 1 Step 5 의 `anchors.tsv` 를 따른다(#357 이 머지됐으면 그 main 기준).

**Interfaces:**
- Produces(장면 19 안 · K17): 가짜 git `fakegit-boundary` 가 끝나기 전에 `: > "$NG/boundary-ran"` 을 한다. 새 가짜 git 둘 — `fakegit-nofatal`(`echo "error: boom-nofatal" >&2; exit 1`) · `fakegit-empty`(아무것도 내지 않고 `exit 1`). `side.py` 의 `cands` 에 `"nofatal": [ng / "b"]` · `"empty": [ng / "b"]`, `FAKE` 에 `"nofatal": "fakegit-nofatal"` · `"empty": "fakegit-empty"` 를 더한다.

- [ ] **Step 1: 4a-14 — 실패하는 양성 짝을 먼저 쓴다** — `o="$(side boundary)"` 바로 앞에 `rm -f "$NG/boundary-ran"`, 그 뒤 boundary 단언 둘 다음에 `[ -e "$NG/boundary-ran" ] && ok "파일시스템 경계 경우에 가짜 git 이 돌았다(위 두 단언이 진짜 git 의 「레포 아님」 으로 공허하게 통과하지 않는다)" || no "…가짜 git 이 돌지 않았다"`. 돌려 이 단언이 ✗ 인 것을 본다(가짜 git 이 아직 표지를 남기지 않는다). 그다음 `fakegit-boundary` 에 표지 줄을 더하고 ✓ 를 본다.
- [ ] **Step 2: 4a-15 — 실패하는 확인 둘을 먼저 쓴다** — `o="$(side hint)"` 단언 뒤에 `o="$(side nofatal)"` → `assert_contains "$o" "nofatal merged=$NG/work-nofatal/tmp-merged" "fatal: 줄이 없는 실패도 git 밖으로 치지 않는다(전제)"` · `assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(error: boom-nofatal)" "fatal: 줄이 없으면 까닭은 마지막 줄이다"`, `o="$(side empty)"` → `assert_contains "$o" "empty merged=$NG/work-empty/tmp-merged" "빈 오류의 실패도 git 밖으로 치지 않는다(전제)"` · `assert_contains "$o" "$NG/b: git 밖인지 가리지 못했다(git rc 1)" "오류 글이 비면 까닭은 종료 코드다"`. 돌려 ✗(또는 `raised=KeyError`)를 본 뒤 Interfaces 의 가짜 git 둘 · side.py 경우 둘을 더하고 ✓ 를 본다.
- [ ] **Step 3: 4a-16 — 표준 오류를 버리지 않는다** — `o="$(python3 "$T/sticky.py" "$ROOT/plugins/spec-distill/scripts" 2>/dev/null)"` 를 `2>"$T/sticky.err"` 로 바꾸고, 19b 단언 둘 뒤에 `{ printf '%s' "$o" | grep -qF 'reraised Sticky' && printf '%s' "$o" | grep -qF '싣지 못했다(AttributeError)'; } || printf '      sticky 표준 오류: %s\n' "$(cat "$T/sticky.err")"` 를 둔다. 단언 수는 그대로다.
- [ ] **Step 4: 돈다** — 실패 0. `before` 라벨과 견주어 더해진 것이 Step 1 의 하나와 Step 2 의 넷뿐이다. 커밋 `test(spec-distill): merge_check 장면 19 의 양성 짝 · 까닭 갈래 둘을 더하고 19b 의 표준 오류를 보인다` 를 `B13` 로.
- [ ] **Step 5: 이빨(구현 보고)** — 새 사본에서 (가) side.py `FAKE` 의 `"boundary": "fakegit-boundary", ` 를 지움 → Step 1 단언 ✗ · (나) `plugins/spec-distill/scripts/merge_check.py` 의 `(fatal or lines[-1:] or ["git rc %d" % p.returncode])[0]` → `(fatal or ["git rc %d" % p.returncode])[0]` → nofatal 까닭 ✗ · (다) 같은 줄 → `(fatal or lines[-1:] or ["?"])[0]` → empty 까닭 ✗ · (라) sticky.py 의 `m._compare_command = stub` → `m._compare_command_x = stub` → 19b ✗ 와 함께 출력에 「sticky 표준 오류:」 줄이 실린다(그 줄이 비어 있지 않음을 적는다). 양성 대조 실패 0.

### Task 14: 4a-21 · R1 — NG9 를 `test_state_root.sh` 로 합치기

**Model:** Opus.

**Files:**
- Modify `plugins/spec-distill/tests/test_state_root.sh` linked_worktree 절(:112–123 뒤)
- Delete `plugins/spec-distill/tests/test_hook_output_schema.py`

- [ ] **Step 1: 받는 쪽 단언을 쓴다(K6)** — linked_worktree 절의 tracked 단언 앞에 넣는다: `mkdir -p "$T/F-wt/docs"; echo x > "$T/F-wt/docs/d.md"` 뒤에, `OUT="$(cd "$T/F-wt" && CLAUDE_PROJECT_DIR="$T/F-wt" python3 "$HELPER" state-root 2>"$T/err")"` → `assert_eq "$OUT" "$F/.claude/spec-distill" "linked_worktree: CLAUDE_PROJECT_DIR 가 worktree 를 가리켜도 state-root 는 본 체크아웃"`, 같은 꼴로 `state-root-for "$T/F-wt/docs/d.md"` → `"linked_worktree: CLAUDE_PROJECT_DIR 가 worktree 를 가리켜도 state-root-for 는 본 체크아웃"`. 이 절의 다른 단언 · 차례는 그대로다(`mktracked "$F"` 앞에 둔다).
- [ ] **Step 2: 돈다 · 커밋** — `bash plugins/spec-distill/tests/test_state_root.sh` 실패 0 · 라벨은 `before` + 둘. 커밋 `test(spec-distill): state_root 가 worktree 의 CLAUDE_PROJECT_DIR 에도 본 체크아웃을 내는지 잰다` 를 `B14` 로.
- [ ] **Step 3: 옮긴 뒤에도 잡는다(R1 · §6)** — `plugins/spec-distill/scripts/state_path.py` `state_root` 의 `    if cwd is None:\n        cwd = os.getcwd()\n` 뒤에 `    if os.environ.get("CLAUDE_PROJECT_DIR"):\n        return Path(os.environ["CLAUDE_PROJECT_DIR"]) / ".claude" / "spec-distill"\n` 을 더한 변이(지워진 훅의 옛 식)를 옛(`B0`) · 새(`B14`) 사본에 건다. 옛에서는 `python3 -m unittest -v plugins/spec-distill/tests/test_hook_output_schema.py` 가 FAIL, 새에서는 `env -u CLAUDE_PROJECT_DIR bash plugins/spec-distill/tests/test_state_root.sh` 의 Step 1 단언 둘이 ✗ 다(같은 명령에서 그 밖의 linked_worktree 단언은 ✓ — 옮긴 줄이 없으면 이 변이를 아무도 못 잡는다는 증거). 양성 대조 둘 다 실패 0. 결과를 `$W/mut-14.md` 에.
- [ ] **Step 4: 지운다** — `git rm -q -- plugins/spec-distill/tests/test_hook_output_schema.py`.
- [ ] **Step 5: 지운 이름을 찾는다(AC9)** — `git grep -n -F test_hook_output_schema -- CLAUDE.md docs/philosophy docs/plugin-authoring.md docs/testing.md docs/git-workflow 'plugins/*/README.md' 'shared/README.md' 'plugins/*/skills/*' 'plugins/*/references/*' 'plugins/*/agents/*' 'plugins/*/templates/*' 'plugins/*/tests/*' 'shared/tests/*'` → 0건. 양성 대조: 같은 명령을 `-F test_state_root` 로 돌리면 1건 이상이다. 기록인 자리(`docs/superpowers/**` · `docs/archive/**` · `CHANGELOG.md`)는 세지 않는다.
- [ ] **Step 6: 커밋** — `test(spec-distill): state_root 로 합친 NG9 시험 파일을 지운다` (경로 하나).

### Task 15: 4a-17 — `test_conductor_status.py` Scrub 에 M6 확인(마지막 갈래 과제)

**Model:** Opus.

**Files:** Modify `plugins/spec-distill/tests/test_conductor_status.py`(`class Scrub` 끝에 케이스 하나). 제품 코드는 고치지 않는다.

- [ ] **Step 1: 관문(K19)** — `git fetch -q origin` 뒤 `git merge-base --is-ancestor origin/feature/roadmap-mail-retire origin/main`(또는 그 브랜치의 PR 이 `MERGED`). main 에 없으면 **이 과제만 건너뛰고** 보고에 「4a-17 보류 — mail-retire 대기」 로 적은 뒤 과제 16 으로 간다. main 에 있으면 `git merge --no-edit origin/main` 으로 받는다(충돌은 과제 1 Step 3 의 풀이). 그 뒤 `test_conductor_status.py` 를 돌려 실패 0 을 보고, 이 파일의 `before` 라벨을 다시 만든다(`$W/before/test_conductor_status.py.labels` 를 덮는다).
- [ ] **Step 2: 확인을 쓴다(K5 — 계획이 쓴 테스트 코드)** — `class Scrub` 끝에 둔다. `CS.private_roots` 는 mail-retire 뒤의 이름이다(그 전에는 `CM.private_roots`).

```python
    def test_two_private_roots_in_one_word_cover_from_the_first(self):   # 한 낱말에 가릴 자리가 둘이면 앞쪽부터 가린다
        home, repo = str(Path.home()), str(self.w)
        text = "가%s/a가%s/b" % (home, repo)
        hits = {text.find(r) for r in CS.private_roots(self.w) if r in text}
        self.assertGreaterEqual(len(hits), 2, "전제: 두 자리가 같아 max 로 자르는 꼴과 가르지 못한다 — %r" % sorted(hits))
        out = CS.scrub(text, self.w)
        self.assertEqual(out, "가<경로>")
        self.assertNotIn(home, out)
        self.assertNotIn(repo, out)
```

- [ ] **Step 3: 돈다** — `python3 -m unittest -v plugins/spec-distill/tests/test_conductor_status.py`. 기대: OK · 케이스 id = (Step 1 의 `before`) + 새 케이스 하나. 지휘자 TMPDIR 과 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 둘 다에서 돈다. 커밋 `test(spec-distill): STATUS 가리기가 한 낱말의 개인 경로 둘을 앞쪽부터 가리는지 잰다` 를 `B15` 로.
- [ ] **Step 4: max 변이가 붉다(AC7)** — `plugins/spec-distill/scripts/conductor_status.py` 의 `tok[:min(hits)]` → `tok[:max(hits)]` 를 (가) 이 과제 앞 커밋 사본 · (나) `B15` 사본에 건다. 명령은 `python3 -m unittest -v plugins/spec-distill/tests/test_conductor_status.py -k Scrub`. 기대: (가) OK(옛 빈틈 — 아무 케이스도 못 잡음) · (나) 새 케이스 FAIL. 변이 없는 (나) 사본은 OK(양성 대조). `HOME` 을 TMPDIR 아래 폴더로 바꿔(레포 경로가 홈 아래가 되는 꼴) (나)를 다시 돌려도 새 케이스가 FAIL 이다(K5 의 차례가 그 꼴에서도 갈린다). 결과를 `$W/mut-15.md` 에.

### Task 16: 이력 주석 · 꼬리표 쓸기(AC11)

**Model:** Sonnet 허락(주석 · 메시지만 덜기). 리뷰는 Opus.

**Files:** Modify — 과제 3–15 가 고친 테스트 파일(지운 파일 빼고)의 주석 · 실패 메시지만

- [ ] **Step 1: 덜기 전 커밋** — `B16=$(git rev-parse HEAD)`.
- [ ] **Step 2: 꼴 목록으로 한 번 훑는다** — 파일마다 `git grep -n -E '과제 ?[0-9]+|Task ?[0-9]+|R[0-9]+ 계획 ?[0-9]+|계획 ?[0-9]+|\(round ?[0-9]+\)|round ?[0-9]+|qg iter ?[0-9]+|리뷰 지적|검수 지적|최종 리뷰|Review Focus ?[0-9]*|Deferred [0-9a-f]{8}|\b[0-9a-f]{8,40}\b|20[0-9]{2}-[0-9]{2}-[0-9]{2}|PR #[0-9]+|compounding|재조준' -- <파일>` 의 줄을 `$W/history.tsv` 에 적고 줄마다 가른다. 던다: 주석 · 실패 메시지 안의 이력 조각(예: `# R5 계획 3 — ` · `# N5 잔여 위험(round 2):` · `# 재조준(F1/C1 수정, 2026-08-17):` · `# F2 compounding:` · `# N6(round 2):` · 「뒤 Task 가 같은 함수에 항목을 더한다」 · `(Review Focus 1)`). 둔다(K7): 케이스 라벨 머리 · 요구 앵커(AC · § · J · M) · 단언 대상 글자 · 제품 쪽 참조 이름(그 낱말이 `plugins/spec-distill` 의 skills · references · scripts · agents · README 에 꼬리표로 나오면) · `# guards:` 줄 · 픽스처 글(문자열 안의 시험 데이터) · 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장(실제 우회 기록은 지키는 것 한 문장으로 줄여 남긴다 — 설계 §7 RC37). #337 표 밖 줄(Global Constraints)은 건드리지 않는다.
- [ ] **Step 3: 지운 이름을 부르는 주석이 없다** — 고친 파일의 주석에 지운 이름(`restore_conf` · `CONF_BACKUP` · `test_hook_output_schema` · 공유 락 루프)을 부르는 글이 없다(`git grep -n -E 'restore_conf|CONF_BACKUP|test_hook_output_schema'` → 0건).
- [ ] **Step 4: 주석 · 메시지만 바뀌었다** — 셸 파일은 `$B16` 과 지금 파일을 `bash -n` 으로 둘 다 통과시키고, `git diff "$B16" -- <파일>` 의 hunk 가 모두 `#` 주석 줄이거나 `ok` · `no` · `assert_*` 의 마지막(메시지) 인자뿐임을 사람이 읽어 보고에 싣는다. python 은 `ast.dump` 를 견주되 독스트링 · `msg=` 인자 · `assert*` 의 메시지 인자를 지운 꼴로 견준다(같아야 한다).
- [ ] **Step 5: 돈다 · 커밋** — 고친 파일을 다시 돌려 실패 0 · 라벨이 덜기 전과 메시지 글만 다르다(수 · ✓/✗ 같음). `test(spec-distill): 정리한 테스트에서 이력 주석과 꼬리표를 덜어 낸다`. 후보가 없던 파일은 「없음」 으로 보고한다.

### Task 17: 마무리 — 뒤 시간 · 기본 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** 걸음 1–5 Opus(Sonnet 허락: Step 1), 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` — K8 과 리뷰 후속이 있을 때만)

- [ ] **Step 1: 뒤 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets-after.txt" "$W/after-times.tsv"`(`targets.txt` 에서 지운 파일을 빼고, 과제 15 를 했으면 `test_conductor_status.py` 를 넣은 목록). 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로 만든다. 표의 「줄어드는 초」 가 음수인 행(4a-1 · 2 · 3 · 5 · 6 · 7 · 8 · 9 · 10)에서 뒤가 앞보다 작지 않으면 까닭(부하 · 흔들림 · 겹침)을 적어 지휘자에게 알린다. `test_hook_output_schema.py`(지움)와 `test_state_root.sh`(받음)는 따로 적는다.
- [ ] **Step 2: 기본 TMPDIR 한 바퀴(K15 · Review Focus 2)** — 고친 테스트 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돈다. 그 값이 링크 꼴(`/var/…` — `realpath` 와 다름)인지 먼저 적는다. 기대: 모두 실패 0. 붉으면 그 파일 · 단언을 적고 고친다 — 지휘자 TMPDIR 에서는 녹색이던 것이면 그 사실을 보고 맨 앞에 싣는다.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄씩 적는다(표의 「기대는 곳」 칸과 견준다). 지움을 막는 문서: 과제 14 Step 5(0건). 실행 · 목록 요구: 고친 파일 이름마다 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 로 부르는 쪽을 찾아 그쪽이 도는지(`receivers.txt`). import: 지운 파일을 import 하는 곳 0. `# guards:`: `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`. 실패 원장 등재: 고친 이름 0. 부재 락 코퍼스: `shared/tests/test_presence_corpus_behavior.sh` · `plugins/spec-distill/tests/test_review_hook_removed.py`. 공유 락 여덟: 과제 3 Step 3 의 표. 4a-1 뒤 설계 §5 의 「락 여덟」 기대가 없어졌다는 한 줄(K9). 그리고 하나씩 돌려 실패 0 을 본다: `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `bash shared/tests/test_charter_citations.sh` · `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `bash plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `bash shared/tests/test_presence_corpus_behavior.sh` · `bash shared/tests/test_no_new_duplication.sh` · `bash shared/tests/test_docreview_ask.sh` · `bash plugins/quality-gates/tests/test_run_test_selection.sh`. 실패가 있으면 `B0` 사본에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC12 · AC14)** — `git diff --name-only origin/main...HEAD` 에 `plugin.json` · `CHANGELOG.md` · `test_stage_prose_trim.sh` · `docs/testing.md` · `plugins/*/scripts/*` · `shared/*`(`shared/tests/*` 도 없어야 한다)가 없다. 바뀐 파일이 파일 표의 것 · 설계문서 · 이 계획뿐이다. `git diff origin/main...HEAD -- docs/removed-tests.md` 는 더한 줄 둘(4a-1 · 4a-8)뿐이고 지운 줄이 없다. 지운 파일은 `test_hook_output_schema.py` 하나다(`--diff-filter=D`). `git ls-files -s` 로 고친 셸 테스트가 100755 다. tests 만 바뀌었으니 판 올림이 없다 — 그 판단을 보고에 한 줄로 적는다.
- [ ] **Step 5: push** — `git push origin feature/test-prune-spec-distill`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 쓴다.
- [ ] **Step 7: 미룸** — (가) 과제 15 를 했으면 설계문서 `## 미룸` 의 M6 행을 지운다(K8). 지우기 전에 과제 1 Step 4 의 조건(받는 곳 칸이 `E4 PR 4` 로 시작)으로 다시 골라, 잡힌 행이 정확히 하나이고 그것이 `$W/deferred-pr4.md` 의 행과 글자로 같은지 단언한다 — 둘 이상이거나 다르면 멈추고 보고한다. 지운 뒤 `$W/deferred-m3m7.md` 의 줄이 설계문서에 글자 그대로 남아 있는지(`grep -cxF` 가 줄마다 1) 본다. 보류면 행을 두고 보고에 「M6 행 그대로 — 4a-17 보류」 로 적는다. (나) 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 `## 미룸` 표(항목 · 이유 · 받는 곳)에 한 줄씩 더한다. 커밋 `docs(spec): E4 PR 4a 의 미룸 줄을 맞춘다`(바꿀 것이 없으면 건너뛴다) · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/9.3.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력(경고 포함)을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다(PR 을 여는 일은 지휘 흐름이다).
  - 승인 표 — `table-pr4a-final.md` 의 「PR 4a」 절과 받는 쪽 R1 을 그대로 싣는다.
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 「판정 표 승인 · 2026-11-29 · PR 4a」 와 사용자 답 넷(4a-4 둠 · 4a-8 B안 · 4a-18–20 글자만 넷째 줄로 · 나누기).
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 하위 agent). 갈린 행은 4a-4 · 4a-8 이다(A · B 원문 그대로, 고른 쪽 표시).
  - 시간 앞뒤 — `times.md` 표.
  - 변이 표 — `mut-4.md` … `mut-15.md` 와 기본 TMPDIR 한 바퀴 결과.
  - §5 점검 · 공유 락 여덟 표 · `docs/removed-tests.md` 에 더한 두 줄(4a-1 · 4a-8) · AC15 「없음 — 4a 에는 넷째 줄로 줄인 글자 확인이 없다」.
  - 겹침 — #355(머지 뒤 합침) · #357(merge_check 주석 한 줄 · 머지 여부) · mail-retire(4a-17 차례 — 보류였으면 그 사실) · 4a-11 conductor_sync 둠(그쪽 로드맵 「E2 계획 4」 시간 행과 같은 일 — 견본 복사 ≈ −6초 · 시간은 sync 호출 안) · qg 차등 러너가 지운 파일(`test_hook_output_schema.py`)을 맡을 러너가 없어 silent-drop 으로 낼 수 있음(merge-order-notes 「로드맵 끝 후보 — qg 차등 러너의 silent-drop 두 꼴」 (1)).
  - 설계에 없던 결정(K 표)과 4a-17 보류 여부.
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 PR 을 열어 번호를 주면, `docs/removed-tests.md` 의 이 PR 두 줄 끝 `PR #<번호>` 를 그 번호로 바꿔 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록 두 줄에 PR 번호를 채운다` · push). 이 실행에서 번호를 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr4a-final.md` 의 「PR 4a」 · R1 · 사용자 답) · 이 계획의 `## AC 가르기` · `## 설계에 없던 결정` 표 · `pr4-337-list.md`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC8 은 지운 단언이 4a-1 루프 · 4a-8 칸뿐인지, 그 둘에 `docs/removed-tests.md` 줄이 머리 꼴대로 하나씩 있는지, 「지금 지키는 것」 경로가 실재하는지, PR 번호 칸이 채워졌는지(못 채웠으면 「미룸 — PR 연 뒤」) 본다. 4a-21(옮긴 합치기)과 더 싼 꼴로 바꾼 행에 줄이 없는 것이 맞는지도 본다. AC15 는 「없음」 이 맞는지 본다. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」. AC1 · AC2 의 PR 본문 몫은 「PR 본문 재료 · 과제 17 Step 9」 를 근거로.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 — 준비물은 있는 파일 안에서 고쳤는가(새 도우미 파일 없음) · 시간은 대상 파일만 공유 잠금 아래 쟀는가 · 기준은 `docs/testing.md` 그대로인가 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` 를 썼는가 · 평가 장치를 쓰지 않았는가.
- 끝에서 끝을 따로 물어라: 견본은 한 번만 짓는가(4a-2 셸 루프 밖 · 4a-10 열쇠마다) · 사본마다 원격 · index · 견본 경로가 맞는가 · 4a-7 캐시가 사본 경로에서 다시 계산하는가 · 4a-6 스캐너가 파일마다 상태를 새로 잡는가 · 4a-8 이 zsh 없는 기계에서 only · none 을 잃지 않는가 · 4a-12 가 작업 트리 conf 를 더는 덮지 않는가 · 4a-21 받는 쪽 단언이 `CLAUDE_PROJECT_DIR` 를 실제로 거는가 · 변이 표에서 옛 · 새 ✗ 가 같은가 · #337 표 밖 줄이 바이트 그대로인가.
- **과제 사이 이음매를 따로 물어라:** 과제 1 의 합침 · 과제 15 의 둘째 합침 뒤 다른 과제의 커밋이 그대로 사는가 · 과제 16 의 쓸기가 과제 3–15 의 단언 · 라벨 · 계측이 기대는 글자(예: 과제 9 Step 3 의 라벨 · 과제 13 의 단언 글)를 바꾸지 않았는가 · 과제 2 의 기준값 라벨이 과제 15 Step 1 에서 다시 만들어졌는가.
- **TMPDIR 링크 꼴을 따로 물어라:** 고친 테스트가 기본 값(`getconf DARWIN_USER_TEMP_DIR` — `/var` → `/private/var` 링크)에서도 도는가 — 과제 17 Step 2 의 결과를 근거로. PR 2 는 이 꼴에서 status 실패 2 · 오류 8 을 놓쳤다. 특히 4a-10 의 사본 자리(`realpath`) · 4a-2 의 `cp -R` 사본 · 4a-17 의 `self.w` 를 본다.
- 계획이 쓴 테스트 코드(과제 4 Step 1 · 과제 11 Step 1 · 과제 13 Step 1–2 · 과제 14 Step 1 · 과제 15 Step 2)와 계획이 정한 변이(과제마다)는 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다. 고친 기존 시험에서 단언 줄이 지워지거나 느슨해지지 않았는지 `git diff "$B0" -- 'plugins/*/tests/*'` 로 보게 한다 — 과제 16 은 주석 · 메시지만이어야 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 — 복사본끼리 상태를 나누지 않고 원본 절대 경로가 남지 않는다 | 과제 4 Step 1 · 5(`test_finish_pr_merge.sh` 의 `mk` 사본 확인과 이빨 셋) · 과제 11 Step 1 · 5(`test_roadmap_draft_entry.py` 의 `build` 사본 확인과 이빨 둘) |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 옮긴 확인은 4a-21 하나 — 과제 14 Step 3(옛 식 변이를 옛 NG9 와 새 state_root 둘 다 잡고, 옮긴 줄 없이는 못 잡음). 호출 꼴 · 준비만 바꾼 보안 범위는 과제 4 · 5 · 6 · 7 · 8 · 10 · 11 · 12 의 변이 넷(옛 ✗ = 새 ✗) · 더한 확인은 과제 13 Step 5 · 과제 15 Step 4 |

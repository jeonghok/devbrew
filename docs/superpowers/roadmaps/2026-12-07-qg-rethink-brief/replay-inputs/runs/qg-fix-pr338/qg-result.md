---
session_id: "74a1af09-2953-4465-bdae-d50df2d673d4"
started_at: "2026-12-17T12:20:28Z"
---

# qg result

## 판정

verdict: not-certified
reason: kill-switch
reasons: [kill-switch]
qg: not-certified (kill-switch) · 막는 지적 0 · 선택 17 · 차등 새 실패 0 · e2e 안 함 · b2d08d72

## 범위

mode: range
status: ok
reason: -
spec: 4f0c2805183b50225b77bd708c01ce6ed590d8d9..b2d08d72e2fa46c9dcfd79b8c8b44dca2878fc5e
start: 4f0c2805183b50225b77bd708c01ce6ed590d8d9
end: b2d08d72e2fa46c9dcfd79b8c8b44dca2878fc5e
end_from: given
end_ref: -
commits: 27
files: 19
head_is_end: yes

## 문서 경로

doc_paths_source: default
doc_paths: README*,CHANGELOG*
bad_patterns: -
excluded: 0
kept_model: 0
self_state: 0

## 생성 파일

generated_excluded: 0
generated_flagged: 0
generated_kept: 0
large_files: 1
too_large: 0
batches: 2
large	docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md	70885

## 지적

| 심각도 | 위치 | 내용 | 낸 곳 |
|---|---|---|---|
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:150 | 평가가 한 번도 돌지 않은 경우를 스크립트는 「돌지 못함」으로 알리는데, 설계문서의 규칙과 수용 기준에는 그 경우가 없습니다. (§4와 AC6이 드는 「돌지 못함」 조건에는 돈 실행이 하나도 없는 결과가 없습니다. 구현은 d2988c3a부터 이 경우를 「돌지 못함 — 돈 실행이 없다」로 냅니다. 종료 코드 2로 끝난 부분 실행도 돈 실행이 없으면 그렇게 보이므로, AC6의 「부분 실행은 「부분」으로」와 글자 그대로는 어긋납니다. 이 고침은 지휘 기록에만 적혀 있습니다. 「케이스 0/0」을 보이지 않게 한다는 §4의 뜻에는 구현이 맞습니다.) | code-reviewer, pr-test-analyzer |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:151 | 스크립트가 「돌지 못함」 으로 보는 경우 둘과 그 판정에 쓰는 칸 하나가 설계문서에 빠져 있다. (§4 와 AC6(339줄)의 「돌지 못함」 목록이 구현과 다르다. 구현은 「돈 실행이 없다」(run_evals.py:115)와 「종료 코드가 0 · 1 · 2 밖이다」(run_evals.py:121)도 「돌지 못함」 으로 낸다. 앞의 것은 지휘 기록(486줄)에만 있고 뒤의 것은 문서에 없다. §8 의 「스크립트가 읽는 칸」 표(282줄)에도 0턴 판정이 기대는 `turns` 가 빠져 있다. 동작은 맞고 문서가 뒤처졌다.) | silent-failure-hunter |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:226 | 설계의 예시를 그대로 베끼면 이미 고친 문제가 다시 생깁니다. (§8 은 따라 쓸 원본으로 실행 비트가 있는 `fixture.sh` 를 싣습니다. 실제 케이스는 `fixture` 로 이름을 바꿨고, `docs/testing.md` 는 준비 스크립트 이름을 `.sh` 로 끝내지 말라고 합니다. 차등 테스트가 그것을 테스트로 잡아 돌리기 때문입니다. §8 은 실측 기록이라 원문을 둘 수는 있지만, 루브릭과 달리 「레포에 둘 때는」 안내가 없습니다.) | pr-test-analyzer |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:229 | 설계문서의 예시를 그대로 베끼면 이미 고친 문제가 다시 생깁니다. (§8은 준비 스크립트를 `fixture.sh`로 싣습니다. 레포에 둘 때 달라지는 것으로는 케이스의 이름 · 짜임과 루브릭 한 줄만 적습니다. 실제 파일은 `fixture`이고, 레포 꼭대기에서는 아무것도 하지 않는 줄이 더 있습니다. `docs/testing.md`는 `.sh` 이름을 쓰지 말라고 합니다. §8을 그대로 따라 케이스를 만들면 c77262f7이 고친 문제, 곧 차등 테스트가 준비 스크립트를 테스트로 돌리는 일이 되살아납니다.) | code-reviewer |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:416 | 사용자가 마지막으로 정한 규칙이 인계 목록에 없어, 작성자가 정한 것으로 잘못 읽힐 수 있습니다. (리뷰에서 사용자가 정한 것의 목록이 B10에서 끝납니다. 보안 문장을 지키는 평가 케이스는 글자 확인이 못 잡은 변이까지 본다는 B11 결정이 없습니다.) | code-reviewer |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:420 | 같은 문서가 같은 사실을 한 곳에서는 확인 전으로, 다른 곳에서는 확인됨으로 적었습니다. (Handoff Context는 `run_evals.py`를 실제로 부르는 것은 「보지 않았다」고 적습니다. Constraints와 지휘 기록은 격리된 세션에서 불렀고 막히지 않았다고 적습니다.) | code-reviewer, pr-test-analyzer |
| SUGGESTION | docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:421 | 설계문서에 이미 고친 일의 옛 설명이 남아 있어 그대로 따라 하면 같은 문제를 다시 만든다. (고침 뒤에 맞추지 않은 글이 둘 있다. (1) Handoff Context 는 `run_evals.py` 를 실제로 부르는 것은 「보지 않았다」 고 적는데, Constraints(59줄)와 지휘 기록(484줄)은 막히지 않은 것을 봤다고 적는다. (2) §8(227 · 230줄)은 준비 스크립트를 `fixture.sh` 로 싣는데, 레포의 케이스는 `fixture` 이고 `docs/testing.md` 95줄은 `.sh` 로 끝내지 말라고 한다. §8 은 실측 기록이지만 레포에 둘 때 이름이 다르다는 말이 없어, 따라 쓰면 차등 테스트가 준비 스크립트를 테스트로 잡는 문제가 되살아난다.) | silent-failure-hunter |
| SUGGESTION | docs/testing.md:95 | 평가 케이스를 처음 쓰는 사람이 따라 쓸 예시가 어디 있는지 이 절에 나오지 않는다. (새 절은 케이스를 이루는 파일 이름만 대고, `case.yaml` · `prompt.md` · `graders/*.md` 의 실제 꼴이나 본으로 볼 케이스를 가리키지 않는다. 표의 다른 장치 행에는 「본:」 경로가 있는데 평가 케이스 행에는 없다. AC1 이 요구한 목록은 다 실렸으므로 수용 기준 위반은 아니다. 다만 G2(「그 절만 읽고 케이스 하나를 쓰고 돌릴 수 있다」)에는 한 걸음 모자란다.) | code-reviewer |
| SUGGESTION | plugins/spec-distill/tests/evals/roadmap-status-arg-reject/fixture:2 | 준비를 건너뛰고도 「성공」 이라고 답하는 준비 스크립트다. (`.git` 이 이미 있으면 준비를 하나도 하지 않고 exit 0 으로 끝나, 부르는 쪽에는 준비가 성공한 것으로 보인다. 평가가 빈 폴더에서 시작하지 않는 날이 오면 docs/roadmap.md 없이 케이스가 돌고 종료 코드로는 드러나지 않는다. roadmap-status-arg-accept/fixture 의 2행도 같다. 지금은 빈 폴더에서 시작하므로(설계 §1 문턱 3) 실제로 걸리는 경로는 보지 못했다.) | silent-failure-hunter |
| SUGGESTION | tools/plugin-evals/run_evals.py:70 | 파일이 있는데 읽지 못한 것도 「없다」 고 말해, 고치는 사람이 엉뚱한 곳을 찾게 된다. (read_result 가 OSError 를 모두 「결과 파일이 없다」 로 보인다. 결과 파일이 있는데 권한이 없어 못 읽는 경우에도 「없다」 고 나온다(chmod 000 으로 재현). 「돌지 못함」 과 0 이 아닌 종료 코드는 지켜지므로 AC6 위반은 아니고, 이유만 틀린다.) | silent-failure-hunter |
| SUGGESTION | tools/plugin-evals/run_evals.py:125 | 평가 결과 파일의 모델 칸 꼴이 바뀌면 「돌지 못함」 한 줄 대신 파이썬 오류가 그대로 보인다. (결과 JSON 의 `suite` 가 객체가 아니면 `(result.get("suite") or {}).get(...)` 에서 AttributeError 가 난다. `_missing_field` 는 다른 칸의 꼴은 보지만 `suite` 는 보지 않는다. `suite` 에 "x" 와 [1] 을 넣어 재현했다. 요약 줄 대신 파이썬 오류가 나오고 종료 코드는 1 이라 거짓 통과는 아니다. 지금 판의 결과 꼴에서는 나지 않고, 꼴이 바뀐 새 판에서만 난다.) | code-reviewer, pr-test-analyzer, silent-failure-hunter |
| SUGGESTION | tools/plugin-evals/run_evals.py:208 | 평가를 손으로 중단하면 안내 한 줄 대신 오류 글이 쏟아진다. (이 PR 의 계획 「Review Focus 2」 는 「Ctrl-C 의 130 등」 이면 「돌지 못함」 을 기대한다. 프로세스 그룹에 SIGINT 를 보내 보니 스크립트도 신호를 받아 `KeyboardInterrupt` 오류로 끝났고 표준 출력은 비었다. `test_unknown_rc_is_not_run` 은 가짜 `claude` 가 130 을 돌려주는 경우만 재서 이것을 드러내지 못한다. 종료 코드가 0 은 아니라 통과로 보이지는 않는다.) | pr-test-analyzer, silent-failure-hunter |
| SUGGESTION | tools/plugin-evals/run_evals.py:210 | 임시 사본을 지우지 못해도 아무 말이 없다. (shutil.rmtree(copy, ignore_errors=True) 가 사본 지우기 실패를 말없이 삼킨다. docs/testing.md 는 「끝나면 사본을 지운다」 고 적는데, 지우지 못하면 플러그인 전체 사본이 임시 폴더에 남아도 알 길이 없다.) | silent-failure-hunter |
| SUGGESTION | tools/plugin-evals/test_run_evals.py:150 | 평가를 돌리는 데 꼭 필요한 옵션 몇 개는 실수로 빠져도 테스트가 알려 주지 않는다. 돈을 내고 실제로 돌려 봐야 드러난다. (설계 §4 의 「늘 붙이는 것」 가운데 `--scaffold` · `--trust-plugin` · `--allow-tools Bash` · `--ablation none` 을 `run_evals.py` 에서 하나씩 지워도 17개가 모두 통과했다. AC5 가 요구한 셋(`--no-publish` · `--max-cost-usd` · `--eval-dir`)에는 단언이 있다. `--no-publish` 를 지운 변이는 잡혔다.) | pr-test-analyzer |
| SUGGESTION | tools/plugin-evals/test_run_evals.py:163 | 늘 붙어야 하는 인자 넷은 누가 실수로 지워도 테스트가 알려 주지 않습니다. 지워지면 평가가 확인 질문에서 멈추거나, 준비 스크립트나 Bash 없이 돌 수 있습니다. (§4 는 「늘 붙이는 것」 을 일곱으로 적지만 테스트는 `--eval-dir` · `--no-publish` · `--max-cost-usd` 셋만 확인합니다. 사본에서 `--ablation none` · `--trust-plugin` · `--scaffold` · `--allow-tools Bash` 를 하나씩 뺐을 때 네 번 모두 테스트가 통과했습니다. 대조로 `--no-publish` 를 빼면 2개가 실패합니다. AC5 가 요구하는 인자는 앞의 셋이라 수용 기준 위반은 아닙니다.) | pr-test-analyzer |
| SUGGESTION | tools/plugin-evals/test_run_evals.py:180 | 돈을 내고 얻은 상세 결과가 사라지게 바뀌어도 테스트가 알려 주지 않는다. (설계 §4 는 사본은 지우고 결과 JSON 은 남긴다고 적는다. 결과를 읽은 뒤 출력 폴더를 통째로 지우는 변이와, 표준 오류의 결과 경로 줄을 없애는 변이가 모두 통과했다. 사본이 지워지는 쪽은 테스트가 잡는다.) | pr-test-analyzer |
| SUGGESTION | tools/plugin-evals/test_run_evals.py:201 | 옵션을 잘못 준 실행이 「일부만 돌았다」 로 보이거나, 상한이 무한대인 채로 돌게 바뀌어도 테스트가 잡지 못한다. (지금 동작은 맞다. 그러나 다음 변이가 모두 통과했다. - `_BadArgs` 갈래(`run_evals.py:176`)가 종료 코드 2 를 내게 바꾸기. 2 는 「부분」 의 뜻이다. - 폴더 확인(179)을 없애기. - `--runs < 1` 확인(182)을 없애기. - `valid_cap` 의 `nan` · `inf` 거절을 없애기. `inf` 가 새면 상한 없는 호출이 된다.) | pr-test-analyzer |


## 고칠 목록

### 막는 지적

(없음)

### 제안

- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:150 — 평가가 한 번도 돌지 않은 경우를 스크립트는 「돌지 못함」으로 알리는데, 설계문서의 규칙과 수용 기준에는 그 경우가 없습니다. (§4와 AC6이 드는 「돌지 못함」 조건에는 돈 실행이 하나도 없는 결과가 없습니다. 구현은 d2988c3a부터 이 경우를 「돌지 못함 — 돈 실행이 없다」로 냅니다. 종료 코드 2로 끝난 부분 실행도 돈 실행이 없으면 그렇게 보이므로, AC6의 「부분 실행은 「부분」으로」와 글자 그대로는 어긋납니다. 이 고침은 지휘 기록에만 적혀 있습니다. 「케이스 0/0」을 보이지 않게 한다는 §4의 뜻에는 구현이 맞습니다.) · 고칠 방법: §4와 AC6의 조건에 「돈 실행이 하나도 없으면(부분 실행이어도)」을 더합니다.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:151 — 스크립트가 「돌지 못함」 으로 보는 경우 둘과 그 판정에 쓰는 칸 하나가 설계문서에 빠져 있다. (§4 와 AC6(339줄)의 「돌지 못함」 목록이 구현과 다르다. 구현은 「돈 실행이 없다」(run_evals.py:115)와 「종료 코드가 0 · 1 · 2 밖이다」(run_evals.py:121)도 「돌지 못함」 으로 낸다. 앞의 것은 지휘 기록(486줄)에만 있고 뒤의 것은 문서에 없다. §8 의 「스크립트가 읽는 칸」 표(282줄)에도 0턴 판정이 기대는 `turns` 가 빠져 있다. 동작은 맞고 문서가 뒤처졌다.) · 고칠 방법: §4 와 AC6 에 두 갈래를 더하고, §8 표의 `cases[].arms.with[]` 줄에 `turns` 를 더한다.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:226 — 설계의 예시를 그대로 베끼면 이미 고친 문제가 다시 생깁니다. (§8 은 따라 쓸 원본으로 실행 비트가 있는 `fixture.sh` 를 싣습니다. 실제 케이스는 `fixture` 로 이름을 바꿨고, `docs/testing.md` 는 준비 스크립트 이름을 `.sh` 로 끝내지 말라고 합니다. 차등 테스트가 그것을 테스트로 잡아 돌리기 때문입니다. §8 은 실측 기록이라 원문을 둘 수는 있지만, 루브릭과 달리 「레포에 둘 때는」 안내가 없습니다.) · 고칠 방법: `fixture.sh` 블록 아래에 한 줄을 더합니다. 「레포에 둘 때는 이름에서 `.sh` 를 빼고, 레포 꼭대기에서는 아무것도 하지 않게 한다」.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:229 — 설계문서의 예시를 그대로 베끼면 이미 고친 문제가 다시 생깁니다. (§8은 준비 스크립트를 `fixture.sh`로 싣습니다. 레포에 둘 때 달라지는 것으로는 케이스의 이름 · 짜임과 루브릭 한 줄만 적습니다. 실제 파일은 `fixture`이고, 레포 꼭대기에서는 아무것도 하지 않는 줄이 더 있습니다. `docs/testing.md`는 `.sh` 이름을 쓰지 말라고 합니다. §8을 그대로 따라 케이스를 만들면 c77262f7이 고친 문제, 곧 차등 테스트가 준비 스크립트를 테스트로 돌리는 일이 되살아납니다.) · 고칠 방법: §8의 「레포에 둘 때는」 줄에 「이름에서 `.sh`를 빼고 레포 꼭대기에서는 멈추는 줄을 둔다」를 더하고, §3의 자리 줄에도 이름 규칙을 적습니다.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:416 — 사용자가 마지막으로 정한 규칙이 인계 목록에 없어, 작성자가 정한 것으로 잘못 읽힐 수 있습니다. (리뷰에서 사용자가 정한 것의 목록이 B10에서 끝납니다. 보안 문장을 지키는 평가 케이스는 글자 확인이 못 잡은 변이까지 본다는 B11 결정이 없습니다.) · 고칠 방법: 목록 끝에 「보안 갈래 문장을 지키는 평가 케이스는 삭제에 더해 글자 확인이 못 잡은 변이를 본다(B11)」를 더합니다.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:420 — 같은 문서가 같은 사실을 한 곳에서는 확인 전으로, 다른 곳에서는 확인됨으로 적었습니다. (Handoff Context는 `run_evals.py`를 실제로 부르는 것은 「보지 않았다」고 적습니다. Constraints와 지휘 기록은 격리된 세션에서 불렀고 막히지 않았다고 적습니다.) · 고칠 방법: Handoff Context의 그 문장을 「2026-11-25에 불러 봤고 막히지 않았다」로 바꿉니다.
- SUGGESTION docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md:421 — 설계문서에 이미 고친 일의 옛 설명이 남아 있어 그대로 따라 하면 같은 문제를 다시 만든다. (고침 뒤에 맞추지 않은 글이 둘 있다. (1) Handoff Context 는 `run_evals.py` 를 실제로 부르는 것은 「보지 않았다」 고 적는데, Constraints(59줄)와 지휘 기록(484줄)은 막히지 않은 것을 봤다고 적는다. (2) §8(227 · 230줄)은 준비 스크립트를 `fixture.sh` 로 싣는데, 레포의 케이스는 `fixture` 이고 `docs/testing.md` 95줄은 `.sh` 로 끝내지 말라고 한다. §8 은 실측 기록이지만 레포에 둘 때 이름이 다르다는 말이 없어, 따라 쓰면 차등 테스트가 준비 스크립트를 테스트로 잡는 문제가 되살아난다.) · 고칠 방법: 421줄의 「보지 않았다」 를 2026-11-25 에 본 결과로 바꾼다. §8 의 `fixture.sh` 옆에 「레포에 둘 때는 이름에서 `.sh` 를 뺀다」 를 한 줄 더한다.
- SUGGESTION docs/testing.md:95 — 평가 케이스를 처음 쓰는 사람이 따라 쓸 예시가 어디 있는지 이 절에 나오지 않는다. (새 절은 케이스를 이루는 파일 이름만 대고, `case.yaml` · `prompt.md` · `graders/*.md` 의 실제 꼴이나 본으로 볼 케이스를 가리키지 않는다. 표의 다른 장치 행에는 「본:」 경로가 있는데 평가 케이스 행에는 없다. AC1 이 요구한 목록은 다 실렸으므로 수용 기준 위반은 아니다. 다만 G2(「그 절만 읽고 케이스 하나를 쓰고 돌릴 수 있다」)에는 한 걸음 모자란다.) · 고칠 방법: 「자리」 줄이나 표의 평가 케이스 행에 `본: plugins/spec-distill/tests/evals/roadmap-status-arg-reject · roadmap-status-arg-accept` 를 더한다.
- SUGGESTION plugins/spec-distill/tests/evals/roadmap-status-arg-reject/fixture:2 — 준비를 건너뛰고도 「성공」 이라고 답하는 준비 스크립트다. (`.git` 이 이미 있으면 준비를 하나도 하지 않고 exit 0 으로 끝나, 부르는 쪽에는 준비가 성공한 것으로 보인다. 평가가 빈 폴더에서 시작하지 않는 날이 오면 docs/roadmap.md 없이 케이스가 돌고 종료 코드로는 드러나지 않는다. roadmap-status-arg-accept/fixture 의 2행도 같다. 지금은 빈 폴더에서 시작하므로(설계 §1 문턱 3) 실제로 걸리는 경로는 보지 못했다.) · 고칠 방법: 이름에서 .sh 를 뺀 뒤로 차등 테스트가 이 파일을 돌리지 않으므로, 두 파일 모두 건너뛸 때 exit 1 로 끝내 준비 실패로 드러나게 한다.
- SUGGESTION tools/plugin-evals/run_evals.py:70 — 파일이 있는데 읽지 못한 것도 「없다」 고 말해, 고치는 사람이 엉뚱한 곳을 찾게 된다. (read_result 가 OSError 를 모두 「결과 파일이 없다」 로 보인다. 결과 파일이 있는데 권한이 없어 못 읽는 경우에도 「없다」 고 나온다(chmod 000 으로 재현). 「돌지 못함」 과 0 이 아닌 종료 코드는 지켜지므로 AC6 위반은 아니고, 이유만 틀린다.) · 고칠 방법: FileNotFoundError 만 「결과 파일이 없다」 로 두고, 나머지 OSError 는 「결과 파일을 읽지 못했다 — %s」 로 오류 글을 싣는다.
- SUGGESTION tools/plugin-evals/run_evals.py:125 — 평가 결과 파일의 모델 칸 꼴이 바뀌면 「돌지 못함」 한 줄 대신 파이썬 오류가 그대로 보인다. (결과 JSON 의 `suite` 가 객체가 아니면 `(result.get("suite") or {}).get(...)` 에서 AttributeError 가 난다. `_missing_field` 는 다른 칸의 꼴은 보지만 `suite` 는 보지 않는다. `suite` 에 "x" 와 [1] 을 넣어 재현했다. 요약 줄 대신 파이썬 오류가 나오고 종료 코드는 1 이라 거짓 통과는 아니다. 지금 판의 결과 꼴에서는 나지 않고, 꼴이 바뀐 새 판에서만 난다.) · 고칠 방법: `suite = result.get("suite")` 로 받고, dict 이고 `modelOverride` 가 비지 않은 문자열일 때만 쓴다. 아니면 「기본」 으로 둔다.
- SUGGESTION tools/plugin-evals/run_evals.py:208 — 평가를 손으로 중단하면 안내 한 줄 대신 오류 글이 쏟아진다. (이 PR 의 계획 「Review Focus 2」 는 「Ctrl-C 의 130 등」 이면 「돌지 못함」 을 기대한다. 프로세스 그룹에 SIGINT 를 보내 보니 스크립트도 신호를 받아 `KeyboardInterrupt` 오류로 끝났고 표준 출력은 비었다. `test_unknown_rc_is_not_run` 은 가짜 `claude` 가 130 을 돌려주는 경우만 재서 이것을 드러내지 못한다. 종료 코드가 0 은 아니라 통과로 보이지는 않는다.) · 고칠 방법: `subprocess.run` 둘레에서 `KeyboardInterrupt` 를 받아 「돌지 못함 — 중단했다」 와 130 을 낸다. 고치지 않으면 계획의 「Ctrl-C」 예를 뺀다.
- SUGGESTION tools/plugin-evals/run_evals.py:210 — 임시 사본을 지우지 못해도 아무 말이 없다. (shutil.rmtree(copy, ignore_errors=True) 가 사본 지우기 실패를 말없이 삼킨다. docs/testing.md 는 「끝나면 사본을 지운다」 고 적는데, 지우지 못하면 플러그인 전체 사본이 임시 폴더에 남아도 알 길이 없다.) · 고칠 방법: 지운 뒤 os.path.exists(copy) 이면 표준 오류에 「plugin-evals: 사본을 지우지 못했다 — <경로>」 한 줄을 낸다. 요약 줄과 종료 코드는 바꾸지 않는다.
- SUGGESTION tools/plugin-evals/test_run_evals.py:150 — 평가를 돌리는 데 꼭 필요한 옵션 몇 개는 실수로 빠져도 테스트가 알려 주지 않는다. 돈을 내고 실제로 돌려 봐야 드러난다. (설계 §4 의 「늘 붙이는 것」 가운데 `--scaffold` · `--trust-plugin` · `--allow-tools Bash` · `--ablation none` 을 `run_evals.py` 에서 하나씩 지워도 17개가 모두 통과했다. AC5 가 요구한 셋(`--no-publish` · `--max-cost-usd` · `--eval-dir`)에는 단언이 있다. `--no-publish` 를 지운 변이는 잡혔다.) · 고칠 방법: `test_always_flags_without_cap` 에 `--scaffold` · `--trust-plugin` 이 있는지, `--ablation` 다음이 `none` 인지, `--allow-tools` 다음이 `Bash` 인지 보는 단언 네 줄을 더한다.
- SUGGESTION tools/plugin-evals/test_run_evals.py:163 — 늘 붙어야 하는 인자 넷은 누가 실수로 지워도 테스트가 알려 주지 않습니다. 지워지면 평가가 확인 질문에서 멈추거나, 준비 스크립트나 Bash 없이 돌 수 있습니다. (§4 는 「늘 붙이는 것」 을 일곱으로 적지만 테스트는 `--eval-dir` · `--no-publish` · `--max-cost-usd` 셋만 확인합니다. 사본에서 `--ablation none` · `--trust-plugin` · `--scaffold` · `--allow-tools Bash` 를 하나씩 뺐을 때 네 번 모두 테스트가 통과했습니다. 대조로 `--no-publish` 를 빼면 2개가 실패합니다. AC5 가 요구하는 인자는 앞의 셋이라 수용 기준 위반은 아닙니다.) · 고칠 방법: 같은 테스트에 단언을 더합니다. `--ablation` 다음 값이 `none`, `--allow-tools` 다음 값이 `Bash` 이고, `--trust-plugin` 과 `--scaffold` 가 있는지 봅니다.
- SUGGESTION tools/plugin-evals/test_run_evals.py:180 — 돈을 내고 얻은 상세 결과가 사라지게 바뀌어도 테스트가 알려 주지 않는다. (설계 §4 는 사본은 지우고 결과 JSON 은 남긴다고 적는다. 결과를 읽은 뒤 출력 폴더를 통째로 지우는 변이와, 표준 오류의 결과 경로 줄을 없애는 변이가 모두 통과했다. 사본이 지워지는 쪽은 테스트가 잡는다.) · 고칠 방법: `test_plugin_copy_resolves_links` 끝에 `--json` 다음 인자의 파일이 남아 있는지와 그 경로가 `p.stderr` 에 있는지 보는 단언 두 줄을 더한다.
- SUGGESTION tools/plugin-evals/test_run_evals.py:201 — 옵션을 잘못 준 실행이 「일부만 돌았다」 로 보이거나, 상한이 무한대인 채로 돌게 바뀌어도 테스트가 잡지 못한다. (지금 동작은 맞다. 그러나 다음 변이가 모두 통과했다. - `_BadArgs` 갈래(`run_evals.py:176`)가 종료 코드 2 를 내게 바꾸기. 2 는 「부분」 의 뜻이다. - 폴더 확인(179)을 없애기. - `--runs < 1` 확인(182)을 없애기. - `valid_cap` 의 `nan` · `inf` 거절을 없애기. `inf` 가 새면 상한 없는 호출이 된다.) · 고칠 방법: `test_bad_cap_does_not_call` 의 목록에 `nan` · `inf` 를 더한다. 같은 꼴의 subTest 로 `--runs 0` · `--runs x` · 모르는 인자 · 없는 폴더를 더해, 평가 명령을 부르지 않고 「돌지 못함」 · 종료 코드 1 인지 본다.

### 차등 회귀

(없음)

## 차등 테스트

(이번 실행에 차등 출력 없음)

## 게시

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)

---
session_id: "b1a910c0-8c9a-42f2-9d1d-c7fe1e19df36"
started_at: "2026-12-17T11:17:49Z"
---

# qg result

## 판정

verdict: defect
reasons: [kill-switch]
qg: defect · 막는 지적 2 · 선택 11 · 차등 새 실패 0 · e2e 안 함 · b319f795

## 범위

mode: range
status: ok
reason: -
spec: 26df271a3bbf7760b18af88e4e499c8875814c36..b319f795b19d24a6099c07952f8364af26e23c2e
start: 26df271a3bbf7760b18af88e4e499c8875814c36
end: b319f795b19d24a6099c07952f8364af26e23c2e
end_from: given
end_ref: -
commits: 33
files: 15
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
large	docs/superpowers/plans/2026-12-05-issue-337-test-locks.md	70260

## 지적

| 심각도 | 위치 | 내용 | 낸 곳 |
|---|---|---|---|
| IMPORTANT | plugins/quality-gates/tests/test_governance_no_capability_caps.sh:143 | 종료 보고에 있어야 하는 지시를 다른 절로 옮겨도 시험이 성공한다. (266-6의 새 확인은 파일 전체에서 문장 앞부분을 찾으므로 `이 감사의 compounding 은`부터 문장 끝까지 통째로 `## kill switch` 절로 옮겨도 종료 보고 걸음이 규칙을 잃은 채 통과한다.) | codex-reviewer, silent-failure-hunter |
| IMPORTANT | plugins/spec-distill/tests/test_stage_words.sh:115 | 예전 기록이라는 설명을 지워도 해당 경로가 무조건 면제된다. (RC25의 `research-claims.md` 면제는 경로만 포함해 기존 38줄에서 `옛 기록 `을 지워도 통과하므로 기존 검사가 거부하던 표기까지 허용한다.) | codex-reviewer |
| SUGGESTION | docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:57 | The plan does not say why the remaining checks, especially the worktree one, were judged not to be security checks. (The spec (§1) says the plan re-judges every check against the security list and treats unclear ones as security. The plan records a judgement for only four items: 268-5b, RC88, RC89 and RC92. It gives no reason for leaving the others out. RC103 is the one worth a written reason. It tests which worktree paths the review skips and which it tells the user to delete, which could count as a path boundary. It was given one mutation, not the four that security checks need. I rate this optional because the spec's own table marks RC103 as non-security, and the added test looks sound.) | pr-test-analyzer |
| SUGGESTION | docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:95 | PR 목록을 가져오지 못해도 「겹치는 PR 없음」 으로 넘어갈 수 있다. (`gh pr diff <번호> --name-only` 의 출력을 파일 목록과 견주라고만 적었다. 인증 · 네트워크 · 큰 diff 문제로 명령이 실패하면 출력이 비고, 빈 출력은 「그 PR 은 파일을 건드리지 않는다」 로 읽힌다. 이 판정이 항목을 둘째 PR 로 옮길지와 승인 표의 지우기를 멈출지를 정한다. 설계문서의 지휘 기록에도 지휘자의 같은 확인이 헛돌아 틀린 결론을 낸 일이 적혀 있다. 이번 실행은 #391 을 실제로 찾아냈으므로 결과가 틀렸다는 근거는 없다.) | silent-failure-hunter |
| SUGGESTION | docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:643 | 계획에 적힌 예시 코드는 나중에 고친 약한 판이라, 그대로 베끼면 같은 빈틈이 되살아난다. (계획의 네 블록이 커밋된 테스트보다 약한데, 계획 안에는 뒤에 고쳤다는 표시가 없다. head 의 테스트 파일은 넷 다 이미 고쳐져 있어 지금 동작에는 문제가 없다. RC92(660 부근): `bnd` 경로를 구하는 명령이 실패하면 「직전 번들을 치웠다」 가 아무것도 재지 않고 통과한다 — head 는 `pre_ok` 로 막았다. RC89: `fc_row_ok` 가 「차단」 문구와 행의 끝만 본다 — head 는 행 전체를 글자 그대로 견준다. RC25(402 부근): 면제 글자를 `""` 로 지우던 기존 줄을 고치는 걸음이 없다 — head 는 같은 길이의 `\0` 으로 가린다. 268-5b(532 부근): 루트 경로의 줄바꿈 케이스가 없다 — 계획의 기대값 23 도 지금 파일과 맞지 않는다.) | silent-failure-hunter |
| SUGGESTION | docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md:85 | 표의 첫 줄이 「같은 파일」이라고만 적어서 어느 파일인지 그 자리에서 알 수 없습니다. (§1 「첫 PR — 고침 열둘」 표의 첫 행(266-6)은 「자리」 칸이 「같은 파일 `:223-225`」입니다. 그런데 앞에 가리킬 행이 없습니다. 앞 행이던 266-3을 처분 표로 옮기면서 상대 참조만 남은 것으로 보입니다. 실제 파일은 §3 승인 표를 봐야 알 수 있습니다.) | code-reviewer, pr-test-analyzer |
| SUGGESTION | plugins/spec-distill/tests/test_check_brief.sh:76 | 머리 주석은 고쳤지만 본문 주석에 옛 표현이 남았고, 7번 섹션을 지우는 시험이 없다는 점은 적혀 있지 않다. (The header now correctly says seven sections, but the comment at line 76 still says "audit 5섹션을 각각 제거". The new header lists removal cases for the first five sections and §6 without saying that §7 has none. I found no test that removes the §7 heading. That gap predates this PR, and adding a case is outside RC68's "no check change" scope.) | pr-test-analyzer |
| SUGGESTION | plugins/spec-distill/tests/test_legacy_literals.sh:35 | 옛 이름 조각 뒤에 다른 문자열을 바로 이어 붙이면, 전에는 잡히던 것이 이제 잡히지 않는다. (문자열을 합친 값으로만 읽으면서, 토큰마다 보던 옛 스캐너가 잡던 꼴 하나를 놓친다. `"x-interview" "_tail"` 처럼 줄기 조각 뒤에 다른 글자가 이어 붙으면 값이 `x-interview_tail` 이 된다. 그러면 STEM 의 「값의 끝이나 따옴표 앞」 조건에 걸리지 않는다. 옛 코드는 첫 STRING 토큰의 닫는 따옴표에서 잡았다. 지금 스크립트에는 이 꼴이 없다.) | silent-failure-hunter |
| SUGGESTION | plugins/spec-distill/tests/test_legacy_literals.sh:38 | If the scanner stops reading strings, the test still reports that no old strings were found. (The rewritten scanner, `py_pieces`, has no lasting positive control. Its only result check is "zero hits". The positive checks count the corpus files and run a separate `grep` over the module, so neither goes through `py_pieces`. If a later edit made the `ast.Constant` branch yield nothing, the scanner would exit 0 with no hits and every check would still pass. The five RC28 mutations were one-off manual runs, so they will not catch a later regression. `docs/testing.md` asks for a "caught when present" pair on every absence check. The gap existed before this change, but the change replaced the code it should protect.) | pr-test-analyzer |
| SUGGESTION | plugins/spec-distill/tests/test_resume_candidate_names.sh:81 | 거절됐다는 것만 보고, 루트 경로의 글자 때문에 거절됐는지는 보지 않는다. (The third assertion in `bad_root` only looks for `context-state: REJECT`. The same verdict is printed for a path outside the tree, a link, a wrong `type`, or an already finished brief. A rejection for another cause would pass, which is the kind of weakness this PR sets out to remove. The first two assertions in `bad_root` do cover the root-character rule on the candidate path.) | pr-test-analyzer |
| SUGGESTION (lowered) | plugins/spec-distill/tests/test_resume_candidate_names.sh:93 | 위험한 이름의 시험 파일을 만들지 못해도 그 이름을 안전하게 거른 것으로 판정한다. (줄바꿈 이름의 상태 파일 생성이 실패해도 시험이 계속되어 정상 후보만 출력되고 뒷조각이 없다는 두 단언이 모두 통과한다.) | codex-reviewer, pr-test-analyzer, silent-failure-hunter |
| SUGGESTION (lowered) | plugins/spec-distill/tests/test_reviewing_brief_residue.sh:639 | 시험용 폴더를 찾지 못하면 컴퓨터의 최상위 폴더에 시험 데이터를 쓰게 된다. (상태 디렉토리 도출이 실패하면 번들 경로가 `/brief-bundle.md`가 되어 root로 시험을 돌릴 때 저장소 밖의 파일을 생성하거나 덮어쓸 수 있다.) | codex-reviewer |
| SUGGESTION (lowered) | plugins/spec-distill/tests/test_reviewing_brief_residue.sh:653 | 실제 판정표에서 차단 규칙이 사라지거나 반대 지시가 함께 있어도 시험이 성공할 수 있다. (RC89의 `fc_row_ok`는 파일 전체에서 고정된 공백 형태의 행 머리만 세므로 정상 행을 HTML 주석으로 옮기거나 공백을 줄인 상반된 `first_cell` 행을 표에 추가해도 통과한다.) | codex-reviewer |


## 낮춘 지적

| 번호 | 위치 | 원래 심각도 | 내용 | 낮춘 이유 |
|---|---|---|---|---|
| L1 | plugins/spec-distill/tests/test_reviewing_brief_residue.sh:639 | IMPORTANT | 시험용 폴더를 찾지 못하면 컴퓨터의 최상위 폴더에 시험 데이터를 쓰게 된다. (상태 디렉토리 도출이 실패하면 번들 경로가 `/brief-bundle.md`가 되어 root로 시험을 돌릴 때 저장소 밖의 파일을 생성하거나 덮어쓸 수 있다.) | 경로 도출이 실패하고 동시에 root 로 돌 때만 저장소 밖에 파일이 남는다. 그때도 시험은 조용히 통과하지 않는다 — diff 의 test_reviewing_brief_residue.sh hunk 는 `[ "$pre_ok" = "1" ] && [ "$rc" = "1" ] && [ ! -e "$bnd" ]` 를 모두 요구하고, 실패 글에 「번들 경로 도출이 죽어 「치워졌다」 가 공허하다」 를 적는다. 정상 경로에서 생기는 잘못이 아니라 방어 코드를 더하라는 제안이라 선택 사항으로 낮췄다. |
| L2 | plugins/spec-distill/tests/test_reviewing_brief_residue.sh:653 | IMPORTANT | 실제 판정표에서 차단 규칙이 사라지거나 반대 지시가 함께 있어도 시험이 성공할 수 있다. (RC89의 `fc_row_ok`는 파일 전체에서 고정된 공백 형태의 행 머리만 세므로 정상 행을 HTML 주석으로 옮기거나 공백을 줄인 상반된 `first_cell` 행을 표에 추가해도 통과한다.) | 의도 출처는 이 행에 「그 행 한 줄 안의 차단 · 다른 세션 갈래를 문다」 만 요구하고, 「고친 확인이 「다음에 올 다른 뒤집기」 까지 잡는지는 재지 못한다 — 표가 적은 재현 변이까지만 보인다」 고 한계를 적었다. 바뀐 확인은 행 전체를 글자 그대로 견줘 적힌 재현(「차단」 지우기)을 잡는다. 행을 주석 안으로 옮기거나 공백이 다른 둘째 행을 더하는 경우까지 막으라는 것은 그 한계 밖의 강화라 선택 사항으로 낮췄다. |
| L3 | plugins/spec-distill/tests/test_resume_candidate_names.sh:93 | IMPORTANT | 위험한 이름의 시험 파일을 만들지 못해도 그 이름을 안전하게 거른 것으로 판정한다. (줄바꿈 이름의 상태 파일 생성이 실패해도 시험이 계속되어 정상 후보만 출력되고 뒷조각이 없다는 두 단언이 모두 통과한다.) | 줄바꿈이 든 파일의 생성이 실패하는 상황을 가정한 전제 확인 추가다. 지금 입력은 검사에 닿는다 — diff 의 계획 문서는 허용 글자에 줄바꿈을 더한 변이(`268-5b-add`)에서 「✗ 6: 이름에 줄바꿈이 든 후보는 내지 않는다」 와 「✗ 6: 줄바꿈 뒤 조각이 제 줄로 새어 나오지 않는다」 가 둘 다 실패한다고 적었다. 이 변경에서 실제로 생기는 실패를 보이지 못해 선택 사항으로 낮췄다. |


## 고칠 목록

### 막는 지적

- IMPORTANT plugins/quality-gates/tests/test_governance_no_capability_caps.sh:143 — 종료 보고에 있어야 하는 지시를 다른 절로 옮겨도 시험이 성공한다. (266-6의 새 확인은 파일 전체에서 문장 앞부분을 찾으므로 `이 감사의 compounding 은`부터 문장 끝까지 통째로 `## kill switch` 절로 옮겨도 종료 보고 걸음이 규칙을 잃은 채 통과한다.) · 고칠 방법: 먼저 `8. **종료 보고**` 걸음부터 다음 걸음이나 절 제목 직전까지를 추출하고 그 범위 안에서 두 구절이 같은 줄에 있는지 확인한다. 문장 전체를 다른 절로 옮기는 변이도 확인한다.
- IMPORTANT plugins/spec-distill/tests/test_stage_words.sh:115 — 예전 기록이라는 설명을 지워도 해당 경로가 무조건 면제된다. (RC25의 `research-claims.md` 면제는 경로만 포함해 기존 38줄에서 `옛 기록 `을 지워도 통과하므로 기존 검사가 거부하던 표기까지 허용한다.) · 고칠 방법: 면제 문자열에 경로 앞의 `옛 기록 `도 포함해 면제 사유가 실제로 남아 있을 때만 허용하고, 그 설명을 삭제하면 실패하는지 확인한다.

### 제안

- SUGGESTION docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:57 — The plan does not say why the remaining checks, especially the worktree one, were judged not to be security checks. (The spec (§1) says the plan re-judges every check against the security list and treats unclear ones as security. The plan records a judgement for only four items: 268-5b, RC88, RC89 and RC92. It gives no reason for leaving the others out. RC103 is the one worth a written reason. It tests which worktree paths the review skips and which it tells the user to delete, which could count as a path boundary. It was given one mutation, not the four that security checks need. I rate this optional because the spec's own table marks RC103 as non-security, and the added test looks sound.) · 고칠 방법: Add one line per remaining item, or one grouped line, giving the reason. If RC103 is unclear, run the other three mutation types on it and record the results.
- SUGGESTION docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:95 — PR 목록을 가져오지 못해도 「겹치는 PR 없음」 으로 넘어갈 수 있다. (`gh pr diff <번호> --name-only` 의 출력을 파일 목록과 견주라고만 적었다. 인증 · 네트워크 · 큰 diff 문제로 명령이 실패하면 출력이 비고, 빈 출력은 「그 PR 은 파일을 건드리지 않는다」 로 읽힌다. 이 판정이 항목을 둘째 PR 로 옮길지와 승인 표의 지우기를 멈출지를 정한다. 설계문서의 지휘 기록에도 지휘자의 같은 확인이 헛돌아 틀린 결론을 낸 일이 적혀 있다. 이번 실행은 #391 을 실제로 찾아냈으므로 결과가 틀렸다는 근거는 없다.) · 고칠 방법: 둘째 계획이 이 걸음을 다시 쓸 때 다음을 적는다. 「PR 마다 종료 코드 0 과 비어 있지 않은 목록을 확인한다. 아니면 `확인 불가 — PR <번호>` 로 적고 멈춰 보고한다. 견준 PR 수가 `gh pr list` 의 수와 같은지도 적는다.」
- SUGGESTION docs/superpowers/plans/2026-12-05-issue-337-test-locks.md:643 — 계획에 적힌 예시 코드는 나중에 고친 약한 판이라, 그대로 베끼면 같은 빈틈이 되살아난다. (계획의 네 블록이 커밋된 테스트보다 약한데, 계획 안에는 뒤에 고쳤다는 표시가 없다. head 의 테스트 파일은 넷 다 이미 고쳐져 있어 지금 동작에는 문제가 없다. RC92(660 부근): `bnd` 경로를 구하는 명령이 실패하면 「직전 번들을 치웠다」 가 아무것도 재지 않고 통과한다 — head 는 `pre_ok` 로 막았다. RC89: `fc_row_ok` 가 「차단」 문구와 행의 끝만 본다 — head 는 행 전체를 글자 그대로 견준다. RC25(402 부근): 면제 글자를 `""` 로 지우던 기존 줄을 고치는 걸음이 없다 — head 는 같은 길이의 `\0` 으로 가린다. 268-5b(532 부근): 루트 경로의 줄바꿈 케이스가 없다 — 계획의 기대값 23 도 지금 파일과 맞지 않는다.) · 고칠 방법: 계획 머리에 한 줄을 더한다. 예: 「RC25 · RC89 · RC92 · 268-5b 의 최종 코드는 이 문서의 블록이 아니라 커밋된 테스트 파일이다(커밋 d3899b24 · 4ad4f56a · cca7b932 · bdb90f1d).」
- SUGGESTION docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md:85 — 표의 첫 줄이 「같은 파일」이라고만 적어서 어느 파일인지 그 자리에서 알 수 없습니다. (§1 「첫 PR — 고침 열둘」 표의 첫 행(266-6)은 「자리」 칸이 「같은 파일 `:223-225`」입니다. 그런데 앞에 가리킬 행이 없습니다. 앞 행이던 266-3을 처분 표로 옮기면서 상대 참조만 남은 것으로 보입니다. 실제 파일은 §3 승인 표를 봐야 알 수 있습니다.) · 고칠 방법: 「같은 파일 `:223-225`」를 「`plugins/quality-gates/tests/test_governance_no_capability_caps.sh:223-225`」로 바꿉니다.
- SUGGESTION plugins/spec-distill/tests/test_check_brief.sh:76 — 머리 주석은 고쳤지만 본문 주석에 옛 표현이 남았고, 7번 섹션을 지우는 시험이 없다는 점은 적혀 있지 않다. (The header now correctly says seven sections, but the comment at line 76 still says "audit 5섹션을 각각 제거". The new header lists removal cases for the first five sections and §6 without saying that §7 has none. I found no test that removes the §7 heading. That gap predates this PR, and adding a case is outside RC68's "no check change" scope.) · 고칠 방법: Change line 76 to "audit 앞 다섯 섹션" and note in the header that §7 has no removal case.
- SUGGESTION plugins/spec-distill/tests/test_legacy_literals.sh:35 — 옛 이름 조각 뒤에 다른 문자열을 바로 이어 붙이면, 전에는 잡히던 것이 이제 잡히지 않는다. (문자열을 합친 값으로만 읽으면서, 토큰마다 보던 옛 스캐너가 잡던 꼴 하나를 놓친다. `"x-interview" "_tail"` 처럼 줄기 조각 뒤에 다른 글자가 이어 붙으면 값이 `x-interview_tail` 이 된다. 그러면 STEM 의 「값의 끝이나 따옴표 앞」 조건에 걸리지 않는다. 옛 코드는 첫 STRING 토큰의 닫는 따옴표에서 잡았다. 지금 스크립트에는 이 꼴이 없다.) · 고칠 방법: ast 값 검사에 더해, tokenize 루프에서 STRING 토큰도 내어 옛 STEM(`-interview(?=["'])`)과 OLD 로 함께 본다. 두 길의 합집합이면 줄어드는 꼴이 없다. 같은 줄이 두 번 잡히면 (파일, 줄)로 겹침을 뺀다.
- SUGGESTION plugins/spec-distill/tests/test_legacy_literals.sh:38 — If the scanner stops reading strings, the test still reports that no old strings were found. (The rewritten scanner, `py_pieces`, has no lasting positive control. Its only result check is "zero hits". The positive checks count the corpus files and run a separate `grep` over the module, so neither goes through `py_pieces`. If a later edit made the `ast.Constant` branch yield nothing, the scanner would exit 0 with no hits and every check would still pass. The five RC28 mutations were one-off manual runs, so they will not catch a later regression. `docs/testing.md` asks for a "caught when present" pair on every absence check. The gap existed before this change, but the change replaced the code it should protect.) · 고칠 방법: Run the same `py_pieces` and pattern matching on a short in-memory sample. Include an f-string middle piece, an implicitly joined string, a trailing `-interview` and a comment, and require a hit for each. Alternatively, scan the skipped `legacy_names.py` and require hits. It already holds the old names, including `OLD_TAIL = "-interview"`.
- SUGGESTION plugins/spec-distill/tests/test_resume_candidate_names.sh:81 — 거절됐다는 것만 보고, 루트 경로의 글자 때문에 거절됐는지는 보지 않는다. (The third assertion in `bad_root` only looks for `context-state: REJECT`. The same verdict is printed for a path outside the tree, a link, a wrong `type`, or an already finished brief. A rejection for another cause would pass, which is the kind of weakness this PR sets out to remove. The first two assertions in `bad_root` do cover the root-character rule on the candidate path.) · 고칠 방법: Also require "허용 글자" in that last line.
- SUGGESTION (lowered) plugins/spec-distill/tests/test_resume_candidate_names.sh:93 — 위험한 이름의 시험 파일을 만들지 못해도 그 이름을 안전하게 거른 것으로 판정한다. (줄바꿈 이름의 상태 파일 생성이 실패해도 시험이 계속되어 정상 후보만 출력되고 뒷조각이 없다는 두 단언이 모두 통과한다.) · 고칠 방법: `printf`의 성공과 `$NL` 파일의 존재를 확인하고 실패하면 시험을 실패로 기록한다. 해당 후보가 실제로 허용 글자 검사에서 제외됐다는 진단도 확인하면 입력이 검사에 도달했음을 검증할 수 있다.
- SUGGESTION (lowered) plugins/spec-distill/tests/test_reviewing_brief_residue.sh:639 — 시험용 폴더를 찾지 못하면 컴퓨터의 최상위 폴더에 시험 데이터를 쓰게 된다. (상태 디렉토리 도출이 실패하면 번들 경로가 `/brief-bundle.md`가 되어 root로 시험을 돌릴 때 저장소 밖의 파일을 생성하거나 덮어쓸 수 있다.) · 고칠 방법: 두 경로 도출 명령의 종료 코드와 출력을 확인하고, 도출한 디렉토리가 실제 임시 저장소 안에 있을 때만 번들 경로를 조립해 파일을 쓴다. 실패하면 해당 시험을 실패로 기록하고 쓰기를 건너뛴다.
- SUGGESTION (lowered) plugins/spec-distill/tests/test_reviewing_brief_residue.sh:653 — 실제 판정표에서 차단 규칙이 사라지거나 반대 지시가 함께 있어도 시험이 성공할 수 있다. (RC89의 `fc_row_ok`는 파일 전체에서 고정된 공백 형태의 행 머리만 세므로 정상 행을 HTML 주석으로 옮기거나 공백을 줄인 상반된 `first_cell` 행을 표에 추가해도 통과한다.) · 고칠 방법: `vc_rc` 표의 연속된 행만 추출하고 첫 번째 셀의 바깥 공백을 정규화해 `first_cell` 행이 정확히 하나인지 센 뒤 그 행 전체를 기대값과 비교한다.

### 차등 회귀

(없음)

## 차등 테스트

(이번 실행에 차등 출력 없음)

## 게시

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)

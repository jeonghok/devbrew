---
type: roadmap-review
roadmap: docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md
epic: "-"
site: merged
reviewed_base: 9eebf9787a47fd83d7e2a4a4baab23ba8b6383d3
reviewed_head: 59de67abeb5f9123006f6fea115e183d765f8202
contract: 3
---

# roadmap · merged-pr345 리뷰 기록

- qg 판정: qg: defect · 막는 지적 1 · 선택 7 · 차등 새 실패 0 · e2e 안 함 · 59de67ab
- intent-critic: intent-critic — 질문 3개 묻지 않음(범위 모드)
- 보관 사본: qg-pr345-merged-2026-11-27

## 질문 1

- 정체: diff#docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md#기타
- 의심하는 것: diff 의 docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md(없음) 「고친 뒤 다시 재지 않았다 — 위 실측 표의 숫자와 판정은 고치기 전 도구로 잰 것이다.」
- 질문: 측정 도구를 세 군데 고쳤는데 다시 돌리지 않아서, 상태를 공식 데이터 폴더로 옮길지 정하는 근거(D31 · D35)가 아직 고치기 전 도구로 잰 숫자입니다. 특히 그날은 데이터 폴더가 처음에 없었고, 고친 셋째 자리가 바로 「씨앗 파일이 없을 때의 읽기를 안 됨 · 막힘으로 적던 것」이니, 이 표를 그대로 믿고 다음 결정으로 가도 될까요? 여기는 직접 확인해 보세요 — 고친 도구로 `--clean` 을 한 번 다시 돌려, 실측 표의 데이터 폴더 읽기 · 쓰기 행 가운데 「안 됨」 · 「막힘」 이 「재지 못함」 으로 바뀌는 행이 있는지 보세요.
- 왜 묻나: 판정이 바뀌는 행이 있으면 상태 옮기기 방향을 유지할지 접을지에 대한 앞선 답의 근거가 달라집니다.
- 근거의 종류: 읽어서 봄
- 관찰:
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md:257 도구의 확인 상태: 2026-11-15 에 세션 밖 터미널에서 `--clean` 으로 한 번 돌렸다. 19회 모두 rc 0 이었고 요약 표 256줄에 「재지 못함」 이 없었다 — 여러 차례를 넣는 세션, 스트림에 보이는 하위 agent 의 도구 호출, 허용 규칙이 스크립트 명령에 맞는지까지 모두 돌았다. `p9-bypass` 와 `--installed` 는 아직 한 번도 돌리지 않았다. 2026-11-22 리뷰 지적으로 아래 전문의 세 자리를 고쳤고, 고친 뒤 다시 재지 않았다 — 위 실측 표의 숫자와 판정은 고치기 전 도구로 잰 것이다. 고친 자리: ① 샌드박스를 끄는 실행이 설정 파일에 `sandbox.enabled: false` 를 적는다(`--clean` 없이 돌면 사용자 설정의 샌드박스가 켜진 채 「끔」 으로 기록되던 것 — 그래서 이제 모든 실행에 `--settings` 가 붙는다. 실측 표에 「`--settings` 없음」 으로 적힌 실행도 고친 도구로는 이 한 키를 받는다) ② 여러 차례 세션에서 한 차례가 시간 안에 답하지 못하면 남은 차례를 보내지 않고 「재지 못함」 으로 남긴다(늦은 답이 다음 차례의 답으로 밀리던 것) ③ 씨앗 파일이 없을 때 실패한 데이터 폴더 읽기와 판정 기록이 없는 데이터 폴더 쓰기를 「재지 못함」 으로 낸다(「안 됨」 · 「막힘」 으로 내던 것).
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md:81 실측 조건: 2026-11-15 · Claude Code 2.1.325 · macOS(arm64) · 모델 sonnet / effort medium · 사용자 설정 제외(`--clean` — `--setting-sources project,local`) · 화면 없는 세션 19회 전부 rc 0 · 합계 $1.03. 시작할 때 데이터 폴더는 없었다. `p9-bypass` 와 선택 단계 `--installed` 는 돌리지 않았다.
- qg 가 돌려준 상태: 묻지 않음
- 전에 한 답: 없음
- 질문 창에 띄운 글(사용자 요청대로 줄였다, 질문 전문과 왜 묻나는 앞 글로 보였다): 수리 PR #345 — 측정 도구를 고친 뒤 다시 돌리지 않은 채, 고치기 전 도구로 잰 실측 표를 그대로 믿고 가도 될까요?
- 지휘자가 앞 글에 더한 사실: 리뷰의 둘째 호출이 이 의심을 반증됐다고 적었는데 두 호출을 합칠 때 질문이 남았다는 것(방향을 정한 행 1-2 · 1-3 · 1-4 · 1-8 은 쓰기 실패를 직접 기록했고 고친 세 자리에 걸리지 않는다) · 지휘자가 그 네 행을 읽어 그렇게 적혀 있음을 확인했고 도구를 다시 돌려 보지는 않았다는 것
- 답: 의도다
- 답 원문: -
- 답한 때: 2026-11-29 11:27

## 질문 2

- 정체: diff#docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#쓰이지 않을 기능
- 의심하는 것: diff 의 docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md(없음) 「하위 명령 `state_path.py interview-state` 와 `repo_defaults.py get|check-path interview_dir` 인자는 다르다 — 한 판 동안 9.3.0 앞과 같게 받는다」
- 질문: 옛 이름 두 자리를 한 판 동안 옛날처럼 받게 했는데, 같은 문장에 옛 판의 skill 글을 실은 세션은 새 스크립트의 판결 줄을 읽지 못해 어차피 멈춘다고 적혀 있습니다. 이 옛 이름 받기가 실제로 누군가를 끝까지 돌게 해 주나요, 아니면 다음 판에 지울 코드만 늘린 것인가요? 여기는 직접 확인해 보세요 — 옛 판(9.3.0 앞)의 컨텍스트 쌓기 글이 `state_path.py interview-state` 를 부른 뒤 같은 흐름에서 판결 줄을 내는 스크립트(raw_source.py 등)를 부르는지 보면 됩니다.
- 왜 묻나: 옛 세션이 결국 판결 줄에서 멈춘다면 이 받기는 쓰이지 않고, 옛 글자 대응 코드와 시험만 한 판 더 남습니다.
- 근거의 종류: 읽어서 봄
- 관찰:
  [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:463 - 옛 판결 글자를 읽는 호환이 없어, 옛 판의 skill 글을 실은 세션이 새 판의 스크립트를 부르면 판결 줄을 읽지 못한다(판결 줄이 아니면 멈추는 지금 규칙이 받는다). 하위 명령 `state_path.py interview-state` 와 `repo_defaults.py get|check-path interview_dir` 인자는 다르다 — 한 판 동안 9.3.0 앞과 같게 받는다(옛 의도 폴더 · 옛 꼴 이름 경로, `repo_defaults.py` 는 옛 의도 폴더로 잰다). stderr 에 알림 한 줄을 내고, 다음 minor 판에서 지운다(이슈 #337).
- qg 가 돌려준 상태: 묻지 않음
- 전에 한 답: 없음
- 질문 창에 띄운 글(사용자 요청대로 줄였다, 질문 전문과 왜 묻나는 앞 글로 보였다): 수리 PR #345 — 옛 이름 두 자리를 한 판 더 받게 한 것이 실제로 누군가를 끝까지 돌게 해 주나요, 아니면 다음 판에 지울 코드만 늘린 것인가요?
- 지휘자가 앞 글에 더한 사실: 이 받기가 2026-11-25 에 사용자가 「한 판 더 듣는다」 로 정한 것이라는 것(그때 지휘자 권장은 「그대로 둔다」 였다) · 그 한 판 뒤에 지우는 일이 이슈 #337 에 있다는 것
- 답: 의도다
- 답 원문: -
- 답한 때: 2026-11-29 11:27

## 질문 3

- 정체: diff#plugins/spec-distill/skills/intent-sync/SKILL.md#조용한 실패
- 의심하는 것: diff 의 plugins/spec-distill/skills/intent-sync/SKILL.md(없음) 「붙여 쓰면 받은 글의 첫 문장이 구분 줄과 한 문단이 되어 사용자의 원문으로 세지지 않는다.」
- 질문: 구분 줄 바로 밑에 받은 글을 붙여 쓰면 사용자가 한 첫 문장이 원문으로 세어지지 않는 문제를, 분류 규칙은 그대로 두고 「빈 줄을 두라」는 글 한 문장으로만 막았습니다. 모델이 빈 줄을 빠뜨리면 사용자의 첫 문장이 아무 알림 없이 원문에서 빠지는데, 원자료를 글자 그대로 남긴다는 이 일의 핵심(D3)에 이 정도 막기로 충분한가요? 여기는 직접 확인해 보세요 — 빈 줄 없이 구분 줄 밑에 바로 글을 붙인 기록 파일 하나로 원문 대조 검사를 돌려, 첫 문장이 빠졌다는 경고가 나오는지 보세요.
- 왜 묻나: 경고가 없다면 의도 싱크가 사용자의 첫 문장을 원문에서 조용히 잃는 길이 그대로 남습니다.
- 근거의 종류: 읽어서 봄
- 관찰:
  [읽음] plugins/spec-distill/skills/intent-sync/SKILL.md:213 붙여 쓰면 받은 글의 첫 문장이 구분 줄과 한 문단이 되어 사용자의 원문으로 세지지 않는다. 원문 절 안에서 저자가 쓸 수 있는 줄은
- qg 가 돌려준 상태: 묻지 않음
- 전에 한 답: 없음
- 질문 창에 띄운 글(사용자 요청대로 줄였다, 질문 전문과 왜 묻나는 앞 글로 보였다): 수리 PR #345 — 구분 줄 밑 빈 줄을 빠뜨리면 사용자의 첫 문장이 원문에서 조용히 빠지는 것을 「빈 줄을 두라」 는 글 한 문장으로만 막은 것으로 충분한가요?
- 지휘자가 앞 글에 더한 사실: 이 고침이 2026-11-24 에 사용자가 「있는 글자를 다시 쓴다」 로 정한 범위 안에서 한 것이라는 것 · 빈 줄을 빠뜨린 파일로 검사를 돌려 보지는 않았다는 것
- 답: 의도다
- 답 원문: -
- 답한 때: 2026-11-29 11:27

## 질문 4

- 정체: diff#plugins/spec-distill/.claude-plugin/plugin.json#마찰
- 의심하는 것: diff 의 plugins/spec-distill/.claude-plugin/plugin.json(없음) 「"version": "9.3.4",」
- 질문: 판 번호를 PR 마다 손으로 매기는 길을 그대로 두셨는데, 이 PR 은 기본 브랜치를 합칠 때마다 번호를 다시 잡았고, 지금은 열린 PR 둘(#346 · #341)과 다른 브랜치 하나가 같은 plugin.json · CHANGELOG 를 함께 고치고 있습니다(3 · 4 · 2). 이런 충돌이 이만큼 겹쳐도 「머지할 때 번호 매기기」를 계속 미뤄 둘까요?
- 왜 묻나: 계속 미루면 나란히 도는 PR 마다 번호를 다시 잡아야 하고, 같은 판으로 올린 plugin.json 이 충돌 표시 없이 조용히 합쳐질 수 있습니다.
- 근거의 종류: 다른 팀에서 봄
- 관찰:
  2 [다른 팀] - feature/conductor-qg-review-edges — plugins/plugin-audit/.claude-plugin/plugin.json · plugins/plugin-audit/CHANGELOG.md · plugins/quality-gates/.claude-plugin/plugin.json · plugins/quality-gates/CHANGELOG.md · plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/scripts/conductor_ledger.py · plugins/spec-distill/skills/epic-conductor/references/qg-review.md · plugins/spec-distill/tests/test_qg_review_reference.sh
  3 [다른 팀] - feature/qg-planted-text-suite-lock · PR #346 feat(qg,spec-distill): 리뷰어 칸을 경로로 넘기고 차등 테스트가 공유 스위트 잠금을 쥔다 (R7) — plugins/quality-gates/.claude-plugin/plugin.json · plugins/quality-gates/CHANGELOG.md · plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/scripts/merge_check.py · plugins/spec-distill/skills/epic-conductor/references/qg-review.md · plugins/spec-distill/tests/test_merge_check.sh · plugins/spec-distill/tests/test_qg_review_reference.sh
  4 [다른 팀] - feature/conductor-step-guides · PR #341 feat(spec-distill): 리더가 걸음마다 그 지시서만 읽는다 (E2 계획 1) — plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/scripts/conductor_ledger.py · plugins/spec-distill/skills/epic-conductor/references/qg-review.md · plugins/spec-distill/tests/test_conductor_ledger.py · plugins/spec-distill/tests/test_qg_review_reference.sh · plugins/spec-distill/tests/test_repo_literals.sh
- qg 가 돌려준 상태: 상한 넘어 남김
- 전에 한 답: 의도다 · 2026-11-22 15:25 · 2026-11-22-F6-asked.md#1 · 근거가 달라짐
- 달라진 관찰:
  [다른 팀] - feature/qg-planted-text-suite-lock · PR #346 feat(qg,spec-distill): 리뷰어…
  이전 관찰: 246 [다른 팀] - qg-review/python-floor-uv — plugins/plugin-audit/.claude-plugin/plugin.json · plugins/plugin-audit/CHANGELOG.md · plugins/project-init/.claude-plugin/plugin.json · plugins/project-init/CHANGELOG.md · plugins/quality-gates/.claude-plugin/plugin.json · plugins/quality-gates/CHANGELOG.md · plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · shared/README.md
  3 [다른 팀] - feature/qg-planted-text-suite-lock · PR #346 feat(qg,spec-distill): 리뷰어 칸을 경로로 넘기고 차등 테스트가 공유 스위트 잠금을 쥔다 (R7) — plugins/quality-gates/.claude-plugin/plugin.json · plugins/quality-gates/CHANGELOG.md · plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/scripts/merge_check.py · plugins/spec-distill/skills/epic-conductor/references/qg-review.md · plugins/spec-distill/tests/test_merge_check.sh · plugins/spec-distill/tests/test_qg_review_reference.sh
  4 [다른 팀] - feature/conductor-step-guides · PR #341 feat(spec-distill): 리더가 걸음마다 그 지시서만 읽는다 (E2 계획 1) — plugins/spec-distill/.claude-plugin/plugin.json · plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/scripts/conductor_ledger.py · plugins/spec-distill/skills/epic-conductor/references/qg-review.md · plugins/spec-distill/tests/test_conductor_ledger.py · plugins/spec-distill/tests/test_qg_review_reference.sh · plugins/spec-distill/tests/test_repo_literals.sh
- 답: 묻지 않음(상한 넘어 남김)
- 답 원문: -
- 답한 때: -

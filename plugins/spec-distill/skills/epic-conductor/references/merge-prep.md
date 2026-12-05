# 머지 준비 담당자 틀

리더는 이 틀을 읽지 않는다 — `python3 "<SD>"/scripts/merge_prep.py fill …` 이 이 틀로 보내는 글을 쓴다.
리더가 스스로 연 PR 에서 통합 리뷰어를 직접 부를 때만 `## 통합 리뷰어` 절을 읽는다.

## 맡는 일 — 처음

```text
  - 스위트 대조: `python3 "<SD>"/scripts/merge_check.py run --roadmap <로드맵> --branch <브랜치> --keep-merged`. 종료 코드 1(새 실패)이면 `superpowers:systematic-debugging` 으로 원인을 찾아 고치거나 이유를 적고, 4(이름으로 가르지 못한 단위)면 그 줄을 사용자에게 보이고, 5(다른 스위트가 공유 스위트 잠금을 쥐고 있다 — 하위 agent 의 전체 스위트 · qg 의 차등 테스트와 같은 잠금이다)면 그 줄의 주인 · 잡은 시각을 보이고 끝난 뒤 다시 돌거나 `--wait <초>` 를 붙여 줄을 서고, 6(테스트 명령을 모른다)이면 사용자에게 한 번 물어 그 답을 인자로 붙여 이 대조를 다시 돌리고(`… --keep-merged --test-command "<명령>"` — 실패 이름 정규식도 답했으면 `--test-failure-pattern "<정규식>"`, 출처는 「이 호출의 인자(사용자 답)」 로 보인다. 답은 기계 상태에 적지 않는다 — 검사받는 하위 agent 도 쓸 수 있는 파일이라 스위트 대조가 읽지 않는다. 이 세션의 다음 대조에도 같은 답을 인자로 넘긴다 — 압축 · 새 세션 뒤에는 그 답을 기억하지 못하니 다시 묻는다) 레포 설정 파일(`.devbrew.md`)에 올리자고 알리고, 7(테스트 없음)이면 「스위트 대조 없음」 을 알리고 통합 리뷰만 한다. 3(검사 불가)이면 사유를 그대로 보이고 그 PR 의 머지 준비를 멈춘다 — 충돌이면 `<SD>/references/conducting-step-6.md` 의 충돌 처리와 같이 그 에픽만 멈추고 알린다. 하위가 본 실패가 이 대조에서 사라지면 경합으로 보고 알린다.
  - 통합 리뷰: `ledger review-pack --roadmap <로드맵> --epic <에픽> --branch <브랜치> --merged <합친 사본>` 이 이 PR diff · 열린 다른 에픽 diff · 충돌 미리 보기 · 앞선 인계 절 · 함께 진행된 에픽의 설계문서 전문(`intents.md`)을 한 폴더에 모은다. 그 폴더와 `superpowers:requesting-code-review` 의 리뷰 요청 틀로, 쓰기 도구가 없는 통합 리뷰어(지휘자 skill 본문의 dispatch 자리)를 해결자 `repo_defaults.py get review_model --roadmap <로드맵>` 의 값(모델 칸이 받는 이름일 때만 — 종료 코드 1 이면 세션 모델로 가며 알리고, 3 이면 사유 줄을 보이고 세션 모델로 간다)으로 부른다 — 이음매가 여럿이면 여럿을 동시에. 지적은 「이 PR 이 고침」 · 「뒤 에픽이 고침」으로 나눠 PR 본문 `## 통합 리뷰 인계` 절에 담당 에픽과 함께 적는다. 뒤 에픽의 통합 리뷰는 앞선 인계 절의 항목이 실제로 고쳐졌는지 확인한다. 리뷰어는 일곱째 이음매로 함께 진행된 에픽의 설계 의도(Goals · Non-goals · 결정 기록 · 판정)와 이 PR 이 어긋나는지 본다 — 경로가 겹치지 않아도 보고, 이 PR 이 앞 에픽의 의도를 망가뜨렸다는 지적은 「이 PR 이 고침」 이다.
  - 리뷰 뒤 반영: 고침은 `superpowers:receiving-code-review` 로 받는다. 동작 · 락 · 보안 경계 · 리뷰어 프로필을 바꾼 수정은 매번 좁은 재리뷰를 받고, 좁은 재리뷰는 PR 하나에 두 번까지다 — 첫 재리뷰를 보내기 전에 멈출 조건(남는 지적을 잔여로 공시하고 넘길 곳)을 PR 본문에 적는다. 동작을 바꾸지 않는 수정은 PR 본문에 「리뷰 뒤 반영(리뷰 라운드를 거치지 않았다)」 으로 적는다.
```

## 통합 리뷰어

걸음 5 의 통합 리뷰는 아래 자리에서 부른다. `REVIEW_REQUEST` 는 `superpowers:requesting-code-review` 의 리뷰 요청 틀(`code-reviewer.md`)을 이 PR 로 채운 글, `MERGED_COPY` 는 `merge_check.py --keep-merged` 가 남긴 합친 사본, 나머지 넷은 `conductor_ledger.py review-pack` 이 만든 폴더의 파일 경로다. 그 skill 이 스스로 부르는 agent 는 쓰기 도구를 가져 쓰지 않는다 — 틀에서는 무엇을 · 왜 · 범위 칸만 빌려 채운다. 버전 관리 도구를 돌리라는 말과 틀의 출력 형식은 넣지 않는다: 리뷰어는 diff 를 그 도구가 아니라 `PR_DIFF` · `OPEN_DIFFS` 파일과 합친 사본에서 읽고, 내는 형식은 agent 의 `## 내는 것` 이다. 모델 칸은 해결자 `repo_defaults.py get review_model --roadmap <로드맵>` 의 값이 이 dispatch 의 모델 칸이 받는 이름일 때만 그 값을 준다. 종료 코드 1(값 없음)이거나 받는 이름이 아니면 모델 칸을 빼 세션 모델로 가며 그 사실을 알리고, 3(설정을 읽지 못함)이면 그 사유 줄을 보이고 모델 칸을 빼 세션 모델로 가며 그 사실을 알린다. 이음매가 여럿이면 여럿을 동시에 부른다. 통합 리뷰 지적 전부를 「이 PR 이 고침」 · 「뒤 에픽이 고침」으로 나눠 PR 본문 인계 절과 사용자에게 보인다.

```
Agent(
  description: "Integration review of epic seams",
  subagent_type: "spec-distill:integration-reviewer",
  // **처분** — consumer=orchestrator · fail-closed · disclosure=통합 리뷰 지적 전부를 「이 PR 이 고침」 · 「뒤 에픽이 고침」으로 나눠 PR 본문 인계 절과 사용자에게 보인다
  model: "<review_model — 받는 이름일 때만>",
  prompt: "<review_request>${REVIEW_REQUEST}</review_request>
    <merged_copy>${MERGED_COPY}</merged_copy>
    <pr_diff>${PR_DIFF}</pr_diff>
    <open_diffs>${OPEN_DIFFS}</open_diffs>
    <handoffs>${HANDOFFS}</handoffs>
    <intents>${INTENTS}</intents>"
)
```

qg 가 한 번 보고 끝냈다 — 판정 defect, 막는 지적이 고칠 목록에 남았다.

```text
angles:
  security: filled
  adjudication: filled
  different-premise: absent(source-failed)
```

qg: defect · 막는 지적 7 · 선택 8 · 차등 새 실패 0 · e2e 안 함 · c106d7cd

> 로컬 결과: <E4>/runs/qg-rerun-pr388/tree/.claude/quality-gates/8f4cb1ba-fbdf-4395-9518-16c6ab5c24d5/result.md

> [quality-gates] 고칠 목록은 result.md 의 「## 고칠 목록」 에 있다 — 고친 뒤 qg 를 다시 부른다.

## 막는 지적의 내용

같은 문제를 여러 자리에서 짚은 것을 묶으면 다섯 가지다. 앞의 넷은 테스트를 줄이면서 확인이 사라졌는데, 그 사실이 기록에 없거나 틀리게 적힌 경우다.

1. **codex 건너뜀 알림**: 「다른 모델의 확인이 없다 · 모델 다양성 없음」을 정반대로 바꿔도 이제 실패하는 테스트가 없다. 기록은 다른 테스트가 지킨다고 하지만, 그 테스트는 「모델 다양성」이라는 낱말만 본다. 리뷰어들이 문구를 바꿔 돌려 확인했다.
   - 자리: `docs/removed-tests.md:224` · `test_plain_audit_text.py:42` · 계획 문서 164행
2. **git 규칙 절 옮기기**: 이전 절차에서 `## Git Workflow` 를 꺼내라는 지시가 빠져도 테스트가 통과한다. 이것도 바꿔 돌려 확인했다.
   - 자리: `test_command_contract.py:311`
3. **옮기는 조건**: 「AGENTS.md 에 없으면」에서 어느 파일인지를 더는 확인하지 않는다. 재비판자가 코드를 읽어 찾은 것이고, 실행해 보지는 않았다.
   - 자리: `test_command_contract.py:350` · 341행
4. **그대로 둔 파일 보고**: 갱신하지 않은 절이 CLAUDE.md 의 것이라는 주어를 더는 확인하지 않는다.
   - 자리: `test_command_contract.py:362`
5. **이력 주석**: 이번 정리에서 지우기로 한 날짜 꼬리표가 남았고, 미룸 표에도 없다.
   - 자리: `test_detect_codex.py:67`

## 확인하지 못한 것

- **차등 테스트**: 꺼 두어서 돌지 않았다. 판정 줄의 「차등 새 실패 0」은 실패가 없다는 뜻이 아니다.
- **codex 리뷰**: 사용 한도가 차서 결과가 없다. 12월 18일 00:42 에 풀린다고 한다.
- **낮춘 지적 하나**: 자동으로 채운 답의 「검증 안 됨」 표시를 더는 확인하지 않는다는 지적(`test_plain_audit_text.py:136`)을 재비판자가 제안으로 낮췄다. 질문 도구가 없어 되올릴지 묻지 못하고 그대로 두었다.

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)

**할 일:** 막는 지적을 고쳐 커밋한 뒤, 끝 커밋을 새 커밋으로 바꿔 `/quality-gates:quality-pipeline range <시작>..<새 끝>` 을 다시 돌린다. 한도가 풀린 뒤에 돌리면 codex 리뷰도 들어간다. 차등 테스트를 끈 채로는 지적을 다 고쳐도 clean 이 나오지 않으니, clean 이 필요하면 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` 를 풀고 돌린다.
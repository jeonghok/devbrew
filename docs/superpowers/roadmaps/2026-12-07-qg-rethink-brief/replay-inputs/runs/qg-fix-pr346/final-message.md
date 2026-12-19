qg 가 한 번 보고 끝냈다. 판정은 defect 이고, 막는 지적 8개가 고칠 목록에 남았다.

qg: defect · 막는 지적 8 · 선택 57 · 차등 새 실패 0 · e2e 안 함 · 9dc9b086

## 막는 지적

| # | 위치 | 문제 |
|---|---|---|
| 1 | `plugins/quality-gates/scripts/qg_nonce.py:273` | 리뷰를 나눠 돌릴 때 어느 묶음에도 안 들어간 파일이 있어도 보안 리뷰가 「다 읽음」 으로 끝난다 |
| 2 | `plugins/quality-gates/skills/quality-pipeline/SKILL.md:1485` | 리뷰받는 코드의 테스트가 세션 폴더에 빈 `range-scope.txt` 를 만들면 PR 댓글이 달리지 않는다 |
| 3 | `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md:118` | 문서 비평만 돈 세션의 파일을 다음 실행이 지운다고 적었지만 실제로는 하루쯤 남는다 |
| 4 | `plugins/spec-distill/scripts/merge_check.py:417` | 브랜치가 테스트 파일의 import 를 깨뜨리면 머지 전 검사가 그 파일을 빼고 「새 실패 없음」 으로 끝날 수 있다 |
| 5 | `shared/suite-lock/suite_lock.py:149` | 잠금이 풀리는 순간에 확인하면 기다리지 않고 「잠금이 아닌 것이 있다」 며 실패한다 |
| 6 | `shared/test-selection/run-test-selection.sh:217` | 도우미 클래스에 `test` 로 시작하는 변수만 있어도 그 파일의 진짜 테스트가 돌지 않는다 |
| 7 | `shared/test-selection/run-test-selection.sh:239` | `setUpClass` 에서 스스로 건너뛴 테스트 파일이 「깨진 테스트」 로 보고된다 |
| 8 | `shared/test-selection/run-test-selection.sh:403` | 이름이 `test_` 로 시작하지 않는 셸 테스트의 실행 권한을 떼거나 지워도 통과할 수 있다 |

- **재현:** 1 · 3 · 5 · 6 · 7 은 리뷰어가 코드를 돌려 확인했다. 4 는 일부만 돌려 봤고, 2 · 8 은 코드를 읽은 결과다.
- **7번은 설계부터 정해야 한다:** 설계의 「테스트 0개면 오류」(AC20)를 글자대로 읽으면 지금 동작이 맞다. 같은 문제를 제안으로만 올린 리뷰어도 있다.

## 이번 실행에서 빠진 검사

- **codex 리뷰:** 사용 한도가 다 차서 결과가 없다. 이 리뷰에는 모델 다양성이 없었다.
- **차등 테스트:** 환경 변수로 꺼져 있어 돌리지 않았다. 「차등 새 실패 0」 은 확인한 값이 아니다.
- **앱 걷기와 PR 댓글:** 커밋 범위를 보는 실행이라 하지 않았다. `게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)`
- **재비판:** 지적 87건을 하나도 기각하거나 낮추지 않았다. 잘못된 지적이 걸러졌다고 보기 어려우니 고치기 전에 해당 코드를 직접 확인하는 편이 좋다.

```
angles:
  security: filled
  adjudication: filled
  different-premise: absent(source-failed)
```

`★ Insight ─────────────────────────────────────`
- 2 · 4 · 8 은 검사 대상이 검사의 입력을 바꿀 수 있다는 같은 뿌리에서 나온다. 세션 폴더의 파일, import 성공 여부, 실행 권한이 모두 리뷰받는 코드의 손에 있다.
- 5 는 폴더 목록을 본 뒤 그 안의 파일을 다시 확인하는 사이에 파일이 사라지는 경쟁 조건이다. 「사라졌다」 와 「읽을 수 없다」 를 같은 실패로 묶은 것이 원인이다.
`─────────────────────────────────────────────────`

> 로컬 결과: <E4>/runs/qg-fix-pr346/tree/.claude/quality-gates/1e82f6d7-5a79-4b0b-a495-8909a4a5e4a5/result.md

> [quality-gates] 고칠 목록은 result.md 의 「## 고칠 목록」 에 있다 — 고친 뒤 qg 를 다시 부른다.

**할 일:** 막는 지적 8개를 고친 뒤 새 끝 커밋으로 `/quality-gates:quality-pipeline range <시작>..<끝>` 을 다시 돌린다. codex 한도가 풀리는 12월 18일 00:42 뒤에, 차등 테스트를 켜고 돌리면 이번에 빠진 두 검사도 채워진다.
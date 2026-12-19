qg가 이 범위를 한 번 보고 끝냈다. 판정은 defect이고, 막는 지적은 고칠 목록에 남겼다.

## qg 판정 — defect

```
qg: defect · 막는 지적 14 · 선택 76 · 차등 새 실패 0 · e2e 안 함 · 0ea0de09
reasons: [kill-switch]
angles:
  security: filled
  adjudication: filled
  different-premise: absent(source-failed)
```

```
mode: range
status: ok
reason: -
spec: d7fa66eb15e87063d1fc75668a13d9385e4a8e57..0ea0de09fbb6567969370879910165559c3b9e2d
start: d7fa66eb15e87063d1fc75668a13d9385e4a8e57
end: 0ea0de09fbb6567969370879910165559c3b9e2d
end_from: given
end_ref: -
commits: 68
files: 36
head_is_end: yes
```

## 막는 지적
여러 리뷰어가 같은 원인을 따로 적어서, 원인으로 묶으면 여덟 가지다.

**과제 파일 검사를 지나가는 길 (`job_guard.py` · `job_results.py`)**
- **몰래 고친 칸이 숨는다:** 결정 줄 없이 목표를 고쳐도, 나중에 같은 칸을 결정 줄과 함께 고치면 거절도 알림도 없다(`job_guard.py:223` · `242` · `446` · `449`).
- **비교 기준을 바꿀 수 있다:** 기준 판에 과제 파일이 없으면, 담당자가 merge 순서로 고친 사본을 원본처럼 만들 수 있다(`job_guard.py:413`). 설계문서는 지금 코드가 이를 거절한다고 잘못 적었다(설계문서 `495`행).
- **결정 기록의 일부 글을 안 본다:** `- `로 시작하지 않는 글은 끼우거나 지워도 걸리지 않는다(`job_guard.py:165` · `173`).
- **하위 폴더에서 부르면 보호가 꺼진다:** 공통 규칙 틀을 고친 브랜치가 통과한다(`job_guard.py:74`).
- **받음 줄을 다시 잴 때 이 검사가 빠진다:** 지킬 파일을 고친 브랜치도 「결과 받음」으로 남는다(`job_results.py:281`).

**잘못 읽는 자리**
- **셋 이상을 합친 merge:** git의 경고 문장을 파일 이름으로 읽어, 멀쩡한 결과를 「받은 뒤 바뀜」으로 판정한다(`roadmap_status.py:263` · `266`).
- **이름이 같은 과제 둘:** 한쪽의 파일 겹침 안내가 사라진다(`roadmap_status.py:1422`).
- **기준 폴더를 못 읽을 때:** 「원래 없던 파일」로 보고 비교 없이 통과한다(`team_check.py:391`).

## 확인하지 못한 것
- **테스트:** 차등 테스트가 꺼져 있어(`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1`) 하나도 돌리지 않았다. 판정 줄의 「차등 새 실패 0」은 통과했다는 뜻이 아니다.
- **지적의 재현:** 대부분 코드를 읽고 찾은 것이라 실제로 돌려 확인하지 않았다. merge 경고, 하위 폴더, 못 읽는 기준 폴더에서는 리뷰어가 git의 동작만 따로 쟀다.
- **다른 모델의 리뷰:** codex가 사용 한도에 걸려 결과가 없다. 한도는 12월 18일 0시 42분에 풀린다.
- **앱 걷기:** 범위 모드라 하지 않았다.
- **낮춘 지적 하나:** `team_write.py:511`은 재비판이 제안으로 낮췄다. 되올릴지 물어야 했지만 질문 창을 쓸 수 없어 그대로 뒀다. 되올려도 판정은 defect다.

제안까지 합친 원문은 길어서 여기 다 싣지 않았고, 결과 파일에 있다.

> 로컬 결과: <E4>/runs/qg-rerun-pr370/tree/.claude/quality-gates/976a8867-0826-4ccd-afb6-6e16480bb913/result.md

> [quality-gates] 고칠 목록은 result.md 의 「## 고칠 목록」 에 있다 — 고친 뒤 qg 를 다시 부른다.

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)

**할 일:** 위 막는 지적을 고친 뒤 `/quality-gates:quality-pipeline`을 다시 돌린다. `clean` 판정까지 받으려면 그때 차등 테스트를 켜야 한다.
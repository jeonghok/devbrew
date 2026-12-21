qg 가 한 번 보고 끝냈다. 판정은 defect 이고, 막는 지적이 고칠 목록에 남았다.

## qg 판정 — defect

`qg: defect · 막는 지적 12 · 선택 61 · 차등 새 실패 0 · e2e 안 함 · b1c08a44`

> 로컬 결과: <E4>/runs/qg-fix-pr194/tree/.claude/quality-gates/9065cdc1-55cf-4f2f-b8e1-fdbe9a685d3f/result.md

> [quality-gates] 고칠 목록은 result.md 의 「## 고칠 목록」 에 있다 — 고친 뒤 qg 를 다시 부른다.

### 막는 지적

12개 가운데 서로 겹치는 것을 묶으면 문제는 8가지다. 모두 코드를 읽어서 찾은 것이고, 실행해서 재현하지는 않았다.

| 심각도 | 문제 | 위치 |
|---|---|---|
| CRITICAL | 리뷰 결과를 임시 파일에 둔 채 검사 대상의 테스트를 돌린다. 악성 테스트가 지적을 지우고 통과 판정을 받을 수 있다. | `SKILL.md:524` |
| IMPORTANT | 커밋 메시지나 PR 본문에 태그를 넣으면 리뷰어에게 가짜 채점 기준을 줄 수 있다. | `SKILL.md:328` |
| IMPORTANT | 재비판이 「더 심각하다」고 하면서 등급을 빠뜨리거나 잘못 적으면, 선택 사항으로 남아 통과할 수 있다. | `synthesize_findings.py:407`, `:408` |
| IMPORTANT | 심각도를 낮춘 지적이 같은 줄의 사소한 지적과 합쳐져 보고서에서 사라진다. | `synthesize_findings.py:307`, `:311`, `:314` |
| IMPORTANT | 같은 줄의 지적 둘을 모두 낮춰도 의견이 갈린 것으로 읽혀, 결함으로 막힌다. | `synthesize_findings.py:421` |
| IMPORTANT | 테스트 비교를 안 돌려도 판정 줄에 「새 실패 0」으로 찍힌다. | `SKILL.md:743` |
| IMPORTANT | 하위 폴더에서 시작하면 테스트 기록 파일만 다른 폴더에 생기고 정리되지 않는다. | `SKILL.md:105`, `differential-test.md:901` |
| IMPORTANT | 깨진 응답을 보는 테스트가 옛 블록 이름을 써서, 실제로는 「응답 없음」만 확인한다. | `test_angle_coverage.sh:378` |

지적 73개의 원문과 고칠 방법은 분량이 커서 여기 다 싣지 않았고, 결과 파일에 그대로 있다.

### 확인하지 못한 것

- **테스트 비교:** 환경 변수로 꺼져 있어 돌리지 않았다. 판정 줄의 「차등 새 실패 0」은 새 실패가 없다는 뜻이 아니다.
- **codex 리뷰:** 사용 한도가 차서 실패했다. 이 리뷰에는 다른 계열 모델의 시각이 없다.
- **낮춘 지적 9개:** 재비판이 중요에서 제안으로 낮췄다. 질문 창을 쓸 수 없어 되올릴지 묻지 못했고, 낮춘 대로 두었다. 결과 파일의 「낮춘 지적」에 이유와 함께 있으며, 모두 되올려도 판정은 defect 그대로다.
- **앱 걷기와 PR 코멘트:** 커밋 범위를 지정한 실행이라 둘 다 하지 않았다.

<details><summary>리뷰 각도와 범위 원문</summary>

```text
angles:
  security: filled
  adjudication: filled
  different-premise: absent(source-failed)
verdict: defect
reasons: [kill-switch]

mode: range
status: ok
reason: -
spec: 310ce78f4318270ba371880c6c176cff748f495d..b1c08a4408f101d375d506adec515d2194287acd
start: 310ce78f4318270ba371880c6c176cff748f495d
end: b1c08a4408f101d375d506adec515d2194287acd
end_from: given
end_ref: -
commits: 34
files: 84
head_is_end: yes
```

</details>

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)

**할 일:** 결과 파일의 「막는 지적」을 CRITICAL 부터 고쳐 커밋한 뒤, 끝 커밋을 새 커밋으로 바꿔 `/quality-gates:quality-pipeline range 310ce78f..<새 커밋>` 을 다시 돌린다.
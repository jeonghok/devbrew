---
paths:
  - "plugins/cloud-build/**"
---

# cloud-build 의 계약

- **클라우드 결과는 통과 판정이 아니다.** 맥에서 무엇을 다시 돌릴지만 정한다. 받지 못했으면 맡긴 테스트를 맥에서 모두 돌린다.
- **결과 줄(`FAILED` · `SKIPPED` · `SUITE` · `알림:`)과 `LIST` 줄의 꼴은 세 곳이 함께 쓴다.** 이 skill, `tools/cloud-env/README.md`, `plugins/spec-distill/references/merge-cloud.md` 다. `LIST` 는 옮긴 줄이 빠지지 않았는지 보는 체크섬이라, 만드는 명령이 다르면 결과를 쓸 수 없다.

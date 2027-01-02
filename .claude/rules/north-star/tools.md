---
paths:
  - "tools/**"
---

# 개발 도구의 계약

- **`suite/run-all.sh` 의 결과 줄은 다른 곳이 글자로 읽는다.** `FAILED <파일>: <이름>` · `SKIPPED …` · `SUITE 커밋 …` · `알림: ` 줄과 `SUITE_ONLY_FAILED_FILE` 이다. 읽는 곳은 `.devbrew.md` 의 `test_failure_pattern`, spec-distill 의 스위트 대조와 `references/merge-cloud.md`, cloud-build 의 skill 이다.
- **`FAILED` 줄에 돌 때마다 바뀌는 글자를 싣지 않는다.** 기준선과 브랜치의 줄을 글자로 견주므로 같은 실패가 새 실패로 잡힌다.
- **`cloud-env/README.md` 의 「시킬 말」 과 「일부만 돌릴 때」 는 cloud-build 가 기본 브랜치에서 읽어 따른다.** 결과 줄과 `LIST` 줄을 내는 명령은 cloud-build 의 skill, spec-distill 의 `references/merge-cloud.md` 와 같은 값을 내야 한다.
- **`release/merge_pr.py` 는 spec-distill 의 `scripts/gh_repo.py` 를 가져다 쓴다.** `gh` 를 부르는 길을 따로 만들지 않는다.

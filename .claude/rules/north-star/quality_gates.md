---
paths:
  - "plugins/quality-gates/**"
---

# quality-gates 의 계약

- **결과 파일의 이름과 절은 spec-distill 이 읽는다.** `result.md` 의 `## 판정` · `## 범위` · `## 고칠 목록`(그 아래 「막는 지적」 · 「차등 회귀」)과 `findings-pre-merge.yaml` 이다. 읽는 쪽은 `plugins/spec-distill/scripts/qg_review_archive.py` 이고, 바꾸면 함께 고친다. 압축 알림 훅도 `## 판정` 줄이 있는지로 끝났는지를 가린다.
- **코드의 판정 낱말과 사유는 `scripts/verdict.py` 에만 둔다.** 여러 곳이 정하면 같은 실행이 다르게 판정된다.
- **코드 파이프라인은 리뷰하는 코드를 고치지 않는다.** 판정과 고칠 목록만 낸다. 고치는 것은 부른 쪽의 일이다. 문서 비평은 문서를 고치고 커밋한다.
- **security-reviewer 에 웹 도구를 주지 않는다.** 소스를 읽는 리뷰어에게 웹을 주면 코드가 밖으로 나갈 길이 생긴다.
- **GitHub 에 글을 쓰는 스크립트는 `scripts/publish-comment.sh` 하나다.** 비밀값 검사가 그 앞에 있다.
- **origin 에서 GitHub 호스트를 정하는 규칙은 `scripts/gh-repo.sh` 와 spec-distill 의 `scripts/gh_repo.py` 에 따로 있다.** 한쪽을 고치면 다른 쪽도 본다.

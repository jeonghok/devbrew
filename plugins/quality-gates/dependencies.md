---
type: devbrew-dependencies
plugin: quality-gates
---

# quality-gates 의존

| 이름 | 없을 때 |
|---|---|
| python | 진입의 의존 확인이 돌지 못해 그 자리에서 멈춘다 |
| python-hook | Python 을 찾지 못하면 훅이 돌지 않는다 — 압축 뒤 세션 시작 안내가 그 사실을 알린다. README Prerequisites 의 Python 줄 |
| git | 진입에서 멈추고 git 을 설치하라고 보인다 |
| gh | gh 를 쓰는 진입(quality-pipeline)에서 멈추고 gh 설치 방법을 보인다. 게시 전에 origin 호스트의 인증을 확인하고(`gh auth status --active --hostname`) 실패하면 `failed: gh-unauthenticated` 로 알린다. SSH 꼴 origin 은 ssh(`ssh -G`)로 별칭 호스트를 풀어서, ssh 가 없으면 origin 을 https 꼴로 바꾸거나 ssh 를 설치하라고 보이고 멈춘다 |
| pr-review-toolkit | 없으면 이 리뷰어를 건너뛰고 나머지로 진행한다(README Prerequisites 의 optional 의존) |
| herdr-core | 코드 리뷰의 codex 를 띄우지 못한다. 사유 `hc_missing` 을 알리고 codex 없이 나머지 리뷰를 잇는다. 문서 비평은 쓰지 않는다 |

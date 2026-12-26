---
type: devbrew-dependencies
plugin: quality-gates
---

# quality-gates 의존

| 이름 | 없을 때 |
|---|---|
| python | 의존 확인보다 먼저 도는 사전 검사(`scripts/entry_preflight.py`)가 돌지 못해 플랫폼이 호출을 끊는다(헤드리스에서는 출력 없이 끝난다) |
| python-hook | Python 을 찾지 못하면 훅이 돌지 않는다 — 압축 뒤 세션 시작 안내가 그 사실을 알린다. README 「사전 요건」 의 Python 3 줄 |
| git | 진입에서 멈추고 git 을 설치하라고 보인다 |
| gh | gh 를 쓰는 진입(quality-pipeline)에서 멈추고 gh 설치 방법을 보인다. 게시 전에 origin 호스트의 인증을 확인하고(`gh auth status --active --hostname`) 실패하면 `failed: gh-unauthenticated` 로 알린다. SSH 꼴 origin 은 ssh(`ssh -G`)로 별칭 호스트를 풀어서, ssh 가 없으면 origin 을 https 꼴로 바꾸거나 ssh 를 설치하라고 보이고 멈춘다 |
| pr-review-toolkit | 없으면 이 리뷰어를 건너뛰고 나머지로 진행한다(README Prerequisites 의 optional 의존) |
| herdr-core | 코드 리뷰와 문서 비평의 codex 를 띄우지 못한다. 사유 `hc_missing` 을 알리고 codex 없이 나머지 리뷰를 잇는다. |
| codex | 선택 의존이다. 깔려 있지 않거나 로그인돼 있지 않으면 codex 없이 나머지 리뷰를 잇는다. 코드 리뷰는 사유와 함께 설치(`npm i -g @openai/codex`) · 로그인(`codex login`) 방법을 알리고, 문서 비평은 사유만 알린다 |
| curl | 선택 의존이다. e2e 의 API 시나리오를 걸을 때만 쓴다. 미리 확인하는 스크립트가 없어, 없으면 그 시나리오를 걷다가 드러난다 |
| pgrep/ps | 선택 의존이다. 둘 다 e2e 가 띄운 앱을 내릴 때 쓴다. `ps` 가 없으면 띄울 때 프로세스의 시작 시각을 적지 못해, 앱을 내리지 않고 `stop-failed` 로 알린다. `pgrep` 이 없으면 종료 신호(TERM)만 보내고 강제 종료(KILL)는 하지 않는다. 남은 프로세스를 확인하지 못한 채 내렸다고(`stopped: pgid=…`) 알리고 앱의 기록도 지우므로, 앱이 남아 있을 수 있다. `ps` 는 `/quality-gates:quality-pipeline` 을 시작할 때마다 앞 세션이 남긴 사본 · 워크트리 · 임시 폴더를 지우는 정리(`scripts/reclaim.py`)도 쓴다. 이 정리는 `lsof` 도 쓴다. 둘 가운데 하나라도 없으면 그 안에서 도는 세션이 있는지 확인하지 못해, 지우지 않고 까닭과 함께 `남김` 으로 알린다 |
| 브라우저 MCP | 선택 의존이다. e2e 의 웹 화면 시나리오를 걸을 때만 쓴다. 없으면 그 시나리오를 `걸을 도구 없음` 으로 표시하고 고르게 하지 않는다 |

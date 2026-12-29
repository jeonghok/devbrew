# 견주기 표본

![표본의 구조](diagrams/map.svg)

`shared/tests/test_map_check.py` 가 이 목록과 그림을 하나씩 망가뜨려 본다. 그림은 diagram-design 으로 그렸다.

## 구조

```mermaid
flowchart LR
  classDef planned stroke-dasharray: 8 4
  classDef open stroke-dasharray: 2 3
  web["웹 화면"]
  api["수집기 (API)"]
  worker["처리 작업자"]
  store["저장소"]
  notify["알림"]:::planned
  login["로그인"]:::open
  web -->|"sendWebhook 요청"| api
  web -->|"상태를 묻는다"| api
  api -->|"작업을 큐에 넣고 기다리지 않는다(비동기)"| worker
  worker -->|"결과를 쓴다"| store
  api -->|"조회한다"| store
  worker -.->|"gRPC (mTLS)"| notify
  web -.-> login
```

## 모듈

- **웹 화면** · web · 있음 · Next.js, TypeScript · web/ — 사용자가 요청을 넣고 결과를 본다
- **수집기 (API)** · api · 있음 · FastAPI · services/api/ — 요청을 받아 작업으로 넘긴다
- **처리 작업자** · worker · 있음 · Python, Celery · services/worker/ — 작업을 꺼내 처리한다
- **저장소** · store · 있음 · PostgreSQL · db/ — 요청과 결과를 보관한다
- **알림** · notify · 앞으로 · SES · — — 끝난 작업을 알린다
- **로그인** · login · 안 정함 · — · — — 사용자를 확인한다

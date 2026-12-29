# 로컬 결과 `result.md`

`.claude/quality-gates/<session-id>/result.md` 는 한 번의 `/quality-gates:quality-pipeline` 이 남기는 로컬 결과다. 게시
코멘트에 실리지 않는 것 — 지적 전부(SUGGESTION 포함) · 고칠 목록 · 차등 요약 — 이 여기 남는다.

`<session-id>` 는 `$CLAUDE_CODE_SESSION_ID` 이고 `[A-Za-z0-9_-]{8,}` 를 통과해야 한다. 형제 폴더는
다른 세션의 것이다 — 건드리지 않는다. 같은 세션에서 qg 를 다시 부르면 앞 실행이 끝났을 때(`result.md` 에
`## 판정` 이 있을 때)만 이 폴더를 새로 만든다 — 아래 `## 생명주기`.

qg 밖에서 이 폴더의 파일을 이름으로 읽는 쪽이 있다 — spec-distill 리더의 머지 앞 리뷰가 `result.md` 의
`## 판정` · `## 범위` · `## 고칠 목록`(`### 막는 지적` · `### 차등 회귀`) 와
`findings-pre-merge.yaml` 의 키를 읽는다. 이 이름을 바꾸면 그쪽도 함께 바꾼다.

## 형식

```markdown
---
session_id: "<sid>"
started_at: "<ISO-8601 UTC>"
---

# qg result

## 판정

<verdict.py 출력 원문 — verdict: · reason: · reasons: 줄과 판정 줄. `verdict: not-certified` 에 `reason: trivia`(파이프라인을 건너뜀) ·
 `reason: scope-empty`(대조할 대상이 0)이면 리뷰할 대상이 없던 실행이다>

## 범위

<`range-scope.txt` 원문(mode · status · start · end · end_from · commits · files …) — 범위 모드일 때만>

## 문서 경로

<`review-i1.doc-paths` 요약 줄 — doc_paths_source · doc_paths · bad_patterns · excluded · kept_model —
 과 `self_state: <건너뛴 qg 상태 파일 수>`. 경로 목록(exclude · kept 줄)은 싣지 않는다>

## 생성 파일

<`review-i1.gen-files` 를 `gen_files.py section` 이 옮긴 것 — 수 여섯 줄(generated_excluded · generated_flagged ·
 generated_kept · large_files · too_large · batches) 뒤에 경로 줄. 칸은 탭으로 나눈다 — `exclude` · 경로 · name|base-attr ·
 더한 줄 · 뺀 줄 / `flag` · 경로 · new-file|local-attr|change-attr|mode-change|no-origin-head /
 `kept` · 경로 · repo-attr|change-attr|only-generated / `large` · 경로 · 바이트 / `too-large` · 경로 · 바이트. 경로는 `review-diff.sh` 가 이스케이프한 꼴이다. 경로 줄이 이백 줄을
 넘으면 exclude → flag → kept → large → too-large 차례로 그 종류의 뒤에서부터 덜고 `… 외 <던 수>개` 한 줄로 닫는다>

## 지적

<합성기 표 원문 — 살아남은 지적 전부, SUGGESTION 포함>

## 낮춘 지적

<합성기 「낮춘 지적」 표 원문 — 번호 · 위치 · 원래 심각도 · 내용 · 낮춘 이유. 사용자가 되올린 행은 이유 칸 머리에 (사용자가 되올림) — 재비판이 낮춘 지적이 있을 때만>

## codex

<답의 원문 파일 경로 · 옮긴 지적 수(못 불렀거나 실패했으면 그 사유) · 재비판 뒤에 나와 판정에 넣지 않은 지적 — codex 를 부른 실행일 때만>

## 고칠 목록

<Step 4.5 의 고칠 목록 — `### 막는 지적` · `### 제안` · `### 차등 회귀` 세 절, 빈 절은 (없음)>

## 차등 테스트

<`differential.yaml` 의 attribution_status · degrade_causes · resolution_disclosure · per_adapter 원문과
 `differential-not-counted.md`(커버리지로 세지 않은 테스트), 없으면 (이번 실행에 차등 출력 없음).
 차등 테스트가 다른 전체 테스트와 겹쳐 돌았으면(`suite-overlap.txt` 첫 줄의 첫 칸이 busy 나 unusable 이면) 차등 출력 뒤 · 세지 않은 테스트 앞에 겹침 줄 하나 —
 `- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았다 — 결과가 경합일 수 있다(잠금 주인: <이름> · <잡은 시각>)`,
 잠금을 쓸 수 없었으면 괄호 안이 `잠금을 쓸 수 없었다`.
 `suite-overlap.txt` 가 있는데(링크 포함) 읽을 수 없거나, 비었거나, 첫 칸이 그 둘이 아니면 같은 자리의 줄은
 `- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았는지 확인하지 못했다(<까닭>)` 이고, 까닭은 `겹침 기록이 비어 있다` 나 `겹침 기록을 읽지 못했다` 다>

## e2e

<걷기마다 `### 걷기 <n>` 과 시나리오 · 증거표 · 판정안 · 게이트 선택 — e2e 를 걸었을 때만>

## 뒤집기

<- e2e: <판정안> → <결과> — <사람의 한 줄 사유> 줄들 — 사람이 걷기의 판정안을 뒤집었을 때만>

## 게시

<게시 펜스가 낸 줄 하나 — `posted: <url>` · `skipped: <사유>` · `failed: <사유>` · `게시 안 함 — …` ·
 `게시 결과 불명 — sink 출력 계약 위반(rc N)`. `게시 안 함 — …` 에는
 `게시 안 함 — 커밋 안 된 변경이 있다(판정이 PR 의 커밋과 다르다 — 커밋·푸시 뒤 다시 /quality-gates:quality-pipeline)` 와
 범위 모드의 `게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)` 가 든다>
```

## 생명주기

1. **만든다** — qg 를 시작할 때 `result.md` 가 없거나 앞 실행이 끝났으면(`## 판정` 이 있으면) `scripts/setup-qg.sh` 가 세션 폴더를 새로 만들고
   frontmatter 와 `# qg result` 제목만 쓴다. 앞 실행이 끝나지 않았으면 폴더와 `result.md` 를 그대로 두고, Preflight P2 가 지우기 목록에 든 앞 실행의 파일과, 닫지 못한 codex 창이 없으면 `codex/` 폴더를 지운다.
2. **덧붙인다** — 파이프라인이 마무리(`finish.md`)에서 위 순서로 절을 `>>` 로 덧붙인다. frontmatter 는
   고치지 않는다. `## 범위` 는 세션 폴더에 `range-scope.txt` 가 있을 때(범위 모드)만 쓴다. `## 문서 경로` 는 `review-i1.doc-paths` 가 비어 있지 않을 때만 쓴다(trivia 로 Step 1c 전에 끝난 실행 · 기준선을 풀지 못한 실행에는 없다). `## 생성 파일` 은 `review-i1.gen-files` 가 비어 있지 않을 때만 쓴다(같은 두 실행에는 없다) — `gen_files.py section` 이 실패하면 수 여섯 줄만 옮긴다. `## 낮춘 지적` 은 마지막 합성 출력에 「낮춘 지적」 표가 있을 때만 쓴다. `## codex` 는 이 실행이 codex 를 불렀을 때(`codex/prompt.md` 가 있을 때)만 쓴다. `## e2e` · `## 뒤집기` 는 e2e 단계가 세션 폴더의 `e2e-record.md` · `e2e-flip.md` 에
   쌓아 둔 것을 옮기고, 비었으면 절을 쓰지 않는다. 그 뒤 `finish.md` 의 게시 펜스가 끝에 `## 게시` 를 덧붙인다. `## 게시` 는 하나뿐이다 — 다시 돌리면 펜스가 그 절을 그 실행의 결과로 바꿔 쓴다.
   바꿔 쓸 자리는 처음 덧붙일 때 `publish-at.txt` 에 적은 자리이고(결과 파일 안의 `## 게시` 글자로 찾지 않는다), 그 자리가 결과 파일과 맞지 않으면 덧붙이지도 바꿔 쓰지도 않고 알림 한 줄을 낸다.
   `publish-at.txt` 는 게시 기록이기도 하다 — `## 판정` 이 있는데 이 이름의 일반 파일이 없으면 압축 알림 훅이 게시 기록이 없다고 알린다(훅은 내용을 읽지 않는다).
   「이미 게시함」 은 GitHub 에서 정한다 — 게시 sink 가 이 PR 에 지금 gh 계정이 단 같은 본문의 댓글을 찾으면 `skipped: already-posted` 다. 결과 파일의 `## 게시` 절은 사람이 읽게 남기는 것이고 게시 여부를 정하지 않는다.
3. **지운다** — 같은 세션의 다음 qg 시작은 앞 실행이 끝났으면 세션 폴더를 지우고 새로 만들고(`scripts/setup-qg.sh`), 끝나지 않았으면 폴더를 두고 지우기 목록에 든 파일과, 닫지 못한 codex 창이 없으면 `codex/` 폴더를 지운다(Preflight P2). 그 세션이 qg 를 다시 부르지 않으면, 폴더가 정리 기한(기본 24시간)보다 오래된 뒤 어느 세션이든 qg 가 세션 폴더를 새로 만들 때 지워진다(`scripts/qg-gc.py`). `result.md` 가 세션 폴더의 표지다.

같은 폴더의 다른 파일 — `intent.md`(의도 출처 본문) ·
`differential.yaml`(차등 출력 사본) · `differential-not-counted.md`(커버리지로 세지 않은 테스트) ·
`verdict.out`(판정 스크립트가 앞의 것을 지우고 시작한다 — 판정이 멈추면 새로 쓰지 않는다. 게시는 마지막 줄이 `result.md` 의 판정 줄과 같을 때만 한다) · `topic-scope.txt` · `range-scope.txt`(P2b 가 얼린 범위 — 범위 모드일 때만) · `review-tree.txt`(범위 모드에서 리뷰어가 읽는 끝 커밋 임시 트리의 경로 — 범위 모드일 때만, 실행 끝에 트리와 함께 지운다) · `run-tmp.txt`(Step 3 이 만든 실행 임시 폴더의 경로 — 실행 끝의 「실행 임시 폴더 지우기」, 도중에 멈추면 본문의 「멈출 때의 정리」, 그리고 다음 실행의 P2 가 폴더와 함께 지운다) · `comment-head.md` · `comment.md` · `publish.out` · `publish.err` · `publish-at.txt`(게시 — 마지막 것은 게시 절 자리: 시작 바이트와 길이 바이트를 적은 한 줄) · `e2e-record.md` · `e2e-flip.md` ·
`e2e-evidence.tsv` · `e2e-cmd.txt` · `e2e-gate.txt` · `e2e-before.txt` · `e2e-after.txt` · `e2e-app.pgid` · `e2e-app.log`(e2e) ·
`review-i1.names` · `review-i1.full.diff` · `review-i1.diff` · `review-i1.doc-paths` · `review-i1.self-state` · `review-i1.gen-files` · `review-i1.gen.diff` · `review-i1.batches`(Review Step 1c 의 리뷰 diff) ·
`findings-pre-merge.yaml`(합성기가 재비판 처분을 반영한 뒤 · 같은 지적을 합치기 전에 쓰는 지적 목록. 판정은 이 파일을 읽지 않는다) ·
`suite-overlap.txt`(차등 테스트의 겹침 기록 — 잠금 감싸개가 겹친 테스트 명령마다 탭으로 나눈 한 줄을 덧붙인다: 잡혀 있었으면 busy · 주인 이름 · 잡은 시각, 쓸 수 없었으면 unusable · - · -) ·
`codex/prompt.md` · `codex/run-0a1b2c3d.json` · `codex/raw-0a1b2c3d.md` · `codex/findings.yaml`(codex 리뷰 — 첫 글 · 실행 기록 · 답의 원문 · 옮긴 지적 목록. 가운데 여덟 글자는 실행 id 다) —
도 같은 생명주기를 따른다.
다만 codex 창을 닫지 못하면 나머지를 지울 때도 `codex/` 의 실행 기록과 원문은 남긴다 — 그 창과 복사본을 나중에 치울 때 읽는다.
`codex/prompt.md` 와 `codex/findings.yaml` 은 그때도 P2 가 지운다 — 이번 실행의 것으로 읽히지 않게 한다.

합치기 전 지적 목록 `findings-pre-merge.yaml` 은 합성기 `--pre-merge-out` 이 쓴다 —
합성 단계에 닿지 않은 실행과 합성기가 쓰지 못한 실행(표준 오류에 「합치기 전 목록을 쓰지 못했다」 한 줄)에는 없다. 다만 옛 파일을 지우지도 못하면 남을 수 있고, 그때는 그 줄에 그렇다고 붙는다.
맨 위 키 `findings` 아래 지적마다 `severity` · `file` · `summary` 칸이 있고, `line` · `proposed_fix` 는 없을 수 있다.
막는 지적은 `severity` 가 `CRITICAL` · `IMPORTANT` 인 항목이다.

생성 파일 · 묶음의 세 파일은 Review Step 1c 의 `review-diff.sh` 가 리뷰 diff 와 함께 쓴다 — 기준선을 풀지 못한 실행에는 셋 다 0바이트다.

- `review-i1.gen-files` — 생성 파일 판정과 크기 표시. 위 `## 생성 파일` 과 같은 꼴이되 경로 줄을 줄이지 않는다. Step 1c 의 알림, Step 3 의 칸 사본 펜스(`gen_files.py slot` 의 뺀 파일 머리), `finish.md` 의 기록 펜스(`gen_files.py section`)가 읽는다.
- `review-i1.gen.diff` — 생성 파일로 뺀 경로의 diff 조각만(뺀 것이 없으면 빈 파일). Claude 가 codex 에게 주는 첫 글이 그 절대 경로를 싣는다.
- `review-i1.batches` — 묶음 계획(`review_batches.py plan` 의 출력 — 경로마다 묶음 번호 · 바이트 · 경로). `batches:` 가 2 이상이면 Step 3 의 나눠 돌림과 「칸 사본 — 나눠 돌림」 펜스(`review_batches.py paths`)가 읽는다.

`suite-lock-path.txt`(공유 스위트 잠금 폴더의 절대경로 한 줄 — `--suite-lock` 이 있을 때만)는 쓰는 쪽이 `setup-qg.sh` 하나다 — 시작마다(`--ensure` 로 폴더를 그대로 둘 때도) 지우고 인자가 있으면 다시 쓴다. 그래서 Preflight P2 의 지우기 목록에는 들지 않는다. 읽는 쪽은 잠금 감싸개다.

`review-i1-slot-<리뷰어>-b<B>-t<T>-<칸>.txt`(Review Step 3 · 3.5 가 리뷰어에게 경로로 넘기는 칸 사본 — 원본 끝에 `qg-slot-end: <값>` 줄을 붙였다. 리뷰어는 `security` · `ext-<짧은 이름>` · `recritic`, 칸은 `intent` · `diff` · `findings` · `scope`)도 같은 생명주기를 따른다 — Preflight P2 의 `review-i*` 지우기가 지운다. 리뷰어 응답 사본은 세션 폴더가 아니라 실행 임시 폴더 `RV` 에 있다.

`artifact-critique/`(문서 비평 `/quality-gates:artifact-critique` 의 몫 폴더 — 대상 `T` · 라운드 `R` 마다 비평자 `i` 의 지적 `critic-<i>-t<T>-r<R>.yaml`, 병합된 지적 원본 `merged-t<T>-r<R>.yaml`, 반박자에게 경로로 넘기는 끝 값 사본 `merged-t<T>-r<R>-slot.txt`, 반박자 응답 전체 `adversarial-t<T>-r<R>.txt`, 그 안의 판정 `verdicts-t<T>-r<R>.yaml`, 첫 대상이 앞 비평의 파일을 다 지우고 폴더를 열었다는 빈 표시 `opened`(뒤 대상은 이것이 있을 때만 연다), 비평이 끝났다는 표시 `finished`(끝난 UTC 시각 한 줄))는 문서 비평이 `setup-qg.sh --ensure` 로 얻은 세션 폴더 아래에 산다 — 세션 마커 `result.md` 가 선 폴더라 정리(`qg-gc.py`)가 폴더째 지우고, 같은 세션의 다음 qg 시작은 그 `result.md` 에 `## 판정` 이 있을 때만 폴더째 지운다. Preflight P2 의 지우기 목록에는 들지 않는다. 문서 비평이 codex 에게 준 첫 글 `codex/prompt-t<T>-r<R>.md` 와 옮긴 지적 목록 `codex/findings-t<T>-r<R>.yaml` 은 codex 리뷰와 같은 `codex/` 에 있다.

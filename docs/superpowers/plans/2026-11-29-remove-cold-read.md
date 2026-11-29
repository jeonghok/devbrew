# 냉독 단계 제거 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** spec-distill 의 냉독 두 자리(intent-sync seed 냉독 · reviewing-brief brief 냉독)와 그것에만 기대던 갈래 · 스크립트 · 기록 · 테스트를 지운다.

**Architecture:** 지우기만 한다 — 새 동작은 없다. brief 쪽(Task 1) · seed 쪽(Task 2)을 따로 지우고, 표면 문서 · 판 · 기록 · 잔재 확인(Task 3)으로 닫는다. 이름표를 줄이는 스크립트 두 곳(`check_brief.py` `SKIP_SPOTS` · `brief_review_state.py` `COMPONENTS`/`AXES`)만 테스트를 먼저 고쳐 RED 를 본다.

**Tech Stack:** bash 테스트(`shared/tests/assert.sh`) · python3 unittest · 마크다운 skill.

**Spec:** `docs/superpowers/specs/2026-11-29-remove-cold-read-design.md`

## Global Constraints

- 기준: `origin/main` f9fe5ecc · 브랜치 `feature/remove-cold-read` · spec-distill 10.1.0 → **10.2.0**(머지 때 기준 판이 올라 있으면 그 위의 minor).
- 유예 판 없이 지운다 — CHANGELOG `### Removed` 에 적는다.
- `build_seed_inline_blob.py` 는 지우지 않는다.
- seed audit 절 이름 `## 4. 비평과 냉독` 은 바꾸지 않는다(`seed_review_log.py` `AUDIT_HEADINGS` · 픽스처 · 신뢰 경계 테스트 그대로).
- 과거 기록(`docs/archive/` · `docs/superpowers/` 의 설계 · 계획 · 인터뷰 · audit)은 고치지 않는다.
- 하위 호환 분기를 두지 않는다 — 옛 audit 의 「읽어 보기」 건너뜀 줄은 거절되고, 옛 원장의 `readback` 기록은 렌더의 `.get` 대체로 그대로 보인다.
- 테스트 지우기 · 줄이기는 아래 「테스트 판정 표」 대로만 한다. 이 계획의 승인이 `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 표 승인이다. PR 본문에 그 표를 그대로 싣는다.
- 임시 파일은 `mktemp` 로 만든다(고정 `/tmp/…` 경로 금지 — `docs/testing.md` 「새 테스트가 하지 않는 것」 과 같은 결).
- 셸 테스트는 bash 로 돌린다(`bash <파일>`) — Bash 도구 셸이 zsh 라 `PIPESTATUS` 가 비어 있다.
- 전체 스위트(`tools/suite/run-all.sh`)는 Task 안에서 돌리지 않는다 — 머지 전 대조에서 한 번만 돈다. Task 안에서는 그 Task 가 고친 테스트 파일만 돌린다.
- 줄 번호는 `origin/main` 기준이다. 편집 전에 글자로 찾는다.

## Review Focus

1. **끊긴 흐름** — reviewing-brief 의 `## 게이트` 1단계 끝(「`## 냉독` 을 돌리고 `## Step B 로 돌아간다`」)과 `finishing.md` B-S · B-1 · B-2 를 지운 뒤, 남은 문장이 지운 절이나 셋째 산출물을 가리키지 않는다. Task 1 Step 9 의 grep 과 최종 리뷰가 끝에서 끝으로 따라 읽는다.
2. **개수 문장** — 「산출물 셋」 · 「부품 셋」 · 「자리 여섯」 · 「채널 넷」 · 「agent 13종」 처럼 지운 것을 세던 수가 남는다. 각 Task 의 grep 단계가 수 낱말을 함께 찾는다.
3. **나눈 일의 끝 질문** — `finishing.md` B-S 「나눈 일이라 게이트가 막았을 때」 는 건너뛴 부품 줄을 **모두** 지워야 진입 게이트가 풀린다. 「읽어 보기」 가 빠진 뒤에도 남은 둘(재비판 · codex)로 같은 규칙이 서는지 Task 1 Step 7 이 확인한다.
4. **zero-tool agent 등식** — `test_brief_agents.sh` 의 `EXPECTED_ISOLATED` 가 빈 집합이 되면 `tools: []` agent 가 하나라도 새로 생기면 RED 다. 공허하지 않게 스캔 자체가 돈다는 양의 짝(스캔한 파일 수 ≥ 1)을 Task 1 Step 5 에 둔다.
5. **보안 갈래 문구 고침** — `test_state_dir_writes.sh` · `shared/tests/test_writer_trust_notice.sh` 의 README P21 리터럴(경로와 링크의 울타리 공시)을 고친 뒤, 그 줄을 지운 README 사본에서 두 테스트가 RED 인지 Task 3 Step 3 이 본다.

## 테스트 판정 표

판정은 `docs/testing.md` 「값 대비 비용」 의 줄이다. 「지우기(동작 사라짐)」 는 PR #347 과 같은 뜻 — 지킬 동작이 없어져 지킨다는 문장을 못 댄다. 「줄임」 은 냉독 몫의 원소 · 단언만 빼고 나머지는 그대로 둔다. 「고침」 은 동작이 바뀌어 기대값을 새 문면에 맞춘다(기록 대상 아님).

| 테스트(파일 · 자리) | 판정 | 지키던 것 | 겹침 상대 열어 봄 | 보안 섞임 |
|---|---|---|---|---|
| `test_seed_agents.sh` 전체 | 지우기(동작 사라짐) | `seed-readback` 의 `tools: []` · denylist 미사용 · model 키 없음 · dispatch 펜스의 (태그, 변수) 쌍 결속 | 해당 없음 | 예 — 파일 전체(agent `tools:` · 입력 격리). 대상 agent 가 사라진다 |
| `test_brief_inline_blob.sh` 전체 | 지우기(동작 사라짐) | `build_brief_inline_blob.py` 가 audit 경로 · name · created_at 을 지우고 rc 2 · 3 을 낸다 | 해당 없음 | 예 — 파일 전체(냉독 입력 가공). 스크립트가 사라진다 |
| `test_brief_agents.sh` `ALL` 배열의 `brief-readback` 원소(27) | 줄임 | brief-readback 의 model 키 없음 · E10 상한 표현 없음 · 그 루프의 나머지 frontmatter 단언 | 해당 없음 | 예 — 27–100 루프(agent frontmatter). 남는 세 원소는 그대로 |
| `test_brief_agents.sh` `EXPECTED_ISOLATED`(124–125) | 고침 — 빈 집합 | zero-tool agent 집합이 정확히 {brief-readback, seed-readback} | 해당 없음 | 예 — 등식 블록. 빈 집합 + 스캔 양의 짝으로 이빨 유지 |
| `test_brief_agents.sh` IB 대상의 brief-readback(206–237) | 줄임 — 대상 · 하한 4 → 3 | brief-readback 본문의 주입 경계 문구 | 해당 없음 | 예 — IB 블록. 엔진 사본 셋은 그대로 |
| `test_brief_agents.sh` NOT 불릿 3개(252–259) · AC3 · AC25 · interview 경로(261–275) | 지우기(동작 사라짐) | brief-readback 의 역할 경계 불릿과 무스키마 · gap 어휘 부재 | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` 배선 루프의 `brief-readback`(242) | 줄임 | brief-readback dispatch 가 정확히 하나 | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` §9 냉독(278–299) | 지우기(동작 사라짐) | 냉독 dispatch 의 무스키마 · payload-only · rc catch-all · G1–G6 행 · 성공 조건 | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` §13 Step B(358–359) | 고침 | Step B 산출물 셋 → 둘(엔진 게이트 결과 · degrade) | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` 머리 루프의 `'냉독'`(385) | 줄임 | `## 냉독` 블록이 `## 입력` 머리로 시작한다 | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` §18 관리자 메모 · gap 범위 교차 일치(455–485) | 지우기(동작 사라짐) | 「일곱 번째」 메모 부재 · SKILL · 템플릿 · README 의 G1–G<N> 범위 일치 | 해당 없음 | 아니오 |
| `test_reviewing_brief_skill.sh` F4 건너뜀 리터럴(487 · 490 · 498) | 고침(487 · 490 — 부품 둘) · 지우기(498 — 동작 사라짐) | 건너뜀 절의 부품 셋 문장 · 대기 줄 꼴 · 「읽어 보기」 항목 | 해당 없음 | 아니오 |
| `test_distortion_devices.sh` AC9 · N10(142–143) | 지우기(동작 사라짐) | 냉독 분류에 「그 밖」(G7)이 있고 닫힌 여섯이 아니다 | 해당 없음 | 아니오 |
| `test_framing_review_contract.sh` 70 · 74 | 지우기(동작 사라짐) | seed-readback dispatch 실재(양의 짝) · 냉독을 audit ## 4 에 옮기는 실행 줄 | 70 이 양의 짝이던 부재 단언을 열어 볼 것 — 남으면 다른 양의 짝으로 묶는다 | 아니오 |
| `test_stage_prose_trim.sh` 165 | 지우기(동작 사라짐) | 「seed 냉독에는 경로를 넘기지 않는다」 문장 | 해당 없음 | 아니오 |
| `test_stage_prose_trim.sh` 142 · `test_end_gates.sh` 223 · 225 · `test_saturation_reference.sh` 172 · 176 · `test_superpowers_presence.sh` 73 | 고침 | 같은 문장의 새 문면(「읽어 보기」 를 뺀 것) | 해당 없음 | 아니오 |
| `test_brief_review_meta.sh` T15 키워드(46) · C5 `DET_CHECKS` · `DESIGN_GAP`(145–152) | 줄임 | README 에 brief-readback 이 적혀 있다 · 결정론 체크 열거에 build_brief_inline_blob | 해당 없음 | 아니오 |
| `test_brief_review_entry.sh` B-2 토큰(220) | 줄임 — `'readback' 'gap'` 뺌 | B-2 절에 readback · gap 낱말 | 해당 없음 | 아니오 |
| `test_brief_review_short.sh` 19–27 | 고침 — 픽스처의 `readback` 기록을 `critic` 으로 | 짧은 경고 줄의 이름 · ×k · 둘째 채널 줄 수 | 해당 없음 | 아니오 |
| `test_check_brief.sh` 자리 루프(3012) · sk_multi(3049–3051) · 나눈 일 꼴(3207) | 고침 | 건너뜀 자리 집합 · 여러 줄 순서 · 나눈 일 거절 | 해당 없음 | 아니오 |
| `test_state_dir_writes.sh` 781 · `shared/tests/test_writer_trust_notice.sh` 96 | 고침 — `readback.txt` 뺌 | README P21 한계 공시 문장 | 해당 없음 | 예 — 경로와 링크의 울타리 공시. 고친 뒤 변이로 RED 확인(Task 3) |
| `test_brief_no_length_cap.sh` 12 · `test_brief_no_statement_cap.sh` 7 | 고침 — 주석만 | (주석) 과잉결정을 brief-readback 이 잰다는 근거 | 해당 없음 | 아니오 |

`docs/removed-tests.md` 에 남길 것: 「지우기(동작 사라짐)」 행 전부와 「줄임」 행 가운데 단언이 다른 곳으로 옮겨지지 않고 사라지는 것(brief_agents 의 `ALL` 원소 · IB 원소, reviewing_brief_skill 의 배선 원소 · 머리 원소, brief_review_meta 두 줄, brief_review_entry 토큰). 지금 지키는 것은 모두 「없음 — 받아들임(냉독 단계 제거)」.

---

### Task 1: brief 쪽 냉독 제거

**Files:**
- Delete: `plugins/spec-distill/agents/brief-readback.md` · `plugins/spec-distill/scripts/build_brief_inline_blob.py` · `plugins/spec-distill/tests/test_brief_inline_blob.sh`
- Modify: `plugins/spec-distill/scripts/check_brief.py:21,1544,1708` 부근 · `plugins/spec-distill/scripts/brief_review_state.py:32-34,176`
- Modify: `plugins/spec-distill/skills/reviewing-brief/SKILL.md` (frontmatter description · `## 사람에게 쓰는 글` 아래 부품 목록(33) · `## 건너뜀 — 모델 판단` · `## 게이트` 의 냉독 전환 문장(696) · `## 냉독 — 엔진 밖, advisory` 절 전체 · `## Step B 로 돌아간다` · `## degrade 채널` 의 냉독 실패)
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md:240,433-437,447,487` · `plugins/spec-distill/skills/context-build/references/saturation.md:143,160` · `plugins/spec-distill/templates/interview-audit-template.md:54,120`
- Test: `plugins/spec-distill/tests/test_check_brief.sh` · `plugins/spec-distill/tests/test_brief_review_state.py` · 판정 표의 brief 쪽 파일들

**Interfaces:**
- Produces: `check_brief.SKIP_SPOTS == ("범위 조사", "맹점 조사", "포화 판정", "재비판", "codex")` · `brief_review_state.COMPONENTS` · `AXES` 에 `"readback"` 없음. Task 3 의 README · CHANGELOG 가 이 이름들을 인용한다.

- [ ] **Step 1: 건너뜀 자리 테스트를 새 동작으로 고친다** — `test_check_brief.sh`
  - 3012 루프에서 `"읽어 보기"` 를 뺀다(「자리 여섯」 주석은 「다섯」).
  - (2) 문법 루프(3034)의 `bad` 목록에 `"읽어 보기"` 를 더한다 — 기대: `skip_fail … 0 "건너뜀 줄의 자리 «읽어 보기» 를 모른다"`.
  - sk_multi(3049–3051)의 셋째 줄을 `읽어 보기` 대신 `포화 판정` 으로 바꾸고 기대 advisory 도 같이 바꾼다. 라벨 「리뷰 부품 셋」 은 「건너뜀 줄 셋」 으로.
  - 3207 의 `읽어 보기: 작은 일` 을 `codex: 작은 일` 로.

- [ ] **Step 2: 원장 이름표 테스트를 쓴다** — `test_brief_review_state.py` `TestLedgerKeyOverride` 에

```python
    def test_readback_component_and_axis_are_rejected(self):
        """냉독 단계를 지웠다 — 그 이름표가 원장에 새로 들어오지 않는다."""
        rc, _, _ = self.append("brief_review_degradations")          # 양의 짝: 기본값(critic · suppression)은 받는다
        self.assertEqual(rc, 0)
        rc, out, _ = self.append("brief_review_degradations", component="readback")
        self.assertEqual(rc, 1)
        self.assertIn("component가 닫힌 열거 밖", out)
        rc, out, _ = self.append("brief_review_degradations", axis="readback")
        self.assertEqual(rc, 1)
        self.assertIn("affected_axis가 닫힌 열거 밖", out)
```

- [ ] **Step 3: 둘이 RED 인지 본다**
  Run: `bash plugins/spec-distill/tests/test_check_brief.sh 2>&1 | grep -E '읽어 보기|✗' | head` · `python3 plugins/spec-distill/tests/test_brief_review_state.py -k readback`
  Expected: 「모르는 자리 「읽어 보기」」 단언이 ✗ · unittest FAIL(rc 0 이 나와 1 과 다름).

- [ ] **Step 4: 스크립트 두 곳을 고친다**
  - `check_brief.py`: `SKIP_SPOTS` 에서 `"읽어 보기"` 제거 · 실패 문구의 「여섯이다」 를 자리 수에서 도출하거나 「다섯이다」 로 · 1708 부근 docstring 「리뷰 부품 셋(재비판 · codex · 읽어 보기)」 → 「리뷰 부품 둘(재비판 · codex)」 · 21 의 「brief-readback(냉독)을」 언급 제거.
  - `brief_review_state.py`: `COMPONENTS` · `AXES` · `SHORT_COMPONENT` 에서 `"readback"` 제거.

- [ ] **Step 5: 두 테스트가 GREEN 인지 본다**
  Run: Step 3 의 두 명령 (check_brief 는 `bash plugins/spec-distill/tests/test_check_brief.sh | tail -3`)
  Expected: 실패 0 · unittest OK.

- [ ] **Step 6: brief-readback · 스크립트 · 그 테스트 파일을 지우고 skill 을 고친다**
  - `git rm` 세 파일(Files 의 Delete).
  - `reviewing-brief/SKILL.md`: `## 냉독 — 엔진 밖, advisory` 절 통째(설명 · bash 펜스 · javascript dispatch · G1–G7 표 · advisory 문단). `## 게이트` 의 「`## 냉독` 을 돌리고 `## Step B 로 돌아간다`」 → 「`## Step B 로 돌아간다`」. `## 건너뜀` 은 「부품 둘 — 재비판 · codex —」 로, 「읽어 보기」 불릿 삭제, 대기 줄 꼴 `<재비판 | codex>`. `## Step B 로 돌아간다` 는 「둘을 싣는다」 · 항목 2(냉독) 삭제 · degrade 를 2 로 · 「다음 단계 질문의 두 줄」 문단의 「냉독이 끝난 뒤(…건너뛰었으면 그 자리에서)」 → 「게이트가 닫힌 뒤」, 끝 문장 「호출자의 `#### B-S` 가 … `## 냉독` 만 돌릴 때도 같다 — 앞서 받은 두 줄을 쓴다.」 삭제, 「같은 셋을 audit」 → 「같은 둘을」. `## degrade 채널` 의 「냉독 실패」 낱말 삭제. 33 의 부품 목록에서 「냉독」. description 의 「, then a cold readback,」.
  - `finishing.md`: 240 「산출물 셋(엔진 게이트 결과 / 냉독 요약 + gap / degrade 채널)」 → 「산출물 둘(엔진 게이트 결과 / degrade 채널)」. B-S 의 「읽어 보기」 불릿(433–434) 삭제. 「나눈 일이라 게이트가 막았을 때」(435–437)는 「리뷰 부품의 줄(재비판 · codex)을 전부 지우고 audit §2 를 다시 지은 뒤 리뷰 한 라운드를 돈다. … 리뷰 라운드를 돈 뒤 Step B 를 B-0 부터 다시 돈다」 로(읽어 보기 언급 둘 삭제). 447 의 게이트 앞 글 목록에서 「읽어 보기 · 」. 487 의 readback 항목 삭제(번호 다시 매김).
  - `saturation.md` 143 「리뷰 쪽 셋(재비판 · codex · 읽어 보기)」 → 「리뷰 쪽 둘(재비판 · codex)」, 160 의 자리 목록에서 ` | 읽어 보기`.
  - `interview-audit-template.md` 54 의 「 · `읽어 보기`」 · 120 의 「- 냉독: gap …」 줄 삭제.

- [ ] **Step 7: 나눈 일 규칙을 확인한다(Review Focus 3)** — `finishing.md` B-S 를 처음부터 읽어, 남은 부품 둘의 줄을 모두 지워야 진입 게이트가 풀린다는 문장이 서 있는지 본다. `check_brief.py` 의 나눈 일 거절은 `SKIP_SPOTS` 의 어느 자리든 막는지(`grep -n '분해됨\|SPLIT' plugins/spec-distill/scripts/check_brief.py`) 본다.

- [ ] **Step 8: 판정 표의 brief 쪽 테스트를 고친다** — 표의 행대로: `test_brief_agents.sh`(Review Focus 4 — `EXPECTED_ISOLATED=""` 로 두고 `scan_zero_tool_agents` 가 본 `*.md` 수 ≥ 1 단언을 양의 짝으로 더한다. 위 주석 블록의 「격리 에이전트는 둘이다」 도 고친다) · `test_reviewing_brief_skill.sh` · `test_distortion_devices.sh` · `test_brief_review_meta.sh` · `test_brief_review_entry.sh` · `test_brief_review_short.sh` · `test_end_gates.sh` · `test_saturation_reference.sh` · `test_stage_prose_trim.sh` 142 · `test_superpowers_presence.sh` · `test_brief_no_length_cap.sh` · `test_brief_no_statement_cap.sh`. 고침 행의 기대 문장은 Step 6 에서 쓴 새 문면을 글자 그대로 복사한다.

- [ ] **Step 9: 고친 파일만 돌리고 잔재를 찾는다**
  Run: `O="$(mktemp -d)"; for t in test_check_brief test_brief_agents test_reviewing_brief_skill test_distortion_devices test_brief_review_meta test_brief_review_entry test_brief_review_short test_end_gates test_saturation_reference test_stage_prose_trim test_superpowers_presence test_brief_no_length_cap test_brief_no_statement_cap; do bash plugins/spec-distill/tests/$t.sh >"$O/$t.out" 2>&1 || echo "RC≠0 $t"; grep -l '✗\|FAIL:' "$O/$t.out"; done; python3 plugins/spec-distill/tests/test_brief_review_state.py`
  Expected: 출력 없음(RC≠0 줄도 파일명도 없음) · unittest OK.
  Run: `git grep -n -e '냉독' -e 'readback' -e '읽어 보기' -e 'inline_blob' -e '산출물 셋' -e '부품 셋' -- plugins/spec-distill/skills/reviewing-brief plugins/spec-distill/skills/context-build plugins/spec-distill/scripts/check_brief.py plugins/spec-distill/scripts/brief_review_state.py plugins/spec-distill/templates/interview-audit-template.md`
  Expected: 0줄(`build_seed_inline_blob` 은 이 범위에 없다).

- [ ] **Step 10: Commit**

```bash
git add -A plugins/spec-distill
git commit -m "refactor(spec-distill): brief 냉독 단계를 지운다"   # 본문 끝에 Co-Authored-By 줄
```

### Task 2: seed 쪽 냉독 제거

**Files:**
- Delete: `plugins/spec-distill/agents/seed-readback.md` · `plugins/spec-distill/tests/test_seed_agents.sh`
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md:105-111,447,1063-1101,1126,1148-` · `plugins/spec-distill/templates/interview-seed-audit-template.md:67-69`
- Test: `plugins/spec-distill/tests/test_framing_review_contract.sh` · `plugins/spec-distill/tests/test_stage_prose_trim.sh`

**Interfaces:**
- Consumes: 없음(Task 1 과 겹치는 파일이 없다).
- Produces: intent-sync 의 마지막 라운드 게이트 → proceed 게이트 직행. Task 3 README 가 「seed 냉독 없음」 을 인용한다.

- [ ] **Step 1: 지운다** — `git rm` 두 파일. intent-sync SKILL.md:
  - 105–111: 「문단이 없으면 냉독(seed-readback)이 **그 문단의 부재**를 사람에게 보입니다.」 문장 삭제. 이어지는 마커 오용 문장은 「**마커 오용**(…)을 잡는 것은 두 겹입니다 — 기계는 …, 리뷰 엔진의 탐지 리뷰어는 …」 로 다시 쓴다(「냉독의 몫이 아닙니다: `seed-readback` 은 … 못 박혀 있습니다.」 부분 삭제).
  - 447: 「게이트 · 냉독 — 뿐입니다」 → 「게이트 — 뿐입니다」.
  - `### 냉독` 절(1063–1101) 통째.
  - degrade 표의 `seed_text_rc` 행(1126) 삭제.
  - 1148 부근 「**냉독 축도 죽을 수 있고, 죽으면 여기 보입니다.**」 로 시작하는 단락 통째 — 끝을 읽고 지운다.
  - `## degrade 채널` 의 「채널 넷」 등 수가 냉독을 셌는지 확인하고 셌으면 고친다.
- `interview-seed-audit-template.md` 67–69: 「마지막에 냉독 산문을」 과 「냉독은 `seed_review_log.py append-verbatim` 이 인용 블록으로 붙인다.」 를 뺀다. 절 제목 `## 4. 비평과 냉독` 은 그대로.

- [ ] **Step 2: 판정 표의 seed 쪽 테스트를 고친다** — `test_framing_review_contract.sh` 70 · 74 삭제. 70 이 양의 짝이던 단언을 그 주변(60–80)에서 찾아, 남는 단언에 다른 양의 짝(같은 펜스의 doc-critic dispatch 실재 등)이 없으면 그것을 더한다. `test_stage_prose_trim.sh` 165 삭제.

- [ ] **Step 3: 고친 파일과 seed 쪽 이웃을 돌린다**
  Run: `O="$(mktemp -d)"; for t in test_framing_review_contract test_stage_prose_trim test_seed_trust_boundary test_seed_review_log test_seed_gate_wiring test_framing_raw_source test_seed_cut_table; do bash plugins/spec-distill/tests/$t.sh >"$O/$t.out" 2>&1 || echo "RC≠0 $t"; grep -l '✗\|FAIL:' "$O/$t.out"; done; python3 plugins/spec-distill/tests/test_r2_bypass_residue.py && python3 plugins/spec-distill/tests/test_seed_grammar_crosscheck.py`
  Expected: 출력 없음 · unittest OK.
  Run: `git grep -n -e 'seed-readback' -e 'SEED_TEXT' -e 'seed_text_rc' -e 'readback' -- plugins/spec-distill/skills/intent-sync plugins/spec-distill/templates/interview-seed-audit-template.md`
  Expected: 0줄. `git grep -n '냉독' -- plugins/spec-distill/skills/intent-sync plugins/spec-distill/templates/interview-seed-audit-template.md` 는 `## 4. 비평과 냉독` 을 담은 줄만.

- [ ] **Step 4: Commit**

```bash
git add -A plugins/spec-distill
git commit -m "refactor(spec-distill): seed 냉독 단계를 지운다"
```

### Task 3: 표면 문서 · 판 · 기록 · 잔재 확인

**Files:**
- Modify: `plugins/spec-distill/README.md:42,56-57,92-93,97,150,361,421` · `docs/plugin-authoring.md:26` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/.claude-plugin/plugin.json` · `docs/removed-tests.md`
- Test: `plugins/spec-distill/tests/test_state_dir_writes.sh:781` · `shared/tests/test_writer_trust_notice.sh:96` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`

**Interfaces:**
- Consumes: Task 1 · 2 가 지운 이름들(두 agent · `build_brief_inline_blob.py` · 「읽어 보기」 · `readback` 이름표).

- [ ] **Step 1: README · plugin-authoring 을 고친다** — 흐름 그림의 냉독 줄 둘(42 · 56)과 「산출물 셋」(57 → 「산출물 둘 (엔진 게이트 결과 / degrade 채널)」). Law 2 의 「냉독 `brief-readback` 은 `tools: []` 로 payload 전문만 받으며, 네 페르소나」 → 냉독 부분을 빼고 「세 페르소나」. Law 3 의 「와 냉독 gap 클래스 G1–G7 가」 삭제(문장이 서게). 97 의 「· 냉독 실패 등」 삭제. AP9 「13종(…brief-readback·seed-readback…)」 → 「11종」 과 이름 둘 삭제. 361 「재비판 · codex · 읽어 보기를」 → 「재비판 · codex 를」. 421 P21 의 「 · `readback.txt`」 삭제. `docs/plugin-authoring.md` 26 의 「이나 측정(readback 류)」 삭제(문장이 「게이트 판정(verdict·findings)에 들어가면」 으로 선다).

- [ ] **Step 2: P21 리터럴 두 테스트를 고친다** — `test_state_dir_writes.sh` 781 과 `shared/tests/test_writer_trust_notice.sh` 96 의 기대 글에서 「 · `readback.txt`」 를 뺀다(README 의 새 줄과 글자 그대로).

- [ ] **Step 3: 보안 갈래 변이로 이빨을 본다(Review Focus 5)** — 커밋 전 상태에서:
  Run: `B="$(mktemp)"; cp plugins/spec-distill/README.md "$B" && sed -i '' '/한계 — 상태 폴더 쓰기의 링크 (P21)/d' plugins/spec-distill/README.md && { bash plugins/spec-distill/tests/test_state_dir_writes.sh 2>&1 | grep -c '✗'; bash shared/tests/test_writer_trust_notice.sh 2>&1 | grep -c '✗'; }; cp "$B" plugins/spec-distill/README.md && git diff --stat plugins/spec-distill/README.md`
  Expected: 두 수 모두 ≥ 1(RED). 복원 뒤 두 테스트를 다시 돌려 ✗ 0(양성 대조). 끝에 README diff 가 Step 1 의 편집뿐인지 본다.

- [ ] **Step 4: 판 · CHANGELOG · 기록**
  - `plugin.json` `"version": "10.2.0"`.
  - CHANGELOG 맨 위 `## [10.2.0] — <머지 날>` · 「호출 이름은 그대로다.」 · `### Removed` — 냉독 두 단계(seed · brief)와 agent `seed-readback` · `brief-readback`, `scripts/build_brief_inline_blob.py`, G1–G7 대조, 건너뜀 자리 「읽어 보기」 와 B-S 의 되돌리기 갈래, 경고 원장 이름표 `readback` — 「사용자가 정한 제거라 deprecation 창 없이 지운다. 옛 audit 의 「읽어 보기」 건너뜀 줄은 구조 검사가 모르는 자리로 거절한다 — 그 줄을 지우면 된다.」 · `### Changed` — Step B 로 넘기는 산출물이 둘(게이트 결과 · degrade).
  - `docs/removed-tests.md` `## 항목` 끝에 판정 표 아래 문단이 정한 행마다 한 줄(파일 머리의 꼴 그대로 · `PR #<번호>` 는 PR 을 연 뒤 채운다).

- [ ] **Step 5: 잔재 · guards 를 확인한다**
  Run(양성 대조 먼저): `git grep -c -i -e 냉독 -e readback -e '읽어 보기' -e build_brief_inline_blob origin/main -- plugins shared CLAUDE.md docs/plugin-authoring.md ':!*CHANGELOG.md' | tail -3` — Expected: 수가 나온다.
  Run: `git grep -n -i -e 냉독 -e readback -e '읽어 보기' -e build_brief_inline_blob -- plugins shared CLAUDE.md docs/plugin-authoring.md ':!*CHANGELOG.md' | grep -v '비평과 냉독'`
  Expected: 0줄. 남는 줄이 이 단계를 뜻하지 않는 낱말(예: 픽스처 제목 「냉독」 데이터 · `test_r2_bypass_residue.py` 의 `TITLE`)이면 줄마다 이유를 PR 본문에 적는다.
  Run: `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh 2>&1 | tail -3`
  Expected: 실패 0(지운 `seed-*.md` · `test_seed_agents.sh` 로 빈 guards 선언이 남지 않았다).
  Run: `bash plugins/spec-distill/tests/test_state_dir_writes.sh | tail -2; bash shared/tests/test_writer_trust_notice.sh | tail -2; bash shared/tests/test_dispatch_disposition.sh | tail -2`
  Expected: 실패 0.

- [ ] **Step 6: Commit**

```bash
git add -A plugins/spec-distill docs/plugin-authoring.md docs/removed-tests.md shared/tests/test_writer_trust_notice.sh
git commit -m "docs(spec-distill): 냉독 제거를 README · CHANGELOG 에 공시하고 10.2.0 으로 올린다"
```

---

머지 전: 전체 스위트 대조 한 번(`tools/suite/run-all.sh`) · qg(`/quality-gates:quality-pipeline`) · PR 본문에 판정 표와 Task 3 Step 5 의 남은 줄 이유.

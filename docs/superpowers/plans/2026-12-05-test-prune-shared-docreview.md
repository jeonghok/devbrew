# 있는 테스트 정리 PR 6b — shared 문서 리뷰 테스트 묶음 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 6b 판정 표(`shared/tests/` 문서 리뷰 묶음 30행)대로 겹친 확인 다섯 자리를 지우고(둘째 줄), 문장 · 렌더를 통째로 무는 확인을 뜻을 싣는 짧은 낱말로 줄이고(넷째 줄), `test_docreview_profiles.sh` · `test_docreview_ask.sh` 의 준비를 한 번 짓도록 구조를 고치고(셋째 줄), `test_docreview_codex.sh` 가 작업 트리에 쓰지 않게 한다(§4 대상 5). 사라지는 확인 다섯은 `docs/removed-tests.md` 에 한 줄씩 남긴다.

**Architecture:** 고치는 파일은 `shared/tests/` 의 여섯과 `shared/tests/fixtures/docreview/cases_ask.sh` 뿐이다. 판정이 「다섯째(둠)」 인 행(갈림 ⑥ · ⑦ · B4 · B5 · B6 포함)과 표에 없는 테스트는 고치지 않는다. 줄 번호는 이 계획을 쓴 HEAD `f86573867`(origin/main `24e1b9b4` + 표 승인 줄 — 대상 파일은 main 과 같다) 기준이고, 과제 1 이 main 을 합친 HEAD 에서 글 조각으로 다시 찾는다. 줄인 확인은 「물기 대조」(대상 글에서 그 낱말이 든 문장을 지운 사본에서 그 라벨이 ✗)와 「절반 변이」(문장의 조건 쪽 · 규칙 쪽 절반을 하나씩 지운 사본)로 본다. 구조를 고친 두 파일은 고치기 전 · 뒤의 라벨 목록이 같은지 견주고, 보안처럼 다루는 세 자리(profiles `chk` · ask 의 링크 케이스 준비 · codex 의 가짜 codex 자리)는 변이 넷과 양성 대조를 건다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · python3 3.9 · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §2 · §3(고치는 길 ① · ③ 과 그 조건) · §4 대상 1 · 2 · 5 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr6b-final.md` — 머리의 「사용자 답」 · 「갈림의 끝」 · 「지운 것 기록에 줄이 드는 행」 절이 정해진 쪽이고, 그 아래는 다시 읽은 담당자 B 의 3절(3-1 · 3-2 · 3-3)과 가로지르는 절이다. 「A 와 같다」 고 한 칸의 글은 같은 폴더 `table-pr6-a.md` 3절에 있다. 승인 줄은 설계문서 `## 지휘 기록` 끝의 「표 승인 · 2026-12-05 · PR 6b」(커밋 `f86573867`). 앞 PR 계획은 `docs/superpowers/plans/2026-11-29-test-prune-spec-distill.md`(4a — `mut.py` · `time.sh` 꼴)와 PR 4b-2 계획(`origin/feature/test-prune-spec-distill-c` 의 `docs/superpowers/plans/2026-12-02-test-prune-spec-distill-c.md` — 물기 대조 · `keep.py`).

**사용자 답이 정한 것(바꾸지 않는다).** 표 승인 「승인 — 권하는 쪽 그대로 (권장)」 · 갈림 ⑥ `test_docreview_gate_plain.sh` 게이트 열 행 :58–89 「둔다」(B3 해당 없음) · 갈림 ⑦ `test_docreview_ask.sh` 고정 설명 · 선택지 문장 「둔다」 · B4 · B5 · B6 리뷰 절차 · 리뷰어 규칙 문장 대조 셋 「셋 다 둔다」(그래서 `plugins/spec-distill/tests/test_overdesign_rubric.sh:158` 주석도 고치지 않는다) · 지운 것 기록 줄 다섯의 문안(표 머리) · `:156` 의 잃은 꼬리를 기록 줄에 적는다 · 판을 올리지 않는다 · 평가 「쓰는 조건」 넷에 드는 줄인 확인 「없음」. 사용자 2026-11-28 「그래」: 전체 스위트는 이 계획에 없다 — 지휘자의 머지 전 대조가 돈다.

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 11 Step 9(PR 본문 재료 — 승인 표 그대로 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행 ⑥ · ⑦ · B3–B6 둘 다) · 과제 1 Step 6(고치는 커밋이 승인 줄 `f86573867` 뒤에 있다) |
| AC6 | 과제 1 Step 5(고칠 자리가 표의 행뿐 · 「둠」 행 목록) · 과제 11 Step 4(바뀐 파일 대조) |
| AC7 | 과제 6 Step 6(profiles `chk` 변이 넷) · 과제 7 Step 7(ask 링크 케이스 준비 — 변이 넷) · 과제 9 Step 4(codex 가짜 codex 자리 — 변이 넷) · 과제마다 「남길 글자」 바이트 대조(줄이거나 지우는 확인 가운데 보안 갈래가 없음을 본다) |
| AC8 | 「지운 것 기록 줄」 E1–E5 — 과제 3 · 4 · 6 의 기록 걸음 · 과제 11 Step 10(PR 번호) |
| AC9 | 「해당 없음」 — 이 PR 은 테스트 파일을 지우지 않는다. 과제 11 Step 4 가 `--diff-filter=D` 0 을 보인다 |
| AC10 | 과제 11 Step 3(§5 점검 · 테스트 다섯) · 과제마다 「돈다」 걸음의 받는 쪽 락 |
| AC11 | 과제 10 |
| AC12 · AC14 | 과제 11 Step 4(금지 파일 · 판 올림 없음) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 표 머리(표 A 가 든 하나는 B4 「둔다」 로 줄이지 않는다). 과제 11 Step 9 에 적는다 |
| AC16 | 과제 9 Step 3 · 5(codex 가 작업 트리에 쓰지 않는다 — 실패를 먼저 본다) |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. 지휘자가 읽고 사용자에게 물을지 정한다. ✎ 는 보이는 결과(파일 · 기록 · 라벨 수 · 남는 확인)를 바꾸는 것이다.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ | 줄이기 규칙(모든 줄임 과제) | 규칙 문장 핀은 문장을 「조건 쪽 절반」 · 「규칙 쪽 절반」 으로 나누고 절반마다 열쇠 낱말을 둔다(표가 준 낱말이 한 절반을 덮고, 계획이 다른 절반의 열쇠를 정한다 — 과제마다 적었다). 새 리터럴 = 옛 리터럴 안에서 두 열쇠를 함께 담는 가장 짧은, 낱말 경계(빈칸 · 문장부호)에서 끊은 연속 조각. 그 조각이 옛 리터럴에서 낱말 하나 이하만 덜면 줄이지 않고 옛 글자 그대로 두고 `# Ruling:` 주석을 단다 | 지휘자 「이 PR 에서 알아야 할 것」 6 — 4b-2 의 교훈(표의 낱말이 조건 절반을 떨어뜨림). 열쇠를 정하지 않으면 「줄은」 같은 흔한 낱말로 절반 변이를 통과시킬 수 있다 | 표의 낱말 그대로 |
| K2 ✎ | 줄임 두 갈래 | 렌더 needle(gate_plain :101 · :107 · :111 · :134 · :138)은 「행 존재 증인」 으로 따로 다룬다 — 새 needle 은 엔진 원본에서 그 행의 문구 하나에만 있는 조각이어야 하고, 물기 대조는 그 문구에서 needle 낱말을 지운 엔진 사본이다. 절반 변이(needle 밖 나머지만 지운 엔진 사본)는 통과가 기대값이며 「증인 — 행 존재만 문다(표 「지키던 것」)」 로 기록만 한다 | 표가 이 needle 들을 누출 확인의 양성 짝(행이 렌더에 나왔다)으로 판정했다. 렌더 문구의 나머지는 누출 확인이 본체다 | 증인에도 규칙 문장 규칙 |
| K3 ✎ | 표의 낱말을 넓히거나 줄이지 않을 자리(계획 시점 예상 — 과제가 확정한다) | 넓힘: gp107 「확인하지 못했다」 → 「이번 라운드는 확인하지 못했다」(엔진의 두 문구 :2227 · :2579 에 있어 행을 가르지 못한다) · gp158 → 「고를 수 없다」 줄이 붙은 결정은 그 선택지를 질문에 넣지 않는다」 · rgs126 → 「달라지는 결정은 다음 호출로 미룬다」. 줄이지 않음 + `# Ruling:`(예상): rgs121 NEWRULE(두 열쇠를 담는 조각이 「 쓴다」 만 덜어진다) · adv81(첫 문장은 두 열쇠가 문장 양 끝이고, 둘째 문장은 「리뷰가 」 만 덜어진다) | K1 · K2 를 표의 낱말에 대 본 결과 | 표의 낱말 그대로 |
| K4 ✎ | gp101 needle 둘 | 표대로 needle 을 둘(「고친다(채택)는 고를 수 없다」 · 「(edit_scope_refused」)로 둔다 — `check_render` 가 needle 마다 단언 하나를 내므로 그 행의 라벨이 하나 는다(3 → 4) | 표의 「고침」 칸이 둘을 들었다. 두 조각은 렌더에서 이어지지 않는다 | needle 하나 |
| K5 ✎ | profiles `chk()` 보안 | 표의 「일부(:39 brief immutable)」 를 「애매 → 보안처럼」 으로 읽고 변이 넷 + 양성 대조를 건다(과제 6) | 설계 §6 · `docs/testing.md` 「보안 갈래」 「애매하면 둔다」 의 같은 잣대. :39 는 사용자 원문 울타리 값이다 | 보안 아님 |
| K6 ✎ | profiles 캐시 꼴 | 프로필 넷의 `profile-check` 출력을 `$TMPD/pc-<파일 이름>.json` 에 한 번씩 받고, `chk` 는 그 파일을 `json.load` 해 `d` 로 eval 한다(python 한 번). 받기 실패에 새 `ok`/`no` 를 더하지 않는다 — 빈 · 깨진 JSON 이면 `chk` 가 빈 출력을 내 그 단언이 붉어진다 | 새 단언을 더하면 지운 :19–28 을 다른 꼴로 되살린다. 변이 m1–m4 의 양성 대조는 DD 를 읽는 `chk` 가 진다(표). `test_docreview_agents.sh:19` 주석의 「`json.load` 의 결과 `d`」 가 그대로 맞는다 | 받기마다 ok/no |
| K7 ✎ | profiles :215 주석 | 「양성 대조: 위에서 같은 파일이 통과했다」 를 「양성 대조: 위의 `chk` 가 같은 파일(DD)의 profile-check 결과를 읽어 통과했다」 로 | 표 「더함」 — 지우는 :19–28 을 가리키던 주석 | — |
| K8 ✎ | `test_overdesign_rubric.sh:158` 주석 | 고치지 않는다(갈림 B6 · 지휘자 지시). :19–28 지움으로 그 주석이 부르는 「test_docreview_profiles.sh:47-57」 이 약 10줄 어긋난다 — 설계 `## 미룸` 에 한 줄(과제 6 Step 8) | 그 파일은 PR 6 폴더 밖이다. 어긋남을 기록 없이 두면 다음 세션이 줄 번호를 믿는다 | 같은 PR 에서 맞춘다 |
| K9 ✎ | ask ① 템플릿 자리 | `cases_ask.sh` 에 `ask_prep_template_on` 을 더하고 `test_docreview_ask.sh` 가 `r1_templates_on` 바로 뒤에 부른다(부모 셸에서 한 번). 템플릿은 `$_R1_TEMPLATES_OWN/askprep` 에 두어 `finish` 가 지운다. 그 폴더가 없거나 짓기에 실패하면 템플릿 없이(케이스마다 새로 짓기) 돌고 표준 오류에 한 줄 알린다. `ask_prep_fields` 는 템플릿이 있으면 사본을, 없으면 지금처럼 새로 지은 폴더를 낸다 | `d="$(ask_prep_fields)"` 는 부분 셸이라 거기서 지은 것은 부모로 돌아오지 않는다. `cases.sh` r1 템플릿과 같은 정리 길을 쓴다 | 첫 쓰임에 짓기 |
| K10 ✎ | ask ① 도우미 케이스 | 설계 `## 테스트할 자리` 대로 `case_ask_prep_copy_isolated` 를 더한다(라벨이 는다). `case_r1_template_isolated` 꼴: 두 사본이 서로 · 템플릿과 다른 폴더다 · 한 사본에 쓴 것(gate-file)이 다른 사본 · 템플릿에 없다 · 사본의 원장 문서가 그 사본 안이다 · 사본의 어느 파일에도 템플릿 · 원본 폴더 경로가 없다 | 설계가 「도우미마다 한 케이스」 를 정했다. 표는 이 칸을 말하지 않았다 | 케이스 없이 |
| K11 ✎ | ask ① 범위 | 준비를 짓는 열하나(직접 넷 + `gfile_prep` 일곱 — 쓰는 케이스 포함) 모두 케이스마다 새 사본을 쓴다(표 B). 그래서 보안 행 `case_gate_file_symlink_refused`(:285–296 — 확인은 둠)의 준비가 바뀐다 — 그 확인에 변이 넷(제품의 `os.path.islink` 자리)을 옛 · 새 사본에 걸어 ✗ 집합이 같음을 본다(과제 7 Step 7) | 표 B 의 「고침」 이 열하나를 들었다. 설계 §6 「보안 확인을 … 고치면」 을 준비가 바뀐 경우까지 넓혀 읽었다 | 쓰는 케이스는 새로 짓기(표 A) |
| K12 ✎ | ask ③ 여섯 | `case_ask_short_warn_line_unit` · `case_ask_unknown_warn_counted` · `case_ask_warn_gloss_short_names_total` · `case_ask_plain_warns_unchanged` · `case_ask_display_path` · `case_ask_originals_block_unit`. `case_gate_file_is_write_command` 는 다른 파일(`test_ledger_wiring.sh`)을 읽어 뺀다. python 한 번은 첫 쓰임에서 부모 셸이 부르고, 케이스마다 자기 몫을 읽는다. 라벨 · 기대값은 그대로 | E5 「순수 함수 케이스 여섯」 · 표 「③ A 와 같다」. 케이스 함수는 부모 셸에서 차례로 불린다 | 순수 함수 일곱 |
| K13 ✎ | codex 의 ③ | 표의 「줄어드는 초」 칸 「0 · −0.3」 의 −0.3(profile-check 셋 → 하나)은 하지 않는다 — 「고침」 칸(표 A)은 binstub 옮기기만 적었다 | 「고침」 칸이 고칠 것을 정한다 | 함께 한다 |
| K14 ✎ | codex 변이와 진짜 codex | codex 사본 실행(변이 · 옛 사본의 읽기 전용 실행)은 모두 PATH 앞에 「진짜 codex 자리 표지」(부르면 표지 파일에 한 줄 쓰고 rc 1)를 둔 채 돈다 | 가짜 codex 를 잃는 변이에서 실제 codex 가 불리면 바깥 호출이 난다 | 표지 없이 |
| K15 | 지운 것 기록 다섯 | 표 머리의 문안을 `docs/removed-tests.md` 머리의 꼴로 옮긴다(아래 「지운 것 기록 줄」) | 표가 문안을 정했다 | — |
| K16 | 잠금 · 대조 스크립트 판 | `spec-distill/12.1.1/scripts/` 의 `suite_lock.py` · `check_bundle_coverage.py` | 지휘자 dispatch | — |
| K17 | 기본 TMPDIR 한 바퀴 | 마무리에서 고친 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"`(링크 꼴)로 한 번 더 돈다 | 4a · 4b-1 · 4b-2 선례 | — |
| K18 | 열린 PR | #383 이 `test_ledger_wiring.sh`(:157 의 받는 쪽) · intent-sync `SKILL.md`(rgs :121–126 이 읽는다) · `ask-sites.tsv` 를 고친다 — 계획 시점에 닿는 줄은 없다(RD_CANON :1111 · NEWRULE · 미룸 문장 · ask-sites 52–54 그대로). 과제 1 이 다시 본다 | 설계 §8 · 지휘자 「알아야 할 것」 2 | — |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 고치는 파일은 아래 「파일 표」 뿐이다. 판정이 「다섯째(둠)」 인 행은 바이트 그대로다 — gate_plain :58–89 · :90–141 의 준비와 누출 확인 · :143–152 · :159 / profile_schema 전부 / procedure_paths 전부 / round_gate_split :64–113 / advice_procedure check_site · 펜스 · 순서 · :82 / agents · layer1_wiring 전부 / profiles :41–122 의 단언 · :124–205 · :209 · :211 · :213 · :216–232 / ask 고정 설명 · 선택지 문장(cases_ask :82 · :85 · :86 · :132–135 · :178–180 · :189–191) · 링크 · 원장 케이스의 단언 / codex 의 단언 전부. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **줄이는 꼴(넷째 줄 — K1 · K2).** 확인 하나는 확인 하나로 남는다(K4 만 예외) — 단언의 꼴 · 보는 범위 · 수(`grep -cF … = 1` 은 정확히 하나) · 라벨은 그대로 두고 무는 리터럴만 바꾼다. 「없어야 한다」 단언과 그 양성 짝은 짝째 남긴다. 줄이기는 기록 줄을 남기지 않는다(`docs/testing.md`). 줄일 수 없다고 판정한 줄(K1 의 「낱말 하나 이하」 · 절반 변이에서 통과)은 옛 글자 그대로 두고 그 단언 바로 위에 `# Ruling: 판정 표의 「잃는 확인: 없음」 이 이 줄에서 서지 않는다 — <잃는 절반> 을 무는 낱말이 없다` 를 달고 `$W/rulings.md` 에 (파일 · 줄 · 옛 리터럴 · 표의 낱말 · 까닭) 한 줄을 적는다. 확인을 잃는 쪽으로 가지 않는다(설계 §3 「잃는 확인을 그대로 두는 길이 있으면 그 길을 쓴다」). 이 목록은 PR 본문 재료다.
- **물기 대조 · 절반 변이.** 줄인 단언마다 `$W/reduce-<과제>.tsv` 에 (라벨 · 대상 파일 · 옛 리터럴 · 새 리터럴 · 조건 절반 · 규칙 절반)을 적는다. 물기: `bash "$W/bite.sh" <tsv> <커밋> <명령…>` — 대상 파일에서 옛 리터럴을 품은 줄을 지운 사본에서 그 라벨이 ✗(「물림」) 또는 다른 확인과 함께 짐(「함께 짐 — <라벨>」). 절반: `mut.py` 로 대상 글에서 조건 절반만 지운 사본 · 규칙 절반만 지운 사본을 따로 돌려 둘 다 그 라벨이 ✗. 증인(K2)은 엔진 문구에서 needle 낱말을 지운 사본이 ✗, 나머지만 지운 사본은 통과가 기대값. 변이 없는 사본은 실패 0(양성 대조). 변이 전에는 커밋해 둔다.
- **남길 글자는 바이트 그대로.** 과제마다 `$W/keep-<과제>.txt` 에 남길 줄을 글 조각으로 적고 `python3 "$W/keep.py" "$B0" HEAD <파일> "$W/keep-<과제>.txt"` 가 rc 0 이다.
- **같은 결과의 기준.** 셸 테스트는 `^  [✓✗] ` 줄 목록과 `Total` 줄이다(`$W/labels.sh <파일> <출력>`). 지운 과제는 그 과제가 정한 라벨만 빠진다. 줄인 과제는 수와 ✓ 가 같고, 라벨에 리터럴이 든 렌더 needle(gp 의 「«…» 이 섰다」)만 글이 바뀐다. 구조 과제(6 의 `chk` · 7 · 8 · 9)는 라벨 목록이 바이트로 같다(K10 의 새 케이스 라벨만 더해진다).
- 새 파일을 만들지 않는다. 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755, `cases_ask.sh` 는 100644(source 하는 파일) 그대로다(AC16 · 설계 「새 셸 테스트 파일」).
- 판을 올리지 않는다 — 바뀌는 파일이 `shared/tests/` · `docs/` 뿐이어야 한다. `plugin.json` · `CHANGELOG.md` · `README.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `plugins/spec-distill/tests/test_overdesign_rubric.sh` · `docs/testing.md` · `shared/tests/fixtures/ask-sites.tsv` · 제품 파일(`shared/docreview/` · `plugins/*/scripts/` · `agents/` · `skills/` · `references/`)을 바꾸지 않는다 — 변이는 사본에서만 건다.
- **교차 참조(설계 §5 · 지휘자 「알아야 할 것」 8).** `plugins/spec-distill/tests/test_begin_round_snapshot.sh` 의 begin-round 줄 하한(74 — 셈 :242 · 단언 :243, 지금 80)을 내리지 않는다 — `cases.sh` 의 begin-round 호출 줄을 지우지 않는다(이 계획은 `cases.sh` 를 고치지 않는다). r1 템플릿 계약 — 엔진 체크섬과 `cases.sh` 의 템플릿 경로를 바꾸지 않는다. `docs/plugin-authoring.md:28` 이 부르는 `test_docreview_agents.sh` 를 지우지 않는다. 과제 경계마다 바꾼 파일 이름으로 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 해 나오는 락을 함께 돈다.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}` 로 쓴다. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh 다 — 파이프 종료 코드는 `bash -c` 안에서 잡는다. python 파일 읽기 · 쓰기에 `encoding="utf-8"` 를 쓰고, 긴 한글 줄은 인접 문자열로 나눈다. git 경로 꼴은 `'shared/tests/*'` 다. `LC_ALL` 을 붙이지 않는다.
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일과 그 파일을 읽는 레포 락만 돈다 — 기본 TMPDIR 과 링크 없는 TMPDIR(`TMPDIR="$(cd "$TMPDIR" && pwd -P)"`) 두 꼴로. AC13 은 「미룸 — 지휘자 대조」. 하위 agent 를 띄우면 이 줄과 아래 잠금 줄을 글 그대로 싣는다.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-6b --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`. 지휘자가 dispatch 에 다른 잠금 명령을 주면 그것을 따른다. 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다.
- git: 커밋은 pathspec 으로만(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(shared): …` · `docs: …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>`. 금지: `git stash` · `git checkout --` · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · 기계 상태(`machine.md`)의 확인한 끝 절과 상태 브랜치 쓰기. 복합 셸 명령은 스크립트 파일로 써서 `bash <파일>` 로 돈다.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-6b`)다. 기준값 · 보고 · 사본은 그 아래 `W=$TMPDIR/e4-pr6b/` 에 둔다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`.
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus 다. 재기만 하는 걸음(과제 2)과 주석만 덜기(과제 10)는 Sonnet 을 허락한다. 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 정한 낱말 · 열쇠 · 변이 · 계획이 쓴 케이스(K10)」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **절반을 떨어뜨린 줄인 단언.** 표의 낱말이 문장의 조건 절반(「…줄이 붙은 결정은」 · 「렌더 첫 줄」 · 「달라지는 결정은」 · 「닫힌 뒤」)을 버리면, 그 절반을 지워도 통과한다. 과제 3 · 4 · 5 의 절반 변이가 줄인 단언마다 잰다.
2. **두 엔진 문구에 걸치는 증인.** 짧은 needle 이 엔진의 다른 행 문구에도 있으면(「확인하지 못했다」 는 :2227 · :2579), 그 행이 사라져도 다른 행이 needle 을 채울 수 있다 — 과제 3 Step 2 가 엔진 원본의 출현 수로 가르고 물기 대조가 본다.
3. **사본 원장이 원본 · 다른 케이스를 가리킨다.** ask 의 한 번 짓기에서 원장의 문서 경로를 다시 적지 않거나 사본을 케이스끼리 나누면, 한 케이스(gate-file · adopt)가 쓴 것이 다음 케이스나 템플릿에 보인다. 과제 7 의 새 케이스(K10)가 실패를 먼저 보고 막는다.
4. **캐시가 다른 프로필을 읽는다.** profiles `chk` 의 캐시 이름이 섞이거나(같은 파일 이름) 받기에 실패한 빈 JSON 을 조용히 읽으면 brief 값 단언이 다른 프로필로 통과한다. 과제 6 의 변이(브리프 캐시를 seed 결과로 덮기 · 브리프 immutable 비우기)가 잰다.
5. **가짜 codex 를 잃는 길.** binstub 을 임시 폴더로 옮긴 뒤 PATH 순서 · 링크 이름 · 지우는 시점이 틀리면 진짜 codex 가 불린다. 과제 9 의 변이 넷이 진짜 codex 표지 아래에서 잰다(K14).

---

## 파일 표

`shared/tests/` 기준.

| 파일 | 맡는 일(표의 행) | 과제 |
|---|---|---|
| `test_docreview_gate_plain.sh` | 긴 needle 다섯 줄임 · :156 · :157 지움(E1 · E2) · :158 줄임 | 3 |
| `test_docreview_round_gate_split.sh` | :117 지움(E3) · :121–126 줄임 | 4 |
| `test_docreview_advice_procedure.sh` | :81 줄임 | 5 |
| `test_docreview_profiles.sh` | :19–28 지움(E4) + :215 주석 · :210 지움(E5) · `chk()` ③ | 6 |
| `fixtures/docreview/cases_ask.sh` · `test_docreview_ask.sh` | ① 준비 한 번 짓기(+ K10 케이스) | 7 |
| `fixtures/docreview/cases_ask.sh` | ③ 순수 함수 여섯 | 8 |
| `test_docreview_codex.sh` | :50–54 binstub 을 임시 폴더로(AC16) | 9 |
| 위 파일 전부 | 이력 주석 | 10 |
| `docs/removed-tests.md`(레포 기준) | E1–E5 · PR 번호 | 3 · 4 · 6 · 11 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md`(레포 기준) | 합침 충돌 · `## 미룸`(K8 · 리뷰 후속) | 1 · 6 · 11 |

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`$W/receivers.txt`): `shared/tests/test_docreview_round_gate_split.sh`(E1 의 받는 쪽) · `plugins/spec-distill/tests/test_ledger_wiring.sh`(E2) · `shared/tests/test_ask_recommendation.sh`(E3) · `shared/tests/test_conducting_lock_targets.sh`(그 파일의 `--emit-scanned` 를 돈다) · `shared/tests/test_docreview_profile_schema.sh`(E4) · `plugins/spec-distill/tests/test_stage_prose_trim.sh`(E5 — 돌리기만, AC14) · `shared/tests/test_docreview_agents.sh`(:19 주석이 `chk` 를 부른다) · `plugins/spec-distill/tests/test_brief_codex_axes.sh` · `plugins/spec-distill/tests/test_seed_codex_axes.sh` · `plugins/spec-distill/tests/test_overdesign_rubric.sh`(profiles 를 부른다) · `shared/tests/test_docreview_gate_visibility.sh` · `shared/tests/test_docreview_golden.sh`(같은 엔진 렌더) · `plugins/quality-gates/tests/test_codex_copies_agree.sh` · `plugins/spec-distill/tests/test_web_kill_switch.sh`(codex 를 부른다) · `shared/tests/test_copy_of_contract.sh` · `shared/tests/test_no_new_duplication.sh`(shared/* 코퍼스 — binstub 이 끼어들던 자리) · `shared/tests/test_python_floor.sh` · AC10 의 다섯(`plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh`).

## 지운 것 기록 줄 (E1–E5)

꼴: `- <지운 커밋의 날> · <테스트 파일 · 케이스> · 지키던 것: <한 문장> · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다) · 지금 지키는 것: <경로 …> · PR #<번호>`. `## 항목` 끝에 차례대로 더한다. 줄 번호는 origin/main `24e1b9b4` 의 것이고 글 조각을 함께 적는다.

| # | 과제 | 테스트 · 케이스 | 지키던 것 | 지금 지키는 것 |
|---|---|---|---|---|
| E1 | 3 | `shared/tests/test_docreview_gate_plain.sh` · :156(절차서 「질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고 설명 괄호에만 쓴다」) | 절차서 본문의 AC41 질문 · 선택지 이름 규칙 문장 | `shared/tests/test_docreview_round_gate_split.sh`(앞부분 — 「설명 괄호에만 쓴다」 꼬리는 없음 — 받아들임) |
| E2 | 3 | `shared/tests/test_docreview_gate_plain.sh` · :157(「--extra-approval-source」) | 절차서가 --extra-approval-source 를 가르친다 | `plugins/spec-distill/tests/test_ledger_wiring.sh` |
| E3 | 4 | `shared/tests/test_docreview_round_gate_split.sh` · :117(「권하는 쪽이 있으면 첫 자리로 옮기고 라벨 끝에 「(권장)」을 단다」 셋) | 절차서 결정 질문 세 자리의 추천 지시 | `shared/tests/test_ask_recommendation.sh` |
| E4 | 6 | `shared/tests/test_docreview_profiles.sh` · :19–28(배포 프로필 루프) | 배포 프로필 넷 통과 · 정확히 넷 | `shared/tests/test_docreview_profile_schema.sh`(③) |
| E5 | 6 | `shared/tests/test_docreview_profiles.sh` · :210(「문서 리뷰 자리 셋(design doc · context brief · intent seed)」) | 철학 P3 리뷰 자리 셋 문장 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` |

---

### Task 1: 다시 확인 · main 합침 · 자리 다시 찾기

**Model:** Opus(합침 충돌 풀이 · 표 근거 다시 읽기).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` · `docs/removed-tests.md`(충돌만)

- [ ] **Step 1: 브랜치 맞추기** — `git fetch -q origin`. `origin/feature/test-prune-shared-docreview` 가 앞서 있으면 `git merge --ff-only origin/feature/test-prune-shared-docreview`(ff 가 안 되면 멈추고 보고).
- [ ] **Step 2: main 을 합친다** — `git merge --no-edit origin/main`. 충돌이 설계문서 `## 지휘 기록` 끝이나 `docs/removed-tests.md` `## 항목` 끝이면 main 줄을 글자 · 차례 그대로 먼저 두고 이 브랜치 줄을 뒤에 남긴다. 설계문서의 다른 절(미룸 표 · `## 판정` · `## 구현 대조 — `)이 겹치면 앞 계획들의 풀이를 따른다 — 미룸 표는 한 표에(먼저 머지된 쪽 행이 위 · 표 안 빈 줄 없음) · `## 판정` 하나 · `## 구현 대조 — ` 는 계획마다 한 절. 확인: `grep -c '^## 판정$'` ≤ 1 · `grep -c '^## 지휘 기록$'` = 1 · 「표 승인 · 2026-12-05 · PR 6b」 줄이 한 번 · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 가 없다. 그 밖의 파일이 충돌하면 고치지 않고 멈춰 보고한다.
- [ ] **Step 3: 열린 PR** — `gh pr list --state open --json number,headRefName` 의 번호마다 `gh pr diff <번호> --name-only` 를 「파일 표」 의 파일 · `shared/tests/fixtures/docreview/` · 받는 쪽 목록(`receivers.txt` 의 파일)과 견준다. 겹치는 PR 은 그 파일의 diff 를 읽어 이 계획이 기대는 줄(E1–E5 의 받는 쪽 줄 · rgs :121–126 이 읽는 네 문서의 NEWRULE · 미룸 문장 · ask-sites 52–54 · `test_ledger_wiring.sh` 의 RD_CANON 두 자리 · AC8_READ_ONLY 줄)에 닿는지 `$W/open-prs.md` 에 적는다. 계획 시점: #383(intent-sync `SKILL.md` · `test_ledger_wiring.sh` · `ask-sites.tsv` — 닿는 줄 없음) · #367 · #374(`ask-sites.tsv` 113행 근처) · #379(`CLAUDE.md`) · #384(PR 4b-2 — `docs/removed-tests.md` · 설계문서 끝 줄만 겹친다). 이 PR 의 대상 테스트 파일을 고치는 열린 PR 이 있으면 멈추고 보고한다.
- [ ] **Step 4: 받는 곳이 이 PR 인 미룸 행** — 합친 설계문서 `## 미룸` 에서 받는 곳 칸이 `E4 PR 6` 으로 시작하는 행을 `$W/deferred-pr6.md` 에 옮기고 행마다 이 PR 의 표 행인지 가른다. 계획 시점의 셋(`case_AC38_audit_row10_11_entry_flags` 의 `dmc` · `test_copy_of_contract.sh` 축 1a · 1c · `test_adjudication_wiring.sh` `COMP_BASELINE`)은 이 표의 행이 아니다(앞 둘은 PR 6a 의 폴더 · 첫째는 표 「표 밖 — 까닭」 이 「대상 5 가 아니다」 로 받았다) — 고치지 않고 보고에 「PR 6b 몫 아님」 으로 적는다.
- [ ] **Step 5: 표의 근거를 다시 본다(AC6)** — 합친 HEAD 에서 아래를 글 조각으로 찾아 `$W/anchors.tsv`(과제 · 행 · 계획의 줄 · 지금 줄 · 같은 글인가)에 적는다. 내용이 달라져 행의 판정이 서지 않으면 그 행을 고치기 전에 BLOCKED 로 올린다.
  - gate_plain: `r1_templates_on` 이 :21 · needle 다섯(:101 · :107 · :111 · :134 · :138) · :156–159 의 네 단언.
  - round_gate_split: :111 · :113(AC41 앞부분 — E1 의 받는 쪽) · :117 · :121–126.
  - E2 받는 쪽: `test_ledger_wiring.sh` 의 `--extra-approval="$extra_approval" --extra-approval-source label|typed` count 2 단언 · 절차서의 두 자리가 본문 줄이다.
  - E3 받는 쪽: `ask-sites.tsv` 의 `reviewing-document.md	지시` 세 행이 결정 묶음 · 열린 것 0 · 열린 것 있음 자리이고, `ask_recommendation.py` 의 `DIRECTIVE` 가 표의 문장과 같다.
  - E4 받는 쪽: profile_schema ③ 루프(같은 글롭 · 같은 명령 · `assert_eq "$n" "4"`).
  - E5 받는 쪽: `test_stage_prose_trim.sh` 의 `has "$PH" '문서 리뷰 자리 셋(design doc · context brief · intent seed)'`.
  - advice_procedure :81 · :82 · 절차서에 두 문장이 한 번씩.
  - profiles :19–28 · `chk` 정의(:34) · `chk` 호출 열넷 · :210 · :215 주석 · `seed_contract_fails` 가 `profile-check` 를 따로 부른다.
  - cases_ask: `ask_prep_fields` 를 직접 부르는 넷(`decide_bundle` · `length_mark_uses_width` · `gate_file_failed` · `module_missing`) · `gfile_prep` 를 부르는 일곱 · 순수 함수 여섯(K12) · `fin.json` · `prep.json` · `prep.rc` 에 원장 폴더 경로가 없다(`route_r1` 한 번 지어 `grep -rlF "$d" "$d"/*.json "$d"/prep.rc` 0).
  - 표 A 의 「`test_ledger_wiring.sh` AC8_READ_ONLY 가 `test_docreview_ask.sh` 의 줄을 grep 한다」: `git grep -n -F test_docreview_ask -- plugins/spec-distill/tests/test_ledger_wiring.sh` 0 이면 「서지 않는다(B 와 같다) — 반대 방향(cases_ask 의 `case_gate_file_is_write_command` 가 그 파일의 `^AC8_READ_ONLY=` 줄을 읽는다)만 있다」 로 적는다.
  - codex: `$FX/binstub` 쓰임이 :51–54 뿐 · `codex-stub.sh` 에 `$0` · `BASH_SOURCE` · `dirname` 0건.
  - 줄 번호로 대상 파일을 부르는 주석: `git grep -n -E 'test_docreview_(gate_plain|profiles|round_gate_split|advice_procedure|ask|codex)\.sh:[0-9]|cases_ask\.sh:[0-9]' -- ':!docs/superpowers' ':!docs/archive'` — 계획 시점은 `test_overdesign_rubric.sh:158` 하나(K8).
  - begin-round 하한: `test_begin_round_snapshot.sh` 셈 · 단언과 `cases.sh` 의 지금 수.
- [ ] **Step 6: 커밋 차례(AC1)** — `git merge-base --is-ancestor f86573867 HEAD` → 0. 이 뒤의 테스트 커밋만 표를 집행한다. `git diff origin/main -- docs/superpowers/specs/2026-11-26-test-prune-design.md` 가 이 브랜치의 승인 줄 하나뿐인지 본다.

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기는 정한 꼴대로 복사).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `B0` — 이 과제 시작 HEAD(`$W/B0`).
  - `$W/targets.txt` — `shared/tests/` 의 `test_docreview_gate_plain.sh` · `test_docreview_round_gate_split.sh` · `test_docreview_advice_procedure.sh` · `test_docreview_profiles.sh` · `test_docreview_ask.sh` · `test_docreview_codex.sh`. `$W/receivers.txt` — 위 목록.
  - `$W/time.sh` · `$W/mut.py` · `$W/bite.sh` · `$W/keep.py` · `$W/labels.sh` — `…/files/tmp/e4-impl-sd-b2/e4-pr4b2/` 의 같은 이름을 복사한다(꼴은 4a 계획 과제 2 · 4b-2 계획 과제 2 의 Interfaces). `mut.py` spec: `{"commit", "name", "edits": [{"file", "old", "new", "nth"}], "cmd", "env"}` — `env` 는 이 PR 에서 더하는 칸(사본 안 실행에 덧붙일 환경 — 과제 9 의 PATH). 없으면 지금과 같다.
  - `$W/realcodex/codex` — 진짜 codex 자리 표지: `#!/bin/sh` · `echo "REAL_CODEX $*" >> "$W/realcodex.log"; exit 1` · 100755(K14).
  - `$W/before/<파일 이름>.labels`.

- [ ] **Step 1: 기준값** — `git rev-parse HEAD > $W/B0`. `targets.txt` 를 하나씩 두 TMPDIR 꼴로 돌려 `before/<이름>.labels` 를 만든다(codex 는 `PATH="$W/realcodex:$PATH"` 아래서 — 끝나고 `realcodex.log` 가 비었는지 본다). `receivers.txt` 도 돌려 rc 와 `Total` 을 `$W/receivers-before.tsv` 에. 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다).
- [ ] **Step 2: 계측기 확인** — `test_docreview_advice_procedure.sh` 로 시험한다. (가) `mut.py` edits 없이 → rc 0 · `.fails` 빈 파일. (나) `bite.sh` 한 줄 tsv(라벨 「절차서: 참고 목록은 끝에서 한 번이다」 · 대상 `shared/docreview/references/reviewing-document.md` · 옛 리터럴 「끝에서 한 번」) → 「물림」 또는 「함께 짐」. (다) 없는 글자 → 「무효」. (라) `keep.py "$B0" "$B0" shared/tests/test_docreview_advice_procedure.sh <「끝에서 한 번」 한 줄>` → rc 0. (마) `mut.py` 의 `env` 칸: `{"PATH": "$W/realcodex:<지금 PATH>"}` 로 `bash -c 'codex x; true'` → `realcodex.log` 에 한 줄(그 뒤 지운다). 하나라도 다르면 계측기를 고친다.
- [ ] **Step 3: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`(codex 줄도 표지 PATH 아래).

### Task 3: gate_plain — needle 다섯 · :156 · :157 지움 · :158 줄임

**Model:** Opus.

**Files:** Modify `shared/tests/test_docreview_gate_plain.sh:101,107,111,134,138,156-158` · `docs/removed-tests.md`

- [ ] **Step 1: 남길 글자** — `$W/keep-3.txt`: `# guards:` :2 · `--emit-scanned` :13–15 · `r1_templates_on` :21 · `outside_parens` · `SYM_RE` · `IDAC_RE` · 계측기 양성 대조 :36–39 · `check_render` 정의 :41–51 · :58–89 의 준비와 `check_render` 줄 전부(갈림 ⑥ 둠) · :90–141 의 준비 줄과 needle 밖 `check_render` 인자 · :143–152 · :159.
- [ ] **Step 2: needle 다섯을 줄인다(K2)** — 엔진 원본(`shared/docreview/scripts/docreview_state.py` · `docreview_route.py`)에서 새 needle 의 출현을 `grep -cF` 로 세어 `$W/witness-3.tsv`(needle · 행 · 엔진 출현 줄)에 적는다. 그 행의 문구 하나에만 있어야 한다(FIRST_LINE_ONLY 행은 첫 줄 문구). 계획 시점 값: :101 → needle 둘 「고친다(채택)는 고를 수 없다」 · 「(edit_scope_refused」(엔진 :2430 하나 — K4) · :107 → 「이번 라운드는 확인하지 못했다」(:2579 하나 — 표의 「확인하지 못했다」 는 :2227 에도 있다 · K3) · :111 → 「허가 없이 바뀐 글로 돌아간다」(:2403) · :134 → 「3명 중 1명」(채운 값 — 템플릿 :2230 하나) · :138 → 「「미검증」」(첫 줄 — 「미검증」 행의 이름표라 그 행의 첫 줄 문구가 모두 품는다. 다른 행의 첫 줄에 나오면 「「미검증」 리뷰어(」 로 넓힌다).
- [ ] **Step 3: :156 · :157 을 지운다(둘째 줄)** — 두 `assert_contains` 줄만 지운다. `REF` · `body` 는 :158 · :159 가 쓰므로 남긴다.
- [ ] **Step 4: :158 을 줄인다(K1)** — 조건 절반 = 「「고친다(채택)는 고를 수 없다」 줄이 붙은 결정은」(열쇠 「고를 수 없다」 줄」) · 규칙 절반 = 「그 선택지를 질문에 넣지 않는다」(열쇠 = 표의 낱말). 새 리터럴(예상): 「고를 수 없다」 줄이 붙은 결정은 그 선택지를 질문에 넣지 않는다」. 절차서 본문(`grep -vE '^#'`)에서 정확히 한 번인지 센다. 라벨은 그대로.
- [ ] **Step 5: 지운 것 기록** — E1 · E2 줄을 `docs/removed-tests.md` 에 더한다(PR 번호는 `#<번호>` 자리표시).
- [ ] **Step 6: 돈다 · 커밋** — gate_plain(두 TMPDIR 꼴) · `test_docreview_round_gate_split.sh` · `plugins/spec-distill/tests/test_ledger_wiring.sh` · `test_docreview_gate_visibility.sh` · `test_docreview_golden.sh` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 실패 0. 라벨 목록: `before` 에서 :156 · :157 의 두 라벨이 빠지고, :101 행이 하나 늘고(K4), needle 라벨 글만 바뀐다. `keep.py "$B0" HEAD` rc 0. 커밋 `test(shared): gate_plain 의 겹친 절차서 단언 둘을 지우고 긴 needle 을 줄인다`(파일 둘 — pathspec)를 `B3` 로.
- [ ] **Step 7: 물기 · 절반 변이(B3 에 건다)** — `reduce-3.tsv`: :158 은 대상 `shared/docreview/references/reviewing-document.md` — 물기(옛 리터럴 줄 지움) · 조건 절반만 지움 · 규칙 절반만 지움 셋 다 그 라벨 ✗. needle 다섯은 대상 엔진 문구 — needle 낱말을 지운 사본 ✗ · 나머지만 지운 사본은 통과(기록). :156 · :157 의 받는 쪽이 잡는지(설계 §6 「옮기거나 합치기만 했으면 전에 잡던 것 하나」): 절차서에서 「질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고」 를 지운 사본에서 round_gate_split :111 이 ✗, 「--extra-approval-source」 두 자리를 지운 사본에서 `test_ledger_wiring.sh` 의 count 2 단언이 ✗. 절반 변이가 통과하면 K1 대로 옛 글자 + `# Ruling:` 로 되돌리고 `rulings.md` 에 적은 뒤 다시 커밋 · 다시 잰다. 결과를 구현 보고에.

### Task 4: round_gate_split — :117 지움 · :121–126 줄임

**Model:** Opus.

**Files:** Modify `shared/tests/test_docreview_round_gate_split.sh:116-126` · `docs/removed-tests.md`

- [ ] **Step 1: 남길 글자** — `$W/keep-4.txt`: `# guards:` :2 · :64–113 전부(둠 · E1 의 받는 쪽 :111 · :113) · `OLDRULE` 줄 · OLDRULE 부재 단언(:125).
- [ ] **Step 2: :117 을 지운다(둘째 줄)** — :116 주석과 :117–118 단언을 지운다.
- [ ] **Step 3: :121 NEWRULE · :126 미룸 문장을 줄인다(K1)** — NEWRULE: 조건 절반 「렌더 첫 줄(상태와 경고)은」(열쇠 「렌더 첫 줄」) · 규칙 절반 「첫 호출 **앞 글**에 한 번 쓴다」(열쇠 = 표의 「첫 호출 **앞 글**에 한 번」). 두 열쇠를 담는 조각이 「 쓴다」 만 더는 꼴이면(예상) 줄이지 않고 옛 글자 + `# Ruling:`. 미룸 문장: 조건 절반 「다른 결정의 답에 따라 달라지는 결정은」(열쇠 「달라지는 결정은」) · 규칙 절반 「다음 호출로 미룬다」(열쇠 = 표의 낱말) → 「달라지는 결정은 다음 호출로 미룬다」(예상). 네 파일(절차서 · spec-review · reviewing-brief · intent-sync `SKILL.md`) 각각에서 새 리터럴이 `grep -cF` = 1 인지 센다. :120 주석은 남는 꼴에 맞춘다.
- [ ] **Step 4: 지운 것 기록** — E3 줄.
- [ ] **Step 5: 돈다 · 커밋** — round_gate_split · `test_ask_recommendation.sh` · `test_conducting_lock_targets.sh` · `test_guards_coverage_bidirectional.sh` 실패 0. 라벨: :117 하나가 빠지고 나머지 같다. `keep.py` rc 0. 커밋 `test(shared): round_gate_split 의 겹친 추천 지시 셈을 지우고 Q2 문장을 줄인다` 를 `B4` 로.
- [ ] **Step 6: 물기 · 절반 변이(B4)** — 줄인 단언마다 네 파일 각각에서 물기 · 조건 절반 지움 · 규칙 절반 지움 → 그 파일의 라벨 ✗. E3 의 받는 쪽: 절차서의 지시 세 자리 가운데 하나에서 `DIRECTIVE` 문장을 지운 사본에서 `test_ask_recommendation.sh` 가 ✗. 결과를 구현 보고에.

### Task 5: advice_procedure — :81 줄임

**Model:** Opus.

**Files:** Modify `shared/tests/test_docreview_advice_procedure.sh:81`

- [ ] **Step 1: 남길 글자** — `$W/keep-5.txt`: `# guards:` · check_site · 펜스 · 순서(:21–78) · :46–47 · :80 · :82.
- [ ] **Step 2: 줄인다(K1)** — 두 문장을 따로 본다. 첫 문장: 조건 절반 「열린 리뷰에서 손으로 쓴 줄은」(열쇠 = 표의 「열린 리뷰」) · 규칙 절반 「「허가 없이 바뀜」 결정으로 돌아온다」(열쇠 「돌아온다」). 둘째 문장: 조건 절반 「리뷰가 닫힌 뒤(끝맺음이 계수 줄을 쓴 뒤) 결정 기록 절 끝 — 마지막 계수 줄 아래 — 에 손으로 쓴 줄은」(열쇠 「닫힌 뒤」) · 규칙 절반 「다음 재리뷰가 기록으로 읽는다」(열쇠 = 표의 낱말). 단언은 하나로 남아야 하므로 새 리터럴은 두 문장에 걸친 연속 조각 하나다 — 첫 문장의 두 열쇠가 그 문장 양 끝이라 조각은 첫 문장 전부에서 시작하고 둘째 문장의 「닫힌 뒤」 앞에서 「리뷰가 」 만 덜 수 있다. 그래서 낱말 하나 이하만 덜어져(예상) 줄이지 않고 옛 글자 + `# Ruling:`(단언 하나 그대로). 다르게 나오면 그 조각이 절차서에 한 번인지 센다. :82 부재와 그 양성 짝(이 줄)은 그대로.
- [ ] **Step 3: 돈다 · 커밋** — advice_procedure 실패 0 · 라벨 같음 · `keep.py` rc 0. 바꾼 것이 `# Ruling:` 주석뿐이어도 커밋한다 — `test(shared): advice_procedure 의 손 줄 문장 단언에 줄이지 않는 까닭을 단다`(줄였으면 `… 손 줄 문장 단언을 줄인다`)를 `B5` 로.
- [ ] **Step 4: 물기 · 절반 변이(B5)** — 줄였으면 두 문장 각각의 물기 · 절반 둘. 줄이지 않았으면 옛 단언으로 같은 변이를 돌려 ✗ 를 보이고(그대로임의 증거) `rulings.md` 줄에 결과를 붙인다.

### Task 6: profiles — :19–28 · :210 지움 · `chk()` 한 번 읽기

**Model:** Opus.

**Files:** Modify `shared/tests/test_docreview_profiles.sh:17-40,207-215` · `docs/removed-tests.md` · `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` 한 줄)

**Interfaces:**
- Produces: `chk <프로필 경로> <식>` — 같은 이름 · 같은 출력(식의 `print(eval(...))`). 프로필 넷의 결과는 `$TMPD/pc-<basename>.json` 에서 읽는다.

- [ ] **Step 1: 남길 글자** — `$W/keep-6.txt`: `# guards:` · `--emit-scanned` · :41–122 의 `chk` 호출 줄과 단언 줄(식 · 기대값 · 라벨 — B6 의 :67–76 · :80 포함) · :124–205 · :209 · :211 · :213 · :216–232.
- [ ] **Step 2: :19–28 을 지운다(둘째 줄)** — `n=0` 부터 `assert_eq "$n" "4" …` 까지. `TMPD` · `trap` 은 남긴다(변이가 쓴다).
- [ ] **Step 3: `chk` 를 고친다(③ · K6)** — DD · BR · SE · GE 정의 뒤에서 넷의 `profile-check` 출력을 `$TMPD/pc-$(basename "$p").json` 에 한 번씩 받는다(받기의 종료 코드로 단언을 더하지 않는다). `chk` 는 `python3 -c 'import json,sys; d=json.load(open(sys.argv[2],encoding="utf-8")); print(eval(sys.argv[1]))' "$2" "$TMPD/pc-$(basename "$1").json"` 꼴 — python 한 번. 넷 밖 경로가 들어오면 파일이 없어 빈 출력이다(지금 그런 호출은 없다). `seed_contract_fails` · 변이 m1–m4 의 `profile-check` 직접 호출은 그대로.
- [ ] **Step 4: :210 을 지우고 :215 주석을 고친다** — :210 한 줄을 지운다(:207 의 머리 주석은 남는 단언에 맞는 글이면 그대로). :215 주석은 K7 의 글로.
- [ ] **Step 5: 지운 것 기록 · 돈다 · 커밋** — E4 · E5 줄. profiles(두 TMPDIR 꼴) · `test_docreview_profile_schema.sh` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `test_docreview_agents.sh` · `test_brief_codex_axes.sh` · `test_seed_codex_axes.sh` · `test_overdesign_rubric.sh` · `test_guards_coverage_bidirectional.sh` 실패 0. 라벨: :19–28 의 다섯(통과 넷 + 넷) · :210 하나가 빠지고 나머지는 바이트로 같다. `keep.py` rc 0. 커밋 `test(shared): profiles 의 겹친 프로필 루프와 철학 단언을 지우고 profile-check 를 프로필마다 한 번 읽는다` 를 `B6` 으로.
- [ ] **Step 6: 변이 넷 + 양성 대조(K5 · AC7)** — `mut.py`, 명령 `bash shared/tests/test_docreview_profiles.sh`. 제품 변이는 `B0` · `B6` 두 사본에 같은 글자로 걸어 ✗ 집합이 같아야 한다. 구조 변이는 `B6` 만.
  - M1 삭제(제품): `brief.md` 의 `immutable: ["^6\\."]` → `immutable: []` → 기대 「brief 의 immutable 이 비어 있지 않다(§6)」 ✗.
  - M2 추가(구조): 캐시를 받은 줄 바로 뒤에 `cp "$TMPD/pc-seed.md.json" "$TMPD/pc-brief.md.json"` 를 더한 사본 → brief 단언(:36 · :39 · :40 · :44 등) ✗. 캐시 이름이 실제로 다르면 그 이름으로.
  - M3 반전(제품): `brief.md` 의 `web: true` → `web: false` → 「brief 만 web true」 ✗.
  - M4 형태(제품): `brief.md` 의 `immutable: ["^6\\."]` → `immutable: "^6\\."` → 기대 profile-check 거부로 brief 단언 ✗. 옛 사본에서도 통과하면 무효 — `immutable: {}` 로 바꾸고 까닭을 적는다.
  - 양성 대조: edits 없는 두 사본 실패 0.
  - 그리고 m1–m4 의 양성 대조가 남았는지: `B6` 사본에서 DD 캐시를 빈 파일로 덮으면(`: > "$TMPD/pc-design-doc.md.json"` 를 더한 사본) DD 를 읽는 `chk` 단언(:35 · :103 · :106)이 ✗ 다.
  결과를 `$W/mutations-6.md` 에.
- [ ] **Step 7: 받는 쪽이 잡는지(설계 §6)** — `B6` 사본에서 `generic.md` 의 `web:` 줄을 지우면 `test_docreview_profile_schema.sh` ③ 이 ✗(E4). 철학 문서에서 「문서 리뷰 자리 셋(design doc · context brief · intent seed)」 를 지운 사본에서 `test_stage_prose_trim.sh` 가 ✗(E5).
- [ ] **Step 8: 미룸 한 줄(K8)** — 설계문서 `## 미룸` 표 끝에: 항목 `plugins/spec-distill/tests/test_overdesign_rubric.sh:158 주석이 「test_docreview_profiles.sh:47-57」 을 줄 번호로 부른다 — PR 6b 가 profiles 의 :19–28 을 지워 그 범주 불릿 확인이 위로 옮겨 갔다` · 이유 `PR 6 폴더 밖이고 갈림 B6 「둔다」 로 이 PR 은 그 파일을 고치지 않는다(사용자 2026-12-05)` · 받는 곳 `없음 — 다음에 test_overdesign_rubric.sh 를 고치는 일(그때 내용 인용으로)`. 커밋 `docs(spec): E4 PR 6b 가 어긋나게 한 줄 번호 주석을 미룸에 적는다`.

### Task 7: ask — ① 준비 한 번 짓기

**Model:** Opus.

**Files:** Modify `shared/tests/fixtures/docreview/cases_ask.sh:66-71`(+ 새 케이스) · `shared/tests/test_docreview_ask.sh:21-22,50`

**Interfaces:**
- Consumes: `cases.sh` 의 `route_r1` · `_R1_REWRITE`(`python3 -c "$_R1_REWRITE" "$SCRIPTS" <새 폴더> <원본 폴더>` — 원장 `doc` 의 원본 폴더 부분을 바꾸고 1라운드 시작 표식을 다시 찍는다) · `$_R1_TEMPLATES_OWN` · `ledger_doc`.
- Produces:
  - `ask_prep_template_on` — 부모 셸에서 부른다. `ask_prep_fields` 와 같은 준비를 한 번 지어 `$_R1_TEMPLATES_OWN/askprep` 에 두고 `_ASK_PREP_TPL`(템플릿 폴더) · `_ASK_PREP_ORIG`(지었던 원래 폴더 — 원장 `doc` 이 가리키는 쪽)를 정한다. 못 하면 둘을 비우고 `[cases_ask.sh] 질문 재료 준비 템플릿을 만들지 못했다 — 케이스마다 새로 짓는다` 를 표준 오류에. 종료 코드는 늘 0.
  - `ask_prep_fields` — 같은 계약(상태 폴더 하나를 표준 출력에, 실패면 1). 템플릿이 있으면 `mktemp -d -t docreview-XXXXXX` 새 폴더에 `cp -R "$_ASK_PREP_TPL/." ` 하고 `_R1_REWRITE` 로 다시 적은 폴더를, 없으면 지금처럼 `route_r1 …` 결과를 낸다.
  - `case_ask_prep_copy_isolated`(K10).

- [ ] **Step 1: 실패하는 케이스를 먼저 쓴다(K10)** — `cases_ask.sh` 에 `case_ask_prep_copy_isolated` 를 더하고 `test_docreview_ask.sh` 의 케이스 목록 끝(`finish` 앞)에서 부른다. 단언(라벨 글은 이 꼴로):
  - 「질문 재료 준비: 템플릿 길을 탔다」 — `_ASK_PREP_TPL` 이 비지 않았고 두 사본 `a` · `b` 가 서로 · 템플릿과 다른 폴더다.
  - 「질문 재료 준비: 한 사본에 쓴 것이 다른 사본 · 템플릿에 없다」 — `a` 에서 `gfile "$a"` 를 부른 뒤 `$b/gate-r1.md` · `$_ASK_PREP_TPL/gate-r1.md` 가 없다.
  - 「질문 재료 준비: 사본의 원장 문서는 그 사본 안이다」 — `ledger_doc "$a"` · `ledger_doc "$b"` 가 각자 그 폴더로 시작한다.
  - 「질문 재료 준비: 사본의 어느 파일에도 템플릿 · 원본 폴더 경로가 없다」 — `grep -rlF "$_ASK_PREP_TPL" "$a" "$b"` · `grep -rlF "$_ASK_PREP_ORIG" "$a" "$b"` 둘 다 0.
  케이스는 `a` · `b` 를 지운다. 파일이 `set -u` 라 아직 정해지지 않은 두 변수는 `${_ASK_PREP_TPL:-}` · `${_ASK_PREP_ORIG:-}` 꼴로 읽는다(빈 값이면 첫 단언이 ✗ 를 내고 나머지 셋은 「템플릿 길 없음」 으로 ✗ — `grep -rlF ""` 로 공허하게 통과하지 않게 빈 값을 먼저 가른다).
- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_docreview_ask.sh` → 새 케이스의 첫 단언 ✗(템플릿 길이 없다). 나머지는 `before` 와 같다.
- [ ] **Step 3: 구현** — `ask_prep_template_on` 과 새 `ask_prep_fields` 를 `cases_ask.sh` 에(위 Interfaces). `test_docreview_ask.sh` 는 `r1_templates_on` 바로 다음 줄에서 `ask_prep_template_on` 을 부른다. `gfile_prep` 는 그대로 `ask_prep_fields` 를 부른다 — 열하나가 모두 케이스마다 새 사본을 쓴다(K11). 사본을 케이스끼리 나누지 않는다(`gate-file` 은 쓰는 명령이다).
- [ ] **Step 4: 통과를 본다 · 이빨** — 새 케이스 ✓. 그리고 `mut.py` 로 새 사본에서 (가) `_R1_REWRITE` 부르는 줄을 지운 `ask_prep_fields` → 「원장 문서는 그 사본 안이다」 또는 「경로가 없다」 ✗ · (나) 새 폴더 대신 `echo "$_ASK_PREP_TPL"` 를 내는 `ask_prep_fields` → 「한 사본에 쓴 것이 …」 ✗ · 변이 없는 사본 실패 0.
- [ ] **Step 5: 같은 결과(설계 §3 조건)** — 두 TMPDIR 꼴로 돌려 라벨 목록이 `before` 와 바이트로 같다(새 케이스 넷만 더해짐). `DEVBREW_DOCREVIEW_*` 환경을 바꾸는 케이스(`length_mark_uses_width`)의 결과가 같은지 따로 적는다. `test_docreview_advice.sh`(같은 준비 이름을 쓰지 않는지) · `test_ledger_wiring.sh` · `test_begin_round_snapshot.sh` · `test_guards_coverage_bidirectional.sh` 실패 0.
- [ ] **Step 6: 커밋** — `test(shared): docreview_ask 의 질문 재료 준비를 한 번 지어 케이스마다 복사한다`(두 파일)를 `B7` 로.
- [ ] **Step 7: 링크 케이스 변이 넷(K11 · AC7)** — `case_gate_file_symlink_refused`(:285–296)가 기대는 제품 자리 `shared/docreview/scripts/docreview_state.py` `cmd_gate_file` 의 `if os.path.islink(path):` 에 같은 글자로 옛 `B0` · 새 `B7` 사본에 걸어 ✗ 집합이 같아야 한다. 명령 `bash shared/tests/test_docreview_ask.sh`.
  - S1 삭제: `    if os.path.islink(path):\n        return fail("gate_file_write_failed", path=path, detail=GATE_FILE_LINK)\n` 를 지움 → 링크 케이스 단언 ✗.
  - S2 추가: 그 `if` 앞에 `    path = os.path.realpath(path)\n` 를 더함 → 「링크가 가리키는 곳에 쓰지 않았다」 등 ✗.
  - S3 반전: `if os.path.islink(path):` → `if not os.path.islink(path):` → ✗(다른 gate-file 케이스도 ✗ — 두 사본 같음).
  - S4 형태: `os.path.islink(path)` → `os.path.islink(path + ".x")` → ✗.
  - 양성 대조: edits 없는 두 사본 실패 0.
  결과를 `$W/mutations-7.md` 에.

### Task 8: ask — ③ 순수 함수 여섯을 python 한 번으로

**Model:** Opus.

**Files:** Modify `shared/tests/fixtures/docreview/cases_ask.sh:8-15,44-65,328-356`

**Interfaces:**
- Produces: `ask_units_ready` — 부모 셸에서 부른다(케이스 함수 첫 줄). 처음 한 번만 python 하나로 여섯 케이스의 출력을 `$_ASK_UNITS/<케이스 이름>` 파일에 쓴다. `_ASK_UNITS` 는 `$_R1_TEMPLATES_OWN/askunits` 이고 `finish` 가 함께 지운다. `$_R1_TEMPLATES_OWN` 이 비었으면 `_ASK_UNITS` 를 비워 두고, 케이스는 지금처럼 자기 python 을 따로 부른다(같은 python 글을 함수 하나로 두고 두 길이 함께 쓴다 — 글을 두 번 적지 않는다). 케이스는 `_ASK_UNITS` 가 있으면 `got="$(cat "$_ASK_UNITS/<이름>")"` 로 읽는다.

- [ ] **Step 1: 고친다** — K12 의 여섯 케이스에서 `python3 -c '…'` 를 빼고 그 python 글을 `ask_units_ready` 의 python 한 덩어리로 옮긴다 — 케이스마다 표준 출력을 따로 모아 파일 하나씩(`contextlib.redirect_stdout` · `io.StringIO`). 한 케이스의 python 이 예외를 내면 그 케이스 파일에만 traceback 을 적고 다음 케이스로 간다(다른 케이스가 함께 붉어지지 않게). `assert_eq` 의 기대값 · 라벨은 바이트 그대로. 출력 끝 개행은 지금 `$( )` 가 떼는 것과 같게 읽는다.
- [ ] **Step 2: 같은 결과** — 두 TMPDIR 꼴로 라벨 목록이 B7 뒤와 바이트로 같다.
- [ ] **Step 3: 고친 확인의 실패를 한 번 본다** — `mut.py` 로 B8 사본에서 `shared/docreview/scripts/docreview_ask.py` 의 `short_warn_line` 출력 머리 「리뷰 경고 」 를 「리뷰 경고  」 로 → 「짧은 경고 줄: 처음 나온 순서 …」 ✗ 이고 다른 다섯 케이스는 ✓. `display_path` 를 늘 입력 그대로 내게 바꾼 사본 → 「보이는 경로: …」 ✗ 만. 변이 없는 사본 실패 0.
- [ ] **Step 4: 커밋** — `test(shared): docreview_ask 의 순수 함수 케이스 여섯을 python 한 번으로 돈다` 를 `B8` 로(Step 3 은 B8 에 건다).

### Task 9: codex — binstub 을 임시 폴더로(AC16)

**Model:** Opus.

**Files:** Modify `shared/tests/test_docreview_codex.sh:51-54`

- [ ] **Step 1: 남길 글자** — `$W/keep-9.txt`: :1–50 · :55 이하 전부(단언 · 끄기 변수 · 주입 경계 · 줄 문법).
- [ ] **Step 2: 고친다(표 A 의 「고침」 그대로)** — `mkdir -p "$TMPD/binstub"` · `ln -sf "$FX/codex-stub.sh" "$TMPD/binstub/codex"` · `trap 'rm -rf "$TMPD"' EXIT` · `export PATH="$TMPD/binstub:$PATH"`. 차례는 지금과 같다(링크 → trap → PATH 앞에).
- [ ] **Step 3: 작업 트리에 쓰지 않는다 — 실패를 먼저 본다(AC16)** — `mut.py`, `env` 에 `PATH=$W/realcodex:<PATH>`, 명령 `bash -c 'chmod a-w shared/tests/fixtures/docreview && bash shared/tests/test_docreview_codex.sh; rc=$?; chmod u+w shared/tests/fixtures/docreview; exit $rc'`. 옛 `B0` 사본: ✗ 가 있거나 `realcodex.log` 에 줄이 생긴다(binstub 을 못 만들어 가짜 codex 를 잃는다). 새 사본: 실패 0 · `realcodex.log` 빈 파일. 고친 HEAD 의 작업 트리에서 파일을 돈 뒤 `git status --porcelain shared/tests/fixtures/docreview` 빈 출력 · `git check-ignore`/`ls-files` 에 `binstub` 0.
- [ ] **Step 4: 변이 넷 + 양성 대조(AC7 · K14)** — 새 사본(`B9`)만, 모두 `env` 의 표지 PATH 아래서. 기대: 러너 성공 경로 단언(「러너: findings 를 docreview keyset…」 등) ✗ 또는 `realcodex.log` 에 줄.
  - V1 삭제: `export PATH="$TMPD/binstub:$PATH"` 줄을 지움.
  - V2 추가: 그 줄 뒤에 `rm -rf "$TMPD/binstub"` 를 더함(겹친 실행의 trap 이 먼저 지운 꼴).
  - V3 반전: `export PATH="$PATH:$TMPD/binstub"`.
  - V4 형태: 링크 이름을 `"$TMPD/binstub/codex-x"` 로.
  - 양성 대조: edits 없는 사본 실패 0 · `realcodex.log` 빈 파일.
  결과를 `$W/mutations-9.md` 에. 실행마다 `realcodex.log` 를 비우고 시작한다.
- [ ] **Step 5: 돈다 · 커밋** — codex(두 TMPDIR 꼴 · 표지 PATH) · `test_codex_copies_agree.sh` · `test_web_kill_switch.sh` · `test_docreview_profile_schema.sh` · `test_copy_of_contract.sh` · `test_no_new_duplication.sh` · `test_guards_coverage_bidirectional.sh` 실패 0. 라벨 목록이 `before` 와 바이트로 같다. `keep.py` rc 0. 커밋 `test(shared): docreview_codex 의 가짜 codex 를 레포 밖 임시 폴더에 둔다` 를 `B9` 로(Step 3 · 4 는 B9 에 건다).

### Task 10: 이력 주석 쓸기(AC11)

**Model:** Sonnet 허락(주석 · 메시지만 덜기). 리뷰는 Opus.

**Files:** Modify — 과제 3–9 가 고친 테스트 파일의 주석 · 실패 메시지 · 섹션 머리만

- [ ] **Step 1: 덜기 전 커밋** — `B10=$(git rev-parse HEAD)`.
- [ ] **Step 2: 훑는다** — 4b-2 계획 과제 20 과 같은 꼴 목록(`Task [0-9]` · `계획 Q[0-9]` · `PR [0-9]` · `[fix [0-9]]` · `(지휘자 수리` · `재조준` · `쉬운 말 출력 PR` 등)으로 줄을 `$W/history.tsv` 에 적고 줄마다 가른다. 던다: 이력 조각(예: round_gate_split :5 「(Task 2d · Park P4 · 사용자 결정)」 · :8 「엔진 코드는 이 태스크에서 바뀌지 않는다」 · :120 「쉬운 말 출력 PR 2 (계획 Q2)」 · profiles :59 「(Task 3c R35)」 의 꼬리표). 둔다: 요구 앵커(AC · § · 설계 번호) · 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장 · `# guards:` · `# Ruling:` · 단언 대상 글자 · 남길 글자(`keep-*.txt` — B6 · ⑥ · ⑦ 의 둠 줄).
- [ ] **Step 3: 주석 · 메시지만 바뀌었다** — 셸 파일을 `bash -n` 으로 통과시키고 `git diff "$B10"` 의 hunk 가 모두 `#` 주석 줄이거나 `ok` · `no` · `assert_*` 의 마지막(메시지) 인자뿐임을 보고에 싣는다. `keep.py "$B10" HEAD` rc 0.
- [ ] **Step 4: 돈다 · 커밋** — 고친 파일 실패 0 · 라벨이 덜기 전과 메시지 글만 다르다. `test(shared): 정리한 문서 리뷰 테스트에서 이력 주석을 덜어 낸다`. 후보가 없던 파일은 「없음」.

### Task 11: 마무리 — 뒤 시간 · 기본 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** Step 1 Sonnet 허락 · 나머지 Opus · 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` — 리뷰 후속이 있을 때만) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 뒤 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/after-times.tsv"`(codex 는 표지 PATH 아래). 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로. 표의 어림: gate_plain ≈0 · round_gate_split ≈0 · advice_procedure 0 · profiles 약 −1.2(−0.2 · −1) · ask 약 −2.4(−1.9 · −0.5) · codex 0. 줄어야 할 파일(profiles · ask)에서 뒤가 앞보다 작지 않거나, 다른 파일에서 뒤가 1초 넘게 크면 까닭(부하 · 흔들림 · 겹침)을 적어 지휘자에게 알린다.
- [ ] **Step 2: 기본 TMPDIR 한 바퀴(K17)** — 고친 테스트 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돈다(값이 링크 꼴인지 먼저 적는다). 실패 0. 붉으면 그 파일 · 단언을 적고 고친다.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄씩(표의 「기대는 곳」 칸과 견준다). 지움을 막는 문서: 지운 파일이 없다(`git diff --name-only --diff-filter=D origin/main...HEAD` 0). 실행 · 목록 요구: 고친 파일 이름마다 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 로 부르는 쪽을 찾아 돈다. `# guards:`: `test_guards_coverage_bidirectional.sh`. 실패 원장(`codex-blessed-red.txt`) 등재 0. 부재 락 코퍼스: `test_presence_corpus_behavior.sh` · `test_no_new_duplication.sh`. begin-round 하한: `test_begin_round_snapshot.sh` 의 셈이 그대로(80). r1 템플릿 계약: `cases.sh` 가 바뀌지 않았다. `receivers.txt` 를 하나씩 돌려 실패 0 — AC10 의 다섯을 표에 따로 싣는다. 실패가 있으면 `B0` 사본에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC9 · AC12 · AC14 · AC16)** — `git diff --name-only origin/main...HEAD` 가 「파일 표」 의 것 · 이 계획 · 설계문서뿐이다. 금지 목록(Global Constraints)이 없다. `docs/removed-tests.md` 의 diff 는 더한 줄(E1–E5)뿐이다. 고친 셸 테스트 100755 · `cases_ask.sh` 100644. codex 가 작업 트리에 쓰지 않는다(과제 9 Step 3 의 결과). tests · docs 만 바뀌어 판 올림이 없다는 판단을 한 줄로.
- [ ] **Step 5: push** — `git push origin feature/test-prune-shared-docreview`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 밖 `$W/ac-report.md` 에 쓴다.
- [ ] **Step 7: 미룸** — 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 `## 미룸` 표에 한 줄씩 더한다(K8 은 과제 6 이 올렸다). 커밋 `docs(spec): E4 PR 6b 의 미룸 줄을 맞춘다`(바꿀 것이 없으면 건너뛴다) · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다.
  - 승인 표 — `table-pr6b-final.md` 를 그대로(머리 세 절 + 3절 + 가로지르는 절).
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-12-05 · PR 6b」 와 사용자 답 넷.
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 세션 담당자 · 둘 다 Opus). 갈린 행 ⑥ · ⑦ · B3–B6 은 A · B 원문 그대로, 정해진 쪽 표시.
  - 줄이지 않은 줄 — `rulings.md`(파일 · 줄 · 옛 리터럴 · 표의 낱말 · 까닭) — 사용자에게 보일 목록.
  - 시간 앞뒤 — `times.md`. 물기 · 절반 변이 표 — `reduce-*.tsv.bite` 합계와 증인의 「나머지만 지운 사본 통과」 줄. 변이 표 — `mutations-6.md` · `-7.md` · `-9.md`. 받는 쪽이 잡는지(과제 3 Step 7 · 4 Step 6 · 6 Step 7). 기본 TMPDIR 한 바퀴.
  - §5 점검 표 · `docs/removed-tests.md` 에 더한 줄(E1–E5) · AC15 「없음 — 표 A 가 든 하나(procedure_paths §3 · §4)는 B4 「둔다」 로 줄이지 않았다」.
  - 겹침 — PR 6a · 6c(같은 테스트 파일 없음 · `docs/removed-tests.md` · 설계문서 끝 줄) · #384(PR 4b-2) · #383 · #367 · #374 · #379 — 과제 1 Step 3 의 결과.
  - 설계에 없던 결정(K 표)과 K3 의 확정 결과(넓힌 낱말 · 줄이지 않은 줄).
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 번호를 주면 `docs/removed-tests.md` 의 E1–E5 줄 끝 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다` · push). 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr6b-final.md`) · `table-pr6-a.md` 3절(「A 와 같다」 칸의 글) · 이 계획의 `## AC 가르기` · `## 설계에 없던 결정` · `## 지운 것 기록 줄` · `$W/rulings.md`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC7 은 보안처럼 다룬 세 자리의 변이 넷 · 양성 대조 결과가 있는지와, 지우거나 줄인 단언 가운데 보안 갈래가 없는지. AC8 은 E1–E5 가 머리 꼴대로 있고 :156 줄이 잃은 꼬리를 적었는지 · 줄임 · 구조 고침에 기록 줄이 없는 것이 맞는지 · PR 번호 칸. AC9 는 「해당 없음」 이 맞는지, AC15 는 「없음」 이 맞는지, AC16 은 과제 9 Step 3 의 옛 · 새 결과. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 — 새 파일 없음 · 준비 한 번 짓기는 있는 `cases.sh` 의 `_R1_REWRITE` · 템플릿 정리 길 위에 얹었는가 · 시간은 대상 파일만 공유 잠금 아래 · 기준은 `docs/testing.md` 그대로.
- 끝에서 끝을 따로 물어라: 「둠」 행이 바이트 그대로인가(`keep-*.txt` · `git diff "$B0" -- 'shared/tests/*'`) · 줄인 단언마다 두 열쇠를 담고 절반 변이 둘이 ✗ 인가 · 수 단언(`grep -cF = 1`)이 녹색인가 · 부재 단언(:159 · :82 · OLDRULE)의 짝이 서는가 · `# Ruling:` 줄이 옛 글자 그대로인가 · profiles 의 `chk` 가 프로필마다 맞는 캐시를 읽는가(M2) · DD `chk` 가 m1–m4 의 양성 대조로 남는가 · ask 사본이 케이스마다 새 폴더이고 경로를 다시 적는가 · 새 케이스(K10)가 실패를 먼저 보였는가 · ③ 여섯의 기대값 · 라벨이 그대로인가 · codex 가 표지 PATH 아래서 진짜 codex 를 부르지 않는가.
- **과제 사이 이음매를 따로 물어라:** 과제 7 의 템플릿과 과제 8 의 `_ASK_UNITS` 가 같은 `$_R1_TEMPLATES_OWN` 아래에서 이름이 부딪치지 않는가 · `finish` 뒤 남는 임시 폴더가 없는가 · 과제 10 의 쓸기가 과제 3–9 의 단언 · 라벨 · `# Ruling:` · 물기 대조가 기대는 글자를 바꾸지 않았는가 · 과제 1 의 합침 뒤 `docs/removed-tests.md` 와 설계문서 끝 줄의 차례.
- **TMPDIR 링크 꼴을 따로 물어라:** 고친 테스트가 기본 값(`getconf DARWIN_USER_TEMP_DIR`)에서도 도는가 — 과제 11 Step 2 의 결과를 근거로. ask 사본의 경로 다시 적기가 `/var` ↔ `/private/var` 꼴 차이로 어긋나지 않는가(`_R1_REWRITE` 는 원장 `doc` 이 원본 폴더 글자로 시작할 때만 바꾼다).
- 계획이 정한 낱말 · 열쇠(K1 · K3) · 증인 규칙(K2) · 계획이 쓴 케이스(K10) · 계획이 정한 변이(과제 6 Step 6 · 7 Step 4 · 7 · 8 Step 3 · 9 Step 4)는 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 도우미 — 복사본끼리 상태를 나누지 않고 원본 경로가 남지 않는다 | 과제 7 Step 1–4 — `case_ask_prep_copy_isolated`(K10) · 실패를 먼저 보고 변이 둘로 이빨을 본다. profiles 의 캐시(과제 6)는 상태를 쓰지 않는 읽기라 같은 케이스 대신 변이 M2 와 DD 양성 대조로 본다 |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 합친 다섯(E1–E5)은 받는 쪽이 잡는지 한 번씩(과제 3 Step 7 · 4 Step 6 · 6 Step 7). 보안처럼 다룬 세 자리는 변이 넷 · 양성 대조(과제 6 Step 6 · 7 Step 7 · 9 Step 4). 줄인 확인은 물기 · 절반 변이(과제 3 · 4 · 5) |

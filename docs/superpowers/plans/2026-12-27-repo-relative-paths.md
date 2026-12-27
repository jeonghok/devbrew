# 커밋된 옛 전체 경로 바꾸기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `docs/` 의 옛 기록에 남은 전체 경로를 레포 기준 경로나 `~/` 로 바꾸고, 첫째 PR 의 리뷰가 남긴 안내 글의 빈틈 둘을 고친다(설계의 PR 2).

**Architecture:** 안내 글 둘은 플러그인의 글만 고친다. 옛 경로는 한 번 쓰고 버리는 스크립트로 한꺼번에 바꾸고, 다른 방법으로 짠 확인 스크립트가 바꾸기 전과 뒤의 트리 전체를 견준다. 확인이 틀린 바꾸기를 잡는지는 일부러 망가뜨려 본다. 두 스크립트는 레포에 넣지 않는다.

**Tech Stack:** Markdown · bash 3.2 · Python 3 표준 라이브러리

**Spec:** `docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md` — 이 계획은 `## PR 2 — 옛것 바꾸기`(`### 함께 고치는 안내 글 둘` 포함)만 맡는다. 맡은 AC 는 AC3 · AC4 · AC7 · AC8 이고, AC5 는 이 PR 이 어기지 않는지 본다. AC1 · AC2 · AC6 은 첫째 PR(#577)에서 끝났다.

## 이름으로 적은 자리

| 이름 | 무엇 | 얻는 곳 |
|---|---|---|
| `SD` | 설치된 spec-distill 플러그인 폴더 | 리더가 보낸 글의 스크립트 경로(`/scripts/` 앞까지) |
| `TMPDIR` | 이 일의 스크립트와 트리 사본을 두는 폴더 | 리더가 보낸 글의 `TMPDIR=` 값 |
| `TT` | 테스트가 쓰는 임시 폴더 | `mktemp -d /private/tmp/e3-pr2.XXXXXX` 를 한 번 돌려 나온 경로. git 저장소 밖이어야 한다 — 안이면 「git 밖」 을 시험하는 테스트가 이 변경과 무관하게 실패한다. 다 쓰면 그 경로를 글자로 적어 지운다 |
| `REPORT` | 보고 폴더 | 리더가 보낸 글의 결과 파일이 있는 폴더. 없으면 `python3 "$SD"/scripts/conductor_ledger.py resource-dir --roadmap docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md --kind report --name E3` 의 첫 줄(종료 코드 0 일 때만) |

`<실제 이름>` 은 옛 경로에 든 사용자 이름이다. 이 컴퓨터에서는 `basename ~` 의 값이고, 스크립트는 그 값을 스스로 구한다. 계획 · 커밋 글 · 보고에는 적지 않는다.

명령은 모두 레포 루트에서 돌린다. 셸을 새로 열 때마다 위 이름을 다시 정한다.

## Global Constraints

- 바꾸는 것: `docs/archive/` · `docs/superpowers/` 의 옛 기록, `plugins/spec-distill/` 의 `references/brief-handoff.md` · `references/conducting-manual.md` · `skills/intent-sync/SKILL.md` · `CHANGELOG.md` · `tests/test_review_handoff_order.sh`.
- 옛 기록은 경로만 바꾸고 다른 글자와 줄 수는 그대로 둔다. `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/` 의 `E5.said.md` · `R5.said.md` 는 바꾸지 않는다(말 `U-49f95ded` 가 한 줄씩).
- LICENSE · 플러그인 정보의 만든 사람 이름과 테스트의 `/Users/x` 같은 예시는 그대로 둔다.
- 옛 기록을 바꾸는 커밋에는 그것만 싣는다. 안내 글 · 계획 · 지휘 기록은 따로 커밋한다.
- `plugin.json` 의 판을 고치지 않고 CHANGELOG 의 `## [Unreleased]` 에만 적는다. 머지 때 올릴 판은 spec-distill patch 다.
- 전체 경로를 막는 검사와, 문구의 글자를 확인하는 새 테스트를 더하지 않는다. 이 계획의 스크립트는 `"$TMPDIR"` 에만 둔다.
- 테스트는 고친 파일을 덮는 것만, 넷까지 함께, 1분 부하가 25 아래일 때 돌린다. 전체 테스트는 이 계획에 없다. 리더가 머지 준비 때 한 번 돌린다. 실행 skill 이 끝에 전체 테스트를 요구하면 Task 2 · 3 의 목록으로 갈음하고 그렇게 보고한다.
- 커밋 글은 한국어이고, 끝에 `Spec: docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md` 와 실행하는 세션이 안내받은 줄을 붙인다. 커밋은 파일이나 폴더를 이름으로 대서 한다. push 와 PR 은 하지 않는다.

## Review Focus

- 한 줄에 경로가 여럿이거나 두 꼴이 함께 있다 — 모두 바뀌어야 한다(Task 3 Step 1 의 예시).
- 작업 폴더가 겹치거나 뒤에 `/` 만 남는다 — 마지막 작업 폴더만 남고 `/` 는 그대로여야 한다(Task 3 Step 1 의 예시).
- 줄 가름처럼 보이는 글자(U+2028)나 BOM 이 든 기록이 있다 — 바이트가 그대로여야 한다(Task 3 Step 1 의 예시).
- 실제 기록을 읽는 테스트나 기록끼리 글자를 견주는 검사가 깨진다 — 결과가 전과 같아야 한다(Task 3 Step 6 · 7).
- 다시 잰 뒤 main 에 새 전체 경로나 처음 보는 꼴(경로 바로 뒤의 문장 부호 등)이 들어온다 — 조용히 넘어가지 않고 확인이 그 줄을 틀린 곳으로 내야 한다(Task 4 Step 2).

## 미리 해 본 것과 걸리는 테스트

2026-12-27 에 main `59cac81f7` 을 합친 이 브랜치의 사본에서 해 봤다.

- 전체 경로 2,260곳, 섞인 꼴 29곳이 파일 203개에 있다. 스크립트가 201개 파일의 2,125줄을 바꿨고, 확인은 틀린 곳 0 · 예외 두 줄이다. Task 3 Step 4 의 망가뜨리기 아홉 가지를 모두 잡았다.
- **설계와 다른 것 하나.** 설계가 고치기로 한 `test_verdict_vocabulary.sh` 의 주석은 이미 없다(`aaf2d0cc1` 이 지웠다). `docs/` 밖에는 바꿀 곳이 없고, 설계의 표에 없는 꼴도 없다.
- 기록끼리 글자를 견주는 검사(`check_brief.py gate` · `check_verbatim_coverage.py`)를 바뀌는 묶음마다 56번 돌렸다. 바꾸기 전과 뒤의 출력과 종료 코드가 모두 같다. 하신 말 파일 전부를 `parse_file` 로 읽은 결과도 같다. 바뀌는 파일의 해시를 적어 둔 곳은 없다. 설계가 계획으로 미룬 「원자료 사본」 확인은 이것으로 끝났다.
- 바뀌는 기록을 읽는 테스트는 그 파일들의 읽기 권한을 뺀 사본에서 찾았다: `test_model_routing_docs.py` · `test_review_hook_removed.py` · `test_roadmap_render.py` · `test_roadmap_status.sh` · `test_conducting_lock_targets.sh`. 이 가운데 옛 로드맵 자료를 바이트로 견주는 것은 `test_roadmap_render.py` 와 `test_roadmap_status.sh` 다. 레포를 훑거나 `docs/superpowers` 를 말하는 테스트를 골라 돌린 것이라 모든 테스트를 돌린 것은 아니다. 나머지는 리더의 전체 테스트가 본다. 읽기 권한을 되돌린 사본에서 이 다섯은 모두 통과했다.
- 안내 글을 고치면 실패하는 테스트는 `test_review_handoff_order.sh` 하나다. 「공통 지시」 를 세 문장과 등호로 견준다. Task 2 가 맞춘다. 그렇게 맞춘 사본에서 Task 2 의 목록은 모두 통과했다.
- 글자 수(20,000자 지침, 막는 검사는 없다): `brief-handoff.md` 4,369 → 5,440, `conducting-manual.md` 18,317 → 18,370, `intent-sync/SKILL.md` 20,187 → 20,355. 마지막 것은 이미 지침을 넘어 있어서, 규칙 글을 싣지 않고 `brief-handoff.md` 의 불릿을 가리킨다. 줄 수는 `brief-handoff.md` 만 한 줄 는다(`intent-sync/SKILL.md` 의 상한 500줄에 걸리지 않는다).
- `plugins/spec-distill/tests/evals` 에는 고치는 파일을 지키는 케이스가 없다.
- 열린 PR #574 · #580 은 전체 경로를 새로 넣지 않고 바뀔 기록과도 겹치지 않는다. #580 은 spec-distill 을 고치므로 CHANGELOG 의 `## [Unreleased]` 가 겹칠 수 있다. 뒤에 머지하는 쪽이 푼다.

---

### Task 1: 설계가 근거로 든 자리 다시 확인

**Files:** 없음(읽기만 한다. 커밋도 없다)

- [ ] **Step 1: 바꿀 곳을 다시 센다**

```bash
N="$(basename ~)"
git grep -hoIE "/Users/$N" | wc -l
git grep -hoIE -e "-Users-$N" | wc -l
git grep -lIE "/Users/$N|-Users-$N" | wc -l
git grep -lIE "/Users/$N|-Users-$N" -- ':!docs'
git grep -nIE "/Users/$N|-Users-$N" -- 'docs/superpowers/roadmaps/*.said.md' | cut -d: -f1
```

Expected: 2260 · 29 · 203, `docs/` 밖은 없음, 마지막은 `E5.said.md` 와 `R5.said.md` 한 줄씩. 수가 늘거나 줄었으면 어느 커밋 때문인지 적고 이어 간다. `docs/` 밖에 나오거나 하신 말 파일이 둘이 아니면 멈춰 리더에게 보고한다.

- [ ] **Step 2: 안내 글 둘의 고칠 자리가 그대로인지 본다**

```bash
P=plugins/spec-distill
grep -c '^## 공통 지시$' $P/references/brief-handoff.md
tail -1 $P/references/brief-handoff.md
grep -cF '추천 수락은 사용자가 고른 모델 문장이다. 이 갈래의 줄은' $P/skills/intent-sync/SKILL.md
grep -cF -e '--kind report --name <에픽> 으로 얻고, 없으면 실행하는' $P/references/conducting-manual.md
grep -cF 'brief-handoff.md 의 ## 공통 지시 절을 읽고' $P/skills/context-build/references/finishing.md
grep -cF '["쓸 것: %s"' $P/scripts/start_bundle.py
```

Expected: 1, `- brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.`, 1, 1, 1, 1. 다르면 멈춰 보고한다.

### Task 2: 함께 고치는 안내 글 둘 (AC7 · AC8)

**Files:**
- Modify: `plugins/spec-distill/references/brief-handoff.md`(「공통 지시」 끝) · `plugins/spec-distill/skills/intent-sync/SKILL.md`(「다른 다음 단계(둘째 질문)」) · `plugins/spec-distill/references/conducting-manual.md`(5번 「계획 · 구현」)
- Modify: `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_review_handoff_order.sh`

- [ ] **Step 1: 「공통 지시」 를 보는 확인을 넷으로 맞춘다**

`assert_eq "$GOT_CM" "$(cat "$TMP/want_cm.txt")" …` 한 줄을 아래 둘로 바꾼다. 앞의 세 문장은 전처럼 글자까지 보고, 넷째는 수만 본다.

```bash
    assert_eq "$(printf '%s\n' "$GOT_CM" | sed -n '1,3p')" "$(cat "$TMP/want_cm.txt")" "F4 AC3: 공통 지시 절이 세 문장으로 시작한다"
    assert_eq "$(printf '%s\n' "$GOT_CM" | grep -c .)" "4" "F4 AC3: 공통 지시 절의 문장은 넷이다(넷째는 계획 문서의 경로 규칙이다)"
```

- [ ] **Step 2: 실패하는지 본다**

Run: `bash plugins/spec-distill/tests/test_review_handoff_order.sh 2>&1 | grep '✗'`
Expected: 「공통 지시 절의 문장은 넷이다」 한 줄만 나온다.

- [ ] **Step 3: 세 자리의 글을 고친다**

`brief-handoff.md` 의 「공통 지시」 맨 끝에 불릿 하나를 더한다. 같은 파일 「brainstorming 지시」 의 규칙과 같은 글이고, 플러그인 폴더를 얻는 문장만 다르다 — 의도 맞추기가 넘기는 글에는 플러그인 경로가 없을 수 있다.

```text
- superpowers:writing-plans 로 계획을 쓰면 경로를 이렇게 적는다. 계획 문서는 커밋되므로 계획에 홈 폴더부터 적은 전체 경로를 적지 않는다. 계획에 적는 명령 줄도 같고, 전체 경로는 셸에서 실제로 치는 명령에만 쓴다. 폴더 이름에 섞인 사용자 이름(전체 경로의 / 를 - 로 바꾼 꼴)도 적지 않고 자리표나 실행할 때 구하는 이름을 쓴다. 작업 트리 안의 파일은 레포 루트 기준 경로로 적는다. spec-distill 의 스크립트는 "$SD"/scripts/… 로 적고, SD 가 설치된 spec-distill 플러그인 폴더라는 것을 계획 앞머리에 한 번 적는다($SD 는 채울 자리표가 아니라 계획에 그대로 남는 글자다). 스위트 잠금 · 보고 폴더처럼 돌릴 때 정해지는 자리는 값 대신 이름으로 적는다(예: 보낸 글의 스위트 잠금 경로). 로드맵이 없는 일이면 공유 잠금이 없으니 잠금을 적지 않고, 전체 스위트는 잠금 없이 그대로 돌린다. 이름으로 적은 자리를 어디서 얻는지도 계획 앞머리에 적는다 — 리더가 보낸 글이 있으면 그 글에서 얻는다. 그 글이 없거나 거기에 없으면 이렇게 얻는다: 플러그인 폴더는 넘긴 글이 플러그인 절대경로를 알려 줬으면 그 경로이고, 아니면 설정 폴더(CLAUDE_CONFIG_DIR, 없으면 ~/.claude)의 plugins/installed_plugins.json 에서 spec-distill 의 installPath 를 보고, 쓸 스크립트가 그 폴더에 있는지 확인한다. 잠금은 로드맵이 있을 때 python3 "$SD"/scripts/conductor_ledger.py suite-lock --roadmap 에 로드맵 경로를 붙여 돌린 첫 줄이고, 로드맵이 있는데 얻지 못하면 전체 스위트를 돌리지 않는다. 보고 폴더는 로드맵이 있으면 같은 스크립트의 resource-dir 에 --roadmap 로드맵 경로 · --kind report · --name 에픽 번호를 붙여 얻고, 없으면 실행하는 담당자가 git 이 추적하지 않는 자리로 정한다. 두 명령 모두 종료 코드 0 으로 끝났을 때만 첫 줄을 쓴다(실패하면 그 자리에 사유가 나온다).
```

`intent-sync/SKILL.md` 의 `추천 수락은 사용자가 고른 모델 문장이다.` 와 `이 갈래의 줄은` 사이에 넣는다.

```text
그 단계가 `superpowers:writing-plans` 면 `${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md` 의 `## 공통 지시` 에서 「superpowers:writing-plans 로 계획을 쓰면」 으로 시작하는 불릿도 읽어 글자 그대로 싣는다.
```

`conducting-manual.md` 의 `--kind report --name <에픽> 으로 얻고, 없으면` 을 이렇게 바꾼다.

```text
--kind report --name <에픽> 으로 얻고(team 형식 로드맵이면 이 명령 대신 시작 묶음이 「쓸 것」 으로 낸 결과 파일에 보고한다), 없으면
```

- [ ] **Step 4: CHANGELOG 에 적는다**

`# Changelog` 아래에 넣는다. `## [Unreleased]` 가 이미 있으면 그 절의 `### Fixed` 에 줄만 더한다.

```markdown
## [Unreleased]

### Fixed
- **설계를 건너뛰고 바로 계획을 쓰는 길에도 계획의 경로 규칙이 전해진다** — 컨텍스트 쌓기나 의도 맞추기에서 다음 단계로 계획 쓰기를 고르면 규칙이 전해지지 않아, 계획에 이 컴퓨터의 전체 경로가 들어갈 수 있었다.
- **리더 없이 team 형식 로드맵을 진행할 때의 보고 자리** — 손 절차가 옛 형식의 보고 폴더만 안내했다. 이제 시작 묶음이 「쓸 것」 으로 낸 결과 파일에 보고하라고 적는다.
```

- [ ] **Step 5: 두 절의 규칙이 같은 글인지 본다**

```bash
python3 -I - <<'EOF'
from pathlib import Path
rules = [l[l.index("계획 문서는 커밋되므로"):] for l in Path("plugins/spec-distill/references/brief-handoff.md").read_text(encoding="utf-8").split("\n") if "계획 문서는 커밋되므로" in l]
cut = lambda s: (s[:s.index("플러그인 폴더는 넘")], s[s.index(" 잠금은 로드맵이"):])
print(len(rules), cut(rules[0]) == cut(rules[1]))
EOF
```

Expected: `2 True`. 그다음 고친 세 자리를 읽어 앞뒤 문장과 이어지는지 본다.

- [ ] **Step 6: 고친 글을 덮는 테스트를 돌린다**

`"$TMPDIR"/tests.sh` 를 만든다. Task 3 도 쓴다.

```bash
# tests.sh <목록 파일> — 레포 루트에서 넷씩 함께 돌린다. 줄마다 `<종료 코드> <파일>`, 실패면 출력의 끝을 잇는다
export PYTHONDONTWRITEBYTECODE=1 TT
one() {
  local d rc
  until sysctl -n vm.loadavg | awk '{exit !($2 < 25)}'; do sleep 5; done
  d="$(mktemp -d "$TT/t.XXXXXX")" || { echo "임시 폴더 없음 $1"; return 0; }
  case "$1" in
    *.py) TMPDIR="$d/" python3 tools/suite/run_unittest_dir.py "${1%/*}" "${1##*/}" ;;
    *) TMPDIR="$d/" bash "$1" ;;
  esac > "$d.out" 2>&1 < /dev/null
  rc=$?
  { echo "$rc $1"; [ "$rc" = 0 ] || tail -20 "$d.out"; } > "$d.sum"
  cat "$d.sum"
}
export -f one
xargs -n 1 -P 4 bash -c 'one "$0"' < "$1"
```

아래 목록을 `"$TMPDIR"/list-2.txt` 에 한 줄에 하나씩 적고 `TT="$TT" bash "$TMPDIR"/tests.sh "$TMPDIR"/list-2.txt` 로 돌린다. 한 번에 다 돌리지 않고 배경으로 띄워 결과를 기다려도 된다.

```text
plugins/quality-gates/tests/test_governance_no_capability_caps.sh
plugins/quality-gates/tests/test_heredoc_nonce.sh
plugins/quality-gates/tests/test_law2_prose.sh
plugins/spec-distill/tests/test_brief_review_entry.sh
plugins/spec-distill/tests/test_compression_adopters.sh
plugins/spec-distill/tests/test_conducting_interview_stage.sh
plugins/spec-distill/tests/test_conducting_loop.sh
plugins/spec-distill/tests/test_conducting_reference.sh
plugins/spec-distill/tests/test_conductor_toc.py
plugins/spec-distill/tests/test_context_worktree_entry.sh
plugins/spec-distill/tests/test_decompose_surface.sh
plugins/spec-distill/tests/test_deferrals_reference.py
plugins/spec-distill/tests/test_distortion_devices.sh
plugins/spec-distill/tests/test_end_gates.sh
plugins/spec-distill/tests/test_entry_guidance.sh
plugins/spec-distill/tests/test_epic_briefing_wiring.sh
plugins/spec-distill/tests/test_epic_conductor_skill.sh
plugins/spec-distill/tests/test_finish_commit_roadmap.sh
plugins/spec-distill/tests/test_framing_raw_source.sh
plugins/spec-distill/tests/test_handover_repairs.sh
plugins/spec-distill/tests/test_intent_sync_blocks.sh
plugins/spec-distill/tests/test_intent_sync_wrap.sh
plugins/spec-distill/tests/test_interview_raw_source_entry.sh
plugins/spec-distill/tests/test_model_routing_docs.py
plugins/spec-distill/tests/test_next_session_command.sh
plugins/spec-distill/tests/test_no_wall_clock.sh
plugins/spec-distill/tests/test_plain_gate_templates.sh
plugins/spec-distill/tests/test_proceed_gate_adopters.sh
plugins/spec-distill/tests/test_qg_review_reference.sh
plugins/spec-distill/tests/test_repo_literals.sh
plugins/spec-distill/tests/test_request_framing_entry.sh
plugins/spec-distill/tests/test_request_framing_open.sh
plugins/spec-distill/tests/test_rereview_cap_consistency.sh
plugins/spec-distill/tests/test_review_handoff_order.sh
plugins/spec-distill/tests/test_seed_at_path_handoff.sh
plugins/spec-distill/tests/test_single_roadmap_reference.py
plugins/spec-distill/tests/test_stage_prose_trim.sh
plugins/spec-distill/tests/test_stage_read_budget.sh
plugins/spec-distill/tests/test_stage_split.sh
plugins/spec-distill/tests/test_stage_words.sh
plugins/spec-distill/tests/test_stale_terms.sh
plugins/spec-distill/tests/test_state_dir_writes.sh
plugins/spec-distill/tests/test_web_kill_switch.sh
shared/tests/test_agent_input_slots.sh
shared/tests/test_changelog_integrity.sh
shared/tests/test_cost_disclosure.sh
shared/tests/test_dispatch_disposition.sh
shared/tests/test_dispatch_name_defined.sh
shared/tests/test_docreview_copy_set.sh
shared/tests/test_entry_dep_needs.sh
shared/tests/test_invocation_surface.sh
shared/tests/test_model_tier_sites.sh
shared/tests/test_plugin_root_no_cwd_fallback.sh
shared/tests/test_presence_corpus_behavior.sh
shared/tests/test_skill_body_no_positional_tokens.sh
shared/tests/test_skill_cost_class_place.sh
shared/tests/test_skill_reference_pointers.sh
shared/tests/test_writer_trust_notice.sh
tools/release/test_changelog.py
```

Expected: 모든 줄이 `0 ` 으로 시작한다. 실패가 나오면 이 과제의 커밋 전 사본에서도 실패하는지 보고 가른다.

- [ ] **Step 7: 커밋한다**

```bash
P=plugins/spec-distill
git commit -m "fix(spec-distill): 설계를 건너뛴 계획 길과 team 형식 보고 자리의 안내를 채운다" -- \
  "$P"/references/brief-handoff.md "$P"/references/conducting-manual.md "$P"/skills/intent-sync/SKILL.md "$P"/tests/test_review_handoff_order.sh "$P"/CHANGELOG.md
```

### Task 3: 옛 경로 바꾸기 (AC3 · AC4 · AC5)

**Files:**
- Modify: `docs/archive/` · `docs/superpowers/` 의 기록 201개(스크립트가 고른다)

**Interfaces:**
- Consumes: `"$TMPDIR"/tests.sh`(Task 2).
- Produces: `"$TMPDIR"` 의 `convert.py <레포 루트>`(작업 폴더의 추적 파일을 바꾼다), `verify.py <옛 트리> <새 트리>`(틀린 곳이 있으면 종료 코드 1), `trees.sh <옛 커밋이나 트리> <새 커밋이나 트리>`(두 트리를 풀어 `verify.py` 를 돌린다). Task 4 가 다시 쓴다.

- [ ] **Step 1: 설계의 표를 예시로 적은 시험을 쓴다**

`"$TMPDIR"/sample.py`:

```python
import subprocess, sys, tempfile
from pathlib import Path
N = Path.home().name; H = "/Users/" + N; D = H + "/Downloads/devbrew"; W = "/.claude/worktrees/"
CASES = [
    (D + W + "a/docs/x.md:12", "docs/x.md:12"),
    (D + W + "a" + W + "b/docs/x.md", "docs/x.md"),
    (D + W + "a" + W + "b", ".claude/worktrees/b"),
    ("`" + D + W + "a/` 아래", "`.claude/worktrees/a/` 아래"),
    (D + "/README.md", "README.md"),
    ("cd " + D + " && ls", "cd <레포 루트> && ls"),
    (D + "-old/x", "~/Downloads/devbrew-old/x"),
    ("file://" + H + "/.config/a", "file://~/.config/a"),
    (H, "~"),
    (H + "/.claude/projects/-Users-" + N + "-Downloads-devbrew/m.md " + D + "/a", "~/.claude/projects/-Users-<이름>-Downloads-devbrew/m.md a"),
    ("/Users/x/Downloads/devbrew/a", "/Users/x/Downloads/devbrew/a"),
    ("\ufeff빈칸  둘\u2028" + D + "/a", "\ufeff빈칸  둘\u2028a"),
]
t = Path(tempfile.mkdtemp())
subprocess.run(["git", "init", "-q", str(t)], check=True)
(t / "s.md").write_bytes("\n".join(a for a, _ in CASES).encode())
subprocess.run(["git", "-C", str(t), "add", "s.md"], check=True)
subprocess.run([sys.executable, "-I", str(Path(__file__).with_name("convert.py")), str(t)], check=True)
got = (t / "s.md").read_bytes().decode().split("\n")
bad = [(w, g) for (_, w), g in zip(CASES, got) if w != g]
print("예시", len(CASES), "· 틀린 것", bad)
sys.exit(bool(bad) or len(got) != len(CASES))
```

Run: `python3 -I "$TMPDIR"/sample.py`
Expected: `convert.py` 가 없어 실패한다.

- [ ] **Step 2: 바꾸는 스크립트를 쓰고 예시를 통과시킨다**

`"$TMPDIR"/convert.py` — 설계의 표를 위에서부터 한 줄씩, 마지막에 섞인 꼴. 바이트로 바꾼다.

```python
import re, subprocess, sys
from pathlib import Path
root, name = Path(sys.argv[1]), Path.home().name.encode()
KEEP = {"docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/%s.said.md" % e for e in ("E5", "R5")}
H = b"/Users/" + re.escape(name)
D = H + rb"/Downloads/devbrew"
W = rb"/\.claude/worktrees/[A-Za-z0-9._+-]+"
F = rb"(?=[A-Za-z0-9._])"          # 뒤에 파일 이름이 이어진다
END = rb"(?![A-Za-z0-9._+-])"      # 이름이 여기서 끝난다
STEPS = (
    (D + rb"(?:" + W + rb")+/" + F, b""),
    (D + rb"(?:" + W + rb")*/(\.claude/worktrees/[A-Za-z0-9._+-]+)", rb"\1"),
    (D + rb"/" + F, b""),
    (D + END, "<레포 루트>".encode()),
    (H + rb"/", b"~/"),
    (H + END, b"~"),
    (rb"-Users-" + re.escape(name), "-Users-<이름>".encode()),
)
n = 0
for rel in subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout.decode().split("\0")[:-1]:
    p = root / rel
    if rel in KEEP or p.is_symlink() or not p.is_file():
        continue
    old = new = p.read_bytes()
    if b"\0" in old:
        continue
    for pat, to in STEPS:
        new = re.sub(pat, to, new)
    if new != old:
        p.write_bytes(new); n += 1
print("바꾼 파일", n)
```

Run: `python3 -I "$TMPDIR"/sample.py`
Expected: `예시 12 · 틀린 것 []`

- [ ] **Step 3: 확인하는 스크립트를 따로 쓴다**

`"$TMPDIR"/verify.py` — `convert.py` 의 정규식을 가져다 쓰지 않는다. 옛 줄의 경로를 `/` 로 쪼개 바뀐 줄을 새로 계산하고 실제 새 줄과 글자까지 견준다. 레포의 모든 파일을 보므로 LICENSE 나 테스트의 예시가 바뀌어도 걸린다(AC5).

```python
import os, sys
from pathlib import Path
old, new, name = Path(sys.argv[1]), Path(sys.argv[2]), Path.home().name
HOME, MIX = "/Users/" + name, "-Users-" + name
KEEP = {"docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/%s.said.md" % e for e in ("E5", "R5")}
STOP = set(" \t`\"'(){}[]|,;")
def want_path(p):
    parts = p.split("/")[3:]
    if not parts: return "~"
    if parts[:2] != ["Downloads", "devbrew"]: return "~/" + "/".join(parts)
    parts, last = parts[2:], None
    while len(parts) >= 3 and parts[:2] == [".claude", "worktrees"]:
        last, parts = parts[2], parts[3:]
    if any(parts): return "/".join(parts)
    return (".claude/worktrees/" + last if last else "<레포 루트>") + "/" * len(parts)
def want_line(s):
    out, i = [], 0
    while (j := s.find(HOME, i)) >= 0:
        k = j + len(HOME)
        while k < len(s) and s[k] not in STOP and not s.startswith(HOME, k): k += 1
        out += [s[i:j], want_path(s[j:k])]; i = k
    return "".join(out + [s[i:]]).replace(MIX, "-Users-<이름>")
def tree(r): return {str(p.relative_to(r)): p for p in r.rglob("*") if p.is_symlink() or p.is_file()}
a, b, bad, changed, left = tree(old), tree(new), [], 0, 0
for rel in sorted(a.keys() ^ b.keys()): bad.append("파일이 한쪽에만 있다: " + rel)
for rel in sorted(a.keys() & b.keys()):
    p, q = a[rel], b[rel]
    if p.is_symlink() or q.is_symlink():
        if not (p.is_symlink() and q.is_symlink() and os.readlink(p) == os.readlink(q)): bad.append("링크가 다르다: " + rel)
        continue
    if os.access(p, os.X_OK) != os.access(q, os.X_OK): bad.append("실행 비트가 다르다: " + rel)
    x, y = p.read_bytes(), q.read_bytes()
    changed += x != y
    if rel in KEEP:
        left += sum(HOME.encode() in l for l in y.split(b"\n"))
        if x != y: bad.append("그대로 둘 파일이 바뀌었다: " + rel)
        continue
    if HOME.encode() in y or MIX.encode() in y: bad.append("옛 꼴이 남았다: " + rel)
    if x == y: continue
    xs, ys = x.decode().split("\n"), y.decode().split("\n")
    if len(xs) != len(ys): bad.append("줄 수가 다르다: " + rel); continue
    for n, (s, t) in enumerate(zip(xs, ys), 1):
        if want_line(s) != t: bad.append("%s:%d 경로 말고 다르다" % (rel, n))
print("바뀐 파일", changed, "· 예외 줄", left, "· 틀린 곳", len(bad))
print("\n".join(bad[:20]))
sys.exit(1 if bad or left != 2 else 0)
```

`"$TMPDIR"/trees.sh`:

```bash
# trees.sh <옛 커밋이나 트리> <새 커밋이나 트리>
set -eu
: "${TMPDIR:?}"
W="$(mktemp -d "$TMPDIR/trees.XXXXXX")"
mkdir "$W/old" "$W/new"
git archive "$1" | tar -x -C "$W/old"
git archive "$2" | tar -x -C "$W/new"
echo "$W"
python3 -I "$TMPDIR/verify.py" "$W/old" "$W/new"
```

- [ ] **Step 4: 바꾸고, 커밋하기 전에 확인하고, 확인을 망가뜨려 본다**

```bash
git status --porcelain            # 비어 있어야 한다
python3 -I "$TMPDIR"/convert.py . # 바꾼 파일 201
git add -u docs
bash "$TMPDIR"/trees.sh HEAD "$(git write-tree)"
```

Expected: 끝 줄이 `바뀐 파일 201 · 예외 줄 2 · 틀린 곳 0`, 종료 코드 0(Task 1 에서 수가 달라졌으면 그만큼 다르다).

그다음 첫 줄이 알린 폴더의 `new` 를 `cp -Rc` 로 `mut` 에 복사해 한 가지씩 망가뜨리고 `verify.py <old> <mut>` 를 돌린다. 망가뜨릴 때마다 새로 복사한다. 파이썬 스크립트 하나로 묶는다(다 합쳐 20초쯤).

| 망가뜨리기 | 자리 |
|---|---|
| 경로 밖의 빈칸 하나를 둘로 | `docs/archive/plans/2026-07-09-devbrew-context-slimming.md` |
| 줄 하나 지우기 | 같은 파일 |
| `<레포 루트>` 하나를 옛 전체 경로로 되돌리기 | 같은 파일 |
| `.claude/worktrees/<폴더>` 하나를 `<레포 루트>` 로 | `docs/superpowers/plans/2026-09-06-steelman-goal-fit.md` |
| 바뀐 파일 경로 하나 앞에 작업 폴더를 남기기 | 같은 파일 |
| `-Users-<이름>` 하나를 실제 이름으로 되돌리기 | `docs/archive/plans/2026-08-03-harness-capability-suppression-sweep.md` |
| 예외 파일의 경로 바꾸기 | `E5.said.md` |
| 만든 사람 이름 바꾸기 | `LICENSE` |
| 파일 하나 지우기 | `README.md` |

Expected: 아홉 번 모두 종료 코드 1 이고, 알린 줄이 망가뜨린 자리를 가리킨다. 하나라도 0 이면 확인을 고치고 이 걸음을 처음부터 다시 한다.

- [ ] **Step 5: 바뀐 글을 눈으로 본다**

`git diff --cached --word-diff=plain -U0 -- docs` 에서 꼴마다 하나씩(파일로 끝남 · 작업 폴더로 끝남 · 레포 루트로 끝남 · `~/` · 섞인 꼴 · 겹친 작업 폴더) 골라 읽는다. 뜻이 달라진 줄이 있으면 고치지 말고 리더에게 보고한다. 옛 명령을 다시 돌릴 수 없게 되는 것은 설계가 받아들인 것이다.

- [ ] **Step 6: 기록끼리 견주는 검사의 결과가 그대로인지 본다**

Step 4 의 두 트리에서 같은 검사를 돌려 출력과 종료 코드를 견준다. 대상은 `docs/superpowers/intent/` · `docs/superpowers/interview/` 의 묶음 가운데 파일이 하나라도 바뀐 것이다. 넷씩 함께 돌리면 40초쯤 걸린다.

- `<이름>.audit.md` 마다 `check_brief.py gate <이름>.md`
- `<이름>.state.md` 마다 `check_verbatim_coverage.py <이름>.md <이름>.state.md <이름>.audit.md`
- `docs/superpowers/roadmaps/` 의 `*.said.md` 마다 `user_words_model.parse_file` 의 결과

스크립트는 작업 폴더의 `plugins/spec-distill/scripts/` 것을 쓰고, 트리 루트에서 상대경로로 부른다.
Expected: 모두 전과 뒤가 같다(앞의 둘은 합쳐 56번). 전부터 0 이 아닌 옛 기록이 있으니 종료 코드 0 을 기대하지 않는다.

- [ ] **Step 7: 기록을 읽는 테스트를 돌린다**

아래 목록을 `"$TMPDIR"/list-3.txt` 에 적고 `TT="$TT" bash "$TMPDIR"/tests.sh "$TMPDIR"/list-3.txt` 로 돌린다.

```text
plugins/spec-distill/tests/test_model_routing_docs.py
plugins/spec-distill/tests/test_review_hook_removed.py
plugins/spec-distill/tests/test_roadmap_render.py
plugins/spec-distill/tests/test_roadmap_status.sh
shared/tests/test_conducting_lock_targets.sh
```

Expected: 모든 줄이 `0 ` 으로 시작한다. `test_roadmap_status.sh` 는 혼자 6분쯤 걸리니 배경으로 띄운다.

- [ ] **Step 8: 커밋하고, 커밋된 것을 다시 확인한다**

```bash
git commit -m "docs: 옛 기록의 전체 경로를 레포 기준 경로로 바꾼다" -- docs/archive docs/superpowers
bash "$TMPDIR"/trees.sh HEAD^ HEAD
git show --stat --format= HEAD | tail -1
```

Expected: 틀린 곳 0 이고, 201 files changed 에 더한 줄과 지운 줄의 수가 같다. 첫 줄이 알린 폴더들은 그 경로를 글자로 적어 지운다.

### Task 4: 최신 main 을 합치고 다시 재기 (AC3 · AC4)

구현 끝에 한 번 하고, 리더가 머지 준비를 시작할 때 main 이 그사이 움직였으면 다시 한다.

**Files:**
- Modify: 그사이 main 에 새로 들어온 전체 경로가 든 기록(없을 수 있다)

**Interfaces:**
- Consumes: Task 3 의 `convert.py` · `verify.py` · `trees.sh`.

- [ ] **Step 1: main 을 합친다**

Run: `git fetch origin && git merge --no-edit origin/main`
충돌하면: 옛 기록은 main 의 글을 받고 Step 2 가 다시 바꾼다. CHANGELOG 는 두 쪽의 줄을 모두 남긴다. 그 밖의 충돌은 멈춰 리더에게 보고한다.

- [ ] **Step 2: 다시 바꾸고 확인한다**

Task 3 Step 4 의 네 명령을 다시 돌린다. 바꾼 파일이 0 이면 커밋하지 않는다. 있으면 확인이 틀린 곳 0 일 때만 `docs: 새로 들어온 기록의 전체 경로를 레포 기준 경로로 바꾼다` 로 따로 커밋하고, 그 파일을 읽는 테스트가 Task 3 의 목록 밖에 있는지 파일 이름과 그것을 읽는 스크립트로 찾아 함께 돌린다. 틀린 곳이 나오면 처음 보는 꼴이다 — 설계의 표로 정해지면 두 스크립트와 예시에 더하고, 정해지지 않으면 멈춰 보고한다. `docs/` 밖에 새로 들어왔으면 바꾸지 말고 보고한다.

- [ ] **Step 3: 남은 곳을 세어 보고에 적는다**

```bash
N="$(basename ~)"
git grep -nIE "/Users/$N|-Users-$N" | cut -d: -f1
git diff --stat origin/main -- LICENSE .claude-plugin 'plugins/*/.claude-plugin'
```

Expected: 첫 명령은 `E5.said.md` 와 `R5.said.md` 두 줄뿐이고, 둘째는 아무것도 내지 않는다. 합친 main 의 커밋, 이 두 결과, 바꾼 커밋마다의 `trees.sh` 끝 줄을 `"$REPORT"/pr2-checks.md` 에 적는다. 리더가 설계문서 `## 지휘 기록` 에 옮긴다. PR 이 머지되면 리더가 main 에서 첫 명령을 다시 돌려 AC3 을 확인한다.

### Task 5: 마지막 전체 리뷰와 구현 대조

**Files:**
- Create: `"$REPORT"/pr2-ac-report.md`(커밋하지 않는다)
- Modify: 미룬 것이 있으면 설계문서 `## 미룸` 표

- [ ] **Step 1: 전체 리뷰를 받는다**

고른 실행 방식의 마지막 리뷰에 설계문서의 `## Acceptance Criteria` 와 아래를 싣는다.

- AC3 · AC4 · AC5 · AC7 · AC8 마다 `AC3: 구현됨 — 근거` 꼴(판정은 구현됨 · 미룸 · 빠짐)로 한 줄씩. AC3 은 머지 전이라 최신 main 을 합친 이 브랜치로 판정한다.
- `## 있는 것 검토` 가 고른 것을 썼는지, 같은 것을 다시 만들지 않았는지.
- 옛 기록 커밋은 줄마다 읽지 않아도 된다. `trees.sh` 의 결과를 직접 다시 내고, 꼴마다 표본을 읽는다.

보고를 `"$REPORT"/pr2-ac-report.md` 에 둔다.

- [ ] **Step 2: 구현을 대조한다**

미룸 · 빠짐과 뒤로 미룬 것을 설계문서 `## 미룸` 표에 올린 뒤 돌린다.

Run: `python3 "$SD"/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-26-repo-relative-paths-design.md "$REPORT"/pr2-ac-report.md --acs "AC3 · AC4 · AC5 · AC7 · AC8"`
Expected: 첫 줄이 경고 없음이다. 경고가 있으면 그대로 보고에 싣는다.

보고에는 PR 본문에 실을 것도 적는다: `test_review_handoff_order.sh` 의 확인을 바꾼 이유(설계의 `## 테스트할 자리` 표에 없는 자리다), 평가 케이스가 없다는 것, 테스트 결과.

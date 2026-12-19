```json
[
  {
    "file": "shared/tests/test_switch_tables.sh",
    "line": 82,
    "summary": "The same kill-switch name can now be 「남음」 in one plugin's table and 「은퇴」 in another's, and the lock stays green. The deleted section B was the only check that a name in two tables has one state; B2 compares each (plugin, name) row only with its own hand-written EXPECT row. Fix: in B2, build a name → state map over `got` and fail when a name has two states.",
    "failure_scenario": "`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` is in both the quality-gates and spec-distill tables. Someone retires it in quality-gates and updates that table, its README and that one EXPECT row, but forgets spec-distill. Old section B reported 「한 이름이 두 표에 다른 상태로 실렸다」. Now B2 passes, and section F hides the conflict because `ret -= kept_names` drops the name from the retired set.",
    "severity": "important"
  },
  {
    "file": "shared/tests/test_copy_of_contract.sh",
    "line": 590,
    "summary": "If awk dies partway through the axis 1b marker scan, the byte comparison for every remaining file in that batch is skipped and the lock can still pass. The new single `xargs -0 awk` call discards stderr with `2>/dev/null` and its exit code with `|| true`; the old per-file loop limited a failure to one file. Fix: capture the pipeline's exit code and call `no` when it is non-zero, or assert that every candidate in the later ∀ loop also appears in COPY_HITS.",
    "failure_scenario": "A file with bytes invalid in the current locale (for example a binary asset) is added under plugins/, and macOS awk can abort on it with a multibyte conversion error. Copies later in the batch never reach COPY_HITS, so a diverged copy is not compared. `n_copies >= 1` still holds from earlier files, the candidate loop checks only that the marker exists, and `axis_tally` shrinks with n_copies, so the run is green. The design doc's deferral covers only the open race, not this case.",
    "severity": "important"
  },
  {
    "file": "shared/tests/test_copy_of_contract.sh",
    "line": 1103,
    "summary": "The axis 2 comment says axis 1a looks only at the working tree, so untracked files pass it. That is no longer true: axis 1a compares index and working-tree deployments and fails when they differ. The nearby claim that the anchor depends on the number of referencing files is also stale, because structure is now the primary source. Fix: rewrite both comments to match the current derivation.",
    "failure_scenario": "A maintainer trusts the comment when deciding which axis catches an untracked `detect_codex.sh`, and keeps or removes the wrong guard. This PR edited these comment blocks but kept the false statements.",
    "severity": "pre_existing"
  },
  {
    "file": "shared/tests/test_plain_language_block.sh",
    "line": 19,
    "summary": "The assertion label says the recommendation sentence is on line 6 of the canonical file (「정본 6행」), but it is on line 5 of `shared/style/plain-language.md`. Anyone following a failure message looks at the wrong line. Fix: drop the line number and name the rule instead.",
    "failure_scenario": "The assertion fails and prints 「AC1: 정본 6행에 추천과 대가 문장(양)」. The reader opens line 6, which is the headings-and-lists rule, not the recommendation rule.",
    "severity": "pre_existing"
  },
  {
    "file": "docs/removed-tests.md",
    "line": 221,
    "summary": "The record says section B2 now guards everything section B did, including 「두 표에 실린 이름은 두 표의 상태가 같다」. B2 has no cross-table comparison, and this PR's own design-doc deferral row admits that. Fix: split the entry so the counts point to B2 and the cross-table check says 「없음 — 받아들임」, or restore the check.",
    "failure_scenario": "`docs/testing.md`, which CLAUDE.md requires (「테스트를 쓰거나 고치거나 지우기 전에 docs/testing.md 를 따른다」), tells people to consult this log when a mistake escapes the tests. Someone investigating a cross-table mismatch reads that B2 covers it and looks for a broken B2 rather than a missing check.",
    "severity": "nit"
  },
  {
    "file": "shared/tests/test_copy_of_contract.sh",
    "line": 343,
    "summary": "The new cached branch of `prose_consumers` does the real axis 1a work, but neither self-check exercises it. The probe runs in another repo, so `pwd -P` differs, and the positive pair uses `doc-critic.md`, which is deployed as a copy and is not in PROSE_BASES. Both take the uncached path. Fix: add a positive check on a basename in PROSE_BASES, or compare cached and uncached output for one canonical.",
    "failure_scenario": "A later edit breaks the cached grep pattern, or PROSE_HITS is partially written but non-empty. `prose_plugins` comes back empty or short for the real canonicals, so a plugin that references a canonical without deploying it is no longer reported as `missing`. Only the 「〔알림〕」 line changes; both probes and the lock stay green.",
    "severity": "nit"
  },
  {
    "file": "shared/tests/test_copy_of_contract.sh",
    "line": 82,
    "summary": "The comment cleanup deleted the explanations of the finding labels but left some labels behind: 「(F1)」 in this header, 「〔F5〕 … 실측 N7」 at line 1146 and 「〔H1(b)〕」 at line 1176. They now refer to nothing in the file. The design doc defers the last two but does not mention F1. Fix: remove the three labels.",
    "failure_scenario": "A reader sees 「〔H1(b)〕」 beside the final `axis_audit` call, searches the file for its definition and finds none, because this change removed the H1/H2/H3 block.",
    "severity": "nit"
  },
  {
    "file": "shared/tests/test_charter_citations.sh",
    "line": 22,
    "summary": "The lock now reports `docs/testing.md` as a file it scanned, but it never opens that file. It only checks that CLAUDE.md cites the path and that the path is tracked. The same path was added to `# guards:`, so the coverage check passes because the declaration repeats itself. Fix: drop the path from `--emit-scanned` and `# guards:`, or add a real check that reads the file.",
    "failure_scenario": "Someone edits or empties the rules in `docs/testing.md`. This lock is selected as covering the file and passes, although nothing in it reads the content. `test_guards_coverage_bidirectional.sh` names this defect in its header (「선택은 되는데 아무것도 안 본다」) but cannot see it, because it trusts the hard-coded emitted path.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-26-test-prune-design.md",
    "line": 741,
    "summary": "This change adds a new `## 구현 대조 — docs/superpowers/plans/2026-12-05-test-prune-shared.md` section without adding it to the document's `## 목차`. The table of contents ends at 「지휘 기록」, so the earlier 「판정」 and 「구현 대조」 sections are missing too. Fix: add 「판정」 and the 「구현 대조」 sections to the table of contents.",
    "failure_scenario": "Breaks the root CLAUDE.md rule under Doc Conventions: 「섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화 (drift 시 cite-by-anchor 깨짐)」. This is a design doc of more than 700 lines, the kind the rule covers, and a reader using the table of contents cannot find this PR's implementation check.",
    "severity": "nit"
  }
]
```
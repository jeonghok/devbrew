```json
[
  {
    "file": "plugins/spec-distill/tests/test_check_brief.sh",
    "line": 3,
    "summary": "The header now says the audit contract has 7 sections, but this file has no case that removes audit section 7 (확산 원자료). The T2 loop (line 77) covers sections 1-5 and the U2-T2 loop (line 716, `for sec in 6`) covers only section 6. The new comment names only those six and does not mention the gap. Fix: add section 7 to one of the removal loops, or state in the header that section 7 removal is not tested.",
    "failure_scenario": "Someone deletes (\"7\", \"확산 원자료\") from AUDIT_SECTIONS in check_brief.py. The gate then accepts briefs whose audit has no section 7, and the section-removal cases in this file all stay green.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/tests/test_resume_candidate_names.sh",
    "line": 81,
    "summary": "The new direct-path checks for unsafe roots accept any REJECT, whatever the reason. `bad_root` asserts only that the last line contains `context-state: REJECT`, while `cmd_entry` also prints REJECT for a path outside the worktree, a symlink, a wrong type and an existing brief. This is the same weakness the PR removes elsewhere (a right code for the wrong reason). Fix: also assert that the last line contains 「허용 글자」.",
    "failure_scenario": "A later change makes `inside_root` or the frontmatter read fail for roots containing a quote, tab or DEL. The state file is then rejected for that unrelated reason, so removing the `unsafe_name` call from the direct-path branch of `cmd_entry` would still pass these cases.",
    "severity": "nit"
  },
  {
    "file": "plugins/quality-gates/tests/test_governance_no_capability_caps.sh",
    "line": 143,
    "summary": "The narrowed plugin-audit check does not tie the rule to the closing-report step, although its comment and message say it does. `grep -F '이 감사의 compounding 은'` searches the whole SKILL.md, so it only proves that the two phrases share a line somewhere. Splitting the sentence off is caught, but moving both phrases together is not. Fix: cut out the `8. **종료 보고**` step first (up to the next `## ` heading) and search inside that text.",
    "failure_scenario": "Someone moves the whole sentence pair 「이 감사의 compounding 은 … 그것을 고친다」 from step 8 of plugins/plugin-audit/skills/plugin-audit/SKILL.md to the kill switch section or an appendix. The closing-report step no longer carries the rule, and the test still reports 「plugin-audit SKILL 의 종료 보고 걸음 줄이 같은 뜻」 as passing.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_legacy_literals.sh",
    "line": 35,
    "summary": "The scanner no longer catches an old `-interview` stem when it is the first piece of an implicitly concatenated string. Previously each string token was checked, so `\"-interview\"` matched on its closing quote. Now `ast` returns only the joined value, and STEM matches only before a quote or at the end of that value. No script has this form today. Fix: keep the per-token STRING check for STEM alongside the `ast` check.",
    "failure_scenario": "A script outside legacy_names.py adds `d.glob(\"*-interview\" \"[.]md\")`. The joined value is `*-interview[.]md`, which matches neither STEM nor any OLD pattern, so the test reports no old literals. The previous version flagged the first token.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_reviewing_brief_residue.sh",
    "line": 640,
    "summary": "If the bundle path cannot be derived, the new no-verdict case writes to the filesystem root. `bnd` is built as `$(...)/brief-bundle.md`, so an empty result becomes `/brief-bundle.md`, and the next line runs `mkdir -p` and `printf` on it with no guard. As root the write succeeds, so `pre_ok` is 1 and the diagnostic meant to report a failed derivation does not fire. Fix: check that the derived directory is non-empty and under `$SCRATCH` before creating or writing anything.",
    "failure_scenario": "The suite runs as root in a Linux container, a setup this PR supports for test_bundle_coverage.sh, and `state-dir-for` fails. The test leaves `/brief-bundle.md` behind, then fails with pre_ok=1, which points away from the real cause.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_resume_candidate_names.sh",
    "line": 69,
    "summary": "`bad_root` creates a new git repository with its own commit for each of four cases, and the test header gives no reason. CLAUDE.md sends test authors to docs/testing.md, which says 「케이스마다 레포를 새로 세우지 않는다 — 한 번 세워 나눠 쓴다」 and, for exceptions, 「이유를 테스트 머리에 한 줄로 적는다」. Fix: build one repository and rename its root for each case, or add the one-line reason to the header.",
    "failure_scenario": "Breaks the docs/testing.md rule 「새 테스트가 하지 않는 것」, which the root CLAUDE.md points to (「테스트를 쓰거나 고치거나 지우기 전에: docs/testing.md」). Each run pays for four extra git init, config, add and commit sequences with no recorded justification.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_conductor_e2e.sh",
    "line": 3,
    "summary": "The file header still lists a 「규모 공시」 step (「상태 → 표지 · 규모 공시 → 에픽 worktree」) that the test no longer has. This PR removed the `SCALE` value, the `approval --scale` call and the phrase from the section 2 comment, but left the header line. Fix: drop 「· 규모 공시」 from line 3.",
    "failure_scenario": "A maintainer reading the header believes the end-to-end walk covers the scale notice and does not add coverage, although nothing in the file exercises it.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md",
    "line": 85,
    "summary": "The first row of the first-PR table (266-6) gives its location as 「같은 파일 `:223-225`」, but no row above it names a file. The row it referred to (266-3) was moved to the disposition table. Fix: write the full path, `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:223-225`.",
    "failure_scenario": "Someone doing the E8 issue-closing accounting looks up where 266-6 was fixed. The table gives line numbers with no file, so they have to search the rest of the document for it.",
    "severity": "nit"
  }
]
```
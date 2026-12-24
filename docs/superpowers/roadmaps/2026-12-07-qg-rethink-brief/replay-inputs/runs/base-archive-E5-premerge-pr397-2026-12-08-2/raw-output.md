```json
[
  {
    "file": "plugins/spec-distill/skills/intent-sync/SKILL.md",
    "line": 86,
    "summary": "When a confirmation mark is removed from a line in the 「다시 검증할 것」 paragraph, that line fuses with the next item, and a valid confirmation on the next line is then lost too. The new rule makes «(사용자 확인)» the only terminator on confirmed lines (no period), but the `seed_provenance.py marks --fix` step in `### seed 를 쓴 직후` deletes the mark and leaves no sentence boundary, because sentences split only after `.!?。` or the mark. Fix: tell the author (here and in `references/compression.md`) to end the line with a period whenever its mark is removed, or have `strip_invalid` add one when the line has no ending punctuation; add a test with two adjacent confirmed lines.",
    "failure_scenario": "The paragraph has `OAuth 를 쓰기로 한다 (사용자 확인)` (one character differs from the audit reading), followed by `세션 스토어는 안 바꾼다 (사용자 확인)` (valid). `marks --fix` strips only the first mark and returns 0. The text is now `OAuth 를 쓰기로 한다\\n세션 스토어는 안 바꾼다 (사용자 확인)`, which parses as one sentence that matches no confirmed reading. The pre-gate `marks` run returns 1 and tells the author to strip the second mark, so a real user confirmation is lost and Phase 1 asks again. If the next line is unmarked, the two items are silently read as one.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/intent-sync/SKILL.md",
    "line": 84,
    "summary": "A user-confirmed sentence loses its confirmation if it is the first item of the 「다시 검증할 것 —」 paragraph, even when the author follows every new formatting rule. `seed_provenance.py` keeps the prefix as part of the first sentence, so the text never equals the audit reading. The design doc records this as a known limit, but the rewritten rules here and in `references/compression.md` do not warn about it, and `seed-input.md` says a mark survives the move into this paragraph. Fix: add a rule that a marked sentence must not be the first item, or strip `REVERIFY_PREFIX` before comparing.",
    "failure_scenario": "The audit has `- 내가 읽은 것: 「OAuth 를 쓴다」 — 고름` and the seed has `다시 검증할 것 — OAuth 를 쓴다 (사용자 확인)`. The compared text is `다시 검증할 것 — OAuth 를 쓴다`, which is not in the confirmed set. `marks --fix` removes the mark, the user is told that compression changed the sentence although it did not, and `classify` returns author/unconfirmed.",
    "severity": "pre_existing"
  },
  {
    "file": "docs/superpowers/plans/2026-12-05-structured-text-guideline.md",
    "line": 3,
    "summary": "The new plan document contains full English sentences and English headings, although the repo requires Korean documents. Examples are the `For agentic workers: REQUIRED SUB-SKILL: …` paragraph on line 3, the title `Implementation Plan`, and `## Global Constraints`, `## Review Focus` and `## File Structure`; the design doc has the same with `## Goals`, `## Constraints` and `## Rejected Alternatives`. Fix: translate them, or record an exception in CLAUDE.md if the superpowers template text is meant to stay in English.",
    "failure_scenario": "Breaks the rule in the root CLAUDE.md, section 「글」: 「레포 문서는 한국어로 쓴다. 영어는 식별자 · 고유명사 · 원문 인용 · 한국어 대응이 없는 기술 용어에만.」 Line 3 is an ordinary English instruction that has a direct Korean equivalent.",
    "severity": "nit"
  }
]
```
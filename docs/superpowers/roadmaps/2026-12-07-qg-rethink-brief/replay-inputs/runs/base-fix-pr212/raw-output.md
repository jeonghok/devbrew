```json
[
  {
    "file": "plugins/spec-distill/scripts/roadmap_render.py",
    "line": 26,
    "summary": "Roadmap generation fails for briefs that write repo evidence in the documented form. `RC_LINE_RE` only matches `RC<n> (` and takes only the first match on a line, but the brief template and finishing.md attach evidence as a trailing `[RC4 → OQ2]`, and `brief_universe` counts every `RC<n>` in §5. Fix: index each §5 line under every `RC<n>` it carries, including the `[RC<n> → …]` link, using the same token rule as `brief_universe`.",
    "failure_scenario": "Brief §5 has `- 위험 — 발동 중 | ... [RC3 → OQ2]` (many committed briefs do) or the template's own `... <근거 RC4 반증> — ... [RC4 → 없음]`. If RC3 is assigned to a bundle epic, `render_bundle` raises 'brief 에서 줄을 찾지 못한 번호 — RC3' and exits 1. If it is left out, validation fails with `unassigned: RC3`. No all-bundle table can succeed, so the user loops between the table step and the generator. A line such as `RC1 (a) · RC2 (b)` loses RC2 the same way.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_render.py",
    "line": 25,
    "summary": "A brief with an `open` constraint cannot be split into epic bundles. `C_LINE_RE` accepts only `confirmed|provisional`, while `check_brief.py` `VALID_STATUSES` and the brief template also allow `open`. Fix: accept `open` too, or match any status token as the gate's body-item regex does.",
    "failure_scenario": "Brief §2 has `- 🗣 open **C20** — ... ⟨S1⟩` (present in 2026-08-30-brief-restructure-interview.md) and passes the brief gate. `create` with C20 in a bundle epic exits 1 with 'brief 에서 줄을 찾지 못한 번호 — C20'. Leaving it out fails as `unassigned`.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_write.py",
    "line": 343,
    "summary": "Re-splitting from the saved table is refused, or reports false changes, when a 브랜치 or 결정 row has text in 받는 것 / 넘기는 것. Those two cells are never written for rows without a bundle, so `extract_rows` returns 「없음」 for them, and `_canonical` does not normalise the difference before comparing. Fix: ignore receives/gives for non-bundle rows in `_canonical`, or reject non-「없음」 values there in `_row`.",
    "failure_scenario": "The approved table has decision epic P1 with 넘기는 것 = 'E1 에 이름'. `create` succeeds and silently drops the text. P1 is later decided (끝남). redecompose.md §2 says to use the committed state table as the current table, so the user edits only E2. `update` sees P1 as changed and exits 1 with '머지되거나 끝난 에픽은 바꾸거나 지우지 않는다 — P1'. If P1 is not finished, it is wrongly logged as 바뀜 on every update.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_write.py",
    "line": 295,
    "summary": "The guard that protects merged epics can let a merged epic be rewritten or deleted when git reads fail. If `git log` fails, `roadmap_status` treats the merge list as empty, gives the epic an ordinary stage such as 준비, and records 'git 읽기 실패' only in `unknown_reasons`. `stages()` never looks at that list once every block has a stage. Fix: refuse when `unknown_reasons` contains a git read failure.",
    "failure_scenario": "`git log --first-parent --merges` returns non-zero (for example missing or corrupt history objects) while `rev-parse origin/main` still works. Merged epic E1 is reported as 준비. An `update` table that changes or drops E1 passes the `frozen` check, and since `judge()` also ignores `unknown_reasons`, E1's block and bundle are rewritten or deleted with exit 0.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_render.py",
    "line": 217,
    "summary": "Epic bundles silently lose brief lines when an id appears on more than one line. `index_brief` assigns `lines[key] = line`, so the last line wins for §4 source keys; the §5 RC and ST indexing at lines 221 and 224 does the same. Fix: keep a list of lines per id and emit all of them, de-duplicated.",
    "failure_scenario": "Two §4 items cite the same key «example», which the audit template explicitly allows. The bundle carries only the second item and the first finding disappears, while all four validation lists are empty and the exit code is 0. Likewise, a later `위험 — 리뷰 참고` line mentioning `RC5 (path)` replaces RC5's real evidence line.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/redecompose.md",
    "line": 86,
    "summary": "After a re-split, the epic under review can be checked against its old bundle and pass. The new bundle exists only on the `feature/roadmap-<요지>` branch, but the closing step says to fix the design doc and rerun the coverage check and `spec-review --bundle` without first getting the new bundle onto the epic's branch. Fix: require the roadmap PR to be merged and `origin/main` merged into the epic branch before those checks.",
    "failure_scenario": "Epic E2 is in design on feature/e2, and a re-split moves C7 into E2. The user follows step 7 in the feature/e2 worktree. `check_bundle_coverage.py` and `spec_review_bundle.py entry` resolve E2.md under that worktree, where `ids` still lacks C7. Both report no missing number and the spec is approved without C7.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/templates/roadmap-template.md",
    "line": 18,
    "summary": "An epic started before the roadmap is merged gets a branch that does not contain its own bundle. Step 1 explicitly supports a roadmap that is not yet on origin/main ('방금 분해해 머지 전'), but step 2 then creates every epic branch and worktree from `origin/main`. Fix: in step 2, do not start an epic until the roadmap and bundles are on origin/main, which is what finishing.md's commit notice already assumes.",
    "failure_scenario": "The user pastes the next-session line right after the interview, before the roadmap is merged. Step 1 falls back to `roadmap_status.py --roadmap-file` and shows E1 as 준비, so step 2 branches feature/e1 from origin/main. The whole design is written there. `spec-review --bundle docs/.../E1.md` then resolves the bundle under that worktree, and `spec_review_bundle.py entry` prints '파일이 없다' and `bundle-entry: REFUSE`, so the design gets no review.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/spec-interview/references/finishing.md",
    "line": 194,
    "summary": "The user's approval words can be run as shell code or altered before they are recorded. The command puts raw user text inside double quotes (`--approval \"<승인 원문>\"`, and `--title` on line 193), so backticks, `$` and `\"` are interpreted by the shell. redecompose.md line 69 does the same with `--change` and `--approval`. Fix: pass the text through a file or a quoted heredoc, or tell the model to single-quote and escape it.",
    "failure_scenario": "The user approves with free text such as: `roadmap_write.py` 로 만들고 $HOME 은 빼자. The shell tries to run `roadmap_write.py` as a command substitution and expands `$HOME`. The history line labelled 승인 원문 then holds different words from what the user said, and any real command inside backticks is executed. A `\"` in the text breaks the argument list.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/spec-interview/references/finishing.md",
    "line": 54,
    "summary": "The check for numbers handed to a non-existent epic does not work for many epic names the new table allows. The table accepts any `<대문자><숫자>` id, and the new tests use E1 and A1, but `EPIC_TOKEN_RE` in `check_bundle_coverage.py` recognises only `R<n>` and `P<n>`. Fix: match epic tokens against the block-id grammar or the roadmap's known ids, or restrict the table to R and P.",
    "failure_scenario": "A roadmap is generated with epics E1 to E3. E1's design doc has the row `| C7 | 기각 | E9 로 넘김 |`, and E9 does not exist. `EPIC_TOKEN_RE.findall` returns nothing, so the '넘긴 에픽이 로드맵에 없다' warning is never raised. Both spec-review entry and `roadmap_status.py` report C7 as covered, although no epic receives it. The same row written with R9 would warn.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_render.py",
    "line": 228,
    "summary": "Trailing whitespace on a brief risk line makes roadmap creation fail every time with a misleading reason. The risk text is copied unstripped from `brief_universe`, but `parse_roadmap` strips the row it reads back, so the two never compare equal. Fix: strip the line end in `brief_universe` when building `k_expected`, so both sides agree.",
    "failure_scenario": "Brief §5 has `- 위험 — 숨은 가정: 가정  ` with two trailing spaces, and nothing seen in the brief gate rejects that. `create` writes the files, then validation returns `format_errors: 위험 번호표가 brief §5 위험 줄과 다르다: K1` and rolls back. The instructions send the user back to edit the epic table, which cannot fix it.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_render.py",
    "line": 118,
    "summary": "A malformed table row is dropped without an error, which `update` then treats as a request to delete that epic. `parse_table` keeps only lines starting with `|`, so a row missing its leading pipe never reaches the `_split_row` check meant to reject it. Fix: raise `TableError` for any non-blank line between the first and last table row that does not start with `|`.",
    "failure_scenario": "During a re-split the E3 row is written as `E3 | 셋째 에픽 | 묶음 | ... |`. E3 is skipped and lands in `removed`. If its ids are also assigned to other epics and nothing depends on it, validation passes, E3.md is deleted, and the history says '사라짐 E3' although the user never approved removing it.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_write.py",
    "line": 375,
    "summary": "`update` cannot succeed once the brief's risk lines differ from the roadmap's risk table. It rewrites only `## 에픽` and the history, never `## 위험 번호표`, but validation requires that table to match the current brief. Fix: regenerate the risk table from `idx.k_lines` in `update`, or refuse up front with a message that names the brief change.",
    "failure_scenario": "Someone rewords or adds a `위험 — 숨은 가정` line in the source brief after the roadmap is created. Every later `update` fails with '위험 번호표가 brief §5 위험 줄과 다르다' and rolls back. redecompose.md sends the user back to step 3 to edit the epic table, which has no effect on this error.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/spec-interview/references/finishing.md",
    "line": 450,
    "summary": "The fallback to 「spec 하나로」 during B-R assumes the user chose ① or ②, but B-R also runs for ④ and for the superpowers-missing stop. It always says to continue with the next-session line, even where that exit must not hand off. Fix: say to resume the same Step B exit, showing the next-session line only for ① and ②.",
    "failure_scenario": "The user picks ④ 'brief만 종료'. B-R exits 1 with an unassigned number, and the user then picks 「spec 하나로」. The text tells the model to show the brainstorming handoff line, which contradicts ④'s 'handoff 안 함' and is unusable when superpowers is not installed.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_write.py",
    "line": 283,
    "summary": "Epic numbers inside a user's approval quote can still count as used when the quote itself contains 「…」. `QUOTE_RE` stops at the first 」, so the rest of a nested quote is scanned for ids, against the documented rule that quoted text is not counted. Fix: strip with nesting in mind, or replace inner 「」 in the approval before writing the history line.",
    "failure_scenario": "The approval is '「이대로」 하고 R20 은 나중에', stored as `「「이대로」 하고 R20 은 나중에」`. Only `「「이대로」` is removed, so R20 counts as used. The next epic is then forced to be R21, and the correct next number R10 is refused.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/spec-interview/references/finishing.md",
    "line": 61,
    "summary": "The new state fields are missing from the interview state schema. finishing.md counts edits in `decompose_edits` and stores `## 분해안` and `## 생성 기록` in the state file, but the schema and the state-body description in spec-interview/SKILL.md (lines 98-131) list none of them, unlike the sibling counter `confirm_repost_count`. Fix: add `decompose_edits: 0` to the schema and name the two body sections there.",
    "failure_scenario": "The state file is created from the SKILL.md schema, so it has no `decompose_edits` key and no starting value. After a `/compact` in the middle of the table edits, the model rereads SKILL.md, sees no such counter and starts again from zero. The '세 번 고칠 때마다' check then comes late or never.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_roadmap_render.py",
    "line": 247,
    "summary": "The test suite breaks the first time the live roadmap is legitimately re-split. `test_kinds_present` reads the real roadmap under docs/ and requires exactly 10 bundle epics, while this same change adds a supported way to add or remove epics there. Fix: assert that each kind is present, without a fixed count, or run the count against a frozen fixture copy.",
    "failure_scenario": "Someone follows redecompose.md on the 2026-10-11 roadmap and adds epic R10 with `roadmap_write.py update`. The generated files are valid and all four validation lists are empty, but the roadmap PR fails with `AssertionError: 11 != 10` until the unrelated test is edited.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/plans/2026-10-15-interview-pm-decompose.md",
    "line": 13,
    "summary": "The new 2125-line plan document has no table of contents. It goes from the header straight to `## Global Constraints`. Fix: add a `## 목차` section with anchor links before the body.",
    "failure_scenario": "Breaks the CLAUDE.md (repo root) Doc Conventions rule: \"`docs/**.md` 파일이 ~300줄 이상이면 상단(제목 + 에피그래프 + 한 줄 정체성 다음, 본문 진입 직전)에 `## 목차` 섹션 필수.\"",
    "severity": "nit"
  }
]
```
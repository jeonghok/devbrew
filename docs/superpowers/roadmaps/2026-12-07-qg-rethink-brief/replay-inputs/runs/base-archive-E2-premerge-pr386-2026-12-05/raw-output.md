```json
[
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md",
    "line": 116,
    "summary": "After the user says stop, the session can still start the high-cost conductor. In step 3, the stop path with no verdict line but a `roadmap-merge-requested:` marker still says to run the recheck fence and '그 판결대로 잇는다'. A MERGED verdict now means 'call the conductor', where it used to mean 'show the line'. The neighbouring sentence for an existing verdict line was rerouted to the stop-turn branch and the test locks out its old wording, but this sentence was left as is. Fix: make the recheck result on a stop turn follow the '그만두라고 한 턴' branch, and update the assertion in test_finish_pr_merge.sh that pins the old text.",
    "failure_scenario": "The user picks '머지', then says '그만둬' just after the merge request was sent. The killed job's output has the marker but no verdict, and the recheck returns MERGED with origin fetched. Following '그 판결대로 잇는다' leads to the first '머지 뒤' bullet, so the conductor starts in the turn where the user asked to stop. Only the general precedence rule in another paragraph argues against it.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md",
    "line": 11,
    "summary": "If the user changes their mind while CI is running, the conductor still follows the answer they gave to the merge question. The verdict turn reads the action from the `머지 뒤 할 일:` waiting line, and step 3 sets that line once from the step 2 answer. For a message that arrives before any verdict, step 3 only says to answer that it is still waiting, so nothing updates the stored choice. Fix: when the user changes what should happen after the merge, show the waiting line again with the new value, and state that the latest choice wins.",
    "failure_scenario": "The user picks '머지', so the waiting line says '바로 지휘를 시작한다'. During the CI wait, which can last 30 minutes, they write '머지되면 바로 시작하지 말고 /new 로 할게'. There is no verdict yet, so the reply is only that it is still waiting. The notification turn then reads the original line and starts the high-cost conductor the user had just declined. The reverse case also fails: after '/new 후', a later '그냥 바로 시작해' is overridden by the stored choice.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md",
    "line": 15,
    "summary": "A user whose conductor stops at its own entry checks no longer gets the command line with the roadmap path. The fallback bullet covers only skill not found, refusal, an unsubstituted path and a path with spaces. It does not cover the Skill call succeeding and epic-conductor then stopping, for example because superpowers is missing, gh is too old, or the path has characters it rejects. Fix: add '지휘자가 진입 단계에서 멈춤' to this bullet so the reason, the conductor line and the location are shown, or check the conductor's requirements before promising an automatic start in the merge question.",
    "failure_scenario": "roadmap-draft is documented to run without superpowers. Such a user picks '머지' because it says this session will start conducting right away. After the merge the conductor is called and stops with 'superpowers 가 필요하다 … 다시 부른다'. The first bullet told the model not to show the conductor line, so the user has no ready line or roadmap path to re-enter. The old flow always showed it.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md",
    "line": 12,
    "summary": "When a stop turn or an other-work turn coincides with a NONE verdict or a failed fetch, the branches give different instructions and no order is stated. The NONE and fetch-failure bullets say to show the line and end the turn. The stop and other-work bullets say to show only the conductor line, and other-work says not to end the turn. Precedence is defined only for the first bullet. Fix: state that the stop and other-work bullets decide whether the turn ends, while the NONE and fetch-failure notices (PR address, 'enter this after the merge', the fetch warning) are always added.",
    "failure_scenario": "While CI runs, the user asks for an unrelated fix and the output already shows `roadmap-merge: NONE`. Under the NONE bullet the turn ends and the requested fix is not done. Under the other-work bullet the bare conductor line appears without the PR address or the 'merge first' notice. The user may then enter it before the roadmap is on the default branch.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_finish_pr_merge.sh",
    "line": 92,
    "summary": "Several branches that must not call the conductor can be deleted from the '머지 뒤' block with the tests still green. The new `after_has` checks do not cover the '바로 지휘를 시작하지 말라는 다른 말' bullet, which is matched only in the question paragraph. They also do not cover the `roadmap-merge: NONE` · '직접 머지' bullet or the skipped-section bullet. Fix: add one short `after_has` phrase for each of these bullets.",
    "failure_scenario": "A later edit drops the '기타 칸에 바로 지휘를 시작하지 말라는 다른 말 — 부르지 않는다' bullet. The suite still passes. A user who wrote 'merge, but don't start yet' then falls into the first MERGED bullet and the conductor starts.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_finish_pr_merge.sh",
    "line": 47,
    "summary": "The test fails on harmless wording changes because it bans the single syllable '꼴' anywhere in the merge-question paragraph. CLAUDE.md says to follow docs/testing.md when writing tests, and that file requires: '말을 다듬어도 뜻이 같으면 깨지지 않아야 한다.' Fix: ban the specific retired phrases, such as '머지 뒤 꼴' or '꼴을 정한다', as the '압축 꼴' and '이어 가는 꼴' checks already do.",
    "failure_scenario": "Breaks the CLAUDE.md rule '테스트를 쓰거나 고치거나 지우기 전에 docs/testing.md 를 따른다'. Someone adds an unrelated phrase such as '같은 꼴의 답' to step 2 and the test goes red although no behaviour changed.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/README.md",
    "line": 148,
    "summary": "The README's summary of the proceed-gate contract no longer matches the contract. That paragraph says '계약이 바뀌면 정본을 고치고 여기를 따라 고친다'. This change edits the contract in three places: the roadmap-to-conductor row, the normal-end sentence and the scope of guard 2. The summary still describes only the compression and continuing gates, and limits guard 2 to ①/②. Fix: add that roadmap-draft calls the conductor in the same turn once the merge is confirmed, and that guard 2 also covers its '/new 후' lines.",
    "failure_scenario": "A maintainer reading the AP2 summary finds no mention of the roadmap-to-conductor handoff that runs without a gate, or of the '/new 후' stop after a merge. They could treat the new same-turn call as a gate violation, or miss the stop when editing.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md",
    "line": 14,
    "summary": "The table of contents in this 512-line design document is missing sections that exist at the end. `## 판정` (line 470) and the two `## 구현 대조 — …` sections (lines 504 and 509) are not listed, and the list stops at '결정 기록'. Fix: add the three entries to `## 목차`.",
    "failure_scenario": "Breaks the CLAUDE.md Doc Conventions rule: '섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화 (drift 시 cite-by-anchor 깨짐)'. Readers using the contents list cannot find the verdict or implementation-check sections.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/dependencies.md",
    "line": 18,
    "summary": "The dependency table now gives a wrong account of where roadmap-draft needs superpowers. The superpowers row says roadmap-draft runs without it and that only the 'spec 하나로' next-session line calls it ('「spec 하나로」 의 다음 세션 줄만 superpowers 를 부른다'). After this change the normal merged end also calls epic-conductor in the same turn, and that skill stops at entry without superpowers. Fix: say in this row that the automatic conductor start after the merge stops when superpowers is missing.",
    "failure_scenario": "A user without superpowers reads the row and expects roadmap-draft to finish normally. They choose '머지', and the same turn ends in the conductor's missing-superpowers stop, which the row does not connect to roadmap-draft's own ending.",
    "severity": "nit"
  }
]
```
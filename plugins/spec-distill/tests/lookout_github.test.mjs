// Lookout 화면이 열린 PR 을 할 일로 묶고 PR 표지의 상태 · 링크 · 열린 PR 수를 내는 github.js 의 시험
// (화면 껍데기 계획 Task 11).
//
// 「계획이 정한 테스트」 는 계획 Task 11 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다 — 지휘 판정 C13(「머지 준비」 는 mergeOf · ciOf 로 판정한다 — 충돌이 없어야 한다)의 시험이 그 가운데 있다.
//
// 도우미 pr(over) 의 기본값 — 수집기(lookout_github.py)가 싣는 열린 PR 하나, 인자로 받은 칸만 덮어쓴다(판정 C20):
//   number 1 · author "me" · draft false · ci "SUCCESS" · merge_state "BLOCKED" · mergeable "MERGEABLE"
//   review_decision null · review_requests [] · review_request_teams []
//   (기본값 그대로면 groupOf(…, "me") 는 「기다리는 중」 — 차단된 내 PR)
// 도우미 statesWith(githubs, machine = null) — 머신 하나(열쇠 machine, 기본은 이 컴퓨터 null)의 MachineState 를 담은 Map.
//   레포는 githubs 의 항목마다 하나 — common "/r<i>/.git" · github 은 그 항목 그대로(null 이면 GitHub 칸이 빈 레포).
//   그 밖의 MachineState 칸: at 0 · github_at null · schema "same" · error null · missing null · github_notes {}
// 지어낸 값만 쓴다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_github.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { GROUPS, groupOf, grouped, ciOf, mergeOf, reviewOf, safeUrl, openCount } from "../herdr/lookout/github.js";
import { W } from "../herdr/lookout/words.js";

const pr = (over) => ({ number: 1, author: "me", draft: false, ci: "SUCCESS", merge_state: "BLOCKED", mergeable: "MERGEABLE",
  review_decision: null, review_requests: [], review_request_teams: [], ...over });

function machineState(githubs) {
  const repos = githubs.map((github, i) => ({ common: `/r${i}/.git`, github }));
  return { doc: { schema: 2, repos, problems: [] }, at: 0, github_at: null, schema: "same", error: null, missing: null,
           github_notes: {} };
}

function statesWith(githubs, machine = null) {
  return new Map([[machine, machineState(githubs)]]);
}

// ---- 계획이 정한 테스트 ----

test("each PR lands in exactly one group, first match wins", () => {                // AC21 · §8
  const cases = [
    [pr({ draft: true, ci: "FAILURE" }), "draft"],                                  // 초안이 먼저
    [pr({ ci: "FAILURE" }), "fix"], [pr({ ci: "ERROR" }), "fix"],
    [pr({ mergeable: "CONFLICTING" }), "fix"], [pr({ merge_state: "DIRTY" }), "fix"],
    [pr({ review_decision: "CHANGES_REQUESTED" }), "fix"],
    [pr({ author: "you", ci: "FAILURE" }), "waiting"],                              // 남이 만든 PR 의 실패
    [pr({ author: "you", review_requests: ["me"] }), "review"],
    [pr({ author: "you", review_request_teams: ["me"] }), "waiting"],               // 팀으로 온 요청은 세지 않는다
    [pr({ author: "me", ci: "FAILURE", review_requests: ["me"] }), "fix"],          // 고칠 것이 리뷰할 것보다 먼저
    [pr({ merge_state: "CLEAN" }), "ready"], [pr({ merge_state: "HAS_HOOKS", ci: null }), "ready"],
    [pr({ merge_state: "CLEAN", ci: "PENDING" }), "waiting"],
    [pr({ merge_state: "BEHIND" }), "waiting"], [pr({ merge_state: null, ci: null, mergeable: null }), "waiting"],
  ];
  for (const [p, want] of cases) assert.equal(groupOf(p, "me"), want, JSON.stringify(p));
  assert.equal(groupOf(pr({ ci: "FAILURE" }), null), "waiting");                    // 누가 조회했는지 모른다
});

test("grouped keeps order and loses nothing", () => {
  const prs = [pr({ number: 1, draft: true }), pr({ number: 2, ci: "FAILURE" }), pr({ number: 3, ci: "FAILURE" }), pr({ number: 4 })];
  const got = grouped(prs, "me");
  assert.deepEqual(got.fix.map((p) => p.number), [2, 3]);
  assert.equal(GROUPS.reduce((n, g) => n + got[g].length, 0), prs.length);
  assert.deepEqual(GROUPS, ["fix", "review", "ready", "waiting", "draft"]);
});

test("marks follow GitHub's words; unknown words give no mark", () => {
  assert.deepEqual(["SUCCESS", "PENDING", "EXPECTED", "FAILURE", "ERROR", null, "NEW_WORD"].map((ci) => ciOf(pr({ ci }))),
    ["pass", "running", "running", "fail", "fail", null, null]);
  assert.deepEqual(["DIRTY", "BEHIND", "BLOCKED", "CLEAN", "HAS_HOOKS", "UNSTABLE", null].map((m) => mergeOf(pr({ merge_state: m }))),
    ["conflict", "behind", "blocked", "ready", "ready", null, null]);
  assert.equal(mergeOf(pr({ mergeable: "CONFLICTING", merge_state: "BLOCKED" })), "conflict");
  assert.deepEqual(["APPROVED", "CHANGES_REQUESTED", "REVIEW_REQUIRED", null].map((r) => reviewOf(pr({ review_decision: r }))),
    ["approved", "changes", "required", null]);
});

test("only github.com links are links", () => {                                     // AC15 · Review Focus 4
  assert.equal(safeUrl("https://github.com/o/r/pull/7"), "https://github.com/o/r/pull/7");
  for (const bad of ["http://github.com/o/r", "https://github.com.evil.example/o", "https://example.com", "javascript:alert(1)",
                     " https://github.com/o/r", "", null, undefined, 7]) assert.equal(safeUrl(bad), null, String(bad));
});

test("openCount adds repos and remembers an unfinished list", () => {               // AC26
  assert.deepEqual(openCount(statesWith([{ prs: [1, 2], prs_more: false }, { prs: [3], prs_more: true }, null])), { n: 3, more: true });
  assert.deepEqual(openCount(statesWith([])), { n: 0, more: false });
});

// ---- 더한 시험 ----

test("a conflicting PR is not ready even when the merge state says CLEAN (더한 시험 · C13)", () => {   // 설계 §8 4번
  const conflicting = pr({ author: "you", mergeable: "CONFLICTING", merge_state: "CLEAN" });
  assert.equal(mergeOf(conflicting), "conflict");
  assert.equal(groupOf(conflicting, "me"), "waiting");                              // 남의 PR — 고칠 것도 아니다
  assert.equal(groupOf({ ...conflicting, author: "me" }, "me"), "fix");             // 내 PR 이면 고칠 것
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", mergeable: "UNKNOWN" }), "me"), "ready");
});

test("ready needs a passing check or none; a check still running waits (더한 시험)", () => {
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", ci: "EXPECTED" }), "me"), "waiting");
  assert.equal(groupOf(pr({ author: "you", merge_state: "HAS_HOOKS", ci: "SUCCESS" }), "me"), "ready");
  // 설계 §8 4번 「검사가 통과했고」 — 처음 보는 검사 낱말은 검사가 없는 것(null)과 다르다(지휘 판정, C13 고침).
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", ci: "NEW_WORD" }), "me"), "waiting");
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", ci: null }), "me"), "ready");
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", ci: "FAILURE" }), "me"), "waiting");
});

test("someone else's PR never lands in fix, whatever is wrong with it (더한 시험)", () => {
  for (const over of [{ ci: "ERROR" }, { mergeable: "CONFLICTING" }, { merge_state: "DIRTY" }, { review_decision: "CHANGES_REQUESTED" }]) {
    assert.equal(groupOf(pr({ author: "you", ...over }), "me"), "waiting", JSON.stringify(over));
  }
});

test("an unknown viewer matches no author and no request, even a missing one (더한 시험)", () => {
  // author null — 지워진 계정의 PR. 조회한 사람도 모르면(login null) 둘이 같다고 보지 않는다.
  assert.equal(groupOf(pr({ author: null, ci: "FAILURE" }), null), "waiting");
  assert.equal(groupOf(pr({ author: "you", review_requests: [null] }), null), "waiting");
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN" }), null), "ready");   // 4번은 누가 봐도 같다
});

test("review comes before ready, draft before everything (더한 시험)", () => {
  assert.equal(groupOf(pr({ author: "you", merge_state: "CLEAN", review_requests: ["me"] }), "me"), "review");
  assert.equal(groupOf(pr({ author: "you", draft: true, review_requests: ["me"] }), "me"), "draft");
  assert.equal(groupOf(pr({ author: "you", review_requests: ["someone"] }), "me"), "waiting");
});

test("grouped gives every group, even empty, and does not touch the input (더한 시험)", () => {
  const prs = [pr({ number: 5, merge_state: "CLEAN" }), pr({ number: 6, author: "you", review_requests: ["me"] })];
  const before = JSON.stringify(prs);
  const got = grouped(prs, "me");
  assert.deepEqual(Object.keys(got).sort(), [...GROUPS].sort());
  assert.deepEqual(got.ready.map((p) => p.number), [5]);
  assert.deepEqual(got.review.map((p) => p.number), [6]);
  assert.deepEqual([got.fix, got.waiting, got.draft], [[], [], []]);
  assert.equal(JSON.stringify(prs), before);
  assert.deepEqual(grouped([], "me"), { fix: [], review: [], ready: [], waiting: [], draft: [] });
});

test("reviewOf gives no mark for words it does not know (더한 시험)", () => {
  assert.equal(reviewOf(pr({ review_decision: "NEW_WORD" })), null);
  assert.equal(mergeOf(pr({ mergeable: "MERGEABLE", merge_state: "DIRTY" })), "conflict");
});

test("openCount adds every machine; a repo with no GitHub adds nothing (더한 시험)", () => {   // AC26
  const states = new Map([
    [null, machineState([{ prs: [1], prs_more: false }])],
    ["mac2", machineState([{ prs: [2, 3, 4], prs_more: false }, null])],
    ["mac3", { doc: null, at: 0, github_at: null, schema: "same", error: "꺼져 있음", missing: null, github_notes: {} }],
  ]);
  assert.deepEqual(openCount(states), { n: 4, more: false });
  assert.deepEqual(openCount(statesWith([null])), { n: 0, more: false });
  assert.deepEqual(openCount(statesWith([{ prs: [], prs_more: true }], "mac2")), { n: 0, more: true });
  assert.deepEqual(openCount(new Map()), { n: 0, more: false });
});

test("every mark and group these functions give has a word on screen (더한 시험)", () => {   // 판정 R-T4a — 글자는 보지 않는다
  const values = (f, words) => words.map((w) => f(w)).filter((v) => v !== null);
  for (const v of values((ci) => ciOf(pr({ ci })), ["SUCCESS", "PENDING", "EXPECTED", "FAILURE", "ERROR"])) assert.equal(typeof W.ci[v], "string", v);
  for (const v of values((m) => mergeOf(pr({ merge_state: m })), ["DIRTY", "BEHIND", "BLOCKED", "CLEAN", "HAS_HOOKS"])) assert.equal(typeof W.merge[v], "string", v);
  for (const v of values((r) => reviewOf(pr({ review_decision: r })), ["APPROVED", "CHANGES_REQUESTED", "REVIEW_REQUIRED"])) assert.equal(typeof W.review[v], "string", v);
  for (const g of GROUPS) assert.equal(typeof W.groups[g], "string", g);
});

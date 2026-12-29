// Lookout 화면이 받은 수집 결과를 간직하는 store.js 의 시험(화면 껍데기 계획 Task 9).
//
// 「계획이 정한 테스트」 는 계획 Task 9 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다.
//
// 도우미 doc(over) 의 기본값 — 인자로 받은 칸만 덮어쓴다(판정 C20: 도우미를 시험에 맞춰 통과시키지 않게 적어 둔다):
//   schema        2(KNOWN_SCHEMA)
//   레포 하나      name "w" · common "/w/.git" · top "/w" · folders ["/w", "/w/sub"](덮어쓰기: folders) · sessions []
//   github        { login: "me", open_issues: 1, prs: [], prs_more: false }
//   github_state  "ok"
//   github_url    "https://github.com/o/r"
//   roadmaps      ["alpha", "beta"] — 넣을 로드맵 열쇠의 차례
//   alpha         path "docs/roadmaps/alpha/roadmap.md" · issues [{ number: 5 }](덮어쓰기: issues) ·
//                 에픽 E1 의 PR #7 { opened_at: "2026-02-02T00:00:00Z", merged_at: null,
//                 url: "https://github.com/o/r/pull/7" }(덮어쓰기: pr — 준 칸만 바뀐다)
//   beta          path "docs/roadmaps/beta/roadmap.md" · issues [{ number: 21 }] ·
//                 에픽 E2 의 PR #9 { opened_at: "2026-03-03T00:00:00Z", merged_at: "2026-03-04T00:00:00Z",
//                 url: "https://github.com/o/r/pull/9" }(덮어쓰기: beta_pr)
//   prs_read      두 에픽 모두 — github_state 가 "ok" 면 참, 아니면 거짓(수집기가 내는 꼴)
//   problems      []
// 지어낸 값만 쓴다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_store.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { lanes, mergeCount } from "../herdr/lookout/board.js";
import { KNOWN_SCHEMA, accept, failed, firstPending, notFound, problemsOf, receivedAt } from "../herdr/lookout/store.js";

function doc(over) {
  const has = (k) => Object.prototype.hasOwnProperty.call(over, k);
  const pick = (k, d) => (has(k) ? over[k] : d);
  const prs_read = pick("prs_read", pick("github_state", "ok") === "ok");
  const roadmaps = {
    alpha: {
      key: "alpha", title: "Alpha", path: "docs/roadmaps/alpha/roadmap.md", issues: pick("issues", [{ number: 5 }]),
      epics: [{ id: "E1", title: "one", stage: "PR", prs_read, prs: [{ number: 7, state: "open", opened_at: "2026-02-02T00:00:00Z",
        merged_at: null, url: "https://github.com/o/r/pull/7", branch: "feature/one", ...pick("pr", {}) }] }],
    },
    beta: {
      key: "beta", title: "Beta", path: "docs/roadmaps/beta/roadmap.md", issues: [{ number: 21 }],
      epics: [{ id: "E2", title: "two", stage: "머지", prs_read, prs: [{ number: 9, state: "merged", opened_at: "2026-03-03T00:00:00Z",
        merged_at: "2026-03-04T00:00:00Z", url: "https://github.com/o/r/pull/9", branch: "feature/two", ...pick("beta_pr", {}) }] }],
    },
  };
  return {
    schema: pick("schema", 2),
    collected_at: "2026-12-21T00:00:00Z",
    skipped: [],
    repos: [{
      name: pick("name", "w"), top: pick("top", "/w"), common: pick("common", "/w/.git"),
      github_url: pick("github_url", "https://github.com/o/r"), folders: pick("folders", ["/w", "/w/sub"]),
      default_branch: "main", default_commit: "c0ffee",
      roadmaps: pick("roadmaps", ["alpha", "beta"]).map((k) => roadmaps[k]),
      sessions: pick("sessions", []),
      github: pick("github", { login: "me", open_issues: 1, prs: [], prs_more: false }),
      github_state: pick("github_state", "ok"),
    }],
    problems: pick("problems", []),
  };
}

// ── 계획이 정한 테스트 ───────────────────────────────────────────────────────

test("schema newer, older, same", () => {
  assert.equal(accept(null, doc({ schema: 3 }), { github: true, at: 1 }).schema, "newer");
  assert.equal(accept(null, doc({ schema: 1 }), { github: true, at: 1 }).schema, "older");
  assert.equal(accept(null, doc({ schema: KNOWN_SCHEMA }), { github: true, at: 1 }).schema, "same");
});

test("a no-github collection keeps what the last github collection read", () => {
  const first = accept(null, doc({ github: { login: "me", open_issues: 3, prs: [{ number: 7 }], prs_more: false },
    issues: [{ number: 12 }], pr: { number: 7, opened_at: "2026-01-01T00:00:00Z", merged_at: null, url: "https://github.com/o/r/pull/7" } }),
    { github: true, at: 100 });
  const next = accept(first, doc({ github: null, github_state: "skipped", github_url: null, issues: [],
    pr: { number: 7, opened_at: null, merged_at: null, url: null } }), { github: false, at: 200 });
  const repo = next.doc.repos[0];
  assert.equal(repo.github.open_issues, 3);
  assert.equal(repo.github_state, "ok");
  assert.equal(repo.github_url, "https://github.com/o/r");
  assert.deepEqual(repo.roadmaps[0].issues, [{ number: 12 }]);
  assert.equal(repo.roadmaps[0].epics[0].prs[0].opened_at, "2026-01-01T00:00:00Z");
  assert.deepEqual([next.at, next.github_at], [200, 100]);
});

test("carry-over is keyed by repo, roadmap and epic — not by position", () => {
  const first = accept(null, doc({ common: "/w/.git", pr: { number: 7, opened_at: "A" } }), { github: true, at: 1 });
  const other = accept(first, doc({ common: "/elsewhere/.git", github: null, github_state: "skipped", pr: { number: 7, opened_at: null } }),
    { github: false, at: 2 });
  assert.equal(other.doc.repos[0].github, null);
  assert.equal(other.doc.repos[0].roadmaps[0].epics[0].prs[0].opened_at, null);
});

test("a roadmap that dropped out with a reason keeps its last value", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const timedOut = doc({ roadmaps: ["alpha"], problems: [{ repo: "/w", part: "roadmap", ref: "docs/roadmaps/beta/roadmap.md", reason: "TimedOut" }] });
  const got = accept(first, timedOut, { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, Boolean(r.stale)]), [["alpha", false], ["beta", true]]);
});

test("a roadmap that is simply gone is dropped", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const got = accept(first, doc({ roadmaps: ["alpha"] }), { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => r.key), ["alpha"]);
});

test("a repo-wide reason keeps every roadmap, matched by a received folder too", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const empty = doc({ roadmaps: [], problems: [{ repo: "/w/sub", part: "roadmap", ref: "", reason: "전체 시간" }] });
  const got = accept(first, empty, { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, r.stale]), [["alpha", true], ["beta", true]]);
});

test("a repo that came back blank keeps its last sessions and name", () => {      // 넘김 글 4 — 전체 시간이 다 된 레포
  const first = accept(null, doc({ sessions: [{ pid: 10, session_id: "s-cond" }] }), { github: true, at: 1 });
  const blank = doc({ name: null, top: null, roadmaps: [], sessions: [],
    problems: [{ repo: "/w/sub", part: "roadmap", ref: "", reason: "전체 시간" }, { repo: "/w/sub", part: "sessions", ref: "", reason: "전체 시간" }] });
  const repo = accept(first, blank, { github: false, at: 2 }).doc.repos[0];
  assert.deepEqual([repo.name, repo.top, repo.sessions_unread], ["w", "/w", true]);
  assert.deepEqual(repo.sessions.map((s) => s.session_id), ["s-cond"]);
  assert.deepEqual(repo.roadmaps.map((r) => [r.key, r.stale]), [["alpha", true], ["beta", true]]);
});

test("sessions that could not be listed at all are marked on every repo", () => {
  const none = accept(null, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "claude 없음" }] }), { github: true, at: 1 });
  assert.deepEqual([none.doc.repos[0].sessions_unread, none.doc.repos[0].sessions], [true, []]);     // 앞 값이 없으면 빈 채로
  const fine = accept(none, doc({ sessions: [{ pid: 1, session_id: "s" }] }), { github: true, at: 2 });
  assert.equal(Boolean(fine.doc.repos[0].sessions_unread), false);
  const again = accept(fine, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "claude 없음" }] }), { github: true, at: 3 });
  assert.deepEqual(again.doc.repos[0].sessions.map((s) => s.session_id), ["s"]);
});

test("reasons no repo owns belong to the machine", () => {
  const got = accept(null, doc({ problems: [{ repo: null, part: "sessions", ref: "", reason: "가" },
    { repo: "/nowhere", part: "roadmap", ref: "", reason: "나" }, { repo: "/w/sub", part: "epic", ref: "E1", reason: "다" }] }), { github: true, at: 1 });
  assert.deepEqual(problemsOf(got, null).map((p) => p.reason), ["가", "나"]);
  assert.deepEqual(problemsOf(got, got.doc.repos[0]).map((p) => p.reason), ["다"]);
});

test("github notes come from the last collection that asked", () => {
  const asked = accept(null, doc({ problems: [{ repo: "/w", part: "github", ref: "", reason: "일부" }] }), { github: true, at: 1 });
  assert.deepEqual(asked.github_notes["/w/.git"], ["일부"]);
  const later = accept(asked, doc({ github: null, github_state: "skipped" }), { github: false, at: 2 });
  assert.deepEqual(later.github_notes["/w/.git"], ["일부"]);
  const clean = accept(later, doc({}), { github: true, at: 3 });
  assert.deepEqual(clean.github_notes["/w/.git"] ?? [], []);
});

test("a failed github read keeps the last github block", () => {
  const first = accept(null, doc({ github: { login: "me", open_issues: 3, prs: [], prs_more: false } }), { github: true, at: 1 });
  const bad = accept(first, doc({ github: null, github_state: "failed", problems: [{ repo: "/w", part: "github", ref: "", reason: "인증" }] }),
    { github: true, at: 2 });
  assert.equal(bad.doc.repos[0].github.open_issues, 3);
  assert.deepEqual(bad.github_notes["/w/.git"], ["인증"]);
});

test("a failed github read keeps each epic's PRs, merge count and issues too (더한 시험)", () => {      // 결정 13 · B34
  const merged = { state: "merged", merged_at: "2026-05-05T00:00:00Z" };
  const lost = { github: null, github_state: "failed", issues: [], problems: [{ repo: "/w", part: "github", ref: "", reason: "인증" }] };
  const none = () => {                                          // 조회가 실패한 수집 — PR 캐시도 비어 있다
    const out = doc(lost);
    for (const epic of out.repos[0].roadmaps[0].epics) Object.assign(epic, { prs: [], merged: 0 });
    return out;
  };
  const alpha = (state) => state.doc.repos[0].roadmaps[0];
  const seen = (state) => [alpha(state).epics[0].merged, alpha(state).epics[0].prs.map((p) => p.number), alpha(state).issues];
  const first = accept(null, doc({ pr: merged }), { github: true, at: 1 });
  const bad = accept(first, none(), { github: true, at: 2 });
  assert.deepEqual(seen(bad), [1, [7], [{ number: 5 }]]);
  assert.deepEqual(bad.github_notes["/w/.git"], ["인증"]);       // 「이상」 이 붙는 근거는 그대로다
  assert.deepEqual(seen(accept(bad, none(), { github: false, at: 3 })), [1, [7], [{ number: 5 }]]);   // 그다음 수집에도 이어진다
  const back = accept(bad, none(), { github: true, at: 4 });
  assert.deepEqual(seen(back), [1, [7], [{ number: 5 }]]);       // 거듭 실패해도 이어진다
  const read = none();
  Object.assign(read.repos[0], { github: { login: "me", open_issues: 0, prs: [], prs_more: false }, github_state: "ok" });
  read.repos[0].roadmaps[0].epics[0].prs_read = true;
  assert.deepEqual(seen(accept(back, read, { github: true, at: 5 })), [0, [], []]);                   // 읽히면 읽은 대로
  assert.deepEqual(seen(accept(null, none(), { github: true, at: 1 })), [0, [], []]);                 // 앞 값이 없으면 빈 채로
});

test("an epic whose PRs were never read is marked until a GitHub read covers it (더한 시험)", () => {     // 결정 B48
  const noMap = [{ repo: "/w", part: "roadmap", ref: "", reason: "지도 시간 초과" }];
  const unread = (state) => state.doc.repos[0].roadmaps.map((r) => [r.key, r.epics[0].prs_unread === true]);
  const quiet = { github: null, github_state: "skipped" };
  // 지도를 읽지 못한 수집은 GitHub 을 읽었어도 에픽의 PR 을 묻지 않았다
  const first = accept(null, doc({ roadmaps: [], problems: noMap }), { github: true, at: 1 });
  const second = accept(first, doc(quiet), { github: false, at: 2 });
  assert.deepEqual(unread(second), [["alpha", true], ["beta", true]]);
  assert.deepEqual(unread(accept(second, doc(quiet), { github: false, at: 3 })), [["alpha", true], ["beta", true]]);
  const read = accept(second, doc({}), { github: true, at: 4 });
  assert.deepEqual(unread(read), [["alpha", false], ["beta", false]]);
  assert.deepEqual(unread(accept(read, doc(quiet), { github: false, at: 5 })), [["alpha", false], ["beta", false]]);
  assert.deepEqual(unread(accept(read, doc({ github: null, github_state: "failed" }), { github: true, at: 5 })), [["alpha", false], ["beta", false]]);
  assert.deepEqual(unread(accept(null, doc({ github: null, github_state: "failed" }), { github: true, at: 1 })), [["alpha", true], ["beta", true]]);
  // 리더의 기록을 읽지 못한 로드맵 — 이미 읽은 에픽은 앞에서 받은 PR 을 잇고, 읽은 적이 없으면 모르는 것이다
  const lost = doc({ problems: [{ repo: "/w", part: "roadmap", ref: "docs/roadmaps/alpha/roadmap.md", reason: "기계 상태" }] });
  Object.assign(lost.repos[0].roadmaps[0].epics[0], { prs: [], merged: 0, prs_read: false });
  const kept = accept(read, lost, { github: true, at: 6 });
  assert.deepEqual(unread(kept), [["alpha", false], ["beta", false]]);
  assert.deepEqual(kept.doc.repos[0].roadmaps[0].epics[0].prs.map((p) => p.number), [7]);
  assert.deepEqual(unread(accept(null, lost, { github: true, at: 1 })), [["alpha", true], ["beta", false]]);
});

// 브랜치 칸은 수집기가 내는 꼴({ branch, tip })이다.
test("an epic that gained a branch since the last read is marked unread (더한 시험)", () => {
  const collected = (names, over = {}) => {
    const out = doc(over);
    out.repos[0].roadmaps[0].epics[0].branches = names.map((branch) => ({ branch, tip: "c0ffee" }));
    return out;
  };
  const QUIET = { github: null, github_state: "skipped" };
  const unread = (state) => state.doc.repos[0].roadmaps[0].epics[0].prs_unread;
  const read = accept(null, collected(["feature/a"]), { github: true, at: 1 });
  assert.equal(unread(read), undefined);
  for (const [names, want] of [[["feature/b"], true], [["feature/a", "feature/b"], true], [["feature/a"], undefined], [[], undefined]]) {
    const got = accept(read, collected(names, QUIET), { github: false, at: 2 });
    assert.equal(unread(got), want, names.join(" "));
    assert.equal(unread(accept(got, collected(names, QUIET), { github: false, at: 3 })), want, `${names.join(" ")} · 거듭 묻지 않음`);
  }
  assert.equal(unread(accept(read, collected(["feature/a", "feature/b"]), { github: true, at: 2 })), undefined);   // 다시 읽으면 풀린다
  // 브랜치를 알아내지 못한 수집(결정 B51)이 사이에 끼어도 앞에서 읽은 것을 잇는다
  const lost = accept(read, collected([], QUIET), { github: false, at: 2 });
  assert.equal(unread(accept(lost, collected(["feature/a"], QUIET), { github: false, at: 3 })), undefined);
  // 견줄 것은 바로 앞 수집이 아니라 마지막으로 읽은 때의 브랜치다 — 그 사이에 비었어도, 읽을 때 브랜치가 없었어도 새 이름은 새 이름이다
  assert.equal(unread(accept(lost, collected(["feature/a", "feature/b"], QUIET), { github: false, at: 3 })), true);
  const none = accept(null, collected([]), { github: true, at: 1 });
  assert.equal(unread(accept(none, collected([], QUIET), { github: false, at: 2 })), undefined);
  const first = accept(none, collected(["feature/a"], QUIET), { github: false, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
  assert.deepEqual([first.prs_unread, mergeCount({ ...first, prs: [], merged: 0, total: 1 }, false).merged], [true, null]);
});

// 결정 B49 의 표 — 행은 이번 수집, 열은 앞 값과 사실. 수집기가 행마다 prs_read 를 어떻게 내는지는 test_lookout_collect.py 의
// test_prs_read_table 이 같은 이름의 행으로 본다. 칸은 카드의 머지 수 [머지된 수 | null(모름), 전체, 「이상」].
test("what this collection read of an epic's PRs decides its merge count — the whole table (더한 시험)", () => {   // 결정 B34 · B48 · B49
  const two = [1, 2].map((number) => ({ number, state: "merged", opened_at: "A", merged_at: "B", url: null, branch: `b${number}` }));
  const cutNote = [{ repo: "/w", part: "github", ref: "", reason: "일부를 읽지 못했다" }];
  const onRoadmap = [{ repo: "/w", part: "roadmap", ref: "docs/roadmaps/alpha/roadmap.md", reason: "사유" }];
  // truth: GitHub 에 있는 이 에픽의 PR. 답을 받지 못한 행은 PR 캐시(비어 있다)에서만 찾아 빈 목록으로 온다.
  const collected = ({ state, read, problems = [] }, truth) => {
    const out = doc({ github_state: state, problems, ...(state === "ok" ? {} : { github: null }) });
    const prs = read ? truth : [];
    Object.assign(out.repos[0].roadmaps[0].epics[0], { prs, prs_read: read, merged: prs.length, total: 3 });
    return out;
  };
  const OK = { state: "ok", read: true };
  const SKIPPED = { state: "skipped", read: false };
  const count = (state) => {
    const got = mergeCount(state.doc.repos[0].roadmaps[0].epics[0], (state.github_notes["/w/.git"] ?? []).length > 0);
    return [got.merged, got.total, got.atLeast];
  };
  const unknown = [null, 3, false];
  const rows = [
    // 이번 수집, 수집기의 꼴, [앞 값 없음, 앞 값 2/3, 정말 PR 없음 · 앞 값 없음, 정말 PR 없음 · 앞 값 2/3]
    ["GitHub 묻지 않음", SKIPPED, [unknown, [2, 3, false], unknown, [2, 3, false]]],
    ["첫 질의 실패", { state: "failed", read: false, problems: cutNote }, [unknown, [2, 3, true], unknown, [2, 3, true]]],
    ["뒤 질의 끊김 — 이 에픽의 답이 없다", { state: "ok", read: false, problems: cutNote }, [unknown, [2, 3, true], unknown, [2, 3, true]]],
    ["뒤 질의 끊김 — 이 에픽의 답은 받았다", { ...OK, problems: cutNote }, [[2, 3, true], [2, 3, true], [0, 3, true], [0, 3, true]]],
    ["성공", OK, [[2, 3, false], [2, 3, false], [0, 3, false], [0, 3, false]]],
    ["machine_error", { state: "ok", read: false, problems: onRoadmap }, [unknown, [2, 3, false], unknown, [2, 3, false]]],
    ["지휘 표지만 못 읽음", { ...OK, problems: onRoadmap }, [[2, 3, false], [2, 3, false], [0, 3, false], [0, 3, false]]],
  ];
  for (const [name, how, want] of rows) {
    const github = how.state !== "skipped";
    const before = accept(null, collected(OK, two), { github: true, at: 1 });
    for (const [i, [prev, truth]] of [[null, two], [before, two], [null, []], [before, []]].entries()) {
      const got = accept(prev, collected(how, truth), { github, at: 2 });
      assert.deepEqual(count(got), want[i], `${name} · 열 ${i + 1}`);
      const quiet = accept(got, collected(SKIPPED, truth), { github: false, at: 3 });       // 그다음 --no-github 수집에도 그대로다
      assert.deepEqual(count(quiet), want[i], `${name} 뒤 묻지 않음 · 열 ${i + 1}`);
    }
  }
});

// 위 표의 이어지는 행 — 한 브랜치의 PR 이 한 쪽에 다 들어오지 않은 수집. 수집기가 이 꼴(prs_read 거짓 · 온 PR 은 실림 · github
// 사유 한 줄)을 내는지는 test_lookout_collect.py 의 test_a_branch_with_more_prs_than_one_page_is_a_github_reason 이 본다.
// 칸은 보드 카드의 머지 수 [머지된 수 | null(모름), 전체, 「이상」].
test("a branch with more PRs than one page: the card says at least or unknown, and the reason stays (더한 시험)", () => {   // 설계 §8(B34 를 넓힌 것) · 결정 B48 · B49
  const prs = (n, state) => [...Array(n).keys()].map((i) => ({ number: i + 1, state, opened_at: "A", merged_at: null, url: null, branch: "feature/one" }));
  const why = "PR 이 많아 일부만 읽은 브랜치: feature/one";
  const collected = (epic, over = {}) => {
    const out = doc(over);
    Object.assign(out.repos[0].roadmaps[0].epics[0], { merged: epic.prs.filter((p) => p.state === "merged").length, total: 12, ...epic });
    return out;
  };
  const cut = (got, problems = [{ repo: "/w", part: "github", ref: "", reason: why }]) => collected({ prs: got, prs_read: false }, { problems });
  const quiet = () => collected({ prs: [], prs_read: false }, { github: null, github_state: "skipped" });
  const seen = (state) => {
    const { merged, total, atLeast } = lanes(new Map([[null, state]]), [])[0].columns.build[0].count;
    return [[merged, total, atLeast], state.github_notes["/w/.git"]];
  };
  const all = accept(null, collected({ prs: prs(10, "merged"), prs_read: true }), { github: true, at: 1 });
  assert.deepEqual(seen(all), [[10, 12, false], []]);             // 양성 대조 — 10개를 다 읽었다
  const rows = [
    // 에픽, 앞 값, 온 PR, 카드
    ["앞에서 다 읽은 적이 있다", all, prs(10, "merged"), [10, 12, true]],
    ["앞에서 다 읽은 적이 있다 — 온 것에 머지가 없다", all, prs(10, "closed").map((p) => ({ ...p, number: p.number + 10 })), [10, 12, true]],
    ["앞에서 다 읽은 적이 없다", null, prs(10, "merged"), [10, 12, true]],
    ["처음부터 잘렸고 온 것에 머지가 없다", null, prs(10, "closed"), [null, 12, false]],
  ];
  for (const [name, before, got, card] of rows) {
    const asked = accept(before, cut(got), { github: true, at: 2 });
    assert.deepEqual(seen(asked), [card, [why]], name);
    const next = accept(asked, quiet(), { github: false, at: 3 });
    assert.deepEqual(seen(next), [card, [why]], `${name} · 그다음 묻지 않음`);
    assert.deepEqual(seen(accept(next, quiet(), { github: false, at: 4 })), [card, [why]], `${name} · 거듭 묻지 않음`);
    const read = accept(next, collected({ prs: prs(11, "merged"), prs_read: true }), { github: true, at: 5 });
    assert.deepEqual(seen(read), [[11, 12, false], []], `${name} · 다 읽음`);
  }
  assert.deepEqual(seen(accept(all, cut(prs(10, "merged"), []), { github: true, at: 2 })), [[10, 12, false], []]);   // 짝 — 「이상」 은 사유 줄에서 온다
});

// 위 표의 이어지는 행 — 상태 계산이 에픽의 브랜치를 알아내지 못한 수집. 수집기가 이 꼴(단계 「알 수 없음」 · 브랜치 없음 ·
// prs_read 거짓, 레포 설정이 깨지면 로드맵 없음)을 내는지는 test_lookout_collect.py 의
// test_prs_read_when_the_roadmap_cannot_be_read 가 같은 이름의 행으로 본다.
// 칸은 카드의 머지 수 [머지된 수 | null(모름), 전체, 「이상」] — 그리지 않으면 null.
test("an epic whose branches could not be computed keeps what was read, and its card shows no count until then (더한 시험)", () => {   // 결정 B51 · B52
  const two = [1, 2].map((number) => ({ number, state: "merged", opened_at: "A", merged_at: "B", url: null, branch: `b${number}` }));
  const why = (ref) => [{ repo: "/w", part: "roadmap", ref, reason: "사유" }];
  const collected = (epic, over = {}) => {
    const out = doc(over);
    if (out.repos[0].roadmaps[0]) Object.assign(out.repos[0].roadmaps[0].epics[0], epic);
    return out;
  };
  const QUIET = { github: null, github_state: "skipped" };
  const answered = (prs) => collected({ prs, prs_read: true, merged: prs.length, total: 3 });
  const quiet = () => collected({ prs: [], prs_read: false, merged: 0, total: 3 }, QUIET);
  const unknown = (over = {}) => collected({ stage: "알 수 없음", prs: [], prs_read: false, merged: 0, total: 0 },
    { problems: why("docs/roadmaps/alpha/roadmap.md"), ...over });
  const noMap = (over = {}) => collected({}, { roadmaps: [], problems: why(""), ...over });
  const gone = (problems) => (over = {}) => {                                            // 로드맵은 왔는데 그 에픽이 없다
    const out = doc({ problems, ...over });
    out.repos[0].roadmaps[0].epics = [];
    return out;
  };
  const lost = gone(why("docs/roadmaps/alpha/roadmap.md"));
  const count = (state) => {
    const epic = state.doc.repos[0].roadmaps[0]?.epics[0];
    const got = epic ? mergeCount(epic, (state.github_notes["/w/.git"] ?? []).length > 0) : null;
    return got && [got.merged, got.total, got.atLeast];
  };
  const read = accept(null, answered(two), { github: true, at: 1 });
  const none = accept(null, answered([]), { github: true, at: 1 });
  const rows = [
    // 깨진 수집, 앞 값, 깨진 동안, 고친 뒤 묻지 않은 수집
    ["로드맵 형식 깨짐 · 앞 값 2/3", unknown, read, null, [2, 3, false]],
    ["로드맵 형식 깨짐 · 정말 PR 없음(0/3)", unknown, none, null, [0, 3, false]],
    ["로드맵 형식 깨짐 · 앞 값 없음", unknown, null, null, [null, 3, false]],
    ["에픽 제목 깨짐 · 앞 값 2/3", lost, read, null, [2, 3, false]],
    ["에픽 제목 깨짐 · 정말 PR 없음(0/3)", lost, none, null, [0, 3, false]],
    ["에픽 제목 깨짐 · 앞 값 없음", lost, null, null, [null, 3, false]],
    ["짝 — 사유 없이 사라진 에픽은 지운 것이다", gone([]), read, null, [null, 3, false]],
    ["짝 — 다른 로드맵의 사유", gone(why("docs/roadmaps/beta/roadmap.md")), read, null, [null, 3, false]],
    ["설정 오류 — 레포 설정 · 앞 값 2/3", noMap, read, [2, 3, false], [2, 3, false]],
    ["설정 오류 — 레포 설정 · 앞 값 없음", noMap, null, null, [null, 3, false]],
  ];
  for (const [name, broken, before, during, after] of rows) {
    const bad = accept(before, broken(), { github: true, at: 2 });
    assert.deepEqual(count(bad), during, `${name} · 깨진 동안`);
    if (broken === unknown) {                                                             // 보드가 붙이는 머지 수도 같다
      const [alpha] = lanes(new Map([[null, bad]]), []);
      assert.deepEqual(alpha.unknown.map((e) => [e.id, e.count]), [["E1", null]], `${name} · 보드`);
    }
    const still = accept(bad, broken(QUIET), { github: false, at: 3 });                  // 깨진 채 거듭 수집해도 그대로다
    assert.deepEqual(count(still), during, `${name} · 깨진 채 묻지 않음`);
    for (const [from, state] of [["바로", bad], ["거듭 깨진 뒤", still]]) {
      const fixed = accept(state, quiet(), { github: false, at: 4 });
      assert.deepEqual(count(fixed), after, `${name} · 고친 뒤 묻지 않음 · ${from}`);
      assert.deepEqual(count(accept(fixed, quiet(), { github: false, at: 5 })), after, `${name} · 그다음 묻지 않음 · ${from}`);
      assert.deepEqual(count(accept(fixed, answered(two), { github: true, at: 6 })), [2, 3, false], `${name} · 다시 읽음 · ${from}`);
    }
  }
});

test("a merge only the conductor's record knows is never dropped, and an old collector reads as not answered (더한 시험)", () => {
  const merged = (number) => ({ number, state: "merged", opened_at: null, merged_at: null, url: null, branch: `b${number}` });
  const with_ = (prs, over = {}) => {
    const out = doc({ github: null, github_state: "skipped", ...over });
    Object.assign(out.repos[0].roadmaps[0].epics[0], { prs, merged: prs.length, total: 3 });
    return out;
  };
  const epic = (state) => state.doc.repos[0].roadmaps[0].epics[0];
  const first = accept(null, with_([merged(1)]), { github: false, at: 1 });
  assert.deepEqual(mergeCount(epic(first), false), { merged: 1, total: 3, over: false, atLeast: true });
  const read = accept(null, with_([merged(1)], { github_state: "ok", prs_read: true }), { github: true, at: 1 });
  const more = epic(accept(read, with_([merged(2)]), { github: false, at: 2 }));                 // 그 뒤 리더가 하나 더 적었다
  assert.deepEqual([more.merged, more.prs.map((p) => p.number)], [2, [2, 1]]);
  const old = with_([], { schema: 1, github_state: "ok" });                                      // 옛 수집기 — 칸이 없다
  for (const roadmap of old.repos[0].roadmaps) for (const e of roadmap.epics) delete e.prs_read;
  assert.equal(mergeCount(epic(accept(null, old, { github: true, at: 1 })), false).merged, null);
  assert.equal(epic(accept(read, old, { github: true, at: 2 })).merged, 1);
});

test("failed keeps the document and says why; notFound has no document", () => {   // Review Focus 2
  const first = accept(null, doc({}), { github: true, at: 1 });
  const bad = failed(first, "출력이 JSON 이 아니다");
  assert.deepEqual([bad.doc === first.doc, bad.error, bad.github_at], [true, "출력이 JSON 이 아니다", 1]);
  assert.equal(failed(null, "x").doc, null);
  const none = notFound(null, ["/a", "/b"], "설치 기록 없음");
  assert.deepEqual([none.doc, none.missing.folders], [null, ["/a", "/b"]]);
});

test("unknown fields and missing lists do not throw", () => {                     // AC17 — 아는 칸만
  const odd = { schema: 9, collected_at: "x", repos: [{ common: "/w/.git", extra: 1 }], brand_new: {} };
  const got = accept(null, odd, { github: true, at: 1 });
  assert.equal(got.schema, "newer");
  assert.deepEqual(problemsOf(got, got.doc.repos[0]), []);
});

// ── 더한 시험 ────────────────────────────────────────────────────────────────

test("more: a reason that names one roadmap keeps only that one", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const got = accept(first, doc({ roadmaps: [], problems: [{ repo: "/w", part: "roadmap", ref: "docs/roadmaps/beta/roadmap.md", reason: "멈춤" }] }),
    { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, r.stale]), [["beta", true]]);
});

test("more: reasons of no repo or of another part keep nothing", () => {
  const first = accept(null, doc({ sessions: [{ pid: 1, session_id: "s" }] }), { github: true, at: 1 });
  const got = accept(first, doc({ roadmaps: [], sessions: [], problems: [
    { repo: "/nowhere", part: "roadmap", ref: "", reason: "가" }, { repo: null, part: "roadmap", ref: "", reason: "나" },
    { repo: "/w", part: "epic", ref: "", reason: "다" }, { repo: "/nowhere", part: "sessions", ref: "", reason: "라" },
    { repo: "/w", part: "session", ref: "s field", reason: "마" }] }), { github: false, at: 2 }).doc.repos[0];
  assert.deepEqual(got.roadmaps, []);
  assert.deepEqual([Boolean(got.sessions_unread), got.sessions], [false, []]);
});

test("more: a no-github collection keeps each roadmap's issues and each epic's PR by key", () => {
  const first = accept(null, doc({ issues: [{ number: 12 }], beta_pr: { url: "https://github.com/o/r/pull/99" } }), { github: true, at: 1 });
  const next = accept(first, doc({ roadmaps: ["beta", "alpha"], github: null, github_state: "skipped", issues: [],
    pr: { opened_at: null, merged_at: "2026-05-05T00:00:00Z", url: null }, beta_pr: { opened_at: null, merged_at: null, url: null } }),
    { github: false, at: 2 }).doc.repos[0].roadmaps;
  const [beta, alpha] = next;
  assert.deepEqual([beta.key, beta.issues, alpha.key, alpha.issues], ["beta", [{ number: 21 }], "alpha", [{ number: 12 }]]);
  assert.deepEqual([beta.epics[0].prs[0].opened_at, beta.epics[0].prs[0].merged_at, beta.epics[0].prs[0].url],
    ["2026-03-03T00:00:00Z", "2026-03-04T00:00:00Z", "https://github.com/o/r/pull/99"]);
  assert.deepEqual([alpha.epics[0].prs[0].opened_at, alpha.epics[0].prs[0].merged_at, alpha.epics[0].prs[0].url],
    ["2026-02-02T00:00:00Z", "2026-05-05T00:00:00Z", "https://github.com/o/r/pull/7"]);
});

test("more: a github collection does not carry github values over", () => {
  const first = accept(null, doc({ github: { login: "me", open_issues: 3, prs: [], prs_more: false }, issues: [{ number: 12 }] }), { github: true, at: 1 });
  const next = accept(first, doc({ issues: [], pr: { opened_at: null } }), { github: true, at: 2 });
  const repo = next.doc.repos[0];
  assert.deepEqual([repo.github.open_issues, repo.github_state, repo.roadmaps[0].issues, repo.roadmaps[0].epics[0].prs[0].opened_at],
    [1, "ok", [], null]);
  assert.equal(next.github_at, 2);
});

test("more: accept leaves the received document as it was", () => {
  const first = accept(null, doc({ sessions: [{ pid: 1, session_id: "s" }] }), { github: true, at: 1 });
  const blank = doc({ name: null, top: null, roadmaps: ["alpha"], github: null, github_state: "skipped", github_url: null,
    pr: { opened_at: null, merged_at: null, url: null },
    problems: [{ repo: "/w/sub", part: "roadmap", ref: "", reason: "가" }, { repo: null, part: "sessions", ref: "", reason: "나" }] });
  const before = JSON.stringify(blank);
  accept(first, blank, { github: false, at: 2 });
  assert.equal(JSON.stringify(blank), before);
});

test("more: the top and a received folder that is not the top both own a reason", () => {
  const got = accept(null, doc({ folders: ["/w/sub"], problems: [{ repo: "/w", part: "epic", ref: "E1", reason: "가" },
    { repo: "/w/sub", part: "epic", ref: "E1", reason: "나" }] }), { github: true, at: 1 });
  assert.deepEqual(problemsOf(got, got.doc.repos[0]).map((p) => p.reason), ["가", "나"]);
  assert.deepEqual(problemsOf(got, null), []);
});

test("more: a blank repo with no last value does not own reasons of no repo", () => {
  const got = accept(null, doc({ name: null, top: null, problems: [{ repo: null, part: "sessions", ref: "", reason: "가" }] }),
    { github: true, at: 1 });
  assert.deepEqual(problemsOf(got, null).map((p) => p.reason), ["가"]);
  assert.deepEqual(problemsOf(got, got.doc.repos[0]), []);
});

test("more: epics and PRs are matched by id and number inside a roadmap", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const next = doc({ github: null, github_state: "skipped", pr: { opened_at: null, url: null } });
  const alpha = next.repos[0].roadmaps[0];
  const fresh = { number: 8, state: "open", opened_at: null, merged_at: null, url: null, branch: "feature/new" };
  alpha.epics = [{ id: "E0", title: "zero", stage: "PR", prs: [{ ...alpha.epics[0].prs[0] }] },
    { ...alpha.epics[0], prs: [fresh, alpha.epics[0].prs[0]] }];
  const [e0, e1] = accept(first, next, { github: false, at: 2 }).doc.repos[0].roadmaps[0].epics;
  assert.deepEqual([e0.id, e0.prs[0].opened_at, e0.prs[0].url], ["E0", null, null]);
  assert.deepEqual(e1.prs.map((p) => [p.number, p.opened_at, p.url]),
    [[8, null, null], [7, "2026-02-02T00:00:00Z", "https://github.com/o/r/pull/7"]]);
});

test("more: github notes hold only this collection's github reasons, per repo", () => {
  const asked = accept(null, doc({ problems: [{ repo: "/w", part: "github", ref: "", reason: "가" },
    { repo: "/w", part: "epic", ref: "", reason: "나" }, { repo: "/nowhere", part: "github", ref: "", reason: "다" }] }), { github: true, at: 1 });
  assert.deepEqual(asked.github_notes["/w/.git"], ["가"]);
  const elsewhere = accept(asked, doc({ common: "/elsewhere/.git", top: "/e", folders: ["/e"] }), { github: true, at: 2 });
  assert.deepEqual(Object.keys(elsewhere.github_notes), ["/elsewhere/.git"]);
});

test("more: failed keeps the github notes; notFound says why", () => {
  const asked = accept(null, doc({ problems: [{ repo: "/w", part: "github", ref: "", reason: "가" }] }), { github: true, at: 1 });
  assert.deepEqual(failed(asked, "x").github_notes["/w/.git"], ["가"]);
  assert.equal(notFound(null, ["/a"], "설치 기록 없음").missing.why, "설치 기록 없음");
});

test("more: a repo-wide reason does not double a roadmap that came back", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const got = accept(first, doc({ roadmaps: ["alpha"], problems: [{ repo: "/w", part: "roadmap", ref: "", reason: "기본 브랜치 없음" }] }),
    { github: false, at: 2 }).doc.repos[0].roadmaps;
  assert.deepEqual(got.map((r) => [r.key, Boolean(r.stale)]), [["alpha", false], ["beta", true]]);
});

test("more: a name, top or link that came back is not replaced by the last one", () => {
  const first = accept(null, doc({}), { github: true, at: 1 });
  const repo = accept(first, doc({ name: "w2", top: "/w2", github_url: "https://github.com/o/r2" }), { github: false, at: 2 }).doc.repos[0];
  assert.deepEqual([repo.name, repo.top, repo.github_url], ["w2", "/w2", "https://github.com/o/r2"]);
});

// ── 마지막 리뷰 뒤 더한 시험 ────────────────────────────────────────────────

// 리뷰 I1 — GitHub 을 묻지 않은 수집은 PR 을 기계 상태의 PR 캐시에서만 찾는다. 캐시에 줄이 없는 에픽은 `prs: []` ·
// `merged: 0` 으로 온다. 앞 수집이 GitHub 에서 읽은 PR 과 머지 수를 잇는다.
test("more: a no-github collection keeps an epic's PRs and merge count the cache does not have", () => {
  const asked = doc({ pr: { state: "merged", merged_at: "2026-02-03T00:00:00Z" } });
  asked.repos[0].roadmaps[0].epics[0].merged = 1;
  asked.repos[0].roadmaps[0].epics[0].total = 1;
  const first = accept(null, asked, { github: true, at: 1 });
  const cacheOnly = doc({ github: null, github_state: "skipped" });
  Object.assign(cacheOnly.repos[0].roadmaps[0].epics[0], { prs: [], merged: 0, total: 1 });
  const e1 = accept(first, cacheOnly, { github: false, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
  assert.deepEqual([e1.merged, e1.total, e1.prs.map((p) => [p.number, p.state])], [1, 1, [[7, "merged"]]]);
});

test("more: a no-github collection keeps a PR state it could not tell; a known one wins, but a merge is never undone", () => {
  const asked = doc({ pr: { state: "merged" } });
  asked.repos[0].roadmaps[0].epics[0].merged = 1;
  const first = accept(null, asked, { github: true, at: 1 });
  const unknown = doc({ github: null, github_state: "skipped", pr: { state: "unknown", opened_at: null, url: null } });
  unknown.repos[0].roadmaps[0].epics[0].merged = 0;
  const kept = accept(first, unknown, { github: false, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
  assert.deepEqual([kept.merged, kept.prs[0].state], [1, "merged"]);
  const later = (state, github_state) => {                      // 리더의 PR 기록이 아는 상태만 온 수집
    const out = doc({ github: null, github_state, pr: { state, opened_at: null, url: null } });
    out.repos[0].roadmaps[0].epics[0].merged = 0;
    return out;
  };
  const open = accept(null, doc({ pr: { state: "open" } }), { github: true, at: 1 });
  const own = accept(open, later("closed", "skipped"), { github: false, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
  assert.equal(own.prs[0].state, "closed");
  for (const [github, state] of [[false, "skipped"], [true, "failed"]]) {                          // 기록이 낡아 아직 「열림」 이다
    const e1 = accept(first, later("open", state), { github, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
    assert.deepEqual([e1.merged, e1.prs[0].state], [1, "merged"], state);
  }
});

test("more: a github collection does not keep PRs the new answer left out", () => {
  const asked = doc({ pr: { state: "merged" } });
  asked.repos[0].roadmaps[0].epics[0].merged = 1;
  const first = accept(null, asked, { github: true, at: 1 });
  const again = doc({});
  Object.assign(again.repos[0].roadmaps[0].epics[0], { prs: [], merged: 0 });
  const e1 = accept(first, again, { github: true, at: 2 }).doc.repos[0].roadmaps[0].epics[0];
  assert.deepEqual([e1.merged, e1.prs], [0, []]);
});

// 리뷰 I3 — 「n초 전 갱신」 은 자료를 받은 때부터 센다. 실패 · 찾지 못함은 받은 때를 바꾸지 않는다.
test("more: failed and notFound keep when the last document came, null if none came", () => {
  const first = accept(null, doc({}), { github: true, at: 1000 });
  assert.deepEqual([failed(first, "x").at, failed(null, "x").at], [1000, null]);
  assert.deepEqual([notFound(first, ["/a"], "y").at, notFound(null, ["/a"], "y").at], [1000, null]);
});

test("more: receivedAt is the latest time a machine holding a document got it", () => {
  const got = accept(null, doc({}), { github: true, at: 1000 });
  const later = accept(null, doc({}), { github: true, at: 3000 });
  assert.equal(receivedAt(new Map()), null);
  assert.equal(receivedAt(new Map([[null, failed(null, "x")], ["lab", notFound(null, [], "y")]])), null);
  assert.equal(receivedAt(new Map([[null, failed(got, "x")], ["lab", notFound(null, [], "y")]])), 1000);
  assert.equal(receivedAt(new Map([[null, got], ["lab", later]])), 3000);
  // 자료가 없는 상태의 때는 보지 않는다 — 앞 자료가 있던 머신이 찾지 못함이 된 경우도
  assert.equal(receivedAt(new Map([[null, got], ["lab", { ...notFound(later, [], "y"), at: 9000 }]])), 1000);
});

// 리뷰 I4 — 「불러오는 중」 은 첫 수집이 아직 끝나지 않은 머신이 있을 때.
test("more: firstPending is a machine with folders whose first collection has not finished", () => {
  const got = accept(null, doc({}), { github: true, at: 1 });
  const folders = new Map([[null, ["/w"]], ["lab", ["/s"]]]);
  assert.equal(firstPending(folders, new Map()), true);
  assert.equal(firstPending(folders, new Map([[null, got]])), true);
  assert.equal(firstPending(folders, new Map([[null, got], ["lab", notFound(null, ["/s"], "y")]])), false);
  assert.equal(firstPending(new Map(), new Map()), false);
});

// 리뷰 Minor 2 — 「이전 내용을 보여 줍니다」 는 앞 수집의 세션을 실제로 이었을 때만. 첫 수집에서 세션을 싣다 멈추면
// 이번에 실은 세션이 남지만 이은 것이 아니다.
test("more: sessions_kept marks only sessions carried over from the last collection", () => {
  const cut = [{ repo: "/w", part: "sessions", ref: "", reason: "멈춤" }];
  const firstTime = accept(null, doc({ sessions: [{ pid: 1, session_id: "s" }], problems: cut }), { github: true, at: 1 }).doc.repos[0];
  assert.deepEqual([firstTime.sessions_unread, Boolean(firstTime.sessions_kept), firstTime.sessions.length], [true, false, 1]);
  const before = accept(null, doc({ sessions: [{ pid: 2, session_id: "t" }] }), { github: true, at: 1 });
  const carried = accept(before, doc({ sessions: [], problems: cut }), { github: false, at: 2 }).doc.repos[0];
  assert.deepEqual([carried.sessions_unread, carried.sessions_kept, carried.sessions.map((x) => x.session_id)], [true, true, ["t"]]);
  const fine = accept(before, doc({ sessions: [] }), { github: false, at: 3 }).doc.repos[0];
  assert.equal(Boolean(fine.sessions_kept), false);
});

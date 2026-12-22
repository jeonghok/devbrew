// Lookout 화면이 터미널과 세션을 잇고 역할 · 맡은 곳 · 수를 내는 sessions.js 의 시험(화면 껍데기 계획 Task 10).
//
// 「계획이 정한 테스트」 는 계획 Task 10 Step 1 · Task 16 Step 1 의 것이다(계획 글의 `state(…)` 는 여기서 `states(…)` 다).
// Task 16 의 시험은 계획 글의 `grouped` 를 `sessionGroups` 로 부른다(지휘 판정 C9 — github.js 의 `grouped` 와 겹친다).
// 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을 찾아 더했다.
//
// 도우미 term(address, over) 의 기본값 — 인자로 받은 칸만 덮어쓴다(판정 C20):
//   machine   주소의 머신 이름(shape.js 의 machineOf — "mac2/t1" 이면 "mac2", "t1" 이면 null)
//   pid null · cwd "/w" · branch null · name 주소 · parent null · role null · epic null
//   status "idle" · since null · reason_kind null · reason_text null · records [] · space null · tab null
// 도우미 states(over) — 이 컴퓨터(열쇠 null) 하나의 MachineState 를 담은 Map:
//   레포 하나    name "w" · common "/w/.git" · top "/w" · folders ["/w", "/w/x"]
//   로드맵 alpha conductor_session "s-cond" · 에픽 E1 브랜치 "feature/one" · E2 브랜치 "feature/two"
//   로드맵 beta  conductor_session null · 에픽 E1 브랜치 "feature/b-one"(덮어쓰기: betaBranch)
//   sessions    { pid: 10, session_id: "s-cond" } · { pid: 11, session_id: "s-w1" } · { pid: 12, session_id: "s-plain" }
//               (덮어쓰기: extraSession — 그 pid 의 { session_id: "s-extra" } 를 하나 더)
//               (그 밖의 칸 waiting_for · question 은 null)
//   collected_at "2026-01-01T00:00:00Z" · problems [] · 그 밖의 MachineState 칸은 store.js 가 내는 빈 값
// 도우미 machine(sessions, over) — 위 레포와 같은 꼴의 MachineState 하나(states 가 쓴다).
// 지어낸 값만 쓴다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_sessions.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { machineOf } from "../herdr/lookout/shape.js";
import { accept } from "../herdr/lookout/store.js";
import { sessions, counts, conductorGone, sessionGroups } from "../herdr/lookout/sessions.js";
import { options } from "../herdr/lookout/waiting.js";

function term(address, over = {}) {
  return {
    address, machine: machineOf(address), pid: null, cwd: "/w", branch: null, name: address, parent: null,
    role: null, epic: null, status: "idle", since: null, reason_kind: null, reason_text: null, records: [],
    space: null, tab: null, ...over,
  };
}

const SESSIONS = [{ pid: 10, session_id: "s-cond" }, { pid: 11, session_id: "s-w1" }, { pid: 12, session_id: "s-plain" }];

function docOf(sessionList, over = {}) {
  return {
    schema: 2, collected_at: "2026-01-01T00:00:00Z", skipped: [], problems: [],
    repos: [{
      name: "w", common: "/w/.git", top: "/w", folders: ["/w", "/w/x"], github: null, github_state: "skipped",
      roadmaps: [
        { key: "alpha", conductor_session: "s-cond", epics: [
          { id: "E1", branches: [{ branch: "feature/one", tip: null }] },
          { id: "E2", branches: [{ branch: "feature/two", tip: null }] }] },
        { key: "beta", conductor_session: null, epics: [
          { id: "E1", branches: [{ branch: over.betaBranch ?? "feature/b-one", tip: null }] }] },
      ],
      sessions: [...sessionList, ...(over.extraSession == null ? [] : [{ pid: over.extraSession, session_id: "s-extra" }])]
        .map((x) => ({ waiting_for: null, question: null, ...x })),
    }],
  };
}

function machine(sessionList, over = {}) {
  return { doc: docOf(sessionList, over), at: 0, github_at: null, schema: "same", error: null, missing: null, github_notes: {} };
}

function states(over = {}) {
  return new Map([[null, machine(SESSIONS, over)]]);
}

// ---- 계획이 정한 테스트 ----

test("roles: conductor by the mark, worker by the label, the rest are sessions", () => {      // AC6
  const got = sessions([term("t1", { pid: 10 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
                        term("t3", { pid: 12 })], states());
  assert.deepEqual(got.map((s) => [s.address, s.role_kind, s.roadmap, s.epic_id]),
    [["t1", "conductor", "alpha", null], ["t2", "worker", "alpha", "E2"], ["t3", "session", null, null]]);
});

test("a conductor without workers is still a conductor", () => {                              // AC6
  assert.equal(sessions([term("t1", { pid: 10 })], states())[0].role_kind, "conductor");
});

test("a worker whose parent is not a live conductor has no roadmap", () => {                  // AC29 · B24
  const orphan = sessions([term("t2", { pid: 11, role: "worker", epic: "E1", parent: "t9" })], states())[0];
  assert.deepEqual([orphan.role_kind, orphan.roadmap, orphan.epic_id, orphan.repo.common], ["worker", null, null, "/w/.git"]);
  const underPlain = sessions([term("t3", { pid: 12 }), term("t2", { pid: 11, role: "worker", epic: "E1", parent: "t3" })], states())[1];
  assert.equal(underPlain.roadmap, null);
});

test("a plain session is tied to an epic only by an unambiguous branch", () => {              // §7
  const tied = sessions([term("t3", { pid: 12, branch: "feature/two" })], states())[0];
  assert.deepEqual([tied.roadmap, tied.epic_id, tied.guessed], ["alpha", "E2", true]);
  const twice = states({ betaBranch: "feature/two" });                                        // 두 로드맵에 같은 브랜치
  assert.equal(sessions([term("t3", { pid: 12, branch: "feature/two" })], twice)[0].epic_id, null);
});

test("pid joins only inside the same machine", () => {                                        // Review Focus 3
  const got = sessions([term("mac2/t1", { pid: 10 })], states())[0];
  assert.deepEqual([got.record, got.role_kind, got.repo], [null, "session", null]);
});

test("terminals that are neither agents nor known sessions are not listed", () => {
  const got = sessions([term("t7", { pid: 999, status: null }), term("t8", { pid: 12, status: null })], states());
  assert.deepEqual(got.map((s) => s.address), ["t8"]);          // 수집기가 아는 세션은 상태를 몰라도 보인다
});

test("counts leave out sessions with no reported status", () => {                             // §7
  const got = counts(sessions([term("t1", { pid: 10, status: "blocked" }), term("t2", { pid: 11, status: "working" }),
                               term("t3", { pid: 12, status: null }), term("t4", { status: "done" })], states()));
  assert.deepEqual(got, { blocked: 1, working: 1, done: 1 });
});

test("conductorGone — and never when the sessions could not be read", () => {
  const alive = states();
  const gone = new Map([[null, machine(SESSIONS.filter((x) => x.session_id !== "s-cond"))]]);
  const [repo, left] = [alive, gone].map((m) => m.get(null).doc.repos[0]);
  const alpha = repo.roadmaps[0];
  assert.equal(conductorGone(left, alpha, sessions([term("t3", { pid: 12 })], gone)), true);
  assert.equal(conductorGone(repo, alpha, sessions([term("t1", { pid: 10 })], alive)), false);
  assert.equal(conductorGone(repo, alpha, sessions([term("t3", { pid: 12 })], alive)), false);   // herdr 터미널에 없어도 수집기는 안다
  assert.equal(conductorGone(left, { key: "x", conductor_session: null }, []), false);
  assert.equal(conductorGone({ ...left, sessions_unread: true }, alpha, []), false);
});

test("grouped: repo › roadmap, conductors lead their workers, strays go last", () => {      // AC7 · AC29
  const list = sessions([term("t3", { pid: 12 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
                         term("t1", { pid: 10 }), term("t5", { status: "working", cwd: "/elsewhere" }),
                         term("t6", { pid: 13, role: "worker", epic: "E1", parent: "t9" })], states({ extraSession: 13 }));
  const got = sessionGroups(list, states({ extraSession: 13 }));
  assert.deepEqual(got.map((g) => [g.repo?.common ?? null, g.roadmap, g.rows.map((r) => [r.session.address, r.depth])]), [
    ["/w/.git", "alpha", [["t1", 0], ["t2", 1]]],
    ["/w/.git", null, [["t3", 0], ["t6", 0]]],              // 로드맵을 알 수 없는 담당자는 여기에만
    [null, null, [["t5", 0]]],
  ]);
});

// ---- 더한 시험 ----

test("a worker in another repo is not tied to that repo's roadmap of the same name (더한 시험)", () => {   // AC7 · AC29 · §2
  // 이 컴퓨터의 두 레포 · 다른 머신의 레포에 모두 로드맵 alpha 와 에픽 E2 가 있다. 지휘자는 /w 의 alpha 를 맡는다.
  const other = machine([{ pid: 21, session_id: "s-o" }]);
  Object.assign(other.doc.repos[0], { common: "/o/.git", top: "/o", folders: ["/o"] });
  const here = machine(SESSIONS);
  here.doc.repos.push(other.doc.repos[0]);
  const all = new Map([[null, here], ["mac2", machine([{ pid: 31, session_id: "s-far" }])]]);
  const worker = { role: "worker", epic: "E2", parent: "t1" };
  const list = sessions([term("t1", { pid: 10 }), term("t2", { pid: 11, ...worker }), term("t3", { pid: 21, cwd: "/o", ...worker }),
                         term("mac2/t4", { pid: 31, ...worker })], all);
  assert.deepEqual(list.map((s) => [s.address, s.repo.common, s.role_kind, s.roadmap, s.epic_id]), [
    ["t1", "/w/.git", "conductor", "alpha", null], ["t2", "/w/.git", "worker", "alpha", "E2"],
    ["t3", "/o/.git", "worker", null, null], ["mac2/t4", "/w/.git", "worker", null, null]]);
  assert.deepEqual(sessionGroups(list, all).map((g) => [g.machine, g.repo.common, g.roadmap, g.rows.map((r) => r.session.address)]), [
    [null, "/w/.git", "alpha", ["t1", "t2"]], [null, "/o/.git", null, ["t3"]], ["mac2", "/w/.git", null, ["mac2/t4"]]]);
});

test("same pid on two machines joins each machine's own record (더한 시험)", () => {       // Review Focus 3
  // mac2 에도 pid 10 이 있고 거기서는 지휘자 번호가 아니다 — 이 컴퓨터의 지휘자 기록이 넘어가면 안 된다.
  const both = new Map([...states(), ["mac2", machine([{ pid: 10, session_id: "s-far" }])]]);
  const [here, far] = sessions([term("t1", { pid: 10 }), term("mac2/t1", { pid: 10 })], both);
  assert.deepEqual([here.record.session_id, here.role_kind, here.repo], ["s-cond", "conductor", { machine: null, common: "/w/.git" }]);
  assert.deepEqual([far.record.session_id, far.role_kind, far.repo], ["s-far", "session", { machine: "mac2", common: "/w/.git" }]);
});

test("Session keeps every Term value and adds its own (더한 시험)", () => {
  const t = term("t3", { pid: 12, branch: "main", status: "working", since: 5, reason_text: "x", records: [{ id: "r" }] });
  const [s] = sessions([t], states());
  for (const [k, v] of Object.entries(t)) assert.deepEqual(s[k], v, k);
  assert.deepEqual([s.record, s.guessed], [{ pid: 12, session_id: "s-plain", waiting_for: null, question: null }, false]);
});

test("repo without a record comes from the folder, literally (더한 시험)", () => {
  const [inFolder, inSub, outside] = sessions([term("t4", { status: "working", cwd: "/w/x" }),
    term("t5", { status: "working", cwd: "/w/x/deeper" }), term("t6", { status: "working", cwd: "/elsewhere" })], states());
  assert.deepEqual([inFolder.record, inFolder.repo], [null, { machine: null, common: "/w/.git" }]);
  assert.equal(inSub.repo, null);                                // 받은 폴더 아래라도 글자가 같지 않으면 잇지 않는다
  assert.equal(outside.repo, null);
});

test("a branch guess needs a repo and only applies to plain sessions (더한 시험)", () => {
  // 레포를 모르는 세션은 브랜치가 같아도 잇지 않는다.
  const [loose] = sessions([term("t6", { status: "working", cwd: "/elsewhere", branch: "feature/two" })], states());
  assert.deepEqual([loose.roadmap, loose.epic_id, loose.guessed], [null, null, false]);
  // 지휘자와 담당자는 브랜치로 짐작하지 않는다.
  const [cond, worker] = sessions([term("t1", { pid: 10, branch: "feature/two" }),
    term("t2", { pid: 11, role: "worker", epic: "E1", parent: "t9", branch: "feature/two" })], states());
  assert.deepEqual([cond.epic_id, cond.guessed, worker.roadmap, worker.epic_id, worker.guessed], [null, false, null, null, false]);
});

test("the conductor wins over a worker label (더한 시험)", () => {                          // 차례 1 이 2 보다 앞
  const [s] = sessions([term("t1", { pid: 10, role: "worker", epic: "E9", parent: "t0" })], states());
  assert.deepEqual([s.role_kind, s.roadmap, s.epic_id], ["conductor", "alpha", null]);
});

test("a worker takes its parent's roadmap, not one its epic label could point to (더한 시험)", () => {  // B24
  // beta 의 지휘자가 부모다. 꼬리표 E2 는 alpha 에만 있지만 로드맵은 부모의 것(beta)이다.
  const st = states();
  st.get(null).doc.repos[0].roadmaps[1].conductor_session = "s-plain";
  const got = sessions([term("t3", { pid: 12 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t3" })], st);
  assert.deepEqual(got.map((s) => [s.role_kind, s.roadmap, s.epic_id]), [["conductor", "beta", null], ["worker", "beta", "E2"]]);
});

test("counts take only blocked · working · done — idle is not done (더한 시험)", () => {   // §7 · K11
  const got = counts(sessions([term("t4", { status: "idle" }), term("t5", { status: "done" }), term("t6", { status: "idle" })], states()));
  assert.deepEqual(got, { blocked: 0, working: 0, done: 1 });
});

test("a record whose pid could not be read joins no terminal (더한 시험)", () => {
  // 수집기는 읽지 못한 칸을 null 로 낸다. pid 가 없는 터미널과 null 끼리 이으면 안 된다.
  const st = new Map([[null, machine([...SESSIONS, { pid: null, session_id: "s-cond" }])]]);
  const [s] = sessions([term("t4", { status: "working", cwd: "/elsewhere" })], st);
  assert.deepEqual([s.record, s.role_kind, s.repo], [null, "session", null]);
});

test("the record's repo comes before the folder's repo (더한 시험)", () => {
  // 둘째 레포 /v 가 pid 20 의 세션을 싣는다. 터미널 폴더는 첫 레포 /w 의 것이다.
  const st = states();
  const doc = st.get(null).doc;
  doc.repos.push({ ...doc.repos[0], name: "v", common: "/v/.git", top: "/v", folders: ["/v"], roadmaps: [],
                   sessions: [{ pid: 20, session_id: "s-v", waiting_for: null, question: null }] });
  const [joined, byFolder] = sessions([term("t1", { pid: 20, cwd: "/w" }), term("t2", { status: "working", cwd: "/v" })], st);
  assert.deepEqual([joined.record.session_id, joined.repo], ["s-v", { machine: null, common: "/v/.git" }]);
  assert.deepEqual([byFolder.record, byFolder.repo], [null, { machine: null, common: "/v/.git" }]);
});

test("options stay off for a repo whose sessions were not read this time (더한 시험 — 판정 C2)", () => {  // AC28
  // 앞 수집은 질문을 읽었다. 이번 수집은 세션을 싣지 못해 앞 sessions 를 잇지만 collected_at 은 이번 시각이다.
  const q = { asked_at: "2026-01-01T00:00:00Z", questions: [{ multi_select: false, options: [{ label: "가", description: "" }] }] };
  const before = { ...docOf([{ pid: 12, session_id: "s-plain", question: q }]), collected_at: "2026-01-01T00:00:01.000Z" };
  const prev = accept(null, before, { github: false, at: 1 });
  const now = { ...docOf([]), collected_at: "2026-01-01T00:00:09.000Z",
    problems: [{ repo: "/w", part: "sessions", ref: "", reason: "읽지 못함" }] };
  const after = accept(prev, now, { github: false, at: 9 });
  assert.equal(after.doc.repos[0].sessions_unread, true);       // 전제: store.js 가 표시하고 앞 세션을 이었다
  const since = Date.parse("2026-01-01T00:00:05.000Z");          // 앞 수집 뒤 · 이번 수집 앞에 입력 대기가 됐다
  const [stale] = sessions([term("t3", { pid: 12, status: "blocked", since })], new Map([[null, after]]));
  assert.equal(stale.record.question, q);                        // 이은 기록은 그대로 보인다
  assert.equal(options(stale, after.doc.collected_at), null);
  // 양성 대조: 이번 수집이 세션을 읽었다면 같은 시각들로 선택지를 붙인다.
  const fresh = accept(prev, { ...docOf([{ pid: 12, session_id: "s-plain", question: q }]), collected_at: now.collected_at },
    { github: false, at: 9 });
  const [read] = sessions([term("t3", { pid: 12, status: "blocked", since })], new Map([[null, fresh]]));
  assert.deepEqual(options(read, fresh.doc.collected_at), q.questions);
});

// ---- 더한 시험 — Task 16 의 sessionGroups ----

const shapeOf = (groups) => groups.map((g) => [g.machine, g.repo?.common ?? null, g.roadmap,
  g.rows.map((r) => [r.session.address, r.depth])]);

test("sessionGroups: roadmaps in received order, a branch guess joins its roadmap, the rest follow the lead (더한 시험)", () => {
  // beta 의 세션이 먼저 오고, alpha 에서는 짐작한 세션 · 담당자가 지휘자보다 먼저 온다.
  const st = states();
  const list = sessions([term("t4", { status: "working", branch: "feature/b-one" }),
    term("t3", { pid: 12, branch: "feature/one" }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
    term("t1", { pid: 10 })], st);
  assert.deepEqual(shapeOf(sessionGroups(list, st)), [
    [null, "/w/.git", "alpha", [["t1", 0], ["t2", 1], ["t3", 0]]],
    [null, "/w/.git", "beta", [["t4", 0]]],
  ]);
});

test("sessionGroups: repos by machine and common — the same path on two machines stays apart (더한 시험 — 판정 R-T10)", () => {
  const both = new Map([...states(), ["mac2", machine([{ pid: 10, session_id: "s-far" }])]]);
  const list = sessions([term("mac2/t1", { pid: 10 }), term("t1", { pid: 10 }), term("mac2/t2", { status: "done" })], both);
  assert.deepEqual(shapeOf(sessionGroups(list, both)), [
    [null, "/w/.git", "alpha", [["t1", 0]]],
    ["mac2", "/w/.git", null, [["mac2/t1", 0], ["mac2/t2", 0]]],
  ]);
});

test("sessionGroups: rows carry the Session objects as given and every session once (더한 시험 — 판정 R-T10)", () => {
  const st = states();
  const list = sessions([term("t1", { pid: 10 }), term("t2", { pid: 11, role: "worker", epic: "E2", parent: "t1" }),
    term("t5", { status: "working", cwd: "/elsewhere" }), term("t3", { pid: 12 })], st);
  const rows = sessionGroups(list, st).flatMap((g) => g.rows.map((r) => r.session));
  assert.equal(rows.length, list.length);
  for (const s of list) assert.equal(rows.filter((x) => x === s).length, 1, s.address);
});

test("sessionGroups: no sessions, no groups — and a repo with no session has none (더한 시험)", () => {
  assert.deepEqual(sessionGroups([], states()), []);
  const [only] = sessionGroups(sessions([term("t5", { status: "working", cwd: "/elsewhere" })], states()), states());
  assert.deepEqual([only.machine, only.repo, only.roadmap], [null, null, null]);
});

test("sessionGroups: a worker sits under its own conductor only (더한 시험)", () => {
  // 지휘자 둘(alpha · beta). beta 의 담당자는 alpha 의 지휘자 아래로 가지 않는다.
  const st = states();
  st.get(null).doc.repos[0].roadmaps[1].conductor_session = "s-plain";
  const list = sessions([term("t9", { pid: 11, role: "worker", epic: "E1", parent: "t3" }), term("t1", { pid: 10 }),
    term("t3", { pid: 12 })], st);
  assert.deepEqual(shapeOf(sessionGroups(list, st)), [
    [null, "/w/.git", "alpha", [["t1", 0]]],
    [null, "/w/.git", "beta", [["t3", 0], ["t9", 1]]],
  ]);
});

test("sessionGroups: repos of one machine in received order (더한 시험)", () => {
  // 둘째 레포 /v 의 세션이 터미널 목록에서 먼저 와도 묶음은 받은 레포 차례(/w › /v)다.
  const st = states();
  const doc = st.get(null).doc;
  doc.repos.push({ ...doc.repos[0], name: "v", common: "/v/.git", top: "/v", folders: ["/v"], roadmaps: [], sessions: [] });
  const list = sessions([term("t8", { status: "working", cwd: "/v" }), term("t3", { pid: 12 })], st);
  assert.deepEqual(shapeOf(sessionGroups(list, st)), [
    [null, "/w/.git", null, [["t3", 0]]],
    [null, "/v/.git", null, [["t8", 0]]],
  ]);
});

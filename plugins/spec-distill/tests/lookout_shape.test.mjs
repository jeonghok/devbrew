import test from "node:test";
import assert from "node:assert/strict";
import { machineOf, terms, foldersByMachine } from "../herdr/lookout/shape.js";

const raw = {
  terminals: [
    { address: "t1", name: null, title: "claude", parent: null, labels: { role: "worker", epic: "E2" },
      foreground: { pid: 501, cwd: "/w/repo a" }, cwd: "/home", report: { kind: "question", msg: "answer: 어느 쪽? (가 · 나)" },
      records: { r9: { app: "claude-code", state: "working", title: "Task 3" } } },
    { address: "mac2/t4", name: "remote", parent: "mac2/t1", labels: {}, foreground: { pid: 501, cwd: "/srv/repo" } },
    { address: "t3", name: "shell", labels: {}, foreground: { cwd: "/w/repo a" } },
    { address: "t5", name: "bare", labels: {} },
    { address: "mac2/t9", name: "parked", labels: {}, foreground: { pid: 77, cwd: "/srv/other" } },
  ],
  agents: [{ address: "t1", status: "blocked", since: 1000 }, { address: "mac2/t4", status: "working", since: null }],
  panes: [{ terminal: "t1", tab: "tab1", cwd: "/w/repo a", branch: "feature/x" }, { terminal: "t5", tab: "tab1", cwd: "/w/other", branch: null },
          { terminal: "mac2/t4", tab: "mac2/tab1", cwd: "/srv/repo", branch: "main" }, { terminal: null, mod: "lookout", tab: "tab2" }],
  spaces: [{ id: "s1", name: "work", machine: null, tabs: [{ id: "tab1", name: "main" }, { id: "tab2", name: "2" }] },
           { id: "mac2/s1", name: "far", machine: "mac2", tabs: [{ id: "mac2/tab1", name: "1" }] }],
};

test("machineOf", () => {
  assert.equal(machineOf("mac2/t4"), "mac2");
  assert.equal(machineOf("t1"), null);
});

test("terms picks what the screen uses", () => {
  const [a, b, c, d, e] = terms(raw);
  assert.deepEqual([a.machine, a.pid, a.cwd, a.branch, a.role, a.epic], [null, 501, "/w/repo a", "feature/x", "worker", "E2"]);
  assert.deepEqual([a.status, a.since, a.reason_kind, a.reason_text], ["blocked", 1000, "question", "어느 쪽? (가 · 나)"]);
  assert.deepEqual(a.records, [{ id: "r9", app: "claude-code", state: "working", title: "Task 3" }]);
  assert.deepEqual([a.space, a.tab], ["work", "main"]);                        // 놓인 스페이스와 탭
  assert.deepEqual([b.machine, b.pid, b.parent, b.status, b.since, b.space, b.tab],
    ["mac2", 501, "mac2/t1", "working", null, "far", "1"]);
  assert.deepEqual([c.pid, c.status, c.name, c.space, c.tab], [null, null, "shell", null, null]);   // 상태도 pane 도 없다
  assert.deepEqual([d.cwd, d.branch], ["/w/other", null]);                     // 폴더는 pane 에서
  assert.deepEqual([e.machine, e.space], ["mac2", null]);                      // pane 이 없으면 머신은 주소에서
});

test("the machine comes from the space the terminal sits in", () => {           // 설계 §2
  const moved = { ...raw, spaces: [{ ...raw.spaces[0], machine: "mac3" }, raw.spaces[1]] };
  assert.equal(terms(moved)[0].machine, "mac3");
});

test("folders are grouped by machine without repeats", () => {
  const got = foldersByMachine(terms(raw));
  assert.deepEqual(got.get(null), ["/w/repo a", "/w/other"]);
  assert.deepEqual(got.get("mac2"), ["/srv/repo", "/srv/other"]);
});

test("missing lists do not throw", () => {
  assert.deepEqual(terms({ terminals: [], agents: [], panes: [], spaces: [] }), []);
  assert.equal(terms({ terminals: [{ address: "t9" }], agents: [], panes: [], spaces: [] })[0].records.length, 0);
});

test("the folder comes from the foreground process, then the pane, then the terminal", () => {   // 결정 22
  const r = {
    terminals: [
      { address: "t1", cwd: "/term", foreground: { cwd: "/fg" } },
      { address: "t2", cwd: "/term", foreground: {} },
      { address: "t3", cwd: "/term" },
      { address: "t4", cwd: "/term", foreground: { cwd: "/fg" } },
    ],
    agents: [],
    panes: [{ terminal: "t1", tab: "x", cwd: "/pane" }, { terminal: "t2", tab: "x", cwd: "/pane" }, { terminal: "t3", tab: "x" }],
    spaces: [],
  };
  assert.deepEqual(terms(r).map((t) => t.cwd), ["/fg", "/pane", "/term", "/fg"]);
});

test("the space's machine wins over the address prefix", () => {                // 결정 23
  const r = {
    terminals: [{ address: "mac2/t1" }, { address: "mac2/t2" }, { address: "mac2/t3" }],
    agents: [],
    panes: [{ terminal: "mac2/t1", tab: "a" }, { terminal: "mac2/t2", tab: "b" }],
    spaces: [{ id: "s1", name: "x", machine: "mac5", tabs: [{ id: "a", name: "1" }] },
             { id: "s2", name: "y", machine: null, tabs: [{ id: "b", name: "2" }] }],
  };
  assert.deepEqual(terms(r).map((t) => t.machine), ["mac5", null, "mac2"]);   // 스페이스 값 · 스페이스가 이 컴퓨터면 null · 스페이스 없음은 주소
});

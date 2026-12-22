// Lookout 화면의 흐름(main.js) — 언제 수집하고, 받은 자료를 언제 버리는가(설계 §4 · Non-goals · AC8).
//
// herdr 점검(test_lookout_mod_check.py)은 checking() 에서 멈춰 수집 주기에 닿지 않는다. 여기서는 node 가 main.js 를 그대로
// 읽게 `herdr` · `gpui-kit` · `gpui-base` 를 가짜로 바꿔 끼우고, 1초 타이머 대신 tick 을 손으로 부른다. 시계는 시험의 것이다.
// 가짜 herdr 의 값은 host 하나에 있다. exec 는 부른 것을 host.calls 에 적고, 시험이 finish 로 끝낸다. 누르기 · 배지는 host.did 에 적힌다.
// 가짜의 꼴은 떼어 낸 herdr-app 0.1.21 에서 본 것이다(2026-12-22):
//   - 탭의 Lookout 은 props() 가 null 이고 덮개는 `{ overlay }` 다. panes() 에 `{ mod, tab, zoomed }` 로 나온다.
//   - 연결이 끊긴 머신의 터미널은 terminals() 에 그대로 남는다. 터미널이 끝나야 빠진다.
//   - 덮개를 닫으면 그 사본의 close() 가 불린다. 모듈의 값은 사본이 함께 쓴다.
// 지어낸 값만 쓴다. 이 파일의 시험은 모두 구현이 더한 것이다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_main.test.mjs

import test, { beforeEach, mock } from "node:test";
import assert from "node:assert/strict";
import { registerHooks } from "node:module";

// 가짜 부품 — 무엇을 불러도 자기를 돌려주고, 누르기 함수만 host.clicks 에 모은다.
const part = () => new Proxy({}, { get: (_t, prop, self) => (...args) => {
  if (prop === "on_click") host.clicks.push(args[0]);
  if (prop === "when" && args[0]) args[1](self);
  return self;
} });
const host = globalThis.LOOKOUT_HOST = { View: class {}, Link: { new: part }, HoverCard: { new: part },
  div: part, svg: part, h_flex: part, v_flex: part };
const names = {
  herdr: ["agents", "appHome", "checking", "closeOverlay", "exec", "nextCommand", "panes", "placement", "props", "readTextFile",
    "run", "setBadge", "spaces", "terminals", "theme", "window"],
  "gpui-kit": ["View", "div", "svg"], "gpui-base": ["h_flex", "v_flex", "Link", "HoverCard"],
};
registerHooks({
  resolve(spec, context, next) {
    if (!Object.hasOwn(names, spec)) return next(spec, context);
    const body = names[spec].map((n) => (["View", "Link", "HoverCard"].includes(n) ? `export const ${n} = globalThis.LOOKOUT_HOST.${n};`
      : `export const ${n} = (...args) => globalThis.LOOKOUT_HOST.${n}(...args);`)).join("\n");
    return { url: `data:text/javascript,${encodeURIComponent(body)}`, shortCircuit: true };
  },
});
const { default: Lookout } = await import("../herdr/lookout/main.js");
const { EVERY, EXEC_TIMEOUT, GITHUB_EVERY } = await import("../herdr/lookout/schedule.js");

const cx = { notify() {}, timer: { every() {} }, spawn: (fn) => { fn(cx); } };
const settle = () => new Promise((resolve) => setImmediate(resolve));
const term = (address, cwd) => ({ address, foreground: { pid: 1, cwd } });
const doc = (name) => ({ schema: 2, collected_at: "2026-01-01T00:00:00Z", problems: [],
  repos: [{ name, common: `/${name}/.git`, top: `/${name}`, folders: [`/${name}`], roadmaps: [], sessions: [] }] });

beforeEach(() => {
  mock.timers.reset();
  mock.timers.enable({ apis: ["Date"], now: 1_000_000 });
  Object.assign(host, {
    calls: [], did: [], clicks: [], overlay: null, visible: true, paneList: [], spaceList: [], terms: [term("t1", "/here"), term("lab/t1", "/far")],
    agents: () => [], appHome: () => "/home", checking: () => false, closeOverlay: (name) => host.did.push(["closeOverlay", name]), nextCommand: () => new Promise(() => {}),
    panes: () => host.paneList, placement: () => null, props: () => (host.overlay ? { overlay: host.overlay } : null),
    readTextFile: async () => "BOOT", run: (...args) => host.did.push(["run", ...args]),
    setBadge: (text) => host.did.push(["badge", text]), spaces: () => host.spaceList, terminals: () => host.terms,
    theme: () => ({}), window: () => ({ visible: host.visible }),
    exec: (program, args, { on, timeout }) => new Promise((resolve, reject) => host.calls.push({ program, args, on, timeout, resolve, reject })),
  });
});

// 새 사본 하나 — herdr 가 하듯 init 을 부른다. tick 은 시험이 부른다.
async function open() {
  const copy = new Lookout();
  copy.init(null, cx);
  await settle();
  return copy;
}

async function tick(copy) {
  copy.tick(cx);
  await settle();
}

// 아직 끝나지 않은 부르기를 모두 끝낸다 — answers 는 머신 이름(이 컴퓨터는 "") → 출력 | Error.
async function finish(answers) {
  for (const { on, resolve, reject } of host.calls.splice(0)) {
    const got = answers[on ?? ""];
    if (got instanceof Error) reject(got);
    else resolve({ code: 0, stdout: JSON.stringify(got), stderr: "" });
  }
  await settle();
}

const BOTH = { "": doc("here"), lab: doc("far") };
const asked = () => host.calls.map((c) => c.on);
const machines = (copy) => [...copy.states.keys()];

// 탭 둘 — tb1 에 Lookout 과 터미널, tb2 에 터미널. shown 이 지금 보이는 탭이다.
function tabs(shown, { zoomed = false } = {}) {
  host.paneList = [{ pane: "p1", mod: "lookout", terminal: null, tab: "tb1", zoomed: false },
    { pane: "p2", terminal: "t1", tab: "tb1", zoomed }, { pane: "p3", terminal: "t9", tab: "tb2", zoomed: false }];
  host.spaceList = [{ name: "s", machine: null, active: true, tabs: [
    { id: "tb1", name: "1", active: shown === "tb1", zoomed }, { id: "tb2", name: "2", active: shown === "tb2", zoomed: false }] }];
}

// ── 한 번의 수집 ─────────────────────────────────────────────────────────────

test("each machine is asked once, on that machine, with its own folders", async () => {                // AC8
  host.terms.push(term("t2", "/here two"), term("lab/t2", "/far"));
  const copy = await open();
  assert.deepEqual(host.calls.map((c) => [c.program, c.on, c.args]), [
    ["python3", null, ["-c", "BOOT", "status", "/here", "/here two"]], ["python3", "lab", ["-c", "BOOT", "status", "/far"]]]);
  assert.deepEqual(host.calls.map((c) => c.timeout), [EXEC_TIMEOUT, EXEC_TIMEOUT]);             // §4 — 기본 제한(30초)은 짧다
  await finish(BOTH);
  assert.deepEqual([null, "lab"].map((m) => copy.states.get(m).doc.repos[0].name), ["here", "far"]);
});

test("GitHub is asked every five minutes, and at once by the refresh button", async () => {             // B28
  const silent = () => host.calls.map((c) => c.args.includes("--no-github"));
  const copy = await open();
  assert.deepEqual(silent(), [false, false]);
  await finish(BOTH);
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(silent(), [true, true]);
  await finish(BOTH);
  copy.refresh(cx);                                             // 1분을 기다리지 않는다
  await settle();
  assert.deepEqual(silent(), [false, false]);
  await finish(BOTH);
  mock.timers.tick(GITHUB_EVERY);
  await tick(copy);
  assert.deepEqual(silent(), [false, false]);
  await finish(BOTH);
});

test("what GitHub gave stays while it is not asked, and it is asked again after five minutes", async () => {   // B28
  const asks = { github: { login: "me", open_issues: 0, prs: [{ number: 7 }], prs_more: false }, github_state: "ok" };
  const silent = { github: null, github_state: "skipped" };
  const answer = async () => {
    const quiet = host.calls[0].args.includes("--no-github");
    const out = doc("here");
    Object.assign(out.repos[0], quiet ? silent : asks);
    await finish({ "": out });
    return quiet;
  };
  host.terms = [term("t1", "/here")];
  const copy = await open();
  const quiet = [await answer()];
  for (let minute = 1; minute <= 5; minute += 1) {
    mock.timers.tick(EVERY);
    await tick(copy);
    quiet.push(await answer());
    assert.deepEqual(copy.states.get(null).doc.repos[0].github.prs, [{ number: 7 }], `${minute}분`);
  }
  assert.deepEqual(quiet, [false, true, true, true, true, false]);
});

test("the screen wakes itself every second", async () => {
  const every = [];
  const copy = new Lookout();
  copy.init(null, { ...cx, timer: { every: (ms, fn) => every.push([ms, fn]) } });
  await settle();
  await finish(BOTH);
  mock.timers.tick(EVERY);
  assert.deepEqual(every.map(([ms]) => ms), [1000]);
  every[0][1](cx);
  await settle();
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

test("nothing starts before every machine is done, though one of them failed", async () => {            // B28
  const copy = await open();
  const [here, lab] = host.calls;
  lab.reject(new Error("lab is unreachable"));
  await settle();
  assert.deepEqual([copy.states.get("lab").error, copy.view().clock.running], ["lab is unreachable", true]);
  mock.timers.tick(EVERY);
  await tick(copy);
  copy.refresh(cx);
  await settle();
  assert.equal(host.calls.length, 2);
  here.resolve({ code: 0, stdout: JSON.stringify(doc("here")), stderr: "" });
  await settle();
  assert.deepEqual([copy.states.get(null).doc.repos[0].name, copy.view().clock.running], ["here", false]);
  host.calls.length = 0;
  await tick(copy);
  assert.deepEqual(asked(), []);                                 // 1분은 모두 끝난 때부터 센다
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

test("a boot file that could not be read is read again at the next collection", async () => {
  host.readTextFile = async () => { throw new Error("EACCES boot.py"); };
  const copy = await open();
  assert.deepEqual([asked(), copy.states.get(null).error, copy.states.get("lab").error], [[], "EACCES boot.py", "EACCES boot.py"]);
  const paths = [];
  host.readTextFile = async (path) => { paths.push(path); return "BOOT"; };
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual([asked(), paths], [[null, "lab"], ["/home/mods/lookout/boot.py"]]);
  await finish(BOTH);
  assert.equal(copy.states.get(null).error, null);
});

// ── 누르기 · 떠 있는 블록 · Dock ─────────────────────────────────────────────

test("going to a terminal closes the overlay it was asked from; a preview does not", async () => {     // AC15 · 판정 28
  const copy = new Lookout();
  copy.jump("t1");
  assert.deepEqual(host.did.splice(0), [["run", "agent.focus", { terminal: "t1" }]]);                  // 탭 — 닫을 덮개가 없다
  host.overlay = "mod-lookout";
  copy.jump("lab/t1");
  assert.deepEqual(host.did.splice(0), [["run", "agent.focus", { terminal: "lab/t1" }], ["closeOverlay", "mod-lookout"]]);
  copy.peek("t1");
  assert.deepEqual(host.did, [["run", "terminal.peek", { terminal: "t1" }]]);
});

test("the floating block never collects, and pressing it opens the overlay", async () => {             // AC9
  host.placement = () => ({ vertical: false });
  const copy = await open();
  await tick(copy);
  copy.refresh(cx);
  await settle();
  assert.deepEqual(asked(), []);
  copy.render(cx);
  assert.equal(host.clicks.length, 1);
  host.did.length = 0;
  host.clicks[0]({}, cx);
  assert.deepEqual(host.did, [["run", "mod.open", { name: "lookout" }]]);
});

test("the Dock badge follows the number of waiting sessions and is set only when it changes", async () => {   // §5
  const copy = await open();
  await finish(BOTH);
  const badges = () => host.did.splice(0).filter(([what]) => what === "badge").map(([, text]) => text);
  const status = (...all) => { host.agents = () => all.map((s, i) => ({ address: ["t1", "lab/t1"][i], status: s, since: 1 })); };
  status("blocked", "blocked");
  copy.render(cx);
  copy.render(cx);
  assert.deepEqual(badges(), ["2"]);
  status("blocked", "working");
  copy.render(cx);
  status("working", "working");
  copy.render(cx);
  assert.deepEqual(badges(), ["1", null]);
});

test("a command goes to the screen it names and other names do nothing", async () => {                 // §5
  const queue = ["board", "focus"];
  host.nextCommand = () => (queue.length > 0 ? Promise.resolve(queue.shift()) : new Promise(() => {}));
  const copy = await open();
  assert.deepEqual([queue, copy.route], [[], { view: "board", pick: null }]);
  await finish(BOTH);
});

// ── 보이는 동안만 ────────────────────────────────────────────────────────────

test("a Lookout tab collects while its tab is shown, not behind another tab, and again once it is back", async () => {
  tabs("tb1");
  const copy = await open();
  assert.deepEqual(asked(), [null, "lab"]);                    // 양성 대조 — 보이는 탭은 수집한다
  await finish(BOTH);
  tabs("tb2");
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(asked(), []);
  tabs("tb1");
  await tick(copy);
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

test("a Lookout tab in a space that is not shown does not collect", async () => {
  tabs("tb1");
  const copy = await open();
  await finish(BOTH);
  host.spaceList[0].active = false;                             // 스페이스마다 제 active 탭이 있다
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(asked(), []);
});

test("a Lookout tab behind a zoomed pane does not collect", async () => {
  tabs("tb1");
  const copy = await open();
  await finish(BOTH);
  tabs("tb1", { zoomed: true });
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(asked(), []);
});

test("a zoomed Lookout pane is shown", async () => {
  tabs("tb1", { zoomed: true });
  Object.assign(host.paneList[0], { zoomed: true });
  host.paneList[1].zoomed = false;
  await open();
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

test("nothing collects while the window is hidden", async () => {
  host.overlay = "mod-lookout";
  host.visible = false;
  const copy = await open();
  assert.deepEqual(asked(), []);
  host.visible = true;
  await tick(copy);
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

test("the overlay collects even when a Lookout tab sits behind another tab", async () => {
  tabs("tb2");
  host.overlay = "mod-lookout";
  await open();
  assert.deepEqual(asked(), [null, "lab"]);
  await finish(BOTH);
});

// ── 겹쳐 돌지 않는다 ─────────────────────────────────────────────────────────

test("two shown copies never collect at the same time", async () => {
  tabs("tb1");
  const tab = await open();
  assert.equal(host.calls.length, 2);
  host.overlay = "mod-lookout";
  const overlay = await open();
  await tick(overlay);
  overlay.refresh(cx);                                          // 「새로 고침」 도 겹치지 않는다
  await settle();
  assert.equal(host.calls.length, 2);
  assert.deepEqual([tab, overlay].map((c) => c.view().clock.running), [true, true]);   // 둘 다 「갱신 중」 이다
  await finish(BOTH);
  assert.deepEqual([tab, overlay].map((c) => c.view().clock.running), [false, false]);
  assert.deepEqual(machines(tab), [null, "lab"]);
  await tick(overlay);                                          // 앞의 것이 끝나면 다음 tick 에 돈다
  assert.equal(host.calls.length, 2);
  await finish(BOTH);
  assert.deepEqual(machines(overlay), [null, "lab"]);
});

test("closing a copy in the middle of a collection lets the others collect", async () => {
  host.overlay = "mod-lookout";
  const first = await open();
  const cut = host.calls.splice(0);                             // 닫힌 사본의 부르기 — herdr 가 끝을 알리지 않는다
  await first.close(cx);
  const second = await open();
  assert.deepEqual(asked(), [null, "lab"]);
  for (const c of cut) c.resolve({ code: 0, stdout: JSON.stringify(doc("here")), stderr: "" });   // 늦게 끝나도
  await settle();
  second.refresh(cx);
  await settle();
  assert.equal(host.calls.length, 2);                           // 둘째의 자리를 풀지 않는다
  await finish(BOTH);
});

// ── 터미널이 없어진 머신 ─────────────────────────────────────────────────────

test("a machine whose terminals are all gone drops out at the next collection", async () => {
  const copy = await open();
  await finish(BOTH);
  assert.deepEqual(machines(copy), [null, "lab"]);
  host.terms = [term("t1", "/here")];
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual(asked(), [null]);
  await finish(BOTH);
  assert.deepEqual(machines(copy), [null]);
});

test("with no terminals left nothing is kept", async () => {
  const copy = await open();
  await finish(BOTH);
  host.terms = [];
  mock.timers.tick(EVERY);
  await tick(copy);
  assert.deepEqual([asked(), machines(copy)], [[], []]);
});

test("a machine that cannot be reached keeps its last document and says why", async () => {      // 결정 13
  const copy = await open();
  await finish(BOTH);
  mock.timers.tick(EVERY);
  await tick(copy);
  await finish({ ...BOTH, lab: new Error("lab is unreachable") });
  const lab = copy.states.get("lab");
  assert.deepEqual([lab.error, lab.doc.repos[0].name], ["lab is unreachable", "far"]);
});

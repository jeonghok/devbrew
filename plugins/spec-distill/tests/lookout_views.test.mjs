// Lookout 화면 파일(view_*.js)의 누르기가 어디로 가는지 — 화면 껍데기 계획 Task 16(설계 §8 · AC15).
//
// herdr 점검(test_lookout_mod_check.py)은 그리기가 터지는지만 보고 누르지는 못한다. 여기서는 node 가 화면 파일을 그대로
// 읽게 `gpui-kit` · `gpui-base` 를 가짜 부품으로 바꿔 끼운다(node:module 의 registerHooks). 가짜 부품은 부른 메서드를
// 적어 두기만 하고, `id(…)` · `on_click(…)` · `child(…)` · `children(…)` · `when(…)` 만 뜻대로 다룬다. 그린 나무에서
// id 로 줄을 찾아 그 누르기 함수를 부르고, 화면 객체의 jump · peek 이 어떤 주소로 불렸는지 본다. 글자는 보지 않는다.
// 자료는 점검 픽스처(fixtures/lookout/seed.json — 지어낸 값)를 store.accept · shape.terms · sessions 로 화면 상태로 만든다.
// 이 파일의 시험은 모두 구현이 더한 것이다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_views.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { registerHooks } from "node:module";
import { foldersByMachine, terms } from "../herdr/lookout/shape.js";
import { accept } from "../herdr/lookout/store.js";
import { sessions } from "../herdr/lookout/sessions.js";

const NODE = Symbol("node");

// 가짜 부품 하나 — 부른 메서드를 calls 에 적고 자기를 돌려준다.
function el(kind) {
  const node = { kind, id: null, kids: [], click: null, calls: [] };
  const self = new Proxy(node, {
    get(_target, prop) {
      if (prop === NODE) return node;
      return (...args) => {
        node.calls.push([prop, ...args]);
        if (prop === "id") node.id = args[0];
        else if (prop === "on_click") node.click = args[0];
        else if (prop === "child") node.kids.push(args[0]);
        else if (prop === "children") node.kids.push(...args[0]);
        else if (prop === "when" && args[0]) args[1](self);
        return self;
      };
    },
  });
  return self;
}

globalThis.LOOKOUT_FAKE_UI = {
  div: () => el("div"), svg: () => el("svg"), h_flex: () => el("h_flex"), v_flex: () => el("v_flex"),
  Link: { new: (id) => el("link").id(id) }, HoverCard: { new: (id) => el("hover").id(id) },
};
const FAKE = { "gpui-kit": ["div", "svg"], "gpui-base": ["h_flex", "v_flex", "Link", "HoverCard"] };
registerHooks({
  resolve(spec, context, next) {
    if (!Object.hasOwn(FAKE, spec)) return next(spec, context);
    const body = FAKE[spec].map((n) => `export const ${n} = globalThis.LOOKOUT_FAKE_UI.${n};`).join("\n");
    return { url: `data:text/javascript,${encodeURIComponent(body)}`, shortCircuit: true };
  },
});
const { render: sessionsView } = await import("../herdr/lookout/view_sessions.js");
const { render: homeView } = await import("../herdr/lookout/view_home.js");

const FIXTURE = JSON.parse(readFileSync(new URL("./fixtures/lookout/seed.json", import.meta.url), "utf-8"));
const THEME = new Proxy({}, { get: (_t, k) => String(k) });

// 픽스처를 화면 객체로 — main.js 의 seeded() 와 view() 를 줄인 것. jump · peek 은 부른 주소를 calls 에 적는다.
function viewOf(seed) {
  const states = new Map(Object.entries(seed.docs).map(([k, doc]) =>
    [k === "" ? null : k, accept(null, doc, { github: true, at: seed.now })]));
  const list = terms(seed.raw);
  const calls = [];
  const view = {
    sessions: sessions(list, states), states, route: { view: "sessions", pick: null }, now: seed.now,
    clock: { running: false, finished_at: null }, folders: foldersByMachine(list),
    go: (route) => calls.push(["go", route]), refresh: () => calls.push(["refresh"]),
    jump: (address) => calls.push(["jump", address]), peek: (address) => calls.push(["peek", address]),
  };
  return { view, calls };
}

// 그린 나무의 부품을 차례로 — walk 는 부품(가짜 부품의 겉)에서, walkNode 는 그 안의 기록에서 시작한다.
function* walkNode(node) {
  yield node;
  for (const kid of node.kids) yield* walk(kid);
}

function* walk(root) {
  const node = root?.[NODE];
  if (node) yield* walkNode(node);
}

function byId(root, id) {
  const found = [...walk(root)].filter((n) => n.id === id);
  assert.equal(found.length, 1, `id ${id} 가 하나여야 한다 — ${found.length}`);
  return found[0];
}

function press(node) {
  const cx = { stopped: false, stop_propagation() { this.stopped = true; } };
  assert.equal(typeof node.click, "function", `${node.id} 에 누르기가 없다`);
  node.click({}, cx);
  return cx;
}

test("sessions: every row goes to its own terminal (agent.focus — view.jump)", () => {      // §8 · AC15
  const { view, calls } = viewOf(FIXTURE);
  const root = sessionsView(THEME, view);
  assert.ok(view.sessions.length >= 5);                         // 전제: 픽스처에 세션이 여럿이다
  for (const s of view.sessions) {
    calls.length = 0;
    const cx = press(byId(root, `sessions-${s.address}`));
    assert.deepEqual(calls, [["jump", s.address]], s.address);
    assert.equal(cx.stopped, false);
  }
});

test("sessions: 「미리보기」 peeks that terminal and stops the press there", () => {        // §8 · AC15 · 판정 28
  const { view, calls } = viewOf(FIXTURE);
  const root = sessionsView(THEME, view);
  for (const s of view.sessions) {
    calls.length = 0;
    const cx = press(byId(root, `sessions-peek-${s.address}`));
    assert.deepEqual(calls, [["peek", s.address]], s.address);
    assert.equal(cx.stopped, true, `${s.address} — 줄의 누르기(터미널로 이동)로 번지면 안 된다`);
  }
});

test("sessions: a worker row is set in under its conductor", () => {                          // §7 · depth
  // 픽스처의 t1 은 지휘자, t2 는 t1 이 부모인 담당자다. 줄 안에서 들이는 폭(pl)이 담당자 쪽이 더 크다.
  const { view } = viewOf(FIXTURE);
  const root = sessionsView(THEME, view);
  const indent = (address) => Math.max(0, ...[...walkNode(byId(root, `sessions-${address}`))]
    .flatMap((n) => n.calls.filter((c) => c[0] === "pl").map((c) => c[1])));
  assert.equal(indent("t1"), 0);
  assert.ok(indent("t2") > indent("t1"), `${indent("t2")}`);
  assert.equal(indent("t3"), 0);                                // 부모가 없는 담당자는 들이지 않는다
});

test("home: a working-session row goes to its terminal (design §8)", () => {                // §8 · Task 14 리뷰 m1
  const { view, calls } = viewOf(FIXTURE);
  const root = homeView(THEME, view);
  const working = view.sessions.filter((s) => s.status === "working");
  assert.ok(working.length >= 2);                               // 전제: 픽스처에 작업 중인 세션이 여럿이다
  for (const s of working) {
    calls.length = 0;
    press(byId(root, `home-working-${s.address}`));
    assert.deepEqual(calls, [["jump", s.address]], s.address);
  }
});

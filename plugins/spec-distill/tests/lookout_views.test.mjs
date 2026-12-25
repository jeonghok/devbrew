// Lookout 화면 파일(view_*.js)의 누르기가 어디로 가는지 — 화면 껍데기 계획 Task 16(설계 §8 · AC15).
// 전체 보드(Task 17)는 누를 곳이 없는지와 카드마다 무엇을 그렸는지(자료에서 온 값 — 번호 · 단계 낱말 · 모델 · 상태 색)를 본다.
// 첫 수집 전(마지막 리뷰 I4)에는 맨 위 줄의 가장 오래 기다린 세션을 눌러 간 입력 대기 화면이 그 세션을 고른 항목으로 그리는지 본다.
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
import { accept, failed, notFound } from "../herdr/lookout/store.js";
import { sessions } from "../herdr/lookout/sessions.js";
import { W } from "../herdr/lookout/words.js";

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
// frame.js 는 herdr 의 run 을 떠 있는 블록의 누르기에만 쓴다 — 가짜는 부르지 않는다.
globalThis.LOOKOUT_FAKE_HERDR = { run: () => { throw new Error("시험에서 herdr 의 run 을 불렀다"); } };
const FAKE = { "gpui-kit": ["div", "svg"], "gpui-base": ["h_flex", "v_flex", "Link", "HoverCard"], herdr: ["run"] };
registerHooks({
  resolve(spec, context, next) {
    if (!Object.hasOwn(FAKE, spec)) return next(spec, context);
    const from = spec === "herdr" ? "LOOKOUT_FAKE_HERDR" : "LOOKOUT_FAKE_UI";
    const body = FAKE[spec].map((n) => `export const ${n} = globalThis.${from}.${n};`).join("\n");
    return { url: `data:text/javascript,${encodeURIComponent(body)}`, shortCircuit: true };
  },
});
const { render: sessionsView } = await import("../herdr/lookout/view_sessions.js");
const { render: homeView } = await import("../herdr/lookout/view_home.js");
const { render: boardView } = await import("../herdr/lookout/view_board.js");
const { render: inboxView } = await import("../herdr/lookout/view_inbox.js");
const { emptyNote, frame } = await import("../herdr/lookout/frame.js");

const FIXTURE = JSON.parse(readFileSync(new URL("./fixtures/lookout/seed.json", import.meta.url), "utf-8"));
const THEME = new Proxy({}, { get: (_t, k) => String(k) });

// 픽스처를 화면 객체로 — main.js 의 seeded() 와 view() 를 줄인 것. jump · peek 은 부른 주소를 calls 에 적는다.
function viewOf(seed) {
  const states = new Map(Object.entries(seed.docs ?? {}).map(([k, doc]) =>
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
  // 픽스처의 t1 은 리더, t2 는 t1 이 부모인 담당자다. 줄 안에서 들이는 폭(pl)이 담당자 쪽이 더 크다.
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

// 그 부품 아래(자기 포함)에 child 로 넣은 글 — 그린 차례로.
function textsOf(node) {
  return [...walkNode(node)].flatMap((n) => n.kids.filter((k) => typeof k === "string"));
}

// 카드 — 카드만 popover 색 바탕을 쓴다(view_board.js 의 card).
const cardsOf = (root) => [...walk(root)].filter((n) => n.calls.some((c) => c[0] === "bg" && c[1] === "popover"));

test("board: nothing on the board can be pressed (plan 3 opens the epic)", () => {           // 결정 3 · 계획 3
  const { view } = viewOf(FIXTURE);
  const root = boardView(THEME, view);
  assert.ok(cardsOf(root).length >= 10);                     // 전제: 픽스처의 카드가 그려졌다
  assert.deepEqual([...walk(root)].filter((n) => n.click !== null).map((n) => n.id), []);
});

test("board: each card draws number, title, stage word as given, then its owners (status color · model)", () => {
  const { view } = viewOf(FIXTURE);
  const cards = cardsOf(boardView(THEME, view)).map((n) => ({
    texts: textsOf(n),
    dots: [...walkNode(n)].filter((k) => k.calls.some((c) => c[0] === "w" && c[1] === 8)).map((k) => k.calls.find((c) => c[0] === "bg")[1]),
  }));
  // 줄 차례 alpha › 알파 정리 · beta › 베타 로드맵 · lab gamma › 감마 이전, 칸 차례 대기 · 설계 · 계획 · 구현 · 완료.
  const want = [["E5", "알림", "대기"], ["E3", "문서 보기", "설계 중"], ["E4", "보드", "계획"], ["E2", "화면 뼈대", "구현 중"],
    ["E7", "세 갈래 작업", "일부 머지 1/3"], ["E1", "읽기 길", "머지됨"], ["E8", "다시 연 작업", "머지됨"],
    ["E3", "정리", "준비"], ["E1", "가져오기", "구현 끝"], ["E2", "내보내기", "PR"], ["E2", "확인", "대기"], ["E1", "서버 옮기기", "구현 중"]];
  assert.deepEqual(cards.map((c) => c.texts.slice(0, 3)), want);
  // 맡은 세션 — alpha E2 는 t2(입력 대기), beta E1 은 t4(턴 종료 · 브랜치로 짐작). 나머지 카드에는 점이 없다.
  const owned = cards.map((c, i) => [want[i][1], c.dots]).filter(([, dots]) => dots.length > 0);
  assert.deepEqual(owned, [["화면 뼈대", ["blocked"]], ["가져오기", ["done"]]]);
  for (const name of ["화면 뼈대", "가져오기"]) {
    const card = cards[want.findIndex((w) => w[1] === name)];
    assert.ok(card.texts.some((x) => x.includes("model-a")), name);
  }
  // 짐작 표시는 짐작한 세션의 카드에만 하나 더 — 글 수로 본다(글자는 보지 않는다).
  const extra = (name) => cards[want.findIndex((w) => w[1] === name)].texts.length;
  assert.equal(extra("가져오기") - extra("화면 뼈대"), 1);
});

// 리뷰 I4 — 첫 수집 전에도 입력 대기 화면은 herdr 가 알린 세션을 그린다. 맨 위 줄의 가장 오래 기다린 세션을 누르면
// 입력 대기 화면에서 그 세션이 고른 항목이다.
test("first collection pending: the top bar's oldest waiting session lands on that inbox item", () => {
  const { view, calls } = viewOf({ ...FIXTURE, docs: {} });
  assert.equal(view.states.size, 0);                            // 전제: 받은 자료가 없다
  assert.equal(emptyNote(view), null);                          // 화면 몸을 「불러오는 중」 한 줄로 바꾸지 않는다
  press(byId(frame(THEME, view, null), "top-waiting"));
  const [[kind, route]] = calls;
  assert.deepEqual([kind, route.view], ["go", "inbox"]);
  const root = inboxView(THEME, { ...view, route });
  const picked = byId(root, `inbox-${route.pick}`);
  assert.ok(picked.calls.some((c) => c[0] === "bg" && c[1] === "selected"), route.pick);
  assert.ok(byId(root, "inbox-jump"));                          // 고른 항목의 버튼이 그려졌다
});

// 리뷰 I2 — PR 표지의 올리면 뜨는 카드. 닫는 이슈나 라벨이 있는 PR(#103)만 표지를 카드의 trigger 로 감싸고
// content 에 카드를 단다. 없는 PR(#101)은 표지 그대로다.
test("home: a PR chip with closing issues or labels opens a card on hover; others do not", () => {
  const { view } = viewOf(FIXTURE);
  const root = homeView(THEME, view);
  const hovers = [...walk(root)].filter((n) => n.kind === "hover" && String(n.id).startsWith("home-pr-"));
  assert.deepEqual(hovers.map((n) => n.id), ["home-pr-|/work/alpha/.git|103|card"]);
  const [card] = hovers;
  const trigger = card.calls.find((c) => c[0] === "trigger")?.[1]?.[NODE];
  const content = card.calls.find((c) => c[0] === "content")?.[1]?.[NODE];
  assert.ok(trigger && content, "trigger 와 content 가 부품이어야 한다");
  assert.ok([...walkNode(trigger)].some((n) => n.id === "home-pr-|/work/alpha/.git|103"), "trigger 는 그 PR 의 표지");
  assert.ok(textsOf(content).length >= 2, "카드에 닫는 이슈와 라벨");
});

// AC8 · AC27 — git 레포가 없다는 글은 확인했을 때만, 세션을 가리지 않는 자리에만.
// lab 을 바꿔 가며 이 컴퓨터는 레포 0 개로 수집이 끝난 화면을 만든다.
function withoutRepos({ lab, problems = [], quiet = false } = {}) {
  const none = { schema: 2, collected_at: FIXTURE.docs[""].collected_at, skipped: [], repos: [], problems };
  const { view, calls } = viewOf({ ...FIXTURE, docs: { "": none } });
  if (lab) view.states.set("lab", lab);
  if (quiet) view.sessions = [];
  return { view, calls };
}
const empty = accept(null, { schema: 2, repos: [], problems: [] }, { github: true, at: 1 });

test("no repos: waiting sessions stay on the inbox, and the top bar still opens them", () => {          // AC27 · §4
  for (const lab of [empty, notFound(null, ["/far"], "x"), failed(null, "x"), undefined]) {
    const { view, calls } = withoutRepos({ lab });
    assert.equal(emptyNote(view), null);
    press(byId(frame(THEME, view, null), "top-waiting"));
    const [[, route]] = calls;
    assert.ok(byId(inboxView(THEME, { ...view, route }), `inbox-${route.pick}`));
    assert.ok(byId(sessionsView(THEME, view), `sessions-${route.pick}`));
  }
});

test("no repos: the note needs every machine read, with nothing left unchecked", () => {                // AC8
  const says = (opts) => emptyNote(withoutRepos({ quiet: true, ...opts }).view) === W.noRepos;
  assert.equal(says({ lab: empty }), true);                     // 양성 대조 — 두 머신 모두 다 읽었고 레포가 없다
  assert.equal(says({ lab: undefined }), false);                // 첫 수집이 아직이다
  assert.equal(says({ lab: notFound(null, ["/far"], "x") }), false);
  assert.equal(says({ lab: failed(empty, "x") }), false);
  assert.equal(says({ lab: empty, problems: [{ repo: "/w", part: "roadmap", ref: "", reason: "git 확인 실패" }] }), false);
});

test("no repos: home and board name what is missing only when it was checked", () => {
  const notes = (opts) => {
    const { view } = withoutRepos(opts);
    return [homeView, boardView].map((draw) => textsOf(draw(THEME, view)[NODE])
      .filter((x) => [W.noRepos, W.noRoadmaps, W.loading].includes(x)));
  };
  assert.deepEqual(notes({ lab: empty }), [[W.noRepos], [W.noRepos]]);
  assert.deepEqual(notes({ lab: notFound(null, ["/far"], "x") }), [[], []]);
  assert.deepEqual(notes({ lab: undefined }), [[W.loading, W.loading], [W.loading]]);
});

test("repos without a roadmap: the note needs every machine read, and every roadmap map read", () => {   // 결정 13
  const bare = (problems = []) => ({ schema: 2, problems, repos: [{ name: "w", common: "/w/.git", top: "/w", folders: ["/w"], roadmaps: [], sessions: [] }] });
  const says = (here, lab) => {
    const { view } = withoutRepos({ lab });
    view.states.set(null, accept(null, here, { github: true, at: 1 }));
    return [homeView, boardView].map((draw) => textsOf(draw(THEME, view)[NODE]).includes(W.noRoadmaps));
  };
  assert.deepEqual(says(bare(), empty), [true, true]);          // 양성 대조
  assert.deepEqual(says(bare([{ repo: "/w", part: "github", ref: "", reason: "x" }]), empty), [true, true]);
  assert.deepEqual(says(bare(), notFound(null, ["/far"], "x")), [false, false]);
  assert.deepEqual(says(bare(), failed(null, "x")), [false, false]);
  assert.deepEqual(says(bare([{ repo: "/w", part: "roadmap", ref: "", reason: "지도를 읽지 못했다" }]), empty), [false, false]);
});

test("GitHub never received: the top bar and every epic card say so instead of zero", () => {            // 결정 B48
  const shown = (github) => {
    const { [""]: here } = structuredClone(FIXTURE.docs);
    here.repos = here.repos.slice(0, 1);
    here.problems = [];
    Object.assign(here.repos[0], github);
    here.repos[0].roadmaps = here.repos[0].roadmaps.slice(0, 1);
    here.repos[0].roadmaps[0].epics = [{ ...here.repos[0].roadmaps[0].epics[0], prs: [], merged: 0, total: 2,
      prs_read: github.github_state === "ok" }];
    const { view } = viewOf({ ...FIXTURE, docs: { "": here } });
    view.folders = new Map([[null, ["/w"]]]);
    const cards = [...walk(homeView(THEME, view))].flatMap((n) => n.calls.filter(([name]) => name === "content").map(([, card]) => textsOf(card[NODE])));
    return [textsOf(frame(THEME, view, null)[NODE]).join("|"), textsOf(boardView(THEME, view)[NODE]), cards.flat()];
  };
  const [bar, board, cards] = shown({ github: null, github_state: "failed" });
  assert.ok(bar.includes(W.openPrsUnknown) && !bar.includes(W.openPrs(0)), bar);
  for (const texts of [board, cards]) assert.ok(texts.includes(W.prsUnknown) && !texts.includes(W.prs(0, 2)), String(texts));
  const [zero, zeroBoard, zeroCards] = shown({ github: { login: "me", open_issues: 0, prs: [], prs_more: false }, github_state: "ok" });
  assert.ok(zero.includes(W.openPrs(0)), zero);                  // 양성 대조 — 받은 결과가 0
  for (const texts of [zeroBoard, zeroCards]) assert.ok(texts.includes(W.prs(0, 2)), String(texts));
});

test("a branch with more PRs than one page: both cards and the GitHub block say it was partly read", () => {   // 설계 §8(B34 를 넓힌 것) · 결정 B48
  const why = "PR 이 많아 일부만 읽은 브랜치: feature/x";
  // before: 앞에서 다 읽은 적이 있는 에픽(10/12) — 이때의 「이상」 은 사유 줄에서만 나온다.
  const shown = (merged, problems, before = false) => {
    const { [""]: here } = structuredClone(FIXTURE.docs);
    here.repos = here.repos.slice(0, 1);
    here.problems = problems;
    here.repos[0].roadmaps = here.repos[0].roadmaps.slice(0, 1);
    const prs = Array.from({ length: 10 }, (_x, i) => ({ number: i + 1, state: merged ? "merged" : "closed" }));
    here.repos[0].roadmaps[0].epics = [{ ...here.repos[0].roadmaps[0].epics[0], prs, merged: merged ? 10 : 0, total: 12, prs_read: false }];
    const { view } = viewOf({ ...FIXTURE, docs: { "": here } });
    if (before) {
      const whole = structuredClone(here);
      whole.problems = [];
      whole.repos[0].roadmaps[0].epics[0].prs_read = true;
      view.states.set(null, accept(accept(null, whole, { github: true, at: 1 }), here, { github: true, at: FIXTURE.now }));
    }
    const home = homeView(THEME, view);
    const cards = [...walk(home)].flatMap((n) => n.calls.filter(([name]) => name === "content").map(([, card]) => textsOf(card[NODE])));
    return [textsOf(home[NODE]), textsOf(boardView(THEME, view)[NODE]), cards.flat()];
  };
  const reason = [{ repo: FIXTURE.docs[""].repos[0].top, part: "github", ref: "", reason: why }];
  for (const [merged, text, before] of [[true, W.prsAtLeast(10, 12), false], [false, W.prsUnknown, false], [true, W.prsAtLeast(10, 12), true]]) {
    const [home, board, cards] = shown(merged, reason, before);
    assert.ok(home.includes(W.githubPartly(why)), String(home));
    for (const texts of [board, cards]) assert.ok(texts.includes(text), String(texts));
  }
  const [home, board, cards] = shown(true, [], true);             // 짝 — 사유가 없으면 까닭도 「이상」 도 없다
  assert.ok(!home.includes(W.githubPartly(why)));
  for (const texts of [board, cards]) assert.ok(!texts.includes(W.prsAtLeast(10, 12)) && texts.includes(W.prs(10, 12)), String(texts));
});

test("first collection pending: the top bar does not count open PRs yet", () => {                       // 결정 B48
  const { view } = viewOf({ ...FIXTURE, docs: {} });
  const bar = textsOf(frame(THEME, view, null)[NODE]).join("|");
  assert.ok(bar.includes(W.openPrsUnknown), bar);
});

test("a machine whose collector was not found shows the reason it gave", () => {                         // §4 — 받은 까닭 그대로
  const texts = (why) => textsOf(frame(THEME, withoutRepos({ lab: notFound(null, ["/far"], why) }).view, null)[NODE]);
  assert.ok(texts("설치 기록이 없다: /x").includes("설치 기록이 없다: /x"));
  assert.ok(!texts("").includes(""));                            // 까닭이 비었으면 빈 줄을 그리지 않는다
});

// 열린 PR 을 다 읽지 못한 레포는 묶음 머리의 수에도 「이상」 이 붙는다(AC26).
test("home: each PR group count is a lower bound when more PRs were not read", () => {
  const labels = Object.values(W.groups);
  const heads = (more) => {
    const docs = structuredClone(FIXTURE.docs);
    for (const doc of Object.values(docs)) for (const repo of doc.repos) if (repo.github) repo.github.prs_more = more;
    const texts = textsOf(homeView(THEME, viewOf({ ...FIXTURE, docs }).view)[NODE]);
    return texts.filter((x) => labels.some((l) => x.startsWith(`${l} `)) && !x.includes(" · "));
  };
  const forms = (form) => heads(form === W.withCountAtLeast).map((x) => labels.some((l) => [...Array(20).keys()].some((n) => form(l, n) === x)));
  assert.ok(heads(false).length >= 2);                          // 전제: 묶음이 여럿 그려진다
  assert.ok(forms(W.withCountAtLeast).every(Boolean), String(heads(true)));
  assert.ok(forms(W.withCount).every(Boolean), String(heads(false)));
});

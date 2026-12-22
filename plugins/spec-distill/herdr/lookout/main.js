import { View, div } from "gpui-kit";
import { v_flex } from "gpui-base";
import { agents, appHome, checking, closeOverlay, exec, nextCommand, panes, placement, props, readTextFile, run, setBadge, spaces, terminals, theme, window } from "herdr";
import { argv, parse, reasonOf, settle } from "./collector.js";
import { EXEC_TIMEOUT, due, wantsGithub } from "./schedule.js";
import { SEED, START } from "./seed.js";
import { behindTab, foldersByMachine, terms } from "./shape.js";
import { accept, notFound } from "./store.js";
import { sessions } from "./sessions.js";
import { waiting } from "./waiting.js";
import { W } from "./words.js";
import { SIZE } from "./ui.js";
import { SCREENS, emptyNote, floating, frame } from "./frame.js";
import { render as home } from "./view_home.js";
import { render as inbox } from "./view_inbox.js";
import { render as sessionsView } from "./view_sessions.js";
import { render as board } from "./view_board.js";

// 점검용 SEED 를 화면 상태로 — 수집 결과마다 accept(at = SEED.now), missing 마다 notFound. 열쇠 "" 는 이 컴퓨터(null).
// `no_github: ["<머신>"]` 은 GitHub 을 묻지 않은 수집으로 넣는다(점검에서만 쓰는 꼴 — 지휘 판정 C3).
function seeded(seed) {
  const states = new Map();
  const folders = foldersByMachine(terms(seed.raw));
  const noGithub = Array.isArray(seed.no_github) ? seed.no_github : [];
  const machineOf = (key) => (key === "" ? null : key);
  for (const [key, doc] of Object.entries(seed.docs ?? {})) {
    states.set(machineOf(key), accept(null, doc, { github: !noGithub.includes(key), at: seed.now }));
  }
  for (const key of seed.missing ?? []) {
    states.set(machineOf(key), notFound(null, folders.get(machineOf(key)) ?? [], ""));
  }
  return states;
}

// 화면 이름 → 그 화면을 그리는 함수(t, view). 아직 없는 화면과 빈 화면의 글은 제목과 그 글만 그린다.
const VIEWS = { home, inbox, board, sessions: sessionsView };

// 지금 수집 중인 사본 | null. 모듈의 값은 떠 있는 사본(탭 · 덮개)이 함께 쓴다 — 두 사본의 수집이 겹쳐 돌지 않는다(설계 §4).
const collecting = { by: null };

export default class Lookout extends View {
  init(_props, cx) {
    if (START !== null && START !== "float" && !SCREENS.includes(START)) throw new Error(`seed.js 의 START 를 모른다: ${START}`);
    // pick: 터미널 주소 | null. 점검에서는 SEED.pick 이 있으면 첫 길의 pick 으로 쓴다.
    this.route = { view: SCREENS.includes(START) ? START : "home", pick: SEED?.pick ?? null };
    this.states = SEED ? seeded(SEED) : new Map();        // 머신(이 컴퓨터는 null) → MachineState
    this.finished_at = null;                              // 이 사본의 앞 수집이 끝난 때(ms)
    this.boot = null;
    this.badge = undefined;                               // 마지막으로 Dock 에 단 글(처음에는 아직 달지 않음)
    if (checking()) return;   // 점검 중에는 여기서 멈춘다 — 수집기 부르기 · 타이머 · 명령 받기는 이 아래에서만 시작한다
    cx.timer.every(1000, (cx) => this.tick(cx));
    this.collect(cx, false);
    // `herdr-app do lookout.<화면>` — 화면 넷의 이름만 그 화면으로 간다. 그 밖(「focus」 등)은 아무것도 하지 않는다.
    cx.spawn(async (cx) => {
      for (;;) {
        const name = await nextCommand();
        if (SCREENS.includes(name)) this.go({ view: name, pick: null }, cx);
      }
    });
  }

  // 닫힌 사본의 수집은 끝을 알 수 없다 — 다른 사본이 수집할 수 있게 자리를 비운다. 이미 띄운 수집기는 끝까지 돈다.
  async close(_cx) {
    this.release();
  }

  release() {
    if (collecting.by === this) collecting.by = null;
  }

  // 화면의 길을 바꾸고 다시 그린다.
  go(route, cx) {
    this.route = { view: route.view, pick: route.pick ?? null };
    cx.notify();
  }

  // 「터미널로 이동」 — 그 세션의 터미널로 간다. 덮개로 떠 있으면 덮개를 닫는다(덮개가 그 터미널을 가린다).
  jump(address) {
    run("agent.focus", { terminal: address });
    const overlay = props()?.overlay;   // 탭으로 열면 받은 값이 없을 수 있다
    if (overlay) closeOverlay(overlay);
  }

  // 「미리보기」 — 그 터미널을 미리보기로 띄운다. 덮개는 닫지 않는다: 실제 창에서 덮개를 띄운 채 terminal.peek 을
  // 불렀더니 미리보기가 덮개 위에 가려지지 않고 그려졌다(계획 Task 1 Step 4 의 셋째 결과 — 지휘 판정 28).
  // 미리보기를 닫으면 보던 자리로 돌아온다.
  peek(address) {
    run("terminal.peek", { terminal: address });
  }

  // 화면의 시계 — 점검 때는 SEED.now.
  now() {
    return SEED ? SEED.now : Date.now();
  }

  // 뒤 과제의 화면이 받는 화면 객체 — 그릴 때마다 새로 만든다(cx 는 담지 않는다).
  view() {
    const list = terms(this.raw());
    return {
      sessions: sessions(list, this.states),
      states: this.states,
      route: this.route,
      go: (route, cx) => this.go(route, cx),
      refresh: (cx) => this.refresh(cx),
      jump: (address) => this.jump(address),
      peek: (address) => this.peek(address),
      clock: { running: collecting.by !== null, finished_at: this.finished_at },   // 다른 사본의 수집도 「갱신 중」 이다
      now: this.now(),
      folders: foldersByMachine(list),
    };
  }

  // Dock 배지 — 입력 대기 수가 바뀔 때만 단다. 0 이면 지운다. 점검 때는 달지 않는다.
  dock(view) {
    if (checking()) return;
    const n = waiting(view.sessions).length;
    const text = n > 0 ? String(n) : null;
    if (text === this.badge) return;
    this.badge = text;
    setBadge(text);
  }

  // herdr 가 준 정보를 읽는 한 자리. 점검 때는 seed.js 의 자료를 쓴다.
  raw() {
    if (SEED) return SEED.raw;
    return { terminals: terminals(), agents: agents(), panes: panes(), spaces: spaces() };
  }

  // 이 사본이 지금 보이는가 — 창이 보이고, 덮개이거나 Lookout 탭이 앞에 있다.
  shown() {
    if (window()?.visible !== true) return false;
    return props()?.overlay != null || !behindTab("lookout", panes(), spaces());
  }

  // 1초마다 — 지난 시간을 다시 그리고, 때가 되었으면 수집을 시작한다. 떠 있는 블록 · 가려진 화면은 그리지 않는다.
  tick(cx) {
    if (placement() !== null || !this.shown()) return;
    this.collect(cx, false);
    cx.notify();
  }

  // 「새로 고침」 — 돌고 있지 않을 때만 바로 한 번, GitHub 도 다시 묻는다.
  refresh(cx) {
    this.collect(cx, true);
  }

  // 한 번의 수집 — 폴더가 있는 머신마다 함께 부르고, 끝난 머신부터 간직한다. 모두 끝나야 다음 수집이 돈다.
  // 터미널이 하나도 남지 않은 머신의 자료는 버린다(설계 Non-goals). 연결이 끊긴 머신은 터미널이 목록에 남아 여기 들지 않는다.
  // 머신마다 기다리는 allSettled 라서 한 머신이 던져도 자리는 모든 머신이 끝난 뒤에야 빈다.
  collect(cx, manual) {
    if (checking() || placement() !== null) return;
    const now = Date.now();
    const running = collecting.by !== null;
    if (manual ? running : !due({ running, finished_at: this.finished_at, visible: this.shown() }, now)) return;
    const live = foldersByMachine(terms(this.raw()));
    for (const machine of [...this.states.keys()]) if (!live.has(machine)) this.states.delete(machine);
    const machines = [...live];
    if (machines.length === 0) return;
    collecting.by = this;
    cx.spawn(async (cx) => {
      try {
        const boot = await this.bootText();
        await Promise.allSettled(machines.map(async ([machine, folders]) => {
          const github = wantsGithub(this.states.get(machine) ?? null, now, manual);
          const got = boot.text === null ? { kind: "failed", why: boot.why } : await this.ask(boot.text, machine, folders, github);
          this.states.set(machine, settle(this.states.get(machine) ?? null, folders, got, { github, at: Date.now() }));
          cx.notify();
        }));
      } finally {
        this.release();
        this.finished_at = Date.now();
        cx.notify();
      }
    });
  }

  // 시작 글은 처음 한 번 읽는다(읽지 못했으면 다음 수집에서 다시).
  async bootText() {
    if (this.boot === null) {
      try {
        this.boot = await readTextFile(`${appHome()}/mods/lookout/boot.py`);
      } catch (e) {
        return { text: null, why: reasonOf(e) };
      }
    }
    return this.boot === null ? { text: null, why: W.bootMissing } : { text: this.boot, why: null };
  }

  // 머신 하나의 수집. 화면이 밖으로 프로그램을 띄우는 자리는 여기 하나다 — 셸을 거치지 않는다.
  async ask(boot, machine, folders, github) {
    try {
      return parse(await exec("python3", argv(boot, folders, { github }), { on: machine, timeout: EXEC_TIMEOUT }));
    } catch (e) {
      return { kind: "failed", why: reasonOf(e) };
    }
  }

  render(_cx) {
    const t = theme();
    const view = this.view();
    this.dock(view);
    const place = placement();
    if (place !== null || START === "float") return floating(t, view, place);
    const note = emptyNote(view);
    const draw = VIEWS[this.route.view];
    const body = note === null && draw ? draw(t, view) : v_flex().gap(8).p(16)
      .child(div().text_size(SIZE.section).font_semibold().text_color(t.foreground).child(W.screens[this.route.view]))
      .when(note !== null, (el) => el.child(div().text_size(SIZE.body).text_color(t.muted).child(note)));
    return frame(t, view, body);
  }
}

import { View, div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { agents, appHome, checking, exec, panes, placement, readTextFile, spaces, terminals, theme, window } from "herdr";
import { argv, parse, reasonOf, settle } from "./collector.js";
import { EXEC_TIMEOUT, due, wantsGithub } from "./schedule.js";
import { SEED, START } from "./seed.js";
import { foldersByMachine, terms } from "./shape.js";
import { W } from "./words.js";
import { SIZE, icon } from "./ui.js";

const SCREENS = ["home", "inbox", "board", "sessions"];

export default class Lookout extends View {
  init(_props, cx) {
    if (START !== null && !SCREENS.includes(START)) throw new Error(`seed.js 의 START 를 모른다: ${START}`);
    this.screen = START ?? "home";
    this.states = new Map();                              // 머신(이 컴퓨터는 null) → MachineState
    this.clock = { running: false, finished_at: null };   // 「n초 전」 은 화면의 시계로 센다
    this.boot = null;
    if (checking()) return;   // 점검 중에는 여기서 멈춘다 — 수집기 부르기와 타이머는 이 아래에서만 시작한다
    cx.timer.every(1000, (cx) => this.tick(cx));
    this.collect(cx, false);
  }

  // herdr 가 준 정보를 읽는 한 자리. 점검 때는 seed.js 의 자료를 쓴다.
  raw() {
    if (SEED) return SEED.raw;
    return { terminals: terminals(), agents: agents(), panes: panes(), spaces: spaces() };
  }

  // 1초마다 — 지난 시간을 다시 그리고, 때가 되었으면 수집을 시작한다. 떠 있는 블록 · 가린 창은 그리지 않는다.
  tick(cx) {
    if (placement() !== null || window()?.visible !== true) return;
    this.collect(cx, false);
    cx.notify();
  }

  // 「새로 고침」 — 돌고 있지 않을 때만 바로 한 번, GitHub 도 다시 묻는다.
  refresh(cx) {
    this.collect(cx, true);
  }

  // 한 번의 수집 — 폴더가 있는 머신마다 함께 부르고, 끝난 머신부터 간직한다. 모두 끝나야 다음 수집이 돈다.
  // 머신마다 기다리는 allSettled 라서 한 머신이 던져도 running 은 모든 머신이 끝난 뒤에야 꺼진다.
  collect(cx, manual) {
    if (checking() || placement() !== null) return;
    const now = Date.now();
    if (manual ? this.clock.running : !due({ ...this.clock, visible: window()?.visible === true }, now)) return;
    const machines = [...foldersByMachine(terms(this.raw()))];
    if (machines.length === 0) return;
    this.clock = { ...this.clock, running: true };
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
        this.clock = { running: false, finished_at: Date.now() };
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
    const raw = this.raw();
    const nav = v_flex().w(180).flex_none().gap(2).p(10).bg(t.chrome).children(SCREENS.map((name) =>
      h_flex().gap(8).px(8).py(4).rounded(4).items_center().text_size(SIZE.body)
        .text_color(name === this.screen ? t.foreground : t.muted)
        .when(name === this.screen, (el) => el.bg(t.selected))
        .child(icon(name)).child(W.screens[name])));
    const body = v_flex().flex_1().gap(8).p(16)
      .child(div().text_size(SIZE.section).font_semibold().text_color(t.foreground).child(W.screens[this.screen]))
      .when(raw.terminals.length === 0, (el) =>
        el.child(div().text_size(SIZE.body).text_color(t.muted).child(W.noRepos)));
    return v_flex().size_full().bg(t.surface)
      .child(h_flex().px(16).py(10).border_b(1).border_color(t.border)
        .child(div().text_size(SIZE.page).font_semibold().text_color(t.foreground).child(W.title)))
      .child(h_flex().flex_1().child(nav).child(body));
  }
}

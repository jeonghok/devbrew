import { View, div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { agents, checking, panes, spaces, terminals, theme } from "herdr";
import { SEED, START } from "./seed.js";
import { W } from "./words.js";
import { SIZE, icon } from "./ui.js";

const SCREENS = ["home", "inbox", "board", "sessions"];

export default class Lookout extends View {
  init(_props, _cx) {
    if (START !== null && !SCREENS.includes(START)) throw new Error(`seed.js 의 START 를 모른다: ${START}`);
    this.screen = START ?? "home";
    if (checking()) return;   // 점검 중에는 여기서 멈춘다 — 수집기 부르기와 타이머는 이 아래에서만 시작한다
  }

  // herdr 가 준 정보를 읽는 한 자리. 점검 때는 seed.js 의 자료를 쓴다.
  raw() {
    if (SEED) return SEED.raw;
    return { terminals: terminals(), agents: agents(), panes: panes(), spaces: spaces() };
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

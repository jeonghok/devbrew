// 입력 대기 — 왼쪽에 사람을 기다리는 세션(오래 기다린 순), 오른쪽에 고른 항목(설계 §8 · AC22 · AC27 · AC28).
// 선택지는 보이기만 한다 — 누를 수 없다. 화면은 세션에 입력을 보내지 않는다. 버튼 둘은 main.js 의 view.peek · view.jump 다.
import { div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { options, reason, waiting } from "./waiting.js";
import { W } from "./words.js";
import { SIZE, machineMark, statusDot, waited } from "./ui.js";

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

const aside = (t, text) => div().text_size(SIZE.aside).text_color(t.muted).child(text);

// 세션 이름.
function sessionName(t, s, size) {
  return div().min_w(0).truncate().text_size(size).font_semibold().text_color(t.foreground).child(s.name);
}

// 대기 사유와 기다린 시간.
function waitLine(t, view, s) {
  return h_flex().flex_1().min_w(0).items_center().gap(8)
    .child(div().flex_1().min_w(0).truncate().text_size(SIZE.body).text_color(t.foreground)
      .child(reason(s).text ?? W.reasonNone))
    .child(div().flex_none().text_size(SIZE.aside).text_color(t.muted).child(waited(s, view.now)));
}

// 목록의 한 줄 — 이름 · 대기 사유 · 기다린 시간. 누르면 그 항목을 고른다.
function row(t, view, s, here) {
  return h_flex().id(`inbox-${s.address}`).items_center().gap(8).px(8).py(4).rounded(4)
    .when(here, (el) => el.bg(t.selected))
    .when(!here, (el) => el.hover((st) => st.bg(t.hover)))
    .on_click((_e, cx) => view.go({ view: "inbox", pick: s.address }, cx))
    .child(statusDot(t, "blocked"))
    .child(sessionName(t, s, SIZE.body).flex_none().max_w(140))
    .child(waitLine(t, view, s));
}

// 질문 하나의 선택지 — 이름과 설명(설명이 없으면 이름만). 여럿 고르는 질문이면 그 표시.
function question(t, q) {
  return v_flex().gap(4).p(10).rounded(6).border(1).border_color(t.border)
    .children(list(q.options).filter(isObject).map((o) => div().truncate().text_size(SIZE.body).text_color(t.foreground)
      .child(typeof o.description === "string" && o.description !== "" ? W.option(o.label, o.description) : o.label ?? "")))
    .when(q.multi_select === true, (el) => el.child(aside(t, W.multiSelect)));
}

function button(t, id, label, press) {
  return h_flex().id(id).flex_none().items_center().px(10).py(4).rounded(4).border(1).border_color(t.border)
    .text_size(SIZE.body).text_color(t.foreground).hover((st) => st.bg(t.hover))
    .on_click(() => press())
    .child(label);
}

// 고른 항목 — 이름 · 머신 표지 · 대기 사유 · 기다린 시간, 선택지를 붙일 수 있으면 질문마다 선택지, 버튼 둘.
function detail(t, view, s) {
  const questions = list(options(s, view.states.get(s.machine)?.doc?.collected_at)).filter(isObject);
  const answer = questions.length > 0;   // 선택지를 붙였을 때만 「미리보기에서 답하기」(지휘 판정 C18)
  return v_flex().flex_1().min_w(0).gap(12).p(16)
    .child(h_flex().items_center().gap(8)
      .child(statusDot(t, "blocked"))
      .child(sessionName(t, s, SIZE.lead))
      .child(machineMark(t, `inbox-mark-${s.address}`, s.machine, s.cwd)))
    .child(waitLine(t, view, s))
    .children(questions.map((q) => question(t, q)))
    .child(h_flex().gap(8)
      .child(button(t, "inbox-peek", answer ? W.answerInPreview : W.preview, () => view.peek(s.address)))
      .child(button(t, "inbox-jump", W.goToTerminal, () => view.jump(s.address))));
}

// view = main.js 의 화면 객체. 고른 항목은 route.pick 의 주소, 없거나 목록에 없으면 첫 항목이다.
export function render(t, view) {
  const all = waiting(view.sessions);
  if (all.length === 0) return v_flex().p(16).child(aside(t, W.noWaiting));
  const pick = all.find((s) => s.address === view.route.pick) ?? all[0];
  return h_flex().flex_1().items_start()
    .child(v_flex().w(360).flex_none().gap(2).p(10).border_r(1).border_color(t.border)
      .children(all.map((s) => row(t, view, s, s === pick))))
    .child(detail(t, view, pick));
}

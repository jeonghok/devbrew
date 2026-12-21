// 세션 — 레포 › 로드맵으로 나눈 표(설계 §7 · §8 · AC6 · AC7 · AC15 · AC22 · AC29).
// 묶음과 줄 차례는 sessions.js 의 sessionGroups 가 정한다. 줄을 누르면 view.jump, 「미리보기」 는 view.peek(main.js).
import { div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { sessionGroups } from "./sessions.js";
import { W } from "./words.js";
import { SIZE, machineMark, repoName, statusDot, waited } from "./ui.js";

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

const aside = (t, text) => div().text_size(SIZE.aside).text_color(t.muted).child(text);

// 칸의 폭 — 머리와 줄이 함께 쓴다. null 은 남은 폭을 모두 쓰는 칸.
const COLUMNS = [
  ["status", 140], ["role", 56], ["session", null], ["machine", 110], ["place", 190],
  ["model", 160], ["context", 90], ["where", 150], ["preview", 84],
];
const WIDTH = Object.fromEntries(COLUMNS);
const INDENT = 16;   // 담당자 줄 · 기록 줄을 들이는 폭

function cell(name, content) {
  const box = WIDTH[name] === null ? div().flex_1().min_w(0) : div().w(WIDTH[name]).flex_none().min_w(0);
  return box.overflow_hidden().child(content);
}

const textOf = (t, text, color) => div().truncate().text_size(SIZE.body).text_color(color ?? t.foreground).child(text);

// 그 묶음의 로드맵 | null.
function roadmapOf(repo, key) {
  return list(repo?.roadmaps).find((r) => isObject(r) && r.key === key) ?? null;
}

// 묶음 머리 셋 — 로드맵 · 그 레포의 로드맵에 속하지 않은 세션 · 레포를 알 수 없는 세션.
const headTitle = (t, text) => div().text_size(SIZE.section).font_semibold().text_color(t.foreground).child(text);

function roadmapHead(t, g) {
  const roadmap = roadmapOf(g.repo, g.roadmap);
  return headTitle(t, W.groupHead(repoName(g.repo), roadmap?.title ?? g.roadmap));
}

function repoHead(t, g) {
  return headTitle(t, W.groupHead(repoName(g.repo), W.noRoadmapGroup));
}

function strayHead(t) {
  return headTitle(t, W.noRepoGroup);
}

function headRow(t) {
  return h_flex().items_center().gap(8).px(8).py(4).border_b(1).border_color(t.border)
    .children(COLUMNS.map(([name]) => cell(name, aside(t, W.headers[name]))));
}

// 상태와 그 상태가 된 뒤 지난 시간. herdr 가 상태를 주지 않은 세션은 「상태 모름」 만.
function statusCell(t, view, s) {
  const known = typeof s.status === "string" && Object.prototype.hasOwnProperty.call(W.status, s.status);
  const text = s.status == null ? W.statusUnknown : W.line(known ? W.status[s.status] : W.statusUnknown, waited(s, view.now));
  return h_flex().items_center().gap(6).child(statusDot(t, s.status)).child(textOf(t, text));
}

// 역할 — 지휘자 · 담당자 · 세션(설계 §7).
function roleCell(t, s) {
  return textOf(t, W.role[s.role_kind] ?? W.role.session, t.muted);
}

// 이름과 마지막 답의 첫 줄(수집기가 읽었을 때). 담당자 줄은 들인다.
function nameCell(t, s, depth) {
  const last = s.record?.last_line ?? null;
  return v_flex().min_w(0).pl(depth * INDENT)
    .child(div().truncate().text_size(SIZE.body).font_semibold().text_color(t.foreground).child(s.name))
    .when(last !== null, (el) => el.child(div().truncate().text_size(SIZE.aside).text_color(t.muted).child(last)));
}

// 맡은 곳 — 로드맵(지휘자) 또는 로드맵 › 에픽. 브랜치 이름으로 이었으면 「브랜치로 짐작」 을 함께.
function placeCell(t, view, s) {
  if (s.roadmap == null) return div();
  const repo = list(view.states.get(s.repo?.machine ?? null)?.doc?.repos).find((r) => isObject(r) && r.common === s.repo?.common);
  const roadmap = roadmapOf(repo, s.roadmap);
  const title = roadmap?.title ?? s.roadmap;
  let text = title;
  if (s.epic_id != null) {
    const epic = list(roadmap?.epics).find((e) => isObject(e) && e.id === s.epic_id);
    text = W.place(title, epic?.title != null ? W.roadmapEpic(s.epic_id, epic.title) : s.epic_id);
  }
  return v_flex().min_w(0).child(textOf(t, text))
    .when(s.guessed === true, (el) => el.child(aside(t, W.guessed)));
}

// 모델과 effort — 수집기가 읽지 못한 값은 「확인할 수 없음」.
function modelCell(t, s) {
  const model = s.record?.model ?? null;
  const effort = s.record?.effort ?? null;
  const text = model === null && effort === null ? W.cannotTell : W.modelEffort(model ?? W.cannotTell, effort ?? W.cannotTell);
  return textOf(t, text);
}

function contextCell(t, s) {
  const n = s.record?.context_tokens;
  return textOf(t, Number.isFinite(n) ? W.tokens(Math.round(n / 1000)) : W.cannotTell);
}

// 스페이스와 탭 — 둘 다 없으면(pane 이 없는 터미널) 비운다.
function whereCell(t, s) {
  if (s.space == null && s.tab == null) return div();
  return textOf(t, W.where(s.space ?? "", s.tab ?? ""), t.muted);
}

// 「미리보기」 — 누르면 줄의 누르기(터미널로 이동)로 번지지 않게 멈춘다.
function previewButton(t, view, s) {
  return h_flex().id(`sessions-peek-${s.address}`).flex_none().items_center().px(8).py(2).rounded(4).border(1)
    .border_color(t.border).text_size(SIZE.aside).text_color(t.foreground).hover((st) => st.bg(t.hover))
    .on_click((_e, cx) => {
      cx.stop_propagation();
      view.peek(s.address);
    })
    .child(W.preview);
}

// 세션 줄 아래의 서브에이전트 · 백그라운드 기록 — herdr 가 준 제목과 상태.
function recordRows(t, s, depth) {
  return list(s.records).filter(isObject).map((r) =>
    h_flex().items_center().gap(6).pl(WIDTH.status + WIDTH.role + 24 + (depth + 1) * INDENT).py(1)
      .child(statusDot(t, r.state))
      .child(div().truncate().text_size(SIZE.aside).text_color(t.muted).child(W.line(r.title, r.state))));
}

// 한 줄 — 누르면 그 터미널로 간다.
function row(t, view, { session: s, depth }) {
  const line = h_flex().id(`sessions-${s.address}`).items_center().gap(8).px(8).py(4).rounded(4)
    .hover((st) => st.bg(t.hover))
    .on_click(() => view.jump(s.address))
    .child(cell("status", statusCell(t, view, s)))
    .child(cell("role", roleCell(t, s)))
    .child(cell("session", nameCell(t, s, depth)))
    .child(cell("machine", machineMark(t, `sessions-mark-${s.address}`, s.machine, s.cwd)))
    .child(cell("place", placeCell(t, view, s)))
    .child(cell("model", modelCell(t, s)))
    .child(cell("context", contextCell(t, s)))
    .child(cell("where", whereCell(t, s)))
    .child(cell("preview", previewButton(t, view, s)));
  return v_flex().child(line).children(recordRows(t, s, depth));
}

// 묶음 — 머리 · 표 머리 · 줄. 머신은 줄마다 머신 표지로 보인다.
function groupBlock(t, view, g) {
  const head = g.repo === null ? strayHead(t) : g.roadmap === null ? repoHead(t, g) : roadmapHead(t, g);
  return v_flex().gap(4).child(head).child(headRow(t)).children(g.rows.map((r) => row(t, view, r)));
}

export function render(t, view) {
  const groups = sessionGroups(view.sessions, view.states);
  if (groups.length === 0) return v_flex().p(16).child(aside(t, W.noSessions));
  return v_flex().gap(24).p(16).children(groups.map((g) => groupBlock(t, view, g)));
}

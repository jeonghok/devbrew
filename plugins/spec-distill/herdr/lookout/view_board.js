// 전체 보드 — 레포마다 머리(이름 · 머신 표지), 그 아래 로드맵마다 한 줄에 단계 다섯 칸(설계 §3 · §7 · §8 · AC7 · AC10).
// 줄 · 칸 · 카드의 차례와 맡은 세션은 board.js 의 lanes 가 정한다. 카드는 누를 수 없다(에픽 화면은 계획 3).
import { div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { COLUMNS, lanes } from "./board.js";
import { anyDoc, firstPending } from "./store.js";
import { W } from "./words.js";
import { SIZE, icon, machineMark, mergeText, repoName, stageColor, statusDot } from "./ui.js";

const list = (v) => (Array.isArray(v) ? v : []);

const aside = (t, text) => div().text_size(SIZE.aside).text_color(t.muted).child(text);

// 칸의 폭 — 다섯 칸이 남는 폭을 똑같이 나눈다. 칸이 COLUMN_MIN 아래로 줄지 않아, 줄이 LANE_MIN 보다 좁으면 옆으로
// 스크롤된다(카드가 0 폭으로 사라지지 않게 — 세션 화면과 같은 길).
const COLUMN_MIN = 180;
const GAP = 8;
const LANE_MIN = COLUMN_MIN * COLUMNS.length + GAP * (COLUMNS.length - 1);

// 레포 머리 — 아이콘 · 이름 · 머신 표지.
function repoHead(t, id, machine, repo) {
  return h_flex().items_center().gap(6)
    .child(icon("repo", 14))
    .child(div().text_size(SIZE.section).font_semibold().text_color(t.foreground).child(repoName(repo)))
    .child(machineMark(t, id, machine, repo.top ?? list(repo.folders)[0] ?? null));
}

// 줄 머리 — 로드맵 제목(없으면 열쇠).
function laneHead(t, lane) {
  return h_flex().items_center().gap(6)
    .child(icon("roadmap", 14))
    .child(div().truncate().text_size(SIZE.body).font_semibold().text_color(t.foreground).child(lane.title ?? lane.roadmap));
}

// team 형식 로드맵 — 이름과 글 한 줄만(결정 26 · #450).
function teamLine(t) {
  return aside(t, W.teamNotYet);
}

// 칸 머리 — 단계 색과 칸 이름.
function columnHead(t, column) {
  return h_flex().items_center().gap(6)
    .child(div().w(8).h(8).rounded(2).flex_none().bg(stageColor(t, column)))
    .child(div().text_size(SIZE.aside).font_semibold().text_color(t.muted).child(W.columns[column]));
}

// 카드 머리 — 에픽 번호와 제목.
function cardHead(t, epic) {
  return h_flex().gap(6).text_size(SIZE.body).text_color(t.foreground)
    .child(div().flex_none().font_semibold().child(epic.id ?? ""))
    .child(div().min_w(0).truncate().child(epic.title ?? ""));
}

// 단계 낱말 — 컨트롤 플레인이 낸 그대로.
function stageLine(t, epic) {
  return aside(t, epic.stage ?? "").truncate();
}

// 머지 수 — 「화면 글 목록」 의 네 꼴(ui.js 의 mergeText). 둘 다 0 이면 그리지 않는다.
function mergeLine(t, epic) {
  const text = mergeText(epic.count);
  return text === null ? null : aside(t, text).truncate();
}

// 맡은 세션 하나 — 상태 점 · 상태 · 모델. 브랜치 이름으로 이은 세션이면 그 옆에 「브랜치로 짐작」(§7 · 짐작을 사실처럼
// 보이지 않는다).
function ownerLine(t, s) {
  const known = typeof s.status === "string" && Object.prototype.hasOwnProperty.call(W.status, s.status);
  const text = W.line(known ? W.status[s.status] : W.statusUnknown, s.record?.model ?? W.cannotTell);
  return h_flex().items_center().gap(6)
    .child(statusDot(t, s.status))
    .child(div().min_w(0).truncate().text_size(SIZE.aside).text_color(t.foreground).child(text))
    .when(s.guessed === true, (el) => el.child(div().flex_none().text_size(SIZE.aside).text_color(t.muted).child(W.guessed)));
}

// 카드 하나가 에픽 하나 — 누를 수 없다.
function card(t, epic) {
  return v_flex().gap(4).p(8).rounded(6).border(1).border_color(t.border).bg(t.popover)
    .child(cardHead(t, epic))
    .child(stageLine(t, epic))
    .children([mergeLine(t, epic)].filter((x) => x !== null))
    .children(list(epic.owners).map((s) => ownerLine(t, s)));
}

// 칸 하나 — 머리와 그 칸의 카드(받은 차례).
function column(t, lane, name) {
  return v_flex().flex_basis(0).flex_grow(1).flex_shrink(0).min_w(COLUMN_MIN).gap(6)
    .child(columnHead(t, name))
    .children(lane.columns[name].map((epic) => card(t, epic)));
}

// 칸 밖의 에픽 — 번호와 사유. 사유가 없으면 받은 단계 낱말을 보인다.
function unknownLine(t, epic) {
  return div().text_size(SIZE.aside).text_color(t.muted).child(W.unknownStage(epic.id ?? "", epic.reason ?? epic.stage ?? ""));
}

// 로드맵 한 줄 — 머리, 칸 다섯(좁으면 옆으로 스크롤), 그 아래 칸 밖의 에픽.
function lane(t, key, it) {
  const head = laneHead(t, it);
  if (it.team) return v_flex().gap(4).child(head).child(teamLine(t));
  return v_flex().gap(8).child(head)
    .child(v_flex().id(`board-lane-${key}|${it.roadmap}`).overflow_x_scrollbar()
      .child(h_flex().min_w(LANE_MIN).items_start().gap(GAP).children(COLUMNS.map((name) => column(t, it, name)))))
    .children(it.unknown.map((epic) => unknownLine(t, epic)));
}

// 레포 하나 — 머리와 그 레포의 줄(받은 차례).
function repoBlock(t, group) {
  const key = `${group.machine ?? ""}|${group.repo.common}`;
  return v_flex().gap(16)
    .child(repoHead(t, `board-mark-${key}`, group.machine, group.repo))
    .children(group.lanes.map((it) => lane(t, key, it)));
}

export function render(t, view) {
  const groups = [];
  for (const it of lanes(view.states, view.sessions)) {
    const last = groups[groups.length - 1];
    if (last && last.machine === it.machine && last.repo.common === it.repo.common) last.lanes.push(it);
    else groups.push({ machine: it.machine, repo: it.repo, lanes: [it] });
  }
  // 줄이 없으면 — 첫 수집 전이면 「불러오는 중」, 자료를 받았으면 「로드맵이 없습니다」, 받은 자료가 없으면 빈 화면(옆줄의
  // 머신 알림이 까닭을 보인다).
  if (groups.length === 0) {
    const note = firstPending(view.folders, view.states) ? W.loading : anyDoc(view.states) ? W.noRoadmaps : null;
    return v_flex().p(16).when(note !== null, (el) => el.child(aside(t, note)));
  }
  return v_flex().gap(32).p(16).children(groups.map((g) => repoBlock(t, g)));
}

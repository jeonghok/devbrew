// 여러 화면이 함께 쓰는 조각.
import { div, svg } from "gpui-kit";
import { Link, h_flex, v_flex } from "gpui-base";
import { ciOf, mergeOf, reviewOf, safeUrl } from "./github.js";
import { W } from "./words.js";

// 글자 크기는 여섯 단계만 쓴다(설계 §5).
export const SIZE = { page: 22, lead: 15, section: 14, body: 13, aside: 12, mark: 11 };

// 직접 그린 아이콘(한 색 선 그림 · 24×24). 경로는 herdr 홈 기준이다.
export function icon(name, size = 16) {
  return svg(`mods/lookout/icons/${name}.svg`).size(size).flex_none();
}

// 레포 이름 — 읽지 못했으면(null) 받은 첫 폴더의 마지막 이름(결정 31).
export function repoName(repo) {
  if (repo.name != null) return repo.name;
  const first = Array.isArray(repo.folders) ? repo.folders[0] : undefined;
  return typeof first === "string" ? first.split("/").filter((x) => x !== "").pop() ?? first : "";
}

// 단계 칸(board.js 의 COLUMNS 와 칸 밖 "unknown")의 색.
export function stageColor(t, column) {
  const color = { wait: t.idle, design: t.ansi5, plan: t.ansi4, build: t.working, done: t.done }[column];
  return color ?? t.unknown;
}

// 에픽의 머지 수 글 — board.js 의 mergeCount 가 낸 값(null 이면 null).
export function mergeText(m) {
  if (m === null) return null;
  if (m.over) return m.atLeast ? W.prsOverAtLeast(m.merged, m.total) : W.prsOver(m.merged, m.total);
  return m.atLeast ? W.prsAtLeast(m.merged, m.total) : W.prs(m.merged, m.total);
}

// 지난 시간 — 방금 · n초 · n분 · n시간 · n일.
export function elapsed(ms) {
  const s = Math.max(0, Math.floor(ms / 1000));
  if (s < 10) return W.justNow;
  if (s < 60) return W.seconds(s);
  const m = Math.floor(s / 60);
  if (m < 60) return W.minutes(m);
  const h = Math.floor(m / 60);
  if (h < 24) return W.hours(h);
  return W.days(Math.floor(h / 24));
}

// 세션이 지금 상태가 된 뒤 지난 시간. herdr 가 그때를 주지 않았으면 「언제부터인지 모름」.
export function waited(s, now) {
  return s.since == null ? W.sinceUnknown : elapsed(now - s.since);
}

// 머신 표지 — 아이콘과 머신 이름(이 컴퓨터는 null). 이 컴퓨터가 아니면 테두리를 또렷하게, 올리면 경로.
export function machineMark(t, id, machine, path) {
  const far = machine !== null;
  return h_flex().id(id).flex_none().items_center().gap(4).px(6).py(1).rounded(4).border(1)
    .border_color(far ? t.foreground : t.border).text_size(SIZE.mark).text_color(far ? t.foreground : t.muted)
    .when(typeof path === "string" && path !== "", (el) => el.tooltip(path))
    .child(icon("machine", 12)).child(far ? machine : W.thisComputer);
}

// 절 — 무엇의 것인지 표지(scope: 조각 | null)와 제목, 오른쪽 조각(right: 조각 | null), 몸(body: 조각 | 조각 목록).
export function section(t, scope, title, right, body) {
  const head = h_flex().items_center().gap(8)
    .when(scope != null, (el) => el.child(scope))
    .child(div().text_size(SIZE.section).font_semibold().text_color(t.foreground).child(title))
    .child(div().flex_1())
    .when(right != null, (el) => el.child(right));
  const parts = (Array.isArray(body) ? body : [body]).filter((x) => x != null);
  return v_flex().gap(8).child(head).children(parts);
}

// 상태 점 — herdr 가 알린 상태의 색. 상태를 모르면 unknown 색.
export function statusDot(t, status) {
  const color = typeof status === "string" && t[status] ? t[status] : t.unknown;
  return div().w(8).h(8).rounded(4).flex_none().bg(color);
}

// 링크 — 화면에서 주소를 여는 자리는 여기 하나다. `https://github.com/` 로 시작하지 않으면 링크가 아닌 글로 그린다.
export function link(t, id, label, url) {
  const safe = safeUrl(url);
  if (safe === null) return div().flex_none().child(label);
  return Link.new(id).href(safe).flex_none().text_color(t.accent).child(label);
}

// PR 표지 — 번호(링크) · 제목 · 검사 · 병합 · 리뷰 · 늘고 준 줄 수. GitHub 이 준 글은 글자 그대로 한 줄로 자른다.
export function prChip(t, id, pr) {
  const marks = [W.ci[ciOf(pr)], W.merge[mergeOf(pr)], W.review[reviewOf(pr)]].filter((x) => x != null);
  return h_flex().flex_none().items_center().gap(6).px(8).py(2).rounded(10).border(1).border_color(t.border)
    .text_size(SIZE.aside).text_color(t.foreground)
    .child(link(t, id, W.prNumber(pr.number), pr.url))
    .child(div().max_w(320).truncate().child(typeof pr.title === "string" ? pr.title : ""))
    .children(marks.map((m) => div().flex_none().text_color(t.muted).child(m)))
    .when(Number.isInteger(pr.additions) && Number.isInteger(pr.deletions),
      (el) => el.child(div().flex_none().text_color(t.dim).child(W.lines(pr.additions, pr.deletions))));
}

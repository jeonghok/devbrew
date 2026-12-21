// 틀 — 맨 위 줄 · 옆줄 · 떠 있는 블록(설계 §5). 고른 화면(body)은 main.js 가 넘긴다.
// view = main.js 의 화면 객체: { sessions, states, route, go, refresh, clock, now, folders }.
import { div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { run } from "herdr";
import { openCount } from "./github.js";
import { conductorGone, counts } from "./sessions.js";
import { problemsOf } from "./store.js";
import { reason, waiting } from "./waiting.js";
import { W } from "./words.js";
import { SIZE, icon, machineMark, statusDot, waited } from "./ui.js";

export const SCREENS = ["home", "inbox", "board", "sessions"];

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);
const reposOf = (state) => list(state?.doc?.repos).filter(isObject);
const machineName = (machine) => machine ?? W.thisComputer;

// 레포 이름 — 읽지 못했으면(null) 받은 첫 폴더의 마지막 이름(결정 31).
function repoName(repo) {
  if (repo.name != null) return repo.name;
  const first = list(repo.folders)[0];
  return typeof first === "string" ? first.split("/").filter((x) => x !== "").pop() ?? first : "";
}

// 자료를 마지막으로 받은 때(ms) | null.
function lastAt(states) {
  let at = null;
  for (const state of states.values()) if (state?.at != null && (at === null || state.at > at)) at = state.at;
  return at;
}

// 맨 위 줄 — 제목 · 수 넷 · 가장 오래 기다린 세션 · 알림 · 지난 시간과 「새로 고침」.
function topBar(t, view) {
  const c = counts(view.sessions);
  const prs = openCount(view.states);
  const first = waiting(view.sessions)[0] ?? null;
  const newer = [...view.states.values()].some((s) => s?.schema === "newer");
  const at = lastAt(view.states);
  const nums = W.line(W.withCount(W.status.blocked, c.blocked), W.withCount(W.status.working, c.working),
    W.withCount(W.status.done, c.done), prs.more ? W.openPrsAtLeast(prs.n) : W.openPrs(prs.n));
  const oldest = first === null ? div().flex_1() : h_flex().id("top-waiting").flex_1().min_w(0).items_center().gap(6)
    .px(8).py(2).rounded(4).hover((s) => s.bg(t.hover))
    .on_click((_e, cx) => view.go({ view: "inbox", pick: first.address }, cx))
    .child(statusDot(t, "blocked"))
    .child(div().truncate().text_color(t.foreground)
      .child(W.line(first.name, reason(first).text ?? W.reasonNone, waited(first, view.now))));
  const time = W.line(view.clock.running ? W.updating : null,
    at === null ? null : W.updatedAgo(Math.max(0, Math.floor((view.now - at) / 1000))));
  return h_flex().flex_none().items_center().gap(16).px(16).py(10).border_b(1).border_color(t.border).bg(t.chrome)
    .child(div().flex_none().text_size(SIZE.page).font_semibold().text_color(t.foreground).child(W.title))
    .child(div().flex_none().text_size(SIZE.body).text_color(t.foreground).child(nums))
    .child(oldest.text_size(SIZE.body))
    .when(newer, (el) => el.child(div().flex_none().text_size(SIZE.aside).text_color(t.blocked).child(W.screenOld)))
    .when(time !== "", (el) => el.child(div().flex_none().text_size(SIZE.aside).text_color(t.muted).child(time)))
    .child(h_flex().id("refresh").flex_none().items_center().gap(6).px(8).py(4).rounded(4).border(1)
      .border_color(t.border).text_size(SIZE.aside).text_color(t.foreground).hover((s) => s.bg(t.hover))
      .on_click((_e, cx) => view.refresh(cx))
      .child(icon("refresh", 14)).child(W.refresh));
}

// 옆줄의 화면 넷.
function screens(t, view) {
  const label = {
    home: W.screens.home,
    inbox: W.withCount(W.screens.inbox, waiting(view.sessions).length),
    board: W.screens.board,
    sessions: W.withCount(W.screens.sessions, view.sessions.length),
  };
  return v_flex().gap(2).children(SCREENS.map((name) => {
    const here = name === view.route.view;
    return h_flex().id(`nav-${name}`).gap(8).px(8).py(4).rounded(4).items_center().text_size(SIZE.body)
      .text_color(here ? t.foreground : t.muted)
      .when(here, (el) => el.bg(t.selected))
      .when(!here, (el) => el.hover((s) => s.bg(t.hover)))
      .on_click((_e, cx) => view.go({ view: name, pick: null }, cx))
      .child(icon(name)).child(label[name]);
  }));
}

// 그 로드맵의 사유 줄인가 — `ref` 가 로드맵의 경로이거나 「경로 에픽번호」 꼴로 그 경로에서 시작한다.
function ofRoadmap(p, roadmap) {
  const at = roadmap.path;
  return typeof p.ref === "string" && typeof at === "string" && at !== "" && (p.ref === at || p.ref.startsWith(`${at} `));
}

// 옆줄의 레포 하나 — 이름과 머신 표지, 그 아래 로드맵과 에픽(누를 수 없다 — 결정 3).
// 레포 · 로드맵 아래에 그 자리의 알림: 옛 버전(설계 §3) · 이전 내용 · 일부를 읽지 못한 사유(결정 13).
// GitHub 사유는 홈의 GitHub 칸이 보이므로 여기서는 뺀다.
function repoBlock(t, view, machine, state, repo) {
  const key = `${machine ?? ""}|${repo.common}`;
  const path = repo.top ?? list(repo.folders)[0] ?? null;
  const note = (text, color) => div().pl(20).text_size(SIZE.aside).text_color(color ?? t.muted).child(text);
  const all = list(repo.roadmaps).filter(isObject);
  const problems = problemsOf(state, repo).filter((p) => p.part !== "github");
  const repoProblems = problems.filter((p) => !all.some((roadmap) => ofRoadmap(p, roadmap)));
  const sessionsKept = repo.sessions_unread === true && list(repo.sessions).length > 0;   // 앞 수집의 세션을 이었다
  const roadmaps = all.map((roadmap) =>
    v_flex().gap(1)
      .child(h_flex().gap(6).items_center().text_size(SIZE.body).text_color(t.foreground)
        .child(icon("roadmap", 14)).child(div().truncate().child(roadmap.title)))
      .when(conductorGone(repo, roadmap, view.sessions), (el) => el.child(note(W.conductorGone, t.blocked)))
      .when(roadmap.stale === true, (el) => el.child(note(W.showingPrevious)))
      .children(problems.filter((p) => ofRoadmap(p, roadmap)).map((p) => note(W.partlyUnread(p.reason))))
      .children(list(roadmap.epics).filter(isObject).map((epic) =>
        div().pl(20).truncate().text_size(SIZE.aside).text_color(t.muted).child(W.roadmapEpic(epic.id, epic.title)))));
  return v_flex().gap(4)
    .child(h_flex().gap(6).items_center().text_size(SIZE.body).font_semibold().text_color(t.foreground)
      .child(icon("repo", 14)).child(div().truncate().child(repoName(repo)))
      .child(machineMark(t, `mark-${key}`, machine, path)))
    .when(state?.schema === "older", (el) => el.child(note(W.pluginOld, t.blocked)))
    .when(sessionsKept, (el) => el.child(note(W.showingPrevious)))
    .children(repoProblems.map((p) => note(W.partlyUnread(p.reason))))
    .children(roadmaps);
}

// 옆줄 아래 — 수집기를 찾지 못한 머신 · 수집이 실패한 머신 · 어느 레포의 것도 아닌 사유.
function machineNotes(t, view) {
  const out = [];
  for (const [machine, state] of view.states) {
    const lines = [];
    let folders = [];
    if (state?.missing) {
      lines.push(W.collectorMissing);
      folders = list(state.missing.folders);
    } else if (state?.error != null) {
      lines.push(W.machineFailed(machineName(machine), state.error));
      if (state.doc) lines.push(W.showingPrevious);
      folders = view.folders.get(machine) ?? [];
    }
    for (const p of problemsOf(state, null)) lines.push(W.partlyUnread(p.reason));
    if (lines.length === 0) continue;
    out.push(v_flex().gap(2)
      .child(machineMark(t, `note-${machine ?? ""}`, machine, null))
      .children(lines.map((line) => div().text_size(SIZE.aside).text_color(t.foreground).child(line)))
      .children(folders.map((f) => div().truncate().text_size(SIZE.mark).text_color(t.muted).child(f))));
  }
  return out;
}

function sidebar(t, view) {
  const repos = [];
  for (const [machine, state] of view.states) {
    for (const repo of reposOf(state)) repos.push(repoBlock(t, view, machine, state, repo));
  }
  const notes = machineNotes(t, view);
  return v_flex().id("side").w(240).flex_none().gap(12).p(10).bg(t.chrome).border_r(1).border_color(t.border)
    .overflow_y_scrollbar()
    .child(screens(t, view))
    .when(repos.length > 0, (el) => el.child(div().h(1).bg(t.border)).children(repos))
    .when(notes.length > 0, (el) => el.child(div().h(1).bg(t.border)).children(notes));
}

// 빈 화면의 글 — 레포가 하나도 없으면 「git 레포에서 열린 터미널이 없습니다」, 첫 수집 전이면 「불러오는 중」. 그 밖은 null.
export function emptyNote(view) {
  if (view.folders.size === 0) return W.noRepos;
  if (view.states.size === 0) return W.loading;
  const anyDoc = [...view.states.values()].some((s) => s?.doc != null);
  if (anyDoc && [...view.states.values()].every((s) => reposOf(s).length === 0)) return W.noRepos;
  return null;
}

// 틀 전체 — 맨 위 줄, 옆줄과 고른 화면.
export function frame(t, view, body) {
  return v_flex().size_full().bg(t.surface)
    .child(topBar(t, view))
    .child(h_flex().flex_1().min_h(0).child(sidebar(t, view))
      .child(v_flex().id("body").flex_1().min_w(0).overflow_y_scrollbar().child(body)));
}

// 떠 있는 블록 — 숫자 셋만. 누르면 덮개가 뜬다. 옆 가장자리면 세로로 놓는다.
export function floating(t, view, place) {
  const c = counts(view.sessions);
  const box = place?.vertical ? v_flex() : h_flex();
  return box.id("float").gap(10).px(8).py(4).items_center().text_size(SIZE.body).text_color(t.foreground)
    .on_click(() => run("mod.open", { name: "lookout" }))
    .children(["blocked", "working", "done"].map((status) =>
      h_flex().gap(6).items_center().child(statusDot(t, status)).child(W.withCount(W.status[status], c[status]))));
}

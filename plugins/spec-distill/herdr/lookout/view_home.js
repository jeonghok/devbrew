// 홈 — 위에서 아래로 기다리는 세션 · 에픽 진행 · 작업 중인 세션 · 레포마다 GitHub 칸(설계 §8 · AC7 · AC21 · AC26).
// 에픽 진행과 GitHub 칸은 레포마다 나뉜다. 레포는 머신 · `common` 으로 가른다.
import { div } from "gpui-kit";
import { HoverCard, h_flex, v_flex } from "gpui-base";
import { COLUMNS, columnOf, mergeCount, stageBar } from "./board.js";
import { todo } from "./github.js";
import { anyDoc, firstPending } from "./store.js";
import { options, reason, waiting } from "./waiting.js";
import { W } from "./words.js";
import { SIZE, icon, machineMark, mergeText, prChip, repoName, section, stageColor, statusDot, waited } from "./ui.js";

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// 모든 머신의 레포 — { machine, state, repo, key }.
function reposOf(view) {
  const out = [];
  for (const [machine, state] of view.states) {
    for (const repo of list(state?.doc?.repos).filter(isObject)) {
      out.push({ machine, state, repo, key: `${machine ?? ""}|${repo.common}` });
    }
  }
  return out;
}

// 그 레포의 GitHub 사유(GitHub 을 물은 마지막 수집의 것).
const githubNotes = (state, repo) => list(state?.github_notes?.[repo.common]);

// 절 머리의 레포 표지 — 아이콘 · 이름 · 머신 표지.
function repoMark(t, id, { machine, repo }) {
  return h_flex().flex_none().items_center().gap(6)
    .child(icon("repo", 14))
    .child(div().text_size(SIZE.body).font_semibold().text_color(t.foreground).child(repoName(repo)))
    .child(machineMark(t, id, machine, repo.top ?? list(repo.folders)[0] ?? null));
}

const aside = (t, text) => div().text_size(SIZE.aside).text_color(t.muted).child(text);

// 1 기다리는 세션 — 가장 오래 기다린 것 하나와 나머지 수. 누르면 입력 대기 화면의 그 항목.
function waitingSection(t, view) {
  const all = waiting(view.sessions);
  const first = all[0] ?? null;
  if (first === null) return section(t, icon("inbox"), W.waitingSection, null, aside(t, W.noWaiting));
  const collectedAt = view.states.get(first.machine)?.doc?.collected_at;
  const questions = list(options(first, collectedAt));
  const row = h_flex().id("home-waiting").items_center().gap(8).px(8).py(4).rounded(4).hover((s) => s.bg(t.hover))
    .on_click((_e, cx) => view.go({ view: "inbox", pick: first.address }, cx))
    .child(statusDot(t, "blocked"))
    .child(div().flex_none().text_size(SIZE.body).font_semibold().text_color(t.foreground).child(first.name))
    .child(div().flex_1().min_w(0).truncate().text_size(SIZE.body).text_color(t.foreground)
      .child(reason(first).text ?? W.reasonNone))
    .child(div().flex_none().text_size(SIZE.aside).text_color(t.muted).child(waited(first, view.now)));
  const choices = questions.filter(isObject).map((q) => v_flex().gap(2).pl(24)
    .children(list(q.options).filter(isObject).map((o) => div().truncate().text_size(SIZE.aside).text_color(t.foreground)
      .child(o.description == null ? o.label ?? "" : W.option(o.label, o.description))))
    .when(q.multi_select === true, (el) => el.child(aside(t, W.multiSelect))));
  const more = all.length > 1 ? aside(t, W.andMore(all.length - 1)) : null;
  return section(t, icon("inbox"), W.waitingSection, more, [row, ...choices]);
}

// 2 에픽 진행 — 단계 막대와 범례.
function stageLegend(t, counts) {
  const shown = [...COLUMNS, ...(counts.unknown > 0 ? ["unknown"] : [])];
  return h_flex().flex_wrap().gap(12).children(shown.map((c) => h_flex().items_center().gap(4)
    .child(div().w(8).h(8).rounded(2).flex_none().bg(stageColor(t, c)))
    .child(div().text_size(SIZE.aside).text_color(t.muted)
      .child(W.withCount(c === "unknown" ? W.stageUnknown : W.columns[c], counts[c])))));
}

function stageBarOf(t, counts) {
  const shown = [...COLUMNS, "unknown"].filter((c) => counts[c] > 0);
  if (shown.length === 0) return null;
  return h_flex().h(8).w_full().rounded(4).overflow_hidden().gap(1)
    .children(shown.map((c) => div().h_full().flex_basis(0).flex_grow(counts[c]).bg(stageColor(t, c))));
}

// 에픽 카드 — 번호 · 제목 · 단계 낱말 · 머지 수. 올리면 뜬다.
function epicCard(t, epic, cut) {
  const merge = mergeText(mergeCount(epic, cut));
  return v_flex().gap(4).p(10).w(280).rounded(6).border(1).border_color(t.border).bg(t.popover)
    .child(h_flex().gap(6).text_size(SIZE.body).text_color(t.foreground)
      .child(div().flex_none().font_semibold().child(epic.id ?? ""))
      .child(div().truncate().child(epic.title ?? "")))
    .child(aside(t, epic.stage ?? ""))
    .when(merge !== null, (el) => el.child(aside(t, merge)));
}

// 로드맵 한 줄 — 제목과 점 줄(점 하나가 에픽 하나). team 형식은 이름만.
function roadmapRow(t, id, roadmap, cut) {
  const epics = roadmap.layout === "team" ? [] : list(roadmap.epics).filter(isObject);
  return h_flex().items_center().gap(10)
    .child(h_flex().w(200).flex_none().items_center().gap(6)
      .child(icon("roadmap", 14))
      .child(div().truncate().text_size(SIZE.body).text_color(t.foreground).child(roadmap.title ?? "")))
    .child(h_flex().flex_wrap().items_center().gap(6).children(epics.map((epic) =>
      HoverCard.new(`${id}|${epic.id}`).open_delay(250)
        .trigger(div().w(12).h(12).rounded(6).bg(stageColor(t, columnOf(epic.stage) ?? "unknown")))
        .content(epicCard(t, epic, cut)))));
}

function progressBlock(t, entry) {
  const roadmaps = list(entry.repo.roadmaps).filter(isObject);
  const counts = stageBar(roadmaps);
  const cut = githubNotes(entry.state, entry.repo).length > 0;
  const bar = stageBarOf(t, counts);
  return v_flex().gap(8)
    .child(repoMark(t, `home-progress-${entry.key}`, entry))
    .when(bar !== null, (el) => el.child(bar))
    .child(stageLegend(t, counts))
    .children(roadmaps.map((roadmap) => roadmapRow(t, `home-epic-${entry.key}|${roadmap.key}`, roadmap, cut)));
}

// 로드맵이 하나도 없으면 — 첫 수집이 끝나지 않은 머신이 있으면 「불러오는 중」, 자료를 받은 머신이 있으면 「로드맵이
// 없습니다」, 받은 자료가 없으면 아무것도 쓰지 않는다(옆줄의 머신 알림이 까닭을 보인다 — 확인하지 못한 것을 없다고 하지 않는다).
function progressSection(t, view, repos) {
  const withRoadmaps = repos.filter((entry) => list(entry.repo.roadmaps).some(isObject));
  let body = withRoadmaps.map((entry) => progressBlock(t, entry));
  if (withRoadmaps.length === 0) {
    body = firstPending(view.folders, view.states) ? aside(t, W.loading) : anyDoc(view.states) ? aside(t, W.noRoadmaps) : [];
  }
  return section(t, icon("epic"), W.epicProgress, null, body);
}

// 3 작업 중인 세션 — 이름과 작업 중이 된 뒤 지난 시간. 누르면 그 터미널로 간다(설계 §8 — view.jump).
function workingSection(t, view) {
  const working = view.sessions.filter((s) => s.status === "working");
  const body = working.length === 0 ? aside(t, W.noWorking) : working.map((s) =>
    h_flex().id(`home-working-${s.address}`).items_center().gap(8).px(8).py(2).rounded(4).hover((st) => st.bg(t.hover))
      .on_click(() => view.jump(s.address))
      .child(statusDot(t, "working"))
      .child(div().flex_1().min_w(0).truncate().text_size(SIZE.body).text_color(t.foreground).child(s.name))
      .child(div().flex_none().text_size(SIZE.aside).text_color(t.muted).child(waited(s, view.now))));
  return section(t, icon("sessions"), W.workingSection, null, body);
}

// 4 레포 하나의 GitHub 칸 — 머리(고칠 것 · 리뷰할 것 · 열린 이슈 수와 사유), PR 이 있는 묶음만 GROUPS 차례로.
function githubSection(t, view, entry) {
  const { state, repo, key } = entry;
  const scope = repoMark(t, `home-github-${key}`, entry);
  // 아직 한 번도 GitHub 을 묻지 못했다 — 이 머신에서 물은 수집이 없거나, 그 레포를 묻지 않은 수집만 받았다.
  if (state?.github_at == null || repo.github_state === "skipped") {
    return section(t, scope, W.github, null, aside(t, W.githubChecking));
  }
  const failed = repo.github_state === "failed";
  const notes = githubNotes(state, repo).map((why) =>
    div().text_size(SIZE.aside).text_color(t.blocked).child(failed ? W.githubFailed(why) : W.githubPartly(why)));
  const gh = isObject(repo.github) ? repo.github : null;
  if (gh === null) return section(t, scope, W.github, null, notes);
  const prs = list(gh.prs).filter(isObject);
  const box = todo(prs, typeof gh.login === "string" ? gh.login : null);
  const count = (label, n) => (gh.prs_more === true ? W.withCountAtLeast(label, n) : W.withCount(label, n));
  const head = W.line(count(W.groups.fix, box.fix), count(W.groups.review, box.review),
    Number.isInteger(gh.open_issues) ? W.withCount(W.openIssues, gh.open_issues) : null);
  const body = prs.length === 0 ? [aside(t, W.noOpenPrs)] : box.groups.map(({ group, prs: items }) =>
    v_flex().gap(4)
      .child(div().text_size(SIZE.aside).font_semibold().text_color(t.muted).child(W.withCount(W.groups[group], items.length)))
      .child(h_flex().flex_wrap().gap(6).children(items.map((pr) => prChip(t, `home-pr-${key}|${pr.number}`, pr, view.now)))));
  return section(t, scope, W.github, null,
    [div().text_size(SIZE.body).text_color(t.foreground).child(head), ...notes, ...body]);
}

// 레포를 하나도 받지 못했고 첫 수집이 끝나지 않은 머신이 있으면 — GitHub 칸 자리에 「불러오는 중」.
function githubLoading(t) {
  return section(t, null, W.github, null, aside(t, W.loading));
}

export function render(t, view) {
  const repos = reposOf(view);
  return v_flex().gap(24).p(16)
    .child(waitingSection(t, view))
    .child(progressSection(t, view, repos))
    .child(workingSection(t, view))
    .children(repos.length === 0 && firstPending(view.folders, view.states)
      ? [githubLoading(t)] : repos.map((entry) => githubSection(t, view, entry)));
}

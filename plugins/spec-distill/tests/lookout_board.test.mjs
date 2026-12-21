// Lookout 화면이 단계 낱말을 보드 칸으로 옮기고 에픽 카드의 머지 수 · 홈의 단계 막대를 내는 board.js 의 시험
// (화면 껍데기 계획 Task 11), 그리고 전체 보드의 줄을 내는 lanes(Task 17).
//
// 「계획이 정한 테스트」 는 계획 Task 11 · Task 17 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로
// 빈 곳을 찾아 더했다.
//
// Task 11 의 시험에는 도우미가 없다 — 에픽은 { stage } 나 { merged, total } 만, 로드맵은 { layout, epics } 만 쓴다.
// Task 17 의 도우미(판정 C20 — 기본값):
// - `epic(id, stage, merged, total)` → { id, title: `<id> 제목`, stage, reason: null, merged, total }.
// - `statesOf(...repos)` → main.js 의 화면 상태 Map(머신 → { doc: { repos }, github_notes }). 인자 하나가 레포 하나이고
//   { machine = null(이 컴퓨터), common = "/w/.git", roadmaps, notes = [](그 레포의 GitHub 사유) }. 같은 머신의 레포는
//   준 차례로 그 머신 아래에, 머신은 처음 나온 차례로 놓는다.
// - 세션은 sessions.js 가 내는 Session 의 칸 가운데 lanes 가 읽는 것만 쓴다(roadmap · epic_id · repo · address · guessed).
// 단계 낱말은 roadmap_status 가 내는 낱말이고, 처음 보는 낱말 · 사유 · 제목은 지어낸 것이다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_board.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { COLUMNS, columnOf, lanes, mergeCount, stageBar } from "../herdr/lookout/board.js";
import { W } from "../herdr/lookout/words.js";

// Task 17 의 도우미 — 머리 주석을 보라.
function epic(id, stage, merged, total) {
  return { id, title: `${id} 제목`, stage, reason: null, merged, total };
}

function statesOf(...repos) {
  const out = new Map();
  for (const { machine = null, common = "/w/.git", roadmaps, notes = [] } of repos) {
    if (!out.has(machine)) out.set(machine, { doc: { repos: [] }, github_notes: {} });
    const state = out.get(machine);
    state.doc.repos.push({ name: null, common, folders: [], roadmaps });
    state.github_notes[common] = notes;
  }
  return out;
}

// ---- 계획이 정한 테스트 ----

test("stage words fall into five columns; the rest stay out", () => {               // §3
  const want = { 대기: "wait", 준비: "wait", "설계 중": "design", 계획: "plan", "구현 중": "build", "구현 끝": "build", PR: "build",
    "일부 머지 3/4": "build", "진행 중": "build", "결과 받음": "build", 머지됨: "done", 끝남: "done" };
  for (const [stage, col] of Object.entries(want)) assert.equal(columnOf(stage), col, stage);
  for (const stage of ["알 수 없음", "처음 보는 낱말", "", null]) assert.equal(columnOf(stage), null, String(stage));
});

test("merge count: plain, at least, over", () => {                                  // 결정 B34 · B35
  assert.deepEqual(mergeCount({ merged: 1, total: 3 }, false), { merged: 1, total: 3, over: false, atLeast: false });
  assert.deepEqual(mergeCount({ merged: 1, total: 3 }, true), { merged: 1, total: 3, over: false, atLeast: true });
  assert.deepEqual(mergeCount({ merged: 3, total: 2 }, false), { merged: 3, total: 2, over: true, atLeast: false });
  assert.equal(mergeCount({ merged: 3, total: 3 }, false).over, false);
  assert.equal(mergeCount({ merged: 0, total: 0 }, false), null);
  assert.deepEqual(mergeCount({ merged: 0, total: 0 }, true), null);
});

test("stage bar counts every epic once and skips team roadmaps", () => {
  const roadmaps = [{ layout: null, epics: [{ stage: "대기" }, { stage: "PR" }, { stage: "머지됨" }, { stage: "알 수 없음" }] },
                    { layout: "team", epics: [{ stage: "구현 중" }] }];
  assert.deepEqual(stageBar(roadmaps), { wait: 1, design: 0, plan: 0, build: 1, done: 1, unknown: 1 });
});

test("lanes: one per roadmap, epics in their columns, unknown apart, owners attached", () => {   // AC7
  const st = statesOf({ roadmaps: [
    { key: "alpha", layout: null, epics: [epic("E1", "머지됨", 1, 1), epic("E2", "구현 중", 3, 2), epic("E3", "알 수 없음", 0, 1)] },
    { key: "team-one", layout: "team", epics: [epic("T1", "구현 중", 0, 0)] }] });
  const owner = { roadmap: "alpha", epic_id: "E2", repo: { machine: null, common: "/w/.git" }, address: "t2", guessed: true };
  const [alpha, team] = lanes(st, [owner]);
  assert.deepEqual(alpha.columns.done.map((e) => e.id), ["E1"]);
  assert.deepEqual(alpha.columns.build.map((e) => [e.id, e.count.over, e.owners.map((s) => [s.address, s.guessed])]),
    [["E2", true, [["t2", true]]]]);                         // 짐작으로 이은 세션은 그 표시를 카드까지 들고 간다
  assert.deepEqual(alpha.unknown.map((e) => e.id), ["E3"]);
  assert.deepEqual([team.team, team.columns.build.length], [true, 0]);
});

test("lanes mark every card of a repo whose github read was cut", () => {                        // 결정 B34
  const st = statesOf({ roadmaps: [{ key: "alpha", layout: null, epics: [epic("E1", "PR", 1, 3)] }], notes: ["일부"] });
  assert.equal(lanes(st, [])[0].columns.build[0].count.atLeast, true);
});

// ---- 더한 시험 ----

test("columns are in board order (더한 시험)", () => {
  assert.deepEqual(COLUMNS, ["wait", "design", "plan", "build", "done"]);
});

test("design · plan · partial merge match by their start; the other words match whole (더한 시험)", () => {
  for (const [stage, col] of [["설계", "design"], ["설계 검토", "design"], ["계획 쓰는 중", "plan"], ["일부 머지", "build"]]) {
    assert.equal(columnOf(stage), col, stage);
  }
  for (const stage of ["대기 중", "준비 끝", "구현", "PR 열림", "머지됨 뒤", " 설계 중", 7]) assert.equal(columnOf(stage), null, String(stage));
});

test("merge count shows when only one side is zero (더한 시험)", () => {               // 결정 25 — 둘 다 0 일 때만 숨긴다
  assert.deepEqual(mergeCount({ merged: 0, total: 2 }, false), { merged: 0, total: 2, over: false, atLeast: false });
  assert.deepEqual(mergeCount({ merged: 2, total: 0 }, true), { merged: 2, total: 0, over: true, atLeast: true });
});

test("stage bar puts every column word in its place and missing stages in unknown (더한 시험)", () => {
  const stages = ["준비", "설계 중", "계획", "구현 끝", "결과 받음", "끝남", null, "처음 보는 낱말"];
  const roadmaps = [{ layout: null, epics: stages.slice(0, 4).map((stage) => ({ stage })) },
                    { layout: null, epics: stages.slice(4).map((stage) => ({ stage })) }];
  assert.deepEqual(stageBar(roadmaps), { wait: 1, design: 1, plan: 1, build: 2, done: 1, unknown: 2 });
  assert.deepEqual(stageBar([]), { wait: 0, design: 0, plan: 0, build: 0, done: 0, unknown: 0 });
  assert.deepEqual(stageBar([{ layout: "team", epics: [{ stage: "대기" }] }]), { wait: 0, design: 0, plan: 0, build: 0, done: 0, unknown: 0 });
});

test("every column has a word on screen (더한 시험)", () => {                          // 판정 R-T4a — 글자는 보지 않는다
  for (const c of COLUMNS) assert.equal(typeof W.columns[c], "string", c);
});

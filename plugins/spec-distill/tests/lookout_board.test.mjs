// Lookout 화면이 단계 낱말을 보드 칸으로 옮기고 에픽 카드의 머지 수 · 홈의 단계 막대를 내는 board.js 의 시험
// (화면 껍데기 계획 Task 11).
//
// 「계획이 정한 테스트」 는 계획 Task 11 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다.
//
// 도우미는 없다 — 에픽은 { stage } 나 { merged, total } 만, 로드맵은 { layout, epics } 만 쓴다(판정 C20).
// 단계 낱말은 roadmap_status 가 내는 낱말이고, 처음 보는 낱말은 지어낸 것이다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_board.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { COLUMNS, columnOf, mergeCount, stageBar } from "../herdr/lookout/board.js";
import { W } from "../herdr/lookout/words.js";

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

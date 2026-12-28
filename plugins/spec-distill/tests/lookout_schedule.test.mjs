// Lookout 화면이 수집기를 언제 부르는지 정하는 schedule.js 의 시험(화면 껍데기 계획 Task 12).
//
// 「계획이 정한 테스트」 는 계획 Task 12 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_schedule.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { EVERY, EXEC_TIMEOUT, GITHUB_EVERY, due, wantsGithub } from "../herdr/lookout/schedule.js";

// ── 계획이 정한 테스트 ──

test("due: not while running, not while hidden, a minute after the last one ended", () => {   // B28
  assert.equal(due({ running: false, finished_at: null, visible: true }, 0), true);          // 열 때
  assert.equal(due({ running: true, finished_at: null, visible: true }, 0), false);          // 겹치지 않는다
  assert.equal(due({ running: false, finished_at: 1000, visible: true }, 1000 + EVERY - 1), false);
  assert.equal(due({ running: false, finished_at: 1000, visible: true }, 1000 + EVERY), true);
  assert.equal(due({ running: false, finished_at: 1000, visible: false }, 1000 + 10 * EVERY), false);
});

test("github is asked on the first run, on refresh, and every five minutes", () => {
  assert.equal(wantsGithub(null, 0, false), true);
  assert.equal(wantsGithub({ github_at: null }, 0, false), true);
  assert.equal(wantsGithub({ github_at: 1000 }, 1000 + GITHUB_EVERY - 1, false), false);
  assert.equal(wantsGithub({ github_at: 1000 }, 1000 + GITHUB_EVERY, false), true);
  assert.equal(wantsGithub({ github_at: 1000 }, 1001, true), true);
  assert.ok(EXEC_TIMEOUT > 150000);                              // 수집기의 전체 상한보다 길다
});

// ── 더한 시험 ──

test("the intervals are the ones the design names", () => {      // 더한 시험 — B28: 끝난 뒤 1분 · GitHub 5분
  assert.deepEqual([EVERY, GITHUB_EVERY, EXEC_TIMEOUT], [60000, 300000, 180000]);
  assert.ok(EXEC_TIMEOUT <= 600000);                             // herdr 의 exec 상한(10분) 안
});

test("due: running stops it even when the minute has passed, and visible must be true", () => {   // 더한 시험
  assert.equal(due({ running: true, finished_at: 1000, visible: true }, 1000 + 10 * EVERY), false);
  assert.equal(due({ running: false, finished_at: null, visible: false }, 0), false);       // 가린 창은 처음도 기다린다
  assert.equal(due({ running: false, finished_at: null }, 0), false);                       // 창을 모르면(점검) 돌지 않는다
});

test("wantsGithub: a refresh asks even right after a GitHub run; a state without the time asks", () => {   // 더한 시험
  assert.equal(wantsGithub({ github_at: 1000 }, 1000, true), true);
  assert.equal(wantsGithub({ github_at: 1000 }, 1000, false), false);
  assert.equal(wantsGithub({}, 0, false), true);                 // notFound 처럼 github_at 을 모른다
});

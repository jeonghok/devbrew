// Lookout 화면의 입력 대기 목록 · 대기 사유 · 선택지를 내는 waiting.js 의 시험(화면 껍데기 계획 Task 10).
//
// 「계획이 정한 테스트」 는 계획 Task 10 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다.
//
// 도우미 s(address, over) 의 기본값 — Session 하나, 인자로 받은 칸만 덮어쓴다(판정 C20):
//   machine null · pid null · cwd null · branch null · name 주소 · parent null · role null · epic null
//   status "idle" · since null · reason_kind null · reason_text null · records [] · space null · tab null
//   repo { machine: null, common: "/w/.git" } · record null · role_kind "session" · roadmap null · epic_id null
//   guessed false
// 지어낸 값만 쓴다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_waiting.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { waiting, reason, options } from "../herdr/lookout/waiting.js";

function s(address, over = {}) {
  return {
    address, machine: null, pid: null, cwd: null, branch: null, name: address, parent: null, role: null, epic: null,
    status: "idle", since: null, reason_kind: null, reason_text: null, records: [], space: null, tab: null,
    repo: { machine: null, common: "/w/.git" }, record: null, role_kind: "session", roadmap: null, epic_id: null,
    guessed: false, ...over,
  };
}

// ---- 계획이 정한 테스트 ----

test("waiting is oldest first; unknown start goes last", () => {                              // AC22 · §8
  const list = [s("a", { status: "blocked", since: 300 }), s("b", { status: "blocked", since: null }),
                s("c", { status: "working", since: 1 }), s("d", { status: "blocked", since: 100 }),
                s("e", { status: "blocked", since: null })];
  assert.deepEqual(waiting(list).map((x) => x.address), ["d", "a", "b", "e"]);
});

test("reason: herdr first, then waiting_for, then nothing", () => {                           // AC28 · B29
  assert.deepEqual(reason(s("a", { reason_text: "어느 쪽?", record: { waiting_for: "input needed", question: {} } })),
    { from: "herdr", text: "어느 쪽?", question: true });
  assert.deepEqual(reason(s("b", { record: { waiting_for: "permission prompt", question: null } })),
    { from: "claude", text: "permission prompt", question: false });
  assert.deepEqual(reason(s("c", { record: null })), { from: "none", text: null, question: false });
});

test("options only when the read is later than the wait began", () => {                       // AC28 · Review Focus 5
  const q = { asked_at: "2026-01-01T00:00:00Z", questions: [{ multi_select: false, options: [{ label: "가", description: "" }] }] };
  const at = (ms) => new Date(ms).toISOString();
  const asking = (since) => s("a", { status: "blocked", since, record: { question: q, waiting_for: null } });
  assert.deepEqual(options(asking(1000), at(2000)), q.questions);
  assert.equal(options(asking(3000), at(2000)), null);          // 수집이 먼저 — 앞 질문의 선택지일 수 있다
  assert.equal(options(asking(2000), at(2000)), null);          // 같은 때는 뒤가 아니다
  assert.equal(options(asking(null), at(2000)), null);          // 언제부터인지 모른다
  assert.equal(options(asking(1000), "어제쯤"), null);           // 시각을 읽을 수 없다
  assert.equal(options(asking(1000), null), null);
  assert.equal(options(s("b", { status: "blocked", since: 1000, record: { question: null } }), at(2000)), null);
});

// ---- 더한 시험 ----

test("waiting keeps the received order among equal starts and does not touch the input (더한 시험)", () => {
  const list = [s("a", { status: "blocked", since: 100 }), s("b", { status: "done", since: 50 }),
                s("c", { status: "blocked", since: 100 }), s("d", { status: "blocked", since: 0 }),
                s("e", { status: null, since: 10 }), s("f", { status: "idle", since: 20 })];
  const order = list.map((x) => x.address);
  assert.deepEqual(waiting(list).map((x) => x.address), ["d", "a", "c"]);   // since 0 은 「모름」 이 아니다
  assert.deepEqual(list.map((x) => x.address), order);
  assert.deepEqual(waiting([]), []);
});

test("reason: herdr's text wins even without a record; waiting_for fills only when herdr is silent (더한 시험)", () => {
  assert.deepEqual(reason(s("a", { reason_text: "권한 승인", record: null })), { from: "herdr", text: "권한 승인", question: false });
  assert.deepEqual(reason(s("b", { reason_text: null, record: { waiting_for: null, question: { questions: [] } } })),
    { from: "none", text: null, question: true });
  assert.deepEqual(reason(s("c", { reason_text: "", record: { waiting_for: "auth", question: null } })),
    { from: "claude", text: "auth", question: false });         // 빈 글은 알린 글이 아니다
});

test("options read since and collectedAt as times, not as text (더한 시험)", () => {
  const q = { asked_at: null, questions: [{ multi_select: true, options: [{ label: "나", description: "설명" }] }] };
  const asking = (since) => s("a", { status: "blocked", since, record: { question: q, waiting_for: null } });
  // 글자 차례로는 "…T00:00:09Z" 가 since 의 ISO 글 "…T00:00:09.500Z" 보다 뒤지만 시각으로는 앞이다.
  const since = Date.parse("2026-01-01T00:00:09.500Z");
  assert.equal(options(asking(since), "2026-01-01T00:00:09Z"), null);
  assert.deepEqual(options(asking(since), "2026-01-01T00:00:10.000Z"), q.questions);
  assert.equal(options(asking(1000), new Date(2000).toISOString()), q.questions);   // 받은 목록을 그대로 낸다
  assert.equal(options(s("b", { status: "blocked", since: 1000, record: null }), new Date(2000).toISOString()), null);
});

test("options stay off when the session's repo was not read this time (더한 시험 — 판정 C2)", () => {
  const q = { asked_at: null, questions: [{ multi_select: false, options: [] }] };
  const at = new Date(2000).toISOString();
  const asking = (repo) => s("a", { status: "blocked", since: 1000, repo, record: { question: q, waiting_for: null } });
  assert.equal(options(asking({ machine: null, common: "/w/.git", sessions_unread: true }), at), null);
  assert.deepEqual(options(asking({ machine: null, common: "/w/.git" }), at), q.questions);   // 양성 대조
});

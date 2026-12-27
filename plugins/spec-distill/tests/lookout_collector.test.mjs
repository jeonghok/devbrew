// Lookout 화면이 수집기에 넘길 인자와 받은 결과를 읽는 collector.js 의 시험(화면 껍데기 계획 Task 12).
//
// 「계획이 정한 테스트」 는 계획 Task 12 Step 1 의 것이다. 그 뒤의 시험(표시: 더한 시험)은 구현하며 변이로 빈 곳을
// 찾아 더했다. 화면 글은 글자로 물지 않는다 — 자료에서 온 값(종료 코드 · 표준 오류의 줄 · 폴더)과 갈래만 본다.
// 지어낸 값만 쓴다.
//
// Run (리포 루트에서): node --test plugins/spec-distill/tests/lookout_collector.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { argv, parse, settle } from "../herdr/lookout/collector.js";
import { accept } from "../herdr/lookout/store.js";
import { W } from "../herdr/lookout/words.js";

// ── 계획이 정한 테스트 ──

test("argv passes folders as they are, one argument each", () => {                 // Review Focus 1
  const folders = ["/w/repo a", "/w/한글 '폴더'", "/w/$HOME;rm"];
  assert.deepEqual(argv("BOOT", folders, { github: true }), ["-c", "BOOT", "status", ...folders]);
  assert.deepEqual(argv("BOOT", ["/w"], { github: false }), ["-c", "BOOT", "status", "--no-github", "/w"]);
  assert.deepEqual(argv("BOOT", ["/w"], { github: true, collector: "/dev/c.py" }), ["-c", "BOOT", "status", "/w"]);   // 결정 B37 — 수집기를 고르는 길이 없다
});

test("parse tells a result, a missing collector and a failure apart", () => {      // AC8 · Review Focus 2
  const ok = parse({ code: 0, stdout: JSON.stringify({ schema: 2, repos: [] }), stderr: "" });
  assert.deepEqual([ok.kind, ok.doc.schema], ["ok", 2]);
  assert.deepEqual(parse({ code: 3, stdout: "", stderr: "설치 기록 없음\n둘째 줄" }), { kind: "not-found", why: "설치 기록 없음" });
  for (const bad of [{ code: 0, stdout: "", stderr: "" }, { code: 0, stdout: '{"schema": 2, "repos": [', stderr: "" },
                     { code: 0, stdout: "warning\n{}", stderr: "" }, { code: 0, stdout: "[]", stderr: "" },
                     { code: 0, stdout: '{"schema": 2}', stderr: "" }, { code: 1, stdout: "{}", stderr: "Traceback" },
                     { code: 2, stdout: "", stderr: "usage" }]) {
    const got = parse(bad);
    assert.equal(got.kind, "failed", JSON.stringify(bad));
    assert.ok(got.why.length > 0);
  }
});

// ── 더한 시험 ──

test("argv keeps the folders' order and leaves the given list alone", () => {     // 더한 시험
  const folders = ["/b", "/a", "/c d"];
  const got = argv("B", folders, { github: false });
  assert.deepEqual(got.slice(4), ["/b", "/a", "/c d"]);
  assert.deepEqual(folders, ["/b", "/a", "/c d"]);
  assert.equal(got.length, 4 + folders.length);                 // 그 밖의 인자가 없다
});

test("parse: a document with more fields comes through whole", () => {           // 더한 시험
  const doc = { schema: 2, collected_at: "2026-01-01T00:00:00Z", repos: [{ common: "/w/.git" }], problems: [] };
  assert.deepEqual(parse({ code: 0, stdout: JSON.stringify(doc) + "\n", stderr: "경고 한 줄" }), { kind: "ok", doc });
});

test("parse: exit 3 is a missing collector whatever the output says", () => {    // 더한 시험
  const got = parse({ code: 3, stdout: JSON.stringify({ schema: 2, repos: [] }), stderr: "못 찾음" });
  assert.deepEqual(got, { kind: "not-found", why: "못 찾음" });
});

test("parse: JSON that is not an object with a repos list fails", () => {        // 더한 시험
  for (const stdout of ["null", "2", '"x"', '{"repos": {}}', '{"repos": null}', "[{\"repos\": []}]"]) {
    assert.equal(parse({ code: 0, stdout, stderr: "" }).kind, "failed", stdout);
  }
});

test("parse: a failure's reason carries the exit code and the line that holds the cause", () => {   // 더한 시험
  const trace = "Traceback (most recent call last):\n  File x\nPermissionError: [Errno 13] /w\n\n";
  for (const stderr of [trace, `warn: 먼저 나온 줄\n${trace}`]) {                                // 파이썬 오류 — 마지막 줄
    assert.equal(parse({ code: 1, stdout: "", stderr }).why, W.line(W.exitCode(1), "PermissionError: [Errno 13] /w"));
  }
  const usage = "usage: lookout_collect.py [-h]\nlookout_collect.py: error: unrecognized arguments: --x\n";
  assert.equal(parse({ code: 2, stdout: "", stderr: usage }).why, W.line(W.exitCode(2), "lookout_collect.py: error: unrecognized arguments: --x"));
  const plain = parse({ code: 1, stdout: "", stderr: "python3: 없음\n덧붙인 줄" });               // 그 밖은 첫 줄
  assert.equal(plain.why, W.line(W.exitCode(1), "python3: 없음"));
  const killed = parse({ code: 137, stdout: '{"repos": []}', stderr: "" });   // 0 이 아니면 출력이 맞아도 실패
  assert.equal(killed.kind, "failed");
  assert.ok(killed.why.includes("137"), killed.why);
  const noisy = parse({ code: 0, stdout: "oops", stderr: "\nwarn: x\nmore" });   // 빈 첫 줄은 건너뛴다
  assert.ok(noisy.why.includes("warn: x") && !noisy.why.includes("more"), noisy.why);
});

test("settle: a result is accepted, a missing collector keeps its folders, a failure keeps the last document", () => {   // 더한 시험
  const doc = { schema: 2, repos: [{ common: "/w/.git", name: "w", top: "/w", folders: ["/w"], sessions: [], roadmaps: [] }], problems: [] };
  const first = settle(null, ["/w"], { kind: "ok", doc }, { github: true, at: 10 });
  assert.deepEqual(first, accept(null, doc, { github: true, at: 10 }));
  const lost = settle(first, ["/w", "/x"], { kind: "not-found", why: "없음" }, { github: false, at: 20 });
  assert.deepEqual([lost.doc, lost.missing, lost.at], [null, { folders: ["/w", "/x"], why: "없음" }, 10]);   // 받은 때는 앞 값(리뷰 I3)
  const bad = settle(first, ["/w"], { kind: "failed", why: "깨짐" }, { github: false, at: 30 });
  assert.deepEqual([bad.doc === first.doc, bad.error, bad.at, bad.github_at], [true, "깨짐", 10, 10]);
  const again = settle(first, ["/w"], { kind: "ok", doc }, { github: false, at: 40 });
  assert.equal(again.github_at, 10);                            // GitHub 을 묻지 않은 수집은 앞의 때를 잇는다
});

test("settle: a document that breaks accept ends as a failure that keeps the last document", () => {   // 더한 시험 — 리뷰 fix
  const doc = { schema: 2, repos: [{ common: "/w/.git", name: "w", top: "/w", folders: ["/w"], sessions: [], roadmaps: [{ key: "a" }] }], problems: [] };
  const first = settle(null, ["/w"], { kind: "ok", doc }, { github: true, at: 10 });
  const broken = { schema: 2, repos: [{ common: "/w/.git", roadmaps: [null] }], problems: [] };   // 앞 값이 있는 레포의 로드맵이 null
  assert.throws(() => accept(first, broken, { github: true, at: 20 }));                          // 전제 — accept 는 던진다
  for (const github of [true, false]) {
    const got = settle(first, ["/w"], { kind: "ok", doc: broken }, { github, at: 20 });
    assert.deepEqual([got.doc === first.doc, got.at, got.github_at], [true, 10, 10]);
    assert.ok(typeof got.error === "string" && got.error.length > 0, String(got.error));
  }
});

test("parse: a document without a schema number is not the collector's output (더한 시험)", () => {   // 설계 §3
  for (const schema of [undefined, null, "2", 2.5]) {
    assert.deepEqual(parse({ code: 0, stdout: JSON.stringify({ schema, repos: [] }), stderr: "" }), { kind: "failed", why: W.unreadable });
  }
  for (const schema of [1, 9]) assert.equal(parse({ code: 0, stdout: JSON.stringify({ schema, repos: [] }), stderr: "" }).kind, "ok");
});

// 마지막 리뷰 「화면 글」 — JSON 이 아닌 출력과 레포 목록이 없는 출력은 사용자에게 같은 일이다(받은 내용을 읽지 못했다).
test("parse: output that is not JSON and output with no repos list give the same reason word (더한 시험)", () => {
  for (const stdout of ["oops", '{"repos": null}']) {
    const got = parse({ code: 0, stdout, stderr: "" });
    assert.equal(got.why, W.unreadable, stdout);
  }
});

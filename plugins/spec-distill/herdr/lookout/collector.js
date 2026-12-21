// 수집기에 넘길 인자와 받은 결과 읽기. 부르는 일은 main.js 의 한 자리가 한다.
// herdr 를 부르지 않는다(node 가 그대로 읽는다).

import { accept, failed, notFound } from "./store.js";
import { W } from "./words.js";

const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// 파이썬에 넘길 인자 — 시작 글, 「status」, 폴더를 하나씩 글자 그대로. 수집기를 고르는 인자는 없다(결정 B37).
export function argv(boot, folders, { github }) {
  return ["-c", boot, "status", ...(github ? [] : ["--no-github"]), ...folders];
}

// 빈 줄을 건너뛴 첫 줄.
function firstLine(text) {
  const lines = typeof text === "string" ? text.split(/\r?\n/) : [];
  return (lines.find((l) => l.trim() !== "") ?? "").trim();
}

// result = { code, stdout, stderr } — 끝난 명령의 것.
export function parse({ code, stdout, stderr }) {
  const err = firstLine(stderr);
  if (code === 3) return { kind: "not-found", why: err };
  if (code !== 0) return { kind: "failed", why: W.line(W.exitCode(code), err) };
  let doc;
  try {
    doc = JSON.parse(stdout);
  } catch {
    return { kind: "failed", why: W.line(W.notJson, err) };
  }
  if (!isObject(doc) || !Array.isArray(doc.repos)) return { kind: "failed", why: W.line(W.noReposInOutput, err) };
  return { kind: "ok", doc };
}

// 던져진 것의 이유 글.
export const reasonOf = (e) => (e instanceof Error ? e.message : String(e));

// 한 머신의 결과로 그 머신의 새 MachineState 를 만든다. got 은 parse 가 낸 꼴.
// 받은 문서가 accept 를 깨뜨려도 던지지 않고 실패로 끝낸다 — 한 머신이 수집 전체를 먼저 끝내지 않게.
export function settle(prev, folders, got, { github, at }) {
  if (got.kind === "ok") {
    try {
      return accept(prev, got.doc, { github, at });
    } catch (e) {
      return failed(prev, reasonOf(e), at);
    }
  }
  if (got.kind === "not-found") return notFound(folders, got.why, at);
  return failed(prev, got.why, at);
}

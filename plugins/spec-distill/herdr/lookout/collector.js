// 수집기에 넘길 인자와 받은 결과 읽기. 부르는 일은 main.js 의 한 자리가 한다.
// herdr 를 부르지 않는다(node 가 그대로 읽는다).

import { accept, failed, notFound } from "./store.js";
import { W } from "./words.js";

const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// 파이썬에 넘길 인자 — 시작 글, 「status」, 폴더를 하나씩 글자 그대로. 수집기를 고르는 인자는 없다(결정 B37).
export function argv(boot, folders, { github }) {
  return ["-c", boot, "status", ...(github ? [] : ["--no-github"]), ...folders];
}

// 표준 오류에서 까닭이 든 한 줄 — 파이썬 오류(Traceback)와 인자 오류(usage)는 마지막 줄, 그 밖은 첫 줄. 빈 줄은 뺀다.
function causeLine(text) {
  const lines = (typeof text === "string" ? text.split(/\r?\n/) : []).map((l) => l.trim()).filter((l) => l !== "");
  const last = lines.some((l) => l.startsWith("Traceback (")) || lines[0]?.startsWith("usage:");
  return (last ? lines.at(-1) : lines[0]) ?? "";
}

// result = { code, stdout, stderr } — 끝난 명령의 것.
export function parse({ code, stdout, stderr }) {
  const err = causeLine(stderr);
  if (code === 3) return { kind: "not-found", why: err };
  if (code !== 0) return { kind: "failed", why: W.line(W.exitCode(code), err) };
  let doc;
  try {
    doc = JSON.parse(stdout);
  } catch {
    return { kind: "failed", why: W.line(W.unreadable, err) };
  }
  if (!isObject(doc) || !Array.isArray(doc.repos) || !Number.isInteger(doc.schema)) return { kind: "failed", why: W.line(W.unreadable, err) };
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
      return failed(prev, reasonOf(e));
    }
  }
  if (got.kind === "not-found") return notFound(prev, folders, got.why);
  return failed(prev, got.why);
}

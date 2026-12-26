// 열린 PR 을 할 일로 묶고 PR 표지의 상태 · 링크 · 열린 PR 수를 낸다(설계 §8 · AC21 · AC26 · AC15).
// herdr 를 부르지 않는다(node 가 그대로 읽는다). GitHub 의 낱말은 수집기(lookout_github.py)가 실은 그대로다.

import { problemsOf } from "./store.js";

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// 보이는 차례 — 고칠 것 · 리뷰할 것 · 머지 준비 · 기다리는 중 · 초안.
export const GROUPS = ["fix", "review", "ready", "waiting", "draft"];

const CI = { SUCCESS: "pass", PENDING: "running", EXPECTED: "running", FAILURE: "fail", ERROR: "fail" };
const MERGE = { DIRTY: "conflict", BEHIND: "behind", BLOCKED: "blocked", CLEAN: "ready", HAS_HOOKS: "ready" };
const REVIEW = { APPROVED: "approved", CHANGES_REQUESTED: "changes", REVIEW_REQUIRED: "required" };
const STATE = { OPEN: "open", MERGED: "merged", CLOSED: "closed" };

const word = (table, key) => (typeof key === "string" && Object.prototype.hasOwnProperty.call(table, key) ? table[key] : null);

export function ciOf(pr) {
  return word(CI, pr.ci);
}

export function mergeOf(pr) {
  if (pr.mergeable === "CONFLICTING") return "conflict";
  return word(MERGE, pr.merge_state);
}

export function reviewOf(pr) {
  return word(REVIEW, pr.review_decision);
}

// PR 의 상태 — 초안이면 draft, 아니면 GitHub 의 상태. 열린 PR 목록의 PR 에는 state 칸이 없다(열린 PR 이다).
export function stateOf(pr) {
  if (pr.draft === true) return "draft";
  if (pr.state == null) return "open";
  return word(STATE, typeof pr.state === "string" ? pr.state.toUpperCase() : null);
}

// 설계 §8 의 차례로 먼저 맞는 곳. login 이 null 이면(누가 조회했는지 모른다) 2 · 3 은 맞지 않는다.
export function groupOf(pr, login) {
  if (pr.draft === true) return "draft";
  const known = typeof login === "string";
  if (known && pr.author === login && (ciOf(pr) === "fail" || mergeOf(pr) === "conflict" || reviewOf(pr) === "changes")) {
    return "fix";
  }
  if (known && list(pr.review_requests).includes(login)) return "review";
  // 4번 — 검사가 통과했거나 검사가 없다(`ci` null). 처음 보는 검사 낱말은 「없음」 이 아니다.
  if (mergeOf(pr) === "ready" && (ciOf(pr) === "pass" || pr.ci === null)) return "ready";
  return "waiting";
}

// 묶음마다 받은 차례 그대로.
export function grouped(prs, login) {
  const out = Object.fromEntries(GROUPS.map((g) => [g, []]));
  for (const pr of list(prs)) out[groupOf(pr, login)].push(pr);
  return out;
}

// 레포의 GitHub 칸 — 머리의 고칠 것 · 리뷰할 것 수와, PR 이 있는 묶음만 GROUPS 차례로({ group, prs }).
export function todo(prs, login) {
  const g = grouped(prs, login);
  return {
    fix: g.fix.length,
    review: g.review.length,
    groups: GROUPS.filter((k) => g[k].length > 0).map((k) => ({ group: k, prs: g[k] })),
  };
}

// 링크로 열 주소 — 글이고 `https://github.com/` 로 시작할 때만.
export function safeUrl(url) {
  return typeof url === "string" && url.startsWith("https://github.com/") ? url : null;
}

// 그 레포의 GitHub 자료를 한 번이라도 받았는가(조회가 실패하면 store.js 가 앞 값을 둔다).
const received = (repo) => isObject(repo?.github);

// 앞서 받은 문서가 보지 않은 폴더가 있는가 — 어느 레포의 것도 아니고 레포가 아니라고 확인한 것(`skipped`)도 아니면 무엇인지
// 모른다.
function unseen(state, open) {
  const seen = new Set([...list(state?.doc?.repos).filter(isObject).flatMap((repo) => list(repo.folders)), ...list(state?.doc?.skipped)]);
  return open.some((folder) => !seen.has(folder));
}

// 모든 레포의 열린 PR 수 { n, more } — more 는 다 읽지 못한 레포(`prs_more`)나 아직 받지 못한 것이 있는지.
// 받은 레포가 하나도 없고 받지 못한 것이 있으면 n 은 null 이다 — 0 이라 하지 않는다(결정 B48).
// states: Map<머신 이름 | null, MachineState> · folders: Map<머신, 지금 터미널이 열린 폴더들>.
export function openCount(states, folders = new Map()) {
  let n = 0;
  let any = false;
  let more = false;
  // 첫 수집이 끝나지 않은 머신 · 마지막 수집이 실패했고 그 앞 문서가 보지 않은 폴더가 있는 머신
  let missing = [...folders].some(([machine, open]) => {
    const state = states.get(machine);
    return !state || (state.error != null && unseen(state, open));
  });
  for (const state of states.values()) {
    // 문서를 받지 못한 머신 · 레포인지 확인하지 못한 폴더가 있는 머신
    if (state.doc == null || problemsOf(state, null).some((p) => p.part === "roadmap")) missing = true;
    for (const repo of list(state.doc?.repos).filter(isObject)) {
      if (!received(repo)) {
        missing = true;
        continue;
      }
      any = true;
      n += list(repo.github.prs).length;
      if (repo.github.prs_more === true) more = true;
    }
  }
  return !any && missing ? { n: null, more: false } : { n, more: more || missing };
}

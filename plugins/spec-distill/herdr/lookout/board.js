// 단계 낱말을 보드 칸으로 옮기고 에픽 카드의 머지 수 · 홈의 단계 막대 · 전체 보드의 줄을 낸다(설계 §3 · 결정 B34 · B35).
// herdr 를 부르지 않는다(node 가 그대로 읽는다). 단계 낱말은 roadmap_status 가 낸 그대로다.

import { received } from "./github.js";

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// 보드의 칸 차례 — 대기 · 설계 · 계획 · 구현 · 완료.
export const COLUMNS = ["wait", "design", "plan", "build", "done"];

const WHOLE = {
  대기: "wait", 준비: "wait",
  "구현 중": "build", "구현 끝": "build", PR: "build", "진행 중": "build", "결과 받음": "build",
  머지됨: "done", 끝남: "done",
};
const START = [["설계", "design"], ["계획", "plan"], ["일부 머지", "build"]];

// 칸 이름 | null(「알 수 없음」 과 처음 보는 낱말은 칸 밖).
export function columnOf(stage) {
  if (typeof stage !== "string") return null;
  if (Object.prototype.hasOwnProperty.call(WHOLE, stage)) return WHOLE[stage];
  const hit = START.find(([head]) => stage.startsWith(head));
  return hit ? hit[1] : null;
}

// cut: 그 레포의 `github_notes` 가 하나라도 있는가(결정 B34 — 「이상」). 머지된 수와 전체 수가 둘 다 0 이면 null(보이지 않는다).
// known: 그 레포의 GitHub 자료를 한 번이라도 받았는가. 받지 못했으면 머지된 수는 지휘자의 PR 기록에서만 온다 — 0 이면
// 모르는 것이라 merged 를 null 로(결정 B48), 아니면 「이상」 이다.
export function mergeCount(epic, cut, known = true) {
  const { merged, total } = epic;
  if (merged === 0 && total === 0) return null;
  if (!known && merged === 0) return { merged: null, total, over: false, atLeast: false };
  return { merged, total, over: merged > total, atLeast: cut === true || !known };
}

// 홈의 단계 막대 — 에픽 하나를 한 번씩 센다. team 형식 로드맵은 세지 않는다(결정 26).
export function stageBar(roadmaps) {
  const out = { wait: 0, design: 0, plan: 0, build: 0, done: 0, unknown: 0 };
  for (const roadmap of list(roadmaps).filter(isObject)) {
    if (roadmap.layout === "team") continue;
    for (const epic of list(roadmap.epics).filter(isObject)) out[columnOf(epic.stage) ?? "unknown"] += 1;
  }
  return out;
}

// 전체 보드의 줄 — 레포(받은 차례) › 그 레포의 로드맵(받은 차례)마다 하나. 칸마다 그 칸의 에픽을 받은 차례로 두고,
// 칸 밖 단계(「알 수 없음」 · 처음 보는 낱말)의 에픽은 unknown 에 따로 둔다. 에픽마다 머지 수(count — 그 레포의 GitHub
// 사유가 있으면 「이상」)와 맡은 세션(owners)을 붙인다. 맡은 세션은 로드맵 열쇠 · 에픽 번호가 같고 레포가 머신 · `common`
// 으로 그 줄의 레포인 세션이다(설계 §2 의 열쇠 「레포/로드맵」 — 다른 레포의 같은 열쇠에 잇지 않는다). Session 은 다시
// 만들지 않고 그대로 담는다. team 형식 로드맵은 team: true 이고 칸과 unknown 이 비어 있다(결정 26).
// states: Map<머신 이름 | null, MachineState> · list_: Session[]
// → [{ machine, repo, roadmap: 열쇠, title, team, columns: { wait, design, plan, build, done }, unknown }]
export function lanes(states, list_) {
  const all = list(list_);
  const out = [];
  for (const [machine, state] of states ?? []) {
    for (const repo of list(state?.doc?.repos).filter(isObject)) {
      const cut = list(state?.github_notes?.[repo.common]).length > 0;
      const here = (s) => s?.repo != null && s.repo.machine === machine && s.repo.common === repo.common;
      for (const roadmap of list(repo.roadmaps).filter(isObject)) {
        const team = roadmap.layout === "team";
        const columns = Object.fromEntries(COLUMNS.map((c) => [c, []]));
        const unknown = [];
        if (!team) {
          for (const epic of list(roadmap.epics).filter(isObject)) {
            const owners = all.filter((s) => here(s) && s.roadmap === roadmap.key && s.epic_id === epic.id);
            const card = { ...epic, count: mergeCount(epic, cut, received(repo)), owners };
            const column = columnOf(epic.stage);
            (column === null ? unknown : columns[column]).push(card);
          }
        }
        out.push({ machine, repo, roadmap: roadmap.key, title: roadmap.title ?? null, team, columns, unknown });
      }
    }
  }
  return out;
}

// 단계 낱말을 보드 칸으로 옮기고 에픽 카드의 머지 수 · 홈의 단계 막대를 낸다(설계 §3 · 결정 B34 · B35).
// herdr 를 부르지 않는다(node 가 그대로 읽는다). 단계 낱말은 roadmap_status 가 낸 그대로다.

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
export function mergeCount(epic, cut) {
  const { merged, total } = epic;
  if (merged === 0 && total === 0) return null;
  return { merged, total, over: merged > total, atLeast: cut === true };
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

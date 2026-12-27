// 입력 대기 목록 · 대기 사유 · 선택지(설계 §8 입력 대기).
// herdr 를 부르지 않는다(node 가 그대로 읽는다).

const list = (v) => (Array.isArray(v) ? v : []);
const text = (v) => (typeof v === "string" && v !== "" ? v : null);

// status 가 blocked 인 것만 — 기다린 때가 이른 것부터, 그 때를 모르는 것은 뒤에 받은 차례로.
export function waiting(list_) {
  const blocked = list(list_).filter((s) => s.status === "blocked");
  const known = blocked.filter((s) => s.since != null).sort((a, b) => a.since - b.since);
  return [...known, ...blocked.filter((s) => s.since == null)];
}

// herdr 가 알린 글 › 세션 목록의 waiting_for › 없음. 입력 대기 목록(waiting 의 결과)에 쓴다.
export function reason(s) {
  const question = s.record?.question != null;
  const herdr = text(s.reason_text);
  if (herdr) return { from: "herdr", text: herdr, question };
  const claude = text(s.record?.waiting_for);
  if (claude) return { from: "claude", text: claude, question };
  return { from: "none", text: null, question };
}

// 질문의 선택지 — 수집기가 그것을 읽은 때(collectedAt)가 입력 대기가 된 때(since)보다 뒤일 때만.
// 그 레포의 세션을 이번에 읽지 못했으면(앞 수집의 기록을 이은 것) 붙이지 않는다.
export function options(s, collectedAt) {
  const question = s.record?.question;
  if (question == null || s.since == null || s.repo?.sessions_unread) return null;
  const read = typeof collectedAt === "string" ? Date.parse(collectedAt) : NaN;   // 읽을 수 없으면 NaN — 아래 비교가 거짓
  if (!(read > s.since)) return null;
  return question.questions ?? null;
}

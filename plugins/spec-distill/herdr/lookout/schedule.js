// 수집기를 언제 부르는가 — 끝난 뒤 1분, GitHub 은 5분(결정 B28).
// herdr 를 부르지 않는다(node 가 그대로 읽는다). 시간은 모두 ms.

export const EVERY = 60000;
export const GITHUB_EVERY = 300000;
export const EXEC_TIMEOUT = 180000;   // 수집기의 전체 상한보다 길다

// clock = { running, finished_at, visible } — 돌고 있지 않고, 화면이 보이고(창 · 탭), 처음이거나 끝난 뒤 1분이 지났다.
export function due(clock, now) {
  if (clock.running || clock.visible !== true) return false;
  return clock.finished_at == null || now - clock.finished_at >= EVERY;
}

// state: MachineState | null. manual: 사용자가 「새로 고침」 을 눌렀다.
export function wantsGithub(state, now, manual) {
  if (manual || state?.github_at == null) return true;
  return now - state.github_at >= GITHUB_EVERY;
}

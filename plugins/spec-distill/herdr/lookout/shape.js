// herdr 가 준 터미널 · 에이전트 · pane · 스페이스 목록에서 화면이 쓰는 값만 고른다.
// herdr 를 부르지 않는다(node 가 그대로 읽는다).

const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);
const list = (v) => (Array.isArray(v) ? v : []);
const orNull = (v) => (v === undefined ? null : v);

// "mac2/t7" 이면 "mac2", "t7" 이면 null.
export function machineOf(address) {
  if (typeof address !== "string") return null;
  const i = address.indexOf("/");
  return i > 0 ? address.slice(0, i) : null;
}

// 대기 사유 글 앞의 「answer:」 를 뗀다.
const reasonText = (msg) => (typeof msg === "string" ? msg.replace(/^\s*answer:\s*/, "") : null);

// 그 터미널의 상태와 그 상태가 된 때. agents() 는 pane 이 있는 터미널만 싣는다 — 그 값을 먼저 쓰고, 거기 없으면(hc 로
// 띄워 pane 이 없는 담당자 세션) 터미널의 것을 쓴다. 그런 터미널은 herdr 옆줄(mods/agents)처럼
// error 를 blocked 로, done 을 idle 로 읽는다(결정 B45).
function statusOf(agent, t) {
  if (agent) return { status: orNull(agent.status), since: orNull(agent.since) };
  const status = { error: "blocked", done: "idle" }[t.status] ?? orNull(t.status);
  return { status, since: orNull(t.status_ms) };
}

// 서브에이전트 · 백그라운드 기록 — 열쇠를 id 로 붙인 목록.
function recordsOf(t) {
  const map = isObject(t.records) ? t.records : isObject(t.report?.records) ? t.report.records : {};
  return Object.entries(map).map(([id, r]) => ({
    id,
    app: orNull(r?.app),
    state: orNull(r?.state),
    title: orNull(r?.title),
  }));
}

// raw = { terminals, agents, panes, spaces } — 터미널 차례를 지킨다.
export function terms(raw) {
  const agents = list(raw?.agents);
  const panes = list(raw?.panes);
  const spaces = list(raw?.spaces);
  return list(raw?.terminals).map((t) => {
    const address = t.address;
    const agent = agents.find((a) => a.address === address);
    const pane = panes.find((p) => p.terminal === address);
    const space = pane ? spaces.find((s) => list(s.tabs).some((x) => x.id === pane.tab)) : undefined;
    const tab = space ? list(space.tabs).find((x) => x.id === pane.tab) : undefined;
    const fg = isObject(t.foreground) ? t.foreground : {};
    const labels = isObject(t.labels) ? t.labels : {};
    return {
      address,
      machine: space ? orNull(space.machine) : machineOf(address),
      pid: Number.isInteger(fg.pid) ? fg.pid : null,
      cwd: fg.cwd || pane?.cwd || t.cwd || null,
      branch: orNull(pane?.branch),
      name: t.name || t.title || address,
      parent: orNull(t.parent),
      role: orNull(labels.role),
      epic: orNull(labels.epic),
      ...statusOf(agent, t),
      reason_kind: orNull(t.report?.kind),
      reason_text: reasonText(t.report?.msg),
      records: recordsOf(t),
      space: space ? orNull(space.name) : null,
      tab: tab ? orNull(tab.name) : null,
    };
  });
}

// 그 mod 의 탭이 모두 가려져 있는가 — 다른 탭 · 다른 스페이스 · 크게 띄운 pane 의 뒤. 탭으로 띄운 것이 없으면 false.
// herdr 는 탭의 mod 에게 제 pane 을 알려 주지 않는다. 탭이 여럿이면 하나라도 앞에 있을 때 가려지지 않은 것으로 본다.
export function behindTab(mod, panes, spaces) {
  const mine = list(panes).filter((p) => p.mod === mod);
  const front = list(spaces).filter((s) => s.active).flatMap((s) => list(s.tabs)).filter((t) => t.active);
  return mine.length > 0 && !mine.some((p) => front.some((t) => t.id === p.tab && (!t.zoomed || p.zoomed)));
}

// 머신마다 cwd 가 있는 터미널의 폴더 — 겹침 없이 처음 본 차례. 이 컴퓨터의 열쇠는 null.
export function foldersByMachine(list_) {
  const out = new Map();
  for (const t of list_) {
    if (!t.cwd) continue;
    if (!out.has(t.machine)) out.set(t.machine, []);
    const folders = out.get(t.machine);
    if (!folders.includes(t.cwd)) folders.push(t.cwd);
  }
  return out;
}

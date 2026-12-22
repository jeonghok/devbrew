// 터미널과 수집기의 세션을 잇고 역할 · 맡은 곳 · 수를 낸다(설계 §7).
// herdr 를 부르지 않는다(node 가 그대로 읽는다). 받은 값은 고치지 않고 새 값을 만든다.

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

const reposOf = (state) => list(state?.doc?.repos).filter(isObject);

// 그 머신의 수집 결과에서 pid 가 같은 세션 — { repo, record } | null.
function joinRecord(repos, pid) {
  if (pid == null) return null;
  for (const repo of repos) {
    const record = list(repo.sessions).find((x) => isObject(x) && x.pid === pid);
    if (record) return { repo, record };
  }
  return null;
}

// Session 의 repo — 이번에 세션을 싣지 못한 레포면 그 표시를 함께 단다(선택지를 붙이지 않게 — waiting.js).
function repoRef(machine, repo) {
  const out = { machine, common: repo.common };
  if (repo.sessions_unread) out.sessions_unread = true;
  return out;
}

// 지휘 표지가 그 세션 번호인 로드맵의 열쇠 | null.
function conductedRoadmap(repo, record) {
  if (!record || record.session_id == null) return null;
  const hit = list(repo?.roadmaps).find((r) => isObject(r) && r.conductor_session === record.session_id);
  return hit ? hit.key : null;
}

// 브랜치가 그 레포의 에픽 브랜치와 같은 에픽 — 정확히 하나일 때만 { roadmap, epic_id }.
function epicByBranch(repo, branch) {
  if (!repo || branch == null) return null;
  const hits = [];
  for (const r of list(repo.roadmaps).filter(isObject)) {
    for (const e of list(r.epics).filter(isObject)) {
      if (list(e.branches).some((b) => isObject(b) && b.branch === branch)) hits.push({ roadmap: r.key, epic_id: e.id });
    }
  }
  return hits.length === 1 ? hits[0] : null;
}

// list: Term[] · states: Map<머신 이름 | null, MachineState>
export function sessions(list_, states) {
  const base = [];
  for (const t of list(list_)) {
    const repos = reposOf(states?.get(t.machine));
    const joined = joinRecord(repos, t.pid);
    if (t.status == null && !joined) continue;
    const repo = joined ? joined.repo : repos.find((r) => t.cwd != null && list(r.folders).includes(t.cwd)) ?? null;
    base.push({ t, repo, record: joined ? joined.record : null, conducts: joined ? conductedRoadmap(repo, joined.record) : null });
  }
  // 지휘자의 주소 → 그 줄(base). 로드맵 이름은 레포마다 따로라(설계 §2 「레포/로드맵」) 레포까지 같아야 잇는다.
  const conductorAt = new Map(base.filter((b) => b.conducts != null).map((b) => [b.t.address, b]));

  return base.map(({ t, repo, record, conducts }) => {
    let role_kind = "session";
    let roadmap = null;
    let epic_id = null;
    let guessed = false;
    if (conducts != null) {
      role_kind = "conductor";
      roadmap = conducts;
    } else if (t.role === "worker") {
      role_kind = "worker";
      const lead = conductorAt.get(t.parent);
      if (lead && repo && lead.t.machine === t.machine && lead.repo.common === repo.common) {
        roadmap = lead.conducts;
        epic_id = t.epic;
      }
    } else {
      const hit = epicByBranch(repo, t.branch);
      if (hit) {
        roadmap = hit.roadmap;
        epic_id = hit.epic_id;
        guessed = true;
      }
    }
    return { ...t, repo: repo ? repoRef(t.machine, repo) : null, record, role_kind, roadmap, epic_id, guessed };
  });
}

// 상태를 알리지 않은 줄(status null)은 세지 않는다(§7).
export function counts(list_) {
  const out = { blocked: 0, working: 0, done: 0 };
  for (const s of list(list_)) if (Object.prototype.hasOwnProperty.call(out, s.status)) out[s.status] += 1;
  return out;
}

// 지휘 표지에 적힌 세션이 지금 없다 — herdr 의 터미널에도, 수집기가 읽은 그 레포의 세션에도 없다(herdr 밖이나 tmux 안에서
// 도는 세션은 수집기만 안다). 그 레포의 세션을 이번에 읽지 못했으면 「없다」 고 하지 않는다.
export function conductorGone(repo, roadmap, list_) {
  if (repo?.sessions_unread) return false;
  const id = roadmap?.conductor_session;
  if (id == null) return false;
  if (list(repo?.sessions).some((x) => isObject(x) && x.session_id === id)) return false;
  return !list(list_).some((s) => s.record?.session_id === id);
}

// 지휘자(depth 0) 바로 아래에 그 지휘자가 부모인 담당자(depth 1), 그 뒤에 나머지 — 각각 받은 차례.
function rowsOf(list_) {
  const rows = [];
  const placed = new Set();
  for (const lead of list_.filter((s) => s.role_kind === "conductor")) {
    rows.push({ session: lead, depth: 0 });
    placed.add(lead);
    for (const s of list_) {
      if (s.role_kind === "worker" && s.parent === lead.address && !placed.has(s)) {
        rows.push({ session: s, depth: 1 });
        placed.add(s);
      }
    }
  }
  for (const s of list_) if (!placed.has(s)) rows.push({ session: s, depth: 0 });
  return rows;
}

// 세션 화면의 묶음 — 레포(받은 차례) › 그 레포의 로드맵(받은 차례) › 그 레포의 「로드맵에 속하지 않은 세션」 ›
// 맨 끝에 「레포를 알 수 없는 세션」. 세션이 없는 묶음은 내지 않는다. 세션의 레포는 머신 · `common` 으로 찾는다
// (Session 은 다시 만들지 않고 그대로 담는다).
// list: Session[] · states: Map<머신 이름 | null, MachineState> → [{ machine, repo, roadmap, rows: [{ session, depth }] }]
export function sessionGroups(list_, states) {
  const all = list(list_);
  const used = new Set();
  const take = (keep) => {
    const got = all.filter((s) => !used.has(s) && keep(s));
    for (const s of got) used.add(s);
    return got;
  };
  const out = [];
  for (const [machine, state] of states ?? []) {
    for (const repo of reposOf(state)) {
      const here = (s) => s.repo != null && s.repo.machine === machine && s.repo.common === repo.common;
      for (const roadmap of list(repo.roadmaps).filter(isObject)) {
        const got = take((s) => here(s) && s.roadmap != null && s.roadmap === roadmap.key);
        if (got.length > 0) out.push({ machine, repo, roadmap: roadmap.key, rows: rowsOf(got) });
      }
      const rest = take(here);
      if (rest.length > 0) out.push({ machine, repo, roadmap: null, rows: rowsOf(rest) });
    }
  }
  const stray = take(() => true);
  if (stray.length > 0) out.push({ machine: null, repo: null, roadmap: null, rows: rowsOf(stray) });
  return out;
}

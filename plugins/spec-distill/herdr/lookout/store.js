// 머신마다 받은 수집기 출력을 간직한다 — 이번에 읽지 못한 것은 앞 값을 잇는다.
// herdr 를 부르지 않는다(node 가 그대로 읽는다). 받은 출력은 고치지 않고 새 값을 만든다.

export const KNOWN_SCHEMA = 2;

const list = (v) => (Array.isArray(v) ? v : []);
const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);
const byKey = (items, key) => new Map(list(items).filter(isObject).map((x) => [x[key], x]));

function schemaOf(n) {
  if (n > KNOWN_SCHEMA) return "newer";
  if (n < KNOWN_SCHEMA) return "older";
  return "same";
}

// 사유 줄이 그 레포의 것인가 — `repo` 가 레포의 `top` 이거나 받은 폴더 가운데 하나.
function owns(repo, p) {
  return typeof p.repo === "string" && (p.repo === repo.top || list(repo.folders).includes(p.repo));
}

// GitHub 을 묻지 않았거나 조회가 실패한 수집 — 로드맵의 이슈와 에픽 PR 의 GitHub 칸을 앞 값으로.
// 이 수집은 PR 을 PR 캐시에서만 찾는다. 캐시에 없는 PR 은 앞 값을 덧붙이고, 캐시가 상태를 모르는 PR(`unknown`)은
// 앞 값의 상태를 쓴다. GitHub 이 머지됐다고 한 PR 은 되돌아가지 않는다 — 캐시가 낡아 「열림」 이어도 앞 값을 쓴다. 그렇게 이은 것이 있으면 머지 수를 수집기와 같은 셈(상태가 merged 인 PR 의 수)으로 다시 센다.
function keepRoadmapGithub(roadmap, before) {
  if (!before) return roadmap;
  const epicsBefore = byKey(before.epics, "id");
  const epics = list(roadmap.epics).map((epic) => {
    if (!isObject(epic)) return epic;
    const oldEpic = epicsBefore.get(epic.id);
    const prsBefore = byKey(oldEpic?.prs, "number");
    let kept = false;
    const prs = list(epic.prs).map((pr) => {
      const old = prsBefore.get(pr?.number);
      if (!old) return pr;
      const out = { ...pr };
      for (const k of ["opened_at", "merged_at", "url"]) if (out[k] == null) out[k] = old[k];
      const unsure = out.state == null || out.state === "unknown";
      if (old.state !== out.state && (old.state === "merged" || (unsure && old.state != null && old.state !== "unknown"))) {
        out.state = old.state;
        kept = true;
      }
      return out;
    });
    const seen = new Set(prs.filter(isObject).map((pr) => pr.number));
    const carried = list(oldEpic?.prs).filter((pr) => isObject(pr) && !seen.has(pr.number));
    if (carried.length > 0) kept = true;
    const all = [...prs, ...carried];
    return kept ? { ...epic, prs: all, merged: all.filter((pr) => isObject(pr) && pr.state === "merged").length } : { ...epic, prs };
  });
  return { ...roadmap, issues: before.issues, epics };
}

// GitHub 에서 PR 을 한 번도 읽지 못한 에픽에 `prs_unread` 를 붙인다 — 그 에픽의 머지 수 0 은 모르는 것이다(결정 B48).
// 이번에 GitHub 을 읽었으면 읽은 것이다. 다만 지휘자의 기록을 읽지 못한 로드맵(그 로드맵의 사유가 있고 PR 이 비었다)은
// 수집기가 PR 을 잇지 않은 것이라 읽지 못한 것으로 본다. GitHub 을 읽지 않은 수집이면 앞 값을 따른다.
function markUnread(roadmap, before, read, why) {
  const epicsBefore = byKey(before?.epics, "id");
  const cut = why.some((p) => p.ref === roadmap.path);
  return { ...roadmap, epics: list(roadmap.epics).map((epic) => {
    if (!isObject(epic)) return epic;
    const old = epicsBefore.get(epic.id);
    const unread = read ? cut && list(epic.prs).length === 0 : !old || old.prs_unread === true;
    return unread ? { ...epic, prs_unread: true } : epic;
  }) };
}

function acceptRepo(repo, before, problems, github) {
  const out = { ...repo };
  for (const k of ["name", "top", "github_url"]) if (out[k] == null && before) out[k] = before[k];
  const mine = problems.filter((p) => owns(out, p));

  const why = mine.filter((p) => p.part === "roadmap");
  const roadmapsBefore = byKey(before?.roadmaps, "key");
  let roadmaps = list(out.roadmaps).map((r) =>
    markUnread(r, roadmapsBefore.get(r.key), github && out.github_state === "ok", why));
  if (before) {
    if (!github) {
      out.github = before.github;
      out.github_state = before.github_state;
      roadmaps = roadmaps.map((r) => keepRoadmapGithub(r, roadmapsBefore.get(r.key)));
    } else if (out.github_state === "failed" && before.github) {
      out.github = before.github;
      roadmaps = roadmaps.map((r) => keepRoadmapGithub(r, roadmapsBefore.get(r.key)));
    }
    const now = new Set(roadmaps.map((r) => r.key));
    for (const old of list(before.roadmaps)) {
      if (now.has(old.key)) continue;
      if (why.some((p) => p.ref === "" || p.ref === old.path)) roadmaps = [...roadmaps, { ...old, stale: true }];
    }
  }
  out.roadmaps = roadmaps;

  // 세션 줄 — `repo` 가 null 이면 세션 목록 자체를 받지 못했다(모든 레포에 걸린다). 앞 값을 이었으면 `sessions_kept`
  // 를 붙인다 — 앞 값이 없으면 이번에 실은 세션이 그대로 남고, 그것은 이은 것이 아니다.
  if (problems.some((p) => p.part === "sessions" && (p.repo == null || owns(out, p)))) {
    out.sessions_unread = true;
    if (before) {
      out.sessions = before.sessions;
      out.sessions_kept = true;
    }
  }
  return out;
}

// prev: MachineState | null. github: 이번 수집이 GitHub 을 물었는가. at: 받은 때(ms).
export function accept(prev, doc, { github, at }) {
  const problems = list(doc.problems).filter(isObject);
  const reposBefore = byKey(prev?.doc?.repos, "common");
  const repos = list(doc.repos).filter(isObject).map((r) => acceptRepo(r, reposBefore.get(r.common), problems, github));
  let notes = prev?.github_notes ?? {};
  if (github) {
    notes = {};
    for (const r of repos) notes[r.common] = problems.filter((p) => p.part === "github" && owns(r, p)).map((p) => p.reason);
  }
  return {
    doc: { ...doc, repos, problems },
    at,
    github_at: github ? at : prev?.github_at ?? null,
    schema: schemaOf(doc.schema),
    error: null,
    missing: null,
    github_notes: notes,
  };
}

// 명령이 실패했거나 출력을 읽지 못했다 — 앞 값을 두고 이유를 단다. 받은 때(at)도 앞 값의 것이다(없으면 null).
export function failed(prev, why) {
  return {
    doc: prev?.doc ?? null,
    at: prev?.at ?? null,
    github_at: prev?.github_at ?? null,
    schema: prev?.schema ?? "same",
    error: why,
    missing: null,
    github_notes: prev?.github_notes ?? {},
  };
}

// 그 머신에서 수집기를 찾지 못했다. 받은 때(at)는 앞 값의 것이다(없으면 null).
export function notFound(prev, folders, why) {
  return { doc: null, at: prev?.at ?? null, github_at: null, schema: "same", error: null, missing: { folders, why }, github_notes: {} };
}

// 첫 수집이 아직 끝나지 않은 머신이 있는가 — folders: 폴더가 있는 머신(Map 의 열쇠), states: 받은 MachineState.
export function firstPending(folders, states) {
  for (const machine of folders?.keys() ?? []) if (!states?.has(machine)) return true;
  return false;
}

// git 레포가 하나도 없다고 확인했는가 — 폴더가 있는 머신을 모두 읽었고, 받은 레포도 확인하지 못했다는 사유도 없다.
export function noRepos(folders, states) {
  if (folders.size === 0) return true;
  if (firstPending(folders, states)) return false;
  return [...states.values()].every((s) =>
    s.doc != null && s.error == null && list(s.doc.repos).length === 0 && problemsOf(s, null).length === 0);
}

// 보일 로드맵이 없는 자리(홈의 에픽 진행 · 전체 보드)에 쓸 글의 이름(words.js 의 열쇠) | null.
// 읽지 못한 머신이나 로드맵이 있으면 null — 옆줄의 알림이 까닭을 보인다.
export function noRoadmapsNote(folders, states) {
  if (firstPending(folders, states)) return "loading";
  if (noRepos(folders, states)) return "noRepos";
  const all = [...states.values()];
  const read = all.every((s) => s.doc != null && s.error == null && !list(s.doc.problems).some((p) => p.part === "roadmap"));
  return read && all.some((s) => list(s.doc.repos).length > 0) ? "noRoadmaps" : null;
}

// 자료를 마지막으로 받은 때(ms) | null — 자료(doc)가 있는 머신만 본다.
export function receivedAt(states) {
  let at = null;
  for (const state of states?.values() ?? []) {
    if (state?.doc != null && state.at != null && (at === null || state.at > at)) at = state.at;
  }
  return at;
}

// 그 레포의 사유 줄. repo 가 null 이면 어느 레포의 것도 아닌 줄(머신 아래에 보인다).
export function problemsOf(state, repo) {
  const problems = list(state?.doc?.problems).filter(isObject);
  const repos = list(state?.doc?.repos).filter(isObject);
  const hit = repo ? problems.filter((p) => owns(repo, p)) : problems.filter((p) => !repos.some((r) => owns(r, p)));
  return hit.map(({ part, ref, reason }) => ({ part, ref, reason }));
}

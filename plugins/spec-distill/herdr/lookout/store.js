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

// 에픽의 PR 과 머지 수. 수집기가 이번에 이 에픽의 답을 모두 받았으면(`prs_read` 가 참) 이번 값 그대로다(결정 B49).
// 아니면 이번 PR(대개 리더의 PR 기록에서 온 것)에 앞 값의 PR 을 잇는다: 이번에 없는 PR 은 덧붙이고, 비어 있는 시각 ·
// 주소와 모르는 상태(`unknown`)는 앞의 것을 쓴다. 머지됐다고 알던 PR 은 기록이 낡아 다른 상태를 내도 되돌리지 않는다.
// 이은 것이 있으면 머지 수를 수집기와 같은 셈(상태가 merged 인 PR 의 수)으로 다시 센다. 다만 전체 수가 0 이면(확인 · 결정 블록이거나
// 상태 계산이 로드맵을 풀지 못해 브랜치를 모른다) PR 만 잇고 세지 않는다 — 그동안 카드에 그리지 않고(결정 B51), 고쳐진 뒤의 수집이 이은 PR 로 센다.
// 앞에서도 답을 받은 적이 없으면 `prs_unread` 를 붙인다 — 그 에픽의 머지 수 0 은 모르는 것이다(결정 B48). 답을 받은 때의
// 브랜치(`prs_read_branches`)에 없던 브랜치가 생겼을 때도 붙인다 — 그 브랜치의 PR 은 물은 적이 없다. 바로 앞 수집과 견주지
// 않는 까닭: 로드맵이 깨진 동안에는 브랜치가 빈 목록으로 온다(결정 B51).
function carryPrs(epic, old) {
  const branches = list(epic.branches).filter(isObject).map((b) => b.branch);
  if (epic.prs_read === true) return { ...epic, prs_read_branches: branches };
  const prsBefore = byKey(old?.prs, "number");
  let kept = false;
  const prs = list(epic.prs).map((pr) => {
    const was = prsBefore.get(pr?.number);
    if (!was) return pr;
    const out = { ...pr };
    for (const k of ["opened_at", "merged_at", "url"]) if (out[k] == null) out[k] = was[k];
    const unsure = out.state == null || out.state === "unknown";
    if (was.state !== out.state && (was.state === "merged" || (unsure && was.state != null && was.state !== "unknown"))) {
      out.state = was.state;
      kept = true;
    }
    return out;
  });
  const seen = new Set(prs.filter(isObject).map((pr) => pr.number));
  const carried = list(old?.prs).filter((pr) => isObject(pr) && !seen.has(pr.number));
  const all = [...prs, ...carried];
  const out = { ...epic, prs: all };
  if ((kept || carried.length > 0) && epic.total !== 0) out.merged = all.filter((pr) => isObject(pr) && pr.state === "merged").length;
  const known = old?.prs_read_branches;
  if (!known || branches.some((name) => !known.includes(name))) out.prs_unread = true;
  else out.prs_read_branches = known;
  return out;
}

function acceptRepo(repo, before, problems, github) {
  const out = { ...repo };
  for (const k of ["name", "top", "github_url"]) if (out[k] == null && before) out[k] = before[k];
  const mine = problems.filter((p) => owns(out, p));

  const why = mine.filter((p) => p.part === "roadmap");
  const roadmapsBefore = byKey(before?.roadmaps, "key");
  // GitHub 칸과 로드맵의 이슈 — 묻지 않았거나 조회가 실패했으면 앞 값.
  const lost = before && (!github || (out.github_state === "failed" && before.github));
  if (lost) out.github = before.github;
  if (before && !github) out.github_state = before.github_state;
  let roadmaps = list(out.roadmaps).map((r) => {
    const old = roadmapsBefore.get(r.key);
    const epicsBefore = byKey([...list(old?.epics_lost), ...list(old?.epics)], "id");
    const epics = list(r.epics).map((epic) => (isObject(epic) ? carryPrs(epic, epicsBefore.get(epic.id)) : epic));
    const next = { ...r, epics, issues: lost && old ? old.issues : r.issues };
    // 로드맵이 깨지면 에픽이 실리지 않기도 한다 — 보이지 않게 따로 간직했다가 고쳐진 뒤 잇는다(결정 B51). 그 로드맵의
    // 사유 없이 사라진 에픽은 지운 것이다.
    const here = new Set(epics.filter(isObject).map((epic) => epic.id));
    const gone = [...epicsBefore.values()].filter((epic) => !here.has(epic.id));
    if (gone.length > 0 && why.some((p) => p.ref === r.path)) next.epics_lost = gone;
    return next;
  });
  // 이번에 받지 못한 로드맵은 그 사유가 있으면 앞 로드맵을 머지 수까지 그대로 둔다 — 레포 설정이 깨져 하나도 받지 못했을 때도(결정 B52).
  if (before) {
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
  // GitHub 을 물은 수집의 사유로 통째로 바꾼다. 그 수집이 어느 에픽의 PR 을 읽지 못했어도 GitHub 사유가 없으면 앞의 「이상」 은 사라진다(결정 B53).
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

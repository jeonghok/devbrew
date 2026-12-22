// 화면에 보이는 글 전부 — 계획 「화면 글 목록」. 값이 끼는 글은 함수다.
// herdr 를 부르지 않는다(node 가 그대로 읽는다).

export const W = {
  // 틀
  title: "Lookout",
  screens: { home: "홈", inbox: "입력 대기", board: "전체 보드", sessions: "세션" },
  withCount: (label, n) => `${label} ${n}`,
  line: (...parts) => parts.filter((p) => p !== null && p !== undefined && p !== "").join(" · "),
  openPrs: (n) => `열린 PR ${n}`,
  openPrsAtLeast: (n) => `열린 PR ${n} 이상`,
  openPrsUnknown: "열린 PR 모름",
  updatedAgo: (n) => `${n}초 전 갱신`,
  updating: "갱신 중",
  refresh: "새로 고침",
  screenOld: "Lookout 화면이 옛 버전입니다 — /spec-distill:lookout-open 을 다시 실행하세요",
  thisComputer: "이 컴퓨터",
  roadmapEpic: (id, title) => `${id} ${title}`,
  conductorGone: "지휘하던 세션이 지금은 없습니다",

  // 시간
  justNow: "방금",
  seconds: (n) => `${n}초`,
  minutes: (n) => `${n}분`,
  hours: (n) => `${n}시간`,
  days: (n) => `${n}일`,
  ago: (time) => `${time} 전`,
  sinceUnknown: "언제부터인지 모름",

  // 여러 화면에 함께 나오는 글
  status: { working: "작업 중", blocked: "입력 대기", done: "턴 종료", idle: "쉬는 중" },
  statusUnknown: "상태 모름",
  role: { conductor: "지휘자", worker: "담당자", session: "세션" },
  guessed: "브랜치로 짐작",
  cannotTell: "확인할 수 없음",
  tokens: (k) => `${k}k 토큰`,
  collectorMissing: "이 머신에서 spec-distill 을 찾지 못했습니다",
  machineFailed: (machine, why) => `${machine} 의 현황을 가져오지 못했습니다 — ${why}`,
  // machineFailed 의 <이유> — 계획에 없어 Task 12 가 지었다. unreadable 은 JSON 이 아닌 출력 · 레포 목록이나
  // 꼴 번호가 없는 출력을 사용자 쪽에서 본 한 글로 합쳤다(마지막 리뷰 「화면 글」)
  exitCode: (code) => `종료 코드 ${code}`,
  unreadable: "받은 내용을 읽을 수 없습니다",
  bootMissing: "Lookout 의 boot.py 가 없습니다 — /spec-distill:lookout-open 을 다시 실행하세요",
  showingPrevious: "이전 내용을 보여 줍니다",
  pluginOld: "이 머신의 spec-distill 이 옛 버전입니다",
  partlyUnread: (why) => `일부를 읽지 못했습니다 — ${why}`,
  loading: "불러오는 중",
  noRepos: "git 레포에서 열린 터미널이 없습니다",

  // 홈
  waitingSection: "기다리는 세션",
  andMore: (n) => `외 ${n}개`,
  noWaiting: "기다리는 세션이 없습니다",
  epicProgress: "에픽 진행",
  columns: { wait: "대기", design: "설계", plan: "계획", build: "구현", done: "완료" },
  stageUnknown: "알 수 없음",   // 칸 밖 단계의 범례 — 전체 보드의 「알 수 없음 — …」 과 같은 말
  workingSection: "작업 중인 세션",
  noWorking: "작업 중인 세션이 없습니다",
  github: "GitHub",
  groups: { fix: "고칠 것", review: "리뷰할 것", ready: "머지 준비", waiting: "기다리는 중", draft: "초안" },
  openIssues: "열린 이슈",
  withCountAtLeast: (label, n) => `${label} ${n} 이상`,   // 열린 PR 을 다 읽지 못한 레포의 묶음 수
  noOpenPrs: "열린 PR 이 없습니다",
  githubFailed: (why) => `GitHub 을 읽지 못했습니다 — ${why}`,
  githubPartly: (why) => `GitHub 에서 일부를 읽지 못했습니다 — ${why}`,
  githubChecking: "GitHub 확인 중",

  // PR 표지
  prNumber: (n) => `#${n}`,
  prState: { open: "열림", draft: "초안", merged: "머지됨", closed: "닫힘" },
  lines: (added, removed) => `+${added} −${removed}`,
  ci: { pass: "통과", running: "진행", fail: "실패" },
  merge: { conflict: "충돌", behind: "뒤처짐", blocked: "차단", ready: "머지 가능" },
  review: { approved: "승인", changes: "변경 요청", required: "리뷰 필요" },
  autoMerge: "auto-merge",
  queue: (n) => `merge queue ${n}번째`,
  threads: (n) => `해결 안 된 스레드 ${n}개`,
  threadsAtLeast: (n) => `해결 안 된 스레드 ${n}개 이상`,
  closes: (n) => `닫는 이슈 #${n}`,

  // 입력 대기
  reasonNone: "입력 대기",
  option: (label, description) => `${label} — ${description}`,
  multiSelect: "여러 개 고를 수 있음",
  answerInPreview: "미리보기에서 답하기",
  preview: "미리보기",
  goToTerminal: "터미널로 이동",

  // 전체 보드
  prs: (m, t) => `PR ${m}/${t} 머지`,
  prsAtLeast: (m, t) => `PR ${m} 이상 / ${t} 머지`,
  prsUnknown: "PR 머지 수 모름",
  prsOver: (m, t) => `PR ${m} 머지 · 브랜치 ${t}`,
  prsOverAtLeast: (m, t) => `PR ${m} 이상 머지 · 브랜치 ${t}`,
  unknownStage: (id, why) => `알 수 없음 — ${id} ${why}`,
  teamNotYet: "team 형식 로드맵은 아직 보드로 볼 수 없습니다",
  noRoadmaps: "로드맵이 없습니다",

  // 세션
  headers: {
    status: "상태", role: "역할", session: "세션", machine: "머신", place: "맡은 곳",
    model: "모델", context: "컨텍스트", where: "위치", preview: "미리보기",
  },
  where: (space, tab) => `${space} › ${tab}`,
  groupHead: (repo, roadmap) => `${repo} › ${roadmap}`,
  noRoadmapGroup: "로드맵에 속하지 않은 세션",
  noRepoGroup: "레포를 알 수 없는 세션",
  modelEffort: (model, effort) => `${model} · effort ${effort}`,
  place: (roadmap, epic) => `${roadmap} › ${epic}`,   // 맡은 곳의 「로드맵 › 에픽」 — 계획 Task 16 의 칸 설명에서 Task 16 이 지었다
  noSessions: "열린 세션이 없습니다",
};

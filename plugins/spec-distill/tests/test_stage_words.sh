#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/* plugins/spec-distill/references/* plugins/spec-distill/templates/* plugins/spec-distill/agents/* plugins/spec-distill/README.md plugins/spec-distill/switches.md plugins/spec-distill/dependencies.md plugins/spec-distill/.claude-plugin/plugin.json shared/docreview/agents/* shared/docreview/references/* shared/docreview/scripts/docreview_state.py plugins/spec-distill/scripts/* plugins/quality-gates/*
# 글 속 낱말(AC40 의 계획 1 몫) — skill 글 · 펜스 · 템플릿 · README · reference · agent 정의 · 리뷰 기준에
# 단계를 가리키는 옛 낱말(「인터뷰」 · interview brief · docs(interview) · 옛 펜스 표지 · 홀로 쓰인 영어 interview)과
# 지운 의도 점검의 낱말(「의도 점검」 · intent-critic · qg_answered · 기록 브랜치 · 설정 넷 · qg 의 두 인자 …)이 없고,
# 새 글자가 자리마다 실제로 있다(양의 짝). 면제 목록의 줄은 건너뛴다.
# 정적 락이다 — 모델이 이 글을 실제로 따르는지는 재지 못한다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_stage_words.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then   # 읽는 파일: 아래 corpus() 와 같은 묶음
  git -C "$ROOT" ls-files -- 'plugins/spec-distill/skills/*' 'plugins/spec-distill/references/*' \
    'plugins/spec-distill/templates/*' 'plugins/spec-distill/agents/*' 'plugins/spec-distill/README.md' \
    'plugins/spec-distill/switches.md' 'plugins/spec-distill/dependencies.md' 'plugins/spec-distill/.claude-plugin/plugin.json' \
    'shared/docreview/agents/*' 'shared/docreview/references/*' 'shared/docreview/scripts/docreview_state.py' \
    'plugins/spec-distill/scripts/*'
  git -C "$ROOT" ls-files -- plugins/quality-gates ':!plugins/quality-gates/tests' ':!plugins/quality-gates/CHANGELOG.md'
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"

corpus() { git -C "$ROOT" ls-files -- 'plugins/spec-distill/skills/*' 'plugins/spec-distill/references/*' \
  'plugins/spec-distill/templates/*' 'plugins/spec-distill/agents/*' 'plugins/spec-distill/README.md' \
  'plugins/spec-distill/switches.md' 'plugins/spec-distill/dependencies.md' 'plugins/spec-distill/.claude-plugin/plugin.json' \
  'shared/docreview/agents/*' 'shared/docreview/references/*' 'shared/docreview/scripts/docreview_state.py' \
  'plugins/spec-distill/scripts/*'
  git -C "$ROOT" ls-files -- plugins/quality-gates ':!plugins/quality-gates/tests' ':!plugins/quality-gates/CHANGELOG.md'; }

CORPUS="$(corpus)"
n_files="$(printf '%s\n' "$CORPUS" | grep -c .)"
[ "$n_files" -ge 40 ] && ok "코퍼스(양성 짝): 추적 파일 ${n_files}개" || no "코퍼스가 ${n_files}개 — 부재 단언이 공허하다"

# 부재 — 본문에서 금지 토큰을 찾는다
# (heredoc 을 $( ) 안에 두지 않는다 — 본문 글자에 따라 파싱이 깨진다. 결과는 임시 파일로 받는다)
SCAN_OUT="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"; LIST="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"
trap 'rm -f "$SCAN_OUT" "$LIST"' EXIT
printf '%s\n' "$CORPUS" > "$LIST"
python3 - "$ROOT" "$LIST" > "$SCAN_OUT" <<'PY'
import io
import re
import sys
import tokenize
from pathlib import Path

root = Path(sys.argv[1])
STAGE = re.compile(
    r"(?<!옛 )인터뷰|interview brief|docs\(interview\)"
    r"|interview-(?:commit|pr|merge)(?![A-Za-z0-9_])"
    r"|interview-(?:pr|merge)-(?:files|head|recheck|requested)",
    re.I,
)
# 홀로 쓰인 영어 낱말 — 앞뒤에 식별자 글자가 붙은 꼴(--interview · interview_state.py · interview-seed …)은 걸리지 않는다.
# 뒤의 `.` 은 확장자처럼 영숫자가 이어질 때만 식별자로 본다 — 문장 끝 마침표(「… interviews.」)는 걸린다.
BARE = re.compile(r"(?<![-_/.$A-Za-z0-9])interview(?:s|er|ers|ing)?(?![-_/A-Za-z0-9]|\.[A-Za-z0-9])", re.I)
# 옛 층 글자 — 스크립트 밖 글에서는 그 글자 바로 앞 열 글자 안에 「옛 」 이 있을 때만 받는다(옛 기록을 가리키는 말).
# 줄 어딘가에 「옛 」 이 있다고 그 줄의 층 글자를 모두 받지는 않는다. 옛 기록을 가리키지만 이 꼴에 안 드는 줄은 면제 목록에 이유와 함께 둔다.
LAYER = re.compile(
    r"interview_dir|source_interview|docs/superpowers/interview/"
    r"|interview-(?:seed-audit|seed|state|brief|audit)(?![-A-Za-z0-9_])"
    r"|-interview\.(?:state\.|audit\.)?md"
)
# 지운 의도 점검의 낱말 — 두 플러그인 설치본 어디에도 없다(은퇴한 끄기 변수 행은 면제 목록).
GONE = re.compile(
    r"의도다|잘못 골랐다|의도 점검|intent-return|qg_answered|qg-answered|기록 브랜치|spec-resend|roadmap-end"
    r"|intent-critic|intent_critic|intent-slot|other-teams|other_teams|qg-intent-answers"
    r"|DEVBREW_QUALITY_GATES_(?:INTENT_ANSWERS_DIR|INTENT_CRITIC_MAX_BYTES|OTHER_TEAMS_MAX_BYTES|INTENT_DOC_MARKERS)"
)
# 지운 qg 인자 둘 — quality-gates 자기 파일과 리더 qg-review.md 에서만 본다. 다른 도구의 같은 이름 인자는 무관하다
# (심볼릭 링크로 실린 shared 파일 — docreview_state.py 의 `ask --answered` — 은 그 도구의 인자라 건너뛴다).
GONE_ARGS = re.compile(r"--origin(?![-\w])|--answered(?![-\w])")
GONE_ARGS_FILES = ("plugins/spec-distill/skills/epic-conductor/references/qg-review.md",)
IDENT_STRING = re.compile(r"[rbuRBU]{0,2}[\"'][A-Za-z_][A-Za-z0-9_]*[\"']")   # "interview" 같은 사전 키 — 식별자로 본다


def pieces(rel, text):
    """(줄 번호, 글) — .py 는 문자열 · 주석 토큰만(식별자 같은 문자열 하나는 뺀다), 그 밖은 모든 줄."""
    if rel.endswith(".py"):
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            name = tokenize.tok_name.get(tok.type, "")
            if name not in ("STRING", "COMMENT", "FSTRING_MIDDLE"):
                continue
            if name == "STRING" and IDENT_STRING.fullmatch(tok.string):
                continue
            for i, line in enumerate(tok.string.splitlines()):
                yield tok.start[0] + i, line
        return
    for no, line in enumerate(text.splitlines(), 1):
        yield no, line


OLD_WINDOW = 10


def layer_ok(line, m):
    return "옛 " in line[max(0, m.start() - OLD_WINDOW):m.start()]


def layer_hit(rel, line):
    return not rel.endswith(".py") and any(not layer_ok(line, m) for m in LAYER.finditer(line))


def gone_hit(rel, line):
    if GONE.search(line):
        return True
    own_qg = rel.startswith("plugins/quality-gates/") and not (root / rel).is_symlink()
    return (own_qg or rel in GONE_ARGS_FILES) and bool(GONE_ARGS.search(line))

# 면제 목록 — (파일, 줄에 든 글자, 이유).
EXEMPT = [
    ("plugins/quality-gates/switches.md", "| `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` | 의도 점검 | 은퇴 |",
     "은퇴한 끄기 변수 행 — 이름을 남겨 공시한다"),
    ("plugins/quality-gates/README.md", "| `DEVBREW_QUALITY_GATES_DISABLE_INTENT_CRITIC` | 의도 점검 | 은퇴 |",
     "은퇴한 끄기 변수 행(README 「끄는 길」 표) — switches.md 와 같은 바이트다"),
    ("plugins/spec-distill/references/research-claims.md", "`docs/archive/interview/2026-07-12-project-init-audit-interview.md`",
     "옛 기록의 실제 파일 경로 — 「옛 기록」 이 경로 앞에 있지만 경로가 길어 층 글자까지 열 글자를 넘는다"),
    ("plugins/spec-distill/references/roadmap-ontology.md", "`source_interview` → 옛 문서의 에픽 묶음",
     "옛 머리 키가 가리키는 곳을 적은 표 칸 — 「옛 」 이 그 글자 뒤에 온다"),
    ("plugins/spec-distill/skills/context-build/SKILL.md", "(옛 기록은 `interview-seed` · `interview-state`)",
     "옛 종류 글자 둘을 한 괄호에 늘어놓았다 — 둘째 글자는 「옛 」 에서 열 글자를 넘는다"),
]
hits = {}
exempted = 0
accepted_old = 0
used = set()


def check(rel, no, line, hit):
    """hit(rel, 글) 이 참인 줄을 면제 목록에 비춰 hits 에 넣는다."""
    global exempted
    if not hit(rel, line):
        return
    ex = [i for i, (f, frag, _r) in enumerate(EXEMPT) if f == rel and frag in line]
    if ex:
        exempted += 1
        used.update(ex)
        rest = line
        for i in ex:
            rest = rest.replace(EXEMPT[i][1], "\0" * len(EXEMPT[i][1]))
        if not hit(rel, rest):
            return
    hits.setdefault(f"{rel}:{no}", line.strip())


def stage_hit(rel, line):
    return bool(STAGE.search(line) or BARE.search(line) or layer_hit(rel, line))


for rel in Path(sys.argv[2]).read_text(encoding="utf-8").split():
    text = (root / rel).read_text(encoding="utf-8")
    for no, line in pieces(rel, text):
        if not rel.endswith(".py") and LAYER.search(line) and not layer_hit(rel, line):
            accepted_old += 1
        check(rel, no, line, stage_hit)
    # 지운 의도 점검의 낱말은 날 줄 전부에서 본다 — py 의 이름(import · 호출)도 건너뛰지 않는다
    for no, line in enumerate(text.splitlines(), 1):
        check(rel, no, line, gone_hit)
stale = [f"{EXEMPT[i][0]} 「{EXEMPT[i][1]}」" for i in range(len(EXEMPT)) if i not in used]
print(f"EXEMPTED {exempted}")
print(f"OLDOK {accepted_old}")
for s in stale:
    print(f"STALE {s}")
for at, line in hits.items():
    print(f"HIT {at}: {line}")
PY
rc_py=$?
OUT="$(cat "$SCAN_OUT")"
[ "$rc_py" -eq 0 ] && ok "부재 스캐너가 돌았다" || no "부재 스캐너 rc=${rc_py}"
printf '%s\n' "$OUT" | grep '^OLDOK ' | sed 's/^OLDOK /「옛 」 규칙으로 받은 줄 수: /'
printf '%s\n' "$OUT" | grep '^EXEMPTED ' | sed 's/^EXEMPTED /면제한 줄 수: /'
n_hit="$(printf '%s\n' "$OUT" | grep -c '^HIT ')"
if [ "$n_hit" -eq 0 ]; then ok "단계를 가리키는 옛 낱말 · 표지가 범위에 없다"
else printf '%s\n' "$OUT" | grep '^HIT ' | sed 's/^HIT /  /'; no "옛 낱말 · 표지 ${n_hit}곳"; fi
n_stale="$(printf '%s\n' "$OUT" | grep -c '^STALE ')"
if [ "$n_stale" -eq 0 ]; then ok "면제 목록의 줄이 모두 아직 쓰인다"
else printf '%s\n' "$OUT" | grep '^STALE ' | sed 's/^STALE /  /'; no "쓰이지 않는 면제 ${n_stale}줄 — 목록에서 지운다"; fi

# 양의 짝 — 새 글자가 실제로 있다(자리마다 하나)
some_in() {   # some_in <파일 목록> <리터럴> — 목록의 어느 파일엔가 있다
  local f
  for f in $1; do
    if grep -qF -- "$2" "$ROOT/$f"; then ok "${f}: 「$2」"; return 0; fi
  done
  no "「$2」 가 [$(printf '%s' "$1" | tr '\n' ' ')] 어디에도 없다"
}
none_line_with() {   # none_line_with <파일 목록> <리터럴 1> <리터럴 2> — 둘을 함께 품은 줄이 없다
  local f hit=""
  for f in $1; do grep -F -- "$2" "$ROOT/$f" | grep -qF -- "$3" && hit="${hit} ${f}"; done
  assert_eq "$hit" "" "「$2」 와 「$3」 를 함께 품은 줄이 없다"
}
FIN_C="plugins/spec-distill/skills/context-build/references/finishing-close.md"
RD="$(git -C "$ROOT" ls-files 'plugins/spec-distill/skills/roadmap-draft/*')"
some_in "$FIN_C" '<!-- context-commit:begin -->'
some_in "$RD" '<!-- roadmap-pr:begin -->'
some_in "$RD" 'roadmap-merge: MERGED'
some_in 'plugins/spec-distill/scripts/context_commit.sh' 'docs(context): '
some_in "$FIN_C" 'context brief'
some_in "plugins/spec-distill/README.md" '컨텍스트 쌓기'
some_in "plugins/spec-distill/README.md" '로드맵 잡기'
some_in "plugins/spec-distill/README.md" '의도 폴더'
some_in "plugins/spec-distill/skills/context-build/SKILL.md" 'context-build stage'
some_in "plugins/spec-distill/scripts/interview_state.py" 'context-state: '
some_in "plugins/spec-distill/scripts/control_plane.py" '컨텍스트 쌓기 조사'
some_in "plugins/spec-distill/skills/context-build/SKILL.md" '<!-- context-state-entry:begin -->'
some_in "plugins/spec-distill/skills/context-build/references/state-file.md" 'context-state: RESUME'
some_in "plugins/spec-distill/README.md" 'intent_dir'
some_in "plugins/spec-distill/references/docreview-profiles/design-doc.md" 'source_intent'
some_in "plugins/quality-gates/skills/quality-pipeline/SKILL.md" "the publish result line (or its skip notice) is the run's last script output."
some_in "plugins/spec-distill/skills/epic-conductor/references/qg-review.md" "--suite-lock '<스위트 잠금 경로>'"
# 「의도 폴더」 는 로드맵 폴더 아래 intent/ 를 가리키지 않는다
none_line_with "$CORPUS" '의도 폴더' 'roadmaps/'
finish

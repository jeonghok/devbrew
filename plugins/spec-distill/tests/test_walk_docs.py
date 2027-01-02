"""걸음표 · 걸음 보기 · 보내는 글 틀 · 지휘 절차의 team 절 문서 검사."""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parent / "scripts"))
import human_lines as H
import walk_table as W
import conductor_toc as TOC

PLUGIN = _HERE.parent
REF = PLUGIN / "references"
REPO = PLUGIN.parents[1]

TAIL_SENTENCES = ("시작 묶음 명령이 0 이 아닌 종료 코드로 끝나면 일하지 않고 그 사유를 돌려보낸다",
                  "설계의 글자 · 수용 기준 · 사용자에게 보이는 동작에 닿는 물음은 스스로 정하지 않고 멈춰 돌려보낸다")
ALLOWED = {"<SD>", "<로드맵>", "<과제>", "<단계>", "<n>", "<역할>", "<작업 방식>", "<브랜치>", "<백업 경로 | 없음>",
           "<에픽 worktree 절대경로>", "<스위트 잠금 경로>", "<이 agent 이름>", "<초>", "<스위트 명령>", "<이 agent 폴더>", "<설계 파일>",
           "<리더 모델>"}   # leader-model-cap — 일의 설명이 아니라 맨 위 리더의 모델 이름
BASE = "3b4e582a"   # 옛 틀의 견줌 기준이 되는 기본 브랜치 커밋
# 모델 등급(설계 §6 · AC12) — 옛 두 틀의 금지 줄 바로 앞에 끼운 superpowers 낱말 읽기 줄(같은 글자: test_model_routing_docs.py)
MODEL_LINE = ("superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센"
              "(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), "
              "most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다. "
              "하위 agent 를 띄울 때마다 python3 \"<SD>\"/scripts/model_tier.py tier 뒤에 "
              "등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 "
              "--leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 "
              "그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다). "
              "기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 "
              "옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 한 줄 알린다. "
              "가벼운 등급은 사람이 명시한 일에만 쓴다. "
              "등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 "
              "모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. "
              "모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 "
              "올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.")
# 리더 모델(설계 2026-12-23-leader-model-cap AC6) — 옛 두 틀의 첫 줄 뒤에 끼운 줄과, 구현 틀의 보고 목록에 더한 구절
LEADER_LINE = "리더 모델: <리더 모델> — 네가 다시 보내는 글에도 이 줄을 그대로 싣는다."
SCOPE_LINE = "<사용자가 따로 정한 말이 있을 때만> 사용자가 정한 말(계획보다 앞선다): 「<글자 그대로>」"
FIX_LINE = ("버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. "
            "근본 해결이 승인된 요청의 범위를 넘으면 고치지 않고 멈춰, 원인과 근본 해결안을 요약에 적어 돌려보낸다. "
            "계획에 있어도 사용자가 뒤에 뺀 수정은 하지 않는다. "
            "요청 안에서 계획만 바꾸면 되는 일은 계획을 바꾸는 지금의 절차로 간다. "
            "qg 지적을 돌려받아 고치는 중이면 멈추지 않고, 범위를 넘는 지적은 「손대지 않음」 과 사유로 적고 나머지를 계속한다. "
            "구현을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다.")
REPORT_WAS = "본 테스트 실패 이름을 싣는다."
REPORT_NOW = "본 테스트 실패 이름 · 등급 모듈이 낸 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)(나왔으면 글자 그대로)을 싣는다."


def fence_under(text, heading):
    body = text.split("\n" + heading + "\n", 1)[1]
    return body.split("```text\n", 1)[1].split("\n```", 1)[0]


class DispatchTemplate(unittest.TestCase):   # R2 AC16 · AC21
    TEXT = (REF / "conductor-dispatch.md").read_text(encoding="utf-8")

    def test_team_template_is_one_command_and_the_fixed_tail(self):
        block = fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자")
        first = block.splitlines()[0]
        self.assertTrue(first.startswith('python3 "<SD>"/scripts/start_bundle.py --roadmap <로드맵> --job <과제> --stage <단계>'), first)
        for flag in ("--plan <n>", "--role <역할>"):
            self.assertIn(flag, first)
        for s in TAIL_SENTENCES:
            self.assertIn(s, block)
        for word in ("git switch --ignore-other-worktrees <브랜치>", "「브랜치 그대로 두기」(3번)", "기준 브랜치 <브랜치>",
                     "작업 방식: <작업 방식>", "실행 방식은", "check_bundle_coverage.py --plan", "가벼운 다시 확인",
                     "AC<번호>: 구현됨 | 미룸 | 빠짐", "suite_lock.py run --lock <스위트 잠금 경로>", "git stash",
                     "TMPDIR=<이 agent 폴더>", "Spec: <설계 파일>"):
            self.assertIn(word, block, word)
        start = self.TEXT.index("### team 형식 — 계획 · 구현 담당자")
        rest = self.TEXT[start + 1:]
        ends = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i >= 0]
        section = rest[:min(ends)] if ends else rest
        self.assertNotIn("## 마지막 보고", block)
        self.assertNotIn("`## 마지막 보고` 절을 펜스 뒤에 그대로 붙인다", section)
        self.assertIn("펜스 뒤에 `## 마지막 보고` 절을 붙이지 않는다 — 보고는 과제 폴더 `results/` 의 결과 파일 줄이다(세션 길 · 하위 agent 길 모두).", section)

    def test_team_template_lines_keep_their_places(self):   # a12.9a
        heads = ('python3 "<SD>"/scripts/start_bundle.py ', "위 명령을 첫 걸음으로", "작업 방식: ", "자리: ", "리더 모델: ", "미리 받은 답: ", "설계의 글자 · 수용 기준",
                 "계획 걸음이면: ", "구현 걸음이면: ", "등급 모듈이 낸 ", "과제 경계마다 ", "네 맥락은 ", "superpowers 의 ", "금지: ")
        lines = fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자").splitlines()
        self.assertEqual([next((h for h in heads if l.startswith(h)), l) for l in lines], list(heads))

    def test_team_seats_review_criteria_reapproval_and_resume(self):   # AC32
        section = self.TEXT.split("\n### team 형식 — 계획 · 구현 담당자\n", 1)[1].split("\n## ", 1)[0]
        build = next(l for l in fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자").splitlines() if l.startswith("구현 걸음이면: "))
        self.assertIn("REVIEW.md", build)
        self.assertIn("### 이어 부르기", section)
        leader = self.TEXT.split("\n### 리더 쪽\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
        self.assertIn("다시 승인받는다", leader)

    def test_no_slot_for_describing_the_job(self):
        block = fence_under(self.TEXT, "### team 형식 — 계획 · 구현 담당자")
        self.assertEqual(set(re.findall(r"<[^<>\n]+>", block)) - ALLOWED - {"<번호>"}, set())
        old = fence_under(self.TEXT, "### 계획 agent")                       # 양성 대조 — 찾는 식이 칸을 잡는다
        self.assertIn("<이유>", set(re.findall(r"<[^<>\n]+>", old)) - ALLOWED)

    def test_old_templates_do_not_change(self):   # AC21
        for heading in ("### 계획 agent", "### 구현 agent"):
            block = fence_under(self.TEXT, heading)
            self.assertNotIn("start_bundle", block, heading)
            self.assertTrue(block.startswith("너는 <에픽> 의 "), heading)
        got = subprocess.run(["git", "show", "%s:plugins/spec-distill/references/conductor-dispatch.md" % BASE],
                             cwd=str(REPO), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if got.returncode != 0:
            self.skipTest("기준 커밋 %s 을 읽지 못했다(얕은 클론) — 옛 세 틀의 바이트 견줌을 건너뛴다" % BASE)
        old = got.stdout.decode("utf-8")
        for heading in ("### 계획 agent", "### 구현 agent", "### 이어 부르기"):
            then = fence_under(old, heading)
            if heading == "### 이어 부르기":
                want = then
            else:   # 기준 틀에 금지 줄의 그 한 구절과 그 앞 모델 등급 줄만 끼우고 요약의 말투 낱말 하나를 뗀 것과 바이트로 같다 — 양성 대조: 옛 블록에 그 구절이 정확히 한 번 있다
                self.assertEqual(then.count("HEAD 뒤로 옮기기."), 1, heading)
                want = then.replace("HEAD 뒤로 옮기기.", "HEAD 뒤로 옮기기 · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기.", 1)
                self.assertEqual(want.count("\n금지: "), 1, heading)   # 그리고 금지 줄 바로 앞에 모델 등급 줄 하나
                want = want.replace("\n금지: ", "\n" + MODEL_LINE + "\n금지: ", 1)
                self.assertEqual(want.count("쉬운 요약"), 1, heading)   # 돌려줄 요약에 붙던 말투 낱말 하나만 뗀다
                want = want.replace("쉬운 요약", "요약", 1)
                want = want.replace("\n", "\n" + LEADER_LINE + "\n", 1)   # 첫 줄 바로 뒤에 리더 모델 줄 하나
                self.assertEqual(want.count(REPORT_WAS), 1 if heading == "### 구현 agent" else 0, heading)
                want = want.replace(REPORT_WAS, REPORT_NOW)
                if heading == "### 구현 agent":   # 사용자가 정한 말 칸과 근본 해결 줄을 과제 경계 줄 바로 앞에 끼운다
                    self.assertEqual(want.count("\n과제 경계마다 "), 1, heading)
                    want = want.replace("\n과제 경계마다 ", "\n" + SCOPE_LINE + "\n" + FIX_LINE + "\n과제 경계마다 ", 1)
            # 기준 커밋의 글은 「리더」 로 바꾸기 전의 낱말로 쓰였다 — 기준 글에만 같은 치환을 얹는다(지금 글에 옛 낱말이 돌아오면 붉다)
            want = re.sub(r"지휘(?:자|(?= 세션))", "리더", want)
            now = fence_under(self.TEXT, heading)
            if heading == "### 계획 agent":   # 대조 줄 바로 뒤에 계획에 적는 경로의 규칙 줄 하나 — 자리와 수만 본다
                lines = now.split("\n")
                at = [i for i, l in enumerate(lines) if l.startswith("계획 문서는 커밋되므로 ")]
                self.assertEqual(len(at), 1, heading)
                self.assertTrue(lines[at[0] - 1].startswith('python3 "<SD>"/scripts/check_bundle_coverage.py --plan '), heading)
                del lines[at[0]]
                now = "\n".join(lines)
            self.assertEqual(now, want, heading)

    def own_fence(self, heading):   # 그 절의 펜스 — 펜스가 없어진 절이 다음 절의 것을 대신 읽지 않는다
        section = self.TEXT.split("\n" + heading + "\n", 1)[1].split("\n### ", 1)[0]
        return fence_under("\n" + heading + "\n" + section, heading)

    def test_plan_and_build_templates_keep_the_bans(self):   # 보안 — 하위 agent 가 남의 파일과 git 을 건드리지 않는다
        bans = {"공유 임시 폴더 glob 삭제", "git stash", "다른 worktree 의 git", "HEAD 뒤로 옮기기", "기계 상태의 확인한 끝 절과 상태 브랜치 쓰기"}
        for heading in ("### 계획 agent", "### 구현 agent"):
            block = self.own_fence(heading)
            lines = [l for l in block.split("\n") if l.startswith("금지: ")]
            self.assertEqual(len(lines), 1, heading)
            banned, *rest = lines[0][len("금지: "):].split(". ")
            self.assertEqual(bans - set(banned.split(" · ")), set(), heading)
            self.assertIn("커밋은 pathspec", rest, heading)
            self.assertIn("네 worktree 밖의 git 은 조작하지 않는다.", block, heading)
            self.assertIn("그 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.", block, heading)
        self.assertIn("위 금지와 마지막 보고는 그대로다.", self.own_fence("### 이어 부르기"))
        # 계획은 커밋된다 — 사용자 이름이 든 경로가 레포에 남지 않게 한다
        self.assertIn("계획에 홈 폴더부터 적은 전체 경로를 적지 않는다.", self.own_fence("### 계획 agent"))

    def test_plan_and_build_templates_stop_where_a_person_decides(self):   # 승인 — 사람 몫의 물음과 PR 을 하위 agent 가 정하지 않는다
        self.assertRegex(self.own_fence("### 계획 agent"), r"끝에 묻는 질문\(계획 검토 · 실행 방식\)에서 멈추고 [^.\n]*돌려보낸다\.")
        build = self.own_fence("### 구현 agent")
        self.assertRegex(build, r"사람에게 묻는 자리를 만나면 멈추고 [^.\n]*돌려보낸다\.")
        self.assertIn("PR 은 열지 않는다 — PR 은 리더가 연다", build)
        self.assertIn("머지 메뉴는 「브랜치 그대로 두기」(3번)", build)
        self.assertIn("계획만 고치고 커밋한 뒤 다시 멈춘다", self.own_fence("### 이어 부르기"))


POINTER = "team 형식 로드맵이면 `<SD>/references/conducting-team.md` 를 따른다"


def team_section(text):
    text = "\n" + text   # team 지시서는 그 절 머리로 시작한다
    return text.split("\n## team 형식 로드맵\n", 1)[1].split("\n## ", 1)[0] if "\n## team 형식 로드맵\n" in text else ""


_TOC = TOC.load(PLUGIN)
_NAMED = [PLUGIN / TOC.TOC_REL] + [TOC.resolve(PLUGIN, sd) for sd in TOC.named_files(_TOC)]
_TEAM_FILE = next(TOC.resolve(PLUGIN, e.guide) for e in _TOC.extras if e.guide.endswith("/conducting-team.md"))


def step(text, n):
    body = text.split("\n### %d. " % n, 1)[1]
    return body.split("\n### ", 1)[0].split("\n## ", 1)[0]


class ConductingTeam(unittest.TestCase):   # R2 AC17 · AC16 · AC23
    TEXT = "".join(p.read_text(encoding="utf-8") for p in _NAMED)   # 차례 + 이름 붙은 지시서(차례의 차례대로)
    TEAM = team_section(_TEAM_FILE.read_text(encoding="utf-8"))

    def test_five_seats_and_the_walk_first(self):
        # Ruling: 「문서를 쓰기 전에 보이고」 — 리더가 혼자 정한 것은 답을 받기 전에 먼저 보인다
        for seat in ("방향 확인", "설계 대화와 승인", "계획 확인", "구현 중 물음", "PR 전 확인"):
            self.assertIn("| %s |" % seat, self.TEAM, seat)
        for word in ("scripts/walk_table.py next --roadmap <로드맵> --job <과제>", "걸음표를 따른다", "다음 걸음의 칸으로",
                     "conductor-dispatch.md` 의 `### team 형식 — 계획 · 구현 담당자",
                     "ledger ask-head --human <종류> --roadmap <로드맵> --job <과제>", "ledger record --human <종류> --roadmap <로드맵> --job <과제>",
                     "ledger human-check --roadmap <로드맵> --job <과제>", "그대로 보인다", "계획이 나올 때마다", "문서를 쓰기 전에 보이고 하나씩 답을 받는다",
                     "실행 방식은 그 칸으로 답한다"):
            self.assertIn(word, self.TEAM, word)
        self.assertIn("`본 실패:`", self.TEAM)
        self.assertNotIn("--approval", self.TEAM)
        self.assertNotIn("--choice", self.TEAM)

    def test_team_send_does_not_attach_last_report(self):
        self.assertNotIn("`## 마지막 보고` 절을 그대로 붙인다", self.TEAM)
        for word in ("`## 마지막 보고` 절을 붙이지 않는다", "멈춤 파일", "`## 세션 담당자`"):
            self.assertIn(word, self.TEAM, word)

    def test_stage_and_plan_come_from_the_send_line(self):   # a8 — 걸음 보기의 마지막 줄을 쓴다
        self.assertIn("`보낼 인자:`", self.TEAM)
        self.assertNotIn("계획 → plan", self.TEAM)   # 이름에서 짐작하라는 옛 글이 없다(있을 때 잡힌다 — 아래)
        self.assertIn("계획 → plan", self.TEAM + "계획 → plan")

    def test_section_sits_before_the_manual_steps(self):   # test_conducting_loop.sh:11 과 같은 사실을 여기서도
        heads = [l for l in self.TEXT.splitlines() if l.startswith("## ")]
        self.assertEqual(heads[-2:], ["## team 형식 로드맵", "## 손으로 따르는 절차"])

    def test_one_pointer_per_step_before_the_skill_cell(self):   # AC21 · K17 — 걸음마다 「- 부를 skill:」 바로 앞
        self.assertIn("ledger record --spec <설계문서> --approval --date <YYYY-MM-DD> --choice", self.TEXT)   # 옛 형식 줄은 그대로
        for n in (2, 3, 4, 5, 6, 7):
            lines = step(self.TEXT, n).splitlines()
            at = [i for i, l in enumerate(lines) if POINTER in l]
            self.assertEqual(len(at), 1, n)
            self.assertTrue(lines[at[0] + 1].startswith("- 부를 skill:"), n)
        for n in (1,):
            self.assertNotIn(POINTER, step(self.TEXT, n), n)

    def test_gate_docs_carry_the_head_record_human_and_the_off_path(self):
        for path in (REF / "proceed-gate.md", PLUGIN / "skills/spec-review/SKILL.md", PLUGIN / "skills/epic-conductor/SKILL.md"):
            self.assertIn("ask-head", path.read_text(encoding="utf-8"), path.name)
        for path in (REF / "proceed-gate.md", PLUGIN / "skills/spec-review/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn('record --human "spec 승인"', text, path.name)
            self.assertIn("human_gate: 끔", text, path.name)
            self.assertIn("§10 의 「꺼진 대조」", text, path.name)

    def test_team_guide_carries_the_three_handed_over_items(self):   # R3 설계 §1.7 — 넘겨받은 셋
        team = _TEAM_FILE.read_text(encoding="utf-8")
        for word in ("구현 담당자가 돌아오면 결과 대조를 돌려 받음 줄을 낸다",   # 첫째는 「결과 대조 · 받음 줄」 불릿에만 있는 글
                     "검수 묶음", "`<SD>/references/conducting-step-5.md` 의 「남의 고침 확인」",
                     "confirm --confirmed",
                     "작업 방식과 도구는 걸음 보기(`walk_table.py next`)가 낸 칸을 쓴다 — 걸음 지시서의 부를 skill 칸은 옛 형식의 값이다"):
            self.assertIn(word, team, word)
        self.assertIn("남의 고침 확인", step(self.TEXT, 5))   # 가리키는 자리가 실재한다

    def test_team_guide_says_the_five_fixes(self):   # AC33
        for word in ("§10 의 「꺼진 대조」", "`다시 시도 plan <n> 시도 <k>`", "`다시 시도 구현 시도 <k>`", "`walk_table.py check`",
                     "`record --human` 으로만", "이미 머지됨"):
            self.assertIn(word, self.TEAM, word)
        blocked = next(l for l in self.TEAM.splitlines() if l.startswith("- **관문이 정당한 길을 막으면.** "))
        self.assertIn("§10 의 「꺼진 대조」", blocked)   # 같은 말이 「사람 줄이 될 질문.」 에도 있어 그 글머리 안에서 본다(a12.10a)
        self.assertIn("\n- 꺼진 대조 — ", (REF / "team-files.md").read_text(encoding="utf-8").split("\n## §10 ", 1)[1].split("\n## ", 1)[0])   # 가리키는 자리가 실재한다

    def test_named_bullets_of_the_team_guide_exist(self):   # 다른 지시서가 「…」 로 가리키는 글머리가 실재한다
        heads = set(re.findall(r"^ *- \*\*(.+?)\.\*\*", _TEAM_FILE.read_text(encoding="utf-8"), re.M))
        docs = sorted(REF.rglob("*.md")) + sorted((PLUGIN / "skills").rglob("*.md"))
        named = {(p.name, n) for p in docs for n in re.findall(r"conducting-team\.md` 의 「([^」]+)」", p.read_text(encoding="utf-8"))}
        self.assertLessEqual({"conductor-state-branch.md", "team-files.md"}, {p for p, _n in named})   # 가리키는 글을 실제로 찾았다
        self.assertEqual(sorted((p, n) for p, n in named if n not in heads), [])

    def test_conducting_team_is_named_only_under_the_team_condition(self):   # AC5 — 옛 형식 로드맵에서는 읽으라고 하지 않는다
        self.assertEqual(unconditioned(self.TEXT), [])
        mutated = self.TEXT + "\n- 이 줄은 `<SD>/references/conducting-team.md` 를 읽는다\n"   # 양성 대조 — 조건 글 없는 줄을 잡는다
        self.assertEqual(len(unconditioned(mutated)), 1)


def unconditioned(text):
    return [l for l in text.splitlines() if "conducting-team.md" in l and "team 형식" not in l and "layout: team" not in l]


class ReviewProfile(unittest.TestCase):   # R2 AC18 · K19
    def test_scope_axis_flags_unmarked_decisions(self):
        text = (REF / "docreview-profiles/design-doc.md").read_text(encoding="utf-8")
        scope = next(l for l in text.splitlines() if l.startswith("- `scope` — "))
        for word in ("「작성자 제안」", "근거가 없", "표시도 없는 결정", "`scope` 로 낸다", "`decide`"):
            self.assertIn(word, scope, word)


class Docs(unittest.TestCase):   # R2 AC22
    def test_team_files_documents_the_walk_table(self):
        whole = (REF / "team-files.md").read_text(encoding="utf-8")
        text = whole.split("\n### 걸음표\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]   # a12.13a — 그 절만
        for word in ("references/walk-table.md", "walk_table", "walk_table.py next --roadmap <로드맵> --job <과제>",
                     "walk_table.py check", "관문은 이 표로 바뀌지 않는다", "기본 표로 넘어가지 않는다", "계획 n/m",
                     "(끝남)", "다음 걸음의 칸으로") + W.COLUMNS:
            self.assertIn(word, text, word)
        for word in (H.LATER_ANSWER, H.NOT_TOUCHED):   # 사람 줄의 알림 — §2 에 산다
            self.assertIn(word, whole.split("\n## §2 ", 1)[1].split("\n## ", 1)[0], word)


if __name__ == "__main__":
    unittest.main()

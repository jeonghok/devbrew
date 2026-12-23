# -*- coding: utf-8 -*-
# guards: plugins/spec-distill/references/single-roadmap.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md
"""하나짜리 일을 리더로 넘기는 절차 글 — 이름 댄 명령과 펜스가 있는가, 행동을 정하는 문장이 남아 있는가."""
import contextlib
import io
import re
import shlex
import sys
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
import single_roadmap  # noqa: E402
import workspace  # noqa: E402


def text(rel):
    return (PLUGIN / rel).read_text(encoding="utf-8")


DOC = text("references/single-roadmap.md")
STEP3 = text("references/conducting-step-3.md")
PR_MERGE = text("skills/roadmap-draft/references/pr-merge.md")
FINISHING = text("skills/context-build/references/finishing.md")
SPEC_REVIEW = text("skills/spec-review/SKILL.md")
DRAFT_SKILL = text("skills/roadmap-draft/SKILL.md")
FENCES = DRAFT_SKILL + PR_MERGE + SPEC_REVIEW
COMMAND = 'python3 "<SD>/scripts/single_roadmap.py" '
NAMES = ("확정하고 이어서 리더 — 로드맵 PR 머지까지", "승인 — 이어서 리더, 로드맵 PR 머지까지")
OLD = ("확정하고 이어서 brainstorming", "승인 — 이어서 계획 작성")


# 아래 도우미는 찾는 것이 없거나 여럿이면 실패한다 — 빈 글이나 엉뚱한 자리가 단언을 통과시키지 않게.

def only(found, what):
    if len(found) != 1:
        raise AssertionError("%s: %d개 찾았다(하나여야 한다)" % (what, len(found)))
    return found[0]


def section(doc, heading):
    """그 `## ` 제목 줄부터 다음 `## ` 제목 앞까지."""
    lines = doc.split("\n")
    start = only([i for i, line in enumerate(lines) if line == heading], heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start + 1:end])


def paragraph_with(doc, words):
    """그 낱말이 든 문단이나 목록 항목. 이 문서들은 한 문단 · 한 항목을 한 줄에 쓴다."""
    return only([line for line in doc.split("\n") if words in line], words)


def sentence_with(doc, words):
    return only([s for s in re.split(r"(?<=다\.)\s|\n", doc) if words in s], words)


def item_with(doc, start):
    """그 글로 시작하는 목록 항목과 그 아래 하위 항목."""
    lines = doc.split("\n")
    top = only([i for i, line in enumerate(lines) if line.lstrip().startswith(start)], start)
    depth = len(lines[top]) - len(lines[top].lstrip())
    end = next((i for i in range(top + 1, len(lines)) if len(lines[i]) - len(lines[i].lstrip()) <= depth), len(lines))
    return "\n".join(lines[top:end])


def commands(doc):
    """글이 보이는 single_roadmap.py 호출의 인자 목록들."""
    return [shlex.split(line)[2:] for line in map(str.strip, doc.split("\n")) if line.startswith(COMMAND)]


def run_help(sub):
    """`single_roadmap.py <sub> --help` 의 종료 코드. 없는 명령이면 2 다."""
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        try:
            single_roadmap.build_parser().parse_args([sub, "--help"])
        except SystemExit as exc:
            return exc.code
    raise AssertionError("--help 가 끝나지 않았다: %s" % sub)


class Reference(unittest.TestCase):
    def test_commands_and_fences_named_here_exist(self):
        # 깨지면: 세 자리가 없는 명령 · 없는 펜스를 따라가다 멈춘다
        for sub in ("usable", "short-brief", "link-spec", "make", "release"):
            self.assertRegex(DOC, r'single_roadmap\.py"( --root \'[^\']+\')? ' + sub)
            self.assertEqual(run_help(sub), 0)
        named = set(re.findall(r"`([a-z-]+)` 펜스", DOC))
        self.assertLessEqual({"roadmap-commit", "roadmap-pr", "roadmap-merge"}, named)
        for marker in named:
            self.assertIn("<!-- %s:begin -->" % marker, FENCES)

    def test_shown_commands_are_accepted(self):
        # 깨지면: 글대로 친 명령이 사용법 오류로 끝난다
        shown = commands(DOC)
        self.assertGreaterEqual(len(shown), 5)
        for args in shown:
            with self.subTest(args=args), contextlib.redirect_stderr(io.StringIO()):
                try:
                    single_roadmap.build_parser().parse_args(args)
                except SystemExit:
                    self.fail("받지 않는 호출이다: %s" % args)

    def test_merge_without_asking_needs_both_conditions(self):
        # 깨지면: 폴더 밖 파일이 섞인 PR 이 묻지 않고 머지된다
        para = paragraph_with(section(DOC, "## 올리기와 머지"), "묻지 않는")
        self.assertIn("roadmap-pr-files: ONLY", para)
        self.assertIn("둘 다", para)

    def test_after_the_merge_the_users_answer_still_decides(self):
        # 깨지면: 「지금 시작하지 말라」 고 답한 사용자의 세션이 머지되자마자 지휘를 시작한다
        self.assertIn("부르지 않", paragraph_with(section(DOC, "## 리더로 넘기기"), "그 파일의 「머지 뒤」"))
        self.assertIn("게이트", paragraph_with(section(DOC, "## 올리기와 머지"), "`머지 뒤 할 일:`"))

    def test_new_session_second_line_is_the_leader(self):
        # 깨지면: 새 세션이 리더를 거치지 않고 옛 길로 간다
        self.assertIn("/spec-distill:epic-conductor", section(DOC, "## 기타 칸"))

    def test_a_stopped_handover_does_not_go_back_to_the_old_path(self):
        # 깨지면: 넘기지 못한 일이 말없이 brainstorming 이나 writing-plans 로 간다
        self.assertIn("이어 가지 않는다", paragraph_with(section(DOC, "## 되지 않을 때"), "brainstorming"))

    def test_step_three_reuses_an_existing_branch(self):
        # 깨지면: 놓은 작업 브랜치로 에픽 worktree 를 만들지 못한다
        item = item_with(STEP3, "- 에픽 worktree:")
        self.assertIn("`-b` 없이", item)
        self.assertIn("single_roadmap.py", item)

    def test_release_at_step_three_is_only_for_single_roadmaps(self):
        # 깨지면: 나눈 일의 리더가 쓰던 에픽 worktree 를 놓아 버린다(나눈 일의 동작이 바뀐다)
        split = sentence_with(item_with(STEP3, "- 에픽 worktree:"), "`분해됨` 줄이 있는")
        self.assertIn("놓지 않", split)

    def test_step_three_keeps_a_worktree_the_leader_made(self):
        # 깨지면: 압축 뒤 걸음 3 을 다시 읽은 리더가 자기 에픽 worktree 의 브랜치를 놓고, 같은 자리에 다시 만들지 못한다
        item = item_with(STEP3, "- 에픽 worktree:")
        shown = only(re.findall(r'workspace\.py (list[^`]*)`', item), "주인 기록을 읽는 명령")
        self.assertEqual(workspace.build_parser().parse_args(shlex.split(shown)).command, "list")
        for seen in ("- `epic=`", "- `알 수 없음`"):        # 리더가 만든 자리 · 읽지 못한 자리
            self.assertIn("놓지 않", item_with(item, seen))
        self.assertNotIn("놓지 않", item_with(item, "- `기록 없음`"))

    def test_roadmap_worktree_falls_back_inside_when_git_is_blocked(self):
        # 깨지면: 격리된 worktree 안의 세션이 만들기는 됐는데 git 이 막힌 자리에서 그대로 멈춘다
        self.assertIn("안쪽", paragraph_with(section(DOC, "## 만들기"), "git 이 막히면"))


class PrRefusal(unittest.TestCase):
    def test_a_pr_refused_for_a_missing_roadmap_is_not_sent_to_merge(self):
        # 깨지면: 로드맵이 없는 커밋을 머지한 뒤 리더를 부르라고 안내한다
        self.assertIn("머지를 안내하지", paragraph_with(PR_MERGE, "- 이 절을 건너뜀 · `roadmap-pr: NONE`"))
        self.assertIn("머지를 안내하지", paragraph_with(PR_MERGE, "1. **PR 열기.**"))


class Adopters(unittest.TestCase):
    def test_both_gates_name_the_merge_and_keep_the_fallback_name(self):
        # 깨지면: 사용자가 머지에 동의한 줄 모르고 고르거나, 리더를 쓸 수 없는 레포에서 갈 길이 없다
        for doc, new, old in ((FINISHING, NAMES[0], OLD[0]), (SPEC_REVIEW, NAMES[1], OLD[1])):
            with self.subTest(name=new):
                self.assertIn(new, doc)
                self.assertIn(old, doc)
                self.assertIn("single-roadmap.md", doc)
                self.assertIn("single_roadmap.py\" usable", doc)

    def test_free_text_answers_follow_the_reference(self):
        # 깨지면: 리더로 갈 일에서 「/new 후」 를 적은 사용자가 brainstorming 이나 writing-plans 줄을 받는다
        for doc, start in ((FINISHING, "- **%s**" % NAMES[0]), (SPEC_REVIEW, "- `leader-usable: YES`")):
            with self.subTest(start=start):
                self.assertIn("그 파일의 「기타 칸」", item_with(doc, start))

    def test_coming_back_from_roadmap_draft_goes_to_a_single_roadmap(self):
        # 깨지면: 「spec 하나로」 로 돌아온 일이 brainstorming 줄로 끝나 미룬 것이 다시 묻힌다
        back = section(DRAFT_SKILL, "## 되돌아가는 길")
        self.assertIn("single-roadmap.md", back)
        self.assertIn("single_roadmap.py\" usable", back)


if __name__ == "__main__":
    unittest.main()

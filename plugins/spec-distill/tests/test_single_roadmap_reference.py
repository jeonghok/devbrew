# -*- coding: utf-8 -*-
# guards: plugins/spec-distill/references/single-roadmap.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md
"""하나짜리 일을 리더로 넘기는 절차 글 — 이름 댄 명령과 펜스가 있는가, 행동을 정하는 문장이 남아 있는가."""
import contextlib
import io
import os
import re
import shlex
import subprocess
import sys
import tempfile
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
        self.assertIn("묻는다", paragraph_with(section(DOC, "## 올리기와 머지"), "- `MIXED` · `UNKNOWN`"))
        skip = sentence_with(PR_MERGE, "이 질문을 건너뛰고")
        self.assertIn("「올리기와 머지」", skip)
        self.assertIn("조건이 맞으면", skip)
        self.assertIn("늘 묻는다", paragraph_with(DOC, "- 로드맵 잡기에서 「spec 하나로」 로 돌아온 일은"))

    def test_free_text_answers_still_ask_before_the_merge(self):
        # 깨지면: 머지에 동의하지 않은 사용자의 로드맵 PR 이 묻지 않고 머지된다
        other = section(DOC, "## 기타 칸")
        self.assertIn("머지는 묻는다", sentence_with(other, "**「여기서 계속」**"))
        self.assertRegex(sentence_with(other, "동의가 없으면"), r"머지는 .*없으면 묻는다")

    def test_after_the_merge_the_users_answer_still_decides(self):
        # 깨지면: 「지금 시작하지 말라」 고 답한 사용자의 세션이 머지되자마자 지휘를 시작한다
        self.assertIn("부르지 않", paragraph_with(section(DOC, "## 리더로 넘기기"), "그 파일의 「머지 뒤」"))
        self.assertIn("게이트", paragraph_with(section(DOC, "## 올리기와 머지"), "`머지 뒤 할 일:`"))

    def test_a_kept_branch_stops_the_handover(self):
        # 깨지면: 지금 자리가 에픽 브랜치를 쥔 채 리더가 시작해 에픽 worktree 를 만들지 못한다
        self.assertIn("부르지 않는다", paragraph_with(section(DOC, "## 리더로 넘기기"), "- `release: KEPT"))

    def test_work_asked_for_in_the_merge_turn_is_done_on_a_branch(self):
        # 깨지면: 정리로 브랜치를 놓은 자리에서 시킨 일을 해 커밋이 어느 브랜치에도 남지 않거나, NONE 인 턴이 시킨 일을 하지 않고 끝난다
        hand = section(DOC, "## 리더로 넘기기")
        self.assertRegex(sentence_with(hand, "1 만 한다"), r"다른 일을 시켰으면 1 만 한다")
        para = paragraph_with(hand, "- 그 턴에 사용자가 다른 일을 시켰으면")
        self.assertIn("`NONE`", para)
        self.assertIn("그 일을 한다", para)

    def test_new_session_second_line_is_the_leader(self):
        # 깨지면: 새 세션이 리더를 거치지 않고 옛 길로 간다
        other = section(DOC, "## 기타 칸")
        self.assertIn("/spec-distill:epic-conductor", other)
        second = paragraph_with(other, "둘째 줄은")
        self.assertIn("언제나 리더 줄이다", second)
        self.assertIn("줄을 보이지 않는다", second)

    def test_a_stopped_handover_does_not_go_back_to_the_old_path(self):
        # 깨지면: 넘기지 못한 일이 말없이 brainstorming 이나 writing-plans 로 간다
        stopped = section(DOC, "## 되지 않을 때")
        self.assertIn("이어 가지 않는다", paragraph_with(stopped, "brainstorming"))
        self.assertIn("턴을 끝낸다", paragraph_with(stopped, "하나라도 되지 않으면"))

    def test_what_the_user_typed_is_masked_before_it_is_written(self):
        # 깨지면: 기타 칸에 붙인 비밀값이 상태 파일 · 로드맵 · 설계문서에 실려 커밋되고 push 된다
        row = paragraph_with(DOC, "| `--approval` |")
        self.assertRegex(row, r"token · key · credential .*`<REDACTED>`")
        self.assertIn("비밀값을 가린", sentence_with(DOC, "첫 펜스 앞에는 `approval_choice`"))
        self.assertIn("비밀값을 가린", paragraph_with(section(DOC, "## 되지 않을 때"), "이으라는 줄에 싣는"))

    def test_the_other_places_that_copy_what_the_user_typed_mask_it_too(self):
        # 깨지면: 기타 칸에 붙인 비밀값이 설계문서의 결정 기록 · 승인 줄이나 로드맵에 실려 커밋되고 push 된다
        places = {"spec-review 결정 줄": paragraph_with(SPEC_REVIEW, "**결정 줄 펜스.**"),
                  "리더의 승인 줄": item_with(STEP3, "- 승인 게이트:"),
                  "로드맵 잡기 승인 원문": paragraph_with(DRAFT_SKILL, "5. **기록.**"),
                  "손 절차의 승인 줄": paragraph_with(text("references/conducting-manual.md"), "3. **흐름과 설계.**"),
                  "재분해의 사용자 말": paragraph_with(text("references/redecompose.md"), "승인된 새 표(첫 절"),
                  "미룸 답": paragraph_with(text("references/deferrals.md"), "- `--choice` 에는")}
        for name, para in places.items():
            with self.subTest(name):
                masked = sentence_with(para, "`<REDACTED>`")
                self.assertRegex(masked, r"token · key · credential 로 보이는 값[은을] .*`<REDACTED:라벨>` 로 가린다[.)]")
        self.assertIn("가린 글", sentence_with(section(DRAFT_SKILL, "## 5. 생성"), "제목과 승인 원문은"))

    def test_the_leader_does_not_let_the_shell_read_the_approval_text(self):
        # 깨지면: 기타 칸에 적은 `$이름` 이나 백틱을 셸이 풀어, 환경변수의 값이 승인 줄에 적혀 커밋된다
        gate = item_with(STEP3, "- 승인 게이트:")
        self.assertIn("--choice='<", gate)
        self.assertNotIn('--choice "', gate)

    def test_a_brief_that_already_made_a_roadmap_points_to_the_leader(self):
        # 깨지면: 이미 있는 로드맵으로 이어 가면 되는 일이 「사유를 고치라」 는 말만 받고 멈춘다
        rows = [line for line in section(DOC, "## 되지 않을 때").split("\n") if line.startswith("| ")]
        row = only([r for r in rows if "생성 기록에 적힌 파일이 남아 있다" in r], "이미 로드맵을 만든 brief 의 행")
        self.assertIn("/spec-distill:epic-conductor", row)
        self.assertIn("source_intent", row)
        self.assertLess(rows.index(row), rows.index(only([r for r in rows if r.startswith("| 그 밖에 로드맵 PR 이")], "그 밖의 행")))

    def test_what_the_cleanup_left_is_said_again_at_the_end(self):
        # 깨지면: 남은 worktree 를 알리는 줄이 리더가 낸 긴 글에 묻혀 사용자가 보지 못한다
        self.assertIn("마지막 글", paragraph_with(section(DOC, "## 리더로 넘기기"), "- `release: DONE`"))

    def test_requirements_that_no_longer_fit_one_epic_are_asked_first(self):
        # 깨지면: 「두 에픽으로 나눈다」 는 옛 요구가 되비춤만 거쳐 하나짜리 설계에 그대로 들어간다
        judge = paragraph_with(STEP3, "- 판단: 조사")
        ask = sentence_with(judge, "나누는 것을 전제한")
        self.assertRegex(ask, r"첫 설계 질문에서 .*묻는다")
        self.assertIn("걸음 3", sentence_with(text("references/conducting-manual.md"), "나누는 것을 전제한"))      # 손 절차로 가도 같다
        self.assertLess(judge.index("되비춤으로 확인한다"), judge.index(ask))
        back = item_with(section(DRAFT_SKILL, "## 되돌아가는 길"), "- `leader-usable: YES`")
        self.assertIn("고치지 않", sentence_with(back, "나누는 것을 전제한"))

    def test_the_design_must_be_in_this_work_tree(self):
        # 깨지면: 로드맵이 설계문서가 없는 브랜치를 가리킨다
        made = section(DOC, "## 만들기")
        direct = made[made.index("### 바로 설계한 일"):]
        check = paragraph_with(direct, "두 경로가 다르거나")
        self.assertIn("하나도 하지 않고", check)
        self.assertIn("「되지 않을 때」", check)
        self.assertLess(direct.index(check), direct.index("branch --show-current"))
        paragraph_with(section(DOC, "## 되지 않을 때"), "다른 작업 트리에 있어 시작하지 않았다 |")

    def test_the_roadmap_worktree_gets_an_owner(self):
        # 깨지면: 끊긴 일이 남긴 로드맵 worktree 가 누구 것인지 알 수 없다
        for sub in ("own", "disown"):
            shown = only(re.findall(r'workspace\.py" (%s [^`\n]*)' % sub, DOC), sub)
            self.assertEqual(workspace.build_parser().parse_args(shlex.split(shown)).command, sub)

    def test_the_current_branch_is_checked_before_anything_is_made(self):
        # 깨지면: 기본 브랜치나 떨어진 HEAD 에서 설계한 일이 worktree · brief 를 만들고 설계문서를 고친 뒤에야 멈춘다
        made = section(DOC, "## 만들기")
        direct = made[made.index("### 바로 설계한 일"):]
        check = paragraph_with(direct, "기본 브랜치면")
        self.assertRegex(check, r"하나라도 이름을 내지 않거나")      # 떨어진 HEAD · 모르는 기본 브랜치
        self.assertIn("두 이름이 같아", check)
        self.assertIn("하나도 하지 않고", check)
        self.assertIn("「되지 않을 때」", check)
        self.assertLess(direct.index(check), direct.index("git worktree add"))
        row = paragraph_with(section(DOC, "## 되지 않을 때"), "기본 브랜치라 시작하지 않았다 |")
        self.assertIn("떨어진 HEAD", row.split("|")[1])
        self.assertIn("작업 브랜치", row)
        self.assertRegex(sentence_with(row, "이미 있으면"), r"이미 있으면 .*없는 이름")
        self.assertIn("적지 않는다", sentence_with(row, "있는 브랜치로 옮기는 줄"))    # 설계문서 커밋을 두고 옮긴다

    def test_an_unknown_default_branch_tells_how_to_find_it(self):
        # 깨지면: 멈춘 일을 이어도 같은 자리에서 다시 멈춘다
        row = paragraph_with(section(DOC, "## 되지 않을 때"), "알 수 없어 시작하지 않았다 |")
        self.assertIn("git remote set-head origin --auto", row)

    def test_a_branch_name_taken_only_on_the_remote_is_seen(self):
        # 깨지면: 새로 지은 에픽 브랜치가 원격의 남의 브랜치와 이름이 같아, push 가 거절되거나 그 위에 얹힌다
        row = paragraph_with(section(DOC, "## 되지 않을 때"), "기본 브랜치라 시작하지 않았다 |")
        look = shlex.split(only(re.findall(r"`(git branch [^`]*)`", row), "이름을 보는 명령")
                           .replace("<접두>", "feature/").replace("<주제>", "taken"))
        env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
        with tempfile.TemporaryDirectory() as repo:
            def git(*args):
                return subprocess.run(args, cwd=repo, env=env, capture_output=True, encoding="utf-8", check=True).stdout.strip()
            git("git", "init", "-q", "-b", "trunk")
            commit = git("git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit-tree", "-m", "x",
                         git("git", "hash-object", "-t", "tree", "-w", "/dev/null"))
            git("git", "update-ref", "refs/heads/trunk", commit)
            self.assertEqual(git(*look), "")
            git("git", "update-ref", "refs/remotes/origin/feature/taken", commit)
            self.assertIn("feature/taken", git(*look))

    def test_a_stopped_handover_carries_the_chosen_answer(self):
        # 깨지면: 새 세션에서 이은 일이 승인 줄과 `make --approval` 에 넣을 글을 몰라 멈추거나 지어낸다
        stopped = section(DOC, "## 되지 않을 때")
        for row in ("다른 작업 트리에 있어 시작하지 않았다 |", "기본 브랜치라 시작하지 않았다 |", "알 수 없어 시작하지 않았다 |", "| 그 밖에 로드맵 PR 이 열리기 전 |"):
            with self.subTest(row=row):
                self.assertRegex(sentence_with(paragraph_with(stopped, row), "고른 글"), r"고른 글과 .*담는다")
        self.assertIn("고른 글을 넣는다", paragraph_with(stopped, "- `approval_choice` 와 `make --approval`"))

    def test_an_answer_carried_into_a_new_session_does_not_agree_to_the_merge(self):
        # 깨지면: 새 세션이 받은 줄에 적힌 「… 로드맵 PR 머지까지」 를 이 대화의 동의로 읽어 묻지 않고 머지한다
        self.assertRegex(sentence_with(section(DOC, "## 올리기와 머지"), "새 세션에서 이은 일"), r"고른 글이 .*있어도 묻는다")

    def test_step_three_reuses_an_existing_branch(self):
        # 깨지면: 놓은 작업 브랜치로 에픽 worktree 를 만들지 못한다
        item = item_with(STEP3, "- 에픽 worktree:")
        self.assertIn("`-b` 없이", item)
        self.assertIn("single_roadmap.py", item)

    def test_step_three_stops_without_a_release_verdict(self):
        # 깨지면: 브랜치를 놓지 못했는데 놓은 줄 알고 에픽 worktree 를 만들러 간다
        self.assertIn("멈춘다", sentence_with(item_with(STEP3, "- 에픽 worktree:"), "판결 줄이 없으면"))

    def test_release_at_step_three_is_only_for_single_roadmaps(self):
        # 깨지면: 나눈 일의 리더가 쓰던 에픽 worktree 를 놓아 버린다(나눈 일의 동작이 바뀐다)
        split = sentence_with(item_with(STEP3, "- 에픽 worktree:"), "`분해됨` 줄이 있는")
        self.assertIn("놓지 않", split)

    def test_step_three_keeps_a_worktree_the_leader_made(self):
        # 깨지면: 압축 뒤 걸음 3 을 다시 읽은 리더가 자기 에픽 worktree 의 브랜치를 놓고, 같은 자리에 다시 만들지 못한다
        item = item_with(STEP3, "- 에픽 worktree:")
        shown = only(re.findall(r'workspace\.py (list[^`]*)`', item), "주인 기록을 읽는 명령")
        self.assertEqual(workspace.build_parser().parse_args(shlex.split(shown)).command, "list")
        for seen in ("- `epic=<이 로드맵>/", "- `알 수 없음`"):        # 이 로드맵의 리더가 만든 자리 · 읽지 못한 자리
            self.assertIn("놓지 않", item_with(item, seen))
        let_go = item_with(item, "- `기록 없음`")
        self.assertNotIn("놓지 않", let_go)
        self.assertIn("다른 로드맵", let_go)

    def test_roadmap_worktree_falls_back_inside_when_git_is_blocked(self):
        # 깨지면: 격리된 worktree 안의 세션이 만들기는 됐는데 git 이 막힌 자리에서 그대로 멈춘다
        self.assertIn("안쪽", paragraph_with(section(DOC, "## 만들기"), "git 이 막히면"))


class TeamLayout(unittest.TestCase):
    """새 형식(`layout: team`)으로 넘기는 길에서만 달라지는 걸음."""
    HEADING = "### 바로 설계한 일 — 새 형식"

    def steps(self):
        made = section(DOC, "## 만들기")
        return made[made.index(self.HEADING):]

    def test_both_paths_say_how_to_make_the_team_layout(self):
        # 깨지면: 새 형식으로 해 달라고 한 사용자의 로드맵이 옛 형식으로 만들어지거나, 붙인 인자를 명령이 거절한다
        made = section(DOC, "## 만들기")
        makes = [args for args in commands(made) if "make" in args]
        self.assertEqual(len(makes), 2)
        self.assertEqual(made.count("새 형식이면 끝에 `--layout team` 을 붙인다"), len(makes))
        for args in makes:
            self.assertEqual(single_roadmap.build_parser().parse_args(args + ["--layout", "team"]).layout, "team")

    def test_the_new_layout_is_only_for_those_who_asked(self):
        # 깨지면: 말하지 않은 사용자가 새 형식을 받거나, 형식을 묻는 질문을 받는다
        self.assertIn("말했을 때만", sentence_with(DOC, "사용자가 새 형식으로 해 달라고"))
        self.assertIn("묻지 않고 옛 형식", sentence_with(DOC, "말하지 않았으면 묻지"))

    def test_the_brief_is_committed_before_make(self):
        # 깨지면: 원자료 사본이 커밋되지 않은 brief 를 거절해 새 형식의 바로 설계한 일이 늘 멈춘다
        self.assertIn("`make` 앞에", paragraph_with(self.steps(), "1. **brief 커밋.**"))

    def test_no_approval_line_before_the_move(self):
        # 깨지면: 곧 옮길 문서에 옛 형식의 승인 줄이 적혀, 승인받지 않은 판을 승인된 것으로 읽는다
        step = paragraph_with(self.steps(), "2. **승인 줄 없는 커밋.**")
        self.assertIn("돌지 않는다", sentence_with(step, "`roadmap-approval` 펜스"))

    def test_the_design_moves_before_the_branch_is_let_go(self):
        # 깨지면: 정리로 작업 브랜치를 놓은 뒤에 옮긴 커밋이 어느 브랜치에도 남지 않는다
        self.assertIn("2(정리) 앞에", paragraph_with(self.steps(), "3. **합치기.**"))
        self.assertIn("1 과 2 사이에", sentence_with(section(DOC, "## 리더로 넘기기"), "의 3 · 4 를 한다"))

    def test_the_leader_waits_for_the_move(self):
        # 깨지면: 과제 폴더에 설계문서가 없는 채로 리더가 시작해, 끝난 설계를 처음부터 다시 한다
        rule = paragraph_with(self.steps(), "**4 를 커밋하기 전에는")
        self.assertIn("리더를 부르지 않고", rule)
        self.assertIn("「새 형식의 설계문서를 아직 옮기지 않았다」", rule)
        stopped = section(DOC, "## 되지 않을 때")
        row = paragraph_with(stopped, "| 새 형식의 설계문서를 아직 옮기지 않았다")
        self.assertNotIn("/spec-distill:epic-conductor", row)
        self.assertLess(stopped.index(row), stopped.index("| PR 은 열렸고 머지되지 않았다 |"))

    def test_the_moved_design_is_approved_again(self):
        # 깨지면: 앞 게이트의 승인을 옮긴 문서의 승인으로 여겨, 계획 묶음이 승인 줄 없음으로 멈춘다
        self.assertIn("한 번 더 묻는다", sentence_with(self.steps(), "이미 승인한 문서여도"))
        hand = section(DOC, "## 리더로 넘기기")
        self.assertRegex(sentence_with(hand, "계획 담당자부터 보낸다"), r"옛 형식이면")


class PrRefusal(unittest.TestCase):
    def test_a_pr_refused_for_a_missing_roadmap_is_not_sent_to_merge(self):
        # 깨지면: 로드맵이 없는 커밋을 머지한 뒤 리더를 부르라고 안내한다
        self.assertIn("머지를 안내하지", paragraph_with(PR_MERGE, "- 이 절을 건너뜀 · `roadmap-pr: NONE`"))
        self.assertIn("머지를 안내하지", paragraph_with(PR_MERGE, "1. **PR 열기.**"))


class Adopters(unittest.TestCase):
    def test_both_gates_run_the_verdict_and_read_the_reference(self):
        # 깨지면: 리더를 쓸 수 없는 레포에서 리더 이름이 뜨거나, 고른 뒤 따를 절차가 없다
        for doc in (FINISHING, SPEC_REVIEW, section(DRAFT_SKILL, "## 되돌아가는 길")):
            self.assertIn("single_roadmap.py\" usable", doc)
            self.assertIn("Read ${CLAUDE_PLUGIN_ROOT}/references/single-roadmap.md", doc)

    def test_the_verdict_decides_which_name_is_shown(self):
        # 깨지면: 리더로 갈 레포의 사용자가 머지에 동의한 줄 모르고 고르거나, 못 가는 레포에서 리더 이름을 고른다
        yes_row = paragraph_with(FINISHING, "| 하나짜리 brief · 둘째 질문 없음 · `leader-usable: YES` |")
        no_row = paragraph_with(FINISHING, "| 하나짜리 brief · 둘째 질문 없음 · `YES` 가 아님 |")
        yes_item = item_with(SPEC_REVIEW, "- `leader-usable: YES`")
        no_para = paragraph_with(SPEC_REVIEW, "**로드맵 에픽이 아니면 — 이어 가는 게이트")
        self.assertIn("`YES` 가 아니면", no_para)
        for yes, no, new, old in ((yes_row, no_row, NAMES[0], OLD[0]), (yes_item, no_para, NAMES[1], OLD[1])):
            with self.subTest(name=new):
                self.assertIn(new, yes)
                self.assertNotIn(old, yes)
                self.assertIn(old, no)
                self.assertNotIn(new, no)

    def test_the_leader_bullet_is_for_the_yes_verdict(self):
        # 깨지면: 리더를 쓸 수 없는 레포의 일이 리더 불릿으로 가고, 쓸 수 있는 레포의 일이 brainstorming 으로 간다
        para = paragraph_with(FINISHING, "**하나짜리 일의 두 길.**")
        self.assertIn("`leader-usable: YES`", para)
        self.assertIn("`YES` 가 아닐 때", para)
        self.assertNotIn("leader-usable: NO", para)

    def test_an_unknown_default_branch_is_asked_of_the_remote_first(self):
        # 깨지면: origin/HEAD 만 없는 레포의 작업 브랜치가 리더로 가지 못하거나, 알아내지 못한 일이 리더 선택지를 받는다
        ask = sentence_with(SPEC_REVIEW, "`ask-default-branch` 펜스를 한 번")
        self.assertIn("`leader-usable` 펜스를 다시", ask)
        self.assertRegex(sentence_with(SPEC_REVIEW, "그래도 확인하지 못했으면"), r"`NO` 로 간다")

    def test_free_text_answers_follow_the_reference(self):
        # 깨지면: 리더로 갈 일에서 「/new 후」 를 적은 사용자가 brainstorming 이나 writing-plans 줄을 받는다
        for doc, start in ((FINISHING, "- **%s**" % NAMES[0]), (SPEC_REVIEW, "- `leader-usable: YES`")):
            with self.subTest(start=start):
                self.assertIn("그 파일의 「기타 칸」", item_with(doc, start))

    def test_second_question_answers_in_a_leader_repo_have_a_destination(self):
        # 깨지면: 둘째 질문에서 기본 설계 흐름을 고른 일이 갈 곳을 모르거나, 머지를 밝히지 않은 이름으로 온 일이 묻지 않고 머지된다
        item = item_with(FINISHING, "- **%s**" % NAMES[0])
        plain = sentence_with(item, "「리더 — 기본 설계 흐름으로」")
        self.assertIn("`--flow` 없이", plain)
        self.assertIn("「만들기」", plain)
        self.assertRegex(sentence_with(item, "「확정하고 이어서 다음 단계로」"), r"머지를 묻는다")

    def test_risk_numbers_are_checked_before_a_single_brief_is_committed(self):
        # 깨지면: 위험 줄 번호가 빠지거나 겹친 하나짜리 brief 가 확정 · 커밋된 뒤에야 make 에서 거절된다
        step = paragraph_with(FINISHING, "8. **위험 번호 검사")
        self.assertIn("`leader-usable: YES` 일 때만 이 걸음을 한다", sentence_with(step, "`usable` 펜스"))
        item = item_with(FINISHING, "- **%s**" % NAMES[0])
        self.assertLess(item.index("check_brief.py gate"), item.index("Step A 8"))
        self.assertLess(item.index("Step A 8"), item.index("`context-commit`"))

    def test_coming_back_follows_the_verdict(self):
        # 깨지면: 「spec 하나로」 로 돌아온 일이 brainstorming 줄로 끝나 미룬 것이 다시 묻히거나, 묻지 않고 머지된다
        back = section(DRAFT_SKILL, "## 되돌아가는 길")
        first = back[back.index("- **「spec 하나로」"):back.index("- **결과물에서 모자란")]
        yes, no = item_with(first, "- `leader-usable: YES`"), item_with(first, "- `leader-usable: NO")
        self.assertIn("references/single-roadmap.md", yes)
        self.assertIn("늘 묻는다", sentence_with(yes, "로드맵 PR 의 머지"))
        self.assertNotIn("single-roadmap.md", no)
        step = only(re.findall(r"(\d+) 로 간다", no), "NO 가 가는 걸음")
        steps = re.split(r"\n  (?=\d+\. )", first)
        self.assertIn("Skill superpowers:brainstorming", only([t for t in steps if t.startswith(step + ". ")], step))

    def test_coming_back_checks_risk_numbers_before_anything_is_removed(self):
        # 깨지면: `분해됨` 줄을 지우고 커밋한 뒤에야 make 가 거절해, 고칠 수 없는 결과물만 남는다
        back = section(DRAFT_SKILL, "## 되돌아가는 길")
        self.assertIn("가 아니면 2 로 간다", sentence_with(back, "첫 줄이 `leader-usable: YES`"))
        check = back.index('roadmap_write.py" check')
        self.assertLess(back.index('single_roadmap.py" usable'), check)
        self.assertLess(check, back.index("에 적힌 파일을 지운다"))
        self.assertLess(check, back.index("줄을 지운다."))
        failed = item_with(back, "- 그 밖의 `brief-risk: FAIL")
        self.assertIn("지우거나 커밋하지 않", failed)
        self.assertIn("`/spec-distill:context-build @<결과물 절대경로>`", failed)


if __name__ == "__main__":
    unittest.main()

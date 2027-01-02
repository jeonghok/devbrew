"""scripts/session_progress.py — 압축 직후, 이 세션의 판정이나 게시 기록이 없는 qg 결과와 끝 표시 없는 문서 비평을 알리는 글.

레포는 한 번만 세우고 테스트마다 그 안의 `.claude` 를 새로 놓는다.
"""
import errno
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
import session_progress as sp  # noqa: E402

SID = "aaaaaaaa-1111-2222-3333-444444444444"
OTHER = "bbbbbbbb-1111-2222-3333-444444444444"
HEADER = '---\nsession_id: "{0}"\nstarted_at: "2026-12-23T00:00:00Z"\n---\n'
SKELETON = HEADER + "\n# qg result\n"          # setup-qg.sh 가 쓰는 뼈대
AS_ROOT = os.geteuid() == 0


def git(where, *args):
    ident = ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", "-C", str(where)] + ident + list(args), check=True, stdout=subprocess.DEVNULL)


def new_repo(where):
    where.mkdir(parents=True)
    git(where, "init", "-q")
    git(where, "commit", "-q", "--allow-empty", "-m", "init")
    return where


def put_result(top, folder=SID, text=None):
    """`<top>/.claude/quality-gates/<folder>/result.md`. text 를 안 주면 그 세션의 뼈대다."""
    path = top / ".claude" / "quality-gates" / folder / "result.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SKELETON.format(folder) if text is None else text, encoding="utf-8")
    return path


def kinds(text):
    """알림의 `- <종류>: ` 줄에 적힌 종류를 나온 차례대로."""
    return re.findall(r"^- (.+?): ", text or "", re.M)


class ProgressNotice(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        holder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(holder.cleanup)
        cls.tmp = Path(os.path.realpath(holder.name))
        env = mock.patch.dict(os.environ)
        env.start()
        cls.addClassCleanup(env.stop)
        for name in [k for k in os.environ if k.startswith("GIT_")]:   # git 훅 안에서 돌려도 이 레포만 본다
            del os.environ[name]
        cls.repo = new_repo(cls.tmp / "작업 폴더" / "repo")

    def setUp(self):
        self.result = put_result(self.repo)
        self.addCleanup(shutil.rmtree, str(self.repo / ".claude"))

    def ask(self, cwd=None, **more):
        return sp.notice(dict(more, session_id=SID, cwd=str(cwd or self.repo)))

    def put_critique(self, *files, top=None):
        """문서 비평의 몫 폴더와 그 안의 파일. 끝 표시는 `finished` 를 줄 때만 있다."""
        share = (top or self.repo) / ".claude" / "quality-gates" / SID / "artifact-critique"
        share.mkdir(exist_ok=True)
        for name in files:
            (share / name).write_text("2026-12-27T00:00:00Z\n", encoding="utf-8")
        return share

    def put_unpublished(self, more=""):
        """판정은 적혔고 게시 기록은 없는 결과. more 는 판정 절 뒤에 붙는 글이다."""
        put_result(self.repo, text=SKELETON.format(SID) + "\n## 판정\n\nverdict: pass\n" + more)

    def put_publish_record(self):
        (self.result.parent / "publish-at.txt").write_text("0 10\n", encoding="utf-8")

    def put_verdict(self):
        """끝까지 간 리뷰 — 판정과 게시 기록이 다 있다."""
        self.put_unpublished()
        self.put_publish_record()

    def test_reports_result_without_verdict(self):
        text = sp.notice({"session_id": SID, "cwd": str(self.repo)})
        self.assertIn("- qg: {0}".format(self.result), text)
        self.assertIn("확인하지 못했다", text)
        self.assertIn("판정이 없다", text)
        self.assertNotIn("문서 비평", text)

    def test_silent_when_verdict_or_foreign_or_absent(self):
        with self.subTest("판정이 있다"):
            self.put_verdict()
            self.assertIsNone(self.ask())
        with self.subTest("다른 세션의 것만 있다"):
            shutil.rmtree(str(self.result.parent))
            put_result(self.repo, OTHER)
            self.assertIsNone(self.ask())
        with self.subTest("폴더가 없다"):
            shutil.rmtree(str(self.result.parent.parent))
            self.assertIsNone(self.ask())
        with self.subTest("폴더 자리에 파일이 있다"):
            self.result.parent.parent.write_text("", encoding="utf-8")
            self.assertIsNone(self.ask())

    def test_verdict_line_is_exact(self):
        self.put_publish_record()   # 게시 기록이 없어서 알리는 길로는 통과하지 않는다
        for line in ("### 판정", "## 판정 메모", " ## 판정", "## 판정\r"):
            with self.subTest(line=line):
                self.result.write_bytes((SKELETON.format(SID) + "\n" + line + "\n").encode("utf-8"))
                self.assertIn(str(self.result), self.ask() or "")

    def test_silent_for_subagent(self):
        self.assertIsNone(self.ask(agent_id="ad4aa916d694a8f4c"))
        self.put_critique()
        self.assertIsNone(self.ask(agent_id="ad4aa916d694a8f4c"))

    def test_critique_without_mark(self):
        """비평도 result.md 뼈대를 만든다 — 뼈대만으로 qg 가 돌았다고 하지 않는다."""
        share = self.put_critique()
        text = self.ask()
        self.assertEqual(kinds(text), ["문서 비평"])
        self.assertIn("- 문서 비평: {0} — ".format(share), text)
        self.assertNotIn(str(self.result), text)

    def test_critique_finished(self):
        self.put_critique("finished", "critic-1-t1-r1.yaml")
        self.assertIsNone(self.ask())

    def test_critique_after_a_finished_qg(self):
        self.put_verdict()
        self.put_critique()
        self.assertEqual(kinds(self.ask()), ["문서 비평"])

    def test_critique_only_with_codex_files(self):
        self.put_critique("finished")
        codex = self.result.parent / "codex"
        codex.mkdir()
        (codex / "run-0a1b2c3d.json").write_text("{}", encoding="utf-8")
        self.assertIsNone(self.ask())

    def test_qg_after_a_finished_critique(self):
        self.put_critique("finished")
        folder = self.result.parent
        for name in ("review-i1-slot-x.txt", "review-ix.names", "range-scope.txt", "old-intent.md", "intent.md.bak"):
            (folder / name).write_text("", encoding="utf-8")
        self.assertIsNone(self.ask())
        for name in ("review-tree.txt", "intent.md", "run-tmp.txt", "review-i1.names"):
            with self.subTest(name):
                (folder / name).write_text("", encoding="utf-8")
                text = self.ask()
                self.assertEqual(kinds(text), ["qg"])
                self.assertIn(str(self.result), text)
                (folder / name).unlink()

    def test_verdict_without_publish_record(self):
        self.put_unpublished()
        text = self.ask()
        self.assertEqual(kinds(text), ["qg"])
        self.assertIn("- qg: {0} — ".format(self.result), text)
        [line] = [x for x in text.splitlines() if x.startswith("- ")]
        self.assertIn("게시 기록", line)
        self.assertIn("없다", line)
        self.assertNotIn("판정이 없다", text)

    def test_verdict_and_publish_record(self):
        self.put_verdict()
        self.assertIsNone(self.ask())

    def test_publish_heading_is_not_a_record(self):
        """결과 파일 안의 글자는 리뷰어가 낸 글일 수 있다."""
        self.put_unpublished("\n## 게시\n\nposted: x\n")
        self.assertEqual(kinds(self.ask()), ["qg"])

    def test_publish_record_is_a_link(self):
        self.put_unpublished()
        aside = self.repo / ".claude" / "aside"
        aside.write_text("0 10\n", encoding="utf-8")
        record = self.result.parent / "publish-at.txt"
        record.symlink_to(aside)
        self.assertTrue(record.is_file())
        self.assertEqual(kinds(self.ask()), ["qg"])

    def test_publish_record_cannot_be_checked(self):
        """기록이 있는지 보지 못한 것은 「없다」 가 아니다."""
        self.put_unpublished()
        real = os.lstat

        def denied(path, *args, **kwargs):
            if os.fspath(path).endswith("publish-at.txt"):
                raise PermissionError(errno.EACCES, "denied")
            return real(path, *args, **kwargs)

        with mock.patch.object(sp.os, "lstat", denied):
            text = self.ask()
        self.assertEqual(kinds(text), ["qg"])
        self.assertIn("- qg: 이 자리는 확인하지 못했다 — EACCES", text)
        self.assertNotIn("게시 기록", text)

    def test_unpublished_qg_and_critique(self):
        self.put_unpublished()
        self.put_critique()
        self.assertEqual(kinds(self.ask()), ["qg", "문서 비평"])

    def test_unpublished_in_subagent(self):
        self.put_unpublished()
        self.assertIsNone(self.ask(agent_id="ad4aa916d694a8f4c"))

    def test_every_publish_route_leaves_a_record(self):
        """게시 단계의 네 길을 진짜 run_publish.sh 로 지난 폴더는 알리지 않는다. sink 만 대역이라 gh 를 부르지 않는다."""
        plug = Path(tempfile.mkdtemp(prefix="plug-", dir=str(self.tmp)))
        script = plug / "run_publish.sh"
        shutil.copy(str(PLUGIN / "scripts" / "run_publish.sh"), str(script))
        (plug / "publish-comment.sh").write_text('#!/bin/sh\nprintf \'%s\\n\' "$SINK_LAST"\n', encoding="utf-8")
        judged = "verdict: clean\nqg: clean · 막는 지적 0\n"
        folder = self.result.parent
        for route, extra, sink, last in (
                ("범위 모드", "range-scope.txt", "posted: x",
                 "게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)"),
                ("게시 안 함", None, "posted: x", "게시 안 함 — result.md 의 판정 줄이나 이해글이 없다"),
                ("건너뜀", "comment-head.md", "skipped: no-pr", "skipped: no-pr"),
                ("실패", "comment-head.md", "failed: no-origin", "failed: no-origin")):
            with self.subTest(route):
                shutil.rmtree(str(folder))
                put_result(self.repo, text=SKELETON.format(SID) + "\n## 판정\n\n" + judged)
                (folder / "verdict.out").write_text(judged, encoding="utf-8")
                if extra:
                    (folder / extra).write_text("한 줄 요약\n", encoding="utf-8")
                self.assertEqual(kinds(self.ask()), ["qg"])
                ran = subprocess.run(["bash", str(script), "--session", SID], cwd=str(self.repo),
                                     env=dict(os.environ, SINK_LAST=sink), stdin=subprocess.DEVNULL,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                said = ran.stdout.decode("utf-8").splitlines()
                self.assertEqual((ran.returncode, said[-1:]), (0, [last]), ran.stderr.decode("utf-8", "replace"))
                self.assertIsNone(self.ask())

    def test_both_unfinished(self):
        self.put_critique()
        (self.result.parent / "intent.md").write_text("", encoding="utf-8")
        self.assertEqual(kinds(self.ask()), ["qg", "문서 비평"])

    def test_new_critique_stopped_before_opening(self):
        """시작 확인에서 끝난 새 비평은 표시를 쓰지 않는다 — 끊긴 앞 비평의 폴더가 그대로다."""
        self.put_critique("critic-1-t1-r1.yaml", "merged-t1-r1.yaml", "merged-t1-r1-slot.txt")
        self.assertEqual(kinds(self.ask()), ["문서 비평"])

    def test_mark_or_folder_is_a_link(self):
        share = self.put_critique("finished")
        aside = self.repo / ".claude" / "aside"
        for link, expected in ((share / "finished", ["문서 비평"]), (share, ["qg"])):
            with self.subTest(link=link.name):
                self.assertIsNone(self.ask())
                link.rename(aside)
                link.symlink_to(aside)
                self.assertTrue((share / "finished").is_file())
                self.assertEqual(kinds(self.ask()), expected)
                link.unlink()
                aside.rename(link)

    def test_file_text_is_not_shown(self):
        secret = "여기 글자는 나오면 안 된다"
        share = self.put_critique()
        (share / "critic-1-t1-r1.yaml").write_text(secret, encoding="utf-8")
        (self.result.parent / "intent.md").write_text(secret, encoding="utf-8")
        put_result(self.repo, text=SKELETON.format(SID) + secret + "\n")
        text = self.ask()
        self.assertEqual(kinds(text), ["qg", "문서 비평"])
        self.assertNotIn(secret, text)
        (share / "finished").write_text(secret, encoding="utf-8")
        text = self.ask()
        self.assertEqual(kinds(text), ["qg"])
        self.assertNotIn(secret, text)

    def test_header_session_mismatch(self):
        body = "\n# qg result\n"
        for name, text in (("다른 번호", HEADER.format(OTHER) + body),
                           ("머리 없음", body),
                           ("번호가 본문에만", "# qg result\n\n" + HEADER.format(SID)),
                           ("닫히지 않은 머리", '---\nsession_id: "{0}"\n'.format(SID) + body),
                           ("세션 줄 없음", "---\nstarted_at: x\n---\n" + body)):
            with self.subTest(name):
                put_result(self.repo, text=text)
                self.assertIsNone(self.ask())
                share = self.put_critique()
                self.assertIsNone(self.ask())
                share.rmdir()
        for quoted in ("'{0}'", "{0}"):
            with self.subTest(quoted=quoted):
                put_result(self.repo, text="---\nsession_id: " + quoted.format(SID) + "\n---\n" + body)
                self.assertIn(str(self.result), self.ask() or "")

    def test_not_utf8_is_left_out(self):
        self.result.write_bytes(SKELETON.format(SID).encode("utf-8") + b"\xff\xfe\n")
        self.assertIsNone(self.ask())

    def test_links_not_reported(self):
        """레포 안의 멀쩡한 결과를 저마다 한 마디만 링크로 바꿔 가리킨다. 링크가 아니면 알린다는 짝은 첫 테스트다."""
        claude = self.repo / ".claude"
        for link in (self.result, self.result.parent, claude / "quality-gates", claude):
            with self.subTest(link=link.name):
                moved = self.repo / "moved"
                link.rename(moved)
                link.symlink_to(moved)
                try:
                    self.assertTrue(self.result.is_file())
                    self.assertIsNone(self.ask())
                finally:
                    link.unlink()
                    moved.rename(link)
        self.assertIn(str(self.result), self.ask() or "")

    def test_payload_session_only(self):
        shutil.rmtree(str(self.result.parent))
        put_result(self.repo, OTHER)
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": OTHER}):
            self.assertIsNone(self.ask())

    def assert_one_line(self, text, about):
        self.assertEqual(len((text or "").splitlines()), 1, text)
        self.assertTrue(text.startswith("[quality-gates] "), text)
        self.assertIn(about, text)
        self.assertIn("확인하지 못했다", text)

    def test_missing_or_bad_session(self):
        base = {"cwd": str(self.repo)}
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": SID}):
            for given in ({}, {"session_id": "../" + SID}, {"session_id": 1234567890}, {"session_id": "short"},
                          {"session_id": SID + "\n"}):
                with self.subTest(given=given):
                    self.assert_one_line(sp.notice({**base, **given}), "세션 번호")
                    self.assertIsNone(sp.notice({**base, **given, "agent_id": "ad4aa916d694a8f4c"}))

    def test_missing_cwd(self):
        for given in ({}, {"cwd": 7}, {"cwd": str(self.tmp / "없는 폴더")}, {"cwd": str(self.result)}):
            with self.subTest(given=given):
                self.assert_one_line(sp.notice(dict(given, session_id=SID)), "작업 폴더")

    @unittest.skipIf(AS_ROOT, "root 는 권한에 막히지 않는다")
    def test_unreadable_place(self):
        folder = self.result.parent
        folder.chmod(0)
        self.addCleanup(folder.chmod, 0o755)
        text = self.ask()
        [line] = [x for x in text.splitlines() if x.startswith("- ")]
        self.assertTrue(line.startswith("- qg: "), line)
        self.assertIn("확인하지 못했다", line)
        self.assertIn(errno.errorcode[errno.EACCES], line)
        self.assertNotIn(str(self.repo), text)
        self.assertNotIn("판정이 없다", text)      # 읽지 못했으니 판정이 있는지 모른다
        self.assertIn("문서 비평", line)           # 비평이 있는지도 모른다

    @unittest.skipIf(AS_ROOT, "root 는 권한에 막히지 않는다")
    def test_unreadable_critique_folder(self):
        share = self.put_critique("finished")
        share.chmod(0)
        self.addCleanup(share.chmod, 0o755)
        text = self.ask()
        self.assertEqual(kinds(text), ["문서 비평"])
        self.assertIn("- 문서 비평: 이 자리는 확인하지 못했다 — EACCES", text)

    @unittest.skipIf(AS_ROOT, "root 는 권한에 막히지 않는다")
    def test_session_folder_cannot_be_listed(self):
        """이름으로는 열리는데 목록은 못 읽는 폴더 — qg 만 쓰는 파일이 있는지 모른다."""
        self.put_critique("finished")
        folder = self.result.parent
        folder.chmod(0o300)
        self.addCleanup(folder.chmod, 0o755)
        text = self.ask()
        self.assertEqual(kinds(text), ["qg"])
        self.assertIn("- qg: 이 자리는 확인하지 못했다 — EACCES", text)

    def test_error_without_number(self):
        with mock.patch.object(sp, "open", create=True, side_effect=OSError("예외의 글")):
            text = self.ask()
        self.assertIn("- qg: 이 자리는 확인하지 못했다 — OSError", text)
        self.assertNotIn("예외의 글", text)

    def test_cwd_is_a_link(self):
        """링크를 푼 자리의 결과를 알린다."""
        plain = self.folder_outside_git()
        for name, real, result in (("레포", self.repo, self.result), ("git 밖", plain, put_result(plain))):
            with self.subTest(name):
                link = self.tmp / "링크"
                link.symlink_to(real)
                self.addCleanup(link.unlink, True)
                text = self.ask(cwd=link) or ""
                self.assertIn("- qg: {0}".format(result), text)
                self.assertNotIn(str(link), text)
                link.unlink()

    def folder_outside_git(self):
        """TMPDIR 이 레포 안일 수 있어 `/tmp` 아래에 새로 만든다. 레포 안이면 조상의 `.git` 때문에 다른 길로 간다."""
        holder = tempfile.TemporaryDirectory(dir="/tmp")
        self.addCleanup(holder.cleanup)
        made = Path(os.path.realpath(holder.name))
        self.assertFalse(any(os.path.lexists(str(p / ".git")) for p in made.parents), "준비물이 git 안이다")
        return made

    def test_non_git_cwd(self):
        plain = self.folder_outside_git()
        self.assertIn("- qg: {0}".format(put_result(plain)), self.ask(cwd=plain) or "")
        (plain / ".git").write_text("gitdir: /없는/자리\n", encoding="utf-8")   # 딸린 작업 트리의 `.git` 은 파일이다
        text = self.ask(cwd=plain) or ""
        self.assertIn("- qg: 이 자리는 확인하지 못했다", text)
        self.assertNotIn(str(plain), text)

    def test_subdir_and_linked_worktree(self):
        tree = self.tmp / "linked tree"
        git(self.repo, "worktree", "add", "-q", "--detach", str(tree))
        self.addCleanup(git, self.repo, "worktree", "remove", "--force", str(tree))
        theirs = put_result(tree)
        for top, own, other in ((tree, theirs, self.result), (self.repo, self.result, theirs)):
            deep = top / "src" / "안쪽"
            deep.mkdir(parents=True)
            self.addCleanup(shutil.rmtree, str(top / "src"), True)
            with self.subTest(top=top.name):
                text = self.ask(cwd=deep) or ""
                self.assertIn("- qg: {0}".format(own), text)
                self.assertNotIn(str(other), text)

    def test_git_gives_no_answer(self):
        """레포 안인데 git 이 루트를 주지 않았다 — 하위 폴더를 루트로 여겨 그 아래의 결과를 알리지 않는다."""
        deep = self.repo / "src"
        self.addCleanup(shutil.rmtree, str(deep))
        put_result(deep)
        bin_dir, calls = self.repo / ".claude" / "bin", self.repo / ".claude" / "calls"
        bin_dir.mkdir()
        for name, ending, called in (("실패", "pwd; exit 128", 1), ("빈 답", "exit 0", 1), ("멈춤", "exec sleep 30", 1),
                                     ("git 없음", None, 0)):
            calls.write_text("", encoding="utf-8")
            fake = bin_dir / "git"
            if ending is None:
                fake.unlink()
            else:
                fake.write_text("#!/bin/sh\necho x >> '{0}'\n{1}\n".format(calls, ending), encoding="utf-8")
                fake.chmod(0o755)
            path = str(bin_dir) if ending is None else str(bin_dir) + os.pathsep + os.environ["PATH"]
            with self.subTest(name), mock.patch.dict(os.environ, PATH=path), mock.patch.object(sp, "GIT_SECONDS", 1):
                text = self.ask(cwd=deep) or ""
                [line] = [x for x in text.splitlines() if x.startswith("- ")]
                self.assertTrue(line.startswith("- qg: "), line)
                self.assertIn("문서 비평", line)
                self.assertIn("확인하지 못했다", line)
                self.assertIn("git", line)
                self.assertNotIn(str(self.repo), text)
                self.assertNotIn("판정이 없다", text)
                self.assertEqual(calls.read_text(encoding="utf-8").count("x"), called)   # 멈춘 git 을 거듭 기다리지 않는다

    def test_path_characters(self):
        self.assertRegex(str(self.repo), "작업 폴더")          # 공백과 한글은 받는다
        self.assertIn(str(self.result), self.ask() or "")
        put_result(self.tmp / "a")          # 끝 줄바꿈을 잃은 경로가 가리킬 이웃 폴더
        self.addCleanup(shutil.rmtree, str(self.tmp / "a"))
        for name in ("it's", "a\nb", "a\x7fb", "a\n"):
            with self.subTest(name=name):
                top = new_repo(self.tmp / name)
                self.addCleanup(shutil.rmtree, str(top))
                put_result(top)
                self.assertIsNone(self.ask(cwd=top))
                self.put_critique(top=top)
                self.assertIsNone(self.ask(cwd=top))

    def test_writes_nothing(self):
        def listing():
            return sorted((str(p), p.lstat().st_size, p.lstat().st_mtime_ns) for p in self.repo.rglob("*"))
        before = listing()
        self.assertIsNotNone(self.ask())
        self.assertEqual(listing(), before)

    def test_rules_match_spec_distill(self):
        """세션 번호의 형식과 경로 글자 규칙은 spec-distill 과 같은 글자여야 한다. 코드를 함께 쓰지 않아 여기서 견준다."""
        scripts = PLUGIN.parent / "spec-distill" / "scripts"
        with mock.patch.object(sys, "path", [str(scripts)] + sys.path), mock.patch.dict(sys.modules):
            loaded = []
            for name in ("state_path", "interview_state"):
                spec = importlib.util.spec_from_file_location("spec_distill_" + name, scripts / (name + ".py"))
                loaded.append(importlib.util.module_from_spec(spec))
                spec.loader.exec_module(loaded[-1])
        state_path, interview_state = loaded
        self.assertEqual(sp.SESSION_PATTERN.pattern, state_path.SESSION_PATTERN.pattern)
        self.assertEqual(sp.SAFE_REL.pattern, interview_state._SAFE_REL.pattern)
        self.assertEqual(sp.UNSAFE_ROOT_CHARS, interview_state._UNSAFE_ROOT_CHARS)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roadmap_draft_entry.py — 로드맵 잡기 진입 검사(F5 AC6 · AC7 · AC11).

Run (리포 루트에서): python3 plugins/spec-distill/tests/test_roadmap_draft_entry.py
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "plugins" / "spec-distill" / "scripts" / "roadmap_draft_entry.py"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_source_fixture as F  # noqa: E402
from path_charset import need_utf8_paths  # noqa: E402

ROADMAP_REL = "docs/superpowers/roadmaps/2026-11-20-x/roadmap.md"
SPLIT_LINE = "분해됨 — " + ROADMAP_REL
PLAN_TABLE = ("## 분해안\n\n| 번호 | 이름 |\n|---|---|\n| E1 | 첫 에픽 |\n\n"
              "승인: 「이대로」\n")


def git(repo, *args):
    p = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                        "-c", "core.hooksPath=/dev/null"] + list(args),
                       cwd=str(repo), capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        raise AssertionError("git %s: %s" % (args, p.stderr))
    return p.stdout


def digest(root: Path) -> dict:
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and ".git" not in p.relative_to(root).parts}


def files_naming(root: Path, needles) -> list:
    """root 아래에서 needles 바이트 가운데 하나를 품은 파일 · 링크. 링크는 따라가지 않고 그 대상 글자를 본다.
    압축된 git 객체(`.git/objects/<16진 두 자리>/…` · `.git/objects/pack/…`)만 건너뛴다 — `.git/objects/info/` 는 본다."""
    found = []
    for dirpath, dirnames, filenames in os.walk(str(root), followlinks=False):
        rel = Path(dirpath).relative_to(root).parts
        for name in dirnames + filenames:
            p = Path(dirpath) / name
            parts = rel + (name,)
            if p.is_symlink():
                data = os.fsencode(os.readlink(str(p)))
            elif not p.is_file():
                continue
            elif (len(parts) >= 4 and parts[:2] == (".git", "objects")
                  and (parts[2] == "pack" or re.fullmatch(r"[0-9a-f]{2}", parts[2]))):
                continue
            else:
                data = p.read_bytes()
            if any(n in data for n in needles):
                found.append(str(p))
    return found


def make_fixture(dest, mode, split, state_extra, settings, split_value) -> dict:
    """dest 에 픽스처 레포를 짓고 make_repo 의 경로 사전을 돌려준다."""
    r = F.make_repo(dest, mode=mode)
    repo = Path(r["repo"])
    if settings:
        (repo / ".devbrew.md").write_text("---\n%s\n---\n" % settings, encoding="utf-8")
        git(repo, "add", ".devbrew.md")
        git(repo, "commit", "-q", "-m", "settings")
    git(repo, "branch", "-M", "main")
    git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
    git(repo, "checkout", "-q", "-b", "feature/x")
    brief = Path(r["brief"])
    text = brief.read_text(encoding="utf-8")
    if split:
        assert text.count("## 7. Next Action\n") == 1
        text = text.replace("## 7. Next Action\n", "## 7. Next Action\n\n- `%s`\n"
                            % ("분해됨 — " + split_value.replace("{repo}", str(repo))))
        brief.write_text(text, encoding="utf-8")
    state = Path(r["state"])
    state.write_text(state.read_text(encoding="utf-8").rstrip("\n") + "\n" + state_extra, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "fixture 2")
    return r


class Base(unittest.TestCase):
    def build(self, mode="no-framing", split=True, state_extra="\n## R1\n\n본문\n", settings="intent_dir: docs/iv/",
              split_value=ROADMAP_REL):
        """픽스처 레포 — 결과물 묶음은 docs/iv 에 옛 꼴 이름으로 있다. settings 는 기본 브랜치의 레포 설정 머리말 줄들.

        열쇠마다 견본을 클래스에 한 번 짓고 케이스마다 복사한다. split_value 에 {repo} 가 들면 레포 경로가
        글에 박히므로 케이스마다 짓는다."""
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        dest = Path(os.path.realpath(self.tmp.name)) / "repo"
        key = (mode, split, state_extra, settings, split_value)
        if "{repo}" in split_value:
            r = make_fixture(dest, *key)
        else:
            cls = type(self)
            if "_tpl" not in cls.__dict__:
                cls._tpl, cls._tpl_paths = {}, {}
            if key not in cls._tpl:
                root = os.path.realpath(tempfile.mkdtemp())
                cls.addClassCleanup(shutil.rmtree, root, True)
                cls._tpl_paths[key] = make_fixture(Path(root) / "repo", *key)
                cls._tpl[key] = Path(cls._tpl_paths[key]["repo"])
            tpl = str(cls._tpl[key])
            shutil.copytree(tpl, str(dest), symlinks=True)
            # 사본의 inode · ctime 이 견본과 달라 index 의 stat 기록이 낡는다 — 새로 맞춘다
            git(dest, "update-index", "-q", "--refresh")
            r = {k: (str(dest) + v[len(tpl):]
                     if isinstance(v, str) and (v == tpl or v.startswith(tpl + os.sep)) else v)
                 for k, v in cls._tpl_paths[key].items()}
        self.repo = Path(r["repo"])
        self.p = r
        self.brief, self.audit, self.state = r["brief"], r["audit"], r["state"]

    def drop_from_head(self, path, staged=False):
        """HEAD 에서 파일을 뺀 커밋을 하나 더해 «커밋된 적 없는» 파일로 만든다(작업 트리엔 남는다). staged 면 다시 스테이지한다."""
        git(self.repo, "rm", "-q", "--cached", path)
        git(self.repo, "commit", "-q", "-m", "drop")
        if staged:
            git(self.repo, "add", path)

    def run_in_locale(self, loc, script=SCRIPT, args=None):
        """글자표가 loc 인 로캘에서 돌린 (rc, stdout 바이트, stderr 글자)."""
        env = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
        p = subprocess.run([sys.executable, str(script)] + (args or ["--brief", self.brief]), cwd=str(self.repo), capture_output=True,
                           env=dict(env, LC_ALL=loc, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0"))
        return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")

    def move_to_korean_folder(self):
        """픽스처 레포를 한글 이름 폴더로 옮긴다."""
        old, new = str(self.repo), str(self.repo.parent / "한글 레포")
        os.rename(old, new)
        self.p = {k: new + v[len(old):] if isinstance(v, str) and v.startswith(old) else v for k, v in self.p.items()}
        self.repo = Path(new)
        self.brief, self.audit, self.state = self.p["brief"], self.p["audit"], self.p["state"]

    def run_entry(self, brief=None, cwd=None):
        p = subprocess.run([sys.executable, str(SCRIPT), "--brief", brief or self.brief],
                           cwd=str(cwd or self.repo), capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def append(self, path, text):
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(text)


class TestEntry(Base):
    def test_build_copies_share_nothing_and_carry_no_template_path(self):
        """build 의 사본 — 사본끼리 상태를 나누지 않고, 압축된 git 객체 밖의 어느 파일 · 링크 대상 글자에도 견본 경로가 없고,
        index 가 낡지 않았다."""
        self.build()
        first = self.repo
        self.append(self.brief, "\n첫 사본에만\n")
        self.build()
        self.assertNotEqual(first, self.repo)
        self.assertNotIn("첫 사본에만", Path(self.brief).read_text(encoding="utf-8"))
        self.assertEqual(subprocess.run(["git", "diff-files", "--quiet"], cwd=str(self.repo)).returncode, 0)
        tpl = [str(p) for p in getattr(type(self), "_tpl", {}).values()]
        self.assertTrue(tpl, "전제: 견본이 지어지지 않았다")
        self.assertEqual(files_naming(self.repo, [t.encode("utf-8") for t in tpl]), [])
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)                                           # 양성 대조 — 사본에서 진입이 돈다

    def test_clean_split_brief_ok(self):
        self.build()
        rc, out, err = self.run_entry()
        lines = out.strip().split("\n")
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(lines[0], "raw-source: NO-FRAMING")
        self.assertEqual(lines[-1], "roadmap-entry: OK")
        self.assertEqual(len(lines), 2, out)

    def test_uncommitted_brief_stops(self):
        self.build()
        self.append(self.brief, "\n덧붙임\n")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 결과물에 커밋하지 않은 변경이 있다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_never_committed_audit_stops(self):
        self.build()
        self.drop_from_head(self.audit)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP audit 이 커밋된 적이 없다: ", out)

    def test_staged_never_committed_audit_stops(self):
        self.build()
        self.drop_from_head(self.audit, staged=True)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP audit 이 커밋된 적이 없다: ", out)

    def test_state_never_committed_stops(self):
        self.build()
        self.drop_from_head(self.state)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 상태 파일이 커밋된 적이 없다: ", out)

    def test_staged_never_committed_state_stops(self):
        self.build()
        self.drop_from_head(self.state, staged=True)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 상태 파일이 커밋된 적이 없다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_state_changed_outside_two_sections_stops(self):
        self.build()
        self.append(self.state, "R1 에 덧붙인 줄\n")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 상태 파일의 커밋 뒤 변경이 두 절 밖에 있다: ## R1\n", out)

    def test_state_changed_inside_two_sections_ok(self):
        self.build()
        self.append(self.state, "\n" + PLAN_TABLE + "\n## 생성 기록\n\n- 생성된 파일: a.md\n")
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("STOP", out)
        self.assertIn("roadmap-entry: RESUME 분해안 표 · 생성 기록\n", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: RESUME")

    def test_plan_appended_without_blank_line_is_resume(self):
        # 마지막 절의 끝 줄바꿈 뒤에 `## 분해안` 을 빈 줄 없이 붙여도 앞 절은 한 글자도 바뀌지 않았다.
        self.build()
        self.append(self.state, PLAN_TABLE)
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("STOP", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: RESUME")

    def test_crlf_committed_state_with_plan_is_resume(self):
        # CRLF 로 커밋된 상태 파일 — 작업 트리는 줄바꿈을 접어 읽으므로 HEAD 쪽과 꼴만 다르다.
        self.build()
        st = Path(self.state)
        st.write_bytes(st.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "crlf")
        with open(self.state, "ab") as fh:
            fh.write(("\r\n" + PLAN_TABLE).replace("\n", "\r\n").replace("\r\r\n", "\r\n").encode("utf-8"))
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("STOP", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: RESUME")

    def test_crlf_committed_state_changed_outside_still_stops(self):
        # 양의 짝 — 줄바꿈 꼴을 접어도 두 절 밖의 실제 변경은 그대로 멈춘다.
        self.build()
        st = Path(self.state)
        st.write_bytes(st.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "crlf")
        with open(self.state, "ab") as fh:
            fh.write("R1 에 덧붙인 줄\r\n".encode("utf-8"))
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 상태 파일의 커밋 뒤 변경이 두 절 밖에 있다: ## R1\n", out)

    def test_committed_state_deleted_from_worktree_stops(self):
        self.build()
        os.remove(self.state)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        self.assertIn("roadmap-entry: STOP 상태 파일이 커밋된 뒤 작업 트리에서 지워졌다: ", out)
        self.assertNotIn("상태 파일을 읽지 못했다", out)          # 없는 상태 파일의 기록은 묻지 않는다
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_resume_on_approved_table(self):
        self.build(state_extra="\n" + PLAN_TABLE)
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: RESUME")
        self.assertIn("분해안 표", out)

    def test_emptied_two_sections_are_not_resume(self):
        self.build(state_extra="\n## 분해안\n\n## 생성 기록\n\n")
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: OK")

    def test_raw_source_uncommitted_stops(self):
        self.build(mode="recorded")
        self.append(self.p["framing"], "\n덧붙임\n")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertTrue(out.startswith("raw-source: FOUND "), out)
        self.assertIn("roadmap-entry: STOP 원자료에 커밋하지 않은 변경이 있다: ", out)

    def test_raw_source_never_committed_stops(self):
        self.build(mode="recorded")
        self.drop_from_head(self.p["seed"], staged=True)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 원자료가 커밋된 적이 없다: ", out)

    def test_raw_source_lost_does_not_stop(self):
        self.build(mode="lost")
        # LOST 일 때 남아 있는 seed 에 변경이 있어도 원자료 사유는 더하지 않는다.
        self.append(self.p["seed"], "\n덧붙임\n")
        rc, out, err = self.run_entry()
        self.assertEqual(out.split("\n")[0].split(" ")[:2], ["raw-source:", "LOST"], out)
        self.assertNotIn("원자료", out)
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: OK")

    def test_no_split_line_stops(self):
        self.build(split=False)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 결과물 §7 에 분해됨 줄이 없다 — 나눌지는 컨텍스트 쌓기에서 정한다\n", out)

    def test_roadmap_on_default_branch_stops(self):
        self.build()
        road = self.repo / ROADMAP_REL
        road.parent.mkdir(parents=True)
        road.write_text("# 로드맵\n", encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "roadmap")
        git(self.repo, "update-ref", "refs/remotes/origin/main", "HEAD")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 이 결과물의 로드맵이 이미 기본 브랜치에 있다: " + ROADMAP_REL, out)

    def test_no_origin_head_stops(self):
        self.build()
        git(self.repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 기본 브랜치를 확인하지 못했다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_origin_head_dangling_stops(self):
        self.build()
        git(self.repo, "update-ref", "-d", "refs/remotes/origin/main")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 기본 브랜치를 확인하지 못했다: ", out)

    def test_default_branch_failure_carries_stderr_hint(self):
        self.build()
        git(self.repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
        rc, out, _ = self.run_entry()
        stop = [ln for ln in out.split("\n") if ln.startswith("roadmap-entry: STOP 기본 브랜치를 확인하지 못했다: ")]
        self.assertEqual(len(stop), 1, out)
        # repo_defaults.py 가 stderr 첫 줄에 싣는 사유가 STOP 줄에 함께 실린다
        self.assertIn(" — ", stop[0], stop[0])
        self.assertGreater(len(stop[0].split(" — ", 1)[1].strip()), 5, stop[0])

    def test_roadmap_only_on_branch_is_ok(self):
        self.build()
        road = self.repo / ROADMAP_REL
        road.parent.mkdir(parents=True)
        road.write_text("# 로드맵\n", encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "roadmap")
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)

    def test_brief_risk_defect_stops(self):
        self.build()
        brief = Path(self.brief)
        text = brief.read_text(encoding="utf-8")
        old = "- 위험 — 숨은 가정 |"
        self.assertEqual(text.count(old), 1)
        brief.write_text(text.replace(old, "- 위험 K1 — 숨은 가정 |"), encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "risk")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 결과물의 위험 줄 번호가 생성기 검사에 걸린다: brief §5", out)

    def test_unreadable_audit_states_read_failure(self):
        self.build()
        Path(self.audit).unlink()
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        self.assertIn("roadmap-entry: STOP 결과물이나 audit 을 읽지 못했다: ", out)
        self.assertNotIn("위험 줄 번호", out)

    def test_all_reasons_listed(self):
        self.build(split=False)
        self.append(self.brief, "\n덧붙임\n")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        stops = [ln for ln in out.split("\n") if ln.startswith("roadmap-entry: STOP ")]
        self.assertEqual(len(stops), 2, out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")
        self.assertEqual(out.split("\n")[0], "raw-source: NO-FRAMING")

    def test_relative_brief_path_from_subdir(self):
        self.build()
        base = self.run_entry()
        sub = self.repo / "docs"
        rel = os.path.relpath(self.brief, sub)
        self.assertEqual(self.run_entry(brief=rel, cwd=sub), base)
        self.assertEqual(self.run_entry(cwd=Path(self.tmp.name)), base)

    def test_writes_nothing(self):
        self.build(mode="recorded")
        self.append(self.state, "R1 에 덧붙인 줄\n")
        self.append(self.brief, "\n덧붙임\n")
        before = (git(self.repo, "status", "--porcelain"), digest(self.repo))
        self.run_entry()
        after = (git(self.repo, "status", "--porcelain"), digest(self.repo))
        self.assertEqual(before, after)

    # ── 결과물이 의도 폴더 바로 아래인가 — 커밋 펜스가 늦게 거는 같은 판정을 진입에서 먼저 본다 ──
    INTENT_STOP = "roadmap-entry: STOP 결과물 자리를 확인하지 못했거나 의도 폴더 바로 아래가 아니다: "

    def copy_set(self, folder, stem):
        """결과물 · audit · 상태 파일을 <folder>/<stem>{.md,.audit.md,.state.md} 로 옮겨 커밋하고 새 결과물 경로를 돌려준다."""
        dest = self.repo / folder
        dest.mkdir(parents=True, exist_ok=True)
        for src, tail in ((self.brief, ".md"), (self.audit, ".audit.md"), (self.state, ".state.md")):
            (dest / (stem + tail)).write_bytes(Path(src).read_bytes())
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "moved set")
        return str(dest / (stem + ".md"))

    def intent_stops(self, out):
        return [ln for ln in out.split("\n") if ln.startswith(self.INTENT_STOP)]

    def test_brief_outside_intent_folder_stops(self):
        self.build()
        other = self.copy_set("docs/other", "t-brief-interview")
        rc, out, err = self.run_entry(brief=other)
        self.assertEqual(rc, 1, out + err)
        stops = self.intent_stops(out)
        self.assertEqual(len(stops), 1, out)
        # 사유는 해결자의 마지막 [spec-distill] 줄(거절 사유)이고 「값의 출처」 줄이 아니다
        reason = stops[0][len(self.INTENT_STOP):]
        self.assertTrue(reason.startswith("부모 폴더가 다르다: docs/other/t-brief-interview.md 의 부모는 docs/other/ "
                                          "인데 정해진 폴더는 docs/iv/ 다(intent_dir)"), reason)
        self.assertNotIn("값의 출처", out)
        self.assertNotIn("[spec-distill]", stops[0])
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_brief_in_intent_folder_has_no_intent_stop(self):
        self.build()
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.intent_stops(out), [], out)

    def test_old_form_brief_in_old_folder_ok(self):
        # 두 폴더가 다르다(새 폴더 docs/new/, 옛 폴더 docs/iv/) — 옛 폴더의 옛 꼴 결과물(커밋됨)은 받는다
        self.build(settings="intent_dir: docs/new/\ninterview_dir: docs/iv/")
        rc, out, err = self.run_entry()
        self.assertEqual(self.intent_stops(out), [], out)
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: OK")

    def test_new_form_brief_in_old_folder_stops(self):
        # 같은 두 폴더 — 옛 폴더의 새 꼴 이름은 받지 않고, 사유가 옛 폴더 규칙을 댄다
        self.build(settings="intent_dir: docs/new/\ninterview_dir: docs/iv/")
        moved = self.copy_set("docs/iv", "t-brief-context")
        rc, out, err = self.run_entry(brief=moved)
        self.assertEqual(rc, 1, out + err)
        stops = self.intent_stops(out)
        self.assertEqual(len(stops), 1, out)
        self.assertIn("정해진 폴더는 docs/new/ 다(intent_dir)", stops[0])
        self.assertIn("옛 의도 폴더(docs/iv/)는 옛 꼴 이름", stops[0])

    # ── §7 의 로드맵 자리 꼴 — 커밋 펜스가 늦게 거는 판정(check-path roadmaps_dir · 파일 이름 · 빈 값)을 진입에서 먼저 본다 ──
    FORM = "roadmap-entry: STOP 결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다: "

    def test_split_value_folder_not_under_roadmaps_dir_stops(self):
        self.build(split_value="docs/other/2026-11-20-x/roadmap.md")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn(self.FORM + "부모 폴더가 다르다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_split_value_two_levels_down_stops(self):
        self.build(split_value="docs/superpowers/roadmaps/2026-11-20-x/sub/roadmap.md")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn(self.FORM + "부모 폴더가 다르다: ", out)

    def test_split_value_case_only_stops(self):
        self.build(split_value="docs/superpowers/Roadmaps/2026-11-20-x/roadmap.md")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn(self.FORM + "대소문자만 다른 경로라 받지 않았다: ", out)

    def test_split_value_not_roadmap_md_stops(self):
        rel = "docs/superpowers/roadmaps/2026-11-20-x/plan.md"
        self.build(split_value=rel)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn(self.FORM + "파일 이름이 roadmap.md 가 아니다 — " + rel + "\n", out)

    def test_split_value_empty_stops(self):
        self.build(split_value="")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 결과물 §7 의 분해됨 줄에 로드맵 경로가 없다\n", out)

    def test_split_value_absolute_ok(self):
        self.build(split_value="{repo}/" + ROADMAP_REL)
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: OK")

    def test_split_value_option_like_stops(self):
        # 값이 `-h/…` 처럼 옵션 꼴이어도 위치 인자로 읽혀 꼴 멈춤이 선다(도움말로 읽혀 통과하지 않는다)
        self.build(split_value="-h/roadmap.md")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        self.assertIn(self.FORM, out)

    def test_split_value_in_code_form_ok(self):
        # 양성 대조: §7 줄이 목록 · 코드 꼴(`- `분해됨 — …``)이어도 값을 읽어 통과한다(기본 픽스처 꼴)
        self.build()
        brief = Path(self.brief).read_text(encoding="utf-8")
        self.assertIn("- `분해됨 — " + ROADMAP_REL + "`", brief)
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)

    # ── 작업 트리 밖 · 링크 성분 · `..` — 커밋 펜스의 path-inside 판정을 진입에서 먼저 본다(로드맵 폴더는 아직 없다) ──
    INSIDE = "경로가 작업 트리 밖이거나 링크를 거친다 — "

    def test_split_value_dotdot_stops(self):
        rel = "docs/superpowers/roadmaps/a/../2026-11-20-x/roadmap.md"
        self.build(split_value=rel)
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        rdir = os.path.dirname(os.path.join(str(self.repo), rel))
        self.assertIn(self.FORM + self.INSIDE + rdir + ": '..' 성분이 있다\n", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_split_value_parent_link_stops(self):
        # 로드맵 폴더(아직 없음)의 부모 성분이 링크다 — check-path 는 지나고 path-inside 가 막는다
        self.build()
        sp = self.repo / "docs" / "superpowers"
        (sp / "real-roadmaps").mkdir(parents=True)
        os.symlink(str(sp / "real-roadmaps"), str(sp / "roadmaps"))
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        rdir = os.path.dirname(os.path.join(str(self.repo), ROADMAP_REL))
        self.assertIn(self.FORM + self.INSIDE + rdir + ": 링크를 거친다 (docs/superpowers/roadmaps)\n", out)

    def test_split_value_absolute_through_link_stops(self):
        # 절대값의 성분이 링크다 — 진입이 realpath 로 풀어 지나가던 값(커밋 펜스에서야 막혔다)
        self.build(split_value="{repo}/alias/" + ROADMAP_REL)
        os.symlink(str(self.repo), str(self.repo / "alias"))
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        rdir = os.path.dirname(os.path.join(str(self.repo), "alias", ROADMAP_REL))
        self.assertIn(self.FORM + self.INSIDE + rdir + ": 링크를 거친다 (alias)\n", out)

    def test_split_value_trailing_space_class_ok(self):
        # 백틱 없이 쓴 §7 줄 끝의 공백 글자(폼 피드 + CRLF)를 커밋 펜스 sed 의 `[[:space:]]*$` 처럼 떼고 읽는다
        self.build()
        brief = Path(self.brief)
        text = brief.read_text(encoding="utf-8")
        old = "- `" + SPLIT_LINE + "`\n"
        self.assertEqual(text.count(old), 1)
        brief.write_bytes(text.replace(old, "- " + SPLIT_LINE + "\f\r\n").encode("utf-8"))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "crlf")
        rc, out, err = self.run_entry()
        self.assertNotIn(self.FORM, out)
        self.assertEqual(rc, 0, out + err)

    def test_config_error_carries_widened_prefixes(self):
        # 레포 설정이 깨져 check-path 가 종료 코드 3 을 내도 두 앞머리가 설정 사유를 싣는다 — 종료 코드는 그대로
        self.build(settings="intent_dir: docs/iv/\nnope_key: x")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        why = "모르는 키가 있다(nope_key)"
        self.assertTrue(any(ln.startswith(self.INTENT_STOP) and why in ln for ln in out.split("\n")), out)
        self.assertTrue(any(ln.startswith(self.FORM) and why in ln for ln in out.split("\n")), out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_content_and_unreadable_reasons_both_listed(self):
        # 결과물 쪽 결함 사유와 읽지 못한 사유가 한 출력에 함께 선다 — 스크립트는 둘 다 낸다(STOP 행이 우선을 정한다)
        self.build(split_value="docs/other/2026-11-20-x/roadmap.md")
        Path(self.audit).unlink()
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1, out)
        self.assertIn(self.FORM + "부모 폴더가 다르다: ", out)
        self.assertIn("roadmap-entry: STOP 결과물이나 audit 을 읽지 못했다: ", out)
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_recorded_seed_comes_from_state_file(self):
        # 상태 파일의 seed: 값이 가리키는 파일에 변경이 있으면 원자료 사유가 선다(기록 경로에서 거꾸로 짓지 않는다)
        self.build(mode="recorded")
        self.append(self.p["seed"], "\n덧붙임\n")
        rc, out, _ = self.run_entry()
        self.assertEqual(rc, 1)
        self.assertIn("roadmap-entry: STOP 원자료에 커밋하지 않은 변경이 있다: " + self.p["seed"], out)


    def test_git_refusal_is_told(self):
        # git 이 저장소를 거부한 것은 「저장소가 아니다」 가 아니다 — git 의 말을 보인다
        self.build()
        git(self.repo, "config", "core.repositoryformatversion", "99")
        rc, out, err = self.run_entry()
        self.assertEqual((rc, out), (2, ""), err)
        self.assertIn("[roadmap_draft_entry] 작업 트리를 확인하지 못했다 — ", err)
        self.assertIn("Expected git repo version", err)
        self.assertNotIn("git 저장소가 아니다", err)

    def test_not_a_repo_keeps_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = os.path.realpath(tmp)
            brief = Path(folder) / "t.md"
            brief.write_text("# t\n", encoding="utf-8")
            rc, out, err = self.run_entry(brief=str(brief), cwd=folder)
        self.assertEqual((rc, out, err), (2, "", "[roadmap_draft_entry] git 저장소가 아니다: %s\n" % folder))

    def test_raw_source_failure_carries_its_reason(self):
        # raw_source.py 가 판결 없이 끝나면(읽지 못하는 상태 파일) 그 stderr 의 사유를 함께 낸다
        self.build()
        with open(self.state, "ab") as fh:
            fh.write(b"\xff\n")
        rc, out, err = self.run_entry()
        self.assertEqual((rc, out), (2, ""), err)
        self.assertIn("raw_source.py locate 가 판결 줄을 내지 않았다 (rc 2): [raw_source] 상태 파일을 읽지 못했다 — ", err)

    def test_bad_args_rc2(self):
        p = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)
        p = subprocess.run([sys.executable, str(SCRIPT), "--brief", "/nonexistent/x.md"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


class TestRecord(Base):
    """의도 맞추기 기록으로 시작한 일 — 상태 파일 머리의 `intent_record:` 가 가리키는 기록이 원자료다."""
    REL = "docs/iv/t-intent.md"
    RECORD = "---\ntype: intent-record\n---\n\n# 기록\n"
    STOP = "roadmap-entry: STOP "

    def start_from(self, value=REL, body=RECORD):
        """상태 파일 머리에 `intent_record: <value>` 를 넣고 기본 자리의 기록과 함께 커밋한다. body 가 None 이면 기록을 두지 않는다."""
        state = Path(self.state)
        text = state.read_text(encoding="utf-8")
        self.assertEqual(text.count("\nseed: "), 1)
        state.write_text(text.replace("\nseed: ", "\nintent_record: %s\nseed: " % value), encoding="utf-8")
        record = self.repo / self.REL
        if body is not None:
            record.write_text(body, encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "record")
        return str(record)

    def stops(self, out):
        return [ln for ln in out.split("\n") if ln.startswith(self.STOP)]

    def test_record_is_shown(self):
        self.build()
        record = self.start_from()
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out.split("\n"), ["raw-source: NO-FRAMING", "intent-record: " + record,
                                           "roadmap-entry: OK", ""])

    def test_record_never_committed(self):
        self.build()
        record = self.start_from(body=None)
        Path(record).write_text(self.RECORD, encoding="utf-8")
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 1, out + err)
        self.assertEqual(self.stops(out), [self.STOP + "원자료가 커밋된 적이 없다: " + record], out)

    def test_record_dirty(self):
        self.build()
        record = self.start_from()
        self.append(record, "덧붙임\n")
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 1, out + err)
        self.assertEqual(self.stops(out), [self.STOP + "원자료에 커밋하지 않은 변경이 있다: " + record], out)

    def test_record_refused(self):
        def link():
            (self.repo / "docs/iv/real.md").write_text(self.RECORD, encoding="utf-8")
            os.symlink("real.md", str(self.repo / self.REL))
            return self.REL, None

        def outside():
            far = Path(self.tmp.name) / "outside.md"
            far.write_text(self.RECORD, encoding="utf-8")
            return os.path.realpath(str(far)), None

        cases = (
            ("없음", lambda: (self.REL, None), "상태 파일이 가리키는 기록 파일이 없다 — {v}"),
            ("링크", link, "상태 파일의 기록 경로가 작업 트리 밖이거나 링크를 거친다 — {v}: 링크를 거친다 (" + self.REL + ")"),
            ("작업 트리 밖", outside, "상태 파일의 기록 경로가 작업 트리 밖이거나 링크를 거친다 — {v}: 작업 트리 밖이다"),
            ("type 이 다름", lambda: (self.REL, "---\ntype: note\n---\n"),
             "기록 파일 머리의 type 이 intent-record 가 아니다 — {v}"),
        )
        for label, prepare, why in cases:
            with self.subTest(label):
                self.build()
                value, body = prepare()
                self.start_from(value=value, body=body)
                rc, out, err = self.run_entry()
                self.assertEqual(rc, 1, out + err)
                self.assertEqual(self.stops(out), [self.STOP + why.format(v=value)], out)
                self.assertNotIn("\nintent-record:", out)
                self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_record_path_that_cannot_be_checked_stops_with_reason(self):
        # 너무 긴 이름 — 어느 판에서든 「없다」 도 파이썬 오류 전체도 아니고, 확인하지 못했다는 STOP 한 줄이다
        self.build()
        value = "docs/iv/%s.md" % ("a" * 300)
        self.start_from(value=value, body=None)
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("Traceback", err)
        self.assertEqual(len(self.stops(out)), 1, out)
        self.assertTrue(self.stops(out)[0].startswith(self.STOP + "기록 파일을 확인하지 못했다 — %s: " % value), out)
        self.assertNotIn("없다", self.stops(out)[0])
        self.assertEqual(out.strip().split("\n")[-1], "roadmap-entry: STOP")

    def test_verdicts_are_utf8_in_any_locale(self):
        """글자표가 UTF-8 이 아닌 로캘에서도 판결 줄이 UTF-8 로 나간다 — 깨지면 정상인 기록에서도 파이썬 오류로 끝나 로드맵 잡기가
        시작되지 못하고, 옛 seed 의 커밋하지 않은 원자료를 못 찾아 STOP 대신 OK 가 나온다."""
        def ok():
            self.build(); self.move_to_korean_folder(); record = self.start_from()
            return 0, ["raw-source: NO-FRAMING", "intent-record: " + record, "roadmap-entry: OK"]

        def missing():
            self.build(); self.start_from(body=None)
            return 1, ["raw-source: NO-FRAMING", self.STOP + "상태 파일이 가리키는 기록 파일이 없다 — " + self.REL, "roadmap-entry: STOP"]

        def seed_dirty():
            self.build(mode="recorded"); self.move_to_korean_folder(); self.append(self.p["framing"], "덧붙임\n")
            return 1, ["raw-source: FOUND " + self.p["framing"],
                       self.STOP + "원자료에 커밋하지 않은 변경이 있다: " + self.p["framing"], "roadmap-entry: STOP"]

        for prepare in (ok, missing, seed_dirty):
            rc, lines = prepare()
            for loc in ("C", "en_US.ISO8859-1", "ko_KR.eucKR", "en_US.UTF-8"):
                with self.subTest(prepare.__name__, loc=loc):
                    need_utf8_paths(self, loc)
                    got = self.run_in_locale(loc)
                    self.assertEqual(got[:2], (rc, ("\n".join(lines) + "\n").encode("utf-8")), got[2])

    def test_child_reasons_are_whole_in_any_locale(self):
        """하위 스크립트가 stderr 에 낸 사유도 STOP 줄에 온전히 실린다 — 깨지면 `roadmap-draft/SKILL.md` 가 글자로 보는
        「링크를 거친다 (…)」 가 없어, 폴더 배치 문제인데 결과물을 고치라고 한다."""
        def folder_link():
            sp = self.repo / "docs" / "superpowers"
            (sp / "real-roadmaps").mkdir(parents=True)
            os.symlink(str(sp / "real-roadmaps"), str(sp / "roadmaps"))
            return self.brief, ": 링크를 거친다 (docs/superpowers/roadmaps)\n"

        def other_folder():
            brief = Path(self.brief)
            other = self.repo / "docs" / "다른 곳"
            other.mkdir()
            for f in (self.brief, self.audit, self.state):
                shutil.copy(f, str(other / Path(f).name))
            git(self.repo, "add", "-A")
            git(self.repo, "commit", "-q", "-m", "other")
            return str(other / brief.name), "의 부모는 docs/다른 곳/ 인데 정해진 폴더는 docs/iv/ 다(intent_dir)"

        def no_default_branch():
            git(self.repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
            return self.brief, "기본 브랜치 판정이 실패했다(repo_defaults.py default-branch rc "

        for prepare in (folder_link, other_folder, no_default_branch):
            self.build()
            self.move_to_korean_folder()
            brief, said = prepare()
            whole = self.run_in_locale("en_US.UTF-8", args=["--brief", brief])
            self.assertEqual(whole[0], 1, whole)
            self.assertIn(said, whole[1].decode("utf-8"))
            for loc in ("C", "en_US.ISO8859-1", "ko_KR.eucKR"):
                with self.subTest(prepare.__name__, loc=loc):
                    need_utf8_paths(self, loc)
                    self.assertEqual(self.run_in_locale(loc, args=["--brief", brief])[:2], whole[:2])

    def test_raw_source_verdicts_are_utf8_in_any_locale(self):
        """`raw_source.py locate` 의 FOUND(한글 절대경로) · LOST 도 같다 — 깨지면 받은 쪽이 원문 파일을 찾지 못한다."""
        raw = SCRIPT.with_name("raw_source.py")
        for mode, rc, want in (("recorded", 0, "raw-source: FOUND {framing}\n"), ("lost", 3, "raw-source: LOST ")):
            self.build(mode=mode)
            self.move_to_korean_folder()
            for loc in ("C", "en_US.ISO8859-1", "ko_KR.eucKR", "en_US.UTF-8"):
                with self.subTest(mode, loc=loc):
                    need_utf8_paths(self, loc)
                    got = self.run_in_locale(loc, raw, ["locate", "--interview", self.brief, "--absolute"])
                    self.assertEqual(got[0], rc, got[2])
                    self.assertTrue(got[1].decode("utf-8").startswith(want.format(**self.p)), got[1])

    def test_no_record_field_goes_on(self):
        for label, value in (("칸 없음", None), ("없음", "없음")):
            with self.subTest(label):
                self.build()
                if value is not None:
                    self.start_from(value=value, body=None)
                rc, out, err = self.run_entry()
                self.assertEqual(rc, 0, out + err)
                self.assertEqual(out, "raw-source: NO-FRAMING\nroadmap-entry: OK\n")

    def test_old_seed_brief_unchanged(self):
        # 원자료를 찾은 옛 seed 갈래 — 상태 파일에 기록 칸이 있어도 그 줄을 내지 않는다
        self.build(mode="recorded")
        self.start_from()
        rc, out, err = self.run_entry()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(out, "raw-source: FOUND %s\nroadmap-entry: OK\n" % self.p["framing"])


class TestSource(unittest.TestCase):
    def test_seed_path_from_state_not_from_record(self):
        # 정적이다 — 거꾸로 짓기는 구조상 같은 값을 내 동작 시험으로 가를 수 없다(기록 파일 이름에서 seed 를 도출하면 같은 글이 나온다)
        src = SCRIPT.read_text(encoding="utf-8")
        self.assertNotIn('[:-len(".audit.md")]', src)
        self.assertIn('.get("seed"', src)


if __name__ == "__main__":
    unittest.main()

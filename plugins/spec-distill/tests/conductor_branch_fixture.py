#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""리더 상태 브랜치 테스트의 임시 레포 — 원격(bare) 하나 · 클론 하나 · 로드맵 둘. 테스트 파일이 가져다 쓴다."""
from __future__ import annotations

import copy
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import conductor_state as cs  # noqa: E402
from state_path import state_root  # noqa: E402

SID, OTHER = "aaaa1111-session", "bbbb2222-session"   # 앞 여덟 자가 서로 다르다 — STATUS 는 앞 여덟 자만 싣는다
ALPHA, BETA = "2026-01-01-alpha", "2026-01-02-beta"
ROADMAPS = "docs/superpowers/roadmaps/"
# 사용자 전역 git 설정 · 훅을 타지 않는다. git 이 fetch · push 뒤 배경에서 띄우는 정리(maintenance · gc)를 끈다 — 테스트 레포의 객체 상태가 테스트 밖에서 바뀌지 않게(#413)
GIT_ENV = {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0",
           "GIT_CONFIG_COUNT": "2", "GIT_CONFIG_KEY_0": "maintenance.auto", "GIT_CONFIG_VALUE_0": "false",
           "GIT_CONFIG_KEY_1": "gc.auto", "GIT_CONFIG_VALUE_1": "0"}
ENV = dict(os.environ, **GIT_ENV)
STATE_DIR = ".claude/"   # 상태 루트(표지 · 기계 상태)가 사는 폴더 — 임시 레포가 커밋하지 않게 무시 목록에 넣는다


def init_bare(path: Path) -> None:
    """원격 흉내(bare, 기본 브랜치 trunk)를 만든다. 배경 정리는 그 레포 자신의 설정으로도 끈다 — file:// 원격에 push 하면
    git 이 GIT_CONFIG_COUNT 를 지운 채 받는 쪽(receive-pack)을 띄워 GIT_ENV 가 닿지 않는다(#413). 사본(copy_repo)도 설정을 싣는다."""
    subprocess.run(["git", "init", "-q", "--bare", "-b", "trunk", str(path)], env=ENV, check=True)
    for key, value in (("maintenance.auto", "false"), ("gc.auto", "0"), ("receive.autogc", "false")):
        subprocess.run(["git", "config", key, value], cwd=str(path), env=ENV, check=True)


def rm(name: str) -> str:
    return ROADMAPS + name + "/roadmap.md"


def block(bid: str, title: str, branch: str, reserved: str = "없음", deps: str = "없음") -> str:
    return ("### %s — %s\n- 의도: 가\n- 범위:\n  - 한다: x\n  - 안 한다: y\n- 의존: %s\n- 브랜치: %s\n"
            "- 묶음: %s.md\n- 경로 예약: %s\n\n" % (bid, title, deps, branch, bid, reserved))


def roadmap_text(title: str, blocks: str) -> str:
    return ("---\ntype: roadmap\nsource_brief: b.md\n---\n\n# %s\n\n## 에픽\n\n%s"
            "## 결정 기록\n\n## 재분해 이력\n\n- 없음\n\n## 위험 번호표\n" % (title, blocks))


class StateRepo(unittest.TestCase):
    """self.o 원격(기본 브랜치 trunk) · self.w 클론. ALPHA 는 A1(제목에 ` · `) · A2, BETA 는 B1 을 가진다."""
    ALPHA_BLOCKS = (block("A1", "가 · 나", "feature/a1", "src/a.py, src/shared.py, plugin.json")
                    + block("A2", "다", "feature/a2"))
    BETA_BLOCKS = block("B1", "라", "feature/b1", "src/shared.py, src/b.py, plugin.json")

    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)   # 프로세스 안에서 부르는 스크립트의 git 도 같은 환경을 탄다 — 끝나면 되돌린다
        patcher.start()
        self.addCleanup(patcher.stop)
        self.t = Path(tempfile.mkdtemp())
        self.o, self.w = self.t / "o.git", self.t / "w"
        init_bare(self.o)
        self.w = self.clone("w")
        self.g("checkout", "-q", "-B", "trunk")
        self.put({rm(ALPHA): roadmap_text("알파 — 로드맵", self.ALPHA_BLOCKS),
                  rm(BETA): roadmap_text("베타 — 로드맵", self.BETA_BLOCKS)})
        self.g("remote", "set-head", "origin", "--auto")

    def tearDown(self):
        shutil.rmtree(str(self.t), ignore_errors=True)

    def g(self, *args, repo=None, check=True) -> str:
        p = subprocess.run(["git", *args], cwd=str(repo or self.w), env=ENV, capture_output=True, encoding="utf-8")
        if check and p.returncode:
            raise AssertionError("git %s → %d: %s" % (" ".join(args), p.returncode, p.stderr))
        return p.stdout.strip()

    def rc(self, *args, repo=None) -> int:
        """종료 코드로만 답하는 git 명령(`merge-base --is-ancestor` 등)의 종료 코드. 출력으로 견주면 늘 빈 글이라 공허하다."""
        return subprocess.run(["git", *args], cwd=str(repo or self.w), env=ENV, capture_output=True).returncode

    def clone(self, label: str, *extra) -> Path:
        """원격의 클론 하나(다른 기계 흉내). 그 레포에만 git 이름을 준다."""
        d = self.t / label
        subprocess.run(["git", "clone", "-q", *extra, "file://%s" % self.o, str(d)], env=ENV, capture_output=True, check=True)
        for key, value in (("user.name", label), ("user.email", label + "@example.invalid"), ("commit.gpgsign", "false")):
            self.g("config", key, value, repo=d)
        info = d / ".git" / "info"
        info.mkdir(exist_ok=True)
        with open(str(info / "exclude"), "a", encoding="utf-8") as fh:   # `git add -A` 가 표지 · 기계 상태를 싣지 않게
            fh.write(STATE_DIR + "\n")
        if self.g("rev-parse", "--verify", "-q", "refs/remotes/origin/trunk", repo=d, check=False):
            self.g("remote", "set-head", "origin", "--auto", repo=d)
        return d

    def partial_clone(self, label: str) -> Path:
        """blob 없이 받은 클론(`--filter=blob:none`) — 체크아웃한 기본 브랜치의 blob 만 받고 나머지는 원격(promisor)에만 있다.
        이 클론에서 빠진 blob 을 읽는 git 은 GIT_NO_LAZY_FETCH 가 없으면 원격에서 받아 온다."""
        self.g("config", "uploadpack.allowFilter", "true", repo=self.o)
        return self.clone(label, "--filter=blob:none")

    @staticmethod
    def has_object(repo: Path, oid: str, fetch: bool = False) -> bool:
        """그 객체가 클론의 객체 저장소에 있는가. fetch 면 빠진 것을 원격에서 받아 와서라도 찾는다(양성 대조)."""
        env = ENV if fetch else dict(ENV, GIT_NO_LAZY_FETCH="1")
        return subprocess.run(["git", "cat-file", "-e", oid], cwd=str(repo), env=env, capture_output=True).returncode == 0

    def put(self, files: dict, repo=None, message: str = "files") -> None:
        """기본 브랜치에 파일을 커밋해 올린다."""
        repo = repo or self.w
        for rel, text in files.items():
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_text(text, encoding="utf-8")
        self.g("add", "-A", repo=repo)
        self.g("commit", "-qm", message, repo=repo)
        self.g("push", "-q", "origin", "trunk", repo=repo)

    def epic_branch(self, name: str, files: dict, push: bool = True) -> str:
        """trunk 에서 딴 에픽 브랜치에 파일을 커밋하고 trunk 로 돌아온다. 그 끝 커밋을 돌려준다."""
        self.g("checkout", "-q", "-b", name, "trunk")
        for rel, text in files.items():
            (self.w / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.w / rel).write_text(text, encoding="utf-8")
        self.g("add", "-A")
        self.g("commit", "-qm", "feat: " + name)
        if push:
            self.g("push", "-q", "origin", name)
        tip = self.g("rev-parse", "HEAD")
        self.g("checkout", "-q", "trunk")
        return tip

    def merge_epic(self, name: str) -> None:
        """에픽 브랜치를 머지 커밋으로 trunk 에 넣고 올린다(브랜치는 남긴다) — 상태 계산이 그 에픽을 「머지됨」 으로 센다."""
        self.g("merge", "-q", "--no-ff", "-m", "Merge pull request #7 from me/" + name, name)
        self.g("push", "-q", "origin", "trunk")

    def claim(self, name: str = ALPHA, session: str = SID, repo=None) -> Path:
        """그 로드맵의 지휘 표지를 잡는다. 기계 상태 폴더를 돌려준다."""
        d = cs.machine_dir(state_root(str(repo or self.w)), rm(name))
        self.assertEqual(cs.acquire(d, session), "acquired")
        return d

    def snap(self, repo=None) -> tuple:
        """작업 폴더의 지문 — HEAD · 가리키는 브랜치 · index 파일 · 상태 줄. 쓰기 앞뒤로 같아야 한다."""
        repo = repo or self.w
        index = Path(self.g("rev-parse", "--path-format=absolute", "--git-path", "index", repo=repo))
        return (self.g("rev-parse", "HEAD", repo=repo), self.g("symbolic-ref", "-q", "HEAD", repo=repo, check=False),
                hashlib.sha256(index.read_bytes()).hexdigest(), self.g("status", "--porcelain=v1", repo=repo))

    def refs(self, repo=None) -> str:
        return self.g("for-each-ref", "--format=%(refname) %(objectname)", repo=repo)


def copy_repo(src: Path, dst: Path) -> None:
    """src 폴더를 dst 로 복사하고, dst 바로 아래 클론마다 원격 주소의 src 머리를 dst 로 돌린 뒤 index 를 새로 읽힌다.
    원격 주소는 `file://` 꼴과 경로 꼴 둘 다 고친다. 파일의 수정 시각은 src 의 것이 그대로 실린다 —
    그 값에 기대는 케이스는 스스로 `os.utime` 을 건다."""
    shutil.copytree(str(src), str(dst), symlinks=True, dirs_exist_ok=True)
    head, new = str(src), str(dst)
    for clone in sorted(dst.iterdir()):
        if not (clone / ".git").is_dir():
            continue
        got = subprocess.run(["git", "config", "--get", "remote.origin.url"], cwd=str(clone), env=ENV,
                             capture_output=True, encoding="utf-8")
        if got.returncode not in (0, 1):   # 1 은 「그 키가 없다」
            raise subprocess.CalledProcessError(got.returncode, got.args, got.stdout, got.stderr)
        url = got.stdout.strip()
        if url:
            scheme = "file://" if url.startswith("file://") else ""
            path = url[len(scheme):]
            if path == head or path.startswith(head + "/"):
                subprocess.run(["git", "remote", "set-url", "origin", scheme + new + path[len(head):]],
                               cwd=str(clone), env=ENV, capture_output=True, check=True)
        subprocess.run(["git", "update-index", "-q", "--refresh"], cwd=str(clone), env=ENV, capture_output=True, check=True)


class StateRepoCopy(StateRepo):
    """StateRepo 를 클래스마다 한 번 견본으로 짓고(`build` 까지) 케이스마다 그 견본의 사본(copy_repo)을 받는다.
    견본을 짓는 동안 인스턴스에 더해진 속성은 사본에도 둔다 — 견본 폴더 아래 경로는 사본 폴더 아래로 바꾸고
    (링크를 푼 꼴로 적힌 경로는 링크를 푼 사본 폴더 아래로), 나머지는 깊은 복사한다. 사본 파일의 수정 시각은 견본을 지은 때다 — 그 값에 기대는 케이스는 스스로 `os.utime` 을 건다."""

    def build(self) -> None:
        """클래스 견본의 준비. 하위 클래스는 `super().build()` 를 먼저 부른다."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        cls.addClassCleanup(patcher.stop)
        maker = cls()
        before = set(vars(maker))
        StateRepo.setUp(maker)
        cls.addClassCleanup(shutil.rmtree, str(maker.t), True)
        try:
            maker.build()
        finally:
            maker.doCleanups()
        cls._tpl = maker.t
        cls._tpl_attrs = {k: v for k, v in vars(maker).items() if k not in before and k != "t"}

    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.t = Path(tempfile.mkdtemp())
        copy_repo(self._tpl, self.t)
        pairs = ((self._tpl, self.t), (self._tpl.resolve(), self.t.resolve()))
        for name, value in self._tpl_attrs.items():
            setattr(self, name, _carried(value, pairs))


def _carried(value, pairs):
    """견본 아래 Path 면 짝의 사본 아래로 옮긴 값, 아니면 깊은 복사."""
    if isinstance(value, Path):
        for old, new in pairs:
            if value == old or old in value.parents:
                return new / value.relative_to(old)
    return copy.deepcopy(value)

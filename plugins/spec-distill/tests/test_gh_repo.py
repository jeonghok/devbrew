#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gh_repo.py — origin URL 판독(호스트 · owner · repo)과 못 뽑는 URL 의 멈춤(R8 AC16).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_gh_repo.py
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import gh_repo  # noqa: E402

STOP = "origin URL 에서 호스트 · owner · repo 를 뽑지 못했다 — git remote get-url origin 을 확인한다"


class ParseOriginUrl(unittest.TestCase):
    SAME = (
        "https://github.com/me/r.git",
        "https://user@github.com/me/r.git",
        "https://github.com:443/me/r.git",
        "https://github.com/me/r",
        "ssh://git@github.com/me/r.git",
        "git@github.com:me/r.git",
        "https://github.com/me/r/",
    )

    def test_seven_forms_give_same_triple(self):
        for url in self.SAME:
            with self.subTest(url=url):
                self.assertEqual(gh_repo.parse_origin_url(url), ("github.com", "me", "r"))

    def test_ssh_port_and_case(self):
        self.assertEqual(gh_repo.parse_origin_url("ssh://git@GHE.Example.com:2222/o/r.git"),
                         ("ghe.example.com", "o", "r"))
        self.assertEqual(gh_repo.parse_origin_url("git@ghe.example.com:o/r.git\n"),
                         ("ghe.example.com", "o", "r"))

    def test_positive_control_other_owner(self):
        self.assertEqual(gh_repo.parse_origin_url("https://github.com/up/r"), ("github.com", "up", "r"))
        self.assertNotEqual(gh_repo.parse_origin_url("https://github.com/up/r"),
                            gh_repo.parse_origin_url("https://github.com/me/r"))

    def test_unparseable_urls_give_none(self):
        for url in ("file:///x", "/srv/git/r.git", "https://github.com/r", "", "../r.git",
                    "https://github.com/a/b/c", "https:///me/r", "file://host/o/r", "git://github.com/me/r"):
            with self.subTest(url=url):
                self.assertIsNone(gh_repo.parse_origin_url(url))


class GithubHosts(unittest.TestCase):
    """gh 에 넘길 호스트 — github.com 과 그 하위 도메인만 github.com 이다."""

    @classmethod
    def setUpClass(cls):
        cls.top = os.path.realpath(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.top, True)
        cls.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GH_CONFIG_DIR=cls.top)
        cls.env.pop("GIT_DIR", None)
        subprocess.run(["git", "init", "-q", cls.top], env=cls.env, check=True)

    def slug(self, url):
        subprocess.run(["git", "config", "remote.origin.url", url], cwd=self.top, env=self.env, check=True)
        with mock.patch.dict(os.environ, self.env, clear=True):
            return gh_repo.gh_slug(self.top)

    def test_https_github_subdomain_is_github_com(self):
        for url in ("https://www.github.com/o/r.git", "https://WWW.GitHub.com/o/r", "https://www.github.com:443/o/r.git",
                    "https://token@www.github.com/o/r.git", "https://gist.github.com/o/r", "https://ssh.github.com/o/r",
                    "http://www.github.com/o/r", "https://github.com/o/r", "ssh://git@ssh.github.com:443/o/r.git"):
            with self.subTest(url=url):
                self.assertEqual(self.slug(url), ("github.com", "o", "r"))

    def test_other_hosts_stay_themselves(self):   # 양의 짝
        for url, host in (("https://github.com.example.org/o/r", "github.com.example.org"),
                          ("https://www.github.com.example.org/o/r", "www.github.com.example.org"),
                          ("https://evilgithub.com/o/r", "evilgithub.com"),
                          ("https://github.com@evil.org/o/r", "evil.org"),
                          ("https://www.github.com:x@evil.org/o/r", "evil.org"),
                          ("https://github-com.example.org/o/r", "github-com.example.org"),
                          ("https://GHE.example.com:8443/o/r", "ghe.example.com")):
            with self.subTest(url=url):
                self.assertEqual(self.slug(url), (host, "o", "r"))

    def test_host_with_other_characters_stops(self):   # 실제로 닿는 호스트가 `.github.com` 앞에서 끝나는 주소
        for url in ("https://evil.org?.github.com/o/r", "https://evil.org#.github.com/o/r", "https://evil.org\\.github.com/o/r",
                    "https://evil.org%2f.github.com/o/r", "https://-x.github.com/o/r", "git@evil.org?.github.com:o/r"):
            with self.subTest(url=url):
                with self.assertRaises(gh_repo.GhStop) as cm:
                    self.slug(url)
                self.assertEqual(str(cm.exception), STOP)

    def test_hash_or_question_mark_before_the_first_slash_stops(self):   # https 주소는 거기서 호스트가 끝난다. ssh 주소도 같은 꼴은 읽지 않는다
        for url in ("https://evil.org#@github.com/o/r", "https://evil.org?@github.com/o/r", "ssh://evil.org#@github.com/o/r",
                    "ssh://evil.org?@github.com/o/r", "https://github.com#/o/r", "https://github.com?/o/r",
                    "https://user:pa#ss@github.com/o/r"):
            with self.subTest(url=url):
                self.assertIsNone(gh_repo.parse_origin_url(url))   # gh 를 부르지 않는 origin_slug 도 이 답을 쓴다
                with self.assertRaises(gh_repo.GhStop) as cm:
                    self.slug(url)
                self.assertEqual(str(cm.exception), STOP)          # 주소(그 안의 비밀값)를 싣지 않는다

    def test_ssh_front_outside_the_allowed_shape_stops(self):
        for url in ("ssh://evil.org%2f@github.com/o/r", "ssh://evil.org%2F@github.com/o/r", "ssh://evil.org%3a22%2f@github.com/o/r",
                    "ssh://[evil.org]@github.com/o/r", "ssh://git@[evil.org]@github.com/o/r", "[evil.org]@github.com:o/r",
                    "git@[evil.org]@github.com:o/r",                                     # 여기까지는 git 이 evil.org 로 간다
                    "ssh://git:pw@github.com/o/r", "ssh://git@github.com:22x/o/r", "ssh://-x@github.com/o/r",
                    "ssh://@github.com/o/r", "-x@github.com:o/r"):
            with self.subTest(url=url):
                self.assertIsNone(gh_repo.parse_origin_url(url))
                with self.assertRaises(gh_repo.GhStop) as cm:
                    self.slug(url)
                self.assertEqual(str(cm.exception), STOP)

    def test_credentials_without_hash_or_question_mark_are_read(self):   # 양의 짝
        for url in ("https://user:p%23@github.com/o/r", "https://x-access-token:abc@github.com/o/r", "git@github.com:o/r"):
            with self.subTest(url=url):
                self.assertEqual(self.slug(url), ("github.com", "o", "r"))

    def test_ssh_front_of_the_allowed_shape_is_read(self):   # 양의 짝
        for url in ("git@github.com:o/r", "github.com:o/r", "org-123@github.com:o/r", "ssh://git@github.com:22/o/r",
                    "ssh://github.com/o/r", "ssh://a.b_c-1@GitHub.com/o/r.git"):
            with self.subTest(url=url):
                self.assertEqual(self.slug(url), ("github.com", "o", "r"))

    def test_pr_url_with_the_same_subdomain_is_this_repo(self):
        self.slug("https://www.github.com/o/r.git")
        with mock.patch.dict(os.environ, self.env, clear=True):
            for host in ("www.github.com", "github.com"):
                self.assertEqual(gh_repo.origin_pr_number(self.top, "https://%s/o/r/pull/3" % host), 3, host)
            for host in ("github.com.example.org", "evilgithub.com", "evil.org?.github.com", "evil.org@github.com"):
                with self.assertRaises(gh_repo.GhStop, msg=host):
                    gh_repo.origin_pr_number(self.top, "https://%s/o/r/pull/3" % host)


class EnvNotices(unittest.TestCase):
    def test_notices_name_and_value(self):
        env = {"GH_REPO": "up/r", "GH_HOST": "ghe.example.com", "PATH": "/x"}
        self.assertEqual(gh_repo.env_notices(env), [
            "GH_REPO 이 설정돼 있다(up/r) — devbrew 는 -R 로 origin 을 명시해 쓴다",
            "GH_HOST 이 설정돼 있다(ghe.example.com) — devbrew 는 -R 로 origin 을 명시해 쓴다",
        ])

    def test_no_notice_when_unset_or_empty(self):
        self.assertEqual(gh_repo.env_notices({"GH_REPO": "", "PATH": "/x"}), [])


class StderrKinds(unittest.TestCase):
    def test_auth(self):
        for err in ("To get started with GitHub CLI, please run:  gh auth login",
                    "You are not logged into any GitHub hosts.",
                    "HTTP 401: authentication required"):
            with self.subTest(err=err):
                self.assertEqual(gh_repo.stop_for(4, err, "github.com", "github.com/me/r"),
                                 "gh 인증이 안 됐다 — gh auth login --hostname github.com 를 돈다")

    def test_repository_not_resolved(self):
        for err in ("GraphQL: Could not resolve to a Repository with the name 'o/r'. (repository)",
                    "graphql: could not resolve to a repository with the name 'o/r'.",
                    "GraphQL: No such type PullRequest, so it can't be a fragment condition (fragment pr)",
                    "graphql: no such type pullrequest"):
            with self.subTest(err=err):
                self.assertEqual(gh_repo.stop_for(1, err, "github.com", "github.com/o/r"),
                                 "gh 가 origin(github.com/o/r)을 다루지 못한다 — devbrew 는 origin 이 GitHub 인 레포만 "
                                 "지원한다(비공개 레포면 접근 권한도 확인한다)")

    def test_other_not_found_is_not_repository_resolution(self):
        for err in ("gh: Not Found (HTTP 404)",
                    "HTTP 404: Not Found (https://gitlab.com/api/graphql)",
                    "error connecting to ghe.example.com",
                    "could not resolve host: ghe.example.com"):
            with self.subTest(err=err):
                self.assertEqual(gh_repo.stop_for(1, err, "github.com", "github.com/o/r"),
                                 "gh 실패(rc 1): " + err)

    def test_other(self):
        self.assertEqual(gh_repo.stop_for(2, "\nboom here\nsecond", "github.com", "github.com/me/r"),
                         "gh 실패(rc 2): boom here")


class PrView(unittest.TestCase):
    def test_pr_view_args(self):
        with mock.patch.object(gh_repo, "gh_json", return_value={k: None for k in gh_repo.PR_FIELDS}) as m:
            gh_repo.pr_view("/x", 12)
        self.assertEqual(m.call_args[0][1], ["pr", "view", "12", "--json",
                                             "number,state,headRefName,headRefOid,isCrossRepository,"
                                             "baseRefName,mergeCommit"])

    def test_pr_view_shape_error(self):
        for bad in ([], {"number": 12}):
            with self.subTest(bad=bad), mock.patch.object(gh_repo, "gh_json", return_value=bad):
                with self.assertRaises(gh_repo.GhStop) as cm:
                    gh_repo.pr_view("/x", 12)
                self.assertIn("PR #12", str(cm.exception))


class ParsePrRef(unittest.TestCase):
    def test_parse_pr_ref_forms(self):
        for t in ("12", "#12", " 12\n"):
            self.assertEqual(gh_repo.parse_pr_ref(t), (12, None), t)
        self.assertEqual(gh_repo.parse_pr_ref("https://github.com/Me/r/pull/12/\n"),
                         (12, ("github.com", "Me", "r")))
        self.assertEqual(gh_repo.parse_pr_ref("http://GHE.example/o/r/pull/3"), (3, ("ghe.example", "o", "r")))
        for t in ("#", "0", "12abc", "", "https://github.com/o/r/issues/3", "https://github.com/o/r/pull/3/files"):
            self.assertIsNone(gh_repo.parse_pr_ref(t), t)


if __name__ == "__main__":
    unittest.main()

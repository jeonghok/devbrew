#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""리더 자리 — 상태 브랜치의 규칙 사본 · 남의 고침 판정 · 규칙을 읽을 끝.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_leader_seat.py
"""
from __future__ import annotations

import contextlib
import datetime
import io
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import ALPHA, OTHER, ROADMAPS, SCRIPTS, SID, StateRepoCopy, rm, roadmap_text  # noqa: E402
sys.path.insert(0, str(SCRIPTS))  # 준비 모듈이 캐시에서 나오면 그쪽 insert 는 다시 돌지 않는다
import conductor_branch as CB  # noqa: E402
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import conductor_status as CST  # noqa: E402
import leader_seat as LS  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_status as RS  # noqa: E402
import team_layout as TL  # noqa: E402
import team_status as TS  # noqa: E402
from state_path import state_root  # noqa: E402

RULE_DOC = repo_defaults.BRANCH_RULE_FILE   # 레포 브랜치 규칙 문서
TEAM_RULE = "- [하나] 고친 곳엔 테스트 먼저 · 조건: 역할=worker · 출처: a · 확인: b"
SPEC = "refs/heads/conductor/%s:refs/remotes/origin/conductor/%s" % (ALPHA, ALPHA)


class TeamRepo(StateRepoCopy):
    """ALPHA 를 team 형식(머리말 layout: team)으로 다시 쓰고 기본 브랜치에 규칙 파일 한 줄을 둔다.
    상태 계산을 거치지 않는 함수(leader_seat · team_status 의 남의 고침 판정)만 이 픽스처로 잰다."""
    def build(self):
        super().build()
        self.team = TL.Team(ROADMAPS, ALPHA)
        head = roadmap_text("알파 — 로드맵", self.ALPHA_BLOCKS).replace("type: roadmap\n", "type: roadmap\nlayout: team\n", 1)
        self.put({rm(ALPHA): head, self.team.rules: TEAM_RULE + "\n"})
        self.claim()
        CB.ensure(str(self.w), rm(ALPHA), SID)

    def rows(self, repo=None):
        return cs.load(cs.machine_path(state_root(str(repo or self.w)), rm(ALPHA)), rm(ALPHA))[cs.TRUST]

    def write(self, files, repo=None, session=SID):
        return CB.write(str(repo or self.w), rm(ALPHA), session, lambda b: files, "시험")

    def tip(self, repo=None):
        return CB.seen_tip(str(repo or self.w), ALPHA)[0]

    def foreign_edit(self, label="other", files=None, fetch=True, session=OTHER):
        """둘째 클론이 상태 브랜치에 남의 고침을 올리고 첫 클론이 받아 온다(`fetch=False` 면 원격에만 둔다).
        다른 기계의 커밋이라 이 프로세스가 만든 커밋(`CB.made_here`)에 들지 않게 한다.
        부를 때마다 다른 클론 이름 · 다른 글을 준다."""
        other = self.clone(label)
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        self.g("update-ref", "refs/heads/conductor/" + ALPHA, "refs/remotes/origin/conductor/" + ALPHA, repo=other)
        self.claim(repo=other, session=session)
        files = files or {self.team.rules: TEAM_RULE + "\n- [남] %s · 조건: 역할=worker · 출처: a · 확인: b\n" % label}
        with mock.patch.object(CB, "_MADE", set()):
            commit = self.write(files, repo=other, session=session).commit
        if fetch:
            self.g("fetch", "-q", "origin", SPEC)
        return commit

    @contextlib.contextmanager
    def unreadable_rules(self, commit, path=None):
        """그 커밋의 규칙 파일(또는 `path`) blob 을 잠시 치운다 — git 이 실제로 읽지 못한다(파일이 없는 것과 다르다)."""
        oid = self.g("rev-parse", "%s:%s" % (commit, path or self.team.rules))
        blob = self.w / ".git" / "objects" / oid[:2] / oid[2:]
        away = blob.with_name(blob.name + ".away")
        blob.rename(away)
        try:
            self.assertNotEqual(self.rc("cat-file", "blob", oid), 0)   # 양성 대조 — 다른 자리에서 읽히지 않는다
            yield
        finally:
            away.rename(blob)

    def ls(self, *args, root=None):
        """명령줄로 conductor_branch.py 를 부른다 — (종료 코드, 표준 출력 + 표준 오류). `root` 를 주면 그 폴더를 `--root` 와 cwd 로 준다."""
        p = subprocess.run([sys.executable, str(SCRIPTS / "conductor_branch.py"), "--root", str(root or self.w), *args],
                           capture_output=True, encoding="utf-8", cwd=str(root) if root else None)
        return p.returncode, p.stdout + p.stderr


class RulesTip(TeamRepo):   # R3 AC15 · AC21 · AC14
    def tip_of(self, on=True, rows="load"):
        return TS.rules_tip(RS.Git(str(self.w)), self.team, on, self.rows() if rows == "load" else rows)

    def test_no_copy_means_default(self):
        self.assertEqual(self.tip_of(), (None, []))

    def test_own_copy_is_read(self):
        res = self.write({self.team.rules: TEAM_RULE + "\n- [둘] 새 줄 · 조건: 역할=worker · 출처: a · 확인: b\n"})
        self.assertEqual(self.tip_of(), (res.commit, []))
        self.assertEqual(TL.leader_ref("refs/remotes/origin/HEAD", res.commit), res.commit)

    def test_off_means_default_even_with_a_copy(self):   # AC14
        self.write({self.team.rules: "- 사본\n"})
        self.assertEqual(self.tip_of(on=False), (None, []))

    def test_foreign_copy_is_not_read_until_confirmed(self):   # AC21 — 남의 고침
        self.foreign_edit()
        tip, notes = self.tip_of()
        self.assertIsNone(tip)
        self.assertEqual(notes, ["확인되지 않은 남의 고침 1 — 규칙은 기본 브랜치의 글을 읽는다"])

    def test_foreign_copy_is_counted_from_a_subfolder(self):   # 경로 인자는 레포 뿌리 기준이다 — cwd 가 하위 폴더여도 같다
        self.foreign_edit()
        got = TS.rules_tip(RS.Git(str(self.w / ROADMAPS)), self.team, True, self.rows())
        self.assertEqual(got, (None, ["확인되지 않은 남의 고침 1 — 규칙은 기본 브랜치의 글을 읽는다"]))

    def test_literal_pathspec_env_does_not_hide_the_foreign_copy(self):   # GIT_LITERAL_PATHSPECS 가 `:(top,literal)` 을 글자로 읽게 하지 않는다
        self.foreign_edit()
        with mock.patch.dict(os.environ, {"GIT_LITERAL_PATHSPECS": "1"}):
            got = TS.rules_tip(RS.Git(str(self.w / ROADMAPS)), self.team, True, self.rows())
        self.assertEqual(got, (None, ["확인되지 않은 남의 고침 1 — 규칙은 기본 브랜치의 글을 읽는다"]))

    def test_tip_rolled_back_behind_the_confirmed_end_is_unmeasured(self):   # 확인 끝의 조상으로 되돌아간 끝을 믿지 않는다
        fa = self.foreign_edit("a")   # 남이 줄을 더한다
        fb = self.foreign_edit("b", {self.team.rules: TEAM_RULE + "\n"})   # 남이 그 줄을 뺀다 — 끝 상태는 깨끗하다
        LS.confirm(str(self.w), rm(ALPHA), SID, fb)
        self.assertEqual(self.tip_of(), (fb, []))   # 양성 대조 — 확인한 끝은 읽는다
        self.g("push", "-q", "--force", "origin", "%s:refs/heads/conductor/%s" % (fa, ALPHA), repo=self.t / "a")
        self.g("fetch", "-q", "origin", "+" + SPEC)
        self.assertEqual(self.tip(), fa)   # 양성 대조 — 읽을 끝이 확인 끝의 조상으로 갔다(로컬 ref 는 더 뒤다)
        self.assertEqual(self.tip_of(), (None, [LS.FOREIGN_UNMEASURED + TS.READ_DEFAULT_RULES]))

    def test_unreadable_machine_state_closes(self):   # I11 — 한 뜻: 재지 못함
        self.write({self.team.rules: "- 사본\n"})
        tip, notes = self.tip_of(rows=None)
        self.assertIsNone(tip)
        self.assertEqual(notes, ["남의 고침을 재지 못했다 — 규칙은 기본 브랜치의 글을 읽는다"])


class Foreign(TeamRepo):
    def trust(self):
        return TS.trust_of(self.rows())

    def test_only_the_named_paths_count(self):   # 남이 STATUS 만 바꾼 커밋은 세지 않는다
        git = RS.Git(str(self.w))
        fake = self.foreign_edit("o1", {self.team.status: "x\n"})
        self.assertEqual(TS.foreign_commits(git, self.tip(), self.trust(), TS.rules_paths(self.team)), [])
        moved = self.foreign_edit("o2")
        got = TS.foreign_commits(git, self.tip(), self.trust(), TS.rules_paths(self.team))
        self.assertEqual(got, [(moved, (self.team.rules,))])
        self.assertNotIn(fake, [c for c, _p in got])

    def test_own_commits_are_not_foreign(self):
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        self.assertEqual(TS.foreign_commits(RS.Git(str(self.w)), mine, self.trust(), TS.rules_paths(self.team)), [])

    def test_own_and_foreign_partition_the_edits_since(self):   # AC5 — 둘은 겹치지 않고 합치면 `edits_since`
        git, paths = RS.Git(str(self.w)), TS.rules_paths(self.team)
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        theirs = self.foreign_edit("o3", {self.team.rules: "- 남의 줄\n"})
        all_ = TS.edits_since(git, self.tip(), self.trust(), paths)
        own, foreign = TS.own_commits(git, self.tip(), self.trust(), paths), TS.foreign_commits(git, self.tip(), self.trust(), paths)
        self.assertEqual([c for c, _p in all_], [mine, theirs])   # 양성 대조 — 둘 다 있다
        self.assertEqual([c for c, _p in own], [mine])
        self.assertEqual([c for c, _p in foreign], [theirs])
        self.assertEqual(sorted(own + foreign), sorted(all_))
        self.assertIsNone(TS.own_commits(git, "f" * 40, self.trust(), paths))

    def test_git_failure_or_missing_base_is_none_not_empty(self):
        git = RS.Git(str(self.w))
        self.assertIsNone(TS.foreign_commits(git, "f" * 40, self.trust(), TS.rules_paths(self.team)))
        self.assertIsNone(TS.foreign_commits(git, self.tip(), ("e" * 40, frozenset()), TS.rules_paths(self.team)))

    def test_foreign_merge_back_to_an_old_copy_is_not_hidden(self):   # I2 — 경로 한정 log 의 이력 단순화가 숨기는 머지
        old = self.write({self.team.rules: "- 옛 줄\n"}).commit
        self.write({self.team.rules: "- 새 줄\n"})
        mine = self.write({self.team.status: "s\n"}).commit
        other = self.clone("merger")   # 남의 기계 흉내: old 위에 규칙을 건드리지 않는 커밋 B, 그리고 머지 M(mine, B) 의 규칙 = 옛 줄
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        b_tree = self.g("rev-parse", old + "^{tree}", repo=other)
        b = self.g("commit-tree", b_tree, "-p", old, "-m", "B", repo=other)
        m_tree = self.g("rev-parse", old + "^{tree}", repo=other)   # 규칙 = 옛 줄 · STATUS 는 없어도 된다 — 숨김은 규칙 경로에서 일어난다
        m = self.g("commit-tree", m_tree, "-p", mine, "-p", b, "-m", "M", repo=other)
        self.g("push", "-q", "origin", "%s:refs/heads/conductor/%s" % (m, ALPHA), repo=other)
        self.g("fetch", "-q", "origin", SPEC)
        git = RS.Git(str(self.w))
        hidden = git.run("log", "--format=%H", "%s..%s" % (mine, m), "--", self.team.rules)[1].split()
        self.assertEqual(hidden, [])   # 양성 대조 — 기본 이력 단순화는 정말 숨긴다(고치기 전의 꼴은 0 으로 읽힌다)
        self.assertIsNone(TS.foreign_commits(git, m, self.trust(), TS.rules_paths(self.team)))   # 닫는 쪽
        self.assertIsNone(TS.rules_tip(git, self.team, True, self.rows())[0])

    def test_columns_match_the_machine_state(self):   # M30 — 붉어지는 변이: 한쪽 글자를 바꾼다
        self.assertEqual((TS.TRUST_WHY, TS.TRUST_COLUMNS), (cs.TRUST_WHY, cs.COLUMNS[cs.TRUST]))
        self.assertEqual(TS.pending_paths(self.team), [self.team.path(CB.PENDING_FILE)])


NEW = "- [둘] 새 줄 · 조건: 역할=worker · 출처: a · 확인: b"


class RulesEdit(TeamRepo):   # R3 AC17 · AC21
    def copy(self):
        return CB.read(str(self.w), self.tip(), self.team.rules)

    def base_line(self):
        return CB.read(str(self.w), self.tip(), self.team.path(LS.RULES_BASE_FILE))

    def test_first_edit_makes_the_copy_from_the_default_branch_and_records_the_base(self):
        main = self.g("rev-parse", "origin/trunk")
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(self.copy(), TEAM_RULE + "\n" + NEW + "\n")
        self.assertEqual(self.base_line(), LS.BASE_HEAD + main + "\n")

    def test_drop_then_reset(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        LS.rules_edit(str(self.w), rm(ALPHA), SID, drop=TEAM_RULE)
        self.assertEqual(self.copy(), NEW + "\n")
        LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNone(self.copy())
        self.assertIsNone(self.base_line())

    def test_unreadable_rules_are_not_edited_as_empty(self):   # 3 — 빈 규칙에서 시작하면 있던 규칙을 지운다
        third = "- [셋] 또 한 줄 · 조건: 역할=worker · 출처: a · 확인: b"
        for where, line in (("기본 브랜치", NEW), ("사본", third)):   # 첫 사본을 만들 때 · 있는 사본을 고칠 때
            with self.subTest(where=where):
                before, text = self.tip(), self.copy()
                with self.unreadable_rules("origin/trunk" if text is None else before):
                    for kw in ({"add": line}, {"drop": TEAM_RULE}):
                        with self.assertRaises(CB.BranchError) as cm:
                            LS.rules_edit(str(self.w), rm(ALPHA), SID, **kw)
                        self.assertEqual(cm.exception.rc, 3, kw)
                self.assertEqual((self.tip(), self.copy()), (before, text))
                LS.rules_edit(str(self.w), rm(ALPHA), SID, add=line)   # 양성 대조 — 읽히면 있던 줄 뒤에 더한다
                self.assertEqual(self.copy(), (text or TEAM_RULE + "\n") + line + "\n")

    def test_refuses_bad_or_pointless_lines(self):   # 2 — 아무것도 쓰지 않는다
        before = self.tip()
        for kw in ({"add": "- 태그 없는 줄"}, {"add": TEAM_RULE}, {"drop": NEW}):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_edit(str(self.w), rm(ALPHA), SID, **kw)
            self.assertEqual(cm.exception.rc, 2, kw)
        self.assertEqual(self.tip(), before)

    def test_command_line_keeps_the_codes(self):   # B2 — 명령줄의 종료 코드와 마지막 줄
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", SID, "--line", "- 태그 없는 줄")
        self.assertEqual(rc, 2, out)
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", OTHER, "--line", NEW)
        self.assertEqual(rc, 5, out)
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual(rc, 0, out)

    def test_refuses_a_line_that_would_split(self):   # 2 — 줄 하나는 한 줄이다(줄바꿈 · 제어 글자를 받지 않는다)
        before = self.tip()
        for line in (NEW + "\n" + TEAM_RULE, NEW + "\r", NEW + " x"):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_edit(str(self.w), rm(ALPHA), SID, add=line)
            self.assertEqual(cm.exception.rc, 2, repr(line))
        self.assertEqual(self.tip(), before)

    def test_reset_without_a_copy_writes_nothing(self):
        before = self.tip()
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertEqual((res.commit, res.notes[-1:]), (None, (LS.NO_COPY,)))
        self.assertEqual(self.tip(), before)

    def test_command_line_drop_and_reset(self):   # B2 — 하위 명령마다 종료 코드와 마지막 줄
        rc, out = self.ls("rules-drop", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual(rc, 2, out)
        rc, out = self.ls("rules-reset", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (0, ["[spec-distill] " + LS.NO_COPY]), out)
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual(rc, 0, out)
        rc, out = self.ls("rules-drop", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual((rc, self.copy()), (0, TEAM_RULE + "\n"), out)
        rc, out = self.ls("rules-reset", "--roadmap", rm(ALPHA), "--session", OTHER)
        self.assertEqual(rc, 5, out)
        rc, out = self.ls("rules-reset", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, self.copy()), (0, None), out)


    def test_command_line_reset_from_a_subfolder_drops_the_copy(self):   # --root 가 하위 폴더여도 경로는 레포 뿌리 기준
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertIsNotNone(self.copy())   # 양성 대조
        rc, out = self.ls("rules-reset", "--roadmap", rm(ALPHA), "--session", SID, root=self.w / "docs")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(LS.NO_COPY, out)
        self.assertEqual((self.copy(), self.base_line()), (None, None))

    def test_crlf_default_rules_compare_without_the_cr(self):   # 기본 브랜치 규칙이 CRLF 여도 줄 대조는 같다 — 다른 줄은 바이트 그대로 둔다
        self.put({self.team.rules: TEAM_RULE + "\r\n"})
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_edit(str(self.w), rm(ALPHA), SID, add=TEAM_RULE)
        self.assertEqual(cm.exception.rc, 2)   # 이미 있는 줄
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(self.copy(), TEAM_RULE + "\r\n" + NEW + "\r\n")
        LS.rules_edit(str(self.w), rm(ALPHA), SID, drop=TEAM_RULE)
        self.assertEqual(self.copy(), NEW + "\r\n")

    def test_marker_comes_before_the_off_switch(self):   # F14 — 표지(5) → 쓸 수 있는지 → 팀 차례 · 붉어지는 변이: 꺼짐을 먼저 본다
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_edit(str(self.w), rm(ALPHA), OTHER, add=NEW)
        self.assertEqual(cm.exception.rc, 5)
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)   # 양성 대조 — 표지를 쥔 세션은 꺼짐을 알리고 넘어간다
        self.assertEqual((res.commit, res.notes), (None, (CB.OFF_NOTE,)))

    def test_reset_of_an_own_copy_does_not_confirm(self):   # 남의 규칙 고침이 없으면 확인한 끝을 옮기지 않는다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNotNone(res.commit)
        self.assertNotIn(LS.RESET_DONE, res.notes)
        self.assertNotIn(cs.TRUST_WHY[0], [r["까닭"] for r in self.rows()])

class RulesEditForeign(TeamRepo):   # R3 AC21 · M36 — 남의 고침은 읽을 끝에서 재고, 쓰기는 받아 온 끝 위에서 한다
    def copy(self):
        return CB.read(str(self.w), self.tip(), self.team.rules)

    def local(self):
        return self.g("rev-parse", "refs/heads/conductor/" + ALPHA)

    def test_foreign_rules_edit_refuses_add_and_drop(self):   # 붉어지는 변이: 검사가 로컬 끝을 읽는다
        self.foreign_edit()
        before, text = self.tip(), self.copy()
        self.assertNotEqual(self.local(), before)   # 양성 대조 — 남의 끝은 받아 오기만 했다(로컬 ref 는 뒤다)
        for kw in ({"add": NEW}, {"drop": TEAM_RULE}):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_edit(str(self.w), rm(ALPHA), SID, **kw)
            self.assertEqual((cm.exception.rc, str(cm.exception)), (1, LS.FOREIGN % 1 + LS.REFUSE_TAIL), kw)
        self.assertEqual((self.tip(), self.copy()), (before, text))
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (1, ["[spec-distill] " + LS.FOREIGN % 1 + LS.REFUSE_TAIL]), out)

    def test_refused_remake_writes_nothing(self):   # 다시 만들 때의 2 도 아무것도 쓰지 않는다 · 다음 sync 가 사본을 두 배로 만들지 않는다
        copy = TEAM_RULE + "\n" + NEW + "\n"
        theirs = self.foreign_edit("race", {self.team.rules: copy}, fetch=False)   # 원격에만 있다 — 첫 쓰기는 보지 못한다
        before, rows = self.local(), self.rows()
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(cm.exception.rc, 2)
        self.assertEqual(self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA), theirs)   # 양성 대조 — 다시 만들기까지 갔다
        self.assertEqual((self.local(), self.rows()), (before, rows))
        CST.sync(str(self.w), rm(ALPHA), SID)
        self.assertEqual(self.copy(), copy)

    def test_unmeasured_refuses_add(self):   # I11 — 기계 상태를 읽지 못하면 재지 못했다로 닫는다
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        keep = path.with_name("kept.md")
        os.replace(str(path), str(keep))
        os.symlink(str(keep), str(path))   # 링크인 기계 상태는 읽지 않는다
        before = self.tip()
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual((cm.exception.rc, str(cm.exception)), (1, LS.FOREIGN_UNMEASURED + LS.REFUSE_TAIL))
        self.assertEqual(self.tip(), before)

    def test_add_builds_on_the_fetched_tip(self):   # F3 — 받아 온 끝(남이 STATUS 만 고침) 위에서 쓴다 · 붉어지는 변이: 앞당기기를 뺀다
        self.foreign_edit("o1", {self.team.status: "x\n"})
        seen = self.tip()
        self.assertNotEqual(self.local(), seen)   # 양성 대조 — 로컬 ref 는 뒤다
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual((res.pushed, res.onto), (True, None))   # 다시 만들지 않았다
        self.assertEqual(self.g("rev-parse", res.commit + "^"), seen)
        self.assertEqual(res.made, (res.commit,))

    def test_reset_after_fetch_drops_the_foreign_copy_and_confirms(self):   # M36 (가) · F3 — 붉어지는 변이: 앞당기기를 뺀다
        self.foreign_edit()   # 남이 사본을 만들었다 — 받아 오기만 했다
        self.assertIsNotNone(self.copy())
        self.assertIsNone(CB.read(str(self.w), self.local(), self.team.rules))   # 양성 대조 — 로컬 끝에는 사본이 없다
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNotNone(res.commit)
        self.assertEqual((self.tip(), self.copy()), (res.commit, None))
        self.assertEqual(res.notes[-1], LS.RESET_DONE)
        self.assertEqual(TS.trust_of(self.rows()), (res.commit, frozenset()))
        self.assertEqual([r["까닭"] for r in self.rows()], [cs.TRUST_WHY[0]])   # 한 줄로 둔다
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows()), (None, []))

    def test_reset_keeps_the_confirmed_end_while_pending_has_foreign_edits(self):   # 붉어지는 변이: 대기 줄 쪽을 보지 않는다
        self.foreign_edit("o1")
        self.foreign_edit("o2", {self.team.path(CB.PENDING_FILE): "- 남의 대기 줄\n"})
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNotNone(res.commit)
        self.assertIsNone(self.copy())
        self.assertEqual(res.notes[-1], LS.RESET_PENDING_LEFT)
        self.assertIsNone(TS.trust_of(self.rows())[0])
        self.assertNotIn(cs.TRUST_WHY[0], [r["까닭"] for r in self.rows()])

    def test_diverged_reset_refuses_without_writing(self):   # 갈라진 상태 브랜치 — 사본이 원격에만 있어도 「없다」 고 넘어가지 않는다
        self.foreign_edit()   # 남의 사본을 받아 왔다
        local = self.local()
        mine = self.g("commit-tree", self.g("rev-parse", local + "^{tree}"), "-p", local, "-m", "올리지 못한 내 커밋")
        self.g("update-ref", "refs/heads/conductor/" + ALPHA, mine, local)
        seen, split = CB.seen_tip(str(self.w), ALPHA)
        self.assertEqual((seen, bool(split)), (None, True))   # 양성 대조 — 정말 갈라졌다
        remote = self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA)
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertEqual((cm.exception.rc, str(cm.exception)), (1, "%s — %s" % (LS.FOREIGN_UNMEASURED, CB.visible(split)) + LS.SYNC_FIRST))
        self.assertEqual((self.local(), self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA)), (mine, remote))
        self.assertIsNotNone(CB.read(str(self.w), remote, self.team.rules))
        self.assertEqual(self.g("ls-remote", str(self.o), "refs/heads/conductor/" + ALPHA).split()[0], remote)

    def test_reset_with_an_unmeasured_pending_side_says_unmeasured(self):   # I11 — 재지 못함은 「남아 있다」 가 아니다
        old = self.write({self.team.rules: "- 옛 줄\n"}).commit
        mine = self.write({self.team.status: "s\n"}).commit
        other = self.clone("merger")   # 남의 머지 커밋 — 남의 고침 판정이 두 쪽 모두 None 이 된다
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        tree = self.g("rev-parse", old + "^{tree}", repo=other)
        b = self.g("commit-tree", tree, "-p", old, "-m", "B", repo=other)
        m = self.g("commit-tree", tree, "-p", mine, "-p", b, "-m", "M", repo=other)
        self.g("push", "-q", "origin", "%s:refs/heads/conductor/%s" % (m, ALPHA), repo=other)
        self.g("fetch", "-q", "origin", SPEC)
        self.assertIsNone(LS.foreign(str(self.w), rm(ALPHA), m, TS.pending_paths(self.team)))   # 양성 대조
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNotNone(res.commit)
        self.assertIsNone(self.copy())
        self.assertEqual(res.notes[-1], LS.RESET_PENDING_UNMEASURED)
        self.assertTrue(res.notes[-1].startswith(LS.FOREIGN_UNMEASURED))
        self.assertNotIn(LS.RESET_PENDING_LEFT, res.notes)
        self.assertNotIn(cs.TRUST_WHY[0], [r["까닭"] for r in self.rows()])

    def test_moving_onto_the_fetched_tip_tells_elsewhere(self):   # AC3 — 앞당긴 끝은 다른 곳이 쓴 것이다 · 붉어지는 변이: 알림을 뺀다
        self.foreign_edit("o1", {self.team.status: "x\n"})
        seen = self.tip()
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(res.notes, (CB.ELSEWHERE % (seen[:8], CB._commit_stamp(str(self.w), seen)),))
        self.assertEqual(res.made, (res.commit,))   # 앞당긴 끝은 「씀」 이 아니다(B3)
        self.assertNotIn(seen, [r["끝"] for r in self.rows()])
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, drop=NEW)   # 양성 대조 — 로컬이 이미 읽을 끝이면 알리지 않는다
        self.assertEqual(res.notes, ())

    def test_reset_onto_the_fetched_tip_tells_elsewhere(self):
        self.foreign_edit()
        seen = self.tip()
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertEqual(res.notes[0], CB.ELSEWHERE % (seen[:8], CB._commit_stamp(str(self.w), seen)))
        self.assertEqual(res.notes[-1], LS.RESET_DONE)

    def test_glyphs_are_the_read_side_constants(self):   # F9 — 다시 치지 않는다
        self.assertEqual((LS.FOREIGN, LS.FOREIGN_UNMEASURED, LS.RULES_BASE_FILE), (TS.FOREIGN, TS.FOREIGN_UNMEASURED, TS.RULES_BASE_FILE))


class RulesBranch(TeamRepo):   # R3 AC17
    def test_one_commit_one_file_from_the_default_branch(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        main = self.g("rev-parse", "origin/trunk")
        before = self.snap()
        commit = LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
        self.assertEqual(self.g("rev-parse", "refs/heads/chore/alpha-rules"), commit)
        self.assertEqual(self.g("rev-parse", commit + "^"), main)
        self.assertEqual(self.g("diff-tree", "--no-commit-id", "--name-only", "-r", commit), self.team.rules)
        self.assertEqual(self.g("show", "%s:%s" % (commit, self.team.rules)), TEAM_RULE + "\n" + NEW)
        self.assertEqual(self.snap(), before)   # 작업 폴더를 건드리지 않는다

    def test_diverged_default_refuses_with_the_difference(self):   # 1 · 브랜치를 만들지 않는다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.put({self.team.rules: "- [다른] 다른 손 · 조건: 역할=worker · 출처: a · 확인: b\n"})
        self.assertEqual(LS.rules_state(str(self.w), rm(ALPHA), self.tip()).verdict, "갈라짐")
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules")
        self.assertEqual(rc, 1, out)
        self.assertIn(LS.DIVERGED, out)
        self.assertIn("다른 손", out)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)

    def test_nothing_to_raise(self):
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
        self.assertEqual((cm.exception.rc, LS.NOTHING in str(cm.exception)), (1, True))

    def test_refuses_state_prefix_and_existing_branch(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "conductor/x")
        self.assertEqual(cm.exception.rc, 2)
        self.g("branch", "chore/taken", "trunk")
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/taken")
        self.assertEqual(cm.exception.rc, 3)

    def test_diverged_difference_lines_are_marked_and_visible(self):   # 남의 글은 visible 을 거쳐 줄마다 「│ 」 아래에 실린다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.put({self.team.rules: "- [다른] 제어\x1b글자 · 조건: 역할=worker · 출처: a · 확인: b\n"})
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
        lines = str(cm.exception).split("\n")
        self.assertEqual((cm.exception.rc, lines[0]), (1, LS.DIVERGED))
        self.assertGreater(len(lines), 1)
        self.assertEqual([l for l in lines[1:] if not l.startswith("│ ")], [])
        self.assertIn("│ +" + NEW, lines)
        self.assertIn("│ -- [다른] 제어\\x1b글자 · 조건: 역할=worker · 출처: a · 확인: b", lines)
        self.assertNotIn("\x1b", str(cm.exception))

    def test_unreadable_default_rules_refuse_without_a_difference(self):   # 읽지 못한 글을 빈 글로 견준 차이를 내지 않는다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.put({"other.txt": "x\n"})   # 지금 커밋과 출발 커밋을 가른다
        main = self.g("rev-parse", "origin/trunk")
        for base_known in (True, False):
            with self.subTest(base_known=base_known):
                if not base_known:
                    self.write({self.team.path(LS.RULES_BASE_FILE): None})
                with self.unreadable_rules(main):
                    with self.assertRaises(CB.BranchError) as cm:
                        LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
                text = str(cm.exception)
                self.assertEqual((cm.exception.rc, [l for l in text.split("\n") if l.startswith("│ ")]), (1, []))
                self.assertIn(main[:8], text)   # 까닭이 읽지 못한 커밋을 댄다
                self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)
        with self.assertRaises(CB.BranchError) as cm:   # 양성 대조 — 읽히면 출발 커밋을 몰라도 차이를 낸다
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
        self.assertIn("│ +" + NEW, str(cm.exception).split("\n"))

    def test_command_line_codes(self):   # B2 — 하위 명령의 종료 코드와 마지막 줄 · 올리지 않는다
        args = ("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules")
        rc, out = self.ls(*args)
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (1, ["[spec-distill] " + LS.NOTHING]), out)
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", OTHER, "--branch", "chore/alpha-rules")
        self.assertEqual(rc, 5, out)
        rc, out = self.ls(*args)
        commit = self.g("rev-parse", "refs/heads/chore/alpha-rules")
        self.assertEqual((rc, out.strip().splitlines()[-1:]),
                         (0, ["[spec-distill] " + LS.BRANCH_MADE % ("chore/alpha-rules", commit)]), out)
        self.assertEqual(self.g("ls-remote", str(self.o), "refs/heads/chore/alpha-rules"), "")   # 올리지 않는다
        rc, out = self.ls(*args)
        self.assertEqual(rc, 3, out)   # 이미 있다
        self.assertEqual(self.g("rev-parse", "refs/heads/chore/alpha-rules"), commit)
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 2, out)   # --branch 가 없다

    def test_refuses_a_name_git_would_not_take(self):   # 2 — 받지 않는 값 · 붉어지는 변이: 꼴 검사를 뺀다(3 이 된다)
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        before = self.refs()
        for name in ("", "-x", "a..b", "a b", "a.lock", "a/", "a//b", ".a", "HEAD", "a@{b", "a\x1bb"):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_branch(str(self.w), rm(ALPHA), SID, name)
            self.assertEqual(cm.exception.rc, 2, repr(name))
        self.assertEqual(self.refs(), before)

    def test_takes_the_names_git_takes(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        for name in ("chore/a+b", "chore/규칙", "chore/a@b"):
            commit = LS.rules_branch(str(self.w), rm(ALPHA), SID, name)
            self.assertEqual(self.g("rev-parse", "refs/heads/" + name), commit)

    def test_refuses_names_a_person_or_a_shell_would_misread(self):
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        before = self.refs()
        for name in ("chore/a\u200bb", "chore/a\u202eb", "chore/a'b", "-chore/a", "@", "+chore/a"):
            with self.assertRaises(CB.BranchError) as cm:
                LS.rules_branch(str(self.w), rm(ALPHA), SID, name)
            self.assertEqual(cm.exception.rc, 2, repr(name))
        self.assertEqual(self.refs(), before)

    def test_a_git_failure_is_not_a_refused_name(self):   # git 이 「이름이 틀렸다」(1) 고 답하지 못하면 3
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        before, real = self.refs(), CB.git
        for failed in (124, 127, 128):
            def broken(root, *args, **kw):
                return (failed, "", "boom") if args[0] == "check-ref-format" else real(root, *args, **kw)
            with mock.patch.object(CB, "git", broken):
                with self.assertRaises(CB.BranchError) as cm:
                    LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
            self.assertEqual((cm.exception.rc, "boom" in str(cm.exception)), (3, True), failed)
        self.assertEqual(self.refs(), before)

    def test_repo_branch_rule_is_read_with_match(self):   # F10 — 규칙 문서의 정규식을 이름의 앞에서부터 맞춘다(`match`)
        self.put({RULE_DOC: "```regex\n^(chore|conductor)/[a-z0-9]+\n```\n"})
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "fix/alpha-rules")
        self.assertEqual(cm.exception.rc, 2)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/fix/alpha-rules"), 1)
        commit = LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")   # 앞이 맞으면 받는다(fullmatch 가 아니다)
        self.assertEqual(self.g("rev-parse", "refs/heads/chore/alpha-rules"), commit)

    def test_command_line_from_a_subfolder_reads_the_repo_branch_rule(self):   # --root 가 하위 폴더여도 규칙 문서는 레포 뿌리 기준
        self.put({RULE_DOC: "```regex\n^(chore|conductor)/[a-z0-9-]+\n```\n"})
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        sub = self.w / "docs"
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "fix/alpha-rules", root=sub)
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/fix/alpha-rules"), 1)
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules", root=sub)
        self.assertEqual(rc, 0, out)   # 양성 대조 — 규칙이 받는 이름은 하위 폴더에서도 만든다
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 0)

    def test_foreign_rules_edit_refuses(self):   # 규칙 쪽 남의 고침 — 1 · 만들지 않는다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.foreign_edit()
        with self.assertRaises(CB.BranchError) as cm:
            LS.rules_branch(str(self.w), rm(ALPHA), SID, "chore/alpha-rules")
        self.assertEqual((cm.exception.rc, str(cm.exception)), (1, LS.FOREIGN % 1 + LS.REFUSE_TAIL))
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)

    def test_command_line_unmeasured_foreign_refuses(self):   # None 도 1 — 남의 머지 커밋이 규칙 경로에 있다 · 붉어지는 변이: None 갈래를 뺀다
        old = self.write({self.team.rules: "- 옛 줄\n"}).commit
        mine = self.write({self.team.status: "s\n"}).commit
        other = self.clone("merger")
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        tree = self.g("rev-parse", old + "^{tree}", repo=other)
        b = self.g("commit-tree", tree, "-p", old, "-m", "B", repo=other)
        m = self.g("commit-tree", tree, "-p", mine, "-p", b, "-m", "M", repo=other)
        self.g("push", "-q", "origin", "%s:refs/heads/conductor/%s" % (m, ALPHA), repo=other)
        self.g("fetch", "-q", "origin", SPEC)
        self.assertIsNone(LS.foreign(str(self.w), rm(ALPHA), m, TS.rules_paths(self.team)))   # 양성 대조
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules")
        self.assertEqual((rc, out.strip().splitlines()[-1:]),
                         (1, ["[spec-distill] " + LS.FOREIGN_UNMEASURED + LS.REFUSE_TAIL]), out)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)

    def test_command_line_diverged_state_branch_refuses(self):   # 갈라진 상태 브랜치 — _read_tip 이 1 · 붉어지는 변이: 로컬 끝을 읽는다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.foreign_edit("o1", {self.team.status: "x\n"})
        local = self.g("rev-parse", "refs/heads/conductor/" + ALPHA)
        mine = self.g("commit-tree", self.g("rev-parse", local + "^{tree}"), "-p", local, "-m", "올리지 못한 내 커밋")
        self.g("update-ref", "refs/heads/conductor/" + ALPHA, mine, local)
        seen, split = CB.seen_tip(str(self.w), ALPHA)
        self.assertEqual((seen, bool(split)), (None, True))   # 양성 대조 — 정말 갈라졌다
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules")
        self.assertEqual((rc, out.strip().splitlines()[-1:]),
                         (1, ["[spec-distill] %s — %s" % (LS.FOREIGN_UNMEASURED, CB.visible(split)) + LS.SYNC_FIRST]), out)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)

    def test_off_switch_tells_and_makes_nothing(self):   # 0 — 쓸 수 없어 알리고 넘어간다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        rc, out = self.ls("rules-branch", "--roadmap", rm(ALPHA), "--session", SID, "--branch", "chore/alpha-rules")
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (0, ["[spec-distill] " + CB.OFF_NOTE]), out)
        self.assertEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/chore/alpha-rules"), 1)


class RulesState(TeamRepo):   # M8 — 같아짐 · 갈라짐
    def state(self):
        return LS.rules_state(str(self.w), rm(ALPHA), self.tip())

    def test_verdicts(self):
        self.assertEqual(self.state(), LS.RulesState(None, None, TEAM_RULE + "\n", "없음"))
        main = self.g("rev-parse", "origin/trunk")
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        copy = TEAM_RULE + "\n" + NEW + "\n"
        self.assertEqual(self.state(), LS.RulesState(copy, main, TEAM_RULE + "\n", "올릴 것"))
        self.put({self.team.rules: copy})   # 머지 흉내
        self.assertEqual(self.state(), LS.RulesState(copy, main, copy, "같음"))

    def test_unreadable_base_line_is_diverged(self):   # 닫는 쪽 — rules-base.md 가 없거나 꼴 밖이거나 커밋이 이 레포에 없다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        main = self.g("rev-parse", "origin/trunk")
        base = self.team.path(LS.RULES_BASE_FILE)
        for text in (None, LS.BASE_HEAD + main[:8] + "\n", LS.BASE_HEAD + main + "\n" + LS.BASE_HEAD + main + "\n",
                     LS.BASE_HEAD + main.upper() + "\n", LS.BASE_HEAD + "f" * 40 + "\n", " " + LS.BASE_HEAD + main + "\n"):
            self.write({base: text})
            got = self.state()
            self.assertEqual((got.base, got.verdict), (None, "갈라짐"), repr(text))
        self.write({base: LS.BASE_HEAD + main + "\n"})   # 양성 대조 — 바른 줄이면 올릴 것
        self.assertEqual(self.state().verdict, "올릴 것")

    def without_rules_file(self):
        self.g("rm", "-q", self.team.rules)
        self.g("commit", "-qm", "규칙 파일 없음")
        self.g("push", "-q", "origin", "trunk")

    def test_first_line_of_a_roadmap_without_a_rules_file_can_be_raised(self):
        self.without_rules_file()
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        self.assertEqual(self.state().verdict, "올릴 것")
        self.assertEqual(LS.rules_state(str(self.w / "docs"), rm(ALPHA), self.tip()).verdict, "올릴 것")
        self.put({self.team.rules: "- 다른 줄\n"})
        self.assertEqual(self.state().verdict, "갈라짐")

    def test_unreadable_rules_file_is_not_missing(self):
        self.without_rules_file()
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)
        real = CB.git

        def fail(root, *args, **kw):
            return (128, "", "fatal: 시험") if args[:1] == ("ls-tree",) else real(root, *args, **kw)
        with mock.patch.object(CB, "git", side_effect=fail):
            got = self.state()
        self.assertEqual((got.verdict, bool(got.why)), ("갈라짐", True))


class RulesReplay(TeamRepo):   # AC1 — 올리지 못한 규칙 고침을 남의 끝 위에 다시 얹는다
    X = "- [엑스] 엑스 줄 · 출처: a · 확인: b"
    Y = "- [와이] 와이 줄 · 출처: a · 확인: b"

    def build(self):
        super().build()
        self.m2 = self.clone("m2")
        self.claim(repo=self.m2)
        CB.ensure(str(self.m2), rm(ALPHA), SID)

    def apart(self, mine, theirs, between=None):
        """이쪽은 올리지 못한 채 mine, 저쪽은 theirs 를 하고 올린다. 그 뒤 이쪽이 다시 쓴다. (사본 줄들, 판정)."""
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        mine(str(self.w))
        self.g("remote", "set-url", "origin", url)
        if between:
            between()
        self.g("fetch", "-q", "origin", SPEC, repo=self.m2)   # 상태 브랜치만 — 기본 브랜치는 between 이 정한다
        theirs(str(self.m2))
        self.write({self.team.status: "다시\n"})
        tip = self.tip()
        return CB.read(str(self.w), tip, self.team.rules).splitlines(), LS.rules_state(str(self.w), rm(ALPHA), tip)

    def edit(self, **kw):
        return lambda root: LS.rules_edit(root, rm(ALPHA), SID, **kw)

    def status_only(self, root):
        CB.write(root, rm(ALPHA), SID, lambda base: {self.team.status: "남\n"}, "STATUS")

    def main_moves(self, files):
        def move():
            self.put(files)
            self.g("fetch", "-q", "origin", repo=self.m2)
        return move

    def test_the_same_line_added_on_both_sides_stays_once(self):
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.X))
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X], "올릴 것"))

    def test_a_rule_dropped_on_either_side_stays_dropped(self):
        lines, state = self.apart(self.edit(drop=TEAM_RULE), self.edit(add=self.X))
        self.assertEqual((lines, state.verdict), ([self.X], "올릴 것"))

    def test_a_rule_they_dropped_does_not_come_back(self):
        lines, state = self.apart(self.edit(add=self.X), self.edit(drop=TEAM_RULE))
        self.assertEqual((lines, state.verdict), ([self.X], "올릴 것"))

    def test_first_edit_onto_a_branch_without_a_copy_keeps_every_rule(self):   # 7c441091#r3.1
        lines, state = self.apart(self.edit(add=self.X), self.status_only)
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X], "올릴 것"))

    def test_later_edit_onto_a_branch_whose_copy_is_gone_keeps_every_rule(self):   # Review Focus 1
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)

        def reset(root):
            made = LS.rules_edit(root, rm(ALPHA), SID, reset=True).commit
            self.assertIsNone(CB.read(root, made, self.team.rules))   # 양성 대조 — 원격의 사본이 정말 없어졌다
        lines, _state = self.apart(self.edit(add=self.Y), reset)
        self.assertEqual(lines, [TEAM_RULE, self.X, self.Y])

    def test_two_first_lines_without_a_rules_file_both_stay(self):   # 62d33b33#r3.1
        self.g("rm", "-q", self.team.rules)
        self.g("commit", "-qm", "규칙 파일 없음")
        self.g("push", "-q", "origin", "trunk")
        self.g("fetch", "-q", "origin", repo=self.m2)
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y))
        self.assertEqual((sorted(lines), state.verdict), (sorted([self.X, self.Y]), "올릴 것"))

    def test_different_starts_keep_the_older_one(self):
        old = self.g("rev-parse", "origin/trunk")
        lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y), self.main_moves({"other.md": "x\n"}))
        self.assertEqual((state.base, state.verdict), (old, "올릴 것"))
        self.assertEqual(sorted(lines), sorted([TEAM_RULE, self.X, self.Y]))

    def test_rules_changed_between_the_starts_is_diverged_from_both_sides(self):
        changed = self.main_moves({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"})
        _lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y), changed)   # 내 쪽이 옛것
        self.assertEqual(state.verdict, "갈라짐")

    def test_rules_changed_before_my_start_is_diverged_too(self):   # 내 쪽이 새것 — 저쪽은 옛 기본 브랜치에서 출발한다
        self.put({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"})
        _lines, state = self.apart(self.edit(add=self.X), self.edit(add=self.Y))
        self.assertEqual(state.verdict, "갈라짐")

    def test_sync_tells_a_copy_that_diverged_while_it_was_replayed(self):
        now = datetime.datetime(2026, 12, 25, 10, 0, tzinfo=datetime.timezone.utc)
        self.put({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"})   # 저쪽은 옛 기본 브랜치에서 출발한다
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)
        before = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        self.assertEqual([n for n in before.notes if n.startswith(LS.DIVERGED)], [])   # 양성 대조 — 아직 갈라지지 않았다
        self.g("remote", "set-url", "origin", url)
        LS.rules_edit(str(self.m2), rm(ALPHA), SID, add=self.Y)
        after = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        self.assertEqual(LS.rules_state(str(self.w), rm(ALPHA), self.tip()).verdict, "갈라짐")
        self.assertEqual(len([n for n in after.notes if n.startswith(LS.DIVERGED)]), 1, after.notes)
        again = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        self.assertEqual(len([n for n in again.notes if n.startswith(LS.DIVERGED)]), 1, again.notes)

    def later_edit_onto_no_copy(self, theirs):   # 저쪽이 뺀 규칙이 되살아나면 갈라짐으로 나온다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)
        lines, state = self.apart(self.edit(add=self.Y), theirs)
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X, self.Y], "갈라짐"))

    def test_a_later_edit_does_not_bring_back_a_rule_they_dropped_unsaid(self):
        def drop_and_sync(root):
            LS.confirm(root, rm(ALPHA), SID, self.tip(self.m2))
            LS.rules_edit(root, rm(ALPHA), SID, drop=self.X)
            CST.sync(root, rm(ALPHA), SID)
            self.assertIsNone(CB.read(root, self.tip(self.m2), self.team.rules))   # 양성 대조 — 기본 브랜치와 같아져 지웠다
        self.later_edit_onto_no_copy(drop_and_sync)

    def test_a_later_edit_onto_a_copy_they_reset_is_diverged(self):
        self.later_edit_onto_no_copy(self.edit(reset=True))

    def later_edit_onto_another_start(self, files, verdict):
        z, old = "- [제트] 제트 줄 · 출처: a · 확인: b", self.g("rev-parse", "origin/trunk")

        def anew(root):
            LS.rules_edit(root, rm(ALPHA), SID, reset=True)
            LS.confirm(root, rm(ALPHA), SID, self.tip(self.m2))
            LS.rules_edit(root, rm(ALPHA), SID, add=z)
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)
        lines, state = self.apart(self.edit(add=self.Y), anew, self.main_moves(files))
        self.assertEqual((state.base, state.verdict), (old, verdict))
        self.assertEqual((self.Y in lines, z in lines, self.X in lines), (True, True, False))

    def test_a_later_edit_onto_a_copy_from_a_newer_start_keeps_the_older_one(self):
        self.later_edit_onto_another_start({"other.md": "x\n"}, "올릴 것")

    def test_a_later_edit_is_diverged_when_the_rules_changed_between_the_starts(self):
        self.later_edit_onto_another_start({self.team.rules: TEAM_RULE + "\n- [새] 새 줄 · 출처: a · 확인: b\n"}, "갈라짐")

    def two_edits_name_the_start_once(self, start):
        base = self.team.path(LS.RULES_BASE_FILE)

        def mine(root):
            self.write({self.team.rules: TEAM_RULE + "\n", base: start})
            LS.rules_edit(root, rm(ALPHA), SID, add=self.X)
        _lines, state = self.apart(mine, self.edit(add=self.Y))
        self.assertEqual((state.verdict, len(CB.read(str(self.w), self.tip(), base).splitlines())), ("갈라짐", 2))

    def test_two_edits_from_an_unrelated_start_name_it_once(self):
        self.two_edits_name_the_start_once(LS.BASE_HEAD + "e" * 40 + "\n")

    def test_two_edits_without_a_start_record_name_it_once(self):
        self.two_edits_name_the_start_once(None)

    def diverged_from(self, start):   # 62d33b33#r3.2
        base = self.team.path(LS.RULES_BASE_FILE)

        def mine(root):
            self.write({self.team.rules: TEAM_RULE + "\n" + self.X + "\n", base: LS.BASE_HEAD + start + "\n"})
        lines, state = self.apart(mine, self.edit(add=self.Y))
        self.assertEqual(state.verdict, "갈라짐")
        self.assertIn(start[:8], state.why)
        self.assertEqual(sorted(lines), sorted([TEAM_RULE, self.X, self.Y]))
        self.assertIn(start, CB.read(str(self.w), self.tip(), base))

    def test_unrelated_starts_stay_diverged_with_both_named(self):
        self.diverged_from(self.g("commit-tree", "origin/trunk^{tree}", "-m", "관계없는 뿌리"))

    def test_an_unreadable_start_stays_diverged_with_both_named(self):
        self.diverged_from("e" * 40)

    def test_an_unreadable_start_stays_diverged_when_replayed_again(self):
        """출발한 규칙 글을 읽지 못해 같은 출발을 두 줄로 남긴 뒤 올리지 못했고, 저쪽이 같은 출발의 사본을 또 고쳤다."""
        base, hook = self.team.path(LS.RULES_BASE_FILE), self.o / "hooks" / "update"

        def starts():
            return CB.read(str(self.w), self.tip(), base).splitlines()

        def theirs(root):
            LS.rules_edit(root, rm(ALPHA), SID, drop=TEAM_RULE)
            LS.rules_edit(root, rm(ALPHA), SID, add=self.Y)
            hook.parent.mkdir(exist_ok=True)
            hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
            hook.chmod(0o755)
        with self.unreadable_rules("origin/trunk"):
            _lines, state = self.apart(lambda root: self.write(
                {self.team.rules: TEAM_RULE + "\n" + self.X + "\n", base: LS.BASE_HEAD + self.g("rev-parse", "origin/trunk") + "\n"}), theirs)
        hook.unlink()
        self.assertEqual((state.verdict, len(starts()), len(set(starts()))), ("갈라짐", 2, 1))   # 양성 대조 — 같은 줄 둘
        LS.rules_edit(str(self.m2), rm(ALPHA), SID, drop=self.Y)
        self.assertTrue(self.write({self.team.status: "또 다시\n"}).pushed)
        self.assertEqual(LS.rules_state(str(self.w), rm(ALPHA), self.tip()).verdict, "갈라짐", starts())
        self.assertEqual(len(starts()), 2)   # 다시 얹을 때마다 같은 줄이 늘지 않는다

    def test_a_copy_dropped_by_sync_does_not_take_their_new_rule_with_it(self):   # sync 는 기본 브랜치와 같아진 사본만 지운다
        now = datetime.datetime(2026, 12, 25, 10, 0, tzinfo=datetime.timezone.utc)
        base = self.team.path(LS.RULES_BASE_FILE)
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)
        self.put({self.team.rules: TEAM_RULE + "\n" + self.X + "\n"})   # 규칙 PR 이 머지됐다
        touched = self.foreign_edit("o1", {base: CB.read(str(self.w), self.tip(), base) + "\n"})
        CST.sync(str(self.w), rm(ALPHA), SID, now=now)   # 확인되지 않은 남의 고침이 있어 지우지 않고 현황만 적는다
        LS.confirm(str(self.w), rm(ALPHA), SID, self.tip())
        self.assertEqual(self.rc("merge-base", "--is-ancestor", touched, self.tip()), 0)

        def drop(root):
            made = CST.sync(root, rm(ALPHA), SID, now=now).result.commit
            changed = self.g("diff-tree", "-r", "--no-commit-id", "--name-only", made).split()
            self.assertEqual(sorted(changed), sorted(TS.rules_paths(self.team)))   # 현황이 그대로라 되돌리기와 같은 두 파일만 바꿨다

        def add(root):
            LS.catch_up(root, ALPHA, self.tip(self.m2))
            CB.write(root, rm(ALPHA), SID, lambda b: {self.team.rules: b.read(self.team.rules) + self.Y + "\n"}, "시험")
        lines, state = self.apart(drop, add)
        self.assertEqual((lines, state.verdict), ([TEAM_RULE, self.X, self.Y], "갈라짐"))

    def test_a_reset_takes_their_new_rule_with_it(self):   # 되돌리기는 새 끝의 사본을 통째로 지운다 — 바로 올라갈 때와 같다
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X)
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.g("remote", "set-url", "origin", url)
        self.foreign_edit("o1", {self.team.rules: TEAM_RULE + "\n" + self.X + "\n" + self.Y + "\n"}, fetch=False)
        res = self.write({self.team.status: "다시\n"})
        self.assertTrue(res.pushed)
        self.assertEqual([CB.read(str(self.w), res.commit, p) for p in TS.rules_paths(self.team)], [None, None])

    def test_an_unreadable_copy_is_not_replayed_as_a_missing_one(self):   # 없는 것으로 보면 되돌리기가 되어 저쪽 규칙까지 지운다
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        mine = LS.rules_edit(str(self.w), rm(ALPHA), SID, add=self.X).commit
        self.g("remote", "set-url", "origin", url)
        theirs = LS.rules_edit(str(self.m2), rm(ALPHA), SID, add=self.Y).commit
        real = CB.git

        def fail(root, *args, **kw):   # 그 커밋의 사본만 한때 읽히지 않는다 — blob 을 치우면 다시 얹기 전에 다른 git 이 먼저 멈춘다
            return (128, "", "fatal: 시험") if args == ("cat-file", "blob", "%s:%s" % (mine, self.team.rules)) else real(root, *args, **kw)
        with mock.patch.object(CB, "git", side_effect=fail), self.assertRaises(CB.BranchError) as cm:
            self.write({self.team.status: "다시\n"})
        self.assertEqual((cm.exception.rc, self.g("rev-parse", "refs/heads/conductor/" + ALPHA, repo=self.o)), (3, theirs))
        self.write({self.team.status: "또\n"})   # 읽히게 된 뒤에는 이어서 올라간다
        self.assertEqual(sorted(CB.read(str(self.w), self.tip(), self.team.rules).splitlines()), sorted([TEAM_RULE, self.X, self.Y]))


class PendingLeft(TeamRepo):
    """지우다가 실패한 뒤 남은 줄 수. 내 커밋만 있을 때 수를 내는 짝은 `test_conductor_ledger.py` 의
    `test_a_failure_after_the_branch_lines_are_gone_does_not_say_they_are_left` · `test_a_failure_on_the_branch_says_how_many_lines_are_left` 다."""
    ROW = dict(zip(LS.PENDING_COLUMNS, ("A1", "지휘 기록", "가")))
    TWIN = SID[:8] + "-other"   # 앞 여덟 자가 같은 다른 세션

    def setUp(self):
        super().setUp()
        self.pending = self.team.path(CB.PENDING_FILE)
        self.empty = self.tip()
        self.since = LS.pending_add(str(self.w), rm(ALPHA), SID, self.ROW).commit

    def left(self):
        return LS.pending_left(str(self.w), rm(ALPHA), SID, self.since, [self.ROW], [self.ROW])

    def same_line_again(self, session):
        """다른 기계가 같은 글의 줄을 하나 더한다."""
        text = CB.read(str(self.w), self.since, self.pending)
        theirs = self.foreign_edit("again", {self.pending: text * 2}, session=session)
        self.assertEqual(self.tip(), theirs)   # 양성 대조 — 읽을 끝이 그 커밋이다
        return self.g("log", "-1", "--format=%B", theirs)

    def test_pending_left_does_not_take_a_session_with_the_same_first_eight_as_mine(self):
        self.assertEqual(self.left(), 1)   # 양성 대조 — 남의 커밋이 없으면 센다
        self.assertIn(SID[:8], self.same_line_again(self.TWIN))
        self.assertIsNone(self.left())

    def test_pending_left_does_not_take_a_quoted_message_as_mine(self):
        mine = CB.MESSAGE % ("대기 줄 더함", SID[:8])
        with mock.patch.object(CB, "MESSAGE", "되돌림: %s · %s\n\n" + mine):
            self.assertIn(mine, self.same_line_again(OTHER).splitlines()[1:])
        self.assertIsNone(self.left())

    def test_pending_left_is_unknown_when_the_tip_moved_back(self):
        self.g("push", "-q", "--force", "origin", "%s:refs/heads/conductor/%s" % (self.empty, ALPHA))
        self.g("update-ref", CB.ref_of(ALPHA), self.empty)
        self.assertEqual(self.tip(), self.empty)
        self.assertIsNone(self.left())

    def test_pending_left_is_unknown_when_the_file_is_unreadable(self):
        with self.unreadable_rules(self.since, self.pending):
            self.assertIsNone(self.left())


class Confirm(TeamRepo):   # R3 AC21 · I4 · I10 · M36
    def test_report_then_confirm_with_the_shown_tip(self):
        self.foreign_edit()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)   # 명령줄 — 보고가 잘리지 않는다(B2)
        self.assertEqual(rc, 1, out)
        self.assertIn("[남] other", out)
        tip = out.strip().splitlines()[-1].rsplit(LS.CONFIRM_TIP % "", 1)[1].strip()
        self.assertEqual(tip, self.tip())
        self.assertEqual(self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", tip[:8])[0], 2)   # I4
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", tip)
        self.assertEqual(rc, 0, out)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(tip, "확인")])
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows())[0], tip)   # 확인한 뒤에는 그 내용

    def test_a_tip_that_moved_after_the_report_is_not_confirmed(self):
        self.foreign_edit("o1")
        stale = self.tip()
        self.foreign_edit("o2")   # 보인 뒤에 또 들어온 남의 고침
        with self.assertRaises(CB.BranchError) as cm:
            LS.confirm(str(self.w), rm(ALPHA), SID, stale)
        self.assertEqual(cm.exception.rc, 1)
        self.assertEqual(str(cm.exception).split("\n")[-1], LS.CONFIRM_TIP % self.tip())   # 다시 센 보고 — 새 끝
        self.assertNotIn("확인", [r["까닭"] for r in self.rows()])

    def test_rules_edit_is_refused_by_a_real_foreign_commit(self):   # I10 — 판정 함수를 흉내 내지 않는다
        self.foreign_edit()
        before = self.tip()
        rc, out = self.ls("rules-add", "--roadmap", rm(ALPHA), "--session", SID, "--line", NEW)
        self.assertEqual(rc, 1, out)
        self.assertIn("확인되지 않은 남의 고침 1", out)
        self.assertEqual(self.tip(), before)

    def test_reset_withdraws_a_foreign_rule_edit(self):   # M36 — H2 (가)
        self.foreign_edit()
        LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNone(CB.read(str(self.w), self.tip(), self.team.rules))
        self.assertEqual([r["까닭"] for r in self.rows()], ["확인"])
        LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)   # 다시 열린다

    def listed(self):   # show 가 재는 함수 그대로 — 이 기계가 쓴 것으로 적힌 고침 목록
        return CST._edits(str(self.w), rm(ALPHA), self.team, self.tip())[1]

    def test_reset_keeps_the_trust_base_while_an_own_pending_edit_is_unshown(self):   # AC5 — 대기 줄 `씀` 을 심음 → rules-reset
        self.foreign_edit()
        planted = self.foreign_edit("o2", {self.team.path(CB.PENDING_FILE): "- A1 · 지휘 기록 · 남\n"})
        CB.record_own(str(self.w), rm(ALPHA), SID, [planted])
        self.assertEqual(LS.foreign(str(self.w), rm(ALPHA), self.tip(), TS.pending_paths(self.team)), [])   # 양성 대조 — 남의 고침으로는 안 센다
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNone(CB.read(str(self.w), self.tip(), self.team.rules))   # 사본은 지웠다
        self.assertEqual(res.notes[-1], LS.RESET_OWN_LEFT)
        self.assertNotIn(LS.RESET_DONE, res.notes)
        self.assertNotIn("확인", [r["까닭"] for r in self.rows()])
        self.assertIn("  %s · %s" % (planted[:8], self.team.path(CB.PENDING_FILE)), CST.own_lines(self.listed()))

    def test_reset_still_folds_over_own_rules_side_edits(self):   # 양성 대조 — 규칙 쪽 `씀` 은 reset 이 사본과 함께 되돌린다
        self.foreign_edit()
        planted = self.foreign_edit("o2")
        CB.record_own(str(self.w), rm(ALPHA), SID, [planted])
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertEqual(res.notes[-1], LS.RESET_DONE)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(self.tip(), "확인")])
        # `씀` 이 없으면 지금처럼 접는다 — test_reset_withdraws_a_foreign_rule_edit 가 잰다

    def test_reset_keeps_the_trust_base_when_pending_has_foreign_lines(self):   # F3 — 양성 단언: 사본은 지웠고 대기 줄 쪽 알림이 났다
        self.foreign_edit("o1", {self.team.rules: "- [남] r\n", self.team.path(CB.PENDING_FILE): "- A1 · 지휘 기록 · 남\n"})
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        self.assertIsNotNone(res.commit)
        self.assertIsNone(CB.read(str(self.w), self.tip(), self.team.rules))
        self.assertEqual(res.notes[-1], LS.RESET_PENDING_LEFT)
        self.assertNotIn("확인", [r["까닭"] for r in self.rows()])

    def test_remade_write_does_not_launder_a_foreign_edit(self):
        self.foreign_edit()
        self.write({self.team.status: "y\n"})   # 남의 끝 위에 다시 만든 내 STATUS
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 1)
        self.assertIsNone(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows())[0])

    def test_rewritten_remote_does_not_launder_a_held_foreign_commit(self):   # 로컬에 든 남의 커밋이 원격에서 사라진 뒤의 다시 얹기
        evil = self.foreign_edit("evil")
        self.write({self.team.status: "s1\n", self.team.path("note.md"): "n1\n"})   # 남의 끝 위에 다시 만든다 — 로컬이 남의 커밋을 품는다
        # (note.md — STATUS 는 다시 얹지 않으므로 다시 얹은 내 커밋이 생기게 한다)
        local = "refs/heads/conductor/" + ALPHA
        self.assertEqual(self.rc("merge-base", "--is-ancestor", evil, local), 0)   # 양성 대조
        other = self.t / "evil"
        parent = self.g("rev-parse", evil + "^", repo=other)
        harmless = self.g("commit-tree", self.g("rev-parse", parent + "^{tree}", repo=other), "-p", parent, "-m", "무해", repo=other)
        self.g("push", "-q", "--force", "origin", "%s:%s" % (harmless, local), repo=other)   # 남의 커밋을 원격에서 뺀다
        res = self.write({self.team.status: "s2\n"})   # 거절 → 받아 와 올리지 못한 커밋들을 다시 얹는다
        tip = self.tip()
        remade = self.g("log", "--format=%H", "%s..%s" % (harmless, tip), "--", self.team.rules).split()
        self.assertEqual(len(remade), 1)   # 양성 대조 — 남의 고침이 다시 얹혔다
        self.assertIn("[남] evil", CB.read(str(self.w), tip, self.team.rules))
        ends = [r["끝"] for r in self.rows()]
        self.assertNotIn(remade[0], ends)
        self.assertNotIn(remade[0], res.made)
        mine = [c for c in self.g("log", "--format=%H", "%s..%s" % (harmless, tip)).split() if c != remade[0]]
        self.assertEqual((len(mine), [c for c in mine if c not in ends]), (2, []))   # 양성 대조 — 다시 얹은 내 커밋 · 이번 쓰기는 적는다
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows()),
                         (None, [LS.FOREIGN % 1 + TS.READ_DEFAULT_RULES]))
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, tip), 1)

    def test_second_remake_keeps_my_replayed_commit_written(self):   # 이번 부름이 다시 얹은 내 커밋은 다음 시도에서 다시 얹어도 씀
        real, calls, theirs = CB._push, [], []
        with mock.patch.object(CB, "_push", return_value=("failed", "시험")):
            self.write({self.team.path("note.md"): "n1\n"})   # 올리지 못한 내 커밋 — 씀으로 적혔다
        self.foreign_edit("o1", {self.team.status: "x\n"}, fetch=False)

        def push(root, name):   # 둘째 올리기 직전에 남이 또 올린다 — 두 번 다시 만든다(남의 클론의 올리기는 세지 않는다)
            if str(root) != str(self.w):
                return real(root, name)
            calls.append(name)
            if len(calls) == 2:
                theirs.append(self.foreign_edit("o2", {self.team.status: "y\n"}, fetch=False))
            return real(root, name)
        with mock.patch.object(CB, "_push", side_effect=push):
            res = self.write({self.team.path("note.md"): "n1\nn2\n"})
        self.assertEqual((len(calls), res.pushed), (3, True))   # 양성 대조 — 두 번 다시 만들어 올렸다
        mine = self.g("log", "--format=%H", "%s..%s" % (theirs[0], self.tip())).split()
        ends = [r["끝"] for r in self.rows()]
        self.assertEqual((len(mine), [c for c in mine if c not in ends]), (2, []))

    def test_settle_compacts_when_clean(self):
        self.write({self.team.status: "y\n"})
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 0)
        self.assertEqual([r["까닭"] for r in self.rows()], ["확인"])

    def test_settle_keeps_own_watched_edits_and_trims_only_abandoned_rows(self):   # AC5 — 접기를 미룬다
        mine = self.write({self.team.rules: TEAM_RULE + "\n- [나] 내 줄\n"}).commit
        abandoned = self.g("rev-parse", "origin/trunk")   # 범위 밖 커밋 — 다시 만들기로 버려진 `씀` 줄 흉내
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        data = cs.load(path, rm(ALPHA))
        data[cs.TRUST] += [{"끝": abandoned, "까닭": "씀", "때": CB.stamp(), "세션": SID}]
        cs.save(path, rm(ALPHA), data, SID)
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 0)   # 반환값은 그대로 남의 고침 수다
        ends = [(r["끝"], r["까닭"]) for r in self.rows()]
        self.assertIn((mine, "씀"), ends)
        self.assertNotIn((abandoned, "씀"), ends)
        self.assertNotIn("확인", [w for _e, w in ends])
        tip, notes = LS.confirm(str(self.w), rm(ALPHA), SID)
        self.assertEqual(notes, (LS.NOTHING_TO_CONFIRM, CST.OWN_EDITS % 1, "  %s · %s" % (mine[:8], self.team.rules), LS.CONFIRM_TIP % tip))
        LS.confirm(str(self.w), rm(ALPHA), SID, tip)
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 0)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(tip, "확인")])   # 확인 뒤에는 접힌다

    def test_trust_write_that_cannot_start_leaves_the_finished_write_a_success(self):
        """현황 쓰기와 규칙 물리기는 이미 끝났다 — 확인한 끝 기록을 고치지 못한 것만 알리고, 절은 그대로다."""
        real, held = LS.uploaded_end, contextlib.ExitStack()

        def then_hold(*args):   # 끝을 적기 바로 앞에서 다른 명령이 기계 상태를 잡는다
            held.enter_context(cs.locked(cs.machine_path(state_root(str(self.w)), rm(ALPHA)).parent))
            return real(*args)

        def reset():
            self.foreign_edit()
            return LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        for name, run in (("sync", lambda: CST.sync(str(self.w), rm(ALPHA), SID)), ("rules-reset", reset)):
            with self.subTest(name), mock.patch.object(cs, "LOCK_WAIT", 0.2), mock.patch.object(LS, "uploaded_end", then_hold), held:
                notes, seen = run().notes, self.tip()
                self.assertEqual(len([n for n in notes if n.startswith(LS.TRUST_NOT_WRITTEN)]), 1, notes)
                self.assertEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA, repo=self.o), seen)   # 원격까지 갔다
                self.assertNotIn((seen, "확인"), [(r["끝"], r["까닭"]) for r in self.rows()])

    def test_holder_lost_before_the_trust_write_is_three(self):
        """앞의 쓰기는 원격까지 갔지만 표지를 빼앗겼다 — 0 이 아니다. 끝을 옮길 때도, 버려진 「씀」 줄만 지울 때도 같다."""
        d = cs.machine_path(state_root(str(self.w)), rm(ALPHA)).parent

        def then_lose(real):
            def run(*args):
                cs.takeover(d, OTHER)
                return real(*args)
            return run
        for name, main, cmd, step, foreign in (("sync", CST.main, "sync", "uploaded_end", False),
                                               ("sync — 줄이기", CST.main, "sync", "_narrow", True),
                                               ("rules-reset", CB.main, "rules-reset", "uploaded_end", True)):
            with self.subTest(name):
                cs.takeover(d, SID)
                if foreign:
                    self.foreign_edit(step)
                    CB.record_own(str(self.w), rm(ALPHA), SID, [self.g("rev-parse", "origin/trunk")])
                before, rows, told = self.tip(), self.rows(), io.StringIO()
                with mock.patch.object(LS, step, then_lose(getattr(LS, step))), \
                        contextlib.redirect_stderr(told), contextlib.redirect_stdout(io.StringIO()):
                    rc = main(["--root", str(self.w), cmd, "--roadmap", rm(ALPHA), "--session", SID])
                self.assertEqual(rc, 3, told.getvalue())
                self.assertIn(LS.TRUST_NOT_WRITTEN, told.getvalue().splitlines()[0])   # 맞추기 명령이 첫 줄을 까닭으로 읽는다
                self.assertEqual(LS.RESET_DONE in told.getvalue(), cmd == "rules-reset")
                self.assertNotEqual(self.tip(), before)
                self.assertEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA, repo=self.o), self.tip())
                self.assertEqual([r for r in self.rows() if r["까닭"] == "확인"], [r for r in rows if r["까닭"] == "확인"])

    def main_rc(self, main, cmd) -> tuple:
        """명령줄로 부른 것과 같다 → (종료 코드, 표준 오류, 표준 출력)."""
        err, out = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
            rc = main(["--root", str(self.w), cmd, "--roadmap", rm(ALPHA), "--session", SID])
        return rc, err.getvalue(), out.getvalue()

    def test_lock_that_hides_a_lost_holder(self):
        """잠금에서 먼저 막혀도 표지가 이 세션 것이 아니면 3 이다. 표지를 읽지 못했으면 잃었다고 하지 않는다."""
        d = cs.machine_path(state_root(str(self.w)), rm(ALPHA)).parent
        marker, real = d / cs.MARKER, LS.uploaded_end

        def unreadable():
            marker.unlink()
            marker.symlink_to(d / "none")
        for name, main, cmd, lose, want in (("sync", CST.main, "sync", lambda: cs.takeover(d, OTHER), 3),
                                            ("표지 없음", CST.main, "sync", marker.unlink, 3),
                                            ("표지를 읽지 못함", CST.main, "sync", unreadable, 0),
                                            ("rules-reset", CB.main, "rules-reset", lambda: cs.takeover(d, OTHER), 3)):
            with self.subTest(name), contextlib.ExitStack() as held:
                if marker.is_symlink() or marker.exists():
                    marker.unlink()
                cs.takeover(d, SID)
                self.foreign_edit("lost-" + cmd) if cmd == "rules-reset" else self.write({self.team.status: name + "\n"})

                def lose_and_hold(*args):
                    lose()
                    held.enter_context(cs.locked(d))
                    return real(*args)
                with mock.patch.object(cs, "LOCK_WAIT", 0.2), mock.patch.object(LS, "uploaded_end", lose_and_hold):
                    rc, err, out = self.main_rc(main, cmd)
                self.assertEqual(rc, want, err + out)
                self.assertIn(LS.TRUST_NOT_WRITTEN, err if want else out)
                self.assertEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA, repo=self.o), self.tip())

    def test_locked_from_the_start_is_three_and_the_next_sync_settles(self):
        """만든 커밋을 기계 상태에 적는 앞 걸음부터 막히면 3 이다 — 커밋은 원격에 있고, 잠금이 풀린 뒤의 `sync` 가 끝을 옮긴다."""
        before, d = self.tip(), cs.machine_path(state_root(str(self.w)), rm(ALPHA)).parent
        with mock.patch.object(cs, "LOCK_WAIT", 0.2), cs.locked(d):
            rc, err, out = self.main_rc(CST.main, "sync")
        self.assertEqual(rc, 3, err + out)
        self.assertNotIn(LS.TRUST_NOT_WRITTEN, err + out)
        self.assertNotEqual(self.tip(), before)
        self.assertEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA, repo=self.o), self.tip())
        self.assertNotIn(self.tip(), [r["끝"] for r in self.rows()])
        rc, err, out = self.main_rc(CST.main, "sync")
        self.assertEqual(rc, 0, err + out)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(self.tip(), "확인")])

    def test_unreadable_machine_state_is_three(self):   # I11 — confirm 이 기계 상태를 읽지 못하면
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        path.write_text(path.read_text(encoding="utf-8") + "\n## 확인한 끝\n\n| 끝 | 까닭 | 때 | 세션 |\n|---|---|---|---|\n| x | 씀 | - | - |\n", encoding="utf-8")
        self.assertEqual(self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)[0], 3)

    # ── 경합 · 남의 머지 · 보이는 글 · 명령줄 종료 코드 · settle 의 줄이기 ──

    def test_foreign_edit_landing_during_rules_add_stays_unconfirmed(self):   # 검사와 올리기 사이에 원격에 든 남의 고침
        theirs = self.foreign_edit("race", fetch=False)   # 원격에만 있다 — rules-add 의 검사는 보지 못한다
        self.assertNotEqual(self.tip(), theirs)   # 양성 대조 — 첫 클론은 아직 받아 오지 않았다
        res = LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW)   # 올리기 거절 → 받아 온 남의 끝 위에 다시 만든다
        self.assertEqual(res.onto, theirs)
        self.assertEqual(self.g("rev-parse", res.commit + "^"), theirs)
        self.assertNotIn(theirs, [r["끝"] for r in self.rows()])   # 남의 커밋은 「씀」 이 아니다(B3)
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 1)
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows()),
                         (None, [LS.FOREIGN % 1 + TS.READ_DEFAULT_RULES]))
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1, out)
        self.assertIn("[남] race", out)
        self.assertIn(theirs[:8] + " · ", out)
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", self.tip())
        self.assertEqual(rc, 0, out)
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows()), (self.tip(), []))

    def test_foreign_merge_shows_every_commit_not_written_here(self):   # I2 — 판정이 None 이면 범위의 남의 커밋 전부 · 머지 표시
        old = self.write({self.team.rules: "- 옛 줄\n"}).commit
        self.write({self.team.rules: "- 새 줄\n"})
        mine = self.write({self.team.status: "s\n"}).commit
        other = self.clone("merger")
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        tree = self.g("rev-parse", old + "^{tree}", repo=other)
        b = self.g("commit-tree", tree, "-p", old, "-m", "B", repo=other)
        m = self.g("commit-tree", tree, "-p", mine, "-p", b, "-m", "M", repo=other)
        self.g("push", "-q", "origin", "%s:refs/heads/conductor/%s" % (m, ALPHA), repo=other)
        self.g("fetch", "-q", "origin", SPEC)
        self.assertIsNone(LS.foreign(str(self.w), rm(ALPHA), m, TS.rules_paths(self.team)))   # 양성 대조 — 판정은 재지 못함
        with self.assertRaises(CB.BranchError) as cm:
            LS.confirm(str(self.w), rm(ALPHA), SID)
        text = str(cm.exception)
        self.assertEqual(cm.exception.rc, 1)
        self.assertTrue(text.startswith(LS.FOREIGN_UNMEASURED), text)
        self.assertIn(m[:8] + " · ", text)
        self.assertIn(b[:8] + " · ", text)
        self.assertIn(LS.MERGE_MARK % 2, text)
        self.assertIn("│ +- 옛 줄", text)   # 머지가 첫째 부모(새 줄)에 견줘 규칙을 옛 글로 되돌렸다
        self.assertEqual(text.split("\n")[-1], LS.CONFIRM_TIP % m)
        tip, notes = LS.confirm(str(self.w), rm(ALPHA), SID, m)
        self.assertEqual((tip, [(r["끝"], r["까닭"]) for r in self.rows()]), (m, [(m, "확인")]))
        self.assertEqual(TS.rules_tip(RS.Git(str(self.w)), self.team, True, self.rows()), (m, []))

    def test_report_of_foreign_text_is_visible_and_names_both_sides(self):   # 남의 글은 visible 을 거쳐 「│ 」 아래에 · 대기 줄 쪽도 보인다
        self.foreign_edit("o1", {self.team.rules: "- [남] 제어\x1b글자\n", self.team.path(CB.PENDING_FILE): "- A1 · 지휘 기록 · 남\n"})
        with self.assertRaises(CB.BranchError) as cm:
            LS.confirm(str(self.w), rm(ALPHA), SID)
        lines = str(cm.exception).split("\n")
        self.assertEqual(lines[0], LS.FOREIGN % 1 + LS.CONFIRM_HOW)
        self.assertIn(self.team.rules, lines[1])
        self.assertIn(self.team.path(CB.PENDING_FILE), lines[1])
        self.assertIn("│ +- [남] 제어\\x1b글자", lines)
        self.assertIn("│ +- A1 · 지휘 기록 · 남", lines)
        self.assertEqual([l for l in lines[2:-1] if not l.startswith("│ ")], [])
        self.assertNotIn("\x1b", str(cm.exception))

    def test_command_line_codes(self):   # B2 — 종료 코드와 마지막 줄
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (0, ["[spec-distill] " + LS.NOTHING_TO_CONFIRM]), out)
        self.foreign_edit()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", OTHER)
        self.assertEqual(rc, 5, out)
        for bad in ("zz", self.tip().upper(), self.tip() + "0", ""):
            rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", bad)
            self.assertEqual(rc, 2, (bad, out))
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", self.tip())
        self.assertEqual((rc, out.strip().splitlines()[-1:]), (0, ["[spec-distill] " + LS.CONFIRMED % self.tip()]), out)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(self.tip(), "확인")])   # 절이 확인 한 줄뿐이다

    def test_diverged_state_branch_is_three(self):   # 갈라진 끝은 재지 못함 — 확인하지 않는다
        self.foreign_edit()
        local = self.g("rev-parse", "refs/heads/conductor/" + ALPHA)
        mine = self.g("commit-tree", self.g("rev-parse", local + "^{tree}"), "-p", local, "-m", "올리지 못한 내 커밋")
        self.g("update-ref", "refs/heads/conductor/" + ALPHA, mine, local)
        self.assertIsNone(CB.seen_tip(str(self.w), ALPHA)[0])   # 양성 대조 — 정말 갈라졌다
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 3, out)
        self.assertIn(LS.FOREIGN_UNMEASURED, out)

    def test_settle_trims_only_abandoned_own_rows_while_foreign_edits_remain(self):   # M5 — 범위 밖 「씀」 만 지운다
        self.foreign_edit()
        res = self.write({self.team.status: "y\n"})   # 거절 → 다시 만든다 — 처음 만든 커밋은 버려진다
        self.assertIsNotNone(res.onto)
        own = [r["끝"] for r in self.rows() if r["까닭"] == "씀"]
        self.assertEqual(len(res.made), 2)   # 양성 대조 — 버려진 커밋과 다시 만든 커밋
        self.assertTrue(set(res.made) <= set(own))
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 1)
        kept = [r["끝"] for r in self.rows() if r["까닭"] == "씀"]
        self.assertNotIn(res.made[0], kept)   # 버려진 커밋 줄은 지웠다
        self.assertIn(res.commit, kept)
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip()), 1)   # 남의 고침은 그대로 센다

    def test_settle_tells_when_own_rows_pile_up(self):   # S13 — 남의 고침이 남아 「씀」 줄이 500 을 넘으면 알린다
        mine = self.write({self.team.status: "y\n"}).commit
        self.foreign_edit()
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))

        def pad(total):   # 「씀」 줄을 total 개로 — 범위 안의 내 커밋 줄을 되풀이한다
            data = cs.load(path, rm(ALPHA))
            have = len([r for r in data[cs.TRUST] if r["까닭"] == "씀"])
            data[cs.TRUST] += [{"끝": mine, "까닭": "씀", "때": CB.stamp(), "세션": SID}] * (total - have)
            cs.save(path, rm(ALPHA), data, SID)
        pad(LS.OWN_ROWS_MAX)
        notes = []
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip(), notes), 1)
        self.assertEqual(notes, [])   # 양성 대조 — 500 이면 알리지 않는다
        pad(LS.OWN_ROWS_MAX + 1)
        self.assertEqual(LS.settle(str(self.w), rm(ALPHA), SID, self.tip(), notes), 1)
        self.assertEqual(notes, [LS.LONG_FOREIGN])

    # ── 확인한 끝은 올라간 데까지만 ──

    def offline(self):
        url = self.g("remote", "get-url", "origin")
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))
        return lambda: self.g("remote", "set-url", "origin", url)

    def tracked(self):
        return self.g("rev-parse", "refs/remotes/origin/conductor/" + ALPHA)

    def test_an_end_recorded_while_unpushed_does_not_block_the_next_confirm(self):
        def by_sync():
            CST.sync(str(self.w), rm(ALPHA), SID)

        def by_confirm():
            self.write({self.team.status: "s1\n"})
            LS.confirm(str(self.w), rm(ALPHA), SID, self.tip())

        def by_reset():
            LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True)
        for n, record in enumerate((by_sync, by_confirm, by_reset)):
            with self.subTest(record.__name__):
                if record is by_reset:
                    self.foreign_edit("rules%d" % n)
                back = self.offline()
                try:
                    record()
                finally:
                    back()   # 한 갈래가 실패해도 다음 갈래는 원격에 닿는다
                self.assertEqual(TS.trust_of(self.rows())[0], self.tracked())
                self.foreign_edit("o%d" % n, {self.team.status: "남 %d\n" % n}, fetch=False)
                self.write({self.team.status: "다시 %d\n" % n})
                self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID)[1][0], LS.NOTHING_TO_CONFIRM)

    @contextlib.contextmanager
    def write_before(self, step):
        """`leader_seat` 의 `step` 바로 앞에서 이 기계의 다른 명령이 규칙을 한 번 고친다 — 그 커밋이 든 목록을 준다."""
        real, late = getattr(LS, step), []

        def then_write(*args):
            if not late:
                late.append(self.write({self.team.rules: TEAM_RULE + "\n" + NEW + "\n"}).commit)
            return real(*args)
        with mock.patch.object(LS, step, then_write):
            yield late

    def test_confirm_keeps_a_wrote_row_added_after_reading(self):
        shown = self.write({self.team.status: "y\n"}).commit
        with self.write_before("uploaded_end") as late:   # 끝을 적으려고 잠그기 전
            LS.confirm(str(self.w), rm(ALPHA), SID, shown)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(shown, "확인"), (late[0], "씀")])   # 읽을 때 있던 줄은 접혔다
        self.assertEqual(LS.foreign(str(self.w), rm(ALPHA), self.tip(), TS.rules_paths(self.team)), [])

    def test_reset_keeps_a_wrote_row_added_before_the_end_is_recorded(self):   # 자기 `씀` 이 접히는 짝은 test_reset_withdraws_a_foreign_rule_edit
        self.foreign_edit()
        with self.write_before("uploaded_end") as late:
            done = LS.rules_edit(str(self.w), rm(ALPHA), SID, reset=True).commit
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(done, "확인"), (late[0], "씀")])
        self.assertEqual(LS.foreign(str(self.w), rm(ALPHA), self.tip(), TS.rules_paths(self.team)), [])

    def test_sync_keeps_a_wrote_row_added_after_the_tip_was_read(self):
        for foreign in (False, True):   # 확인한 끝을 옮기는 갈래 · `씀` 줄만 줄이는 갈래
            with self.subTest(foreign=foreign):
                self.write({self.team.rules: TEAM_RULE + "\n"})
                LS.confirm(str(self.w), rm(ALPHA), SID, self.tip())
                if foreign:
                    self.foreign_edit("pending", {self.team.path(CB.PENDING_FILE): "- A1 · 지휘 기록 · 남의 줄\n"})
                with self.write_before("settle") as late:
                    CST.sync(str(self.w), rm(ALPHA), SID)
                self.assertIn((late[0], "씀"), [(r["끝"], r["까닭"]) for r in self.rows()])
                self.assertEqual(LS.foreign(str(self.w), rm(ALPHA), self.tip(), TS.rules_paths(self.team)), [])

    def test_confirm_records_the_shown_commit_even_when_the_local_branch_is_behind(self):
        theirs = self.foreign_edit()
        self.assertNotEqual(self.g("rev-parse", "refs/heads/conductor/" + ALPHA), theirs)
        self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID, theirs)[0], theirs)
        self.assertEqual(TS.trust_of(self.rows()), (theirs, frozenset()))

    def test_confirm_without_a_known_uploaded_end_is_one_and_moves_nothing(self):
        self.foreign_edit()
        LS.catch_up(str(self.w), ALPHA, self.tip())
        self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
        before = self.rows()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", self.tip())
        self.assertEqual((rc, self.rows()), (1, before), out)
        self.assertIn("sync", out)

    def test_the_recorded_line_names_the_end_that_was_written(self):
        back = self.offline()
        tip = self.write({self.team.rules: TEAM_RULE + "\n- 내 줄\n"}).commit
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", tip)
        self.assertEqual(rc, 0, out)
        self.assertIn(LS.CONFIRMED % self.tracked(), out)
        self.assertNotIn(LS.CONFIRMED % tip, out)
        self.assertIn((tip, "씀"), [(r["끝"], r["까닭"]) for r in self.rows()])
        back()

    def test_the_recorded_end_never_moves_back(self):
        old = self.tracked()
        new = self.write({self.team.status: "y\n"}).commit
        LS.confirm(str(self.w), rm(ALPHA), SID, new)
        self.g("update-ref", "refs/remotes/origin/conductor/" + ALPHA, old)
        self.write({self.team.status: "z\n"})
        self.g("update-ref", "refs/remotes/origin/conductor/" + ALPHA, old)
        self.assertEqual(LS.confirm_at(str(self.w), rm(ALPHA), SID, self.tip()).end, new)

    def test_confirm_after_the_remote_was_rolled_back_records_the_older_end(self):   # 적힌 끝이 확인한 끝의 이력 밖이면 두지 않는다
        fa = self.foreign_edit("a")
        fb = self.foreign_edit("b", {self.team.rules: TEAM_RULE + "\n"})
        LS.confirm(str(self.w), rm(ALPHA), SID, fb)
        self.g("push", "-q", "--force", "origin", "%s:refs/heads/conductor/%s" % (fa, ALPHA), repo=self.t / "a")
        self.g("fetch", "-q", "origin", "+" + SPEC)
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID, "--confirmed", fa)
        self.assertEqual(rc, 0, out)
        self.assertEqual([(r["끝"], r["까닭"]) for r in self.rows()], [(fa, "확인")])
        self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID), (fa, (LS.NOTHING_TO_CONFIRM,)))
        self.assertIsNotNone(LS.rules_edit(str(self.w), rm(ALPHA), SID, add=NEW).commit)

    def test_without_origin_the_local_end_is_recorded(self):
        self.g("remote", "remove", "origin")
        tip = self.write({self.team.status: "y\n"}).commit
        self.assertEqual(LS.confirm(str(self.w), rm(ALPHA), SID, tip)[0], tip)

    def test_an_unchanged_sync_pushes_what_is_left_behind(self):
        now = datetime.datetime(2026, 12, 25, 10, 0, tzinfo=datetime.timezone.utc)
        CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        old = self.tracked()
        back = self.offline()
        self.write({self.team.path("note.md"): "n\n"})
        back()
        for ref_there in (True, False):
            with self.subTest(ref_there=ref_there):
                self.g("push", "-q", "origin", ":refs/heads/conductor/" + ALPHA)   # git 이 추적 ref 도 함께 지운다
                if ref_there:
                    self.g("update-ref", "refs/remotes/origin/conductor/" + ALPHA, old)
                out = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
                self.assertFalse(out.wrote)
                local = self.g("rev-parse", "refs/heads/conductor/" + ALPHA)
                self.assertNotEqual(local, old)   # 양성 대조 — 올릴 것이 남아 있었다
                self.assertEqual(self.g("ls-remote", str(self.o), "refs/heads/conductor/" + ALPHA).split()[:1], [local])
                self.assertEqual(self.tracked(), local)

    def test_an_unchanged_sync_recounts_on_the_remote_tip_when_the_push_is_refused(self):
        now = datetime.datetime(2026, 12, 25, 10, 0, tzinfo=datetime.timezone.utc)
        CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        back = self.offline()
        self.write({self.team.path("note.md"): "n\n"})
        back()
        theirs = self.foreign_edit("o1", {self.team.status: "남\n"}, fetch=False)
        out = CST.sync(str(self.w), rm(ALPHA), SID, now=now)
        self.assertTrue(out.wrote)
        self.assertEqual(self.rc("merge-base", "--is-ancestor", theirs, self.tip()), 0)
        self.assertEqual(CB.read(str(self.w), self.tip(), self.team.path("note.md")), "n\n")
        self.assertEqual(CST.parse_status(CB.read(str(self.w), self.tip(), self.team.status)).session, SID[:8])
        self.assertEqual(self.tracked(), self.g("rev-parse", "refs/heads/conductor/" + ALPHA))

    def test_sync_makes_the_tracking_ref_when_the_fetch_setting_skips_it(self):
        self.g("config", "remote.origin.fetch", "+refs/heads/trunk:refs/remotes/origin/trunk")
        self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + ALPHA)
        CST.sync(str(self.w), rm(ALPHA), SID)
        self.assertEqual(self.tracked(), self.g("rev-parse", "refs/heads/conductor/" + ALPHA))

    # ── 큰 고침은 파일로 · 가르지 못한 때도 이 기계의 고침을 보인다 (AC2) ──

    BIG = "".join("- [큰%d] 줄 · 출처: a · 확인: b\n" % n for n in range(3000))

    def report_file(self):
        found = sorted((cs.machine_dir(state_root(str(self.w)), rm(ALPHA)) / "files" / "report").glob("*/report.txt"))
        self.assertEqual(len(found), 1)
        return found[0]

    def lose_the_confirmed_end(self):
        """이 레포에 없는 커밋을 확인한 끝으로 적는다 — 그 끝으로는 가르지 못한다."""
        path = cs.machine_path(state_root(str(self.w)), rm(ALPHA))
        data = cs.load(path, rm(ALPHA))
        data[cs.TRUST].append({"끝": "e" * 40, "까닭": "확인", "때": CB.stamp(), "세션": SID})
        cs.save(path, rm(ALPHA), data, SID)

    def test_a_large_foreign_edit_goes_to_a_file(self):
        self.foreign_edit("small")
        self.foreign_edit("big", {self.team.rules: self.BIG + "- 제어\x1b글자\n"})
        for _ in range(2):   # 같은 끝에서 다시 불러도 보고 파일은 하나다
            rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
            self.assertEqual(rc, 1)
            self.assertLess(len(out.encode("utf-8")), 4000)
            path = self.report_file()
            self.assertIn(str(path), out)
            self.assertIn(LS.FOREIGN % 2, out)   # 남이 올린 커밋 둘 — 전문을 파일로 옮겨도 개수는 화면에 남는다
            self.assertEqual(out.strip().splitlines()[-1], LS.CONFIRM_TIP % self.tip())
            full = path.read_text(encoding="utf-8")
            self.assertIn("│ +- [큰2999] 줄", full)
            self.assertIn("제어\\x1b글자", full)
            self.assertNotIn("\x1b", full)
            path.write_text("옛 보고\n", encoding="utf-8")   # 다음 부름이 새로 쓴다

    def test_a_large_own_list_alone_goes_to_a_file(self):
        mine = [self.write({self.team.rules: "- 내 줄 %d\n" % n}).commit for n in range(3)]
        buf = io.StringIO()   # 한도를 낮추려고 같은 프로세스에서 부른다
        with mock.patch.object(L, "SCREEN_MAX_BYTES", 100), contextlib.redirect_stdout(buf):
            rc = CB.main(["--root", str(self.w), "confirm", "--roadmap", rm(ALPHA), "--session", SID])
        out = buf.getvalue()
        self.assertEqual(rc, 0, out)
        self.assertIn(str(self.report_file()), out)
        self.assertIn(LS.CONFIRM_TIP % self.tip(), out.strip().splitlines()[-1])
        full = self.report_file().read_text(encoding="utf-8")
        self.assertEqual([c for c in mine if c[:8] not in full], [])

    def test_the_limit_counts_the_mark_put_on_every_line(self):   # 한도는 화면에 나갈 글로 잰다
        for n in range(3):
            self.write({self.team.rules: "- 내 줄 %d\n" % n})
        bare = len(("\n".join(LS.confirm(str(self.w), rm(ALPHA), SID)[1]) + "\n").encode("utf-8"))
        for limit, spilled in ((bare, True), (bare + 1000, False)):
            buf = io.StringIO()
            with mock.patch.object(L, "SCREEN_MAX_BYTES", limit), contextlib.redirect_stdout(buf):
                rc = CB.main(["--root", str(self.w), "confirm", "--roadmap", rm(ALPHA), "--session", SID])
            self.assertEqual((rc, "report.txt" in buf.getvalue()), (0, spilled), buf.getvalue())

    def test_an_unwritable_report_is_three_and_confirms_nothing(self):
        self.foreign_edit("big", {self.team.rules: self.BIG})
        files = cs.machine_dir(state_root(str(self.w)), rm(ALPHA)) / "files"
        files.mkdir()
        (files / "report").write_text("", encoding="utf-8")   # 폴더 자리에 파일이 있어 만들지 못한다
        before = self.rows()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual((rc, self.rows()), (3, before), out[:2000])
        self.assertNotIn(self.tip(), out)

    def test_own_commits_are_shown_when_the_confirmed_end_is_gone(self):   # 36-RC8
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        self.lose_the_confirmed_end()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1, out)
        self.assertIn("  %s · %s" % (mine[:8], self.team.rules), out)
        self.assertIn(LS.WHY_UNMEASURED % LS.WHY_END_GONE % ("e" * 8), out)

    def test_an_own_commit_that_cannot_be_read_does_not_stop_the_report(self):
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        for text in ("a\n", "b\n"):   # 끝의 커밋은 읽힌다
            self.write({self.team.status: text})
        tree = self.g("rev-parse", mine + "^{tree}")
        (self.w / ".git" / "objects" / tree[:2] / tree[2:]).unlink()
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1, out)
        self.assertIn("  %s · %s" % (mine[:8], LS.PATHS_UNREAD), out)
        self.assertEqual(out.strip().splitlines()[-1], LS.CONFIRM_TIP % self.tip())

    def test_own_commits_are_shown_when_a_foreign_merge_blocks_the_count(self):   # 36-RC8 — 이력 전부에서 다시 세도 가르지 못한 때
        mine = self.write({self.team.rules: "- 내 줄\n"}).commit
        last = self.write({self.team.status: "s\n"}).commit
        other = self.clone("merger")
        self.g("fetch", "-q", "origin", SPEC, repo=other)
        tree = self.g("rev-parse", last + "^{tree}", repo=other)
        side = self.g("commit-tree", tree, "-p", mine, "-m", "B", repo=other)
        merge = self.g("commit-tree", tree, "-p", last, "-p", side, "-m", "M", repo=other)
        self.g("push", "-q", "origin", "%s:refs/heads/conductor/%s" % (merge, ALPHA), repo=other)
        self.g("fetch", "-q", "origin", SPEC)
        rc, out = self.ls("confirm", "--roadmap", rm(ALPHA), "--session", SID)
        self.assertEqual(rc, 1, out)
        self.assertIn("  %s · %s" % (mine[:8], self.team.rules), out)
        self.assertIn(LS.WHY_UNMEASURED % LS.WHY_MERGES % 1, out)   # 까닭은 머지다 — 확인한 끝을 탓하지 않는다
        self.assertNotIn("  %s · " % last[:8], out)   # 지켜보는 경로를 바꾸지 않은 내 커밋은 싣지 않는다


if __name__ == "__main__":
    unittest.main()

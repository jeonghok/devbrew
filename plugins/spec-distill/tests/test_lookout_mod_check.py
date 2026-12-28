#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout 화면 점검 — 자료를 미리 넣은 사본에 `herdr-app check`(Lookout AC10 의 점검 길).

도우미 `check(seed, start, break_main=False)` 는 mod 원본을 임시 herdr 홈(`HERDR_APP_HOME`, TMPDIR 아래)의
`mods/lookout` 에 복사하고, 그 사본의 `seed.js` 를 `SEED` · `START` 로 바꿔 쓴 뒤 `herdr-app check <사본>` 을 돌린다.
원본 폴더와 사용자의 herdr 홈은 읽지도 쓰지도 않는다 — 점검은 대상 폴더에 `gpui-kit.d.ts` · `jsconfig.json` 을 써
넣는다. 뒤 과제가 화면마다 이 도우미로 시험을 더한다. `herdr-app` 이 없는 기기에서는 점검 시험을 건너뛴다.

`Check` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 4 · Task 13 의 `test_frame_cases` · Task 14 의
`test_home_cases` · Task 15 의 `test_inbox_cases` · Task 16 의 `test_sessions_cases` · Task 17 의 `test_board_cases`). 도우미 · `EMPTY` · `test_collected_data_reaches_the_frame` ·
`test_repo_and_roadmap_notes_are_drawn` · `test_top_bar_and_machine_notes_are_drawn`(마지막 리뷰 I6) ·
`test_pr_chip_draws_each_part`(마지막 리뷰 I2) · `test_home_draws_each_section` · `test_home_sections_keep_their_order` ·
`test_inbox_draws_the_waiting_sessions` · `test_inbox_list_keeps_the_waiting_order` · `test_sessions_draw_each_column` ·
`test_sessions_keep_their_order` · `test_board_draws_each_part` · `test_board_keeps_its_order` 은 구현이 더했다.
SEED 의 선택 칸 `pick`(주소)은 main.js 가 첫 길의 `pick` 으로 쓴다(점검에서만 — 계획 Task 15).

`only(seed, **바꿀 것)` — 픽스처의 깊은 사본에서 일부만 바꾼 SEED(판정 C20 — 기본값은 모두 「바꾸지 않음」):
- `blocked=True`         False 면 herdr 가 알린 `blocked` 상태를 모두 `working` 으로 바꾼다(입력 대기 없음).
- `missing=False`        True 면 머신 `lab` 의 수집 결과를 빼고 `missing` 에 `lab` 을 싣는다(수집기를 찾지 못한 머신).
- `schema=None`          수가 오면 모든 수집 결과의 `schema` 를 그 수로.
- `docs=True`            False 면 수집 결과를 모두 뺀다(첫 수집 전).
- `unread_sessions=False` True 면 이 컴퓨터의 첫 레포의 `sessions` 를 비우고 `part: "sessions"` 사유 한 줄을 싣는다.
- `blank_repo=False`     True 면 이 컴퓨터의 첫 레포를 수집기의 `blank_repo` 꼴(이름 · 맨 위 폴더 · 로드맵 · 세션 · GitHub
                         없음, 받은 폴더는 그대로)로 바꾸고 사유 둘(`roadmap` · `sessions`, `repo` 는 받은 첫 폴더 · `ref` 는 "")을 싣는다.
                         GitHub 을 물은 수집이라 `github_state` 는 "failed" 이고 `github` 사유 한 줄도 싣는다(판정 C17 의 수집기 꼴).
- `repos=None`           수가 오면 머신 차례(이 컴퓨터 먼저)로 앞의 그 수만큼의 레포만 남긴다. 뺀 레포의 사유 줄도 뺀다.
- `github="as-is"`       "failed" 면 모든 레포를 GitHub 조회가 실패한 꼴(`github` null · `github_state` "failed")로 바꾸고
                         `github` 사유를 레포마다 한 줄로 바꿔 싣는다. None 이면 모든 머신을 `no_github` 에 싣는다(GitHub 을
                         아직 묻지 않은 수집 — 지휘 판정 C3). 두 경우 모두 에픽의 `prs_read` 는 거짓이다.
- `prs=None`             수가 오면 레포마다 열린 PR 을 앞의 그 수만큼만 남기고 `prs_more` 를 false 로.
- `roadmaps=None`        수가 오면 레포마다 로드맵을 앞의 그 수만큼만 남긴다.
- `questions=True`       False 면 모든 세션 기록의 `question` 을 null 로, 터미널 보고의 `kind: "question"` 을 뺀다(질문이 아닌 대기만).
- `since="as-is"`        None 이면 herdr 가 알린 모든 상태의 `since` 를 null 로(기다린 때를 모르는 것만).
- `layout=None`          "team" 이면 모든 로드맵의 `layout` 을 "team" 으로(team 형식 로드맵만 — Task 17).
- `sessions=None`        0 이면 herdr 가 알린 상태와 수집기의 세션 기록을 모두 뺀다(세션 줄이 하나도 없다 — 터미널 · 폴더 ·
                         레포는 그대로). 그 밖의 수는 받지 않는다.
사유 글은 지어낸 값이다.

`PENDING` — 첫 수집 전(수집 결과 없음). `NO_DATA` — 두 머신 모두 수집기를 찾지 못했다(수집은 끝났고 받은 자료가 없다).

`check(..., stub_views=True)` 는 사본의 화면 파일(`view_*.js`)을 빈 화면으로 바꾼다 — 틀(frame.js)의 시험이 고른 화면이
같은 값을 먼저 그리다 터지는 것과 섞이지 않게 한다.
점검이 `interrupted` 로 끊기면 두 번까지 다시 한다(`ask_herdr`, 시험은 `Retry`). 다시 해서 답을 받으면 끊긴 수를 stderr 에 한 줄 적고,
세 번 모두 끊기면 던진다 — 그래서 `check` 가 돌려준 실패는 끊긴 것이 아니다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py
"""
from __future__ import annotations

import contextlib
import copy as _copy
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
MOD = "plugins/spec-distill/herdr/lookout"
FIXTURE = json.loads((Path(__file__).resolve().parent / "fixtures" / "lookout" / "seed.json").read_text(encoding="utf-8"))
EMPTY = {"raw": {"terminals": [], "agents": [], "panes": [], "spaces": []}, "docs": {}, "missing": [],
         "now": FIXTURE["now"]}
BREAK = '\nthrow new Error("점검 시험이 일부러 깨뜨린 화면");\n'
POISON = {"점검 시험이 넣은 글이 아닌 값": True}       # 화면이 글로 그리면 그리기가 터지는 값
# 다른 글에 엮어도(`${…}` · join) 터지는 값 — toString · valueOf 가 함수가 아니라 글로 바꾸지 못한다(Task 16).
# POISON 은 엮으면 「[object Object]」 가 되어 터지지 않는다.
STRICT = {"toString": 0, "valueOf": 0}


def only(seed: dict, *, blocked: bool = True, missing: bool = False, schema: int | None = None, docs: bool = True,
         unread_sessions: bool = False, blank_repo: bool = False, repos: int | None = None,
         github: str | None = "as-is", prs: int | None = None, roadmaps: int | None = None,
         questions: bool = True, since: str | None = "as-is", sessions: int | None = None,
         layout: str | None = None) -> dict:
    """머리 주석의 「only」 를 보라. 넘긴 seed 는 고치지 않는다."""
    out = _copy.deepcopy(seed)
    if not blocked:
        for a in out["raw"]["agents"] + out["raw"]["terminals"]:
            if a.get("status") == "blocked":
                a["status"] = "working"
    if missing:
        out["docs"].pop("lab", None)
        out["missing"] = sorted(set(out["missing"]) | {"lab"})
    if schema is not None:
        for doc in out["docs"].values():
            doc["schema"] = schema
    if not docs:
        out["docs"] = {}
    here = out["docs"].get("")
    if here and here["repos"] and unread_sessions:
        repo = here["repos"][0]
        repo["sessions"] = []
        here["problems"].append({"repo": repo["folders"][0], "part": "sessions", "ref": "",
                                 "reason": "worktree 목록을 읽지 못했다 — 시험이 지어낸 사유"})
    if here and here["repos"] and blank_repo:
        repo = here["repos"][0]
        here["repos"][0] = {"name": None, "top": None, "common": repo["common"], "github_url": None,
                            "folders": list(repo["folders"]), "default_branch": None, "default_commit": None,
                            "roadmaps": [], "sessions": [], "github": None, "github_state": "failed"}
        for part in ("roadmap", "sessions", "github"):
            here["problems"].append({"repo": repo["folders"][0], "part": part, "ref": "",
                                     "reason": "수집 전체의 시간이 다 되었다 — 시험이 지어낸 사유"})
    if repos is not None:
        left = repos
        for doc in out["docs"].values():
            kept, gone = doc["repos"][:left], doc["repos"][left:]
            left -= len(kept)
            places = {x for r in gone for x in [r["top"], *r["folders"]] if x}
            doc["repos"] = kept
            doc["problems"] = [p for p in doc["problems"] if p.get("repo") not in places]
    if github == "failed":
        for doc in out["docs"].values():
            doc["problems"] = [p for p in doc["problems"] if p["part"] != "github"]
            for repo in doc["repos"]:
                repo["github"], repo["github_state"] = None, "failed"
                doc["problems"].append({"repo": repo["folders"][0], "part": "github", "ref": "",
                                        "reason": "gh 가 1 로 끝났다 — 시험이 지어낸 사유"})
    elif github is None:
        out["no_github"] = list(out["docs"])
    for doc in out["docs"].values():                    # 묻지 않았거나 실패했으면 거짓이고, 옛 수집기(꼴 1)에는 칸이 없다
        for epic in (e for repo in doc["repos"] for r in repo["roadmaps"] for e in r["epics"]):
            if github in ("failed", None):
                epic["prs_read"] = False
            if doc["schema"] < 2:
                epic.pop("prs_read", None)
    for doc in out["docs"].values():
        for repo in doc["repos"]:
            if prs is not None and isinstance(repo.get("github"), dict):
                repo["github"]["prs"] = repo["github"]["prs"][:prs]
                repo["github"]["prs_more"] = False
            if roadmaps is not None:
                repo["roadmaps"] = repo["roadmaps"][:roadmaps]
            if layout is not None:
                for roadmap in repo["roadmaps"]:
                    roadmap["layout"] = layout
            if not questions:
                for record in repo["sessions"]:
                    record["question"] = None
    if not questions:
        for term in out["raw"]["terminals"]:
            if isinstance(term.get("report"), dict) and term["report"].get("kind") == "question":
                del term["report"]["kind"]
    if since is None:
        for a in out["raw"]["agents"]:
            a["since"] = None
        for term in out["raw"]["terminals"]:
            term["status_ms"] = None
    if sessions is not None:
        assert sessions == 0, "only(sessions=…) 은 0 만 받는다"
        for term in out["raw"]["terminals"]:
            silence(out, term["address"])
        for doc in out["docs"].values():
            for repo in doc["repos"]:
                repo["sessions"] = []
    return out


def silence(seed: dict, address: str) -> None:
    """그 터미널을 herdr 가 상태를 주지 않는 것으로(seed 를 고친다) — agents() 에 없고 terminals() 의 status 가 null."""
    seed["raw"]["agents"] = [a for a in seed["raw"]["agents"] if a["address"] != address]
    terminal_of(seed, address)["status"] = None


def _no_data(seed: dict) -> dict:
    out = _copy.deepcopy(seed)
    out["docs"], out["missing"] = {}, ["", "lab"]
    return out


def changed(seed: dict, change) -> dict:
    """seed 의 깊은 사본에 change(사본)를 적용해 돌려준다."""
    out = _copy.deepcopy(seed)
    change(out)
    return out


def repo_of(seed: dict, name: str) -> dict:
    return next(r for doc in seed["docs"].values() for r in doc["repos"] if r["name"] == name)


def terminal_of(seed: dict, address: str) -> dict:
    return next(t for t in seed["raw"]["terminals"] if t["address"] == address)


def agent_of(seed: dict, address: str) -> dict:
    return next(a for a in seed["raw"]["agents"] if a["address"] == address)


TRIES = 3


def ask_herdr(copy: Path, home: Path):
    """사본을 점검한 (종료 코드, stdout + stderr). herdr 는 한 번 그리는 데 50ms 가 넘으면 `interrupted` 로 끊는다. 점검은 낮은
    우선순위로 돌아 바쁜 기기에서는 코드와 상관없이 끊기므로, 끊겼을 때만 다시 한다 — 모두 TRIES 번까지. 다른 실패는 다시 하지 않는다.
    모두 끊기면 던진다 — 답을 받지 못한 것을 실패한 점검으로 돌려주면 「터져야 통과」 인 시험이 통과한다."""
    env = dict(os.environ, HERDR_APP_HOME=str(home))
    for cut in range(TRIES):
        done = subprocess.run(["herdr-app", "check", str(copy)], env=env, capture_output=True, text=True, timeout=120)
        out = done.stdout + done.stderr
        if done.returncode == 0 or not re.search(r"^interrupted$", out, re.M):
            if cut:
                print("점검이 interrupted 로 %d번 끊겨 다시 했다" % cut, file=sys.stderr)
            return done.returncode, out
    raise AssertionError("점검이 %d번 모두 interrupted 로 끊겼다\n%s" % (TRIES, out))


def check(seed: dict, start: str, break_main: bool = False, poison_words: tuple = (), stub_views: bool = False):
    """(종료 코드, 점검의 stdout + stderr). `poison_words` 에 든 `W` 의 열쇠는 사본의 words.js 에서 글이 아닌 값
    (함수면 그 값을 내는 함수)으로 바꾼다 — 그 값은 글로 바꾸려 하면 던진다. 그 글을 그리는 갈래를 타면 바로 그리든
    `W.line` · `W.withCount` 처럼 다른 글에 엮든 점검이 터진다(글자는 보지 않는다). 열쇠가 `"role.worker"` 꼴이면
    `W.role.worker` 처럼 묶음 안의 글 하나만 바꾼다(Task 16)."""
    tmp = tempfile.mkdtemp(prefix="lookout-check-")
    try:
        home = Path(tmp) / "home"
        copy = home / "mods" / "lookout"
        shutil.copytree(ROOT / MOD, copy)
        (copy / "seed.js").write_text("export const SEED = %s;\nexport const START = %s;\n"
                                      % (json.dumps(seed, ensure_ascii=False), json.dumps(start)), encoding="utf-8")
        if stub_views:
            for view in copy.glob("view_*.js"):
                view.write_text('import { div } from "gpui-kit";\nexport function render() { return div(); }\n',
                                encoding="utf-8")
        if break_main:
            with (copy / "main.js").open("a", encoding="utf-8") as f:
                f.write(BREAK)
        if poison_words:
            with (copy / "words.js").open("a", encoding="utf-8") as f:
                f.write("\nfor (const k of %s) { const p = Object.assign(Object.create({ toString() { throw new Error("
                        "\"점검 시험이 바꾼 글\"); } }), %s); const [a, b] = k.split(\".\"); const box = b === undefined ? W : W[a]; "
                        "const key = b === undefined ? a : b; if (!(key in box)) throw new Error(\"words.js 에 없는 열쇠: \" + k); "
                        "box[key] = typeof box[key] === \"function\" ? () => p : p; }\n"
                        % (json.dumps(list(poison_words)), json.dumps(POISON, ensure_ascii=False)))
        return ask_herdr(copy, home)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Retry(unittest.TestCase):
    """점검이 바빠서 끊겼을 때만 다시 한다 — herdr-app 대신 정해 둔 답을 차례로 내준다."""
    CUT = (1, "", "interrupted\n    at render (/tmp/mods/lookout/main.js?v=1:440:47)\n\ncheck failed: /tmp/mods/lookout\n")
    FINE = (0, "ok\n", "")
    WRONG = (1, "", "Error: x interrupted\n    at render (/tmp/mods/lookout/main.js?v=1:440:47)\n")      # 끊긴 것이 아니라 그 낱말이 든 다른 실패

    def ask(self, *answers):
        """(종료 코드, 출력, herdr-app 을 부른 수, stderr 에 적은 끊긴 수들)."""
        done, said = [subprocess.CompletedProcess([], *a) for a in answers], io.StringIO()
        with mock.patch.object(subprocess, "run", side_effect=done) as asked, contextlib.redirect_stderr(said):
            rc, out = check(FIXTURE, "home")
        return rc, out, asked.call_count, re.findall(r"(\d+)번", said.getvalue())

    def test_an_answer_is_taken_at_once(self):
        self.assertEqual(self.ask(self.FINE, self.CUT), (0, "ok\n", 1, []))

    def test_a_cut_check_is_asked_again(self):
        self.assertEqual(self.ask(self.CUT, self.FINE), (0, "ok\n", 2, ["1"]))
        self.assertEqual(self.ask(self.CUT, self.CUT, self.FINE), (0, "ok\n", 3, ["2"]))

    def test_a_check_cut_every_time_raises(self):               # 실패로 돌려주면 「터져야 통과」 인 시험이 통과한다
        cut = subprocess.CompletedProcess([], *self.CUT)
        with mock.patch.object(subprocess, "run", return_value=cut) as asked, \
                self.assertRaisesRegex(AssertionError, "3번 모두 interrupted"):
            check(FIXTURE, "home")
        self.assertEqual(asked.call_count, 3)

    def test_a_real_failure_is_not_asked_again(self):
        self.assertEqual(self.ask(self.WRONG, self.FINE), (1, self.WRONG[2], 1, []))
        self.assertEqual(self.ask(self.CUT, self.WRONG, self.FINE), (1, self.WRONG[2], 2, ["1"]))


PENDING = only(FIXTURE, docs=False)
NO_DATA = _no_data(FIXTURE)


@unittest.skipUnless(shutil.which("herdr-app"), "herdr-app 명령이 없어 화면 점검을 돌리지 못한다")
class Check(unittest.TestCase):
    def test_bare_screen_passes_with_and_without_data(self):
        for seed in (FIXTURE, EMPTY):                       # EMPTY — 터미널도 자료도 없는 SEED
            with self.subTest(seed is FIXTURE):
                rc, out = check(seed, "home")
                self.assertEqual(rc, 0, out)

    def test_source_folder_is_left_alone(self):
        before = sorted(p.name for p in (ROOT / MOD).iterdir())
        check(FIXTURE, "home")
        self.assertEqual(sorted(p.name for p in (ROOT / MOD).iterdir()), before)

    def test_a_broken_screen_fails_the_check(self):         # 양성 대조 — 점검이 실제로 터짐을 잡는다
        rc, _out = check(FIXTURE, "home", break_main=True)  # 사본의 main.js 끝에 throw 한 줄을 더한다
        self.assertNotEqual(rc, 0)

    def test_frame_cases(self):                             # Task 13 — 계획이 정한 테스트
        cases = {"자료 전부": FIXTURE, "터미널 없음": EMPTY,
                 "입력 대기 없음": only(FIXTURE, blocked=False),
                 "수집기를 찾지 못한 머신": only(FIXTURE, missing=True),
                 "출력 꼴 번호가 더 큼": only(FIXTURE, schema=3), "출력 꼴 번호가 더 작음": only(FIXTURE, schema=1),
                 "첫 수집 전": only(FIXTURE, docs=False),
                 "세션을 싣지 못한 레포": only(FIXTURE, unread_sessions=True), "빈 채로 온 레포": only(FIXTURE, blank_repo=True)}
        for name, seed in cases.items():
            for start in ("home", "float"):
                with self.subTest(name=name, start=start):
                    rc, out = check(seed, start)
                    self.assertEqual(rc, 0, out)

    def test_collected_data_reaches_the_frame(self):        # 양성 대조 — SEED 의 자료가 실제로 틀에 그려진다
        # 그리는 값 하나를 글이 아닌 값으로 바꾸면 틀(frame.js)의 그리기가 터진다. 자료가 화면에 닿지 않으면(SEED 를
        # 상태로 넣지 않거나 틀이 그것을 그리지 않으면) 이 시험이 실패한다. 바꾸지 않은 짝은 `test_frame_cases` 의
        # 「자료 전부」 · 「수집기를 찾지 못한 머신」 이 통과시킨다. 에픽 줄은 번호와 제목을 한 글로 엮어 그려 글이 아닌
        # 값도 글이 되므로 이 길로는 잡지 못한다.
        def poisoned(path):
            seed = _copy.deepcopy(FIXTURE)
            node = seed["docs"][""]["repos"][0]
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = POISON
            return seed

        def lab_folder_poisoned():                          # 수집기를 찾지 못한 머신 아래의 터미널 폴더
            seed = only(FIXTURE, missing=True)
            for term in seed["raw"]["terminals"]:
                if term["address"].startswith("lab/"):
                    term["foreground"]["cwd"] = POISON
            return seed
        cases = {"레포 이름": poisoned(("name",)), "로드맵 제목": poisoned(("roadmaps", 0, "title")),
                 "찾지 못한 머신의 폴더": lab_folder_poisoned()}
        for name, seed in cases.items():
            with self.subTest(name):
                rc, out = check(seed, "home", stub_views=True)   # 홈도 레포 이름 · 로드맵 제목을 그린다 — 홈을 비운 사본
                self.assertNotEqual(rc, 0)
                self.assertIn("frame.js", out)                 # 다른 데서 터진 것이 아니라 틀이 그 값을 그리다 터졌다
        # 짝 — 떠 있는 블록은 숫자 셋만 그리므로 같은 자료로도 터지지 않는다(블록이 틀을 그리면 이 줄이 실패한다).
        rc, out = check(cases["레포 이름"], "float")
        self.assertEqual(rc, 0, out)

    def test_repo_and_roadmap_notes_are_drawn(self):       # 양성 대조 — 옆줄의 레포 · 로드맵 알림(지휘 판정 R-T13a)
        # 그 글을 글이 아닌 값으로 바꾼 사본에서, 그 알림이 나와야 하는 자료는 틀(frame.js)에서 터지고(rc != 0),
        # 나오지 않아야 하는 짝은 통과한다(rc 0). 「앞 값을 이음」 두 자료는 store.accept 가 앞 수집을 이을 때 붙이는
        # 표시(로드맵 `stale` · 레포의 `sessions_kept` 와 남은 세션)를 SEED 의 수집 결과에 바로 실은 시험 자료다
        # — SEED 넣기는 앞 수집 없이 accept 하나라 그 표시가 저절로 생기지 않는다. 세션 사유만 실은 자료는 첫 수집에서
        # 세션을 싣다 멈춘 꼴이다 — 이은 것이 없으니 「이전 내용」 이 아니다(마지막 리뷰 Minor 2).
        def edited(change):
            seed = _copy.deepcopy(FIXTURE)
            change(seed["docs"][""])
            return seed

        def stale_roadmap(doc):
            doc["repos"][0]["roadmaps"][0]["stale"] = True

        def cut_sessions(doc):                              # 세션을 싣다 멈췄다(이번에 실은 세션은 남는다)
            repo = doc["repos"][0]
            doc["problems"].append({"repo": repo["folders"][0], "part": "sessions", "ref": "",
                                    "reason": "worktree 목록을 읽지 못했다 — 시험이 지어낸 사유"})

        def kept_sessions(doc):                             # 세션을 싣지 못해 앞 수집의 세션을 이었다
            cut_sessions(doc)
            doc["repos"][0]["sessions_kept"] = True

        def github_only(doc):                               # GitHub 사유만 남긴다(옆줄은 그것을 그리지 않는다)
            doc["problems"] = [p for p in doc["problems"] if p["part"] == "github"]

        cases = [  # (글 열쇠, 이름, SEED, 터져야 하나)
            ("pluginOld", "출력 꼴 번호가 더 작음", only(FIXTURE, schema=1), True),
            ("pluginOld", "짝 — 같은 번호", FIXTURE, False),
            ("partlyUnread", "로드맵의 사유(에픽 줄)", FIXTURE, True),
            ("partlyUnread", "레포의 사유(빈 채로 온 레포)", only(FIXTURE, blank_repo=True), True),
            ("partlyUnread", "짝 — GitHub 사유만", edited(github_only), False),
            ("showingPrevious", "앞 값을 이은 로드맵", edited(stale_roadmap), True),
            ("showingPrevious", "앞 값을 이은 세션", edited(kept_sessions), True),
            ("showingPrevious", "짝 — 첫 수집에서 세션을 싣다 멈춤", edited(cut_sessions), False),
            ("showingPrevious", "짝 — 이은 것 없음", FIXTURE, False),
        ]
        for word, name, seed, breaks in cases:
            with self.subTest(word=word, name=name):
                rc, out = check(seed, "home", poison_words=(word,))
                if breaks:
                    self.assertNotEqual(rc, 0)
                    self.assertIn("frame.js", out)
                else:
                    self.assertEqual(rc, 0, out)

    def test_top_bar_and_machine_notes_are_drawn(self):    # 양성 대조 — 맨 위 줄 · 머신 알림(마지막 리뷰 I6)
        # `test_repo_and_roadmap_notes_are_drawn` 과 같은 꼴이다. 그 글이나 값을 글이 아닌 값으로 바꾼 사본에서, 나와야
        # 하는 자료는 틀(frame.js)에서 터지고, 나오지 않아야 하는 짝은 통과한다. 화면 몸은 비운 사본이다(stub_views).
        def t7_name(seed):                                  # 가장 오래 기다린 세션(t7 · 12분)의 이름 — 맨 위 줄은 엮어 그린다
            return changed(seed, lambda s: terminal_of(s, "t7").update(name=STRICT))

        def read_all(s):                                    # alpha 는 끝까지 읽었고, 받은 적이 없던 gamma 도 받았다(B48)
            repo_of(s, "alpha")["github"].update(prs_more=False)
            repo_of(s, "gamma").update(github=dict(repo_of(s, "beta")["github"]), github_state="ok")

        all_prs_read = changed(FIXTURE, read_all)
        conductor_here = changed(FIXTURE, lambda s: repo_of(s, "beta")["roadmaps"][0].update(conductor_session=None))
        cases = [  # (바꾼 글, 이름, SEED, 터져야 하나)
            ((), "가장 오래 기다린 세션의 이름(AC27)", t7_name(FIXTURE), True),
            ((), "짝 — 입력 대기 없음", t7_name(only(FIXTURE, blocked=False)), False),
            (("screenOld",), "출력 꼴 번호가 더 큼(AC17)", only(FIXTURE, schema=3), True),
            (("screenOld",), "짝 — 같은 번호", FIXTURE, False),
            (("screenOld",), "짝 — 더 작은 번호", only(FIXTURE, schema=1), False),
            (("openPrsAtLeast",), "열린 PR 을 다 읽지 못한 레포가 있음", FIXTURE, True),
            (("openPrsAtLeast",), "짝 — 모두 읽음", all_prs_read, False),
            (("openPrs",), "열린 PR 을 모두 읽음", all_prs_read, True),
            (("openPrs",), "짝 — 다 읽지 못한 레포가 있음", FIXTURE, False),
            (("updatedAgo",), "자료를 받음", FIXTURE, True),
            (("updatedAgo",), "짝 — 첫 수집 전", only(FIXTURE, docs=False), False),
            (("updatedAgo",), "짝 — 수집기를 찾지 못한 머신뿐(리뷰 I3)", only(FIXTURE, missing=True, docs=False), False),
            (("collectorMissing",), "수집기를 찾지 못한 머신(AC8)", only(FIXTURE, missing=True), True),
            (("collectorMissing",), "짝 — 모두 찾음", FIXTURE, False),
            (("conductorGone",), "지휘하던 세션이 없음", FIXTURE, True),
            (("conductorGone",), "짝 — 지휘 표지가 없음", conductor_here, False),
        ]
        for words, name, seed, breaks in cases:
            with self.subTest(words=words, name=name):
                rc, out = check(seed, "home", poison_words=words, stub_views=True)
                if breaks:
                    self.assertNotEqual(rc, 0)
                    self.assertIn("frame.js", out)
                else:
                    self.assertEqual(rc, 0, out)


    def test_home_cases(self):                              # Task 14 — 계획이 정한 테스트
        cases = {"자료 전부": FIXTURE, "레포 하나": only(FIXTURE, repos=1), "레포 없음": only(FIXTURE, repos=0),
                 "GitHub 을 읽지 못함": only(FIXTURE, github="failed"), "GitHub 을 아직 묻지 않음": only(FIXTURE, github=None),
                 "열린 PR 없음": only(FIXTURE, prs=0), "로드맵 없음": only(FIXTURE, roadmaps=0),
                 "첫 수집 전": PENDING, "받은 자료 없음": NO_DATA}
        for name, seed in cases.items():
            with self.subTest(name):
                rc, out = check(seed, "home")
                self.assertEqual(rc, 0, out)

    def test_home_draws_each_section(self):                 # 양성 대조 — 홈의 절 넷이 자료를 실제로 그린다(Task 14)
        # 자료의 값 하나나 글 하나를 글이 아닌 값으로 바꾼 사본에서, 그 값을 그리는 절이 터지면(rc != 0) 그 절의 함수 이름이
        # 점검이 낸 호출 차례에 있다. 그것을 그리지 않아야 하는 짝은 통과한다(rc 0). 레포 이름은 옆줄(frame.js)도 그리지만
        # 화면 몸이 먼저 그려져 홈에서 먼저 터진다. 함수 이름: waitingSection(1) · progressBlock · roadmapRow · epicCard ·
        # stageLegend(2) · workingSection(3) · githubSection(4).
        def no_github_note(*names):                         # 그 레포들의 GitHub 사유 줄을 뺀다
            def change(seed):
                folders = {f for name in names for f in repo_of(seed, name)["folders"]}
                for doc in seed["docs"].values():
                    doc["problems"] = [p for p in doc["problems"] if not (p["part"] == "github" and p["repo"] in folders)]
            return change

        def epic(seed, repo, roadmap, epic_id):
            rm = repo_of(seed, repo)["roadmaps"][roadmap]
            return next(e for e in rm["epics"] if e["id"] == epic_id)

        no_working = changed(FIXTURE, lambda s: [a.update(status="done") for a in s["raw"]["agents"]
                                                  if a["status"] == "working"])
        one_waiting = changed(FIXTURE, lambda s: [a.update(status="working") for a in s["raw"]["agents"]
                                                   if a["status"] == "blocked" and a["address"] != "t7"])
        question_first = changed(FIXTURE, lambda s: agent_of(s, "t7").update(since=None))   # 질문 세션(t2)이 가장 오래

        def blank_descriptions(s):                          # t2 의 선택지 설명을 모두 빈 글로
            for doc in s["docs"].values():
                for repo in doc["repos"]:
                    for record in repo["sessions"]:
                        for q in ((record.get("question") or {}).get("questions") or []):
                            for o in q["options"]:
                                o["description"] = ""
        beta_name = changed(FIXTURE, lambda s: repo_of(s, "beta").update(name=POISON))
        beta_name_no_roadmaps = changed(FIXTURE, lambda s: repo_of(s, "beta").update(roadmaps=[], name=POISON))
        cases = [  # (이름, SEED, 바꾼 글, 터져야 하는 함수 | None)
            # 1 기다리는 세션
            ("가장 오래 기다린 세션의 이름", changed(FIXTURE, lambda s: terminal_of(s, "t7").update(name=POISON)), (),
             "waitingSection"),
            ("나머지 수", FIXTURE, ("andMore",), "waitingSection"),
            ("짝 — 기다리는 세션 없음", only(FIXTURE, blocked=False), ("andMore",), None),
            ("짝 — 기다리는 세션 하나", one_waiting, ("andMore",), None),
            ("기다리는 세션 없음", only(FIXTURE, blocked=False), ("noWaiting",), "waitingSection"),
            ("짝 — 기다리는 세션 있음", FIXTURE, ("noWaiting",), None),
            ("질문의 선택지", question_first, ("option",), "waitingSection"),
            ("짝 — 가장 오래 기다린 것이 질문이 아님", FIXTURE, ("option",), None),
            ("짝 — 설명이 빈 선택지(리뷰 Minor 3)", changed(question_first, blank_descriptions), ("option",), None),
            # 2 에픽 진행
            ("레포마다 나뉜 에픽 진행(둘째 레포의 이름)", beta_name, (), "progressBlock"),
            ("에픽 카드의 제목", changed(FIXTURE, lambda s: epic(s, "alpha", 0, "E1").update(title=POISON)), (),
             "epicCard"),
            ("짝 — team 로드맵의 에픽은 점이 없다", changed(FIXTURE, lambda s: epic(s, "alpha", 1, "T1").update(title=POISON)),
             (), None),
            ("team 로드맵의 이름", changed(FIXTURE, lambda s: repo_of(s, "alpha")["roadmaps"][1].update(title=POISON)),
             (), "roadmapRow"),
            ("단계를 알 수 없는 에픽", FIXTURE, ("stageUnknown",), "stageLegend"),
            ("짝 — 모든 에픽의 단계를 앎", changed(FIXTURE, lambda s: epic(s, "alpha", 0, "E6").update(stage="대기")),
             ("stageUnknown",), None),
            ("머지 수가 전체를 넘음", FIXTURE, ("prsOver",), "epicCard"),
            ("짝 — 넘지 않음", changed(FIXTURE, lambda s: epic(s, "alpha", 0, "E8").update(merged=1)), ("prsOver",), None),
            ("GitHub 을 일부 읽지 못한 레포의 머지 수", FIXTURE, ("prsAtLeast",), "epicCard"),
            ("짝 — 사유 없음", changed(FIXTURE, no_github_note("beta", "gamma")), ("prsAtLeast",), None),
            ("로드맵 없음", only(FIXTURE, roadmaps=0), ("noRoadmaps",), "progressSection"),
            ("짝 — 로드맵 있음", FIXTURE, ("noRoadmaps",), None),
            ("짝 — 받은 자료가 없음(리뷰 I5)", NO_DATA, ("noRoadmaps",), None),
            ("짝 — 첫 수집 전", PENDING, ("noRoadmaps",), None),
            # 첫 수집 전(리뷰 I4) — herdr 가 알린 세션은 바로, 수집기 자료가 드는 자리만 「불러오는 중」
            ("첫 수집 전의 기다리는 세션", changed(PENDING, lambda s: terminal_of(s, "t7").update(name=POISON)), (),
             "waitingSection"),
            ("첫 수집 전의 작업 중인 세션", changed(PENDING, lambda s: terminal_of(s, "t1").update(name=POISON)), (),
             "workingSection"),
            ("첫 수집 전의 에픽 진행", PENDING, ("loading",), "progressSection"),
            ("첫 수집 전의 GitHub 칸", PENDING, ("github",), "githubLoading"),
            ("짝 — 받은 자료가 없으면 GitHub 칸이 없다", NO_DATA, ("github",), None),
            ("짝 — 자료를 받음", FIXTURE, ("loading",), None),
            ("짝 — 받은 자료가 없음", NO_DATA, ("loading",), None),
            # 3 작업 중인 세션
            ("작업 중인 세션의 이름", changed(FIXTURE, lambda s: terminal_of(s, "t1").update(name=POISON)), (),
             "workingSection"),
            ("작업 중인 세션 없음", no_working, ("noWorking",), "workingSection"),
            ("짝 — 작업 중인 세션 있음", FIXTURE, ("noWorking",), None),
            # 4 레포마다 GitHub 칸
            ("레포마다 나뉜 GitHub 칸(둘째 레포의 이름)", beta_name_no_roadmaps, (), "githubSection"),
            ("열린 PR 수가 다 읽지 못한 수", FIXTURE, ("withCountAtLeast",), "githubSection"),
            ("짝 — 다 읽음", changed(FIXTURE, lambda s: repo_of(s, "alpha")["github"].update(prs_more=False)),
             ("withCountAtLeast",), None),
            ("열린 이슈 수", FIXTURE, ("openIssues",), "githubSection"),
            ("짝 — GitHub 을 읽지 못함", only(FIXTURE, github="failed"), ("openIssues",), None),
            ("GitHub 조회가 실패한 레포의 사유", FIXTURE, ("githubFailed",), "githubSection"),
            ("짝 — 실패 사유 없음", changed(FIXTURE, no_github_note("gamma")), ("githubFailed",), None),
            ("GitHub 을 일부 읽지 못한 사유", FIXTURE, ("githubPartly",), "githubSection"),
            ("짝 — 일부 사유 없음", changed(FIXTURE, no_github_note("beta")), ("githubPartly",), None),
            ("GitHub 을 아직 묻지 않음", only(FIXTURE, github=None), ("githubChecking",), "githubSection"),
            ("짝 — 물었음", FIXTURE, ("githubChecking",), None),
            ("열린 PR 없음", only(FIXTURE, prs=0), ("noOpenPrs",), "githubSection"),
            ("짝 — 열린 PR 있음", FIXTURE, ("noOpenPrs",), None),
            ("PR 표지", FIXTURE, ("prNumber",), "githubSection"),
            ("짝 — PR 없음", only(FIXTURE, prs=0), ("prNumber",), None),
        ]
        for name, seed, words, where in cases:
            with self.subTest(name):
                rc, out = check(seed, "home", poison_words=words)
                if where is None:
                    self.assertEqual(rc, 0, out)
                else:
                    self.assertNotEqual(rc, 0)
                    self.assertIn(f"at {where} (", out)
                    self.assertIn("view_home.js", out)


    def test_pr_chip_draws_each_part(self):                # 양성 대조 — PR 표지(설계 §8 「PR 표지」 · AC21 · 마지막 리뷰 I2)
        # 그 글이나 값을 글이 아닌 값으로 바꾼 사본에서, 그것을 그려야 하는 자료는 PR 표지(ui.js 의 prChip, 올리면 뜨는
        # 카드는 prCard)에서 터지고, 그리지 않아야 하는 짝은 통과한다. 픽스처의 열린 PR: #101 은 해결 안 된 스레드 2개와
        # 다 읽지 못함 · #103 은 auto-merge · merge queue 2번째 · 닫는 이슈 #31 · 라벨 ui · #105 는 초안. 모두 갱신 시각이 있다.
        def alpha_pr(number, **values):
            def change(s):
                next(p for p in repo_of(s, "alpha")["github"]["prs"] if p["number"] == number).update(values)
            return change

        def every_pr(**values):
            def change(s):
                for doc in s["docs"].values():
                    for repo in doc["repos"]:
                        for p in (repo.get("github") or {}).get("prs", []):
                            p.update(values)
            return change

        cases = [  # (이름, SEED, 바꾼 글, 터져야 하는 함수 | None)
            ("상태 — 열림", FIXTURE, ("prState.open",), "prChip"),
            ("상태 — 초안", FIXTURE, ("prState.draft",), "prChip"),
            ("짝 — 초안 없음", changed(FIXTURE, alpha_pr(105, draft=False)), ("prState.draft",), None),
            ("auto-merge", FIXTURE, ("autoMerge",), "prChip"),
            ("짝 — auto-merge 없음", changed(FIXTURE, every_pr(auto_merge=False)), ("autoMerge",), None),
            ("merge queue 위치", FIXTURE, ("queue",), "prChip"),
            ("짝 — merge queue 에 없음", changed(FIXTURE, every_pr(queue_position=None)), ("queue",), None),
            ("해결 안 된 스레드 — 다 읽지 못함", FIXTURE, ("threadsAtLeast",), "prChip"),
            ("짝 — 다 읽음", changed(FIXTURE, alpha_pr(101, threads_more=False)), ("threadsAtLeast",), None),
            ("해결 안 된 스레드", changed(FIXTURE, alpha_pr(101, threads_more=False)), ("threads",), "prChip"),
            ("짝 — 다 읽지 못한 것만", FIXTURE, ("threads",), None),
            ("짝 — 해결 안 된 스레드 없음", changed(FIXTURE, every_pr(threads_unresolved=0)), ("threads",), None),
            ("마지막 갱신 뒤 지난 시간", FIXTURE, ("ago",), "prChip"),
            ("짝 — 갱신 시각 없음", changed(FIXTURE, every_pr(updated_at=None)), ("ago",), None),
            ("올리면 뜨는 카드 — 닫는 이슈", FIXTURE, ("closes",), "prCard"),
            ("짝 — 닫는 이슈 없음", changed(FIXTURE, every_pr(closes=[])), ("closes",), None),
            ("올리면 뜨는 카드 — 라벨", changed(FIXTURE, alpha_pr(103, labels=[STRICT])), (), "prCard"),
            ("짝 — 카드가 없는 PR 의 라벨", changed(FIXTURE, alpha_pr(103, labels=[], closes=[])), ("closes",), None),
        ]
        for name, seed, words, where in cases:
            with self.subTest(name):
                rc, out = check(seed, "home", poison_words=words)
                if where is None:
                    self.assertEqual(rc, 0, out)
                else:
                    self.assertNotEqual(rc, 0)
                    self.assertIn(f"at {where} (", out)
                    self.assertIn("ui.js", out)

    def test_home_sections_keep_their_order(self):          # 절 차례 1 › 2 › 3 › 4(Task 14 리뷰 I1)
        # 두 절의 값을 함께 오염시키면 화면은 먼저 만드는 절에서 터진다 — 앞 절의 함수 이름은 있고 뒤 절의 이름은 없다.
        # 혼자 오염시켰을 때 뒤 절이 터지는 짝은 `test_home_draws_each_section` 에 있다.
        def t7(s):
            terminal_of(s, "t7").update(name=POISON)

        def e1(s):
            next(e for e in repo_of(s, "alpha")["roadmaps"][0]["epics"] if e["id"] == "E1").update(title=POISON)

        def t1(s):
            terminal_of(s, "t1").update(name=POISON)

        def both(a, b):
            return changed(FIXTURE, lambda s: (a(s), b(s)))
        cases = [  # (이름, SEED, 바꾼 글, 앞 절, 뒤 절)
            ("1 › 2", both(t7, e1), (), "waitingSection", "epicCard"),
            ("1 › 3", both(t7, t1), (), "waitingSection", "workingSection"),
            ("2 › 3", both(e1, t1), (), "epicCard", "workingSection"),
            ("3 › 4", changed(FIXTURE, t1), ("withCountAtLeast",), "workingSection", "githubSection"),
        ]
        for name, seed, words, first, later in cases:
            with self.subTest(name):
                rc, out = check(seed, "home", poison_words=words)
                self.assertNotEqual(rc, 0)
                self.assertIn(f"at {first} (", out)
                self.assertNotIn(f"at {later} (", out)


    def test_inbox_cases(self):                             # Task 15 — 계획이 정한 테스트
        cases = {"자료 전부": FIXTURE, "입력 대기 없음": only(FIXTURE, blocked=False),
                 "질문이 아닌 것만": only(FIXTURE, questions=False), "기다린 때를 모르는 것만": only(FIXTURE, since=None),
                 "고른 항목이 목록에 없음": dict(FIXTURE, pick="t-none"), "첫 수집 전": PENDING, "받은 자료 없음": NO_DATA}
        for name, seed in cases.items():
            with self.subTest(name):
                rc, out = check(seed, "inbox")
                self.assertEqual(rc, 0, out)


    def test_inbox_draws_the_waiting_sessions(self):        # 양성 대조 — 입력 대기 화면이 자료를 실제로 그린다(Task 15)
        # 자료의 값이나 글 하나를 글이 아닌 값으로 바꾼 사본에서, 그것을 그리는 자리가 터지면(rc != 0) 그 함수 이름이 점검이
        # 낸 호출 차례에 있다. 그것을 그리지 않아야 하는 짝은 통과한다(rc 0). 픽스처의 입력 대기는 waiting() 차례로
        # t7(12분) › t2(5분 · 질문) › lab/t8(기다린 때 모름)이고, 터미널 목록 차례(t2 › t7)와 다르다. 선택지가 붙는 것은 t2 뿐이다.
        # 함수 이름: row(목록) · detail(고른 항목) · question(선택지) · render(빈 목록) · machineMark(머신 표지).
        def picked(seed, address):
            return dict(seed, pick=address)

        def t2_options_older_than(machine_at):             # 이 컴퓨터의 수집 시각을 t2 가 기다리기 시작한 때보다 앞으로
            def change(s):
                s["docs"][""]["collected_at"] = "2026-12-23T03:54:00Z"
                if machine_at:
                    s["docs"]["lab"]["collected_at"] = machine_at
            return change

        def unread_alpha(s):                                # 앞 수집의 세션을 이은 레포(판정 C2)
            repo_of(s, "alpha")["sessions_unread"] = True

        def t2_question(s, i):
            return next(r for r in repo_of(s, "alpha")["sessions"] if r["pid"] == 1002)["question"]["questions"][i]

        def poison_second_question_label(s):                # 둘째 질문의 설명 없는 선택지 이름
            t2_question(s, 1)["options"][0]["label"] = POISON

        def single_select(s):
            t2_question(s, 1)["multi_select"] = False

        t2_first = changed(FIXTURE, lambda s: agent_of(s, "t7").update(since=None))   # t2 가 가장 오래 기다린 것이 된다
        cases = [  # (이름, SEED, 바꾼 글, 터져야 하는 함수 | None)
            # 목록 — 기다리는 세션 모두
            ("목록의 마지막(기다린 때 모름)", changed(FIXTURE, lambda s: terminal_of(s, "lab/t8").update(name=POISON)), (),
             "row"),
            ("짝 — 입력 대기 아님", changed(only(FIXTURE, blocked=False), lambda s: terminal_of(s, "lab/t8").update(name=POISON)),
             (), None),
            ("입력 대기 없음", only(FIXTURE, blocked=False), ("noWaiting",), "render"),
            ("짝 — 입력 대기 있음", FIXTURE, ("noWaiting",), None),
            # 고른 항목 — route.pick, 없거나 목록에 없으면 waiting() 의 첫 항목
            ("고른 항목의 선택지(pick = t2)", picked(FIXTURE, "t2"), ("option",), "question"),
            ("짝 — 고르지 않음(첫 항목 t7)", FIXTURE, ("option",), None),
            ("짝 — 목록에 없는 주소(첫 항목 t7)", picked(FIXTURE, "t-none"), ("option",), None),
            ("짝 — 입력 대기가 아닌 세션(첫 항목 t7)", picked(FIXTURE, "t1"), ("option",), None),
            ("첫 항목이 t2", t2_first, ("option",), "question"),
            ("고른 항목의 머신 표지(이 컴퓨터)", FIXTURE, ("thisComputer",), "detail"),
            # 선택지 — 질문마다, 여럿 고르는 질문이면 그 표시
            ("둘째 질문의 선택지", changed(picked(FIXTURE, "t2"), poison_second_question_label), (), "question"),
            ("짝 — 다른 항목을 고름", changed(FIXTURE, poison_second_question_label), (), None),
            ("여럿 고르는 질문", picked(FIXTURE, "t2"), ("multiSelect",), "question"),
            ("짝 — 하나만 고르는 질문뿐", changed(picked(FIXTURE, "t2"), single_select), ("multiSelect",), None),
            ("짝 — 수집이 입력 대기보다 앞", changed(picked(FIXTURE, "t2"), t2_options_older_than(None)), ("option",), None),
            ("짝 — 다른 머신의 수집만 뒤", changed(picked(FIXTURE, "t2"), t2_options_older_than("2026-12-23T03:59:50Z")),
             ("option",), None),
            ("짝 — 앞 수집의 세션을 이은 레포", changed(picked(FIXTURE, "t2"), unread_alpha), ("option",), None),
            ("짝 — 기다린 때 모름", picked(only(FIXTURE, since=None), "t2"), ("option",), None),
            # 버튼 — 선택지를 붙였을 때만 「미리보기에서 답하기」(판정 C18)
            ("선택지를 붙임", picked(FIXTURE, "t2"), ("answerInPreview",), "detail"),
            ("짝 — 선택지를 붙임", picked(FIXTURE, "t2"), ("preview",), None),
            ("질문이 아님", FIXTURE, ("preview",), "detail"),
            ("짝 — 질문이 아님", FIXTURE, ("answerInPreview",), None),
            ("질문이지만 선택지를 붙이지 않음", changed(picked(FIXTURE, "t2"), t2_options_older_than(None)), ("preview",),
             "detail"),
            ("짝 — 질문이지만 선택지를 붙이지 않음", changed(picked(FIXTURE, "t2"), t2_options_older_than(None)),
             ("answerInPreview",), None),
            ("터미널로 이동", FIXTURE, ("goToTerminal",), "detail"),
            # 첫 수집 전(리뷰 I4) — herdr 가 알린 입력 대기를 바로 그린다
            ("첫 수집 전의 목록", changed(PENDING, lambda s: terminal_of(s, "lab/t8").update(name=POISON)), (), "row"),
            ("첫 수집 전의 고른 항목(맨 위 줄이 고르는 t7)", picked(PENDING, "t7"), ("goToTerminal",), "detail"),
            ("짝 — 첫 수집 전에도 「불러오는 중」 이 없다", PENDING, ("loading",), None),
        ]
        for name, seed, words, where in cases:
            with self.subTest(name):
                rc, out = check(seed, "inbox", poison_words=words)
                if where is None:
                    self.assertEqual(rc, 0, out)
                else:
                    self.assertNotEqual(rc, 0)
                    self.assertIn(f"at {where} (", out)
                    self.assertIn("view_inbox.js", out)

    def test_inbox_list_keeps_the_waiting_order(self):      # 목록은 waiting() 차례 — 오래 기다린 순, 기다린 때 모름은 뒤(AC22)
        # 앞 항목의 이름(sessionName 에서 터짐)과 뒤 항목의 대기 사유(「입력 대기」 글 — waitLine 에서 터짐)를 함께 바꾸면
        # 목록은 앞 항목에서 먼저 터진다. 두 자리를 맞바꾼 짝으로 「이름이 사유보다 먼저 그려져서」 가 아님을 보인다.
        # 대기 사유를 없애려면 herdr 의 글(report.msg)과 수집기의 waiting_for 를 함께 비운다.
        def no_reason(s, address):
            term = terminal_of(s, address)
            term["report"].pop("msg", None)
            for doc in s["docs"].values():
                for repo in doc["repos"]:
                    for record in repo["sessions"]:
                        if record["pid"] == term["foreground"]["pid"]:
                            record["waiting_for"] = None

        def name_and_reason(named, reasonless):
            def change(s):
                terminal_of(s, named).update(name=POISON)
                if reasonless != "lab/t8":                  # lab/t8 은 본디 사유가 없다
                    no_reason(s, reasonless)
            return changed(FIXTURE, change)
        cases = [  # (이름, 이름을 바꾼 항목, 사유를 없앤 항목, 먼저 터지는 자리)
            ("t7 › t2", "t7", "t2", "sessionName"), ("t7 › t2 (맞바꿈)", "t2", "t7", "waitLine"),
            ("t2 › lab/t8", "t2", "lab/t8", "sessionName"), ("t2 › lab/t8 (맞바꿈)", "lab/t8", "t2", "waitLine"),
        ]
        for name, named, reasonless, first in cases:
            with self.subTest(name):
                rc, out = check(name_and_reason(named, reasonless), "inbox", poison_words=("reasonNone",))
                self.assertNotEqual(rc, 0)
                self.assertIn("at row (", out)
                self.assertIn(f"at {first} (", out)
                self.assertNotIn(f"at {'waitLine' if first == 'sessionName' else 'sessionName'} (", out)


    def test_sessions_cases(self):                          # Task 16 — 계획이 정한 테스트
        cases = {"자료 전부": FIXTURE, "세션 없음": only(FIXTURE, sessions=0), "레포 하나": only(FIXTURE, repos=1),
                 "수집 전(세션만 있음)": only(FIXTURE, docs=False), "수집기를 찾지 못한 머신": only(FIXTURE, missing=True),
                 "받은 자료 없음": NO_DATA}
        for name, seed in cases.items():
            with self.subTest(name):
                rc, out = check(seed, "sessions")
                self.assertEqual(rc, 0, out)


    # ---- Task 16 — 세션 화면(구현이 더한 시험) ----
    # 픽스처의 세션 화면 묶음과 줄(sessionGroups 차례):
    #   이 컴퓨터 alpha › 알파 정리   t1(리더, depth 0) · t2(t1 의 담당자 E2, depth 1)
    #   이 컴퓨터 alpha · 로드맵 없음  t3(부모 없는 담당자 — 모델 · effort · 컨텍스트를 읽지 못함)
    #   이 컴퓨터 beta › 베타 로드맵    t4(브랜치로 짐작한 E1 · 기록 둘)
    #   이 컴퓨터 beta · 로드맵 없음   t5(herdr 가 상태를 주지 않음) · t7
    #   lab gamma · 로드맵 없음        lab/t8(기다린 때 모름) · lab/t10(pane 이 없어 위치가 빈 칸이고 상태는 터미널의 것)
    # t6 은 herdr 가 상태를 주지 않고 수집기도 모르는 터미널이라 줄이 없다. 레포를 알 수 없는 세션은 없다.
    # 함수 이름: render(빈 화면) · roadmapHead · repoHead · strayHead(묶음 머리) · statusCell · roleCell · nameCell ·
    # placeCell · modelCell · contextCell · whereCell · previewButton · recordRows · row(머신 표지는 row 가 ui.js 의
    # machineMark 로 그린다).

    @staticmethod
    def stray(seed):                                         # 레포를 알 수 없는 이 컴퓨터의 세션 하나를 더한다
        def change(s):
            s["raw"]["terminals"].append({"address": "t11", "foreground": {"pid": 1011, "cwd": "/elsewhere"},
                                          "cwd": "/elsewhere", "labels": {}, "parent": None, "report": {}, "records": {}})
            s["raw"]["agents"].append({"address": "t11", "status": "working", "since": FIXTURE["now"] - 60000})
        return changed(seed, change)

    @staticmethod
    def record_of(s, pid):
        return next(r for doc in s["docs"].values() for repo in doc["repos"] for r in repo["sessions"] if r["pid"] == pid)

    def test_sessions_draw_each_column(self):              # 양성 대조 — 세션 화면이 자료를 실제로 그린다(Task 16)
        # 자료의 값이나 글 하나를 글이 아닌 값으로 바꾼 사본에서, 그것을 그리는 자리가 터지면(rc != 0) 그 함수 이름이
        # 점검이 낸 호출 차례에 있다. 그것을 그리지 않아야 하는 짝은 통과한다(rc 0).
        rec = self.record_of

        def fill_t3(context):                               # t3 의 모델 · effort(와 컨텍스트)를 읽은 것으로
            def change(s):
                rec(s, 1003).update(model="model-b", effort="low")
                if context:
                    rec(s, 1003)["context_tokens"] = 1000
            return change

        def epic_title(value):
            def change(s):
                next(e for e in repo_of(s, "alpha")["roadmaps"][0]["epics"] if e["id"] == "E2")["title"] = value
            return change

        no_labels = changed(FIXTURE, lambda s: [t["labels"].pop("role", None) for t in s["raw"]["terminals"]])
        no_conductor = changed(FIXTURE, lambda s: repo_of(s, "alpha")["roadmaps"][0].update(conductor_session=None))
        t5_reports = changed(FIXTURE, lambda s: s["raw"]["agents"].append({"address": "t5", "status": "working",
                                                                          "since": FIXTURE["now"] - 60000}))
        t8_since = changed(FIXTURE, lambda s: agent_of(s, "lab/t8").update(since=FIXTURE["now"] - 60000))
        no_panes = changed(FIXTURE, lambda s: s["raw"].update(panes=[]))
        t4_unguessed = changed(FIXTURE, lambda s: next(p for p in s["raw"]["panes"] if p["terminal"] == "t4")
                               .update(branch="main"))
        cases = [  # (이름, SEED, 바꾼 글, 터져야 하는 함수(들) | None)
            # 빈 화면
            ("세션 없음", only(FIXTURE, sessions=0), ("noSessions",), "render"),
            ("짝 — 세션 있음", FIXTURE, ("noSessions",), None),
            # 묶음 머리
            ("로드맵 묶음 머리", FIXTURE, ("groupHead",), "roadmapHead"),
            ("로드맵 묶음 머리의 레포 이름", changed(FIXTURE, lambda s: repo_of(s, "beta").update(name=STRICT)), (),
             "roadmapHead"),
            ("로드맵에 속하지 않은 세션", FIXTURE, ("noRoadmapGroup",), "repoHead"),
            ("레포를 알 수 없는 세션", self.stray(FIXTURE), ("noRepoGroup",), "strayHead"),
            ("짝 — 레포를 알 수 없는 세션 없음(이 컴퓨터의 열쇠 \"\" 가 null 로 이어진다)", FIXTURE, ("noRepoGroup",), None),
            # 상태와 지난 시간
            ("상태", FIXTURE, ("status.working",), "statusCell"),
            ("상태 — pane 이 없는 세션(lab/t10 — 쉬는 중은 이 줄뿐)", FIXTURE, ("status.idle",), "statusCell"),
            ("지난 시간", FIXTURE, ("minutes",), "statusCell"),
            ("상태 모름", FIXTURE, ("statusUnknown",), "statusCell"),
            ("짝 — 모든 세션이 상태를 알림", t5_reports, ("statusUnknown",), None),
            ("언제부터인지 모름", FIXTURE, ("sinceUnknown",), "statusCell"),
            ("짝 — 기다린 때를 모두 앎", t8_since, ("sinceUnknown",), None),
            # 역할
            ("리더", FIXTURE, ("role.conductor",), "roleCell"),
            ("짝 — 지휘 표지 없음", no_conductor, ("role.conductor",), None),
            ("담당자", FIXTURE, ("role.worker",), "roleCell"),
            ("짝 — 꼬리표 없음", no_labels, ("role.worker",), None),
            ("세션", FIXTURE, ("role.session",), "roleCell"),
            # 이름과 마지막 답의 첫 줄
            ("이름", changed(FIXTURE, lambda s: terminal_of(s, "t4").update(name=POISON)), (), "nameCell"),
            ("짝 — 줄이 없는 터미널의 이름", changed(FIXTURE, lambda s: terminal_of(s, "t6").update(name=POISON)), (), None),
            ("마지막 답의 첫 줄", changed(FIXTURE, lambda s: rec(s, 1004).update(last_line=POISON)), (), "nameCell"),
            # 머신 표지
            ("머신 표지", FIXTURE, ("thisComputer",), ("machineMark", "row")),
            # 맡은 곳
            ("리더의 로드맵", changed(FIXTURE, lambda s: repo_of(s, "alpha")["roadmaps"][0].update(title=POISON)), (),
             "placeCell"),
            ("로드맵 › 에픽", FIXTURE, ("place",), "placeCell"),
            ("짝 — 로드맵 없음", only(FIXTURE, roadmaps=0), ("place",), None),
            ("에픽 제목", changed(FIXTURE, epic_title(STRICT)), (), "placeCell"),
            ("브랜치로 짐작", FIXTURE, ("guessed",), "placeCell"),
            ("짝 — 짐작한 세션 없음", t4_unguessed, ("guessed",), None),
            # 모델과 effort · 컨텍스트
            ("모델과 effort", FIXTURE, ("modelEffort",), "modelCell"),
            ("모델 · effort 를 확인할 수 없음", FIXTURE, ("cannotTell",), "modelCell"),
            ("컨텍스트를 확인할 수 없음", changed(FIXTURE, fill_t3(False)), ("cannotTell",), "contextCell"),
            ("짝 — 모두 읽음", changed(FIXTURE, fill_t3(True)), ("cannotTell",), None),
            ("컨텍스트", FIXTURE, ("tokens",), "contextCell"),
            # 스페이스와 탭 — 둘 다 없으면 비운다
            ("위치", FIXTURE, ("where",), "whereCell"),
            ("짝 — pane 이 없음", no_panes, ("where",), None),
            # 미리보기
            ("미리보기", FIXTURE, ("preview",), "previewButton"),
            ("짝 — 세션 없음", only(FIXTURE, sessions=0), ("preview",), None),
            # 서브에이전트 · 백그라운드 기록
            ("기록", changed(FIXTURE, lambda s: terminal_of(s, "t4")["records"]["r2"].update(title=STRICT)), (),
             "recordRows"),
            # 첫 수집 전(리뷰 I4) — 세션 줄은 바로, 레포 · 기록이 드는 자리만 「불러오는 중」
            ("첫 수집 전의 세션 이름", changed(PENDING, lambda s: terminal_of(s, "t4").update(name=POISON)), (), "nameCell"),
            ("첫 수집 전의 묶음 머리", PENDING, ("loading",), "strayHead"),
            ("짝 — 첫 수집 전에는 「레포를 알 수 없는 세션」 이 아니다", PENDING, ("noRepoGroup",), None),
            ("첫 수집이 끝나지 않은 머신의 모델", self.stray(changed(FIXTURE, lambda s: s["docs"].pop("lab"))), ("loading",),
             "modelCell"),
            ("짝 — 자료를 받음", FIXTURE, ("loading",), None),
            ("짝 — 받은 자료가 없음", NO_DATA, ("loading",), None),
            ("받은 자료가 없는 세션은 「레포를 알 수 없는 세션」", NO_DATA, ("noRepoGroup",), "strayHead"),
            ("짝 — 줄이 없는 터미널의 기록",
             changed(FIXTURE, lambda s: terminal_of(s, "t6").update(records={"r9": {"app": "claude-code", "state": "working",
                                                                                     "title": STRICT}})), (), None),
        ]
        for name, seed, words, where in cases:
            with self.subTest(name):
                rc, out = check(seed, "sessions", poison_words=words)
                if where is None:
                    self.assertEqual(rc, 0, out)
                else:
                    self.assertNotEqual(rc, 0)
                    for fn in (where if isinstance(where, tuple) else (where,)):
                        self.assertIn(f"at {fn} (", out)
                    self.assertIn("view_sessions.js", out)

    def test_sessions_keep_their_order(self):              # 묶음 · 줄 차례(AC7 · §7)
        # 앞 자리와 뒤 자리를 함께 오염시키면 화면은 먼저 그리는 자리에서 터진다 — 앞 함수 이름은 있고 뒤 이름은 없다.
        # 뒤 자리만 오염시켰을 때 터지는 짝은 `test_sessions_draw_each_column` 에 있다.
        def name(address):
            return lambda s: terminal_of(s, address).update(name=POISON)

        def both(*changes, seed=FIXTURE):
            return changed(seed, lambda s: [c(s) for c in changes])

        def worker_first(s):                                # 터미널 목록에서 담당자 t2 를 리더 t1 앞으로
            terms = s["raw"]["terminals"]
            terms.insert(0, terms.pop(next(i for i, t in enumerate(terms) if t["address"] == "t2")))

        def team_conducted_by_t3(s):                       # alpha 의 둘째 로드맵(team)을 t3 이 지휘한다
            repo_of(s, "alpha")["roadmaps"][1]["conductor_session"] = "s-work-0003"

        def team_title(s):
            repo_of(s, "alpha")["roadmaps"][1]["title"] = STRICT

        cases = [  # (이름, SEED, 바꾼 글, 앞 자리, 뒤 자리)
            ("로드맵 › 그 레포의 로드맵에 속하지 않은 세션", both(name("t1")), ("noRoadmapGroup",), "nameCell", "repoHead"),
            ("레포 차례 alpha › beta", both(name("t3"), lambda s: repo_of(s, "beta").update(name=STRICT)), (),
             "nameCell", "roadmapHead"),
            ("머신 차례 이 컴퓨터 › lab", both(name("t7"), lambda s: repo_of(s, "gamma").update(name=STRICT)), (),
             "nameCell", "repoHead"),
            ("레포의 묶음 › 레포를 알 수 없는 세션", both(name("lab/t10"), seed=self.stray(FIXTURE)), ("noRepoGroup",),
             "nameCell", "strayHead"),
            ("로드맵은 받은 차례", both(team_conducted_by_t3, name("t1"), team_title), (), "nameCell", "roadmapHead"),
            ("리더 › 그 담당자(터미널 차례가 거꾸로여도)", both(worker_first, name("t1")), ("place",), "nameCell",
             "placeCell"),
        ]
        for name_, seed, words, first, later in cases:
            with self.subTest(name_):
                rc, out = check(seed, "sessions", poison_words=words)
                self.assertNotEqual(rc, 0)
                self.assertIn("view_sessions.js", out)
                self.assertIn(f"at {first} (", out)
                self.assertNotIn(f"at {later} (", out)

    def test_board_cases(self):                             # Task 17 — 계획이 정한 테스트
        cases = {"자료 전부": FIXTURE, "로드맵 없음": only(FIXTURE, roadmaps=0), "레포 하나": only(FIXTURE, repos=1),
                 "team 형식만": only(FIXTURE, layout="team"), "수집 전": only(FIXTURE, docs=False), "받은 자료 없음": NO_DATA}
        for name, seed in cases.items():
            with self.subTest(name):
                rc, out = check(seed, "board")
                self.assertEqual(rc, 0, out)

    # ---- Task 17 — 전체 보드(구현이 더한 시험) ----
    # 픽스처의 전체 보드(lanes 차례 — 레포 › 로드맵, 칸 안은 받은 차례):
    #   이 컴퓨터 alpha › 알파 정리   대기 E5 · 설계 E3 · 계획 E4 · 구현 E2(t2 — 입력 대기) · E7 · 완료 E1 · E8(머지 2 / 브랜치 1)
    #                                 칸 밖 E6(사유 있음). GitHub 사유 없음 — 머지 수는 그대로.
    #   이 컴퓨터 alpha › 알파 팀 작업  team 형식 — 이름과 글 한 줄
    #   이 컴퓨터 beta › 베타 로드맵    대기 E3 · 구현 E1(t4 — 턴 종료 · 브랜치로 짐작) · E2. GitHub 사유 있음 — 「이상」
    #   lab gamma › 감마 이전          대기 E2 · 구현 E1. GitHub 사유 있음 — 「이상」
    # 함수 이름: render(빈 화면) · repoHead · laneHead · teamLine · columnHead · cardHead · stageLine · mergeLine ·
    # ownerLine · unknownLine(머신 표지는 repoHead 가 ui.js 의 machineMark 로 그린다).

    @staticmethod
    def epic_of(s, repo, epic_id, roadmap=0):
        return next(e for e in repo_of(s, repo)["roadmaps"][roadmap]["epics"] if e["id"] == epic_id)

    @staticmethod
    def no_github_notes(s):                                 # GitHub 사유를 모두 뺀다(어느 레포도 「이상」 이 아니다)
        for doc in s["docs"].values():
            doc["problems"] = [p for p in doc["problems"] if p["part"] != "github"]

    def test_board_draws_each_part(self):                  # 양성 대조 — 전체 보드가 자료를 실제로 그린다(Task 17)
        # 자료의 값이나 글 하나를 글이 아닌 값으로 바꾼 사본에서, 그것을 그리는 자리가 터지면(rc != 0) 그 함수 이름이
        # 점검이 낸 호출 차례에 있다. 그것을 그리지 않아야 하는 짝은 통과한다(rc 0). 이 시험이 START "board" 로
        # view_board.js 에서 터지는 것이 main.js 의 VIEWS 에 보드가 이어져 있다는 확인이기도 하다.
        rec = self.record_of
        ep = self.epic_of

        def set_epic(repo, epic_id, roadmap=0, **values):
            return changed(FIXTURE, lambda s: ep(s, repo, epic_id, roadmap).update(values))

        over_cut = set_epic("beta", "E1", merged=2, total=1)          # beta 는 GitHub 사유가 있다 — 넘음 + 이상
        t4_unguessed = changed(FIXTURE, lambda s: next(p for p in s["raw"]["panes"] if p["terminal"] == "t4")
                               .update(branch="main"))
        t2_silent = changed(FIXTURE, lambda s: silence(s, "t2"))
        no_e6 = changed(FIXTURE, lambda s: repo_of(s, "alpha")["roadmaps"][0].update(
            epics=[e for e in repo_of(s, "alpha")["roadmaps"][0]["epics"] if e["id"] != "E6"]))
        # team 형식의 에픽이 칸 밖으로 그려지면 사유에서 터진다(제목 · 번호는 옆줄이 그리므로 오염시키지 않는다).
        team_poisoned = changed(FIXTURE, lambda s: [e.update(stage="알 수 없음", reason=STRICT)
                                                    for e in repo_of(s, "alpha")["roadmaps"][1]["epics"]])
        cases = [  # (이름, SEED, 바꾼 글, 터져야 하는 함수(들) | None)
            # 빈 화면
            ("로드맵 없음", only(FIXTURE, roadmaps=0), ("noRoadmaps",), "render"),
            ("짝 — 로드맵 있음", FIXTURE, ("noRoadmaps",), None),
            ("짝 — 받은 자료가 없음(리뷰 I5)", NO_DATA, ("noRoadmaps",), None),
            ("짝 — 첫 수집 전", PENDING, ("noRoadmaps",), None),
            ("첫 수집 전(리뷰 I4)", PENDING, ("loading",), "render"),
            ("짝 — 자료를 받음", FIXTURE, ("loading",), None),
            ("짝 — 받은 자료가 없음", NO_DATA, ("loading",), None),
            # 레포 머리
            ("레포 이름", changed(FIXTURE, lambda s: repo_of(s, "beta").update(name=STRICT)), (), "repoHead"),
            ("머신 표지", FIXTURE, ("thisComputer",), ("machineMark", "repoHead")),
            # 줄 머리 · team 형식
            ("로드맵 제목", changed(FIXTURE, lambda s: repo_of(s, "gamma")["roadmaps"][0].update(title=POISON)), (),
             "laneHead"),
            ("team 형식 로드맵", FIXTURE, ("teamNotYet",), "teamLine"),
            ("짝 — team 형식 없음", only(FIXTURE, roadmaps=1), ("teamNotYet",), None),
            ("짝 — team 형식의 에픽은 그리지 않는다", team_poisoned, (), None),
            # 칸 머리
            ("칸 머리", FIXTURE, ("columns.plan",), "columnHead"),
            # 카드
            ("에픽 번호", set_epic("alpha", "E5", id=POISON), (), "cardHead"),
            ("에픽 제목", set_epic("gamma", "E2", title=STRICT), (), "cardHead"),
            ("머지 수", FIXTURE, ("prs",), "mergeLine"),
            ("머지 수 — 넘음", FIXTURE, ("prsOver",), "mergeLine"),
            ("머지 수 — 이상", FIXTURE, ("prsAtLeast",), "mergeLine"),
            ("짝 — GitHub 사유 없음", changed(FIXTURE, self.no_github_notes), ("prsAtLeast",), None),
            ("머지 수 — 넘음 + 이상", over_cut, ("prsOverAtLeast",), "mergeLine"),
            ("짝 — 넘음 + 이상인 에픽 없음", FIXTURE, ("prsOverAtLeast",), None),
            ("짝 — 넘음은 GitHub 사유가 없는 레포에만", over_cut, ("prsOver",), "mergeLine"),
            # 맡은 세션
            ("맡은 세션의 상태", FIXTURE, ("status.done",), "ownerLine"),
            ("맡은 세션의 모델", changed(FIXTURE, lambda s: rec(s, 1002).update(model=STRICT)), (), "ownerLine"),
            ("모델을 확인할 수 없음", changed(FIXTURE, lambda s: rec(s, 1004).update(model=None)), ("cannotTell",),
             "ownerLine"),
            ("짝 — 맡은 세션의 모델을 모두 읽음", FIXTURE, ("cannotTell",), None),
            ("상태 모름", t2_silent, ("statusUnknown",), "ownerLine"),
            ("짝 — 맡은 세션이 모두 상태를 알림", FIXTURE, ("statusUnknown",), None),
            ("브랜치로 짐작", FIXTURE, ("guessed",), "ownerLine"),
            ("짝 — 짐작한 세션 없음", t4_unguessed, ("guessed",), None),
            ("짝 — 맡은 세션이 아닌 세션의 모델", changed(FIXTURE, lambda s: rec(s, 1001).update(model=STRICT)), (), None),
            # 칸 밖의 에픽
            ("알 수 없음", FIXTURE, ("unknownStage",), "unknownLine"),
            ("알 수 없음의 사유", set_epic("alpha", "E6", reason=STRICT), (), "unknownLine"),
            ("알 수 없음 — 사유가 없으면 받은 단계 낱말", set_epic("alpha", "E6", reason=None, stage=STRICT), (), "unknownLine"),
            ("짝 — 칸 밖의 에픽 없음", no_e6, ("unknownStage",), None),
        ]
        for name, seed, words, where in cases:
            with self.subTest(name):
                rc, out = check(seed, "board", poison_words=words)
                if where is None:
                    self.assertEqual(rc, 0, out)
                else:
                    self.assertNotEqual(rc, 0)
                    for fn in (where if isinstance(where, tuple) else (where,)):
                        self.assertIn(f"at {fn} (", out)
                    self.assertIn("view_board.js", out)

    def test_board_keeps_its_order(self):                  # 레포 › 로드맵 · 칸 · 칸 안의 차례(AC7)
        # 앞 자리와 뒤 자리를 함께 오염시키면 화면은 먼저 그리는 자리에서 터진다 — 앞 함수 이름은 있고 뒤 이름은 없다.
        # 뒤 자리만 오염시켰을 때 터지는 짝은 `test_board_draws_each_part` 에 있다.
        ep = self.epic_of

        def both(*changes):
            return changed(FIXTURE, lambda s: [c(s) for c in changes])

        def title(repo, epic_id, roadmap=0):
            return lambda s: ep(s, repo, epic_id, roadmap).update(title=STRICT)

        cases = [  # (이름, SEED, 바꾼 글, 앞 자리, 뒤 자리)
            ("레포 차례 alpha › beta", both(title("alpha", "E8"), lambda s: repo_of(s, "beta").update(name=STRICT)), (),
             "cardHead", "repoHead"),
            ("머신 차례 이 컴퓨터 › lab", both(title("beta", "E2"), lambda s: repo_of(s, "gamma").update(name=STRICT)), (),
             "cardHead", "repoHead"),
            ("로드맵은 받은 차례", both(title("alpha", "E1"), lambda s: repo_of(s, "alpha")["roadmaps"][1].update(title=STRICT)),
             (), "cardHead", "laneHead"),
            ("칸 차례 — 대기 › 완료", both(title("alpha", "E5")), ("columns.done",), "cardHead", "columnHead"),
            ("칸 안은 받은 차례 — E2 › E7",
             both(lambda s: self.record_of(s, 1002).update(model=STRICT), title("alpha", "E7")), (), "ownerLine", "cardHead"),
            ("칸 밖의 에픽은 칸 다음", FIXTURE, ("columns.done", "unknownStage"), "columnHead", "unknownLine"),
        ]
        for name_, seed, words, first, later in cases:
            with self.subTest(name_):
                rc, out = check(seed, "board", poison_words=words)
                self.assertNotEqual(rc, 0)
                self.assertIn("view_board.js", out)
                self.assertIn(f"at {first} (", out)
                self.assertNotIn(f"at {later} (", out)


if __name__ == "__main__":
    unittest.main()

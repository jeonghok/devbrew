#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lookout 화면 점검 — 자료를 미리 넣은 사본에 `herdr-app check`(Lookout AC10 의 점검 길).

도우미 `check(seed, start, break_main=False)` 는 mod 원본을 임시 herdr 홈(`HERDR_APP_HOME`, TMPDIR 아래)의
`mods/lookout` 에 복사하고, 그 사본의 `seed.js` 를 `SEED` · `START` 로 바꿔 쓴 뒤 `herdr-app check <사본>` 을 돌린다.
원본 폴더와 사용자의 herdr 홈은 읽지도 쓰지도 않는다 — 점검은 대상 폴더에 `gpui-kit.d.ts` · `jsconfig.json` 을 써
넣는다. 뒤 과제가 화면마다 이 도우미로 시험을 더한다. `herdr-app` 이 없는 기기에서는 점검 시험을 건너뛴다.

`Check` 의 시험은 계획이 정한 테스트다(Lookout 화면 껍데기 계획 Task 4 · Task 13 의 `test_frame_cases`). 도우미 ·
`EMPTY` · `test_collected_data_reaches_the_frame` 은 구현이 더했다.

`only(seed, **바꿀 것)` — 픽스처의 깊은 사본에서 일부만 바꾼 SEED(판정 C20 — 기본값은 모두 「바꾸지 않음」):
- `blocked=True`         False 면 herdr 가 알린 `blocked` 상태를 모두 `working` 으로 바꾼다(입력 대기 없음).
- `missing=False`        True 면 머신 `lab` 의 수집 결과를 빼고 `missing` 에 `lab` 을 싣는다(수집기를 찾지 못한 머신).
- `schema=None`          수가 오면 모든 수집 결과의 `schema` 를 그 수로.
- `docs=True`            False 면 수집 결과를 모두 뺀다(첫 수집 전).
- `unread_sessions=False` True 면 이 컴퓨터의 첫 레포의 `sessions` 를 비우고 `part: "sessions"` 사유 한 줄을 싣는다.
- `blank_repo=False`     True 면 이 컴퓨터의 첫 레포를 수집기의 `blank_repo` 꼴(이름 · 맨 위 폴더 · 로드맵 · 세션 · GitHub
                         없음, 받은 폴더는 그대로)로 바꾸고 사유 둘(`roadmap` · `sessions`, `repo` 는 받은 첫 폴더 · `ref` 는 "")을 싣는다.
                         GitHub 을 물은 수집이라 `github_state` 는 "failed" 이고 `github` 사유 한 줄도 싣는다(판정 C17 의 수집기 꼴).
사유 글은 지어낸 값이다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_mod_check.py
"""
from __future__ import annotations

import copy as _copy
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MOD = "plugins/spec-distill/herdr/lookout"
FIXTURE = json.loads((Path(__file__).resolve().parent / "fixtures" / "lookout" / "seed.json").read_text(encoding="utf-8"))
EMPTY = {"raw": {"terminals": [], "agents": [], "panes": [], "spaces": []}, "docs": {}, "missing": [],
         "now": FIXTURE["now"]}
BREAK = '\nthrow new Error("점검 시험이 일부러 깨뜨린 화면");\n'
POISON = {"점검 시험이 넣은 글이 아닌 값": True}       # 화면이 글로 그리면 그리기가 터지는 값


def only(seed: dict, *, blocked: bool = True, missing: bool = False, schema: int | None = None, docs: bool = True,
         unread_sessions: bool = False, blank_repo: bool = False) -> dict:
    """머리 주석의 「only」 를 보라. 넘긴 seed 는 고치지 않는다."""
    out = _copy.deepcopy(seed)
    if not blocked:
        for a in out["raw"]["agents"]:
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
    return out


def check(seed: dict, start: str, break_main: bool = False, poison_words: tuple = ()):
    """(종료 코드, 점검의 stdout + stderr). `poison_words` 에 든 `W` 의 열쇠는 사본의 words.js 에서 글이 아닌 값
    (함수면 그 값을 내는 함수)으로 바꾼다 — 그 글을 그리는 갈래를 타면 점검이 터진다(글자는 보지 않는다)."""
    tmp = tempfile.mkdtemp(prefix="lookout-check-")
    try:
        home = Path(tmp) / "home"
        copy = home / "mods" / "lookout"
        shutil.copytree(ROOT / MOD, copy)
        (copy / "seed.js").write_text("export const SEED = %s;\nexport const START = %s;\n"
                                      % (json.dumps(seed, ensure_ascii=False), json.dumps(start)), encoding="utf-8")
        if break_main:
            with (copy / "main.js").open("a", encoding="utf-8") as f:
                f.write(BREAK)
        if poison_words:
            with (copy / "words.js").open("a", encoding="utf-8") as f:
                f.write("\nfor (const k of %s) { const p = %s; W[k] = typeof W[k] === \"function\" ? () => p : p; }\n"
                        % (json.dumps(list(poison_words)), json.dumps(POISON, ensure_ascii=False)))
        env = dict(os.environ, HERDR_APP_HOME=str(home))
        done = subprocess.run(["herdr-app", "check", str(copy)], env=env, capture_output=True, text=True, timeout=120)
        return done.returncode, done.stdout + done.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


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
                rc, out = check(seed, "home")
                self.assertNotEqual(rc, 0)
                self.assertIn("frame.js", out)                 # 다른 데서 터진 것이 아니라 틀이 그 값을 그리다 터졌다
        # 짝 — 떠 있는 블록은 숫자 셋만 그리므로 같은 자료로도 터지지 않는다(블록이 틀을 그리면 이 줄이 실패한다).
        rc, out = check(cases["레포 이름"], "float")
        self.assertEqual(rc, 0, out)

    def test_repo_and_roadmap_notes_are_drawn(self):       # 양성 대조 — 옆줄의 레포 · 로드맵 알림(지휘 판정 R-T13a)
        # 그 글을 글이 아닌 값으로 바꾼 사본에서, 그 알림이 나와야 하는 자료는 틀(frame.js)에서 터지고(rc != 0),
        # 나오지 않아야 하는 짝은 통과한다(rc 0). 「앞 값을 이음」 두 자료는 store.accept 가 앞 수집을 이을 때 붙이는
        # 표시(로드맵 `stale` · 레포의 `sessions_unread` 와 남은 세션)를 SEED 의 수집 결과에 바로 실은 시험 자료다
        # — SEED 넣기는 앞 수집 없이 accept 하나라 그 표시가 저절로 생기지 않는다.
        def edited(change):
            seed = _copy.deepcopy(FIXTURE)
            change(seed["docs"][""])
            return seed

        def stale_roadmap(doc):
            doc["repos"][0]["roadmaps"][0]["stale"] = True

        def kept_sessions(doc):                             # 세션을 싣지 못했는데 앞 수집의 세션이 남았다
            repo = doc["repos"][0]
            doc["problems"].append({"repo": repo["folders"][0], "part": "sessions", "ref": "",
                                    "reason": "worktree 목록을 읽지 못했다 — 시험이 지어낸 사유"})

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


if __name__ == "__main__":
    unittest.main()

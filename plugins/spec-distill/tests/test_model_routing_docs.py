#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""지휘 지침의 모델 고르기와 `review_model` 삭제(설계 docs/superpowers/specs/2026-12-06-model-routing-design.md
§5 · §10 · §11 — AC5 · AC6 · AC11 일부).

- 부재: 옛 키 이름이 해결자 · 지휘 문서 · 지휘 skill · README · 테스트(이 파일 제외) · 옛 로드맵 머리말에 없다.
  CHANGELOG 와 `docs/superpowers/` 의 지난 기록은 뺀다. 코퍼스는 `git ls-files` 로 모은다(심볼릭 링크 포함).
- 존재 짝: 지휘 문서 「모델 고르기」 절의 새 문장 · 세션을 띄우는 줄의 `--model <모델> --effort <강도>` ·
  지휘의 담당자 대체 틀(hc 가 없을 때의 하위 agent — 설계 §5 스물한째 자리)이 Agent 호출의 두 칸에 싣는다는 문장.
- 부재 검사마다 양성 대조(그 글을 코퍼스 사본에 넣으면 잡힌다)를 둔다 — 부재 검사만으로는 파일을 통째로 지워도 통과한다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_model_routing_docs.py -v
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SELF = "plugins/spec-distill/tests/test_model_routing_docs.py"
SCRIPTS = ROOT / "plugins" / "spec-distill" / "scripts"
CD = "plugins/spec-distill/references/conductor-dispatch.md"
OLD_ROADMAP = "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md"
OLD_KEY = "review" + "_model"  # 이 파일만 코퍼스에서 빠지지만, 글자를 한 곳에 모아 둔다

sys.path.insert(0, str(SCRIPTS))
import repo_defaults as rd  # noqa: E402  # type: ignore[import-not-found]


def ls_files(*specs: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "--", *specs], cwd=ROOT, capture_output=True,
                         text=True, encoding="utf-8", check=True).stdout
    return [p for p in out.splitlines() if p]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def frontmatter(text: str) -> str:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def corpus() -> dict[str, list[str]]:
    """자리 이름 → 파일 목록. 테스트 폴더는 바이트로 읽는다(글이 아닌 준비물이 섞여 있다)."""
    return {
        "해결자": ls_files("shared/settings/repo_defaults.py", "plugins/*/scripts/repo_defaults.py"),
        "지휘 문서": ls_files("plugins/spec-distill/references/conduct*.md",
                          "plugins/spec-distill/references/roadmap-ontology.md"),
        "지휘 skill": ls_files("plugins/spec-distill/skills/epic-conductor/*"),
        "README": ls_files("plugins/*/README.md"),
        "테스트": [p for p in ls_files("plugins/*/tests/*", "shared/tests/*") if p != SELF],
    }


def hits(token: str, files: list[str], override: dict[str, bytes] | None = None) -> list[str]:
    want = token.encode("utf-8")
    found = []
    for rel in files:
        data = (override or {}).get(rel)
        if data is None:
            path = ROOT / rel
            if not path.is_file():
                continue
            data = path.read_bytes()
        if want in data:
            found.append(rel)
    return found


def model_block(text: str) -> str:
    """conductor-dispatch 의 「모델 고르기」 절 — 머리 줄부터 「걸음표에는 칸을 더하지 않는다」 줄 앞까지."""
    m = re.search(r"^\*\*모델 고르기\.\*\*\n(.*?)^걸음표에는 칸을 더하지 않는다", text, re.S | re.M)
    return m.group(1) if m else ""


def spawn_fence(text: str) -> str:
    """「띄우는 명령의 꼴」 머리 뒤 첫 text 펜스의 본문."""
    m = re.search(r"\*\*띄우는 명령의 꼴\.\*\*.*?^```text\n(.*?)^```", text, re.S | re.M)
    return m.group(1) if m else ""


PRESENT = (
    "등급 모듈을 읽어 모델과 추론 강도를 싣는다",
    "계획 담당자는 최상",
    "구현 담당자는 센",
    "머지 준비 담당자는 센",
    "기본 등급에서 옮겼을 때만 어느 담당자를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다",
    "가벼운 등급은 사람이 명시한 일에만 쓴다",
    "한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다",
    # 설정을 읽지 못했을 때 — 빈 칸을 채우거나 모델 이름을 짐작하지 않고 두 칸을 뺀다
    "등급 모듈이 값을 내지 못하면(설정을 읽지 못함) 두 칸을 빼고 띄우고 그 사유 줄을 보인다",
    # 지휘의 담당자 대체 틀(설계 §5 스물한째 자리) — hc 가 없을 때의 하위 agent 도 두 칸에 싣는다
    "하위 agent 는 Agent 호출의 `model` · `effort` 칸에 싣는다",
    "hc 가 없어 하위 agent 로 보낼 때도 같다",
    # 2026-12-23 leader-model-cap — 바로 위 세션이 아니라 맨 위 리더와 비교하고, 예외는 사용자가 말한 일뿐이다
    "맨 위 리더의 모델과 비교한다",
    "모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣는다",
    "올리지 않고 사용자에게 묻는다(담당자는 멈춰 돌려보낸다)",
    "모듈이 낮추지 않으면 등급 표와 한 칸 위 올리기가 그대로다",
)
ABSENT_CD = (
    "모델 이름은 문서에 박지 않는다",
    "생각 깊이는 다루지 않고",
    "역할에 맞는 모델을 이름으로",
    "등급은 넷이다",
)


class ReviewModelGone(unittest.TestCase):
    """AC5 — 옛 키 이름이 남은 자리가 없다."""

    def test_corpus_is_real(self):
        c = corpus()
        must = {
            "해결자": "shared/settings/repo_defaults.py",
            "지휘 문서": CD,
            "지휘 skill": "plugins/spec-distill/skills/epic-conductor/SKILL.md",
            "README": "plugins/spec-distill/README.md",
            "테스트": "plugins/spec-distill/tests/test_conducting_reference.sh",
        }
        for place, rel in must.items():
            self.assertIn(rel, c[place], "%s 코퍼스에 %s 가 없다 — 경로 꼴이 틀렸다" % (place, rel))
        # 심볼릭 링크로 싣는 해결자 사본도 코퍼스에 든다(Grep · Glob 은 건너뛴다)
        self.assertIn("plugins/spec-distill/scripts/repo_defaults.py", c["해결자"])
        self.assertGreaterEqual(len(c["지휘 문서"]), 10)
        self.assertGreaterEqual(len(c["테스트"]), 100)
        self.assertNotIn(SELF, c["테스트"])

    def test_absent_everywhere(self):
        for place, files in corpus().items():
            self.assertEqual(hits(OLD_KEY, files), [], "%s 에 옛 키 이름이 남았다" % place)

    def test_absent_positive_control(self):
        """같은 판정기가 넣은 글을 잡는다 — 자리마다 한 파일에 옛 키 이름을 넣은 사본."""
        for place, files in corpus().items():
            target = files[0]
            data = (ROOT / target).read_bytes() + ("\n%s: opus\n" % OLD_KEY).encode("utf-8")
            self.assertEqual(hits(OLD_KEY, files, {target: data}), [target], "양성 대조: %s" % place)

    def test_old_roadmap_frontmatter(self):
        fm = frontmatter(read(OLD_ROADMAP))
        self.assertIn("type: roadmap", fm, "머리말을 읽지 못했다 — 부재 검사가 공허하다")
        self.assertFalse(OLD_KEY in fm, "옛 로드맵 머리말에 옛 키 이름이 남았다")
        self.assertIn(OLD_KEY, frontmatter(read(OLD_ROADMAP).replace(
            "type: roadmap\n", "type: roadmap\n%s: opus\n" % OLD_KEY, 1)), "양성 대조: 머리말에 넣으면 잡힌다")

    def test_old_roadmap_resolves(self):
        """옛 로드맵 머리말을 해결자가 모르는 키로 멈추지 않는다(설계 §10).

        해결자 CLI 의 `get --roadmap` 은 로드맵을 기본 브랜치 판에서 읽어 머지 전 브랜치에선 이 고침을 보지 못한다 —
        작업 트리의 글을 roadmap_text 로 넘겨 같은 합치기를 돌린다. 사용자 설정 폴더는 빈 임시 폴더로 막는다."""
        text = read(OLD_ROADMAP)
        with tempfile.TemporaryDirectory() as cfg:
            old = os.environ.get("CLAUDE_CONFIG_DIR")
            os.environ["CLAUDE_CONFIG_DIR"] = cfg
            try:
                out = rd.resolve(str(ROOT), roadmap=OLD_ROADMAP, roadmap_text=text)
                self.assertEqual(out["errors"], [], "해결자가 옛 로드맵 머리말에서 멈춘다")
                self.assertEqual(out["values"]["test_command"], "bash tools/suite/run-all.sh")
                bad = text.replace("type: roadmap\n", "type: roadmap\n%s: opus\n" % OLD_KEY, 1)
                errs = rd.resolve(str(ROOT), roadmap=OLD_ROADMAP, roadmap_text=bad)["errors"]
                self.assertTrue(any("모르는 키" in e and OLD_KEY in e for e in errs),
                                "양성 대조: 옛 키를 넣으면 해결자가 모르는 키로 멈춘다 — %s" % errs)
                r = subprocess.run([sys.executable, str(SCRIPTS / "repo_defaults.py"), "roadmap-check", OLD_ROADMAP],
                                   cwd=ROOT, env=dict(os.environ), capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(r.returncode, 0, "roadmap-check → rc %d: %s" % (r.returncode, r.stderr))
            finally:
                if old is None:
                    os.environ.pop("CLAUDE_CONFIG_DIR", None)
                else:
                    os.environ["CLAUDE_CONFIG_DIR"] = old

    def test_resolver_rejects_old_key(self):
        """해결자 키 목록 · 기본값에 없고, 레포 층에 적으면 모르는 키로 멈춘다(옛 이름을 읽는 이행 기간은 없다)."""
        self.assertNotIn(OLD_KEY, rd.KEYS + rd.ROADMAP_LAYER_KEYS + rd.TEXT_KEYS + tuple(rd._DEFAULTS))
        with self.assertRaises(rd.SettingsError) as c:
            rd.check_layer({OLD_KEY: "opus"}, "repo")
        self.assertEqual(c.exception.kind, "unknown_key")


class ConductorModelSection(unittest.TestCase):
    """AC6 · AC11 — conductor-dispatch 「모델 고르기」 절과 세션을 띄우는 줄."""

    def setUp(self):
        self.text = read(CD)
        self.block = model_block(self.text)

    def test_block_found(self):
        self.assertGreater(len(self.block), 200, "「모델 고르기」 절을 찾지 못했다")

    def test_present_once_in_block(self):
        for lit in PRESENT:
            self.assertEqual(self.block.count(lit), 1, "「모델 고르기」 절에 「%s」 가 정확히 한 번" % lit)

    def test_absent_in_file(self):
        for lit in ABSENT_CD:
            self.assertFalse(lit in self.text, "옛 문장 「%s」 가 남았다" % lit)

    def test_absent_positive_control(self):
        for lit in ABSENT_CD:
            mutated = self.text.replace("**모델 고르기.**\n", "**모델 고르기.**\n\n- %s\n" % lit, 1)
            self.assertNotEqual(mutated, self.text)
            self.assertTrue(lit in mutated, "양성 대조: 「%s」 를 넣으면 잡힌다" % lit)

    def test_wrong_tier_is_caught(self):
        """값 축: 계획 · 구현 · 머지 준비 담당자의 등급을 바꾸면 존재 검사가 RED."""
        for old, new in (("계획 담당자는 최상", "계획 담당자는 센"), ("구현 담당자는 센", "구현 담당자는 표준"),
                         ("머지 준비 담당자는 센", "머지 준비 담당자는 표준")):
            self.assertEqual(self.block.count(old), 1, "바꾸기 전 글에 「%s」 가 있어야 대조가 뜻이 있다" % old)
            mutated = model_block(self.text.replace(old, new))
            self.assertEqual(mutated.count(old), 0, "양성 대조: %s → %s" % (old, new))

    def test_moved_out_of_block_is_caught(self):
        """위치 축: 문장을 절 밖으로 옮기면 절 안 존재 검사가 RED."""
        lit = PRESENT[0]
        self.assertEqual(self.block.count(lit), 1, "옮기기 전 절에 있어야 대조가 뜻이 있다")
        moved = self.text.replace(lit, "", 1) + "\n" + lit + "\n"
        self.assertTrue(lit in moved)
        self.assertEqual(model_block(moved).count(lit), 0)

    def test_spawn_line(self):
        fence = spawn_fence(self.text)
        self.assertIn("hc run --bg --json", fence, "띄우는 명령 펜스를 찾지 못했다")
        self.assertIn('claude --model <모델> --effort <강도> "', fence)
        self.assertNotRegex(fence, r"claude\s+-p\b", "헤드리스로 띄우지 않는다")

    def test_spawn_line_positive_control(self):
        self.assertIn('claude --model <모델> --effort <강도> "', spawn_fence(self.text),
                      "바꾸기 전 펜스에 있어야 대조가 뜻이 있다")
        for bad in ('claude --model <모델> "', 'claude -p --model <모델> --effort <강도> "',
                    'claude --effort <강도> --model <모델> "'):
            mutated = self.text.replace('claude --model <모델> --effort <강도> "', bad, 1)
            fence = spawn_fence(mutated)
            caught = 'claude --model <모델> --effort <강도> "' not in fence or re.search(r"claude\s+-p\b", fence)
            self.assertTrue(caught, "양성 대조: %s" % bad)


SKILL_SR = "plugins/spec-distill/skills/spec-review/SKILL.md"
BH = "plugins/spec-distill/references/brief-handoff.md"
EH = "plugins/spec-distill/references/epic-handoff.md"
# 넘김 글의 superpowers 낱말 읽기(설계 §6 · AC11 · AC12 · 610572c4#r1.1). 네 자리가 문장 다섯을 이 차례로 싣는다(에픽 넘김 줄 둘은 셋째 문장만 글자가 다르다) —
# 낱말 읽기 → 등급 모듈 두 칸(못 읽으면 사유 줄) → 등급 옮기기 규칙 → 가벼운 등급 → 리더 모델보다 높은 모델.
# 둘째 문장의 플러그인 루트만 자리마다 다르다 — 넘김 줄 · 지시 파일은 `${CLAUDE_PLUGIN_ROOT}`, 지휘 틀은 `"<SD>"`.
# 한 줄 인라인 코드(다음 단계 줄 · 에픽 넘김 줄)에 실리므로 역따옴표가 없고, 꺾쇠 자리표도 없다
# (다음 단계 줄 · 에픽 넘김 줄 · 지휘 틀은 꺾쇠를 치환할 자리표로 읽는다 — 등급 키는 괄호에 풀어 둔다).
READ_WORDS = ("superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센"
              "(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), "
              "most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.")
# 첫 문장 안의 구절 — superpowers 의 「standard model」 을 등급 키 standard(표준)로 읽어 SDD 리뷰어를 센 아래로 내리지 않게 한다
STD_NOT_KEY = "(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다)"
LOAD_TIER = ("하위 agent 를 띄울 때마다 python3 {root}/scripts/model_tier.py tier 뒤에 "
             "등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 "
             "--leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 "
             "그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다).")
# AC11 — 등급 고르기 규칙(기본 등급 · 모델이 옮기고 이유 한 줄). 지휘 「모델 고르기」 절의 비슷한 문장과 글자가 다르고,
# 그 절의 count == 1 락(PRESENT)은 절 범위 안에서만 센다 — 틀 펜스의 이 문장과 겹치지 않는다.
TIER_MOVE = ("기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 "
             "옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 한 줄 알린다.")
# brief 지시 파일의 셋째 문장 — 알릴 것(옮기기 전 등급 · 고른 등급 · 이유)만 적고 줄 수는 정하지 않는다
TIER_MOVE_BH = ("기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 "
                "옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 알린다.")
BH_PLACE = "brief-handoff brainstorming 지시"
# 에픽 넘김 줄 둘의 셋째 문장 — 사용자 세션에서 도는 줄이라 알릴 것(어느 agent · 어느 등급에서 어느 등급으로 · 이유)을 적는다
TIER_MOVE_LINE = ("기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 "
                  "옮겼을 때만 어느 agent 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.")
LINE_PLACES = ("에픽 넘김 줄", "team 형식 넘김 줄")
LIGHT_ONLY = "가벼운 등급은 사람이 명시한 일에만 쓴다."
# 2026-12-23 leader-model-cap AC7 — 낮춘 값을 쓴다 · 사용자가 말한 일만 예외 · 막히면 올리지 않고 묻는다
NOTICE = "리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)"
LEADER_CAP = ("등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 "
              "모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. "
              "모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 "
              "올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.")
LEADER_LINE = "리더 모델: %s — 네가 다시 보내는 글에도 이 줄을 그대로 싣는다."   # 보내는 글마다 한 줄(AC6)
ROOT_TOKEN = "${CLAUDE_PLUGIN_ROOT}"
SD_TOKEN = '"<SD>"'
# superpowers 의 skill 이름 — 레포에 그 SKILL.md 사본이 있으면 안 된다(설치본은 이 레포가 고치지 않는다)
SP_SKILLS = ("brainstorming", "writing-plans", "executing-plans", "subagent-driven-development",
             "dispatching-parallel-agents", "requesting-code-review", "receiving-code-review",
             "finishing-a-development-branch", "systematic-debugging", "test-driven-development",
             "using-git-worktrees", "using-superpowers", "verification-before-completion", "writing-skills",
             "diagnosing-superpowers")


def five(root: str, move: str = TIER_MOVE) -> tuple:
    return (READ_WORDS, LOAD_TIER.format(root=root), move, LIGHT_ONLY, LEADER_CAP)


def marked_line(text: str, mark: str) -> str:
    """단독 표지 줄 아래 첫 비지 않은 줄의 인라인 코드 본문(`> `…``). 못 찾으면 빈 글."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line == mark:
            for nxt in lines[i + 1:]:
                if nxt.strip():
                    m = re.fullmatch(r"> `(.+)`", nxt)
                    return m.group(1) if m else ""
    return ""


def h2_section(text: str, head: str) -> str:
    m = re.search(r"^%s\n(.*?)(?=^## |\Z)" % re.escape(head), text, re.S | re.M)
    return m.group(1) if m else ""


def team_line(text: str) -> str:
    m = re.search(r"^> `(@<intent-abs> .+)`$", text, re.M)
    return m.group(1) if m else ""


def fence_after(text: str, heading: str) -> str:
    """머리 줄 뒤 첫 text 펜스의 본문 — 다음 머리를 넘지 않는다."""
    m = re.search(r"^%s\n(.*?)(?=^#{2,3} |\Z)" % re.escape(heading), text, re.S | re.M)
    if not m:
        return ""
    f = re.search(r"^```text\n(.*?)^```", m.group(1), re.S | re.M)
    return f.group(1) if f else ""


def places(over: dict | None = None) -> dict:
    """자리 이름 → (그 자리의 글, 플러그인 루트 토큰). over 는 파일 → 바꾼 글(양성 대조용)."""
    def t(rel):
        return (over or {}).get(rel, read(rel))
    return {
        "spec-review 다음 단계 줄": (marked_line(t(SKILL_SR), "**다음 단계 줄**"), ROOT_TOKEN),
        "brief-handoff brainstorming 지시": (h2_section(t(BH), "## brainstorming 지시"), ROOT_TOKEN),
        "에픽 넘김 줄": (marked_line(t(EH), "**에픽 넘김 줄**"), ROOT_TOKEN),
        "team 형식 넘김 줄": (team_line(t(EH)), ROOT_TOKEN),
        "지휘 틀 — 계획 agent": (fence_after(t(CD), "### 계획 agent"), SD_TOKEN),
        "지휘 틀 — 구현 agent": (fence_after(t(CD), "### 구현 agent"), SD_TOKEN),
        "지휘 틀 — team 형식": (fence_after(t(CD), "### team 형식 — 계획 · 구현 담당자"), SD_TOKEN),
    }


def missing(over: dict | None = None) -> list:
    """다섯 문장이 정확히 한 번씩, 그 차례로 있지 않은 자리 목록."""
    bad = []
    for name, (body, root) in places(over).items():
        move = TIER_MOVE_LINE if name in LINE_PLACES else TIER_MOVE_BH if name == BH_PLACE else TIER_MOVE
        sents = five(root, move)
        if not body or any(body.count(s) != 1 for s in sents):
            bad.append(name)
            continue
        pos = [body.index(s) for s in sents]
        if pos != sorted(pos):
            bad.append(name)
    return bad


def replace_nth(text: str, old: str, new: str, n: int) -> str:
    """n 째(1부터) old 만 바꾼다. 없으면 그대로 — 호출한 쪽의 assertNotEqual 이 잡는다."""
    i = -1
    for _ in range(n):
        i = text.find(old, i + 1)
        if i < 0:
            return text
    return text[:i] + new + text[i + len(old):]


class SuperpowersWordsInHandoffs(unittest.TestCase):
    """AC11 · AC12 — 넘김 글 네 자리(일곱 글)가 superpowers 낱말을 등급으로 읽고 두 칸을 싣고(못 읽으면 사유 줄) 등급 옮기기 규칙을 싣는다."""

    def test_places_found(self):
        for name, (body, _root) in places().items():
            self.assertGreater(len(body), 200, "%s 를 찾지 못했다 — 아래 단언이 공허하다" % name)

    def test_five_sentences_everywhere(self):
        self.assertEqual(missing(), [], "다섯 문장이 정확히 한 번씩 차례로 있어야 하는 자리")

    def test_inline_lines_have_no_backtick_or_new_slot(self):
        """한 줄 인라인 코드에 역따옴표가 들면 코드 칸이 거기서 끊기고, 꺾쇠는 치환 자리표로 읽힌다."""
        p = places()
        for name in ("spec-review 다음 단계 줄", "에픽 넘김 줄", "team 형식 넘김 줄"):
            body = p[name][0]
            self.assertNotIn("`", body, name)
        for s in five(ROOT_TOKEN) + five(SD_TOKEN) + (TIER_MOVE_BH, TIER_MOVE_LINE):
            self.assertNotIn("`", s)
            self.assertIsNone(re.search(r"<(?!SD>)[^<>]+>", s), s)

    def test_no_model_names(self):
        for s in five(ROOT_TOKEN) + (TIER_MOVE_BH, TIER_MOVE_LINE):
            self.assertIsNone(re.search(r"(?i)opus|sonnet|haiku|fable|claude-[a-z]+-\d", s), s)

    def test_mutations_are_caught(self):
        """삭제 · 값 · 차례 · 위치 · 중복 · 루트 토큰 축으로 바꾼 사본이 RED — 넷째 문장(등급 옮기기) · 사유 줄 꼬리 · 첫 문장의 standard 구절 포함."""
        sr, bh, eh, cd = read(SKILL_SR), read(BH), read(EH), read(CD)
        s1, s2r, s4, s3, s5 = five(ROOT_TOKEN)
        s2d = LOAD_TIER.format(root=SD_TOKEN)
        line_d = " ".join(five(SD_TOKEN)) + "\n"
        reason = "(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다)"
        cases = {
            "삭제(spec-review 가벼운 등급)": ({SKILL_SR: sr.replace(s3, "", 1)}, "spec-review 다음 단계 줄"),
            "값(brief: 표준 → 가벼운)": ({BH: bh.replace("cheap model 은 표준", "cheap model 은 가벼운", 1)},
                                    "brief-handoff brainstorming 지시"),
            "값(에픽: 두 칸 → 한 칸)": ({EH: eh.replace("model · effort 칸에 함께", "model 칸에", 1)}, "에픽 넘김 줄"),
            "차례(team 줄의 첫째 · 둘째 뒤집기)": ({EH: replace_nth(eh, s1 + " " + s2r, s2r + " " + s1, 2)},
                                          "team 형식 넘김 줄"),
            "위치(구현 틀 펜스 밖 파일 끝으로)": ({CD: replace_nth(cd, line_d, "", 2) + "\n" + line_d}, "지휘 틀 — 구현 agent"),
            "중복(계획 틀에 둘째 사본)": ({CD: cd.replace("\n금지: ", "\n" + s3 + "\n금지: ", 1)}, "지휘 틀 — 계획 agent"),
            "루트 토큰(지휘 틀에 넘김 줄 루트)": ({CD: replace_nth(cd, s2d, s2r, 3)}, "지휘 틀 — team 형식"),
            # 넷째 문장(AC11 — 등급 옮기기)
            "삭제(구현 틀의 등급 옮기기)": ({CD: replace_nth(cd, s4 + " ", "", 2)}, "지휘 틀 — 구현 agent"),
            "차례(brief: 등급 옮기기 ↔ 가벼운 등급)": ({BH: bh.replace("- %s\n- %s" % (TIER_MOVE_BH, s3), "- %s\n- %s" % (s3, TIER_MOVE_BH), 1)},
                                                "brief-handoff brainstorming 지시"),
            "차례(team 줄: 등급 옮기기를 두 칸 문장 앞으로)": ({EH: replace_nth(eh, s2r + " " + TIER_MOVE_LINE, TIER_MOVE_LINE + " " + s2r, 2)},
                                                     "team 형식 넘김 줄"),
            "위치(spec-review 줄의 등급 옮기기를 줄 밖 파일 끝으로)": ({SKILL_SR: sr.replace(" " + s4, "", 1) + "\n" + s4 + "\n"},
                                                         "spec-review 다음 단계 줄"),
            "값(등급 옮기기: 옮겼을 때만 → 늘)": ({EH: eh.replace("옮겼을 때만 어느 agent 를", "늘 어느 agent 를", 1)}, "에픽 넘김 줄"),
            # 첫 문장의 standard 구절(superpowers 의 standard ≠ 등급 키 standard)
            "삭제(spec-review: standard 구절)": ({SKILL_SR: sr.replace(STD_NOT_KEY, "", 1)}, "spec-review 다음 단계 줄"),
            "삭제(team 줄: standard 구절)": ({EH: replace_nth(eh, STD_NOT_KEY, "", 2)}, "team 형식 넘김 줄"),
            "값(구현 틀: 구절의 strong → standard)": ({CD: replace_nth(cd, "아니라 strong 이다", "아니라 standard 다", 2)},
                                               "지휘 틀 — 구현 agent"),
            # 리더 모델보다 높은 모델(leader-model-cap AC7)
            "삭제(spec-review: 리더 모델 문장)": ({SKILL_SR: sr.replace(" " + s5, "", 1)}, "spec-review 다음 단계 줄"),
            "값(구현 틀: 사용자가 말한 일 → 필요한 일)": ({CD: replace_nth(cd, "사용자가 쓰라고 말했을 때만 싣고", "필요할 때 싣고", 2)},
                                                "지휘 틀 — 구현 agent"),
            # 사유 줄 꼬리(설정을 읽지 못하면 두 칸을 빼고 사유 줄을 보인다)
            "값(에픽: 사유 줄 빠짐)": ({EH: eh.replace(reason, "(모듈이 값을 내지 못하면 두 칸을 뺀다)", 1)}, "에픽 넘김 줄"),
            "값(team 틀: 사유 줄 → 기본 모델로 띄움)": ({CD: replace_nth(cd, reason, "(읽지 못하면 세션 모델로 띄운다)", 3)},
                                                "지휘 틀 — team 형식"),
        }
        for label, (over, place) in cases.items():
            (rel, new), = over.items()
            self.assertTrue(new != read(rel), "변이가 글을 바꾸지 못했다 — %s" % label)
            self.assertEqual(missing(over), [place], "양성 대조: %s — 그 자리 하나만 RED" % label)

    def test_letters_carry_leader_model(self):
        """담당자에게 보내는 글마다 리더 모델 줄이 한 번 있다(leader-model-cap AC6) — 없으면 담당자가 자기 모델을 리더로 읽는다."""
        qg, mp = (read("plugins/spec-distill/skills/epic-conductor/references/" + f) for f in ("qg-review.md", "merge-prep.md"))
        p = places()
        letters = {n: (b, "<리더 모델>") for n, (b, _r) in p.items() if n.startswith("지휘 틀")}
        letters["qg 담당자"] = (fence_after(qg, "### 보내는 글"), "<리더 모델>")
        letters["머지 준비 담당자"] = (fence_after(mp, "## 보내는 글"), "{{리더 모델}}")
        self.assertEqual(len(letters), 5)
        for name, (body, slot) in letters.items():
            line = LEADER_LINE % slot
            self.assertEqual(body.split("\n").count(line), 1, name)
            self.assertEqual(body.replace(line + "\n", "").count("리더 모델: " + slot), 0, "양성 대조: %s — 줄을 지우면 남지 않는다" % name)

    def test_lowered_line_comes_back_to_the_user(self):
        """담당자가 띄운 agent 의 낮춤이 담당자 쪽에서 끝나지 않는다 — 보고에 싣고, 리더가 받아 보인다."""
        cd, step4, step5, team = (read("plugins/spec-distill/references/" + f) for f in (
            "conductor-dispatch.md", "conducting-step-4.md", "conducting-step-5.md", "conducting-team.md"))
        qg = read("plugins/spec-distill/skills/epic-conductor/references/qg-review.md")
        low = "등급 모듈이 낸 " + NOTICE
        report = cd.split("\n## 마지막 보고\n", 1)[1].split("\n## ", 1)[0]
        letters = {n: b for n, (b, _r) in places().items() if n.startswith("지휘 틀")}
        got = {n: low in b for n, b in letters.items()}
        self.assertIn(low, report)
        self.assertEqual(sorted(got.values()), [False, True, True], got)   # 계획 틀은 붙는 「마지막 보고」 절이 싣는다
        self.assertIn(low, next(ln for ln in fence_after(qg, "### 보내는 글").split("\n") if ln.startswith("마지막 보고: ")))
        # team 틀은 한 글이 계획 · 구현 두 걸음에 간다 — 한 걸음에만 걸리는 문단에 있으면 다른 걸음이 놓친다
        steps = [ln for ln in letters["지휘 틀 — team 형식"].split("\n") if low in ln]
        self.assertEqual(len(steps), 1)
        self.assertNotIn("걸음이면:", steps[0])
        self.assertIn(low + "은 결과 파일의 글 줄에 글자 그대로 적는다.", steps[0])
        # 받는 쪽 — 담당자마다 그 줄을 화면에 보이라는 자리가 있다. 이름만 재면 「버린다」 로 뒤집혀도 통과한다
        for name, text, head in (("계획", step4, "- 판단: 계획 agent 가 돌아오면"), ("구현", step4, "  - 구현 agent 가 돌아오면"),
                                 ("머지 준비", step5, "  - 머지 준비 담당자 보내기"), ("team", team, "- **보내기.**"),
                                 ("qg", qg, "돌아오면 담당자가 돌려준 판정 결과")):
            line = next(ln for ln in text.split("\n") if ln.startswith(head))
            self.assertRegex(line, re.escape(NOTICE) + (r"도 글자 그대로 보인다" if name == "qg" else
                                                      r"이 있으면 (결정이 있든 없든 )?그 줄을 그대로 사용자에게 보인다"), name)

    def test_pickup_sentence_does_not_split_the_step4_procedure(self):
        """거둘 것을 말한 콜론 뒤에 절차가 바로 이어진다 — 사이에 조건문이 끼면 늘 할 절차가 조건부로 읽힌다."""
        step4 = read("plugins/spec-distill/references/conducting-step-4.md")
        self.assertIn("경로에 기대지 않는다): 보고를 `ledger resource-dir", step4)

    def test_user_named_higher_model_has_a_place_in_every_letter(self):
        cd, step5 = (read("plugins/spec-distill/references/" + f) for f in ("conductor-dispatch.md", "conducting-step-5.md"))
        fills = next(ln for ln in cd.split("\n") if "채우는 것은 걸음 보기" in ln)
        self.assertIn("`더 높은 모델:` 줄", fills)
        fill = next(ln for ln in step5.split("\n") if "merge_prep.py fill" in ln)
        self.assertIn("`더 높은 모델: <일> — <모델>(사용자가 말함)`", fill)
        self.assertIn("`알림:` 줄이 리더 모델을 말하면 `--leader-model` 에 이 세션의 모델 이름을 채워 다시 돌리고", fill)
        qg = read("plugins/spec-distill/skills/epic-conductor/references/qg-review.md")
        intro = qg.split("\n### 보내는 글\n", 1)[1].split("```", 1)[0]
        self.assertIn("`더 높은 모델: <일> — <모델>(사용자가 말함)` 줄을 더한다", intro)
        self.assertIn('--leader-model "<리더 모델>"', fill)   # 빠지면 담당자가 비교하지 못한다

    def test_no_superpowers_copy_in_repo(self):
        """superpowers 설치본은 이 레포가 고치지 않는다 — 레포에 그 skill 파일 사본이 없다(경로 · 머리말 이름 둘 다)."""
        files = ls_files()
        self.assertGreater(len(files), 500, "git ls-files 가 비었다 — 부재 단언이 공허하다")
        path_re = re.compile(r"(^|/)(%s)/SKILL\.md$" % "|".join(map(re.escape, SP_SKILLS)))
        name_re = re.compile(rb"^name:\s*(superpowers:)?(%s)\s*$" % "|".join(
            re.escape(n) for n in SP_SKILLS).encode("utf-8"), re.M)

        def copies(paths, over=None):
            out = [p for p in paths if path_re.search(p)]
            for p in paths:
                if not p.endswith(".md") or p == SELF:
                    continue
                data = (over or {}).get(p)
                if data is None:
                    path = ROOT / p
                    if not path.is_file():
                        continue
                    data = path.read_bytes()
                if name_re.search(frontmatter(data.decode("utf-8", "replace")).encode("utf-8")):
                    out.append(p)
            return out

        self.assertEqual(copies(files), [], "레포에 superpowers skill 파일 사본이 있다")
        # 양성 대조 — 같은 판정기가 경로 사본 · 머리말 사본을 잡는다
        self.assertEqual(copies(["vendor/superpowers/skills/writing-plans/SKILL.md"]),
                         ["vendor/superpowers/skills/writing-plans/SKILL.md"])
        fake = CD
        data = ("---\nname: subagent-driven-development\ndescription: x\n---\n" + read(fake)).encode("utf-8")
        self.assertEqual(copies([fake], {fake: data}), [fake])


if __name__ == "__main__":
    unittest.main()

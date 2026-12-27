#!/usr/bin/env python3
"""Spec B T6·T22(행위) — brief_review_state.py.

AC15(degradation record 4필드 + 닫힌 enum + append-only). 단계·재리뷰 상한은 문서 리뷰 엔진
원장의 몫이라 이 모듈은 옛 두 키(`brief_review_stage` · `brief_critic_rounds`)를 심지도 읽지도
않는다 — 아래 TestRetiredStageAndRounds 가 그 부재와 옛 state 호환을 잰다.

Run: cd plugins/spec-distill/tests && python3 -m unittest test_brief_review_state -v
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
SCRIPT = REPO_ROOT / "plugins" / "spec-distill" / "scripts" / "brief_review_state.py"

FRESH = """---
session_id: 22222222-2222-2222-2222-222222222222
phase: 1
---

body
"""

RETIRED_KEYS = ("brief_review_stage", "brief_critic_rounds")


def run(*args):
    proc = subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "state.local.md"
        self.state.write_text(FRESH, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def state_text(self):
        return self.state.read_text(encoding="utf-8")


class TestScriptExists(Base):
    def test_script_exists(self):
        self.assertTrue(SCRIPT.is_file(), f"스크립트 부재: {SCRIPT}")


class TestInitAndGet(Base):
    def test_get_before_init_uses_defaults_without_writing(self):
        before = self.state_text()
        rc, out, _ = run("get", str(self.state))
        self.assertEqual(rc, 0)
        d = json.loads(out)
        self.assertEqual(d["brief_review_degradations"], [])
        self.assertIn("brief_review_degradations", d["migrated"])
        for k in RETIRED_KEYS:
            self.assertNotIn(k, d, f"get 이 은퇴한 키 {k} 를 아직 낸다")
        self.assertEqual(before, self.state_text(), "get은 state를 쓰지 않는다")

    def test_init_seeds_only_the_ledger_idempotently(self):
        rc, out, _ = run("init", str(self.state))
        self.assertEqual(rc, 0)
        t = self.state_text()
        # 양의 짝 — init 이 실제로 원장 줄을 심었다(아래 부재 단언이 공허하지 않다).
        self.assertIn("brief_review_degradations: []", t)
        self.assertEqual(json.loads(out)["added"], ["brief_review_degradations"])
        for k in RETIRED_KEYS:
            self.assertNotIn(k, t, f"init 이 아무도 읽지 않는 옛 키 {k} 를 심었다")
        rc, _, _ = run("init", str(self.state))
        self.assertEqual(rc, 0)
        self.assertEqual(t.count("brief_review_degradations"),
                         self.state_text().count("brief_review_degradations"),
                         "init 재호출이 키를 중복 추가했다")

    def test_missing_state_fails_closed(self):
        rc, _, _ = run("get", str(Path(self.tmp.name) / "nope.md"))
        self.assertNotEqual(rc, 0, "state 부재가 exit 0을 냈다 (fail-open)")


class TestRetiredStageAndRounds(Base):
    """옛 단계·critic 라운드 카운터 — 읽는 자리가 0 이 되어 시딩과 그것만 쓰던 서브커맨드 셋
    (`can-redispatch` · `bump-critic-round` · `set-stage`)을 지웠다. 되살아나면 누구도 읽지 않는
    게이트가 있는 척하게 된다."""

    def test_retired_subcommands_are_gone(self):
        # 양의 짝 — 같은 state 에서 CLI 자체는 돈다(아래 rc 2 가 CLI 붕괴의 부수효과가 아니다).
        rc, _, _ = run("get", str(self.state))
        self.assertEqual(rc, 0)
        for sub in ("can-redispatch", "bump-critic-round", "set-stage"):
            args = [sub, str(self.state)] + (["fidelity"] if sub == "set-stage" else [])
            rc, _, err = run(*args)
            self.assertEqual(rc, 2, f"은퇴한 서브커맨드 {sub} 가 아직 받아진다: {err[-200:]}")
            self.assertIn("invalid choice", err)

    def test_legacy_state_lines_are_left_untouched(self):
        """옛 세션 state 는 두 줄을 갖고 있다 — 지우지도 고치지도 않고, 원장만 다룬다."""
        legacy = ("---\nsession_id: 33333333-3333-3333-3333-333333333333\n"
                  "brief_review_stage: fidelity\nbrief_critic_rounds: 2\n---\n\nbody\n")
        self.state.write_text(legacy, encoding="utf-8")
        rc, out, _ = run("init", str(self.state))
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out)["added"], ["brief_review_degradations"])
        t = self.state_text()
        self.assertIn("brief_review_stage: fidelity\nbrief_critic_rounds: 2\n", t,
                      "init 이 옛 두 줄을 건드렸다")
        rc, _, _ = run("degrade-append", str(self.state), "--component", "codex",
                       "--reason", "kill switch", "--axis", "all", "--status", "skipped")
        self.assertEqual(rc, 0)
        rc, out, _ = run("get", str(self.state))
        self.assertEqual(rc, 0)
        d = json.loads(out)
        self.assertEqual([r["component"] for r in d["brief_review_degradations"]], ["codex"])
        for k in RETIRED_KEYS:
            self.assertNotIn(k, d, f"get 이 옛 줄 {k} 를 읽어 냈다")


class TestDegradationRecord(Base):
    def setUp(self):
        super().setUp()
        run("init", str(self.state))

    def append(self, component="codex", reason="kill switch", axis="all", status="skipped"):
        return run("degrade-append", str(self.state),
                   "--component", component, "--reason", reason,
                   "--axis", axis, "--status", status)

    def test_four_fields_persisted(self):
        rc, _, _ = self.append()
        self.assertEqual(rc, 0)
        t = self.state_text()
        for frag in ("component: codex", "affected_axis: all",
                     "verification_status: skipped"):
            self.assertIn(frag, t, f"record 필드 누락: {frag}")
        self.assertIn("reason:", t)

    def test_append_only_keeps_prior_records(self):
        self.append(component="codex")
        self.append(component="critic", axis="fidelity", status="degraded")
        recs = json.loads(run("get", str(self.state))[1])["brief_review_degradations"]
        self.assertEqual([r["component"] for r in recs], ["codex", "critic"],
                         "append가 기존 record를 덮어썼다")

    def test_reason_with_colon_and_quotes_roundtrips(self):
        nasty = 'exit 4: RuntimeError("boom") — #1'
        self.append(reason=nasty)
        recs = json.loads(run("get", str(self.state))[1])["brief_review_degradations"]
        self.assertEqual(recs[0]["reason"], nasty, "특수문자 reason이 깨졌다")

    def test_closed_enums_fail_closed(self):
        for bad in (("component", "reviewer"), ("axis", "everything"),
                    ("status", "retried")):
            field, value = bad
            kwargs = {"component": "codex", "axis": "all", "status": "skipped"}
            kwargs[field] = value
            rc, _, _ = self.append(**kwargs)
            self.assertNotEqual(rc, 0, f"닫힌 열거 밖 {field}={value} 가 통과했다")

    def test_retried_status_is_not_accepted(self):
        # round-3에서 삭제된 값 — 스키마에 되살아나면 red.
        rc, _, _ = self.append(status="retried")
        self.assertNotEqual(rc, 0)

    def test_rejection_reason_is_utf8_in_any_locale(self):
        """글자표가 UTF-8 이 아닌 로캘에서도 거절 사유가 나온다 — 깨지면 사유 대신 파이썬 오류만 남는다."""
        base = {k: v for k, v in os.environ.items() if k not in ("LANG", "LC_CTYPE", "PYTHONIOENCODING")}
        for loc in ("C", "en_US.ISO8859-1", "ko_KR.eucKR", "en_US.UTF-8"):
            for component, axis in (("direction_reviewer", "all"), ("critic", "suppression")):
                with self.subTest(loc=loc, component=component, axis=axis):
                    cp = subprocess.run([sys.executable, str(SCRIPT), "degrade-append", str(self.state), "--component", component,
                                         "--reason", "까닭", "--axis", axis, "--status", "skipped"], capture_output=True,
                                        env=dict(base, LC_ALL=loc, PYTHONUTF8="0", PYTHONCOERCECLOCALE="0"))
                    self.assertEqual(cp.returncode, 1)
                    self.assertIn("닫힌 열거 밖", json.loads(cp.stdout.decode("utf-8"))["reason"])

    def test_readback_component_and_axis_are_rejected(self):
        """냉독 단계를 지웠다 — 그 이름표가 원장에 새로 들어오지 않는다."""
        rc, _, _ = self.append(component="critic", axis="fidelity")          # 양의 짝
        self.assertEqual(rc, 0)
        rc, out, _ = self.append(component="readback", axis="fidelity")
        self.assertEqual(rc, 1)
        self.assertIn("component가 닫힌 열거 밖", out)
        rc, out, _ = self.append(component="critic", axis="readback")
        self.assertEqual(rc, 1)
        self.assertIn("affected_axis가 닫힌 열거 밖", out)


class TestDegradationLedgerValueValidation(unittest.TestCase):
    """qg iter-1 IMPORTANT — degradation 원장만 값 검증이 없던 결함.

    `brief_review_degradations`는 `[]`/`[ ]`만 특수 처리하고 **그 외 스칼라는 전부
    record 스캔으로 흘러가** 빈 리스트를 반환했다.

    결과: `brief_review_degradations: null`인 손상 원장이 `[]` + rc 0으로 읽혀,
    Step B 텍스트가 **깨끗한 run과 바이트 동일**해진다. SKILL.md가 명시로 금지한
    "기록이 없는 것과 degrade가 없는 것이 구분되지 않는다"(indeterminate ≠ clean).

    픽스처는 옛 세션 state 의 모양 그대로다(은퇴한 두 줄이 원장 앞에 있다) — 그 줄들이
    원장 판독을 흔들지 않는다는 것도 함께 잰다.
    """

    def _state(self, degrade_line: str) -> Path:
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(d), True)
        p = d / "state.local.md"
        p.write_text(
            "---\n"
            "session_id: 11111111-1111-1111-1111-111111111111\n"
            "brief_review_stage: direction\n"
            "brief_critic_rounds: 0\n"
            f"{degrade_line}\n"
            "---\n\nbody\n", encoding="utf-8")
        return p

    def test_null_ledger_is_rejected_not_read_as_empty(self):
        p = self._state("brief_review_degradations: null")
        rc, out, _ = run("get", str(p))
        self.assertNotEqual(
            rc, 0,
            "`null` 원장이 rc 0으로 읽혔다 — 손상 원장과 깨끗한 run이 구분되지 않는다")
        self.assertNotIn(
            '"brief_review_degradations": []', out,
            "손상 원장이 빈 리스트로 렌더됐다 — 'degrade 없음'으로 표시된다")

    def test_arbitrary_scalar_ledger_is_rejected(self):
        for bad in ("not-a-list", "~", "0", "{}"):
            with self.subTest(value=bad):
                p = self._state(f"brief_review_degradations: {bad}")
                rc, _, _ = run("get", str(p))
                self.assertNotEqual(
                    rc, 0, f"스칼라 원장 {bad!r}이 통과했다 — 판독 불가를 빈 원장으로 읽는다")

    def test_degrade_append_refuses_to_splice_under_a_scalar(self):
        p = self._state("brief_review_degradations: not-a-list")
        rc, out, _ = run("degrade-append", str(p), "--component", "codex", "--reason", "x",
                          "--axis", "all", "--status", "skipped")
        self.assertNotEqual(
            rc, 0,
            "스칼라 값 아래에 record를 splice하고 ok:true를 반환했다 — 무효 frontmatter를 성공으로 보고한다")
        self.assertNotIn('"ok": true', out)

    def test_empty_block_form_and_bracket_form_still_parse(self):
        # 정상 두 형태는 계속 통과해야 한다(과잉 엄격으로 정상 경로를 잡지 않는다).
        for good in ("[]", "[ ]"):
            with self.subTest(value=good):
                p = self._state(f"brief_review_degradations: {good}")
                rc, out, _ = run("get", str(p))
                self.assertEqual(rc, 0, f"정상 원장 {good!r}이 거부됐다")
                self.assertIn('"brief_review_degradations": []', out)


if __name__ == "__main__":
    unittest.main()

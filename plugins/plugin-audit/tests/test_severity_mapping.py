"""severity 어휘 통일의 매핑 락.

무손실 rename 이 아니다. 매핑을 잘못 잡으면 **머지 차단 임계가 이동한다** —
quality-gates/scripts/synthesize_findings.py 가 미지 severity 를 IMPORTANT 로 올리고
강제로 세지만, 옛 어휘 HIGH 를 계속 내보내면
어휘가 둘로 갈라진다.

이 락이 재는 것 셋:
  A) plugin-audit 의 어휘가 {CRITICAL, IMPORTANT, SUGGESTION} 안에 있다.
  B) 옛 어휘(HIGH/MEDIUM/LOW)가 **정렬 테이블에서 사라졌다** — 남아 있으면 두 어휘가
     공존하며 어느 쪽이 정본인지 확정되지 않는다.
  D) codex 프리앰블이 정본 어휘를 광고하고 옛 어휘를 광고하지 않는다.
"""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "plugins" / "plugin-audit" / "scripts"))

CANON = ("CRITICAL", "IMPORTANT", "SUGGESTION")


def _sev_rank_table():
    src = (ROOT / "plugins/plugin-audit/scripts/render-audit-report.py").read_text(encoding="utf-8")
    ns = {}
    for line in src.splitlines():
        if line.startswith("SEV_RANK"):
            exec(line, ns)  # noqa: S102 — 이 한 줄은 리터럴 dict 다
            break
    return ns.get("SEV_RANK")


class SeverityVocabulary(unittest.TestCase):
    def test_a_vocabulary_is_canonical(self):
        table = _sev_rank_table()
        self.assertIsNotNone(table, "SEV_RANK 를 찾지 못했다 — 이 락이 vacuous 하다")
        self.assertEqual(set(table), set(CANON),
                         f"어휘가 정본과 다르다: {sorted(table)}")

    def test_b_old_vocabulary_gone(self):
        table = _sev_rank_table()
        for old in ("HIGH", "MEDIUM", "LOW"):
            self.assertNotIn(old, table, f"옛 어휘 '{old}' 가 정렬 테이블에 남아 있다")

    def test_d_preamble_advertises_canonical_vocabulary(self):
        """codex 에게 주는 프리앰블이 옛 어휘를 광고하면 codex 가 그것을 낸다.

        정의부만 고치고 인용부를 남기면, 통일했다고 말하면서 실제로는 옛 어휘가
        계속 유입된다 — 삭제된 규칙이 거짓 인용을 남기는 형태.
        """
        pre = (ROOT / "plugins/plugin-audit/scripts/codex-prompt-preamble.md").read_text(encoding="utf-8")
        self.assertIn("CRITICAL", pre, "프리앰블에 severity 어휘 서술이 없다 — 이 락이 vacuous")
        for old in ("`HIGH`", "`MEDIUM`", "`LOW`"):
            self.assertNotIn(old, pre, f"프리앰블이 옛 어휘 {old} 를 여전히 광고한다")


if __name__ == "__main__":
    unittest.main()

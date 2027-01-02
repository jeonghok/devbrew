"""컨텍스트 쌓기와 로드맵 잡기의 bash 펜스는 앞 펜스의 변수를 물려받지 못한다.

Bash 도구는 호출마다 새 셸이고 유지되는 것은 cwd 뿐이다. 이 절차들은 `Skill` 호출과
`AskUserQuestion` 을 사이에 끼고 여러 셸에 걸쳐 돈다 — 한 펜스가 앞 펜스에서만 정의된
`$ROOT`·`$harness_sid` 같은 값을 쓰면 빈 문자열로 전개돼 `'/scripts/…'` 같은 경로가 만들어지고,
실패는 rc≠0 하나로 조용히 지나간다. 이 락이 생긴 실측(지금은 삭제된 사후 측정 단계):

    $ bash <<'B'
    > python3 "$PR/scripts/depth_record.py" ...
    > B
    can't open file '/scripts/depth_record.py': [Errno 2]   rc=2

그 단계는 사라졌지만 불변식은 남은 펜스에 그대로 걸린다.

**이 락은 열거가 아니라 도출이다.** 변수 이름 목록을 핀하지 않고, 펜스마다 «쓰인 변수»와
«그 펜스가 정의한 변수»를 각각 뽑아 차집합을 본다. 새 블록이 생기거나 변수 이름이 바뀌어도
축이 그대로 산다 — 열거였다면 다음 블록은 검사 밖이었을 것이다.

환경에서 오는 것만 예외다(`ENV_PROVIDED`). 이 집합을 넓히는 것은 곧 검사를 무르게 하는
것이므로, 항목마다 «누가 그 값을 넣어 주는가» 를 답할 수 있어야 한다.
"""
import re
import unittest
from pathlib import Path

REFS = Path(__file__).resolve().parent.parent / "skills" / "context-build" / "references"
FINISHING = [REFS / name for name in ("finishing.md", "finishing-review.md", "finishing-close.md")]   # 마무리 — 도는 차례
RD = Path(__file__).resolve().parent.parent / "skills" / "roadmap-draft" / "SKILL.md"
RD_PR_MERGE = Path(__file__).resolve().parent.parent / "skills" / "roadmap-draft" / "references" / "pr-merge.md"

# 펜스 밖에서 오는 값. `CLAUDE_PLUGIN_ROOT` 는 Bash 도구 환경에 없다 — 모델이 SKILL.md 가 보여 준 절대 경로로
# 바꿔 넣고, 빠뜨리면 펜스의 가드가 빈 값에서 멈춘다(`shared/tests/test_plugin_root_no_cwd_fallback.sh` 축 2).
# `TMPDIR` 은 운영체제의 로그인 환경이 넣고, 없으면 펜스가 `${TMPDIR:-/tmp}` 로 /tmp 를 쓴다 — 앞 펜스가 넣는 값이 아니다.
ENV_PROVIDED = {"CLAUDE_PLUGIN_ROOT", "TMPDIR"}

FENCE_OPEN = re.compile(r"^\s*```bash\s*$")
FENCE_CLOSE = re.compile(r"^\s*```\s*$")
# `$VAR` · `${VAR}` — `$?`·`$1` 같은 셸 특수변수는 이름 규칙에 안 맞아 자연히 빠진다.
USE_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?")
ASSIGN_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)=")
# `read` 도 정의다 — 줄 머리의 `read`(앞에 `IFS=` 같은 대입 접두가 붙을 수 있다), 인자 없는 플래그(`-r`),
# 그 뒤 이름들. 줄 머리가 아닌 `read`(`echo read x` · 주석)는 정의가 아니다.
READ_RE = re.compile(
    r"^\s*(?:[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*read((?:\s+-[A-Za-z]+)*)((?:\s+[A-Za-z_][A-Za-z0-9_]*)+)\s*(?:<|$)")


def defined_names(line):
    """그 줄이 정의하는 변수 이름들 — 대입(`X=`)과 `read … NAME…`."""
    out = set()
    m = ASSIGN_RE.match(line)
    if m:
        out.add(m.group(1))
    r = READ_RE.match(line)
    if r:
        out.update(r.group(2).split())
    return out


def unbound_per_fence(text):
    """[(시작줄, 끝줄, 미정의 변수 목록)] — 펜스마다 쓰인 변수 − 정의한 변수 − 환경 제공."""
    offenders = []
    for start, end, body in bash_fences(text):
        used, assigned = set(), set()
        for ln in body:
            assigned |= defined_names(ln)
            used.update(USE_RE.findall(ln))
        unbound = used - assigned - ENV_PROVIDED
        if unbound:
            offenders.append((start, end, sorted(unbound)))
    return offenders


def bash_fences(text):
    """(시작줄, 끝줄, 본문줄들) 목록. 열거가 아니라 파일에서 도출한다."""
    out, cur, inb, start = [], [], False, 0
    for i, ln in enumerate(text.splitlines(), 1):
        if not inb and FENCE_OPEN.match(ln):
            inb, cur, start = True, [], i
            continue
        if inb and FENCE_CLOSE.match(ln):
            out.append((start, i, cur))
            inb = False
            continue
        if inb:
            cur.append(ln)
    return out


class FinishingBlockScope(unittest.TestCase):
    def test_corpus_is_actually_read(self):
        """양성 대조 — 펜스를 못 찾으면 아래 단언이 통째로 공허해진다.

        부재 검사만으로 된 락은 대상 파일을 지워도 통과한다. 여기서는 '파일마다 펜스가 하나 이상, 합쳐 셋 이상 있고
        그중 게이트 호출(check_brief.py)을 담은 것이 있다' 를 먼저 못 박는다.
        """
        bodies = []
        for path in FINISHING:
            fences = bash_fences(path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(fences), 1, "%s 에서 bash 펜스를 못 찾았다 — 추출기가 깨졌다" % path.name)
            bodies += ["\n".join(b) for _, _, b in fences]
        self.assertGreaterEqual(len(bodies), 3, "마무리 글에서 bash 펜스를 셋 이상 못 찾았다 — 추출기가 깨졌다")
        self.assertIn("check_brief.py", "\n".join(bodies),
                      "게이트 호출이 어떤 bash 펜스에도 없다 — 락이 겨눌 대상이 사라졌다")

    def test_no_variable_carried_across_fences(self):
        """펜스마다: 쓰인 변수 ⊆ 그 펜스가 정의한 변수 ∪ 환경 제공."""
        offenders = [(path.name,) + o for path in FINISHING for o in unbound_per_fence(path.read_text(encoding="utf-8"))]
        self.assertEqual(
            offenders, [],
            "블록 간에 변수를 나르는 bash 펜스가 있다 (파일, 줄범위, 미정의 변수): %r\n"
            "각 펜스는 머리에서 경로를 다시 도출해야 한다 — Bash 도구는 호출마다 새 셸이다."
            % (offenders,))

    def test_redecompose_fences_same_rule(self):
        """같은 꼴(`IFS= read -r` + heredoc · `${TMPDIR:-/tmp}`)의 재분해 적용 펜스도 같은 규칙으로 잰다."""
        red = REFS.parents[2] / "references" / "redecompose.md"
        text = red.read_text(encoding="utf-8")
        self.assertTrue(any("roadmap_write.py\" update" in "\n".join(b) for _, _, b in bash_fences(text)),
                        "redecompose.md 에서 적용 펜스를 못 찾았다 — 아래 단언이 공허해진다")
        self.assertEqual(unbound_per_fence(text), [])

    def test_roadmap_draft_fences_same_rule(self):
        """끝맺음에서 옮겨 간 생성 펜스(`IFS= read -r` + heredoc · `${TMPDIR:-/tmp}`)도 같은 규칙으로 잰다."""
        text = RD.read_text(encoding="utf-8")
        self.assertTrue(any("roadmap_write.py\" create" in "\n".join(b) for _, _, b in bash_fences(text)),
                        "roadmap-draft 에서 생성 펜스를 못 찾았다 — 아래 단언이 공허해진다")
        self.assertEqual(unbound_per_fence(text), [])

    def test_roadmap_draft_pr_merge_fences_same_rule(self):
        """옮겨 온 PR · 머지 펜스(gh_repo.py 하위 명령)도 같은 규칙으로 잰다 — 양성 대조로 대상이 실재함을 못 박는다."""
        text = RD_PR_MERGE.read_text(encoding="utf-8")
        joined = "\n".join("\n".join(b) for _, _, b in bash_fences(text))
        for needle in ("gh_repo.py\" pr-open", "gh_repo.py\" pr-merge", "gh_repo.py\" pr-identity"):
            self.assertIn(needle, joined, "roadmap-draft 에서 %s 를 부르는 펜스를 못 찾았다 — 락이 공허해진다" % needle)
        self.assertEqual(unbound_per_fence(text), [])


class RecognizerProbes(unittest.TestCase):
    """정의 인식기의 양 · 음 짝 — 인식이 넓어져 진짜 미정의를 덮거나 좁아져 정상 펜스를 막지 않게."""

    def _unbound(self, body):
        return unbound_per_fence("```bash\n%s\n```\n" % body)

    def test_read_defines(self):
        self.assertEqual(self._unbound("IFS= read -r title <<'E'\nx\nE\necho \"$title\""), [])
        self.assertEqual(self._unbound("read a b < f\necho \"$a$b\""), [])

    def test_read_not_at_line_head_does_not_define(self):
        self.assertEqual(self._unbound("echo read -r title\necho \"$title\""), [(1, 4, ["title"])])
        self.assertEqual(self._unbound("# read -r title\necho \"$title\""), [(1, 4, ["title"])])

    def test_undefined_still_caught(self):
        self.assertEqual(self._unbound("echo \"$title\""), [(1, 3, ["title"])])

    def test_env_provided_is_exactly_named(self):
        self.assertEqual(self._unbound('d="${TMPDIR:-/tmp}"'), [])
        self.assertEqual(self._unbound('d="${TMP:-/tmp}"'), [(1, 3, ["TMP"])])


if __name__ == "__main__":
    unittest.main()

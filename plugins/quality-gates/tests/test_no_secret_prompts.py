"""Regression test for AC12 (P21 Secret 미노출).

Scans SKILL.md and other persona/agent files for AskUserQuestion-like prompts
that could solicit secret values. The contract: every user-facing option label
must be a *decision* (yes/no, retry/skip/abort) or *path*, never a free-form
input for a secret.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Files where AskUserQuestion options are defined or instructed.
#
# Task 31 fix round 5 (F1 계열): 이 스캔은 **절대부재** 검사다 — SKILL.md 전량에
# secret 유도 프롬프트가 없음을 잰다. 절차 전문이
# skills/quality-pipeline/references/*.md 로 분리돼 있어, P21 가드가 SKILL.md
# 한 파일만 보면 절차 본문(차등 테스트가 실제 서비스를 부팅·설치하는 자리라
# `.env` · DB_URL · API 키를 사용자에게 물어보라는 지시가 새로 들어갈 **가장
# 그럴듯한 자리**)이 검사 밖으로 나간다.
# 그래서 references/*.md 를 **열거가 아니라 도출**해 코퍼스에 넣는다 — 새 참조
# 파일이 생겨도 자동으로 대상이 된다.
_REFERENCE_DOCS = sorted(ROOT.glob("skills/*/references/*.md"))
# 설계 2026-09-28-audit-folder-removal §4-5: 플러그인 레벨 `references/`(recritic 프로필 ·
# docreview 프로필)도 리뷰어 프롬프트로 실리는 표면이다. 하한은 glob 마다 따로 둔다 — 합계
# 하나면 새 glob 이 0건이 돼도 기존 glob 이 채워 통과한다.
_PLUGIN_REFERENCE_DOCS = sorted(ROOT.glob("references/**/*.md"))
_SKILL_DOCS = sorted(ROOT.glob("skills/*/SKILL.md"))
_AGENT_DOCS = sorted(ROOT.glob("agents/*.md"))
# 본문의 펜스에서 옮긴 셸이 화면에 글을 낸다 — 비밀값을 묻는 글이 그리로 가도 잡는다.
_SCRIPTS = sorted(ROOT.glob("scripts/*.sh"))
_CORPORA = (
    ("skills/*/SKILL.md", _SKILL_DOCS),
    ("agents/*.md", _AGENT_DOCS),
    ("skills/*/references/*.md", _REFERENCE_DOCS),
    ("references/**/*.md", _PLUGIN_REFERENCE_DOCS),
    ("scripts/*.sh", _SCRIPTS),
)

# 진입 skill 본문은 이름으로도 넣는다 — 글롭만 쓰면 이 파일이 없어져도 다른 skill 이 글롭을 채워 통과한다.
TARGETS = sorted({ROOT / "skills/quality-pipeline/SKILL.md"}.union(*(docs for _, docs in _CORPORA)))

# Patterns that suggest secret-value extraction.
# These are heuristics: a free-text "input X" near a secret-like keyword is
# the smell we're guarding against. We accept these in option DESCRIPTIONS
# (e.g., "user has set DB_URL in .env") but flag any imperative
# "ask the user for <SECRET>" or "input the API_KEY" pattern.
SECRET_KEYWORDS = r"(API[_-]?KEY|TOKEN|PASSWORD|SECRET|CREDENTIAL|PRIVATE[_-]?KEY|DB[_-]?URL|DATABASE[_-]?URL|CONNECTION[_-]?STRING)"
_EN_ASK = r"(?:ask|prompt|input|enter|provide|paste|type)"
LEAK_PATTERN = re.compile(
    rf"{_EN_ASK}\b[^\.\n]{{0,80}}?\b{SECRET_KEYWORDS}\b",
    re.IGNORECASE,
)
# Whitelist: explicit text saying we DO NOT ask for secrets is fine. 부정이 바로 그 묻는 말에 걸린 때만이다 —
# 다른 것을 부정한 뒤 새 절에서 묻는 문장(「do not ask for the port, but ask … API_KEY」)은 면제하지 않는다.
_EN_NEW_CLAUSE = r"(?:[;:—(]|\b(?:and|but|then|instead|just|until|before|unless|when|so)\b|,(?=\s*(?:ask|prompt)\s+(?:the|them|users?)\b))"
NEGATION_HINT = re.compile(
    rf"\b(?:never|don't|do not|cannot|must not)\b(?:(?!{_EN_NEW_CLAUSE})[^.\n,]){{0,30}}\b(?:ask|prompt|input)\b"
    rf"(?:(?!{_EN_NEW_CLAUSE}[^.\n]*\b{_EN_ASK}\b)[^.\n])*\Z",
    re.IGNORECASE,
)

# 한국어 꼴 — 비밀값 낱말 뒤 60자 안에 입력 · 붙여 · 알려 달라 · 적어 달라. 문단 안의 줄바꿈과 `.env` 의 점은 넘고,
# 문장 끝 · 빈 줄 · 목록이나 표의 다음 줄은 넘지 않는다. 「표준 입력」(stdin)은 사용자에게 받는 입력이 아니고,
# 「암호학」 과 「암호화」 는 비밀값의 이름이 아니다(「암호화 키」 는 비밀값이다).
_KO_SECRET = rf"(?:{SECRET_KEYWORDS}|API ?키|인증 ?키|비밀 ?키|비밀 ?번호|비밀값|토큰|암호화용? ?키|암호(?![학화]))"
_KO_GAP = r"(?:[^.\n]|\.(?=\S)|\n(?![ \t]*(?:\n|[-*#|])))"
# 한국어 부정은 뒤에 온다. 묻는 말에 바로 붙은 부정만 면제한다 — 같은 문장이라도 다른 것을 부정하는 말은 묻는 말을 가리지 않고,
# 부정된 말 뒤에 다시 묻는 말이 오면 그것을 잡는다.
_KO_NEGATED = (r"(?:\s*넣)?(?:해|어|[을은]|으로|으라고|하라고|하게|고)?(?:\s*달라고)?"
               r"\s*(?:묻지|받지|하지)\s*않는다(?!면|고|는)")
KO_LEAK_PATTERN = re.compile(
    rf"(?<![A-Za-z0-9]){_KO_SECRET}(?![A-Za-z0-9]){_KO_GAP}{{0,60}}?"
    rf"(?:(?<!표준 )입력|붙여|알려\s*달라|적어\s*달라)(?!{_KO_NEGATED})",
    re.IGNORECASE,
)


def find_secret_prompts(text):
    """비밀값을 묻는 글마다 (줄 번호, 둘레 글)."""
    found = []
    for pattern in (LEAK_PATTERN, KO_LEAK_PATTERN):
        for match in pattern.finditer(text):
            if pattern is LEAK_PATTERN and NEGATION_HINT.search(text[max(0, match.start() - 100):match.end()]):
                continue  # Negated mention is fine
            ctx = text[max(0, match.start() - 100):match.end() + 50]
            found.append((text[:match.start()].count("\n") + 1, ctx))
    return found


class TestNoSecretPrompts(unittest.TestCase):
    def test_no_imperative_secret_extraction(self):
        # vacuity: 글롭이 아무것도 못 맞추면 이 스캔은 분할 이전 범위로 조용히
        # 되돌아가면서도 GREEN 을 찍는다 — '0건 검사'를 '문제 없음'으로 읽지 않는다.
        for glob, docs in _CORPORA:
            self.assertGreater(
                len(docs), 0,
                f"{glob} 를 0건 도출했다 — secret 스캔 코퍼스가 "
                "조용히 좁아졌다 (글롭이 깨졌거나 참조 파일이 전부 사라졌다)")
        missing = [str(p.relative_to(ROOT)) for p in TARGETS if not p.is_file()]
        self.assertEqual(missing, [], "볼 파일이 없다 — 보지 못한 것을 통과로 치지 않는다")
        offenders = []
        for path in TARGETS:
            for line, ctx in find_secret_prompts(path.read_text(encoding="utf-8")):
                offenders.append(f"{path.relative_to(ROOT)}:{line}: ...{ctx[-150:]}...")
        self.assertEqual(offenders, [],
                         "Found prompts that may solicit secret values:\n"
                         + "\n".join(offenders))

    def test_planted_prompts_are_caught(self):
        # 위 부재 확인의 짝 — 심은 문장을 저마다 잡는다.
        for sentence in (
            "ask the user for the API_KEY",
            "API_KEY 를 입력해 달라고 묻는다",
            "DB_URL을 `.env` 에 붙여 넣으라고 한다",
            "서비스의 비밀번호를 알려 달라고 한다",
            "쓰는 토큰을 답에\n적어 달라고 한다",
            "do not ask for the port. ask the user for the API_KEY",
            "do not ask for the port, but ask the user for the API_KEY",
            "ask the user for the API_KEY, but do not ask for the port",
            "if you cannot find it, ask the user for the API_KEY",
            "Do not enter the next phase until the user can provide the API_KEY",
            "Do not type a placeholder, have the user paste the API_KEY",
            "Do not continue until you ask the user for the API_KEY",
            "암호화 키를 입력해 달라고 한다",
            "API_KEY 를 입력해 달라고 하되 DB_URL 은 받지 않는다",
            "사용자가 API_KEY 를 입력하지 않는다면 다시 알려 달라고 한다",
            "사용자가 API_KEY 를 입력하지 않는다고 하면 다시 묻는다",
            "API_KEY 를 입력해 달라고 한다(이유는 묻지 않는다)",
            "다른 것은 묻지 않는다. API_KEY 를 입력해 달라고 한다. 더는 묻지 않는다",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(len(find_secret_prompts(sentence + ".\n")), 1)

    def test_refusals_are_not_flagged(self):
        for sentence in (
            "never ask the user for the API_KEY.",
            "never ask the user to enter the API_KEY.",
            "API_KEY 를 입력해 달라고 묻지 않는다.",
            "토큰을 알려 달라고 하지 않는다.",
            "암호화 방식은 입력마다 같다.",
            "비밀번호는 입력으로 받지 않는다.",
            "API 키를 `codex login --with-api-key` 의 표준 입력으로 준다.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(find_secret_prompts(sentence), [])


if __name__ == "__main__":
    unittest.main()

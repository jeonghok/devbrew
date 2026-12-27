"""test_secret_scan.py — secret-scan.py blocks real values, passes identifiers,
and FAILS CLOSED. Teeth proven by a real-secret fixture that must BLOCK
(design §11, AC6). Run: python3 -m unittest (from repo root)."""
from __future__ import annotations
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = PLUGIN_ROOT / "scripts" / "secret-scan.py"


def run(payload: str, corpus: str, timeout: float | None = None) -> str:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "payload"; c = Path(d) / "corpus"
        p.write_text(payload, encoding="utf-8")
        c.write_text(corpus, encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--payload", str(p), "--corpus", str(c)],
            capture_output=True, text=True, timeout=timeout)
        return r.stdout


def scan_ok(out: str) -> bool:
    return any(line.strip() == "scan_ok: yes" for line in out.splitlines())


def blocked(out: str) -> bool:
    return "scan_ok: no" in [l.strip() for l in out.splitlines()]


def _load_module():
    spec = importlib.util.spec_from_file_location("secret_scan", SCRIPT)
    assert spec and spec.loader  # dynamic import of a hyphen-dir script path
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class SecretScanTeeth(unittest.TestCase):
    def test_github_token_blocks(self):
        secret = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"
        out = run(f'token = "{secret}"', f'token = "{secret}"')
        self.assertTrue(blocked(out), out)
        self.assertIn("finding:", out)

    def test_aws_key_blocks(self):
        secret = "AKIAIOSFODNN7EXAMPLE"
        out = run(secret, secret)
        self.assertTrue(blocked(out), out)
        self.assertIn("finding:", out)

    def test_high_entropy_in_corpus_blocks(self):
        # Mixed-charset opaque token, Shannon ≈ 5.09 ≥ 4.0. NOT hex: hex maxes at
        # log2(16)=4.0 so it never crosses the threshold — that is deliberate, it
        # stops every git SHA in the corpus from false-positiving.
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        out = run(f"key={secret}", f"key={secret}")
        self.assertTrue(blocked(out), out)
        self.assertIn("finding:", out)

    def test_identifier_and_path_pass(self):
        # Design §8: identifiers AND file paths must be nameable. Note
        # 'src/StripeWebhookHandler.ts' has Shannon ≈ 4.18 as a whole token — it
        # must still PASS because it is a path, not an opaque secret.
        payload = ("The authenticateUserWithToken function lives in "
                   "src/StripeWebhookHandler.ts and returns a Response.")
        out = run(payload, payload)
        self.assertTrue(scan_ok(out), out)

    def test_short_type_name_passes(self):
        out = run("token: string", "token: string")
        self.assertTrue(scan_ok(out), out)

    def test_long_type_name_passes(self):
        # A low-entropy type name passes because it is NOT value-shaped, not because
        # of any length floor.
        out = run("token: RequestHandler", "token: RequestHandler")
        self.assertTrue(scan_ok(out), out)

    def test_type_name_is_not_value_shaped(self):
        # The keyword rule blocks only what value_shaped() accepts.
        self.assertFalse(_load_module().value_shaped("RequestHandler", "token: RequestHandler"))

    def test_fail_closed_on_unreadable(self):
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--payload", "/no/such", "--corpus", "/no/such"],
            capture_output=True, text=True)
        self.assertTrue(blocked(r.stdout), r.stdout)

    def test_nonhttp_url_credentials_block(self):
        # DB/broker connection strings with embedded creds must block regardless of
        # the password's entropy — a KNOWN (corpus-independent) pattern. Includes the
        # password-only userinfo form (redis://:pass@) which needs the empty-user regex.
        for url in ("postgres://user:s3cr3tpassword@db:5432/app",
                    "redis://:hunter2hunter2hunter2@cache:6379"):
            out = run(url, url)
            self.assertTrue(blocked(out), f"{url}\n{out}")
            self.assertIn("finding:", out)

    def test_degraded_corpus_fails_closed(self):
        # Teeth for the corpus-integrity precondition: a degraded (no-merge-base)
        # corpus silently no-ops the corpus-gated detectors, so a high-entropy secret
        # NOT present in the thin corpus would otherwise pass. The scanner must FAIL
        # CLOSED on the degraded header marker rather than certify it clean.
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"   # high-entropy, absent from corpus
        corpus = "=== QG CORPUS (degraded: no merge-base) ===\n"
        out = run(f"key={secret}", corpus)
        self.assertTrue(blocked(out), out)
        self.assertIn("corpus degraded", out)

    GH = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"
    GOOGLE = "AIza" + "Sy__B1c2D3e4F5g6H7i8J9k0L1m2N3o4P5q"   # 키 자체에 __ 가 든다

    def test_split_known_keys_block(self):
        g, a = self.GH, self.GOOGLE
        cases = {
            "comment": g[:12] + "<!-- x -->" + g[12:],
            "comment over lines": g[:12] + "<!-- x\ny -->" + g[12:],
            "bold **": g[:12] + "**" + g[12:],
            "bold __": g[:12] + "__" + g[12:],
            "entity": g[:12] + "&#%d;" % ord(g[12]) + g[13:],
            "backslash": g.replace("_", "\\_"),
            "mixed": g[:8] + "<!-- -->" + g[8:14] + "**" + g[14:].replace("K", "&#75;"),
            "own __ split by **": a[:12] + "**" + a[12:],
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_split_by_empty_comment_blocks(self):
        # `<!-->` and `<!--->` are whole comments too: they render as nothing.
        for mark in ("<!-->", "<!--->"):
            with self.subTest(mark):
                self.assertTrue(blocked(run(self.GH[:12] + mark + self.GH[12:], "")))

    def test_unsplit_keys_still_block(self):   # 양성 대조
        for key in (self.GH, self.GOOGLE):
            with self.subTest(key[:4]):
                self.assertTrue(blocked(run(key, "")))

    def test_plain_text_with_same_marks_passes(self):
        text = ("**`authenticateUserWithToken`** 는 `src/__init__.py` 에 있다 <!-- 메모 --> A &amp; B, "
                "별표는 \\* 로 쓴다. **password**: 문자열, commit df4e6d247c0a")
        self.assertTrue(scan_ok(run(text, text)))

    def test_underscore_wrapped_key_with_own_underscores_blocks(self):
        # `__KEY__` renders bold and keeps the key's own inner `__`.
        a = self.GOOGLE
        cases = {
            "bold __": "__" + a + "__",
            "in a sentence": "the key is __" + a + "__.",
            "and split by **": "__" + a[:12] + "**" + a[12:] + "__",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_key_between_literal_comment_marks_blocks(self):
        # `<!--` and `-->` written as text (code spans) are not a comment: what
        # sits between them stays on screen.
        g, a = self.GH, self.GOOGLE
        cases = {
            "wrapped __": "__" + g + "__",
            "wrapped __, own __": "__" + a + "__",
            "backslash": g.replace("_", "\\_"),
            "split **": g[:12] + "**" + g[12:],
            "split ** and entity": g[:8] + "**" + g[8:12] + "&#%d;" % ord(g[12]) + g[13:],
        }
        for name, inner in cases.items():
            with self.subTest(name):
                payload = "`<!--` 는 주석을 연다. " + inner + " `-->` 는 닫는다."
                self.assertTrue(blocked(run(payload, "")))
        with self.subTest("indented code"):
            payload = "    <!--\n\n__" + a + "__\n\n    -->"
            self.assertTrue(blocked(run(payload, "")))

    def test_comment_split_after_a_literal_opener_blocks(self):
        g = self.GH
        cases = {
            "comment": g[:12] + "<!-- x -->" + g[12:],
            "comment and **": g[:8] + "**" + g[8:12] + "<!-- x -->" + g[12:],
        }
        for name, inner in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run("`<!--` 는 주석을 연다. " + inner, "")))
        with self.subTest("indented code"):
            payload = "    <!--\n\n" + cases["comment"]
            self.assertTrue(blocked(run(payload, "")))

    def test_plain_text_with_literal_marks_and_edge_underscores_passes(self):
        text = ("`<!--` 로 열고 __주의__ `__init__` 과 `__main__` 을 본 뒤 `-->` 로 닫는다. "
                "__token__: RequestHandler <!-- 바깥 <!-- 안 --> 메모")
        self.assertTrue(scan_ok(run(text, text)))

    def test_comment_holding_an_opener_blocks(self):
        g = self.GH
        split = g[:12] + "<!-- <!-- x -->" + g[12:]
        cases = {
            "alone": split,
            # the backticks sit in two list items: on screen they pair nothing
            "between stray backticks": "- ` 하나\n- " + split + "\n- 둘 `",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_literal_opener_then_comment_holding_an_opener_blocks(self):
        # The first `<!--` is text; the later one opens a comment with `<!--` in it.
        g = self.GH
        split = g[:12] + "<!-- x <!-- y -->" + g[12:]
        cases = {
            "code span": "`<!--` a " + split,
            "double backticks": "`` ` <!-- `` a " + split,
            "backslash": "\\<!-- a " + split,
            "backtick fence": "```html\n<!--\n\n```\n" + split,
            "tilde fence": "~~~\n<!--\n~~~\n" + split,
            "triple backticks in a line": "``` <!-- ``` a " + split,
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_plain_text_with_comment_examples_in_code_passes(self):
        text = ("예시는 `<!-- 메모 -->` 이고 짝 없는 ` 백틱 하나가 있다.\n\n"
                "```html\n<!-- 머리말 -->\n\n<p>본문</p>\n```\n\n~~~\n<!-- 끝 -->\n~~~\n\n"
                "\\<!-- 는 글자다. `` ` `` 와 <!-- 닫지 않은 표시 ` 도 있다.")
        self.assertTrue(scan_ok(run(text, text)))


    # One made-up key per rule with a word boundary, built from pieces.
    KEYS = {
        "aws-access-key": "AKIA" + "IOSFODNN7EXAMPLE",
        "github-token": GH,
        "github-pat": "github_" + "pat_" + "11ABCDE0000aaaaBBBBccccDDDD",
        "slack-token": "xox" + "b-" + "1234567890abcdefghij",   # no `-` to back off to
        "google-api-key": GOOGLE,
        "stripe-key": "sk_" + "live_" + "4eC39HqLyjWZp7dpBTM0zq1k",
        "jwt": ".".join(["eyJ" + "hbGciOiJIUzI1NiJ9", "eyJ" + "zdWIiOiIxMjM0NTY3ODkwIn0",
                         "dozjgNryP4J3jVmNHl0w5N"]),
        "credential-url": "postgres://" + "user:" + "s3cr3tpassword" + "@db:5432/app",
    }

    def test_known_key_with_hangul_attached_blocks(self):
        # A Unicode `\b` reads Hangul as part of the word.
        for rule, key in self.KEYS.items():
            for where, payload in (("before", "값은" + key), ("after", key + "를 쓴다")):
                with self.subTest(rule=rule, hangul=where):
                    out = run(payload, "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_key_ending_in_hyphen_blocks(self):
        # No ASCII word boundary follows `-`; before Hangul, a space or the end the
        # key must still block, and before a letter it keeps blocking.
        keys = {
            "google-api-key": self.GOOGLE[:-1] + "-",
            "slack-token": "xox" + "b-" + "123456789-",   # exactly the 10-char minimum
        }
        for rule, key in keys.items():
            for where, tail in (("hangul", "를 쓴다"), ("space", " 이다"), ("end", ""), ("letter", "x")):
                with self.subTest(rule=rule, followed_by=where):
                    out = run(key + tail, "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_keyword_with_hangul_attached_blocks(self):
        # `password=X` is one token on the line; only the keyword rule reads X alone.
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        cases = {
            "before": "비밀번호password=" + secret,
            "after": "password를=" + secret,
        }
        for name, payload in cases.items():
            with self.subTest(name):
                out = run(payload, secret)
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: keyword+", out)

    def test_plain_text_with_hangul_attached_passes(self):
        text = ("함수authenticateUserWithToken는 src/__init__.py에 있고 ghp_로 시작하는 토큰과 "
                "AKIA라는 접두사, xoxb-뒤의 값, github_pat_이라는 이름, sk_live_키, eyJ로 시작하는 글, "
                "AIza도 말한다. 주소postgres://db:5432/app를 쓴다. 비밀번호password를: 문자열")
        self.assertTrue(scan_ok(run(text, text)))

    def test_key_stuck_to_a_code_fence_blocks(self):
        # The word after ``` reads as a language name; a key stuck there is that word.
        for rule, key in self.KEYS.items():
            cases = {"one line": "```" + key + "```", "opening line": "```" + key + "\n```",
                     "letters before": "key```" + key + "```",
                     "word after the closing mark": "```" + key + "```bash"}
            for where, payload in cases.items():
                with self.subTest(rule=rule, fence=where):
                    out = run(payload, "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_fence_word_stuck_after_a_key_blocks(self):
        # The word after ``` is no part of the key in front of it.
        for rule in ("aws-access-key", "google-api-key"):
            with self.subTest(rule):
                out = run(self.KEYS[rule] + "```bash", "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: " + rule + " ", out)

    def test_line_that_hits_both_fence_readings_is_reported_once(self):
        out = run("```bash " + self.KEYS["aws-access-key"] + "```", "")
        self.assertEqual(out.count("finding:"), 1, out)

    def test_plain_code_blocks_with_language_names_pass(self):
        langs = ("python", "python3", "bash", "json", "yaml", "typescript", "objective-c",
                 "c++", "plaintext", "mermaid", 'ts title="x.ts"', "")
        blocks = ["```" + lang + "\nauthenticateUserWithToken(src/__init__.py)\n```" for lang in langs]
        for lang, text in zip(langs, blocks):
            with self.subTest(lang or "(no name)"):
                self.assertTrue(scan_ok(run(text, text)))
        with self.subTest("all in one text"):
            text = "\n".join(blocks) + "\n한 줄로 쓴 ```authenticateUserWithToken``` 도 있다."
            self.assertTrue(scan_ok(run(text, text)))

    def test_corpus_value_in_a_fence_with_a_word_after_blocks(self):
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        out = run("```" + secret + "```bash", secret)
        self.assertTrue(blocked(out), out)
        self.assertIn("finding: high-entropy-in-corpus", out)

    def test_key_split_by_a_fence_mark_still_blocks(self):
        # With no word after it ``` comes out and the halves join, as they always did.
        g = self.GH
        cases = {
            "four backticks": g[:12] + "````" + g[12:],
            "before the underscore": g[:3] + "```" + g[3:],
        }
        for name, payload in cases.items():
            with self.subTest(name):
                out = run(payload, "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: github-token ", out)

    def test_key_split_by_a_code_fence_mark_blocks(self):
        # The letters after ``` are the rest of the key, not a language name.
        for rule, key in self.KEYS.items():
            self.assertRegex(key[12], "[A-Za-z0-9]")
            for marks in ("```", "````"):
                with self.subTest(rule=rule, marks=marks):
                    out = run(key[:12] + marks + key[12:], "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_key_in_a_code_span_with_a_letter_attached_blocks(self):
        for rule, key in self.KEYS.items():
            cases = {"letters before": "is`" + key + "`", "letters after": "`" + key + "`is",
                     "both sides": "is`" + key + "`is", "double backticks": "is``" + key + "``is"}
            for where, payload in cases.items():
                with self.subTest(rule=rule, span=where):
                    out = run(payload, "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_corpus_value_in_a_code_span_with_a_letter_attached_blocks(self):
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        out = run("is`" + secret + "`is", secret)
        self.assertTrue(blocked(out), out)
        self.assertIn("finding: high-entropy-in-corpus", out)

    def test_key_stuck_to_a_language_name_blocks(self):
        for rule, key in self.KEYS.items():
            for lang in ("bash", "python3", "objective-c", "objective_c", "c++", "c#", "1c"):
                with self.subTest(rule=rule, lang=lang):
                    out = run("```" + lang + key + "\n```", "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: " + rule + " ", out)

    def test_key_shape_inside_a_word_passes_unless_a_fence_opens_it(self):
        # The word boundary in front of a key is dropped right after ``` only.
        word = "bash" + self.KEYS["aws-access-key"]
        self.assertTrue(blocked(run("```" + word, "")))   # the same word, caught there
        cases = {"plain": word, "code span": "`" + word + "`", "double backticks": "``" + word + "``",
                 "later on the fence line": "```bash " + word, "line after": "```bash\n" + word + "\n```"}
        for where, payload in cases.items():
            with self.subTest(where):
                out = run(payload, "")
                self.assertTrue(scan_ok(out), out)

    def test_plain_text_with_words_stuck_to_backticks_passes(self):
        cases = {
            "word around a span": "is`authenticateUserWithToken`의 값, `authenticateUserWithToken`is, "
                                  "src`/__init__.py`, get``StripeWebhookHandler``s",
            "word stuck to a language name": "```bashauthenticateUserWithToken(src/__init__.py)\n```",
            "word split by a fence mark": "authenticateUser```WithToken 과 StripeWebhook````Handler",
            "key prefixes alone": "`ghp_`로 시작하고 is`AKIA`, `xoxb-`is, `github_pat_`, ```bashghp_ 와 "
                                  "`sk_live_`x, `eyJ`, `AIza`도 말한다. 주소는 is`postgres://db:5432/app`is",
        }
        for name, text in cases.items():
            with self.subTest(name):
                out = run(text, text)
                self.assertTrue(scan_ok(out), out)

    def test_key_split_by_mixed_backtick_runs_still_blocks(self):
        # Each of these is whole in one backtick reading only.
        k = self.KEYS["aws-access-key"]
        cases = {
            "a language name inside the key": k[:8] + "```bash`" + k[8:],
            "a single backtick inside, letters around the fence": "is```" + k[:8] + "`" + k[8:] + "```is",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                out = run(payload, "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: aws-access-key ", out)

    BREAKS = {   # how a key can be cut without the reader seeing it
        "backslash": lambda k, i: k[:i] + "\\" + k[i:],
        "entity": lambda k, i: k[:i] + "&#%d;" % ord(k[i]) + k[i + 1:],
        "comment": lambda k, i: k[:i] + "<!-- x -->" + k[i:],
        "backticks": lambda k, i: k[:i] + "```" + k[i:],
    }

    def test_bold_key_with_a_letter_attached_and_split_blocks(self):
        # The bold marks part the key from the letters around it: taking them out
        # glues it to those letters, leaving them in hides what they split.
        for rule, key in self.KEYS.items():
            cut = next((i for i, c in enumerate(key) if c in "_-.:"), None)
            for name, split in self.BREAKS.items():
                if name == "backslash" and cut is None:
                    continue                    # a backslash only hides before punctuation
                inner = split(key, cut if name == "backslash" else 5)
                for where, payload in (("before", "key**" + inner + "**"), ("both sides", "is**" + inner + "**is"),
                                       ("code span", "is`" + inner + "`is")):
                    if name == "backticks" and where == "code span":
                        continue                # two runs of backticks: the test below
                    with self.subTest(rule=rule, split=name, attached=where):
                        self.assertTrue(blocked(run(payload, "")))

    def test_key_in_a_code_span_split_by_a_longer_run_blocks(self):
        for rule, key in self.KEYS.items():
            with self.subTest(rule):
                self.assertTrue(blocked(run("is`" + key[:8] + "```" + key[8:] + "`is", "")))

    def test_marks_that_belong_to_the_value_block(self):
        three = "AIza" + "Sy___B1c2D3e4F5g6H7i8J9k0L1m2N3o4P5"
        ends = "AIza" + "Sy__B1c2D3e4F5g6H7i8J9k0L1m2N3o4P5_"
        url = "redis" + "://:"
        cases = {
            "password of stars": url + "**@localhost",
            "password of stars, scheme in backticks": "`redis" + "`://user:**@localhost",
            "password of stars, entity": url + "**&#64;localhost",
            "password of stars, backslash": url + "**\\@localhost",
            "password of stars, comment": url + "**<!-- x -->@localhost",
            "password of underscores, entity": url + "__&#64;localhost",
            "three underscores in a bold key": "__" + three + "__",
            "same, in a sentence and split": "키는 __" + three[:20] + "&#%d;" % ord(three[20]) + three[21:] + "__ 이다",
            "bold key ending in an underscore": "__" + ends + "__",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assertTrue(blocked(run(payload, "")))

    def test_url_with_only_marks_for_a_password_passes(self):
        # Only marks, backticks and comments stand where the password would be.
        head, note = "redis" + "://", "<!-- no password -->"
        cases = {
            "comment": head + "user:" + note + "@cache",
            "two comments": head + "user:" + note + note + "@cache",
            "comment, no user": head + ":" + note + "@cache",
            "backtick": head + "user:`@cache`",
            "two backticks": head + "user:``@cache",
            "three backticks": head + "user:```@cache",
            "comment in backticks": head + "user:`" + note + "`@cache",
            "bold user": head + "**user**:" + note + "@cache",
            "comment in bold": head + "user:**" + note + "**@cache",
            "comment in bold underscores": head + "user:__" + note + "__@cache",
            "comment in italics": head + "user:*" + note + "*@cache",
            "comment in strikethrough": head + "user:~~" + note + "~~@cache",
            "bold address": "**" + head + "user:" + note + "@cache**",
            "backslash": "redis\\://user:" + note + "\\@cache",
            "backslash before the comment": head + "user:\\" + note + "@cache",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                out = run(payload, "")
                self.assertTrue(scan_ok(out), out)

    def test_url_password_with_a_mark_anywhere_blocks(self):
        password = "p!w"
        for mark in ("<!-- x -->", "**", "__", "`", "``", "```", "\\"):
            for i in range(len(password) + 1):
                with self.subTest(mark=mark, at=i):
                    out = run("redis" + "://user:" + password[:i] + mark + password[i:] + "@cache", "")
                    self.assertTrue(blocked(out), out)
                    self.assertIn("finding: credential-url ", out)

    def test_url_password_with_a_comment_and_a_mark_in_front_blocks(self):
        for mark in ("*", "~~"):
            with self.subTest(mark):
                out = run("redis" + "://user:<!-- x -->" + mark + "p1w@cache", "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: credential-url ", out)

    def test_url_split_between_the_colon_and_the_slashes_blocks(self):
        for mark in ("**", "<!-- x -->"):
            with self.subTest(mark):
                out = run("redis" + ":" + mark + "//user:p1w@h", "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: credential-url ", out)

    def test_split_pem_header_blocks(self):
        for mark in ("**", "<!-- x -->"):
            with self.subTest(mark):
                out = run("-----BEGIN RSA " + mark + "PRI" + mark + "VATE KEY-----", "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: pem-private-key ", out)

    def test_plain_text_with_marks_stuck_to_words_passes(self):
        text = ("is**authenticateUserWithToken**의 값, get**Stripe\\_Webhook\\_Handler**is, __init__&#46;py, "
                "test__plain__case__name, `__main__`과 **`src/__init__.py`**is, ___강조___, a ** b ** c, "
                "주소는 is**redis://localhost:6379/0**is, key**ghp\\_**is, **AKIA**is")
        self.assertTrue(scan_ok(run(text, text)))

    def test_key_that_the_same_mark_splits_and_parts_from_letters_blocks(self):
        # One mark is inside the key and its twin stands between the key and a word:
        # reading both the same way either glues the word on or leaves the key cut.
        for rule, key in self.KEYS.items():
            for mark in ("**", "```") + (("`", "__") if rule in ("aws-access-key", "google-api-key") else ()):
                cut = key[:6] + mark + key[6:]
                for where, payload in (("after", cut + mark + "end"), ("both sides", "is" + mark + cut + mark + "is")):
                    with self.subTest(rule=rule, mark=mark, letters=where):
                        out = run(payload, "")
                        self.assertTrue(blocked(out), out)
                        self.assertIn("finding: " + rule + " ", out)

    def test_key_split_after_a_language_name_blocks(self):
        for rule, key in self.KEYS.items():
            with self.subTest(rule):
                self.assertTrue(blocked(run("```bash" + key[:6] + "```" + key[6:] + "```end", "")))

    def test_google_key_with_own_and_bold_underscores_blocks(self):
        # The key has a fixed length, so which `__` are its own has to come out right.
        a, b = self.GOOGLE, "AIza" + "Sy-__1c2D3e4F5g6H7__J9k0L1m2N3o4P5_"
        cases = {
            "escaped, entity after": "__" + a.replace("__B", "\\__&#66;") + "__",
            "split next to a hyphen of its own": "__" + b[:7] + "__" + b[7:] + "__",
            "split by a comment inside its own": "__" + a.replace("__", "_<!-- x -->_") + "__",
            "after a word full of underscores": "_" * 66 + " __" + b[:7] + "__" + b[7:] + "__",
        }
        for name, payload in cases.items():
            with self.subTest(name):
                out = run(payload, "")
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: google-api-key ", out)

    def test_corpus_value_that_the_same_mark_splits_and_parts_blocks(self):
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        for mark in ("**", "```", "__"):
            with self.subTest(mark):
                out = run("is" + mark + secret[:9] + mark + secret[9:] + mark + "is", secret)
                self.assertTrue(blocked(out), out)
                self.assertIn("finding: high-entropy-in-corpus", out)

    def test_corpus_value_after_64_marked_pieces_blocks(self):
        secret = "Kj8xQvN2mZ4pR7wL9tB3cF6yD1sA5gH0uE"
        line = "a**" * 70 + "**".join(secret[i:i + 5] for i in range(0, len(secret), 5))
        out = run(line, secret)
        self.assertTrue(blocked(out), out)
        self.assertIn("finding: high-entropy-in-corpus", out)

    def test_corpus_value_split_into_more_than_64_pieces_blocks(self):
        # Only the whole value looks opaque. The first 65 pieces have too few different
        # characters, and without the first piece there is no digit.
        head, tail = "7" + ("qwertyuiopasdf" * 5)[:64], "GHJKLZXCVBNM"
        value = head + tail
        out = run("**".join([*head, tail]), value)
        self.assertTrue(blocked(out), out)
        self.assertIn("finding: high-entropy-in-corpus", out)

    def test_corpus_value_with_own_and_bold_underscores_blocks(self):
        # Own `__` between letters, a bold one next to the hyphen.
        out = run("__6jgD2cu__vxpL0__-Rt1BEKNy", "6jgD2cu__vxpL0-Rt1BEKNy")
        self.assertTrue(blocked(out), out)
        self.assertIn("finding: high-entropy-in-corpus", out)

    def test_plain_text_with_marks_inside_words_passes(self):
        text = ("get**Stripe**Webhook**Handler, `src`/`__init__`.py, authenticate```User```With```Token, "
                "AKIA**라는** 접두사, sk_**live**_ 와 eyJ**로** 시작하는 글, __token__: Request**Handler**, "
                "is**redis**://localhost:6379/0**is, | " + "`__init__` | " * 40 + "AIza__키__")
        self.assertTrue(scan_ok(run(text, text)))

    def test_long_lines_with_many_marks_finish(self):
        big = "word_1 " * 150_000
        cases = {
            "many bold underscores": ("abcdefghijklmnop0__" + "a1__" * 1_800 + " AIza", ""),
            "the same, large corpus": ("abcdefghijklmnop0__" + "a1__" * 1_800 + " AIza", big),
            "many dots before a url": ("a." * 120_000 + "://u:", ""),
        }
        for name, (payload, corpus) in cases.items():
            with self.subTest(name):
                self.assertIn("scan_ok:", run(payload, corpus, timeout=10))


if __name__ == "__main__":
    unittest.main()

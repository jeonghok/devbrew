#!/usr/bin/env python3
"""secret-scan.py — the sole content hard-block for the publish sink of qg (publish-comment.sh).

Targets VALUES, not identifiers (design §7). FAIL CLOSED: any error/unreadable
→ scan_ok: no. The orchestrator gates on the literal `scan_ok: yes` line, NEVER
on exit code (a pipe can swallow the code — v2.7.0 fail-open lesson).

The raw payload is scanned first. If that finds nothing, the same rules run over
the payload with four split marks undone — HTML comments, bold `**` / `__`,
character entities, backslashes before ASCII punctuation — so a key split by them
is still caught. A key split by any other mark (HTML tags, italics,
strikethrough, zero-width characters) is NOT caught. Markdown is not parsed: a
`<!--` written as text is told apart only in code fences, code spans and after a
backslash. Elsewhere (an indented code block, a fence inside a quote) a split
that depends on telling them apart can still pass.

Each line of these texts is scanned with its backticks removed, in four readings
(`fence_readings`): backticks either join what is on their two sides or stand for a
space, and a word stuck after ``` is either dropped as a language name or kept. If
none hits, a known key stuck to a language name right after ``` is looked for.

Usage: secret-scan.py --payload <file> --corpus <file>
"""
from __future__ import annotations
import argparse
import html
import math
import re
import string
import sys
from collections import Counter

ENTROPY_THRESHOLD = 4.0   # bits/char. Shannon H ≤ log2(len); len<16 ⇒ H<4.0
MIN_ENTROPY_LEN = 16      # (log2(15)=3.907) ⇒ entropy path unreachable <16 chars.

# Word boundaries around keys are read as ASCII: to a Unicode `\b` Hangul is part
# of the word, so a key with a particle stuck to it passed.
# The end is `\b` or "no ASCII word character next": a key ending in `-` has no
# ASCII `\b` before Hangul or a space, and still needs `\b` before a letter.
KEY_END = r"(?:\b|(?!\w))"
KNOWN_PATTERNS = [
    ("aws-access-key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}" + KEY_END, re.ASCII)),
    ("github-token", re.compile(r"\b(ghp|gho|ghs|ghu)_[A-Za-z0-9]{36,}" + KEY_END, re.ASCII)),
    ("github-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}" + KEY_END, re.ASCII)),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}" + KEY_END, re.ASCII)),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}" + KEY_END, re.ASCII)),
    ("stripe-key", re.compile(r"\b(sk|rk)_live_[0-9A-Za-z]{24,}" + KEY_END, re.ASCII)),
    ("pem-private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}",
                       re.ASCII)),
    # Scheme-AGNOSTIC credential-in-URL: any `scheme://[user]:pass@host`, not just
    # http(s) — DB/broker connection strings (postgres://, mysql://, redis://:pass@,
    # mongodb://, amqp://) leak low-entropy passwords the entropy heuristic misses.
    # userinfo user part is OPTIONAL (`[^\s/:@]*`) so password-only `redis://:pass@`
    # is caught. This is a KNOWN pattern (corpus-independent) precisely because a
    # low-entropy URL password can never cross the entropy floor.
    # ASCII for the `\b` alone: `\s` below keeps its Unicode meaning.
    ("credential-url", re.compile(r"(?a:\b)[a-zA-Z][a-zA-Z0-9+.\-]*://[^\s/:@]*:[^\s/:@]+@")),
]
# The same rules for a key stuck to a language name (```bashKEY): right after ```,
# and nowhere else, name characters may stand where the rule wants a word boundary.
# The length cap is well above any real name and keeps a long line from being
# rescanned from each of its characters.
KNOWN_AFTER_LANGUAGE = [
    (name, re.compile(r"```[A-Za-z0-9_+#./\-]{0,40}?"
                      + re.sub(r"^(?:\\b|\(\?a:\\b\))", "", pat.pattern), pat.flags))
    for name, pat in KNOWN_PATTERNS]
# The same ASCII boundaries, written out: an ASCII flag here would also narrow (?i),
# which lets `ſ` and the Kelvin sign stand for `s` and `k`.
KEYWORD = re.compile(r"(?<![A-Za-z0-9_])"
                     r"(?i:password|passwd|secret|token|api[_-]?key|apikey|access[_-]?key)"
                     r"(?![A-Za-z0-9_])")
ASSIGN = re.compile(r"[:=]\s*(.+)$")
QUOTED = re.compile(r"""(['"])([^'"]{8,})\1""")
# SECRET_TOKEN excludes '/' and '.' so file paths (src/x.ts) tokenize into their
# short segments and are never treated as one high-entropy blob (design §8).
SECRET_TOKEN = re.compile(r"[A-Za-z0-9_+=-]{16,}")
# `<!-->` and `<!--->` are whole (empty) comments too.
HTML_COMMENT = re.compile(r"<!--(?:-?>|.*?-->)", re.DOTALL)
# The same, but never running across a second `<!--`: a `<!--` written as text
# must not take the start of a key that a real comment splits further on.
INNER_COMMENT = re.compile(r"<!--(?:-?>|(?:(?!<!--).)*?-->)", re.DOTALL)
# Left to right, whatever opens first wins: a `<!--` after a backslash, in a fence
# or in a code span is text ("kept"), any other runs to the first `-->`. "unclosed"
# takes the rest at once, so repeated openers with no `-->` are not each rescanned.
READ_IN_ORDER = re.compile(
    r"(?P<kept>\\."
    r"|^ {0,3}(?P<fence>`{3,}(?=[^`\n]*$)|~{3,}).*?(?:^ {0,3}(?P=fence)[`~]*[ \t]*$|\Z)"
    r"|(?<!`)(?P<ticks>`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)(?P=ticks)(?!`))"
    r"|<!--(?:-?>|.*?-->)"
    r"|(?P<unclosed><!--.*)",
    re.MULTILINE | re.DOTALL)
# `__` with no ASCII letter or digit on one side — where bold opens or closes.
EDGE_UNDERSCORES = re.compile(r"(?<![A-Za-z0-9])__|__(?![A-Za-z0-9])")
MD_ESCAPE = re.compile(r"\\([" + re.escape(string.punctuation) + r"])")


def shannon(s: str) -> float:
    if not s:
        return 0.0
    n = len(s)
    return -sum((c / n) * math.log2(c / n) for c in Counter(s).values())


def normalize(text: str) -> str:
    text = re.sub(r"```[a-zA-Z0-9]*", "", text)   # markdown-unwrap code fences
    return text.replace("`", "")


def fence_readings(line: str) -> list[str]:
    """The line without its backticks, read four ways, since a key may touch them:

    - the word after ``` dropped as a language name, the rest joined (`normalize`)
    - ``` as a space, shorter runs joined: the word stays and stands on its own
    - every run joined: a key split by ``` is whole again
    - every run as a space: a key in a code span is not glued to letters around it
    """
    readings = (normalize(line),
                re.sub(r"`{3,}", " ", line).replace("`", ""),
                line.replace("`", ""),
                re.sub(r"`+", " ", line))
    return list(dict.fromkeys(r.strip() for r in readings))


def rendered_views(text: str) -> list[str]:
    """The text as it may read on screen, with the split marks undone. Text alone
    does not say which `<!--` opens a comment or which `__` is bold, so each
    reading is its own view:

    - comments removed; only the innermost removed; removed as read in order;
      none removed (written as text)
    - and for each: `**` removed; `**` and every `__`; `**` and the `__` at word
      edges — a key may carry `__` itself
    """
    views = []
    for base in (HTML_COMMENT.sub("", text),
                 INNER_COMMENT.sub("", text),
                 READ_IN_ORDER.sub(lambda m: m["kept"] or m["unclosed"] or "", text),
                 text):
        stars = base.replace("**", "")
        for view in (stars, stars.replace("__", ""), EDGE_UNDERSCORES.sub("", stars)):
            views.append(html.unescape(MD_ESCAPE.sub(r"\1", view)))
    return list(dict.fromkeys(views))                  # same text, one scan


def _known(s: str, patterns=KNOWN_PATTERNS):
    for name, pat in patterns:
        if pat.search(s):
            return name
    return None


def _looks_secret(tok: str) -> bool:
    """Opaque, secret-shaped: a known vendor pattern, OR a ≥16-char run that mixes
    letters AND digits with Shannon ≥ 4.0. Pure-alpha identifiers
    (authenticateUserWithToken, StripeWebhookHandler), file paths (contain '/',
    excluded by SECRET_TOKEN), and hex/SHA (entropy < 4.0) are NOT secret-shaped —
    reconciles §7(b) with the §8 mandate that identifiers/paths stay nameable."""
    if _known(tok):
        return True
    if not SECRET_TOKEN.fullmatch(tok):
        return False
    return bool(re.search(r"[A-Za-z]", tok) and re.search(r"[0-9]", tok)
                and len(tok) >= MIN_ENTROPY_LEN and shannon(tok) >= ENTROPY_THRESHOLD)


def _high_entropy_in_corpus(s: str, corpus: str):
    for tok in SECRET_TOKEN.findall(s):
        if _looks_secret(tok) and tok in corpus:
            return "high-entropy-in-corpus"
    return None


def _quoted_source_value(s: str, corpus: str):
    for q in QUOTED.finditer(s):
        v = q.group(2)
        if v in corpus and _looks_secret(v):
            return "quoted-source-value"
    return None


def value_shaped(rhs: str, corpus: str):
    """RHS is value-shaped iff one of the three value blockers matches. Low-entropy
    dictionary RHS (type names/identifiers) returns None regardless of length."""
    return _known(rhs) or _high_entropy_in_corpus(rhs, corpus) or _quoted_source_value(rhs, corpus)


def scan(payload: str, corpus: str):
    findings = []
    for raw in payload.splitlines():
        for line in fence_readings(raw):
            hit = _known(line) or _high_entropy_in_corpus(line, corpus) or _quoted_source_value(line, corpus)
            if not hit and KEYWORD.search(line):          # keyword = subordinate refinement
                m = ASSIGN.search(line)
                if m:
                    why = value_shaped(m.group(1).strip(), corpus)
                    if why:
                        hit = f"keyword+{why}"
            if hit:
                findings.append(f"finding: {hit} [redacted]")
                break                                     # one finding per line
        else:
            hit = _known(raw, KNOWN_AFTER_LANGUAGE)
            if hit:
                findings.append(f"finding: {hit} [redacted]")
    return findings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", required=True)
    ap.add_argument("--corpus", required=True)
    args = ap.parse_args()
    try:
        payload = open(args.payload, encoding="utf-8", errors="replace").read()
        corpus = open(args.corpus, encoding="utf-8", errors="replace").read()
        # Corpus-integrity precondition (FAIL CLOSED): the two corpus-gated
        # detectors (_high_entropy_in_corpus / _quoted_source_value) silently
        # no-op on a degraded/thin corpus, leaving only the 9 vendor patterns.
        # publish-comment.sh signals a degraded corpus (no merge-base, or the
        # build failed) with a `=== QG CORPUS (degraded: ...` header line; treat
        # that as un-scannable, not clean. Anchored on the exact header (^,
        # MULTILINE) so file contents that merely mention "degraded" never
        # false-trigger the block.
        if re.search(r"^=== QG CORPUS \(degraded", corpus, re.MULTILINE):
            print("scan_ok: no")
            print("finding: corpus degraded (no merge-base or corpus build failed) — fail-closed")
            return 2
        findings = scan(payload, corpus)
        if not findings:                               # views only ever add a block
            for view in rendered_views(payload):
                findings = scan(view, corpus)
                if findings:
                    break
    except Exception as e:                             # FAIL CLOSED
        print("scan_ok: no")
        print(f"finding: scan error ({type(e).__name__}) — fail-closed")
        return 2
    if findings:
        print("scan_ok: no")
        for f in findings:
            print(f)
        return 1
    print("scan_ok: yes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

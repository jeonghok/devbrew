#!/usr/bin/env python3
"""secret-scan.py — the sole content hard-block for the publish sink of qg (publish-comment.sh).

Targets VALUES, not identifiers (design §7). FAIL CLOSED: any error/unreadable
→ scan_ok: no. publish-comment.sh gates on the literal `scan_ok: yes` line, NEVER
on exit code (a pipe can swallow the code — v2.7.0 fail-open lesson).

The raw payload is scanned first. If that finds nothing, the same rules run over
the payload as it may read on screen (`rendered_views`): comments out, character
entities and backslashes before ASCII punctuation decoded.

A split mark — a comment, backticks, bold `**` / `__` — is not guessed to be one
thing. It becomes a mark character, and the rules let that character stand anywhere
inside a key (it split the key) and count it as the edge of a word (it parted the
key from the letters around it). One reading so covers every mix of the two. Only
`__`, which may also belong to the key (`underscore_readings`), and the word right
after ```, which may be a language name (`line_readings`), are read more than once.

NOT caught: a key split by any other mark (HTML tags, italics, strikethrough,
zero-width characters) or by a line break, and a key wrapped in a single `_`. Four
rare shapes:
- a corpus value with two or more `_` in a row, only part of it bold by `__`
- a Google key with `__` of its own that `__` also splits, stuck to a word with some
  60 underscores before it (MAX_PAIRS)
- a corpus value of much repeated characters that marks join to other letters and cut
  into more than MAX_PIECES pieces
- a URL whose password is only `*`, `_` or `~` and that also holds bold marks, backticks
  or a comment, or whose password is only backticks
Markdown is not parsed: a `<!--` written as text is told apart only in code fences,
code spans and after a backslash. Elsewhere (an indented code block, a fence inside a
quote) a split that depends on telling them apart can still pass.

Usage: secret-scan.py --payload <file> --corpus <file>
"""
from __future__ import annotations
import argparse
import functools
import html
import math
import re
import string
import sys
from collections import Counter

ENTROPY_THRESHOLD = 4.0   # bits/char. Shannon H ≤ log2(len); len<16 ⇒ H<4.0
MIN_ENTROPY_LEN = 16      # (log2(15)=3.907) ⇒ entropy path unreachable <16 chars.

# What a split mark becomes: a run of three or more backticks is FENCE (a language
# name may follow it), any other is MARK. Neither is a word character, so `\b` holds
# next to them, and no rule's characters include them unless written here.
MARK, FENCE = "\x00", "\x01"
MARKS = MARK + FENCE


def _word(text: str) -> str:
    """The text itself, with split marks allowed between its characters."""
    return f"[{MARKS}]*".join(re.escape(c) for c in text)


def _chars(cls: str, least: int, more: bool = False) -> str:
    """`least` characters of the class with marks allowed among them; `more` for
    that many or more."""
    return f"(?:[{MARKS}]*[{cls}]){{{least}}}" + (f"[{cls}{MARKS}]*" if more else "")


# Word boundaries around keys are read as ASCII: to a Unicode `\b` Hangul is part
# of the word, so a key with a particle stuck to it passed.
# The end is `\b` or "no ASCII word character next": a key ending in `-` has no
# ASCII `\b` before Hangul or a space, and still needs `\b` before a letter.
KEY_END = r"(?:\b|(?!\w))"
_JWT = r"A-Za-z0-9_\-"
# The first part of a JWT stops at a mark where another whole first part begins: that
# one is tried by itself, and a line of nothing but beginnings is not rescanned from each.
_JWT_HEAD = (_word("eyJ") + _chars(_JWT, 10)
             + f"[{_JWT}]*(?:[{MARKS}](?!{_word('eyJ')}{_chars(_JWT, 10)})[{_JWT}]*)*")
# (name, rule after the word boundary in front, flags)
KNOWN_RULES = [
    ("aws-access-key", f"(?:{_word('AKIA')}|{_word('ASIA')})" + _chars("0-9A-Z", 16) + KEY_END, re.ASCII),
    ("github-token", "(?:%s)" % "|".join(map(_word, ("ghp_", "gho_", "ghs_", "ghu_")))
                     + _chars("A-Za-z0-9", 36, more=True) + KEY_END, re.ASCII),
    ("github-pat", _word("github_pat_") + _chars("A-Za-z0-9_", 22, more=True) + KEY_END, re.ASCII),
    ("slack-token", _word("xox") + _chars("baprs", 1) + _chars(r"\-", 1)
                    + _chars(r"A-Za-z0-9\-", 10, more=True) + KEY_END, re.ASCII),
    ("google-api-key", _word("AIza") + _chars(r"0-9A-Za-z_\-", 35) + KEY_END, re.ASCII),
    ("stripe-key", f"(?:{_word('sk_live_')}|{_word('rk_live_')})" + _chars("0-9A-Za-z", 24, more=True) + KEY_END,
                   re.ASCII),
    ("pem-private-key", _word("-----BEGIN ") + f"[A-Z {MARKS}]*" + _word("PRIVATE KEY-----"), 0),
    ("jwt", _JWT_HEAD + r"\." + _chars(_JWT, 10, more=True) + r"\."
            + _chars(_JWT, 10), re.ASCII),
    # Scheme-AGNOSTIC credential-in-URL: any `scheme://[user]:pass@host`, not just
    # http(s) — DB/broker connection strings (postgres://, mysql://, redis://:pass@,
    # mongodb://, amqp://) leak low-entropy passwords the entropy heuristic misses.
    # userinfo user part is OPTIONAL (`[^\s/:@]*`) so password-only `redis://:pass@`
    # is caught. This is a KNOWN pattern (corpus-independent) precisely because a
    # low-entropy URL password can never cross the entropy floor.
    # Not ASCII: `\s` keeps its Unicode meaning, the boundary is written `(?a:\b)`.
    # Past a mark the scheme goes on only with a non-letter: a letter there is the edge
    # of a word, so the rule starts again from it instead of rescanning. `(?=(?P<s>…))(?P=s)`
    # takes the run whole: giving back its characters one by one cannot help.
    # The password holds at least one character that is neither a mark nor a backtick:
    # those alone show nothing, and neither does emphasis around a comment (`**<!-- -->**`).
    ("credential-url", rf"[a-zA-Z](?=(?P<s>[a-zA-Z0-9+.\-]*))(?P=s)(?:[{MARKS}]+[0-9+.\-][a-zA-Z0-9+.\-]*)*[`{MARKS}]*" + _word("://")
                       + rf"[^\s/:@]*:(?![*_~]*[{MARKS}]+[*_~][*_~{MARKS}]*@)[`{MARKS}]*[^\s/:@`{MARKS}][^\s/:@]*@", 0),
]
# What stands in front of a rule: a word boundary, except for these two. `pem-private-key`
# starts with `-`: a word boundary in front of it would match only right after a word
# character. A URL scheme can start at every word of a run like `a.a.a`, and all those
# starts end at the same place, so only the first one is tried.
URL_START = r"(?<![a-zA-Z0-9+.\-])(?=(?P<b>[a-zA-Z0-9+.\-]*?(?a:\b)(?=[a-zA-Z])))(?P=b)"
STARTS = {"pem-private-key": "", "credential-url": URL_START}
KNOWN_PATTERNS = [(name, re.compile(STARTS.get(name, r"(?a:\b)") + rule, flags))
                  for name, rule, flags in KNOWN_RULES]
# What a line must hold for the rule to match at all. These two rules can start almost
# anywhere, so a long line without it is not read from each of its characters.
NEEDS = {"credential-url": re.compile(f":[{MARKS}]*/[{MARKS}]*/"), "jwt": re.compile(r"\..*\.")}
# The same rules for a key stuck to a language name (```bashKEY): right after ```,
# and nowhere else, name characters may stand where the rule wants a word boundary.
# The length cap is well above any real name and keeps a long line from being
# rescanned from each of its characters.
KNOWN_AFTER_LANGUAGE = [(name, re.compile(FENCE + rf"[A-Za-z0-9_+#./\-{MARKS}]{{0,40}}?" + rule, flags))
                        for name, rule, flags in KNOWN_RULES]
# The same ASCII boundaries, written out: an ASCII flag here would also narrow (?i),
# which lets `ſ` and the Kelvin sign stand for `s` and `k`.
KEYWORD = re.compile(r"(?<![A-Za-z0-9_])(?i:"
                     + "|".join(map(_word, ("password", "passwd", "secret", "token", "apikey", "api_key",
                                            "api-key", "accesskey", "access_key", "access-key")))
                     + r")(?![A-Za-z0-9_])")
ASSIGN = re.compile(r"[:=]\s*(.+)$")
QUOTED = re.compile(r"""(['"])([^'"]{8,})\1""")
# SECRET_TOKEN excludes '/' and '.' so file paths (src/x.ts) tokenize into their
# short segments and are never treated as one high-entropy blob (design §8).
SECRET_TOKEN = re.compile(r"[A-Za-z0-9_+=-]{16,}")
MARKED_TOKEN = re.compile(rf"[A-Za-z0-9_+={MARKS}-]{{16,}}")
MAX_PIECES = 64     # how many marked-off pieces are tried together as one corpus value
MAX_PAIRS = 32      # up to how many `__` of a word are tried as "the first few are bold"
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
# A comment may sit between the two characters of a bold mark.
SPLIT_MARK = re.compile(rf"`{{3,}}|`{{1,2}}|\*{MARK}*\*")
UNDERSCORES = re.compile(f"_(?:{MARK}*_)+")
# The comment that stood between the backslash and its character may be out already.
MD_ESCAPE = re.compile(rf"\\({MARK}*[" + re.escape(string.punctuation) + r"])")


def shannon(s: str) -> float:
    if not s:
        return 0.0
    n = len(s)
    return -sum((c / n) * math.log2(c / n) for c in Counter(s).values())


def underscore_readings(line: str) -> list[str]:
    """Each `__` is a bold mark or two characters of the value: none of a word's is
    bold; all are; and, as Markdown has it, all but those between two letters. A Google
    key has a fixed length, so there the count matters: also the first one is, the first
    two are, and so on. Kept ones have marks around each `_`, since a bold mark may end
    anywhere in a longer run.
    """
    pairs = max((sum(run.count("_") // 2 for run in UNDERSCORES.findall(w)) for w in line.split()), default=0)
    if not pairs:
        return [line]

    def read(word: str, bold: int | None) -> str:
        left = bold

        def run(m):
            nonlocal left
            n = m[0].count("_")
            take = n // 2
            if left is not None:
                take = min(left, take)
                left -= take
            elif n == 2 and re.search(r"[A-Za-z0-9]__[A-Za-z0-9]", word[max(m.start() - 1, 0):m.end() + 1]):
                take = 0
            return MARK + MARK.join("_" * (n - 2 * take)) + MARK
        return UNDERSCORES.sub(run, word)

    bolds = [0, pairs, None]
    if "AIza" in re.sub(f"[{MARKS}_]", "", line):
        bolds += range(1, min(pairs, MAX_PAIRS + 1))
    return [re.sub(r"\S+", lambda m: read(m[0], bold), line) for bold in bolds]


def line_readings(line: str) -> list[str]:
    """The line as written, then with its split marks as mark characters. The word
    after ``` is part of the text, or a language name that goes out with the mark."""
    readings = [line]
    for text in (line, re.sub(r"```[a-zA-Z0-9]*", FENCE, line)):
        marked = SPLIT_MARK.sub(lambda m: FENCE if m[0].startswith("```") else MARK, text)
        readings += underscore_readings(marked)
    return list(dict.fromkeys(readings))


def rendered_views(text: str) -> list[str]:
    """The text as it may read on screen. Text alone does not say which `<!--` opens a
    comment, so each reading is its own view: comments out; only the innermost out;
    out as read in order; none (written as text). A comment leaves a mark behind.
    """
    texts = [HTML_COMMENT.sub(MARK, text),
             INNER_COMMENT.sub(MARK, text),
             READ_IN_ORDER.sub(lambda m: m["kept"] or m["unclosed"] or MARK, text),
             text]
    # same text, one scan
    return list(dict.fromkeys(html.unescape(MD_ESCAPE.sub(r"\1", t)) for t in dict.fromkeys(texts)))


def _known(s: str, patterns=KNOWN_PATTERNS):
    for name, pat in patterns:
        if (name not in NEEDS or NEEDS[name].search(s)) and pat.search(s):
            return name
    return None


def _looks_secret(tok: str) -> bool:
    """Opaque, secret-shaped: a known vendor pattern, OR a ≥16-char run that mixes
    letters AND digits with Shannon ≥ 4.0. Pure-alpha identifiers
    (authenticateUserWithToken, StripeWebhookHandler), file paths (contain '/',
    excluded by SECRET_TOKEN), and hex/SHA (entropy < 4.0) are NOT secret-shaped —
    reconciles §7(b) with the §8 mandate that identifiers/paths stay nameable."""
    return bool(_known(tok)) or _opaque(tok)


def _opaque(tok: str) -> bool:
    if not SECRET_TOKEN.fullmatch(tok):
        return False
    return bool(re.search(r"[A-Za-z]", tok) and re.search(r"[0-9]", tok)
                and len(tok) >= MIN_ENTROPY_LEN and shannon(tok) >= ENTROPY_THRESHOLD)


@functools.lru_cache(maxsize=None)
def _joined_in_corpus(pieces: tuple, corpus: str) -> bool:
    """Whether the first few pieces, joined until they look opaque, are in the corpus.
    A line of many marks holds the same pieces again and again: each group is tried once."""
    tok, seen = "", set()
    for piece in pieces:
        tok += piece
        seen.update(piece)
        if len(seen) >= 2 ** ENTROPY_THRESHOLD and _opaque(tok):     # known keys hit before this
            return tok in corpus          # nothing longer is in the corpus either
    return False


def _high_entropy_in_corpus(s: str, corpus: str):
    for run in MARKED_TOKEN.findall(s):
        pieces = [p for p in re.split(f"[{MARKS}]+", run) if p]
        if len(set("".join(pieces))) < 2 ** ENTROPY_THRESHOLD:
            continue                          # too few different characters for the threshold
        for i in range(len(pieces)):          # a mark may be inside the value or its edge
            if _joined_in_corpus(tuple(pieces[i:i + MAX_PIECES]), corpus):
                return "high-entropy-in-corpus"
        tok = "".join(pieces)
        if len(pieces) > MAX_PIECES and _opaque(tok) and tok in corpus:
            return "high-entropy-in-corpus"
    return None


def _quoted_source_value(s: str, corpus: str):
    for q in QUOTED.finditer(s):
        v = re.sub(f"[{MARKS}]", "", q.group(2))
        if v in corpus and _looks_secret(v):
            return "quoted-source-value"
    return None


def value_shaped(rhs: str, corpus: str):
    """RHS is value-shaped iff one of the three value blockers matches. Low-entropy
    dictionary RHS (type names/identifiers) returns None regardless of length."""
    return _known(rhs) or _high_entropy_in_corpus(rhs, corpus) or _quoted_source_value(rhs, corpus)


def scan(payload: str, corpus: str, clean: set | None = None):
    """`clean` holds lines already found clean against this corpus: most lines read
    the same in every view, and are scanned once."""
    findings = []
    clean = set() if clean is None else clean
    for raw in payload.splitlines():
        if raw in clean:
            continue
        for line in line_readings(raw):
            hit = _known(line) or _high_entropy_in_corpus(line, corpus) or _quoted_source_value(line, corpus)
            m = None if hit else ASSIGN.search(line)
            if m and KEYWORD.search(line):                # keyword = subordinate refinement
                why = value_shaped(m.group(1).strip(), corpus)
                if why:
                    hit = f"keyword+{why}"
            hit = hit or _known(line, KNOWN_AFTER_LANGUAGE)
            if hit:
                findings.append(f"finding: {hit} [redacted]")
                break                                     # one finding per line
        else:
            clean.add(raw)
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
        clean: set = set()
        findings = scan(payload, corpus, clean)
        if not findings:                               # views only ever add a block
            for view in rendered_views(payload):
                findings = scan(view, corpus, clean)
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

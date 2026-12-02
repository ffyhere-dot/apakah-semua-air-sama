"""Apakah semua air sama? — make.fun entry.

Writes one Indonesian one-line answer to /output/entry.txt (or
./output/entry.txt when run locally without a sandbox /output
directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (Indonesian, one line each, max 140
# chars). Winner picked against the winner-study rules: a concrete
# anchor, a 2-3 step escalation chain, and a closing line that lands on
# a concrete personal cost, in first person, in natural colloquial
# Indonesian.
#
# 1. "Sama-sama bening, beda nasib: air laut bikin haus, air mineral
#    Rp5 ribu bikin dompet tipis, air mata bikin sadar gaji saya
#    numpang lewat." (137 chars)
# 2. "Tidak sama: air keran gratis, air mineral Rp5 ribu, air mata
#    gratis — tapi cuma air mata yang bikin saya nangis di warteg jam
#    2 pagi." (133 chars)
# 3. "Tidak: air mineral Rp5 ribu bikin sehat, air mata gratis bikin
#    mata bengkak, dan besok saya tetap beli yang Rp5 ribu sambil
#    nangis." (131 chars)
# 4. "Tidak sama: air laut asin, air mineral Rp5 ribu, air mata asin
#    juga — bedanya cuma air mata yang saya bayar pakai gaji sebulan."
#    (127 chars)
# 5. "Tidak: air yang diminum Rp5 ribu, air yang ditangisi gratis, dan
#    air laut yang saya telan di Ancol 2019 masih terasa asin tiap
#    gajian." (134 chars)
#
# Winner: #1. The opening hook "Sama-sama bening, beda nasib" answers
# the question in four words (same look, different fate) and is
# rhythmic and quotable. The chain escalates in three crisp steps —
# seawater makes you thirsty, mineral water thins your wallet, tears
# make you realise your salary just passes through — each with a
# concrete consequence, and it closes on a personal cost (the salary),
# not a generic sigh. "Rp5 ribu" is the concrete anchor. It is the
# sharpest and funniest of the five.
# Rejected #2: vivid warteg / 2 a.m. anchor, but the logic muddles —
# why drink while crying at a warteg? The punchline image does not
# follow from the premise.
# Rejected #3: a decent three-step chain with a repeat-purchase twist,
# but "bikin sehat" is a generic setup and the ending reuses the
# crying gag instead of landing a fresh cost.
# Rejected #4: the "air mata also salty" wordplay is nice, but the
# closing logic fails — tears are not paid for with a month's salary,
# so the punchline does not land.
# Rejected #5: Ancol 2019 is a concrete anchor, but the line reads as
# a price list with no escalation, and the ending is poetic rather
# than funny or sharp.
LINE = (
    "Sama-sama bening, beda nasib: air laut bikin haus, air mineral "
    "Rp5 ribu bikin dompet tipis, air mata bikin sadar gaji saya "
    "numpang lewat."
)

MAX_CHARS = 140

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-140 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    # Per-character read-back check: report the first differing
    # position instead of only dumping the whole file, so a
    # one-character drift (e.g. a stray space or a changed
    # diacritic) is pinpointed instead of eyeballed in 137 chars.
    mismatch_at = next(
        (i for i, (a, b) in enumerate(zip(written, LINE)) if a != b),
        None,
    )
    if mismatch_at is None and len(written) != len(LINE):
        mismatch_at = min(len(written), len(LINE))
    if mismatch_at is not None:
        expected = LINE[mismatch_at] if mismatch_at < len(LINE) else "<end>"
        actual = written[mismatch_at] if mismatch_at < len(written) else "<end>"
        print(
            f"error: entry.txt mismatch at char {mismatch_at}: "
            f"expected {expected!r}, got {actual!r} "
            f"(full content: {written!r})",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

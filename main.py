"""Entry for the make.fun bounty 'BTC Tomorrow: Sharpest Price Call Wins' (v2).

The program writes a one-to-two-sentence BTC call for tomorrow
(9 December 2026) to entry.txt in the output directory. The text is
fixed, so every run produces byte-identical output.

Live figures fetched at build time on 8 December 2026: BTC $47,499.35
at 10:11 UTC (Finnhub, BTC/USDT on Binance), 8 Dec range so far
$46,067-$48,267, 7 Dec high $48,767 and low $45,868. Catalysts: the
FOMC decision and dot plot land 9 Dec at 19:00 UTC (25bp hike to
4.00-4.25% priced at about 95% by CME FedWatch, so the 2027 dots are
the mover); US spot BTC ETFs are -$1.4B month to date with +$214M on
7 Dec; Fear and Greed reads 7 (Extreme Fear).

This v2 refreshes the unjudged standing entry 01a25302, whose
$47,466-era call was written for 8 Dec and cited FOMC dots before
they existed. The $47,800 stall cap sits under the 8 Dec high of
$48,267 and the $45,900 flush low retests the 7 Dec low of
$45,868. The swap gate is documented in SCORING.md.
"""

import os

ENTRY_PARTS = [
    "Tomorrow, 9 Dec, BTC stalls below $47,800 into the 19:00 UTC ",
    "FOMC, then hawkish 2027 dots, not the 95%-priced 25bp hike ",
    "to 4.00-4.25%, lift yields, restart ETF outflows and flush ",
    "BTC to $45,900 for a $46,150 close. ",
    "Dead on any hourly close above $48,767, the 7 Dec high.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 400

REQUIRED_FRAGMENTS = [
    "Tomorrow, 9 Dec, BTC",
    "19:00 UTC FOMC",
    "hawkish 2027 dots",
    "$45,900",
    "$46,150 close",
    "Dead on any hourly close above $48,767",
]


def validate(text):
    """Check the entry against the gate and the judge brief.

    The gate wants UTF-8 text of 1 to 400 characters that is not
    only whitespace. The brief wants one or two sentences naming
    tomorrow's BTC move, one key catalyst and an exact invalidation
    level, so the sentence count and the required fragments (the
    dated catalyst, the flush low, the close and the hourly-close
    invalidation) are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay in one paragraph")
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) != 2:
        raise ValueError("entry must be exactly two sentences")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("the 7 Dec high."):
        raise ValueError("entry must close with the invalidation anchor")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

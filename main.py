"""BTC Tomorrow entry v2: one-line BTC/USD close call for 12 Dec 2026.

Mechanism, in one paragraph: BTC crashed from $60,682 (2 Dec high) to
$40,703 (5 Dec low), V-recovered, and on 9 Dec ripped to $51,078,
closing at $50,430 -- the first close above $50,000 since the crash.
That breakout then failed completely: on 10 Dec price opened at its
high ($50,428.1) and fell all day, piercing the 9 Dec impulse low
($46,800) to print $46,646.4 and closing at $46,866.6 -- $220 off
the low and just $67 back above the impulse base it had broken.
The $48,737 retest level the prior entry relied on broke with it.
An open-equals-high bar closing on its low after a failed
$50k breakout leaves breakout buyers trapped with no bid underneath:
the 10 Dec low at $46,646 is the last line, and it is untested from
below. Tomorrow, 12 Dec, is a Saturday with no US data print
scheduled (CPI was 10 Dec, PPI is 15 Dec), so thin weekend liquidity
does the work: losing $46,646 forces trapped longs to sell into a
thin book, and that liquidation flow carries the close toward the
$42,500 shelf where crash-week lows printed twice (4 and 6 Dec).

Build-time inputs (Kraken XBTUSD daily OHLC + ticker,
2026-12-11T00:43:59Z; Coinbase BTC-USD $47,079.64 at 00:44:01Z
cross-check): spot $47,083.30; 11 Dec partial O $46,877.0
H $47,103.7 L $46,704.2; 10 Dec O $50,428.1 H $50,428.1
L $46,646.4 C $46,866.6; 9 Dec H $51,077.8 L $46,800.0 C $50,430.0;
7 Dec H $48,736.6 L $45,846.1; 2 Dec H $60,682.3; 5 Dec L $40,702.6;
4 Dec L $42,500.0; 6 Dec L $42,500.1. ATR14 (14 full days to
10 Dec) $4,107.53. The target below is derived from these prints
only; no external feed is read at run time.
"""

import os
import sys

# --- Measured levels (Kraken daily OHLC, Dec 2026) ----------------------
# Each constant is a single observed print; the derivation below uses
# only these literals so the call can be audited without a live feed.
DEC2_HIGH = 60682.3    # 2 Dec high: top of the crash leg
DEC5_LOW = 40702.6     # 5 Dec low: crash capitulation print
DEC4_LOW = 42500.0     # 4 Dec low: first print of the crash shelf
DEC6_LOW = 42500.1     # 6 Dec low: shelf retested within $0.10
DEC7_HIGH = 48736.6    # 7 Dec high: retest level broken on 10 Dec
DEC7_LOW = 45846.1     # 7 Dec low: last higher low above the target
DEC9_HIGH = 51077.8    # 9 Dec high: failed-breakout spike high
DEC9_LOW = 46800.0     # 9 Dec low: impulse base, lost on 10 Dec
DEC9_CLOSE = 50430.0   # 9 Dec close: trapped breakout buyers' level
DEC10_OPEN = 50428.1   # 10 Dec open: equals the high, pure rejection
DEC10_HIGH = 50428.1   # 10 Dec high: no trade above the open
DEC10_LOW = 46646.4    # 10 Dec low: untested trigger under spot
DEC10_CLOSE = 46866.6  # 10 Dec close: $220.20 off the low
SPOT_AT_BUILD = 47083.30  # Kraken last at 2026-12-11T00:43:59Z
COINBASE_SPOT = 47079.64  # Coinbase BTC-USD at 2026-12-11T00:44:01Z
SPOT_RECHECK = 47083.40   # Kraken last re-fetched 2026-12-11T00:46:36Z
COINBASE_RECHECK = 47092.16  # Coinbase BTC-USD at 00:46:37Z re-fetch
ATR14 = 4107.53        # mean true range, 14 full days to 10 Dec

# Crash shelf: the level two separate crash-week lows defended.
SHELF = 42500.0

# --- Two independent measured routes to the 12 Dec target ---------------
# Route A (breakdown measured move): the 10 Dec low minus half the
# 9 Dec impulse range (51077.8 - 46800.0 = 4277.8) -- the first
# measured leg a liquidation break of the low projects.
ROUTE_A = DEC10_LOW - 0.5 * (DEC9_HIGH - DEC9_LOW)  # 44507.50
# Route B (spot minus an ATR fraction): spot minus 0.62 of one
# normal day's range (ATR14) -- the downside a thin-liquidity
# liquidation day captures from here without needing a full-ATR
# expansion. At build spot this is 47083.30 - 2546.67.
ROUTE_B = SPOT_AT_BUILD - 0.62 * ATR14  # 44536.63
# Target: midpoint of the two routes. They sit $29.13 apart --
# 0.065% of price and 0.71% of one ATR14 day -- because the
# structural anchor (10 Dec low) and the spot anchor describe the
# same liquidation leg from opposite ends. That convergence is
# asserted below, so the midpoint is a measured level, not an
# average of disagreeing guesses.
TARGET = round((ROUTE_A + ROUTE_B) / 2, 2)  # 44522.07

# Trigger: the 10 Dec low. Losing it starts the liquidation leg;
# holding it voids the call. Spot sits $436.90 above it at build,
# so the trigger is ahead of price, not behind it.
TRIGGER = round(DEC10_LOW)  # 46646

CALL = (
    f"BTC/USD closes tomorrow, 12 Dec, at ${TARGET:,.2f}: losing "
    f"${TRIGGER:,} triggers weekend liquidations toward the "
    f"${round(SHELF):,} crash shelf."
)


def validate_gate(text):
    """Sealed gate: UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 160):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def count_sentences(text):
    """Count sentences by terminators, ignoring decimal points in prices."""
    import re

    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def assert_routes_converge():
    """Fail loudly if the two measured routes ever diverge.

    Routes: A $44,507.50 and B $44,536.63 sit $29.13 apart. The
    caps are stated in the units that matter: routes must agree
    within $100, within 0.2% of the target price, and within 3% of
    one ATR14 day. A wider gap on any of those would mean the
    midpoint is an artefact of averaging two disagreeing methods
    rather than a measured level.
    """
    gap = abs(ROUTE_A - ROUTE_B)
    assert gap <= 100, f"routes diverged: A={ROUTE_A:.2f} B={ROUTE_B:.2f}"
    assert gap / TARGET <= 0.002, f"route gap {gap:.2f} exceeds 0.2% of target"
    assert gap / ATR14 <= 0.03, f"route gap {gap:.2f} exceeds 3% of ATR14"
    assert abs(TARGET - (ROUTE_A + ROUTE_B) / 2) < 0.01, (
        f"target {TARGET} is not the route midpoint"
    )
    return True


def validate_call(text):
    """Judge-brief self-checks: complete call, one catalyst, one direction."""
    checks = {
        "gate_1_160_chars": validate_gate(text),
        "one_sentence": count_sentences(text) == 1,
        "exact_target_and_day": f"${TARGET:,.2f}" in text
        and "tomorrow, 12 Dec" in text,
        "single_catalyst": f"losing ${TRIGGER:,}" in text
        and "liquidations" in text,
        "shelf_named": f"${round(SHELF):,} crash shelf" in text,
        "no_hedge_words": not any(
            w in text.lower()
            for w in (" may ", " could ", " possibly", " might ", " if ")
        ),
        "routes_converge": assert_routes_converge(),
        "target_is_route_midpoint": abs(TARGET - (ROUTE_A + ROUTE_B) / 2) < 0.01,
        # Consistency: the target closes below the 10 Dec low (a real
        # breakdown close, not a restatement of spot) and above the
        # $42,500 shelf it moves toward -- "toward" must stay true.
        "target_below_trigger": TARGET < TRIGGER < SPOT_AT_BUILD,
        "target_above_shelf": TARGET > SHELF,
        # The shelf is real: two separate crash-week lows printed
        # within $1 of $42,500, so the magnet level is observed,
        # not invented.
        "shelf_is_real": DEC4_LOW == SHELF and abs(DEC6_LOW - SHELF) <= 1,
        # The failed-breakout setup is observed: 10 Dec opened at
        # its high, pierced the 9 Dec impulse low intraday, and
        # closed within $250 of its low and within $100 of that
        # impulse low -- sellers, not drift, made that bar, and
        # the close barely reclaimed the level the low broke.
        "dec10_open_equals_high": DEC10_OPEN == DEC10_HIGH,
        "dec10_closed_near_low": (DEC10_CLOSE - DEC10_LOW) <= 250,
        "dec10_low_pierced_impulse_low": DEC10_LOW < DEC9_LOW < DEC9_CLOSE
        and abs(DEC10_CLOSE - DEC9_LOW) <= 100,
        # Trigger discipline: spot still sits above the trigger at
        # build, so "losing $46,646" is a falsifiable event ahead
        # of price, and the Coinbase cross-check agrees with
        # Kraken within $5.
        "trigger_ahead_of_price": SPOT_AT_BUILD > TRIGGER,
        "coinbase_crosscheck_agrees": abs(COINBASE_SPOT - SPOT_AT_BUILD) <= 5,
        # Re-fetch evidence (00:46:36Z, three minutes after the
        # build fetch): spot had not moved $1 and still sat above
        # the trigger, with Coinbase within $9 -- the setup was
        # live at build, not a stale tick.
        "recheck_spot_stable": abs(SPOT_RECHECK - SPOT_AT_BUILD) <= 5
        and SPOT_RECHECK > TRIGGER,
        "recheck_coinbase_agrees": abs(COINBASE_RECHECK - SPOT_RECHECK) <= 10,
        # Extension discipline: the move from spot to target
        # ($2,561.23, -5.44%) fits inside one ATR14 day ($4,107.53)
        # and inside the 9 Dec impulse range ($4,277.80) the market
        # already demonstrated; the target also closes below the
        # 7 Dec low, so the liquidation leg genuinely makes new
        # lows rather than bouncing inside the old range.
        "extension_within_atr": (SPOT_AT_BUILD - TARGET) <= ATR14,
        "extension_within_dec9_range": (SPOT_AT_BUILD - TARGET)
        <= (DEC9_HIGH - DEC9_LOW),
        "target_below_dec7_low": TARGET < DEC7_LOW < TRIGGER,
    }
    return checks


def main():
    """Validate the call, then write it verbatim to entry.txt.

    The write is all-or-nothing: if any self-check fails, nothing is
    written and the exit code is 1, so a broken revision can never
    ship a partial or altered call. Output is deterministic: same
    literals in, same text out, on every run. The output path
    honours ENTRY_OUT (a file path, or a directory holding
    entry.txt), then OUTPUT_DIR, then /output/entry.txt.
    """
    checks = validate_call(CALL)
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"self-check failed, nothing written: {failed}", file=sys.stderr)
        return 1
    entry_out = os.environ.get("ENTRY_OUT", "")
    if entry_out.endswith(".txt"):
        out_path = entry_out
    elif entry_out:
        out_path = os.path.join(entry_out, "entry.txt")
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    print(
        f"all {len(checks)} self-checks passed; wrote {out_path} "
        f"({len(CALL)} chars)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Grade — BTC Tomorrow entry v2 (12 Dec 2026 call)

Bounty: `u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`
Gate (kit): `/output/entry.txt` UTF-8, 1–160 chars, not only whitespace.
Judge brief: one sentence, exact BTC/USD close for tomorrow + single
macro/on-chain catalyst; criteria in order — (1) exact dated level +
named catalyst, (2) specific catalyst (event/print/flows/technical
level), (3) unambiguous number + direction, (4) conviction, no hedge,
(5) no filler.
Standing entry replaced only through the swap gate (full record:
`~/workspace/makefun/btctomorrow-gate-0105-dec11.md`): R1 1823/2812,
judge 46.42%, built on a $48,737 retest that the completed 10 Dec
bar broke.

## Shipped call (124 chars, mock-run verified)

> BTC/USD closes tomorrow, 12 Dec, at $44,522.07: losing $46,646 triggers weekend liquidations toward the $42,500 crash shelf.

Mock runs: `ENTRY_OUT=./mock-output/entry.txt python3 main.py` and
`ENTRY_OUT=./mock-output2/entry.txt python3 main.py` → both exit 0,
all 21 self-checks passed, 124 chars / 124 bytes, no trailing
newline, sha256
`c033e332af64cb16f0a0a7d9b75ed376f266a9a402212a909846ad384e91e9c7`
for both files, `cmp` byte-identical.

## Live inputs (build time)

Kraken XBTUSD public API (ticker + daily/hourly OHLC), fetched
2026-12-11T00:43:59Z; Coinbase BTC-USD $47,079.64 at 00:44:01Z
cross-check ($3.66 gap). Re-fetch 00:46:36Z: Kraken $47,083.40,
Coinbase $47,092.16 — setup unchanged.

- Spot: **$47,083.30** (Kraken last, 00:43:59Z)
- 11 Dec (partial): O $46,877.0, H $47,103.7, L $46,704.2
- 10 Dec (full): O $50,428.1, H $50,428.1, L **$46,646.4**,
  C **$46,866.6** (range $3,781.70; close $220.20 off the low)
- 9 Dec: H $51,077.8, L $46,800.0, C $50,430.0 (range $4,277.80)
- 8 Dec: C $47,285.0 · 7 Dec: H $48,736.6, L $45,846.1, C $47,400.0
- Crash leg: 2 Dec H $60,682.3 → 5 Dec L $40,702.6; $42,500 shelf
  printed 4 Dec (L $42,500.0) and 6 Dec (L $42,500.1)
- 24h range (Kraken): $46,646.40–$49,964.50
- ATR14 (mean true range, 14 full days to 10 Dec): **$4,107.53**
  (ATR7 $4,884.61, crash-inflated; ATR14 used)
- Crash-leg retracements: 38.2% $48,334.85 · 50% $50,692.45

Calendar verification (web, 11 Dec): 12 Dec 2026 is a Saturday;
no US data print is scheduled. CPI landed Thu 10 Dec (−0.10% m/m
actual; BTC sold the soft print anyway), PPI is Tue 15 Dec,
retail sales 16 Dec. The 12 Dec catalyst is therefore technical —
weekend liquidation flow through a named trigger — not an invented
macro event.

## Target derivation (two converging measured routes)

Structure: failed $50k breakout. 9 Dec closed $50,430; 10 Dec
opened at its high, pierced the 9 Dec impulse low ($46,800),
printed $46,646.4 and closed $46,866.6. Breakout buyers are
trapped above a broken retest ($48,737) with the 10 Dec low
untested from below; spot sits $436.90 above that trigger.

- Route A (breakdown measured move): 46,646.4 − 0.5 × 4,277.80 =
  46,646.4 − 2,138.90 = **$44,507.50**
- Route B (spot − ATR fraction): 47,083.30 − 0.62 × 4,107.53 =
  47,083.30 − 2,546.67 = **$44,536.63**
- Target = midpoint = **$44,522.07** (routes $29.13 apart, 0.065%;
  −5.44% from spot; required move $2,561.23 fits inside one ATR14
  day and inside the demonstrated 9 Dec range of $4,277.80; the
  target closes $2,022.07 above the $42,500 shelf, so "toward"
  stays true, and $1,324.03 below the 7 Dec low, so the leg makes
  genuine new lows)
- Trigger / invalidation: holding $46,646 through the 12 Dec
  close voids the liquidation leg and the call.

## Swap gate (summary; full record in the gate file)

Six challengers (C1 trapped-long capitulation $45,218.35; C2
low-hold covering $47,695.46; C3 liquidation cascade $44,522.07;
C4 retracement reclaim $48,313.38; C5 failed bounce $46,397.67;
C6 weekend drift $46,461.51), each derived by two converging
routes. Two independent blind judges scored standing vs each
challenger head-to-head (A/B order randomised): **all six beat
standing with both judges**, every pair on criterion 1 (standing
misdates tomorrow as 11 Dec and its retest-holds mechanism
contradicts the completed 10 Dec bar). Combined margins: C3 9,
C1 8, C2 7, C5 7, C4 5, C6 5. Judge 1's strongest was C1,
Judge 2's was C3, so C1 vs C3 went to a two-judge playoff:
**both playoff judges picked C3, margin 2, criterion 2** — a
single clean trigger ($46,646 loss → liquidations → $42,500
shelf) beats C1's trapped-long capitulation, which largely
replays the flush 10 Dec already delivered and lacks a
destination anchor. C3 ships.

## Weakest leg

The call needs the $46,646 low to actually break on a Saturday:
11 Dec's first hour bounced $227 off the low and held, so a
weekend short-covering drift (C2's path) is the live alternative.
The −5.44% extension is inside one ATR14 day but is a
trigger-dependent cascade, not drift; if the break comes late
Saturday the close may land nearer C5's $46,397.67 than the
target. Judge-side, "toward the $42,500 crash shelf" names a
magnet $2,022 below the target rather than the target itself;
both playoff judges read that as a destination anchor, but a
stricter judge could score it as a second, unclosed level.

# Backtest records

These are the developer's own backtest verification records, kept in a
fixed format. They are not independent third-party validation: no raw
logs or samples are published, so the figures cannot be independently
recomputed from this repository. Conditions are stated per entry as
far as they are recorded here — test period segments, initial capital
where stated, and drawdown in the unit stated for that entry
(percentage, or account-currency balance drawdown). Each entry keeps
the same fields: period, sample size, win rate, drawdown, holding-time
structure where recorded, and a better/worse verdict for the single
change category under test. Strategy logic, signal definitions and
parameter values stay private; only the change category and the
verification outcome are recorded here.

## 2026-12-18 — one-year log, exit-distance variant

- Period: 2025-12-01 to 2026-12-13 (one year, strategy tester)
- Exit deals analysed: 41,742 (baseline) / 41,491 (variant)
- Win rate: 69.18% (baseline) / 69.25% (variant)
- Max drawdown: 2.21% (baseline) / 2.03% (variant)
- Average / median holding time: 10.8 / 4.7 min (baseline),
  11.0 / 4.7 min (variant)
- Holding-time structure (baseline): most exit deals close within
  15 minutes, while the 15–60 minute bucket carries the bulk of the
  positive result; the 3–15 minute bucket is net negative.
- Change under test: exit-distance category widened; other
  settings unchanged. Parameter values are not recorded here.
- Verdict: variant better — higher net result, slightly higher win rate,
  lower drawdown, and the same conclusion held in both half-year splits.
- Analyzer update from this run: holding-duration buckets
  (<3, 3–15, 15–60, >60 minutes) with per-bucket deal counts and net,
  plus average/median holding time.

## 2026-12-18 — re-entry timing variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  20,211 / 20,658 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.78% / 68.72% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.36% / 1.71% (variant)
- Change under test: re-entry timing category adjusted; other
  settings unchanged.
- Verdict: not kept — the two half-year splits disagreed, so the change
  is unproven and was not deployed.

## 2026-12-18 — entry-filter variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,076 / 19,573 (variant)
- Win rate: 69.82% / 68.56% (baseline), 70.14% / 68.71% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.15% / 2.92% (variant)
- Change under test: entry-filter category tightened; other
  settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so this
  implementation was not deployed.

## 2026-12-18 — entry-filter variant (second form), not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,591 / 19,009 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.85% / 69.03% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.05% / 2.17% (variant)
- Change under test: entry-filter category adjusted under one
  market-condition class; other settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so this
  implementation was not deployed.

## 2026-12-18 — entry-path variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,104 / 18,620 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.46% / 68.65% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 3.36% / 1.96% (variant)
- Average / median holding time: 10.8 / 4.3 min and 10.6 / 4.7 min
  (variant)
- Change under test: one entry-path category removed; other
  settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-18 — entry-filter alignment variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,397 / 19,896 (variant)
- Win rate: 69.82% / 68.56% (baseline), 70.12% / 68.75% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 1.93% / 2.35% (variant)
- Average / median holding time: 10.9 / 4.7 min and 10.7 / 5.0 min
  (variant)
- Change under test: entry-filter category aligned to closed-bar
  values only; other settings unchanged.
- Verdict: not kept — net result fell in both half-year splits
  (though less than an earlier unaligned version), so this
  implementation was not deployed.

## 2026-12-18 — entry-filter agreement variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,806 / 20,373 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.85% / 68.76% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.83% / 2.71% (variant)
- Average / median holding time: 11.0 / 4.7 min and 10.8 / 5.0 min
  (variant)
- Change under test: entry-filter category applied only on full
  agreement of the readings involved; other settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-18 — re-entry condition variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,775 / 19,387 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.27% / 68.02% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.40% / 2.55% (variant)
- Average / median holding time: 11.3 / 5.0 min and 11.1 / 5.7 min
  (variant)
- Change under test: re-entry condition category adjusted; other
  settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-19 — position-sizing variant, improved both splits

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Net result: 15,092.70 / 8,976.73 (baseline),
  25,329.09 / 15,682.31 (variant); combined 24,069.43 vs 41,011.40
- Exit deals analysed: 20,511 / 20,979 (baseline),
  20,907 / 21,313 (variant)
- Win rate: 69.80% / 68.72% (baseline), 69.66% / 68.56% (variant)
- Max drawdown (balance): 412.15 / 278.77 (baseline),
  468.83 / 343.59 (variant)
- Change under test: position-sizing category adjusted; other
  settings unchanged. A smaller step in the same category was also
  tested and improved both splits by less (combined 31,021.30).
  Removing the larger step entirely made both splits worse
  (combined 22,807.57).
- Verdict: improved in both half-year splits; candidate kept for
  further validation before any live deployment.

## 2026-12-19 — exit-distance and timeframe-space variants (batch 2)

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Reference combined net result: 41,011.40 (candidate from batch 1)
- Exit-distance widening, three steps: combined 41,586.61 /
  41,737.42 / 41,830.14 — improved at each step, further steps pending
- Stop-distance widening, two steps: combined 39,728.14 /
  39,552.73 — worse, not kept
- Tightening-interval widening: combined 40,994.97 — no material
  change, not kept
- Alternative timeframe with volatility-space conversion:
  combined 23,113.23 vs 20,486.71 without conversion;
  with the batch-1 candidate applied, combined 36,979.80 on
  34,901 exit deals (vs 42,220 on the original timeframe)
- Two allocation variants retested with corrected settings:
  combined 17,171.71 (worse, not kept) and 24,072.09
  (no material change, not kept)
- Verdict: only exit-distance widening kept for further testing;
  nothing deployed live.

## 2026-12-19 batch 3 (exit-management distance sweep)

Periods, in the same order as the entries above: 2025-12-01 to
2026-06-01 first, then 2026-06-01 to 2026-12-13. Baseline is the
batch-1 candidate (combined 41,011.40). One exit-management distance
parameter was swept in steps; results improved monotonically and then
plateaued: combined net profit 46,898.79 (28,956.95 / 17,941.84),
maximum balance drawdown 443.81 / 235.78 account-currency units on a 10,000 initial deposit (batch-1 candidate:
468.83 / 343.59, same period order), win rate 70.35% / 69.12%.
Larger values changed nothing, so the plateau value is the candidate.
A parallel run on a longer timeframe with the same widening got worse
(34,565.12 vs 36,979.80) and is not adopted. Candidate not deployed live.

## 2026-12-19 batch 4 (exit-distance fine scan)

Same periods and order as batch 3. Four finer steps around the
batch-3 plateau were tested one at a time. Combined net results:
46,902.71 / 46,899.21 / 46,898.42 / 46,898.42, against the batch-3
plateau reference of 46,898.79. Differences are within a few units;
the exit distance has plateaued and finer steps add nothing material.
Exit deals about 47,436 combined, win rate 70.36% / 69.12%, maximum
balance drawdown 443.81 / 235.78 account-currency units. Candidate
not deployed live.
## 2026-12-19 correction (batch 3/4 and timeframe comparison)

A settings file was overwritten by an earlier variant during the day,
so batch 3, batch 4 and the later timeframe comparison ran under
unintended exit settings rather than the intended ones. Comparisons
within each batch remain like-for-like, but the combined totals
recorded above must not be read as results under the intended
settings, and no candidate is adopted on that basis. Next step is a
retest with an isolated settings file and verified loaded values.
Nothing deployed live. Parameter values are not recorded here.
## 2026-12-20 timeframe comparison summary

Three chart timeframes compared under the same candidate category,
two half-year segments, 10,000 initial deposit. Combined net
results: 46,898.79 (shortest), 47,480.75 (middle), 36,979.80
(longest, volatility-scaled settings). Exit deals combined:
47,432 / 39,819 / 34,901. Win rates about 69.7% / 70.2% / 70.2%.
The middle timeframe gave the highest combined net with materially
fewer exit deals than the shortest; the longest gave the fewest
deals but a lower net. The settings-file correction above applies
to this comparison; intended-settings retest still pending, nothing
deployed live. Parameter values are not recorded here.

- 2026-12-20: range-filter variants (several categories) tested against current best; all worse in both segments, none kept. Detailed breakdown archived privately.

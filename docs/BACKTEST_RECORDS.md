# Backtest verification records

A fixed-format public record of analyzer verification runs. Each entry keeps
the same fields: period, sample size, win rate, drawdown, holding-time
structure, and a better/worse verdict for the single change under test.
Strategy logic, signal definitions and parameter values stay private; only
the verification outcome is recorded here.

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
- Change under test: take-profit distance widened; stop-loss and trailing
  settings unchanged. Parameter values are not recorded here.
- Verdict: variant better — higher net result, slightly higher win rate,
  lower drawdown, and the same conclusion held in both half-year splits.
- Analyzer update from this run: holding-duration buckets
  (<3, 3–15, 15–60, >60 minutes) with per-bucket deal counts and net,
  plus average/median holding time.

## 2026-12-18 — reopen-cooldown variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  20,211 / 20,658 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.78% / 68.72% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.36% / 1.71% (variant)
- Change under test: same-direction reopen blocked for one chart bar
  after a position fully closes; stop-loss, take-profit and trailing
  settings unchanged.
- Verdict: not kept — the two half-year splits disagreed, so the change
  is unproven and was not deployed.

## 2026-12-18 — direction-gate variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,076 / 19,573 (variant)
- Win rate: 69.82% / 68.56% (baseline), 70.14% / 68.71% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.15% / 2.92% (variant)
- Change under test: counter-direction entry rule tightened on the
  higher timeframe; stop-loss, take-profit and
  trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so this
  implementation was not deployed.

## 2026-12-18 — counter-entry intercept variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,591 / 19,009 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.85% / 69.03% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.05% / 2.17% (variant)
- Change under test: counter-direction entries blocked during strong
  higher-timeframe trend conditions; stop-loss, take-profit and
  trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so this
  implementation was not deployed.

## 2026-12-18 — early-entry bypass removal variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,104 / 18,620 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.46% / 68.65% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 3.36% / 1.96% (variant)
- Average / median holding time: 10.8 / 4.3 min and 10.6 / 4.7 min
  (variant)
- Change under test: an early-entry path that could bypass the
  higher-timeframe MACD direction gate was removed; stop-loss,
  take-profit and trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-18 — direction-gate alignment variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,397 / 19,896 (variant)
- Win rate: 69.82% / 68.56% (baseline), 70.12% / 68.75% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 1.93% / 2.35% (variant)
- Average / median holding time: 10.9 / 4.7 min and 10.7 / 5.0 min
  (variant)
- Change under test: counter-direction entry rule on the higher
  timeframe MACD gate was aligned to closed-bar values only;
  stop-loss, take-profit and trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits
  (though less than an earlier unaligned version), so this
  implementation was not deployed.

## 2026-12-18 — full-agreement counter-direction block variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  19,806 / 20,373 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.85% / 68.76% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.83% / 2.71% (variant)
- Average / median holding time: 11.0 / 4.7 min and 10.8 / 5.0 min
  (variant)
- Change under test: counter-direction entries blocked only when
  every higher-timeframe MACD direction reading agreed against the
  entry; stop-loss, take-profit and trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-18 — signal-consumption variant, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,646 / 21,095 (baseline),
  18,775 / 19,387 (variant)
- Win rate: 69.82% / 68.56% (baseline), 69.27% / 68.02% (variant)
- Max drawdown: 2.21% / 1.80% (baseline), 2.40% / 2.55% (variant)
- Average / median holding time: 11.3 / 5.0 min and 11.1 / 5.7 min
  (variant)
- Change under test: a signal that had opened trades was retired
  once the account returned to flat, so re-entry required a fresh
  signal; stop-loss, take-profit and trailing settings unchanged.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-19 — position-size allocation timing variant, improved both splits

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Net result: 15,092.70 / 8,976.73 (baseline),
  25,329.09 / 15,682.31 (variant); combined 24,069.43 vs 41,011.40
- Exit deals analysed: 20,511 / 20,979 (baseline),
  20,907 / 21,313 (variant)
- Win rate: 69.80% / 68.72% (baseline), 69.66% / 68.56% (variant)
- Max drawdown (balance): 412.15 / 278.77 (baseline),
  468.83 / 343.59 (variant)
- Change under test: position-size allocation timing adjusted;
  signal logic and exit settings unchanged. A smaller allocation
  step was also tested and improved both splits by less
  (combined 31,021.30). Removing the larger allocation entirely
  made both splits worse (combined 22,807.57).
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

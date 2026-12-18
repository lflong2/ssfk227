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

## 2026-12-18 — counter-direction release tightening, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,511 / 20,979 (baseline),
  20,029 / 20,594 (variant)
- Win rate: 69.80% / 68.72% (baseline), 70.02% / 68.95% (variant)
- Max drawdown: 2.03% / 1.72% (baseline)
- Average holding time: 10.9 / 11.1 min (baseline)
- Change under test: counter-direction entry release tightened;
  stop-loss, take-profit and trailing settings unchanged.
  Parameter values are not recorded here.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-18 — stricter counter-direction release, not kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: 20,511 / 20,979 (baseline),
  19,803 / 20,097 (variant)
- Win rate: 69.80% / 68.72% (baseline), 69.69% / 68.62% (variant)
- Max drawdown: 2.03% / 1.72% (baseline)
- Average holding time: 10.9 / 11.1 min (baseline)
- Change under test: a second, stricter counter-direction entry
  release; stop-loss, take-profit and trailing settings unchanged.
  Parameter values are not recorded here.
- Verdict: not kept — net result fell in both half-year splits, so
  this change was not deployed.

## 2026-12-19 — exit-distance fine comparison, current setting kept

- Periods: 2025-12-01 to 2026-06-01 and 2026-06-01 to 2026-12-13
- Exit deals analysed: about 20.5k / 21.0k per setting
- Win rate: about 69.8% / 68.7% across settings
- Max drawdown: about 2.0% / 1.7% across settings
- Change under test: neighbouring take-profit distance settings compared
  under identical conditions; parameter values are not recorded here.
- Verdict: no neighbouring setting was better in both half-year splits,
  so the current setting stays. A display-only scoring correction
  (end-of-move decay and form counting, log aligned with panel) was
  verified to leave backtest results unchanged.

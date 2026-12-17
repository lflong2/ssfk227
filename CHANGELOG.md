# Changelog

## 2026-12-17
- Added maximum drawdown of cumulative closed-deal profit
  (`max_drawdown_closed_deals`, with peak/trough deal times), computed from
  exit deals in log order starting from 0. This is not account-equity
  drawdown; see docs/USAGE.md for the exact definition and limits.
- Added `--json` output.
- Added `examples/sample.log` (synthetic, invented numbers) and
  `docs/USAGE.md`; README example output now comes from that synthetic log.
- Expanded tests: drawdown peak-to-trough, opening losses from zero,
  no-drawdown and empty cases, the synthetic example, and Chinese field
  labels in a UTF-16 log.
- Documented maintenance log. The analyzer verifies MT5 strategy-tester
  results from raw deal lines when no HTML report is written: net profit,
  win/loss counts and rate, average and extreme win/loss, profit factor,
  exit-reason breakdown, and monthly net profit.

## 2026-12-14
- Initial public release: dependency-free Python parser for UTF-8/UTF-16
  MT5 tester logs, with tests, README, CONTRIBUTING and SECURITY notes.

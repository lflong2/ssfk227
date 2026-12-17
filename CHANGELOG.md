# Changelog

## 2026-12-18
- Added JSON and CSV export (`--format json|csv`) so summaries can be
  opened in spreadsheets or consumed by other tools.
- Added holding-duration buckets (<3, 3-15, 15-60, >60 minutes) with
  per-bucket deal counts and net, plus average/median holding time.
  Verified on a one-year tester log (41,742 exit deals); see
  docs/BACKTEST_RECORDS.md for the fixed-format verification record.

## 2026-12-17
- Documented maintenance log. The analyzer is used daily to verify MT5
  strategy-tester results from raw deal lines when no HTML report is written:
  net profit, win/loss counts and rate, average and extreme win/loss,
  profit factor, exit-reason breakdown, and monthly net profit.

## 2026-12-14
- Initial public release: dependency-free Python parser for UTF-8/UTF-16
  MT5 tester logs, with tests, README, CONTRIBUTING and SECURITY notes.

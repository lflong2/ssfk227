# Changelog

## 2026-12-22
- 维护记录：修正出场环节一处滞后。两段历史回测合计47980笔，胜率62.32%，盈亏比2.303，最大回撤253.20美元。细节不公开，持续开发中。

## 2026-12-18
- Streaming parser: the log is read line by line after sniffing its
  encoding from a small prefix, so a several-hundred-megabyte tester
  log is no longer loaded whole. Added a per-position view
  (`positions_closed`, `partial_close_positions`, `position_*` win/loss
  figures) that merges partial closes of one position; deal-level
  figures are unchanged. Covered by synthetic tests, including a
  UTF-16 log.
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

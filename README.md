# MT5 Backtest Log Analyzer

A small, dependency-free Python tool that parses MetaTrader 5 strategy-tester
logs and summarises Expert Advisor trade results: positions opened, exit
deals, net profit, win/loss counts and rate, average and extreme win/loss,
profit factor, maximum drawdown of cumulative closed-deal profit, an
exit-reason breakdown (EA close / stop-loss / take-profit), and monthly
net profit. See [docs/USAGE.md](docs/USAGE.md) for exact definitions,
including why the drawdown figure is not account-equity drawdown.

MT5's automatic-testing mode does not always write an HTML report, and the
raw tester log can be hundreds of megabytes. This tool extracts the deal
lines and recomputes the headline statistics directly from them, so results
can be verified even when no report file exists.

## Install

Python 3.9+, standard library only. Clone and run:

```bash
git clone https://github.com/lflong2/ssfk227.git
cd ssfk227
python3 mt5_log_analyzer.py path/to/tester.log
python3 mt5_log_analyzer.py --json path/to/tester.log
python3 mt5_log_analyzer.py examples/sample.log  # synthetic example
```

## Log format

The parser recognises EA deal lines containing `deal=`, `position=` (or
`仓位=`), `entry=`, `reason=`, `price=` (or `价=`), `volume=` (or `量=`) and
`profit=` (or `盈亏=`), in UTF-8 or UTF-16 logs. `entry=0` is an opening
deal, `entry=1` is a closing deal; partial closes count as separate exit
deals, matching how MT5 reports deals.

## Example output

From `examples/sample.log` — invented numbers, not a real account or
backtest result:

```
positions_opened: 4
exit_deals: 4
net_profit: 5.0
wins: 2
losses: 2
win_rate: 0.5
avg_win: 10.0
avg_loss: -7.5
max_win: 12.0
max_loss: -9.0
profit_factor: 1.3333
exit_reasons: {'5(TP)': 1, '4(SL)': 2, '3': 1}
max_drawdown_closed_deals: 15.0
drawdown_peak_time: 2026.01.05 10:00:00
drawdown_trough_time: 2026.01.07 12:00:00
monthly_net: {'2026.01': -3.0, '2026.02': 8.0}
```

## Tests

```bash
python3 -m pytest tests -q
```

## Roadmap

- Per-position aggregation (merge partial closes into one position result)
- Holding-duration buckets
- CSV export (JSON output is available via `--json`)
- Accept the newer tester-log deal-line variants if they appear in the wild;
  reports with a minimal synthetic excerpt are welcome

## License

MIT. See [LICENSE](LICENSE).

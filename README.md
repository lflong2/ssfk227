# MT5 Backtest Log Analyzer

A small, dependency-free Python tool that parses MetaTrader 5 strategy-tester
logs and summarises Expert Advisor trade results: positions opened, exit
deals, net profit, win/loss counts and rate, average and extreme win/loss,
profit factor, an exit-reason breakdown (EA close / stop-loss / take-profit),
and monthly net profit.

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
python3 mt5_log_analyzer.py path/to/tester.log --format json
python3 mt5_log_analyzer.py path/to/tester.log --format csv
```

## Log format

The parser recognises EA deal lines containing `deal=`, `position=` (or
`仓位=`), `entry=`, `reason=`, `price=` (or `价=`), `volume=` (or `量=`) and
`profit=` (or `盈亏=`), in UTF-8 or UTF-16 logs. `entry=0` is an opening
deal, `entry=1` is a closing deal; partial closes count as separate exit
deals, matching how MT5 reports deals.

## Example output

```
positions_opened: 4249
exit_deals: 4855
net_profit: 75.42
wins: 1899
losses: 2956
win_rate: 0.3911
avg_win: 17.94
avg_loss: -11.5
max_win: 225.29
max_loss: -57.29
profit_factor: 1.0022
exit_reasons: {'4(SL)': 2560, '3': 2282, '5(TP)': 13}
monthly_net: {'2025.12': -278.32, ...}
```

## Tests

```bash
python3 -m pytest tests -q
```

## Roadmap

- Per-position aggregation (merge partial closes)

## License

MIT. See [LICENSE](LICENSE).

## Documentation

- [Private research archive](docs/PRIVATE_ARCHIVE.md)
- [Long-term AI-assisted development history](docs/AI_DEVELOPMENT_HISTORY.md)
- [Backtest verification records](docs/BACKTEST_RECORDS.md)

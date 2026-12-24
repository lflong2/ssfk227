# MT5 Backtest Log Analyzer

A small, dependency-free Python tool that parses MetaTrader 5 strategy-tester
logs and summarises Expert Advisor trade results: positions opened, exit
deals, net profit, win/loss counts and rate, average and extreme win/loss,
profit factor, an exit-reason breakdown (EA close / stop-loss / take-profit),
monthly net profit, holding-duration buckets, and a per-position view that
merges partial closes of the same position into one result.

MT5's automatic-testing mode does not always write an HTML report, and the
raw tester log can be hundreds of megabytes. This tool streams the log
line by line (the raw file is never loaded whole; only matched deal
records are kept, so memory grows with the number of deals, not with
the raw log size), extracts the deal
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
`profit=` (or `盈亏=`), in UTF-8, UTF-16 or GB18030 logs. `entry=0` is an opening
deal, `entry=1` is a closing deal; partial closes count as separate exit
deals, matching how MT5 reports deals, and are additionally merged in the
`position_*` fields. `positions_opened` counts distinct position IDs
with entry deals; `entry_deals` counts the entry deals themselves, so
several entry deals under one position ID count once as a position.
A position counts in `positions_closed` only when its total exit
volume reaches its total entry volume; positions with volume still
open are counted in `positions_open_remaining`, positions closed in
more than one exit deal or with only part of their volume exited are
counted in `partial_close_positions`, and the `position_*` win/loss
figures cover fully closed positions only. Profit is taken as logged on each deal line;
commission or swap fields are not part of this log format and are not
invented.

## Example output

```
positions_opened: 4249
entry_deals: 4249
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

- Optional commission/swap fields, when a log format carries them

## License

MIT. See [LICENSE](LICENSE).

## Documentation

- [Private research archive](docs/PRIVATE_ARCHIVE.md)
- [Long-term AI-assisted development history](docs/AI_DEVELOPMENT_HISTORY.md)
- [Backtest records](docs/BACKTEST_RECORDS.md) — the developer's own
  verification records, not independent third-party validation

## What `net_profit` means

`net_profit` is the sum of the `profit` field on exit deals in the log.
It does not separately add commission, swap or other fees: if the EA's
deal lines do not fold those into `profit`, they are not in this number.
Compare it with the tester's final balance minus initial deposit to see
the fee/swap gap for a run.

## Paid package and guide

The core analyzer above is free and open source (MIT). If you want the
packaged release with an English manual, worked reading example, sample log
with expected output, metric definitions and a comparison-table template, plus
the 7-chapter MT5 EA Backtesting Guide:

- Backtest Evidence Kit (guide + analyzer package), USD 159 launch price: https://lflong2.pocketsflow.com/6b2d5c044501b61a59bdb485
- Analyzer package only, USD 129: https://lflong2.pocketsflow.com/6b2d773d4501b61a59c5c58b
- Backtesting guide only, USD 59: https://lflong2.pocketsflow.com/6b2d7a254501b61a59c66a10

No EA, no signals and no profit promise are included. Backtest results do
not equal live profit.

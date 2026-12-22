# Usage

`mt5_log_analyzer.py` is a dependency-free Python 3.9+ tool that recomputes
headline statistics from the deal lines in a MetaTrader 5 strategy-tester
log. It runs locally and makes no network requests.

## Run it

```bash
python3 mt5_log_analyzer.py path/to/tester.log
python3 mt5_log_analyzer.py --format json path/to/tester.log   # JSON output
python3 mt5_log_analyzer.py examples/sample.log         # synthetic example
```

`examples/sample.log` contains invented numbers only. It is not a real
account, backtest, or trading result; it exists so the output format can be
checked without sharing a private log.

## What is counted

- A line is a deal when it carries a timestamp plus `deal=`, `position=`
  (or `仓位=`), `entry=`, `reason=`, `price=` (or `价=`), `volume=` (or
  `量=`) and `profit=` (or `盈亏=`). UTF-8, UTF-16 and GB18030 logs are
  accepted.
- `entry=0` counts as a position opened; `entry=1` counts as an exit deal.
  Partial closes are separate exit deals, matching how MT5 reports deals,
  so exit deals can outnumber positions opened.
- Wins are exit deals with profit > 0, losses profit < 0. Break-even exits
  count in the win-rate denominator but in neither wins nor losses.
- `profit_factor` is gross wins / gross losses; it is `None` when there are
  no losing exit deals.
- `exit_reasons` groups exit deals by the log's reason code
  (for example `4(SL)`, `5(TP)`, `3` for an EA-initiated close).
- `monthly_net` sums exit-deal profit by calendar month of the deal time.

## Maximum drawdown: exact definition

`max_drawdown_closed_deals` is the largest peak-to-trough fall of the
cumulative sum of exit-deal profits, taken in log order and starting from
0 (so an opening run of losses is a drawdown from 0).
`drawdown_peak_time` / `drawdown_trough_time` give the deal times at that
peak and trough; the peak time is `None` when the worst fall starts from
the initial 0.

This is **not** account-equity drawdown. It ignores floating (unrealised)
profit, the starting balance, deposits and withdrawals, and any
swap/commission not already included in the deal profit field. No
percentage is reported, because the log lines alone do not establish the
equity base a percentage would need. Use it to compare runs parsed the
same way, not as a substitute for MT5's own equity drawdown figure.

## Privacy

Tester logs can contain account numbers and other personal data. Redact a
log before attaching it to an issue, and never commit a raw log here. A
minimal synthetic excerpt like `examples/sample.log` is enough to report a
parsing problem.

## Tests

```bash
python3 -m pytest tests -q
```

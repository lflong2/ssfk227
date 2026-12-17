#!/usr/bin/env python3
"""Parse MetaTrader 5 strategy-tester deal logs and summarise trade results.

Reads a UTF-8/UTF-16 tester log, extracts EA deal lines of the form
  [deal] deal=123 position=123 entry=1 reason=4(SL) price=... volume=... profit=...
(Chinese field labels 仓位/价/量/盈亏 are also recognised), and prints
win/loss counts, averages, extremes, profit factor, maximum drawdown
of cumulative closed-deal profit, and an exit-reason breakdown. No network access, standard library only.
"""
import argparse, collections, json, re, statistics, sys

PATTERNS = [
    re.compile(r"(?P<time>\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d).*?deal=(?P<deal>\d+)\s+"
               r"(?:position|仓位)=(?P<pos>\d+)\s+entry=(?P<entry>\d)\s+"
               r"reason=(?P<reason>[0-9]+(?:\([^)]*\))?)\s+"
               r"(?:price|价)=(?P<price>[\d.]+)\s+(?:volume|量)=(?P<vol>[\d.]+)\s+"
               r"(?:profit|盈亏)=(?P<profit>-?[\d.]+)"),
]

def parse(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8", "utf-16", "gb18030"):
        try:
            text = raw.decode(enc); break
        except UnicodeDecodeError:
            continue
    else:
        text = raw.decode("utf-8", "ignore")
    deals = []
    for line in text.splitlines():
        for pat in PATTERNS:
            m = pat.search(line)
            if m:
                deals.append(m.groupdict()); break
    return deals


def max_drawdown(exits):
    """Largest peak-to-trough fall of cumulative closed-deal profit.

    Deals are taken in log order and only closing deals (entry=1) count.
    The curve starts at 0, so an opening run of losses is a drawdown from
    0. This is NOT account-equity drawdown: it ignores floating profit,
    deposits/withdrawals, swap/commission lines that are not in the deal
    profit field, and any balance the account started with, so no
    percentage is reported. Returns (amount, peak_time, trough_time);
    amount is a positive number, times are None when there is no fall.
    """
    cumulative = peak = worst = 0.0
    peak_time = trough_time = current_peak_time = None
    for d in exits:
        cumulative += float(d["profit"])
        if cumulative > peak:
            peak = cumulative
            current_peak_time = d["time"]
        fall = peak - cumulative
        if fall > worst:
            worst = fall
            peak_time = current_peak_time
            trough_time = d["time"]
    return round(worst, 2), peak_time, trough_time

def summarise(deals):
    entries = [d for d in deals if d["entry"] == "0"]
    exits = [d for d in deals if d["entry"] == "1"]
    profits = [float(d["profit"]) for d in exits]
    wins = [p for p in profits if p > 0]
    losses = [p for p in profits if p < 0]
    out = {
        "positions_opened": len(entries),
        "exit_deals": len(exits),
        "net_profit": round(sum(profits), 2),
        "wins": len(wins), "losses": len(losses),
        "win_rate": round(len(wins) / len(profits), 4) if profits else 0,
        "avg_win": round(statistics.mean(wins), 2) if wins else 0,
        "avg_loss": round(statistics.mean(losses), 2) if losses else 0,
        "max_win": max(wins) if wins else 0,
        "max_loss": min(losses) if losses else 0,
        "profit_factor": round(sum(wins) / abs(sum(losses)), 4) if losses else None,
        "exit_reasons": dict(collections.Counter(d["reason"] for d in exits)),
    }
    dd, dd_peak, dd_trough = max_drawdown(exits)
    out["max_drawdown_closed_deals"] = dd
    out["drawdown_peak_time"] = dd_peak
    out["drawdown_trough_time"] = dd_trough
    monthly = collections.defaultdict(float)
    for d in exits:
        monthly[d["time"][:7]] += float(d["profit"])
    out["monthly_net"] = {k: round(v, 2) for k, v in sorted(monthly.items())}
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("logfile", help="MT5 tester log (UTF-8 or UTF-16)")
    ap.add_argument("--json", action="store_true",
                    help="print the summary as JSON instead of key: value lines")
    args = ap.parse_args(argv)
    deals = parse(args.logfile)
    if not deals:
        print("No deal lines found. Check the log format.", file=sys.stderr)
        return 1
    summary = summarise(deals)
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        for key, value in summary.items():
            print(f"{key}: {value}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

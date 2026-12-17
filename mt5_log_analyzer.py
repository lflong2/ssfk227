#!/usr/bin/env python3
"""Parse MetaTrader 5 strategy-tester deal logs and summarise trade results.

Reads a UTF-8/UTF-16 tester log, extracts EA deal lines of the form
  [deal] deal=123 position=123 entry=1 reason=4(SL) price=... volume=... profit=...
(Chinese field labels 仓位/价/量/盈亏 are also recognised), and prints
win/loss counts, averages, extremes, profit factor and an exit-reason
breakdown. No network access, standard library only.
"""
import argparse, collections, csv, io, json, re, statistics, sys
from datetime import datetime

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
    monthly = collections.defaultdict(float)
    for d in exits:
        monthly[d["time"][:7]] += float(d["profit"])
    out["monthly_net"] = {k: round(v, 2) for k, v in sorted(monthly.items())}
    opened = {}
    for d in entries:
        opened.setdefault(d["pos"], d["time"])
    buckets = {"<3min": [0, 0.0], "3-15min": [0, 0.0],
               "15-60min": [0, 0.0], ">60min": [0, 0.0]}
    holds = []
    for d in exits:
        start = opened.get(d["pos"])
        if not start:
            continue
        minutes = (datetime.strptime(d["time"], "%Y.%m.%d %H:%M:%S")
                   - datetime.strptime(start, "%Y.%m.%d %H:%M:%S")).total_seconds() / 60
        holds.append(minutes)
        name = ("<3min" if minutes < 3 else "3-15min" if minutes < 15
                else "15-60min" if minutes <= 60 else ">60min")
        buckets[name][0] += 1
        buckets[name][1] += float(d["profit"])
    out["hold_avg_min"] = round(statistics.mean(holds), 1) if holds else 0
    out["hold_med_min"] = round(statistics.median(holds), 1) if holds else 0
    out["holding_buckets"] = {k: {"deals": v[0], "net": round(v[1], 2)}
                              for k, v in buckets.items()}
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("logfile", help="MT5 tester log (UTF-8 or UTF-16)")
    ap.add_argument("--format", choices=("text", "json", "csv"), default="text",
                    help="output format (default: text)")
    args = ap.parse_args(argv)
    deals = parse(args.logfile)
    if not deals:
        print("No deal lines found. Check the log format.", file=sys.stderr)
        return 1
    summary = summarise(deals)
    if args.format == "json":
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    elif args.format == "csv":
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["metric", "value"])
        for key, value in summary.items():
            if isinstance(value, dict):
                for sub, sub_value in value.items():
                    writer.writerow([f"{key}.{sub}", sub_value])
            else:
                writer.writerow([key, value])
        print(buf.getvalue(), end="")
    else:
        for key, value in summary.items():
            print(f"{key}: {value}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

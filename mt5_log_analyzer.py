#!/usr/bin/env python3
"""Parse MetaTrader 5 strategy-tester deal logs and summarise trade results.

Reads a UTF-8/UTF-16/GB18030 tester log, extracts EA deal lines of the form
  [deal] deal=123 position=123 entry=1 reason=4(SL) price=... volume=... profit=...
(Chinese field labels 仓位/价/量/盈亏 are also recognised), and prints
win/loss counts, averages, extremes, profit factor and an exit-reason
breakdown. No network access, standard library only.
"""
import argparse, codecs, collections, csv, io, json, re, statistics, sys
from datetime import datetime

PATTERNS = [
    re.compile(r"(?P<time>\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d).*?deal=(?P<deal>\d+)\s+"
               r"(?:position|仓位)=(?P<pos>\d+)\s+entry=(?P<entry>\d)\s+"
               r"reason=(?P<reason>[0-9]+(?:\([^)]*\))?)\s+"
               r"(?:price|价)=(?P<price>[\d.]+)\s+(?:volume|量)=(?P<vol>[\d.]+)\s+"
               r"(?:profit|盈亏)=(?P<profit>-?[\d.]+)"),
]

def _detect_encoding(path):
    """Sniff the encoding without reading the whole log.

    BOM and UTF-16 NUL patterns are checked in the first chunk. Otherwise
    up to the first megabyte is scanned in chunks with an incremental
    UTF-8 decoder, so GB18030 text appearing after a long ASCII prefix
    (beyond any single small sample) is still detected. The parse itself
    remains streaming.
    """
    with open(path, "rb") as fh:
        sample = fh.read(8192)
        if sample.startswith((b"\xff\xfe", b"\xfe\xff")):
            return "utf-16"
        if sample.startswith(b"\xef\xbb\xbf"):
            return "utf-8-sig"
        # UTF-16 without a BOM: ASCII text has a NUL in every other byte.
        if len(sample) >= 4:
            even_nuls = sample[0::2].count(0)
            odd_nuls = sample[1::2].count(0)
            pairs = max(1, len(sample) // 2)
            if odd_nuls / pairs > 0.3 and even_nuls / pairs < 0.05:
                return "utf-16-le"
            if even_nuls / pairs > 0.3 and odd_nuls / pairs < 0.05:
                return "utf-16-be"
        decoder = codecs.getincrementaldecoder("utf-8")()
        scanned = 0
        chunk = sample
        while chunk and scanned < 1024 * 1024:
            scanned += len(chunk)
            try:
                decoder.decode(chunk)
            except UnicodeDecodeError:
                return "gb18030"
            chunk = fh.read(65536)
        # A truncated multi-byte character at the scan limit is not
        # evidence of GB18030; only a decode error above is.
    return "utf-8"

def parse(path):
    """Stream the log line by line; only matched deal lines are kept.

    Tester logs can be hundreds of megabytes, so the raw file and its
    decoded text are never held in memory at once.
    """
    deals = []
    encoding = _detect_encoding(path)
    with open(path, "r", encoding=encoding, errors="replace") as fh:
        for line in fh:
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
        "positions_opened": len({d["pos"] for d in entries}),
        "entry_deals": len(entries),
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
    # Per-position view, by volume: a position counts as closed only
    # when its total exit volume reaches its total entry volume (within
    # a small tolerance for lot rounding). Partial closes that leave a
    # remainder are reported separately and are not counted as closed,
    # and position win/loss covers fully closed positions only. The
    # deal-level figures above are unchanged and remain the MT5 view.
    entry_volume = collections.defaultdict(float)
    for d in entries:
        entry_volume[d["pos"]] += float(d["vol"])
    exit_volume = collections.defaultdict(float)
    exit_profit = collections.defaultdict(float)
    exits_per_position = collections.Counter()
    for d in exits:
        exit_volume[d["pos"]] += float(d["vol"])
        exit_profit[d["pos"]] += float(d["profit"])
        exits_per_position[d["pos"]] += 1
    tolerance = 1e-9
    closed_positions = [pos for pos, vol in entry_volume.items()
                        if vol > 0 and exit_volume.get(pos, 0.0) >= vol - tolerance]
    position_profits = [exit_profit[pos] for pos in closed_positions]
    position_wins = [p for p in position_profits if p > 0]
    position_losses = [p for p in position_profits if p < 0]
    partial_close_positions = sum(
        1 for pos, vol in entry_volume.items()
        if exits_per_position.get(pos, 0) > 1
        or tolerance < exit_volume.get(pos, 0.0) < vol - tolerance)
    out.update({
        "positions_closed": len(closed_positions),
        "positions_open_remaining": len(entry_volume) - len(closed_positions),
        "partial_close_positions": partial_close_positions,
        "position_wins": len(position_wins),
        "position_losses": len(position_losses),
        "position_win_rate": round(
            len(position_wins) / len(position_profits), 4)
            if position_profits else 0,
        "position_avg_win": round(statistics.mean(position_wins), 2)
            if position_wins else 0,
        "position_avg_loss": round(statistics.mean(position_losses), 2)
            if position_losses else 0,
        "position_max_win": round(max(position_wins), 2)
            if position_wins else 0,
        "position_max_loss": round(min(position_losses), 2)
            if position_losses else 0,
    })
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
    ap.add_argument("logfile", help="MT5 tester log (UTF-8, UTF-16 or GB18030)")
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

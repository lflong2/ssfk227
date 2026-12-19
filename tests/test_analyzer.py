import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from mt5_log_analyzer import main, parse, summarise

SAMPLE = """2026.01.01 00:00:00 deal=1 position=1 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00
2026.01.01 01:00:00 deal=2 position=1 entry=1 reason=3 price=110.0 volume=0.01 profit=10.00
2026.01.02 00:00:00 deal=3 position=3 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00
2026.01.02 01:00:00 deal=4 position=3 entry=1 reason=4(SL) price=95.0 volume=0.01 profit=-5.00
"""

def test_summary(tmp_path):
    p = tmp_path / "log.txt"; p.write_text(SAMPLE, encoding="utf-8")
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 2
    assert s["net_profit"] == 5.00
    assert s["wins"] == 1 and s["losses"] == 1
    assert s["profit_factor"] == 2.0

def test_holding_buckets(tmp_path):
    p = tmp_path / "log.txt"; p.write_text(SAMPLE, encoding="utf-8")
    s = summarise(parse(str(p)))
    assert s["hold_avg_min"] == 60.0
    assert s["holding_buckets"][">60min"] == {"deals": 0, "net": 0}
    assert s["holding_buckets"]["15-60min"]["deals"] == 2

PARTIAL = """2026.01.01 00:00:00 deal=1 position=1 entry=0 reason=3 price=100.0 volume=0.02 profit=0.00
2026.01.01 00:30:00 deal=2 position=1 entry=1 reason=3 price=110.0 volume=0.01 profit=10.00
2026.01.01 01:00:00 deal=3 position=1 entry=1 reason=4(SL) price=96.0 volume=0.01 profit=-4.00
2026.01.02 00:00:00 deal=4 position=2 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00
2026.01.02 01:00:00 deal=5 position=2 entry=1 reason=4(SL) price=95.0 volume=0.01 profit=-5.00
"""

def test_partial_closes_merged_per_position(tmp_path):
    p = tmp_path / "log.txt"; p.write_text(PARTIAL, encoding="utf-8")
    s = summarise(parse(str(p)))
    # Deal view: three exit deals, two wins and one loss by deal is wrong
    # here on purpose -- deals are +10, -4, -5.
    assert s["exit_deals"] == 3 and s["wins"] == 1 and s["losses"] == 2
    # Position view: position 1 nets +6 (a win), position 2 nets -5.
    assert s["positions_closed"] == 2
    assert s["partial_close_positions"] == 1
    assert s["position_wins"] == 1 and s["position_losses"] == 1
    assert s["position_win_rate"] == 0.5
    assert s["position_avg_win"] == 6.00
    assert s["position_max_loss"] == -5.00
    assert s["net_profit"] == 1.00

def test_utf16_log_streamed(tmp_path):
    p = tmp_path / "log.txt"; p.write_text(SAMPLE, encoding="utf-16")
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 2 and s["net_profit"] == 5.00

def test_json_and_csv_export(tmp_path, capsys):
    p = tmp_path / "log.txt"; p.write_text(SAMPLE, encoding="utf-8")
    assert main([str(p), "--format", "json"]) == 0
    assert '"net_profit": 5.0' in capsys.readouterr().out
    assert main([str(p), "--format", "csv"]) == 0
    out = capsys.readouterr().out
    assert "metric,value" in out and "net_profit,5.0" in out

def test_gb18030_chinese_labels(tmp_path):
    p = tmp_path / "log.txt"
    text = ("2026.01.01 00:00:00 deal=1 仓位=1 entry=0 reason=3 价=100.0 量=0.01 盈亏=0.00\n"
            "2026.01.01 01:00:00 deal=2 仓位=1 entry=1 reason=3 价=110.0 量=0.01 盈亏=10.00\n")
    p.write_bytes(text.encode("gb18030"))
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 1 and s["net_profit"] == 10.00

def test_malformed_lines_ignored(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("garbage line\n2026.01.01 deal= broken\n" + SAMPLE, encoding="utf-8")
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 2 and s["net_profit"] == 5.00

def test_multiple_entry_deals_one_position(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text(
        "2026.01.01 00:00:00 deal=1 position=7 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00\n"
        "2026.01.01 00:10:00 deal=2 position=7 entry=0 reason=3 price=101.0 volume=0.02 profit=0.00\n"
        "2026.01.01 01:00:00 deal=3 position=7 entry=1 reason=3 price=110.0 volume=0.03 profit=9.00\n",
        encoding="utf-8")
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 1 and s["entry_deals"] == 2
    assert s["positions_closed"] == 1 and s["positions_open_remaining"] == 0
    assert s["position_wins"] == 1 and s["position_win_rate"] == 1.0

def test_partial_close_remaining_still_open(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text(
        "2026.01.01 00:00:00 deal=1 position=7 entry=0 reason=3 price=100.0 volume=0.03 profit=0.00\n"
        "2026.01.01 00:30:00 deal=2 position=7 entry=1 reason=3 price=110.0 volume=0.01 profit=10.00\n"
        "2026.01.02 00:00:00 deal=3 position=8 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00\n"
        "2026.01.02 01:00:00 deal=4 position=8 entry=1 reason=4(SL) price=95.0 volume=0.01 profit=-5.00\n",
        encoding="utf-8")
    s = summarise(parse(str(p)))
    # Position 7 still has 0.02 open: not closed, not a position win.
    assert s["positions_opened"] == 2 and s["entry_deals"] == 2
    assert s["positions_closed"] == 1 and s["positions_open_remaining"] == 1
    assert s["partial_close_positions"] == 1
    assert s["position_wins"] == 0 and s["position_losses"] == 1
    assert s["position_win_rate"] == 0.0
    assert s["net_profit"] == 5.00  # deal-level total unchanged

def test_gb18030_after_long_ascii_prefix(tmp_path):
    p = tmp_path / "log.txt"
    prefix = ("2026.01.01 00:00:00 tester initialisation line, ascii only\n" * 400)
    assert len(prefix.encode("ascii")) > 8192
    text = (prefix
            + "2026.01.01 00:00:00 deal=1 仓位=1 entry=0 reason=3 价=100.0 量=0.01 盈亏=0.00\n"
            + "2026.01.01 01:00:00 deal=2 仓位=1 entry=1 reason=3 价=110.0 量=0.01 盈亏=10.00\n")
    p.write_bytes(text.encode("gb18030"))
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 1 and s["net_profit"] == 10.00

def test_malformed_fields_ignored(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text(
        "not-a-date deal=x position= entry=9 reason= price= volume= profit=\n"
        "2026.13.45 99:99:99 deal=1 position=1 entry=0 reason=3 price=abc volume=0.01 profit=0.00\n"
        "2026.01.01 00:00:00 deal=2 position=2 entry=0 reason=3 price=100.0 volume=0.01 profit=0.00\n"
        "2026.01.01 01:00:00 deal=3 position=2 entry=1 reason=3 price=110.0 volume=0.01 profit=10.00\n",
        encoding="utf-8")
    s = summarise(parse(str(p)))
    assert s["positions_opened"] == 1 and s["net_profit"] == 10.00

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from mt5_log_analyzer import parse, summarise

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

def _exits(profits):
    return [{"time": f"2026.01.{i+1:02d} 00:00:00", "entry": "1",
             "reason": "3", "profit": str(p)} for i, p in enumerate(profits)]

def test_drawdown_peak_to_trough():
    from mt5_log_analyzer import max_drawdown
    # cumulative: 12, 6, -3, 5 -> worst fall 12 -> -3 = 15
    amount, peak, trough = max_drawdown(_exits([12, -6, -9, 8]))
    assert amount == 15.0
    assert peak == "2026.01.01 00:00:00"
    assert trough == "2026.01.03 00:00:00"

def test_drawdown_opening_losses_from_zero():
    from mt5_log_analyzer import max_drawdown
    amount, peak, trough = max_drawdown(_exits([-4, -3, 10]))
    assert amount == 7.0 and peak is None
    assert trough == "2026.01.02 00:00:00"

def test_drawdown_none_when_never_falls():
    from mt5_log_analyzer import max_drawdown
    assert max_drawdown(_exits([1, 2, 3])) == (0.0, None, None)
    assert max_drawdown([]) == (0.0, None, None)

def test_synthetic_example_file():
    root = pathlib.Path(__file__).parent.parent
    s = summarise(parse(str(root / "examples" / "sample.log")))
    assert s["positions_opened"] == 4 and s["exit_deals"] == 4
    assert s["net_profit"] == 5.0 and s["win_rate"] == 0.5
    assert s["max_drawdown_closed_deals"] == 15.0
    assert s["monthly_net"] == {"2026.01": -3.0, "2026.02": 8.0}

def test_chinese_labels_and_utf16(tmp_path):
    text = ("2026.01.01 01:00:00 deal=2 仓位=1 entry=1 reason=3 "
            "价=110.0 量=0.01 盈亏=10.00\n")
    p = tmp_path / "log.txt"; p.write_bytes(text.encode("utf-16"))
    s = summarise(parse(str(p)))
    assert s["exit_deals"] == 1 and s["net_profit"] == 10.0
    assert s["profit_factor"] is None  # no losses

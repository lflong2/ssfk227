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

def test_json_and_csv_export(tmp_path, capsys):
    p = tmp_path / "log.txt"; p.write_text(SAMPLE, encoding="utf-8")
    assert main([str(p), "--format", "json"]) == 0
    assert '"net_profit": 5.0' in capsys.readouterr().out
    assert main([str(p), "--format", "csv"]) == 0
    out = capsys.readouterr().out
    assert "metric,value" in out and "net_profit,5.0" in out

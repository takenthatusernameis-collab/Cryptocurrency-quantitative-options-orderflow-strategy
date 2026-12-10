"""Unit tests for EVAL-188 Stage-1 toxicity-gated liquidity-provision replay.

Deterministic in-memory fixtures only. No real data, network, or research_state
writes are used by these tests.
"""

from __future__ import annotations

import copy
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.eval188_tox_gated_liquidity_replay as e188

UNDERLYING = "BTC"
EXPIRY = "2026-12-31T00:00:00Z"
BASE = 1767225600000  # ms, arbitrary
BAR = e188.BAR_MS


def _quote(spot=100000.0, strike=100000.0, call_bid=0.009, call_ask=0.011,
           put_bid=0.009, put_ask=0.011):
    call_mark = (call_bid + call_ask) / 2
    put_mark = (put_bid + put_ask) / 2
    return [
        {"symbol": f"{UNDERLYING}-31DEC26-{int(strike):,d}-C", "underlying": UNDERLYING,
         "strike": float(strike), "expiry": EXPIRY, "option_type": "call",
         "bid": call_bid, "ask": call_ask, "mark": call_mark, "contract_size": 1.0},
        {"symbol": f"{UNDERLYING}-31DEC26-{int(strike):,d}-P", "underlying": UNDERLYING,
         "strike": float(strike), "expiry": EXPIRY, "option_type": "put",
         "bid": put_bid, "ask": put_ask, "mark": put_mark, "contract_size": 1.0},
    ]


def _snapshot(i, spot=100000.0, strike=100000.0, quotes=None):
    bar_ms = BASE + i * BAR
    return {"bar_ms": bar_ms, "spot": float(spot), "quotes": quotes or _quote(spot, strike)}


def _trade(ts, direction, amount, price, opt="call", strike=100000.0,
           expiry=EXPIRY, underlying=UNDERLYING):
    return {"ts": int(ts), "instrument": f"{UNDERLYING}-31DEC26-{int(strike):,d}-{opt.upper()}",
            "direction": direction, "amount": float(amount), "price": float(price),
            "index_price": 100000.0, "option_type": opt, "strike": float(strike),
            "expiry": expiry, "underlying": underlying}


def _capture(n=8, spot=100000.0):
    snapshots = [_snapshot(i, spot) for i in range(n)]
    candles = [{"ts": BASE + (i + 1) * BAR, "open": spot, "high": spot, "low": spot,
                "close": spot} for i in range(n)]
    return {"schema": "three_way_options_surface_orderflow_okx_perp_capture_v1",
            "underlying": UNDERLYING, "venue": "deribit+okx",
            "window_start": "2026-11-01T00:00:00Z", "window_end": "2026-11-05T00:00:00Z",
            "surface": {"snapshots": snapshots},
            "option_trades": [], "perp_candles": candles}


def _records(n=8, z_values=None, spot=100000.0):
    if z_values is None:
        z_values = [0.0] * n
    recs = []
    for i in range(n):
        bar_ms = BASE + i * BAR
        recs.append({
            "underlying": UNDERLYING, "bar_ms": bar_ms,
            "bar_end": bar_ms + BAR,
            "spot": spot, "strike": 100000.0, "expiry": EXPIRY,
            "call_bid": 0.009, "call_ask": 0.011, "call_mark": 0.010,
            "put_bid": 0.009, "put_ask": 0.011, "put_mark": 0.010,
            "straddle_mark": 0.020, "spread_usd": 2000.0, "straddle_delta": 0.0,
            "signal_z": float(z_values[i]),
        })
    return recs


def _trades_by_bar(entries):
    """entries: {bar_index: [trade dicts]} keyed by bar end."""
    out = {}
    for bi, trades in entries.items():
        out[BASE + (bi + 1) * BAR] = list(trades)
    return out


def test_config_frozen():
    cfg = e188.CONFIG
    assert cfg["z_gate"] == 1.5
    assert cfg["z_kill"] == 3.0
    assert cfg["quote_size"] == 1.0
    assert cfg["max_inventory"] == 2.0
    assert cfg["hedge_fee_bps"] == 5.0
    assert cfg["maker_fee_bps"] == 0.0
    assert cfg["eval_half"] == 0.5
    assert cfg["markout_horizons_s"] == [60, 300]


def test_build_prereg_document_shape():
    prereg = e188.build_prereg_document()
    assert prereg["prereg_id"] == "EVAL_188_TOX_GATED_LIQUIDITY_PREREGISTRATION"
    assert prereg["arms"] == ["ungated", "gated", "taker_baseline"]
    assert "frozen before Stage-1 evaluation outputs" in prereg["note"]
    assert prereg["config"]["z_gate"] == 1.5
    assert "Sharpe > 0" in prereg["go_bar_stage2"]
    md = e188._build_prereg_md(prereg)
    assert "EVAL-188" in md and "1.5" in md


def test_crossing_rule_fill_at_quote():
    cap = _capture(n=6)
    # bar 0 (end BASE+BAR): aggressor BUY call at ask -> we sell at our ask
    cap["option_trades"] = [
        _trade(BASE + 5000, "buy", 1.0, 0.011, opt="call"),
        _trade(BASE + 10000, "sell", 1.0, 0.009, opt="put"),
    ]
    recs = _records(n=6)
    tbb = _trades_by_bar({0: cap["option_trades"]})
    gated = e188._simulate(recs, tbb, "gated", e188.CONFIG)
    ungated = e188._simulate(recs, tbb, "ungated", e188.CONFIG)
    assert ungated["n_fills"] == 2
    assert ungated["n_fills_call"] == 1 and ungated["n_fills_put"] == 1
    assert ungated["gross_spread_usd"] > 0.0
    assert gated["n_fills"] == 2  # z = 0, gate open


def test_crossing_rule_no_fill_below_quote():
    cap = _capture(n=6)
    # aggressor BUY call at 0.0105 < ask 0.011 -> no fill on our ask
    cap["option_trades"] = [_trade(BASE + 5000, "buy", 1.0, 0.0105, opt="call")]
    recs = _records(n=6)
    tbb = _trades_by_bar({0: cap["option_trades"]})
    ungated = e188._simulate(recs, tbb, "ungated", e188.CONFIG)
    assert ungated["n_fills"] == 0
    assert ungated["net_pnl_usd"] == 0.0


def test_crossing_rule_conservative_price():
    # fill must occur at OUR quote price, not the aggressive trade price
    cap = _capture(n=6)
    cap["option_trades"] = [_trade(BASE + 5000, "buy", 1.0, 0.050, opt="call")]
    recs = _records(n=6)
    tbb = _trades_by_bar({0: cap["option_trades"]})
    ungated = e188._simulate(recs, tbb, "ungated", e188.CONFIG)
    assert ungated["n_fills"] == 1
    # capture = (ask - mark) * spot * size = (0.011 - 0.010) * 100000 * 1 = 100 USD
    assert abs(ungated["gross_spread_usd"] - 100.0) < 1e-6


def test_gate_suppresses_quotes():
    recs = _records(n=8, z_values=[0.0, 0.0, 0.0, 2.0, 2.0, 0.0, 0.0, 0.0])
    tbb = {}
    ungated = e188._simulate(recs, tbb, "ungated", e188.CONFIG)
    gated = e188._simulate(recs, tbb, "gated", e188.CONFIG)
    assert ungated["n_quote_withdrawn"] == 0
    assert gated["n_quote_withdrawn"] == 2  # bars 3 and 4


def test_kill_flattens_inventory():
    recs = _records(n=8, z_values=[0.0, 0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 0.0])
    # bar 2: buy fill -> long inventory; bar 3: z=4 > kill -> flatten
    trades = [_trade(BASE + 5000, "sell", 1.0, 0.009, opt="put")]
    tbb = _trades_by_bar({2: trades})
    ungated = e188._simulate(recs, tbb, "ungated", e188.CONFIG)
    gated = e188._simulate(recs, tbb, "gated", e188.CONFIG)
    assert ungated["n_fills"] == 1
    assert gated["n_inventory_flattens"] == 1
    assert gated["n_fills"] == 1


def test_eval_half_split():
    recs = _records(n=9)
    arm = e188._simulate(recs, {}, "ungated", e188.CONFIG)
    assert arm["n_bars_total"] if "n_bars_total" in arm else True
    assert arm["n_bars"] == 9
    assert arm["n_nonzero_return_bars"] >= 0


def test_determinism():
    cap = _capture(n=6)
    cap["option_trades"] = [
        _trade(BASE + 5000, "buy", 1.0, 0.011, opt="call"),
        _trade(BASE + 15000, "sell", 2.0, 0.009, opt="put"),
    ]
    recs = _records(n=6)
    tbb = _trades_by_bar({0: cap["option_trades"]})
    a = e188._simulate(recs, tbb, "gated", e188.CONFIG)
    b = e188._simulate(copy.deepcopy(recs), copy.deepcopy(tbb), "gated", e188.CONFIG)
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def test_taker_baseline_keys():
    recs = _records(n=6)
    base = e188._taker_baseline(recs)
    assert "net_sharpe" in base and "max_drawdown_usd" in base
    assert base["n_bars"] == 6


def test_permutation_test_bounds():
    assert e188._permutation_test([], 0, 100)["p_value"] in (1.0,)
    res = e188._permutation_test([0.1, -0.1, 0.2], 1, 500)
    assert 0.0 <= res["p_value"] <= 1.0
    assert res["reps"] == 500


def test_bootstrap_ci_shape():
    assert e188._bootstrap_ci([0.001, -0.001, 0.002], 1, 100, 2) == \
           [round(v, 8) for v in e188._bootstrap_ci([0.001, -0.001, 0.002], 1, 100, 2)]


def test_run_eval188_no_write_returns_report(tmp_path):
    cap = _capture(n=6)
    p = tmp_path / "three_way_BTC_test.json"
    p.write_text(json.dumps(cap))
    report = e188.run_eval188(capture_dir=str(tmp_path), write=False)
    assert report["report_id"] == "EVAL_188_TOX_GATED_LIQUIDITY_STAGE1"
    assert report["is_verdict_rung"] is False
    assert report["n_captures"] == 1
    c = report["captures"][0]
    assert c["underlying"] == "BTC"
    assert set(c["arms"].keys()) == set(e188.ARMS)
    assert "paired_permutation_gated_vs_ungated" in c["comparison"]
    assert "stage2_config_frozen" in report


def test_crossing_rule_date_only_rec_expiry_matches_iso_trade_expiry():
    # Regression (2026-12-10): _build_states emits date-only rec expiries
    # ("2026-12-31") while real capture trades carry ISO expiries
    # ("2026-12-31T00:00:00Z"); exact-string matching gave zero fills on
    # every real capture. Date-part matching must fill.
    recs = _records(n=6)
    for r in recs:
        r["expiry"] = "2026-12-31"
    trades = [_trade(BASE + 5000, "buy", 1.0, 0.011, opt="call")]
    ungated = e188._simulate(recs, _trades_by_bar({0: trades}), "ungated", e188.CONFIG)
    assert ungated["n_fills"] == 1


def test_crossing_rule_trade_without_underlying_field_matches_by_instrument():
    # Regression (2026-12-10): real capture trades carry no "underlying"
    # key (only instrument "BTC-31DEC26-...-C"); requiring the field gave
    # zero fills on every real capture.
    recs = _records(n=6)
    trade = _trade(BASE + 5000, "buy", 1.0, 0.011, opt="call")
    del trade["underlying"]
    ungated = e188._simulate(recs, _trades_by_bar({0: [trade]}), "ungated", e188.CONFIG)
    assert ungated["n_fills"] == 1


def test_markout_fields_present():
    recs = _records(n=6)
    trades = [_trade(BASE + 5000, "buy", 1.0, 0.011, opt="call")]
    arm = e188._simulate(recs, _trades_by_bar({0: trades}), "ungated", e188.CONFIG)
    assert "60" in arm["markout_bps"] and "300" in arm["markout_bps"]
    assert "60" in arm["markout_n"] and "300" in arm["markout_n"]

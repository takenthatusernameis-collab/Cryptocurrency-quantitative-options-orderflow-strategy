"""Unit tests for EVAL-190 Stage-1 inventory-neutral maker replay.

Deterministic in-memory fixtures only (mirroring the sealed EVAL-188 test
conventions). No real data, network, or research_state writes are used.
"""

from __future__ import annotations

import copy
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.eval188_tox_gated_liquidity_replay as e188
import scripts.eval190_inventory_neutral_maker_replay as e190

UNDERLYING = "BTC"
EXPIRY = "2026-12-31T00:00:00Z"
BASE = 1767225600000
BAR = e188.BAR_MS
CONTROL = "control_e188_gated_replica"
TREATMENT = "treatment_inventory_neutral_maker"


def _trade(ts, direction, amount, price, opt="call", strike=100000.0,
           expiry=EXPIRY, underlying=UNDERLYING):
    return {"ts": int(ts), "instrument": f"{UNDERLYING}-31DEC26-{int(strike):,d}-{opt.upper()}",
            "direction": direction, "amount": float(amount), "price": float(price),
            "index_price": 100000.0, "option_type": opt, "strike": float(strike),
            "expiry": expiry, "underlying": underlying}


def _records(n=8, z_values=None, spot=100000.0, marks=None, delta=0.0):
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
            "straddle_mark": float(marks[i]) if marks else 0.020,
            "spread_usd": 2000.0, "straddle_delta": float(delta),
            "signal_z": float(z_values[i]),
        })
    return recs


def _trades_by_bar(entries):
    out = {}
    for bi, trades in entries.items():
        out[BASE + (bi + 1) * BAR] = list(trades)
    return out


def test_frozen_config_matches_preregistration():
    con = e190.CONTROL_CONFIG
    trt = e190.TREATMENT_CONFIG
    assert e190.ARMS == (CONTROL, TREATMENT)
    for cfg in (con, trt):
        assert cfg["z_gate"] == 1.5 and cfg["z_kill"] == 3.0
        assert cfg["quote_size"] == 1.0 and cfg["max_inventory"] == 2.0
        assert cfg["hedge_fee_bps"] == 5.0 and cfg["maker_fee_bps"] == 0.0
        assert cfg["markout_horizons_s"] == [60, 300]
        assert cfg["eval_half"] == 0.5 and cfg["bar_seconds"] == 300.0
        assert cfg["tox_signal"] == "tox" and cfg["zwindow"] == 20
        assert cfg["permutation_seed"] == 20261126
        assert cfg["permutation_reps"] == 2000
        assert cfg["bootstrap_reps"] == 2000 and cfg["bootstrap_block"] == 5
    assert con["flatten_at_bar_end"] is False
    assert "quote_skew" not in con and "entry_only_when_flat" not in con
    assert trt["flatten_at_bar_end"] is True
    assert trt["quote_skew"] == "inventory_reducing_only_when_held"
    assert trt["entry_only_when_flat"] is True


def test_control_is_sealed_e188_gated_replica():
    recs = _records(n=8, marks=[0.020, 0.022, 0.021, 0.025, 0.024, 0.020, 0.023, 0.021],
                    delta=0.4)
    trades = [
        _trade(BASE + 5000, "buy", 1.0, 0.011, opt="call"),
        _trade(BASE + 15000, "sell", 2.0, 0.009, opt="put"),
    ]
    # second bar: aggressor buy after inventory exists
    trades2 = [_trade(BASE + BAR + 5000, "buy", 1.0, 0.011, opt="put")]
    tbb = _trades_by_bar({0: trades, 1: trades2})
    replica = e190._simulate190(recs, tbb, CONTROL, e190.CONTROL_CONFIG)
    sealed = e188._simulate(recs, tbb, "gated", e188.CONFIG)
    for key in ("n_fills", "n_fills_call", "n_fills_put", "n_quote_withdrawn",
                "n_inventory_flattens", "gross_spread_usd", "hedge_fees_usd",
                "maker_fees_usd", "net_pnl_usd", "net_sharpe",
                "max_drawdown_usd", "n_nonzero_return_bars"):
        assert replica[key] == sealed[key], key
    assert replica["eval_returns"] == sealed["eval_returns"]


def test_flatten_fires_at_bar_end_on_held_inventory():
    recs = _records(n=8, delta=0.5)
    trades = [_trade(BASE + 5000, "sell", 1.0, 0.009, opt="put")]
    tbb = _trades_by_bar({0: trades})
    treatment = e190._simulate190(recs, tbb, TREATMENT, e190.TREATMENT_CONFIG)
    control = e190._simulate190(recs, tbb, CONTROL, e190.CONTROL_CONFIG)
    assert treatment["n_fills"] == 1
    assert treatment["n_bar_end_flattens"] == 1
    assert control["n_bar_end_flattens"] == 0
    # residual perp delta flattened: hedge target 0 charged at hedge_fee_bps
    assert treatment["bar_end_flatten_fees_usd"] >= 0.0
    assert treatment["hedge_fees_usd"] >= treatment["bar_end_flatten_fees_usd"]


def test_held_inventory_quotes_are_reducing_side_only():
    recs = _records(n=8)
    # Bar 0: maker buys (aggressor sell put) -> long 1. Then aggressor sell
    # call at bid would make us buy MORE (increasing) -- treatment must block,
    # control takes it. Then aggressor buy call at ask makes us sell
    # (reducing) -- both take it.
    trades = [
        _trade(BASE + 5000, "sell", 1.0, 0.009, opt="put"),
        _trade(BASE + 6000, "sell", 1.0, 0.009, opt="call"),
        _trade(BASE + 7000, "buy", 1.0, 0.011, opt="call"),
    ]
    tbb = _trades_by_bar({0: trades})
    treatment = e190._simulate190(recs, tbb, TREATMENT, e190.TREATMENT_CONFIG)
    control = e190._simulate190(recs, tbb, CONTROL, e190.CONTROL_CONFIG)
    assert treatment["n_skew_blocks"] == 1
    assert treatment["n_fills"] == 2  # entry + reducing exit only
    assert treatment["n_fills_buy_side"] == 1
    assert treatment["n_fills_sell_side"] == 1
    assert control["n_fills"] == 3
    assert control["n_skew_blocks"] == 0


def test_reducing_fill_capped_at_held_inventory():
    recs = _records(n=8)
    trades = [
        _trade(BASE + 5000, "sell", 1.0, 0.009, opt="put"),   # long 1
        _trade(BASE + 6000, "buy", 5.0, 0.011, opt="call"),   # reducing, capped at 1
        _trade(BASE + 7000, "buy", 1.0, 0.011, opt="put"),    # flat now: new short entry
    ]
    tbb = _trades_by_bar({0: trades})
    treatment = e190._simulate190(recs, tbb, TREATMENT, e190.TREATMENT_CONFIG)
    assert treatment["n_fills"] == 3
    # capped reducing fill cannot flip through zero: the third fill is a
    # fresh entry from flat, so treatment sold-side fills are 2 (reducing
    # capped + entry) while inventory never exceeds the caps mid-bar.
    assert treatment["n_fills_sell_side"] == 2


def test_toxicity_kill_withdraws_both_arms():
    recs = _records(n=8, z_values=[0.0, 0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 0.0])
    trades = [_trade(BASE + 3 * BAR + 5000, "buy", 1.0, 0.011, opt="call")]
    tbb = _trades_by_bar({3: trades})
    for arm, cfg in ((CONTROL, e190.CONTROL_CONFIG), (TREATMENT, e190.TREATMENT_CONFIG)):
        out = e190._simulate190(recs, tbb, arm, cfg)
        assert out["n_fills"] == 0, arm
        assert out["n_kill_bars"] == 1, arm


def test_toxicity_kill_flattens_held_inventory_both_arms():
    recs = _records(n=8, z_values=[0.0, 0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 0.0])
    trades = [_trade(BASE + 2 * BAR + 5000, "sell", 1.0, 0.009, opt="put")]
    tbb = _trades_by_bar({2: trades})
    # Control holds inventory into the kill bar and flattens there.
    control = e190._simulate190(recs, tbb, CONTROL, e190.CONTROL_CONFIG)
    assert control["n_fills"] == 1
    assert control["n_inventory_flattens"] == 1
    assert control["n_kill_bars"] == 1
    # Treatment is already flat-by-construction (bar-end flatten on bar 2),
    # so the kill bar withdraws quotes with nothing left to flatten.
    treatment = e190._simulate190(recs, tbb, TREATMENT, e190.TREATMENT_CONFIG)
    assert treatment["n_fills"] == 1
    assert treatment["n_bar_end_flattens"] == 1
    assert treatment["n_inventory_flattens"] == 0
    assert treatment["n_kill_bars"] == 1


def test_gate_withdraws_quotes_both_arms():
    recs = _records(n=8, z_values=[0.0, 2.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    trades = [_trade(BASE + BAR + 5000, "buy", 1.0, 0.011, opt="call")]
    tbb = _trades_by_bar({1: trades})
    for arm, cfg in ((CONTROL, e190.CONTROL_CONFIG), (TREATMENT, e190.TREATMENT_CONFIG)):
        out = e190._simulate190(recs, tbb, arm, cfg)
        assert out["n_fills"] == 0, arm
        assert out["n_quote_withdrawn"] == 1, arm


def test_residual_decomposition_identity_both_arms():
    recs = _records(n=10, marks=[0.020, 0.024, 0.018, 0.026, 0.019, 0.022,
                                 0.021, 0.017, 0.023, 0.020], delta=0.6)
    trades = [
        _trade(BASE + 5000, "sell", 1.0, 0.009, opt="put"),
        _trade(BASE + BAR + 5000, "buy", 1.0, 0.011, opt="call"),
        _trade(BASE + 2 * BAR + 5000, "buy", 2.0, 0.011, opt="put"),
        _trade(BASE + 3 * BAR + 5000, "sell", 1.0, 0.009, opt="call"),
    ]
    tbb = _trades_by_bar({0: trades[0:1], 1: trades[1:2], 2: trades[2:3], 3: trades[3:4]})
    for arm, cfg in ((CONTROL, e190.CONTROL_CONFIG), (TREATMENT, e190.TREATMENT_CONFIG)):
        out = e190._simulate190(recs, tbb, arm, cfg)
        identity = (out["gross_spread_usd"] - out["hedge_fees_usd"]
                    - out["maker_fees_usd"] + out["residual_inventory_pnl_usd"])
        assert abs(out["net_pnl_usd"] - identity) < 1e-3, arm
        assert abs(out["spread_minus_fees_usd"]
                   - (out["gross_spread_usd"] - out["hedge_fees_usd"]
                      - out["maker_fees_usd"])) < 1e-6, arm
        assert set(out["markout_bps"]) == {"60", "300"}
        assert out["markout_n"]["300"] >= 1


def test_no_fill_no_residual():
    recs = _records(n=8)
    for arm, cfg in ((CONTROL, e190.CONTROL_CONFIG), (TREATMENT, e190.TREATMENT_CONFIG)):
        out = e190._simulate190(recs, {}, arm, cfg)
        assert out["n_fills"] == 0 and out["net_pnl_usd"] == 0.0
        assert out["residual_inventory_pnl_usd"] == 0.0
        assert out["n_bar_end_flattens"] == 0


def test_determinism():
    recs = _records(n=8, delta=0.3)
    trades = [_trade(BASE + 5000, "buy", 1.0, 0.011, opt="call"),
              _trade(BASE + 6000, "sell", 1.0, 0.009, opt="put")]
    tbb = _trades_by_bar({0: trades})
    a = e190._simulate190(recs, tbb, TREATMENT, e190.TREATMENT_CONFIG)
    b = e190._simulate190(copy.deepcopy(recs), copy.deepcopy(tbb),
                          TREATMENT, e190.TREATMENT_CONFIG)
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def test_stage2_capture_dir_refused(tmp_path):
    stage2 = tmp_path / "eval190cap"
    stage2.mkdir()
    try:
        e190.run_eval190(capture_dir=str(stage2), write=False)
    except ValueError as exc:
        assert "eval190cap" in str(exc)
    else:
        raise AssertionError("Stage-1 must refuse eval190cap* dirs")
    assert e190._is_stage2_capture_dir("data/raw/eval190cap2") is True
    assert e190._is_stage2_capture_dir("data/raw/eval189cap") is False


def test_run_eval190_no_write_shape(tmp_path):
    from datetime import datetime, timezone
    snapshots = []
    for i in range(6):
        bar_ms = BASE + i * BAR
        snapshots.append({"bar_ms": bar_ms, "spot": 100000.0, "quotes": [
            {"symbol": "BTC-31DEC26-100,000-C", "underlying": "BTC", "strike": 100000.0,
             "expiry": EXPIRY, "option_type": "call", "bid": 0.009, "ask": 0.011,
             "mark": 0.010, "contract_size": 1.0},
            {"symbol": "BTC-31DEC26-100,000-P", "underlying": "BTC", "strike": 100000.0,
             "expiry": EXPIRY, "option_type": "put", "bid": 0.009, "ask": 0.011,
             "mark": 0.010, "contract_size": 1.0},
        ]})
    candles = [{"ts": BASE + (i + 1) * BAR, "open": 100000.0, "high": 100000.0,
                "low": 100000.0, "close": 100000.0} for i in range(6)]
    cap = {"schema": "three_way_options_surface_orderflow_okx_perp_capture_v1",
           "underlying": "BTC", "venue": "deribit+okx",
           "window_start": "2026-11-01T00:00:00Z", "window_end": "2026-11-05T00:00:00Z",
           "surface": {"snapshots": snapshots},
           "option_trades": [_trade(BASE + 5000, "buy", 1.0, 0.011, opt="call")],
           "perp_candles": candles}
    # toxicity_per_bar needs perp/orderflow-ish fields; if the fixture lacks
    # them the sealed builder yields no states -- shape assertions still hold
    # for the report envelope.
    p = tmp_path / "three_way_BTC_test.json"
    p.write_text(json.dumps(cap))
    report = e190.run_eval190(capture_dir=str(tmp_path), write=False)
    assert report["replay_id"] == "EVAL_190_STAGE1_REPLAY"
    assert report["report_id"] == "EVAL_190_STAGE1_REPLAY"
    assert report["is_verdict_rung"] is False
    assert report["arms"] == list(e190.ARMS)
    assert report["target_component"] == "residual_inventory_adverse_selection_pnl_e188"
    assert "treatment_inventory_neutral_maker" in report["config_frozen"]
    assert "verdict" not in report
    md = e190._build_stage1_md(report)
    assert "EVAL-190" in md
    _ = datetime.now(timezone.utc)

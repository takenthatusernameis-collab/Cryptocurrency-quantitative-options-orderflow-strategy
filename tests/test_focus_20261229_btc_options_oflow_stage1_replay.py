"""Unit tests for the FOCUS-20261229 BTC options order-flow Stage-1 replay.

Deterministic in-memory fixtures only. No real data, network, or
research_state writes. The tests cover the frozen config, purged/embargoed
split boundaries, bootstrap/permutation determinism, label construction,
endpoint computation to rounding, the Stage-1 Stage-2 directory refusal, and
the absence of any verdict emission.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.focus_20261229_btc_options_oflow_stage1_replay as f  # noqa: E402

T0 = 1794800100000  # multiple of BAR_MS so every 300s bucket aligns
BAR_MS = 300_000
SPOT = 100_000.0
EXPIRY = "2027-01-31T00:00:00Z"


def _capture(n_bars: int = 40, iv_step: float = 0.001) -> dict:
    candles = []
    trades = []
    okx = []
    for i in range(n_bars):
        bar_end = T0 + (i + 1) * BAR_MS
        close = SPOT * (1.0 + 0.001 * i)
        candles.append({"ts": bar_end - BAR_MS + 1, "open": close, "high": close,
                        "low": close, "close": close})
        ts = bar_end - 1_000
        trades.append({
            "ts": ts, "instrument": f"BTC-{EXPIRY}-{int(SPOT):,d}-CALL",
            "direction": "buy", "amount": 1.0, "price": 0.01,
            "index_price": SPOT, "iv": 0.5 + iv_step * i,
            "option_type": "call", "strike": SPOT, "expiry": EXPIRY,
        })
        okx.append({"ts": ts, "px": SPOT, "sz": 1.0, "side": "buy",
                    "instrument": "BTC-PERPETUAL", "trade_id": str(i)})
    return {
        "schema": "three_way_options_surface_orderflow_okx_perp_capture",
        "underlying": "BTC",
        "venue": "deribit+okx",
        "window_start": "2026-11-20T00:00:00Z",
        "window_end": "2026-11-20T00:00:00Z",
        "perp_candles": candles,
        "option_trades": trades,
        "okx_perp_trades": okx,
    }


def test_frozen_config_matches_preregistration():
    assert f.BAR_SECONDS == 300.0
    assert f.EVAL_HALF == 0.5
    assert f.ZWINDOW == 20
    assert f.PERMUTATION_SEED == 20261126
    assert f.PERMUTATION_REPS == 2000
    assert f.BOOTSTRAP_REPS == 2000
    assert f.BOOTSTRAP_BLOCK == 5
    assert f.MIN_EVALUATION_BARS == 200
    assert f.PURGE_EMBARGO_SECONDS == 900.0
    assert f.PURGE_BARS == 3
    assert f.FEATURES == ("ofi", "toxicity_z", "trade_size_sign", "cross_venue_basis")
    assert f.LABELS == (
        "fwd_300s_atm_iv_change",
        "fwd_900s_rv_change",
        "fwd_900s_hedging_demand_proxy",
    )
    assert f.UNDERLYING == "BTC"


def test_purged_splits_keep_purge_gaps_and_no_overlap():
    splits = f._purged_splits(1000)
    train_start, train_stop = splits["train"]
    valid_start, valid_stop = splits["valid"]
    test_start, test_stop = splits["test"]
    assert train_start == 0
    assert train_stop == 500 - f.PURGE_BARS
    assert valid_start == 500 + f.PURGE_BARS
    assert valid_stop == 750 - f.PURGE_BARS
    assert test_start == 750 + f.PURGE_BARS
    assert test_stop == 1000
    assert train_stop <= valid_start <= valid_stop <= test_start
    assert valid_start - train_stop >= f.PURGE_BARS
    assert test_start - valid_stop >= f.PURGE_BARS


def test_block_bootstrap_is_deterministic_for_frozen_seed():
    xs = [float(i) for i in range(300)]
    ys = [2.0 * i + 1.0 for i in range(300)]
    rx, ry = f._rank(xs), f._rank(ys)
    first = f._block_bootstrap_ic(rx, ry, seed=f.PERMUTATION_SEED)
    second = f._block_bootstrap_ic(rx, ry, seed=f.PERMUTATION_SEED)
    assert first["ic"] == second["ic"] == 1.0
    assert first["ci_low"] == second["ci_low"] == 1.0
    assert first["ci_high"] == second["ci_high"] == 1.0
    assert first["reps"] == f.BOOTSTRAP_REPS


def test_block_permutation_p_is_one_sided_and_small_for_monotonic():
    xs = [float(i) for i in range(300)]
    ys = [2.0 * i + 1.0 for i in range(300)]
    rx, ry = f._rank(xs), f._rank(ys)
    result = f._block_permutation_p(rx, ry, seed=f.PERMUTATION_SEED)
    assert result["ic"] == 1.0
    assert 0.0 < result["p_one_sided"] < 0.05
    assert result["reps"] == f.PERMUTATION_REPS


def test_endpoint_computation_to_rounding():
    xs = [float(i) for i in range(300)]
    ys = [2.0 * i + 1.0 for i in range(300)]
    rows = [{"ofi": xs[i], "fwd_300s_atm_iv_change": ys[i]} for i in range(300)]
    splits = {"train": (0, 0), "valid": (0, 0), "test": (0, 300)}
    result = f._endpoint_diagnostics(
        rows, feature="ofi", label="fwd_300s_atm_iv_change", splits=splits
    )
    assert result["n"] == 300
    assert round(result["ic"], 12) == 1.0
    assert result["bootstrap_ci"][0] == 1.0
    assert result["bootstrap_ci"][1] == 1.0
    assert result["p_one_sided"] < 0.05


def test_label_construction_uses_next_bar_iv_and_900s_lookahead():
    capture = _capture(n_bars=40)
    panel = f._build_panel(capture)
    rows = panel["rows"]
    assert panel["n_bars"] == 40
    # Every bar has exactly one ATM option trade with a known IV.
    for i, row in enumerate(rows[:-1]):
        expected = 0.001
        assert abs(row["fwd_300s_atm_iv_change"] - expected) < 1e-12
    # The 900s label is three 300s bars ahead, not one.
    for i, row in enumerate(rows[:-3]):
        if row["rv900"] is None:
            assert row["fwd_900s_rv_change"] is None
        else:
            assert row["fwd_900s_rv_change"] is not None
        assert row["fwd_900s_hedging_demand_proxy"] is not None
    assert rows[-1]["fwd_900s_rv_change"] is None
    assert rows[-1]["fwd_900s_hedging_demand_proxy"] is None


def test_stage1_refuses_non_fixture_and_stage2_dirs():
    for bad in ("data/raw/eval190cap3", "data/raw/eval186cap", "/tmp/fresh_stage2"):
        try:
            f._resolve_capture_paths([bad])
        except ValueError as exc:
            assert "sealed fixtures only" in str(exc)
        else:
            raise AssertionError(f"expected refusal for {bad!r}")


def test_report_and_markdown_emit_no_verdict():
    report = {
        "report_id": f.REPORT_ID,
        "generated_at": "2026-12-29T04:00:00Z",
        "is_verdict_rung": False,
        "n_captures": 0,
        "n_powered_captures": 0,
        "powered": False,
        "underpowered": True,
        "pooled_primary_median_ic": 0.0,
        "pooled_endpoint_medians": {},
        "captures": [],
        "errors": [],
        "note": "Stage-1 diagnostics only.",
    }
    md = f._build_md(report)
    assert report["is_verdict_rung"] is False
    assert "GO CONFIRMED" not in md
    assert "NO-GO CONFIRMED" not in md
    assert "FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1_REPLAY" in md
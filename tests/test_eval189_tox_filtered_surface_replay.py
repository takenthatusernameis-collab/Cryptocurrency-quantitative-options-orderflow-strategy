"""Unit tests for the EVAL-189 toxicity-filtered surface-taker replay.

Pure-function tests only: the toxicity entry filter (causal bar-end
alignment, gate/kill zeroing, missing-evidence conservatism), arm-return
stats, and the frozen preregistered configuration. No real captures,
network, or research_state writes.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.eval189_tox_filtered_surface_replay as replay  # noqa: E402

BAR_MS = replay.BAR_MS


def _states(n=4):
    return [
        {"bar_ms": i * BAR_MS, "side": 1, "exposure": 1.5,
         "spot": 100.0 + i, "straddle_mark": 2.0, "straddle_delta": 0.1,
         "spread_usd": 0.05}
        for i in range(n)
    ]


def test_frozen_config():
    cfg = replay.CONFIG
    assert cfg["surface_signal"] == "skew"
    assert cfg["bar_seconds"] == 300.0
    assert cfg["z_gate"] == 1.5
    assert cfg["z_kill"] == 3.0
    assert cfg["hedge_fee_bps"] == 5.0
    assert cfg["eval_half"] == 0.5
    assert cfg["min_pooled_eval_bars"] == 790
    assert replay.ARMS == ("unconditional", "filtered")


def test_apply_filter_zeroes_at_and_above_gate():
    states = _states(4)
    tox = {BAR_MS: 0.0, 2 * BAR_MS: 1.5, 3 * BAR_MS: 2.9, 4 * BAR_MS: 3.0}
    out, stats = replay.apply_toxicity_filter(states, tox)
    assert [s["side"] for s in out] == [1, 0, 0, 0]
    assert out[0]["exposure"] == 1.5
    assert stats["n_gated_off"] == 3
    assert stats["n_kill_zone"] == 1
    assert stats["n_missing_tox"] == 0


def test_apply_filter_missing_tox_is_conservative_off():
    states = _states(2)
    out, stats = replay.apply_toxicity_filter(states, {BAR_MS: -1.0})
    assert out[0]["side"] == 1
    assert out[1]["side"] == 0 and out[1]["exposure"] == 0.0
    assert stats["n_missing_tox"] == 1
    assert stats["n_gated_off"] == 1


def test_apply_filter_does_not_mutate_inputs():
    states = _states(2)
    replay.apply_toxicity_filter(states, {BAR_MS: 9.0, 2 * BAR_MS: 9.0})
    assert all(s["side"] == 1 and s["exposure"] == 1.5 for s in states)


def test_apply_filter_below_gate_keeps_position():
    states = _states(1)
    out, stats = replay.apply_toxicity_filter(states, {BAR_MS: 1.49})
    assert out[0]["side"] == 1 and stats["n_gated_off"] == 0


def test_arm_from_returns_eval_slice_and_counts():
    rets = [0.001] * 6 + [-0.001, 0.0, 0.002, 0.0]
    arm = replay._arm_from_returns(rets, 6)
    assert arm["n_returns"] == 10
    assert arm["n_eval_returns"] == 4
    assert arm["n_fills"] == 2
    assert arm["n_nonzero_positions"] == 2
    assert arm["eval_returns"] == rets[6:]
    assert arm["net_sharpe"] > 0


def test_arm_from_returns_empty_eval():
    arm = replay._arm_from_returns([0.001, 0.002], 2)
    assert arm["n_eval_returns"] == 0
    assert arm["net_sharpe"] == 0.0
    assert arm["n_fills"] == 0


def test_prereg_document_shape_and_frozen_note():
    doc = replay.build_prereg_document()
    assert doc["prereg_id"] == replay.PREREG_ID
    assert "verdict" not in doc
    assert doc["config"]["surface_signal"] == "skew"
    assert doc["config"]["z_gate"] == 1.5
    assert "2026-12-10T10:57:14Z" in doc["go_bar_stage2"]
    assert "EVAL-188" in doc["hypothesis"]


def test_prereg_md_mentions_go_bar():
    doc = replay.build_prereg_document()
    md = replay._build_prereg_md(doc)
    assert "EVAL-189" in md
    assert "Stage-2 GO bar" in md
    assert "skew" in md

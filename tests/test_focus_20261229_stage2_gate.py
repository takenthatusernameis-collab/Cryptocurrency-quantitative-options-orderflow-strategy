"""Contract tests for the FOCUS-20261229 BTC order-flow Stage-2 gate/engine.

No market data is used: these tests cover frozen constants, window
disjointness/floor logic, phase decisions, seal detection, and the acquisition
command. The statistical verdict path is exercised only against real captures
by the frozen gate; synthetic rows are never used for a verdict.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.focus_20261229_btc_options_oflow_stage2_gate as gate  # noqa: E402
import scripts.focus_20261229_btc_options_oflow_stage2_runner as runner  # noqa: E402


def _payload(window_start: str, window_end: str, underlying: str = "BTC") -> dict:
    return {
        "underlying": underlying,
        "window_start": window_start,
        "window_end": window_end,
        "option_trades": [{"ts": 0, "amount": 1, "index_price": 100000.0,
                           "direction": "buy", "iv": 0.5, "strike": 100000.0,
                           "expiry": "2027-01-01T00:00:00Z"}],
    }


def test_earliest_trailing_window_end_is_frozen():
    assert gate.earliest_trailing_window_end() == "2027-01-02T03:24:07Z"
    assert runner.EARLIEST_TRAILING_WINDOW_END == "2027-01-02T03:24:07Z"


def test_frozen_window_is_forward_and_disjoint():
    assert gate.window_forward_disjoint_ok(
        ["2026-12-29T10:36:07Z", "2027-01-02T03:24:07Z"]) is True


def test_window_overlapping_sealed_is_rejected():
    # Overlaps eval190cap2 (ends 2026-12-29T01:30:17Z).
    assert gate.window_forward_disjoint_ok(
        ["2026-12-29T00:00:00Z", "2027-01-02T00:00:00Z"]) is False


def test_window_before_floor_is_rejected():
    assert gate.window_forward_disjoint_ok(
        ["2026-12-14T00:00:00Z", "2026-12-18T00:00:00Z"]) is False


def test_window_short_span_is_rejected():
    ok, reason = runner.validate_fresh_capture(
        _payload("2026-12-29T10:36:07Z", "2026-12-30T10:36:07Z"))
    assert not ok and "span_lt" in reason


def test_validate_fresh_capture_accepts_frozen_window():
    ok, reason = runner.validate_fresh_capture(
        _payload("2026-12-29T10:36:07Z", "2027-01-02T03:24:07Z"))
    assert ok, reason


def test_validate_fresh_capture_rejects_wrong_underlying():
    ok, reason = runner.validate_fresh_capture(
        _payload("2026-12-29T10:36:07Z", "2027-01-02T03:24:07Z", "ETH"))
    assert not ok and "underlying_mismatch" in reason


def test_validate_fresh_capture_rejects_short_span():
    ok, reason = runner.validate_fresh_capture(
        _payload("2026-12-29T10:36:07Z", "2026-12-30T10:36:07Z"))
    assert not ok and "span_lt" in reason


def test_validate_fresh_capture_rejects_disjoint_violation():
    ok, reason = runner.validate_fresh_capture(
        _payload("2026-12-29T00:00:00Z", "2027-01-02T00:00:00Z"))
    assert not ok and "window_not_strictly_forward_or_not_disjoint" in reason


def test_decide_phase_matrix():
    assert gate.decide_phase(sealed=True, capture_present=False,
                            capture_eligible_ok=False, runner_green=False,
                            eligible_now=False) == "SEALED"
    assert gate.decide_phase(sealed=False, capture_present=False,
                            capture_eligible_ok=False, runner_green=False,
                            eligible_now=False) == "WAIT_CAPTURE"
    assert gate.decide_phase(sealed=False, capture_present=False,
                            capture_eligible_ok=False, runner_green=False,
                            eligible_now=True) == "DUE"
    assert gate.decide_phase(sealed=False, capture_present=True,
                            capture_eligible_ok=False, runner_green=False,
                            eligible_now=False) == "WAIT_CAPTURE"
    assert gate.decide_phase(sealed=False, capture_present=True,
                            capture_eligible_ok=False, runner_green=False,
                            eligible_now=True) == "DUE"
    assert gate.decide_phase(sealed=False, capture_present=True,
                            capture_eligible_ok=True, runner_green=False,
                            eligible_now=True) == "WAIT_RUNNER"
    assert gate.decide_phase(sealed=False, capture_present=True,
                            capture_eligible_ok=True, runner_green=True,
                            eligible_now=True) == "DUE"


def test_acquisition_command_uses_frozen_btc_flags(tmp_path):
    cmd = gate.acquisition_command(tmp_path, end_iso="2027-01-02T03:24:07Z")
    assert "--underlying" in cmd and "BTC" in cmd
    assert "--days" in cmd and "3.7" in cmd
    assert "--end" in cmd and "2027-01-02T03:24:07Z" in cmd
    assert "--max-per-expiry" in cmd and "60" in cmd
    assert "--out-dir" in cmd and str(tmp_path) in cmd
    assert "--seal" in cmd


def test_detect_seal_terminal_vs_blocked(tmp_path):
    rs = tmp_path / "research_state"
    rs.mkdir()
    floor = gate.task_floor_stamp(gate.TASK_ID)
    assert floor == "20261229T032407Z"
    # No artifacts yet.
    assert gate.detect_seal(rs, task_id=gate.TASK_ID)["sealed"] is False

    combined = rs / f"FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE2_COMBINED_20261229T040000Z.json"
    combined.write_text(json.dumps({"verdict": "GO CONFIRMED"}))
    assert gate.detect_seal(rs, task_id=gate.TASK_ID)["sealed"] is True

    blocked = rs / "FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE2_BLOCKED_20261229T041000Z.json"
    blocked.write_text(json.dumps({"verdict": "BLOCKED"}))
    detected = gate.detect_seal(rs, task_id=gate.TASK_ID)
    assert detected["sealed"] is True
    assert len(detected["blocked_artifacts"]) == 1


def test_detect_seal_ignores_pre_floor_artifacts(tmp_path):
    rs = tmp_path / "research_state"
    rs.mkdir()
    stale = rs / "FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE2_COMBINED_20261229T010000Z.json"
    stale.write_text(json.dumps({"verdict": "GO CONFIRMED"}))
    assert gate.detect_seal(rs, task_id=gate.TASK_ID)["sealed"] is False


def test_execute_phaseb_missing_capture_waits_before_earliest(tmp_path, monkeypatch):
    monkeypatch.setattr(gate, "EARLIEST_TRAILING_WINDOW_END", "2099-01-01T00:00:00Z")
    result = gate.execute_phaseb(
        capture_dir=tmp_path / "empty",
        research_state_dir=tmp_path / "research_state")
    assert result["exit_code"] == gate.EXIT_WAIT_CAPTURE
    assert result["eligible_now"] is False


def test_execute_phaseb_missing_capture_due_after_earliest(tmp_path, monkeypatch):
    monkeypatch.setattr(gate, "EARLIEST_TRAILING_WINDOW_END", "2000-01-01T00:00:00Z")
    result = gate.execute_phaseb(
        capture_dir=tmp_path / "empty",
        research_state_dir=tmp_path / "research_state")
    assert result["exit_code"] == gate.EXIT_DUE
    assert result["eligible_now"] is True


def test_execute_phaseb_pre_earliest_invalid_capture_waits(tmp_path, monkeypatch):
    monkeypatch.setattr(gate, "EARLIEST_TRAILING_WINDOW_END", "2099-01-01T00:00:00Z")
    capture = tmp_path / "cap"
    capture.mkdir()
    (capture / "three_way_BTC_bad.json").write_text(json.dumps(
        _payload("2026-12-29T10:36:07Z", "2026-12-30T10:36:07Z")))
    result = gate.execute_phaseb(
        capture_dir=capture, research_state_dir=tmp_path / "research_state")
    assert result["exit_code"] == gate.EXIT_WAIT_CAPTURE
    assert result["reason"] == "capture_not_yet_eligible"
    assert not (tmp_path / "research_state").exists()


def test_runner_refuses_stage2_without_allow_flag(tmp_path):
    capture = tmp_path / "eval190focuscap"
    capture.mkdir()
    (capture / "three_way_BTC_20270102T032407Z.json").write_text(
        json.dumps(_payload("2026-12-29T10:36:07Z", "2027-01-02T03:24:07Z")))
    report = runner.evaluate_stage2(
        sorted(capture.glob("three_way_BTC_*.json")), allow_stage2_capture_dir=False)
    assert report["verdict"] == "BLOCKED"
    assert report["terminal"] is False
    assert any("allow flag" in e for e in report["errors"])
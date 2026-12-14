"""Unit tests for the EVAL-190 Stage-2 phase-B gate.

Deterministic synthetic reports only (mirroring the EVAL-189 gate tests).
No real data, network, or research_state writes are used.
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.eval190_phaseb_gate as gate  # noqa: E402

FORWARD = ["2026-12-19T00:00:00Z", "2026-12-22T18:00:00Z"]
TREATMENT = "treatment_inventory_neutral_maker"
CONTROL = "control_e188_gated_replica"


def _rets(n, up=0.001, down=-0.0002):
    return [down if i % 10 == 9 else up for i in range(n)]


def _capture(und, *, sharpe=1.2, fills=50, floor_ok=True, window=None,
             treatment=None, control=None, residual=10.0, p=0.001, n=400):
    treatment = treatment if treatment is not None else _rets(n)
    control = control if control is not None else [r - 0.0002 for r in treatment]
    return {
        "capture": f"data/raw/eval190cap/three_way_{und}_x.json",
        "underlying": und,
        "window": window if window is not None else list(FORWARD),
        "floor": {"ok": floor_ok, "checks": {}},
        "arms": {
            TREATMENT: {"net_sharpe": sharpe, "n_fills": fills,
                        "residual_inventory_pnl_usd": residual,
                        "eval_returns": treatment},
            CONTROL: {"net_sharpe": 0.1, "n_fills": fills,
                      "residual_inventory_pnl_usd": -100.0,
                      "eval_returns": control},
        },
        "comparison": {
            "paired_permutation_treatment_vs_control": {"p_value": p, "reps": 100},
        },
    }


def _report(captures):
    return {
        "replay_id": "EVAL_190_STAGE1_REPLAY",
        "config_frozen": {TREATMENT: {"permutation_seed": 7, "permutation_reps": 100,
                                      "bootstrap_reps": 100, "bootstrap_block": 5}},
        "n_captures": len(captures),
        "captures": captures,
        "pooled": {},
        "stage2_config_frozen": {},
        "capture_dir": "data/raw/eval190cap",
    }


def test_frozen_constants():
    assert gate.MIN_POOLED_EVAL_BARS == 790
    assert gate.MIN_TREATMENT_FILLS_PER_UNDERLYING == 30
    assert gate.MAX_FRACTIONAL_DRAWDOWN == 0.20
    assert gate.task_floor_stamp() == "20261214T175919Z"
    assert gate.FORWARD_FLOOR_START == "2026-12-14T17:57:42Z"
    assert gate.ACQUIRE_MAX_PER_EXPIRY == 60
    assert gate.EARLIEST_TRAILING_WINDOW_END == "2026-12-18T17:59:19Z"
    # EVAL-189 sealed window is in the disjointness set.
    assert ("2026-12-11T00:15:14Z", "2026-12-14T17:03:14Z") in gate.SEALED_WINDOWS


def test_detect_seal_floor(tmp_path):
    assert gate.detect_seal(tmp_path)["sealed"] is False
    old = tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261214T175800Z.json"
    old.write_text("{}")
    assert gate.detect_seal(tmp_path)["sealed"] is False
    new = tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261219T000000Z.json"
    new.write_text("{}")
    res = gate.detect_seal(tmp_path)
    assert res["sealed"] is True
    assert res["artifacts"][0]["kind"] == "COMBINED"


def test_detect_seal_blocked_is_nonterminal(tmp_path):
    blocked = tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261219T000000Z.json"
    blocked.write_text(json.dumps({"verdict": "BLOCKED"}))
    res = gate.detect_seal(tmp_path)
    assert res["sealed"] is False
    assert len(res["blocked_artifacts"]) == 1
    terminal = tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261220T000000Z.json"
    terminal.write_text(json.dumps({"verdict": "NO-GO CONFIRMED (PASS)"}))
    res2 = gate.detect_seal(tmp_path)
    assert res2["sealed"] is True


def test_capture_inventory(tmp_path):
    assert gate.capture_inventory(tmp_path)["present"] is False
    (tmp_path / "three_way_BTC_a.json").write_text("{}")
    assert gate.capture_inventory(tmp_path)["present"] is False
    (tmp_path / "three_way_ETH_a.json").write_text("{}")
    inv = gate.capture_inventory(tmp_path)
    assert inv["present"] is True
    assert inv["btc"] == ["three_way_BTC_a.json"]


def test_window_forward_disjoint():
    assert gate.window_forward_disjoint_ok(FORWARD) is True
    # EVAL-189 sealed window is never disjoint-ok.
    assert gate.window_forward_disjoint_ok(
        ["2026-12-11T00:15:14Z", "2026-12-14T17:03:14Z"]) is False
    # Start must be strictly after the seal floor.
    assert gate.window_forward_disjoint_ok(
        ["2026-12-14T17:57:42Z", "2026-12-18T17:57:42Z"]) is False
    assert gate.window_forward_disjoint_ok(
        ["2026-12-14T17:59:19Z", "2026-12-18T17:59:19Z"]) is True
    assert gate.window_forward_disjoint_ok(
        ["2026-12-15T00:00:00Z", "2026-12-14T00:00:00Z"]) is False
    assert gate.window_forward_disjoint_ok(["garbage", None]) is False
    assert gate.window_forward_disjoint_ok(None) is False


def test_fractional_max_drawdown():
    assert gate.fractional_max_drawdown([0.1, -0.05, 0.02, -0.2]) == 0.23
    assert gate.fractional_max_drawdown([]) == 0.0


def test_bh_any_reject():
    assert gate.bh_any_reject([0.001, 0.5]) is True
    assert gate.bh_any_reject([0.2, 0.5]) is False
    assert gate.bh_any_reject([]) is False


def test_decide_phase():
    assert gate.decide_phase(sealed=True, capture_present=False, runner_green=False) == "SEALED"
    assert gate.decide_phase(sealed=False, capture_present=False, runner_green=True) == "WAIT_CAPTURE"
    assert gate.decide_phase(sealed=False, capture_present=True, runner_green=False) == "WAIT_RUNNER"
    assert gate.decide_phase(sealed=False, capture_present=True, runner_green=True) == "DUE"


def test_acquisition_command():
    cmd = gate.acquisition_command(end_iso="2026-12-19T00:00:00Z")
    assert "scripts/eval60_acquire_three_way.py" in cmd
    assert cmd[cmd.index("--days") + 1] == "3.7"
    assert cmd[cmd.index("--end") + 1] == "2026-12-19T00:00:00Z"
    assert gate.ACQUIRE_MAX_PER_EXPIRY == 60
    assert cmd[cmd.index("--max-per-expiry") + 1] == "60"
    assert cmd[cmd.index("--out-dir") + 1].endswith("data/raw/eval190cap")
    assert "--seal" in cmd


def test_earliest_trailing_window_end():
    assert gate.earliest_trailing_window_end() == "2026-12-18T17:59:19Z"
    assert gate.EARLIEST_TRAILING_WINDOW_END == gate.earliest_trailing_window_end()


def test_acquisition_command_default_end_never_before_earliest(monkeypatch):
    monkeypatch.setattr(gate, "_utc_now_iso", lambda: "2026-12-15T00:00:00Z")
    cmd = gate.acquisition_command()
    assert cmd[cmd.index("--end") + 1] == "2026-12-18T17:59:19Z"
    monkeypatch.setattr(gate, "_utc_now_iso", lambda: "2026-12-20T00:00:00Z")
    cmd = gate.acquisition_command()
    assert cmd[cmd.index("--end") + 1] == "2026-12-20T00:00:00Z"


def test_readiness_evidence_earliest_fields(tmp_path, monkeypatch):
    monkeypatch.setattr(gate, "_utc_now_iso", lambda: "2026-12-15T00:00:00Z")
    ev = gate._readiness_evidence(tmp_path, capture_dir=tmp_path / "eval190cap")
    assert ev["earliest_trailing_window_end"] == "2026-12-18T17:59:19Z"
    assert ev["acquisition_not_before"] == "2026-12-18T17:59:19Z"
    assert ev["acquisition_window_eligible_now"] is False
    monkeypatch.setattr(gate, "_utc_now_iso", lambda: "2026-12-19T00:00:00Z")
    ev = gate._readiness_evidence(tmp_path, capture_dir=tmp_path / "eval190cap")
    assert ev["acquisition_window_eligible_now"] is True


def test_compute_verdict_go():
    report = _report([_capture("BTC"), _capture("ETH")])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "GO CONFIRMED"
    checks = out["checks"]
    assert checks["floor_ok"] and checks["forward_disjoint_ok"] and checks["power_ok"]
    assert checks["pooled_eval_bars"] == 800
    assert checks["sharpe_all_positive"] and checks["residual_nonnegative_pooled"]
    assert checks["drawdown_ok"] and checks["permutation_ok"] and checks["bootstrap_ok"]
    assert checks["bh_fdr_any_reject_alpha_0.1"] is True


def test_compute_verdict_no_go_on_negative_residual():
    report = _report([_capture("BTC", residual=-500.0), _capture("ETH", residual=-500.0)])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "NO-GO CONFIRMED (PASS)"
    assert out["checks"]["residual_nonnegative_pooled"] is False
    assert out["checks"]["power_ok"] is True


def test_compute_verdict_no_go_when_sharpe_fails():
    treatment = _rets(400, up=-0.001, down=0.0002)
    control = [r + 0.0002 for r in treatment]
    report = _report([
        _capture("BTC", sharpe=-1.0, treatment=treatment, control=control, p=0.9),
        _capture("ETH", sharpe=-1.0, treatment=treatment, control=control, p=0.9),
    ])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "NO-GO CONFIRMED (PASS)"


def test_compute_verdict_blocked_on_fills_power():
    report = _report([_capture("BTC", fills=29), _capture("ETH", fills=50)])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "BLOCKED"
    assert out["checks"]["power_ok"] is False
    assert out["checks"]["treatment_fills_power_ok"] is False


def test_compute_verdict_blocked_on_floor_fail():
    report = _report([_capture("BTC", floor_ok=False), _capture("ETH")])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "BLOCKED"
    assert out["checks"]["floor_ok"] is False


def test_compute_verdict_blocked_on_disjoint_and_power():
    stale = ["2026-12-11T00:15:14Z", "2026-12-14T17:03:14Z"]
    report = _report([_capture("BTC", window=stale), _capture("ETH")])
    assert gate.compute_verdict(report)["verdict"] == "BLOCKED"
    short = _report([_capture("BTC", treatment=_rets(10), control=_rets(10)),
                     _capture("ETH", treatment=_rets(10), control=_rets(10))])
    out = gate.compute_verdict(short)
    assert out["verdict"] == "BLOCKED"
    assert out["checks"]["power_ok"] is False


def test_compute_verdict_blocked_on_missing_underlying():
    report = _report([_capture("BTC")])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "BLOCKED"
    assert out["checks"]["underlyings_present"] is False


def test_build_combined_document_shape():
    doc = gate.build_combined_document(_report([_capture("BTC"), _capture("ETH")]))
    assert doc["report_id"] == gate.REPORT_ID
    assert doc["is_verdict_rung"] is True
    assert doc["verdict"] == "GO CONFIRMED"
    md = gate._build_combined_md(doc)
    assert "GO CONFIRMED" in md and "EVAL-190" in md


def test_execute_phaseb_seals_synthetic(tmp_path, monkeypatch):
    capdir = tmp_path / "eval190cap"
    capdir.mkdir()
    (capdir / "three_way_BTC_a.json").write_text("{}")
    (capdir / "three_way_ETH_a.json").write_text("{}")
    sealed_docs = []
    monkeypatch.setattr(gate._load_e190(), "run_eval190",
                        lambda **kw: _report([_capture("BTC"), _capture("ETH")]))
    monkeypatch.setattr(gate, "_seal_document",
                        lambda doc: sealed_docs.append(doc) or {"json": "fake"})
    res = gate.execute_phaseb(capture_dir=capdir, check_seal_gate=False)
    assert res["ok"] is True
    assert sealed_docs and sealed_docs[0]["verdict"] == "GO CONFIRMED"


def test_execute_phaseb_missing_capture(tmp_path):
    res = gate.execute_phaseb(capture_dir=tmp_path / "nope", check_seal_gate=False)
    assert res["ok"] is False
    assert res["step"] == "capture"


def test_main_wait_capture(tmp_path, capsys):
    rc = gate.main(["--capture-dir", str(tmp_path / "eval190cap"),
                    "--research-state-dir", str(tmp_path)])
    assert rc == gate.EXIT_WAIT_CAPTURE
    payload = json.loads(capsys.readouterr().out)
    assert payload["phase"] == "WAIT_CAPTURE"
    assert "eval190cap" in payload["readiness"]["acquisition_command"][-2]
    assert payload["readiness"]["acquire_max_per_expiry"] == 60
    assert payload["readiness"]["earliest_trailing_window_end"] == "2026-12-18T17:59:19Z"

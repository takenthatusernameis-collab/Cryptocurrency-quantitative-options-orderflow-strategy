"""Unit tests for the EVAL-188 Stage-2 phase-B gate.

Deterministic synthetic reports only. No real data, network, or
research_state writes are used by these tests (seal/check helpers are
monkeypatched to in-memory captures).
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import scripts.eval188_phaseb_gate as gate  # noqa: E402

FORWARD = ["2026-12-06T00:00:00Z", "2026-12-09T18:00:00Z"]


def _rets(n, up=0.001, down=-0.0002):
    return [down if i % 10 == 9 else up for i in range(n)]


def _capture(und, *, sharpe=1.2, fills=50, floor_ok=True, window=None,
             gated=None, ungated=None, p=0.001, n=400):
    gated = gated if gated is not None else _rets(n)
    ungated = ungated if ungated is not None else [r - 0.0002 for r in gated]
    return {
        "capture": f"data/raw/eval188cap/three_way_{und}_x.json",
        "underlying": und,
        "window": window if window is not None else list(FORWARD),
        "floor": {"ok": floor_ok, "checks": {}},
        "arms": {
            "gated": {"net_sharpe": sharpe, "n_fills": fills,
                      "eval_returns": gated},
            "ungated": {"net_sharpe": 0.1, "n_fills": fills,
                        "eval_returns": ungated},
            "taker_baseline": {"net_sharpe": -0.5, "n_fills": 10,
                               "eval_returns": []},
        },
        "comparison": {
            "paired_permutation_gated_vs_ungated": {"p_value": p, "reps": 100},
        },
    }


def _report(captures):
    return {
        "report_id": "EVAL_188_TOX_GATED_LIQUIDITY_STAGE1",
        "config": {"permutation_seed": 7, "permutation_reps": 100,
                   "bootstrap_reps": 100, "bootstrap_block": 5},
        "n_captures": len(captures),
        "captures": captures,
        "pooled": {"mean_gated_sharpe": 1.2, "mean_ungated_sharpe": 0.1},
        "stage2_config_frozen": {},
        "capture_dir": "data/raw/eval188cap",
    }


def test_frozen_constants():
    assert gate.MIN_POOLED_EVAL_BARS == 790
    assert gate.MAX_FRACTIONAL_DRAWDOWN == 0.20
    assert gate.task_floor_stamp() == "20261209T233551Z"
    assert gate.FORWARD_FLOOR_START == "2026-11-25T23:34:43Z"


def test_detect_seal_floor(tmp_path):
    assert gate.detect_seal(tmp_path)["sealed"] is False
    old = tmp_path / "EVAL_188_TOX_GATED_LIQUIDITY_COMBINED_20260101T000000Z.json"
    old.write_text("{}")
    assert gate.detect_seal(tmp_path)["sealed"] is False
    new = tmp_path / "EVAL_188_TOX_GATED_LIQUIDITY_COMBINED_20261210T000000Z.json"
    new.write_text("{}")
    res = gate.detect_seal(tmp_path)
    assert res["sealed"] is True
    assert res["artifacts"][0]["kind"] == "COMBINED"


def test_detect_seal_blocked_is_nonterminal(tmp_path):
    blocked = tmp_path / "EVAL_188_TOX_GATED_LIQUIDITY_COMBINED_20261210T000000Z.json"
    blocked.write_text(json.dumps({"verdict": "BLOCKED"}))
    res = gate.detect_seal(tmp_path)
    assert res["sealed"] is False
    assert len(res["blocked_artifacts"]) == 1
    assert res["blocked_artifacts"][0]["verdict"] == "BLOCKED"
    terminal = tmp_path / "EVAL_188_TOX_GATED_LIQUIDITY_COMBINED_20261211T000000Z.json"
    terminal.write_text(json.dumps({"verdict": "NO-GO CONFIRMED (PASS)"}))
    res2 = gate.detect_seal(tmp_path)
    assert res2["sealed"] is True
    assert res2["artifacts"][0]["verdict"] == "NO-GO CONFIRMED (PASS)"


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
    # Disjointness is vs SEALED_WINDOWS + forward floor only: the BLOCKED
    # eval188cap attempt window is not sealed, so a trailing retry window
    # overlapping it is still disjoint-ok (no forced multi-day idle wait).
    assert gate.window_forward_disjoint_ok(
        ["2026-12-06T15:53:08Z", "2026-12-10T08:41:08Z"]) is True
    assert gate.window_forward_disjoint_ok(
        ["2026-11-25T23:34:43Z", "2026-12-01T00:00:00Z"]) is False
    assert gate.window_forward_disjoint_ok(
        ["2026-11-20T00:00:00Z", "2026-11-23T00:00:00Z"]) is False
    assert gate.window_forward_disjoint_ok(
        ["2026-11-10T00:00:00Z", "2026-11-12T00:00:00Z"]) is False
    assert gate.window_forward_disjoint_ok(
        ["2026-12-02T00:00:00Z", "2026-12-01T00:00:00Z"]) is False
    assert gate.window_forward_disjoint_ok(["garbage", None]) is False
    assert gate.window_forward_disjoint_ok(None) is False


def test_fractional_max_drawdown():
    assert gate.fractional_max_drawdown([0.1, -0.05, 0.02, -0.2]) == 0.23
    assert gate.fractional_max_drawdown([]) == 0.0
    assert gate.fractional_max_drawdown([0.01, 0.01]) == 0.0


def test_bh_any_reject():
    assert gate.bh_any_reject([0.001, 0.5]) is True
    assert gate.bh_any_reject([0.2, 0.5]) is False
    assert gate.bh_any_reject([]) is False
    assert gate.bh_any_reject([0.04, 0.04], alpha=0.1) is True


def test_decide_phase():
    assert gate.decide_phase(sealed=True, capture_present=False, runner_green=False) == "SEALED"
    assert gate.decide_phase(sealed=False, capture_present=False, runner_green=True) == "WAIT_CAPTURE"
    assert gate.decide_phase(sealed=False, capture_present=True, runner_green=False) == "WAIT_RUNNER"
    assert gate.decide_phase(sealed=False, capture_present=True, runner_green=True) == "DUE"


def test_acquisition_command():
    cmd = gate.acquisition_command(end_iso="2026-12-10T08:00:00Z")
    assert "scripts/eval60_acquire_three_way.py" in cmd
    assert cmd[cmd.index("--days") + 1] == "3.7"
    # 60, not the acquisition default 30: at 30 ETH had 142 < 150 distinct
    # traded instruments (attempt #3 BLOCKED, B20) -- the printed command
    # must never route a future session back into that floor trap.
    assert gate.ACQUIRE_MAX_PER_EXPIRY == 60
    assert cmd[cmd.index("--max-per-expiry") + 1] == "60"
    assert cmd[cmd.index("--end") + 1] == "2026-12-10T08:00:00Z"
    assert cmd[cmd.index("--out-dir") + 1].endswith("data/raw/eval188cap")
    assert "--seal" in cmd


def test_compute_verdict_go():
    report = _report([_capture("BTC"), _capture("ETH")])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "GO CONFIRMED"
    checks = out["checks"]
    assert checks["floor_ok"] and checks["forward_disjoint_ok"] and checks["power_ok"]
    assert checks["pooled_eval_bars"] == 800
    assert checks["sharpe_all_positive"] and checks["fills_positive"]
    assert checks["drawdown_ok"] and checks["permutation_ok"] and checks["bootstrap_ok"]
    assert checks["bh_fdr_any_reject_alpha_0.1"] is True


def test_compute_verdict_no_go_when_go_bar_fails():
    gated = _rets(400, up=-0.001, down=0.0002)
    ungated = [r + 0.0002 for r in gated]
    report = _report([
        _capture("BTC", sharpe=-1.0, gated=gated, ungated=ungated, p=0.9),
        _capture("ETH", sharpe=-1.0, gated=gated, ungated=ungated, p=0.9),
    ])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "NO-GO CONFIRMED (PASS)"
    assert out["checks"]["floor_ok"] and out["checks"]["power_ok"]


def test_compute_verdict_blocked_on_floor_fail():
    report = _report([_capture("BTC", floor_ok=False), _capture("ETH")])
    out = gate.compute_verdict(report)
    assert out["verdict"] == "BLOCKED"
    assert out["checks"]["floor_ok"] is False


def test_compute_verdict_blocked_on_disjoint_and_power():
    stale = ["2026-11-20T00:00:00Z", "2026-11-23T00:00:00Z"]
    report = _report([_capture("BTC", window=stale), _capture("ETH")])
    assert gate.compute_verdict(report)["verdict"] == "BLOCKED"
    short = _report([_capture("BTC", gated=_rets(10), ungated=_rets(10)),
                     _capture("ETH", gated=_rets(10), ungated=_rets(10))])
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
    assert "GO CONFIRMED" in md and "EVAL-188" in md


def test_execute_phaseb_seals_synthetic(tmp_path, monkeypatch):
    capdir = tmp_path / "eval188cap"
    capdir.mkdir()
    (capdir / "three_way_BTC_a.json").write_text("{}")
    (capdir / "three_way_ETH_a.json").write_text("{}")
    sealed_docs = []
    monkeypatch.setattr(gate._load_e188(), "run_eval188",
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
    rc = gate.main(["--capture-dir", str(tmp_path / "eval188cap"),
                    "--research-state-dir", str(tmp_path)])
    assert rc == gate.EXIT_WAIT_CAPTURE
    payload = json.loads(capsys.readouterr().out)
    assert payload["phase"] == "WAIT_CAPTURE"
    assert "eval188cap" in payload["readiness"]["acquisition_command"][-2]

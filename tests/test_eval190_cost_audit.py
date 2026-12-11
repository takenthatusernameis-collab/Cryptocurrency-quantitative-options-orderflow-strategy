"""Tests for scripts/eval190_cost_audit.py (EVAL-190 Stage-0, non-verdict)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import scripts.eval190_cost_audit as audit


def _write(tmp_path: Path, name: str, doc: dict) -> None:
    (tmp_path / name).write_text(json.dumps(doc), encoding="utf-8")


def _full_fixture(tmp_path: Path) -> None:
    _write(tmp_path, "EVAL_69_X.json", {"verdict": "NO-GO CONFIRMED (PASS)",
                                       "per_config": [{"sharpe": 0.2}, {"sharpe": -0.1}]})
    _write(tmp_path, "EVAL_184_X.json", {"verdict": "NO-GO CONFIRMED (PASS)",
                                        "per_config": [{"sharpe": 0.08}]})
    _write(tmp_path, "EVAL_185_X.json", {"verdict": "NO-GO CONFIRMED (PASS)", "config_stats": {
        "skew::bar60::cost0.5": {"sharpe": 0.37, "pass": False},
        "atm::bar60::cost0.5": {"sharpe": -0.2, "pass": False},
        "skew::bar60::cost1": {"sharpe": -0.06, "pass": False},
        "skew::bar60::cost2": {"sharpe": -0.12, "pass": False}}})
    _write(tmp_path, "EVAL_186_X.json", {"verdict": "NO-GO CONFIRMED (PASS)", "families": {
        "surface": {"per_config": [{"sharpe": -0.63}]},
        "order_flow": {"per_config": [{"sharpe": -0.37}]}}})
    _write(tmp_path, "EVAL_188_X.json", {"verdict": "NO-GO CONFIRMED (PASS)",
                                        "go_bar_checks": {"gated_sharpe_pooled": 0.15},
                                        "captures": [{"arms": {
                                            "gated": {"n_fills": 7, "gross_spread_usd": 40.0,
                                                      "hedge_fees_usd": 72.0, "maker_fees_usd": 0.0,
                                                      "net_pnl_usd": -4580.0},
                                            "taker_baseline": {"n_fills": 571, "gross_spread_usd": 0.0,
                                                             "hedge_fees_usd": 0.0, "maker_fees_usd": 0.0,
                                                             "net_pnl_usd": -4319.0}}}]})


SOURCES = (("EVAL69", "EVAL_69_X.json"), ("EVAL184", "EVAL_184_X.json"),
           ("EVAL185", "EVAL_185_X.json"), ("EVAL186", "EVAL_186_X.json"),
           ("EVAL188", "EVAL_188_X.json"))


def test_audit_is_non_verdict_and_complete(tmp_path):
    _full_fixture(tmp_path)
    report = audit.build_audit(rs_dir=tmp_path, source_files=SOURCES)
    assert report["ok"] is True
    assert report["audit_status"] == "PASS"
    assert report["is_verdict_rung"] is False
    assert report.get("verdict") is None
    assert report["per_eval"]["EVAL185"]["n_sharpes"] == 4
    assert report["per_eval"]["EVAL186"]["best_sharpe"] == -0.37


def test_cost_sweep_and_taker_finding(tmp_path):
    _full_fixture(tmp_path)
    report = audit.build_audit(rs_dir=tmp_path, source_files=SOURCES)
    sweep = report["cost_sweep_e185"]
    assert sweep["0.5"] == {"n_configs": 2, "n_pass": 0, "max_sharpe": 0.37, "mean_sharpe": 0.085}
    assert sweep["2"]["max_sharpe"] == -0.12
    assert any("not the binding term alone" in f for f in report["findings"])


def test_maker_residual_dominates_and_is_largest(tmp_path):
    _full_fixture(tmp_path)
    report = audit.build_audit(rs_dir=tmp_path, source_files=SOURCES)
    gated = report["maker_decomposition_e188"]["gated"]
    assert gated["spread_minus_fees_usd"] == -32.0
    assert gated["residual_pnl_usd"] == -4548.0
    assert report["largest_measured_loss_component"] == "residual_inventory_adverse_selection_pnl_e188"
    assert any("residual inventory" in f for f in report["findings"])
    assert any("fill starvation" in f for f in report["findings"])
    assert report["component_measurement"]["turnover_repositioning"] == "not_itemized_in_sealed_artifacts"


def test_missing_source_is_attention_not_pass(tmp_path):
    _full_fixture(tmp_path)
    (tmp_path / "EVAL_186_X.json").unlink()
    report = audit.build_audit(rs_dir=tmp_path, source_files=SOURCES)
    assert report["ok"] is False
    assert report["audit_status"] == "ATTENTION"
    missing = [s for s in report["sources"] if s["eval"] == "EVAL186"][0]
    assert missing["present"] is False and missing["error"] == "missing"


def test_markdown_carries_findings_without_verdict_claim(tmp_path):
    _full_fixture(tmp_path)
    report = audit.build_audit(rs_dir=tmp_path, source_files=SOURCES)
    md = audit.build_markdown(report)
    assert "residual_inventory_adverse_selection_pnl_e188" in md
    assert "non-verdict" in md


@pytest.mark.skipif(not all((audit.RS_DIR / name).is_file() for _, name in audit.SOURCE_FILES),
                    reason="sealed source artifacts absent on this checkout")
def test_real_sealed_artifacts_audit_passes():
    report = audit.build_audit()
    assert report["ok"] is True
    assert report["cost_sweep_e185"]["0.5"]["n_pass"] == 0
    assert report["largest_measured_loss_component"] == "residual_inventory_adverse_selection_pnl_e188"

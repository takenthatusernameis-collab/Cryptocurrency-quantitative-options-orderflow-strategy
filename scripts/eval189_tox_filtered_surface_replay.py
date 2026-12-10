#!/usr/bin/env python3
"""EVAL-189 Stage-1: toxicity-filtered surface taker replay (no verdict).

Derived from sealed evidence only: the unconditional surface taker
(EVAL-184/185/186) and the toxicity-gated maker (EVAL-188) are both sealed
``NO-GO CONFIRMED (PASS)``. EVAL-188's maker fills were scarce (7 BTC / 4 ETH
on its terminal capture); a taker form trades per bar, so power is adequate.
EVAL-189 keeps the sealed EVAL-184 traded form verbatim (skew signal,
delta-hedged ATM straddle, EVAL-62 mark-path net-of-cost P&L) and adds one
preregistered entry filter: at bar k, if the causal sealed EVAL-67 toxicity
expanding-z is >= z_gate (1.5), the position is flat for that bar (side and
exposure zeroed before the mark-path cost model runs, so exit/entry costs of
gating on/off are charged). z_kill (3.0) is tracked as a subset count; both
thresholds are sealed constants, never tuned on evaluation bars. Single
frozen config (skew, 300s bars) -- no grid.

Stage-1 replays both arms on existing real captures and freezes the config;
it emits no GO/NO-GO. The Stage-2 verdict lives in
``scripts/eval189_phaseb_gate.py`` on a fresh strictly-forward capture.
New script only: reuses sealed helpers, edits no sealed artifact and no src/.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval61_orderflow_realized_vol_net_of_cost as e61  # noqa: E402
import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402
import scripts.eval184_surface_traded_netofcost_oos as e184  # noqa: E402
import scripts.eval188_tox_gated_liquidity_replay as e188  # noqa: E402

OUT_DIR = ROOT / "research_state"
DATA_DIR = ROOT / "data" / "raw"
REPORT_ID = "EVAL_189_TOX_FILTERED_SURFACE_STAGE1"
PREREG_ID = "EVAL_189_TOX_FILTERED_SURFACE_PREREGISTRATION"
TASK_LABEL = "EVAL189-TOX-FILTERED-SURFACE-TAKER"
UNDERLYINGS: Tuple[str, ...] = ("BTC", "ETH")
BAR_SECONDS = 300.0
BAR_MS = int(BAR_SECONDS * 1000)
ZWINDOW = int(e61.ZWINDOW)

CONFIG: Dict[str, Any] = {
    "surface_signal": "skew",
    "bar_seconds": BAR_SECONDS,
    "z_gate": 1.5,
    "z_kill": 3.0,
    "hedge_fee_bps": float(e62.HEDGE_FEE_BPS),
    "eval_half": 0.5,
    "zwindow": ZWINDOW,
    "permutation_seed": 20261126,
    "permutation_reps": 2000,
    "bootstrap_reps": 2000,
    "bootstrap_block": 5,
    "min_pooled_eval_bars": 790,
}

ARMS: Tuple[str, ...] = ("unconditional", "filtered")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _finite(x: Any, default: float = 0.0) -> float:
    try:
        v = float(x)
        return v if math.isfinite(v) else float(default)
    except (TypeError, ValueError):
        return float(default)


def tox_z_by_bar_end(capture: Dict[str, Any]) -> Dict[int, float]:
    """Causal EVAL-67 toxicity expanding-z keyed by bar-end ms (sealed helpers)."""
    bar_ends, _closes, tox_list, _imb = e61.toxicity_per_bar(capture, BAR_SECONDS)
    sig_z = e61.expanding_zscore(tox_list, ZWINDOW)
    return {int(be): float(sig_z[i]) for i, be in enumerate(bar_ends) if i < len(sig_z)}


def apply_toxicity_filter(
    states: Sequence[Dict[str, Any]],
    tox_by_bar_end: Dict[int, float],
    *,
    z_gate: float = 1.5,
    z_kill: float = 3.0,
) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    """Zero side/exposure wherever causal toxicity z at bar end >= z_gate.

    Returns copies (inputs unmutated) plus counts. Missing toxicity evidence
    is treated conservatively as gated off.
    """
    out: List[Dict[str, Any]] = []
    n_off = 0
    n_kill = 0
    n_missing = 0
    for st in states:
        rec = dict(st)
        bar_end = int(st.get("bar_ms") or 0) + BAR_MS
        z = tox_by_bar_end.get(bar_end)
        if z is None:
            n_off += 1
            n_missing += 1
            rec["side"] = 0
            rec["exposure"] = 0.0
        elif float(z) >= float(z_kill):
            n_off += 1
            n_kill += 1
            rec["side"] = 0
            rec["exposure"] = 0.0
        elif float(z) >= float(z_gate):
            n_off += 1
            rec["side"] = 0
            rec["exposure"] = 0.0
        out.append(rec)
    return out, {
        "n_states": len(out), "n_gated_off": n_off,
        "n_kill_zone": n_kill, "n_missing_tox": n_missing,
    }


def _frac_mdd(returns: Sequence[float]) -> float:
    curve = 0.0
    peak = 0.0
    worst = 0.0
    for r in returns:
        curve += float(r)
        peak = max(peak, curve)
        worst = max(worst, peak - curve)
    return worst


def _arm_from_returns(all_returns: Sequence[float], eval_start: int) -> Dict[str, Any]:
    rets = [float(r) for r in all_returns]
    ev = rets[int(eval_start):]
    return {
        "net_sharpe": round(e188._sharpe(ev), 6),
        "mean_return": round(mean(ev), 8) if ev else 0.0,
        "max_drawdown": round(_frac_mdd(ev), 8),
        "n_returns": len(rets),
        "n_eval_returns": len(ev),
        "n_nonzero_positions": sum(1 for r in ev if r != 0.0),
        "n_fills": sum(1 for r in ev if r != 0.0),
        "eval_returns": ev,
    }


def _capture_arm_pair(
    payload: Dict[str, Any],
) -> Tuple[List[Dict[str, Any]], Dict[str, Any], Dict[str, Any]]:
    states = e184.build_surface_states(
        payload, surface_signal=str(CONFIG["surface_signal"]),
        bar_seconds=float(CONFIG["bar_seconds"]))
    tox = tox_z_by_bar_end(payload)
    filtered, fstats = apply_toxicity_filter(
        states, tox, z_gate=float(CONFIG["z_gate"]), z_kill=float(CONFIG["z_kill"]))
    sr_u = e62.markpath_returns(states)
    sr_f = e62.markpath_returns(filtered)
    rets_u = [float(r) for r in sr_u.get("returns") or []]
    rets_f = [float(r) for r in sr_f.get("returns") or []]
    eval_start = int(len(rets_u) * (1.0 - float(CONFIG["eval_half"])))
    arms = {
        "unconditional": _arm_from_returns(rets_u, eval_start),
        "filtered": _arm_from_returns(rets_f, eval_start),
    }
    arms["filtered"]["filter_stats"] = fstats
    arms["filtered"]["nonzero_positions_all"] = int(sr_f.get("nonzero", 0))
    arms["unconditional"]["nonzero_positions_all"] = int(sr_u.get("nonzero", 0))
    return states, arms, fstats


def run_eval189(
    *,
    capture_dir: str = str(DATA_DIR),
    write: bool = True,
    task_label: str = TASK_LABEL,
) -> Dict[str, Any]:
    generated_at = _utc_now_iso()
    root = Path(capture_dir)
    if not root.is_absolute():
        root = ROOT / root
    paths = sorted(root.glob("**/three_way_*.json")) if root.is_dir() else []

    per_capture: List[Dict[str, Any]] = []
    for path in paths:
        try:
            payload = json.loads(path.read_text())
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(payload, dict):
            continue
        underlying = str(payload.get("underlying", "")).upper()
        if underlying not in UNDERLYINGS:
            continue
        floor = e184._underlying_floor(payload)
        try:
            states, arms, fstats = _capture_arm_pair(payload)
        except Exception:  # noqa: BLE001
            continue
        n = len(states)
        ung_rets = arms["unconditional"].get("eval_returns") or []
        fil_rets = arms["filtered"].get("eval_returns") or []
        diffs = [f - u for f, u in zip(fil_rets, ung_rets)]
        comparison = {
            "paired_permutation_filtered_vs_unconditional": e188._permutation_test(
                diffs, int(CONFIG["permutation_seed"]), int(CONFIG["permutation_reps"])),
            "block_bootstrap_ci_filtered_mean_return": e188._bootstrap_ci(
                fil_rets, int(CONFIG["permutation_seed"]), int(CONFIG["bootstrap_reps"]),
                int(CONFIG["bootstrap_block"])),
            "n_eval_bars": len(diffs),
        }
        per_capture.append({
            "capture": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            "underlying": underlying,
            "window": [payload.get("window_start"), payload.get("window_end")],
            "n_states": n,
            "n_bars_total": n,
            "floor": {"ok": bool(floor.get("ok", False)), "checks": floor.get("checks", {})},
            "arms": arms,
            "comparison": comparison,
            "filter_stats": fstats,
        })
        del payload  # free the ~150MB capture before loading the next

    report: Dict[str, Any] = {
        "report_id": REPORT_ID,
        "generated_at": generated_at,
        "task": task_label,
        "is_verdict_rung": False,
        "capture_dir": str(root),
        "underlyings": list(UNDERLYINGS),
        "config": dict(CONFIG),
        "arms": list(ARMS),
        "n_captures": len(per_capture),
        "captures": per_capture,
        "pooled": {
            "mean_unconditional_sharpe": round(
                mean([c["arms"]["unconditional"]["net_sharpe"] for c in per_capture]), 6)
            if per_capture else 0.0,
            "mean_filtered_sharpe": round(
                mean([c["arms"]["filtered"]["net_sharpe"] for c in per_capture]), 6)
            if per_capture else 0.0,
        },
        "stage2_config_frozen": {
            "surface_signal": CONFIG["surface_signal"],
            "bar_seconds": CONFIG["bar_seconds"],
            "z_gate": CONFIG["z_gate"], "z_kill": CONFIG["z_kill"],
            "hedge_fee_bps": CONFIG["hedge_fee_bps"],
            "eval_half": CONFIG["eval_half"], "zwindow": CONFIG["zwindow"],
            "min_pooled_eval_bars": CONFIG["min_pooled_eval_bars"],
        },
        "note": (
            "EVAL-189 Stage-1 discovery replay. Emits no GO/NO-GO verdict. "
            "Single frozen config (skew, 300s); toxicity thresholds are sealed "
            "EVAL-67 constants, never tuned on evaluation bars."
        ),
    }
    if not write:
        return report
    written = e62._seal(REPORT_ID, report, _build_stage1_md)
    report["written"] = written
    return report


def _build_stage1_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['report_id']} - EVAL-189 Stage-1 discovery replay (no verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Captures: `{report.get('n_captures')}`, underlyings: `{report.get('underlyings')}`",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        "",
        "## Frozen Stage-2 configuration",
        "",
        "| key | value |",
        "|---|---|",
    ]
    for key, value in report.get("stage2_config_frozen", {}).items():
        lines.append(f"| {key} | {value} |")
    lines.extend(["", "## Per capture x underlying", "",
                  "| capture | underlying | floor_ok | arm | n_fills | net_sharpe | max_drawdown |",
                  "|---|---|---|---|---|---|---|"])
    for cap in report.get("captures") or []:
        for arm in ARMS:
            a = (cap.get("arms") or {}).get(arm, {})
            lines.append(
                f"| {cap.get('capture')} | {cap.get('underlying')} | "
                f"{cap.get('floor', {}).get('ok')} | {arm} | {a.get('n_fills')} | "
                f"{a.get('net_sharpe')} | {a.get('max_drawdown')} |"
            )
    lines.extend(["", "## Pooled", "",
                  f"- Mean unconditional Sharpe: `{report.get('pooled', {}).get('mean_unconditional_sharpe')}`",
                  f"- Mean filtered Sharpe: `{report.get('pooled', {}).get('mean_filtered_sharpe')}`",
                  "",
                  report.get("note", ""),
                  ""])
    return "\n".join(lines)


def build_prereg_document(
    *, task_label: str = TASK_LABEL, capture_dir: str = str(DATA_DIR)
) -> Dict[str, Any]:
    return {
        "prereg_id": PREREG_ID,
        "generated_at": _utc_now_iso(),
        "task": task_label,
        "capture_dir": capture_dir,
        "underlyings": list(UNDERLYINGS),
        "config": dict(CONFIG),
        "arms": list(ARMS),
        "hypothesis": (
            "Sealed evidence: unconditional surface taker NO-GO (EVAL-184/185/186, "
            "0/45 grid configs) and toxicity-gated ATM-straddle maker NO-GO "
            "(EVAL-188, terminal 20261210T120158Z; gated fills 7 BTC / 4 ETH -- the "
            "maker crossing form is power-starved). EVAL-189 tests the remaining "
            "structurally distinct combination: keep the sealed EVAL-184 taker form "
            "but take positions only when causal sealed EVAL-67 toxicity is low "
            "(z < 1.5), flat otherwise. Adverse-selection filtering is applied to "
            "entry, per bar, so fill counts stay per-bar adequate."
        ),
        "stage1_spec": (
            "Per existing real capture: EVAL-184 skew surface states (300s bars), "
            "EVAL-62 mark-path net-of-cost returns for both arms; filtered arm "
            "zeroes side/exposure at bars whose causal toxicity expanding-z >= "
            "z_gate before the cost model runs. Chronological split per capture: "
            "first 50% calibration, second 50% evaluation. Stage-1 emits no "
            "GO/NO-GO and tunes nothing."
        ),
        "go_bar_stage2": (
            "Filtered arm net-of-cost Sharpe > 0 on BTC and ETH and pooled; paired "
            "permutation (filtered vs unconditional) pooled p < 0.05; block-"
            "bootstrap 95% CI lower > 0; BH-FDR alpha=0.1 any-reject across "
            "per-underlying p-values; nonzero positions > 0 per underlying; "
            "fractional max drawdown <= 0.20; pooled eval bars >= 790; EVAL-64 "
            "floor on both underlyings; window start strictly after "
            "2026-12-10T10:57:14Z and disjoint from all sealed windows incl. "
            "both EVAL-188 windows. Else NO-GO CONFIRMED (PASS); floor/disjoint/"
            "power fail seals BLOCKED (non-terminal, retry fresh capture)."
        ),
        "note": "Preregistration frozen before Stage-1 evaluation outputs are inspected.",
    }


def _build_prereg_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['prereg_id']} - EVAL-189 toxicity-filtered surface taker preregistration",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Capture dir: `{report.get('capture_dir')}`",
        f"- Underlyings: `{report.get('underlyings')}`",
        f"- Arms: `{report.get('arms')}`",
        "",
        "## Hypothesis", "",
        report.get("hypothesis", ""),
        "",
        "## Stage-1 spec", "",
        report.get("stage1_spec", ""),
        "",
        "## Frozen configuration", "",
        "| key | value |",
        "|---|---|",
    ]
    for key, value in report.get("config", {}).items():
        lines.append(f"| {key} | {value} |")
    lines.extend([
        "", "## Stage-2 GO bar (preregistered)", "",
        report.get("go_bar_stage2", ""),
        "",
        report.get("note", ""),
        "",
    ])
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="EVAL-189 Stage-1 toxicity-filtered surface-taker discovery replay")
    parser.add_argument("--capture-dir", default=str(DATA_DIR))
    parser.add_argument("--emit-prereg", action="store_true",
                        help="write the frozen preregistration artifact only")
    parser.add_argument("--no-write", action="store_true", help="compute and print; write nothing")
    parser.add_argument("--execute", action="store_true",
                        help="compute and seal the Stage-1 artifact (no verdict)")
    parser.add_argument("--task-label", default=TASK_LABEL)
    args = parser.parse_args(argv)

    if args.emit_prereg:
        prereg = build_prereg_document(
            task_label=args.task_label, capture_dir=args.capture_dir)
        written = e62._seal(PREREG_ID, prereg, _build_prereg_md)
        print(json.dumps({"prereg_id": PREREG_ID, "written": written}, indent=2))
        return 0

    write = not args.no_write
    report = run_eval189(
        capture_dir=args.capture_dir, write=write, task_label=args.task_label)
    print(json.dumps({
        "report_id": report.get("report_id"),
        "generated_at": report.get("generated_at"),
        "is_verdict_rung": report.get("is_verdict_rung"),
        "n_captures": report.get("n_captures"),
        "pooled": report.get("pooled"),
        "written": report.get("written"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

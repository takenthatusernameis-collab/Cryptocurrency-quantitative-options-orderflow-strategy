#!/usr/bin/env python3
"""EVAL-190 Stage-1 replay: inventory-neutral toxicity-gated maker (no verdict).

Frozen preregistration: ``EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z``
(built after the terminal EVAL-189 seal ``20261214T175742Z``; Stage-0 audit
``EVAL_190_SEALED_COST_AUDIT`` PASS names
``residual_inventory_adverse_selection_pnl_e188`` the largest measured loss
component: EVAL-188 gated residual -$4273.84 vs spread-minus-fees -$35.40).

Two arms on identical bars, exactly one new traded form:

- ``control_e188_gated_replica``: the sealed EVAL-188 gated maker mechanics
  verbatim (causal toxicity gate/kill, crossing fills at our quote, precomputed
  per-bar long/short caps, delta-hedge rebalance, kill flatten, spread-credit
  cash accounting with fees itemized -- the sealed accounting, so the control
  reproduces ``eval188._simulate(..., "gated", ...)`` field-for-field).
- ``treatment_inventory_neutral_maker``: same frozen config plus
  (a) ``entry_only_when_flat`` / ``inventory_reducing_only_when_held`` quote
  skew: while inventory is held (including intra-bar, after a fill), only
  reducing-side fills are taken, sized at most to the held inventory, so a
  fill can never flip through zero into new opposite inventory;
  (b) ``flatten_at_bar_end``: any residual inventory is closed at the bar-end
  straddle mark and the residual perp delta is flattened (hedge target 0,
  hedge fee charged at ``hedge_fee_bps``), so adverse selection cannot
  accumulate as held residual inventory across bars.

Itemization per arm (preregistered): ``gross_spread_usd``, ``hedge_fees_usd``,
``maker_fees_usd``, ``residual_inventory_pnl_usd`` (= net - (spread - fees),
the Stage-0 audit definition), fills by leg/side, markouts 60/300s.

Stage-1 emits no GO/NO-GO, tunes nothing (every config value is frozen in the
preregistration), reads sealed captures only, and mechanically refuses any
``eval190cap*`` Stage-2 capture dir (peeking guard). The Stage-2 verdict lives
in ``scripts/eval190_phaseb_gate.py`` on a fresh strictly-forward capture.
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

import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402
import scripts.eval64_orderflow_realized_vol_markpath_feasible as e64  # noqa: E402
import scripts.eval188_tox_gated_liquidity_replay as e188  # noqa: E402

DATA_DIR = ROOT / "data" / "raw"
# Sealed-capture fixture default (EVAL-189 terminal capture, BTC+ETH). Stage-2
# passes its own fresh capture dir explicitly; Stage-1 never reads it.
DEFAULT_CAPTURE_DIR = DATA_DIR / "eval189cap"
REPORT_ID = "EVAL_190_STAGE1_REPLAY"
REPLAY_ID = "EVAL_190_STAGE1_REPLAY"
PREREG_ID = "EVAL_190_STAGE1_PREREGISTRATION"
TASK_LABEL = "EVAL190-INVENTORY-NEUTRAL-TOX-GATED-MAKER"
UNDERLYINGS: Tuple[str, ...] = ("BTC", "ETH")

# Frozen verbatim from EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z
# (config_frozen). Any change requires a new preregistration built before its
# Stage-2 window opens -- never tune on sealed or future captures.
CONTROL_CONFIG: Dict[str, Any] = {
    "quote_size": 1.0,
    "max_inventory": 2.0,
    "z_gate": 1.5,
    "z_kill": 3.0,
    "hedge_fee_bps": 5.0,
    "maker_fee_bps": 0.0,
    "markout_horizons_s": [60, 300],
    "eval_half": 0.5,
    "bar_seconds": 300.0,
    "tox_signal": "tox",
    "zwindow": 20,
    "permutation_seed": 20261126,
    "permutation_reps": 2000,
    "bootstrap_reps": 2000,
    "bootstrap_block": 5,
    "flatten_at_bar_end": False,
}
TREATMENT_CONFIG: Dict[str, Any] = {
    **CONTROL_CONFIG,
    "flatten_at_bar_end": True,
    "quote_skew": "inventory_reducing_only_when_held",
    "entry_only_when_flat": True,
}
ARM_CONFIGS: Dict[str, Dict[str, Any]] = {
    "control_e188_gated_replica": CONTROL_CONFIG,
    "treatment_inventory_neutral_maker": TREATMENT_CONFIG,
}
ARMS: Tuple[str, ...] = tuple(ARM_CONFIGS.keys())
# Back-compat alias mirroring the sealed replay modules' CONFIG surface.
CONFIG: Dict[str, Any] = dict(TREATMENT_CONFIG)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _is_stage2_capture_dir(capture_dir: Any) -> bool:
    parts = [p.lower() for p in Path(capture_dir).parts]
    return any(p.startswith("eval190cap") for p in parts)


def _empty_arm() -> Dict[str, Any]:
    return {
        "n_bars": 0, "n_fills": 0, "n_fills_call": 0, "n_fills_put": 0,
        "n_fills_buy_side": 0, "n_fills_sell_side": 0,
        "n_quote_withdrawn": 0, "n_kill_bars": 0, "n_inventory_flattens": 0,
        "n_bar_end_flattens": 0, "n_skew_blocks": 0,
        "gross_spread_usd": 0.0, "hedge_fees_usd": 0.0, "maker_fees_usd": 0.0,
        "bar_end_flatten_fees_usd": 0.0,
        "spread_minus_fees_usd": 0.0, "residual_inventory_pnl_usd": 0.0,
        "net_pnl_usd": 0.0, "net_sharpe": 0.0, "max_drawdown_usd": 0.0,
        "n_nonzero_return_bars": 0,
        "markout_bps": {"60": 0.0, "300": 0.0},
        "markout_n": {"60": 0, "300": 0},
        "eval_returns": [],
    }


def _simulate190(
    records: List[Dict[str, Any]],
    trades_by_bar: Dict[int, List[Dict[str, Any]]],
    arm: str,
    cfg: Dict[str, Any],
) -> Dict[str, Any]:
    """EVAL-188 maker path + preregistered inventory-neutral treatment.

    Control executes the sealed gated mechanics verbatim (precomputed caps,
    kill flatten, hedge rebalance, spread-credit cash). Treatment differs
    only in quote skew / entry rule / bar-end flatten. Fees are itemized
    exactly as sealed (tracked, charged via the hedge fee ledger); residual
    follows the Stage-0 audit definition net - (spread - fees) so the
    decomposition identity holds to rounding on both arms by construction.
    """
    qsize = float(cfg["quote_size"])
    max_inv = float(cfg["max_inventory"])
    z_gate = float(cfg["z_gate"])
    z_kill = float(cfg["z_kill"])
    hedge_fee_bps = float(cfg["hedge_fee_bps"])
    maker_fee_bps = float(cfg["maker_fee_bps"])
    horizons = [int(h) for h in cfg["markout_horizons_s"]]
    treatment = arm == "treatment_inventory_neutral_maker"
    flatten_at_bar_end = bool(cfg.get("flatten_at_bar_end", False))

    n = len(records)
    if n < 2:
        return _empty_arm()

    pos = 0.0
    hedge = 0.0
    cash = 0.0
    spread_captured = 0.0
    hedge_fees = 0.0
    maker_fees = 0.0
    bar_end_flatten_fees = 0.0
    n_fills = 0
    n_fills_call = 0
    n_fills_put = 0
    n_fills_buy_side = 0
    n_fills_sell_side = 0
    n_withdraw = 0
    n_kill_bars = 0
    n_flattens = 0
    n_bar_end_flattens = 0
    n_skew_blocks = 0
    fills: List[Dict[str, Any]] = []
    bv: List[float] = [0.0]
    rets: List[float] = []
    markouts: Dict[int, List[float]] = {h: [] for h in horizons}
    prev_spot = None

    for k in range(n - 1):
        rec = records[k]
        spot = rec["spot"]
        mark = rec["straddle_mark"]
        z = rec["signal_z"]
        be = rec["bar_end"]

        # Toxicity gate/kill: identical on both arms (sealed EVAL-188 rule).
        quote_allowed = True
        if abs(z) > z_kill:
            n_kill_bars += 1
            if pos != 0.0:
                n_flattens += 1
                cash += pos * mark * spot
                pos = 0.0
            quote_allowed = False
        elif abs(z) >= z_gate:
            n_withdraw += 1
            quote_allowed = False

        if quote_allowed:
            # Control: sealed precomputed per-bar caps. Treatment: dynamic
            # caps from live inventory (reducing-only while held).
            long_cap = max_inv - pos
            short_cap = max_inv + pos
            for t in trades_by_bar.get(be, []):
                direction = str(t.get("direction") or "").lower()
                amt = abs(float(t.get("amount") or 0.0))
                px = float(t.get("price") or 0.0)
                opt = str(t.get("option_type") or "").lower()
                if opt not in ("call", "put") or not e188._match_leg(t, rec, opt):
                    continue
                bid = rec[f"{opt}_bid"]
                ask = rec[f"{opt}_ask"]
                lm = rec[f"{opt}_mark"]
                if lm <= 0.0 or bid <= 0.0 or ask <= 0.0:
                    continue
                # Maker buy: aggressor sells at/below our bid.
                if direction == "sell" and px <= bid:
                    if treatment:
                        if pos > 0.0:
                            n_skew_blocks += 1
                            continue
                        cap = -pos if pos < 0.0 else max_inv - pos
                    else:
                        cap = long_cap
                    size = min(amt, qsize, cap)
                    if size <= 0.0:
                        continue
                    pos += size
                    long_cap -= size
                    capture_here = (lm - bid) * spot * size
                    cash += capture_here
                    spread_captured += capture_here
                    maker_fees += bid * spot * size * maker_fee_bps / 1e4
                    n_fills += 1
                    n_fills_buy_side += 1
                    if opt == "call":
                        n_fills_call += 1
                    else:
                        n_fills_put += 1
                    fills.append({
                        "bar": k, "leg": opt, "side": "buy",
                        "price": float(bid), "mark": float(lm),
                        "size": float(size), "spot": float(spot),
                    })
                # Maker sell: aggressor buys at/above our ask.
                elif direction == "buy" and px >= ask:
                    if treatment:
                        if pos < 0.0:
                            n_skew_blocks += 1
                            continue
                        cap = pos if pos > 0.0 else max_inv + pos
                    else:
                        cap = short_cap
                    size = min(amt, qsize, cap)
                    if size <= 0.0:
                        continue
                    pos -= size
                    short_cap -= size
                    capture_here = (ask - lm) * spot * size
                    cash += capture_here
                    spread_captured += capture_here
                    maker_fees += ask * spot * size * maker_fee_bps / 1e4
                    n_fills += 1
                    n_fills_sell_side += 1
                    if opt == "call":
                        n_fills_call += 1
                    else:
                        n_fills_put += 1
                    fills.append({
                        "bar": k, "leg": opt, "side": "sell",
                        "price": float(ask), "mark": float(lm),
                        "size": float(size), "spot": float(spot),
                    })

        # Bar-end flatten (treatment only): close residual inventory at the
        # bar-end mark; the hedge rebalance below then flattens the residual
        # perp delta to target 0 and charges the fee at hedge_fee_bps.
        flattened_here = False
        if treatment and flatten_at_bar_end and pos != 0.0:
            cash += pos * mark * spot
            pos = 0.0
            n_bar_end_flattens += 1
            flattened_here = True

        target = -pos * float(rec["straddle_delta"])
        rebalance_fee = abs(target - hedge) * spot * hedge_fee_bps / 1e4
        hedge_fees += rebalance_fee
        if flattened_here:
            bar_end_flatten_fees += rebalance_fee
        hedge = target

        d_spot = spot - prev_spot if prev_spot is not None else 0.0
        del d_spot  # sealed path computes it unused; keep no state change
        nxt = records[k + 1]
        book = cash + pos * mark * spot + hedge * spot
        nxt_book = cash + pos * nxt["straddle_mark"] * nxt["spot"] + hedge * nxt["spot"]
        rets.append((nxt_book - book) / spot if spot > 0.0 else 0.0)
        bv.append(nxt_book)
        prev_spot = spot

        for fl in fills:
            if fl["bar"] != k:
                continue
            fill_mark = fl["mark"]
            if fill_mark <= 0.0:
                continue
            for h in horizons:
                target_ms = rec["bar_ms"] + h * 1000
                fut_mark = None
                for j in range(k + 1, n):
                    if records[j]["bar_ms"] >= target_ms:
                        fut_mark = records[j]["straddle_mark"]
                        break
                if fut_mark is None:
                    fut_mark = records[-1]["straddle_mark"]
                markouts[h].append((fut_mark - fill_mark) / fill_mark * 1e4)

    if n >= 1:
        last = records[-1]
        cash += pos * last["straddle_mark"] * last["spot"] + hedge * last["spot"]
        bv.append(cash)

    eval_start = int(n * (1.0 - float(cfg["eval_half"])))
    eval_rets = [r for i, r in enumerate(rets) if i >= eval_start]
    eval_bv = bv[eval_start:] if eval_start < len(bv) else []

    gross_r = round(spread_captured, 6)
    hedge_r = round(hedge_fees, 6)
    maker_r = round(maker_fees, 6)
    net_r = round(cash, 6)
    spread_minus_fees_r = round(gross_r - hedge_r - maker_r, 6)
    residual_r = round(net_r - spread_minus_fees_r, 6)
    return {
        "n_bars": n,
        "n_fills": n_fills,
        "n_fills_call": n_fills_call,
        "n_fills_put": n_fills_put,
        "n_fills_buy_side": n_fills_buy_side,
        "n_fills_sell_side": n_fills_sell_side,
        "n_quote_withdrawn": n_withdraw,
        "n_kill_bars": n_kill_bars,
        "n_inventory_flattens": n_flattens,
        "n_bar_end_flattens": n_bar_end_flattens,
        "n_skew_blocks": n_skew_blocks,
        "gross_spread_usd": gross_r,
        "hedge_fees_usd": hedge_r,
        "maker_fees_usd": maker_r,
        "bar_end_flatten_fees_usd": round(bar_end_flatten_fees, 6),
        "spread_minus_fees_usd": spread_minus_fees_r,
        "residual_inventory_pnl_usd": residual_r,
        "net_pnl_usd": net_r,
        "net_sharpe": round(e188._sharpe(eval_rets), 6),
        "max_drawdown_usd": round(e188._max_drawdown(eval_bv), 6),
        "n_nonzero_return_bars": sum(1 for r in eval_rets if abs(r) > 1e-12),
        "markout_bps": {str(h): round(mean(v), 4) if v else 0.0
                        for h, v in markouts.items()},
        "markout_n": {str(h): len(v) for h, v in markouts.items()},
        "eval_returns": [round(r, 10) for r in eval_rets],
    }


def run_eval190(
    *,
    capture_dir: str = str(DEFAULT_CAPTURE_DIR),
    write: bool = True,
    task_label: str = TASK_LABEL,
    allow_stage2_capture_dir: bool = False,
) -> Dict[str, Any]:
    if not allow_stage2_capture_dir and _is_stage2_capture_dir(capture_dir):
        raise ValueError(
            "Stage-1 replay refuses eval190cap* Stage-2 capture dirs "
            "(preregistered peeking guard; Stage-2 runs via the gate only)")
    generated_at = _utc_now_iso()
    root = Path(capture_dir)
    if not root.is_absolute():
        root = ROOT / root
    if not allow_stage2_capture_dir and _is_stage2_capture_dir(root):
        raise ValueError(
            "Stage-1 replay refuses eval190cap* Stage-2 capture dirs "
            "(preregistered peeking guard; Stage-2 runs via the gate only)")

    captures: List[Dict[str, Any]] = []
    for path in sorted(root.glob("**/three_way_*.json")) if root.is_dir() else []:
        if not allow_stage2_capture_dir and _is_stage2_capture_dir(path):
            continue
        try:
            payload = json.loads(path.read_text())
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(payload, dict):
            continue
        underlying = str(payload.get("underlying", "")).upper()
        if underlying not in UNDERLYINGS:
            continue
        captures.append({
            "path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT)
            else str(path),
            "underlying": underlying,
            "payload": payload,
            "window_start": payload.get("window_start"),
            "window_end": payload.get("window_end"),
        })

    per_capture: List[Dict[str, Any]] = []
    for cap in captures:
        payload = cap["payload"]
        underlying = cap["underlying"]
        floor = e64._underlying_floor_strict(payload)
        records = e188._build_states(payload, underlying)
        trades_by_bar = e188._index_trades(payload)
        n = len(records)
        eval_start = int(n * (1.0 - float(CONTROL_CONFIG["eval_half"])))

        arms: Dict[str, Dict[str, Any]] = {}
        for arm in ARMS:
            arms[arm] = _simulate190(records, trades_by_bar, arm, ARM_CONFIGS[arm])

        con_rets = arms["control_e188_gated_replica"].get("eval_returns") or []
        trt_rets = arms["treatment_inventory_neutral_maker"].get("eval_returns") or []
        diffs = [t - c for t, c in zip(trt_rets, con_rets)]
        cfg = TREATMENT_CONFIG
        comparison = {
            "paired_permutation_treatment_vs_control": e188._permutation_test(
                diffs, int(cfg["permutation_seed"]), int(cfg["permutation_reps"])),
            "block_bootstrap_ci_treatment_mean_return": e188._bootstrap_ci(
                trt_rets, int(cfg["permutation_seed"]), int(cfg["bootstrap_reps"]),
                int(cfg["bootstrap_block"])),
            "n_eval_bars": len(diffs),
        }

        per_capture.append({
            "capture": cap["path"],
            "underlying": underlying,
            "window": [cap["window_start"], cap["window_end"]],
            "n_bars_total": n,
            "n_bars_calibration": eval_start,
            "n_bars_evaluation": n - eval_start,
            "floor": {
                "ok": bool(floor.get("ok", False)),
                "checks": floor.get("checks", {}),
            },
            "arms": arms,
            "comparison": comparison,
        })
        del payload  # free the ~150MB capture before loading the next

    def _pool(arm: str, key: str) -> float:
        vals = [float(c["arms"][arm].get(key) or 0.0) for c in per_capture]
        return round(sum(vals), 6)

    report: Dict[str, Any] = {
        "replay_id": REPLAY_ID,
        "report_id": REPORT_ID,
        "ok": bool(per_capture),
        "generated_at": generated_at,
        "task": task_label,
        "is_verdict_rung": False,
        "preregistration": "research_state/EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z.json",
        "stage0_audit": "research_state/EVAL_190_SEALED_COST_AUDIT.json",
        "target_component": "residual_inventory_adverse_selection_pnl_e188",
        "capture_dir": str(root),
        "underlyings": list(UNDERLYINGS),
        "config_frozen": {a: dict(ARM_CONFIGS[a]) for a in ARMS},
        "arms": list(ARMS),
        "n_captures": len(per_capture),
        "captures": per_capture,
        "pooled": {
            "mean_control_sharpe": round(
                mean([c["arms"]["control_e188_gated_replica"]["net_sharpe"]
                      for c in per_capture]), 6) if per_capture else 0.0,
            "mean_treatment_sharpe": round(
                mean([c["arms"]["treatment_inventory_neutral_maker"]["net_sharpe"]
                      for c in per_capture]), 6) if per_capture else 0.0,
            "residual_inventory_pnl_usd_control": _pool(
                "control_e188_gated_replica", "residual_inventory_pnl_usd"),
            "residual_inventory_pnl_usd_treatment": _pool(
                "treatment_inventory_neutral_maker", "residual_inventory_pnl_usd"),
            "n_fills_treatment": int(_pool(
                "treatment_inventory_neutral_maker", "n_fills")),
        },
        "stage2_config_frozen": {
            a: {k: ARM_CONFIGS[a][k] for k in (
                "quote_size", "max_inventory", "z_gate", "z_kill",
                "hedge_fee_bps", "maker_fee_bps", "markout_horizons_s",
                "eval_half", "bar_seconds", "flatten_at_bar_end")
                if k in ARM_CONFIGS[a]}
            for a in ARMS
        },
        "note": (
            "EVAL-190 Stage-1 replay on sealed captures only. Emits no "
            "GO/NO-GO. Control is the frozen EVAL-188 gated replica; "
            "treatment adds entry-only-when-flat / reducing-side-only quotes "
            "while held and bar-end flatten of residual inventory/delta. "
            "Residual decomposition follows the Stage-0 audit definition "
            "(net - (spread - fees)) on sealed EVAL-188 accounting. Every "
            "config value is frozen in the preregistration; nothing tuned."
        ),
    }

    if not write:
        return report

    written = e62._seal(REPORT_ID, report, _build_stage1_md)
    report["written"] = written
    return report


def _build_stage1_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['report_id']} - EVAL-190 Stage-1 replay (no verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Captures: `{report.get('n_captures')}`, underlyings: `{report.get('underlyings')}`",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        "",
        "## Per capture x underlying (itemized)",
        "",
        "| capture | underlying | arm | n_fills | gross_spread | hedge_fees | residual_inv_pnl | net_pnl | net_sharpe | bar_end_flattens |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for cap in report.get("captures") or []:
        for arm in ARMS:
            a = cap.get("arms", {}).get(arm, {})
            lines.append(
                f"| {cap.get('capture')} | {cap.get('underlying')} | {arm} | "
                f"{a.get('n_fills')} | {a.get('gross_spread_usd')} | "
                f"{a.get('hedge_fees_usd')} | {a.get('residual_inventory_pnl_usd')} | "
                f"{a.get('net_pnl_usd')} | {a.get('net_sharpe')} | "
                f"{a.get('n_bar_end_flattens')} |"
            )
    lines.extend(["", "## Pooled", "",
                  f"- Mean control Sharpe: `{report.get('pooled', {}).get('mean_control_sharpe')}`",
                  f"- Mean treatment Sharpe: `{report.get('pooled', {}).get('mean_treatment_sharpe')}`",
                  f"- Residual inventory P&L control: `{report.get('pooled', {}).get('residual_inventory_pnl_usd_control')}`",
                  f"- Residual inventory P&L treatment: `{report.get('pooled', {}).get('residual_inventory_pnl_usd_treatment')}`",
                  "",
                  report.get("note", ""),
                  ""])
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="EVAL-190 Stage-1 inventory-neutral maker replay (no verdict)")
    parser.add_argument("--capture-dir", default=str(DEFAULT_CAPTURE_DIR))
    parser.add_argument("--no-write", action="store_true",
                        help="compute and print; write nothing")
    parser.add_argument("--execute", action="store_true",
                        help="compute and seal the Stage-1 artifact (no verdict)")
    parser.add_argument("--task-label", default=TASK_LABEL)
    parser.add_argument("--allow-stage2-capture-dir", action="store_true",
                        help="explicit Stage-2 authorization for the EVAL-190 gate "
                             "(default: refuse eval190cap* dirs, preserving the "
                             "preregistered Stage-1 peeking guard)")
    args = parser.parse_args(argv)

    try:
        report = run_eval190(
            capture_dir=args.capture_dir, write=not args.no_write,
            task_label=args.task_label,
            allow_stage2_capture_dir=args.allow_stage2_capture_dir)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps({
        "replay_id": report.get("replay_id"),
        "ok": report.get("ok"),
        "generated_at": report.get("generated_at"),
        "is_verdict_rung": report.get("is_verdict_rung"),
        "n_captures": report.get("n_captures"),
        "pooled": report.get("pooled"),
        "written": report.get("written"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

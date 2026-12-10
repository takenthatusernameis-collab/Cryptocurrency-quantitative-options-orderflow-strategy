#!/usr/bin/env python3
"""EVAL-188 Stage-1 discovery replay: toxicity-gated options liquidity provision.

Non-verdict replay of the maker (spread-earning) traded form on existing real
captures, decomposed into three arms on identical bars:
  (i) ungated market-making (always quote, inventory caps only),
 (ii) toxicity-gated market-making (quote only while |tox_z| < Z_GATE; flatten
     inventory while |tox_z| > Z_KILL),
(iii) taker straddle baseline (sealed EVAL-62 mark-path P&L path) for
      decomposition.

First session emits a frozen preregistration artifact (--emit-prereg) BEFORE the
Stage-1 artifact (--execute). The Stage-1 artifact emits no GO/NO-GO: it only
freezes the Stage-2 configuration (gate thresholds, caps, fee schedule, quote
size) from calibration-half evidence. Reuses sealed helpers verbatim
(EVAL-61/EVAL-62/EVAL-64/EVAL-67 builders, EVAL-57 straddle quotes); never edits
src/ or sealed artifacts; never synthetic or relabeled data; paper-only.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, pstdev
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval57_vrp_net_of_cost as e57  # noqa: E402
import scripts.eval61_orderflow_realized_vol_net_of_cost as e61  # noqa: E402
import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402
import scripts.eval64_orderflow_realized_vol_markpath_feasible as e64  # noqa: E402

OUT_DIR = ROOT / "research_state"
DATA_DIR = ROOT / "data" / "raw"
REPORT_ID = "EVAL_188_TOX_GATED_LIQUIDITY_STAGE1"
PREREG_ID = "EVAL_188_TOX_GATED_LIQUIDITY_PREREGISTRATION"
TASK_LABEL = "EVAL188-TOX-GATED-LIQUIDITY-REPLAY"
UNDERLYINGS: Tuple[str, ...] = ("BTC", "ETH")
BAR_SECONDS = 300.0
BAR_MS = int(BAR_SECONDS * 1000)
TOX_SIGNAL = "tox"
ZWINDOW = int(e61.ZWINDOW)
YEAR_BARS = 288 * 365

# Frozen preregistered configuration. Thresholds derive from the sealed EVAL-67
# expanding-z toxicity definition and are fixed before any evaluation-bar
# inspection; the calibration half only instruments behavior.
CONFIG: Dict[str, Any] = {
    "quote_size": 1.0,
    "max_inventory": 2.0,
    "z_gate": 1.5,
    "z_kill": 3.0,
    "hedge_fee_bps": 5.0,
    "maker_fee_bps": 0.0,
    "markout_horizons_s": [60, 300],
    "eval_half": 0.5,
    "bar_seconds": BAR_SECONDS,
    "tox_signal": TOX_SIGNAL,
    "zwindow": ZWINDOW,
    "permutation_seed": 20261126,
    "permutation_reps": 2000,
    "bootstrap_reps": 2000,
    "bootstrap_block": 5,
}

ARMS: Tuple[str, ...] = ("ungated", "gated", "taker_baseline")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _finite(x: Any, default: float = 0.0) -> float:
    try:
        v = float(x)
        return v if math.isfinite(v) else float(default)
    except (TypeError, ValueError):
        return float(default)


def _bar_end(ts: int, bar_ms: int) -> int:
    return ((int(ts) // bar_ms) + 1) * bar_ms


def _sharpe(returns: Sequence[float]) -> float:
    xs = [float(r) for r in returns if r is not None and math.isfinite(r)]
    if len(xs) < 2:
        return 0.0
    sd = pstdev(xs)
    if sd <= 0.0:
        return 0.0
    return mean(xs) / sd * math.sqrt(YEAR_BARS)


def _max_drawdown(values: Sequence[float]) -> float:
    peak = None
    mdd = 0.0
    for v in values:
        v = float(v)
        if peak is None or v > peak:
            peak = v
        else:
            mdd = max(mdd, peak - v)
    return mdd


def _build_states(capture: Dict[str, Any], underlying: str) -> List[Dict[str, Any]]:
    """Causal per-bar records: spot, ATM straddle quotes/mark, spread, z, strike."""
    snapshots = sorted(
        [s for s in (capture.get("surface") or {}).get("snapshots") or []
         if int(s.get("bar_ms") or 0) > 0],
        key=lambda s: int(s.get("bar_ms") or 0),
    )
    snap_by_bar: Dict[int, Dict[str, Any]] = {}
    for snap in snapshots:
        snap_by_bar[int(snap.get("bar_ms") or 0)] = snap

    bar_ends, _closes, tox_list, _imb = e61.toxicity_per_bar(capture, BAR_SECONDS)
    sig_z = e61.expanding_zscore(tox_list, ZWINDOW)

    records: List[Dict[str, Any]] = []
    for i, be in enumerate(bar_ends):
        bar_ms = be - BAR_MS
        snap = snap_by_bar.get(bar_ms)
        if snap is None:
            continue
        spot = _finite(snap.get("spot"), 0.0)
        if spot <= 0.0:
            continue
        quotes = snap.get("quotes") or []
        state_time = datetime.fromtimestamp(be / 1000.0, tz=timezone.utc)
        exp = e62._front_expiry(quotes, state_time)
        if not exp:
            continue
        pick = e57._pick_straddle_quotes(quotes, spot, exp)
        if not pick or not pick.get("valid"):
            continue
        call = pick["call"]
        put = pick["put"]
        straddle_mark = _finite(call.get("mark"), 0.0) + _finite(put.get("mark"), 0.0)
        if straddle_mark <= 0.0:
            continue
        z = float(sig_z[i]) if i < len(sig_z) else 0.0
        records.append({
            "underlying": underlying,
            "bar_ms": int(bar_ms),
            "bar_end": int(be),
            "spot": float(spot),
            "strike": float(pick.get("strike", spot)),
            "expiry": str(exp),
            "call_bid": _finite(call.get("bid"), 0.0),
            "call_ask": _finite(call.get("ask"), 0.0),
            "call_mark": _finite(call.get("mark"), 0.0),
            "put_bid": _finite(put.get("bid"), 0.0),
            "put_ask": _finite(put.get("ask"), 0.0),
            "put_mark": _finite(put.get("mark"), 0.0),
            "straddle_mark": float(straddle_mark),
            "spread_usd": float(pick.get("spread_usd", 0.0)),
            "straddle_delta": 0.0,
            "signal_z": float(z),
        })

    for rec in records:
        snap = snap_by_bar.get(rec["bar_ms"])
        quotes = snap.get("quotes") or []
        state_time = datetime.fromtimestamp(rec["bar_end"] / 1000.0, tz=timezone.utc)
        spot = rec["spot"]
        pick = e57._pick_straddle_quotes(quotes, spot, rec["expiry"])
        delta = 0.0
        ok = True
        for key in ("call", "put"):
            q = pick[key]
            g = e57._iv_and_greeks(
                _finite(q.get("mark"), 0.0), _finite(q.get("bid"), 0.0),
                _finite(q.get("ask"), 0.0), spot, _finite(q.get("strike"), 0.0),
                q.get("expiry"), state_time,
                str(q.get("option_type") or key).lower(),
            )
            if g is None:
                ok = False
                break
            delta += float(g["delta"])
        rec["straddle_delta"] = delta if ok else 0.0
    return records


def _index_trades(capture: Dict[str, Any]) -> Dict[int, List[Dict[str, Any]]]:
    """Real option trades indexed by bar-end (aggressive, price+size present)."""
    by_bar: Dict[int, List[Dict[str, Any]]] = {}
    for t in capture.get("option_trades") or []:
        try:
            ts = int(t.get("ts") or 0)
            amt = abs(float(t.get("amount") or 0.0))
            px = float(t.get("price") or 0.0)
        except (TypeError, ValueError):
            continue
        if amt <= 0 or px <= 0 or ts <= 0:
            continue
        by_bar.setdefault(_bar_end(ts, BAR_MS), []).append(t)
    for be in by_bar:
        by_bar[be].sort(key=lambda t: int(t.get("ts") or 0))
    return by_bar


def _match_leg(trade: Dict[str, Any], rec: Dict[str, Any], key: str) -> bool:
    try:
        strike = float(trade.get("strike") or 0.0)
    except (TypeError, ValueError):
        return False
    if abs(strike - rec["strike"]) > 1e-9:
        return False
    if str(trade.get("expiry") or "")[:10] != str(rec["expiry"])[:10]:
        return False
    if str(trade.get("option_type") or "").lower() != key:
        return False
    trade_underlying = str(trade.get("underlying") or "").upper()
    if not trade_underlying:
        trade_underlying = str(trade.get("instrument") or "").split("-")[0].upper()
    return trade_underlying == rec["underlying"].upper()


def _simulate(
    records: List[Dict[str, Any]],
    trades_by_bar: Dict[int, List[Dict[str, Any]]],
    arm: str,
    cfg: Dict[str, Any],
) -> Dict[str, Any]:
    qsize = float(cfg["quote_size"])
    max_inv = float(cfg["max_inventory"])
    z_gate = float(cfg["z_gate"])
    z_kill = float(cfg["z_kill"])
    hedge_fee_bps = float(cfg["hedge_fee_bps"])
    maker_fee_bps = float(cfg["maker_fee_bps"])
    horizons = [int(h) for h in cfg["markout_horizons_s"]]
    gated = arm == "gated"

    n = len(records)
    empty = _empty_arm()
    if n < 2:
        return empty

    pos = 0.0
    hedge = 0.0
    cash = 0.0
    spread_captured = 0.0
    hedge_fees = 0.0
    maker_fees = 0.0
    n_fills = 0
    n_fills_call = 0
    n_fills_put = 0
    n_withdraw = 0
    n_flattens = 0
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

        quote_allowed = True
        if gated:
            if abs(z) > z_kill:
                n_flattens += 1
                cash += pos * mark * spot
                pos = 0.0
                quote_allowed = False
            elif abs(z) >= z_gate:
                n_withdraw += 1
                quote_allowed = False

        if quote_allowed:
            long_cap = max_inv - pos
            short_cap = max_inv + pos
            for t in trades_by_bar.get(be, []):
                direction = str(t.get("direction") or "").lower()
                amt = abs(float(t.get("amount") or 0.0))
                px = float(t.get("price") or 0.0)
                opt = str(t.get("option_type") or "").lower()
                if opt not in ("call", "put") or not _match_leg(t, rec, opt):
                    continue
                bid = rec[f"{opt}_bid"]
                ask = rec[f"{opt}_ask"]
                lm = rec[f"{opt}_mark"]
                if lm <= 0.0 or bid <= 0.0 or ask <= 0.0:
                    continue
                if direction == "sell" and px <= bid and long_cap > 0.0:
                    size = min(amt, qsize, long_cap)
                    if size <= 0.0:
                        continue
                    pos += size
                    long_cap -= size
                    capture_here = (lm - bid) * spot * size
                    cash += capture_here
                    spread_captured += capture_here
                    maker_fees += bid * spot * size * maker_fee_bps / 1e4
                    n_fills += 1
                    if opt == "call":
                        n_fills_call += 1
                    else:
                        n_fills_put += 1
                    fills.append({
                        "bar": k, "leg": opt, "side": "buy",
                        "price": float(bid), "mark": float(lm),
                        "size": float(size), "spot": float(spot),
                    })
                elif direction == "buy" and px >= ask and short_cap > 0.0:
                    size = min(amt, qsize, short_cap)
                    if size <= 0.0:
                        continue
                    pos -= size
                    short_cap -= size
                    capture_here = (ask - lm) * spot * size
                    cash += capture_here
                    spread_captured += capture_here
                    maker_fees += ask * spot * size * maker_fee_bps / 1e4
                    n_fills += 1
                    if opt == "call":
                        n_fills_call += 1
                    else:
                        n_fills_put += 1
                    fills.append({
                        "bar": k, "leg": opt, "side": "sell",
                        "price": float(ask), "mark": float(lm),
                        "size": float(size), "spot": float(spot),
                    })

        target = -pos * float(rec["straddle_delta"])
        hedge_fees += abs(target - hedge) * spot * hedge_fee_bps / 1e4
        hedge = target

        d_spot = spot - prev_spot if prev_spot is not None else 0.0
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

    return {
        "n_bars": n,
        "n_fills": n_fills,
        "n_fills_call": n_fills_call,
        "n_fills_put": n_fills_put,
        "n_quote_withdrawn": n_withdraw,
        "n_inventory_flattens": n_flattens,
        "gross_spread_usd": round(spread_captured, 6),
        "hedge_fees_usd": round(hedge_fees, 6),
        "maker_fees_usd": round(maker_fees, 6),
        "net_pnl_usd": round(cash, 6),
        "net_sharpe": round(_sharpe(eval_rets), 6),
        "max_drawdown_usd": round(_max_drawdown(eval_bv), 6),
        "n_nonzero_return_bars": sum(1 for r in eval_rets if abs(r) > 1e-12),
        "markout_bps": {str(h): round(mean(v), 4) if v else 0.0
                        for h, v in markouts.items()},
        "markout_n": {str(h): len(v) for h, v in markouts.items()},
        "eval_returns": [round(r, 10) for r in eval_rets],
    }


def _empty_arm() -> Dict[str, Any]:
    return {
        "n_bars": 0, "n_fills": 0, "n_fills_call": 0, "n_fills_put": 0,
        "n_quote_withdrawn": 0, "n_inventory_flattens": 0,
        "gross_spread_usd": 0.0, "hedge_fees_usd": 0.0, "maker_fees_usd": 0.0,
        "net_pnl_usd": 0.0, "net_sharpe": 0.0, "max_drawdown_usd": 0.0,
        "n_nonzero_return_bars": 0,
        "markout_bps": {"60": 0.0, "300": 0.0},
        "markout_n": {"60": 0, "300": 0},
        "eval_returns": [],
    }


def _taker_baseline(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Sealed EVAL-62 mark-path P&L path (arm iii decomposition reference)."""
    states = []
    for rec in records:
        z = rec["signal_z"]
        states.append({
            "bar_ms": rec["bar_ms"], "spot": rec["spot"],
            "straddle_mark": rec["straddle_mark"],
            "straddle_delta": rec["straddle_delta"],
            "spread_usd": rec["spread_usd"],
            "signal_z": z,
            "exposure": 1.0,
            "side": 1 if z > 1e-9 else (-1 if z < -1e-9 else 0),
        })
    mp = e62.markpath_returns(states, hedge_fee_bps=float(CONFIG["hedge_fee_bps"]))
    rets = mp["returns"]
    n = len(records)
    eval_start = int(n * (1.0 - float(CONFIG["eval_half"])))
    eval_rets = [r for i, r in enumerate(rets) if i >= eval_start]
    acc = 0.0
    spot = records[0]["spot"] if records else 1.0
    bv = [0.0]
    for r in rets:
        acc += r * spot
        bv.append(acc)
    eval_bv = bv[eval_start:] if eval_start < len(bv) else []
    return {
        "n_bars": n,
        "n_fills": mp["nonzero"],
        "n_fills_call": 0, "n_fills_put": 0,
        "n_quote_withdrawn": 0, "n_inventory_flattens": 0,
        "gross_spread_usd": 0.0,
        "hedge_fees_usd": 0.0, "maker_fees_usd": 0.0,
        "net_pnl_usd": round(acc, 6),
        "net_sharpe": round(_sharpe(eval_rets), 6),
        "max_drawdown_usd": round(_max_drawdown(eval_bv), 6),
        "n_nonzero_return_bars": mp["nonzero"],
        "markout_bps": {"60": 0.0, "300": 0.0},
        "markout_n": {"60": 0, "300": 0},
        "n_hedge_rebalances": mp["n_hedge_rebalances"],
        "n_side_flips": mp["n_side_flips"],
        "eval_returns": [round(r, 10) for r in eval_rets],
    }


def _permutation_test(diffs: Sequence[float], seed: int, reps: int) -> Dict[str, Any]:
    xs = [float(d) for d in diffs if d is not None and math.isfinite(d)]
    if not xs:
        return {"observed_mean_diff": 0.0, "p_value": 1.0, "reps": reps}
    obs = mean(xs)
    rng = random.Random(seed)
    n_ge = 0
    for _ in range(reps):
        signs = [1.0 if rng.random() < 0.5 else -1.0 for _ in xs]
        perm = mean(s * x for s, x in zip(signs, xs))
        if perm >= obs:
            n_ge += 1
    return {"observed_mean_diff": round(obs, 8), "p_value": round((1 + n_ge) / (1 + reps), 8), "reps": reps}


def _bootstrap_ci(returns: Sequence[float], seed: int, reps: int, block: int) -> List[float]:
    xs = [float(r) for r in returns if r is not None and math.isfinite(r)]
    if len(xs) < 2:
        return [0.0, 0.0]
    rng = random.Random(seed + 1)
    n = len(xs)
    means: List[float] = []
    for _ in range(reps):
        sample: List[float] = []
        while len(sample) < n:
            start = rng.randint(0, max(0, n - block))
            sample.extend(xs[start:start + block])
        means.append(mean(sample[:n]))
    means.sort()
    lo_idx = max(0, int(round(0.025 * (reps - 1))))
    hi_idx = min(reps - 1, int(round(0.975 * (reps - 1))))
    return [round(means[lo_idx], 8), round(means[hi_idx], 8)]


def _close_prices(capture: Dict[str, Any]) -> Dict[int, float]:
    closes: Dict[int, float] = {}
    for c in capture.get("perp_candles") or []:
        try:
            ts = int(c.get("ts") or 0)
            px = float(c.get("close") or 0.0)
        except (TypeError, ValueError):
            continue
        if ts <= 0 or px <= 0:
            continue
        closes[_bar_end(ts, BAR_MS)] = px
    return closes


def run_eval188(
    *,
    capture_dir: str = str(DATA_DIR),
    write: bool = True,
    task_label: str = TASK_LABEL,
) -> Dict[str, Any]:
    generated_at = _utc_now_iso()
    root = Path(capture_dir)
    captures: List[Dict[str, Any]] = []
    for path in sorted(root.glob("**/three_way_*.json")):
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
        records = _build_states(payload, underlying)
        trades_by_bar = _index_trades(payload)
        n = len(records)
        eval_start = int(n * (1.0 - float(CONFIG["eval_half"])))

        arms: Dict[str, Dict[str, Any]] = {}
        for arm in ("ungated", "gated"):
            arms[arm] = _simulate(records, trades_by_bar, arm, CONFIG)
        arms["taker_baseline"] = _taker_baseline(records)

        ung_rets = arms["ungated"].get("eval_returns") or []
        gat_rets = arms["gated"].get("eval_returns") or []
        diffs = [g - u for g, u in zip(gat_rets, ung_rets)]
        comparison = {
            "paired_permutation_gated_vs_ungated": _permutation_test(
                diffs, int(CONFIG["permutation_seed"]), int(CONFIG["permutation_reps"])),
            "block_bootstrap_ci_gated_mean_return": _bootstrap_ci(
                gat_rets, int(CONFIG["permutation_seed"]), int(CONFIG["bootstrap_reps"]),
                int(CONFIG["bootstrap_block"])),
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
            "mean_ungated_sharpe": round(
                mean([c["arms"]["ungated"]["net_sharpe"] for c in per_capture]), 6)
            if per_capture else 0.0,
            "mean_gated_sharpe": round(
                mean([c["arms"]["gated"]["net_sharpe"] for c in per_capture]), 6)
            if per_capture else 0.0,
        },
        "stage2_config_frozen": {
            "z_gate": CONFIG["z_gate"], "z_kill": CONFIG["z_kill"],
            "quote_size": CONFIG["quote_size"], "max_inventory": CONFIG["max_inventory"],
            "hedge_fee_bps": CONFIG["hedge_fee_bps"], "maker_fee_bps": CONFIG["maker_fee_bps"],
            "markout_horizons_s": CONFIG["markout_horizons_s"],
        },
        "note": (
            "EVAL-188 Stage-1 discovery replay. Emits no GO/NO-GO verdict. Freezes the "
            "Stage-2 configuration (gate thresholds, caps, fee schedule, quote size) from "
            "calibration-half evidence only; thresholds derive from the sealed EVAL-67 "
            "expanding-z toxicity definition and are never tuned on evaluation bars."
        ),
    }

    if not write:
        return report

    written = e62._seal(REPORT_ID, report, _build_stage1_md)
    report["written"] = written
    return report


def _build_stage1_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['report_id']} - EVAL-188 Stage-1 discovery replay (no verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Captures: `{report.get('n_captures')}`, underlyings: `{report.get('underlyings')}`",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        "",
        "## Frozen Stage-2 configuration (calibration-half evidence only)",
        "",
        "| key | value |",
        "|---|---|",
    ]
    for key, value in report.get("stage2_config_frozen", {}).items():
        lines.append(f"| {key} | {value} |")
    lines.extend(["", "## Per capture x underlying", "",
                  "| capture | underlying | floor_ok | arm | n_fills | net_sharpe | mdd_usd | markout_300_bps |",
                  "|---|---|---|---|---|---|---|---|"])
    for cap in report.get("captures") or []:
        for arm in ARMS:
            a = cap.get("arms", {}).get(arm, {})
            lines.append(
                f"| {cap.get('capture')} | {cap.get('underlying')} | "
                f"{cap.get('floor', {}).get('ok')} | {arm} | {a.get('n_fills')} | "
                f"{a.get('net_sharpe')} | {a.get('max_drawdown_usd')} | "
                f"{a.get('markout_bps', {}).get('300')} |"
            )
    lines.extend(["", "## Pooled", "",
                  f"- Mean ungated Sharpe: `{report.get('pooled', {}).get('mean_ungated_sharpe')}`",
                  f"- Mean gated Sharpe: `{report.get('pooled', {}).get('mean_gated_sharpe')}`",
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
            "Earning the ATM-straddle spread as a maker, gated by sealed EVAL-67 "
            "options order-flow toxicity, turns an execution cost that killed every "
            "sealed taker form (EVAL-69/184/185/186) into revenue. The gated arm "
            "quotes only when adverse-selection risk is low and flattens on toxicity "
            "spikes; net-of-cost Sharpe > 0 on both underlyings (pooled) is the "
            "Stage-2 GO bar."
        ),
        "stage1_spec": (
            "Replay quotes at the real snapshot ATM straddle bid/ask (front expiry, "
            "common strike nearest spot). A fill occurs only when a real aggressor "
            "option trade in the capture crosses our posted quote at our quote price "
            "(conservative crossing rule). Delta-hedge on the perpetual 5m bars at the "
            "preregistered taker fee; mark-to-mid exit. Chronological split per "
            "capture: first 50% calibration-inspection only, second 50% evaluation; no "
            "threshold tuning on evaluation bars. Stage-1 emits no GO/NO-GO."
        ),
        "go_bar_stage2": (
            "Gated arm net-of-cost Sharpe > 0 on BTC and ETH and pooled; paired "
            "permutation p < 0.05 (gated > ungated); block-bootstrap 95% CI lower > 0; "
            "nonzero fills > 0; max drawdown <= 0.20; EVAL-64 floor + strict forward "
            "disjointness on the Stage-2 capture."
        ),
        "note": "Preregistration frozen before Stage-1 evaluation outputs are inspected.",
    }


def _build_prereg_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['prereg_id']} - EVAL-188 toxicity-gated liquidity provision preregistration",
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
        description="EVAL-188 Stage-1 toxicity-gated liquidity-provision discovery replay")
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
    report = run_eval188(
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

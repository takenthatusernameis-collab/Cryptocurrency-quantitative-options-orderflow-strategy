#!/usr/bin/env python3
"""FOCUS-20261229 BTC options order-flow Stage-1 replay (no verdict).

Frozen preregistration: ``research_state/FOCUS_20261229_BTC_OPTIONS_OFLOW_
PREREGISTRATION_20261229T032407Z.{json,md}`` (minted 2026-12-29T03:24:07Z
after the EVAL-190 STRUCTURAL_BLOCKED closure). This is a fresh, non-verdict
Stage-1 replay for the repo-name priority ``Cryptocurrency-quantitative-
options-orderflow-strategy`` → crypto options SURFACE (Deribit) + OPTIONS VENUE
ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data, strict
forward/disjoint evidence, paper-only.

Scope
-----
Stage-1 builds the replay/feature/label pipeline on SEALED captures only and
emits diagnostics. It never emits GO/NO-GO, never tunes a frozen config
value, and never reads a Stage-2 capture. The Stage-2 verdict (if any) lives
in a future frozen-contract gate on a fresh, strictly-forward, disjoint real
BTC three-way capture; this script mechanically refuses every capture dir that
is not on the sealed-fixture allowlist below, so a Stage-2 directory cannot
leak into Stage-1.

Frozen config (verbatim from the preregistration; any edit requires a new
stamped preregistration built before its Stage-2 window opens):

- features: ``ofi``, ``toxicity_z``, ``trade_size_sign``, ``cross_venue_basis``
- labels: ``fwd_300s_atm_iv_change``, ``fwd_900s_rv_change``,
  ``fwd_900s_hedging_demand_proxy``
- bar 300s; eval_half 0.5; zwindow 20; permutation seed 20261126;
  permutation reps 2000; bootstrap reps 2000; bootstrap block 5;
  min evaluation bars 200; purge/embargo 900s; train/valid/test
  0.50/0.25/0.25 with purge gaps.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval61_orderflow_realized_vol_net_of_cost as e61  # noqa: E402
import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402

DATA_DIR = ROOT / "data" / "raw"
RS_DIR = ROOT / "research_state"

REPORT_ID = "FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1_REPLAY"
REPLAY_ID = REPORT_ID
PREREG_ID = "FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1"
PREREG_STAMP = "20261229T032407Z"
TASK_LABEL = "FOCUS20261229-BTC-OF-ORDER-FLOW-STAGE1"

BAR_SECONDS = 300.0
EVAL_HALF = 0.5
ZWINDOW = 20
PERMUTATION_SEED = 20261126
PERMUTATION_REPS = 2000
BOOTSTRAP_REPS = 2000
BOOTSTRAP_BLOCK = 5
MIN_EVALUATION_BARS = 200
PURGE_EMBARGO_SECONDS = 900.0
PURGE_BARS = int(PURGE_EMBARGO_SECONDS / BAR_SECONDS)
TRAIN_FRAC, VALID_FRAC, TEST_FRAC = 0.50, 0.25, 0.25

FEATURES: Tuple[str, ...] = (
    "ofi",
    "toxicity_z",
    "trade_size_sign",
    "cross_venue_basis",
)
LABELS: Tuple[str, ...] = (
    "fwd_300s_atm_iv_change",
    "fwd_900s_rv_change",
    "fwd_900s_hedging_demand_proxy",
)

# Sealed-fixture allowlist. Stage-1 reads only these historical captures; any
# other directory (including a fresh Stage-2 capture) is refused. cap2/cap3
# BTC are included as Stage-1 fixtures; their empty ETH legs are skipped.
FIXTURE_DIRS: Tuple[str, ...] = (
    "data/raw/eval67",
    "data/raw/eval68",
    "data/raw/eval190cap",
    "data/raw/eval190cap2",
)

UNDERLYING = "BTC"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _stamp_for_filename(iso_ts: str) -> str:
    return iso_ts.replace("-", "").replace(":", "").replace(".", "")


def _finite(value: Any, default: float = 0.0) -> float:
    try:
        out = float(value)
    except (TypeError, ValueError):
        return float(default)
    return out if math.isfinite(out) else float(default)


def _parse_iso_utc(value: Any) -> Optional[datetime]:
    text = str(value or "").strip()
    if not text:
        return None
    if "T" not in text:
        text = text + "T08:00:00Z"
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _rows(value: Any) -> List[Dict[str, Any]]:
    return [row for row in (value or []) if isinstance(row, dict)] if isinstance(value, list) else []


def _dict(value: Any) -> Dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _bar_end(ts_ms: int, bar_ms: int) -> int:
    return ((int(ts_ms) // bar_ms) + 1) * bar_ms


def _median(values: Sequence[float]) -> Optional[float]:
    vals = sorted(float(v) for v in values if math.isfinite(float(v)))
    if not vals:
        return None
    mid = len(vals) // 2
    if len(vals) % 2:
        return vals[mid]
    return 0.5 * (vals[mid - 1] + vals[mid])


def _pearson(xs: Sequence[float], ys: Sequence[float]) -> float:
    n = min(len(xs), len(ys))
    if n < 3:
        return 0.0
    mx = sum(xs[:n]) / n
    my = sum(ys[:n]) / n
    cov = sum((xs[i] - mx) * (ys[i] - my) for i in range(n))
    vx = sum((x - mx) ** 2 for x in xs[:n])
    vy = sum((y - my) ** 2 for y in ys[:n])
    if vx <= 0.0 or vy <= 0.0:
        return 0.0
    return max(-1.0, min(1.0, cov / math.sqrt(vx * vy)))


def _rank(values: Sequence[float]) -> List[float]:
    """Average-rank transform (ties receive mean rank)."""
    indexed = sorted(enumerate(float(v) for v in values), key=lambda pair: pair[1])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg
        i = j + 1
    return ranks


def _rank_ic(xs: Sequence[float], ys: Sequence[float]) -> float:
    return _pearson(_rank(xs), _rank(ys))


def _purged_splits(n: int, *, eval_half: float = EVAL_HALF,
                   purge_bars: int = PURGE_BARS) -> Dict[str, Tuple[int, int]]:
    """Train/valid/test ranges with a purge gap between each adjacent split.

    Ranges are half-open ``[start, end)``. The gaps are the 900s embargo/purge
    so no label crossing a split boundary can leak across it.
    """
    if n <= 0:
        return {"train": (0, 0), "valid": (0, 0), "test": (0, 0)}
    train_end = int(n * eval_half)
    valid_end = int(n * (eval_half + 0.25))
    train_start = 0
    train_stop = max(train_start, train_end - purge_bars)
    valid_start = max(train_stop, train_end + purge_bars)
    valid_stop = max(valid_start, valid_end - purge_bars)
    test_start = max(valid_stop, valid_end + purge_bars)
    test_stop = n
    return {
        "train": (train_start, train_stop),
        "valid": (valid_start, valid_stop),
        "test": (test_start, test_stop),
    }


def _block_bootstrap_ic(rx: Sequence[float], ry: Sequence[float], *,
                       reps: int = BOOTSTRAP_REPS, block: int = BOOTSTRAP_BLOCK,
                       seed: int = PERMUTATION_SEED) -> Dict[str, Any]:
    """Moving-block bootstrap CI for the rank IC (resample index blocks)."""
    n = len(rx)
    if n < 3 or block < 1:
        return {"ic": _rank_ic(rx, ry), "ci_low": 0.0, "ci_high": 0.0,
                "reps": 0, "block": block, "note": "insufficient bars"}
    rng = random.Random(seed)
    n_blocks = max(1, int(math.ceil(n / block)))
    draws: List[float] = []
    for _ in range(max(1, reps)):
        picked: List[int] = []
        for _b in range(n_blocks):
            start = rng.randrange(0, max(1, n - block + 1))
            picked.extend(range(start, min(start + block, n)))
        if len(picked) > n:
            picked = picked[:n]
        if len(picked) < 3:
            continue
        draws.append(_pearson([rx[i] for i in picked], [ry[i] for i in picked]))
    if not draws:
        return {"ic": _rank_ic(rx, ry), "ci_low": 0.0, "ci_high": 0.0,
                "reps": 0, "block": block, "note": "insufficient bars"}
    draws_sorted = sorted(draws)
    lo = draws_sorted[int(0.025 * (len(draws_sorted) - 1))]
    hi = draws_sorted[int(0.975 * (len(draws_sorted) - 1))]
    return {"ic": _rank_ic(rx, ry), "ci_low": lo, "ci_high": hi,
            "reps": len(draws), "block": block, "note": ""}


def _block_permutation_p(rx: Sequence[float], ry: Sequence[float], *,
                        reps: int = PERMUTATION_REPS, block: int = BOOTSTRAP_BLOCK,
                        seed: int = PERMUTATION_SEED) -> Dict[str, Any]:
    """One-sided block-permutation p-value for IC > 0 (permutes label blocks)."""
    n = len(rx)
    observed = _rank_ic(rx, ry)
    if n < 3 or block < 1:
        return {"ic": observed, "p_one_sided": 1.0, "reps": 0,
                "block": block, "note": "insufficient bars"}
    rng = random.Random(seed)
    n_blocks = max(1, int(math.ceil(n / block)))
    block_starts = list(range(0, n, block))
    exceeds = 0
    used = 0
    for _ in range(max(1, reps)):
        order = list(range(len(block_starts)))
        rng.shuffle(order)
        permuted: List[float] = []
        for b in order:
            start = block_starts[b]
            end = min(start + block, n)
            permuted.extend(ry[start:end])
        if len(permuted) < n:
            permuted.extend(ry[: n - len(permuted)])
        stat = _pearson(rx, permuted)
        used += 1
        if stat >= observed:
            exceeds += 1
    p = (1 + exceeds) / (used + 1)
    return {"ic": observed, "p_one_sided": p, "reps": used,
            "block": block, "note": ""}


def _build_panel(capture: Dict[str, Any]) -> Dict[str, Any]:
    """Build the causal 300s feature/label panel from one sealed capture.

    Features are expanding z-scores (window 20, min 5, causal). Labels are
    forward changes: ATM IV over the next 300s, 900s realized-volatility change,
    and ATM option-notional (hedging-demand proxy) change over 900s.
    """
    bar_ms = int(BAR_SECONDS * 1000)
    bar_ends, closes, tox, imb = e61.toxicity_per_bar(capture, BAR_SECONDS)
    option_trades = _rows(capture.get("option_trades"))
    okx_trades = _rows(capture.get("okx_perp_trades"))

    signed_notional: Dict[int, float] = {be: 0.0 for be in bar_ends}
    atm_iv: Dict[int, Optional[float]] = {be: None for be in bar_ends}
    atm_notional: Dict[int, float] = {be: 0.0 for be in bar_ends}
    okx_notional: Dict[int, float] = {be: 0.0 for be in bar_ends}
    okx_size: Dict[int, float] = {be: 0.0 for be in bar_ends}

    trades_by_bar: Dict[int, List[Dict[str, Any]]] = {be: [] for be in bar_ends}
    for trade in option_trades:
        try:
            ts = int(trade.get("ts") or 0)
            amount = abs(float(trade.get("amount") or 0.0))
            index_price = float(trade.get("index_price") or 0.0)
        except (TypeError, ValueError):
            continue
        if ts <= 0 or amount <= 0.0 or index_price <= 0.0:
            continue
        be = _bar_end(ts, bar_ms)
        if be not in signed_notional:
            continue
        direction = str(trade.get("direction") or "").lower()
        signed = amount * index_price if direction == "buy" else (
            -amount * index_price if direction == "sell" else 0.0
        )
        signed_notional[be] += signed
        trades_by_bar[be].append(trade)

    for trade in okx_trades:
        try:
            ts = int(trade.get("ts") or 0)
            px = float(trade.get("px") or 0.0)
            sz = float(trade.get("sz") or 0.0)
        except (TypeError, ValueError):
            continue
        if ts <= 0 or px <= 0.0 or sz <= 0.0:
            continue
        be = _bar_end(ts, bar_ms)
        if be not in okx_notional:
            continue
        okx_notional[be] += px * sz
        okx_size[be] += sz

    for be, trades in trades_by_bar.items():
        bar_dt = datetime.fromtimestamp(be / 1000.0, tz=timezone.utc)
        candidates: List[Tuple[datetime, Dict[str, Any]]] = []
        for trade in trades:
            expiry = _parse_iso_utc(trade.get("expiry"))
            if expiry is not None and expiry > bar_dt:
                candidates.append((expiry, trade))
        front_dt = min((item[0] for item in candidates), default=None)
        pool = [item[1] for item in candidates if item[0] == front_dt] if front_dt else []
        if not pool:
            # Fallback: any expiry, nearest-2% strikes, so a sparse bar still
            # contributes an ATM IV diagnostic rather than silently dropping.
            pool = trades
        atm: List[Dict[str, Any]] = []
        for trade in pool:
            try:
                strike = float(trade.get("strike") or 0.0)
                index_price = float(trade.get("index_price") or 0.0)
                iv = float(trade.get("iv") or 0.0)
            except (TypeError, ValueError):
                continue
            if index_price <= 0.0 or strike <= 0.0 or iv <= 0.0:
                continue
            if abs(strike - index_price) / index_price <= 0.02:
                atm.append(trade)
        if not atm:
            # Sparse-bar fallback: the single nearest-strike trade with a valid
            # IV (any expiry) so the bar still contributes an ATM diagnostic
            # instead of silently dropping. The frozen endpoint remains the
            # 300s ATM IV change; this only affects which sparse trade is used.
            best: Optional[Dict[str, Any]] = None
            best_dist = float("inf")
            for trade in trades:
                try:
                    strike = float(trade.get("strike") or 0.0)
                    index_price = float(trade.get("index_price") or 0.0)
                    iv = float(trade.get("iv") or 0.0)
                except (TypeError, ValueError):
                    continue
                if index_price <= 0.0 or strike <= 0.0 or iv <= 0.0:
                    continue
                dist = abs(strike - index_price) / index_price
                if dist < best_dist:
                    best_dist = dist
                    best = trade
            if best is not None:
                atm = [best]
        if atm:
            ivs = [_finite(t.get("iv"), 0.0) for t in atm]
            atm_iv[be] = _median([v for v in ivs if v > 0.0])
            atm_notional[be] = sum(
                _finite(t.get("amount"), 0.0) * _finite(t.get("index_price"), 0.0)
                for t in atm
            )

    # 900s realized volatility from the last four perp closes (three 300s returns).
    closes_sorted = sorted((be, float(px)) for be, px in closes.items() if px > 0.0)
    rv900: Dict[int, Optional[float]] = {}
    for idx, (be, _) in enumerate(closes_sorted):
        if idx < 3:
            rv900[be] = None
            continue
        window = [px for _, px in closes_sorted[idx - 3: idx + 1]]
        rets = [math.log(window[j + 1] / window[j]) for j in range(len(window) - 1)]
        rv900[be] = math.sqrt(sum(r * r for r in rets) / len(rets))

    ofi_raw = [float(v) for v in imb]
    tox_raw = [float(v) for v in tox]
    size_raw = [signed_notional.get(be, 0.0) for be in bar_ends]
    basis_raw: List[float] = []
    for be in bar_ends:
        okx_mid = (okx_notional[be] / okx_size[be]) if okx_size.get(be, 0.0) > 0.0 else 0.0
        deribit_close = float(closes.get(be, 0.0))
        basis_raw.append(okx_mid - deribit_close if okx_mid > 0.0 and deribit_close > 0.0 else 0.0)

    ofi_z = e61.expanding_zscore(ofi_raw, ZWINDOW)
    tox_z = e61.expanding_zscore(tox_raw, ZWINDOW)
    size_z = e61.expanding_zscore(size_raw, ZWINDOW)
    basis_z = e61.expanding_zscore(basis_raw, ZWINDOW)

    rows: List[Dict[str, Any]] = []
    for idx, be in enumerate(bar_ends):
        row: Dict[str, Any] = {
            "bar_end": int(be),
            "ofi": float(ofi_z[idx]),
            "toxicity_z": float(tox_z[idx]),
            "trade_size_sign": float(size_z[idx]),
            "cross_venue_basis": float(basis_z[idx]),
            "atm_iv": atm_iv.get(be),
            "rv900": rv900.get(be),
            "atm_notional": float(atm_notional.get(be, 0.0)),
        }
        nxt = idx + 1
        be_nxt = bar_ends[nxt] if nxt < len(bar_ends) else None
        row["fwd_300s_atm_iv_change"] = (
            float(atm_iv[be_nxt] - atm_iv[be])
            if be_nxt is not None and atm_iv.get(be_nxt) is not None and atm_iv.get(be) is not None
            else None
        )
        idx3 = idx + 3
        be3 = bar_ends[idx3] if idx3 < len(bar_ends) else None
        row["fwd_900s_rv_change"] = (
            float(rv900[be3] - rv900[be])
            if be3 is not None and rv900.get(be3) is not None and rv900.get(be) is not None
            else None
        )
        row["fwd_900s_hedging_demand_proxy"] = (
            float(atm_notional[be3] - atm_notional[be])
            if be3 is not None
            else None
        )
        rows.append(row)
    return {"rows": rows, "n_bars": len(rows)}


def _endpoint_diagnostics(rows: Sequence[Dict[str, Any]], *,
                         feature: str, label: str,
                         splits: Dict[str, Tuple[int, int]]) -> Dict[str, Any]:
    test_start, test_stop = splits["test"]
    xs: List[float] = []
    ys: List[float] = []
    for idx in range(test_start, min(test_stop, len(rows))):
        x = rows[idx].get(feature)
        y = rows[idx].get(label)
        if x is None or y is None:
            continue
        xf, yf = _finite(x, None), _finite(y, None)
        if xf is None or yf is None:
            continue
        xs.append(xf)
        ys.append(yf)
    if len(xs) < 3:
        return {"feature": feature, "label": label, "n": len(xs),
                "ic": 0.0, "p_one_sided": 1.0, "bootstrap_ci": [0.0, 0.0],
                "note": "insufficient paired test bars"}
    rx = _rank(xs)
    ry = _rank(ys)
    boot = _block_bootstrap_ic(rx, ry)
    perm = _block_permutation_p(rx, ry)
    return {
        "feature": feature,
        "label": label,
        "n": len(xs),
        "ic": _finite(perm["ic"]),
        "p_one_sided": _finite(perm["p_one_sided"], 1.0),
        "bootstrap_ci": [_finite(boot["ci_low"]), _finite(boot["ci_high"])],
        "bootstrap_reps": int(boot.get("reps") or 0),
        "permutation_reps": int(perm.get("reps") or 0),
        "block": BOOTSTRAP_BLOCK,
        "note": str(perm.get("note") or boot.get("note") or ""),
    }


def _capture_payload(path: Path) -> Optional[Dict[str, Any]]:
    try:
        payload = json.loads(path.read_text())
    except Exception:  # noqa: BLE001
        return None
    return payload if isinstance(payload, dict) else None


def _sealed_fixtures() -> List[Path]:
    paths: List[Path] = []
    for rel in FIXTURE_DIRS:
        root = ROOT / rel
        if not root.is_dir():
            continue
        for path in sorted(root.glob("three_way_*.json")):
            if not path.is_file():
                continue
            payload = _capture_payload(path)
            if payload is None:
                continue
            if str(payload.get("underlying") or "").upper() != UNDERLYING:
                continue
            if len(_rows(payload.get("option_trades"))) == 0:
                continue
            paths.append(path)
    return paths


def run_stage1(capture_paths: Sequence[Path], *, write: bool = False,
               task_label: str = TASK_LABEL) -> Dict[str, Any]:
    generated_at = _utc_now_iso()
    captures: List[Dict[str, Any]] = []
    errors: List[str] = []
    for path in capture_paths:
        payload = _capture_payload(path)
        if payload is None:
            errors.append(f"{path}: json_parse_error")
            continue
        try:
            panel = _build_panel(payload)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path}: {exc!r}")
            continue
        rows = panel["rows"]
        splits = _purged_splits(len(rows))
        n_test = max(0, splits["test"][1] - splits["test"][0])
        endpoints: Dict[str, Dict[str, Any]] = {}
        for feature in FEATURES:
            endpoints[feature] = {}
            for label in LABELS:
                endpoints[feature][label] = _endpoint_diagnostics(
                    rows, feature=feature, label=label, splits=splits
                )
        primary = endpoints["ofi"]["fwd_300s_atm_iv_change"]
        primary_n = int(primary.get("n") or 0)
        captures.append({
            "capture": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            "underlying": str(payload.get("underlying") or UNDERLYING),
            "window_start": payload.get("window_start"),
            "window_end": payload.get("window_end"),
            "n_bars": panel["n_bars"],
            "n_test_bars": n_test,
            "primary_n": primary_n,
            "splits": {k: list(v) for k, v in splits.items()},
            "endpoints": endpoints,
            "powered": bool(primary_n >= MIN_EVALUATION_BARS),
        })

    powered_captures = [c for c in captures if c["powered"]]
    primary_ic: List[float] = []
    endpoint_medians: Dict[str, Dict[str, Any]] = {}
    for feature in FEATURES:
        for label in LABELS:
            ics = [
                _finite(c["endpoints"][feature][label].get("ic"))
                for c in captures
                if int(c["endpoints"][feature][label].get("n") or 0) >= 3
            ]
            if ics:
                endpoint_medians[f"{feature}::{label}"] = {
                    "median_ic": _finite(_median(ics)),
                    "n_captures": len(ics),
                }
    for capture in captures:
        endpoint = capture["endpoints"].get("ofi", {}).get("fwd_300s_atm_iv_change", {})
        if endpoint.get("n", 0) >= 3:
            primary_ic.append(_finite(endpoint.get("ic")))
    pooled_median = _median(primary_ic) if primary_ic else 0.0
    report: Dict[str, Any] = {
        "report_id": REPORT_ID,
        "replay_id": REPLAY_ID,
        "generated_at": generated_at,
        "task": task_label,
        "is_verdict_rung": False,
        "stage1_only": True,
        "prereg_id": PREREG_ID,
        "prereg_stamp": PREREG_STAMP,
        "frozen_config": {
            "features": list(FEATURES),
            "labels": list(LABELS),
            "bar_seconds": BAR_SECONDS,
            "eval_half": EVAL_HALF,
            "zwindow": ZWINDOW,
            "permutation_seed": PERMUTATION_SEED,
            "permutation_reps": PERMUTATION_REPS,
            "bootstrap_reps": BOOTSTRAP_REPS,
            "bootstrap_block": BOOTSTRAP_BLOCK,
            "min_evaluation_bars": MIN_EVALUATION_BARS,
            "purge_embargo_seconds": PURGE_EMBARGO_SECONDS,
            "train_valid_test_fractions": [TRAIN_FRAC, VALID_FRAC, TEST_FRAC],
            "purge_bars": PURGE_BARS,
        },
        "fixture_dirs": list(FIXTURE_DIRS),
        "n_captures": len(captures),
        "n_powered_captures": len(powered_captures),
        "powered": bool(powered_captures),
        "underpowered": not bool(powered_captures),
        "pooled_primary_median_ic": _finite(pooled_median),
        "pooled_endpoint_medians": endpoint_medians,
        "captures": captures,
        "errors": errors,
        "forbidden": [
            "synthetic/offline data",
            "manual pre-floor acquisition",
            "tuning frozen config/thresholds",
            "reading a Stage-2 capture in Stage-1",
            "re-running/re-litigating/re-sealing sealed EVAL-02..190 or src/",
        ],
        "note": (
            "Stage-1 diagnostics only. No GO/NO-GO and no verdict is emitted. "
            "Stage-2 requires a future frozen-contract gate on a fresh, strictly-forward, "
            "disjoint real BTC three-way capture; this replay refuses every directory "
            "outside the sealed-fixture allowlist."
        ),
    }
    if write:
        written = e62._seal(REPORT_ID, report, _build_md)
        report["written"] = written
    return report


def _build_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {REPORT_ID} — FOCUS-20261229 BTC options order-flow Stage-1 replay (no verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Preregistration: `{report.get('prereg_id')}` ({report.get('prereg_stamp')})",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        f"- Sealed captures: {report.get('n_captures')}",
        f"- Powered captures (>= {MIN_EVALUATION_BARS} test bars): {report.get('n_powered_captures')}",
        "",
        "## Frozen config",
        "",
        f"- features: `{report.get('frozen_config', {}).get('features')}`",
        f"- labels: `{report.get('frozen_config', {}).get('labels')}`",
        f"- bar: {report.get('frozen_config', {}).get('bar_seconds')}s; "
        f"zwindow: {report.get('frozen_config', {}).get('zwindow')}; "
        f"purge/embargo: {report.get('frozen_config', {}).get('purge_embargo_seconds')}s",
        f"- permutation: {report.get('frozen_config', {}).get('permutation_reps')} reps "
        f"seed {report.get('frozen_config', {}).get('permutation_seed')}; "
        f"bootstrap: {report.get('frozen_config', {}).get('bootstrap_reps')} reps "
        f"block {report.get('frozen_config', {}).get('bootstrap_block')}",
        "",
        "## Primary endpoint (OFI -> fwd 300s ATM IV change) by capture",
        "",
        "| capture | window | n_bars | n_test | n paired | IC | one-sided p | bootstrap 95% CI | powered |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for capture in report.get("captures") or []:
        endpoint = (capture.get("endpoints") or {}).get("ofi", {}).get(
            "fwd_300s_atm_iv_change", {}
        )
        ci = endpoint.get("bootstrap_ci") or [0.0, 0.0]
        lines.append(
            f"| {capture.get('capture')} | {capture.get('window_start')} → "
            f"{capture.get('window_end')} | {capture.get('n_bars')} | "
            f"{capture.get('n_test_bars')} | {endpoint.get('n')} | "
            f"{_finite(endpoint.get('ic')):.6f} | "
            f"{_finite(endpoint.get('p_one_sided'), 1.0):.6f} | "
            f"[{ci[0]:.6f}, {ci[1]:.6f}] | {capture.get('powered')} |"
        )
    lines.extend([
        "",
        f"Pooled primary median IC: `{report.get('pooled_primary_median_ic')}`",
        "",
        "## Pooled endpoint medians (captures with >= 3 paired bars)",
        "",
        "| feature::label | median IC | captures |",
        "|---|---|---|",
    ])
    for key, value in sorted((report.get("pooled_endpoint_medians") or {}).items()):
        lines.append(f"| `{key}` | {value.get('median_ic')} | {value.get('n_captures')} |")
    lines.extend([
        "",
        "## Notes",
        "",
        f"- {report.get('note')}",
        f"- Errors: {report.get('errors') or 'none'}",
        "",
        "This artifact is a non-verdict Stage-1 replay. It never emits GO/NO-GO "
        "and never reads a Stage-2 capture.",
        "",
    ])
    return "\n".join(lines)


def _resolve_capture_paths(capture_dirs: Sequence[str]) -> List[Path]:
    if not capture_dirs:
        paths = _sealed_fixtures()
        if not paths:
            raise ValueError(
                "no sealed BTC fixtures found; Stage-1 requires an explicit "
                "--capture-dir inside the sealed-fixture allowlist "
                f"{list(FIXTURE_DIRS)}"
            )
        return paths
    paths: List[Path] = []
    for raw in capture_dirs:
        candidate = Path(raw)
        if not candidate.is_absolute():
            candidate = ROOT / candidate
        rel = str(candidate.relative_to(ROOT)) if candidate.is_relative_to(ROOT) else str(candidate)
        if rel not in FIXTURE_DIRS:
            raise ValueError(
                f"refusing capture dir {rel!r}: Stage-1 reads sealed fixtures only "
                f"and never a Stage-2 capture; allowed fixture dirs: {list(FIXTURE_DIRS)}"
            )
        matches = sorted(path for path in candidate.glob("three_way_*.json") if path.is_file())
        if not matches:
            raise ValueError(f"no three_way_*.json captures under {rel!r}")
        for match in matches:
            payload = _capture_payload(match)
            if payload is None:
                continue
            if str(payload.get("underlying") or "").upper() != UNDERLYING:
                continue
            if len(_rows(payload.get("option_trades"))) == 0:
                continue
            paths.append(match)
    # De-duplicate while preserving order.
    seen: set[str] = set()
    unique: List[Path] = []
    for path in paths:
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        unique.append(path)
    return unique


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="FOCUS-20261229 BTC options order-flow Stage-1 replay (no verdict)")
    parser.add_argument("--capture-dir", action="append", default=None,
                        help="sealed fixture dir (repeatable); default: all sealed BTC fixtures")
    parser.add_argument("--no-write", action="store_true", help="compute and print; write nothing")
    parser.add_argument("--execute", action="store_true",
                        help="compute and seal the non-verdict Stage-1 artifact")
    parser.add_argument("--task-label", default=TASK_LABEL)
    args = parser.parse_args(argv)

    try:
        paths = _resolve_capture_paths(args.capture_dir or [])
        report = run_stage1(paths, write=bool(args.execute), task_label=args.task_label)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 1

    print(json.dumps({
        "replay_id": report.get("replay_id"),
        "ok": True,
        "is_verdict_rung": report.get("is_verdict_rung"),
        "generated_at": report.get("generated_at"),
        "n_captures": report.get("n_captures"),
        "n_powered_captures": report.get("n_powered_captures"),
        "powered": report.get("powered"),
        "underpowered": report.get("underpowered"),
        "pooled_primary_median_ic": report.get("pooled_primary_median_ic"),
        "written": report.get("written"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
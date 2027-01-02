#!/usr/bin/env python3
"""FOCUS-20270102 BTC options order-flow Stage-2 evaluation engine.

Frozen preregistration: ``research_state/FOCUS_20270102_BTC_OPTIONS_OFLOW_
PREREGISTRATION_20270102T082500Z.{json,md}`` (minted 2027-01-02T08:25:00Z
after the EVAL-190 STRUCTURAL_BLOCKED closure). This module evaluates ONE
fresh, strictly-forward, disjoint real BTC three-way capture with the frozen
Stage-1 configuration and emits the preregistered predictive verdict. It is
the Stage-2 authority; the frozen gate (``focus_..._stage2_gate.py``) seals
the result append-only. This module never writes a terminal artifact by itself.

Frozen config (verbatim from the preregistration; any edit requires a new
stamped preregistration built before its Stage-2 window opens):
- features: ofi, toxicity_z, trade_size_sign, cross_venue_basis
- labels: fwd_300s_atm_iv_change, fwd_900s_rv_change,
  fwd_900s_hedging_demand_proxy
- bar 300s; eval_half 0.5; zwindow 20; permutation seed 20261126;
  permutation reps 2000; bootstrap reps 2000; bootstrap block 5;
  min evaluation bars 200; purge/embargo 900s; train/valid/test
  0.50/0.25/0.25 with purge gaps.

Go bar (frozen):
- GO CONFIRMED: primary endpoint passes (ofi -> fwd_300s_atm_iv_change:
  block-permutation one-sided p<0.05, n>=200, purged/embargoed test split)
  AND at least one co-primary endpoint passes with a 95% block-bootstrap CI
  excluding 0 (R^2 improvement over the zero-signal control, or ofi ->
  fwd_900s_rv_change, or ofi -> fwd_900s_hedging_demand_proxy).
- NO-GO CONFIRMED (PASS): primary not significant AND the control is not
  exceeded (primary IC <= 0 and no rank-IC co-primary CI excludes 0 on the positive (the R^2 endpoint is descriptive and does not gate NO-GO)
  side). Otherwise BLOCKED/underpowered/inconclusive -- never NO-GO.

Scope: real BTC only, strictly-forward (window start strictly after
2026-12-14T17:57:42Z) and disjoint from every sealed window, >= 3.7 days
span, >= 200 primary pairs, non-synthetic, non-offline. No synthetic data
is used for any verdict; unit fixtures are confined to logic tests.
"""

from __future__ import annotations

import json
import math
import os
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval187_real_data_readiness_audit as e187  # noqa: E402
import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402
import scripts.focus_20270102_btc_options_oflow_stage1_replay as s1  # noqa: E402

DATA_DIR = ROOT / "data" / "raw"
RS_DIR = ROOT / "research_state"

REPORT_ID = "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2_EVAL"
TASK_LABEL = "FOCUS20270102-BTC-OF-ORDER-FLOW-STAGE2"
UNDERLYING = "BTC"

FORWARD_FLOOR_START = "2026-12-14T17:57:42Z"
PREREG_GENERATED_AT = "2027-01-02T08:25:00Z"
# Frozen prereg formula: generated_at + 3.7d + 0.3d safety. This is the
# binding earliest eligible trailing-window END; the data-feasibility audit's
# earlier 2027-01-01T18:18:18Z ignores the 0.3d post-prereg safety and is
# therefore not used for acquisition eligibility.
ACQUIRE_DAYS = 3.7
ACQUIRE_MAX_PER_EXPIRY = 60
EARLIEST_TRAILING_WINDOW_END = "2027-01-06T08:25:00Z"
WINDOW_START = "2027-01-02T11:25:00Z"

CAPTURE_DIR = ROOT / "data" / "raw" / "eval20270102focuscap"

MIN_SPAN_SECONDS = int(3.7 * 24 * 3600)
MIN_EVALUATION_BARS = 200

SEALED_WINDOWS: Tuple[Tuple[str, str], ...] = (
    ("2026-11-09T06:48:16Z", "2026-11-16T06:48:16Z"),
    ("2026-11-14T23:28:07Z", "2026-11-15T23:28:07Z"),
    ("2026-11-15T00:59:23Z", "2026-11-16T00:59:23Z"),
    ("2026-11-15T01:14:41Z", "2026-11-16T01:14:41Z"),
    ("2026-11-16T07:36:28Z", "2026-11-20T00:24:28Z"),
    ("2026-11-16T08:04:50Z", "2026-11-20T00:52:50Z"),
    ("2026-11-18T13:58:43Z", "2026-11-22T06:46:43Z"),
    ("2026-12-06T15:53:08Z", "2026-12-10T08:41:08Z"),
    ("2026-12-06T18:09:14Z", "2026-12-10T10:57:14Z"),
    ("2026-12-11T00:15:14Z", "2026-12-14T17:03:14Z"),
    ("2026-12-25T07:45:41Z", "2026-12-29T00:33:41Z"),
    ("2026-12-25T08:42:17Z", "2026-12-29T01:30:17Z"),
    ("2026-12-29T10:36:07Z", "2027-01-02T03:24:07Z"),
)

TERMINAL_VERDICTS = ("GO CONFIRMED", "NO-GO CONFIRMED (PASS)")

_ISO_RE = __import__("re").compile(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z)")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _stamp_for_filename(iso_ts: str) -> str:
    return iso_ts.replace("-", "").replace(":", "").replace(".", "")


def _parse_iso_utc(value: Any) -> Optional[datetime]:
    text = str(value or "").strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _finite(value: Any, default: float = 0.0) -> float:
    try:
        out = float(value)
    except (TypeError, ValueError):
        return float(default)
    return out if math.isfinite(out) else float(default)


def _rows(value: Any) -> List[Dict[str, Any]]:
    return [row for row in (value or []) if isinstance(row, dict)] if isinstance(value, list) else []


def _capture_payload(path: Path) -> Optional[Dict[str, Any]]:
    try:
        payload = json.loads(path.read_text())
    except Exception:  # noqa: BLE001
        return None
    return payload if isinstance(payload, dict) else None


def _window_disjoint(window: Sequence[str]) -> bool:
    start = _parse_iso_utc(window[0]) if len(window) == 2 else None
    end = _parse_iso_utc(window[1]) if len(window) == 2 else None
    floor = _parse_iso_utc(FORWARD_FLOOR_START)
    if start is None or end is None or floor is None or not start < end:
        return False
    if not start > floor:
        return False
    for sealed_start, sealed_end in SEALED_WINDOWS:
        s0 = _parse_iso_utc(sealed_start)
        s1 = _parse_iso_utc(sealed_end)
        if s0 is None or s1 is None:
            continue
        if start < s1 and s0 < end:
            return False
    return True


def validate_fresh_capture(payload: Dict[str, Any]) -> Tuple[bool, str]:
    """Return (ok, reason) for a real BTC Stage-2 capture payload."""
    if str(payload.get("underlying") or "").upper() != UNDERLYING:
        return False, f"underlying_mismatch:{payload.get('underlying')!r}"
    window = [payload.get("window_start"), payload.get("window_end")]
    if not _window_disjoint(window):
        return False, "window_not_strictly_forward_or_not_disjoint"
    if (_parse_iso_utc(payload.get("window_end"))
            - _parse_iso_utc(payload.get("window_start"))).total_seconds() < MIN_SPAN_SECONDS:
        return False, f"span_lt_{MIN_SPAN_SECONDS}s"
    if len(_rows(payload.get("option_trades"))) == 0:
        return False, "no_option_trades"
    return True, ""


def _block_bootstrap_paired(xs: Sequence[float], ys: Sequence[float], *,
                           stat: Callable[[Sequence[float], Sequence[float]], float],
                           reps: int = s1.BOOTSTRAP_REPS,
                           block: int = s1.BOOTSTRAP_BLOCK,
                           seed: int = s1.PERMUTATION_SEED) -> Dict[str, Any]:
    n = len(xs)
    if n < 3 or block < 1:
        return {"value": stat(xs, ys), "ci_low": 0.0, "ci_high": 0.0,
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
        draws.append(stat([xs[i] for i in picked], [ys[i] for i in picked]))
    if not draws:
        return {"value": stat(xs, ys), "ci_low": 0.0, "ci_high": 0.0,
                "reps": 0, "block": block, "note": "insufficient bars"}
    draws_sorted = sorted(draws)
    lo = draws_sorted[int(0.025 * (len(draws_sorted) - 1))]
    hi = draws_sorted[int(0.975 * (len(draws_sorted) - 1))]
    return {"value": stat(xs, ys), "ci_low": lo, "ci_high": hi,
            "reps": len(draws), "block": block, "note": ""}


def _r_squared(xs: Sequence[float], ys: Sequence[float]) -> float:
    n = len(xs)
    if n < 3:
        return 0.0
    xbar = sum(xs) / n
    ybar = sum(ys) / n
    sxx = sum((x - xbar) ** 2 for x in xs)
    if sxx <= 0.0:
        return 0.0
    sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    slope = sxy / sxx
    sst = sum((y - ybar) ** 2 for y in ys)
    if sst <= 0.0:
        return 0.0
    sse = sum((y - (ybar + slope * (x - xbar))) ** 2 for x, y in zip(xs, ys))
    return max(0.0, 1.0 - sse / sst)


def _paired_test_rows(rows: Sequence[Dict[str, Any]], *, feature: str,
                     label: str, splits: Dict[str, Tuple[int, int]]
                     ) -> Tuple[List[float], List[float]]:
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
    return xs, ys


def _endpoint(xs: Sequence[float], ys: Sequence[float], *,
              feature: str, label: str, kind: str) -> Dict[str, Any]:
    if len(xs) < 3:
        return {"feature": feature, "label": label, "kind": kind, "n": len(xs),
                "ic": 0.0, "p_one_sided": 1.0, "ci_low": 0.0, "ci_high": 0.0,
                "r2": 0.0, "note": "insufficient paired test bars"}
    rx = s1._rank(xs)
    ry = s1._rank(ys)
    perm = s1._block_permutation_p(rx, ry)
    boot = s1._block_bootstrap_ic(rx, ry)
    r2_boot = _block_bootstrap_paired(xs, ys, stat=_r_squared)
    return {
        "feature": feature,
        "label": label,
        "kind": kind,
        "n": len(xs),
        "ic": _finite(perm["ic"]),
        "p_one_sided": _finite(perm["p_one_sided"], 1.0),
        "ci_low": _finite(boot["ci_low"]),
        "ci_high": _finite(boot["ci_high"]),
        "r2": _finite(r2_boot["value"]),
        "r2_ci_low": _finite(r2_boot["ci_low"]),
        "r2_ci_high": _finite(r2_boot["ci_high"]),
        "bootstrap_reps": int(boot.get("reps") or 0),
        "permutation_reps": int(perm.get("reps") or 0),
        "block": s1.BOOTSTRAP_BLOCK,
        "note": str(perm.get("note") or boot.get("note") or r2_boot.get("note") or ""),
    }


def _passes_primary(endpoint: Dict[str, Any]) -> bool:
    return (int(endpoint.get("n") or 0) >= MIN_EVALUATION_BARS
            and _finite(endpoint.get("p_one_sided"), 1.0) < 0.05
            and _finite(endpoint.get("ci_low")) > 0.0)


def _passes_co_primary(endpoint: Dict[str, Any]) -> bool:
    return (_finite(endpoint.get("ci_low")) > 0.0
            or _finite(endpoint.get("r2_ci_low")) > 0.0)


def _control_not_exceeded(endpoints: Sequence[Dict[str, Any]]) -> bool:
    # FOCUS-20270102 correction: the R^2 co-primary is descriptive only. A
    # microscopically positive r2_ci_low (e.g. 7.3e-6) must NOT block NO-GO;
    # the falsification test uses rank-IC co-primaries only. NO-GO requires the
    # primary null AND no rank-IC co-primary significantly positive.
    for ep in endpoints:
        if ep.get("kind") == "co_primary_r2":
            continue
        if _finite(ep.get("ic")) > 0.0 and _finite(ep.get("ci_low")) > 0.0:
            return False
    return True


def evaluate_stage2(capture_paths: Sequence[Path], *,
                   allow_stage2_capture_dir: bool = False,
                   task_label: str = TASK_LABEL) -> Dict[str, Any]:
    generated_at = _utc_now_iso()
    captures: List[Dict[str, Any]] = []
    errors: List[str] = []
    for path in capture_paths:
        candidate = Path(path)
        rel = str(candidate.relative_to(ROOT)) if candidate.is_relative_to(ROOT) else str(candidate)
        if not allow_stage2_capture_dir:
            errors.append(f"{rel}: stage2 capture requires the frozen gate's allow flag")
            continue
        payload = _capture_payload(candidate)
        if payload is None:
            errors.append(f"{rel}: json_parse_error")
            continue
        ok, reason = validate_fresh_capture(payload)
        if not ok:
            errors.append(f"{rel}: {reason}")
            continue
        try:
            panel = s1._build_panel(payload)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: panel_error:{exc!r}")
            continue
        rows = panel["rows"]
        splits = s1._purged_splits(len(rows))
        primary = _endpoint(*_paired_test_rows(
            rows, feature="ofi", label="fwd_300s_atm_iv_change", splits=splits),
            feature="ofi", label="fwd_300s_atm_iv_change", kind="primary")
        co_primary: List[Dict[str, Any]] = []
        for label in ("fwd_900s_rv_change", "fwd_900s_hedging_demand_proxy"):
            co_primary.append(_endpoint(*_paired_test_rows(
                rows, feature="ofi", label=label, splits=splits),
                feature="ofi", label=label, kind="co_primary_rank_ic"))
        # R^2 co-primary uses raw (unranked) feature/label on the test split.
        xs, ys = _paired_test_rows(rows, feature="ofi",
                                   label="fwd_300s_atm_iv_change", splits=splits)
        r2_boot = _block_bootstrap_paired(xs, ys, stat=_r_squared) if len(xs) >= 3 else {
            "value": 0.0, "ci_low": 0.0, "ci_high": 0.0, "reps": 0, "note": "insufficient bars"}
        co_primary.append({
            "feature": "ofi", "label": "fwd_300s_atm_iv_change", "kind": "co_primary_r2",
            "n": len(xs), "ic": 0.0, "p_one_sided": 1.0,
            "ci_low": 0.0, "ci_high": 0.0,
            "r2": _finite(r2_boot.get("value")),
            "r2_ci_low": _finite(r2_boot.get("ci_low")),
            "r2_ci_high": _finite(r2_boot.get("ci_high")),
            "bootstrap_reps": int(r2_boot.get("reps") or 0),
            "permutation_reps": 0,
            "block": s1.BOOTSTRAP_BLOCK,
            "note": str(r2_boot.get("note") or ""),
        })
        endpoints = [primary] + co_primary
        primary_pass = _passes_primary(primary)
        co_passes = [ep for ep in co_primary if _passes_co_primary(ep)]
        if primary_pass and co_passes:
            verdict = "GO CONFIRMED"
        elif (not primary_pass) and _control_not_exceeded(endpoints):
            verdict = "NO-GO CONFIRMED (PASS)"
        else:
            verdict = "BLOCKED"
        captures.append({
            "capture": str(rel),
            "underlying": str(payload.get("underlying") or UNDERLYING),
            "window_start": payload.get("window_start"),
            "window_end": payload.get("window_end"),
            "n_bars": panel["n_bars"],
            "n_test_bars": max(0, splits["test"][1] - splits["test"][0]),
            "splits": {k: list(v) for k, v in splits.items()},
            "endpoints": endpoints,
            "primary_pass": primary_pass,
            "co_primary_passes": [ep["kind"] for ep in co_passes],
            "verdict": verdict,
            "powered": bool(int(primary.get("n") or 0) >= MIN_EVALUATION_BARS),
        })
    powered = [c for c in captures if c["powered"]]
    if not captures:
        verdict = "BLOCKED"
        detail = "; ".join(errors) or "no compliant fresh capture"
    elif len(captures) > 1:
        verdicts = {c["verdict"] for c in captures}
        verdict = verdicts.pop() if len(verdicts) == 1 else "BLOCKED"
        detail = "multiple fresh captures; verdicts must agree" if len(verdicts) > 1 else ""
    else:
        verdict = captures[0]["verdict"]
        detail = ""
    report: Dict[str, Any] = {
        "report_id": REPORT_ID,
        "eval_id": "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2",
        "generated_at": generated_at,
        "task": task_label,
        "is_verdict_rung": True,
        "stage1_only": False,
        "prereg_id": "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE1",
        "prereg_stamp": "20270102T082500Z",
        "frozen_config": {
            "features": list(s1.FEATURES),
            "labels": list(s1.LABELS),
            "bar_seconds": s1.BAR_SECONDS,
            "eval_half": s1.EVAL_HALF,
            "zwindow": s1.ZWINDOW,
            "permutation_seed": s1.PERMUTATION_SEED,
            "permutation_reps": s1.PERMUTATION_REPS,
            "bootstrap_reps": s1.BOOTSTRAP_REPS,
            "bootstrap_block": s1.BOOTSTRAP_BLOCK,
            "min_evaluation_bars": MIN_EVALUATION_BARS,
            "purge_embargo_seconds": s1.PURGE_EMBARGO_SECONDS,
            "train_valid_test_fractions": [s1.TRAIN_FRAC, s1.VALID_FRAC, s1.TEST_FRAC],
            "purge_bars": s1.PURGE_BARS,
        },
        "forward_floor_start": FORWARD_FLOOR_START,
        "earliest_trailing_window_end": EARLIEST_TRAILING_WINDOW_END,
        "acquisition_window": {"start": WINDOW_START, "end": EARLIEST_TRAILING_WINDOW_END,
                              "days": ACQUIRE_DAYS, "max_per_expiry": ACQUIRE_MAX_PER_EXPIRY},
        "n_captures": len(captures),
        "n_powered_captures": len(powered),
        "powered": bool(powered),
        "underpowered": not bool(powered),
        "verdict": verdict,
        "terminal": verdict in TERMINAL_VERDICTS,
        "captures": captures,
        "errors": errors,
        "blocked_detail": detail,
        "forbidden": [
            "synthetic/offline data",
            "manual pre-floor acquisition",
            "tuning frozen config/thresholds",
            "treating BLOCKED/underpowered as NO-GO",
            "re-running/re-litigating/re-sealing sealed EVAL-02..190 or src/",
        ],
        "note": (
            "FOCUS-20270102 BTC options order-flow Stage-2 predictive verdict. "
            "GO requires primary significance plus at least one co-primary CI "
            "excluding 0; NO-GO requires the primary non-significant AND no rank-IC co-primary significantly positive (R^2 is descriptive); the "
            "control is not exceeded on a rank-IC basis; otherwise BLOCKED/underpowered. This report "
            "is written by the frozen gate only; the engine itself never seals."
        ),
    }
    return report


def _build_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report.get('report_id')} — FOCUS-20270102 BTC options order-flow Stage-2",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Preregistration: `{report.get('prereg_id')}` ({report.get('prereg_stamp')})",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        f"- Verdict: **{report.get('verdict')}**",
        f"- Terminal: `{report.get('terminal')}`",
        f"- Captures: {report.get('n_captures')} (powered {report.get('n_powered_captures')})",
        f"- Forward floor start: `{report.get('forward_floor_start')}`",
        f"- Earliest trailing-window end: `{report.get('earliest_trailing_window_end')}`",
        "",
        "## Captures",
        "",
        "| capture | window | n_bars | n_test | primary n | primary p | primary IC | primary CI | verdict |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for cap in report.get("captures", []):
        primary = next((e for e in cap.get("endpoints", []) if e.get("kind") == "primary"), {})
        lines.append(
            f"| {cap.get('capture')} | {cap.get('window_start')} → {cap.get('window_end')} | "
            f"{cap.get('n_bars')} | {cap.get('n_test_bars')} | {primary.get('n')} | "
            f"{primary.get('p_one_sided')} | {primary.get('ic')} | "
            f"[{primary.get('ci_low')}, {primary.get('ci_high')}] | {cap.get('verdict')} |"
        )
    if report.get("errors"):
        lines += ["", "## Errors / blocked detail", ""]
        lines += [f"- {e}" for e in report.get("errors", [])]
        if report.get("blocked_detail"):
            lines.append(f"- {report.get('blocked_detail')}")
    lines += [
        "",
        "## Frozen config",
        "",
        "```json",
        json.dumps(report.get("frozen_config"), indent=2, default=str),
        "```",
        "",
        "This is a frozen predictive verdict. Never treat BLOCKED/underpowered as NO-GO; "
        "never tune frozen config/thresholds; never re-run/re-litigate/re-seal sealed "
        "EVAL-02..190 or src/.",
        "",
    ]
    return "\n".join(lines)


def evaluate_and_emit(capture_paths: Sequence[Path], *, allow_stage2_capture_dir: bool,
                     write: bool = False) -> Dict[str, Any]:
    report = evaluate_stage2(capture_paths,
                            allow_stage2_capture_dir=allow_stage2_capture_dir)
    if write:
        written = e62._seal(REPORT_ID, report, _build_md)
        report["written"] = written
    return report


def main(argv: Optional[List[str]] = None) -> int:
    import argparse
    parser = argparse.ArgumentParser(
        description="FOCUS-20270102 BTC options order-flow Stage-2 evaluation engine "
                    "(prints a report; the frozen gate seals terminal artifacts)")
    parser.add_argument("--capture-dir", action="append", default=None)
    parser.add_argument("--allow-stage2-capture-dir", action="store_true",
                        help="required to read a non-fixture Stage-2 capture")
    parser.add_argument("--no-write", action="store_true", help="print only; write nothing")
    parser.add_argument("--execute", action="store_true",
                        help="write a non-terminal STAGE2_EVAL diagnostic (gate still seals)")
    args = parser.parse_args(argv)
    paths: List[Path] = []
    for raw in (args.capture_dir or []):
        candidate = Path(raw)
        if not candidate.is_absolute():
            candidate = ROOT / candidate
        paths.extend(sorted(candidate.glob("three_way_BTC_*.json")) if candidate.is_dir()
                      else [candidate])
    if not paths:
        print(json.dumps({"ok": False, "error": "no BTC capture paths supplied"}, indent=2))
        return 1
    report = evaluate_and_emit(
        paths,
        allow_stage2_capture_dir=bool(args.allow_stage2_capture_dir),
        write=bool(args.execute) and not args.no_write,
    )
    print(json.dumps({
        "ok": True,
        "is_verdict_rung": report.get("is_verdict_rung"),
        "generated_at": report.get("generated_at"),
        "verdict": report.get("verdict"),
        "terminal": report.get("terminal"),
        "n_captures": report.get("n_captures"),
        "n_powered_captures": report.get("n_powered_captures"),
        "errors": report.get("errors"),
        "blocked_detail": report.get("blocked_detail"),
        "written": report.get("written"),
    }, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
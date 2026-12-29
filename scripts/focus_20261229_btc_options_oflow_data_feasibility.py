#!/usr/bin/env python3
"""FOCUS-20261229 BTC options order-flow data-feasibility audit (non-verdict).

Frozen preregistration: ``research_state/FOCUS_20261229_BTC_OPTIONS_OFLOW_
PREREGISTRATION_20261229T032407Z.{json,md}`` (minted 2026-12-29T03:24:07Z
after the EVAL-190 STRUCTURAL_BLOCKED closure). This is an EVAL-187-style
real-data readiness scan of the BTC capture pool for the fresh Stage-2 window
required by that preregistration. It never emits GO/NO-GO and never replaces
a verdict.

Checks (frozen by the preregistration):
- BTC three-way captures only (Deribit options surface + OKX perp trades).
- Stage-2 window must start strictly after the prereg's 2026-12-14T17:57:42Z
  floor and, per the prereg's 0.3d post-prereg safety, no earlier than the
  binding window start 2026-12-29T10:36:07Z (binding end
  2027-01-02T03:24:07Z = generated_at + 3.7d + 0.3d); it must also be
  disjoint from every sealed window (latest sealed end + 1s).
- Minimum 3.7 days of span and >= 200 non-overlapping 300s evaluation bars.
- Primary 300s ATM IV coverage on sealed fixtures is reported so a sparse
  sealed pool cannot masquerade as a compliant Stage-2 window.
- Synthetic/offline markers, authenticated sources, and missing core legs
  are flagged (data-presence, not a verdict change).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval187_real_data_readiness_audit as e187  # noqa: E402
import scripts.focus_20261229_btc_options_oflow_stage1_replay as focus  # noqa: E402

DATA_DIR = ROOT / "data" / "raw"
RS_DIR = ROOT / "research_state"

REPORT_ID = "FOCUS_20261229_BTC_OPTIONS_OFLOW_DATA_FEASIBILITY"
TASK_LABEL = "FOCUS20261229-BTC-OF-ORDER-FLOW-DATA-FEASIBILITY"
UNDERLYING = "BTC"
FOCUS_PREREG_GENERATED_AT = datetime(2026, 12, 29, 3, 24, 7, tzinfo=timezone.utc)
MIN_SPAN_SECONDS = 3.7 * 24 * 3600
MIN_EVALUATION_BARS = 200
BAR_SECONDS = 300.0
SAFETY_SECONDS = 0.3 * 24 * 3600
# Frozen prereg binding: earliest eligible trailing-window END is
# generated_at + 3.7d + 0.3d safety = 2027-01-02T03:24:07Z, so the earliest
# window START is that end minus 3.7d = 2026-12-29T10:36:07Z. (The old
# 2026-12-14T17:57:42Z constant was the EVAL-190 prereg floor, not the FOCUS
# binding start, and omitted the 0.3d safety.)
STAGE2_BINDING_END = FOCUS_PREREG_GENERATED_AT + timedelta(
    seconds=MIN_SPAN_SECONDS + SAFETY_SECONDS)
STAGE2_EARLIEST_START = STAGE2_BINDING_END - timedelta(seconds=MIN_SPAN_SECONDS)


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


def _rows(value: Any) -> List[Dict[str, Any]]:
    return [row for row in (value or []) if isinstance(row, dict)] if isinstance(value, list) else []


def _btc_captures() -> List[Dict[str, Any]]:
    audits: List[Dict[str, Any]] = []
    for path in e187._capture_files(DATA_DIR):
        audit = e187._audit_capture(path)
        if str(audit.get("underlying") or "").upper() != UNDERLYING:
            continue
        audits.append(audit)
    return audits


def _primary_coverage(path: Path) -> Dict[str, Any]:
    payload = None
    try:
        payload = json.loads(path.read_text())
    except Exception:  # noqa: BLE001
        return {"n_bars": 0, "n_atm_iv": 0, "primary_coverage": 0.0,
                "note": "json_parse_error"}
    if not isinstance(payload, dict):
        return {"n_bars": 0, "n_atm_iv": 0, "primary_coverage": 0.0,
                "note": "json_root_not_object"}
    try:
        panel = focus._build_panel(payload)
    except Exception as exc:  # noqa: BLE001
        return {"n_bars": 0, "n_atm_iv": 0, "primary_coverage": 0.0,
                "note": f"panel_error:{exc!r}"}
    rows = panel.get("rows") or []
    n_atm_iv = sum(1 for row in rows if row.get("atm_iv") is not None)
    n_primary = sum(1 for row in rows if row.get("fwd_300s_atm_iv_change") is not None)
    coverage = (n_primary / len(rows)) if rows else 0.0
    return {
        "n_bars": len(rows),
        "n_atm_iv": n_atm_iv,
        "n_primary_pairs": n_primary,
        "primary_coverage": round(coverage, 6),
        "note": "",
    }


def _capture_is_compliant(audit: Dict[str, Any], coverage: Dict[str, Any],
                          earliest_start: datetime) -> bool:
    start = _parse_iso_utc(audit.get("window_start"))
    end = _parse_iso_utc(audit.get("window_end"))
    if start is None or end is None:
        return False
    if start <= earliest_start:
        return False
    span = (end - start).total_seconds()
    if span < MIN_SPAN_SECONDS:
        return False
    if int(audit.get("n_option_trades") or 0) <= 0:
        return False
    if int(coverage.get("n_primary_pairs") or 0) < MIN_EVALUATION_BARS:
        return False
    return True


def build_report(now: Optional[datetime] = None) -> Dict[str, Any]:
    now = now or datetime.now(timezone.utc)
    audits = _btc_captures()
    latest_end = max(
        (dt for audit in audits
         for dt in [_parse_iso_utc(audit.get("window_end"))] if dt is not None),
        default=None,
    )
    earliest_start = max(STAGE2_EARLIEST_START, (latest_end + timedelta(seconds=1))
                        if latest_end is not None else STAGE2_EARLIEST_START)
    eligible_start = earliest_start
    eligible_end = eligible_start + timedelta(seconds=MIN_SPAN_SECONDS)

    items: List[Dict[str, Any]] = []
    for audit in audits:
        rel = str(audit.get("relative_path") or audit.get("path") or "")
        path = ROOT / rel if rel else ROOT
        coverage = _primary_coverage(path) if rel else {
            "n_bars": 0, "n_atm_iv": 0, "n_primary_pairs": 0,
            "primary_coverage": 0.0, "note": "path_unresolved",
        }
        items.append({
            "capture": rel,
            "underlying": audit.get("underlying"),
            "window_start": audit.get("window_start"),
            "window_end": audit.get("window_end"),
            "capture_span_seconds": audit.get("capture_span_seconds"),
            "n_option_trades": audit.get("n_option_trades"),
            "n_perp_candles": audit.get("n_perp_candles"),
            "n_surface_snapshots": audit.get("n_surface_snapshots"),
            "n_okx_perp_trades": audit.get("n_okx_perp_trades"),
            "status": audit.get("status"),
            "issues": audit.get("issues") or [],
            "n_bars": coverage.get("n_bars"),
            "n_atm_iv": coverage.get("n_atm_iv"),
            "n_primary_pairs": coverage.get("n_primary_pairs"),
            "primary_coverage": coverage.get("primary_coverage"),
            "coverage_note": coverage.get("note"),
            "compliant_for_stage2": _capture_is_compliant(
                audit, coverage, earliest_start
            ),
        })

    compliant = [item for item in items if item["compliant_for_stage2"]]
    any_core = any(
        int(item.get("n_option_trades") or 0) > 0
        and int(item.get("n_perp_candles") or 0) > 0
        and int(item.get("n_surface_snapshots") or 0) > 0
        for item in items
    )
    report: Dict[str, Any] = {
        "report_id": REPORT_ID,
        "generated_at": _iso(now),
        "task": TASK_LABEL,
        "is_verdict_rung": False,
        "underlying": UNDERLYING,
        "stage2_earliest_start": _iso(earliest_start),
        "stage2_earliest_end": _iso(eligible_end),
        "stage2_binding_end": _iso(STAGE2_BINDING_END),
        "latest_sealed_end": _iso(latest_end) if latest_end is not None else None,
        "min_span_seconds": MIN_SPAN_SECONDS,
        "min_evaluation_bars": MIN_EVALUATION_BARS,
        "bar_seconds": BAR_SECONDS,
        "safety_seconds": SAFETY_SECONDS,
        "n_btc_captures": len(items),
        "n_compliant_fresh_windows": len(compliant),
        "status": (
            "COMPLIANT_FRESH_WINDOW_PRESENT" if compliant
            else "NO_COMPLIANT_FRESH_WINDOW"
        ),
        "status_note": (
            "Data-presence only. NO_COMPLIANT_FRESH_WINDOW is not a verdict; "
            "it means the sealed BTC pool has no fresh, disjoint, 3.7d, "
            ">=200-primary-bar capture."
            if not compliant else
            "A fresh, disjoint, 3.7d, >=200-primary-bar BTC capture is present."
        ),
        "captures": items,
        "sealed_pool_has_core_data": bool(any_core),
        "forbidden": [
            "synthetic/offline data",
            "manual pre-floor acquisition",
            "tuning frozen config/thresholds",
            "treating BLOCKED/underpowered as NO-GO",
            "re-running/re-litigating/re-sealing sealed EVAL-02..190 or src/",
        ],
        "note": (
            "Non-verdict data-feasibility audit. It never emits GO/NO-GO and "
            "never replaces EVAL-186/190. Stage-2 requires a fresh capture "
            "acquired by the frozen gate with exactly one watcher."
        ),
    }
    return report


def _build_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {REPORT_ID} — FOCUS-20261229 BTC options order-flow data feasibility (non-verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Status: `{report.get('status')}`",
        f"- Latest sealed end: `{report.get('latest_sealed_end')}`",
        f"- Earliest compliant Stage-2 window: `{report.get('stage2_earliest_start')}` → "
        f"`{report.get('stage2_earliest_end')}` "
        f"(binding end `{report.get('stage2_binding_end')}`)",
        f"- BTC captures scanned: {report.get('n_btc_captures')}; "
        f"compliant fresh windows: {report.get('n_compliant_fresh_windows')}",
        "",
        "## BTC captures",
        "",
        "| capture | window | span_s | option trades | perp candles | snapshots | OKX trades | status | primary pairs | coverage | compliant |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for item in report.get("captures") or []:
        lines.append(
            f"| {item.get('capture')} | {item.get('window_start')} → "
            f"{item.get('window_end')} | {item.get('capture_span_seconds')} | "
            f"{item.get('n_option_trades')} | {item.get('n_perp_candles')} | "
            f"{item.get('n_surface_snapshots')} | {item.get('n_okx_perp_trades')} | "
            f"{item.get('status')} | {item.get('n_primary_pairs')} | "
            f"{item.get('primary_coverage')} | {item.get('compliant_for_stage2')} |"
        )
    lines.extend([
        "",
        f"Note: {report.get('note')}",
        f"Status note: {report.get('status_note')}",
        "",
    ])
    return "\n".join(lines)


def _write(report: Dict[str, Any]) -> Dict[str, str]:
    RS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = _stamp_for_filename(report.get("generated_at") or _utc_now_iso())
    json_path = RS_DIR / f"{REPORT_ID}_{stamp}.json"
    md_path = RS_DIR / f"{REPORT_ID}_{stamp}.md"
    json_path.write_text(json.dumps(report, indent=2, default=str))
    md_path.write_text(_build_md(report), encoding="utf-8")
    return {"json": str(json_path), "md": str(md_path)}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="FOCUS-20261229 BTC options order-flow data feasibility (non-verdict)")
    parser.add_argument("--no-write", action="store_true", help="compute and print; write nothing")
    parser.add_argument("--execute", action="store_true",
                        help="compute and write the stamped non-verdict feasibility artifact")
    args = parser.parse_args(argv)

    report = build_report()
    if args.execute and not args.no_write:
        report["written"] = _write(report)
    print(json.dumps({
        "report_id": report.get("report_id"),
        "ok": True,
        "is_verdict_rung": report.get("is_verdict_rung"),
        "generated_at": report.get("generated_at"),
        "status": report.get("status"),
        "n_btc_captures": report.get("n_btc_captures"),
        "n_compliant_fresh_windows": report.get("n_compliant_fresh_windows"),
        "latest_sealed_end": report.get("latest_sealed_end"),
        "stage2_earliest_start": report.get("stage2_earliest_start"),
        "stage2_earliest_end": report.get("stage2_earliest_end"),
        "written": report.get("written"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
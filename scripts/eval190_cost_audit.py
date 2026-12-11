#!/usr/bin/env python3
"""EVAL-190 Stage-0 sealed-evidence cost audit (non-verdict).

Decomposes every sealed traded-form attempt (EVAL-69 order-flow taker,
EVAL-184 surface taker, EVAL-185 surface cost/horizon grid, EVAL-186
fresh-window replication, EVAL-188 toxicity-gated maker) into the cost
components its sealed COMBINED artifact actually itemizes, and names the
largest measured loss component by pre-fixed rules. Reads sealed
artifacts only: no new capture, no replay, no verdict, and deliberately
no EVAL-189 evidence (its Stage-2 capture does not exist yet and this
audit must never be used to peek at or tune it). Components a sealed
artifact does not itemize are reported as not itemized, never imputed.
The EVAL-190 Stage-1 traded form (defined only after the EVAL-189 seal)
must target the component this audit measures as dominant.

    python3 scripts/eval190_cost_audit.py --execute   # write rolling JSON/MD
    python3 scripts/eval190_cost_audit.py --no-write  # compute and print only
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
RS_DIR = ROOT / "research_state"
REPORT_ID = "EVAL_190_SEALED_COST_AUDIT"
ROLLING_JSON = RS_DIR / "EVAL_190_SEALED_COST_AUDIT.json"
ROLLING_MD = RS_DIR / "EVAL_190_SEALED_COST_AUDIT.md"
TASK_LABEL = "EVAL190-STAGE0-SEALED-COST-AUDIT"

SOURCE_FILES: Tuple[Tuple[str, str], ...] = (
    ("EVAL69", "EVAL_69_POOLED_BTC_ETH_OFLOW_TOX_RV_TRADED_OOS_COMBINED_20261122T053616Z.json"),
    ("EVAL184", "EVAL_184_SURFACE_TRADED_NETFCOST_OOS_COMBINED_20261122T081750Z.json"),
    ("EVAL185", "EVAL_185_SURFACE_TRADED_ROBUSTNESS_GRID_COMBINED_20261122T092235Z.json"),
    ("EVAL186", "EVAL_186_TRACK_A_FRESH_WINDOW_REPLICATION_COMBINED_20261126T021741Z.json"),
    ("EVAL188", "EVAL_188_TOX_GATED_LIQUIDITY_COMBINED_20261210T120158Z.json"),
)

MAKER_FIELDS = ("n_fills", "gross_spread_usd", "hedge_fees_usd",
                "maker_fees_usd", "net_pnl_usd")

_COST_KEY_RE = re.compile(r"::cost([0-9.]+)$")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _num(value: Any) -> Optional[float]:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _sharpe_values(eval_id: str, doc: Dict[str, Any]) -> List[float]:
    values: List[float] = []
    if eval_id in ("EVAL69", "EVAL184"):
        for cfg in doc.get("per_config") or []:
            if isinstance(cfg, dict) and _num(cfg.get("sharpe")) is not None:
                values.append(float(cfg["sharpe"]))
    elif eval_id == "EVAL185":
        for stats in (doc.get("config_stats") or {}).values():
            if isinstance(stats, dict) and _num(stats.get("sharpe")) is not None:
                values.append(float(stats["sharpe"]))
    elif eval_id == "EVAL186":
        for fam in (doc.get("families") or {}).values():
            if not isinstance(fam, dict):
                continue
            for cfg in fam.get("per_config") or []:
                if isinstance(cfg, dict) and _num(cfg.get("sharpe")) is not None:
                    values.append(float(cfg["sharpe"]))
    return values


def cost_sweep_e185(doc: Dict[str, Any]) -> Dict[str, Any]:
    by_haircut: Dict[str, List[Dict[str, Any]]] = {}
    for key, stats in (doc.get("config_stats") or {}).items():
        match = _COST_KEY_RE.search(str(key))
        if not match or not isinstance(stats, dict):
            continue
        by_haircut.setdefault(match.group(1), []).append(stats)
    sweep: Dict[str, Any] = {}
    for haircut in sorted(by_haircut, key=lambda h: float(h)):
        rows = by_haircut[haircut]
        sharpes = [float(r["sharpe"]) for r in rows if _num(r.get("sharpe")) is not None]
        sweep[haircut] = {
            "n_configs": len(rows),
            "n_pass": sum(1 for r in rows if r.get("pass") is True),
            "max_sharpe": round(max(sharpes), 6) if sharpes else None,
            "mean_sharpe": round(sum(sharpes) / len(sharpes), 6) if sharpes else None,
        }
    return sweep


def maker_decomposition_e188(doc: Dict[str, Any]) -> Dict[str, Any]:
    totals: Dict[str, Dict[str, float]] = {}
    for cap in doc.get("captures") or []:
        if not isinstance(cap, dict):
            continue
        for arm, data in (cap.get("arms") or {}).items():
            if not isinstance(data, dict):
                continue
            slot = totals.setdefault(arm, {f: 0.0 for f in MAKER_FIELDS})
            for field in MAKER_FIELDS:
                value = _num(data.get(field))
                if value is not None:
                    slot[field] += value
    out: Dict[str, Any] = {}
    for arm, slot in totals.items():
        spread_minus_fees = (slot["gross_spread_usd"] - slot["hedge_fees_usd"]
                             - slot["maker_fees_usd"])
        residual = slot["net_pnl_usd"] - spread_minus_fees
        out[arm] = {
            **{f: round(slot[f], 6) for f in MAKER_FIELDS},
            "spread_minus_fees_usd": round(spread_minus_fees, 6),
            "residual_pnl_usd": round(residual, 6),
        }
    return out


def _findings(sweep: Dict[str, Any], maker: Dict[str, Any]) -> Tuple[List[str], Optional[str]]:
    findings: List[str] = []
    if sweep.get("0.5") and sweep["0.5"].get("n_pass") == 0:
        max_by_level = {h: sweep[h]["max_sharpe"] for h in sweep
                        if sweep[h].get("max_sharpe") is not None}
        costs_bite = (len(max_by_level) >= 2
                      and max(max_by_level.values()) == max_by_level.get(min(max_by_level, key=float))
                      and min(max_by_level.values()) == max_by_level.get(max(max_by_level, key=float)))
        findings.append(
            "taker explicit costs are not the binding term alone: EVAL-185 grid has "
            f"n_pass={sweep['0.5']['n_pass']} at the 0.5x haircut (best pooled Sharpe "
            f"{sweep['0.5'].get('max_sharpe')} there) so even halving every traded cost "
            "does not rescue any of the 45 configs"
            + ("; best Sharpe still falls as the haircut rises, so costs bite but do not bind alone."
               if costs_bite else "."))
    gated = maker.get("gated") or {}
    residual_dominates = False
    if gated:
        residual = abs(float(gated.get("residual_pnl_usd") or 0.0))
        spread_fees = abs(float(gated.get("spread_minus_fees_usd") or 0.0))
        residual_dominates = residual > 0 and residual > 5.0 * spread_fees
        if residual_dominates:
            findings.append(
                "maker residual inventory/adverse-selection P&L dominates itemized maker "
                f"economics: gated residual ${gated.get('residual_pnl_usd')} vs "
                f"spread-minus-fees ${gated.get('spread_minus_fees_usd')} in EVAL-188, "
                "so hedge fees and spread capture are second-order for the maker form")
    taker_fills = (maker.get("taker_baseline") or {}).get("n_fills")
    if gated.get("n_fills") is not None and taker_fills:
        if float(gated["n_fills"]) < 0.1 * float(taker_fills):
            findings.append(
                f"maker fill starvation confirmed: gated fills {gated['n_fills']:.0f} vs "
                f"taker-baseline fills {float(taker_fills):.0f} in the same EVAL-188 replay")
    largest: Optional[str] = None
    if residual_dominates:
        largest = "residual_inventory_adverse_selection_pnl_e188"
    elif sweep.get("0.5") and sweep["0.5"].get("n_pass") == 0:
        largest = "taker_net_edge_absent_below_0.5x_cost_e185_sweep"
    return findings, largest


def build_audit(rs_dir: Path = RS_DIR,
                source_files: Sequence[Tuple[str, str]] = SOURCE_FILES) -> Dict[str, Any]:
    sources: List[Dict[str, Any]] = []
    per_eval: Dict[str, Any] = {}
    docs: Dict[str, Dict[str, Any]] = {}
    for eval_id, filename in source_files:
        path = Path(rs_dir) / filename
        entry: Dict[str, Any] = {"eval": eval_id, "file": filename, "present": path.is_file()}
        if not entry["present"]:
            entry["error"] = "missing"
            sources.append(entry)
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            entry["error"] = f"unreadable:{exc}"
            sources.append(entry)
            continue
        if not isinstance(doc, dict):
            entry["error"] = "not_a_json_object"
            sources.append(entry)
            continue
        docs[eval_id] = doc
        entry["verdict_informational"] = doc.get("verdict")
        sources.append(entry)
        sharpes = _sharpe_values(eval_id, doc)
        slot: Dict[str, Any] = {
            "verdict_informational": doc.get("verdict"),
            "n_sharpes": len(sharpes),
            "best_sharpe": round(max(sharpes), 6) if sharpes else None,
            "mean_sharpe": round(sum(sharpes) / len(sharpes), 6) if sharpes else None,
        }
        checks = doc.get("go_bar_checks") or {}
        if isinstance(checks, dict) and eval_id == "EVAL188":
            slot["gated_sharpe_pooled"] = checks.get("gated_sharpe_pooled")
            slot["fractional_max_drawdown"] = checks.get("fractional_max_drawdown")
        per_eval[eval_id] = slot
    sweep = cost_sweep_e185(docs.get("EVAL185") or {})
    maker = maker_decomposition_e188(docs.get("EVAL188") or {})
    findings, largest = _findings(sweep, maker)
    ok = bool(sources) and all(s["present"] and "error" not in s for s in sources)
    return {
        "report_id": REPORT_ID,
        "generated_at": _utc_now_iso(),
        "task": TASK_LABEL,
        "is_verdict_rung": False,
        "ok": ok,
        "audit_status": "PASS" if ok else "ATTENTION",
        "sources": sources,
        "per_eval": per_eval,
        "cost_sweep_e185": sweep,
        "maker_decomposition_e188": maker,
        "component_measurement": {
            "taker_cost_haircut_sensitivity": "measured (EVAL-185 0.5x/1x/2x sweep)" if sweep else "not_itemized",
            "hedge_fees_usd": "measured (EVAL-188 arms)" if maker else "not_itemized",
            "spread_usd": "measured (EVAL-188 gross_spread_usd)" if maker else "not_itemized",
            "turnover_repositioning": "not_itemized_in_sealed_artifacts",
            "maker_fill_starvation": "measured (EVAL-188 n_fills by arm)" if maker else "not_itemized",
            "residual_inventory_pnl": "measured_as_residual (EVAL-188 net-(spread-fees))" if maker else "not_itemized",
        },
        "findings": findings,
        "largest_measured_loss_component": largest,
        "excluded": "EVAL-189 excluded by construction (Stage-2 pending; never peek/tune it with this audit)",
        "note": ("Non-verdict audit over sealed artifacts only. EVAL-190 Stage-1 must target "
                 "largest_measured_loss_component with exactly one new traded form, defined "
                 "only after the EVAL-189 terminal seal."),
    }


def build_markdown(report: Dict[str, Any]) -> str:
    lines = [
        f"# {report['report_id']} - EVAL-190 Stage-0 sealed cost audit (non-verdict)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Status: `{report.get('audit_status')}` (ok={report.get('ok')})",
        f"- Largest measured loss component: `{report.get('largest_measured_loss_component')}`",
        "",
        "## Findings",
        "",
    ]
    lines.extend(f"- {f}" for f in report.get("findings") or [])
    if not report.get("findings"):
        lines.append("- none (source artifacts missing or components unmeasured)")
    lines.extend(["", "## Per-eval sealed evidence (informational)", ""])
    for eval_id, slot in (report.get("per_eval") or {}).items():
        lines.append(f"- {eval_id}: verdict=`{slot.get('verdict_informational')}` "
                     f"n_sharpes={slot.get('n_sharpes')} best_sharpe={slot.get('best_sharpe')} "
                     f"mean_sharpe={slot.get('mean_sharpe')}")
    lines.extend(["", "## EVAL-185 cost sweep", ""])
    for haircut, row in (report.get("cost_sweep_e185") or {}).items():
        lines.append(f"- cost {haircut}x: n={row['n_configs']} n_pass={row['n_pass']} "
                     f"max_sharpe={row['max_sharpe']} mean_sharpe={row['mean_sharpe']}")
    lines.extend(["", "## EVAL-188 maker decomposition (USD, summed over captures)", ""])
    for arm, row in (report.get("maker_decomposition_e188") or {}).items():
        lines.append(f"- {arm}: fills={row['n_fills']:.0f} gross_spread=${row['gross_spread_usd']} "
                     f"hedge_fees=${row['hedge_fees_usd']} net=${row['net_pnl_usd']} "
                     f"residual=${row['residual_pnl_usd']}")
    lines.extend(["", report.get("note", ""), ""])
    return "\n".join(lines)


def _atomic_write(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def write_report(report: Dict[str, Any], rs_dir: Path = RS_DIR) -> None:
    _atomic_write(Path(rs_dir) / ROLLING_JSON.name,
                  json.dumps(report, indent=2, default=str) + "\n")
    _atomic_write(Path(rs_dir) / ROLLING_MD.name, build_markdown(report))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="EVAL-190 Stage-0 non-verdict sealed-evidence cost audit")
    parser.add_argument("--execute", action="store_true", help="write the rolling audit JSON/MD")
    parser.add_argument("--no-write", action="store_true", help="compute and print; write nothing")
    args = parser.parse_args(argv)
    report = build_audit()
    if args.execute and not args.no_write:
        write_report(report)
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

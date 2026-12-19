#!/usr/bin/env python3
"""Deterministic anti-avoidance gate for EVAL-190 Stage-2 verdict.

Stage-2 is the only EVAL-190 verdict rung: a strictly-forward fresh capture
in ``data/raw/eval190cap``, evaluated with the frozen Stage-1 configuration
(inventory-neutral toxicity-gated maker: sealed EVAL-188 gated replica as
control; treatment adds entry-only-when-flat, reducing-side-only quotes while
held, and bar-end flatten of residual inventory/delta) by the sealed replay
helpers, and sealed append-only as a COMBINED artifact. The gate is runnable
before the capture exists: it reports WAIT_CAPTURE until both real BTC and
ETH three-way captures are present, then requires ``--execute`` to seal the
preregistered GO bar. Under-floor, non-disjoint, or under-powered data seals
``BLOCKED`` inside the COMBINED artifact -- never ``NO-GO`` -- and BLOCKED is
NON-TERMINAL: recorded append-only, next session acquires a fresh forward
capture and re-executes. Only COMBINED artifacts whose verdict is
``GO CONFIRMED`` or ``NO-GO CONFIRMED (PASS)`` are terminal. Disjointness is
enforced against ``SEALED_WINDOWS`` (incl. the terminal EVAL-189 window) plus
the ``FORWARD_FLOOR_START`` bound (the EVAL-189 seal instant): a trailing
retry window may overlap a prior BLOCKED attempt window, but never a sealed
verdict window. Mirrors the sealed EVAL-189 gate pattern; new script only,
never edits sealed artifacts or ``src/``.

Earliest eligible trailing-window end (preregistration, binding):
2026-12-18T17:59:19Z (preregistration generated_at + 3.7d + 0.3d safety,
the sealed EVAL-189 gate convention). Acquiring exactly then starts the
trailing 3.7-day window 0.3d after the preregistration instant, strictly
after the 2026-12-14T17:57:42Z seal floor.
The scheduled watcher ``scripts/eval190_scheduled_stage2.py`` sleeps until
that instant and then acquires + seals unattended.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

_E190 = None
_E62 = None


def _load_e190():
    global _E190
    if _E190 is None:
        import scripts.eval190_inventory_neutral_maker_replay as mod

        _E190 = mod
    return _E190


def _load_e62():
    global _E62
    if _E62 is None:
        import scripts.eval62_orderflow_realized_vol_markpath as mod

        _E62 = mod
    return _E62


RS_DIR = ROOT / "research_state"
TASK_ID = "INIT-2026-12-14T17:59:19Z-EVAL190-INVENTORY-NEUTRAL-MAKER"
TASK_LABEL = "EVAL190-INVENTORY-NEUTRAL-TOX-GATED-MAKER"
REPORT_ID = "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED"
PREREG_GLOB = "EVAL_190_STAGE1_PREREGISTRATION_*"
COMBINED_GLOB = "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*"
BLOCKED_GLOB = "EVAL_190_INVENTORY_NEUTRAL_MAKER_BLOCKED_*"
RUNNER_REL = "scripts/eval190_inventory_neutral_maker_replay.py"
CAPTURE_DIR = ROOT / "data" / "raw" / "eval190cap"
UNDERLYINGS: Tuple[str, ...] = ("BTC", "ETH")
ACQUIRE_DAYS = 3.7
# 60 (not the acquisition default 30): at 30, eval188cap ETH had only 142
# distinct traded instruments (< 150 floor leg), sealing attempt #3 BLOCKED.
ACQUIRE_MAX_PER_EXPIRY = 60
FORWARD_FLOOR_START = "2026-12-14T17:57:42Z"
PREREG_GENERATED_AT = "2026-12-14T17:59:19Z"
SEALED_WINDOWS: Tuple[Tuple[str, str], ...] = (
    ("2026-11-09T06:48:16Z", "2026-11-16T06:48:16Z"),
    ("2026-11-18T13:58:43Z", "2026-11-22T06:46:43Z"),
    ("2026-12-06T15:53:08Z", "2026-12-10T08:41:08Z"),
    ("2026-12-06T18:09:14Z", "2026-12-10T10:57:14Z"),
    ("2026-12-11T00:15:14Z", "2026-12-14T17:03:14Z"),
)
MIN_POOLED_EVAL_BARS = 790
MIN_TREATMENT_FILLS_PER_UNDERLYING = 30
MAX_FRACTIONAL_DRAWDOWN = 0.20
BH_ALPHA = 0.1

EXIT_SEALED = 0
EXIT_FAILED = 1
EXIT_WAIT_CAPTURE = 10
EXIT_WAIT_RUNNER = 20
EXIT_DUE = 30

TERMINAL_VERDICTS = ("GO CONFIRMED", "NO-GO CONFIRMED (PASS)")

_ISO_RE = re.compile(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z)")
_STAMP_RE = re.compile(r"(\d{8}T\d{6}(?:\d+)?Z)")
_VERDICT_MD_RE = re.compile(r"Verdict: `([^`]+)`")


def _parse_iso(text: Any) -> Optional[datetime]:
    if not isinstance(text, str):
        return None
    match = _ISO_RE.search(text)
    if not match:
        return None
    raw = match.group(1)
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _to_stamp(iso_ts: str) -> str:
    dt = _parse_iso(iso_ts)
    if dt is None:
        raise ValueError(f"not an ISO-8601 UTC timestamp: {iso_ts!r}")
    return dt.strftime("%Y%m%dT%H%M%SZ")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def earliest_trailing_window_end() -> str:
    # Preregistration binding instant: 2026-12-18T17:59:19Z. That equals
    # preregistration generated_at (2026-12-14T17:59:19Z) + 3.7d + 0.3d
    # safety -- the same convention as the sealed EVAL-189 gate (floor +
    # ACQUIRE_DAYS + 0.3d): acquiring exactly then starts the trailing
    # 3.7-day window 0.3d after the preregistration instant, strictly
    # after FORWARD_FLOOR_START (the EVAL-189 seal instant), with fetch
    # jitter margin. The stated instant itself is unchanged.
    base = _parse_iso(PREREG_GENERATED_AT)
    if base is None:
        raise ValueError(f"bad PREREG_GENERATED_AT: {PREREG_GENERATED_AT!r}")
    return (base + timedelta(days=ACQUIRE_DAYS) + timedelta(days=0.3)).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


EARLIEST_TRAILING_WINDOW_END = "2026-12-18T17:59:19Z"


def task_floor_stamp(task_id: str = TASK_ID) -> str:
    match = _ISO_RE.search(task_id)
    if not match:
        raise ValueError(f"task id has no ISO-8601 UTC timestamp: {task_id!r}")
    return _to_stamp(match.group(1))


def _artifact_verdict(path: Path) -> Optional[str]:
    try:
        if path.suffix == ".json":
            doc = json.loads(path.read_text())
            if isinstance(doc, dict) and isinstance(doc.get("verdict"), str):
                return doc["verdict"]
            return None
        if path.suffix == ".md":
            match = _VERDICT_MD_RE.search(path.read_text())
            return match.group(1) if match else None
    except Exception:  # noqa: BLE001
        return None
    return None


def detect_seal(
    research_state_dir: Path = RS_DIR,
    *,
    task_id: str = TASK_ID,
    combined_glob: str = COMBINED_GLOB,
    blocked_glob: str = BLOCKED_GLOB,
) -> Dict[str, Any]:
    rs = Path(research_state_dir)
    floor = task_floor_stamp(task_id)
    hits: List[Dict[str, str]] = []
    blocked_hits: List[Dict[str, str]] = []
    if rs.is_dir():
        for pattern, kind in ((combined_glob, "COMBINED"), (blocked_glob, "BLOCKED")):
            for path in sorted(rs.glob(pattern)):
                if not path.is_file():
                    continue
                stamps = _STAMP_RE.findall(path.name)
                if not stamps:
                    continue
                top = max(stamps)
                if top < floor:
                    continue
                verdict = _artifact_verdict(path)
                entry = {"name": path.name, "stamp": top, "kind": kind}
                if verdict is not None:
                    entry["verdict"] = verdict
                if verdict == "BLOCKED" or kind == "BLOCKED":
                    blocked_hits.append(entry)
                else:
                    hits.append(entry)
    return {
        "sealed": bool(hits),
        "artifacts": hits,
        "blocked_artifacts": blocked_hits,
        "floor_stamp": floor,
    }


def capture_inventory(capture_dir: Path = CAPTURE_DIR) -> Dict[str, Any]:
    directory = Path(capture_dir)
    btc = sorted(p.name for p in directory.glob("three_way_BTC_*.json")) if directory.is_dir() else []
    eth = sorted(p.name for p in directory.glob("three_way_ETH_*.json")) if directory.is_dir() else []
    return {
        "dir": str(directory),
        "btc": btc,
        "eth": eth,
        "present": bool(btc and eth),
    }


def window_forward_disjoint_ok(window: Any) -> bool:
    if not isinstance(window, (list, tuple)) or len(window) != 2:
        return False
    start = _parse_iso(window[0])
    end = _parse_iso(window[1])
    floor = _parse_iso(FORWARD_FLOOR_START)
    if start is None or end is None or floor is None or not start < end:
        return False
    if not start > floor:
        return False
    for sealed_start, sealed_end in SEALED_WINDOWS:
        s0 = _parse_iso(sealed_start)
        s1 = _parse_iso(sealed_end)
        if s0 is None or s1 is None:
            continue
        if start < s1 and s0 < end:
            return False
    return True


def fractional_max_drawdown(returns: Sequence[float]) -> float:
    curve = 0.0
    peak = 0.0
    worst = 0.0
    for r in returns:
        curve += float(r)
        peak = max(peak, curve)
        worst = max(worst, peak - curve)
    return worst


def bh_any_reject(pvalues: Sequence[float], alpha: float = BH_ALPHA) -> bool:
    ps = sorted(float(p) for p in pvalues if p is not None)
    m = len(ps)
    if m == 0:
        return False
    return any(p <= alpha * (i + 1) / m for i, p in enumerate(ps))


def _per_underlying(report: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    for cap in report.get("captures") or []:
        und = str(cap.get("underlying") or "").upper()
        if und not in UNDERLYINGS:
            continue
        slot = out.setdefault(und, {
            "n_captures": 0, "treatment_sharpes": [], "control_sharpes": [],
            "n_fills_treatment": 0, "residual_treatment_usd": 0.0,
            "eval_returns_treatment": [], "eval_returns_control": [],
            "floor_ok": True, "forward_disjoint_ok": True, "pvalues": [],
        })
        slot["n_captures"] += 1
        treatment = (cap.get("arms") or {}).get("treatment_inventory_neutral_maker") or {}
        control = (cap.get("arms") or {}).get("control_e188_gated_replica") or {}
        slot["treatment_sharpes"].append(float(treatment.get("net_sharpe") or 0.0))
        slot["control_sharpes"].append(float(control.get("net_sharpe") or 0.0))
        slot["n_fills_treatment"] += int(treatment.get("n_fills") or 0)
        slot["residual_treatment_usd"] += float(
            treatment.get("residual_inventory_pnl_usd") or 0.0)
        slot["eval_returns_treatment"].extend(
            float(r) for r in treatment.get("eval_returns") or [])
        slot["eval_returns_control"].extend(
            float(r) for r in control.get("eval_returns") or [])
        slot["floor_ok"] = bool(slot["floor_ok"] and (cap.get("floor") or {}).get("ok"))
        slot["forward_disjoint_ok"] = bool(
            slot["forward_disjoint_ok"] and window_forward_disjoint_ok(cap.get("window")))
        comp = (cap.get("comparison") or {}).get(
            "paired_permutation_treatment_vs_control") or {}
        if "p_value" in comp:
            slot["pvalues"].append(float(comp["p_value"]))
    return out


def compute_verdict(report: Dict[str, Any]) -> Dict[str, Any]:
    per = _per_underlying(report)
    cfg = (report.get("config_frozen") or {}).get(
        "treatment_inventory_neutral_maker") or dict(_load_e190().TREATMENT_CONFIG)
    underlyings_present = all(u in per and per[u]["n_captures"] > 0 for u in UNDERLYINGS)
    floor_ok = bool(underlyings_present and all(per[u]["floor_ok"] for u in UNDERLYINGS if u in per))
    disjoint_ok = bool(underlyings_present and all(
        per[u]["forward_disjoint_ok"] for u in UNDERLYINGS if u in per))

    treatment_rets: List[float] = []
    diffs: List[float] = []
    sharpes: Dict[str, float] = {}
    for und in UNDERLYINGS:
        slot = per.get(und)
        if not slot:
            sharpes[und] = 0.0
            continue
        sharpes[und] = round(mean(slot["treatment_sharpes"]), 6) \
            if slot["treatment_sharpes"] else 0.0
        treatment_rets.extend(slot["eval_returns_treatment"])
        diffs.extend(t - c for t, c in zip(
            slot["eval_returns_treatment"], slot["eval_returns_control"]))
    pooled_sharpe = round(mean([sharpes[u] for u in UNDERLYINGS]), 6) \
        if underlyings_present else 0.0
    pooled_bars = len(treatment_rets)
    fills_per_underlying = {
        u: int(per.get(u, {}).get("n_fills_treatment", 0)) for u in UNDERLYINGS}
    fills_power_ok = bool(underlyings_present and all(
        fills_per_underlying[u] >= MIN_TREATMENT_FILLS_PER_UNDERLYING
        for u in UNDERLYINGS))
    power_ok = bool(pooled_bars >= MIN_POOLED_EVAL_BARS and fills_power_ok)
    residual_treatment_pooled = round(
        sum(float(per.get(u, {}).get("residual_treatment_usd") or 0.0)
            for u in UNDERLYINGS), 6) if underlyings_present else 0.0
    nonzero_per_underlying = {
        u: sum(1 for r in (per.get(u, {}).get("eval_returns_treatment") or [])
               if abs(float(r)) > 1e-12)
        for u in UNDERLYINGS}

    import scripts.eval188_tox_gated_liquidity_replay as e188

    perm = e188._permutation_test(
        diffs, int(cfg.get("permutation_seed", 20261126)),
        int(cfg.get("permutation_reps", 2000)))
    boot = e188._bootstrap_ci(
        treatment_rets, int(cfg.get("permutation_seed", 20261126)),
        int(cfg.get("bootstrap_reps", 2000)), int(cfg.get("bootstrap_block", 5)))
    pvalues: List[float] = []
    for und in UNDERLYINGS:
        pvalues.extend(per.get(und, {}).get("pvalues") or [])

    frac_mdd = fractional_max_drawdown(treatment_rets)
    checks = {
        "underlyings_present": bool(underlyings_present),
        "floor_ok": floor_ok,
        "forward_disjoint_ok": disjoint_ok,
        "power_ok": bool(power_ok),
        "pooled_eval_bars": pooled_bars,
        "min_pooled_eval_bars": MIN_POOLED_EVAL_BARS,
        "treatment_fills_power_ok": bool(fills_power_ok),
        "n_fills_treatment_per_underlying": fills_per_underlying,
        "min_treatment_fills_per_underlying": MIN_TREATMENT_FILLS_PER_UNDERLYING,
        "n_nonzero_return_bars_treatment_per_underlying": nonzero_per_underlying,
        "treatment_sharpe_btc": sharpes.get("BTC", 0.0),
        "treatment_sharpe_eth": sharpes.get("ETH", 0.0),
        "treatment_sharpe_pooled": pooled_sharpe,
        "sharpe_all_positive": bool(
            underlyings_present and sharpes.get("BTC", 0.0) > 0
            and sharpes.get("ETH", 0.0) > 0 and pooled_sharpe > 0),
        "residual_inventory_pnl_treatment_pooled_usd": residual_treatment_pooled,
        "residual_nonnegative_pooled": bool(
            underlyings_present and residual_treatment_pooled >= 0),
        "nonzero_returns_positive": bool(underlyings_present and all(
            nonzero_per_underlying[u] > 0 for u in UNDERLYINGS)),
        "fractional_max_drawdown": round(frac_mdd, 8),
        "drawdown_ok": bool(frac_mdd <= MAX_FRACTIONAL_DRAWDOWN),
        "paired_permutation_pooled": perm,
        "permutation_ok": bool(float(perm.get("p_value", 1.0)) < 0.05),
        "block_bootstrap_ci_treatment_mean_return": boot,
        "bootstrap_ok": bool(boot and float(boot[0]) > 0),
        "bh_fdr_any_reject_alpha_0.1": bh_any_reject(pvalues),
        "per_underlying_permutation_pvalues": pvalues,
    }
    go_ok = all(checks[k] for k in (
        "sharpe_all_positive", "residual_nonnegative_pooled",
        "nonzero_returns_positive", "drawdown_ok",
        "permutation_ok", "bootstrap_ok", "bh_fdr_any_reject_alpha_0.1"))
    if not (floor_ok and disjoint_ok and power_ok):
        verdict = "BLOCKED"
    elif go_ok:
        verdict = "GO CONFIRMED"
    else:
        verdict = "NO-GO CONFIRMED (PASS)"
    return {"verdict": verdict, "checks": checks}


def build_combined_document(
    report: Dict[str, Any], *, task_label: str = TASK_LABEL
) -> Dict[str, Any]:
    outcome = compute_verdict(report)
    return {
        "report_id": REPORT_ID,
        "generated_at": _utc_now_iso(),
        "task": task_label,
        "is_verdict_rung": True,
        "verdict": outcome["verdict"],
        "go_bar_checks": outcome["checks"],
        "config_frozen": report.get("config_frozen"),
        "stage2_config_frozen": report.get("stage2_config_frozen"),
        "capture_dir": report.get("capture_dir"),
        "underlyings": list(UNDERLYINGS),
        "n_captures": report.get("n_captures"),
        "captures": report.get("captures"),
        "pooled": report.get("pooled"),
        "forward_floor_start": FORWARD_FLOOR_START,
        "sealed_windows": [list(w) for w in SEALED_WINDOWS],
        "note": (
            "EVAL-190 Stage-2 verdict on a strictly-forward fresh capture with "
            "the frozen Stage-1 configuration. GO CONFIRMED only if every "
            "preregistered GO-bar check passes (treatment Sharpe positive on "
            "BTC/ETH/pooled, pooled residual inventory P&L >= 0, permutation "
            "p<0.05, bootstrap CI lower>0, BH-FDR any-reject, power, drawdown); "
            "BLOCKED (never NO-GO) when floor, disjointness, or power fails."
        ),
    }


def _build_combined_md(doc: Dict[str, Any]) -> str:
    lines = [
        f"# {doc['report_id']} - EVAL-190 Stage-2 verdict",
        "",
        f"- Generated: `{doc.get('generated_at')}`",
        f"- Task: `{doc.get('task')}`",
        f"- Verdict: `{doc.get('verdict')}`",
        f"- Captures: `{doc.get('n_captures')}`",
        "",
        "## GO-bar checks",
        "",
    ]
    for key, value in (doc.get("go_bar_checks") or {}).items():
        lines.append(f"- {key}: `{value}`")
    lines.extend(["", doc.get("note", ""), ""])
    return "\n".join(lines)


def _seal_document(doc: Dict[str, Any]) -> Dict[str, Any]:
    return _load_e62()._seal(REPORT_ID, doc, _build_combined_md)


def _child_env() -> Dict[str, str]:
    env = dict(os.environ)
    deps = str(ROOT / ".venv-deps")
    env["PYTHONPATH"] = deps + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    return env


def _is_stage2_capture_dir(capture_dir: Path) -> bool:
    return any(p.lower().startswith("eval190cap") for p in Path(capture_dir).parts)


def runner_present_and_green(
    *, capture_dir: Path = CAPTURE_DIR, runner_rel: str = RUNNER_REL
) -> Dict[str, Any]:
    runner = ROOT / runner_rel
    if not runner.is_file():
        return {"runner_present": False, "runner_green": False,
                "runner": str(runner), "reason": "runner_missing"}
    cmd = [sys.executable, str(runner), "--capture-dir", str(capture_dir), "--no-write"]
    # The EVAL-190 gate is the designated Stage-2 verdict authority; it
    # explicitly authorizes the Stage-2 capture path so the preregistered
    # Stage-1 peeking guard still protects every standalone Stage-1/CLI
    # invocation (default refusal unchanged).
    if _is_stage2_capture_dir(capture_dir):
        cmd.append("--allow-stage2-capture-dir")
    try:
        proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, env=_child_env())
    except Exception as exc:  # noqa: BLE001
        return {"runner_present": True, "runner_green": False,
                "runner": str(runner), "reason": f"runner_error:{exc}"}
    return {
        "runner_present": True,
        "runner_green": bool(proc.returncode == 0),
        "runner": str(runner),
        "returncode": proc.returncode,
        "tail": (proc.stdout + proc.stderr)[-4000:],
    }


def decide_phase(*, sealed: bool, capture_present: bool, runner_green: bool) -> str:
    if sealed:
        return "SEALED"
    if not capture_present:
        return "WAIT_CAPTURE"
    if not runner_green:
        return "WAIT_RUNNER"
    return "DUE"


def acquisition_command(
    capture_dir: Path = CAPTURE_DIR, *, end_iso: Optional[str] = None
) -> List[str]:
    if end_iso is None:
        now_iso = _utc_now_iso()
        earliest = earliest_trailing_window_end()
        now_dt, earliest_dt = _parse_iso(now_iso), _parse_iso(earliest)
        end_iso = now_iso if (now_dt is not None and earliest_dt is not None
                              and now_dt >= earliest_dt) else earliest
    return [
        sys.executable,
        "scripts/eval60_acquire_three_way.py",
        "--underlying", "BTC",
        "--underlying", "ETH",
        "--days", str(ACQUIRE_DAYS),
        "--end", end_iso or _utc_now_iso(),
        "--max-per-expiry", str(ACQUIRE_MAX_PER_EXPIRY),
        "--out-dir", str(capture_dir),
        "--seal",
    ]


def _readiness_evidence(
    research_state_dir: Path = RS_DIR, *, capture_dir: Path = CAPTURE_DIR
) -> Dict[str, Any]:
    prereg = sorted(Path(research_state_dir).glob(PREREG_GLOB))
    inv = capture_inventory(capture_dir)
    return {
        "task_id": TASK_ID,
        "prereg_present": bool(prereg),
        "prereg_files": [p.name for p in prereg],
        "capture_dir": str(capture_dir),
        "capture_present": inv["present"],
        "capture_btc": inv["btc"],
        "capture_eth": inv["eth"],
        "underlyings": list(UNDERLYINGS),
        "forward_floor_start": FORWARD_FLOOR_START,
        "sealed_windows": [list(w) for w in SEALED_WINDOWS],
        "acquire_days": float(ACQUIRE_DAYS),
        "acquire_max_per_expiry": int(ACQUIRE_MAX_PER_EXPIRY),
        "earliest_trailing_window_end": earliest_trailing_window_end(),
        "acquisition_not_before": earliest_trailing_window_end(),
        "acquisition_window_eligible_now": bool(
            (_parse_iso(_utc_now_iso()) or datetime.min.replace(tzinfo=timezone.utc))
            >= (_parse_iso(earliest_trailing_window_end())
                or datetime.max.replace(tzinfo=timezone.utc))),
        "acquisition_command": acquisition_command(capture_dir),
        "runner": RUNNER_REL,
        "stage2_config_frozen": {
            "z_gate": 1.5, "z_kill": 3.0,
            "hedge_fee_bps": 5.0, "maker_fee_bps": 0.0,
            "quote_size": 1.0, "max_inventory": 2.0,
            "flatten_at_bar_end": True,
            "quote_skew": "inventory_reducing_only_when_held",
            "entry_only_when_flat": True,
            "eval_half": 0.5, "zwindow": 20,
            "min_pooled_eval_bars": 790,
            "min_treatment_fills_per_underlying": 30,
        },
    }


def _run(cmd: Sequence[str]) -> Tuple[int, str]:
    proc = subprocess.run(list(cmd), cwd=str(ROOT), capture_output=True, text=True, env=_child_env())
    return proc.returncode, proc.stdout + proc.stderr


def run_seal_gate_check(
    *, task_id: str = TASK_ID, research_state_dir: Path = RS_DIR
) -> Tuple[int, str]:
    cmd = [
        sys.executable,
        str(ROOT / "scripts" / "check_session_sealed.py"),
        "--task-id", task_id,
        "--glob", PREREG_GLOB,
        "--require-any-glob", COMBINED_GLOB,
        "--require-any-glob", BLOCKED_GLOB,
    ]
    return _run(cmd)


def execute_phaseb(
    *,
    capture_dir: Path = CAPTURE_DIR,
    research_state_dir: Path = RS_DIR,
    task_id: str = TASK_ID,
    check_seal_gate: bool = True,
) -> Dict[str, Any]:
    inv = capture_inventory(capture_dir)
    if not inv["present"]:
        return {"ok": False, "step": "capture", "reason": "missing_capture",
                "detail": "both real BTC and ETH three-way captures are required"}
    try:
        report = _load_e190().run_eval190(
            capture_dir=str(capture_dir), write=False, task_label=TASK_LABEL,
            allow_stage2_capture_dir=True)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "step": "runner", "reason": f"runner_error:{exc}"}
    steps: List[Dict[str, Any]] = [
        {"step": "capture", "status": "ok", "files": inv["btc"] + inv["eth"]},
        {"step": "runner", "status": "ok", "n_captures": report.get("n_captures")},
    ]
    doc = build_combined_document(report)
    try:
        written = _seal_document(doc)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "step": "seal", "reason": f"seal_error:{exc}", "steps": steps}
    steps.append({"step": "seal", "status": "ok", "written": written,
                   "verdict": doc["verdict"]})
    if not check_seal_gate:
        return {"ok": True, "step": "seal", "steps": steps, "document": doc}
    gate_rc, gate_out = run_seal_gate_check(task_id=task_id, research_state_dir=research_state_dir)
    steps.append({"step": "seal_gate", "status": "ok" if gate_rc == 0 else "failed",
                   "rc": gate_rc, "tail": gate_out[-4000:]})
    return {"ok": bool(gate_rc == 0), "step": "seal_gate", "steps": steps, "document": doc}


def _emit(payload: Dict[str, Any]) -> None:
    print(json.dumps(payload, indent=2, default=str))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="EVAL-190 inventory-neutral maker Stage-2 arbiter")
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--capture-dir", default=str(CAPTURE_DIR))
    parser.add_argument("--research-state-dir", default=str(RS_DIR))
    parser.add_argument("--task-id", default=TASK_ID)
    args = parser.parse_args(argv)

    capture_dir = Path(args.capture_dir)
    research_state_dir = Path(args.research_state_dir)
    sealed = detect_seal(research_state_dir, task_id=args.task_id)
    if sealed["sealed"]:
        gate_rc, gate_out = run_seal_gate_check(
            task_id=args.task_id, research_state_dir=research_state_dir)
        _emit({
            "phase": "SEALED" if gate_rc == 0 else "FAILED",
            "exit_code": EXIT_SEALED if gate_rc == 0 else EXIT_FAILED,
            "seal_gate_rc": gate_rc,
            "artifacts": sealed["artifacts"],
            "seal_gate_tail": gate_out[-4000:],
            "note": "EVAL-190 already sealed; idempotent no-op",
        })
        return EXIT_SEALED if gate_rc == 0 else EXIT_FAILED

    inv = capture_inventory(capture_dir)
    evidence = _readiness_evidence(research_state_dir, capture_dir=capture_dir)
    evidence["prior_seal_check"] = sealed
    if not inv["present"]:
        _emit({
            "phase": "WAIT_CAPTURE",
            "exit_code": EXIT_WAIT_CAPTURE,
            "readiness": evidence,
            "contract": (
                "HEAVY WORK REQUIRED: acquire a strictly forward 3.7-day real BTC+ETH "
                f"capture with window start strictly after {FORWARD_FLOOR_START} and "
                "disjoint from all sealed windows, using the frozen Stage-1 "
                "configuration. Do not substitute any sealed capture. Earliest "
                "trailing-window end is 2026-12-18T17:59:19Z (the printed command's "
                "--end is clamped to it: never run a manual acquisition before "
                "acquisition_not_before, its window would start at/below the floor "
                "and seal BLOCKED by construction). The persistent watcher "
                "scripts/eval190_scheduled_stage2.py sleeps until that instant, "
                "then acquires and seals in-session-equivalent unattended; a "
                "session before then verifies the watcher is alive (restart it "
                "if dead) plus gate/runner green -- never idle waiting."
            ),
        })
        return EXIT_WAIT_CAPTURE

    green = runner_present_and_green(capture_dir=capture_dir)
    evidence["runner_check"] = green
    if not green.get("runner_green"):
        _emit({
            "phase": "WAIT_RUNNER",
            "exit_code": EXIT_WAIT_RUNNER,
            "readiness": evidence,
            "contract": "Fix the EVAL-190 replay runner and make --no-write green",
        })
        return EXIT_WAIT_RUNNER

    if not args.execute:
        _emit({
            "phase": "DUE",
            "exit_code": EXIT_DUE,
            "readiness": evidence,
            "contract": "Re-run with --execute to seal the EVAL-190 Stage-2 verdict",
        })
        return EXIT_DUE

    result = execute_phaseb(capture_dir=capture_dir, research_state_dir=research_state_dir,
                            task_id=args.task_id)
    if result.get("ok"):
        sealed2 = detect_seal(research_state_dir, task_id=args.task_id)
        gate_rc, gate_out = run_seal_gate_check(
            task_id=args.task_id, research_state_dir=research_state_dir)
        doc = result.get("document") or {}
        terminal = doc.get("verdict") in TERMINAL_VERDICTS
        _emit({
            "phase": "SEALED" if terminal else "BLOCKED_RECORDED",
            "exit_code": EXIT_SEALED if terminal else EXIT_FAILED,
            "verdict": doc.get("verdict"),
            "seal_gate_rc": gate_rc,
            "artifacts": sealed2["artifacts"],
            "blocked_artifacts": sealed2["blocked_artifacts"],
            "steps": result.get("steps"),
            "seal_gate_tail": gate_out[-4000:],
            "contract": (
                "Terminal verdict sealed."
                if terminal else
                "BLOCKED is non-terminal (append-only record). Acquire a fresh "
                "strictly-forward floor-compliant capture and re-execute."
            ),
        })
        return EXIT_SEALED if terminal else EXIT_FAILED

    _emit({
        "phase": "FAILED",
        "exit_code": EXIT_FAILED,
        "failed_step": result.get("step"),
        "detail": result.get("detail") or result.get("reason"),
        "steps": result.get("steps"),
        "contract": "Fix the failed step and re-run with --execute",
    })
    return EXIT_FAILED


if __name__ == "__main__":
    raise SystemExit(main())

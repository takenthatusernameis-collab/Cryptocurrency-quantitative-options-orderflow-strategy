#!/usr/bin/env python3
"""Deterministic anti-avoidance gate for FOCUS-20270102 BTC order-flow Stage-2.

Stage-2 is the only FOCUS verdict rung: one fresh, strictly-forward, disjoint
real BTC three-way capture (>= 3.7d, >= 200 primary pairs, window start
strictly after 2026-12-14T17:57:42Z and disjoint from every sealed window)
evaluated with the frozen Stage-1 configuration by the Stage-2 engine, then
sealed append-only as a COMBINED artifact. Before the capture exists the gate
reports WAIT_CAPTURE before the frozen earliest end 2027-01-06T08:25:00Z and
DUE once that end is reached (or when a fresh capture is present and the runner
is green); an under-floor/non-disjoint/under-powered capture seals BLOCKED
inside a BLOCKED artifact -- never NO-GO -- and BLOCKED is NON-TERMINAL
(recorded append-only; a future compliant window re-executes).
Only COMBINED artifacts whose verdict is GO CONFIRMED or NO-GO CONFIRMED
(PASS) are terminal. Disjointness is enforced against SEALED_WINDOWS (the
EVAL-190/189/186/188/189 BTC pool plus the EVAL-190 ETH-free BTC windows)
plus the FORWARD_FLOOR_START bound. Mirrors the sealed EVAL-189/190 gate
pattern; new script only, never edits sealed artifacts or src/.

The scheduled watcher ``focus_..._scheduled_stage2.py`` sleeps to the frozen
earliest end, acquires BTC once via eval60, then runs this gate once with
exactly one watcher. Sessions before then verify watcher alive + gate/runner
green; never idle-wait, never manual-acquire early.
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
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.focus_20270102_btc_options_oflow_stage2_runner as runner  # noqa: E402
import scripts.eval62_orderflow_realized_vol_markpath as e62  # noqa: E402

RS_DIR = ROOT / "research_state"
TASK_ID = "INIT-2027-01-02T08:25:00Z-FOCUS-BTC-OF-ORDER-FLOW-STAGE2"
TASK_LABEL = "FOCUS20270102-BTC-OF-ORDER-FLOW-STAGE2"
REPORT_ID = "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2_COMBINED"
BLOCKED_ID = "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2_BLOCKED"
PREREG_GLOB = "FOCUS_20270102_BTC_OPTIONS_OFLOW_PREREGISTRATION_*"
COMBINED_GLOB = "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2_COMBINED_*"
BLOCKED_GLOB = "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2_BLOCKED_*"
RUNNER_REL = "scripts/focus_20270102_btc_options_oflow_stage2_runner.py"
CAPTURE_DIR = ROOT / "data" / "raw" / "eval20270102focuscap"
UNDERLYINGS: Tuple[str, ...] = ("BTC",)
ACQUIRE_DAYS = 3.7
ACQUIRE_MAX_PER_EXPIRY = 60
FORWARD_FLOOR_START = runner.FORWARD_FLOOR_START
PREREG_GENERATED_AT = runner.PREREG_GENERATED_AT
EARLIEST_TRAILING_WINDOW_END = runner.EARLIEST_TRAILING_WINDOW_END
SEALED_WINDOWS = runner.SEALED_WINDOWS
MIN_SPAN_SECONDS = runner.MIN_SPAN_SECONDS
MIN_EVALUATION_BARS = runner.MIN_EVALUATION_BARS

EXIT_SEALED = 0
EXIT_FAILED = 1
EXIT_WAIT_CAPTURE = 10
EXIT_WAIT_RUNNER = 20
EXIT_DUE = 30

TERMINAL_VERDICTS = ("GO CONFIRMED", "NO-GO CONFIRMED (PASS)")

_ISO_RE = re.compile(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z)")
_STAMP_RE = re.compile(r"(\d{8}T\d{6}(?:\d+)?Z)")
_VERDICT_MD_RE = re.compile(r"Verdict: \*\*`?([^`*]+)`?\*\*")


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
        parsed = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _to_stamp(iso_ts: str) -> str:
    dt = _parse_iso(iso_ts)
    if dt is None:
        raise ValueError(f"bad ISO-8601 timestamp: {iso_ts!r}")
    return dt.strftime("%Y%m%dT%H%M%SZ")


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def earliest_trailing_window_end() -> str:
    return EARLIEST_TRAILING_WINDOW_END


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


def detect_seal(research_state_dir: Path = RS_DIR, *,
                task_id: str = TASK_ID,
                combined_glob: str = COMBINED_GLOB,
                blocked_glob: str = BLOCKED_GLOB) -> Dict[str, Any]:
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
    return {"dir": str(directory), "btc": btc, "present": bool(btc)}


def _capture_paths(capture_dir: Path) -> List[Path]:
    directory = Path(capture_dir)
    return sorted(directory.glob("three_way_BTC_*.json")) if directory.is_dir() else []


def capture_eligible(capture_dir: Path = CAPTURE_DIR) -> Tuple[bool, str]:
    paths = _capture_paths(capture_dir)
    if not paths:
        return False, "no_three_way_BTC_capture"
    for path in paths:
        payload = runner._capture_payload(path)
        if payload is None:
            return False, f"json_parse_error:{path.name}"
        ok, reason = runner.validate_fresh_capture(payload)
        if not ok:
            return False, f"{path.name}: {reason}"
    return True, ""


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


def _child_env() -> Dict[str, str]:
    env = dict(os.environ)
    venv = ROOT / ".venv-deps"
    if venv.is_dir():
        env["PYTHONPATH"] = str(venv) + os.pathsep + env.get("PYTHONPATH", "")
    return env


def decide_phase(*, sealed: bool, capture_present: bool, capture_eligible_ok: bool,
                runner_green: bool, eligible_now: bool) -> str:
    if sealed:
        return "SEALED"
    if not capture_present:
        return "DUE" if eligible_now else "WAIT_CAPTURE"
    if not capture_eligible_ok:
        return "DUE" if eligible_now else "WAIT_CAPTURE"
    if not runner_green:
        return "WAIT_RUNNER"
    return "DUE"


def acquisition_command(capture_dir: Path = CAPTURE_DIR, *,
                       end_iso: Optional[str] = None) -> List[str]:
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
        "--days", str(ACQUIRE_DAYS),
        "--end", end_iso or _utc_now_iso(),
        "--max-per-expiry", str(ACQUIRE_MAX_PER_EXPIRY),
        "--out-dir", str(capture_dir),
        "--seal",
    ]


def runner_present_and_green(*, capture_dir: Path = CAPTURE_DIR) -> Dict[str, Any]:
    runner = ROOT / RUNNER_REL
    if not runner.is_file():
        return {"runner_present": False, "runner_green": False,
                "runner": str(runner), "reason": "runner_missing"}
    cmd = [sys.executable, str(runner),
           "--capture-dir", str(capture_dir),
           "--allow-stage2-capture-dir", "--no-write"]
    try:
        proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                              env=_child_env())
    except Exception as exc:  # noqa: BLE001
        return {"runner_present": True, "runner_green": False,
                "runner": str(runner), "reason": f"runner_error:{exc}"}
    return {"runner_present": True, "runner_green": bool(proc.returncode == 0),
            "runner": str(runner), "returncode": proc.returncode,
            "tail": (proc.stdout + proc.stderr)[-4000:]}


def run_seal_gate_check(*, task_id: str = TASK_ID,
                       research_state_dir: Path = RS_DIR) -> Tuple[int, str]:
    cmd = [
        sys.executable,
        str(ROOT / "scripts" / "check_session_sealed.py"),
        "--task-id", task_id,
        "--glob", PREREG_GLOB,
        "--require-any-glob", COMBINED_GLOB,
    ]
    proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                          env=_child_env())
    return int(proc.returncode), proc.stdout + proc.stderr


def _build_blocked_document(report: Dict[str, Any], *,
                            reason: str) -> Dict[str, Any]:
    return {
        "report_id": BLOCKED_ID,
        "eval_id": "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE2",
        "generated_at": runner._utc_now_iso(),
        "task": TASK_LABEL,
        "is_verdict_rung": True,
        "stage1_only": False,
        "prereg_id": "FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE1",
        "prereg_stamp": "20270102T082500Z",
        "verdict": "BLOCKED",
        "terminal": False,
        "reason": reason,
        "forward_floor_start": FORWARD_FLOOR_START,
        "earliest_trailing_window_end": EARLIEST_TRAILING_WINDOW_END,
        "frozen_config": report.get("frozen_config"),
        "capture_dir": str(CAPTURE_DIR),
        "blocked_detail": report.get("blocked_detail") or reason,
        "errors": report.get("errors", []),
        "forbidden": [
            "synthetic/offline data",
            "manual pre-floor acquisition",
            "tuning frozen config/thresholds",
            "treating BLOCKED/underpowered as NO-GO",
            "re-running/re-litigating/re-sealing sealed EVAL-02..190 or src/",
        ],
        "note": (
            "FOCUS-20270102 Stage-2 BLOCKED (measured; not NO-GO). "
            "Non-terminal: record append-only, acquire a fresh compliant "
            "window via the frozen watcher, re-execute the gate once."
        ),
    }


def _build_combined_md(report: Dict[str, Any]) -> str:
    lines = [
        f"# {REPORT_ID} — FOCUS-20270102 BTC options order-flow Stage-2 (combined)",
        "",
        f"- Generated: `{report.get('generated_at')}`",
        f"- Task: `{report.get('task')}`",
        f"- Preregistration: `{report.get('prereg_id')}` ({report.get('prereg_stamp')})",
        f"- Verdict rung: `{report.get('is_verdict_rung')}`",
        f"- Verdict: **{report.get('verdict')}**",
        f"- Terminal: `{report.get('terminal')}`",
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


def execute_phaseb(*, capture_dir: Path = CAPTURE_DIR,
                  research_state_dir: Path = RS_DIR,
                  task_id: str = TASK_ID,
                  check_seal_gate: bool = True) -> Dict[str, Any]:
    inv = capture_inventory(capture_dir)
    eligible_now = (datetime.now(timezone.utc)
                    >= (_parse_iso(EARLIEST_TRAILING_WINDOW_END)
                        or datetime.max.replace(tzinfo=timezone.utc)))
    if not inv["present"]:
        return {
            "ok": False, "step": "capture", "reason": "missing_capture",
            "eligible_now": eligible_now,
            "exit_code": EXIT_DUE if eligible_now else EXIT_WAIT_CAPTURE,
            "detail": "a fresh real BTC three-way capture is required",
        }
    ok_eligible, reason = capture_eligible(capture_dir)
    if not ok_eligible:
        if not eligible_now:
            return {
                "ok": False, "step": "capture",
                "reason": "capture_not_yet_eligible",
                "eligible_now": False, "exit_code": EXIT_WAIT_CAPTURE,
                "detail": reason,
            }
        blocked = _build_blocked_document(
            {"frozen_config": {}, "errors": [reason], "blocked_detail": reason},
            reason=f"capture_not_fresh_or_disjoint:{reason}")
        written = e62._seal(BLOCKED_ID, blocked, _build_combined_md)
        return {"ok": False, "step": "capture_blocked", "verdict": "BLOCKED",
                "reason": reason, "written": written, "exit_code": EXIT_FAILED,
                "terminal": False}
    paths = _capture_paths(capture_dir)
    report = runner.evaluate_stage2(paths, allow_stage2_capture_dir=True,
                                   task_label=TASK_LABEL)
    if report.get("terminal"):
        written = e62._seal(REPORT_ID, report, _build_combined_md)
        steps: List[Dict[str, Any]] = [{"step": "capture", "status": "ok",
                                       "files": inv["btc"]},
                                      {"step": "runner", "status": "ok",
                                       "verdict": report.get("verdict")},
                                      {"step": "seal", "status": "ok",
                                       "written": written}]
        if check_seal_gate:
            gate_rc, gate_out = run_seal_gate_check(task_id=task_id,
                                                   research_state_dir=research_state_dir)
            steps.append({"step": "seal_gate", "status": "ok" if gate_rc == 0 else "failed",
                          "rc": gate_rc, "tail": gate_out[-4000:]})
            return {"ok": bool(gate_rc == 0), "step": "seal_gate",
                    "verdict": report.get("verdict"), "written": written,
                    "steps": steps, "exit_code": EXIT_SEALED if gate_rc == 0 else EXIT_FAILED}
        return {"ok": True, "step": "seal", "verdict": report.get("verdict"),
                "written": written, "steps": steps, "exit_code": EXIT_SEALED}
    blocked = _build_blocked_document(report, reason=report.get("verdict", "BLOCKED"))
    written = e62._seal(BLOCKED_ID, blocked, _build_combined_md)
    return {"ok": False, "step": "seal_blocked", "verdict": "BLOCKED",
            "reason": report.get("blocked_detail") or report.get("verdict"),
            "written": written, "exit_code": EXIT_FAILED, "terminal": False,
            "report": report}


def _emit(payload: Dict[str, Any]) -> None:
    print(json.dumps(payload, indent=2, default=str))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="FOCUS-20270102 BTC order-flow Stage-2 frozen-contract gate "
                    "(WAIT_CAPTURE rc10 / SEALED rc0 / DUE rc30 / BLOCKED_RECORDED rc1)")
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--capture-dir", default=str(CAPTURE_DIR))
    parser.add_argument("--research-state-dir", default=str(RS_DIR))
    parser.add_argument("--task-id", default=TASK_ID)
    args = parser.parse_args(argv)

    capture_dir = Path(args.capture_dir)
    research_state_dir = Path(args.research_state_dir)
    sealed = detect_seal(research_state_dir, task_id=args.task_id)["sealed"]
    inv = capture_inventory(capture_dir)
    eligible_ok, _ = capture_eligible(capture_dir)
    green = runner_present_and_green(capture_dir=capture_dir)["runner_green"] if inv["present"] else False
    eligible_now = (datetime.now(timezone.utc)
                    >= (_parse_iso(EARLIEST_TRAILING_WINDOW_END)
                        or datetime.max.replace(tzinfo=timezone.utc)))
    phase = decide_phase(sealed=sealed, capture_present=inv["present"],
                         capture_eligible_ok=eligible_ok, runner_green=green,
                         eligible_now=eligible_now)
    if not args.execute:
        _emit({"ok": True, "phase": phase, "sealed": sealed,
               "capture_present": inv["present"], "capture_eligible": eligible_ok,
               "runner_green": green, "eligible_now": eligible_now,
               "earliest_trailing_window_end": EARLIEST_TRAILING_WINDOW_END,
               "acquisition_command": acquisition_command(capture_dir),
               "floor_stamp": task_floor_stamp(args.task_id)})
        return EXIT_SEALED if phase == "SEALED" else (EXIT_WAIT_CAPTURE if phase == "WAIT_CAPTURE"
                                                      else EXIT_DUE)
    result = execute_phaseb(capture_dir=capture_dir,
                           research_state_dir=research_state_dir,
                           task_id=args.task_id)
    _emit(result)
    return int(result.get("exit_code", EXIT_FAILED))


if __name__ == "__main__":
    raise SystemExit(main())
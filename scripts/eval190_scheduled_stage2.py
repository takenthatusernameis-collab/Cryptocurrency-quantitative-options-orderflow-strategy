#!/usr/bin/env python3
"""Persistent scheduled Stage-2 driver for EVAL-190 (bottlenecks B68; successor to the sealed EVAL-189 watcher).

The Stage-2 verdict needs a strictly-forward capture whose trailing
3.7-day window starts after FORWARD_FLOOR_START (2026-12-14T17:57:42Z),
so the earliest eligible window ends 2026-12-18T17:59:19Z (preregistration generated_at + 3.7d). Between the
EVAL-190 preregistration (2026-12-14) and that instant there is nothing an agent
session can acquire without sealing a disjoint-dead BLOCKED capture,
and sessions could defer the seal to the next session (the B24 pattern). This
watcher removes both traps mechanically:

1. sleep in chunks until the earliest eligible end (heartbeat log);
2. acquire BTC+ETH (``--days 3.7 --max-per-expiry 60``, gate command);
3. run the gate with ``--execute`` on that capture dir;
4. terminal GO/NO-GO -> exit 0; BLOCKED_RECORDED -> next fresh dir
   (``eval190cap2``, ``eval190cap3``, ...); gate FAILED with no new
   artifact -> retry the same dir twice, then move on.
5. (B50) a daemon heartbeat thread logs ``working`` every
   SLEEP_CHUNK_SECONDS for the whole run, so heartbeat freshness never
   expires during the ~50-min acquisition / gate subprocesses (before
   B50 the watcher logged ``acquire_start`` then blocked silently,
   looked dead to the wrapper's 600 s freshness check, and the wrapper
   spawned a DUPLICATE watcher racing the same capture).
Idempotent: an already-terminal seal exits 0 immediately; a dir that
already holds a complete BTC+ETH capture skips acquisition; a partial
dir (interrupted/manual acquisition) is never overwritten -- the next
attempt dir is used instead. The frozen Stage-2 configuration, floor,
and GO bar live only in the gate/runner; this script changes none of
them. Events append to ``research_state/EVAL_190_WATCHER_LOG.jsonl``
(deliberately outside every seal glob).

Run unattended as a persistent background process:
    PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval190_scheduled_stage2.py
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.eval190_phaseb_gate as gate  # noqa: E402

LOG_PATH = ROOT / "research_state" / "EVAL_190_WATCHER_LOG.jsonl"
MAX_ATTEMPTS_DEFAULT = 6
MAX_SAME_DIR_RETRIES = 2
SLEEP_CHUNK_SECONDS = 300.0


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def attempt_dir(attempt: int) -> Path:
    name = "eval190cap" if attempt <= 1 else f"eval190cap{attempt}"
    return ROOT / "data" / "raw" / name


def dir_started(path: Path) -> bool:
    return path.is_dir() and any(p.is_file() for p in path.iterdir())


def decide_after_gate(
    *, gate_rc: int, sealed_terminal: bool, blocked_before: int, blocked_after: int
) -> str:
    if sealed_terminal or gate_rc == 0:
        return "done"
    if blocked_after > blocked_before:
        return "next_attempt"
    return "retry_same"


def sleep_until(
    target_iso: str,
    *,
    now_fn: Callable[[], datetime] = lambda: datetime.now(timezone.utc),
    sleep_fn: Callable[[float], None] = time.sleep,
    chunk_seconds: float = SLEEP_CHUNK_SECONDS,
    on_heartbeat: Optional[Callable[[float], None]] = None,
) -> float:
    target = gate._parse_iso(target_iso)
    if target is None:
        raise ValueError(f"bad target timestamp: {target_iso!r}")
    slept = 0.0
    while True:
        remaining = (target - now_fn()).total_seconds()
        if remaining <= 0:
            return slept
        step = min(chunk_seconds, remaining)
        sleep_fn(step)
        slept += step
        if on_heartbeat is not None:
            on_heartbeat(remaining - step)


def log_event(log_path: Path, event: Dict[str, Any]) -> None:
    record = {"ts": _utc_now_iso(), **event}
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, default=str) + "\n")
    print(json.dumps(record, default=str), flush=True)


def _run_cmd(cmd: Sequence[str]) -> int:
    print(f"+ {' '.join(str(c) for c in cmd)}", flush=True)
    proc = subprocess.run(list(cmd), cwd=str(ROOT), env=gate._child_env())
    return int(proc.returncode)


def _with_unbuffered(cmd: Sequence[str]) -> List[str]:
    parts = list(cmd)
    if parts and parts[0] == sys.executable and "-u" not in parts:
        parts.insert(1, "-u")
    return parts


def _heartbeat_loop(stop_event: threading.Event, interval_seconds: float,
                    log_path: Path) -> None:
    # B50: keep heartbeat freshness alive while the main thread blocks
    # in an acquisition/gate subprocess (no timeout there by design).
    while not stop_event.wait(interval_seconds):
        log_event(log_path, {"event": "working"})


def run_watcher(
    *,
    max_attempts: int = MAX_ATTEMPTS_DEFAULT,
    no_wait: bool = False,
    log_path: Path = LOG_PATH,
    heartbeat_interval_seconds: float = SLEEP_CHUNK_SECONDS,
) -> int:
    sealed = gate.detect_seal()
    if sealed["sealed"]:
        log_event(log_path, {"event": "already_sealed", "artifacts": sealed["artifacts"]})
        return 0
    stop_event = threading.Event()
    beat = threading.Thread(
        target=_heartbeat_loop,
        args=(stop_event, heartbeat_interval_seconds, log_path),
        daemon=True)
    beat.start()
    try:
        return _run_watcher_loop(max_attempts=max_attempts, no_wait=no_wait,
                                 log_path=log_path)
    finally:
        stop_event.set()
        beat.join()


def _run_watcher_loop(
    *,
    max_attempts: int = MAX_ATTEMPTS_DEFAULT,
    no_wait: bool = False,
    log_path: Path = LOG_PATH,
) -> int:
    earliest = gate.earliest_trailing_window_end()
    log_event(log_path, {"event": "watcher_start", "earliest_trailing_window_end": earliest,
                         "max_attempts": max_attempts, "no_wait": no_wait})
    if not no_wait:
        def _heartbeat(remaining: float) -> None:
            log_event(log_path, {"event": "sleeping", "seconds_remaining": round(remaining, 1)})

        slept = sleep_until(earliest, on_heartbeat=_heartbeat)
        log_event(log_path, {"event": "window_eligible", "slept_seconds": round(slept, 1)})

    attempt = 1
    same_dir_retries = 0
    while attempt <= max_attempts:
        capture_dir = attempt_dir(attempt)
        if gate.capture_inventory(capture_dir)["present"]:
            log_event(log_path, {"event": "capture_present_skip_acquire", "attempt": attempt,
                                 "capture_dir": str(capture_dir)})
        elif dir_started(capture_dir):
            log_event(log_path, {"event": "partial_dir_skip", "attempt": attempt,
                                 "capture_dir": str(capture_dir)})
            attempt += 1
            same_dir_retries = 0
            continue
        else:
            cmd = _with_unbuffered(gate.acquisition_command(capture_dir))
            log_event(log_path, {"event": "acquire_start", "attempt": attempt,
                                 "capture_dir": str(capture_dir), "command": cmd})
            rc = _run_cmd(cmd)
            log_event(log_path, {"event": "acquire_done", "attempt": attempt, "rc": rc})

        blocked_before = len(gate.detect_seal()["blocked_artifacts"])
        gate_cmd = _with_unbuffered([
            sys.executable, str(ROOT / "scripts" / "eval190_phaseb_gate.py"),
            "--execute", "--capture-dir", str(capture_dir)])
        log_event(log_path, {"event": "gate_execute_start", "attempt": attempt,
                             "capture_dir": str(capture_dir)})
        gate_rc = _run_cmd(gate_cmd)
        after = gate.detect_seal()
        action = decide_after_gate(
            gate_rc=gate_rc, sealed_terminal=bool(after["sealed"]),
            blocked_before=blocked_before,
            blocked_after=len(after["blocked_artifacts"]))
        log_event(log_path, {"event": "gate_execute_done", "attempt": attempt,
                             "gate_rc": gate_rc, "action": action,
                             "sealed": bool(after["sealed"]),
                             "blocked_artifacts": after["blocked_artifacts"]})
        if action == "done":
            return 0
        if action == "next_attempt":
            attempt += 1
            same_dir_retries = 0
            continue
        same_dir_retries += 1
        if same_dir_retries > MAX_SAME_DIR_RETRIES:
            log_event(log_path, {"event": "same_dir_retries_exhausted", "attempt": attempt})
            attempt += 1
            same_dir_retries = 0

    log_event(log_path, {"event": "attempts_exhausted", "max_attempts": max_attempts})
    return 1


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="EVAL-190 persistent scheduled Stage-2 watcher (acquire at the "
                    "earliest eligible end, then seal; fresh dir per BLOCKED)")
    parser.add_argument("--max-attempts", type=int, default=MAX_ATTEMPTS_DEFAULT)
    parser.add_argument("--no-wait", action="store_true",
                        help="skip the sleep until the earliest eligible end (testing/manual)")
    parser.add_argument("--log-path", default=str(LOG_PATH))
    args = parser.parse_args(argv)
    env_path = os.path.join(str(ROOT / ".venv-deps"), "")
    if env_path not in sys.path:
        sys.path.insert(0, str(ROOT / ".venv-deps"))
    return run_watcher(max_attempts=args.max_attempts, no_wait=args.no_wait,
                       log_path=Path(args.log_path))


if __name__ == "__main__":
    raise SystemExit(main())

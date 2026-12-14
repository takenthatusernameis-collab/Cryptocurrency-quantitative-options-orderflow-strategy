"""Tests for scripts/eval190_scheduled_stage2.py (B68 watcher, EVAL-190 successor)."""

from __future__ import annotations

import json
import threading
import time
from datetime import datetime, timedelta, timezone

import scripts.eval190_phaseb_gate as gate
import scripts.eval190_scheduled_stage2 as watcher


def test_attempt_dir_naming():
    assert watcher.attempt_dir(1).name == "eval190cap"
    assert watcher.attempt_dir(2).name == "eval190cap2"
    assert watcher.attempt_dir(7).name == "eval190cap7"


def test_dir_started(tmp_path):
    assert watcher.dir_started(tmp_path / "missing") is False
    empty = tmp_path / "eval190cap"
    empty.mkdir()
    assert watcher.dir_started(empty) is False
    (empty / "three_way_BTC_a.json").write_text("{}")
    assert watcher.dir_started(empty) is True


def test_decide_after_gate():
    assert watcher.decide_after_gate(gate_rc=0, sealed_terminal=False,
                                     blocked_before=0, blocked_after=0) == "done"
    assert watcher.decide_after_gate(gate_rc=0, sealed_terminal=True,
                                     blocked_before=0, blocked_after=0) == "done"
    assert watcher.decide_after_gate(gate_rc=1, sealed_terminal=False,
                                     blocked_before=1, blocked_after=2) == "next_attempt"
    assert watcher.decide_after_gate(gate_rc=1, sealed_terminal=False,
                                     blocked_before=1, blocked_after=1) == "retry_same"


def test_sleep_until_chunks_and_past_target():
    start = datetime(2026, 12, 10, 13, 0, 0, tzinfo=timezone.utc)
    clock = {"now": start}
    sleeps = []

    def fake_now():
        return clock["now"]

    def fake_sleep(seconds):
        sleeps.append(seconds)
        clock["now"] += timedelta(seconds=seconds)

    target = (start + timedelta(seconds=900)).strftime("%Y-%m-%dT%H:%M:%SZ")
    beats = []
    slept = watcher.sleep_until(target, now_fn=fake_now, sleep_fn=fake_sleep,
                                chunk_seconds=300.0, on_heartbeat=beats.append)
    assert slept == 900.0
    assert sleeps == [300.0, 300.0, 300.0]
    assert beats == [600.0, 300.0, 0.0]
    # Already past the target: no sleep at all.
    assert watcher.sleep_until("2026-12-01T00:00:00Z", now_fn=fake_now,
                               sleep_fn=fake_sleep) == 0.0


def _seal_state(*, sealed=False, blocked=0):
    return {"sealed": sealed, "artifacts": [], "blocked_artifacts": [{}] * blocked,
            "floor_stamp": "20261214T175919Z"}


def test_run_watcher_already_sealed_noop(tmp_path, monkeypatch):
    monkeypatch.setattr(watcher.gate, "detect_seal", lambda **kw: _seal_state(sealed=True))
    calls = []
    monkeypatch.setattr(watcher, "_run_cmd", lambda cmd: calls.append(cmd) or 99)
    rc = watcher.run_watcher(no_wait=True, log_path=tmp_path / "log.jsonl")
    assert rc == 0
    assert calls == []


def test_run_watcher_acquires_then_seals(tmp_path, monkeypatch):
    state = {"present": False, "sealed": False}
    monkeypatch.setattr(watcher.gate, "detect_seal",
                        lambda **kw: _seal_state(sealed=state["sealed"]))
    monkeypatch.setattr(watcher.gate, "capture_inventory",
                        lambda d: {"present": state["present"], "btc": [], "eth": []})
    monkeypatch.setattr(watcher, "dir_started", lambda d: False)
    commands = []

    def fake_run(cmd):
        commands.append(list(cmd))
        joined = " ".join(str(c) for c in cmd)
        if "eval60_acquire_three_way" in joined:
            assert "--max-per-expiry" in cmd and cmd[cmd.index("--max-per-expiry") + 1] == "60"
            assert cmd[cmd.index("--end") + 1] >= gate.earliest_trailing_window_end()
            state["present"] = True
            return 0
        if "eval190_phaseb_gate" in joined and "--execute" in cmd:
            state["sealed"] = True
            return 0
        raise AssertionError(f"unexpected command: {cmd}")

    monkeypatch.setattr(watcher, "_run_cmd", fake_run)
    log_path = tmp_path / "log.jsonl"
    assert watcher.run_watcher(no_wait=True, log_path=log_path) == 0
    assert len(commands) == 2
    events = [json.loads(line)["event"] for line in log_path.read_text().splitlines()]
    assert "acquire_start" in events and "gate_execute_done" in events


def test_run_watcher_blocked_then_fresh_dir_seals(tmp_path, monkeypatch):
    state = {"sealed": False, "blocked": 0, "gate_calls": 0, "present_dirs": set()}
    monkeypatch.setattr(watcher.gate, "detect_seal",
                        lambda **kw: _seal_state(sealed=state["sealed"],
                                                 blocked=state["blocked"]))
    monkeypatch.setattr(watcher.gate, "capture_inventory",
                        lambda d: {"present": str(d) in state["present_dirs"]})
    monkeypatch.setattr(watcher, "dir_started", lambda d: False)
    dirs_used = []

    def fake_run(cmd):
        joined = " ".join(str(c) for c in cmd)
        if "eval60_acquire_three_way" in joined:
            state["present_dirs"].add(cmd[cmd.index("--out-dir") + 1])
            return 0
        state["gate_calls"] += 1
        dirs_used.append(cmd[cmd.index("--capture-dir") + 1])
        if state["gate_calls"] == 1:
            state["blocked"] += 1
            return gate.EXIT_FAILED  # BLOCKED_RECORDED has exit 1, like FAILED
        state["sealed"] = True
        return 0

    monkeypatch.setattr(watcher, "_run_cmd", fake_run)
    assert watcher.run_watcher(no_wait=True, log_path=tmp_path / "log.jsonl") == 0
    assert dirs_used[0].endswith("eval190cap")
    assert dirs_used[1].endswith("eval190cap2")


def test_run_watcher_attempts_exhausted(tmp_path, monkeypatch):
    monkeypatch.setattr(watcher.gate, "detect_seal",
                        lambda **kw: _seal_state(sealed=False, blocked=99))
    monkeypatch.setattr(watcher.gate, "capture_inventory", lambda d: {"present": True})
    monkeypatch.setattr(watcher, "dir_started", lambda d: False)
    monkeypatch.setattr(watcher, "_run_cmd", lambda cmd: gate.EXIT_FAILED)
    # Gate always rc=1 but the blocked count never moves (static stub), so
    # decide_after_gate says retry_same; retries exhaust per dir and the
    # watcher walks attempts 1..2 then returns 1 instead of hanging.
    assert watcher.run_watcher(max_attempts=2, no_wait=True,
                               log_path=tmp_path / "log.jsonl") == 1


def test_heartbeat_loop_emits_working_until_stopped(tmp_path):
    # B50: the daemon thread beats `working` while the main thread is
    # blocked, and stops promptly when the event is set.
    log_path = tmp_path / "log.jsonl"
    stop = threading.Event()
    beat = threading.Thread(target=watcher._heartbeat_loop,
                            args=(stop, 0.02, log_path), daemon=True)
    beat.start()
    time.sleep(0.09)
    stop.set()
    beat.join(timeout=2)
    assert not beat.is_alive()
    events = [json.loads(line)["event"]
              for line in log_path.read_text().splitlines() if line.strip()]
    assert events and all(event == "working" for event in events)


def test_run_watcher_heartbeats_during_slow_acquisition(tmp_path, monkeypatch):
    # B50 regression: a slow acquisition subprocess must not let the
    # heartbeat go stale (the wrapper's 600 s freshness check read a
    # live watcher as dead and spawned a duplicate).
    state = {"present": False, "sealed": False}
    monkeypatch.setattr(watcher.gate, "detect_seal",
                        lambda **kw: _seal_state(sealed=state["sealed"]))
    monkeypatch.setattr(watcher.gate, "capture_inventory",
                        lambda d: {"present": state["present"], "btc": [], "eth": []})
    monkeypatch.setattr(watcher, "dir_started", lambda d: False)

    def fake_run(cmd):
        joined = " ".join(str(c) for c in cmd)
        if "eval60_acquire_three_way" in joined:
            time.sleep(0.25)
            state["present"] = True
            return 0
        state["sealed"] = True
        return 0

    monkeypatch.setattr(watcher, "_run_cmd", fake_run)
    log_path = tmp_path / "log.jsonl"
    assert watcher.run_watcher(no_wait=True, log_path=log_path,
                               heartbeat_interval_seconds=0.05) == 0
    events = [json.loads(line)["event"]
              for line in log_path.read_text().splitlines() if line.strip()]
    assert "working" in events
    assert events.index("acquire_start") < events.index("working")

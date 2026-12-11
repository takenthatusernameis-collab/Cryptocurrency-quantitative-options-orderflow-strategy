"""Tests for scripts/session_heavy_work.py (bottlenecks B1/B32/B33/B38/B39/B40/B42)."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import scripts.session_heavy_work as heavy


def test_is_newer_strict():
    assert heavy.is_newer("2026-12-11T15:53:28Z", "2026-12-11T05:32:48Z") is True
    assert heavy.is_newer("2026-12-11T05:32:48Z", "2026-12-11T05:32:48Z") is False
    assert heavy.is_newer(None, "2026-12-11T05:32:48Z") is False
    assert heavy.is_newer("not-a-date", "2026-12-11T05:32:48Z") is False


def test_is_watcher_argv_exact_tokens_only():
    assert heavy.is_watcher_argv(
        ["python3", "-u", "scripts/eval189_scheduled_stage2.py"]) is True
    assert heavy.is_watcher_argv(
        ["/usr/bin/python3", "-u", "/repo/scripts/eval189_scheduled_stage2.py"]) is True
    assert heavy.is_watcher_argv(["python3", "-c", "import x"]) is False
    assert heavy.is_watcher_argv(
        ["bash", "-c", "pgrep -af eval189_scheduled_stage2.py"]) is False
    assert heavy.is_watcher_argv([]) is False


def test_find_watcher_process_scans_proc(tmp_path):
    proc = tmp_path / "proc"
    watcher = proc / "4321"
    watcher.mkdir(parents=True)
    (watcher / "cmdline").write_bytes(
        b"python3\0-u\0scripts/eval189_scheduled_stage2.py\0")
    other = proc / "9999"
    other.mkdir()
    (other / "cmdline").write_bytes(b"bash\0-c\0echo eval189_scheduled_stage2.py\0")
    assert heavy.find_watcher_process(proc) == 4321


def test_watcher_status_heartbeat_fresh_and_stale(tmp_path):
    log_path = tmp_path / "WATCHER_LOG.jsonl"
    now = datetime(2026, 12, 11, 16, 0, 0, tzinfo=timezone.utc)
    fresh_ts = (now - timedelta(seconds=120)).strftime("%Y-%m-%dT%H:%M:%SZ")
    log_path.write_text(json.dumps(
        {"ts": fresh_ts, "event": "sleeping", "seconds_remaining": 1.0}) + "\n")
    proc = tmp_path / "proc"
    entry = proc / "777"
    entry.mkdir(parents=True)
    (entry / "cmdline").write_bytes(
        b"python3\0-u\0scripts/eval189_scheduled_stage2.py\0")
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["alive"] is True
    assert status["heartbeat_event"] == "sleeping"
    assert status["process_pid"] == 777

    stale_ts = (now - timedelta(seconds=3600)).strftime("%Y-%m-%dT%H:%M:%SZ")
    log_path.write_text(json.dumps(
        {"ts": stale_ts, "event": "sleeping"}) + "\n")
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["alive"] is False
    assert status["heartbeat_fresh"] is False


def test_classify_step4_absent_capture():
    payload = {"verdict": "BLOCKED", "floor_ok": False,
               "missing_underlyings": ["BTC", "ETH"]}
    assert heavy.classify_step4(False, 0, payload) is True
    assert heavy.classify_step4(False, 0, {"verdict": "NO-GO CONFIRMED (PASS)"}) is False
    assert heavy.classify_step4(True, 0, {"floor_ok": True}) is True
    assert heavy.classify_step4(True, 1, {"floor_ok": True}) is False


def test_classify_step5_absent_capture():
    payload = {"verdict": "BLOCKED_NO_CAPTURE", "floor_ok": False}
    assert heavy.classify_step5(False, 1, payload) is True
    assert heavy.classify_step5(False, 0, payload) is False
    assert heavy.classify_step5(True, 0, {"floor_ok": True}) is True


def test_classify_gate189_rc_mapping():
    assert heavy.classify_gate189(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.classify_gate189(0, {"phase": "SEALED"}) is True
    assert heavy.classify_gate189(30, {"phase": "DUE"}) is True
    assert heavy.classify_gate189(10, {"phase": "SEALED"}) is False
    assert heavy.classify_gate189(1, {"phase": "FAILED"}) is False
    # B42: BLOCKED_RECORDED is a legitimate non-terminal retry state
    # (rc 1, same code as FAILED -- the phase pairing separates them).
    assert heavy.classify_gate189(1, {"phase": "BLOCKED_RECORDED"}) is True
    assert heavy.classify_gate189(0, {"phase": "BLOCKED_RECORDED"}) is False
    assert heavy.classify_gate189(10, {"phase": "BLOCKED_RECORDED"}) is False
    # A not-green runner must never be masked as progress.
    assert heavy.classify_gate189(20, {"phase": "WAIT_RUNNER"}) is False


def test_ensure_venv_present_short_circuit(monkeypatch):
    calls = []

    def fake_runner(cmd, **kw):
        calls.append(cmd)
        return type("P", (), {"returncode": 0})()

    result = heavy.ensure_venv(runner=fake_runner)
    assert result == {"ok": True, "action": "present"}
    assert len(calls) == 1


def test_ensure_venv_rebuilds_when_import_fails(monkeypatch):
    state = {"calls": 0}

    def fake_runner(cmd, **kw):
        state["calls"] += 1
        if "pip" in cmd:
            assert "install" in cmd and "--target" in cmd
            return type("P", (), {"returncode": 0})()
        return type("P", (), {"returncode": 0 if state["calls"] > 1 else 1})()

    result = heavy.ensure_venv(runner=fake_runner)
    assert result == {"ok": True, "action": "rebuilt"}
    assert state["calls"] == 3


def test_classify_driver_step_rc_only():
    assert heavy.classify_driver_step(0) is True
    assert heavy.classify_driver_step(1) is False
    assert heavy.classify_driver_step(30) is False


def _write_proofs(tmp_path, monkeypatch, tests_passed, diagnostics_passed):
    driver_path = tmp_path / "DRIVER.json"
    audit_path = tmp_path / "AUDIT.json"
    driver_path.write_text(json.dumps({
        "updated_at": "2026-12-11T17:00:00Z",
        "tests_passed": tests_passed,
        "diagnostics_passed": diagnostics_passed,
        "gate_phase": "SEALED", "gate_exit": 0,
        "orchestrator": {"overall_ok": True, "failures": []},
    }))
    audit_path.write_text(json.dumps({
        "generated_at": "2026-12-11T17:01:00Z",
        "ok": True, "audit_status": "PASS", "summary": {},
    }))
    monkeypatch.setattr(heavy, "DRIVER_JSON", driver_path)
    monkeypatch.setattr(heavy, "AUDIT_JSON", audit_path)


def test_load_proofs_minimums_allow_test_growth(tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2490, 28)
    proofs = heavy.load_proofs(
        "2026-12-11T15:53:28Z", "2026-12-11T15:59:43Z")
    assert proofs["ok"] is True
    assert proofs["driver"]["tests_passed"] == 2490


def test_load_proofs_rejects_counts_below_minimum(tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2483, 27)
    proofs = heavy.load_proofs(
        "2026-12-11T15:53:28Z", "2026-12-11T15:59:43Z")
    assert proofs["driver"]["ok"] is False
    _write_proofs(tmp_path, monkeypatch, 2484, 26)
    proofs = heavy.load_proofs(
        "2026-12-11T15:53:28Z", "2026-12-11T15:59:43Z")
    assert proofs["driver"]["ok"] is False


def test_bump_baselines_rewrites_only_when_newer(tmp_path):
    script = tmp_path / "session_heavy_work.py"
    script.write_text(
        'DEFAULT_DRIVER_NOT_BEFORE = "2026-12-11T15:53:28Z"\n'
        'DEFAULT_AUDIT_NOT_BEFORE = "2026-12-11T15:59:43Z"\n'
        "OTHER = 1\n")
    older = heavy.bump_baselines(
        "2026-12-11T15:00:00Z", "2026-12-11T15:59:43Z", path=script)
    assert older["ok"] is True and older["action"] == "unchanged"
    assert '"2026-12-11T15:53:28Z"' in script.read_text()
    bumped = heavy.bump_baselines(
        "2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z", path=script)
    assert bumped["ok"] is True and bumped["action"] == "bumped"
    text = script.read_text()
    assert 'DEFAULT_DRIVER_NOT_BEFORE = "2026-12-11T17:00:00Z"' in text
    assert 'DEFAULT_AUDIT_NOT_BEFORE = "2026-12-11T17:01:00Z"' in text
    again = heavy.bump_baselines(
        "2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z", path=script)
    assert again["action"] == "unchanged"

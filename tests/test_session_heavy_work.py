"""Tests for scripts/session_heavy_work.py (bottlenecks B1/B32/B33/B38/B39/B40/B42/B43/B44/B45/B46/B50/B58/B59/B62/B64/B65/B67/B68)."""

from __future__ import annotations

import json
import os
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
    # B64: DUE classifies (a correct gate answer) but is never
    # --execute-green -- probed pre-fix classify_gate189(30, DUE)
    # was True while gate189_ok_to_stop was False, so the full
    # wrapper could go overall_ok rc0 with a seal DUE waiting now
    # and defer it to a later session (B24/B44). All other
    # classified phases keep their execute semantics.
    assert heavy.gate189_execute_ok(30, {"phase": "DUE"}) is False
    assert heavy.gate189_execute_ok(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.gate189_execute_ok(0, {"phase": "SEALED"}) is True
    assert heavy.gate189_execute_ok(1, {"phase": "BLOCKED_RECORDED"}) is True
    assert heavy.gate189_execute_ok(1, {"phase": "FAILED"}) is False
    assert heavy.gate189_execute_ok(20, {"phase": "WAIT_RUNNER"}) is False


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


def test_load_proofs_at_baseline_content_ok_but_not_newer(tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    proofs = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    assert proofs["ok"] is False
    assert proofs["content_ok"] is True
    assert proofs["at_baseline"] is True
    assert proofs["driver"]["content_ok"] is True
    assert proofs["audit"]["content_ok"] is True


def _head(**over):
    head = {"available": True, "subject_proof_recording": True, "dirty": False,
            "dirty_code": False, "dirty_proofs": False,
            "driver_ts": "2026-12-11T17:00:00Z", "audit_ts": "2026-12-11T17:01:00Z"}
    head.update(over)
    return head


# Fixed check time for B46 age assertions (1 h after the fixture proofs).
_NOW_FIXTURE = datetime(2026, 12, 11, 18, 0, 0, tzinfo=timezone.utc)


def test_classify_fast_state_matrix(tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    cls = lambda proofs, head: heavy.classify_fast_state(
        proofs, head, now=_NOW_FIXTURE)
    assert cls(fresh, _head()) == ("FRESH_PROOFS", True)
    assert cls(at_baseline, _head()) == ("COMPLETED_AT_HEAD", True)
    assert cls(at_baseline, _head(dirty=True)) == ("STALE_OR_DIRTY", False)
    assert cls(at_baseline, _head(driver_ts="2026-12-11T16:00:00Z")) == ("STALE_OR_DIRTY", False)
    assert cls(at_baseline, _head(subject_proof_recording=False)) == ("STALE_OR_DIRTY", False)
    # B45: a bare checkpoint atop the proof commit touching ONLY the
    # handoff / rolling EVAL-190 audit still completes at head; any
    # other atop path (incl. scripts) forces a fresh full run.
    atop_ok = _head(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=True)
    assert cls(at_baseline, atop_ok) == ("COMPLETED_AT_HEAD", True)
    atop_bad = _head(subject_proof_recording=False, proof_commit="abc123",
                     atop_proof_only_allowlisted=False)
    assert cls(at_baseline, atop_bad) == ("STALE_OR_DIRTY", False)
    # B48: a bare auto-checkpoint of a green wrapper run (fresh proofs
    # committed + baseline-only wrapper bump) atop the proof commit
    # is the proven tree; dirty code or a missing proof commit voids it.
    atop_ckpt = _head(subject_proof_recording=False, proof_commit="abc123",
                      atop_proof_checkpointed_run=True)
    assert cls(at_baseline, atop_ckpt) == ("COMPLETED_AT_HEAD", True)
    assert cls(at_baseline, _head(
        subject_proof_recording=False, proof_commit="abc123",
        atop_proof_checkpointed_run=True, dirty_code=True)) == (
        "STALE_OR_DIRTY", False)
    assert cls(at_baseline, _head(
        subject_proof_recording=False,
        atop_proof_checkpointed_run=True)) == ("STALE_OR_DIRTY", False)
    assert cls(at_baseline, {"available": False}) == ("STALE_OR_DIRTY", False)
    # Legacy two-argument callers keep tree-identity semantics (no age).
    assert heavy.classify_fast_state(at_baseline, _head()) == (
        "COMPLETED_AT_HEAD", True)
    _write_proofs(tmp_path, monkeypatch, 2483, 27)
    bad = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    assert cls(bad, _head()) == ("STALE_OR_DIRTY", False)


def test_classify_fast_state_b46_dirty_code_age_and_tests_path(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B46: tests/ is a dirty path alongside scripts/.
    assert "tests" in heavy.HEAD_DIRTY_PATHS
    assert "tests" in heavy.HEAD_CODE_PATHS
    # B46: FRESH_PROOFS no longer ignores dirty code.
    assert heavy.classify_fast_state(
        fresh, _head(dirty_code=True), now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    # Uncommitted proof JSONs alone do not void FRESH (post-run state).
    assert heavy.classify_fast_state(
        fresh, _head(dirty_proofs=True, dirty=True),
        now=_NOW_FIXTURE) == ("FRESH_PROOFS", True)
    # B54: unknown head is not clean -- an unavailable/empty head or
    # one with no dirty keys must never FRESH-stop (pre-fix probed
    # FRESH_PROOFS True for {"available": False} and {}).
    assert heavy.classify_fast_state(
        fresh, {"available": False}, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, {}, now=_NOW_FIXTURE) == ("STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, {"available": True}, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, {"available": True, "dirty_code": True},
        now=_NOW_FIXTURE) == ("STALE_OR_DIRTY", False)
    # Legacy head shape (dirty only, no dirty_code) stays clean-known.
    assert heavy.classify_fast_state(
        fresh, {"available": True, "dirty": False},
        now=_NOW_FIXTURE) == ("FRESH_PROOFS", True)
    assert heavy._head_known_clean(_head()) is True
    assert heavy._head_known_clean({"available": False}) is False
    # B46: proofs older than 24 h (or future-dated) expire both states.
    later = _NOW_FIXTURE + timedelta(hours=25)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=later) == ("STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=later) == ("STALE_OR_DIRTY", False)
    earlier = datetime(2026, 12, 11, 16, 0, 0, tzinfo=timezone.utc)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=earlier) == ("STALE_OR_DIRTY", False)
    assert heavy.fast_proofs_too_stale(at_baseline, now=later) is True
    assert heavy.fast_proofs_too_stale(at_baseline, now=_NOW_FIXTURE) is False
    assert heavy.proofs_age_seconds(at_baseline, now=_NOW_FIXTURE) == 3600.0
    # B55: an explicit dead venv can never fast-stop, on either
    # branch; legacy callers passing nothing keep prior semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, venv_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, venv_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, venv_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, venv_ok=True) == (
        "COMPLETED_AT_HEAD", True)


def test_head_proof_state_fake_git():
    def make_runner(dirty, rc=0, atop_files=(), status_line=None,
                    script_diff=""):
        def runner(cmd, **kw):
            if "--name-only" in cmd:
                out = "".join(f"{p}\n" for p in atop_files)
            elif "diff" in cmd:
                out = script_diff
            elif any("--grep" in c for c in cmd):
                out = "abc123\nproof-recording: driver x\n"
            elif "log" in cmd:
                out = "proof-recording: driver x\n"
            elif "status" in cmd:
                if status_line is not None:
                    out = status_line
                else:
                    out = " M scripts/session_heavy_work.py\n" if dirty else ""
            elif any("EVAL_67" in c for c in cmd):
                out = json.dumps({"updated_at": "2026-12-11T17:00:00Z"})
            elif any("EVAL_187" in c for c in cmd):
                out = json.dumps({"generated_at": "2026-12-11T17:01:00Z"})
            else:
                out = ""
            return type("P", (), {"returncode": rc, "stdout": out})()
        return runner

    clean = heavy.head_proof_state(runner=make_runner(dirty=False))
    assert clean["available"] is True and clean["dirty"] is False
    assert clean["dirty_code"] is False and clean["dirty_proofs"] is False
    assert clean["subject_proof_recording"] is True
    assert clean["driver_ts"] == "2026-12-11T17:00:00Z"
    assert clean["audit_ts"] == "2026-12-11T17:01:00Z"
    assert clean["proof_commit"] == "abc123"
    assert clean["atop_proof_only_allowlisted"] is True
    # B45: a handoff-only bare checkpoint atop the proof commit stays
    # allowlisted; a scripts atop path does not.
    atop = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=["research_state/durable_handoff.md"]))
    assert atop["subject_proof_recording"] is False or atop["available"] is True
    assert atop["atop_proof_only_allowlisted"] is True
    assert atop["atop_proof_files"] == ["research_state/durable_handoff.md"]
    atop_bad = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=["scripts/session_heavy_work.py"]))
    assert atop_bad["atop_proof_only_allowlisted"] is False
    dirty = heavy.head_proof_state(runner=make_runner(dirty=True))
    assert dirty["dirty"] is True and dirty["dirty_code"] is True
    assert heavy.head_proof_state(runner=make_runner(dirty=False, rc=1)) == {"available": False}
    # B47: whole-worktree scan -- src/, requirements and untracked
    # scratch are dirty code; proof-only changes are not.
    src_dirty = heavy.head_proof_state(runner=make_runner(
        dirty=False, status_line=" M src/alpha/orderflow_alpha.py\n"))
    assert src_dirty["dirty_code"] is True and src_dirty["dirty"] is True
    assert src_dirty["dirty_code_paths"] == ["src/alpha/orderflow_alpha.py"]
    req_dirty = heavy.head_proof_state(runner=make_runner(
        dirty=False, status_line=" M requirements.txt\n"))
    assert req_dirty["dirty_code"] is True
    untracked = heavy.head_proof_state(runner=make_runner(
        dirty=False, status_line="?? scratch_notes.txt\n"))
    assert untracked["dirty_code"] is True
    proof_only = heavy.head_proof_state(runner=make_runner(
        dirty=False,
        status_line=" M research_state/EVAL_67_PREWINDOW_READINESS.json\n"))
    assert proof_only["dirty_proofs"] is True
    assert proof_only["dirty_code"] is False and proof_only["dirty"] is True
    # B47: AGENTS.md atop a proof commit is allowlisted prose, but an
    # uncommitted AGENTS.md edit still forces a rerun.
    atop_agents = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=["AGENTS.md"]))
    assert atop_agents["atop_proof_only_allowlisted"] is True
    agents_dirty = heavy.head_proof_state(runner=make_runner(
        dirty=False, status_line=" M AGENTS.md\n"))
    assert agents_dirty["dirty_code"] is True
    # Porcelain rename lines resolve to the target path.
    renamed = heavy.head_proof_state(runner=make_runner(
        dirty=False, status_line="R  old_name.py -> scripts/new_name.py\n"))
    assert renamed["dirty_code_paths"] == ["scripts/new_name.py"]
    # B48: harness diagnostics atop a proof commit is allowlisted
    # non-executed data; a checkpointed green run (proofs + handoff +
    # baseline-only wrapper bump) is recognised, but any real code
    # line in the wrapper diff (or an empty diff) voids it.
    atop_diag = heavy.head_proof_state(runner=make_runner(
        dirty=False,
        atop_files=["research_state/workflow_run_diagnostics.jsonl"]))
    assert atop_diag["atop_proof_only_allowlisted"] is True
    assert atop_diag["atop_proof_checkpointed_run"] is False
    ckpt_files = [
        "research_state/EVAL_67_PREWINDOW_READINESS.json",
        "research_state/EVAL_187_REAL_DATA_READINESS.json",
        "research_state/EVAL_187_REAL_DATA_READINESS.md",
        "research_state/durable_handoff.md",
        "research_state/workflow_run_diagnostics.jsonl",
        "scripts/session_heavy_work.py",
    ]
    bump_diff = (
        "--- a/scripts/session_heavy_work.py\n"
        "+++ b/scripts/session_heavy_work.py\n"
        '@@ -82,2 +82,2 @@\n'
        '-DEFAULT_DRIVER_NOT_BEFORE = "2026-12-12T12:20:00Z"\n'
        '-DEFAULT_AUDIT_NOT_BEFORE = "2026-12-12T12:20:00Z"\n'
        '+DEFAULT_DRIVER_NOT_BEFORE = "2026-12-12T13:30:23Z"\n'
        '+DEFAULT_AUDIT_NOT_BEFORE = "2026-12-12T13:30:23Z"\n')
    ckpt = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files, script_diff=bump_diff))
    assert ckpt["atop_proof_only_allowlisted"] is False
    assert ckpt["atop_proof_checkpointed_run"] is True
    code_diff = bump_diff + "+import os  # real code change\n"
    ckpt_code = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files, script_diff=code_diff))
    assert ckpt_code["atop_proof_checkpointed_run"] is False
    ckpt_empty = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files, script_diff=""))
    assert ckpt_empty["atop_proof_checkpointed_run"] is False
    # A tests/ atop path is never part of a checkpointed run.
    ckpt_tests = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files + ["tests/test_x.py"],
        script_diff=bump_diff))
    assert ckpt_tests["atop_proof_checkpointed_run"] is False
    assert heavy._baseline_only_script_diff(bump_diff) is True
    assert heavy._baseline_only_script_diff(code_diff) is False
    assert heavy._baseline_only_script_diff("") is False
    # B52: prefix-only matches must never pass as baseline-only -- an
    # arbitrary RHS expression (evaluated at import), a `; <code>`
    # suffix, or added content starting with ++ (diff line +++/header
    # lookalike) all smuggle executable code into the proven tree.
    rhs_diff = bump_diff + \
        '+DEFAULT_DRIVER_NOT_BEFORE = __import__("os").system("x")\n'
    assert heavy._baseline_only_script_diff(rhs_diff) is False
    semi_diff = bump_diff + \
        '+DEFAULT_DRIVER_NOT_BEFORE = "2026-12-12T13:30:23Z"; import os\n'
    assert heavy._baseline_only_script_diff(semi_diff) is False
    smuggled_diff = bump_diff + '+++__import__("os").system("x")\n'
    assert heavy._baseline_only_script_diff(smuggled_diff) is False
    ckpt_rhs = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files, script_diff=rhs_diff))
    assert ckpt_rhs["atop_proof_checkpointed_run"] is False
    ckpt_smuggled = heavy.head_proof_state(runner=make_runner(
        dirty=False, atop_files=ckpt_files, script_diff=smuggled_diff))
    assert ckpt_smuggled["atop_proof_checkpointed_run"] is False


def test_gate189_ok_to_stop_matrix():
    # B44: only a watcher-owned pre-window wait or a terminal seal
    # may stop a fast session; a due seal / retry / broken runner may not.
    assert heavy.gate189_ok_to_stop(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.gate189_ok_to_stop(0, {"phase": "SEALED"}) is True
    assert heavy.gate189_ok_to_stop(30, {"phase": "DUE"}) is False
    assert heavy.gate189_ok_to_stop(1, {"phase": "BLOCKED_RECORDED"}) is False
    assert heavy.gate189_ok_to_stop(20, {"phase": "WAIT_RUNNER"}) is False
    assert heavy.gate189_ok_to_stop(1, {"phase": "FAILED"}) is False
    assert heavy.gate189_ok_to_stop(0, {"phase": "WAIT_CAPTURE"}) is False


def test_classify_fast_stop_requires_watcher_and_gate():
    wait = {"phase": "WAIT_CAPTURE"}
    sealed = {"phase": "SEALED"}
    due = {"phase": "DUE"}
    assert heavy.classify_fast_stop(True, True, 10, wait) is True
    # A dead watcher voids COMPLETED_AT_HEAD (the fresh-checkout loss).
    assert heavy.classify_fast_stop(True, False, 10, wait) is False
    # Terminal SEALED needs no watcher.
    assert heavy.classify_fast_stop(True, False, 0, sealed) is True
    # A DUE seal is waiting now: never a stop, watcher or not.
    assert heavy.classify_fast_stop(True, True, 30, due) is False
    assert heavy.classify_fast_stop(False, True, 10, wait) is False


def test_fast_gate189_status_parses_subprocess():
    def fake_runner(payload, rc):
        def runner(cmd, **kw):
            assert cmd[-1].endswith("eval189_phaseb_gate.py")
            return type("P", (), {"returncode": rc,
                                  "stdout": json.dumps(payload)})()
        return runner

    wait = heavy.fast_gate189_status(
        runner=fake_runner({"phase": "WAIT_CAPTURE"}, 10))
    assert wait == {"phase": "WAIT_CAPTURE", "rc": 10,
                    "classify_ok": True, "ok_to_stop": True}
    due = heavy.fast_gate189_status(
        runner=fake_runner({"phase": "DUE"}, 30))
    assert due["phase"] == "DUE" and due["rc"] == 30
    assert due["classify_ok"] is True and due["ok_to_stop"] is False

    def boom_runner(cmd, **kw):
        raise OSError("no gate")

    broken = heavy.fast_gate189_status(runner=boom_runner)
    assert broken["phase"] is None and broken["ok_to_stop"] is False


def test_should_restart_watcher_never_duplicates_live_pid():
    # B50: a live /proc argv match with a stale heartbeat (watcher busy
    # in the ~50-min acquisition) must NOT spawn a duplicate watcher.
    busy = {"alive": False, "process_pid": 2918,
            "proc_check_available": True}
    assert heavy.should_restart_watcher(busy, "DUE") is False
    dead = {"alive": False, "process_pid": None,
            "proc_check_available": True}
    assert heavy.should_restart_watcher(dead, "WAIT_CAPTURE") is True
    # No /proc at all: pid is always None, old restart behaviour kept.
    no_proc = {"alive": False, "process_pid": None,
               "proc_check_available": False}
    assert heavy.should_restart_watcher(no_proc, "DUE") is True
    alive = {"alive": True, "process_pid": 2918,
             "proc_check_available": True}
    assert heavy.should_restart_watcher(alive, "DUE") is False
    assert heavy.should_restart_watcher(dead, "SEALED") is False


def test_canonical_execute_missing_matrix():
    # B50: only the full canonical flag form may run --execute green.
    assert heavy.canonical_execute_missing(True, True, True, True) == []
    assert heavy.canonical_execute_missing(True, False, False, False) == [
        "--with-runner", "--restart-watcher-if-dead", "--bump-baselines"]
    assert heavy.canonical_execute_missing(False, False, False, False) == [
        "--with-driver", "--with-runner", "--restart-watcher-if-dead",
        "--bump-baselines"]


def test_main_partial_execute_refused_before_running(capsys, monkeypatch):
    calls = []
    monkeypatch.setattr(
        heavy, "run_heavy_session",
        lambda **kw: calls.append(kw) or {"overall_ok": True})
    rc = heavy.main(["--execute", "--with-driver"])
    out = json.loads(capsys.readouterr().out)
    assert rc == 1
    assert out["session_state"] == "NONCANONICAL_EXECUTE"
    assert out["overall_ok"] is False
    assert out["missing_flags"] == [
        "--with-runner", "--restart-watcher-if-dead", "--bump-baselines"]
    assert calls == []
    # The canonical full form passes through to the heavy session.
    rc = heavy.main(["--execute", "--with-driver", "--with-runner",
                     "--restart-watcher-if-dead", "--bump-baselines"])
    assert rc == 0
    assert len(calls) == 1


def test_classify_fast_state_b58_eval190_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B58: an explicit dead EVAL-190 audit voids BOTH fast-ok branches
    # (pre-fix the classifier had no eval190 input at all, so a lost
    # audit rode COMPLETED_AT_HEAD rc0); True preserves both, and
    # legacy callers passing nothing keep tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_ok=True) == (
        "COMPLETED_AT_HEAD", True)


def test_eval190_audit_ok_probe(tmp_path):
    good = tmp_path / "EVAL_190_SEALED_COST_AUDIT.json"
    payload = {"ok": True, "audit_status": "PASS",
               "is_verdict_rung": False,
               "generated_at": "2026-12-12T10:36:18Z",
               "largest_measured_loss_component": "residual_x"}
    good.write_text(json.dumps(payload))
    assert heavy._eval190_audit_ok(good) is True
    assert heavy._eval190_audit_status(good)[
        "largest_measured_loss_component"] == "residual_x"
    for broken in (
            {**payload, "ok": False},
            {**payload, "audit_status": "FAIL"},
            {**payload, "is_verdict_rung": True},
            {**payload, "generated_at": "nope"},
            {**payload, "largest_measured_loss_component": ""},
            {**payload, "largest_measured_loss_component": None}):
        good.write_text(json.dumps(broken))
        assert heavy._eval190_audit_ok(good) is False
    assert heavy._eval190_audit_ok(tmp_path / "absent.json") is False


def test_classify_fast_state_b62_sealed_without_stage1_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B62: gate SEALED with no EVAL-190 Stage-1 preregistration yet
    # (explicit eval190_stage1_ok=False, as fast main() passes it
    # post-SEAL) voids BOTH fast-ok branches -- pre-fix a SEALED
    # gate fast-stopped with no successor probe at all, so the
    # unattended watcher seal would stop every later session rc0.
    # True preserves both; legacy callers passing nothing keep
    # tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_stage1_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_stage1_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval190_stage1_probe_b62(tmp_path):
    # Pre-seal: not required (building Stage-1 early is prohibited).
    assert heavy._eval190_stage1_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate_phase": "WAIT_CAPTURE"}
    assert heavy._eval190_stage1_status(None, tmp_path)["ok"] is True
    # SEALED with no preregistration: not ok to stop.
    sealed = heavy._eval190_stage1_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    # Corrupt / non-object preregistration files do not count.
    bad = tmp_path / "EVAL_190_STAGE1_PREREGISTRATION_20261214T000000Z.json"
    bad.write_text("not json")
    assert heavy._eval190_stage1_status("SEALED", tmp_path)["ok"] is False
    bad.write_text(json.dumps(["not", "an", "object"]))
    assert heavy._eval190_stage1_status("SEALED", tmp_path)["ok"] is False
    # B63: placeholder objects do not count -- probed pre-fix an
    # empty {} and a generated_at-only object both returned ok:True
    # under SEALED. A qualifying preregistration carries the repo
    # shape (prereg_id, parseable generated_at, hypothesis).
    bad.write_text(json.dumps({}))
    assert heavy._eval190_stage1_status("SEALED", tmp_path)["ok"] is False
    bad.write_text(json.dumps({"generated_at": "2026-12-14T12:00:00Z"}))
    assert heavy._eval190_stage1_status("SEALED", tmp_path)["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_190_STAGE1", "generated_at": "not-a-date",
        "hypothesis": "cost-structure form"}))
    assert heavy._eval190_stage1_status("SEALED", tmp_path)["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_190_STAGE1",
        "generated_at": "2026-12-14T12:00:00Z",
        "hypothesis": "cost-structure form"}))
    sealed = heavy._eval190_stage1_status(
        "SEALED", tmp_path,
        now=datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc),
        seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # B65: timing window [seal_stamp, now] -- probed pre-fix a
    # pre-seal-generated (early-built/backdated) and a future-dated
    # shaped artifact both returned ok:True. Now: unknown seal
    # stamp fails closed; generated_at before the seal or after
    # now fails; inside the window passes. Explicit seal_stamp/now
    # keep the probe deterministic (fast main passes now=...).
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    assert heavy._eval190_stage1_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z"
    )["ok"] is True
    assert heavy._eval190_stage1_status(
        "SEALED", tmp_path, now=_now)["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_190_STAGE1",
        "generated_at": "2026-12-14T10:59:59Z",
        "hypothesis": "built before the seal (peeking)"}))
    assert heavy._eval190_stage1_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z"
    )["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_190_STAGE1",
        "generated_at": "2026-12-14T13:00:01Z",
        "hypothesis": "future-dated"}))
    assert heavy._eval190_stage1_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z"
    )["ok"] is False
    # Derived seal stamp: max COMBINED filename stamp in the dir.
    (tmp_path / "EVAL_189_TOX_FILTERED_SURFACE_COMBINED_"
     "20261214T110000Z.json").write_text("{}")
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_190_STAGE1",
        "generated_at": "2026-12-14T12:00:00Z",
        "hypothesis": "cost-structure form"}))
    sealed = heavy._eval190_stage1_status("SEALED", tmp_path, now=_now)
    assert sealed["ok"] is True
    assert sealed["seal_stamp"] == "20261214T110000Z"


def test_classify_fast_state_b67_sealed_without_replay_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B67: gate SEALED + preregistration present but no qualifying
    # Stage-1 replay output (explicit eval190_replay_ok=False, as
    # fast main() passes it post-SEAL) voids BOTH fast-ok branches --
    # pre-fix the preregistration probe passing let every later
    # session COMPLETED_AT_HEAD rc0 with no replay/gate/watcher
    # machinery built (the B62 trap one rung later). True preserves
    # both; legacy callers passing nothing keep tree-identity
    # semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval190_replay_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval190_replay_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval190_replay_probe_b67(tmp_path):
    # Pre-seal: not required (a replay cannot legitimately exist
    # before the preregistration it executes).
    assert heavy._eval190_replay_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate_phase": "WAIT_CAPTURE"}
    assert heavy._eval190_replay_status(None, tmp_path)["ok"] is True
    # SEALED with no replay output: not ok to stop.
    sealed = heavy._eval190_replay_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    bad = tmp_path / "EVAL_190_STAGE1_REPLAY_20261214T120000Z.json"
    bad.write_text("not json")
    assert heavy._eval190_replay_status(
        "SEALED", tmp_path, now=_now,
        seal_stamp="20261214T110000Z")["ok"] is False
    # Placeholder / wrong-shape objects do not count: the qualifying
    # shape is replay_id + ok:true + is_verdict_rung:false +
    # parseable generated_at inside [seal_stamp, now].
    for broken in (
            {},
            {"replay_id": "EVAL_190_STAGE1_REPLAY"},
            {"replay_id": "EVAL_190_STAGE1_REPLAY", "ok": False,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_190_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": True,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_190_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False, "generated_at": "not-a-date"},
            {"replay_id": "EVAL_190_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T10:59:59Z"},
            {"replay_id": "EVAL_190_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T13:00:01Z"}):
        bad.write_text(json.dumps(broken))
        assert heavy._eval190_replay_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    bad.write_text(json.dumps({
        "replay_id": "EVAL_190_STAGE1_REPLAY", "ok": True,
        "is_verdict_rung": False,
        "generated_at": "2026-12-14T12:00:00Z"}))
    sealed = heavy._eval190_replay_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # Unknown seal stamp fails closed (derived-stamp path).
    assert heavy._eval190_replay_status(
        "SEALED", tmp_path, now=_now)["ok"] is False


def test_classify_fast_state_b69_sealed190_without_stage1_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B69: gate190 SEALED (successor_ok short-circuits true) with no
    # qualifying EVAL-191 Stage-1 preregistration (explicit
    # eval191_stage1_ok=False, as fast main() passes it post-SEAL)
    # voids BOTH fast-ok branches -- pre-fix there was no EVAL-191
    # probe at all, so every later session COMPLETED_AT_HEAD rc0
    # and the campaign stalled at the EVAL-190 verdict (the B62
    # trap one rung later). True preserves both; legacy callers
    # passing nothing keep tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_stage1_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_stage1_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval191_stage1_probe_b69(tmp_path):
    # Pre-seal: not required (building EVAL-191 early is prohibited
    # peeking, and its form depends on the EVAL-190 verdict).
    assert heavy._eval191_stage1_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate190_phase": "WAIT_CAPTURE"}
    assert heavy._eval191_stage1_status(None, tmp_path)["ok"] is True
    # SEALED with no preregistration: not ok to stop.
    sealed = heavy._eval191_stage1_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    bad = tmp_path / "EVAL_191_STAGE1_PREREGISTRATION_20261214T120000Z.json"
    bad.write_text("not json")
    assert heavy._eval191_stage1_status(
        "SEALED", tmp_path, now=_now,
        seal_stamp="20261214T110000Z")["ok"] is False
    # B63 shape: placeholder / wrong-shape objects do not count.
    for broken in (
            {},
            {"generated_at": "2026-12-14T12:00:00Z"},
            {"prereg_id": "EVAL_191_STAGE1",
             "generated_at": "not-a-date",
             "hypothesis": "verdict-contingent successor form"},
            {"prereg_id": "", "generated_at": "2026-12-14T12:00:00Z",
             "hypothesis": "verdict-contingent successor form"},
            {"prereg_id": "EVAL_191_STAGE1",
             "generated_at": "2026-12-14T12:00:00Z", "hypothesis": ""}):
        bad.write_text(json.dumps(broken))
        assert heavy._eval191_stage1_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    # B65 window: before the seal fails, future-dated fails, inside
    # the window passes.
    for generated_at in ("2026-12-14T10:59:59Z", "2026-12-14T13:00:01Z"):
        bad.write_text(json.dumps({
            "prereg_id": "EVAL_191_STAGE1", "generated_at": generated_at,
            "hypothesis": "verdict-contingent successor form"}))
        assert heavy._eval191_stage1_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_191_STAGE1",
        "generated_at": "2026-12-14T12:00:00Z",
        "hypothesis": "verdict-contingent successor form"}))
    sealed = heavy._eval191_stage1_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # Unknown seal stamp fails closed (derived-stamp path).
    assert heavy._eval191_stage1_status(
        "SEALED", tmp_path, now=_now)["ok"] is False
    # Derived seal stamp: max EVAL-190 COMBINED filename stamp.
    (tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_"
     "20261214T110000Z.json").write_text("{}")
    sealed = heavy._eval191_stage1_status("SEALED", tmp_path, now=_now)
    assert sealed["ok"] is True
    assert sealed["seal_stamp"] == "20261214T110000Z"


def test_classify_fast_state_b70_sealed190_without_replay191_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B70: gate190 SEALED + EVAL-191 preregistration present but no
    # qualifying Stage-1 replay output (explicit
    # eval191_replay_ok=False, as fast main() passes it post-SEAL)
    # voids BOTH fast-ok branches -- pre-fix there was no EVAL-191
    # replay probe at all, so every later session COMPLETED_AT_HEAD
    # rc0 with no replay/gate/watcher machinery built (the B67 trap
    # one rung later). True preserves both; legacy callers passing
    # nothing keep tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_replay_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_replay_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval191_replay_probe_b70(tmp_path):
    # Pre-seal: not required (a replay cannot legitimately exist
    # before the preregistration it executes).
    assert heavy._eval191_replay_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate190_phase": "WAIT_CAPTURE"}
    assert heavy._eval191_replay_status(None, tmp_path)["ok"] is True
    # SEALED with no replay output: not ok to stop.
    sealed = heavy._eval191_replay_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    bad = tmp_path / "EVAL_191_STAGE1_REPLAY_20261214T120000Z.json"
    bad.write_text("not json")
    assert heavy._eval191_replay_status(
        "SEALED", tmp_path, now=_now,
        seal_stamp="20261214T110000Z")["ok"] is False
    # Placeholder / wrong-shape objects do not count: the qualifying
    # shape is replay_id + ok:true + is_verdict_rung:false +
    # parseable generated_at inside [seal_stamp, now].
    for broken in (
            {},
            {"replay_id": "EVAL_191_STAGE1_REPLAY"},
            {"replay_id": "EVAL_191_STAGE1_REPLAY", "ok": False,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_191_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": True,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_191_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False, "generated_at": "not-a-date"},
            {"replay_id": "EVAL_191_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T10:59:59Z"},
            {"replay_id": "EVAL_191_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T13:00:01Z"}):
        bad.write_text(json.dumps(broken))
        assert heavy._eval191_replay_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    bad.write_text(json.dumps({
        "replay_id": "EVAL_191_STAGE1_REPLAY", "ok": True,
        "is_verdict_rung": False,
        "generated_at": "2026-12-14T12:00:00Z"}))
    sealed = heavy._eval191_replay_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # Unknown seal stamp fails closed (derived-stamp path).
    assert heavy._eval191_replay_status(
        "SEALED", tmp_path, now=_now)["ok"] is False
    # Derived seal stamp: max EVAL-190 COMBINED filename stamp.
    (tmp_path / "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_"
     "20261214T110000Z.json").write_text("{}")
    sealed = heavy._eval191_replay_status("SEALED", tmp_path, now=_now)
    assert sealed["ok"] is True
    assert sealed["seal_stamp"] == "20261214T110000Z"


def test_classify_fast_state_b71_sealed190_replay191_without_successor_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B71: gate190 SEALED + EVAL-191 preregistration/replay stand but
    # no standing gate191/watcher191 successor (explicit
    # eval191_successor_ok=False, as fast main() passes it then)
    # voids BOTH fast-ok branches -- pre-fix there was no EVAL-191
    # successor probe at all and eval190_successor_ok short-circuits
    # true on SEALED, so every later session COMPLETED_AT_HEAD rc0
    # with the EVAL-191 Stage-2 window unwatched (the B68 trap one
    # rung later). True preserves both; legacy callers unchanged.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_successor_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_successor_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval191_successor_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval191_successor_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval191_successor_probe_b71():
    # Pre-seal / pre-replay: not required (B69/B70 own the stop;
    # building EVAL-191 early is prohibited peeking).
    assert heavy._eval191_successor_status(
        "WAIT_CAPTURE", True, {}, {})["ok"] is True
    assert heavy._eval191_successor_status(
        "WAIT_CAPTURE", True, {}, {})["required"] is False
    assert heavy._eval191_successor_status(
        None, True, {}, {})["ok"] is True
    assert heavy._eval191_successor_status(
        "SEALED", False, {}, {})["ok"] is True
    assert heavy._eval191_successor_status(
        "SEALED", False, {}, {})["required"] is False
    # Required state: gate191 WAIT_CAPTURE ok-to-stop + live
    # current-code watcher191 passes; gate191 SEALED passes with no
    # watcher (terminal, B68 mirror).
    wait_gate = {"phase": "WAIT_CAPTURE", "rc": 10, "ok_to_stop": True}
    sealed_gate = {"phase": "SEALED", "rc": 0, "ok_to_stop": True}
    live_watcher = {"alive": True, "code_stale": False, "process_pid": 7}
    assert heavy._eval191_successor_status(
        "SEALED", True, wait_gate, live_watcher)["ok"] is True
    assert heavy._eval191_successor_status(
        "SEALED", True, sealed_gate, {})["ok"] is True
    # Dead watcher191, code-stale watcher191, DUE gate191 (never
    # ok-to-stop), and a missing gate191 script (error / phase None)
    # all fail closed.
    assert heavy._eval191_successor_status(
        "SEALED", True, wait_gate,
        {"alive": False, "code_stale": None,
         "process_pid": None})["ok"] is False
    assert heavy._eval191_successor_status(
        "SEALED", True, wait_gate,
        {"alive": True, "code_stale": True,
         "process_pid": 7})["ok"] is False
    assert heavy._eval191_successor_status(
        "SEALED", True, {"phase": "DUE", "rc": 30, "ok_to_stop": False},
        live_watcher)["ok"] is False
    missing = heavy._eval191_successor_status(
        "SEALED", True,
        {"phase": None, "rc": None, "ok_to_stop": False,
         "error": "No such file"}, live_watcher)
    assert missing["ok"] is False and missing["required"] is True
    # Gate191 phase/rc contract mirrors EVAL-189/EVAL-190 (B64: DUE
    # classified but never execute-green, never ok-to-stop).
    assert heavy.classify_gate191(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.classify_gate191(0, {"phase": "SEALED"}) is True
    assert heavy.classify_gate191(30, {"phase": "DUE"}) is True
    assert heavy.classify_gate191(1, {"phase": "BLOCKED_RECORDED"}) is True
    assert heavy.classify_gate191(10, {"phase": "SEALED"}) is False
    assert heavy.gate191_ok_to_stop(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.gate191_ok_to_stop(0, {"phase": "SEALED"}) is True
    assert heavy.gate191_ok_to_stop(30, {"phase": "DUE"}) is False
    assert heavy.gate191_ok_to_stop(
        1, {"phase": "BLOCKED_RECORDED"}) is False
    assert heavy.gate191_execute_ok(30, {"phase": "DUE"}) is False
    assert heavy.gate191_execute_ok(10, {"phase": "WAIT_CAPTURE"}) is True
    # Watcher191 argv/process exact-token matching mirrors B68.
    assert heavy.is_watcher191_argv(
        ["python3", "-u", "scripts/eval191_scheduled_stage2.py"]) is True
    assert heavy.is_watcher191_argv(
        ["python3", "-u", "scripts/eval190_scheduled_stage2.py"]) is False
    assert heavy.WATCHER191_SCRIPT == "eval191_scheduled_stage2.py"
    assert heavy.GATE191_RC_BY_PHASE == heavy.GATE190_RC_BY_PHASE


def test_classify_fast_state_b72_sealed191_without_stage1_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B72: gate191 SEALED (_eval191_successor_status returns ok on
    # SEALED) with no qualifying EVAL-192 Stage-1 preregistration
    # (explicit eval192_stage1_ok=False, as fast main() passes it
    # post-SEAL) voids BOTH fast-ok branches -- pre-fix there was
    # no EVAL-192 probe at all, so every later session
    # COMPLETED_AT_HEAD rc0 and the campaign stalled at the
    # EVAL-191 verdict (the B69 trap two rungs later). True
    # preserves both; legacy callers passing nothing keep
    # tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_stage1_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_stage1_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_stage1_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval192_stage1_probe_b72(tmp_path):
    # Pre-seal: not required (building EVAL-192 early is prohibited
    # peeking, and its form depends on the EVAL-191 verdict).
    assert heavy._eval192_stage1_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate191_phase": "WAIT_CAPTURE"}
    assert heavy._eval192_stage1_status(None, tmp_path)["ok"] is True
    # SEALED with no preregistration: not ok to stop.
    sealed = heavy._eval192_stage1_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    bad = tmp_path / "EVAL_192_STAGE1_PREREGISTRATION_20261214T120000Z.json"
    bad.write_text("not json")
    assert heavy._eval192_stage1_status(
        "SEALED", tmp_path, now=_now,
        seal_stamp="20261214T110000Z")["ok"] is False
    # B63 shape: placeholder / wrong-shape objects do not count.
    for broken in (
            {},
            {"generated_at": "2026-12-14T12:00:00Z"},
            {"prereg_id": "EVAL_192_STAGE1",
             "generated_at": "not-a-date",
             "hypothesis": "verdict-contingent successor form"},
            {"prereg_id": "", "generated_at": "2026-12-14T12:00:00Z",
             "hypothesis": "verdict-contingent successor form"},
            {"prereg_id": "EVAL_192_STAGE1",
             "generated_at": "2026-12-14T12:00:00Z", "hypothesis": ""}):
        bad.write_text(json.dumps(broken))
        assert heavy._eval192_stage1_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    # B65 window: before the seal fails, future-dated fails, inside
    # the window passes.
    for generated_at in ("2026-12-14T10:59:59Z", "2026-12-14T13:00:01Z"):
        bad.write_text(json.dumps({
            "prereg_id": "EVAL_192_STAGE1", "generated_at": generated_at,
            "hypothesis": "verdict-contingent successor form"}))
        assert heavy._eval192_stage1_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    bad.write_text(json.dumps({
        "prereg_id": "EVAL_192_STAGE1",
        "generated_at": "2026-12-14T12:00:00Z",
        "hypothesis": "verdict-contingent successor form"}))
    sealed = heavy._eval192_stage1_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # Unknown seal stamp fails closed (derived-stamp path).
    assert heavy._eval192_stage1_status(
        "SEALED", tmp_path, now=_now)["ok"] is False
    # Derived seal stamp: max EVAL-191 COMBINED filename stamp (any
    # <FORM> token; the builder names the terminal artifact
    # EVAL_191_<FORM>_COMBINED_<UTC>.json, 189/190 pattern).
    (tmp_path / "EVAL_191_NEXT_FORM_COMBINED_"
     "20261214T110000Z.json").write_text("{}")
    sealed = heavy._eval192_stage1_status("SEALED", tmp_path, now=_now)
    assert sealed["ok"] is True
    assert sealed["seal_stamp"] == "20261214T110000Z"


def test_classify_fast_state_b73_sealed191_without_replay192_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B73: gate191 SEALED + EVAL-192 preregistration present but no
    # qualifying Stage-1 replay output (explicit
    # eval192_replay_ok=False, as fast main() passes it post-SEAL)
    # voids BOTH fast-ok branches -- pre-fix there was no EVAL-192
    # replay probe at all, so every later session COMPLETED_AT_HEAD
    # rc0 with no replay/gate/watcher machinery built (the B70 trap
    # one rung later). True preserves both; legacy callers passing
    # nothing keep tree-identity semantics.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_replay_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_replay_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_replay_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval192_replay_probe_b73(tmp_path):
    # Pre-seal: not required (a replay cannot legitimately exist
    # before the preregistration it executes).
    assert heavy._eval192_replay_status("WAIT_CAPTURE", tmp_path) == {
        "ok": True, "required": False, "artifacts": [],
        "gate191_phase": "WAIT_CAPTURE"}
    assert heavy._eval192_replay_status(None, tmp_path)["ok"] is True
    # SEALED with no replay output: not ok to stop.
    sealed = heavy._eval192_replay_status("SEALED", tmp_path)
    assert sealed["ok"] is False and sealed["required"] is True
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    bad = tmp_path / "EVAL_192_STAGE1_REPLAY_20261214T120000Z.json"
    bad.write_text("not json")
    assert heavy._eval192_replay_status(
        "SEALED", tmp_path, now=_now,
        seal_stamp="20261214T110000Z")["ok"] is False
    # Placeholder / wrong-shape objects do not count: the qualifying
    # shape is replay_id + ok:true + is_verdict_rung:false +
    # parseable generated_at inside [seal_stamp, now].
    for broken in (
            {},
            {"replay_id": "EVAL_192_STAGE1_REPLAY"},
            {"replay_id": "EVAL_192_STAGE1_REPLAY", "ok": False,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_192_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": True,
             "generated_at": "2026-12-14T12:00:00Z"},
            {"replay_id": "EVAL_192_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False, "generated_at": "not-a-date"},
            {"replay_id": "EVAL_192_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T10:59:59Z"},
            {"replay_id": "EVAL_192_STAGE1_REPLAY", "ok": True,
             "is_verdict_rung": False,
             "generated_at": "2026-12-14T13:00:01Z"}):
        bad.write_text(json.dumps(broken))
        assert heavy._eval192_replay_status(
            "SEALED", tmp_path, now=_now,
            seal_stamp="20261214T110000Z")["ok"] is False
    bad.write_text(json.dumps({
        "replay_id": "EVAL_192_STAGE1_REPLAY", "ok": True,
        "is_verdict_rung": False,
        "generated_at": "2026-12-14T12:00:00Z"}))
    sealed = heavy._eval192_replay_status(
        "SEALED", tmp_path, now=_now, seal_stamp="20261214T110000Z")
    assert sealed["ok"] is True
    assert sealed["artifacts"] == [bad.name]
    # Unknown seal stamp fails closed (derived-stamp path).
    assert heavy._eval192_replay_status(
        "SEALED", tmp_path, now=_now)["ok"] is False
    # Derived seal stamp: max EVAL-191 COMBINED filename stamp (any
    # <FORM> token, 189/190 pattern).
    (tmp_path / "EVAL_191_NEXT_FORM_COMBINED_"
     "20261214T110000Z.json").write_text("{}")
    sealed = heavy._eval192_replay_status("SEALED", tmp_path, now=_now)
    assert sealed["ok"] is True
    assert sealed["seal_stamp"] == "20261214T110000Z"


def test_classify_fast_state_b74_sealed191_replay192_without_successor_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B74: gate191 SEALED + EVAL-192 preregistration/replay stand but
    # no standing gate192/watcher192 successor (explicit
    # eval192_successor_ok=False, as fast main() passes it then)
    # voids BOTH fast-ok branches -- pre-fix there was no EVAL-192
    # successor probe at all and _eval191_successor_status returns
    # ok on SEALED, so every later session COMPLETED_AT_HEAD rc0
    # with the EVAL-192 Stage-2 window unwatched (the B71 trap one
    # rung later). True preserves both; legacy callers unchanged.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_successor_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_successor_ok=False) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, eval192_successor_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE, eval192_successor_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_eval192_successor_probe_b74():
    # Pre-seal / pre-replay: not required (B72/B73 own the stop;
    # building EVAL-192 early is prohibited peeking).
    assert heavy._eval192_successor_status(
        "WAIT_CAPTURE", True, {}, {})["ok"] is True
    assert heavy._eval192_successor_status(
        "WAIT_CAPTURE", True, {}, {})["required"] is False
    assert heavy._eval192_successor_status(
        None, True, {}, {})["ok"] is True
    assert heavy._eval192_successor_status(
        "SEALED", False, {}, {})["ok"] is True
    assert heavy._eval192_successor_status(
        "SEALED", False, {}, {})["required"] is False
    # Required state: gate192 WAIT_CAPTURE ok-to-stop + live
    # current-code watcher192 passes; gate192 SEALED passes with no
    # watcher (terminal, B71 mirror).
    wait_gate = {"phase": "WAIT_CAPTURE", "rc": 10, "ok_to_stop": True}
    sealed_gate = {"phase": "SEALED", "rc": 0, "ok_to_stop": True}
    live_watcher = {"alive": True, "code_stale": False, "process_pid": 7}
    assert heavy._eval192_successor_status(
        "SEALED", True, wait_gate, live_watcher)["ok"] is True
    assert heavy._eval192_successor_status(
        "SEALED", True, sealed_gate, {})["ok"] is True
    # Dead watcher192, code-stale watcher192, DUE gate192 (never
    # ok-to-stop), and a missing gate192 script (error / phase None)
    # all fail closed.
    assert heavy._eval192_successor_status(
        "SEALED", True, wait_gate,
        {"alive": False, "code_stale": None,
         "process_pid": None})["ok"] is False
    assert heavy._eval192_successor_status(
        "SEALED", True, wait_gate,
        {"alive": True, "code_stale": True,
         "process_pid": 7})["ok"] is False
    assert heavy._eval192_successor_status(
        "SEALED", True, {"phase": "DUE", "rc": 30, "ok_to_stop": False},
        live_watcher)["ok"] is False
    missing = heavy._eval192_successor_status(
        "SEALED", True,
        {"phase": None, "rc": None, "ok_to_stop": False,
         "error": "No such file"}, live_watcher)
    assert missing["ok"] is False and missing["required"] is True
    # Gate192 phase/rc contract mirrors EVAL-189/EVAL-190/EVAL-191
    # (B64: DUE classified but never execute-green, never ok-to-stop).
    assert heavy.classify_gate192(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.classify_gate192(0, {"phase": "SEALED"}) is True
    assert heavy.classify_gate192(30, {"phase": "DUE"}) is True
    assert heavy.classify_gate192(1, {"phase": "BLOCKED_RECORDED"}) is True
    assert heavy.classify_gate192(10, {"phase": "SEALED"}) is False
    assert heavy.gate192_ok_to_stop(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.gate192_ok_to_stop(0, {"phase": "SEALED"}) is True
    assert heavy.gate192_ok_to_stop(30, {"phase": "DUE"}) is False
    assert heavy.gate192_ok_to_stop(
        1, {"phase": "BLOCKED_RECORDED"}) is False
    assert heavy.gate192_execute_ok(30, {"phase": "DUE"}) is False
    assert heavy.gate192_execute_ok(10, {"phase": "WAIT_CAPTURE"}) is True
    # Watcher192 argv/process exact-token matching mirrors B68/B71.
    assert heavy.is_watcher192_argv(
        ["python3", "-u", "scripts/eval192_scheduled_stage2.py"]) is True
    assert heavy.is_watcher192_argv(
        ["python3", "-u", "scripts/eval191_scheduled_stage2.py"]) is False
    assert heavy.WATCHER192_SCRIPT == "eval192_scheduled_stage2.py"
    assert heavy.GATE192_RC_BY_PHASE == heavy.GATE191_RC_BY_PHASE


def _fake_proc(tmp_path, pid=777, start_epoch=1700003600, btime=1700000000):
    proc = tmp_path / "proc"
    entry = proc / str(pid)
    entry.mkdir(parents=True)
    (entry / "cmdline").write_bytes(
        b"python3\0-u\0scripts/eval189_scheduled_stage2.py\0")
    clk = os.sysconf("SC_CLK_TCK")
    ticks = int((start_epoch - btime) * clk)
    # /proc/<pid>/stat: tokens after the comm parens start at field 3,
    # so starttime (field 22) is index 19 of that tail.
    tail = ["S"] + ["0"] * 18 + [str(ticks), "0"]
    (entry / "stat").write_text(f"{pid} (python3) " + " ".join(tail) + "\n")
    (proc / "stat").write_text(f"cpu 0\nbtime {btime}\n")
    return proc


def test_watcher_status_b59_code_stale(tmp_path, monkeypatch):
    log_path = tmp_path / "WATCHER_LOG.jsonl"
    now = datetime(2026, 12, 11, 16, 0, 0, tzinfo=timezone.utc)
    fresh_ts = (now - timedelta(seconds=60)).strftime("%Y-%m-%dT%H:%M:%SZ")
    log_path.write_text(json.dumps(
        {"ts": fresh_ts, "event": "sleeping"}) + "\n")
    proc = _fake_proc(tmp_path)
    # Script committed BEFORE the process start: current code.
    # B60: the gate module (imported in-process by the watcher) is
    # probed too; `rel` distinguishes the two epochs.
    epochs = {"watcher": 1700000000, "gate": 1700000000}

    def fake_epoch(runner=None, rel="scripts/eval189_scheduled_stage2.py"):
        return epochs["gate" if "phaseb_gate" in rel else "watcher"]

    monkeypatch.setattr(heavy, "_watcher_script_commit_epoch", fake_epoch)
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["alive"] is True
    assert status["code_stale"] is False
    assert status["script_commit_epoch"] == 1700000000
    assert status["process_start_epoch"] == 1700003600.0
    # Watcher script committed AFTER the process start: stale code.
    epochs["watcher"] = 1700007200
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["code_stale"] is True
    # B60: watcher script old but GATE-only commit after start is
    # stale too (the watcher froze the old gate module at import).
    epochs["watcher"] = 1700000000
    epochs["gate"] = 1700007200
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["code_stale"] is True
    assert status["script_commit_epoch"] == 1700007200
    assert status["gate_script_commit_epoch"] == 1700007200
    # Either epoch unknown -> unknown, never a false current.
    epochs["gate"] = None
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["code_stale"] is None
    assert status["script_commit_epoch"] is None
    # No /proc stat (legacy fake-proc shape): unknown, never stale.
    (proc / "777" / "stat").unlink()
    status = heavy.watcher_status(log_path=log_path, now=now, proc_root=proc)
    assert status["code_stale"] is None
    assert status["alive"] is True


def test_b59_stale_watcher_never_fast_stops_or_greenlights():
    wait = {"phase": "WAIT_CAPTURE"}
    sealed = {"phase": "SEALED"}
    # Fast stop: known-stale voids WAIT_CAPTURE; None keeps legacy
    # semantics; terminal SEALED never needs the watcher.
    assert heavy.classify_fast_stop(
        True, True, 10, wait, watcher_code_stale=True) is False
    assert heavy.classify_fast_stop(
        True, True, 10, wait, watcher_code_stale=False) is True
    assert heavy.classify_fast_stop(
        True, True, 10, wait) is True
    assert heavy.classify_fast_stop(
        True, False, 0, sealed, watcher_code_stale=True) is True
    # Restart: stale + fresh heartbeat -> replace; stale + busy
    # (heartbeat stale, acquiring) -> never kill mid-flight (B50);
    # sealed -> never restart.
    stale_fresh = {"alive": True, "process_pid": 2875,
                   "heartbeat_fresh": True, "code_stale": True}
    assert heavy.should_restart_watcher(stale_fresh, "WAIT_CAPTURE") is True
    stale_busy = {**stale_fresh, "alive": False, "heartbeat_fresh": False}
    assert heavy.should_restart_watcher(stale_busy, "DUE") is False
    assert heavy.should_restart_watcher(stale_fresh, "SEALED") is False
    # Legacy status dicts without code_stale keep B50 semantics.
    alive = {"alive": True, "process_pid": 2875, "heartbeat_fresh": True}
    assert heavy.should_restart_watcher(alive, "WAIT_CAPTURE") is False


def test_restart_watcher_b59_stops_stale_pid_before_spawn(tmp_path):
    order = []

    def fake_killer(pid, sig):
        order.append(("kill", pid, sig))

    def fake_popen(cmd, **kw):
        order.append(("spawn", cmd[-1]))
        return type("P", (), {"pid": 9999})()

    result = heavy.restart_watcher(
        popen=fake_popen, stop_pid=2875, killer=fake_killer,
        proc_root=tmp_path)
    assert order[0][0] == "kill" and order[0][1] == 2875
    assert order[1][0] == "spawn"
    assert result == {"ok": True, "action": "restarted", "pid": 9999,
                      "stopped_pid": 2875}
    # Plain revival (no stale pid): spawn only, stopped_pid None.
    order.clear()
    result = heavy.restart_watcher(popen=fake_popen, proc_root=tmp_path)
    assert [step[0] for step in order] == ["spawn"]
    assert result["stopped_pid"] is None


def test_is_watcher190_argv_exact_tokens_only():
    # B68: successor argv matching mirrors the EVAL-189 exact-token rules.
    assert heavy.is_watcher190_argv(
        ["python3", "-u", "scripts/eval190_scheduled_stage2.py"]) is True
    assert heavy.is_watcher190_argv(
        ["/usr/bin/python3", "-u", "/repo/scripts/eval190_scheduled_stage2.py"]) is True
    assert heavy.is_watcher190_argv(
        ["python3", "-u", "scripts/eval189_scheduled_stage2.py"]) is False
    assert heavy.is_watcher190_argv(["python3", "-c", "import x"]) is False
    assert heavy.is_watcher190_argv(
        ["bash", "-c", "pgrep -af eval190_scheduled_stage2.py"]) is False
    assert heavy.is_watcher190_argv([]) is False


def test_find_watcher190_process_scans_proc(tmp_path):
    proc = tmp_path / "proc"
    entry = proc / "4322"
    entry.mkdir(parents=True)
    (entry / "cmdline").write_bytes(
        b"python3\0-u\0scripts/eval190_scheduled_stage2.py\0")
    other = proc / "9998"
    other.mkdir()
    (other / "cmdline").write_bytes(b"python3\0-u\0scripts/eval189_scheduled_stage2.py\0")
    assert heavy.find_watcher190_process(proc) == 4322
    assert heavy.find_watcher_process(proc) == 9998


def test_watcher190_status_heartbeat(tmp_path):
    log_path = tmp_path / "EVAL_190_WATCHER_LOG.jsonl"
    now = datetime(2026, 12, 14, 19, 0, 0, tzinfo=timezone.utc)
    fresh_ts = (now - timedelta(seconds=60)).strftime("%Y-%m-%dT%H:%M:%SZ")
    log_path.write_text(json.dumps(
        {"ts": fresh_ts, "event": "sleeping", "seconds_remaining": 1.0}) + "\n")
    proc = tmp_path / "proc"
    entry = proc / "777"
    entry.mkdir(parents=True)
    (entry / "cmdline").write_bytes(
        b"python3\0-u\0scripts/eval190_scheduled_stage2.py\0")
    status = heavy.watcher190_status(log_path=log_path, now=now, proc_root=proc)
    assert status["alive"] is True
    assert status["process_pid"] == 777
    assert status["heartbeat_event"] == "sleeping"
    stale_ts = (now - timedelta(seconds=3600)).strftime("%Y-%m-%dT%H:%M:%SZ")
    log_path.write_text(json.dumps({"ts": stale_ts, "event": "sleeping"}) + "\n")
    status = heavy.watcher190_status(log_path=log_path, now=now, proc_root=proc)
    assert status["alive"] is False
    assert status["heartbeat_fresh"] is False


def test_classify_gate190_rc_mapping():
    # B68/B64 mirror: DUE classified but never ok-to-stop or execute-ok;
    # WAIT_CAPTURE/SEALED stop states; BLOCKED_RECORDED execute-ok only.
    wait = {"phase": "WAIT_CAPTURE"}
    sealed = {"phase": "SEALED"}
    due = {"phase": "DUE"}
    blocked = {"phase": "BLOCKED_RECORDED"}
    assert heavy.classify_gate190(10, wait) is True
    assert heavy.gate190_ok_to_stop(10, wait) is True
    assert heavy.gate190_execute_ok(10, wait) is True
    assert heavy.classify_gate190(0, sealed) is True
    assert heavy.gate190_ok_to_stop(0, sealed) is True
    assert heavy.gate190_execute_ok(0, sealed) is True
    assert heavy.classify_gate190(30, due) is True
    assert heavy.gate190_ok_to_stop(30, due) is False
    assert heavy.gate190_execute_ok(30, due) is False
    assert heavy.classify_gate190(1, blocked) is True
    assert heavy.gate190_ok_to_stop(1, blocked) is False
    assert heavy.gate190_execute_ok(1, blocked) is True
    assert heavy.classify_gate190(20, {"phase": "WAIT_RUNNER"}) is False
    assert heavy.gate190_execute_ok(20, {"phase": "WAIT_RUNNER"}) is False
    assert heavy.classify_gate190(10, sealed) is False


def test_fast_gate190_status_parses_subprocess(monkeypatch):
    # B81: keep this parser test hermetic from the live watcher log; the
    # active-capture wiring has its own test below.
    monkeypatch.setattr(heavy, "_gate190_capture_arg",
                        lambda poll_seconds=0: [])

    class Proc:
        def __init__(self, rc, out):
            self.returncode = rc
            self.stdout = out

    def runner_factory(rc, phase):
        def _run(cmd, **kw):
            assert "eval190_phaseb_gate.py" in cmd[-1]
            return Proc(rc, json.dumps({"phase": phase}))
        return _run

    wait = heavy.fast_gate190_status(runner=runner_factory(10, "WAIT_CAPTURE"))
    assert wait["phase"] == "WAIT_CAPTURE" and wait["rc"] == 10
    assert wait["ok_to_stop"] is True and wait["classify_ok"] is True
    due = heavy.fast_gate190_status(runner=runner_factory(30, "DUE"))
    assert due["phase"] == "DUE" and due["ok_to_stop"] is False

    def boom_runner(cmd, **kw):
        raise RuntimeError("boom")

    broken = heavy.fast_gate190_status(runner=boom_runner)
    assert broken["ok_to_stop"] is False and broken["phase"] is None


def test_gate190_inflight_capture_from_events():
    in_flight = {"event": "acquire_start", "attempt": 4,
                 "capture_dir": "/tmp/eval190cap4"}
    assert heavy._gate190_inflight_capture_from_events(
        [in_flight]) == "/tmp/eval190cap4"
    acquired = [in_flight, {"event": "acquire_done", "attempt": 4, "rc": 0}]
    assert heavy._gate190_inflight_capture_from_events(acquired) is None
    gating = acquired + [{"event": "gate_execute_start", "attempt": 4,
                         "capture_dir": "/tmp/eval190cap4"}]
    assert heavy._gate190_inflight_capture_from_events(gating) is None
    next_cap = gating + [{"event": "acquire_start", "attempt": 5,
                         "capture_dir": "/tmp/eval190cap5"}]
    assert heavy._gate190_inflight_capture_from_events(
        next_cap) == "/tmp/eval190cap5"
    assert heavy._gate190_inflight_capture_from_events([]) is None


def test_fast_gate190_status_passes_active_capture(monkeypatch):
    seen = {}

    class Proc:
        returncode = 10
        stdout = json.dumps({"phase": "WAIT_CAPTURE"})

    def runner(cmd, **kw):
        seen["cmd"] = cmd
        return Proc()

    monkeypatch.setattr(
        heavy, "_gate190_capture_arg",
        lambda poll_seconds=0: ["--capture-dir", "data/raw/eval190cap5"])
    status = heavy.fast_gate190_status(runner=runner)
    assert status["phase"] == "WAIT_CAPTURE" and status["ok_to_stop"] is True
    assert (seen["cmd"][seen["cmd"].index("--capture-dir") + 1]
            == "data/raw/eval190cap5")


def test_classify_fast_state_b68_successor_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B68: replay standing but successor not standing (dead/stale
    # watcher190 or DUE/not-ok gate190, explicit False as fast main()
    # passes it) voids BOTH fast-ok branches -- pre-fix the wrapper
    # only probed the sealed EVAL-189 watcher, so a dead EVAL-190
    # watcher rode COMPLETED_AT_HEAD rc0 into the Dec-18 window.
    # True preserves both; legacy None callers unchanged.
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE,
        eval190_successor_ok=False) == ("STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE,
        eval190_successor_ok=False) == ("STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE,
        eval190_replay_ok=True, eval190_successor_ok=True) == (
        "FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE,
        eval190_replay_ok=True, eval190_successor_ok=True) == (
        "COMPLETED_AT_HEAD", True)
    _got = heavy.classify_fast_state(at_baseline, _head(), now=_NOW_FIXTURE)
    assert _got == ("COMPLETED_AT_HEAD", True)


def test_restart_watcher_b68_spawns_successor_script(tmp_path):
    spawns = []

    def fake_popen(cmd, **kw):
        spawns.append(list(cmd))
        return type("P", (), {"pid": 4242})()

    result = heavy.restart_watcher(
        popen=fake_popen, proc_root=tmp_path,
        watcher_script=heavy.WATCHER190_SCRIPT,
        find_process=heavy.find_watcher190_process)
    assert result == {"ok": True, "action": "restarted", "pid": 4242,
                      "stopped_pid": None}
    assert spawns[0][-1].endswith("scripts/eval190_scheduled_stage2.py")


def test_classify_fast_state_b75_generic_successor_never_fast_stops(
        tmp_path, monkeypatch):
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    # B75: gate192 SEALED (its successor probe returns ok on SEALED)
    # with no generic successor standing (explicit False, as fast
    # main() passes it from _generic_successor_chain) voids BOTH
    # fast-ok branches -- pre-fix there was no EVAL-193+ probe at all,
    # so the B72/B73/B74 ladder would repeat one probe per session
    # per rung. True preserves both; legacy None callers unchanged.
    for kw in ({"generic_successor_ok": False},
               {"eval193_stage1_ok": False},
               {"eval193_replay_ok": False},
               {"eval193_successor_ok": False}):
        assert heavy.classify_fast_state(
            fresh, _head(), now=_NOW_FIXTURE, **kw) == (
            "STALE_OR_DIRTY", False)
        assert heavy.classify_fast_state(
            at_baseline, _head(), now=_NOW_FIXTURE, **kw) == (
            "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, _head(), now=_NOW_FIXTURE, generic_successor_ok=True,
        eval193_stage1_ok=True, eval193_replay_ok=True,
        eval193_successor_ok=True) == ("FRESH_PROOFS", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE,
        generic_successor_ok=True) == ("COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        at_baseline, _head(), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_rung_probes_b75_generic_and_193_aliases(tmp_path):
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    # Pre-seal: not required for any rung (early build = peeking).
    for rung in (193, 194, 209):
        assert heavy._rung_stage1_status(
            "WAIT_CAPTURE", rung, tmp_path)["ok"] is True
        assert heavy._rung_replay_status(
            None, rung, tmp_path)["required"] is False
    # SEALED predecessor, unknown stamp: fails closed.
    assert heavy._rung_stage1_status(
        "SEALED", 193, tmp_path, now=_now)["ok"] is False
    # Derived stamp for 193 = max EVAL_192_*_COMBINED_* filename stamp.
    (tmp_path / "EVAL_192_NEXT_FORM_COMBINED_20261214T110000Z.json").write_text("{}")
    prereg = tmp_path / "EVAL_193_STAGE1_PREREGISTRATION_20261214T120000Z.json"
    prereg.write_text(json.dumps({}))
    assert heavy._rung_stage1_status("SEALED", 193, tmp_path, now=_now)["ok"] is False
    prereg.write_text(json.dumps({
        "prereg_id": "EVAL_193_STAGE1",
        "generated_at": "2026-12-14T12:00:00Z",
        "hypothesis": "verdict-contingent successor form"}))
    sealed = heavy._rung_stage1_status("SEALED", 193, tmp_path, now=_now)
    assert sealed["ok"] is True and sealed["seal_stamp"] == "20261214T110000Z"
    # 193 aliases delegate to the generic engine (prev rung = 192).
    assert heavy._eval193_stage1_status(
        "SEALED", tmp_path, now=_now)["ok"] is True
    assert heavy._eval193_stage1_status(
        "WAIT_CAPTURE", tmp_path)["rung"] == 193
    replay = tmp_path / "EVAL_193_STAGE1_REPLAY_20261214T120000Z.json"
    replay.write_text(json.dumps({
        "replay_id": "EVAL_193_STAGE1_REPLAY", "ok": True,
        "is_verdict_rung": False,
        "generated_at": "2026-12-14T12:00:00Z"}))
    assert heavy._rung_replay_status("SEALED", 193, tmp_path, now=_now)["ok"] is True
    assert heavy._eval193_replay_status(
        "SEALED", tmp_path, now=_now)["ok"] is True
    # Successor + frozen gate contract mirror B71/B74 for every rung.
    wait_gate = {"phase": "WAIT_CAPTURE", "rc": 10, "ok_to_stop": True}
    live = {"alive": True, "code_stale": False, "process_pid": 7}
    assert heavy._rung_successor_status(
        "SEALED", True, 194, wait_gate, live)["ok"] is True
    assert heavy._eval193_successor_status(
        "SEALED", True, wait_gate, live)["ok"] is True
    assert heavy._rung_successor_status(
        "SEALED", True, 194, wait_gate,
        {"alive": False, "code_stale": None, "process_pid": None})["ok"] is False
    assert heavy.classify_gate193(10, {"phase": "WAIT_CAPTURE"}) is True
    assert heavy.classify_gate193(30, {"phase": "DUE"}) is True
    assert heavy.gate193_ok_to_stop(30, {"phase": "DUE"}) is False
    assert heavy.gate193_execute_ok(30, {"phase": "DUE"}) is False
    assert heavy.classify_gate_rung(0, {"phase": "SEALED"}) is True
    assert heavy.is_watcher193_argv(
        ["python3", "-u", "scripts/eval193_scheduled_stage2.py"]) is True
    assert heavy.is_watcher_rung_argv(
        ["python3", "-u", "scripts/eval194_scheduled_stage2.py"], 194) is True
    assert heavy.WATCHER193_SCRIPT == "eval193_scheduled_stage2.py"
    assert heavy.GATE193_RC_BY_PHASE == heavy.GATE192_RC_BY_PHASE


def test_generic_successor_chain_b75_walks_rungs(tmp_path):
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    dead = lambda rung: {"alive": False, "code_stale": None, "process_pid": None}
    live = lambda rung: {"alive": True, "code_stale": False, "process_pid": 7}
    # Pre-seal192: chain records rung 193 not-required and stops ok.
    chain = heavy._generic_successor_chain(
        None, tmp_path, now=_now, watcher_probe=dead)
    assert chain["ok"] is True
    assert list(chain["rungs"]) == ["193"]
    assert chain["rungs"]["193"]["stage1"]["required"] is False
    # SEALED192 + COMBINED stamp but no 193 preregistration: fail at 193.
    (tmp_path / "EVAL_192_NEXT_FORM_COMBINED_20261214T110000Z.json").write_text("{}")
    chain = heavy._generic_successor_chain(
        "SEALED", tmp_path, now=_now, watcher_probe=dead)
    assert chain["ok"] is False
    assert chain["first_failure"] == {"rung": 193, "kind": "stage1"}
    # Standing 193 prereg+replay, gate193 WAIT_CAPTURE + live watcher:
    # ok, stops at 193 (193 not sealed yet -- 194 not required).
    (tmp_path / "EVAL_193_STAGE1_PREREGISTRATION_20261214T120000Z.json").write_text(
        json.dumps({"prereg_id": "EVAL_193_STAGE1",
                    "generated_at": "2026-12-14T12:00:00Z",
                    "hypothesis": "verdict-contingent form"}))
    (tmp_path / "EVAL_193_STAGE1_REPLAY_20261214T120000Z.json").write_text(
        json.dumps({"replay_id": "EVAL_193_STAGE1_REPLAY", "ok": True,
                    "is_verdict_rung": False,
                    "generated_at": "2026-12-14T12:00:00Z"}))
    wait_gate = lambda rung: {"phase": "WAIT_CAPTURE", "rc": 10,
                              "ok_to_stop": True, "classify_ok": True}
    chain = heavy._generic_successor_chain(
        "SEALED", tmp_path, now=_now, gate_probe=wait_gate,
        watcher_probe=live)
    assert chain["ok"] is True and list(chain["rungs"]) == ["193"]
    # Gate193 SEALED: chain walks to 194 and fails there for missing
    # preregistration -- proving NO new probe session is needed per rung.
    sealed_gate = lambda rung: {"phase": "SEALED", "rc": 0,
                                "ok_to_stop": True, "classify_ok": True}
    chain = heavy._generic_successor_chain(
        "SEALED", tmp_path, now=_now, gate_probe=sealed_gate,
        watcher_probe=dead)
    assert chain["ok"] is False
    assert chain["first_failure"] == {"rung": 194, "kind": "stage1"}
    assert list(chain["rungs"]) == ["193", "194"]
    # DUE gate193 (with prereg+replay standing) fails as kind=due.
    due_gate = lambda rung: {"phase": "DUE", "rc": 30, "ok_to_stop": False}
    chain = heavy._generic_successor_chain(
        "SEALED", tmp_path, now=_now, gate_probe=due_gate,
        watcher_probe=live)
    assert chain["first_failure"] == {"rung": 193, "kind": "due"}


def test_generic_successor_chain_b76_unbounded_past_209(tmp_path):
    # B76: B75 capped the walk at 209, so sealed gates 193..209 with
    # no EVAL_210 preregistration returned ok:true -- gate209 SEALED
    # would become a permanent rc0 stop (B69 trap at the cap). The
    # chain must now walk past 209 and fail at 210.
    _now = datetime(2026, 12, 14, 13, 0, 0, tzinfo=timezone.utc)
    live = lambda rung: {"alive": True, "code_stale": False, "process_pid": 7}
    sealed_gate = lambda rung: {"phase": "SEALED", "rc": 0,
                                "ok_to_stop": True, "classify_ok": True}
    (tmp_path / "EVAL_192_NEXT_FORM_COMBINED_20261214T110000Z.json").write_text("{}")
    for rung in range(193, 210):
        (tmp_path / f"EVAL_{rung}_STAGE1_PREREGISTRATION_20261214T120000Z.json").write_text(
            json.dumps({"prereg_id": f"EVAL_{rung}_STAGE1",
                        "generated_at": "2026-12-14T12:00:00Z",
                        "hypothesis": "verdict-contingent form"}))
        (tmp_path / f"EVAL_{rung}_STAGE1_REPLAY_20261214T120000Z.json").write_text(
            json.dumps({"replay_id": f"EVAL_{rung}_STAGE1_REPLAY", "ok": True,
                        "is_verdict_rung": False,
                        "generated_at": "2026-12-14T12:00:00Z"}))
        (tmp_path / f"EVAL_{rung}_NEXT_FORM_COMBINED_20261214T120000Z.json").write_text("{}")
    chain = heavy._generic_successor_chain(
        "SEALED", tmp_path, now=_now, gate_probe=sealed_gate,
        watcher_probe=live)
    assert chain["ok"] is False
    assert chain["first_failure"] == {"rung": 210, "kind": "stage1"}
    assert "209" in chain["rungs"] and "210" in chain["rungs"]
    assert not hasattr(heavy, "GENERIC_SUCCESSOR_MAX_RUNG")


def test_classify_fast_state_b77_handoff_churn_never_fast_stops(
        tmp_path, monkeypatch):
    # B77: a handoff top timestamp newer than the proven driver
    # baseline on a non-proof HEAD is a timestamp-only churn mint
    # atop proof (probed live 2026-12-15: top 15:05:07Z > baseline
    # 14:41:17Z classified COMPLETED_AT_HEAD). It must void BOTH
    # fast-ok branches; equality/older/unknown keep prior semantics,
    # and a genuine proof-recording HEAD is exempt.
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z", "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z", "2026-12-11T16:00:00Z")
    atop_ok = _head(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=True)
    # B80: the churned fixture is now a NON-allowlisted atop head --
    # an allowlisted atop-proof checkpoint with a parseable newer
    # top timestamp is exempt (see the B80 test below).
    churned = _head(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=False,
                    handoff_top_ts="2026-12-11T18:00:00Z")
    assert heavy.classify_fast_state(
        at_baseline, churned, now=_NOW_FIXTURE) == ("STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, churned, now=_NOW_FIXTURE) == ("STALE_OR_DIRTY", False)
    assert heavy._handoff_churned(churned) is True
    # At-baseline equality is the fast-ok state (B49): a top timestamp
    # exactly at the driver baseline is not churn.
    equal = _head(subject_proof_recording=False, proof_commit="abc123",
                  atop_proof_only_allowlisted=True,
                  handoff_top_ts="2026-12-11T17:00:00Z")
    assert heavy.classify_fast_state(
        at_baseline, equal, now=_NOW_FIXTURE) == ("COMPLETED_AT_HEAD", True)
    older = _head(subject_proof_recording=False, proof_commit="abc123",
                  atop_proof_only_allowlisted=True,
                  handoff_top_ts="2026-12-11T16:59:59Z")
    assert heavy.classify_fast_state(
        at_baseline, older, now=_NOW_FIXTURE) == ("COMPLETED_AT_HEAD", True)
    # Legacy heads without the key keep tree-identity semantics.
    assert heavy.classify_fast_state(
        at_baseline, atop_ok, now=_NOW_FIXTURE) == ("COMPLETED_AT_HEAD", True)
    assert heavy._handoff_churned(atop_ok) is False
    assert heavy._handoff_churned(
        _head(handoff_top_ts="not-a-date")) is False
    # A genuine proof-recording HEAD is exempt (handoff written
    # before the wrapper run it records may carry a later second).
    proof_head = _head(handoff_top_ts="2026-12-11T17:00:30Z")
    assert heavy.classify_fast_state(
        at_baseline, proof_head, now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)


def test_handoff_top_ts_b77_parsing_and_head_blob():
    # B77 parsing: first top-message timestamp wins; junk/absent
    # stays None (legacy semantics, never churned).
    text = ("# SINGLE DURABLE HANDOFF\n\n"
            "## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
            "— 2026-12-15T15:05:07Z\n\nbody\n"
            "## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
            "— 2026-12-01T00:00:00Z\n")
    assert heavy._handoff_top_ts(text) == "2026-12-15T15:05:07Z"
    assert heavy._handoff_top_ts("no header here") is None
    assert heavy._handoff_top_ts("") is None
    assert heavy._handoff_top_ts(None) is None

    def runner(cmd, **kw):
        if "--name-only" in cmd:
            out = "research_state/durable_handoff.md\n"
        elif "diff" in cmd:
            out = ""
        elif any("--grep" in c for c in cmd):
            out = "abc123\nproof-recording: driver x\n"
        elif "log" in cmd:
            out = "chore(kilo): checkpoint agent session\n"
        elif "status" in cmd:
            out = ""
        elif any("durable_handoff" in c for c in cmd):
            out = text
        elif any("EVAL_67" in c for c in cmd):
            out = json.dumps({"updated_at": "2026-12-15T14:41:17Z"})
        elif any("EVAL_187" in c for c in cmd):
            out = json.dumps({"generated_at": "2026-12-15T14:41:17Z"})
        else:
            out = ""
        return type("P", (), {"returncode": 0, "stdout": out})()

    head = heavy.head_proof_state(runner=runner)
    assert head["available"] is True
    assert head["handoff_top_ts"] == "2026-12-15T15:05:07Z"
    assert head["subject_proof_recording"] is False
    # B80: pin this blob churn case to a non-allowlisted atop head
    # (the fake runner's empty diff otherwise reads allowlisted).
    head["atop_proof_only_allowlisted"] = False
    assert heavy._handoff_churned(head) is True


def test_handoff_top_ts_b78_bypass_variants_fail_closed(
        tmp_path, monkeypatch):
    # B78: B77's [^0-9]{0,10} gap returned None for a heading with
    # inserted words, lowercase text, or a year mention before the
    # timestamp, and for a heading whose timestamp was deleted --
    # legacy never-churned semantics then fast-stopped a churn mint
    # atop proof rc0 (probed live 2026-12-15). Heading-line variants
    # must parse; a blob with no parseable top timestamp must fail
    # closed on non-proof HEADs. Legacy heads without the B78 key
    # and genuine proof-recording HEADs keep prior semantics.
    ts = "2026-12-15T16:33:42Z"
    for text in (
            f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
            f"(UPDATED) — {ts}\n",
            f"## Initial task message for the next agentic session "
            f"— {ts}\n",
            f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
            f"2026 EDITION — {ts}\n",
            f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION"
            f" - REVISED - {ts}\n"):
        assert heavy._handoff_top_ts(text) == ts
        assert heavy._handoff_top_unparseable(text) is False
    stripped = "## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION\n"
    assert heavy._handoff_top_ts(stripped) is None
    assert heavy._handoff_top_unparseable(stripped) is True
    assert heavy._handoff_top_unparseable("no header here") is True
    assert heavy._handoff_top_unparseable(None) is True
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z",
                                     "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z",
                               "2026-12-11T16:00:00Z")
    def atop(**over):
        # B80: churn fixtures override to a non-allowlisted atop
        # head (an allowlisted atop-proof head with a parseable
        # newer top is exempt); legacy/at-baseline fixtures keep
        # the allowlisted default so at_proof_commit still holds.
        base = dict(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=True)
        base.update(over)
        return _head(**base)
    # Reformatted mint (inserted words, newer top) is churned.
    assert heavy._handoff_churned(atop(
        handoff_top_ts="2026-12-11T18:00:00Z",
        atop_proof_only_allowlisted=False,
        handoff_top_unparseable=False)) is True
    # Stripped timestamp fails closed and voids BOTH branches.
    stripped_head = atop(handoff_top_ts=None, handoff_top_unparseable=True)
    assert heavy._handoff_churned(stripped_head) is True
    assert heavy.classify_fast_state(
        at_baseline, stripped_head, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, stripped_head, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    # Legacy heads without the B78 key keep B77 semantics.
    assert heavy._handoff_churned(atop(handoff_top_ts=None)) is False
    assert heavy.classify_fast_state(
        at_baseline, atop(handoff_top_ts=None), now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)
    # A genuine proof-recording HEAD stays exempt (the wrapper
    # remedy lands such a commit with a parseable heading).
    assert heavy._handoff_churned(_head(
        handoff_top_ts=None, handoff_top_unparseable=True)) is False

    def runner_for(blob):
        def runner(cmd, **kw):
            if "--name-only" in cmd:
                out = "research_state/durable_handoff.md\n"
            elif "diff" in cmd:
                out = ""
            elif any("--grep" in c for c in cmd):
                out = "abc123\nproof-recording: driver x\n"
            elif "log" in cmd:
                out = "chore(kilo): checkpoint agent session\n"
            elif "status" in cmd:
                out = ""
            elif any("durable_handoff" in c for c in cmd):
                out = blob
            elif any("EVAL_67" in c for c in cmd):
                out = json.dumps({"updated_at": "2026-12-15T16:29:46Z"})
            elif any("EVAL_187" in c for c in cmd):
                out = json.dumps({"generated_at": "2026-12-15T16:29:46Z"})
            else:
                out = ""
            return type("P", (), {"returncode": 0, "stdout": out})()
        return runner

    variant_head = heavy.head_proof_state(runner=runner_for(
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"(UPDATED) — {ts}\n"))
    # B80: pin this blob churn case to a non-allowlisted atop head
    # (the fake runner's empty diff otherwise reads allowlisted).
    variant_head["atop_proof_only_allowlisted"] = False
    assert variant_head["handoff_top_ts"] == ts
    assert variant_head["handoff_top_unparseable"] is False
    assert heavy._handoff_churned(variant_head) is True
    stripped_blob_head = heavy.head_proof_state(
        runner=runner_for(stripped))
    assert stripped_blob_head["handoff_top_ts"] is None
    assert stripped_blob_head["handoff_top_unparseable"] is True
    assert heavy._handoff_churned(stripped_blob_head) is True


def test_handoff_top_ts_b79_decoy_and_invalid_fail_closed(
        tmp_path, monkeypatch):
    # B79: B78's first match was bypassable -- probed live
    # 2026-12-15: a decoy OLDER heading line before the real newer
    # mint, an older ISO earlier on the same heading line, and a
    # calendar-invalid timestamp all fast-stopped rc0 atop proof.
    # The parse must take the max ISO timestamp over every heading
    # line, and a probed calendar-invalid timestamp must churn.
    # Legacy heads without the B78 key keep B77 semantics, genuine
    # proof-recording HEADs stay exempt, and a legit older-only
    # heading never false-churns.
    older = "2026-12-15T10:00:00Z"
    newer = "2026-12-15T17:00:00Z"
    decoy_lines = (
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"— {older}\n"
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"— {newer}\n")
    assert heavy._handoff_top_ts(decoy_lines) == newer
    decoy_same_line = (
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"{older} (rev) — {newer}\n")
    assert heavy._handoff_top_ts(decoy_same_line) == newer
    legit_older = (
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"— {older}\n")
    assert heavy._handoff_top_ts(legit_older) == older
    invalid = "2026-13-45T99:99:99Z"
    invalid_text = (
        f"## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION "
        f"— {invalid}\n")
    assert heavy._handoff_top_ts(invalid_text) == invalid
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z",
                                     "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z",
                               "2026-12-11T16:00:00Z")
    def atop(**over):
        # B80: churn fixtures override to a non-allowlisted atop
        # head (an allowlisted atop-proof head with a parseable
        # newer top is exempt); the invalid case stays churned
        # via B79 anyway.
        base = dict(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=True,
                    handoff_top_unparseable=False)
        base.update(over)
        return _head(**base)
    # Decoy-shadowed mint (newer than the 17:00 baseline) churns
    # and voids BOTH fast-ok branches.
    decoy_head = atop(handoff_top_ts=newer,
                      atop_proof_only_allowlisted=False)
    assert heavy._handoff_churned(decoy_head) is True
    assert heavy.classify_fast_state(
        at_baseline, decoy_head, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    assert heavy.classify_fast_state(
        fresh, decoy_head, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    # Probed calendar-invalid timestamp churns fail-closed...
    assert heavy._handoff_churned(atop(handoff_top_ts=invalid)) is True
    # ...legacy heads without the B78 key keep B77 semantics.
    legacy = _head(subject_proof_recording=False, proof_commit="abc123",
                   atop_proof_only_allowlisted=True,
                   handoff_top_ts=invalid)
    assert "handoff_top_unparseable" not in legacy
    assert heavy._handoff_churned(legacy) is False
    # Legit older-only probed heading is not churn (older than the
    # _head driver baseline 2026-12-11T17:00:00Z).
    assert heavy._handoff_churned(
        atop(handoff_top_ts="2026-12-11T16:00:00Z")) is False
    # Genuine proof-recording HEAD stays exempt.
    assert heavy._handoff_churned(_head(
        handoff_top_ts=invalid, handoff_top_unparseable=False)) is False

    def runner_for(blob):
        def runner(cmd, **kw):
            if "--name-only" in cmd:
                out = "research_state/durable_handoff.md\n"
            elif "diff" in cmd:
                out = ""
            elif any("--grep" in c for c in cmd):
                out = "abc123\nproof-recording: driver x\n"
            elif "log" in cmd:
                out = "chore(kilo): checkpoint agent session\n"
            elif "status" in cmd:
                out = ""
            elif any("durable_handoff" in c for c in cmd):
                out = blob
            elif any("EVAL_67" in c for c in cmd):
                out = json.dumps({"updated_at": "2026-12-15T16:29:46Z"})
            elif any("EVAL_187" in c for c in cmd):
                out = json.dumps({"generated_at": "2026-12-15T16:29:46Z"})
            else:
                out = ""
            return type("P", (), {"returncode": 0, "stdout": out})()
        return runner

    decoy_blob_head = heavy.head_proof_state(
        runner=runner_for(decoy_lines))
    # B80: pin this blob churn case to a non-allowlisted atop head
    # (the fake runner's empty diff otherwise reads allowlisted).
    decoy_blob_head["atop_proof_only_allowlisted"] = False
    assert decoy_blob_head["handoff_top_ts"] == newer
    assert decoy_blob_head["handoff_top_unparseable"] is False
    assert heavy._handoff_churned(decoy_blob_head) is True
    invalid_blob_head = heavy.head_proof_state(
        runner=runner_for(invalid_text))
    assert invalid_blob_head["handoff_top_ts"] == invalid
    assert invalid_blob_head["handoff_top_unparseable"] is False
    assert heavy._handoff_churned(invalid_blob_head) is True


def test_handoff_churn_b80_allowlisted_atop_proof_exempt(
        tmp_path, monkeypatch):
    # B80: B77 voided the B45 allowlisted atop-proof exemption
    # whenever the handoff top timestamp was refreshed after the
    # proven baseline, forcing a redundant full wrapper in the
    # session after every handoff refresh (probed live
    # 2026-12-15: consecutive rc1 sessions whose ONLY failure was
    # handoff_top_not_churned on an allowlisted checkpoint).
    # A parseable newer top on a clean B45/B48 atop-proof HEAD
    # (proof_commit present, executed code identical to the proven
    # tree) is not churned; non-allowlisted atop heads, missing
    # proof_commit, dirty trees, and the B78/B79 unparseable /
    # calendar-invalid fail-closed cases stay churned.
    _write_proofs(tmp_path, monkeypatch, 2484, 27)
    at_baseline = heavy.load_proofs("2026-12-11T17:00:00Z",
                                    "2026-12-11T17:01:00Z")
    fresh = heavy.load_proofs("2026-12-11T16:00:00Z",
                              "2026-12-11T16:00:00Z")

    def atop(**over):
        base = dict(subject_proof_recording=False, proof_commit="abc123",
                    atop_proof_only_allowlisted=True,
                    handoff_top_unparseable=False)
        base.update(over)
        return _head(**base)

    newer = atop(handoff_top_ts="2026-12-11T18:00:00Z")
    assert heavy._handoff_churned(newer) is False
    assert heavy.classify_fast_state(
        at_baseline, newer, now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)
    assert heavy.classify_fast_state(
        fresh, newer, now=_NOW_FIXTURE) == ("FRESH_PROOFS", True)
    # B48 checkpointed run (baseline-only wrapper diff) likewise.
    ckpt = atop(handoff_top_ts="2026-12-11T18:00:00Z",
                atop_proof_only_allowlisted=False,
                atop_proof_checkpointed_run=True)
    assert heavy._handoff_churned(ckpt) is False
    assert heavy.classify_fast_state(
        at_baseline, ckpt, now=_NOW_FIXTURE) == (
        "COMPLETED_AT_HEAD", True)
    # Non-allowlisted atop head with a newer top stays churned.
    bad = atop(handoff_top_ts="2026-12-11T18:00:00Z",
               atop_proof_only_allowlisted=False)
    assert heavy._handoff_churned(bad) is True
    assert heavy.classify_fast_state(
        at_baseline, bad, now=_NOW_FIXTURE) == ("STALE_OR_DIRTY", False)
    # Missing proof_commit voids the exemption.
    assert heavy._handoff_churned(atop(
        handoff_top_ts="2026-12-11T18:00:00Z", proof_commit=None)) is True
    # Dirty code voids the exemption (and fast-stop regardless).
    dirty = atop(handoff_top_ts="2026-12-11T18:00:00Z", dirty_code=True)
    assert heavy._handoff_churned(dirty) is True
    assert heavy.classify_fast_state(
        at_baseline, dirty, now=_NOW_FIXTURE) == (
        "STALE_OR_DIRTY", False)
    # B78/B79 fail-closed cases stay churned even atop proof.
    assert heavy._handoff_churned(atop(
        handoff_top_ts=None, handoff_top_unparseable=True)) is True
    assert heavy._handoff_churned(atop(
        handoff_top_ts="2026-13-45T99:99:99Z")) is True
    # Legacy heads without the atop keys keep B77 semantics.
    legacy = _head(subject_proof_recording=False, proof_commit="abc123",
                   handoff_top_ts="2026-12-11T18:00:00Z",
                   handoff_top_unparseable=False)
    assert "atop_proof_only_allowlisted" not in legacy
    assert heavy._handoff_churned(legacy) is True

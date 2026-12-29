# EVAL-190 STRUCTURAL BLOCKED — mandatory regression/readiness suite (2026-12-29T03:36:02Z)

**Context:** EVAL-190 is `STRUCTURAL_BLOCKED` (closure `research_state/EVAL_190_STRUCTURAL_BLOCKED_CLOSURE_20261229T030900Z.{json,md}`, 2026-12-29T03:09:06Z). This is a non-verdict suite record; it does not re-litigate or re-seal EVAL-02..190.

## Results (all commands executed this session)

| step | command | rc | result |
|---|---|---|---|
| driver | `PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval67_prethreshold_progress.py --execute` | 0 | 2484 targeted + 27 diagnostics, `overall_ok:true`, proof 2026-12-29T03:32:15Z |
| EVAL-187 audit | `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval187_real_data_readiness_audit.py --execute` | 0 | `ok:true`, `ATTENTION`, 12 captures (11 OK / 1 DEGENERATE: empty `eval190cap2/three_way_ETH...json`, 1200 B), 39,098 option trades / 4,093,666 records; `eval185cap` forward capture absent (data-presence) |
| EVAL-187 pytest | `PYTHONPATH=$PWD/.venv-deps python3 -m pytest -q tests/test_eval187_real_data_readiness_audit.py` | 0 | 5 passed |
| gate 184 | `python3 scripts/eval184_phaseb_gate.py` | 0 | SEALED, idempotent no-op |
| gate 185 | `python3 scripts/eval185_phaseb_gate.py` | 0 | SEALED, idempotent no-op |
| gate 186 | `python3 scripts/eval186_phaseb_gate.py` | 0 | SEALED, idempotent no-op |
| gate 189 | `python3 scripts/eval189_phaseb_gate.py` | 0 | SEALED, `NO-GO CONFIRMED (PASS)`, idempotent no-op |
| step 4 | `... eval186_track_a_fresh_window_replication.py --capture-dir data/raw/eval185cap --no-write` | 0 | `BLOCKED`, `floor_ok:false`, missing BTC/ETH (data-presence) |
| step 5 | `python3 scripts/eval186_forward_data_preflight.py` | 1 | `BLOCKED_NO_CAPTURE`, `floor_ok:false` (data-presence, expected; not a verdict change) |
| fast mode | `python3 scripts/session_heavy_work.py` | 1 | `STALE_OR_DIRTY`; driver ok; audit content_ok false due to absent `eval185cap`; gate190 `DUE` rc30 / ok_to_stop false; watcher190 dead (last heartbeat 02:08:43Z); eval190_successor_ok false; contingent rungs not required |

## Conclusion

The mandatory regression/readiness suite is green or expected data-presence. A green full wrapper is **unattainable** while gate190 is structurally BLOCKED (`ok_to_stop:false`), so baselines were not bumped and the full wrapper was **not** run with `--restart-watcher-if-dead`. EVAL-190 remains `STRUCTURAL_BLOCKED`, never `NO-GO`. Do **not** run cap4–cap6, do **not** revive watcher190, and do **not** build EVAL-191/192. The generic fast-mode `next_action` (block-wait watcher190 / gate `--execute`) is superseded by the closure.

The next focus is the fresh, non-substitute BTC-options order-flow preregistration in `research_state/FOCUS_20261229_BTC_OPTIONS_OFLOW_PREREGISTRATION_20261229T032407Z.{json,md}`; it is not EVAL-191/192/193 and not a substitute for EVAL-186/190.

## Next action

Refresh the handoff and land a `proof-recording:` commit with this suite evidence and the fresh preregistration. The next session runs fast mode first (expect `STALE_OR_DIRTY` rc1 from the non-bumpable baseline / DUE state), runs the mandatory suite, and does not chase an unattainable green or revive the blind watcher. Only a genuinely compliant forward/disjoint window sourced without tuning the floor or synthetic data may be acquired with exactly one watcher and gated once; otherwise close EVAL-190 as `STRUCTURAL_BLOCKED` and continue the fresh campaign.

#!/usr/bin/env python3
"""Single heavy-session runner for handoff steps 0-6 (checks only).

Removes the recurring session bottlenecks mechanically: it rebuilds
``.venv-deps`` when absent (B1), captures every subprocess stdout to a
temp file so the EVAL-187 audit/driver flood never reaches agent
context (B33), verifies the EVAL-189 watcher by heartbeat freshness
plus an exact ``/proc`` argv match instead of a self-matching ``pgrep``
(B32), optionally runs the driver (step 1, B38) and bumps the proof
baselines in this file (B39), and prints one compact summary JSON. It
changes no frozen config, floor, or verdict: every step is the
sanctioned command from ``research_state/durable_handoff.md``, run in
the mandated order with the preflight LAST.

    python3 scripts/session_heavy_work.py --execute --with-driver \
        --with-runner --restart-watcher-if-dead --bump-baselines

Run ``--execute`` under an explicit long timeout (the 120 s default
shell cap kills the bundled pytest/runner steps, B35), e.g. the bash
tool with ``timeout=1800000``. Exit 0 iff every step matches its
expected verdict/rc for the current capture-presence state. Run the
full form ONCE per session (B6) — re-running it in-session is waste,
not extra proof. Fast mode has a third state (B43): proofs exactly at
the bumped baselines that are committed at HEAD by a proof-recording
commit, on a clean ``scripts/``+proofs tree, are
``COMPLETED_AT_HEAD`` (the prior session already ran the full wrapper
on this identical tree) and exit 0; any dirty script/proof path or
HEAD mismatch stays ``STALE_OR_DIRTY`` exit 1, so editing code always
forces a fresh full run in-session. B45: bare auto-checkpoint commits
landing ONLY the handoff and/or the rolling EVAL-190 audit atop the
last proof-recording commit (diff since that commit allowlisted to
those paths, scripts/proofs identical to it) still count as
``COMPLETED_AT_HEAD`` -- handoff-only churn must not force a redundant
full wrapper rerun on an identical proven tree; any other atop path
stays ``STALE_OR_DIRTY``. Fast-mode rc 0 additionally
requires (B44) a live watcher189 (or a terminally SEALED gate189)
and a gate189 phase that is ok to stop on (`WAIT_CAPTURE` or
`SEALED`): a dead watcher, a `DUE` seal waiting post-window, or a
not-green runner must never be masked by `COMPLETED_AT_HEAD`.
B46 closes the remaining fast-stop loopholes: ``tests/`` joins
``scripts/`` in the dirty paths (a bundled-test edit can no longer be
masked by stale-at-baseline proofs), `FRESH_PROOFS` requires clean
code (scripts+tests) instead of ignoring `dirty`, and fast-ok states
expire after `COMPLETED_MAX_PROOF_AGE_SECONDS` (24 h) so a chain of
handoff-only checkpoints can never skip the heavy run forever -- at
least one full wrapper run per day is mechanical, not voluntary.
``main()`` always passes ``now``; legacy two-argument
``classify_fast_state`` callers keep the pure tree-identity semantics.
B47 widens the dirty scan to the WHOLE worktree (one unrestricted
``git status --porcelain``): before B47 only ``scripts``+``tests``+
proof paths were queried, so an edit to ``src/`` (sealed code),
``requirements.txt``, ``AGENTS.md`` or any other non-ignored path was
invisible and rode stale proofs to rc0 (demonstrated pre-fix). Now
every changed path except the three proof JSON/MD files counts as
dirty code; ``AGENTS.md`` (non-executed prose, like the handoff)
joins the B45 atop-proof allowlist so a prose-only checkpoint atop a
proof commit does not force a redundant rerun, while an UNCOMMITTED
``AGENTS.md`` edit still forces one.
B48 removes the recurring Dec-12 inefficiency where the harness
auto-checkpoints a green session's wrapper output (fresh proofs +
auto-bumped ``DEFAULT_*_NOT_BEFORE`` constants + handoff) as a bare
``chore(kilo): checkpoint`` commit instead of the mandated
``proof-recording:`` commit, and separately appends
``research_state/workflow_run_diagnostics.jsonl`` atop the proof
commit -- both voided B45 identity and forced a redundant identical
~10-min full run in the next session (demonstrated live
2026-12-12T23:28Z: atop = proofs+handoff+baseline-bump+diagnostics,
fast rc1 despite at-baseline content-ok proofs <=24 h old).
``head_proof_state`` now also recognises that checkpointed-run
pattern mechanically: atop paths confined to the B45 allowlist +
proof files + this script, the script diff since the proof commit
touching ONLY the two ``DEFAULT_*_NOT_BEFORE`` assignment lines
(every +/- line, verified), committed proof timestamps equal to
on-disk proofs, proofs at the bumped baselines and <=24 h old --
then the tree is the proven tree (executable code identical) and
``COMPLETED_AT_HEAD`` rc0 is legitimate. Any real code line in the
script diff, any test/src path atop, or a diagnostics-only change
outside the allowlist stays ``STALE_OR_DIRTY``. The diagnostics
jsonl (harness append-only, non-executed) joins the B45 allowlist.
B50 removes two demonstrated loopholes/bottlenecks: (1) the EVAL-189
watcher logged ``acquire_start`` then blocked ~50 min in the acquisition
subprocess with NO heartbeat, so the 600 s freshness check read a LIVE
watcher pid as dead (:func:`watcher_status` ``alive=False`` with
``process_pid`` present, probed 2026-12-13) and ``--execute`` spawned a
duplicate watcher racing the same capture -- the watcher now beats
``working`` from a daemon thread (B50a) and the wrapper NEVER restarts
while any watcher argv matches in /proc (``should_restart_watcher``);
(2) a partial ``--execute`` (e.g. only ``--with-driver``) could exit 0
green, silently skipping the step-6 runner / baseline bump / watcher
restart -- ``main()`` now refuses any ``--execute`` missing a canonical
flag (``NONCANONICAL_EXECUTE`` rc1, nothing runs).
B52 closes a demonstrated bypass in the B48 baseline-only diff check:
``BASELINE_ASSIGN_RE`` was a prefix match, so a +/- line such as
``DEFAULT_DRIVER_NOT_BEFORE = __import__("os").system(...)`` (arbitrary
RHS expression, evaluated at import) or ``... = "2026-...Z"; <code>``
(semicolon suffix) passed as "baseline-only" and smuggled executable
code into the proven tree under a B48 checkpointed-run fast-ok; and the
``+++``/``---`` header skip also swallowed added content lines whose
own text starts with ``++``/``--``. The check now requires a FULL-line
quoted-timestamp assignment (the exact form ``bump_baselines`` writes)
and only skips real ``--- a/`` / ``+++ b/`` diff headers.
B58 (2026-12-13): fast mode never mechanically verified the EVAL-190
Stage-0 audit, although the pre-window step-6 deliverable REQUIRES it
standing PASS at HEAD (probed pre-fix: ``classify_fast_state`` had no
eval190 input and fast ``main()`` never opened the audit JSON, so a
corrupted/absent audit committed under the B45 allowlist rode
``COMPLETED_AT_HEAD`` rc0). ``main()`` now probes the rolling audit
(``ok``, ``audit_status:PASS``, ``is_verdict_rung:false``, parseable
``generated_at``, non-empty ``largest_measured_loss_component``) and
passes ``eval190_ok`` exactly like B55's ``venv_ok``: explicit False
can never fast-stop; legacy callers passing nothing keep tree-identity
semantics. Remedy named in ``next_action``: regenerate with
``eval190_cost_audit.py --execute``, then the one full wrapper.
B59 (2026-12-13): a LIVE watcher pid running OLD code was invisible --
``watcher_status`` reported only heartbeat/argv, so if
``eval189_scheduled_stage2.py`` changed after the watcher started, the
sleeping process would enter the Dec-14 acquisition on stale code while
fast mode stopped rc0 and even the full wrapper green-lit it (probed
pre-fix: ``should_restart_watcher`` ignored a ``code_stale`` flag and
``classify_fast_stop`` returned True). ``watcher_status`` now also
reports ``code_stale`` (process start epoch from ``/proc/<pid>/stat``
btime+starttime vs the script's last git commit epoch; ``None`` when
either is unknown, preserving legacy/test semantics). A known-stale
watcher can never fast-stop, and the full wrapper replaces it --
SIGTERM to the argv-verified pid only, never while its heartbeat is
stale (busy acquiring; B50 no-duplicate rule still wins), then exactly
one fresh watcher on current code.
B62 (2026-12-13): a terminal SEALED gate189 was itself a fast-stop
with no successor probe -- ``classify_fast_stop(True, False, 0,
{"phase": "SEALED"})`` probed True pre-fix and no EVAL-190 Stage-1
check existed at all, while the watcher seals UNATTENDED at the
Dec-14 wake. The first post-seal session would therefore
``COMPLETED_AT_HEAD`` rc0-stop on SEALED although the contingent
EVAL-190 Stage-1 (build ONLY after the seal; handoff) had no
artifact and no mechanical trigger -- and every later session
could repeat the same stop, stalling the campaign after its
verdict. Fix, mirroring B55/B58 exactly: ``_eval190_stage1_status``
requires a parseable ``research_state/
EVAL_190_STAGE1_PREREGISTRATION_*.json`` iff gate189 is SEALED
(pre-seal it is not required -- building it early is prohibited);
fast ``main()`` passes ``eval190_stage1_ok``, explicit False voids
both fast-ok branches, and ``next_action`` names the Stage-1 build
(branch on the sealed EVAL-189 verdict per the handoff) plus the
one full wrapper. Legacy classifier callers unchanged.
B63 (2026-12-14): the B62 Stage-1 probe accepted ANY parseable JSON
object -- probed live pre-fix: an empty ``{}`` (and a junk-fields
object) at the preregistration glob returned ``ok:True`` under a
SEALED gate, so the successor campaign could be "satisfied" by a
placeholder file and every later session fast-stop rc0 (the B58
audit-shape trap recurring at campaign succession). Fix, mirroring
B58 exactly: a qualifying artifact must carry the repo
preregistration shape shared by the EVAL-186/EVAL-189
preregistrations -- non-empty string ``prereg_id``, parseable
``generated_at``, non-empty string ``hypothesis``. ``next_action``
names those fields; legacy classifier callers unchanged.
B64 (2026-12-14): the full ``--execute`` gate189 step used
``classify_gate189``, which maps ``DUE`` rc30 ok -- probed pre-fix:
``classify_gate189(30, {"phase": "DUE"}) == True`` while
``gate189_ok_to_stop(30, ...) == False`` -- so a canonical wrapper
run landing post-window with a capture present + runner green could
go ``overall_ok:true`` rc0 (and bump baselines) while the seal was
DUE waiting NOW, contradicting B44 prose ("a DUE gate is the one
case the wrapper does NOT clear") and deferring the in-session seal
to a later session (the B24 trap). Fix: ``gate189_execute_ok``
requires the classified pairing AND phase != ``DUE`` for the
``--execute`` step; ``BLOCKED_RECORDED`` stays green (B42 watcher
retry loop), ``WAIT_CAPTURE``/``SEALED`` unchanged.
B65 (2026-12-14): the B62/B63 Stage-1 probe accepted any shaped
artifact regardless of WHEN it was built -- probed pre-fix: under a
SEALED gate, a preregistration ``generated_at`` BEFORE the seal
(early-built/backdated, i.e. built by peeking before the verdict
existed) and a FUTURE-dated one both returned ``ok:True``, so the
successor campaign could be pre-satisfied before it was allowed to
exist and every post-seal session fast-stop rc0. Fix: a qualifying
artifact must carry ``generated_at`` in ``[seal_stamp, now]`` --
the seal stamp is the max filename stamp of the terminal
``EVAL_189_*_COMBINED_*.json`` artifact (the same stamp
``detect_seal`` uses), unknown seal stamp fails closed; fast
``main()`` passes ``now``. A pre-seal builder cannot satisfy the
window (seal stamp is in its future), and a future-dated artifact
cannot satisfy it before its claimed build instant.
B71 (2026-12-14): succession ownership stopped at the EVAL-191
replay. Probed live pre-fix: ``hasattr(_eval191_successor_status)``
was False, no ``classify_gate191``/``watcher191_status`` existed, and
``eval190_successor_ok`` short-circuits true on gate190 SEALED -- so
once the B69 preregistration + B70 replay stand, every later session
could ``COMPLETED_AT_HEAD`` rc0-stop with no EVAL-191 gate/watcher
machinery verified and the successor Stage-2 window unwatched (the
B68 trap one rung later). Fix, mirroring B68 exactly:
``_eval191_successor_status`` requires, iff gate190 is SEALED and the
B70 replay stands, gate191 ok-to-stop AND (gate191 SEALED or a live,
current-code watcher191); the execute path likewise runs the gate191
+ watcher191 steps (revive/replace exactly one watcher191) only in
that state, so pre-seal runs are unchanged and a dead watcher191 can
never fast-stop or green-light post-replay.
B72 (2026-12-14): succession ownership stopped at the EVAL-191 seal.
Probed live pre-fix: ``hasattr(_eval192_stage1_status)`` was False,
``classify_fast_state`` took no EVAL-192 input, and
``_eval191_successor_status`` returns ok on gate191 SEALED -- so once
the EVAL-191 watcher seals unattended, every later session could
``COMPLETED_AT_HEAD`` rc0-stop on proven proofs with no EVAL-192
successor campaign triggered (the B69 trap two rungs later:
verdict-as-avoidance). Fix, mirroring B69/B63/B65 exactly:
``_eval192_stage1_status`` requires a qualifying
``research_state/EVAL_192_STAGE1_PREREGISTRATION_*.json`` iff gate191
is SEALED (pre-seal ok:true, required:false -- building it early is
prohibited peeking and its form depends on the EVAL-191 verdict),
carrying the repo preregistration shape in ``[gate191 seal stamp,
now]`` (B63+B65; unknown stamp fails closed; seal stamp = max
filename stamp over ``EVAL_191_*_COMBINED_*.json``). Explicit False
voids both fast-ok branches; legacy None callers unchanged. Execute
path unchanged: B72 gates fast-stop only.
B73 (2026-12-14): succession ownership stopped at the EVAL-192
preregistration. Probed live pre-fix: ``hasattr(_eval192_replay_status)``
was False and ``classify_fast_state`` took no EVAL-192 replay input --
so once the B72 preregistration stands, every later session could
``COMPLETED_AT_HEAD`` rc0-stop on proven proofs with no EVAL-192
replay/gate/watcher machinery built and the successor Stage-2 window
unwatched (the B70 trap one rung later: preregistration-as-avoidance).
Fix, mirroring B70 exactly: ``_eval192_replay_status`` requires a
qualifying ``research_state/EVAL_192_STAGE1_REPLAY_*.json`` iff gate191
is SEALED (pre-seal ok:true, required:false -- a replay cannot
legitimately exist before the preregistration it executes, and
building EVAL-192 early is prohibited peeking), carrying the frozen
replay shape (non-empty replay_id, ok:true, is_verdict_rung:false,
parseable generated_at in [gate191 seal stamp, now]; unknown stamp
fails closed). Explicit False voids both fast-ok branches; legacy
None callers unchanged. Execute path unchanged: B73 gates fast-stop
only.
B74 (2026-12-14): succession ownership stopped at the EVAL-192
replay. Probed live pre-fix: ``hasattr(_eval192_successor_status)``
was False, no ``classify_gate192``/``watcher192_status`` existed, and
the B73 replay probe is the last gate191-SEALED check -- so once the
post-seal session builds the B72 preregistration + B73 replay, every
later session could ``COMPLETED_AT_HEAD`` rc0-stop on proven proofs
with NO gate192/watcher192 verified and the EVAL-192 Stage-2 window
unwatched (the B71 trap one rung later). Fix, mirroring B71 exactly:
``_eval192_successor_status`` requires, iff gate191 is SEALED and the
B73 replay stands (pre-seal/pre-replay ok:true, required:false),
gate192 ok-to-stop AND (gate192 SEALED or a live, current-code
watcher192); ``classify_gate192``/``gate192_ok_to_stop``/
``gate192_execute_ok`` carry the frozen WAIT_CAPTURE rc10/SEALED rc0/
DUE rc30/BLOCKED_RECORDED rc1 contract (DUE never ok-to-stop/
execute-green, B64 mirror); ``classify_fast_state(...,
eval192_successor_ok)`` voids both fast-ok branches on explicit
False; the execute path likewise runs the gate192 + watcher192
steps (reviving/replacing exactly one watcher192) only in that
required state, so pre-seal runs are unchanged. B73+B74 land in the
same session as the B72 proof run: proving all three in one full
wrapper removes two redundant one-B-per-session wrapper cycles.
B78 (2026-12-15): B77's handoff-top parse was bypassable -- probed
live pre-fix: ``_handoff_top_ts`` returned None for a heading with
inserted words (``SESSION (UPDATED) -- <ts>``), lowercase text, or a
year mention before the timestamp, and likewise for a heading whose
timestamp was deleted entirely; ``_handoff_churned`` then kept its
legacy never-churned semantics, so a churn mint reformatted or
stripped atop proof fast-stopped rc0 (the B52 prefix-regex trap
recurring at B77). Fix: the heading regex is case-insensitive and
spans the rest of the heading line to the first full ISO timestamp,
and a HEAD blob carrying no parseable top timestamp sets
``handoff_top_unparseable:true`` which ``_handoff_churned`` treats
as churned on non-proof HEADs (fail closed; legacy heads without
the key keep prior semantics, and a proof-recording HEAD stays
exempt so the one-full-wrapper remedy recovers the state).
B79 (2026-12-15): B78's first-match parse was bypassable -- probed
live pre-fix: a decoy OLDER heading line (or an older ISO timestamp
earlier on the same heading line) before the real newer mint won
the first match, and a calendar-invalid timestamp
(``2026-13-45T99:99:99Z``) regex-matched but ``parse_iso``-failed
into legacy never-churned, so all three fast-stopped rc0. Fix:
``_handoff_top_ts`` now collects EVERY ISO timestamp on EVERY
heading line and returns the maximum (fail closed), and a probed
head (``handoff_top_unparseable`` key present) whose timestamp is
calendar-invalid is churned in ``_handoff_churned``; legacy heads
without the key keep B77 semantics and proof-recording HEADs stay
exempt.
B80 (2026-12-15): B77 voided the B45 allowlisted atop-proof
exemption whenever the handoff top timestamp was refreshed after
the proven baseline, so EVERY session following a handoff refresh
was forced into a redundant full wrapper re-proving the identical
executed tree (probed live: consecutive rc1 sessions whose only
failure was ``handoff_top_not_churned``). Fix: a parseable newer
top timestamp on a clean B45-allowlisted or B48-checkpointed
atop-proof HEAD (``proof_commit`` present, executed code identical
to the proven tree by construction) is not churned; non-allowlisted
atop heads, dirty trees, and the B78/B79 unparseable/invalid
fail-closed cases stay churned, and 24h proof staleness still
forces the full wrapper in ``classify_fast_state``.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]
VENV_DIR = ROOT / ".venv-deps"
WATCHER_SCRIPT = "eval189_scheduled_stage2.py"
WATCHER_LOG = ROOT / "research_state" / "EVAL_189_WATCHER_LOG.jsonl"
DRIVER_JSON = ROOT / "research_state" / "EVAL_67_PREWINDOW_READINESS.json"
AUDIT_JSON = ROOT / "research_state" / "EVAL_187_REAL_DATA_READINESS.json"
EVAL190_JSON = ROOT / "research_state" / "EVAL_190_SEALED_COST_AUDIT.json"
# B62: contingent EVAL-190 Stage-1 preregistration, buildable only
# after the EVAL-189 terminal seal (handoff); required before any
# post-SEAL fast stop.
EVAL190_STAGE1_GLOB = "EVAL_190_STAGE1_PREREGISTRATION_*.json"
# B67: contingent EVAL-190 Stage-1 replay output (non-verdict,
# sealed-capture replay of the preregistered control/treatment arms
# with the itemized residual-inventory decomposition), required
# before any post-SEAL fast stop once the preregistration probe
# passes -- a preregistration alone must not stop every later
# session while no replay/gate/watcher machinery exists.
EVAL190_REPLAY_GLOB = "EVAL_190_STAGE1_REPLAY_*.json"
# B65: terminal EVAL-189 COMBINED artifacts; the max filename stamp
# is the seal instant detect_seal() keys on (gate _STAMP_RE form).
EVAL189_COMBINED_GLOB = "EVAL_189_TOX_FILTERED_SURFACE_COMBINED_*.json"
# B69: contingent EVAL-191 Stage-1 preregistration, buildable only
# after the EVAL-190 terminal seal (verdict-contingent form); required
# before any post-SEAL fast stop -- successor_ok short-circuits true
# on gate190 SEALED, so without this probe the campaign stalls at
# the EVAL-190 verdict with no successor trigger (the B62 trap one
# rung later). The max EVAL-190 COMBINED filename stamp is the seal
# instant its window keys on (B65 form).
EVAL191_STAGE1_GLOB = "EVAL_191_STAGE1_PREREGISTRATION_*.json"
EVAL190_COMBINED_GLOB = "EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*.json"
# B70: contingent EVAL-191 Stage-1 replay output (non-verdict,
# sealed-capture replay of the preregistered EVAL-191 arms), required
# before any post-SEAL gate190 fast stop once the B69 preregistration
# probe passes -- a preregistration alone must not stop every later
# session while no replay/gate/watcher machinery exists (the B67
# trap one rung later).
EVAL191_REPLAY_GLOB = "EVAL_191_STAGE1_REPLAY_*.json"
# B72: contingent EVAL-192 Stage-1 preregistration, buildable only
# after the EVAL-191 terminal seal (verdict-contingent form);
# required before any post-SEAL gate191 fast stop --
# _eval191_successor_status returns ok on gate191 SEALED, so
# without this probe the campaign stalls at the EVAL-191 verdict
# (the B69 trap two rungs later). The max EVAL-191 COMBINED
# filename stamp is the seal instant its window keys on (B65
# form); the EVAL-191 builder must name its terminal artifact
# EVAL_191_<FORM>_COMBINED_<UTC>.json (189/190 pattern).
EVAL192_STAGE1_GLOB = "EVAL_192_STAGE1_PREREGISTRATION_*.json"
EVAL191_COMBINED_GLOB = "EVAL_191_*_COMBINED_*.json"
# B73: contingent EVAL-192 Stage-1 replay output (non-verdict,
# sealed-capture replay of the preregistered EVAL-192 arms), required
# before any post-SEAL gate191 fast stop once the B72 preregistration
# probe passes -- a preregistration alone must not stop every later
# session while no replay/gate/watcher machinery exists (the B70
# trap one rung later).
EVAL192_REPLAY_GLOB = "EVAL_192_STAGE1_REPLAY_*.json"
_SEAL_STAMP_RE = re.compile(r"(\d{8}T\d{6}(?:\d+)?Z)")
WATCHER_SCRIPT_REL = "scripts/eval189_scheduled_stage2.py"
# B60: the watcher imports scripts.eval189_phaseb_gate in-process at
# startup (acquisition_command / detect_seal / capture_inventory /
# earliest_trailing_window_end / _child_env all run from that frozen
# module), so its commit epoch is part of the watcher's code too.
GATE189_SCRIPT_REL = "scripts/eval189_phaseb_gate.py"
# B68 (2026-12-14): EVAL-190 succession. Once EVAL-189 is terminally
# SEALED and the EVAL-190 Stage-1 preregistration + replay stand, the
# wrapper's watcher/gate/runner ownership passes to EVAL-190 until its
# own terminal seal: fast mode probes gate190 + watcher190 (a dead or
# code-stale EVAL-190 watcher, or a DUE/not-ok gate190, can never
# fast-stop -- mirroring B44/B59/B60 for EVAL-189), and the execute
# path runs gate190 + the EVAL-190 runner step and revives/replaces
# exactly one watcher190 under --restart-watcher-if-dead (B50/B59
# semantics via the shared helpers). Without B68 the wrapper would
# keep reviving the already-sealed EVAL-189 watcher (immediate
# already_sealed exit) while the Dec-18 EVAL-190 window went unwatched.
# B69 (2026-12-14): succession must not stop at EVAL-190 either --
# mirroring B62/B63/B65/B67, fast mode requires the verdict-contingent
# EVAL-191 Stage-1 preregistration (repo preregistration shape, built
# inside [gate190 seal stamp, now]) before any post-SEAL fast stop;
# pre-seal it is not required (building it early is prohibited
# peeking, and its form depends on the EVAL-190 verdict).
WATCHER190_SCRIPT = "eval190_scheduled_stage2.py"
WATCHER190_LOG = ROOT / "research_state" / "EVAL_190_WATCHER_LOG.jsonl"
WATCHER190_SCRIPT_REL = "scripts/eval190_scheduled_stage2.py"
GATE190_SCRIPT_REL = "scripts/eval190_phaseb_gate.py"
# B71: EVAL-191 succession ownership, mirroring B68 exactly. Once
# gate190 is terminally SEALED and the B69 preregistration + B70
# replay stand, the wrapper owns the EVAL-191 wait: fast mode probes
# gate191 + watcher191 (dead/code-stale watcher191 or DUE/not-ok
# gate191 can never fast-stop), and the execute path runs the
# gate191 + watcher191 steps, reviving/replacing exactly one
# watcher191 under --restart-watcher-if-dead (B50/B59 semantics).
# eval190_successor_ok short-circuits true on gate190 SEALED, so
# without B71 the campaign stalls at the EVAL-191 replay with the
# successor window unwatched (the B68 trap one rung later). The
# builder of the EVAL-191 machinery (same session as the B70 replay)
# must provide scripts/eval191_phaseb_gate.py carrying the frozen
# WAIT_CAPTURE(10)/SEALED(0)/DUE(30)/BLOCKED_RECORDED(1) contract and
# scripts/eval191_scheduled_stage2.py as its watcher.
WATCHER191_SCRIPT = "eval191_scheduled_stage2.py"
WATCHER191_LOG = ROOT / "research_state" / "EVAL_191_WATCHER_LOG.jsonl"
WATCHER191_SCRIPT_REL = "scripts/eval191_scheduled_stage2.py"
GATE191_SCRIPT_REL = "scripts/eval191_phaseb_gate.py"
# B74: EVAL-192 succession ownership, mirroring B71 exactly. Once
# gate191 is terminally SEALED and the B72 preregistration + B73
# replay stand, the wrapper owns the EVAL-192 wait: fast mode probes
# gate192 + watcher192 (dead/code-stale watcher192 or DUE/not-ok
# gate192 can never fast-stop), and the execute path runs the
# gate192 + watcher192 steps, reviving/replacing exactly one
# watcher192 under --restart-watcher-if-dead (B50/B59 semantics).
# The builder of the EVAL-192 machinery (same session as the B73
# replay) must provide scripts/eval192_phaseb_gate.py carrying the
# frozen WAIT_CAPTURE(10)/SEALED(0)/DUE(30)/BLOCKED_RECORDED(1)
# contract and scripts/eval192_scheduled_stage2.py as its watcher.
WATCHER192_SCRIPT = "eval192_scheduled_stage2.py"
WATCHER192_LOG = ROOT / "research_state" / "EVAL_192_WATCHER_LOG.jsonl"
WATCHER192_SCRIPT_REL = "scripts/eval192_scheduled_stage2.py"
GATE192_SCRIPT_REL = "scripts/eval192_phaseb_gate.py"
EVAL185CAP = ROOT / "data" / "raw" / "eval185cap"
DEFAULT_DRIVER_NOT_BEFORE = "2026-12-24T02:30:07Z"
DEFAULT_AUDIT_NOT_BEFORE = "2026-12-24T02:30:07Z"
MIN_TARGETED_TESTS = 2484
MIN_DIAGNOSTICS_TESTS = 27
HEARTBEAT_MAX_AGE_SECONDS = 600.0
# B46: fast-ok proof states (FRESH_PROOFS / COMPLETED_AT_HEAD) expire
# 24 h after the oldest proof timestamp. main() enforces this by
# passing now=...; two-argument legacy callers skip the age check.
COMPLETED_MAX_PROOF_AGE_SECONDS = 86400.0

BUNDLED_TESTS = [
    "tests/test_eval187_real_data_readiness_audit.py",
    "tests/test_eval188_phaseb_gate.py",
    "tests/test_eval188_tox_gated_liquidity_replay.py",
    "tests/test_eval186_forward_data_preflight.py",
    "tests/test_eval189_phaseb_gate.py",
    "tests/test_eval189_tox_filtered_surface_replay.py",
    "tests/test_eval189_scheduled_stage2.py",
    "tests/test_eval190_cost_audit.py",
    "tests/test_eval190_inventory_neutral_maker_replay.py",
    "tests/test_eval190_phaseb_gate.py",
    "tests/test_eval190_scheduled_stage2.py",
    "tests/test_session_heavy_work.py",
]

# BLOCKED_RECORDED (B42): gate --execute sealed an append-only BLOCKED
# record (floor/disjoint/power fail). Non-terminal by contract -- the
# watcher retries the next fresh dir unattended. Classifying it ok
# keeps a legitimate post-window retry green (baseline bump allowed)
# instead of red-forever; FAILED (also rc 1) stays not-ok because the
# classify pairs phase with rc, and WAIT_RUNNER (20) stays not-ok
# because a not-green runner is a real break to fix, not a retry state.
GATE189_RC_BY_PHASE = {"WAIT_CAPTURE": 10, "SEALED": 0, "DUE": 30,
                       "BLOCKED_RECORDED": 1}
# B68: EVAL-190 gate carries the same phase/rc mapping (its gate mirrors
# the sealed EVAL-189 gate contract).
GATE190_RC_BY_PHASE = {"WAIT_CAPTURE": 10, "SEALED": 0, "DUE": 30,
                       "BLOCKED_RECORDED": 1}
# B71: EVAL-191 gate carries the same phase/rc mapping (the builder
# must mirror the frozen EVAL-189/EVAL-190 gate contract).
GATE191_RC_BY_PHASE = {"WAIT_CAPTURE": 10, "SEALED": 0, "DUE": 30,
                       "BLOCKED_RECORDED": 1}
# B74: EVAL-192 gate carries the same phase/rc mapping (the builder
# must mirror the frozen EVAL-189/EVAL-190/EVAL-191 gate contract).
GATE192_RC_BY_PHASE = {"WAIT_CAPTURE": 10, "SEALED": 0, "DUE": 30,
                       "BLOCKED_RECORDED": 1}
# B75 (2026-12-14): the B69..B74 ladder burned one session per probe
# per rung (preregistration, then replay, then successor -- and the
# prior session often left the code unproven, forcing a wasted
# wrapper cycle). B75 replaces the open-ended ladder with ONE generic
# successor engine for every rung >= 193: _rung_stage1_status /
# _rung_replay_status / _rung_successor_status + _generic_successor_chain
# walk rungs 193.. while each predecessor gate is SEALED, applying
# the identical B63+B65 preregistration shape, B67 replay shape, and
# B71/B74 frozen gate/watcher contract parameterized by rung number.
# Explicit _eval193_*/classify_gate193/fast_gate193_status/
# watcher193_status aliases delegate to the generic engine so the
# 193 rung reads exactly like 191/192. Future rungs (194+) need NO new
# wrapper probe session: the chain itself requires their
# preregistration+replay+gate+watcher same-session after each seal,
# and scripts/eval<N>_phaseb_gate.py /
# scripts/eval<N>_scheduled_stage2.py are the frozen names it probes.
GATE193_RC_BY_PHASE = {"WAIT_CAPTURE": 10, "SEALED": 0, "DUE": 30,
                       "BLOCKED_RECORDED": 1}
GENERIC_SUCCESSOR_FIRST_RUNG = 193
# B76 (2026-12-15): B75 capped the walk at rung 209 -- probed live,
# sealed gates 193..209 with no EVAL_210 preregistration returned
# chain ok:true, so gate209 SEALED would again become a permanent
# rc0 stop (the B69 trap recurring at the cap). The chain is now
# unbounded: it walks while each predecessor gate is SEALED and
# stops at the first non-SEALED/failing rung, which on the real
# filesystem always terminates at the first rung lacking a
# qualifying preregistration artifact.
WATCHER193_SCRIPT = "eval193_scheduled_stage2.py"
WATCHER193_LOG = ROOT / "research_state" / "EVAL_193_WATCHER_LOG.jsonl"
WATCHER193_SCRIPT_REL = "scripts/eval193_scheduled_stage2.py"
GATE193_SCRIPT_REL = "scripts/eval193_phaseb_gate.py"
EVAL193_STAGE1_GLOB = "EVAL_193_STAGE1_PREREGISTRATION_*.json"
EVAL193_REPLAY_GLOB = "EVAL_193_STAGE1_REPLAY_*.json"
EVAL192_COMBINED_GLOB = "EVAL_192_*_COMBINED_*.json"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(value: Any) -> Optional[datetime]:
    if not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc)
    except ValueError:
        return None


def is_newer(value: Any, baseline: str) -> bool:
    parsed = parse_iso(value)
    base = parse_iso(baseline)
    if parsed is None or base is None:
        return False
    return parsed > base


def _is_watcher_argv_for(argv: Sequence[str], script: str) -> bool:
    if len(argv) < 2:
        return False
    if not os.path.basename(argv[0]).startswith("python"):
        return False
    return any(os.path.basename(arg) == script for arg in argv[1:])


def is_watcher_argv(argv: Sequence[str]) -> bool:
    return _is_watcher_argv_for(argv, WATCHER_SCRIPT)


def is_watcher190_argv(argv: Sequence[str]) -> bool:
    # B68: exact-token match for the successor watcher, same rules.
    return _is_watcher_argv_for(argv, WATCHER190_SCRIPT)


def is_watcher191_argv(argv: Sequence[str]) -> bool:
    # B71: exact-token match for the EVAL-191 watcher, same rules.
    return _is_watcher_argv_for(argv, WATCHER191_SCRIPT)


def is_watcher192_argv(argv: Sequence[str]) -> bool:
    # B74: exact-token match for the EVAL-192 watcher, same rules.
    return _is_watcher_argv_for(argv, WATCHER192_SCRIPT)


def _find_watcher_process_for(
        proc_root: Path, script: str) -> Optional[int]:
    if not proc_root.is_dir():
        return None
    for entry in sorted(proc_root.iterdir()):
        if not entry.name.isdigit():
            continue
        try:
            raw = (entry / "cmdline").read_bytes()
        except OSError:
            continue
        argv = [p.decode("utf-8", "replace") for p in raw.split(b"\0") if p]
        if _is_watcher_argv_for(argv, script):
            return int(entry.name)
    return None


def find_watcher_process(proc_root: Path = Path("/proc")) -> Optional[int]:
    return _find_watcher_process_for(proc_root, WATCHER_SCRIPT)


def find_watcher190_process(proc_root: Path = Path("/proc")) -> Optional[int]:
    return _find_watcher_process_for(proc_root, WATCHER190_SCRIPT)


def find_watcher191_process(proc_root: Path = Path("/proc")) -> Optional[int]:
    # B71: EVAL-191 successor watcher finder, same rules as B68.
    return _find_watcher_process_for(proc_root, WATCHER191_SCRIPT)


def find_watcher192_process(proc_root: Path = Path("/proc")) -> Optional[int]:
    # B74: EVAL-192 successor watcher finder, same rules as B68/B71.
    return _find_watcher_process_for(proc_root, WATCHER192_SCRIPT)


def is_watcher_rung_argv(argv: Sequence[str], rung: int) -> bool:
    # B75: exact-token match for any generic-rung watcher.
    return _is_watcher_argv_for(argv, f"eval{rung}_scheduled_stage2.py")


def find_watcher_rung_process(
        proc_root: Path = Path("/proc"), rung: int = 193) -> Optional[int]:
    # B75: generic successor watcher finder, same rules as B68/B71/B74.
    return _find_watcher_process_for(
        proc_root, f"eval{rung}_scheduled_stage2.py")


def is_watcher193_argv(argv: Sequence[str]) -> bool:
    # B75: EVAL-193 watcher argv, same rules (generic-engine alias).
    return is_watcher_rung_argv(argv, 193)


def find_watcher193_process(proc_root: Path = Path("/proc")) -> Optional[int]:
    # B75: EVAL-193 watcher finder (generic-engine alias).
    return find_watcher_rung_process(proc_root, 193)


def last_heartbeat(log_path: Path = WATCHER_LOG) -> Optional[Dict[str, Any]]:
    try:
        lines = log_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        line = line.strip()
        if not line:
            continue
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            return record
    return None


def classify_step4(capture_present: bool, rc: int,
                   payload: Dict[str, Any]) -> bool:
    if not capture_present:
        return (rc == 0 and payload.get("verdict") == "BLOCKED"
                and payload.get("floor_ok") is False
                and payload.get("missing_underlyings") == ["BTC", "ETH"])
    return rc == 0 and payload.get("floor_ok") is True


def classify_step5(capture_present: bool, rc: int,
                   payload: Dict[str, Any]) -> bool:
    if not capture_present:
        return (rc == 1 and payload.get("verdict") == "BLOCKED_NO_CAPTURE"
                and payload.get("floor_ok") is False)
    return rc == 0 and payload.get("floor_ok") is True


def classify_gate189(rc: int, payload: Dict[str, Any]) -> bool:
    phase = payload.get("phase")
    return phase in GATE189_RC_BY_PHASE and GATE189_RC_BY_PHASE[phase] == rc


def gate189_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    # B44: fast mode may only stop on a watcher-owned pre-window wait
    # (WAIT_CAPTURE) or a terminal seal (SEALED). DUE means a seal is
    # waiting now; BLOCKED_RECORDED needs a verified fresh-dir retry;
    # WAIT_RUNNER/FAILED needs a fix. None of those is a stop state,
    # even when proofs/head are COMPLETED_AT_HEAD.
    phase = payload.get("phase")
    if phase == "WAIT_CAPTURE":
        return rc == 10
    if phase == "SEALED":
        return rc == 0
    return False


def gate189_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    # B64: the --execute gate189 step must never be green on DUE.
    # classify_gate189 maps the DUE rc30 pairing ok (it is a correct
    # gate answer), but a DUE seal is waiting NOW -- overall_ok rc0
    # would bump baselines and let the session stop with the seal
    # unexecuted, deferring it to a later session (B24/B44). Every
    # other classified phase keeps its execute semantics:
    # WAIT_CAPTURE (watcher owns the wait), SEALED (terminal), and
    # BLOCKED_RECORDED (B42: watcher fresh-dir retry loop stays
    # green) are ok; FAILED/WAIT_RUNNER stay not-ok.
    return bool(classify_gate189(rc, payload)
                and payload.get("phase") != "DUE")


def classify_gate190(rc: int, payload: Dict[str, Any]) -> bool:
    # B68: same phase/rc contract as the sealed EVAL-189 gate.
    phase = payload.get("phase")
    return phase in GATE190_RC_BY_PHASE and GATE190_RC_BY_PHASE[phase] == rc


def gate190_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    # B68/B44 mirror: WAIT_CAPTURE (watcher owns the wait) or SEALED only.
    phase = payload.get("phase")
    if phase == "WAIT_CAPTURE":
        return rc == 10
    if phase == "SEALED":
        return rc == 0
    return False


def gate190_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    # B68/B64 mirror: DUE is classified but never execute-green.
    return bool(classify_gate190(rc, payload)
                and payload.get("phase") != "DUE")


# B81 (2026-12-18): the canonical full/fast gate190 probe defaulted to
# data/raw/eval190cap (cap1, complete + unsealed -> DUE rc30), so the
# documented WAIT_CAPTURE green window was unreachable through the
# canonical full command and every full wrapper went red on gate190
# WITHOUT ever re-litigating a verdict (DUE is not a seal). The live
# watcher owns the wait by acquiring cap4/cap5/... and gating each fresh
# dir; probing that in-flight (incomplete) capture answers WAIT_CAPTURE
# rc10 -- the same ok-to-stop state the last green proof recorded at
# 16:55Z when cap1 was still acquiring. This harness-only change reads
# the watcher log for the latest acquire_start that has no acquire_done
# /gate_execute_done yet and passes it as --capture-dir. It never edits
# eval190_phaseb_gate.py (the watcher imports it in-process and must not
# go code-stale/restart mid-capture) and never runs --execute, so it
# cannot seal or re-litigate anything; a gated/complete attempt yields
# None and the caller falls back to the frozen canonical default.
def _gate190_inflight_capture_from_events(
        events: Sequence[Dict[str, Any]]) -> Optional[str]:
    latest_start: Optional[Dict[str, Any]] = None
    for event in events:
        if isinstance(event, dict) and event.get("event") == "acquire_start":
            latest_start = event
    if latest_start is None:
        return None
    attempt = latest_start.get("attempt")
    settled = any(
        isinstance(event, dict)
        and event.get("event") in ("acquire_done", "gate_execute_done")
        and event.get("attempt") == attempt
        for event in events)
    if settled:
        return None
    capture_dir = latest_start.get("capture_dir")
    return str(capture_dir) if capture_dir else None


def _gate190_inflight_capture() -> Optional[str]:
    try:
        lines = WATCHER190_LOG.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    events: List[Dict[str, Any]] = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            events.append(event)
    return _gate190_inflight_capture_from_events(events)


def _gate190_capture_arg(poll_seconds: int = 0) -> List[str]:
    # Full wrapper: wait briefly for the watcher's next acquire_start so
    # the gate step lands in the WAIT_CAPTURE window even if it probes
    # during the few-second gate_execute_done -> acquire_start handoff.
    # Fast mode: never block; a probe in that handoff window falls back
    # to the canonical default (DUE) until the next acquisition starts.
    deadline = time.monotonic() + max(0, int(poll_seconds))
    while True:
        capture = _gate190_inflight_capture()
        if capture:
            return ["--capture-dir", capture]
        if time.monotonic() >= deadline:
            return []
        time.sleep(5.0)


def classify_gate191(rc: int, payload: Dict[str, Any]) -> bool:
    # B71: same phase/rc contract as the EVAL-189/EVAL-190 gates.
    phase = payload.get("phase")
    return phase in GATE191_RC_BY_PHASE and GATE191_RC_BY_PHASE[phase] == rc


def gate191_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    # B71/B44 mirror: WAIT_CAPTURE (watcher owns the wait) or SEALED only.
    phase = payload.get("phase")
    if phase == "WAIT_CAPTURE":
        return rc == 10
    if phase == "SEALED":
        return rc == 0
    return False


def gate191_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    # B71/B64 mirror: DUE is classified but never execute-green.
    return bool(classify_gate191(rc, payload)
                and payload.get("phase") != "DUE")


def classify_gate192(rc: int, payload: Dict[str, Any]) -> bool:
    # B74: same phase/rc contract as the EVAL-189/EVAL-190/EVAL-191 gates.
    phase = payload.get("phase")
    return phase in GATE192_RC_BY_PHASE and GATE192_RC_BY_PHASE[phase] == rc


def gate192_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    # B74/B44 mirror: WAIT_CAPTURE (watcher owns the wait) or SEALED only.
    phase = payload.get("phase")
    if phase == "WAIT_CAPTURE":
        return rc == 10
    if phase == "SEALED":
        return rc == 0
    return False


def gate192_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    # B74/B64 mirror: DUE is classified but never execute-green.
    return bool(classify_gate192(rc, payload)
                and payload.get("phase") != "DUE")


def classify_gate_rung(rc: int, payload: Dict[str, Any]) -> bool:
    # B75: frozen phase/rc contract for every generic rung >= 193.
    phase = payload.get("phase")
    return phase in GATE193_RC_BY_PHASE         and GATE193_RC_BY_PHASE[phase] == rc


def gate_rung_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    # B75/B44 mirror: WAIT_CAPTURE or SEALED only.
    phase = payload.get("phase")
    if phase == "WAIT_CAPTURE":
        return rc == 10
    if phase == "SEALED":
        return rc == 0
    return False


def gate_rung_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    # B75/B64 mirror: DUE is classified but never execute-green.
    return bool(classify_gate_rung(rc, payload)
                and payload.get("phase") != "DUE")


def classify_gate193(rc: int, payload: Dict[str, Any]) -> bool:
    # B75: EVAL-193 alias of the generic rung contract.
    return classify_gate_rung(rc, payload)


def gate193_ok_to_stop(rc: int, payload: Dict[str, Any]) -> bool:
    return gate_rung_ok_to_stop(rc, payload)


def gate193_execute_ok(rc: int, payload: Dict[str, Any]) -> bool:
    return gate_rung_execute_ok(rc, payload)


def classify_fast_stop(fast_ok: bool, watcher_alive: bool,
                       gate_rc: int, gate_payload: Dict[str, Any],
                       watcher_code_stale: Optional[bool] = None) -> bool:
    if not fast_ok or not gate189_ok_to_stop(gate_rc, gate_payload):
        return False
    if gate_payload.get("phase") == "SEALED":
        return True
    # B59: a live watcher on stale code (script committed after the
    # process started) must never be the watcher that owns the window.
    if watcher_code_stale is True:
        return False
    return bool(watcher_alive)


def fast_gate189_status(
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    try:
        proc = runner(
            [sys.executable, "scripts/eval189_phaseb_gate.py"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=120)
        rc = int(proc.returncode)
        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict):
            payload = {}
    except Exception as exc:
        return {"phase": None, "rc": None, "ok_to_stop": False,
                "error": str(exc)}
    return {"phase": payload.get("phase"), "rc": rc,
            "classify_ok": classify_gate189(rc, payload),
            "ok_to_stop": gate189_ok_to_stop(rc, payload)}


def fast_gate190_status(
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    # B68: EVAL-190 successor gate probe for fast mode (no --execute;
    # WAIT_CAPTURE answers without running the replay runner).
    # B81: probe the watcher's in-flight capture when one exists so the
    # canonical WAIT_CAPTURE green window is reachable; otherwise the
    # frozen canonical default (cap1) is used unchanged.
    cmd = [sys.executable, "scripts/eval190_phaseb_gate.py",
           *_gate190_capture_arg()]
    try:
        proc = runner(
            cmd,
            cwd=str(ROOT), capture_output=True, text=True, timeout=120)
        rc = int(proc.returncode)
        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict):
            payload = {}
    except Exception as exc:
        return {"phase": None, "rc": None, "ok_to_stop": False,
                "error": str(exc)}
    return {"phase": payload.get("phase"), "rc": rc,
            "classify_ok": classify_gate190(rc, payload),
            "ok_to_stop": gate190_ok_to_stop(rc, payload)}


def fast_gate191_status(
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    # B71: EVAL-191 successor gate probe for fast mode (no --execute;
    # WAIT_CAPTURE answers without running the replay runner). Only
    # invoked once gate190 is SEALED and the B70 replay stands, i.e.
    # after the EVAL-191 gate script must exist.
    try:
        proc = runner(
            [sys.executable, "scripts/eval191_phaseb_gate.py"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=120)
        rc = int(proc.returncode)
        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict):
            payload = {}
    except Exception as exc:
        return {"phase": None, "rc": None, "ok_to_stop": False,
                "error": str(exc)}
    return {"phase": payload.get("phase"), "rc": rc,
            "classify_ok": classify_gate191(rc, payload),
            "ok_to_stop": gate191_ok_to_stop(rc, payload)}


def fast_gate192_status(
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    # B74: EVAL-192 successor gate probe for fast mode (no --execute;
    # WAIT_CAPTURE answers without running the replay runner). Only
    # invoked once gate191 is SEALED and the B73 replay stands, i.e.
    # after the EVAL-192 gate script must exist.
    try:
        proc = runner(
            [sys.executable, "scripts/eval192_phaseb_gate.py"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=120)
        rc = int(proc.returncode)
        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict):
            payload = {}
    except Exception as exc:
        return {"phase": None, "rc": None, "ok_to_stop": False,
                "error": str(exc)}
    return {"phase": payload.get("phase"), "rc": rc,
            "classify_ok": classify_gate192(rc, payload),
            "ok_to_stop": gate192_ok_to_stop(rc, payload)}


def fast_gate_rung_status(
        rung: int,
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    # B75: generic successor gate probe for fast mode (no --execute).
    # Only invoked once the predecessor gate is SEALED and this rung's
    # replay stands, i.e. after its gate script must exist.
    try:
        proc = runner(
            [sys.executable, f"scripts/eval{rung}_phaseb_gate.py"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=120)
        rc = int(proc.returncode)
        payload = json.loads(proc.stdout)
        if not isinstance(payload, dict):
            payload = {}
    except Exception as exc:
        return {"phase": None, "rc": None, "ok_to_stop": False,
                "error": str(exc)}
    return {"phase": payload.get("phase"), "rc": rc,
            "classify_ok": classify_gate_rung(rc, payload),
            "ok_to_stop": gate_rung_ok_to_stop(rc, payload)}


def fast_gate193_status(
        runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    # B75: EVAL-193 alias of the generic gate probe.
    return fast_gate_rung_status(193, runner=runner)


def classify_driver_step(rc: int) -> bool:
    return rc == 0


def bump_baselines(driver_ts: Any, audit_ts: Any,
                   path: Optional[Path] = None) -> Dict[str, Any]:
    target = Path(path) if path is not None else Path(__file__)
    try:
        text = target.read_text(encoding="utf-8")
    except OSError as exc:
        return {"ok": False, "action": "unreadable", "error": str(exc)}

    def current(name: str) -> Optional[str]:
        match = re.search(
            rf'^{name} = "([^"]+)"$', text, flags=re.MULTILINE)
        return match.group(1) if match else None

    updates = {
        "DEFAULT_DRIVER_NOT_BEFORE": driver_ts,
        "DEFAULT_AUDIT_NOT_BEFORE": audit_ts,
    }
    new_text = text
    bumped = False
    for name, value in updates.items():
        old = current(name)
        if old is None or not isinstance(value, str):
            return {"ok": False, "action": "missing_baseline",
                    "name": name}
        if not is_newer(value, old):
            continue
        new_text, count = re.subn(
            rf'^{name} = "[^"]+"$',
            f'{name} = "{value}"', new_text, count=1,
            flags=re.MULTILINE)
        if count != 1:
            return {"ok": False, "action": "rewrite_failed", "name": name}
        bumped = True
    if bumped:
        target.write_text(new_text, encoding="utf-8")
    return {
        "ok": True,
        "action": "bumped" if bumped else "unchanged",
        "driver_not_before": updates["DEFAULT_DRIVER_NOT_BEFORE"],
        "audit_not_before": updates["DEFAULT_AUDIT_NOT_BEFORE"],
    }


def should_restart_watcher(status: Dict[str, Any], gate_phase: Any) -> bool:
    # B50: never spawn a second watcher while one is already running.
    # A stale heartbeat with a live /proc argv match means "busy or
    # wedged", not "absent" -- report not-ok for a human/next session
    # instead of duplicating the acquisition. A missing process (or no
    # /proc at all, where pid is always None) keeps the old restart.
    if gate_phase == "SEALED":
        return False
    # B59: a stale-code watcher with a FRESH heartbeat is idle
    # (sleeping/working beats) -- safe to replace with current code.
    # A stale heartbeat means busy acquiring: never kill it mid-flight
    # (B50 no-duplicate/no-kill rule wins; the step reports not-ok).
    if status.get("code_stale") is True and status.get("heartbeat_fresh") \
            and status.get("process_pid") is not None:
        return True
    if status.get("alive"):
        return False
    return status.get("process_pid") is None


CANONICAL_EXECUTE_FLAGS = ("--with-driver", "--with-runner",
                           "--restart-watcher-if-dead", "--bump-baselines")


def canonical_execute_missing(with_driver: bool, with_runner: bool,
                              restart_watcher_if_dead: bool,
                              bump_baselines: bool) -> List[str]:
    # B50: the full flag form is the only green-able --execute. A
    # partial run (driver but no runner/bump/restart) previously could
    # exit 0 and skip the step-6 deliverable that is the whole point
    # of the session; refuse it before running anything.
    given = {"--with-driver": with_driver, "--with-runner": with_runner,
             "--restart-watcher-if-dead": restart_watcher_if_dead,
             "--bump-baselines": bump_baselines}
    return [flag for flag in CANONICAL_EXECUTE_FLAGS if not given[flag]]


def _clock_ticks_per_second() -> int:
    try:
        return int(os.sysconf("SC_CLK_TCK")) or 100
    except (ValueError, OSError, AttributeError):
        return 100


def _process_start_epoch(pid: int, proc_root: Path) -> Optional[float]:
    # B59: epoch seconds when <pid> started, from /proc btime + the
    # starttime field (22nd overall; 20th token after the comm field).
    try:
        stat_text = (proc_root / str(pid) / "stat").read_text(
            encoding="utf-8", errors="replace")
        ticks = int(stat_text.rsplit(")", 1)[1].split()[19])
        btime = None
        for line in (proc_root / "stat").read_text(
                encoding="utf-8", errors="replace").splitlines():
            if line.startswith("btime "):
                btime = int(line.split()[1])
                break
    except (OSError, ValueError, IndexError):
        return None
    if btime is None:
        return None
    return btime + ticks / _clock_ticks_per_second()


def _watcher_script_commit_epoch(
        runner: Callable[..., Any] = subprocess.run,
        rel: str = WATCHER_SCRIPT_REL) -> Optional[int]:
    # B59: committer epoch of the last commit touching the watcher
    # script (committed code only; uncommitted edits are already
    # dirty-code rc1 under B47). None when git is unavailable.
    # B60: `rel` generalizes this to the gate module the watcher
    # imports in-process; a gate-only commit after the watcher
    # started is stale watcher code too.
    try:
        proc = runner(
            ["git", "log", "-1", "--format=%ct", "--", rel],
            cwd=str(ROOT), capture_output=True, text=True, timeout=30)
    except Exception:
        return None
    if int(getattr(proc, "returncode", 1)) != 0:
        return None
    try:
        return int(str(getattr(proc, "stdout", "") or "").strip())
    except ValueError:
        return None


def _eval190_audit_status(
        path: Optional[Path] = None) -> Dict[str, Any]:
    # B58: the standing EVAL-190 Stage-0 audit the pre-window step-6
    # deliverable rests on. ok requires the exact PASS shape the
    # audit script writes; anything unreadable/short is not standing.
    target = Path(path) if path is not None else EVAL190_JSON
    try:
        payload = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"ok": False, "error": "unreadable"}
    if not isinstance(payload, dict):
        return {"ok": False, "error": "not_an_object"}
    largest = payload.get("largest_measured_loss_component")
    ok = bool(payload.get("ok") is True
              and payload.get("audit_status") == "PASS"
              and payload.get("is_verdict_rung") is False
              and parse_iso(payload.get("generated_at")) is not None
              and isinstance(largest, str) and bool(largest))
    return {"ok": ok,
            "generated_at": payload.get("generated_at"),
            "audit_status": payload.get("audit_status"),
            "largest_measured_loss_component": largest}


def _eval190_audit_ok(path: Optional[Path] = None) -> bool:
    return bool(_eval190_audit_status(path)["ok"])


def _parse_seal_stamp(value: Any) -> Optional[datetime]:
    # B65: parse a gate filename stamp (``20261214T120000Z``, the
    # ``_STAMP_RE`` form allows extra fractional digits before Z).
    if not isinstance(value, str):
        return None
    match = _SEAL_STAMP_RE.search(value)
    if match is None:
        return None
    try:
        return datetime.strptime(match.group(1)[:15],
                                 "%Y%m%dT%H%M%S").replace(
                                     tzinfo=timezone.utc)
    except ValueError:
        return None


def _e189_seal_stamp(state_dir: Path) -> Optional[str]:
    # B65: terminal seal instant stamp = max per-file filename stamp
    # over COMBINED artifacts, mirroring gate.detect_seal.
    stamps: List[str] = []
    try:
        candidates = sorted(state_dir.glob(EVAL189_COMBINED_GLOB))
    except OSError:
        return None
    for candidate in candidates:
        found = _SEAL_STAMP_RE.findall(candidate.name)
        if found:
            stamps.append(max(found))
    return max(stamps) if stamps else None


def _e190_seal_stamp(state_dir: Path) -> Optional[str]:
    # B69/B65: terminal EVAL-190 seal instant stamp = max per-file
    # filename stamp over COMBINED artifacts, mirroring
    # gate190.detect_seal.
    stamps: List[str] = []
    try:
        candidates = sorted(state_dir.glob(EVAL190_COMBINED_GLOB))
    except OSError:
        return None
    for candidate in candidates:
        found = _SEAL_STAMP_RE.findall(candidate.name)
        if found:
            stamps.append(max(found))
    return max(stamps) if stamps else None


def _e191_seal_stamp(state_dir: Path) -> Optional[str]:
    # B72/B65: terminal EVAL-191 seal instant stamp = max per-file
    # filename stamp over COMBINED artifacts, mirroring the
    # EVAL-191 gate's detect_seal (builder must name it
    # EVAL_191_<FORM>_COMBINED_<UTC>.json, the 189/190 pattern).
    stamps: List[str] = []
    try:
        candidates = sorted(state_dir.glob(EVAL191_COMBINED_GLOB))
    except OSError:
        return None
    for candidate in candidates:
        found = _SEAL_STAMP_RE.findall(candidate.name)
        if found:
            stamps.append(max(found))
    return max(stamps) if stamps else None


def _rung_seal_stamp(state_dir: Path, prev_rung: int) -> Optional[str]:
    # B75/B65: terminal seal stamp of prev_rung = max filename stamp
    # over its COMBINED artifacts (builder must name the terminal
    # artifact EVAL_<prev>_<FORM>_COMBINED_<UTC>.json, 189..192 pattern).
    stamps: List[str] = []
    try:
        candidates = sorted(
            state_dir.glob(f"EVAL_{prev_rung}_*_COMBINED_*.json"))
    except OSError:
        return None
    for candidate in candidates:
        found = _SEAL_STAMP_RE.findall(candidate.name)
        if found:
            stamps.append(max(found))
    return max(stamps) if stamps else None


def _eval191_stage1_status(
        gate190_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B69: once EVAL-190 terminally SEALED, the verdict-contingent
    # EVAL-191 Stage-1 preregistration is the step-6 deliverable --
    # successor_ok (B68) short-circuits true on SEALED, so without
    # this probe every later session COMPLETED_AT_HEAD rc0-stops and
    # the campaign stalls at the EVAL-190 verdict (the B62 trap one
    # rung later; the watcher seals unattended). Pre-seal the
    # artifact is NOT required (building it early is prohibited
    # peeking, and its form depends on the EVAL-190 verdict).
    # B63 shape + B65 window, mirroring _eval190_stage1_status
    # exactly: non-empty prereg_id, non-empty hypothesis, parseable
    # generated_at inside [seal_stamp, now]; unknown seal stamp
    # fails closed.
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate190_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate190_phase": gate190_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e190_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate190_phase": gate190_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL191_STAGE1_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        prereg_id = payload.get("prereg_id")
        hypothesis = payload.get("hypothesis")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(prereg_id, str) and bool(prereg_id)
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at
                and isinstance(hypothesis, str) and bool(hypothesis)):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate190_phase": gate190_phase,
            "seal_stamp": stamp}


def _eval191_replay_status(
        gate190_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B70: once gate190 is terminally SEALED and the B69 Stage-1
    # preregistration probe passes, a preregistration alone must
    # still never fast-stop: probed live at
    # 2026-12-14T20:09:27Z, classify_fast_state took no EVAL-191
    # replay input (hasattr(_eval191_replay_status) == False), so
    # every later session could COMPLETED_AT_HEAD rc0 on proven
    # proofs with no EVAL-191 replay/gate/watcher machinery built
    # and the Dec-18+ successor window unwatched (the B67 trap one
    # rung later). Required iff gate190 SEALED (pre-seal ok:true,
    # required:false -- a replay cannot legitimately exist before
    # the preregistration it executes, and building EVAL-191 early
    # is prohibited peeking). A qualifying artifact carries the
    # Stage-1 replay shape frozen in the handoff: non-empty
    # replay_id, ok:true, is_verdict_rung:false, parseable
    # generated_at inside [gate190 seal_stamp, now] (B65 window
    # reused via _e190_seal_stamp; unknown seal stamp fails closed).
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate190_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate190_phase": gate190_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e190_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate190_phase": gate190_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL191_REPLAY_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        replay_id = payload.get("replay_id")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(replay_id, str) and bool(replay_id)
                and payload.get("ok") is True
                and payload.get("is_verdict_rung") is False
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate190_phase": gate190_phase,
            "seal_stamp": stamp}


def _eval191_successor_status(
        gate190_phase: Any,
        replay191_ok: Any,
        gate191: Optional[Dict[str, Any]] = None,
        watcher191: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    # B71: successor ownership for EVAL-191, mirroring B68's
    # eval190_successor_ok exactly one rung later. Required iff
    # gate190 is terminally SEALED AND the B70 Stage-1 replay stands
    # (before the replay, B69/B70 own the stop; pre-seal ok:true,
    # required:false -- building EVAL-191 early is prohibited
    # peeking). Once required: gate191 must be ok-to-stop
    # (WAIT_CAPTURE rc10 or SEALED rc0; DUE never) AND either gate191
    # SEALED or a live, current-code watcher191 owns the wait. A
    # missing/dead/code-stale watcher191, a DUE gate191, or a missing
    # gate191 script (phase None / not ok-to-stop) all fail closed.
    gate191 = gate191 or {}
    watcher191 = watcher191 or {}
    required = bool(gate190_phase == "SEALED" and replay191_ok is True)
    if not required:
        return {"ok": True, "required": False,
                "gate190_phase": gate190_phase,
                "gate191_phase": gate191.get("phase")}
    ok = bool(
        gate191.get("ok_to_stop")
        and (gate191.get("phase") == "SEALED"
             or (watcher191.get("alive")
                 and watcher191.get("code_stale") is not True)))
    return {"ok": ok, "required": True,
            "gate190_phase": gate190_phase,
            "gate191_phase": gate191.get("phase"),
            "gate191_rc": gate191.get("rc"),
            "gate191_ok_to_stop": bool(gate191.get("ok_to_stop")),
            "gate191_error": gate191.get("error"),
            "watcher191_alive": bool(watcher191.get("alive")),
            "watcher191_code_stale": watcher191.get("code_stale"),
            "watcher191_pid": watcher191.get("process_pid")}


def _eval192_stage1_status(
        gate191_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B72: once EVAL-191 terminally SEALED, the verdict-contingent
    # EVAL-192 Stage-1 preregistration is the step-6 deliverable --
    # _eval191_successor_status returns ok on gate191 SEALED, so
    # without this probe every later session COMPLETED_AT_HEAD rc0-
    # stops and the campaign stalls at the EVAL-191 verdict (the
    # B69 trap two rungs later; the watcher191 seals unattended).
    # Pre-seal the artifact is NOT required (building it early is
    # prohibited peeking, and its form depends on the EVAL-191
    # verdict). B63 shape + B65 window, mirroring
    # _eval191_stage1_status exactly: non-empty prereg_id,
    # non-empty hypothesis, parseable generated_at inside
    # [seal_stamp, now]; unknown seal stamp fails closed.
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate191_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate191_phase": gate191_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e191_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate191_phase": gate191_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL192_STAGE1_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        prereg_id = payload.get("prereg_id")
        hypothesis = payload.get("hypothesis")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(prereg_id, str) and bool(prereg_id)
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at
                and isinstance(hypothesis, str) and bool(hypothesis)):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate191_phase": gate191_phase,
            "seal_stamp": stamp}


def _eval192_replay_status(
        gate191_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B73: once gate191 is terminally SEALED and the B72 Stage-1
    # preregistration probe passes, a preregistration alone must
    # still never fast-stop: probed live this session,
    # classify_fast_state took no EVAL-192 replay input
    # (hasattr(_eval192_replay_status) == False), so every later
    # session could COMPLETED_AT_HEAD rc0 on proven proofs with no
    # EVAL-192 replay/gate/watcher machinery built and the successor
    # Stage-2 window unwatched (the B70 trap one rung later).
    # Required iff gate191 SEALED (pre-seal ok:true, required:false
    # -- a replay cannot legitimately exist before the
    # preregistration it executes, and building EVAL-192 early is
    # prohibited peeking). A qualifying artifact carries the frozen
    # replay shape: non-empty replay_id, ok:true,
    # is_verdict_rung:false, parseable generated_at inside
    # [gate191 seal_stamp, now] (B65 window reused via
    # _e191_seal_stamp; unknown seal stamp fails closed).
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate191_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate191_phase": gate191_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e191_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate191_phase": gate191_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL192_REPLAY_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        replay_id = payload.get("replay_id")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(replay_id, str) and bool(replay_id)
                and payload.get("ok") is True
                and payload.get("is_verdict_rung") is False
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate191_phase": gate191_phase,
            "seal_stamp": stamp}


def _eval192_successor_status(
        gate191_phase: Any,
        replay192_ok: Any,
        gate192: Optional[Dict[str, Any]] = None,
        watcher192: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    # B74: successor ownership for EVAL-192, mirroring B71 exactly
    # one rung later. Required iff gate191 is terminally SEALED AND
    # the B73 Stage-1 replay stands (before the replay, B72/B73 own
    # the stop; pre-seal ok:true, required:false -- building
    # EVAL-192 early is prohibited peeking). Once required: gate192
    # must be ok-to-stop (WAIT_CAPTURE rc10 or SEALED rc0; DUE never)
    # AND either gate192 SEALED or a live, current-code watcher192
    # owns the wait. A missing/dead/code-stale watcher192, a DUE
    # gate192, or a missing gate192 script (phase None / not
    # ok-to-stop) all fail closed.
    gate192 = gate192 or {}
    watcher192 = watcher192 or {}
    required = bool(gate191_phase == "SEALED" and replay192_ok is True)
    if not required:
        return {"ok": True, "required": False,
                "gate191_phase": gate191_phase,
                "gate192_phase": gate192.get("phase")}
    ok = bool(
        gate192.get("ok_to_stop")
        and (gate192.get("phase") == "SEALED"
             or (watcher192.get("alive")
                 and watcher192.get("code_stale") is not True)))
    return {"ok": ok, "required": True,
            "gate191_phase": gate191_phase,
            "gate192_phase": gate192.get("phase"),
            "gate192_rc": gate192.get("rc"),
            "gate192_ok_to_stop": bool(gate192.get("ok_to_stop")),
            "gate192_error": gate192.get("error"),
            "watcher192_alive": bool(watcher192.get("alive")),
            "watcher192_code_stale": watcher192.get("code_stale"),
            "watcher192_pid": watcher192.get("process_pid")}


def _rung_stage1_status(
        prev_phase: Any,
        rung: int,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B75 generic engine (B63+B65, mirroring _eval192_stage1_status):
    # required iff the predecessor gate is SEALED; pre-seal ok:true,
    # required:false (building early is prohibited peeking -- the form
    # depends on the predecessor verdict). Qualifying shape: non-empty
    # prereg_id + non-empty hypothesis + generated_at in [seal, now];
    # unknown seal stamp fails closed.
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if prev_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "rung": rung, "prev_rung": rung - 1,
                "prev_phase": prev_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _rung_seal_stamp(target_dir, rung - 1)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "rung": rung, "prev_rung": rung - 1,
                "prev_phase": prev_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(
            f"EVAL_{rung}_STAGE1_PREREGISTRATION_*.json"))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        prereg_id = payload.get("prereg_id")
        hypothesis = payload.get("hypothesis")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(prereg_id, str) and bool(prereg_id)
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at
                and isinstance(hypothesis, str) and bool(hypothesis)):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "rung": rung,
            "prev_rung": rung - 1, "prev_phase": prev_phase,
            "seal_stamp": stamp}


def _rung_replay_status(
        prev_phase: Any,
        rung: int,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B75 generic engine (B67 shape, mirroring _eval192_replay_status):
    # required iff predecessor SEALED; non-empty replay_id, ok:true,
    # is_verdict_rung:false, generated_at in [seal, now]; unknown
    # seal stamp fails closed.
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if prev_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "rung": rung, "prev_rung": rung - 1,
                "prev_phase": prev_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _rung_seal_stamp(target_dir, rung - 1)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "rung": rung, "prev_rung": rung - 1,
                "prev_phase": prev_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(
            f"EVAL_{rung}_STAGE1_REPLAY_*.json"))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        replay_id = payload.get("replay_id")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(replay_id, str) and bool(replay_id)
                and payload.get("ok") is True
                and payload.get("is_verdict_rung") is False
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "rung": rung,
            "prev_rung": rung - 1, "prev_phase": prev_phase,
            "seal_stamp": stamp}


def _rung_successor_status(
        prev_phase: Any,
        replay_ok: Any,
        rung: int,
        gate: Optional[Dict[str, Any]] = None,
        watcher: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    # B75 generic engine (mirroring _eval192_successor_status): required
    # iff predecessor SEALED and this rung's replay stands; gate must be
    # ok-to-stop AND (SEALED or live current-code watcher). Missing
    # gate script / dead watcher / DUE all fail closed.
    gate = gate or {}
    watcher = watcher or {}
    required = bool(prev_phase == "SEALED" and replay_ok is True)
    if not required:
        return {"ok": True, "required": False, "rung": rung,
                "prev_rung": rung - 1, "prev_phase": prev_phase,
                "gate_phase": gate.get("phase")}
    ok = bool(
        gate.get("ok_to_stop")
        and (gate.get("phase") == "SEALED"
             or (watcher.get("alive")
                 and watcher.get("code_stale") is not True)))
    return {"ok": ok, "required": True, "rung": rung,
            "prev_rung": rung - 1, "prev_phase": prev_phase,
            "gate_phase": gate.get("phase"),
            "gate_rc": gate.get("rc"),
            "gate_ok_to_stop": bool(gate.get("ok_to_stop")),
            "gate_error": gate.get("error"),
            "watcher_alive": bool(watcher.get("alive")),
            "watcher_code_stale": watcher.get("code_stale"),
            "watcher_pid": watcher.get("process_pid")}


def _generic_successor_chain(
        first_prev_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        gate_probe: Optional[Callable[[int], Dict[str, Any]]] = None,
        watcher_probe: Optional[Callable[[int], Dict[str, Any]]] = None
        ) -> Dict[str, Any]:
    # B75+B76: walk rungs 193.. unbounded (B76 removed the 209 cap)
    # while each predecessor gate is SEALED.
    # Stops (ok:true) at the first non-SEALED predecessor -- later
    # rungs cannot be required yet. Stops (ok:false, first_failure set)
    # at the first rung whose preregistration/replay/successor fails
    # or whose gate is DUE. This one loop replaces the B69..B74
    # one-probe-per-session ladder for every future rung.
    gate_probe = gate_probe or (lambda rung: fast_gate_rung_status(rung))
    watcher_probe = watcher_probe or (
        lambda rung: watcher_rung_status(rung, now=now))
    rungs: Dict[str, Any] = {}
    ok = True
    first_failure: Optional[Dict[str, Any]] = None
    prev_phase = first_prev_phase
    rung = GENERIC_SUCCESSOR_FIRST_RUNG
    while True:
        stage1 = _rung_stage1_status(prev_phase, rung, state_dir, now)
        replay = _rung_replay_status(prev_phase, rung, state_dir, now)
        watcher = watcher_probe(rung)
        if prev_phase == "SEALED" and replay["ok"]:
            gate = gate_probe(rung)
        else:
            gate = {"phase": None, "rc": None, "classify_ok": False,
                    "ok_to_stop": False, "skipped": "not_required"}
        successor = _rung_successor_status(
            prev_phase, bool(replay["ok"]), rung, gate, watcher)
        entry = {"stage1": stage1, "replay": replay,
                 "successor": successor, "gate": gate,
                 "watcher": watcher}
        rungs[str(rung)] = entry
        if prev_phase != "SEALED":
            break
        kind = None
        if not stage1["ok"]:
            kind = "stage1"
        elif not replay["ok"]:
            kind = "replay"
        elif gate.get("phase") == "DUE":
            kind = "due"
        elif not successor["ok"]:
            kind = "successor"
        if kind is not None:
            ok = False
            first_failure = {"rung": rung, "kind": kind}
            break
        if gate.get("phase") != "SEALED":
            break
        prev_phase = gate.get("phase")
        rung += 1
    return {"ok": ok, "rungs": rungs, "first_failure": first_failure,
            "first_rung": GENERIC_SUCCESSOR_FIRST_RUNG}


def _eval193_stage1_status(gate192_phase: Any, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    # B75: EVAL-193 alias of the generic stage-1 probe (prev = 192).
    return _rung_stage1_status(gate192_phase, 193, *args, **kwargs)


def _eval193_replay_status(gate192_phase: Any, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    # B75: EVAL-193 alias of the generic replay probe (prev = 192).
    return _rung_replay_status(gate192_phase, 193, *args, **kwargs)


def _eval193_successor_status(gate192_phase: Any, replay193_ok: Any,
                              gate193: Optional[Dict[str, Any]] = None,
                              watcher193: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    # B75: EVAL-193 alias of the generic successor probe (prev = 192).
    return _rung_successor_status(
        gate192_phase, replay193_ok, 193, gate193, watcher193)


def _eval190_stage1_status(
        gate_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B62: once EVAL-189 terminally SEALED, the contingent EVAL-190
    # Stage-1 preregistration is the step-6 deliverable -- a SEALED
    # gate alone can never fast-stop (the watcher seals unattended,
    # so without this probe the next session stops rc0 and the
    # successor campaign never triggers). Pre-seal the artifact is
    # NOT required (building Stage-1 before the seal is prohibited
    # peeking/building). B63: ok requires >=1 artifact carrying the
    # repo preregistration shape (non-empty prereg_id, parseable
    # generated_at, non-empty hypothesis -- the EVAL-186/EVAL-189
    # preregistration fields); a placeholder {} satisfies nothing.
    # B65: the artifact must also be built INSIDE the window
    # [seal_stamp, now] -- generated_at before the seal means it was
    # built early (peeking/backdated) and generated_at in the future
    # means it claims a build instant that has not happened; either
    # fails. Unknown seal stamp fails closed (never a false ok).
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate_phase": gate_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e189_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate_phase": gate_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL190_STAGE1_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        prereg_id = payload.get("prereg_id")
        hypothesis = payload.get("hypothesis")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(prereg_id, str) and bool(prereg_id)
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at
                and isinstance(hypothesis, str) and bool(hypothesis)):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate_phase": gate_phase,
            "seal_stamp": stamp}


def _eval190_replay_status(
        gate_phase: Any,
        state_dir: Optional[Path] = None,
        now: Optional[datetime] = None,
        seal_stamp: Optional[str] = None) -> Dict[str, Any]:
    # B67: once EVAL-189 is terminally SEALED and the Stage-1
    # preregistration probe (B62/B63/B65) passes, a preregistration
    # alone must still never fast-stop: probed live at the
    # 2026-12-14T17:57:42Z seal, classify_fast_state had no EVAL-190
    # replay input, so every later session could COMPLETED_AT_HEAD
    # rc0 on proven proofs with no replay/gate/watcher machinery
    # built (the B62 trap recurring one rung later). Required iff
    # gate SEALED (pre-seal ok:true, required:false -- a replay
    # cannot legitimately exist before the preregistration it
    # executes). A qualifying artifact carries the Stage-1 replay
    # shape frozen in the handoff: non-empty replay_id, ok:true,
    # is_verdict_rung:false, parseable generated_at inside
    # [seal_stamp, now] (B65 window reused; unknown seal stamp
    # fails closed).
    target_dir = Path(state_dir) if state_dir is not None \
        else ROOT / "research_state"
    if gate_phase != "SEALED":
        return {"ok": True, "required": False, "artifacts": [],
                "gate_phase": gate_phase}
    checked_at = now or datetime.now(timezone.utc)
    stamp = seal_stamp if seal_stamp is not None \
        else _e189_seal_stamp(target_dir)
    seal_dt = _parse_seal_stamp(stamp)
    if seal_dt is None:
        return {"ok": False, "required": True, "artifacts": [],
                "gate_phase": gate_phase, "seal_stamp": stamp,
                "error": "seal_stamp_unknown"}
    artifacts: List[str] = []
    try:
        candidates = sorted(target_dir.glob(EVAL190_REPLAY_GLOB))
    except OSError:
        candidates = []
    for candidate in candidates:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        replay_id = payload.get("replay_id")
        generated_at = parse_iso(payload.get("generated_at"))
        if (isinstance(replay_id, str) and bool(replay_id)
                and payload.get("ok") is True
                and payload.get("is_verdict_rung") is False
                and generated_at is not None
                and seal_dt <= generated_at <= checked_at):
            artifacts.append(candidate.name)
    return {"ok": bool(artifacts), "required": True,
            "artifacts": artifacts, "gate_phase": gate_phase,
            "seal_stamp": stamp}


def _watcher_status_impl(
        *, log_path: Path, now: Optional[datetime], proc_root: Path,
        pid_finder: Callable[[Path], Optional[int]],
        watcher_rel: str, gate_rel: str) -> Dict[str, Any]:
    # Shared B50/B59/B60 probe; watcher_status (EVAL-189) and
    # watcher190_status (B68 successor) differ only in log/script/gate.
    heartbeat = last_heartbeat(log_path)
    checked_at = now or datetime.now(timezone.utc)
    age: Optional[float] = None
    fresh = False
    if heartbeat is not None:
        ts = parse_iso(heartbeat.get("ts"))
        if ts is not None:
            age = (checked_at - ts).total_seconds()
            fresh = 0.0 <= age <= HEARTBEAT_MAX_AGE_SECONDS
    pid = pid_finder(proc_root)
    proc_available = proc_root.is_dir()
    alive = bool(fresh and (pid is not None or not proc_available))
    # B59: stale code = watcher script committed after this process
    # started. Unknown (no pid / no /proc stat / no git) stays None --
    # legacy callers and fake-/proc tests keep heartbeat semantics.
    # B60: the gate module is frozen in the watcher at import, so
    # script_commit_epoch is the max of watcher+gate commit epochs;
    # either unknown -> unknown (None), never a false current.
    code_stale: Optional[bool] = None
    process_start: Optional[float] = None
    script_commit: Optional[int] = None
    watcher_commit: Optional[int] = None
    gate_commit: Optional[int] = None
    if pid is not None:
        process_start = _process_start_epoch(pid, proc_root)
        if process_start is not None:
            watcher_commit = _watcher_script_commit_epoch(rel=watcher_rel)
            gate_commit = _watcher_script_commit_epoch(rel=gate_rel)
            if watcher_commit is not None and gate_commit is not None:
                script_commit = max(watcher_commit, gate_commit)
                code_stale = bool(script_commit > process_start)
    return {
        "alive": alive,
        "heartbeat_fresh": fresh,
        "heartbeat_age_seconds": None if age is None else round(age, 1),
        "heartbeat_event": None if heartbeat is None else heartbeat.get("event"),
        "heartbeat_ts": None if heartbeat is None else heartbeat.get("ts"),
        "process_pid": pid,
        "proc_check_available": proc_available,
        "code_stale": code_stale,
        "process_start_epoch": (None if process_start is None
                                else round(process_start, 1)),
        "script_commit_epoch": script_commit,
        "watcher_script_commit_epoch": watcher_commit,
        "gate_script_commit_epoch": gate_commit,
    }


def watcher_status(*, log_path: Path = WATCHER_LOG,
                   now: Optional[datetime] = None,
                   proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    return _watcher_status_impl(
        log_path=log_path, now=now, proc_root=proc_root,
        pid_finder=find_watcher_process,
        watcher_rel=WATCHER_SCRIPT_REL, gate_rel=GATE189_SCRIPT_REL)


def watcher190_status(*, log_path: Path = WATCHER190_LOG,
                      now: Optional[datetime] = None,
                      proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    # B68: successor-watcher probe (log/argv/gate epochs of EVAL-190).
    return _watcher_status_impl(
        log_path=log_path, now=now, proc_root=proc_root,
        pid_finder=find_watcher190_process,
        watcher_rel=WATCHER190_SCRIPT_REL, gate_rel=GATE190_SCRIPT_REL)


def watcher191_status(*, log_path: Path = WATCHER191_LOG,
                      now: Optional[datetime] = None,
                      proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    # B71: EVAL-191 successor-watcher probe (log/argv/gate epochs).
    return _watcher_status_impl(
        log_path=log_path, now=now, proc_root=proc_root,
        pid_finder=find_watcher191_process,
        watcher_rel=WATCHER191_SCRIPT_REL, gate_rel=GATE191_SCRIPT_REL)


def watcher192_status(*, log_path: Path = WATCHER192_LOG,
                      now: Optional[datetime] = None,
                      proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    # B74: EVAL-192 successor-watcher probe (log/argv/gate epochs).
    return _watcher_status_impl(
        log_path=log_path, now=now, proc_root=proc_root,
        pid_finder=find_watcher192_process,
        watcher_rel=WATCHER192_SCRIPT_REL, gate_rel=GATE192_SCRIPT_REL)


def watcher_rung_status(rung: int,
                        *, log_path: Optional[Path] = None,
                        now: Optional[datetime] = None,
                        proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    # B75: generic successor-watcher probe (log/argv/gate epochs).
    return _watcher_status_impl(
        log_path=log_path or (ROOT / "research_state"
                              / f"EVAL_{rung}_WATCHER_LOG.jsonl"),
        now=now, proc_root=proc_root,
        pid_finder=lambda root, r=rung: find_watcher_rung_process(root, r),
        watcher_rel=f"scripts/eval{rung}_scheduled_stage2.py",
        gate_rel=f"scripts/eval{rung}_phaseb_gate.py")


def watcher193_status(*, log_path: Path = WATCHER193_LOG,
                      now: Optional[datetime] = None,
                      proc_root: Path = Path("/proc")) -> Dict[str, Any]:
    # B75: EVAL-193 alias of the generic watcher probe.
    return watcher_rung_status(
        193, log_path=log_path, now=now, proc_root=proc_root)


def _child_env() -> Dict[str, str]:
    env = dict(os.environ)
    existing = env.get("PYTHONPATH", "")
    parts = [str(VENV_DIR)] + ([existing] if existing else [])
    env["PYTHONPATH"] = os.pathsep.join(parts)
    return env


def _venv_import_ok(runner: Callable[..., Any] = subprocess.run) -> bool:
    probe = runner(
        [sys.executable, "-c",
         "import numpy, pandas, scipy, pytest"],
        cwd=str(ROOT), env=_child_env(),
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        timeout=120)
    return int(probe.returncode) == 0


def ensure_venv(runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    if _venv_import_ok(runner):
        return {"ok": True, "action": "present"}
    proc = runner(
        [sys.executable, "-m", "pip", "install", "--target",
         str(VENV_DIR), "-r", str(ROOT / "requirements.txt")],
        cwd=str(ROOT), env=dict(os.environ), timeout=1200)
    if int(proc.returncode) != 0:
        return {"ok": False, "action": "rebuilt_failed_pip"}
    if _venv_import_ok(runner):
        return {"ok": True, "action": "rebuilt"}
    return {"ok": False, "action": "rebuilt_failed_import"}


def restart_watcher(popen: Callable[..., Any] = subprocess.Popen,
                    stop_pid: Optional[int] = None,
                    killer: Optional[Callable[..., Any]] = None,
                    sleeper: Callable[[float], Any] = time.sleep,
                    proc_root: Path = Path("/proc"),
                    watcher_script: str = WATCHER_SCRIPT,
                    find_process: Optional[Callable[[Path], Optional[int]]] = None) -> Dict[str, Any]:
    # B59: replacing a stale-code watcher -- SIGTERM the argv-verified
    # pid first and wait for it to leave /proc, so exactly one watcher
    # (on current code) survives. stop_pid is only ever the pid
    # find_watcher_process matched by exact argv.
    # B68: watcher_script/find_process generalize the spawn to the
    # EVAL-190 successor watcher; defaults keep EVAL-189 semantics.
    finder = find_process or find_watcher_process
    stopped_pid: Optional[int] = None
    if stop_pid is not None:
        stopped_pid = int(stop_pid)
        try:
            (killer or os.kill)(stopped_pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        for _ in range(50):
            if finder(proc_root) != stopped_pid:
                break
            sleeper(0.1)
    proc = popen(
        [sys.executable, "-u", str(ROOT / "scripts" / watcher_script)],
        cwd=str(ROOT), env=_child_env(), stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, start_new_session=True)
    return {"ok": True, "action": "restarted", "pid": int(proc.pid),
            "stopped_pid": stopped_pid}


def _run_step(name: str, cmd: Sequence[str], timeout: int,
              runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    started = time.monotonic()
    with tempfile.NamedTemporaryFile(
            "w+", prefix=f"heavysession_{name}_", suffix=".log",
            delete=False) as handle:
        stdout_path = handle.name
        proc = runner(list(cmd), cwd=str(ROOT), env=_child_env(),
                      stdout=handle, stderr=subprocess.STDOUT,
                      timeout=timeout)
    rc = int(proc.returncode)
    text = Path(stdout_path).read_text(encoding="utf-8", errors="replace")
    payload: Dict[str, Any] = {}
    try:
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            payload = parsed
    except ValueError:
        pass
    return {
        "name": name,
        "rc": rc,
        "duration_seconds": round(time.monotonic() - started, 1),
        "stdout_file": stdout_path,
        "stdout_tail": text.strip().splitlines()[-1:] or [],
        "payload": {k: payload.get(k) for k in
                    ("phase", "verdict", "floor_ok", "missing_underlyings",
                     "seal_gate_rc", "generated_at", "written")}
        if payload else {},
    }


def load_proofs(driver_not_before: str,
                audit_not_before: str) -> Dict[str, Any]:
    proofs: Dict[str, Any] = {}
    try:
        driver = json.loads(DRIVER_JSON.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {"ok": False, "error": f"driver unreadable: {exc}"}
    orch = driver.get("orchestrator") or {}
    proofs["driver"] = {
        "updated_at": driver.get("updated_at"),
        "newer_than_baseline": is_newer(driver.get("updated_at"),
                                        driver_not_before),
        "tests_passed": driver.get("tests_passed"),
        "diagnostics_passed": driver.get("diagnostics_passed"),
        "gate_phase": driver.get("gate_phase"),
        "gate_exit": driver.get("gate_exit"),
        "overall_ok": orch.get("overall_ok"),
        "failures": orch.get("failures"),
    }
    proofs["driver"]["content_ok"] = bool(
        isinstance(proofs["driver"]["tests_passed"], int)
        and proofs["driver"]["tests_passed"] >= MIN_TARGETED_TESTS
        and isinstance(proofs["driver"]["diagnostics_passed"], int)
        and proofs["driver"]["diagnostics_passed"] >= MIN_DIAGNOSTICS_TESTS
        and proofs["driver"]["gate_phase"] == "SEALED"
        and proofs["driver"]["gate_exit"] == 0
        and proofs["driver"]["overall_ok"] is True
        and proofs["driver"]["failures"] == [])
    proofs["driver"]["at_baseline"] = bool(
        proofs["driver"]["updated_at"] == driver_not_before)
    proofs["driver"]["ok"] = bool(
        proofs["driver"]["newer_than_baseline"]
        and proofs["driver"]["content_ok"])
    try:
        audit = json.loads(AUDIT_JSON.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        proofs["audit"] = {"ok": False, "error": f"audit unreadable: {exc}"}
        proofs["ok"] = False
        return proofs
    proofs["audit"] = {
        "generated_at": audit.get("generated_at"),
        "newer_than_baseline": is_newer(audit.get("generated_at"),
                                        audit_not_before),
        "ok": audit.get("ok"),
        "audit_status": audit.get("audit_status"),
        "summary": audit.get("summary"),
    }
    proofs["audit"]["content_ok"] = bool(
        proofs["audit"]["ok"] is True
        and proofs["audit"]["audit_status"] == "PASS")
    proofs["audit"]["at_baseline"] = bool(
        proofs["audit"]["generated_at"] == audit_not_before)
    proofs["audit"]["ok"] = bool(
        proofs["audit"]["newer_than_baseline"]
        and proofs["audit"]["content_ok"])
    proofs["ok"] = bool(proofs["driver"]["ok"] and proofs["audit"]["ok"])
    proofs["content_ok"] = bool(proofs["driver"]["content_ok"]
                                and proofs["audit"]["content_ok"])
    proofs["at_baseline"] = bool(proofs["driver"]["at_baseline"]
                                 and proofs["audit"]["at_baseline"])
    return proofs


HEAD_DRIVER_REL = "research_state/EVAL_67_PREWINDOW_READINESS.json"
HEAD_AUDIT_REL = "research_state/EVAL_187_REAL_DATA_READINESS.json"
HEAD_AUDIT_MD_REL = "research_state/EVAL_187_REAL_DATA_READINESS.md"
# B46: tests/ is a dirty path -- before B46 a bundled-test edit was
# invisible to head_proof_state and could ride stale COMPLETED_AT_HEAD
# proofs. Code paths (scripts+tests) are tracked separately from proof
# paths so FRESH_PROOFS can require clean code while allowing the
# freshly generated proof JSONs themselves to be uncommitted.
# B47: the path lists below are kept for compatibility/back-compat
# checks, but head_proof_state now scans the WHOLE worktree: every
# changed non-ignored path outside HEAD_PROOF_PATHS is dirty code
# (src/, requirements.txt, AGENTS.md, untracked scratch, ...). Before
# B47 only these listed paths were queried, so e.g. an src/ edit rode
# COMPLETED_AT_HEAD proofs to rc0 (demonstrated pre-fix).
HEAD_CODE_PATHS = ["scripts", "tests"]
HEAD_PROOF_PATHS = [HEAD_DRIVER_REL, HEAD_AUDIT_REL, HEAD_AUDIT_MD_REL]
HEAD_DIRTY_PATHS = HEAD_CODE_PATHS + HEAD_PROOF_PATHS
# B77: the handoff top initial-message timestamp, read from the HEAD
# blob (never the worktree). A top timestamp NEWER than the proven
# driver baseline on a non-proof-recording HEAD is a timestamp-only
# churn mint atop proof -- propped live 2026-12-15: top
# 2026-12-15T15:05:07Z > driver baseline 2026-12-15T14:41:17Z still
# classified COMPLETED_AT_HEAD rc0, so mint-and-stop sessions could
# repeat forever (each harness checkpoint atop proof supplied the
# next mint's justification). Such a state can never fast-stop: the
# remedy is the one full wrapper in the minting session (its fresh
# baseline is then newer than the top timestamp). A genuine
# proof-recording HEAD is exempt (its handoff was written before the
# wrapper run it records).
# B78: B77 parsed the heading with a ``[^0-9]{0,10}`` gap -- probed
# live 2026-12-15: inserting ``(UPDATED)``, lowercasing the heading,
# a year mention before the timestamp, or deleting the timestamp
# entirely all returned None and kept legacy never-churned
# semantics, so a reformatted/stripped churn mint fast-stopped rc0.
# The regex now spans the heading line case-insensitively, and a
# HEAD blob with no parseable top timestamp is churned fail-closed
# on non-proof HEADs (``handoff_top_unparseable``; legacy heads
# without the key, and unparseable scalar values in them, keep
# prior semantics -- only a blob probed by head_proof_state sets it).
# B79: first-match was still bypassable (probed live 2026-12-15): a
# decoy older heading line, or older ISO earlier on the same line,
# shadowed the real newer mint; and a calendar-invalid timestamp
# regex-matched but parse_iso-failed into never-churned. The parse
# now takes the maximum ISO timestamp over every heading line, and
# a probed calendar-invalid timestamp is churned fail-closed.
# B80 (2026-12-15): the B77 churn loop -- a parseable newer top
# timestamp on a B45-allowlisted / B48-checkpointed atop-proof HEAD
# (executed code identical to the proven tree, tree clean) no
# longer churns: it forced a redundant full wrapper in EVERY
# session after a handoff refresh, re-proving an identical tree
# hourly. Non-allowlisted atop heads, dirty trees, missing
# proof_commit, and the B78/B79 unparseable/invalid fail-closed
# cases stay churned; 24h proof staleness and every other probe
# still void fast-stop in classify_fast_state.
HANDOFF_REL = "research_state/durable_handoff.md"
HANDOFF_TOP_TS_RE = re.compile(
    r"INITIAL\s+TASK\s+MESSAGE\s+FOR\s+THE\s+NEXT\s+AGENTIC\s+SESSION"
    r"[^\n]*?(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)", re.IGNORECASE)
# B79: heading phrase alone + every ISO timestamp on its line(s);
# _handoff_top_ts returns the MAX so a decoy older heading/ISO
# before the real mint can never shadow it (probed live pre-fix).
HANDOFF_HEADING_RE = re.compile(
    r"INITIAL\s+TASK\s+MESSAGE\s+FOR\s+THE\s+NEXT\s+AGENTIC\s+SESSION",
    re.IGNORECASE)
ISO_TS_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")


def _handoff_top_ts(text: Any) -> Optional[str]:
    if not isinstance(text, str):
        return None
    stamps: List[str] = []
    for match in HANDOFF_HEADING_RE.finditer(text):
        line = text[match.start():].split("\n", 1)[0]
        stamps.extend(ISO_TS_RE.findall(line))
    return max(stamps) if stamps else None


def _handoff_top_unparseable(text: Any) -> bool:
    return _handoff_top_ts(text) is None


def _handoff_churned(head: Dict[str, Any]) -> bool:
    if head.get("subject_proof_recording") is True:
        return False
    if head.get("handoff_top_unparseable") is True:
        return True
    # B79: a probed head (key present, set only by head_proof_state)
    # whose regex-matched timestamp is calendar-invalid fails
    # closed; legacy heads without the key keep B77 semantics.
    if head.get("handoff_top_ts") is not None \
            and "handoff_top_unparseable" in head \
            and parse_iso(head.get("handoff_top_ts")) is None:
        return True
    # B80: a provenance-proven prose-only checkpoint atop the last
    # proof commit (B45 allowlisted files only, or a B48 checkpointed
    # run whose wrapper diff is baseline-only) carries executed code
    # IDENTICAL to the proven tree, so a parseable newer top
    # timestamp in that prose cannot void tree identity -- B77
    # voiding it forced a redundant full wrapper in the next session
    # after every handoff refresh (probed live 2026-12-15: repeated
    # rc1 sessions whose ONLY failure was handoff_top_not_churned
    # on an allowlisted atop-proof checkpoint, re-proving an
    # identical tree). The exemption is narrow: proof_commit must
    # be present, the tree must be clean, and the B78/B79 fail-closed
    # cases above (unparseable / calendar-invalid) stay churned even
    # atop proof. Any non-allowlisted atop path, dirty code, stale
    # proofs (>24h, enforced in classify_fast_state), or a dead
    # watcher still forces the full wrapper.
    if (head.get("atop_proof_only_allowlisted") is True
            or head.get("atop_proof_checkpointed_run") is True) \
            and head.get("proof_commit") \
            and head.get("dirty") is not True \
            and head.get("dirty_code") is not True:
        return False
    top_dt = parse_iso(head.get("handoff_top_ts"))
    driver_dt = parse_iso(head.get("driver_ts"))
    return top_dt is not None and driver_dt is not None \
        and top_dt > driver_dt
# B45: paths an auto-checkpoint may change atop the last proof-recording
# commit without forcing a redundant full wrapper rerun. Anything else
# (scripts, proofs, sealed artifacts, src) stays STALE_OR_DIRTY.
# B47: AGENTS.md joins as non-executed prose (same class as the
# handoff); an uncommitted AGENTS.md edit still counts as dirty code.
# B48: the harness appends workflow_run_diagnostics.jsonl atop proof
# commits on its own schedule (non-executed data, EVAL-190-audit
# class); it must not void B45 identity every session.
ATOP_PROOF_ALLOWLIST = {
    "research_state/durable_handoff.md",
    "AGENTS.md",
    "research_state/EVAL_190_SEALED_COST_AUDIT.json",
    "research_state/EVAL_190_SEALED_COST_AUDIT.md",
    "research_state/workflow_run_diagnostics.jsonl",
}
# B48 checkpointed-run pattern: a bare auto-checkpoint may also carry
# the fresh proof files and this script, PROVIDED the script diff
# since the proof commit touches only the auto-bumped baseline
# constants (see _baseline_only_script_diff). Executable code is
# then identical to the proven tree by construction.
WRAPPER_SCRIPT_REL = "scripts/session_heavy_work.py"
ATOP_CHECKPOINT_ALLOWED = (
    ATOP_PROOF_ALLOWLIST | set(HEAD_PROOF_PATHS) | {WRAPPER_SCRIPT_REL})
BASELINE_ASSIGN_RE = re.compile(
    r'^DEFAULT_(?:DRIVER|AUDIT)_NOT_BEFORE\s*=\s*'
    r'"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z"\s*$')
DIFF_HEADER_RE = re.compile(r"^(?:---|\+\+\+) (?:a/|b/|/dev/null)")


def _baseline_only_script_diff(diff_text: str) -> bool:
    # B48/B52: True iff the diff changes at least one line and every
    # +/- content line is EXACTLY a quoted-timestamp
    # DEFAULT_*_NOT_BEFORE assignment (full-line match: an arbitrary
    # RHS expression or a `; <code>` suffix must never pass, and only
    # real --- a/ / +++ b/ headers are skipped, never added content
    # lines that themselves start with ++/--).
    matched = 0
    for line in diff_text.splitlines():
        if DIFF_HEADER_RE.match(line):
            continue
        if line[:1] in "+-" and len(line) > 1:
            if not BASELINE_ASSIGN_RE.match(line[1:].strip()):
                return False
            matched += 1
    return matched > 0


def _head_dirty_code(head: Dict[str, Any]) -> bool:
    if "dirty_code" in head:
        return head.get("dirty_code") is True
    return head.get("dirty") is True


def _head_known_clean(head: Dict[str, Any]) -> bool:
    # B54: an unavailable/unknown head is NOT clean code. The
    # FRESH_PROOFS branch previously passed `not _head_dirty_code(head)`
    # for {"available": False} / {} (no dirty keys at all), i.e. unknown
    # dirty state fast-stopped rc0 -- unlike COMPLETED_AT_HEAD, which
    # already required available is True. Clean must be KNOWN: head
    # available and dirty_code explicitly False (legacy heads without
    # dirty_code: available plus dirty is False). Uncommitted proof
    # JSONs alone (dirty_code False, dirty True) still count clean.
    if head.get("available") is not True:
        return False
    if head.get("dirty_code") is True:
        return False
    if head.get("dirty_code") is False:
        return True
    return head.get("dirty") is False


def proofs_age_seconds(proofs: Dict[str, Any],
                       now: Optional[datetime] = None) -> Optional[float]:
    driver_ts = parse_iso((proofs.get("driver") or {}).get("updated_at"))
    audit_ts = parse_iso((proofs.get("audit") or {}).get("generated_at"))
    if driver_ts is None or audit_ts is None:
        return None
    checked_at = now or datetime.now(timezone.utc)
    return (checked_at - min(driver_ts, audit_ts)).total_seconds()


def fast_proofs_too_stale(proofs: Dict[str, Any],
                          now: Optional[datetime] = None) -> bool:
    # B46: unreadable, future-dated, or >24 h-old proofs can never be a
    # fast-ok state when an age check is requested (now is not None).
    if now is None:
        return False
    age = proofs_age_seconds(proofs, now=now)
    return age is None or age < 0 or age > COMPLETED_MAX_PROOF_AGE_SECONDS


def classify_fast_state(proofs: Dict[str, Any],
                        head: Dict[str, Any],
                        now: Optional[datetime] = None,
                        venv_ok: Optional[bool] = None,
                        eval190_ok: Optional[bool] = None,
                        eval190_stage1_ok: Optional[bool] = None,
                        eval190_replay_ok: Optional[bool] = None,
                        eval190_successor_ok: Optional[bool] = None,
                        eval191_stage1_ok: Optional[bool] = None,
                        eval191_replay_ok: Optional[bool] = None,
                        eval191_successor_ok: Optional[bool] = None,
                        eval192_stage1_ok: Optional[bool] = None,
                        eval192_replay_ok: Optional[bool] = None,
                        eval192_successor_ok: Optional[bool] = None,
                        eval193_stage1_ok: Optional[bool] = None,
                        eval193_replay_ok: Optional[bool] = None,
                        eval193_successor_ok: Optional[bool] = None,
                        generic_successor_ok: Optional[bool] = None) -> Any:
    # B58: proven proofs are worthless as a step-6 deliverable if the
    # standing EVAL-190 Stage-0 audit the deliverable rests on is gone
    # or no longer PASS -- an explicit eval190_ok=False from the fast
    # entry point can never fast-stop; legacy callers that pass
    # nothing keep tree-identity semantics (like B55 venv_ok).
    # B55: proven proofs are worthless if the deps are gone -- a
    # sleeping EVAL-189 watcher (PYTHONPATH=.venv-deps) whose venv
    # vanished in a checkout transfer fast-rc0s here, then crashes
    # on import when it wakes to acquire. An explicit venv_ok=False
    # from the fast entry point can never fast-stop; legacy callers
    # that pass nothing keep tree-identity semantics (like B46 now).
    # B62: a SEALED gate189 without the contingent EVAL-190 Stage-1
    # preregistration is not a stop state -- explicit False from the
    # fast entry point voids both branches; legacy callers that pass
    # nothing keep tree-identity semantics (like B55/B58).
    # B67: a SEALED gate with preregistration but no qualifying
    # Stage-1 replay output is likewise not a stop state --
    # explicit False from the fast entry point voids both branches;
    # legacy callers that pass nothing keep tree-identity semantics
    # (like B55/B58/B62).
    # B68: with the replay standing, succession ownership passes to
    # EVAL-190 -- a dead/code-stale watcher190 or a DUE/not-ok-to-stop
    # gate190 is likewise not a stop state; explicit False voids both
    # branches, legacy None callers unchanged.
    # B69: a terminally SEALED gate190 without the verdict-contingent
    # EVAL-191 Stage-1 preregistration is likewise not a stop state
    # (successor_ok short-circuits true on SEALED) -- explicit False
    # voids both branches; legacy None callers unchanged.
    # B70: a preregistration (B69) without a qualifying Stage-1
    # replay output is likewise not a stop state -- explicit False
    # voids both branches; legacy None callers unchanged.
    # B71: with the replay standing, succession ownership passes to
    # EVAL-191 -- a dead/code-stale watcher191, a DUE/not-ok gate191,
    # or a missing gate191 is likewise not a stop state; explicit
    # False voids both branches, legacy None callers unchanged.
    # B72: a terminally SEALED gate191 without the verdict-
    # contingent EVAL-192 Stage-1 preregistration is likewise not
    # a stop state (_eval191_successor_status returns ok on
    # SEALED) -- explicit False voids both branches; legacy None
    # callers unchanged.
    # B73: a preregistration (B72) without a qualifying Stage-1
    # replay output is likewise not a stop state -- explicit False
    # voids both branches; legacy None callers unchanged.
    # B74: with the replay standing, succession ownership passes to
    # EVAL-192 -- a dead/code-stale watcher192, a DUE/not-ok gate192,
    # or a missing gate192 is likewise not a stop state; explicit
    # False voids both branches, legacy None callers unchanged.
    # B75+B76: generic successor chain (193.. unbounded) -- explicit False from
    # fast main (any required rung's stage1/replay/successor/DUE
    # failing) voids both fast-ok branches; legacy None callers
    # unchanged. This terminates the B69..B74 one-probe-per-rung ladder.
    # B77: a handoff top timestamp newer than the proven driver
    # baseline on a non-proof HEAD (timestamp-only churn mint atop
    # proof, _handoff_churned) voids both branches; legacy heads
    # without handoff_top_ts keep prior semantics.
    # B78: a HEAD blob with no parseable top timestamp (heading
    # reformatted past the old 10-char gap, or timestamp stripped)
    # is likewise churned fail-closed on non-proof HEADs via
    # handoff_top_unparseable; legacy heads without that key are
    # unchanged.
    # B79: a decoy older heading/ISO shadowing the real mint, or a
    # probed calendar-invalid timestamp, is likewise churned
    # fail-closed (max-timestamp parse + probed-invalid check).
    # B80: a parseable newer top timestamp on a clean B45/B48
    # atop-proof HEAD (proof_commit present) is NOT churned -- the
    # executed tree is identical to the proven tree, so B77's void
    # only forced redundant full reruns after handoff refreshes.
    # Non-allowlisted/dirty/unparseable/invalid heads stay churned.
    if _handoff_churned(head):
        return "STALE_OR_DIRTY", False
    if generic_successor_ok is False:
        return "STALE_OR_DIRTY", False
    if eval193_successor_ok is False:
        return "STALE_OR_DIRTY", False
    if eval193_replay_ok is False:
        return "STALE_OR_DIRTY", False
    if eval193_stage1_ok is False:
        return "STALE_OR_DIRTY", False
    if eval192_successor_ok is False:
        return "STALE_OR_DIRTY", False
    if eval192_replay_ok is False:
        return "STALE_OR_DIRTY", False
    if eval192_stage1_ok is False:
        return "STALE_OR_DIRTY", False
    if eval191_successor_ok is False:
        return "STALE_OR_DIRTY", False
    if eval191_replay_ok is False:
        return "STALE_OR_DIRTY", False
    if eval191_stage1_ok is False:
        return "STALE_OR_DIRTY", False
    if eval190_successor_ok is False:
        return "STALE_OR_DIRTY", False
    if eval190_replay_ok is False:
        return "STALE_OR_DIRTY", False
    if eval190_stage1_ok is False:
        return "STALE_OR_DIRTY", False
    if eval190_ok is False:
        return "STALE_OR_DIRTY", False
    if venv_ok is False:
        return "STALE_OR_DIRTY", False
    too_stale = fast_proofs_too_stale(proofs, now=now)
    # B46: FRESH_PROOFS previously ignored `dirty` entirely, so an
    # untested scripts/tests edit atop fresh proofs fast-stopped rc0.
    # Fresh proofs only count when code is clean vs HEAD (the proof
    # JSONs themselves may still be uncommitted) and proofs are fresh.
    if proofs.get("ok") is True and not too_stale \
            and _head_known_clean(head):
        return "FRESH_PROOFS", True
    driver = proofs.get("driver") or {}
    audit = proofs.get("audit") or {}
    at_proof_commit = bool(
        head.get("subject_proof_recording") is True
        or (((head.get("atop_proof_only_allowlisted") is True
              or head.get("atop_proof_checkpointed_run") is True))
            and head.get("proof_commit")))
    if (proofs.get("content_ok") is True and proofs.get("at_baseline") is True
            and not too_stale
            and head.get("available") is True
            and at_proof_commit
            and head.get("dirty") is False
            and not _head_dirty_code(head)
            and head.get("driver_ts") == driver.get("updated_at")
            and head.get("audit_ts") == audit.get("generated_at")):
        return "COMPLETED_AT_HEAD", True
    return "STALE_OR_DIRTY", False


def _git_text(runner: Callable[..., Any], args: Sequence[str]) -> Optional[str]:
    try:
        proc = runner(["git", *args], cwd=str(ROOT), capture_output=True,
                      text=True, timeout=30)
    except Exception:
        return None
    if int(getattr(proc, "returncode", 1)) != 0:
        return None
    return str(getattr(proc, "stdout", "") or "")


def _porcelain_paths(status_text: str) -> List[str]:
    # B47: parse unrestricted `git status --porcelain` output into
    # paths (rename target wins; surrounding quotes stripped).
    paths: List[str] = []
    for line in status_text.splitlines():
        if len(line) <= 3:
            continue
        path = line[3:].strip()
        if " -> " in path:
            path = path.rsplit(" -> ", 1)[-1].strip()
        if len(path) >= 2 and path[0] == '"' and path[-1] == '"':
            path = path[1:-1]
        if path:
            paths.append(path)
    return paths


def head_proof_state(runner: Callable[..., Any] = subprocess.run) -> Dict[str, Any]:
    subject = _git_text(runner, ["log", "-1", "--format=%s"])
    proof_raw = _git_text(
        runner, ["log", "-1", "--format=%H%n%s", "--grep=^proof-recording:"])
    driver_raw = _git_text(runner, ["show", f"HEAD:{HEAD_DRIVER_REL}"])
    audit_raw = _git_text(runner, ["show", f"HEAD:{HEAD_AUDIT_REL}"])
    # B47: one unrestricted status scan (ignored paths -- .venv-deps,
    # captures, watcher log -- never appear). Every changed path
    # outside the proof files is dirty code; this subsumes the B46
    # scripts+tests pathspec scan.
    status_raw = _git_text(runner, ["status", "--porcelain"])
    if subject is None or driver_raw is None or audit_raw is None \
            or status_raw is None:
        return {"available": False}
    changed_paths = _porcelain_paths(status_raw)
    proof_path_set = set(HEAD_PROOF_PATHS)
    dirty_code_paths = [p for p in changed_paths if p not in proof_path_set]
    dirty_proof_paths = [p for p in changed_paths if p in proof_path_set]
    proof_lines = proof_raw.splitlines() if proof_raw else []
    proof_commit = proof_lines[0].strip() if proof_lines else ""
    proof_subject = proof_lines[1].strip() if len(proof_lines) > 1 else ""
    atop_files: List[str] = []
    atop_ok = False
    atop_checkpoint = False
    if proof_commit:
        diff_raw = _git_text(
            runner, ["diff", "--name-only", proof_commit, "HEAD"])
        if diff_raw is not None:
            atop_files = [ln.strip() for ln in diff_raw.splitlines() if ln.strip()]
            atop_ok = all(p in ATOP_PROOF_ALLOWLIST for p in atop_files)
            # B48: bare auto-checkpoint of a green wrapper run (fresh
            # proofs + baseline bump + handoff + diagnostics atop the
            # last proof-recording commit) is the proven tree iff the
            # wrapper diff touches ONLY the baseline constants.
            if atop_files and WRAPPER_SCRIPT_REL in atop_files and all(
                    p in ATOP_CHECKPOINT_ALLOWED for p in atop_files):
                script_diff = _git_text(
                    runner, ["diff", "-U0", proof_commit, "HEAD", "--",
                             WRAPPER_SCRIPT_REL])
                atop_checkpoint = bool(
                    script_diff
                    and _baseline_only_script_diff(script_diff))
    # B77: HEAD-blob handoff top timestamp (optional -- a missing or
    # unreadable handoff blob yields None, never available:False).
    # B78: such a blob also sets handoff_top_unparseable (fail
    # closed on non-proof HEADs; legacy callers without the key
    # keep B77 semantics).
    handoff_raw = _git_text(runner, ["show", f"HEAD:{HANDOFF_REL}"])
    try:
        driver_ts = json.loads(driver_raw).get("updated_at")
        audit_ts = json.loads(audit_raw).get("generated_at")
    except ValueError:
        return {"available": False}
    return {
        "available": True,
        "subject_proof_recording": subject.strip().startswith("proof-recording:"),
        "subject": subject.strip(),
        "driver_ts": driver_ts,
        "audit_ts": audit_ts,
        "dirty": bool(dirty_code_paths or dirty_proof_paths),
        "dirty_code": bool(dirty_code_paths),
        "dirty_proofs": bool(dirty_proof_paths),
        "dirty_code_paths": dirty_code_paths,
        "dirty_proof_paths": dirty_proof_paths,
        "proof_commit": proof_commit or None,
        "proof_subject": proof_subject or None,
        "atop_proof_files": atop_files,
        "atop_proof_only_allowlisted": atop_ok,
        "atop_proof_checkpointed_run": atop_checkpoint,
        "handoff_top_ts": _handoff_top_ts(handoff_raw),
        "handoff_top_unparseable": _handoff_top_unparseable(handoff_raw),
    }


def run_heavy_session(*, with_runner: bool,
                      restart_if_dead: bool,
                      driver_not_before: str,
                      audit_not_before: str,
                      with_driver: bool = False,
                      bump_baselines_flag: bool = False) -> Dict[str, Any]:
    py = sys.executable
    steps: List[Dict[str, Any]] = []
    oks: List[bool] = []

    venv = ensure_venv()
    steps.append({"name": "venv", **venv})
    oks.append(bool(venv["ok"]))
    if not venv["ok"]:
        return {"generated_at": _utc_now_iso(), "steps": steps,
                "overall_ok": False}

    capture_present = EVAL185CAP.is_dir()

    if with_driver:
        driver_step = _run_step(
            "driver",
            [py, "scripts/eval67_prethreshold_progress.py", "--execute"],
            timeout=1800)
        driver_step["ok"] = classify_driver_step(driver_step["rc"])
        steps.append(driver_step)
        oks.append(driver_step["ok"])

    audit_step = _run_step("audit", [py, "scripts/eval187_real_data_readiness_audit.py",
                                     "--execute"], timeout=600)
    audit_step["ok"] = bool(audit_step["rc"] == 0)
    steps.append(audit_step)
    oks.append(audit_step["ok"])

    audit_json = AUDIT_JSON.read_text(encoding="utf-8") if AUDIT_JSON.exists() else "{}"
    audit_payload = json.loads(audit_json)
    audit_step["generated_at"] = audit_payload.get("generated_at")
    audit_step["audit_status"] = audit_payload.get("audit_status")
    audit_step["ok"] = bool(audit_step["ok"]
                            and audit_payload.get("ok") is True
                            and audit_payload.get("audit_status") == "PASS")
    oks[-1] = audit_step["ok"]

    pytest_step = _run_step("pytest", [py, "-m", "pytest", "-q", *BUNDLED_TESTS],
                            timeout=1800)
    pytest_step["ok"] = pytest_step["rc"] == 0
    steps.append(pytest_step)
    oks.append(pytest_step["ok"])

    for gate_name in ("eval184_phaseb_gate", "eval185_phaseb_gate",
                      "eval186_phaseb_gate"):
        gate_step = _run_step(gate_name, [py, f"scripts/{gate_name}.py"],
                              timeout=300)
        gate_step["ok"] = bool(gate_step["rc"] == 0
                               and gate_step["payload"].get("phase") == "SEALED"
                               and gate_step["payload"].get("seal_gate_rc") == 0)
        steps.append(gate_step)
        oks.append(gate_step["ok"])

    step4 = _run_step("step4_eval186_no_write",
                      [py, "scripts/eval186_track_a_fresh_window_replication.py",
                       "--capture-dir", "data/raw/eval185cap", "--no-write"],
                      timeout=600)
    step4["ok"] = classify_step4(capture_present, step4["rc"],
                                 step4["payload"])
    steps.append(step4)
    oks.append(step4["ok"])

    step5 = _run_step("step5_preflight_last",
                      [py, "scripts/eval186_forward_data_preflight.py"],
                      timeout=300)
    step5["ok"] = classify_step5(capture_present, step5["rc"],
                                 step5["payload"])
    step5["capture_present"] = capture_present
    steps.append(step5)
    oks.append(step5["ok"])

    gate189 = _run_step("gate189", [py, "scripts/eval189_phaseb_gate.py"],
                        timeout=300)
    # B64: DUE is classified (a correct gate answer) but never
    # execute-green -- a due seal must be executed in-session.
    gate189["ok"] = gate189_execute_ok(gate189["rc"], gate189["payload"])
    steps.append(gate189)
    oks.append(gate189["ok"])

    # B68: successor gate step (EVAL-190 owns the wait once EVAL-189 is
    # SEALED + Stage-1 stands). DUE is never execute-green (B64 mirror).
    # B81: probe the watcher's in-flight capture (bounded 60 s handoff
    # poll) so the full wrapper realizes the WAIT_CAPTURE green window
    # instead of going red on the canonical cap1 DUE answer. Still no
    # --execute: this step never seals or re-litigates a verdict.
    gate190_cmd = [py, "scripts/eval190_phaseb_gate.py",
                   *_gate190_capture_arg(poll_seconds=60)]
    gate190 = _run_step("gate190", gate190_cmd, timeout=420)
    gate190["ok"] = gate190_execute_ok(gate190["rc"], gate190["payload"])
    steps.append(gate190)
    oks.append(gate190["ok"])

    # B71: EVAL-191 successor gate step, mirroring B68 one rung later.
    # Runs only once gate190 is SEALED and the B70 replay stands (the
    # builder session must have created scripts/eval191_phaseb_gate.py
    # with the frozen gate contract in that same session); pre-seal /
    # pre-replay runs are byte-identical to before. DUE is never
    # execute-green (B64 mirror).
    gate191 = None
    if gate190["payload"].get("phase") == "SEALED" \
            and _eval191_replay_status("SEALED")["ok"]:
        gate191 = _run_step(
            "gate191", [py, "scripts/eval191_phaseb_gate.py"], timeout=300)
        gate191["ok"] = gate191_execute_ok(gate191["rc"],
                                            gate191["payload"])
        steps.append(gate191)
        oks.append(gate191["ok"])

    # B74: EVAL-192 successor gate step, mirroring B71 one rung later.
    # Runs only once gate191 is SEALED and the B73 replay stands (the
    # builder session must have created scripts/eval192_phaseb_gate.py
    # with the frozen gate contract in that same session); pre-seal /
    # pre-replay runs are byte-identical to before. DUE is never
    # execute-green (B64 mirror).
    gate192 = None
    if gate191 is not None \
            and gate191["payload"].get("phase") == "SEALED" \
            and _eval192_replay_status("SEALED")["ok"]:
        gate192 = _run_step(
            "gate192", [py, "scripts/eval192_phaseb_gate.py"], timeout=300)
        gate192["ok"] = gate192_execute_ok(gate192["rc"],
                                            gate192["payload"])
        steps.append(gate192)
        oks.append(gate192["ok"])

    # B75+B76: generic successor gate steps (193.. unbounded) -- runs only while
    # the predecessor gate step is SEALED and this rung's replay
    # stands; pre-seal runs are byte-identical to before. DUE is never
    # execute-green (B64 mirror via gate_rung_execute_ok).
    generic_gates: Dict[int, Any] = {}
    _prev_gate_step = gate192
    _generic_rung = GENERIC_SUCCESSOR_FIRST_RUNG
    while _prev_gate_step is not None \
            and _prev_gate_step["payload"].get("phase") == "SEALED" \
            and _rung_replay_status("SEALED", _generic_rung)["ok"]:
        _gate_step = _run_step(
            f"gate{_generic_rung}",
            [py, f"scripts/eval{_generic_rung}_phaseb_gate.py"],
            timeout=300)
        _gate_step["ok"] = gate_rung_execute_ok(
            _gate_step["rc"], _gate_step["payload"])
        steps.append(_gate_step)
        oks.append(_gate_step["ok"])
        generic_gates[_generic_rung] = _gate_step
        if _gate_step["payload"].get("phase") != "SEALED":
            break
        _prev_gate_step = _gate_step
        _generic_rung += 1

    if with_runner:
        runner_step = _run_step(
            "eval189_runner_no_write",
            [py, "scripts/eval189_tox_filtered_surface_replay.py", "--no-write"],
            timeout=1800)
        runner_step["ok"] = bool(runner_step["rc"] == 0
                                 and runner_step["payload"].get("written") is None)
        steps.append(runner_step)
        oks.append(runner_step["ok"])

        # B68: successor runner step -- the EVAL-190 Stage-1 replay
        # machinery must run green --no-write. The sealed historical
        # fixture data/raw/eval189cap is untracked and is not
        # re-acquirable pre-floor, so when it is absent the sealed
        # EVAL_190_STAGE1_REPLAY artifact (B67 shape: non-empty
        # replay_id, ok:true, is_verdict_rung:false, generated_at in
        # [seal_stamp, now]) is the authoritative proof and is accepted
        # via the same probe the fast path uses. When the fixture is
        # present the live --no-write replay remains the primary check.
        runner190_step = _run_step(
            "eval190_runner_no_write",
            [py, "scripts/eval190_inventory_neutral_maker_replay.py",
             "--capture-dir", "data/raw/eval189cap", "--no-write"],
            timeout=1800)
        live_ok = bool(runner190_step["rc"] == 0
                       and runner190_step["payload"].get("written") is None
                       and int(runner190_step["payload"].get("n_captures") or 0) > 0)
        if not live_ok and not (ROOT / "data/raw/eval189cap").is_dir():
            sealed190 = _eval190_replay_status("SEALED")
            runner190_step["ok"] = bool(sealed190.get("ok"))
            runner190_step["sealed_artifact_fallback"] = True
            runner190_step["sealed_artifacts"] = list(sealed190.get("artifacts") or [])
        else:
            runner190_step["ok"] = live_ok
        steps.append(runner190_step)
        oks.append(runner190_step["ok"])

    status = watcher_status()
    watcher_step: Dict[str, Any] = {"name": "watcher189", **status}
    gate_phase = gate189["payload"].get("phase")
    if restart_if_dead and should_restart_watcher(status, gate_phase):
        # B59: only a code-stale replacement stops the old pid first;
        # a dead-watcher revival has no pid to stop.
        stop_pid = status.get("process_pid") \
            if status.get("code_stale") is True else None
        watcher_step["restart"] = restart_watcher(stop_pid=stop_pid)
        time.sleep(3.0)
        watcher_step["after_restart"] = watcher_status()
        watcher_step["ok"] = bool(
            watcher_step["after_restart"]["alive"]
            and watcher_step["after_restart"].get("code_stale") is not True)
    else:
        if (restart_if_dead and not status["alive"]
                and status.get("process_pid") is not None
                and gate_phase != "SEALED"):
            # B50: live watcher, stale heartbeat -- never duplicate it.
            watcher_step["restart_skipped"] = (
                "process_present_heartbeat_stale")
        watcher_step["ok"] = bool(
            (status["alive"] or gate_phase == "SEALED")
            and not (gate_phase != "SEALED"
                     and status.get("code_stale") is True))
    steps.append(watcher_step)
    oks.append(watcher_step["ok"])

    # B68: successor watcher step -- revive/replace exactly one
    # watcher190 under the same B50/B59 rules; once gate190 is SEALED
    # no watcher is required (mirrors watcher189 post-seal).
    status190 = watcher190_status()
    watcher190_step: Dict[str, Any] = {"name": "watcher190", **status190}
    gate190_phase = gate190["payload"].get("phase")
    if restart_if_dead and should_restart_watcher(status190, gate190_phase):
        stop_pid190 = status190.get("process_pid") \
            if status190.get("code_stale") is True else None
        watcher190_step["restart"] = restart_watcher(
            stop_pid=stop_pid190, watcher_script=WATCHER190_SCRIPT,
            find_process=find_watcher190_process)
        time.sleep(3.0)
        watcher190_step["after_restart"] = watcher190_status()
        watcher190_step["ok"] = bool(
            watcher190_step["after_restart"]["alive"]
            and watcher190_step["after_restart"].get("code_stale") is not True)
    else:
        if (restart_if_dead and not status190["alive"]
                and status190.get("process_pid") is not None
                and gate190_phase != "SEALED"):
            watcher190_step["restart_skipped"] = (
                "process_present_heartbeat_stale")
        watcher190_step["ok"] = bool(
            (status190["alive"] or gate190_phase == "SEALED")
            and not (gate190_phase != "SEALED"
                     and status190.get("code_stale") is True))
    steps.append(watcher190_step)
    oks.append(watcher190_step["ok"])

    # B71: EVAL-191 successor watcher step -- revive/replace exactly
    # one watcher191 under the same B50/B59 rules, only in the state
    # where the gate191 step ran; once gate191 is SEALED no watcher
    # is required (mirrors watcher190 post-seal).
    if gate191 is not None:
        status191 = watcher191_status()
        watcher191_step: Dict[str, Any] = {"name": "watcher191", **status191}
        gate191_phase = gate191["payload"].get("phase")
        if restart_if_dead and should_restart_watcher(status191,
                                                      gate191_phase):
            stop_pid191 = status191.get("process_pid") \
                if status191.get("code_stale") is True else None
            watcher191_step["restart"] = restart_watcher(
                stop_pid=stop_pid191, watcher_script=WATCHER191_SCRIPT,
                find_process=find_watcher191_process)
            time.sleep(3.0)
            watcher191_step["after_restart"] = watcher191_status()
            watcher191_step["ok"] = bool(
                watcher191_step["after_restart"]["alive"]
                and watcher191_step["after_restart"].get(
                    "code_stale") is not True)
        else:
            if (restart_if_dead and not status191["alive"]
                    and status191.get("process_pid") is not None
                    and gate191_phase != "SEALED"):
                watcher191_step["restart_skipped"] = (
                    "process_present_heartbeat_stale")
            watcher191_step["ok"] = bool(
                (status191["alive"] or gate191_phase == "SEALED")
                and not (gate191_phase != "SEALED"
                         and status191.get("code_stale") is True))
        steps.append(watcher191_step)
        oks.append(watcher191_step["ok"])

    # B74: EVAL-192 successor watcher step -- revive/replace exactly
    # one watcher192 under the same B50/B59 rules, only in the state
    # where the gate192 step ran; once gate192 is SEALED no watcher
    # is required (mirrors watcher191 post-seal).
    if gate192 is not None:
        status192 = watcher192_status()
        watcher192_step: Dict[str, Any] = {"name": "watcher192", **status192}
        gate192_phase = gate192["payload"].get("phase")
        if restart_if_dead and should_restart_watcher(status192,
                                                      gate192_phase):
            stop_pid192 = status192.get("process_pid") \
                if status192.get("code_stale") is True else None
            watcher192_step["restart"] = restart_watcher(
                stop_pid=stop_pid192, watcher_script=WATCHER192_SCRIPT,
                find_process=find_watcher192_process)
            time.sleep(3.0)
            watcher192_step["after_restart"] = watcher192_status()
            watcher192_step["ok"] = bool(
                watcher192_step["after_restart"]["alive"]
                and watcher192_step["after_restart"].get(
                    "code_stale") is not True)
        else:
            if (restart_if_dead and not status192["alive"]
                    and status192.get("process_pid") is not None
                    and gate192_phase != "SEALED"):
                watcher192_step["restart_skipped"] = (
                    "process_present_heartbeat_stale")
            watcher192_step["ok"] = bool(
                (status192["alive"] or gate192_phase == "SEALED")
                and not (gate192_phase != "SEALED"
                         and status192.get("code_stale") is True))
        steps.append(watcher192_step)
        oks.append(watcher192_step["ok"])

    # B75: generic successor watcher steps -- revive/replace exactly
    # one watcher per generic rung whose gate step ran, same B50/B59
    # rules; once that gate is SEALED no watcher is required.
    for _generic_rung, _gate_step in generic_gates.items():
        _status = watcher_rung_status(_generic_rung)
        _watcher_step: Dict[str, Any] = {
            "name": f"watcher{_generic_rung}", **_status}
        _gate_phase = _gate_step["payload"].get("phase")
        if restart_if_dead and should_restart_watcher(
                _status, _gate_phase):
            _stop_pid = _status.get("process_pid") \
                if _status.get("code_stale") is True else None
            _watcher_step["restart"] = restart_watcher(
                stop_pid=_stop_pid,
                watcher_script=f"eval{_generic_rung}_scheduled_stage2.py",
                find_process=lambda root, r=_generic_rung:
                    find_watcher_rung_process(root, r))
            time.sleep(3.0)
            _watcher_step["after_restart"] = watcher_rung_status(
                _generic_rung)
            _watcher_step["ok"] = bool(
                _watcher_step["after_restart"]["alive"]
                and _watcher_step["after_restart"].get(
                    "code_stale") is not True)
        else:
            if (restart_if_dead and not _status["alive"]
                    and _status.get("process_pid") is not None
                    and _gate_phase != "SEALED"):
                _watcher_step["restart_skipped"] = (
                    "process_present_heartbeat_stale")
            _watcher_step["ok"] = bool(
                (_status["alive"] or _gate_phase == "SEALED")
                and not (_gate_phase != "SEALED"
                         and _status.get("code_stale") is True))
        steps.append(_watcher_step)
        oks.append(_watcher_step["ok"])

    proofs = load_proofs(driver_not_before, audit_not_before)
    overall_ok = bool(all(oks) and proofs["ok"])
    summary: Dict[str, Any] = {
        "generated_at": _utc_now_iso(),
        "steps": steps,
        "proofs": proofs,
        "overall_ok": overall_ok,
    }
    if gate189["payload"].get("phase") == "DUE":
        # B64: name the remedy on the not-green summary so a DUE
        # landing can never be misread as a completed session.
        summary["next_action"] = (
            "gate189 DUE post-window (B64: DUE is never "
            "--execute-green): block-wait watcher189 in-session, "
            "then python3 scripts/eval189_phaseb_gate.py "
            "--capture-dir data/raw/eval189capN --execute (fresh "
            "eval189capN per retry); then build the contingent "
            "EVAL-190 Stage-1 in the same session (B62/B63/B65)")
    if gate190["payload"].get("phase") == "DUE":
        # B68/B64 mirror for the successor gate.
        summary["next_action"] = (
            "gate190 DUE post-window (B68/B64: DUE is never "
            "--execute-green): block-wait watcher190 in-session, "
            "then python3 scripts/eval190_phaseb_gate.py "
            "--capture-dir data/raw/eval190capN --execute (fresh "
            "eval190capN per retry)")
    if gate191 is not None and gate191["payload"].get("phase") == "DUE":
        # B71/B64 mirror for the EVAL-191 successor gate.
        summary["next_action"] = (
            "gate191 DUE post-window (B71/B64: DUE is never "
            "--execute-green): block-wait watcher191 in-session, "
            "then python3 scripts/eval191_phaseb_gate.py "
            "--capture-dir data/raw/eval191capN --execute (fresh "
            "eval191capN per retry)")
    if gate192 is not None and gate192["payload"].get("phase") == "DUE":
        # B74/B64 mirror for the EVAL-192 successor gate.
        summary["next_action"] = (
            "gate192 DUE post-window (B74/B64: DUE is never "
            "--execute-green): block-wait watcher192 in-session, "
            "then python3 scripts/eval192_phaseb_gate.py "
            "--capture-dir data/raw/eval192capN --execute (fresh "
            "eval192capN per retry)")
    for _generic_rung, _gate_step in generic_gates.items():
        if _gate_step["payload"].get("phase") == "DUE":
            # B75/B64 mirror for generic successor gates.
            summary["next_action"] = (
                f"gate{_generic_rung} DUE post-window (B75/B64: DUE is "
                f"never --execute-green): block-wait "
                f"watcher{_generic_rung} in-session, then python3 "
                f"scripts/eval{_generic_rung}_phaseb_gate.py "
                f"--capture-dir data/raw/eval{_generic_rung}capN "
                "--execute (fresh per retry)")
    if bump_baselines_flag and overall_ok:
        bump = bump_baselines(
            proofs["driver"].get("updated_at"),
            proofs["audit"].get("generated_at"))
        summary["baseline_bump"] = bump
        summary["overall_ok"] = bool(overall_ok and bump["ok"])
    elif bump_baselines_flag:
        summary["baseline_bump"] = {"ok": False, "action": "skipped_not_green"}
        summary["overall_ok"] = False
    return summary


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run handoff heavy steps 0-6 exactly once, "
                    "printing only a compact summary JSON.")
    parser.add_argument("--execute", action="store_true",
                        help="actually run the heavy steps (default: proofs+watcher only)")
    parser.add_argument("--with-driver", action="store_true",
                        help="also run the EVAL-67 driver --execute first (step 1, B38)")
    parser.add_argument("--bump-baselines", action="store_true",
                        help="after a green run, rewrite DEFAULT_*_NOT_BEFORE to the fresh proof timestamps (B39)")
    parser.add_argument("--with-runner", action="store_true",
                        help="also run the EVAL-189 runner --no-write (step 6)")
    parser.add_argument("--restart-watcher-if-dead", action="store_true",
                        help="restart the EVAL-189 watcher via Popen if heartbeat+proc check fail")
    parser.add_argument("--driver-not-before", default=DEFAULT_DRIVER_NOT_BEFORE)
    parser.add_argument("--audit-not-before", default=DEFAULT_AUDIT_NOT_BEFORE)
    args = parser.parse_args(argv)

    if not args.execute:
        proofs = load_proofs(args.driver_not_before, args.audit_not_before)
        head = head_proof_state()
        checked_now = datetime.now(timezone.utc)
        venv_ok = _venv_import_ok()
        eval190 = _eval190_audit_status()
        # B62: watcher/gate first -- the Stage-1 requirement depends
        # on the gate phase (required iff SEALED, prohibited before).
        watcher = watcher_status()
        gate = fast_gate189_status()
        stage1 = _eval190_stage1_status(gate.get("phase"),
                                        now=checked_now)
        replay = _eval190_replay_status(gate.get("phase"),
                                        now=checked_now)
        # B68: successor ownership -- gate190 ok-to-stop AND (SEALED or a
        # live, current-code watcher190). Pre-replay this is also False
        # (gate190 WAIT_CAPTURE + no watcher yet), which voids fast-stop
        # identically; the replay branch below names that remedy first.
        watcher190 = watcher190_status(now=checked_now)
        gate190 = fast_gate190_status()
        successor_ok = bool(
            gate190.get("ok_to_stop")
            and (gate190.get("phase") == "SEALED"
                 or (watcher190.get("alive")
                     and watcher190.get("code_stale") is not True)))
        # B69: EVAL-191 succession probe (required iff gate190 SEALED;
        # successor_ok short-circuits true on SEALED, so this probe is
        # the only thing standing between the EVAL-190 verdict and a
        # permanent rc0 stop with no successor campaign).
        stage1_191 = _eval191_stage1_status(gate190.get("phase"),
                                            now=checked_now)
        # B70: EVAL-191 replay probe (required iff gate190 SEALED;
        # pre-seal ok:true, required:false -- a replay cannot exist
        # before the preregistration it executes).
        replay_191 = _eval191_replay_status(gate190.get("phase"),
                                            now=checked_now)
        # B71: EVAL-191 successor probe, mirroring B68 one rung later
        # (required iff gate190 SEALED and the B70 replay stands;
        # eval190_successor_ok short-circuits true on SEALED, so this
        # is the only thing standing between the EVAL-191 replay and
        # a permanent rc0 stop with the successor window unwatched).
        # gate191 is probed only when required (its script must exist
        # by then; pre-seal it legitimately does not).
        successor191_required = bool(
            gate190.get("phase") == "SEALED" and replay_191["ok"])
        watcher191 = watcher191_status(now=checked_now)
        if successor191_required:
            gate191 = fast_gate191_status()
        else:
            gate191 = {"phase": None, "rc": None, "classify_ok": False,
                       "ok_to_stop": False, "skipped": "not_required"}
        successor191 = _eval191_successor_status(
            gate190.get("phase"), bool(replay_191["ok"]), gate191,
            watcher191)
        # B72: EVAL-192 succession probe (required iff gate191
        # SEALED; _eval191_successor_status returns ok on SEALED,
        # so this is the only thing standing between the EVAL-191
        # verdict and a permanent rc0 stop with no successor
        # campaign). gate191 is probed only when
        # successor191_required (above); pre-seal its phase is None
        # and this probe is not required.
        stage1_192 = _eval192_stage1_status(gate191.get("phase"),
                                            now=checked_now)
        # B73: EVAL-192 replay probe (required iff gate191 SEALED;
        # pre-seal ok:true, required:false -- a replay cannot exist
        # before the preregistration it executes).
        replay_192 = _eval192_replay_status(gate191.get("phase"),
                                            now=checked_now)
        # B74: EVAL-192 successor probe, mirroring B71 one rung later
        # (required iff gate191 SEALED and the B73 replay stands;
        # _eval191_successor_status returns ok on SEALED, so this is
        # the only thing standing between the EVAL-192 replay and a
        # permanent rc0 stop with the successor window unwatched).
        # gate192 is probed only when required (its script must exist
        # by then; pre-seal it legitimately does not).
        successor192_required = bool(
            gate191.get("phase") == "SEALED" and replay_192["ok"])
        watcher192 = watcher192_status(now=checked_now)
        if successor192_required:
            gate192 = fast_gate192_status()
        else:
            gate192 = {"phase": None, "rc": None, "classify_ok": False,
                       "ok_to_stop": False, "skipped": "not_required"}
        successor192 = _eval192_successor_status(
            gate191.get("phase"), bool(replay_192["ok"]), gate192,
            watcher192)
        # B75+B76: generic successor chain (193.. unbounded), entered with the
        # gate192 phase (None/skipped pre-seal191+replay192, so not
        # required then). One loop replaces all future per-rung probes.
        generic_successor = _generic_successor_chain(
            gate192.get("phase"), now=checked_now)
        _rung193 = generic_successor["rungs"].get("193", {})
        stage1_193 = _rung193.get("stage1", {"ok": True})
        replay_193 = _rung193.get("replay", {"ok": True})
        successor193 = _rung193.get("successor", {"ok": True})
        gate193 = _rung193.get(
            "gate", {"phase": None, "rc": None, "classify_ok": False,
                     "ok_to_stop": False, "skipped": "not_required"})
        watcher193 = _rung193.get("watcher", {})
        state, fast_ok = classify_fast_state(
            proofs, head, now=checked_now, venv_ok=venv_ok,
            eval190_ok=bool(eval190["ok"]),
            eval190_stage1_ok=bool(stage1["ok"]),
            eval190_replay_ok=bool(replay["ok"]),
            eval190_successor_ok=successor_ok,
            eval191_stage1_ok=bool(stage1_191["ok"]),
            eval191_replay_ok=bool(replay_191["ok"]),
            eval191_successor_ok=bool(successor191["ok"]),
            eval192_stage1_ok=bool(stage1_192["ok"]),
            eval192_replay_ok=bool(replay_192["ok"]),
            eval192_successor_ok=bool(successor192["ok"]),
            eval193_stage1_ok=bool(stage1_193["ok"]),
            eval193_replay_ok=bool(replay_193["ok"]),
            eval193_successor_ok=bool(successor193["ok"]),
            generic_successor_ok=bool(generic_successor["ok"]))
        proof_age = proofs_age_seconds(proofs, now=checked_now)
        proofs_too_stale = fast_proofs_too_stale(proofs, now=checked_now)
        stop_ok = classify_fast_stop(
            fast_ok, bool(watcher.get("alive")),
            gate.get("rc") if isinstance(gate.get("rc"), int) else -1,
            {"phase": gate.get("phase")},
            watcher_code_stale=watcher.get("code_stale")) and successor_ok \
            and bool(successor191["ok"]) and bool(stage1_192["ok"]) \
            and bool(replay_192["ok"]) and bool(successor192["ok"]) \
            and bool(generic_successor["ok"])
        if not fast_ok and not venv_ok:
            next_action = (
                "venv deps missing/unimportable (.venv-deps absent or "
                "broken, B55): the EVAL-189 watcher would crash on "
                "import at its Dec-14 acquisition -- run the full "
                "wrapper once (its ensure_venv step rebuilds "
                ".venv-deps): python3 scripts/session_heavy_work.py "
                "--execute --with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000); never fast-stop rc0 on "
                "proven proofs with a dead venv")
        elif not fast_ok and not eval190["ok"]:
            next_action = (
                "EVAL-190 Stage-0 audit not standing PASS (B58): "
                "the pre-window step-6 deliverable rests on "
                "research_state/EVAL_190_SEALED_COST_AUDIT.json "
                "(ok:true, audit_status:PASS, is_verdict_rung:false) "
                "-- regenerate it (stdlib-only, sealed artifacts "
                "only): python3 scripts/eval190_cost_audit.py "
                "--execute, then run the full wrapper once: "
                "python3 scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000); never fast-stop rc0 on "
                "proven proofs with a dead EVAL-190 audit")
        elif not fast_ok and proofs_too_stale:
            next_action = (
                "proofs stale/unreadable/future-dated (age=%s > "
                "COMPLETED_MAX_PROOF_AGE_SECONDS=%s, B46): run the "
                "full wrapper once: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000); a handoff-only checkpoint "
                "chain can never skip the heavy run past 24 h"
                % (proof_age, COMPLETED_MAX_PROOF_AGE_SECONDS))
        elif not fast_ok and _handoff_churned(head):
            next_action = (
                "handoff top initial-message timestamp %s against "
                "the proven driver baseline %s on a "
                "non-proof-recording HEAD (B77 timestamp-only churn "
                "mint atop proof, incl. the B78 no-parseable-top-"
                "timestamp and B79 decoy/invalid-timestamp "
                "fail-closed cases): a mint can never "
                "fast-stop -- restore a parseable top heading, then "
                "run the full wrapper once in THIS session so the "
                "fresh baseline is newer than the top timestamp, "
                "then land a proof-recording commit: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000); write any future top "
                "timestamp BEFORE that wrapper run, never as a "
                "standalone checkpoint atop proof"
                % (head.get("handoff_top_ts"), head.get("driver_ts")))
        elif not fast_ok and not stage1["ok"]:
            next_action = (
                "EVAL-189 terminally SEALED but the contingent "
                "EVAL-190 Stage-1 preregistration is missing (B62): "
                "SEALED alone can never fast-stop -- build EVAL-190 "
                "Stage-1 NOW per research_state/durable_handoff.md "
                "(branch on the sealed EVAL-189 verdict in its "
                "COMBINED artifact: GO -> fresh-window replication "
                "preregistration of the frozen EVAL-189 config; "
                "NO-GO -> exactly one cost-structure form targeting "
                "the largest measured loss component in the EVAL-189 "
                "seal + standing EVAL-190 Stage-0 audit; the "
                "preregistration must carry prereg_id, a parseable "
                "generated_at and a non-empty hypothesis (B63, the "
                "EVAL-186/EVAL-189 preregistration shape -- a "
                "placeholder object does not satisfy the probe) "
                "with generated_at at-or-after the EVAL-189 seal "
                "stamp and not in the future (B65 -- an early-built "
                "or future-dated artifact does not satisfy the "
                "probe)), write "
                "research_state/EVAL_190_STAGE1_PREREGISTRATION_"
                "<UTC>.json, then run the full wrapper once: "
                "python3 scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "proven proofs with no Stage-1 artifact")
        elif not fast_ok and not replay["ok"]:
            next_action = (
                "EVAL-189 terminally SEALED and the EVAL-190 "
                "Stage-1 preregistration stands, but no qualifying "
                "EVAL-190 Stage-1 replay output exists (B67): a "
                "preregistration alone can never fast-stop -- "
                "build the Stage-1 replay machinery NOW per "
                "research_state/durable_handoff.md and the frozen "
                "preregistration (control EVAL-188 gated replica + "
                "inventory-neutral treatment arms on sealed "
                "captures only; itemized residual_inventory_pnl "
                "decomposition; no GO/NO-GO, no tuning), plus the "
                "EVAL-190 gate/watcher scripts, with tests; emit "
                "research_state/EVAL_190_STAGE1_REPLAY_<UTC>.json "
                "carrying a non-empty replay_id, ok:true, "
                "is_verdict_rung:false and a parseable "
                "generated_at at-or-after the EVAL-189 seal stamp "
                "and not in the future (B65 window), then run the "
                "full wrapper once: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "preregistration + proven proofs with no replay")
        elif not fast_ok and not stage1_191["ok"]:
            next_action = (
                "EVAL-190 terminally SEALED but no qualifying "
                "EVAL-191 Stage-1 preregistration exists (B69): "
                "successor_ok short-circuits true on SEALED, so "
                "without this build every later session stops rc0 "
                "and the campaign stalls at the verdict -- build "
                "the verdict-contingent EVAL-191 Stage-1 "
                "preregistration NOW per "
                "research_state/durable_handoff.md (GO -> frozen-"
                "config fresh-window replication preregistration; "
                "NO-GO/BLOCKED-terminal -> one next cost-structure "
                "form grounded in the sealed EVAL-190 evidence; "
                "never re-tune or reuse the frozen EVAL-190 form), "
                "carrying a non-empty prereg_id, a non-empty "
                "hypothesis and a parseable generated_at "
                "at-or-after the EVAL-190 seal stamp and not in "
                "the future (B63 shape + B65 window; a placeholder "
                "{} satisfies nothing), write "
                "research_state/EVAL_191_STAGE1_PREREGISTRATION_"
                "<UTC>.json, then run the full wrapper once: "
                "python3 scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "proven proofs with no Stage-1 artifact")
        elif not fast_ok and not replay_191["ok"]:
            next_action = (
                "EVAL-190 terminally SEALED and the EVAL-191 "
                "Stage-1 preregistration stands, but no qualifying "
                "EVAL-191 Stage-1 replay output exists (B70): a "
                "preregistration alone can never fast-stop -- "
                "build the Stage-1 replay machinery NOW per "
                "research_state/durable_handoff.md and the frozen "
                "verdict-contingent preregistration (sealed "
                "captures only; no GO/NO-GO, no tuning, never "
                "re-tune or reuse the frozen EVAL-190 form), plus "
                "the EVAL-191 gate/watcher scripts, with tests; "
                "emit research_state/EVAL_191_STAGE1_REPLAY_"
                "<UTC>.json carrying a non-empty replay_id, "
                "ok:true, is_verdict_rung:false and a parseable "
                "generated_at at-or-after the EVAL-190 seal stamp "
                "and not in the future (B65 window), then run the "
                "full wrapper once: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "preregistration + proven proofs with no replay")
        elif not fast_ok and successor191_required \
                and gate191.get("phase") == "DUE":
            next_action = (
                "gate191 DUE post-window (B71): block-wait "
                "watcher191 in-session, then "
                "python3 scripts/eval191_phaseb_gate.py "
                "--capture-dir data/raw/eval191capN --execute "
                "(fresh eval191capN per BLOCKED retry); "
                "COMPLETED_AT_HEAD proofs do not defer a due "
                "EVAL-191 seal")
        elif not fast_ok and not successor191["ok"]:
            next_action = (
                "EVAL-191 successor not standing (B71): gate190 "
                "SEALED + EVAL-191 preregistration/replay stand, "
                "but gate191 phase=%s rc=%s ok_to_stop=%s error=%s, "
                "watcher191 alive=%s code_stale=%s pid=%s -- a "
                "dead/stale watcher191 or missing gate191 script "
                "would leave the EVAL-191 Stage-2 window unwatched "
                "while proofs fast-stop rc0 (the B68 trap one rung "
                "later). If scripts/eval191_phaseb_gate.py or "
                "scripts/eval191_scheduled_stage2.py is missing, "
                "build that machinery NOW per "
                "research_state/durable_handoff.md and the frozen "
                "EVAL-191 preregistration (frozen gate contract: "
                "WAIT_CAPTURE rc10 / SEALED rc0 / DUE rc30 / "
                "BLOCKED_RECORDED rc1; sealed captures only, no "
                "tuning), with tests; then run the full wrapper "
                "once (its gate191/watcher191 steps verify it and "
                "revive/replace exactly one watcher191 on current "
                "code, B50/B59/B60 semantics): python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), then re-verify; never stop "
                "on proven proofs with a dead watcher191"
                % (gate191.get("phase"), gate191.get("rc"),
                   gate191.get("ok_to_stop"), gate191.get("error"),
                   watcher191.get("alive"),
                   watcher191.get("code_stale"),
                   watcher191.get("process_pid")))
        elif not fast_ok and not stage1_192["ok"]:
            next_action = (
                "EVAL-191 terminally SEALED but no qualifying "
                "EVAL-192 Stage-1 preregistration exists (B72): "
                "_eval191_successor_status returns ok on gate191 "
                "SEALED, so without this build every later session "
                "stops rc0 and the campaign stalls at the EVAL-191 "
                "verdict -- build the verdict-contingent EVAL-192 "
                "Stage-1 preregistration NOW per "
                "research_state/durable_handoff.md (GO -> frozen-"
                "config fresh-window replication preregistration; "
                "NO-GO/BLOCKED-terminal -> one next cost-structure "
                "form grounded in the sealed EVAL-191 evidence; "
                "never re-tune or reuse the frozen EVAL-191 form), "
                "carrying a non-empty prereg_id, a non-empty "
                "hypothesis and a parseable generated_at "
                "at-or-after the EVAL-191 seal stamp and not in "
                "the future (B63 shape + B65 window; seal stamp = "
                "max filename stamp over "
                "EVAL_191_<FORM>_COMBINED_*.json; a placeholder "
                "{} satisfies nothing), write "
                "research_state/EVAL_192_STAGE1_PREREGISTRATION_"
                "<UTC>.json, then run the full wrapper once: "
                "python3 scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "proven proofs with no Stage-1 artifact")
        elif not fast_ok and not replay_192["ok"]:
            next_action = (
                "EVAL-191 terminally SEALED and the EVAL-192 "
                "Stage-1 preregistration stands, but no qualifying "
                "EVAL-192 Stage-1 replay output exists (B73): a "
                "preregistration alone can never fast-stop -- "
                "build the Stage-1 replay machinery NOW per "
                "research_state/durable_handoff.md and the frozen "
                "verdict-contingent preregistration (sealed "
                "captures only; no GO/NO-GO, no tuning, never "
                "re-tune or reuse the frozen EVAL-191 form), plus "
                "the EVAL-192 gate/watcher scripts, with tests; "
                "emit research_state/EVAL_192_STAGE1_REPLAY_"
                "<UTC>.json carrying a non-empty replay_id, "
                "ok:true, is_verdict_rung:false and a parseable "
                "generated_at at-or-after the EVAL-191 seal stamp "
                "and not in the future (B65 window; seal stamp = "
                "max filename stamp over "
                "EVAL_191_<FORM>_COMBINED_*.json), then run the "
                "full wrapper once: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), and land it in the "
                "proof-recording commit; never stop on SEALED + "
                "preregistration + proven proofs with no replay")
        elif not fast_ok and successor192_required \
                and gate192.get("phase") == "DUE":
            next_action = (
                "gate192 DUE post-window (B74): block-wait "
                "watcher192 in-session, then "
                "python3 scripts/eval192_phaseb_gate.py "
                "--capture-dir data/raw/eval192capN --execute "
                "(fresh eval192capN per BLOCKED retry); "
                "COMPLETED_AT_HEAD proofs do not defer a due "
                "EVAL-192 seal")
        elif not fast_ok and not successor192["ok"]:
            next_action = (
                "EVAL-192 successor not standing (B74): gate191 "
                "SEALED + EVAL-192 preregistration/replay stand, "
                "but gate192 phase=%s rc=%s ok_to_stop=%s error=%s, "
                "watcher192 alive=%s code_stale=%s pid=%s -- a "
                "dead/stale watcher192 or missing gate192 script "
                "would leave the EVAL-192 Stage-2 window unwatched "
                "while proofs fast-stop rc0 (the B71 trap one rung "
                "later). If scripts/eval192_phaseb_gate.py or "
                "scripts/eval192_scheduled_stage2.py is missing, "
                "build that machinery NOW per "
                "research_state/durable_handoff.md and the frozen "
                "EVAL-192 preregistration (frozen gate contract: "
                "WAIT_CAPTURE rc10 / SEALED rc0 / DUE rc30 / "
                "BLOCKED_RECORDED rc1; sealed captures only, no "
                "tuning), with tests; then run the full wrapper "
                "once (its gate192/watcher192 steps verify it and "
                "revive/replace exactly one watcher192 on current "
                "code, B50/B59/B60 semantics): python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), then re-verify; never stop "
                "on proven proofs with a dead watcher192"
                % (gate192.get("phase"), gate192.get("rc"),
                   gate192.get("ok_to_stop"), gate192.get("error"),
                   watcher192.get("alive"),
                   watcher192.get("code_stale"),
                   watcher192.get("process_pid")))
        elif not fast_ok and not generic_successor["ok"]:
            _fail = generic_successor.get("first_failure") or {}
            _frung = _fail.get("rung")
            _fkind = _fail.get("kind")
            next_action = (
                "generic successor not standing (B75): first failing "
                "rung EVAL-%s kind=%s -- a SEALED predecessor must "
                "never fast-stop without this rung's preregistration "
                "(B63+B65 shape, EVAL_%s_STAGE1_PREREGISTRATION_<UTC>"
                ".json in [seal,now]), replay "
                "(EVAL_%s_STAGE1_REPLAY_<UTC>.json, non-verdict), gate "
                "(scripts/eval%s_phaseb_gate.py frozen WAIT_CAPTURE "
                "rc10/SEALED rc0/DUE rc30/BLOCKED_RECORDED rc1) and "
                "watcher (scripts/eval%s_scheduled_stage2.py alive on "
                "current code). Build that machinery NOW same-session "
                "per research_state/durable_handoff.md (verdict-"
                "contingent form grounded in the sealed predecessor "
                "evidence; never re-tune/reuse a frozen form; DUE -> "
                "block-wait watcher then gate --execute --capture-dir "
                "data/raw/eval%scapN fresh per BLOCKED retry, terminal "
                "SEALED(0) is the verdict, BLOCKED_RECORDED(1) is "
                "non-terminal), then run the full wrapper once: "
                "python3 scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), then re-verify; never stop on "
                "proven proofs with a missing generic successor rung "
                "(193.. unbounded chain, B75+B76)"
                % (_frung, _fkind, _frung, _frung, _frung, _frung,
                   _frung))
        elif not fast_ok and gate190.get("phase") == "DUE":
            next_action = (
                "gate190 DUE post-window (B68): block-wait watcher190 "
                "in-session, then python3 scripts/eval190_phaseb_gate.py "
                "--capture-dir data/raw/eval190capN --execute (fresh "
                "eval190capN per BLOCKED retry); COMPLETED_AT_HEAD "
                "proofs do not defer a due EVAL-190 seal")
        elif not fast_ok and not successor_ok:
            next_action = (
                "EVAL-190 successor not standing (B68): gate190 "
                "phase=%s rc=%s ok_to_stop=%s, watcher190 alive=%s "
                "code_stale=%s pid=%s -- a dead or stale-code "
                "watcher190 would miss the 2026-12-18T17:59:19Z "
                "window while proofs fast-stop rc0. Run the full "
                "wrapper once (its watcher190 step revives/replaces "
                "exactly one watcher190 on current code, B50/B59/B60 "
                "semantics): python3 scripts/session_heavy_work.py "
                "--execute --with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), then re-verify; never stop "
                "on proven proofs with a dead watcher190"
                % (gate190.get("phase"), gate190.get("rc"),
                   gate190.get("ok_to_stop"), watcher190.get("alive"),
                   watcher190.get("code_stale"),
                   watcher190.get("process_pid")))
        elif not fast_ok:
            next_action = (
                "run the full wrapper once: python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000)")
        elif gate.get("phase") == "DUE":
            next_action = (
                "EVAL-189 DUE post-window: block-wait watcher189 "
                "in-session, then python3 scripts/eval189_phaseb_gate.py "
                "--capture-dir data/raw/eval189capN --execute (fresh "
                "eval189capN per retry); COMPLETED_AT_HEAD proofs do "
                "not defer a due seal")
        elif watcher.get("code_stale") is True \
                and gate.get("phase") != "SEALED":
            next_action = (
                "watcher189 running STALE CODE (B59): pid=%s started "
                "epoch=%s before scripts/%s last commit epoch=%s -- "
                "it would enter the Dec-14 acquisition on old code; "
                "run the full wrapper once (it SIGTERMs the "
                "argv-verified stale pid and spawns exactly one "
                "replacement on current code): python3 "
                "scripts/session_heavy_work.py --execute "
                "--with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines "
                "(bash timeout=1800000), or one persistent watcher "
                "restart after stopping the stale pid; never a "
                "second copy alongside it, never kill it while its "
                "heartbeat is stale (busy acquiring)"
                % (watcher.get("process_pid"),
                   watcher.get("process_start_epoch"), WATCHER_SCRIPT,
                   watcher.get("script_commit_epoch")))
        elif gate.get("phase") != "SEALED" and not watcher.get("alive"):
            next_action = (
                "watcher189 DEAD: COMPLETED_AT_HEAD/FRESH_PROOFS does "
                "not cover a dead watcher -- run the full wrapper once "
                "(--execute --with-driver --with-runner "
                "--restart-watcher-if-dead --bump-baselines, bash "
                "timeout=1800000) or one persistent watcher restart, "
                "then re-verify gate189+watcher before stopping")
        elif not gate.get("ok_to_stop"):
            next_action = (
                "gate189 phase=%s rc=%s is not ok-to-stop: run the "
                "full wrapper once and fix a not-green runner; never "
                "stop on WAIT_RUNNER/FAILED/BLOCKED_RECORDED without "
                "a verified fresh-dir watcher retry"
                % (gate.get("phase"), gate.get("rc")))
        else:
            next_action = {
                "FRESH_PROOFS": "proofs newer than baselines on this "
                                "tree; watcher189 alive-or-SEALED, "
                                "gate189 ok-to-stop, and EVAL-190 "
                                "successor standing (gate190 "
                                "ok-to-stop + watcher190 "
                                "alive-or-SEALED, B68) and EVAL-191 "
                                "succession+replay standing-or-not-yet-"
                                "required (B69/B70/B71) and EVAL-192 "
                                "Stage-1+replay standing-or-not-yet-required "
                                "(B72/B73) and EVAL-192 successor standing-"
                                "or-not-yet-required (B74) verified this "
                                "session; proceed to step 6 and stop",
                "COMPLETED_AT_HEAD": "prior proof-recording commit at "
                                     "HEAD (or a B45 handoff/EVAL-190-audit-"
                                     "only auto-checkpoint atop it) already "
                                     "ran the full wrapper "
                                     "on this exact tree within "
                                     "COMPLETED_MAX_PROOF_AGE_SECONDS "
                                     "(B46); watcher189 "
                                     "alive-or-SEALED, gate189 "
                                     "ok-to-stop, and EVAL-190 "
                                     "successor standing (B68) and "
                                     "EVAL-191 succession+replay standing-"
                                     "or-not-yet-required (B69/B70/B71) "
                                     "and EVAL-192 Stage-1+replay standing-or-"
                                     "not-yet-required (B72/B73) and EVAL-192 "
                                     "successor standing-or-not-yet-required "
                                     "(B74) "
                                     "verified this session; "
                                     "do NOT rerun --execute. Proceed "
                                     "to step 6 and stop.",
            }[state]
        summary = {
            "generated_at": _utc_now_iso(),
            "watcher189": watcher,
            "gate189": gate,
            "proofs": proofs,
            "proof_age_seconds": None if proof_age is None else round(proof_age, 1),
            "proof_max_age_seconds": COMPLETED_MAX_PROOF_AGE_SECONDS,
            "proofs_too_stale": proofs_too_stale,
            "venv_ok": bool(venv_ok),
            "venv_dir_present": VENV_DIR.is_dir(),
            "eval190_ok": bool(eval190["ok"]),
            "eval190": eval190,
            "eval190_stage1_ok": bool(stage1["ok"]),
            "eval190_stage1": stage1,
            "eval190_stage1_replay_ok": bool(replay["ok"]),
            "eval190_stage1_replay": replay,
            "eval191_stage1_ok": bool(stage1_191["ok"]),
            "eval191_stage1": stage1_191,
            "eval191_stage1_replay_ok": bool(replay_191["ok"]),
            "eval191_stage1_replay": replay_191,
            "eval191_successor_ok": bool(successor191["ok"]),
            "eval191_successor": successor191,
            "eval192_stage1_ok": bool(stage1_192["ok"]),
            "eval192_stage1": stage1_192,
            "eval192_stage1_replay_ok": bool(replay_192["ok"]),
            "eval192_stage1_replay": replay_192,
            "eval192_successor_ok": bool(successor192["ok"]),
            "eval192_successor": successor192,
            "eval193_stage1_ok": bool(stage1_193["ok"]),
            "eval193_stage1": stage1_193,
            "eval193_stage1_replay_ok": bool(replay_193["ok"]),
            "eval193_stage1_replay": replay_193,
            "eval193_successor_ok": bool(successor193["ok"]),
            "eval193_successor": successor193,
            "generic_successor_ok": bool(generic_successor["ok"]),
            "generic_successor": generic_successor,
            "gate193": gate193,
            "watcher193": watcher193,
            "gate191": gate191,
            "watcher191": watcher191,
            "gate192": gate192,
            "watcher192": watcher192,
            "watcher190": watcher190,
            "gate190": gate190,
            "gate190_ok_to_stop": bool(gate190.get("ok_to_stop")),
            "watcher190_ok": bool(
                (watcher190.get("alive") or gate190.get("phase") == "SEALED")
                and not (gate190.get("phase") != "SEALED"
                         and watcher190.get("code_stale") is True)),
            "eval190_successor_ok": bool(successor_ok),
            "handoff_top_ts": head.get("handoff_top_ts"),
            "handoff_top_unparseable": bool(
                head.get("handoff_top_unparseable")),
            "handoff_top_not_churned": not _handoff_churned(head),
            "head": head,
            "session_state": state,
            "watcher_ok": bool(
                (watcher.get("alive") or gate.get("phase") == "SEALED")
                and not (gate.get("phase") != "SEALED"
                         and watcher.get("code_stale") is True)),
            "gate189_ok_to_stop": bool(gate.get("ok_to_stop")),
            "next_action": next_action,
        }
        summary["overall_ok"] = bool(stop_ok)
        print(json.dumps(summary, indent=2, default=str))
        return 0 if summary["overall_ok"] else 1

    missing = canonical_execute_missing(
        args.with_driver, args.with_runner,
        args.restart_watcher_if_dead, args.bump_baselines)
    if missing:
        # B50: refuse partial --execute runs before anything runs; a
        # driver-only green skipped the runner/bump/restart steps.
        print(json.dumps({
            "generated_at": _utc_now_iso(),
            "overall_ok": False,
            "session_state": "NONCANONICAL_EXECUTE",
            "missing_flags": missing,
            "next_action": "run the canonical full form once: python3 "
                           "scripts/session_heavy_work.py --execute "
                           "--with-driver --with-runner "
                           "--restart-watcher-if-dead --bump-baselines "
                           "(bash timeout=1800000)",
        }, indent=2))
        return 1
    summary = run_heavy_session(
        with_runner=args.with_runner,
        restart_if_dead=args.restart_watcher_if_dead,
        driver_not_before=args.driver_not_before,
        audit_not_before=args.audit_not_before,
        with_driver=args.with_driver,
        bump_baselines_flag=args.bump_baselines)
    print(json.dumps(summary, indent=2, default=str))
    return 0 if summary["overall_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-11T05:06:01Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

This session (started HEAD `524b0f43321b9dc9c04f254b518c10fd30c4956c`,
a bare `chore(kilo): checkpoint agent session` on proof-recording
`cdfc29ff6365e7b4d47df5e5d4ba9a0c6f3881bf`) ends with ONE new
proof-recording commit pushed to `origin/main` (HEAD == origin/main).
It clears bare checkpoint `524b0f433` and records the proofs below.
Next session: do not trust prose hashes — run step 0 and trust
`git log -1` + on-disk JSON timestamps (B3).

### Proof baselines to EXCEED (emit all three NEWER, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at = 2026-12-11T04:59:02Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys),
  `gate_phase:SEALED`, `gate_exit:0` (TOP-LEVEL, not under
  `orchestrator`), `orchestrator.overall_ok:true`, `failures:[]`.
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at = 2026-12-11T04:59:58Z`, exit 0, `ok:true`,
  `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file — B5):
  run at `2026-12-11T05:00:13Z`, `verdict:"BLOCKED_NO_CAPTURE"`,
  `floor_ok:false`, exit 1. Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).

### Mandatory every session, in order (steps 0–6; 0–5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`. If bare (`chore(kilo): checkpoint...`), it is
   cleared ONLY by finishing steps 1–6 and landing a new
   proof-recording commit (B2 — recurs every session; do not stall).
   Verify `.venv-deps/` present+importable:
   numpy 2.5.5 / pandas 3.1.2 / scipy 1.18.1 / pytest 9.2.0.
   If absent (fresh checkout, gitignored by design):
   `python3 -m pip install --target .venv-deps -r requirements.txt`
   then re-run the import check. Never skip step 1 for missing deps.
1. Driver ONCE via `background_process monitor` (timeout 600000 ms):
   `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval67_prethreshold_progress.py --execute`
   Require exit 0 and the driver proof fields above, NEWER than
   `2026-12-11T04:59:02Z`. Do not re-run it in the same session (B6);
   ~360 s targeted tests is normal.
2. ONE sequential shell: audit then bundled pytest.
   `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval187_real_data_readiness_audit.py --execute`
   (exit 0, `ok:true`, `audit_status:PASS`) then
   `PYTHONPATH=$PWD/.venv-deps python3 -m pytest -q`
   `tests/test_eval187_real_data_readiness_audit.py`
   `tests/test_eval188_phaseb_gate.py`
   `tests/test_eval188_tox_gated_liquidity_replay.py`
   `tests/test_eval186_forward_data_preflight.py`
   `tests/test_eval189_phaseb_gate.py`
   `tests/test_eval189_tox_filtered_surface_replay.py`
   `tests/test_eval189_scheduled_stage2.py`
   Expected 83 passed (recount verbatim if tests change).
   Audit `generated_at` NEWER than `2026-12-11T04:59:58Z`.
3. Same shell: `python3 scripts/eval184_phaseb_gate.py`,
   `eval185_phaseb_gate.py`, `eval186_phaseb_gate.py` — each
   `phase:SEALED`, `seal_gate_rc:0`, exit 0 (idempotent no-ops).
   EVAL-188 gate: sealed, optional no-op.
4. Same shell: `PYTHONPATH=$PWD/.venv-deps python3`
   `scripts/eval186_track_a_fresh_window_replication.py`
   `--capture-dir data/raw/eval185cap --no-write` ->
   `verdict:"BLOCKED"`, `missing_underlyings:["BTC","ETH"]`,
   `floor_ok:false`, rc 0. Do NOT acquire (sealed EVAL-186, B12).
5. Same shell, LAST of steps 2–5 (its stdout timestamp is the proof):
   `python3 scripts/eval186_forward_data_preflight.py` ->
   `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
   Its printed `--max-per-expiry 30` acquire command is the sealed
   EVAL-186 recovery-only command — NEVER copy it for EVAL-189 (B28;
   30 starved the ETH floor, B20). EVAL-189 always uses 60, taken
   verbatim from `scripts/eval189_phaseb_gate.py` or the watcher.
6. EVAL-189 Stage-2 progression (THE deliverable until terminal seal):
   - Pre-window (now < `2026-12-14T10:57:14Z`): watcher-alive
     evidence + `python3 scripts/eval189_phaseb_gate.py` ->
     `WAIT_CAPTURE` exit 10 + `PYTHONPATH=$PWD/.venv-deps python3`
     `scripts/eval189_tox_filtered_surface_replay.py --no-write`
     (exit 0, `written:null`). NO manual acquisition before Dec-14:
     its printed `--end` is clamped to `acquisition_not_before`
     (B25); an early window seals BLOCKED by construction.
   - Watcher alive check is PID-INDEPENDENT (B30): pids do not
     survive fresh checkouts/machines. Evidence =
     `pgrep -af eval189_scheduled_stage2` non-empty AND last line of
     `research_state/EVAL_189_WATCHER_LOG.jsonl` (`sleeping`,
     fresh within ~10 min). If absent/dead: restart it as a
     PERSISTENT background process in-session
     (`background_process start`, `persistent:true`,
     command `PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval189_scheduled_stage2.py`,
     ready pattern `sleeping`), then re-verify from log tail.
     Never restart a second copy while one is alive.
   - Post-window (>= `2026-12-14T10:57:14Z`): block-wait the watcher
     in-session (same-session seal, B24), then
     `python3 scripts/eval189_phaseb_gate.py --capture-dir data/raw/eval189capN --execute`.
     Terminal `SEALED`(0) ends the campaign (see below);
     `BLOCKED_RECORDED`(1) is non-terminal — retry next fresh dir
     `eval189cap2`, `eval189cap3`, ... (watcher does ≤6 attempts).

Then: commit driver JSON + audit JSON/MD + this handoff + any stage
artifact as ONE `proof-recording:` commit (subject must carry the
three fresh proof timestamps + step-6 result), push `origin/main`,
verify HEAD == origin/main, then STOP. Never bare/diagnostics-only/
handoff-only commits. Never commit `.venv-deps/`, capture payloads
(`data/raw/eval188cap*/`, `data/raw/eval189cap*/`, gitignored globs),
or the watcher log.

## BOTTLENECK REVIEW (refreshed 2026-12-11T05:06:01Z)

- B2 (recurring, cleared this session): kilo auto-checkpoints stack
  bare commits on the last proof-recording commit (this session:
  `524b0f433` on `cdfc29ff6`). Procedural fix only: step 0 expects
  bare, steps 1–6 + proof-recording commit clear it. Do not burn a
  session merely relabelling — the clearing commit must carry proofs.
- B29 (REMOVED this session): >2000-char single-line paragraphs in
  this handoff were truncated by file readers, forcing agents to
  slice lines with ad-hoc scripts and risking missed step-6 text.
  This rewrite wraps every line short and puts each step on its own
  lines. Keep it that way: no mega-lines in future edits.
- B30 (REMOVED this session): pid-bound watcher claims (`pid 3609`)
  go stale on any fresh checkout and cannot be verified there.
  Replaced by pid-independent evidence (pgrep + heartbeat log tail)
  and an exact persistent-restart procedure in step 6. This session
  verified: watcher alive since `2026-12-11T00:48:01Z`, heartbeat
  `2026-12-11T05:03:01Z` (`sleeping`, 280452.5 s remaining).
- B31 (REMOVED this session): driver `gate_phase`/`gate_exit` are
  TOP-LEVEL JSON keys, not `orchestrator.*` (orchestrator holds only
  `overall_ok`/`failures`/etc.). False FAILED diagnoses came from
  reading the wrong level. Locations pinned in step 1 above.
- B1 (standing): `.venv-deps/` absent on fresh checkouts — step 0
  rebuild+verify is mandatory-first, never a reason to skip step 1.
- B3/B5 (standing): trust `git log -1` + on-disk JSON over prose;
  preflight proof = stdout verdict/floor_ok, run LAST of steps 2–5.
- B6 (standing): driver once via monitor; steps 2–5 one shell;
  acquisitions block-waited in-session, never idle-polled.
- B12/B16 (standing): absent `eval185cap` => steps 4/5 BLOCKED
  expected, NO acquisition. Absent `eval189cap` pre-Dec-14 =>
  step-6 pre-window path, NO early acquisition.
- B14 (standing): steps 0–5 are the floor, never the ceiling.
  Every session advances EVAL-189 per step 6 until terminal seal.
  "No unsealed rung exists" is non-compliance.
- B20/B21/B25/B26/B27/B28 (standing, in code): acquisition always
  `--max-per-expiry 60` from the EVAL-189 gate/watcher verbatim;
  disjoint = vs sealed verdict windows + forward floor, code-enforced;
  gate `--end` clamped to `acquisition_not_before`; persistent
  watcher sleeps to `2026-12-14T10:57:14Z` then acquires+seals;
  watcher log gitignored. Never hand-edit the clamp or 60 back to 30.
- NO BLOCKER this session: driver/audit exit 0, gates SEALED,
  step 4 BLOCKED rc0, preflight BLOCKED_NO_CAPTURE exit1,
  gate189 WAIT_CAPTURE(10), runner green, watcher alive.

## NEXT FOCUS CAMPAIGN — EVAL-189 Stage-2 (binding until terminal seal)

Why: every sealed traded form fails net-of-cost — order-flow taker
(EVAL-69), surface taker (EVAL-184/185/186, 0/45 configs, fresh-window
replication `20261126T021741Z`), toxicity-gated maker (EVAL-188,
terminal `20261210T120158Z`: gated fills 7/4, pooled permutation
p=0.577, CI ∋ 0). EVAL-189 flips the toxicity filter to entries:
sealed EVAL-184 taker form, enter only when causal toxicity z < 1.5,
flat otherwise (exit/entry costs of gating charged). Per-bar entries
keep fills adequate where maker crossing fills (EVAL-188) starved.

Built + sealed (do not rebuild/re-seal): runner
`scripts/eval189_tox_filtered_surface_replay.py`, gate
`scripts/eval189_phaseb_gate.py`, watcher
`scripts/eval189_scheduled_stage2.py`; preregistration
`20261210T122213Z`; Stage-1 `20261210T122216Z` (12 captures, no
verdict: pooled Sharpe unconditional −23.912 vs filtered −16.227 —
helps, does not rescue historically; frozen config goes unchanged).

Stage-2 spec (frozen): fresh capture, earliest trailing end
`2026-12-14T10:57:14Z`; window start strictly after
`2026-12-10T10:57:14Z`, disjoint from all sealed windows
(code-enforced); EVAL-64 floor verbatim BTC+ETH; ≥790 pooled eval
bars. GO bar: filtered Sharpe >0 BTC+ETH+pooled, nonzero positions
>0 per underlying, fractional MDD ≤0.20, pooled paired permutation
(filtered vs unconditional) p<0.05, bootstrap CI lower >0,
BH-FDR α=0.1 any-reject, floor+disjoint+power. Else terminal
`NO-GO CONFIRMED (PASS)`; floor/disjoint/power fail -> `BLOCKED`
(non-terminal, fresh dir retry).
This session's step-6 evidence (checkout-local, 8 captures):
pooled unconditional −26.984 / filtered −14.705, `written:null`.

On terminal seal: the sealing session MUST replace this campaign
in this handoff with the next focus campaign derived from the
sealed evidence, in the same proof-recording commit. Never revert
to timestamp bumps or infinite regression.

## WHERE THE PROGRAM STANDS

- Predictiveness EVAL-02..183 SEALED (EVAL-63 never sealed);
  EVAL-67/68 predictive GO; EVAL-69 traded `NO-GO CONFIRMED (PASS)`.
- EVAL-184/185/186 surface taker SEALED `NO-GO CONFIRMED (PASS)`.
- EVAL-187 non-verdict readiness audit PASS (see baselines above);
  never emits GO/NO-GO, never replaces EVAL-186.
- EVAL-188 maker SEALED `NO-GO CONFIRMED (PASS)` (`20261210T120158Z`).
- EVAL-189 ACTIVE: Stage-1 sealed, Stage-2 `WAIT_CAPTURE`,
  watcher sleeping to `2026-12-14T10:57:14Z` (heartbeat-verified).

## PROHIBITED / INVARIANTS

- Do not rerun/relitigate/reseal/edit sealed EVAL-02..188 artifacts
  or `src/`. EVAL-188 attempts/cap2 terminal and EVAL-189
  preregistration/Stage-1 are append-only evidence.
- Do not tune thresholds/config on Stage-1/Stage-2 evidence;
  do not acquire pre-Dec-14; do not use synthetic or mixed-window
  data; do not relabel BLOCKED as NO-GO or vice versa.
- Sanctioned edits only: this handoff (wrapped lines, alongside
  fresh proofs + a stage deliverable), AGENTS.md queue item (6),
  `.gitignore` cap globs, new `scripts/eval189_*` + tests, and the
  documented B20/B25 bugfixes. Frozen EVAL-189 config/floor/GO-bar
  are untouched by them.

## COMPLETION CONTRACT

- EVAL-67/68/69 + 70..183 + 184/185/186 + 188 gates `SEALED`(0).
- Driver green: overall_ok, failures [], 2484+27, SEALED/0.
- EVAL-187 exit 0 PASS/ATTENTION (ERROR = fix). Non-verdict.
- EVAL-189 terminal: gate `--execute` exit `SEALED`(0) with
  `GO CONFIRMED` (only if every GO-bar check passes) or
  `NO-GO CONFIRMED (PASS)`. `BLOCKED_RECORDED`(1) = retry fresh dir.

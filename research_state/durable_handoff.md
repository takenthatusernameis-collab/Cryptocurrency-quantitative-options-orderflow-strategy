# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-11T06:08:22Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

HEAD starts on bare `chore(kilo): checkpoint agent session` commit
(B2 recurs). Clear it only by finishing steps 1–6 and landing ONE new
proof-recording commit pushed to `origin/main` (HEAD == origin/main).
Do not trust prose hashes — run step 0 and trust `git log -1` +
on-disk JSON timestamps (B3). Steps 0–5 are the floor, never the
ceiling; every session also lands ≥1 EVAL-189 Stage-2 step-6
deliverable until terminal seal. Regression-only is non-compliance.

### Proof baselines to EXCEED (emit all three NEWER, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-11T05:32:48Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys),
  `gate_phase:SEALED`, `gate_exit:0` (TOP-LEVEL, not under
  `orchestrator`), `orchestrator.overall_ok:true`,
  `orchestrator.failures:[]` (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-11T05:33:29Z`, exit 0, `ok:true`,
  `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file — B5):
  run LAST of steps 2–5, `verdict:"BLOCKED_NO_CAPTURE"`,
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
   `2026-12-11T05:32:48Z`. Do not re-run it in the same session (B6);
   ~360 s targeted tests is normal.
2. ONE sequential shell: audit then bundled pytest.
   Audit stdout is huge (full per-capture JSON, B33): redirect it
   to a temp file, then print only the summary keys.
   `PYTHONPATH=$PWD/.venv-deps python3`
   `scripts/eval187_real_data_readiness_audit.py --execute`
   `> /tmp/eval187_audit_stdout.json 2>&1; echo AUDIT_RC=$?`
   then `python3 -c "import json; d=json.load(open("
   `'research_state/EVAL_187_REAL_DATA_READINESS.json'));`
   `print(d['generated_at'], d['ok'], d['audit_status'],`
   `d['summary'])"` (require exit 0, `ok:true`, `audit_status:PASS`)
   then
   `PYTHONPATH=$PWD/.venv-deps python3 -m pytest -q`
   `tests/test_eval187_real_data_readiness_audit.py`
   `tests/test_eval188_phaseb_gate.py`
   `tests/test_eval188_tox_gated_liquidity_replay.py`
   `tests/test_eval186_forward_data_preflight.py`
   `tests/test_eval189_phaseb_gate.py`
   `tests/test_eval189_tox_filtered_surface_replay.py`
   `tests/test_eval189_scheduled_stage2.py`
   Expected 83 passed (recount verbatim if tests change).
   Audit `generated_at` NEWER than `2026-12-11T05:33:29Z`.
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
     `WAIT_CAPTURE` exit 10 + runner `--no-write` (exit 0,
     `written:null`) via `background_process monitor`
     (timeout 600000 ms, stdout redirected to `/tmp`, then print
     only `generated_at/written/n_captures/pooled`). NEVER the
     default-timeout bash shell: its 120 s cap kills the runner
     mid-replay (observed live this session, B35).
     NO manual acquisition before Dec-14: the gate's printed
     `--end` is clamped to `acquisition_not_before`
     (B25); an early window seals BLOCKED by construction.
   - Watcher alive check is PID-INDEPENDENT and heartbeat-PRIMARY
     (B30+B32): evidence = last line of
     `research_state/EVAL_189_WATCHER_LOG.jsonl` (`sleeping`, fresh
     within ~10 min) AND `pgrep -af '[e]val189_scheduled_stage2.py'`
     showing a `python3 -u scripts/eval189_scheduled_stage2.py`
     process line. A bare `pgrep` count is NOT evidence: the
     checking shell's own command line and the kilo bash launcher
     both contain the pattern and self-match (seen live this
     session). If heartbeat is stale >10 min or no python process
     line: restart it as a PERSISTENT background process in-session
     (`background_process start`, `persistent:true`, command
     `PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval189_scheduled_stage2.py`,
     ready pattern `sleeping`), then re-verify from log tail.
     Never restart a second copy while one is alive. Post-Dec-14
     a restart acquires immediately (sleep_until returns 0 once
     `now >= earliest_trailing_window_end`, watcher lines 86–139).
   - Post-window (>= `2026-12-14T10:57:14Z`): block-wait the watcher
     in-session (same-session seal, B24), then
     `python3 scripts/eval189_phaseb_gate.py --capture-dir data/raw/eval189capN --execute`.
     Terminal `SEALED`(0) ends the campaign AND activates the
     contingent EVAL-190 below (B34) in the same commit;
     `BLOCKED_RECORDED`(1) is non-terminal — retry next fresh dir
     `eval189cap2`, `eval189cap3`, ... (watcher does ≤6 attempts).

Then: commit driver JSON + audit JSON/MD + this handoff + any stage
artifact as ONE `proof-recording:` commit (subject must carry the
three fresh proof timestamps + step-6 result), push `origin/main`,
verify HEAD == origin/main, then STOP. Never bare/diagnostics-only/
handoff-only commits. Never commit `.venv-deps/`, capture payloads
(`data/raw/eval188cap*/`, `data/raw/eval189cap*/`, gitignored globs),
or the watcher log.

## BOTTLENECK REVIEW (refreshed 2026-12-11T06:08:22Z)

- B35 (REMOVED this session): EVAL-189 runner exceeds the default
  120 s bash timeout (replay finished `2026-12-11T05:37:38Z` only
  via monitor/600000 ms after a 120 s kill). Fix in step 6: runner
  ONLY via `background_process monitor` (timeout 600000 ms),
  stdout to `/tmp`, summary keys extracted — never re-run it in
  the same session once green (B6 discipline applies to step 6).
- B32 (standing, re-verified this session): watcher pgrep self-match
  false positives. Bare `pgrep -af eval189_scheduled_stage2` matches the
  checking shell itself and the kilo bash launcher, so a DEAD
  watcher still "passes" (observed live: launcher pid + checker
  pid both matched). Fix in step 6: heartbeat-PRIMARY evidence +
  bracket pattern `'[e]val189_scheduled_stage2.py'` + require an
  actual `python3 -u scripts/...` process line.
- B33 (standing): audit stdout floods agent context
  with full per-capture JSON every session (8 captures, ~9.5 s scan
  output dwarfing the 5 summary fields agents actually need).
  Fix in step 2: redirect stdout to `/tmp`, extract
  `generated_at/ok/audit_status/summary` from the rolling JSON.
- B34 (standing): post-Dec-14 dead-campaign gap. The
  watcher may seal EVAL-189 unattended (no session active), so the
  next session could find steps 0–5 green + gate SEALED with NO
  active campaign and stall in regression-only avoidance. Fix:
  the contingent EVAL-190 campaign below is pre-defined NOW and
  activates automatically on terminal seal — the sealing session
  (or first session after an unattended seal) must build it as
  its step-6 deliverable. Regression-only is never complete.
- B2 (standing, cleared this session): kilo auto-checkpoints stack
  bare commits on the last proof-recording commit. Procedural fix
  only: step 0 expects bare, steps 1–6 + proof-recording commit
  clear it. Do not burn a session merely relabelling — the
  clearing commit must carry proofs. (This session started clean
  on proof-recording `618ac59bd`; the pattern recurs regardless.)
- B29 (standing): keep every handoff line short. >2000-char
  single-line paragraphs get truncated by file readers. No
  mega-lines in future edits.
- B30 (standing, hardened by B32): pid-bound watcher claims go
  stale on fresh checkouts. Heartbeat log tail is the proof.
- B31 (standing): driver `gate_phase`/`gate_exit`/`tests_passed`/
  `diagnostics_passed` are TOP-LEVEL JSON keys, not
  `orchestrator.*`; `overall_ok`/`failures` are under
  `orchestrator.*` (no top-level `failures`). Locations pinned
  in step 1 — quote keys verbatim, never hunt for absent ones.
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
  Every session advances the active campaign per step 6 until
  terminal seal. "No unsealed rung exists" is non-compliance.
- B20/B21/B25/B26/B27/B28 (standing, in code): acquisition always
  `--max-per-expiry 60` from the EVAL-189 gate/watcher verbatim;
  disjoint = vs sealed verdict windows + forward floor, code-enforced;
  gate `--end` clamped to `acquisition_not_before`; persistent
  watcher sleeps to `2026-12-14T10:57:14Z` then acquires+seals;
  watcher log gitignored. Never hand-edit the clamp or 60 back to 30.
- NO BLOCKER this session: driver/audit exit 0, gates SEALED,
  step 4 BLOCKED rc0, preflight BLOCKED_NO_CAPTURE exit1 (rc1),
  gate189 WAIT_CAPTURE(10), runner green (monitor, B35),
  watcher alive (heartbeat `sleeping` fresh within ~10 min,
  ~276,552 s remaining to `2026-12-14T10:57:14Z`;
  pid-independent heartbeat-PRIMARY check passes:
  `python3 -u scripts/eval189_scheduled_stage2.py` process line
  present, kilo-launcher self-match excluded via `[e]val189...`
  bracket pattern; no restart needed while alive).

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
pooled unconditional −26.984338 / filtered −14.705059,
`written:null`, runner generated `2026-12-11T05:37:38Z`.

### CONTINGENT CAMPAIGN EVAL-190 (pre-defined now, B34 — build ONLY
### after EVAL-189 terminal seal; never peek/tune EVAL-189 with it)

Activates in the sealing session's proof-recording commit (or the
first session after an unattended watcher seal). Evidence base,
all sealed: predictive GO (EVAL-67/68) but traded NO-GO in every
form tried — taker order-flow (69), taker surface (184/185 grid
0/45, 186 fresh-window), maker toxicity-gated (188, fill-starved),
and (pending) taker toxicity-filtered surface (189). The signal
predicts; the traded forms have not survived costs. EVAL-190 must
therefore attack COST STRUCTURE, not re-tune a signal threshold:

- If EVAL-189 seals `GO CONFIRMED`: EVAL-190 = fresh-window
  replication of the frozen EVAL-189 config on a strictly-forward
  disjoint capture (185/186 pattern: preregistration first, frozen
  GO bar incl. permutations/CI/FDR, `--max-per-expiry 60`, floor
  verbatim). No config change, no live/paper expansion before it.
- If EVAL-189 seals `NO-GO CONFIRMED (PASS)`: EVAL-190 Stage-0 =
  non-verdict sealed-evidence cost audit (EVAL-187 style: new
  `scripts/eval190_*` synthesis over sealed artifacts ONLY, no new
  capture, no verdict) decomposing every sealed traded attempt's
  loss into hedge fees / spread crossing / turnover-repositioning /
  fill starvation, naming the single largest cost component and
  the one traded-form lever against it that no sealed rung has
  tested. Stage-1 then preregisters EXACTLY ONE new traded form
  targeting that component (new runner+gate+watcher if a fresh
  forward window is required, clamped `--end` + `60` verbatim,
  same GO-bar discipline). Signal-threshold re-grids of a sealed
  form are prohibited as the EVAL-190 hypothesis.
- Either branch: steps 0–5 remain the floor; step 6 becomes the
  EVAL-190 deliverable until its terminal seal, and its sealing
  session pre-defines the next contingent campaign the same way.
  Never revert to timestamp bumps or infinite regression.

## WHERE THE PROGRAM STANDS

- Predictiveness EVAL-02..183 SEALED (EVAL-63 never sealed);
  EVAL-67/68 predictive GO; EVAL-69 traded `NO-GO CONFIRMED (PASS)`.
- EVAL-184/185/186 surface taker SEALED `NO-GO CONFIRMED (PASS)`.
- EVAL-187 non-verdict readiness audit PASS (see baselines above);
  never emits GO/NO-GO, never replaces EVAL-186.
- EVAL-188 maker SEALED `NO-GO CONFIRMED (PASS)` (`20261210T120158Z`).
- EVAL-189 ACTIVE: Stage-1 sealed, Stage-2 `WAIT_CAPTURE`,
  watcher sleeping to `2026-12-14T10:57:14Z` (heartbeat-verified at
  `2026-12-11T05:58:01Z`).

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
  are untouched by them. `scripts/eval190_*` becomes sanctioned
  ONLY under the contingent-campaign branch above, after seal.

## COMPLETION CONTRACT

- EVAL-67/68/69 + 70..183 + 184/185/186 + 188 gates `SEALED`(0).
- Driver green: overall_ok, failures [], 2484+27, SEALED/0.
- EVAL-187 exit 0 PASS/ATTENTION (ERROR = fix). Non-verdict.
- EVAL-189 terminal: gate `--execute` exit `SEALED`(0) with
  `GO CONFIRMED` (only if every GO-bar check passes) or
  `NO-GO CONFIRMED (PASS)`. `BLOCKED_RECORDED`(1) = retry fresh dir.
  Terminal seal activates contingent EVAL-190 (above) same-commit.
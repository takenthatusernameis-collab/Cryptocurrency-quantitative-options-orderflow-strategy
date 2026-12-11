# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-11T16:08:44Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

HEAD starts on a bare `chore:` checkpoint commit (B2 recurs).
Clear it only by finishing steps 0–6 and landing ONE new
proof-recording commit pushed to `origin/main` (HEAD == origin/main).
Do not trust prose hashes — run step 0 and trust `git log -1` +
on-disk JSON timestamps (B3). Steps 0–6 are now ONE wrapper
command for steps 2–6 (B36, below); steps 0–5 alone are still
the floor, never the ceiling: every session also lands the
step-6 EVAL-189 deliverable until terminal seal. Regression-only,
timestamp-bump-only, or wrapper-fast-mode-only is non-compliance.

### Proof baselines to EXCEED (emit all fresh, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-11T15:53:28Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys),
  `gate_phase:SEALED`, `gate_exit:0` (TOP-LEVEL, not under
  `orchestrator`), `orchestrator.overall_ok:true`,
  `orchestrator.failures:[]` (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-11T15:59:43Z`, exit 0, `ok:true`,
  `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file — B5; wrapper step 5 payload):
  `generated_at` NEWER than `2026-12-11T15:59:59Z`,
  `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
  Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 2–6): `overall_ok:true`, generated NEWER
  than `2026-12-11T16:02:59Z`; bundled pytest 92 passed (8 files,
  recount verbatim from `wrapper` step if the list changes);
  gate189 `WAIT_CAPTURE` rc10 pre-window; runner `written:null`,
  generated `2026-12-11T16:00:00Z` this session (pooled
  unconditional −26.984338 / filtered −14.705059, 8 captures).

### Mandatory every session, in order (steps 0–6; steps 0–5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`. If bare (`chore(kilo): checkpoint...` or
   similar auto-checkpoint), cleared ONLY by finishing steps 1–6
   + a new proof-recording commit (B2 — recurs; do not stall).
   Ensure `.venv-deps/` present+importable (driver needs it):
   numpy 2.5.5 / pandas 3.1.2 / scipy 1.18.1 / pytest 9.2.0.
   If absent (fresh checkout, gitignored by design, B1):
   `python3 -m pip install --target .venv-deps -r requirements.txt`
   then re-run the import check. Stdlib-only fast check anytime:
   `python3 scripts/session_heavy_work.py` (no `--execute`) prints
   driver/audit proofs vs the baselines above + watcher status;
   exit 1 until steps 1–2 rerun — that failure is the point.
1. Driver ONCE via `background_process monitor` (timeout 600000 ms):
   `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval67_prethreshold_progress.py --execute`
   Require exit 0 and the driver proof fields above, NEWER than
   `2026-12-11T15:53:28Z`. Do not re-run it in the same session (B6).
2. ONE wrapper command for steps 2–6 (B36 replaces the old
   five-shell chain, audit redirect, and pgrep checks). Run it
   under an EXPLICIT long timeout (bash tool `timeout=1800000`;
   never the 120 s default, B35):
   `python3 scripts/session_heavy_work.py --execute --with-runner --restart-watcher-if-dead`
   It auto-ensures `.venv-deps` (B1), then in order: EVAL-187 audit
   (stdout captured to a temp file, B33 removed), bundled pytest
   (8 files incl. wrapper tests), gates 184/185/186 (each
   `SEALED` rc0), step 4 (`BLOCKED`, missing BTC+ETH, rc0 — no
   acquisition, sealed EVAL-186), step 5 preflight LAST
   (`BLOCKED_NO_CAPTURE`, `floor_ok:false`, rc1), gate189,
   EVAL-189 runner `--no-write` (`written:null`), watcher189
   heartbeat+`/proc`-argv check (B32 removed: heartbeat fresh
   ≤600 s AND an exact `python3 -u .../eval189_scheduled_stage2.py`
   argv match; `--restart-watcher-if-dead` detached-restarts via
   Popen only if both fail and gate189 is not SEALED).
   Require printed summary `overall_ok:true` and rc 0. Never
   hand-copy step 5's printed `--max-per-expiry 30` acquire
   command for EVAL-189 (B28; EVAL-189 always 60, from the
   gate/watcher verbatim). Never re-run the wrapper `--execute`
   in the same session once green (B6 discipline).
3. (Folded into step 2 since 2026-12-11: audit entrypoint
   `scripts/eval187_real_data_readiness_audit.py --execute`.)
4. (Folded into step 2: eval186 replication `--no-write` +
   eval186 preflight; expected BLOCKED while `eval185cap` absent.)
5. (Folded into step 2: step-5 preflight runs LAST inside the
   wrapper; its payload `generated_at` is the proof timestamp.)
6. EVAL-189 Stage-2 progression (THE deliverable until terminal seal):
   - Pre-window (now < `2026-12-14T10:57:14Z`): wrapper step 2
     already carries the deliverable — gate189 `WAIT_CAPTURE`(10),
     runner green `written:null`, watcher189 `alive:true`.
     NO manual acquisition before Dec-14: the gate's printed
     `--end` is clamped to `acquisition_not_before` (B25); an
     early window seals BLOCKED by construction.
   - Watcher restarted PRIMARY path if the wrapper reports it
     dead (fresh-checkout absence is normal, B37; this session it
     WAS dead — no log file, no process — and was restarted as a
     PERSISTENT harness process at `2026-12-11T15:58:41Z`, first
     `sleeping` heartbeat `2026-12-11T16:03:41Z`,
     240,812.5 s remaining; harness-persistent processes may not
     survive a checkout transfer, so re-verify every session):
     `background_process start`, `persistent:true`, command
     `PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval189_scheduled_stage2.py`,
     ready pattern `watcher_start`. Never a second copy while
     one is alive. The wrapper's `--restart-watcher-if-dead` is
     the detached fallback. Post-Dec-14 a restart acquires
     immediately (watcher `sleep_until` returns 0 once eligible).
   - Post-window (>= `2026-12-14T10:57:14Z`): block-wait the
     watcher in-session (same-session seal, B24), then
     `python3 scripts/eval189_phaseb_gate.py --capture-dir data/raw/eval189capN --execute`.
     Terminal `SEALED`(0) ends the campaign AND activates the
     contingent EVAL-190 below (B34) in the same commit;
     `BLOCKED_RECORDED`(1) is non-terminal — retry next fresh dir
     `eval189cap2`, `eval189cap3`, ... (watcher does ≤6 attempts;
     wrapper classifies a `DUE`(30) gate189 step ok and a
     `BLOCKED_RECORDED`(1) step NOT ok — expected, keep retrying).

Then: bump `DEFAULT_DRIVER_NOT_BEFORE` / `DEFAULT_AUDIT_NOT_BEFORE`
in `scripts/session_heavy_work.py` to the fresh timestamps (the
wrapper compares against them; handoff + wrapper defaults move
together), and commit driver JSON + audit JSON/MD + this handoff
+ the wrapper-defaults bump + any stage artifact as ONE
`proof-recording:` commit (subject must carry the three fresh
proof timestamps + step-6 result), push `origin/main`, verify
HEAD == origin/main, then STOP. Never bare/diagnostics-only/
handoff-only commits. Never commit `.venv-deps/`, capture payloads
(`data/raw/eval188cap*/`, `data/raw/eval189cap*/`, gitignored globs),
or the watcher log.

## BOTTLENECK REVIEW (refreshed 2026-12-11T16:08:44Z)

- B36 (REMOVED this session, by code): sessions burned their
  budget hand-chaining five shells — venv bootstrap, audit
  stdout redirect+summary extraction, a 7-file pytest list, three
  gates, steps 4/5, gate189, runner-under-600000 ms-monitor, and
  a bracketed pgrep — each a fresh chance to hit the 120 s cap,
  flood context, or self-match. Fix:
  `scripts/session_heavy_work.py` (+ `tests/test_session_heavy_work.py`,
  9 tests) runs steps 0/2–6 in the mandated order under one
  explicit-timeout command, captures every stdout to a temp file,
  classifies each expected verdict/rc in code, and prints one
  compact summary. Step 1 (driver) stays separate/once (B6).
  Fast mode (no flag) is the anti-avoidance check: exit 1 until
  fresh proofs exist. This session: wrapper rc0, `overall_ok:true`.
- B37 (NEW this session, mitigated): the EVAL-189 watcher does
  not exist on a fresh checkout (log gitignored, process local) —
  this session started with NO watcher log and NO process despite
  the prior handoff claiming heartbeat-verified alive. Fix in
  step 6: wrapper + fast mode detect it every session (heartbeat
  age + exact `/proc` argv); restart PRIMARY via persistent
  `background_process`, FALLBACK via wrapper Popen. Never trust a
  prior session's alive claim across checkouts.
- B32 (REMOVED by code, was standing): watcher pgrep self-match.
  The old bracket-pattern + manual process-line inspection is
  replaced by `watcher_status()` in the wrapper (heartbeat-PRIMARY
  ≤600 s + exact argv tokens `python*` + script basename).
- B33 (REMOVED by code, was standing): audit stdout flood. The
  wrapper captures it to a temp file and reports only
  `generated_at/audit_status/rc/summary`-class keys.
- B35 (REMOVED by code, was standing): runner/pytest exceeding
  the 120 s default shell cap. One explicit `timeout=1800000`
  run; per-step subprocess timeouts inside the wrapper
  (audit 600 s, pytest/runner 1800 s, gates/step4/step5 300–600 s).
- B1 (REMOVED for steps 2–6 by code; standing for step 1): the
  wrapper `ensure_venv()` rebuilds `.venv-deps` automatically
  when the import probe fails. The driver (step 1) still needs
  the one-line pip bootstrap in step 0 on fresh checkouts.
- B34 (standing): post-Dec-14 dead-campaign gap. The watcher may
  seal EVAL-189 unattended, so the next session could find
  everything green + gate SEALED with NO active campaign. Fix:
  contingent EVAL-190 below pre-defined NOW, activates on
  terminal seal — the sealing session (or first after an
  unattended seal) builds it as its step-6 deliverable.
- B2 (standing, cleared this session): kilo auto-checkpoints
  stack bare commits. Procedural fix: step 0 expects bare,
  steps 1–6 + proof-recording commit clear it; never burn a
  session merely relabelling. (This session started on bare
  `chore: capture completed workflow run diagnostics` at
  `d2fef3a89e3e...`, HEAD == origin/main.)
- B29 (standing): keep every handoff line short. >2000-char
  single-line paragraphs get truncated by file readers.
- B30 (standing, subsumed by B32/B37 fix): pid-bound watcher
  claims go stale on fresh checkouts; heartbeat + argv are proof.
- B31 (standing): driver `gate_phase`/`gate_exit`/`tests_passed`/
  `diagnostics_passed` are TOP-LEVEL JSON keys, not
  `orchestrator.*`; `overall_ok`/`failures` are under
  `orchestrator.*` (no top-level `failures`). The wrapper's
  `load_proofs` encodes exactly this — quote keys verbatim.
- B3/B5 (standing): trust `git log -1` + on-disk JSON over prose;
  preflight proof = wrapper step-5 payload, run LAST of steps 2–5.
- B6 (standing): driver once via monitor; wrapper `--execute`
  once per session once green; acquisitions block-waited
  in-session, never idle-polled.
- B12/B16 (standing): absent `eval185cap` => step 4/5 BLOCKED
  expected, NO acquisition. Absent `eval189cap` pre-Dec-14 =>
  step-6 pre-window path, NO early acquisition.
- B14 (standing): steps 0–5 are the floor, never the ceiling.
  Every session advances the active campaign per step 6 until
  terminal seal. "No unsealed rung exists" is non-compliance.
- B20/B21/B25/B26/B27/B28 (standing, in code): acquisition always
  `--max-per-expiry 60` from the EVAL-189 gate/watcher verbatim;
  disjoint = vs sealed verdict windows + forward floor,
  code-enforced; gate `--end` clamped to `acquisition_not_before`;
  persistent watcher sleeps to `2026-12-14T10:57:14Z` then
  acquires+seals; watcher log gitignored. Never hand-edit the
  clamp or 60 back to 30.
- NO BLOCKER this session: driver rc0 (`2026-12-11T15:53:28Z`),
  wrapper rc0 `overall_ok:true` (audit PASS `2026-12-11T15:59:43Z`,
  pytest 92 passed, gates SEALED, step4 BLOCKED rc0, preflight
  BLOCKED_NO_CAPTURE rc1 at `2026-12-11T15:59:59Z`, gate189
  WAIT_CAPTURE rc10, runner green `2026-12-11T16:00:00Z`), watcher
  restarted persistent after fresh-checkout absence (B37),
  heartbeat `sleeping` fresh at `2026-12-11T16:03:41Z`.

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
This session's step-6 evidence (8 captures, wrapper runner
`2026-12-11T16:00:00Z`): pooled unconditional −26.984338 /
filtered −14.705059, `written:null`. Inconclusive historically —
the frozen config goes to Stage-2 unchanged; do not tune on this.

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
  watcher restarted persistent this session (heartbeat-verified
  `sleeping` at `2026-12-11T16:03:41Z`, re-verify every session, B37).
- Session tooling: `scripts/session_heavy_work.py` (B36) is the
  sanctioned steps 2–6 runner; its `DEFAULT_*_NOT_BEFORE` bump
  each proof session alongside this handoff.

## PROHIBITED / INVARIANTS

- Do not rerun/relitigate/reseal/edit sealed EVAL-02..188 artifacts
  or `src/`. EVAL-188 attempts/cap2 terminal and EVAL-189
  preregistration/Stage-1 are append-only evidence.
- Do not tune thresholds/config on Stage-1/Stage-2 evidence;
  do not acquire pre-Dec-14; do not use synthetic or mixed-window
  data; do not relabel BLOCKED as NO-GO or vice versa.
- Sanctioned edits only: this handoff (wrapped lines, alongside
  fresh proofs + a stage deliverable), AGENTS.md queue item (6),
  `.gitignore` cap globs, new `scripts/eval189_*` + tests, the
  documented B20/B25 bugfixes, `scripts/session_heavy_work.py`
  (+ its tests) and its `DEFAULT_*_NOT_BEFORE` proof-baseline
  bump. Frozen EVAL-189 config/floor/GO-bar are untouched by them.
  `scripts/eval190_*` becomes sanctioned ONLY under the
  contingent-campaign branch above, after seal.

## COMPLETION CONTRACT

- EVAL-67/68/69 + 70..183 + 184/185/186 + 188 gates `SEALED`(0).
- Driver green: overall_ok, failures [], 2484+27, SEALED/0.
- EVAL-187 exit 0 PASS/ATTENTION (ERROR = fix). Non-verdict.
- Wrapper `--execute` summary `overall_ok:true` rc0 (steps 2–6),
  with fresh driver/audit/preflight proofs quoted verbatim.
- EVAL-189 terminal: gate `--execute` exit `SEALED`(0) with
  `GO CONFIRMED` (only if every GO-bar check passes) or
  `NO-GO CONFIRMED (PASS)`. `BLOCKED_RECORDED`(1) = retry fresh dir.
  Terminal seal activates contingent EVAL-190 (above) same-commit.

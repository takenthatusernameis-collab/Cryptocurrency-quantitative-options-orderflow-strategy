# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-11T17:04:32Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

HEAD starts on a bare `chore:` checkpoint commit (B2 recurs).
Clear it only by finishing steps 0-6 and landing ONE new
proof-recording commit pushed to `origin/main` (HEAD == origin/main).
Do not trust prose hashes — run step 0 and trust `git log -1` +
on-disk JSON timestamps (B3). Steps 0-6 are now ONE wrapper
command (B36+B38, below); steps 0-5 alone are still the floor,
never the ceiling: every session also lands the step-6 EVAL-189
deliverable until terminal seal. Regression-only,
timestamp-bump-only, handoff-only, or wrapper-fast-mode-only is
non-compliance.

### Proof baselines to EXCEED (emit all fresh, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-11T17:00:58Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys;
  wrapper now enforces >=2484/>=27 minimums, B40 — quote the
  ACTUAL counts verbatim), `gate_phase:SEALED`, `gate_exit:0`
  (TOP-LEVEL, not under `orchestrator`),
  `orchestrator.overall_ok:true`, `orchestrator.failures:[]`
  (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-11T17:00:58Z`, exit 0,
  `ok:true`, `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file — B5; wrapper step-5 payload):
  `generated_at` NEWER than `2026-12-11T17:01:13Z`,
  `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
  Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 0-6, full flag form): `overall_ok:true`,
  generated NEWER than `2026-12-11T17:04:16Z`; bundled pytest
  96 passed (8 files, 13 in `test_session_heavy_work.py` —
  recount verbatim from `wrapper` step if the list changes);
  gate189 `WAIT_CAPTURE` rc10 pre-window (post-window a
  `BLOCKED_RECORDED` rc1 is also wrapper-ok, B42);
  runner `written:null`,
  generated `2026-12-11T17:01:14Z` this session (pooled
  unconditional −26.984338 / filtered −14.705059, 8 captures);
  `baseline_bump.action:"bumped"` to `2026-12-11T17:00:58Z`
  for BOTH defaults (B39).

### Mandatory every session, in order (steps 0-6; steps 0-5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`. If bare (`chore(kilo): checkpoint...` or
   similar auto-checkpoint), cleared ONLY by finishing steps 1-6
   + a new proof-recording commit (B2 — recurs; do not stall).
   Stdlib-only fast check anytime:
   `python3 scripts/session_heavy_work.py` (no flags) prints
   driver/audit proofs vs the baselines above + watcher status;
   exit 1 until the full step-1 command reruns — that failure is
   the point (baselines were auto-bumped, B39). `.venv-deps/`
   absence (fresh checkout, gitignored, B1) needs NO manual
   bootstrap any more: the wrapper `ensure_venv()` rebuilds it.
1. ONE wrapper command for ALL of steps 0-6 (B36+B38+B39; the
   separate driver-via-monitor step is RETIRED — use it only to
   debug a wrapper failure). Run under an EXPLICIT long timeout
   (bash tool `timeout=1800000`; never the 120 s default, B35):
   `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
   It auto-ensures `.venv-deps` (B1), then in order: driver
   `--execute` (step 1, B38; internal timeout 1800 s, stdout to
   temp file), EVAL-187 audit (stdout to temp file, B33), bundled
   pytest (8 files incl. wrapper tests), gates 184/185/186 (each
   `SEALED` rc0), step 4 (`BLOCKED`, missing BTC+ETH, rc0 — no
   acquisition, sealed EVAL-186), step 5 preflight LAST
   (`BLOCKED_NO_CAPTURE`, `floor_ok:false`, rc1), gate189,
   EVAL-189 runner `--no-write` (`written:null`), watcher189
   heartbeat+`/proc`-argv check (B32 removed: heartbeat fresh
   ≤600 s AND an exact `python3 -u .../eval189_scheduled_stage2.py`
   argv match; `--restart-watcher-if-dead` detached-restarts via
   Popen only if both fail and gate189 is not SEALED). On green
   it finally rewrites `DEFAULT_DRIVER_NOT_BEFORE` /
   `DEFAULT_AUDIT_NOT_BEFORE` in `scripts/session_heavy_work.py`
   to the fresh proof timestamps (B39; `baseline_bump` in the
   summary). Require printed summary `overall_ok:true`,
   `baseline_bump.action:"bumped"`, and rc 0. Omitting
   `--with-driver` or `--bump-baselines` is non-compliance:
   proofs stay stale vs the bumped baselines and the run
   cannot be green. Never hand-copy step 5's printed
   `--max-per-expiry 30` acquire command for EVAL-189 (B28;
   EVAL-189 always 60, from the gate/watcher verbatim). Never
   re-run the wrapper `--execute` in the same session once
   green (B6 discipline).
2. (Folded into step 1 since 2026-12-11: driver, audit, bundled
   pytest, gates 184/185/186, steps 4/5, gate189, runner,
   watcher — all inside the one command above.)
3. (Folded into step 1: EVAL-187 audit entrypoint
   `scripts/eval187_real_data_readiness_audit.py --execute`.)
4. (Folded into step 1: eval186 replication `--no-write` +
   eval186 preflight; expected BLOCKED while `eval185cap` absent.)
5. (Folded into step 1: step-5 preflight runs LAST inside the
   wrapper; its payload `generated_at` is the proof timestamp.)
6. EVAL-189 Stage-2 progression (THE deliverable until terminal seal):
   - Pre-window (now < `2026-12-14T10:57:14Z`): wrapper step 1
     already carries the deliverable — gate189 `WAIT_CAPTURE`(10),
     runner green `written:null`, watcher189 `alive:true`.
     NO manual acquisition before Dec-14: the gate's printed
     `--end` is clamped to `acquisition_not_before` (B25); an
     early window seals BLOCKED by construction. NO tuning on
     Stage-1/runner evidence either (B41): in the pre-window
     gap the legitimate step-6 work is wrapper-green +
     watcher-alive + documented bottleneck removal in the
     wrapper/tests only — never invented acquisitions,
     threshold tweaks, or timestamp bumps.
    - Watcher restarted PRIMARY path if the wrapper reports it
      dead (fresh-checkout absence is normal, B37; this session
      it was ALIVE from the prior session — heartbeat `sleeping`
      `2026-12-11T17:03:41Z`, pid 3621, wrapper-verified;
     harness-persistent processes may not survive a checkout
     transfer, so re-verify every session):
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
      `eval189cap2`, `eval189cap3`, ... (watcher does ≤6 attempts).
      Since B42 the wrapper classifies `BLOCKED_RECORDED`(1) ok
      (phase+rc paired; `FAILED`(1) and `WAIT_RUNNER`(20) stay
      not-ok), so baseline bump still fires and a legitimate
      retry loop stays green — never treat that green as a seal.

Then: commit driver JSON + audit JSON/MD + this handoff + the
wrapper (incl. its auto-bumped `DEFAULT_*_NOT_BEFORE`, B39) +
wrapper tests + any stage artifact as ONE `proof-recording:`
commit (subject must carry the three fresh proof timestamps +
step-6 result), push `origin/main`, verify HEAD == origin/main,
then STOP. Never bare/diagnostics-only/handoff-only commits
(this session's start HEAD `097e9356...` was exactly such a
handoff-only bump — do not repeat it). Never commit
`.venv-deps/`, capture payloads (`data/raw/eval188cap*/`,
`data/raw/eval189cap*/`, gitignored globs), or the watcher log.

## BOTTLENECK REVIEW (refreshed 2026-12-11T17:04:32Z)

- B42 (REMOVED this session, by code): post-window red-forever
  trap. `GATE189_RC_BY_PHASE` accepted only WAIT_CAPTURE/SEALED/
  DUE, so a legitimate `BLOCKED_RECORDED`(1) — append-only BLOCKED
  record, watcher retries next fresh dir unattended — forced
  wrapper `overall_ok:false`, skipped the B39 baseline bump, and
  left proofs stale-red for every later session until terminal
  seal: green was impossible during a correct retry, inviting
  agents to hand-acquire the same dir or stall. Fix: map gains
  `"BLOCKED_RECORDED": 1` (phase+rc pairing keeps `FAILED`(1)
  not-ok; `WAIT_RUNNER`(20) deliberately stays not-ok — a
  not-green runner is a break, not a retry state). Tests extended
  in `test_classify_gate189_rc_mapping` (bundled still 96 passed,
  13 wrapper tests). This session proved the full wrapper green
  pre-window anyway: driver rc0 in 467.5 s, runner rc0 in
  182.6 s, wrapper rc0 `overall_ok:true` at
  `2026-12-11T17:04:16Z`, bumped both defaults to
  `2026-12-11T17:00:58Z`.
- B43 (NEW this session, mitigated procedurally): watcher
  attempts exhaustion. After ≤6 BLOCKED attempts the watcher
  logs `attempts_exhausted` and exits rc1 dead; the next
  session's wrapper `--restart-watcher-if-dead` restarts it at
  attempt 1 (`capture_present_skip_acquire` on eval189cap ->
  gate re-execute -> BLOCKED append-only -> attempt 2 acquires
  fresh...). Workable but slow and easy to misread as a loop.
  Mitigation: if two consecutive sessions show watcher restarts
  + `BLOCKED_RECORDED` with no terminal seal, post-window only,
  block-wait the restarted watcher in-session (B24) instead of
  firing another wrapper; never hand-acquire into an existing
  started dir (watcher `partial_dir_skip` + fresh-dir rule).

- B38 (REMOVED this session, by code): the driver was a separate
  manual step 1 (own monitor run, own timeout trap, easy to
  forget/skip/re-run — and the wrapper then failed proofs with
  no pointer to why). Fix: `--with-driver` in
  `scripts/session_heavy_work.py` runs the driver first (after
  `ensure_venv`), stdout to temp file, rc classified by
  `classify_driver_step`, proofs re-checked from disk at the
  end. This session proved it: ONE command ran everything —
  driver rc0 in 470.3 s, runner rc0 in 181.4 s, wrapper rc0
  `overall_ok:true` at `2026-12-11T16:36:55Z`.
- B39 (REMOVED this session, by code): proof baselines were
  hand-bumped in the wrapper by editing `DEFAULT_*_NOT_BEFORE`
  every session — a manual edit that desyncs from this handoff
  and silently breaks the next fast check. Fix:
  `--bump-baselines` rewrites both defaults to the fresh proof
  timestamps ONLY on a green run (no-op if not newer; unit
  tests cover bump/no-op). This session: bumped both to
  `2026-12-11T16:33:38Z`; fast mode now correctly exits 1
  until the next session's step 1.
- B40 (REMOVED this session, by code): `load_proofs` hard-coded
  `tests_passed == 2484` / `diagnostics_passed == 27`, so any
  legitimate test-suite growth broke the wrapper even when the
  driver was green. Fix: `MIN_TARGETED_TESTS = 2484` /
  `MIN_DIAGNOSTICS_TESTS = 27` minimums (drop below = fail,
  growth = pass; actual counts still quoted verbatim). Note
  the driver's own `EXPECTED_TARGETED_TESTS` in
  `scripts/eval67_prethreshold_progress.py` is untouched —
  wrapper tests live outside its targeted list, which is why
  this session's +4 wrapper tests (96 bundled passed) leave
  the driver at exactly 2484/27.
- B41 (NEW this session, mitigated): pre-Dec-14 idle gap.
  Until `2026-12-14T10:57:14Z` no Stage-2 capture may start,
  so sessions risk degenerating into pure timestamp bumps.
  Mitigation is procedural, in step 6 above: pre-window
  step-6 deliverable = full wrapper green (incl. runner +
  watcher) PLUS any wrapper/test bottleneck removal; tuning,
  early acquisition, and timestamp-only commits stay
  prohibited. The watcher + contingent EVAL-190 (B34) carry
  the campaign across the gap.
- B36 (REMOVED prior session, by code; extended by B38/B39):
  `scripts/session_heavy_work.py` (+ `tests/test_session_heavy_work.py`,
  now 13 tests) runs steps 0-6 in mandated order under one
  explicit-timeout command, captures every stdout to a temp
  file, classifies each expected verdict/rc in code, prints
  one compact summary. Fast mode (no flags) is the
  anti-avoidance check: exit 1 until fresh proofs exist.
- B37 (standing, mitigated): the EVAL-189 watcher does not
  exist on a fresh checkout (log gitignored, process local).
  Wrapper + fast mode detect it every session (heartbeat age +
  exact `/proc` argv); restart PRIMARY via persistent
  `background_process`, FALLBACK via wrapper Popen. Never trust
  a prior session's alive claim across checkouts. (This
  session: alive, pid 3621, heartbeat `2026-12-11T17:03:41Z`.)
- AGENTS.md duplication (mitigated this session): AGENTS.md's
  hand-chained queue duplicated this handoff (and its
  >2000-char lines truncate, B29) — future agents following it
  literally would hand-chain again. Fix: AGENTS.md now carries
  a short primary-path paragraph naming the one-command form
  above; this handoff remains the single authority for
  verbatim expected verdicts.
- B32 (REMOVED by code, was standing): watcher pgrep self-match.
  Replaced by `watcher_status()` (heartbeat ≤600 s + exact argv).
- B33 (REMOVED by code, was standing): audit stdout flood.
  Captured to temp file; only summary-class keys reported.
  (B38 extends this to the driver.)
- B35 (REMOVED by code, was standing): steps exceeding the
  120 s default shell cap. One explicit `timeout=1800000`
  run; per-step subprocess timeouts inside the wrapper
  (driver/runner/pytest 1800 s, audit 600 s, gates/step4/step5
  300-600 s).
- B1 (REMOVED by code): `.venv-deps` absent on fresh checkout.
  Wrapper `ensure_venv()` rebuilds automatically; step 1 now
  covers the driver too (B38), so no manual bootstrap remains.
- B34 (standing): post-Dec-14 dead-campaign gap. The watcher may
  seal EVAL-189 unattended, so the next session could find
  everything green + gate SEALED with NO active campaign. Fix:
  contingent EVAL-190 below pre-defined NOW, activates on
  terminal seal — the sealing session (or first after an
  unattended seal) builds it as its step-6 deliverable.
- B2 (standing, cleared this session): kilo auto-checkpoints
  stack bare commits. Procedural fix: step 0 expects bare,
  steps 1-6 + proof-recording commit clear it; never burn a
  session merely relabelling. (This session started on
  `a4a4a22bd259...` "proof-recording: driver 2026-12-11T16:33:38Z
  audit 2026-12-11T16:33:38Z preflight 2026-12-11T16:33:54Z
  step6 EVAL-189 WAIT_CAPTURE runner written:null watcher
  alive" — HEAD == origin/main; this session's commit
  supersedes that pattern with a B42 code removal.)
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
  preflight proof = wrapper step-5 payload, run LAST.
- B6 (standing): wrapper `--execute` (full flag form) ONCE per
  session once green; acquisitions block-waited in-session,
  never idle-polled. The retired separate driver run is NOT a
  licence to run the driver twice.
- B12/B16 (standing): absent `eval185cap` => step 4/5 BLOCKED
  expected, NO acquisition. Absent `eval189cap` pre-Dec-14 =>
  step-6 pre-window path, NO early acquisition.
- B14 (standing): steps 0-5 are the floor, never the ceiling.
  Every session advances the active campaign per step 6 until
  terminal seal. "No unsealed rung exists" is non-compliance.
- B20/B21/B25/B26/B27/B28 (standing, in code): acquisition always
  `--max-per-expiry 60` from the EVAL-189 gate/watcher verbatim;
  disjoint = vs sealed verdict windows + forward floor,
  code-enforced; gate `--end` clamped to `acquisition_not_before`;
  persistent watcher sleeps to `2026-12-14T10:57:14Z` then
  acquires+seals; watcher log gitignored. Never hand-edit the
  clamp or 60 back to 30.
- NO BLOCKER this session: single-command wrapper rc0
  `overall_ok:true` (`2026-12-11T17:04:16Z`; driver rc0
  `2026-12-11T17:00:58Z` 2484+27, audit PASS same ts, bundled
  pytest 96 passed, gates SEALED, step4 BLOCKED rc0, preflight
  BLOCKED_NO_CAPTURE rc1 at `2026-12-11T17:01:13Z`, gate189
  WAIT_CAPTURE rc10, runner green `2026-12-11T17:01:14Z`),
  `baseline_bump` bumped both defaults to `2026-12-11T17:00:58Z`,
  watcher alive pid 3621 heartbeat `sleeping`
  `2026-12-11T17:03:41Z`.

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
`2026-12-11T17:01:14Z`): pooled unconditional −26.984338 /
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
- Either branch: steps 0-5 remain the floor; step 6 becomes the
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
  watcher alive this session (heartbeat-verified `sleeping` at
  `2026-12-11T17:03:41Z`, pid 3621 — re-verify every session, B37).
- Session tooling: `scripts/session_heavy_work.py` (B36+B38+B39)
  is the sanctioned steps 0-6 runner in its full flag form;
  `--bump-baselines` moves its `DEFAULT_*_NOT_BEFORE` each
  green proof session alongside this handoff.

## PROHIBITED / INVARIANTS

- Do not rerun/relitigate/reseal/edit sealed EVAL-02..188 artifacts
  or `src/`. EVAL-188 attempts/cap2 terminal and EVAL-189
  preregistration/Stage-1 are append-only evidence.
- Do not tune thresholds/config on Stage-1/Stage-2 evidence;
  do not acquire pre-Dec-14; do not use synthetic or mixed-window
  data; do not relabel BLOCKED as NO-GO or vice versa.
- Sanctioned edits only: this handoff (wrapped lines, alongside
  fresh proofs + a stage deliverable), AGENTS.md queue item (6)
  + its primary-path paragraph, `.gitignore` cap globs, new
  `scripts/eval189_*` + tests, the documented B20/B25 bugfixes,
  `scripts/session_heavy_work.py` (+ its tests) incl. the
  `--bump-baselines` auto-rewrite of `DEFAULT_*_NOT_BEFORE`.
  Frozen EVAL-189 config/floor/GO-bar are untouched by them.
  `scripts/eval190_*` becomes sanctioned ONLY under the
  contingent-campaign branch above, after seal.

## COMPLETION CONTRACT

- EVAL-67/68/69 + 70..183 + 184/185/186 + 188 gates `SEALED`(0).
- Driver green: overall_ok, failures [], >=2484+>=27 quoted
  verbatim (currently exactly 2484/27), SEALED/0.
- EVAL-187 exit 0 PASS/ATTENTION (ERROR = fix). Non-verdict.
- Wrapper full-flag `--execute` summary `overall_ok:true` rc0
  (steps 0-6) with `baseline_bump` bumped, and fresh
  driver/audit/preflight proofs quoted verbatim.
- EVAL-189 terminal: gate `--execute` exit `SEALED`(0) with
  `GO CONFIRMED` (only if every GO-bar check passes) or
  `NO-GO CONFIRMED (PASS)`. `BLOCKED_RECORDED`(1) = retry fresh dir.
  Terminal seal activates contingent EVAL-190 (above) same-commit.

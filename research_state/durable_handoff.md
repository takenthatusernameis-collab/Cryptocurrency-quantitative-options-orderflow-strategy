# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-11T20:19:37Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- Run ONCE: `python3 scripts/session_heavy_work.py --execute
  --with-driver --with-runner --restart-watcher-if-dead
  --bump-baselines` (bash timeout=1800000). Require rc0 +
  `overall_ok:true`. Never hand-chain steps 0-6, never re-run
  it once green in the same session.
- If now < `2026-12-14T10:57:14Z`: step-6 deliverable IS
  wrapper-green + watcher-alive. That is COMPLETE pre-window
  work — do not invent acquisitions/tuning/cleanup to look
  busy (see step 6). A proof-recording commit is still required.
- If now >= `2026-12-14T10:57:14Z`: block-wait the watcher,
  then gate `--execute` on `data/raw/eval189cap` (fresh
  `eval189capN` per retry). Terminal seal activates EVAL-190
  in the same commit (contingent campaign below).

Bottleneck removals (binding — do not reintroduce these waits):
- Missing `.venv-deps/` (fresh checkout): wrapper auto-rebuilds;
  never a manual-bootstrap excuse.
- Absent `data/raw/eval185cap` / `eval189cap` pre-window: the
  wrapper already classifies step4/5 `BLOCKED` and gate189
  `WAIT_CAPTURE`(10) as ok — data-presence, never a blocker,
  never a reason to acquire early or invent a substitute.
- Dec-11→14 idle gap: the persistent watcher sleeps to
  `2026-12-14T10:57:14Z` unattended; pre-window wrapper-green
  + watcher-alive IS completion (no manufactured busywork).
  If the watcher is found dead, `--restart-watcher-if-dead`
  (wrapper) or one `persistent:true` restart revives it — the
  only sanctioned revival, never a second live copy.
- Hand-chaining steps 0-5, stale-proof sessions, and
  timestamp-only bumps: all collapsed into the ONE wrapper
  command below (incl. its `--bump-baselines` auto-rewrite).
  Fast mode (`python3 scripts/session_heavy_work.py`, exit 1
  until fresh proofs exist) is the anti-avoidance tripwire:
  exit 1 = you have NOT done the heavy work yet. A red full
  run = fix the documented wrapper/test bug, then rerun ONCE;
  never hand-chain around it, never declare red/green by prose.
- Fast-mode exit 1 immediately after a green bump is EXPECTED
  (proofs == bumped baselines, neither newer): it means the
  prior session already did the work — do NOT rerun the wrapper
  in-session to chase it; run it once for THIS session's fresh
  proofs, then stop. The Dec-14 window is the only remaining
  wait and it is floor-mandated, not inefficiency: no session
  before `2026-12-14T10:57:14Z` can seal EVAL-189, so the
  watcher (not agent idle-waiting) owns that interval.

HEAD is the proof-recording commit pushed to `origin/main`
(HEAD == origin/main). A bare auto-checkpoint commit, if it
appears, is cleared only by finishing steps 0-6 and landing ONE
new proof-recording commit pushed to `origin/main` (HEAD ==
origin/main). Do not trust prose hashes — run step 0 and trust
`git log -1` + on-disk JSON timestamps. Steps 0-6 are now ONE
wrapper command (below); steps 0-5 alone are still the floor,
never the ceiling: every session also lands the step-6 EVAL-189
deliverable until terminal seal. Regression-only,
timestamp-bump-only, handoff-only, or wrapper-fast-mode-only is
non-compliance.

### Proof baselines to EXCEED (emit all fresh, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-11T20:16:09Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys;
  quote the ACTUAL counts verbatim), `gate_phase:SEALED`,
  `gate_exit:0` (TOP-LEVEL, not under `orchestrator`),
  `orchestrator.overall_ok:true`, `orchestrator.failures:[]`
  (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-11T20:16:09Z`, exit 0,
  `ok:true`, `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file; wrapper step-5 payload):
  `generated_at` NEWER than `2026-12-11T20:16:25Z`,
  `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
  Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 0-6, full flag form): `overall_ok:true`,
  generated NEWER than `2026-12-11T20:16:09Z` (this session
  `2026-12-11T20:19:27Z` — anchored to the PROOF timestamps,
  never to this handoff's edit time, which always postdates
  the printed summary; quote it verbatim); bundled pytest
  96 passed (8 files, 13 in `test_session_heavy_work.py` —
  recount verbatim from `wrapper` step if the list changes);
  gate189 `WAIT_CAPTURE` rc10 pre-window (post-window a
  `BLOCKED_RECORDED` rc1 is also wrapper-ok);
  runner `written:null`,
  generated `2026-12-11T20:16:26Z` this session (pooled
  unconditional −26.984338 / filtered −14.705059, 8 captures);
  `baseline_bump.action:"bumped"` to `2026-12-11T20:16:09Z`
  for BOTH defaults.

### Mandatory every session, in order (steps 0-6; steps 0-5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`. If bare (`chore(kilo): checkpoint...`
   or similar auto-checkpoint), cleared ONLY by finishing steps
   1-6 + a new proof-recording commit.
   Stdlib-only fast check anytime:
   `python3 scripts/session_heavy_work.py` (no flags) prints
   driver/audit proofs vs the baselines above + watcher status;
   exit 1 until the full step-1 command reruns — that failure is
   the point (baselines were auto-bumped).
   `.venv-deps/` absence (fresh checkout, gitignored) needs NO
   manual bootstrap any more: the wrapper `ensure_venv()`
   rebuilds it.
1. ONE wrapper command for ALL of steps 0-6 (the wrapper
   `scripts/session_heavy_work.py` + its tests, incl. its
   auto-bumped `DEFAULT_*_NOT_BEFORE`). Run under an EXPLICIT
   long timeout (bash tool `timeout=1800000`; never the 120 s
   default):
   `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
   It auto-ensures `.venv-deps`, then in order: driver
   `--execute` (stdout to temp file), EVAL-187 audit (stdout
   to temp file), bundled pytest (8 files incl. wrapper
   tests), gates 184/185/186 (each `SEALED` rc0), step 4
   (`BLOCKED`, missing BTC+ETH, rc0 — no acquisition, sealed
   EVAL-186), step 5 preflight LAST (`BLOCKED_NO_CAPTURE`,
   `floor_ok:false`, rc1), gate189, EVAL-189 runner
   `--no-write` (`written:null`), watcher189 heartbeat +
   `/proc`-argv check. On green it finally rewrites
   `DEFAULT_DRIVER_NOT_BEFORE` / `DEFAULT_AUDIT_NOT_BEFORE`
   in `scripts/session_heavy_work.py` to the fresh proof
   timestamps. Require printed summary `overall_ok:true`,
   `baseline_bump.action:"bumped"`, and rc 0. Omitting
   `--with-driver` or `--bump-baselines` is non-compliance:
   proofs stay stale vs the bumped baselines and the run
   cannot be green. Never hand-copy step 5's printed
   `--max-per-expiry 30` acquire command for EVAL-189 (EVAL-189
   always 60, from the gate/watcher verbatim). Never
   re-run the wrapper `--execute` in the same session once
   green.
2. (Folded into step 1 since 2026-12-11: driver, audit, bundled
   pytest, gates 184/185/186, steps 4/5, gate189, runner,
   watcher — all inside the one command above.)
3. (Folded into step 1: EVAL-187 audit entrypoint
   `scripts/eval187_real_data_readiness_audit.py --execute`.)
4. (Folded into step 1: eval186 replication `--no-write` +
   eval186 preflight; expected BLOCKED while `eval185cap`
   absent.)
5. (Folded into step 1: step-5 preflight runs LAST inside the
   wrapper; its payload `generated_at` is the proof timestamp.)
6. EVAL-189 Stage-2 progression (THE deliverable until terminal seal):
   - Pre-window (now < `2026-12-14T10:57:14Z`): wrapper step 1
     already carries the deliverable — gate189
     `WAIT_CAPTURE`(10), runner green `written:null`,
     watcher189 `alive:true`.
     NO manual acquisition before Dec-14: the gate's printed
     `--end` is clamped to `acquisition_not_before`; an
      early window seals BLOCKED by construction. NO tuning on
      Stage-1/runner evidence either. Pre-window there is NO
      other required work: wrapper-green + watcher-alive IS the
      step-6 deliverable (bottleneck removed — do not manufacture
      cleanup/tuning/acquisition work to fill the Dec-11→14 gap;
      documented wrapper/test bugfixes stay sanctioned but are
      OPTIONAL, never a substitute for the green wrapper run).
      Never invented acquisitions, threshold tweaks, or
      timestamp bumps.
   - Watcher restarted PRIMARY path if the wrapper reports it
      dead (fresh-checkout absence is normal; this session it
      was ALIVE from the prior session — heartbeat `sleeping`
      `2026-12-11T20:18:41Z`, pid 3621, wrapper-verified;
     harness-persistent processes may not survive a checkout
     transfer, so re-verify every session):
     `background_process start`, `persistent:true`, command
     `PYTHONPATH=$PWD/.venv-deps python3 -u scripts/eval189_scheduled_stage2.py`,
     ready pattern `watcher_start`. Never a second copy
     while one is alive. The wrapper's
     `--restart-watcher-if-dead` is the detached fallback.
     Post-Dec-14 a restart acquires immediately (watcher
     `sleep_until` returns 0 once eligible).
   - Post-window (>= `2026-12-14T10:57:14Z`): block-wait the
     watcher in-session (same-session seal), then
     `python3 scripts/eval189_phaseb_gate.py --capture-dir data/raw/eval189capN --execute`.
     Terminal `SEALED`(0) ends the campaign AND activates the
     contingent EVAL-190 below in the same commit;
     `BLOCKED_RECORDED`(1) is non-terminal — retry next fresh
     dir `eval189cap2`, `eval189cap3`, ... (watcher does ≤6
     attempts). The wrapper classifies `BLOCKED_RECORDED`(1)
     ok (phase+rc pairing keeps `FAILED`(1) not-ok;
     `WAIT_RUNNER`(20) deliberately stays not-ok — a
     not-green runner is a break, not a retry state), so
     baseline bump still fires and a legitimate retry loop
     stays green — never treat that green as a seal.

Then: commit driver JSON + audit JSON/MD + this handoff + the
wrapper (incl. its auto-bumped `DEFAULT_*_NOT_BEFORE`) +
wrapper tests + any stage artifact as ONE `proof-recording:`
commit (subject must carry the three fresh proof timestamps +
step-6 result), push `origin/main`, verify HEAD == origin/main,
then STOP. Never bare/diagnostics-only/handoff-only commits
(do not repeat the handoff-only bump pattern). Never commit
`.venv-deps/`, capture payloads (`data/raw/eval188cap*/`,
`data/raw/eval189cap*/`, gitignored globs), or the watcher log.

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
`2026-12-11T20:16:26Z`): pooled unconditional −26.984338 /
filtered −14.705059, `written:null`. Inconclusive historically —
the frozen config goes to Stage-2 unchanged; do not tune on this.

### CONTINGENT CAMPAIGN EVAL-190 (pre-defined now — build ONLY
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
  `2026-12-11T20:18:41Z`, pid 3621 — re-verify every session).
- Session tooling: `scripts/session_heavy_work.py` is the
  sanctioned steps 0-6 runner in its full flag form;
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
  `scripts/eval189_*` + tests, the documented wrapper/test
  bugfixes, `scripts/session_heavy_work.py` (+ its tests)
  incl. the `--bump-baselines` auto-rewrite of
  `DEFAULT_*_NOT_BEFORE`.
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

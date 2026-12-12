# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-12T08:59:31Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44). A stop is legitimate ONLY on the SAME
  fast output rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` — `session_state`
  `COMPLETED_AT_HEAD` alone is NOT a stop (B44: dead watcher /
  gate `DUE` / not-ok gate now force rc1 on a clean tree; follow
  that output's `next_action` in-session). rc0 = the prior
  proof-recording commit at HEAD already ran the full wrapper on
  this exact clean tree: do NOT rerun `--execute`; quote
  `gate189.phase/rc` + `watcher189.heartbeat_ts/pid` + EVAL-190
  standing, then stop, committing nothing. Any edit under
  `scripts/` or to the proof JSONs flips it to `STALE_OR_DIRTY`
  rc1 — then run ONCE: `python3 scripts/session_heavy_work.py
  --execute --with-driver --with-runner
  --restart-watcher-if-dead --bump-baselines` (bash
  timeout=1800000), require rc0 + `overall_ok:true`, then commit
  once (below). Never hand-chain steps 0-6, never re-run the
  full wrapper once green in the same session.
- If now < `2026-12-14T10:57:14Z`: step-6 deliverable IS
  wrapper-green (or B44 fast rc0 as above) + watcher-alive +
  the EVAL-190 Stage-0 audit standing at HEAD (built
  `2026-12-11T20:47:31Z`, below). That is COMPLETE pre-window
  work — do not invent acquisitions/tuning/cleanup to look busy
  (see step 6). A fast rc1 is NEVER complete: clear it same
  session (full wrapper once, or the post-window seal path).
- If now >= `2026-12-14T10:57:14Z`: block-wait the watcher,
  then gate `--execute` on `data/raw/eval189cap` (fresh
  `eval189capN` per retry). Terminal seal activates EVAL-190
  in the same commit (contingent campaign below).

Bottleneck removals (binding — do not reintroduce these waits):
- 2026-12-12T08:51:38Z session verified the Dec-12T08:36
  session's B44 fast-stop fix on a clean tree: fast check
  rc0 `COMPLETED_AT_HEAD` with same-output
  `watcher_ok:true` (watcher pid 3468 alive,
  heartbeat `sleeping`) + `gate189_ok_to_stop:true`
  (gate189 `WAIT_CAPTURE` rc10, ok-to-stop). Legitimate
  B44 stop per the rules: do NOT rerun the full wrapper;
  proceed to step 6 verification (gate189 `WAIT_CAPTURE`
  rc10 + EVAL-190 Stage-0 audit standing) and stop. Do not
  reintroduce the "session_state COMPLETED_AT_HEAD alone
  is not a stop" hole (rc0 now also requires same-output
  watcher+gate booleans).
- Dec-12T08:36Z session removed the last B43 avoidance hole
  (B44, this session): fast mode returned rc0
  `COMPLETED_AT_HEAD` from proofs+HEAD alone, ignoring
  watcher189 and gate189 — on a clean tree with a DEAD watcher
  (the documented fresh-checkout loss) or a post-window `DUE`
  gate it told the agent to stop, i.e. miss the Dec-14 seal.
  Fixed mechanically in `scripts/session_heavy_work.py` (+3
  tests, wrapper tests 16->19, bundled 105->108):
  `gate189_ok_to_stop` / `classify_fast_stop` /
  `fast_gate189_status` — rc0 now also requires same-output
  `watcher_ok:true` (alive, or gate `SEALED`) +
  `gate189_ok_to_stop:true` (`WAIT_CAPTURE` rc10 pre-window or
  `SEALED` rc0 only; `DUE`/`BLOCKED_RECORDED`/`WAIT_RUNNER`/
  `FAILED` = rc1 + explicit `next_action`). Verified: the
  script edit itself flipped fast mode to `STALE_OR_DIRTY` rc1
  at `2026-12-12T08:25:18Z`, then ONE full wrapper run cleared
  it rc0 `overall_ok:true` (proofs `2026-12-12T08:31:44Z`,
  wrapper `2026-12-12T08:34:37Z`, watcher pid 3468 alive
  throughout, heartbeat `sleeping` `2026-12-12T08:31:28Z`).
  Never cite `session_state` without those two same-output
  booleans again.
- Dec-12T08:08Z session found (all removed that session, do not
  repeat as excuses): HEAD was a bare `chore: capture completed
  workflow run diagnostics` checkpoint (not `proof-recording:`)
  with proofs at the old baseline `2026-12-11T21:01:37Z` =
  B43 `STALE_OR_DIRTY` rc1 at `2026-12-12T07:55:25Z`;
  `.venv-deps/` ABSENT on this fresh checkout; watcher189
  DEAD (`alive:false`, no heartbeat). Cleared by ONE full
  wrapper run: venv `rebuilt`, watcher restarted
  pid 3468 heartbeat `watcher_start` `2026-12-12T08:06:28Z`,
  proofs bumped to `2026-12-12T08:03:32Z`, rc0
  `overall_ok:true`. A future session finding any of these
  three again runs that same ONE full wrapper command —
  never hand-bootstrap, never hand-chain, never stop at
  the fast check. B44 extends this: even a CLEAN tree with a
  dead watcher is now fast rc1, same remedy.
- Missing `.venv-deps/` (fresh checkout): wrapper auto-rebuilds;
  never a manual-bootstrap excuse.
- Absent `data/raw/eval185cap` / `eval189cap` pre-window: the
  wrapper already classifies step4/5 `BLOCKED` and gate189
  `WAIT_CAPTURE`(10) as ok — data-presence, never a blocker,
  never a reason to acquire early or invent a substitute.
- Dec-12→14 idle gap: the persistent watcher sleeps to
  `2026-12-14T10:57:14Z` unattended; pre-window wrapper-green
  + watcher-alive IS completion (no manufactured busywork).
  If the watcher is found dead, `--restart-watcher-if-dead`
  (wrapper) or one `persistent:true` restart revives it — the
  only sanctioned revival, never a second live copy.
- Redundant identical full runs (the Dec-11 loop: a ~8-min driver
  re-run every session on an unchanged tree, producing only new
  timestamps): removed mechanically by B43 in
  `scripts/session_heavy_work.py`. Fast mode distinguishes
  `FRESH_PROOFS` (newer than baselines), `COMPLETED_AT_HEAD`
  (proofs exactly at the bumped baselines, committed at HEAD by
  a `proof-recording:` commit, clean `scripts/`+proofs tree)
  and `STALE_OR_DIRTY` (rc1, = run the full wrapper once);
  B44 makes rc0 additionally require same-output
  `watcher_ok:true` + `gate189_ok_to_stop:true` (one light
  gate-status subprocess, never the driver — the ~8-min saving
  is preserved). Editing any script/tests/proof
  JSON itself flips the state to `STALE_OR_DIRTY`, so B43+B44 can
  never mask untested code. A red full run = fix the documented
  wrapper/test bug, then rerun ONCE; never hand-chain around
  it, never declare red/green by prose.
- Pre-window idle gap now carries real progress, not busywork:
  the EVAL-190 Stage-0 sealed cost audit is BUILT and standing
  at HEAD (below) — it carries the Dec-12→14 gap on
  sealed evidence only. Its script/artifact exist; a session
  must not rebuild, re-seal, or re-run it unless its script or
  a source artifact changed (any such change is dirty-tree =
  full wrapper run anyway). The Dec-14 window remains the only
  remaining wait and it is floor-mandated, not inefficiency:
  no session before `2026-12-14T10:57:14Z` can seal EVAL-189,
  so the watcher (not agent idle-waiting) owns that interval.

HEAD is the proof-recording commit pushed to `origin/main`
(HEAD == origin/main). A bare auto-checkpoint commit, if it
appears, is cleared only by finishing steps 1-6 and landing ONE
new proof-recording commit pushed to `origin/main` (HEAD ==
origin/main); a `COMPLETED_AT_HEAD` fast check at a
proof-recording HEAD needs no commit at all (nothing changed)
— but only when that same output is B44 rc0 (watcher/gate
booleans true); a rc1 `COMPLETED_AT_HEAD` output needs the
in-session remedy its `next_action` names, then a commit.
Do not trust prose hashes — run the fast check and trust
`git log -1` + on-disk JSON timestamps + the printed
`session_state` + `watcher_ok` + `gate189_ok_to_stop`.
Steps 0-6 are ONE wrapper command (below);
steps 0-5 alone are still the floor, never the ceiling: every
session also lands the step-6 EVAL-189 deliverable until
terminal seal. Regression-only, timestamp-bump-only,
handoff-only, or wrapper-fast-mode-only is non-compliance —
B43+B44 `COMPLETED_AT_HEAD` rc0 is not fast-mode-only
avoidance: it is the prior session's full run committed at
HEAD on the identical clean tree (any local edit voids it)
with watcher+gate re-verified mechanically THIS session.

### Proof baselines to EXCEED (emit all fresh, quote verbatim
### in final message AND in your proof-recording commit subject)

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-12T08:31:44Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys;
  quote the ACTUAL counts verbatim), `gate_phase:SEALED`,
  `gate_exit:0` (TOP-LEVEL, not under `orchestrator`),
  `orchestrator.overall_ok:true`, `orchestrator.failures:[]`
  (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-12T08:31:44Z`, exit 0,
  `ok:true`, `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file; wrapper step-5 payload):
  `generated_at` NEWER than `2026-12-12T08:31:56Z`,
  `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
  Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 0-6, full flag form): `overall_ok:true`,
  generated NEWER than `2026-12-12T08:34:37Z` (this session
  `2026-12-12T08:34:37Z` — anchored to the PROOF timestamps,
  never to this handoff's edit time, which always postdates
  the printed summary; quote it verbatim); bundled pytest
  108 passed (9 files, 19 in `test_session_heavy_work.py`,
  6 in `test_eval190_cost_audit.py` — recount verbatim from
  `wrapper` step if the list changes);
  gate189 `WAIT_CAPTURE` rc10 pre-window (post-window a
  `BLOCKED_RECORDED` rc1 is also wrapper-ok);
  runner `written:null`,
  generated `2026-12-12T08:31:57Z` this session (pooled
  unconditional −26.984338 / filtered −14.705059, 8 captures);
  `baseline_bump.action:"bumped"` to `2026-12-12T08:31:44Z`
  for BOTH defaults; venv `present`; watcher pid 3468 alive
  (not restarted this session), heartbeat `sleeping`
  `2026-12-12T08:31:28Z` at wrapper time.
- EVAL-190 Stage-0 audit (standing at HEAD, non-verdict):
  `research_state/EVAL_190_SEALED_COST_AUDIT.json`
  `generated_at:2026-12-11T20:47:31Z` (built that session), `ok:true`,
  `audit_status:PASS`,
  `largest_measured_loss_component:` +
  `residual_inventory_adverse_selection_pnl_e188`. Rerun only
  if its script or a source artifact changed.

### Mandatory every session, in order (steps 0-6; steps 0-5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`. If bare (`chore(kilo): checkpoint...`
   or similar auto-checkpoint), cleared ONLY by finishing steps
   1-6 + a new proof-recording commit.
   Stdlib-only fast check FIRST, every session (B43+B44):
   `python3 scripts/session_heavy_work.py` (no flags) prints
   proofs vs baselines + `head` + `session_state` +
   `next_action` + watcher status + `gate189` +
   `watcher_ok`/`gate189_ok_to_stop`. Stop ONLY on rc0 with
   both booleans true: `COMPLETED_AT_HEAD` rc0 = nothing to
   rerun (identical clean tree already proven at HEAD): go to
   step 6 verification (quote gate/watcher from THIS output)
   and stop, no commit. rc1 — `STALE_OR_DIRTY`, OR
   `COMPLETED_AT_HEAD`/`FRESH_PROOFS` with a dead watcher or a
   `DUE`/not-ok gate (B44) — = follow `next_action` THIS
   session: full wrapper once (step 1, restarts a dead
   watcher) or the post-window seal path; never stop on rc1.
   `FRESH_PROOFS` rc0 = this tree's
   proofs already newer than baselines (post-run, pre-commit:
   commit them, do not rerun).
   `.venv-deps/` absence (fresh checkout, gitignored) needs NO
   manual bootstrap any more: the wrapper `ensure_venv()`
   rebuilds it.
1. ONE wrapper command for ALL of steps 0-6 — ONLY when the
   step-0 fast check returned rc1 (`STALE_OR_DIRTY`, or a B44
   dead-watcher / not-ok-gate rc1 whose `next_action` names
   this command; the wrapper
   `scripts/session_heavy_work.py` + its tests, incl. its
   auto-bumped `DEFAULT_*_NOT_BEFORE`). A `DUE` gate is the
   one rc1 case this command does NOT clear: seal per step 6
   post-window instead. Run under an EXPLICIT
   long timeout (bash tool `timeout=1800000`; never the 120 s
   default):
   `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
   It auto-ensures `.venv-deps`, then in order: driver
   `--execute` (stdout to temp file), EVAL-187 audit (stdout
   to temp file), bundled pytest (9 files incl. wrapper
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
     (or B44 fast rc0, which now mechanically re-verifies
     watcher+gate this session) already carries the
     deliverable — gate189
     `WAIT_CAPTURE`(10), runner green `written:null`,
     watcher189 `alive:true`, EVAL-190 Stage-0 audit standing
     at HEAD (`PASS`, largest component
     `residual_inventory_adverse_selection_pnl_e188`).
     NO manual acquisition before Dec-14: the gate's printed
     `--end` is clamped to `acquisition_not_before`; an
     early window seals BLOCKED by construction. NO tuning on
     Stage-1/runner evidence either. Pre-window there is NO
     other required work: wrapper-green + watcher-alive IS the
     step-6 deliverable (bottleneck removed — do not manufacture
     cleanup/tuning/acquisition work to fill the Dec-12→14 gap;
     documented wrapper/test bugfixes stay sanctioned but are
     OPTIONAL, never a substitute for the green wrapper run).
     Never invented acquisitions, threshold tweaks, or
     timestamp bumps.
   - Watcher restarted PRIMARY path if the wrapper reports it
     dead (fresh-checkout absence is normal; first found DEAD
     at the Dec-12T08:08Z session's fast check — no heartbeat —
     and revived by the wrapper `--restart-watcher-if-dead`:
     heartbeat `watcher_start` `2026-12-12T08:06:28Z`,
     pid 3468; still alive at this session's wrapper run,
     heartbeat `sleeping` `2026-12-12T08:31:28Z`, not restarted;
     harness-persistent processes may not survive a checkout
     transfer, so re-verify every session — B44 fast rc1 now
     forces this mechanically on a clean tree too):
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

Then (only if this session changed files; a B44
`COMPLETED_AT_HEAD` rc0 no-change session commits nothing and
stops after step-6 verification): commit driver JSON + audit
JSON/MD + this handoff + the wrapper (incl. its auto-bumped
`DEFAULT_*_NOT_BEFORE`) + wrapper tests + EVAL-190 audit
script/tests/JSON/MD + any stage artifact as ONE
`proof-recording:` commit (subject must carry the three fresh
proof timestamps + step-6 result + B43/B44/EVAL-190 tags when
present), push `origin/main`, verify HEAD == origin/main,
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
`2026-12-12T08:31:57Z`): pooled unconditional −26.984338 /
filtered −14.705059, `written:null`. Inconclusive historically —
the frozen config goes to Stage-2 unchanged; do not tune on this.

### EVAL-190 Stage-0 BUILT + STANDING at HEAD (non-verdict)

`scripts/eval190_cost_audit.py` (+ tests) over sealed artifacts
ONLY (69/184/185/186/188 terminal; EVAL-189 excluded by
construction — built pre-Dec-14, never used to peek/tune it):
rolling artifact `research_state/EVAL_190_SEALED_COST_AUDIT.json`
(+ MD), `generated_at:2026-12-11T20:47:31Z`, `ok:true` /
`audit_status:PASS`, `is_verdict_rung:false`. Measured findings:
(1) taker explicit costs are NOT binding alone — EVAL-185 grid
n_pass=0 even at the 0.5x haircut (best pooled Sharpe 0.375719
there; 0.337613 at 1x, 0.261224 at 2x), so halving every traded
cost still rescues none of 45 configs; (2) maker residual
inventory/adverse-selection P&L dominates itemized maker
economics — EVAL-188 gated residual −$4,273.84 vs
spread-minus-fees −$35.40; (3) maker fill starvation — gated
fills 11 vs taker-baseline 571 in the same replay.
`largest_measured_loss_component:`
`residual_inventory_adverse_selection_pnl_e188`. Turnover/
repositioning is `not_itemized_in_sealed_artifacts` (reported,
never imputed). Do not rebuild/re-run unless script or a source
artifact changed.

### CONTINGENT CAMPAIGN EVAL-190 (Stage-0 done above; Stage-1
### build ONLY after EVAL-189 terminal seal; never peek EVAL-189)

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
  (The Stage-0 audit above remains standing evidence; it does not
  bind this branch.)
- If EVAL-189 seals `NO-GO CONFIRMED (PASS)`: EVAL-190 Stage-1
  preregisters EXACTLY ONE new traded form targeting the Stage-0
  audit's largest measured component
  (`residual_inventory_adverse_selection_pnl_e188`: entry-timing /
  adverse-selection avoidance on filled inventory, NOT a signal-
  threshold re-grid and NOT a fee/spread tweak — the audit measured
  both as second-order/binding-nowhere). If the EVAL-189 seal
  itself measures a larger component on its own sealed evidence,
  Stage-1 targets that instead and records why (audit + 189 seal
  are the only admissible inputs; no Stage-1/Stage-2 peeking).
  New runner+gate+watcher if a fresh forward window is required,
  clamped `--end` + `60` verbatim, same GO-bar discipline.
  Signal-threshold re-grids of a sealed form are prohibited as
  the EVAL-190 hypothesis.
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
  watcher revived Dec-12T08:08Z (`watcher_start`
  `2026-12-12T08:06:28Z`, pid 3468; alive again this session
  `2026-12-12T08:31:28Z` — re-verify every session, B44 rc1
  if dead).
- EVAL-190 Stage-0 non-verdict cost audit PASS
  (`2026-12-11T20:47:31Z`; largest measured component
  `residual_inventory_adverse_selection_pnl_e188`); Stage-1
  build gated on the EVAL-189 terminal seal (above).
- Session tooling: `scripts/session_heavy_work.py` is the
  sanctioned steps 0-6 runner in its full flag form when the
  fast check returns rc1 (B43 `STALE_OR_DIRTY`, or B44
  dead-watcher/not-ok-gate; B43+B44 skip the identical rerun
  only on a clean `COMPLETED_AT_HEAD` tree with same-output
  `watcher_ok:true` + `gate189_ok_to_stop:true`);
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
  `scripts/eval190_cost_audit.py` (+ tests, rolling JSON/MD) is
  sanctioned now as built above; EVAL-190 Stage-1
  runner/gate/watcher (`scripts/eval190_*` beyond the audit)
  become sanctioned ONLY after the EVAL-189 terminal seal.

## COMPLETION CONTRACT

- EVAL-67/68/69 + 70..183 + 184/185/186 + 188 gates `SEALED`(0).
- Driver green: overall_ok, failures [], >=2484+>=27 quoted
  verbatim (currently exactly 2484/27), SEALED/0.
- EVAL-187 exit 0 PASS/ATTENTION (ERROR = fix). Non-verdict.
- EVAL-190 Stage-0 audit exit 0 PASS (standing at HEAD;
  non-verdict, largest component quoted verbatim).
- Wrapper truth per session: either full-flag `--execute`
  summary `overall_ok:true` rc0 (steps 0-6) with
  `baseline_bump` bumped + fresh driver/audit/preflight proofs
  quoted verbatim, OR B43+B44 fast-mode `COMPLETED_AT_HEAD`
  rc0 on an unchanged clean tree with same-output
  `watcher_ok:true` + `gate189_ok_to_stop:true` (prior
  session's green run committed at HEAD; step-6 watcher/gate
  state re-verified mechanically this session). Fast rc1 in
  any `session_state` = incomplete until its `next_action`
  is cleared in-session.
- EVAL-189 terminal: gate `--execute` exit `SEALED`(0) with
  `GO CONFIRMED` (only if every GO-bar check passes) or
  `NO-GO CONFIRMED (PASS)`. `BLOCKED_RECORDED`(1) = retry fresh dir.
  Terminal seal activates contingent EVAL-190 (above) same-commit.

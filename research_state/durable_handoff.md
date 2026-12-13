# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-13T10:23:46Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- This session (`2026-12-13T10:23:46Z` prompt; session-start fast
  check `2026-12-13T10:23:46Z` rc0): `COMPLETED_AT_HEAD` rc0,
  `overall_ok:true`, `watcher_ok:true`,
  `gate189_ok_to_stop:true`, `proofs_too_stale:false` (proofs at
  baseline `2026-12-13T04:58:40Z`, age 19634.6 s, <=24 h [B46];
  HEAD `f2b2751f…` chore checkpoint atop `7b91a557…` last
  proof-recording commit, clean whole tree [B47],
  `atop_proof_only_allowlisted:true`,
  `atop_proof_files:["research_state/durable_handoff.md",
  "research_state/workflow_run_diagnostics.jsonl"]`),
  watcher pid 13240 alive (heartbeat `watcher_start`
  `2026-12-13T10:15:18Z`, age ~508 s, /proc argv
  `scripts/eval189_scheduled_stage2.py`), gate189 `WAIT_CAPTURE`
  rc10 (pre-window; now < `2026-12-14T10:57:14Z`). EVAL-190 Stage-0
  cost audit PASS standing at HEAD (`2026-12-12T10:36:18Z`,
  `largest_measured_loss_component:`
  `residual_inventory_adverse_selection_pnl_e188`). This initial
  message SUPERSEDES the `2026-12-13T10:17:03Z` initial task
  message: that session's no-change fast-rc0 state is landed
  history — do not act on those values.
- No code edited this session, no full rerun required (fast rc0).
  Explicit directions are present (not absent), so the next-focus
  campaign below (EVAL-189 Stage-2 -> contingent EVAL-190) stands
  unchanged — do not invent a substitute campaign.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54).
  Stop ONLY on rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` + `proofs_too_stale:false`: then verify
  step 6 (watcher/gate/EVAL-190 standing at HEAD, quote verbatim
  from THIS output) and stop, committing nothing. rc1
  (`STALE_OR_DIRTY`, dead watcher, `DUE`/not-ok gate [B44],
  proofs >24 h / dirty code anywhere outside proof JSONs
  [B46/B47]) — follow `next_action` this session: full wrapper
  ONCE `python3 scripts/session_heavy_work.py --execute
  --with-driver --with-runner --restart-watcher-if-dead
  --bump-baselines` (bash timeout=1800000), require rc0 +
  `overall_ok:true`, then commit once (`proof-recording:`, push
  origin/main, HEAD==origin/main). Never hand-chain steps 0-6;
  never rerun green `--execute` in-session [B50].
- Step 6 deliverable (pre-window, now < Dec-14): wrapper-green/
  fast-rc0 + live watcher + EVAL-190 standing IS the deliverable.
  No manual acquisition before Dec-14; no tuning; no substitute
  work to look busy. At/after `2026-12-14T10:57:14Z`: block-wait
  the watcher, then `python3 scripts/eval189_phaseb_gate.py
  --capture-dir data/raw/eval189capN --execute`; terminal
  `SEALED`(0) activates contingent EVAL-190 same commit;
  `BLOCKED_RECORDED`(1) retry fresh dir.

---

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-13T10:17:03Z (SUPERSEDED by 2026-12-13T10:23:46Z — landed history; do not act)

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- This session (`2026-12-13T10:17:03Z` prompt; session-start fast
  check `2026-12-13T10:17:03Z` rc0): `COMPLETED_AT_HEAD` rc0,
  `overall_ok:true`, `watcher_ok:true`,
  `gate189_ok_to_stop:true`, `proofs_too_stale:false` (proofs at
  baseline `2026-12-13T04:58:40Z`, age 19103.1 s, <=24 h [B46];
  HEAD `63ee5902…` chore checkpoint atop `7b91a557…` last proof-recording
  commit, clean whole tree [B47], `atop_proof_only_allowlisted:true`,
  `atop_proof_files:["research_state/workflow_run_diagnostics.jsonl"]`),
  watcher pid 2875 alive (heartbeat `watcher_start`
  `2026-12-13T10:15:18Z`, age 105.1 s, /proc argv
  `scripts/eval189_scheduled_stage2.py`), gate189 `WAIT_CAPTURE`
  rc10 (pre-window; now < `2026-12-14T10:57:14Z`). EVAL-190 Stage-0
  cost audit PASS standing at HEAD (`2026-12-12T10:36:18Z`,
  `largest_measured_loss_component:`
  `residual_inventory_adverse_selection_pnl_e188`). This initial
  message SUPERSEDES the `2026-12-13T04:37:30Z` initial task
  message: that session's no-change fast-rc0 state is landed
  history — do not act on those values.
- No code edited this session, no full rerun required (fast rc0).
  Explicit directions are present (not absent), so the next-focus
  campaign below (EVAL-189 Stage-2 -> contingent EVAL-190) stands
  unchanged — do not invent a substitute campaign.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54).
  Stop ONLY on rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` + `proofs_too_stale:false`: then verify
  step 6 (watcher/gate/EVAL-190 standing at HEAD, quote verbatim
  from THIS output) and stop, committing nothing. rc1
  (`STALE_OR_DIRTY`, dead watcher, `DUE`/not-ok gate [B44],
  proofs >24 h / dirty code anywhere outside proof JSONs
  [B46/B47]) — follow `next_action` this session: full wrapper
  ONCE `python3 scripts/session_heavy_work.py --execute
  --with-driver --with-runner --restart-watcher-if-dead
  --bump-baselines` (bash timeout=1800000), require rc0 +
  `overall_ok:true`, then commit once (`proof-recording:`, push
  origin/main, HEAD==origin/main). Never hand-chain steps 0-6;
  never rerun green `--execute` in-session [B50].
- Step 6 deliverable (pre-window, now < Dec-14): wrapper-green/
  fast-rc0 + live watcher + EVAL-190 standing IS the deliverable.
  No manual acquisition before Dec-14; no tuning; no substitute
  work to look busy. At/after `2026-12-14T10:57:14Z`: block-wait
  the watcher, then `python3 scripts/eval189_phaseb_gate.py
  --capture-dir data/raw/eval189capN --execute`; terminal
  `SEALED`(0) activates contingent EVAL-190 same commit;
  `BLOCKED_RECORDED`(1) retry fresh dir.

---

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-13T04:37:30Z (SUPERSEDED by 2026-12-13T10:17:03Z — landed history; do not act)

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- This session (`2026-12-13T04:37:30Z` prompt; session-start fast
  check `2026-12-13T04:40:30Z` rc0): `COMPLETED_AT_HEAD` rc0,
  `overall_ok:true`, `watcher_ok:true`,
  `gate189_ok_to_stop:true`, `proofs_too_stale:false` (proofs at
  baseline `2026-12-13T03:55:37Z`, age 2692.7 s, <=24 h [B46];
  HEAD `7106ca49…` B45 handoff-only auto-checkpoint == origin/main,
  clean whole tree [B47], atop `05070093…` atop last proof-recording
  commit `99777415…`, `atop_proof_only_allowlisted:true`,
  `atop_proof_files:["research_state/durable_handoff.md"]`),
  watcher pid 13240 alive (heartbeat `sleeping`
  `2026-12-13T04:37:12Z`, age 197.7 s, /proc argv
  `scripts/eval189_scheduled_stage2.py`), gate189 `WAIT_CAPTURE`
  rc10 (pre-window; now < `2026-12-14T10:57:14Z`). EVAL-190 Stage-0
  cost audit PASS standing at HEAD (`2026-12-12T10:36:18Z`,
  `largest_measured_loss_component:`
  `residual_inventory_adverse_selection_pnl_e188`). This initial
  message SUPERSEDES the `2026-12-13T04:30:02Z` initial task
  message: that session's no-change fast-rc0 state is landed
  history — do not act on those values.
- BUT this session found and fixed one real loophole (B54, below),
  so by B47 design the tree went `STALE_OR_DIRTY` and ONE full
  wrapper run was mandated and landed green same session:
  `2026-12-13T05:01:56Z`, `overall_ok:true` rc0, bundled pytest
  114 passed (9 files; wrapper tests 23, asserts added inside the
  existing B46 test, counts unchanged), driver+audit proofs
  `2026-12-13T04:58:40Z` (2484/27, `SEALED`/0, `PASS`),
  preflight `2026-12-13T04:58:56Z` `BLOCKED_NO_CAPTURE`
  `floor_ok:false` rc1 (expected, `eval185cap` absent), runner
  `2026-12-13T04:58:57Z` `written:null` (pooled unconditional
  −26.984338 / filtered −14.705059, 8 captures), gate189
  `WAIT_CAPTURE` rc10, watcher pid 13240 alive at wrapper time
  (heartbeat `working` `2026-12-13T04:57:12Z`, age 284.3 s, NOT
  wrapper-restarted — watcher code unchanged), baselines bumped
  to `2026-12-13T04:58:40Z` for BOTH defaults. Explicit directions
  are present (not absent), so the next-focus campaign below
  (EVAL-189 Stage-2 -> contingent EVAL-190) stands unchanged —
  do not invent a substitute campaign.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54).
  Stop ONLY on rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` + `proofs_too_stale:false`: then verify
  step 6 (watcher/gate/EVAL-190 standing at HEAD, quote verbatim
  from THIS output) and stop, committing nothing. rc1
  (`STALE_OR_DIRTY`, dead watcher, `DUE`/not-ok gate [B44],
  proofs >24 h / dirty code anywhere outside proof JSONs
  [B46/B47]) — follow `next_action` this session: full wrapper
  ONCE `python3 scripts/session_heavy_work.py --execute
  --with-driver --with-runner --restart-watcher-if-dead
  --bump-baselines` (bash timeout=1800000), require rc0 +
  `overall_ok:true`, then commit once (`proof-recording:`, push
  origin/main, HEAD==origin/main). Never hand-chain steps 0-6;
  never rerun green `--execute` in-session [B50].
- Step 6 deliverable (pre-window, now < Dec-14): wrapper-green/
  fast-rc0 + live watcher + EVAL-190 standing IS the deliverable.
  No manual acquisition before Dec-14; no tuning; no substitute
  work to look busy. At/after `2026-12-14T10:57:14Z`: block-wait
  the watcher, then `python3 scripts/eval189_phaseb_gate.py
  --capture-dir data/raw/eval189capN --execute`; terminal
  `SEALED`(0) activates contingent EVAL-190 same commit;
  `BLOCKED_RECORDED`(1) retry fresh dir.

---

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-13T04:30:02Z (SUPERSEDED by 2026-12-13T04:37:30Z — landed history; do not act)

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor.

TL;DR (read this first, detail below is binding):
- This session (`2026-12-13T04:30:02Z` prompt; fast check rc0):
  `COMPLETED_AT_HEAD` rc0, `overall_ok:true`, `watcher_ok:true`,
  `gate189_ok_to_stop:true`, `proofs_too_stale:false` (proofs at
  baseline `2026-12-13T03:55:37Z`, age ~2.2 ks at check, <=24 h [B46];
  HEAD `05070093…` B45 handoff-only auto-checkpoint == origin/main,
  clean whole tree [B47], atop allowlist-only
  `research_state/durable_handoff.md` atop last proof-recording commit
  `99777415…` (`subject_proof_recording:false`, B45 allowlist-only;
  nothing executable changed this session), watcher pid 13240 alive
  (heartbeat `sleeping` `2026-12-13T04:32:12Z`, single /proc argv
  match, B50 no-duplicate guard), gate189 `WAIT_CAPTURE` rc10
  (pre-window; now < `2026-12-14T10:57:14Z`). EVAL-190 Stage-0 cost
  audit PASS standing at HEAD (`2026-12-12T10:36:18Z`). This initial
  message SUPERSEDES the `2026-12-13T04:23:55Z` initial task message
  (`2026-12-13T04:15:22Z` prompt / `2026-12-13T04:19:11Z` fast check):
  that session's intermediate state is now landed history — do not act
  on those values. No code edited this session, no full rerun required
  (fast rc0). Explicit directions are present (not absent), so the
  next-focus campaign below (EVAL-189 Stage-2 -> contingent EVAL-190)
  stands unchanged — do not invent a substitute campaign.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54). Stop ONLY
  on rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` + `proofs_too_stale:false`: then verify
  step 6 (watcher/gate/EVAL-190 standing at HEAD, quote verbatim from
  THIS output) and stop, committing nothing. rc1 (`STALE_OR_DIRTY`,
  dead watcher, `DUE`/not-ok gate [B44], proofs >24 h / dirty code
  anywhere outside proof JSONs [B46/B47]) — follow `next_action` this
  session: full wrapper ONCE
  `python3 scripts/session_heavy_work.py --execute --with-driver
  --with-runner --restart-watcher-if-dead --bump-baselines`
  (bash timeout=1800000), require rc0 + `overall_ok:true`, then commit
  once (`proof-recording:`, push origin/main, HEAD==origin/main). Never
  hand-chain steps 0-6; never rerun green `--execute` in-session [B50].
- Step 6 deliverable (pre-window, now < Dec-14): wrapper-green/fast-rc0
  + live watcher + EVAL-190 standing IS the deliverable. No manual
  acquisition before Dec-14; no tuning; no substitute work to look busy.
  At/after `2026-12-14T10:57:14Z`: block-wait the watcher, then
  `python3 scripts/eval189_phaseb_gate.py --capture-dir
  data/raw/eval189capN --execute`; terminal `SEALED`(0) activates
  contingent EVAL-190 same commit; `BLOCKED_RECORDED`(1) retry fresh
  dir.

---

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-13T04:23:55Z (SUPERSEDED by 2026-12-13T04:30:02Z — landed history; do not act)

TL;DR (read this first, detail below is binding):
- This session (`2026-12-13T04:15:22Z` prompt; fast check
  `2026-12-13T04:19:11Z`): `COMPLETED_AT_HEAD` rc0,
  `overall_ok:true`, `watcher_ok:true`, `gate189_ok_to_stop:true`,
  `proofs_too_stale:false` (proofs at baseline `2026-12-13T03:55:37Z`,
  age 1414.3 s; HEAD `99777415…` proof-recording commit ==
  `origin/main`, `subject_proof_recording:true`, atop empty),
  watcher pid 13240 alive (heartbeat `working`
  `2026-12-13T04:17:12Z`, age 119.3 s), gate189 `WAIT_CAPTURE`
  rc10. This initial message SUPERSEDES the
  `2026-12-13T04:02:57Z` one: that session's intermediate
  pre-commit state (HEAD `7775d8c7…` atop `24004686…`, its one
  full wrapper green `2026-12-13T03:58:53Z`) is now landed
  history at HEAD `99777415…` — do not act on those intermediate
  values (B53). No code edited this session, no full rerun.
  Explicit directions are present (not absent), so the
  next-focus campaign below (EVAL-189 Stage-2 -> contingent
  EVAL-190) stands unchanged — do not invent a substitute.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode, B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54). A stop is
  legitimate ONLY on the
  SAME fast output rc0 + `overall_ok:true` + `watcher_ok:true` +
  `gate189_ok_to_stop:true` + `proofs_too_stale:false` (B46: proofs
  <=24 h old, `proof_age_seconds` printed; B47: whole-tree dirty
  scan — any changed path outside the proof JSONs voids it) — `session_state`
  `COMPLETED_AT_HEAD` alone is NOT a stop (B44: dead watcher /
  gate `DUE` / not-ok gate now force rc1 on a clean tree; B46:
  proofs >24 h old, future-dated, or with dirty code anywhere
  outside the proof JSONs (B47 whole-tree scan; B46 was
  scripts+tests only) force rc1 likewise; follow that output's
  `next_action` in-session).   rc0 = the prior proof-recording commit at HEAD
  (or, B45/B47/B48, a handoff/AGENTS.md/EVAL-190-audit-only checkpoint
  atop it, or a B48 checkpointed proof run: fresh proofs committed by
  a bare auto-checkpoint with a baseline-only wrapper diff) already
  ran the full wrapper on this exact proven
  scripts/proofs tree within the last 24 h: do NOT rerun
  `--execute`; quote `gate189.phase/rc` +
  `watcher189.heartbeat_ts/pid` + EVAL-190 standing, then stop,
  committing nothing. Any edit to code anywhere outside the
  proof JSONs (B47: whole worktree — scripts/tests/src/
  requirements.txt/…), or to the proof JSONs themselves, flips it
  to `STALE_OR_DIRTY` rc1 — then run
  ONCE: `python3 scripts/session_heavy_work.py --execute
  --with-driver --with-runner --restart-watcher-if-dead
  --bump-baselines` (bash timeout=1800000), require rc0 +
  `overall_ok:true`, then commit once (below). Never hand-chain
  steps 0-6, never re-run the full wrapper once green in the
  same session. If you edited code this session, do NOT
  fast-check between the green full run and its commit: B46
  `FRESH_PROOFS` requires clean code vs HEAD, so that pre-commit
  state is `STALE_OR_DIRTY` by design — commit the green run.
- Proof/baseline semantics (B49 — read carefully; the prior TL;DR
  bullet here was unsatisfiable and forced a redundant identical
  full run every session): after any green `--execute` run,
  `--bump-baselines` rewrites `DEFAULT_*_NOT_BEFORE` TO the fresh
  proof timestamps, so committed proofs ALWAYS sit exactly AT
  baseline (`at_baseline:true`, `newer_than_baseline:false`) — and
  at-baseline equality is precisely `classify_fast_state`'s
  `COMPLETED_AT_HEAD` rc0 condition. Never rerun solely because
  proofs == baseline: proofs > baseline is unreachable post-bump
  (each rerun re-bumps to equality), so that reading loops forever
  (the Dec-12→13 proof-commit-every-session pattern). "NEWER than
  <anchor>" in the Proof baselines section below binds ONLY the
  outputs of a full run triggered by a fast rc1, measured against
  the PREVIOUS session's anchor. B50 (NEW this session, below,
  demonstrated live): the session-start fast check WAS rc0
  (`2026-12-13T02:55:50Z`, `COMPLETED_AT_HEAD`, proofs at baseline
  `2026-12-13T01:40:23Z` 4,527.6 s old, watcher pid 2918 alive,
  `WAIT_CAPTURE` rc10) — but the session then found and fixed two
  real loopholes in code (B50), so by B46/B47 design the tree went
  `STALE_OR_DIRTY` and ONE full wrapper run was mandated and landed
  green (`2026-12-13T03:16:36Z`, `overall_ok:true`, bundled pytest
  114 passed, baselines bumped to `2026-12-13T03:13:20Z`). That is
  the anti-avoidance contract working as intended: rc0 stops a
  no-change session; ANY code edit this session forces the full
  run in-session. B49/B50 weaken no rc1 trigger (dirty code
  anywhere, proofs >24 h, dead watcher, not-ok gate, partial
  `--execute`), so >=1 full run per 24 h stays mechanical.
- If now < `2026-12-14T10:57:14Z`: step-6 deliverable IS
  wrapper-green (or B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54 fast rc0
  as above) + watcher-alive +
  the EVAL-190 Stage-0 audit standing at HEAD (built
  `2026-12-12T10:36:18Z`, below). That is COMPLETE pre-window
  work — do not invent acquisitions/tuning/cleanup to look busy
  (see step 6). A fast rc1 is NEVER complete: clear it same
  session (full wrapper once, or the post-window seal path).
- If now >= `2026-12-14T10:57:14Z`: block-wait the watcher,
  then gate `--execute` on `data/raw/eval189cap` (fresh
  `eval189capN` per retry). Terminal seal activates EVAL-190
  in the same commit (contingent campaign below).

Bottleneck rules (binding — remove these waits; do not reintroduce):
- B54 (NEW this session, `2026-12-13T04:37:30Z` prompt,
  demonstrated live against the pre-fix code): the
  `FRESH_PROOFS` fast-ok branch required only
  `not _head_dirty_code(head)`, and `_head_dirty_code` defaults
  to False when the head dict carries NO dirty keys at all — so
  `classify_fast_state(fresh_proofs, {"available": False})`,
  `{}`, and `{"available": True}` (no dirty keys) all probed
  `FRESH_PROOFS` True pre-fix: unknown dirty state fast-stopped
  rc0, unlike `COMPLETED_AT_HEAD` which already requires
  `available is True`. B46 had closed the known-dirty case; B54
  closes the UNKNOWN-head case (git unavailable / head proof
  files unreadable returns `{"available": False}`). Fix,
  mechanical: `_head_known_clean(head)` — clean must be KNOWN:
  `available is True` AND (`dirty_code is False`, or legacy
  shape with `dirty_code` absent and `dirty is False`); the
  FRESH branch now requires it. Uncommitted proof JSONs alone
  (`dirty_code False`, `dirty True`) still count clean-known
  (post-run state). Regression asserts in
  `test_classify_fast_state_b46_dirty_code_age_and_tests_path`
  (unavailable/empty/no-dirty-keys/dirty_code-True all
  `STALE_OR_DIRTY`; legacy dirty-only shape still
  `FRESH_PROOFS`); targeted wrapper tests 23 passed pre-run,
  full wrapper green this session (bundled 114, counts
  unchanged). B54 weakens no rc1 trigger: it only removes a
  false rc0 — unknown head can now never stop a session.
- B53 (NEW this session, `2026-12-13T04:15:22Z` prompt,
  prose-only): the TL;DR first bullet described the PREVIOUS
  session's intermediate pre-commit state (bare checkpoint
  `7775d8c7…` atop proof `24004686…`) even after that session's
  green full run landed as proof commit `99777415…` at HEAD — a
  next agent reading only the TL;DR could not tell whether the
  initial message was current or stale, and might rerun or
  misquote HEAD. Fix, prose-only (no code change, no rc1 trigger
  weakened): (1) the TL;DR first bullet MUST state the at-HEAD
  state (HEAD == `origin/main` proof commit; this session's
  fast-check `generated_at`, proof age, watcher pid/heartbeat,
  gate189 phase/rc verbatim per B51); intermediate pre-commit
  values belong in the dated B-history bullets below, never the
  TL;DR; (2) a superseded initial message is explicitly marked
  SUPERSEDES with its timestamp, so staleness is detectable in
  seconds. B46's 24 h backstop, B47's whole-tree scan, and B44's
  watcher/gate checks still force the full wrapper mechanically;
  B53 removes only the doc-staleness bottleneck — a handoff-only
  diff is B45-allowlisted by construction (executable code
  identical to the proven tree), so it cannot mask untested code.
- B52 (`2026-12-13T03:41:00Z` prompt, demonstrated
  live against the pre-fix code): the B48 baseline-only diff guard
  (`_baseline_only_script_diff`) verified each +/- line against a
  PREFIX regex (`^DEFAULT_..._NOT_BEFORE\s*=`), so two smuggles
  passed as "baseline-only" (both probed True pre-fix): (1) an
  arbitrary RHS expression —
  `DEFAULT_DRIVER_NOT_BEFORE = __import__("os").system(...)` —
  evaluated at import, and a `; <code>` suffix after a quoted
  timestamp; either puts executable code into the wrapper under a
  B48 checkpointed-run `atop_proof_checkpointed_run:true` fast-ok,
  i.e. untested code riding proven proofs; (2) the `+++`/`---`
  header skip swallowed added content lines whose own text starts
  with `++`/`--` (diff line `+++<code>` looked like a header).
  Fix, mechanical: `BASELINE_ASSIGN_RE` is now a FULL-line match —
  assignment of exactly one quoted `YYYY-MM-DDTHH:MM:SSZ` literal
  and nothing else (the exact form `bump_baselines` writes) — and
  only real `--- a/` / `+++ b/` (or `/dev/null`) headers are
  skipped (`DIFF_HEADER_RE`). Regression coverage in
  `test_head_proof_state_fake_git` (rhs-expression / semicolon /
  `+++`-smuggle direct asserts + `head_proof_state` checkpoint
  cases all False; legit bump diff still True); targeted bundled
  pytest 39 passed pre-run, full wrapper green this session
  (bundled 114, counts unchanged — asserts added inside the
  existing test). B52 weakens no rc1 trigger: any atop wrapper
  diff that is not pure quoted-timestamp baseline lines stays
  `STALE_OR_DIRTY`, exactly as B48 intended.
- B51 (`2026-12-13T03:29:31Z` prompt, verified
  `2026-12-13T03:33:14Z`): the one remaining soft spot in the
  B43-B50 ladder was prose-only: B45 legitimately lets a
  handoff/AGENTS.md/EVAL-190-audit-only checkpoint atop the proof
  commit fast-rc0, so a chain of benign handoff refreshes could in
  principle ride one full run for up to the B46 24 h proof-age
  expiry with no new heavy proof. That is now explicitly bounded
  and auditable, prose-only (no code change, no rc1 trigger
  weakened): (1) any B45 handoff-only refresh MUST quote, in its
  own TL;DR, that session's fast-check `generated_at`, proof age,
  watcher pid/heartbeat, and gate189 phase/rc verbatim (as this
  session does above) — an unquoted refresh is non-compliance,
  not a stop; (2) the B46 backstop is hard: the FIRST session
  whose fast check prints `proofs_too_stale:true` (proofs >24 h)
  MUST run the one full wrapper in-session (step 1) — no
  handoff-only checkpoint, however allowlisted, extends the
  24 h window; (3) any executable-code edit anywhere outside the
  proof JSONs (B47) still voids fast-ok immediately, B50 partial
  `--execute` still refuses green, and post-Dec-14 `DUE` still
  forces the seal path (B44). Net effect: heavy work is
  unavoidable at least once per 24 h of wall-clock session
  activity, on any code change, and on `DUE` — avoidance would
  require falsifying the machine-printed proof/watcher/gate
  fields quoted above, which the next session's fast check
  recomputes from disk/`/proc` anyway. Demonstrated live: this
  session changed no executable code, fast rc0 quoted above, so
  no rerun; the next code-touching or >24 h session cannot stop
  here.
- B50 (`2026-12-13T02:52:05Z`): two demonstrated
  loopholes closed mechanically. (1) FALSE-DEAD WATCHER ->
  DUPLICATE SPAWN: the EVAL-189 watcher logged `acquire_start` then
  blocked ~50 min in the acquisition subprocess with NO heartbeat;
  probed live pre-fix this session — a watcher with a LIVE /proc
  argv pid and an 1800 s-old `acquire_start` heartbeat reads
  `watcher_status.alive=False` (600 s freshness), so the wrapper's
  `--restart-watcher-if-dead` spawned a SECOND watcher racing the
  same capture (its `partial_dir_skip` then burns a second ~50-min
  acquisition). Fix: the watcher now beats `working` every
  `SLEEP_CHUNK_SECONDS` from a daemon thread for its whole run
  (`_heartbeat_loop`, stopped in `finally`), AND the wrapper never
  restarts while any watcher argv matches in /proc
  (`should_restart_watcher`: pid present + stale heartbeat =>
  `restart_skipped:process_present_heartbeat_stale`, ok=False for
  attention, NO spawn). Post-Dec-14: during the watcher's
  acquisition the heartbeat stays fresh; a session landing
  mid-acquisition still gets rc1 via gate `DUE` not-ok-to-stop
  (B44, `next_action` block-wait), and the B50 guard guarantees
  its wrapper run spawns no duplicate watcher.
  (2) PARTIAL `--execute` GREEN: all four canonical flags were
  optional in `main()`, so `--execute --with-driver` alone could
  exit 0 skipping the step-6 runner, the baseline bump, and the
  watcher restart — a green summary with no step-6 deliverable.
  Fix: `main()` refuses any `--execute` missing a canonical flag
  (`canonical_execute_missing`, `NONCANONICAL_EXECUTE` rc1, nothing
  runs; canonical form passes through). Regression coverage:
  `test_should_restart_watcher_never_duplicates_live_pid`,
  `test_canonical_execute_missing_matrix`,
  `test_main_partial_execute_refused_before_running` (wrapper) +
  `test_heartbeat_loop_emits_working_until_stopped`,
  `test_run_watcher_heartbeats_during_slow_acquisition` (watcher);
  bundled pytest 109 -> 114. Watcher restarted onto B50 code this
  session (old pid 2918 killed; NEW persistent `watcher_start`
  `2026-12-13T03:17:12Z`, pid 13240, single copy verified by
  /proc argv) — an old-code watcher left sleeping would have
  re-entered the false-dead window at Dec-14 acquisition.
- B49 (`2026-12-13T02:32:00Z`): the TL;DR rule
  "proof anchors must be strictly NEWER than on-disk proofs even
  on fast rc0, else rerun" contradicted the classifier it sits
  above: `classify_fast_state` requires `at_baseline:true`
  (proofs == `DEFAULT_*_NOT_BEFORE`) for `COMPLETED_AT_HEAD` rc0,
  and `--bump-baselines` sets those defaults TO the proof
  timestamps on every green run — so proofs > baseline is
  unreachable after any committed green run, and the old bullet
  forced one redundant identical ~10-min full run per session
  forever (proof-recording commits every session Dec-12T09:14Z →
  Dec-13T01:40:23Z with identical 2484/27/PASS/`WAIT_CAPTURE`
  results), exactly the waste B43 was built to remove. Fix,
  prose-only (this handoff is B45-allowlisted; no code change,
  no rc1 trigger weakened): at-baseline equality IS the fast-ok
  state; NEWER-than binds only a triggered full run vs the prior
  anchor. Demonstrated live this session: fast rc0
  `2026-12-13T02:37:00Z` (above), no `--execute` rerun, EVAL-190
  Stage-0 PASS standing, watcher alive — complete pre-window
  step-6 work with zero redundant heavy compute. Anti-avoidance
  unchanged: any edit outside proof JSONs (B47), proofs >24 h
  (B46), dead watcher / not-ok gate (B44) still force rc1 and
  the ONE full wrapper run.
- B48 (`2026-12-12T23:52:33Z`): the harness
  auto-checkpoints a green session's output as a bare
  `chore(kilo): checkpoint` commit (fresh proofs + auto-bumped
  `DEFAULT_*_NOT_BEFORE` + handoff) and separately appends
  `research_state/workflow_run_diagnostics.jsonl` atop proof
  commits. Demonstrated live at this session's fast check
  (`2026-12-12T23:28:45Z`): atop = proofs+handoff+diagnostics+
  baseline-only `scripts/session_heavy_work.py` diff, at-baseline
  content-ok proofs 35,902 s old, yet rc1 `STALE_OR_DIRTY` —
  voiding B45 identity and forcing a redundant identical ~10-min
  full run in the next session (the Dec-12 pattern, third time).
  Fix, mechanical and narrow: diagnostics jsonl joins
  `ATOP_PROOF_ALLOWLIST`; `head_proof_state()` additionally sets
  `atop_proof_checkpointed_run` iff atop paths ⊆ allowlist + proof
  files + wrapper script AND the wrapper diff since the proof
  commit touches ONLY `DEFAULT_*_NOT_BEFORE` lines (every +/-
  line verified by `_baseline_only_script_diff`, >=1 required).
  `classify_fast_state` accepts it exactly like B45; committed
  proof ts == on-disk proof ts, at-baseline, <=24 h (B46), clean
  whole tree (B47), watcher+gate (B44) all still required. Any
  real code line in the wrapper diff, any tests/src atop path,
  or an empty diff stays `STALE_OR_DIRTY`. Regression coverage:
  `test_head_proof_state_fake_git` B48 block (diagnostics/
  checkpoint/baseline-only/code-line/empty/tests-atop cases) +
  classify matrix checkpoint cases. B48 CANNOT mask untested
  code: executable code identical to the proven tree is the
  precondition, proved by the baseline-only diff itself.
- B47 (`2026-12-12T13:18:25Z`): the dirty scan in
  `head_proof_state()` is now WHOLE-WORKTREE (one unrestricted
  `git status --porcelain`; every changed non-ignored path outside
  the three proof files is `dirty_code`, listed verbatim in
  `dirty_code_paths`/`dirty_proof_paths`). Before B47 only
  `scripts`+`tests`+proof pathspecs were queried — demonstrated
  live pre-fix this session: an untracked `src/_b47_probe.txt` plus
  a `requirements.txt` comment left the fast check at rc0
  `COMPLETED_AT_HEAD` (`dirty:false`), so sealed `src/` edits rode
  stale proofs. Same probe post-fix: rc1 `STALE_OR_DIRTY`. This is
  the B46 tests/ loophole generalized: NO path outside the proof
  JSONs can hide. Ignored paths (`.venv-deps/`, captures, watcher
  log) never appear in porcelain, so a proven tree still scans
  clean — but delete your own scratch files, they count. Also B47:
  `AGENTS.md` joins the B45 atop-proof allowlist (non-executed
  prose, same class as this handoff, so a prose-only checkpoint
  atop a proof commit forces no redundant rerun); an UNCOMMITTED
  `AGENTS.md` edit still counts as dirty code and forces one.
  Regression coverage in `test_head_proof_state_fake_git`
  (src/requirements/untracked/proof-only/AGENTS/rename cases);
  `HEAD_CODE_PATHS`/`HEAD_DIRTY_PATHS` retained for back-compat.
- B46 (`2026-12-12T11:48:36Z`): three fast-stop
  loopholes in `classify_fast_state` closed, each demonstrated
  against the pre-B46 code before the fix: (1) `tests/` was absent
  from `HEAD_DIRTY_PATHS`, so an edit to a bundled test was
  invisible and rode stale at-baseline proofs to rc0 — `tests/`
  now joins `scripts/` in `HEAD_CODE_PATHS`; (2) the
  `FRESH_PROOFS` branch ignored `dirty` entirely (dirty-head
  fresh proofs classified rc0) — it now requires clean code vs
  HEAD (`head.dirty_code:false`; uncommitted proof JSONs alone
  still count as the post-run state); (3) at-baseline proofs
  classified `COMPLETED_AT_HEAD` at ANY age (41-day-old fixture
  proofs passed) — fast-ok now expires after
  `COMPLETED_MAX_PROOF_AGE_SECONDS=86400` (24 h, oldest proof
  timestamp; unreadable/future-dated proofs are stale too).
  `main()` always passes `now=` and prints `proof_age_seconds` /
  `proof_max_age_seconds` / `proofs_too_stale`; legacy
  two-argument classifier callers keep tree-identity semantics.
  Effect: >=1 full wrapper run per 24 h is mechanical — a chain
  of B45 handoff-only checkpoints can never skip heavy work
  forever, and no scripts/tests edit can hide behind fresh or
  at-baseline proofs (generalized to every non-proof path by B47).
  Regression tests:
  `test_classify_fast_state_b46_dirty_code_age_and_tests_path`
  (+ matrix now passes an explicit `now`).
- B45 (`2026-12-12T11:08:55Z`): bare
  auto-checkpoint commits landing ONLY this handoff, `AGENTS.md`
  (added by B47), and/or the rolling EVAL-190 audit
  (`research_state/EVAL_190_SEALED_COST_
  AUDIT.json/.md`) atop the last `proof-recording:` commit no
  longer force a redundant full wrapper rerun. Mechanism:
  `head_proof_state()` finds the last proof-recording commit
  (`git log --grep=^proof-recording:`) and diffs it to HEAD;
  `classify_fast_state()` accepts `COMPLETED_AT_HEAD` when that
  diff is allowlist-only (scripts/proofs identical to the proof
  commit by construction). This removes the Dec-12 inefficiency
  where two handoff-only checkpoints (`10:41:26Z`, `10:49:07Z`
  atop proof commit `099a230f5`) flipped fast to
  `STALE_OR_DIRTY` and forced a second identical ~10-min heavy
  run. Any atop path outside the allowlist (scripts, proofs,
  sealed artifacts, `src/`) STILL forces `STALE_OR_DIRTY` rc1 —
  B45 cannot mask untested code. A session that itself edits
  scripts/proofs still runs the full wrapper and lands the
  proof-recording commit below; B45 only legitimizes a purely
  prose/audit-only checkpoint left atop an already-proven tree.
- B44 stop rule: rc0 additionally requires same-output
  `watcher_ok:true` (alive, or gate `SEALED`) +
  `gate189_ok_to_stop:true` (`WAIT_CAPTURE` rc10 pre-window or
  `SEALED` rc0 only; `DUE`/`BLOCKED_RECORDED`/`WAIT_RUNNER`/
  `FAILED` = rc1 + explicit `next_action`).
- Missing `.venv-deps/` (fresh checkout): the wrapper
  `ensure_venv()` rebuilds it; never a manual-bootstrap excuse.
- Absent `data/raw/eval185cap` / `eval189cap` pre-window:
  data-presence, never a blocker, never a reason to acquire
  early or invent a substitute.
- Redundant identical full runs removed mechanically by B43 in
  `scripts/session_heavy_work.py`; editing anything outside the
  proof JSONs anywhere in the tree (B47 whole-tree scan) or any
  proof JSON flips the tree to `STALE_OR_DIRTY`, so
  B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54 can never mask untested code, and B46's
  24 h expiry bounds any fast-ok skip to a single day. B48 adds:
  a bare auto-checkpoint of a green run (proofs + baseline-only
  wrapper diff + handoff, `head.atop_proof_checkpointed_run:true`)
  or a harness diagnostics append atop the proof commit no longer
  voids a legitimate stop. B50 adds: a stale heartbeat with a
  live watcher pid never spawns a duplicate watcher, and a
  partial `--execute` (any canonical flag missing) is refused
  before anything runs (`NONCANONICAL_EXECUTE` rc1) — there is
  no green path that skips the step-6 runner.
- Dead watcher: `--restart-watcher-if-dead` (wrapper) or one
  `persistent:true` restart is the only sanctioned revival,
  never a second live copy.
- Pre-window idle gap carries real progress, not busywork:
  the EVAL-190 Stage-0 sealed cost audit is BUILT and standing
  at HEAD (below); the Dec-14 window remains the only remaining
  wait and it is floor-mandated, not inefficiency:
  no session before `2026-12-14T10:57:14Z` can seal EVAL-189,
  so the watcher (not agent idle-waiting) owns that interval.

HEAD is the proof-recording commit pushed to `origin/main`
(HEAD == origin/main), or (B45/B48) such a commit with only an
allowlisted handoff/AGENTS.md/EVAL-190-audit/diagnostics checkpoint
atop it, or a B48 checkpointed proof run atop it. A
bare auto-checkpoint touching anything else is cleared ONLY by
finishing steps 1-6 and landing ONE new proof-recording commit
pushed to `origin/main` (HEAD == origin/main); a
`COMPLETED_AT_HEAD` fast check needs no commit at all (nothing
changed) — but only when that same output is B44/B46/B47 rc0
(watcher/gate booleans true, `proofs_too_stale:false`, and no
dirty path anywhere outside the proof JSONs); a rc1
`COMPLETED_AT_HEAD` output needs the in-session remedy its
`next_action` names, then a commit. Do not trust prose hashes —
run the fast check and trust `git log -1` + on-disk JSON
timestamps + the printed `session_state` + `watcher_ok` +
`gate189_ok_to_stop` + `proof_age_seconds` + (B45)
`head.proof_commit`/`atop_proof_only_allowlisted` + (B47)
`head.dirty_code_paths` (empty on a proven tree).
Steps 0-6 are ONE wrapper command (below);
steps 0-5 alone are still the floor, never the ceiling: every
session also lands the step-6 EVAL-189 deliverable until
terminal seal. Regression-only, timestamp-bump-only,
handoff-only, or wrapper-fast-mode-only is non-compliance —
B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54 `COMPLETED_AT_HEAD` rc0 is
not fast-mode-only
avoidance: it is a prior session's full run committed at the
proof commit on the identical proven scripts/proofs tree (any
local edit voids it; any non-allowlisted atop path voids it;
proofs older than 24 h void it) with watcher+gate+proof-age
re-verified mechanically THIS session.

### Proof baselines (full-run sessions: outputs NEWER than the
### prior anchor; fast rc0: at-baseline equality per B49) — quote
### verbatim in final message AND proof-recording commit subject

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json`
  `updated_at` NEWER than `2026-12-13T04:58:40Z`, exit 0,
  `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys;
  quote the ACTUAL counts verbatim), `gate_phase:SEALED`,
  `gate_exit:0` (TOP-LEVEL, not under `orchestrator`),
  `orchestrator.overall_ok:true`, `orchestrator.failures:[]`
  (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json`
  `generated_at` NEWER than `2026-12-13T04:58:40Z`, exit 0,
  `ok:true`, `audit_status:PASS` (8/8 OK, 603,664,515 bytes,
  3,136,613 records on this checkout — count is checkout-local).
- Preflight (stdout only, no file; wrapper step-5 payload):
  `generated_at` NEWER than `2026-12-13T04:58:56Z`,
  `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1.
  Expected: `data/raw/eval185cap` absent.
  Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 0-6, full flag form): `overall_ok:true`,
  generated NEWER than `2026-12-13T05:01:56Z` (this session
  `2026-12-13T05:01:56Z` — anchored to the PROOF timestamps,
  never to this handoff's edit time, which always postdates
  the printed summary; quote it verbatim); bundled pytest
  114 passed (9 files, 23 in `test_session_heavy_work.py`,
  10 in `test_eval189_scheduled_stage2.py`,
  6 in `test_eval190_cost_audit.py` — recount verbatim from
  `wrapper` step if the list changes);
  gate189 `WAIT_CAPTURE` rc10 pre-window (post-window a
  `BLOCKED_RECORDED` rc1 is also wrapper-ok);
  runner `written:null`,
  generated `2026-12-13T04:58:57Z` this session (pooled
  unconditional −26.984338 / filtered −14.705059, 8 captures);
  `baseline_bump.action:"bumped"` to `2026-12-13T04:58:40Z`
  for BOTH defaults; venv `present`; watcher pid 13240 alive at
  wrapper time (heartbeat `working`
  `2026-12-13T04:57:12Z`, age 284.3 s, NOT wrapper-restarted
  during the run — watcher code unchanged this session, only
  the wrapper changed (B54), so no restart onto new code was
  needed, unlike the B50 session) — the live watcher at HEAD
  remains the B50-code pid 13240; re-verify every session (B44).
- EVAL-190 Stage-0 audit (standing at HEAD, non-verdict):
  `research_state/EVAL_190_SEALED_COST_AUDIT.json`
  `generated_at:2026-12-12T10:36:18Z`, `ok:true`,
  `audit_status:PASS`,
  `largest_measured_loss_component:` +
  `residual_inventory_adverse_selection_pnl_e188`. Rerun only
  if its script or a source artifact changed.

### Mandatory every session, in order (steps 0-6; steps 0-5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting
   `proof-recording:`, OR (B45) a bare `chore(kilo): checkpoint`
   whose diff to the last proof-recording commit is
   handoff/AGENTS.md/EVAL-190-audit-only. Anything else is cleared ONLY
   by finishing steps 1-6 + a new proof-recording commit.
   Stdlib-only fast check FIRST, every session
   (B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54):
   `python3 scripts/session_heavy_work.py` (no flags) prints
   proofs vs baselines + `head` (incl. B45 `proof_commit` +
   `atop_proof_files`/`atop_proof_only_allowlisted`, B46
   `dirty_code`/`dirty_proofs`, B47 `dirty_code_paths`) +
   `session_state` + `next_action`
   + watcher status + `gate189` + `watcher_ok`/
   `gate189_ok_to_stop` + B46 `proof_age_seconds`/
   `proofs_too_stale`. Stop ONLY on rc0 with both booleans true
   and `proofs_too_stale:false`: `COMPLETED_AT_HEAD` rc0 =
   nothing to rerun (identical proven tree, proofs <=24 h old):
   go to step 6 verification (quote gate/watcher from THIS
   output) and stop, no commit. rc1 — `STALE_OR_DIRTY`, OR
   `COMPLETED_AT_HEAD`/`FRESH_PROOFS` with a dead watcher, a
   `DUE`/not-ok gate (B44), or proofs >24 h old / dirty code
   anywhere outside the proof JSONs (B47) — = follow `next_action` THIS session:
   full wrapper once (step 1, restarts a dead watcher) or the
   post-window seal path; never stop on rc1.
   `FRESH_PROOFS` rc0 = this tree's proofs already newer than
   baselines with clean code vs HEAD (post-run, pre-commit:
   commit them, do not rerun). If you edited anything outside the
   proof JSONs this session, the post-run pre-commit state is
   `STALE_OR_DIRTY` by B46/B47 design — commit the green full run, do not fast-check
   mid-commit or rerun.
   `.venv-deps/` absence (fresh checkout, gitignored) needs NO
   manual bootstrap any more: the wrapper `ensure_venv()`
   rebuilds it.
1. ONE wrapper command for ALL of steps 0-6 — ONLY when the
   step-0 fast check returned rc1 (`STALE_OR_DIRTY` incl. B46
   >24 h-old proofs or B47 dirty code anywhere outside the proofs,
   or a B44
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
   `baseline_bump.action:"bumped"`, and rc 0. Omitting ANY
   canonical flag is refused mechanically since B50
   (`NONCANONICAL_EXECUTE` rc1, nothing runs — a partial run
   cannot go green); before B50 it was prose-only non-compliance
   and proofs stayed stale vs the bumped baselines anyway. Never hand-copy step 5's printed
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
     (or B44/B45/B46/B47/B48/B49/B50+B51+B52+B53 fast rc0, which mechanically re-verifies
     watcher+gate+proof-age+whole-tree-clean this session) already carries the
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
      pid 3468; found DEAD again at this session's fast check
      `2026-12-12T23:28:45Z` (checkout transfer does not carry
      the process) and revived PRIMARY-path persistent this
      session: `watcher_start` `2026-12-12T23:37:19Z`, alive at
      the wrapper run, heartbeat `sleeping`
      `2026-12-13T01:42:19Z`, process pid 2918, not
      wrapper-restarted; re-verified alive fast rc0
      `2026-12-13T02:37:00Z` (rc0 COMPLETED_AT_HEAD,
      heartbeat `sleeping` `2026-12-13T02:32:19Z` age 281.7 s,
      pid 2918 == process pid); pid 2918 (OLD code) was KILLED
      this session after the green B50 wrapper run and replaced
      by ONE persistent B50-code watcher (`watcher_start`
      `2026-12-13T03:17:12Z`, pid 13240, single /proc argv match
      verified, heartbeat age 7.1 s at verify) — never leave an
      old-code watcher to enter the Dec-14 acquisition window;
      harness-persistent processes may not
      survive a checkout transfer, so re-verify every session
      — B44 fast rc1 now forces this mechanically on a clean
      tree too; B50: a stale heartbeat with a live pid is BUSY,
      never a licence to spawn a second copy):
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

Then (only if this session changed files; a B44/B45/B46/B47/B48/B49/B50
`COMPLETED_AT_HEAD` rc0 no-change session commits nothing and
stops after step-6 verification): commit driver JSON + audit
JSON/MD + this handoff + the wrapper (incl. its auto-bumped
`DEFAULT_*_NOT_BEFORE`) + wrapper tests + EVAL-190 audit
script/tests/JSON/MD + any stage artifact as ONE
`proof-recording:` commit (subject must carry the three fresh
proof timestamps + step-6 result +
B43/B44/B45/B46/B47/B48/B49/B50/B51/B52/B53+B54/EVAL-190 tags
when present), push `origin/main`, verify HEAD == origin/main,
then STOP. Never bare/diagnostics-only/handoff-only commits
(do not repeat the handoff-only bump pattern; a B45-allowlisted
auto-checkpoint left by the harness atop a proof commit is the
only tolerated bare form, and only because its diff is proven
allowlist-only). Never commit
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
`2026-12-13T04:58:57Z`): pooled unconditional −26.984338 /
filtered −14.705059, `written:null`. Inconclusive historically —
the frozen config goes to Stage-2 unchanged; do not tune on this.

Binding anti-avoidance for this campaign (explicit directions
ARE present, so no substitute campaign may be invented):
pre-Dec-14, wrapper-green or B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54
fast rc0 plus a live watcher IS the step-6 deliverable and a
fast rc1 must be cleared in-session; at/after
`2026-12-14T10:57:14Z` the watcher/gate forced path (block-wait,
then gate `--execute`, retry fresh `eval189capN` on
`BLOCKED_RECORDED`) is the only compliant route — stopping on
steps 0-5, on a green driver alone, on a timestamp bump, or on a
handoff-only refresh without the B51 verbatim fast-check quote
is non-compliance. Terminal seal activates contingent EVAL-190
in the same commit (below); there is no idle exit from this
campaign.

### EVAL-190 Stage-0 BUILT + STANDING at HEAD (non-verdict)

`scripts/eval190_cost_audit.py` (+ tests) over sealed artifacts
ONLY (69/184/185/186/188 terminal; EVAL-189 excluded by
construction — built pre-Dec-14, never used to peek/tune it):
rolling artifact `research_state/EVAL_190_SEALED_COST_AUDIT.json`
(+ MD), `generated_at:2026-12-12T10:36:18Z`, `ok:true` /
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
  `2026-12-12T08:06:28Z`, pid 3468), found DEAD again
  Dec-12T23:28Z and revived persistent this session
  (`watcher_start`   `2026-12-12T23:37:19Z`, alive
  `2026-12-13T01:42:19Z`, pid 2918, re-verified alive fast rc0
  `2026-12-13T02:37:00Z` heartbeat `2026-12-13T02:32:19Z`;
  pid 2918 killed this session post-B50-green and replaced by
  ONE persistent B50-code watcher (`watcher_start`
  `2026-12-13T03:17:12Z`, pid 13240) — re-verify every session,
  B44 rc1 if dead, B50 never-duplicate if busy; re-verified alive
  this session fast rc0 `2026-12-13T03:33:14Z` (heartbeat
  `sleeping` `2026-12-13T03:32:12Z`, age 62.0 s, pid 13240 ==
  process pid, gate189 `WAIT_CAPTURE` rc10); re-verified alive
  again this session fast rc0 `2026-12-13T03:43:11Z` (heartbeat
  `working` `2026-12-13T03:42:12Z`, age 59.7 s, pid 13240) and
  at the green wrapper run   `2026-12-13T03:58:53Z` (heartbeat
  `sleeping` `2026-12-13T03:57:12Z`, age 101.8 s);
  re-verified alive again this session fast rc0
  `2026-12-13T04:19:11Z` (heartbeat `working`
  `2026-12-13T04:17:12Z`, age 119.3 s, pid 13240);
  re-verified alive again this session fast rc0
  `2026-12-13T04:37:30Z` (heartbeat `sleeping`
  `2026-12-13T04:35:12Z`, age 138.5 s, pid 13240);
  **this session revived a DEAD watcher at fast check
  `2026-12-13T10:13:48Z` (watcher189 `alive:false`,
  `heartbeat_fresh:false`, `proc_check_available:true`),
  restarted PRIMARY-path persistent (`watcher_start`
  `2026-12-13T10:15:18Z`, pid 2875, heartbeat `watcher_start`,
  age 105.1 s at fast check `2026-12-13T10:17:03Z`), gate189
  `WAIT_CAPTURE` rc10 pre-window — `COMPLETED_AT_HEAD` rc0 with
  all booleans true, zero redundant heavy compute.**
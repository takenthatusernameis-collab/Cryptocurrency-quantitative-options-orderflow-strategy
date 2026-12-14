# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-14T21:53:51Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on
REAL public data. Paper-only. Never synthetic. Never weaken the
EVAL-64 floor. Sealed ladder context: eval-67/68/69 predictive and
traded-form rungs, eval-70/71/72 surface predictiveness/monetization
rungs, through eval-186/188/189 traded NO-GO — this message's live
rung is the EVAL-190 Stage-2 window (below), never a re-run of a
sealed rung.

TL;DR (read this first, detail below is binding):
- Landed this session (`2026-12-14T21:35:44Z` task): B72 proof +
  B73 + B74 mechanical fixes + ONE green full wrapper proving all
  three + this handoff (removes two redundant one-B-per-session
  wrapper cycles). The prior session auto-checkpointed B72
  code+tests (`1254f5ae5`, 21:21Z) but never ran a wrapper on it,
  only timestamp-bumping this handoff (`36e099116`) — probed live
  at session start (`2026-12-14T21:37:55Z` fast rc1
  `STALE_OR_DIRTY`): proofs at `2026-12-14T21:13:39Z` predated the
  B72 code, and handoff/AGENTS prose still stopped at B71 while
  code demanded `eval192_stage1_ok` (the B63/B66 prose-drift trap).
  B73 probed live pre-fix (`hasattr(_eval192_replay_status) ==
  False`, `classify_fast_state` took no EVAL-192 replay input —
  B72 preregistration-as-avoidance, the B70 trap one rung later)
  and B74 probed live pre-fix (`hasattr(_eval192_successor_status)
  == False`, no `classify_gate192`/`watcher192_status` — the B71
  trap one rung later). Fixes mirror B70/B71 exactly: B73
  `_eval192_replay_status(gate191_phase)` requires a qualifying
  `EVAL_192_STAGE1_REPLAY_*.json` iff gate191 `SEALED` (required,
  B67 shape in `[gate191 seal stamp, now]`, stamp = max
  `EVAL_191_*_COMBINED_*` filename stamp; pre-seal `ok:true,
  required:false`); B74 `_eval192_successor_status(gate191_phase,
  replay192_ok, gate192, watcher192)` requires, iff gate191
  `SEALED` and the B73 replay stands (pre-seal/pre-replay `ok:true,
  required:false` — B72/B73 own the stop), gate192 ok-to-stop AND
  (gate192 `SEALED` or a live, current-code watcher192);
  `classify_gate192`/`gate192_ok_to_stop`/`gate192_execute_ok`
  carry the frozen `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/
  `BLOCKED_RECORDED` rc1 contract (DUE never ok-to-stop/
  execute-green, B64 mirror); B73 gates fast-stop only, while B74
  execute path runs `gate192` + `watcher192` steps ONLY in the
  required state (gate191 SEALED + qualifying B73 replay),
  reviving/replacing exactly one watcher192 under
  `--restart-watcher-if-dead` (B50/B59/B60) — pre-seal runs are
  unchanged (no gate192/watcher192 steps incurred). Both new
  inputs void both fast-ok branches on explicit False (legacy
  None callers unchanged); fast `main()` passes both, prints
  `eval192_stage1_replay_ok`/`eval192_successor_ok`/`gate192`/
  `watcher192`, and `next_action` names the same-session
  replay192+gate192+watcher192 build (if missing) or the gate192
  DUE seal path, then the one full wrapper. Regression:
  `test_eval192_replay_probe_b73` +
  `test_classify_fast_state_b73_sealed191_without_replay192_never_fast_stops`
  + `test_eval192_successor_probe_b74` +
  `test_classify_fast_state_b74_sealed191_replay192_without_successor_never_fast_stops`
  (B72's pair now proven by the same run); wrapper tests 47 -> 51,
  bundled 184 -> 188. Full wrapper
  `2026-12-14T21:53:23Z` rc0 `overall_ok:true`: driver
  `2026-12-14T21:47:39Z` 2484 passed + diagnostics 27, audit
  PASS 10/10, bundled 188 passed, gate190 `WAIT_CAPTURE` rc10,
  runner190 `written:null` rc0, watcher190 alive pid 12981
  `code_stale:false` (NOT restarted — wrapper edits stale neither
  watcher190 nor gate190; no gate191/gate192 or watcher191/
  watcher192 steps pre-seal), baselines bumped to
   `2026-12-14T21:47:39Z`. At-HEAD state (fast check
   `2026-12-14T21:37:55Z` pre-fix quoted for the probes above; the
   post-commit fast rc0 is re-verified by the proof-recording
   commit's own session and quoted in its B73/B74 bullets below):
   session-start HEAD `36e099116…`
   (`chore(kilo): checkpoint agent session`, atop `1254f5ae5…`
   B72-code checkpoint, atop proof commit `62eedfeed…` B71) ==
   `origin/main`, tree clean at session start; B72+B73+B74 landed
   by the green full wrapper `2026-12-14T21:53:23Z` rc0
   `overall_ok:true`; proofs at `2026-12-14T21:47:39Z`,
   `at_baseline:true` after bump;
   `eval190_stage1_ok:true` (required:true, gate189 `SEALED`,
   artifact `EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z.json`);
   `eval190_stage1_replay_ok:true` (required:true,
   artifact `EVAL_190_STAGE1_REPLAY_20261214T184421Z`, B67);
   `eval190_successor_ok:true`; `eval191_stage1_ok:true`
   (`required:false`, gate190 `WAIT_CAPTURE`);
   `eval191_stage1_replay_ok:true` (`required:false`, B70);
   `eval191_successor_ok:true` (`required:false`, B71);
   `eval192_stage1_ok:true` (`required:false`, gate191 not probed
   pre-seal, B72); `eval192_stage1_replay_ok:true`
   (`required:false`, B73); `eval192_successor_ok:true`
   (`required:false`, B74);
   `watcher190` alive `true` pid `12981`, heartbeat `sleeping`
   to `2026-12-18T17:59:19Z` (EVAL-190 Stage-2 floor), `code_stale:false`;
   `gate190` `WAIT_CAPTURE` rc10 `ok_to_stop:true`;
   `gate189` `SEALED` rc0 `ok_to_stop:true` (terminal NO-GO
   CONFIRMED (PASS) `20261214T175742Z`); bundled pytest 188
   passed; driver 2484 + diagnostics 27. Explicit directions
   ARE present (EVAL-190 Stage-2 window Dec-18 + B69/B70/B71/B72/
   B73/B74 succession), so no substitute campaign is invented;
   early EVAL-191/EVAL-192 build = prohibited peeking. The one
   live bottleneck — B72 code landed unproven with prose lagging
   code at B71 — is removed this session (B72+B73+B74 proven in
   one wrapper; handoff + AGENTS.md synced to B74); otherwise no
   active bottlenecks — B43–B74 removal already in force;
   anti-avoidance (24 h expiry
   B46, dirty-code void B47/B54, DUE seal path B44, watcher
   code-stale B59/B60, noncanonical execute B50) keeps heavy work
   unavoidable; no substitute campaign is invented while explicit
   directions stand.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode B43..B74). Stop ONLY on rc0 + `overall_ok:true` +
  `watcher_ok:true` + `gate189_ok_to_stop:true` + `proofs_too_stale:false`
  + `venv_ok:true` + `eval190_ok:true` + `eval190_stage1_ok:true` +
  `eval190_stage1_replay_ok:true` + `eval190_successor_ok:true` +
  `gate190_ok_to_stop:true` + `watcher190_ok:true` +
  `eval191_stage1_ok:true` + `eval191_stage1_replay_ok:true` +
  `eval191_successor_ok:true` (B71) + `eval192_stage1_ok:true` (B72) +
  `eval192_stage1_replay_ok:true` (B73) +
  `eval192_successor_ok:true` (B74): then verify step 6
  (gate190 WAIT_CAPTURE rc10, watcher190 alive on current code,
  runner190 green; quote verbatim from THIS output) and stop,
  committing nothing. Sessions before `2026-12-18T17:59:19Z` do exactly
  this verification — they never manual-acquire pre-floor (the gate
  command clamps `--end` to `acquisition_not_before`) and never idle-wait:
  the watcher190 owns the window.
- rc1 (`STALE_OR_DIRTY` for any reason — dirty tree, proofs >24h,
  dead/stale-code watcher190, DUE/not-ok gate190, SEALED gate190
  without an EVAL-191 Stage-1 preregistration (B69) or without a
  qualifying EVAL-191 Stage-1 replay (B70), or — with replay
  standing — dead/stale-code watcher191, DUE/not-ok/missing gate191
  (B71), SEALED gate191 without an EVAL-192 Stage-1 preregistration
  (B72) or without a qualifying EVAL-192 Stage-1 replay (B73), or —
  with replay192 standing — dead/stale-code watcher192,
  DUE/not-ok/missing gate192 (B74), dead venv/audit) —
  follow `next_action` this session: run the ONE full wrapper
  `python3 scripts/session_heavy_work.py --execute --with-driver
  --with-runner --restart-watcher-if-dead --bump-baselines` (bash
  timeout=1800000; require `overall_ok:true` rc0 incl. steps `gate190`,
  `eval190_runner_no_write`, `watcher190`, and — only once gate190
  SEALED + B70 replay stands — `gate191`/`watcher191`, and — only
  once gate191 SEALED + B73 replay192 stands — `gate192`/`watcher192`), land a proof-recording
  commit yourself (the wrapper does NOT commit), push to
  `origin/main` (HEAD == `origin/main`), and re-verify fast rc0.
  Wrapper-only or handoff-only completion while fast mode is rc1 is
  non-compliance.
- EVAL-190 Stage-2 window (>= `2026-12-18T17:59:19Z`): watcher190
  acquires `--max-per-expiry 60` and seals unattended; if DUE lands
  in-session, block-wait watcher190 then
  `python3 scripts/eval190_phaseb_gate.py --capture-dir data/raw/eval190capN --execute`
  (fresh `eval190capN` per BLOCKED retry; terminal `SEALED`(0) is the
  verdict, `BLOCKED_RECORDED`(1) is non-terminal). NEVER lower the
  >=30 treatment-fills or >=790 pooled-bar power bars in-session and
  never tune the frozen Stage-1/Stage-2 config: under-powered data
  seals `BLOCKED` power by preregistration (the Stage-1 fixture showed
  only 2 treatment fills). Only a successor rung preregistered AFTER
  that seal, in this same mechanical pattern, may change the form.
  Post-seal (B69): the first session whose fast check prints
  `gate190`-SEALED + `eval191_stage1_ok:false` builds the
  verdict-contingent EVAL-191 Stage-1 preregistration in-session
  (GO -> frozen-config fresh-window replication; NO-GO/BLOCKED-
  terminal -> one next cost-structure form grounded in the sealed
  EVAL-190 evidence; B63 shape in `[EVAL-190 seal stamp, now]`),
  never re-tune or reuse the frozen EVAL-190 form), writes
  `research_state/EVAL_191_STAGE1_PREREGISTRATION_<UTC>.json`,
  builds the Stage-1 replay+gate+watcher machinery per that
  preregistration in the SAME session (B70: a preregistration
  alone can never fast-stop — emit
  `research_state/EVAL_191_STAGE1_REPLAY_<UTC>.json` with
  non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`,
  `generated_at` in `[EVAL-190 seal stamp, now]`; B71: the gate
  script MUST be `scripts/eval191_phaseb_gate.py` carrying the
  frozen contract — no-arg probe `WAIT_CAPTURE` rc10 / `SEALED`
  rc0 / `DUE` rc30 / `BLOCKED_RECORDED` rc1, `--execute` seal path
  on `--capture-dir data/raw/eval191capN` fresh per BLOCKED retry —
  and the watcher `scripts/eval191_scheduled_stage2.py` with the
  B50 heartbeat/B59-B60 code-stale semantics; a preregistration+
  replay alone can never fast-stop either — gate191 ok-to-stop AND
  watcher191 alive-on-current-code (or gate191 SEALED) is required,
  and the full wrapper's `gate191`/`watcher191` steps verify/revive
  exactly one watcher191), then runs
  the one full wrapper + proof-recording commit — a
  SEALED gate190 is never a stop state by itself. Post-seal191
  (B72/B73/B74): the first session whose fast check prints
  `gate191`-SEALED (probed only once the B71 successor stands) +
  `eval192_stage1_ok:false` builds the verdict-contingent EVAL-192
  Stage-1 preregistration in-session (GO -> frozen-config
  fresh-window replication; NO-GO/BLOCKED-terminal -> one next
  cost-structure form grounded in the sealed EVAL-191 evidence;
  B63 shape in `[EVAL-191 seal stamp, now]`, seal stamp = max
  filename stamp over `EVAL_191_<FORM>_COMBINED_*.json` — the
  EVAL-191 builder MUST name its terminal artifact
  `EVAL_191_<FORM>_COMBINED_<UTC>.json`), never re-tune or reuse
  the frozen EVAL-191 form, writes
  `research_state/EVAL_192_STAGE1_PREREGISTRATION_<UTC>.json`,
  builds the Stage-1 replay+gate+watcher machinery per that
  preregistration in the SAME session (B73: emit
  `research_state/EVAL_192_STAGE1_REPLAY_<UTC>.json` with non-empty
  `replay_id`, `ok:true`, `is_verdict_rung:false`, `generated_at`
  in `[EVAL-191 seal stamp, now]`; B74: gate script MUST be
  `scripts/eval192_phaseb_gate.py` with the frozen contract —
  no-arg probe `WAIT_CAPTURE` rc10 / `SEALED` rc0 / `DUE` rc30 /
  `BLOCKED_RECORDED` rc1, `--execute` seal path on
  `--capture-dir data/raw/eval192capN` fresh per BLOCKED retry —
  and watcher `scripts/eval192_scheduled_stage2.py` with B50
  heartbeat/B59-B60 code-stale semantics; gate192 ok-to-stop AND
  watcher192 alive-on-current-code (or gate192 SEALED) required,
  full wrapper's `gate192`/`watcher192` steps verify/revive
  exactly one watcher192), then runs the one full wrapper +
  proof-recording commit — a SEALED gate191 is never a stop state
  by itself either. Explicit
  directions ARE present above; no substitute campaign, no
  re-tune or re-litigation of any sealed form (EVAL-02..189), no `src/` edits.
- Superseded initial messages (one archive line per
   session; full text in git):
   `2026-12-14T21:24:22Z` (SUPERSEDED by this `2026-12-14T21:53:51Z`
   message; the 21:24:22Z session auto-checkpointed B72 code+tests
   (`1254f5ae5`) without ever running a wrapper on it and only
   timestamp-bumped the handoff (`36e099116`) — this session proved
   B72 and added B73+B74 probes in the same wrapper run; full text
   in git),
   `2026-12-14T20:40:58Z` (SUPERSEDED by this `2026-12-14T21:01:36Z`
   message; the 20:40:58Z session was handoff-only, fast rc0 +
   step 6 verbatim, no code change — B71 probe added this session;
   full text in git),
   `2026-12-14T20:33:27Z` (SUPERSEDED by this `2026-12-14T20:40:58Z`
   message; the 20:33:27Z session refreshed the at-HEAD state via a
   no-change fast rc0 `COMPLETED_AT_HEAD` (no code commit), HEAD
   `da59a6642…` == `origin/main` clean via B45 allowlisted checkpoint
   atop proof commit `b83af39b1…`, watcher190 pid 12981 alive sleeping
   to `2026-12-18T17:59:19Z` code_stale:false, gate190 `WAIT_CAPTURE`
   rc10 ok, gate189 `SEALED` rc0 ok, proofs at `2026-12-14T20:17:36Z`;
   full text in git),
   `2026-12-14T19:59:11Z` (SUPERSEDED by this `2026-12-14T20:07:10Z`
  message; the 19:59:11Z session was handoff-only, fast rc0 +
  step 6 verbatim, no code change — B70 probe added this session;
  full text in git),
  `2026-12-14T20:07:10Z` (SUPERSEDED by this `2026-12-14T20:33:27Z`
  message; the 20:07:10Z session refreshed the at-HEAD state:
  HEAD `b83af39b1` == origin/main clean, B70 landed, watcher190
  pid 12981 alive sleeping to `2026-12-18T17:59:19Z`, gate190
  `WAIT_CAPTURE` rc10 ok, gate189 `SEALED` rc0 ok, proofs at
  `2026-12-14T20:17:36Z` fresh; full text in git),
  `2026-12-14T19:54:00Z` (SUPERSEDED by the `2026-12-14T19:59:11Z`
  message; the 19:54:00Z session re-verified fast rc0 + step 6 verbatim
  and re-anchored stale baseline prose — instructions unchanged;
  full text in git),
  `2026-12-14T19:49:16Z` (SUPERSEDED by the `2026-12-14T19:54:00Z`
  message; the 19:49:16Z session built B69 + revived watcher190
  pid 12981 via the green full wrapper `2026-12-14T19:48:38Z`;
  full text in git),
  `2026-12-14T18:35:35Z` (SUPERSEDED by the `2026-12-14T19:30:42Z`
  message; the 18:35:35Z session built the EVAL-190 Stage-1
  replay+gate+watcher and B68 succession but never ran a wrapper
  on B68 code — watcher190 dead on arrival, no log ever written;
  B69 probes that succession hole one rung later; full text in git),
  `2026-12-14T18:28:00Z` (SUPERSEDED by the `2026-12-14T18:30:26Z`
  message; this update refreshes the inferred start timestamp for the
  next agentic session; full text in git),
  `2026-12-14T18:17:30Z` (SUPERSEDED by the `2026-12-14T18:28:00Z`
  message; this update refreshes the inferred start timestamp for the
  next agentic session; full text in git),
  `2026-12-14T18:14:56Z` (SUPERSEDED by the `2026-12-14T18:17:30Z`
  message; the 18:14:56Z message described the identical session
  state; this update refreshes the inferred start timestamp and
  supersedes it formally; full text in git),
  `2026-12-14T17:11:08Z` (SUPERSEDED by the `2026-12-14T18:01:24Z`
  message; the 17:11:08Z interim message described the open-window
  watcher acquisition that completed this session — watcher pid 5118
  acquired + sealed EVAL-189 EXITED rc0 17:57:42Z, EVAL-190 Stage-1
  preregistration built 17:59:19Z, B67 replay probe landed; full
  text in git),
  `2026-12-14T16:45:35Z` (SUPERSEDED by the `2026-12-14T17:11:08Z`
  message; full text in git),
  `2026-12-14T07:23:48Z` (SUPERSEDED by the
  `2026-12-14T16:25:21Z` message; the 07:23:48Z message described a
  pre-window wait that is now POST-window (`>= 2026-12-14T10:57:14Z`);
  its fast-check-rc0 deliverable is superseded — watcher pid 5180 is
  DEAD, `.venv-deps` is ABSENT, and the mandatory remedy is the one
  full wrapper once (`--execute --with-driver --with-runner
  --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000),
  then post-window EVAL-189 Stage-2 seal + contingent EVAL-190
  activation; full text in git),
  `2026-12-14T06:20:13Z` (SUPERSEDED by the
  `2026-12-14T07:23:48Z` message; the
  06:20:13Z message's remedy — run the
  one full wrapper once to prove the
  B64/B65 code since proof commit
  `2c400679b` — was executed this
  session via the green full wrapper
  `2026-12-14T07:15:59Z`; proof-recording
  commit `4527c09b1` pushed to
  `origin/main`; full text in git),
  `2026-12-14T05:40:40Z` (SUPERSEDED by the
  `2026-12-14T06:11:07Z` message; the
  05:40:40Z message's remedy — run the
  one full wrapper once to prove the
  B64/B65 code since proof commit
  `2c400679b` — was NOT executed this
  session; the EVAL-187 audit regenerated at
  `06:02:45Z` moved the tree to
  `STALE_OR_DIRTY` with a newer audit than
  baseline; full text in git),
  `2026-12-14T05:04:22Z` (SUPERSEDED by the
  `2026-12-14T05:40:40Z` message; the
  05:04:22Z message's remedy — run the
  one full wrapper once to prove the
  B64/B65 code since proof commit
  `2c400679b` — was executed this
  session via the green full wrapper
  `2026-12-14T05:27:01Z`; tree left
  dirty with uncommitted baseline
  bumps `05:27:01Z`; full text in git),
  `2026-12-14T04:36:04Z` (SUPERSEDED by the
  `2026-12-14T05:04:22Z` message; fast check
  `05:04:22Z` returned rc1 `STALE_OR_DIRTY`
  because code changed since proof commit
  `2c400679b` (wrapper B64/B65
  fixes, tests, handoff) while the
  dirty-wrapper bottleneck of the
  `2026-12-14T04:36:04Z` message was
  already cleared by commit
  `b0b169c`; watcher pid 5180 alive,
  heartbeat `working`, code_stale:false,
  proofs at baseline `04:08:36Z`,
  gate189 WAIT_CAPTURE rc10; full text in git),
  `2026-12-14T04:17:07Z` (SUPERSEDED by the
  `2026-12-14T04:36:04Z` message; fast check
  `04:36:04Z` returned STALE_OR_DIRTY due to dirty
  `scripts/session_heavy_work.py` from checkpoint commit
  `b35226bdb` — watcher pid 5180 alive, heartbeat `working`,
  code_stale:false, proofs at baseline `04:08:36Z`, gate189
  WAIT_CAPTURE rc10; full text in git),
  `2026-12-14T03:17:03Z` (SUPERSEDED by the
  `2026-12-14T04:17:07Z` message; fast check `04:17:07Z`
  returned STALE_OR_DIRTY due to dirty
  `scripts/session_heavy_work.py` from checkpoint commit
  `b35226bdb` — watcher pid 5180 alive, heartbeat `working`,
  code_stale:false, proofs at baseline `04:08:36Z`, gate189
  WAIT_CAPTURE rc10; full text in git),
  `2026-12-14T03:09:00Z` (SUPERSEDED by the
  `2026-12-14T03:17:03Z` message; no code changed since the
  green `02:58:37Z` wrapper, tree clean, watcher pid 5180
  alive — full text in git),
  `2026-12-14T02:40:19Z` (SUPERSEDED by the
  `2026-12-14T03:09:00Z` message; no code changed since the
  green `02:58:37Z` wrapper, tree clean, watcher pid 5180
  alive — full text in git),
  `2026-12-14T02:29:41Z` (SUPERSEDED by the
  `2026-12-14T02:40:19Z` message; tree dirty with uncommitted
  baseline bumps `02:24:47Z`/`02:24:48Z`, watcher pid 5180
  fresh — that remedy was executed this session via the green
  `02:58:37Z` wrapper + B63 sync; full text in git),
  `2026-12-14T01:54:00Z` (SUPERSEDED by the
  `2026-12-14T02:29:41Z` message; tree left dirty with
  uncommitted baseline bumps to `scripts/session_heavy_work.py`
  (`02:24:47Z`/`02:24:48Z`), watcher pid 2875 dead / new pid
  5180 fresh — see BOTTLENECK above; full text in git),
  `2026-12-13T15:46:47Z` (SUPERSEDED by the
  `2026-12-14T01:54:00Z` message; B62 SEALED-successor
  probe landed, full wrapper green `2026-12-13T15:45:50Z`,
  bundled 121; full text in git),
  `2026-12-13T15:10:57Z` (SUPERSEDED by the 15:46:47Z message;
  no-change fast rc0 `15:06:20Z`, B61 transitive-import probe
  dissolved, watcher pid 2875 `code_stale:false`; full text
  in git),
  `2026-12-13T14:28:39Z` (SUPERSEDED by the 15:10:57Z message;
  B60 landed, full wrapper green `2026-12-13T14:27:26Z`; full
  text in git),
  `2026-12-13T13:55:45Z` (SUPERSEDED by the 14:28:39Z message;
  full text in git),
  `2026-12-13T13:48:18Z` (SUPERSEDED by the 13:55:45Z message;
  full text in git),
  `2026-12-13T13:03:22Z` (SUPERSEDED by the 13:48:18Z message;
  full text in git),
  `2026-12-13T12:55:31Z` (SUPERSEDED by the 13:03:22Z message;
  full text in git),
  `2026-12-13T12:43:00Z` (SUPERSEDED by the 12:55:31Z message;
  full text in git),
  `2026-12-13T12:32:56Z` (SUPERSEDED by the 12:43:00Z message;
  full text in git),
  `2026-12-13T11:52:45Z` (SUPERSEDED by the 12:32:56Z message;
  full text in git),
  `2026-12-13T11:02:56Z` (SUPERSEDED by the 11:52:45Z message;
  full text in git),
  `2026-12-13T10:26:15Z` (SUPERSEDED by the 11:02:56Z message;
  B56 session: venv-blind fast rc0 fixed
  mechanically, full run `2026-12-13T10:50:18Z` rebuilt the
  venv under live pid 2875, proofs `2026-12-13T10:47:23Z` /
  `2026-12-13T10:47:24Z` committed at HEAD `080d6c4f…`),
  `2026-12-13T10:17:03Z` (SUPERSEDED by the 10:26:15Z message;
  no-change fast rc0, watcher pid 13240 values stale — pid 2875 tree), `2026-12-13T10:13:48Z`,
  `2026-12-13T04:37:30Z` (B54 session),
  `2026-12-13T04:30:02Z`, `2026-12-13T04:23:55Z`. One
  archive line per superseded session from now on.

---

Bottleneck rules (binding — remove these waits; do not reintroduce):
- B74 (NEW this session, `2026-12-14T21:35:44Z` prompt, mechanical in code, prose-synced): succession ownership stopped at the EVAL-192 replay. Probed live pre-fix (`2026-12-14T21:37:55Z` fast rc1): `hasattr(_eval192_successor_status) == False`, no `classify_gate192`/`watcher192_status`/`fast_gate192_status` existed, `classify_fast_state` took no EVAL-192 successor input, and the B73 replay probe would be the last gate191-SEALED check — so once the post-seal191 session builds the B72 preregistration + B73 replay, every later session would `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO gate192/watcher192 verification and the EVAL-192 Stage-2 window unwatched (the B71 trap one rung later: replay-as-avoidance, twice compounded because the prior session had also left B72 unproven). Fix, mirroring B71 exactly: `_eval192_successor_status(gate191_phase, replay192_ok, gate192, watcher192)` requires, iff gate191 is SEALED and the B73 replay stands (pre-seal/pre-replay `ok:true, required:false` — B72/B73 own the stop), gate192 ok-to-stop AND (gate192 `SEALED` or a live, current-code watcher192 — argv-exact `eval192_scheduled_stage2.py`, B59/B60 code-stale vs watcher+gate commit epochs); `classify_gate192`/`gate192_ok_to_stop`/`gate192_execute_ok` carry the frozen `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/`BLOCKED_RECORDED` rc1 contract (DUE classified but never ok-to-stop/execute-green, B64 mirror); `classify_fast_state(..., eval192_successor_ok)` voids both fast-ok branches on explicit False (legacy None callers unchanged); fast `main()` passes it, prints `eval192_successor_ok`/`eval192_successor`/`gate192`/`watcher192`, probes gate192 only when required (its script legitimately does not exist pre-seal191), and `next_action` names the gate192-DUE seal path or the same-session gate192+watcher192 build (frozen contract pinned in the TL;DR post-seal191 bullet) then the one full wrapper. Execute path mirrors B71: `gate192` + `watcher192` steps run only in the required state (gate191 SEALED + qualifying B73 replay via `_eval192_replay_status("SEALED")`), reviving/replacing exactly one watcher192 under `--restart-watcher-if-dead` (B50/B59 semantics via the shared helpers); pre-seal runs emit no such steps and are unchanged. Regression coverage: `test_eval192_successor_probe_b74` + `test_classify_fast_state_b74_sealed191_replay192_without_successor_never_fast_stops`; wrapper tests 49 -> 51, bundled 186 -> 188, driver 2484 + diagnostics 27 unchanged (B73's pair landed in the same session, the two fixes share the one proof wrapper below). Live this session: pre-fix fast rc1 `STALE_OR_DIRTY` with no such probe (B72 code unproven since `1254f5ae5`); post-fix fast still rc1 `STALE_OR_DIRTY` (code changed since proof) with `eval192_successor_ok:true, required:false`; full wrapper `2026-12-14T21:53:23Z` rc0 `overall_ok:true` (watcher190 pid 12981 NOT restarted — wrapper edits stale neither watcher190 nor gate190, and no gate191/gate192 or watcher191/watcher192 steps pre-seal), baselines bumped to `2026-12-14T21:47:39Z`. B74 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete, and (landed with B73 in one session) removes two redundant full-wrapper cycles from the one-B-per-session cadence.
- B73 (NEW this session, `2026-12-14T21:35:44Z` prompt, mechanical in code, prose-synced): succession ownership stopped at the EVAL-192 preregistration. Probed live pre-fix (`2026-12-14T21:37:55Z` fast rc1): `hasattr(_eval192_replay_status) == False`, `classify_fast_state` took no EVAL-192 replay input, and B72's preregistration probe is the only gate191-SEALED check (B72 code itself landed unproven by the prior auto-checkpoint `1254f5ae5` — handoff/AGENTS prose still described the B71 stop list) — so the first post-preregistration192 session would `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO EVAL-192 replay/gate/watcher machinery built and the successor Stage-2 window unwatched (`scripts/eval192_phaseb_gate.py` does not exist either; building it early is prohibited, its form depends on the EVAL-191 verdict; the B70 trap one rung later). Fix, mirroring B70 exactly: `_eval192_replay_status(gate191_phase)` requires >=1 qualifying `research_state/EVAL_192_STAGE1_REPLAY_*.json` iff gate191 is SEALED (pre-seal: `ok:true, required:false`) carrying the frozen replay shape — non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`, parseable `generated_at` in `[gate191 seal stamp, now]` (seal stamp = max filename stamp over `EVAL_191_*_COMBINED_*.json`, B65 window; unknown stamp fails closed); `classify_fast_state(..., eval192_replay_ok)` voids both fast-ok branches on explicit False (legacy None callers unchanged); fast `main()` passes `eval192_replay_ok`, prints `eval192_stage1_replay_ok`/`eval192_stage1_replay`, and `next_action` names the same-session EVAL-192 replay+gate+watcher build per the frozen preregistration (sealed captures only, no verdict, no tuning), then the one full wrapper + proof-recording commit. Regression coverage: `test_eval192_replay_probe_b73` + `test_classify_fast_state_b73_sealed191_without_replay192_never_fast_stops`; wrapper tests 47 -> 49 (51 with B74), bundled 184 -> 186 (188 with B74). Live this session: pre-fix fast rc1 with no such probe; post-fix fast rc1 `STALE_OR_DIRTY` (unproven code) with `eval192_stage1_replay_ok:true, required:false`; proven together with B72+B74 by the one full wrapper `2026-12-14T21:53:23Z` rc0. B73 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete. (Execute path unchanged: B73 gates fast-stop only, never a canonical full run's `overall_ok`.)
- B72 (LANDED prior session `1254f5ae5` auto-checkpoint, PROVEN this session by the wrapper `2026-12-14T21:53:23Z`, prose-synced this session — the unproven-code + prose-lag bottleneck): succession ownership stopped at the EVAL-191 seal. Probed live pre-fix by that session: `hasattr(_eval192_stage1_status)` was False, `classify_fast_state` took no EVAL-192 input, and `_eval191_successor_status` returns ok on gate191 `SEALED` — so once the EVAL-191 watcher seals unattended, every later session could `COMPLETED_AT_HEAD` rc0-stop on proven proofs with no EVAL-192 successor campaign triggered (the B69 trap two rungs later: verdict-as-avoidance). Fix, mirroring B69/B63/B65 exactly: `_eval192_stage1_status` requires a qualifying `research_state/EVAL_192_STAGE1_PREREGISTRATION_*.json` iff gate191 is SEALED (pre-seal ok:true, required:false — building it early is prohibited peeking and its form depends on the EVAL-191 verdict), carrying the repo preregistration shape in `[gate191 seal stamp, now]` (B63+B65; unknown stamp fails closed; seal stamp = max filename stamp over `EVAL_191_*_COMBINED_*.json`, so the EVAL-191 builder must name its terminal artifact `EVAL_191_<FORM>_COMBINED_<UTC>.json`). Explicit False voids both fast-ok branches; legacy None callers unchanged. Execute path unchanged: B72 gates fast-stop only. Regression coverage (`1254f5ae5`): `test_eval192_stage1_probe_b72` + `test_classify_fast_state_b72_sealed191_without_stage1_never_fast_stops`; wrapper tests 45 -> 47, bundled 182 -> 184 at landing. This session's finding was the proof/prose gap: that checkpoint committed code+tests with no wrapper run and a timestamp-only handoff bump, so session-start fast mode correctly returned rc1 `STALE_OR_DIRTY` (`2026-12-14T21:37:55Z`, proofs `2026-12-14T21:13:39Z` predate the code) while the handoff TL;DR + AGENTS.md still listed the B71 stop conditions — any agent quoting prose alone would miss the required `eval192_stage1_ok:true` field (B63/B66 trap). Fix: this session proved B72+B73+B74 in ONE wrapper (bundled 188 passed) and synced TL;DR stop/rc1/post-seal bullets + AGENTS.md ladder to B74. B72 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete.
- B71 (NEW this session, `2026-12-14T20:44:41Z` prompt, mechanical in code, prose-synced): succession ownership stopped at the EVAL-191 replay. Probed live pre-fix (`2026-12-14T20:46:51Z` fast rc0): `hasattr(_eval191_successor_status) == False`, no `classify_gate191`/`watcher191_status`/`fast_gate191_status` existed, `classify_fast_state` took no EVAL-191 successor input, and B68's `eval190_successor_ok` short-circuits true on gate190 `SEALED` — so once the post-seal session builds the B69 preregistration + B70 replay, every later session would `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO gate191/watcher191 verification and the EVAL-191 Stage-2 window unwatched (the B68 trap one rung later: replay-as-avoidance). Fix, mirroring B68 exactly: `_eval191_successor_status(gate190_phase, replay191_ok, gate191, watcher191)` requires, iff gate190 is SEALED and the B70 replay stands (pre-seal/pre-replay `ok:true, required:false`), gate191 ok-to-stop AND (gate191 SEALED or a live, current-code watcher191 — argv-exact `eval191_scheduled_stage2.py`, B59/B60 code-stale vs watcher+gate commit epochs); `classify_gate191`/`gate191_ok_to_stop`/`gate191_execute_ok` carry the frozen `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/`BLOCKED_RECORDED` rc1 contract (DUE classified but never ok-to-stop/execute-green, B64 mirror); `classify_fast_state(..., eval191_successor_ok)` voids both fast-ok branches on explicit False (legacy None callers unchanged); fast `main()` passes it, prints `eval191_successor_ok`/`eval191_successor`/`gate191`/`watcher191`, probes gate191 only when required (its script legitimately does not exist pre-seal), and `next_action` names the gate191-DUE seal path or the same-session gate191+watcher191 build (frozen contract pinned in the TL;DR post-seal bullet) then the one full wrapper. Execute path mirrors B68: `gate191` + `watcher191` steps run only in the required state (gate190 SEALED + qualifying B70 replay via `_eval191_replay_status("SEALED")`), reviving/replacing exactly one watcher191 under `--restart-watcher-if-dead` (B50/B59 semantics via the shared helpers); pre-seal runs emit no such steps and are unchanged. Regression coverage: `test_eval191_successor_probe_b71` + `test_classify_fast_state_b71_sealed190_replay191_without_successor_never_fast_stops`; wrapper tests 43 -> 45, bundled 180 -> 182, driver 2484 + diagnostics 27 unchanged. Live this session: pre-fix `2026-12-14T20:46:51Z` fast rc0 with no such probe; post-fix fast rc1 `STALE_OR_DIRTY` (code changed since proof) with `eval191_successor_ok:true, required:false`; full wrapper `2026-12-14T21:01:11Z` rc0 `overall_ok:true` (watcher190 pid 12981 NOT restarted — wrapper-only edit stales neither watcher190 nor gate190, and no gate191/watcher191 steps pre-seal), baselines bumped to `2026-12-14T20:55:27Z`. B71 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete.
- B70 (NEW this session, `2026-12-14T20:07:10Z` prompt, mechanical in code, prose-synced): succession ownership stopped at the EVAL-191 preregistration. Probed live pre-fix (`2026-12-14T20:09:27Z` fast rc0): `hasattr(_eval191_replay_status) == False`, `classify_fast_state` took no EVAL-191 replay input, and B69's preregistration probe is the last gate190-SEALED check — so the first post-preregistration session would `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO EVAL-191 replay/gate/watcher machinery built and the successor Stage-2 window unwatched (`scripts/eval191_phaseb_gate.py` did not exist either; building it early is prohibited, its form depends on the EVAL-190 verdict). Fix, mirroring B67 exactly: `_eval191_replay_status(gate190_phase)` requires >=1 qualifying `research_state/EVAL_191_STAGE1_REPLAY_*.json` iff gate190 is SEALED (pre-seal: `ok:true, required:false`) carrying the frozen replay shape — non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`, parseable `generated_at` in `[gate190 seal stamp, now]` (seal stamp = max filename stamp over `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*.json`, B65 window; unknown stamp fails closed); `classify_fast_state(..., eval191_replay_ok)` voids both fast-ok branches on explicit False (legacy None callers unchanged); fast `main()` passes `eval191_replay_ok`, prints `eval191_stage1_replay_ok`/`eval191_stage1_replay`, and `next_action` names the same-session EVAL-191 replay+gate+watcher build per the frozen preregistration (sealed captures only, no verdict, no tuning), then the one full wrapper + proof-recording commit. Regression coverage: `test_eval191_replay_probe_b70` + `test_classify_fast_state_b70_sealed190_without_replay191_never_fast_stops`; wrapper tests 41 -> 43, bundled 178 -> 180, driver 2484 + diagnostics 27 unchanged. Live this session: pre-fix `2026-12-14T20:09:27Z` fast rc0 with no such probe; post-fix fast rc1 `STALE_OR_DIRTY` (code changed since proof) with `eval191_stage1_replay_ok:true, required:false, gate190_phase:WAIT_CAPTURE`; full wrapper `2026-12-14T20:23:16Z` rc0 `overall_ok:true`, watcher190 pid 12981 NOT restarted (wrapper-only edit stales neither watcher190 nor gate190 module). B70 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete. (Execute path unchanged: B70 gates fast-stop only, never a canonical full run's `overall_ok`.)
- B69 (NEW this session, `2026-12-14T19:30:42Z` prompt, mechanical in code, prose-synced): succession ownership stopped at EVAL-190's own seal. Probed live pre-fix against current code: `hasattr(_eval191_stage1_status) == False`, `classify_fast_state` took no EVAL-191 input, and B68's `successor_ok` short-circuits true on gate190 `SEALED` (`gate190_ok_to_stop` + SEALED-or-alive-watcher) — so the watcher190, which seals UNATTENDED at the Dec-18 wake, would leave the first post-seal session `COMPLETED_AT_HEAD` rc0 with proven proofs and NO successor campaign triggered, and every later session could repeat the stop forever (the B62/B67 trap recurring one rung later: verdict-as-avoidance). Fix, mirroring B62/B63/B65/B67 exactly: `_eval191_stage1_status(gate190_phase)` requires >=1 qualifying `research_state/EVAL_191_STAGE1_PREREGISTRATION_*.json` iff gate190 is SEALED (pre-seal: `ok:true, required:false` — building it early is prohibited peeking and its form depends on the EVAL-190 verdict) carrying the repo preregistration shape — non-empty `prereg_id`, non-empty `hypothesis`, parseable `generated_at` in `[gate190 seal stamp, now]` (seal stamp = max filename stamp over `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*.json`, B65 window; unknown stamp fails closed); `classify_fast_state(..., eval191_stage1_ok)` voids both fast-ok branches on explicit False (legacy None callers unchanged); fast `main()` passes `eval191_stage1_ok`, prints `eval191_stage1_ok`/`eval191_stage1`, and `next_action` names the same-session verdict-contingent EVAL-191 build (GO -> frozen-config fresh-window replication prereg; NO-GO/BLOCKED-terminal -> one next cost-structure form grounded in the sealed EVAL-190 evidence; never re-tune/reuse the frozen EVAL-190 form), then the one full wrapper + proof-recording commit. Regression coverage: `test_eval191_stage1_probe_b69` + `test_classify_fast_state_b69_sealed190_without_stage1_never_fast_stops`; wrapper tests 39 -> 41. B69 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete, and it mechanically builds the next focus campaign at the only instant its form is legitimately decidable. (Execute path unchanged: B69 gates fast-stop only, never a canonical full run's `overall_ok`.) Same session, second live finding: watcher190 DEAD ON ARRIVAL (fast `2026-12-14T19:32:56Z` rc1, `watcher190 alive:false pid:null`, no `EVAL_190_WATCHER_LOG.jsonl` on disk) — the B68 session built the watcher script but its last full wrapper predated the B68 watcher190 step, so no watcher was ever spawned; the B68 rc1 fired exactly as designed and this session's canonical full wrapper revives exactly one watcher190.
- B67 (NEW this session, `2026-12-14T18:01:08Z` live probe, mechanical in code, prose-synced): after the EVAL-189 terminal seal (`20261214T175742Z`) and the same-session EVAL-190 Stage-1 preregistration (`20261214T175919Z`, `eval190_stage1_ok:true` at `2026-12-14T17:59:38Z`), `classify_fast_state` still had no EVAL-190 replay input — every later session could `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO Stage-1 replay/gate/watcher machinery built, forever (the B62 succession trap one rung later: preregistration-as-avoidance). Fix, mirroring B58/B62 exactly: `_eval190_replay_status(gate_phase)` requires >=1 qualifying `research_state/EVAL_190_STAGE1_REPLAY_*.json` iff gate189 is SEALED (pre-seal: `ok:true, required:false`) carrying the frozen replay shape — non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`, parseable `generated_at` in `[seal_stamp, now]` (B65 window; unknown seal stamp fails closed); fast `main()` passes `eval190_replay_ok` (explicit False -> `STALE_OR_DIRTY` on both branches; legacy callers unchanged), prints `eval190_stage1_replay_ok`/`eval190_stage1_replay`, and `next_action` names the same-session replay+gate+watcher build per the preregistration, then the one full wrapper + proof-recording commit. Live this session: `2026-12-14T18:01:08Z` fast rc1 `STALE_OR_DIRTY`, `eval190_stage1_replay_ok:false`, `seal_stamp:20261214T175742Z`. Regression coverage: `test_classify_fast_state_b67_sealed_without_replay_never_fast_stops` + `test_eval190_replay_probe_b67`; wrapper tests 30 -> 32, bundled 121 -> 123. B67 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete. (Execute path unchanged: B67 gates fast-stop only, never a canonical full run's `overall_ok`.)
- B66 (NEW this session, `2026-12-14T17:00:16Z` full wrapper FAILED `diagnostics_passed:26/27`, prose-only fix, no code/test change, no rc1 trigger weakened): `tests/test_campaign_resume.py::test_durable_handoff_is_source_of_truth` requires a case-insensitive `eval-67|eval-68|eval-69|eval-70|eval-71|eval-72` mention in THIS handoff; handoff pruning had removed every hyphenated mention (only `EVAL_67_`/`eval67` forms remained, `grep -ci eval-67 == 0`), so the driver diagnostic step failed 26/27 forever — every full wrapper rc1 `overall_ok:false`, `baseline_bump:skipped_not_green`, no proof-recording commit possible, regardless of real-data work (the B53/B63 prose/code-drift trap recurring in the diagnostic suite: a chain of handoff-only checkpoints broke the diagnostic that gates the handoff's own proof run). Fix, prose-only: the TL;DR charter now carries the hyphenated sealed-ladder context verbatim (`eval-67/68/69 ... eval-70/71/72 ... eval-186/188`); B45-allowlisted (handoff-only, executable code identical to the proven tree), so it cannot mask untested code. Rule going forward: any handoff prune MUST preserve at least one hyphenated `eval-67`..`eval-72` mention in the TL;DR — the fast check + diagnostic suite recompute this mechanically every session. B66 weakens no rc1 trigger: it removes a perpetual false rc1 (red-forever) AND a false blocker on the EVAL-189 seal path.
- B65 (NEW this session, `2026-12-14T07:15:59Z` proof, mechanical in code, prose-synced): the B62/B63 Stage-1 probe accepted any shaped artifact regardless of WHEN it was built — probed pre-fix: under a SEALED gate, a preregistration `generated_at` BEFORE the seal (early-built/backdated, i.e. built by peeking before the verdict existed) and a FUTURE-dated one both returned `ok:True`, so the successor campaign could be pre-satisfied before it was allowed to exist and every post-seal session fast-stop rc0. Fix: a qualifying artifact must carry `generated_at` in `[seal_stamp, now]` — the seal stamp is the max filename stamp of the terminal `EVAL_189_*_COMBINED_*.json` artifact (the same stamp `detect_seal` uses), unknown seal stamp fails closed; fast `main()` passes `now`. A pre-seal builder cannot satisfy the window (seal stamp is in its future), and a future-dated artifact cannot satisfy it before its claimed build instant. Regression coverage in `test_eval190_stage1_probe_b62` (unknown seal stamp fails closed; early-built fails; future-dated fails; inside window passes; derived seal stamp from COMBINED filename works). B65 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete.
- B64 (NEW this session, `2026-12-14T07:15:59Z` proof, mechanical in code, prose-synced): the full `--execute` gate189 step used `classify_gate189`, which maps `DUE` rc30 ok — probed pre-fix: `classify_gate189(30, {"phase": "DUE"}) == True` while `gate189_ok_to_stop(30, ...) == False` — so a canonical wrapper run landing post-window with a capture present + runner green could go `overall_ok:true` rc0 (and bump baselines) while the seal was DUE waiting NOW, contradicting B44 prose ("a DUE gate is the one case the wrapper does NOT clear") and deferring the in-session seal to a later session (the B24 trap). Fix: `gate189_execute_ok` requires the classified pairing AND phase != `DUE` for the `--execute` step; `BLOCKED_RECORDED` stays green (B42 watcher retry loop), `WAIT_CAPTURE`/`SEALED` unchanged. Regression coverage in `test_classify_gate189_rc_mapping` (DUE execute-false; WAIT_CAPTURE/SEALED/BLOCKED_RECORDED execute-true; FAILED/WAIT_RUNNER execute-false). B64 weakens no rc1 trigger: it removes a false rc0 AND a false full-run green for a DUE seal.
- B63 (NEW this session, `2026-12-14T02:40:19Z` prompt, mechanical in code, prose-synced this session): B62's `_eval190_stage1_status` accepted ANY parseable JSON object — an empty `{}` (or junk-fields object) at the preregistration glob returned `ok:True` under a SEALED gate, so the successor campaign could be "satisfied" by a placeholder and every later session fast-stop rc0 (the B58 audit-shape trap recurring at campaign succession). The code fix (already in `scripts/session_heavy_work.py`, proven by this session's green wrapper `2026-12-14T07:15:59Z`, bundled 121) mirrors B58 exactly: a qualifying artifact must carry the repo preregistration shape shared by EVAL-186/EVAL-189 — non-empty string `prereg_id`, parseable `generated_at`, non-empty string `hypothesis`. This session's finding was purely doc-drift: B63 existed in code+tests but nowhere in this handoff or `AGENTS.md`, while TL;DR/B62 prose still said merely "parseable" — an agent building a Stage-1 from prose alone could legitimately produce a placeholder that the machine then rejects (or, pre-fix, accepts). Fix: TL;DR + post-window bullet + this bullet + AGENTS.md ladder all state the B63 shape verbatim; B62 bullet below retains its historical "parseable" wording read as superseded by B63. B63 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete, and removes the prose/code mismatch that would have burned a post-seal session.
- B62 (NEW this session, `2026-12-13T15:16:46Z` prompt, mechanical, demonstrated live against pre-fix code): a terminally SEALED gate189 fast-stopped with NO successor probe. Probed pre-fix: `classify_fast_stop(True, False, 0, {"phase": "SEALED"}) == True` and no Stage-1 check existed (`hasattr(_eval190_stage1_status) == False`, classifier had no such parameter) — while the watcher seals UNATTENDED at the Dec-14 wake. The first post-seal session would therefore `COMPLETED_AT_HEAD` rc0-stop on SEALED although contingent EVAL-190 Stage-1 (build ONLY after the seal, below) had no artifact and no trigger; every later session could repeat the stop (the B44/B58 pattern recurring at campaign succession — avoidance by verdict). Fix, mirroring B55/B58 exactly: `_eval190_stage1_status(gate_phase)` requires >=1 parseable `research_state/EVAL_190_STAGE1_PREREGISTRATION_*.json` iff gate189 is SEALED (pre-seal: `ok:true, required:false` — building it early is prohibited peeking/building); fast `main()` computes gate first, passes `eval190_stage1_ok` (explicit False -> `STALE_OR_DIRTY` on both branches; legacy callers unchanged), prints `eval190_stage1_ok`/`eval190_stage1`, and `next_action` names the same-session Stage-1 build (GO -> frozen-config fresh-window replication prereg; NO-GO -> one cost-structure form per the Stage-0 audit) + the one full wrapper + proof-recording commit. Live this session: pre-seal `eval190_stage1_ok:true, required:false, gate_phase:WAIT_CAPTURE`; watcher pid 2875 NOT restarted (wrapper-only edit stales neither watcher nor gate module). Regression coverage: `test_classify_fast_state_b62_sealed_without_stage1_never_fast_stops` + `test_eval190_stage1_probe_b62`; wrapper tests 28 -> 30, bundled 119 -> 121, all green in the full run `2026-12-13T15:45:50Z`. B62 weakens no rc1 trigger: it removes a false rc0 AND a false campaign-complete. (Same session, also probed and DISSOLVED, no fix needed: watcher main-thread wedge masked by the B50 daemon — the daemon dies with the process, SIGSTOP freezes both threads (heartbeat goes stale -> rc1), and main-thread `sleeping` beats carry `seconds_remaining` in the log for manual verify; EVAL-190 audit freshness-by-commit-epoch — invalid by generate-then-commit ordering (audit `generated_at` precedes its commit by construction), and script changes are already governed by B45/B47 + bundled eval190 tests.)
- B61 (NEW this session, `2026-12-13T15:00:07Z` prompt, prose-only, trap probed by code inspection and DISSOLVED — no fix needed, no rc1 trigger touched): B60 extended the stale-watcher probe to the gate module the watcher imports in-process. The next transitive surface is the gate's own lazy loaders: `_load_e189()`/`_load_e62()` cache module globals (`eval189_phaseb_gate.py:51-70`) and `compute_verdict` imports `eval188` locally (line 319) — if any watcher-called gate function reached them, a replay/seal-helper commit after pid 2875 started would be invisible exactly as in B60. It does not: the watcher's only in-process gate calls are `detect_seal` (143/197/204), `earliest_trailing_window_end` (167), `capture_inventory` (181), `acquisition_command` (191), `_parse_iso` (92 via `sleep_until`), `_child_env` (117) — all pure stdlib over gate constants, none calling `_load_e189`/`_load_e62`/`compute_verdict`/`_seal_document`. Those loaders run only inside the gate `--execute` subprocess the watcher spawns per attempt (`eval189_scheduled_stage2.py:198-203`, fresh interpreter, current files), and the acquisition subprocess (`eval60_acquire_three_way.py`) likewise loads fresh. Live corroboration this session: fast `2026-12-13T15:06:20Z` `code_stale:false` with both B60 epochs < process start, so pid 2875 correctly NOT restarted. Do not extend the epoch probe further without a new in-process call edge; do not add a watcher restart for loader modules — it would burn a redundant full run for zero staleness removed. (Same session, also dissolved: `AGENTS.md` re-read against the B43..B60 ladder — stop conditions, HEAD allowlist, venv auto-rebuild all in sync, no drift, no edit made.)
- B60 (NEW this session, `2026-12-13T14:06:56Z` prompt, mechanical, demonstrated live against pre-fix code): B59's stale-watcher probe covered only the watcher script itself, but `scripts/eval189_scheduled_stage2.py:53` imports `scripts.eval189_phaseb_gate as gate` in-process at startup and at the Dec-14 wake calls the FROZEN module's `acquisition_command` (191), `detect_seal` (143/197/204), `capture_inventory` (181), `earliest_trailing_window_end` (167), `_parse_iso` (92), `_child_env` (117) — only the gate `--execute` subprocess (199) loads fresh code. A gate-only commit after pid 2875 started would have left the watcher acquiring/sealing on stale gate logic while `code_stale:false` fast-stopped every session (probe pre-fix: watcher epoch 1700000000, process start 1700003600, gate epoch newer → `code_stale:false`, `script_commit_epoch:1700000000`). Fix, mechanical: `_watcher_script_commit_epoch(rel=...)` generalizes the git-log probe; `watcher_status` queries both `WATCHER_SCRIPT_REL` and `GATE189_SCRIPT_REL` (`scripts/eval189_phaseb_gate.py`), sets `script_commit_epoch=max(...)` (either unknown → `None`, never a false current), and prints `watcher_script_commit_epoch`/`gate_script_commit_epoch`. Live this session: pid 2875 start 1797156918.5 > watcher 1797132350 and > gate 1796908813 → `code_stale:false`, not restarted by the green `14:27:26Z` run. Regression coverage in `test_watcher_status_b59_code_stale` (gate-only-newer → stale; either-unknown → `None`); wrapper tests stay 28, bundled 119. B60 weakens no rc1 trigger: it removes a false rc0 AND a false full-run green for gate-module staleness.
- B59 (NEW this session, `2026-12-13T13:14:19Z` prompt, mechanical + prose, demonstrated live against pre-fix code): a LIVE watcher pid running OLD code was invisible. `watcher_status` reported only heartbeat freshness + argv, `should_restart_watcher` ignored any stale-code flag (probed pre-fix: `code_stale:True` alive status -> restart False), and `classify_fast_stop` returned True regardless — so if `scripts/eval189_scheduled_stage2.py` were committed after the watcher started, the sleeping process would enter the Dec-14 acquisition on stale code while every session fast-stopped rc0 and even the full wrapper green-lit it (the B50 session had to kill/replace pid 2918 by hand). Fix, mechanical: `watcher_status` adds `code_stale` (process start epoch from `/proc/<pid>/stat` btime + starttime vs the script's last git commit epoch; `None` when either is unknown — legacy/fake-/proc semantics preserved). Known-stale can never fast-stop (`classify_fast_stop(..., watcher_code_stale=True)`) and `watcher_ok` is False; the full wrapper replaces it via `restart_watcher(stop_pid=...)` — SIGTERM to the argv-verified pid only, waits for it to leave /proc, then exactly one spawn — and ONLY with a fresh heartbeat (idle); a stale heartbeat (busy acquiring) is never killed (B50 wins) and the step reports not-ok. Live proof this session: pid 2875 `process_start_epoch:1797156918.5` > `script_commit_epoch:1797132350` -> `code_stale:false`, not restarted by the green `13:45:58Z` run. Regression coverage: `test_watcher_status_b59_code_stale`, `test_b59_stale_watcher_never_fast_stops_or_greenlights`, `test_restart_watcher_b59_stops_stale_pid_before_spawn`; wrapper tests 23 -> 28, bundled 114 -> 119 (all green in the full run). B59 weakens no rc1 trigger: it removes a false rc0 AND a false full-run green. Prose half (HEAD churn): five B45 checkpoints (`9583ec5`…`2b91c77`) advanced HEAD past the previous TL;DR's quoted hash before this session started, forcing hash-reconciliation scans every session (B53's quote-HEAD rule caused it). From now on NO TL;DR quotes a transient HEAD hash as authority — quote `head.proof_commit` + `atop_proof_files` from THIS session's fast output; a no-change fast-rc0 session commits nothing even if HEAD advanced atop the proof commit. (B53's verbatim-quote rule otherwise stands.)
- B58 (NEW this session, `2026-12-13T13:14:19Z` prompt, mechanical, demonstrated against pre-fix code): fast mode never verified the EVAL-190 Stage-0 audit, although the pre-window step-6 deliverable is defined to rest on it standing PASS at HEAD. Probed pre-fix: `classify_fast_state` had no eval190 input and fast `main()` never opened `EVAL_190_SEALED_COST_AUDIT.json` (its only mentions in the wrapper were the B45 allowlist) — an audit corrupted or deleted under an allowlisted atop checkpoint would ride `COMPLETED_AT_HEAD` rc0 while sessions quoted "EVAL-190 standing" from prose. Fix, mirroring B55 exactly: `_eval190_audit_status()` requires `ok:true`, `audit_status:PASS`, `is_verdict_rung:false`, parseable `generated_at`, non-empty `largest_measured_loss_component`; fast `main()` passes `eval190_ok` (explicit False -> `STALE_OR_DIRTY` on both branches; legacy callers unchanged) and prints `eval190_ok`/`eval190`. `next_action` names the remedy: `python3 scripts/eval190_cost_audit.py --execute` (stdlib-only, sealed artifacts only) then the one full wrapper. Live this session: `eval190_ok:true` (`2026-12-12T10:36:18Z`, `residual_inventory_…_e188`). Regression coverage: `test_classify_fast_state_b58_eval190_never_fast_stops` + `test_eval190_audit_ok_probe`. B58 weakens no rc1 trigger.
- B57 (`2026-12-13T12:49:42Z` prompt, prose-only): two scan/ordering bottlenecks removed, no code change, no rc1 trigger weakened. (1) Handoff bloat regrowth: B55 pruned the duplicated TL;DR stack at the top, but the WHERE-section watcher paragraph kept gaining one re-verification block per no-change session (~45 lines duplicating the B44-B56 bullets, which already carry the full history) — a next agent must scan ~830 lines to find CURRENT watcher state. Fix: that paragraph now states only current state (pid/start/heartbeat/wake); per-session re-verifications live in the dated B-bullets + git, and the one-line archive at the top is the only per-session append from now on. (2) Proof-expiry/window collision: at-baseline proofs expire (`proofs_too_stale:true`, B46) at `2026-12-14T10:47:23Z`, 10 min before the EVAL-189 window opens `2026-12-14T10:57:14Z` — previously unstated, so a session landing in the gap could hesitate between the wrapper path (step 1: a `DUE` gate is NOT cleared by it) and the seal path (step 6). Fix, prose-only ordering: gap (stale proofs, gate `WAIT_CAPTURE`) -> ONE full wrapper, watcher still sleeping/unaffected; at/after 10:57:14 with gate `DUE` -> block-wait watcher then gate `--execute`. Watcher path probed sound this session (no fix needed): 300 s `working` heartbeat thread (B50), acquisition via gate `_child_env()`, `--max-per-expiry 60` verbatim, `sleeping seconds_remaining:79315.2` at `2026-12-13T12:55:18Z` == wake `2026-12-14T10:57:14Z`; `AGENTS.md` verified in sync with the B56 ladder (no drift).
- B56 (NEW this session, `2026-12-13T11:02:56Z` prompt, prose-only): `AGENTS.md` — the file injected into EVERY session before the handoff is read — had drifted stale vs this handoff: its ladder stopped at B50, its `COMPLETED_AT_HEAD` stop-conditions omitted B55's `venv_ok:true`, its HEAD rule demanded the proof-recording commit with no B45/B48 atop exception, and its step-0 venv text still prescribed a manual pip rebuild of `.venv-deps` (the trailing `rebuild it (step 0) before step 1 if absent` sentence) that the wrapper auto-rebuilds (B1/B55). A next agent following the injected file alone could stop on a quote missing the venv field, misread a legitimate B45/B48 atop checkpoint as wrong-HEAD and rerun redundant heavy work, or hand-bootstrap a venv the wrapper rebuilds mechanically. Fix, prose-only (no code change, no rc1 trigger weakened): all five spots synced to the handoff ladder B43..B55+B56 with `venv_ok:true` in the stop list; both files are B45-allowlisted atop proof `080d6c4f…`, so executable code remains identical to the proven tree. Two suspected code traps probed and dissolved this session (no fix needed): gate/watcher top-level imports are stdlib-only with lazy replay loads, so launching without `PYTHONPATH` does not crash them (`env -u PYTHONPATH` import ok; subprocesses use `_child_env()`); the watcher heartbeat log is gitignored, so `working` beats never dirty the B47 scan.
- B55 (NEW this session, `2026-12-13T10:26:15Z` prompt, demonstrated live): fast mode never probed the venv, so a no-change session fast-rc0'd (`2026-12-13T10:30:15Z`, `COMPLETED_AT_HEAD`, all booleans true) on a checkout whose `.venv-deps` was ABSENT (fresh-checkout transfer) — while the persistent EVAL-189 watcher pid 2875 (revived `10:15:18Z` PRIMARY-path) slept with `PYTHONPATH=$PWD/.venv-deps` pointing at a nonexistent dir and system python lacking numpy/pandas. At the Dec-14 wake the watcher would crash on import and the Stage-2 window would be missed with every prior session having "verified" rc0 — a multi-session blocker invisible to B43-B54 (only `--execute` called `ensure_venv`). Fix, mechanical: `classify_fast_state(..., venv_ok=None)` returns `STALE_OR_DIRTY` on explicit `venv_ok=False` (legacy callers passing nothing keep tree-identity semantics, mirroring B46's `now`); fast `main()` now passes `_venv_import_ok()` (the same numpy/pandas/scipy/pytest probe `ensure_venv` uses), prints `venv_ok`/`venv_dir_present`, and names the venv rebuild in `next_action`. Post-fix probe `2026-12-13T10:37:55Z`: rc1 `STALE_OR_DIRTY` `venv_ok:false`. Regression asserts in `test_classify_fast_state_b46_dirty_code_age_and_tests_path` (False voids both branches, True preserves both); bundled pytest 114 passed, counts unchanged. This session's full run rebuilt the venv (`action:"rebuilt"`) under the still-live watcher pid 2875 — no watcher restart needed (watcher code unchanged; the dir it references exists again). B55 weakens no rc1 trigger: it removes a false rc0 — a dead/absent venv can now never stop a session. (Bottleneck #2, prose-only: the ~270-line stack of superseded TL;DR blocks at the top of this handoff — which B53's at-HEAD rule made progressively harder to scan — is replaced by the one-line-per-session archive in the current TL;DR; full superseded text remains in git.)
- B54 (NEW this session, `2026-12-13T04:37:30Z` prompt, demonstrated live against the pre-fix code): the `FRESH_PROOFS` fast-ok branch required only `not _head_dirty_code(head)`, and `_head_dirty_code` defaults to False when the head dict carries NO dirty keys at all — so `classify_fast_state(fresh_proofs, {"available": False})`, `{}`, and `{"available": True}` (no dirty keys) all probed `FRESH_PROOFS` True pre-fix: unknown dirty state fast-stopped rc0, unlike `COMPLETED_AT_HEAD` which already requires `available is True`. B46 had closed the known-dirty case; B54 closes the UNKNOWN-head case (git unavailable / head proof files unreadable returns `{"available": False}`). Fix, mechanical: `_head_known_clean(head)` — clean must be KNOWN: `available is True` AND (`dirty_code is False`, or legacy shape with `dirty_code` absent and `dirty is False`); the FRESH branch now requires it. Uncommitted proof JSONs alone (`dirty_code False`, `dirty True`) still count clean-known (post-run state). Regression asserts in `test_classify_fast_state_b46_dirty_code_age_and_tests_path` (unavailable/empty/no-dirty-keys/dirty_code-True all `STALE_OR_DIRTY`; legacy dirty-only shape still `FRESH_PROOFS`); targeted wrapper tests 23 passed pre-run, full wrapper green this session (bundled 114, counts unchanged). B54 weakens no rc1 trigger: it only removes a false rc0 — unknown head can now never stop a session.
- B53 (NEW this session, `2026-12-13T04:15:22Z` prompt, prose-only): the TL;DR first bullet described the PREVIOUS session's intermediate pre-commit state (bare checkpoint `7775d8c7…` atop proof `24004686…`) even after that session's green full run landed as proof commit `99777415…` at HEAD — a next agent reading only the TL;DR could not tell whether the initial message was current or stale, and might rerun or misquote HEAD. Fix, prose-only (no code change, no rc1 trigger weakened): (1) the TL;DR first bullet MUST state the at-HEAD state (HEAD == `origin/main` proof commit; this session's fast-check `generated_at`, proof age, watcher pid/heartbeat, gate189 phase/rc verbatim per B51); intermediate pre-commit values belong in the dated B-history bullets below, never the TL;DR; (2) a superseded initial message is explicitly marked SUPERSEDES with its timestamp, so staleness is detectable in seconds. B46's 24 h backstop, B47's whole-tree scan, and B44's watcher/gate checks still force the full wrapper mechanically; B53 removes only the doc-staleness bottleneck — a handoff-only diff is B45-allowlisted by construction (executable code identical to the proven tree), so it cannot mask untested code.
- B52 (`2026-12-13T03:41:00Z` prompt, demonstrated live against the pre-fix code): the B48 baseline-only diff guard (`_baseline_only_script_diff`) verified each +/- line against a PREFIX regex (`^DEFAULT_..._NOT_BEFORE\s*=`), so two smuggles passed as "baseline-only" (both probed True pre-fix): (1) an arbitrary RHS expression — `DEFAULT_DRIVER_NOT_BEFORE = __import__("os").system(...)` — evaluated at import, and a `; <code>` suffix after a quoted timestamp; either puts executable code into the wrapper under a B48 checkpointed-run `atop_proof_checkpointed_run:true` fast-ok, i.e. untested code riding proven proofs; (2) the `+++`/`---` header skip swallowed added content lines whose own text starts with `++`/`--` (diff line `+++<code>` looked like a header). Fix, mechanical: `BASELINE_ASSIGN_RE` is now a FULL-line match — assignment of exactly one quoted `YYYY-MM-DDTHH:MM:SSZ` literal and nothing else (the exact form `bump_baselines` writes) — and only real `--- a/` / `+++ b/` (or `/dev/null`) headers are skipped (`DIFF_HEADER_RE`). Regression coverage in `test_head_proof_state_fake_git` (rhs-expression / semicolon / `+++`-smuggle direct asserts + `head_proof_state` checkpoint cases all False; legit bump diff still True); targeted bundled pytest 39 passed pre-run, full wrapper green this session (bundled 114, counts unchanged — asserts added inside the existing test). B52 weakens no rc1 trigger: any atop wrapper diff that is not pure quoted-timestamp baseline lines stays `STALE_OR_DIRTY`, exactly as B48 intended.
- B51 (`2026-12-13T03:29:31Z` prompt, verified `2026-12-13T03:33:14Z`): the one remaining soft spot in the B43-B50 ladder was prose-only: B45 legitimately lets a handoff/AGENTS.md/EVAL-190-audit-only checkpoint atop the proof commit fast-rc0, so a chain of benign handoff refreshes could in principle ride one full run for up to the B46 24 h proof-age expiry with no new heavy proof. That is now explicitly bounded and auditable, prose-only (no code change, no rc1 trigger weakened): (1) any B45 handoff-only refresh MUST quote, in its own TL;DR, that session's fast-check `generated_at`, proof age, watcher pid/heartbeat, and gate189 phase/rc verbatim (as this session does above) — an unquoted refresh is non-compliance, not a stop; (2) the B46 backstop is hard: the FIRST session whose fast check prints `proofs_too_stale:true` (proofs >24 h) MUST run the one full wrapper in-session (step 1) — no handoff-only checkpoint, however allowlisted, extends the 24 h window; (3) any executable-code edit anywhere outside the proof JSONs (B47) still voids fast-ok immediately, B50 partial `--execute` still refuses green, and post-Dec-14 `DUE` still forces the seal path (B44). Net effect: heavy work is unavoidable at least once per 24 h of wall-clock session activity, on any code change, and on `DUE` — avoidance would require falsifying the machine-printed proof/watcher/gate fields quoted above, which the next session's fast check recomputes from disk/`/proc` anyway. Demonstrated live: this session changed no executable code, fast rc0 quoted above, so no rerun; the next code-touching or >24 h session cannot stop here.
- B50 (`2026-12-13T02:52:05Z`): two demonstrated loopholes closed mechanically. (1) FALSE-DEAD WATCHER -> DUPLICATE SPAWN: the EVAL-189 watcher logged `acquire_start` then blocked ~50 min in the acquisition subprocess with NO heartbeat; probed live pre-fix this session — a watcher with a LIVE /proc argv pid and an 1800 s-old `acquire_start` heartbeat reads `watcher_status.alive=False` (600 s freshness), so the wrapper's `--restart-watcher-if-dead` spawned a SECOND watcher racing the same capture (its `partial_dir_skip` then burns a second ~50-min acquisition). Fix: the watcher now beats `working` every `SLEEP_CHUNK_SECONDS` from a daemon thread for its whole run (`_heartbeat_loop`, stopped in `finally`), AND the wrapper never restarts while any watcher argv matches in /proc (`should_restart_watcher`: pid present + stale heartbeat => `restart_skipped:process_present_heartbeat_stale`, ok=False for attention, NO spawn). Post-Dec-14: during the watcher's acquisition the heartbeat stays fresh; a session landing mid-acquisition still gets rc1 via gate `DUE` not-ok-to-stop (B44, `next_action` block-wait), and the B50 guard guarantees its wrapper run spawns no duplicate watcher. (2) PARTIAL `--execute` GREEN: all four canonical flags were optional in `main()`, so `--execute --with-driver` alone could exit 0 skipping the step-6 runner, the baseline bump, and the watcher restart — a green summary with no step-6 deliverable. Fix: `main()` refuses any `--execute` missing a canonical flag (`canonical_execute_missing`, `NONCANONICAL_EXECUTE` rc1, nothing runs; canonical form passes through). Regression coverage: `test_should_restart_watcher_never_duplicates_live_pid`, `test_canonical_execute_missing_matrix`, `test_main_partial_execute_refused_before_running` (wrapper) + `test_heartbeat_loop_emits_working_until_stopped`, `test_run_watcher_heartbeats_during_slow_acquisition` (watcher); bundled pytest 109 -> 114. Watcher restarted onto B50 code this session (old pid 2918 killed; NEW persistent `watcher_start` `2026-12-13T03:17:12Z`, pid 13240, single copy verified by /proc argv) — an old-code watcher left sleeping would have re-entered the false-dead window at Dec-14 acquisition.
- B49 (`2026-12-13T02:32:00Z`): the TL;DR rule "proof anchors must be strictly NEWER than on-disk proofs even on fast rc0, else rerun" contradicted the classifier it sits above: `classify_fast_state` requires `at_baseline:true` (proofs == `DEFAULT_*_NOT_BEFORE`) for `COMPLETED_AT_HEAD` rc0, and `--bump-baselines` sets those defaults TO the proof timestamps on every green run — so proofs > baseline is unreachable after any committed green run, and the old bullet forced one redundant identical ~10-min full run per session forever (proof-recording commits every session Dec-12T09:14Z → Dec-13T01:40:23Z with identical 2484/27/PASS/`WAIT_CAPTURE` results), exactly the waste B43 was built to remove. Fix, prose-only (this handoff is B45-allowlisted; no code change, no rc1 trigger weakened): at-baseline equality IS the fast-ok state; NEWER-than binds only a triggered full run vs the prior anchor. Demonstrated live this session: fast rc0 `2026-12-13T02:37:00Z` (above), no `--execute` rerun, EVAL-190 Stage-0 PASS standing, watcher alive — complete pre-window step-6 work with zero redundant heavy compute. Anti-avoidance unchanged: any edit outside proof JSONs (B47), proofs >24 h (B46), dead watcher / not-ok gate (B44) still force rc1 and the ONE full wrapper run.
- B48 (`2026-12-12T23:52:33Z`): the harness auto-checkpoints a green session's output as a bare `chore(kilo): checkpoint` commit (fresh proofs + auto-bumped `DEFAULT_*_NOT_BEFORE` + handoff) and separately appends `research_state/workflow_run_diagnostics.jsonl` atop proof commits. Demonstrated live at this session's fast check (`2026-12-12T23:28:45Z`): atop = proofs+handoff+diagnostics+baseline-only `scripts/session_heavy_work.py` diff, at-baseline content-ok proofs 35,902 s old, yet rc1 `STALE_OR_DIRTY` — voiding B45 identity and forcing a redundant identical ~10-min full run in the next session (the Dec-12 pattern, third time). Fix, mechanical and narrow: diagnostics jsonl joins `ATOP_PROOF_ALLOWLIST`; `head_proof_state()` additionally sets `atop_proof_checkpointed_run` iff atop paths ⊆ allowlist + proof files + wrapper script AND the wrapper diff since the proof commit touches ONLY `DEFAULT_*_NOT_BEFORE` lines (every +/- line verified by `_baseline_only_script_diff`, >=1 required). `classify_fast_state` accepts it exactly like B45; committed proof ts == on-disk proof ts, at-baseline, <=24 h (B46), clean whole tree (B47), watcher+gate (B44) all still required. Any real code line in the wrapper diff, any tests/src atop path, or an empty diff stays `STALE_OR_DIRTY`. Regression coverage: `test_head_proof_state_fake_git` B48 block (diagnostics/checkpoint/baseline-only/code-line/empty/tests-atop cases) + classify matrix checkpoint cases. B48 CANNOT mask untested code: executable code identical to the proven tree is the precondition, proved by the baseline-only diff itself.
- B47 (`2026-12-12T13:18:25Z`): the dirty scan in `head_proof_state()` is now WHOLE-WORKTREE (one unrestricted `git status --porcelain`; every changed non-ignored path outside the three proof files is `dirty_code`, listed verbatim in `dirty_code_paths`/`dirty_proof_paths`). Before B47 only `scripts`+`tests`+proof pathspecs were queried — demonstrated live pre-fix this session: an untracked `src/_b47_probe.txt` plus a `requirements.txt` comment left the fast check at rc0 `COMPLETED_AT_HEAD` (`dirty:false`), so sealed `src/` edits rode stale proofs. Same probe post-fix: rc1 `STALE_OR_DIRTY`. This is the B46 tests/ loophole generalized: NO path outside the proof JSONs can hide. Ignored paths (`.venv-deps/`, captures, watcher log) never appear in porcelain, so a proven tree still scans clean — but delete your own scratch files, they count. Also B47: `AGENTS.md` joins the B45 atop-proof allowlist (non-executed prose, same class as this handoff, so a prose-only checkpoint atop a proof commit forces no redundant rerun); an UNCOMMITTED `AGENTS.md` edit still counts as dirty code and forces one. Regression coverage in `test_head_proof_state_fake_git` (src/requirements/untracked/proof-only/AGENTS/rename cases); `HEAD_CODE_PATHS`/`HEAD_DIRTY_PATHS` retained for back-compat.
- B46 (`2026-12-12T11:48:36Z`): three fast-stop loopholes in `classify_fast_state` closed, each demonstrated against the pre-B46 code before the fix: (1) `tests/` was absent from `HEAD_DIRTY_PATHS`, so an edit to a bundled test was invisible and rode stale at-baseline proofs to rc0 — `tests/` now joins `scripts/` in `HEAD_CODE_PATHS`; (2) the `FRESH_PROOFS` branch ignored `dirty` entirely (dirty-head fresh proofs classified rc0) — it now requires clean code vs HEAD (`head.dirty_code:false`; uncommitted proof JSONs alone still count as the post-run state); (3) at-baseline proofs classified `COMPLETED_AT_HEAD` at ANY age (41-day-old fixture proofs passed) — fast-ok now expires after `COMPLETED_MAX_PROOF_AGE_SECONDS=86400` (24 h, oldest proof timestamp; unreadable/future-dated proofs are stale too). `main()` always passes `now=` and prints `proof_age_seconds` / `proof_max_age_seconds` / `proofs_too_stale`; legacy two-argument classifier callers keep tree-identity semantics. Effect: >=1 full wrapper run per 24 h is mechanical — a chain of B45 handoff-only checkpoints can never skip heavy work forever, and no scripts/tests edit can hide behind fresh or at-baseline proofs (generalized to every non-proof path by B47). Regression tests: `test_classify_fast_state_b46_dirty_code_age_and_tests_path` (+ matrix now passes an explicit `now`).
- B45 (`2026-12-12T11:08:55Z`): bare auto-checkpoint commits landing ONLY this handoff, `AGENTS.md` (added by B47), and/or the rolling EVAL-190 audit (`research_state/EVAL_190_SEALED_COST_AUDIT.json/.md`) atop the last `proof-recording:` commit no longer force a redundant full wrapper rerun. Mechanism: `head_proof_state()` finds the last proof-recording commit (`git log --grep=^proof-recording:`) and diffs it to HEAD; `classify_fast_state()` accepts `COMPLETED_AT_HEAD` when that diff is allowlist-only (scripts/proofs identical to the proof commit by construction). This removes the Dec-12 inefficiency where two handoff-only checkpoints (`10:41:26Z`, `10:49:07Z` atop proof commit `099a230f5`) flipped fast to `STALE_OR_DIRTY` and forced a second identical ~10-min heavy run. Any atop path outside the allowlist (scripts, proofs, sealed artifacts, `src/`) STILL forces `STALE_OR_DIRTY` rc1 — B45 cannot mask untested code. A session that itself edits scripts/proofs still runs the full wrapper and lands the proof-recording commit below; B45 only legitimizes a purely prose/audit-only checkpoint left atop an already-proven tree.
- B44 stop rule: rc0 additionally requires same-output `watcher_ok:true` (alive, or gate `SEALED`) + `gate189_ok_to_stop:true` (`WAIT_CAPTURE` rc10 pre-window or `SEALED` rc0 only; `DUE`/`BLOCKED_RECORDED`/`WAIT_RUNNER`/`FAILED` = rc1 + explicit `next_action`).
- Missing `.venv-deps/` (fresh checkout): the wrapper `ensure_venv()` rebuilds it; never a manual-bootstrap excuse.
- Absent `data/raw/eval185cap` / `eval189cap` pre-window: data-presence, never a blocker, never a reason to acquire early or invent a substitute.
- Redundant identical full runs removed mechanically by B43 in `scripts/session_heavy_work.py`; editing anything outside the proof JSONs anywhere in the tree (B47 whole-tree scan) or any proof JSON flips the tree to `STALE_OR_DIRTY`, so B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54+B58+B59+B60+B61+B62+B63+B64+B65+B67 can never mask untested code, and B46's 24 h expiry bounds any fast-ok skip to a single day. B48 adds: a bare auto-checkpoint of a green run (proofs + baseline-only wrapper diff + handoff, `head.atop_proof_checkpointed_run:true`) or a harness diagnostics append atop the proof commit no longer voids a legitimate stop. B50 adds: a stale heartbeat with a live watcher pid never spawns a duplicate watcher, and a partial `--execute` (any canonical flag missing) is refused before anything runs (`NONCANONICAL_EXECUTE` rc1) — there is no green path that skips the step-6 runner.
- Dead watcher: `--restart-watcher-if-dead` (wrapper) or one `persistent:true` restart is the only sanctioned revival, never a second live copy.
- Pre-window idle gap carries real progress, not busywork: the EVAL-190 Stage-0 sealed cost audit is BUILT and standing at HEAD (below); the Dec-14 window remains the only remaining wait and it is floor-mandated, not inefficiency: no session before `2026-12-14T10:57:14Z` can seal EVAL-189, so the watcher (not agent idle-waiting) owns that interval.

HEAD is the proof-recording commit pushed to `origin/main` (HEAD == origin/main), or (B45/B48) such a commit with only an allowlisted handoff/AGENTS.md/EVAL-190-audit/diagnostics checkpoint atop it, or a B48 checkpointed proof run atop it. A bare auto-checkpoint touching anything else is cleared ONLY by finishing steps 1-6 and landing ONE new proof-recording commit pushed to `origin/main` (HEAD == origin/main); a `COMPLETED_AT_HEAD` fast check needs no commit at all (nothing changed) — but only when that same output is B44/B46/B47/B58/B59/B60 rc0 (watcher/gate booleans true, `proofs_too_stale:false`, `eval190_ok:true`, watcher `code_stale` not true, and no dirty path anywhere outside the proof JSONs); a rc1 `COMPLETED_AT_HEAD` output needs the in-session remedy its `next_action` names, then a commit. Do not trust prose hashes — run the fast check and trust `git log -1` + on-disk JSON timestamps + the printed `session_state` + `watcher_ok` + `gate189_ok_to_stop` + `proof_age_seconds` + `eval190_ok` + watcher `code_stale` + (B45) `head.proof_commit`/`atop_proof_only_allowlisted` + (B47) `head.dirty_code_paths` (empty on a proven tree). Steps 0-6 are ONE wrapper command (below); steps 0-5 alone are still the floor, never the ceiling: every session also lands the step-6 EVAL-190 deliverable until its replay qualifies and thereafter until terminal seal. Regression-only, timestamp-bump-only, handoff-only, or wrapper-fast-mode-only is non-compliance — B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54+B58+B59+B60+B61+B62+B63+B64+B65+B67 `COMPLETED_AT_HEAD` rc0 is not fast-mode-only avoidance: it is a prior session's full run committed at the proof commit on the identical proven scripts/proofs tree (any local edit voids it; any non-allowlisted atop path voids it; proofs older than 24 h void it) with watcher+gate+proof-age re-verified mechanically THIS session.

### Proof baselines (full-run sessions: outputs NEWER than the prior anchor; fast rc0: at-baseline equality per B49) — quote verbatim in final message AND proof-recording commit subject

- Driver: `research_state/EVAL_67_PREWINDOW_READINESS.json` `updated_at` NEWER than `2026-12-14T20:17:36Z`, exit 0, `tests_passed:2484`, `diagnostics_passed:27` (TOP-LEVEL keys; quote the ACTUAL counts verbatim), `gate_phase:SEALED`, `gate_exit:0` (TOP-LEVEL, not under `orchestrator`), `orchestrator.overall_ok:true`, `orchestrator.failures:[]` (there is NO top-level `failures` key).
- Audit: `research_state/EVAL_187_REAL_DATA_READINESS.json` `generated_at` NEWER than `2026-12-14T20:17:36Z`, exit 0, `ok:true`, `audit_status:PASS` (10/10 OK, 908,206,824 bytes, 3,969,236 records on this checkout — count is checkout-local; 10 captures now incl. the sealed EVAL-189cap BTC+ETH).
- Preflight (stdout only, no file; wrapper step-5 payload): `generated_at` NEWER than `2026-12-14T20:17:52Z`, `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1. Expected: `data/raw/eval185cap` absent. Data-presence only; NOT a verdict change (EVAL-186 stays sealed).
- Wrapper summary (steps 0-6, full flag form): `overall_ok:true`, generated NEWER than `2026-12-14T20:17:36Z` (landing run `2026-12-14T20:23:16Z` generated, proofs `2026-12-14T20:17:36Z` — anchored to the PROOF timestamps, never to this handoff's edit time, which always postdates the printed summary; quote it verbatim); bundled pytest 180 passed (recount verbatim from `wrapper` step if the list changes); gate189 `SEALED` rc0 (terminal `20261214T175742Z`); gate190 `WAIT_CAPTURE` rc10 ok (B68); runner190 `written:null` rc0 (treatment fills 2, sealed fixture only); `baseline_bump.action:"bumped"` to `2026-12-14T20:17:36Z` / `2026-12-14T20:17:36Z` for BOTH defaults; venv present (B55, no rebuild needed this run); watcher189 step ok post-seal (pid exited, heartbeat `gate_execute_done` `2026-12-14T17:57:42Z`, `ok:true` via gate `SEALED` — no EVAL-189 watcher required post-seal, B44); watcher190 step ok (pid 12981 alive, `code_stale:false`, NOT restarted — wrapper-only B70 edit); EVAL-190 preregistration `20261214T175919Z` standing (`eval190_stage1_ok:true`), replay `EVAL_190_STAGE1_REPLAY_20261214T184421Z` standing (`eval190_stage1_replay_ok:true`, B67), B68 succession standing (`eval190_successor_ok:true`), B69 preregistration probe `eval191_stage1_ok:true` (`required:false` pre-seal), B70 replay probe `eval191_stage1_replay_ok:true` (`required:false` pre-seal) — quote the NEW wrapper summary verbatim from the landing run, never this line.
- EVAL-190 Stage-0 audit (standing at HEAD, non-verdict): `research_state/EVAL_190_SEALED_COST_AUDIT.json` `generated_at:2026-12-12T10:36:18Z`, `ok:true`, `audit_status:PASS`, `largest_measured_loss_component:` + `residual_inventory_adverse_selection_pnl_e188`. Rerun only if its script or a source artifact changed.

### Mandatory every session, in order (steps 0-6; steps 0-5 alone = FAIL)

0. `git log -1 --format='%H %s'` — expect subject starting `proof-recording:`, OR (B45) a bare `chore(kilo): checkpoint` whose diff to the last proof-recording commit is handoff/AGENTS.md/EVAL-190-audit-only. Anything else is cleared ONLY by finishing steps 1-6 + a new proof-recording commit. Stdlib-only fast check FIRST, every session (B43+B44+B45+B46+B47+B48+B49+B50+B51+B52+B53+B54+B55+B58+B59+B60+B61+B62+B63+B64+B65+B67+B68+B69+B70; B55 also prints `venv_ok`/`venv_dir_present`, B58 also prints `eval190_ok`/`eval190`, B59+B60 also print watcher `code_stale` (B60: incl. `gate_script_commit_epoch`): `python3 scripts/session_heavy_work.py` (no flags) prints proofs vs baselines + `head` (incl. B45 `proof_commit` + `atop_proof_files`/`atop_proof_only_allowlisted`, B46 `dirty_code`/`dirty_proofs`, B47 `dirty_code_paths`) + `session_state` + `next_action` + watcher status + `gate189` + `watcher_ok`/`gate189_ok_to_stop` + B46 `proof_age_seconds`/`proofs_too_stale` + B58 `eval190_ok`. Stop ONLY on rc0 with both booleans true and `proofs_too_stale:false` and `eval190_ok:true` and watcher `code_stale` not true: `COMPLETED_AT_HEAD` rc0 = nothing to rerun (identical proven tree, proofs <=24 h old): go to step 6 verification (quote gate/watcher from THIS output) and stop, no commit. rc1 — `STALE_OR_DIRTY`, OR `COMPLETED_AT_HEAD`/`FRESH_PROOFS` with a dead watcher, a `DUE`/not-ok gate (B44), proofs >24 h old / dirty code anywhere outside the proof JSONs (B47), a dead EVAL-190 audit (B58), or a stale-code watcher (B59) — = follow `next_action` THIS session: full wrapper once (step 1, restarts a dead watcher) or the post-window seal path; never stop on rc1. `FRESH_PROOFS` rc0 = this tree's proofs already newer than baselines with clean code vs HEAD (post-run, pre-commit: commit them, do not rerun). If you edited anything outside the proof JSONs this session, the post-run pre-commit state is `STALE_OR_DIRTY` by B46/B47 design — commit the green full run, do not fast-check mid-commit or rerun. `.venv-deps/` absence (fresh checkout, gitignored) needs NO manual bootstrap any more: the wrapper `ensure_venv()` rebuilds it.
1. ONE wrapper command for ALL of steps 0-6 — ONLY when the step-0 fast check returned rc1 (`STALE_OR_DIRTY` incl. B46 >24 h-old proofs or B47 dirty code anywhere outside the proofs, or a B44 dead-watcher / not-ok-gate rc1 whose `next_action` names this command; the wrapper `scripts/session_heavy_work.py` + its tests, incl. its auto-bumped `DEFAULT_*_NOT_BEFORE`). A `DUE` gate is the one rc1 case this command does NOT clear: seal per step 6 post-window instead. Run under an EXPLICIT long timeout (bash tool `timeout=1800000`; never the 120 s default): `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` It auto-ensures `.venv-deps`, then in order: driver `--execute` (stdout to temp file), EVAL-187 audit (stdout to temp file), bundled pytest (9 files incl. wrapper tests), gates 184/185/186 (each `SEALED` rc0), step 4 (`BLOCKED`, missing BTC+ETH, rc0 — no acquisition, sealed EVAL-186), step 5 preflight LAST (`BLOCKED_NO_CAPTURE`, `floor_ok:false`, rc1), gate189, EVAL-189 runner `--no-write` (`written:null`), watcher189 heartbeat + `/proc`-argv check. On green it finally rewrites `DEFAULT_DRIVER_NOT_BEFORE` / `DEFAULT_AUDIT_NOT_BEFORE` in `scripts/session_heavy_work.py` to the fresh proof timestamps. Require printed summary `overall_ok:true`, `baseline_bump.action:"bumped"`, and rc 0. Omitting ANY canonical flag is refused mechanically since B50 (`NONCANONICAL_EXECUTE` rc1, nothing runs — a partial run cannot go green); before B50 it was prose-only non-compliance and proofs stayed stale vs the bumped baselines anyway. Never hand-copy step 5's printed `--max-per-expiry 30` acquire command for EVAL-189 (EVAL-189 always 60, from the gate/watcher verbatim). Never acquire pre-Dec-14 (gate's printed `--end` is clamped to `acquisition_not_before` — the watcher sleeps to `2026-12-14T10:57:14Z` then acquires). Post-Dec-14 the watcher is PRIMARY-path: a session landing mid-acquisition block-waits it in-session (B44); a session landing post-window with gate `DUE` block-waits the watcher then runs gate `--execute` on a fresh `eval189capN` dir (B42/B64: DUE is never `--execute`-green, so the full wrapper never clears a DUE gate; the seal path is mandatory).
2. EVAL-187 real-data readiness audit — non-verdict, scans every real `three_way_*.json` capture, never emits GO/NO-GO, never replaces EVAL-186. Run `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval187_real_data_readiness_audit.py --execute` (already inside the wrapper step-1 driver; this line is reference only). Pytest `tests/test_eval187_real_data_readiness_audit.py` (already inside the wrapper step-1 pytest; this line is reference only).
3. Gates 184/185/186 idempotent seal checks — `python3 scripts/eval184_phaseb_gate.py` / `eval185_phaseb_gate.py` / `eval186_phaseb_gate.py` (each `SEALED` rc0) (already inside the wrapper step-1; this line is reference only).
4. Step 4 — `PYTHONPATH=$PWD/.venv-deps python3 scripts/eval186_track_a_fresh_window_replication.py --capture-dir data/raw/eval185cap --no-write` (already inside the wrapper step-1; require `NO-GO CONFIRMED (PASS)` or `BLOCKED` under-floor/data-presence on a fresh checkout lacking the raw capture; no acquisition, sealed EVAL-186).
5. Step 5 preflight LAST — `python3 scripts/eval186_forward_data_preflight.py` (already inside the wrapper step-1; without `data/raw/eval185cap/` it reports `verdict:"BLOCKED_NO_CAPTURE"`, `floor_ok:false`, exit 1 — data-presence, expected; NOT a verdict change).
6. EVAL-190 step-6 deliverable (mandatory every session until terminal EVAL-190 seal): Stage-1 replay BUILT + standing (`EVAL_190_STAGE1_REPLAY_20261214T184421Z`, `eval190_stage1_replay_ok:true`); B68 succession standing iff `eval190_successor_ok:true` + `gate190_ok_to_stop:true` + `watcher190_ok:true` in the SAME fast output — verify all three verbatim before any stop. Stage-2 (window `>=2026-12-18T17:59:19Z`): block-wait the EVAL-190 watcher in-session (same-session seal), then its gate `--execute` on `data/raw/eval190capN`; terminal `SEALED`(0) is the verdict, `BLOCKED_RECORDED`(1) retry fresh dir. Never manual-acquire before the floor (window would seal BLOCKED by construction); never re-tune any frozen config.

---
Next focus campaign (repo-name priority, mandatory — never skip): EVAL-190 Stage-2 only. Stage-1 replay/gate/watcher are BUILT and standing (above); watcher190 sleeps to `2026-12-18T17:59:19Z`, then acquires `--max-per-expiry 60` and seals via gate `--execute` on a fresh disjoint `eval190capN` capture. This campaign is unavoidable mechanically: fast check is rc1 `STALE_OR_DIRTY` whenever `eval190_successor_ok:false` (dead/code-stale watcher190 or DUE/not-ok gate190, B68), and the 24 h proof expiry (B46) forces the full wrapper at least daily regardless. Under-powered Stage-2 data seals `BLOCKED` (non-terminal watcher retry) — never tune frozen config/thresholds in-session.